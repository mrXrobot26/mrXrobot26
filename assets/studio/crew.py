"""The people across the desk, and the little helpers. All original."""
from me import part, tube
from pix import Grid
from tones import K, PAL, PAPER, RED

SKIN = {'f': '#e0a981', 'F': '#f3c5a0', 'n': '#bd8260'}
SKIN2 = {'f': '#cf9069', 'F': '#e6ad86', 'n': '#a96f4e'}
SCARF = ('#c24d74', '#8f3357', '#e27c98')
DRESS = ('#6f73b8', '#50528f')
VEST = ('#5c8a55', '#416a42')


def arms(g, cx, base, spec, skin, cloth, side, span=11, long=True):
    if not spec:
        return
    W, H = g.w, g.h
    (ax, ay), (bx, by) = spec[:2]
    s, e, h = (cx + side * span, base + 6), (cx + ax, base + ay), (cx + bx, base + by)
    raised = ay - by > 6
    def fore(t):
        tube(t, [e, h], 5, skin['f'], skin['n'])
        x, y = round(h[0]), round(h[1])
        t.ellipse(x, y, 2, 2, skin['f'])
        if raised:      # an open hand: three fingers and a thumb
            t.rect(x - 2, y - 4, 1, 3, skin['f']).rect(x, y - 5, 1, 4, skin['f']).rect(x + 2, y - 4, 1, 3, skin['f']).set(x - 3 * side, y, skin['f'])
        t.set(x - 1, y - 1, skin['F'])
        if len(spec) > 2:
            t.rect(x - 1, y - 2 - spec[2], 2, spec[2], skin['f'])
    g.blit(part(W, H, fore))
    k = .74 if raised else 2 / 3
    wrist = (e[0] + (h[0] - e[0]) * k, e[1] + (h[1] - e[1]) * k)
    if raised:          # the forearm folds back over the upper arm, so the elbow reads
        g.blit(part(W, H, lambda t: tube(t, [s, e], 6, *cloth)))
        g.blit(part(W, H, lambda t: tube(t, [e, wrist], 5, *cloth)))
    else:
        g.blit(part(W, H, lambda t: tube(t, [s, e, wrist] if long else [s, e], 6, *cloth)))


def eyes(t, x, y, look, kind):
    for ex in (x - 4 + look, x + 3 + look):
        if kind == 'happy':
            t.set(ex - 1, y + 1, K), t.set(ex, y, K), t.set(ex + 1, y, K), t.set(ex + 2, y + 1, K)
        elif kind == 'down':
            t.rect(ex - 1, y + 2, 3, 1, K)
        elif kind == 'wide':
            t.rect(ex - 1, y - 1, 3, 4, '#ffffff').rect(ex, y, 2, 2, K)
        else:
            t.rect(ex, y, 2, 3, K).set(ex, y, '#ffffff')


def lips(t, x, y, kind):
    if kind == 'smile':
        t.rect(x - 3, y, 7, 1, '#ffffff').rect(x - 2, y + 1, 5, 1, '#ffffff').set(x - 4, y - 1, K), t.set(x + 4, y - 1, K)
    elif kind == 'talk':
        t.rect(x - 2, y - 1, 5, 1, '#ffffff').rect(x - 2, y, 5, 2, '#8f2a2a')
    elif kind == 'oh':
        t.rect(x - 1, y - 1, 3, 3, '#8f2a2a')
    elif kind == 'worry':
        t.rect(x - 2, y + 1, 1, 1, K), t.rect(x - 1, y, 3, 1, K), t.rect(x + 2, y + 1, 1, 1, K)
    else:
        t.rect(x - 2, y, 5, 1, K)


