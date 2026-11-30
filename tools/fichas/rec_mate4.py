"""Matemática: formatos nuevos (pintar y descubrir, casitas, dominó, dados, máquina, saltos, manos, llevadas, patrones)."""
import re, math
from base import *
from registro import recurso
from comun import *
from rec_mate import MA, P, tiene, mil, ej, casilla
from rec_juegos import FIGURAS, grilla

def numeros(L):
    """Números que aparecen en las actividades de la lección."""
    return [int(n) for a in L.A for n in re.findall(r'\b\d{1,5}\b', a['p'])]
def tope(L):
    ns = numeros(L)
    m = max(ns) if ns else (20 if L.grado == 1 else 100)
    return min(m, 100) if L.grado == 1 else m
def tabla_de(L):
    t = f'{L.texto} {L.nombre}'
    m = re.search(r'tabla del (\d+)', t)
    if m: return int(m.group(1))
    ns = [int(x) for a in L.A for x in re.findall(r'\d+\s*×\s*(\d+)', a['p'])]
    return max(set(ns), key=ns.count) if ns else None
def basico(L): return L.grado <= 3
def sumas(L): return bool(re.search(r'sum|rest|agreg|quit|junt|diez|doble|cuenta|calcul|me llevo|columna', f'{L.texto} {L.titulo}'.lower()))
def contar(L): return bool(re.search(r'cont|número|cantidad|decena|unidad|serie|anterior|mayor|recta|del \d', f'{L.texto} {L.titulo}'.lower()))

@recurso('mate-pintar-cuentas-y-descubrir', MA, (1,), 'pintar-figura', 3)
def pintar_cuentas(L):
    if not sumas(L) or tope(L) > 100: return None
    meta = L.rng.randint(5, 9) if L.grado == 1 else L.rng.randint(8, 15)
    def cuenta(v):
        a = L.rng.randint(1, v - 1); return f'{a}+{v - a}'
    si = [cuenta(meta) for _ in range(12)]; no = [cuenta(v) for v in (meta - 2, meta - 1, meta + 1, meta + 2) for _ in range(3)]
    nom = L.rng.choice(list(FIGURAS))
    h = caja(215, 2, 260, 52, 10) + txt(345, 38, f'DAN {meta}', 27) + f'<g transform="translate(0,62)">{grilla(L, nom, si, no)}</g>'
    return Act('mate-pintar-cuentas-y-descubrir', 'pintar', L.M(f'Pintá las que dan {meta}.'), 'puede ayudarse con los dedos o con tapitas. Al final aparece una figura.', svg(690, 346, h))

