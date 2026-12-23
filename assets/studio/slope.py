"""git log : a year of contributions as a ski run. Newest first, so he starts in December."""
import datetime as dt
import json
import math
import random

from pix import Grid, mix, noise1, path, textw
from scenery import WOOD, pine, ridge
from sprites import K, PAL, _part, mini, skier, sled
from svg import Doc, flip, pct, rounded, tween

W, H, BASE, X0, STEP = 282, 142, 122, 9, 5
LOOP = 18
DAWN = ['#fff6ee', '#fbdcdc', '#dcb4d6', '#a893cf', '#7a78bd', '#555a9f']


def load(name='contributions.json'):
    user = json.load(open(name))['data']['user']['contributionsCollection']['contributionCalendar']
    weeks = [w['contributionDays'] for w in user['weeks']]
    return user['totalContributions'], weeks


def surface(values):
    """Snow settles over the bars: a smoothed upper envelope, one height per pixel."""
    n = len(values)
    env = [max(values[max(0, i - 1):i + 2]) for i in range(n)]
    ker = [math.exp(-(k / 1.5) ** 2 / 2) for k in range(-4, 5)]
    soft = [sum(ker[k + 4] * env[min(n - 1, max(0, i + k))] for k in range(-4, 5)) / sum(ker) for i in range(n)]
    out = []
    for x in range(W):
        p = min(n - 1.001, max(0, (x - X0 - STEP / 2) / STEP))
        i, f = int(p), p - int(p)
        g = lambda j: soft[min(n - 1, max(0, j))]
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        out.append(b + .5 * f * (c - a + f * (2 * a - 5 * b + 4 * c - d + f * (3 * (b - c) + d - a))))
    return out


