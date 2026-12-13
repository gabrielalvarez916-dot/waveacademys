# -*- coding: utf-8 -*-
# Producciones de Arte II (Avanzado, Año 2), misiones 1 y 2: obra terminada, un dibujo por paso y dificultad creciente.
import base64, hashlib, os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'arte'))
from dibujo import *

DESTINO = 'assets/producciones/arte-2'
ROJO, AZUL, VERDE, AMAR, VIOL = '#d8482f', '#2f6f8c', '#4f8a5b', '#e6b84a', '#6a3fa0'
def fondo(): return R(2, 2, 396, 296, PAPEL, 'none', 0)
def hoja(x=50, y=20, a=300, b=260): return R(x, y, a, b, '#fffdf7', INK, 2)
def nota(x, y, col=INK, hueca=False, cor=False):
    s = E(x, y, 9, 7, PAPEL if hueca else col, col, 2, -20) + L(x + 8, y - 2, x + 8, y - 34, col, 2)
    return s + (P(f'M{x+8} {y-34}q12 8 8 22', 'none', col, 2) if cor else '')

# 1.1 Afiche de capas
def a1(): return fondo() + hoja() + L(50, 80, 350, 80) + L(50, 145, 350, 145) + L(50, 210, 350, 210) + T(200, 55, 'TÍTULO', 18) + T(70, 100, 'voz', 12, a='start') + T(70, 165, 'fondo', 12, a='start') + T(70, 230, 'base', 12, a='start')
def a2(): return P('M80 125Q120 90 150 120T230 112T320 100', 'none', ROJO, 5) + C(318, 100, 7, ROJO)
def a3(): return ''.join(R(80 + i * 62, 172, 52, 26, '#bcd9e4', AZUL, 2, 6) for i in range(4)) + ''.join(C(92 + i * 34, 248, 10, AMAR) for i in range(8))
def a4(): return R(52, 22, 296, 56, VIOL, 'none', 0) + T(200, 57, 'DENTRO DE MI CANCIÓN', 17, PAPEL) + T(200, 272, 'seguí una capa por vez', 12, b=False) + P('M330 112q14 14 0 30M340 104q22 22 0 46', 'none', INK, 2)
# 1.2 Partitura de sonidos de casa
def b1(): return fondo() + L(40, 250, 372, 250, w=2.5) + L(40, 250, 40, 34, w=2.5) + T(30, 36, 'agudo', 10, a='start') + T(30, 266, 'grave', 10, a='start') + T(330, 270, 'tiempo →', 11)
def b2(): return ''.join(C(x, y, 7, INK) for x, y in ((80, 70), (130, 210), (180, 110), (230, 180), (285, 90), (340, 225)))
def b3(): return L(80, 70, 108, 70, INK, 4) + L(130, 210, 200, 210, INK, 12) + L(180, 110, 196, 110, INK, 8) + L(230, 180, 300, 180, INK, 3) + L(285, 90, 330, 90, INK, 10) + L(340, 225, 362, 225, INK, 5)
def b4(): return L(80, 70, 108, 70, AMAR, 4) + L(130, 210, 200, 210, AZUL, 12) + L(180, 110, 196, 110, ROJO, 8) + L(230, 180, 300, 180, VERDE, 3) + L(285, 90, 330, 90, VIOL, 10) + L(340, 225, 362, 225, ROJO, 5) + R(56, 276, 290, 20, '#fffdf7', INK, 1) + T(200, 290, 'un color por fuente · grosor = fuerza', 11, b=False) + T(200, 24, 'MI CASA SUENA ASÍ', 16)
# 1.3 Mapa en acordeón
def c1(): return fondo() + poli([(20, 70), (110, 50), (110, 230), (20, 250)]) + poli([(110, 50), (200, 70), (200, 250), (110, 230)]) + poli([(200, 70), (290, 50), (290, 230), (200, 250)]) + poli([(290, 50), (380, 70), (380, 250), (290, 230)])
def c2(): return T(65, 90, 'A', 26, VIOL) + T(155, 90, 'B', 26, ROJO) + T(245, 90, 'A', 26, VIOL) + T(335, 90, 'C', 26, VERDE)
def c3(): return ''.join(P(f'M{x} 150q12 -24 24 0t24 0', 'none', VIOL, 4) for x in (40, 222)) + ''.join(C(130 + i * 18, 148 + (i % 2) * 14, 5, ROJO) for i in range(4)) + L(308, 170, 362, 120, VERDE, 4)
def c4(): return ''.join(C(x, 196, 4, AZUL) for x in range(36, 372, 22)) + L(40, 214, 100, 214, AZUL, 6) + L(222, 214, 280, 214, AZUL, 6)
def c5(): return R(60, 258, 280, 36, '#fffdf7', INK, 1.5) + P('M74 276q8 -12 16 0t16 0', 'none', VIOL, 3) + T(130, 281, 'melodía', 11) + C(184, 276, 5, ROJO) + T(214, 281, 'golpe', 11) + L(260, 276, 290, 276, AZUL, 6) + T(316, 281, 'bajo', 11) + T(200, 34, 'MAPA EN ACORDEÓN', 16)
# 1.4 Ficha-afiche de una música
def d1(): return fondo() + hoja(30, 24, 340, 252) + R(46, 70, 150, 120) + L(216, 84, 352, 84) + L(216, 112, 352, 112) + L(216, 140, 352, 140) + L(216, 168, 352, 168) + T(200, 50, 'NOMBRE DE LA MÚSICA', 14)
def d2(): return T(284, 80, 'quién la hace', 11, AZUL) + T(284, 108, 'dónde suena', 11, AZUL) + T(284, 136, 'para qué', 11, AZUL) + T(284, 164, 'quién la contó', 11, AZUL)
def d3(): return ''.join(C(x, 128, 12, c) + P(f'M{x} 140v30M{x-12} 152h24M{x} 170l-10 16M{x} 170l10 16') for x, c in ((80, ROJO), (121, AMAR), (162, VERDE)))
def d4(): return R(46, 204, 308, 56, '#f1ead9', INK, 1.2) + T(56, 224, 'Se escucha:', 12, a='start') + P('M140 220q10 -12 20 0t20 0t20 0t20 0', 'none', VIOL, 3) + C(250, 220, 4, ROJO) + C(268, 220, 4, ROJO) + C(286, 220, 4, ROJO) + L(60, 244, 320, 244, '#999', 1)
def d5(): return R(32, 26, 336, 36, VERDE, 'none', 0) + T(200, 50, 'UNA MÚSICA Y SU PARA QUÉ', 15, PAPEL) + poli([(30, 276), (30, 236), (70, 276)], AMAR) + poli([(370, 26), (370, 66), (330, 26)], AMAR)
# 2.1 Cartel rítmico de cuatro compases
def e1(): return fondo() + hoja(16, 50, 368, 200) + ''.join(L(x, 90, x, 210, INK, 2.5) for x in (108, 200, 292)) + L(20, 180, 380, 180)
def e2(): return ''.join(T(34 + i * 92 + j * 22, 230, str(j + 1), 12) for i in range(4) for j in range(3))
def e3(): return nota(34, 178) + nota(56, 178) + nota(78, 178) + nota(128, 178, hueca=True) + nota(174, 178) + nota(214, 178, cor=True) + nota(232, 178, cor=True) + nota(254, 178) + nota(276, 178) + nota(312, 178, hueca=True) + nota(358, 178)
def e4(): return ''.join(T(34 + i * 92, 122, '>', 24, ROJO) for i in range(4))
def e5(): return T(200, 32, 'MI VALS EN CUATRO COMPASES', 16, VIOL) + T(36, 82, '3/4', 18, a='start') + R(120, 262, 160, 28, VIOL, 'none', 0, 8) + T(200, 281, 'palmas: fuerte · suave · suave', 11, PAPEL)
# 2.2 Rueda de ostinatos
def sec(r, i, col):
    a0, a1_ = math.radians(i * 45 - 90), math.radians((i + 1) * 45 - 90)
    r2 = r - 26
    return P(f'M{200+r*math.cos(a0):.1f} {150+r*math.sin(a0):.1f}A{r} {r} 0 0 1 {200+r*math.cos(a1_):.1f} {150+r*math.sin(a1_):.1f}L{200+r2*math.cos(a1_):.1f} {150+r2*math.sin(a1_):.1f}A{r2} {r2} 0 0 0 {200+r2*math.cos(a0):.1f} {150+r2*math.sin(a0):.1f}Z', col, INK, 1.2)
