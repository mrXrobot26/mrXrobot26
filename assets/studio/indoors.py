"""sleep : the fire is lit, the work is merged. Plus the three gift boxes that carry the links."""
import math
import random

from font import SIGN
from greeting import GREETING
from pix import Grid, mix, path, textw
from scenery import BULBS, DIMS, SNOW, WOOD, bulb, snowman
from sprites import K, PAL, _part, baba, mini, pose
from svg import Doc, pct, rounded

W, H, FLOOR = 282, 128, 98


def fire():
    out = []
    for f in range(6):
        g = Grid(48, 34)
        for x in range(-19, 20):
            a = f / 6 * math.tau
            lick = .62 + .24 * math.sin(x * .55 + a) + .2 * math.sin(x * .27 - a * 2 + 1) + .12 * math.sin(x * 1.3 + a * 3)
            h = max(0, (1 - (x / 20) ** 2) ** .8 * 27 * lick)
            for y in range(round(h)):
                u = y / max(1, h)
                v = abs(x) / 20
                c = '#fff6cf' if u + v * 1.5 < .32 else '#ffe07a' if u + v * 1.2 < .58 else '#ffab3d' if u + v * .8 < .85 else '#f0602f' if u < .93 else '#b8303a'
                g.set(24 + x, 31 - y, c)
        r = random.Random(f)
        for _ in range(4):
            g.set(24 + r.randint(-12, 12), r.randint(1, 10), r.choice(('#ffd257', '#ff8a3d')))
        out.append(g)
    return out


def stocking(c, dark):
    g = Grid(14, 18)
    g.rect(4, 5, 5, 6, c).rect(4, 11, 8, 4, c).rect(5, 15, 6, 1, c).rect(8, 5, 1, 7, dark).rect(6, 14, 6, 1, dark)
    g.rect(3, 2, 7, 3, '#ffffff').rect(3, 4, 7, 1, '#cfe0f4')
    return g.outline(K)


def cat(f):
    g = Grid(34, 18)
    c, dk, lt = '#d98a4e', '#a85f34', '#f0b27a'
    def body(t):
        t.ellipse(15, 11 - f * .4, 10, 5 + f * .4, c).ellipse(14, 9 - f * .5, 7, 3, lt)
        for x in (10, 14, 18):
            t.rect(x, 6 - f, 1, 4, dk)
        t.ellipse(25, 11, 5, 4, c).rect(21, 5, 2, 3, c).rect(27, 5, 2, 3, c).rect(22, 6, 1, 2, '#ffb3a0').rect(27, 6, 1, 2, '#ffb3a0')
        t.rect(5, 14, 17, 2, c).rect(4, 13, 3, 2, c).rect(17, 14, 5, 2, lt)
    g.blit(_part(34, 18, body))
    g.rect(22, 11, 3, 1, K).rect(27, 11, 2, 1, K)
    g.set(25, 12, '#ff8f8f')
    return g


