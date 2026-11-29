from dibujo import *

OBRAS = {}

# ---------- 2.1 Planta en maceta ----------
MACETA = 'M158 208H242L230 276H170Z'
def hoja(x, y, dx, dy, a):
    px, py = x + dx, y + dy
    nx, ny = -dy, dx; n = math.hypot(nx, ny); nx, ny = nx / n * a, ny / n * a
    mx, my = x + dx * .5, y + dy * .5
    return f'M{x} {y}Q{mx+nx:.0f} {my+ny:.0f} {px} {py}Q{mx-nx:.0f} {my-ny:.0f} {x} {y}Z'
HOJAS = [(200, 196, 6, -156, 28), (198, 196, -60, -126, 28), (202, 196, 68, -118, 30), (196, 196, -94, -58, 30), (204, 196, 94, -50, 28), (198, 198, -36, -64, 22), (204, 198, 40, -60, 22)]
def a1():
    return L(60, 276, 340, 276) + ayuda(E(200, 110, 112, 88)) + P(MACETA) + R(150, 194, 100, 16)
def a2():
    return (guia('M200 20V290M88 110H312') + L(60, 276, 340, 276) + P(MACETA, PAPEL) + R(150, 194, 100, 16, PAPEL) +
            ''.join(P(f'M{x} {y}Q{x+dx*.4:.0f} {y+dy*.7:.0f} {x+dx} {y+dy}') for x, y, dx, dy, a in HOJAS))
def a3():
    return ''.join(P(hoja(*h), PAPEL) for h in HOJAS)
def a4():
    s = ''
    for i, (x, y, dx, dy, a) in enumerate(HOJAS):
        atras = i < 5
        s += P(hoja(x, y, dx, dy, a), '#d6d2ca' if i < 3 else PAPEL)
        s += P(f'M{x} {y}Q{x+dx*.5:.0f} {y+dy*.52:.0f} {x+dx*.93:.0f} {y+dy*.93:.0f}', w=1.2)
        for t in (.42, .62):
            s += L(x + dx * t, y + dy * t, x + dx * (t + .13) - dy * .07, y + dy * (t + .13) + dx * .07, w=.8) + L(x + dx * t, y + dy * t, x + dx * (t + .13) + dy * .07, y + dy * (t + .13) - dx * .07, w=.8)
        if atras and i > 2:
            s += clip(f'h{i}', hoja(x, y, dx, dy, a), trama(x - 110, y - 170, x + 110, y + 10, 7, 40, w=.5))
    return s + R(150, 194, 100, 16, PAPEL) + clip('mc', 'M214 210H241L230 275H210Z', trama(200, 205, 250, 280, 5, 75)) + P(MACETA, 'none', w=2.4) + L(163, 228, 237, 228) + L(166, 242, 234, 242) + clip('ms', 'M234 277Q280 266 318 278Q282 290 232 284Z', trama(215, 255, 325, 295, 5, 20))
OBRAS['1'] = dict(
    titulo='Una planta, de lo general al detalle', capas=[a1, a2, a3, a4],
    que='Un dibujo de observación de una planta en su maceta.',
    consigna='Dibujá una planta real, empezando por las formas grandes y terminando por los detalles.',
    desafio='Resolver una forma complicada en orden y dibujar hojas que se tapan o van en distintas direcciones.',
    materiales=['Hoja de dibujo n.º 5', 'lápices HB, 2B y 4B', 'goma', 'una planta en maceta'],
    pasos=[('Las masas', 'Mirá la planta entera. Marcá muy suave tres formas: la línea de apoyo, la maceta y un óvalo que encierre todas las hojas. Compará cuánto más alto es el follaje que la maceta.'),
           ('La estructura', 'Trazá un eje vertical y uno horizontal de control. Dibujá la línea del medio de cada hoja principal: de dónde sale, hacia dónde va y dónde se dobla.'),
           ('Los contornos', 'Sobre cada línea del medio, construí el contorno de la hoja. Mirá cuáles son más anchas y cuáles están de costado. Borrá lo que queda tapado por la hoja de adelante.'),
           ('Detalle y valor', 'Agregá las nervaduras, las marcas de la maceta y la sombra en la mesa. Oscurecé las hojas que están atrás o abajo para separarlas de las de adelante.')],
    version='Dibujá la planta que tengas. Si no tenés, usá una rama con hojas dentro de un vaso o frasco.',
    revisa=['La planta entra bien en la hoja.', 'Las hojas salen de un lugar creíble.', 'Se nota cuáles están adelante y cuáles atrás.', 'Los detalles aparecen después de la estructura.'],
    detalle='¿Qué hoja te resultó más difícil y qué miraste para resolverla?')

