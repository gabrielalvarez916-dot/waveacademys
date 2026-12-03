# -*- coding: utf-8 -*-
# Matemática II (Avanzado, Año 2) · Misiones 9 y 10: lección interactiva (reemplaza al PDF), 4 actividades por nivel, 4 generales, examen y carpeta nueva.
# Escrito en sesión. La carpeta se reescribe (consignas para hacer en papel, sin referirse al PDF).
import sys, random
sys.path.insert(0, 'tools/interactiva'); from armar import *

AZ = random.Random(256)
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
def cuenta(*cuentas): return m('cuenta_renglones', items=[{'nombre': n, 'pasos': [{'c': c, 't': t} for c, t in p]} for n, p in cuentas])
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
# keywords con la clave documentada (grupos de sinónimos + mínimo), no texto suelto
def KW(p, grupos, e, minimo=2, n='analizar'): return Q('keywords', p, {'ayuda': 'Escribí una o dos frases.'}, {'grupos': grupos, 'minimo': minimo}, e, n)
# memorama: la pareja k de la izquierda es la k de la derecha (sin mezclar)
def MEM(p, pares, e, n='aplicar'): return Q('matching', '[[memorama]] ' + p, {'izquierda': [a for a, _ in pares], 'derecha': [b for _, b in pares]}, {'pares': dict(pares)}, e, n)
sys.path.insert(0, 'tools'); from juegos_actividad import crucigrama, sopa, escape
def CARPETA(cons, niv, sol):
    def f(N):
        N['carpeta'] = cons; N['carpeta_nivel'] = niv; N.pop('respuestas_carpeta', None)
        N.setdefault('soluciones', {})['carpeta'] = sol
    return f

# =====================================================================================================
# MISIÓN 9 · PROBLEMAS CON ECUACIONES Y DESPEJE DE FÓRMULAS
# =====================================================================================================
L9 = {}
L9['1'] = {'temas': [
 T('Elegir la incógnita',
   m('algebra', modo='traducir'),
   m('traducir'),
   ('Incógnita', 'La incógnita es la cantidad desconocida que pregunta el problema; se la nombra con una letra y las demás cantidades se escriben a partir de ella.'),
   'Antes de escribir cualquier cuenta conviene anotar qué representa la letra, por ejemplo «x: edad de Tomás». Si otra cantidad depende de la misma, se expresa con x: cinco más que x es x + 5 y el doble es 2x. Así una sola letra alcanza para todo el problema y la ecuación sale más simple.',
   ['x: lo que cuesta un cuaderno.', 'Tres cuadernos: 3x; un cuaderno y una regla de 800: x + 800.', 'Error típico: usar la misma x para dos cantidades distintas.']),
 T('Plantear la igualdad',
   tabla('«Si al triple de un número le restás 5, obtenés 16»', ['Parte del texto', 'Se escribe', 'Por qué'], [['un número', 'x', 'es lo que no se conoce'], ['al triple le restás 5', '3x − 5', 'primero el triple, después la resta'], ['obtenés 16', '= 16', '«obtenés», «da» y «es» marcan el igual']], 'La ecuación es 3x − 5 = 16.'),
   eleg('Elegí la ecuación que plantea cada enunciado.', [
     ('El doble de un número, aumentado en 9, es 35.', ['2x + 9 = 35', '2(x + 9) = 35', 'x + 9 = 2 · 35'], 'Primero el doble y después se suma 9.'),
     ('La mitad de un número es 4 menos que el número.', ['x/2 = x − 4', 'x/2 − 4 = x', 'x − 4 = 2x'], '«4 menos que el número» es x − 4.'),
     ('La suma de un número y su siguiente es 51.', ['x + (x + 1) = 51', 'x + 1 = 51', '2x = 51 + 1'], 'El siguiente de x es x + 1.'),
     ('El triple de la diferencia entre un número y 2 es 24.', ['3(x − 2) = 24', '3x − 2 = 24', 'x − 3 · 2 = 24'], 'El triple es de toda la diferencia.')]),
   ('Plantear', 'Plantear un problema es escribir una ecuación que diga con símbolos la misma igualdad que el enunciado expresa con palabras.'),
   'Hay que encontrar en el texto las dos cantidades que se afirma que son iguales. Palabras como «es», «da», «obtenés» o «resulta» marcan dónde va el signo igual. De un lado queda lo que se hace con la incógnita y del otro, el dato. El orden de las operaciones del texto decide si hacen falta paréntesis.',
   ['«Al triple le restás 5, obtenés 16»: 3x − 5 = 16.', '«El triple de un número menos 5» también es 3x − 5.', '«El triple de la diferencia entre un número y 5»: 3(x − 5).']),
 T('Resolver y responder',
   m('ecuaciones', modo='problema'),
   m('ecuaciones_x', modo='problema'),
   ('Respuesta', 'Después de resolver la ecuación, la solución se comprueba en el enunciado y se responde con una oración completa que conteste lo que se preguntó.'),
   'Comprobar en el enunciado, y no solo en la ecuación, sirve para detectar si el planteo estaba mal: una ecuación mal escrita puede resolverse perfectamente y dar un número que no cumple el problema. Además, hay que fijarse si lo que se pide es x o una cantidad que se calcula con x.',
   ['3x − 5 = 16 → 3x = 21 → x = 7.', 'Control: el triple de 7 es 21 y 21 − 5 = 16.', 'Respuesta: «El número es 7».'])],
 'recuerda': [
  R('Incógnita', 'Es la cantidad que pregunta el problema y se la nombra con una letra antes de empezar.', 'x: edad de Tomás'),
  R('Expresar en función de x', 'Las otras cantidades del problema se escriben con la misma letra según cómo se relacionan.', 'cinco más que Tomás: x + 5'),
  R('Plantear', 'Es escribir con símbolos la igualdad que el enunciado dice con palabras, cuidando el orden de las operaciones.', '«al triple le restás 5, obtenés 16» → 3x − 5 = 16'),
  R('El igual', 'Las palabras «es», «da», «obtenés» o «resulta» indican dónde se escribe el signo igual de la ecuación.', '«… es 35» → = 35'),
  R('Responder', 'La solución se comprueba en el enunciado y se contesta con una oración que responda lo preguntado.', 'El número es 7.')]}

