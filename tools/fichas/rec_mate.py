"""Recursos de Matemática. Se eligen por el 'modo' de práctica de la lección (1º a 3º) o por el tema (4º a 6º)."""
import math
from base import *
from registro import recurso

MA = ['matematica']
def P(L, *ms):
    """Parámetros del primer tema de la lección que practica alguno de esos modos."""
    for p in L.modos:
        if p.get('modo') in ms: return p
def tiene(L, *palabras): return any(w in L.texto for w in palabras)
def mil(n): return f'{n:,}'.replace(',', '.') if n >= 1000 else str(n)
BUENOS = ['🍎','⭐','⚽','🌸','🐟','🎈','🚗','🍬','🦆','🦋','🏠','☀️','✏️','🐱','🍦','🐢','🌳','🍭']
def cosa(L, k=1):
    prop = [e for e in L.emojis() if e in BUENOS]
    pool = list(dict.fromkeys(prop + [e for e in BUENOS if archivo(e)]))
    base = L.alguna(prop, 9) + L.alguna([e for e in pool if e not in prop], 18)
    return base[:k]
def distintos(L, a, b, n): return L.rng.sample(range(a, b + 1), min(n, b - a + 1))
def monton(e, n, x, y, ancho, t=30, col=None):
    col = col or max(1, min(n, int(ancho // (t + 4))))
    return ''.join(dibujo_svg(e, x + (i % col) * (t + 4), y + (i // col) * (t + 4), t) for i in range(n))
def ej(x, y): return txt(x, y, 'EJEMPLO', 12, True, 400)
def casilla(x, y, w=56, h=48, v=''): return rect(x, y, w, h) + (txt(x + w/2, y + h*.7, v, min(26, h*.55), True) if v != '' else '')
def rango_contar(L):
    p = P(L, 'contar') or {}
    if p: return p.get('min', 3), p.get('max', 10)
    return 3, 10 if L.grado == 1 else 20

CONTAR = ('contar', 'grupo', 'falta', 'leer', 'escribir', 'decena')
# ───────── primer ciclo: cantidades
@recurso('contar-y-escribir', MA, (1,), 'escribir', 3)
def contar_escribir(L):
    if not P(L, 'contar', 'grupo', 'sumar') : return None
    a, b = rango_contar(L); ns = distintos(L, a, min(b, 12), 4); es = cosa(L, 4); h = ''
    for i, (n, e) in enumerate(zip(ns, es)):
        x, y = (i % 2) * 345, (i // 2) * 128
        h += rect(x + 5, y + 5, 330, 118) + monton(e, n, x + 14, y + 14, 240, 48, 5 if n <= 10 else 6) + casilla(x + 265, y + 35, 56, 56, n if i == 0 else '')
        if i == 0: h += ej(x + 293, y + 108)
    return Act('contar-y-escribir', 'escribir', L.M('Contá y escribí.'), 'que toque cada dibujo una sola vez mientras cuenta.', svg(690, 256, h))

@recurso('pintar-la-cantidad', MA, (1,), 'pintar', 3)
def pintar_cantidad(L):
    if not P(L, 'contar', 'leer', 'escribir', 'falta'): return None
    a, b = rango_contar(L); ns = distintos(L, a, min(b, 10), 4); e = cosa(L)[0]; h = ''
    for i, n in enumerate(ns):
        y = i * 66; h += casilla(4, y + 6) + txt(32, y + 40, n, 28)
        for j in range(10):
            x = 78 + j * 61
            h += circ(x + 26, y + 30, 27, '#ccc' if i == 0 and j < n else '#fff', 1.5) + dibujo_svg(e, x + 6, y + 10, 40)
        if i == 0: h += ej(32, y + 66)
    return Act('pintar-la-cantidad', 'pintar', L.M('Pintá esa cantidad.'), 'lean juntos el número antes de pintar.', svg(690, 268, h))

@recurso('dibujar-la-cantidad', MA, (1,), 'dibujar', 2)
def dibujar_cantidad(L):
    if not P(L, 'contar', 'leer', 'escribir', 'grupo'): return None
    a, b = rango_contar(L); ns = distintos(L, a, min(b, 10), 3); h = ''
    for i, n in enumerate(ns):
        x = i * 232; h += rect(x + 4, 4, 218, 190) + casilla(x + 82, 12, 60, 48) + txt(x + 112, 46, n, 28)
    return Act('dibujar-la-cantidad', 'dibujar', L.M('Dibujá bolitas.'), 'una bolita por cada unidad del número.', svg(690, 200, h))

@recurso('unir-grupo-y-numero', MA, (1,), 'unir', 3)
def unir_grupo(L):
    if not P(L, 'contar', 'grupo', 'leer', 'decena'): return None
    a, b = rango_contar(L); ns = distintos(L, a, min(b, 10), 4); es = cosa(L, 4); der = ns[:]
    while der == ns: L.rng.shuffle(der)
    h = ''
    for i, (n, e) in enumerate(zip(ns, es)):
        y = i * 70; h += rect(4, y + 4, 380, 60) + monton(e, n, 10, y + 16, 372, 36, 10) + circ(400, y + 34, 6, '#111') + circ(560, y + 34, 6, '#111') + casilla(580, y + 8, 70, 52) + txt(615, y + 44, der[i], 28)
    j = der.index(ns[0]); h += linea(400, 34, 560, j * 70 + 34, 5, '#999') + ej(480, 14)
    return Act('unir-grupo-y-numero', 'unir', L.M('Contá y uní.'), 'que cuente cada grupo antes de unir.', svg(690, 284, h))

@recurso('repasar-numeros', MA, (1,), 'trazar', 1)
def repasar_numeros(L):
    p = P(L, 'contar', 'falta', 'leer', 'escribir', 'decena', 'redondos', 'redondo', 'cuadro', 'saltos', 'diez')
    if not p or L.grado != 1: return None
    if p['modo'] in ('redondos', 'redondo'): nums = ['10', '20', '50']
    elif p['modo'] == 'saltos': nums = [str(p['de'] * i) for i in (1, 2, 3)]
    else:
        a = p.get('desde', p.get('min', 1)); b = p.get('hasta', p.get('max', 10))
        nums = [str(n) for n in sorted(distintos(L, max(0, a), b, 3))]
    h = ''
    for i, num in enumerate(nums):
        y = i * 72; g = linea(0, y + 6, 690, y + 6, 1, '#999') + linea(0, y + 62, 690, y + 62, 1, '#999'); paso = len(num) * 32 + 30; x = 8
        for k in range(min(7, 680 // paso)):
            for j, c in enumerate(num): g += trazo_cifra(c, x + j * 32, y + 10, .5, k == 0)
            x += paso
        h += g
    return Act('repasar-numeros', 'escribir', L.M('Repasá los números.'), 'empiecen en el punto y digan el número.', svg(690, 216, h))

# ───────── comparar
def dos_grupos(L, igual_una=False):
    out = []
    for i in range(3):
        a, b = distintos(L, 2, 9, 2)
        if igual_una and i == 2: b = a
        out.append((a, b))
    return out

@recurso('encerrar-el-que-tiene-mas', MA, (1,), 'encerrar', 3)
def encerrar_mas(L):
    p = P(L, 'mas_menos', 'parejas', 'igual', 'mayor_menor')
    if not p: return None
    menos = L.rng.random() < .5; h = ''
    for i, (a, b) in enumerate(dos_grupos(L)):
        y = i * 92; e = cosa(L)[0]
        for k, n in enumerate((a, b)):
            x = k * 350 + 5
            marca = 'stroke-width="7"' if i == 0 and ((n == min(a, b)) if menos else (n == max(a, b))) else ''
            h += rect(x, y + 4, 330, 82, 40, '#fff', 2, marca) + monton(e, n, x + 20, y + (22 if n <= 7 else 6), 300, 38, 7 if n <= 7 else 5)
        if i == 0: h += ej(345, y + 10)
    return Act('encerrar-el-que-tiene-mas', 'encerrar', L.M('Encerrá donde hay ' + ('menos.' if menos else 'más.')), 'primero que cuente los dos grupos.', svg(690, 280, h))

@recurso('igual-o-distinto', MA, (1,), 'decidir', 3)
def igual_distinto(L):
    if not P(L, 'igual', 'mas_menos', 'parejas'): return None
    pares = dos_grupos(L, True); L.rng.shuffle(pares); h = ''
    for i, (a, b) in enumerate(pares):
        y = i * 80; e = cosa(L)[0]
        h += rect(4, y + 4, 250, 70) + monton(e, a, 9, y + (21 if a <= 5 else 4), 240, 40 if a <= 5 else 32, 5) + rect(262, y + 4, 250, 70) + monton(e, b, 267, y + (21 if b <= 5 else 4), 240, 40 if b <= 5 else 32, 5)
        h += circ(560, y + 38, 27) + txt(560, y + 49, '=', 32) + circ(640, y + 38, 27) + txt(640, y + 49, '≠', 32)
    return Act('igual-o-distinto', 'pintar', L.M('¿Igual o distinto? Pintá.'), '= quiere decir la misma cantidad; ≠, distinta cantidad.', svg(690, 244, h))

@recurso('unir-de-a-uno', MA, (1,), 'unir', 3)
def parejas(L):
    if not P(L, 'parejas', 'alcanza'): return None
    a, b = distintos(L, 4, 8, 2); e1, e2 = cosa(L, 2); h = ''
    for k, (n, e) in enumerate(((a, e1), (b, e2))):
        for i in range(n): h += dibujo_svg(e, 20 + i * 82, 6 + k * 150, 52) + circ(46 + i * 82, 72 if k == 0 else 142, 5, '#111')
    h += txt(150, 250, '¿ALCANZAN?', 24) + rect(300, 222, 90, 42, 20) + txt(345, 251, 'SÍ', 24) + rect(410, 222, 90, 42, 20) + txt(455, 251, 'NO', 24)
    return Act('unir-de-a-uno', 'unir', L.M('Uní de a uno.'), f'cada uno de arriba va con uno de abajo, sin contar. Después: ¿alcanzan los de abajo para todos los de arriba?', svg(690, 270, h))

@recurso('dibujar-para-igualar', MA, (1,), 'dibujar', 3)
def agregar(L):
    if not P(L, 'agregar', 'igual'): return None
    h = ''; e = cosa(L)[0]
    for i in range(3):
        a, b = sorted(distintos(L, 2, 8, 2)); y = i * 90
        h += rect(4, y + 4, 330, 80) + monton(e, b, 12, y + 24 if b <= 7 else y + 6, 320, 40 if b <= 7 else 34, 7) + rect(354, y + 4, 330, 80) + monton(e, a, 362, y + 24 if a <= 7 else y + 6, 320, 40 if b <= 7 else 34, 7)
        if i == 0: h += ''.join(circ(362 + (j % 7) * (44 if b <= 7 else 38) + 20, (y + 24 if a <= 7 else y + 6) + (j // 7) * 38 + 20, 15, '#bbb') for j in range(a, b)) + ej(640, y + 78)
    return Act('dibujar-para-igualar', 'dibujar', L.M('Dibujá los que faltan.'), 'los dos cuadros tienen que quedar con la misma cantidad. Puede dibujar bolitas.', svg(690, 274, h))

@recurso('tachar-para-que-queden', MA, (1,), 'tachar', 3)
def tachar(L):
    if not P(L, 'quitar', 'restar', 'problema') : return None
    if P(L, 'problema') and P(L, 'problema').get('tipo') not in ('quitar', 'falta_resta'): return None
    e = cosa(L)[0]; h = ''
    for i in range(3):
        n = L.rng.randint(6, 10); q = L.rng.randint(2, n - 2); y = i * 70
        h += casilla(4, y + 8, 60, 52) + txt(34, y + 44, q, 28) + rect(76, y + 4, 520, 60) + monton(e, n, 90, y + 16, 500, 40, 10)
        if i == 0:
            for j in range(n - q): h += linea(90 + j * 44, y + 16, 130 + j * 44, y + 56, 4, '#777') + linea(130 + j * 44, y + 16, 90 + j * 44, y + 56, 4, '#777')
            h += ej(645, y + 40)
    return Act('tachar-para-que-queden', 'tachar', L.M('Tachá hasta que queden.'), 'el número de la izquierda dice cuántos tienen que quedar sin tachar.', svg(690, 214, h))

# ───────── serie, orden, recta, cuadro
def rango_serie(L):
    p = P(L, 'falta', 'serie', 'cuadro', 'anterior_siguiente', 'comparar2', 'comparar3', 'comparar4', 'ordenar3', 'orden3', 'orden4', 'vecinos4', 'recta100', 'recta1000', 'recta10000') or {}
    m = p.get('modo', '')
    if m in ('comparar3', 'orden3', 'recta1000'): return 100, 999, 1
    if m in ('comparar4', 'orden4', 'vecinos4', 'recta10000'): return 1000, 9999, 1
    a = p.get('desde', p.get('min', 1 if L.grado == 1 else 100)); b = p.get('hasta', p.get('max', 100 if L.grado == 1 else 200))
    if a >= b: a = max(0, b - 40)
    return a, b, p.get('de', 1)

SERIES = ('falta', 'serie', 'saltos', 'redondos', 'redondo', 'redondos3', 'decenas_op', 'serie_prop', 'miles', 'centenas')
def paso_de(L):
    p = P(L, *SERIES)
    if not p: return None
    m = p['modo']
    if m == 'saltos': return p.get('de', 2), 0, 100 if L.grado == 1 else 200, 1
    if m in ('redondos', 'redondo', 'decenas_op'): return 10, 0, p.get('max', 100), -1 if p.get('que') in ('atras10', 'restar') else 1
    if m == 'redondos3': return 100, 0, 1000, 1
    if m == 'miles': return 1000, 0, 10000, 1
    if m == 'centenas': return 10, 100, min(1000, 100 * (p.get('max', 3) + 1)), 1
    if m == 'serie_prop': k = L.rng.choice([3, 4, 6]); return k, 0, k * 10, 1
    a, b, d = rango_serie(L); return d, a, b, -1 if p.get('dir') == 'baja' else 1

@recurso('tren-de-numeros', MA, (1, 2), 'completar', 3)
def tren(L):
    s = paso_de(L)
    if not s: return None
    d, a, b, sentido = s; h = ''; n = 8
    for f in range(3):
        tope = max(0, (b - a) // d - n + 1); k = L.rng.randint(0, tope); seq = [a + d * (k + i) for i in range(n)]
        if sentido < 0: seq.reverse()
        huecos = L.rng.sample(range(2, n), 3 if L.ciclo == 1 else 5)
        y = f * 74
        for i, v in enumerate(seq):
            x = 6 + i * 85; h += rect(x, y + 8, 74, 44, 8) + circ(x + 18, y + 58, 7, '#111') + circ(x + 56, y + 58, 7, '#111') + ('' if i in huecos else txt(x + 37, y + 39, mil(v), 22 if v < 1000 else 18))
            if i < n - 1: h += linea(x + 74, y + 40, x + 85, y + 40)
    return Act('tren-de-numeros', 'escribir', L.M('Completá los vagones.'), 'digan la serie en voz alta antes de escribir.', svg(690, 222, h))

@recurso('camino-de-saltos', MA, (1, 2), 'completar', 3)
def saltos(L):
    s = paso_de(L)
    if not s: return None
    d, a, b, sentido = s; n = 9; k = L.rng.randint(0, max(0, (b - a) // d - n + 1)); seq = [a + d * (k + i) for i in range(n)]
    if sentido < 0: seq.reverse()
    signo = ('+' if sentido > 0 else '−') + mil(d)
    h = linea(10, 120, 680, 120, 4)
    for i, v in enumerate(seq):
        x = 40 + i * 76; h += linea(x, 110, x, 130, 3) + rect(x - 33, 140, 66, 42, 8) + (txt(x, 168, mil(v), 20 if v < 1000 else 16) if i in (0, 1, 4) else '')
        if i < n - 1: h += f'<path d="M{x} 108 Q{x+38} 40 {x+76} 108" fill="none" stroke="#111" stroke-width="2.5" stroke-dasharray="{"0" if i == 0 else "5 5"}"/>' + txt(x + 38, 62, signo, 17)
    return Act('camino-de-saltos', 'escribir', L.M('Saltá y escribí.'), f'cada salto es {signo}.', svg(690, 190, h))

@recurso('anterior-y-siguiente', MA, (1, 2), 'escribir', 3)
def vecinos(L):
    if not P(L, 'anterior_siguiente', 'vecinos4', 'falta'): return None
    a, b, _ = rango_serie(L); ns = distintos(L, a + 1, b - 1, 6); h = ''
    for i, n in enumerate(ns):
        x, y = (i % 2) * 345, (i // 2) * 76
        h += casilla(x + 25, y + 22, 84, 48, mil(n - 1) if i == 0 else '') + f'<path d="M{x+119} {y+30} L{x+170} {y+4} L{x+221} {y+30} V{y+70} H{x+119} Z" fill="#fff" stroke="#111" stroke-width="2.5"/>' + txt(x + 170, y + 57, mil(n), 24) + casilla(x + 231, y + 22, 84, 48, mil(n + 1) if i == 0 else '')
        if i == 0: h += ej(x + 40, y + 14)
    return Act('anterior-y-siguiente', 'escribir', L.M('¿Quién va antes y después?'), 'en la casa está el número; a los costados, sus vecinos.', svg(690, 230, h))

@recurso('cuadro-de-numeros', MA, (1,), 'completar', 3)
def cuadro(L):
    p = P(L, 'cuadro', 'redondos')
    if not p: return None
    hasta = p.get('hasta', 100); ini = 0 if hasta <= 50 else L.rng.choice([0, 2, 4, 5]) * 10; filas = min(5, math.ceil((hasta - ini) / 10)); h = ''
    nums = list(range(ini + 1, ini + filas * 10 + 1)); huecos = set(L.rng.sample(nums[2:], len(nums) // 3))
    que = p.get('que', 'falta'); col = L.rng.randint(1, 10)
    for i, n in enumerate(nums):
        x, y = (i % 10) * 68 + 5, (i // 10) * 52 + 4
        h += rect(x, y, 68, 52, 0, '#fff', 2) + ('' if n in huecos else txt(x + 34, y + 35, n, 23))
    extra = {'fila': 'Después, pintá una fila entera y lean sus números.', 'columna': 'Después, pintá una columna entera: ¿qué número se repite al final?', 'bajar': 'Después, desde un número bajen una casilla: ¿cuánto creció?'}.get(que, '')
    return Act('cuadro-de-numeros', 'escribir', L.M('Completá el cuadro.'), 'cuenten por filas. ' + extra, svg(690, filas * 52 + 10, h))

@recurso('unir-los-puntos', MA, (1,), 'unir', 3)
def puntos(L):
    p = P(L, 'falta', 'contar', 'cuadro', 'saltos', 'redondo', 'anterior_siguiente', 'ordenar3', 'mayor_menor')
    if not p: return None
    figuras = {'estrella': [(345,10),(378,100),(470,102),(398,158),(424,250),(345,196),(266,250),(292,158),(220,102),(312,100)],
      'casa': [(250,270),(250,200),(250,130),(298,92),(345,54),(392,92),(440,130),(440,200),(440,270),(345,270)],
      'barco': [(190,190),(262,190),(345,190),(345,30),(440,160),(372,168),(430,196),(500,190),(440,260),(250,260)],
      'cohete': [(345,15),(385,75),(388,170),(440,250),(380,225),(345,262),(310,225),(250,250),(302,170),(305,75)],
      'pez': [(180,140),(250,75),(345,60),(430,100),(510,60),(505,140),(510,220),(430,180),(345,220),(250,205)]}
    nombre = L.rng.choice(sorted(figuras)); pts = figuras[nombre]; n = len(pts)
    if p['modo'] == 'saltos': seq = [p['de'] * i for i in range(1, n + 1)]
    elif p['modo'] == 'redondo' : seq = [10 * i for i in range(1, n + 1)]
    else:
        a, b = p.get('desde', p.get('min', 1)), p.get('hasta', p.get('max', 10))
        a = 1 if b - a < n - 1 else L.rng.randint(a, b - n + 1); seq = list(range(a, a + n))
    h = ''
    pts = [(x, y + 22) for x, y in pts]
    for (x, y), v in zip(pts, seq): h += circ(x, y, 5.5, '#111') + txt(x + (-22 if x < 345 else 22), y + (-6 if y < 140 else 18), v, 20)
    h += linea(*pts[0], *pts[1], 3, '#999')
    return Act('unir-los-puntos', 'unir', L.M(f'Uní desde el {seq[0]}.'), f'que siga los números en orden y al final cierre con el primero. ¿Qué apareció?', svg(690, 312, h))

@recurso('globos-en-orden', MA, (1, 2), 'ordenar', 3)
def ordenar_globos(L):
    p = P(L, 'ordenar3', 'orden3', 'orden4', 'mayor_menor', 'falta', 'comparar2')
    if not p: return None
    a, b, _ = rango_serie(L); desc = p.get('orden') == 'desc'; h = ''; k = 4 if L.ciclo == 1 else 5
    for f in range(2):
        ns = distintos(L, a, b, k); y = f * 150
        for i, n in enumerate(ns):
            x = 70 + i * (560 // (k - 1)); h += f'<ellipse cx="{x}" cy="{y+40}" rx="46" ry="36" fill="#fff" stroke="#111" stroke-width="2.5"/>' + txt(x, y + 49, mil(n), 24 if n < 1000 else 20) + f'<path d="M{x} {y+76} q-8 8 0 16" fill="none" stroke="#111" stroke-width="2"/>'
        for i in range(k): h += casilla(40 + i * (640 // k), y + 96, 90, 42, mil((max if desc else min)(ns)) if f == 0 and i == 0 else '')
        if f == 0: h += ej(40, y + 140)
    return Act('globos-en-orden', 'escribir', L.M('Ordená de ' + ('mayor a menor.' if desc else 'menor a mayor.')), 'que tache cada globo cuando lo usa.', svg(690, 296, h))

@recurso('signo-mayor-menor', MA, (1, 2), 'escribir', 2)
def signos(L):
    if not P(L, 'comparar2', 'comparar3', 'comparar4', 'mayor_menor'): return None
    a, b, _ = rango_serie(L); h = ''
    for i in range(8):
        x, y = (i % 2) * 345, (i // 2) * 62; m, n = distintos(L, a, b, 2)
        if L.ciclo == 1:
            for k, v in enumerate((m, n)):
                gris = i == 0 and v == max(m, n)
                h += rect(x + 40 + k * 150, y + 8, 110, 46, 20, '#ccc' if gris else '#fff') + txt(x + 95 + k * 150, y + 40, v, 26)
        else:
            h += txt(x + 90, y + 40, mil(m), 28) + circ(x + 172, y + 30, 22) + txt(x + 255, y + 40, mil(n), 28)
            if i == 0: h += txt(x + 172, y + 39, '>' if m > n else '<', 26, True)
        if i == 0 and L.ciclo == 1: h += ej(x + 20, y + 62)
    orden = L.M('Pintá el número mayor.') if L.ciclo == 1 else 'Escribí < o >.'
    return Act('signo-mayor-menor', 'pintar' if L.ciclo == 1 else 'escribir', orden, 'primero miren la cifra que está más a la izquierda.', svg(690, 258, h))

@recurso('recta-numerica', MA, (1, 2), 'ubicar', 3)
def recta(L):
    p = P(L, 'recta100', 'recta1000', 'recta10000')
    if not p: return None
    tope = {'recta100': 100, 'recta1000': 1000, 'recta10000': 10000}[p['modo']]; d = tope // 10; h = ''
    for f in range(2):
        y = 40 + f * 130; h += linea(25, y, 665, y, 3.5)
        for i in range(11):
            x = 40 + i * 61; h += linea(x, y - 9, x, y + 9, 3)
            if i in (0, 10) or (f == 0 and i == 5): h += txt(x, y + 34, mil(i * d), 16)
        for k, i in enumerate(sorted(L.rng.sample([1, 2, 3, 4, 6, 7, 8, 9], 3))):
            x = 40 + i * 61; h += linea(x, y - 10, 200 + k * 160, y + 58, 1.5, '#777') + casilla(150 + k * 160, y + 58, 100, 36)
    return Act('recta-numerica', 'escribir', L.M('Escribí cada número.'), f'la recta va de {mil(d)} en {mil(d)}.', svg(690, 270, h))