# ---------- 2.2 Luz y sombra ----------
CIL = 'M52 112V232Q52 248 94 248Q136 248 136 232V112Z'
CUBO_F = 'M284 178H350V244H284Z'; CUBO_T = 'M284 178L310 156H376L350 178Z'; CUBO_L = 'M350 178L376 156V222L350 244Z'
def b1():
    return L(0, 196, 400, 196) + P(CIL, PAPEL) + E(94, 112, 42, 13, PAPEL) + P(CUBO_F, PAPEL) + P(CUBO_T, PAPEL) + P(CUBO_L, PAPEL) + C(218, 224, 40, PAPEL)
def b2():
    sol = C(36, 34, 13, '#ffd45c') + ''.join(L(36 + 18 * math.cos(a), 34 + 18 * math.sin(a), 36 + 28 * math.cos(a), 34 + 28 * math.sin(a), '#c4891a', 2) for a in [i * math.pi / 4 for i in range(8)])
    flecha = P('M62 52L118 86M118 86l-13 -2M118 86l-5 -12', s='#c4551f', w=2.5)
    return sol + flecha + guia('M218 188Q240 214 230 262M114 114V244')
def b3():
    valores = ''.join(R(228 + i * 32, 16, 30, 30, c, INK, 1) for i, c in enumerate(['#ffffff', '#d4d1cb', '#a09da0', '#66636a', '#2e2d34'])) + T(306, 62, 'escala de 5 valores', 11, b=False)
    cil = clip('c', CIL, R(42, 90, 100, 170, '#d4d1cb', 'none', 0) + R(100, 90, 18, 170, '#a09da0', 'none', 0) + R(118, 90, 22, 170, '#66636a', 'none', 0) + R(54, 90, 14, 170, '#ffffff', 'none', 0))
    esf = clip('e', 'M178 224a40 40 0 1 0 80 0a40 40 0 1 0 -80 0', C(218, 224, 40, '#66636a', 'none', 0) + C(210, 216, 38, '#a09da0', 'none', 0) + C(204, 210, 28, '#d4d1cb', 'none', 0) + C(198, 206, 12, '#ffffff', 'none', 0))
    return valores + cil + P(CIL, 'none') + E(94, 112, 42, 13, '#d4d1cb') + esf + C(218, 224, 40) + P(CUBO_T, '#ffffff') + P(CUBO_F, '#a09da0') + P(CUBO_L, '#66636a')
def b4():
    sombras = (P('M96 248L168 262Q196 258 176 246L134 232Z', '#4a4850', 'none', 0) + E(248, 262, 36, 8, '#4a4850', 'none', 0) +
               P('M286 244H350L376 222L398 238L374 262H312Z', '#4a4850', 'none', 0))
    return R(2, 2, 396, 194, '#e4e0d8', 'none', 0) + R(2, 197, 396, 101, '#cdc8bf', 'none', 0) + sombras + b3()

OBRAS['2'] = dict(
    titulo='Tres cuerpos y una sola luz', capas=[b1, b2, b3, b4],
    que='Un bodegón de tres objetos que parezcan tener volumen.',
    consigna='Dibujá tres objetos simples iluminados desde un solo lado y dales volumen con valores.',
    desafio='Mantener una misma dirección de luz en tres formas distintas.',
    materiales=['Hoja de dibujo n.º 5', 'lápices HB, 2B y 6B', 'goma', 'tres objetos: un vaso o tarro, una pelota y una caja', 'una lámpara o una ventana'],
    pasos=[('La construcción', 'Ubicá tus objetos cerca de la luz. Dibujalos suave como cilindro, esfera y caja, con la línea de la mesa. Revisá que ninguno quede flotando.'),
           ('De dónde viene la luz', 'Mirá desde qué lado llega la luz y dibujá una flecha en una esquina. Marcá con una línea suave, en cada objeto, dónde empieza el lado oscuro.'),
           ('Los valores', 'Primero hacé al costado una escala de cinco valores, del blanco al casi negro. Aplicalos: en la caja cambian de golpe en cada cara; en la esfera y el cilindro, de a poco. Esfumá las uniones.'),
           ('Sombras proyectadas', 'Dibujá la sombra que cada objeto deja en la mesa, siempre hacia el lado contrario de la luz, más oscura donde toca el objeto. Dale un valor suave a la pared y la mesa.')],
    version='Elegí tus objetos y poné la luz del lado que quieras. Observá cómo son las sombras reales antes de pintarlas.',
    revisa=['La luz llega del mismo lado en los tres.', 'Se distinguen luz, medios tonos y sombra.', 'Las sombras proyectadas van al lado contrario.', 'Los objetos parecen apoyados y con volumen.'],
    detalle='¿Qué pasa con las sombras si cambiás la lámpara de lugar?')