L9['2'] = {'temas': [
 T('Problemas de edades',
   cuenta(('Lucía tiene 6 años más que Tomás y entre los dos suman 40', [
     ('Tomás: [x] · Lucía: [x + 6]', 'Se elige la incógnita: x es la edad de Tomás. Lucía tiene 6 más: x + 6.'),
     ('[x + (x + 6)] = 40', 'Entre los dos suman 40: se suman las dos edades.'),
     ('[2x + 6 = 40] → 2x = 34', 'Se juntan las x y se resta 6 en los dos miembros.'),
     ('x = [17] · Lucía: 17 + 6 = [23]', 'Tomás tiene 17 años y Lucía 23. Control: 17 + 23 = 40.')]),
    ('La mamá tiene 30 años más que Juan; dentro de 5 años tendrá el triple que él', [
     ('Juan: [x] · mamá: [x + 30]', 'x es la edad de Juan hoy; la mamá tiene x + 30.'),
     ('Dentro de 5 años: [x + 5] y [x + 35]', 'A las dos edades se les suman los mismos 5 años.'),
     ('x + 35 = [3(x + 5)]', 'La mamá tendrá el triple que Juan: el triple de toda su edad futura, con paréntesis.'),
     ('x + 35 = 3x + 15 → [x = 10]', 'Se resta x y 15: 20 = 2x. Juan tiene 10 años y la mamá 40. Control: en 5 años, 15 y 45.')])),
   eleg('Elegí la ecuación de cada problema de edades.', [
     ('Ana tiene 4 años más que Bruno y entre los dos suman 30. (x: Bruno)', ['x + (x + 4) = 30', 'x + 4 = 30', '4x = 30'], 'Bruno tiene x y Ana, x + 4.'),
     ('Un padre tiene el triple de la edad de su hija y entre los dos suman 48. (x: la hija)', ['x + 3x = 48', '3x = 48', 'x + 3 = 48'], 'La hija tiene x y el padre, 3x.'),
     ('Sofi tiene 9 años menos que Mateo. Dentro de 2 años, Mateo tendrá el doble que Sofi. (x: Sofi)', ['x + 11 = 2(x + 2)', 'x + 9 = 2x', 'x + 11 = 2x + 2'], 'Mateo hoy tiene x + 9; en 2 años, x + 11. Sofi tendrá x + 2.'),
     ('Hace 3 años, Leo tenía la mitad que su hermana, que hoy tiene 23. (x: Leo hoy)', ['x − 3 = 20/2', 'x − 3 = 23/2', 'x = 23/2'], 'Hace 3 años la hermana tenía 20.')]),
   ('Edades relacionadas', 'En un problema de edades se elige como incógnita una de las edades y las otras se escriben a partir de ella, teniendo en cuenta cuántos años pasan.'),
   'Al pasar el tiempo, todas las personas cumplen los mismos años: si se mira el futuro, a cada edad se le suma lo mismo, y si se mira el pasado, se le resta. Conviene armar una pequeña tabla con hoy y el otro momento. Cuando una edad es el doble o el triple de otra, el factor multiplica a toda la edad, con paréntesis.',
   ['Hoy: x y x + 30. En 5 años: x + 5 y x + 35.', '«El triple que Juan» en 5 años: 3(x + 5).', 'Las edades tienen que dar números naturales.']),
 T('Problemas de dinero',
   m('balanza'),
   clas('¿La ecuación plantea bien el problema?', ['Bien planteada', 'Mal planteada'], [['3 remeras iguales y un pantalón de 9.000 cuestan 30.000: 3x + 9.000 = 30.000', 0], ['3 remeras iguales y un pantalón de 9.000 cuestan 30.000: 3(x + 9.000) = 30.000', 1], ['Gasté la mitad de lo que tenía y me quedan 4.500: x/2 = 4.500', 0], ['Gasté 2.000 y me queda la tercera parte de lo que tenía: x − 2.000 = 3x', 1], ['Pagué dos libros iguales con 10.000 y me devolvieron 1.600: 10.000 − 2x = 1.600', 0], ['Tres kilos y medio de pan a x pesos el kilo cuestan 7.000: 3x + 0,5 = 7.000', 1]]),
   ('Problemas de dinero', 'En los problemas de dinero se toma como incógnita el precio que no se conoce y se arma la ecuación sumando lo que cuesta cada cosa comprada.'),
   'Lo que se compra varias veces va multiplicado por su cantidad, y lo que se compra una sola vez se suma aparte. Si se paga con un billete grande, lo que se paga menos lo gastado es lo que devuelven. Al final conviene revisar que el precio tenga sentido: no puede ser negativo, y todo sumado tiene que dar el total.',
   ['4 entradas y un helado: 4x + 1.500 = 13.500.', 'Cada entrada: 12.000 ÷ 4 = 3.000.', 'Error típico: 4(x + 1.500), como si hubiera cuatro helados.']),
 T('Repartos desiguales',
   cuenta(('Repartir 3.600 pesos entre dos hermanos: uno recibe el triple que el otro', [
     ('Partes: [x] y [3x]', 'Se llama x a la parte más chica; la otra es el triple, 3x.'),
     ('[x + 3x] = 3.600', 'Las dos partes juntas forman todo lo que se reparte.'),
     ('4x = 3.600 → x = [900]', 'Se juntan las x: 4x. Se divide por 4.'),
     ('900 y [3 · 900 = 2.700]', 'Un hermano recibe 900 y el otro 2.700. Control: 900 + 2.700 = 3.600.')]),
    ('Repartir 50 figuritas: Bea recibe 6 más que Ciro y Ale el doble que Ciro', [
     ('Ciro: [x] · Bea: [x + 6] · Ale: [2x]', 'Conviene que x sea la parte con la que se comparan las otras dos: la de Ciro.'),
     ('x + (x + 6) + 2x = 50 → [4x + 6 = 50]', 'Se suman las tres partes y se reducen.'),
     ('4x = 44 → x = [11]', 'Ciro recibe 11, Bea 17 y Ale 22. Control: 11 + 17 + 22 = 50.')])),
   unir('Uní cada reparto con lo que recibe la parte más chica.', [('120 entre dos: una parte es el doble de la otra', '40'), ('120 entre dos: una parte tiene 20 más que la otra', '50'), ('120 entre tres: cada parte tiene 10 más que la anterior', '30'), ('120 entre dos: una parte es el quíntuple de la otra', '20')], [('90 entre dos: una parte es el doble de la otra', '30'), ('90 entre dos: una parte tiene 10 más que la otra', '40'), ('90 entre tres: cada parte tiene 3 más que la anterior', '27'), ('90 entre dos: una parte es el cuádruple de la otra', '18')]),
   ('Reparto desigual', 'En un reparto desigual las partes no son iguales: se llama x a la parte con la que se comparan las demás y la suma de todas las partes es el total.'),
   'Elegir bien la incógnita simplifica la ecuación: si una parte es el triple de otra, conviene que x sea la más chica, así no aparecen fracciones. Cada relación del enunciado se traduce en una expresión con x. Después de resolver hay que calcular todas las partes, porque la pregunta suele pedirlas, y controlar que sumen el total.',
   ['Triple: x y 3x. Seis más: x y x + 6.', 'x + 3x = 3.600 → x = 900.', 'Respuesta completa: 900 y 2.700.'])],
 'recuerda': [
  R('Edades en el tiempo', 'Con el paso del tiempo, a todas las edades se les suma o se les resta la misma cantidad de años.', 'hoy x y x + 30; en 5 años x + 5 y x + 35'),
  R('Factor con paréntesis', 'Cuando una edad futura es el doble o el triple de otra, el factor multiplica a toda la expresión.', '3(x + 5)'),
  R('Dinero', 'Lo que se compra varias veces se multiplica por la cantidad y lo que se compra una vez se suma.', '4x + 1.500 = 13.500'),
  R('Reparto desigual', 'Se llama x a la parte con la que se comparan las demás y todas juntas suman el total.', 'x + 3x = 3.600'),
  R('Controlar', 'Las partes o edades encontradas se comprueban en el enunciado: tienen que sumar el total y tener sentido.', '900 + 2.700 = 3.600')]}

