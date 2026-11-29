from dibujo import *

OBRAS = {}

# ---------- 2.1 Planta en maceta ----------
MACETA = 'M158 208H242L230 276H170Z'
def hoja(x, y, dx, dy, a):
    px, py = x + dx, y + dy
    nx, ny = -dy, dx; n = math.hypot(nx, ny); nx, ny = nx / n * a, ny / n * a
    mx, my = x + dx * .5, y + dy * .5
    return f'M{x} {y}Q{mx+nx:.0f} {my+ny:.0f} {px} {py}Q{mx-nx:.0f} {my-ny:.0f} {x} {y}Z'
HOJAS = [(200, 196, -88, -62, 34), (200, 196, -52, -128, 30), (202, 196, 8, -158, 28), (202, 196, 68, -120, 32), (200, 196, 96, -48, 30), (200, 198, -38, -66, 24), (202, 198, 40, -62, 24)]
def a1():
    return L(60, 276, 340, 276) + E(200, 110, 112, 88) + P(MACETA) + R(150, 194, 100, 16)
def a2():
    return (guia('M200 20V290M88 110H312') + L(60, 276, 340, 276) + P(MACETA, PAPEL) + R(150, 194, 100, 16, PAPEL) +
            ''.join(P(f'M{x} {y}Q{x+dx*.4:.0f} {y+dy*.7:.0f} {x+dx} {y+dy}') for x, y, dx, dy, a in HOJAS))
def a3():
    return ''.join(P(hoja(*h), PAPEL) for h in HOJAS)
def a4():
    s = ''
    for i, (x, y, dx, dy, a) in enumerate(HOJAS):
        s += P(f'M{x} {y}Q{x+dx*.5:.0f} {y+dy*.52:.0f} {x+dx} {y+dy}', w=1.2)
        for t in (.3, .5, .7):
            s += L(x + dx * t, y + dy * t, x + dx * (t + .14) - dy * .09, y + dy * (t + .14) + dx * .09, w=.8) + L(x + dx * t, y + dy * t, x + dx * (t + .14) + dy * .09, y + dy * (t + .14) - dx * .09, w=.8)
        if i % 2: s += clip(f'h{i}', hoja(x, y, dx, dy, a), trama(x - 110, y - 170, x + 110, y + 10, 6, 40, w=.6))
    return s + R(150, 194, 100, 16, PAPEL) + clip('mc', MACETA, trama(200, 205, 250, 280, 5, 75)) + P(MACETA, 'none', w=2.4) + L(162, 226, 238, 226) + L(165, 240, 235, 240) + clip('ms', 'M236 276Q290 262 318 278Q282 292 222 282Z', trama(215, 255, 325, 295, 5, 20))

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
CIL = 'M70 112V232Q70 248 112 248Q154 248 154 232V112Z'
CUBO_F = 'M274 178H340V244H274Z'; CUBO_T = 'M274 178L300 156H366L340 178Z'; CUBO_L = 'M340 178L366 156V222L340 244Z'
def b1():
    return L(0, 196, 400, 196) + P(CIL, PAPEL) + E(112, 112, 42, 13, PAPEL) + P(CUBO_F, PAPEL) + P(CUBO_T, PAPEL) + P(CUBO_L, PAPEL) + C(214, 224, 40, PAPEL)
def b2():
    sol = C(36, 34, 13, '#ffd45c') + ''.join(L(36 + 18 * math.cos(a), 34 + 18 * math.sin(a), 36 + 28 * math.cos(a), 34 + 28 * math.sin(a), '#c4891a', 2) for a in [i * math.pi / 4 for i in range(8)])
    flecha = P('M62 52L118 86M118 86l-13 -2M118 86l-5 -12', s='#c4551f', w=2.5)
    return sol + flecha + guia('M214 188Q236 214 226 262M132 114V244')
def b3():
    valores = ''.join(R(228 + i * 32, 16, 30, 30, c, INK, 1) for i, c in enumerate(['#ffffff', '#d4d1cb', '#a09da0', '#66636a', '#2e2d34'])) + T(306, 62, 'escala de 5 valores', 11, b=False)
    cil = clip('c', CIL, R(60, 90, 100, 170, '#d4d1cb', 'none', 0) + R(118, 90, 18, 170, '#a09da0', 'none', 0) + R(136, 90, 22, 170, '#66636a', 'none', 0) + R(72, 90, 14, 170, '#ffffff', 'none', 0))
    esf = clip('e', 'M174 224a40 40 0 1 0 80 0a40 40 0 1 0 -80 0', C(214, 224, 40, '#66636a', 'none', 0) + C(206, 216, 38, '#a09da0', 'none', 0) + C(200, 210, 28, '#d4d1cb', 'none', 0) + C(194, 206, 12, '#ffffff', 'none', 0))
    return valores + cil + P(CIL, 'none') + E(112, 112, 42, 13, '#d4d1cb') + esf + C(214, 224, 40) + P(CUBO_T, '#ffffff') + P(CUBO_F, '#a09da0') + P(CUBO_L, '#66636a')
