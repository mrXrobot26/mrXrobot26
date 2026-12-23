"""Everything in the room that isn't a person."""
import random

from me import part
from pix import Grid, mix
from tones import HAZE, K, OK_, OK2, PAL, PAPER, PAPER2, RED, RED2

WALL = ('#f0dfc4', '#e3cda9')            # plaster, upper half
WAIN = ('#8fb8a2', '#79a48f', '#5d8878')  # gloss paint, lower half
FLOOR = ('#4d7079', '#456670', '#3a5864')
WOOD = ('#d79f62', '#b67c45', '#8d5b34')
GRID = '#bfe0c4'


def wall(w, floor, h):
    """Two-tone plaster and a tiled floor."""
    g = Grid(w, h)
    split = floor - 36
    g.rect(0, 0, w, split, WALL[0]).rect(0, 0, w, 2, WALL[1])
    r = random.Random(5)
    for _ in range(26):      # worn plaster
        x, y = r.randrange(w), r.randrange(4, split - 3)
        g.rect(x, y, r.randint(2, 6), 1, WALL[1])
    g.rect(0, split, w, 2, WAIN[2]).rect(0, split + 2, w, floor - split - 2, WAIN[0])
    for _ in range(18):
        x, y = r.randrange(w), r.randrange(split + 5, floor - 6)
        g.rect(x, y, r.randint(2, 5), 1, WAIN[1])
    g.rect(0, floor - 4, w, 4, WAIN[2])
    g.rect(0, floor, w, h - floor, FLOOR[0])
    for i, y in enumerate((floor, floor + 6, floor + 14, floor + 24)):
        g.rect(0, y, w, 1, FLOOR[2])
    for x in range(-60, w + 60, 24):
        g.line(w / 2 + (x - w / 2) * .8, floor, w / 2 + (x - w / 2) * 1.12, h, FLOOR[2])
    return g


# ---- window ---------------------------------------------------------------
WIN = (54, 48)


def view():
    """What the blinds were hiding: hazy sky, palms, rooftops and red flowers."""
    w, h = WIN
    g = Grid(w, h)
    band = [0, 9, 16, 22, 27, 31]
    for i, c in enumerate(HAZE):
        g.rect(0, band[i], w, h - band[i], c)
    g.ellipse(13, 13, 5, 5, '#fff6d8')
    r = random.Random(4)
    x = 0
    while x < w:       # far rooftops
        bw, bh = r.randint(5, 9), r.randint(3, 9)
        g.rect(x, 35 - bh, bw, bh + 4, '#c3b3c9')
        if r.random() < .6:
            g.rect(x + 1, 35 - bh - 2, 2, 2, '#b3a2bd')
        x += bw
    g.rect(0, 35, w, h - 35, '#e6b98c').rect(0, 35, w, 1, '#d6a377')
    for x0, top, s in ((40, 10, 1), (29, 20, -1)):      # palms
        g.line(x0, 40, x0 + s, top + 2, '#7a5a44', 2)
        for a, b in ((-9, 4), (-7, -3), (-2, -6), (4, -5), (8, -1), (8, 5), (-5, 7), (4, 7)):
            k = 1 if x0 == 40 else .7
            g.line(x0 + s, top + 1, x0 + s + a * k, top + 1 + b * k * .8, '#4f7f4a', 2 if x0 == 40 else 1)
            g.line(x0 + s, top, x0 + s + a * k, top + b * k * .8, '#86ad5c')
    r = random.Random(8)
    for i in range(70):       # flame-red flowers along the sill
        x, y = r.randrange(w), h - 4 - int(r.random() * 8 * (1 - abs(x - 8) / 60))
        g.rect(x, y, 2, 2, r.choice(['#4f7f4a', '#3f6b44', RED, RED, '#ff8d57']))
    g.rect(0, h - 3, w, 3, '#3f6b44')
    return g