L9['3'] = {'temas': [
 T('Qué es despejar',
   m('ecuaciones2', modo='despejar'),
   unir('Uní cada caso con el dato que falta. Despejá primero.', [('Rectángulo: A = 48 cm², b = 8 cm → h', '6 cm'), ('Rectángulo: A = 75 cm², h = 5 cm → b', '15 cm'), ('Triángulo: A = 30 cm², b = 12 cm → h', '5 cm'), ('Triángulo: A = 42 cm², h = 7 cm → b', '12 cm')], [('Rectángulo: A = 63 cm², b = 9 cm → h', '7 cm'), ('Triángulo: A = 24 cm², b = 6 cm → h', '8 cm'), ('Prisma: V = 120 cm³, Ab = 20 cm² → h', '6 cm'), ('Triángulo: A = 45 cm², h = 10 cm → b', '9 cm')]),
   ('Despejar', 'Despejar una letra en una fórmula es dejarla sola en un miembro, haciendo en los dos miembros las operaciones inversas de las que la acompañan.'),
   'Es lo mismo que resolver una ecuación, pero con letras en lugar de números. Si la letra buscada está multiplicada, se divide; si está dividida, se multiplica. El resultado es una fórmula nueva que permite calcular esa letra directamente cada vez que se conocen las demás.',
   ['A = b · h → h = A ÷ b.', 'A = b · h / 2 → b = 2A ÷ h.', 'Prisma: V = Ab · h → h = V ÷ Ab (Ab es el área de la base).']),
 T('Despejar en dos pasos',
   m('ecuaciones', modo='inversa'),
   eleg('Elegí el despeje correcto.', [
     ('P = 2a + 2b, despejar b', ['b = (P − 2a) / 2', 'b = P − 2a / 2', 'b = (P + 2a) / 2'], 'Primero se resta 2a y después se divide todo por 2.'),
     ('P = 4l, despejar l', ['l = P / 4', 'l = P − 4', 'l = 4P'], 'La l está multiplicada por 4.'),
     ('P = a + b + c, despejar c', ['c = P − a − b', 'c = P + a + b', 'c = P / (a + b)'], 'Se restan a y b.'),
     ('P = 2a + b, despejar b', ['b = P − 2a', 'b = (P − a) / 2', 'b = P / 2a'], 'La b está sola sumando: se resta 2a.')]),
   ('Orden del despeje', 'Cuando la letra buscada tiene varias operaciones encima, se deshacen en orden inverso: primero las sumas y restas, y después las multiplicaciones y divisiones.'),
   'Es el orden contrario al de la jerarquía, porque se está desarmando la cuenta desde afuera hacia adentro. Al dividir un miembro que tiene una resta, la división afecta a toda la resta: por eso va entre paréntesis. Un error frecuente es dividir solo una parte.',
   ['P = 2a + 2b → 2a = P − 2b → a = (P − 2b) / 2.', 'Error típico: a = P − 2b / 2.', 'Con P = 30 y b = 6: a = 9.']),
 T('Despejar primero o reemplazar primero',
   tabla('Rectángulo de perímetro 46 cm y base 15 cm: ¿altura?', ['Camino', 'Cuentas', 'Resultado'], [['Reemplazar y resolver', '46 = 2 · 15 + 2h → 16 = 2h', 'h = 8 cm'], ['Despejar y reemplazar', 'h = (P − 2b) / 2 = (46 − 30) / 2', 'h = 8 cm'], ['Control', '2 · 15 + 2 · 8 = 46', 'cumple']], 'Los dos caminos dan lo mismo; despejar conviene si hay que calcular muchas veces.'),
   clas('¿El cálculo con la fórmula está bien hecho?', ['Está bien', 'Está mal'], [['A = 40 cm², b = 8 cm → h = 40 ÷ 8 = 5 cm', 0], ['A = 40 cm², b = 8 cm → h = 40 · 8 = 320 cm', 1], ['Triángulo, A = 20 cm², b = 5 cm → h = 2 · 20 ÷ 5 = 8 cm', 0], ['Triángulo, A = 20 cm², b = 5 cm → h = 20 ÷ 5 = 4 cm', 1], ['P = 36 cm, b = 10 cm → a = (36 − 20) ÷ 2 = 8 cm', 0], ['P = 36 cm, b = 10 cm → a = 36 − 20 ÷ 2 = 26 cm', 1]]),
   ('Reemplazar los datos', 'Para calcular un dato desconocido con una fórmula se pueden reemplazar los datos y resolver la ecuación, o despejar primero y reemplazar después.'),
   'Los dos caminos llegan al mismo número. Reemplazar primero es práctico para un solo cálculo; despejar primero conviene cuando la misma fórmula se usa muchas veces con distintos datos. En los dos casos el resultado lleva su unidad: un área en centímetros cuadrados dividida por centímetros da centímetros.',
   ['46 = 30 + 2h → h = 8 cm.', 'h = (46 − 30) / 2 = 8 cm.', 'cm² ÷ cm = cm.'])],
 'recuerda': [
  R('Despejar', 'Es dejar sola una letra de la fórmula haciendo en los dos miembros las operaciones inversas.', 'A = b · h → h = A ÷ b'),
  R('Multiplicada o dividida', 'Si la letra está multiplicada se divide, y si está dividida se multiplica en los dos miembros.', 'A = b · h / 2 → b = 2A ÷ h'),
  R('Orden inverso', 'Primero se deshacen las sumas y restas, y recién después las multiplicaciones y las divisiones.', 'a = (P − 2b) / 2'),
  R('Paréntesis', 'Al dividir un miembro que tiene una resta, la división afecta a toda la resta, que va entre paréntesis.', '(46 − 30) / 2 = 8'),
  R('Unidades', 'El resultado de una fórmula lleva su unidad, que se obtiene operando también con las unidades de los datos.', 'cm² ÷ cm = cm')]}