@recurso('mate-pintar-numeros-y-descubrir', MA, (1, 2), 'descubrir-numero', 2)
def pintar_numeros(L):
    if not contar(L) and not tiene(L, 'tabla', 'multipl', 'divi', 'par'): return None
    t = tabla_de(L)
    if t and 2 <= t <= 10:
        si = [t * i for i in range(1, 11)]; no = [x for x in range(t + 1, t * 10) if x % t]; cartel = f'TABLA DEL {t}'; orden = f'Pintá la tabla del {t}.'
    else:
        m = max(20, min(tope(L), 9999)); corte = L.rng.randint(m // 3, 2 * m // 3)
        si = L.rng.sample(range(corte + 1, m + 1), min(12, m - corte)); no = L.rng.sample(range(0 if m < 30 else 1, corte), min(12, corte - 1)); cartel = f'MÁS QUE {mil(corte)}'; orden = 'Pintá los más grandes.'
    if len(no) < 4 or len(si) < 4: return None
    nom = L.rng.choice(list(FIGURAS))
    h = caja(195, 2, 300, 52, 10) + txt(345, 38, cartel, 25) + f'<g transform="translate(0,62)">{grilla(L, nom, [mil(x) for x in si], [mil(x) for x in no])}</g>'
    return Act('mate-pintar-numeros-y-descubrir', 'pintar', L.M(orden), 'que lea cada número antes de decidir. Al final aparece una figura.', svg(690, 346, h))

@recurso('mate-casitas-de-numeros', MA, (1, 2), 'componer', 3)
def casitas(L):
    if not basico(L) or not re.search(r'sum|junt|diez|decen|armar|compon|agreg|centen|complet', f'{L.texto} {L.titulo}'.lower()): return None
    m = tope(L)
    if m <= 12: techo, paso = L.rng.randint(5, 10), 1
    elif m <= 100: techo, paso = (10, 1) if tiene(L, 'diez') else (100, 10) if m > 20 else (L.rng.randint(11, 20), 1)
    elif m <= 1000: techo, paso = 1000, 100
    else: techo, paso = 10000, 1000
    h = ''
    for i in range(3):
        x = 14 + i * 228; t = techo - (i * paso if techo <= 20 else 0)
        h += f'<path d="M{x} 84 L{x+102} 6 L{x+204} 84 Z" fill="#eee" stroke="#111" stroke-width="3"/>' + txt(x + 102, 66, mil(t), 30)
        partes = L.rng.sample(range(0, t // paso + 1), 4)
        for k, a in enumerate(partes):
            y = 84 + k * 52; izq = k % 2 == 0
            h += caja(x, y, 102, 52, 0) + caja(x + 102, y, 102, 52, 0)
            h += txt(x + (51 if izq else 153), y + 35, mil(a * paso), 24)
            if k == 0 and i == 0: h += txt(x + 153, y + 35, mil(t - a * paso), 24, True)
    return Act('mate-casitas-de-numeros', 'escribir', L.M('Completá las casitas.'), 'los dos números de cada piso tienen que armar el número del techo.', svg(690, 296, h))

PUNTOS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}
def cara(x, y, s, n): return caja(x, y, s, s, 12) + ''.join(circ(x + s / 2 + dx * s * .26, y + s / 2 + dy * s * .26, s * .075, '#111') for dx, dy in PUNTOS[n])

@recurso('mate-dados', MA, (1,), 'sumar-dados', 2)
def dados(L):
    if not (sumas(L) or contar(L)) or tope(L) > 30: return None
    h = ''
    for i in range(4):
        x, y = 4 + (i % 2) * 346, 4 + (i // 2) * 112; a, b = L.rng.randint(1, 6), L.rng.randint(1, 6)
        h += cara(x, y + 10, 80, a) + txt(x + 100, y + 62, '+', 34) + cara(x + 120, y + 10, 80, b) + txt(x + 220, y + 62, '=', 34) + caja(x + 242, y + 22, 78, 58, 8)
        if i == 0: h += txt(x + 281, y + 62, a + b, 30, True) + ej(x + 281, y + 100)
    return Act('mate-dados', 'escribir', L.M('Sumá los dados.'), 'puede contar los puntos con el dedo.', svg(690, 228, h))

@recurso('mate-domino', MA, (1, 2), 'recortar-domino', 2)
def domino(L):
    if not basico(L): return None
    t = tabla_de(L); pares = []
    if t and tiene(L, 'tabla', 'multipl'):
        pares = [(f'{i}×{t}', i * t) for i in L.rng.sample(range(1, 11), 6)]
    elif sumas(L) and tope(L) <= 100:
        resta = bool(re.search(r'rest|quit', f'{L.texto} {L.titulo}'.lower())) and not re.search(r'sum|junt', L.texto)
        vistos = set()
        while len(pares) < 6:
            if L.grado == 1: a, b = L.rng.randint(2, 9), L.rng.randint(1, 8)
            else: a, b = L.rng.randint(11, 60), L.rng.randint(2, 30)
            if resta: a, b = max(a, b) + 1, min(a, b); r, s = a - b, '−'
            else: r, s = a + b, '+'
            if r not in vistos: vistos.add(r); pares.append((f'{a}{s}{b}', r))
    else: return None
    fichas = [(pares[i - 1][1], pares[i][0]) for i in range(6)]; L.rng.shuffle(fichas)
    h = ''
    for i, (r, c) in enumerate(fichas):
        x, y = 14 + (i % 2) * 346, 4 + (i // 2) * 92
        h += caja(x, y, 316, 84, 8, True) + linea(x + 158, y + 8, x + 158, y + 76, 4) + txt(x + 79, y + 55, mil(r), 32) + txt(x + 237, y + 55, c, 30)
    return Act('mate-domino', 'recortar', L.M('Recortá y uní el dominó.'), 'cada resultado se pone al lado de su cuenta, hasta cerrar la ronda.', svg(690, 280, h))

@recurso('mate-maquina-de-cambiar', MA, (1, 2), 'transformar-numero', 3)
def maquina_cambiar(L):
    if not re.search(r'cambia|sumar (100|10|1)\b|restar (100|10|1)\b|\+ ?10|centena|decena', f'{L.texto} {L.titulo}'.lower()): return None
    if L.grado < 2 or L.grado > 3: return None
    reglas_ = L.alguna(['+1', '+10', '+100'] if tope(L) >= 100 else ['+1', '+10'], 3)
    h = ''
    for i, reg in enumerate(reglas_[:3]):
        y = 4 + i * 112; k = int(reg)
        h += caja(262, y + 14, 150, 76, 14, relleno='#eee') + txt(337, y + 66, reg, 38) + circ(278, y + 98, 8) + circ(396, y + 98, 8)
        base_ = L.rng.sample(range(110, 780), 2) if tope(L) >= 100 else L.rng.sample(range(11, 80), 2)
        for j, n in enumerate(base_):
            yy = y + 8 + j * 50
            h += caja(60, yy, 130, 44, 8) + txt(125, yy + 32, n, 26) + txt(228, yy + 32, '→', 28) + txt(448, yy + 32, '→', 28) + caja(482, yy, 150, 44, 8) + (txt(557, yy + 32, n + k, 26, True) if i == 0 and j == 0 else '')
    return Act('mate-maquina-de-cambiar', 'escribir', L.M('Usá la máquina.'), 'después pregunte qué cifra cambió y cuál quedó igual.', svg(690, len(reglas_[:3]) * 112 + 6, h))

@recurso('mate-encerrar-la-cifra', MA, (1, 2), 'observar-cifra', 3)
def cifra_cambia(L):
    if L.grado < 2 or L.grado > 3 or not re.search(r'cambia|cifra', f'{L.texto} {L.titulo}'.lower()): return None
    h = ''
    for i in range(4):
        y = 4 + i * 62; k = [1, 10, 100, 10][i]; n = L.rng.randint(1, 7) * 100 + L.rng.randint(1, 7) * 10 + L.rng.randint(1, 7)
        for x, v in ((120, n), (400, n + k)):
            h += ''.join(caja(x + j * 54, y, 54, 52, 4) + txt(x + j * 54 + 27, y + 37, d, 30) for j, d in enumerate(str(v)))
        h += txt(340, y + 36, '→', 30)
    return Act('mate-encerrar-la-cifra', 'encerrar', L.M('Encerrá la cifra que cambió.'), 'que compare de a una las cifras y diga cuánto se sumó.', svg(690, 252, h))

@recurso('mate-saltos-en-la-recta', MA, (1, 2), 'saltar', 3)
def saltos_recta(L):
    if not basico(L) or not re.search(r'recta|salt|escala|de (2|5|10) en (2|5|10)', f'{L.texto} {L.titulo}'.lower()): return None
    paso = 10 if tope(L) > 30 else 1
    h = ''
    for k in range(3):
        y = 70 + k * 108; ini = L.rng.randint(0, 3); n = L.rng.randint(3, 5)
        h += txt(20, y - 38, f'DESDE {ini * paso}: {n} SALTOS', 19, False, 700, 'start') + linea(20, y, 670, y, 3)
        for i in range(11):
            x = 35 + i * 62; h += linea(x, y - 8, x, y + 8, 3) + txt(x, y + 30, i * paso, 16)
        h += circ(35 + ini * 62, y, 9, '#111') + caja(570, y - 62, 100, 40, 8) + txt(550, y - 34, '→', 24)
    return Act('mate-saltos-en-la-recta', 'dibujar', L.M('Dibujá los saltos.'), 'cada salto va de una rayita a la siguiente. En el cuadro anota a qué número llegó.', svg(690, 330, h))

@recurso('mate-ubicar-en-la-recta', MA, (1, 2), 'ubicar', 3)
def ubicar_recta(L):
    if not basico(L) or not re.search(r'recta', f'{L.texto} {L.titulo}'.lower()): return None
    m = tope(L); paso = 10 if m > 20 else 1 if m <= 10 else 2
    if m > 100: paso = 100 if m <= 1000 else 1000
    h, vals = '', L.rng.sample(range(1, 10), 4)
    y = 150
    h += linea(10, y, 680, y, 3.5)
    for i in range(11):
        x = 25 + i * 64; h += linea(x, y - 10, x, y + 10, 3) + (txt(x, y + 34, mil(i * paso), 16) if i in (0, 5, 10) else caja(x - 22, y + 18, 44, 28, 4))
    for k, v in enumerate(vals):
        x = 80 + k * 170; h += dibujo_svg('🎈', x - 34, 0, 68) + caja(x - 40, 66, 80, 34, 8) + txt(x, 91, mil(v * paso), 21)
    return Act('mate-ubicar-en-la-recta', 'unir', L.M('Completá y uní.'), 'primero completa los números que faltan en la recta; después une cada globo con su lugar.', svg(690, 200, h))

@recurso('mate-manos-para-contar', MA, (1, 2), 'contar-de-a', 3)
def manos(L):
    t = tabla_de(L)
    if L.grado < 2 or L.grado > 3 or t not in (5, 10): return None
    h = ''
    for i, n in enumerate(L.rng.sample(range(2, 8), 3)):
        y = 4 + i * 92; cant = n if t == 5 else min(n, 6)
        e = '🖐️' if t == 5 else '🙌'
        h += ''.join(dibujo_svg(e, 8 + j * 62, y + 12, 58) for j in range(cant))
        h += caja(446, y + 18, 56, 50, 8) + txt(540, y + 54, f'× {t} =', 24) + caja(576, y + 18, 90, 50, 8) + linea(0, y + 86, 690, y + 86, 1, '#bbb')
    return Act('mate-manos-para-contar', 'escribir', L.M(f'Contá de {t} en {t}.'), f'cada dibujo vale {t}. En el primer cuadro va cuántos dibujos hay y en el segundo el total.', svg(690, 282, h))

@recurso('mate-saltos-de-la-tabla', MA, (1, 2), 'completar-serie', 3)
def saltos_tabla(L):
    t = tabla_de(L)
    if not basico(L) or not t or not tiene(L, 'tabla', 'multipl') or t > 10: return None
    h = ''
    for i in range(10):
        x, y = 12 + (i % 5) * 136, 54 + (i // 5) * 124
        h += f'<ellipse cx="{x+56}" cy="{y+28}" rx="56" ry="32" fill="#fff" stroke="#111" stroke-width="2.5"/>' + (txt(x + 56, y + 39, (i + 1) * t, 28, True) if i < 2 else '') + txt(x + 56, y + 84, f'{i+1}×{t}', 18)
        if i % 5 < 4: h += f'<path d="M{x+76} {y-8} Q{x+124} {y-52} {x+170} {y-8}" fill="none" stroke="#111" stroke-width="2" stroke-dasharray="6 5"/>'
    return Act('mate-saltos-de-la-tabla', 'escribir', L.M(f'Saltá de {t} en {t}.'), 'que complete las piedras en orden y después diga la tabla en voz alta.', svg(690, 268, h))

@recurso('mate-columna-con-llevada', MA, (1, 2), 'resolver-paso-a-paso', 3)
def llevada(L):
    if not basico(L) or L.grado < 2 or not re.search(r'llevo|reagrup|columna|algoritmo', f'{L.texto} {L.titulo} {L.nombre}'.lower() + ' '.join(w.lower() for w, _ in L.glos)): return None
    if re.search(r'rest', L.texto): return None
    cifras = 3 if tope(L) >= 100 else 2
    h = ''
    for k in range(3):
        while True:
            a = L.rng.randint(10 ** (cifras - 1), 5 * 10 ** (cifras - 1)); b = L.rng.randint(10 ** (cifras - 1), 4 * 10 ** (cifras - 1))
            if a % 10 + b % 10 >= 10: break
        x = 14 + k * 232; cols = ['C', 'D', 'U'][-cifras:]; an = 52; x0 = x + 44
        for j, c in enumerate(cols):
            h += txt(x0 + j * an + 26, 24, c, 20) + caja(x0 + j * an + 12, 36, 28, 28, 14, True, 1.6)
            for fila, v in ((0, a), (1, b)):
                h += caja(x0 + j * an, 70 + fila * 54, an, 54, 0) + txt(x0 + j * an + 26, 108 + fila * 54, str(v)[j], 32)
            h += caja(x0 + j * an, 188, an, 58, 0)
        h += txt(x + 18, 164, '+', 36) + linea(x, 183, x0 + cifras * an, 183, 5)
    return Act('mate-columna-con-llevada', 'escribir', L.M('Sumá y anotá la llevada.'), 'empiece por las unidades. Si juntan 10 o más, el 1 va en el circulito de la columna siguiente.', svg(690, 254, h))

@recurso('mate-armar-decenas-para-llevar', MA, (1, 2), 'agrupar', 2)
def agrupar10(L):
    if L.grado != 2 or not re.search(r'llevo|reagrup|decena', f'{L.texto} {L.titulo}'.lower() + ' '.join(w.lower() for w, _ in L.glos)): return None
    h = ''
    for k in range(3):
        n = L.rng.randint(12, 19); y = 4 + k * 100
        h += ''.join(caja(8 + (i % 10) * 36, y + 8 + (i // 10) * 40, 30, 30, 4) for i in range(n))
        h += txt(430, y + 52, 'SON', 18) + caja(458, y + 24, 50, 44, 6) + txt(542, y + 52, 'DIEZ Y', 18) + caja(584, y + 24, 56, 44, 6) + linea(0, y + 94, 690, y + 94, 1, '#bbb')
    return Act('mate-armar-decenas-para-llevar', 'encerrar', L.M('Encerrá 10 y anotá.'), 'cada cuadradito es una unidad: que encierre un grupo de diez y cuente los que sobran.', svg(690, 306, h))

def figura(t, cx, cy, r=24, lleno='#fff'):
    if t == 0: return circ(cx, cy, r, lleno, 3)
    if t == 1: return caja(cx - r, cy - r, 2 * r, 2 * r, 2, g=3, relleno=lleno)
    if t == 2: return f'<path d="M{cx} {cy-r} L{cx+r} {cy+r} L{cx-r} {cy+r} Z" fill="{lleno}" stroke="#111" stroke-width="3"/>'
    return f'<path d="M{cx} {cy-r} L{cx+r} {cy} L{cx} {cy+r} L{cx-r} {cy} Z" fill="{lleno}" stroke="#111" stroke-width="3"/>'

@recurso('mate-seguir-el-patron', MA, (1,), 'patron', 1)
def patron(L):
    h = ''
    for k in range(3):
        y = 40 + k * 76; ciclo = L.rng.sample(range(4), 2 + (k if L.grado == 2 else min(k, 1)))
        for i in range(10):
            x = 36 + i * 69
            if i < 7: h += figura(ciclo[i % len(ciclo)], x, y)
            else: h += caja(x - 29, y - 29, 58, 58, 6, True, 1.6)
    return Act('mate-seguir-el-patron', 'dibujar', L.M('Seguí la serie.'), 'que diga en voz alta cómo se repite antes de dibujar.', svg(690, 232, h))

@recurso('mate-sudoku-de-figuras', MA, (1,), 'logica', 1)
def sudoku(L):
    base_ = [[0, 1, 2, 3], [2, 3, 0, 1], [1, 0, 3, 2], [3, 2, 1, 0]]; per = L.rng.sample(range(4), 4)
    huecos = set(L.rng.sample([(i, j) for i in range(4) for j in range(4)], 5 if L.grado == 1 else 8)); c = 76; ox = 345 - 2 * c; h = ''
    for i in range(4):
        for j in range(4):
            h += caja(ox + j * c, 4 + i * c, c, c, 0, g=1.6)
            if (i, j) not in huecos: h += figura(per[base_[i][j]], ox + j * c + c / 2, 4 + i * c + c / 2, 22)
    for a in (0, 2, 4): h += linea(ox + a * c, 4, ox + a * c, 4 + 4 * c, 6) + linea(ox, 4 + a * c, ox + 4 * c, 4 + a * c, 6)
    return Act('mate-sudoku-de-figuras', 'dibujar', L.M('Completá sin repetir.'), 'en cada fila, columna y cuadrado grande va una sola vez cada figura.', svg(690, 4 * c + 10, h))
