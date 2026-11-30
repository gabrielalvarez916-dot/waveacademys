"""Piezas comunes de las fichas imprimibles (todas las materias y los dos ciclos)."""
import os, re, html
AQUI = os.path.dirname(os.path.abspath(__file__))
DIBUJOS = os.environ.get('FICHAS_DIBUJOS') or os.path.join(AQUI, 'dibujos')
usados = set()
esc = html.escape

def archivo(e):
    cps = [f'{ord(c):04X}' for c in e]
    for n in ('-'.join(cps), '-'.join(c for c in cps if c != 'FE0F')):
        ruta = os.path.join(DIBUJOS, n + '.svg')
        if os.path.exists(ruta):
            usados.add(n + '.svg'); return ruta

def img(e, mm=14, extra=''):
    a = archivo(e)
    if not a: raise ValueError('falta el dibujo ' + e)
    return f'<img src="file://{a}" style="width:{mm}mm;height:{mm}mm;{extra}">'

def svg(w, h, cuerpo, ancho='100%'):
    return f'<svg viewBox="0 0 {w} {h}" style="width:{ancho};display:block;margin:0 auto">{cuerpo}</svg>'

def txt(x, y, s, t=24, gris=False, peso=700, ancla='middle'):
    return f'<text x="{x}" y="{y}" font-size="{t}" font-weight="{peso}" text-anchor="{ancla}" fill="{"#777" if gris else "#111"}">{esc(str(s))}</text>'

def rect(x, y, w, h, r=6, relleno='#fff', grosor=2.5, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{relleno}" stroke="#111" stroke-width="{grosor}" {extra}/>'

def circ(x, y, r, relleno='#fff', grosor=2.5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{relleno}" stroke="#111" stroke-width="{grosor}"/>'

def linea(x1, y1, x2, y2, g=2.5, c='#111', extra=''):
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{c}" stroke-width="{g}" fill="none" stroke-linecap="round" {extra}/>'

def dibujo_svg(e, x, y, t):
    a = archivo(e)
    if not a: raise ValueError('falta el dibujo ' + e)
    return f'<image href="file://{a}" x="{x}" y="{y}" width="{t}" height="{t}"/>'

# Cifras de un solo trazo (caja 60x100) para repasar
CIFRAS = {
 '0': ('M30 8 C13 8 7 28 7 50 C7 72 13 92 30 92 C47 92 53 72 53 50 C53 28 47 8 30 8', (30, 8)),
 '1': ('M14 28 L34 8 V92', (14, 28)),
 '2': ('M11 28 C13 2 51 2 50 28 C50 46 30 62 9 92 H53', (11, 28)),
 '3': ('M12 18 C22 2 50 6 49 28 C49 42 38 49 24 49 C40 49 52 58 51 71 C50 95 20 98 9 82', (12, 18)),
 '4': ('M38 8 L7 66 H55 M42 40 V92', (38, 8)),
 '5': ('M49 8 H15 L12 46 C24 37 52 38 52 66 C52 94 22 100 8 82', (49, 8)),
 '6': ('M45 10 C22 18 8 42 8 66 C8 100 52 100 52 68 C52 42 20 40 9 62', (45, 10)),
 '7': ('M8 8 H52 L22 92', (8, 8)),
 '8': ('M30 48 C8 42 10 8 30 8 C50 8 52 42 30 48 C4 54 6 92 30 92 C54 92 56 54 30 48', (30, 48)),
 '9': ('M51 34 C48 62 8 60 8 32 C8 0 52 0 51 34 C51 62 42 82 18 92', (51, 34)),
}

def trazo_cifra(c, x, y, escala, modelo=False):
    d, (ix, iy) = CIFRAS[c]
    cl = 'modelo' if modelo else 'punteada'
    return f'<g transform="translate({x},{y}) scale({escala})"><path d="{d}" class="{cl}"/>' + ('' if modelo else f'<circle cx="{ix}" cy="{iy}" r="5"/>') + '</g>'

ICONOS = {'escribir': '✏️', 'pintar': '🖍️', 'encerrar': '⭕', 'unir': '✏️', 'recortar': '✂️', 'dibujar': '✏️', 'tachar': '❌'}

class Act:
    """Una actividad: recurso del banco, ícono, orden corta, nota para el adulto y dibujo."""
    def __init__(s, recurso, verbo, orden, adulto, cuerpo, respuestas=None):
        s.recurso, s.verbo, s.orden, s.adulto, s.cuerpo, s.respuestas = recurso, verbo, orden, adulto, cuerpo, respuestas
        s.items = set()          # ejercicios de la lección que usa
    def html(s, n):
        return (f'<section data-r="{s.recurso}"><div class="con"><b class="n">{n}</b>{img(ICONOS[s.verbo], 10)}<h2>{esc(s.orden)}</h2></div>'
                f'<small class="ad">Para quien acompaña: {esc(s.adulto)}</small>{s.cuerpo}</section>')

def cabecera(materia, mision, nombre, leccion, titulo):
    return (f'<header><div><small>{esc(materia)} · Misión {mision}: {esc(nombre)} · Lección {leccion}</small><h1>{esc(titulo)}</h1></div>'
            '<div>NOMBRE: <span></span></div></header>')
