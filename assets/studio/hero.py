"""The big scene: a dance under the gate to 2027."""
import math
import random

from pix import Grid, mix, noise1, path, textw
from scenery import (BULBS, DIMS, PINE, SNOW, boombox, bulb, cabin, gate, icicles, lantern, moon, pine,
                     present, ridge, snowbank, snowcap, snowman, xmas_tree)
from sprites import DANCE, K, PAL, baba, skier, sled, sleigh
from svg import Doc, flip, pct, rounded, tween

W, H = 282, 160          # the scene
FULL = 190                # scene plus dialogue box
LOOP = 24


def sky():
    g = Grid(W, H)
    stops = [(0, '#0b1134'), (18, '#0f1845'), (40, '#162a62'), (62, '#1f4180'), (82, '#31639f'), (98, '#5b92bd'), (120, '#9cc3d6')]
    levels = 15
    wob = noise1(5, W, 12, 3.2)
    bands = []
    for k in range(levels):
        y = 120 * k / (levels - 1)
        for (a, ca), (b, cb) in zip(stops, stops[1:]):
            if a <= y <= b:
                bands.append(mix(ca, cb, (y - a) / (b - a)))
                break
    for y in range(H):
        for x in range(W):
            v = (y + wob[x] * (1 + y / 90)) / 120 * (levels - 1)
            k = int(v)
            if v - k > .62 and y % 2:
                k += 1
            g.set(x, y, bands[max(0, min(levels - 1, k))])
    return g


def aurora(seed, x0, x1, base, amp, tall, tones):
    """A curtain of light as three translucent paths, brightest at the hem."""
    n = x1 - x0
    a, b, c = noise1(seed, n, 5, amp), noise1(seed + 1, n, 9, 1), noise1(seed + 2, n, 34, 1)
    layers = [[], [], [], []]
    for i in range(0, n, 2):
        fade = min(1, i / 36, (n - i) / 36)
        hem = round(base + a[i] + 3 * math.sin(i / 17))
        t = round(tall * (.35 + .65 * b[i]) * (.55 + .6 * c[i]) * fade)
        if t < 4:
            continue
        cut = [hem, hem - round(t * .18), hem - round(t * .42), hem - round(t * .72), hem - t]
        for k in range(4):
            if cut[k] - cut[k + 1] > 0:
                layers[k].append((x0 + i, cut[k + 1], 2, cut[k] - cut[k + 1]))
    return ''.join(f'<path fill="{c}" opacity="{o}" d="{path(r)}"/>'
                   for r, (c, o) in zip(layers, tones) if r)


def ground():
    """Height of the snow for every x: a ski hill, a kicker, then the village."""
    r = noise1(77, W, 20, 3)
    top = []
    for x in range(W):
        if x < 66:
            y = 84 + x * .43 + r[x] * .5
        elif x < 76:
            y = 112.6 - (x - 66) * .5
        elif x < 82:
            y = 108 + (x - 76) * 3.6
        else:
            y = 129 + r[x] * .6 - max(0, x - 205) * .06
        top.append(round(y))
    return top


def run_height(x, top):
    """Where skis touch at x: the hill, the jump, the landing, the flat."""
    if x < 76:
        return 84 + x * .43 if x < 66 else 112.6 - (x - 66) * .5
    if x < 132:                                    # airborne
        t = (x - 76) / 56
        return 107.5 + t * (152 - 107.5) - math.sin(t * math.pi) * 25
    return 152


