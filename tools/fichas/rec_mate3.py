"""Matemática: multiplicación, división y temas de 4º a 6º (se eligen por el tema de la lección)."""
import math
from base import *
from registro import recurso
from rec_mate import *

MULT = ('mult', 'serie_prop', 'pitagorica', 'mult1', 'combina', 'por10', 'por10m')
def es_mult(L): return bool(P(L, *MULT)) or tiene(L, 'multiplic', 'tabla del', 'tablas')
def tabla_base(L):
    p = P(L, 'pitagorica') or {}
    if p.get('solo'): return p['solo']
    m = re.findall(r'tabla del (\d+)', L.texto)
    if m: return [int(x) for x in m]
    return [2, 5, 10] if L.grado == 2 else [3, 4, 6, 7, 8]
import re

@recurso('grupos-iguales', MA, (1, 2), 'dibujar', 3)
def grupos(L):
    if not (P(L, 'mult', 'combina') or tiene(L, 'grupos iguales', 'sumar muchas veces', 'tabla del')): return None
    h = ''
    for i in range(3):
        g, c = L.rng.randint(2, 4), L.rng.choice(tabla_base(L)); c = min(c, 6); y = i * 84; e = cosa(L)[0]
        for k in range(g): h += f'<ellipse cx="{58 + k*110}" cy="{y+40}" rx="52" ry="37" fill="#fff" stroke="#111" stroke-width="2"/>' + monton(e, c, 22 + k * 110, y + 14, 76, 23, 3)
        s = ' + '.join([str(c)] * g)
        h += txt(570, y + 30, f'{s} = {g*c}' if i == 0 else '__ + __ …= ___', 19, i == 0) + txt(570, y + 62, f'{g} × {c} = {g*c}' if i == 0 else '___ × ___ = ___', 21, i == 0)
        if i == 0: h += ej(650, y + 82)
    return Act('grupos-iguales', 'escribir', L.M('Contá los grupos.'), 'primero escriban la suma y después la multiplicación.', svg(690, 258, h))

@recurso('filas-y-columnas', MA, (1, 2), 'escribir', 3)
def arreglos(L):
    if not (P(L, 'mult', 'combina') or tiene(L, 'filas', 'arreglo')): return None
    h = ''
    for i in range(3):
        f, c = L.rng.randint(2, 5), L.rng.randint(2, 6); x = i * 232
        h += rect(x + 4, 4, 218, 150) + ''.join(circ(x + 40 + k * 29, 28 + j * 26, 10, '#111') for j in range(f) for k in range(c))
        h += txt(x + 113, 184, f'{f} × {c} = {f*c}' if i == 0 else '___ × ___ = ___', 20, i == 0)
        if i == 0: h += ej(x + 113, 208)
    return Act('filas-y-columnas', 'escribir', L.M('Filas por columnas.'), 'primero cuenten las filas (acostadas) y después cuántos hay en cada una.', svg(690, 214, h))

@recurso('dibujar-arreglo', MA, (1, 2), 'dibujar', 2)
def pintar_arreglo(L):
    if not (P(L, 'mult') or tiene(L, 'filas', 'arreglo')): return None
    h = ''
    for i in range(2):
        f, c = L.rng.randint(2, 5), L.rng.randint(3, 8); x = 20 + i * 350
        h += txt(x + 148, 26, f'{f} × {c}', 28) + ''.join(rect(x + k * 33, 40 + j * 33, 33, 33, 0, '#fff', 1) for j in range(6) for k in range(9))
        h += txt(x + 148, 268, 'Hay ____ cuadraditos', 18)
    return Act('dibujar-arreglo', 'pintar', L.M('Pintá el rectángulo.'), 'el primer número dice cuántas filas y el segundo cuántos cuadraditos tiene cada una.', svg(690, 280, h))

@recurso('tabla-pitagorica', MA, (2,), 'completar', 3)
def pitagorica(L):
    if not (P(L, 'pitagorica') or tiene(L, 'tabla')) or not es_mult(L): return None
    fil = sorted(set(L.alguna(tabla_base(L), 4)) | set(L.alguna(range(2, 10), 2)))[:5]; h = ''
    cols = list(range(1, 11))
    for j, f in enumerate([None] + fil):
        for k, c in enumerate([None] + cols):
            x, y = 6 + k * 61, 4 + j * 38; h += rect(x, y, 61, 38, 0, '#ddd' if j == 0 or k == 0 else '#fff', 1.5)
            if j == 0 and k == 0: h += txt(x + 30, y + 26, '×', 20)
            elif j == 0: h += txt(x + 30, y + 26, c, 19)
            elif k == 0: h += txt(x + 30, y + 26, f, 19)
            elif c in (1, 10) or L.rng.random() < .18: h += txt(x + 30, y + 26, f * c, 17, False, 400)
    q = '<p class="pregunta">Escribí un secreto que hayas descubierto mirando la tabla:</p><div class="renglon" style="height:10mm"></div>'
    return Act('tabla-pitagorica', 'escribir', 'Completá la tabla.', 'puede mirar los casilleros ya completos como pista.', svg(690, 44 + len(fil) * 38, h) + q)

