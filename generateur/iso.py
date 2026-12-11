"""Moteur de dessin isométrique pour les icônes FossFLOW.

Repère du modèle : l'arête d'une tuile FossFLOW vaut 100 unités.
  x : vers le bas-droite de l'écran, y : vers le bas-gauche, z : vers le haut.
Les faces visibles d'un volume sont donc le dessus (+z), la face gauche (+y)
et la face droite (+x). L'emprise au sol de l'objet est centrée sur (0, 0, 0).

FossFLOW affiche une icône isométrique à 0,8 fois la largeur d'une tuile et
centre l'image sur la tuile : la largeur du viewBox (100) vaut donc 0,8 tuile.
"""
import math

C = math.cos(math.radians(30))
S = 0.5
K = 0.7217        # unité du modèle -> unité du viewBox (0,8 tuile = 100 unités)
D = 16            # le centre de l'emprise est placé D unités sous le centre de l'image
MAG = 1.0         # grossissement propre à l'icône (petits composants), fixé par build.py
OUT = '#231F20'   # contour, comme les icônes isoflow
SW = 0.8

GOLD = '#D4AF37'
SILVER = '#C3CAD2'
STEEL = '#9AA3AD'
BLACK = '#2A2A2A'
COPPER = '#C87533'
WHITE = '#F3F3F1'


def _hx(c):
    c = c.lstrip('#')
    if len(c) == 3:
        c = ''.join(ch * 2 for ch in c)
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def mix(c, t, f):
    a, b = _hx(c), _hx(t)
    return '#%02X%02X%02X' % tuple(round(a[i] + (b[i] - a[i]) * f) for i in range(3))


def light(c, f=0.3):
    return mix(c, '#FFFFFF', f)


def dark(c, f=0.3):
    return mix(c, '#000000', f)


def esc(t):
    return str(t).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def P(x, y, z):
    k = K * MAG
    return ((x - y) * C * k, (x + y) * S * k - z * k)


def hull(points):
    pts = sorted(set((round(x, 3), round(y, 3)) for x, y in points))
    if len(pts) <= 2:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def circ(axis, c, r, n=36, a0=0.0, a1=2 * math.pi, closed=True):
    cx, cy, cz = c
    pts = []
    count = n if closed else n + 1
    for i in range(count):
        t = a0 + (a1 - a0) * i / n
        u, v = r * math.cos(t), r * math.sin(t)
        if axis == 'z':
            pts.append((cx + u, cy + v, cz))
        elif axis == 'x':
            pts.append((cx, cy + u, cz + v))
        else:
            pts.append((cx + u, cy, cz + v))
    return pts


AXIS = {'x': (1, 0, 0), 'y': (0, 1, 0), 'z': (0, 0, 1)}


def add(a, b, k=1.0):
    return (a[0] + b[0] * k, a[1] + b[1] * k, a[2] + b[2] * k)


def fmt(pts2):
    return ' L'.join(f'{x:.2f},{y:.2f}' for x, y in pts2)


