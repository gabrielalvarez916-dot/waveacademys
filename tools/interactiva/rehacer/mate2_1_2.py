# -*- coding: utf-8 -*-
# Matemática II (Avanzado, Año 2) · Misiones 1 y 2: lección interactiva (reemplaza al PDF), 4 actividades por nivel, 4 generales y examen.
# Las animaciones y la carpeta NO se tocan.
import sys, random
sys.path.insert(0, 'tools/interactiva'); from armar import *

AZ = random.Random(211)
def mez(l):
    l = list(l); o = l[:]
    for _ in range(20):
        AZ.shuffle(l)
        if l != o or len(l) < 2: break
    return l
def eleg(c, items): return m('elegir_x', consigna=c, items=[{'cons': a, 'ops': b, 'ayuda': h} for a, b, h in items])
def clas(c, cajas, items): return m('clasificar_x', consigna=c, items=[list(i) for i in items], cajas=cajas, cuantos=len(items))
def unir(c, *tandas): return m('unir_x', consigna=c, items=[{'pares': [list(p) for p in t]} for t in tandas])
def orden(c, *listas): return m('ordenar_x', consigna=c, items=[{'lista': l} for l in listas])
def reco(nombre, ficha, *est): return m('recorrido', items=[{'nombre': nombre, 'ficha': ficha, 'est': [list(e) for e in est]}])
def tabla(nombre, cols, filas, cierre): return m('esquema', items=[{'nombre': nombre, 'cols': cols, 'filas': filas, 'cierre': cierre}])

def Q(t, p, o, r, e, n='aplicar'): return {'t': t, 'p': p, 'o': o, 'r': r, 'e': e, 'n': n}
def MC(p, ops, ok, e, n='aplicar'): return Q('multiple_choice', p, mez(ops), {'correcta': ok}, e, n)
def TF(p, ok, e, n='analizar'): return Q('true_false', p, ['Verdadero', 'Falso'], {'correcta': ok}, e, n)
def NUM(p, v, e, n='aplicar'): return Q('numeric', p, {}, {'acepta': [v]}, e, n)
def SA(p, ac, e, n='aplicar'): return Q('short_answer', p, {}, {'acepta': ac}, e, n)
def FB(p, huecos, e, n='aplicar'): return Q('fill_blank', p, [], {'huecos': [h if isinstance(h, list) else [h] for h in huecos]}, e, n)
def UNI(p, pares, e, n='aplicar'): return Q('matching', p, {'izquierda': [a for a, _ in pares], 'derecha': mez([b for _, b in pares])}, {'pares': dict(pares)}, e, n)
def CLA(p, cats, items, e, n='analizar'): return Q('classify', p, {'elementos': mez([a for a, _ in items]), 'categorias': cats}, {'categorias': {a: cats[i] for a, i in items}}, e, n)
def ORD(p, lista, e, n='analizar'): return Q('ordering', p, mez(lista), {'orden': lista}, e, n)
def MS(p, ops, ok, e, n='aplicar'): return Q('multi_select', p, mez(ops), {'correctas': ok}, e, n)
def TAP(p, seg, i, e): return Q('tap_text', p, {'segmentos': seg, 'modo': 'lineas'}, {'tocar': [i]}, e, 'error')
def KW(p, grupos, ref, e, n='analizar'): return Q('keywords', p, {}, {'grupos': grupos, 'minimo': 2, 'r': ref} if False else {'grupos': grupos, 'minimo': 1}, e, n)

# =====================================================================================================
# MISIÓN 1 · RACIONALES: FRACCIONES, DECIMALES Y RECTA NUMÉRICA
# =====================================================================================================
L1 = {}
L1['1'] = {'temas': [
 T('Qué número es racional',
   reco('¿Es un número racional?', '🔎',
        ['Escribirlo', '✍️', 'se intenta escribirlo como un entero sobre otro entero: −2,5 es −5 sobre 2', 'un cociente de enteros'],
        ['Mirar abajo', '🚦', 'se revisa que el denominador no sea 0: acá es 2', 'una división posible'],
        ['Decidir', '✅', 'como cumple las dos condiciones, −2,5 pertenece a los racionales', 'un número racional']),
   clas('¿Cada expresión es un número racional?', ['Es racional', 'No se puede calcular'], [['9 sobre 1', 0], ['0 sobre 4', 0], ['−7 sobre 3', 0], ['6 sobre 0', 1], ['−1 sobre 0', 1], ['1,2', 0]]),
   ('Número racional', 'Un número racional es todo número que se puede escribir como una división entre dos enteros, siempre que el número de abajo no sea cero.'),
   'Los enteros también entran en este grupo, porque alcanza con ponerles un 1 debajo. El cero puede estar arriba, pero nunca abajo: repartir en cero partes no tiene resultado.',
   ['El conjunto de los racionales se escribe ℚ.', '−6 = −6/1, así que es racional.', '0/9 vale 0; en cambio 9/0 no existe.']),
 T('Fracciones equivalentes',
   m('fracciones', modo='equivalentes'),
   unir('Uní las fracciones que valen lo mismo.', [('1/2', '7/14'), ('2/5', '8/20'), ('3/7', '9/21'), ('5/6', '25/30')], [('4/9', '12/27'), ('1/3', '6/18'), ('7/8', '14/16'), ('3/5', '18/30')]),
   ('Equivalentes', 'Dos fracciones son equivalentes cuando representan el mismo número, aunque estén escritas con numeradores y denominadores distintos.'),
   'Se consiguen multiplicando o dividiendo las dos partes de la fracción por un mismo número que no sea cero. Si se cambia solo una de las dos, o si se les suma algo, el valor cambia.',
   ['Multiplicar por 7: 2/7 pasa a 14/49.', 'Dividir por 5: 35/45 pasa a 7/9.', 'Sumar 1 arriba y abajo no sirve.']),
 T('La fracción irreducible',
   m('simplificar_barras', a=42, b=56),
   m('fracciones_x', modo='irreducible'),
   ('Irreducible', 'Una fracción es irreducible cuando el numerador y el denominador ya no tienen ningún divisor en común aparte del número uno.'),
   'Para llegar de una sola vez conviene usar el máximo común divisor de los dos números. También se puede ir de a pasos, dividiendo por divisores chicos hasta que no quede ninguno compartido.',
   ['42/56: el mayor divisor común es 14.', 'Queda 3/4, que no se puede achicar más.', 'Simplificar no cambia el valor.'])],
 'recuerda': [
  R('Racional', 'Un número es racional si se puede escribir como un entero dividido por otro entero distinto de cero.', '−8 = −8/1'),
  R('Equivalencia', 'Para obtener una fracción equivalente se multiplican o dividen las dos partes por el mismo número no nulo.', '2/7 = 14/49'),
  R('Irreducible', 'Se llega a la fracción irreducible dividiendo numerador y denominador por su máximo común divisor.', '42/56 = 3/4')]}