def f1(): return fondo() + ''.join(C(200, 150, r) for r in (130, 104, 78, 52)) + ''.join(L(200, 150, 200 + 130 * math.cos(math.radians(i * 45)), 150 + 130 * math.sin(math.radians(i * 45))) for i in range(8)) + ''.join(T(200 + 141 * math.cos(math.radians(i * 45 - 67.5)), 154 + 141 * math.sin(math.radians(i * 45 - 67.5)), str(i + 1), 11) for i in range(8))
def f2(): return ''.join(sec(130, i, ROJO) for i in (0, 4))
def f3(): return ''.join(sec(104, i, AZUL) for i in (2, 3, 6, 7))
def f4(): return ''.join(sec(78, i, VERDE) for i in (0, 2, 4, 6))
def f5(): return C(200, 150, 24, AMAR) + T(200, 154, 'girá', 11) + poli([(200, 2), (190, 16), (210, 16)], INK) + T(58, 280, 'rojo: palmas', 11, ROJO) + T(200, 296, 'azul: muslos', 11, AZUL) + T(342, 280, 'verde: pie', 11, VERDE)
# 2.3 Sonajero casero
def g1(): return fondo() + R(150, 80, 100, 150, '#dfeef3', INK, 2, 14) + E(200, 80, 50, 12, '#c7dde6') + R(280, 190, 70, 40, '#f2e3b3', r=6) + T(315, 215, 'arroz', 11) + C(70, 210, 6, AMAR) + C(84, 220, 6, AMAR) + C(64, 226, 6, AMAR) + T(74, 248, 'porotos', 11)
def g2(): return ''.join(E(165 + (i * 23) % 72, 210 - (i % 4) * 9, 5, 3, '#8a5a2b', '#8a5a2b', 1, i * 31) for i in range(22)) + T(200, 260, 'un tercio del frasco', 12, b=False)
def g3(): return R(142, 62, 116, 24, ROJO, INK, 2, 6) + R(142, 86, 116, 12, AMAR, INK, 1.5) + T(200, 44, 'tapa bien pegada', 11, b=False)
def g4(): return R(150, 112, 100, 82, '#f6f3ec', INK, 1.5) + P('M152 130l16 -14 16 14 16 -14 16 14 16 -14 16 14', 'none', VIOL, 4) + ''.join(C(165 + i * 23, 158, 7, c) for i, c in enumerate((ROJO, AZUL, VERDE, AMAR))) + P('M152 180q12 -10 24 0t24 0t24 0t24 0', 'none', AZUL, 3)
def g5(): return P('M112 100q-22 40 0 80M94 86q-34 54 0 108M288 100q22 40 0 80M306 86q34 54 0 108', 'none', ROJO, 3)
def g6(): return R(262, 20, 128, 54, '#fffdf7', INK, 1.5) + T(326, 38, 'mi patrón', 11) + ''.join(R(270 + i * 14, 48, 12, 16, INK if i in (0, 3, 4, 6) else PAPEL, INK, 1) for i in range(8)) + T(200, 288, 'sonajero terminado, con su tarjeta', 12, b=False)
# 2.4 Partitura en rollo
def h1(): return fondo() + E(34, 150, 14, 90, '#e9dcc0') + R(34, 60, 332, 180, '#fffdf7', INK, 2) + E(366, 150, 14, 90, '#e9dcc0')
def h2(): return ''.join(L(x, 70, x, 230, '#999', 1.2) for x in (117, 200, 283)) + ''.join(T(x, 84, n, 11) for x, n in ((76, '1'), (158, '2'), (242, '3'), (324, '4')))
def h3(): return C(62, 118, 13, ROJO) + C(96, 118, 5, ROJO) + P('M126 118q8 -16 16 0t16 0t16 0t16 0', 'none', AZUL, 4) + poli([(214, 128), (228, 100), (242, 128)], VERDE) + C(262, 118, 13, ROJO) + ''.join(C(298 + i * 17, 118, 5, ROJO) for i in range(4))
def h4(): return nota(62, 186) + nota(96, 186) + nota(140, 186, hueca=True) + nota(216, 186, cor=True) + nota(236, 186, cor=True) + nota(260, 186) + nota(324, 186, hueca=True)
def h5(): return R(60, 250, 280, 40, '#f1ead9', INK, 1.5) + C(78, 270, 9, ROJO) + T(112, 274, 'palma', 11) + P('M144 270q6 -12 12 0t12 0', 'none', AZUL, 3) + T(196, 274, 'sacudir', 11) + poli([(232, 278), (241, 262), (250, 278)], VERDE) + T(292, 274, 'raspar', 11)
def h6(): return T(200, 40, 'ROLLO DE MI PIEZA', 16, VIOL) + ''.join(P(f'M{x} 210q10 -8 20 0', 'none', AMAR, 4) for x in (58, 140, 224, 306)) + T(352, 66, 'probado ✓', 11, VERDE, a='end')

