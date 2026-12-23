"""One ticket, start to finish: a person plans and checks, helpers build, each in its own box."""
import crew
from me import parcel, part, side
from pix import Grid, mix, textw
from reel import Reel, group, loop, put
from svg import Doc, rounded
from tones import K, OK_, OK2, PAPER, PAPER2, RED, RED2

W, H, BAR = 282, 69, 17
T = 20
SEASON = True
HUES = [(RED, RED2), ('#f0c56a', '#bd8f3e'), ('#7fa3d0', '#5d7ba0')]
STOPS = [('Plan', 32, 2.6), ('Isolate', 85, 6.6), ('Build', 151, 8.5), ('Verify', 206, 12.2), ('Hand off', 255, 17.3)]


def tick(t, x, y, c=OK_):
    t.line(x, y + 3, x + 2, y + 5, c, 2).line(x + 2, y + 5, x + 6, y + 1, c, 2)


def board(n):
    """The plan: open questions first, answers next, approval last."""
    g = Grid(40, 56)
    def legs(t):
        t.line(9, 38, 5, 54, '#8d5b34', 2).line(30, 38, 34, 54, '#8d5b34', 2).rect(3, 38, 34, 3, '#b67c45')
    g.blit(part(40, 56, legs))
    def paper(t):
        t.rect(3, 3, 34, 35, PAPER).rect(3, 36, 34, 2, PAPER2).rect(3, 3, 34, 5, '#7fa3bd').rect(15, 1, 10, 4, '#a9a4c4')
    g.blit(part(40, 56, paper))
    for j in range(3):
        y = 11 + j * 8
        if n > j:
            g.rect(6, y + 1, (15, 12, 17)[j], 2, '#6b6787').rect(6, y + 4, (9, 14, 8)[j], 1, '#b9b4c8')
            if n - 4 >= j:
                tick(g, 28, y)
            else:
                for px, py in ((0, 0), (1, 0), (2, 1), (1, 2), (1, 4)):
                    g.rect(29 + px, y + py, 1, 1, RED)
                g.rect(28, y, 1, 1, RED)
    if n >= 7:
        def ok(t):
            t.rect(11, 17, 20, 13, OK_).rect(11, 28, 20, 2, OK2)
        g.blit(part(40, 56, ok))
        g.text(15, 20, 'OK', '#ffffff')
    return g


def disk(w, h, c=('#7fa3d0', '#5d7ba0', '#b5cdea')):
    g = Grid(w + 2, h + 2)
    def d(t):
        t.rect(1, 3, w, h - 4, c[0]).rect(2, h - 1, w - 2, 1, c[1]).rect(w - 2, 3, 3, h - 4, c[1])
        t.rect(2, 1, w - 2, 1, c[2]).rect(1, 2, w, 2, c[2])
        for y in range(7, h - 1, 5):
            t.rect(1, y, w, 1, c[1])
    return g.blit(part(w + 2, h + 2, d))