L9['4'] = {'temas': [
 T('Fórmulas con un producto',
   m('ecuaciones2', modo='despejar'),
   m('ecuaciones2_x', modo='despejar'),
   ('Fórmula física', 'Una fórmula física relaciona magnitudes medidas, como distancia, tiempo o fuerza, y cada letra representa una cantidad con su unidad.'),
   'En fórmulas como d = v · t o W = F · d, la magnitud buscada está multiplicada por otra; para despejarla se dividen los dos miembros por esa otra. La fórmula despejada sirve para cualquier dato: con una distancia de 120 km y una velocidad de 60 km/h, el viaje dura 2 horas.',
   ['d = v · t → t = d ÷ v.', 'W = F · d → d = W ÷ F: 200 J ÷ 40 N = 5 m.', 'W = F · d → F = W ÷ d: 300 J ÷ 6 m = 50 N.']),
 T('Las unidades al despejar',
   cuenta(('v = v₀ + a · t con v = 30 m/s, v₀ = 10 m/s y t = 5 s', [
     ('[v − v₀] = a · t', 'Para hallar la aceleración, primero se resta v₀ en los dos miembros, como en cualquier despeje en dos pasos.'),
     ('a = [(30 − 10) ÷ 5]', 'Después se divide por t. Se pueden restar 30 y 10 porque tienen la misma unidad, m/s.'),
     ('a = 20 m/s [÷ 5 s]', 'La unidad también se divide: metros por segundo, dividido segundos.'),
     ('a = 4 [m/s²]', 'Queda 4 m/s²: la velocidad aumenta 4 m/s en cada segundo.')])),
   unir('Uní cada despeje con la unidad del resultado.', [('t = d ÷ v, con d en km y v en km/h', 'horas'), ('m = ρ · V, con ρ en g/cm³ y V en cm³', 'gramos'), ('d = W ÷ F, con W en J y F en N', 'metros'), ('a = (v − v₀) ÷ t, con v en m/s y t en s', 'm/s²')], [('v = d ÷ t, con d en m y t en s', 'm/s'), ('V = m ÷ ρ, con m en g y ρ en g/cm³', 'cm³'), ('h = A ÷ b, con A en cm² y b en cm', 'cm'), ('F = W ÷ d, con W en J y d en m', 'newtons')]),
   ('Unidades', 'Al despejar y calcular, las unidades se operan igual que los números, y solo se pueden sumar o restar cantidades que tienen la misma unidad.'),
   'Las unidades funcionan como control: si un tiempo sale en kilómetros, hubo un error en el despeje. Antes de reemplazar conviene que los datos estén en unidades compatibles, por ejemplo la distancia en metros y la velocidad en metros por segundo. Una magnitud como la aceleración tiene una unidad compuesta, que sale de operar las otras.',
   ['km ÷ (km/h) = h.', '(m/s) ÷ s = m/s².', 'Error típico: restar 30 m/s menos 10 s.']),
 T('Fórmulas con una división',
   tabla('ρ = m / V · despejar m y V', ['Se busca', 'Qué se hace', 'Fórmula'], [['m (está dividida por V)', 'multiplicar los dos miembros por V', 'm = ρ · V'], ['V (está en el denominador)', 'multiplicar por V y después dividir por ρ', 'V = m / ρ'], ['Con números', 'ρ = 3 g/cm³ y V = 12 cm³', 'm = 3 · 12 = 36 g']], 'Si la letra buscada está abajo, primero se la sube multiplicando.'),
   m('ecuaciones2_x', modo='densidad'),
   ('Letra que divide', 'Cuando la magnitud buscada está dividiendo, como la masa en ρ = m / V, se multiplican los dos miembros por el divisor para despejarla.'),
   'La densidad indica cuánta masa hay en cada centímetro cúbico de un material. Si se conocen la densidad y el volumen, multiplicando se obtiene la masa. Si lo que falta es el volumen, que está en el denominador, primero se multiplica por V para sacarlo de abajo y después se divide por ρ.',
   ['ρ = m / V → m = ρ · V.', 'ρ = 3 g/cm³ y V = 12 cm³: m = 36 g.', 'Para el volumen: V = m / ρ.'])],
 'recuerda': [
  R('Fórmula física', 'Relaciona magnitudes medidas y cada letra representa una cantidad que tiene su propia unidad.', 'd = v · t'),
  R('Despejar un factor', 'Si la magnitud buscada está multiplicada por otra, se dividen los dos miembros por esa otra.', 't = d ÷ v'),
  R('Unidad compuesta', 'Al despejar, las unidades se dividen o multiplican igual que los números y pueden formar una unidad nueva.', '(m/s) ÷ s = m/s²'),
  R('Letra que divide', 'Si la magnitud buscada está en el numerador de una división, se multiplica por el divisor.', 'm = ρ · V'),
  R('Unidades', 'Las unidades se operan igual que los números y el resultado debe quedar en la unidad de la magnitud.', 'km ÷ (km/h) = h')]}

