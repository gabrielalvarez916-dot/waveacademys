# -*- coding: utf-8 -*-
# Producciones de Arte II (Avanzado, Año 2), misiones 3 y 4: obra terminada, un dibujo por paso y dificultad creciente.
import base64, hashlib, os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'arte'))
from dibujo import *

DESTINO = 'assets/producciones/arte-2'
ROJO, AZUL, VERDE, AMAR, VIOL = '#d8482f', '#2f6f8c', '#4f8a5b', '#e6b84a', '#6a3fa0'
def fondo(): return R(2, 2, 396, 296, PAPEL, 'none', 0)
def hoja(x=20, y=20, a=360, b=260): return R(x, y, a, b, '#fffdf7', INK, 2)
def banda(t, col): return R(20, 20, 360, 34, col, 'none', 0) + T(200, 43, t, 15, PAPEL)
def nota(x, y, col=INK, hueca=False): return E(x, y, 9, 7, PAPEL if hueca else col, col, 2, -20) + L(x + 8, y - 2, x + 8, y - 34, col, 2)
def cara(x, y, col, abre=5): return C(x, y, 20, col) + C(x - 7, y - 6, 2, INK) + C(x + 7, y - 6, 2, INK) + E(x, y + 8, 5, abre, INK)
def lin(y, x1=40, x2=360, col='#999'): return L(x1, y, x2, y, col, 1.2)
def teclas(y=170, alto=80): return ''.join(R(44 + i * 39, y, 39, alto, '#fffdf7', INK, 1.5) for i in range(8)) + ''.join(R(72 + i * 39, y, 22, alto * .6, INK, INK, 1) for i in (0, 1, 3, 4, 5))
def nombres(y): return ''.join(T(63 + i * 39, y, n, 10) for i, n in enumerate(('do', 're', 'mi', 'fa', 'sol', 'la', 'si', 'do')))