def build(name):
    total, weeks = load()
    sums = [sum(d['contributionCount'] for d in w) for w in weeks]
    best = max((d for w in weeks for d in w), key=lambda d: d['contributionCount'])
    k = 50 / max(sums)
    top = [BASE - 7 - v * k for v in surface(sums)]

    d = Doc(W, H, f'git log as a ski run: {total:,} contributions in 2026, week by week from January to December. The best day was '
                  f'{dt.date.fromisoformat(best["date"]):%B} {int(best["date"][-2:])} with {best["contributionCount"]}. '
                  'Santa Claude skis down from December to January and rides the chairlift back up.')
    d.css('g,path,svg{transform-box:view-box}')
    d.defs.append(f'<clipPath id="c"><path d="{rounded(W, H, 4)}"/></clipPath>')
    d.add('<g clip-path="url(#c)">')

    # ---- sunrise
    sky = Grid(W, H)
    stops = [(0, '#231c55'), (22, '#43307a'), (44, '#7b4192'), (62, '#c05a8e'), (78, '#ee8378'), (92, '#ffb482'), (110, '#ffdca2')]
    wob = noise1(15, W, 9, 4)
    levels = 17
    tone = []
    for i in range(levels):
        y = 110 * i / (levels - 1)
        for (a, ca), (b, cb) in zip(stops, stops[1:]):
            if a <= y <= b:
                tone.append(mix(ca, cb, (y - a) / (b - a)))
                break
    for y in range(H):
        for x in range(W):
            v = (y + wob[x] * (1 + y / 60)) / 110 * (levels - 1)
            i = int(v) + (v % 1 > .62 and y % 2)
            sky.set(x, y, tone[max(0, min(levels - 1, i))])
    r = random.Random(9)
    for _ in range(46):
        sky.set(r.randrange(W), int(r.random() ** 1.6 * 40), r.choice(('#cdb8f0', '#ffffff', '#9f86d0')))
    sky.ellipse(64, 82, 17, 17, '#ffe9b8').ellipse(64, 82, 15, 15, '#fff6d8')
    for y, a, b in ((74, 20, 58), (77, 34, 96), (85, 60, 120), (63, 150, 214), (66, 168, 252), (48, 96, 150), (51, 110, 134), (57, 226, 276)):
        sky.rect(a, y, b - a, 1, mix(sky.get(140, y), '#fff0dc', .45)).rect(a + 5, y + 1, b - a - 12, 1, mix(sky.get(140, y), '#fff0dc', .22))
    d.add(sky)
    d.glow('gs', '#ffe6a8', .7, .45)
    d.add('<circle cx="64" cy="82" r="60" fill="url(#gs)"/>')
    hills = Grid(W, H)
    ridge(hills, 74, 108, 18, 26, '#d98aa6', '#a9639a', '#7d4d92', '#663f84')
    ridge(hills, 94, 122, 44, 17, '#a9699f', '#7f5096', '#5f4189', '#4e377b')
    d.add(hills)

    # ---- chairlift, always climbing back towards December
    slope = -.165
    cable = lambda x: 74 + x * slope
    lift = Grid(W, H)
    for x in (34, 128, 222):
        y = round(cable(x))
        for j in range(y, H):
            if j < top[x] + 6:
                lift.rect(x - 1, j, 3, 1, '#3a2a5e'); lift.set(x - 1, j, '#6a5494')
        lift.rect(x - 7, y - 2, 15, 2, '#3a2a5e').rect(x - 7, y - 3, 15, 1, '#fbdcdc')
    d.add(lift)
    gap = 47
    chairs = Grid(W + gap * 8, 150)
    riders = ['santa', None, 'elf', None]
    for i in range(int(W / gap) + 7):
        x = i * gap
        y = 100 + round(x * slope)
        chairs.rect(x + 14, y, 1, 7, '#3a2a5e')
        who = riders[i % 4]
        if who:
            body = mini(who, 'down')
            for yy in range(24, 34):
                for xx in range(34):
                    body.px[yy][xx] = None
            chairs.blit(body, x, y + 3)
        yy = y + (25 if who else 13)
        if who:
            chairs.rect(x + 14, y + 1, 1, 4, '#3a2a5e')
        chairs.rect(x + 6, yy, 17, 2, WOOD['d']).rect(x + 6, yy + 2, 17, 1, WOOD['b'])
        if not who:
            chairs.rect(x + 6, yy - 6, 1, 6, '#3a2a5e').rect(x + 22, yy - 6, 1, 6, '#3a2a5e').rect(x + 6, yy - 7, 17, 1, '#3a2a5e')
            chairs.rect(x + 8, yy - 1, 13, 1, DAWN[0])
    d.add(f'<path fill="none" stroke="#3a2a5e" d="M-2 {cable(-2) - 2.5:g}L{W + 2} {cable(W + 2) - 2.5:g}"/>')
    span = gap * 4
    d.keys('lf', f'to{{transform:translate({span}px,{span * slope:.2f}px)}}')
    d.css('.lf{animation:lf 26s linear infinite}')
    off = gap * 4 + 14
    d.add(f'<g class="lf">{chairs.svg(-off, round(cable(0)) - 100 - round(-off * -slope) + round(14 * -slope) - 6)}</g>')

    # ---- the run itself
    land = Grid(W, H)
    cuts = (0, 2, 5, 11, 20, 32)
    wv = [noise1(200 + j, W, 24, 1) for j in range(6)]
    for x in range(W):
        for y in range(round(top[x]), H):
            q = y - top[x]
            t = sum(q >= c + (wv[j][x] - .5) * (1 + j) for j, c in enumerate(cuts)) - 1
            land.set(x, y, DAWN[max(0, min(5, t))])
    trees = Grid(W, H)
    for x, h in ((14, 17), (47, 15), (84, 18), (96, 13), (140, 16), (186, 15), (268, 15)):
        pine(trees, x, round(top[x]) + 2, h, max(4, h // 3), ('#3b2a63', '#4c3576', '#6a4c94'), (DAWN[1], DAWN[2]), x)
    d.add(trees)
    # weekly bars, frozen inside the snow
    for i, v in enumerate(sums):
        h = round(v * k)
        x = X0 + i * STEP
        for y in range(BASE - h, BASE):
            under = land.get(x, y)
            c = '#5fd0e0' if (BASE - y) % 5 else '#8be6ee'
            land.rect(x, y, STEP - 1, 1, mix(c, under or DAWN[5], .28))
        if h:
            land.rect(x, BASE - h, STEP - 1, 1, '#e2fbff')
    # calendar rule
    land.rect(0, BASE, W, H - BASE, '#2a2358').rect(0, BASE, W, 1, '#4a3f8c')
    seen = None
    for i, w in enumerate(weeks):
        m = dt.date.fromisoformat(w[-1]['date'])
        if m.month != seen and i < len(weeks) - 2:
            seen = m.month
            land.text(X0 + i * STEP, BASE + 7, f'{m:%b}', '#fbdcdc')
            land.rect(X0 + i * STEP, BASE + 1, 1, 3, '#8f7fd0')
    d.add(land)

    # ---- best day flag
    bi = next(i for i, w in enumerate(weeks) if best in w)
    fx = X0 + bi * STEP + 2
    fy = round(top[fx])
    label = f'Best day: {best["contributionCount"]}'
    lw = textw(label) + 8
    flag = [Grid(lw + 6, 30) for _ in range(4)]
    for f, g in enumerate(flag):
        g.rect(lw + 2, 3, 2, 26, '#ffd257').rect(lw + 3, 3, 1, 26, '#c98a24')
        for i in range(lw):
            wave = round(math.sin(i / 7 + f * math.pi / 2) * 1.2 * min(1, i / 14))
            for j in range(11):
                g.set(lw + 1 - i, 5 + j + wave, PAL['r'] if j < 9 else PAL['R'])
        g.outline(K)
        g.text(6, 7, label, '#ffffff', shade=PAL['R'])
    d.add(d.strip('fl', flag, fx - lw - 2, fy - 27, .8))

    # ---- down from December
    TILT = [-.55, -.25, 0, .25, .55]
    def runner(cls, frames, ax, ay, delay, lead):
        w, h = frames[0].w, frames[0].h
        sheet = Grid(w * len(frames), h)
        for i, f in enumerate(frames):
            sheet.blit(f.flipped(), i * w, 0)
        ax = w - 1 - ax
        y_at = lambda x: top[max(0, min(W - 1, round(x)))]
        soft = lambda x: sum(y_at(x + j) for j in range(-6, 7)) / 13
        x, t, pts = W + ax + 4, 0, []
        while x > ax - w - 6:
            fall = (soft(x - 6) - soft(x + 6)) / 12          # >0 when heading downhill (leftwards)
            pts.append((t, x, min(soft(x), y_at(x) + 1), fall))
            v = max(26, 46 + fall * 60)
            x -= 5
            t += 5 / v
        dur = t
        mv = [(p[0] / LOOP, f'translate({p[1] - ax:.1f}px,{p[2] - ay:.1f}px)') for p in pts]
        ce = [(p[0] / LOOP, f'translateX(-{min(range(5), key=lambda q: abs(TILT[q] - p[3])) * w}px)') for p in pts]
        d.keys(cls, tween(mv + [(1, mv[-1][1])])).keys(cls + 'c', flip(ce))
        d.css(f'.{cls}{{transform:{mv[lead][1]};animation:{cls} {LOOP}s linear {delay}s infinite}}.{cls}c{{transform:{ce[lead][1]};animation:{cls}c {LOOP}s step-end {delay}s infinite}}')
        dots = lambda *q: path([(ax + 18 + a, ay + b, s, s) for a, b, s in q])
        spray = (f'<path class="pf" fill="#fff" d="{dots((0, -2, 2), (4, -4, 1), (7, -1, 2), (11, -5, 1))}"/>'
                 f'<path class="pf q" fill="#fff" d="{dots((-1, -4, 1), (3, -1, 2), (8, -4, 1), (13, -2, 1))}"/>')
        d.add(f'<g class="{cls}">{spray}<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}"><g class="{cls}c">{sheet.svg()}</g></svg></g>')
        return dur

    d.css('.pf{animation:pf .3s step-end infinite}.q{animation-delay:-.15s}').keys('pf', '0%{opacity:1}50%{opacity:0}')
    t1 = runner('sk', [skier(s) for s in TILT], 18, 32, -1.5, 17)
    t2 = runner('sd', [sled(s, s > .3) for s in TILT], 26, 36, -1.5 - LOOP / 2, 44)

    d.css('.sn{animation:sn linear infinite}').keys('sn', f'to{{transform:translateY({BASE}px)}}')
    d.defs.append(f'<clipPath id="k"><path d="M0 0h{W}v{BASE}h-{W}z"/></clipPath>')
    d.add('<g clip-path="url(#k)">')
    for i, (n, s, o, t) in enumerate(((36, 1, .7, 21), (14, 1, .95, 13))):
        d.css(f'.s{i}{{animation-duration:{t}s}}')
        rr = random.Random(300 + i)
        dots = [(rr.randrange(W), rr.randrange(BASE)) for _ in range(n)]
        d.add(f'<path class="sn s{i}" fill="#ffffff" opacity="{o}" d="{path([(x, y + q * BASE - BASE, s, s) for q in (0, 1) for x, y in dots])}"/>')
    d.add('</g></g>')
    print(name, f'{d.save(name) / 1024:.0f} KB', f'runs {t1:.1f}s {t2:.1f}s', label)