def paso(t, x): return (t, x)
OBRAS = {
 1: {
  '1': dict(titulo='Un afiche con las capas de una canción', capas=[a1, a2, a3, a4],
      que='Un afiche que muestra, en bandas de colores, todo lo que suena a la vez en una canción que elijas.',
      consigna='Elegí una canción, escuchala por capas y armá un afiche donde cada capa tenga su banda y su dibujo.',
      desafio='Separar tres capas que suenan juntas y darle a cada una un lugar propio en la hoja.',
      materiales=['Una hoja grande o cartulina', 'lápiz y regla', 'fibras o témperas de tres colores', 'una canción que puedas repetir'],
      pasos=[paso('Las bandas', 'Escuchá la canción entera una vez. Después dividí la hoja en un espacio para el título y tres bandas parejas, una por capa.'),
             paso('La voz', 'Escuchá siguiendo solo la voz o el instrumento principal y dibujá en la primera banda una línea que suba y baje como la melodía.'),
             paso('Fondo y base', 'En otra vuelta dibujá bloques para los acordes o el acompañamiento, y en la última banda un punto por cada golpe que se repite.'),
             paso('El título', 'Pintá el título con un color fuerte, repasá cada banda y sumá una frase que invite a escuchar siguiendo una capa por vez.')],
      version='Elegí la canción, los colores y la forma con la que representás cada capa.',
      revisa=['Hay tres bandas que se distinguen.', 'Cada banda muestra lo que suena en esa capa.', 'La línea de la voz sube y baja.', 'El título se lee de lejos.'],
      detalle='¿Qué capa te costó más seguir y qué hiciste para encontrarla?'),
  '2': dict(titulo='La partitura de los sonidos de tu casa', capas=[b1, b2, b3, b4],
      que='Una lámina donde seis sonidos de tu casa quedan dibujados según su altura, duración, fuerza y timbre.',
      consigna='Registrá seis sonidos reales de tu casa y convertilos en una lámina que otra persona pueda leer.',
      desafio='Representar cuatro parámetros al mismo tiempo en un solo dibujo, con una regla para cada uno.',
      materiales=['Una hoja', 'regla y lápiz', 'fibras de varios colores', 'cinco minutos en silencio para escuchar'],
      pasos=[paso('Los ejes', 'Trazá una línea vertical para la altura, de grave a agudo, y una horizontal para el tiempo que pasa mientras escuchás.'),
             paso('Ubicar', 'Escuchá en silencio y marcá un punto por cada sonido, más arriba cuanto más agudo y más a la derecha cuanto más tarde sonó.'),
             paso('Largo y grosor', 'Convertí cada punto en una línea: larga si el sonido duró mucho, y gruesa si llegó fuerte a donde estabas.'),
             paso('El color', 'Pintá con un color distinto cada fuente para mostrar su timbre, escribí la leyenda abajo y poné un título a tu lámina.')],
      version='Elegís qué seis sonidos registrar, en qué momento del día y qué color tiene cada fuente.',
      revisa=['Hay seis sonidos ubicados.', 'La altura y el tiempo se leen en los ejes.', 'El largo y el grosor cambian según el sonido.', 'La leyenda explica los colores.'],
      detalle='¿Qué dos sonidos se parecían en todo menos en el timbre?'),
  '3': dict(titulo='Un mapa de escucha en acordeón', capas=[c1, c2, c3, c4, c5],
      que='Un libro acordeón de cuatro caras que sigue una obra sección por sección, con su leyenda.',
      consigna='Elegí una obra instrumental de unos dos minutos y armá un acordeón con un panel por sección.',
      desafio='Reconocer qué secciones vuelven y dibujar dos capas a la vez respetando siempre los mismos signos.',
      materiales=['Una tira larga de cartulina o dos hojas pegadas', 'regla', 'fibras de tres colores', 'una obra instrumental'],
      pasos=[paso('El acordeón', 'Plegá la tira en cuatro partes iguales, en zigzag, y apoyala abierta para ver los cuatro paneles a la vez.'),
             paso('Las letras', 'Escuchá toda la obra y escribí arriba de cada panel una letra: repetí la misma cuando una sección vuelva a aparecer.'),
             paso('La melodía', 'Escuchá de nuevo y dibujá en el centro de cada panel la línea principal. Cuando una letra se repite, repetí el dibujo.'),
             paso('La segunda capa', 'En otra vuelta agregá debajo los golpes o las notas graves que acompañan, con un signo distinto del de la melodía.'),
             paso('La leyenda', 'Armá una leyenda con cada signo, ponele nombre al mapa y probalo siguiendo la obra con el dedo de principio a fin.')],
      version='Elegís la obra, los signos de tu leyenda y cómo decorás la tapa del acordeón.',
      revisa=['Cada panel tiene su letra.', 'Las secciones que vuelven se ven parecidas.', 'Hay dos capas distintas.', 'La leyenda alcanza para seguirlo.'],
      detalle='¿Dónde se te perdió el dedo al probarlo y qué cambiaste?'),
  '4': dict(titulo='Ficha afiche de una música y su para qué', capas=[d1, d2, d3, d4, d5],
      que='Un afiche que presenta una música que conozca alguien de tu familia o tu barrio, con su contexto y su sonido.',
      consigna='Preguntale a una persona adulta por una música que se use para algo especial y contala en un afiche.',
      desafio='Unir lo que te cuentan sobre el contexto con lo que vos escuchás, sin mezclar descripción y opinión.',
      materiales=['Una cartulina', 'fibras y lápices de color', 'cuaderno para anotar la charla', 'recortes o dibujos propios'],
      pasos=[paso('El armado', 'Dividí la cartulina en un espacio para el título, un recuadro grande para el dibujo y cuatro renglones para los datos.'),
             paso('La charla', 'Preguntá quién hace esa música, dónde suena, para qué se usa, y anotá también quién te lo contó y cómo lo supo.'),
             paso('La escena', 'Dibujá en el recuadro el momento en que esa música suena, con las personas y lo que están haciendo mientras tanto.'),
             paso('El sonido', 'Escuchala y describí abajo dos cosas concretas que suenan, como una voz que responde o un golpe que se repite.'),
             paso('La presentación', 'Destacá el título, sumá color en las esquinas y revisá que ninguna frase juzgue la música sin describirla.')],
      version='Elegís la música, la persona a la que preguntás y cómo dibujás la escena.',
      revisa=['Están los cuatro datos del contexto.', 'La escena muestra para qué se usa.', 'Hay dos descripciones del sonido.', 'No hay juicios sin fundamento.'],
      detalle='¿Qué entendiste de esa música después de saber para qué se usa?')},
 2: {
  '1': dict(titulo='Un cartel con tu vals de cuatro compases', capas=[e1, e2, e3, e4, e5],
      que='Un cartel con una pieza de cuatro compases en 3/4, escrita con figuras, para tocar con palmas.',
      consigna='Inventá cuatro compases de tres tiempos, escribilos en grande y tocalos para alguien.',
      desafio='Hacer que cada compás sume exactamente tres pulsos y que ninguno sea igual al anterior.',
      materiales=['Cartulina apaisada', 'regla', 'fibra negra y roja', 'tus manos para tocar'],
      pasos=[paso('Los casilleros', 'Trazá un renglón largo y tres barras verticales para que queden cuatro compases del mismo ancho.'),
             paso('Los pulsos', 'Escribí debajo de cada casillero los números uno, dos y tres, que van a guiar a quien toque tu cartel.'),
             paso('Las figuras', 'Poné negras, blancas y corcheas de manera que cada compás sume tres pulsos. Contá en voz alta antes de pasarlas en fibra.'),
             paso('Los acentos', 'Marcá con rojo el primer pulso de cada compás, que es donde las palmas tienen que sonar más fuerte.'),
             paso('El cartel', 'Escribí el compás al principio, ponele título y una indicación de cómo tocarlo. Probalo dos veces seguidas sin frenar.')],
      version='Elegís la combinación de figuras, la velocidad y el título de tu vals.',
      revisa=['Hay cuatro compases.', 'Cada uno suma tres pulsos.', 'El primer pulso está acentuado.', 'Se puede tocar sin parar.'],
      detalle='¿Qué compás tuviste que corregir y por qué?'),
  '2': dict(titulo='Una rueda giratoria de ostinatos', capas=[f1, f2, f3, f4, f5],
      que='Una rueda de cartón con tres anillos que giran, para combinar ostinatos de palmas, muslos y pie.',
      consigna='Construí una rueda de ocho tiempos con un ostinato por anillo y usala para dirigir a otras personas.',
      desafio='Diseñar tres patrones que se complementen y que sigan funcionando cuando un anillo gira.',
      materiales=['Cartón fino', 'compás o tres tapas de distinto tamaño', 'tijera', 'un broche mariposa o un palillo', 'fibras de tres colores'],
      pasos=[paso('Los anillos', 'Dibujá tres círculos de distinto tamaño, dividí cada uno en ocho partes iguales y numeralas en el borde de afuera.'),
             paso('Palmas', 'Pintá en el anillo grande los tiempos donde van las palmas. Empezá con pocos golpes, bien separados entre sí.'),
             paso('Muslos', 'Pintá en el anillo del medio un patrón que suene sobre todo en los tiempos que las palmas dejan libres.'),
             paso('El pie', 'Pintá en el anillo chico un patrón muy regular, que sirva de apoyo y deje oír a los otros dos.'),
             paso('Armar y girar', 'Recortá los círculos, unilos por el centro para que giren, marcá una flecha de inicio y probá dos combinaciones.')],
      version='Elegís los tres patrones, los colores y en qué orden entran.',
      revisa=['Cada anillo tiene ocho partes iguales.', 'Los tres patrones son distintos.', 'Los anillos giran.', 'La flecha indica dónde empieza.'],
      detalle='¿Cómo cambió lo que sonaba al girar un solo anillo?'),
  '3': dict(titulo='Tu sonajero casero con su patrón', capas=[g1, g2, g3, g4, g5, g6],
      que='Un instrumento de sacudir hecho por vos, probado, decorado y acompañado por una tarjeta con su patrón.',
      consigna='Construí un sonajero con un envase, elegí su relleno comparando sonidos y creá un patrón para tocarlo.',
      desafio='Comparar dos rellenos escuchando sus parámetros y decidir cuál sirve para el patrón que querés.',
      materiales=['Un envase de plástico con tapa', 'arroz, porotos o fideos secos', 'cinta fuerte', 'papel y fibras', 'una tarjeta'],
      pasos=[paso('Juntar todo', 'Lavá y secá el envase. Separá dos rellenos distintos para poder compararlos antes de decidir cuál va a quedar adentro.'),
             paso('Probar el relleno', 'Llená hasta un tercio con uno, sacudí y escuchá. Repetí con el otro y anotá cuál suena más agudo y más fuerte.'),
             paso('Cerrar bien', 'Dejá el relleno elegido, cerrá la tapa y rodeala con cinta fuerte para que no se abra cuando lo sacudas.'),
             paso('Decorar', 'Forrá el envase con papel y dibujá motivos que se repitan, como hace un patrón rítmico.'),
             paso('Controlar el gesto', 'Practicá golpes secos y sacudidas largas hasta lograr que cada uno suene distinto y empiece justo en el pulso.'),
             paso('La tarjeta', 'Inventá un patrón de ocho casilleros, pintá donde suena, pegá la tarjeta a mano y tocalo cuatro veces seguidas.')],
      version='Elegís el relleno, la decoración y el patrón de tu tarjeta.',
      revisa=['No pierde relleno al sacudirlo.', 'Comparaste dos sonidos antes de elegir.', 'La tarjeta tiene ocho casilleros.', 'El patrón se repite sin cambiar.'],
      detalle='¿Por qué elegiste ese relleno? Nombrá un parámetro del sonido.'),
  '4': dict(titulo='Una pieza escrita en rollo', capas=[h1, h2, h3, h4, h5, h6],
      que='Un rollo de papel con una pieza de percusión propia, escrita con figuras y signos inventados, probada por otra persona.',
      consigna='Componé cuatro compases con tres sonidos distintos y escribilos para que alguien los toque sin escucharte antes.',
      desafio='Combinar figuras tradicionales y grafía propia en una sola partitura que otra persona entienda sola.',
      materiales=['Una tira larga de papel', 'dos palitos o tubos de cartón', 'fibras', 'tres fuentes sonoras', 'una persona que la pruebe'],
      pasos=[paso('El rollo', 'Pegá cada extremo de la tira a un palito para poder enrollarla y avanzar mientras se toca la pieza.'),
             paso('Los compases', 'Marcá cuatro compases del mismo ancho, numeralos y decidí cuántos pulsos va a tener cada uno.'),
             paso('Los signos', 'Dibujá arriba un signo propio para cada sonido, ubicado justo en el pulso en el que tiene que sonar.'),
             paso('Las figuras', 'Escribí debajo las figuras que indican cuánto dura cada golpe y controlá que cada compás quede completo.'),
             paso('La leyenda', 'Agregá al pie qué significa cada signo y con qué objeto o parte del cuerpo se produce.'),
             paso('La prueba', 'Entregá el rollo sin explicar nada, escuchá lo que toca la otra persona, corregí lo que se entendió mal y poné el título.')],
      version='Elegís los tres sonidos, los signos y el orden de los cuatro compases.',
      revisa=['Hay cuatro compases completos.', 'Cada signo está en la leyenda.', 'Las figuras muestran las duraciones.', 'Otra persona lo tocó y corregiste algo.'],
      detalle='¿Qué parte se interpretó distinto de lo que pensabas y cómo la cambiaste?')}}