# 3.1 Tarjetero de calentamiento
def a1(): return fondo() + hoja() + L(140, 20, 140, 280) + L(260, 20, 260, 280)
def a2(): return T(80, 44, '1 · cuerpo', 12) + C(80, 90, 16, AMAR) + L(80, 106, 80, 170, INK, 3) + L(80, 120, 52, 150, INK, 3) + L(80, 120, 108, 150, INK, 3) + L(80, 170, 60, 210, INK, 3) + L(80, 170, 100, 210, INK, 3)
def a3(): return T(200, 44, '2 · aire', 12) + cara(200, 100, '#f2c9a0', 3) + P('M206 110q20 0 36 0t28 0', 'none', AZUL, 3) + T(200, 170, 'ssss…', 16, AZUL)
def a4(): return T(320, 44, '3 · boca', 12) + cara(292, 100, '#f2c9a0', 11) + cara(348, 100, '#f2c9a0', 4) + T(292, 145, 'A', 18, ROJO) + T(348, 145, 'U', 18, ROJO)
def a5(): return nota(52, 250, VERDE) + nota(84, 242, VERDE) + nota(116, 234, VERDE) + T(200, 250, '4 segundos · 4 veces', 11) + nota(300, 234, VERDE) + nota(332, 242, VERDE)
def a6(): return R(20, 262, 360, 18, VIOL, 'none', 0) + T(200, 275, 'MI RUTINA DE VOZ · antes de cantar', 11, PAPEL) + C(370, 30, 6, VERDE)
# 3.2 Plano del canon
def b1(): return fondo() + banda('', VIOL) + ''.join(lin(y) for y in (100, 160, 220))
def b2(): return T(200, 43, 'PLANO DE NUESTRO CANON', 15, PAPEL) + ''.join(T(30, y, f'G{i}', 12, a='start') for i, y in ((1, 90), (2, 150), (3, 210)))
def b3(): return ''.join(R(70 + i * 46, 76, 42, 20, c, INK, 1.2) for i, c in enumerate((ROJO, AMAR, VERDE, AZUL)))
def b4(): return ''.join(R(116 + i * 46, 136, 42, 20, c, INK, 1.2) for i, c in enumerate((ROJO, AMAR, VERDE, AZUL)))
def b5(): return ''.join(R(162 + i * 46, 196, 42, 20, c, INK, 1.2) for i, c in enumerate((ROJO, AMAR, VERDE, AZUL)))
def b6(): return poli([(70, 62), (62, 74), (78, 74)], INK) + poli([(116, 122), (108, 134), (124, 134)], INK) + poli([(162, 182), (154, 194), (170, 194)], INK) + L(346, 68, 346, 232, ROJO, 3) + T(346, 250, 'corte', 12, ROJO) + T(200, 272, 'mano abierta: entrar · puño: cortar', 11, b=False)
# 3.3 Guion de canción acompañada
def c1(): return fondo() + hoja() + L(110, 20, 110, 280) + ''.join(L(20, y, 380, y, INK, 1) for y in (70, 140, 210))
def c2(): return T(65, 108, 'intro', 13, VIOL) + T(65, 178, 'estrofa', 13, AZUL) + T(65, 248, 'estribillo', 13, ROJO) + T(65, 50, 'parte', 11)
def c3(): return T(245, 50, 'qué suena en cada parte', 12) + ''.join(R(130 + i * 34, 92, 26, 26, AMAR, INK, 1.2) for i in range(4))
def c4(): return P('M130 170q20 -24 40 0t40 0t40 0t40 0', 'none', AZUL, 4) + ''.join(C(294 + i * 14, 170, 5, INK) for i in range(4))
def c5(): return P('M130 238q14 -30 28 0t28 0t28 0t28 0t28 0', 'none', ROJO, 5) + ''.join(R(292 + i * 20, 226, 14, 26, AMAR, INK, 1.2) for i in range(4))
def c6(): return ''.join(T(366, y, v, 14, VERDE) for y, v in ((108, 'p'), (178, 'mp'), (248, 'f'))) + T(200, 296, 'guion probado con el grupo', 11, VERDE)
# 3.4 Partitura de colores a dos voces
def d1(): return fondo() + hoja() + ''.join(L(x, 70, x, 250, '#999', 1.2) for x in (110, 190, 270))
def d2(): return ''.join(T(30, y, n, 10, a='start') for y, n in ((90, 'sol'), (130, 'mi'), (170, 'do')))
def d3(): return ''.join(R(62 + i * 40, y, 34, 14, AZUL, INK, 1) for i, y in enumerate((160, 140, 120, 140, 160, 120, 140, 160)) if i < 8 and 62 + i * 40 < 350)
def d4(): return ''.join(R(62 + i * 40, y - 56, 34, 14, ROJO, INK, 1) for i, y in enumerate((160, 140, 120, 140, 160, 120, 140, 160)) if 62 + i * 40 < 350)
def d5(): return T(190, 205, 'res-pi-rar: V', 11) + T(108, 60, 'V', 16, VERDE) + T(268, 60, 'V', 16, VERDE)
def d6(): return T(200, 40, 'DOS VOCES, DOS COLORES', 15, VIOL) + R(60, 240, 16, 12, ROJO) + T(116, 251, 'voz aguda', 11) + R(220, 240, 16, 12, AZUL) + T(276, 251, 'voz grave', 11) + T(200, 272, 'ensayada ✓', 12, VERDE)
# 4.1 Xilofón de botellas
def e1(): return fondo() + L(20, 250, 380, 250, INK, 3) + ''.join(P(f'M{36+i*44} 250V150q0 -14 8 -20v-34h14v34q8 6 8 20v100z', '#e8f1f4', INK, 2) for i in range(8))
def e2(): return ''.join(R(38 + i * 44, 248 - h, 26, h, '#7fb7cc', 'none', 0) for i, h in enumerate((86, 76, 66, 61, 50, 40, 30, 25)))
def e3(): return ''.join(T(51 + i * 44, 270, n, 12) for i, n in enumerate(('do', 're', 'mi', 'fa', 'sol', 'la', 'si', 'do')))
def e4(): return L(300, 30, 350, 92, '#8a5a2b', 7) + C(354, 98, 10, ROJO)
def e5(): return ''.join(T(x, 290, t, 10, ROJO) for x, t in ((73, 'tono'), (161, 'semitono'))) + P('M51 80q22 -20 44 0', 'none', VERDE, 2) + T(73, 62, 'T', 12, VERDE) + P('M139 80q22 -20 44 0', 'none', ROJO, 2) + T(161, 62, 'st', 12, ROJO)
def e6(): return R(120, 12, 160, 30, VIOL, 'none', 0, 6) + T(200, 32, 'MI ESCALA DE AGUA', 13, PAPEL)
# 4.2 Melodía propia dibujada
def f1(): return fondo() + hoja() + ''.join(lin(y, 60, 360) for y in (100, 128, 156, 184, 212))
def f2(): return ''.join(T(40, y, n, 11) for y, n in ((216, 'do'), (188, 're'), (160, 'mi'), (132, 'fa'), (104, 'sol')))
def f3(): return ''.join(C(x, y, 9, AZUL) for x, y in ((80, 212), (110, 184), (140, 156), (170, 184)))
def f4(): return ''.join(C(x, y, 9, AZUL) for x, y in ((220, 212), (250, 184), (280, 156), (310, 100)))
def f5(): return C(340, 212, 11, ROJO) + P('M80 212L110 184L140 156L170 184', 'none', AZUL, 2) + P('M220 212L250 184L280 156L310 100L340 212', 'none', AZUL, 2) + L(195, 70, 195, 240, INK, 1.5)
def f6(): return T(200, 48, 'MI MELODÍA', 18, VIOL) + T(125, 258, 'idea', 12) + T(280, 258, 'idea con otro final', 12) + T(340, 236, 'reposo', 10, ROJO)
# 4.3 Teclado de cartón con acordes
def g1(): return fondo() + R(36, 150, 328, 120, '#d9b98a', INK, 2, 6)
def g2(): return teclas(170, 80)
def g3(): return nombres(244)
def g4(): return ''.join(C(63 + i * 39, 222, 9, ROJO) for i in (0, 2, 4))
def g5(): return ''.join(C(63 + i * 39, 208, 9, AZUL) for i in (3, 5, 7)) + ''.join(C(63 + i * 39, 194, 9, VERDE) for i in (4, 6, 1))
def g6(): return R(60, 24, 280, 100, '#fffdf7', INK, 1.5) + T(200, 46, 'vuelta para tocar', 13) + ''.join(R(76 + i * 64, 60, 56, 40, c, INK, 1.5) + T(104 + i * 64, 85, n, 14, PAPEL) for i, (n, c) in enumerate((('Do', ROJO), ('Fa', AZUL), ('Sol', VERDE), ('Do', ROJO))))
# 4.4 Partitura de canción con acompañamiento
def h1(): return fondo() + hoja() + ''.join(L(x, 70, x, 260, INK, 1.5) for x in (110, 200, 290))
def h2(): return ''.join(T(x, 90, n, 16, c) for x, n, c in ((65, 'Do', ROJO), (155, 'Fa', AZUL), (245, 'Sol', VERDE), (335, 'Do', ROJO)))
def h3(): return ''.join(nota(x, y) for x, y in ((45, 150), (75, 140), (130, 130), (175, 150), (220, 135), (265, 125), (335, 150)))
def h4(): return ''.join(R(32 + i * 90 + j * 24, 190, 18, 18, INK if j == 0 else PAPEL, INK, 1.5) for i in range(4) for j in range(3))
def h5(): return ''.join(T(x, 236, t, 12) for x, t in ((65, 'bloque'), (155, 'bloque'), (245, 'arpegio'), (335, 'bloque'))) + P('M222 224l14 -3 14 -3 14 -3', 'none', VERDE, 2)
def h6(): return T(200, 48, 'MI CANCIÓN ACOMPAÑADA · 3/4', 15, VIOL) + T(200, 275, 'tocada entre dos ✓', 12, VERDE)