def burst(size, colours, seed, frames=12):
    """A firework as a flip-book; the first and last frames are empty."""
    r = random.Random(seed)
    c = size // 2
    hot, cool = colours
    outer = [(i / 22 * math.tau + r.uniform(-.08, .08), r.uniform(.8, 1)) for i in range(22)]
    inner = [(i / 11 * math.tau + .3, r.uniform(.38, .5)) for i in range(11)]
    out = [Grid(size, size)]
    for f in range(1, frames - 1):
        t = f / (frames - 2)
        g = Grid(size, size)
        reach = (c - 5) * (1 - (1 - t) ** 2.8)
        for i, (a, s) in enumerate(outer + inner):
            tail = 5 if t < .55 else 3 if t < .8 else 1
            for back in range(tail - 1, -1, -1):
                q = reach * s - back * (1.5 if t < .4 else 1.1)
                if q < 1:
                    continue
                if t > .7 and (i + f) % 3 == 0 or t > .85 and (i * 5 + f) % 4 < 2:
                    continue
                x, y = c + math.cos(a) * q, c + math.sin(a) * q + t * t * 6
                shade = '#ffffff' if back == 0 and t < .6 else hot if back < 2 else cool
                g.set(round(x), round(y), shade)
                if back == 0 and .25 < t < .7 and i % 2 == 0 and i < 22:
                    g.set(round(x) + 1, round(y), hot)
        if f <= 2:
            g.ellipse(c, c, 4 - f, 4 - f, '#ffffff')
        out.append(g)
    out.append(Grid(size, size))
    return out


def smoke():
    r = random.Random(4)
    fr = []
    for f in range(8):
        g = Grid(26, 34)
        for k in range(4):
            u = (k + f / 8) / 4
            y = 31 - u * 28
            x = 7 + u * u * 13 + math.sin(u * 6) * 1.4
            rad = 1 + u * 3.1
            if u < .93:
                g.ellipse(round(x), round(y), rad, rad * .85, mix('#c9d6ea', '#4a6da3', u))
        fr.append(g)
    return fr


def pond():
    g = Grid(W, H)
    cx, cy, rx, ry = 141, 147, 57, 11
    g.ellipse(cx, cy, rx + 2, ry + 1, SNOW[3]).ellipse(cx, cy - 1, rx + 2, ry + 1, SNOW[0])
    ice = Grid(W, H)
    ice.ellipse(cx, cy, rx, ry, '#5f9bd0')
    r = random.Random(8)
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ice.get(x, y):
                v = (x + y * 3) % 37
                if v < 3:
                    ice.set(x, y, '#8cc0e8')
                elif v == 4:
                    ice.set(x, y, '#c4e4f8')
                elif y > cy + ry * .45:
                    ice.set(x, y, '#4d86bf')
    for y in range(cy - ry, cy + ry + 1):          # the near rim throws a shadow on the ice
        for x in range(cx - rx, cx + rx + 1):
            if ice.get(x, y) and not ice.get(x, y - 1):
                ice.set(x, y, '#3f73ad')
    g.blit(ice)
    return g, (cx, cy, rx, ry)


NOTES = {
    'one': ['..##.', '..#.#', '..#..', '..#..', '###..', '###..'],
    'two': ['.#####', '.#...#', '.#...#', '.#...#', '##..##', '##..##'],
}


def flakes(seed, n, size, w=W, h=H):
    r = random.Random(seed)
    pts = [(r.randrange(w), r.randrange(h)) for _ in range(n)]
    return path([(x, y + k * h - h, size, size) for k in (0, 1) for x, y in pts])


FLAKE = [['#..#..#', '.#.#.#.', '..###..', '###.###', '..###..', '.#.#.#.', '#..#..#'],
         ['...#...', '.#.#.#.', '..#.#..', '##...##', '..#.#..', '.#.#.#.', '...#...'],
         ['...#...', '...#...', '...#...', '#######', '...#...', '...#...', '...#...'],
         ['...#...', '.#.#.#.', '..#.#..', '##...##', '..#.#..', '.#.#.#.', '...#...']]

CHAT = ('make my GitHub feel like Christmas',
        [('Jingling... (esc to interrupt)', 4.6), ('Ho ho ho! Snow is live in production.', 5.6),
         ('All tests green. All noses red.', 5.4), ('Happy New Year from Bess Gates!', 5.4)])