def b4():
    sombras = P('M154 232L206 244Q198 262 140 252Z', '#4a4850', 'none', 0) + E(258, 262, 40, 10, '#4a4850', 'none', 0, 12) + P('M340 244L366 222L398 240L368 264L300 252L274 244Z', '#4a4850', 'none', 0)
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
    return L(0, VY, 400, VY) + C(VX, VY, 4, '#c4551f') + L(VX, VY, 70, 300) + L(VX, VY, 330, 300) + L(VX, VY, 0, 20) + L(VX, VY, 400, 10) + L(VX, VY, 0, 262) + L(VX, VY, 400, 266)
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
def poste(t, x=96):
    a, b = fuga(x, 296, t), fuga(x, 60, t)
    return L(a[0], a[1], b[0], b[1], w=max(1.4, 5 * (1 - t))) + C(b[0], b[1], max(2, 7 * (1 - t)), '#ffd45c', w=1)
def c4():
    return poste(.08, 62) + poste(.42, 62) + poste(.66, 62) + ''.join(poli([tuple(map(round, p)) for p in (fuga(194, 300, t), fuga(214, 300, t), fuga(214, 300, t + .09), fuga(194, 300, t + .09))], '#d9d5cd', w=1) for t in (0, .22, .42, .6))
def c5():
    cielo = R(2, 2, 396, VY - 2, '#bcdceb', 'none', 0)
    calle = poli([(70, 300), (VX, VY), (330, 300)], '#6d6a72', 'none', 0)
    veredas = poli([(0, 262), (VX, VY), (70, 300), (0, 300)], '#c9b89a', 'none', 0) + poli([(400, 266), (VX, VY), (330, 300), (400, 300)], '#c9b89a', 'none', 0)
    return (cielo + calle + veredas + frentes(0, [28, 62, 14, 52], 262, CORTES, ['#d98c5f', '#8fae9a', '#e6c26a', '#a99bc4'], 'i') +
            frentes(400, [54, 12, 66, 30], 266, CORTES, ['#7f9fc0', '#cf7a74', '#b8ad8e', '#8fae9a'], 'd') + c3() + c4() + clip('cs', 'M70 300L226 132L168 300Z', trama(60, 130, 240, 300, 6, 20, '#2e2d34')))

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
    ((52, 112), (50, 126), (46, 176), [(34, 146), (46, 164)], [(64, 148), (76, 130)], [(36, 210), (32, 248)], [(66, 206), (60, 248)]),
    ((146, 100), (140, 114), (128, 164), [(112, 130), (106, 154)], [(162, 132), (176, 116)], [(108, 196), (84, 208)], [(160, 190), (158, 232)]),
    ((246, 88), (240, 102), (228, 150), [(208, 114), (194, 134)], [(264, 112), (280, 90)], [(202, 168), (176, 160)], [(264, 164), (290, 190)]),
    ((346, 116), (338, 128), (322, 174), [(316, 150), (298, 142)], [(360, 146), (378, 134)], [(300, 204), (286, 232)], [(358, 202), (360, 248)])]
def eje(p):
    cab, cue, cad = p[:3]
    s = L(*cab, *cue, w=2.4) + L(*cue, *cad, w=2.4)
    for br in p[3:5]: s += P(f'M{cue[0]} {cue[1]+4}L{br[0][0]} {br[0][1]}L{br[1][0]} {br[1][1]}', w=2.4)
    for pi in p[5:]: s += P(f'M{cad[0]} {cad[1]}L{pi[0][0]} {pi[0][1]}L{pi[1][0]} {pi[1][1]}', w=2.4)
    return s + C(*cab, 12, PAPEL) + ''.join(C(*q, 2.6, INK, w=1) for q in (cue, cad, p[3][0], p[4][0], p[5][0], p[6][0]))
def masa(x1, y1, x2, y2, a, col):
    g = math.degrees(math.atan2(y2 - y1, x2 - x1))
    return E(round((x1 + x2) / 2), round((y1 + y2) / 2), round(math.hypot(x2 - x1, y2 - y1) / 2 + 3), a, col, w=1.3, g=round(g))
def cuerpo(p, col):
    cab, cue, cad = p[:3]
    s = ''
    for br in p[3:5]: s += masa(cue[0], cue[1] + 4, *br[0], 6, col) + masa(*br[0], *br[1], 4.5, col)
    for pi in p[5:]: s += masa(*cad, *pi[0], 9, col) + masa(*pi[0], *pi[1], 6, col)
    return s + masa(*cue, *cad, 15, col) + C(*cab, 13, col, w=1.3)
def silueta(p, col):
    cab, cue, cad = p[:3]
    def trazo(d, w): return P(d, 'none', col, w)
    s = trazo(f'M{cue[0]} {cue[1]+3}L{cad[0]} {cad[1]}', 24)
    for br in p[3:5]: s += trazo(f'M{cue[0]} {cue[1]+5}L{br[0][0]} {br[0][1]}L{br[1][0]} {br[1][1]}', 10)
    for pi in p[5:]: s += trazo(f'M{cad[0]} {cad[1]}L{pi[0][0]} {pi[0][1]}L{pi[1][0]} {pi[1][1]}', 14)
    return s + C(*cab, 13, col, col)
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
    vel = ''.join(L(x, y, x + 24, y, '#ffffff', 2.4) for x, y in ((88, 140), (80, 164), (184, 118), (170, 144), (190, 196)))
    sombras = ''.join(E(x, 256, a, 4, '#2e2528', 'none', 0) for x, a in ((46, 22), (126, 16), (228, 12), (326, 22)))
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
