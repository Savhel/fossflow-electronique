"""Catalogue des icônes : chaque fonction décorée dessine une icône."""
import math

from iso import BLACK, COPPER, GOLD, OUT, SILVER, STEEL, WHITE, circ, dark, light
from pieces import *  # noqa: F401,F403

REG = []

PASSIFS = 'Électronique · Passifs'
SEMI = 'Électronique · Semi-conducteurs'
CARTES = 'Électronique · Cartes'
MODULES = 'Électronique · Modules'
CAPTEURS = 'Électronique · Capteurs'
IHM = 'Électronique · Affichage et IHM'
CONNECT = 'Électronique · Connectique et boîtiers'
ENERGIE = 'Énergie'
INSTALL = 'Électrique · Installation'
ACTION = 'Actionneurs'
ATELIER = 'Mesure et atelier'


def icone(cat, iid, name, mag=1.0):
    def deco(fn):
        REG.append((cat, 'elec-' + iid, name, fn, mag))
        return fn
    return deco


def variant(cat, iid, name, fn, *args, mag=1.0, **kw):
    REG.append((cat, 'elec-' + iid, name, lambda s: fn(s, *args, **kw), mag))


def by_depth(items):
    """Dessine des éléments (clé de profondeur x+y, fonction) de l'arrière vers l'avant."""
    for _, fn in sorted(items, key=lambda it: it[0]):
        fn()


# =============================================================================
# PASSIFS
# =============================================================================

@icone(PASSIFS, 'resistance', 'Résistance')
def _(s):
    z = 8
    s.polyline([(-38, 0, 0), (-38, 0, z), (-20, 0, z)], SILVER, 1.5, outline=True)
    body = '#E2C796'
    s.cyl('x', (-21, 0, z), 7.5, 8, body, cap=False)
    s.cyl('x', (-13, 0, z), 6.2, 26, body, cap=False)
    for x0, col in ((-10, '#7B4A1E'), (-5, '#1E1E1E'), (0, '#D32F2F'), (8, '#C9A227')):
        s.cyl('x', (x0, 0, z), 6.35, 3, col, cap=False, stroke=None)
    s.cyl('x', (13, 0, z), 7.5, 8, body)
    s.polyline([(21, 0, z), (38, 0, z), (38, 0, 0)], SILVER, 1.5, outline=True)


@icone(PASSIFS, 'resistance-cms', 'Résistance CMS')
def _(s):
    board(s, -24, -15, 0, 48, 30, PCB_GREEN, holes=False)
    s.box(-20, -8, 2.5, 9, 16, .6, COPPER, stroke=None)
    s.box(11, -8, 2.5, 9, 16, .6, COPPER, stroke=None)
    s.box(-16, -7, 3.1, 32, 14, 6, '#1E1E1E')
    s.box(-16, -7, 3.1, 4, 14, 6.1, SILVER)
    s.box(12, -7, 3.1, 4, 14, 6.1, SILVER)
    s.text('z', (0, 0, 9.1), '103', 7, '#F0F0F0')


@icone(PASSIFS, 'potentiometre', 'Potentiomètre')
def _(s):
    s.box(-14, -14, 4, 28, 28, 9, '#8E959C')
    for x in (-8, 0, 8):
        s.box(x - 1.5, 14, 0, 3, 3, 8, SILVER, sw=.4)
    s.cyl('z', (0, 0, 13), 13, 3, '#B9C0C7')
    s.cyl('z', (0, 0, 16), 5.5, 7, '#C9A227')
    s.cyl('z', (0, 0, 23), 3.2, 16, '#D8DCE0')
    s.seg((-2.2, 2.2, 39), (2.2, -2.2, 39), '#666', w=.8)


@icone(PASSIFS, 'bouton-rotatif', 'Potentiomètre avec bouton')
def _(s):
    s.box(-14, -14, 4, 28, 28, 9, '#8E959C')
    for x in (-8, 0, 8):
        s.box(x - 1.5, 14, 0, 3, 3, 8, SILVER, sw=.4)
    s.cyl('z', (0, 0, 13), 13, 3, '#B9C0C7')
    s.cyl('z', (0, 0, 16), 12, 14, '#2B2B2B')
    s.cyl('z', (0, 0, 30), 9, 2, '#3A3A3A', capcol='#4A4A4A')
    s.seg((0, 0, 32), (-7, 7, 32), '#FFFFFF', w=1.4)


@icone(PASSIFS, 'ajustable', 'Résistance ajustable')
def _(s):
    legs_down(s, (-6, 0, 6), 0, 4)
    s.box(-12, -12, 4, 24, 24, 9, '#2F6FD6')
    s.cyl('z', (0, 0, 13), 8, 2.5, '#EDE6CC')
    s.seg((-5, 5, 15.5), (5, -5, 15.5), '#8C7B4A', w=1.4)
    s.seg((-5, -5, 15.5), (5, 5, 15.5), '#8C7B4A', w=1.4)


def _disc(s, col, label, r=11, tcol='#3A2A10'):
    legs_down(s, (-4, 4), 0, 14 + r * .6)
    s.cyl('y', (0, -3, 14 + r), r, 6, col)
    s.text('y', (0, 3, 14 + r), label, r * .55, tcol)


variant(PASSIFS, 'condensateur-ceramique', 'Condensateur céramique', _disc, '#E0902C', '104')
variant(PASSIFS, 'varistance', 'Varistance', _disc, '#2457A6', '14D471', 12, '#FFFFFF')
variant(PASSIFS, 'thermistance', 'Thermistance (CTN)', _disc, '#2E7D4F', 'NTC', 9, '#FFFFFF')


@icone(PASSIFS, 'condensateur-electrolytique', 'Condensateur électrolytique')
def _(s):
    r, h = 14, 36
    s.cyl('z', (0, 0, 0), r, h, '#2B4C9B', capcol='#C9D0D8')
    s.patch((0, 0), r, 0, h, 95, 130, '#C7D2E4', stroke=OUT, sw=.5)
    a = math.radians(112)
    for z in (8, 16, 24):
        p = (r * math.cos(a) * 1.01, r * math.sin(a) * 1.01)
        s.seg((p[0], p[1], z), (p[0], p[1], z + 4), '#2B4C9B', w=1.4)
    s.seg((-8, 1, h), (8, -1, h), '#8A9099', w=.7)
    s.seg((-1, -8, h), (1, 8, h), '#8A9099', w=.7)
    s.text('f', (r * .7, r * .7, 22), '1000µF', 5, '#FFFFFF')
    s.text('f', (r * .7, r * .7, 14), '25V', 4.5, '#DDE6FF')


@icone(PASSIFS, 'condensateur-film', 'Condensateur film')
def _(s):
    legs_down(s, (-8, 8), 0, 8)
    s.box(-16, -7, 8, 32, 14, 22, '#C0392B')
    s.text('y', (0, 7, 22), 'MKS', 5, '#FFFFFF')
    s.text('y', (0, 7, 15), '0,1µF 63V', 3.6, '#FFE3DE')


@icone(PASSIFS, 'supercondensateur', 'Supercondensateur')
def _(s):
    legs_down(s, (-4, 4), 0, 3)
    s.cyl('z', (0, 0, 3), 12, 34, '#1F6F3F', capcol='#C7CCD2')
    s.patch((0, 0), 12, 3, 37, 100, 125, '#BFD8C7', stroke=OUT, sw=.5)
    s.text('f', (8.5, 8.5, 24), '2,7V', 5, '#FFFFFF')
    s.text('f', (8.5, 8.5, 16), '10F', 5.5, '#FFFFFF')


@icone(PASSIFS, 'bobine-torique', 'Bobine torique')
def _(s):
    s.wire((-14, 14, 6), (-22, 22, 6), (-24, 26, 2), (-26, 28, 0), COPPER, 1.6)
    s.cyl('z', (0, 0, 2), 20, 12, COPPER, cap=False)
    for k in range(-45, 136, 9):
        a = math.radians(k)
        s.seg((20 * math.cos(a), 20 * math.sin(a), 2), (20 * math.cos(a), 20 * math.sin(a), 14), dark(COPPER, .35), w=.6)
    s.ring('z', (0, 0, 14), 20, 9, light(COPPER, .25))
    s.ell('z', (0, 0, 14), 9, '#3A2614')
    for k in range(0, 360, 10):
        a = math.radians(k)
        s.seg((9.5 * math.cos(a), 9.5 * math.sin(a), 14), (19.5 * math.cos(a), 19.5 * math.sin(a), 14),
              dark(COPPER, .3), w=.6)
    s.wire((14, 14, 6), (22, 22, 6), (24, 26, 2), (26, 28, 0), COPPER, 1.6)


@icone(PASSIFS, 'inductance-cms', 'Inductance CMS')
def _(s):
    board(s, -22, -22, 0, 44, 44, PCB_GREEN, holes=False)
    s.box(-15, -15, 2.5, 30, 30, 12, '#3A3A3A', top='#4E4E4E')
    s.text('z', (0, 0, 14.5), '100', 8, '#F0F0F0')


@icone(PASSIFS, 'transformateur', 'Transformateur')
def _(s):
    for x, y in ((-16, -8), (16, -8), (-16, 8), (16, 8)):
        s.seg((x, y, 0), (x, y, 4), LEG, w=1.4, outline=True)
    s.box(-20, -12, 4, 40, 24, 34, '#7D848C')
    for z in range(7, 38, 3):
        s.seg((-20, 12, z), (20, 12, z), '#5E646B', w=.4)
    s.box(-14, 12, 8, 28, 5, 24, '#E8C547')
    s.text('y', (0, 17, 24), '230V', 5, '#3A2E00')
    s.text('y', (0, 17, 16), '12V 1A', 4.5, '#3A2E00')


@icone(PASSIFS, 'quartz', 'Quartz')
def _(s):
    legs_down(s, (-6, 6), 0, 8)
    s.stadium(0, 0, 8, 22, 6, 16, SILVER)
    s.text('y', (0, 6, 16), '16.000', 4.2, '#4A4A4A')


@icone(PASSIFS, 'fusible-verre', 'Fusible (verre)')
def _(s):
    z = 7
    s.cyl('x', (-26, 0, z), 6.5, 9, SILVER)
    s.seg((-17, 0, z), (17, 0, z), '#5A5A5A', w=1)
    s.cyl('x', (-17, 0, z), 5.8, 34, '#D6ECF7', cap=False, opacity=.55)
    s.cyl('x', (17, 0, z), 6.5, 9, SILVER)


@icone(PASSIFS, 'fusible-lame', 'Fusible à lame')
def _(s):
    s.box(-8, -1, 0, 5, 2, 9, SILVER)
    s.box(3, -1, 0, 5, 2, 9, SILVER)
    s.box(-11, -3.5, 8, 22, 7, 16, '#D63A3A', top='#B52A2A')
    s.text('y', (0, 3.5, 16), '10', 8, '#FFFFFF')


@icone(PASSIFS, 'relais', 'Relais')
def _(s):
    legs_down(s, (-12, -4, 4, 12), 0, 4)
    s.box(-19, -14, 4, 38, 28, 30, '#2C6CD6')
    s.text('z', (0, -4, 34), 'SRD-05VDC', 5, '#FFFFFF')
    s.text('z', (0, 4, 34), '10A 250VAC', 4, '#DDE8FF')
    s.text('y', (0, 14, 19), '5V', 7, '#FFFFFF')


# =============================================================================
# SEMI-CONDUCTEURS
# =============================================================================

def _diode(s, body, band, glass=False):
    z = 6
    s.polyline([(-36, 0, 0), (-36, 0, z), (-16, 0, z)], SILVER, 1.4, outline=True)
    s.cyl('x', (-16, 0, z), 6, 32, body, cap=False, opacity=.85 if glass else None)
    s.cyl('x', (9, 0, z), 6.15, 4, band, cap=False, stroke=None)
    s.ell('x', (16, 0, z), 6, dark(body, .15))
    s.polyline([(16, 0, z), (36, 0, z), (36, 0, 0)], SILVER, 1.4, outline=True)


variant(SEMI, 'diode', 'Diode', _diode, '#262626', '#D8D8D8')
variant(SEMI, 'diode-zener', 'Diode Zener', _diode, '#E9852F', '#1E1E1E', True)


@icone(SEMI, 'pont-redresseur', 'Pont redresseur')
def _(s):
    legs_down(s, (-12, -4, 4, 12), 0, 6)
    s.box(-18, -4, 6, 36, 8, 26, '#262626')
    s.text('y', (0, 4, 24), 'KBP307', 4.5, '#EDEDED')
    s.text('y', (0, 4, 14), '~  +  −  ~', 4.5, '#EDEDED')


def _led(s, col, rgb=False):
    xs = (-4.5, -1.5, 1.5, 4.5) if rgb else (-3, 3)
    for i, x in enumerate(xs):
        s.seg((x, 0, 0 if i != 1 else -3), (x, 0, 16), LEG, w=1.2, outline=True)
    tint = '#F2F2F2' if rgb else col
    s.cyl('z', (0, 0, 16), 7.5, 2, tint, opacity=.9)
    s.cyl('z', (0, 0, 18), 6.5, 12, tint, cap=False, opacity=.88)
    if rgb:
        for dx, c in ((-2.5, '#E53935'), (0, '#43A047'), (2.5, '#1E88E5')):
            s.ell('z', (dx, -dx, 24), 1.3, c, stroke=None, n=12)
    s.dome((0, 0, 30), 6.5, tint, squash=1.1, opacity=.9)


for _id, _nom, _c in (('led-rouge', 'LED rouge', '#E53935'), ('led-verte', 'LED verte', '#43A047'),
                      ('led-bleue', 'LED bleue', '#1E88E5'), ('led-jaune', 'LED jaune', '#FDD835'),
                      ('led-blanche', 'LED blanche', '#F5F5F5')):
    variant(SEMI, _id, _nom, _led, _c)
variant(SEMI, 'led-rgb', 'LED RVB', _led, '#F2F2F2', True)


@icone(SEMI, 'led-cms', 'LED CMS')
def _(s):
    board(s, -16, -12, 0, 32, 24, PCB_GREEN, holes=False)
    s.box(-12, -7, 2.5, 6, 14, .6, COPPER, stroke=None)
    s.box(6, -7, 2.5, 6, 14, .6, COPPER, stroke=None)
    s.box(-8, -6, 3.1, 16, 12, 5, WHITE)
    s.ell('z', (0, 0, 8.1), 4.5, '#FFE082')
    s.box(-8, -6, 8.1, 2, 12, .3, '#43A047', stroke=None)


@icone(SEMI, 'led-puissance', 'LED de puissance')
def _(s):
    hexa = [(22 * math.cos(math.radians(a)), 22 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
    s.prism(hexa, 0, 2.5, '#BFC5CB')
    s.text('z', (13, -7, 2.5), '+', 6, '#D32F2F')
    s.text('z', (-13, 7, 2.5), '−', 6, '#333333')
    s.box(-8, -8, 2.5, 16, 16, 3, WHITE)
    s.dome((0, 0, 5.5), 6.5, '#FFF3B0', squash=.8, opacity=.9)


@icone(SEMI, 'transistor-to92', 'Transistor (TO-92)')
def _(s):
    for x in (-4, 0, 4):
        s.seg((x, 0.5, 0), (x, 0.5, 14), LEG, w=1.2, outline=True)
    arc = [(7 * math.cos(math.radians(t)), -1 + 7 * math.sin(math.radians(t))) for t in range(0, -181, -15)]
    s.prism([(7, 3)] + arc + [(-7, 3)], 14, 17, '#2A2A2A')
    s.text('y', (0, 3, 24), 'BC547', 3.8, '#E6E6E6')


def _to220(s, label, sub):
    s.box(-11, -7, 14, 22, 2.2, 32, SILVER)
    s.ell('y', (0, -4.8, 39), 3.2, '#3A3A3A')
    s.box(-11, -4.8, 14, 22, 8.5, 18, '#2A2A2A')
    for x in (-6, 0, 6):
        s.box(x - .9, -1.5, 0, 1.8, 1.2, 14, SILVER, sw=.3)
    s.text('y', (0, 3.7, 26), label, 4.2, '#EDEDED')
    s.text('y', (0, 3.7, 20), sub, 3.4, '#BDBDBD')


variant(SEMI, 'mosfet', 'Transistor MOSFET (TO-220)', _to220, 'IRF540N', 'MOSFET')
variant(SEMI, 'regulateur-7805', 'Régulateur de tension 7805', _to220, 'L7805CV', '5V 1,5A')
variant(SEMI, 'triac', 'Triac', _to220, 'BTA16', 'TRIAC')
variant(SEMI, 'regulateur-lm317', 'Régulateur ajustable LM317', _to220, 'LM317T', 'ADJ')


def _dipicon(s, n, label, col='#262626', tcol='#E6E6E6', pitch=6):
    dip(s, 0, 0, 3, n, label, col=col, pitch=pitch, w=16, h=8, txt=5 if n <= 8 else 4.4, tcol=tcol)


variant(SEMI, 'ne555', 'Temporisateur NE555', _dipicon, 8, 'NE555')
variant(SEMI, 'ampli-op', 'Amplificateur opérationnel', _dipicon, 8, 'LM358')
variant(SEMI, 'optocoupleur', 'Optocoupleur', _dipicon, 4, 'PC817', '#EDEDED', '#333333', 7)
variant(SEMI, 'registre-74hc595', 'Registre à décalage 74HC595', _dipicon, 16, '74HC595', '#262626', '#E6E6E6', 4.6)
variant(SEMI, 'driver-uln2003', 'Réseau Darlington ULN2003', _dipicon, 16, 'ULN2003', '#262626', '#E6E6E6', 4.6)
variant(SEMI, 'atmega328', 'Microcontrôleur ATmega328P', _dipicon, 28, 'ATMEGA328P', '#262626', '#E6E6E6', 4.4)


@icone(SEMI, 'microcontroleur-qfp', 'Microcontrôleur (QFP)')
def _(s):
    board(s, -26, -26, 0, 52, 52, PCB_GREEN, holes=False)
    qfp(s, 0, 0, 2.5, 34, 'STM32F103', npins=10, txt=4.6)


@icone(SEMI, 'photoresistance', 'Photorésistance (LDR)')
def _(s):
    legs_down(s, (-3, 3), 0, 16)
    s.cyl('z', (0, 0, 16), 8, 3, '#D9CDB4', capcol='#F2E6C8')
    pts = []
    for i in range(9):
        x = -5.5 + i * 1.375
        pts += [(x, -4.5 if i % 2 == 0 else 4.5, 19), (x + .01, 4.5 if i % 2 == 0 else -4.5, 19)]
    s.polyline(pts, '#C0392B', w=1)


@icone(SEMI, 'recepteur-ir', 'Récepteur infrarouge')
def _(s):
    legs_down(s, (-4, 0, 4), 0, 10)
    s.box(-8, -4, 10, 16, 8, 16, '#262626')
    s.cyl('y', (0, 4, 19), 4.5, 3, '#3A3A3A')
    s.text('y', (0, 4, 12.5), 'IR', 3.2, '#BDBDBD')


@icone(SEMI, 'dissipateur', 'Dissipateur thermique')
def _(s):
    heatsink(s, -20, -16, 0, 40, 32, 30, fins=7, col='#B8BEC4')


# =============================================================================
# CARTES
# =============================================================================

@icone(CARTES, 'arduino-uno', 'Arduino Uno')
def _(s):
    z = board(s, -34, -26.5, 0, 68, 53, TEAL)
    items = [
        (-60, lambda: s.box(-38, -21, z, 16, 12, 11, SILVER)),
        (-24, lambda: s.box(-37, 8, z, 14, 9, 11, '#1E1E1E')),
        (-33, lambda: header_f(s, -12, -23.5, z, 14, pitch=3.2, h=7)),
        (20, lambda: header_f(s, -2, 23.5, z, 11, pitch=3.2, h=7)),
        (-30, lambda: (s.box(-22, -20, z, 5, 5, 2, SILVER), s.cyl('z', (-19.5, -17.5, z + 2), 1.6, 1.2, '#C62828'))),
        (-18, lambda: qfp(s, -14, -6, z, 6)),
        (-10, lambda: crystal(s, -4, -10, z)),
        (-4, lambda: (ecap(s, -17, 12, z, 2.8, 6), ecap(s, -11, 12, z, 2.8, 6))),
        (6, lambda: dip(s, 14, 6, z, 28, 'ATMEGA328P', pitch=2.6, w=8, h=3.5, txt=2.4)),
        (-12, lambda: (led_smd(s, -2, -16, z), led_smd(s, 2, -16, z, '#FFB300'))),
    ]
    by_depth(items)
    s.text('z', (10, -12, z), 'UNO', 6, '#FFFFFF')


@icone(CARTES, 'arduino-nano', 'Arduino Nano')
def _(s):
    z0 = 7
    for y in (-7.5, 7.5):
        pins_below(s, -19, y, z0, 13, pitch=3.2, length=7)
    z = board(s, -22.5, -9, z0, 45, 18, PCB_BLUE)
    s.box(-26, -4, z, 7, 8, 4, SILVER)
    s.box(-12, -2.5, z, 4, 5, 1.5, SILVER)
    crystal(s, -4, 3, z)
    qfp(s, 8, 0, z, 9, 'ATMEGA', txt=1.8)
    led_smd(s, 18, -5, z)
    s.text('z', (6, -6.5, z), 'NANO', 3, '#FFFFFF')


@icone(CARTES, 'arduino-mega', 'Arduino Mega')
def _(s):
    z = board(s, -46, -25, 0, 92, 50, TEAL)
    items = [
        (-70, lambda: s.box(-50, -19, z, 15, 11, 11, SILVER)),
        (-36, lambda: s.box(-49, 8, z, 13, 9, 11, '#1E1E1E')),
        (-38, lambda: header_f(s, -24, -22, z, 17, pitch=3.2, h=7)),
        (18, lambda: header_f(s, -12, 22, z, 17, pitch=3.2, h=7)),
        (40, lambda: (header_f(s, 38, -18, z, 12, axis='y', pitch=3.2, h=7),
                      header_f(s, 43, -18, z, 12, axis='y', pitch=3.2, h=7))),
        (-4, lambda: qfp(s, 4, -2, z, 16, 'ATMEGA2560', npins=9, txt=2.2)),
        (-30, lambda: qfp(s, -28, -6, z, 6)),
        (-16, lambda: (ecap(s, -30, 12, z, 2.8, 6), ecap(s, -24, 12, z, 2.8, 6))),
    ]
    by_depth(items)
    s.text('z', (12, 13, z), 'MEGA 2560', 5, '#FFFFFF')


def _esp(s, label, col, L=52, W=28, modcol='#1C1C1C'):
    z0 = 7
    for y in (-W / 2 + 1.5, W / 2 - 1.5):
        pins_below(s, -L / 2 + 4, y, z0, int((L - 8) / 3.2) + 1, pitch=3.2, length=7)
    z = board(s, -L / 2, -W / 2, z0, L, W, col)
    s.box(-L / 2 + 1, -9, z, 26, 18, 1.2, modcol)
    s.polyline([(-L / 2 + 2.5, -7, z + 1.2), (-L / 2 + 2.5, 7, z + 1.2), (-L / 2 + 4.5, 7, z + 1.2), (-L / 2 + 4.5, -6, z + 1.2),
                (-L / 2 + 6.5, -6, z + 1.2), (-L / 2 + 6.5, 7, z + 1.2)], GOLD, w=.9)
    can(s, -L / 2 + 17, 0, z + 1.2, 16, 16, label, txt=3.6)
    qfp(s, 8, 0, z, 6)
    for y in (-8, 8):
        s.box(L / 2 - 9, y - 2, z, 4, 4, 1.5, SILVER)
        s.cyl('z', (L / 2 - 7, y, z + 1.5), 1.2, 1, '#333')
    s.box(L / 2 - 3, -4, z, 6, 8, 2.8, SILVER)
    led_smd(s, 12, 9, z)


variant(CARTES, 'esp32', 'ESP32 DevKit', _esp, 'ESP32', PCB_BLACK)
variant(CARTES, 'esp8266', 'ESP8266 NodeMCU', _esp, 'ESP8266', '#1E2A38', 49, 26, '#24456E')


@icone(CARTES, 'esp01', 'Module ESP-01')
def _(s):
    z0 = 6
    for y in (-3, 3):
        pins_below(s, -17, y, z0, 4, axis='x', pitch=4, length=6)
    z = board(s, -21, -13, z0, 42, 26, PCB_BLUE, holes=False)
    s.box(-6, -5, z, 10, 10, 1.4, '#262626')
    s.text('z', (-1, 0, z + 1.4), 'ESP8266', 1.8, '#CCCCCC')
    s.box(-6, 7, z, 7, 4, 1.2, '#262626')
    pts = [(12, -11, z), (12, 11, z), (14, 11, z), (14, -9, z), (16, -9, z), (16, 11, z), (18, 11, z), (18, -11, z)]
    s.polyline(pts, GOLD, w=1)
    led_smd(s, -14, 9, z)


@icone(CARTES, 'raspberry-pi', 'Raspberry Pi')
def _(s):
    z = board(s, -42, -28, 0, 84, 56, '#2F8F46')
    items = [
        (-56, lambda: (header_m(s, -28, -25.5, z, 20, pitch=3), header_m(s, -28, -22.5, z, 20, pitch=3))),
        (-44, lambda: can(s, -30, -12, z, 9, 11, h=1.6)),
        (-12, lambda: can(s, -8, -4, z, 15, 15, 'SoC', h=1.8, txt=4)),
        (2, lambda: s.box(4, -6, z, 9, 12, 1.2, '#262626')),
        (12, lambda: s.box(30, -27, z, 14, 13, 16, SILVER)),
        (28, lambda: s.box(30, -10, z, 14, 13, 16, SILVER)),
        (45, lambda: s.box(29, 8, z, 16, 16, 14, SILVER)),
        (-12, lambda: s.box(-32, 23, z, 8, 6, 3, SILVER)),
        (0, lambda: s.box(-20, 23, z, 7, 6, 3, SILVER)),
        (10, lambda: s.box(-10, 23, z, 7, 6, 3, SILVER)),
        (20, lambda: s.box(-2, 18, z, 3, 12, 5, '#EDEDED')),
        (40, lambda: s.cyl('z', (16, 24, z), 3.5, 6, '#262626')),
    ]
    by_depth(items)


@icone(CARTES, 'raspberry-pico', 'Raspberry Pi Pico')
def _(s):
    z = board(s, -28, -11, 0, 56, 22, '#2E7D4F', holes=False)
    for i in range(18):
        x = -25 + i * 3
        s.ell('z', (x, -11, z), .9, GOLD, stroke=None, n=10)
        s.ell('z', (x, 11, z), .9, GOLD, stroke=None, n=10)
    s.box(-31, -4, z, 7, 8, 3, SILVER)
    s.box(-16, -4, z, 4, 4, 2, WHITE)
    qfp(s, 2, 0, z, 9, 'RP2040', txt=1.8)
    s.box(-12, 2, z, 5, 5, 1.2, '#262626')
    led_smd(s, -20, 6, z, '#43A047')
    s.text('z', (16, 0, z), 'PICO', 4, '#FFFFFF')


@icone(CARTES, 'stm32-bluepill', 'STM32 « Blue Pill »')
def _(s):
    z0 = 7
    for y in (-10, 10):
        pins_below(s, -24, y, z0, 16, pitch=3.2, length=7)
    z = board(s, -27, -11.5, z0, 54, 23, PCB_BLUE)
    s.box(-30, -4, z, 7, 8, 3, SILVER)
    for x in (-14, -10):
        header_m(s, x, -4, z, 3, axis='y', pitch=3, h=4)
        s.box(x - 1.5, -4.5, z + 4, 3, 6, 4, '#F2C230')
    crystal(s, -2, 6, z)
    qfp(s, 8, -1, z, 10, 'STM32', txt=2)
    s.box(19, 4, z, 4, 4, 2, SILVER)
    s.cyl('z', (21, 6, z + 2), 1.2, 1, '#333')


def _breadboard(s, L, W):
    x0, y0 = -L / 2, -W / 2
    s.box(x0, y0, 0, L, W, 7, '#F4F4F2', top='#FBFBFA')
    z = 7
    s.poly([(x0 + 1, -1, z), (x0 + L - 1, -1, z), (x0 + L - 1, 1, z), (x0 + 1, 1, z)], '#D5D5D2', stroke=None)
    dash = '0.9 1.27'
    if W > 40:
        s.seg((x0 + 2, y0 + 1.6, z), (x0 + L - 2, y0 + 1.6, z), '#E53935', w=.6)
        s.seg((x0 + 2, y0 + 8.4, z), (x0 + L - 2, y0 + 8.4, z), '#1E88E5', w=.6)
        s.seg((x0 + 2, -y0 - 8.4, z), (x0 + L - 2, -y0 - 8.4, z), '#E53935', w=.6)
        s.seg((x0 + 2, -y0 - 1.6, z), (x0 + L - 2, -y0 - 1.6, z), '#1E88E5', w=.6)
        holes_grid(s, x0 + 4, x0 + L - 4, (y0 + 3.5, y0 + 6.5, -y0 - 6.5, -y0 - 3.5), z, dash=dash)
        inner = W / 2 - 11
    else:
        inner = W / 2 - 2.5
    step = (inner - 2.5) / 4
    rows = [-(2.5 + i * step) for i in range(5)] + [2.5 + i * step for i in range(5)]
    holes_grid(s, x0 + 3, x0 + L - 3, rows, z, dash=dash)
    s.wire((-10, rows[4], z), (-10, rows[4] - 4, z + 14), (4, rows[3] + 2, z + 14), (4, rows[2], z), '#E53935', 1.4)
    s.wire((6, rows[9], z), (6, rows[9] + 2, z + 10), (16, rows[7], z + 10), (16, rows[6], z), '#2B2B2B', 1.4)
    for x in (-18, -14):
        s.seg((x, rows[1], z), (x, rows[1], z + 8), LEG, w=1, outline=True)
    s.cyl('z', (-16, rows[1], z + 8), 3, 4, '#E53935', opacity=.9, cap=False)
    s.dome((-16, rows[1], z + 12), 3, '#E53935', opacity=.9)


variant(CARTES, 'plaque-essai', "Plaque d'essai (breadboard)", _breadboard, 82, 55)
variant(CARTES, 'plaque-essai-demi', "Demi-plaque d'essai", _breadboard, 56, 34)


@icone(CARTES, 'plaque-pastilles', 'Plaque à pastilles')
def _(s):
    s.box(-35, -25, 0, 70, 50, 2.5, '#C49A5A', top='#D6B07A')
    holes_grid(s, -32, 32, [-22 + i * 3.4 for i in range(14)], 2.5, col='#B8732E', w=1.1, dash='1 1.4')


@icone(CARTES, 'circuit-imprime', 'Circuit imprimé (PCB)')
def _(s):
    z = board(s, -35, -25, 0, 70, 50, PCB_GREEN)
    gc = '#D9B54A'
    for path in ([(-28, -16), (-10, -16), (-4, -10), (-4, 4)], [(-28, -10), (-16, -10), (-16, 14), (10, 14)],
                 [(10, -18), (24, -18), (24, 0)], [(4, 8), (20, 8), (26, 14)], [(-24, 18), (-8, 18)]):
        s.polyline([(x, y, z) for x, y in path], gc, w=1.4)
        for x, y in (path[0], path[-1]):
            s.ell('z', (x, y, z), 1.8, gc, stroke=None, n=14)
            s.ell('z', (x, y, z), .7, '#1C3D2A', stroke=None, n=10)
    for i in range(4):
        s.box(-1 + i * 3, -6, z, 1.6, 3, .4, gc, stroke=None)
        s.box(-1 + i * 3, 4, z, 1.6, 3, .4, gc, stroke=None)
    s.text('z', (22, -8, z), 'REV A', 3.5, '#FFFFFF')


@icone(CARTES, 'carte-fpga', 'Carte FPGA')
def _(s):
    z = board(s, -40, -27, 0, 80, 54, PCB_PURPLE)
    items = [
        (-50, lambda: header_f(s, -30, -24, z, 18, pitch=3.4, h=6)),
        (-14, lambda: can(s, -8, -6, z, 22, 22, 'FPGA', h=2.4, col='#3A3A3A', tcol='#DDDDDD', txt=5)),
        (-24, lambda: s.box(-40, -6, z, 7, 9, 3.5, SILVER)),
        (14, lambda: s.box(12, -10, z, 8, 6, 1.2, '#262626')),
    ]
    for i in range(8):
        items.append((i * 3 + 6, lambda i=i: led_smd(s, -16 + i * 4, 16, z, '#43A047')))
    for i in range(4):
        items.append((i * 5 + 30, lambda i=i: (s.box(18 + i * 5, 14, z, 3.5, 3.5, 2, SILVER),
                                               s.cyl('z', (19.75 + i * 5, 15.75, z + 2), 1.1, 1, '#333'))))
    by_depth(items)


# =============================================================================
# MODULES
# =============================================================================

def _mod(s, L, W, col, pins=None, z0=0, holes=True):
    """Carte de module ; pins=n ajoute une barrette mâle couchée côté -x."""
    z = board(s, -L / 2, -W / 2, z0, L, W, col, holes=holes)
    if pins:
        header_m(s, -L / 2 + 3, -(pins - 1) * 1.5, z, pins, axis='y', pitch=3, h=5)
    return z


@icone(MODULES, 'module-relais', 'Module relais 1 canal')
def _(s):
    z = _mod(s, 50, 26, PCB_BLUE, pins=3)
    led_smd(s, -12, 8, z)
    smd(s, -12, -6, z)
    relay_box(s, 2, 0, z, 20, 16, 16)
    terminal(s, 15, -9, z, 3, axis='y', col=TERM_BLUE, pitch=6, open_side='x')


@icone(MODULES, 'module-relais-4', 'Module relais 4 canaux')
def _(s):
    z = board(s, -38, -27, 0, 76, 54, PCB_BLUE)
    header_m(s, -34, -8, z, 6, axis='y', pitch=3, h=5)
    for i in range(4):
        x = -24 + i * 17
        led_smd(s, x + 2, -20, z)
        relay_box(s, x + 7, -4, z, 15, 18, 15)
    for i in range(4):
        terminal(s, -26 + i * 17, 13, z, 2, axis='x', col=TERM_BLUE, pitch=6)


@icone(MODULES, 'driver-l298n', 'Driver moteur L298N')
def _(s):
    z = board(s, -24, -24, 0, 48, 48, PCB_RED)
    terminal(s, -22, -20, z, 2, axis='y', col=TERM_BLUE, open_side='x')
    heatsink(s, -6, -22, z, 20, 18, 22, fins=5, col='#2B2B2B', axis='x')
    ecap(s, -14, 6, z, 4, 8)
    ecap(s, -4, 6, z, 4, 8)
    header_m(s, 6, 18, z, 6, pitch=3, h=5)
    terminal(s, -12, 15, z, 3, axis='x', col=TERM_BLUE)
    terminal(s, 15, -4, z, 2, axis='y', col=TERM_BLUE, open_side='x')
    s.text('z', (6, 6, z), 'L298N', 4, '#FFFFFF')


@icone(MODULES, 'driver-pas-a-pas', 'Driver pas-à-pas A4988', mag=1.4)
def _(s):
    z0 = 6
    for y in (-8, 8):
        pins_below(s, -12, y, z0, 8, pitch=3.4, length=6)
    z = board(s, -15, -10, z0, 30, 20, '#2E7D4F', holes=False)
    heatsink(s, -6, -6, z, 12, 12, 9, fins=5, col='#D0D5DA', axis='x')
    trimpot(s, 9, -4, z)
    smd(s, 9, 6, z)


@icone(MODULES, 'convertisseur-buck', 'Convertisseur abaisseur (buck)')
def _(s):
    z = board(s, -30, -15, 0, 60, 30, PCB_BLUE)
    s.text('z', (-26, -8, z), 'IN+', 2.6, '#FFFFFF')
    s.text('z', (26, -8, z), 'OUT+', 2.6, '#FFFFFF')
    ecap(s, -18, 4, z, 5, 12)
    s.cyl('z', (-3, -3, z), 8, 9, '#2B2B2B', capcol='#3E3E3E')
    s.text('z', (-3, -3, z + 9), '330', 3, '#DDDDDD')
    s.box(8, 2, z, 8, 8, 3, '#262626')
    trimpot(s, 12, -8, z)
    ecap(s, 20, 6, z, 5, 12)


@icone(MODULES, 'convertisseur-boost', 'Convertisseur élévateur (boost)')
def _(s):
    z = board(s, -30, -15, 0, 60, 30, PCB_BLUE)
    ecap(s, -20, 5, z, 4, 10)
    s.box(-12, -12, z, 14, 14, 7, '#3A3A3A', top='#4E4E4E')
    s.text('z', (-5, -5, z + 7), '470', 3, '#DDDDDD')
    s.box(6, 2, z, 8, 8, 3, '#262626')
    s.text('z', (10, 6, z + 3), 'XL6009', 1.8, '#CCCCCC')
    trimpot(s, 12, -8, z)
    ecap(s, 21, 6, z, 4, 10)


@icone(MODULES, 'chargeur-tp4056', 'Chargeur Li-ion TP4056', mag=1.4)
def _(s):
    z = board(s, -15, -10, 0, 30, 20, PCB_BLUE, holes=False)
    for x, y in ((12, -7), (12, 7), (-12, -7), (-12, 7)):
        s.ell('z', (x, y, z), 1.6, GOLD, stroke=None, n=14)
    s.box(-18, -4, z, 6, 8, 3, SILVER)
    s.box(-4, -3, z, 7, 6, 1.4, '#262626')
    s.text('z', (-.5, 0, z + 1.4), 'TP4056', 1.4, '#CCCCCC')
    led_smd(s, 6, -5, z)
    led_smd(s, 6, 5, z, '#1E88E5')


@icone(MODULES, 'bms', 'Carte BMS (protection batterie)')
def _(s):
    z = board(s, -30, -16, 0, 60, 32, PCB_GREEN, holes=False)
    for i, lab in enumerate(('B-', 'B1', 'B2', 'B+')):
        s.box(-28, -14 + i * 8, z, 5, 5, .6, GOLD, stroke=None)
        s.text('z', (-22, -11.5 + i * 8, z), lab, 2.4, '#FFFFFF')
    for i in range(4):
        s.box(-10 + i * 8, -10, z, 6, 6, 1.6, '#262626')
    s.box(-6, 4, z, 10, 8, 1.6, '#262626')
    for lab, y in (('P+', -10), ('P-', 8)):
        s.box(23, y - 2, z, 5, 6, .6, GOLD, stroke=None)
        s.text('z', (19, y + 1, z), lab, 2.6, '#FFFFFF')
    s.text('z', (8, 12, z), 'BMS 3S 20A', 3, '#FFFFFF')


@icone(MODULES, 'module-mosfet', 'Module MOSFET', mag=1.2)
def _(s):
    z = _mod(s, 40, 26, PCB_RED, pins=3)
    terminal(s, -10, -11, z, 2, axis='x', col=TERM_GREEN)
    terminal(s, 6, -11, z, 2, axis='x', col=TERM_GREEN)
    s.box(-6, 4, z, 14, 2.2, 16, SILVER)
    s.box(-6, 6.2, z, 14, 5, 10, '#2A2A2A')
    s.text('y', (1, 11.2, z + 6), 'IRF520', 2.6, '#EDEDED')


@icone(MODULES, 'module-rtc', 'Module horloge RTC (DS3231)', mag=1.2)
def _(s):
    z = _mod(s, 40, 26, PCB_BLUE, pins=6)
    s.box(-8, -8, z, 9, 7, 1.6, '#262626')
    s.text('z', (-3.5, -4.5, z + 1.6), 'DS3231', 1.6, '#CCCCCC')
    s.cyl('z', (8, 3, z), 9.5, 3.2, SILVER, capcol='#D9DEE3')
    s.text('z', (8, 3, z + 3.2), 'CR2032', 2.6, '#555555')


@icone(MODULES, 'lecteur-sd', 'Lecteur de carte SD', mag=1.2)
def _(s):
    z = _mod(s, 42, 26, PCB_BLUE, pins=6)
    s.box(-6, -9, z, 22, 18, 3, SILVER)
    s.box(12, -6, z + 1, 12, 12, 1.4, '#2B4C9B', top='#3C63B8')
    s.text('z', (18, 0, z + 2.4), 'SD', 3.5, '#FFFFFF')
    s.box(-15, -4, z, 6, 8, 1.4, '#262626')


@icone(MODULES, 'module-lora', 'Module LoRa', mag=1.3)
def _(s):
    z = _mod(s, 34, 26, PCB_BLUE, pins=6)
    can(s, 2, 0, z, 18, 16, 'LoRa', txt=3.6)
    pts = []
    for i in range(30):
        a = i * 0.8
        pts.append((14 + math.cos(a) * 1.5, math.sin(a) * 1.5, z + 1 + i * .75))
    s.polyline(pts, GOLD, w=1.1, outline=True)


@icone(MODULES, 'module-nrf24', 'Module radio nRF24L01', mag=1.3)
def _(s):
    z0 = 6
    for y in (-2, 2):
        pins_below(s, -14, y, z0, 4, pitch=3, length=6)
    z = board(s, -17, -8, z0, 34, 16, PCB_GREEN, holes=False)
    s.box(-8, -3, z, 6, 6, 1.4, '#262626')
    crystal(s, 1, 0, z)
    pts = [(9, -6, z), (9, 6, z), (11, 6, z), (11, -6, z), (13, -6, z), (13, 6, z), (15, 6, z), (15, -6, z)]
    s.polyline(pts, GOLD, w=.9)


@icone(MODULES, 'module-bluetooth', 'Module Bluetooth HC-05', mag=1.3)
def _(s):
    z = _mod(s, 40, 18, PCB_BLUE, pins=6)
    s.box(-8, -7, z, 24, 14, 1.4, '#2E7D4F')
    s.box(-4, -4, z + 1.4, 7, 7, 1.2, '#262626')
    s.polyline([(10, -5, z + 1.4), (10, 5, z + 1.4), (12, 5, z + 1.4), (12, -5, z + 1.4), (14, -5, z + 1.4), (14, 5, z + 1.4)],
               GOLD, w=.8)
    s.text('z', (-12, 0, z), 'HC-05', 2.4, '#FFFFFF')


@icone(MODULES, 'module-gsm', 'Module GSM SIM800L', mag=1.3)
def _(s):
    z = _mod(s, 30, 26, PCB_RED, pins=5)
    s.box(-8, -11, z, 15, 15, 2.4, SILVER)
    s.text('z', (-.5, -3.5, z + 2.4), 'SIM', 3.5, '#555555')
    s.box(-6, 6, z, 8, 6, 1.4, '#262626')
    pts = []
    for i in range(28):
        a = i * .8
        pts.append((11 + math.cos(a) * 1.5, 8 + math.sin(a) * 1.5, z + 1 + i * .7))
    s.polyline(pts, GOLD, w=1.1, outline=True)


@icone(MODULES, 'module-gps', 'Module GPS', mag=1.2)
def _(s):
    z = _mod(s, 40, 30, PCB_BLUE, pins=4)
    s.box(-6, -12, z, 26, 24, 2, '#E9DFC6')
    s.cbox(7, 0, z + 2, 22, 20, 2.5, '#D9C9A3', top='#E8DDBE')
    s.ell('z', (7, 0, z + 4.5), 2.2, SILVER, n=16)
    s.cyl('z', (-12, 9, z), 2.5, 1.6, '#D9D9D9')


@icone(MODULES, 'module-ethernet', 'Module Ethernet', mag=1.2)
def _(s):
    z = _mod(s, 50, 28, PCB_BLUE, pins=5)
    s.box(-12, -5, z, 8, 8, 1.6, '#262626')
    crystal(s, -6, 8, z)
    s.box(4, -11, z, 22, 22, 15, SILVER)
    s.poly([(26, -6, z + 3), (26, 6, z + 3), (26, 6, z + 11), (26, -6, z + 11)], '#2B2B2B')
    for y, c in ((-8.5, '#43A047'), (8.5, '#FFB300')):
        s.poly([(26, y - 1.5, z + 12), (26, y + 1.5, z + 12), (26, y + 1.5, z + 14), (26, y - 1.5, z + 14)], c, stroke=None)


@icone(MODULES, 'module-can', 'Module bus CAN', mag=1.2)
def _(s):
    z = _mod(s, 44, 28, PCB_BLUE, pins=7)
    s.box(-12, -8, z, 12, 7, 1.6, '#262626')
    s.text('z', (-6, -4.5, z + 1.6), 'MCP2515', 1.6, '#CCCCCC')
    s.box(-12, 3, z, 10, 7, 1.6, '#262626')
    crystal(s, 4, -6, z)
    terminal(s, 13, -8, z, 2, axis='y', col=TERM_BLUE, open_side='x')


@icone(MODULES, 'convertisseur-niveaux', 'Convertisseur de niveaux logiques', mag=1.5)
def _(s):
    z = board(s, -12, -10, 0, 24, 20, '#C0392B', holes=False)
    header_m(s, -9, -7.5, z, 6, axis='y', pitch=3, h=4)
    header_m(s, 9, -7.5, z, 6, axis='y', pitch=3, h=4)
    for i in range(4):
        s.box(-3.5, -7 + i * 4, z, 3, 2.4, 1.2, '#262626', sw=.3)
        smd(s, 2.5, -6 + i * 4, z)
    s.text('z', (0, 8.5, z), 'LV  HV', 2, '#FFFFFF')


@icone(MODULES, 'module-adc', 'Convertisseur analogique-numérique', mag=1.4)
def _(s):
    z = board(s, -14, -10, 0, 28, 20, PCB_PURPLE, holes=False)
    header_m(s, -11, -7.5, z, 6, axis='y', pitch=3, h=4)
    s.box(-2, -4, z, 8, 8, 1.4, '#262626')
    s.text('z', (2, 0, z + 1.4), 'ADS1115', 1.4, '#CCCCCC')
    smd(s, 9, -5, z)
    smd(s, 9, 4, z)


@icone(MODULES, 'multiplexeur', 'Multiplexeur analogique', mag=1.2)
def _(s):
    z = board(s, -20, -14, 0, 40, 28, PCB_RED, holes=False)
    header_m(s, -17, -10.5, z, 8, axis='y', pitch=3, h=4)
    header_m(s, -10, 11.5, z, 9, axis='x', pitch=3, h=4)
    s.box(-4, -8, z, 18, 10, 1.6, '#262626')
    s.text('z', (5, -3, z + 1.6), 'CD74HC4067', 1.8, '#CCCCCC')


@icone(MODULES, 'ampli-audio', 'Amplificateur audio', mag=1.3)
def _(s):
    z = board(s, -18, -13, 0, 36, 26, PCB_GREEN, holes=False)
    terminal(s, -16, -6, z, 2, axis='y', col=TERM_GREEN, open_side='x')
    s.box(-4, -5, z, 8, 7, 1.4, '#262626')
    s.text('z', (0, -1.5, z + 1.4), 'PAM8403', 1.4, '#CCCCCC')
    ecap(s, -2, 8, z, 3, 6)
    terminal(s, 8, -12, z, 2, axis='y', col=TERM_GREEN, open_side='x')
    terminal(s, 8, 1, z, 2, axis='y', col=TERM_GREEN, open_side='x')


@icone(MODULES, 'lecteur-mp3', 'Lecteur MP3 (DFPlayer)', mag=1.5)
def _(s):
    z0 = 6
    for y in (-8, 8):
        pins_below(s, -10.5, y, z0, 8, pitch=3, length=6)
    z = board(s, -12, -10, z0, 24, 20, PCB_RED, holes=False)
    s.box(-11, -8, z, 16, 16, 2, SILVER)
    s.box(-4, -6, z + 1, 10, 12, 1.4, '#2B4C9B')
    s.box(6, -3, z, 5, 6, 1.4, '#262626')


@icone(MODULES, 'passerelle-lora', 'Passerelle LoRaWAN', mag=.95)
def _(s):
    s.box(-24, -18, 0, 48, 36, 22, '#ECEFF1')
    s.poly([(-24, 18, 6), (24, 18, 6), (24, 18, 7), (-24, 18, 7)], '#B0BEC5', stroke=None)
    for i, c in enumerate(('#43A047', '#43A047', '#FFB300', '#1E88E5')):
        s.ell('y', (-14 + i * 5, 18, 15), 1.3, c, stroke=None, n=12)
    s.text('y', (8, 18, 15), 'LoRaWAN', 4.5, '#455A64')
    for x in (-14, 14):
        s.cyl('z', (x, -10, 22), 2.6, 4, GOLD)
        s.cyl('z', (x, -10, 26), 1.8, 32, '#2B2B2B', capcol='#3A3A3A')


# =============================================================================
# CAPTEURS
# =============================================================================

@icone(CAPTEURS, 'dht22', 'Capteur température/humidité (DHT22)', mag=1.3)
def _(s):
    legs_down(s, (-6, -2, 2, 6), 0, 6)
    s.box(-12, -4, 6, 24, 8, 32, WHITE)
    for row in range(5):
        for col in range(4):
            x0, z0 = -9 + col * 5, 14 + row * 5
            s.poly([(x0, 4, z0), (x0 + 3, 4, z0), (x0 + 3, 4, z0 + 3), (x0, 4, z0 + 3)], '#2B2B2B', stroke=None)
    s.text('y', (0, 4, 10), 'DHT22', 3.4, '#555555')


@icone(CAPTEURS, 'dht11', 'Capteur température/humidité (DHT11)', mag=1.4)
def _(s):
    legs_down(s, (-5, -1.5, 1.5, 5), 0, 6)
    s.box(-9, -4, 6, 18, 8, 22, '#2F80D6')
    for row in range(4):
        for col in range(3):
            x0, z0 = -6.5 + col * 5, 10 + row * 4.5
            s.poly([(x0, 4, z0), (x0 + 3, 4, z0), (x0 + 3, 4, z0 + 2.6), (x0, 4, z0 + 2.6)], '#13457E', stroke=None)


@icone(CAPTEURS, 'sonde-ds18b20', 'Sonde de température étanche', mag=1.2)
def _(s):
    s.wire((-6, 0, 4), (-22, 0, 4), (-26, 16, 4), (-38, 22, 2), '#1E1E1E', 3)
    s.cyl('x', (-6, 0, 4), 4, 34, '#C9CED4', capcol='#B0B6BD')
    s.cyl('x', (-10, 0, 4), 4.6, 5, '#1E1E1E', cap=False)


@icone(CAPTEURS, 'capteur-bme280', 'Capteur de pression (BME280)', mag=1.6)
def _(s):
    z = board(s, -10, -8, 0, 20, 16, PCB_PURPLE, holes=False)
    header_m(s, -7.5, -6, z, 5, axis='y', pitch=3, h=4)
    s.cbox(3, 0, z, 4, 4, 1.4, SILVER)
    s.ell('z', (3, 0, z + 1.4), .6, '#333', stroke=None, n=10)
    smd(s, 7, -5, z)
    smd(s, 7, 5, z)


@icone(CAPTEURS, 'capteur-ultrason', 'Capteur à ultrasons (HC-SR04)', mag=1.1)
def _(s):
    s.box(-24, -1.5, 0, 48, 3, 24, PCB_BLUE)
    for x in (-6, -2, 2, 6):
        s.seg((x, 1.5, 0), (x, 6, 0), GOLD, w=1.1)
    crystal(s, 0, 2, 17)
    for x in (-13, 13):
        s.cyl('y', (x, 1.5, 13), 9, 12, SILVER, capcol='#2E2E2E')
        s.ring('y', (x, 13.5, 13), 9, 6.5, '#BFC5CB')
        for dz in (-4, -1.5, 1, 3.5):
            s.seg((x - 5, 13.6, 13 + dz), (x + 5, 13.6, 13 + dz), '#555555', w=.5)


@icone(CAPTEURS, 'capteur-pir', 'Détecteur de mouvement (PIR)', mag=1.2)
def _(s):
    z = board(s, -16, -16, 0, 32, 32, PCB_GREEN)
    s.dome((0, 0, z), 14, '#F5F5F5', squash=.9)
    for a in range(0, 360, 45):
        r = math.radians(a)
        s.polyline([(math.cos(r) * 13.8 * math.cos(math.radians(t)), math.sin(r) * 13.8 * math.cos(math.radians(t)),
                     z + 14 * .9 * math.sin(math.radians(t))) for t in range(0, 91, 15)], '#D0D0D0', w=.5)


@icone(CAPTEURS, 'capteur-gaz', 'Capteur de gaz (MQ-2)', mag=1.3)
def _(s):
    z = _mod(s, 32, 22, PCB_BLUE, pins=4)
    s.cyl('z', (4, 0, z), 9, 3, '#D9C7A2')
    s.cyl('z', (4, 0, z + 3), 8, 12, '#B9C0C7', capcol='#9AA2AB')
    for k in range(-40, 140, 14):
        a = math.radians(k)
        s.seg((4 + 8 * math.cos(a), 8 * math.sin(a), z + 4), (4 + 8 * math.cos(a), 8 * math.sin(a), z + 14), '#8A939C', w=.5)
    s.ell('z', (4, 0, z + 15), 5, '#7F8790', stroke=None)


@icone(CAPTEURS, 'capteur-humidite-sol', "Capteur d'humidité du sol", mag=1.1)
def _(s):
    s.box(-34, -10, 0, 26, 20, 2.5, PCB_RED)
    s.box(-8, -10, 0, 40, 7, 2.5, PCB_RED)
    s.box(-8, 3, 0, 40, 7, 2.5, PCB_RED)
    s.box(-6, -8, 2.5, 36, 3, .4, GOLD, stroke=None)
    s.box(-6, 5, 2.5, 36, 3, .4, GOLD, stroke=None)
    header_m(s, -31, -3, 2.5, 3, axis='y', pitch=3, h=4)
    s.text('z', (-20, 0, 2.5), 'SOIL', 3, '#FFFFFF')


@icone(CAPTEURS, 'accelerometre', 'Accéléromètre / gyroscope (MPU6050)', mag=1.5)
def _(s):
    z = board(s, -11, -9, 0, 22, 18, PCB_BLUE)
    header_m(s, -8.5, -7.5, z, 6, axis='y', pitch=3, h=4)
    s.cbox(3, 0, z, 5, 5, 1.2, '#262626')
    for dx, dy, lab in ((6, -6, 'X'), (-1, 6, 'Y')):
        s.text('z', (dx + 2, dy, z), lab, 2.4, '#FFFFFF')
    s.seg((3, 0, z), (9, 0, z), '#FFFFFF', w=.6)
    s.seg((3, 0, z), (3, 6, z), '#FFFFFF', w=.6)


@icone(CAPTEURS, 'capteur-courant', 'Capteur de courant (ACS712)', mag=1.3)
def _(s):
    z = _mod(s, 32, 18, PCB_RED, pins=3)
    s.box(-6, -3, z, 7, 6, 1.6, '#262626')
    terminal(s, 6, -6, z, 2, axis='y', col=TERM_BLUE, open_side='x')
    s.text('z', (-2.5, 6, z), 'ACS712', 2.2, '#FFFFFF')


@icone(CAPTEURS, 'pince-ct', 'Capteur de courant à pince (TC)', mag=1.1)
def _(s):
    s.wire((10, 8, 3), (20, 16, 3), (26, 20, 2), (34, 24, 1), '#1E1E1E', 2.4)
    s.cyl('y', (0, -5, 18), 18, 10, '#2B2B2B', cap=False)
    s.ring('y', (0, 5, 18), 18, 9, '#3B3B3B')
    s.box(-4, 4.5, 34, 8, 1, 3, '#E0E0E0', stroke=None)
    s.text('y', (0, 5, 30), '100A', 3.4, '#E0E0E0')
    s.box(6, -6, 0, 10, 12, 6, '#2B2B2B')


@icone(CAPTEURS, 'cellule-charge', 'Cellule de charge + HX711', mag=1.1)
def _(s):
    s.box(-34, -6, 0, 48, 12, 12, '#C9CED4')
    for x in (-27, -20):
        s.ell('z', (x, 0, 12), 2.2, '#5A5A5A', n=16)
    s.ell('y', (-10, 6, 6), 3.5, '#8A9099')
    s.box(-12, 6, 4, 4, .3, 4, '#F2C230', stroke=None)
    for x in (4, 10):
        s.ell('z', (x, 0, 12), 2.2, '#5A5A5A', n=16)
    for i, c in enumerate(('#E53935', '#1E1E1E', '#43A047', '#F5F5F5')):
        s.wire((-14, 2 + i, 8), (-14, 14 + i, 8), (8, 20, 4), (16, 18 + i, 2.5), c, 1)
    z = board(s, 14, 12, 0, 20, 14, PCB_GREEN, holes=False)
    s.cbox(25, 19, z, 6, 5, 1.2, '#262626')


@icone(CAPTEURS, 'debitmetre', 'Débitmètre (capteur de débit)', mag=1.2)
def _(s):
    s.cyl('x', (-30, 0, 10), 5, 10, '#2B2B2B')
    s.cyl('x', (-20, 0, 10), 10, 40, '#3A3A3A', capcol='#2B2B2B')
    s.cbox(0, 0, 18, 14, 12, 6, '#2B2B2B')
    s.ell('z', (0, 0, 24), 4.5, '#5BA4E6')
    s.cyl('x', (20, 0, 10), 5, 10, '#2B2B2B')
    s.wire((0, 6, 22), (0, 14, 26), (10, 22, 18), (14, 26, 2), '#E53935', 1.4)


@icone(CAPTEURS, 'encodeur-rotatif', 'Encodeur rotatif', mag=1.3)
def _(s):
    z = _mod(s, 30, 24, PCB_BLUE, pins=5)
    s.cbox(3, 0, z, 14, 14, 6, SILVER)
    s.cyl('z', (3, 0, z + 6), 4, 4, '#C9A227')
    s.cyl('z', (3, 0, z + 10), 3, 12, '#D8DCE0')
    for k in range(0, 360, 30):
        a = math.radians(k)
        if math.cos(a) + math.sin(a) > -0.3:
            s.seg((3 + 3 * math.cos(a), 3 * math.sin(a), z + 13), (3 + 3 * math.cos(a), 3 * math.sin(a), z + 22), '#9AA3AD', w=.4)


@icone(CAPTEURS, 'joystick', 'Joystick analogique', mag=1.2)
def _(s):
    z = _mod(s, 34, 26, PCB_BLUE, pins=5)
    s.cbox(3, 0, z, 18, 18, 7, '#2B2B2B')
    s.dome((3, 0, z + 7), 7, '#3A3A3A', squash=.6, hi=False)
    s.cyl('z', (3, 0, z + 10), 1.8, 10, '#9AA3AD')
    s.cyl('z', (3, 0, z + 18), 7, 4, '#2B2B2B', capcol='#444')


@icone(CAPTEURS, 'bouton-poussoir', 'Bouton poussoir', mag=1.5)
def _(s):
    for x in (-6, 6):
        legs_down(s, (x,), -6, 2, -2)
        legs_down(s, (x,), 6, 2, -2)
    s.cbox(0, 0, 2, 16, 16, 5, SILVER)
    s.cbox(0, 0, 7, 12, 12, 2, '#2B2B2B')
    s.cyl('z', (0, 0, 9), 4.5, 4, '#2B2B2B', capcol='#444')


@icone(CAPTEURS, 'interrupteur-bascule', 'Interrupteur à bascule', mag=1.3)
def _(s):
    legs_down(s, (-5, 0, 5), 0, 5)
    s.cbox(0, 0, 5, 16, 12, 14, '#2B2B2B')
    hexa = [(7 * math.cos(math.radians(a)), 7 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
    s.prism(hexa, 19, 3, SILVER)
    s.cyl('z', (0, 0, 22), 4.5, 6, '#C9CED4')
    s.seg((0, 0, 28), (5, -5, 40), '#D8DCE0', w=3, outline=True)


@icone(CAPTEURS, 'interrupteur-dip', 'Interrupteur DIP', mag=1.5)
def _(s):
    for i in range(4):
        s.seg((-6 + i * 4, 6, 3), (-6 + i * 4, 6, -1), LEG, w=1, outline=True)
    s.cbox(0, 0, 2, 18, 12, 6, '#D32F2F')
    for i in range(4):
        x = -6 + i * 4
        s.poly([(x - 1.2, -4, 8), (x + 1.2, -4, 8), (x + 1.2, 4, 8), (x - 1.2, 4, 8)], '#5A1010', stroke=None)
        s.cbox(x, -1.5 if i % 2 == 0 else 1.5, 8, 2.2, 3, 1.6, WHITE, sw=.3)
    s.text('z', (0, 5.2, 8), 'ON', 1.8, '#FFFFFF')


@icone(CAPTEURS, 'clavier-matriciel', 'Clavier matriciel 4×4')
def _(s):
    s.box(-30, -34, 0, 60, 58, 1.5, '#1E1E1E', top='#262626')
    keys = ['1', '2', '3', 'A', '4', '5', '6', 'B', '7', '8', '9', 'C', '*', '0', '#', 'D']
    for i, k in enumerate(keys):
        r, c = divmod(i, 4)
        x, y = -21 + c * 14, -24 + r * 13
        col = '#E53935' if c == 3 else ('#1E88E5' if k in '*#' else '#F5F5F5')
        s.cbox(x, y, 1.5, 10, 9, 2, col)
        s.text('z', (x, y, 3.5), k, 4.5, '#FFFFFF' if col != '#F5F5F5' else '#333333')
    s.box(-8, 24, 0, 16, 10, .8, '#B0B0B0')


@icone(CAPTEURS, 'capteur-obstacle-ir', "Capteur d'obstacle infrarouge", mag=1.3)
def _(s):
    z = _mod(s, 34, 16, PCB_BLUE, pins=3)
    trimpot(s, -4, -2, z)
    for y, c in ((-4, '#E8F1FA'), (4, '#262626')):
        s.seg((10, y, z), (16, y, z + 2), LEG, w=1)
        s.cyl('x', (16, y, z + 2.5), 2.5, 6, c, opacity=.9)
    led_smd(s, 4, 5, z, '#43A047')


@icone(CAPTEURS, 'camera', 'Module caméra', mag=1.4)
def _(s):
    z = board(s, -13, -13, 0, 26, 26, PCB_GREEN)
    s.box(-4, 9, z, 8, 3, 1.6, '#C9A227')
    s.cbox(0, -1, z, 12, 12, 4, '#2B2B2B')
    s.cyl('z', (0, -1, z + 4), 4.6, 4, '#1E1E1E')
    s.ell('z', (0, -1, z + 8), 3, '#2C3E6B')
    s.ell('z', (-.8, -1.8, z + 8), .9, '#9FB4E0', stroke=None, n=10)


@icone(CAPTEURS, 'microphone', 'Module microphone', mag=1.3)
def _(s):
    z = _mod(s, 32, 16, PCB_BLUE, pins=4)
    trimpot(s, -2, -1, z)
    s.cyl('x', (9, 0, z + 5), 5, 6, SILVER, capcol='#2B2B2B')
    s.ring('x', (15, 0, z + 5), 5, 3.5, '#9AA3AD')


@icone(CAPTEURS, 'fin-de-course', 'Interrupteur de fin de course', mag=1.4)
def _(s):
    legs_down(s, (-6, 0, 6), 0, 3)
    s.cbox(0, 0, 3, 20, 7, 11, '#2B2B2B')
    s.polyline([(-8, 0, 14.5), (8, 0, 20)], SILVER, w=1.6, outline=True)
    s.cyl('y', (8, -1.5, 22), 2.2, 3, '#E0E0E0')
    s.cbox(-2, 0, 14, 3, 3, 1.5, '#D32F2F', sw=.3)


@icone(CAPTEURS, 'lecteur-rfid', 'Lecteur RFID', mag=1.0)
def _(s):
    z = board(s, -32, -22, 0, 64, 44, PCB_BLUE)
    for i in range(4):
        d = 2 + i * 2.2
        s.polyline([(-6 + d, -20 + d, z), (30 - d, -20 + d, z), (30 - d, 20 - d, z), (-6 + d, 20 - d, z), (-6 + d, -18 + d, z)],
                   GOLD, w=.6, track=False)
    header_m(s, -28, -10, z, 8, axis='y', pitch=3, h=4)
    s.box(-20, -6, z, 10, 10, 1.4, '#262626')
    s.text('z', (-15, -1, z + 1.4), 'RC522', 1.8, '#CCCCCC')
    crystal(s, -15, 12, z)


@icone(CAPTEURS, 'badge-rfid', 'Badge RFID', mag=1.3)
def _(s):
    s.box(-30, -20, 0, 40, 26, 1.4, WHITE)
    s.text('z', (-10, -7, 1.4), 'RFID', 5, '#9E9E9E')
    pts = [(9 * math.cos(math.radians(a)), 9 * math.sin(math.radians(a))) for a in range(0, 360, 30)]
    s.prism([(x + 20, y + 16) for x, y in pts], 0, 4, '#1E88E5')
    s.ring('z', (25, 12, 4), 2.6, 1.4, SILVER)


@icone(CAPTEURS, 'capteur-flamme', 'Capteur de flamme', mag=1.3)
def _(s):
    z = _mod(s, 32, 16, PCB_BLUE, pins=4)
    trimpot(s, -3, -2, z)
    s.seg((9, 0, z), (13, 0, z + 2), LEG, w=1)
    s.cyl('x', (13, 0, z + 3), 3, 6, '#1E1E1E', opacity=.95)


@icone(CAPTEURS, 'thermocouple', 'Thermocouple + MAX6675', mag=1.2)
def _(s):
    z = board(s, -30, -10, 0, 24, 20, PCB_RED, holes=False)
    s.box(-24, -4, z, 8, 8, 1.4, '#262626')
    terminal(s, -14, -6, z, 2, axis='y', col=TERM_BLUE, open_side='x')
    s.wire((-6, -3, 6), (4, -3, 6), (4, 3, 4), (10, 3, 4), '#F2C230', 1.6)
    hexa = [(4 * math.cos(math.radians(a)), 4 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
    s.cyl('x', (10, 3, 4), 4, 6, SILVER)
    s.cyl('x', (16, 3, 4), 1.6, 18, '#C9CED4')


@icone(CAPTEURS, 'capteur-pluie', 'Capteur de pluie', mag=1.1)
def _(s):
    z = board(s, -26, -20, 0, 52, 40, PCB_RED)
    for i in range(7):
        y = -15 + i * 5
        s.seg((-20 + (3 if i % 2 else 0), y, z), (20 + (0 if i % 2 else -3), y, z), '#C0C6CC', w=1.6)
    s.seg((-20, -15, z), (-20, 15, z), '#C0C6CC', w=1.6)
    s.seg((20, -15, z), (20, 15, z), '#C0C6CC', w=1.6)


@icone(CAPTEURS, 'flotteur', 'Interrupteur à flotteur', mag=1.3)
def _(s):
    s.cyl('z', (0, 0, 0), 2.4, 40, '#B0B6BC')
    s.cyl('z', (0, 0, 2), 3.4, 2, '#90A4AE')
    s.cyl('z', (0, 0, 8), 9, 14, '#FDD835', capcol='#FFEB3B')
    hexa = [(6 * math.cos(math.radians(a)), 6 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
    s.prism(hexa, 32, 4, '#90A4AE')
    s.cyl('z', (0, 0, 36), 3, 4, '#B0B6BC')
    s.wire((0, 0, 40), (0, 0, 48), (-16, 10, 40), (-24, 18, 1), '#2B2B2B', 1.8)


@icone(CAPTEURS, 'capteur-co2', 'Capteur de CO₂', mag=1.3)
def _(s):
    s.box(-16, -10, 0, 32, 20, 2, PCB_GREEN)
    s.box(-14, -8, 2, 28, 16, 10, '#D4AF37', top='#E3C766')
    s.ell('z', (-4, 0, 12), 5, '#B89527')
    for dx in (-2, 0, 2):
        s.seg((-4 + dx, -4, 12), (-4 + dx, 4, 12), '#8A6E10', w=.4)
    s.text('z', (7, 0, 12), 'CO₂', 4, '#5A4500')


@icone(CAPTEURS, 'capteur-distance-laser', 'Capteur de distance laser (ToF)', mag=1.6)
def _(s):
    z = board(s, -10, -8, 0, 20, 16, PCB_PURPLE, holes=False)
    header_m(s, -7.5, -6, z, 5, axis='y', pitch=3, h=4)
    s.cbox(3, 0, z, 6, 4, 1.6, '#262626')
    s.ell('z', (2, -1, z + 1.6), .7, '#9C27B0', stroke=None, n=10)
    s.ell('z', (4, 1, z + 1.6), .7, '#9C27B0', stroke=None, n=10)


@icone(CAPTEURS, 'capteur-hall', 'Capteur à effet Hall', mag=1.4)
def _(s):
    z = _mod(s, 30, 16, PCB_BLUE, pins=3)
    led_smd(s, -2, 4, z)
    s.seg((9, 0, z), (12, 0, z + 2), LEG, w=1)
    s.cbox(15, 0, z + 1, 5, 4, 6, '#2B2B2B')


@icone(CAPTEURS, 'anemometre', 'Anémomètre', mag=.95)
def _(s):
    s.cast = .35
    s.cyl('z', (0, 0, 0), 8, 6, '#ECEFF1')
    s.cyl('z', (0, 0, 6), 2.5, 34, '#B0BEC5')
    s.cyl('z', (0, 0, 40), 4, 4, '#ECEFF1')
    for a in (90, 210, 330):
        r = math.radians(a)
        tip = (math.cos(r) * 22, math.sin(r) * 22, 42)
        s.seg((0, 0, 42), tip, '#90A4AE', w=1.4, outline=True)
        s.dome((tip[0], tip[1], tip[2] - 3), 5, '#ECEFF1', squash=1, hi=False)


# =============================================================================
# AFFICHAGE ET IHM
# =============================================================================

def _chars(s, x0, x1, ys, z, col, w=3.2, dash='1.7 .45'):
    for y in ys:
        s.seg((x0, y, z), (x1, y, z), col, w=w, cap='butt', dash=dash)


@icone(IHM, 'lcd-16x2', 'Écran LCD 16×2')
def _(s):
    z = board(s, -40, -18, 0, 80, 36, PCB_GREEN)
    header_m(s, -30, -15.5, z, 16, pitch=3, h=4)
    s.box(-34, -12, z, 68, 27, 6, '#1E1E1E')
    s.poly([(-30, -8, z + 6), (30, -8, z + 6), (30, 11, z + 6), (-30, 11, z + 6)], '#B5D334')
    _chars(s, -28, 28, (-3, 6), z + 6, '#2F4F0F')


@icone(IHM, 'lcd-20x4', 'Écran LCD 20×4', mag=.85)
def _(s):
    z = board(s, -48, -30, 0, 96, 60, PCB_GREEN)
    header_m(s, -38, -27.5, z, 16, pitch=3, h=4)
    s.box(-42, -22, z, 84, 46, 6, '#1E1E1E')
    s.poly([(-38, -18, z + 6), (38, -18, z + 6), (38, 20, z + 6), (-38, 20, z + 6)], '#2D6FE0')
    _chars(s, -36, 36, (-12, -3, 6, 15), z + 6, '#E8F1FF', w=3.4, dash='1.7 .5')


@icone(IHM, 'ecran-oled', 'Écran OLED', mag=1.4)
def _(s):
    z = board(s, -14, -14, 0, 28, 28, PCB_BLUE)
    header_m(s, -4.5, -12, z, 4, pitch=3, h=4)
    s.box(-13, -8, z, 26, 18, 1.2, '#111111')
    s.poly([(-11, -6, z + 1.2), (11, -6, z + 1.2), (11, 8, z + 1.2), (-11, 8, z + 1.2)], '#0A0A0A', stroke=None)
    s.text('z', (0, -2, z + 1.2), '23,5 °C', 4, '#5FE3FF')
    s.text('z', (0, 4, z + 1.2), 'HR 48 %', 3, '#5FE3FF')


@icone(IHM, 'ecran-tft', 'Écran TFT couleur', mag=1.1)
def _(s):
    z = board(s, -28, -22, 0, 56, 44, PCB_RED)
    header_m(s, -24, -12, z, 9, axis='y', pitch=3, h=4)
    s.box(-20, -18, z, 44, 36, 2.5, '#111111')
    from iso import P
    a, b = P(-17, -15, z + 2.5), P(21, 15, z + 2.5)
    g = s.grad(a, b, '#000000', [(0, '#29B6F6'), (.5, '#AB47BC'), (1, '#FF7043')])
    s.poly([(-17, -15, z + 2.5), (21, -15, z + 2.5), (21, 15, z + 2.5), (-17, 15, z + 2.5)], g, stroke=None)
    s.text('z', (2, 0, z + 2.5), 'TFT', 7, '#FFFFFF')


@icone(IHM, 'matrice-led', 'Matrice LED 8×8', mag=1.1)
def _(s):
    z = board(s, -22, -22, 0, 44, 44, PCB_RED, holes=False)
    s.box(-19, -19, z, 38, 38, 8, '#1E1E1E')
    ys = [-15.5 + i * 4.43 for i in range(8)]
    _chars(s, -17.5, 17.5, ys, z + 8, '#FF3B30', w=2.3, dash='2.2 .95')


@icone(IHM, 'ruban-led', 'Ruban LED adressable', mag=1.05)
def _(s):
    for i, c in enumerate(('#E53935', '#F5F5F5', '#2E7D32')):
        s.wire((-44, -2 + i * 2, 1), (-50, -2 + i * 2, 1), (-50, 6 + i * 2, 1), (-46, 14 + i * 3, 0), c, 1)
    s.box(-44, -6, 0, 88, 12, 1.2, '#F0F0F0')
    cols = ['#E53935', '#FB8C00', '#FDD835', '#43A047', '#1E88E5', '#3949AB', '#8E24AA', '#EC407A']
    for i, c in enumerate(cols):
        x = -38 + i * 10.8
        s.cbox(x, 0, 1.2, 6, 6, 1.8, WHITE, sw=.4)
        s.ell('z', (x, 0, 3), 2.2, c, stroke=None, n=16)
        smd(s, x + 5, -3, 1.2)


@icone(IHM, 'anneau-led', 'Anneau LED', mag=1.1)
def _(s):
    s.cyl('z', (0, 0, 0), 26, 2, '#1E1E1E', cap=False)
    s.ring('z', (0, 0, 2), 26, 17, '#262626')
    cols = ['#E53935', '#FB8C00', '#FDD835', '#7CB342', '#43A047', '#26A69A', '#1E88E5', '#3949AB', '#8E24AA', '#D81B60',
            '#F4511E', '#FFB300']
    pts = sorted(range(12), key=lambda i: math.cos(math.radians(i * 30)) + math.sin(math.radians(i * 30)))
    for i in pts:
        a = math.radians(i * 30)
        x, y = 21.5 * math.cos(a), 21.5 * math.sin(a)
        s.cbox(x, y, 2, 5, 5, 1.6, WHITE, sw=.4)
        s.ell('z', (x, y, 3.6), 1.8, cols[i], stroke=None, n=14)


@icone(IHM, 'buzzer', 'Buzzer', mag=1.5)
def _(s):
    legs_down(s, (-3, 3), 0, 3)
    s.cyl('z', (0, 0, 3), 12, 10, '#1E1E1E', capcol='#2B2B2B')
    s.ell('z', (0, 0, 13), 2.2, '#000000')
    s.text('z', (-7, 5, 13), '+', 5, '#FFFFFF')


@icone(IHM, 'haut-parleur', 'Haut-parleur', mag=1.1)
def _(s):
    s.cyl('z', (0, 0, 0), 10, 8, '#3A3A3A')
    s.cone('z', (0, 0, 8), 12, 24, 12, '#4A4A4A', cap=False)
    s.ring('z', (0, 0, 20), 24, 20, '#2B2B2B')
    from iso import P
    cx, cy = P(0, 0, 14)
    s.ell('z', (0, 0, 20), 20, s.rgrad((cx, cy), 20 * 0.72 * 1.1, '#3A3A3A', '#1A1A1A'))
    s.ring('z', (0, 0, 20), 20, 18, '#555555', stroke=None)
    s.dome((0, 0, 15), 6, '#2B2B2B', squash=.5)


@icone(IHM, 'afficheur-7seg', 'Afficheur 7 segments', mag=1.2)
def _(s):
    legs_down(s, (-8, -4, 0, 4, 8), 0, 6)
    s.box(-14, -4, 6, 28, 8, 34, '#2B2B2B')
    _seg7(s, 0, 4.02, 8, 1)


def _seg7(s, cx, y, z0, scale=1.0, col='#FF3B30'):
    w, t = 12 * scale, 2.2 * scale
    zs = (z0 + 4 * scale, z0 + 15 * scale, z0 + 26 * scale)
    for zz in zs:
        s.poly([(cx - w / 2 + 1, y, zz - t / 2), (cx + w / 2 - 1, y, zz - t / 2), (cx + w / 2 - 1, y, zz + t / 2),
                (cx - w / 2 + 1, y, zz + t / 2)], col, stroke=None)
    for x in (cx - w / 2, cx + w / 2):
        for za, zb in ((zs[0] + 1.4, zs[1] - 1.4), (zs[1] + 1.4, zs[2] - 1.4)):
            s.poly([(x - t / 2, y, za), (x + t / 2, y, za), (x + t / 2, y, zb), (x - t / 2, y, zb)], col, stroke=None)
    s.poly([(cx + w / 2 + 1.5 * scale, y, zs[0] - 1), (cx + w / 2 + 3 * scale, y, zs[0] - 1),
            (cx + w / 2 + 3 * scale, y, zs[0] + .5), (cx + w / 2 + 1.5 * scale, y, zs[0] + .5)], col, stroke=None)


@icone(IHM, 'afficheur-4x7seg', 'Afficheur 7 segments 4 chiffres', mag=1.05)
def _(s):
    legs_down(s, (-18, -10, -2, 6, 14), 0, 5)
    s.box(-30, -4, 5, 60, 8, 26, '#2B2B2B')
    for i, cx in enumerate((-21, -9, 6, 18)):
        _seg7(s, cx, 4.02, 7, .75)
    s.ell('y', (-1.5, 4.02, 22), .9, '#FF3B30', stroke=None, n=10)
    s.ell('y', (-1.5, 4.02, 14), .9, '#FF3B30', stroke=None, n=10)


@icone(IHM, 'ecran-epaper', 'Écran à encre électronique', mag=1.05)
def _(s):
    z = board(s, -30, -22, 0, 60, 44, '#ECEFF1')
    s.box(-26, -18, z, 52, 36, 1.5, '#DADDE0')
    s.poly([(-23, -15, z + 1.5), (23, -15, z + 1.5), (23, 15, z + 1.5), (-23, 15, z + 1.5)], '#E9E7E0', stroke=None)
    s.text('z', (0, -5, z + 1.5), '23,5 °C', 7, '#222222')
    s.text('z', (0, 6, z + 1.5), 'mar. 11 déc.', 4, '#555555')


@icone(IHM, 'voyant', 'Voyant lumineux', mag=1.4)
def _(s):
    s.cbox(0, 0, 0, 16, 16, 16, '#2B2B2B')
    for x in (-5, 5):
        screw_head(s, x, 6, 16, 1.6)
    s.cyl('z', (0, -2, 16), 7, 3, SILVER)
    s.dome((0, -2, 19), 5.5, '#43A047', squash=.6, opacity=.95)


# =============================================================================
# CONNECTIQUE ET BOÎTIERS
# =============================================================================

def _bornier(s, n):
    for i in range(n):
        legs_down(s, (-n * 3 + 3 + i * 6,), 0, 3, -2)
    terminal(s, -n * 3, -4, 0, n, axis='x', col=TERM_BLUE)


variant(CONNECT, 'bornier-2', 'Bornier à vis 2 pôles', _bornier, 2, mag=1.7)
variant(CONNECT, 'bornier-3', 'Bornier à vis 3 pôles', _bornier, 3, mag=1.6)


@icone(CONNECT, 'barrette-male', 'Barrette mâle', mag=1.4)
def _(s):
    for i in range(8):
        s.seg((-17.5 + i * 5, 0, 0), (-17.5 + i * 5, 0, 4), GOLD, w=1.1)
    header_m(s, -17.5, 0, 4, 8, pitch=5, h=8)


@icone(CONNECT, 'barrette-femelle', 'Barrette femelle', mag=1.4)
def _(s):
    for i in range(8):
        s.seg((-17.5 + i * 5, 0, 0), (-17.5 + i * 5, 0, 4), GOLD, w=1.1)
    header_f(s, -17.5, 0, 4, 8, pitch=5, h=9)


@icone(CONNECT, 'fils-dupont', 'Fils Dupont', mag=1.2)
def _(s):
    for i, c in enumerate(('#E53935', '#FDD835', '#1E88E5')):
        y = -8 + i * 8
        s.cbox(-26, y, 0, 10, 5, 5, '#1E1E1E')
        s.seg((-31, y, 2.5), (-36, y, 2.5), GOLD, w=1)
        s.wire((-21, y, 2.5), (-6, y - 14, 18), (6, y + 10, 18), (21, y, 2.5), c, 1.6)
        s.cbox(26, y, 0, 10, 5, 5, '#1E1E1E')


@icone(CONNECT, 'nappe', 'Câble en nappe', mag=1.05)
def _(s):
    for i in range(10):
        y = -9 + i * 2
        s.wire((-20, y, 4), (-4, y, 4), (4, y, 14), (20, y, 14), '#B0B0B0' if i else '#E53935', 1.6)
    s.cbox(-26, 0, 0, 12, 24, 8, '#2B2B2B')
    s.cbox(26, 0, 10, 12, 24, 8, '#2B2B2B')


@icone(CONNECT, 'connecteur-jst', 'Connecteur JST', mag=1.6)
def _(s):
    s.wire((4, -2, 4), (14, -2, 4), (16, -8, 2), (24, -12, 1), '#E53935', 1.4)
    s.wire((4, 2, 4), (14, 2, 4), (18, 4, 2), (26, 4, 1), '#1E1E1E', 1.4)
    s.cbox(0, 0, 0, 10, 10, 7, '#F2EFE6')
    s.cbox(-7, 0, 0, 6, 12, 6, '#F2EFE6')
    s.cbox(-7, 0, 6, 3, 8, 1.2, '#E0DDD2')


@icone(CONNECT, 'cable-usb', 'Câble USB', mag=1.2)
def _(s):
    s.wire((10, 0, 4), (22, 0, 4), (26, 14, 2), (34, 22, 1), '#2B2B2B', 3)
    s.box(-24, -6, 1, 14, 12, 6, SILVER)
    s.poly([(-24, -4.5, 2.5), (-24, 4.5, 2.5), (-24, 4.5, 5.5), (-24, -4.5, 5.5)], '#333333', stroke=None)
    s.box(-10, -7, 0, 20, 14, 8, '#2B2B2B')
    s.text('z', (0, 0, 8), 'USB', 4, '#9E9E9E')


@icone(CONNECT, 'cable-usb-c', 'Câble USB-C', mag=1.3)
def _(s):
    s.wire((10, 0, 4), (22, 0, 4), (26, 14, 2), (34, 22, 1), '#ECEFF1', 3)
    s.stadium(-15, 0, 2.5, 6, 2.5, 3, SILVER)
    s.box(-10, -6, 0, 20, 12, 8, '#ECEFF1')


@icone(CONNECT, 'jack-dc', "Prise jack d'alimentation", mag=1.5)
def _(s):
    legs_down(s, (-5, 0, 5), 4, 2, -2)
    s.cbox(0, 0, 0, 16, 10, 12, '#1E1E1E')
    s.ell('x', (8, 0, 6), 4, '#000000')
    s.ell('x', (8, 0, 6), 1.2, SILVER, stroke=None, n=12)


@icone(CONNECT, 'jack-audio', 'Fiche jack audio', mag=1.3)
def _(s):
    s.wire((10, 0, 4), (22, 0, 4), (26, 14, 2), (34, 22, 1), '#2B2B2B', 2.4)
    s.cyl('x', (-26, 0, 4), 1.8, 4, SILVER)
    s.cyl('x', (-22, 0, 4), 1.9, 1, '#1E1E1E', cap=False)
    s.cyl('x', (-21, 0, 4), 1.9, 4, SILVER, cap=False)
    s.cyl('x', (-17, 0, 4), 1.9, 1, '#1E1E1E', cap=False)
    s.cyl('x', (-16, 0, 4), 1.9, 6, SILVER, cap=False)
    s.cyl('x', (-10, 0, 4), 4, 20, '#2B2B2B')


@icone(CONNECT, 'cable-rj45', 'Câble réseau RJ45', mag=1.2)
def _(s):
    s.wire((10, 0, 5), (22, 0, 5), (26, 14, 2), (34, 22, 1), '#1E88E5', 3)
    s.box(-22, -7, 1, 22, 14, 9, '#DCEFFA', top='#EAF6FD')
    for i in range(8):
        s.box(-21, -5.5 + i * 1.5, 8, 6, .9, 2.2, GOLD, stroke=None)
    s.poly([(-14, -3, 10), (0, -3, 13), (0, 3, 13), (-14, 3, 10)], '#C5E3F5')
    s.box(0, -6, 2, 10, 12, 7, '#1E88E5')


@icone(CONNECT, 'connecteur-xt60', 'Connecteur XT60', mag=1.5)
def _(s):
    s.wire((8, -3, 4), (16, -3, 4), (18, -10, 2), (26, -14, 1), '#E53935', 2.2)
    s.wire((8, 3, 4), (16, 3, 4), (20, 6, 2), (28, 6, 1), '#1E1E1E', 2.2)
    s.box(-8, -8, 0, 16, 16, 9, '#F2C230')
    s.ell('x', (8, -3, 4.5), 2.2, '#9A7A10')
    s.ell('x', (8, 3, 4.5), 2.2, '#9A7A10')
    s.text('z', (0, 0, 9), '+   −', 3.4, '#6B5400')


@icone(CONNECT, 'pince-crocodile', 'Pince crocodile', mag=1.0)
def _(s):
    s.wire((-28, 0, 4), (-40, 0, 4), (-40, 14, 2), (-44, 22, 1), '#E53935', 2)
    s.cone('x', (-30, 0, 4), 4, 6, 16, '#E53935')
    s.box(-14, -4, 2, 30, 8, 2, SILVER)
    s.poly([(-14, -4, 5), (16, -4, 12), (16, 4, 12), (-14, 4, 5)], light(SILVER, .2))
    s.poly([(-14, 4, 3), (16, 4, 10), (16, 4, 12), (-14, 4, 5)], SILVER)
    for i in range(6):
        x = 2 + i * 2.3
        s.seg((x, 4, 4), (x + 1, 4, 2.5), '#7F8790', w=.6)


@icone(CONNECT, 'antenne', 'Antenne', mag=1.2)
def _(s):
    s.cbox(0, 0, 0, 16, 16, 2, PCB_BLUE)
    hexa = [(5 * math.cos(math.radians(a)), 5 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
    s.prism(hexa, 2, 4, GOLD)
    s.cyl('z', (0, 0, 6), 3.4, 5, GOLD)
    s.cyl('z', (0, 0, 11), 3.2, 8, '#2B2B2B')
    s.cyl('z', (0, 0, 19), 2.4, 36, '#2B2B2B', capcol='#3A3A3A')


@icone(CONNECT, 'bornes-banane', 'Bornes banane', mag=1.4)
def _(s):
    s.cbox(0, 0, 0, 30, 16, 3, '#2B2B2B')
    for x, c in ((-7, '#E53935'), (7, '#1E1E1E')):
        s.cyl('z', (x, 0, 3), 4.5, 5, c)
        s.cyl('z', (x, 0, 8), 3.2, 8, c, capcol=light(c, .2))
        s.ell('z', (x, 0, 16), 1.4, '#000000', stroke=None, n=12)


@icone(CONNECT, 'boitier-projet', 'Boîtier de projet', mag=1.0)
def _(s):
    s.box(-30, -20, 0, 60, 40, 22, '#3B4046')
    s.box(-30, -20, 22, 60, 40, 3, '#4A5057')
    for x, y in ((-26, -16), (26, -16), (-26, 16), (26, 16)):
        screw_head(s, x, y, 25, 1.8)
    s.ell('y', (-16, 20, 12), 3, '#43A047')
    s.ell('y', (-6, 20, 12), 3, '#E53935')
    s.text('y', (12, 20, 12), 'PROJET', 4.5, '#C9CED4')


@icone(CONNECT, 'boitier-etanche', 'Boîtier étanche IP65', mag=1.0)
def _(s):
    s.box(-26, -20, 0, 52, 40, 28, '#B8BEC4')
    s.box(-27, -21, 28, 54, 42, 5, '#CFD4D9')
    for x, y in ((-23, -17), (23, -17), (-23, 17), (23, 17)):
        screw_head(s, x, y, 33, 1.6)
    for y in (-10, 6):
        hexa = [(5.5 * math.cos(math.radians(a)), 5.5 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
        s.cyl('x', (26, y, 12), 4.5, 4, '#2B2B2B')
        s.cyl('x', (30, y, 12), 3.4, 4, '#3A3A3A', capcol='#1E1E1E')
    s.text('y', (0, 20, 14), 'IP65', 6, '#5E646B')


@icone(CONNECT, 'bobine-fil', 'Bobine de fil', mag=1.1)
def _(s):
    s.cyl('x', (-16, 0, 18), 18, 3, '#2B2B2B', cap=False)
    s.cyl('x', (-13, 0, 18), 14, 26, '#E53935', cap=False)
    for x in range(-12, 13, 2):
        s.ell('x', (x, 0, 18), 14, 'none', stroke='#B71C1C', sw=.4)
    s.cyl('x', (13, 0, 18), 18, 3, '#2B2B2B', capcol='#3A3A3A')
    s.ell('x', (16, 0, 18), 4, '#1A1A1A')
    s.wire((0, 10, 30), (6, 18, 18), (10, 24, 4), (18, 28, 0), '#E53935', 1.4)


# =============================================================================
# ÉNERGIE
# =============================================================================

@icone(ENERGIE, 'pile-aa', 'Pile AA 1,5 V', mag=1.3)
def _(s):
    s.cyl('z', (0, 0, 0), 7.5, 30, '#2B2B2B', cap=False)
    s.cyl('z', (0, 0, 30), 7.5, 12, COPPER, capcol='#C9CED4')
    s.cyl('z', (0, 0, 42), 2.6, 2, SILVER)
    s.text('f', (5.3, 5.3, 18), '1,5V', 4, '#FFFFFF')
    s.text('f', (5.3, 5.3, 12), 'AA', 3.6, '#BDBDBD')


@icone(ENERGIE, 'pile-9v', 'Pile 9 V', mag=1.3)
def _(s):
    s.box(-12, -8, 0, 24, 16, 30, '#2B2B2B')
    s.box(-12, -8, 30, 24, 16, 10, '#1E88E5')
    hexa = [(4 * math.cos(math.radians(a)) + 5, 4 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
    s.prism(hexa, 40, 3, SILVER)
    s.cyl('z', (-5, 0, 40), 3, 3.5, SILVER)
    s.text('y', (0, 8, 22), '9V', 8, '#FFFFFF')


@icone(ENERGIE, 'pile-bouton', 'Pile bouton CR2032', mag=1.4)
def _(s):
    s.cyl('z', (0, 0, 0), 16, 4, SILVER, capcol='#D9DEE3')
    s.text('z', (0, -3, 4), 'CR2032', 4.4, '#555555')
    s.text('z', (0, 5, 4), '+ 3V', 4, '#555555')


@icone(ENERGIE, 'accu-18650', 'Accumulateur 18650', mag=1.2)
def _(s):
    s.cyl('z', (0, 0, 0), 9, 56, '#2A7BD6', capcol=SILVER)
    s.cyl('z', (0, 0, 56), 3.5, 2, SILVER)
    s.ring('z', (0, 0, 56), 9, 7, '#1E5FA8', stroke=None)
    s.text('f', (6.4, 6.4, 34), '18650', 4.6, '#FFFFFF')
    s.text('f', (6.4, 6.4, 27), '3,7V', 4, '#DDEBFF')


@icone(ENERGIE, 'batterie-lipo', 'Batterie LiPo', mag=1.05)
def _(s):
    s.wire((26, -6, 5), (36, -6, 5), (38, -14, 2), (44, -18, 1), '#E53935', 2.4)
    s.wire((26, 2, 5), (36, 2, 5), (40, 6, 2), (46, 6, 1), '#1E1E1E', 2.4)
    s.box(-26, -16, 0, 52, 32, 12, '#C9CED4')
    s.box(-24, -16, 0, 48, 32, 12.3, '#F2C230', top='#F6D35C', stroke=None)
    s.text('z', (0, -6, 12.3), 'LiPo 3S', 6, '#3A2E00')
    s.text('z', (0, 4, 12.3), '2200mAh 11,1V', 4, '#3A2E00')
    s.cbox(24, 12, 2, 6, 8, 4, WHITE)


@icone(ENERGIE, 'batterie-plomb', 'Batterie plomb 12 V', mag=.95)
def _(s):
    s.box(-30, -20, 0, 60, 40, 38, '#2B2B2B')
    s.box(-30, -20, 38, 60, 40, 3, '#3E3E3E')
    for x, c, lab in ((-20, '#E53935', '+'), (20, '#2B2B2B', '−')):
        s.cyl('z', (x, -10, 41), 3.5, 5, '#B0B6BC')
        s.cyl('z', (x, -10, 41), 5, 2, c)
        s.text('z', (x, 2, 41), lab, 8, '#FFFFFF')
    s.text('y', (0, 20, 24), '12V 7Ah', 7, '#FFFFFF')
    s.text('y', (0, 20, 14), 'PLOMB AGM', 4, '#BDBDBD')


@icone(ENERGIE, 'batterie-lithium', 'Batterie lithium LiFePO4', mag=.9)
def _(s):
    s.box(-32, -22, 0, 64, 44, 10, '#1E5FA8')
    s.box(-32, -22, 10, 64, 44, 30, '#ECEFF1')
    for x, c in ((-24, '#E53935'), (24, '#2B2B2B')):
        s.cyl('z', (x, -14, 40), 4, 5, c)
    s.polyline([(-10, 0, 40), (-10, 0, 50), (10, 0, 50), (10, 0, 40)], '#2B2B2B', w=3, outline=True)
    s.text('y', (0, 22, 28), 'LiFePO4', 7, '#1E5FA8')
    s.text('y', (0, 22, 19), '12,8V 100Ah', 5, '#455A64')


@icone(ENERGIE, 'support-piles', 'Support de piles 18650', mag=1.0)
def _(s):
    s.wire((30, -10, 3), (38, -10, 3), (40, -18, 1), (46, -22, 0), '#E53935', 1.6)
    s.wire((30, 10, 3), (38, 10, 3), (42, 14, 1), (48, 14, 0), '#1E1E1E', 1.6)
    s.box(-30, -22, 0, 60, 44, 6, '#2B2B2B')
    for y in (-15, -5, 5, 15):
        s.cyl('x', (-28, y, 9), 4.6, 54, '#2A7BD6', capcol=SILVER)


@icone(ENERGIE, 'panneau-solaire', 'Panneau solaire', mag=.95)
def _(s):
    s.cast = .5
    for x in (-28, 28):
        s.seg((x, -20, 0), (x, -20, 30), '#90A4AE', w=2, outline=True)
        s.seg((x, 20, 0), (x, 20, 6), '#90A4AE', w=2, outline=True)

    def zz(y):
        return 6 + (20 - y) * .6
    s.poly([(-34, 22, zz(22) - 2), (34, 22, zz(22) - 2), (34, 22, zz(22)), (-34, 22, zz(22))], '#B0BEC5')
    s.poly([(34, -22, zz(-22) - 2), (34, 22, zz(22) - 2), (34, 22, zz(22)), (34, -22, zz(-22))], '#8A9BA5')
    s.poly([(-34, -22, zz(-22)), (34, -22, zz(-22)), (34, 22, zz(22)), (-34, 22, zz(22))], '#1C3D7A')
    for x in range(-25, 34, 9):
        s.seg((x, -21, zz(-21)), (x, 21, zz(21)), '#5C7FBF', w=.5)
    for y in range(-14, 22, 9):
        s.seg((-33, y, zz(y)), (33, y, zz(y)), '#5C7FBF', w=.5)


@icone(ENERGIE, 'eolienne', 'Éolienne', mag=.85)
def _(s):
    s.cast = .35
    s.cyl('z', (0, 0, 0), 6, 3, '#CFD8DC')
    s.cone('z', (0, 0, 3), 3.5, 2, 80, '#ECEFF1', cap=False)
    s.cbox(0, 0, 80, 14, 7, 7, '#ECEFF1')
    s.cyl('x', (7, 0, 83.5), 3, 4, '#ECEFF1')
    for a in (90, 210, 330):
        r = math.radians(a)

        def at(d, off):
            return (11, d * math.cos(r) + off * math.cos(r + math.pi / 2), 83.5 + d * math.sin(r) + off * math.sin(r + math.pi / 2))
        s.poly([at(2, -1.5), at(10, -4.5), at(34, -1), at(34, .6), at(2, 1.5)], '#F5F5F5')
    s.cone('x', (11, 0, 83.5), 3.5, .5, 5, '#ECEFF1')


@icone(ENERGIE, 'regulateur-solaire', 'Régulateur de charge solaire', mag=.95)
def _(s):
    s.box(-30, -20, 0, 60, 40, 14, '#1E5FA8')
    s.poly([(-14, -14, 14), (14, -14, 14), (14, 2, 14), (-14, 2, 14)], '#9CB86B')
    s.text('z', (0, -6, 14), '13,6V', 6, '#1F2E12')
    s.text('z', (-18, 10, 14), 'PV', 4, '#FFFFFF')
    s.text('z', (0, 10, 14), 'BAT', 4, '#FFFFFF')
    s.text('z', (18, 10, 14), 'LOAD', 4, '#FFFFFF')
    for i in range(6):
        x = -25 + i * 10
        s.box(x - 3, 20, 2, 6, 3, 7, '#2B2B2B')
        s.ell('z', (x, 21.5, 9), 1.6, SILVER, stroke=None, n=12)


@icone(ENERGIE, 'onduleur', 'Onduleur 12 V → 230 V', mag=.95)
def _(s):
    s.box(-32, -16, 0, 64, 32, 16, '#B8BEC4')
    for y in range(-14, 16, 4):
        s.box(-32, y, 16, 64, 2, 3, '#A3AAB2', sw=.4)
    s.poly([(-14, 16, 3), (8, 16, 3), (8, 16, 13), (-14, 16, 13)], '#2B2B2B')
    s.ell('y', (-3, 16.05, 8), 3.4, '#1A1A1A')
    s.ell('y', (-4.6, 16.1, 8), .8, '#000', stroke=None, n=8)
    s.ell('y', (-1.4, 16.1, 8), .8, '#000', stroke=None, n=8)
    s.ell('y', (16, 16, 8), 2, '#43A047')
    for y, c in ((-8, '#E53935'), (8, '#2B2B2B')):
        s.cyl('x', (32, y, 8), 3.5, 4, c)
    s.text('y', (22, 16, 12), '230V', 3.4, '#455A64')


@icone(ENERGIE, 'alimentation-decoupage', 'Alimentation à découpage', mag=.95)
def _(s):
    s.box(-32, -20, 0, 64, 40, 22, '#C9CED4')
    holes_grid(s, -28, 28, [-16 + i * 3 for i in range(11)], 22, col='#5E646B', w=1.2, dash='1.2 1')
    s.box(-32, 20, 0, 64, 5, 10, '#2B2B2B')
    for i, lab in enumerate(('L', 'N', '⏚', '−', '−', '+', '+')):
        x = -27 + i * 9
        s.ell('z', (x, 22.5, 10), 1.8, SILVER, stroke=None, n=12)
        s.text('y', (x, 25, 4), lab, 3, '#FFFFFF')
    s.text('y', (0, 20, 16), '12V 20A', 5, '#455A64')


@icone(ENERGIE, 'alimentation-labo', 'Alimentation de laboratoire', mag=.95)
def _(s):
    s.box(-28, -22, 0, 56, 44, 30, '#455A64')
    s.box(-28, -22, 30, 56, 44, 2, '#37474F')
    s.poly([(-24, 22, 16), (-4, 22, 16), (-4, 22, 26), (-24, 22, 26)], '#111111')
    s.text('y', (-14, 22, 21), '12.00', 5.5, '#FF5252')
    s.poly([(0, 22, 16), (20, 22, 16), (20, 22, 26), (0, 22, 26)], '#111111')
    s.text('y', (10, 22, 21), '1.500', 5.5, '#69F0AE')
    for x in (-14, 10):
        s.cyl('y', (x, 22, 8), 4, 3, '#2B2B2B', capcol='#3A3A3A')
    for x, c in ((18, '#E53935'), (24, '#1E1E1E')):
        s.cyl('y', (x, 22, 6), 2, 3, c)


@icone(ENERGIE, 'bloc-secteur', 'Bloc secteur (adaptateur)', mag=1.1)
def _(s):
    s.wire((-14, 0, 5), (-26, 0, 5), (-28, 14, 2), (-38, 22, 1), '#1E1E1E', 2)
    s.wire((14, 0, 5), (24, 0, 5), (28, -10, 2), (36, -16, 2), '#1E1E1E', 2)
    s.cyl('x', (36, -16, 2), 1.5, 6, SILVER)
    s.box(-14, -10, 0, 28, 20, 12, '#2B2B2B')
    s.text('z', (0, 0, 12), '12V 2A', 4.5, '#9E9E9E')


@icone(ENERGIE, 'chargeur-usb', 'Chargeur USB secteur', mag=1.4)
def _(s):
    s.box(-10, -10, 0, 20, 20, 20, '#F5F5F5')
    for y in (-4, 4):
        s.cyl('z', (0, y, 20), 1.6, 10, SILVER)
    s.poly([(-6, 10, 6), (6, 10, 6), (6, 10, 9), (-6, 10, 9)], '#2B2B2B')


@icone(ENERGIE, 'batterie-externe', 'Batterie externe', mag=1.1)
def _(s):
    s.stadium(0, 0, 0, 40, 12, 10, '#37474F')
    for i in range(4):
        s.ell('z', (-6 + i * 4, 7, 10), 1, '#4FC3F7', stroke=None, n=10)
    s.poly([(32, -6, 3), (32, 0, 3), (32, 0, 6), (32, -6, 6)], '#1A1A1A', stroke=None)
    s.text('z', (-4, -3, 10), '20000mAh', 3.4, '#B0BEC5')


@icone(ENERGIE, 'groupe-electrogene', 'Groupe électrogène', mag=.9)
def _(s):
    for x in (-30, 30):
        for y in (-20, 20):
            s.seg((x, y, 0), (x, y, 36), '#2B2B2B', w=2.2, outline=True)
    s.box(-22, -16, 2, 30, 32, 22, '#5E646B')
    s.cyl('y', (-8, 16, 14), 7, 3, '#2B2B2B')
    s.box(10, -16, 2, 18, 32, 20, '#2B2B2B')
    s.box(-26, -18, 26, 44, 36, 12, '#E53935')
    s.cyl('z', (-12, 0, 38), 4, 3, '#2B2B2B')
    s.seg((-30, 20, 36), (30, 20, 36), '#2B2B2B', w=2.2, outline=True)
    s.seg((30, -20, 36), (30, 20, 36), '#2B2B2B', w=2.2, outline=True)
    s.text('y', (19, 16, 12), '230V', 4, '#BDBDBD')


@icone(ENERGIE, 'onduleur-ups', 'Onduleur ASI (UPS)', mag=1.0)
def _(s):
    s.box(-12, -26, 0, 24, 52, 44, '#2B2B2B')
    s.poly([(-8, 26, 32), (8, 26, 32), (8, 26, 39), (-8, 26, 39)], '#5FA8D3')
    s.text('y', (0, 26, 35.5), '230V', 3.4, '#0D2A3D')
    s.ell('y', (0, 26, 24), 3, '#43A047')
    s.text('y', (0, 26, 12), 'ASI', 5, '#9E9E9E')


@icone(ENERGIE, 'transformateur-torique', 'Transformateur torique', mag=1.0)
def _(s):
    for c, y in (('#E53935', -6), ('#1E1E1E', -2), ('#FDD835', 2), ('#1E88E5', 6)):
        s.wire((18, y, 8), (26, y, 8), (30, y + 8, 2), (34, y + 14, 0), c, 1.2)
    s.cyl('z', (0, 0, 0), 26, 16, '#B0B6BC', cap=False)
    s.ring('z', (0, 0, 16), 26, 11, '#C9CED4')
    s.ell('z', (0, 0, 16), 11, '#3A3A3A')
    s.cyl('z', (0, 0, 16), 10, 2, '#2B2B2B')
    s.cyl('z', (0, 0, 18), 3, 3, SILVER)
    s.text('z', (0, -18, 16), '230V/24V', 3.6, '#455A64', reading='y')


# =============================================================================
# ÉLECTRIQUE · INSTALLATION
# =============================================================================

def _din(s, mods, label, kind='disj'):
    W = 17.5 * mods
    x0 = -W / 2
    s.box(x0, -22, 0, W, 30, 50, '#F2F2F2')
    s.box(x0, 8, 12, W, 8, 26, '#F7F7F7')
    for i in range(mods):
        cx = x0 + 8.75 + i * 17.5
        screw_head(s, cx, -4, 50, 2.4)
    if kind == 'disj':
        for i in range(mods):
            cx = x0 + 8.75 + i * 17.5
            s.box(cx - 3, 16, 20, 6, 5, 9, '#2B2B2B')
    elif kind == 'diff':
        for i in range(mods):
            cx = x0 + 8.75 + i * 17.5
            s.box(cx - 3, 16, 20, 6, 5, 9, '#1E88E5')
        s.box(x0 + W - 7, 16, 31, 4, 2, 4, '#FDD835')
    elif kind == 'contact':
        s.poly([(x0 + 4, 16, 18), (x0 + W - 4, 16, 18), (x0 + W - 4, 16, 30), (x0 + 4, 16, 30)], '#D0D5DA')
        s.box(x0 + W / 2 - 2, 16, 22, 4, 1.5, 4, '#E53935')
    elif kind == 'fuse':
        s.box(x0 + 3, 16, 16, W - 6, 4, 18, '#2B2B2B')
        s.poly([(x0 + 6, 20, 20), (x0 + W - 6, 20, 20), (x0 + W - 6, 20, 30), (x0 + 6, 20, 30)], '#C9A227')
    elif kind == 'surge':
        s.box(x0 + 3, 16, 16, W - 6, 3, 18, '#ECEFF1')
        s.text('y', (0, 19, 25), '⚡', 9, '#FDD835')
    s.text('y', (0, 16, 34), label, 4.2, '#333333')


variant(INSTALL, 'disjoncteur', 'Disjoncteur modulaire', _din, 1, 'C16', mag=1.25)
variant(INSTALL, 'disjoncteur-differentiel', 'Interrupteur différentiel', _din, 2, '40A 30mA', 'diff', mag=1.15)
variant(INSTALL, 'contacteur-modulaire', 'Contacteur modulaire', _din, 2, 'CT 25A', 'contact', mag=1.15)
variant(INSTALL, 'porte-fusible', 'Porte-fusible', _din, 1, '10x38', 'fuse', mag=1.25)
variant(INSTALL, 'parafoudre', 'Parafoudre', _din, 2, 'Type 2', 'surge', mag=1.15)
variant(INSTALL, 'telerupteur', 'Télérupteur', _din, 1, 'TL 16A', 'contact', mag=1.25)


@icone(INSTALL, 'tableau-electrique', 'Tableau électrique', mag=.95)
def _(s):
    s.box(-34, -10, 0, 68, 20, 66, '#F2F2F2')
    s.poly([(-30, 10, 4), (30, 10, 4), (30, 10, 62), (-30, 10, 62)], '#DADDE0')
    for row, z in enumerate((40, 14)):
        s.poly([(-28, 10.2, z), (28, 10.2, z), (28, 10.2, z + 16), (-28, 10.2, z + 16)], '#B0B6BC', stroke=None)
        for i in range(9):
            x = -26 + i * 6
            col = '#1E88E5' if (row == 0 and i < 2) else '#FFFFFF'
            s.poly([(x, 10.4, z + 2), (x + 5, 10.4, z + 2), (x + 5, 10.4, z + 14), (x, 10.4, z + 14)], col, sw=.4)
            s.poly([(x + 1.8, 10.5, z + 7), (x + 3.2, 10.5, z + 7), (x + 3.2, 10.5, z + 10), (x + 1.8, 10.5, z + 10)],
                   '#2B2B2B', stroke=None)


@icone(INSTALL, 'armoire-electrique', 'Armoire électrique', mag=.85)
def _(s):
    s.box(-30, -18, 0, 60, 36, 80, '#B8BEC4')
    s.poly([(-27, 18, 4), (27, 18, 4), (27, 18, 76), (-27, 18, 76)], '#C9CED4')
    s.box(18, 18, 36, 3, 2, 10, '#2B2B2B')
    s.poly([(-18, 18.1, 60), (-6, 18.1, 60), (-6, 18.1, 70), (-18, 18.1, 70)], '#FDD835')
    s.text('y', (-12, 18.2, 65), '⚡', 7, '#2B2B2B')


@icone(INSTALL, 'compteur-electrique', 'Compteur électrique', mag=1.1)
def _(s):
    s.box(-18, -10, 0, 36, 20, 12, '#B0BEC5')
    s.box(-18, -10, 12, 36, 20, 44, '#ECEFF1')
    s.poly([(-13, 10, 36), (13, 10, 36), (13, 10, 46), (-13, 10, 46)], '#9CB86B')
    s.text('y', (0, 10, 41), '012345', 5, '#1F2E12')
    s.text('y', (0, 10, 30), 'kWh', 4.5, '#455A64')
    s.ell('y', (9, 10, 22), 1.6, '#E53935')


@icone(INSTALL, 'prise-courant', 'Prise de courant', mag=1.15)
def _(s):
    s.box(-18, -4, 0, 36, 8, 40, '#F5F5F5')
    s.ell('y', (0, 4, 20), 13, '#E6E6E6')
    s.ell('y', (0, 4.05, 20), 11, '#F0F0F0')
    s.ell('y', (-5, 4.1, 20), 1.8, '#2B2B2B', stroke=None)
    s.ell('y', (5, 4.1, 20), 1.8, '#2B2B2B', stroke=None)
    s.cyl('y', (0, 4, 29), 1.4, 2.5, SILVER)


@icone(INSTALL, 'interrupteur-mural', 'Interrupteur mural', mag=1.15)
def _(s):
    s.box(-18, -4, 0, 36, 8, 40, '#F5F5F5')
    s.box(-12, 4, 6, 24, 2, 28, '#EDEDED')
    s.poly([(-11, 6, 21), (11, 6, 21), (11, 9, 33), (-11, 9, 33)], '#FAFAFA')
    s.ell('y', (0, 6, 12), 1.4, '#FF9800', stroke=None, n=10)


@icone(INSTALL, 'ampoule', 'Ampoule', mag=1.2)
def _(s):
    s.cyl('z', (0, 0, 0), 3, 3, '#2B2B2B')
    s.cyl('z', (0, 0, 3), 7, 14, '#C9CED4', cap=False)
    for z in (5, 8, 11, 14):
        s.seg((-6.5, 2, z), (5.8, -1, z + 1.2), '#8A939C', w=.6)
    s.cone('z', (0, 0, 17), 7, 9, 6, '#FFF8E1', cap=False)
    s.sphere((0, 0, 33), 13, '#FFF3B0', sw=.8)
    s.polyline([(-2, 0, 22), (-2, 0, 30), (2, 0, 33), (2, 0, 22)], '#C9A227', w=.6)


@icone(INSTALL, 'reglette-led', 'Réglette / tube LED', mag=1.0)
def _(s):
    s.box(-40, -5, 0, 80, 10, 4, '#ECEFF1')
    s.cyl('x', (-38, 0, 9), 5, 76, '#FFFFFF', capcol='#E0E0E0')
    s.cyl('x', (-42, 0, 9), 5.5, 4, '#B0BEC5')
    s.cyl('x', (38, 0, 9), 5.5, 4, '#B0BEC5')


@icone(INSTALL, 'projecteur-led', 'Projecteur LED de chantier', mag=1.0)
def _(s):
    s.polyline([(-20, -8, 0), (-20, -8, 26), (-20, 8, 26)], '#2B2B2B', w=2, outline=True)
    s.polyline([(20, -8, 0), (20, -8, 26), (20, 8, 26)], '#2B2B2B', w=2, outline=True)
    s.box(-18, -6, 8, 36, 12, 30, '#2B2B2B')
    for z in range(12, 36, 4):
        s.seg((-18, -6, z), (18, -6, z), '#444', w=.6)
    s.poly([(-15, 6, 11), (15, 6, 11), (15, 6, 35), (-15, 6, 35)], '#FFF59D')
    s.poly([(-15, 6, 11), (15, 6, 11), (15, 6, 35), (-15, 6, 35)], '#FFFFFF', extra=' fill-opacity=".35"', stroke=None)
    s.box(-24, -8, 0, 48, 16, 3, '#2B2B2B')


@icone(INSTALL, 'multiprise', 'Multiprise', mag=1.0)
def _(s):
    s.wire((-38, 0, 5), (-48, 0, 5), (-48, 12, 2), (-50, 22, 1), '#ECEFF1', 3)
    s.box(-38, -9, 0, 76, 18, 10, '#F5F5F5')
    s.cbox(-30, 0, 10, 7, 9, 2.4, '#E53935')
    for i in range(4):
        x = -16 + i * 14
        s.ell('z', (x, 0, 10), 6, '#E6E6E6')
        s.ell('z', (x - 2.4, 2.4, 10), 1, '#2B2B2B', stroke=None, n=10)
        s.ell('z', (x + 2.4, -2.4, 10), 1, '#2B2B2B', stroke=None, n=10)


@icone(INSTALL, 'enrouleur', 'Enrouleur de câble', mag=1.0)
def _(s):
    s.box(-6, -20, 0, 12, 40, 4, '#E53935')
    s.cyl('x', (-14, 0, 26), 24, 3, '#E53935', cap=False)
    s.cyl('x', (-11, 0, 26), 17, 22, '#FF9800', cap=False)
    for x in range(-10, 11, 2):
        s.ell('x', (x, 0, 26), 17, 'none', stroke='#E65100', sw=.4)
    s.cyl('x', (11, 0, 26), 24, 3, '#E53935', capcol='#C62828')
    for a in range(0, 360, 90):
        r = math.radians(a + 45)
        s.ell('x', (14, 15 * math.cos(r), 26 + 15 * math.sin(r)), 2.4, '#F5F5F5', n=14)
    s.cyl('x', (14, 0, 26), 5, 3, '#F5F5F5')


@icone(INSTALL, 'cable-electrique', 'Câble électrique 3G', mag=1.15)
def _(s):
    s.cyl('x', (-36, 0, 6), 6, 42, '#ECEFF1', capcol='#D0D5DA')
    for dy, dz, c in ((-2.2, 7.6, '#1E88E5'), (2.2, 7.6, '#7B4A1E'), (0, 4, '#8BC34A')):
        s.cyl('x', (6, dy, dz), 1.9, 16 if c != '#8BC34A' else 12, c)
        if c == '#8BC34A':
            for x in range(8, 18, 3):
                s.cyl('x', (x, 0, 4), 1.95, 1.4, '#FDD835', cap=False, stroke=None)
    for dy, dz, ln in ((-2.2, 7.6, 22), (2.2, 7.6, 22), (0, 4, 18)):
        s.cyl('x', (ln, dy, dz), 1, 5, COPPER)


@icone(INSTALL, 'boite-derivation', 'Boîte de dérivation', mag=1.1)
def _(s):
    s.box(-20, -20, 0, 40, 40, 18, '#9E9E9E')
    s.box(-21, -21, 18, 42, 42, 3, '#B0B0B0')
    for x, y in ((-17, -17), (17, -17), (-17, 17), (17, 17)):
        screw_head(s, x, y, 21, 1.6)
    for y in (-8, 8):
        s.cyl('x', (20, y, 9), 4, 5, '#757575')
    s.cyl('y', (0, 20, 9), 4, 5, '#757575')


@icone(INSTALL, 'borne-wago', 'Borne de connexion à levier', mag=1.5)
def _(s):
    for i, c in enumerate(('#1E88E5', '#7B4A1E', '#8BC34A')):
        s.wire((-8 + i * 6, 8, 3), (-8 + i * 6, 16, 3), (-6 + i * 6, 22, 1), (-4 + i * 6, 28, 0), c, 1.6)
    s.box(-11, -8, 0, 22, 16, 8, '#E3F2FD', top='#F1F8FE')
    for i in range(3):
        x = -8 + i * 6
        s.box(x - 2, -8, 8, 4, 12, 3, '#FF9800')
        s.box(x - 1.2, -9, 1, 2.4, 1, 3, COPPER, stroke=None)


@icone(INSTALL, 'prise-de-terre', 'Prise de terre', mag=1.1)
def _(s):
    s.cast = .5
    s.ell('z', (0, 0, 0), 22, '#8D6E63')
    s.ell('z', (0, 0, 0), 22, '#6D4C41', extra='', stroke=None) if False else None
    s.cyl('z', (0, 0, 0), 2.4, 34, COPPER)
    s.cbox(0, 0, 24, 7, 7, 5, '#B0B6BC')
    s.wire((3, 0, 26.5), (14, 0, 26.5), (18, 10, 4), (26, 16, 1), '#8BC34A', 2)
    s.text('z', (-10, 10, 0), '⏚', 10, '#FDD835')


@icone(INSTALL, 'poteau-electrique', 'Poteau électrique', mag=.75)
def _(s):
    s.cast = .3
    s.cone('z', (0, 0, 0), 4, 3, 100, '#8D6E63')
    s.box(-3, -26, 86, 6, 52, 4, '#6D4C41')
    for y in (-22, 0, 22):
        s.cyl('z', (0, y, 90), 2.2, 6, '#ECEFF1')
        s.cyl('z', (0, y, 92), 3, 1.2, '#ECEFF1', cap=False)
        s.seg((-50, y, 93), (50, y, 99), '#37474F', w=.8)
    s.cbox(0, 6, 58, 10, 10, 14, '#90A4AE')


@icone(INSTALL, 'pylone-ht', 'Pylône haute tension', mag=.6)
def _(s):
    s.cast = .25
    lv = [(0, 26), (40, 16), (80, 9), (110, 6), (130, 3)]
    col = '#607D8B'
    corners = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for (z0, h0), (z1, h1) in zip(lv, lv[1:]):
        for (a, b) in corners:
            s.seg((a * h0, b * h0, z0), (a * h1, b * h1, z1), col, w=1.6)
        for (a, b), (c, d) in zip(corners, corners[1:] + corners[:1]):
            s.seg((a * h0, b * h0, z0), (c * h1, d * h1, z1), col, w=.6)
            s.seg((c * h0, d * h0, z0), (a * h1, b * h1, z1), col, w=.6)
            s.seg((a * h1, b * h1, z1), (c * h1, d * h1, z1), col, w=.8)
    for z, L in ((80, 40), (105, 30)):
        s.seg((0, -L, z), (0, L, z), col, w=2)
        for y in (-L + 4, L - 4):
            s.seg((0, y, z), (0, y, z - 10), '#90A4AE', w=2.2)


@icone(INSTALL, 'transformateur-ht', 'Transformateur HT/BT', mag=.85)
def _(s):
    s.box(-30, -20, 0, 60, 40, 6, '#5E646B')
    s.box(-26, -16, 6, 52, 32, 40, '#4E7D5B')
    for x in range(-24, 27, 6):
        s.box(x - 1, 16, 8, 2, 6, 34, '#3F6A4B', sw=.5)
    for x in (-14, 0, 14):
        s.cyl('z', (x, -6, 46), 3, 4, '#5E646B')
        for k in range(4):
            s.cyl('z', (x, -6, 50 + k * 4), 4.4, 1.6, '#C9CED4', capcol='#DDE1E5')
            s.cyl('z', (x, -6, 51.6 + k * 4), 2.4, 2.4, '#B0B6BC', cap=k == 3)
    s.poly([(-8, 16.1, 30), (8, 16.1, 30), (8, 16.1, 40), (-8, 16.1, 40)], '#FDD835') if False else None
    s.text('y', (-20, 16, 40), '⚡', 7, '#FDD835')


@icone(INSTALL, 'borne-recharge', 'Borne de recharge VE', mag=.95)
def _(s):
    s.box(-12, -8, 0, 24, 16, 6, '#B0BEC5')
    s.box(-10, -6, 6, 20, 12, 64, '#ECEFF1')
    s.poly([(-6, 6, 52), (6, 6, 52), (6, 6, 62), (-6, 6, 62)], '#263238')
    s.text('y', (0, 6, 57), '⚡ 22kW', 3.2, '#69F0AE')
    s.box(-10, 6, 26, 20, 2, 4, '#43A047')
    s.wire((10, 2, 36), (24, 2, 30), (26, 18, 4), (14, 26, 2), '#263238', 2.6)
    s.cbox(10, 28, 0, 8, 8, 5, '#263238')


@icone(INSTALL, 'variateur-frequence', 'Variateur de fréquence', mag=1.0)
def _(s):
    s.box(-16, -14, 0, 32, 28, 10, '#455A64')
    s.box(-16, -14, 10, 32, 28, 40, '#ECEFF1')
    s.poly([(-11, 14, 36), (11, 14, 36), (11, 14, 45), (-11, 14, 45)], '#263238')
    s.text('y', (0, 14, 40.5), '50.0Hz', 4, '#69F0AE')
    for i, c in enumerate(('#43A047', '#E53935', '#9E9E9E', '#9E9E9E')):
        s.ell('y', (-9 + i * 6, 14, 28), 2, c)
    s.cyl('y', (0, 14, 18), 4, 2, '#2B2B2B')


@icone(INSTALL, 'automate', 'Automate programmable (API)', mag=1.0)
def _(s):
    s.box(-30, -16, 0, 60, 32, 44, '#ECEFF1')
    for z in (4, 34):
        s.box(-28, 16, z, 56, 4, 7, TERM_GREEN)
        for i in range(10):
            s.ell('z', (-25 + i * 5.6, 18, z + 7), 1.3, SILVER, stroke=None, n=10)
    for i in range(10):
        s.ell('y', (-25 + i * 5.6, 16.05, 28), 1.1, '#43A047' if i % 3 else '#FDD835', stroke=None, n=10)
    s.text('y', (-10, 16, 20), 'API', 6, '#455A64')
    s.poly([(4, 16, 15), (24, 16, 15), (24, 16, 24), (4, 16, 24)], '#263238')
    s.text('y', (14, 16, 19.5), 'RUN', 3.6, '#69F0AE')


@icone(INSTALL, 'alimentation-din', 'Alimentation rail DIN 24 V', mag=1.15)
def _(s):
    s.box(-18, -20, 0, 36, 32, 50, '#B0B6BC')
    for i in range(10):
        s.seg((-16 + i * 3.6, 12, 18), (-16 + i * 3.6, 12, 34), '#7F8790', w=1)
    s.box(-16, 12, 40, 32, 4, 6, '#2B2B2B')
    s.box(-16, 12, 4, 32, 4, 6, '#2B2B2B')
    s.text('y', (0, 12, 13), '24V DC', 4.5, '#263238')
    s.ell('y', (12, 12, 36), 1.4, '#43A047', stroke=None, n=10)


@icone(INSTALL, 'arret-urgence', "Bouton d'arrêt d'urgence", mag=1.25)
def _(s):
    s.box(-14, -14, 0, 28, 28, 22, '#FDD835')
    s.cyl('z', (0, 0, 22), 9, 4, '#FFEB3B')
    s.cyl('z', (0, 0, 26), 5, 4, '#9E9E9E')
    s.cyl('z', (0, 0, 30), 11, 4, '#E53935')
    s.dome((0, 0, 34), 11, '#E53935', squash=.35)


@icone(INSTALL, 'gyrophare', 'Gyrophare', mag=1.2)
def _(s):
    s.cyl('z', (0, 0, 0), 12, 8, '#2B2B2B')
    s.cyl('z', (0, 0, 8), 10, 14, '#FF9800', cap=False, opacity=.9)
    s.dome((0, 0, 22), 10, '#FF9800', squash=.8, opacity=.92)


@icone(INSTALL, 'relais-statique', 'Relais statique (SSR)', mag=1.2)
def _(s):
    s.box(-22, -14, 0, 44, 28, 4, '#B0B6BC')
    s.box(-20, -12, 4, 40, 24, 18, '#ECEFF1')
    for x, y in ((-14, -6), (14, -6), (-14, 6), (14, 6)):
        s.cbox(x, y, 22, 7, 7, 1, '#B0B6BC')
        screw_head(s, x, y, 23, 2.2)
    s.text('z', (0, 0, 22), 'SSR-40DA', 3.4, '#455A64')
    s.ell('z', (0, 8, 22), 1.2, '#E53935', stroke=None, n=10)


@icone(INSTALL, 'contacteur', 'Contacteur industriel', mag=1.05)
def _(s):
    s.box(-20, -22, 0, 40, 36, 52, '#5E646B')
    s.box(-20, 14, 10, 40, 6, 32, '#78808A')
    s.poly([(-8, 20, 22), (8, 20, 22), (8, 20, 32), (-8, 20, 32)], '#D0D5DA')
    s.box(-2, 20, 25, 4, 2, 4, '#E53935')
    for i in range(3):
        screw_head(s, -12 + i * 12, -14, 52, 2.4)
    s.text('y', (0, 20, 38), 'A1  A2', 3.6, '#FFFFFF')


@icone(INSTALL, 'sectionneur', 'Sectionneur', mag=1.05)
def _(s):
    s.box(-20, -20, 0, 40, 36, 44, '#9E9E9E')
    s.poly([(-16, 16, 6), (16, 16, 6), (16, 16, 38), (-16, 16, 38)], '#FDD835')
    s.cyl('y', (0, 16, 22), 9, 3, '#E53935')
    s.box(-3, 19, 10, 6, 4, 24, '#C62828')
    s.text('y', (-10, 16, 34), '0', 4, '#2B2B2B')
    s.text('y', (10, 16, 34), 'I', 4, '#2B2B2B')


# =============================================================================
# ACTIONNEURS
# =============================================================================

@icone(ACTION, 'moteur-dc', 'Moteur à courant continu', mag=1.3)
def _(s):
    for y in (-4, 4):
        s.box(-18, y - 1, 16, 3, 2, 4, COPPER, stroke=None)
    s.cyl('x', (-18, 0, 10), 10, 26, '#C9CED4', cap=False)
    s.cyl('x', (8, 0, 10), 10, 4, '#F5F5F5', capcol='#E0E0E0')
    s.cyl('x', (12, 0, 10), 3, 2, '#C9A227')
    s.cyl('x', (14, 0, 10), 1.2, 12, '#D8DCE0')


@icone(ACTION, 'motoreducteur', 'Motoréducteur', mag=1.2)
def _(s):
    s.cyl('x', (-30, 0, 9), 8.5, 18, '#C9CED4', cap=False)
    s.box(-12, -9, 0, 26, 18, 18, '#F2C230')
    s.text('z', (1, 0, 18), '1:48', 4, '#6B5400')
    s.cyl('y', (6, 9, 9), 3, 8, '#F5F5F5')
    s.poly([(4, 17, 8), (8, 17, 8), (8, 17, 10), (4, 17, 10)], '#BDBDBD', stroke=None)


@icone(ACTION, 'servomoteur', 'Servomoteur', mag=1.3)
def _(s):
    for i, c in enumerate(('#7B4A1E', '#E53935', '#FF9800')):
        s.wire((-14, -2 + i * 2, 4), (-22, -2 + i * 2, 4), (-24, 8 + i * 2, 2), (-30, 14 + i * 2, 1), c, 1)
    s.box(-14, -7, 0, 28, 14, 24, '#1E5FA8')
    s.box(-20, -7, 17, 40, 14, 2, '#1E5FA8')
    s.ell('z', (-17, 0, 19), 1.4, '#0D2F5A', stroke=None, n=10)
    s.ell('z', (17, 0, 19), 1.4, '#0D2F5A', stroke=None, n=10)
    s.cyl('z', (6, 0, 24), 6, 3, '#1E5FA8')
    s.cyl('z', (6, 0, 27), 2.4, 2, '#F5F5F5')
    arm = [(6 + 3.2 * math.cos(math.radians(a)), 3.2 * math.sin(math.radians(a))) for a in range(90, 271, 30)]
    arm += [(-10, -1.8), (-10, 1.8)][::-1]
    s.prism([(6, -3.2), (-12, -1.8), (-12, 1.8), (6, 3.2), (9, 0)], 29, 2, '#F5F5F5')
    s.text('y', (0, 7, 9), 'SG90', 4, '#FFFFFF')


@icone(ACTION, 'moteur-pas-a-pas', 'Moteur pas-à-pas', mag=1.1)
def _(s):
    octo = [(-21, -16), (-16, -21), (16, -21), (21, -16), (21, 16), (16, 21), (-16, 21), (-21, 16)]
    s.wire((0, 21, 10), (0, 30, 10), (10, 34, 3), (20, 36, 1), '#2B2B2B', 2.6)
    s.prism(octo, 0, 8, '#C9CED4')
    s.prism(octo, 8, 24, '#2B2B2B')
    s.prism(octo, 32, 8, '#C9CED4')
    for x, y in ((-15, -15), (15, -15), (-15, 15), (15, 15)):
        s.ell('z', (x, y, 40), 1.6, '#5E646B', stroke=None, n=12)
    s.cyl('z', (0, 0, 40), 8, 2, '#B0B6BC')
    s.cyl('z', (0, 0, 42), 2.5, 18, '#D8DCE0')
    s.text('y', (0, 21, 20), 'NEMA 17', 4.5, '#BDBDBD') if False else None


@icone(ACTION, 'moteur-brushless', 'Moteur brushless', mag=1.2)
def _(s):
    for i, c in enumerate(('#1E1E1E', '#1E1E1E', '#1E1E1E')):
        s.wire((10, -3 + i * 3, 3), (20, -3 + i * 3, 3), (24, 6 + i * 3, 1), (30, 10 + i * 3, 0), c, 1.2)
    s.prism([(-16, -3), (-3, -3), (-3, -16), (3, -16), (3, -3), (16, -3), (16, 3), (3, 3), (3, 16), (-3, 16), (-3, 3), (-16, 3)],
            0, 3, '#B0B6BC')
    s.cyl('z', (0, 0, 3), 15, 18, '#8E24AA', capcol='#C9CED4')
    for a in (30, 75, 120):
        s.patch((0, 0), 15, 8, 16, a - 10, a + 10, '#2B2B2B')
    s.cyl('z', (0, 0, 21), 5, 2, '#B0B6BC')
    s.cyl('z', (0, 0, 23), 1.6, 10, '#D8DCE0')


@icone(ACTION, 'controleur-esc', 'Contrôleur ESC', mag=1.2)
def _(s):
    for i in range(3):
        s.wire((18, -4 + i * 4, 3), (28, -4 + i * 4, 3), (30, 4 + i * 4, 1), (36, 8 + i * 4, 0), '#1E1E1E', 1.4)
    s.wire((-18, -3, 3), (-28, -3, 3), (-30, -12, 1), (-36, -16, 0), '#E53935', 2)
    s.wire((-18, 3, 3), (-28, 3, 3), (-32, 8, 1), (-38, 10, 0), '#1E1E1E', 2)
    s.box(-18, -9, 0, 36, 18, 7, '#1E88E5', top='#42A5F5')
    s.text('z', (0, 0, 7), 'ESC 30A', 5, '#FFFFFF')


@icone(ACTION, 'ventilateur', 'Ventilateur', mag=1.1)
def _(s):
    from iso import P, fmt
    a, z = 20, 10
    s.box(-a, -a, 0, 2 * a, 2 * a, z, '#2B2B2B', top='none')
    hub_r, br = 7, 17.5
    for k in range(7):
        t = math.radians(k * 360 / 7)
        t2 = t + .55
        pts = [(hub_r * math.cos(t), hub_r * math.sin(t), 5), (br * math.cos(t + .2), br * math.sin(t + .2), 7),
               (br * math.cos(t2 + .2), br * math.sin(t2 + .2), 7), (hub_r * math.cos(t2), hub_r * math.sin(t2), 5)]
        s.poly(pts, '#3E3E3E', sw=.5)
    s.cyl('z', (0, 0, 2), hub_r, 6, '#262626', capcol='#333333')
    s.ell('z', (0, 0, 8), 4.5, '#E0E0E0', stroke=None)
    sq = [P(-a, -a, z), P(a, -a, z), P(a, a, z), P(-a, a, z)]
    ci = [P(*p) for p in circ('z', (0, 0, z), 18.5, 40)][::-1]
    s.ops.append(f'<path d="M{fmt(sq)} Z M{fmt(ci)} Z" fill="#3A3A3A" fill-rule="evenodd" stroke="#231F20" stroke-width=".8"/>')
    for x, y in ((-a + 3, -a + 3), (a - 3, -a + 3), (-a + 3, a - 3), (a - 3, a - 3)):
        s.ell('z', (x, y, z), 1.4, '#111', stroke=None, n=10)


@icone(ACTION, 'pompe', 'Pompe à eau', mag=1.25)
def _(s):
    s.wire((0, -8, 20), (-6, -16, 24), (-14, -22, 6), (-20, -26, 1), '#E53935', 1.2)
    s.cyl('z', (0, 0, 0), 12, 22, '#2B2B2B', capcol='#3A3A3A')
    s.cyl('x', (11, 4, 6), 3.4, 10, '#3A3A3A')
    s.cyl('z', (-4, 4, 22), 3.4, 10, '#3A3A3A')


@icone(ACTION, 'electrovanne', 'Électrovanne', mag=1.15)
def _(s):
    s.wire((0, -8, 34), (-6, -16, 36), (-14, -24, 10), (-22, -28, 1), '#1E1E1E', 2)
    hexa = [(7 * math.cos(math.radians(a)), 7 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
    s.cyl('x', (-28, 0, 8), 6, 8, '#C9A227')
    s.box(-20, -9, 0, 40, 18, 16, '#D4AF37')
    s.cyl('x', (20, 0, 8), 6, 8, '#C9A227', capcol='#5A4500')
    s.cyl('z', (0, 0, 16), 10, 20, '#2B2B2B', capcol='#3A3A3A')
    s.cyl('z', (0, 0, 36), 3, 2, SILVER)


@icone(ACTION, 'solenoide', 'Solénoïde (électro-aimant à noyau)', mag=1.3)
def _(s):
    s.wire((-16, 4, 8), (-24, 4, 8), (-26, 14, 2), (-32, 20, 1), '#E53935', 1.2)
    s.box(-16, -9, 0, 28, 18, 18, '#B0B6BC')
    s.cyl('x', (-12, 0, 9), 7, 20, COPPER, cap=False)
    s.box(-16, 9, 0, 28, 1, 18, '#B0B6BC', top='#C9CED4')
    s.cyl('x', (12, 0, 9), 3, 12, '#D8DCE0')
    s.cyl('x', (24, 0, 9), 5, 2, '#D8DCE0')


@icone(ACTION, 'vibreur', 'Moteur vibreur', mag=2.0)
def _(s):
    s.wire((4, -2, 1), (10, -2, 1), (12, -8, .5), (16, -12, 0), '#E53935', 1)
    s.wire((4, 2, 1), (10, 2, 1), (14, 4, .5), (18, 4, 0), '#1E88E5', 1)
    s.cyl('z', (0, 0, 0), 6, 3, SILVER, capcol='#D9DEE3')


@icone(ACTION, 'module-peltier', 'Module Peltier', mag=1.15)
def _(s):
    s.wire((-4, 20, 4), (-4, 28, 4), (-8, 34, 1), (-14, 38, 0), '#E53935', 1.4)
    s.wire((4, 20, 4), (4, 28, 4), (8, 34, 1), (12, 38, 0), '#1E1E1E', 1.4)
    s.box(-20, -20, 0, 40, 40, 2, '#F5F5F5')
    s.box(-19, -19, 2, 38, 38, 3, '#3A3A3A')
    for x in range(-16, 18, 4):
        s.seg((x, 19, 2.5), (x, 19, 4.5), '#9E9E9E', w=1)
    s.box(-20, -20, 5, 40, 40, 2, '#F5F5F5')
    s.text('z', (0, 0, 7), 'TEC1-12706', 4, '#9E9E9E')


@icone(ACTION, 'cartouche-chauffante', 'Cartouche chauffante', mag=1.2)
def _(s):
    s.wire((-24, -1, 5), (-32, -1, 5), (-34, 8, 2), (-40, 14, 1), '#F5F5F5', 1.2)
    s.wire((-24, 1, 5), (-32, 1, 5), (-36, 4, 2), (-42, 6, 1), '#F5F5F5', 1.2)
    s.cyl('x', (-24, 0, 5), 5, 48, '#C9CED4')
    s.text('f', (0, 3.5, 7), '12V 40W', 2.6, '#455A64') if False else None


@icone(ACTION, 'electroaimant', 'Électroaimant', mag=1.3)
def _(s):
    s.wire((-3, 0, 20), (-6, 0, 30), (-16, 6, 12), (-22, 12, 1), '#E53935', 1.2)
    s.wire((3, 0, 20), (6, 0, 30), (12, 14, 10), (16, 22, 1), '#1E1E1E', 1.2)
    s.cyl('z', (0, 0, 0), 14, 18, '#C9CED4', capcol='#B0B6BC')
    s.ring('z', (0, 0, 18), 9, 6, '#7F8790', stroke=None)
    s.ell('z', (0, 0, 18), 2.4, '#3A3A3A')


@icone(ACTION, 'verin-electrique', 'Vérin électrique', mag=1.0)
def _(s):
    s.cyl('x', (-40, -10, 8), 7, 16, '#C9CED4')
    s.box(-28, -12, 1, 8, 24, 14, '#5E646B')
    s.cyl('x', (-20, 4, 8), 7, 44, '#90A4AE')
    s.cyl('x', (24, 4, 8), 3, 16, '#D8DCE0')
    s.cyl('y', (40, 0, 8), 3.4, 8, '#B0B6BC')


@icone(ACTION, 'moteur-triphase', 'Moteur asynchrone triphasé', mag=.95)
def _(s):
    s.box(-24, -16, 0, 48, 32, 6, '#2F5F8F')
    s.cyl('x', (-34, 0, 20), 15, 8, '#2F5F8F')
    s.cyl('x', (-26, 0, 20), 17, 44, '#3B6FA3', cap=False)
    for x in range(-24, 18, 4):
        s.cyl('x', (x, 0, 20), 18, 1.4, '#2F5F8F', cap=False, sw=.4)
    s.box(-6, -8, 36, 16, 16, 8, '#3B6FA3')
    s.cyl('x', (18, 0, 20), 16, 2, '#2F5F8F', capcol='#284F77')
    s.cyl('x', (20, 0, 20), 5, 3, '#B0B6BC')
    s.cyl('x', (23, 0, 20), 2.6, 12, '#D8DCE0')


@icone(ACTION, 'sirene', 'Sirène', mag=1.15)
def _(s):
    s.box(-10, -14, 0, 20, 14, 6, '#5E646B')
    s.box(-3, -8, 6, 6, 4, 14, '#5E646B')
    s.cone('y', (0, -4, 26), 6, 16, 18, '#E53935', capcol='#2B2B2B')
    s.ring('y', (0, 14, 26), 16, 12, '#E53935')


# =============================================================================
# MESURE ET ATELIER
# =============================================================================

@icone(ATELIER, 'multimetre', 'Multimètre', mag=1.0)
def _(s):
    s.wire((8, 30, 4), (14, 38, 4), (24, 36, 1), (30, 30, 0), '#E53935', 1.6)
    s.wire((0, 30, 4), (2, 40, 4), (-6, 44, 1), (-12, 42, 0), '#1E1E1E', 1.6)
    s.box(-20, -32, 0, 40, 64, 12, '#FBC02D')
    s.box(-17, -29, 12, 34, 58, 1.5, '#37474F')
    s.poly([(-13, -25, 13.5), (13, -25, 13.5), (13, -8, 13.5), (-13, -8, 13.5)], '#B0BEC5')
    s.text('z', (0, -16.5, 13.5), '12.34', 7, '#263238')
    s.cyl('z', (0, 4, 13.5), 9, 3, '#2B2B2B', capcol='#3A3A3A')
    s.seg((0, 4, 16.5), (-6, -2, 16.5), '#FFFFFF', w=1.2)
    for x, c in ((-10, '#2B2B2B'), (0, '#2B2B2B'), (10, '#E53935')):
        s.ell('z', (x, 22, 13.5), 2.2, c, sw=.5)


@icone(ATELIER, 'oscilloscope', 'Oscilloscope', mag=.95)
def _(s):
    s.box(-32, -18, 0, 64, 36, 36, '#ECEFF1')
    s.poly([(-28, 18, 6), (6, 18, 6), (6, 18, 32), (-28, 18, 32)], '#0D1B2A')
    pts = [(-27 + i * .85, 18.05, 19 + 7 * math.sin(i * .35)) for i in range(40)]
    s.polyline(pts, '#FFEB3B', w=1)
    pts = [(-27 + i * .85, 18.05, 12 + (3 if (i // 6) % 2 else -3)) for i in range(40)]
    s.polyline(pts, '#4DD0E1', w=.8)
    for i in range(3):
        for j in range(2):
            s.cyl('y', (12 + i * 6, 18, 24 - j * 9), 2.2, 2, '#455A64', capcol='#607D8B')
    for i in range(2):
        s.cyl('y', (14 + i * 9, 18, 8), 2.4, 3, '#90A4AE')


@icone(ATELIER, 'generateur-fonctions', 'Générateur de fonctions', mag=.95)
def _(s):
    s.box(-32, -20, 0, 64, 40, 22, '#455A64')
    s.poly([(-28, 20, 8), (0, 20, 8), (0, 20, 18), (-28, 20, 18)], '#0D1B2A')
    s.text('y', (-14, 20, 13), '1.000 kHz', 4.2, '#69F0AE')
    s.cyl('y', (10, 20, 13), 5, 3, '#2B2B2B', capcol='#3A3A3A')
    for x in (20, 27):
        s.cyl('y', (x, 20, 8), 2.4, 3, SILVER)


@icone(ATELIER, 'analyseur-logique', 'Analyseur logique', mag=1.2)
def _(s):
    cols = ['#1E1E1E', '#7B4A1E', '#E53935', '#FF9800', '#FDD835', '#43A047', '#1E88E5', '#8E24AA']
    for i, c in enumerate(cols):
        y = -10.5 + i * 3
        s.wire((14, y, 3), (24, y, 3), (28, y * 1.8, 1), (34, y * 2.2, 0), c, 1.1)
    s.box(-14, -12, 0, 28, 24, 7, '#2B2B2B')
    s.text('z', (0, 0, 7), 'LOGIC 8CH', 3.6, '#BDBDBD')
    s.box(-18, -4, 1, 4, 8, 4, SILVER)


@icone(ATELIER, 'fer-a-souder', 'Fer à souder', mag=1.0)
def _(s):
    s.wire((-36, 0, 5), (-44, 0, 5), (-46, 12, 2), (-48, 22, 1), '#2B2B2B', 2.4)
    s.cyl('x', (-36, 0, 5), 4.5, 24, '#1E88E5')
    s.cyl('x', (-12, 0, 5), 5, 12, '#2B2B2B', cap=False)
    s.cyl('x', (0, 0, 5), 2.4, 22, '#C9CED4', cap=False)
    s.cone('x', (22, 0, 5), 2, .3, 10, '#9AA3AD')


@icone(ATELIER, 'station-soudage', 'Station de soudage', mag=.95)
def _(s):
    s.box(-34, -14, 0, 30, 28, 20, '#455A64')
    s.poly([(-30, 14, 10), (-10, 14, 10), (-10, 14, 17), (-30, 14, 17)], '#0D1B2A')
    s.text('y', (-20, 14, 13.5), '350°C', 4.2, '#FF5252')
    s.cyl('y', (-20, 14, 5), 3, 2, '#2B2B2B')
    s.box(4, -8, 0, 22, 16, 3, '#2B2B2B')
    pts = []
    for i in range(36):
        a = i * .7
        pts.append((15 + 4 * math.cos(a), 4 * math.sin(a), 3 + i * .5 + (math.cos(a) + 1) * 2))
    s.polyline(pts, '#B0B6BC', w=1.1, outline=True)
    s.wire((-4, 0, 14), (0, 0, 26), (2, -4, 30), (6, -2, 30), '#2B2B2B', 1.8)


@icone(ATELIER, 'pince-amperemetrique', 'Pince ampèremétrique', mag=1.05)
def _(s):
    s.box(-11, -6, 0, 22, 12, 42, '#FBC02D')
    s.poly([(-8, 6, 24), (8, 6, 24), (8, 6, 36), (-8, 6, 36)], '#B0BEC5')
    s.text('y', (0, 6, 30), '12.5A', 4.6, '#263238')
    s.cyl('y', (0, 6, 14), 5, 2, '#2B2B2B')
    s.cyl('y', (0, -4, 56), 15, 8, '#2B2B2B', cap=False)
    s.ring('y', (0, 4, 56), 15, 9, '#3A3A3A')


@icone(ATELIER, 'programmateur', 'Programmateur de microcontrôleur', mag=1.2)
def _(s):
    for i in range(6):
        y = -5 + i * 2
        s.wire((18, y, 3), (26, y, 3), (28, y + 8, 1), (34, y + 12, 0), '#B0B0B0' if i else '#E53935', 1.4)
    s.box(-28, -6, 1, 10, 12, 5, SILVER)
    s.box(-18, -8, 0, 32, 16, 8, '#90A4AE')
    s.text('z', (-2, 0, 8), 'ST-LINK', 4, '#263238')
    s.box(14, -7, 1, 6, 14, 6, '#2B2B2B')


@icone(ATELIER, 'imprimante-3d', 'Imprimante 3D', mag=.85)
def _(s):
    col = '#37474F'
    s.box(-30, -30, 0, 60, 60, 6, '#263238')
    for x, y in ((-28, -28), (28, -28)):
        s.seg((x, y, 6), (x, y, 70), col, w=2.2, outline=True)
    s.seg((-28, -28, 70), (28, -28, 70), col, w=2.2, outline=True)
    s.box(-24, -20, 14, 48, 44, 2, '#B0BEC5', top='#ECEFF1')
    s.cbox(0, 0, 16, 16, 16, 10, '#FF7043')
    s.seg((-28, -28, 48), (28, -28, 48), '#90A4AE', w=1.6, outline=True)
    s.cbox(6, -26, 38, 10, 8, 12, '#E53935')
    s.cyl('z', (6, -24, 34), 1.6, 4, '#C9A227')
    s.cyl('y', (0, -40, 80), 12, 6, '#43A047')


@icone(ATELIER, 'testeur-tension', 'Testeur de tension (VAT)', mag=1.1)
def _(s):
    s.wire((8, 8, 3), (20, 16, 3), (8, 30, 2), (-12, 30, 2), '#E53935', 1.4)
    s.box(-10, -5, 0, 20, 10, 10, '#2B2B2B')
    s.box(-10, -5, 10, 20, 10, 36, '#FBC02D')
    for i, (lab, on) in enumerate((('12', 1), ('24', 1), ('50', 1), ('120', 0), ('230', 0), ('400', 0))):
        s.ell('y', (-4, 5, 40 - i * 4), 1.2, '#E53935' if on else '#5A1010', stroke=None, n=10)
        s.text('y', (3, 5, 40 - i * 4), lab, 2.6, '#2B2B2B')
    s.cyl('z', (0, 0, 46), 2, 10, '#2B2B2B')
    s.cyl('z', (0, 0, 56), .8, 5, SILVER)


# =============================================================================
# Grossissement des petits composants (lisibilité sur la tuile)
# =============================================================================
MAGS = {
    'resistance': 1.3, 'resistance-cms': 1.3, 'potentiometre': 1.4, 'bouton-rotatif': 1.4, 'ajustable': 1.6,
    'condensateur-ceramique': 1.7, 'varistance': 1.6, 'thermistance': 1.8, 'condensateur-electrolytique': 1.3,
    'condensateur-film': 1.5, 'supercondensateur': 1.3, 'bobine-torique': 1.3, 'inductance-cms': 1.4,
    'transformateur': 1.15, 'quartz': 1.7, 'fusible-verre': 1.3, 'fusible-lame': 1.7, 'relais': 1.3,
    'diode': 1.3, 'diode-zener': 1.3, 'pont-redresseur': 1.4, 'led-rouge': 1.7, 'led-verte': 1.7, 'led-bleue': 1.7,
    'led-jaune': 1.7, 'led-blanche': 1.7, 'led-rgb': 1.7, 'led-cms': 1.7, 'led-puissance': 1.4, 'transistor-to92': 1.8,
    'mosfet': 1.5, 'regulateur-7805': 1.5, 'triac': 1.5, 'regulateur-lm317': 1.5, 'ne555': 1.6, 'ampli-op': 1.6,
    'optocoupleur': 1.8, 'registre-74hc595': 1.4, 'driver-uln2003': 1.4, 'atmega328': 1.1, 'microcontroleur-qfp': 1.1,
    'photoresistance': 1.8, 'recepteur-ir': 1.8, 'dissipateur': 1.2,
    'arduino-uno': 1.05, 'arduino-nano': 1.3, 'esp32': 1.25, 'esp8266': 1.25, 'esp01': 1.3, 'raspberry-pico': 1.3,
    'stm32-bluepill': 1.3,
}
REG[:] = [(c, i, n, f, MAGS.get(i[5:], m)) for c, i, n, f, m in REG]


# =============================================================================
# DOMAINES INFORMATIQUE, RÉSEAU, IA, TRAFIC, VIDÉO : outils communs
# =============================================================================
from iso import SW, P, fmt, hull, mix  # noqa: E402

RESEAU = 'Réseau et télécoms'
SALLE = 'Salle informatique et serveurs'
IA = 'IA, ML et Deep Learning'
LOGICIEL = 'Logiciel et architecture'
TRAFIC = 'Trafic, routes et véhicules'
VIDEO = 'Caméras et sûreté'


def fy(s, x0, x1, z0, z1, y, col, stroke=OUT, sw=SW):
    """Rectangle posé sur une face avant (normale +y)."""
    s.poly([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], col, stroke=stroke, sw=sw)


def fx(s, y0, y1, z0, z1, x, col, stroke=OUT, sw=SW):
    """Rectangle posé sur une face droite (normale +x)."""
    s.poly([(x, y0, z0), (x, y1, z0), (x, y1, z1), (x, y0, z1)], col, stroke=stroke, sw=sw)


def fz(s, x0, x1, y0, y1, z, col, stroke=OUT, sw=SW):
    """Rectangle posé à plat."""
    s.poly([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], col, stroke=stroke, sw=sw)


def ngon(cx, cz, r, n, rot=0.0):
    return [(cx + r * math.cos(math.radians(rot + 360 * i / n)), cz + r * math.sin(math.radians(rot + 360 * i / n)))
            for i in range(n)]


def rrect(x0, z0, x1, z1, r, n=4):
    pts = []
    for cx, cz, a0 in ((x1 - r, z0 + r, -90), (x1 - r, z1 - r, 0), (x0 + r, z1 - r, 90), (x0 + r, z0 + r, 180)):
        for k in range(n + 1):
            a = math.radians(a0 + 90 * k / n)
            pts.append((cx + r * math.cos(a), cz + r * math.sin(a)))
    return pts


def slab_y(s, pts, y0, t, col, front=None):
    """Plaque verticale : profil (x, z) extrudé de y0 à y0+t, face avant vers +y."""
    if sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1])) < 0:
        pts = pts[::-1]
    smooth = len(pts) > 8
    for p, q in zip(pts, pts[1:] + pts[:1]):
        nx, nz = q[1] - p[1], -(q[0] - p[0])
        if nx > 1e-9 or nz > 1e-9:
            c = light(col, .25) if nz >= abs(nx) else dark(col, .3)
            s.poly([(p[0], y0, p[1]), (q[0], y0, q[1]), (q[0], y0 + t, q[1]), (p[0], y0 + t, p[1])], c,
                   stroke=c if smooth else OUT, sw=.4 if smooth else SW)
    s.poly([(x, y0 + t, z) for x, z in pts], front or col)
    if smooth:
        h = hull([P(x, y, z) for x, z in pts for y in (y0, y0 + t)])
        s.path2(h, 'none')


def leds_y(s, xs, y, z, cols, r=.8):
    for i, x in enumerate(xs):
        s.ell('y', (x, y + .05, z), r, cols[i % len(cols)], stroke=None, n=10)


def ports_y(s, x0, y, z, n, pitch=4.0, w=3.0, h=2.6, col='#141414', rows=1, dz=3.6):
    for r in range(rows):
        for i in range(n):
            fy(s, x0 + i * pitch, x0 + i * pitch + w, z + r * dz, z + r * dz + h, y + .05, col, stroke=None)


def wifi_y(s, cx, cy, cz, col='#1E88E5', k=3, r0=3.5, step=3.2, w=1.5):
    for i in range(k):
        r = r0 + i * step
        s.polyline([(cx + r * math.cos(math.radians(a)), cy, cz + r * math.sin(math.radians(a)))
                    for a in range(40, 141, 10)], col, w=w)
    s.ell('y', (cx, cy, cz), 1.3, col, stroke=None, n=10)


def person(s, x, y, col='#1E88E5', k=1.0, skin='#F1C27D', legs='#37474F'):
    for dy in (-1.6 * k, 1.6 * k):
        s.cyl('z', (x, y + dy, 0), 1.6 * k, 11 * k, legs, n=16)
    s.cyl('z', (x, y, 10 * k), 4.4 * k, 11 * k, col, n=24)
    s.sphere((x, y, 25 * k), 3.6 * k, skin)


def pole(s, x, y, h, r=1.5, col='#8A939C', z0=0):
    s.cyl('z', (x, y, z0), r, h, col, n=18)


def monitor(s, cx, cy, w, h, z0=0, col='#1E1E1E', scr='#0D1B2A', stand=True):
    """Écran sur pied, dalle tournée vers +y. Renvoie (x0, x1, z0, z1, y) de la zone d'affichage."""
    if stand:
        s.cbox(cx, cy - 1, z0, w * .4, 8, 1.4, col)
        s.cbox(cx, cy - 2, z0 + 1.4, 3, 2, 6, col)
    zb = z0 + (7.4 if stand else 0)
    s.box(cx - w / 2, cy - 1.5, zb, w, 3, h, col)
    fy(s, cx - w / 2 + 1.2, cx + w / 2 - 1.2, zb + 1.2, zb + h - 1.2, cy + 1.5, scr)
    return cx - w / 2 + 1.2, cx + w / 2 - 1.2, zb + 1.2, zb + h - 1.2, cy + 1.55


def doc_y(s, cx, cy, w, h, z0=0, col='#FFFFFF', t=1.6):
    x0, x1, z1 = cx - w / 2, cx + w / 2, z0 + h
    slab_y(s, [(x0, z0), (x1, z0), (x1, z1 - 5), (x1 - 5, z1), (x0, z1)], cy, t, col)
    s.poly([(x1 - 5, cy + t, z1), (x1 - 5, cy + t, z1 - 5), (x1, cy + t, z1 - 5)], dark(col, .12))
    return x0, x1, z0, z1, cy + t + .05


def lines_y(s, x0, x1, z_top, n, y, cols=('#9E9E9E',), gap=3.4, w=1.1, indent=()):
    for i in range(n):
        xi = x0 + (indent[i % len(indent)] if indent else 0)
        xe = x1 - (i * 7 % 9)
        s.seg((xi, y, z_top - i * gap), (max(xe, xi + 3), y, z_top - i * gap), cols[i % len(cols)], w=w, cap='butt')


# =============================================================================
# RÉSEAU ET TÉLÉCOMS
# =============================================================================

@icone(RESEAU, 'routeur-wifi', 'Routeur Wi-Fi', mag=1.2)
def _(s):
    s.box(-20, -11, 0, 40, 22, 8, '#2B2F33', top='#3A3F45')
    leds_y(s, [-14 + i * 3.2 for i in range(6)], 11, 4, ['#43A047', '#43A047', '#1E88E5', '#43A047', '#FFB300', '#43A047'])
    ports_y(s, 4, 11, 2.4, 4, pitch=3.8, w=3, h=3.4, col='#FFB300' if False else '#141414')
    for x, a in ((-15, -12), (0, 0), (15, 12)):
        s.seg((x, -8, 8), (x + a * .35, -8, 34), '#2B2F33', w=3.2, outline=True)
    wifi_y(s, 0, 11, 16, '#1E88E5')


@icone(RESEAU, 'routeur-4g', 'Routeur 4G / 5G', mag=1.25)
def _(s):
    s.box(-16, -10, 0, 32, 20, 9, '#ECEFF1')
    fy(s, -12, -2, 3, 6.5, 10, '#263238')
    s.text('y', (-7, 10.1, 4.8), '5G', 2.6, '#69F0AE')
    leds_y(s, [2, 5, 8, 11], 10, 6, ['#43A047', '#43A047', '#1E88E5', '#FFB300'])
    for x in (-12, 12):
        s.cyl('z', (x, -7, 9), 1.8, 24, '#2B2F33', capcol='#3A3F45')


@icone(RESEAU, 'switch-24', 'Commutateur 24 ports', mag=1.05)
def _(s):
    s.box(-36, -16, 0, 72, 32, 7, '#4A5560', top='#5D6973')
    ports_y(s, -31, 16, .9, 12, pitch=4.2, w=3.4, h=2.3, rows=2, dz=2.8)
    ports_y(s, 22, 16, 1.4, 2, pitch=5, w=4, h=4, col='#7F8790')
    leds_y(s, [-31 + i * 4.2 + 1.7 for i in range(12)], 16, 6.4, ['#43A047', '#FFB300'], r=.5)
    s.text('z', (-20, 0, 7), 'SWITCH 24', 4, '#C9D1D8')


@icone(RESEAU, 'switch-48', 'Commutateur 48 ports PoE', mag=1.0)
def _(s):
    s.box(-40, -18, 0, 80, 36, 12, '#1F3A5F', top='#2A4C78')
    for row in range(4):
        ports_y(s, -36, 18, 1 + row * 2.7, 12, pitch=4.4, w=3.6, h=2.2)
    for i in range(4):
        fy(s, 20 + i * 4.6, 23.8 + i * 4.6, 3, 8, 18.05, '#7F8790', stroke=None)
    leds_y(s, [16], 18, 10, ['#43A047'])
    s.text('z', (-10, 0, 12), '48 × PoE+', 5, '#C9D1D8')


@icone(RESEAU, 'point-acces-wifi', "Point d'accès Wi-Fi", mag=1.35)
def _(s):
    s.cyl('z', (0, 0, 0), 15, 4, '#F5F5F5', capcol='#FFFFFF')
    s.ell('z', (0, 0, 4), 11, 'none', stroke='#E0E0E0')
    s.ell('z', (0, 6, 4), 1.2, '#1E88E5', stroke=None, n=12)
    wifi_y(s, 0, 0, 12, '#1E88E5')


@icone(RESEAU, 'repeteur-wifi', 'Répéteur Wi-Fi', mag=1.5)
def _(s):
    s.box(-8, -4, 0, 16, 8, 20, '#F5F5F5')
    for x in (-3, 3):
        s.cyl('y', (x, -8, 7), .9, 4, SILVER)
    leds_y(s, [-3, 0, 3], 4, 15, ['#43A047', '#1E88E5', '#1E88E5'])
    wifi_y(s, 0, 4, 22, '#1E88E5', k=2)


@icone(RESEAU, 'box-internet', 'Box internet / modem', mag=1.3)
def _(s):
    s.box(-15, -8, 0, 30, 16, 2, '#1A1A1A')
    s.box(-13, -5, 2, 26, 10, 30, '#263238', top='#37474F')
    leds_y(s, [-7, -3, 1, 5], 5, 26, ['#43A047', '#43A047', '#1E88E5', '#FFB300'])
    s.text('y', (0, 5, 14), 'FIBRE', 4, '#B0BEC5')


@icone(RESEAU, 'pare-feu', 'Pare-feu (appliance)', mag=1.1)
def _(s):
    s.box(-28, -16, 0, 56, 32, 10, '#C62828', top='#E53935')
    ports_y(s, -24, 16, 2.5, 8, pitch=4.2, w=3.4, h=3.2)
    leds_y(s, [12, 15, 18], 16, 6, ['#43A047', '#43A047', '#FFB300'])
    for z in (2.5, 5, 7.5):
        s.seg((-28, -16 + 0, z), (-28, 16, z), '#8E1B1B', w=.5) if False else None
    bricks = [(-24, -12), (-12, -12), (0, -12), (12, -12), (-18, -4), (-6, -4), (6, -4), (18, -4), (-24, 4),
              (-12, 4), (0, 4), (12, 4)]
    for x, y in bricks:
        fz(s, x, x + 11, y, y + 7, 10, '#EF5350', stroke='#8E1B1B', sw=.5)
    s.text('y', (20, 16, 2.6), 'FW', 3, '#FFCDD2')


@icone(RESEAU, 'panneau-brassage', 'Panneau de brassage', mag=1.05)
def _(s):
    s.box(-38, -6, 0, 76, 12, 9, '#3A3F45', top='#4A5057')
    ports_y(s, -34, 6, 3, 16, pitch=4.3, w=3.4, h=3.2)
    cols = ['#1E88E5', '#FDD835', '#43A047', '#E53935', '#8E24AA', '#FB8C00']
    for i in range(16):
        if i % 3 == 2:
            continue
        x = -32.3 + i * 4.3
        c = cols[i % len(cols)]
        s.cbox(x, 7.5, 3.2, 2.6, 3, 3.2, c, sw=.4)
        s.wire((x, 9, 4.8), (x, 16, 4.8), (x + 4, 18, -2), (x + 6, 22, -6), c, 1.3)


@icone(RESEAU, 'baie-reseau-murale', 'Baie réseau murale', mag=1.05)
def _(s):
    s.box(-24, -16, 0, 48, 32, 40, '#2B2F33', top='#3A3F45')
    fy(s, -22, 22, 2, 38, 16, '#1A1D20')
    s.box(-20, 10, 28, 40, 6, 5, '#4A5560')
    ports_y(s, -18, 16, 29, 12, pitch=3, w=2.2, h=2.6)
    s.box(-20, 10, 20, 40, 6, 5, '#3A3F45')
    ports_y(s, -18, 16, 21, 12, pitch=3, w=2.2, h=2.6)
    s.box(-20, 10, 8, 40, 6, 7, '#5D6973')
    leds_y(s, [-14, -10], 16, 11.5, ['#43A047', '#1E88E5'])
    s.poly([(-22, 16.3, 2), (22, 16.3, 2), (22, 16.3, 38), (-22, 16.3, 38)], '#9FD3F2',
           extra=' fill-opacity=".18"')
    s.box(19, 16.3, 16, 2, 1.4, 8, '#B0B6BC')


@icone(RESEAU, 'jarretiere-optique', 'Jarretière fibre optique', mag=1.3)
def _(s):
    s.wire((-14, -3, 4), (4, -3, 22), (10, 12, 14), (24, 4, 4), '#FFB300', 1.8)
    s.wire((-14, 3, 4), (6, 3, 24), (14, 16, 12), (24, 10, 4), '#FFB300', 1.8)
    for y in (-3, 3):
        s.cbox(-20, y, 2, 10, 4, 4, '#1E88E5')
        s.cyl('x', (-28, y, 4), .9, 3, '#ECEFF1')
    for y in (4, 10):
        s.cbox(29, y, 2, 10, 4, 4, '#1E88E5')
    s.ell('x', (-28, -3, 4), 1.4, '#FFF59D', stroke=None, n=10)


@icone(RESEAU, 'convertisseur-media', 'Convertisseur média fibre / cuivre', mag=1.35)
def _(s):
    s.box(-14, -10, 0, 28, 20, 8, '#90A4AE')
    fy(s, -11, -5, 2, 6, 10, '#141414')
    fy(s, -2, 6, 2.5, 5.5, 10, '#1E88E5')
    leds_y(s, [9, 11.5], 10, 5, ['#43A047', '#FFB300'])
    s.wire((2, 12, 4), (2, 20, 4), (6, 24, 1), (12, 28, 0), '#FFB300', 1.4)


@icone(RESEAU, 'module-sfp', 'Module SFP', mag=1.7)
def _(s):
    s.box(-14, -3.5, 0, 26, 7, 4, '#C9CED4')
    s.box(12, -3.5, .4, 2, 7, 3.2, '#1A1A1A')
    s.seg((-14, -2.5, 2), (-20, -2.5, 2), '#1E88E5', w=1.4, outline=True)
    s.seg((-14, 2.5, 2), (-20, 2.5, 2), '#1E88E5', w=1.4, outline=True)
    s.seg((-20, -2.5, 2), (-20, 2.5, 2), '#1E88E5', w=1.4, outline=True)
    s.text('z', (-2, 0, 4), 'SFP+', 3, '#455A64')


@icone(RESEAU, 'injecteur-poe', 'Injecteur PoE', mag=1.4)
def _(s):
    s.wire((-14, 0, 3), (-22, 0, 3), (-24, 10, 1), (-30, 16, 0), '#1E1E1E', 1.8)
    s.box(-14, -8, 0, 28, 16, 7, '#2B2F33', top='#3A3F45')
    fy(s, -8, -3, 1.5, 5, 8, '#141414')
    fy(s, 3, 8, 1.5, 5, 8, '#141414')
    leds_y(s, [11], 8, 3.5, ['#43A047'])
    s.text('z', (0, 0, 7), 'PoE', 4, '#B0BEC5')


@icone(RESEAU, 'antenne-relais', 'Antenne relais 4G / 5G', mag=.7)
def _(s):
    s.cast = .3
    s.cbox(0, 0, 0, 14, 14, 3, '#9E9E9E')
    s.cone('z', (0, 0, 3), 4, 2.4, 96, '#ECEFF1')
    for a in (-30, 90, 210):
        r = math.radians(a)
        x, y = 5 * math.cos(r), 5 * math.sin(r)
        s.box(x - 2.6, y - 2.6, 72, 5.2, 5.2, 22, '#F5F5F5')
    s.cyl('y', (0, 2, 66), 5, 2.4, '#ECEFF1', capcol='#CFD8DC')
    for x in (-24, 24):
        pass


@icone(RESEAU, 'antenne-parabolique', 'Antenne parabolique', mag=1.05)
def _(s):
    s.cbox(0, 0, 0, 16, 16, 2, '#9E9E9E')
    s.cyl('z', (0, 0, 2), 2, 18, '#9E9E9E')
    s.cone('x', (-2, 0, 26), 4, 20, 6, '#ECEFF1', capcol='#CFD8DC')
    s.seg((4, 0, 26), (18, 0, 26), '#9E9E9E', w=1.4, outline=True)
    s.cbox(19, 0, 24, 4, 4, 4, '#455A64')


@icone(RESEAU, 'satellite', 'Satellite de télécommunication', mag=.95)
def _(s):
    s.cast = .4
    for y0 in (-40, 10):
        s.box(-10, y0, 30, 20, 30, 1.4, '#1C3D7A', top='#2B55A3')
        for k in range(1, 5):
            s.seg((-10, y0 + k * 6, 31.4), (10, y0 + k * 6, 31.4), '#5C7FBF', w=.5)
    s.seg((0, -10, 31), (0, 10, 31), '#9E9E9E', w=1.4, outline=True)
    s.cbox(0, 0, 22, 16, 16, 18, '#D4AF37', top='#E6C65C')
    s.cone('z', (0, 0, 40), 2, 9, 4, '#ECEFF1')


@icone(RESEAU, 'internet', 'Internet (globe)', mag=1.2)
def _(s):
    s.cast = .6
    s.sphere((0, 0, 22), 20, '#1E88E5')
    for z, r in ((22, 15.5), (29.5, 13.4), (14.5, 13.4)):
        s.ell('z', (0, 0, z), r, 'none', stroke='#BBDEFB', sw=.7)
    for k in (-1, 0, 1):
        a = math.radians(45 + k * 35)
        s.polyline([(15.5 * math.cos(t) * math.cos(a), 15.5 * math.cos(t) * math.sin(a), 22 + 15.5 * math.sin(t))
                    for t in [math.radians(v) for v in range(-80, 81, 10)]], '#BBDEFB', w=.7)


@icone(RESEAU, 'telephone-ip', 'Téléphone IP', mag=1.3)
def _(s):
    s.poly([(-18, -12, 0), (18, -12, 0), (18, 12, 0), (-18, 12, 0)], '#263238', track=True)
    slab = [(-12, 0), (12, 0), (12, 6), (-12, 14)]
    s.box(-18, -12, 0, 36, 24, 5, '#263238', top='#37474F')
    s.poly([(-18, -12, 5), (18, -12, 5), (18, -12, 13), (-18, -12, 13)], '#263238')
    s.poly([(-18, -12, 13), (18, -12, 13), (18, 12, 5), (-18, 12, 5)], '#37474F')
    s.poly([(18, -12, 5), (18, -12, 13), (18, 12, 5)], '#1C2429')
    s.poly([(4, -9, 12.1), (15, -9, 12.1), (15, -2, 9.8), (4, -2, 9.8)], '#9FD3F2')
    for i in range(3):
        for j in range(3):
            x, y = 6 + i * 3.4, 2 + j * 3
            z = 13 - (y + 12) / 24 * 8 + .1
            s.ell('z', (x, y, z), .9, '#B0BEC5', stroke=None, n=10)
    s.stadium(-10, 0, 12.5, 18, 3.4, 3, '#2B2F33')


@icone(RESEAU, 'nas', 'Serveur de stockage NAS', mag=1.25)
def _(s):
    s.box(-12, -14, 0, 24, 28, 26, '#2B2F33', top='#3A3F45')
    for i in range(4):
        x = -10 + i * 5
        fy(s, x, x + 4.2, 4, 22, 14, '#1A1D20')
        leds_y(s, [x + 2.1], 14, 20, ['#43A047' if i < 3 else '#1E88E5'], r=.6)
    s.text('z', (0, 0, 26), 'NAS', 5, '#B0BEC5')


# =============================================================================
# SALLE INFORMATIQUE ET SERVEURS
# =============================================================================

def _server_unit(s, x0, y0, z, w, d, h, col='#2B2F33', bays=8, led='#43A047', vent=True):
    s.box(x0, y0, z, w, d, h, col, top=light(col, .15))
    yf = y0 + d
    bw = (w * .62) / bays
    for i in range(bays):
        xb = x0 + 2 + i * bw
        fy(s, xb + .3, xb + bw - .3, z + h * .2, z + h * .8, yf + .02, '#16181B', stroke=None)
        s.ell('y', (xb + bw - 1, yf + .06, z + h * .5), .45, led if i % 4 else '#1E88E5', stroke=None, n=8)
    if vent:
        for k in range(4):
            xv = x0 + w * .7 + k * 2.4
            fy(s, xv, xv + 1.2, z + h * .25, z + h * .75, yf + .02, '#16181B', stroke=None)


def _rack(s, x0=-16, y0=-18, w=32, d=36, h=84, col='#1E2226', fill=True, accent='#43A047'):
    s.box(x0, y0, 0, w, d, h, col, top=light(col, .12))
    yf = y0 + d
    fy(s, x0 + 2, x0 + w - 2, 2, h - 2, yf, '#0E1012')
    if fill:
        z = 4
        sizes = [3, 3, 6, 3, 3, 9, 3, 6, 3, 3, 9, 6]
        for i, u in enumerate(sizes):
            if z + u > h - 4:
                break
            fy(s, x0 + 3, x0 + w - 3, z, z + u - .5, yf + .03, '#3A3F45', stroke='#0E1012', sw=.4)
            leds_y(s, [x0 + 5, x0 + 7], yf + .04, z + u / 2 - .2, [accent, '#1E88E5'], r=.45)
            for k in range(5):
                xv = x0 + w * .5 + k * 2
                s.seg((xv, yf + .05, z + .8), (xv, yf + .05, z + u - 1.3), '#22262A', w=.5)
            z += u + .6


@icone(SALLE, 'baie-serveurs', 'Baie serveurs 42U', mag=.85)
def _(s):
    s.cast = .5
    _rack(s)


@icone(SALLE, 'rangee-baies', 'Rangée de baies (allée)', mag=.62)
def _(s):
    s.cast = .45
    for x0 in (-50, -16, 18):
        _rack(s, x0=x0, w=32)


@icone(SALLE, 'serveur-1u', 'Serveur rack 1U', mag=1.0)
def _(s):
    _server_unit(s, -36, -22, 0, 72, 44, 5, bays=10)
    s.text('z', (0, 0, 5), 'SERVEUR 1U', 4, '#8C96A0')


@icone(SALLE, 'serveur-2u', 'Serveur rack 2U', mag=1.0)
def _(s):
    _server_unit(s, -36, -22, 0, 72, 44, 10, bays=12)
    s.text('z', (0, 0, 10), 'SERVEUR 2U', 4, '#8C96A0')


@icone(SALLE, 'serveur-tour', 'Serveur tour', mag=1.15)
def _(s):
    s.box(-12, -20, 0, 24, 40, 40, '#2B2F33', top='#3A3F45')
    for i in range(4):
        fy(s, -9, 9, 4 + i * 5, 8.4 + i * 5, 20, '#16181B')
        leds_y(s, [7], 20, 6.2 + i * 5, ['#43A047'], r=.5)
    fy(s, -9, 9, 26, 36, 20, '#3A3F45')
    s.ell('y', (6, 20.06, 33), 1.3, '#1E88E5', stroke=None, n=10)


@icone(SALLE, 'chassis-lames', 'Châssis de serveurs lames', mag=1.0)
def _(s):
    s.box(-30, -20, 0, 60, 40, 34, '#2B2F33', top='#3A3F45')
    for i in range(12):
        x = -27 + i * 4.5
        fy(s, x, x + 4, 3, 31, 20, '#3A3F45', stroke='#16181B', sw=.4)
        leds_y(s, [x + 2], 20, 28, ['#43A047' if i % 5 else '#FFB300'], r=.5)
        s.seg((x + 2, 20.05, 6), (x + 2, 20.05, 24), '#22262A', w=.6)


@icone(SALLE, 'baie-stockage', 'Baie de stockage (SAN)', mag=1.0)
def _(s):
    s.box(-32, -20, 0, 64, 40, 22, '#1F3A5F', top='#2A4C78')
    for r in range(2):
        for i in range(12):
            x = -29 + i * 4.8
            fy(s, x, x + 4.3, 2.5 + r * 9.5, 10.5 + r * 9.5, 20, '#16181B')
            leds_y(s, [x + 2.1], 20, 9 + r * 9.5, ['#43A047' if (i + r) % 6 else '#1E88E5'], r=.5)
    s.text('z', (0, 0, 22), 'SAN', 6, '#90A4AE')


@icone(SALLE, 'climatisation-salle', 'Climatisation de précision', mag=.95)
def _(s):
    s.box(-20, -16, 0, 40, 32, 70, '#ECEFF1')
    fy(s, -16, 16, 40, 66, 16, '#D5DADF')
    for z in range(42, 66, 3):
        s.seg((-15, 16.05, z), (15, 16.05, z), '#9EA7B0', w=.8)
    fy(s, -16, 16, 4, 34, 16, '#E3E7EA')
    fy(s, -6, 6, 24, 30, 16.05, '#263238')
    s.text('y', (0, 16.1, 27), '21,0 °C', 3, '#69F0AE')
    for z in range(6, 20, 2):
        s.seg((-14, 16.05, z), (14, 16.05, z), '#B0B6BC', w=.5)


@icone(SALLE, 'console-kvm', 'Console KVM en baie', mag=1.05)
def _(s):
    s.box(-30, -20, 0, 60, 40, 4, '#2B2F33', top='#3A3F45')
    fz(s, -26, 26, -6, 16, 4, '#3A3F45')
    for r in range(4):
        for i in range(12):
            fz(s, -24 + i * 4, -21 + i * 4, -4 + r * 3.4, -1.6 + r * 3.4, 4.05, '#1A1A1A', stroke=None)
    s.poly([(-28, -20, 4), (28, -20, 4), (28, -24, 36), (-28, -24, 36)], '#2B2F33')
    s.poly([(-25, -20.4, 7), (25, -20.4, 7), (25, -23.6, 33), (-25, -23.6, 33)], '#1E88E5')
    s.text('y', (0, -21.8, 20), 'KVM', 6, '#E3F2FD') if False else None


@icone(SALLE, 'poste-de-travail', 'Poste de travail', mag=.95)
def _(s):
    s.box(-34, -18, 0, 68, 36, 24, '#C8A27A', top='#D9B48C')
    s.box(18, -14, 24, 12, 24, 26, '#2B2F33', top='#3A3F45')
    leds_y(s, [24], 10, 46, ['#1E88E5'])
    x0, x1, z0, z1, y = monitor(s, -6, -8, 38, 22, z0=24)
    fy(s, x0 + 2, x1 - 2, z1 - 4, z1 - 1.5, y, '#1E88E5', stroke=None)
    fy(s, x0 + 2, x0 + 12, z0 + 2, z1 - 6, y, '#263238', stroke=None)
    fy(s, x0 + 14, x1 - 2, z0 + 2, z1 - 6, y, '#37474F', stroke=None)
    s.box(-22, 2, 24, 30, 10, 1.4, '#ECEFF1')
    s.stadium(16, 8, 24, 2, 2, 1.4, '#ECEFF1')


@icone(SALLE, 'ecran', 'Écran / moniteur', mag=1.1)
def _(s):
    x0, x1, z0, z1, y = monitor(s, 0, 0, 52, 30)
    g = s.grad(P(x0, y, z1), P(x1, y, z0), '#000', [(0, '#1565C0'), (1, '#4FC3F7')])
    fy(s, x0, x1, z0, z1, y, g)


@icone(SALLE, 'ordinateur-portable', 'Ordinateur portable', mag=1.15)
def _(s):
    s.box(-22, -14, 0, 44, 28, 2, '#B0B6BC', top='#CFD4D9')
    fz(s, -18, 18, -11, 4, 2.02, '#3A3F45')
    for r in range(4):
        for i in range(12):
            fz(s, -17 + i * 3, -14.8 + i * 3, -10 + r * 3.6, -7.6 + r * 3.6, 2.05, '#1A1A1A', stroke=None)
    fz(s, -6, 6, 6, 12, 2.03, '#C2C7CC')
    s.poly([(-22, -14, 2), (22, -14, 2), (22, -20, 30), (-22, -20, 30)], '#B0B6BC')
    s.poly([(-20, -14.6, 4.5), (20, -14.6, 4.5), (20, -19.4, 28), (-20, -19.4, 28)], '#0D1B2A')
    s.poly([(-18, -14.8, 6), (0, -14.8, 6), (0, -18.6, 24), (-18, -18.6, 24)], '#1E88E5', stroke=None)


@icone(SALLE, 'unite-centrale', 'Unité centrale (PC)', mag=1.3)
def _(s):
    s.box(-9, -18, 0, 18, 36, 38, '#2B2F33', top='#3A3F45')
    fy(s, -7, 7, 30, 34, 18, '#16181B')
    s.ell('y', (0, 18.05, 24), 2, '#1E88E5', stroke='#0D47A1', n=16)
    fx(s, -16, 16, 3, 35, 9, '#5C6670')
    for k in range(5):
        s.seg((9.05, -12 + k * 5, 8), (9.05, -12 + k * 5, 30), '#3A3F45', w=1.6)


@icone(SALLE, 'clavier-souris', 'Clavier et souris', mag=1.3)
def _(s):
    s.box(-28, -9, 0, 44, 18, 2.4, '#2B2F33', top='#3A3F45')
    for r in range(4):
        for i in range(14):
            fz(s, -26.5 + i * 3, -24.2 + i * 3, -7.5 + r * 3.8, -5 + r * 3.8, 2.45, '#1A1D20', stroke=None)
    s.stadium(24, 0, 0, 5, 3.4, 3, '#2B2F33', top='#3A3F45')


@icone(SALLE, 'videoprojecteur', 'Vidéoprojecteur', mag=1.25)
def _(s):
    s.box(-18, -14, 0, 36, 28, 10, '#ECEFF1')
    s.cyl('y', (-8, 14, 5), 4.4, 2, '#2B2B2B', capcol='#1A1A1A')
    s.ell('y', (-8, 16.05, 5), 2.6, '#4FC3F7', stroke=None)
    for k in range(5):
        s.seg((4 + k * 2.4, 14.05, 2.5), (4 + k * 2.4, 14.05, 7.5), '#B0B6BC', w=1)
    s.cone('y', (-8, 16, 5), 2.6, 16, 30, '#FFF9C4', cap=False, stroke=None) if False else None


@icone(SALLE, 'disque-dur', 'Disque dur', mag=1.4)
def _(s):
    s.box(-11, -15, 0, 22, 30, 4, '#B0B6BC', top='#C9CED4')
    s.ell('z', (0, -3, 4), 8.5, '#D9DEE3')
    s.ell('z', (0, -3, 4.02), 1.6, '#9AA3AD')
    s.poly([(6, 9, 4.05), (8, 10, 4.05), (1, -2, 4.05), (-.4, -3, 4.05)], '#7F8790')
    for i in range(4):
        screw_head(s, -9 + (i % 2) * 18, -13 + (i // 2) * 26, 4, 1)
    fy(s, -9, 9, .8, 3, 15, '#1A1A1A')


@icone(SALLE, 'ssd', 'Disque SSD', mag=1.5)
def _(s):
    s.box(-10, -14, 0, 20, 28, 3, '#2B2F33', top='#3A3F45')
    fz(s, -8, 8, -10, 6, 3.02, '#D32F2F')
    s.text('z', (0, -2, 3.03), 'SSD', 4, '#FFFFFF')
    s.text('z', (0, 3, 3.03), '2 To', 2.6, '#FFCDD2')
    fy(s, -8, 6, .6, 2.4, 14, GOLD, stroke=None)


@icone(SALLE, 'ssd-nvme', 'SSD NVMe M.2', mag=1.6)
def _(s):
    board(s, -20, -5, 0, 40, 10, '#1E1E1E', t=1, holes=False)
    for x in (-14, -4, 6):
        s.box(x, -3.5, 1, 7, 7, 1.2, '#2B2B2B')
    for i in range(10):
        fz(s, 20 - .1, 22, -4 + i * .8, -3.6 + i * .8, 1.0, GOLD, stroke=None) if False else None
    fz(s, 20, 22, -4, 4, 1.01, GOLD)
    s.ell('z', (-19, 0, 1), 1.2, '#E8EBEE', stroke=OUT, n=12)


@icone(SALLE, 'cle-usb', 'Clé USB', mag=1.8)
def _(s):
    s.box(-3, -5, 0, 8, 10, 3, SILVER)
    s.box(-15, -6, 0, 13, 12, 4, '#1E88E5')
    s.ell('z', (-13, 0, 4), 1.2, '#0D47A1', stroke=None, n=10)


@icone(SALLE, 'cartouche-lto', 'Cartouche de sauvegarde LTO', mag=1.4)
def _(s):
    s.box(-14, -14, 0, 28, 28, 8, '#1E88E5', top='#42A5F5')
    fz(s, -10, 6, -10, 6, 8.02, '#ECEFF1')
    s.text('z', (-2, -2, 8.03), 'LTO-9', 3.6, '#263238')
    fy(s, 4, 12, 1.5, 6.5, 14, '#0D47A1')


@icone(SALLE, 'plancher-technique', 'Plancher technique', mag=1.0)
def _(s):
    for x in (-30, 30):
        for y in (-30, 30):
            s.cyl('z', (x * .9, y * .9, 0), 1.2, 8, '#9AA3AD', n=12)
    s.wire((-34, 4, 2), (-10, 4, 2), (10, -6, 2), (34, -6, 2), '#FDD835', 2.4)
    s.wire((-34, 10, 2), (-6, 10, 2), (12, 2, 2), (34, 2, 2), '#1E88E5', 2.4)
    for x0 in (-36, 0):
        for y0 in (-36, 0):
            if (x0, y0) == (0, 0):
                continue
            s.box(x0 + .5, y0 + .5, 8, 35, 35, 2.4, '#B0B6BC', top='#C9CED4')
            if (x0, y0) == (0, -36):
                for i in range(6):
                    for j in range(6):
                        s.ell('z', (x0 + 4 + i * 5.6, y0 + 4 + j * 5.6, 10.4), 1, '#7F8790', stroke=None, n=8)


@icone(SALLE, 'chemin-de-cables', 'Chemin de câbles', mag=.95)
def _(s):
    for x in (-30, 30):
        s.seg((x, 0, 30), (x, 0, 50), '#9AA3AD', w=1.6, outline=True)
    cols = ['#1E88E5', '#FDD835', '#43A047', '#E53935', '#1E88E5', '#FB8C00']
    s.box(-40, -10, 28, 80, 20, 2, '#B0B6BC', top='#C9CED4')
    for i, c in enumerate(cols):
        s.cyl('x', (-40, -8 + i * 2.8, 31.4 + (i % 2) * 1.6), 1.4, 80, c, n=12, capcol=dark(c, .2))
    s.box(-40, 9, 28, 80, 1.2, 8, '#B0B6BC')
    for x in range(-36, 40, 6):
        fy(s, x, x + 3, 30, 34, 10.2, '#8A939C', stroke=None)


@icone(SALLE, 'onduleur-baie', 'Onduleur en baie', mag=1.0)
def _(s):
    s.box(-34, -20, 0, 68, 40, 12, '#2B2F33', top='#3A3F45')
    fy(s, -30, -12, 3, 9, 20, '#5FA8D3')
    s.text('y', (-21, 20.05, 6), '100 %', 3.2, '#0D2A3D')
    leds_y(s, [-8, -5, -2], 20, 6, ['#43A047', '#43A047', '#FFB300'])
    for k in range(10):
        xv = 4 + k * 2.6
        fy(s, xv, xv + 1.3, 2.5, 9.5, 20.02, '#16181B', stroke=None)


@icone(SALLE, 'extincteur', 'Extincteur', mag=1.3)
def _(s):
    s.cyl('z', (0, 0, 0), 8, 34, '#D32F2F', capcol='#E53935')
    s.dome((0, 0, 34), 8, '#D32F2F', squash=.5)
    s.cyl('z', (0, 0, 37), 2.4, 4, '#2B2B2B')
    s.box(-2, -1.5, 41, 10, 3, 2, '#2B2B2B')
    s.wire((-2, 0, 40), (-10, 0, 40), (-12, 4, 24), (-10, 6, 12), '#1E1E1E', 2)
    s.text('f', (5.6, 5.6, 18), 'CO2', 4.4, '#FFFFFF')


# =============================================================================
# Outils supplémentaires
# =============================================================================
DEVOPS = 'DevOps et MLOps'
CYBER = 'Cybersécurité'


def dbstack(s, col, n=3, r=16, h=8, gap=1.6, z0=0):
    z = z0
    for i in range(n):
        s.cyl('z', (0, 0, z), r, h, col, capcol=light(col, .25))
        z += h + gap
    return z - gap


def plate(s, x0, y0, dx, dy, col='#ECEFF1', h=2):
    s.box(x0, y0, 0, dx, dy, h, col)
    return h


def gear_pts(cx, cz, ro, ri, n):
    pts = []
    w = math.pi / n
    for i in range(n):
        a = 2 * math.pi * i / n
        for da, r in ((-w * .55, ri), (-w * .3, ro), (w * .3, ro), (w * .55, ri)):
            pts.append((cx + r * math.cos(a + da), cz + r * math.sin(a + da)))
    return pts


def arrow_flat(s, x, y, z, L, col, w=3.0):
    pts = [(x, y - w / 2), (x + L - 4, y - w / 2), (x + L - 4, y - w), (x + L, y), (x + L - 4, y + w), (x + L - 4, y + w / 2),
           (x, y + w / 2)]
    s.prism(pts, z, 1.2, col)


def stages(s, items, L=18, gap=7, h=12, d=18):
    n = len(items)
    total = n * L + (n - 1) * gap
    x = -total / 2
    plate(s, x - 4, -d / 2 - 4, total + 8, d + 8)
    for i, (lab, col) in enumerate(items):
        s.box(x, -d / 2, 2, L, d, h, col)
        s.text('y', (x + L / 2, d / 2, 2 + h / 2), lab, 3.2, '#FFFFFF')
        if i < n - 1:
            arrow_flat(s, x + L + 1, 0, 2, gap - 2, '#455A64', w=2.4)
        x += L + gap


def padlock(s, cx, cy, z0, k=1.0, col='#FBC02D', t=4):
    r = 6 * k
    s.polyline([(cx + r * math.cos(math.radians(a)), cy + t / 2, z0 + 14 * k + r * math.sin(math.radians(a)))
                for a in range(0, 181, 10)] + [(cx - r, cy + t / 2, z0 + 12 * k)], '#9AA3AD', w=2.6 * k, outline=True)
    s.seg((cx + r, cy + t / 2, z0 + 14 * k), (cx + r, cy + t / 2, z0 + 12 * k), '#9AA3AD', w=2.6 * k, outline=True)
    slab_y(s, rrect(cx - 10 * k, z0, cx + 10 * k, z0 + 14 * k, 2 * k), cy, t, col)
    s.ell('y', (cx, cy + t + .05, z0 + 8 * k), 1.8 * k, '#3E2723', stroke=None, n=14)
    fy(s, cx - .7 * k, cx + .7 * k, z0 + 3.5 * k, z0 + 8 * k, cy + t + .05, '#3E2723', stroke=None)


def screen_curve(s, x0, x1, z0, z1, y, f, col, w=1.1, n=30):
    s.polyline([(x0 + (x1 - x0) * i / n, y, z0 + (z1 - z0) * f(i / n)) for i in range(n + 1)], col, w=w)


# =============================================================================
# IA, ML ET DEEP LEARNING
# =============================================================================

@icone(IA, 'carte-graphique', 'Carte graphique (GPU)', mag=1.0)
def _(s):
    s.box(-38, -16, 0, 3, 32, 16, SILVER)
    s.box(-35, -14, 0, 72, 28, 3, '#1E1E1E')
    fy(s, -20, 10, .2, 1.8, 14.02, GOLD, stroke=None)
    s.box(-35, -14, 3, 72, 28, 10, '#2B2F33', top='#3A3F45')
    for cx in (-18, 2, 22):
        s.ell('z', (cx, 0, 13), 10, '#141414')
        for k in range(7):
            t = math.radians(k * 360 / 7)
            pts = [(cx + 3 * math.cos(t), 3 * math.sin(t), 13.05), (cx + 9 * math.cos(t + .25), 9 * math.sin(t + .25), 13.05),
                   (cx + 9 * math.cos(t + .75), 9 * math.sin(t + .75), 13.05), (cx + 3 * math.cos(t + .5), 3 * math.sin(t + .5), 13.05)]
            s.poly(pts, '#3A3F45', sw=.4)
        s.ell('z', (cx, 0, 13.1), 3, '#76B900', stroke=OUT)
    s.text('y', (20, 14, 8), 'GPU', 4, '#76B900')


@icone(IA, 'serveur-gpu', 'Serveur GPU (entraînement)', mag=.95)
def _(s):
    s.box(-36, -24, 0, 72, 48, 22, '#1E2226', top='#2B3036')
    for k in range(24):
        x = -33 + k * 2.6
        s.seg((x, 24.05, 3), (x, 24.05, 19), '#33393F', w=1.2)
    for i in range(8):
        fy(s, -33 + i * 8.2, -27 + i * 8.2, 13, 19, 24.06, '#76B900', stroke=OUT, sw=.5)
    s.text('z', (0, 0, 22), 'GPU × 8', 7, '#76B900')


@icone(IA, 'puce-ia', 'Puce accélératrice IA (NPU / TPU)', mag=1.2)
def _(s):
    s.box(-22, -22, 0, 44, 44, 2, '#2E7D4F', top='#3C9A63')
    for x, y in ((-18, -18), (12, -18), (-18, 12), (12, 12)):
        s.box(x, y, 2, 6, 6, 3, '#1A1A1A')
    s.box(-11, -11, 2, 22, 22, 3, '#B0B6BC', top='#D5DAE0')
    s.text('z', (0, 0, 5), 'NPU', 6, '#455A64')


@icone(IA, 'carte-edge-ia', 'Carte IA embarquée (edge)', mag=1.2)
def _(s):
    z = board(s, -24, -18, 0, 48, 36, '#1E1E1E')
    for i in range(3):
        fy(s, -20 + i * 8, -14 + i * 8, z, z + 4, 18, '#141414')
    heatsink(s, -14, -14, z, 26, 26, 10, fins=8, col='#2B2F33')
    s.ell('z', (-1, -1, z + 10.1), 9, '#141414')
    s.ell('z', (-1, -1, z + 10.2), 3, '#76B900')
    usb_c(s, 22, 6, z)


@icone(IA, 'cluster-gpu', 'Cluster de calcul GPU', mag=.62)
def _(s):
    s.cast = .45
    for x0 in (-50, -16, 18):
        _rack(s, x0=x0, w=32, accent='#76B900')


@icone(IA, 'reseau-neurones', 'Réseau de neurones', mag=1.0)
def _(s):
    plate(s, -38, -12, 76, 24)
    layers = [(-27, 3, '#42A5F5'), (-9, 5, '#AB47BC'), (9, 5, '#AB47BC'), (27, 2, '#66BB6A')]
    pos = [[(x, 0, 26 + (i - (n - 1) / 2) * 9) for i in range(n)] for x, n, _c in layers]
    for a, b in zip(pos, pos[1:]):
        for p in a:
            for q in b:
                s.seg(p, q, '#90A4AE', w=.5)
    for (x, n, c), col in zip(layers, pos):
        for p in col:
            s.sphere(p, 3.4, c)


@icone(IA, 'reseau-convolutif', 'Réseau convolutif (CNN)', mag=1.0)
def _(s):
    plate(s, -40, -18, 80, 36)
    sl = [(-36, 2, 30, '#BBDEFB'), (-26, 3, 24, '#90CAF9'), (-15, 4, 18, '#64B5F6'), (-3, 5, 13, '#42A5F5'),
          (10, 6, 9, '#1E88E5')]
    for x, d, w, c in sl:
        s.box(x, -w / 2, 22 - w / 2, d, w, w, c)
    for i in range(4):
        s.sphere((30, 0, 12 + i * 7), 2.6, '#66BB6A')


@icone(IA, 'bloc-transformer', 'Bloc Transformer', mag=1.0)
def _(s):
    blocks = [('Embedding', '#90A4AE'), ('Attention', '#FB8C00'), ('Norm', '#FDD835'), ('Feed-forward', '#42A5F5'),
              ('Norm', '#FDD835'), ('Softmax', '#66BB6A')]
    for i, (lab, c) in enumerate(blocks):
        z = i * 9
        s.box(-22, -12, z, 44, 24, 7.6, c)
        s.text('y', (0, 12, z + 3.8), lab, 3.8, '#263238')


@icone(IA, 'modele-langage', 'Modèle de langage (LLM)', mag=1.05)
def _(s):
    s.box(-14, -10, 0, 28, 20, 52, '#311B92', top='#4527A0')
    s.text('y', (0, 10, 42), 'LLM', 8, '#E1BEE7')
    cols = ['#7C4DFF', '#B388FF', '#651FFF', '#D1C4E9']
    for r in range(6):
        for i in range(4):
            if (r * 3 + i) % 5 == 4:
                continue
            fy(s, -11 + i * 5.6, -6.6 + i * 5.6, 6 + r * 5, 9.4 + r * 5, 10.03, cols[(r + i) % 4], stroke=None)


@icone(IA, 'modele-ia', 'Modèle entraîné', mag=1.15)
def _(s):
    s.box(-16, -16, 0, 32, 32, 30, '#6A1B9A', top='#8E24AA')
    pts = [(-9, -9), (9, -9), (0, 0), (-9, 9), (9, 9)]
    for p in pts:
        if p != (0, 0):
            s.seg((p[0], p[1], 30), (0, 0, 30), '#E1BEE7', w=1)
    s.seg((-9, -9, 30), (9, -9, 30), '#E1BEE7', w=.8)
    s.seg((-9, 9, 30), (9, 9, 30), '#E1BEE7', w=.8)
    for x, y in pts:
        s.ell('z', (x, y, 30), 2.2, '#F3E5F5', stroke=OUT, n=14)
    s.text('y', (0, 16, 14), 'model', 5, '#F3E5F5')


@icone(IA, 'jeu-de-donnees', 'Jeu de données', mag=1.1)
def _(s):
    for i in range(3):
        s.box(-22 + i * 2, -16 - i * 2, i * 4, 40, 32, 3, '#ECEFF1')
    z = 11
    fz(s, -18, 22, -20, -14, z + .02, '#1E88E5', stroke=None)
    for k in range(1, 7):
        s.seg((-18, -20 + k * 5.4, z + .03), (22, -20 + k * 5.4, z + .03), '#B0BEC5', w=.5)
    for x in (-8, 4, 14):
        s.seg((x, -20, z + .03), (x, 12, z + .03), '#B0BEC5', w=.5)


@icone(IA, 'image-annotee', 'Image annotée (labellisation)', mag=1.1)
def _(s):
    s.box(-24, -18, 0, 48, 36, 2, '#FFFFFF')
    fz(s, -21, 21, -15, 15, 2.02, '#B3E5FC', stroke=None)
    s.poly([(-21, 15, 2.04), (-8, -6, 2.04), (4, 15, 2.04)], '#78909C', stroke=None)
    s.poly([(-4, 15, 2.04), (8, 0, 2.04), (21, 15, 2.04)], '#90A4AE', stroke=None)
    s.ell('z', (12, -9, 2.05), 3, '#FFEE58', stroke=None)
    s.polyline([(-14, -10, 2.1), (2, -10, 2.1), (2, 12, 2.1), (-14, 12, 2.1), (-14, -10, 2.1)], '#E53935', w=1.4)
    fz(s, -14, -4, -14, -10, 2.12, '#E53935', stroke=None)
    s.text('z', (-9, -12, 2.13), 'auto', 2.4, '#FFFFFF')


@icone(IA, 'base-vectorielle', 'Base de données vectorielle', mag=1.15)
def _(s):
    z = dbstack(s, '#5E35B1')
    for a in range(0, 360, 45):
        r = math.radians(a + 20)
        tip = (11 * math.cos(r), 11 * math.sin(r), z + .1)
        s.seg((0, 0, z + .1), tip, '#E1BEE7', w=.9)
        s.ell('z', tip, 1.2, '#FFFFFF', stroke=None, n=10)


@icone(IA, 'courbe-apprentissage', "Courbe d'apprentissage", mag=1.1)
def _(s):
    x0, x1, z0, z1, y = monitor(s, 0, 0, 50, 32)
    for k in range(1, 4):
        s.seg((x0, y, z0 + k * (z1 - z0) / 4), (x1, y, z0 + k * (z1 - z0) / 4), '#1C3550', w=.4)
    screen_curve(s, x0 + 2, x1 - 2, z0 + 2, z1 - 2, y, lambda t: .1 + .85 * math.exp(-4 * t), '#4FC3F7', w=1.3)
    screen_curve(s, x0 + 2, x1 - 2, z0 + 2, z1 - 2, y, lambda t: .2 + .75 * math.exp(-3 * t) + .08 * t, '#FFB74D', w=1.1)


@icone(IA, 'arbre-decision', 'Arbre de décision', mag=1.05)
def _(s):
    plate(s, -34, -10, 68, 20)
    root = (0, 0, 40)
    mid = [(-14, 0, 26), (14, 0, 26)]
    leaves = [(-24, 0, 10), (-6, 0, 10), (6, 0, 10), (24, 0, 10)]
    for m in mid:
        s.seg(root, m, '#607D8B', w=1)
    for i, l in enumerate(leaves):
        s.seg(mid[i // 2], l, '#607D8B', w=1)
    s.cbox(0, 0, 37, 10, 8, 6, '#1E88E5')
    for m in mid:
        s.cbox(m[0], 0, m[2] - 3, 9, 7, 6, '#FB8C00')
    for i, l in enumerate(leaves):
        s.cbox(l[0], 0, l[2] - 3, 7, 6, 5, '#43A047' if i % 3 == 0 else '#E53935')


@icone(IA, 'clustering', 'Clustering (nuage de points)', mag=1.05)
def _(s):
    plate(s, -30, -30, 60, 60, '#FAFAFA')
    groups = [((-14, -12), '#1E88E5'), ((13, -10), '#E53935'), ((0, 14), '#43A047')]
    offs = [(0, 0), (4, 2), (-3, 4), (2, -4), (-5, -2), (5, -3), (-2, -6), (6, 5), (-6, 3), (1, 6)]
    for (cx, cy), c in groups:
        s.ell('z', (cx, cy, 2), 10, light(c, .75), stroke=c, sw=.5)
        for dx, dy in offs:
            s.ell('z', (cx + dx, cy + dy, 2.05), 1.3, c, stroke=None, n=10)


@icone(IA, 'graphique-barres', 'Graphique en barres', mag=1.1)
def _(s):
    plate(s, -32, -10, 64, 20, '#FAFAFA')
    hs = [12, 20, 16, 30, 24, 38]
    for i, h in enumerate(hs):
        c = mix('#90CAF9', '#1565C0', i / 5)
        s.cbox(-25 + i * 10, 0, 2, 7, 7, h, c)


@icone(IA, 'lac-de-donnees', 'Lac de données (data lake)', mag=1.0)
def _(s):
    s.ell('z', (0, 0, 0), 34, '#81D4FA')
    s.ell('z', (0, 0, .05), 26, '#4FC3F7', stroke=None)
    for (x, y), c in (((-12, -8), '#1E88E5'), ((10, -10), '#5E35B1'), ((-2, 10), '#43A047')):
        s.cyl('z', (x, y, 0), 6, 12, c, capcol=light(c, .25))


@icone(IA, 'agent-ia', 'Agent IA (robot)', mag=1.15)
def _(s):
    s.box(-11, -8, 0, 22, 16, 18, '#ECEFF1')
    s.box(11, -3, 6, 3, 6, 10, '#CFD8DC')
    s.cyl('z', (0, 0, 18), 3, 3, '#B0BEC5')
    s.box(-10, -8, 21, 20, 16, 15, '#ECEFF1')
    fy(s, -8, 8, 24, 33, 8, '#263238')
    for x in (-4, 4):
        s.ell('y', (x, 8.05, 28.5), 1.6, '#4FC3F7', stroke=None, n=12)
    s.seg((0, 0, 36), (0, 0, 42), '#90A4AE', w=1.2, outline=True)
    s.sphere((0, 0, 43), 2, '#E53935')
    s.ell('y', (0, 8.05, 10), 3, '#4FC3F7', stroke=OUT)


@icone(IA, 'assistant-conversationnel', 'Assistant conversationnel (chatbot)', mag=1.15)
def _(s):
    slab_y(s, [(-12, 10), (-2, 10), (-16, 2)], -3, 6, '#1E88E5')
    slab_y(s, rrect(-20, 10, 20, 38, 7), -3, 6, '#1E88E5')
    for x in (-9, 0, 9):
        s.ell('y', (x, 3.05, 24), 2.4, '#FFFFFF', stroke=None, n=14)


@icone(IA, 'graphe-connaissances', 'Graphe de connaissances', mag=1.05)
def _(s):
    plate(s, -32, -32, 64, 64, '#FAFAFA')
    nodes = [(-18, -16, 20, '#1E88E5', 4), (10, -18, 30, '#E53935', 3.4), (0, 0, 14, '#8E24AA', 5), (18, 8, 24, '#43A047', 3.6),
             (-14, 16, 28, '#FB8C00', 3.4), (6, 20, 10, '#00897B', 3)]
    edges = [(0, 2), (1, 2), (2, 3), (2, 4), (3, 5), (4, 5), (0, 4), (1, 3)]
    for a, b in edges:
        s.seg(nodes[a][:3], nodes[b][:3], '#78909C', w=.8)
    for x, y, z, c, r in sorted(nodes, key=lambda n: n[0] + n[1]):
        s.seg((x, y, 2), (x, y, z - r), '#CFD8DC', w=.4, dash='1 1')
        s.sphere((x, y, z), r, c)


@icone(IA, 'vision-ordinateur', 'Vision par ordinateur', mag=1.1)
def _(s):
    x0, x1, z0, z1, y = monitor(s, 0, 0, 50, 32, scr='#37474F')
    fy(s, x0, x1, z0, z0 + 6, y, '#455A64', stroke=None)
    for px, c, lab in ((-12, '#69F0AE', 'personne'), (8, '#FFD740', 'voiture')):
        if lab == 'personne':
            s.ell('y', (px, y + .02, z0 + 17), 2, '#CFD8DC', stroke=None, n=12)
            fy(s, px - 2.4, px + 2.4, z0 + 5, z0 + 14.6, y + .02, '#CFD8DC', stroke=None)
            box = (px - 5, px + 5, z0 + 4, z0 + 21)
        else:
            fy(s, px - 8, px + 10, z0 + 5, z0 + 10, y + .02, '#90A4AE', stroke=None)
            fy(s, px - 4, px + 6, z0 + 10, z0 + 13, y + .02, '#90A4AE', stroke=None)
            box = (px - 10, px + 12, z0 + 3.5, z0 + 15)
        a, b, c0, c1 = box
        s.polyline([(a, y + .05, c0), (b, y + .05, c0), (b, y + .05, c1), (a, y + .05, c1), (a, y + .05, c0)], c, w=1.1)
        s.text('y', (a + 1, y + .06, c1 + 1.6), lab, 2.4, c, anchor='start')


# =============================================================================
# LOGICIEL ET ARCHITECTURE
# =============================================================================

@icone(LOGICIEL, 'base-de-donnees', 'Base de données relationnelle', mag=1.2)
def _(s):
    z = dbstack(s, '#1E88E5')
    s.text('z', (0, 0, z), 'SQL', 6, '#FFFFFF')


@icone(LOGICIEL, 'base-nosql', 'Base de données NoSQL', mag=1.2)
def _(s):
    z = dbstack(s, '#43A047')
    s.text('z', (0, 0, z), '{ }', 7, '#FFFFFF')


@icone(LOGICIEL, 'entrepot-donnees', 'Entrepôt de données', mag=1.0)
def _(s):
    z = dbstack(s, '#5E35B1', n=4, r=22, h=7)
    s.text('z', (0, 0, z), 'DWH', 7, '#FFFFFF')


@icone(LOGICIEL, 'cache-memoire', 'Cache en mémoire', mag=1.25)
def _(s):
    z = dbstack(s, '#E53935', n=2, r=15)
    s.prism([(2, -9), (-5, 1), (0, 1), (-3, 9), (5, -1), (0, -1)], z, 1, '#FFEB3B')


@icone(LOGICIEL, 'serveur-web', 'Serveur web / applicatif', mag=1.2)
def _(s):
    s.box(-12, -14, 0, 24, 28, 36, '#37474F', top='#455A64')
    for i in range(3):
        fy(s, -9, 9, 4 + i * 6, 8.6 + i * 6, 14, '#263238')
        leds_y(s, [6], 14, 6.3 + i * 6, ['#43A047'])
    s.text('y', (0, 14, 29), 'WWW', 5, '#B0BEC5')
    s.text('z', (0, 0, 36), 'HTTP', 4.4, '#90A4AE')


@icone(LOGICIEL, 'passerelle-api', 'Passerelle API', mag=1.2)
def _(s):
    s.prism([(p[0], p[1]) for p in ngon(0, 0, 20, 6, 30)], 0, 10, '#00897B', top='#26A69A')
    s.text('z', (0, 0, 10), 'API', 8, '#FFFFFF')


@icone(LOGICIEL, 'microservices', 'Microservices', mag=1.05)
def _(s):
    plate(s, -32, -32, 64, 64, '#FAFAFA')
    pos = [(-14, -14, '#1E88E5'), (14, -12, '#43A047'), (-12, 14, '#FB8C00'), (14, 14, '#8E24AA')]
    for i, (x, y, _c) in enumerate(pos):
        for x2, y2, _c2 in pos[i + 1:]:
            s.seg((x, y, 2.1), (x2, y2, 2.1), '#90A4AE', w=1, dash='2 1.4')
    for x, y, c in sorted(pos, key=lambda p: p[0] + p[1]):
        s.prism([(px, py) for px, py in ngon(x, y, 8, 6, 30)], 2, 8, c)


@icone(LOGICIEL, 'fonction-serverless', 'Fonction serverless', mag=1.25)
def _(s):
    s.box(-14, -14, 0, 28, 28, 28, '#FB8C00', top='#FFA726')
    s.text('y', (0, 14, 14), 'λ', 20, '#FFFFFF')
    s.text('z', (0, 0, 28), 'λ', 16, '#FFFFFF')


@icone(LOGICIEL, 'file-messages', 'File de messages', mag=1.0)
def _(s):
    cols = ['#1E88E5', '#43A047', '#FB8C00', '#8E24AA', '#E53935']
    s.cbox(-38, 0, 0, 8, 22, 22, '#455A64')
    for i, c in enumerate(cols):
        s.cbox(-26 + i * 11, 0, 5, 8, 10, 10, c)
    s.cyl('x', (-34, 0, 11), 11, 66, '#B3E5FC', capcol='#E1F5FE', opacity=.35)
    s.cbox(38, 0, 0, 8, 22, 22, '#455A64')


@icone(LOGICIEL, 'bus-evenements', "Bus d'événements (streaming)", mag=1.0)
def _(s):
    for x, c in ((-22, '#1E88E5'), (0, '#43A047'), (22, '#FB8C00')):
        s.seg((x, -10, 10), (x, -10, 26), '#78909C', w=1.2, outline=True)
        s.cbox(x, -10, 26, 10, 10, 8, c)
    s.cyl('x', (-40, 0, 8), 7, 80, '#5E35B1', capcol='#7E57C2')
    for x in range(-34, 40, 8):
        s.patch((x, 0), 7, 4, 12, 0, 1, '#FFFFFF') if False else None
        s.prism([(x, 4), (x + 3, 7.1), (x, 7.1)], 7.9, .2, '#D1C4E9') if False else None
    for x, c in ((-14, '#E53935'), (14, '#00897B')):
        s.seg((x, 6, 6), (x, 18, 2), '#78909C', w=1.2, outline=True)
        s.cbox(x, 20, 0, 10, 8, 8, c)


@icone(LOGICIEL, 'application-web', 'Application web (navigateur)', mag=1.05)
def _(s):
    slab_y(s, rrect(-28, 0, 28, 38, 2), -2, 3, '#ECEFF1')
    y = 1.05
    fy(s, -26, 26, 32, 36, y, '#CFD8DC', stroke=None)
    for i, c in enumerate(('#E53935', '#FDD835', '#43A047')):
        s.ell('y', (-23.5 + i * 3, y + .02, 34), .9, c, stroke=None, n=10)
    fy(s, -12, 22, 32.8, 35.2, y + .02, '#FFFFFF', stroke=None)
    fy(s, -26, 26, 26, 31, y, '#1E88E5', stroke=None)
    fy(s, -24, -4, 6, 23, y, '#90CAF9', stroke=None)
    lines_y(s, -1, 24, 21, 5, y + .02, cols=('#90A4AE',), gap=3.4, w=1.3)


@icone(LOGICIEL, 'application-mobile', 'Application mobile', mag=1.2)
def _(s):
    slab_y(s, rrect(-12, 0, 12, 44, 3), -2, 3, '#263238')
    y = 1.05
    fy(s, -10.4, 10.4, 3, 41, y, '#ECEFF1', stroke=None)
    fy(s, -10.4, 10.4, 35, 41, y, '#1E88E5', stroke=None)
    cols = ['#E53935', '#43A047', '#FB8C00', '#8E24AA', '#00897B', '#FDD835', '#1E88E5', '#6D4C41', '#EC407A']
    for r in range(3):
        for c in range(3):
            x = -8 + c * 6.2
            z = 26 - r * 7.5
            fy(s, x, x + 4.4, z, z + 4.4, y + .02, cols[r * 3 + c], stroke=None)
    fy(s, -3, 3, 1.2, 2, y, '#90A4AE', stroke=None)


@icone(LOGICIEL, 'code-source', 'Code source', mag=1.2)
def _(s):
    x0, x1, z0, z1, y = doc_y(s, 0, 0, 30, 40, col='#263238')
    cols = ('#4FC3F7', '#FFB74D', '#81C784', '#E57373', '#BA68C8')
    lines_y(s, x0 + 3, x1 - 3, z1 - 8, 9, y, cols=cols, gap=3.6, w=1.4, indent=(0, 3, 6, 6, 3, 0, 3, 6, 0))
    s.text('y', (x1 - 7, y, z0 + 4), '</>', 4, '#FFFFFF')


@icone(LOGICIEL, 'fichier-configuration', 'Fichier de configuration', mag=1.2)
def _(s):
    x0, x1, z0, z1, y = doc_y(s, 0, 0, 30, 40)
    s.text('y', (0, y, z1 - 12), '{ }', 12, '#FB8C00')
    lines_y(s, x0 + 4, x1 - 4, z1 - 22, 4, y, cols=('#90A4AE',), gap=4, w=1.4, indent=(0, 3, 3, 0))


@icone(LOGICIEL, 'journal-logs', "Journaux d'événements (logs)", mag=1.15)
def _(s):
    for i, (dx, dy) in enumerate(((-6, -6), (0, 0), (6, 6))):
        x0, x1, z0, z1, y = doc_y(s, dx, dy, 26, 36, col='#FFFFFF' if i == 2 else '#ECEFF1')
    for i in range(7):
        c = '#E53935' if i == 3 else ('#FB8C00' if i == 5 else '#78909C')
        s.text('y', (x0 + 2, y, z1 - 8 - i * 3.8), 'INFO' if c == '#78909C' else ('ERR' if i == 3 else 'WARN'), 2.4, c,
               anchor='start')
        s.seg((x0 + 9, y, z1 - 8 - i * 3.8), (x1 - 3 - (i * 5 % 7), y, z1 - 8 - i * 3.8), '#B0BEC5', w=1.1, cap='butt')


@icone(LOGICIEL, 'stockage-objet', 'Stockage objet (bucket)', mag=1.25)
def _(s):
    s.cone('z', (0, 0, 0), 11, 16, 24, '#F57C00', cap=False)
    s.ell('z', (0, 0, 24), 16, '#E65100')
    s.ell('z', (0, 0, 24.02), 13.5, '#3E2723', stroke=None)
    for z in (7, 15):
        r = 11 + 5 * z / 24
        s.patch((0, 0), r + .05, z, z + 1.6, -45, 135, '#FFB74D')


@icone(LOGICIEL, 'groupe-utilisateurs', "Groupe d'utilisateurs", mag=1.8)
def _(s):
    person(s, -9, -9, '#90A4AE', k=.85)
    person(s, 9, -9, '#90A4AE', k=.85)
    person(s, 0, 6, '#1E88E5', k=.95)


@icone(LOGICIEL, 'administrateur', 'Administrateur', mag=1.9)
def _(s):
    person(s, 0, 0, '#6A1B9A')
    slab_y(s, gear_pts(12, 20, 6, 4.4, 8), 2, 2, '#FDD835')
    s.ell('y', (12, 4.05, 20), 1.8, '#6A1B9A', stroke=None)


@icone(LOGICIEL, 'developpeur', 'Développeur', mag=1.45)
def _(s):
    person(s, 0, -10, '#00897B')
    s.box(-18, 0, 0, 36, 16, 14, '#C8A27A', top='#D9B48C')
    s.box(-10, 3, 14, 20, 12, 1.2, '#B0B6BC')
    s.poly([(-10, 3, 15.2), (10, 3, 15.2), (10, 1, 28), (-10, 1, 28)], '#B0B6BC')
    s.poly([(-9, 2.8, 16.5), (9, 2.8, 16.5), (9, 1.2, 27), (-9, 1.2, 27)], '#263238')
    for i, c in enumerate(('#4FC3F7', '#FFB74D', '#81C784', '#4FC3F7')):
        za = 25 - i * 2.4
        ya = 1.2 + (27 - za) / 10.5 * 1.6
        s.seg((-7 + (i % 2) * 2, ya, za), (2 + i, ya, za), c, w=.9, cap='butt')


# =============================================================================
# DEVOPS ET MLOPS
# =============================================================================

@icone(DEVOPS, 'pipeline-ci-cd', 'Pipeline CI/CD', mag=.95)
def _(s):
    stages(s, [('Build', '#1E88E5'), ('Test', '#FB8C00'), ('Deploy', '#43A047')])


@icone(DEVOPS, 'pipeline-ml', "Pipeline d'apprentissage (ML)", mag=.95)
def _(s):
    stages(s, [('Données', '#00897B'), ('Entraîn.', '#8E24AA'), ('Modèle', '#3949AB')])


@icone(DEVOPS, 'depot-git', 'Dépôt de code (branches)', mag=1.05)
def _(s):
    plate(s, -34, -18, 68, 36, '#FAFAFA')
    main = [(-26, 6), (-13, 6), (0, 6), (13, 6), (26, 6)]
    br = [(-13, 6), (-4, -8), (8, -8), (20, 6)]
    for a, b in zip(main, main[1:]):
        s.seg((a[0], a[1], 6), (b[0], b[1], 6), '#1E88E5', w=1.8)
    for a, b in zip(br, br[1:]):
        s.seg((a[0], a[1], 6), (b[0], b[1], 6), '#FB8C00', w=1.8)
    for x, y in [(-4, -8), (8, -8)]:
        s.seg((x, y, 2), (x, y, 6), '#CFD8DC', w=.6)
        s.sphere((x, y, 6), 2.8, '#FB8C00')
    for x, y in main:
        s.seg((x, y, 2), (x, y, 6), '#CFD8DC', w=.6)
        s.sphere((x, y, 6), 2.8, '#1E88E5')


@icone(DEVOPS, 'artefact', 'Artefact / paquet versionné', mag=1.25)
def _(s):
    s.box(-15, -15, 0, 30, 30, 22, '#C8A27A', top='#D9B48C')
    fz(s, -3, 3, -15, 15, 22.02, '#A1887F', stroke=None)
    fy(s, -3, 3, 0, 22, 15.02, '#A1887F', stroke=None)
    fy(s, 5, 13, 10, 18, 15.03, '#FFFFFF')
    s.text('y', (9, 15.05, 14), 'v1.4.2', 2.2, '#263238')


@icone(DEVOPS, 'conteneur', 'Conteneur', mag=1.05)
def _(s):
    s.box(-30, -12, 0, 60, 24, 24, '#1E88E5', top='#42A5F5')
    for x in range(-27, 30, 4):
        s.seg((x, 12.05, 2), (x, 12.05, 22), '#1565C0', w=1.1)
    for y in range(-9, 12, 4):
        s.seg((30.05, y, 2), (30.05, y, 22), '#0D47A1', w=1.1)
    for y in (-2, 2):
        s.seg((30.1, y, 6), (30.1, y, 18), '#B0BEC5', w=1.2, outline=True)


@icone(DEVOPS, 'orchestrateur-conteneurs', 'Orchestrateur de conteneurs (cluster)', mag=.95)
def _(s):
    slab = plate(s, -36, -30, 72, 60, '#ECEFF1', h=3)
    cols = ['#1E88E5', '#43A047', '#FB8C00', '#8E24AA', '#00897B', '#E53935']
    k = 0
    for y in (-20, 4):
        for x in (-30, -8, 14):
            c = cols[k % len(cols)]
            s.box(x, y, slab, 18, 12, 10, c)
            for xx in range(int(x) + 2, int(x) + 18, 3):
                s.seg((xx, y + 12.05, slab + 1), (xx, y + 12.05, slab + 9), dark(c, .25), w=.8)
            k += 1


@icone(DEVOPS, 'registre-images', "Registre d'images", mag=1.0)
def _(s):
    for x in (-28, 28):
        for y in (-12, 12):
            s.seg((x, y, 0), (x, y, 40), '#78909C', w=1.8, outline=True)
    for z, cols in ((2, ('#1E88E5', '#43A047', '#FB8C00')), (22, ('#8E24AA', '#00897B', '#E53935'))):
        s.box(-30, -14, z - 2, 60, 28, 2, '#B0BEC5')
        for i, c in enumerate(cols):
            s.box(-26 + i * 18, -8, z, 15, 16, 12, c)
    s.box(-30, -14, 40, 60, 28, 2, '#B0BEC5')


@icone(DEVOPS, 'infrastructure-as-code', 'Infrastructure as Code', mag=1.1)
def _(s):
    s.box(10, -10, 0, 22, 20, 30, '#37474F', top='#455A64')
    for i in range(3):
        fy(s, 13, 29, 4 + i * 8, 9 + i * 8, 10, '#263238')
        leds_y(s, [26], 10, 6.5 + i * 8, ['#43A047'])
    x0, x1, z0, z1, y = doc_y(s, -14, 4, 24, 36, col='#263238')
    lines_y(s, x0 + 3, x1 - 3, z1 - 8, 7, y, cols=('#81C784', '#4FC3F7', '#FFB74D'), gap=3.6, w=1.3, indent=(0, 3, 3, 6, 3, 0, 3))
    arrow_flat(s, -1, 14, 0, 10, '#FB8C00')


@icone(DEVOPS, 'gestion-configuration', 'Gestion de configuration', mag=1.2)
def _(s):
    slab_y(s, gear_pts(-8, 18, 14, 10.5, 10), -3, 5, '#607D8B')
    s.ell('y', (-8, 2.05, 18), 4, '#263238', stroke=OUT)
    slab_y(s, gear_pts(13, 30, 9, 6.6, 8), 2, 5, '#FB8C00')
    s.ell('y', (13, 7.05, 30), 2.6, '#263238', stroke=OUT)


@icone(DEVOPS, 'supervision', 'Supervision / observabilité', mag=1.1)
def _(s):
    x0, x1, z0, z1, y = monitor(s, 0, 0, 52, 32)
    xm = (x0 + x1) / 2
    for i, h in enumerate((5, 9, 7, 12, 10)):
        fy(s, x0 + 2 + i * 4, x0 + 5 + i * 4, z0 + 2, z0 + 2 + h, y + .02, '#4FC3F7', stroke=None)
    screen_curve(s, xm + 1, x1 - 2, z0 + 2, z0 + 14, y + .02, lambda t: .5 + .35 * math.sin(t * 9), '#69F0AE', w=1)
    for i, (lab, c) in enumerate((('99,9 %', '#69F0AE'), ('42 ms', '#FFD740'), ('3 err', '#FF5252'))):
        fy(s, x0 + 2 + i * 15.5, x0 + 15 + i * 15.5, z1 - 9, z1 - 2, y + .02, '#1C3550', stroke=None)
        s.text('y', (x0 + 8.5 + i * 15.5, y + .04, z1 - 5.5), lab, 2.8, c)


@icone(DEVOPS, 'alerte', 'Alerte / astreinte', mag=1.3)
def _(s):
    s.sphere((0, 0, 3), 3, '#C9A227')
    s.cone('z', (0, 0, 4), 14, 8, 14, '#FBC02D', cap=False)
    s.ring('z', (0, 0, 4), 15, 12, '#F9A825')
    s.dome((0, 0, 18), 8, '#FBC02D', squash=.9)
    s.cyl('z', (0, 0, 25), 1.6, 3, '#C9A227')
    s.sphere((10, 6, 24), 4.4, '#E53935')
    s.text('f', (10 + 3.1, 6 + 3.1, 24), '!', 5, '#FFFFFF') if False else None


@icone(DEVOPS, 'tests-automatises', 'Tests automatisés', mag=1.2)
def _(s):
    x0, x1, z0, z1, y = doc_y(s, 0, 0, 30, 40)
    s.box(-5, 1.6, 37, 10, 1.4, 5, '#78909C')
    for i in range(5):
        z = z1 - 9 - i * 6.4
        ok = i != 3
        c = '#43A047' if ok else '#E53935'
        fy(s, x0 + 3, x0 + 7, z - 2, z + 2, y, c, stroke=None)
        if ok:
            s.polyline([(x0 + 3.8, y + .03, z), (x0 + 4.8, y + .03, z - 1.2), (x0 + 6.3, y + .03, z + 1.2)], '#FFFFFF', w=.8)
        else:
            s.seg((x0 + 3.8, y + .03, z - 1.2), (x0 + 6.2, y + .03, z + 1.2), '#FFFFFF', w=.8)
            s.seg((x0 + 3.8, y + .03, z + 1.2), (x0 + 6.2, y + .03, z - 1.2), '#FFFFFF', w=.8)
        s.seg((x0 + 9, y, z), (x1 - 3 - i * 2, y, z), '#B0BEC5', w=1.4, cap='butt')


@icone(DEVOPS, 'deploiement-bleu-vert', 'Déploiement bleu / vert', mag=1.0)
def _(s):
    plate(s, -36, -18, 72, 36)
    for x, c, lab in ((-30, '#1E88E5', 'v1'), (8, '#43A047', 'v2')):
        s.box(x, -10, 2, 22, 20, 22, c)
        s.text('y', (x + 11, 10, 13), lab, 7, '#FFFFFF')
    arrow_flat(s, -6, 0, 26, 12, '#FB8C00')


@icone(DEVOPS, 'feature-flag', 'Interrupteur de fonctionnalité (feature flag)', mag=1.3)
def _(s):
    slab_y(s, rrect(-18, 4, 18, 22, 9, n=6), -4, 6, '#43A047')
    s.ell('y', (9, 2.1, 13), 7, '#FFFFFF')
    s.text('y', (-7, 2.1, 13), 'ON', 6, '#FFFFFF')


@icone(DEVOPS, 'agent-ci', "Agent d'exécution CI (runner)", mag=1.1)
def _(s):
    _server_unit(s, -30, -20, 0, 60, 40, 10, col='#37474F', bays=6)
    s.prism([(-6, -8), (8, 0), (-6, 8)], 10, 1.4, '#43A047')


@icone(DEVOPS, 'tableau-kanban', 'Tableau Kanban', mag=1.05)
def _(s):
    s.box(-32, -3, 0, 2, 2, 8, '#78909C') if False else None
    slab_y(s, rrect(-30, 2, 30, 40, 1.5), -2, 2.5, '#FAFAFA')
    y = .55
    cols = (('À faire', '#FFF59D'), ('En cours', '#90CAF9'), ('Fait', '#A5D6A7'))
    for i, (lab, c) in enumerate(cols):
        x = -28 + i * 19.3
        s.text('y', (x + 9, y, 36.5), lab, 2.8, '#455A64')
        if i:
            s.seg((x - 1, y, 4), (x - 1, y, 38), '#CFD8DC', w=.6)
        for k in range(3 - i % 2):
            fy(s, x + 1.5, x + 16.5, 28 - k * 8.5, 34 - k * 8.5, y + .02, c, sw=.4)


@icone(DEVOPS, 'suivi-experiences', "Suivi d'expériences ML", mag=1.1)
def _(s):
    x0, x1, z0, z1, y = monitor(s, 0, 0, 52, 32)
    for k, c in enumerate(('#4FC3F7', '#FFB74D', '#81C784', '#F06292')):
        screen_curve(s, x0 + 2, x1 - 2, z0 + 2, z1 - 3, y, lambda t, k=k: .15 + (.25 + .15 * k) * (1 - math.exp(-5 * t)) + .02 * k,
                     c, w=1)
    s.text('y', (x0 + 2, y + .02, z1 - 2.6), 'run 1..4  précision', 2.4, '#B0BEC5', anchor='start')


@icone(DEVOPS, 'registre-modeles', 'Registre de modèles', mag=1.0)
def _(s):
    for x in (-28, 28):
        for y in (-12, 12):
            s.seg((x, y, 0), (x, y, 40), '#78909C', w=1.8, outline=True)
    for z, labs in ((2, ('v1', 'v2', 'v3')), (22, ('v4', 'v5', 'v6'))):
        s.box(-30, -14, z - 2, 60, 28, 2, '#B0BEC5')
        for i, lab in enumerate(labs):
            s.box(-24 + i * 17, -6, z, 12, 12, 12, '#6A1B9A', top='#8E24AA')
            s.text('y', (-18 + i * 17, 6, z + 6), lab, 4, '#F3E5F5')
    s.box(-30, -14, 40, 60, 28, 2, '#B0BEC5')


@icone(DEVOPS, 'feature-store', 'Magasin de caractéristiques (feature store)', mag=1.2)
def _(s):
    z = dbstack(s, '#00897B')
    for i in range(3):
        for j in range(3):
            fz(s, -7 + i * 5, -3 + i * 5, -7 + j * 5, -3 + j * 5, z + .02, '#B2DFDB', stroke=None)


@icone(DEVOPS, 'service-inference', "Service d'inférence (modèle déployé)", mag=1.1)
def _(s):
    s.box(-18, -16, 0, 36, 32, 18, '#37474F', top='#455A64')
    for i in range(3):
        fy(s, -15, 6, 3 + i * 5, 6.6 + i * 5, 16, '#263238')
        leds_y(s, [3], 16, 4.8 + i * 5, ['#43A047'])
    s.box(-10, -10, 18, 20, 20, 18, '#6A1B9A', top='#8E24AA')
    s.text('y', (0, 10, 27), 'model', 4, '#F3E5F5')
    arrow_flat(s, 18, 8, 6, 14, '#FB8C00') if False else None


@icone(DEVOPS, 'derive-modele', 'Surveillance de dérive (data drift)', mag=1.1)
def _(s):
    x0, x1, z0, z1, y = monitor(s, 0, 0, 52, 32)
    w = x1 - x0
    for mu, c in ((.35, '#4FC3F7'), (.6, '#FF8A65')):
        screen_curve(s, x0 + 2, x1 - 2, z0 + 2, z1 - 4, y, lambda t, mu=mu: .05 + .85 * math.exp(-((t - mu) / .12) ** 2), c, w=1.4)
    s.text('y', (x1 - 3, y + .02, z1 - 2.4), 'dérive ⚠', 2.8, '#FFD740', anchor='end')


# =============================================================================
# CYBERSÉCURITÉ
# =============================================================================

def _shield(s, col='#2E7D32', inner=None, check=True, y0=-3, t=5, k=1.0):
    pts = [(-14 * k, 38 * k), (0, 42 * k), (14 * k, 38 * k), (14 * k, 22 * k), (10 * k, 11 * k), (0, 2 * k), (-10 * k, 11 * k),
           (-14 * k, 22 * k)]
    slab_y(s, pts, y0, t, col)
    s.poly([(x * .78, y0 + t + .03, 4 * k + z * .82) for x, z in pts], inner or light(col, .2), stroke=None)
    if check:
        s.polyline([(-6 * k, y0 + t + .06, 22 * k), (-1 * k, y0 + t + .06, 16 * k), (8 * k, y0 + t + .06, 29 * k)], '#FFFFFF',
                   w=2.6 * k)


@icone(CYBER, 'bouclier', 'Bouclier de sécurité', mag=1.2)
def _(s):
    _shield(s)


@icone(CYBER, 'cadenas', 'Cadenas (chiffrement)', mag=1.45)
def _(s):
    padlock(s, 0, -2, 0, k=1.3)


@icone(CYBER, 'cle', 'Clé (API, secret)', mag=1.3)
def _(s):
    s.prism(ngon(-14, 0, 9, 24), 0, 3, '#FBC02D')
    s.ell('z', (-14, 0, 3), 3.2, '#5D4037')
    s.prism([(-6, -2), (20, -2), (20, 2), (-6, 2)], 0, 3, '#FBC02D')
    for x, d in ((12, 5), (17, 3.6)):
        s.prism([(x, 2), (x + 3, 2), (x + 3, 2 + d), (x, 2 + d)], 0, 3, '#FBC02D')


@icone(CYBER, 'certificat', 'Certificat numérique (TLS)', mag=1.2)
def _(s):
    x0, x1, z0, z1, y = doc_y(s, 0, 0, 34, 40)
    s.text('y', (0, y, z1 - 8), 'CERTIFICAT', 3.6, '#37474F')
    lines_y(s, x0 + 4, x1 - 4, z1 - 14, 3, y, cols=('#B0BEC5',), gap=3.6, w=1.2)
    s.poly([(7, y + .02, 10), (9.5, y + .02, 2), (11.5, y + .02, 6), (13.5, y + .02, 2), (16, y + .02, 10)], '#C62828')
    s.ell('y', (11.5, y + .04, 11), 5, '#E53935')
    s.ell('y', (11.5, y + .06, 11), 3, '#EF9A9A', stroke=None)


@icone(CYBER, 'coffre-fort-secrets', 'Coffre-fort à secrets', mag=1.1)
def _(s):
    s.box(-18, -16, 0, 36, 32, 38, '#455A64', top='#546E7A')
    fy(s, -15, 15, 3, 35, 16, '#546E7A')
    s.cyl('y', (-2, 16, 20), 7, 2, '#B0BEC5', capcol='#CFD8DC')
    for a in range(0, 360, 30):
        r = math.radians(a)
        s.seg((-2 + 6 * math.cos(r), 18.05, 20 + 6 * math.sin(r)), (-2 + 5 * math.cos(r), 18.05, 20 + 5 * math.sin(r)), '#455A64', w=.6)
    s.seg((-2, 18.1, 20), (-2, 18.1, 24), '#C62828', w=1)
    s.seg((9, 16.5, 14), (9, 16.5, 26), '#CFD8DC', w=2.4, outline=True)
    for z in (8, 30):
        s.box(-17, 15, z - 2, 2, 2, 4, '#263238')


@icone(CYBER, 'mur-pare-feu', 'Mur pare-feu', mag=1.0)
def _(s):
    s.box(-32, -6, 0, 64, 12, 34, '#C62828', top='#E53935')
    for k in range(1, 6):
        z = k * 5.6
        s.seg((-32, 6.05, z), (32, 6.05, z), '#7F1D1D', w=.8)
        s.seg((32.05, -6, z), (32.05, 6, z), '#5C1515', w=.8)
    for k in range(6):
        off = 0 if k % 2 else 6
        for x in range(-32 + off, 32, 12):
            if x > -32:
                s.seg((x, 6.05, k * 5.6), (x, 6.05, (k + 1) * 5.6), '#7F1D1D', w=.8)
    for x in (-20, -4, 12, 26):
        s.cone('z', (x, 0, 34), 3.6, .3, 9 + (x % 7), '#FF9800', cap=False, stroke=OUT)


@icone(CYBER, 'sonde-ids', "Sonde de détection d'intrusion (IDS / IPS)", mag=1.1)
def _(s):
    s.box(-28, -16, 0, 56, 32, 10, '#263238', top='#37474F')
    ports_y(s, -24, 16, 2.5, 6, pitch=4.2, w=3.4, h=3.2)
    leds_y(s, [6, 9, 12], 16, 6, ['#43A047', '#FFB300', '#E53935'])
    s.ell('z', (6, -2, 10.05), 9, '#ECEFF1')
    s.ell('z', (6, -2, 10.1), 4.6, '#1E88E5', stroke=None)
    s.ell('z', (6, -2, 10.15), 2, '#0D1B2A', stroke=None)
    s.text('y', (20, 16, 6), 'IDS', 3, '#90A4AE')


@icone(CYBER, 'soc', 'Centre opérationnel de sécurité (SOC)', mag=.9)
def _(s):
    s.box(-38, -10, 0, 76, 26, 20, '#455A64', top='#546E7A')
    for cx, kind in ((-24, 'map'), (0, 'alert'), (24, 'graph')):
        x0, x1, z0, z1, y = monitor(s, cx, -2, 22, 16, z0=20)
        if kind == 'alert':
            fy(s, x0 + 1, x1 - 1, z0 + 1, z1 - 1, y, '#B71C1C', stroke=None)
            s.text('y', (cx, y + .02, (z0 + z1) / 2), 'ALERTE', 3.4, '#FFFFFF')
        elif kind == 'map':
            for px, pz in ((-3, 4), (2, 7), (5, 3), (-6, 9)):
                s.ell('y', (cx + px, y + .02, z0 + pz), .9, '#FF5252', stroke=None, n=10)
        else:
            screen_curve(s, x0 + 1, x1 - 1, z0 + 1, z1 - 2, y, lambda t: .3 + .5 * abs(math.sin(t * 7)) * t, '#FFD740', w=.8)
    s.box(-14, 4, 20, 28, 8, 1.4, '#263238')


@icone(CYBER, 'logiciel-malveillant', 'Logiciel malveillant (virus)', mag=1.2)
def _(s):
    c = (0, 0, 20)
    dirs = []
    for i in range(14):
        z = 1 - 2 * (i + .5) / 14
        r = math.sqrt(1 - z * z)
        a = i * 2.39996
        dirs.append((r * math.cos(a), r * math.sin(a), z))
    back = [d for d in dirs if d[0] + d[1] + d[2] < 0]
    front = [d for d in dirs if d[0] + d[1] + d[2] >= 0]

    def spike(d):
        a = (c[0] + d[0] * 11, c[1] + d[1] * 11, c[2] + d[2] * 11)
        b = (c[0] + d[0] * 17, c[1] + d[1] * 17, c[2] + d[2] * 17)
        s.seg(a, b, '#8E1B1B', w=1.6, outline=True)
        s.sphere(b, 2, '#E53935')
    for d in back:
        spike(d)
    s.sphere(c, 12, '#C62828')
    for d in front:
        spike(d)


@icone(CYBER, 'attaquant', 'Attaquant (pirate)', mag=1.5)
def _(s):
    person(s, -6, -2, '#212121', skin='#2B2B2B', legs='#111111')
    s.box(2, 2, 0, 20, 12, 8, '#424242', top='#4F4F4F')
    s.box(5, 4, 8, 14, 8, 1, '#9E9E9E')
    s.poly([(5, 4, 9), (19, 4, 9), (19, 2.6, 18), (5, 2.6, 18)], '#9E9E9E')
    s.poly([(6, 3.9, 10), (18, 3.9, 10), (18, 2.7, 17), (6, 2.7, 17)], '#0B1D0B')
    for i in range(3):
        za = 16 - i * 2
        s.seg((8, 3.0 + i * .3, za), (15 - i, 3.0 + i * .3, za), '#69F0AE', w=.7, cap='butt')


@icone(CYBER, 'hameconnage', 'Hameçonnage (phishing)', mag=1.2)
def _(s):
    slab_y(s, rrect(-20, 0, 20, 26, 2), -2, 3, '#ECEFF1')
    y = 1.06
    s.polyline([(-19, y, 25), (0, y, 12), (19, y, 25)], '#90A4AE', w=1.2)
    s.seg((6, y + 1, 48), (6, y + 1, 22), '#616161', w=.9)
    s.polyline([(6, y + 1, 22)] + [(6 + 4 * math.sin(math.radians(a)) - 4 * 0, y + 1, 18 + 4 * math.cos(math.radians(a)))
                                   for a in range(0, 200, 20)], '#9E9E9E', w=1.6, outline=True)
    s.ell('y', (-11, y + .02, 7), 4, '#E53935')
    s.text('y', (-11, y + .04, 7), '!', 5, '#FFFFFF')


@icone(CYBER, 'authentification-mfa', 'Authentification multifacteur (MFA)', mag=1.2)
def _(s):
    slab_y(s, rrect(-12, 0, 12, 44, 3), -2, 3, '#263238')
    y = 1.05
    fy(s, -10.4, 10.4, 3, 41, y, '#ECEFF1', stroke=None)
    s.text('y', (0, y + .02, 33), 'Code', 3, '#607D8B')
    s.text('y', (0, y + .02, 27), '482 913', 4.6, '#263238')
    s.ell('y', (0, y + .02, 14), 6, '#43A047', stroke=None)
    s.polyline([(-3, y + .04, 14), (-.8, y + .04, 11.6), (3.4, y + .04, 16.6)], '#FFFFFF', w=1.4)


@icone(CYBER, 'tunnel-vpn', 'Tunnel VPN', mag=.95)
def _(s):
    for x0 in (-44, 32):
        s.box(x0, -9, 0, 12, 18, 22, '#37474F', top='#455A64')
    s.seg((-32, 0, 11), (32, 0, 11), '#FFB300', w=1.4, dash='3 2')
    s.cyl('x', (-32, 0, 11), 8, 64, '#4FC3F7', capcol='#B3E5FC', opacity=.4)
    padlock(s, 0, -2, 20, k=.6)


@icone(CYBER, 'sauvegarde', 'Sauvegarde et restauration', mag=1.15)
def _(s):
    pts = [(21 * math.cos(math.radians(a)), 21 * math.sin(math.radians(a)), 12) for a in range(150, 470, 10)]
    s.polyline(pts[:16], '#43A047', w=2.4)
    z = dbstack(s, '#1E88E5', r=14)
    s.polyline(pts[15:], '#43A047', w=2.4)
    e = pts[-1]
    a = math.radians(470)
    tx, ty = -math.sin(a), math.cos(a)
    s.poly([(e[0] + tx * 4, e[1] + ty * 4, 12), (e[0] - ty * 3, e[1] + tx * 3, 12), (e[0] + ty * 3, e[1] - tx * 3, 12)],
           '#43A047')


@icone(CYBER, 'analyse-vulnerabilites', 'Analyse de vulnérabilités', mag=1.25)
def _(s):
    for k in (-1, 0, 1):
        for sgn in (-1, 1):
            s.seg((-16 + k * 3, -12 + sgn * 3, .1), (-16 + k * 4, -12 + sgn * 7, .1), '#3E2723', w=.8)
    s.ell('z', (-16, -12, 0), 6, '#6D4C41')
    s.sphere((-16, -12, 2), 3.6, '#8D6E63')
    s.seg((10, 4, 6), (18, 4, -2), '#5D4037', w=3, outline=True)
    s.ring('y', (2, 4, 16), 11, 8.4, '#455A64')
    s.ell('y', (2, 4, 16), 8.4, '#B3E5FC', stroke=None) if False else None
    s.poly([(2 + 8.4 * math.cos(math.radians(a)), 4.02, 16 + 8.4 * math.sin(math.radians(a))) for a in range(0, 360, 12)],
           '#B3E5FC', stroke=None, extra=' fill-opacity=".45"')


@icone(CYBER, 'pot-de-miel', 'Pot de miel (honeypot)', mag=1.25)
def _(s):
    s.cyl('z', (0, 0, 0), 12, 20, '#F9A825', capcol='#FFB300')
    s.cyl('z', (0, 0, 20), 9, 3, '#F57F17')
    s.cyl('z', (0, 0, 23), 11, 3, '#8D6E63', capcol='#A1887F')
    for a, h in ((30, 7), (55, 4), (75, 9)):
        r = math.radians(a)
        x, y = 12.05 * math.cos(r), 12.05 * math.sin(r)
        s.seg((x, y, 20), (x, y, 20 - h), '#F57F17', w=2.2)
    s.text('f', (8.6, 8.6, 9), 'HONEYPOT', 2.8, '#5D4037')


@icone(CYBER, 'cle-securite', 'Clé de sécurité matérielle (FIDO)', mag=1.7)
def _(s):
    s.box(8, -4, .6, 7, 8, 3, SILVER)
    s.box(-12, -6, 0, 20, 12, 4, '#212121', top='#2B2B2B')
    s.ell('z', (-3, 0, 4), 3.6, '#C9A227')
    s.ell('z', (-12, 0, 4), 1.6, '#9E9E9E')


# =============================================================================
# TRAFIC, ROUTES ET VÉHICULES
# =============================================================================
BATI = 'Bâtiments et sites'
IOT = 'IoT et bâtiment connecté'
TROT, ASPH, LIGNE = '#B9BEC4', '#4A4F55', '#FFFFFF'


def _sol(s, L=38):
    s.box(-L, -L, 0, 2 * L, 2 * L, 3, TROT, top='#C9CED4')
    return 3


def _route_x(s, z, w=16, L=38, centre=True, stop=None):
    fz(s, -L, L, -w, w, z + .01, ASPH, stroke=None)
    for y in (-w + 1.6, w - 1.6):
        s.seg((-L, y, z + .02), (L, y, z + .02), LIGNE, w=.8, cap='butt')
    if centre:
        s.seg((-L, 0, z + .02), (L, 0, z + .02), LIGNE, w=.9, cap='butt', dash='4 3')


def car(s, x0=0.0, col='#E53935', L=44, w=20, roof=None, glass='#9FD3F2'):
    hx, hw = L / 2, w / 2
    for x in (x0 - hx + 10, x0 + hx - 10):
        s.cyl('y', (x, -hw - 1, 5), 5, 3, '#1E1E1E', capcol='#2B2B2B', n=20)
    s.box(x0 - hx, -hw, 3, L, w, 9, col)
    prof = [(x0 - hx + 6, 12), (x0 + hx - 10, 12), (x0 + hx - 16, 20), (x0 - hx + 10, 20)]
    slab_y(s, prof, -hw + 1.5, w - 3, roof or col)
    yf = hw - 1.5 + .03
    s.poly([(x0 - hx + 8, yf, 13), (x0 + hx - 12, yf, 13), (x0 + hx - 16.4, yf, 19), (x0 - hx + 10.6, yf, 19)], glass)
    s.seg((x0, yf, 13), (x0, yf, 19), roof or col, w=1.4, cap='butt')
    s.poly([(x0 + hx - 10.7, -hw + 2.6, 12.9), (x0 + hx - 15.3, -hw + 2.6, 19.1), (x0 + hx - 15.3, hw - 2.6, 19.1),
            (x0 + hx - 10.7, hw - 2.6, 12.9)], glass)
    fx(s, -hw + 1.5, -hw + 5, 8, 10.5, x0 + hx + .02, '#FFF59D', sw=.4)
    fx(s, hw - 5, hw - 1.5, 8, 10.5, x0 + hx + .02, '#FFF59D', sw=.4)
    for x in (x0 - hx + 10, x0 + hx - 10):
        s.cyl('y', (x, hw - 2, 5), 5, 3, '#1E1E1E', capcol='#2B2B2B', n=20)
        s.ell('y', (x, hw + 1.05, 5), 2.4, SILVER, stroke=None, n=16)


def wheels_y(s, xs, hw, r=5.5, z=5.5):
    for x in xs:
        s.cyl('y', (x, hw - 2, z), r, 3, '#1E1E1E', capcol='#2B2B2B', n=20)
        s.ell('y', (x, hw + 1.05, z), r * .45, SILVER, stroke=None, n=16)


@icone(TRAFIC, 'route', 'Route', mag=1.0)
def _(s):
    z = _sol(s)
    _route_x(s, z)


@icone(TRAFIC, 'carrefour', 'Carrefour', mag=1.0)
def _(s):
    z = _sol(s)
    fz(s, -38, 38, -16, 16, z + .01, ASPH, stroke=None)
    fz(s, -16, 16, -38, 38, z + .01, ASPH, stroke=None)
    for a, b in ((-38, -18), (18, 38)):
        s.seg((a, 0, z + .02), (b, 0, z + .02), LIGNE, w=.9, cap='butt', dash='4 3')
        s.seg((0, a, z + .02), (0, b, z + .02), LIGNE, w=.9, cap='butt', dash='4 3')
    for k in range(6):
        for sgn in (-1, 1):
            fz(s, sgn * 18 - 1, sgn * 18 + 1, -14 + k * 5.2, -11.6 + k * 5.2, z + .03, LIGNE, stroke=None) if False else None
    for sgn in (-1, 1):
        for k in range(6):
            yy = -14 + k * 5.2
            fz(s, sgn * 20 - 2.5, sgn * 20 + 2.5, yy, yy + 2.6, z + .03, LIGNE, stroke=None)
            fz(s, yy, yy + 2.6, sgn * 20 - 2.5, sgn * 20 + 2.5, z + .03, LIGNE, stroke=None)


@icone(TRAFIC, 'carrefour-t', 'Carrefour en T', mag=1.0)
def _(s):
    z = _sol(s)
    fz(s, -38, 38, -16, 16, z + .01, ASPH, stroke=None)
    fz(s, -16, 16, 16, 38, z + .01, ASPH, stroke=None)
    s.seg((-38, 0, z + .02), (38, 0, z + .02), LIGNE, w=.9, cap='butt', dash='4 3')
    s.seg((0, 18, z + .02), (0, 38, z + .02), LIGNE, w=.9, cap='butt', dash='4 3')
    s.seg((-38, -14.4, z + .02), (38, -14.4, z + .02), LIGNE, w=.8, cap='butt')
    s.seg((0, 17, z + .02), (16, 17, z + .02), LIGNE, w=1.4, cap='butt')


@icone(TRAFIC, 'rond-point', 'Rond-point', mag=1.0)
def _(s):
    z = _sol(s)
    fz(s, -38, 38, -10, 10, z + .01, ASPH, stroke=None)
    fz(s, -10, 10, -38, 38, z + .01, ASPH, stroke=None)
    s.ring('z', (0, 0, z + .02), 30, 13, ASPH, stroke=None)
    s.ell('z', (0, 0, z + .03), 22, 'none', stroke=LIGNE, sw=.6)
    s.cyl('z', (0, 0, z), 13, 2, '#BDBDBD', capcol='#7CB342')
    s.cone('z', (0, 0, z + 2), 6, .5, 12, '#43A047', cap=False)
    s.cyl('z', (0, 0, z + 2), 1, 3, '#6D4C41')


@icone(TRAFIC, 'virage', 'Virage', mag=1.0)
def _(s):
    z = _sol(s)
    cx, cy = -38, -38
    outer = [(cx + 62 * math.cos(math.radians(a)), cy + 62 * math.sin(math.radians(a))) for a in range(0, 91, 6)]
    inner = [(cx + 30 * math.cos(math.radians(a)), cy + 30 * math.sin(math.radians(a))) for a in range(90, -1, -6)]
    pts = [p for p in outer + inner if -38 <= p[0] <= 38.01 and -38 <= p[1] <= 38.01] or outer + inner
    clip = [(max(-38, min(38, x)), max(-38, min(38, y))) for x, y in outer + inner]
    s.poly([(x, y, z + .01) for x, y in clip], ASPH, stroke=None)
    s.polyline([(cx + 46 * math.cos(math.radians(a)), cy + 46 * math.sin(math.radians(a)), z + .02) for a in range(0, 91, 5)],
               LIGNE, w=.9, dash='4 3')


@icone(TRAFIC, 'passage-pieton', 'Passage piéton', mag=1.0)
def _(s):
    z = _sol(s)
    _route_x(s, z, centre=False)
    for k in range(6):
        yy = -13.5 + k * 5
        fz(s, -6, 6, yy, yy + 2.6, z + .03, LIGNE, stroke=None)


@icone(TRAFIC, 'autoroute', 'Autoroute (2 × 2 voies)', mag=1.0)
def _(s):
    s.box(-38, -38, 0, 76, 76, 3, '#7CB342', top='#8BC34A')
    z = 3
    for y0, y1 in ((-30, -3), (3, 30)):
        fz(s, -38, 38, y0, y1, z + .01, ASPH, stroke=None)
        s.seg((-38, (y0 + y1) / 2, z + .02), (38, (y0 + y1) / 2, z + .02), LIGNE, w=.8, cap='butt', dash='6 4')
        for y in (y0 + 1.4, y1 - 1.4):
            s.seg((-38, y, z + .02), (38, y, z + .02), LIGNE, w=.7, cap='butt')
    s.box(-38, -1.2, z, 76, 2.4, 3.2, '#B0BEC5')


@icone(TRAFIC, 'parking', 'Parking', mag=1.0)
def _(s):
    z = _sol(s)
    fz(s, -36, 36, -36, 36, z + .01, ASPH, stroke=None)
    for y0 in (-34, 14):
        for k in range(7):
            x = -33 + k * 11
            s.seg((x, y0, z + .02), (x, y0 + 20, z + .02), LIGNE, w=.8, cap='butt')
    s.text('z', (0, 0, z + .03), 'P', 16, '#FFFFFF')


@icone(TRAFIC, 'feu-tricolore', 'Feu tricolore', mag=1.15)
def _(s):
    s.cast = .5
    s.cyl('z', (0, 0, 0), 4, 2, '#78909C')
    pole(s, 0, 0, 36, r=1.6, col='#455A64')
    s.box(-4.5, -3, 34, 9, 6, 24, '#263238', top='#37474F')
    for z, c in ((52, '#FF1744'), (45, '#5D4300'), (38, '#1B3D1B')):
        s.ell('y', (0, 3.05, z), 2.8, c, stroke=OUT, n=20)
        s.box(-3.4, 3, z + 2.4, 6.8, 2.4, .8, '#263238')


@icone(TRAFIC, 'feu-pieton', 'Feu piéton', mag=1.25)
def _(s):
    s.cast = .5
    pole(s, 0, 0, 30, r=1.4, col='#455A64')
    s.box(-4, -3, 28, 8, 6, 16, '#263238', top='#37474F')
    fy(s, -2.8, 2.8, 37, 42.6, 3.03, '#5A1010')
    fy(s, -2.8, 2.8, 29.6, 35.2, 3.03, '#00E676')
    s.ell('y', (0, 3.06, 34.2), .6, '#1B3D1B', stroke=None, n=8)
    fy(s, -.5, .5, 30.4, 33.4, 3.06, '#1B3D1B', stroke=None)


@icone(TRAFIC, 'panneau-stop', 'Panneau stop', mag=1.25)
def _(s):
    s.cast = .5
    pole(s, 0, 0, 36, r=1.1)
    slab_y(s, ngon(0, 44, 11, 8, 22.5), 1, 1.2, '#FFFFFF')
    s.poly([(x, 2.23, z) for x, z in ngon(0, 44, 9.8, 8, 22.5)], '#D32F2F', stroke=None)
    s.text('y', (0, 2.26, 44), 'STOP', 5.6, '#FFFFFF')


@icone(TRAFIC, 'panneau-limitation', 'Panneau de limitation de vitesse', mag=1.25)
def _(s):
    s.cast = .5
    pole(s, 0, 0, 34, r=1.1)
    slab_y(s, ngon(0, 44, 11, 28), 1, 1.2, '#FFFFFF')
    s.ell('y', (0, 2.23, 44), 10.4, '#D32F2F', stroke=None)
    s.ell('y', (0, 2.25, 44), 8, '#FFFFFF', stroke=None)
    s.text('y', (0, 2.27, 44), '50', 9, '#212121')


@icone(TRAFIC, 'panneau-danger', 'Panneau de danger', mag=1.25)
def _(s):
    s.cast = .5
    pole(s, 0, 0, 34, r=1.1)
    slab_y(s, ngon(0, 44, 13, 3, 90), 1, 1.2, '#FFFFFF')
    s.poly([(x, 2.23, z) for x, z in ngon(0, 44, 12, 3, 90)], '#D32F2F', stroke=None)
    s.poly([(x, 2.25, z) for x, z in ngon(0, 44, 7.6, 3, 90)], '#FFFFFF', stroke=None)
    s.text('y', (0, 2.27, 42.6), '!', 7, '#212121')


@icone(TRAFIC, 'panneau-direction', 'Panneau de direction', mag=1.05)
def _(s):
    s.cast = .5
    for x in (-14, 14):
        pole(s, x, 0, 30, r=1.1)
    slab_y(s, rrect(-24, 28, 24, 46, 1.5), 1, 1.2, '#1565C0')
    s.text('y', (-20, 2.25, 41), '← Centre-ville', 4, '#FFFFFF', anchor='start')
    s.text('y', (-20, 2.25, 33), '→ Aéroport  12', 4, '#FFFFFF', anchor='start')


@icone(TRAFIC, 'panneau-message-variable', 'Panneau à message variable', mag=.95)
def _(s):
    s.cast = .5
    for x in (-22, 22):
        pole(s, x, 0, 32, r=1.6, col='#78909C')
    s.box(-30, -3, 30, 60, 6, 18, '#263238', top='#37474F')
    fy(s, -28, 28, 32, 46, 3.02, '#111111')
    s.text('y', (0, 3.05, 42), 'BOUCHON', 5, '#FFB300')
    s.text('y', (0, 3.05, 35.5), 'À 2 KM', 5, '#FFB300')


@icone(TRAFIC, 'lampadaire', 'Lampadaire', mag=.95)
def _(s):
    s.cast = .3
    s.cyl('z', (0, 0, 0), 3.6, 3, '#78909C')
    pole(s, 0, 0, 74, r=1.6, col='#607D8B')
    s.polyline([(0, 0, 72), (6, 0, 76), (18, 0, 77)], '#607D8B', w=2.2, outline=True)
    s.box(12, -3.5, 74, 14, 7, 3, '#455A64', top='#546E7A')
    s.poly([(13, -2.5, 74), (25, -2.5, 74), (25, 2.5, 74), (13, 2.5, 74)], '#FFF59D', stroke=None) if False else None
    fy(s, 13, 25, 74, 75.2, 3.53, '#FFF59D', stroke=None)


@icone(TRAFIC, 'radar-vitesse', 'Radar de vitesse', mag=1.05)
def _(s):
    s.cast = .45
    pole(s, 0, 0, 34, r=2, col='#78909C')
    s.box(-8, -6, 32, 16, 12, 18, '#ECEFF1')
    fy(s, -6, 6, 38, 47, 6, '#263238')
    s.ell('y', (-2.5, 6.05, 42.5), 2.6, '#0D1B2A', stroke=OUT, n=16)
    s.ell('y', (3.2, 6.05, 42.5), 1.8, '#FFF59D', stroke=OUT, n=16)
    s.text('y', (0, 6.05, 35), 'CONTRÔLE', 2.4, '#455A64')


@icone(TRAFIC, 'armoire-carrefour', 'Armoire de contrôle des feux', mag=1.2)
def _(s):
    s.box(-12, -9, 0, 24, 18, 4, '#9E9E9E')
    s.box(-11, -8, 4, 22, 16, 30, '#B0BEC5', top='#CFD8DC')
    fy(s, -9, 9, 6, 32, 8.02, '#BCC6CC')
    for z in range(8, 16, 2):
        s.seg((-7, 8.06, z), (7, 8.06, z), '#90A4AE', w=.8)
    s.box(6, 8, 18, 1.4, 1.4, 4, '#455A64')
    fy(s, -6, 2, 24, 29, 8.05, '#FDD835')
    s.text('y', (-2, 8.08, 26.5), '⚡', 3.6, '#263238')


@icone(TRAFIC, 'boucle-detection', 'Boucle de détection', mag=1.0)
def _(s):
    z = _sol(s)
    _route_x(s, z)
    for y0 in (-12, 3):
        s.polyline([(-12, y0, z + .03), (4, y0, z + .03), (4, y0 + 9, z + .03), (-12, y0 + 9, z + .03), (-12, y0, z + .03)],
                   '#FFD54F', w=.9)
        s.seg((-12, y0 + 4.5, z + .03), (-12, 18, z + .03), '#FFD54F', w=.6, dash='1.5 1')
    s.box(-18, 22, z, 10, 8, 16, '#B0BEC5', top='#CFD8DC')


@icone(TRAFIC, 'barriere-levante', 'Barrière levante', mag=.95)
def _(s):
    s.box(-34, -6, 0, 12, 12, 24, '#FBC02D', top='#FDD835')
    fy(s, -32, -24, 6, 12, 6.03, '#263238')
    s.seg((-22, 0, 20), (40, 0, 20), '#FFFFFF', w=2.6, outline=True, cap='butt')
    s.seg((-18, 0, 20), (40, 0, 20), '#E53935', w=2.2, cap='butt', dash='4 4')
    s.cyl('y', (-22, 6, 20), 2.4, 1.4, '#455A64')
    s.cbox(40, 0, 0, 3, 3, 18, '#455A64')


@icone(TRAFIC, 'abribus', 'Abribus', mag=.9)
def _(s):
    for x in (-28, 28):
        s.box(x - 1, -12, 0, 2, 2, 36, '#607D8B')
    s.poly([(-28, -11, 3), (28, -11, 3), (28, -11, 34), (-28, -11, 34)], '#B3E5FC', extra=' fill-opacity=".45"')
    s.box(-20, -8, 8, 40, 6, 2, '#8D6E63')
    for x in (-16, 16):
        s.box(x - 1, -7, 0, 2, 4, 8, '#607D8B')
    s.box(-32, -14, 36, 64, 22, 2.4, '#37474F', top='#455A64')
    for x in (-28, 28):
        s.box(x - 1, 6, 0, 2, 2, 36, '#607D8B')
    fy(s, 30, 36, 18, 34, 8.02, '#FFFFFF') if False else None
    s.text('y', (0, 8, 37.2), 'ARRÊT DE BUS', 2.8, '#FFFFFF')


@icone(TRAFIC, 'horodateur', 'Horodateur', mag=1.3)
def _(s):
    s.box(-8, -6, 0, 16, 12, 6, '#455A64')
    s.box(-7, -5, 6, 14, 10, 30, '#1E88E5', top='#42A5F5')
    fy(s, -5, 5, 26, 33, 5.02, '#B2EBF2')
    s.text('y', (0, 5.05, 29.5), '1 h', 3, '#263238')
    for i in range(3):
        for j in range(2):
            fy(s, -4 + i * 3, -2 + i * 3, 18 + j * 3, 20 + j * 3, 5.03, '#ECEFF1', stroke=None)
    fy(s, -4, 4, 10, 12, 5.03, '#263238', stroke=None)
    s.text('y', (0, 5.05, 38), 'P', 6, '#FFFFFF') if False else None


@icone(TRAFIC, 'cone-chantier', 'Cône de chantier', mag=1.6)
def _(s):
    s.box(-8, -8, 0, 16, 16, 1.6, '#263238', top='#37474F')
    s.cone('z', (0, 0, 1.6), 6, .9, 22, '#FF6D00', cap=False)
    s.cone('z', (0, 0, 9), 4.3, 3.1, 5, '#FFFFFF', cap=False)
    s.cone('z', (0, 0, 17), 2.5, 1.6, 3, '#FFFFFF', cap=False)


@icone(TRAFIC, 'glissiere-securite', 'Glissière de sécurité', mag=1.0)
def _(s):
    for x in range(-34, 36, 17):
        s.box(x - 1, -1, 0, 2, 2, 12, '#78909C')
    s.box(-38, 1, 5, 76, 2, 6, '#B0BEC5', top='#CFD8DC')
    s.seg((-38, 3.05, 8), (38, 3.05, 8), '#90A4AE', w=1)


@icone(TRAFIC, 'borne-appel-urgence', "Borne d'appel d'urgence", mag=1.3)
def _(s):
    s.box(-7, -6, 0, 14, 12, 4, '#9E9E9E')
    s.box(-6, -5, 4, 12, 10, 34, '#FF6F00', top='#FF8F00')
    fy(s, -4, 4, 26, 34, 5.02, '#FFFFFF')
    s.text('y', (0, 5.05, 30), 'SOS', 4, '#D32F2F')
    s.ell('y', (0, 5.03, 18), 3, '#263238', n=16)


@icone(TRAFIC, 'voiture', 'Voiture', mag=1.05)
def _(s):
    car(s)


@icone(TRAFIC, 'taxi', 'Taxi', mag=1.05)
def _(s):
    car(s, col='#FDD835')
    s.cbox(-1, 0, 20, 8, 4, 3, '#FFFFFF')
    s.text('y', (-1, 2, 21.5), 'TAXI', 2, '#212121')


@icone(TRAFIC, 'voiture-police', 'Voiture de police', mag=1.05)
def _(s):
    car(s, col='#FFFFFF', roof='#1565C0')
    fy(s, -22, 22, 6, 9, 10.03, '#1565C0', stroke=None)
    s.cbox(-4, -3, 20, 4, 4, 2.4, '#1E88E5')
    s.cbox(-4, 3, 20, 4, 4, 2.4, '#E53935')


@icone(TRAFIC, 'vehicule-autonome', 'Véhicule autonome', mag=1.05)
def _(s):
    car(s, col='#ECEFF1', roof='#CFD8DC')
    s.cyl('z', (-3, 0, 20), 3.6, 4, '#263238', capcol='#37474F')
    s.patch((-3, 0), 3.65, 21, 23, 0, 90, '#4FC3F7')


@icone(TRAFIC, 'camionnette', 'Camionnette', mag=1.0)
def _(s):
    for x in (-12, 14):
        s.cyl('y', (x, -11, 5.5), 5.5, 3, '#1E1E1E', n=20)
    s.box(-24, -10, 3, 34, 20, 26, '#ECEFF1')
    s.box(10, -10, 3, 14, 20, 14, '#ECEFF1')
    s.poly([(10, -10, 17), (24, -10, 17), (16, -10, 29), (10, -10, 29)], '#ECEFF1') if False else None
    slab_y(s, [(10, 17), (24, 17), (16, 29), (10, 29)], -10, 20, '#ECEFF1')
    s.poly([(17, -8, 18), (22.2, -8, 18), (15.8, -8, 27.6) if False else (16.5, -8, 27), (16.5, 8, 27), (22.2, 8, 18), (17, 8, 18)],
           '#9FD3F2') if False else None
    s.poly([(22.6, -8.5, 18.2), (16.6, -8.5, 27.2), (16.6, 8.5, 27.2), (22.6, 8.5, 18.2)], '#9FD3F2')
    s.poly([(12, 10.03, 18), (20, 10.03, 18), (15.5, 10.03, 26), (12, 10.03, 26)], '#9FD3F2')
    wheels_y(s, (-12, 14), 10)


@icone(TRAFIC, 'ambulance', 'Ambulance', mag=1.0)
def _(s):
    for x in (-12, 14):
        s.cyl('y', (x, -11, 5.5), 5.5, 3, '#1E1E1E', n=20)
    s.box(-24, -10, 3, 34, 20, 26, '#FFFFFF')
    slab_y(s, [(10, 3), (24, 3), (24, 17), (16, 29), (10, 29)], -10, 20, '#FFFFFF')
    fy(s, -24, 24, 9, 12, 10.03, '#E53935', stroke=None)
    s.poly([(22.6, -8.5, 18.2), (16.6, -8.5, 27.2), (16.6, 8.5, 27.2), (22.6, 8.5, 18.2)], '#9FD3F2')
    fy(s, -12, -8, 15, 25, 10.04, '#E53935', stroke=None)
    fy(s, -15, -5, 18, 22, 10.04, '#E53935', stroke=None)
    s.cbox(4, 0, 29, 6, 10, 2.4, '#1E88E5')
    wheels_y(s, (-12, 14), 10)


@icone(TRAFIC, 'bus', 'Bus', mag=.85)
def _(s):
    for x in (-24, 24):
        s.cyl('y', (x, -12, 6), 6, 3, '#1E1E1E', n=20)
    s.box(-38, -11, 3, 76, 22, 28, '#1E88E5', top='#42A5F5')
    for k in range(7):
        x = -34 + k * 9.6
        fy(s, x, x + 8.4, 16, 27, 11.03, '#B3E5FC')
    fy(s, 28, 35, 5, 27, 11.03, '#90CAF9')
    fx(s, -9, 9, 14, 28, 38.03, '#B3E5FC')
    fx(s, -6, 6, 29, 30.5, 38.04, '#FFB300', stroke=None)
    wheels_y(s, (-24, 24), 11, r=6, z=6)


@icone(TRAFIC, 'camion', 'Camion poids lourd', mag=.85)
def _(s):
    for x in (-30, -20, 26):
        s.cyl('y', (x, -12, 6), 6, 3, '#1E1E1E', n=20)
    s.box(-40, -11, 6, 56, 22, 30, '#ECEFF1')
    s.box(18, -11, 3, 20, 22, 26, '#E53935')
    fx(s, -8, 8, 16, 26, 38.03, '#9FD3F2')
    fy(s, 22, 32, 16, 25, 11.03, '#9FD3F2')
    s.box(16, -11, 3, 2, 22, 4, '#424242')
    wheels_y(s, (-30, -20, 26), 11, r=6, z=6)


@icone(TRAFIC, 'tramway', 'Tramway', mag=.8)
def _(s):
    for y in (-6, 6):
        s.seg((-44, y, 0), (44, y, 0), '#78909C', w=1.4)
    s.box(-40, -10, 2, 80, 20, 28, '#ECEFF1')
    fy(s, -40, 40, 2, 8, 10.02, '#C62828', stroke=None)
    for k in range(8):
        x = -37 + k * 9.6
        fy(s, x, x + 8, 14, 26, 10.03, '#263238')
    fx(s, -8, 8, 12, 28, 40.03, '#263238')
    s.polyline([(-6, 0, 30), (2, 0, 38), (-4, 0, 44), (8, 0, 44)], '#455A64', w=1.2, outline=True)


@icone(TRAFIC, 'moto', 'Moto', mag=1.3)
def _(s):
    for x in (-13, 13):
        s.ring('y', (x, 0, 7), 7, 4.4, '#1E1E1E')
        s.ell('y', (x, 0, 7), 1.6, SILVER, stroke=None)
    s.polyline([(-13, 0, 7), (-4, 0, 14), (8, 0, 13), (13, 0, 7)], '#757575', w=1.6, outline=True)
    s.cbox(0, 0, 10, 12, 7, 6, '#E53935')
    s.box(-12, -3, 15, 12, 6, 2, '#212121')
    s.seg((10, 0, 13), (12, 0, 22), '#757575', w=1.6, outline=True)
    s.seg((12, -5, 22), (12, 5, 22), '#212121', w=1.6, outline=True)


@icone(TRAFIC, 'velo', 'Vélo', mag=1.4)
def _(s):
    for x in (-12, 12):
        s.ring('y', (x, 0, 8), 8, 7, '#263238')
        s.ell('y', (x, 0, 8), 1, SILVER, stroke=None)
    fr = [(-12, 0, 8), (-2, 0, 8), (-5, 0, 18), (-12, 0, 8)]
    s.polyline(fr, '#43A047', w=1.4, outline=True)
    s.polyline([(-2, 0, 8), (9, 0, 18), (-5, 0, 18)], '#43A047', w=1.4, outline=True)
    s.seg((9, 0, 18), (12, 0, 8), '#43A047', w=1.4, outline=True)
    s.seg((9, 0, 18), (10, 0, 22), '#43A047', w=1.4, outline=True)
    s.seg((10, -4, 22), (10, 4, 22), '#263238', w=1.4, outline=True)
    s.box(-8, -1.5, 20, 6, 3, 1.4, '#263238')
    s.seg((-5, 0, 18), (-5, 0, 20), '#43A047', w=1.4)


@icone(TRAFIC, 'pieton', 'Piéton', mag=1.9)
def _(s):
    person(s, 0, 0, '#FB8C00')


@icone(TRAFIC, 'drone', 'Drone', mag=1.1)
def _(s):
    s.cast = .5
    z = 18
    arms = [(-16, -16), (16, -16), (-16, 16), (16, 16)]
    for x, y in arms:
        s.seg((0, 0, z), (x, y, z), '#37474F', w=1.8, outline=True)
    s.cbox(0, 0, z - 3, 12, 12, 6, '#ECEFF1')
    s.cyl('x', (6, 0, z - 4), 2, 1.6, '#263238', capcol='#4FC3F7')
    for x, y in arms:
        s.cyl('z', (x, y, z), 2, 3, '#263238')
        s.ell('z', (x, y, z + 3.2), 9, '#B0BEC5', stroke='#78909C', sw=.4)


# =============================================================================
# CAMÉRAS ET SÛRETÉ
# =============================================================================

def bullet(s, ox=0.0, oy=0.0, oz=20.0, k=1.0, col='#F5F5F5', mount=True):
    if mount:
        s.box(ox - 15 * k, oy - 5 * k, oz - 6 * k, 2.4 * k, 10 * k, 12 * k, col)
        s.seg((ox - 12.6 * k, oy, oz), (ox - 6 * k, oy, oz + 3 * k), dark(col, .25), w=2.6 * k, outline=True)
    s.cyl('x', (ox - 8 * k, oy, oz + 5 * k), 5 * k, 22 * k, col, capcol='#1A1A1A')
    s.box(ox - 9 * k, oy - 6 * k, oz + 9 * k, 26 * k, 12 * k, 1.6 * k, col)
    s.ell('x', (ox + 14.05 * k, oy, oz + 5 * k), 3 * k, '#111111', stroke=None)
    s.ell('x', (ox + 14.1 * k, oy, oz + 5 * k), 1.3 * k, '#3A5A80', stroke=None)


@icone(VIDEO, 'camera-bullet', 'Caméra tube (bullet)', mag=1.4)
def _(s):
    bullet(s, 0, 0, 14)


@icone(VIDEO, 'camera-thermique', 'Caméra thermique', mag=1.4)
def _(s):
    bullet(s, 0, 0, 14, col='#546E7A')
    s.text('z', (4, 0, 24.7), 'THERMIQUE', 2.4, '#FFB74D')


@icone(VIDEO, 'camera-dome', 'Caméra dôme', mag=1.5)
def _(s):
    s.cyl('z', (0, 0, 0), 14, 4, '#F5F5F5', capcol='#FFFFFF')
    s.dome((0, 0, 4), 10.5, '#263238', squash=.8, opacity=.92)
    s.ring('z', (0, 0, 4), 11.6, 10.5, '#E0E0E0', stroke=None)


@icone(VIDEO, 'camera-ptz', 'Caméra motorisée (PTZ)', mag=1.25)
def _(s):
    s.cast = .6
    s.box(-20, -6, 30, 3, 12, 16, '#ECEFF1')
    s.polyline([(-17, 0, 40), (0, 0, 40), (0, 0, 34)], '#CFD8DC', w=3, outline=True)
    s.cyl('z', (0, 0, 25), 8, 9, '#ECEFF1', capcol='#FFFFFF')
    s.sphere((0, 0, 21), 7.6, '#263238')
    s.ell('x', (6.2, 2, 19.5), 2, '#3A5A80', stroke=None) if False else None


@icone(VIDEO, 'camera-fisheye', 'Caméra panoramique 360°', mag=1.5)
def _(s):
    s.cyl('z', (0, 0, 0), 16, 3.4, '#F5F5F5', capcol='#FFFFFF')
    s.dome((0, 0, 3.4), 6, '#263238', squash=.7, opacity=.95)
    for a in range(0, 360, 45):
        r = math.radians(a)
        s.ell('z', (12 * math.cos(r), 12 * math.sin(r), 3.45), .7, '#B0BEC5', stroke=None, n=8)


@icone(VIDEO, 'camera-mat', 'Caméras sur mât', mag=.95)
def _(s):
    s.cast = .35
    s.cyl('z', (0, 0, 0), 4, 3, '#78909C')
    pole(s, 0, 0, 70, r=1.8, col='#607D8B')
    s.box(-1.5, -12, 66, 3, 24, 2.4, '#607D8B')
    for y in (-9, 9):
        bullet(s, 8, y, 60, k=.55, mount=False)
        s.seg((0, y, 67), (4, y, 64), '#607D8B', w=1.4, outline=True)


@icone(VIDEO, 'camera-solaire-4g', 'Caméra autonome solaire 4G', mag=.95)
def _(s):
    s.cast = .35
    s.cyl('z', (0, 0, 0), 4, 3, '#78909C')
    pole(s, 0, 0, 72, r=1.6, col='#607D8B')
    s.poly([(-12, -10, 66), (12, -10, 66), (12, 10, 78), (-12, 10, 78)], '#1C3D7A')
    for k in range(1, 4):
        s.seg((-12 + k * 6, -10, 66), (-12 + k * 6, 10, 78), '#5C7FBF', w=.5)
    bullet(s, 6, 0, 50, k=.55, mount=False)
    s.seg((0, 0, 55), (2, 0, 54), '#607D8B', w=1.4)
    s.cbox(-4, 0, 40, 6, 8, 8, '#ECEFF1')
    s.cyl('z', (-4, 3, 48), .8, 10, '#263238')


@icone(VIDEO, 'camera-lapi', 'Caméra de lecture de plaques (LAPI)', mag=1.1)
def _(s):
    s.cast = .5
    s.cyl('z', (0, 0, 0), 4, 3, '#78909C')
    pole(s, 0, 0, 38, r=1.6, col='#607D8B')
    s.box(-6, -7, 38, 22, 14, 12, '#37474F', top='#455A64')
    fx(s, -5, 5, 40, 48, 16.02, '#111111')
    for i in range(3):
        for j in range(2):
            s.ell('x', (16.05, -3 + i * 3, 42 + j * 4), .9, '#B71C1C', stroke=None, n=8)
    slab_y(s, rrect(-16, 20, 4, 27, 1), 10, 1, '#FFFFFF')
    s.text('y', (-6, 11.05, 23.5), 'AB-123-CD', 3, '#212121')


@icone(VIDEO, 'enregistreur-nvr', 'Enregistreur vidéo (NVR)', mag=1.1)
def _(s):
    s.box(-28, -18, 0, 56, 36, 9, '#212121', top='#2B2B2B')
    leds_y(s, [-22, -19, -16, -13], 18, 4.5, ['#43A047', '#43A047', '#1E88E5', '#FFB300'])
    for i in range(4):
        fy(s, 0 + i * 6, 5 + i * 6, 2, 7, 18.02, '#141414', stroke=None)
    s.text('z', (0, 0, 9), 'NVR 16 canaux', 4, '#9E9E9E')


@icone(VIDEO, 'mur-images', "Mur d'images", mag=.95)
def _(s):
    s.box(-38, -5, 0, 76, 10, 6, '#455A64')
    s.box(-36, -3, 6, 72, 6, 42, '#212121', top='#2B2B2B')
    scenes = ['#37474F', '#455A64', '#263238', '#3E2723', '#1B5E20', '#0D47A1']
    k = 0
    for r in range(2):
        for c in range(3):
            x0, z0 = -35 + c * 23.6, 7 + r * 20.6
            fy(s, x0, x0 + 22.6, z0, z0 + 19.6, 3.02, scenes[k], sw=.5)
            fy(s, x0 + 3, x0 + 10, z0 + 2, z0 + 9, 3.04, '#90A4AE', stroke=None)
            fy(s, x0 + 12, x0 + 20, z0 + 2, z0 + 6, 3.04, '#78909C', stroke=None)
            s.ell('y', (x0 + 20.5, 3.05, z0 + 17.5), .7, '#E53935', stroke=None, n=8)
            k += 1


@icone(VIDEO, 'poste-videosurveillance', 'Poste de vidéosurveillance', mag=.9)
def _(s):
    s.box(-38, -10, 0, 76, 26, 20, '#455A64', top='#546E7A')
    for cx in (-24, 0, 24):
        x0, x1, z0, z1, y = monitor(s, cx, -2, 22, 16, z0=20, scr='#263238')
        xm, zm = (x0 + x1) / 2, (z0 + z1) / 2
        for dx, dz in ((-1, 1), (1, 1), (-1, -1), (1, -1)):
            fy(s, xm + (dx - 1) * 4.6 / 2 + (0 if dx < 0 else 4.6) - 2.3, xm + (dx - 1) * 4.6 / 2 + (0 if dx < 0 else 4.6) + 2.1,
               zm + (dz - 1) * 3.2 / 2 + (0 if dz < 0 else 3.2) - 1.6, zm + (dz - 1) * 3.2 / 2 + (0 if dz < 0 else 3.2) + 1.4, y + .02,
               '#546E7A', stroke=None)
    s.box(-14, 4, 20, 28, 8, 1.4, '#263238')


@icone(VIDEO, 'interphone-video', 'Interphone vidéo', mag=1.35)
def _(s):
    slab_y(s, rrect(-9, 0, 9, 36, 2), -2, 3, '#455A64')
    y = 1.05
    s.ell('y', (0, y, 31), 2.4, '#111111')
    fy(s, -6, 6, 16, 26, y, '#0D1B2A')
    fy(s, -5, 5, 17, 25, y + .02, '#4FC3F7', stroke=None)
    s.ell('y', (0, y, 9), 3.4, '#B0BEC5')
    for k in range(4):
        s.seg((-4 + k * 2.6, y, 3), (-4 + k * 2.6, y, 5.6), '#263238', w=.6)


@icone(VIDEO, 'lecteur-badge', "Lecteur de badge (contrôle d'accès)", mag=1.45)
def _(s):
    slab_y(s, rrect(-8, 0, 8, 26, 2), -2, 3, '#263238')
    y = 1.05
    for r in (3, 5.5, 8):
        s.polyline([(r * math.cos(math.radians(a)), y, 13 + r * math.sin(math.radians(a))) for a in range(-50, 51, 10)],
                   '#90A4AE', w=.9)
    s.ell('y', (0, y, 13), 1.4, '#90A4AE', stroke=None, n=10)
    s.ell('y', (0, y, 23), 1, '#43A047', stroke=None, n=10)
    s.ell('y', (0, y, 4), 1, '#E53935', stroke=None, n=10) if False else None


@icone(VIDEO, 'lecteur-biometrique', 'Lecteur biométrique (empreinte)', mag=1.4)
def _(s):
    slab_y(s, rrect(-9, 0, 9, 34, 2), -2, 3, '#37474F')
    y = 1.05
    fy(s, -6, 6, 24, 31, y, '#0D1B2A')
    s.text('y', (0, y + .02, 27.5), 'OK', 3, '#69F0AE')
    s.ell('y', (0, y, 12), 6, '#ECEFF1')
    for r in (1.2, 2.4, 3.6, 4.8):
        s.ell('y', (0, y + .02, 12), r, 'none', stroke='#78909C', sw=.5, n=24)


@icone(VIDEO, 'tourniquet', "Tourniquet d'accès", mag=1.1)
def _(s):
    s.box(-8, -12, 0, 16, 24, 30, '#B0BEC5', top='#CFD8DC')
    fy(s, -4, 4, 22, 27, 12.02, '#263238')
    s.ell('y', (0, 12.05, 24.5), 1.2, '#43A047', stroke=None, n=10)
    for a in (90, 210, 330):
        r = math.radians(a)
        s.seg((8, 0, 22), (8 + 0.0, 16 * math.cos(r), 22 + 16 * math.sin(r)), '#ECEFF1', w=2.2, outline=True)
    s.cyl('x', (8, 0, 22), 3.4, 3, '#78909C')


@icone(VIDEO, 'barriere-infrarouge', 'Barrière infrarouge', mag=1.0)
def _(s):
    for x in (-32, 30):
        s.box(x, -3, 0, 4, 6, 34, '#263238', top='#37474F')
    for z in (8, 16, 24, 31):
        s.seg((-28, 0, z), (30, 0, z), '#FF1744', w=.7, dash='2 2')


@icone(VIDEO, 'detecteur-mouvement', 'Détecteur de mouvement (IRP)', mag=1.6)
def _(s):
    s.box(-8, -4, 0, 16, 8, 20, '#FAFAFA')
    s.dome((0, 4, 9), 5, '#ECEFF1', squash=.6) if False else None
    s.cyl('y', (0, 4, 10), 5, 2.4, '#ECEFF1', capcol='#FFFFFF')
    s.ell('y', (0, 6.45, 10), 3.4, '#E0E0E0', stroke='#BDBDBD', n=20)
    s.ell('y', (5, 4.05, 17), .7, '#E53935', stroke=None, n=8)


@icone(VIDEO, 'detecteur-fumee', 'Détecteur de fumée', mag=1.5)
def _(s):
    s.cyl('z', (0, 0, 0), 14, 4, '#FAFAFA', capcol='#FFFFFF')
    s.cyl('z', (0, 0, 4), 10, 2, '#F5F5F5', capcol='#FFFFFF')
    for a in range(0, 360, 30):
        r = math.radians(a)
        s.seg((11.5 * math.cos(r), 11.5 * math.sin(r), 4), (11.5 * math.cos(r), 11.5 * math.sin(r), 2), '#BDBDBD', w=.6) if False else None
    s.ell('z', (5, 5, 6.02), 1, '#E53935', stroke=None, n=10)
    s.ell('z', (0, 0, 6.02), 4, 'none', stroke='#BDBDBD', sw=.5)


@icone(VIDEO, 'centrale-alarme', "Centrale d'alarme (clavier)", mag=1.4)
def _(s):
    slab_y(s, rrect(-12, 0, 12, 30, 2), -2, 3, '#ECEFF1')
    y = 1.05
    fy(s, -9, 9, 21, 27, y, '#0D1B2A')
    s.text('y', (0, y + .02, 24), 'ARMÉ', 3, '#FF5252')
    for r in range(4):
        for c in range(3):
            fy(s, -7 + c * 5, -3.4 + c * 5, 3 + r * 4.4, 6.2 + r * 4.4, y, '#B0BEC5', sw=.4)
    s.ell('y', (9, y, 3.6), .9, '#43A047', stroke=None, n=8) if False else None


# =============================================================================
# BÂTIMENTS ET SITES
# =============================================================================

def _windows_y(s, x0, x1, z0, z1, y, nx, nz, col='#90CAF9'):
    wx = (x1 - x0) / nx
    wz = (z1 - z0) / nz
    for i in range(nx):
        for j in range(nz):
            fy(s, x0 + i * wx + wx * .2, x0 + (i + 1) * wx - wx * .2, z0 + j * wz + wz * .25, z0 + (j + 1) * wz - wz * .15, y + .02,
               col, sw=.4)


def _windows_x(s, y0, y1, z0, z1, x, ny, nz, col='#64B5F6'):
    wy = (y1 - y0) / ny
    wz = (z1 - z0) / nz
    for i in range(ny):
        for j in range(nz):
            fx(s, y0 + i * wy + wy * .2, y0 + (i + 1) * wy - wy * .2, z0 + j * wz + wz * .25, z0 + (j + 1) * wz - wz * .15, x + .02,
               col, sw=.4)


@icone(BATI, 'maison', 'Maison', mag=.95)
def _(s):
    s.box(-22, -16, 0, 44, 32, 22, '#FFF3E0', top='#FFF8EE')
    s.poly([(22, -16, 22), (22, 16, 22), (22, 0, 34)], dark('#FFF3E0', .3))
    s.poly([(-24, 18, 21), (24, 18, 21), (24, 0, 36), (-24, 0, 36)], '#C62828')
    s.poly([(24, 18, 21), (24, 0, 36), (24, 0, 37.6), (24, 18, 22.6)], '#8E1B1B')
    fy(s, -4, 4, 0, 13, 16.02, '#6D4C41')
    for x in (-16, 9):
        fy(s, x, x + 7, 8, 15, 16.02, '#90CAF9')
    fx(s, -6, 6, 8, 15, 22.02, '#64B5F6')
    s.box(-14, -6, 28, 5, 5, 10, '#8D6E63')


@icone(BATI, 'immeuble-bureaux', 'Immeuble de bureaux', mag=.72)
def _(s):
    s.cast = .45
    s.box(-18, -18, 0, 36, 36, 86, '#B0BEC5', top='#CFD8DC')
    _windows_y(s, -16, 16, 4, 84, 18, 5, 12)
    _windows_x(s, -16, 16, 4, 84, 18, 5, 12)
    s.box(-10, -10, 86, 20, 20, 5, '#90A4AE')
    fy(s, -5, 5, 0, 7, 18.03, '#37474F')


@icone(BATI, 'usine', 'Usine', mag=.85)
def _(s):
    s.cast = .5
    s.cyl('z', (-24, -14, 0), 4, 58, '#8D6E63', capcol='#5D4037')
    s.box(-34, -20, 0, 68, 40, 20, '#B0BEC5', top='#CFD8DC')
    for x in (-34, -11, 12):
        slab_y(s, [(x, 20), (x + 22, 20), (x + 22, 32)], -20, 40, '#90A4AE')
        s.poly([(x + 22.02, -18, 21), (x + 22.02, 18, 21), (x + 22.02, 18, 30.5), (x + 22.02, -18, 30.5)], '#81D4FA')
    for x in (-26, -8, 10):
        fy(s, x, x + 12, 0, 13, 20.02, '#78909C')
        for k in range(1, 6):
            s.seg((x, 20.05, k * 2.2), (x + 12, 20.05, k * 2.2), '#607D8B', w=.5)


@icone(BATI, 'entrepot', 'Entrepôt logistique', mag=.85)
def _(s):
    s.box(-36, -24, 0, 72, 48, 24, '#CFD8DC', top='#ECEFF1')
    for x in (-30, -12, 6, 24):
        fy(s, x, x + 12, 0, 14, 24.02, '#78909C')
        for k in range(1, 7):
            s.seg((x, 24.05, k * 2), (x + 12, 24.05, k * 2), '#607D8B', w=.5)
    s.box(-36, 24, 15, 72, 4, 1.4, '#455A64')
    fx(s, -20, 20, 18, 22, 36.02, '#1565C0', stroke=None)
    s.text('x', (36.05, 0, 20), 'LOGISTIQUE', 3, '#FFFFFF') if False else None


@icone(BATI, 'centre-de-donnees', 'Centre de données (bâtiment)', mag=.85)
def _(s):
    s.box(-36, -24, 0, 72, 48, 22, '#ECEFF1')
    fy(s, -36, 36, 10, 13, 24.02, '#1E88E5', stroke=None)
    fy(s, -6, 6, 0, 9, 24.02, '#455A64')
    for x in (-28, -10, 8):
        for y in (-16, 2):
            s.box(x, y, 22, 14, 12, 5, '#B0BEC5', top='#CFD8DC')
            s.ell('z', (x + 7, y + 6, 27.02), 4.4, '#455A64')
    s.text('y', (20, 24.05, 17), 'DATACENTER', 3.4, '#455A64')


@icone(BATI, 'hopital', 'Hôpital', mag=.85)
def _(s):
    s.box(-30, -22, 0, 60, 44, 40, '#FAFAFA')
    _windows_y(s, -28, 28, 4, 38, 22, 7, 4, col='#B3E5FC')
    _windows_x(s, -20, 20, 4, 38, 30, 4, 4, col='#81D4FA')
    s.box(-10, -10, 40, 20, 20, 1, '#B0BEC5')
    fz(s, -2.5, 2.5, -8, 8, 41.02, '#E53935', stroke=None)
    fz(s, -8, 8, -2.5, 2.5, 41.02, '#E53935', stroke=None)


@icone(BATI, 'commerce', 'Commerce / boutique', mag=.95)
def _(s):
    s.box(-24, -16, 0, 48, 32, 30, '#FFF3E0', top='#FFF8EE')
    fy(s, -20, 6, 2, 18, 16.02, '#B3E5FC')
    fy(s, 10, 20, 0, 18, 16.02, '#6D4C41')
    stripes = ['#E53935', '#FFFFFF']
    for k in range(8):
        x = -24 + k * 6
        s.poly([(x, 16, 24), (x + 6, 16, 24), (x + 6, 24, 19), (x, 24, 19)], stripes[k % 2], sw=.5)
    fy(s, -16, 16, 25, 29, 16.02, '#263238')
    s.text('y', (0, 16.05, 27), 'BOUTIQUE', 3, '#FFFFFF')


@icone(BATI, 'ecole', 'École / université', mag=.9)
def _(s):
    s.box(-30, -18, 0, 60, 36, 26, '#FFE0B2', top='#FFECCF')
    s.poly([(-8, 18, 26), (8, 18, 26), (0, 18, 36)], '#E65100')
    _windows_y(s, -28, 28, 4, 24, 18, 6, 2)
    fy(s, -4, 4, 0, 10, 18.03, '#6D4C41')
    pole(s, 22, 10, 22, r=.6, z0=26)
    s.poly([(22, 10, 46), (30, 10, 44), (22, 10, 42)], '#1E88E5')


# =============================================================================
# IOT ET BÂTIMENT CONNECTÉ
# =============================================================================

@icone(IOT, 'capteur-iot', 'Capteur IoT sans fil', mag=1.5)
def _(s):
    s.box(-9, -6, 0, 18, 12, 14, '#FAFAFA')
    for k in range(4):
        s.seg((-6 + k * 3, 6.05, 3), (-6 + k * 3, 6.05, 8), '#BDBDBD', w=1)
    s.ell('y', (5, 6.05, 11), .8, '#43A047', stroke=None, n=10)
    s.cyl('z', (6, -3, 14), .9, 10, '#263238')
    wifi_y(s, -2, 0, 20, '#1E88E5', k=2, r0=2.5, step=2.6, w=1.2)


@icone(IOT, 'passerelle-iot', 'Passerelle IoT', mag=1.3)
def _(s):
    s.box(-16, -10, 0, 32, 20, 10, '#ECEFF1')
    leds_y(s, [-10, -7, -4, -1], 10, 5, ['#43A047', '#1E88E5', '#1E88E5', '#FFB300'])
    for x in (-12, 12):
        s.cyl('z', (x, -6, 10), 1.6, 22, '#263238')
    s.text('z', (0, 2, 10), 'IoT', 4.4, '#607D8B')


@icone(IOT, 'thermostat-connecte', 'Thermostat connecté', mag=1.5)
def _(s):
    s.box(-12, -3, 0, 24, 2, 24, '#ECEFF1') if False else None
    s.cyl('y', (0, -2, 14), 12, 4, '#ECEFF1', capcol='#FAFAFA')
    s.ell('y', (0, 2.05, 14), 9, '#263238')
    s.ring('y', (0, 2.08, 14), 9, 7.8, '#FB8C00', stroke=None)
    s.text('y', (0, 2.1, 14), '21°', 6, '#FFFFFF')


@icone(IOT, 'prise-connectee', 'Prise connectée', mag=1.6)
def _(s):
    s.box(-8, -8, 0, 16, 16, 14, '#FAFAFA')
    s.ell('y', (0, 8.05, 8), 5, '#EEEEEE')
    for x in (-2, 2):
        s.ell('y', (x, 8.1, 8), .9, '#424242', stroke=None, n=8)
    s.ell('z', (4, -4, 14.02), 1.2, '#1E88E5', stroke=None, n=10)


@icone(IOT, 'serrure-connectee', 'Serrure connectée', mag=1.4)
def _(s):
    slab_y(s, rrect(-8, 0, 8, 34, 3), -2, 3, '#37474F')
    y = 1.05
    for r in range(4):
        for c in range(3):
            s.ell('y', (-4 + c * 4, y, 24 - r * 4), 1.2, '#4FC3F7', stroke=None, n=10)
    s.seg((-3, y + 1, 6), (6, y + 1, 6), '#B0BEC5', w=2.4, outline=True)
    s.ell('y', (-4, y, 6), 2.4, '#B0BEC5')


@icone(IOT, 'station-meteo', 'Station météo', mag=1.0)
def _(s):
    s.cast = .4
    s.cyl('z', (0, 0, 0), 4, 3, '#78909C')
    pole(s, 0, 0, 60, r=1.4, col='#607D8B')
    s.box(-1, -14, 56, 2, 28, 1.6, '#607D8B')
    s.cyl('z', (0, -12, 57.6), .6, 6, '#455A64')
    for a in (0, 120, 240):
        r = math.radians(a)
        s.seg((0, -12, 63.6), (5 * math.cos(r), -12 + 5 * math.sin(r), 63.6), '#455A64', w=.8)
        s.sphere((5 * math.cos(r), -12 + 5 * math.sin(r), 63.6), 1.6, '#ECEFF1')
    s.cyl('z', (0, 12, 57.6), 3, 6, '#ECEFF1')
    for k in range(4):
        s.cyl('z', (0, 0, 34 + k * 3), 5 - k * .4, 2, '#FAFAFA')
    s.poly([(-8, -6, 44), (8, -6, 44), (8, 6, 50), (-8, 6, 50)], '#1C3D7A')


@icone(IOT, 'traceur-gps', 'Traceur GPS', mag=1.8)
def _(s):
    s.stadium(0, 0, 0, 12, 7, 6, '#263238', top='#37474F')
    s.ell('z', (0, 0, 6.02), 2.2, '#43A047', stroke=None, n=12)
    s.text('z', (-8, 0, 6.03), 'GPS', 3, '#90A4AE')


@icone(IOT, 'balise-ble', 'Balise Bluetooth (beacon)', mag=1.9)
def _(s):
    s.cyl('z', (0, 0, 0), 9, 4, '#ECEFF1', capcol='#FAFAFA')
    s.ell('z', (0, 0, 4.02), 2.4, '#1E88E5', stroke=None, n=14)
    wifi_y(s, 0, 0, 9, '#1E88E5', k=2, r0=2.5, step=2.6, w=1.1)


@icone(IOT, 'assistant-vocal', 'Assistant vocal (enceinte connectée)', mag=1.5)
def _(s):
    s.cyl('z', (0, 0, 0), 10, 22, '#37474F', capcol='#455A64')
    s.ring('z', (0, 0, 22.02), 9, 7, '#4FC3F7', stroke=None)
    for z in range(3, 18, 2):
        s.patch((0, 0), 10.05, z, z + .6, -30, 120, '#263238')


@icone(IOT, 'ampoule-connectee', 'Ampoule connectée', mag=1.4)
def _(s):
    s.cyl('z', (0, 0, 0), 3, 3, '#424242')
    s.cyl('z', (0, 0, 3), 6, 10, '#ECEFF1', cap=False)
    s.cone('z', (0, 0, 13), 6, 8.5, 5, '#FFF8E1', cap=False)
    s.sphere((0, 0, 26), 11, '#FFE082')
    wifi_y(s, 0, 0, 40, '#1E88E5', k=2, r0=2.5, step=2.6, w=1.2)


@icone(IOT, 'compteur-eau', "Compteur d'eau communicant", mag=1.35)
def _(s):
    s.cyl('x', (-20, 0, 8), 3.4, 40, '#B0BEC5')
    s.cyl('z', (0, 0, 4), 9, 10, '#1E88E5', capcol='#42A5F5')
    s.ell('z', (0, 0, 14.02), 6.6, '#ECEFF1')
    s.text('z', (0, 0, 14.03), '0042 m³', 2.8, '#263238')
    s.cyl('z', (-6, -6, 14), .8, 8, '#263238')


# =============================================================================
# ÉLECTRONIQUE : COMPLÉMENTS
# =============================================================================

# ---- Passifs ----------------------------------------------------------------

@icone(PASSIFS, 'resistance-puissance', 'Résistance de puissance (céramique)', mag=1.3)
def _(s):
    s.polyline([(-30, 0, 0), (-30, 0, 7), (-18, 0, 7)], SILVER, 1.4, outline=True)
    s.polyline([(18, 0, 7), (30, 0, 7), (30, 0, 0)], SILVER, 1.4, outline=True)
    s.box(-18, -6, 1, 36, 12, 12, '#F5F5F0', top='#FFFFFF')
    s.text('y', (0, 6, 9), '5W 10Ω J', 3.6, '#37474F')
    s.text('z', (0, 0, 13), 'RX27', 3.4, '#90A4AE')


@icone(PASSIFS, 'reseau-resistances', 'Réseau de résistances (SIP)', mag=1.5)
def _(s):
    legs_down(s, [-12 + i * 3 for i in range(9)], 0, 6)
    s.box(-14, -1.6, 6, 28, 3.2, 12, '#F0C33C')
    s.text('y', (0, 1.6, 12), 'A103J', 3.6, '#3A2A10')
    s.ell('y', (-11.5, 1.62, 15.5), .8, '#3A2A10', stroke=None, n=10)


@icone(PASSIFS, 'condensateur-tantale', 'Condensateur tantale', mag=1.8)
def _(s):
    legs_down(s, (-2.5, 2.5), 0, 10)
    s.cyl('y', (0, -2.5, 16), 6, 5, '#F2B705')
    s.text('y', (0, 2.5, 16), '10µ', 3.4, '#5A3D00')
    s.text('y', (-4, 2.5, 20), '+', 3, '#5A3D00')


@icone(PASSIFS, 'condensateur-cms', 'Condensateurs CMS', mag=1.6)
def _(s):
    board(s, -16, -12, 0, 32, 24, PCB_GREEN, holes=False)
    for x, y in ((-8, -4), (2, -4), (-8, 5), (2, 5)):
        smd(s, x, y, 2.5, col='#B08A5A', dx=5, dy=2.6)
    smd(s, 11, 0, 2.5, col='#F2B705', dx=4, dy=3.2, ends='#6D4C41')


@icone(PASSIFS, 'ferrite', 'Ferrite antiparasite', mag=1.3)
def _(s):
    s.cyl('x', (-34, 0, 6), 2.2, 68, '#2B2B2B', n=20)
    s.cyl('x', (-10, 0, 6), 7, 20, '#5F6670', capcol='#787F88')
    s.seg((-10, 0, 13.1), (10, 0, 13.1), '#4A5058', w=.8)


@icone(PASSIFS, 'inductance-radiale', 'Self de choc (inductance radiale)', mag=1.7)
def _(s):
    legs_down(s, (-3, 3), 0, 5)
    s.cyl('z', (0, 0, 5), 7, 2, '#3A3A3A')
    s.cyl('z', (0, 0, 7), 6, 10, COPPER, cap=False)
    for z in range(8, 17, 2):
        s.patch((0, 0), 6.05, z, z + .6, -40, 140, dark(COPPER, .3))
    s.cyl('z', (0, 0, 17), 7, 2, '#3A3A3A', capcol='#4A4A4A')


variant(PASSIFS, 'fusible-rearmable', 'Fusible réarmable (PTC)', _disc, '#F2C230', 'X50', 10)


@icone(PASSIFS, 'relais-ils', 'Interrupteur à lame souple (ILS)', mag=1.25)
def _(s):
    s.seg((-36, 0, 6), (-18, 0, 6), SILVER, w=1.3, outline=True)
    s.seg((18, 0, 6), (36, 0, 6), SILVER, w=1.3, outline=True)
    s.seg((-18, 0, 6), (3, 0, 6.6), '#B0BEC5', w=1.6)
    s.seg((-3, 0, 5.4), (18, 0, 6), '#B0BEC5', w=1.6)
    s.cyl('x', (-18, 0, 6), 4.6, 36, '#B3E5FC', capcol='#D6F1FC', opacity=.45)


@icone(PASSIFS, 'potentiometre-glissiere', 'Potentiomètre à glissière', mag=1.2)
def _(s):
    for x in (-24, 24):
        s.box(x - 1, -1, 0, 2, 2, 4, SILVER, sw=.3)
    s.box(-28, -6, 4, 56, 12, 7, '#37474F', top='#455A64')
    fz(s, -22, 22, -1, 1, 11.02, '#1E1E1E', stroke=None)
    s.box(4, -1, 11, 2, 2, 8, SILVER)
    s.box(0, -5, 19, 10, 10, 6, '#ECEFF1')
    s.seg((5, -5, 25.02), (5, 5, 25.02), '#90A4AE', w=1)


@icone(PASSIFS, 'potentiometre-multitours', 'Potentiomètre multitours', mag=1.7)
def _(s):
    legs_down(s, (-4, 0, 4), 2, 4)
    s.box(-9, -4, 4, 18, 8, 18, '#2F6FD6')
    s.cyl('x', (9, 0, 18), 2, 2.4, '#C9A227', capcol='#E0BC40')
    s.seg((11.5, 0, 16.6), (11.5, 0, 19.4), '#6D5400', w=.6)
    s.text('y', (0, 4, 13), '3296W', 3, '#FFFFFF')
    s.text('y', (0, 4, 8.5), '103', 3, '#FFFFFF')


@icone(PASSIFS, 'resonateur-ceramique', 'Résonateur céramique', mag=1.9)
def _(s):
    legs_down(s, (-3, 0, 3), 0, 6)
    s.stadium(0, 0, 6, 7, 3, 8, '#F2A33A') if False else None
    s.cyl('y', (0, -2, 12), 6, 4, '#F2A33A')
    s.text('y', (0, 2, 12), '16M', 3, '#5A3000')


# ---- Semi-conducteurs --------------------------------------------------------

variant(SEMI, 'diode-schottky', 'Diode Schottky', _diode, '#262626', '#D8D8D8')
variant(SEMI, 'diode-tvs', 'Diode de protection (TVS)', _diode, '#2B2B2B', '#E8A13A')
variant(SEMI, 'led-infrarouge', 'LED infrarouge', _led, '#9C8FC0')
variant(SEMI, 'led-uv', 'LED ultraviolette', _led, '#8E5BD6')
variant(SEMI, 'phototransistor', 'Phototransistor / photodiode', _led, '#3A3A3A')


def _to92(s, label):
    for x in (-4, 0, 4):
        s.seg((x, 0.5, 0), (x, 0.5, 14), LEG, w=1.2, outline=True)
    arc = [(7 * math.cos(math.radians(t)), -1 + 7 * math.sin(math.radians(t))) for t in range(0, -181, -15)]
    s.prism([(7, 3)] + arc + [(-7, 3)], 14, 17, '#2A2A2A')
    s.text('y', (0, 3, 24), label, 3.8 if len(label) < 6 else 3.2, '#E6E6E6')


variant(SEMI, 'reference-tl431', 'Référence de tension TL431', _to92, 'TL431', mag=1.8)
variant(SEMI, 'transistor-puissance', 'Transistor de puissance (TO-220)', _to220, 'TIP120', 'DARLINGTON', mag=1.5)
variant(SEMI, 'thyristor', 'Thyristor', _to220, 'TYN612', 'SCR', mag=1.5)
variant(SEMI, 'regulateur-ldo', 'Régulateur LDO 3,3 V', _to220, 'LM1117', '3.3V LDO', mag=1.5)


@icone(SEMI, 'igbt', 'IGBT (TO-247)', mag=1.35)
def _(s):
    s.box(-14, -8, 14, 28, 2.4, 40, SILVER)
    s.ell('y', (0, -5.6, 46), 3.6, '#3A3A3A')
    s.box(-14, -5.6, 14, 28, 10, 24, '#2A2A2A')
    for x in (-8, 0, 8):
        s.box(x - 1.2, -1.5, 0, 2.4, 1.4, 14, SILVER, sw=.3)
    s.text('y', (0, 4.4, 30), 'IRGP4063', 3.8, '#EDEDED')
    s.text('y', (0, 4.4, 23), 'IGBT', 3.4, '#BDBDBD')


@icone(SEMI, 'transistor-cms', 'Transistor CMS (SOT-23)', mag=1.8)
def _(s):
    board(s, -14, -12, 0, 28, 24, PCB_GREEN, holes=False)
    for x in (-3, 3):
        s.box(x - .8, -6, 2.5, 1.6, 3, .5, SILVER, stroke=None)
    s.box(-.8, 3, 2.5, 1.6, 3, .5, SILVER, stroke=None)
    s.cbox(0, 0, 2.5, 9, 6, 3, '#262626')
    s.text('z', (0, 0, 5.5), 'J3Y', 2.4, '#CCCCCC')


variant(SEMI, 'comparateur-lm393', 'Comparateur LM393', _dipicon, 8, 'LM393', mag=1.6)
variant(SEMI, 'attiny85', 'Microcontrôleur ATtiny85', _dipicon, 8, 'ATTINY85', '#262626', '#E6E6E6', 7.5, mag=1.4)
variant(SEMI, 'eeprom', 'Mémoire EEPROM', _dipicon, 8, '24C256', mag=1.6)
variant(SEMI, 'ampli-audio-lm386', 'Ampli audio LM386', _dipicon, 8, 'LM386', mag=1.6)
variant(SEMI, 'opto-triac', 'Opto-triac MOC3021', _dipicon, 6, 'MOC3021', '#EDEDED', '#333333', 9, mag=1.6)
variant(SEMI, 'porte-logique', 'Porte logique 74HC00', _dipicon, 14, '74HC00', '#262626', '#E6E6E6', 5, mag=1.4)
variant(SEMI, 'driver-l293d', 'Pont en H L293D', _dipicon, 16, 'L293D', '#262626', '#E6E6E6', 4.6, mag=1.4)
variant(SEMI, 'convertisseur-max232', 'Interface série MAX232', _dipicon, 16, 'MAX232', '#262626', '#E6E6E6', 4.6, mag=1.4)


@icone(SEMI, 'support-ci', 'Support de circuit intégré', mag=1.5)
def _(s):
    for i in range(8):
        for y in (-8, 8):
            s.seg((-15.4 + i * 4.4, y, -2), (-15.4 + i * 4.4, y, 2), SILVER, w=1)
    s.box(-18, -10, 0, 36, 20, 5, '#2B2B2B', top='#3A3A3A')
    fz(s, -15, 15, -5, 5, 5.02, '#1A1A1A', stroke=None)
    for i in range(8):
        for y in (-7.6, 7.6):
            s.ell('z', (-15.4 + i * 4.4, y, 5.03), .8, '#C9A227', stroke=None, n=10)


@icone(SEMI, 'puce-qfn', 'Circuit QFN', mag=1.7)
def _(s):
    board(s, -15, -15, 0, 30, 30, PCB_BLACK, holes=False)
    for i in range(6):
        for off in (-9, 9):
            s.box(-5.5 + i * 2, off - .6, 2.5, 1, 1.2, .3, GOLD, stroke=None)
            s.box(off - .6, -5.5 + i * 2, 2.5, 1.2, 1, .3, GOLD, stroke=None)
    s.cbox(0, 0, 2.5, 16, 16, 1.6, '#262626')
    s.ell('z', (-6, -6, 4.1), .8, '#777', stroke=None, n=10)
    s.text('z', (0, 0, 4.1), 'nRF52', 2.8, '#CCCCCC')


@icone(SEMI, 'puce-bga', 'Processeur BGA', mag=1.25)
def _(s):
    board(s, -24, -24, 0, 48, 48, PCB_GREEN, holes=False)
    s.cbox(0, 0, 2.5, 34, 34, 2, '#1F4F2A', top='#2E6B3A')
    s.cbox(0, 0, 4.5, 26, 26, 2.4, '#B0BEC5', top='#CFD8DC')
    s.text('z', (0, -3, 6.9), 'SoC', 6, '#546E7A')
    s.text('z', (0, 5, 6.9), 'ARM A76', 3.4, '#546E7A')
    for i in range(7):
        s.ell('z', (-15 + i * 5, 18.5, 2.55), .9, SILVER, stroke=None, n=10)


@icone(SEMI, 'memoire-flash', 'Mémoire flash SPI (SOIC-8)', mag=1.8)
def _(s):
    board(s, -14, -12, 0, 28, 24, PCB_BLUE, holes=False)
    for i in range(4):
        for y, d in ((-5.4, -2), (5.4, 0)):
            s.box(-4.5 + i * 3, y + d, 2.5, 1, 2, .6, SILVER, stroke=None)
    s.cbox(0, 0, 2.5, 12, 8, 2.4, '#262626')
    s.ell('z', (-4.5, -2.5, 4.9), .7, '#777', stroke=None, n=10)
    s.text('z', (.6, .4, 4.9), 'W25Q64', 2.2, '#CCCCCC')


# ---- Cartes ------------------------------------------------------------------

def _devboard(s, L, W, col, pitch=3.2, z0=7, rows=2, holes=False):
    if rows:
        for y in (-W / 2 + 1.5, W / 2 - 1.5):
            pins_below(s, -L / 2 + 2.5, y, z0, int((L - 5) / pitch) + 1, pitch=pitch, length=z0)
    return board(s, -L / 2, -W / 2, z0, L, W, col, holes=holes)


@icone(CARTES, 'arduino-pro-mini', 'Arduino Pro Mini', mag=1.5)
def _(s):
    z = _devboard(s, 34, 18, PCB_BLUE)
    qfp(s, 2, 0, z, 8, None)
    crystal(s, -9, 3, z) if False else smd(s, -9, 3, z)
    led_smd(s, 12, -5, z)
    s.box(10, 2, z, 4, 4, 1.2, '#E0E0E0')
    s.text('z', (-8, -5, z), 'PRO MINI', 2.2, '#FFFFFF')


@icone(CARTES, 'wemos-d1-mini', 'Wemos D1 mini (ESP8266)', mag=1.5)
def _(s):
    z = _devboard(s, 34, 26, PCB_BLUE, pitch=3.6)
    can(s, 3, 0, z, 16, 13, 'ESP-12F', txt=2.2)
    s.polyline([(13, -9, z), (13, 9, z), (15, 9, z), (15, -9, z)], GOLD, w=.9)
    usb_micro(s, -17, -3, z)
    s.text('z', (-9, -9, z), 'D1 mini', 2.2, '#FFFFFF')


@icone(CARTES, 'esp32-cam', 'ESP32-CAM', mag=1.5)
def _(s):
    z = _devboard(s, 40, 27, PCB_BLACK, pitch=3.6)
    can(s, -6, 0, z, 18, 16, 'ESP32', txt=2.6)
    s.cbox(10, -1, z, 9, 9, 3.4, '#2B2B2B')
    s.cyl('z', (10, -1, z + 3.4), 3.6, 4, '#1E1E1E')
    s.ell('z', (10, -1, z + 7.4), 2.4, '#2C3E6B')
    s.box(7, 7, z, 10, 5, 1.6, SILVER)
    led_smd(s, 16, -10, z, '#FFFFFF')


@icone(CARTES, 'esp32-c3-mini', 'ESP32-C3 / XIAO (carte miniature)', mag=1.8)
def _(s):
    z = _devboard(s, 22, 18, PCB_BLUE, pitch=3, z0=6)
    can(s, 2, 0, z, 11, 11, 'C3', txt=3)
    usb_c(s, -13, 0, z)
    led_smd(s, 9, -6, z)


@icone(CARTES, 'raspberry-pi-zero', 'Raspberry Pi Zero', mag=1.1)
def _(s):
    z = board(s, -33, -15, 0, 66, 30, PCB_GREEN)
    for i in range(20):
        for y in (-12.5, -9.5):
            s.ell('z', (-28.5 + i * 3, y, z), .7, GOLD, stroke=None, n=8)
    qfp(s, -4, 2, z, 12, 'BCM2710', npins=6, txt=2)
    s.box(-31, 2, z, 7, 9, 1.4, SILVER)
    for x in (10, 20):
        usb_micro(s, x, 13, z, axis='y') if False else s.box(x - 3, 11, z, 6, 4, 2.2, SILVER)
    s.box(-20, 10, z, 10, 5, 3, SILVER)
    s.text('z', (18, 2, z), 'Pi Zero 2 W', 2.6, '#FFFFFF')


@icone(CARTES, 'jetson-nano', 'NVIDIA Jetson (IA embarquée)', mag=1.0)
def _(s):
    z = board(s, -34, -26, 0, 68, 52, '#1B5E20')
    s.box(30, -20, z, 6, 14, 11, SILVER)
    for i in range(2):
        s.box(30, -2 + i * 9, z, 7, 7, 10, SILVER)
    s.box(-32, 18, z, 12, 6, 6, '#1E1E1E')
    header_m(s, -28, -23, z, 14, pitch=3, h=4)
    heatsink(s, -16, -14, z, 30, 28, 14, fins=8, col='#37474F', axis='x')
    s.cyl('z', (-1, 0, z + 14), 9, 2, '#212121', capcol='#2B2B2B')
    for a in range(0, 360, 60):
        r = math.radians(a)
        s.seg((-1, 0, z + 16.05), (-1 + 8 * math.cos(r), 8 * math.sin(r), z + 16.05), '#424242', w=1.4)
    s.text('y', (-1, 14, z + 4), 'JETSON', 3.2, '#76FF03') if False else None


@icone(CARTES, 'microbit', 'Carte micro:bit', mag=1.3)
def _(s):
    s.box(-26, -3, 0, 52, 3, 4, '#2B2B2B') if False else None
    slab_y(s, [(-26, 0), (26, 0), (26, 40), (-26, 40)], -2, 2.5, '#263238')
    y = .55
    for i in range(5):
        for j in range(5):
            on = (i + j) % 2 == 0 and abs(i - 2) + abs(j - 2) < 3
            fy(s, -7 + i * 3.2, -5.6 + i * 3.2, 14 + j * 3.6, 15.6 + j * 3.6, y + .02, '#FF5252' if on else '#5D4037', stroke=None)
    for x in (-18, 18):
        s.ell('y', (x, y + .02, 22), 4, '#1E1E1E', stroke='#78909C', sw=.6)
    for k, x in enumerate((-20, -10, 0, 10, 20)):
        fy(s, x - 3, x + 3, 0, 6, y + .02, GOLD, sw=.4)
        s.ell('y', (x, y + .04, 3.4), 1.4, '#263238', stroke=None, n=12)


@icone(CARTES, 'teensy', 'Teensy', mag=1.5)
def _(s):
    z = _devboard(s, 36, 18, PCB_GREEN)
    usb_micro(s, -19, -3, z)
    qfp(s, 4, 0, z, 9, None)
    s.cbox(-7, 0, z, 4, 4, 1, '#262626')
    s.text('z', (13, -5, z), 'TEENSY', 2, '#FFFFFF')


@icone(CARTES, 'stm32-nucleo', 'STM32 Nucleo', mag=1.0)
def _(s):
    z = board(s, -24, -36, 0, 48, 72, '#F5F5F5')
    fz(s, -24, 24, -36, -18, z + .01, '#ECEFF1', stroke=None)
    s.seg((-24, -18, z + .02), (24, -18, z + .02), '#B0BEC5', w=.6, dash='2 1')
    s.box(-6, -38, z, 12, 6, 4, SILVER)
    qfp(s, 6, -27, z, 8, None)
    for x in (-21, 18):
        header_m(s, x, -12, z, 16, axis='y', pitch=3, h=5)
    qfp(s, 0, 8, z, 14, 'STM32', npins=8, txt=2.4)
    s.ell('z', (-10, 26, z), 3, '#1E88E5')
    s.ell('z', (-10, 26, z + .1), 1.8, '#1565C0', stroke=None)
    s.text('z', (8, 26, z), 'NUCLEO', 3, '#1E88E5')


@icone(CARTES, 'beaglebone', 'BeagleBone', mag=1.0)
def _(s):
    z = board(s, -34, -26, 0, 68, 52, PCB_BLACK)
    for y in (-22, 20):
        header_f(s, -24, y, z, 16, pitch=3, h=6)
    s.box(26, -10, z, 12, 16, 12, SILVER)
    qfp(s, -6, -2, z, 14, 'AM3358', npins=8, txt=2.2)
    s.cbox(12, 2, z, 9, 9, 1.4, '#262626')
    s.box(26, 8, z, 8, 8, 6, SILVER)


@icone(CARTES, 'shield-moteur', 'Shield moteur Arduino', mag=1.05)
def _(s):
    for y in (-22, 20):
        pins_below(s, -24, y, 8, 14, pitch=3.2, length=8)
    z = board(s, -34, -26, 8, 68, 52, PCB_BLUE)
    for x in (-14, 6):
        dip(s, x, 0, z, 16, 'L293D', pitch=2.8, w=8, h=3.5, txt=2.4)
    for x in (-30, 26):
        terminal(s, x, -18, z, 3, axis='y', col=TERM_GREEN, pitch=6, open_side='x')
    dip(s, 18, 14, z, 16, None, pitch=2.8, w=8, h=3.5)
    s.text('z', (-4, 16, z), 'MOTOR SHIELD', 3, '#FFFFFF')


@icone(CARTES, 'hat-raspberry', "Carte d'extension Raspberry Pi (HAT)", mag=1.05)
def _(s):
    for i in range(20):
        for y in (-23.5, -20.5):
            s.seg((-28.5 + i * 3, y, 0), (-28.5 + i * 3, y, 10), '#1E1E1E', w=1.4)
    z = board(s, -32, -27, 10, 64, 54, PCB_PURPLE)
    header_f(s, -28.5, -24, z, 20, pitch=3, h=4)
    terminal(s, 10, 14, z, 4, axis='x', col=TERM_GREEN)
    for x in (-20, -8):
        relay_box(s, x, 10, z, 11, 13, 10)
    s.text('z', (14, -4, z), 'HAT', 6, '#FFFFFF')


# ---- Modules -----------------------------------------------------------------

@icone(MODULES, 'adaptateur-usb-serie', 'Adaptateur USB-série (FTDI)', mag=1.4)
def _(s):
    z = _mod(s, 38, 18, PCB_RED)
    header_m(s, 15, -7.5, z, 6, axis='y', pitch=3, h=5)
    s.box(-22, -5, z, 8, 10, 4, SILVER)
    qfp(s, -2, 0, z, 7, None, npins=5)
    led_smd(s, 8, -5, z)
    led_smd(s, 8, 5, z, '#43A047')
    s.text('z', (4, 6, z), 'FT232', 2, '#FFFFFF') if False else None


@icone(MODULES, 'module-hx711', 'Amplificateur de pesage HX711', mag=1.4)
def _(s):
    z = _mod(s, 34, 20, PCB_GREEN, pins=4)
    s.cbox(2, 0, z, 9, 6, 1.8, '#262626')
    s.text('z', (2, 0, z + 1.8), 'HX711', 1.8, '#CCCCCC')
    header_m(s, 14, -6, z, 5, axis='y', pitch=3, h=4)


@icone(MODULES, 'module-ina219', 'Mesure courant/tension INA219', mag=1.45)
def _(s):
    z = _mod(s, 26, 22, PCB_PURPLE, pins=4)
    s.box(-2, -8, z, 7, 3, 1.6, '#262626')
    s.cbox(1, 3, z, 5, 5, 1.2, '#262626')
    terminal(s, 9, -6, z, 2, axis='y', col=TERM_BLUE, open_side='x')
    s.text('z', (0, -2.5, z), 'R100', 1.8, '#FFFFFF')


@icone(MODULES, 'module-pca9685', 'Contrôleur 16 servos PCA9685', mag=1.05)
def _(s):
    z = _mod(s, 62, 30, PCB_BLUE, pins=6)
    qfp(s, -16, 4, z, 8, None, npins=6)
    terminal(s, -14, -13, z, 2, axis='x', col=TERM_BLUE)
    for i in range(8):
        x = -4 + i * 4.2
        for k, c in enumerate(('#212121', '#E53935', '#FDD835')):
            y = -9 + k * 3.2
            s.box(x - 1.6, y - 1.4, z, 3.2, 2.8, 4, '#1E1E1E', sw=.3)
            s.seg((x, y, z + 4), (x, y, z + 7), GOLD, w=.9)
    s.text('z', (12, 10, z), 'PCA9685  16 × PWM', 2.6, '#FFFFFF')


@icone(MODULES, 'module-rs485', 'Module RS485', mag=1.4)
def _(s):
    z = _mod(s, 40, 18, PCB_BLUE, pins=4)
    s.cbox(-2, 0, z, 9, 6, 1.8, '#262626')
    s.text('z', (-2, 0, z + 1.8), 'MAX485', 1.6, '#CCCCCC')
    terminal(s, 12, -6, z, 2, axis='y', col=TERM_BLUE, open_side='x')
    s.text('z', (6, 7, z), 'A  B', 2, '#FFFFFF')


@icone(MODULES, 'module-rs232', 'Module RS232 (DB9)', mag=1.3)
def _(s):
    z = _mod(s, 40, 26, PCB_RED, pins=4)
    s.cbox(-4, 0, z, 10, 6, 1.8, '#262626')
    s.box(12, -10, z, 6, 20, 9, SILVER)
    s.poly([(18.02, -7, z + 2), (18.02, 7, z + 2), (18.02, 6, z + 7), (18.02, -6, z + 7)], '#1E1E1E')


@icone(MODULES, 'module-zigbee', 'Module Zigbee (XBee)', mag=1.5)
def _(s):
    z0 = 6
    for y in (-9, 9):
        pins_below(s, -12, y, z0, 10, pitch=2.6, length=z0)
    z = board(s, -14, -11, z0, 28, 22, '#1565C0', holes=False)
    s.poly([(-14, -11, z), (-6, -11, z), (-14, -3, z)], '#0D47A1', stroke=None) if False else None
    can(s, -2, 0, z, 14, 14, 'XBee', txt=2.6)
    s.seg((9, 0, z), (9, 0, z + 16), '#C9A227', w=1.2, outline=True)


@icone(MODULES, 'module-4g', 'Module 4G LTE / NB-IoT', mag=1.2)
def _(s):
    z = _mod(s, 46, 30, PCB_GREEN, pins=6)
    can(s, -4, -3, z, 18, 16, 'LTE Cat-M', txt=1.9)
    s.box(10, -12, z, 12, 14, 2, SILVER)
    s.text('z', (16, -5, z + 2), 'SIM', 2.6, '#555555')
    for x in (12, 19):
        s.cyl('z', (x, 9, z), 1.6, 2, GOLD)
    s.wire((12, 9, z + 2), (12, 16, z + 8), (2, 20, z + 10), (-8, 20, z + 10), '#1E1E1E', 1)


@icone(MODULES, 'module-nfc', 'Lecteur NFC PN532', mag=1.2)
def _(s):
    z = _mod(s, 44, 40, PCB_RED, pins=4)
    pts = [(-8, -16), (20, -16), (20, 16), (-8, 16), (-8, -13), (17, -13), (17, 13), (-5, 13), (-5, -10), (14, -10), (14, 10)]
    s.polyline([(x, y, z) for x, y in pts], GOLD, w=.9)
    qfp(s, -14, 0, z, 6, None, npins=5)
    s.text('z', (4, 0, z), 'NFC', 4, '#FFFFFF')


@icone(MODULES, 'module-rf433', 'Émetteur / récepteur radio 433 MHz', mag=1.45)
def _(s):
    z0 = 5
    pins_below(s, -12, 0, z0, 3, pitch=2.6, length=z0)
    z = board(s, -15, -8, z0, 14, 16, PCB_GREEN, holes=False)
    s.cyl('x', (-12, 2, z + 1.6), 1.6, 6, COPPER, cap=False)
    smd(s, -8, -4, z)
    pins_below(s, 4, 0, z0, 4, pitch=2.6, length=z0)
    z2 = board(s, 2, -9, z0, 18, 18, PCB_GREEN, holes=False)
    s.cbox(11, 0, z2, 5, 4, 1, '#262626')
    trimpot(s, 15, -5, z2) if False else smd(s, 6, 5, z2)
    s.text('z', (0, -12, z), '433 MHz', 2.6, '#455A64') if False else None


@icone(MODULES, 'module-uwb', 'Module de localisation UWB', mag=1.5)
def _(s):
    z = _mod(s, 30, 20, PCB_BLACK)
    can(s, -3, 0, z, 16, 14, 'DWM1000', txt=2)
    fz(s, 7, 14, -8, 8, z + .02, '#C9A227', stroke=None)
    s.text('z', (10.5, 0, z + .03), 'UWB', 1.8, '#5A4400')


@icone(MODULES, 'module-tb6612', 'Driver moteur TB6612', mag=1.6)
def _(s):
    z = _devboard(s, 24, 20, PCB_RED, pitch=2.6, z0=6)
    s.cbox(0, 0, z, 7, 5, 1.4, '#262626')
    for x in (-7, 7):
        smd(s, x, 4, z, col='#B08A5A')


@icone(MODULES, 'module-dimmer', 'Variateur secteur à triac', mag=1.3)
def _(s):
    z = _mod(s, 44, 30, PCB_BLUE, pins=4)
    s.box(-2, 6, z, 14, 2.2, 14, SILVER)
    s.box(-2, 8.2, z, 14, 5, 9, '#2A2A2A')
    dip(s, -10, -6, z, 6, None, col='#EDEDED', pitch=2.6, w=6, h=3)
    terminal(s, 14, -12, z, 2, axis='y', col=TERM_GREEN, open_side='x')
    terminal(s, 14, 2, z, 2, axis='y', col=TERM_GREEN, open_side='x')
    s.text('z', (0, -12, z), 'AC 230 V', 2.4, '#FFD740')


@icone(MODULES, 'module-dac', 'Convertisseur numérique-analogique (DAC)', mag=1.7)
def _(s):
    z = _mod(s, 22, 18, PCB_PURPLE, pins=4)
    s.cbox(3, 0, z, 5, 4, 1.2, '#262626')
    s.text('z', (3, -5, z), 'MCP4725', 1.6, '#FFFFFF')


@icone(MODULES, 'module-multiplexeur-i2c', 'Multiplexeur I2C TCA9548A', mag=1.45)
def _(s):
    z = _devboard(s, 32, 20, PCB_BLUE, pitch=3)
    s.cbox(0, 0, z, 8, 6, 1.4, '#262626')
    s.text('z', (0, 0, z + 1.4), 'TCA', 1.8, '#CCCCCC')


@icone(MODULES, 'convertisseur-buck-boost', 'Convertisseur abaisseur-élévateur', mag=1.3)
def _(s):
    z = _mod(s, 44, 22, PCB_BLUE)
    for x in (-18, 18):
        terminal(s, x - 3, -6, z, 2, axis='y', col=TERM_BLUE, open_side='x' if x > 0 else 'y')
    s.cyl('z', (-4, 0, z), 6, 5, '#2B2B2B', capcol='#3A3A3A')
    s.text('z', (-4, 0, z + 5), '220', 2.6, '#BDBDBD')
    trimpot(s, 6, -5, z)
    ecap(s, 8, 6, z, 3, 7)


@icone(MODULES, 'regulateur-ams1117', 'Module régulateur 3,3 V (AMS1117)', mag=1.8)
def _(s):
    z = _mod(s, 22, 14, PCB_BLUE, holes=False)
    header_m(s, -9, -5, z, 3, axis='y', pitch=5, h=4) if False else None
    s.box(-4, -4, z, 8, 2, 1.6, SILVER)
    s.cbox(0, 1, z, 7, 4, 1.6, '#262626')
    led_smd(s, 8, 4, z)
    s.text('z', (0, -6, z), '3V3', 2.2, '#FFFFFF')


# ---- Capteurs ----------------------------------------------------------------

def _sensor_board(s, L, W, col, pins=4):
    return _mod(s, L, W, col, pins=pins)


@icone(CAPTEURS, 'centrale-inertielle-9-axes', 'Centrale inertielle 9 axes (IMU)', mag=1.5)
def _(s):
    z = _sensor_board(s, 24, 18, PCB_PURPLE, 6)
    s.cbox(3, 0, z, 5, 5, 1.2, '#262626')
    for (dx, dy, c) in ((7, 0, '#E53935'), (0, 6, '#43A047')):
        s.seg((3, 0, z + 1.2), (3 + dx, dy, z + 1.2), c, w=.8)
    s.seg((3, 0, z + 1.2), (3, 0, z + 8), '#1E88E5', w=.8)


@icone(CAPTEURS, 'capteur-couleur', 'Capteur de couleur (TCS34725)', mag=1.5)
def _(s):
    z = _sensor_board(s, 24, 20, PCB_BLUE, 6)
    s.cbox(3, 0, z, 3, 3, 1, '#262626')
    s.box(7, -2, z, 3, 4, 1.6, '#FAFAFA')
    for i, c in enumerate(('#E53935', '#43A047', '#1E88E5')):
        s.ell('z', (-1 + i * 3, 6, z), 1, c, stroke=None, n=10)


@icone(CAPTEURS, 'capteur-luminosite', 'Capteur de luminosité (BH1750)', mag=1.5)
def _(s):
    z = _sensor_board(s, 24, 18, PCB_BLUE, 5)
    s.cbox(4, 0, z, 4, 4, 1, '#262626')
    s.dome((4, 0, z + 1), 2.6, '#FFF59D', opacity=.9)
    s.text('z', (2, 6, z), 'LUX', 2, '#FFFFFF')


@icone(CAPTEURS, 'capteur-uv', 'Capteur ultraviolet', mag=1.6)
def _(s):
    z = _sensor_board(s, 22, 16, PCB_PURPLE, 3)
    s.cbox(4, 0, z, 4, 3, 1.4, '#3A3A3A')
    s.ell('z', (4, 0, z + 1.4), 1.2, '#B388FF', stroke=None, n=10)
    s.text('z', (3, 5.5, z), 'UV', 2.2, '#FFFFFF')


@icone(CAPTEURS, 'capteur-poussieres', 'Capteur de particules fines (PM2,5)', mag=1.25)
def _(s):
    s.box(-20, -12, 0, 40, 24, 14, '#B0BEC5', top='#CFD8DC')
    fz(s, -16, -4, -8, 8, 14.02, '#90A4AE')
    for k in range(4):
        s.seg((-15, -6 + k * 4, 14.03), (-5, -6 + k * 4, 14.03), '#607D8B', w=.8)
    fy(s, 4, 14, 3, 10, 12.02, '#263238')
    s.text('z', (8, 2, 14.03), 'PM2.5', 3, '#455A64')
    s.wire((-20, 6, 4), (-26, 6, 4), (-28, 12, 2), (-32, 18, 1), '#1E1E1E', 1.2)


@icone(CAPTEURS, 'capteur-tension', 'Capteur de tension (diviseur)', mag=1.6)
def _(s):
    z = _sensor_board(s, 26, 14, PCB_RED, 3)
    terminal(s, 6, -4, z, 2, axis='y', col=TERM_BLUE, pitch=4, open_side='x')
    for x in (-3, 1):
        smd(s, x, 0, z, col='#2B2B2B')


@icone(CAPTEURS, 'capteur-vibration', 'Capteur de vibration', mag=1.6)
def _(s):
    z = _sensor_board(s, 28, 14, PCB_BLUE, 3)
    s.cyl('x', (2, 0, z + 2), 2, 8, '#4FC3F7', capcol='#B3E5FC')
    led_smd(s, -6, 4, z)
    for d in (1, 2):
        s.polyline([(10 + d * 2, -2, z + 2 + d), (11 + d * 2, 0, z + 2 + d), (10 + d * 2, 2, z + 2 + d)], '#FB8C00', w=.7)


@icone(CAPTEURS, 'capteur-son', 'Détecteur de son', mag=1.4)
def _(s):
    z = _sensor_board(s, 32, 16, PCB_RED, 4)
    trimpot(s, -2, -1, z)
    s.cyl('z', (9, 0, z), 4.6, 4, '#2B2B2B', capcol='#1E1E1E')
    s.ring('z', (9, 0, z + 4), 4.6, 3.2, '#9AA3AD')
    led_smd(s, -6, 5, z)


@icone(CAPTEURS, 'capteur-cardiaque', 'Capteur cardiaque / SpO2 (MAX30102)', mag=1.6)
def _(s):
    z = _sensor_board(s, 22, 16, PCB_PURPLE, 5)
    s.cbox(3, 0, z, 5, 3, 1.2, '#262626')
    s.ell('z', (2, 0, z + 1.21), .9, '#E53935', stroke=None, n=10)
    s.ell('z', (4, 0, z + 1.21), .9, '#B388FF', stroke=None, n=10)
    s.polyline([(-3, 6, z), (0, 6, z), (1, 4, z), (2.4, 8, z), (3.6, 6, z), (8, 6, z)], '#FF5252', w=.6)


@icone(CAPTEURS, 'sonde-ph', 'Sonde pH', mag=1.15)
def _(s):
    z = _mod(s, 26, 18, PCB_BLUE, pins=3)
    s.cyl('x', (13, 0, z + 3), 3, 4, SILVER)
    s.wire((17, 0, z + 3), (26, 0, z + 3), (28, 0, 30), (24, 0, 34), '#1E1E1E', 1.4)
    s.cyl('z', (24, 0, 34), 3.2, 18, '#1E1E1E')
    s.cyl('z', (24, 0, 52), 2.4, 10, '#E0F7FA', opacity=.7) if False else None
    s.text('z', (-4, 0, z), 'pH', 4, '#FFFFFF')


@icone(CAPTEURS, 'sonde-qualite-eau', "Sonde qualité de l'eau (TDS, turbidité)", mag=1.3)
def _(s):
    s.cyl('z', (0, 0, 0), 4, 26, '#263238', capcol='#37474F')
    s.cyl('z', (0, 0, 0), 4.6, 4, '#4FC3F7', cap=False)
    for x in (-1.6, 1.6):
        s.seg((x, 0, 0), (x, 0, -4), SILVER, w=1)
    s.wire((0, 0, 26), (0, 0, 34), (8, 0, 38), (16, 0, 36), '#1E1E1E', 1.4)
    s.text('f', (2.9, 2.9, 15), 'TDS', 2.4, '#B0BEC5')


@icone(CAPTEURS, 'capteur-niveau-eau', "Capteur de niveau d'eau", mag=1.4)
def _(s):
    legs_down(s, (-3, 0, 3), 0, 4)
    slab_y(s, [(-8, 4), (8, 4), (8, 40), (-8, 40)], -.8, 1.6, PCB_RED)
    for k in range(5):
        x = -6 + k * 3
        fy(s, x, x + 1.2, 12, 38, .82, SILVER, stroke=None)
    led_smd(s, 0, 0, 0) if False else None


@icone(CAPTEURS, 'capteur-force', 'Capteur de force (FSR)', mag=1.4)
def _(s):
    s.ell('z', (-8, 0, 0), 11, '#263238')
    s.ell('z', (-8, 0, .1), 8.4, '#B0BEC5', stroke=None)
    for r in (2, 4.4, 6.8):
        s.ell('z', (-8, 0, .2), r, 'none', stroke='#78909C', sw=.4)
    s.box(3, -2.5, 0, 18, 5, .4, '#263238')
    for y in (-1, 1):
        s.seg((21, y, .3), (26, y, .3), SILVER, w=.8)


@icone(CAPTEURS, 'capteur-tactile', 'Bouton tactile capacitif', mag=1.8)
def _(s):
    z = _mod(s, 20, 16, PCB_RED, pins=3, holes=False)
    s.ell('z', (3, 0, z), 5.4, '#C9A227')
    s.ell('z', (3, 0, z + .02), 4, '#E0BC40', stroke=None)
    led_smd(s, -4, 5, z)


@icone(CAPTEURS, 'radar-hyperfrequence', 'Détecteur radar hyperfréquence', mag=1.5)
def _(s):
    z = _mod(s, 36, 17, PCB_BLUE, pins=5, holes=False)
    s.cbox(-6, 0, z, 6, 4, 1.2, '#262626')
    s.polyline([(4, -6, z), (4, 6, z), (8, 6, z), (8, -6, z), (12, -6, z), (12, 6, z)], GOLD, w=1)
    for r in (3, 5.5):
        s.polyline([(14 + r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), z + 3) for a in range(-50, 51, 10)],
                   '#1E88E5', w=.8)


@icone(CAPTEURS, 'lidar', 'LiDAR rotatif', mag=1.3)
def _(s):
    s.box(-14, -14, 0, 28, 28, 6, '#263238', top='#37474F')
    s.cyl('z', (0, 0, 6), 11, 12, '#37474F', capcol='#455A64')
    s.patch((0, 0), 11.05, 9, 15, 20, 70, '#B71C1C')
    s.ell('z', (0, 0, 18.02), 5, '#263238')
    for a in (40, 25, 55):
        r = math.radians(a)
        s.seg((11 * math.cos(r), 11 * math.sin(r), 12), (20 * math.cos(r), 20 * math.sin(r), 12), '#FF1744', w=.5, dash='2 2')


@icone(CAPTEURS, 'capteur-empreinte', "Lecteur d'empreinte digitale", mag=1.35)
def _(s):
    s.wire((-14, 0, 3), (-22, 0, 3), (-24, 8, 2), (-28, 14, 1), '#E53935', 1)
    s.box(-14, -10, 0, 28, 20, 8, '#263238', top='#37474F')
    s.cbox(0, 0, 8, 16, 14, 4, '#455A64', top='#546E7A')
    s.poly([(-6, -5, 12.02), (6, -5, 12.02), (6, 5, 12.02), (-6, 5, 12.02)], '#80DEEA')
    for r in (1, 2, 3, 4):
        s.ell('z', (0, 0, 12.04), r, 'none', stroke='#00838F', sw=.4)


@icone(CAPTEURS, 'capteur-gestes', 'Capteur de gestes et proximité', mag=1.6)
def _(s):
    z = _sensor_board(s, 22, 18, PCB_PURPLE, 6)
    s.cbox(3, 0, z, 6, 3, 1.4, '#3A3A3A')
    s.ell('z', (1.5, 0, z + 1.4), .9, '#1A1A1A', stroke=None, n=10)
    s.ell('z', (4.5, 0, z + 1.4), .9, '#8E1B1B', stroke=None, n=10)
    s.polyline([(-2, 6, z + 4), (2, 6, z + 5), (6, 6, z + 4)], '#43A047', w=.7)


@icone(CAPTEURS, 'capteur-lm35', 'Capteur de température LM35', mag=1.8)
def _(s):
    _to92(s, 'LM35')


@icone(CAPTEURS, 'jauge-contrainte', 'Jauge de contrainte', mag=1.4)
def _(s):
    s.box(-14, -8, 0, 28, 16, .6, '#FFCC80', top='#FFE0B2')
    pts = []
    for k in range(9):
        y = -5 + k * 1.25
        pts += [(-8, y), (8, y)] if k % 2 == 0 else [(8, y), (-8, y)]
    s.polyline([(x, y, .65) for x, y in pts], COPPER, w=.5)
    for y in (-3, 3):
        s.seg((-8, y, .65), (-24, y, .65), '#E53935' if y < 0 else '#1E1E1E', w=.9)


@icone(CAPTEURS, 'detecteur-inductif', 'Détecteur de proximité inductif', mag=1.2)
def _(s):
    s.wire((-20, 0, 6), (-28, 0, 6), (-30, 8, 3), (-34, 14, 1), '#424242', 2)
    s.cyl('x', (-20, 0, 6), 6, 28, '#B0BEC5', capcol='#1E88E5')
    for x in range(-18, 6, 2):
        s.patch((x, 0), 6.05, 0, 0, 0, 0, '#000') if False else None
    for x in range(-18, 6, 3):
        s.seg((x, 3, 11.4), (x + 1.4, 3.6, 11.2), '#78909C', w=.5) if False else None
    for xx in (-12, 2):
        s.cyl('x', (xx, 0, 6), 7.4, 3, '#90A4AE')
    s.ell('x', (8.05, 0, 6), 6, '#1565C0')
    s.ell('x', (-20, 3, 11), 1, '#FF5252', stroke=None, n=8) if False else None


@icone(CAPTEURS, 'cellule-photoelectrique', 'Cellule photoélectrique industrielle', mag=1.4)
def _(s):
    s.wire((-6, 0, 8), (-12, 0, 8), (-14, 8, 3), (-18, 14, 1), '#424242', 1.6)
    s.box(-6, -7, 0, 12, 14, 22, '#FBC02D', top='#FDD835')
    fx(s, -5, 5, 4, 14, 6.02, '#263238')
    s.ell('x', (6.05, -2.5, 9), 2, '#B71C1C', stroke=None, n=12)
    s.ell('x', (6.05, 2.5, 9), 2, '#0D1B2A', stroke=None, n=12)
    s.ell('z', (2, 4, 22.02), 1, '#43A047', stroke=None, n=10)
    for k in range(3):
        s.seg((7 + k * 5, -2.5, 9), (10 + k * 5, -2.5, 9), '#FF1744', w=.6)


@icone(CAPTEURS, 'transmetteur-pression', 'Transmetteur de pression 4-20 mA', mag=1.3)
def _(s):
    s.cyl('z', (0, 0, 0), 2.6, 6, SILVER)
    s.prism(ngon(0, 0, 5.6, 6), 6, 4, '#9E9E9E') if False else s.cyl('z', (0, 0, 6), 5.6, 4, '#9E9E9E', n=6)
    s.cyl('z', (0, 0, 10), 4.6, 16, '#B0BEC5')
    s.cyl('z', (0, 0, 26), 9, 10, '#1565C0', capcol='#1E88E5')
    s.text('z', (0, 0, 36), '4-20 mA', 2.6, '#FFFFFF')
    s.wire((9, 0, 31), (16, 0, 31), (18, 0, 24), (22, 0, 18), '#424242', 1.6)


@icone(CAPTEURS, 'sonde-pt100', 'Sonde de température PT100', mag=1.25)
def _(s):
    s.cyl('z', (0, 0, 0), 1.8, 24, '#B0BEC5', capcol='#CFD8DC')
    s.cyl('z', (0, 0, 24), 3.6, 4, '#9E9E9E', n=6)
    s.cyl('z', (0, 0, 28), 8, 8, '#ECEFF1', capcol='#FAFAFA')
    s.text('z', (0, 0, 36), 'PT100', 2.6, '#455A64')
    s.cyl('x', (8, 0, 32), 2, 4, '#607D8B')


@icone(CAPTEURS, 'fourche-optique', 'Fourche optique', mag=1.6)
def _(s):
    z = _mod(s, 28, 14, PCB_BLUE, pins=3)
    for x in (2, 10):
        s.box(x, -4, z, 4, 8, 10, '#1E1E1E')
    s.box(2, -4, z, 12, 8, 3, '#1E1E1E')
    s.seg((6, 0, z + 7), (10, 0, z + 7), '#FF1744', w=.6, dash='1 1')


@icone(CAPTEURS, 'contact-ouverture', "Contact magnétique d'ouverture", mag=1.6)
def _(s):
    s.box(-14, -3, 0, 12, 6, 5, '#FAFAFA')
    s.box(2, -3, 0, 12, 6, 5, '#FAFAFA')
    s.wire((-14, 0, 2.5), (-20, 0, 2.5), (-22, 6, 1.5), (-26, 10, 1), '#ECEFF1', 1)
    s.seg((-.6, 0, 6), (.6, 0, 6), '#90A4AE', w=.5) if False else None
    s.text('z', (-8, 0, 5), 'ILS', 2.2, '#90A4AE')


@icone(CAPTEURS, 'manometre', 'Manomètre', mag=1.35)
def _(s):
    s.cyl('z', (0, 0, 0), 2.4, 8, '#C9A227')
    s.cyl('y', (0, -4, 18), 11, 6, '#B0BEC5', capcol='#FAFAFA')
    for a in range(-135, 136, 27):
        r = math.radians(a + 90)
        s.seg((8 * math.cos(r), 2.05, 18 + 8 * math.sin(r)), (9.4 * math.cos(r), 2.05, 18 + 9.4 * math.sin(r)), '#263238', w=.5)
    s.seg((0, 2.1, 18), (5, 2.1, 22), '#E53935', w=.9)
    s.ell('y', (0, 2.12, 18), .9, '#263238', stroke=None, n=8)
    s.text('y', (0, 2.1, 13), 'bar', 2.4, '#455A64')


# ---- Affichage et IHM --------------------------------------------------------

@icone(IHM, 'ecran-tactile', 'Écran tactile 7 pouces', mag=1.0)
def _(s):
    s.box(-6, -6, 0, 12, 12, 2, '#263238') if False else None
    slab_y(s, [(-34, 6), (34, 6), (34, 46), (-34, 46)], -3, 4, '#212121')
    fy(s, -31, 31, 9, 43, 1.02, '#1565C0', stroke=None)
    for i in range(3):
        for j in range(2):
            fy(s, -26 + i * 18, -14 + i * 18, 14 + j * 14, 24 + j * 14, 1.04, ['#4FC3F7', '#81C784', '#FFB74D'][i], stroke=None)
    s.box(-10, -8, 0, 20, 10, 2, '#37474F')
    s.box(-3, -6, 2, 6, 3, 6, '#37474F')


@icone(IHM, 'lcd-graphique', 'Écran LCD graphique 128×64', mag=1.05)
def _(s):
    z = board(s, -34, -24, 0, 68, 48, PCB_BLUE)
    header_m(s, -30, -22, z, 20, pitch=3, h=4)
    s.box(-30, -14, z, 60, 34, 4, '#1E1E1E')
    fz(s, -27, 27, -11, 17, z + 4.02, '#4A7BD8', stroke=None)
    s.polyline([(-24 + i * 2, 8 - 8 * math.sin(i * .4), z + 4.04) for i in range(25)], '#E3F2FD', w=.9)
    s.text('z', (0, -6, z + 4.05), 'TEMP 23.5', 3.4, '#E3F2FD')


@icone(IHM, 'ecran-nokia-5110', 'Écran Nokia 5110', mag=1.45)
def _(s):
    z = board(s, -15, -15, 0, 30, 30, PCB_RED)
    header_m(s, -10.5, -14, z, 8, pitch=3, h=4)
    s.box(-13, -10, z, 26, 22, 3, '#ECEFF1')
    fz(s, -11, 11, -8, 10, z + 3.02, '#9CCC65', stroke=None)
    s.text('z', (0, 1, z + 3.04), 'NOKIA', 3.4, '#33691E')


@icone(IHM, 'ecran-rond', 'Écran rond (GC9A01)', mag=1.5)
def _(s):
    z = board(s, -16, -16, 0, 32, 32, PCB_BLACK, holes=False)
    s.cyl('z', (0, 0, z), 14, 2, '#111111')
    s.ell('z', (0, 0, z + 2.02), 12, '#0D47A1', stroke=None)
    for a in range(0, 360, 30):
        r = math.radians(a)
        s.seg((10 * math.cos(r), 10 * math.sin(r), z + 2.04), (11.4 * math.cos(r), 11.4 * math.sin(r), z + 2.04), '#E3F2FD', w=.5)
    s.seg((0, 0, z + 2.05), (6, -3, z + 2.05), '#FF5252', w=.8)


@icone(IHM, 'bargraphe-led', 'Bargraphe LED', mag=1.5)
def _(s):
    legs_down(s, [-11 + i * 2.5 for i in range(10)], 4, 6)
    s.box(-13, -4, 6, 26, 8, 10, '#2B2B2B')
    for i in range(10):
        c = '#43A047' if i < 6 else '#FDD835' if i < 8 else '#E53935'
        fz(s, -12 + i * 2.5, -10.6 + i * 2.5, -3, 3, 16.02, c, stroke=None)


@icone(IHM, 'panneau-led', 'Panneau LED (P10)', mag=1.0)
def _(s):
    s.box(-36, -4, 0, 72, 8, 36, '#1E1E1E', top='#2B2B2B')
    txt = [(i, j) for i in range(32) for j in range(16)]
    for i in range(0, 32, 1):
        for j in range(0, 16, 1):
            if (i + j * 3) % 5 == 0 or 5 < j < 10 and i % 4 < 3:
                c = '#FF3D00' if 5 < j < 10 else '#4A1A10'
                s.ell('y', (-34 + i * 2.2, 4.02, 2 + j * 2.1), .55, c, stroke=None, n=6)


@icone(IHM, 'tube-nixie', 'Tube Nixie', mag=1.4)
def _(s):
    s.cyl('z', (0, 0, 0), 9, 4, '#3E2723')
    s.cyl('z', (0, 0, 4), 7, 26, '#FFE0B2', cap=False, opacity=.35)
    s.text('y', (0, 0, 17), '7', 14, '#FF6D00', weight='normal')
    s.dome((0, 0, 30), 7, '#FFE0B2', opacity=.35)


@icone(IHM, 'galvanometre', 'Galvanomètre à aiguille', mag=1.3)
def _(s):
    slab_y(s, [(-18, 0), (18, 0), (18, 30), (-18, 30)], -6, 6, '#212121')
    fy(s, -15, 15, 4, 27, .02, '#FAFAFA')
    for a in range(-50, 51, 10):
        r = math.radians(a + 90)
        s.seg((16 * math.cos(r), .04, 6 + 16 * math.sin(r)), (18 * math.cos(r), .04, 6 + 18 * math.sin(r)), '#263238', w=.5)
    s.seg((0, .06, 6), (6, .06, 21), '#E53935', w=.8)
    s.text('y', (0, .05, 10), 'V', 3.4, '#263238')


@icone(IHM, 'bouton-arcade', "Bouton d'arcade", mag=1.6)
def _(s):
    s.cyl('z', (0, 0, 0), 6, 8, '#212121')
    s.cyl('z', (0, 0, 8), 12, 2.4, '#E53935', capcol='#EF5350')
    s.cyl('z', (0, 0, 10.4), 8.4, 3, '#E53935', capcol='#FF6F60')


@icone(IHM, 'bouton-lumineux', 'Bouton poussoir industriel lumineux', mag=1.5)
def _(s):
    s.box(-8, -8, 0, 16, 16, 10, '#9E9E9E')
    s.cyl('z', (0, 0, 10), 11, 2, '#B0BEC5', capcol='#CFD8DC')
    s.cyl('z', (0, 0, 12), 8, 4, '#43A047', capcol='#81C784', opacity=.95)


@icone(IHM, 'selecteur-rotatif', 'Sélecteur rotatif industriel', mag=1.5)
def _(s):
    s.box(-8, -8, 0, 16, 16, 10, '#9E9E9E')
    s.cyl('z', (0, 0, 10), 11, 2, '#B0BEC5', capcol='#CFD8DC')
    s.cyl('z', (0, 0, 12), 8, 2, '#212121')
    s.box(-7, -2, 14, 14, 4, 6, '#212121', top='#424242')
    s.text('z', (-9, -10, 12), '0', 2.6, '#263238')
    s.text('z', (9, -10, 12), 'I', 2.6, '#263238')


@icone(IHM, 'pupitre-ihm', 'Pupitre tactile industriel (IHM)', mag=1.0)
def _(s):
    slab_y(s, [(-30, 0), (30, 0), (30, 40), (-30, 40)], -6, 6, '#455A64')
    fy(s, -26, 26, 10, 37, .02, '#263238')
    fy(s, -25, 25, 11, 36, .04, '#ECEFF1', stroke=None)
    for i, c in enumerate(('#43A047', '#E53935', '#FB8C00')):
        fy(s, -22 + i * 15, -11 + i * 15, 13, 19, .06, c, stroke=None)
    s.polyline([(-23, .06, 25), (-14, .06, 30), (-4, .06, 27), (8, .06, 33), (22, .06, 29)], '#1E88E5', w=1)
    for i in range(4):
        s.ell('y', (-18 + i * 12, .04, 5), 2, '#90A4AE', n=12)


@icone(IHM, 'boite-a-boutons', 'Boîte à boutons', mag=1.2)
def _(s):
    s.box(-24, -10, 0, 48, 20, 16, '#FBC02D', top='#FDD835')
    for x, c in ((-14, '#43A047'), (0, '#E53935')):
        s.cyl('z', (x, 0, 16), 5, 3, c, capcol=light(c, .25))
    s.cyl('z', (14, 0, 16), 6, 2, '#FDD835')
    s.dome((14, 0, 18), 5, '#C62828', squash=.6)


@icone(IHM, 'colonne-lumineuse', 'Colonne lumineuse de signalisation', mag=1.2)
def _(s):
    s.cyl('z', (0, 0, 0), 7, 3, '#424242')
    s.cyl('z', (0, 0, 3), 2.6, 10, '#9E9E9E')
    for k, c in enumerate(('#43A047', '#FDD835', '#E53935')):
        s.cyl('z', (0, 0, 13 + k * 10), 6, 9, c, opacity=.95)
        s.cyl('z', (0, 0, 22 + k * 10), 6.2, 1, '#9E9E9E')
    s.dome((0, 0, 43), 6, '#9E9E9E', squash=.5)


# ---- Connectique -------------------------------------------------------------

@icone(CONNECT, 'connecteur-db9', 'Connecteur DB9 (RS232)', mag=1.5)
def _(s):
    s.box(-14, -2, 0, 28, 2, 14, SILVER)
    s.poly([(-9, 0, 4), (9, 0, 4), (8, 0, 11), (-8, 0, 11)], '#9E9E9E') if False else None
    slab_y(s, [(-9, 3), (9, 3), (7.5, 11), (-7.5, 11)], 0, 5, '#B0BEC5')
    fy(s, -7.6, 7.6, 4.4, 9.8, 5.02, '#1E1E1E', stroke=None) if False else None
    for i in range(5):
        s.ell('y', (-5.6 + i * 2.8, 5.04, 8.6), .7, GOLD, stroke=None, n=8)
    for i in range(4):
        s.ell('y', (-4.2 + i * 2.8, 5.04, 5.6), .7, GOLD, stroke=None, n=8)
    for x in (-11.5, 11.5):
        s.cyl('y', (x, 0, 7), 1.4, 3, SILVER)


@icone(CONNECT, 'embase-idc', 'Embase IDC (nappe)', mag=1.4)
def _(s):
    s.box(-16, -8, 0, 32, 16, 9, '#212121', top='#2B2B2B')
    fz(s, -13, 13, -4, 4, 9.02, '#111111', stroke=None)
    for i in range(10):
        for y in (-1.5, 1.5):
            s.seg((-11.25 + i * 2.5, y, 3), (-11.25 + i * 2.5, y, 8), GOLD, w=.8)
    fy(s, -2, 2, 2, 7, 8.02, '#111111', stroke=None)


@icone(CONNECT, 'connecteur-m12', 'Connecteur industriel M12', mag=1.3)
def _(s):
    s.wire((-14, 0, 6), (-22, 0, 6), (-24, 8, 3), (-30, 14, 1), '#212121', 2.2)
    s.cyl('x', (-14, 0, 6), 4, 10, '#212121')
    s.cyl('x', (-4, 0, 6), 6, 10, '#9E9E9E', n=24)
    s.cyl('x', (6, 0, 6), 4.6, 6, SILVER, capcol='#1E1E1E')
    for a in range(0, 360, 90):
        r = math.radians(a + 45)
        s.ell('x', (12.05, 2.4 * math.cos(r), 6 + 2.4 * math.sin(r)), .5, GOLD, stroke=None, n=6)


@icone(CONNECT, 'connecteur-aviation', 'Connecteur aviation GX16', mag=1.3)
def _(s):
    s.box(-10, -10, 0, 20, 2, 20, SILVER) if False else None
    slab_y(s, ngon(0, 10, 9.5, 4, 45), -4, 1.6, SILVER)
    s.cyl('y', (0, -2.4, 10), 6.4, 8, '#B0BEC5', capcol='#1E1E1E')
    for a in range(0, 360, 90):
        r = math.radians(a)
        s.ell('y', (3 * math.cos(r), 5.65, 10 + 3 * math.sin(r)), .7, GOLD, stroke=None, n=6)


@icone(CONNECT, 'cable-coaxial', 'Câble coaxial et connecteur SMA', mag=1.2)
def _(s):
    s.wire((-12, 0, 4), (-24, 0, 4), (-28, 10, 2), (-34, 16, 1), '#212121', 2.6)
    s.cyl('x', (-12, 0, 4), 3.2, 8, '#212121')
    s.cyl('x', (-4, 0, 4), 3.6, 6, GOLD, n=6)
    s.cyl('x', (2, 0, 4), 2.6, 6, GOLD, capcol='#F5F5F5')
    s.ell('x', (8.05, 0, 4), .6, GOLD, stroke=None, n=8)


@icone(CONNECT, 'connecteur-anderson', 'Connecteur Anderson', mag=1.5)
def _(s):
    s.wire((-8, -3, 4), (-16, -3, 4), (-18, -10, 2), (-24, -14, 1), '#E53935', 2.2)
    s.wire((-8, 3, 4), (-16, 3, 4), (-20, 6, 2), (-26, 6, 1), '#212121', 2.2)
    s.box(-8, -6, 0, 16, 6, 8, '#E53935')
    s.box(-8, 0, 0, 16, 6, 8, '#212121')
    for y in (-3, 3):
        fx(s, y - 1.6, y + 1.6, 2.4, 5.6, 8.02, SILVER, stroke=None)


@icone(CONNECT, 'cable-hdmi', 'Câble HDMI', mag=1.4)
def _(s):
    s.wire((-8, 0, 4), (-18, 0, 4), (-22, 10, 2), (-30, 14, 1), '#212121', 2.4)
    s.box(-8, -7, 0, 12, 14, 8, '#212121')
    s.box(4, -6, 1.6, 8, 12, 4.4, SILVER)
    s.poly([(12.02, -4.6, 2.6), (12.02, 4.6, 2.6), (12.02, 4.6, 5), (12.02, -4.6, 5)], '#1E1E1E')


@icone(CONNECT, 'connecteur-mc4', 'Connecteur solaire MC4', mag=1.3)
def _(s):
    s.wire((-16, 0, 5), (-24, 0, 5), (-26, 8, 2), (-30, 14, 1), '#212121', 2.2)
    s.cyl('x', (-16, 0, 5), 3.6, 10, '#212121')
    s.cyl('x', (-6, 0, 5), 5, 8, '#212121', n=6)
    s.cyl('x', (2, 0, 5), 4.2, 10, '#212121', capcol='#1E1E1E')
    s.ell('x', (12.05, 0, 5), 1.6, SILVER, stroke=None, n=10)


@icone(CONNECT, 'presse-etoupe', 'Presse-étoupe', mag=1.7)
def _(s):
    s.cyl('z', (0, 0, 0), 4, 4, '#9E9E9E')
    s.cyl('z', (0, 0, 4), 7, 3, '#424242', n=6)
    s.cyl('z', (0, 0, 7), 5.6, 6, '#424242', n=6)
    s.cyl('z', (0, 0, 13), 3, 8, '#212121')


@icone(CONNECT, 'rail-din-borniers', 'Rail DIN et borniers à vis', mag=1.0)
def _(s):
    s.box(-36, -4, 0, 72, 8, 1.2, SILVER)
    for i in range(10):
        x = -32 + i * 6.6
        c = '#9E9E9E' if i not in (3, 7) else '#43A047' if i == 3 else '#1E88E5'
        s.box(x, -10, 1.2, 6, 20, 16, c, top=light(c, .15))
        s.ell('z', (x + 3, -5, 17.2), 1.8, '#616161', n=12)
        s.ell('z', (x + 3, 5, 17.2), 1.8, '#616161', n=12)


@icone(CONNECT, 'goulotte', 'Goulotte de câblage', mag=1.0)
def _(s):
    s.box(-36, -8, 0, 72, 16, 2, '#9E9E9E')
    for x in range(-35, 36, 5):
        s.box(x, -8, 2, 2, 1.6, 14, '#9E9E9E')
    for y, c in ((-3, '#1E88E5'), (0, '#E53935'), (3, '#212121')):
        s.seg((-36, y, 6 + y), (36, y, 6 + y), c, w=2.2, outline=True)
    for x in range(-35, 36, 5):
        s.box(x, 6.4, 2, 2, 1.6, 14, '#9E9E9E')


@icone(CONNECT, 'cosses-sertir', 'Cosses à sertir', mag=1.6)
def _(s):
    for k, c in enumerate(('#E53935', '#1E88E5', '#FDD835')):
        y = -8 + k * 8
        s.cyl('x', (-12, y, 3), 2.6, 10, c)
        s.box(-2, y - 1, 2.4, 6, 2, 1.2, SILVER)
        s.ring('z', (8, y, 2.4), 3.6, 1.6, SILVER)


@icone(CONNECT, 'bornier-enfichable', 'Bornier enfichable', mag=1.6)
def _(s):
    s.box(-12, -6, 0, 24, 12, 6, '#2E9E4F', top='#43B565')
    s.box(-12, -6, 6, 24, 8, 8, '#2E9E4F', top='#43B565')
    for i in range(4):
        x = -9 + i * 6
        s.ell('z', (x, -2, 14.02), 1.8, '#616161', n=12)
        fy(s, x - 1.6, x + 1.6, 7, 11, 2.02, '#1E1E1E', stroke=None)


@icone(CONNECT, 'port-usb', 'Port USB-A femelle', mag=1.6)
def _(s):
    board(s, -14, -14, 0, 28, 28, PCB_GREEN, holes=False)
    s.box(-7, -8, 2.5, 14, 16, 7, SILVER)
    fy(s, -5.4, 5.4, 4, 8, 8.02, '#1E1E1E', stroke=None)
    fy(s, -4.4, 4.4, 5.6, 6.6, 8.04, '#1565C0', stroke=None)


@icone(CONNECT, 'connecteur-fpc', 'Connecteur nappe souple (FPC/ZIF)', mag=1.5)
def _(s):
    board(s, -16, -12, 0, 32, 24, PCB_GREEN, holes=False)
    s.box(-12, -10, 2.5, 24, 6, 3, '#F5F5F5')
    s.box(-12, -10, 5.5, 24, 6, 1, '#212121')
    s.box(-10, -4, 3, 20, 18, .4, '#FFB300', top='#FFC107')
    for i in range(8):
        s.seg((-8 + i * 2.2, -3, 3.45), (-8 + i * 2.2, 13, 3.45), '#C77800', w=.5)


@icone(CONNECT, 'gaine-thermo', 'Gaine thermorétractable', mag=1.4)
def _(s):
    for k, c in enumerate(('#212121', '#E53935', '#1E88E5', '#FDD835')):
        s.cyl('x', (-20, -9 + k * 6, 3), 2.4 - k * .2, 40, c)


# ---- Atelier -----------------------------------------------------------------

def _bench(s, col='#ECEFF1', scr='#0D1B2A', W=56):
    s.box(-W / 2, -16, 0, W, 32, 28, col)
    fy(s, -W / 2 + 4, 2, 6, 24, 16.02, scr)
    return -W / 2 + 4, 2, 6, 24, 16.04


@icone(ATELIER, 'station-air-chaud', 'Station à air chaud', mag=1.0)
def _(s):
    s.box(-34, -14, 0, 30, 28, 22, '#455A64')
    fy(s, -30, -12, 12, 19, 14.02, '#0D1B2A')
    s.text('y', (-21, 14.05, 15.5), '380°C', 4, '#FF5252')
    s.cyl('y', (-27, 14, 6), 2.4, 2, '#212121')
    s.cyl('y', (-17, 14, 6), 2.4, 2, '#212121')
    s.wire((-4, 0, 12), (6, 0, 14), (10, 6, 4), (14, 6, 4), '#212121', 1.8)
    s.cyl('x', (14, 6, 4), 4, 14, '#212121')
    s.cyl('x', (28, 6, 4), 2.6, 8, SILVER, capcol='#424242')


@icone(ATELIER, 'microscope', "Microscope d'atelier", mag=1.0)
def _(s):
    s.box(-16, -14, 0, 32, 28, 4, '#ECEFF1')
    s.box(-12, -12, 4, 6, 6, 44, '#B0BEC5')
    s.box(-12, -8, 32, 18, 8, 8, '#ECEFF1')
    s.cyl('z', (8, -4, 18), 6, 14, '#ECEFF1', capcol='#FAFAFA')
    s.cyl('z', (8, -4, 14), 3.6, 4, '#212121')
    for x in (4, 12):
        s.cyl('z', (x, -4, 40), 2, 8, '#212121', capcol='#424242')
    s.box(2, -10, 32, 12, 12, 8, '#ECEFF1')


@icone(ATELIER, 'pince-a-denuder', 'Pince à dénuder', mag=1.2)
def _(s):
    for y, c in ((-4, '#E53935'), (4, '#FDD835')):
        s.polyline([(-26, y * 2, 2), (-4, y, 2), (6, y * .3, 2)], c, w=4, outline=True)
    s.box(4, -3, .6, 18, 6, 2.6, SILVER)
    s.ell('z', (0, 0, 3), 2, '#616161', n=12)
    for x in (10, 14, 18):
        s.ell('z', (x, 0, 3.22), .8, '#212121', stroke=None, n=8)


@icone(ATELIER, 'pince-coupante', 'Pince coupante', mag=1.3)
def _(s):
    for y, c in ((-5, '#1E88E5'), (5, '#1E88E5')):
        s.polyline([(-22, y * 1.8, 2), (-4, y * .7, 2), (4, y * .3, 2)], c, w=4, outline=True)
    s.poly([(2, -3, 2), (14, -.4, 2), (14, .4, 2), (2, 3, 2)], SILVER)
    s.seg((3, 0, 2.2), (14, 0, 2.2), '#616161', w=.5)
    s.ell('z', (0, 0, 3), 2, '#616161', n=12)


@icone(ATELIER, 'tournevis', 'Tournevis de précision', mag=1.15)
def _(s):
    s.cyl('x', (-26, 0, 4), 4, 22, '#E53935', capcol='#B71C1C', n=8)
    s.cyl('x', (-4, 0, 4), 1, 24, SILVER, capcol='#9E9E9E')
    s.box(20, -.8, 3.5, 3, 1.6, 1, SILVER, stroke=None)


@icone(ATELIER, 'pompe-a-dessouder', 'Pompe à dessouder', mag=1.1)
def _(s):
    s.cyl('x', (-24, 0, 5), 5, 36, SILVER, capcol='#E0E0E0')
    s.cyl('x', (12, 0, 5), 3, 6, '#1E88E5')
    s.cone('x', (18, 0, 5), 3, 1, 8, '#ECEFF1')
    s.cyl('x', (-32, 0, 5), 1.4, 8, '#9E9E9E', capcol='#212121')
    s.cyl('z', (-6, 0, 10), 1.6, 3, '#E53935')


@icone(ATELIER, 'bobine-etain', "Bobine d'étain et tresse", mag=1.35)
def _(s):
    s.cyl('y', (-8, -6, 12), 11, 12, '#B0BEC5', capcol='#CFD8DC')
    s.ell('y', (-8, 6.05, 12), 4, '#455A64')
    s.wire((-8, 6, 23), (4, 6, 24), (8, 6, 10), (14, 6, 2), '#CFD8DC', 1.2)
    s.box(10, -10, 0, 12, 12, 4, '#1E88E5')
    s.seg((16, 2, 2), (24, 10, 1), COPPER, w=2)


@icone(ATELIER, 'charge-electronique', 'Charge électronique', mag=.95)
def _(s):
    x0, x1, z0, z1, y = _bench(s, col='#37474F', scr='#0D1B2A', W=56)
    s.text('y', (x0 + 13, y, z1 - 6), '2.500 A', 4.6, '#69F0AE')
    s.text('y', (x0 + 13, y, z0 + 5), '12.00 V', 4.6, '#FFD740')
    s.cyl('y', (14, 16, 16), 4, 2.4, '#ECEFF1')
    for x, c in ((10, '#E53935'), (20, '#212121')):
        s.cyl('y', (x, 16, 6), 2.2, 3, c)
    for k in range(5):
        s.seg((-28, -14 + k * 6, 28.02), (28, -14 + k * 6, 28.02), '#263238', w=.8) if False else None


@icone(ATELIER, 'lcr-metre', 'LCR-mètre', mag=1.15)
def _(s):
    slab_y(s, rrect(-12, 0, 12, 40, 3), -4, 6, '#FB8C00')
    fy(s, -9, 9, 26, 36, 2.02, '#C5E1A5')
    s.text('y', (0, 2.04, 31), '47.2 µH', 3.4, '#263238')
    for i in range(2):
        for j in range(3):
            fy(s, -8 + j * 6, -4 + j * 6, 12 + i * 6, 15 + i * 6, 2.02, '#37474F', sw=.4)
    s.text('y', (0, 2.04, 5), 'L C R', 3, '#FFFFFF')


@icone(ATELIER, 'analyseur-spectre', 'Analyseur de spectre', mag=.95)
def _(s):
    x0, x1, z0, z1, y = _bench(s, col='#ECEFF1', scr='#0D1B2A', W=60)
    pts = []
    for i in range(42):
        t = i / 41
        v = .1 + .05 * math.sin(i * 1.7) ** 2 + .7 * math.exp(-((t - .45) / .04) ** 2) + .3 * math.exp(-((t - .7) / .03) ** 2)
        pts.append((x0 + 1 + t * (x1 - x0 - 2), y, z0 + 1 + v * (z1 - z0 - 3)))
    s.polyline(pts, '#FFEB3B', w=.8)
    for i in range(3):
        for j in range(3):
            fy(s, 6 + i * 6, 10 + i * 6, 8 + j * 5, 11 + j * 5, 16.02, '#90A4AE', sw=.4)
    s.cyl('y', (24, 16, 20), 3, 2, '#455A64')


@icone(ATELIER, 'camera-thermique-main', 'Caméra thermique portable', mag=1.25)
def _(s):
    s.box(-4, -5, 0, 8, 10, 18, '#212121')
    s.box(-12, -8, 16, 24, 16, 16, '#FB8C00', top='#FFA726')
    fy(s, -9, 9, 19, 30, 8.02, '#311B92')
    for k, c in enumerate(('#FFEB3B', '#FF5722', '#E91E63')):
        s.ell('y', (0, 8.04, 24.5), 4 - k * 1.2, c, stroke=None, n=16)


@icone(ATELIER, 'pied-a-coulisse', 'Pied à coulisse numérique', mag=1.05)
def _(s):
    s.box(-36, -2, 0, 66, 4, 1.4, SILVER)
    s.box(-36, -2, 1.4, 4, 4, 0, SILVER) if False else None
    slab_y(s, [(-36, 0), (-30, 0), (-30, 18), (-36, 22)], -1, 2, SILVER)
    slab_y(s, [(-24, 0), (-6, 0), (-6, 8), (-18, 8), (-22, 18), (-24, 18)], -1.5, 3, '#ECEFF1')
    fy(s, -18, -8, 2, 6, 1.52, '#C5E1A5')
    s.text('y', (-13, 1.55, 4), '12.45', 2.4, '#263238')
    for x in range(-28, 30, 2):
        s.seg((x, 2.02, 1.4), (x, 2.02, 0.4 if x % 10 else 0), '#455A64', w=.3) if False else None


@icone(ATELIER, 'fraiseuse-cnc', 'Fraiseuse CNC de bureau', mag=.9)
def _(s):
    s.box(-34, -26, 0, 68, 52, 4, '#455A64')
    for x in (-32, 28):
        s.box(x, -4, 4, 4, 8, 40, '#90A4AE')
    s.box(-32, -4, 40, 64, 8, 4, '#90A4AE')
    s.box(-34, -20, 4, 68, 40, 2, '#B0BEC5') if False else None
    board(s, -16, -14, 4, 32, 28, PCB_GREEN, holes=False)
    s.box(-6, -6, 26, 12, 12, 14, '#212121')
    s.cyl('z', (0, 0, 16), 2.4, 10, '#B0BEC5')
    s.cone('z', (0, 0, 8), .4, 2, 8, SILVER, cap=False)


@icone(ATELIER, 'graveuse-laser', 'Graveuse laser', mag=.9)
def _(s):
    s.box(-36, -26, 0, 72, 52, 20, '#263238', top='#37474F')
    s.poly([(-32, -22, 20.02), (32, -22, 20.02), (32, 22, 20.02), (-32, 22, 20.02)], '#FF6F00', extra=' fill-opacity=".35"')
    s.box(-32, -2, 20, 64, 4, 3, '#90A4AE')
    s.box(4, -4, 20, 8, 8, 6, '#212121')
    s.seg((8, 0, 20), (8, 0, 6), '#FF1744', w=.8) if False else None
    fy(s, 20, 32, 6, 14, 26.02, '#0D1B2A')


@icone(ATELIER, 'poste-antistatique', 'Poste antistatique (tapis et bracelet)', mag=.95)
def _(s):
    s.box(-36, -22, 0, 72, 44, 1.4, '#1E88E5', top='#2196F3')
    for x in range(-32, 36, 8):
        s.seg((x, -22, 1.42), (x, 22, 1.42), '#64B5F6', w=.4)
    s.ring('z', (14, 6, 1.4), 7, 5, '#212121')
    s.wire((14, -1, 2), (14, -10, 2), (-10, -12, 2), (-30, -18, 2), '#FDD835', 1)
    s.cyl('z', (-30, -18, 1.4), 2, 2, SILVER)


@icone(ATELIER, 'troisieme-main', 'Troisième main (support à pinces)', mag=1.1)
def _(s):
    s.box(-16, -12, 0, 32, 24, 5, '#424242')
    s.cyl('z', (0, 0, 5), 1.4, 20, SILVER)
    for side in (-1, 1):
        s.polyline([(0, 0, 25), (side * 10, 0, 30), (side * 18, 0, 26)], SILVER, w=1.6, outline=True)
        s.box(side * 18 - 3, -1, 22, 6, 2, 3, SILVER)
    s.ring('y', (0, 0, 36), 8, 6.6, '#9E9E9E')
    s.poly([(6.6 * math.cos(math.radians(a)), .02, 36 + 6.6 * math.sin(math.radians(a))) for a in range(0, 360, 15)], '#B3E5FC',
           stroke=None, extra=' fill-opacity=".5"')