@recurso('crucicalculos', MA, (1, 2), 'calcular', 2)
def productos(L):
    if not es_mult(L): return None
    p = P(L, 'por10', 'por10m'); h = '<div class="cuentas tres">'
    for i in range(12):
        if p: a, b = L.rng.randint(2, 98), p.get('de') or L.rng.choice([10, 100] if L.grado == 2 else [20, 30, 100, 1000])
        elif P(L, 'mult1'): a, b = L.rng.randint(12, 89), L.rng.randint(2, 6)
        else: a, b = L.rng.choice(tabla_base(L)), L.rng.randint(1, 10)
        falta = L.ciclo == 2 and i >= 8
        h += f'<div><b>{a} × {"___" if falta else b} = {mil(a*b) if (falta or i == 0) else "______"}</b></div>'
    return Act('crucicalculos', 'escribir', L.M('Calculá.'), 'la primera está resuelta como ejemplo.', h + '</div>')

@recurso('mover-las-cifras', MA, (2,), 'completar', 3)
def mover(L):
    if not P(L, 'por10', 'por10m'): return None
    h = '<table class="tabla"><tr><th>Número</th><th>× 10</th><th>× 100</th><th>× 1.000</th></tr>'
    for i, n in enumerate(distintos(L, 3, 99, 5)):
        h += f'<tr><th>{n}</th>' + ''.join(f'<td class="ctr">{mil(n*k) if i == 0 else ""}</td>' for k in (10, 100, 1000)) + '</tr>'
    return Act('mover-las-cifras', 'escribir', 'Completá y descubrí.', 'que cuente cuántos ceros aparecen en cada columna.', h + '</table><p class="pregunta">¿Qué les pasa a las cifras?</p><div class="renglon" style="height:10mm"></div>')

@recurso('combinar-opciones', MA, (2,), 'organizar', 3)
def combinar(L):
    if not (P(L, 'combina') or tiene(L, 'combina')): return None
    a = L.rng.choice([['remera roja', 'remera azul', 'remera verde'], ['frutilla', 'chocolate', 'limón']])
    b = ['pantalón', 'short'] if 'remera' in a[0] else ['vasito', 'cucurucho']
    h = '<table class="tabla alto"><tr><th></th>' + ''.join(f'<th>{x}</th>' for x in b) + '</tr>' + ''.join(f'<tr><th>{x}</th>' + '<td></td>' * len(b) + '</tr>' for x in a) + '</table><p class="frase">Hay <u></u> combinaciones porque ___ × ___ = ___</p>'
    return Act('combinar-opciones', 'escribir', 'Armá todas las combinaciones.', 'en cada casillero va una combinación distinta.', h)

@recurso('repartir', MA, (2,), 'dibujar', 3)
def repartir(L):
    if not (P(L, 'divide3') or tiene(L, 'repart', 'divid', 'división')): return None
    d = L.rng.randint(3, 5); q = L.rng.randint(3, 6); r = L.rng.randint(1, d - 1); n = d * q + r; e = cosa(L)[0]
    h = monton(e, n, 8, 4, 670, 30, 20) + ''.join(f'<ellipse cx="{70 + k*(560//(d-1))}" cy="150" rx="{min(56, 260//d)}" ry="60" fill="#fff" stroke="#111" stroke-width="2.5"/>' for k in range(d))
    q_ = f'<p class="frase">A cada plato le tocan <u></u> y sobran <u></u></p><p class="frase">{n} : {d} = ___ &nbsp; resto ___ &nbsp; porque ___ × {d} + ___ = {n}</p>'
    return Act('repartir', 'dibujar', f'Repartí {n} entre {d}.', 'que dibuje de a uno en cada plato hasta que no alcance para otra vuelta.', svg(690, 214, h) + q_)

