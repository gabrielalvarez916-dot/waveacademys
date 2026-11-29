from dibujo import *

OBRAS = {}
BARRO, BARRO2, BARRO3 = '#c9855c', '#a8643f', '#e0a77f'

def mesa():
    return R(2, 236, 396, 62, '#d9cdb8', 'none', 0) + L(2, 236, 398, 236)

# ---------- 6.1 Cuenco modelado ----------
CUENCO = 'M104 130Q108 232 160 244H240Q292 232 296 130Z'
def a1():
    return L(2, 236, 398, 236) + C(200, 184, 54, PAPEL) + P('M60 96Q80 60 118 70') + P('M118 70l-14 -8M118 70l-10 11')
def a2():
    return mesa() + C(200, 182, 56, BARRO) + E(200, 150, 22, 11, BARRO2) + P('M250 20Q214 62 194 104Q182 132 188 148Q198 164 212 152Q220 138 216 120Q232 102 262 96L306 40Z', '#e9c09a') + P('M196 140q8 -8 17 -1', w=1.4) + P('M120 168q-20 14 -2 34M280 168q20 14 2 34', s='#7d93b5', w=3)
def a3():
    return R(2, 2, 396, 234, PAPEL, 'none', 0) + mesa() + P(CUENCO, BARRO) + E(200, 130, 96, 28, BARRO3) + E(200, 132, 74, 19, BARRO2)
def a4():
    return (R(158, 244, 84, 10, BARRO2, r=4) + E(200, 130, 96, 28, 'none', INK, 2.4) + guia('M92 130H318') + ''.join(E(x, y, 5, 9, BARRO3, BARRO2, 1, g=25) for x, y in ((130, 176), (140, 200), (270, 180))) +
            ayuda(R(318, 150, 20, 60, '#bfdcea') + T(328, 228, 'agua', 10, b=False)))
def a5():
    ramas = ''.join(P(f'M{x} 214Q{x+2} 186 {x} 162M{x} 200q-12 -4 -16 -16M{x} 190q12 -4 16 -16M{x} 176q-10 -4 -12 -14', s='#6f3a22', w=2.4) for x in (152, 200, 248))
    return P(CUENCO, BARRO) + R(158, 244, 84, 10, BARRO2, r=4) + E(200, 130, 96, 28, BARRO3) + E(200, 132, 74, 19, BARRO2) + ramas + clip('pu', CUENCO, puntos(112, 218, 288, 236, 70, None, '#6f3a22', 1.6, 2))
def a6():
    return (clip('cu6', CUENCO, R(96, 224, 210, 30, '#2f5f6f', 'none', 0) + ondas(100, 174, 300, 176, 10, '#f1ead9', 2.4, 20)) + E(200, 132, 74, 19, '#2f5f6f') + E(200, 130, 85, 23, 'none', '#f1ead9', 3) +
            P('M104 130Q108 232 160 244H240Q292 232 296 130', 'none', w=2.4) + R(158, 244, 84, 10, BARRO2, r=4) + T(200, 282, 'seco, pintado y firmado en la base', 11, b=False))