class Icon:
    def __init__(self, iid, name):
        self.id = iid
        self.name = name
        self.ops = []
        self.pts = []
        self.defs = []
        self.shadow = True
        self.cast = 1.0   # longueur de l'ombre portée (réduite pour les objets hauts et fins)
        self.overflow = False
        self._g = 0

    # --- primitives de bas niveau -------------------------------------------------
    def path2(self, pts2, fill, stroke=OUT, sw=SW, extra=''):
        st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ''
        self.ops.append(f'<path d="M{fmt(pts2)} Z" fill="{fill}"{st}{extra}/>')

    def poly(self, pts3, fill, stroke=OUT, sw=SW, extra='', track=True):
        if track:
            self.pts += list(pts3)
        self.path2([P(*p) for p in pts3], fill, stroke, sw, extra)

    def grad(self, p_light, p_dark, col, stops=None):
        self._g += 1
        gid = f'g{self._g}'
        stops = stops or [(0, light(col, .38)), (.35, light(col, .12)), (.72, col), (1, dark(col, .38))]
        st = ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
        self.defs.append(
            f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{p_light[0]:.2f}" '
            f'y1="{p_light[1]:.2f}" x2="{p_dark[0]:.2f}" y2="{p_dark[1]:.2f}">{st}</linearGradient>')
        return f'url(#{gid})'

    def rgrad(self, center, r, col, hi=None):
        self._g += 1
        gid = f'g{self._g}'
        hi = hi or light(col, .7)
        self.defs.append(
            f'<radialGradient id="{gid}" gradientUnits="userSpaceOnUse" cx="{center[0]:.2f}" cy="{center[1]:.2f}" '
            f'fx="{center[0] - r * .35:.2f}" fy="{center[1] - r * .4:.2f}" r="{r:.2f}">'
            f'<stop offset="0" stop-color="{hi}"/><stop offset=".55" stop-color="{col}"/>'
            f'<stop offset="1" stop-color="{dark(col, .35)}"/></radialGradient>')
        return f'url(#{gid})'

    def _side_grad(self, hull2, axis_dir2, col):
        ax, ay = axis_dir2
        n = math.hypot(ax, ay) or 1
        nx, ny = -ay / n, ax / n
        if nx * -1 + ny * -1 < 0:
            nx, ny = -nx, -ny
        cx = sum(p[0] for p in hull2) / len(hull2)
        cy = sum(p[1] for p in hull2) / len(hull2)
        w = max(abs((p[0] - cx) * nx + (p[1] - cy) * ny) for p in hull2) or 1
        return self.grad((cx + nx * w, cy + ny * w), (cx - nx * w, cy - ny * w), col)

    # --- volumes ----------------------------------------------------------------
    def box(self, x, y, z, dx, dy, dz, col, top=None, left=None, right=None, stroke=OUT, sw=SW):
        x1, y1, z1 = x + dx, y + dy, z + dz
        self.poly([(x1, y, z), (x1, y1, z), (x1, y1, z1), (x1, y, z1)], right or dark(col, .3), stroke, sw)
        self.poly([(x, y1, z), (x1, y1, z), (x1, y1, z1), (x, y1, z1)], left or col, stroke, sw)
        self.poly([(x, y, z1), (x1, y, z1), (x1, y1, z1), (x, y1, z1)], top or light(col, .3), stroke, sw)

    def cbox(self, cx, cy, z, dx, dy, dz, col, **kw):
        """Boîte centrée sur (cx, cy)."""
        self.box(cx - dx / 2, cy - dy / 2, z, dx, dy, dz, col, **kw)

    def cyl(self, axis, c, r, l, col, cap=True, capcol=None, stroke=OUT, sw=SW, n=36, flat=False, opacity=None):
        """Cylindre d'axe x, y ou z partant du centre c et long de l (vers +axe)."""
        c1 = add(c, AXIS[axis], l)
        a = circ(axis, c, r, n)
        b = circ(axis, c1, r, n)
        self.pts += a + b
        h = hull([P(*p) for p in a + b])
        p0, p1 = P(*c), P(*c1)
        fill = col if flat else self._side_grad(h, (p1[0] - p0[0], p1[1] - p0[1]), col)
        extra = f' fill-opacity="{opacity}"' if opacity else ''
        self.path2(h, fill, stroke, sw, extra)
        if cap:
            cf = capcol or {'z': light(col, .3), 'x': dark(col, .15), 'y': light(col, .08)}[axis]
            self.path2([P(*p) for p in b], cf, stroke, sw, extra)

    def patch(self, c, r, z0, z1, t0, t1, fill, stroke=None, sw=SW, n=10):
        """Bande verticale sur un cylindre vertical (angles en degrés, 45° = face à l'observateur)."""
        a0, a1 = math.radians(t0), math.radians(t1)
        lo = circ('z', (c[0], c[1], z0), r, n, a0, a1, closed=False)
        hi = circ('z', (c[0], c[1], z1), r, n, a0, a1, closed=False)
        self.poly(lo + hi[::-1], fill, stroke, sw)

    def stadium(self, cx, cy, z, L, r, h, col, top=None, stroke=OUT, sw=SW):
        """Volume oblong (quartz HC-49, USB-C…) : deux demi-cylindres reliés, grand axe selon x."""
        self.cyl('z', (cx - L / 2, cy, z), r, h, col, cap=False, stroke=stroke, sw=sw)
        self.box(cx - L / 2, cy - r, z, L, 2 * r, h, col, stroke=stroke, sw=sw)
        self.cyl('z', (cx + L / 2, cy, z), r, h, col, cap=False, stroke=stroke, sw=sw)
        pts = (circ('z', (cx + L / 2, cy, z + h), r, 12, -math.pi / 2, math.pi / 2, closed=False)
               + circ('z', (cx - L / 2, cy, z + h), r, 12, math.pi / 2, 3 * math.pi / 2, closed=False))
        self.poly(pts, top or light(col, .3), stroke, sw)

    def cone(self, axis, c, r0, r1, l, col, cap=True, capcol=None, stroke=OUT, sw=SW, n=36):
        c1 = add(c, AXIS[axis], l)
        a = circ(axis, c, r0, n)
        b = circ(axis, c1, r1, n) if r1 > 0 else [c1]
        self.pts += a + b
        h = hull([P(*p) for p in a + b])
        p0, p1 = P(*c), P(*c1)
        self.path2(h, self._side_grad(h, (p1[0] - p0[0], p1[1] - p0[1]), col), stroke, sw)
        if cap and r1 > 0:
            cf = capcol or {'z': light(col, .3), 'x': dark(col, .15), 'y': light(col, .08)}[axis]
            self.path2([P(*p) for p in b], cf, stroke, sw)

    def ell(self, axis, c, r, fill, stroke=OUT, sw=SW, n=36, track=True):
        self.poly(circ(axis, c, r, n), fill, stroke, sw, track=track)

    def ring(self, axis, c, r_out, r_in, fill, stroke=OUT, sw=SW, n=40):
        a = [P(*p) for p in circ(axis, c, r_out, n)]
        b = [P(*p) for p in circ(axis, c, r_in, n)][::-1]
        self.pts += circ(axis, c, r_out, n)
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
        self.ops.append(f'<path d="M{fmt(a)} Z M{fmt(b)} Z" fill="{fill}" fill-rule="evenodd"{st}/>')

    def dome(self, c, r, col, squash=1.0, hi=True, stroke=OUT, sw=SW, opacity=None):
        pts = []
        for k in range(0, 10):
            a = math.radians(k * 10)
            pts += circ('z', (c[0], c[1], c[2] + r * squash * math.sin(a)), r * math.cos(a), 36)
        pts.append((c[0], c[1], c[2] + r * squash))
        self.pts += pts
        h = hull([P(*p) for p in pts])
        extra = f' fill-opacity="{opacity}"' if opacity else ''
        self.path2(h, self._side_grad(h, (0, -1), col), stroke, sw, extra)
        if hi:
            hx, hy = P(c[0] - r * .1, c[1] + r * .35, c[2] + r * squash * .62)
            self.ops.append(f'<ellipse cx="{hx:.2f}" cy="{hy:.2f}" rx="{r * K * MAG * .22:.2f}" ry="{r * K * MAG * .13:.2f}" '
                            f'fill="#FFFFFF" fill-opacity=".75" transform="rotate(-30 {hx:.2f} {hy:.2f})"/>')

    def sphere(self, c, r, col, stroke=OUT, sw=SW, opacity=None):
        self.pts += circ('z', c, r) + [(c[0], c[1], c[2] + r), (c[0], c[1], c[2] - r)]
        x, y = P(*c)
        rr = r * K * MAG
        extra = f' fill-opacity="{opacity}"' if opacity else ''
        self.ops.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{rr:.2f}" fill="{self.rgrad((x, y), rr, col)}" '
                        f'stroke="{stroke}" stroke-width="{sw}"{extra}/>')

    def prism(self, poly2, z, h, col, top=None, stroke=OUT, sw=SW):
        """Prisme droit de base poly2 [(x, y), ...] entre z et z + h."""
        n = len(poly2)
        area = sum(poly2[i][0] * poly2[(i + 1) % n][1] - poly2[(i + 1) % n][0] * poly2[i][1] for i in range(n))
        sides = []
        for i in range(n):
            (x0, y0), (x1, y1) = poly2[i], poly2[(i + 1) % n]
            ex, ey = x1 - x0, y1 - y0
            nx, ny = (ey, -ex) if area > 0 else (-ey, ex)
            if nx + ny <= 1e-9:
                continue
            f = max(0.0, nx) / ((max(0.0, nx) + max(0.0, ny)) or 1)
            shade = mix(col, dark(col, .3), f)
            sides.append(((x0 + x1) / 2 + (y0 + y1) / 2,
                          [(x0, y0, z), (x1, y1, z), (x1, y1, z + h), (x0, y0, z + h)], shade))
        for _, q, shade in sorted(sides, key=lambda s: s[0]):
            self.poly(q, shade, stroke, sw)
        self.poly([(x, y, z + h) for x, y in poly2], top or light(col, .3), stroke, sw)

    # --- traits, fils, textes ---------------------------------------------------
    def seg(self, a, b, col, w=1.4, cap='round', outline=False, dash=None):
        self.pts += [a, b]
        (x0, y0), (x1, y1) = P(*a), P(*b)
        d = f' stroke-dasharray="{dash}"' if dash else ''
        if outline:
            self.ops.append(f'<line x1="{x0:.2f}" y1="{y0:.2f}" x2="{x1:.2f}" y2="{y1:.2f}" stroke="{OUT}" '
                            f'stroke-width="{w + 1:.2f}" stroke-linecap="{cap}"/>')
        self.ops.append(f'<line x1="{x0:.2f}" y1="{y0:.2f}" x2="{x1:.2f}" y2="{y1:.2f}" stroke="{col}" '
                        f'stroke-width="{w}" stroke-linecap="{cap}"{d}/>')

    def polyline(self, pts3, col, w=1.4, outline=False, dash=None, track=True):
        if track:
            self.pts += list(pts3)
        d = ' L'.join(f'{x:.2f},{y:.2f}' for x, y in (P(*p) for p in pts3))
        da = f' stroke-dasharray="{dash}"' if dash else ''
        if outline:
            self.ops.append(f'<path d="M{d}" fill="none" stroke="{OUT}" stroke-width="{w + 1:.2f}" '
                            f'stroke-linecap="round" stroke-linejoin="round"/>')
        self.ops.append(f'<path d="M{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" '
                        f'stroke-linejoin="round"{da}/>')

    def wire(self, p0, p1, p2, p3, col, w=2.0):
        """Fil souple : courbe de Bézier cubique entre p0 et p3."""
        self.pts += [p0, p3]
        q = [P(*p) for p in (p0, p1, p2, p3)]
        d = (f'M{q[0][0]:.2f},{q[0][1]:.2f} C{q[1][0]:.2f},{q[1][1]:.2f} '
             f'{q[2][0]:.2f},{q[2][1]:.2f} {q[3][0]:.2f},{q[3][1]:.2f}')
        self.ops.append(f'<path d="{d}" fill="none" stroke="{OUT}" stroke-width="{w + 1:.2f}" stroke-linecap="round"/>')
        self.ops.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')

    def text(self, plane, p, txt, size, col='#FFFFFF', anchor='middle', weight='bold', reading='x'):
        """Texte posé sur un plan : 'z' (dessus), 'y' (face gauche) ou 'x' (face droite)."""
        X, Y = P(*p)
        K = globals()['K'] * MAG
        if plane == 'z':
            m = (C * K, S * K, -C * K, S * K) if reading == 'x' else (C * K, -S * K, C * K, S * K)
        elif plane == 'f':  # plan tangent avant d'un cylindre vertical (normale +x+y) : texte droit
            m = (math.sqrt(2) * C * K, 0, 0, K)
        elif plane == 'y':
            m = (C * K, S * K, 0, K)
        else:
            m = (C * K, -S * K, 0, K)
        self.ops.append(
            f'<text transform="matrix({m[0]:.4f} {m[1]:.4f} {m[2]:.4f} {m[3]:.4f} {X:.2f} {Y:.2f})" x="0" y="0" '
            f'font-family="Arial, Helvetica, sans-serif" font-size="{size}" font-weight="{weight}" fill="{col}" '
            f'text-anchor="{anchor}" dominant-baseline="central">{esc(txt)}</text>')

    def raw(self, s):
        self.ops.append(s)

    # --- rendu --------------------------------------------------------------------
    def svg(self):
        body = ''.join(self.ops)
        pts = list(self.pts)
        shadow = ''
        pts2 = [P(*p) for p in pts]
        xs = [p[0] for p in pts2]
        self.overflow = max(abs(min(xs)), abs(max(xs))) > 49.5
        if self.shadow and pts:
            foot = [(x, y, 0) for x, y, z in pts]
            k = self.cast
            while True:  # l'ombre raccourcit jusqu'à tenir dans la largeur de l'image
                cast = [(x + max(z, 0) * .55 * k, y - max(z, 0) * .3 * k, 0) for x, y, z in pts]
                h = hull([P(*p) for p in foot + cast])
                if max(p[0] for p in h) <= 49.5 or k < .05:
                    break
                k *= .85
            shadow = f'<path d="M{fmt(h)} Z" fill="#000000" fill-opacity=".14"/>'
            pts2 += h
        ys = [p[1] for p in pts2]
        cy = -D
        half = max(cy - min(ys), max(ys) - cy) + 2.5
        vb = f'-50 {cy - half:.2f} 100 {2 * half:.2f}'
        defs = f'<defs>{"".join(self.defs)}</defs>' if self.defs else ''
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="200" height="{4 * half:.1f}">'
                f'{defs}{shadow}{body}</svg>')
