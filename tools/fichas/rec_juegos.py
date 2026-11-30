"""Ejercicios con formato de juego en papel. Sirven en todas las materias y se arman con las palabras y consignas de cada lección."""
import re, math
from base import *
from registro import recurso
from comun import *
import letras

TODAS = 'todas'
def corta_op(L, o, n=16): return len(plano_txt(o)) <= (n if L.ciclo == 1 else 26)

@recurso('juego-mensaje-secreto', TODAS, (1, 2), 'descifrar', 2)
def mensaje(L):
    ps = vocab(L, 8 if L.ciclo == 1 else 11)
    if not ps: return None
    n = 1 if L.grado == 1 else min(3, len(ps))
    sel = L.alguna(ps, n)
    letras_ = sorted({c for p in sel for c in p})
    if len(letras_) > 16: sel = sel[:2]; letras_ = sorted({c for p in sel for c in p})
    cod = dict(zip(letras_, L.rng.sample(range(1, 21), len(letras_))))
    h, an = '', min(56, 660 / len(letras_))
    ox = (690 - an * len(letras_)) / 2
    for i, c in enumerate(sorted(letras_, key=lambda c: cod[c])):
        x = ox + i * an; h += caja(x + 2, 4, an - 4, 38, 4) + txt(x + an / 2, 31, cod[c], 19) + caja(x + 2, 42, an - 4, 40, 4, relleno='#eee') + txt(x + an / 2, 71, c, 24)
    y = 104
    for k, p in enumerate(sel):
        a = min(62, 600 / len(p)); x0 = (690 - a * len(p)) / 2
        for i, c in enumerate(p):
            h += caja(x0 + i * a + 3, y, a - 6, 54, 6) + txt(x0 + i * a + a / 2, y + 76, cod[c], 19)
        if k == 0: h += txt(x0 + a / 2, y + 38, p[0], 28, True) + txt(x0 - 44, y + 32, 'EJEMPLO', 11, True, 400)
        y += 98
    return Act('juego-mensaje-secreto', 'escribir', L.M('Descubrí la palabra.'), 'cada número es una letra: que mire el número y busque la letra arriba.', svg(690, y - 6, h))

FIGURAS = {
 'CORAZÓN': ['.XX.XX.', 'XXXXXXX', 'XXXXXXX', '.XXXXX.', '..XXX..', '...X...'],
 'ESTRELLA': ['...X...', '..XXX..', 'XXXXXXX', '.XXXXX.', '.XX.XX.', 'X.....X'],
 'CASA': ['...X...', '..XXX..', '.XXXXX.', 'XXXXXXX', '.XX.XX.', '.XX.XX.'],
 'ÁRBOL': ['..XXX..', '.XXXXX.', 'XXXXXXX', '.XXXXX.', '...X...', '..XXX..'],
 'FLECHA': ['...X...', '...XX..', 'XXXXXX.', 'XXXXXXX', 'XXXXXX.', '...XX..'],
 'CARITA': ['.XXXXX.', 'XX.X.XX', 'XXXXXXX', 'X.XXX.X', 'XX...XX', '.XXXXX.'],
}
def grilla(L, nombre, si, no):
    f = FIGURAS[nombre]; c = 74; ch = 46; ox = (690 - 7 * c) / 2; h = ''
    for y, fila in enumerate(f):
        for x, ch_ in enumerate(fila):
            v = L.rng.choice(si if ch_ == 'X' else no)
            h += caja(ox + x * c, 4 + y * ch, c, ch, 0, g=1.8) + texto_fit(ox + x * c + c / 2, 4 + y * ch + 31, str(v), c - 10, 23)
    return h

@recurso('juego-pintar-y-descubrir', TODAS, (1, 2), 'pintar', 2)
def descubrir(L):
    if L.materia == 'matematica': return None       # matemática tiene su versión con cuentas
    ps = vocab(L, 8)
    if not ps: return None
    w = L.rng.choice(ps); nom = L.rng.choice(list(FIGURAS)); ini = w[0]
    otras = [c for c in 'ABCDEFGHIJLMNOPRSTUV' if c != ini]
    no = L.rng.sample(otras, 5)
    h = caja(225, 2, 240, 52, 10) + txt(345, 38, f'{ini}', 34)
    h += f'<g transform="translate(0,62)">{grilla(L, nom, [ini], no)}</g>'
    e = dibujo_de(w)
    return Act('juego-pintar-y-descubrir', 'pintar', L.M('Pintá esta letra y descubrí.'), f'es la letra con la que empieza «{w.lower()}». Al terminar aparece una figura.', svg(690, 346, h))