OBRAS['1'] = dict(
    titulo='Un cuenco modelado a mano', capas=[a1, a2, a3, a4, a5, a6],
    que='Un cuenco de verdad, modelado con tus manos, decorado y terminado.',
    consigna='Modelá un cuenco pequeño con técnica de pellizco y decoralo con relieve o incisiones.',
    desafio='Trabajar en volumen con material real: controlar el grosor, la forma desde todos los lados y el secado.',
    materiales=['Arcilla de secado al aire, cerámica en frío o masa de sal', 'un vasito con agua', 'palillo y cuchara', 'una tabla o plástico para apoyar', 'témpera o acrílico para el final'],
    pasos=[('La bola', 'Amasá el material hasta que no tenga grietas ni aire. Formá una bola que entre en tu mano, haciéndola girar sobre la palma.'),
           ('El hueco', 'Sostené la bola y hundí el pulgar en el centro, sin llegar al fondo. Dejá abajo un grosor parecido al de un dedo meñique.'),
           ('Las paredes', 'Pellizcá entre el pulgar y los otros dedos, girando de a poco. Subí desde abajo hacia el borde para que la pared quede pareja.'),
           ('Base y borde', 'Apoyá el cuenco para aplanar la base o sumale un anillo bien unido. Emparejá el borde mirando de arriba y de costado. Cerrá las grietas con el dedo apenas húmedo.'),
           ('Relieve e incisiones', 'Marcá un dibujo que rodee la pieza con un palillo, o pegá formas chicas raspando y humedeciendo las dos partes antes de unirlas.'),
           ('Secado y terminación', 'Dejá secar los días que indique tu material, lejos del sol fuerte. Después pintalo y firmá la base. No lo uses para comer ni para guardar agua.')],
    version='Elegí la forma (alto, ancho o con borde ondulado), el uso para objetos secos y tu decoración.',
    revisa=['Se sostiene parado y no se balancea.', 'La pared tiene un grosor parejo.', 'No quedaron grietas abiertas.', 'La decoración rodea o acompaña la forma.', 'Está bien seco antes de pintar.', 'La forma y la decoración son tuyas.'],
    detalle='¿Qué hiciste cuando apareció una grieta o la pared quedó despareja?')

# ---------- 6.2 Personaje ensamblado ----------
CART, TUBO, TAPA = '#c9a06c', '#a8896a', '#d8482f'
def robot(c):
    return (R(160, 120, 80, 88, c.get('c', PAPEL)) + R(170, 66, 60, 46, c.get('c', PAPEL)) + R(190, 110, 20, 12, c.get('t', PAPEL)) + R(172, 208, 20, 52, c.get('t', PAPEL)) + R(208, 208, 20, 52, c.get('t', PAPEL)) +
            R(158, 258, 40, 12, c.get('c', PAPEL), r=4) + R(202, 258, 40, 12, c.get('c', PAPEL), r=4) + P('M160 134L112 152L100 112L116 106L124 138L160 120Z', c.get('t', PAPEL)) + P('M240 134L290 176L276 188L240 160Z', c.get('t', PAPEL)))
def b1():
    return L(2, 270, 398, 270) + robot({}) + R(20, 30, 90, 70) + T(65, 60, 'idea:', 11, b=False) + T(65, 78, '“el que avisa”', 11, b=False)
def b2():
    return (R(2, 2, 396, 296, PAPEL, 'none', 0) + R(30, 60, 80, 88, CART) + R(140, 82, 60, 46, CART) + ''.join(R(230 + i * 30, 70, 20, 62, TUBO) for i in range(3)) + C(344, 100, 22, TAPA) + C(60, 220, 16, '#2f6f8c') + C(104, 220, 16, '#2f6f8c') +
            P('M150 232q40 -40 80 0t80 0', s='#6b6a72', w=4) + R(320, 200, 52, 40, CART, r=4) + T(200, 280, 'material limpio, separado por formas', 12, b=False))
def b3():
    solapas = ''.join(R(x, y, a, b, '#f2e3b3', INK, 1) for x, y, a, b in ((184, 105, 32, 8), (170, 204, 24, 8), (206, 204, 24, 8)))
    return R(2, 2, 396, 296, PAPEL, 'none', 0) + L(2, 270, 398, 270) + robot(dict(c=CART, t=TUBO))[:0] + R(160, 120, 80, 88, CART) + R(170, 66, 60, 46, CART) + R(190, 110, 20, 12, TUBO) + R(172, 208, 20, 52, TUBO) + R(208, 208, 20, 52, TUBO) + solapas
def b4():
    return R(158, 258, 40, 12, CART, r=4) + R(202, 258, 40, 12, CART, r=4) + guia('M200 40V280') + P('M160 134L112 152L100 112L116 106L124 138L160 120Z', TUBO) + P('M240 134L290 176L276 188L240 160Z', TUBO)