L1['2'] = {'temas': [
 T('De fracción a decimal',
   m('periodo'),
   unir('Uní cada fracción con su decimal.', [('1/8', '0,125'), ('7/25', '0,28'), ('11/20', '0,55'), ('9/4', '2,25')], [('3/5', '0,6'), ('13/50', '0,26'), ('5/4', '1,25'), ('3/16', '0,1875')]),
   ('La raya es una división', 'Para pasar una fracción a número decimal se hace la división del numerador por el denominador y se sigue después de la coma.'),
   'Cuando el numerador es más chico que el denominador, el resultado empieza con cero coma. La cuenta puede cerrarse con resto cero, o puede volver a aparecer un resto que ya había salido.',
   ['7/25 es 7 ÷ 25 = 0,28.', '9/4 es 9 ÷ 4 = 2,25.', 'El orden importa: no es 25 ÷ 7.']),
 T('Exactos y periódicos',
   m('decimales', modo='cual'),
   m('decimal_tipo'),
   ('Dos clases de decimales', 'Un decimal exacto tiene una cantidad limitada de cifras después de la coma, y uno periódico repite una cifra o un grupo para siempre.'),
   'Se puede saber cuál saldrá sin dividir. Primero se simplifica la fracción y después se miran los factores primos del denominador: lo que decide es si aparecen números distintos de dos y cinco.',
   ['Solo 2 y 5 abajo: exacto, como 11/40.', 'Con 3, 7 u 11 abajo: periódico, como 4/11.', 'Puro: el período arranca después de la coma. Mixto: antes hay otras cifras.']),
 T('De decimal a fracción',
   m('decimal_grilla', a=36),
   m('decimales_x', modo='dec_frac'),
   ('Volver a la fracción', 'Un decimal exacto se convierte en fracción escribiendo sus cifras sin coma sobre un uno seguido de tantos ceros como decimales tenga.'),
   'La fracción que queda conviene simplificarla antes de seguir. Si el decimal es periódico puro, el camino cambia: arriba va el período y abajo tantos nueves como cifras tenga ese período, y al final también se simplifica.',
   ['0,048 = 48/1000 = 6/125.', '0,777… = 7/9.', '0,454545… = 45/99 = 5/11.'])],
 'recuerda': [
  R('Pasaje', 'Una fracción se transforma en decimal haciendo la división del numerador por el denominador, en ese orden.', '7/25 = 0,28'),
  R('Qué decimal sale', 'Si el denominador de la irreducible solo tiene factores dos y cinco, el decimal obtenido es exacto.', '11/40 = 0,275'),
  R('Vuelta', 'Un decimal exacto se escribe sobre diez, cien o mil según sus cifras decimales, y luego se simplifica.', '0,048 = 6/125')]}

L1['3'] = {'temas': [
 T('Ubicar en la recta',
   m('fracciones', modo='recta'),
   m('fracciones_x', modo='recta'),
   ('Cada número, un punto', 'En la recta numérica cada número racional ocupa un punto, y los valores aumentan siempre que se avanza de izquierda a derecha.'),
   'Para ubicar una fracción se parte cada unidad en tantos pedazos iguales como indica el denominador. Después se cuentan desde el cero los pedazos que indica el numerador, hacia el lado que marque el signo.',
   ['7/4 está entre 1 y 2.', '−2/5 está a la izquierda del 0.', 'Las divisiones tienen que ser iguales.']),
 T('Comparar fracciones y decimales',
   m('decimales', modo='comparar'),
   m('ordenar', modo='fracciones'),
   ('Mismo formato', 'Para comparar dos racionales conviene escribirlos de la misma manera: los dos como decimales o los dos como fracciones de igual denominador.'),
   'Con igual denominador gana el numerador más grande. Con igual numerador gana el denominador más chico, porque las partes son mayores. En decimales se compara cifra por cifra, empezando por la parte entera.',
   ['7/12 y 5/8 son 14/24 y 15/24.', '4/9 es mayor que 4/11.', '0,8 es mayor que 0,75.']),
 T('Comparar negativos',
   m('recta_explorar'),
   eleg('Elegí el número mayor de cada grupo.', [
     ('−7/4, −1/4 y −1', ['−1/4', '−7/4', '−1'], '¿Cuál queda más cerca del 0?'),
     ('−2,5, −2,05 y −3', ['−2,05', '−3', '−2,5'], 'Imaginalos en la recta.'),
     ('−5/6, −1/2 y −2/3', ['−1/2', '−5/6', '−2/3'], 'Usá denominador 6.'),
     ('−0,9, −0,09 y −9', ['−0,09', '−9', '−0,9'], 'El menos alejado del 0 gana.')]),
   ('Debajo de cero', 'Entre dos números negativos es mayor el que está más cerca del cero, porque en la recta queda ubicado más hacia la derecha.'),
   'Esto sorprende porque el orden se da vuelta respecto de los positivos. Un número que parece grande, con el signo menos adelante, queda muy lejos hacia la izquierda y por eso vale menos.',
   ['−1/5 es mayor que −4/5.', '−2,05 es mayor que −2,5.', 'Todo negativo es menor que cualquier positivo.'])],
 'recuerda': [
  R('Recta', 'En la recta numérica un número es mayor que otro cuando su punto se encuentra ubicado más a la derecha.', '−2/5 < 1/10'),
  R('Comparación', 'Para comparar fracciones con distinto denominador se buscan fracciones equivalentes que compartan un mismo denominador común.', '14/24 < 15/24'),
  R('Negativos', 'Entre dos números negativos resulta mayor el que está más cerca del cero en la recta numérica.', '−1/5 > −4/5')]}