def dialogue(d, clip, chat):
    """A terminal, styled as the talk box of an old game. Types itself out on a 24 s loop."""
    x0, w = clip[0] + 7, clip[2] - 14
    y0, h = 157, 31
    box = Grid(W, FULL)
    box.rect(x0 + 2, y0, w - 4, h, K).rect(x0, y0 + 2, w, h - 4, K).rect(x0 + 1, y0 + 1, w - 2, h - 2, K)
    box.rect(x0 + 2, y0 + 1, w - 4, h - 2, '#ecd9ae').rect(x0 + 1, y0 + 2, w - 2, h - 4, '#ecd9ae')
    box.rect(x0 + 2, y0 + h - 2, w - 4, 1, '#c0a077').rect(x0 + w - 2, y0 + 2, 1, h - 4, '#c0a077')
    box.rect(x0 + 3, y0 + 2, w - 6, h - 4, INK).rect(x0 + 2, y0 + 3, w - 4, h - 6, INK)
    name = 'Santa Claude'
    tag = textw(name) + 9
    box.rect(x0 + 8, y0 - 6, tag, 12, K).rect(x0 + 9, y0 - 5, tag - 2, 10, PAL['r']).rect(x0 + 9, y0 + 4, tag - 2, 1, PAL['R'])
    box.text(x0 + 13, y0 - 4, name, '#ffffff', shade=PAL['R'])
    if w > 200:
        code = 'Claude Code'
        cw = textw(code) + 8
        bx = x0 + w - cw - 9
        box.rect(bx, y0 - 6, cw + 2, 12, K).rect(bx + 1, y0 - 5, cw, 10, '#ecd9ae').rect(bx + 1, y0 + 4, cw, 1, '#c0a077')
        box.text(bx + 5, y0 - 4, code, K)
    d.add(box)

    tx, line = x0 + 9, [y0 + 9, y0 + 19]
    d.add(Grid(W, FULL).text(tx, line[0], '>', PAL['g']))

    def typed(key, text, colour, x, y, start, end, rest):
        n, tw = len(text), textw(text)
        g = Grid(tw + 6, 9).text(0, 0, text, colour)
        speed = n * .045
        d.keys(key, f'0%,{pct(start / LOOP)}{{transform:translateX(0);animation-timing-function:steps({n})}}'
                    f'{pct((start + speed) / LOOP)},to{{transform:translateX({tw + 6}px)}}')
        d.css(f'.{key}{{transform:translateX({tw + 6}px);animation:{key} {LOOP}s linear infinite}}')
        show = ''
        if end:
            stops = [(0, 0), (start / LOOP, 1), (end / LOOP, 0)] if start else [(0, 1), (end / LOOP, 0)]
            d.keys(key + 'o', flip([(t, v) for t, v in stops if t < 1], 'opacity'))
            d.css(f'.{key}o{{opacity:{int(rest)};animation:{key}o {LOOP}s step-end infinite}}')
            show = f' class="{key}o"'
        d.add(f'<g{show}><svg x="{x}" y="{y}" width="{tw + 6}" height="9" viewBox="0 0 {tw + 6} 9">{g.svg()}'
              f'<g class="{key}"><path fill="{INK}" d="M0 0h{tw + 6}v9h-{tw + 6}z"/><path fill="{PAL["g"]}" d="M0 0h4v7h-4z"/></g></svg></g>')

    ask, answers = chat
    typed('c', ask, '#ffffff', tx + 9, line[0], .4, None, True)
    t = .4 + len(ask) * .045 + .6
    for i, (text, stay) in enumerate(answers):
        end = min(LOOP, t + stay)
        last = i == len(answers) - 1
        typed(f'c{i}', text, ('#8fd0ff', '#ffe9b0', '#8affb4', '#ffd257')[i % 4], tx + 9, line[1], t, LOOP if last else end, last)
        if i == 0:
            d.keys('fx', flip([(0, 0), (t / LOOP, 1), (end / LOOP, 0)], 'opacity'))
            d.css(f'.fx{{opacity:0;animation:fx {LOOP}s step-end infinite}}')
            spin = [Grid(8, 8).stamp(f, {'#': '#8fd0ff'}) for f in FLAKE]
            d.add(f'<g class="fx">{d.strip("fs", spin, tx - 1, line[1], .8)}</g>')
        t = end


