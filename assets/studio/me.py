"""The engineer: straw hat, shades, beard, letter-print shirt. An original cartoon, posed by numbers."""
from pix import Grid
from tones import K, PAL

HAT = [
    '..........hhssssss..........',
    '.........hhsssssssd.........',
    '........hhsssddsssdd........',
    '........hhssssdssssd........',
    '........hsssssssssdd........',
    '.......bbbbbbbbbbbbbb.......',
    '.......BBBBBBBBBBBBBB.......',
    '....hhhhhhhhssssssssssss....',
    '..hhhhssssssssssssssssssss..',
    '.hhssssssssssssssssssssssdd.',
    'hhsssssDDDDDDDDDDDDDDsssssdd',
    'hssssDDDDDDDDDDDDDDDDDDssssd',
    '.sssDD................DDssd.',
    '..ssD..................Ddd..',
]
FACE = [      # starts on hat row 10
    '......nnnnnnnnnnnnnnnn......',
    '......nnnnnnnnnnnnnnnn......',
    '......ffffffffffffffff......',
    '.....ffffffffffffffffff.....',
    '.....ffffffffffffffffff.....',
    '.....ffffffffffffffffff.....',
    '.....nffffffffffffffffn.....',
    '......rffffffffffffffr......',
    '......rrffffffffffffrr......',
    '......rrrrrrrrrrrrrrrr......',
    '......Rrrrrrrrrrrrrrrr......',
    '......Rrrrrrrrrrrrrrrr......',
    '.......RrrrrrrrrrrrrR.......',
    '.......RRrrrrrrrrrrRR.......',
    '........RRrrrrrrrrRR........',
    '..........RRRRRRRR..........',
]
SHADES = [
    'llllllllllllllllll',
    '.lLLllllllLLlllll.',
    '.lLlllll.lLllllll.',
    '..lllll...lllll...',
]


def part(w, h, draw, outline=True):
    g = Grid(w, h)
    draw(g)
    return g.outline(K) if outline else g


def tube(g, pts, r, base, shade, light=None):
    """A soft limb through pts, lit from the upper left."""
    seq = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(1, int(max(abs(x1 - x0), abs(y1 - y0)) * 2))
        seq += [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n) for i in range(n + 1)]
    m = {3: ['###'] * 3, 4: ['.##.', '####', '####', '.##.'], 5: ['.###.', '#####', '#####', '#####', '.###.'],
         6: ['.####.', '######', '######', '######', '######', '.####.']}
    def dab(x, y, size, c):
        o = size // 2
        for j, row in enumerate(m[size]):
            for i, b in enumerate(row):
                if b == '#':
                    g.set(round(x) - o + i, round(y) - o + j, c)
    for x, y in seq:
        dab(x, y, r, shade)
    for x, y in seq:
        dab(x, y, r - 1, base)
    return dab


MOUTHS = {      # 10 wide, centred under the nose
    'smile': ['rttttttttr', '.tttttttt.', '..tttttt..'],
    'grin':  ['rttttttttr', '.tttttttt.', '..eettee..'],
    'shut':  ['..........', '.RRRRRRRR.', '..........'],
    'talk':  ['..tttttt..', '..EEEEEE..', '..EeeeeE..'],
    'oh':    ['...EEEE...', '...EEEE...', '...EEEE...'],
}


def head(look=0, mouth='smile', drop=0, tip=0):
    """The head from the front, 32x34, hat top at y=4. drop slides the shades down the nose."""
    def face(t):
        t.stamp(FACE, PAL, 2, 14)
        y = 22
        # nose and cheeks
        t.rect(15 + look, y - 1, 2, 3, PAL['F']).rect(17 + look, y, 1, 2, PAL['n']).rect(15 + look, y + 2, 3, 1, PAL['n'])
        # moustache over the smile
        t.rect(10 + look, y + 3, 12, 2, PAL['r']).rect(11 + look, y + 3, 4, 1, PAL['q']).rect(17 + look, y + 3, 3, 1, PAL['q'])
        t.stamp(MOUTHS[mouth], PAL, 11 + look, y + 4)
        # a lit edge on the beard
        for x, yy in ((9, 26), (9, 27), (10, 28), (11, 29), (13, 28), (19, 29)):
            if t.get(x + look, yy) == PAL['r']:
                t.set(x + look, yy, PAL['q'])
        if drop:      # looking at you over the top of them
            t.rect(8 + look, 15, 16, 8, PAL['f'])
            for side in (10, 18):
                t.rect(side + look, 17, 4, 1, PAL['n'])
                t.rect(side + look, 18, 4, 3, PAL['t']).rect(side + 1 + look, 18, 2, 2, PAL['x'])
            t.rect(15 + look, 21, 2, 2, PAL['F'])
        t.stamp(SHADES, PAL, 7 + look, 16 + (5 if drop else 0))
    g = Grid(32, 34)
    g.blit(part(32, 34, face))
    g.blit(part(32, 34, lambda t: t.stamp(HAT, PAL, 2, 4 - tip)))
    return g


