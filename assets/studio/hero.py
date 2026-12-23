"""The story in one room: sit down with a team buried in paper, and stay after it runs."""
import badge
import crew
import office as o
from me import PAL, bust, part, walker
from pix import Grid, textw
from reel import Reel, group, loop, put
from svg import Doc, rounded
from tones import K, PAPER

T = 34               # the script below is written on this clock
PLAYS = 30           # and played back a touch faster
SEASON = True        # small lamps on the wall and hats on the helpers; build.py --no-season turns them off

REST = dict(L=((-15, 13), (-7, 18)), R=((15, 13), (7, 18)))
ME = dict(
    stand=dict(body=-3), stand_talk=dict(body=-3, mouth='talk', L=((-16, 11), (-20, 2)), R=((15, 13), (13, 18))),
    down=dict(body=2, **REST), sit=dict(**REST),
    talk=dict(mouth='talk', L=((-15, 13), (-7, 18)), R=((17, 11), (20, 2))),
    talk2=dict(mouth='smile', L=((-15, 13), (-7, 18)), R=((17, 11), (21, 4))),
    left=dict(look=-2, lean=-1, mouth='shut', **REST), left_nod=dict(look=-2, lean=-1, nod=2, mouth='smile', **REST),
    right=dict(look=2, lean=1, mouth='shut', **REST), right_nod=dict(look=2, lean=1, nod=2, mouth='smile', **REST),
    note=dict(nod=2, mouth='shut', L=((-15, 13), (-8, 18)), R=((14, 14), (2, 18))),
    note2=dict(nod=2, mouth='shut', L=((-15, 13), (-8, 18)), R=((14, 14), (5, 17))),
    reach=dict(look=2, lean=1, mouth='shut', L=REST['L'], R=((17, 12), (23, 13))),
    hold=dict(look=1, mouth='talk', L=((-17, 11), (-20, 3)), R=((17, 10), (19, -1))),
    hold2=dict(look=-1, mouth='smile', L=((-17, 11), (-20, 5)), R=((17, 10), (19, -1))),
    put_=dict(nod=1, mouth='shut', L=((-14, 14), (-10, 18)), R=((14, 14), (10, 18))),
    type=dict(nod=1, mouth='smile', L=((-15, 14), (-6, 20)), R=((15, 14), (6, 20))),
    type2=dict(nod=2, mouth='smile', L=((-15, 13), (-6, 20)), R=((15, 15), (6, 20))),
    offer=dict(look=2, lean=1, mouth='talk', L=((-15, 14), (-6, 20)), R=((17, 11), (22, 5))),
    cheer=dict(mouth='grin', body=-1, L=((-17, 10), (-19, -3), 4), R=((17, 10), (19, -3), 4)),
    cheer2=dict(mouth='grin', L=((-17, 11), (-19, -1), 4), R=((17, 11), (19, -1), 4)),
    tea=dict(mouth='smile', R=REST['R'], L=((-19, 12), (-23, 4)), tea='L'),
    sip=dict(nod=-1, mouth='shut', R=REST['R'], L=((-17, 9), (-5, -2)), tea='L', order='RHL', level=2),
    alert=dict(look=2, lean=1, mouth='shut', R=REST['R'], L=((-19, 13), (-23, 6)), tea='L', level=2),
    tap=dict(nod=1, mouth='smile', R=((15, 14), (4, 19)), L=((-19, 13), (-23, 6)), tea='L', level=2),
    over=dict(drop=1, mouth='smile', L=REST['L'], R=((16, 9), (10, -6)), order='LHR'),
    over2=dict(drop=1, mouth='shut', nod=1, L=REST['L'], R=((16, 9), (10, -5)), order='LHR'),
)
LOW = dict(L=((-14, 14), (-6, 18)), R=((14, 14), (6, 18)))
HER = dict(
    panic=dict(eyes='wide', mouth='worry', brow=1, L=((-17, 6), (-10, -14)), R=((17, 6), (10, -14))),
    panic2=dict(eyes='wide', mouth='worry', brow=1, look=2, lean=1, L=((-17, 7), (-9, -13)), R=((17, 5), (11, -14))),
    panic3=dict(eyes='wide', mouth='oh', brow=1, look=-2, lean=-1, L=((-17, 5), (-11, -14)), R=((17, 7), (9, -13))),
    dig=dict(eyes='down', mouth='worry', nod=2, L=((-15, 13), (-9, 19)), R=((15, 14), (4, 18))),
    dig2=dict(eyes='down', mouth='worry', nod=2, L=((-15, 14), (-4, 18)), R=((15, 13), (9, 19))),
    see=dict(eyes='open', mouth='oh', look=-2, lean=-1, **LOW), hear=dict(eyes='open', mouth='shut', look=-2, **LOW),
    talk=dict(mouth='talk', look=-2, L=((-15, 13), (-19, 3)), R=((14, 14), (6, 18))),
    talk2=dict(mouth='smile', look=-2, nod=1, L=((-15, 13), (-18, 6)), R=((14, 14), (6, 18))),
    wow=dict(eyes='wide', mouth='oh', look=-2, lean=-1, L=((-14, 12), (-7, 2)), R=((14, 12), (7, 2))),
    press=dict(eyes='down', mouth='shut', look=-2, lean=-2, nod=2, L=((-16, 13), (-21, 17)), R=((14, 14), (6, 18))),
    glad=dict(eyes='happy', mouth='smile', L=((-14, 12), (-4, 8)), R=((14, 12), (4, 8))),
    glad2=dict(eyes='happy', mouth='smile', nod=1, L=((-15, 12), (-8, 7)), R=((15, 12), (8, 7))),
    calm=dict(eyes='open', mouth='smile', **LOW), calm2=dict(eyes='happy', mouth='smile', look=-1, **LOW),
)
HIM = dict(
    call=dict(phone=1, mouth='talk', brow=1, look=1, L=((-17, 9), (-11, -8)), R=((16, 13), (21, 0))),
    call2=dict(phone=1, mouth='oh', brow=1, look=-1, nod=1, L=((-17, 9), (-11, -7)), R=((17, 14), (24, 3))),
    see=dict(phone=1, mouth='shut', look=2, L=((-17, 9), (-11, -8)), R=((15, 14), (6, 18))),
    hear=dict(look=2, **LOW), nod=dict(look=2, nod=2, mouth='smile', **LOW),
    talk=dict(mouth='talk', look=2, L=((-14, 14), (-6, 18)), R=((16, 13), (20, 2))),
    talk2=dict(mouth='oh', look=2, nod=1, L=((-14, 14), (-6, 18)), R=((16, 14), (23, 6))),
    wow=dict(eyes='wide', mouth='oh', look=2, **LOW),
    glad=dict(eyes='happy', mouth='smile', L=((-17, 8), (-15, -6)), R=((17, 8), (15, -6))),
    glad2=dict(eyes='happy', mouth='talk', nod=1, L=((-17, 9), (-16, -3)), R=((17, 9), (16, -3))),
    calm=dict(mouth='smile', eyes='open', look=1, **LOW), calm2=dict(mouth='smile', eyes='happy', nod=1, **LOW),
)

