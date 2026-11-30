"""Matemática: valor posicional, dinero y operaciones."""
from base import *
from registro import recurso
from rec_mate import *

def bloques(x, y, c, d, u):
    h = ''
    for k in range(c):
        px = x + k * 56
        h += rect(px, y, 50, 50, 0, '#fff', 2) + ''.join(linea(px + i*5, y, px + i*5, y + 50, .7) + linea(px, y + i*5, px + 50, y + i*5, .7) for i in range(1, 10))
    x += c * 56 + (14 if c else 0)
    for k in range(d):
        px = x + k * 13; h += rect(px, y, 8, 50, 0, '#fff', 1.5) + ''.join(linea(px, y + i*5, px + 8, y + i*5, .7) for i in range(1, 10))
    x += d * 13 + 14
    for k in range(u): h += rect(x + (k % 3) * 13, y + 38 - (k // 3) * 13, 10, 10, 0, '#fff', 1.5)
    return h

@recurso('bloques-y-numero', MA, (1, 2), 'escribir', 3)
def base10(L):
    if not P(L, 'decenas', 'decena', 'centenas', 'valor'): return None
    h = ''
    for i in range(3):
        c = 0 if L.grado == 1 else L.rng.randint(1, 4); d = 1 if P(L, 'decena') else L.rng.randint(1, 7); u = L.rng.randint(0, 9); y = i * 76
        h += rect(4, y + 4, 500, 66) + bloques(16, y + 12, c, d, u)
        cols = (['C'] if c else []) + ['D', 'U']; vals = ([c] if c else []) + [d, u]
        for k, (n, v) in enumerate(zip(cols, vals)):
            x = 520 + k * 56; h += (txt(x + 25, y + 18, n, 15)) + casilla(x, y + 22, 50, 46, v if i == 0 else '')
        if i == 0: h += ej(460, y + 22)
    return Act('bloques-y-numero', 'escribir', L.M('Contá y anotá.'), 'barra = 10; cubito = 1' + ('' if L.grado == 1 else '; placa = 100') + '.', svg(690, 236, h))

@recurso('dibujar-en-bloques', MA, (1, 2), 'dibujar', 2)
def dibujar_bloques(L):
    if not P(L, 'decenas', 'decena', 'centenas'): return None
    ns = distintos(L, 11, 49, 3) if L.grado == 1 else distintos(L, 110, 399, 3); h = ''
    for i, n in enumerate(ns):
        x = i * 232; h += rect(x + 4, 4, 218, 180) + txt(x + 113, 38, n, 30) + linea(x + 14, 52, x + 212, 52)
    return Act('dibujar-en-bloques', 'dibujar', L.M('Dibujalo con barras.'), 'una rayita larga es 10 y un punto es 1' + ('' if L.grado == 1 else '; un cuadrado es 100') + '.', svg(690, 190, h))

@recurso('tabla-de-posiciones', MA, (1, 2), 'completar', 3)
def posiciones(L):
    if not P(L, 'valor', 'valor4', 'decenas', 'cambia', 'cambia4', 'miles', 'armar4', 'centenas'): return None
    cif = 4 if P(L, 'valor4', 'cambia4', 'miles', 'armar4') else (2 if L.grado == 1 else 3)
    nom = ['UM', 'C', 'D', 'U'][-cif:]; ns = distintos(L, 10 ** (cif - 1), 10 ** cif - 1, 5)
    h = '<table class="tabla"><tr><th>Número</th>' + ''.join(f'<th>{n}</th>' for n in nom) + '<th style="width:38%">Suma de sus partes</th></tr>'
    for i, n in enumerate(ns):
        s = str(n); partes = ' + '.join(mil(int(c) * 10 ** (cif - 1 - k)) for k, c in enumerate(s) if c != '0')
        h += f'<tr><th>{mil(n)}</th>' + ''.join(f'<td class="ctr">{c if i == 0 else ""}</td>' for c in s) + f'<td class="ctr">{partes if i == 0 else ""}</td></tr>'
    return Act('tabla-de-posiciones', 'escribir', L.M('Completá la tabla.'), 'la primera fila es el ejemplo.', h + '</table>')

@recurso('armar-con-tarjetas', MA, (1, 2), 'recortar', 2)
def tarjetas_valor(L):
    if not P(L, 'valor', 'valor4', 'armar4', 'decenas'): return None
    cif = 4 if P(L, 'valor4', 'armar4') else (2 if L.grado == 1 else 3)
    cartas = []
    for k in range(cif): cartas += [mil(v * 10 ** k) for v in L.rng.sample(range(1, 10), 3)]
    L.rng.shuffle(cartas)
    h = '<div class="cartas c4">' + ''.join(f'<span class="grande">{c}</span>' for c in cartas) + '</div>'
    return Act('armar-con-tarjetas', 'recortar', L.M('Recortá y armá números.'), 'díganle un número y que lo arme juntando tarjetas; después que invente el suyo y lo escriba.', h + lineas_num(3))

def lineas_num(n): return ''.join('<p class="frase">Armé el <u></u></p>' for _ in range(n))

# ───────── dinero (fichas genéricas con el valor, no son billetes reales)
def moneda(x, y, v):
    if v < 100: return circ(x + 26, y + 26, 25) + circ(x + 26, y + 26, 20, '#fff', 1) + txt(x + 26, y + 33, f'${v}', 17)
    return rect(x, y + 6, 92, 42, 4) + rect(x + 5, y + 11, 82, 32, 2, '#fff', 1) + txt(x + 46, y + 35, '$' + mil(v), 18)

def valores(L): return [1, 2, 5, 10] if L.grado == 1 else ([10, 50, 100, 200, 500] if L.grado == 2 else [100, 200, 500, 1000, 2000])
DINERO = ('dinero', 'dinero2', 'dinero4')

@recurso('contar-plata', MA, (1, 2), 'escribir', 3)
def contar_plata(L):
    if not P(L, *DINERO): return None
    h = ''
    for i in range(3):
        vs = sorted((L.rng.choice(valores(L)) for _ in range(L.rng.randint(3, 4))), reverse=True); y = i * 70; x = 8
        for v in vs: h += moneda(x, y + 6, v); x += 60 if v < 100 else 100
        h += txt(485, y + 42, '= $', 28) + casilla(520, y + 10, 140, 48, mil(sum(vs)) if i == 0 else '')
        if i == 0: h += ej(590, y + 72)
    return Act('contar-plata', 'escribir', L.M('¿Cuánta plata hay?'), 'sumen empezando por el valor más grande.', svg(690, 216, h))

@recurso('pagar-justo', MA, (1, 2), 'encerrar', 3)
def pagar(L):
    if not P(L, *DINERO): return None
    h = ''; es = cosa(L, 2)
    for i, e in enumerate(es):
        vs = [L.rng.choice(valores(L)) for _ in range(6)]; precio = sum(L.rng.sample(vs, 3)); y = i * 130
        h += rect(4, y + 8, 150, 108) + dibujo_svg(e, 49, y + 16, 60) + txt(79, y + 104, '$' + mil(precio), 24); x = 175; fila = 0
        for k, v in enumerate(vs):
            if k == 3: x, fila = 175, 1
            h += moneda(x, y + 6 + fila * 58, v); x += 70 if v < 100 else 108
    return Act('pagar-justo', 'encerrar', L.M('Encerrá lo justo.'), 'que encierre solo la plata necesaria para pagar ese precio, ni más ni menos.', svg(690, 262, h))

@recurso('tienda-y-vuelto', MA, (1, 2), 'resolver', 3)
def tienda(L):
    p = P(L, *DINERO)
    if not p or p.get('que') not in ('vuelto', 'caro', 'falta', 'sumar'): return None
    esc_ = {1: 1, 2: 10, 3: 100}.get(L.grado, 100); es = cosa(L, 3); pr = [v * esc_ for v in distintos(L, 3, 9 if L.grado == 1 else 80, 3)]
    h = ''.join(rect(30 + i * 220, 6, 190, 110) + dibujo_svg(e, 95 + i * 220, 14, 60) + txt(125 + i * 220, 102, '$' + mil(v), 24) for i, (e, v) in enumerate(zip(es, pr)))
    pago = (10 if L.grado == 1 else max(pr) // 100 * 100 + 100 if L.grado == 2 else max(pr) // 1000 * 1000 + 1000)
    q = '<p class="pregunta">Rodeá el más caro y subrayá el más barato.</p>' + f'<p class="pregunta">Pagás el primero con ${mil(pago)}. ¿Cuánto te dan de vuelto?</p><div class="cuadricula baja"></div>'
    return Act('tienda-y-vuelto', 'resolver' if False else 'escribir', L.M('Comprá en la tienda.'), 'lean juntos los precios.', svg(690, 122, h) + (q.upper() if L.ciclo == 1 else q))

# ───────── operaciones
def es_resta(L):
    p = P(L, 'restar', 'columna', 'mental', 'decenas_op', 'problema') or {}
    return p.get('modo') == 'restar' or p.get('op') == 'resta' or p.get('que') == 'restar' or p.get('tipo') in ('quitar', 'comparar', 'falta_resta')
SUMA = ('sumar', 'diez', 'dobles', 'problema')

@recurso('sumar-con-dibujos', MA, (1,), 'escribir', 3)
def suma_dib(L):
    if not P(L, 'sumar', 'problema', 'diez') or es_resta(L): return None
    h = ''
    for i in range(3):
        a, b = L.rng.randint(1, 5), L.rng.randint(1, 5); e = cosa(L)[0]; y = i * 76
        h += rect(4, y + 4, 190, 64) + monton(e, a, 10, y + 18, 185, 34, 5) + txt(213, y + 47, '+', 36) + rect(232, y + 4, 190, 64) + monton(e, b, 238, y + 18, 185, 34, 5) + txt(443, y + 47, '=', 36) + casilla(466, y + 10, 64, 52, a + b if i == 0 else '')
        h += txt(610, y + 45, f'{a} + {b}' if i == 0 else '__ + __', 22, i == 0)
        if i == 0: h += ej(498, y + 76)
    return Act('sumar-con-dibujos', 'escribir', L.M('Juntá y escribí.'), 'que cuente cada grupo y después todo junto.', svg(690, 230, h))

@recurso('restar-tachando', MA, (1,), 'tachar', 3)
def resta_tach(L):
    if not P(L, 'restar', 'problema', 'quitar') or not es_resta(L) and not P(L, 'quitar'): return None
    h = ''
    for i in range(3):
        n = L.rng.randint(5, 10); q = L.rng.randint(1, n - 2); e = cosa(L)[0]; y = i * 72
        h += monton(e, n, 8, y + 18, 440, 40, 10) + txt(525, y + 48, f'{n} − {q} =', 30) + casilla(610, y + 12, 64, 52, n - q if i == 0 else '')
        if i == 0:
            for j in range(n - q, n): h += linea(8 + j * 44, y + 18, 48 + j * 44, y + 58, 4, '#777')
            h += ej(642, y + 78)
    return Act('restar-tachando', 'tachar', L.M('Tachá y restá.'), 'tacha los que se sacan y cuenta los que quedan.', svg(690, 220, h))

@recurso('caja-de-diez', MA, (1,), 'dibujar', 3)
def caja10(L):
    if not P(L, 'diez', 'sumar', 'decena'): return None
    h = ''; dec = bool(P(L, 'decena'))
    for i in range(4):
        n = L.rng.randint(2, 9); x, y = (i % 2) * 345, (i // 2) * 130
        for k in range(10):
            cx, cy = x + 20 + (k % 5) * 52, y + 6 + (k // 5) * 46; h += rect(cx, cy, 52, 46, 0, '#fff', 2.5)
            if dec or k < n: h += circ(cx + 26, cy + 23, 15, '#111')
        if dec:
            h += ''.join(circ(x + 34 + k * 28, y + 112, 11, '#111') for k in range(n)) + casilla(x + 285, y + 48, 52, 44, 10 + n if i == 0 else '')
        else: h += txt(x + 130, y + 122, f'{n} + {10-n if i == 0 else "___"} = 10', 22, i == 0)
        if i == 0: h += ej(x + 306, y + 20)
    orden = L.M('Contá y escribí.') if dec else L.M('Completá hasta 10.')
    return Act('caja-de-diez', 'escribir' if dec else 'dibujar', orden, 'la caja tiene 10 lugares.' + ('' if dec else ' Que dibuje las bolitas que faltan y escriba cuántas son.'), svg(690, 262, h))

@recurso('amigos-del-diez', MA, (1,), 'unir', 3)
def amigos(L):
    if not P(L, 'diez'): return None
    a = L.rng.sample([1, 2, 3, 4, 6, 7, 8, 9], 5); b = [10 - x for x in a]; mez = b[:]
    while mez == b: L.rng.shuffle(mez)
    h = ''
    for i, (x, y_) in enumerate(zip(a, mez)):
        px = 80 + i * 132; h += circ(px, 34, 30) + txt(px, 45, x, 30) + circ(px, 76, 5, '#111') + circ(px, 176, 5, '#111') + circ(px, 218, 30) + txt(px, 229, y_, 30)
    h += linea(80, 76, 80 + mez.index(b[0]) * 132, 176, 4, '#999') + ej(30, 14)
    return Act('amigos-del-diez', 'unir', L.M('Uní los que dan 10.'), 'puede ayudarse con los dedos.', svg(690, 252, h))

@recurso('espejo-de-dobles', MA, (1,), 'dibujar', 3)
def espejo(L):
    if not (P(L, 'dobles') or (P(L, 'prop') or {}).get('que') == 'dobles'): return None
    h = ''
    for i, n in enumerate(distintos(L, 2, 6, 3)):
        y = i * 88
        h += rect(4, y + 4, 250, 78) + ''.join(circ(36 + (k % 6) * 38, y + 42, 14, '#111') for k in range(n)) + linea(268, y, 268, y + 86, 4, '#111', 'stroke-dasharray="8 6"') + rect(282, y + 4, 250, 78)
        h += txt(610, y + 52, f'{n} + {n} = {2*n}' if i == 0 else f'{n} + {n} = ___', 24, i == 0)
        if i == 0: h += ''.join(circ(500 - (k % 6) * 38, y + 42, 14, '#bbb') for k in range(n)) + ej(610, y + 22)
    return Act('espejo-de-dobles', 'dibujar', L.M('Dibujá el espejo.'), 'del otro lado van las mismas bolitas; después que escriba el total.', svg(690, 266, h))

def cuenta_de(L):
    """Una cuenta (a, b, signo, resultado) del tamaño que practica la lección."""
    resta = es_resta(L); p = P(L, 'decenas_op', 'mental', 'sumar4', 'sumar', 'restar', 'dobles', 'diez', 'columna', 'problema', 'prop', 'calcu') or {}
    m = p.get('modo')
    if m == 'dobles': a = L.rng.randint(1, 10); b = a if p.get('que') != 'casi' else a + 1
    elif m == 'decenas_op': a, b = L.rng.randint(1, 8) * 10, L.rng.randint(1, 8) * 10
    elif m == 'mental':
        e = p.get('esc', 10); a, b = L.rng.randint(11, 89) * (e // 10 or 1), L.rng.randint(1, 9) * e
    elif m == 'sumar4': a, b = L.rng.randint(1, 60) * 100, L.rng.randint(1, 38) * 100
    elif L.grado == 1: a, b = L.rng.randint(3, 10), L.rng.randint(1, 9)
    elif L.grado == 2: a, b = L.rng.randint(20, 89), L.rng.randint(5, 60)
    elif L.grado == 3: a, b = L.rng.randint(1000, 6000), L.rng.randint(150, 3500)
    else: a, b = L.rng.randint(10 ** (L.grado - 1), 10 ** L.grado), L.rng.randint(100, 10 ** (L.grado - 1))
    if resta: a, b = max(a, b) + (1 if a == b else 0), min(a, b)
    elif L.grado == 1 and a + b > 100: a, b = (a, 100 - a) if a < 100 else (50, 50)
    return a, b, '−' if resta else '+', a - b if resta else a + b

OPERA = ('sumar', 'restar', 'diez', 'dobles', 'decenas_op', 'mental', 'sumar4', 'columna', 'prop', 'calcu')

@recurso('pintar-segun-resultado', MA, (1, 2), 'pintar', 2)
def codigo(L):
    if not P(L, *OPERA): return None
    cuentas, res = [], []
    for _ in range(200):
        a, b, s, r = cuenta_de(L)
        if r not in res: res.append(r); cuentas.append((a, b, s, r))
        if len(res) == 3: break
    if len(res) < 3: return None
    marcas = ['RAYAS', 'PUNTOS', 'LISO'] if False else ['ROJO', 'AZUL', 'VERDE']
    h = ''.join(txt(120 + i * 225, 24, f'{mil(r)} → {c}', 20) for i, (r, c) in enumerate(zip(res, marcas)))
    todas = []
    for a, b, s, r in cuentas:
        todas.append((a, b, s))
        d = 1 if L.grado == 1 else 10
        if s == '+' and a - d > 0: todas.append((a - d, b + d, s))
        elif s == '−': todas.append((a + d, b + d, s))
    while len(todas) < 8: todas.append(todas[len(todas) % 3])
    todas = L.alguna(todas, 8)
    for i, (a, b, s) in enumerate(todas):
        x, y = 90 + (i % 4) * 170, 100 + (i // 4) * 118
        h += f'<ellipse cx="{x}" cy="{y}" rx="76" ry="46" fill="#fff" stroke="#111" stroke-width="2.5"/>' + txt(x, y + 9, f'{mil(a)} {s} {mil(b)}', 21 if a < 1000 else 17)
    return Act('pintar-segun-resultado', 'pintar', L.M('Resolvé y pintá.'), 'cada resultado tiene su color.', svg(690, 270, h))

@recurso('piramide', MA, (1, 2), 'completar', 2)
def piramide(L):
    if not P(L, 'sumar', 'dobles', 'diez', 'decenas_op', 'mental', 'sumar4', 'prop') or es_resta(L): return None
    esc_ = {'decenas_op': 10, 'sumar4': 100}.get((P(L, 'decenas_op', 'sumar4') or {}).get('modo'), 1)
    h = ''
    for f in range(2):
        tope = 5 if L.grado == 1 else 40
        base_ = [L.rng.randint(1, tope) * esc_ for _ in range(3)]
        while L.grado == 1 and base_[0] + 2 * base_[1] + base_[2] > 100:
            base_ = [L.rng.randint(1, tope) * esc_ for _ in range(3)]
        med = [base_[0] + base_[1], base_[1] + base_[2]]; cima = med[0] + med[1]
        x0 = f * 350
        for i, v in enumerate(base_): h += casilla(x0 + 20 + i * 100, 130, 96, 52) + txt(x0 + 68 + i * 100, 165, mil(v), 24)
        for i, v in enumerate(med): h += casilla(x0 + 70 + i * 100, 74, 96, 52, mil(v) if f == 0 and i == 0 else '')
        h += casilla(x0 + 120, 18, 96, 52)
        if f == 0: h += ej(40, 90)
    return Act('piramide', 'escribir', L.M('Completá la pirámide.'), 'cada ladrillo es la suma de los dos que tiene debajo.', svg(690, 190, h))

@recurso('cuentas-con-lugar', MA, (1, 2), 'calcular', 2)
def cuentas(L):
    if not P(L, *OPERA): return None
    h = '<div class="cuentas">'; hechas = []
    for _ in range(80):
        c = cuenta_de(L)
        if c not in hechas: hechas.append(c)
        if len(hechas) == 6: break
    if len(hechas) < 4: return None
    for i, (a, b, s, r) in enumerate(hechas[:len(hechas) // 2 * 2]):
        h += f'<div><b>{mil(a)} {s} {mil(b)} = {mil(r) if i == 0 else "______"}</b>{"<small>EJEMPLO</small>" if i == 0 else ""}<div class="cuadricula baja"></div></div>'
    return Act('cuentas-con-lugar', 'escribir', L.M('Resolvé.'), 'en la cuadrícula puede dibujar o hacer la cuenta como quiera.', h + '</div>')

@recurso('cuentas-en-columna', MA, (1, 2), 'calcular', 3)
def columnas(L):
    if not P(L, 'columna'): return None
    p = P(L, 'columna'); cif = p.get('cifras', 3 if L.grado >= 2 else 2); resta = p.get('op') == 'resta'; h = ''
    for i in range(4):
        a, b = L.rng.randint(10 ** (cif - 1) * 3, 10 ** cif - 1), L.rng.randint(10 ** (cif - 1), 10 ** (cif - 1) * 3)
        if not p.get('lleva'):
            da = [L.rng.randint(4, 8) for _ in range(cif)]; db = [L.rng.randint(1, d if resta else 9 - d) for d in da]
            a, b = int(''.join(map(str, da))), int(''.join(map(str, db)))
        x = i * 172 + 8; w = 32
        for k, n in enumerate(['UM', 'C', 'D', 'U'][-cif:]): h += txt(x + 40 + k * w, 18, n, 13)
        for f, num in enumerate((a, b)):
            for k, c in enumerate(str(num).rjust(cif)): h += rect(x + 24 + k * w, 26 + f * 40, w, 40, 0, '#fff', 1) + txt(x + 40 + k * w, 55 + f * 40, c, 25)
        h += txt(x + 10, 92, '−' if resta else '+', 28) + linea(x, 108, x + 28 + cif * w, 108, 3)
        for k in range(cif + (0 if resta else 1)):
            h += rect(x + 24 + (k - (0 if resta else 1)) * w, 114, w, 42, 0, '#fff', 1.5)
    extra = '<p class="pregunta">Elegí una y controlala' + (' con una suma.' if resta else ' haciendo la suma al revés.') + '</p><div class="cuadricula baja"></div>' if L.ciclo == 2 or p.get('que') == 'control' else ''
    return Act('cuentas-en-columna', 'escribir', L.M('Resolvé.'), 'empiecen por las unidades (la columna U).', svg(690, 162, h) + extra)

def problema_texto(L):
    nombres = L.rng.sample(['Ana', 'Leo', 'Sofi', 'Tomi', 'Mía', 'Juan', 'Lola', 'Nico'], 2)
    cosas = L.rng.choice([('figuritas', '⭐'), ('caramelos', '🍬'), ('globos', '🎈'), ('autitos', '🚗'), ('manzanas', '🍎'), ('flores', '🌸')])
    a, b, s, r = cuenta_de(L)
    n, o = nombres
    if s == '+': t = L.rng.choice([f'{n} tiene {mil(a)} {cosas[0]}. Le regalan {mil(b)}. ¿Cuántas tiene ahora?', f'{n} juntó {mil(a)} {cosas[0]} y {o}, {mil(b)}. ¿Cuántas juntaron?'])
    else: t = L.rng.choice([f'{n} tiene {mil(a)} {cosas[0]}. Regala {mil(b)}. ¿Cuántas le quedan?', f'{n} tiene {mil(a)} {cosas[0]} y {o}, {mil(b)}. ¿Cuántas más tiene {n}?'])
    if cosas[0] in ('caramelos', 'globos', 'autitos'): t = t.replace('Cuántas', 'Cuántos')
    return t, cosas[1]

@recurso('problemas-con-dibujo', MA, (1, 2), 'resolver', 3)
def problemas(L):
    if not P(L, 'problema', 'problema4', 'sumar', 'restar') and not tiene(L, 'problema'): return None
    p4 = P(L, 'problema4')
    h = ''
    for i in range(2):
        t, e = problema_texto(L)
        h += f'<div class="problema"><p>{img(e, 9)} {esc(L.M(t))}</p><div class="cuadricula media"></div><p class="resp">{L.M("Respuesta:")} <u></u></p></div>'
    return Act('problemas-con-dibujo', 'escribir', L.M('Pensá y resolvé.'), 'lea el problema las veces que haga falta; puede resolver dibujando.', h)

@recurso('inventar-un-problema', MA, (1, 2), 'inventar', 3)
def inventar(L):
    if not (P(L, 'problema', 'problema4') or tiene(L, 'inventar')): return None
    a, b, s, r = cuenta_de(L)
    h = f'<p class="cuenta-grande">{mil(a)} {s} {mil(b)} = {mil(r)}</p><div class="cuadricula media"></div><div class="renglon" style="height:10mm"></div><div class="renglon" style="height:10mm"></div>'
    ad = 'que invente una historia para esa cuenta: puede dibujarla y contarla, y usted la anota.' if L.ciclo == 1 else 'que escriba un problema que se resuelva con esa cuenta.'
    return Act('inventar-un-problema', 'dibujar', L.M('Inventá un problema.'), ad, h)
