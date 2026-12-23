"""Santa Claude: a terminal in a Santa suit. Original character, drawn as a jointed puppet."""
from pix import Grid

K = '#1a1230'
PAL = {
    'k': K,
    'r': '#e0343f', 'R': '#a81c38', 'p': '#ff6f60',
    'w': '#ffffff', 's': '#cfe0f4', 'S': '#9db7da',
    'c': '#ecd9ae', 'C': '#c0a077', 'h': '#fff4d6',
    'n': '#0f1a36', 'N': '#1a2a52',
    'g': '#8affb4', 'G': '#35b873',
    'b': '#241b36', 'y': '#ffd257', 'Y': '#c98a24',
    'm': '#2f9e6a', 'M': '#1d6b4b',
    'o': '#2b2140', 'O': '#57457a',
    'e': '#ff5a5f',
}

HEAD = [
    '.hhhhhhhhhhhhhhhhhhhhhh.',
    'hccccccccccccccccccccccC',
    'hcnnnnnnnnnnnnnnnnnnnncC',
    'hcnnnnnnnnnnnnnnnnnnnncC',
    'hcnnNNNNNNNNNNNNNNNNnncC',
    'hcnnNNNNNNNNNNNNNNNNnncC',
    'hcnnNNNNNNNNNNNNNNNNnncC',
    'hcnnNNNNNNNNNNNNNNNNnncC',
    'hcnnNNNNNNNNNNNNNNNNnncC',
    'hcnnNNNNNNNNNNNNNNNNnncC',
    'hcnnnnnnnnnnnnnnnnnnnncC',
    'hcnnnnnnnnnnnnnnnnnnnncC',
    'hccccccccccccccccccccccC',
    'cccccccccccccccccccccccC',
    '.CCCCCCCCCCCCCCCCCCCCCC.',
]

# Eyes sit on a 14x5 strip inside the screen.
FACES = {
    'happy': ['..g.......g...',
              '.ggg.....ggg..',
              'gg.gg...gg.gg.',
              'g...g...g...g.',
              '..............'],
    'laugh': ['gg.........gg.',
              '.ggg.....ggg..',
              '...gg...gg....',
              '.ggg.....ggg..',
              'gg.........gg.'],
    'open':  ['.ggg.....ggg..',
              '.ghg.....ghg..',
              '.ggg.....ggg..',
              '.ggg.....ggg..',
              '..............'],
    'blink': ['..............',
              '..............',
              '..............',
              'ggggg...ggggg.',
              '..............'],
    'wink':  ['..........g...',
              '.........ggg..',
              '........gg.gg.',
              'ggggg...g...g.',
              '..............'],
    'prompt': ['gg............',
               '.ggg..........',
               '...gg.........',
               '.ggg..........',
               'gg......ggggg.'],
    'sleep': ['..............',
              'g...g...g...g.',
              'gg.gg...gg.gg.',
              '.ggg.....ggg..',
              '..............'],
}