def b5():
    return (C(186, 86, 9, TAPA) + C(214, 86, 9, '#2f6f8c') + C(186, 86, 3, INK) + C(214, 86, 3, INK) + L(182, 102, 218, 102, w=3) + L(200, 66, 200, 46, w=3) + C(200, 42, 6, TAPA) +
            P('M96 120Q102 116 102 106Q103 94 110 94Q117 94 118 106Q118 116 124 120Z', '#e6c26a') + C(110, 124, 4, INK) + C(110, 91, 3, INK) + C(284, 182, 8, TUBO) + R(176, 136, 48, 36, '#f1ead9') + C(188, 154, 6, TAPA) + L(200, 148, 218, 148) + L(200, 160, 214, 160))
def b6():
    return (R(2, 271, 396, 27, '#8a6a4a', 'none', 0) + P('M78 96q-10 14 0 28M62 86q-18 24 0 48', s='#c4551f', w=3) + clip('rb', 'M161 178h78v29h-78Z', trama(158, 176, 242, 210, 9, 45, '#8a6538', 1.4)) + R(280, 232, 106, 30, '#fff') + T(333, 251, 'EL QUE AVISA', 12))

OBRAS['2'] = dict(
    titulo='Un personaje con material reciclado', capas=[b1, b2, b3, b4, b5, b6],
    que='Una escultura de un personaje armada con objetos reutilizados que transmita una idea.',
    consigna='Ensamblá con material reutilizado un personaje que se sostenga solo y comunique una idea con su postura y sus detalles.',
    desafio='Resolver uniones y equilibrio: la obra tiene que mantenerse firme y verse bien desde todos los lados.',
    materiales=['Cajas, tubos, tapas y envases limpios y secos', 'cinta de papel y pegamento fuerte', 'tijera', 'cordón o alambre blando', 'témpera o acrílico'],
    pasos=[('La idea y el boceto', 'Pensá qué querés transmitir y qué personaje lo haría. Dibujalo de frente y de costado, marcando por dónde se apoya.'),
           ('Elegir las piezas', 'Juntá materiales limpios y probá cuál sirve para cada parte por su forma. Descartá los que estén rotos, sucios o con filo.'),
           ('La estructura', 'Uní primero cuerpo, cabeza y piernas. Usá solapas, encastres o cinta antes del pegamento para probar. Para cortes difíciles pedí ayuda a un adulto.'),
           ('Equilibrio y brazos', 'Agregá pies anchos y los brazos en una posición que diga algo. Si se cae, mové el peso o agrandá la base. Giralo y miralo desde atrás.'),
           ('Rasgos y detalles', 'Usá tapas y objetos chicos para cara y accesorios que refuercen la idea. Cada agregado tiene que tener una razón.'),
           ('Terminación y presentación', 'Decidí qué material queda a la vista y qué se pinta. Revisá todas las uniones, ponelo sobre una base y escribí su nombre.')],
    version='Inventá tu personaje: un animal, un guardián, un músico o un ser imaginario, según tu idea y tus materiales.',
    revisa=['Se sostiene solo.', 'Las uniones aguantan un movimiento suave.', 'Está resuelto de frente, costado y atrás.', 'Se aprovecha la forma de los objetos.', 'La postura y los detalles comunican la idea.', 'No tiene partes filosas ni sucias.'],
    detalle='¿Qué unión te dio más trabajo y cómo la resolviste?')

# ---------- 6.3 Un objeto que cambia de sentido ----------
FRASCO = 'M136 96Q136 84 150 84H250Q264 84 264 96V232Q264 248 248 248H152Q136 248 136 232Z'
def tapa_f(c):
    return R(148, 58, 104, 26, c, r=5)
