"""The tool wall: take what the job needs, hang it back afterwards."""
import crew
from me import PAL, part, side
from pix import Grid, textw
from reel import Reel, group, loop, put
from svg import Doc, rounded
from tones import K

T = 18
SEASON = True
INKED = '#2b2540'
KIND = dict(      # one colour per kind of tool
    lang=('#d4451f', '#a83418', '#fff7ea'), data=('#457bb0', '#315c88', '#ffffff'), back=('#fdf8ec', '#d3c8ba', INKED),
    front=('#f0c56a', '#c49a45', INKED), test=('#3f8a52', '#2b6339', '#ffffff'), join=('#b9b3dd', '#8d86bb', INKED),
    ai=('#2f2a4a', '#1f1a2e', '#9df0c0'), cloud=('#dcebf2', '#a9c3d3', INKED))
TOOLS = [
    ('TypeScript', 'lang'), ('Python', 'lang'), ('SQL', 'lang'), ('C#', 'lang'), ('PostgreSQL', 'data'), ('Redis', 'data'),
    ('Node.js', 'back'), ('NestJS', 'back'), ('FastAPI', 'back'), ('.NET', 'back'), ('React', 'front'), ('Next.js', 'front'),
    ('Playwright', 'test'), ('pytest', 'test'), ('Odoo', 'join'), ('RabbitMQ', 'join'),
    ('Claude Code', 'ai'), ('MCP', 'ai'), ('Docker', 'cloud'), ('AWS', 'cloud'), ('Google Cloud', 'cloud'), ('Linux', 'cloud'),
]
PICKS = ['TypeScript', 'PostgreSQL', 'Claude Code']
LINES = [(.8, 8.6, 'The language is just a tool.'), (9.2, 17.6, 'Fundamentals are forever.')]


def tag(name, kind):
    a, b, ink = KIND[kind]
    w = textw(name) + 7
    g = Grid(w + 2, 16)
    def plate(t):
        t.rect(1, 4, w, 11, a).rect(1, 14, w, 1, b)
    g.blit(part(w + 2, 16, plate))
    for x in (0, w + 1):
        g.set(x, 4, None), g.set(x, 14, None)
        g.set(min(max(x, 1), w), 4, K), g.set(min(max(x, 1), w), 14, K)
    mid = w // 2 + 1
    g.set(mid - 1, 2, '#fff7ea'), g.set(mid + 1, 2, '#fff7ea'), g.set(mid, 1, '#fff7ea')
    return g.text(5, 5, name, ink)


def arrange(width):
    """Rows of tags, broken where the rows come out most even."""
    ws = [textw(n) + 9 for n, _ in TOOLS]
    best = {len(ws): (0, None)}
    for i in range(len(ws) - 1, -1, -1):
        used = -3
        for j in range(i, len(ws)):
            used += ws[j] + 3
            if used > width:
                break
            cost = ((width - used) / 8) ** 2 + best[j + 1][0]
            if i not in best or cost < best[i][0]:
                best[i] = (cost, j + 1)
    out, i, row = [], 0, 0
    while i < len(ws):
        j = best[i][1]
        spare = width - sum(ws[i:j])
        gap = min(12, spare / max(1, j - i - 1))
        x = (spare - gap * (j - i - 1)) / 2
        for k in range(i, j):
            out.append((TOOLS[k], round(x), row * 16, ws[k]))
            x += ws[k] + gap
        i, row = j, row + 1
    return out, row * 16


def pegboard(w, h):
    g = Grid(w + 2, h + 2)
    def b(t):
        t.rect(1, 1, w, h, '#b67c45').rect(1, 1, w, 1, '#d79f62').rect(1, h, w, 1, '#8d5b34')
        t.rect(4, 4, w - 6, h - 6, '#8fb8a2').rect(4, 4, w - 6, 1, '#6a9480').rect(4, 4, 1, h - 6, '#6a9480')
        for y in range(9, h - 3, 6):
            for x in range(9, w - 3, 6):
                t.set(x, y, '#79a48f')
    return g.blit(part(w + 2, h + 2, b))