LINES = [      # what is said, and when
    (1.5, 4.9, 'Good morning. Is this seat free?'),
    (5.3, 9.9, 'No code yet. Show me how your day works.'),
    (10.7, 14.1, 'So everything depends on this one file.'),
    (14.5, 17.5, "Let's fix what costs you the most time."),
    (17.8, 20.3, 'Small version first. You try it.'),
    (21.0, 24.9, "It's live."),
    (26.0, 29.4, "And I'm still looking after it."),
    (29.8, 33.2, 'Which part of your day goes wrong most?'),
]

WIDE = dict(W=282, H=144, floor=114, badge=(3, 9), win=(106, 14), scr=(180, 7), table=(130, 106), walk=62, pile=108, rows=1)
TALL = dict(W=208, H=226, floor=196, badge=(3, 9), win=(121, 14), scr=(106, 80), table=(56, 188), walk=-34, pile=30, talk=101, rows=2)


def film(reel, cast, poses, cues, x, y):
    names = list(poses)
    return reel.film([cast(poses[n]) for n in names], [(t, names.index(n)) for t, n in cues], x, y)


def subtitles(d, reel, L):
    """One line of speech at a time, typed out, with the hat for a name."""
    W, y0 = L['W'], L['H']
    h = 18 if L['rows'] == 1 else 28
    d.add(f'<path fill="{K}" d="M0 {y0}h{W}v{h}h-{W}z"/>')
    hat = Grid(16, 10).stamp(['....hsssd....', '....hsssd....', '....bbbbb....', '.hhhsssssssd.', '..dDDDDDDDd..'], PAL)
    d.add(put(6, y0 + (6 if L['rows'] == 1 else 5), hat))
    for i, (a, b, s) in enumerate(LINES):
        rows, room = [s], W - 30
        if textw(s) > room:
            words, rows = s.split(' '), ['']
            for w in words:
                if textw((rows[-1] + ' ' + w).strip()) > room:
                    rows.append('')
                rows[-1] = (rows[-1] + ' ' + w).strip()
        t = a
        for j, row in enumerate(rows):
            top = y0 + (5 if L['rows'] == 1 else 4 + j * 11)
            markup, end = reel.type(f'q{i}{j}', row, 23, top, t, '#fff4dc', K, '#e2bb7c')
            d.add(group(reel.show([(t, b)]), markup))
            t = end