def c1():
    return L(2, 250, 398, 250) + P(FRASCO) + tapa_f(PAPEL) + R(160, 140, 80, 46) + T(200, 168, 'mermelada', 11, b=False)
def c2():
    def tarj(x, y, t1, t2):
        return R(x, y, 104, 62, '#fff', INK, 1.2) + T(x + 52, y + 27, t1, 12) + T(x + 52, y + 46, t2, 10, b=False)
    return (R(2, 2, 396, 296, PAPEL, 'none', 0) + L(2, 250, 398, 250) + P(FRASCO) + tapa_f(PAPEL) + tarj(14, 30, 'sirve para', 'guardar comida') + tarj(14, 112, 'se parece a', 'una vitrina') + tarj(282, 70, 'podría guardar', 'un lugar'))
def c3():
    bases = R(2, 2, 396, 296, PAPEL, 'none', 0) + mesa() + P(FRASCO, '#e7f1f2')
    boceto = ayuda(R(280, 40, 104, 96, '#fff', INK, 1.2) + R(318, 48, 28, 8, 'none', INK, 1) + R(307, 57, 50, 68, 'none', INK, 1, 6) + P('M311 114q21 -8 42 0', w=1) + poli([(315, 112), (315, 101), (322, 94), (329, 101), (329, 112)], w=1) + L(342, 112, 342, 94, w=1) + C(342, 88, 8, 'none', INK, 1) + C(321, 72, 4, 'none', INK, 1) + L(321, 60, 321, 68, w=1) + T(332, 152, 'boceto', 10, b=False))
    return bases + R(150, 58, 100, 20, '#b9b4aa', r=5) + boceto
def c4():
    return (E(200, 232, 58, 12, '#8a6a4a') + P('M142 232Q142 216 160 214Q200 204 240 214Q258 216 258 232Z', '#6f8f52') + C(151, 222, 6, '#8b898c') + C(237, 213, 6, '#8b898c'))
def c5():
    arbol = L(210, 212, 210, 164, '#6b4226', 4) + C(210, 154, 18, '#3d6b48') + C(198, 168, 10, '#4f7a58')
    casa = poli([(162, 212), (162, 188), (176, 174), (190, 188), (190, 212)], '#e6c26a') + R(171, 196, 10, 16, '#6b4226', w=1)
    return arbol + casa + C(226, 116, 11, '#f7efc9') + L(226, 84, 226, 105, w=1) + puntos(146, 94, 254, 168, 34, lambda x, y: 0 if math.hypot(x - 210, y - 154) < 24 or math.hypot(x - 226, y - 116) < 16 or (158 < x < 194 and y > 168) else 1, '#7fa3c8', 1.4, 7)
def c6():
    return (P(FRASCO, 'none', w=2.6) + P('M148 104V220', s='#ffffff', w=5) + tapa_f('#2f4a6b') + R(118, 248, 164, 18, '#6b4a32', r=3) + R(282, 196, 108, 44, '#fff') + T(336, 214, 'El patio de', 12) + T(336, 231, 'mi infancia', 12))