def woman(p=None, W=56, H=54):
    p = p or {}
    g = Grid(W, H)
    cx, base, look = W // 2 + p.get('dx', 0), 30, p.get('look', 0)
    nod, lean = p.get('nod', 0), p.get('lean', 0)
    def dress(t):
        for j in range(H - base):
            half = [7, 10, 12, 13][j] if j < 4 else 13
            t.rect(cx - half, base + j, 2 * half, 1, DRESS[0]).rect(cx + half - 3, base + j, 3, 1, DRESS[1])
    g.blit(part(W, H, dress))
    for side, key in ((-1, 'L'), (1, 'R')):
        if key in p.get('behind', ''):
            arms(g, cx, base, p.get(key), SKIN, DRESS, side)
    hx, hy = cx + lean, 16 + nod
    def veil(t):
        a, b, c = SCARF
        t.ellipse(hx, hy, 11, 12, a)
        t.poly([(hx - 10, hy + 6), (hx + 10, hy + 6), (hx + 12, hy + 19), (hx + 3, hy + 23), (hx - 5, hy + 22), (hx - 12, hy + 18)], a)
        t.ellipse(hx - 5, hy - 8, 3, 2, c)
        t.rect(hx + 9, hy - 2, 2, 11, b)
        t.line(hx - 8, hy + 13, hx + 8, hy + 17, b)
        t.line(hx - 9, hy + 17, hx + 3, hy + 21, b)
    g.blit(part(W, H, veil))
    def face(t):
        t.ellipse(hx, hy + 1, 7, 7, SKIN['f'])
        t.rect(hx - 5, hy - 6, 11, 1, '#f1e4da')
        t.rect(hx - 6, hy + 4, 2, 1, '#e98a78').rect(hx + 5, hy + 4, 2, 1, '#e98a78')
        t.rect(hx + look, hy + 2, 2, 1, SKIN['n'])
        eyes(t, hx, hy - 1, look, p.get('eyes', 'open'))
        if p.get('brow'):
            t.line(hx - 5 + look, hy - 3, hx - 3 + look, hy - 4, K).line(hx + 3 + look, hy - 4, hx + 5 + look, hy - 3, K)
        lips(t, hx + look // 2, hy + 5, p.get('mouth', 'shut'))
    g.blit(part(W, H, face, False))
    for side, key in ((-1, 'L'), (1, 'R')):
        if key not in p.get('behind', ''):
            arms(g, cx, base, p.get(key), SKIN, DRESS, side)
    return g


def man(p=None, W=56, H=54):
    p = p or {}
    g = Grid(W, H)
    cx, base, look = W // 2 + p.get('dx', 0), 30, p.get('look', 0)
    nod, lean = p.get('nod', 0), p.get('lean', 0)
    white = ('#eef0f2', '#bfc6d4')
    def body(t):
        for j in range(H - base):
            half = [8, 11, 13, 14][j] if j < 4 else 14
            t.rect(cx - half, base + j, 2 * half, 1, white[0]).rect(cx + half - 3, base + j, 3, 1, white[1])
            if j > 0:
                t.rect(cx - 10, base + j, 10 - max(0, 5 - j), 1, VEST[0]).rect(cx + max(0, 5 - j), base + j, 10 - max(0, 5 - j), 1, VEST[1])
        t.poly([(cx - 4, base), (cx + 4, base), (cx, base + 6)], white[0])
        t.rect(cx - 1, base + 1, 2, 7, RED).rect(cx - 1, base + 1, 2, 1, PAL['E'])
    g.blit(part(W, H, body))
    hx, hy = cx + lean, 17 + nod
    def skull(t):
        t.rect(hx - 10, hy, 20, 5, SKIN2['f']).rect(hx - 10, hy + 4, 20, 1, SKIN2['n'])
        t.ellipse(hx - .5, hy, 8, 11, SKIN2['f'])
        t.ellipse(hx - 3, hy - 7, 3, 1, SKIN2['F'])
        t.rect(hx + 6, hy - 3, 1, 9, SKIN2['n'])
        for x in (hx - 9, hx + 7):
            t.rect(x, hy - 5, 2, 6, '#d9d6de')
        t.rect(hx + 8, hy - 5, 1, 6, '#a9a4b8')
    g.blit(part(W, H, skull))
    def face(t):
        y = hy - 1
        eyes(t, hx - 1, y, look, p.get('eyes', 'open'))
        if p.get('brow'):
            t.line(hx - 7 + look, y - 4, hx - 3 + look, y - 2, '#a9a4b8', 1).line(hx + 1 + look, y - 2, hx + 5 + look, y - 4, '#a9a4b8', 1)
        else:
            t.rect(hx - 6 + look, y - 3, 4, 1, '#d9d6de').rect(hx + 1 + look, y - 3, 4, 1, '#d9d6de')
        t.rect(hx - 1 + look, y + 2, 2, 3, SKIN2['F']).set(hx + 1 + look, y + 4, SKIN2['n'])
        lips(t, hx + look // 2, y + 9, p.get('mouth', 'shut'))
        t.rect(hx - 6 + look, y + 5, 12, 2, '#e8e6ec').rect(hx - 7 + look, y + 6, 14, 2, '#d9d6de').rect(hx - 2 + look, y + 7, 4, 1, '#a9a4b8')
    g.blit(part(W, H, face, False))
    if p.get('phone'):
        def handset(t):
            x, y = hx - 13, hy - 6
            t.rect(x + 1, y, 3, 14, RED).rect(x, y - 1, 5, 4, RED).rect(x, y + 11, 6, 4, RED).rect(x + 1, y, 1, 13, PAL['o'])
        g.blit(part(W, H, handset))
    for side, key in ((-1, 'L'), (1, 'R')):
        arms(g, cx, base, p.get(key), SKIN2, white, side, 12)
    return g


# ---- helpers: a tiny screen on legs
BOT = {'c': '#f4efe4', 'C': '#c3bcc4', 'n': '#232a4d', 'g': '#9df0c0', 'r': RED, 'R': PAL['E'], 'w': '#ffffff',
       'y': '#f0c56a', 'Y': '#bd8f3e', 'o': K}


def bot(f=0, load=False, arms_='down', face='open', hat=True, flip=False, W=18, H=26):
    """12 px helper. f is the leg phase 0..3; load puts a sheet of paper over its head."""
    g = Grid(W, H)
    cx, ground = 9, H - 2
    lift = (0, 1, 0, 1)[f % 4]
    top = ground - 12 - lift
    def legs(t):
        a, b = ((-3, 1), (-2, 2), (-3, 1), (-4, 1))[f % 4]
        t.rect(cx + a, ground - 2 - (f % 4 == 1), 2, 2, BOT['y']).rect(cx + b, ground - 2 - (f % 4 == 3), 2, 2, BOT['y'])
    g.blit(part(W, H, legs))
    def box(t):
        t.rect(cx - 5, top, 11, 9, BOT['c']).rect(cx - 5, top + 8, 11, 1, BOT['C']).rect(cx + 5, top, 1, 9, BOT['C'])
        t.rect(cx - 4, top + 1, 9, 6, BOT['n'])
        for ex in (cx - 2, cx + 2):
            if face == 'open':
                t.rect(ex, top + 3, 1, 2, BOT['g'])
            elif face == 'happy':
                t.set(ex - 1, top + 4, BOT['g']), t.set(ex, top + 3, BOT['g']), t.set(ex + 1, top + 4, BOT['g'])
            else:
                t.rect(ex - 1, top + 4, 2, 1, BOT['g'])
    g.blit(part(W, H, box))
    def hands(t):
        if load or arms_ == 'up':
            t.rect(cx - 6, top - 1, 1, 4, BOT['y']).rect(cx + 6, top - 1, 1, 4, BOT['y'])
        elif arms_ == 'wave':
            t.rect(cx - 6, top + 5, 1, 3, BOT['y']).rect(cx + 6, top - 2, 1, 4, BOT['y'])
        else:
            t.rect(cx - 6, top + 4, 1, 3, BOT['y']).rect(cx + 6, top + 4, 1, 3, BOT['y'])
    g.blit(part(W, H, hands))
    if load:
        def paper(t):
            t.rect(cx - 5, top - 9, 11, 8, PAPER)
            for j in (7, 5, 3):
                t.rect(cx - 3, top - j, 7 - (j == 3) * 3, 1, '#a8b0c8')
        g.blit(part(W, H, paper))
    elif hat:
        def santa(t):
            t.rect(cx - 4, top - 2, 9, 2, BOT['w'])
            t.rect(cx - 3, top - 4, 7, 2, BOT['r']).rect(cx - 1, top - 5, 5, 1, BOT['r']).rect(cx + 2, top - 6, 3, 1, BOT['R'])
            t.rect(cx + 5, top - 5, 2, 2, BOT['w'])
        g.blit(part(W, H, santa))
    return g.flipped() if flip else g
