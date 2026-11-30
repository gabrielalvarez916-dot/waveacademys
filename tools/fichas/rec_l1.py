"""LENGUA 1º: cada lección tiene su ficha armada a propósito (PLAN).
Regla central: el chico solo lee o escribe con letras que YA vio (permitidas()). Antes de ver letras: mira, escucha, habla,
señala, une, pinta, dibuja y hace trazos. Las consignas las lee el adulto. No hay actividades de contar letras.
Cada actividad declara en .lee lo que el chico tiene que leer o escribir, y revisar() lo controla."""
import re, random, unicodedata
from base import *
import letras

# ───── qué letras vio el chico hasta cada lección
def permitidas(m, n):
    s = set()
    if (m, n) >= (2, 1): s |= set('AEIOU')
    for desde, ls in [((3,1),'MP'), ((4,1),'SL'), ((5,1),'T'), ((5,2),'ND'), ((7,1),'CF'), ((7,2),'B'),
                      ((9,1),'R'), ((9,2),'GJ'), ((11,1),'V'), ((11,2),'Ñ'), ((12,1),'YZ'), ((12,2),'HQ'), ((12,3),'KXW')]:
        if (m, n) >= desde: s |= set(ls)
    return s

def sin_tilde(p):
    return ''.join(c if c == 'Ñ' else unicodedata.normalize('NFD', c)[0] for c in p.upper())

def no_puede_leer(p, m, n):
    p = sin_tilde(p); faltan = {c for c in p if c.isalpha()} - permitidas(m, n)
    if faltan: return 'usa letras no vistas: ' + ''.join(sorted(faltan))
    if (m, n) < (13, 1):
        if re.search(r'[PBFTDCG][RL]', p): return 'grupo de dos consonantes no enseñado'
        if re.search(r'[CG][EI]', p): return 'CE, CI, GE o GI no enseñado'
    if (m, n) < (12, 2) and 'CH' in p: return 'CH no enseñada'

# dibujos que se reconocen en blanco y negro
D = {'AVIÓN':'✈️','ANILLO':'💍','ÁRBOL':'🌳','ARAÑA':'🕷️','ELEFANTE':'🐘','ESTRELLA':'⭐','ISLA':'🏝️','IMÁN':'🧲','OSO':'🐻','OVEJA':'🐑',
 'UVA':'🍇','UNICORNIO':'🦄','MANO':'✋','MONO':'🐒','MANZANA':'🍎','MARIPOSA':'🦋','MOTO':'🏍️','PATO':'🦆','PELOTA':'⚽',
 'PIÑA':'🍍','PALOMA':'🕊️','PAPÁ':'👨','MAMÁ':'👩','SOL':'☀️','SOPA':'🍲','SAL':'🧂','LUNA':'🌙','LEÓN':'🦁','LOBO':'🐺','LUPA':'🔍','TAZA':'☕','DADO':'🎲',
 'DEDO':'☝️','DONA':'🍩','NIDO':'🪺','NUBE':'☁️','NARIZ':'👃','FOCA':'🦭','CASA':'🏠','CAMA':'🛏️','BOTA':'👢','BARCO':'⛵','BEBÉ':'👶',
 'BÚHO':'🦉','BALLENA':'🐳','RANA':'🐸','RATÓN':'🐭','ROSA':'🌹','GATO':'🐱','GALLINA':'🐔','JIRAFA':'🦒','JUGO':'🧃','VELA':'🕯️',
 'VACA':'🐄','ZAPATO':'👞','ZORRO':'🦊','HELADO':'🍦','HUEVO':'🥚','QUESO':'🧀','KIWI':'🥝','KOALA':'🐨','YOYÓ':'🪀','LLAVE':'🔑',
 'CARACOL':'🐌','HUESO':'🦴','BOTELLA':'🍾','NIÑA':'👧','NENE':'👦','PEZ':'🐟','CONEJO':'🐰','TOMATE':'🍅','POLLITO':'🐥','LIBRO':'📖',
 'GLOBO':'🎈','PAN':'🍞','LECHE':'🥛','LÁPIZ':'✏️','HORMIGA':'🐜','TAXI':'🚕','SILLA':'🪑','PERA':'🍐','TORTA':'🎂','PLAZA':'🛝','CARTA':'✉️'}
def dib(p): return D[p] if archivo(D.get(p, '·')) else None

def T(x, y, s, t=28, ancla='middle', peso=700): return txt(x, y, s, t, False, peso, ancla)
def pic(p, x, y, t=64):
    e = dib(p)
    if not e: raise ValueError('no hay dibujo para ' + p)
    return dibujo_svg(e, x, y, t)
def ovalo(cx, cy, rx, ry): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#777" stroke-width="3.5" stroke-dasharray="7 5"/>'
def ejemplo(x, y): return txt(x, y, 'ejemplo', 12, True, 400)
def hueco(x, y, w, h): return rect(x, y, w, h, 8)
def hueca(x, y, s, t, ancla='middle'):
    return f'<text x="{x}" y="{y}" font-size="{t}" font-weight="700" text-anchor="{ancla}" fill="#fff" stroke="#111" stroke-width="1.6">{esc(s)}</text>'
def glifos(p, x, y, alto, modelo=False):
    k = alto/100; return ''.join(letras.glifo(c, x + i*70*k, y, k, modelo) for i, c in enumerate(p) if c != ' ')
def act(nombre, verbo, orden, adulto, w, h, cuerpo, lee=()):
    a = Act('l1-' + nombre, verbo, orden, adulto, svg(w, h, cuerpo)); a.lee = list(lee); return a
def mezcla(R, xs):
    l = list(xs)
    if len(l) > 1:
        while l == list(xs): R.shuffle(l)
    return l
def oir(ps): return ', '.join(p.lower() for p in ps)

# ═════ sin letras: trazos, nombres como dibujo
def trazos(R, tipo):
    h = ''
    pares = {'rectos':[('🐱','🐟'),('🐶','🦴'),('🐝','🌸')], 'olas':[('⛵','🏝️'),('🐟','🐚'),('🦆','🌳')], 'picos':[('🐭','🧀'),('🐰','🥕'),('🐸','🍃')]}[tipo]
    for i, (a, b) in enumerate(pares):
        y = i*96 + 50; h += dibujo_svg(a, 6, y-32, 62) if archivo(a) else ''
        if archivo(b): h += dibujo_svg(b, 616, y-32, 62)
        if tipo == 'rectos': d = f'M90 {y} H590' if i == 0 else (f'M90 {y-25} L590 {y+25}' if i == 1 else f'M90 {y+25} L590 {y-25}')
        elif tipo == 'olas': d = f'M90 {y}' + ''.join(f' q31 -38 62 0 t62 0' for _ in range(4))
        else: d = f'M90 {y+22}' + ''.join(' l31 -44 l31 44' for _ in range(8))
        h += f'<path d="{d}" class="punteada" style="stroke-width:5"/>'
    return act('trazos-' + tipo, 'escribir', 'Seguí el camino con lápiz.', 'sin levantar el lápiz, de izquierda a derecha, como se lee.', 690, 292, h)
def mi_cartel(R):
    h = rect(10, 10, 670, 130, 16) + rect(40, 36, 610, 78, 8, '#fff', 1.5, 'stroke-dasharray="8 6"')
    return act('mi-cartel', 'pintar', 'Pintá el marco de tu cartel.', 'escriba usted el nombre del chico en grande, en mayúsculas, dentro del recuadro. Léanlo juntos señalando con el dedo; después que pinte el marco.', 690, 150, h)
def nombre_igual(R, filas):
    h = ''
    for i, (mod, otros) in enumerate(filas):
        y = i*84; ops = mezcla(R, [mod] + otros)
        h += rect(4, y+6, 150, 64, 10, '#eee') + T(79, y+48, mod, 28)
        for k, o in enumerate(ops):
            cx = 262 + k*160; h += rect(cx-70, y+8, 140, 60, 8, '#fff', 1.5) + T(cx, y+48, o, 28)
            if i == 0 and o == mod: h += ovalo(cx, y+38, 78, 38)
        if i == 0: h += ejemplo(79, y+82)
    return act('nombre-igual', 'encerrar', 'Encerrá el cartel igual.', 'no hace falta que lea: que mire las formas del primer cartel y busque el que es igual. Después lea usted el nombre.', 690, len(filas)*86+4, h)
