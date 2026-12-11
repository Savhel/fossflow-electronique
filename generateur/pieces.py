"""Pièces réutilisables : cartes, broches, borniers, boîtiers de circuits intégrés…"""
from iso import BLACK, COPPER, GOLD, SILVER, STEEL, WHITE, dark, light

PCB_GREEN = '#2E7D4F'
PCB_BLUE = '#1F5FA8'
PCB_RED = '#B8322E'
PCB_BLACK = '#26292D'
PCB_PURPLE = '#6A3D9A'
TEAL = '#00878F'
TERM_BLUE = '#2F7FD0'
TERM_GREEN = '#2E9E4F'
LEG = '#B4BBC3'


def board(s, x, y, z, dx, dy, col, t=2.5, holes=True):
    """Circuit imprimé posé à plat, avec trous de fixation dorés."""
    s.box(x, y, z, dx, dy, t, col)
    if holes and dx > 18 and dy > 14:
        for hx, hy in ((x + 3.5, y + 3.5), (x + dx - 3.5, y + 3.5), (x + 3.5, y + dy - 3.5), (x + dx - 3.5, y + dy - 3.5)):
            s.ell('z', (hx, hy, z + t), 1.8, GOLD, sw=.4, n=16)
            s.ell('z', (hx, hy, z + t), 1.0, dark(col, .5), stroke=None, n=12)
    return z + t


def pins_below(s, x, y, z, n, axis='x', pitch=5, length=6):
    """Broches mâles sous une carte (à dessiner AVANT la carte)."""
    for i in range(n):
        px, py = (x + i * pitch, y) if axis == 'x' else (x, y + i * pitch)
        s.seg((px, py, z - length), (px, py, z), GOLD, w=1.1)


def header_m(s, x, y, z, n, axis='x', pitch=5, h=6):
    """Barrette mâle : réglette noire + broches dorées vers le haut."""
    if axis == 'x':
        s.box(x - pitch / 2, y - 1.5, z, n * pitch, 3, 2.5, '#1D1D1D', sw=.5)
        for i in range(n):
            s.box(x + i * pitch - .6, y - .6, z + 2.5, 1.2, 1.2, h, GOLD, stroke=dark(GOLD, .4), sw=.25)
    else:
        s.box(x - 1.5, y - pitch / 2, z, 3, n * pitch, 2.5, '#1D1D1D', sw=.5)
        for i in range(n):
            s.box(x - .6, y + i * pitch - .6, z + 2.5, 1.2, 1.2, h, GOLD, stroke=dark(GOLD, .4), sw=.25)


def header_f(s, x, y, z, n, axis='x', pitch=5, h=8):
    """Barrette femelle : réglette haute avec trous carrés."""
    if axis == 'x':
        s.box(x - pitch / 2, y - 2.5, z, n * pitch, 5, h, '#1D1D1D', sw=.5)
        for i in range(n):
            cx = x + i * pitch
            s.poly([(cx - .9, y - .9, z + h), (cx + .9, y - .9, z + h), (cx + .9, y + .9, z + h), (cx - .9, y + .9, z + h)],
                   '#000000', stroke=None)
    else:
        s.box(x - 2.5, y - pitch / 2, z, 5, n * pitch, h, '#1D1D1D', sw=.5)
        for i in range(n):
            cy = y + i * pitch
            s.poly([(x - .9, cy - .9, z + h), (x + .9, cy - .9, z + h), (x + .9, cy + .9, z + h), (x - .9, cy + .9, z + h)],
                   '#000000', stroke=None)


