from dibujo import *

OBRAS = {}

# ---------- 1.1 Bodegón de observación ----------
TAZA = 'M92 128L100 228Q130 242 160 228L168 128Z'
def a1():
    return (L(20, 228, 380, 228, w=2) + P(TAZA, '#fff') + E(130, 128, 38, 10, '#fff') +
            P('M167 150q34 2 28 30t-36 26') + C(238, 196, 34, '#fff') + E(316, 208, 40, 22, '#fff', g=-12))
def a2():
    return (guia('M92 128H300M92 162H300M92 228H300M130 105V240M238 150V240') +
            E(130, 128, 30, 6, '#d8d4cc') + P('M172 160q20 2 17 17t-24 18'))
def a3():
    return (P('M238 163q2 -14 14 -20', w=3) + P('M247 150q14 -12 24 -2q-12 12 -24 2Z', '#77757a') +
            P('M282 213l-8 4M354 199l9 -4', w=3) + puntos(284, 192, 348, 228, 60, semilla=2, r=.8) +
            L(101, 190, 159, 190, w=2) + L(102, 200, 158, 200, w=2) + P('M104 138q3 40 8 76', s='#c8c6c1', w=5))
def a4():
    def sombra(n, cx, cy, rx):
        return clip(n, f'M{cx-rx} {cy}a{rx} 7 0 1 0 {2*rx} 0a{rx} 7 0 1 0 {-2*rx} 0Z', trama(cx - rx, cy - 8, cx + rx, cy + 8, 4, 30))
    return (R(2, 229, 396, 69, '#d9d5cd', 'none', 0) + L(20, 228, 380, 228, w=2) + sombra('s1', 180, 236, 28) + sombra('s2', 264, 236, 30) + sombra('s3', 348, 233, 30) +
            clip('v1', 'M146 139Q156 137 167 132L160 227Q153 232 144 235Z', trama(140, 125, 175, 245, 5, 75)) +
            clip('v2', 'M246 163a34 34 0 0 1 0 66q22 -32 0 -66Z', trama(238, 160, 280, 232, 5, 60)) + P('M92 128L100 228Q130 242 160 228L168 128', 'none', w=2.6) + C(238, 196, 34, 'none', w=2.6))
OBRAS['1'] = dict(
    titulo='Bodegón: una taza y dos frutas', capas=[a1, a2, a3, a4],
    que='Un dibujo de tres objetos reales apoyados sobre una mesa, hecho mirándolos.',
    consigna='Armá en tu mesa un grupo con una taza y dos frutas, y dibujalo mirándolo.',
    desafio='Mirar antes de dibujar: comparar el tamaño de tres objetos juntos.',
    materiales=['Hoja de dibujo n.º 5', 'lápices HB y 2B', 'goma', 'una taza y dos frutas'],
    pasos=[('Las formas generales', 'Apoyá los objetos delante tuyo y no los muevas. Marcá la línea de la mesa y, sin apretar, la forma simple de cada uno: un cilindro para la taza y óvalos o círculos para las frutas.'),
           ('Comparar tamaños', 'Usá el lápiz con el brazo estirado para medir. Trazá líneas suaves de control: hasta dónde llega cada fruta comparada con la taza. Corregí las medidas y la boca de la taza.'),
           ('Detalles que descubriste', 'Mirá de nuevo, de cerca. Agregá lo que no habías visto: el cabito, la hoja, las marcas de la cáscara, los dibujos o el brillo de la taza.'),
           ('Mesa y sombras', 'Oscurecé un poco la mesa. Hacé con rayas juntas la sombra que deja cada objeto y el lado de los objetos que recibe menos luz. Repasá los contornos que están adelante.')],
    version='Elegí tus tres objetos y ubicalos como quieras. Al menos dos tienen que superponerse o estar a distinta distancia.',
    revisa=['Los tamaños se parecen a los de tus objetos reales.', 'Todos los objetos están apoyados en la mesa.', 'Hay al menos tres detalles que salen de mirar.'],
    detalle='¿Qué medida tuviste que corregir al comparar?')