HAT = [
    '............rrrrrrr...........',
    '.........rrrrrrrrrrrr.........',
    '.......rrpprrrrrrrrrrrr.......',
    '......rpprrrrrrrrrrrrrrrr.....',
    '.....rpprrrrrrrrrrrrrrrrrr....',
    '....rpprrrrrrrrrrrrRRRrrrrr...',
    '....rprrrrrrrrrrrrrR..RRrrr...',
    '...rpprrrrrrrrrrrrrR....Rrwww.',
    '...rrrrrrrrrrrrrrrRR....wwwwww',
    '...rrrrrrrrrrrrrrrRR....wwwwww',
    '...RRRRRRRRRRRRRRRRR....swwwws',
    '.........................ssss.',
]
HAT_UP = [
    '....................www.......',
    '..................rwwwww......',
    '..............rrrrrwwwww......',
    '............rrrrrrrswwws......',
    '..........rrrrrrrrRRsss.......',
    '........rrpprrrrrrrR..........',
    '......rrpprrrrrrrrRR..........',
    '.....rpprrrrrrrrrrRR..........',
    '....rpprrrrrrrrrrrrR..........',
    '...rrprrrrrrrrrrrrRR..........',
    '...rrrrrrrrrrrrrrrRR..........',
    '...RRRRRRRRRRRRRRRRR..........',
]
BRIM = [
    '..wwwwwwwwwwwwwwwwwwwwwwwww..',
    '.wwwwwwwwwwwwwwwwwwwwwwwwwww.',
    'wwwwwwwwwwwwwwwwwwwwwwwwwwwww',
    'wwwwwwwwwwwwwwwwwwwwwwwwwwwww',
    'wwwwwwwwwwwwwwwwwwwwwwwwwwwww',
    'wwwwwwwwwwwwwwwwwwwwwwwwwwwws',
    'wwwwwwwwwwwwwwwwwwwwwwwwwwwws',
    'swwwwsswwwwsswwwwsswwwwsswwss',
    '.ssss..ssss..ssss..ssss..sss.',
]
TINY = {      # embroidery on the brim
    'C': ['###', '#..', '#..', '#..', '###'], 'L': ['#..', '#..', '#..', '#..', '###'],
    'A': ['###', '#.#', '###', '#.#', '#.#'], 'U': ['#.#', '#.#', '#.#', '#.#', '###'],
    'D': ['##.', '#.#', '#.#', '#.#', '##.'], 'E': ['###', '#..', '##.', '#..', '###'],
}

HEAD_BACK = [
    '.hhhhhhhhhhhhhhhhhhhhhh.',
    'hccccccccccccccccccccccC',
    'hccccccccccccccccccccccC',
    'hcccCCCCCCCCCCCCCCCCcccC',
    'hccCccccccccccccccccCccC',
    'hccCcbbbbbbbbbbbbbbcCccC',
    'hccCccccccccccccccccCccC',
    'hccCcbbbbbbbbbbbbbbcCccC',
    'hccCccccccccccccccccCccC',
    'hccCcbbbbbbbbbbbbbbcCccC',
    'hccCccccccccccccccccCccC',
    'hcccCCCCCCCCCCCCCCCCcccC',
    'hccccccccccccccccccccccC',
    'cccccccccccccccccccccccC',
    '.CCCCCCCCCCCCCCCCCCCCCC.',
]
HEAD_SIDE = [      # faces right
    '........hhhhhhhhhhhhhh..',
    '......hhccccccccChhhhhh.',
    '....hhcccccccccCChccccnn',
    '..hhccccccccccccChcccnnn',
    '.hcccccccccccccCChccnnGn',
    '.hccCCCCCccccccCChccnngn',
    '.hcccccccccccccCChccnngn',
    '.hccCCCCCccccccCChccnngn',
    '.hcccccccccccccCChccnnGn',
    '.cCCcccccccccccCChcccnnn',
    '...CCCcccccccccCChccccnn',
    '......CCCccccccCChcccccn',
    '.........CCCCCCCChccccc.',
    '................CCcccC..',
    '..................CCC...',
]
BEARD_SIDE = [
    '........wwww.',
    '......wwwwwww',
    '....wwwwwwwww',
    '...wwwwwwwwww',
    '...wwwwwwwwws',
    '...swwwwwwww.',
    '....swwwwwws.',
    '.....swwwwws.',
    '......swwws..',
    '.......sss...',
]

BEARD = [
    'ww..................ww',
    'www................www',
    'wwwww............wwwww',
    'wwwwwwwwwwwwwwwwwwwwww',
    'wwwwwwwwwwwwwwwwwwwwww',
    'swwwwwwwwwwwwwwwwwwwws',
    '.swwwwwwwwwwwwwwwwwws.',
    '..wwwwwwswwwwswwwwww..',
    '..swwwwwswwwwswwwwws..',
    '...sswwwwswwswwwwss...',
    '.....sswwwwwwwwss.....',
    '........swwwws........',
    '..........ss..........',
]
STACHE = [
    '...wwwww..wwwww...',
    '.wwwwwwwwwwwwwwww.',
    'wwwwwwwwwwwwwwwwww',
    'wwwwwwwsSSswwwwwww',
    '.ssss........ssss.',
]

