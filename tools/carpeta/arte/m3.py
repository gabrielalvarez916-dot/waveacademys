from dibujo import *

OBRAS = {}
AMA, ROJ, AZU = '#f7d33c', '#d8402f', '#2f5fb0'

def muestras(cols, y=16, x=14, a=24):
    return ''.join(R(x + i * (a + 4), y, a, a, c, INK, 1) for i, c in enumerate(cols))

# ---------- 3.1 Paisaje con colores mezclados ----------
SIERRA = 'M0 170L80 96L150 148L240 78L330 150L400 112V300H0Z'
VALLE = 'M0 188Q100 150 200 184T400 170V300H0Z'
CAMPO = 'M0 232Q130 200 240 236T400 222V300H0Z'
CASA = 'M262 236V204L290 182L318 204V236Z'
def a1():
    return P(SIERRA, PAPEL) + P(VALLE, PAPEL) + P(CAMPO, PAPEL) + P(CASA, PAPEL) + C(96, 236, 26, PAPEL) + L(96, 262, 96, 282, w=4)
def a2():
    s = ''
    for i, (u, v, r) in enumerate(((AMA, AZU, '#4f9a4a'), (AMA, ROJ, '#ee8a2c'), (AZU, ROJ, '#74418f'))):
        y = 10 + i * 22
        s += C(22, y + 8, 8, u, INK, 1) + T(37, y + 13, '+', 13) + C(52, y + 8, 8, v, INK, 1) + T(68, y + 13, '=', 13) + C(86, y + 8, 8, r, INK, 1)
    return ayuda(s)
def a3():
    cielo = P('M2 74H398V113L330 150L240 78L150 148L80 96L2 169Z', '#cfe4f4', 'none', 0)
    return cielo + P('M0 170L80 96L150 148L240 78L330 150L400 112', 'none') + ayuda(muestras(['#2f5fb0', '#6f92cc', '#a9c0e2', '#cfe4f4'], 12, 250, 26) + T(308, 54, 'azul + blanco', 11, b=False))
def a4():
    return (R(2, 74, 396, 104, '#cfe4f4', 'none', 0) + P(SIERRA, '#8d86ad') + P(VALLE, '#8fbf86') + P(CAMPO, '#4f9a4a') + P(CASA, '#ee8a2c') +
            poli([(258, 206), (290, 180), (322, 206)], '#a4402f') + R(282, 214, 16, 22, '#74418f') + L(96, 262, 96, 282, '#6b4226', 6) + C(96, 236, 26, '#2f6e3a'))
def a5():
    return (R(2, 2, 396, 73, '#cfe4f4', 'none', 0) + clip('sp', SIERRA, trama(0, 60, 400, 180, 12, 65, '#6d6690', 1.6)) + P(VALLE, '#8fbf86') + clip('vv', VALLE, trama(0, 170, 400, 240, 11, 10, '#79ab70', 1.6)) + P(CAMPO, '#4f9a4a') +
            clip('cp', CAMPO, ondas(0, 240, 400, 298, 11, '#a9d160', 2.2, 22)) + P('M190 300Q250 264 278 237L298 237Q286 272 262 300Z', '#e8c98f', w=1.2) + P(CASA, '#ee8a2c') +
            poli([(258, 206), (290, 180), (322, 206)], '#a4402f') + R(282, 214, 16, 22, '#74418f') + L(96, 262, 96, 282, '#6b4226', 6) + C(96, 236, 26, '#2f6e3a') + C(86, 226, 13, '#5fa653', 'none', 0) + C(342, 100, 22, '#f7d33c', w=1.4))

OBRAS['1'] = dict(
    titulo='Un paisaje con tus propias mezclas', capas=[a1, a2, a3, a4, a5],
    que='Un paisaje pintado con colores que prepares vos.',
    consigna='Pintá un paisaje usando solo amarillo, rojo, azul y blanco, y las mezclas que hagas con ellos.',
    desafio='Preparar los colores: ya no alcanza con usarlos, hay que decidir proporciones y repetir una mezcla.',
    materiales=['Hoja gruesa n.º 5', 'témpera o acrílico amarillo, rojo, azul y blanco', 'pinceles', 'vaso con agua, trapo y una tapa para mezclar', 'lápiz'],
    pasos=[('El dibujo', 'Con lápiz suave dibujá un paisaje de formas grandes: cielo, fondo, plano del medio y suelo, con una o dos cosas protagonistas.'),
           ('Los secundarios', 'En un borde o en otra hoja, mezclá de a dos primarios para lograr verde, naranja y violeta. Probá poner más de uno o de otro y guardá las muestras que sirvan.'),
           ('Valores con blanco', 'Elegí un color y agregale blanco de a poco para lograr varios tonos. Usá los más claros en el cielo, de abajo hacia arriba cada vez más intenso o al revés.'),
           ('Pintar por planos', 'Pintá de atrás hacia adelante. Lo lejano va con colores más claros y apagados; lo cercano, más intensos. Prepará suficiente cantidad de cada mezcla.'),
           ('Variaciones y detalles', 'Cuando seque, sumá dentro de cada zona dos variaciones de su color para dar textura, y los últimos detalles.')],
    version='Elegí otro lugar y otro momento: un mediodía, una noche o un día nublado. Cambiá tus mezclas para lograrlo.',
    revisa=['No usaste colores que no hayas preparado.', 'Hay verdes, naranjas o violetas propios.', 'Usaste distintos tonos de un mismo color.', 'Lo cercano se diferencia de lo lejano.', 'El momento del día se entiende por el color.'],
    detalle='¿Qué mezcla te costó repetir y cómo la volviste a conseguir?')