L1['4'] = {'temas': [
 T('Siempre hay uno en el medio',
   m('fracciones', modo='entre'),
   m('fracciones_x', modo='entre'),
   ('Densidad', 'Los racionales son densos: entre dos racionales distintos, por más cercanos que estén, siempre se puede encontrar otro número racional.'),
   'Cuando dos fracciones parecen vecinas, se las escribe con un denominador más grande y entre ellas se abre lugar. Con los enteros esto no ocurre, porque entre dos enteros consecutivos no hay ningún otro entero.',
   ['3/7 y 4/7 son 6/14 y 8/14.', 'En el medio queda 7/14.', 'Entre 8 y 9 no hay enteros, pero sí racionales.']),
 T('El punto medio',
   m('medio_recta', a=0.6, b=0.7),
   eleg('Elegí el punto medio entre los dos números.', [
     ('Entre 2,4 y 3', ['2,7', '2,6', '5,4'], 'Sumá y dividí por 2.'),
     ('Entre 1/5 y 3/5', ['2/5', '4/5', '2/10'], 'Primero la suma, después la mitad.'),
     ('Entre −1 y 0', ['−0,5', '0,5', '−2'], 'El resultado también es negativo.'),
     ('Entre 0,2 y 0,25', ['0,225', '0,23', '0,45'], 'Podés escribir 0,20 y 0,25.')]),
   ('Promedio', 'El punto medio entre dos números es su promedio: se suman los dos y el resultado de esa suma se divide por dos.'),
   'Es una manera segura de fabricar un número intermedio, porque queda a la misma distancia de ambos extremos. Funciona igual con fracciones, con decimales y también con números negativos.',
   ['Entre 2,4 y 3: 5,4 ÷ 2 = 2,7.', 'Entre 1/5 y 3/5 queda 2/5.', 'Si el resultado cae afuera, hay un error de cuenta.']),
 T('Infinitos y sin siguiente',
   tabla('Acercándose a 2', ['Entre', 'Aparece'], [['2 y 3', '2,5'], ['2 y 2,5', '2,25'], ['2 y 2,25', '2,125'], ['2 y 2,125', '2,0625']], 'El proceso no se termina nunca.'),
   clas('¿La frase es verdadera o falsa?', ['Verdadera', 'Falsa'], [['Entre 0,3 y 0,4 hay infinitos racionales', 0], ['El racional que sigue a 2 es 2,1', 1], ['Entre 5 y 6 no hay enteros', 0], ['Entre 1/9 y 2/9 no entra ningún número', 1], ['El promedio queda entre los dos números', 0], ['A cierta altura ya no quedan intermedios', 1]]),
   ('Sin vecino inmediato', 'Como el punto medio se puede repetir todas las veces que se quiera, entre dos racionales distintos hay una cantidad infinita de racionales.'),
   'Por eso ningún racional tiene un siguiente. Cada vez que alguien propone el número que viene justo después, alcanza con promediarlo con el primero para encontrar otro que está todavía más cerca.',
   ['Después de 2 no está 2,1: antes viene 2,05.', 'Antes de 2,05 aparece 2,01.', 'Los enteros sí tienen siguiente: a 2 le sigue 3.'])],
 'recuerda': [
  R('Densidad', 'Entre dos números racionales distintos siempre existe por lo menos otro número racional ubicado entre ellos.', '3/7 < 7/14 < 4/7'),
  R('Punto medio', 'El promedio de dos números se calcula sumándolos y dividiendo por dos, y siempre queda entre ellos.', '(2,4 + 3) ÷ 2 = 2,7'),
  R('Siguiente', 'Ningún racional tiene un siguiente, porque siempre se puede encontrar otro que esté todavía más cerca.', '2 < 2,01 < 2,05')]}

ACT1 = {
'1': [
 MS('[[chequeo]] Antes de armar una planilla de datos, Bruno revisa estas cinco expresiones. Marcá TODAS las que son números racionales.', ['11 sobre 4', '−9', '2,75', '8 sobre 0', '5 sobre (3 − 3)'], ['11 sobre 4', '−9', '2,75'], 'Las otras dos dividen por 0.', 'analizar'),
 UNI('[[memorama]] En una huerta, cada cantero está dibujado con muchas partes. Uní cada fracción grande con su forma irreducible.', [('16/40', '2/5'), ('27/36', '3/4'), ('20/24', '5/6'), ('14/63', '2/9')], 'Se divide por 8, 9, 4 y 7.'),
 TAP('[[error]] Dana buscó una fracción equivalente a 4/9 para comparar dos recetas. Tocá el paso que tiene el error.', ['Quiero que el denominador sea 36', 'Para pasar de 9 a 36 multiplico por 4', 'Arriba sumo 4: 4 + 4 = 8', 'Entonces 4/9 = 8/36'], 2, 'Arriba también se multiplica por 4: 16/36.'),
 SA('En un club votaron 84 socios y 60 apoyaron la nueva cancha. Escribí la fracción irreducible de los que la apoyaron.', ['5/7'], 'El mayor divisor común de 60 y 84 es 12.')],
'2': [
 MC('[[comparar]] Tres chicos pasaron 7/8 a número decimal para cargar un peso en una balanza. ¿Quién lo hizo bien?', ['Iara: | hizo 8 ÷ 7 | 1,14', 'Nico: | hizo 7 ÷ 8 | 0,875', 'Sol: | puso 7 y 8 tras la coma | 0,78'], 'Nico: | hizo 7 ÷ 8 | 0,875', 'Se divide el numerador por el denominador.', 'error'),
 CLA('Sin hacer toda la división, mirá los denominadores y ubicá cada fracción según el decimal que va a dar.', ['Exacto', 'Periódico'], [('9/16', 0), ('13/25', 0), ('2/11', 1), ('5/12', 1)], '16 y 25 solo tienen factores 2 o 5; 11 y 12 tienen otros.'),
 FB('[[secuencia]] Completá el camino para pasar 0,85 a fracción irreducible: 0,85 = 85/___ → se divide arriba y abajo por ___ → queda 17/___', ['100', '5', '20'], 'Dos cifras decimales: abajo va 100.'),
 NUM('En una carrera por postas, cada corredora hace 13/40 de la vuelta total. Para anotarlo en el reloj, escribí 13/40 como decimal.', 0.325, '13 ÷ 40 = 0,325.')],
'3': [
 ORD('[[etapas]] Un termómetro de laboratorio registró cuatro temperaturas. Ordenalas de la más fría a la más cálida.', ['−3,4', '−3,04', '−1/2', '1/4'], 'Entre negativos, el más lejano del 0 es el menor.'),
 TAP('[[error]] Leo comparó 5/9 con 5/7 para ver quién caminó más. Tocá la línea que tiene el error.', ['Las dos fracciones tienen 5 arriba', 'Los novenos son partes más chicas que los séptimos', 'Como 9 es más grande que 7, gana 5/9', 'Entonces caminó más quien hizo 5/9'], 2, 'Con igual numerador gana el denominador más chico: 5/7.'),
 MC('Una regla de carpintería parte cada metro en 6 partes iguales. Si desde el 0 se cuentan 11 partes hacia la derecha, ¿entre qué números enteros queda la marca?', ['Entre 0 y 1', 'Entre 1 y 2', 'Entre 2 y 3', 'Entre 11 y 12'], 'Entre 1 y 2', '11/6 es 1 entero y 5/6.'),
 UNI('Uní cada pareja de números con la que corresponde a «el mayor de los dos», pensando dónde caen en la recta.', [('−5/8 y −3/8', '−3/8'), ('0,45 y 2/5', '0,45'), ('−1,2 y −1,25', '−1,2'), ('7/10 y 0,69', '7/10')], 'El mayor es el que queda más a la derecha.', 'analizar')],
'4': [
 MS('[[chequeo]] El ajuste de una balanza tiene que marcar un peso mayor que 4,2 y menor que 4,3. Marcá TODAS las lecturas que sirven.', ['4,25', '4,201', '4,31', '4,19', '4,299'], ['4,25', '4,201', '4,299'], 'Tienen que quedar entre 4,2 y 4,3.', 'analizar'),
 NUM('Dos marcas de un salto quedaron en 3,6 metros y 3,7 metros. El juez quiere marcar justo el punto medio. ¿Qué número marca?', 3.65, '(3,6 + 3,7) ÷ 2 = 3,65.'),
 MC('[[comparar]] Tres chicos buscaron un número entre 5/7 y 6/7. ¿Quién lo logró?', ['Abril: | dijo que no hay | ninguno', 'Teo: | usó 10/14 y 12/14 | 11/14', 'Juli: | sumó los numeradores | 11/7'], 'Teo: | usó 10/14 y 12/14 | 11/14', 'Al ampliar a catorceavos aparece lugar en el medio.', 'error'),
 FB('Para encontrar un número entre 1,8 y 1,9, Mora los suma y le da ___ ; después divide por 2 y obtiene ___ .', [['3,7', '3.7'], ['1,85', '1.85']], '1,8 + 1,9 = 3,7 y 3,7 ÷ 2 = 1,85.')],
'5': [
 TF('Relámpago. −11 es un número racional.', 'Verdadero', '−11 = −11/1.', 'recordar'),
 NUM('Relámpago. ¿Cuánto es 3/20 en decimal?', 0.15, '3 ÷ 20 = 0,15.'),
 MC('Relámpago. ¿Cuál es mayor?', ['−0,9', '−0,2', '−1,5'], '−0,2', 'Es el más cercano al 0.'),
 UNI('Relámpago. Uní cada fracción con su irreducible.', [('10/15', '2/3'), ('9/12', '3/4'), ('4/20', '1/5'), ('21/28', '3/4 de otra forma: 6/8')], 'Se simplifica cada una.')]}