@recurso('juego-letras-gigantes', TODAS, (1,), 'pintar', 2)
def gigantes(L):
    ps = vocab(L, 7)
    if not ps: return None
    w = L.rng.choice(ps); paso = min(104, 660 / len(w)); esc_ = paso / 80
    x0 = (690 - paso * len(w)) / 2 + paso * .12
    h = hueca(w, x0, 22, esc_, paso)
    y = 22 + 100 * esc_ + 22
    h += caja(105, y, 480, 170, 16, True)
    return Act('juego-letras-gigantes', 'pintar', L.M('Pintá y dibujá.'), f'dice «{w.lower()}». Que pinte las letras y dibuje lo que quiere decir.', svg(690, y + 176, h))

@recurso('juego-rompecabezas-de-palabra', TODAS, (1, 2), 'recortar', 2)
def rompecabezas(L):
    ps = vocab(L, 8, 4)
    if not ps: return None
    sel = L.alguna(ps, 2 if L.grado == 1 else 3)
    h, y, sueltas = '', 4, []
    for p in sel:
        a = min(66, 640 / len(p)); x0 = (690 - a * len(p)) / 2
        h += texto_fit(345, y + 20, p, 500, 24) if L.grado == 1 else txt(345, y + 20, 'Empieza con ' + p[0], 15, False, 400)
        for i in range(len(p)): h += caja(x0 + i * a, y + 30, a, 60, 0)
        y += 108; sueltas.append(desordenar(L, p))
    h += linea(0, y + 4, 690, y + 4, 2, '#111', 'stroke-dasharray="8 7"')
    y += 18
    for m in sueltas:
        a = min(66, 640 / len(m)); x0 = (690 - a * len(m)) / 2
        for i, c in enumerate(m): h += caja(x0 + i * a, y, a, 56, 0, True, 1.8) + txt(x0 + i * a + a / 2, y + 39, c, 28)
        y += 64
    ej = 'que arme cada palabra igual al modelo.' if L.grado == 1 else 'palabras: ' + ', '.join(p.lower() for p in sel) + '. Díctelas sin mostrar.'
    return Act('juego-rompecabezas-de-palabra', 'recortar', L.M('Recortá y armá.'), 'imprima a una sola cara; ' + ej, svg(690, y, h))

@recurso('juego-escalera-de-palabra', TODAS, (1,), 'trazar', 2)
def escalera(L):
    ps = vocab(L, 6)
    if not ps: return None
    w = L.rng.choice(ps); a = 62; x0 = (690 - a * len(w)) / 2; h = ''
    for fila in range(len(w)):
        y = 4 + fila * 62
        for i in range(fila + 1):
            h += caja(x0 + i * a, y, a, 56, 4)
            if fila == 0 or fila == len(w) - 1 and False: pass
            h += letras.glifo(w[i], x0 + i * a + 18, y + 7, .42, False, punto=False)
    return Act('juego-escalera-de-palabra', 'escribir', L.M('Repasá la escalera.'), f'la palabra es «{w.lower()}». Que diga los sonidos a medida que agrega letras.', svg(690, len(w) * 62 + 6, h))

@recurso('juego-intruso', TODAS, (1, 2), 'tachar', 2)
def intruso(L):
    filas = []
    for a in L.acts('classify'):
        o = a['o']; m = a['r'].get('categorias', {}); cats = o.get('categorias', [])
        for c in cats:
            si = [e for e in o['elementos'] if m.get(e) == c]; no = [e for e in o['elementos'] if m.get(e) != c]
            if len(si) >= 3 and no and all(corta_op(L, x, 14) for x in si + no):
                f = L.alguna(si, 3) + L.alguna(no, 1); L.rng.shuffle(f); filas.append((f, plano_txt(c).lower()))
    if len(filas) < 2: return None
    filas = L.alguna(filas, 3)
    h = ''.join('<div class="preg"><div>' + ''.join(f'<span class="globo"><b>{esc(L.M(plano_txt(x)))}</b></span>' for x in f) + '</div></div>' for f, _ in filas)
    return Act('juego-intruso', 'tachar', L.M('Tachá el que no va.'), 'en cada fila, tres van juntos: ' + '; '.join(f'fila {i+1}: «{c}»' for i, (_, c) in enumerate(filas)) + '. Que explique por qué el otro no va.', f'<div class="envuelve">{h}</div>')