# ---------- 3.2 Afiche con complementarios ----------
NAR, AZ2 = '#f08a24', '#1f4e8c'
def planta(col, hoja2):
    s = ''
    for x, y, g in ((158, 136, -42), (242, 130, 42), (172, 96, -18), (228, 92, 18), (200, 76, 0)):
        s += E(x, y, 17, 44, col, g=g)
    s += L(200, 190, 200, 96, hoja2, 3) + poli([(158, 188), (242, 188), (230, 234), (170, 234)], col)
    return f'<g transform="translate(36 41.8) scale(.82)">{s}</g>'
def b1():
    return R(40, 12, 320, 44) + planta(PAPEL, INK) + R(40, 246, 320, 42)
def b2():
    return (ayuda(muestras([NAR, AZ2], 96, 20, 30) + T(54, 142, 'par elegido', 11, b=False)) + guia('M200 8V292M40 66H360M40 238H360'))
def b3():
    lineas = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="17" ry="44" transform="rotate({g} {x} {y})" fill="none" stroke="#a9c3e4" stroke-width="1.6"/>' for x, y, g in ((158, 136, -42), (242, 130, 42), (172, 96, -18), (228, 92, 18), (200, 76, 0)))
    lineas += '<path d="M158 188H242L230 234H170Z" fill="none" stroke="#a9c3e4" stroke-width="1.6"/>'
    return R(2, 2, 396, 296, AZ2, 'none', 0) + ayuda(f'<g transform="translate(36 41.8) scale(.82)">{lineas}</g>' + R(40, 12, 320, 46, 'none', '#a9c3e4', 1.4) + R(40, 246, 320, 40, 'none', '#a9c3e4', 1.4))
def b4():
    return C(200, 152, 86, 'none', NAR, 2) + planta(NAR, AZ2)
def b5():
    return (R(40, 12, 320, 46, PAPEL, 'none', 0) + T(200, 45, 'FERIA DE PLANTAS', 25, AZ2) + R(40, 246, 320, 40, NAR, 'none', 0) + T(200, 264, 'Sábado · 10 a 17 h', 14, INK) +
            T(200, 280, 'Patio de la escuela · Entrada libre', 11, INK, False))

OBRAS['2'] = dict(
    titulo='Afiche con colores complementarios', capas=[b1, b2, b3, b4, b5],
    que='Un afiche para anunciar una actividad, que se lea de lejos.',
    consigna='Diseñá el afiche de un evento usando un par de colores complementarios.',
    desafio='Usar el contraste para comunicar: ahora el color tiene que hacer que el mensaje se lea.',
    materiales=['Hoja de dibujo n.º 5 o cartulina', 'lápiz y regla', 'témpera o fibras', 'papeles de colores si querés hacer collage'],
    pasos=[('La caja del afiche', 'Elegí un evento. Dividí la hoja en tres zonas: título arriba, una imagen grande en el centro y los datos abajo. Dibujá la imagen con una forma simple.'),
           ('El par de colores', 'Elegí un par de complementarios: azul y naranja, rojo y verde, o amarillo y violeta. Marcá el eje de la hoja para centrar y probá cuál conviene de fondo.'),
           ('El fondo', 'Pintá el fondo parejo con uno de los dos colores. Dejá sin pintar o tapá las zonas donde van el título y los datos.'),
           ('La imagen', 'Pintá la figura con el color complementario para que salte del fondo. Mantenela grande y sin muchos detalles chicos.'),
           ('Las letras', 'Trazá renglones con regla. Armá el título con letras grandes y parejas; los datos, más chicos. Probá a dos metros si se lee.')],
    version='Elegí un evento real o inventado de tu escuela o tu barrio, tu imagen y tu par de complementarios.',
    revisa=['El título se lee a dos metros.', 'La figura se destaca del fondo.', 'El par elegido es complementario.', 'Están el qué, el cuándo y el dónde.', 'La imagen se relaciona con el evento.'],
    detalle='¿Qué pasa si cambiás cuál de los dos colores va de fondo?')