def largo_corto(R, pares, pide):
    h = ''
    for i, par in enumerate(pares):
        y = i*80; gana = (max if pide == 'largo' else min)(par, key=len)
        for k, p in enumerate(par):
            cx = 175 + k*340; h += rect(cx-150, y+6, 300, 62, 10) + T(cx, y+48, p, 30)
            if i == 0 and p == gana: h += ovalo(cx, y+37, 160, 38)
        if i == 0: h += ejemplo(345, y+80)
    return act('nombre-' + pide, 'encerrar', f'Encerrá el nombre más {pide}.', 'lea usted los dos nombres, estirando la voz. Que mire cuál ocupa más lugar; no tiene que leerlos.', 690, len(pares)*82+6, h)
def misma_inicial(R, filas):
    """filas: (letra modelo, nombres; los que empiezan igual se encierran). Se hace mirando la forma."""
    h = ''
    for i, (ini, noms) in enumerate(filas):
        y = i*90; h += rect(4, y+8, 82, 68, 12, '#eee') + T(45, y+58, ini, 42)
        for k, o in enumerate(noms):
            cx = 192 + k*160; h += rect(cx-70, y+10, 140, 62, 8, '#fff', 1.5) + T(cx, y+52, o, 27)
        if i == 0:
            for k, o in enumerate(noms):
                if o[0] == ini: h += ovalo(192 + k*160 - 40, y+41, 24, 29)
            h += ejemplo(45, y+88)
    return act('misma-inicial', 'encerrar', 'Encerrá los que empiezan igual.', 'que mire la forma del recuadro gris y encierre los nombres que empiezan con esa misma forma. Lea usted los nombres al final.', 690, len(filas)*92+4, h)
def unir_nombres(R, noms):
    der = mezcla(R, noms); h = ''
    for i, (a, b) in enumerate(zip(noms, der)):
        y = i*74; h += rect(40, y+8, 190, 56, 8) + T(135, y+46, a, 28) + circ(256, y+36, 7, '#111') + circ(434, y+36, 7, '#111') + rect(460, y+8, 190, 56, 8) + T(555, y+46, b, 28)
    return act('unir-nombres', 'unir', 'Uní los carteles iguales.', 'se unen mirando las formas. Cuando termine, lea usted cada nombre.', 690, len(noms)*74+4, h)
def lista_marcar(R, noms, dichos):
    h = rect(150, 4, 390, len(noms)*62+16, 14)
    for i, p in enumerate(noms):
        y = i*62 + 16; h += circ(196, y+22, 14, '#fff') + T(360, y+34, p, 30) + linea(180, y+52, 510, y+52, 1.5, '#999')
    return act('lista-nombres', 'pintar', 'Escuchá y pintá el círculo.', f'lea la lista de arriba abajo señalando cada renglón. Después pida, de a uno: pintá el círculo de {oir(dichos)}.', 690, len(noms)*62+24, h)
def dibujar_libre(R, que, adulto, titulo=''):
    return act('dibujar', 'dibujar', que, adulto, 690, 220, rect(4, 4, 682, 212, 14))

# ═════ letras
def trazar(R, ls):
    h = ''
    for i, L in enumerate(ls):
        y = i*92; ancho = 40*len(L) + (10 if len(L) > 1 else 0)
        h += rect(4, y+4, 686, 84) + glifos(L, 24, y+16, 60, True) + linea(24+ancho+18, y+12, 24+ancho+18, y+80, 2, '#999')
        x = 24 + ancho + 44; k = 0
        while x + ancho < 668 and k < 7:
            if k < 4: h += glifos(L, x, y+16, 60)
            x += ancho + 32; k += 1
    return act('trazar', 'escribir', 'Decí el sonido y escribí.', 'que haga el sonido, repase desde el punto negro y después escriba sola la letra en el espacio libre.', 690, len(ls)*92+4, h, ls)
