"""A tiny pixel-art kit: draw on a grid, get compact SVG paths back."""
import math
import random

from font import FONT5, SIGN


class Grid:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.px = [[None] * w for _ in range(h)]

    # -- pixels ---------------------------------------------------------
    def set(self, x, y, c):
        x, y = int(x), int(y)
        if 0 <= x < self.w and 0 <= y < self.h:
            self.px[y][x] = c

    def get(self, x, y):
        x, y = int(x), int(y)
        if 0 <= x < self.w and 0 <= y < self.h:
            return self.px[y][x]
        return None

    def rect(self, x, y, w, h, c):
        for j in range(int(y), int(y + h)):
            for i in range(int(x), int(x + w)):
                self.set(i, j, c)
        return self

    def line(self, x0, y0, x1, y1, c, t=1):
        x0, y0, x1, y1 = map(int, map(round, (x0, y0, x1, y1)))
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
        err = dx + dy
        while True:
            if t == 1:
                self.set(x0, y0, c)
            else:
                self.rect(x0 - t // 2, y0 - t // 2, t, t, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy
        return self

    def ellipse(self, cx, cy, rx, ry, c):
        for j in range(int(cy - ry) - 1, int(cy + ry) + 2):
            for i in range(int(cx - rx) - 1, int(cx + rx) + 2):
                if ((i - cx) / (rx + .25)) ** 2 + ((j - cy) / (ry + .25)) ** 2 <= 1:
                    self.set(i, j, c)
        return self

    def poly(self, pts, c):
        ys = [p[1] for p in pts]
        for y in range(int(min(ys)), int(max(ys)) + 1):
            xs = []
            for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
                if (y0 <= y < y1) or (y1 <= y < y0):
                    xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
            xs.sort()
            for a, b in zip(xs[::2], xs[1::2]):
                for x in range(round(a), round(b) + 1):
                    self.set(x, y, c)
        return self

    # -- compositing ----------------------------------------------------
    def stamp(self, rows, pal, x=0, y=0, flip=False):
        """Draw ASCII art; '.' and ' ' are transparent."""
        for j, row in enumerate(rows):
            if flip:
                row = row[::-1]
            for i, ch in enumerate(row):
                if ch not in '. ':
                    self.set(x + i, y + j, pal[ch])
        return self

    def blit(self, other, x=0, y=0, flip=False):
        for j in range(other.h):
            for i in range(other.w):
                c = other.px[j][other.w - 1 - i if flip else i]
                if c is not None:
                    self.set(x + i, y + j, c)
        return self

    def outline(self, c, diag=False):
        """Wrap everything drawn so far in a one-pixel outline."""
        near = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        if diag:
            near += [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        todo = [(x, y) for y in range(self.h) for x in range(self.w)
                if self.px[y][x] is None
                and any(self.get(x + a, y + b) is not None for a, b in near)]
        for x, y in todo:
            self.px[y][x] = c
        return self

    def recolor(self, table):
        g = Grid(self.w, self.h)
        g.px = [[table.get(c, c) if c else None for c in row] for row in self.px]
        return g

    def tint(self, c):
        g = Grid(self.w, self.h)
        g.px = [[c if v else None for v in row] for row in self.px]
        return g

    def flipped(self):
        g = Grid(self.w, self.h)
        g.px = [row[::-1] for row in self.px]
        return g

    def copy(self):
        g = Grid(self.w, self.h)
        g.px = [row[:] for row in self.px]
        return g

    def crop(self, x, y, w, h):
        g = Grid(w, h)
        for j in range(h):
            for i in range(w):
                g.px[j][i] = self.get(x + i, y + j)
        return g

    # -- text -----------------------------------------------------------
    def text(self, x, y, s, c, font=FONT5, gap=1, shade=None):
        for ch in s:
            glyph = font[ch]
            for j, row in enumerate(glyph):
                for i, bit in enumerate(row):
                    if bit == '#':
                        if shade:
                            self.set(x + i, y + j + 1, shade)
            for j, row in enumerate(glyph):
                for i, bit in enumerate(row):
                    if bit == '#':
                        self.set(x + i, y + j, c)
            x += len(glyph[0]) + gap
        return self

    # -- output ---------------------------------------------------------
    def rects(self):
        """Greedy-mesh into {colour: [(x, y, w, h), ...]}."""
        done = [[False] * self.w for _ in range(self.h)]
        out = {}
        for y in range(self.h):
            x = 0
            while x < self.w:
                c = self.px[y][x]
                if c is None or done[y][x]:
                    x += 1
                    continue
                w = 1
                while x + w < self.w and self.px[y][x + w] == c and not done[y][x + w]:
                    w += 1
                h = 1
                while y + h < self.h and all(
                        self.px[y + h][i] == c and not done[y + h][i]
                        for i in range(x, x + w)):
                    h += 1
                for j in range(y, y + h):
                    for i in range(x, x + w):
                        done[j][i] = True
                out.setdefault(c, []).append((x, y, w, h))
                x += w
        return out

    def svg(self, dx=0, dy=0):
        return ''.join(f'<path fill="{c}" d="{path(rs, dx, dy)}"/>'
                       for c, rs in self.rects().items())

    def png(self, name, k=8, bg='#0d1117'):
        from PIL import Image
        im = Image.new('RGB', (self.w, self.h), bg)
        for y in range(self.h):
            for x in range(self.w):
                c = self.px[y][x]
                if c:
                    im.putpixel((x, y), tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)))
        im.resize((self.w * k, self.h * k), 0).save(name)


def path(rects, dx=0, dy=0):
    """Rectangles as one path, using relative moves to stay small."""
    d, px, py = [], 0, 0
    for i, (x, y, w, h) in enumerate(rects):
        x, y = x + dx, y + dy
        d.append(f'M{x} {y}' if i == 0 else f'm{x - px} {y - py}'.replace(' -', '-'))
        d.append(f'h{w}v{h}h-{w}z')
        px, py = x, y
    return ''.join(d)


def textw(s, font=FONT5, gap=1):
    return sum(len(font[ch][0]) + gap for ch in s) - gap


def noise1(seed, n, knots, amp=1.0):
    """Smooth 1-D noise of length n."""
    r = random.Random(seed)
    k = [r.random() for _ in range(knots + 2)]
    out = []
    for i in range(n):
        t = i / n * knots
        a = int(t)
        f = t - a
        f = f * f * (3 - 2 * f)
        out.append((k[a] * (1 - f) + k[a + 1] * f) * amp)
    return out


def mix(a, b, t):
    pa = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    pb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(p + (q - p) * t):02x}' for p, q in zip(pa, pb))