def paso(t, x): return (t, x)
def o(titulo, capas, que, consigna, desafio, materiales, pasos, version, revisa, detalle):
    return dict(titulo=titulo, capas=capas, que=que, consigna=consigna, desafio=desafio, materiales=materiales, pasos=pasos, version=version, revisa=revisa, detalle=detalle)
OBRAS = {
 3: {
  '1': o('Tu tarjetero de calentamiento de voz', [a1, a2, a3, a4, a5, a6],
      'Una tarjeta plegable con una rutina de tres momentos para preparar la voz, probada con vos.',
      'Diseñá una rutina breve de cuerpo, aire y boca, dibujala en una tarjeta y usala antes de cantar.',
      'Ordenar ejercicios de lo más suave a lo más exigente y comprobar en tu voz si la rutina ayuda.',
      ['Cartulina', 'regla', 'fibras de colores', 'un reloj o celular para contar segundos'],
      [paso('Los tres paneles', 'Dividí la cartulina en tres paneles iguales y plegala para que se pueda parar sola sobre la mesa.'),
       paso('El cuerpo', 'En el primer panel dibujá cómo aflojar hombros, cuello y piernas, con una frase corta que lo explique bien.'),
       paso('El aire', 'En el segundo mostrá cómo tomar aire sin subir los hombros y soltarlo en una ese larga y pareja.'),
       paso('La boca', 'En el tercero dibujá dos bocas distintas para las vocales y anotá una frase difícil para decir despacio.'),
       paso('La nota', 'Agregá abajo un ejercicio de tres notas cómodas e indicá cuántos segundos dura cada una y cuántas veces.'),
       paso('La prueba', 'Poné el título, hacé la rutina completa una vez y marcá con un punto verde lo que te ayudó.')],
      'Elegís los ejercicios, la frase para articular y las notas que te resulten cómodas.',
      ['Hay tres momentos ordenados.', 'Ningún ejercicio pide forzar.', 'Se indica cuánto dura cada uno.', 'La probaste completa.'],
      '¿Qué cambió en tu voz después de hacer la rutina?'),
  '2': o('El plano de un canon para tres grupos', [b1, b2, b3, b4, b5, b6],
      'Un plano a color que muestra cuándo entra cada grupo en un canon y cómo se termina.',
      'Elegí una canción corta, dividila en cuatro versos y dibujá el plano para que tres grupos la canten en canon.',
      'Calcular las entradas escalonadas y decidir un final claro para que nadie quede cantando solo sin querer.',
      ['Hoja apaisada', 'regla', 'cuatro colores', 'dos o tres personas para probar'],
      [paso('Las filas', 'Trazá tres renglones largos, uno por grupo, dejando lugar a la izquierda para escribir cada nombre.'),
       paso('Los nombres', 'Poné el título arriba y escribí a la izquierda el nombre de cada grupo, en orden de entrada.'),
       paso('El primer grupo', 'Dibujá cuatro bloques de distinto color, uno por verso, para la parte del primer grupo que canta.'),
       paso('El segundo grupo', 'Copiá los mismos cuatro colores, pero empezando un bloque más tarde que el grupo de arriba.'),
       paso('El tercer grupo', 'Repetí los colores corriendo otra vez un bloque, para que se vea la escalera de entradas.'),
       paso('Señales y final', 'Marcá cada entrada con una flecha, decidí dónde cortan y anotá la señal de la persona que dirige.')],
      'Elegís la canción, los colores y la forma de terminar.',
      ['Cada grupo tiene su fila.', 'Las entradas están escalonadas.', 'Los colores muestran los mismos versos.', 'Hay una señal de corte.'],
      '¿Qué entrada costó más cuando lo probaron?'),
  '3': o('El guion de una canción acompañada', [c1, c2, c3, c4, c5, c6],
      'Un guion de una página que ordena qué canta y qué toca cada parte de una canción, con su volumen.',
      'Planificá el acompañamiento de una canción que conozcas y escribilo en un guion que un grupo pueda seguir.',
      'Decidir qué suena en cada sección y cuánto, para que la letra se entienda de principio a fin.',
      ['Hoja', 'regla', 'fibras', 'una canción conocida', 'palmas u objetos para acompañar'],
      [paso('La cuadrícula', 'Trazá una columna angosta para el nombre de cada parte y tres filas anchas para lo que suena.'),
       paso('Las secciones', 'Escribí introducción, estrofa y estribillo, escuchando la canción para no equivocar el orden en que aparecen.'),
       paso('La introducción', 'Dibujá en la primera fila cuatro golpes o acordes que anuncien la velocidad antes de la primera palabra.'),
       paso('La estrofa', 'En la segunda fila representá la voz con una línea suave y agregá pocos golpes para no taparla.'),
       paso('El estribillo', 'En la tercera dibujá una línea más marcada y sumá más fuentes para que se note la diferencia.'),
       paso('El volumen', 'Anotá al final de cada fila si va suave, medio o fuerte, probalo y corregí lo que tape.')],
      'Elegís la canción, las fuentes que acompañan y los signos del guion.',
      ['Las tres partes están en orden.', 'Hay introducción.', 'Cada parte tiene su volumen.', 'La letra se entendió al probar.'],
      '¿Qué tuviste que bajar o sacar para que se escuchara la voz?'),
  '4': o('Una partitura de colores a dos voces', [d1, d2, d3, d4, d5, d6],
      'Una partitura propia con dos líneas de color que dos personas o grupos pueden cantar juntos.',
      'Inventá cuatro compases para la voz grave, sumale una segunda voz más aguda y anotá las dos.',
      'Lograr que dos líneas distintas suenen bien juntas y que cada cantante pueda seguir la suya.',
      ['Hoja apaisada', 'dos fibras de distinto color', 'regla', 'un instrumento o una aplicación de teclado', 'otra persona'],
      [paso('Los compases', 'Dividí la hoja en cuatro compases iguales para saber dónde empieza y termina cada tramo.'),
       paso('Las alturas', 'Escribí a la izquierda tres notas cómodas, de grave a aguda, que te van a servir de guía.'),
       paso('La voz grave', 'Dibujá en azul bloques que suban y bajen de a poco: esa es la melodía principal que inventaste.'),
       paso('La voz aguda', 'Copiá el recorrido en rojo un poco más arriba, y probá en el instrumento si cada par suena bien.'),
       paso('Respiraciones', 'Marcá con una uve los lugares donde hay que tomar aire, siempre al final de una idea.'),
       paso('El ensayo', 'Agregá la referencia de colores y el título, cantala con otra persona y corregí lo que choque.')],
      'Elegís las notas, el recorrido y con quién la cantás.',
      ['Hay dos líneas de distinto color.', 'Se ven los cuatro compases.', 'Las respiraciones están marcadas.', 'La cantaron juntos.'],
      '¿En qué lugar las dos voces chocaban y cómo lo resolviste?')},
 4: {
  '1': o('Una escala hecha con botellas y agua', [e1, e2, e3, e4, e5, e6],
      'Ocho recipientes afinados con agua que forman una escala y sirven para tocar una melodía corta.',
      'Cargá ocho botellas o vasos con distintas cantidades de agua hasta conseguir una escala y marcá sus distancias.',
      'Ajustar el agua de oído hasta ordenar ocho alturas y reconocer dónde quedan los semitonos.',
      ['Ocho botellas o vasos iguales', 'agua', 'una cuchara de madera', 'cinta de papel y fibra', 'un teclado o aplicación de referencia'],
      [paso('La fila', 'Poné ocho recipientes iguales sobre una mesa firme, separados, lejos del borde y de cualquier aparato eléctrico.'),
       paso('El agua', 'Cargá cantidades que vayan cambiando de a poco y golpeá suave cada uno para comparar sus alturas.'),
       paso('Las notas', 'Ajustá de oído con la referencia y pegá una etiqueta con el nombre de cada nota conseguida.'),
       paso('El palillo', 'Probá con la cuchara golpear siempre en el mismo lugar y con la misma fuerza para comparar bien.'),
       paso('Las distancias', 'Dibujá arriba arcos que muestren dónde hay un tono y dónde un semitono en tu escala.'),
       paso('La melodía', 'Poné un título, tocá una melodía de cinco notas y anotala para poder repetirla mañana.')],
      'Elegís los recipientes, la melodía y cómo presentás tu escala.',
      ['Las ocho alturas están ordenadas.', 'Cada recipiente tiene su etiqueta.', 'Los semitonos están marcados.', 'Tocaste y anotaste una melodía.'],
      '¿Qué descubriste sobre la relación entre la cantidad de agua y la altura?'),
  '2': o('Tu melodía dibujada y tocada', [f1, f2, f3, f4, f5, f6],
      'Una lámina con una melodía propia de dos frases, con su contorno a la vista y probada en un instrumento.',
      'Inventá una idea de cuatro notas, repetila con otro final y mostrá su forma en una lámina.',
      'Componer con motivo, variación y reposo, y lograr que el dibujo coincida con lo que se oye.',
      ['Hoja', 'regla', 'fibras', 'un teclado, una flauta o las botellas de la lección anterior'],
      [paso('Los renglones', 'Trazá cinco renglones parejos, uno por cada nota que vas a usar en tu composición.'),
       paso('Los nombres', 'Escribí a la izquierda do, re, mi, fa y sol, desde el renglón de abajo hacia arriba.'),
       paso('La idea', 'Probá en el instrumento una idea de cuatro notas y marcá un punto por cada una, en orden.'),
       paso('La variación', 'Volvé a escribir el comienzo de la idea a la derecha y cambiá la última nota por otra.'),
       paso('El reposo', 'Uní los puntos para ver el contorno y agregá al final la nota de descanso en otro color.'),
       paso('La presentación', 'Poné el título, separá las dos frases con una línea y tocalas para alguien sin frenar.')],
      'Elegís las notas, el ritmo y el nombre de tu melodía.',
      ['Hay una idea que se repite.', 'El segundo final es distinto.', 'Termina en reposo.', 'El dibujo coincide con lo que suena.'],
      '¿Qué nota cambiaste después de escucharla y por qué?'),
  '3': o('Un teclado de cartón para armar acordes', [g1, g2, g3, g4, g5, g6],
      'Un teclado de cartón a escala con tres acordes marcados por color y una tarjeta con su vuelta.',
      'Construí una octava de teclado, ubicá los acordes de do, fa y sol y explicale la vuelta a otra persona.',
      'Reproducir la disposición real de las teclas y construir tres tríadas salteando notas de la escala.',
      ['Cartón', 'regla', 'fibra negra', 'fibras de tres colores', 'tijera'],
      [paso('La base', 'Cortá un rectángulo de cartón lo bastante ancho para que entren ocho teclas blancas iguales.'),
       paso('Las teclas', 'Dibujá las ocho blancas y agregá las negras de a dos y de a tres, como en un piano.'),
       paso('Los nombres', 'Escribí el nombre de cada tecla blanca, empezando en do, y controlá que no falte ninguna.'),
       paso('El primer acorde', 'Marcá en rojo do, mi y sol, salteando siempre una tecla blanca entre nota y nota.'),
       paso('Los otros dos', 'Con azul marcá fa, la y do; con verde sol, si y re, siguiendo la misma regla.'),
       paso('La vuelta', 'Armá una tarjeta con el orden do, fa, sol y do, y enseñá a tocarla señalando los colores.')],
      'Elegís el tamaño, los colores y el orden de tu vuelta.',
      ['Las negras están bien ubicadas.', 'Cada acorde tiene tres notas.', 'La tarjeta muestra el orden.', 'Otra persona pudo seguirla.'],
      '¿Qué orden de acordes te dio más sensación de final?'),
  '4': o('Tu canción corta con acompañamiento', [h1, h2, h3, h4, h5, h6],
      'Una partitura propia de cuatro compases de vals con acordes, melodía y patrón, tocada entre dos.',
      'Uní lo aprendido: componé cuatro compases, elegí sus acordes y definí cómo acompañarlos.',
      'Coordinar melodía, acordes y patrón en el mismo compás y comprobar que funcionen tocando juntos.',
      ['Hoja apaisada', 'regla', 'fibras', 'tu teclado de cartón o uno real', 'otra persona'],
      [paso('Los compases', 'Trazá tres barras para obtener cuatro compases del mismo ancho, pensados en tres pulsos cada uno.'),
       paso('Los acordes', 'Escribí arriba de cada compás un acorde, empezando y terminando en do para que cierre.'),
       paso('La melodía', 'Inventá la voz eligiendo para el primer pulso una nota que pertenezca al acorde de ese compás.'),
       paso('El patrón', 'Dibujá tres casilleros por compás y pintá el primero, que es donde cae el golpe fuerte.'),
       paso('La manera', 'Anotá debajo de cada compás si el acorde va en bloque o en arpegio, buscando que haya algún contraste.'),
       paso('La interpretación', 'Poné el título y el compás, y tocala entre dos: una persona hace la melodía y la otra acompaña. Después corregí.')],
      'Elegís los acordes del medio, la melodía y la manera de acompañar.',
      ['Hay cuatro compases de tres pulsos.', 'Empieza y termina en do.', 'El patrón está indicado.', 'La tocaron entre dos.'],
      '¿Qué compás cambiaste después de tocarlo juntos?')}}