OBRAS['3'] = dict(
    titulo='Un objeto que cambia de sentido', capas=[c1, c2, c3, c4, c5, c6],
    que='Un objeto cotidiano transformado en una obra que haga pensar otra cosa.',
    consigna='Elegí un objeto de uso diario e intervenilo para darle un sentido nuevo.',
    desafio='Partir de un concepto: cada cambio tiene que empujar al objeto hacia el nuevo sentido.',
    materiales=['Un objeto en desuso que puedas intervenir (con permiso)', 'materiales chicos para sumar', 'pegamento y cinta', 'témpera o acrílico', 'cartulina para la ficha'],
    pasos=[('El objeto', 'Elegí un objeto que ya no se use y pedí permiso para intervenirlo. Evitá vidrio rajado, cosas eléctricas o con restos. Limpialo y dibujalo como está.'),
           ('El cambio de sentido', 'Escribí para qué sirve, a qué se parece y qué más podría significar. Elegí una idea nueva que quieras que otra persona descubra.'),
           ('Plan y preparación', 'Bocetá cómo va a quedar y qué conservás para que todavía se reconozca. Sacá la etiqueta, prepará la superficie y probá los materiales.'),
           ('La primera intervención', 'Hacé el cambio principal, el que más transforme el sentido. En el ejemplo se arma un suelo dentro del frasco.'),
           ('Los elementos que hablan', 'Sumá pocos elementos relacionados con tu idea. Ubicá el más importante donde primero se mire y sacá lo que sobre.'),
           ('La exhibición', 'Decidí sobre qué base se muestra, a qué altura y con qué luz. Escribí una ficha con el título, tu nombre y los materiales.')],
    version='Tu objeto puede ser un zapato, un reloj, una valija, una taza u otro. Tu idea y tus cambios tienen que ser propios.',
    revisa=['Todavía se reconoce el objeto original.', 'Su sentido cambió.', 'Cada elemento agregado ayuda a la idea.', 'Está firme y se puede exhibir.', 'La forma de mostrarlo está decidida.', 'El título abre ideas sin explicar todo.'],
    detalle='Mostralo sin explicar nada: ¿qué interpretó la otra persona?')

# ---------- 6.4 Casita desde un desarrollo plano ----------
def red(c):
    s = ''
    for i, x in enumerate((40, 112, 184, 256)):
        s += R(x, 128, 72, 80, c.get('p', PAPEL))
    s += R(40, 208, 72, 52, c.get('b', PAPEL)) + poli([(40, 128), (76, 92), (112, 128)], c.get('p', PAPEL)) + poli([(184, 128), (220, 92), (256, 128)], c.get('p', PAPEL))
    return s + R(112, 78, 72, 50, c.get('t', PAPEL)) + R(256, 78, 72, 50, c.get('t', PAPEL))
def solapas():
    return ''.join(P(d, '#f2e3b3', w=1.2) for d in ('M328 128L342 140V196L328 208Z', 'M112 208H184L176 220H120Z', 'M184 208H256L248 220H192Z', 'M256 208H328L320 220H264Z', 'M112 78L124 64H172L184 78Z', 'M256 78L268 64H316L328 78Z'))
def d1():
    return red({}) + T(200, 286, 'el molde: todas las caras en un plano', 12)
def d2():
    return (R(2, 2, 396, 296, PAPEL, 'none', 0) + red({}) + solapas() + L(40, 272, 112, 272, '#c4551f', 2) + T(76, 288, '7 cm', 11, b=False) + L(26, 128, 26, 208, '#c4551f', 2) + T(20, 114, '8 cm', 11, b=False))
def d3():
    ab = ''.join(R(x, y, a, b, '#ffd978') for x, y, a, b in ((64, 150, 24, 24), (142, 164, 22, 44), (208, 150, 24, 24), (280, 150, 24, 24)))
    return R(2, 2, 396, 296, PAPEL, 'none', 0) + red(dict(p='#e9dcc0', b='#c9b89a', t='#b5533d')) + solapas() + ab + ''.join(L(x, 130, x, 206, '#c4551f', 1) for x in (112, 184, 256))
def d4():
    deco = clip('tj', 'M112 78h72v50h-72Z', escamas_t(112, 78, 184, 128)) + clip('tj2', 'M256 78h72v50h-72Z', escamas_t(256, 78, 328, 128))
    return deco + ''.join(L(x - 12, 162, x + 12, 162) + L(x, 150, x, 174) for x in (76, 220, 292)) + C(158, 188, 2.5, INK) + ''.join(P(f'M{x} 208q6 -14 12 0q6 -18 12 0', '#5f8a55', w=1) for x in (46, 76, 190, 262, 292))
