"""The visitor pass: name, role and reason for the visit."""
import random

from font import _face
from me import bust, part
from pix import Grid
from tones import HAZE, K, PAL, PAPER, RED, RED2

BOLD = _face('''
A E b d e l a z i s
...##... ####### ##---- ----## ------ ## ------ ------ ## ------
..####.. ####### ##---- ----## ------ ## ------ ------ ## ------
..####.. ##----- ##---- ----## ------ ## ------ ------ -- ------
.##..##. ##----- #####- -##### -####- ## -####- ###### ## -#####
.##..##. ######- ##--## ##--## ##--## ## ----## ----## ## ##----
.######. ##----- ##--## ##--## ###### ## -##### ---##- ## -####-
##....## ##----- ##--## ##--## ##---- ## ##--## -##--- ## ----##
##....## ####### ##--## ##--## ##--## ## ##--## ##---- ## ----##
##....## ####### #####- -##### -####- ## -##### ###### ## #####-
'''.replace('.', '-'))

CAPS = _face('''
V I S T O R
##---## ## -##### ###### -#####- ######-
##---## ## ##---- ###### ##---## ##---##
##---## ## ##---- --##-- ##---## ##---##
##---## ## -####- --##-- ##---## ######-
-##-##- ## ----## --##-- ##---## ##-##--
-##-##- ## ----## --##-- ##---## ##--##-
--###-- ## #####- --##-- -#####- ##---##
''')

CARD = (96, 131)


def photo(w, h):
    """The usual backdrop: haze, palms, red flowers."""
    g = Grid(w, h)
    for i, c in enumerate(HAZE):
        g.rect(0, i * 5, w, h, c)
    r = random.Random(12)
    x = 0
    while x < w:
        bw, bh = r.randint(5, 10), r.randint(3, 8)
        g.rect(x, h - 9 - bh, bw, bh + 4, '#c9b7c9')
        x += bw
    g.rect(0, h - 8, w, 8, '#e6b98c')
    for x0, top, k in ((70, 7, 1), (9, 12, .75)):
        g.line(x0, h - 4, x0 + 1, top + 1, '#7a5a44', 2)
        for a, b in ((-10, 4), (-8, -2), (-3, -5), (4, -5), (9, -1), (9, 5), (-6, 8), (5, 8)):
            g.line(x0 + 1, top + 1, x0 + 1 + a * k, top + 1 + b * k * .8, '#4f7f4a', 2)
            g.line(x0 + 1, top, x0 + 1 + a * k, top + b * k * .8, '#86ad5c')
    for i in range(110):
        x = r.randrange(w)
        y = h - 1 - int(r.random() * (11 if x < 30 else 6))
        g.rect(x, y, 2, 2, r.choice(['#4f7f4a', '#3f6b44', RED, RED, '#ff8d57']))
    me = bust(dict(), 56, 54)
    g.blit(me.crop(0, 0, 56, h - 1), (w - 56) // 2, 1)
    return g


def card(reason=True):
    w, h = CARD
    g = Grid(w + 2, h + 2)
    def paper(t):
        t.rect(3, 1, w - 4, h, PAPER).rect(1, 3, w, h - 4, PAPER).rect(2, 2, w - 2, h - 2, PAPER)
        t.rect(3, h - 1, w - 4, 2, '#d8cdbf').rect(w - 1, 3, 2, h - 4, '#e7ddcf')
    g.blit(part(w + 2, h + 2, paper))
    g.rect(w // 2 - 7, 4, 15, 2, K)                     # slot
    x = 5
    g.rect(1, 9, w, 11, RED).rect(1, 19, w, 1, RED2).text(x, 11, 'VISITOR', '#fff7ea', CAPS)
    pw, ph = w - 10, 33
    g.rect(4, 23, pw + 2, ph + 2, K).blit(photo(pw, ph), 5, 24)
    g.text(x, 62, 'Abdelaziz', K, BOLD).text(x, 73, 'Elbessa', K, BOLD)
    g.text(x, 87, 'Forward Deployed', RED2).text(x, 97, 'Engineer', RED2)
    for i in range(x, w - 5, 3):
        g.rect(i, 108, 2, 1, '#c3b8ac')
    if reason:
        g.text(x, 112, 'Here to see', '#8d8390').text(x, 121, 'the spreadsheet', '#3f63b8')
    return g


def lanyard(h):
    """Two straps printed like the shirt, meeting at a clip."""
    g = Grid(66, h + 12)
    def straps(t):
        for s in (-1, 1):
            for y in range(h + 2):
                x = 33 + s * (h - y) * .9 - 4
                t.rect(round(x), y, 8, 1, PAL['w'])
                t.rect(round(x) + (6 if s > 0 else 0), y, 2, 1, PAL['W'])
    g.blit(part(66, h + 12, straps))
    def clip(t):
        t.rect(29, h, 8, 4, '#a9a4c4').rect(29, h, 8, 1, '#e6e2f0').rect(31, h + 4, 4, 6, '#a9a4c4').rect(31, h + 4, 1, 6, '#e6e2f0')
    return g.blit(part(66, h + 12, clip))