def build(name, small=False):
    W = 176 if small else 282
    bw = W - 2 if small else 226
    tags, th = arrange(bw - 14)
    bh = th + 12
    H = bh + 2 + (64 if small else 0) if small else max(bh + 8, 70)
    BAR = 17
    d = Doc(W, H + BAR, 'A wall of tools: ' + ', '.join(n for n, _ in TOOLS) + '. I take down what the job needs and hang it back later.')
    d.css('g,path,svg{transform-box:view-box}')
    r = Reel(d, T, still=15, key='w')      # frozen with every tag on the wall
    d.defs.append(f'<clipPath id="wc"><path d="{rounded(W, H + BAR, 4)}"/></clipPath>')
    d.add('<g clip-path="url(#wc)">')
    top = 0 if small else 2
    if not small:
        for x in (26, bw - 34):      # legs down to the bar
            d.add(f'<path fill="#8d5b34" d="M{x} {bh}h6v{H - bh}h-6z"/><path fill="{K}" d="M{x - 1} {bh}h1v{H - bh}h-1zM{x + 6} {bh}h1v{H - bh}h-1z"/>')
    board = Grid(W, H)
    board.blit(pegboard(bw, bh), 0, top)
    ox, oy = 8, top + 5
    for (n, kind), x, y, w in tags:
        mid = ox + x + (w - 2) // 2 + 1
        board.rect(mid, oy + y - 1, 1, 3, K).rect(mid, oy + y - 1, 1, 1, '#5b7f70')
        if n not in PICKS:
            board.blit(tag(n, kind), ox + x, oy + y)
    d.add(board)

    d.add(f'<path fill="{K}" d="M0 {H}h{W}v{BAR}h-{W}z"/><path fill="#3a3558" d="M0 {H}h{W}v2h-{W}z"/>')
    hat = Grid(16, 10).stamp(['....hsssd....', '....hsssd....', '....bbbbb....', '.hhhsssssssd.', '..dDDDDDDDd..'], PAL)
    d.add(put(6, H + 7, hat))
    for i, (a, b, s) in enumerate(LINES):
        markup, _ = r.type(f'wq{i}', s, 23, H + 6, a, '#fff4dc', K, '#e2bb7c')
        d.add(group(r.show([(a, b)]), markup))

    # ---- the engineer, facing the wall, bag open behind
    cx = W - 34 if small else 252
    up = dict(near=((6, 1), (12, -9)), nod=0, bag=1, left=1)
    poses = [dict(bag=1, left=1), dict(up), dict(up, near=((5, 3), (12, -4))), dict(bag=1, left=1, near=((-2, 5), (-7, 9)), nod=1),
             dict(bag=1, left=1, near=((7, 5), (14, -2), 'thumb')), dict(bag=1, left=1, near=((4, 5), (9, -3)), nod=1)]
    frames = [side(p) for p in poses]
    times = [1.6, 3.8, 6.0]
    acts = [(0, 0)]
    for t in times:
        acts += [(t - .5, 5), (t - .1, 2), (t, 1), (t + .55, 3), (t + 1.0, 0)]
    acts += [(7.4, 4), (8.8, 0)]
    for t in (11.0, 11.8, 12.6):
        acts += [(t - .15, 3), (t + .1, 2), (t + .3, 1), (t + .6, 0)]
    acts += [(14.4, 5), (16.2, 0)]
    bag = (cx + 12, H - 22)

    # ---- the three picks; they fly into the bag and come back swinging
    place = {n: (ox + x, oy + y, w) for (n, _), x, y, w in tags}
    kinds = dict(TOOLS)
    for n, t, back in zip(PICKS, times, (11.0, 11.8, 12.6)):
        x, y, w = place[n]
        g = tag(n, kinds[n])
        def arc(t0, a, b, lift, span=.6):
            k = 7
            return [(round(t0 + span * i / k, 3), round(a[0] + (b[0] - a[0]) * i / k), round(a[1] + (b[1] - a[1]) * i / k - 4 * lift * i / k * (1 - i / k))) for i in range(k + 1)]
        goal = (bag[0] - w // 2, bag[1])
        way = [(0, x, y), (t, x, y), (t + .08, x, y - 3)] + arc(t + .12, (x, y - 3), goal, 18) + arc(back, goal, (x, y), 18) \
            + [(back + .7, x + 1, y), (back + .8, x - 1, y), (back + .9, x + 1, y), (back + 1.0, x, y), (T, x, y)]
        d.add(group(r.show([(0, t + .62), (back + .1, T)]), group(r.move(way), g)))
    d.add(r.film(frames, acts, cx - (56 - 1 - 22), H - 63))
    if small:
        kinds = [crew.bot(0, hat=SEASON), crew.bot(0, face='shut', hat=SEASON), crew.bot(0, arms_='up', face='happy', hat=SEASON), crew.bot(1, arms_='wave', face='happy', hat=SEASON)]
        for x, off in ((34, 0), (62, 1)):
            d.add(r.film(kinds, loop(0, 7.4, 2, [0, 0, 0, 1, 0]) + loop(7.4, 9.0, 5, [2 + off, 3 - off]) + loop(9.0, T, 2, [0, 1, 0, 0, 0]), x, H - 25))
    d.add('</g>')
    return d.save(name)