ACT9 = {
'1': [
 MEM('Uní cada enunciado con su ecuación.', [('El doble de un número más 5 es 23', '2x + 5 = 23'), ('El doble de un número más 5 es 23 menos el número', '2x + 5 = 23 − x'), ('La tercera parte de un número es 8', 'x/3 = 8'), ('Un número y su doble suman 27', 'x + 2x = 27')], 'Cada parte del texto se traduce en orden: el doble es 2x, la tercera parte es x/3, y «suman» junta las dos cantidades.'),
 FB('[[secuencia]] «Si a un número le sumás 12 y al resultado lo multiplicás por 3, obtenés 51». Planteo: 3(x + ___) = 51 → x + 12 = ___ → el número es 5', ['12', '17'], 'Primero se suma 12 y después se multiplica, por eso va el paréntesis: 3(x + 12) = 51. Se divide por 3: x + 12 = 17 y x = 5.'),
 TAP('[[error]] Mora planteó «el cuádruple de la suma de un número y 3 es 44». Tocá la línea que tiene el error.', ['x es el número', 'La suma es x + 3', 'El cuádruple de la suma: 4x + 3 = 44', 'Entonces 4x = 41'], 2, 'El cuádruple es de toda la suma: 4(x + 3) = 44, o sea 4x + 12 = 44 y x = 8.'),
 NUM('[[problema]] Pensé un número, le resté 7, multipliqué el resultado por 5 y obtuve 60. ¿Qué número pensé?', 19, '5(x − 7) = 60 → x − 7 = 12 → x = 19. Control: 19 − 7 = 12 y 12 · 5 = 60.', 'analizar')],
'2': [
 NUM('[[problema]] Una tía tiene 28 años más que su sobrino. Dentro de 4 años tendrá el triple de la edad que tendrá él. ¿Cuántos años tiene hoy el sobrino?', 10, 'Sobrino x y tía x + 28. En 4 años: x + 32 = 3(x + 4) → x + 32 = 3x + 12 → 20 = 2x → x = 10. Control: en 4 años, 14 y 42.', 'analizar'),
 MC('[[comparar]] «Compré 5 cuadernos iguales y una mochila de 18.000 y gasté 30.500». ¿Quién lo planteó bien?', ['Iara: | 5x + 18.000 = 30.500 | cada cuaderno, 2.500', 'Tobías: | 5(x + 18.000) = 30.500 | no se puede', 'Uma: | x + 18.000 = 30.500 | cada cuaderno, 12.500'], 'Iara: | 5x + 18.000 = 30.500 | cada cuaderno, 2.500', 'Solo los cuadernos se repiten cinco veces; la mochila se suma una vez. 5x = 12.500 y x = 2.500.', 'error'),
 ORD('[[etapas]] Ordená los pasos para repartir 2.000 pesos entre dos personas si una recibe 400 más que la otra.', ['Llamar x a la parte más chica', 'Escribir la otra parte como x + 400', 'Plantear x + (x + 400) = 2.000', 'Resolver: 2x = 1.600 y x = 800', 'Responder: 800 y 1.200 pesos'], 'Se elige la incógnita, se escriben las partes, se plantea que suman el total, se resuelve y se responden las dos partes.', 'aplicar'),
 CLA('[[esquema]] Juan tiene x años y su prima, 4 más. Ubicá cada expresión en el momento que describe.', ['Hoy', 'Dentro de 3 años', 'Hace 2 años'], [('x + 4 (la prima)', 0), ('x (Juan)', 0), ('x + 3 (Juan)', 1), ('x + 7 (la prima)', 1), ('x − 2 (Juan)', 2), ('x + 2 (la prima)', 2)], 'Hoy: x y x + 4. Se suma 3 a cada edad para el futuro y se resta 2 para el pasado.')],
'3': [
 NUM('[[simulador:Base (cm),2,12,1;Altura h = 48 ÷ base,48/x,cm]] Un rectángulo tiene 48 cm² de área. Mové la base y mirá cómo cambia la altura. ¿Cuánto mide la altura si la base mide 6 cm?', 8, 'De A = b · h se despeja h = A ÷ b = 48 ÷ 6 = 8 cm.'),
 TAP('[[error]] Nahuel despejó b en A = b · h / 2. Tocá la línea que tiene el error.', ['A = b · h / 2', 'Multiplico por 2: 2A = b · h', 'Divido por h: b = 2A · h'], 2, 'Para sacar la h que multiplica a b se divide: b = 2A ÷ h.'),
 MS('Marcá todos los despejes correctos.', ['P = 4l → l = P / 4', 'A = b · h → b = A / h', 'P = 2a + 2b → a = (P − 2b) / 2', 'V = Ab · h → h = V · Ab', 'P = 2a + b → b = P / 2a', 'A = b · h / 2 → h = A / 2b'], ['P = 4l → l = P / 4', 'A = b · h → b = A / h', 'P = 2a + 2b → a = (P − 2b) / 2'], 'h = V / Ab; b = P − 2a; h = 2A / b. En cada caso se hacen las operaciones inversas, en orden.', 'analizar'),
 MC('[[comparar]] Un rectángulo tiene 50 cm de perímetro y 9 cm de base. ¿Quién calculó bien la altura?', ['Paz: | h = (50 − 18) / 2 | 16 cm', 'Gael: | h = 50 − 18 / 2 | 41 cm', 'Lu: | h = 50 / 2 − 9 · 2 | 7 cm'], 'Paz: | h = (50 − 18) / 2 | 16 cm', 'De P = 2b + 2h: 2h = 50 − 18 = 32 y h = 16 cm. La resta va entre paréntesis antes de dividir.', 'error')],
'4': [
 FB('[[secuencia]] Despejá la aceleración en v = v₀ + a · t con v = 26 m/s, v₀ = 6 m/s y t = 4 s. Resto v₀: a · t = ___ → divido por t: a = ___ m/s²', ['20', '5'], '26 − 6 = 20 y 20 ÷ 4 = 5 m/s².'),
 UNI('[[causas]] Uní cada cambio con lo que provoca, si lo demás queda igual.', [('Con la misma distancia, se va más rápido', 'se tarda menos tiempo'), ('Con el mismo volumen, el material es más denso', 'la masa es mayor'), ('Con la misma fuerza, se recorre más distancia', 'el trabajo es mayor'), ('Con la misma masa, el volumen es mayor', 'la densidad es menor')], 't = d ÷ v baja si v sube; m = ρ · V sube con ρ; W = F · d sube con d; ρ = m ÷ V baja si V sube.', 'analizar'),
 NUM('[[problema]] Una pieza de aluminio tiene una densidad de 2,7 g/cm³ y un volumen de 20 cm³. ¿Cuál es su masa en gramos?', 54, 'De ρ = m / V se despeja m = ρ · V = 2,7 · 20 = 54 g.'),
 TF('Si d = v · t, para calcular el tiempo se hace t = v ÷ d.', 'Falso', 'La t está multiplicada por v, así que se divide la distancia por la velocidad: t = d ÷ v.', 'error')],
'5': [
 escape(NUM('Relámpago. El triple de un número menos 4 es 26. ¿Cuál es el número?', 10, '3x − 4 = 26 → 3x = 30 → x = 10.')),
 crucigrama([('INCOGNITA', 'Cantidad desconocida que pregunta el problema'), ('PLANTEAR', 'Escribir la ecuación que dice el enunciado'), ('DESPEJAR', 'Dejar sola una letra en una fórmula'), ('DENSIDAD', 'Masa dividida por volumen'), ('REPARTO', 'Problema en el que un total se divide en partes')], 'Completá el crucigrama de los problemas y las fórmulas.', 'Son las palabras clave de la misión.', 'recordar'),
 MEM('Relámpago. Uní cada fórmula con su despeje.', [('d = v · t, despejar v', 'v = d / t'), ('A = b · h, despejar h', 'h = A / b'), ('ρ = m / V, despejar m', 'm = ρ · V'), ('P = 4l, despejar l', 'l = P / 4')], 'Si la letra está multiplicada se divide y si está dividiendo se multiplica.'),
 MC('Relámpago. Dos hermanos suman 21 años y uno tiene el doble que el otro. ¿Cuántos tiene el menor?', ['7', '10,5', '14'], '7', 'x + 2x = 21 → x = 7. El mayor tiene 14.', 'aplicar')]}

