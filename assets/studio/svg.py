"""Assemble grids into one self-contained animated SVG (CSS only, no scripts, no fonts)."""
import re

from pix import Grid, path


class Doc:
    def __init__(self, w, h, title, view=None):
        self.w, self.h, self.title = w, h, title
        self.view = view or (0, 0, w, h)
        self.body, self.styles, self.frames, self.defs = [], [], {}, []

    def add(self, *parts):
        for p in parts:
            self.body.append(p.svg() if isinstance(p, Grid) else p)
        return self

    def css(self, rule):
        self.styles.append(rule)
        return self

    def keys(self, name, body):
        self.frames[name] = f'@keyframes {name}{{{body}}}'
        return self

    def glow(self, name, colour, a=.5, mid=.35):
        self.defs.append(f'<radialGradient id="{name}"><stop offset="0" stop-color="{colour}" stop-opacity="{a}"/>'
                         f'<stop offset=".45" stop-color="{colour}" stop-opacity="{round(a * mid, 3)}"/>'
                         f'<stop offset="1" stop-color="{colour}" stop-opacity="0"/></radialGradient>')
        return self

    def strip(self, name, frames, x, y, dur, order=None, delay=0, rest=0, extra=''):
        """Play frames as a flip-book: one sheet sliding behind a window."""
        w, h, n = frames[0].w, frames[0].h, len(frames)
        sheet = Grid(w * n, h)
        for i, f in enumerate(frames):
            sheet.blit(f, i * w, 0)
        if order is None:
            self.keys(name, f'0%{{transform:translateX(0)}}to{{transform:translateX(-{w * n}px)}}')
            time = f'steps({n})'
        else:
            m = len(order)
            self.keys(name, flip([(i / m, f'translateX(-{k * w}px)') for i, k in enumerate(order)]))
            time = 'step-end'
        d = f' {delay}s' if delay else ''
        still = f'transform:translateX(-{rest * w}px);' if rest else ''
        self.css(f'.{name}{{{still}animation:{name} {dur}s {time}{d} infinite}}')
        return (f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 {w} {h}"{extra}>'
                f'<g class="{name}">{sheet.svg()}</g></svg>')

    def render(self):
        x, y, w, h = self.view
        css = ''.join(self.styles) + ''.join(self.frames.values())
        # file.svg#still is the same picture, frozen in a good pose
        css += '#still:target~*,#still:target~* *{animation:none!important}'
        defs = f'<defs>{"".join(self.defs)}</defs>' if self.defs else ''
        out = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{w * 3}" height="{h * 3}" '
               f'shape-rendering="crispEdges" role="img" aria-labelledby="t"><title id="t">{self.title}</title>'
               f'<style>{css}</style><g id="still"/>{defs}{"".join(self.body)}</svg>')
        return re.sub(r'(?<=[ (:,-])0\.(?=\d)', '.', out)

    def save(self, name):
        s = self.render()
        open(name, 'w', encoding='utf-8', newline='\n').write(s)
        return len(s)


def pct(t):
    return f'{round(t * 100, 3):g}%'


def flip(stops, prop='transform'):
    """[(time, value)] to keyframes, folding runs of equal values."""
    out, last = [], None
    for t, v in stops:
        if v != last:
            out.append(f'{pct(t)}{{{prop}:{v}}}')
            last = v
    return ''.join(out)


def tween(stops, prop='transform'):
    """Keyframes for smooth motion: every stop is kept, so holds really hold."""
    return ''.join(f'{pct(t)}{{{prop}:{v}}}' for t, v in stops)


def rounded(w, h, r=4, x0=0, y0=0):
    """A stepped, pixel-rounded clip path."""
    steps = {4: [(0, 4), (1, 2), (2, 1), (4, 0)], 3: [(0, 3), (1, 1), (3, 0)]}[r]
    tl = [(x, y) for x, y in steps]
    pts = []
    for (ax, ay), (bx, by) in zip(tl, tl[1:]):
        pts += [(ax, ay), (bx, ay)]
    pts.append(tl[-1])
    tr = [(w - x, y) for x, y in reversed(pts)]
    br = [(w - x, h - y) for x, y in pts]
    bl = [(x, h - y) for x, y in reversed(pts)]
    return 'M' + 'L'.join(f'{x + x0} {y + y0}' for x, y in pts + tr + br + bl) + 'z'