def PRODUCCIONES(M, m):
    os.makedirs(DESTINO, exist_ok=True)
    for k, o in OBRAS[m].items():
        assert len(o['capas']) == len(o['pasos']), (m, k)
        pasos = []
        for i, (t, x) in enumerate(o['pasos']):
            svg = base64.b64decode(lienzo(o['capas'], i + 1).split(',', 1)[1])
            nombre = f'm{m}-{k}-paso{i + 1}'
            open(f'{DESTINO}/{nombre}.svg', 'wb').write(svg)
            pasos.append({'titulo': t, 'texto': x, 'imagen': f'/{DESTINO}/{nombre}.svg?v={hashlib.sha256(svg).hexdigest()[:8]}'})
        M['niveles'][k]['carpeta'][2] = {'tipo': 'produccion', 'dificultad': (m - 1) * 4 + int(k), 'titulo': o['titulo'], 'que_vas_a_crear': o['que'], 'consigna': o['consigna'],
            'desafio': o['desafio'], 'materiales': o['materiales'], 'pasos': pasos, 'tu_version': o['version'], 'revisa': o['revisa'], 'detalle': o['detalle'],
            'ejemplo_alt': f'Ejemplo terminado: {o["titulo"]}', 'ejemplo_pie': 'Es un ejemplo para entender el proceso: tu obra lleva tus propias decisiones.'}