TORSO = [
    '..rrrrrrwwwwrrrrrr..',
    '.rrrrrrrwwwwrrrrrrR.',
    'rrrrrrrrwwwwrrrrrrrR',
    'rrrrrrrrwwwwrrrrrrRR',
    'rrrrrrrrwwwwrrrrrrRR',
    'rrrrrrrrwwwwrrrrrrRR',
    'rrrrrrrrwwwwrrrrrRRR',
    'bbbbbbbyyyyyybbbbbbb',
    'bbbbbbbyYbbyYbbbbbbb',
    'bbbbbbbyyyyyYbbbbbbb',
    'rrrrrrrrwwwwrrrrrRRR',
    'wwwwwwwwwwwwwwwwwwws',
    'swwwswwwwswwwwswwwss',
]

TORSO_BACK = [r.replace('w', 'r') if i < 11 else r for i, r in enumerate([
    '..rrrrrrrrrrrrrrrr..',
    '.rrrrrrrrrrrrrrrrrR.',
    'rrrrrrrrrRrrrrrrrrrR',
    'rrrrrrrrrRrrrrrrrrRR',
    'rrrrrrrrrRrrrrrrrrRR',
    'rrrrrrrrrRrrrrrrrrRR',
    'rrrrrrrrrRrrrrrrrRRR',
    'bbbbbbbbbbbbbbbbbbbb',
    'bbbbbbbbbbbbbbbbbbbb',
    'bbbbbbbbbbbbbbbbbbbb',
    'rrrrrrrrrRrrrrrrrRRR',
    'wwwwwwwwwwwwwwwwwwws',
    'swwwswwwwswwwswwwwss',
])]
TORSO_SIDE = [
    '...rrrrrrrr...',
    '..rrrrrrrrrr..',
    '.rrrrrrrrrrrR.',
    '.rrrrrrrrrrrRR',
    'rrrrrrrrrrrrRR',
    'rrrrrrrrrrrrRR',
    'rrrrrrrrrrrrRR',
    'bbbbbbbbbbbbyy',
    'bbbbbbbbbbbbyy',
    'bbbbbbbbbbbbyy',
    'rrrrrrrrrrrrRR',
    'wwwwwwwwwwwwws',
    'swwwswwwswwwss',
]

BOOT = [      # toe points right
    'wwwwww..',
    'ooOOoo..',
    'ooooooo.',
    'oooooooo',
]
BOOT_FRONT = [
    'wwwwww',
    'oOOooo',
    'oooooo',
    'oooooo',
]


def _part(w, h, draw, outline=True):
    g = Grid(w, h)
    draw(g)
    return g.outline(K) if outline else g


MASK = {
    4: ['.##.', '####', '####', '.##.'],
    5: ['.###.', '#####', '#####', '#####', '.###.'],
    6: ['.####.', '######', '######', '######', '######', '.####.'],
}


def dab(g, x, y, size, c):
    """One brush mark; (x, y) is its centre."""
    o = size // 2
    for j, row in enumerate(MASK[size]):
        for i, b in enumerate(row):
            if b == '#':
                g.set(round(x) - o + i, round(y) - o + j, c)


def limb(g, pts, base, dark):
    """A bendy limb through pts, lit from the upper left."""
    seq = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(1, int(max(abs(x1 - x0), abs(y1 - y0)) * 2))
        seq += [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n) for i in range(n + 1)]
    for x, y in seq:
        dab(g, x, y, 5, dark)
    for x, y in seq:
        dab(g, x, y, 4, base)


