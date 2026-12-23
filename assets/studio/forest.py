"""tree ./skills : three firs, one toy train of infrastructure, and the roots that feed them all."""
import math
import random

from hero import aurora, flakes, sky
from pix import Grid, mix, noise1, path, textw
from scenery import (BULBS, PINE, SNOW, WOOD, bulb, pine, ridge, snowbank, snowcap, xmas_tree)
from sprites import K, MINI, PAL, _part
from svg import Doc, flip, pct, rounded, tween

W, H, G = 282, 204, 130          # G is where the snow meets the earth
CREAM = '#ecd9ae'

TREES = [
    (48, 'Python', 'today', ['FastAPI', 'Alembic', 'SQLAlchemy'], ('#7cc0ff', '#ffd257')),
    (141, 'Node.js', 'yesterday', ['NestJS', 'Express', 'BullMQ'], ('#7dffb0', '#ffffff')),
    (234, 'C# and .NET', 'before that', ['SignalR', 'EF Core', 'ASP.NET Core'], ('#c79bff', '#ff8ad8')),
]
CARGO = [('PostgreSQL', '#3f6fd0'), ('MySQL', '#2f8f8a'), ('SQL Server', '#c23a48'), ('MongoDB', '#2f9e6a'),
         ('Redis', '#d9483a'), ('Docker', '#2f86d6'), ('GCP', '#8a5fd0'), ('AWS', '#c9761c')]
STONES = {
    'OOP': (24, 19), 'SOLID': (68, 19), 'Data structures': (141, 19), 'REST APIs': (234, 19),
    'Design patterns': (50, 40), 'Algorithms': (141, 40), 'Microservices': (232, 40),
    'Clean architecture': (141, 61),
}
ROOTS = [((48, 0), 'OOP'), ((48, 0), 'SOLID'), ((141, 0), 'Data structures'), ((234, 0), 'REST APIs'),
         ('OOP', 'Design patterns'), ('SOLID', 'Design patterns'), ('Data structures', 'Algorithms'),
         ('REST APIs', 'Microservices'), ('Design patterns', 'Clean architecture'),
         ('Algorithms', 'Clean architecture'), ('Microservices', 'Clean architecture')]


def spot(p):
    x, y = STONES[p] if isinstance(p, str) else p
    return x, G + y


def ribbon(g, cx, y, s):
    """A paper tag tied across the tree."""
    w = textw(s) + 10
    x = cx - w // 2
    t = Grid(g.w, g.h)
    t.rect(x + 1, y, w - 2, 11, CREAM).rect(x, y + 1, w, 9, CREAM)
    t.rect(x + 1, y, w - 2, 1, '#fff4d6').rect(x + 1, y + 10, w - 2, 1, '#c0a077')
    t.outline(K)
    t.rect(x + 2, y + 5, 1, 1, K).rect(x + w - 3, y + 5, 1, 1, K)
    t.text(x + 5, y + 2, s, '#3a2134')
    for i in range(3):
        g.set(x + 2 - i, y + 4 - i * 2, '#ffd98a'); g.set(x + w - 3 + i, y + 4 - i * 2, '#ffd98a')
    g.blit(t)


def engine():
    """Locomotive facing left, 40x30, with someone we know in the cab."""
    g = Grid(42, 32)
    def driver(t):
        rows = [r[4:24] for r in MINI]
        t.stamp(rows, PAL, 18, 3, flip=True)
    g.blit(_part(42, 32, driver))
    def body(t):
        t.rect(4, 14, 20, 9, '#2f9e6a').rect(4, 14, 20, 2, '#5fd39a').rect(4, 21, 20, 2, '#1d6b4b')
        t.rect(9, 14, 2, 9, '#ffd257').rect(16, 14, 2, 9, '#ffd257')
        t.rect(6, 8, 4, 6, '#33284d').rect(5, 6, 6, 3, '#ffd257').rect(5, 8, 6, 1, '#c98a24')
        t.rect(23, 15, 16, 8, '#e0343f').rect(23, 15, 16, 1, '#ff6f60').rect(23, 22, 16, 1, '#a81c38')
        t.rect(2, 16, 2, 5, '#ffd257')
        t.rect(3, 23, 36, 2, '#33284d').rect(0, 24, 4, 3, '#e0343f')
    g.blit(_part(42, 32, body))
    return g


