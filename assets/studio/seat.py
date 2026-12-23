"""The last picture: two chairs, two teas, and one of them is yours."""
import random

import crew
from me import PAL, part, side
from office import STEAM, tea
from pix import Grid
from reel import Reel, group, loop, put
from svg import Doc, rounded
from tones import HAZE, K, OK_, OK2, RED, RED2

T = 17
SEASON = True
LINES = [(2.2, 9.0, 'This seat is free.'), (9.6, 16.2, "Tea's on me.")]


def arch(w, h):
    """A doorway to a quiet evening."""
    g = Grid(w + 2, h + 2)
    half = w / 2
    def inside(x, y, pad):
        cx, r = half + .5, half - pad
        if y >= half:
            return abs(x - cx) <= r
        return ((x - cx) ** 2 + (y - half) ** 2) ** .5 <= r
    for y in range(h + 2):
        for x in range(w + 2):
            if inside(x, y, 0):
                g.set(x, y, K)
            if inside(x, y, 1) and y > 0:
                g.set(x, y, '#fffaf0' if x < half * 1.5 else '#e7ddcf')
            if inside(x, y, 5):
                g.set(x, y, K)
    v = Grid(w + 2, h + 2)
    band = [0, 14, 22, 29, 35, 40]
    for i, c in enumerate(HAZE):
        v.rect(0, band[i], w + 2, h, c)
    v.ellipse(half + 14, 36, 8, 8, '#fff6d8')
    r = random.Random(9)
    x = 0
    while x < w:
        bw, bh = r.randint(5, 10), r.randint(3, 9)
        v.rect(x, h - 13 - bh, bw, bh + 6, '#c9b7c9')
        if r.random() < .5:
            v.rect(x + 1, h - 15 - bh, 2, 2, '#b9a6ba')
        x += bw
    v.rect(0, h - 11, w + 2, 13, '#e6b98c').rect(0, h - 11, w + 2, 1, '#d6a377')
    for x0, top, k in ((half - 24, 21, 1), (half + 33, 32, .7)):
        v.line(x0, h, x0 + 2, top + 2, '#7a5a44', 2)
        for a, b in ((-11, 5), (-9, -2), (-4, -6), (4, -6), (10, -2), (11, 5), (-7, 9), (6, 9)):
            v.line(x0 + 2, top + 1, x0 + 2 + a * k, top + 1 + b * k * .8, '#4f7f4a', 2)
            v.line(x0 + 2, top, x0 + 2 + a * k, top + b * k * .8, '#86ad5c')
    for i in range(150):
        x, y = r.randrange(w), h - int(r.random() * 9)
        v.rect(x, y, 2, 2, r.choice(['#4f7f4a', '#3f6b44', RED, RED, '#ff8d57']))
    for y in range(h + 2):
        for x in range(w + 2):
            if inside(x, y, 6) and v.get(x, y):
                g.set(x, y, v.get(x, y))
    return g


def chair(left=False):
    """Side view; the sitter faces right."""
    g = Grid(30, 40)
    def c(t):
        t.rect(3, 2, 4, 36, '#8d5b34').rect(3, 2, 2, 36, '#b67c45').rect(20, 24, 3, 14, '#8d5b34')
        t.rect(3, 22, 21, 4, '#d79f62').rect(3, 25, 21, 1, '#8d5b34')
        t.rect(4, 19, 19, 3, RED).rect(4, 21, 19, 1, RED2)
    g.blit(part(30, 40, c))
    return g.flipped() if left else g


def low_table():
    g = Grid(50, 24)
    def t_(t):
        t.rect(3, 1, 44, 4, '#e2bb7c').rect(3, 1, 44, 1, '#f6dda6').rect(3, 4, 44, 1, '#bd8f55')
        t.line(10, 5, 14, 22, '#8a6240', 2).line(40, 5, 36, 22, '#8a6240', 2).rect(13, 14, 24, 2, '#8a6240')
    return g.blit(part(50, 24, t_))


def pot():
    """The teapot that never cools."""
    g = Grid(24, 19)
    def p(t):
        t.ellipse(11, 11, 6, 5, '#6f9fd0').rect(5, 14, 13, 3, '#6f9fd0').rect(8, 5, 7, 2, '#4f7bab').rect(11, 2, 2, 3, '#4f7bab')
        t.line(17, 12, 21, 7, '#6f9fd0', 2).line(4, 8, 2, 11, '#4f7bab', 1).line(2, 11, 4, 14, '#4f7bab', 1)
        t.rect(7, 8, 2, 4, '#b5cdea').rect(6, 16, 11, 1, '#4f7bab')
    return g.blit(part(24, 19, p))