# ---------- 1.2 Paisaje en profundidad (muestra aprobada) ----------
FONDO = 'M0 190L70 112L118 150L196 70L268 148L322 116L400 182V300H0Z'
MEDIO = 'M0 205C60 172 118 176 176 205C240 236 300 168 400 186V300H0Z'
SUELO = 'M0 236C80 214 170 240 250 252C310 260 360 238 400 232V300H0Z'
RIO = 'M214 224C190 238 250 248 214 262C180 276 150 284 120 300H250C258 282 292 270 272 258C250 246 224 238 232 224Z'
def pinos():
    return ''.join(poli([(x, y - h), (x + h * .28, y), (x - h * .28, y)], INK) for x, y, h in ((44, 262, 92), (76, 268, 62), (352, 266, 80)))
def b1():
    return ''.join(P(d, PAPEL) for d in (FONDO, MEDIO, SUELO, RIO)) + pinos() + C(316, 60, 30)
def b2():
    return P(FONDO, '#c8c6c1') + P(MEDIO, '#8b898c') + P(SUELO, '#3c3b43') + P(RIO, PAPEL) + C(316, 60, 30, PAPEL) + pinos()
def b3():
    lomas = ''.join(P(f'M0 {205+k*9}C60 {172+k*9} 118 {176+k*9} 176 {205+k*9}C240 {236+k*9} 300 {168+k*9} 400 {186+k*9}', s=PAPEL, w=1.1) for k in range(1, 9))
    return clip('f', FONDO, trama(0, 60, 400, 240, 10, 55)) + P(MEDIO, '#8b898c') + clip('m', MEDIO, lomas) + P(SUELO, '#3c3b43') + P(RIO, PAPEL) + clip('r', RIO, ondas(130, 228, 290, 298, 7)) + pinos()
def b4():
    top = [(0, 190), (70, 112), (118, 150), (196, 70), (268, 148), (322, 116), (400, 182)]
    def peso(x, y):
        my = next(a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]) for a, b in zip(top, top[1:]) if a[0] <= x <= b[0])
        if y > my - 3 or math.hypot(x - 316, y - 60) < 38: return 0
        return max(0, 1 - y / 190) ** 1.6
    return puntos(2, 2, 398, 185, 750, peso) + C(316, 60, 30, ACC)

OBRAS['2'] = dict(
    titulo='Un paisaje en profundidad', capas=[b1, b2, b3, b4],
    que='Un paisaje donde se note qué está cerca y qué está lejos.',
    consigna='Creá un paisaje usando planos para dar profundidad, líneas para las texturas y puntos para el cielo.',
    desafio='Usar punto, línea y plano para que cada zona del paisaje cumpla una función distinta.',
    materiales=['Hoja de dibujo n.º 5', 'lápiz y goma', 'microfibra negra', 'grises y negro (fibras, lápices o témpera)', 'un color'],
    pasos=[('El dibujo', 'Con lápiz, suave, marcá tres franjas de paisaje: montañas al fondo, lomas en el medio y suelo adelante. Sumá un camino de agua que se ensanche al acercarse, el sol y algunos árboles.'),
           ('Planos', 'Pintá parejo: gris claro lo más lejano, gris medio el centro y oscuro lo cercano. Los árboles van en negro. Así se nota la profundidad.'),
           ('Líneas', 'Elegí una trama distinta para cada zona: diagonales en las montañas, curvas que sigan la forma de las lomas y onduladas en el agua.'),
           ('Puntos y color', 'Punteá el cielo con la microfibra: muchos puntos arriba y cada vez menos al bajar. Pintá solo el sol con un color.')],
    version='Elegí tu lugar: sierra, costa, campo o ciudad. Cambiá las formas, la ubicación del sol y el color.',
    revisa=['Se nota qué está cerca y qué está lejos.', 'Cada zona tiene su textura de líneas.', 'Los puntos van de juntos a separados.', 'Tu paisaje es distinto del ejemplo.'],
    detalle='¿Qué es lo que más ayuda a que se note la distancia en tu paisaje?')