def buscar(R, letra, otras, n=6):
    celdas = [letra]*n + [R.choice(otras) for _ in range(24-n)]; R.shuffle(celdas)
    h = rect(4, 12, 96, 130, 14, '#eee') + T(52, 100, letra, 70)
    for i, c in enumerate(celdas):
        cx, cy = 152 + (i % 8)*70, 36 + (i//8)*54; h += circ(cx, cy, 24, '#fff', 1.5) + T(cx, cy+10, c, 30)
    h += ovalo(152 + (celdas.index(letra) % 8)*70, 36 + (celdas.index(letra)//8)*54, 31, 29) + ejemplo(52, 160)
    return act('buscar-' + letra, 'encerrar', f'Buscá la letra y encerrala.', f'muéstrele la letra del recuadro gris, que haga su sonido y encierre todas las iguales.', 690, 168, h, [letra] + list(otras))
def suena(R, letra, si, no):
    """Escuchar el sonido inicial: no hace falta leer."""
    ps = list(si) + list(no); R.shuffle(ps); h = ''
    primero = next(p for p in ps if p in si)
    for i, p in enumerate(ps):
        x, y = (i % 3)*232, (i//3)*118; h += rect(x+4, y+4, 218, 108, 14) + pic(p, x+74, y+16, 82)
        if p == primero: h += ovalo(x+113, y+58, 74, 52) + ejemplo(x+34, y+104)
    return act('empieza-con', 'encerrar', f'¿Empieza con {letra}? Encerrá.', f'nombren cada dibujo: {oir(ps)}. Que lo diga estirando el primer sonido y encierre los que empiezan como la letra {letra}.', 690, ((len(ps)+2)//3)*118, h, [letra])
def empieza_como(R, modelo, si, no):
    ps = list(si) + list(no); R.shuffle(ps); primero = next(p for p in ps if p in si)
    h = rect(255, 4, 180, 108, 14, '#eee') + pic(modelo, 305, 16, 82)
    for i, p in enumerate(ps):
        x, y = (i % 3)*232, 132 + (i//3)*118; h += rect(x+4, y+4, 218, 108, 14) + pic(p, x+74, y+16, 82)
        if p == primero: h += ovalo(x+113, y+58, 74, 52) + ejemplo(x+34, y+104)
    return act('empieza-como', 'encerrar', '¿Empieza igual? Encerrá.', f'nombren el dibujo de arriba ({modelo.lower()}) y después los demás: {oir(ps)}. Que encierre los que empiezan con el mismo sonido que el de arriba.', 690, 132 + ((len(ps)+2)//3)*118, h)
def inicial(R, filas, opciones, nombre='letra-inicial'):
    """filas: palabra con dibujo; se elige con qué letra empieza."""
    h = ''
    for i, p in enumerate(filas):
        y = i*94; ok = sin_tilde(p)[0]; ops = [ok] + R.sample([o for o in opciones if o != ok], 2); R.shuffle(ops)
        h += rect(4, y+4, 686, 86, 12) + pic(p, 40, y+12, 70)
        for k, o in enumerate(ops):
            cx = 330 + k*120; h += circ(cx, y+47, 33) + T(cx, y+60, o, 36)
            if i == 0 and o == ok: h += ovalo(cx, y+47, 43, 42)
        if i == 0: h += ejemplo(200, y+54)
    return act(nombre, 'encerrar', '¿Con qué empieza? Encerrá.', f'nombren cada dibujo: {oir(filas)}. Que lo diga despacio y elija la letra del primer sonido.', 690, len(filas)*94+2, h, opciones)
def unir_inicial(R, ps):
    ls = [sin_tilde(p)[0] for p in ps]; der = mezcla(R, ls); h = ''
    for i, (p, l) in enumerate(zip(ps, der)):
        y = i*90; h += pic(p, 150, y+10, 68) + circ(252, y+44, 7, '#111') + circ(440, y+44, 7, '#111') + rect(464, y+10, 72, 68, 12) + T(500, y+58, l, 40)
    return act('unir-inicial', 'unir', 'Uní con la primera letra.', f'nombren cada dibujo: {oir(ps)}. Que escuche el primer sonido y lo una con su letra.', 690, len(ps)*90, h, ls)
def pintar_letra(R, letra, otras):
    celdas = [letra]*7 + [R.choice(otras) for _ in range(11)]; R.shuffle(celdas); h = ''
    for i, c in enumerate(celdas):
        x, y = 14 + (i % 6)*112, (i//6)*92; h += circ(x+50, y+46, 43, '#fff') + hueca(x+50, y+66, c, 56)
    return act('pintar-' + letra, 'pintar', f'Pintá solo las letras {letra}.', f'que haga el sonido de la {letra} cada vez que encuentra una y la pinte.', 690, 280, h, [letra] + list(otras))
def dibujar_con(R, ls):
    h = ''
    for i, L in enumerate(ls):
        w = 686/len(ls); x = 4 + i*w; h += rect(x+4, 4, w-10, 200, 14) + circ(x+44, 44, 28, '#eee') + T(x+44, 57, L, 36)
    return act('dibujar-con', 'dibujar', 'Dibujá algo que empiece así.', 'en cada recuadro, que haga el sonido de la letra, piense una palabra que empiece así, la dibuje y la diga en voz alta.', 690, 210, h, ls)
def vocales_en(R, palabras_):
    """palabras que el adulto lee: el chico solo reconoce las vocales."""
    h = ''
    for i, p in enumerate(palabras_):
        x, y = (i % 2)*346, (i//2)*86; h += rect(x+4, y+6, 334, 72, 12) + T(x+171, y+58, '  '.join(p), 36)
    a = act('vocales-en-palabra', 'encerrar', 'Encerrá las vocales.', f'lea usted cada palabra: {oir(palabras_)}. El chico no tiene que leerla: solo mira letra por letra y encierra A, E, I, O, U.', 690, ((len(palabras_)+1)//2)*86+4, h)
    return a
def completar(R, items, opciones_por=3):
    """items: (palabra, posición que falta). El adulto dice la palabra; el chico elige la letra que falta."""
    h = ''; usadas = []
    for i, (p, pos) in enumerate(items):
        y = i*96; ok = p[pos]; base_ = 'AEIOU' if ok in 'AEIOU' else ''.join(c for c in permitidas(*ACT) if c not in 'AEIOU')
        ops = [ok] + R.sample([c for c in base_ if c != ok], min(opciones_por-1, len(base_)-1)); R.shuffle(ops); usadas += ops + ([p] if ACT >= (3, 3) else [])
        h += rect(4, y+4, 686, 88, 12) + pic(sin_nada(p), 22, y+14, 68)
        for k, c in enumerate(p):
            x = 112 + k*48
            h += hueco(x, y+20, 42, 54) + (T(x+21, y+61, c if i == 0 or k != pos else '', 36) if (i == 0 or k != pos) else '')
        for k, o in enumerate(ops):
            cx = 480 + k*78; h += circ(cx, y+48, 29, '#eee') + T(cx, y+60, o, 32)
            if i == 0 and o == ok: h += ovalo(cx, y+48, 38, 37)
        if i == 0: h += ejemplo(300, y+90)
    return act('completar', 'escribir', 'Escribí la letra que falta.', f'digan cada palabra despacio: {oir(sin_nada(p) for p,_ in items)}. Que elija la letra del círculo y la escriba en el casillero vacío.', 690, len(items)*96+2, h, usadas)
def sin_nada(p):
    for k in D:
        if sin_tilde(k) == sin_tilde(p): return k
    raise ValueError('sin dibujo: ' + p)

# ═════ sílabas y palabras
def armar_silabas(R, cons):
    h = ''; lee = []
    for i, v in enumerate('AEIOU'):
        y = i*62; s = cons + v; lee.append(s)
        h += rect(40, y+6, 62, 52, 10) + T(71, y+45, cons, 34) + T(130, y+43, '+', 30) + rect(158, y+6, 62, 52, 10) + T(189, y+45, v, 34) + T(252, y+43, '→', 30)
        h += rect(284, y+6, 130, 52, 10) + T(349, y+45, s, 34)
        h += glifos(s, 460, y+8, 48) + hueco(575, y+6, 100, 52)
    return act('armar-silaba-' + cons, 'escribir', 'Juntá los sonidos y escribí.', f'que haga el sonido de la {cons}, lo junte con la vocal sin cortar, repase la sílaba y la escriba.', 690, 316, h, lee)
def escuchar_silaba(R, filas):
    """filas: [opciones]; la primera de cada lista es la que dicta el adulto."""
    h = ''; dichas = []; lee = []
    for i, ops in enumerate(filas):
        x, y = (i % 2)*346, (i//2)*86; ok = ops[0]; m_ = list(ops); R.shuffle(m_); dichas.append(f'{i+1}) {ok.lower()}'); lee += ops
        h += rect(x+4, y+4, 334, 76) + circ(x+30, y+42, 15, '#111') + f'<text x="{x+30}" y="{y+48}" font-size="17" font-weight="700" text-anchor="middle" fill="#fff">{i+1}</text>'
        for k, o in enumerate(m_): h += T(x+102 + k*88, y+55, o, 34)
    return act('escuchar-silaba', 'encerrar', 'Escuchá y encerrá.', 'lea una sola vez cada una: ' + ' · '.join(dichas), 690, ((len(filas)+1)//2)*86, h, lee)
def silaba_inicial(R, filas):
    """filas: (palabra con dibujo, sílaba correcta, [otras])."""
    h = ''; lee = []
    for i, (p, ok, otras) in enumerate(filas):
        y = i*94; ops = [ok] + otras; R.shuffle(ops); lee += ops
        h += rect(4, y+4, 686, 86, 12) + pic(p, 40, y+12, 70)
        for k, o in enumerate(ops):
            cx = 320 + k*130; h += rect(cx-48, y+20, 96, 56, 24) + T(cx, y+60, o, 34)
            if i == 0 and o == ok: h += ovalo(cx, y+48, 62, 40)
        if i == 0: h += ejemplo(200, y+54)
    return act('silaba-inicial', 'encerrar', '¿Con qué sílaba empieza?', f'nombren cada dibujo: {oir(p for p,_,_ in filas)}. Que dé una palmada en la primera parte y encierre esa sílaba.', 690, len(filas)*94+2, h, lee)
def leer_dibujo(R, filas):
    """filas: (palabra que lee el chico, [otros dibujos])."""
    h = ''; lee = []
    for i, (p, otros) in enumerate(filas):
        y = i*100; ops = [p] + otros; R.shuffle(ops); lee.append(p)
        h += rect(4, y+4, 686, 92, 12) + rect(20, y+22, 220, 56, 8, '#eee') + T(130, y+62, p, 36)
        for k, o in enumerate(ops):
            cx = 340 + k*125; h += pic(o, cx-36, y+14, 72)
            if i == 0 and o == p: h += ovalo(cx, y+50, 54, 46)
        if i == 0: h += ejemplo(260, y+96)
    return act('leer-y-encerrar', 'encerrar', 'Leé y encerrá el dibujo.', 'que lea sola la palabra, sonido por sonido, y busque su dibujo. No se la lea usted.', 690, len(filas)*100+2, h, lee)
def unir_palabra(R, ps):
    der = mezcla(R, ps); h = ''
    for i, (p, q) in enumerate(zip(der, ps)):
        y = i*88; h += rect(60, y+14, 230, 58, 8) + T(175, y+55, p, 34) + circ(316, y+43, 7, '#111') + circ(450, y+43, 7, '#111') + pic(q, 480, y+8, 72)
    return act('unir-palabra', 'unir', 'Leé y uní con el dibujo.', 'que lea cada palabra antes de unirla.', 690, len(ps)*88, h, ps)
def armar_palabra(R, filas):
    """filas: (palabra, [sílabas en orden])."""
    h = ''; lee = []
    for i, (p, sil) in enumerate(filas):
        y = i*104; mz = mezcla(R, sil); lee.append(p)
        h += rect(4, y+4, 686, 96, 12) + pic(p, 18, y+16, 70)
        for k, s in enumerate(mz): h += rect(112 + k*96, y+24, 86, 54, 24, '#eee') + T(155 + k*96, y+62, s, 32)
        h += T(420, y+62, '→', 32) + hueco(450, y+20, 224, 62) + (T(562, y+63, p, 36) if i == 0 else '')
        if i == 0: h += ejemplo(562, y+96)
    return act('armar-palabra', 'escribir', 'Ordená y escribí la palabra.', f'nombren cada dibujo: {oir(p for p,_ in filas)}. Las sílabas están mezcladas: que las ordene y escriba la palabra.', 690, len(filas)*104+2, h, lee)
def copiar(R, ps):
    h = ''
    for i, p in enumerate(ps):
        y = i*96; h += rect(4, y+4, 686, 88, 12) + pic(p, 18, y+14, 68) + glifos(p, 110, y+20, 54) + hueco(430, y+18, 244, 58)
    return act('escribir-palabra', 'escribir', 'Repasá y escribí la palabra.', f'nombren cada dibujo: {oir(ps)}. Que repase la palabra, la lea y la escriba en el recuadro.', 690, len(ps)*96+2, h, ps)
def bien_escrita(R, filas):
    """filas: (palabra bien, [mal escritas])."""
    h = ''; lee = []
    for i, (p, mal) in enumerate(filas):
        y = i*96; ops = [p] + mal; R.shuffle(ops); lee += ops
        h += rect(4, y+4, 686, 88, 12) + pic(p, 18, y+14, 68)
        for k, o in enumerate(ops):
            cx = 215 + k*178; h += rect(cx-74, y+20, 148, 56, 8, '#fff', 1.5) + T(cx, y+59, o, 29)
            if i == 0 and o == p: h += ovalo(cx, y+48, 82, 38)
        if i == 0: h += ejemplo(140, y+90)
    return act('bien-escrita', 'encerrar', 'Encerrá la que está bien.', f'nombren cada dibujo: {oir(p for p,_ in filas)}. Que lea las opciones y revise sonido por sonido.', 690, len(filas)*96+2, h, lee)

# ═════ oraciones
def oracion_dibujo(R, filas):
    """filas: (oración, dibujo correcto, [otros])."""
    h = ''; lee = []
    for i, (o, ok, otros) in enumerate(filas):
        y = i*150; ops = [ok] + otros; R.shuffle(ops); lee.append(o)
        h += rect(4, y+4, 686, 140, 12) + T(345, y+46, o, 34)
        for k, p in enumerate(ops):
            cx = 185 + k*160; h += pic(p, cx-34, y+66, 68)
            if i == 0 and p == ok: h += ovalo(cx, y+100, 54, 42)
        if i == 0: h += ejemplo(60, y+136)
    return act('oracion-dibujo', 'encerrar', 'Leé y encerrá de quién habla.', 'que lea sola la oración señalando cada palabra y encierre el dibujo de quien se habla.', 690, len(filas)*150, h, lee)
def pintar_palabras(R, ors):
    """Cada palabra de la oración en una caja aparte para pintar de distinto color."""
    h = ''
    for i, o in enumerate(ors):
        y = i*88; x = 20
        for p in o.split():
            w = max(70, len(p)*30 + 24); h += rect(x, y+10, w, 62, 10) + hueca(x+w/2, y+56, p, 40); x += w + 22
    return act('pintar-palabras', 'pintar', 'Pintá cada palabra distinto.', 'que lea la oración señalando: cada vagón es una palabra. Un color diferente para cada una.', 690, len(ors)*88+4, h, ors)
def ordenar_oracion(R, ors):
    h = ''
    for i, o in enumerate(ors):
        y = i*150; ps = o.split(); mz = mezcla(R, ps); x = 24
        h += rect(4, y+4, 686, 142, 12)
        for p in mz:
            w = max(70, len(p)*24 + 24); h += rect(x, y+16, w, 48, 10, '#eee') + T(x+w/2, y+50, p, 30); x += w + 18
        h += T(30, y+112, '→', 32) + linea(66, y+120, 662, y+120, 2) + (T(80, y+108, o + '.', 30, 'start') if i == 0 else '')
        if i == 0: h += ejemplo(640, y+140)
    return act('ordenar-oracion', 'escribir', 'Ordená y escribí la oración.', 'que lea las palabras mezcladas, diga la oración en voz alta y la copie en orden, dejando espacio entre palabras. Termina con un punto.', 690, len(ors)*150, h, ors)
def mayuscula_punto(R, ors):
    h = ''
    for i, o in enumerate(ors):
        y = i*84; h += rect(4, y+4, 686, 74, 10) + T(40, y+55, o.rstrip('.'), 36, 'start') + circ(620, y+47, 6, '#fff', 2)
    return act('mayuscula-punto', 'pintar', 'Encerrá el comienzo. Pintá el punto.', 'lean cada oración: que encierre la primera letra (va en mayúscula) y pinte el circulito del final (el punto).', 690, len(ors)*84+2, h, [o.rstrip('.') for o in ors])
def escribir_oracion(R, modelos):
    h = ''
    for i, (p, o) in enumerate(modelos):
        y = i*150; h += rect(4, y+4, 686, 140, 12) + pic(p, 18, y+16, 74) + T(120, y+62, o, 34, 'start') + linea(30, y+124, 660, y+124, 2)
    return act('copiar-oracion', 'escribir', 'Leé y copiá la oración.', 'que la lea, la copie en el renglón dejando espacios y ponga el punto.', 690, len(modelos)*150, h, [o for _, o in modelos])
def mi_oracion(R, p):
    h = rect(4, 4, 682, 170, 14) + rect(4, 186, 682, 80, 10) + pic(p, 20, 18, 80)
    return act('mi-oracion', 'dibujar', 'Dibujá y decí una oración.', 'que complete el dibujo, diga una oración sobre él y la escriba abajo como pueda. Si usa letras que todavía no vio, escríbalas usted.', 690, 270, h)

# ═════ cuentos, poemas y fábula (el adulto lee; el chico responde con dibujos)
def preguntas_dibujo(R, filas, nombre='escuchar-y-encerrar', orden='Escuchá y encerrá.'):
    """filas: (pregunta que lee el adulto, dibujo correcto, [otros])."""
    h = ''; notas = []
    for i, (q, ok, otros) in enumerate(filas):
        y = i*100; ops = [ok] + otros; R.shuffle(ops); notas.append(f'{i+1}) {q}')
        h += rect(4, y+4, 686, 92, 12) + circ(40, y+50, 18, '#111') + f'<text x="40" y="{y+57}" font-size="20" font-weight="700" text-anchor="middle" fill="#fff">{i+1}</text>'
        for k, p in enumerate(ops):
            cx = 200 + k*190; h += pic(p, cx-36, y+14, 72)
    return act(nombre, 'encerrar', orden, 'lea cada una y que encierre un dibujo: ' + ' '.join(notas), 690, len(filas)*100+2, h)
def tres_momentos(R, cuento):
    h = ''
    for i, t in enumerate(('1', '2', '3')):
        x = i*231; h += rect(x+4, 4, 220, 230, 12) + circ(x+32, 32, 20, '#eee') + T(x+32, 40, t, 24)
    return act('tres-momentos', 'dibujar', 'Dibujá el cuento en orden.', cuento + ' Que dibuje qué pasa primero (1), después (2) y al final (3), y lo cuente con sus palabras.', 690, 240, h)
def cara(x, y, tipo):
    h = circ(x, y, 52) + circ(x-18, y-14, 5, '#111') + circ(x+18, y-14, 5, '#111')
    if tipo == 'alegre': h += f'<path d="M{x-24} {y+14} q24 28 48 0" fill="none" stroke="#111" stroke-width="4"/>'
    elif tipo == 'triste': h += f'<path d="M{x-24} {y+30} q24 -28 48 0" fill="none" stroke="#111" stroke-width="4"/>'
    elif tipo == 'asustado': h += circ(x, y+20, 15)
    else: h += linea(x-30, y-30, x-8, y-22, 4) + linea(x+30, y-30, x+8, y-22, 4) + linea(x-20, y+24, x+20, y+24, 4)
    return h
def emociones(R, frases):
    h = ''; notas = []
    for i, (f, ok) in enumerate(frases):
        y = i*130; notas.append(f'{i+1}) «{f}»')
        h += rect(4, y+4, 686, 122, 12) + circ(40, y+64, 18, '#111') + f'<text x="40" y="{y+71}" font-size="20" font-weight="700" text-anchor="middle" fill="#fff">{i+1}</text>'
        for k, t in enumerate(('alegre', 'triste', 'asustado', 'enojado')): h += cara(150 + k*140, y+64, t)
    return act('como-suena', 'encerrar', 'Escuchá y encerrá la cara.', 'lea cada frase actuando la voz y pregunte cómo se siente quien habla: ' + ' '.join(notas) + ' Después que la repita con la misma emoción.', 690, len(frases)*130, h)
def rimas(R, filas):
    """filas: (palabra, la que rima, [otras]). Solo oído."""
    h = ''; notas = []
    for i, (p, ok, otros) in enumerate(filas):
        y = i*100; ops = [ok] + otros; R.shuffle(ops); notas.append(f'{p.lower()}: {oir(ops)}')
        h += rect(4, y+4, 686, 92, 12) + rect(16, y+12, 110, 76, 10, '#eee') + pic(p, 36, y+16, 68)
        for k, o in enumerate(ops):
            cx = 250 + k*170; h += pic(o, cx-34, y+15, 70)
            if i == 0 and o == ok: h += ovalo(cx, y+50, 56, 44)
        if i == 0: h += ejemplo(660, y+90)
    return act('rimas', 'encerrar', 'Encerrá el dibujo que rima.', 'nombren los dibujos, primero el del recuadro gris: ' + ' · '.join(notas) + '. Que diga las dos palabras y escuche si terminan igual.', 690, len(filas)*100+2, h)
def unir_rimas(R, pares):
    iz = [a for a, _ in pares]; der = mezcla(R, [b for _, b in pares]); h = ''
    for i, (a, b) in enumerate(zip(iz, der)):
        y = i*90; h += pic(a, 160, y+10, 68) + circ(262, y+44, 7, '#111') + circ(430, y+44, 7, '#111') + pic(b, 462, y+10, 68)
    return act('unir-rimas', 'unir', 'Uní los que riman.', f'nombren los dibujos: {oir(iz)} / {oir(der)}. Que una los que terminan igual.', 690, len(pares)*90, h)
def poema(R, versos, pide):
    return act('poema', 'dibujar', 'Escuchá el poema y dibujalo.', 'lea el poema dos veces, haciendo una pausa en cada línea: «' + ' / '.join(versos) + '». ' + pide, 690, 240, rect(4, 4, 682, 232, 14))
def palmas(R, ps):
    h = ''
    for i, p in enumerate(ps):
        x, y = (i % 2)*346, (i//2)*104; h += rect(x+4, y+4, 334, 96, 12) + pic(p, x+16, y+16, 70) + ''.join(circ(x+130 + k*54, y+52, 21) for k in range(4))
    return act('palmas', 'pintar', 'Aplaudí y pintá los círculos.', f'digan cada palabra con palmas, una por cada parte: {oir(ps)}. Que pinte un círculo por cada palmada.', 690, ((len(ps)+1)//2)*104, h)

# ═════ abecedario, listas, carteles
def may_min(R, ls):
    mins = mezcla(R, [l.lower() for l in ls]); h = ''
    for i, (a, b) in enumerate(zip(ls, mins)):
        y = i*74; h += rect(180, y+8, 70, 58, 10) + T(215, y+50, a, 38) + circ(276, y+37, 7, '#111') + circ(414, y+37, 7, '#111') + rect(440, y+8, 70, 58, 10) + T(475, y+50, b, 40)
    return act('mayuscula-minuscula', 'unir', 'Uní la grande con la chica.', 'digan el nombre de cada letra: son la misma, una mayúscula y otra minúscula.', 690, len(ls)*74+4, h, ls)
def abecedario(R, tramos):
    """tramos: (letras seguidas, posiciones vacías)."""
    h = ''; lee = []
    for i, (tr, vac) in enumerate(tramos):
        y = i*74; lee += list(tr)
        for k, c in enumerate(tr):
            x = 24 + k*93; h += rect(x, y+8, 82, 58, 10, '#fff' if k in vac else '#eee') + ('' if k in vac else T(x+41, y+50, c, 36))
    return act('abecedario', 'escribir', 'Completá las letras que faltan.', 'digan juntos el abecedario en orden, señalando cada casillero.', 690, len(tramos)*74+4, h, lee)
def primero_lista(R, grupos_):
    h = ''; lee = []
    for i, g in enumerate(grupos_):
        y = i*168; ok = sorted(g, key=sin_tilde); mz = mezcla(R, ok); lee += g
        h += rect(4, y+4, 686, 160, 12)
        for k, p in enumerate(mz): h += rect(30, y+18 + k*46, 220, 40, 8, '#eee') + T(140, y+48 + k*46, p, 28)
        h += T(300, y+94, '→', 34)
        for k in range(3): h += T(360, y+48 + k*46, f'{k+1}', 24) + linea(385, y+52 + k*46, 650, y+52 + k*46, 2) + (T(400, y+46 + k*46, ok[k], 26, 'start') if i == 0 else '')
        if i == 0: h += ejemplo(300, y+156)
    return act('ordenar-lista', 'escribir', 'Ordená por la primera letra.', 'miren la primera letra de cada palabra y búsquenla en el abecedario: la que aparece antes va primero.', 690, len(grupos_)*168, h, lee)
def lista_dibujos(R, lista, otros):
    ps = list(lista) + list(otros); R.shuffle(ps)
    h = rect(4, 4, 220, len(lista)*56+20, 12, '#eee') + ''.join(T(114, 52 + i*56, p, 30) for i, p in enumerate(lista))
    for i, p in enumerate(ps):
        x, y = 250 + (i % 3)*146, 8 + (i//3)*110; h += rect(x, y, 134, 98, 12) + pic(p, x+31, y+13, 72)
    return act('leer-lista', 'encerrar', 'Leé la lista y encerrá.', 'que lea sola la lista y encierre solamente los dibujos de las cosas que están anotadas.', 690, max(len(lista)*56+28, ((len(ps)+2)//3)*110+8), h, lista)
def hacer_lista(R, ps):
    h = rect(120, 4, 450, len(ps)*86+14, 14)
    for i, p in enumerate(ps):
        y = i*86+10; h += pic(p, 140, y+6, 68) + linea(240, y+66, 546, y+66, 2)
    return act('escribir-lista', 'escribir', 'Escribí la lista.', f'nombren cada dibujo: {oir(ps)}. Que escriba cada palabra en su renglón, una debajo de la otra.', 690, len(ps)*86+22, h, ps)
def cartel_lugar(R, filas):
    """filas: (texto del cartel, dibujo del lugar)."""
    der = mezcla(R, [p for _, p in filas]); h = ''
    for i, ((c, _), p) in enumerate(zip(filas, der)):
        y = i*90; h += rect(60, y+12, 240, 62, 6) + T(180, y+55, c, 32) + circ(326, y+43, 7, '#111') + circ(450, y+43, 7, '#111') + pic(p, 480, y+8, 72)
    return act('cartel-lugar', 'unir', 'Leé el cartel y unilo.', 'que lea cada cartel y diga dónde lo pondría.', 690, len(filas)*90, h, [c for c, _ in filas])
def hacer_cartel(R, ejemplo_):
    h = rect(60, 6, 570, 190, 16) + hueca(345, 80, ejemplo_, 52) + linea(110, 160, 580, 160, 2)
    return act('hacer-cartel', 'pintar', 'Pintá y copiá el cartel.', 'que lea el cartel, pinte las letras y lo copie en el renglón. Decidan juntos dónde pegarlo.', 690, 204, h, [ejemplo_])
def agenda(R, filas, preguntas):
    h = ''
    for i, (dia, p, nombre) in enumerate(filas):
        y = i*84; h += rect(80, y+6, 240, 72, 6, '#eee') + T(200, y+54, dia, 30) + rect(320, y+6, 290, 72, 6) + T(405, y+54, nombre, 30) + pic(p, 520, y+10, 64)
    return act('agenda', 'pintar', 'Escuchá y pintá el día.', 'que lea los días. Después pregunte, de a una: ' + ' '.join(preguntas) + ' Que pinte la respuesta.', 690, len(filas)*84+8, h, [d for d, _, _ in filas] + [n for _, _, n in filas])

# ═════════ PLAN de las 60 lecciones
N1 = ['SOFI','TOMI','LUZ','ANA']
PLAN = {
 (1,1): [(nombre_igual,[('TOMI',['SOFI','LUZ']),('ANA',['LEO','EMA']),('MATEO',['SOL','BRUNO'])]), (largo_corto,[('LUZ','VALENTINA'),('SANTIAGO','ANA'),('LEO','FRANCISCO')],'largo'), (mi_cartel,), (trazos,'rectos')],
 (1,2): [(mi_cartel,), (nombre_igual,[('SOFI',['SOLE','SARA']),('JUAN',['JULI','JOSE']),('MILA',['MIA','MORA'])]), (unir_nombres,['LUCA','EMA','PEDRO','INA']), (trazos,'olas')],
 (1,3): [(misma_inicial,[('T',['TOMI','ANA','TINA']),('M',['SOFI','MATEO','MILA']),('L',['LUZ','LEO','BRUNO'])]), (empieza_como,'MANO',['MONO','MOTO','MANZANA'],['PATO','SOL','LUNA']), (largo_corto,[('MARTINA','SOL'),('IAN','AGUSTINA'),('BENJAMÍN','LOLA')],'corto'), (trazos,'picos')],
 (1,4): [(lista_marcar,['ANA','BRUNO','LUZ','TOMI','SOFI'],['Bruno','Sofi','Ana']), (nombre_igual,[('LUZ',['LEO','LOLA']),('BRUNO',['BIANCA','BENI']),('TOMI',['TINA','TEO'])]), (misma_inicial,[('A',['ANA','LUZ','TOMI']),('B',['SOFI','BRUNO','ANA'])]), (dibujar_libre,'Dibujate con tu grupo.','que se dibuje con compañeros o amigos y diga sus nombres. Escríbalos usted debajo de cada uno.')],

 (2,1): [(trazar,['A','E','I','O','U']), (unir_inicial,['AVIÓN','ELEFANTE','ISLA','OSO','UVA']), (buscar,'A',['E','I','O','U']), (dibujar_con,['A','O'])],
 (2,2): [(vocales_en,['SOFI','TOMI','ANA','MATEO']), (buscar,'O',['A','E','I','U']), (inicial,['OVEJA','ÁRBOL','UVA','ESTRELLA'],list('AEIOU')), (trazar,['A','E','O'])],
 (2,3): [(vocales_en,['PELOTA','MESA','LUNA','PATO']), (unir_inicial,['ÁRBOL','IMÁN','UNICORNIO','ESTRELLA']), (pintar_letra,'E',['A','I','O','U']), (trazar,['I','U'])],
 (2,4): [(completar,[('PATO',1),('LUNA',1),('GATO',3),('PELOTA',3)]), (pintar_letra,'U',['A','E','I','O']), (inicial,['ISLA','AVIÓN','OSO','ELEFANTE'],list('AEIOU')), (palmas,['PELOTA','PATO','ELEFANTE','UVA'])],

 (3,1): [(trazar,['M','P']), (suena,'M',['MANO','MONO','MOTO'],['PATO','PELOTA','PIÑA']), (inicial,['PATO','MARIPOSA','PELOTA','MANZANA'],['M','P','A']), (buscar,'M',['P','A','O'])],
 (3,2): [(armar_silabas,'M'), (armar_silabas,'P'), (escuchar_silaba,[['MA','PA','MO'],['PI','MI','PE'],['MU','PU','MA'],['PO','MO','PA']]), (silaba_inicial,[('MANO','MA',['PA','MO']),('PIÑA','PI',['MI','PA']),('MOTO','MO',['PO','MA'])])],
 (3,3): [(unir_palabra,['MANO','PAPÁ','MONO']) if False else (escuchar_silaba,[['PA','MA','PO'],['ME','PE','MI'],['PU','MU','PI'],['MI','PI','ME']]), (completar,[('MAMÁ',0),('PAPÁ',2)]), (bien_escrita,[('PAPÁ',['PAMÁ','MAPÁ'])]), (copiar,['MAMÁ','PAPÁ'])],
 (3,4): [(completar,[('PAPÁ',0),('MAMÁ',1)]), (trazar,['MA','PA','MI','PO']), (silaba_inicial,[('PATO','PA',['MA','PI']),('MANZANA','MA',['MO','PA']),('PELOTA','PE',['PO','ME'])]), (dibujar_con,['M','P'])],

 (4,1): [(trazar,['S','L']), (suena,'S',['SOL','SOPA','SILLA'],['LUNA','LOBO','LUPA']), (inicial,['LUNA','SOL','LEÓN','SOPA'],['S','L','M','P']), (pintar_letra,'L',['S','M','P'])],
 (4,2): [(armar_silabas,'S'), (armar_silabas,'L'), (escuchar_silaba,[['SA','LA','SO'],['LU','SU','LO'],['SE','LE','SI'],['LI','SI','LA']]), (silaba_inicial,[('SOPA','SO',['SA','LO']),('LUNA','LU',['SU','LA']),('SILLA','SI',['LI','SA'])])],
 (4,3): [(leer_dibujo,[('SOPA',['LUNA','MANO']),('LUPA',['SOL','PAPÁ']),('MANO',['SOPA','LUPA'])]) if False else (leer_dibujo,[('SOPA',['LOBO','PELOTA']),('LUPA',['SOL','PAPÁ']),('PAPÁ',['SOPA','LUPA'])]), (armar_palabra,[('SOPA',['SO','PA']),('LUPA',['LU','PA']),('PAPÁ',['PA','PA'])]) if False else (armar_palabra,[('SOPA',['SO','PA']),('LUPA',['LU','PA'])]), (pintar_palabras,['MI MAMÁ','LA SOPA','ESE OSO']), (trazar,['SO','LA','LU'])],
 (4,4): [(completar,[('SOPA',0),('LUPA',2),('SOPA',2)]), (bien_escrita,[('SOPA',['SOMA','LOPA']),('LUPA',['SUPA','LUMA']),('PAPÁ',['PALA','SAPA'])]), (copiar,['SOPA','LUPA']), (silaba_inicial,[('LOBO','LO',['SO','LA']),('SOL','SO',['LO','SE']),('LEÓN','LE',['SE','LI'])])],

 (5,1): [(trazar,['T','TA','TE']), (armar_silabas,'T'), (suena,'T',['TAZA','TORTA'],['DADO','PATO','LUNA','SOL']), (leer_dibujo,[('PATO',['PAPÁ','SOPA']),('MOTO',['MANO','LUPA']),('PELOTA',['PAPÁ','SOL'])])],
 (5,2): [(trazar,['N','D']), (inicial,['NARIZ','DADO','NUBE','DEDO'],['N','D','T','M']), (escuchar_silaba,[['NA','DA','NO'],['DU','NU','DO'],['NI','DI','NE'],['DE','NE','DA']]), (silaba_inicial,[('NUBE','NU',['DU','NA']),('DONA','DO',['NO','DA']),('NARIZ','NA',['DA','NI'])])],
 (5,3): [(leer_dibujo,[('DADO',['DEDO','DONA']),('LUNA',['PATO','SOL']),('MONO',['MOTO','MANO'])]), (oracion_dibujo,[('EL PATO NADA.','PATO',['MONO','LOBO']),('LA LUNA SALE.','LUNA',['SOL','NUBE'])]), (armar_palabra,[('DADO',['DA','DO']),('LUNA',['LU','NA']),('PELOTA',['PE','LO','TA'])]), (pintar_palabras,['LA NENA SALTA','MI DEDO','EL DADO'])],
 (5,4): [(completar,[('PATO',2),('DEDO',0),('LUNA',2),('MOTO',2)]), (bien_escrita,[('DADO',['TADO','DATO']),('MOTO',['MODO','NOTO']),('LUNA',['LUMA','NULA'])]), (copiar,['DEDO','MOTO','PATO']), (suena,'D',['DADO','DEDO','DONA'],['TAZA','NUBE','TORTA'])],

 (6,1): [(preguntas_dibujo,[('¿De quién habla el cuento «Los tres chanchitos»? (chancho, rana o pato)','CHANCHO',['RANA','PATO']),('¿De quién habla «El patito feo»? (pato, gato o león)','PATO',['GATO','LEÓN']),('¿Quién aparece en «Caperucita Roja»? (lobo, elefante u oveja)','LOBO',['ELEFANTE','OVEJA'])],'titulo-dibujo','Escuchá el título y encerrá.'), (dibujar_libre,'Dibujá la tapa de tu cuento.','que elija un cuento conocido, dibuje su tapa y diga el título. Escríbalo usted arriba del dibujo.'), (buscar,'L',['T','M','P']), (palmas,['LOBO','CASA','PATO','MARIPOSA'])],
 (6,2): [(tres_momentos,'cuenten juntos Los tres chanchitos: construyen sus casas; llega el lobo; se refugian en la casa de ladrillos.'), (preguntas_dibujo,[('En Los tres chanchitos, ¿quién sopla las casas?','LOBO',['OSO','GATO']),('¿Qué construyen los chanchitos?','CASA',['BARCO','CAMA']),('¿Quiénes hacen las casas?','CHANCHO',['PATO','RANA'])]), (emociones,[('¡Viene el lobo!','asustado'),('¡Qué linda casa hice!','alegre')]), (trazar,['A','O','E'])],
 (6,3): [(preguntas_dibujo,[('¿Quién usa una capa roja y lleva una canasta? (nena, lobo o pato)','NIÑA',['LOBO','PATO']),('¿Quién tiene la boca grande en el cuento de Caperucita?','LOBO',['NIÑA','OVEJA']),('¿Adónde va Caperucita? (casa, barco o isla)','CASA',['BARCO','ISLA'])]), (dibujar_libre,'Dibujá tu personaje preferido.','que dibuje un personaje de un cuento, diga su nombre y cómo es. Escriba usted el nombre; el chico puede repasar las letras que ya conoce.'), (inicial,['LOBO','PATO','NUBE','OSO'],['L','P','N','O']), (palmas,['CONEJO','LOBO','NIÑA','ELEFANTE'])],
 (6,4): [(emociones,[('¡Abuelita, qué dientes tan grandes tenés!','asustado'),('¡Soplaré y soplaré y la casa derribaré!','enojado'),('¡Por fin estamos a salvo!','alegre')]), (tres_momentos,'cuenten juntos Caperucita Roja: sale de su casa; se encuentra al lobo; el cazador las salva.'), (preguntas_dibujo,[('¿Quién dice «soplaré y soplaré»?','LOBO',['CHANCHO','PATO']),('¿Quién dice «cuac»?','PATO',['GATO','VACA'])]), (dibujar_libre,'Dibujá quién dice tu frase.','que elija una frase famosa de un cuento, la diga con emoción y dibuje a quien la dice.')],

 (7,1): [(trazar,['C','F']), (armar_silabas,'F'), (escuchar_silaba,[['CA','FA','CO'],['FU','CU','FO'],['CO','FO','CA'],['FI','FE','FA']]), (silaba_inicial,[('CASA','CA',['FA','CO']),('FOCA','FO',['CO','FA']),('CAMA','CA',['MA','CU'])])],
 (7,2): [(trazar,['B','BA','BO']), (armar_silabas,'B'), (inicial,['BOTA','PATO','BARCO','PELOTA'],['B','P','D','M']), (suena,'B',['BOTA','BARCO','BALLENA'],['PATO','PIÑA','DADO'])],
 (7,3): [(leer_dibujo,[('FOCA',['PATO','MONO']),('BOTA',['MOTO','CAMA']),('CAMA',['CASA','NUBE'])]), (oracion_dibujo,[('EL BEBÉ TIENE UNA BOTA.','BEBÉ',['PATO','LEÓN']) if False else ('EL MONO TOMA SOPA.','MONO',['PATO','LEÓN']),('LA FOCA NADA.','FOCA',['MONO','OSO'])]), (armar_palabra,[('CAMA',['CA','MA']),('BOTA',['BO','TA']),('FOCA',['FO','CA'])]), (pintar_palabras,['LA FOCA BEBE','MI CAMA','ESA BOTA'])],
 (7,4): [(completar,[('CASA',0),('BOTA',0),('FOCA',0),('CAMA',2)]), (bien_escrita,[('BOTA',['POTA','BODA']),('CASA',['CAMA','FASA']),('FOCA',['FOSA','BOCA'])]), (copiar,['CAMA','BOTA','FOCA']), (silaba_inicial,[('BOTA','BO',['PO','DO']),('BARCO','BA',['PA','DA']),('BÚHO','BU',['PU','DU'])])],

 (8,1): [(pintar_palabras,['EL SOL SALE','LA FOCA NADA','MI MAMÁ SALE']), (oracion_dibujo,[('EL MONO COME.','MONO',['PATO','LOBO']),('LA PELOTA BOTA.','PELOTA',['CAMA','NUBE'])]), (mi_oracion,'PATO'), (ordenar_oracion,['EL SOL SALE','MI PATO NADA'])],
 (8,2): [(mayuscula_punto,['El sol sale.','La foca nada.','Mi mono come.','Ese dado es mío.']), (bien_escrita,[('PATO',['PADO','BATO'])]) if False else (oracion_dibujo,[('EL OSO COME.','OSO',['MONO','PATO']),('LA LUNA SALE.','LUNA',['SOL','NUBE'])]), (escribir_oracion,[('SOL','EL SOL SALE.')]), (buscar,'B',['P','D','M'])],
 (8,3): [(ordenar_oracion,['EL PATO NADA','LA FOCA COME','MI MAMÁ SALE']), (oracion_dibujo,[('EL LOBO CAMINA.','LOBO',['PATO','MONO'])]), (mi_oracion,'MONO'), (pintar_palabras,['EL OSO SUBE','LA NENA SALTA'])],
 (8,4): [(escribir_oracion,[('SOPA','EL BEBÉ TOMA SOPA.'),('PATO','MI PATO NADA.')]), (mayuscula_punto,['La nena salta.','El sapo salta.','Mi moto es linda.']), (ordenar_oracion,['LA LUNA SALE']), (mi_oracion,'PELOTA')],

 (9,1): [(trazar,['R','RA','RO']), (armar_silabas,'R'), (suena,'R',['RANA','RATÓN','ROSA'],['LUNA','LOBO','LUPA']), (leer_dibujo,[('RANA',['LUNA','PATO']),('ROSA',['SOPA','BOTA']),('PERA',['PELOTA','PAPÁ'])])],
 (9,2): [(trazar,['G','J']), (escuchar_silaba,[['GA','JA','GO'],['JO','GO','JA'],['GU','JU','GA'],['JE','JI','JA']]), (inicial,['GATO','JIRAFA','GALLINA','JUGO'],['G','J','C','R']), (silaba_inicial,[('GATO','GA',['JA','CA']),('JUGO','JU',['GU','CU']),('JIRAFA','JI',['GA','RI'])])],
 (9,3): [(leer_dibujo,[('GATO',['PATO','MONO']),('JIRAFA',['RANA','FOCA']),('JUGO',['DADO','ROSA'])]), (oracion_dibujo,[('LA JIRAFA COME.','JIRAFA',['RANA','GATO']),('EL RATÓN SALTA.','RATÓN',['LOBO','OSO'])]), (armar_palabra,[('RANA',['RA','NA']),('GATO',['GA','TO']),('JIRAFA',['JI','RA','FA'])]), (unir_palabra,['ROSA','JUGO','GATO','RANA'])],
 (9,4): [(completar,[('ROSA',0),('GATO',0),('JUGO',2),('PERA',2)]), (bien_escrita,[('RANA',['LANA','RAMA']),('GATO',['JATO','CATO']),('ROSA',['LOSA','ROTA'])]), (copiar,['RANA','GATO','JUGO']), (inicial,['RATÓN','LEÓN','ROSA','LUPA'],['R','L','J','G'])],

 (10,1): [(poema,['El sapo Pepe','salta y salta,','se pone un gorro','y nada le falta'],'Pregunte qué palabras suenan parecido al final (salta, falta). Que dibuje al sapo Pepe.'), (rimas,[('RANA','MANZANA',['LOBO','SOL']),('GATO','PATO',['LUNA','CASA']),('SOL','CARACOL',['NUBE','RANA'])]), (palmas,['SAPO','MANZANA','PATO','CARACOL']) if False else (palmas,['MANZANA','PATO','CARACOL','SOL']), (trazar,['SA','PE'])],
 (10,2): [(rimas,[('LEÓN','AVIÓN',['MONO','MESA']) if False else ('LEÓN','RATÓN',['MONO','PATO']),('ROSA','MARIPOSA',['RANA','LUNA']),('OSO','HUESO',['OVEJA','UVA'])]), (unir_rimas,[('GATO','ZAPATO'),('ESTRELLA','BOTELLA'),('PIÑA','NIÑA'),('DADO','HELADO')]), (empieza_como,'PATO',['PELOTA','PIÑA','PALOMA'],['GATO','LUNA','SOL']), (dibujar_libre,'Dibujá dos cosas que rimen.','que piense dos palabras que terminen igual, las diga y las dibuje.')],
 (10,3): [(poema,['La luna sale,','la luna brilla,','se va el sol,','duerme la ardilla'],'Léanlo otra vez juntos haciendo una pausa en cada línea. Que dibuje lo que pasa.'), (preguntas_dibujo,[('En el poema, ¿qué sale y brilla?','LUNA',['SOL','NUBE']),('¿Qué se va?','SOL',['LUNA','ESTRELLA'])]), (leer_dibujo,[('LUNA',['SOL','NUBE']),('RANA',['ROSA','LOBO'])]), (pintar_palabras,['LA LUNA SALE','EL SOL SALE'])],
 (10,4): [(escribir_oracion,[('LUNA','LA LUNA SALE.'),('SOL','EL SOL SALE.')]), (bien_escrita,[('LUNA',['LUMA','NULA']),('SOL',['SOS','LOS']),('RANA',['RAMA','NARA'])]), (mi_oracion,'ESTRELLA'), (unir_rimas,[('RANA','MANZANA'),('GATO','PATO'),('SOL','CARACOL')])],

 (11,1): [(trazar,['V','VA','VE']), (armar_silabas,'V'), (leer_dibujo,[('VACA',['FOCA','CAMA']),('VELA',['PELOTA','RANA']),('UVA',['PERA','ROSA'])]), (inicial,['VACA','BOTA','VELA','BEBÉ'],['V','B','F','D'])],
 (11,2): [(trazar,['Ñ','LL']), (completar,[('PIÑA',2),('NIÑA',2)]), (buscar,'Ñ',['N','M','L']), (leer_dibujo,[('PIÑA',['PERA','UVA']),('SILLA',['CAMA','VELA']),('NIÑA',['NARIZ','NUBE'])])],
 (11,3): [(unir_palabra,['LLAVE','PIÑA','VELA','SILLA']), (oracion_dibujo,[('LA VACA COME.','VACA',['GATO','OSO']),('LA NIÑA SALTA.','NIÑA',['RANA','LOBO'])]), (armar_palabra,[('SILLA',['SI','LLA']),('VACA',['VA','CA']),('PIÑA',['PI','ÑA'])]), (pintar_palabras,['LA VELA AMARILLA','MI SILLA','UNA PIÑA'])],
 (11,4): [(copiar,['VACA','LLAVE','PIÑA']), (bien_escrita,[('VELA',['BELA','VALE']),('SILLA',['SIÑA','SILA']),('PIÑA',['PINA','PILLA'])]), (completar,[('SILLA',0),('VACA',0),('LLAVE',3)]), (escribir_oracion,[('NIÑA','LA NIÑA TIENE UNA LLAVE.')])],

 (12,1): [(trazar,['Y','Z']), (inicial,['ZAPATO','YOYÓ','ZORRO','SOL'],['Z','Y','S','L']) if False else (inicial,['ZAPATO','YOYÓ','ZORRO','VACA'],['Z','Y','V','L']), (leer_dibujo,[('ZAPATO',['PATO','BOTA']),('ZORRO',['LOBO','GATO']),('TAZA',['CASA','SOPA'])]), (copiar,['TAZA','ZORRO'])],
 (12,2): [(trazar,['H','QUE','QUI']), (completar,[('HELADO',0),('HUEVO',0),('QUESO',0),('HUESO',0)]), (leer_dibujo,[('QUESO',['HUESO','BESO']) if False else ('QUESO',['HUESO','PERA']),('HUEVO',['UVA','LUNA']),('HELADO',['DADO','PELOTA'])]), (armar_palabra,[('QUESO',['QUE','SO']),('HUEVO',['HUE','VO']),('HELADO',['HE','LA','DO'])])],
 (12,3): [(trazar,['K','X']), (completar,[('KOALA',0),('KIWI',0),('TAXI',2)]), (unir_palabra,['KIWI','TAXI','KOALA','QUESO']), (buscar,'K',['X','H','Y','Q'])],
 (12,4): [(armar_palabra,[('ZAPATO',['ZA','PA','TO']),('HELADO',['HE','LA','DO']),('JIRAFA',['JI','RA','FA'])]), (bien_escrita,[('HUEVO',['UEVO','HUEBO']),('QUESO',['KESO','QESO']),('ZAPATO',['SAPATO','ZAPADO'])]), (hacer_lista,['VACA','ZORRO','GATO']), (abecedario,[('ABCDEFG',[1,3,5]),('HIJKLMN',[2,4,6])])],

 (13,1): [(abecedario,[('ABCDEFG',[2,4]),('HIJKLMN',[1,3,5]),('ÑOPQRST',[2,4,6]),('TUVWXYZ',[1,3,5])]), (buscar,'D',['B','P','Q']), (inicial,['ELEFANTE','FOCA','GATO','HUEVO'],['E','F','G','H']), (trazar,['A','B','C','D'])],
 (13,2): [(may_min,['A','E','M','S','T']), (may_min,['B','D','G','R']) if False else (pintar_letra,'B',['D','P','Q']), (mayuscula_punto,['Sofi come una pera.','Tomi juega con la pelota.','Mi gato duerme.']), (escribir_oracion,[('NIÑA','ANA TIENE UN GLOBO.')])],
 (13,3): [(primero_lista,[['LUZ','DANI','PEDRO'],['SOFI','ANA','MATEO']]), (abecedario,[('ABCDEFG',[0,3,6]),('MNÑOPQR',[1,4,5])]), (buscar,'L',['I','T','F']), (mayuscula_punto,['Dani salta.','Luz lee.'])],
 (13,4): [(primero_lista,[['PERRO','GATO','VACA'],['OSO','RANA','MONO']]), (lista_dibujos,['PATO','LEÓN','RANA'],['GATO','FOCA','OSO']), (lista_marcar,['CABALLO','CONEJO','OVEJA','VACA','ZORRO'],['vaca','conejo','zorro']), (inicial,['OVEJA','PALOMA','RATÓN','VACA'],['O','P','R','V'])],

 (14,1): [(lista_dibujos,['QUESO','HUEVO','PERA'],['UVA','MANZANA','HELADO']), (hacer_lista,['PERA','UVA','HUEVO','QUESO']), (primero_lista,[['UVA','PERA','KIWI']]), (palmas,['MANZANA','PERA','QUESO','HELADO'])],
 (14,2): [(cartel_lugar,[('JUEGOS','PELOTA'),('COCINA','SOPA'),('BIBLIOTECA','LIBRO'),('DORMIR','CAMA')]), (hacer_cartel,'SILENCIO'), (mayuscula_punto,['Guardá los libros.','Cuidá las plantas.']), (buscar,'C',['G','O','Q'])],
 (14,3): [(leer_dibujo,[('GLOBO',['PELOTA','SOL']),('LIBRO',['LUPA','CAMA']),('LÁPIZ',['LLAVE','VELA'])]), (copiar,['GLOBO','LIBRO','PELOTA']), (bien_escrita,[('LÁPIZ',['LÁPIS','LÁBIZ']),('GLOBO',['GOLBO','GLOVO']),('LIBRO',['LIVRO','LIBO'])]), (hacer_cartel,'MIS LÁPICES')],
 (14,4): [(agenda,[('LUNES','PLAZA','PLAZA'),('MIÉRCOLES','PELOTA','JUEGO'),('VIERNES','LIBRO','CUENTO')],['¿Qué día vamos a la plaza?','¿Qué día hay cuento?']), (armar_palabra,[('PLAZA',['PLA','ZA']),('LIBRO',['LI','BRO'])]), (hacer_lista,['PELOTA','LIBRO','LÁPIZ']), (dibujar_libre,'Dibujá lo que hacés hoy.','pregunte qué día es, léanlo en la agenda y que dibuje una actividad de ese día. Que la cuente.')],

 (15,1): [(preguntas_dibujo,[('¿Quién dormía al principio de la fábula?','LEÓN',['RATÓN','OSO']),('¿Quién lo despertó?','RATÓN',['GATO','MONO']),('¿Quién mordió la red?','RATÓN',['LEÓN','LOBO'])]), (tres_momentos,'cuéntele la fábula: el ratón despierta al león; el león lo deja ir; el ratón muerde la red y lo salva.'), (leer_dibujo,[('LEÓN',['LOBO','RATÓN']),('RATÓN',['RANA','GATO'])]), (emociones,[('¡Por favor, no me comas!','asustado'),('¡Quién me despertó!','enojado')])],
 (15,2): [(preguntas_dibujo,[('¿Quién es chiquito en la fábula?','RATÓN',['LEÓN','ELEFANTE']),('¿Quién es grande y fuerte?','LEÓN',['RATÓN','POLLITO'])]), (unir_palabra,['LEÓN','RATÓN','OSO','MONO']), (oracion_dibujo,[('EL RATÓN ES PEQUEÑO.','RATÓN',['LEÓN','JIRAFA']),('EL LEÓN ES FUERTE.','LEÓN',['RATÓN','RANA'])]), (copiar,['LEÓN','RATÓN'])],
 (15,3): [(emociones,[('¡Gracias, me salvaste!','alegre'),('Nadie me quiere ayudar.','triste')]), (dibujar_libre,'Dibujá cómo ayudás a alguien.','hablen de la enseñanza de la fábula: todos podemos ayudar, aunque seamos chiquitos. Que dibuje una vez que ayudó y la cuente.'), (escribir_oracion,[('RATÓN','TODOS PODEMOS AYUDAR.')]), (ordenar_oracion,['EL RATÓN AYUDA'])],
 (15,4): [(tres_momentos,'recuerden la fábula: el león atrapa al ratón; lo deja ir; el ratón lo salva.'), (ordenar_oracion,['EL LEÓN DUERME','EL RATÓN SALE']), (mi_oracion,'LEÓN'), (bien_escrita,[('LEÓN',['LEÓM','NEÓL']),('RATÓN',['LATÓN','RATÓM'])])],
}
D['CHANCHO'] = '🐷'

ACT = (1, 1)
def titulo(L):
    partes = L.titulo.split(' · ')
    if len(L.titulo) >= 60 and len(partes) > 1: partes = partes[:-1]
    return (' · '.join(partes) or f'Misión {L.mision}, lección {L.nivel}').upper()

def armar(L):
    global ACT
    ACT = (L.mision, L.nivel); R = random.Random(f'l1|{L.mision}|{L.nivel}')
    return [fn(R, *args) for fn, *args in PLAN[ACT]]

def revisar(L, sel):
    m, n = L.mision, L.nivel; malas = []
    if len(sel) != 4: malas.append(f'{len(sel)} actividades')
    if len({a.recurso for a in sel}) != len(sel): malas.append('actividad repetida: ' + ', '.join(a.recurso for a in sel))
    if sum(a.verbo == 'unir' for a in sel) > 1: malas.append('más de un unir')
    for a in sel:
        for p in a.lee:
            no = no_puede_leer(p, m, n)
            if no: malas.append(f'{a.recurso} «{p}» {no}')
    return malas