EX9 = [
 [1, MC('¿Qué ecuación plantea «la mitad de un número, más 6, es igual al número menos 2»?', ['x/2 + 6 = x − 2', '(x + 6)/2 = x − 2', 'x/2 + 6 = 2 − x', '2x + 6 = x − 2'], 'x/2 + 6 = x − 2', 'Primero la mitad y después se suma 6; del otro lado, el número menos 2.')],
 [1, NUM('El cuádruple de un número, disminuido en 9, es igual a 35. ¿Cuál es el número?', 11, '4x − 9 = 35 → 4x = 44 → x = 11.')],
 [1, KW('Un compañero planteó «el doble de la suma de un número y 4 es 30» como 2x + 4 = 30. Explicá el error.', [['parentesis', 'paréntesis', 'toda la suma', 'suma entera', '2(x'], ['2(x + 4)', 'doble de toda', 'multiplic*', '2x + 8', '11']], 'El doble es de toda la suma: hay que escribir 2(x + 4) = 30, que da 2x + 8 = 30 y x = 11.', 1, 'error')],
 [2, NUM('Valen tiene 8 años más que Ciro y entre los dos suman 44. ¿Cuántos años tiene Ciro?', 18, 'x + (x + 8) = 44 → 2x = 36 → x = 18. Valen tiene 26.')],
 [2, ORD('Ordená los pasos para resolver: «3 empanadas iguales y una gaseosa de 2.400 cuestan 6.300; ¿cuánto cuesta cada empanada?».', ['Llamar x al precio de una empanada', 'Plantear 3x + 2.400 = 6.300', 'Restar 2.400: 3x = 3.900', 'Dividir por 3: x = 1.300', 'Responder: cada empanada cuesta 1.300 pesos'], 'Incógnita, planteo, resolución y respuesta con la unidad.', 'aplicar')],
 [2, MC('Repartí 72 figuritas entre Pía y Teo de modo que Teo recibió el triple que Pía. ¿Cuántas recibió Teo?', ['54', '18', '24', '48'], '54', 'x + 3x = 72 → x = 18 para Pía y 3 · 18 = 54 para Teo. 18 es la parte de Pía, no la de Teo.', 'analizar')],
 [2, TF('En un problema de edades, si se mira dentro de 6 años, solo se le suman 6 a la persona más joven.', 'Falso', 'Todas las personas cumplen los mismos años: se suman 6 a cada edad.', 'error')],
 [3, SA('Despejá h en A = b · h / 2. Escribí la fórmula.', ['h = 2A/b', 'h=2A/b', 'h = 2A / b', 'h = 2 · A / b', 'h=2·A/b', 'h = 2A ÷ b'], 'Se multiplica por 2: 2A = b · h. Se divide por b: h = 2A / b.')],
 [3, NUM('Un rectángulo tiene 62 cm de perímetro y su base mide 18 cm. ¿Cuánto mide la altura en cm?', 13, 'De P = 2b + 2h: 2h = 62 − 36 = 26 y h = 13 cm.')],
 [3, TAP('Lara despejó a en P = 2a + 2b. Tocá la primera línea que tiene un error.', ['P = 2a + 2b', 'P − 2b = 2a', 'a = P − 2b / 2'], 2, 'Se divide todo el miembro por 2: a = (P − 2b) / 2. Sin paréntesis solo se divide el 2b.')],
 [4, NUM('Un auto recorre 270 km a 90 km/h. ¿Cuántas horas tarda?', 3, 'De d = v · t: t = d ÷ v = 270 ÷ 90 = 3 h.')],
 [4, NUM('Con v = v₀ + a · t, si v = 34 m/s, v₀ = 4 m/s y t = 6 s, ¿cuánto vale la aceleración en m/s²?', 5, 'a = (v − v₀) / t = (34 − 4) / 6 = 5 m/s².', 'analizar')],
 [4, KW('Explicá cómo se despeja el volumen en ρ = m / V.', [['multiplic*'], ['divid*', 'm / ρ', 'm/ρ', 'm ÷ ρ']], 'Se multiplican los dos miembros por V: ρ · V = m. Después se divide por ρ: V = m / ρ.', 2, 'analizar')]]

