"""One clock for a whole scene: say when things happen in seconds, get CSS keyframes."""
from pix import Grid, textw
from svg import flip, pct, tween


class Reel:
    """length is the script's clock, plays is how long one round really takes.
    still is the moment shown to people who asked for no motion, start the moment the first round begins at."""

    def __init__(self, doc, length, plays=None, still=0, start=0, key='r'):
        self.d, self.T, self.S, self.n, self.key = doc, length, still, 0, key
        self.dur = plays or length
        self.late = f' -{round(start * self.dur / length, 3):g}s' if start else ''

    def _name(self):
        self.n += 1
        return f'{self.key}{self.n}'

    def _held(self, stops):
        """The value of a stepped track at the still moment."""
        v = stops[0][1]
        for t, x in stops:
            if t <= self.S:
                v = x
        return v

    def show(self, spans):
        """Class for something visible only during [(from, to), ...]."""
        first = 1 if any(a <= 0 for a, _ in spans) else 0
        stops = [(0, first)] + sorted((t, v) for a, b in spans for t, v in ((a, 1), (b, 0)) if 0 < t < self.T)
        return self.fade(stops)

    def fade(self, stops):
        """Opacity in visible steps: [(t, value), ...], each held until the next stop."""
        n = self._name()
        self.d.keys(n, flip([(t / self.T, v) for t, v in stops], 'opacity'))
        self.d.css(f'.{n}{{opacity:{self._held(stops)};animation:{n} {self.dur}s step-end{self.late} infinite}}')
        return n

    def move(self, stops, step=False):
        """[(t, x, y), ...]: a path through time. step jumps, otherwise it glides."""
        n = self._name()
        self.d.keys(n, (flip if step else tween)([(t / self.T, f'translate({x}px,{y}px)') for t, x, y in stops]))
        x, y = self._held([(t, (x, y)) for t, x, y in stops])
        rest = f'transform:translate({x}px,{y}px);' if (x, y) != (0, 0) else ''
        self.d.css(f'.{n}{{{rest}animation:{n} {self.dur}s {"step-end" if step else "linear"}{self.late} infinite}}')
        return n

    def film(self, frames, cues, x, y):
        """A sprite sheet playing [(t, frame), ...]. Equal frames are stored once."""
        keep, index, at = [], {}, []
        for f in frames:
            key = tuple(map(tuple, f.px))
            if key not in index:
                index[key] = len(keep)
                keep.append(f)
            at.append(index[key])
        w, h = keep[0].w, keep[0].h
        sheet = Grid(w * len(keep), h)
        for i, f in enumerate(keep):
            sheet.blit(f, i * w, 0)
        n = self._name()
        cues = sorted(cues)
        assert cues[0][0] == 0, 'a film needs a frame at t=0'
        stops = [(t, f'translateX({-at[k] * w}px)') for t, k in cues if t < self.T]
        self.d.keys(n, flip([(t / self.T, v) for t, v in stops]))
        self.d.css(f'.{n}{{transform:{self._held(stops)};animation:{n} {self.dur}s step-end{self.late} infinite}}')
        return (f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
                f'<g class="{n}">{sheet.svg()}</g></svg>')

    def type(self, key, text, x, y, t, colour, ground, caret, pace=.034):
        """Letters appearing one by one behind a caret. Returns the markup and the time it ends."""
        n, tw = len(text), textw(text) + 6
        gone = tw + 5                                  # the caret leaves the window completely, at any zoom
        g = Grid(tw, 11).text(0, 1, text, colour)      # the cover is taller than the letters, so nothing peeks out
        end = t + n * pace
        self.d.keys(key, f'0%,{pct(t / self.T)}{{transform:translateX(0);animation-timing-function:steps({n})}}'
                         f'{pct(end / self.T)},to{{transform:translateX({gone}px)}}')
        self.d.css(f'.{key}{{transform:translateX({gone}px);animation:{key} {self.dur}s linear{self.late} infinite}}')
        return (f'<svg x="{x}" y="{y - 1}" width="{tw}" height="11" viewBox="0 0 {tw} 11">{g.svg()}<g class="{key}">'
                f'<path fill="{ground}" d="M0 0h{tw}v11h-{tw}z"/><path fill="{caret}" d="M0 1h4v7h-4z"/></g></svg>'), end


def loop(a, b, fps, seq):
    """Cues that repeat seq from second a to second b."""
    out, i = [], 0
    while a + i / fps < b - 1e-6:
        out.append((round(a + i / fps, 3), seq[i % len(seq)]))
        i += 1
    return out


def group(cls, *inner):
    return f'<g class="{cls}">' + ''.join(p.svg() if isinstance(p, Grid) else p for p in inner) + '</g>'


def put(x, y, *inner):
    return f'<g transform="translate({x} {y})">' + ''.join(p.svg() if isinstance(p, Grid) else p for p in inner) + '</g>'