def chair():
    back, arms = Grid(80, 72), Grid(80, 72)
    c, lt, dk = '#24634f', '#358a6c', '#17443a'
    def b(t):
        t.rect(14, 4, 52, 52, c).rect(12, 8, 56, 40, c).rect(18, 2, 44, 3, c).rect(18, 2, 44, 1, lt).rect(14, 4, 3, 46, lt).rect(62, 6, 4, 46, dk)
        for y in range(12, 46, 11):
            for x in range(24 + (y // 11 % 2) * 6, 60, 12):
                t.rect(x, y, 2, 2, dk).set(x, y, lt)
        t.rect(12, 56, 56, 9, c).rect(12, 56, 56, 1, lt).rect(12, 63, 56, 2, dk)
    back.blit(_part(80, 72, b))
    def a(t):
        for x in (6, 60):
            t.rect(x, 34, 14, 31, c).rect(x + 1, 32, 12, 3, c).rect(x + 1, 32, 12, 1, lt).rect(x, 35, 2, 28, lt).rect(x + 11, 35, 3, 30, dk)
            t.rect(x + 4, 38, 5, 5, dk).rect(x + 5, 39, 3, 3, c)
            t.rect(x + 3, 65, 4, 4, WOOD['c'])
    arms.blit(_part(80, 72, a))
    return back, arms


def sleep(name):
    d = Doc(W, H, 'sleep. Indoors by the fire, Santa Claude naps in an armchair next to a sleeping cat. A banner over the mantel '
                  'wishes everyone a happy new year in Arabic; the clock is a few minutes from 2027.')
    d.css('g,path,svg{transform-box:view-box}')
    d.defs.append(f'<clipPath id="c"><path d="{rounded(W, H, 4)}"/></clipPath>')
    d.add('<g clip-path="url(#c)">')
    r = random.Random(2)
    g = Grid(W, H)
    for y in range(FLOOR):                          # wallpaper
        for x in range(W):
            c = '#4a1d3a' if (x // 9) % 2 else '#431a37'
            if (x % 18, y % 14) in ((4, 4), (3, 5), (5, 5), (4, 6), (13, 11), (12, 12), (14, 12), (13, 13)):
                c = '#5d2745'
            g.set(x, y, c)
    g.rect(0, 74, W, FLOOR - 74, WOOD['b']).rect(0, 73, W, 2, WOOD['d']).rect(0, 75, W, 1, WOOD['a'])
    for x in range(0, W, 22):
        g.rect(x + 3, 79, 16, 15, WOOD['a']).rect(x + 4, 80, 15, 14, '#6d3c44')
    g.rect(0, FLOOR - 2, W, 2, WOOD['a'])
    for y in range(FLOOR, H):
        for x in range(W):
            row = (y - FLOOR) // 6
            c = (WOOD['c'], '#7d4540')[row % 2]
            if (y - FLOOR) % 6 == 5 or (x + row * 31) % 58 == 0:
                c = WOOD['b']
            elif (y - FLOOR) % 6 == 0:
                c = '#9a5748'
            g.set(x, y, c)
    # rug
    for y in range(107, 126):
        k = 1 - ((y - 116.5) / 10) ** 2
        half = 74 * k ** .5 if k > 0 else 0
        for x in range(round(122 - half), round(122 + half)):
            e = abs(x - 122) / max(1, half)
            q = ((x - 122) / 74) ** 2 + ((y - 116.5) / 10) ** 2
            g.set(x, y, '#ecd9ae' if .80 < q < .9 else '#a82a40' if q > .34 else '#1f5c4b' if q > .22 else '#a82a40')
    d.add(g)

    # ---- window: the party is still going outside
    wx, wy, ww, wh = 12, 16, 40, 46
    pane = Grid(W, H)
    for y in range(wy, wy + wh):
        pane.rect(wx, y, ww, 1, mix('#0f1845', '#4a7fb5', (y - wy) / wh))
    pane.ellipse(wx + 30, wy + 11, 5, 5, '#fff3cf')
    for x in range(wx, wx + ww):
        t = wy + wh - 9 - round(4 * math.sin((x - wx) / 9))
        pane.rect(x, t, 1, wy + wh - t, SNOW[2]); pane.set(x, t, SNOW[0])
    d.add(pane)
    d.defs.append(f'<clipPath id="w"><path d="M{wx} {wy}h{ww}v{wh}h-{ww}z"/></clipPath>')
    dots = [(wx + r.randrange(ww), wy + r.randrange(wh)) for _ in range(24)]
    d.css('.sn{animation:sn 7s linear infinite}').keys('sn', f'to{{transform:translateY({wh}px)}}')
    d.add(f'<g clip-path="url(#w)"><path class="sn" fill="#fff" d="{path([(x, y + k * wh, 1, 1) for k in (-1, 0) for x, y in dots])}"/></g>')
    fr = Grid(W, H)
    for a, b, w, h in ((wx - 3, wy - 3, ww + 6, 3), (wx - 3, wy + wh, ww + 6, 3), (wx - 3, wy, 3, wh), (wx + ww, wy, 3, wh),
                       (wx + ww // 2 - 1, wy, 2, wh), (wx, wy + 21, ww, 2)):
        fr.rect(a, b, w, h, '#ecd9ae')
    fr.rect(wx - 5, wy + wh + 3, ww + 10, 2, '#c0a077')
    for x0, s in ((wx, 1), (wx + ww - 1, -1)):       # drifts in the corners
        for i in range(12):
            fr.rect(x0 + s * i if s > 0 else x0 + s * i, wy + wh - max(1, 6 - i // 2), 1, max(1, 6 - i // 2), SNOW[0] if i < 10 else SNOW[1])
    for x0, s in ((wx - 9, 1), (wx + ww + 8, -1)):    # curtains
        for i in range(11):
            h = wh + 14 - abs(i - 3) // 2
            for y in range(h):
                pull = round(4 * math.sin(min(1, y / (h * .62)) * math.pi / 2)) if y < h * .62 else round(4 - 3 * (y - h * .62) / (h * .38))
                fr.set(x0 + s * (i - (pull if i > 6 else 0)), wy - 6 + y, (PAL['r'], PAL['R'], '#c42b3b')[i % 3])
    fr.rect(wx - 12, wy - 9, ww + 24, 3, '#ffd257').rect(wx - 12, wy - 7, ww + 24, 1, '#c98a24')
    d.add(fr)

    # ---- fireplace
    fx = 122
    p = Grid(W, H)
    for y in range(50, FLOOR + 1):
        for x in range(fx - 44, fx + 45):
            row = (y - 50) // 5
            seam = (y - 50) % 5 == 4 or (x + row % 2 * 6) % 12 == 0
            tone = ('#8a4350', '#944a54', '#7f3d4b')[(x // 12 * 7 + row * 5) % 3]
            p.set(x, y, '#5a2a3c' if seam else tone)
    for y in range(64, FLOOR + 1):
        half = 27 if y > 70 else round(27 * (1 - ((70 - y) / 7) ** 2 * .35))
        p.rect(fx - half - 2, y, half * 2 + 5, 1, '#3d1c2e')
        p.rect(fx - half, y, half * 2 + 1, 1, '#1a0f1e' if y < 90 else '#2b1420')
    p.rect(fx - 49, FLOOR - 1, 99, 4, '#6b4a5c').rect(fx - 49, FLOOR - 1, 99, 1, '#86617a').rect(fx - 49, FLOOR + 2, 99, 1, '#4a3148')
    m = Grid(W, H)
    m.rect(fx - 50, 44, 101, 6, WOOD['d']).rect(fx - 50, 44, 101, 1, WOOD['e']).rect(fx - 50, 48, 101, 2, WOOD['b'])
    p.blit(m.outline(K))
    # pine garland on the mantel
    for i in range(101):
        yy = 50 + round(abs(math.sin(i / 101 * math.pi * 3)) * 4)
        for j in range(3):
            p.set(fx - 50 + i, yy - 1 + j, ('#2f8f62', '#1d6b4b', '#14503f')[(i + j) % 3])
    # year blocks and candles
    p.text(fx - 17, 34, '2027', '#ffd257', SIGN, shade='#a8641c')
    for cx in (fx - 40, fx - 30, fx + 30, fx + 40):
        t = 34 if cx in (fx - 40, fx + 40) else 37
        p.rect(cx - 1, t, 3, 43 - t, '#fff4d6').rect(cx + 1, t, 1, 43 - t, '#cbb488')
    d.add(p)
    d.glow('gf', '#ff9a3d', .75, .5).glow('gc', '#ffe08a', .9, .3)
    logs = Grid(W, H)
    for x0, y0, w in ((fx - 17, FLOOR - 6, 34), (fx - 13, FLOOR - 10, 27)):
        logs.rect(x0, y0, w, 4, WOOD['b']).rect(x0, y0, w, 1, WOOD['c']).rect(x0, y0, 3, 4, WOOD['e']).rect(x0 + 1, y0 + 1, 1, 2, WOOD['c'])
    d.add(d.strip('fi', fire(), fx - 24, FLOOR - 39, .72), logs)
    d.css('.fk{animation:fk 1.7s ease-in-out infinite alternate}').keys('fk', '0%{opacity:.72}35%{opacity:1}60%{opacity:.82}to{opacity:.96}')
    d.add(f'<ellipse class="fk" cx="{fx}" cy="{FLOOR - 8}" rx="92" ry="54" fill="url(#gf)"/>')
    flame = lambda f: Grid(5, 7).stamp((['..#..', '..#..', '.##..', '.###.', '.###.', '..#..'], ['..#..', '..#..', '..##.', '.###.', '.###.', '..#..'])[f], {'#': '#ffe07a'})
    for i, (cx, t) in enumerate(((fx - 40, 34), (fx - 30, 37), (fx + 30, 37), (fx + 40, 34))):
        d.add(f'<circle cx="{cx + .5}" cy="{t - 4}" r="8" fill="url(#gc)"/>', d.strip(f'cn{i}', [flame(0), flame(1)], cx - 2, t - 6, (.9, 1.3, 1.1, .8)[i]))
    for x, c in ((fx - 38, ('#4f8fe8', '#2f5fb0')), (fx - 6, ('#2f9e6a', '#1d6b4b')), (fx + 25, ('#8a5fd0', '#5f3da0'))):
        d.add(stocking(*c).svg(x, 50))

    # ---- banner
    gw, gh = len(GREETING[0]), len(GREETING)
    b = Grid(W, H)
    x0, y0 = fx - gw // 2 - 9, 8
    def cloth(t):
        for x in range(gw + 18):
            dip = round(2.2 * math.sin(x / (gw + 17) * math.pi))
            t.rect(x0 + x, y0 + dip, 1, gh + 7, PAL['r'] if x % 40 > 1 else '#cf2d39')
            t.set(x0 + x, y0 + dip, '#ff6f60')
            t.rect(x0 + x, y0 + dip + gh + 5, 1, 2, '#ffd257')
    b.blit(_part(W, H, cloth))
    for j, row in enumerate(GREETING):
        for i, ch in enumerate(row):
            if ch == '#':
                b.set(x0 + 9 + i + 0, y0 + 3 + j + 1 + 1, PAL['R'])
    for j, row in enumerate(GREETING):
        for i, ch in enumerate(row):
            if ch == '#':
                b.set(x0 + 9 + i, y0 + 3 + j + 1, '#ffffff')
    for s, x in ((-1, x0), (1, x0 + gw + 17)):
        b.line(x, y0 + 1, x + s * 7, y0 - 6, '#ffd257')
    d.add(b)

    # ---- clock, a few minutes to twelve
    cx, cy = 240, 27
    c = Grid(W, H)
    c.ellipse(cx, cy, 13, 13, WOOD['c']).ellipse(cx, cy, 11, 11, '#fff4d6')
    for k in range(12):
        a = k / 12 * math.tau
        c.set(round(cx + math.sin(a) * 9), round(cy - math.cos(a) * 9), K)
    c.line(cx, cy, cx - 1, cy - 6, K).line(cx, cy, cx - 4, cy - 7, PAL['R']).rect(cx, cy, 1, 1, K)
    d.add(c.outline(K))

    # ---- table with tea and biscuits
    t = Grid(W, H)
    def table(q):
        q.rect(176, 88, 22, 3, WOOD['d']).rect(176, 88, 22, 1, WOOD['e']).rect(185, 91, 4, 17, WOOD['c']).rect(180, 108, 14, 2, WOOD['b'])
    t.blit(_part(W, H, table))
    t.blit(_part(W, H, lambda q: q.rect(179, 80, 7, 7, '#7dffb0').rect(179, 80, 7, 1, '#d9ffe8').rect(186, 82, 2, 3, '#4fc98a').rect(180, 80, 5, 1, '#8a5a3c')))
    t.blit(_part(W, H, lambda q: q.rect(190, 86, 8, 1, '#ffffff').rect(191, 84, 3, 2, '#f3dcae').rect(194, 84, 3, 2, '#e8c88f').rect(192, 82, 3, 2, '#fff4d6')))
    d.add(t)
    d.css('.st{animation:st 2.4s linear infinite}.sb{animation-delay:-1.2s}').keys('st', '0%{transform:translateY(3px);opacity:0}30%{opacity:.7}to{transform:translateY(-8px);opacity:0}')
    d.add('<path class="st" fill="#fff" opacity=".5" d="M181 74h1v2h1v2h-1v-1h-1z"/><path class="st sb" fill="#fff" opacity=".4" d="M184 73h1v3h-1v2h-1v-3h1z"/>')

    # ---- the sleeper
    back, arms = chair()
    ox, oy = 194, 44
    d.add(back.svg(ox, oy))
    nap = []
    for k in (0, 1):
        nap.append(baba(pose(face='sleep', hat='R', head=(2, 3 - k), lean=1, beard=1,
                             armL=((-15, -5), (-7, -1 - k)), armR=((15, -5), (8, 0 - k)),
                             legL=(-7, 0, -1), legR=(7, 0, 1))))
    d.add(d.strip('nz', nap, ox + 10, oy + 1, 3.2, order=[0, 1]))
    d.add(arms.svg(ox, oy))
    d.css('.zz{animation:zz 4.8s linear infinite}.z1{animation-delay:-1.6s}.z2{animation-delay:-3.2s}')
    d.keys('zz', '0%{transform:translate(0,6px);opacity:0}15%{opacity:1}50%{transform:translate(4px,-8px)}75%{opacity:1}to{transform:translate(1px,-24px);opacity:0}')
    for i, (s, x, y) in enumerate((('z', 256, 62), ('z', 260, 56), ('Z', 262, 50))):
        z = Grid(9, 9).text(1, 1, s, '#cfe4ff').outline(K)
        d.add(f'<g transform="translate({x} {y})"><g class="zz z{i}">{z.svg()}</g></g>')
    d.add(d.strip('ct', [cat(0), cat(1)], 74, 104, 2.6))

    # ---- lights along the ceiling
    wire, dim, lit = Grid(W, H), Grid(W, H), [Grid(W, H) for _ in BULBS]
    k = 0
    for a, b_ in ((-6, 60), (60, 122), (122, 190), (190, 288)):
        for x in range(a, b_ + 1):
            u = (x - a) / (b_ - a)
            wire.set(x, round(1 + 6 * 4 * u * (1 - u) * .7), '#1d3a34')
        n = round((b_ - a) / 11)
        for i in range(n):
            u = (i + .5) / n
            x, y = round(a + (b_ - a) * u), round(2 + 6 * 4 * u * (1 - u) * .7)
            bulb(dim, x, y, DIMS[k % 5], True)
            bulb(lit[k % 5], x, y, BULBS[k % 5])
            k += 1
    d.add(wire, dim)
    d.css('.lt{animation:lt 5s ease-in-out infinite}').keys('lt', '0%,to{opacity:1}50%{opacity:.15}')
    for i, q in enumerate(lit):
        d.css(f'.l{i}{{animation-delay:-{i}s}}')
        d.add(f'<g class="lt l{i}">{q.svg()}</g>')
    d.glow('gv', '#12081c', 0, 0)
    d.add('</g>')
    print(name, f'{d.save(name) / 1024:.0f} KB')


def gift(name, label, who, box, delay):
    """A gift that opens now and then to show who is inside. Transparent background."""
    w, h = 93, 74
    c, dk, lt, rb, rd = box
    d = Doc(w, h, f'{label}: a gift box that keeps popping open')
    d.css('g,path,svg{transform-box:view-box}')
    bx, by, bw, bh = 12, 38, 69, 28
    snow = Grid(w, h)
    for x in range(3, 90):
        u = (x - 46.5) / 44
        t = round(68 - 5 * (1 - u ** 4) + math.sin(x / 4) * .8)
        b = round(69 + 3 * (1 - u ** 4))
        for y in range(t, b):
            snow.set(x, y, SNOW[0] if y < t + 2 else SNOW[2] if y > b - 2 else SNOW[1])
    d.add(snow)
    inside = Grid(w, h)
    inside.rect(bx + 1, by - 4, bw - 2, 8, '#1a1230')
    d.add(inside)
    d.glow('g', '#ffe08a', .85, .45)
    d.css(f'.gl{{opacity:.7;animation:gl 6s ease-in-out {delay}s infinite}}').keys('gl', '0%,8%{opacity:0}16%,58%{opacity:1}68%,to{opacity:0}')
    d.add(f'<ellipse class="gl" cx="46" cy="{by - 6}" rx="44" ry="22" fill="url(#g)"/>')

    # the guest rises behind the box front
    frames = []
    for f in (0, 1):
        g = Grid(38, 40)
        if who == 'snowman':
            g.blit(snowman(f, f).crop(0, 0, 34, 24), 2, 2)
        else:
            g.blit(mini(who, 'up'), 2 + f, 3)
        frames.append(g)
    lift = '0%,10%{{transform:translateY({0}px)}}17%{{transform:translateY({1}px)}}21%,33%,45%,57%{{transform:translateY({2}px)}}27%,39%,51%{{transform:translateY({3}px)}}66%,to{{transform:translateY({0}px)}}'
    d.keys('up', lift.format(18, -1, 0, 2)).keys('ld', lift.format(0, -19, -18, -16))
    d.css(f'.up{{animation:up 6s ease-out {delay}s infinite}}.ld{{transform:translateY(-18px);animation:ld 6s ease-out {delay}s infinite}}')
    d.add(f'<g class="up">{d.strip("wv", frames, 27, 21 if who == "snowman" else 12, .6)}</g>')

    front = Grid(w, h)
    def body(t):
        t.rect(bx, by, bw, bh, c).rect(bx, by, 2, bh, lt).rect(bx + bw - 4, by, 4, bh, dk).rect(bx, by + bh - 2, bw, 2, dk)
        t.rect(bx, by, bw, 3, dk)
        t.rect(bx + 7, by, 5, bh, rb).rect(bx + 11, by, 1, bh, rd)
    front.blit(_part(w, h, body))
    tw = textw(label)
    tx = bx + 12 + (bw - 14 - tw - 8) // 2
    front.blit(_part(w, h, lambda t: t.rect(tx + 1, by + 7, tw + 6, 13, '#fff4d6').rect(tx, by + 8, tw + 8, 11, '#fff4d6').rect(tx + 1, by + 19, tw + 6, 1, '#c0a077')))
    front.text(tx + 4, by + 10, label, '#241b36')
    d.add(front)

    lid = Grid(w, h)
    def top(t):
        t.rect(bx - 3, by - 7, bw + 6, 8, c).rect(bx - 3, by - 7, bw + 6, 1, lt).rect(bx - 3, by, bw + 6, 1, dk).rect(bx + bw - 1, by - 7, 4, 8, dk)
        t.rect(bx + 7, by - 7, 5, 8, rb).rect(bx + 11, by - 7, 1, 8, rd)
        for s in (-1, 1):
            m = bx + 9
            t.ellipse(m + s * 5, by - 11, 4, 3, rb if s < 0 else rd).ellipse(m + s * 5, by - 11, 1, 1, dk)
        t.rect(bx + 7, by - 11, 5, 4, rb)
    lid.blit(_part(w, h, top))
    d.add(f'<g class="ld">{lid.svg()}</g>')
    print(name, f'{d.save(name) / 1024:.0f} KB')


GIFTS = [
    ('LinkedIn', 'elf', ('#3f7fe0', '#2a57a8', '#7fb0ff', '#ffffff', '#cfe0f4'), -1),
    ('YouTube', 'santa', ('#e0343f', '#a81c38', '#ff7a6c', '#ffd257', '#c98a24'), -5),
    ('X', 'snowman', ('#5b5488', '#3d3766', '#8c86bd', '#7dffb0', '#2fae83'), -3),
]