ACT1['5'][3] = UNI('Relámpago. Uní cada fracción con su irreducible.', [('10/15', '2/3'), ('18/24', '3/4'), ('4/20', '1/5'), ('25/30', '5/6')], 'Se simplifica cada una.')

EX1 = [
 [1, MC('Una panadería usa 30 de las 48 medialunas de una bandeja y quiere anunciarlo con la fracción más simple. ¿Cuál es esa fracción?', ['5/8', '3/5', '15/24', '8/5'], '5/8', 'Se divide por 6.')],
 [1, TF('Franco afirma: «Cero sobre doce y doce sobre cero son el mismo número, porque usan los mismos dos números». ¿Es verdadero lo que afirma?', 'Falso', '0/12 vale 0 y 12/0 no existe.', 'error')],
 [1, SA('Un plano de una plaza indica que 36/90 de la superficie es césped. Escribí esa fracción en su forma irreducible.', ['2/5'], 'Se divide por 18.')],
 [1, CLA('Una app guarda solo números racionales. Ubicá cada expresión según si la app la puede guardar o no.', ['La puede guardar', 'No la puede guardar'], [('−13', 0), ('0 sobre 7', 0), ('15 sobre 0', 1), ('4,6', 0)], 'No se puede dividir por 0.')],
 [2, NUM('En una encuesta, 17 de cada 20 personas reciclan en su casa. Escribí esa parte del total como número decimal.', 0.85, '17 ÷ 20 = 0,85.')],
 [2, UNI('Una ferretería rotula sus piezas con fracciones y decimales. Uní cada fracción con el decimal que corresponde.', [('3/8', '0,375'), ('1/9', '0,111…'), ('7/5', '1,4'), ('9/20', '0,45')], 'Cada una se obtiene dividiendo.')],
 [2, MC('Un compañero pasó 0,06 a fracción y escribió 6/10. ¿Cuál es la fracción irreducible correcta?', ['3/50', '3/5', '6/10', '3/500'], '3/50', 'Hay dos cifras decimales: 6/100 = 3/50.', 'error')],
 [3, ORD('Cuatro ciclistas anotaron cuánto se desviaron de la marca de largada, en metros. Ordená los valores de menor a mayor.', ['−2,2', '−2/3', '1/5', '0,6'], 'Primero los negativos, del más lejano al más cercano al 0.')],
 [3, FB('Para ubicar −7/3 en la recta, cada unidad se parte en ___ partes iguales y el punto queda entre los enteros −3 y ___ .', ['3', ['−2', '-2']], '−7/3 es 2 enteros y 1/3 hacia la izquierda.')],
 [3, MC('En una competencia gana quien recorre más. Ana hizo 7/9 del circuito y Bautista hizo 3/4. ¿Quién recorrió más y por qué?', ['Ana, porque 28/36 es más que 27/36', 'Bautista, porque 4 es menor que 9', 'Ana, porque 7 es mayor que 3 sin mirar abajo', 'Los dos recorrieron lo mismo'], 'Ana, porque 28/36 es más que 27/36', 'Con denominador 36 se comparan los numeradores.', 'analizar')],
 [4, NUM('Una pieza debe medir justo el promedio entre 5,2 cm y 5,5 cm para que encaje. ¿Cuántos centímetros tiene que medir?', 5.35, '(5,2 + 5,5) ÷ 2 = 5,35.')],
 [4, TF('Nahuel dice: «Entre 0,99 y 1 ya no queda lugar para ningún otro número racional». ¿Es verdadero lo que dice?', 'Falso', 'Por ejemplo, 0,995.', 'error')],
 [4, MS('Un sensor se activa con valores que estén entre 2/5 y 3/5. Marcá todos los valores que lo activan.', ['0,5', '0,45', '11/20', '0,65', '7/20'], ['0,5', '0,45', '11/20'], 'Hay que quedar entre 0,4 y 0,6.')]]