def build(name, L=WIDE):
    W, H, floor = L['W'], L['H'], L['floor']
    full = H + (18 if L['rows'] == 1 else 28)
    d = Doc(W, full, 'Pixel-art office. Abdelaziz Elbessa, forward deployed engineer, in a straw hat and dark glasses, sits down '
                     'with a team buried in paper, finds the spreadsheet everything depends on, builds a small working version '
                     'with a few helpers, opens the blinds, and stays to look after it.')
    d.css('g,path,svg{transform-box:view-box}')
    r = Reel(d, T, PLAYS, still=32)
    d.defs.append(f'<clipPath id="c"><path d="{rounded(W, full, 4)}"/></clipPath>')
    d.defs.append(f'<clipPath id="s"><path d="M0 0h{W}v{H}h-{W}z"/></clipPath>')
    d.add('<g clip-path="url(#c)">', '<g clip-path="url(#s)">')

    # ---- the room
    d.add(o.wall(W, floor, H))
    wx, wy = L['win']
    ww, wh = o.WIN
    # sunlight falls on the room, never on a face
    beam = r.fade([(0, 0), (20.6, .1), (20.75, .2), (20.9, .3), (33.6, 0)])
    x0, y0, x1, y1 = wx + 5, wy + 4, wx + 5 + ww, wy + 4 + wh
    d.add(f'<path class="{beam}" fill="#ffe59a" d="M{x0} {y1}L{x1} {y0}L{x1 + 96} {floor + 30}L{x0 + 62} {floor + 30}z"/>')
    raise_ = r.move([(0, 0, 0), (20.4, 0, 0), (20.5, 0, -8), (20.6, 0, -16), (20.7, 0, -26), (20.8, 0, -36), (20.9, 0, -44), (33.6, 0, 0)],
                    step=True)
    d.add(f'<svg x="{wx + 5}" y="{wy + 4}" width="{ww}" height="{wh}" viewBox="0 0 {ww} {wh}">', o.view(), group(raise_, o.blinds()), '</svg>')
    d.add(put(wx, wy, o.frame()))
    d.add(r.film([o.sill_plant(i) for i in range(3)], [(0, 0), (21.5, 1), (22.3, 2), (33.6, 0)], wx + 4, wy + 34))
    sx, sy = L['scr']
    d.add(put(sx, sy, o.bezel()))
    scr = [o.messy(0), o.messy(1), o.messy(2), o.app(1), o.app(1, 1), *[o.app(2, i) for i in range(6)], *[o.app(2, i, 1) for i in (0, 3)], o.app(2, 2, 2)]
    cues = loop(0, 17.8, 1.1, [0, 1, 2]) + [(17.8, 3), (19.2, 4)] + loop(20.9, 25.4, 3, range(5, 11)) + loop(25.4, 27.2, 3, [11, 12]) \
        + [(27.2, 13)] + loop(28.6, 33.6, 3, range(5, 11)) + [(33.6, 0)]
    d.add(r.film(scr, cues, sx + 4, sy + 4))
    if SEASON:
        d.css('.la{animation:la 2.4s step-end infinite}.lb{opacity:0;animation:lb 2.4s step-end infinite}')
        d.keys('la', '50%{opacity:0}').keys('lb', '50%{opacity:1}')
        d.add(group('la', o.lights(W, True)), group('lb', o.lights(W, False)))

    # ---- people behind the table
    tx, ty = L['table']
    him, me, her = tx + 28, tx + 76, tx + 124
    by = ty - 50
    halo = [Grid(48, 52), Grid(48, 52)]
    for k, g in enumerate(halo):
        for ax, ay in ((0, -1), (.7, -.7), (1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7)):
            a0, a1 = (16, 21) if k else (17, 24)
            g.line(24 + ax * a0, 26 + ay * a0, 24 + ax * a1, 26 + ay * a1, '#ffd257', 2)
    fx, fy = me + 13, by + 3
    way = r.move([(0, me + 21, ty - 22), (10.6, me + 21, ty - 22), (10.8, fx, fy), (12.1, fx, fy - 1), (13.4, fx, fy), (13.9, fx, fy),
                  (14.5, me - 10, ty - 22), (T, me - 10, ty - 22)])
    d.glow('sun', '#ffd257', .8)
    d.add(group(r.show([(10.8, 13.9)]), f'<circle cx="{fx + 10}" cy="{fy + 12}" r="30" fill="url(#sun)"/>',
                d.strip('ha', halo, fx - 14, fy - 14, .6)))
    d.add(put(me - 14, ty - 22, o.chair_back()))
    stride = r.move([(0, L['walk'], 0), (.4, L['walk'], 0), (3.5, me - 22, 0), (T, me - 22, 0)])
    walk = r.film([walker(i) for i in range(8)], loop(0, 3.6, 11, range(8)), 0, floor + 3 - 63)
    d.add(group(r.show([(0, 3.5)]), group(stride, walk)))
    act = [(0, 'stand'), (3.5, 'stand')] + loop(3.7, 4.7, 5, ['stand_talk', 'stand']) + [(5.0, 'down'), (5.15, 'sit')] \
        + loop(5.4, 6.6, 5, ['talk', 'talk2']) + [(6.7, 'left'), (7.0, 'left_nod'), (7.2, 'left'), (7.5, 'left_nod'), (7.7, 'left')] \
        + loop(7.9, 8.5, 6, ['note', 'note2']) + [(8.5, 'right'), (8.8, 'right_nod'), (9.0, 'right'), (9.3, 'right_nod'), (9.5, 'right')] \
        + loop(9.7, 10.2, 6, ['note', 'note2']) + [(10.2, 'left'), (10.4, 'reach'), (10.8, 'hold')] + loop(11, 12.4, 5, ['hold', 'hold2']) \
        + [(12.4, 'hold2'), (14.0, 'put_'), (14.5, 'type')] + loop(14.6, 17.8, 6, ['type', 'type2']) + loop(17.8, 18.8, 5, ['offer', 'right']) \
        + [(18.8, 'right')] + loop(19.4, 20.4, 4, ['type', 'right']) + [(20.4, 'sit')] + loop(20.9, 22.4, 4, ['cheer', 'cheer2']) \
        + [(22.4, 'tea'), (23.0, 'sip'), (23.9, 'tea'), (25.6, 'alert'), (26.2, 'tap'), (26.4, 'alert'), (26.6, 'tap'), (26.8, 'alert'),
           (27.4, 'tea'), (28.2, 'sip'), (29.0, 'tea'), (29.8, 'over'), (31.2, 'over2'), (31.5, 'over'), (32.6, 'over2'), (32.8, 'over')]
    d.add(group(r.show([(3.5, T)]), film(r, bust, ME, act, me - 28, by)))
    act = loop(0, 3.4, 3, ['call', 'call2']) + [(3.4, 'see'), (5.0, 'hear')] + loop(6.6, 7.9, 5, ['talk', 'talk2']) \
        + [(7.9, 'hear'), (9.0, 'nod'), (9.3, 'hear'), (10.9, 'wow'), (12.4, 'hear'), (13.0, 'nod'), (13.3, 'hear'), (15.4, 'wow'), (16.6, 'hear'),
           (19.3, 'calm')] + loop(20.9, 23.4, 4, ['glad', 'glad2']) + [(23.4, 'calm'), (24.4, 'calm2'), (24.8, 'calm'), (25.6, 'wow'), (27.3, 'calm2'),
                                                                     (28.2, 'calm'), (31.4, 'calm2'), (31.8, 'calm'), (33.6, 'call')]
    d.add(film(r, crew.man, HIM, act, him - 28, by))
    act = loop(0, 2.0, 3, ['panic', 'panic2', 'panic', 'panic3']) + loop(2.0, 3.4, 5, ['dig', 'dig2']) + [(3.4, 'see'), (5.0, 'hear')] \
        + loop(8.3, 9.9, 5, ['talk', 'talk2']) + [(9.9, 'hear'), (10.9, 'wow'), (12.6, 'hear'), (15.2, 'wow'), (16.4, 'hear'), (18.8, 'press'), (19.2, 'wow')] \
        + loop(19.8, 23.0, 4, ['glad', 'glad2']) + [(23.0, 'calm'), (24.0, 'calm2'), (24.4, 'calm'), (25.7, 'wow'), (27.3, 'calm2'), (27.9, 'calm'),
                                                    (31.0, 'calm2'), (31.4, 'calm'), (33.6, 'panic')]
    d.add(film(r, crew.woman, HER, act, her - 28, by))

    # ---- what the team says while the engineer listens
    for a, b, x, side in ((6.6, 7.9, max(him + 10, L.get('talk', 0)), 'left'), (8.3, 9.9, her - 36, 'right')):
        d.add(group(r.show([(a, b)]), d.strip('b' + side[0], [o.bubble(i, side) for i in range(3)], x, by - 15, .9)))

    # ---- the table and the paper on it
    d.add(put(tx - 1, ty - 1, o.table(150)))
    d.add(put(him + 3, ty - 9, o.phone()))
    d.add(group(r.show([(5.0, 33.6)]), put(him + 1, ty - 12, o.handset_down())))
    d.add(r.film([o.pad(i) for i in range(4)] + [Grid(17, 9)], [(0, 4), (5.6, 0), (8.2, 1), (9.8, 2), (10.0, 3), (14.0, 4)], me - 8, ty - 1))
    cup = r.show([(6.2, 22.4), (29.8, 33.6)])
    slide = r.move([(0, -14, 0), (6.2, -14, 0), (6.3, -9, 0), (6.4, -4, 0), (6.5, 0, 0)], step=True)
    d.add(group(cup, group(slide, put(me - 30, ty - 7, o.tea()), d.strip('st', o.STEAM, me - 29, ty - 19, 1.6))))

    # the paper goes away a little at a time
    def pile(x, base, w, h, seed, steps):
        n = len(steps)
        sink = r.move([(0, 0, 0)] + [(t, 0, round((h + 4) * (i + 1) / n)) for i, t in enumerate(steps)] + [(33.6, 0, 0)], step=True)
        return (f'<svg x="{x}" y="{base - h - 3}" width="{w + 8}" height="{h + 4}" viewBox="0 0 {w + 8} {h + 4}">'
                + group(sink, o.tower(w, h, seed)) + '</svg>')
    left, mid, right = tx + 1, me + 21, tx + 130
    d.add(pile(left, ty + 5, 13, 32, 1, [15.9, 16.4, 17.0, 17.6, 18.2, 18.8, 19.3]))
    d.add(pile(mid, ty + 3, 11, 22, 2, [15.7, 16.6, 17.5, 18.4, 19.1]))
    d.add(pile(right, ty + 5, 13, 42, 7, [15.8, 16.2, 16.7, 17.2, 17.7, 18.2, 18.7, 19.2]))
    d.add(pile(L['pile'], floor + 25, 15, 44, 21, [16.0, 16.5, 17.0, 17.5, 18.0, 18.5, 19.0, 19.4]))

    # the laptop, stickers out
    land = r.move([(0, 0, 0), (14.1, 0, -5), (14.2, 0, -2), (14.3, 0, 0)], step=True)
    lid = r.film([o.laptop(), o.laptop(1)], [(0, 0)] + loop(15.6, 19.6, 5, [1, 0]) + [(19.6, 0)], me - 19, ty - 20)
    d.add(group(r.show([(14.1, 33.6)]), group(land, lid)))

    # sheets that fly in by themselves
    sheet_ = Grid(10, 11)
    sheet_.blit(part(10, 11, lambda t: t.rect(1, 1, 8, 9, PAPER).rect(2, 3, 5, 1, '#a8b0c8').rect(2, 5, 6, 1, '#a8b0c8').rect(2, 7, 3, 1, '#a8b0c8')))
    goal = (me - 5, ty - 14)
    for i, (t, x, y) in enumerate([(15.6, right, ty - 38), (15.9, left, ty - 26), (16.3, L['pile'], floor - 14), (16.8, right, ty - 26),
                                   (17.2, left, ty - 16), (17.6, L['pile'], floor - 4), (18.0, right, ty - 16), (18.5, L['pile'], floor + 6),
                                   (18.8, left, ty - 8)]):
        n, arc = 6, []
        for k in range(n + 1):
            q = k / n
            arc.append((t + q * .75, round(x + (goal[0] - x) * q), round(y + (goal[1] - y) * q - 60 * q * (1 - q))))
        d.add(group(r.show([(t, t + .75)]), group(r.move([(0, x, y)] + arc + [(T, *arc[-1][1:])]), sheet_)))

    # the one file
    d.add(group(r.show([(10.6, 14.5)]), group(way, o.the_file())))

    # the helpers
    def helper(cues, path):
        kinds = [crew.bot(i, hat=SEASON) for i in range(4)] + [crew.bot(i, True) for i in range(4)] \
            + [crew.bot(0, arms_='up', face='happy', hat=SEASON), crew.bot(1, arms_='wave', face='happy', hat=SEASON),
               crew.bot(3, arms_='up', face='happy', hat=SEASON), crew.bot(0, face='shut', hat=SEASON), Grid(18, 26)]
        return group(r.move(path), r.film(kinds, cues, 0, 0))
    run, haul, party, idle = range(4), range(4, 8), [8, 9, 8, 10], [0, 0, 0, 0, 0, 0, 11]
    base = ty - 17
    def trips(near, far, t0, home, seat):
        cues, path = [(0, 12), (t0, 8)], [(0, near, base), (t0 + .4, near, base)]
        t = t0 + .4
        for _ in range(2):
            cues += loop(t, t + .8, 12, run) + [(t + .8, 8)] + loop(t + 1.0, t + 2.0, 10, haul) + [(t + 2.0, 8)]
            path += [(t + .8, far, base), (t + 1.0, far, base), (t + 2.0, near, base), (t + 2.1, near, base)]
            t += 2.1
        cues += [(t, 0)] + loop(t + .1, t + .6, 10, run) + loop(20.9, 24.2, 5, party) + loop(24.2, 33.6, 2, idle) + [(33.6, 12)]
        path += [(t + .1, near, base), (t + .6, seat, base), (T, seat, base)]
        return helper(sorted(cues), path)
    d.add(trips(me - 32, left + 6, 14.7, me - 32, left + 8))
    d.add(trips(me + 15, right - 2, 15.0, me + 15, right - 2))

    # ---- light
    dim = r.fade([(0, .26), (20.4, .26), (20.55, .18), (20.7, .1), (20.85, 0), (33.6, .26)])
    d.add(f'<path class="{dim}" fill="#2a2058" d="M0 0h{W}v{H}h-{W}z"/>')
    # one blind over everything, and the next team
    slat = []
    for k in range(6):
        g = Grid(W, H)
        for y in range(0, H, 12):
            th = (0, 3, 6, 9, 11, 12)[k]
            if th:
                g.rect(0, y, W, th, '#8f8ab0').rect(0, y, W, 1, '#c6c2da').rect(0, y + th - 1, W, 1, '#57527a')
        slat.append(g)
    names = [r.show(sp) for sp in ([(.36, .48), (33.0, 33.12)], [(.24, .36), (33.12, 33.24)], [(.16, .24), (33.24, 33.36)],
                                   [(.08, .16), (33.36, 33.44)], [(0, .08), (33.44, T)])]
    for cls, g in zip(names, slat[1:]):
        d.add(group(cls, g))
    d.add('</g>')
    subtitles(d, r, L)
    bx, by_ = L['badge']
    d.add(put(bx + 16, 0, badge.lanyard(by_)), put(bx, by_, badge.card()))
    d.add('</g>')
    return d.save(name)
