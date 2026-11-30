"""Matemática 1º: ejercicios armados con el TEMA de la lección (modo y que/tipo) en cuatro formatos distintos."""
from base import *
from registro import recurso
from comun import caja
from rec_mate import MA, ej, cosa
from reglas import temas_de

def fila(e, n, x, y, t=24, tachadas=0, por=10):
    h = ''
    for i in range(n):
        cx, cy = x + (i % por) * (t + 3), y + (i // por) * (t + 3); h += dibujo_svg(e, cx, cy, t)
        if i >= n - tachadas: h += linea(cx, cy + t, cx + t, cy, 3)
    return h
def grande(s, t=27): return lambda x, y, s=s: txt(x + 150, y + 40, s, t)
def dos_filas(e, a, b, rot=''):
    return lambda x, y: fila(e, a, x + 4, y + 4, 28) + fila(e, b, x + 4, y + 36, 28) + (txt(x + 282, y + 40, rot, 14) if rot else '')
def grupos(e, a, b):
    return lambda x, y: fila(e, a, x + 2, y + 6, 22, 0, 5) + txt(x + 146, y + 40, '+', 30) + fila(e, b, x + 168, y + 6, 22, 0, 5)
def quita(e, a, b): return lambda x, y: fila(e, a, x + 4, y + 20, 24, b)
def bolas(a, b=None):
    def f(x, y):
        h = ''.join(circ(x + 20 + i * 24, y + 32, 9, '#111') for i in range(a))
        if b is None: h += linea(x + 150, y + 4, x + 150, y + 60, 3, '#111')
        else: h += txt(x + 156, y + 42, '+', 28) + ''.join(circ(x + 190 + i * 24, y + 32, 9, '#111') for i in range(b))
        return h
    return f
def diez(n):
    def f(x, y): return ''.join(rect(x + 40 + (k % 5) * 30, y + 4 + (k // 5) * 29, 30, 29, 0, '#fff', 2) + (circ(x + 55 + (k % 5) * 30, y + 18 + (k // 5) * 29, 9, '#111') if k < n else '') for k in range(10))
    return f
def columna(arriba, abajo='?'):
    return lambda x, y: rect(x + 110, y + 2, 70, 31, 0, '#fff', 2) + txt(x + 145, y + 25, arriba, 22) + rect(x + 110, y + 33, 70, 31, 0, '#eee', 2) + txt(x + 145, y + 56, abajo, 22)
def serie(xs):
    return lambda x, y: ''.join(rect(x + 10 + i * 70, y + 12, 62, 44, 6, '#fff', 2) + txt(x + 41 + i * 70, y + 43, v, 24) for i, v in enumerate(xs))
def monedas(vs):
    return lambda x, y: ''.join(circ(x + 30 + i * 54, y + 32, 24, '#fff') + txt(x + 30 + i * 54, y + 39, f'${v}', 17) for i, v in enumerate(vs))
def recta(desde, salto):
    def f(x, y):
        h = linea(x + 10, y + 46, x + 300, y + 46, 2.5, '#111')
        for i in range(11): h += linea(x + 15 + i * 28, y + 40, x + 15 + i * 28, y + 52, 2, '#111') + txt(x + 15 + i * 28, y + 64, i, 13)
        return h + circ(x + 15 + desde * 28, y + 46, 7, '#111') + txt(x + 150, y + 22, f'SALTÁ {"+" if salto > 0 else "−"}{abs(salto)}', 20)
    return f
def tecla(k): return lambda x, y: rect(x + 118, y + 6, 70, 54, 10) + txt(x + 153, y + 44, k, 30)

def cerca(L, r, paso=1):
    """Otras dos opciones creíbles."""
    cand = [v for v in (r - paso, r + paso, r + 2 * paso, r - 2 * paso) if 0 <= v <= 100 and v != r]
    return L.rng.sample(cand, 2)

def item(L, tema):
    """Un ejercicio del tema: (dibujo, respuesta, otras dos opciones)."""
    R = L.rng; e = cosa(L)[0]
    def num(d, r, paso=1): return (d, r, cerca(L, r, paso))
    if tema in ('parejas', 'alcanza', 'restar/comparar', 'problema/comparar'):
        b = R.randint(2, 5); d = R.randint(1, 3); return num(dos_filas(e, b + d, b), d)
    if tema in ('agregar', 'quitar'):
        b = R.randint(2, 5); d = R.randint(1, 3)
        ag = tema == 'agregar' if not {'agregar', 'quitar'} <= temas_de(L.modos) else R.random() < .5
        return num(dos_filas(e, b + d, b, 'AGREGÁ' if ag else 'QUITÁ'), d)
    if tema in ('cuadro/fila', 'cuadro/falta'):
        n = R.randint(1, 98); n -= 1 if n % 10 == 0 else 0
        return num(serie([max(n - 1, 0), n, '?']), n + 1) if n < 99 else item(L, tema)
    if tema in ('cuadro/columna', 'cuadro/bajar'):
        tope = max(d.get('hasta', 100) for d in L.modos); n = R.randint(1, tope - 10); return num(columna(n), n + 10, 10 if n % 2 else 1)
    if tema == 'anterior_siguiente':
        d = next(m for m in L.modos if m.get('modo') == tema); n = R.randint(d.get('min', 2), d.get('max', 19))
        antes = R.random() < .5; return num(grande(('ANTES DE ' if antes else 'DESPUÉS DE ') + str(n), 24), n - 1 if antes else n + 1)
    if tema == 'redondo':
        tope = max(d.get('max', 100) for d in L.modos if d.get('modo') == 'redondo'); n = R.randrange(19, tope, 10); return num(serie([n - 1, n, '?']), n + 1, 10)
    if tema == 'redondos':
        i = R.randint(1, 8) * 10; return num(serie([i, i + 10, '?']), i + 20, 10)
    if tema == 'saltos':
        s = R.choice([d['de'] for d in L.modos if d.get('de')] or [2]); i = s * R.randint(0, 6); return num(serie([i, i + s, i + 2 * s, '?']), i + 3 * s, s)
    if tema in ('ordenar3/desc', 'ordenar3/asc'):
        ns = R.sample(range(11, 99), 3); desc = tema.endswith('desc'); r = max(ns) if desc else min(ns)
        return (lambda x, y, ns=ns, desc=desc: txt(x + 150, y + 22, 'EL MAYOR' if desc else 'EL MENOR', 15) + txt(x + 150, y + 52, '  ·  '.join(map(str, ns)), 25), r, [v for v in ns if v != r])
    if tema == 'recta100/saltar':
        s = R.choice([2, 3, 4]) * R.choice([1, -1]); i = R.randint(4, 6); return num(recta(i, s), i + s)
    if tema == 'dinero/contar':
        vs = sorted([R.choice([1, 2, 5, 10]) for _ in range(R.randint(3, 5))], reverse=True); return num(monedas(vs), sum(vs))
    if tema == 'dinero/pagar':
        a, b = R.sample([1, 2, 5, 10], 2); c = R.choice([1, 2, 5]); p = a + b + c; return num(monedas([a, b, c]), p)
    if tema == 'dinero/falta':
        p = R.randint(7, 20); tiene = R.randint(2, p - 1); return num(grande(f'CUESTA ${p} · DOY ${tiene}', 21), p - tiene)
    if tema == 'diez/falta':
        n = R.randint(1, 9); return num(diez(n), 10 - n)
    if tema == 'dobles/espejo':
        n = R.randint(1, 6); return num(bolas(n), 2 * n, 2)
    if tema == 'dobles/iguales':
        n = R.randint(1, 10); return num(grande(f'{n} + {n}'), 2 * n, 2)
    if tema == 'dobles/casi':
        n = R.randint(1, 9); a, b = R.choice([(n, n + 1), (n + 1, n)]); return num(grande(f'{a} + {b}'), a + b)
    if tema in ('decenas_op/restar', 'decenas_op/sumar'):
        if tema.endswith('restar'): a = R.randint(3, 10) * 10; b = R.randrange(10, a, 10); return num(grande(f'{a} − {b}'), a - b, 10)
        a = R.randint(1, 8) * 10; b = R.randrange(10, 101 - a, 10); return num(grande(f'{a} + {b}'), a + b, 10)
    if tema == 'decenas/cuantas':
        d, u = R.randint(1, 7), R.randint(1, 9)
        return (lambda x, y, d=d, u=u: ''.join(rect(x + 20 + k * 17, y + 8, 11, 50, 2, '#fff', 2) for k in range(d)) + ''.join(circ(x + 180 + (k % 5) * 22, y + 22 + (k // 5) * 24, 7, '#111') for k in range(u)), 10 * d + u, [v for v in (10 * u + d, d + u, 10 * d + u + 10, 10 * d + u + 1) if v != 10 * d + u][:2])
    if tema == 'decenas/armar':
        d, u = R.randint(1, 8) * 10, R.randint(1, 9); return num(grande(f'{d} + {u}'), d + u, 10)
    if tema == 'problema/juntar':
        a, b = R.randint(2, 9), R.randint(2, 9); return num(grupos(e, a, b), a + b)
    if tema in ('problema/agregar', 'problema/avanzar'):
        a, b = R.randint(3, 12), R.randint(2, 7)
        t = f'ESTOY EN {a} · AVANZO {b}' if tema.endswith('avanzar') else f'HAY {a} · LLEGAN {b}'
        return num(grande(t, 21), a + b)
    if tema == 'problema/quitar':
        a = R.randint(4, 10); b = R.randint(1, a - 1); return num(quita(e, a, b), a - b)
    if tema in ('problema/operacion', 'problema/mezcla'):
        a = R.randint(4, 9); b = R.randint(1, a - 2) if a > 3 else 1; resta = R.random() < .5
        d = quita(e, a, b) if resta else grupos(e, min(a, 9), b)
        r, o = (f'{a} − {b}', [f'{a} + {b}', f'{a} − {b + 1}']) if resta else (f'{a} + {b}', [f'{a} − {b}', f'{a} + {b + 1}'])
        return (d, r, o)
    if tema == 'calcu/partes':
        k, r = R.choice([('C', 'BORRA'), ('+', 'SUMA'), ('−', 'RESTA'), ('=', 'DA')])
        return (tecla(k), r, R.sample([v for v in ('BORRA', 'SUMA', 'RESTA', 'DA') if v != r], 2))
    if tema == 'calcu/controlar':
        a, b = R.randint(2, 9), R.randint(1, 8); s = R.choice('+−')
        if s == '−' and b > a: a, b = b, a
        v = a + b if s == '+' else a - b; bien = R.random() < .5
        return (grande(f'{a} {s} {b} = {v if bien else v + R.choice([1, 2, 10])}'), 'BIEN' if bien else 'MAL', ['MAL' if bien else 'BIEN'])
    if tema == 'calcu/uno_diez':
        menos = any(d.get('op') == 'menos10' for d in L.modos) and R.random() < .5
        n = R.randint(12, 89); s, k = ('−', 10) if menos else ('+', R.choice([1, 10])); return num(grande(f'{n} {s} {k}'), n - k if menos else n + k, 1 if k == 10 else 10)
    return None

TEMAS = ['decenas/cuantas', 'decenas/armar', 'parejas', 'alcanza', 'restar/comparar', 'problema/comparar', 'agregar', 'quitar', 'cuadro/fila', 'cuadro/falta', 'cuadro/columna', 'cuadro/bajar',
         'anterior_siguiente', 'redondo', 'redondos', 'saltos', 'ordenar3/desc', 'ordenar3/asc', 'recta100/saltar', 'dinero/contar', 'dinero/pagar', 'dinero/falta',
         'diez/falta', 'dobles/espejo', 'dobles/iguales', 'dobles/casi', 'decenas_op/restar', 'decenas_op/sumar', 'problema/juntar', 'problema/agregar',
         'problema/avanzar', 'problema/quitar', 'problema/operacion', 'problema/mezcla', 'calcu/partes', 'calcu/controlar', 'calcu/uno_diez']

def items(L, n, distintas=False):
    ts = [t for t in TEMAS if t in temas_de(L.modos)]
    if not ts: return None
    out, vistos = [], set()
    for k in range(200):
        it = item(L, ts[len(out) % len(ts)])
        clave = (it[0](0, 0), str(it[1]))
        if clave in vistos or (distintas and str(it[1]) in {str(o[1]) for o in out}): continue
        vistos.add(clave); out.append(it)
        if len(out) == n: return out
    return None

def ayuda(L, base_):
    ts = temas_de(L.modos)
    if ts & {'parejas', 'alcanza', 'restar/comparar', 'problema/comparar'}: return 'pregunte cuántos más hay en la fila de arriba. ' + base_
    if ts & {'agregar', 'quitar'}: return 'pregunte cuántos hay que agregar o quitar para que las dos filas queden iguales. ' + base_
    if ts & {'dobles/espejo'}: return 'la raya es el espejo: pregunte el doble. ' + base_
    if ts & {'decenas/cuantas'}: return 'cada barra es 10 y cada punto es 1. ' + base_
    if ts & {'calcu/partes'}: return 'pregunte qué hace cada tecla. ' + base_
    return base_

@recurso('m1-encerrar-la-respuesta', MA, (1,), 'm1-encerrar', 2)
def encerrar(L):
    its = items(L, 4)
    if L.grado != 1 or not its: return None
    h = ''
    for i, (d, r, o) in enumerate(its):
        y = i * 84; ops = [r] + list(o); L.rng.shuffle(ops); h += rect(2, y + 2, 316, 72, 12, '#fff', 1.5) + d(8, y + 6)
        ancho = 360 // len(ops)
        for k, v in enumerate(ops):
            cx = 328 + k * ancho + ancho / 2
            h += rect(cx - 52, y + 14, 104, 48, 24, '#fff', 2.5, 'stroke-width="7"' if i == 0 and v == r else '') + txt(cx, y + 46, v, 22)
        if i == 0: h += ej(648, y + 80)
    return Act('m1-encerrar-la-respuesta', 'encerrar', L.M('Encerrá la respuesta.'), ayuda(L, 'lean juntos cada ejercicio; puede contar con los dedos.'), svg(690, 338, h))

@recurso('m1-unir-con-la-respuesta', MA, (1,), 'm1-unir', 2)
def unir(L):
    its = items(L, 4, distintas=True)
    if L.grado != 1 or not its: return None
    der = list(range(4))
    while der == [0, 1, 2, 3]: L.rng.shuffle(der)
    h = ''
    for i, (d, r, o) in enumerate(its):
        y = i * 84; h += rect(2, y + 2, 316, 72, 12, '#fff', 1.5) + d(8, y + 6) + circ(340, y + 38, 6, '#111') + circ(520, y + 38, 6, '#111') + rect(540, y + 12, 140, 52, 12) + txt(610, y + 47, its[der[i]][1], 24)
    h += linea(340, 38, 520, der.index(0) * 84 + 38, 5, '#999') + ej(430, 14)
    return Act('m1-unir-con-la-respuesta', 'unir', L.M('Uní con una línea.'), ayuda(L, 'resuelvan uno por uno antes de unir.'), svg(690, 338, h))

@recurso('m1-resolver-y-escribir', MA, (1,), 'm1-escribir', 2)
def escribir(L):
    its = items(L, 4)
    if L.grado != 1 or not its or temas_de(L.modos) & {'calcu/partes', 'calcu/controlar', 'problema/operacion', 'problema/mezcla'}: return None
    h = ''
    for i, (d, r, o) in enumerate(its):
        y = i * 84; h += rect(2, y + 2, 460, 72, 12, '#fff', 1.5) + d(70, y + 6) + txt(500, y + 50, '→', 32) + caja(540, y + 10, 110, 56, 10) + (txt(595, y + 49, r, 28, True) if i == 0 else '')
        if i == 0: h += ej(645, y + 80)
    return Act('m1-resolver-y-escribir', 'escribir', L.M('Resolvé y escribí.'), ayuda(L, 'puede usar los dedos, tapitas o dibujos.'), svg(690, 338, h))

@recurso('m1-recortar-y-pegar', MA, (1,), 'm1-recortar', 2)
def pegar(L):
    its = items(L, 4)
    if L.grado != 1 or not its: return None
    h = ''
    for i, (d, r, o) in enumerate(its):
        y = i * 84; h += rect(2, y + 2, 460, 72, 12, '#fff', 1.5) + d(70, y + 6) + caja(520, y + 8, 130, 60, 6, True)
    sueltas = [it[1] for it in its]; L.rng.shuffle(sueltas)
    h += linea(0, 350, 690, 350, 2, '#111')
    for k, v in enumerate(sueltas): h += caja(70 + k * 140, 368, 130, 60, 6, True) + txt(135 + k * 140, 408, v, 26)
    return Act('m1-recortar-y-pegar', 'recortar', L.M('Recortá y pegá.'), ayuda(L, 'recorte las tarjetas de abajo y pegue cada una en su lugar.'), svg(690, 436, h))