def baba(p, W=60, H=72):
    """Draw one pose. Arm and foot coordinates are relative to the hips' centre."""
    g = Grid(W, H)
    view = p.get('view', 'front')
    cx, ground = W // 2 + p.get('dx', 0), H - 4
    dy = p.get('dy', 0)
    hip = ground - 11 + dy
    hx, hy = p.get('head', (0, 0))
    lean = p.get('lean', 0)
    narrow = view in ('left', 'right')

    def leg(side):
        fx, lift, toe = p['legL' if side < 0 else 'legR']
        fy = 7 - dy - lift
        bend = max(0, 7 - (fx * fx * .3 + fy * fy) ** .5) * .6
        kx, ky = (side * 5 + fx) / 2 + side * bend, fy / 2 - bend * .2
        def draw(t):
            limb(t, [(cx + side * (2 if narrow else 5), hip), (cx + kx, hip + ky), (cx + fx, hip + fy)],
                 PAL['r'], PAL['R'])
            x, y = cx + fx, hip + fy
            if toe == 0:
                t.stamp(BOOT_FRONT, PAL, x - 3, y)
            else:
                t.stamp(BOOT, PAL, x - (3 if toe > 0 else 4), y, flip=toe < 0)
        return _part(W, H, draw)

    def arm(side):
        elbow, hand = p['armL' if side < 0 else 'armR']
        reach = 0 if narrow else side * 9
        sh = (cx + reach + lean, hip - 9)
        el = (cx + elbow[0] + lean, hip + elbow[1])
        ha = (cx + hand[0] + lean, hip + hand[1])
        def draw(t):
            limb(t, [sh, el, ha], PAL['r'], PAL['R'])
            ux, uy = ha[0] - el[0], ha[1] - el[1]
            n = max(1, (ux * ux + uy * uy) ** .5)
            ux, uy = ux / n, uy / n
            dab(t, *ha, 6, PAL['s'])
            dab(t, ha[0] - .5, ha[1] - .5, 5, PAL['w'])
            mx, my = ha[0] + ux * 4.4, ha[1] + uy * 4.4
            dab(t, mx, my, 6, PAL['M'])
            dab(t, mx - .5, my - .5, 5, PAL['m'])
        return _part(W, H, draw)

    back = p.get('behind', '')
    under = p.get('under') or view == 'back'
    for side, key in ((-1, 'L'), (1, 'R')):
        if key in back:
            g.blit(arm(side))
    g.blit(leg(-1)).blit(leg(1))

    top = hip - 25 + hy
    left = cx - 12 + lean + hx
    art = {'front': TORSO, 'back': TORSO_BACK}.get(view, TORSO_SIDE)
    g.blit(_part(W, H, lambda t: t.stamp(art, PAL, cx - len(art[0]) // 2 + lean // 2, hip - 11,
                                         flip=view == 'left')))
    for side, key in ((-1, 'L'), (1, 'R')):
        if key not in back and under:
            g.blit(arm(side))

    def head(t):
        if view == 'front':
            t.stamp(HEAD, PAL, left, top)
            t.stamp(FACES[p.get('face', 'happy')], PAL, left + 5 + p.get('look', 0), top + 4)
        elif view == 'back':
            t.stamp(HEAD_BACK, PAL, left, top)
        else:
            t.stamp(HEAD_SIDE, PAL, left, top, flip=view == 'left')
    g.blit(_part(W, H, head))

    sway = p.get('beard', 0)
    if view == 'front':
        def beard(t):
            for j, row in enumerate(BEARD):
                t.stamp([row], PAL, left + 1 + round(sway * j / 8), top + 8 + j)
        g.blit(_part(W, H, beard))
        g.stamp(STACHE, PAL, left + 3, top + 10)
        g.rect(left + 11, top + 10, 2, 2, PAL['e'])
    elif narrow:
        x = left + 14 if view == 'right' else left - 3
        g.blit(_part(W, H, lambda t: t.stamp(BEARD_SIDE, PAL, x, top + 9, flip=view == 'left')))

    hat = p.get('hat', 'R')
    def cap(t):
        art = HAT_UP if hat in 'ul' else HAT
        if hat in 'Ru':
            t.stamp(art, PAL, left + 1, top - 16)
        else:
            t.stamp(art, PAL, left - 7, top - 16, flip=True)
    g.blit(_part(W, H, cap))
    g.blit(_part(W, H, lambda t: t.stamp(BRIM, PAL, left - 2, top - 6)))
    if view == 'front':
        for i, ch in enumerate('CLAUDE'):
            g.stamp(TINY[ch], {'#': '#b81f38'}, left + 1 + i * 4, top - 5)

    for side, key in ((-1, 'L'), (1, 'R')):
        if key not in back and not under:
            g.blit(arm(side))
    return g