LETTERS = {
    'U': ['#..#', '#..#', '#..#', '#..#', '.##.'], 'X': ['#..#', '#..#', '.##.', '#..#', '#..#'],
    'R': ['###.', '#..#', '###.', '#.#.', '#..#'], 'L': ['#...', '#...', '#...', '#...', '####'],
    'O': ['.##.', '#..#', '#..#', '#..#', '.##.'], 'K': ['#..#', '#.#.', '##..', '#.#.', '#..#'],
    'I': ['##', '##', '##', '##', '##'],
}


def letters(t, items, mirror=False):
    """Print letters on the shirt only: they never leave the cloth."""
    cloth = (PAL['w'], PAL['W'])
    for ch, x, y in items:
        for j, row in enumerate(LETTERS[ch]):
            for i, b in enumerate(row[::-1] if mirror else row):
                if b == '#' and t.get(x + i, y + j) in cloth:
                    t.set(x + i, y + j, PAL['x'])


def torso(t, cx, y, h=22):
    """Open-collar shirt from the front."""
    for j in range(h):
        half = [8, 11, 13, 14][j] if j < 4 else 14
        t.rect(cx - half, y + j, 2 * half, 1, PAL['w'])
        t.rect(cx + half - 3, y + j, 3, 1, PAL['W'])
    # neck and collar
    for j, half in enumerate((5, 5, 4, 3, 3, 2, 2, 1, 1)):
        t.rect(cx - half, y + j, 2 * half, 1, PAL['n'] if j < 3 else PAL['f'])
    letters(t, [('U', cx - 12, y + 4), ('X', cx - 13, y + 11), ('L', cx - 6, y + 8), ('R', cx + 8, y + 5),
                ('O', cx + 3, y + 9), ('K', cx + 9, y + 12), ('I', cx - 7, y + 15), ('U', cx + 3, y + 16),
                ('R', cx - 13, y + 18)])
    t.line(cx, y + 9, cx, y + h - 1, PAL['W'])