@recurso('juego-camino-correcto', TODAS, (1, 2), 'seguir', 2)
def camino(L):
    qs = [a for a in L.acts('multiple_choice') if correcta(a) and 2 <= len(a['o']) <= 3 and len(plano_txt(a['p'])) <= (44 if L.ciclo == 1 else 90) and all(corta_op(L, o) for o in a['o'])]
    if L.grado == 1: qs = [a for a in qs if all(len(plano_txt(o).split()) == 1 for o in a['o'])]
    if not qs: return None
    a = L.rng.choice(qs); ops = desordenar(L, a['o']); n = len(ops); ys = [50 + i * (200 / (n - 1)) for i in range(n)]
    salidas = desordenar(L, range(n)) if n > 1 else [0]
    h = ''
    for i, o in enumerate(ops):
        y0, y1 = ys[i], ys[salidas[i]]
        h += circ(40, y0, 9, '#111')
        h += caja(54, y0 - 27, 190, 54, 12) + texto_fit(149, y0 + 7, L.M(plano_txt(o)), 176, 20)
        h += f'<path d="M244 {y0} C 400 {y0} 380 {y1} 600 {y1}" fill="none" stroke="#111" stroke-width="3"/>'
        if o == correcta(a): h += dibujo_svg('⭐', 606, y1 - 30, 60)
        else: h += circ(636, y1, 22)
    cab = f'<p class="pregunta grande">{esc(L.M(plano_txt(a["p"])))}</p>'
    return Act('juego-camino-correcto', 'pintar', L.M('Elegí y seguí el camino.'), 'lea la pregunta. Que pinte la respuesta y siga la línea: si llega a la estrella, acertó.', cab + svg(690, 290, h))

def icono_para(L, w):
    return dibujo_de(w)

@recurso('juego-dado', TODAS, (1, 2), 'jugar', 2)
def dado(L):
    ps = vocab(L, 10)
    if len(ps) < 3: return None
    ps = L.alguna(ps, 6)
    acciones = ['DIBUJÁ', 'ACTUÁ', 'NOMBRÁ', 'CONTÁ', 'ESCRIBÍ', 'ELEGÍ'] if L.grado > 1 else ['DIBUJÁ', 'ACTUÁ', 'NOMBRÁ', 'APLAUDÍ', 'COPIÁ', 'MOSTRÁ']
    caras = [(acciones[i], ps[i % len(ps)]) for i in range(6)]
    s = 150; pos = [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)]; ox = 45; h = ''
    for (cx, cy), (ac, w) in zip(pos, caras):
        x, y = ox + cx * s, 20 + cy * s
        h += caja(x, y, s, s, 0, g=2) + txt(x + s / 2, y + 55, ac, 22) + texto_fit(x + s / 2, y + 100, w, s - 14, 24)
    for x, y, w_, h_ in ((ox + s, 4, s, 16), (ox + s, 20 + 3 * s, s, 16), (ox, 20 + s - 16, s, 16), (ox, 20 + 2 * s, s, 16), (ox + 2 * s, 20 + s - 16, s, 16), (ox + 2 * s, 20 + 2 * s, s, 16), (ox + 4 * s, 20 + s, 16, s)):
        h += caja(x, y, w_, h_, 0, True, 1.4)
    return Act('juego-dado', 'recortar', L.M('Armá el dado y jugá.'), 'recorten por el borde, doblen y peguen las pestañas. Tiren por turnos y hagan lo que sale.', svg(690, 3 * s + 40, h))

@recurso('juego-ruleta', TODAS, (1, 2), 'jugar', 2)
def ruleta(L):
    ps = vocab(L, 9)
    if len(ps) < 3: return None
    ps = L.alguna(ps, 6); sec = ps if len(ps) >= 4 else ps * 2
    cx, cy, R = 180, 160, 150; n = len(sec); h = circ(cx, cy, R)
    for i, w in enumerate(sec):
        a = 2 * math.pi * i / n; h += linea(cx, cy, cx + R * math.cos(a), cy + R * math.sin(a), 2)
        b = a + math.pi / n; deg = math.degrees(b); tx, ty = cx + R * .62 * math.cos(b), cy + R * .62 * math.sin(b)
        if 90 < deg < 270: deg -= 180
        h += f'<g transform="rotate({deg:.0f} {tx:.1f} {ty:.1f})">{texto_fit(tx, ty + 6, w, 90, 18)}</g>'
    h += circ(cx, cy, 8, '#111')
    for i in range(3):
        y = 8 + i * 104; h += caja(370, y, 316, 96, 12, True) + txt(392, y + 28, str(i + 1), 18)
    return Act('juego-ruleta', 'dibujar', L.M('Girá y dibujá.'), 'apoyen un clip en el centro, sujétenlo con el lápiz y háganlo girar. Dibuja lo que sale.', svg(690, 324, h))