# ---------- 1.3 Atardecer con siluetas (figura y fondo) ----------
TRONCO = 'M72 300L84 214Q86 190 66 170L40 150L48 146L84 166L86 120L96 122L96 172Q112 150 140 142L144 150Q112 166 104 194L108 300Z'
COPA = ('M40 160C18 162 8 136 28 124C16 102 36 82 56 90C56 64 88 52 104 68C122 56 150 72 144 92C168 94 178 122 160 134C176 152 154 172 136 160'
        'C126 174 104 168 100 156C90 170 70 170 64 156C58 168 46 168 40 160Z')
LOMA = 'M0 262Q110 232 220 258T400 250V300H0Z'
def ave(x, y, e=1):
    return P(f'M{x-18*e} {y}q{9*e} {-12*e} {18*e} 0q{9*e} {-12*e} {18*e} 0q{-9*e} {-5*e} {-18*e} {6*e}q{-9*e} {-11*e} {-18*e} {-6*e}Z', INK, w=1)
def figuras(relleno):
    return P(TRONCO, relleno) + P(COPA, relleno) + P(LOMA, relleno)
def c1():
    return figuras(PAPEL) + C(268, 190, 46) + ave(230, 80) + ave(290, 56, .8) + ave(330, 96, .6)
def c2():
    return ''.join(R(0, i * 50, 400, 51, col, 'none', 0) for i, col in enumerate(['#4b3a78', '#8a4a82', '#c25a6a', '#e2762f', '#f0a53c', '#f7c95c'])) + C(268, 190, 46, '#ffe9a8', 'none', 0)
def c3():
    return figuras(INK) + ave(230, 80) + ave(290, 56, .8) + ave(330, 96, .6)
def c4():
    huecos = ''.join(P(d, '#c25a6a', 'none', 0) for d in ('M48 118q8 -14 22 -10q-4 12 -22 10Z', 'M104 84q14 -6 22 6q-12 6 -22 -6Z', 'M128 124q14 -4 20 8q-14 8 -20 -8Z', 'M70 138q10 -10 20 -2q-8 12 -20 2Z'))
    ramas = P('M92 170Q70 130 44 112M92 150Q112 110 120 78M104 160Q130 140 156 130M90 160Q82 130 66 128', s=INK, w=3)
    hojas = ''.join(E(x, y, 7, 3, INK, 'none', 0, g) for x, y, g in ((24, 112, -30), (50, 80, -55), (88, 56, -15), (126, 58, 25), (158, 86, 45), (176, 130, 10), (150, 170, 40), (26, 160, 30)))
    casa = P('M296 276V246L318 228L340 246V274Z', INK) + R(310, 250, 15, 13, '#f7c95c', 'none', 0) + L(317, 250, 317, 263, INK, 1.5) + L(310, 256, 325, 256, INK, 1.5)
    return huecos + ramas + hojas + casa
OBRAS['3'] = dict(
    titulo='Atardecer en siluetas', capas=[c1, c2, c3, c4],
    que='Una escena de atardecer donde las figuras negras se recortan sobre un fondo de color.',
    consigna='Creá una escena en siluetas: que cada figura se reconozca solo por su forma.',
    desafio='Que la figura se entienda sin detalles interiores y usar los huecos para dibujar.',
    materiales=['Hoja de dibujo n.º 5', 'lápiz y goma', 'témpera, acuarela o lápices de colores', 'papel o fibra negra', 'tijera y pegamento si la hacés recortada'],
    pasos=[('Las figuras', 'Dibujá una figura grande adelante (un árbol, una persona o un poste), el suelo y algunas formas chicas, como aves. Hacé contornos claros y bien diferentes entre sí.'),
           ('El fondo', 'Pintá el cielo en franjas, de un color a otro, de arriba hacia abajo. Poné el sol en el lado contrario a la figura grande. Dejalo secar.'),
           ('Las siluetas', 'Pintá de negro las figuras, o recortalas en papel negro y pegalas. Sin detalles adentro: tiene que alcanzar el contorno para reconocerlas.'),
           ('Los huecos', 'Usá el espacio negativo: abrí huecos entre las hojas por donde se vea el cielo y sumá una forma chica con una ventana que deje pasar el color.')],
    version='Elegí otras figuras y otro lugar: una plaza, una terraza, la costa o tu barrio.',
    revisa=['Cada figura se reconoce solo por su contorno.', 'Las siluetas contrastan con el fondo.', 'Usaste huecos para sumar formas.'],
    detalle='¿Qué figura te costó que se reconociera y cómo cambiaste su contorno?')