# =====================================================================================================
# MISIÓN 2 · OPERACIONES COMBINADAS CON RACIONALES
# =====================================================================================================
L2 = {}
L2['1'] = {'temas': [
 T('Sumar y restar fracciones',
   m('fraccion_barras'),
   m('fraccion_operar', op='suma'),
   ('Mismo tamaño de parte', 'Para sumar o restar fracciones con distinto denominador primero se las escribe como equivalentes que tengan un denominador común.'),
   'Con las partes ya del mismo tamaño se suman o se restan solamente los numeradores, y el denominador común se mantiene igual. Al terminar conviene simplificar el resultado si se puede.',
   ['2/5 + 1/6 = 12/30 + 5/30 = 17/30.', '7/8 − 1/4 = 7/8 − 2/8 = 5/8.', 'Los denominadores nunca se suman entre sí.']),
 T('Multiplicar y dividir fracciones',
   m('fraccion_area'),
   m('fracciones_x', modo='inverso'),
   ('Producto y cociente', 'Para multiplicar fracciones se multiplica numerador por numerador y denominador por denominador, sin necesidad de buscar un denominador común.'),
   'Dividir por una fracción es lo mismo que multiplicar por su inversa, que se arma dando vuelta esa segunda fracción. La primera fracción de la cuenta queda exactamente como estaba escrita. Por eso hace falta reconocer bien cuál es la inversa.',
   ['4/5 × 2/7 = 8/35.', '3/8 ÷ 5/7 = 3/8 × 7/5 = 21/40.', 'La inversa de 5/7 es 7/5.']),
 T('El orden de las operaciones',
   m('cuenta_renglones', items=[{'nombre': 'Resolver 3/5 + 4/5 × 1/2', 'pasos': [{'c': '3/5 + [4/5 × 1/2]', 't': 'No hay paréntesis: primero va la multiplicación.'}, {'c': '3/5 + [4/10]', 't': 'Multiplicamos arriba por arriba y abajo por abajo. Después simplificamos.'}, {'c': '[3/5 + 2/5]', 't': 'Ahora queda la suma. Tienen el mismo denominador.'}, {'c': '[5/5]', 't': 'Sumamos los numeradores: 3 + 2.'}, {'c': '1', 't': 'Cinco quintos forman un entero.'}]}]),
   orden('Tocá los pasos en el orden en que se resuelven.', ['Resolver el paréntesis', 'Calcular la potencia', 'Hacer la multiplicación', 'Hacer la suma'], ['(2/7 + 3/7) × 7/5 − 1/2', '5/7 × 7/5 − 1/2', '1 − 1/2', '1/2']),
   ('Jerarquía', 'En una cuenta combinada se resuelven primero los paréntesis, después potencias y raíces, luego multiplicaciones y divisiones, y al final sumas y restas.'),
   'Cuando dos operaciones tienen la misma jerarquía se avanza de izquierda a derecha. Con fracciones las reglas son exactamente las mismas que con los números enteros que ya conocés.',
   ['Los signos + y − separan términos.', 'Cada término se resuelve por separado.', 'Cambiar el orden cambia el resultado.'])],
 'recuerda': [
  R('Suma', 'Para sumar fracciones se necesita un denominador común, y después se suman solamente los numeradores de cada una.', '2/5 + 1/6 = 17/30'),
  R('División', 'Dividir por una fracción equivale a multiplicar la primera por la inversa de la segunda fracción.', '3/8 ÷ 5/7 = 21/40'),
  R('Orden', 'Primero van paréntesis, luego potencias y raíces, después productos y cocientes, y por último sumas y restas.', '3/5 + 4/5 × 1/2 = 1')]}

L2['2'] = {'temas': [
 T('Elegir el formato',
   m('decimales', modo='dec_frac'),
   clas('¿Qué conviene para resolver cada cuenta?', ['Conviene con decimales', 'Hay que usar fracciones'], [['1,5 + 0,35', 0], ['0,666… + 1/2', 1], ['3/4 − 0,2', 0], ['1/9 + 0,4', 1], ['2,5 × 1/5', 0], ['5/6 × 1,2', 1]]),
   ('Unificar antes de operar', 'Cuando una cuenta mezcla fracciones y decimales, primero hay que escribir todos los números en un mismo formato y recién después operar.'),
   'Se puede elegir cualquiera de los dos caminos cuando todos los decimales terminan. En cambio, si alguna fracción da un decimal periódico, conviene trabajar con fracciones para no tener que cortar cifras.',
   ['3/4 = 0,75: termina, sirve el decimal.', '1/9 = 0,111…: mejor en fracción.', 'Un decimal recortado deja de ser exacto.']),
 T('Todo a fracción',
   m('cuenta_renglones', items=[{'nombre': 'Resolver 0,8 − 1/3', 'pasos': [{'c': '[0,8] − 1/3', 't': 'Hay un decimal y una fracción: pasamos el decimal a fracción.'}, {'c': '[8/10] − 1/3', 't': '0,8 son ocho décimos. Se puede simplificar por 2.'}, {'c': '[4/5 − 1/3]', 't': 'Los denominadores son distintos: buscamos uno común, el 15.'}, {'c': '[12/15 − 5/15]', 't': 'Cada fracción quedó en quinceavos. Restamos los numeradores.'}, {'c': '7/15', 't': 'Resultado exacto: no hizo falta redondear.'}]}]),
   eleg('Resolvé pasando todo a fracción y elegí el resultado.', [
     ('0,4 + 1/3', ['11/15', '5/8', '5/13'], '0,4 es 2/5.'),
     ('1,5 − 2/3', ['5/6', '1/3', '13/6'], '1,5 es 3/2.'),
     ('0,6 × 5/9', ['1/3', '5/15 de 9', '11/18'], '0,6 es 3/5.'),
     ('0,25 + 1/6', ['5/12', '2/10', '26/6'], '0,25 es 1/4.')]),
   ('Camino exacto', 'Para trabajar con fracciones, cada decimal se reemplaza por su fracción equivalente y después se opera con las reglas que ya conocés.'),
   'Es el camino que no pierde exactitud, incluso cuando aparecen tercios, sextos o novenos. Conviene simplificar cada fracción al convertirla, porque así las cuentas que vienen resultan más chicas.',
   ['0,8 = 4/5.', '0,333… = 1/3.', 'El resultado se puede dejar como fracción.']),
 T('Todo a decimal',
   m('decimales', modo='producto'),
   m('decimales_x', modo='producto'),
   ('Camino con coma', 'Si todas las fracciones de una cuenta dan decimales exactos, se las puede convertir y resolver la operación completa trabajando con coma.'),
   'Es un camino cómodo con dinero y medidas. Para multiplicar, se hace la cuenta como si no hubiera comas y al final se separan en el resultado tantas cifras decimales como tenían los dos factores juntos.',
   ['1/8 + 0,5 = 0,125 + 0,5 = 0,625.', '1,2 × 0,3 = 0,36.', 'Para sumar se encolumnan las comas.'])],
 'recuerda': [
  R('Formato', 'Antes de sumar o multiplicar fracciones con decimales, todos los números tienen que quedar escritos igual.', '1/8 + 0,5 = 0,125 + 0,5'),
  R('Periódicos', 'Cuando aparece un decimal periódico conviene pasar todo a fracción para obtener un resultado que sea exacto.', '0,333… = 1/3'),
  R('Producto con coma', 'Al multiplicar decimales se separan en el resultado las cifras decimales que suman entre los dos factores.', '1,2 × 0,3 = 0,36')]}