STAND = dict(legL=(-5, 0, -1), legR=(5, 0, 1),
             armL=((-14, -5), (-13, 0)), armR=((14, -5), (13, 0)))


def pose(**kw):
    d = dict(STAND)
    d.update(kw)
    return d


def mirror(p):
    """The same move, danced to the other side."""
    d = dict(p)
    swap = lambda pair: tuple((-x, y) for x, y in pair)
    flip = lambda leg: (-leg[0], leg[1], -leg[2])
    d['armL'], d['armR'] = swap(p['armR']), swap(p['armL'])
    d['legL'], d['legR'] = flip(p['legR']), flip(p['legL'])
    for k in ('dx', 'lean', 'beard', 'look'):
        d[k] = -p.get(k, 0)
    d['hat'] = {'R': 'L', 'L': 'R', 'u': 'l', 'l': 'u'}[p.get('hat', 'R')]
    d['behind'] = p.get('behind', '').translate(str.maketrans('LR', 'RL'))
    d['view'] = {'left': 'right', 'right': 'left'}.get(p.get('view'), p.get('view', 'front'))
    return d


# Sixteen frames, two seconds, four beats at 120 bpm.
_step = [
    pose(dx=-2, dy=2, lean=-1, hat='R', beard=1, face='happy',
         armL=((-17, -12), (-19, -18)), armR=((15, -8), (17, -2)),
         legL=(-6, 0, -1), legR=(8, 0, 1)),
    pose(dx=-4, dy=0, lean=-2, hat='R', beard=2, face='happy',
         armL=((-17, -13), (-20, -21)), armR=((15, -6), (19, -1)),
         legL=(-3, 0, -1), legR=(12, 4, 1)),
    pose(dx=-3, dy=-1, lean=-1, hat='u', beard=1, face='happy',
         armL=((-17, -12), (-20, -18)), armR=((15, -7), (18, -4)),
         legL=(-3, 0, -1), legR=(10, 3, 1)),
    pose(dx=-1, dy=1, lean=0, hat='l', beard=0, face='happy',
         armL=((-16, -5), (-15, -9)), armR=((16, -5), (15, -9)),
         legL=(-5, 0, -1), legR=(6, 0, 1)),
]
_jump = [
    pose(dy=4, face='blink', hat='R', head=(0, 1),
         armL=((-15, -5), (-17, 0)), armR=((15, -5), (17, 0)),
         legL=(-7, 0, -1), legR=(7, 0, 1)),
    pose(dy=-5, face='laugh', hat='R', head=(0, -1),
         armL=((-17, -13), (-19, -21)), armR=((17, -13), (19, -21)),
         legL=(-6, 4, -1), legR=(6, 4, 1)),
    pose(dy=-8, face='laugh', hat='u', head=(0, -1),
         armL=((-17, -13), (-20, -21)), armR=((17, -13), (20, -21)),
         legL=(-11, 9, -1), legR=(11, 9, 1)),
    pose(dy=1, face='happy', hat='u', beard=0,
         armL=((-15, -9), (-19, -13)), armR=((15, -9), (19, -13)),
         legL=(-7, 0, -1), legR=(7, 0, 1)),
]
_spin = [
    pose(view='left', hat='R', armL=((-5, -7), (-10, -10)), armR=((-2, -5), (-9, -4)),
         legL=(-3, 0, -1), legR=(3, 1, -1), behind='L', dy=-1),
    pose(view='back', hat='R', armL=((-14, -9), (-17, -14)), armR=((14, -9), (17, -14)),
         legL=(-4, 1, 0), legR=(4, 0, 0), dy=-2),
    pose(view='right', hat='L', armL=((2, -5), (9, -4)), armR=((5, -7), (10, -10)),
         legL=(-3, 1, 1), legR=(3, 0, 1), behind='R', dy=-1),
    pose(dy=2, face='prompt', hat='R', lean=1, beard=1,
         armL=((-14, -7), (-9, -2)), armR=((17, -12), (20, -19)),
         legL=(-6, 0, -1), legR=(9, 0, 1)),
]
DANCE = _step + [mirror(p) for p in _step] + _jump + _spin