@recurso('divisiones-con-comprobacion', MA, (2,), 'calcular', 2)
def divisiones(L):
    if not (P(L, 'divide3') or tiene(L, 'divid', 'división')): return None
    h = '<table class="tabla"><tr><th>División</th><th>Cociente</th><th>Resto</th><th style="width:40%">Compruebo</th></tr>'
    for i in range(5):
        d = L.rng.randint(2, 9 if L.grado < 5 else 25); n = L.rng.randint(d * 3, d * (12 if L.grado < 4 else 90))
        c, r = divmod(n, d)
        h += f'<tr><th>{n} : {d}</th><td class="ctr">{c if i == 0 else ""}</td><td class="ctr">{r if i == 0 else ""}</td><td class="ctr">{f"{c} × {d} + {r} = {n}" if i == 0 else ""}</td></tr>'
    return Act('divisiones-con-comprobacion', 'escribir', 'Dividí y comprobá.', 'el resto siempre es más chico que el número por el que se divide.', h + '</table><div class="cuadricula media"></div>')

@recurso('estimar-antes', MA, (2,), 'estimar', 3)
def estimar(L):
    p = P(L, 'columna', 'sumar4', 'calcu4', 'mult1', 'recta10000')
    if not (p and (p.get('que') in ('estimar', 'control', 'entre', 'controlar') or p.get('modo') == 'calcu4')): return None
    mult = p.get('modo') == 'mult1'
    h = '<table class="tabla"><tr><th>Cuenta</th><th>Calculo más o menos</th><th>Resultado exacto</th><th>¿Quedó cerca?</th></tr>'
    for i in range(4):
        if mult: a, b = L.rng.randint(18, 92), L.rng.randint(3, 8); c, ap = f'{a} × {b}', f'{round(a, -1)} × {b} = {mil(round(a, -1)*b)}'
        else: a, b = L.rng.randint(1100, 6900), L.rng.randint(900, 2900); c, ap = f'{mil(a)} + {mil(b)}', f'{mil(round(a, -3))} + {mil(round(b, -3))} = {mil(round(a, -3)+round(b, -3))}'
        h += f'<tr><th>{c}</th><td class="ctr">{ap if i == 0 else ""}</td><td></td><td></td></tr>'
    return Act('estimar-antes', 'escribir', 'Estimá y después calculá.', 'primero la columna de más o menos, sin hacer la cuenta exacta. Si tiene calculadora, que controle al final.', h + '</table><div class="cuadricula media"></div>')