L2['3'] = {'temas': [
 T('Potencia de una fracción',
   m('fracciones', modo='potencia'),
   m('fracciones_x', modo='potencia'),
   ('Arriba y abajo', 'Elevar una fracción a una potencia significa elevar a ese mismo exponente tanto el numerador como el denominador de la fracción.'),
   'El exponente indica cuántas veces se multiplica la fracción por sí misma. Si la fracción está entre cero y uno, cada vez que se multiplica de nuevo se obtiene un número más chico.',
   ['(4/7)² = 16/49.', '(1/5)³ = 1/125.', 'No es 4/7 por 2.']),
 T('El signo del resultado',
   m('signos'),
   clas('¿El resultado es positivo o negativo?', ['Positivo', 'Negativo'], [['(−2/3) elevado a la 2', 0], ['(−1/4) elevado a la 3', 1], ['(−3/5) elevado a la 4', 0], ['(−1/2) elevado a la 5', 1], ['−(2/7) elevado a la 2', 1], ['(5/6) elevado a la 3', 0]]),
   ('Par o impar', 'Cuando la base es negativa y va entre paréntesis, un exponente par da un resultado positivo y uno impar da un resultado negativo.'),
   'Sale de la regla de los signos al multiplicar: dos factores negativos forman uno positivo. Si el signo menos está afuera del paréntesis, no forma parte de la base y se coloca después de calcular la potencia.',
   ['(−4/7)² = 16/49.', '(−1/5)³ = −1/125.', '−(4/7)² = −16/49.']),
 T('Paréntesis y potencias juntos',
   m('cuenta_renglones', items=[{'nombre': 'Resolver (2/3 − 1/6)² + 3/4', 'pasos': [{'c': '([2/3 − 1/6])^2 + 3/4', 't': 'Primero se resuelve lo que está dentro del paréntesis.'}, {'c': '([4/6 − 1/6])^2 + 3/4', 't': 'Pasamos a sextos para poder restar.'}, {'c': '([3/6])^2 + 3/4', 't': 'Queda tres sextos, que se simplifica.'}, {'c': '[(1/2)^2] + 3/4', 't': 'Recién ahora se aplica el exponente.'}, {'c': '[1/4 + 3/4]', 't': 'Un medio por un medio es un cuarto. Falta la suma.'}, {'c': '1', 't': 'Cuatro cuartos forman un entero.'}]}]),
   orden('Ordená las líneas de la resolución, de la primera a la última.', ['(1/10 + 3/10)² × 5/2', '(2/5)² × 5/2', '4/25 × 5/2', '2/5'], ['1 − (3/5 − 1/5)²', '1 − (2/5)²', '1 − 4/25', '21/25']),
   ('Primero adentro', 'Si hay una operación entre paréntesis elevada a una potencia, primero se resuelve lo de adentro y después se aplica el exponente.'),
   'El exponente no se puede repartir entre los términos de una suma o de una resta. Hacerlo es uno de los errores más comunes, y se descubre calculando de las dos formas y comparando los resultados.',
   ['(1/10 + 3/10)² = (2/5)² = 4/25.', 'No es 1/100 + 9/100.', 'Después de la potencia sigue el resto de la cuenta.'])],
 'recuerda': [
  R('Potencia', 'Para elevar una fracción se eleva el numerador y también el denominador al exponente que indica la potencia.', '(4/7)² = 16/49'),
  R('Signo', 'Una base negativa entre paréntesis da positivo con exponente par y da negativo con exponente impar.', '(−1/5)³ = −1/125'),
  R('Paréntesis', 'Cuando una suma está entre paréntesis y elevada, se suma primero y recién después se calcula la potencia.', '(1/10 + 3/10)² = 4/25')]}

L2['4'] = {'temas': [
 T('La fracción de una cantidad',
   m('fraccion_cantidad'),
   m('fraccion_cantidad_x'),
   ('Parte de un total', 'Para calcular una fracción de una cantidad se divide esa cantidad por el denominador y el resultado se multiplica por el numerador.'),
   'En un problema, antes de calcular hay que detectar de qué cantidad se toma cada parte. No es lo mismo una parte del total que una parte de lo que quedó después de haber usado algo.',
   ['3/5 de 45 = 45 ÷ 5 × 3 = 27.', '«Del resto» se calcula sobre lo que sobra.', 'Después se resta para saber cuánto queda.']),
 T('Repartir y ver cuántas entran',
   m('fracciones', modo='division'),
   m('fraccion_operar', op='division'),
   ('Cuándo se divide', 'Se divide cuando hay que repartir una cantidad en partes iguales o averiguar cuántas veces entra una medida dentro de otra.'),
   'La pregunta del problema indica qué número va primero. La cantidad que se reparte o que se quiere llenar es la primera, y se divide por el número de partes o por el tamaño de cada una.',
   ['4/5 m en 2 partes: 4/5 ÷ 2 = 2/5 m.', 'Vasos de 1/5 L en 2 L: 2 ÷ 1/5 = 10.', 'Dividir por 1/5 es multiplicar por 5.']),
 T('Controlar la respuesta',
   tabla('Revisar antes de contestar', ['Pregunta', 'Ejemplo'], [['¿La parte es menor que el total?', 'de 70 no puede salir 90'], ['¿Las partes y el resto suman el total?', '28 + 12 + 30 = 70'], ['¿La unidad es la pedida?', 'litros, metros o personas'], ['¿Contesta lo que se preguntó?', 'lo usado o lo que queda']], 'Una cuenta bien hecha puede contestar otra pregunta.'),
   eleg('Elegí lo que conviene pensar en cada situación.', [
     ('De 70 hojas se usan 2/5. A alguien le da que usó 175.', ['Está mal: la parte supera al total', 'Está bien: las fracciones agrandan', 'Falta sumarle 70'], 'Compará con el total.'),
     ('Preguntan cuánto QUEDA y solo calculaste lo usado.', ['Falta restar lo usado al total', 'Ya está contestado', 'Hay que sumar el total'], 'Releé la pregunta.'),
     ('Gastaste 1/2 y después 1/3 de lo que quedaba.', ['El segundo gasto se calcula sobre el resto', 'Los dos se calculan sobre el total', 'Se restan las fracciones y listo'], 'Mirá las palabras «de lo que quedaba».'),
     ('Una cinta de 2 m se corta en trozos de 1/4 m y da 1/2 trozo.', ['Está mal: se dividió al revés', 'Está bien: sale medio trozo', 'Falta multiplicar por 2 m'], '¿Cuántos cuartos entran en 2?')]),
   ('Verificar', 'Verificar es comprobar que el resultado tenga sentido con los datos del problema antes de darlo como respuesta definitiva.'),
   'Alcanza con unos segundos: se compara con el total, se rehace la cuenta al revés y se relee la pregunta. Así se detectan errores que no se ven mientras se está calculando.',
   ['Lo usado más lo que queda da el total.', 'Una división se revisa multiplicando.', 'La respuesta lleva su unidad.'])],
 'recuerda': [
  R('Fracción de cantidad', 'Se divide la cantidad total por el denominador y ese resultado se multiplica por el numerador.', '3/5 de 45 = 27'),
  R('Cuántas entran', 'Para saber cuántas veces entra una medida en una cantidad se divide la cantidad por esa medida.', '2 ÷ 1/5 = 10'),
  R('Control', 'Antes de responder se comprueba que la parte no supere al total y que se conteste lo preguntado.', '28 + 12 + 30 = 70')]}