def terminal(s, x, y, z, n, axis='x', col=TERM_BLUE, pitch=6, open_side='y'):
    """Bornier à vis : n pôles, vis argentées sur le dessus, entrées de fil sur une face."""
    dx, dy = (n * pitch, 8) if axis == 'x' else (8, n * pitch)
    s.box(x, y, z, dx, dy, 9, col)
    for i in range(n):
        if axis == 'x':
            cx, cy = x + pitch * (i + .5), y + 3
        else:
            cx, cy = x + 3, y + pitch * (i + .5)
        s.ell('z', (cx, cy, z + 9), 2.1, SILVER, sw=.4, n=18)
        s.seg((cx - 1.3, cy + 1.3, z + 9), (cx + 1.3, cy - 1.3, z + 9), '#555', w=.6)
        if open_side == 'y' and axis == 'x':
            s.poly([(cx - 1.6, y + dy, z + 2), (cx + 1.6, y + dy, z + 2), (cx + 1.6, y + dy, z + 5.5),
                    (cx - 1.6, y + dy, z + 5.5)], '#111', stroke=None)
        if open_side == 'x' and axis == 'y':
            s.poly([(x + dx, cy - 1.6, z + 2), (x + dx, cy + 1.6, z + 2), (x + dx, cy + 1.6, z + 5.5),
                    (x + dx, cy - 1.6, z + 5.5)], '#111', stroke=None)


def dip(s, cx, cy, z, n, label=None, col='#262626', pitch=4.4, w=12, h=6, legs=True, notch=True, txt=3.4,
        tcol='#E6E6E6'):
    """Circuit intégré DIP de n broches, grand axe selon x."""
    half = n // 2
    L = half * pitch + 2
    x0, y0 = cx - L / 2, cy - w / 2
    if legs:
        for i in range(half):  # pattes arrière
            px = x0 + 1 + pitch * (i + .5)
            s.box(px - .8, y0 - 1.6, z + .5, 1.6, 1.6, 2, SILVER, stroke=dark(SILVER, .4), sw=.25)
    s.box(x0, y0, z + 1, L, w, h, col)
    if legs:
        for i in range(half):  # pattes avant
            px = x0 + 1 + pitch * (i + .5)
            s.box(px - .8, y0 + w, z + .5, 1.6, 1.6, 2.5, SILVER, stroke=dark(SILVER, .4), sw=.25)
            s.box(px - .5, y0 + w + 1.2, z - 2, 1.0, 1.0, 3, SILVER, stroke=None)
    top = z + 1 + h
    if notch:
        s.ell('z', (x0 + 2.2, cy, top), 1.6, dark(col, .4), stroke=None, n=16)
    if label:
        s.text('z', (cx + 1, cy, top), label, txt, tcol)
    return top


def qfp(s, cx, cy, z, a, label=None, col='#262626', npins=7, txt=3.2):
    """Boîtier QFP carré avec pattes sur les quatre côtés."""
    x0, y0 = cx - a / 2, cy - a / 2
    step = a / (npins + 1)
    for i in range(1, npins + 1):  # côtés arrière
        s.box(x0 + i * step - .5, y0 - 2, z, 1, 2, .8, SILVER, stroke=None)
        s.box(x0 - 2, y0 + i * step - .5, z, 2, 1, .8, SILVER, stroke=None)
    s.box(x0, y0, z, a, a, 1.8, col)
    for i in range(1, npins + 1):  # côtés avant
        s.box(x0 + i * step - .5, y0 + a, z, 1, 2, .8, SILVER, stroke=dark(SILVER, .4), sw=.2)
        s.box(x0 + a, y0 + i * step - .5, z, 2, 1, .8, SILVER, stroke=dark(SILVER, .4), sw=.2)
    s.ell('z', (x0 + 2, y0 + 2, z + 1.8), .9, '#777', stroke=None, n=12)
    if label:
        s.text('z', (cx, cy, z + 1.8), label, txt, '#DADADA')


def can(s, cx, cy, z, dx, dy, label=None, h=2.4, col=SILVER, txt=3.4, tcol='#444'):
    """Blindage métallique (module ESP, LoRa…)."""
    s.cbox(cx, cy, z, dx, dy, h, col)
    if label:
        s.text('z', (cx, cy, z + h), label, txt, tcol)


def usb_micro(s, x, y, z, axis='x'):
    if axis == 'x':
        s.box(x, y - 4, z, 5, 8, 2.8, SILVER)
    else:
        s.box(x - 4, y, z, 8, 5, 2.8, SILVER)


def usb_c(s, x, y, z):
    s.box(x, y - 4.5, z, 6, 9, 3.2, SILVER)
    s.poly([(x, y - 3.3, z + .9), (x, y + 3.3, z + .9), (x, y + 3.3, z + 2.3), (x, y - 3.3, z + 2.3)], '#333', stroke=None)