def PRODUCCIONES(M, m):
    os.makedirs(DESTINO, exist_ok=True)
    for k, ob in OBRAS[m].items():
        assert len(ob['capas']) == len(ob['pasos']) == 6, (m, k)
        pasos = []
        for i, (t, x) in enumerate(ob['pasos']):
            svg = base64.b64decode(lienzo(ob['capas'], i + 1).split(',', 1)[1])
            nombre = f'm{m}-{k}-paso{i + 1}'
            open(f'{DESTINO}/{nombre}.svg', 'wb').write(svg)
            pasos.append({'titulo': t, 'texto': x, 'imagen': f'/{DESTINO}/{nombre}.svg?v={hashlib.sha256(svg).hexdigest()[:8]}'})
        M['niveles'][k]['carpeta'][2] = {'tipo': 'produccion', 'dificultad': (m - 1) * 4 + int(k), 'titulo': ob['titulo'], 'que_vas_a_crear': ob['que'], 'consigna': ob['consigna'],
            'desafio': ob['desafio'], 'materiales': ob['materiales'], 'pasos': pasos, 'tu_version': ob['version'], 'revisa': ob['revisa'], 'detalle': ob['detalle'],
            'ejemplo_alt': f'Ejemplo terminado: {ob["titulo"]}', 'ejemplo_pie': 'Es un ejemplo para entender el proceso: tu obra lleva tus propias decisiones.'}