# ---------- 2.3 Calle en perspectiva ----------
VX, VY = 226, 132
def fuga(x, y, t):
    return (x + (VX - x) * t, y + (VY - y) * t)
def c1():
    return L(0, VY, 400, VY) + C(VX, VY, 4, '#c4551f') + L(VX, VY, 70, 300) + L(VX, VY, 330, 300) + ayuda(L(VX, VY, 0, 20) + L(VX, VY, 400, 10)) + L(VX, VY, 0, 262) + L(VX, VY, 400, 266)
def frentes(x0, y_arr, y_ab, cortes, colores, nom):
    s = ''
    for i, (t1, t2) in enumerate(zip(cortes, cortes[1:])):
        alto = y_arr[i]
        a, b = fuga(x0, alto, t1), fuga(x0, alto, t2)
        c, d = fuga(x0, y_ab, t2), fuga(x0, y_ab, t1)
        s += poli([(round(p[0]), round(p[1])) for p in (a, b, c, d)], colores[i % len(colores)])
    return s
CORTES = [0, .26, .46, .62, .76]
def c2():
    return frentes(0, [28, 62, 14, 52], 262, CORTES, [PAPEL], 'i') + frentes(400, [54, 12, 66, 30], 266, CORTES, [PAPEL], 'd')
def c3():
    s = ''
    for x0, yb in ((0, 262), (400, 266)):
        for t1, t2 in zip(CORTES, CORTES[1:]):
            for h in (110, 168):
                for f in (.2, .6):
                    u = t1 + (t2 - t1) * f; v = t1 + (t2 - t1) * (f + .22)
                    s += poli([tuple(map(round, p)) for p in (fuga(x0, h, u), fuga(x0, h, v), fuga(x0, h + 34, v), fuga(x0, h + 34, u))], '#ffffff', w=1.2)
    return s
def poste(t, x=74):
    a, b = fuga(x, 292, t), fuga(x, 96, t)
    k = 1 - t
    return L(a[0], a[1], b[0], b[1], w=max(1.4, 4 * k)) + L(b[0], b[1], b[0] + 16 * k, b[1], w=max(1.2, 3 * k)) + poli([(round(b[0] + 10 * k), round(b[1])), (round(b[0] + 22 * k), round(b[1])), (round(b[0] + 19 * k), round(b[1] + 10 * k)), (round(b[0] + 13 * k), round(b[1] + 10 * k))], '#ffd45c', w=1)
def c4():
    return poste(.08) + poste(.42) + poste(.66) + ''.join(poli([tuple(map(round, p)) for p in (fuga(194, 300, t), fuga(214, 300, t), fuga(214, 300, t + .09), fuga(194, 300, t + .09))], '#d9d5cd', w=1) for t in (0, .22, .42, .6))
def c5():
    cielo = R(2, 2, 396, VY - 2, '#bcdceb', 'none', 0)
    suelo = R(2, VY, 396, 298 - VY, '#c9b89a', 'none', 0)
    calle = poli([(70, 300), (VX, VY), (330, 300)], '#6d6a72', 'none', 0)
    veredas = poli([(0, 262), (VX, VY), (70, 300), (0, 300)], '#c9b89a', 'none', 0) + poli([(400, 266), (VX, VY), (330, 300), (400, 300)], '#c9b89a', 'none', 0)
    return (cielo + suelo + calle + veredas + frentes(0, [28, 62, 14, 52], 262, CORTES, ['#d98c5f', '#8fae9a', '#e6c26a', '#a99bc4'], 'i') +
            frentes(400, [54, 12, 66, 30], 266, CORTES, ['#7f9fc0', '#cf7a74', '#b8ad8e', '#8fae9a'], 'd') + c3() + poli([(70, 300), (VX, VY), (150, 300)], '#55525b', 'none', 0) + c4())