# ---------------------------------------------------------------- small cast

MINI = [           # torso-up, faces right, hat tail streams behind
    '..............rrrr......',
    '...........rrrprrrr.....',
    '.ww..rrrrrrrrprrrrrr....',
    'wwwwrrrrrrrrrrrrrrrrr...',
    'wwwwRRRRRRrrrrrrrrrrr...',
    '.ss......wwwwwwwwwwwww..',
    '.........wwwwwwwwwwwww..',
    '.........sswwsswwsswws..',
    '..........cnnnnnnnnnn...',
    '..........cnngnnngnnn...',
    '..........cnngnnngnnn...',
    '..........cnnnnnnnnnn...',
]
MINI_BEARD = [
    '..........wwwwwwewwww...',
    '..........wwwwwwwwwww...',
    '......rrrrswwwwwwwwws...',
    '.....rrrrrrswwwwwwws....',
    '....rrrrrrrrswwwwsr.....',
    '....rrrrrrrrrsssrrr.....',
    '....bbbbbbbbbyybbbb.....',
    '....rrrrrrrrrrrrrrr.....',
    '....wwwwwwwwwwwwwww.....',
]
MINI_SCARF = [
    '..........CCCCCCCCCC....',
    '.......yyyyyyyyyyyyy....',
    '.....yyyyYYYYYYYYYYy....',
    '....yyy.rrrrrrrrrrr.....',
    '.......rrrrrrrrrrrr.....',
    '.......rrrrrrrrrrrr.....',
    '.......bbbbbbbyybbb.....',
    '.......rrrrrrrrrrrr.....',
    '.......wwwwwwwwwwww.....',
]
MINI_LEGS = [
    '.....RRR.....rrr........',
    '......ooo.....ooo.......',
    '......oooo....oooo......',
]
ELF = {**PAL, 'r': '#2f9e6a', 'R': '#1d6b4b', 'p': '#5fd39a', 'g': '#ffd98a', 'G': '#c98a24',
       'm': '#e0343f', 'M': '#a81c38', 'y': '#ff6f60', 'Y': '#a81c38'}


def shear(g, slope, pivot):
    """Tilt a sprite by sliding its columns, so every pixel stays on the grid."""
    out = Grid(g.w, g.h)
    for x in range(g.w):
        d = round((x - pivot) * slope)
        for y in range(g.h):
            if g.px[y][x]:
                out.set(x, y + d, g.px[y][x])
    return out


def mini(kind='santa', arms='poles', blink=False):
    """A 34x34 helper, standing on y=28."""
    pal = PAL if kind == 'santa' else ELF
    g = Grid(34, 34)
    ox, oy = 4, 2
    rows = [r.replace('g', 'n') if blink and i == 9 else r for i, r in enumerate(MINI)]
    if blink:
        rows[10] = rows[10].replace('gnnng', 'gnnng')
    def body(t):
        t.stamp(MINI_LEGS, pal, ox, oy + 21)
        t.stamp(MINI_BEARD if kind == 'santa' else MINI_SCARF, pal, ox, oy + 12)
        t.stamp(rows, pal, ox, oy)
    g.blit(_part(34, 34, body))
    def arm(t):
        if arms == 'up':
            t.rect(ox + 5, oy + 9, 3, 6, pal['r']).rect(ox + 5, oy + 7, 3, 2, pal['w']).rect(ox + 5, oy + 4, 3, 3, pal['m'])
            t.rect(ox + 21, oy + 9, 3, 6, pal['r']).rect(ox + 21, oy + 7, 3, 2, pal['w']).rect(ox + 21, oy + 4, 3, 3, pal['m'])
        else:
            t.rect(ox + 11, oy + 16, 6, 3, pal['R']).rect(ox + 17, oy + 16, 2, 3, pal['w']).rect(ox + 19, oy + 16, 3, 3, pal['m'])
    g.blit(_part(34, 34, arm))
    return g