def wheels(g, xs, y, f, r=3):
    for x in xs:
        t = Grid(g.w, g.h)
        t.ellipse(x, y, r, r, '#33284d').ellipse(x, y, r - 1, r - 1, '#57457a')
        dx, dy = ((0, -1), (1, 0), (0, 1), (-1, 0))[f % 4]
        t.set(x + dx, y + dy, '#ffd257')
        t.set(x, y, '#ffd257')
        g.blit(t)


def train(f):
    cars, x = [], 42
    length = 42 + sum(textw(n) + 14 for n, _ in CARGO)
    g = Grid(length + 2, 32)
    g.blit(engine())
    wheels(g, (8, 16, 30), 27, f)
    for name, c in CARGO:
        w = textw(name) + 10
        t = Grid(g.w, g.h)
        t.rect(x + 2, 11, w, 13, c).rect(x + 2, 11, w, 1, mix(c, '#ffffff', .4)).rect(x + 2, 22, w, 2, mix(c, '#000000', .35))
        t.outline(K)
        t.text(x + 7, 14, name, '#ffffff', shade=mix(c, '#000000', .45))
        t.rect(x - 2, 23, 3, 1, '#33284d')
        g.blit(t)
        snowcap(g, x + 2, x + 2 + w, 10, len(name), 1, False)
        wheels(g, (x + 7, x + w - 3), 27, f + len(name))
        x += w + 4
    return g