OBRAS['3'] = dict(
    titulo='Una calle que se aleja', capas=[c1, c2, c3, c4, c5],
    que='Una calle dibujada en perspectiva con un punto de fuga.',
    consigna='Dibujá una calle con casas o edificios a los dos lados, que parezca alejarse hacia un punto de fuga.',
    desafio='Construir todo con un punto de fuga: ahora el tamaño y la dirección de cada línea se planifican.',
    materiales=['Hoja de dibujo n.º 5', 'regla', 'lápices HB y 2B', 'goma', 'lápices de colores o fibras'],
    pasos=[('Horizonte y punto de fuga', 'Con la regla, trazá la línea del horizonte y marcá un punto sobre ella, un poco corrido del centro. Desde ese punto sacá las líneas de la calle, las veredas y la altura de las construcciones.'),
           ('Los frentes', 'Cerrá cada construcción con líneas verticales rectas. Hacelas más angostas a medida que se acercan al punto de fuga. Cambiá las alturas para que no sean todas iguales.'),
           ('Puertas y ventanas', 'Sus lados de los costados son verticales; los de arriba y abajo apuntan al punto de fuga. Revisalo con la regla.'),
           ('Lo que se repite', 'Agregá postes, árboles o líneas de la calle. Cada uno que está más lejos es más chico y está más cerca del anterior. Borrá las guías que sobran.'),
           ('Terminación', 'Pintá con colores más intensos lo cercano y más suaves lo lejano. Sumá la sombra de un lado de la calle y repasá los contornos de adelante.')],
    version='Dibujá una calle de tu barrio o una inventada. Elegí dónde va el punto de fuga y qué hay en cada lado.',
    revisa=['Las verticales están derechas.', 'Las líneas de profundidad van al punto de fuga.', 'Lo que está lejos es más chico.', 'La calle tiene elementos propios.'],
    detalle='¿Cómo cambia la vista si movés el punto de fuga hacia un costado?')

# ---------- 2.4 Secuencia de movimiento ----------
POSES = [  # cabeza, cuello, cadera, [codo, mano] x2, [rodilla, pie] x2
    ((58, 128), (50, 142), (34, 178), [(30, 162), (12, 176)], [(40, 170), (24, 192)], [(68, 206), (48, 246)], [(58, 214), (30, 246)]),
    ((166, 92), (155, 107), (134, 150), [(176, 114), (190, 90)], [(132, 126), (116, 146)], [(166, 164), (154, 200)], [(118, 196), (104, 244)]),
    ((256, 76), (246, 92), (232, 136), [(272, 94), (288, 72)], [(220, 108), (204, 92)], [(270, 144), (288, 178)], [(208, 168), (184, 162)]),
    ((352, 122), (342, 137), (322, 178), [(364, 152), (386, 146)], [(356, 168), (380, 170)], [(356, 202), (346, 246)], [(340, 212), (316, 246)])]
def eje(p):
    cab, cue, cad = p[:3]
    s = L(*cab, *cue, w=2.4) + L(*cue, *cad, w=2.4)
    for br in p[3:5]: s += P(f'M{cue[0]} {cue[1]+4}L{br[0][0]} {br[0][1]}L{br[1][0]} {br[1][1]}', w=2.4)
    for pi in p[5:]: s += P(f'M{cad[0]} {cad[1]}L{pi[0][0]} {pi[0][1]}L{pi[1][0]} {pi[1][1]}', w=2.4)
    return s + C(*cab, 12, PAPEL) + ''.join(C(*q, 2.6, INK, w=1) for q in (cue, cad, p[3][0], p[4][0], p[5][0], p[6][0]))