def skier(slope=0.0, tuck=False):
    """Frame 40x40; the skis touch the ground at (18, 32)."""
    g = Grid(40, 40)
    if tuck:
        body = mini('santa', 'up')
    else:
        body = mini('santa')
    g.blit(body, 1, 4)
    def skis(t):
        t.rect(3, 31, 30, 1, '#ffd257').rect(3, 32, 30, 1, '#c98a24')
        t.set(33, 30, '#ffd257'); t.set(34, 29, '#ffd257'); t.set(33, 31, '#c98a24')
    g.blit(_part(40, 40, skis))
    if not tuck:
        for i in range(17):                      # pole, swept back
            g.set(25 - i, 21 + round(i * .42), '#cfe0f4')
        g.rect(8, 26, 1, 4, '#9db7da'); g.rect(7, 28, 3, 1, '#9db7da')
        g.blit(_part(40, 40, lambda t: t.rect(24, 22, 3, 3, PAL['m'])))
    return shear(g, slope, 18)


def sled(slope=0.0, cheer=False):
    """Two helpers and a sack on a sled. Frame 58x44, runners at y=36."""
    g = Grid(58, 44)
    def sack(t):
        t.ellipse(9, 24, 7, 8, '#8c5a3c').ellipse(8, 22, 5, 5, '#b57a4e')
        t.rect(7, 13, 5, 3, '#8c5a3c').rect(6, 16, 7, 1, '#ffd257')
    g.blit(_part(58, 44, sack))
    def seat(kind, x, arms):
        m = mini(kind, arms)
        for y in range(23, 34):
            for i in range(34):
                m.px[y][i] = None
        g.blit(m, x, 8)
    seat('elf', 4, 'up' if cheer else 'down')
    seat('santa', 22, 'up' if cheer else 'down')
    def wood(t):
        t.rect(3, 30, 48, 2, '#dea06a').rect(3, 32, 48, 1, '#84493f')
        for x in (9, 25, 41):
            t.rect(x, 33, 2, 2, '#84493f')
        t.rect(5, 35, 46, 1, '#e0343f').rect(5, 36, 46, 1, '#a81c38')
        for a, b in ((51, 34), (52, 33), (53, 32), (53, 31), (53, 30), (52, 29), (51, 29)):
            t.rect(a, b, 1, 2, '#e0343f')
    g.blit(_part(58, 44, wood))
    return shear(g, slope, 26)


DEER = [
    ['........y.y.', '.........yy.', '........dddE', '.ddddddddd..', 'ldddddddd...', '.dddddddd...',
     '.d.d...d.d..', 'd...d..d..d.'],
    ['........y.y.', '.........yy.', '........dddE', '.ddddddddd..', 'ldddddddd...', '.dddddddd...',
     '..dd...dd...', '...d.d..d...'],
]
SLEIGH = [
    '.......rrr......',
    '......rrrrw.....',
    '......wwww......',
    '.bb...gnng......',
    'bbbb..wwww......',
    'bbbbrrrrrrr..r..',
    'Rbbrrrrrrrr.rr..',
    'RrrrrrrrrrrrrR..',
    '.RRRRRRRRRRRR...',
    '..y..y...y...y..',
    'yyyyyyyyyyyyyy..',
]


def sleigh(f):
    """Santa Claude on the late shift: sleigh and three deer, 72x18."""
    g = Grid(72, 18)
    pal = {**PAL, 'd': '#a06a4a', 'l': '#ffffff', 'y': '#e0b070', 'E': '#a06a4a', 'b': '#b57a4e'}
    g.stamp(SLEIGH, {**pal, 'y': '#ffd257'}, 2, 5)
    for k in range(3):
        bob = (0, 1)[(f + k) % 2]
        q = {**pal, 'E': '#ff3b3b'} if k == 2 else pal
        g.stamp(DEER[(f + k) % 2], q, 24 + k * 15, 3 + bob)
        g.line(18 + (k and 14 + (k - 1) * 15), 9, 24 + k * 15, 7 + bob, '#e0b070')
    return g