def folder(w, h, c=('#e2bb7c', '#bd8f55', '#f6dda6')):
    g = Grid(w + 2, h + 2)
    def d(t):
        t.rect(1, 1, w // 2, 3, c[1]).rect(1, 3, w, h - 2, c[0]).rect(1, 3, w, 1, c[2]).rect(1, h - 1, w, 1, c[1])
    g.blit(part(w + 2, h + 2, d))
    if w > 12:
        for x, y in ((6, 8), (5, 9), (6, 10), (12, 8), (13, 9), (12, 10), (9, 7), (9, 8), (9, 9), (9, 10), (9, 11)):
            g.set(x, y, '#7a4a30')
    return g


def dome():
    """The real thing stays under glass."""
    g = Grid(44, 50)
    def glass(t):
        t.ellipse(21, 21, 17, 17, '#dcebf2').rect(4, 21, 35, 23, '#dcebf2').rect(18, 1, 7, 3, '#a9bccd')
    g.blit(part(44, 50, glass))
    for y in range(4, 43):        # shade on the right, light on the left
        for x in range(33, 41):
            if g.get(x, y) == '#dcebf2' and g.get(x + 3, y) != '#dcebf2':
                g.set(x, y, '#bdd3e0')
    g.blit(disk(15, 23), 5, 19).blit(folder(17, 13), 20, 29)
    g.line(9, 12, 13, 8, '#ffffff', 2)
    g.rect(7, 16, 1, 10, '#ffffff')
    g.blit(part(44, 50, lambda t: t.rect(1, 44, 41, 4, '#8d5b34').rect(1, 44, 41, 1, '#b67c45')))
    return g


def cell(i):
    """A box of its own for every ticket."""
    a, b = HUES[i]
    g = Grid(28, 48)
    for y in range(6, 45):
        g.set(0, y, K), g.set(27, y, K)
    g.rect(0, 5, 28, 1, K).rect(1, 6, 26, 5, '#3a3558').rect(0, 11, 28, 1, K)
    g.rect(1, 12, 26, 33, mix(a, '#ffffff', .72))
    for y in range(18, 45, 7):
        g.rect(1, y, 26, 1, mix(a, '#ffffff', .6))
    g.rect(0, 45, 28, 3, K).rect(1, 45, 26, 2, b)
    return g


def card(i, w=10, h=8):
    a, b = HUES[i]
    g = Grid(w + 2, h + 2)
    def d(t):
        t.rect(1, 1, w, h, a).rect(1, h, w, 1, b).rect(3, 3, w - 5, 1, '#ffffff').rect(3, 5, w - 7, 1, '#ffffff')
    return g.blit(part(w + 2, h + 2, d))


def diff(i, state=0):
    """What came back. state 1 passes, 2 does not."""
    a, _ = HUES[i]
    g = Grid(20, 22)
    def d(t):
        t.rect(1, 1, 18, 20, '#ffffff').rect(1, 1, 18, 3, a).rect(1, 20, 18, 1, PAPER2)
        for y, n, c in ((6, 10, '#c9d3e4'), (9, 12, '#f3b9a6'), (12, 13, '#a9d8b2'), (15, 9, '#a9d8b2'), (18, 11, '#c9d3e4')):
            t.rect(3, y, n, 2, c)
    g.blit(part(20, 22, d))
    if state:
        good = state == 1
        g.blit(part(20, 22, lambda t: t.rect(7, 8, 11, 11, OK_ if good else RED)))
        if good:
            tick(g, 9, 10, '#ffffff')
        else:
            g.line(10, 11, 14, 15, '#ffffff', 2).line(14, 11, 10, 15, '#ffffff', 2)
    return g


def stand():
    g = Grid(24, 30)
    def s(t):
        t.rect(2, 2, 20, 4, '#b67c45').rect(2, 2, 20, 1, '#d79f62').rect(9, 6, 5, 20, '#8d5b34').rect(5, 25, 13, 4, '#8d5b34')
    return g.blit(part(24, 30, s))


def counter():
    g = Grid(46, 26)
    def s(t):
        t.rect(1, 1, 44, 5, '#d79f62').rect(1, 5, 44, 2, '#b67c45').rect(3, 7, 40, 18, '#8fb8a2').rect(3, 7, 40, 1, '#5d8878').rect(3, 22, 40, 3, '#79a48f')
    return g.blit(part(46, 26, s))


def smith(f):
    """A helper with a hammer."""
    g = Grid(26, 26).blit(crew.bot(0, hat=SEASON, arms_='wave' if f == 0 else 'down', face='open'), 0, 0)
    def tool(t):
        if f == 0:
            t.rect(16, 7, 2, 7, '#8d5b34').rect(13, 4, 8, 4, '#a9a4c4')
        else:
            t.rect(16, 17, 6, 2, '#8d5b34').rect(20, 15, 4, 7, '#a9a4c4')
    g.blit(part(26, 26, tool))
    if f == 2:
        for x, y in ((25, 13), (24, 11), (21, 12)):
            g.set(x, y, '#ffd257')
    return g


def build(name, view=W):
    d = Doc(view, H + BAR, 'One ticket, start to finish: I write a plan with its open questions and approve it, every ticket gets '
                           'its own copy of the code and the database, helpers build in parallel, I check every change and send one '
                           'back, and the finished work is handed over.')
    d.css('g,path,svg{transform-box:view-box}')
    r = Reel(d, T, still=14.2, start=3.4, key='f')      # visitors arrive as the planning begins
    d.defs.append(f'<clipPath id="fc"><path d="{rounded(view, H + BAR, 4)}"/></clipPath>')
    d.add('<g clip-path="url(#fc)">')
    if view < W:      # on a phone the camera follows the walk
        far = view - W
        d.add(f'<g class="{r.move([(0, far, 0), (.3, far, 0), (3.2, 0, 0), (8.2, 0, 0), (11.4, far, 0), (T, far, 0)])}">')

    # ---- the bar they all stand on
    d.add(f'<path fill="{K}" d="M0 {H}h{W}v{BAR}h-{W}z"/><path fill="#3a3558" d="M0 {H}h{W}v2h-{W}z"/>')
    line = [(0, 0, 0), (.4, -W, 0)]
    for (_, x, t), nxt in zip(STOPS, [s[2] for s in STOPS[1:]] + [T]):
        line += [(t, -W + x - 14, 0), (t + .6, -W + x + 16, 0)]
    line += [(18.6, 0, 0), (T, 0, 0)]
    d.add(f'<svg x="0" y="{H}" width="{W}" height="2" viewBox="0 0 {W} 2"><g class="{r.move(sorted(line))}"><path fill="{RED}" d="M0 0h{W}v2h-{W}z"/></g></svg>')
    for i, (label, x, t) in enumerate(STOPS):
        end = STOPS[i + 1][2] if i < 4 else T
        left = x - textw(label) // 2
        d.add(Grid(W, H + BAR).text(left, H + 5, label, '#8f89ad'))
        d.add(group(r.show([(t, end)]), Grid(W, H + BAR).text(left, H + 5, label, '#ffd98a')))

    # ---- plan
    beats = [(0, 7), (.9, 0), (3.6, 1), (4.0, 2), (4.4, 3), (4.9, 4), (5.3, 5), (5.7, 6), (6.2, 7)]
    d.add(r.film([board(i) for i in range(8)], beats, 0, H - 55))

    # ---- isolate: the original stays under glass, copies go out
    d.add(put(64, H - 49, dome()))
    cells = [109, 137, 165]
    for i, x in enumerate(cells):
        d.add(put(x, H - 47, cell(i)))
        go = 6.8 + i * .4
        there = go + .55
        home, dest = (72, H - 28), (x + 17, H - 34)
        arc = [(go + .55 * k / 6, round(home[0] + (dest[0] - home[0]) * k / 6), round(home[1] + (dest[1] - home[1]) * k / 6 - 130 * k / 6 * (1 - k / 6))) for k in range(7)]
        copy = Grid(14, 11).blit(disk(6, 8), 0, 0)
        d.add(group(r.show([(0, .5 + i * .2), (go, T)]), group(r.move([(0, *dest), (.9 + i * .2, *dest), (1.4, *home)] + arc + [(T, *dest)]), copy)))
        d.add(group(r.show([(0, .5 + i * .2), (there, T)]), put(x + 3, H - 33, card(i))))
        # progress
        done = [11.7, 14.0, 12.9][i]
        fill = [(0, 0, 0), (.5 + i * .2, -24, 0), (there + .7, -24, 0), (done, 0, 0)] + ([(15.2, 0, 0), (15.3, -8, 0), (16.3, 0, 0)] if i == 1 else []) + [(T, 0, 0)]
        d.add(f'<svg x="{x + 2}" y="{H - 40}" width="24" height="3" viewBox="0 0 24 3"><g class="{r.move(fill)}"><path fill="{HUES[i][0]}" d="M0 0h24v3h-24z"/></g></svg>')
        # the helper drops in and gets to work
        start = there + .5
        kinds = [smith(0), smith(1), smith(2)] + [Grid(26, 26).blit(crew.bot(k, arms_=a, face=f, hat=SEASON)) for k, a, f in
                                                  ((0, 'down', 'open'), (0, 'up', 'happy'), (1, 'wave', 'happy'), (0, 'down', 'shut'))] + [Grid(26, 26)]
        rest = lambda a, b: loop(a, b, 2, [3, 3, 3, 6])
        cues = [(0, 3), (.5 + i * .2, 7), (there + .2, 3)] + loop(start, done, 6 + i * .4, [0, 1, 2]) + rest(done, 18.1)
        if i == 1:
            cues = [c for c in cues if not 15.2 <= c[0] < 16.4] + loop(15.4, 16.3, 7, [0, 1, 2]) + [(16.3, 3)]
        cues = [c for c in cues if c[0] < 18.1] + loop(18.1, T, 5, [4, 5])
        drop = r.move([(0, 0, 0), (there + .2, 0, -9), (there + .3, 0, -5), (there + .4, 0, 0)], step=True)
        d.add(group(drop, r.film(kinds, cues, x + 3, H - 27)))

    # ---- verify: results arrive one by one, one goes back
    d.add(put(194, H - 29, stand()))
    def result(i, come, back, states):
        a, b = (cells[i] + 4, H - 40), (196, H - 48)
        path_ = [(0, *a), (come - .4, *a), (come, *b)] + ([(back, *b), (back + .35, *a)] if back else []) + [(T, *(a if back else b))]
        return group(r.show([(come - .4, back + .35 if back else 17.4)]), group(r.move(path_), r.film([diff(i, s) for s in range(3)], [(0, 0)] + states, 0, 0)))
    d.add(result(0, 12.3, 0, [(13.0, 1)]), result(2, 13.5, 0, [(14.2, 1)]), result(1, 14.7, 15.4, [(15.2, 2)]), result(1, 16.7, 0, [(17.1, 1)]))

    # ---- hand off
    calm, look = dict(mouth='smile', L=((-14, 14), (-6, 18)), R=((14, 14), (6, 18))), dict(mouth='smile', look=-2, lean=-1, L=((-14, 14), (-6, 18)), R=((14, 14), (6, 18)))
    glad = [dict(eyes='happy', mouth='smile', nod=n, L=((-14, 12), (-4 - n * 4, 8)), R=((14, 12), (4 + n * 4, 8))) for n in (0, 1)]
    hers = [crew.woman(calm), crew.woman(dict(calm, eyes='happy')), crew.woman(look), *[crew.woman(g) for g in glad]]
    d.add(r.film(hers, [(0, 0), (3, 1), (3.3, 0), (7, 1), (7.3, 0), (11, 2), (14, 1), (14.3, 2)] + loop(18.0, 19.8, 5, [3, 4]) + [(19.8, 0)], 265 - 28, H - 26 - 45))
    d.add(put(236, H - 25, counter()))
    d.add(group(r.show([(0, 1.6), (18.0, T)]), put(255, H - 25 - 14, parcel())))

    # ---- the engineer
    cup, idle = dict(near=((3, 7), (10, 5), 'tea')), {}
    specs = [dict(step=i, **cup) for i in range(8)]                                                  # 0-7 strolling
    specs += [dict(near=((5, 3), (12, -3), 'pen')), dict(near=((5, 4), (13, 1), 'pen'))]                # 8 9 writing
    specs += [dict(near=((5, 4), (12, 0), 'lens')), dict(near=((5, 4), (13, 2), 'lens'), nod=1)]        # 10 11 checking
    specs += [dict(near=((4, 7), (9, 8), 'box'), far=((6, 7), (14, 8))), dict(near=((7, 5), (14, -2), 'thumb')), cup, idle]
    poses, flip = [side(p) for p in specs], [side(dict(p, left=1)) for p in specs]
    n = len(poses)
    home, desk = 52, 237                         # where the body is while planning and while checking
    lcx, rcx = 56 - 1 - 22, 22                   # body centre inside a flipped and a plain frame
    stroll = r.move([(0, desk, 0), (.2, desk, 0), (3.3, home, 0), (7.4, home, 0), (11.6, desk, 0), (T, desk, 0)])
    acts = loop(0, .2, 2, [n + 14]) + loop(.2, 3.3, 13, range(n, n + 8)) + [(3.3, n + 15)] + loop(3.5, 5.9, 5, [n + 8, n + 9]) + [(5.9, n + 9), (6.2, n + 8), (6.6, n + 14), (7.2, 14)] \
        + loop(7.4, 11.6, 11, range(8)) + [(11.6, n + 14), (12.0, n + 15)] + loop(12.3, 17.2, 3, [n + 10, n + 11, n + 10, n + 10]) \
        + [(17.4, 12), (18.0, 15), (18.2, 13), (19.3, 14), (19.8, n + 14)]
    both = [Grid(80, 66).blit(p, 40 - rcx, 0) for p in poses] + [Grid(80, 66).blit(p, 40 - lcx, 0) for p in flip]
    d.add(group(stroll, r.film(both, acts, -40, H - 63)))
    if view < W:
        d.add('</g>')
    d.add('</g>')
    return d.save(name)