# ---------- 1.4 Una imagen que cuenta algo ----------
def silla(f):
    patas_atras = R(190, 194, 8, 54, f) + R(252, 194, 8, 54, f)
    patas_frente = R(168, 218, 10, 48, f) + R(228, 218, 10, 48, f)
    respaldo = R(190, 110, 8, 84, f) + R(252, 110, 8, 84, f) + R(198, 120, 54, 13, f) + R(198, 148, 54, 13, f)
    asiento = poli([(168, 212), (190, 194), (260, 194), (238, 212)], f) + poli([(238, 212), (260, 194), (260, 200), (238, 220)], f) + R(168, 212, 70, 8, f)
    return patas_atras + patas_frente + asiento + respaldo
def mochila(f):
    return P('M96 276Q86 220 112 204Q140 192 150 222L154 276Z', f) + P('M112 206q6 -20 22 -6') + R(104, 240, 40, 26, f, r=6)
def d1():
    return L(0, 210, 400, 210) + R(256, 34, 108, 116, PAPEL) + L(310, 34, 310, 150) + L(256, 92, 364, 92) + silla(PAPEL) + mochila(PAPEL)
def d2():
    return (guia('M133 0V300M266 0V300M0 100H400M0 200H400') + poli([(258, 150), (362, 150), (300, 298), (110, 298)], 'none', '#c4551f', 1.6))
def d3():
    return (R(2, 2, 396, 208, '#4a5573', 'none', 0) + R(2, 210, 396, 88, '#35384a', 'none', 0) + R(256, 34, 108, 116, '#f7d27a') + L(310, 34, 310, 150) + L(256, 92, 364, 92) +
            poli([(258, 152), (362, 152), (306, 296), (116, 296)], '#c9a766', 'none', 0) + silla('#2a2230') + mochila('#c4452f'))
def d4():
    return (P('M300 262l34 -6l8 22l-34 8Z', '#f4efe2') + L(309, 267, 332, 263) + L(311, 274, 334, 270) + clip('sm', 'M96 276L60 296H150L154 276Z', trama(40, 260, 170, 298, 5, 20)) +
            R(14, 14, 168, 34, PAPEL) + T(98, 36, 'Salió apurado', 15))

OBRAS['4'] = dict(
    titulo='Una imagen que cuenta algo', capas=[d1, d2, d3, d4],
    que='Una escena sin personas que haga pensar qué pasó o qué está por pasar.',
    consigna='Creá una imagen que sugiera una historia usando objetos, un lugar, luz y color.',
    desafio='Pensar en quien mira: elegir qué objetos mostrar para que pueda interpretar.',
    materiales=['Hoja de dibujo n.º 5', 'lápiz y goma', 'lápices de colores, témpera o fibras'],
    pasos=[('Los objetos', 'Elegí un lugar y dos o tres objetos que den pistas de una historia. Dibujalos con formas simples. No pongas personas ni expliques nada con globos.'),
           ('La organización', 'Con líneas suaves, dividí la hoja en tercios. Decidí qué se tiene que ver primero y desde dónde entra la luz. La luz puede señalar el camino de la mirada.'),
           ('Color con intención', 'Usá colores apagados en casi todo, claros donde está la luz y un color fuerte en el objeto más importante de tu historia.'),
           ('La última pista y el título', 'Sumá una sola pista más, como un papel caído. Hacé las sombras y escribí un título corto que sugiera la historia sin contarla.')],
    version='Inventá tu historia: una espera, una despedida, una sorpresa o algo perdido. Cambiá el lugar y los objetos.',
    revisa=['Se nota qué objeto es el más importante.', 'La luz y el color ayudan al clima.', 'Las pistas permiten imaginar una historia.', 'El título no explica todo.'],
    detalle='Mostrale tu imagen a alguien y pedile que cuente qué pasó. ¿Qué vio?')