INK = '#101a36'


def build(name, view=None, tree_x=216, chat=None):
    d = Doc(W, FULL, 'Pixel-art winter night: Santa Claude, a terminal in a Santa suit, dances on a frozen pond under a '
                     'timber gate that reads Bess Gates, 2027. Helpers ski and sled past while fireworks go off.',
            view and (view[0], 0, view[2], FULL))
    d.css('g,path,svg{transform-box:view-box}')
    clip = view or (0, 0, W, H)
    d.defs.append(f'<clipPath id="c"><path d="{rounded(clip[2], clip[3], 4, clip[0], clip[1])}"/></clipPath>')
    d.add('<g clip-path="url(#c)">')

    # ---- sky
    d.add(sky())
    r = random.Random(21)
    groups = [[], [], [], []]
    for i in range(86):
        x, y = r.randrange(4, W - 4), int(r.random() ** 1.5 * 74) + 8
        groups[i % 4].append((x, y, 1, 1))
        if i % 14 == 0:
            groups[i % 4] += [(x - 1, y, 1, 1), (x + 1, y, 1, 1), (x, y - 1, 1, 1), (x, y + 1, 1, 1)]
    d.add(f'<path fill="#b9cdf2" opacity=".75" d="{path(groups[0])}"/>')
    d.css('.tw{animation:tw 4s steps(4) infinite alternate}').keys('tw', '0%{opacity:1}60%{opacity:.75}to{opacity:.12}')
    for k in (1, 2, 3):
        d.add(f'<path class="tw t{k}" fill="{("", "#ffffff", "#ffe9b8", "#cfe4ff")[k]}" d="{path(groups[k])}"/>')
        d.css(f'.t{k}{{animation-delay:-{k * 1.3:g}s}}')

    # ---- aurora
    green = [('#c8ffe2', .5), ('#5ff2b4', .42), ('#2fc9a6', .27), ('#4a7fe0', .16)]
    violet = [('#d9d0ff', .34), ('#a08cff', .3), ('#7a6af0', .2), ('#5a55c8', .12)]
    d.add(f'<g class="au a1">{aurora(3, 100, 290, 50, 16, 48, green)}</g>')
    d.add(f'<g class="au a2">{aurora(14, 104, 290, 40, 18, 42, violet)}</g>')
    d.add(f'<g class="au a3">{aurora(29, 108, 290, 56, 12, 40, green)}</g>')
    d.css('.au{animation:au 11s ease-in-out infinite alternate}.a2{animation-duration:14s;animation-delay:-5s}'
          '.a3{animation-duration:9s;animation-delay:-7s;opacity:.4}')
    d.keys('au', '0%{opacity:.25;transform:translateX(-7px)}to{opacity:1;transform:translateX(7px)}')

    # ---- moon
    d.glow('gm', '#fff0c2', .5, .3)
    d.add('<circle cx="46" cy="36" r="46" fill="url(#gm)"/>')
    d.add(moon().svg(46 - 14, 36 - 14))

    # ---- the late shift
    fl = d.strip('sl', [sleigh(0), sleigh(1)], 0, 0, .5)
    trail = path([(-3 - i * 3 - (i * i) // 9, 9 + (i * 7) % 5 - i // 6, 1, 1) for i in range(16)])
    d.add(f'<g class="fly"><g class="tr"><path fill="#ffd98a" d="{trail}"/></g>{fl}</g>')
    d.css(f'.fly{{transform:translate(196px,17px);animation:fly {LOOP}s linear -13s infinite}}.tr{{animation:tw .5s steps(2) infinite alternate}}')
    pts = []
    for i in range(25):
        u = i / 24
        pts.append((u * .46, f'translate({round(-80 + u * 370)}px,{round(26 - 13 * math.sin(u * math.pi) + 3 * math.sin(u * 14), 1):g}px)'))
    d.keys('fly', tween(pts + [(1, 'translate(320px,26px)')]))

    # ---- fireworks: a spark climbs, a flash, then the burst
    shots = [(224, 40, 59, ('#ffd257', '#ff8a3d'), 0), (84, 36, 47, ('#ff7a9c', '#b8336a'), 1.7), (262, 46, 47, ('#7dffb0', '#2a9f7c'), 3),
             (200, 34, 53, ('#8fe3ff', '#3f86dc'), 4.7), (74, 48, 41, ('#ffd257', '#ff6f60'), 6.1), (246, 34, 59, ('#ffb3f0', '#9b59d6'), 7.4)]
    d.css('.fw{animation:fw 9s linear infinite}').keys('fw', '0%{opacity:0}1%{opacity:.8}7%,to{opacity:0}')
    d.css('.rk{animation:rk 9s ease-out infinite}')
    d.keys('rk', '0%{transform:translateY(0);opacity:0}91%{transform:translateY(0);opacity:1}99%{opacity:1}to{transform:translateY(-46px);opacity:0}')
    for i, (x, y, s, c, t) in enumerate(shots):
        fr = burst(s, c, i + 3)
        n = len(fr)
        sheet = Grid(s * n, s)
        for k, f in enumerate(fr):
            sheet.blit(f, k * s, 0)
        d.keys(f'f{s}', f'0%{{transform:translateX(0);animation-timing-function:steps({n - 1})}}17%,to{{transform:translateX(-{s * (n - 1)}px)}}')
        rest = 5 if i in (0, 1) else 0
        when = f'animation-delay:{t - 9:g}s'
        d.css(f'.b{i}{{transform:translateX(-{rest * s}px);animation:f{s} 9s infinite}}.w{i}{{{when}}}')
        d.glow(f'gf{i}', c[0], .5, .3)
        d.add(f'<circle class="fw w{i}" opacity="0" cx="{x}" cy="{y}" r="{s * .75:g}" fill="url(#gf{i})"/>'
              f'<path class="rk w{i}" opacity="0" fill="{c[0]}" d="M{x} {y + 46}h1v5h-1z"/>'
              f'<svg x="{x - s // 2}" y="{y - s // 2}" width="{s}" height="{s}" viewBox="0 0 {s} {s}"><g class="b{i} w{i}">{sheet.svg()}</g></svg>')

    # ---- far country
    far = Grid(W, H)
    ridge(far, 60, 104, 12, 21, '#a9c3e4', '#6f93c4', '#41659d', '#34548a')
    ridge(far, 82, 116, 5, 16, '#86a8d3', '#5880b5', '#2f5087', '#274478')
    r = random.Random(6)
    for x in range(-4, W + 8, 7):
        pine(far, x + r.randint(-2, 2), 122 + r.randint(-3, 3), r.randint(16, 25), r.randint(5, 7), PINE['far'], None, x)
    for x in range(78, W + 8, 11):
        pine(far, x + r.randint(-3, 3), 131 + r.randint(-2, 2), r.randint(24, 36), r.randint(7, 10), PINE['mid'], (SNOW[2], SNOW[3]), x)
    d.add(far)

    # ---- village
    top = ground()
    front = Grid(W, H)
    for x, b, h, w in ((8, 90, 27, 9), (27, 97, 31, 10), (54, 108, 25, 8)):
        pine(front, x, b, h, w, PINE['mid'], (SNOW[1], SNOW[3]), x)
    snowbank(front, top, SNOW)
    # tracks on the hill
    for x in range(0, 70):
        y = round(84 + x * .43) + 2
        front.set(x, y, SNOW[3])
        front.set(x, y + 4, SNOW[3])
    for x, c in ((18, PAL['r']), (36, '#3f8fe0'), (54, PAL['r'])):       # slalom flags
        y = round(84 + x * .43) + 9
        front.rect(x, y - 11, 1, 12, K).rect(x + 1, y - 11, 5, 4, c).rect(x + 1, y - 8, 5, 1, mix(c, '#000000', .3))
        front.rect(x - 1, y, 4, 1, SNOW[4])
    home, wins = cabin(226, 77)
    front.blit(home, 226, 77)
    snowcap(front, 230, 282, 134, 9, 2, False)
    icepond, (px, py, prx, pry) = pond()
    front.blit(icepond)
    arch, plank = gate()
    # shadows under posts
    front.rect(90, 137, 14, 2, SNOW[3]).rect(179, 137, 14, 2, SNOW[3])
    front.blit(arch, 83, 34)
    snowcap(front, 89, 104, 139, 2, 2, False)
    snowcap(front, 178, 193, 139, 3, 2, False)
    lamp = lantern()
    front.blit(lamp, 73, 64).blit(lamp, 196, 64) if False else None
    tree, spots, star = xmas_tree()
    tx, ty = tree_x - 30, 58
    front.ellipse(tree_x, 139, 22, 3, SNOW[3])
    front.blit(tree, tx, ty)
    for w, h, c, x, y in ((13, 10, ('#4f7fe0', '#2f55a8', '#ffd257', '#c98a24'), tree_x - 27, 128),
                          (10, 13, ('#e0343f', '#a81c38', '#ffffff', '#cfe0f4'), tree_x + 5, 126),
                          (12, 8, ('#8a5fd0', '#5f3da0', '#7dffb0', '#2fae83'), tree_x + 17, 132)):
        front.blit(present(w, h, *c), x, y)
    d.add(front)
    d.add(f'<g>{d.strip("sm", smoke(), 226 + 45, 77 - 28, 1.6)}</g>')

    # ---- year plank swings on its chains
    swing = []
    for s in (-1, 0, 1):
        g = Grid(plank.w + 4, plank.h + 2)
        for y in range(plank.h):
            for x in range(plank.w):
                if plank.px[y][x]:
                    g.set(x + 2 + round(s * y / plank.h * 1.6), y, plank.px[y][x])
        swing.append(g)
    d.add(d.strip('sw', swing, 83 + 58 - swing[0].w // 2, 60, 4, order=[1, 2, 2, 1, 0, 0], rest=1))

    # ---- lights: dim bulbs are always there, bright ones take turns
    lit, glow = [Grid(W, H) for _ in BULBS], [[] for _ in BULBS]
    dim = Grid(W, H)

    def light(x, y, k):
        k %= 5
        bulb(dim, x, y, DIMS[k], True)
        bulb(lit[k], x, y, BULBS[k])
        glow[k] += [(x - 1, y - 2, 4, 6), (x - 2, y - 1, 1, 4), (x + 3, y - 1, 1, 4)]

    for i, (x, y) in enumerate(spots):
        light(tx + x, ty + y, i)
    for i in range(12):                              # along the eaves
        half = 4 + i * 2.6
        yy = 77 + 15 + round((half - 2) / 1.55)
        for s in (-1, 1):
            X = 226 + 33 + round(s * half)
            if X < W - 2 and X > tree_x + 22:
                light(X, yy, i + (s > 0))
    for i in range(9):                               # under the sign
        u = i / 8
        light(round(100 + u * 80), round(61 + math.sin(u * math.pi * 3) ** 2 * 3) if not 34 < i * 10 < 46 else 61, i + 2)
    # a garland across the top of the picture
    wire = Grid(W, H)
    posts = [clip[0] - 6, clip[0] + clip[2] * .27, clip[0] + clip[2] * .5, clip[0] + clip[2] * .74, clip[0] + clip[2] + 6]
    k = 0
    for a, b in zip(posts, posts[1:]):
        prev = None
        n = 7
        for x in range(round(a), round(b) + 1):
            u = (x - a) / (b - a)
            y = 5 + 11 * 4 * u * (1 - u)
            wire.set(x, round(y), '#0a2a2c')
        for i in range(n):
            u = (i + .5) / n
            x, y = a + (b - a) * u, 5 + 11 * 4 * u * (1 - u)
            light(round(x) - 1, round(y) + 1, k)
            k += 1
    d.add(wire, dim)
    d.css('.lt{animation:lt 2.5s step-end infinite}').keys('lt', '0%{opacity:1}60%{opacity:.12}')
    for i, g in enumerate(lit):
        d.add(f'<g class="lt l{i}"><path fill="{BULBS[i]}" opacity=".26" d="{path(glow[i])}"/>{g.svg()}</g>')
        d.css(f'.l{i}{{animation-delay:-{i * .5:g}s}}')

    # ---- warm light
    d.glow('gw', '#ffb84d', .55, .4).glow('gs', '#ffe08a', .75, .3)
    d.add('<g class="fk">' + ''.join(f'<ellipse cx="{x + w / 2:g}" cy="{y + h / 2 + 2:g}" rx="19" ry="17" fill="url(#gw)"/>' for x, y, w, h in wins) + '</g>')
    d.css('.fk{animation:fk 3s ease-in-out infinite alternate}').keys('fk', '0%{opacity:.75}40%{opacity:1}70%{opacity:.85}to{opacity:1}')
    d.add(f'<circle class="fk" cx="{tx + star[0]}" cy="{ty + star[1]}" r="17" fill="url(#gs)"/>')

    # ---- the dance
    d.glow('gp', '#ffd98a', .5, .5)
    frames = [baba(p) for p in DANCE]
    d.defs.append(f'<clipPath id="i"><ellipse cx="{px}" cy="{py}" rx="{prx - .5}" ry="{pry - .5}"/></clipPath>')
    show = d.strip('dn', frames, 111, 78, 2, rest=0)
    d.add(f'<ellipse cx="{px}" cy="{py}" rx="44" ry="9" fill="url(#gp)"/>')
    show = f'<g id="m">{show}</g>'
    d.add(f'<g clip-path="url(#i)" opacity=".38"><use href="#m" transform="matrix(1 0 0 -.7 0 {146 + 146 * .7 + 1:g})"/></g>')
    d.add(d.strip('bx', [boombox(True), boombox(False)], 97, 124, .5))
    d.add(d.strip('mn', [snowman(0), snowman(1, 1), snowman(2, 2), snowman(-1, 1), snowman(-2, 2)], 62, 109, 2,
                  order=[0, 1, 2, 1, 0, 3, 4, 3]))
    d.add(show)

    d.css('.nt{animation:nt 3s linear infinite}')
    for i, (kind, c, x) in enumerate((('two', '#ffd257', 104), ('one', '#7dffb0', 116), ('two', '#ff8ad8', 110))):
        g = Grid(8, 8)
        g.stamp(NOTES[kind], {'#': c}, 1, 1)
        g.outline(K)
        d.add(f'<g transform="translate({x} 112)"><g class="nt n{i}">{g.svg()}</g></g>')
        d.css(f'.n{i}{{animation-delay:-{i}s}}')
    d.keys('nt', '0%{transform:translate(0,10px);opacity:0}12%{opacity:1}30%{transform:translate(-5px,-4px)}'
                 '55%{transform:translate(2px,-18px)}75%{opacity:1}to{transform:translate(-4px,-36px);opacity:0}')

    # ---- down the hill
    def traveller(cls, frames, anchor, delay, span, rest, spray):
        n = len(frames)
        w, h = frames[0].w, frames[0].h
        sheet = Grid(w * n, h)
        for i, f in enumerate(frames):
            sheet.blit(f, i * w, 0)
        moves, cells = [], []
        a, b = -w, W + 14
        steps = 44
        for i in range(steps + 1):
            u = i / steps
            x = a + (b - a + 0) * u
            gx = x + anchor[0]
            y = run_height(gx, top)
            slope = (run_height(gx + 5, top) - run_height(gx - 5, top)) / 10
            air = 78 < gx < 130
            k = 4 if air and n > 4 else min(range(4 if n > 4 else n), key=lambda q: abs(SLOPES[q] - slope))
            moves.append((u * span, f'translate({round(x, 1):g}px,{round(y - anchor[1], 1):g}px)'))
            cells.append((u * span, f'translateX(-{k * w}px)'))
        d.keys(cls, tween(moves + [(1, moves[-1][1])]))
        d.keys(cls + 'c', flip(cells))
        d.css(f'.{cls}{{transform:{moves[rest][1]};animation:{cls} {LOOP}s linear {delay}s infinite}}'
              f'.{cls}c{{transform:{cells[rest][1]};animation:{cls}c {LOOP}s step-end {delay}s infinite}}')
        d.add(f'<g class="{cls}">{spray}<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}"><g class="{cls}c">{sheet.svg()}</g></svg></g>')

    SLOPES = [-.4, 0, .25, .43]
    puff = lambda x, y: (f'<g class="pf"><path fill="#ffffff" d="{path([(x - 3, y - 2, 2, 2), (x - 7, y - 4, 1, 1), (x - 9, y - 1, 2, 1), (x - 12, y - 5, 1, 1)])}"/></g>'
                         f'<g class="pf q"><path fill="#e3eefb" d="{path([(x - 2, y - 4, 1, 1), (x - 5, y - 1, 2, 2), (x - 10, y - 3, 1, 1), (x - 14, y - 1, 1, 1)])}"/></g>')
    d.css('.pf{animation:pf .3s step-end infinite}.q{animation-delay:-.15s}').keys('pf', '0%{opacity:1}50%{opacity:0}')
    ski = [skier(s) for s in SLOPES] + [skier(-.12, True)]
    traveller('sk', ski, (18, 32), -1.2, .27, 8, puff(3, 32))
    sl = [sled(s) for s in SLOPES] + [sled(-.12, True)]
    traveller('sd', sl, (26, 36), -13.2, .29, 36, puff(3, 36))

    # ---- nearest snow and trees
    near = Grid(W, H)
    r = noise1(31, W, 14, 5)
    tops = [round(158 - r[x] * .7 - max(0, 60 - x) * .1 - max(0, x - 225) * .1) for x in range(W)]
    dark = ('#0b2230', '#0f2f3f', '#1b4a58')
    pine(near, 3, 164, 58, 17, dark, (SNOW[2], SNOW[4]), 41)
    pine(near, 21, 167, 40, 12, dark, (SNOW[2], SNOW[4]), 42)
    pine(near, 279, 166, 44, 13, dark, (SNOW[2], SNOW[4]), 43)
    snowbank(near, tops, [SNOW[1], SNOW[2], SNOW[3], SNOW[3]])
    d.add(near)

    # ---- snowfall
    d.css('.sn{animation:sn linear infinite}.dr{animation:dr ease-in-out infinite alternate}')
    for i, (n, size, o, dur, c) in enumerate(((70, 1, .7, 26, '#cfe0f8'), (46, 1, .95, 15, '#ffffff'), (15, 2, .9, 9, '#ffffff'))):
        d.add(f'<g class="dr d{i}"><path class="sn s{i}" fill="{c}" opacity="{o}" d="{flakes(50 + i, n, size)}"/></g>')
        d.css(f'.s{i}{{animation-duration:{dur}s}}.d{i}{{animation-duration:{(7, 5, 4)[i]}s}}')
    d.keys('sn', f'to{{transform:translateY({H}px)}}').keys('dr', '0%{transform:translateX(-4px)}to{transform:translateX(5px)}')

    # ---- the sill above
    sill = Grid(W, H)
    r = noise1(90, W, 22, 4)
    for x in range(W):
        h = 3 + round(r[x])
        for y in range(h):
            sill.set(x, y, SNOW[0] if y < h - 2 else SNOW[1] if y < h - 1 else SNOW[2])
    icicles(sill, 6, W - 6, 4, 17, 7, .16)
    d.add(sill, '</g>')
    dialogue(d, clip, chat or CHAT)
    size = d.save(name)
    print(name, f'{size / 1024:.0f} KB')


SMALL = ('make it snow', [('Jingling...', 4.6), ('Snow is live in prod.', 5.6),
                          ('Tests green, noses red.', 5.4), ('Happy New Year 2027!', 5.4)])