# ---------- 3.3 Una habitación, una emoción ----------
def cuarto(pared, piso, mueble, tela, luz):
    s = poli([(2, 2), (112, 44), (112, 206), (2, 298)], pared) + poli([(112, 44), (398, 44), (398, 206), (112, 206)], pared) + poli([(2, 298), (112, 206), (398, 206), (398, 298)], piso)
    s += poli([(2, 2), (398, 2), (398, 44), (112, 44)], pared) + R(196, 66, 92, 76, luz) + L(242, 66, 242, 142) + L(196, 104, 288, 104)
    s += R(146, 226, 8, 14, mueble) + R(266, 226, 8, 14, mueble) + R(136, 194, 142, 34, mueble) + R(136, 166, 16, 62, mueble) + R(152, 184, 126, 20, tela) + R(156, 172, 36, 14, '#ffffff' if pared != PAPEL else PAPEL, r=5)
    s += R(316, 200, 46, 38, mueble) + L(316, 218, 362, 218) + C(339, 209, 2, INK) + P('M339 200V176', w=3) + poli([(324, 178), (354, 178), (347, 158), (331, 158)], luz)
    return s + poli([(28, 90), (80, 108), (80, 168), (28, 160)], tela)
def c1():
    return cuarto(PAPEL, PAPEL, PAPEL, PAPEL, PAPEL)
def c2():
    return (ayuda(muestras(['#2f4a6b', '#4f6f8f', '#8aa3b8', '#f2c46b'], 8, 132, 22) + T(186, 41, 'paleta: calma', 11, b=False)))
def c3():
    return cuarto('#4f6f8f', '#2f4a6b', '#2c3f55', '#8aa3b8', '#8aa3b8')
def c4():
    return (R(196, 66, 92, 76, '#f2c46b') + L(242, 66, 242, 142) + L(196, 104, 288, 104) + poli([(324, 178), (354, 178), (347, 158), (331, 158)], '#f2c46b') +
            poli([(196, 244), (288, 244), (262, 297), (148, 297)], '#6f86a0', 'none', 0) + C(339, 183, 5, '#fff1c2', 'none', 0))
def c5():
    tablas = ''.join(L(112 - (y - 206) * 1.2, y, 398, y, '#22344a', 1) for y in (254, 272, 286))
    alfombra = E(150, 268, 54, 12, '#8aa3b8', INK, 1.4)
    return (tablas + alfombra + E(207, 242, 74, 4, '#1c2a3c', 'none', 0) + E(339, 241, 28, 3, '#1c2a3c', 'none', 0) +
            C(264, 84, 10, '#fff1c2', 'none', 0) + L(156, 196, 276, 196, '#4f6f8f', 2) + R(14, 262, 76, 24, PAPEL) + T(52, 279, 'Calma', 15))
OBRAS['3'] = dict(
    titulo='Una habitación que se siente', capas=[c1, c2, c3, c4, c5],
    que='La pintura de una habitación que transmita una emoción con su color.',
    consigna='Elegí una emoción y pintá una habitación para que se note sin escribirla ni dibujar caras.',
    desafio='Decidir una paleta propia con intención y sostenerla en todo el espacio, con su luz.',
    materiales=['Hoja de dibujo n.º 5', 'lápiz y regla', 'témpera, acuarela o pasteles', 'hoja para probar colores'],
    pasos=[('El espacio', 'Dibujá una habitación simple: pared del fondo, una pared de costado, piso y tres o cuatro muebles u objetos. Que haya una ventana o una lámpara.'),
           ('La paleta', 'Escribí tu emoción en la hoja de pruebas. Elegí tres colores principales y uno de apoyo. Hacé las muestras juntas y cambiá la que no ayude.'),
           ('Las superficies grandes', 'Pintá paredes, piso y muebles con los colores principales. Cambiá un poco el tono en cada cara para que el espacio se entienda.'),
           ('La luz', 'Decidí de dónde entra la luz. Usá el color de apoyo en la fuente y en lo que ilumina. Poco color distinto llama mucho la atención.'),
           ('El clima final', 'Agregá las sombras y uno o dos objetos que refuercen la sensación. Sacá o apagá lo que la contradiga.')],
    version='Elegí otra emoción —alegría, enojo, nostalgia, miedo o entusiasmo— y armá tu habitación y tu paleta.',
    revisa=['Se usó la paleta elegida en toda la obra.', 'El espacio se entiende.', 'La luz sale de un lugar claro.', 'No hace falta una cara para sentir el clima.', 'Tu emoción y tu cuarto son propios.'],
    detalle='Preguntale a otra persona qué siente al mirarla. ¿Coincide con lo que buscaste?')