@recurso('calculadora', MA, (1,), 'pintar', 3)
def calculadora(L):
    if not P(L, 'calcu'): return None
    a, b = L.rng.randint(11, 40), L.rng.randint(3, 20); s = '−' if (P(L, 'calcu') or {}).get('op') in ('resta', 'menos10') else '+'
    h = rect(200, 4, 290, 300, 16) + rect(218, 20, 254, 54, 6)
    for i, k in enumerate('789÷456×123−0C=+'): x, y = 220 + (i % 4) * 64, 86 + (i // 4) * 54; h += rect(x, y, 56, 46, 10) + txt(x + 28, y + 32, k, 24)
    h += txt(95, 90, 'MARCÁ', 20) + txt(95, 130, f'{a} {s} {b} =', 26) + txt(595, 90, 'DA', 20) + casilla(545, 102, 100, 52)
    return Act('calculadora', 'pintar', L.M('Pintá las teclas.'), 'que pinte en orden las teclas que hay que apretar para esa cuenta. Si tienen calculadora, que pruebe.', svg(690, 310, h))

# ───────── 4º a 6º: por tema
def tema(*palabras):
    return lambda L: L.grado >= 3 and tiene(L, *palabras)

@recurso('pintar-fracciones', MA, (2,), 'pintar', 3)
def fracciones(L):
    if not tema('fracci')(L): return None
    h = ''
    for i in range(6):
        d = L.rng.choice([2, 3, 4, 5, 6, 8]); n = L.rng.randint(1, d - 1); x, y = (i % 3) * 232, (i // 3) * 140
        h += txt(x + 113, y + 28, f'{n}/{d}', 26) + ''.join(rect(x + 14 + k * (200 / d), y + 42, 200 / d, 62, 0, '#bbb' if i == 0 and k < n else '#fff', 2) for k in range(d))
        if i == 0: h += ej(x + 113, y + 124)
    return Act('pintar-fracciones', 'pintar', 'Pintá cada fracción.', 'el número de abajo dice en cuántas partes iguales está dividido.', svg(690, 270, h))

@recurso('comparar-fracciones-decimales', MA, (2,), 'comparar', 3)
def comp_frac(L):
    dec = tema('decimal', 'coma')(L)
    if not (dec or tema('fracci', 'porcentaje')(L)): return None
    h = '<div class="cuentas tres">'
    for i in range(9):
        if dec: a, b = [f'{L.rng.randint(0, 20)},{L.rng.randint(1, 99)}' for _ in range(2)]
        else: a, b = [f'{L.rng.randint(1, d - 1)}/{d}' for d in L.rng.sample([2, 3, 4, 5, 6, 8, 10], 2)]
        h += f'<div><b>{a} &nbsp;◯&nbsp; {b}</b></div>'
    return Act('comparar-fracciones-decimales', 'escribir', 'Escribí <, > o =.', 'puede dibujar para comprobar.', h + '</div><p class="pregunta">Explicá cómo comparaste una de ellas:</p><div class="renglon" style="height:11mm"></div><div class="renglon" style="height:11mm"></div>')

@recurso('figuras-en-cuadricula', MA, (2,), 'dibujar', 3)
def cuadriculado(L):
    if not tema('perímetro', 'área', 'rectángulo', 'cuadrado', 'figura')(L): return None
    a, b = L.rng.randint(12, 24), L.rng.randint(10, 20)
    h = f'<p class="pregunta">1. Dibujá un rectángulo de {a} cuadraditos de área. ¿Cuánto mide su borde (perímetro)?</p><div class="cuadricula alta"></div><p class="pregunta">2. Dibujá otra figura distinta con la misma área. ¿Cambió el perímetro? Explicá.</p><div class="cuadricula alta"></div><div class="renglon" style="height:10mm"></div>'
    return Act('figuras-en-cuadricula', 'dibujar', 'Dibujá en la cuadrícula.', 'cada cuadradito es una unidad.', h)

@recurso('completar-simetria', MA, (1, 2), 'dibujar', 3)
def simetria(L):
    if not tiene(L, 'simetr', 'espejo de la figura', 'reflej'): return None
    pts = [(0, 0)]; x = 0
    for y in range(1, 8): x = L.rng.randint(1, 6); pts.append((x, y))
    pts.append((0, 8)); c = 30; ox, oy = 345, 15
    h = ''.join(linea(ox + i*c, oy, ox + i*c, oy + 8*c, 1, '#aaa') for i in range(-8, 9)) + ''.join(linea(ox - 8*c, oy + j*c, ox + 8*c, oy + j*c, 1, '#aaa') for j in range(9))
    h += linea(ox, 2, ox, oy + 8*c + 12, 4, '#111', 'stroke-dasharray="9 6"') + '<path d="M' + ' L'.join(f'{ox - px*c} {oy + py*c}' for px, py in pts) + '" fill="none" stroke="#111" stroke-width="4"/>'
    return Act('completar-simetria', 'dibujar', L.M('Dibujá la otra mitad.'), 'cada punto queda a la misma distancia de la línea, del otro lado.', svg(690, 270, h))

@recurso('relojes', MA, (1, 2), 'dibujar', 3)
def relojes(L):
    if not tiene(L, 'reloj', 'la hora', 'horas'): return None
    h = ''
    for i in range(3):
        cx, hr = 115 + i * 230, L.rng.randint(1, 12); m = 0 if L.grado <= 2 else L.rng.choice([0, 15, 30, 45])
        h += circ(cx, 100, 92, '#fff', 3.5) + ''.join(txt(cx + 72 * math.sin(k*math.pi/6), 107 - 72 * math.cos(k*math.pi/6), k, 18) for k in range(1, 13)) + circ(cx, 100, 4, '#111')
        h += txt(cx, 230, f'{hr}:{m:02d}', 30)
        if i == 0:
            for ang, lg, g in (((hr % 12 + m / 60) * math.pi / 6, 40, 6), (m * math.pi / 30, 58, 3.5)): h += linea(cx, 100, cx + lg*math.sin(ang), 100 - lg*math.cos(ang), g, '#777')
    return Act('relojes', 'dibujar', L.M('Dibujá las agujas.'), 'la aguja corta marca la hora y la larga, los minutos.', svg(690, 240, h))

@recurso('medir-con-regla', MA, (1, 2), 'medir', 3)
def medir(L):
    if not tiene(L, 'medir', 'medida', 'longitud', 'centímetro', 'metro'): return None
    h = '<table class="tabla"><tr><th style="width:62%">Línea</th><th>Calculo</th><th>Mido con regla</th></tr>'
    for _ in range(4):
        cm = L.rng.randint(2, 10); h += f'<tr><td><div style="width:{cm}0mm;border-top:3px solid #111"></div></td><td></td><td></td></tr>'
    h += '</table><p class="pregunta">Medí tres cosas de tu casa y anotá qué son y cuánto miden:</p>' + '<div class="renglon" style="height:10mm"></div>' * 3
    return Act('medir-con-regla', 'escribir', L.M('Calculá y medí.'), 'impriman al 100% (sin ajustar a la hoja) para que las líneas midan lo justo.', h)

@recurso('grafico-de-barras', MA, (1, 2), 'graficar', 3)
def barras(L):
    if not tiene(L, 'gráfico', 'datos', 'encuesta', 'estadística'): return None
    nom = ['Fútbol', 'Vóley', 'Hockey', 'Básquet']; vals = distintos(L, 2, 10, 4)
    h = '<table class="tabla"><tr>' + ''.join(f'<th>{n}</th>' for n in nom) + '</tr><tr>' + ''.join(f'<td class="ctr">{v}</td>' for v in vals) + '</tr></table>'
    g = ''.join(linea(50, 220 - k*20, 660, 220 - k*20, 1, '#bbb') + txt(36, 225 - k*20, k, 13) for k in range(11)) + linea(50, 10, 50, 220, 3) + linea(50, 220, 660, 220, 3) + ''.join(txt(135 + i*150, 242, n, 16) for i, n in enumerate(nom))
    return Act('grafico-de-barras', 'pintar', L.M('Armá el gráfico.'), 'una barra por cada deporte, tan alta como el número de la tabla.', h + svg(690, 252, g) + '<p class="pregunta">¿Qué podés concluir?</p><div class="renglon" style="height:10mm"></div>')

@recurso('angulos-y-trazado', MA, (2,), 'medir', 3)
def angulos(L):
    if not tema('ángulo', 'triángulo', 'geometr', 'recta paralela', 'perpendicular', 'circunferencia')(L): return None
    h = '<table class="tabla alto"><tr><th>Dibujá</th><th style="width:70%"></th></tr>'
    for t in L.alguna(['un ángulo recto', 'un ángulo agudo', 'un ángulo obtuso', 'dos rectas paralelas', 'dos rectas perpendiculares', 'un triángulo con dos lados iguales'], 3):
        h += f'<tr><th>{t}</th><td style="height:34mm"></td></tr>'
    return Act('angulos-y-trazado', 'dibujar', 'Trazá con regla.', 'use regla y, si lo tienen, escuadra o transportador.', h + '</table>')

@recurso('coordenadas', MA, (2,), 'ubicar', 3)
def coordenadas(L):
    if not tema('coordenada', 'plano cartesiano', 'proporci')(L): return None
    pts = [(L.rng.randint(1, 10), L.rng.randint(1, 7)) for _ in range(5)]; c = 30
    h = ''.join(linea(60 + i*c*1.8, 10, 60 + i*c*1.8, 220, 1, '#bbb') + txt(60 + i*c*1.8, 240, i, 13) for i in range(11)) + ''.join(linea(60, 220 - j*c, 600, 220 - j*c, 1, '#bbb') + txt(44, 225 - j*c, j, 13) for j in range(8))
    lista = ' · '.join(f'{chr(65+i)} ({x} ; {y})' for i, (x, y) in enumerate(pts))
    return Act('coordenadas', 'dibujar', 'Ubicá los puntos.', 'el primer número va para el costado y el segundo para arriba.', f'<p class="pregunta">{lista}</p>' + svg(690, 250, h) + '<p class="pregunta">Unilos en orden. ¿Qué figura quedó?</p><div class="renglon" style="height:10mm"></div>')

@recurso('cadena-de-calculos', MA, (1, 2), 'calcular', 1)
def cadena(L):
    if L.grado == 1: return None
    h = ''
    for f in range(3):
        v = L.rng.randint(2, 9) * (10 if L.grado <= 3 else 100); y = f * 78
        h += casilla(6, y + 14, 90, 48) + txt(51, y + 47, mil(v), 22)
        for i in range(4):
            if L.grado >= 3 and i == 2: op, v = '×2', v * 2
            else:
                k = L.rng.choice([5, 10, 20, 25, 50]); op = ('+' if L.rng.random() < .6 or v <= k else '−') + str(k); v = v + k if op[0] == '+' else v - k
            x = 96 + i * 148; h += linea(x + 4, y + 38, x + 52, y + 38) + txt(x + 28, y + 26, op, 17) + casilla(x + 56, y + 14, 90, 48)
    return Act('cadena-de-calculos', 'escribir', L.M('Seguí la cadena.'), 'cada casillero sale del anterior.', svg(690, 234, h))