CAR9 = {
 '1': CARPETA(['Planteá la ecuación de cada enunciado: a) el quíntuple de un número menos 8 es 42; b) la tercera parte de un número, más 5, es 11; c) un número más su siguiente es 37.',
               'Resolvé las tres ecuaciones anteriores y escribí la respuesta de cada una con una oración.',
               '«Si a un número le restás 6 y al resultado lo dividís por 4, obtenés 9». Planteá, resolvé y comprobá en el enunciado.',
               'Un compañero planteó «el doble de la diferencia entre un número y 5 es 18» como 2x − 5 = 18. Explicá su error y resolvé bien.'],
              ['aplicar', 'aplicar', 'analizar', 'error'],
              ['a) 5x − 8 = 42. b) x/3 + 5 = 11. c) x + (x + 1) = 37.', 'a) x = 10: el número es 10. b) x = 18: el número es 18. c) x = 18: los números son 18 y 19.', '(x − 6) / 4 = 9 → x − 6 = 36 → x = 42. Control: 42 − 6 = 36 y 36 ÷ 4 = 9.', 'El doble es de toda la diferencia: 2(x − 5) = 18 → x − 5 = 9 → x = 14.']),
 '2': CARPETA(['Una madre tiene 26 años más que su hija y entre las dos suman 54. ¿Qué edad tiene cada una?',
               'Compré 6 lapiceras iguales y un cuaderno de 4.200 pesos y gasté 9.000. ¿Cuánto cuesta cada lapicera?',
               'Repartí 3.900 pesos entre tres amigos: el segundo recibe el doble que el primero y el tercero, 300 más que el segundo. ¿Cuánto recibe cada uno?',
               'Para «Tomi tiene 5 años más que Bauti; dentro de 3 años sumarán 41», un compañero planteó x + x + 5 = 41. Explicá qué olvidó y resolvé bien.'],
              ['aplicar', 'aplicar', 'analizar', 'error'],
              ['x + (x + 26) = 54 → x = 14. La hija tiene 14 y la madre 40.', '6x + 4.200 = 9.000 → 6x = 4.800 → x = 800 pesos.', 'x + 2x + (2x + 300) = 3.900 → 5x = 3.600 → x = 720. Reciben 720, 1.440 y 1.740 pesos.', 'Olvidó sumar los 3 años a cada uno: (x + 3) + (x + 8) = 41 → 2x = 30 → x = 15. Bauti tiene 15 y Tomi 20.']),
 '3': CARPETA(['Despejá la letra indicada: a) h en A = b · h; b) b en A = b · h / 2; c) l en P = 4l.',
               'Un triángulo tiene 36 cm² de área y 9 cm de base. Calculá su altura.',
               'Despejá b en P = 2a + 2b y usá la fórmula para calcular b cuando P = 40 cm y a = 12 cm. Controlá con la fórmula original.',
               'Un compañero calculó la altura de un rectángulo de área 56 cm² y base 7 cm haciendo 56 · 7 = 392 cm. Explicá el error y corregilo.'],
              ['aplicar', 'aplicar', 'analizar', 'error'],
              ['a) h = A / b. b) b = 2A / h. c) l = P / 4.', 'h = 2A / b = 72 / 9 = 8 cm.', 'b = (P − 2a) / 2 = (40 − 24) / 2 = 8 cm. Control: 2 · 12 + 2 · 8 = 40.', 'La h está multiplicada por la base, así que se divide: h = 56 ÷ 7 = 8 cm.']),
 '4': CARPETA(['Despejá t en d = v · t y calculá cuánto tarda un ciclista en recorrer 45 km a 15 km/h.',
               'Un cuerpo tiene una densidad de 8 g/cm³ y una masa de 120 g. Despejá V en ρ = m / V y calculá su volumen.',
               'Con v = v₀ + a · t, un auto pasa de 5 m/s a 29 m/s en 8 s. Despejá a y calculala con su unidad.',
               'Un compañero despejó a en v = v₀ + a · t como a = v − v₀ / t. Explicá el error con un ejemplo numérico.'],
              ['aplicar', 'aplicar', 'analizar', 'error'],
              ['t = d / v = 45 / 15 = 3 h.', 'V = m / ρ = 120 / 8 = 15 cm³.', 'a = (v − v₀) / t = 24 / 8 = 3 m/s².', 'Falta el paréntesis: se divide toda la resta. Con v = 29, v₀ = 5 y t = 8: (29 − 5) / 8 = 3, pero 29 − 5/8 da casi 28,4.'])}