ACT2 = {
'1': [
 TAP('[[error]] Para calcular cuánta pintura usó, Ciro resolvió 1/5 + 2/5 × 3/2. Tocá la primera línea que está mal.', ['Escribo la cuenta: 1/5 + 2/5 × 3/2', 'Sumo primero: 1/5 + 2/5 = 3/5', 'Después multiplico: 3/5 × 3/2 = 9/10', 'Uso 9/10 del tarro'], 1, 'Primero va la multiplicación.'),
 UNI('[[memorama]] Uní cada cuenta con su resultado, respetando el orden de las operaciones.', [('1/3 + 1/4', '7/12'), ('5/6 − 1/3', '1/2'), ('3/4 × 2/9', '1/6'), ('2/5 ÷ 4/5', '1/2 de 1/2')], 'Cada una usa una regla distinta.'),
 SA('En una receta se mezclan 5/8 de taza de harina y después se saca la mitad de 1/4 de taza. Calculá 5/8 − 1/4 × 1/2 como fracción.', ['1/2', '4/8'], 'Primero 1/4 × 1/2 = 1/8; después 5/8 − 1/8.'),
 MC('Una huerta tiene 7/8 de su superficie sembrada y cada cantero ocupa 7/16. ¿Cuántos canteros hay sembrados al calcular 7/8 ÷ 7/16?', ['2', '1/2', '49/128', '14'], '2', '7/8 × 16/7 = 2.')],
'2': [
 CLA('[[balanza]] Un equipo tiene que resolver seis cuentas sin perder exactitud. Ubicá cada una según el camino que conviene.', ['Sirven los decimales', 'Mejor en fracciones'], [('0,75 + 2/5', 0), ('1/3 + 0,8', 1), ('1,25 − 1/8', 0), ('2/9 × 0,5', 1)], 'Con 1/3 y 2/9 el decimal es periódico.'),
 NUM('Para un cartel se compran 3/5 metro de tela roja y 0,85 metro de tela azul. ¿Cuántos metros de tela son en total?', 1.45, '3/5 = 0,6 y 0,6 + 0,85 = 1,45.'),
 MC('[[comparar]] Tres chicos calcularon 0,2 + 1/3. ¿Quién obtuvo un resultado exacto?', ['Vera: | 1/5 + 1/3 | 8/15', 'Gael: | 0,2 + 0,3 | 0,5', 'Lara: | juntó 2 y 3 | 3/8'], 'Vera: | 1/5 + 1/3 | 8/15', 'Cortar 1/3 en 0,3 pierde exactitud.', 'error'),
 FB('[[secuencia]] Completá la resolución de 1,2 × 3/4: primero 3/4 = ___ → después 1,2 × ese número = ___', [['0,75', '0.75'], ['0,9', '0.9', '0,90']], '3/4 = 0,75 y 1,2 × 0,75 = 0,9.')],
'3': [
 ORD('[[etapas]] Un cantero cuadrado se agranda y su área nueva se calcula con (1/5 + 2/5)² + 1/5. Ordená las líneas de la resolución.', ['(1/5 + 2/5)² + 1/5', '(3/5)² + 1/5', '9/25 + 1/5', '14/25'], 'Paréntesis, potencia y suma.'),
 MS('[[chequeo]] En una competencia hay que detectar los resultados negativos. Marcá TODAS las expresiones que dan un número negativo.', ['(−3/4) elevado a la 3', '(−3/4) elevado a la 2', '−(1/6) elevado a la 2', '(−1/7) elevado a la 4'], ['(−3/4) elevado a la 3', '−(1/6) elevado a la 2'], 'Base negativa con impar, o signo afuera.', 'analizar'),
 TAP('[[error]] Milo calculó el área de un vidrio cuadrado de lado (1/2 + 1/5) metro. Tocá la línea que tiene el error.', ['El área es (1/2 + 1/5)²', 'Reparto el cuadrado: 1/4 + 1/25', 'Busco denominador común: 25/100 + 4/100', 'Me da 29/100 de metro cuadrado'], 1, 'El exponente no se reparte en una suma: (7/10)² = 49/100.'),
 SA('Un dado de goma con forma de cubo tiene aristas de 3/5 de decímetro. Escribí como fracción su volumen, (3/5)³.', ['27/125'], '3³ = 27 y 5³ = 125.')],
'4': [
 NUM('Una biblioteca recibe 150 libros. Presta 2/5 el primer día y 1/3 de los que quedan el segundo. ¿Cuántos libros le quedan?', 60, '150 − 60 = 90; 1/3 de 90 = 30; quedan 60.'),
 MC('En una fiesta hay 3 litros de limonada y cada vaso lleva 3/10 de litro. ¿Cuántos vasos se pueden llenar por completo?', ['10', '9', '1', '33'], '10', '3 ÷ 3/10 = 10.'),
 ORD('[[etapas]] Dolo tiene 80 figuritas, regala 1/4 y después regala 1/2 de las que le quedan. Ordená los pasos para saber cuántas conserva.', ['Calcular 1/4 de 80, que es 20', 'Restar: le quedan 60', 'Calcular 1/2 de 60, que es 30', 'Restar: conserva 30'], 'La segunda parte se calcula sobre el resto.'),
 KW('Un compañero dice que gastó 1/2 de su plata, después 1/2 de lo que le quedaba, y que se quedó sin nada. Explicá por qué se equivoca.', [['resto', 'quedaba', 'queda', 'sobraba', 'sobra'], ['cuarto', '1/4', 'mitad']], 'La segunda mitad se calcula sobre lo que quedaba, así que todavía le queda un cuarto.', 'Le queda 1/4.', 'error')],
'5': [
 NUM('Relámpago. ¿Cuánto es 1/4 + 1/4 × 4? ', 1.25, 'Primero 1/4 × 4 = 1.'),
 MC('Relámpago. (2/5)² es…', ['4/25', '4/5', '2/25'], '4/25', 'Se elevan las dos partes.'),
 TF('Relámpago. (−1/3)² es positivo.', 'Verdadero', 'El exponente es par.', 'recordar'),
 SA('Relámpago. ¿Cuánto es 1/6 ÷ 1/3? Escribí la fracción.', ['1/2', '3/6'], '1/6 × 3 = 1/2.')]}

