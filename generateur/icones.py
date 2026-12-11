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
