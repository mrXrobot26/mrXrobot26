"""Winter props: mountains, pines, cabin, gate, tree, snowman, boombox."""
import math
import random

from font import SIGN
from pix import Grid, noise1, textw
from sprites import K, PAL

SNOW = ['#ffffff', '#e3eefb', '#bdd3ee', '#8fb0db', '#6488bf', '#45669e']
PINE = {'far': ('#17305c', '#1d3b6b', '#24477c'), 'mid': ('#0f2f45', '#164257', '#7fa3cf'),
        'near': ('#0e3a3c', '#17564a', '#2a7c5c')}
WOOD = {'a': '#3a2134', 'b': '#5e3340', 'c': '#8a4c42', 'd': '#b8734f', 'e': '#e0a46c'}


def pine(g, cx, base, h, half, tones, snow=None, seed=0):
    """A stacked fir. tones = (dark, mid, light); snow = (bright, shade) or None."""
    r = random.Random(seed)
    dark, mid, light = tones
    tiers = max(2, round(h / 9))
    trunk = max(1, h // 12)
    g.rect(cx - trunk // 2 - (trunk > 1), base - max(2, h // 8), max(1, trunk), max(2, h // 8), WOOD['a'])
    foot = base - max(1, h // 10)
    for t in range(tiers - 1, -1, -1):
        y0 = foot - h + round(h * .80 * t / tiers)
        y1 = foot - round(h * .80 * (tiers - 1 - t) / tiers)
        w = half * (t + 1.15) / (tiers + .15)
        for y in range(y0, y1 + 1):
            k = (y - y0) / max(1, y1 - y0)
            e = w * k ** .85
            for x in range(-round(e), round(e) + 1):
                drop = abs(x) * .22 + r.random() * .9
                if y > y1 - (w * .22) + drop and abs(x) > 1 and k > .8:
                    continue
                c = mid if x < e * .15 else dark
                if x < -e * .45 and r.random() < .55:
                    c = light
                g.set(cx + x, y, c)
        if snow:
            for x in range(-round(w), round(w) + 1):
                if r.random() < .74:
                    yy = y1 - round(w * .16) - round((1 - abs(x) / (w + .01)) * 1.4)
                    if g.get(cx + x, yy):
                        g.set(cx + x, yy, snow[0] if x < w * .2 else snow[1])
    g.set(cx, foot - h, snow[0] if snow else mid)


def ridge(g, y0, y1, seed, knots, light, shade, rock, rshade):
    """A snow-capped range: every column is lit or shaded by its slope."""
    r = random.Random(seed)
    n = g.w
    pts, x = [], -10
    up = True
    while x < n + 20:
        pts.append((x, r.uniform(y0, y0 + (y1 - y0) * .38) if up else r.uniform(y0 + (y1 - y0) * .5, y1)))
        x += r.uniform(.6, 1.35) * knots
        up = not up
    top = []
    for i in range(n):
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            if ax <= i < bx:
                t = (i - ax) / (bx - ax)
                top.append((ay + (by - ay) * t + r.choice((-1, 0, 0, 0, 1)) * .5, by < ay))
                break
    for i, (t, rising) in enumerate(top):
        cap = 9 + 5 * math.sin(i * .9) + r.random() * 3
        for y in range(round(t), g.h):
            d = y - t
            streak = (i * 7 + y * 3) % 11 < 3 and d > 4
            if d < cap and not streak:
                c = light if rising else shade
            else:
                c = rock if rising else rshade
            g.set(i, y, c)
    return [round(t) for t, _ in top]


def snowbank(g, tops, tones, seed=0):
    """Fill below a height line with banded snow; tones run light to dark."""
    r = random.Random(seed)
    cuts = [0, 1, 4, 10, 19, 32]
    wob = [noise1(seed + 9 * k, g.w, 26, 1.0) for k in range(len(tones))]
    for x in range(g.w):
        for y in range(max(0, tops[x]), g.h):
            d = y - tops[x]
            k = 0
            for j in range(len(tones)):
                if d >= cuts[j] + (wob[j][x] - .5) * (2 + j * 2.4) * (j > 0):
                    k = j
            g.set(x, y, tones[k])


def snowcap(g, x0, x1, y, seed=0, depth=3, drip=True):
    """Settle snow along a horizontal edge at y (snow sits above it)."""
    r = random.Random(seed)
    bump = noise1(seed, x1 - x0, max(3, (x1 - x0) // 5), 2.2)
    n = x1 - x0
    for i in range(n):
        edge = min(i, n - 1 - i)
        h = depth + round(bump[i]) - (2 if edge == 0 else 1 if edge == 1 else 0)
        for j in range(h):
            g.set(x0 + i, y - 1 - j, SNOW[0] if j >= h - 2 else SNOW[1])
        if drip and r.random() < .5:
            g.set(x0 + i, y, SNOW[1])
            if r.random() < .3:
                g.set(x0 + i, y + 1, SNOW[2])


def icicles(g, x0, x1, y, seed, most=5, every=.35):
    r = random.Random(seed)
    x = x0
    while x < x1:
        if r.random() < every:
            n = r.randint(2, most)
            for j in range(n):
                g.set(x, y + j, SNOW[1] if j < n - 1 else SNOW[2])
                if j < n // 3:
                    g.set(x + 1, y + j, SNOW[2])
            x += 2
        x += 1


def planks(g, x, y, w, h, seed=0):
    r = random.Random(seed)
    g.rect(x, y, w, h, WOOD['c'])
    for j in range(h):
        if j % 4 == 3:
            g.rect(x, y + j, w, 1, WOOD['b'])
        elif j % 4 == 0:
            for i in range(w):
                if r.random() < .8:
                    g.set(x + i, y + j, WOOD['d'])
        for i in range(w):
            if r.random() < .05:
                g.set(x + i, y + j, WOOD['b'])


def cabin(x, y):
    """Log cabin, 58x54 grid; returns (grid, window rects)."""
    g = Grid(66, 60)
    bx, by, bw, bh = 8, 30, 50, 26
    for j in range(bh):
        k = j % 5
        c = (WOOD['e'], WOOD['d'], WOOD['c'], WOOD['c'], WOOD['a'])[k]
        g.rect(bx, by + j, bw, 1, c)
        g.rect(bx + bw - 8, by + j, 8, 1, (WOOD['d'], WOOD['c'], WOOD['b'], WOOD['b'], WOOD['a'])[k])
    for j in range(0, bh, 5):                      # log ends
        g.rect(bx - 2, by + j, 3, 4, WOOD['d']).rect(bx - 2, by + j + 1, 2, 2, WOOD['e'])
        g.rect(bx + bw - 1, by + j, 3, 4, WOOD['c'])
    # gable
    for j in range(17):
        half = 3 + j * 1.55
        g.rect(33 - half, 14 + j, half * 2, 1, WOOD['c'] if j % 4 else WOOD['a'])
    # chimney
    g.rect(47, 6, 8, 18, '#6b4a5c')
    for j in range(6, 24, 3):
        g.rect(47, j, 8, 1, '#4a3148')
        g.rect(47 + (j // 3 % 2) * 4, j, 1, 3, '#4a3148')
    g.rect(46, 5, 10, 2, '#86617a')
    snowcap(g, 46, 56, 5, 3, 2, False)
    # roof
    for j in range(22):
        half = 2 + j * 1.55
        for s in (-1, 1):
            for t in range(5):
                c = (SNOW[0], SNOW[0], SNOW[1], SNOW[2], SNOW[3])[t]
                if s > 0 and t < 3:
                    c = SNOW[min(4, t + 1)]
                g.rect(33 + s * half - (1 if s < 0 else 0), 9 + j + t, 3, 1, c)
    g.rect(31, 7, 5, 1, SNOW[0]).rect(30, 8, 7, 2, SNOW[0]).rect(31, 10, 5, 2, SNOW[1]).rect(32, 12, 3, 1, SNOW[2])
    # attic window
    g.ellipse(33, 23, 4, 4, WOOD['a']).ellipse(33, 23, 3, 3, '#ffd257')
    g.rect(33, 20, 1, 7, WOOD['a']).rect(30, 23, 7, 1, WOOD['a'])
    # windows
    wins = []
    for wx in (13, 41):
        g.rect(wx, 35, 13, 12, WOOD['a']).rect(wx + 1, 36, 11, 10, '#ffc64a')
        g.rect(wx + 1, 36, 11, 3, '#ffe08a').rect(wx + 6, 36, 1, 10, WOOD['a']).rect(wx + 1, 41, 11, 1, WOOD['a'])
        g.rect(wx - 1, 47, 15, 2, SNOW[0]).rect(wx - 1, 48, 15, 1, SNOW[2])
        wins.append((x + wx + 1, y + 36, 11, 10))
    # door with a wreath
    g.rect(28, 36, 11, 20, WOOD['a']).rect(29, 37, 9, 19, '#a3313f').rect(33, 37, 1, 19, '#7a2234')
    g.ellipse(33, 42, 3, 3, '#2f9e6a').ellipse(33, 42, 1, 1, '#a3313f').rect(32, 45, 3, 1, '#ffd257')
    g.set(36, 49, '#ffd257')
    return g, wins


def gate(sign='BESS GATES', year='2027'):
    """Timber gate, 112x108. Returns (grid, year plank grid)."""
    g = Grid(116, 110)
    def post(x):
        for j in range(20, 104):
            g.rect(x, j, 9, 1, WOOD['c'])
            g.rect(x, j, 2, 1, WOOD['e']).rect(x + 2, j, 2, 1, WOOD['d'])
            g.rect(x + 7, j, 2, 1, WOOD['b'])
        r = random.Random(x)
        for _ in range(16):
            j = r.randint(24, 98)
            g.rect(x + r.randint(2, 5), j, 1, r.randint(2, 5), WOOD['b'])
        # rope-bound ribbon
        for j in range(26, 100, 9):
            for i in range(9):
                yy = j + i // 2
                if yy + 3 <= 104:
                    g.rect(x + i, yy, 1, 3, PAL['r'] if i < 6 else PAL['R'])
    post(9)
    post(98)
    w = textw(sign, SIGN) + 16
    x0 = 58 - w // 2
    planks(g, x0, 8, w, 17, 4)
    g.rect(x0, 8, w, 1, WOOD['e']).rect(x0, 24, w, 1, WOOD['a'])
    g.text(58 - textw(sign, SIGN) // 2, 12, sign, '#fff4d6', SIGN, shade=WOOD['a'])
    for x in (x0 + 2, x0 + w - 4):
        for y in (10, 21):
            g.rect(x, y, 2, 2, WOOD['a'])
    g.outline(K)
    # snow last, so it sits on top of the outline
    snowcap(g, x0 - 1, x0 + w + 1, 8, 5, 4)
    icicles(g, x0 + 2, x0 + w - 2, 26, 8, 4, .22)

    pw = textw(year, SIGN) + 10
    p = Grid(pw + 2, 26)
    for cx in (7, pw - 6):
        for j in range(0, 6, 2):
            p.set(cx, j, '#ffd257'); p.set(cx + 1, j + 1, '#c98a24')
    planks(p, 1, 7, pw, 16, 2)
    p.rect(1, 7, pw, 1, WOOD['e'])
    p.text(6, 10, year, '#ffd257', SIGN, shade='#7a3b24')
    p.outline(K)
    snowcap(p, 1, pw + 1, 7, 12, 1, False)
    return g, p


BULBS = ['#ff5a5f', '#ffd257', '#57d9ff', '#7dffb0', '#ff8ad8']
DIMS = ['#8a2f45', '#8a6a35', '#2f6f95', '#3a8a6a', '#8a4a80']


def bulb(g, x, y, c, dim=False):
    g.rect(x, y, 2, 2, c)
    if not dim:
        g.set(x, y, '#ffffff')


def xmas_tree(h=64, half=25, seed=2):
    """The big tree. Returns (grid, [bulb positions], star centre)."""
    W, H = half * 2 + 10, h + 18
    g = Grid(W, H)
    cx, base = W // 2, H - 2
    r = random.Random(seed)
    g.rect(cx - 3, base - 9, 7, 9, WOOD['b']).rect(cx - 3, base - 9, 2, 9, WOOD['c'])
    foot = base - 7
    tiers = 5
    spots = []
    for t in range(tiers - 1, -1, -1):
        y0 = foot - h + round(h * .74 * t / tiers)
        y1 = foot - round(h * .74 * (tiers - 1 - t) / tiers)
        w = half * (t + 1.3) / (tiers + .3)
        for y in range(y0, y1 + 1):
            k = (y - y0) / max(1, y1 - y0)
            e = w * k ** .9
            for x in range(-round(e), round(e) + 1):
                scallop = (abs(x) * .18) + (1.6 if (x + 40) % 5 in (0, 1) else 0)
                if k > .75 and y > y1 - w * .18 + scallop:
                    continue
                c = '#1d6b4b' if x < e * .1 else '#14503f'
                if x < -e * .35:
                    c = '#2f8f62' if (x * 3 + y * 5) % 7 < 3 else '#247a55'
                if x > e * .6:
                    c = '#0e3a35'
                g.set(cx + x, y, c)
        # shadow under each tier
        for x in range(-round(w * .8), round(w * .8)):
            if g.get(cx + x, y1 + 1) and t < tiers - 1:
                g.set(cx + x, y1 + 1, '#0c3231')
        # snow on the boughs
        for x in range(-round(w), round(w) + 1):
            if (x * 5 + t * 3) % 9 < 5:
                yy = y1 - round(w * .2) + round(abs(x) * .16)
                if g.get(cx + x, yy) and abs(x) > w * .35:
                    g.set(cx + x, yy, SNOW[0]); g.set(cx + x, yy + 1, SNOW[2])
        # garland + bulbs
        n = max(2, round(w / 5))
        for i in range(n + 1):
            u = -1 + 2 * i / n
            bx, yb = cx + u * w * .62, y1 - w * .24 - (1 - u * u) * -2.2 - 3
            spots.append((round(bx), round(yb)))
        for i in range(-round(w * .7), round(w * .7)):
            u = i / (w * .7)
            yy = round(y1 - w * .24 + (1 - u * u) * 2.2 - 4)
            if g.get(cx + i, yy) and i % 2 == 0:
                g.set(cx + i, yy, '#ffd98a')
    g.outline(K)
    star = (cx, foot - h - 3)
    sx, sy = star
    for dx, dy in ((0, -5), (0, -4), (-1, -3), (0, -3), (1, -3), (-5, -2), (-4, -2), (-3, -2), (-2, -2), (-1, -2), (0, -2),
                   (1, -2), (2, -2), (3, -2), (4, -2), (5, -2), (-3, -1), (-2, -1), (-1, -1), (0, -1), (1, -1), (2, -1), (3, -1),
                   (-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0), (-2, 1), (-1, 1), (0, 1), (1, 1), (2, 1), (-3, 2), (-2, 2), (2, 2), (3, 2)):
        g.set(sx + dx, sy + dy, '#ffd257' if dx + dy < 1 else '#e0992c')
    g.set(sx - 1, sy - 2, '#fff7cf'); g.set(sx, sy - 3, '#fff7cf'); g.set(sx, sy - 2, '#fff7cf')
    return g, spots, star


def present(w, h, box, dark, ribbon, rdark):
    g = Grid(w + 4, h + 8)
    x, y = 2, 6
    g.rect(x, y, w, h, box).rect(x + w - 2, y, 2, h, dark).rect(x, y + h - 1, w, 1, dark)
    g.rect(x + w // 2 - 1, y, 2, h, ribbon).rect(x + w // 2, y, 1, h, rdark)
    g.rect(x - 1, y - 1, w + 2, 3, box).rect(x - 1, y + 1, w + 2, 1, dark).rect(x + w // 2 - 1, y - 1, 2, 3, ribbon)
    m = x + w // 2
    for dx, dy in ((-3, -3), (-2, -4), (-2, -3), (-3, -2), (-1, -2), (-2, -2), (2, -3), (1, -4), (1, -3), (2, -2), (0, -2), (1, -2), (-1, -3), (0, -3)):
        g.set(m + dx, y + dy, ribbon if dx < 0 else rdark)
    return g.outline(K)


def snowman(tilt=0, wave=0):
    """Frame 34x36; tilt slides the head, wave lifts a twig."""
    g = Grid(34, 36)
    cx = 16
    def balls(t):
        for (x, y, r) in ((cx, 27, 7), (cx + (tilt > 0) - (tilt < 0), 17, 5), (cx + tilt, 9, 4)):
            t.ellipse(x, y, r, r, SNOW[2]).ellipse(x - 1, y - 1, r - 1, r - 1, SNOW[0])
            t.ellipse(x + r // 2, y + r // 2, r // 3, r // 3, SNOW[1])
    b = Grid(34, 36); balls(b); g.blit(b.outline(K))
    hx = cx + tilt
    # twigs
    g.line(cx - 5, 16, cx - 11, 13 - wave, WOOD['b']); g.line(cx - 9, 14 - wave, cx - 12, 16 - wave, WOOD['b'])
    g.line(cx + 5, 16, cx + 11, 10 + wave, WOOD['b']); g.line(cx + 9, 12 + wave, cx + 12, 13 + wave, WOOD['b'])
    # face, scarf, buttons
    g.rect(hx - 2, 8, 1, 2, K).rect(hx + 1, 8, 1, 2, K)
    g.rect(hx, 10, 4, 1, '#ff9a3d'); g.set(hx, 11, '#d9702a'); g.set(hx + 1, 11, '#d9702a')
    g.rect(hx - 4, 13, 9, 2, '#2f9e6a').rect(hx - 4, 14, 9, 1, '#1d6b4b').rect(hx + 3, 15, 2, 5, '#2f9e6a').rect(hx + 3, 19, 2, 1, '#ffd257')
    for y in (18, 24, 28):
        g.rect(cx, y, 1, 1, K)
    # hat
    h = Grid(34, 36)
    h.rect(hx - 3, 0, 7, 5, '#33284d').rect(hx - 5, 4, 11, 2, '#33284d').rect(hx - 3, 3, 7, 1, PAL['r']).rect(hx - 2, 0, 1, 3, '#57457a')
    g.blit(h.outline(K))
    return g


def boombox(big):
    """A cassette deck whose cones kick on the beat. 26x19."""
    g = Grid(28, 20)
    g.rect(5, 1, 18, 1, '#57457a').rect(4, 2, 1, 3, '#57457a').rect(23, 2, 1, 3, '#57457a')
    g.rect(2, 5, 24, 13, '#e0343f').rect(2, 5, 24, 1, '#ff6f60').rect(2, 17, 24, 1, '#a81c38').rect(25, 5, 1, 13, '#a81c38')
    for cx in (7, 20):
        g.ellipse(cx, 12, 4, 4, '#241b36')
        if big:
            g.ellipse(cx, 12, 3, 3, '#cfe0f4').ellipse(cx, 12, 1, 1, '#241b36')
        else:
            g.ellipse(cx, 12, 2, 2, '#9db7da'); g.set(cx, 12, '#241b36')
    g.rect(12, 9, 4, 3, '#0f1a36').rect(12, 13, 4, 3, '#ffd257').rect(13, 14, 2, 1, '#241b36')
    for i, x in enumerate((12, 13, 14, 15)):
        hgt = (2, 3, 1, 2)[i] if big else (1, 1, 2, 1)[i]
        g.rect(x, 12 - hgt, 1, hgt, '#8affb4')
    g.rect(11, 6, 2, 1, '#ffd257').rect(14, 6, 2, 1, '#8affb4')
    return g.outline(K)


def moon(r=13):
    g = Grid(r * 2 + 3, r * 2 + 3)
    c = r + 1
    g.ellipse(c, c, r, r, '#fff3cf').ellipse(c + 2, c + 2, r - 2, r - 2, '#fbe3ac').ellipse(c - 1, c - 1, r - 3, r - 3, '#fff3cf')
    for x, y, s in ((-5, -3, 3), (4, 5, 2), (5, -6, 2), (-3, 6, 2), (0, 1, 1)):
        g.ellipse(c + x, c + y, s, s, '#ecd29a'); g.ellipse(c + x + 1, c + y + 1, max(1, s - 1), max(1, s - 1), '#f4dda8')
    return g


def lantern():
    g = Grid(13, 19)
    g.rect(6, 1, 1, 3, '#57457a').rect(3, 4, 7, 2, '#33284d').rect(4, 6, 5, 7, '#ffc64a').rect(5, 7, 3, 4, '#fff3cf')
    g.rect(4, 6, 1, 7, '#33284d').rect(8, 6, 1, 7, '#33284d').rect(3, 13, 7, 2, '#33284d')
    g.outline(K)
    snowcap(g, 3, 10, 4, 1, 1, False)
    return g