def escamas_t(x0, y0, x1, y1):
    d = ''
    for f, y in enumerate(range(y0, y1, 9)):
        for x in range(x0 - (f % 2) * 6, x1, 12):
            d += f'M{x} {y}q6 9 12 0'
    return f'<path d="{d}" fill="none" stroke="#6f2a1c" stroke-width="1.2"/>'
def d5():
    s = R(2, 2, 396, 296, PAPEL, 'none', 0) + mesa()
    s += poli([(116, 140), (200, 140), (200, 248), (116, 248)], '#e9dcc0') + poli([(200, 140), (270, 114), (270, 218), (200, 248)], '#cdbd9c') + poli([(116, 140), (158, 92), (200, 140)], '#e9dcc0')
    s += poli([(158, 92), (230, 68), (270, 114), (200, 140)], '#b5533d') + R(138, 168, 24, 24, '#ffd978') + R(160, 212, 22, 36, '#6b4226') + poli([(220, 162), (246, 153), (246, 180), (220, 189)], '#ffd978')
    return s
def d6():
    return (L(150, 168, 150, 192) + L(138, 180, 162, 180) + ''.join(L(a, b, c, d, '#6f2a1c', 1.2) for a, b, c, d in ((172, 87, 214, 134), (190, 81, 232, 128), (208, 75, 250, 122))) +
            R(86, 248, 214, 14, '#6f8f52', r=3) + L(92, 248, 92, 214, '#6b4226', 4) + C(92, 202, 17, '#3d6b48') + ''.join(P(f'M{x} 249q4 -15 11 -6q6 -13 13 0q7 -7 9 6Z', '#3d6b48', w=1.2) for x in (210, 262)))

OBRAS['4'] = dict(
    titulo='Una casa que nace de un plano', capas=[d1, d2, d3, d4, d5, d6],
    que='Una casa en tres dimensiones construida a partir de un molde plano diseñado por vos.',
    consigna='Diseñá el desarrollo plano de una casa con medidas y pestañas, decoralo, plegalo, armalo y ubicalo en su entorno.',
    desafio='Anticipar el volumen: medir y decorar en plano pensando dónde va a quedar cada cosa ya armada.',
    materiales=['Cartulina firme', 'regla, escuadra y lápiz', 'tijera y pegamento', 'un palito sin punta o birome sin tinta para marcar pliegues', 'fibras, témpera o papeles'],
    pasos=[('Las caras', 'Dibujá en fila cuatro paredes del mismo alto. Sumá la base, dos triángulos para los frentes del techo y dos rectángulos para la tapa. Primero hacé una prueba chica en papel.'),
           ('Medidas y pestañas', 'Pasá el molde a la cartulina con regla y escuadra. Los lados que se van a juntar tienen que medir lo mismo. Agregá pestañas de 1 cm y comprobá que cada unión tenga una.'),
           ('Color y aberturas', 'Pintá y dibujá las puertas y ventanas con el molde todavía plano. Pensá qué lado queda arriba. Marcá los pliegues presionando sobre la regla.'),
           ('Detalles en plano', 'Agregá tejas, marcos, plantas o carteles. Dejá secar y no pongas pegamento ni pintura gruesa sobre las pestañas.'),
           ('Recortar, plegar y pegar', 'Recortá por el contorno, plegá todo antes de pegar y uní de a una pestaña, sosteniendo unos segundos. Si algo no cierra, revisá las medidas.'),
           ('El entorno', 'Pegá la casa sobre una base y sumá pocos elementos que muestren dónde está. Revisá las uniones y firmá abajo.')],
    version='Diseñá tu casa, un local, una torre o un refugio, con tus medidas, tus aberturas y tu entorno.',
    revisa=['Los lados que se unen miden lo mismo.', 'Cierra sin deformarse.', 'Los dibujos quedaron derechos al armar.', 'Los pliegues están marcados y prolijos.', 'El entorno acompaña sin tapar.', 'El diseño es propio.'],
    detalle='¿Qué cambiarías del molde si tuvieras que armarla otra vez?')
