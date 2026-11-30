"""MATEMÁTICA 1º: cada lección tiene su ficha armada a propósito (PLAN), no elegida de un banco genérico.
Reglas: solo lo enseñado hasta esa lección; ningún número pasa el TOPE; sin signo + antes de 8.4 ni − antes de 9.4;
4 actividades distintas; una sola acción por consigna; se lee, se dice y se traza el número."""
import re, random
from base import *

# número más grande que puede aparecer en cada lección (misión, lección)
def tope(m, n):
    if m == 1: return 10
    if m == 2: return 10 if n == 1 else 20
    if m == 3: return 30 if n == 1 else 50
    if m in (4, 5, 6, 12): return 100
    if m == 7: return {1: 20, 2: 30, 3: 30, 4: 30}[n]
    if m == 15: return {1: 10, 2: 20, 3: 70, 4: 70}[n]
    if m == 11 and n in (2, 4): return 20
    if m == 13 and n == 2: return 20
    return 10

COSAS = ['⭐','⚽','🍎','🎈','🍬','🐟']
def T(x, y, s, t=24, ancla='middle'): return txt(x, y, s, t, False, 700, ancla)
def hueco(x, y, w=60, h=52, v=None): return rect(x, y, w, h, 7) + ('' if v is None else T(x + w/2, y + h*.72, v, h*.52))
def ejemplo(x, y): return txt(x, y, 'EJEMPLO', 13, True, 700)
def cosas(e, n, x, y, t=40, col=5, tachar=0, sep=6):
    h = ''
    for i in range(n):
        cx, cy = x + (i % col) * (t + sep), y + (i // col) * (t + sep)
        h += dibujo_svg(e, cx, cy, t)
        if i >= n - tachar: h += linea(cx - 2, cy + t + 2, cx + t + 2, cy - 2, 4.5)
    return h
def ovalo(cx, cy, rx, ry): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#777" stroke-width="3.5" stroke-dasharray="7 5"/>'
def numero_trazo(n, x, y, alto=60, modelo=False):
    k = alto / 100; s = str(n)
    return ''.join(trazo_cifra(c, x + i * 64 * k, y, k, modelo) for i, c in enumerate(s))
def act(nombre, verbo, orden, adulto, w, h, cuerpo):
    return Act('m1-' + nombre, verbo, orden, adulto, svg(w, h, cuerpo))
def otros(R, r, top, k=2, bajo=1):
    cand = [v for v in (r-1, r+1, r-2, r+2, r+3, r-3) if bajo <= v <= top]
    return R.sample(cand, k)

# ───── contar, leer y escribir números
def contar(R, ns):
    es = R.sample(COSAS, len(ns)); h = ''
    for i, (n, e) in enumerate(zip(ns, es)):
        x, y = (i % 2) * 346, (i // 2) * 122
        h += rect(x+4, y+4, 334, 112) + cosas(e, n, x+14, y+10 if n > 5 else y+34, 44, 5, sep=3) + hueco(x+262, y+32, 62, 56, n if i == 0 else None)
        if i == 0: h += ejemplo(x+293, y+106)
    return act('contar', 'escribir', 'Contá y escribí cuántos hay.', 'que toque cada dibujo una sola vez y diga el número en voz alta.', 690, ((len(ns)+1)//2)*122, h)

def pintar(R, ns):
    e = R.choice(COSAS); h = ''
    for i, n in enumerate(ns):
        y = i * 66 + 22
        h += hueco(4, y+6, 66, 52, n)
        for j in range(10):
            cx = 108 + j * 58
            h += circ(cx, y+32, 27, '#bbb' if i == 0 and j < n else '#fff', 1.5) + dibujo_svg(e, cx-19, y+13, 38)
        if i == 0: h += ejemplo(150, 18)
    return act('pintar', 'pintar', 'Leé el número y pintá.', 'que diga el número antes de pintar esa cantidad.', 690, len(ns)*66+30, h)

def elegir_numero(R, ns, top):
    es = R.sample(COSAS, len(ns)); h = ''
    for i, (n, e) in enumerate(zip(ns, es)):
        y = i * 100; ops = [n] + otros(R, n, top); R.shuffle(ops)
        h += rect(4, y+4, 686, 92) + (cosas(e, n, 14, y+17, 28, 10, sep=3) if n > 10 else cosas(e, n, 18, y+12 if n > 5 else y+31, 36))
        for k, v in enumerate(ops):
            cx = 420 + k * 100; h += circ(cx, y+50, 31) + T(cx, y+60, v, 28)
            if i == 0 and v == n: h += ovalo(cx, y+50, 42, 40)
        if i == 0: h += ejemplo(350, y+56)
    return act('elegir-numero', 'encerrar', 'Contá y encerrá el número.', 'que cuente, diga cuántos hay y busque ese número.', 690, len(ns)*100, h)

def escuchar(R, ns, top):
    h = ''; dichos = []
    for i, n in enumerate(ns):
        x, y = (i % 2) * 346, (i // 2) * 84; ops = [n] + otros(R, n, top, bajo=0 if top > 10 else 1); R.shuffle(ops); dichos.append(f'{i+1}) {n}')
        h += rect(x+4, y+4, 334, 74) + circ(x+30, y+41, 15, '#111') + f'<text x="{x+30}" y="{y+47}" font-size="17" font-weight="700" text-anchor="middle" fill="#fff">{i+1}</text>'
        for k, v in enumerate(ops): h += T(x+102 + k*88, y+53, v, 33)
    return act('escuchar', 'encerrar', 'Escuchá y encerrá el número.', 'lea en voz alta un número por cuadro: ' + ' · '.join(dichos), 690, ((len(ns)+1)//2)*84, h)

def trazar(R, ns):
    h = ''
    for i, n in enumerate(ns):
        y = i * 88; ancho = 52 if n < 10 else (92 if n < 100 else 132)
        h += rect(4, y+4, 686, 80) + numero_trazo(n, 26, y+14, 60, True) + linea(26+ancho+14, y+12, 26+ancho+14, y+76, 2, '#999')
        x = 26 + ancho + 40
        reps = 0
        while x + ancho < 670 and reps < 6:
            if reps < 3: h += numero_trazo(n, x, y+14, 60)
            else: h += rect(x-4, y+12, ancho+4, 66, 4, '#fff', 1.2, 'stroke-dasharray="4 4"')
            x += ancho + 24; reps += 1
    return act('trazar', 'escribir', 'Decí el número y escribilo.', 'que lo diga, lo repase desde el punto negro y después lo escriba solo.', 690, len(ns)*88+4, h)

PALABRA = {1:'UNO',2:'DOS',3:'TRES',4:'CUATRO',5:'CINCO',6:'SEIS',7:'SIETE',8:'OCHO',9:'NUEVE',10:'DIEZ',11:'ONCE',12:'DOCE',13:'TRECE',14:'CATORCE',15:'QUINCE',16:'DIECISÉIS',17:'DIECISIETE',18:'DIECIOCHO',19:'DIECINUEVE',20:'VEINTE'}
def palabras(R, ns):
    h = ''
    for i, n in enumerate(ns):
        y = i * 64; h += hueco(20, y+6, 70, 52, n) + T(130, y+43, PALABRA[n], 28, 'start')
        s = PALABRA[n]
        h += f'<text x="390" y="{y+45}" font-size="34" fill="none" stroke="#777" stroke-width="1.1" stroke-dasharray="2 2" font-weight="700">{s}</text>'
    return act('palabras', 'escribir', 'Leé y pintá la palabra.', 'lean juntos el número y la palabra; después que pinte las letras huecas.', 690, len(ns)*64+6, h)

# ───── comparar grupos
def comparar(R, pares, pide):
    h = ''
    for i, (a, b) in enumerate(pares):
        y = i * 122; e = R.choice(COSAS); gana = 0 if (a > b) == (pide == 'más') else 1
        for k, n in enumerate((a, b)):
            x = 4 + k * 350; h += rect(x, y+4, 336, 94, 18) + cosas(e, n, x+30, y+10 if n > 5 else y+30, 38, 5, sep=6)
            if i == 0 and k == gana: h += ovalo(x+168, y+51, 172, 52)
        if i == 0: h += ejemplo(345, y+118)
    return act('comparar-' + ('mas' if pide == 'más' else 'menos'), 'encerrar', f'Encerrá donde hay {pide}.', 'que mire los dos grupos y cuente cada uno.', 690, len(pares)*122+4, h)

def si_igual(R, pares):
    h = ''
    for i, (a, b) in enumerate(pares):
        y = i * 104; e = R.choice(COSAS)
        for k, n in enumerate((a, b)):
            x = 4 + k * 262; h += rect(x, y+4, 250, 94, 14) + cosas(e, n, x+14, y+12 if n > 5 else y+31, 38)
        for k, s in enumerate(('SÍ', 'NO')):
            cx = 576 + k*76; h += circ(cx, y+51, 31) + T(cx, y+60, s, 22)
            if i == 0 and (a == b) == (s == 'SÍ'): h += ovalo(cx, y+51, 40, 40)
    return act('hay-igual', 'encerrar', '¿Hay igual? Encerrá.', 'pregunte en cada fila: ¿hay la misma cantidad en los dos grupos? La primera es el ejemplo.', 690, len(pares)*104, h)

PARES = [('🐶','🦴'), ('👧','🥤'), ('🐱','🐟'), ('🐦','🥚')]
def parejas(R, pares):
    h = ''; pl = R.sample(PARES, len(pares))
    for i, ((a, b), (ea, eb)) in enumerate(zip(pares, pl)):
        y = i * 168; h += rect(4, y+4, 686, 158)
        for j in range(a): h += dibujo_svg(ea, 24 + j*82, y+14, 50) + circ(49 + j*82, y+72, 5, '#111')
        for j in range(b): h += circ(49 + j*82, y+104, 5, '#111') + dibujo_svg(eb, 24 + j*82, y+112, 46)
        if i == 0: h += linea(49, y+72, 49, y+104, 4, '#777') + ejemplo(640, y+94)
    return act('parejas', 'unir', 'Uní uno con uno.', 'una línea de cada dibujo de arriba a uno de abajo. Después pregunte: ¿cuál sobra?', 690, len(pares)*168, h)

def igualar(R, pares, modo):
    h = ''
    for i, (a, b) in enumerate(pares):          # a > b
        y = i * 116; e = R.choice(COSAS)
        for k, n in enumerate((a, b)):
            x = 4 + k * 350; h += rect(x, y+4, 336, 104, 14) + cosas(e, n, x+22, y+14, 38)
    orden = 'Dibujá hasta que haya igual.' if modo == 'dibujar' else 'Tachá hasta que haya igual.'
    nota = 'en el grupo que tiene menos, que dibuje los que faltan.' if modo == 'dibujar' else 'en el grupo que tiene más, que tache los que sobran.'
    return act('igualar-' + modo, 'dibujar' if modo == 'dibujar' else 'tachar', orden, nota, 690, len(pares)*116, h)

def unir_num(R, ns):
    es = R.sample(COSAS, len(ns)); der = list(ns)
    while any(a == b for a, b in zip(ns, der)): R.shuffle(der)
    h = ''
    for i, (n, e) in enumerate(zip(ns, es)):
        y = i * 94; h += rect(4, y+4, 340, 84) + cosas(e, n, 18, y+10 if n > 5 else y+28, 34) + circ(368, y+46, 7, '#111')
        h += circ(560, y+46, 7, '#111') + hueco(590, y+18, 80, 56, der[i])
    return act('unir-cantidad', 'unir', 'Contá y uní con el número.', 'que cuente cada grupo antes de unir.', 690, len(ns)*94, h)

# ───── caja de diez (los puntos van DENTRO de los casilleros)
def caja10(x, y, n, c=34):
    h = ''
    for i in range(10):
        cx, cy = x + (i % 5)*c, y + (i // 5)*c; h += rect(cx, cy, c, c, 0, '#fff', 2)
        if i < n: h += circ(cx + c/2, cy + c/2, c*.32, '#111', 0)
    return h
def cajas(R, ns):
    h = ''
    for i, n in enumerate(ns):
        y = i * 92; h += caja10(14, y+10, min(n, 10)) + caja10(214, y+10, n-10) + T(420, y+55, '→', 34) + hueco(470, y+17, 100, 58, n if i == 0 else None)
        if i == 0: h += ejemplo(632, y+52)
    return act('caja-diez', 'escribir', 'Contá y escribí el número.', 'la primera caja llena es 10; desde ahí se sigue contando: once, doce…', 690, len(ns)*92, h)
def pintar_cajas(R, ns):
    h = ''
    for i, n in enumerate(ns):
        y = i * 92; h += hueco(8, y+16, 90, 58, n) + caja10(130, y+10, 0) + caja10(340, y+10, 0)
    return act('pintar-cajas', 'pintar', 'Pintá esa cantidad de lugares.', 'primero se llena una caja de diez y después se sigue en la otra.', 690, len(ns)*92, h)
def falta10(R, ns):
    h = ''
    for i, n in enumerate(ns):
        x, y = (i % 2)*346, (i//2)*140
        h += rect(x+4, y+4, 334, 128) + caja10(x+20, y+20, n, 42) + hueco(x+250, y+38, 66, 56, 10-n if i == 0 else None) + T(x+283, y+116, 'FALTAN', 15)
        if i == 0: h += ''.join(circ(x+41 + (k % 5)*42, y+41 + (k//5)*42, 13, '#fff') for k in range(n, 10)) + ejemplo(x+120, y+126)
    return act('falta-diez', 'dibujar', 'Dibujá hasta 10. Escribí cuántos.', 'que dibuje un círculo en cada lugar vacío y cuente los que dibujó.', 690, ((len(ns)+1)//2)*140, h)
def unir10(R, ns):
    der = [10-n for n in ns]
    while any(a + b == 10 for a, b in zip(ns, der)): R.shuffle(der)
    h = ''
    for i, n in enumerate(ns):
        y = i*84; h += caja10(30, y+8, n, 33) + circ(222, y+41, 7, '#111') + circ(450, y+41, 7, '#111') + caja10(480, y+8, der[i], 33)
    return act('parejas-diez', 'unir', 'Uní las cajas que completan 10.', 'junten dos cajas: entre las dos tiene que haber diez puntos.', 690, len(ns)*84, h)

# ───── serie, cuadro, orden
def serie(R, filas):
    """filas: lista de (primero, posiciones vacías)."""
    h = ''
    for i, (a, vac) in enumerate(filas):
        y = i*70
        for k in range(6):
            x = 40 + k*104
            h += rect(x, y+8, 92, 54, 10, '#fff' if k in vac else '#eee') + ('' if k in vac else T(x+46, y+46, a+k, 28))
    return act('trencito', 'escribir', 'Escribí los números que faltan.', 'que lea en voz alta toda la fila, de izquierda a derecha.', 690, len(filas)*70+4, h)
def vecinos(R, ns, ej_=True):
    h = ''
    h += T(200, 24, 'ANTES', 18) + T(490, 24, 'DESPUÉS', 18)
    for i, n in enumerate(ns):
        y = 36 + i*68
        h += hueco(155, y, 90, 54, n-1 if i == 0 else None) + circ(345, y+27, 30, '#eee') + T(345, y+36, n, 27) + hueco(445, y, 90, 54, n+1 if i == 0 else None)
        if i == 0: h += ejemplo(620, y+33)
    return act('antes-despues', 'escribir', 'Escribí el de antes y después.', 'diga: ¿qué número viene justo antes? ¿y justo después?', 690, 36+len(ns)*68, h)
def cuadro(R, desde, filas, vacias):
    cols = 10; c = 66; h = ''
    nums = [desde + i for i in range(filas*cols)]
    vac = set(R.sample(nums[1:], vacias))
    for i, v in enumerate(nums):
        x, y = 14 + (i % cols)*c, 6 + (i//cols)*c
        h += rect(x, y, c, c, 0, '#fff', 2) + ('' if v in vac else T(x+c/2, y+42, v, 25))
    return act('cuadro', 'escribir', 'Completá el cuadro.', 'que lea cada fila en voz alta y escriba los que faltan.', 690, filas*c+14, h)
def cuadro_pintar(R, desde, filas, ns):
    cols = 10; c = 66; h = ''
    for i in range(filas*cols):
        x, y = 14 + (i % cols)*c, 6 + (i//cols)*c
        h += rect(x, y, c, c, 0, '#fff', 2) + T(x+c/2, y+42, desde+i, 25)
    return act('cuadro-pintar', 'pintar', 'Escuchá, buscá y pintá.', 'lea en voz alta, de a uno: ' + ', '.join(map(str, ns)) + '.', 690, filas*c+14, h)
def mayor(R, pares, pide):
    h = ''
    for i, (a, b) in enumerate(pares):
        x, y = (i % 2)*346, (i//2)*104; gana = max(a, b) if pide == 'grande' else min(a, b)
        h += rect(x+4, y+4, 334, 80)
        for k, v in enumerate((a, b)):
            cx = x+90 + k*164; h += T(cx, y+57, v, 40)
            if i == 0 and v == gana: h += ovalo(cx, y+44, 52, 34)
        if i == 0: h += ejemplo(x+170, y+100)
    return act('numero-' + pide, 'encerrar', f'Encerrá el número más {pide}.', 'que lea en voz alta los dos números antes de elegir.', 690, ((len(pares)+1)//2)*104, h)
def escalera(R, grupos_, sube=True):
    """Ordenar escribiendo en una escalera: el dibujo muestra hacia dónde crece."""
    h = ''
    for i, g in enumerate(grupos_):
        y = i*130; orden = sorted(g, reverse=not sube); mez = list(g)
        while mez == orden: R.shuffle(mez)
        h += rect(4, y+4, 686, 118)
        for k, v in enumerate(mez): h += circ(52 + k*86, y+62, 36, '#eee') + T(52 + k*86, y+72, v, 28)
        h += T(312, y+74, '→', 34)
        for k in range(3):
            alto = 36 + (k if sube else 2-k)*28; x = 360 + k*105
            h += rect(x, y+112-alto, 100, alto, 3) + (T(x+50, y+112-alto/2+10, orden[k], 27) if i == 0 else '')
        if i == 0: h += ejemplo(150, y+114)
    orden_txt = 'Subí la escalera: chico a grande.' if sube else 'Bajá la escalera: grande a chico.'
    nota = ('escriben primero el más chico, en el escalón bajo, y al final el más grande, en el escalón alto.' if sube
            else 'escriben primero el más grande, en el escalón alto, y al final el más chico, en el escalón bajo.') + ' Se usan solo esos tres números.'
    return act('escalera-' + ('sube' if sube else 'baja'), 'escribir', orden_txt, nota, 690, len(grupos_)*130, h)
def recta(R, tramos):
    """tramos: (primero, posiciones vacías). 11 marcas de a uno."""
    h = ''
    for i, (a, vac) in enumerate(tramos):
        y = i*100; h += linea(14, y+30, 676, y+30, 3.5) + f'<path d="M676 {y+30} l-12 -7 v14 z" fill="#111"/>'
        for k in range(11):
            x = 32 + k*60; h += linea(x, y+20, x, y+40, 3)
            h += rect(x-27, y+48, 54, 40, 6) if k in vac else T(x, y+76, a+k, 23)
    return act('recta', 'escribir', 'Completá la recta.', 'los números van en orden, de uno en uno, hacia la derecha.', 690, len(tramos)*100, h)
def saltos(R, casos):
    """casos: (empieza, cuántos saltos). Sin signos: se dibujan los saltos."""
    h = ''
    for i, (a, k) in enumerate(casos):
        y = i*132; h += linea(14, y+86, 676, y+86, 3.5)
        for j in range(11):
            x = 32 + j*60; h += linea(x, y+78, x, y+94, 3) + T(x, y+118, j, 22)
        for s in range(k):
            x = 32 + (a+s)*60; h += f'<path d="M{x} {y+76} Q{x+30} {y+26} {x+60} {y+76}" fill="none" stroke="#111" stroke-width="3" stroke-dasharray="6 4"/>'
        h += dibujo_svg('🐸', 32 + a*60 - 24, y+30, 46) + T(560 if a+k < 7 else 90, y+32, 'LLEGA AL', 18) + hueco(620 if a+k < 7 else 150, y+6, 56, 44, a+k if i == 0 else None)
    return act('sapo', 'escribir', '¿Dónde llega el sapo? Escribí.', 'que siga cada salto con el dedo, contando. La primera es el ejemplo.', 690, len(casos)*132, h)
def contar_de_a(R, filas):
    """filas: (primero, de a cuánto, cantidad, vacías). Para contar de 2, 5 o 10: se ven los grupos."""
    h = ''
    for i, (a, s, vac) in enumerate(filas):
        y = i*84; h += T(60, y+36, 'DE', 18) + T(60, y+64, f'{s} EN {s}', 18)
        for k in range(5):
            x = 150 + k*108; v = a + k*s
            h += rect(x, y+14, 94, 56, 26, '#fff' if k in vac else '#eee') + ('' if k in vac else T(x+47, y+52, v, 28))
            if k < 4: h += f'<path d="M{x+60} {y+13} q27 -16 54 0" fill="none" stroke="#111" stroke-width="2"/>'
    return act('contar-de-a', 'escribir', 'Contá a saltos y completá.', 'cuenten juntos en voz alta antes de escribir.', 690, len(filas)*84+4, h)

# ───── dieces y sueltos (barras grandes)
def barra(x, y, q=15): return ''.join(rect(x, y + i*q, q+3, q, 0, '#bbb', 1.6) for i in range(10))
def dibujo_dieces(x, y, d, u, q=15):
    h = ''.join(barra(x + i*(q+6), y, q) for i in range(d))
    x0 = x + d*(q+6) + 12
    return h + ''.join(rect(x0 + (i % 2)*(q+6), y + 10*q - q - (i//2)*(q+5), q+3, q, 0, '#bbb', 1.6) for i in range(u))
def dieces(R, ns, pide):
    h = ''
    for i, n in enumerate(ns):
        x, y = (i % 2)*346, (i//2)*182; d, u = divmod(n, 10)
        h += rect(x+4, y+4, 334, 174) + dibujo_dieces(x+14, y+16, d, u)
        if pide == 'numero':
            h += hueco(x+250, y+60, 74, 58, n if i == 0 else None)
        else:
            h += T(x+292, y+34, 'DIECES', 15) + hueco(x+262, y+42, 60, 46, d if i == 0 else None) + T(x+292, y+112, 'SUELTOS', 15) + hueco(x+262, y+120, 60, 46, u if i == 0 else None)
        if i == 0: h += ejemplo(x+(284 if pide == 'numero' else 205), y+(160 if pide == 'numero' else 30))
    orden = 'Contá las barras y escribí.' if pide == 'numero' else 'Contá dieces y sueltos.'
    return act('barras-' + pide, 'escribir', orden, 'cada barra tiene 10 cuadraditos: se cuenta diez, veinte, treinta… y después los sueltos.', 690, ((len(ns)+1)//2)*182, h)
def pintar_dieces(R, ns):
    h = ''
    for i, n in enumerate(ns):
        y = i*180; h += rect(4, y+4, 686, 172) + hueco(16, y+60, 80, 58, n)
        for b in range(9): h += ''.join(rect(122 + b*38, y+16 + j*15, 21, 15, 0, '#fff', 1.4) for j in range(10))
        for k in range(9): h += rect(500 + (k % 3)*38, y+118 - (k//3)*30, 21, 15, 0, '#fff', 1.4)
        h += T(280, y+10+170, '', 1)
    return act('pintar-barras', 'pintar', 'Pintá barras y cuadraditos.', 'para cada número, una barra entera por cada diez y un cuadradito por cada suelto.', 690, len(ns)*180, h)
def agrupar(R, ns):
    h = ''; y = 0
    for i, n in enumerate(ns):
        e = R.choice(['⭐','⚽','🍎']); alto = ((n+9)//10)*50 + 24
        h += rect(4, y+4, 686, alto) + cosas(e, n, 22, y+16, 40, 10, sep=10) + hueco(574, y+4+alto/2-36, 94, 56) + T(621, y+4+alto/2+44, 'HAY', 17)
        y += alto + 12
    return act('agrupar', 'encerrar', 'Encerrá de a 10 y contá.', 'cada vez que cuenta diez, los encierra juntos; al final cuenta todos y escribe cuántos hay.', 690, y, h)

# ───── dinero
def moneda(x, y, v):
    if v >= 20: return rect(x, y+6, 104, 52, 6, '#eee') + rect(x+7, y+13, 90, 38, 3, 'none', 1.2) + T(x+52, y+42, f'${v}', 24)
    return circ(x+32, y+32, 30) + circ(x+32, y+32, 26, 'none', 1.2) + T(x+32, y+40, f'${v}', 20)
def ancho_m(v): return 114 if v >= 20 else 74
def fila_m(x, y, vs):
    h = ''
    for v in vs: h += moneda(x, y, v); x += ancho_m(v)
    return h
def plata_escuchar(R, filas):
    """filas: (valores que se muestran, valor que dicta el adulto)."""
    h = ''; dichos = []
    for i, (vs, v) in enumerate(filas):
        y = i*84; h += rect(4, y+4, 686, 76) + fila_m(150, y+10, vs); dichos.append(f'fila {i+1}: {v} pesos')
    return act('plata-buscar', 'encerrar', 'Escuchá y encerrá la plata.', 'lea en voz alta cuánta plata hay que encerrar: ' + ' · '.join(dichos) + '.', 690, len(filas)*84, h)
def plata_contar(R, filas):
    h = ''
    for i, vs in enumerate(filas):
        y = i*84; h += rect(4, y+4, 686, 76) + fila_m(24, y+10, vs) + T(510, y+53, 'HAY $', 24) + hueco(570, y+15, 100, 54, sum(vs) if i == 0 else None)
        if i == 0: h += ejemplo(425, y+50)
    return act('plata-contar', 'escribir', 'Contá la plata y escribí.', 'empiecen por el que más vale y sigan contando.', 690, len(filas)*84, h)
def plata_pagar(R, casos):
    """casos: (dibujo, precio, monedas ofrecidas) — se encierran las que hacen justo el precio."""
    h = ''
    for i, (e, p, vs) in enumerate(casos):
        y = i*90; h += rect(4, y+4, 686, 82) + dibujo_svg(e, 18, y+14, 56) + rect(82, y+26, 74, 38, 6, '#eee') + T(119, y+54, f'${p}', 24) + fila_m(180, y+13, vs)
    return act('plata-pagar', 'encerrar', 'Encerrá la plata para pagar.', 'que encierre solo las monedas o billetes que juntan justo el precio de cada cosa.', 690, len(casos)*90, h)
def precios(R, casos, pide):
    h = ''
    for i, par in enumerate(casos):
        x, y = (i % 2)*346, (i//2)*104; h += rect(x+4, y+4, 334, 96)
        gana = (max if pide == 'caro' else min)(p for _, p in par)
        for k, (e, p) in enumerate(par):
            cx = x+22 + k*164; h += dibujo_svg(e, cx+22, y+10, 52) + T(cx+48, y+88, f'${p}', 26)
            if i == 0 and p == gana: h += ovalo(cx+48, y+51, 66, 48)
    return act('precio-' + pide, 'encerrar', f'Encerrá lo más {pide}.', 'lean los dos precios en voz alta. El primero es el ejemplo.', 690, ((len(casos)+1)//2)*104, h)

# ───── juntar, agregar, sacar
def juntar(R, pares, signo=False, llegan=False):
    h = ''
    for i, (a, b) in enumerate(pares):
        y = i*112; e = R.choice(COSAS)
        h += rect(4, y+4, 226, 100, 14) + cosas(e, a, 18, y+14, 36, 5, sep=4) + rect(266, y+4, 226, 100, 14, '#fff', 2.5, 'stroke-dasharray="8 5"' if llegan else '') + cosas(e, b, 280, y+14, 36, 5, sep=4)
        h += T(248, y+66, '+', 36) if signo else (T(248, y+62, '←' if llegan else 'Y', 28))
        h += T(520, y+66, '=' if signo else '→', 34) + hueco(560, y+24, 100, 62, a+b if i == 0 else None)
        if i == 0: h += ejemplo(610, y+104)
    if signo: nombre, orden, nota = 'sumar', 'Sumá y escribí el resultado.', 'se lee «más» y «es igual a»; cuenten todos los dibujos.'
    elif llegan: nombre, orden, nota = 'llegan', 'Llegan más. ¿Cuántos quedan?', 'el grupo de la derecha llega y se suma al primero: que cuente cuántos hay ahora.'
    else: nombre, orden, nota = 'juntar', 'Juntá y escribí cuántos son.', 'que cuente los dos grupos juntos, sin volver a empezar.'
    return act(nombre, 'escribir', orden, nota, 690, len(pares)*112+4, h)
def cuenta_suma(R, pares):
    h = ''
    for i, (a, b) in enumerate(pares):
        y = i*108; e = R.choice(COSAS)
        h += rect(4, y+4, 686, 98) + cosas(e, a, 14, y+12 if a > 5 else y+31, 38, 5, sep=3) + cosas(e, b, 264, y+12 if b > 5 else y+31, 38, 5, sep=3) + T(238, y+62, 'Y', 26)
        for k, (cx, v) in enumerate(((510, a), (578, b), (646, a+b))): h += hueco(cx-24, y+24, 48, 56, v if i == 0 else None)
        h += T(544, y+62, '+', 28) + T(612, y+62, '=', 28)
    return act('armar-suma', 'escribir', 'Mirá y armá la suma.', 'cuente el primer grupo, después el segundo y al final todos. La primera es el ejemplo.', 690, len(pares)*108, h)
def palitos(R, pares):
    h = ''
    for i, (a, b) in enumerate(pares):
        y = i*122; e1, e2 = R.sample(COSAS, 2)
        for k, (n, e) in enumerate(((a, e1), (b, e2))):
            x = 4 + k*275; h += rect(x, y+4, 255, 62, 10) + cosas(e, n, x+12, y+14, 40, 5, sep=6) + rect(x, y+70, 255, 44, 10, '#fff', 2, 'stroke-dasharray="6 5"')
            if i == 0: h += ''.join(linea(x+32 + j*46, y+78, x+32 + j*46, y+106, 4) for j in range(n))
        h += T(610, y+30, 'TODOS', 17) + hueco(565, y+42, 92, 60, a+b if i == 0 else None)
        if i == 0: h += ejemplo(611, y+120)
    return act('palitos', 'dibujar', 'Dibujá palitos y contá todos.', 'un palito debajo por cada dibujo; después se cuentan todos los palitos.', 690, len(pares)*122+4, h)
def quedan(R, casos):
    h = ''
    for i, (n, q) in enumerate(casos):
        x, y = (i % 2)*346, (i//2)*126; e = R.choice(COSAS)
        h += rect(x+4, y+4, 334, 116) + cosas(e, n, x+16, y+16, 40, 5, q, 7) + T(x+292, y+34, 'QUEDAN', 14) + hueco(x+262, y+44, 62, 56, n-q if i == 0 else None)
        if i == 0: h += ejemplo(x+293, y+116)
    return act('quedan', 'escribir', '¿Cuántos quedan? Escribí.', 'los tachados se fueron: se cuentan solo los que no están tachados.', 690, ((len(casos)+1)//2)*126, h)
def tachar_n(R, casos):
    h = ''
    for i, (n, q) in enumerate(casos):
        y = i*76; e = R.choice(COSAS)
        h += rect(4, y+4, 686, 68) + T(66, y+32, 'SACÁ', 17) + T(66, y+62, q, 28) + cosas(e, n, 140, y+17, 40, 10, sep=3) + hueco(595, y+10, 76, 56)
    return act('sacar', 'tachar', 'Tachá y escribí cuántos quedan.', 'en cada fila tache tantos dibujos como dice SACÁ; después cuente los que quedan.', 690, len(casos)*76, h)
def cuenta_resta(R, casos):
    h = ''
    for i, (n, q) in enumerate(casos):
        y = i*100; e = R.choice(COSAS)
        h += rect(4, y+4, 686, 90) + cosas(e, n, 18, y+12 if n > 5 else y+29, 36, 5, q, 6)
        for cx, v in ((420, n), (530, q), (640, n-q)): h += hueco(cx-28, y+20, 56, 56, v if i == 0 else None)
        h += T(475, y+58, '−', 32) + T(585, y+58, '=', 30)
    return act('armar-resta', 'escribir', 'Mirá y armá la resta.', 'primero cuántos había, después cuántos se tacharon y al final cuántos quedan. La primera es el ejemplo.', 690, len(casos)*100, h)
def comparar_cuantos(R, pares, signo=False):
    h = ''; pl = R.sample(PARES, len(pares))
    for i, ((a, b), (ea, eb)) in enumerate(zip(pares, pl)):
        y = i*140; h += rect(4, y+4, 686, 128)
        paso = 43 if signo else 50
        h += ''.join(dibujo_svg(ea, 16 + j*paso, y+14, paso-4) for j in range(a)) + ''.join(dibujo_svg(eb, 16 + j*paso, y+76, paso-4) for j in range(b))
        if signo:
            for cx, v in ((456, a), (550, b), (644, a-b)): h += hueco(cx-28, y+42, 56, 54, v if i == 0 else None)
            h += T(503, y+80, '−', 32) + T(597, y+80, '=', 30)
        else: h += T(612, y+34, 'SOBRAN', 17) + hueco(570, y+44, 84, 58, a-b if i == 0 else None)
        if i == 0: h += ejemplo(490, y+120)
    return act('cuantos-sobran' + ('-resta' if signo else ''), 'escribir', 'Mirá arriba y abajo. Escribí.', ('de los de arriba se quitan los que tienen pareja abajo.' if signo else 'emparejen con el dedo uno de arriba con uno de abajo y cuenten los de arriba que quedan solos.'), 690, len(pares)*140, h)

# ───── dados y dobles
PUNTOS = {1:[(1,1)],2:[(0,0),(2,2)],3:[(0,0),(1,1),(2,2)],4:[(0,0),(2,0),(0,2),(2,2)],5:[(0,0),(2,0),(1,1),(0,2),(2,2)],6:[(0,0),(2,0),(0,1),(2,1),(0,2),(2,2)]}
def dado(x, y, n, l=76): return rect(x, y, l, l, 12) + ''.join(circ(x + l*(.22+.28*c), y + l*(.22+.28*f), l*.085, '#111', 0) for c, f in PUNTOS[n])
def dados(R, pares):
    h = ''
    for i, (a, b) in enumerate(pares):
        x, y = (i % 2)*346, (i//2)*102
        h += rect(x+4, y+4, 334, 92) + dado(x+20, y+12, a) + dado(x+116, y+12, b) + T(x+222, y+62, '→', 30) + hueco(x+252, y+22, 70, 56, a+b if i == 0 else None)
    return act('dados', 'escribir', 'Contá los dados y escribí.', 'que cuente los puntos de los dos dados juntos y escriba cuántos son. El primero es el ejemplo.', 690, ((len(pares)+1)//2)*102, h)
def espejo(R, ns):
    h = ''
    for i, n in enumerate(ns):
        y = i*116; e = R.choice(COSAS)
        h += rect(4, y+4, 520, 104) + cosas(e, n, 20, y+16, 36, 5, sep=6) + linea(262, y+10, 262, y+102, 4, '#111', 'stroke-dasharray="10 6"') + T(612, y+30, 'EN TOTAL', 15) + hueco(565, y+40, 94, 60, 2*n if i == 0 else None)
        if i == 0: h += cosas(e, n, 280, y+16, 36, 5, sep=6) + ejemplo(470, y+104)
    return act('espejo', 'dibujar', 'Dibujá lo mismo y contá.', 'la línea es un espejo: del otro lado va la misma cantidad. Después se cuenta todo.', 690, len(ns)*116, h)
def doble_cajas(R, ns, casi=False):
    h = ''
    for i, n in enumerate(ns):
        y = i*92; b = n+1 if casi else n
        h += caja10(30, y+10, n) + T(238, y+55, 'Y', 26) + caja10(280, y+10, b) + T(486, y+55, '→', 32) + hueco(530, y+17, 100, 58, n+b if i == 0 else None)
    return act('casi-dobles' if casi else 'dobles-cajas', 'escribir', 'Contá los puntos y escribí.', ('una caja tiene uno más que la otra.' if casi else 'las dos cajas tienen la misma cantidad.') + ' La primera es el ejemplo.', 690, len(ns)*92, h)

# ───── dieces enteros
def juntar_barras(R, pares, signo=True):
    h = ''
    for i, (a, b) in enumerate(pares):
        y = i*182
        h += rect(4, y+4, 686, 172) + ''.join(barra(20 + k*27, y+10, 14) for k in range(a)) + ''.join(barra(290 + k*27, y+10, 14) for k in range(b))
        h += T(262, y+100, '+', 40) + T(535, y+100, '=', 36) + hueco(570, y+60, 100, 62, 10*(a+b) if i == 0 else None) + T(70, y+171, 10*a, 18) + T(340, y+171, 10*b, 18)
    return act('sumar-barras', 'escribir', 'Sumá las barras.', 'cada barra vale 10: se cuenta diez, veinte, treinta… La primera es el ejemplo.', 690, len(pares)*182, h)
def sacar_barras(R, casos):
    h = ''
    for i, (a, q) in enumerate(casos):
        y = i*182; h += rect(4, y+4, 686, 172) + ''.join(barra(24 + k*34, y+16) for k in range(a))
        h += ''.join(linea(20 + k*34, y+160, 46 + k*34, y+18, 5) for k in range(a-q, a))
        h += T(500, y+60, 'QUEDAN', 20) + hueco(450, y+76, 100, 62, 10*(a-q) if i == 0 else None)
    return act('restar-barras', 'escribir', '¿Cuánto queda? Escribí.', 'las barras tachadas se fueron; las que quedan se cuentan de diez en diez.', 690, len(casos)*182, h)
def elegir_signo(R, casos):
    h = ''
    for i, (a, b, s) in enumerate(casos):
        y = i*100; e = R.choice(COSAS)
        if s == '+': h += rect(4, y+4, 520, 92) + cosas(e, a, 18, y+31, 36, 5, sep=4) + T(250, y+62, '←', 34) + cosas(e, b, 300, y+31, 36, 5, sep=4)
        else: h += rect(4, y+4, 520, 92) + cosas(e, a, 18, y+31, 40, 10, b, 8)
        for k, o in enumerate(('+', '−')):
            cx = 576 + k*76; h += circ(cx, y+50, 32) + T(cx, y+62, o, 36)
            if i == 0 and o == s: h += ovalo(cx, y+50, 41, 41)
    return act('mas-o-menos', 'encerrar', '¿Suma o resta? Encerrá.', 'si llegan más cosas es una suma; si se van (tachadas), es una resta. La primera es el ejemplo.', 690, len(casos)*100, h)

# ───── problemas (el adulto lee; se resuelve con dibujos)
def problema(R, casos):
    """casos: (dibujo, cuento leído en voz alta, dibujos iniciales, tachados, resultado)."""
    h = ''; notas = []
    for i, (e, cuento, n, q, r) in enumerate(casos):
        y = i*150; notas.append(f'{i+1}) «{cuento}»')
        h += rect(4, y+4, 686, 140) + circ(30, y+30, 16, '#111') + f'<text x="30" y="{y+36}" font-size="18" font-weight="700" text-anchor="middle" fill="#fff">{i+1}</text>'
        h += dibujo_svg(e, 16, y+60, 60) + rect(100, y+14, 440, 120, 10, '#fff', 1.5, 'stroke-dasharray="6 5"') + T(320, y+128, 'DIBUJÁ', 13) + T(618, y+42, 'RESPUESTA', 14) + hueco(570, y+54, 96, 66)
    return act('cuento', 'dibujar', 'Escuchá, dibujá y escribí.', 'lea despacio cada cuento: ' + ' '.join(notas), 690, len(casos)*150, h)
def inventar(R, tipo):
    e = R.choice(COSAS); h = rect(4, 4, 336, 190) + rect(352, 4, 336, 190) + T(172, 30, 'ANTES', 20) + T(520, 30, 'DESPUÉS', 20)
    nota = 'que dibuje cuántos había, después lo que llega, y cuente el cuento en voz alta.' if tipo == 'llegan' else 'que dibuje cuántos había, después tache los que se van, y cuente el cuento en voz alta.'
    return act('inventar-' + tipo, 'dibujar', 'Inventá un cuento y dibujalo.', nota + ' Usen como mucho 10 cosas.', 690, 200, h)

# ───── calculadora
def pantalla(R, ns):
    h = ''
    for i, n in enumerate(ns):
        x = (i % 4)*172; h += rect(x+8, 6, 156, 66, 8, '#e4e4e4', 3) + T(x+146, 52, n, 36, 'end') + hueco(x+44, 86, 84, 60, n if i == 0 else None)
    return act('pantalla', 'escribir', 'Leé la pantalla y copiá.', 'que diga en voz alta el número de cada pantalla antes de copiarlo.', 690, 156, h)
def teclado(x, y, marcadas=()):
    h = rect(x, y, 276, 292, 16) + rect(x+16, y+14, 244, 44, 5, '#e4e4e4')
    for i, k in enumerate(['7','8','9','+','4','5','6','−','1','2','3','=','0','C']):
        cx, cy = x+16 + (i % 4)*64, y+68 + (i//4)*54
        h += rect(cx, cy, 52, 44, 8, '#bbb' if k in marcadas else '#fff') + T(cx+26, cy+31, k, 25)
    return h
def pintar_teclas(R, que):
    h = teclado(10, 4) + T(500, 90, 'PINTÁ', 22) + T(500, 150, que, 22)
    nota = 'pintar de un color las teclas de números y de otro color las teclas de signos.' if 'COLOR' in que or que == 'DOS COLORES' else 'pintar.'
    return act('teclas', 'pintar', 'Pintá las teclas.', 'que pinte de un color las teclas con números y de otro color las teclas con signos. Después que las nombre.', 690, 300, teclado(206, 4))
def orden_teclas(R, casos):
    h = ''
    for i, (a, s, b, r) in enumerate(casos):
        y = i*76; h += rect(4, y+4, 686, 68)
        for k, t in enumerate((str(a), s, str(b), '=')):
            x = 40 + k*90; h += rect(x, y+12, 66, 52, 10) + T(x+33, y+48, t, 28)
        h += T(430, y+48, '→', 32) + rect(480, y+10, 150, 56, 8, '#e4e4e4', 3) + (T(616, y+49, r, 32, 'end') if i == 0 else '')
    return act('apretar', 'escribir', '¿Qué dice la pantalla? Escribí.', 'usen una calculadora o los dedos: apretar las teclas en ese orden, de izquierda a derecha. La primera es el ejemplo.', 690, len(casos)*76, h)
def controlar(R, casos):
    h = ''
    for i, (a, s, b, dice) in enumerate(casos):
        y = i*110; e = R.choice(COSAS); r = a+b if s == '+' else a-b
        h += rect(4, y+4, 686, 100) + T(80, y+62, f'{a} {s} {b}', 30) + rect(170, y+24, 130, 58, 8, '#e4e4e4', 3) + T(286, y+65, dice, 34, 'end')
        for k, o in enumerate(('BIEN', 'MAL')):
            cx = 520 + k*110; h += circ(cx, y+54, 40) + T(cx, y+62, o, 21)
            if i == 0 and (dice == r) == (o == 'BIEN'): h += ovalo(cx, y+54, 50, 48)
    return act('controlar', 'encerrar', '¿Está bien? Encerrá.', 'hagan la cuenta con dedos o dibujos y comparen con lo que dice la pantalla. La primera es el ejemplo.', 690, len(casos)*110, h)

# ═════════ PLAN: qué lleva cada una de las 60 lecciones
S, E = '+', '−'
PLAN = {
 (1,1): [(contar,[3,5,2,4]), (pintar,[4,2,6]), (escuchar,[3,5,1,4],6), (trazar,[1,2,3])],
 (1,2): [(comparar,[(5,2),(3,6),(7,4)],'más'), (comparar,[(2,6),(5,3),(4,8)],'menos'), (si_igual,[(4,4),(5,3),(6,6)]), (trazar,[4,5])],
 (1,3): [(parejas,[(5,4),(4,6)]), (si_igual,[(3,3),(6,5),(7,7)]), (contar,[6,4,7,5]), (trazar,[6,7])],
 (1,4): [(igualar,[(5,3),(6,2),(4,3)],'dibujar'), (igualar,[(7,4),(5,2),(6,5)],'tachar'), (elegir_numero,[7,4,8],10), (trazar,[8,9])],
 (2,1): [(trazar,[7,8,10]), (serie,[(1,[2,4]),(3,[1,3,5]),(5,[2,3])]), (unir_num,[6,9,7,10]), (escuchar,[8,6,10,9],10)],
 (2,2): [(cajas,[12,15,18,11]), (pintar_cajas,[14,17,20]), (escuchar,[13,16,19,20],20), (trazar,[11,12,13])],
 (2,3): [(palabras,[1,2,3,4,5]), (elegir_numero,[9,6,10],20), (cajas,[16,13]), (trazar,[14,15,16])],
 (2,4): [(vecinos,[5,9,13,18]), (mayor,[(12,17),(19,9),(14,11),(8,18),(20,15),(10,16)],'grande'), (escalera,[[14,8,19],[17,12,15]],True), (trazar,[17,18,19])],
 (3,1): [(cuadro,1,3,10), (escuchar,[21,12,25,29],30), (cajas,[19,20]), (trazar,[21,25,30])],
 (3,2): [(cuadro,21,3,12), (cuadro_pintar,1,5,[32,45,17,50,28,41]), (dieces,[34,47],'numero'), (trazar,[40,45,50])],
 (3,3): [(vecinos,[29,34,40,47]), (serie,[(27,[2,4]),(36,[1,3,4]),(45,[2,5])]), (escuchar,[39,40,43,34],50), (trazar,[39,40,41])],
 (3,4): [(serie,[(18,[3]),(33,[1,4]),(44,[2,5]),(25,[0,3])]), (cuadro,11,4,14), (mayor,[(32,23),(41,14),(48,50),(29,35),(46,38),(17,27)],'grande'), (trazar,[23,32,48])],
 (4,1): [(contar_de_a,[(10,10,[1,3]),(50,10,[2,4])]), (dieces,[30,60,80,50],'numero'), (serie,[(57,[2,4]),(68,[1,3]),(86,[3,5])]), (trazar,[60,80,100])],
 (4,2): [(cuadro,31,3,10), (cuadro_pintar,1,10,[8,23,57,64,90,99]), (escuchar,[75,57,68,86],100), (trazar,[57,75])],
 (4,3): [(cuadro,61,4,16), (vecinos,[59,70,83,98]), (mayor,[(65,56),(72,27),(89,98),(40,39),(91,19),(63,36)],'grande'), (escuchar,[91,19,64,46],100)],
 (4,4): [(contar_de_a,[(2,2,[2,4]),(5,5,[1,3]),(30,10,[2,3])]), (cuadro_pintar,1,5,[5,10,15,20,25,30]), (serie,[(15,[2,4]),(48,[1,5]),(95,[1,3])]), (agrupar,[23,30])],
 (5,1): [(dieces,[56,65,37,73],'numero'), (mayor,[(56,65),(72,27),(48,41),(39,93),(80,78),(61,69)],'grande'), (mayor,[(34,43),(90,89),(25,52),(76,67),(58,51),(40,60)],'chico'), (escuchar,[27,72,56,65],100)],
 (5,2): [(escalera,[[52,40,47],[31,70,13]],True), (recta,[(20,[2,5,8]),(45,[1,4,9])]), (mayor,[(47,74),(52,25),(30,29),(66,60)],'chico'), (trazar,[40,47,52])],
 (5,3): [(escalera,[[79,83,68],[45,90,54]],False), (mayor,[(83,79),(68,86),(99,90),(54,45)],'grande'), (vecinos,[68,80,89,99]), (cuadro_pintar,51,5,[99,83,79,68,54])],
 (5,4): [(recta,[(0,[3,6,9]),(40,[2,5,7]),(90,[1,6,10])]), (saltos,[(2,3),(4,5),(1,6)]), (escalera,[[48,80,70],[92,29,73]],True), (escuchar,[48,84,73,37],100)],
 (6,1): [(agrupar,[24,32,15]), (dieces,[20,30,10,40],'dos'), (contar_de_a,[(10,10,[1,2,4]),(40,10,[0,3])]), (trazar,[10,20,30])],
 (6,2): [(dieces,[25,47,32,14],'dos'), (pintar_dieces,[23,41]), (escuchar,[47,74,25,52],100), (agrupar,[36])],
 (6,3): [(dieces,[72,39,50,63],'numero'), (pintar_dieces,[36,72]), (trazar,[36,50,63]), (elegir_numero,[12,15,9],20)],
 (6,4): [(dieces,[63,52,85,60],'dos'), (pintar_dieces,[65,80]), (mayor,[(63,36),(85,58),(52,60),(81,18),(65,56),(70,69)],'grande'), (escuchar,[65,81,52,60],100)],
 (7,1): [(plata_escuchar,[([1,5,10],5),([20,2,10],20),([2,10,1],2),([5,20,10],10)]), (precios,[[('🍭',5),('⚽',20)],[('🎈',10),('🍬',2)],[('🍎',1),('🧃',5)],[('✏️',10),('🍦',20)]],'caro'), (plata_contar,[[1,1,1],[2,2,1],[5,1,1],[10,2]]), (trazar,[5,10,20])],
 (7,2): [(plata_contar,[[20,5],[20,5,1],[10,10,2],[20,2,2]]), (plata_escuchar,[([2,20,5],20),([10,1,5],10),([1,2,10],2),([5,20,1],5)]), (plata_pagar,[('🍭',12,[10,2,5]),('🍎',25,[20,5,2]),('🎈',11,[10,5,1])]), (trazar,[22,25,26])],
 (7,3): [(plata_pagar,[('🥤',12,[10,5,2]),('⭐',25,[20,10,5]),('🍬',7,[5,10,2]),('🧃',15,[10,2,5])]), (plata_contar,[[10,2],[10,5],[20,5],[5,5,2]]), (precios,[[('🥤',12),('⭐',25)],[('🍬',7),('🧃',15)],[('🍎',10),('🍭',5)],[('⚽',30),('✏️',20)]],'barato'), (plata_escuchar,[([5,10,20],10),([1,5,2],5),([20,10,2],20)])],
 (7,4): [(precios,[[('⚽',30),('🎈',15)],[('✏️',8),('🍭',20)],[('🧃',15),('🍎',5)],[('🍦',20),('🍬',8)]],'caro'), (precios,[[('🎈',15),('✏️',8)],[('⚽',30),('🍦',20)],[('🍬',5),('🍎',8)],[('🧃',20),('🍭',15)]],'barato'), (plata_pagar,[('🎈',15,[10,5,2]),('⚽',30,[20,10,5]),('✏️',8,[5,2,1,10])]), (escuchar,[15,30,8,20],30)],
 (8,1): [(juntar,[(5,3),(2,4),(3,3)]), (palitos,[(4,2),(3,5)]), (elegir_numero,[7,9,6],10), (trazar,[6,7,8])],
 (8,2): [(juntar,[(6,2),(4,3),(5,4)],False,True), (problema,[('🎈','Tenías 3 globos y te regalan 2. ¿Cuántos globos hay ahora?',3,0,5),('🐟','En la pecera hay 4 peces y ponen 4 más. ¿Cuántos hay ahora?',4,0,8)]), (inventar,'llegan'), (escuchar,[8,5,9,7],10)],
 (8,3): [(palitos,[(2,5),(4,4),(6,3)]), (juntar,[(1,5),(5,5),(2,6)]), (pintar,[7,9,5]), (trazar,[7,9,10])],
 (8,4): [(cuenta_suma,[(3,2),(6,3),(4,4)]), (juntar,[(2,5),(6,1),(5,3)],True), (dados,[(3,4),(5,2),(6,3),(1,6)]), (trazar,[4,9])],
 (9,1): [(quedan,[(8,3),(6,2),(5,4),(9,5)]), (tachar_n,[(7,2),(10,4),(8,5)]), (problema,[('🥤','Había 8 vasos y se sacan 3. ¿Cuántos vasos quedan?',8,3,5),('🍬','Tenías 5 caramelos y comés 2. ¿Cuántos quedan?',5,2,3)]), (trazar,[3,5,8])],
 (9,2): [(tachar_n,[(9,4),(8,6),(7,3),(6,1)]), (serie,[(0,[2,4]),(3,[0,3]),(5,[1,2,4])]), (problema,[('⭐','Sofi tenía 9 estrellas y perdió 4. ¿Cuántas le quedan?',9,4,5),('🍎','Había 7 manzanas y se gastaron 5. ¿Cuántas quedan?',7,5,2)]), (quedan,[(10,3),(7,6),(9,2),(8,4)])],
 (9,3): [(parejas,[(5,3),(6,4)]), (comparar_cuantos,[(8,5),(7,3)]), (comparar,[(8,6),(4,7),(9,5)],'menos'), (trazar,[2,4,6])],
 (9,4): [(cuenta_resta,[(7,2),(9,3),(8,5)]), (quedan,[(9,7),(10,5),(6,3),(8,2)]), (tachar_n,[(5,3),(9,8),(7,4)]), (escuchar,[2,5,7,9],10)],
 (10,1): [(falta10,[7,4,9,5]), (cuenta_suma,[(8,2),(5,5),(6,4)]), (pintar,[10,8,6]), (trazar,[10])],
 (10,2): [(falta10,[8,2,6,3]), (cuenta_suma,[(7,3),(5,5),(8,2)]), (problema,[('🥚','Una caja tiene lugar para 10 huevos y hay 6. ¿Cuántos faltan?',6,0,4),('⭐','Tenés 5 figuritas y querés 10. ¿Cuántas faltan?',5,0,5)]), (escuchar,[4,6,8,2],10)],
 (10,3): [(unir10,[1,8,6,3]), (cuenta_suma,[(9,1),(7,3),(6,4)]), (falta10,[1,5,3,8]), (trazar,[1,9,10])],
 (10,4): [(dados,[(3,5),(2,2),(6,4),(4,3)]), (juntar,[(4,1),(3,4),(2,6)],True), (pintar,[9,7,10]), (elegir_numero,[8,5,10],10)],
 (11,1): [(espejo,[3,5,4]), (doble_cajas,[2,5,4]), (si_igual,[(5,5),(4,3),(2,2)]), (trazar,[6,8,10])],
 (11,2): [(doble_cajas,[6,8,10,7]), (espejo,[6,9]), (cuenta_suma,[(3,3),(5,5),(4,4)]), (escuchar,[12,16,18,20],20)],
 (11,3): [(doble_cajas,[2,3,4],True), (cuenta_suma,[(3,4),(2,3),(4,5)]), (espejo,[2,4]), (dados,[(3,3),(3,4),(5,5),(5,4)])],
 (11,4): [(doble_cajas,[3,7,9,1]), (cuenta_suma,[(2,2),(5,5),(1,1)]), (problema,[('🧤','Cada mano tiene 5 dedos. ¿Cuántos dedos hay en 2 manos?',0,0,10),('🚲','Cada bici tiene 2 ruedas. ¿Cuántas ruedas tienen 2 bicis?',0,0,4)]), (contar_de_a,[(2,2,[1,3]),(10,2,[2,4])])],
 (12,1): [(juntar_barras,[(2,3),(4,1),(5,4)]), (contar_de_a,[(10,10,[2,4]),(60,10,[1,3])]), (pintar_dieces,[50,70]), (trazar,[40,50,90])],
 (12,2): [(sacar_barras,[(7,2),(9,3),(5,4)]), (dieces,[90,60,50,30],'numero'), (problema,[('🛍️','Hay 5 bolsas de 10 caramelos. Se venden 2 bolsas. ¿Cuántos caramelos quedan?',0,0,30),('🛍️','Hay 8 bolsas de 10 y se venden 3. ¿Cuántos caramelos quedan?',0,0,50)]), (escuchar,[30,60,80,50],100)],
 (12,3): [(contar_de_a,[(20,10,[1,3]),(40,10,[2,4]),(0,10,[1,2])]), (cuadro_pintar,1,10,[10,20,30,40,50,60,70,80,90,100]), (dieces,[40,70,20,80],'numero'), (trazar,[70,80,100])],
 (12,4): [(juntar_barras,[(2,5),(3,3)]), (sacar_barras,[(9,6),(8,4)]), (mayor,[(70,50),(30,60),(90,80),(40,20)],'grande'), (escalera,[[70,30,50],[90,60,80]],True)],
 (13,1): [(juntar,[(7,2),(3,4),(5,5)],True), (problema,[('⭐','Sofi ganó 7 estrellas y Tomi 2. ¿Cuántas hay entre los dos?',7,0,9),('🍎','Había 3 manzanas y trajeron 4. ¿Cuántas hay?',3,0,7)]), (inventar,'llegan'), (palitos,[(5,4),(3,6)])],
 (13,2): [(saltos,[(3,4),(5,5),(2,3)]), (dados,[(6,4),(5,3),(4,4),(6,2)]), (problema,[('🐸','Estabas en el casillero 5 y avanzás 4. ¿A qué casillero llegás?',5,0,9),('⭐','Tenías 6 puntos y ganás 3. ¿Cuántos puntos tenés?',6,0,9)]), (recta,[(0,[3,7,9]),(10,[2,5,8])])],
 (13,3): [(falta10,[4,7,2,6]), (igualar,[(8,5),(7,3),(6,2)],'dibujar'), (problema,[('🍬','Tenés 4 caramelos y querés tener 7. ¿Cuántos faltan?',4,0,3),('✏️','Tenés 5 lápices y necesitás 8. ¿Cuántos faltan?',5,0,3)]), (cuenta_suma,[(4,3),(6,2),(5,5)])],
 (13,4): [(inventar,'llegan'), (cuenta_suma,[(2,6),(3,3),(4,2)]), (problema,[('🎈','Había 2 globos y llegaron 6. ¿Cuántos globos hay?',2,0,8),('🐱','Hay 3 gatos y llegan 3 más. ¿Cuántos gatos hay?',3,0,6)]), (elegir_numero,[8,6,9],10)],
 (14,1): [(cuenta_resta,[(9,2),(8,3),(6,4)]), (problema,[('🍎','Había 9 manzanas y Sofi comió 2. ¿Cuántas quedan?',9,2,7),('🐦','Había 6 pájaros y se volaron 4. ¿Cuántos quedan?',6,4,2)]), (inventar,'se-van'), (quedan,[(10,6),(8,1),(7,5),(9,4)])],
 (14,2): [(comparar_cuantos,[(8,5),(9,6)],True), (parejas,[(6,4),(5,2)]), (problema,[('⚽','Arriba hay 8 pelotas y abajo 5. ¿Cuántas más hay arriba?',8,0,3),('🌸','Ana tiene 6 flores y Leo 2. ¿Cuántas más tiene Ana?',6,0,4)]), (comparar,[(9,7),(5,8),(6,3)],'más')],
 (14,3): [(falta10,[3,8,5,7]), (cuenta_resta,[(10,3),(10,6),(9,5)]), (problema,[('🍪','Necesitás 10 galletitas y tenés 6. ¿Cuántas faltan?',6,0,4),('🎈','Querés 8 globos y tenés 3. ¿Cuántos faltan?',3,0,5)]), (cuenta_suma,[(4,6),(7,3),(5,4)])],
 (14,4): [(elegir_signo,[(5,2,S),(9,4,E),(3,4,S),(8,5,E)]), (cuenta_resta,[(10,5),(7,2),(8,6)]), (inventar,'se-van'), (juntar,[(6,2),(4,4),(3,5)],True)],
 (15,1): [(pantalla,[8,3,6,10]), (pintar_teclas,'DOS COLORES'), (escuchar,[8,5,2,9],10), (trazar,[2,5,8])],
 (15,2): [(orden_teclas,[(5,S,4,9),(8,E,3,5),(9,S,2,11),(7,E,4,3)]), (pantalla,[12,15,9,20]), (cuenta_suma,[(5,4),(6,3),(7,2)]), (cuenta_resta,[(8,3),(7,4),(9,6)])],
 (15,3): [(controlar,[(4,S,4,8),(10,E,4,16),(7,S,3,10),(9,E,5,14)]), (falta10,[6,8,4,5]), (mayor,[(6,60),(62,26),(30,13),(8,10)],'grande'), (pantalla,[10,30,50,62])],
 (15,4): [(vecinos,[39,47,52,62]), (dieces,[47,37,53,62],'numero'), (cuadro,31,3,9), (orden_teclas,[(47,E,10,37),(39,S,1,40),(52,E,1,51),(53,S,10,63)])],
}

def titulo(L):
    partes = L.titulo.split(' · ')
    if len(L.titulo) >= 60 and len(partes) > 1: partes = partes[:-1]      # el último quedó cortado
    return ' · '.join(partes).upper()

def armar(L):
    R = random.Random(f'm1|{L.mision}|{L.nivel}')
    sel = []
    for fn, *args in PLAN[(L.mision, L.nivel)]:
        a = fn(R, *args); sel.append(a)
    return sel

def revisar(L, sel):
    """Controles propios de Matemática 1º."""
    m, n = L.mision, L.nivel; malas = []; top = tope(m, n)
    if len(sel) != 4: malas.append('no tiene 4 actividades')
    if len({a.recurso for a in sel}) != len(sel): malas.append('actividad repetida')
    for a in sel:
        textos = re.findall(r'<text[^>]*>([^<]*)</text>', a.cuerpo)
        # los números de orden en círculo negro no cuentan
        negros = re.findall(r'fill="#fff">(\d)</text>', a.cuerpo)
        todo = ' '.join(textos) + ' ' + re.sub(r'\b\d\)|fila \d', ' ', a.adulto) + ' ' + a.orden
        nums = [int(x) for x in re.findall(r'\d+', todo)]
        if nums and max(nums) > top: malas.append(f'{a.recurso}: aparece {max(nums)} y el tope es {top}')
        signos = ' '.join(textos)
        if '+' in signos and (m, n) < (8, 4): malas.append(f'{a.recurso}: signo + antes de enseñarlo')
        if '−' in signos and (m, n) < (9, 4): malas.append(f'{a.recurso}: signo − antes de enseñarlo')
        if len(a.orden.split()) > 6: malas.append(f'{a.recurso}: consigna larga «{a.orden}»')
    if sum(a.verbo == 'unir' for a in sel) > 1: malas.append('más de un unir')
    return malas