# ---------- 3.4 Tapa de cuaderno ----------
DOM, SEG, APO, ACE = '#17635f', '#4f9d94', '#bfe0d6', '#ef6a3a'
BALLENA = 'M70 172C96 108 214 96 268 150Q292 172 312 146Q322 126 348 122Q340 140 346 152Q366 150 378 158Q354 170 336 168Q310 216 236 222C160 232 90 214 70 172Z'
def d1():
    return R(86, 18, 228, 44, r=6) + P(BALLENA, PAPEL) + C(116, 170, 5) + ondas(2, 240, 398, 292, 18, '#555', 1.2, 36)
def d2():
    return (ayuda(muestras([DOM, SEG, APO, ACE], 8, 6, 17)) + guia('M133 0V300M266 0V300M0 100H400M0 200H400'))
def d3():
    boceto = f'<path d="{BALLENA}" fill="none" stroke="{APO}" stroke-width="1.6"/><rect x="86" y="18" width="228" height="44" rx="6" fill="none" stroke="{APO}" stroke-width="1.6"/>'
    return R(2, 2, 396, 296, DOM, 'none', 0) + ''.join(R(2, 236 + i * 21, 396, 22, c, 'none', 0) for i, c in enumerate([SEG, '#3d877f', '#2b746e'])) + ayuda(boceto)
def d4():
    return (P(BALLENA, APO) + clip('bz', BALLENA, P('M60 188Q180 176 300 196L300 240H60Z', SEG, 'none', 0) + ''.join(P(f'M{x} 190Q{x+16} 214 {x+40} 226', 'none', DOM, 1.5) for x in range(100, 240, 18))) +
            P(BALLENA, 'none', w=2.4) + C(116, 170, 5, INK) + P('M84 188q22 8 44 4'))
def d5():
    chorro = P('M150 128Q150 100 150 96M150 100Q138 76 116 84M150 100Q162 76 184 84M150 98Q148 78 150 72', 'none', APO, 4) + ''.join(E(x, y, 4, 7, ACE, 'none', 0, g) for x, y, g in ((110, 90, 40), (190, 90, -40), (150, 68, 0)))
    return (chorro + ondas(8, 246, 392, 290, 20, APO, 2, 40) + puntos(8, 70, 392, 230, 60, lambda x, y: 0 if 60 < x < 385 and 62 < y < 232 else 1, APO, 1.2, 8) +
            R(86, 18, 228, 44, PAPEL, 'none', 0, 6) + T(200, 49, 'BITÁCORA', 28, DOM) + C(106, 40, 6, ACE, 'none', 0) + C(294, 40, 6, ACE, 'none', 0))
OBRAS['4'] = dict(
    titulo='La tapa de tu cuaderno', capas=[d1, d2, d3, d4, d5],
    que='El diseño de una tapa para tu cuaderno o carpeta, lista para usar.',
    consigna='Diseñá y pintá una tapa con un color dominante, colores que acompañen y un acento.',
    desafio='Controlar cuánto aparece cada color: la cantidad también es una decisión.',
    materiales=['Cartulina del tamaño de tu cuaderno', 'lápiz y regla', 'témpera, fibras o papeles de colores', 'pegamento'],
    pasos=[('Imagen y título', 'Medí tu cuaderno y marcá el rectángulo. Elegí una imagen protagonista que te represente. Dejá una zona clara para el título.'),
           ('Plan de color', 'Elegí un color dominante, uno o dos parecidos que acompañen y un acento que contraste. Probalos juntos. Marcá tercios para ubicar la imagen.'),
           ('El dominante', 'Cubrí la mayor parte del fondo con el color dominante y sus variaciones. Tiene que ocupar más que todos los demás juntos.'),
           ('La figura', 'Trabajá la imagen protagonista con los colores que acompañan, más claros u oscuros para separarla. Sumá una textura en una zona.'),
           ('Acento y título', 'Poné el color de acento en muy pocos lugares. Armá el título con letras parejas y revisá el conjunto antes de pegarla o forrarla.')],
    version='Elegí tu imagen, tu título y tu paleta. Pensá qué querés que digan de vos.',
    revisa=['Se reconoce el color dominante.', 'El acento ocupa poco y llama la atención.', 'El título se lee.', 'La figura se separa del fondo.', 'La tapa tiene las medidas de tu cuaderno.'],
    detalle='¿Qué pasaría si el color de acento ocupara la mitad de la tapa?')