@recurso('juego-tarjetas-de-mimica', TODAS, (1, 2), 'actuar', 1)
def mimica(L):
    ps = vocab(L, 10)
    if len(ps) < 2: return None
    ps = L.alguna(ps, 6)
    h = ''
    for i in range(6):
        x, y = 4 + (i % 3) * 229, 4 + (i // 3) * 142
        h += caja(x, y, 223, 136, 0, True, 1.8)
        if i < len(ps): h += texto_fit(x + 111, y + 76, ps[i], 190, 26)
        else: h += renglon(x + 24, y + 96, x + 199)
    return Act('juego-tarjetas-de-mimica', 'recortar', L.M('Recortá, actuá y adiviná.'), 'cada uno saca una tarjeta y la actúa sin hablar. Las vacías las completa con otra palabra del tema.', svg(690, 290, h))

@recurso('juego-bingo-de-letras', TODAS, (1,), 'jugar', 1)
def bingo(L):
    ps = vocab(L, 8)
    if not ps: return None
    banco = list(dict.fromkeys(''.join(ps)))
    for c in 'AEIOUMPSLTN':
        if len(banco) >= 10: break
        if c not in banco: banco.append(c)
    banco = L.alguna(banco, 10)
    h = ''.join(caja(24 + i * 65, 4, 58, 52, 8) + txt(53 + i * 65, 40, c, 28) for i, c in enumerate(banco))
    for k in range(2):
        ox = 40 + k * 340
        for i in range(6): h += caja(ox + (i % 3) * 90, 80 + (i // 3) * 82, 90, 82, 0)
    return Act('juego-bingo-de-letras', 'escribir', L.M('Armá tu cartón.'), 'cada jugador copia 6 letras de arriba. Un adulto las canta salteadas: gana el que tacha todo.', svg(690, 248, h))

@recurso('juego-historieta', ['lengua', 'sociales', 'naturales', 'ciudadana', 'tecnologia', 'ingles'], (1, 2), 'crear', 2)
def historieta(L):
    if not re.search(r'cuento|fábula|historia|primero|orden|pasos|antes|proceso|recorrido|final|escena|conflicto|acuerdo|poema', L.texto + ' ' + L.nombre.lower()): return None
    h = ''
    for i, t in enumerate(['PRIMERO', 'DESPUÉS', 'AL FINAL']):
        x = 4 + i * 231; h += caja(x, 4, 222, 268, 10) + txt(x + 111, 34, t, 19) + linea(x, 48, x + 222, 48, 2)
        if L.grado > 1: h += renglon(x + 14, 232, x + 208) + renglon(x + 14, 260, x + 208)
    return Act('juego-historieta', 'dibujar', L.M('Dibujá la historia.'), 'primero que la cuente en voz alta y después la dibuje en tres momentos.', svg(690, 276, h))

def crucigrama_grilla(L, palabras):
    ps = sorted(palabras, key=len, reverse=True); celdas = {}; puestas = []
    def cabe(w, x, y, dx, dy):
        cruces = 0
        if celdas.get((x - dx, y - dy)) or celdas.get((x + dx * len(w), y + dy * len(w))): return -1
        for i, c in enumerate(w):
            p = (x + dx * i, y + dy * i)
            if p in celdas:
                if celdas[p] != c: return -1
                cruces += 1
            elif celdas.get((p[0] + dy, p[1] + dx)) or celdas.get((p[0] - dy, p[1] - dx)): return -1
        return cruces
    def poner(w, x, y, dx, dy):
        for i, c in enumerate(w): celdas[(x + dx * i, y + dy * i)] = c
        puestas.append((w, x, y, dx, dy))
    poner(ps[0], 0, 0, 1, 0)
    for w in ps[1:]:
        mejor = None
        for (px, py), c in list(celdas.items()):
            for i, d in enumerate(w):
                if d != c: continue
                for dx, dy in ((1, 0), (0, 1)):
                    x, y = px - dx * i, py - dy * i
                    if cabe(w, x, y, dx, dy) == 1:
                        xs = [p[0] for p in celdas] + [x, x + dx * (len(w) - 1)]; ys = [p[1] for p in celdas] + [y, y + dy * (len(w) - 1)]
                        tam = (max(xs) - min(xs) + 1, max(ys) - min(ys) + 1)
                        if tam[0] <= 16 and tam[1] <= 13 and (mejor is None or tam[0] * tam[1] < mejor[0]): mejor = (tam[0] * tam[1], x, y, dx, dy)
        if mejor: poner(w, *mejor[1:])
    return celdas, puestas

@recurso('juego-crucigrama', TODAS, (2,), 'completar-cruzado', 2)
def crucigrama(L):
    defs = {}
    for w, s in L.glos:
        p = w.strip().upper()
        if p.isalpha() and 3 <= len(p) <= 12: defs[p] = plano_txt(s)
    if len(defs) < 3: return None
    celdas, puestas = crucigrama_grilla(L, list(defs))
    if len(puestas) < 3: return None
    mx = min(x for x, y in celdas); my = min(y for x, y in celdas); W = max(x for x, y in celdas) - mx + 1; H = max(y for x, y in celdas) - my + 1
    c = min(40, 660 / W); ox = (690 - W * c) / 2; h = ''
    for (x, y) in celdas: h += caja(ox + (x - mx) * c, 4 + (y - my) * c, c, c, 0, g=1.8)
    pistas = ''
    for n, (w, x, y, dx, dy) in enumerate(sorted(puestas, key=lambda p: (p[2], p[1])), 1):
        h += txt(ox + (x - mx) * c + 8, 4 + (y - my) * c + 12, n, 11, False, 700)
        pistas += f'<p class="pista2"><b>{n}</b> {"→" if dx else "↓"} {esc(defs[w])}</p>'
    return Act('juego-crucigrama', 'escribir', 'Completá el crucigrama.', 'la flecha indica hacia dónde se escribe. Palabras: ' + ', '.join(p[0].lower() for p in puestas) + '.', svg(690, H * c + 10, h) + pistas)

@recurso('juego-crucigrama-corto', TODAS, (1,), 'completar-cruzado', 1)
def crucigrama_corto(L):
    if L.grado == 1: return None
    ps = [p for p in vocab(L, 9) if dibujo_de(p)]
    if len(ps) < 3: return None
    celdas, puestas = crucigrama_grilla(L, ps[:5])
    if len(puestas) < 3: return None
    mx = min(x for x, y in celdas); my = min(y for x, y in celdas); W = max(x for x, y in celdas) - mx + 1; H = max(y for x, y in celdas) - my + 1
    c = min(46, 660 / W); ox = (690 - W * c) / 2; h = ''.join(caja(ox + (x - mx) * c, 4 + (y - my) * c, c, c, 0, g=1.8) for x, y in celdas)
    y = H * c + 20
    for n, (w, x, yy, dx, dy) in enumerate(puestas, 1):
        h += txt(ox + (x - mx) * c + 9, 4 + (yy - my) * c + 13, n, 12) + txt(20 + (n - 1) * 135, y + 34, n, 18) + dibujo_svg(dibujo_de(w), 34 + (n - 1) * 135, y, 58)
    return Act('juego-crucigrama-corto', 'escribir', L.M('Completá el crucigrama.'), 'que nombre cada dibujo antes de escribir.', svg(690, y + 66, h))

@recurso('juego-adivina-sin-decir', TODAS, (2,), 'explicar', 2)
def tabu(L):
    if L.grado <= 2: return None
    cartas = []
    for w, s in L.glos:
        claves = [p for p in re.findall(r'[A-Za-zÁÉÍÓÚÑáéíóúñ]{5,}', plano_txt(s))][:2]
        if claves: cartas.append((w.upper(), claves))
    if len(cartas) < 2: return None
    cartas = L.alguna(cartas, 6); h = ''
    for i in range(6):
        x, y = 4 + (i % 3) * 229, 4 + (i // 3) * 152
        h += caja(x, y, 223, 146, 0, True, 1.8)
        if i < len(cartas):
            w, cl = cartas[i]
            h += texto_fit(x + 111, y + 40, w, 200, 21) + linea(x + 20, y + 56, x + 203, y + 56, 1.5) + txt(x + 111, y + 80, 'Sin decir:', 12, True, 400)
            h += ''.join(txt(x + 111, y + 106 + j * 24, c.lower(), 16, False, 400) for j, c in enumerate(cl))
        else:
            h += renglon(x + 24, y + 44, x + 199) + txt(x + 111, y + 80, 'Sin decir:', 12, True, 400) + renglon(x + 40, y + 108, x + 183) + renglon(x + 40, y + 132, x + 183)
    return Act('juego-adivina-sin-decir', 'recortar', 'Jugá a explicar sin decir.', 'se explica la palabra sin usar las prohibidas. Las tarjetas vacías las inventa el chico.', svg(690, 308, h))

@recurso('juego-acrostico', TODAS, (2,), 'inventar', 1)
def acrostico(L):
    ps = vocab(L, 9, 4)
    if not ps: return None
    w = L.rng.choice(ps); h = ''
    for i, c in enumerate(w):
        y = 4 + i * 44; h += caja(40, y, 42, 40, 4) + txt(61, y + 29, c, 24) + renglon(92, y + 34, 650)
    pide = 'Escribí una palabra con cada letra.' if L.grado == 2 else 'Armá un acróstico del tema.'
    return Act('juego-acrostico', 'escribir', pide, 'cada renglón empieza con la letra del cuadrito y habla del tema.', svg(690, len(w) * 44 + 8, h))

@recurso('juego-las-tres-claves', TODAS, (2,), 'jerarquizar', 1)
def podio(L):
    if L.grado <= 2: return None
    h = ''
    for i, (alto, y) in enumerate([(120, 150), (170, 100), (90, 180)]):
        n = (2, 1, 3)[i]; x = 20 + i * 220
        h += caja(x, 4, 210, y - 12, 10, True) + caja(x, y, 210, alto, 4) + txt(x + 105, y + 50, n, 40)
    return Act('juego-las-tres-claves', 'escribir', 'Armá el podio de ideas.', 'elige las 3 ideas más importantes de la lección, las ordena y explica por qué puso esa primera.', svg(690, 272, h) + '<p class="pregunta">La primera es la más importante porque…</p><div class="renglon" style="height:9mm"></div><div class="renglon" style="height:9mm"></div>')

@recurso('juego-noticia', ['sociales', 'naturales', 'ciudadana', 'tecnologia', 'lengua'], (2,), 'producir', 1)
def noticia(L):
    if L.grado <= 2: return None
    h = caja(4, 4, 682, 340, 6) + txt(345, 36, 'EL DIARIO DE LA CLASE', 22) + linea(4, 50, 686, 50, 3) + txt(20, 76, 'Título:', 14, False, 700, 'start') + renglon(80, 80, 670)
    h += caja(20, 96, 300, 170, 4, True) + txt(170, 286, 'Foto (dibujo) y epígrafe', 11, True, 400) + renglon(20, 316, 320)
    for i, t in enumerate(['¿Qué?', '¿Quién?', '¿Dónde?', '¿Por qué?']):
        y = 100 + i * 62; h += txt(340, y + 12, t, 14, False, 700, 'start') + renglon(340, y + 34, 670) + renglon(340, y + 56, 670)
    return Act('juego-noticia', 'escribir', 'Escribí la noticia del tema.', f'la noticia trata sobre el tema de la lección: {plano_txt(L.nombre).lower()}.', svg(690, 350, h))

@recurso('juego-antes-y-ahora-se', TODAS, (2,), 'reflexionar', 1)
def sabia(L):
    if L.grado <= 2: return None
    h = ''
    for i, t in enumerate(['Antes pensaba…', 'Ahora sé…', 'Me queda la duda…']):
        x = 4 + i * 231; h += caja(x, 4, 222, 220, 10) + txt(x + 111, 32, t, 15)
        h += ''.join(renglon(x + 14, 72 + j * 34, x + 208) for j in range(5))
    return Act('juego-antes-y-ahora-se', 'escribir', 'Completá lo que cambió.', 'en cada columna una idea propia sobre el tema.', svg(690, 228, h))

@recurso('juego-preguntas-para-otro', TODAS, (2,), 'preguntar', 1)
def examen_para_otro(L):
    if L.grado <= 2 or not L.glos: return None
    ws = ', '.join(w.lower() for w, _ in L.glos[:3])
    h = ''.join(f'<p class="pregunta"><b>Pregunta {i}</b></p><div class="renglon" style="height:8mm"></div><p class="pregunta">Respuesta correcta</p><div class="renglon" style="height:8mm"></div>' for i in (1, 2, 3))
    return Act('juego-preguntas-para-otro', 'escribir', 'Prepará un desafío para otro.', f'inventa 3 preguntas sobre el tema (puede usar: {ws}) y se las toma a alguien de la casa.', h)