def huesos(p):
    """Partes del cuerpo de atrás hacia adelante: (recorrido, grosor)."""
    cab, cue, cad, br1, br2, pi1, pi2 = p
    hombro = (cue[0], cue[1] + 5)
    def brazo(b):
        return [([hombro, b[0]], 10), ([b[0], b[1]], 7)]
    def pierna(g):
        return [([cad, g[0]], 15), ([g[0], g[1]], 11), ([g[1], (g[1][0] + 10, g[1][1] + 1)], 7)]
    return brazo(br2) + pierna(pi2) + [([cue, cad], 24)] + pierna(pi1) + brazo(br1)
def tramo(pts, ancho, col):
    return P('M' + 'L'.join(f'{x} {y}' for x, y in pts), 'none', col, ancho)
def cuerpo(p, col):
    s = ''.join(tramo(pts, a + 3, INK) + tramo(pts, a, col) for pts, a in huesos(p))
    return s + C(*p[0], 13, col, w=1.5)
def silueta(p, col):
    return ''.join(tramo(pts, a + 3, col) for pts, a in huesos(p)) + C(*p[0], 14, col, col)
def q1():
    return L(0, 250, 400, 250) + ''.join(R(4 + i * 100, 40, 92, 232) for i in range(4)) + ''.join(P(f'M{p[0][0]} {p[0][1]}Q{p[1][0]+8} {p[1][1]+12} {p[2][0]} {p[2][1]}', w=3) for p in POSES)
def q2():
    return ''.join(eje(p) for p in POSES)
def q3():
    return ''.join(cuerpo(p, '#e9d9c2') for p in POSES)
def q4():
    return ''.join(silueta(p, '#33415c') for p in POSES)
def q5():
    cols = ['#f4d9a0', '#efb878', '#e28f5c', '#c9604a']
    fondo = ''.join(R(2 + i * 99.5, 2, 99, 296, c, 'none', 0) for i, c in enumerate(cols))
    suelo = R(2, 250, 396, 48, '#5c4a4a', 'none', 0)
    vel = ''.join(L(x, y, x + 24, y, '#ffffff', 2.4) for x, y in ((76, 128), (72, 152), (168, 56), (176, 212), (180, 232)))
    sombras = ''.join(E(x, 256, a, 4, '#2e2528', 'none', 0) for x, a in ((46, 24), (116, 18), (234, 14), (336, 28)))
    return fondo + suelo + sombras + vel + q4() + T(200, 28, 'EL SALTO', 18)

OBRAS['4'] = dict(
    titulo='El salto en cuatro momentos', capas=[q1, q2, q3, q4, q5],
    que='Una lámina que muestre una acción en cuatro momentos, como cuadros de una película.',
    consigna='Dibujá a una persona haciendo una acción en cuatro momentos, a partir de bocetos rápidos.',
    desafio='Captar movimiento: ahora la forma cambia en cada dibujo y las cuatro imágenes tienen que conectarse.',
    materiales=['Hoja de dibujo n.º 5', 'hojas para bocetos', 'lápiz 2B y 4B', 'regla', 'fibras o lápices de colores', 'alguien que pose o fotos de una acción'],
    pasos=[('La línea de acción', 'Dividí la hoja en cuatro partes iguales y marcá el piso. Elegí una acción. En cada parte, con un solo trazo curvo, marcá la inclinación del cuerpo. Dedicale menos de un minuto a cada una.'),
           ('El esqueleto', 'Sobre cada trazo, ubicá la cabeza, el cuerpo, los brazos y las piernas con líneas y puntos en las articulaciones. Los largos no cambian de un cuadro a otro.'),
           ('El volumen', 'Cubrí cada línea con óvalos alargados: más anchos en el tronco y los muslos, más finos en antebrazos y pantorrillas.'),
           ('La silueta', 'Uní los óvalos con un contorno continuo y pintá cada figura. Mirá si la acción se entiende solo con la forma.'),
           ('La secuencia', 'Usá un fondo que cambie de a poco, sumá la sombra en el piso y líneas de movimiento donde va más rápido. Escribí un título.')],
    version='Elegí otra acción: patear, bailar, lanzar una pelota o levantarse de una silla. Hacé primero varios bocetos y elegí cuatro.',
    revisa=['La acción se entiende en orden.', 'La persona tiene las mismas proporciones.', 'Cada pose se apoya o se eleva de forma creíble.', 'El fondo acompaña sin tapar las figuras.', 'La acción es tuya y no la del ejemplo.'],
    detalle='¿En qué momento se nota más el movimiento y por qué?')