EX2 = [
 [1, MC('Para una maqueta, Uma necesita calcular 2/3 + 1/6 × 3/5 sin equivocarse en el orden. ¿Cuál es el resultado?', ['23/30', '1/2', '5/6', '3/14'], '23/30', 'Primero 1/6 × 3/5 = 1/10.')],
 [1, TF('Ramiro asegura: «En 7/8 − 1/2 ÷ 2 hay que restar primero porque la resta está escrita antes». ¿Es verdadero lo que asegura?', 'Falso', 'La división va antes que la resta.', 'error')],
 [1, NUM('Un tambor tiene 5/6 de aceite y se lo reparte en recipientes que llevan 1/12 cada uno. ¿Cuántos recipientes se llenan?', 10, '5/6 × 12 = 10.')],
 [2, NUM('En la feria se juntan 1/4 de kilo de nueces y 0,65 kilo de pasas en una sola bolsa. ¿Cuántos kilos pesa la mezcla?', 0.9, '0,25 + 0,65 = 0,9.')],
 [2, CLA('Antes de resolver, un grupo separa las cuentas según el formato que conviene para no perder exactitud. Ubicá cada una.', ['Con decimales', 'Con fracciones'], [('0,4 + 7/20', 0), ('5/6 + 0,5', 1), ('1,6 × 3/8', 0), ('0,111… + 2/3', 1)], '5/6 y 0,111… son periódicos.')],
 [2, KW('Una compañera calculó 0,3 + 1/5 y escribió 0,315. Explicá qué hizo mal y cómo se resuelve.', [['formato', 'decimal', 'convert*', 'convierte', 'pasar', 'pasa'], ['0,2', '0,5', '1/2']], 'Pegó cifras sin convertir; hay que pasar 1/5 a 0,2 y sumar: 0,5.', '1/5 = 0,2 y 0,3 + 0,2 = 0,5.', 'error')],
 [3, FB('Un pañuelo cuadrado mide 3/7 de metro de lado. Su área es (3/7)², o sea ___ sobre ___ metros cuadrados.', ['9', '49'], 'Se elevan numerador y denominador.')],
 [3, MC('Leandro tiene que decidir cuánto vale (−2/5)³ antes de seguir con la cuenta. ¿Cuál es el valor correcto de esa potencia?', ['−8/125', '8/125', '−6/15', '−8/15'], '−8/125', 'Exponente impar: conserva el signo.')],
 [3, ORD('Para resolver 2 − (1/2 + 1/6)² hay que escribir las líneas en orden. Ordenalas desde la cuenta inicial hasta el resultado.', ['2 − (1/2 + 1/6)²', '2 − (2/3)²', '2 − 4/9', '14/9'], 'Paréntesis, potencia y resta.')],
 [3, UNI('Uní cada expresión con su resultado, prestando atención a los paréntesis y a los signos.', [('(1/3 + 1/3)²', '4/9'), ('(1/3)² + (1/3)²', '2/9'), ('−(1/3)²', '−1/9'), ('(−1/3)²', '1/9')], 'El exponente no se reparte en la suma.')],
 [4, NUM('Un camión carga 240 cajas. En la primera parada baja 3/8 y en la segunda 2/5 de las que quedan. ¿Cuántas cajas siguen en el camión?', 90, '240 − 90 = 150; 2/5 de 150 = 60; quedan 90.')],
 [4, SA('Una soga de 9/10 de metro se corta en 3 pedazos iguales para atar paquetes. Escribí como fracción cuánto mide cada pedazo.', ['3/10', '9/30'], '9/10 ÷ 3 = 3/10.')],
 [4, MS('Un club tiene 60 socios y quiere comprobar varias afirmaciones antes de publicarlas. Marcá todas las que son correctas.', ['3/4 de 60 son 45', 'Si se van 2/3, quedan 20', '1/2 de 1/3 del total son 10', '5/6 de 60 son 72'], ['3/4 de 60 son 45', 'Si se van 2/3, quedan 20', '1/2 de 1/3 del total son 10'], 'Una parte nunca puede superar al total.', 'analizar')]]

# Pequeños arreglos de opciones ambiguas
ACT2['1'][1] = UNI('[[memorama]] Uní cada cuenta con su resultado, aplicando la regla que corresponde.', [('1/3 + 1/4', '7/12'), ('5/6 − 1/2', '1/3'), ('3/4 × 2/9', '1/6'), ('2/5 ÷ 4/7', '7/10')], 'Cada una usa una regla distinta.')
L2['2']['temas'][1]['ejercicio']['p']['items'][2]['ops'] = ['1/3', '3/9 de 5', '11/18']
L2['2']['temas'][1]['ejercicio']['p']['items'][2]['ops'] = ['1/3', '8/14', '11/18']

# Cuarta tarjeta de «Recordá» y generales con pantallas interactivas
def r4(L, n, c, d, e): L[n]['recuerda'].append(R(c, d, e))
r4(L1,'1','Enteros','Todos los números enteros son racionales porque se pueden escribir con un uno como denominador.','12 = 12/1')
r4(L1,'2','Periódico puro','Un periódico puro se escribe poniendo el período sobre tantos nueves como cifras tenga ese período.','0,454545… = 5/11')
r4(L1,'3','Partes iguales','Para ubicar una fracción se divide cada unidad en tantas partes iguales como indica su denominador.','7/4 está entre 1 y 2')
r4(L1,'4','Enteros y racionales','Entre dos enteros consecutivos no hay otro entero, pero sí hay infinitos números racionales en ese tramo.','8 < 8,5 < 9')
r4(L2,'1','Multiplicación','Para multiplicar dos fracciones se multiplican los numeradores entre sí y también los denominadores entre sí.','4/5 × 2/7 = 8/35')
r4(L2,'2','Camino exacto','Para operar con fracciones se reemplaza cada decimal por su fracción equivalente antes de hacer la cuenta.','0,8 − 1/3 = 7/15')
r4(L2,'3','Signo afuera','Si el signo menos está afuera del paréntesis, primero se calcula la potencia y después se coloca ese signo.','−(4/7)² = −16/49')
r4(L2,'4','De lo que queda','Cuando una parte se toma de lo que queda, primero se calcula cuánto sobró y recién después esa fracción.','1/3 de las 30 que quedan = 10')

ACT1['5'][1] = FB('[[secuencia]] Relámpago. Completá: 3/20 = ___ /100 → en decimal es ___', ['15', ['0,15', '0.15']], '3/20 = 15/100 = 0,15.')
ACT1['5'][3]['p'] = '[[memorama]] ' + ACT1['5'][3]['p']
ACT2['5'][0] = FB('[[secuencia]] Relámpago. En 1/4 + 1/4 × 4 primero queda 1/4 + ___ → y el resultado es ___', ['1', ['1,25', '1.25', '5/4']], 'Primero la multiplicación.')
ACT2['5'][3] = UNI('[[memorama]] Relámpago. Uní cada cuenta con su resultado.', [('1/6 ÷ 1/3', '1/2'), ('1/3 + 1/3', '2/3'), ('1/2 × 1/5', '1/10'), ('4/5 − 1/5', '3/5')], 'Una regla para cada operación.')
ACT2['4'][1] = MC('[[comparar]] Tres chicos calcularon cuántos vasos de 3/10 de litro se llenan con 3 litros de limonada. ¿Quién lo resolvió bien?', ['Ema: | hizo 3 ÷ 3/10 | 10 vasos', 'Fede: | hizo 3/10 ÷ 3 | 1/10 de vaso', 'Pili: | hizo 3 × 3/10 | 9/10 de vaso'], 'Ema: | hizo 3 ÷ 3/10 | 10 vasos', 'Se divide el total por lo que lleva cada vaso.')

k = ACT2['4'][3]
k['o'] = {'ayuda': 'Pensá de qué cantidad se toma la segunda mitad.'}
k['r'] = 'La segunda mitad se calcula sobre lo que quedaba después del primer gasto, así que todavía le queda un cuarto de la plata.'

def reemplazar(act, ex):
    def f(M):
        M['act'] = act; M['examen'] = ex
    return f

solo = sys.argv[1:] or ['1', '2']
if '1' in solo: guardar('contenido/matematica-2/mision-1/mision-1.json', L1, ajustes=reemplazar(ACT1, EX1))
if '2' in solo: guardar('contenido/matematica-2/mision-2/mision-2.json', L2, ajustes=reemplazar(ACT2, EX2))