def led_smd(s, cx, cy, z, col='#E53935'):
    s.cbox(cx, cy, z, 3, 2, 1.2, WHITE, sw=.3)
    s.ell('z', (cx, cy, z + 1.2), .8, col, stroke=None, n=12)


def smd(s, cx, cy, z, col='#2B2B2B', dx=3, dy=1.8, ends=SILVER):
    """Résistance ou condensateur CMS minuscule."""
    s.cbox(cx, cy, z, dx, dy, 1.1, col, sw=.3)
    s.box(cx - dx / 2, cy - dy / 2, z, .7, dy, 1.15, ends, stroke=None)
    s.box(cx + dx / 2 - .7, cy - dy / 2, z, .7, dy, 1.15, ends, stroke=None)


def ecap(s, cx, cy, z, r, h, col='#2B4C9B', top=SILVER):
    """Condensateur électrolytique debout."""
    s.cyl('z', (cx, cy, z), r, h, col, capcol=top)
    s.seg((cx - r * .55, cy + r * .1, z + h), (cx + r * .55, cy - r * .1, z + h), '#8A9099', w=.5)
    s.seg((cx - r * .1, cy - r * .55, z + h), (cx + r * .1, cy + r * .55, z + h), '#8A9099', w=.5)


def relay_box(s, cx, cy, z, dx=19, dy=15, h=15, col='#2C6CD6', label='SRD-05VDC'):
    s.cbox(cx, cy, z, dx, dy, h, col)
    s.text('z', (cx, cy - 2, z + h), label, 2.6, '#FFFFFF')
    s.text('z', (cx, cy + 3, z + h), '10A 250VAC', 2.2, '#DDE8FF')


def trimpot(s, cx, cy, z, col='#2F6FD6'):
    s.cbox(cx, cy, z, 9, 9, 5, col)
    s.cyl('z', (cx, cy, z + 5), 3, 1.4, '#E9E2C8')
    s.seg((cx - 2, cy + 2, z + 6.4), (cx + 2, cy - 2, z + 6.4), '#8C7B4A', w=.8)


def crystal(s, cx, cy, z, label=None):
    s.cyl('z', (cx - 3, cy, z), 2.2, 3.5, SILVER, n=20)
    s.box(cx - 3, cy - 2.2, z, 6, 4.4, 3.5, SILVER, sw=.4)
    s.cyl('z', (cx + 3, cy, z), 2.2, 3.5, SILVER, n=20)
    s.poly([(cx - 3, cy - 2.2, z + 3.5), (cx + 3, cy - 2.2, z + 3.5), (cx + 3, cy + 2.2, z + 3.5), (cx - 3, cy + 2.2, z + 3.5)],
           light(SILVER, .3), stroke=None)
    if label:
        s.text('z', (cx, cy, z + 3.5), label, 2, '#555')


def heatsink(s, x, y, z, dx, dy, h, fins=6, col='#2B2B2B', axis='x'):
    """Dissipateur à ailettes."""
    s.box(x, y, z, dx, dy, 2.5, col)
    if axis == 'x':
        w = dx / (fins * 2 - 1)
        for i in range(fins):
            s.box(x + i * 2 * w, y, z + 2.5, w, dy, h - 2.5, col)
    else:
        w = dy / (fins * 2 - 1)
        for i in range(fins):
            s.box(x, y + i * 2 * w, z + 2.5, dx, w, h - 2.5, col)


def screw_head(s, cx, cy, z, r=2.2):
    s.ell('z', (cx, cy, z), r, SILVER, sw=.4, n=18)
    s.seg((cx - r * .6, cy + r * .6, z), (cx + r * .6, cy - r * .6, z), '#555', w=.6)


def holes_grid(s, x0, x1, ys, z, col='#3B3B3B', w=1.0, dash='1 1.6'):
    """Rangées de trous (plaque d'essai, plaque à pastilles) : pointillés le long de x."""
    for y in ys:
        s.seg((x0, y, z), (x1, y, z), col, w=w, cap='butt', dash=dash)


def legs_down(s, xs, y, z_top, z_bot=0, col=LEG, w=1.3):
    for x in xs:
        s.seg((x, y, z_top), (x, y, z_bot), col, w=w, outline=True)