def pass_(t, cx, y):
    """Visitor pass on a red lanyard."""
    for i in range(8):
        t.set(cx - 5 + i // 2, y + i, PAL['e'])
        t.set(cx + 4 - i // 2, y + i, PAL['E'])
    t.rect(cx - 3, y + 8, 6, 7, PAL['t']).rect(cx - 3, y + 8, 6, 2, PAL['e']).rect(cx - 2, y + 11, 2, 2, PAL['s'])
    t.rect(cx + 1, y + 11, 1, 1, PAL['x']).rect(cx - 2, y + 13, 4, 1, PAL['W'])


def bust(p=None, W=56, H=54):
    """Seated behind a table, seen from the front. Hands are measured from the middle of the collar."""
    p = p or {}
    g = Grid(W, H)
    cx = W // 2 + p.get('dx', 0)
    base = 30 + p.get('body', 0)
    g.blit(part(W, H, lambda t: torso(t, cx, base, H - base)))
    pass_(g, cx, base + 3)

    def arm(side):
        spec = p.get('L' if side < 0 else 'R')
        if not spec:
            return
        el, ha = spec[:2]
        sx, sy = cx + side * 12, base + 5
        ex, ey, hx, hy = cx + el[0], base + el[1], cx + ha[0], base + ha[1]
        mx, my = (sx * 2 + ex * 3) / 5, (sy * 2 + ey * 3) / 5
        def fore(t):
            tube(t, [(mx, my), (ex, ey), (hx, hy)], 5, PAL['f'], PAL['n'])
            t.ellipse(round(hx), round(hy), 2, 2, PAL['f'])
            t.set(round(hx) - 1, round(hy) - 1, PAL['F'])
            for e in range(1, spec[2] + 1 if len(spec) > 2 else 1):
                t.rect(round(hx) - 1, round(hy) - 2 - e, 2, 1, PAL['f'])      # thumb up
        g.blit(part(W, H, fore))
        def sleeve(t):
            tube(t, [(sx, sy), (mx, my)], 6, PAL['w'], PAL['W'])
        g.blit(part(W, H, sleeve))
        if p.get('tea') == ('L' if side < 0 else 'R'):
            from office import tea
            g.blit(tea(p.get('level', 3)), round(hx) - 4, round(hy) - 10)
            g.rect(round(hx) - 4, round(hy) - 1, 8, 2, PAL['f']).rect(round(hx) - 4, round(hy) + 1, 8, 1, PAL['n'])

    order = p.get('order', 'LRH')
    for step in order:
        if step == 'H':
            g.blit(head(p.get('look', 0), p.get('mouth', 'smile'), p.get('drop', 0), p.get('tip', 0)),
                   cx - 16 + p.get('lean', 0), p.get('nod', 0) + p.get('body', 0))
        else:
            arm(-1 if step == 'L' else 1)
    return g


HAT_SIDE = [      # faces right
    '.........hhssssss...........',
    '.......hhsssssssssd.........',
    '......hhssssssssssdd........',
    '......hsssssssddsssd........',
    '......hssssssssddssd........',
    '......bbbbbbbbbbbbbb........',
    '......BBBBBBBBBBBBBB........',
    '...hhhhhssssssssssssss......',
    '.hhhhssssssssssssssssssss...',
    'hhssssssssssssssssssssssssd.',
    'hssssDDDDDDDDDDDDDDDDDsssddd',
    '.sssDD................DDddd.',
    '..ss........................',
]
FACE_SIDE = [      # starts on hat row 10
    '.....RRRnnnnnnnnnnn.........',
    '.....RRRnnnnnnnnnnn.........',
    '.....RRrrffffffffff.........',
    '.....RRrlllllllllllll.......',
    '.....RRrfnffffflLLllll......',
    '......RrfffffffLllllll......',
    '......nfffffffflllllFFf.....',
    '.......rrfffffffffffFFF.....',
    '.......rrrfffffffffnnn......',
    '.......rrrrrfffrrrrrr.......',
    '.......Rrrrrrrrrrtttt.......',
    '.......Rrrrrrrrrrrttt.......',
    '.......RRrrrrrrrrrrrr.......',
    '........RRrrrrrrrrrrr.......',
    '.........RRRrrrrrrrr........',
    '............RRRRRRr.........',
]


def side(p, W=56, H=66):
    """Standing or walking, facing right; feet land on y=H-3. step 0..7 is the walk, None stands still.
    near and far are ((elbow), (hand)) from the shoulder; without them the arms swing.
    left turns the figure around, with the shirt still readable."""
    import math
    f = p.get('step')
    a = (f or 0) / 8 * 2 * math.pi
    bob = -1 if f is not None and f % 4 in (1, 2) else 0
    g = Grid(W, H)
    cx, ground = 22, H - 4
    hip = ground - 13 + bob + p.get('dip', 0)
    top = hip - 41 + p.get('nod', 0)

    def leg(phase, near):
        if f is None:
            fx, lift = (-3, 0) if near else (4, 0)
            c = 0
        else:
            c = math.cos(a + phase)
            fx, lift = 7.2 * math.sin(a + phase), max(0, c) * 4.2
        fy = ground - hip - 2 - lift
        kx, ky = fx / 2 + (2.4 if c > 0 else .8), fy / 2 - .4
        def draw(t):
            tube(t, [(cx, hip - 1), (cx + kx, hip + ky), (cx + fx - 1, hip + fy - 2)], 6, PAL['c' if near else 'C'], PAL['C'])
        def shoe(t):
            x, y = round(cx + fx) - 3, round(hip + fy) - 1
            toe = -1 if lift > 1 and fx > -1.5 else 0
            t.rect(x, y, 6, 3, PAL['v']).rect(x + 5, y + 1 + toe, 3, 2, PAL['v']).rect(x, y + 2, 8, 1, PAL['e'])
            t.rect(x, y, 2, 2, PAL['V'])
        g.blit(part(W, H, draw)).blit(part(W, H, shoe))

    def arm(phase, near):
        sx, sy = cx + 1, hip - 13
        spec = p.get('near' if near else 'far')
        if spec:
            (ex, ey), (hx, hy) = [(sx + x, sy + y) for x, y in spec[:2]]
        else:
            s = math.sin(a + phase) if f is not None else (.1 if near else .3)
            ex, ey = sx + 4.5 * s - 1, sy + 7
            hx, hy = ex + 3 * s + 2.5, ey + 5.5 - abs(s)
        mx, my = (sx * 2 + ex * 3) / 5, (sy * 2 + ey * 3) / 5
        def fore(t):
            tube(t, [(mx, my), (ex, ey), (hx, hy)], 5, PAL['f'] if near else PAL['n'], PAL['n'])
        def sleeve(t):
            tube(t, [(sx, sy), (mx, my)], 6, PAL['w'] if near else PAL['W'], PAL['W'])
        g.blit(part(W, H, fore)).blit(part(W, H, sleeve))
        item = spec[2] if spec and len(spec) > 2 else None
        x, y = round(hx), round(hy)
        if item == 'pen':
            g.line(x + 1, y - 1, x + 5, y - 5, K, 3).line(x + 1, y - 1, x + 5, y - 5, PAL['e'])
        elif item == 'tea':
            from office import tea
            g.blit(tea(3), x - 3, y - 9).rect(x - 3, y - 1, 7, 2, PAL['f'])
        elif item == 'lens':
            def glass(t):
                t.ellipse(x + 6, y - 6, 5, 5, '#6b4a3a').ellipse(x + 6, y - 6, 3, 3, '#dff0ee')
                t.line(x + 1, y - 1, x + 2, y - 2, '#6b4a3a', 2)
            g.blit(part(W, H, glass))
            g.rect(x + 4, y - 8, 2, 1, '#ffffff').set(x + 4, y - 7, '#ffffff')
        elif item == 'thumb':
            g.blit(part(W, H, lambda t: t.rect(x - 1, y - 5, 2, 5, PAL['f'])))
            g.rect(x - 1, y - 2, 3, 3, PAL['f'])
        elif item == 'box':
            g.blit(parcel(), x - 2, y - 8)
            g.rect(x - 2, y - 1, 4, 3, PAL['f'])

    def lap(dx, near):      # sitting: thigh along the seat, shin down
        c = PAL['c' if near else 'C']
        g.blit(part(W, H, lambda t: tube(t, [(cx - 1, hip + 1), (cx + 9 + dx, hip + 1), (cx + 9 + dx, ground - 3)], 6, c, PAL['C'])))
        def shoe(t):
            x = cx + 7 + dx
            t.rect(x, ground - 3, 6, 3, PAL['v']).rect(x + 5, ground - 2, 3, 2, PAL['v']).rect(x, ground - 1, 8, 1, PAL['e']).rect(x, ground - 3, 2, 2, PAL['V'])
        g.blit(part(W, H, shoe))

    arm(0, False)
    if p.get('sit'):
        lap(3, False)
        lap(0, True)
    else:
        leg(math.pi, False)
        leg(0, True)

    def body(t):
        for j in range(18):
            half = [5, 7, 8][j] if j < 3 else 8
            t.rect(cx - half, hip - 16 + j, 2 * half, 1, PAL['w'])
            t.rect(cx - half, hip - 16 + j, 3, 1, PAL['W'])
        letters(t, [('X', cx - 5, hip - 13), ('U', cx + 2, hip - 14), ('R', cx - 6, hip - 5), ('O', cx + 2, hip - 6)], p.get('left'))
        t.rect(cx + 2, hip - 16, 5, 3, PAL['n'])
    g.blit(part(W, H, body))
    # lanyard and pass
    g.line(cx + 5, hip - 15, cx + 7, hip - 8, PAL['e'])
    g.rect(cx + 5, hip - 8, 4, 5, PAL['t']).rect(cx + 5, hip - 8, 4, 1, PAL['e'])
    if p.get('bag'):
        sway = 1 if f in (2, 3, 4) else 0
        g.line(cx + 6, hip - 15, cx - 7, hip - 3, PAL['G'], 2)
        def sack(t):
            x, y = cx - 14 + sway, hip - 5
            t.rect(x, y, 15, 11, PAL['g']).rect(x, y, 15, 5, PAL['y']).rect(x, y + 4, 15, 1, PAL['G'])
            t.rect(x, y + 10, 15, 1, PAL['G']).rect(x + 6, y + 3, 3, 3, PAL['s'])
        g.blit(part(W, H, sack))
    arm(math.pi, True)

    def face(t):
        t.stamp(FACE_SIDE, PAL, cx - 13, top + 10)
        t.rect(cx - 5, top + 15, 2, 2, PAL['F'])
    g.blit(part(W, H, face))
    g.blit(part(W, H, lambda t: t.stamp(HAT_SIDE, PAL, cx - 13, top)))
    return g.flipped() if p.get('left') else g


def walker(f, bag=True):
    return side(dict(step=f, bag=bag))


def parcel():
    """Work, wrapped."""
    g = Grid(20, 17)
    def b(t):
        t.rect(1, 5, 18, 11, '#d79f62').rect(1, 5, 18, 2, '#e9bd84').rect(1, 14, 18, 2, '#b67c45')
        t.rect(8, 5, 4, 11, PAL['e']).rect(8, 14, 4, 2, PAL['E'])
        t.rect(5, 2, 4, 3, PAL['e']).rect(11, 2, 4, 3, PAL['e']).rect(8, 3, 4, 2, PAL['E'])
    return g.blit(part(20, 17, b))