def build(name):
    d = Doc(W, H, 'tree ./skills drawn literally. Three Christmas trees: Python today (FastAPI, SQLAlchemy, Alembic), Node.js yesterday '
                  '(NestJS, Express, BullMQ), C# and .NET before that (ASP.NET Core, EF Core, SignalR). A toy train carries PostgreSQL, MySQL, '
                  'SQL Server, MongoDB, Redis, Docker, GCP and AWS. Under the snow, the roots: OOP, SOLID, design patterns, data '
                  'structures, algorithms, microservices, REST APIs and clean architecture.')
    d.css('g,path,svg{transform-box:view-box}')
    d.defs.append(f'<clipPath id="c"><path d="{rounded(W, H, 4)}"/></clipPath>')
    d.add('<g clip-path="url(#c)">')
    back = sky().crop(0, 0, W, H)
    r = random.Random(3)
    for _ in range(60):
        back.set(r.randrange(W), int(r.random() ** 1.4 * 80), r.choice(('#b9cdf2', '#ffffff', '#6f8fd0', '#6f8fd0')))
    ridge(back, 86, 124, 31, 24, '#5f87bf', '#41659d', '#2b4a86', '#223d73')
    for x in range(-4, W + 8, 6):
        pine(back, x + r.randint(-2, 2), G + 2, r.randint(18, 30), r.randint(5, 8), PINE['far'], None, x + 7)
    d.add(back)
    d.css('.au{animation:au 12s ease-in-out infinite alternate}').keys('au', '0%{opacity:.35;transform:translateX(-6px)}to{opacity:.9;transform:translateX(6px)}')
    tones = [('#c8ffe2', .4), ('#5ff2b4', .34), ('#2fc9a6', .22), ('#4a7fe0', .13)]
    d.add(f'<g class="au">{aurora(41, -8, 290, 46, 20, 40, tones)}</g>')

    # ---- earth
    earth = Grid(W, H)
    lay = ['#3a2134', '#2f1f3d', '#261c3c', '#1d1937', '#151632']
    wob = [noise1(60 + k, W, 14, 5) for k in range(5)]
    for x in range(W):
        for y in range(G - 2, H):
            k = sum(y > G + v + wob[j][x] for j, v in enumerate((6, 18, 32, 46)))
            earth.set(x, y, lay[k])
    for _ in range(170):
        x, y = r.randrange(W), r.randrange(G + 8, H)
        earth.rect(x, y, r.choice((1, 1, 2)), 1, mix(earth.get(x, y) or lay[4], '#8a6a90', .35))
    d.add(earth)

    # ---- roots: a graph, thick near the trunk
    web = Grid(W, H)
    lines = []
    for a, b in ROOTS:
        (x0, y0), (x1, y1) = spot(a), spot(b)
        pts = []
        n = 40
        for i in range(n + 1):
            u = i / n
            e = u * u * (3 - 2 * u)
            pts.append((x0 + (x1 - x0) * e + math.sin(u * 7 + x1) * 1.2 * math.sin(u * math.pi), y0 + (y1 - y0) * u))
        lines.append(((a, b), pts))
        thick = 3 if not isinstance(a, str) else 2
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            web.line(ax, ay, bx, by, WOOD['c'], thick)
    for (a, b), pts in lines:
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            web.line(ax - (not isinstance(a, str)), ay, bx - (not isinstance(a, str)), by, WOOD['e'])
    for x0, y0, dx in ((30, 6, -26), (66, 5, 30), (120, 6, -28), (165, 6, 26), (214, 6, -26), (252, 5, 28)):   # hair roots
        for i in range(abs(dx)):
            web.set(x0 + i * (1 if dx > 0 else -1), G + y0 + round(i * .22 + math.sin(i / 3)), WOOD['b'])
    d.add(web)

    # ---- pulses climb from the bedrock to the trees
    routes = [['Clean architecture', 'Design patterns', 'OOP', (48, 0)], ['Clean architecture', 'Design patterns', 'SOLID', (48, 0)],
              ['Clean architecture', 'Algorithms', 'Data structures', (141, 0)], ['Clean architecture', 'Microservices', 'REST APIs', (234, 0)]]
    curve = {k: p for k, p in lines}
    d.glow('gr', '#ffd257', .9, .4)
    d.css('.pu{animation-duration:6s;animation-timing-function:linear;animation-iteration-count:infinite}')
    for i, route in enumerate(routes):
        pts = []
        for a, b in zip(route, route[1:]):
            pts += curve[(b, a)][::-1]
        pts = pts[::5] + [pts[-1]]
        n = len(pts) - 1
        body = ''.join(f'{pct(.6 * k / n)}{{transform:translate({x:.0f}px,{y:.0f}px);opacity:1}}' for k, (x, y) in enumerate(pts))
        d.keys(f'p{i}', body + f'62%,to{{transform:translate({pts[-1][0]:.0f}px,{pts[-1][1]:.0f}px);opacity:0}}')
        d.css(f'.p{i}{{transform:translate({pts[n // 2][0]:.0f}px,{pts[n // 2][1]:.0f}px);animation-name:p{i};animation-delay:-{(0, 3, 1.5, 4.5)[i]}s}}')
        d.add(f'<g class="pu p{i}"><circle r="7" fill="url(#gr)"/><path fill="#fff7cf" d="M-1-1h3v3h-3z"/></g>')

    rocks = Grid(W, H)
    for s in STONES:
        x, y = spot(s)
        w = textw(s) + 10
        t = Grid(W, H)
        t.rect(x - w // 2 + 1, y - 6, w - 2, 12, '#5a5488').rect(x - w // 2, y - 5, w, 10, '#5a5488')
        t.rect(x - w // 2 + 1, y - 6, w - 2, 1, '#8c86bd').rect(x - w // 2 + 1, y + 5, w - 2, 1, '#3a3563').rect(x + w // 2 - 2, y - 4, 2, 9, '#4a4476')
        t.outline(K)
        t.text(x - w // 2 + 5, y - 3, s, '#fff4d6', shade='#3a3563')
        rocks.blit(t)
    d.add(rocks)

    # ---- snow line
    r2 = noise1(12, W, 18, 4)
    snow = Grid(W, H)
    for x in range(W):
        t = round(G - 6 + r2[x] * .5)
        b = round(G + 1 + noise1(13, W, 40, 3)[x]) if False else G + 1 + round(1.5 * math.sin(x / 5) + math.sin(x / 2.3))
        for y in range(t, b + 1):
            snow.set(x, y, SNOW[0] if y < t + 2 else SNOW[1] if y < t + 4 else SNOW[2])
    d.add(snow)

    # ---- trees
    lit = {}
    front = Grid(W, H)
    for k, (cx, lang, when, ribbons, hues) in enumerate(TREES):
        art, spots, star = xmas_tree(84, 39, k + 2)
        ox, oy = cx - art.w // 2, G - 2 - art.h + 1
        front.ellipse(cx, G - 4, 20, 2, SNOW[3])
        front.blit(art, ox, oy)
        for i, (x, y) in enumerate(spots):
            c = hues[i % 2]
            bulb(front, ox + x, oy + y, mix(c, '#14304a', .6), True)
            bulb(lit.setdefault((k, i % 2), Grid(W, H)), ox + x, oy + y, c)
        for j, s in enumerate(ribbons):
            ribbon(front, cx, G - 74 + j * 18, s)
        for s, y, c in ((lang, 5, '#ffffff'), (when, 15, '#8fb0db')):
            front.text(cx - textw(s) // 2, y, s, c, shade='#0b1134')
    d.add(front)
    d.glow('gs', '#ffe08a', .8, .3)
    d.css('.lt{animation:lt 3s step-end infinite}').keys('lt', '0%{opacity:1}50%{opacity:.1}')
    for (k, i), g in lit.items():
        keep = Grid(W, H)                       # bulbs under a ribbon stay hidden
        for y in range(H):
            for x in range(W):
                if g.px[y][x] and front.px[y][x] not in (CREAM, '#fff4d6', '#c0a077', '#3a2134', '#b99a6e', K):
                    keep.px[y][x] = g.px[y][x]
        d.css(f'.x{k}{i}{{animation-delay:-{k * .5 + i * 1.5:g}s}}')
        d.add(f'<g class="lt x{k}{i}">{keep.svg()}</g>')
    for cx, *_ in TREES:
        d.add(f'<circle cx="{cx}" cy="{G - 97}" r="13" fill="url(#gs)"/>')

    # ---- the train
    rail = Grid(W, H)
    rail.rect(0, G - 1, W, 1, '#6488bf')
    for x in range(1, W, 6):
        rail.rect(x, G, 3, 1, WOOD['b'])
    d.add(rail)
    cars = [train(f) for f in range(4)]
    L = cars[0].w
    base = cars[0].copy()
    same = lambda x, y: len({c.px[y][x] for c in cars}) == 1
    moving = [Grid(L, 32) for _ in cars]
    for y in range(32):
        for x in range(L):
            if not same(x, y):
                base.px[y][x] = None
                for m, c in zip(moving, cars):
                    m.px[y][x] = c.px[y][x]
    d.css('.wh{animation:wh .6s step-end infinite}').keys('wh', '0%{opacity:1}25%{opacity:0}')
    d.css('.tn{transform:translateX(8px);animation:tn 26s linear -5s infinite}').keys('tn', f'0%{{transform:translateX({W + 6}px)}}to{{transform:translateX(-{L + 10}px)}}')
    puffs = ''.join(f'<g class="pf q{i}"><path fill="{c}" d="{path([(6, 1, 4, 4), (5, 2, 6, 2)])}"/></g>' for i, c in enumerate(('#e3eefb', '#cfe0f4', '#ffffff')))
    d.css('.pf{animation:pf 1.8s linear infinite}.q1{animation-delay:-.6s}.q2{animation-delay:-1.2s}')
    d.keys('pf', '0%{transform:translate(0,2px);opacity:.9}to{transform:translate(20px,-17px);opacity:0}')
    wheel = ''
    for i, m in enumerate(moving):
        hide = ' opacity="0"' if i else ''
        d.css(f'.h{i}{{animation-delay:-{(4 - i) % 4 * .15:g}s}}')
        wheel += f'<g class="wh h{i}"{hide}>{m.svg()}</g>'
    d.add(f'<g class="tn"><g transform="translate(0 {G - 31})">{puffs}{base.svg()}{wheel}</g></g>')

    d.css('.sn{animation:sn linear infinite}').keys('sn', 'to{transform:translateY(130px)}')
    d.defs.append(f'<clipPath id="k"><path d="M0 0h{W}v{G - 3}h-{W}z"/></clipPath>')
    d.add('<g clip-path="url(#k)">')
    for i, (n, s, o, t) in enumerate(((52, 1, .8, 22), (24, 1, 1, 13), (8, 2, .9, 9))):
        d.css(f'.s{i}{{animation-duration:{t}s}}')
        d.add(f'<path class="sn s{i}" fill="#ffffff" opacity="{o}" d="{flakes(80 + i, n, s, W, 130)}"/>')
    d.add('</g></g>')
    print(name, f'{d.save(name) / 1024:.0f} KB')