def frame():
    """Window frame with a hole in it."""
    w, h = WIN
    g = Grid(w + 10, h + 13)
    g.rect(1, 1, w + 8, h + 8, '#fffaf0').rect(1, h + 6, w + 8, 3, '#d9c9b4')
    for y in range(4, h + 4):
        for x in range(5, w + 5):
            g.px[y][x] = None
    g.rect(4, 3, w + 2, 1, K).rect(4, h + 4, w + 2, 1, K).rect(4, 3, 1, h + 2, K).rect(w + 5, 3, 1, h + 2, K)
    g.rect(w // 2 + 4, 4, 2, h, '#fffaf0').rect(w // 2 + 6, 4, 1, h, '#d9c9b4')
    g.rect(0, h + 9, w + 10, 3, '#fffaf0').rect(0, h + 11, w + 10, 1, '#cbb9a4')
    for x in range(w + 10):       # outline without filling the hole
        g.set(x, 0, K if 0 < x < w + 9 else None)
        g.set(x, h + 12, K)
    for y in range(1, h + 9):
        g.set(0, y, K), g.set(w + 9, y, K)
    return g


def blinds():
    w, h = WIN
    g = Grid(w, h)
    for y in range(0, h, 4):
        g.rect(0, y, w, 3, '#a9a4c4').rect(0, y, w, 1, '#c6c2da').rect(0, y + 3, w, 1, '#57527a')
    for x in (10, w - 11):
        g.rect(x, 0, 1, h, '#e6e2f0')
    g.rect(0, h - 3, w, 3, '#c6c2da')
    return g


def sill_plant(life):
    """0 is thirsty, 2 is in bloom."""
    g = Grid(20, 24)
    def pot(t):
        t.rect(6, 17, 8, 5, RED2).rect(5, 15, 10, 3, RED).rect(5, 15, 3, 2, PAL['o'])
    def leaves(t):
        if life == 0:
            t.line(9, 14, 7, 11, '#8a8a52').line(7, 11, 3, 13, '#8a8a52', 2).line(10, 14, 12, 11, '#77784a').line(12, 11, 16, 14, '#77784a', 2)
        else:
            up = 2 if life == 1 else 0
            for a, b in ((-5, 5 + up), (-2, 3 + up), (2, 4 + up), (6, 6 + up)):
                t.line(10, 14, 10 + a, b + 2, OK2, 2).line(10, 14, 9 + a, b + 2, OK_)
            if life == 2:
                for x, y in ((4, 5), (8, 3), (12, 4), (16, 7)):
                    t.rect(x - 1, y - 1, 3, 3, RED).set(x, y, '#ffd98a')
    g.blit(part(20, 24, leaves)).blit(part(20, 24, pot))
    return g


# ---- the big screen --------------------------------------------------------
SCR = (92, 44)


def bezel():
    w, h = SCR
    g = Grid(w + 8, h + 8)
    g.rect(1, 1, w + 6, h + 6, '#3a3558').rect(1, 1, w + 6, 1, '#5a5480').rect(3, 3, w + 2, h + 2, K)
    return g.outline(K)


def messy(f):
    """The spreadsheet that runs the place."""
    w, h = SCR
    g = Grid(w, h).rect(0, 0, w, h, '#f7fbf4')
    r = random.Random(11)
    rows = [[(r.random(), r.randint(2, 6)) for _ in range(12)] for _ in range(16)]
    for j in range(8):
        y = 10 + j * 5
        g.rect(0, y - 1, w, 1, GRID)
        for i in range(10):
            v, n = rows[(j + f * 3) % 16][i]
            x = 2 + i * 10
            if v < .1:
                g.rect(x - 1, y, 9, 4, '#f3b9a6')
            elif v < .2:
                g.rect(x - 1, y, 9, 4, '#fbe3a0')
            if v < .86:
                g.rect(x, y + 1, n, 2, '#8d93a8' if v > .1 else RED)
    for i in range(1, 10):
        g.rect(i * 10, 9, 1, h, GRID)
    g.rect(0, 0, w, 9, OK2).text(3, 1, 'FINAL_v7.xlsx', '#ffffff')
    g.rect(w - 9, 2, 5, 5, '#8cc79a')
    for k, (x, y) in enumerate([((8, 16), (48, 28), (56, 13)), ((52, 15), (12, 30), (50, 32)), ((28, 24), (58, 32), (6, 13))][f]):
        if k < 2:
            g.rect(x - 2, y - 2, 33, 11, RED).rect(x - 2, y + 8, 33, 1, RED2).text(x, y, '#REF!', '#ffffff')
    return g


LINE = [30, 28, 29, 25, 26, 22, 23, 19, 20, 15, 16, 12]


def app(stage, tick=0, alert=0):
    """stage 1 is the small first version on top of the old sheet; 2 is the finished screen."""
    w, h = SCR
    if stage == 1:
        g = messy(0).recolor({c: mix(c, '#5a5872', .55) for c in {p for row in messy(0).px for p in row}})
        def win(t):
            t.rect(20, 7, 52, 31, '#ffffff').rect(20, 7, 52, 7, '#3f6f8f').rect(22, 9, 3, 3, '#ffd98a')
            t.rect(24, 18, 20, 3, '#c9d3e4').rect(24, 23, 14, 3, '#c9d3e4').rect(24, 28, 18, 3, '#c9d3e4')
            t.rect(50, 19, 17, 12, OK_ if tick else '#f0c56a').rect(50, 30, 17, 1, OK2 if tick else '#c99a44')
            if tick:
                t.line(54, 25, 57, 28, '#ffffff', 2).line(57, 28, 63, 22, '#ffffff', 2)
            else:
                t.rect(53, 24, 11, 2, '#ffffff')
        return g.blit(part(w, h, win))
    g = Grid(w, h).rect(0, 0, w, h, '#f4f6fb')
    g.rect(0, 0, w, 8, '#3f6f8f').rect(3, 2, 4, 4, '#ffd98a').rect(10, 3, 16, 2, '#8fb4cc')
    g.rect(0, 8, 11, h - 8, '#dfe7f0')
    for y in (12, 18, 24, 30):
        g.rect(3, y, 5, 3, '#3f6f8f' if y == 12 else '#a9bccd')
    for i, c in enumerate(('#5fa56a', '#e2bb7c', '#8f88c4')):
        x = 14 + i * 26
        g.rect(x, 11, 23, 9, '#ffffff').rect(x, 11, 2, 9, c).rect(x + 5, 13, 8, 2, '#c9d3e4').rect(x + 5, 16, 13, 3, '#4a4f6e')
    g.rect(14, 23, 46, 18, '#ffffff')
    for y in (27, 32, 37):
        g.rect(16, y, 42, 1, '#e6ecf4')
    for i in range(11):
        x = 17 + i * 3.6
        g.line(x, LINE[i] + 8, x + 3.6, LINE[i + 1] + 8, OK_, 2)
    hx = 17 + (tick % 6) * 7.6
    g.rect(hx, LINE[min(11, round((hx - 17) / 3.6))] + 6, 4, 4, '#ffffff').rect(hx + 1, LINE[min(11, round((hx - 17) / 3.6))] + 7, 2, 2, OK2)
    for j in range(3):
        y = 24 + j * 6
        g.rect(64, y, 4, 4, OK_).set(65, y + 2, '#ffffff'), g.set(66, y + 1, '#ffffff')
        g.rect(71, y + 1, (16, 12, 14)[j], 2, '#a9bccd')
    if alert:
        ok = alert == 2
        def note(t):
            t.rect(52, 3, 37, 14, OK_ if ok else RED).rect(52, 16, 37, 1, OK2 if ok else RED2)
        g.blit(part(w, h, note))
        if ok:
            g.line(57, 9, 60, 12, '#ffffff', 2).line(60, 12, 66, 6, '#ffffff', 2).rect(71, 7, 14, 2, '#d9f0dc').rect(71, 11, 9, 2, '#d9f0dc')
        else:
            g.rect(59, 5, 2, 6, '#ffffff').rect(59, 13, 2, 2, '#ffffff').rect(67, 7, 18, 2, '#ffd0c0').rect(67, 11, 12, 2, '#ffd0c0')
    return g


# ---- table and what is on it ------------------------------------------------
def table(w, h=30):
    g = Grid(w + 2, h + 2)
    def top(t):
        t.rect(3, 1, w - 4, 5, WOOD[0]).rect(1, 3, w, 3, WOOD[0]).rect(1, 6, w, 4, WOOD[1]).rect(1, 9, w, 1, WOOD[2])
        r = random.Random(3)
        for _ in range(int(w / 9)):
            t.rect(r.randrange(6, w - 16), r.choice((2, 4)), r.randint(5, 12), 1, '#e4b57c')
    def legs(t):
        for x in (7, w - 11):
            t.rect(x, 10, 6, h - 11, WOOD[1]).rect(x + 4, 10, 2, h - 11, WOOD[2])
        t.rect(13, 12, w - 24, 4, WOOD[2])
    return g.blit(part(w + 2, h + 2, legs)).blit(part(w + 2, h + 2, top))


def tower(w, h, seed):
    """A stack of papers and folders that has been growing for years."""
    r = random.Random(seed)
    g = Grid(w + 8, h + 4)
    def pile(t):
        y = h + 2
        lean = 0
        while y > 4:
            lean = max(-2, min(2, lean + r.choice((-1, 0, 0, 1))))
            kind = r.random()
            thick = r.choice((2, 2, 3))
            x, ww = 4 + lean + r.randint(-1, 1), w + r.randint(-3, 0)
            if kind < .22:
                c = r.choice([('#e2bb7c', '#bd8f55'), ('#7f9fc4', '#5d7ba0'), (RED, RED2), ('#8fb8a2', '#6a9480')])
                t.rect(x, y - 3, ww, 3, c[0]).rect(x, y - 1, ww, 1, c[1])
                thick = 3
            else:
                t.rect(x, y - thick, ww, thick, PAPER).rect(x, y - 1, ww, 1, PAPER2)
                if r.random() < .3:
                    t.rect(x + (ww if r.random() < .5 else -2), y - 2, 2, 1, PAPER)
            y -= thick
        t.rect(5 + lean, y - 1, w - 3, 1, PAPER)
    return g.blit(part(w + 8, h + 4, pile))


STICKERS = [(3, 3, 7, 4, RED), (12, 2, 6, 5, '#ffd98a'), (21, 4, 8, 3, OK_), (4, 10, 5, 5, '#8f88c4'),
            (11, 9, 9, 4, '#ffffff'), (23, 9, 6, 6, '#7fb0cc'), (13, 15, 7, 3, '#e2bb7c')]


def laptop(glow=0):
    """Seen from behind: the lid and its stickers."""
    g = Grid(38, 26)
    def lid(t):
        t.rect(3, 2, 32, 20, '#c6c5da').rect(3, 2, 32, 1, '#e8e7f3').rect(33, 3, 2, 19, '#9f9dbb')
        for x, y, w, h, c in STICKERS:
            t.rect(x + 3, y + 2, w, h, c).rect(x + 3, y + 1 + h, w, 1, mix(c, K, .25))
    def base(t):
        t.rect(1, 22, 36, 2, '#9f9dbb')
    g.blit(part(38, 26, base)).blit(part(38, 26, lid))
    if glow:
        for x in range(2, 36):
            g.set(x, 0, '#fff3c4')
    return g


def tea(level=3):
    """A small glass of black tea, the way it should be."""
    g = Grid(9, 11)
    def glass(t):
        t.rect(1, 1, 7, 9, PAL['i']).rect(2, 9 - 2 * level, 5, 2 * level, PAL['a']).rect(5, 9 - 2 * level, 2, 2 * level, PAL['A'])
        t.rect(2, 2, 1, 6, '#ffffff')
    return g.blit(part(9, 11, glass))


STEAM = [Grid(7, 12).stamp(rows, {'#': '#fffaf0'}) for rows in (
    ['.......', '...#...', '..#....', '..#....', '...#...', '....#..', '....#..', '...#...', '..#....', '..#....', '...#...', '.......'],
    ['...#...', '..#....', '..#....', '...#...', '....#..', '....#..', '...#...', '..#....', '..#....', '...#...', '.......', '.......'],
    ['..#....', '..#....', '...#...', '....#..', '....#..', '...#...', '..#....', '..#....', '...#...', '.......', '.......', '.......'],
    ['..#....', '...#...', '....#..', '....#..', '...#...', '..#....', '..#....', '...#...', '....#..', '.......', '.......', '.......'],
)]


def pad(f=0):
    """The notebook, filling up."""
    g = Grid(17, 9)
    def book(t):
        t.poly([(4, 1), (15, 1), (12, 7), (1, 7)], PAPER)
        t.rect(1, 7, 12, 1, RED)
        for j in range(f):
            t.rect(5 - j, 2 + j * 2, (7, 5, 6)[j], 1, '#5a6fae')
    return g.blit(part(17, 9, book))


def the_file():
    """One sheet out of the whole pile."""
    g = Grid(20, 24)
    def s(t):
        t.rect(1, 1, 18, 22, '#ffffff').rect(1, 1, 18, 4, OK2)
        for y in range(5, 23, 4):
            t.rect(1, y, 18, 1, GRID)
        for x in (7, 13):
            t.rect(x, 5, 1, 18, GRID)
        for x, y, c in ((3, 7, '#8d93a8'), (9, 7, '#8d93a8'), (3, 11, '#8d93a8'), (15, 11, '#8d93a8'), (9, 15, '#8d93a8'), (3, 19, '#8d93a8'), (15, 19, '#8d93a8')):
            t.rect(x, y, 3, 1, c)
        t.rect(8, 9, 5, 4, RED)
    return g.blit(part(20, 24, s))


def phone():
    g = Grid(20, 12)
    def base(t):
        t.poly([(4, 4), (16, 4), (18, 10), (2, 10)], RED)
        t.rect(2, 10, 17, 1, RED2).rect(7, 6, 6, 3, '#ffe1cf')
    return g.blit(part(20, 12, base))


def handset_down():
    g = Grid(24, 7)
    def s(t):
        t.rect(3, 1, 18, 3, RED).rect(1, 1, 6, 5, RED).rect(17, 1, 6, 5, RED).rect(3, 1, 18, 1, PAL['o'])
    return g.blit(part(24, 7, s))


def bubble(f, tail='left', w=24):
    """Someone else is talking. Let them."""
    g = Grid(w + 2, 19)
    def b(t):
        t.rect(2, 1, w - 2, 12, PAPER).rect(1, 2, w, 10, PAPER)
        x = 5 if tail == 'left' else w - 7
        t.poly([(x, 12), (x + 5, 12), (x + (0 if tail == 'left' else 5), 17)], PAPER)
    g.blit(part(w + 2, 19, b))
    rows = [(14, 9), (8, 15), (16, 12)][f % 3]
    for j, n in enumerate(rows):
        g.rect(5, 4 + j * 4, n, 2, '#5a5480')
    return g


def chair_back():
    g = Grid(28, 26)
    def c(t):
        t.rect(2, 1, 24, 14, '#5d7f9a').rect(2, 1, 24, 2, '#7fa3bd').rect(3, 13, 22, 2, '#46637b')
        t.rect(5, 15, 3, 10, '#46637b').rect(20, 15, 3, 10, '#46637b')
    return g.blit(part(28, 26, c))


BULBS = [('#ff6b57', '#8f4a5c'), ('#ffd257', '#94805c'), ('#7fd0a0', '#5a8078'), ('#8fb4ff', '#646f9e')]


def lights(w, on, x0=0, gap=13, sag=5):
    """A string of small lamps, the only holiday thing on the wall."""
    g = Grid(w, 18)
    import math
    span = 44
    last = None
    for x in range(x0, w):
        y = 2 + round(sag * math.sin(math.pi * ((x - x0) % span) / span))
        g.set(x, y, '#4c5a4a')
        if last is not None and abs(y - last) > 1:
            g.set(x, (y + last) // 2, '#4c5a4a')
        last = y
    i = 0
    for x in range(x0 + 6, w - 3, gap):
        y = 3 + round(sag * math.sin(math.pi * ((x - x0) % span) / span))
        lit = (i % 2 == 0) == on
        c = BULBS[i % 4][0 if lit else 1]
        g.rect(x - 1, y, 3, 1, '#4c5a4a').rect(x - 1, y + 1, 3, 3, c).set(x, y + 4, c)
        if lit:
            g.set(x - 1, y + 1, '#ffffff')
        i += 1
    return g
