# Piezas para dibujar los pasos de las producciones de Arte (SVG liviano). En el paso 1 todo sale como boceto a lápiz.
import base64, math, random, re
INK, PAPEL, ACC = '#1d1d24', '#f6f3ec', '#e2682f'
W, H = 400, 300
BOCETO = [False]


def _est(f, s, w):
    if BOCETO[0]:
        return 'fill="none" stroke="#5c5c66" stroke-width="1.4"'
    return f'fill="{f}" stroke="{s}" stroke-width="{w}"'


def P(d, f='none', s=INK, w=2):
    return f'<path d="{d}" {_est(f, s, w)} stroke-linejoin="round" stroke-linecap="round"/>'


def R(x, y, a, b, f='none', s=INK, w=2, r=0):
    return f'<rect x="{x:g}" y="{y:g}" width="{a:g}" height="{b:g}" rx="{r}" {_est(f, s, w)}/>'


def C(x, y, r, f='none', s=INK, w=2):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" {_est(f, s, w)}/>'


def E(x, y, a, b, f='none', s=INK, w=2, g=0):
    giro = f' transform="rotate({g} {x} {y})"' if g else ''
    return f'<ellipse cx="{x:g}" cy="{y:g}" rx="{a:g}" ry="{b:g}"{giro} {_est(f, s, w)}/>'


def L(x1, y1, x2, y2, s=INK, w=1.5):
    return P(f'M{x1:.0f} {y1:.0f}L{x2:.0f} {y2:.0f}', 'none', s, w)


def poli(pts, f='none', s=INK, w=2):
    return P('M' + 'L'.join(f'{x:g} {y:g}' for x, y in pts) + 'Z', f, s, w)


def ayuda(s):
    """Guías y muestras de trabajo: se ven en los pasos, pero no en la obra terminada."""
    return f'<!--a-->{s}<!--/a-->'


def guia(d):
    return ayuda(f'<path d="{d}" fill="none" stroke="#7d93b5" stroke-width="1.2" stroke-dasharray="6 5"/>')
def T(x, y, t, n=14, c=INK, b=True, a='middle'):
    peso = ' font-weight="bold"' if b else ''
    return f'<text x="{x}" y="{y}" font-family="sans-serif" font-size="{n}" text-anchor="{a}" fill="{c}"{peso}>{t}</text>'


def clip(nombre, forma, dentro):
    """Recorta 'dentro' con la silueta 'forma' (un path d)."""
    return f'<clipPath id="{nombre}"><path d="{forma}"/></clipPath><g clip-path="url(#{nombre})">{dentro}</g>'


def trama(x0, y0, x1, y1, paso=9, ang=45, s=INK, w=.9):
    cx, cy, r = (x0 + x1) / 2, (y0 + y1) / 2, math.hypot(x1 - x0, y1 - y0) / 2
    a = math.radians(ang); ux, uy, vx, vy = math.cos(a), math.sin(a), -math.sin(a), math.cos(a)
    d, t = '', -r
    while t <= r:
        d += f'M{cx+vx*t-ux*r:.0f} {cy+vy*t-uy*r:.0f}L{cx+vx*t+ux*r:.0f} {cy+vy*t+uy*r:.0f}'
        t += paso
    return f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w}"/>'


def ondas(x0, y0, x1, y1, paso=10, s=INK, w=1.1, largo=16):
    d, y = '', y0
    while y <= y1:
        x = x0
        d += f'M{x} {y:.0f}'
        while x < x1:
            d += f'q{largo/4:g} -4 {largo/2:g} 0t{largo/2:g} 0'
            x += largo
        y += paso
    return f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w}"/>'


def puntos(x0, y0, x1, y1, n, peso=None, s=INK, r=1.1, semilla=1):
    """Puntos como un solo path (liviano). peso(x,y) de 0 a 1 = qué tan concentrados."""
    az = random.Random(semilla); d = ''; c = 0; vueltas = 0
    while c < n and vueltas < n * 40:
        vueltas += 1
        x, y = az.uniform(x0, x1), az.uniform(y0, y1)
        if peso and az.random() > peso(x, y):
            continue
        d += f'M{x:.0f} {y:.0f}h.1'; c += 1
    return f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{r*2}" stroke-linecap="round"/>'


def lienzo(capas, hasta, fondo=PAPEL):
    """capas: lista de funciones sin argumentos, una por paso. El paso 1 sale como boceto."""
    if hasta == 1 and not getattr(capas[0], 'a_color', False):
        BOCETO[0] = True
        cuerpo = capas[0]()
        BOCETO[0] = False
    else:
        cuerpo = ''.join(c() for c in capas[:hasta])
    if hasta == len(capas):
        cuerpo = re.sub(r'<!--a-->.*?<!--/a-->', '', cuerpo, flags=re.S)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="800" height="600">'
           f'<rect width="{W}" height="{H}" fill="{fondo}"/>{cuerpo}'
           f'<rect x="1" y="1" width="{W-2}" height="{H-2}" fill="none" stroke="#555" stroke-width="2"/></svg>')
    return 'data:image/svg+xml;base64,' + base64.b64encode(svg.encode()).decode()