def palm():
    g = Grid(44, 66)
    def leaves(t):
        for a, b in ((-17, 8), (-15, -3), (-8, -11), (1, -14), (9, -11), (16, -3), (17, 8), (-10, 14), (10, 14)):
            t.line(22, 30, 22 + a * .6, 28 + b * .8, OK2, 3).line(22 + a * .6, 28 + b * .8, 22 + a, 30 + b * 1.1, OK2, 2)
            t.line(22, 29, 22 + a * .6, 27 + b * .8, OK_, 1).line(22 + a * .6, 27 + b * .8, 22 + a, 29 + b * 1.1, OK_, 1)
        t.line(22, 30, 22, 50, '#7a5a44', 3)
    def tub(t):
        t.poly([(13, 49), (31, 49), (29, 63), (15, 63)], RED).rect(12, 47, 21, 4, RED).rect(12, 50, 21, 1, RED2)
        t.poly([(25, 51), (31, 51), (29, 63), (24, 63)], RED2)
    return g.blit(part(44, 66, leaves)).blit(part(44, 66, tub))


def build(name, small=False):
    W, H, BAR = (176 if small else 282), 76, 17
    d = Doc(W, H + BAR, 'I sit by an open door at sunset with two glasses of tea on the table. A helper hops off the other chair and offers it to you.')
    d.css('g,path,svg{transform-box:view-box}')
    r = Reel(d, T, still=6, key='s')
    d.defs.append(f'<clipPath id="sc"><path d="{rounded(W, H + BAR, 4)}"/></clipPath>')
    d.add('<g clip-path="url(#sc)">')
    mid = W // 2
    aw = 104 if small else 124
    d.add(put(mid - aw // 2 - 1, H - 74, arch(aw, 74)))
    if not small:
        d.add(put(6, H - 64, palm()), put(W - 50, H - 64, palm()))
    d.add(f'<path fill="{K}" d="M0 {H}h{W}v{BAR}h-{W}z"/><path fill="#3a3558" d="M0 {H}h{W}v2h-{W}z"/>')
    hat = Grid(16, 10).stamp(['....hsssd....', '....hsssd....', '....bbbbb....', '.hhhsssssssd.', '..dDDDDDDDd..'], PAL)
    d.add(put(6, H + 7, hat))
    for i, (a, b, s) in enumerate(LINES):
        markup, _ = r.type(f'sq{i}', s, 23, H + 6, a, '#fff4dc', K, '#e2bb7c')
        d.add(group(r.show([(a, b)]), markup))

    me, you = mid - 52, mid + 40            # the body, the left edge of the free chair
    d.add(put(me - 14, H - 39, chair()))
    hold = ((3, 7), (11, 4), 'tea')
    poses = [dict(sit=1, near=hold), dict(sit=1, near=((3, 5), (9, -5), 'tea'), nod=-1), dict(sit=1, near=hold, nod=1),
             dict(sit=1, near=((6, 5), (14, 2))), dict(sit=1, near=((6, 5), (15, 4)))]
    acts = [(0, 0), (1.0, 1), (1.8, 0)] + loop(2.4, 4.4, 4, [3, 4]) + [(4.4, 0), (6.4, 2), (6.7, 0), (7.0, 2), (7.3, 0), (8.6, 1), (9.4, 0)] \
        + [(11.4, 2), (11.7, 0), (13.0, 1), (13.9, 0)]
    # the glass is on the table while the hand is busy
    d.add(r.film([side(p) for p in poses], acts, me - 22, H - 63))
    d.add(put(you, H - 39, chair(True)))
    ty = H - 23
    d.add(put(mid - 25, ty, low_table()), put(mid - 13, ty - 16, pot()))
    d.add(group(r.show([(2.4, 4.4)]), put(mid - 22, ty - 9, tea())))
    d.add(put(mid + 14, ty - 9, tea()), d.strip('sv', STEAM, mid + 15, ty - 21, 1.6))

    # the helper gives up its seat
    kinds = [crew.bot(0, hat=SEASON), crew.bot(0, face='shut', hat=SEASON), crew.bot(1, hat=SEASON), crew.bot(0, arms_='up', face='happy', hat=SEASON),
             crew.bot(1, arms_='wave', face='happy', hat=SEASON)]
    seat_y, floor_y = H - 21 - 24, H - 24
    sx, fx = you + 4, you + 30
    hop = lambda t, a, b, up: [(round(t + .5 * k / 6, 3), round(a[0] + (b[0] - a[0]) * k / 6), round(a[1] + (b[1] - a[1]) * k / 6 - 4 * up * k / 6 * (1 - k / 6))) for k in range(7)]
    way = [(0, sx, seat_y)] + hop(1.7, (sx, seat_y), (fx, floor_y), 12) + hop(16.2, (fx, floor_y), (sx, seat_y), 16) + [(T, sx, seat_y)]
    cues = loop(0, 1.6, 2, [0, 1, 0]) + [(1.6, 2), (2.3, 0)] + loop(2.6, 4.6, 4, [3, 4]) + loop(4.6, 9.6, 2, [0, 0, 0, 1]) \
        + loop(9.6, 11.0, 4, [4, 3]) + loop(11.0, 16.1, 2, [0, 0, 1, 0, 0]) + [(16.1, 2), (16.8, 0)]
    d.add(group(r.move(way), r.film(kinds, cues, 0, 0)))
    d.add('</g>')
    return d.save(name)
