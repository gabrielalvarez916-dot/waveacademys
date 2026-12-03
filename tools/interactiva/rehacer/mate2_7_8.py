# -*- coding: utf-8 -*-
# Matemática II (Avanzado, Año 2) · Misiones 7 y 8: lección interactiva (reemplaza al PDF), 4 actividades por nivel, 4 generales, examen y carpeta nueva.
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
# MISIÓN 7 · EXPRESIONES ALGEBRAICAS
# =====================================================================================================
L7 = {}
L7['1'] = {'temas': [
 T('Letras que representan números',
   m('patron_figuras'),
   eleg('Elegí la expresión que da la cantidad pedida para cualquier valor de n.', [
     ('Ruedas que hay en n autos', ['4n', 'n + 4', '4 + n + n'], 'Cada auto suma 4 ruedas.'),
     ('Patas de n arañas', ['8n', 'n + 8', '8 − n'], 'Cada araña tiene 8 patas.'),
     ('Edad de Lía dentro de 5 años, si hoy tiene n', ['n + 5', '5n', 'n − 5'], 'Pasan 5 años: se suma.'),
     ('Precio de n cuadernos de 900 pesos más una birome de 300', ['900n + 300', '300n + 900', '1.200n'], 'Lo que se repite va multiplicado por n.')]),
   ('Expresión algebraica', 'Una expresión algebraica combina números y letras con operaciones; cada letra, llamada variable, ocupa el lugar de un número que puede cambiar.'),
   'Usar una letra permite escribir una regla general en lugar de hacer una cuenta distinta para cada caso. Con una sola fórmula se calcula la cantidad para cualquier valor, y además se ve de un vistazo qué parte se repite y qué parte queda fija.',
   ['Lo que se repite por cada unidad va multiplicado por la letra: 4n.', 'Lo que aparece una sola vez se suma aparte: 3n + 1.', 'Entre un número y una letra no se escribe el signo ×: 3 · n = 3n.']),
 T('Del lenguaje coloquial al algebraico',
   m('algebra', modo='traducir'),
   m('traducir'),
   ('Traducir', 'Traducir al lenguaje algebraico es reemplazar las palabras de un enunciado por números, letras y signos que dicen exactamente lo mismo.'),
   'Cada palabra tiene su operación: doble y triple son multiplicar, aumentado en es sumar, disminuido en es restar, mitad y cuarta parte son dividir, y cuadrado es elevar a 2. El orden importa: cuando una operación afecta a toda una suma, esa suma va entre paréntesis.',
   ['El siguiente de un número es x + 1 y el anterior, x − 1.', 'El doble de un número, más 3: 2x + 3.', 'El doble de la suma de un número y 3: 2(x + 3).']),
 T('Valor numérico',
   m('valor_numerico'),
   m('valor_numerico_x'),
   ('Valor numérico', 'El valor numérico de una expresión algebraica es el número que se obtiene al reemplazar cada letra por un valor dado y resolver las operaciones.'),
   'La misma letra vale lo mismo en toda la expresión, y si hay varias letras, cada una recibe su propio valor. Después del reemplazo se respeta la jerarquía: primero paréntesis y potencias, después multiplicaciones y divisiones, al final sumas y restas. Los valores negativos se escriben entre paréntesis para no confundir los signos.',
   ['3x con x = 4 es 3 · 4 = 12, nunca 34.', 'x² + 1 con x = −3: (−3)² + 1 = 10.', '2a − b con a = 5 y b = 3: 10 − 3 = 7.'])],
 'recuerda': [
  R('Variable', 'Es una letra que ocupa el lugar de un número que puede tomar distintos valores en una misma situación.', 'n en 4n'),
  R('Expresión algebraica', 'Es una combinación de números y letras unidos por operaciones que sirve para escribir una regla general.', '3n + 1'),
  R('Traducir', 'Consiste en pasar cada parte de un enunciado en palabras a su operación con números y letras.', 'el doble de la suma de x y 3 → 2(x + 3)'),
  R('Valor numérico', 'Es el resultado que se obtiene al reemplazar las letras por números y resolver respetando la jerarquía.', '3x + 2 con x = 4 → 14'),
  R('Valores negativos', 'Al reemplazar una letra por un número negativo se lo escribe entre paréntesis para respetar los signos.', 'x² con x = −3 → (−3)² = 9')]}

L7['2'] = {'temas': [
 T('Partes de un monomio',
   m('monomio'),
   eleg('Elegí la respuesta correcta para cada monomio.', [
     ('Coeficiente de −7x³y', ['−7', '7', '3'], 'Es el número, con su signo.'),
     ('Grado de 4a²b³', ['5', '6', '2'], 'Sumá los exponentes de todas las letras.'),
     ('Parte literal de 9m⁴', ['m⁴', '9m', '4'], 'Son las letras con sus exponentes.'),
     ('Coeficiente de x²', ['1', '2', '0'], 'Si no se ve un número, hay un 1.')]),
   ('Monomio', 'Un monomio es una expresión formada por un número, el coeficiente, multiplicado por una o más letras con exponentes naturales, la parte literal.'),
   'El grado de un monomio es la suma de los exponentes de todas sus letras, y una letra sin exponente escrito tiene exponente 1. Cuando no aparece un número delante, el coeficiente es 1, y si solo hay un signo menos, es −1. Un número solo, sin letras, también es un monomio, de grado 0.',
   ['En −5x²y el coeficiente es −5 y la parte literal, x²y.', 'Grado de −5x²y: 2 + 1 = 3.', 'En −ab el coeficiente es −1 y el grado es 2.']),
 T('Monomios semejantes',
   tabla('¿Son semejantes?', ['Monomios', 'Parte literal', '¿Semejantes?'], [['4x²y y −9x²y', 'x²y en los dos', 'Sí'], ['3x² y 3x³', 'x² y x³', 'No: cambia el exponente'], ['7ab y 2ba', 'ab y ba', 'Sí: el orden no importa'], ['5x y 5y', 'x e y', 'No: cambia la letra']], 'Mirá solo las letras y sus exponentes: el coeficiente no decide.'),
   clas('¿Son semejantes?', ['Semejantes', 'No semejantes'], [['6x² y −x²', 0], ['2x y 2x²', 1], ['−3ab y 8ba', 0], ['4y y 4', 1], ['x³y y 5x³y', 0], ['7xy² y 7x²y', 1]]),
   ('Monomios semejantes', 'Dos monomios son semejantes cuando tienen exactamente la misma parte literal, es decir, las mismas letras elevadas a los mismos exponentes.'),
   'El coeficiente no importa para decidirlo: 3x² y −8x² son semejantes aunque sus números sean muy distintos. En cambio, basta que cambie un exponente o una letra para que dejen de serlo. Reconocerlos es el primer paso para simplificar, porque solo los semejantes se pueden juntar en uno.',
   ['x²y y yx² son semejantes: el orden de las letras no cambia el producto.', '2x y 2x² no son semejantes: cambia el exponente.', 'Los números sin letra son semejantes entre sí.']),
 T('Sumar y restar monomios semejantes',
   m('terminos_semejantes'),
   m('reducir_terminos'),
   ('Reducir', 'Reducir términos semejantes es sumar o restar sus coeficientes, con su signo, y dejar sin cambios la parte literal que comparten.'),
   'Funciona como contar objetos iguales: tres x más cinco x son ocho x, de la misma manera que tres manzanas más cinco manzanas son ocho manzanas. Por eso el exponente no se modifica al sumar. Los términos que no son semejantes quedan separados por su signo, porque no se pueden juntar en uno solo.',
   ['3x + 5x = 8x, y no 8x².', '6x² − 9x² = −3x².', '4x + 2x² − x = 3x + 2x²: el 2x² queda aparte.']),
 T('Multiplicar monomios',
   cuenta(('(−3x²) · (5x⁴)', [
     ('[(−3) · 5] · x² · x⁴', 'Se agrupan los números por un lado y las letras por el otro. Primero los coeficientes: menos por más da menos, y 3 · 5 = 15.'),
     ('−15 · [x² · x⁴]', 'Ahora las letras. Tienen la misma base, x: se conserva y se suman los exponentes, 2 + 4 = 6.'),
     ('−15x⁶', 'El producto es −15x⁶, un monomio de grado 6.')]),
    ('(2a³b) · (4ab²)', [
     ('[2 · 4] · a³ · a · b · b²', 'Con dos letras se hace lo mismo con cada una por separado. Coeficientes: 2 · 4 = 8.'),
     ('8 · [a³ · a] · [b · b²]', 'Para a: 3 + 1 = 4. Para b: 1 + 2 = 3. Una letra sola tiene exponente 1.'),
     ('8a⁴b³', 'El resultado es 8a⁴b³, de grado 4 + 3 = 7.')])),
   m('monomio_x'),
   ('Producto de monomios', 'Para multiplicar monomios se multiplican los coeficientes entre sí y, en cada letra, se suman los exponentes de las potencias de igual base.'),
   'A diferencia de la suma, para multiplicar no hace falta que los monomios sean semejantes: siempre se obtiene un solo monomio. Los exponentes se suman porque x² · x³ es x · x multiplicado por x · x · x, o sea cinco veces x. El signo del resultado sigue la regla de los signos de la multiplicación.',
   ['2x · 3x² = 6x³.', 'x + x = 2x, pero x · x = x².', '(−4y) · (−2y) = 8y²: menos por menos da más.'])],
 'recuerda': [
  R('Coeficiente', 'Es el número que multiplica a las letras del monomio, y se escribe siempre con su signo.', 'en −5x²y es −5'),
  R('Grado de un monomio', 'Se obtiene sumando los exponentes de todas las letras que forman su parte literal.', '4a²b³ tiene grado 5'),
  R('Semejantes', 'Son los monomios que tienen exactamente las mismas letras con los mismos exponentes, sin importar el coeficiente.', '3x² y −8x²'),
  R('Sumar semejantes', 'Se suman los coeficientes con su signo y la parte literal queda igual, sin cambiar los exponentes.', '6x² − 9x² = −3x²'),
  R('Multiplicar monomios', 'Se multiplican los coeficientes y se suman los exponentes de cada letra que se repite en los dos.', '(−3x²) · (5x⁴) = −15x⁶', formula='xᵃ · xᵇ = xᵃ⁺ᵇ')]}

L7['3'] = {'temas': [
 T('Sumar polinomios',
   cuenta(('(2x² + 3x − 5) + (x² − 7x + 4)', [
     ('[2x² + x²] + 3x − 7x − 5 + 4', 'Como es una suma, los paréntesis se quitan sin cambiar ningún signo. Se juntan primero los términos con x²: 2 + 1 = 3.'),
     ('3x² + [3x − 7x] − 5 + 4', 'Ahora los términos con x: 3 − 7 = −4.'),
     ('3x² − 4x + [−5 + 4]', 'Por último, los números sueltos: −5 + 4 = −1.'),
     ('3x² − 4x − 1', 'El resultado se escribe ordenado de mayor a menor grado. Es un polinomio de grado 2.')])),
   m('polinomio_operar', op='suma'),
   ('Polinomio', 'Un polinomio es una suma de monomios llamados términos; su grado es el mayor grado de esos términos y el número sin letra es el término independiente.'),
   'Para sumar dos polinomios se quitan los paréntesis, que en una suma no cambian ningún signo, y se reducen los términos semejantes. Conviene ordenar cada polinomio de mayor a menor grado antes de empezar, o escribir uno debajo del otro con los semejantes en columna: así ningún término queda olvidado.',
   ['3x² − 4x − 1 tiene grado 2 y término independiente −1.', 'Si falta un grado, se deja el lugar vacío o se escribe 0x.', 'Solo se juntan los semejantes: x² con x², x con x.']),
 T('Restar polinomios',
   tabla('(5x² − 2x + 7) − (3x² + 4x − 1)', ['Término del segundo', 'Su opuesto', 'Se junta con'], [['3x²', '−3x²', '5x² − 3x² = 2x²'], ['+4x', '−4x', '−2x − 4x = −6x'], ['−1', '+1', '7 + 1 = 8']], 'Resultado: 2x² − 6x + 8.'),
   unir('Uní cada resta con su resultado.', [('(4x + 9) − (x + 2)', '3x + 7'), ('(4x + 9) − (x − 2)', '3x + 11'), ('(x² + 5) − (x² − 3x)', '3x + 5'), ('(6x − 1) − (−2x + 4)', '8x − 5')], [('(2x² + x) − (x² − x)', 'x² + 2x'), ('(7 − x) − (3 − 4x)', '4 + 3x'), ('(x² − 2x) − (2x − x²)', '2x² − 4x'), ('(3x + 3) − (3x − 3)', '6')]),
   ('Opuesto de un polinomio', 'El opuesto de un polinomio es el que tiene los mismos términos con el signo cambiado, y restar un polinomio es sumar su opuesto.'),
   'El signo menos delante del paréntesis afecta a todos los términos de adentro, no solo al primero. Por eso, al quitar ese paréntesis cada término cambia de signo: lo que sumaba pasa a restar y lo que restaba pasa a sumar. Recién después se reducen los semejantes, igual que en una suma.',
   ['−(3x² + 4x − 1) = −3x² − 4x + 1.', 'Error típico: cambiar solo el signo del primer término.', 'Un paréntesis con + adelante se quita sin cambiar signos.']),
 T('Controlar con valores: expresiones equivalentes',
   m('algebra', modo='un_valor'),
   m('algebra_x', modo='un_valor'),
   ('Expresiones equivalentes', 'Dos expresiones algebraicas son equivalentes cuando dan el mismo valor numérico para cualquier número que se reemplace en la letra.'),
   'Sumar, restar o reducir no cambia lo que vale una expresión: solo la escribe más corta. Por eso se puede controlar una cuenta reemplazando la letra por un número sencillo en la expresión original y en el resultado: si dan distinto, hay un error. Si dan igual con un valor, conviene probar otro, porque una coincidencia aislada no alcanza.',
   ['(2x + 3) + (x − 1) y 3x + 2: con x = 1 dan 5 y 5.', 'x + x y x · x: con x = 3 dan 6 y 9, no son equivalentes.', 'Basta un valor que dé distinto para descartar.'])],
 'recuerda': [
  R('Polinomio', 'Es una suma de monomios, y su grado es el mayor de los grados de todos sus términos.', '3x² − 4x − 1 es de grado 2'),
  R('Término independiente', 'Es el término del polinomio que no tiene letra, y se escribe al final cuando se ordena.', 'en 3x² − 4x − 1 es −1'),
  R('Suma de polinomios', 'Se quitan los paréntesis sin cambiar signos y se reducen los términos semejantes de cada grado.', '(2x² + 3x) + (x² − 7x) = 3x² − 4x'),
  R('Resta de polinomios', 'Se suma el opuesto: cada término del polinomio que se resta cambia su signo antes de reducir.', '(5x − 2) − (3x + 4) = 2x − 6'),
  R('Equivalentes', 'Son las expresiones que dan el mismo valor numérico para cualquier número que se reemplace en la letra.', '3x + 3x y 6x')]}

L7['4'] = {'temas': [
 T('Monomio por polinomio',
   tabla('3x · (2x² − 4x + 5)', ['Producto', 'Coeficientes', 'Exponentes', 'Término'], [['3x · 2x²', '3 · 2 = 6', '1 + 2 = 3', '6x³'], ['3x · (−4x)', '3 · (−4) = −12', '1 + 1 = 2', '−12x²'], ['3x · 5', '3 · 5 = 15', 'x queda igual', '15x']], 'Resultado: 6x³ − 12x² + 15x.'),
   clas('¿El producto está bien hecho?', ['Está bien', 'Está mal'], [['2x · (x + 5) = 2x² + 10x', 0], ['2x · (x + 5) = 2x² + 5', 1], ['−x · (3x − 4) = −3x² + 4x', 0], ['−x · (3x − 4) = −3x² − 4x', 1], ['4 · (x² − 2x) = 4x² − 8x', 0], ['x² · (x + 1) = x² + x²', 1]]),
   ('Propiedad distributiva', 'Para multiplicar un monomio por un polinomio se multiplica el monomio por cada uno de los términos del polinomio y se suman los productos obtenidos.'),
   'Cada producto parcial es una multiplicación de monomios: coeficientes por coeficientes y exponentes que se suman. El resultado tiene tantos términos como el polinomio, porque los productos no suelen ser semejantes entre sí. Hay que cuidar el signo de cada término: si el monomio es negativo, todos los signos del polinomio cambian.',
   ['3x · (2x² − 4x + 5) = 6x³ − 12x² + 15x.', 'Error típico: multiplicar solo el primer término.', '−2 · (x − 3) = −2x + 6.']),
 T('Binomio por binomio',
   m('distributiva'),
   m('distributiva_x'),
   ('Producto de binomios', 'Para multiplicar dos binomios, cada término del primero se multiplica por cada término del segundo, y después se reducen los términos semejantes.'),
   'Salen cuatro productos, uno por cada combinación posible. Se puede ver como el área de un rectángulo de lados x + a y x + b partido en cuatro rectángulos más chicos. En los productos del tipo (x + a)(x + b), los dos productos del medio son semejantes y se juntan en un solo término con x.',
   ['(x + 5)(x + 2) = x² + 2x + 5x + 10 = x² + 7x + 10.', 'Con negativos: (x − 3)(x + 4) = x² + 4x − 3x − 12 = x² + x − 12.', 'Hay que escribir los cuatro productos antes de reducir.']),
 T('Polinomios con más términos',
   cuenta(('(x + 2)(x² − 3x + 1)', [
     ('[x] · (x² − 3x + 1)', 'Primero, la x del binomio multiplica a los tres términos del trinomio: x · x² = x³, x · (−3x) = −3x² y x · 1 = x.'),
     ('x³ − 3x² + x + [2] · (x² − 3x + 1)', 'Después, el 2 multiplica a los mismos tres términos: 2x² − 6x + 2. En total hay 2 · 3 = 6 productos.'),
     ('x³ [− 3x² + 2x²] [+ x − 6x] + 2', 'Se buscan los semejantes: los de x² y los de x.'),
     ('x³ − x² − 5x + 2', 'Se reducen y se ordena de mayor a menor grado. El grado es 3, que es 1 + 2.')])),
   unir('Uní cada producto con su resultado.', [('(x + 1)(x² + x + 1)', 'x³ + 2x² + 2x + 1'), ('(x − 1)(x² + x + 1)', 'x³ − 1'), ('(2x + 1)(x − 3)', '2x² − 5x − 3'), ('(x + 3)(2x − 1)', '2x² + 5x − 3')], [('(x + 2)(x² − x + 3)', 'x³ + x² + x + 6'), ('3x(x² − 2)', '3x³ − 6x'), ('(x − 2)(x − 5)', 'x² − 7x + 10'), ('(2x − 1)(x² + 2)', '2x³ − x² + 4x − 2')]),
   ('Producto de polinomios', 'Para multiplicar dos polinomios cualesquiera se multiplica cada término del primero por todos los términos del segundo y luego se reduce el resultado.'),
   'La cantidad de productos parciales es el número de términos del primero por el del segundo: un binomio por un trinomio da seis. Para no perder ninguno, conviene trabajar término por término y ordenar al final. El grado del resultado es la suma de los grados de los factores, y sirve para controlar.',
   ['(x + 2)(x² − 3x + 1) = x³ − x² − 5x + 2.', 'Grado: 1 + 2 = 3.', 'Control con x = 1: 3 · (−1) = −3 y 1 − 1 − 5 + 2 = −3.'])],
 'recuerda': [
  R('Monomio por polinomio', 'El monomio multiplica a cada término del polinomio y después se suman todos los productos obtenidos.', '3x · (2x² − 4x + 5) = 6x³ − 12x² + 15x'),
  R('Signo de afuera', 'Si el monomio que multiplica es negativo, cambian los signos de todos los términos del polinomio.', '−2 · (x − 3) = −2x + 6'),
  R('Binomio por binomio', 'Cada término del primer binomio multiplica a los dos del segundo y después se reducen los semejantes.', '(x + 5)(x + 2) = x² + 7x + 10'),
  R('Cantidad de productos', 'Se multiplican las cantidades de términos de los dos factores para saber cuántos productos salen.', 'binomio por trinomio: 2 · 3 = 6'),
  R('Grado del producto', 'El grado del resultado es la suma de los grados de los dos polinomios que se multiplicaron.', 'grado 1 por grado 2 da grado 3')]}

ACT7 = {
'1': [
 MEM('Uní cada frase con su expresión algebraica.', [('El triple de un número, menos 2', '3x − 2'), ('La mitad de un número, más 7', 'x/2 + 7'), ('El cuadrado del siguiente de un número', '(x + 1)²'), ('El doble de la diferencia entre un número y 4', '2(x − 4)')], 'El triple es 3x y «menos 2» se resta. La mitad es x/2. El siguiente es x + 1 y el cuadrado afecta a todo, por eso va entre paréntesis. El doble es de toda la resta, también entre paréntesis.'),
 NUM('[[simulador:x,-3,5,1;Valor de 2x² − 3x,2*x^2-3*x]] Mové el control y mirá cómo cambia el valor de la expresión. ¿Cuánto vale 2x² − 3x para x = −2?', 14, 'Se reemplaza x por (−2): 2 · (−2)² − 3 · (−2) = 2 · 4 + 6 = 14. Primero la potencia, después las multiplicaciones.'),
 TAP('[[error]] Lucía calculó el valor de 4a − b² para a = 3 y b = −2. Tocá la línea que tiene el error.', ['Reemplazo: 4 · 3 − (−2)²', '4 · 3 = 12', '(−2)² = −4', '12 − (−4) = 16'], 2, 'Un número negativo al cuadrado da positivo: (−2)² = (−2) · (−2) = 4. El valor correcto es 12 − 4 = 8.'),
 MC('Una entrada al cine cuesta e pesos y un pochoclo cuesta p pesos. Tres amigos compran una entrada cada uno y comparten dos pochoclos. ¿Qué expresión da lo que gastan en total?', ['3e + 2p', '5ep', '3(e + 2p)', '2e + 3p'], '3e + 2p', 'Hay tres entradas, 3e, y dos pochoclos, 2p, que se suman. 3(e + 2p) daría seis pochoclos.', 'analizar')],
'2': [
 CLA('[[esquema]] Ubicá cada monomio en el grupo de su parte literal.', ['Parte literal x²y', 'Parte literal xy²', 'Parte literal x³'], [('−4x²y', 0), ('7yx²', 0), ('3xy²', 1), ('−y²x', 1), ('x³', 2), ('9x³', 2)], 'Se mira solo la parte literal: x²y y yx² son lo mismo, igual que xy² y y²x. El coeficiente no decide.'),
 MC('[[comparar]] ¿Quién multiplicó bien (−2x³) · (6x²)?', ['Tomás: | (−2) · 6 = −12 y 3 + 2 = 5 | −12x⁵', 'Malena: | (−2) · 6 = −12 y 3 · 2 = 6 | −12x⁶', 'Iván: | −2 + 6 = 4 y 3 + 2 = 5 | 4x⁵'], 'Tomás: | (−2) · 6 = −12 y 3 + 2 = 5 | −12x⁵', 'Los coeficientes se multiplican con la regla de los signos y los exponentes de igual base se suman: x³ · x² = x⁵.', 'error'),
 FB('[[secuencia]] Reducí 5x² + 3x − 2x² − 7x. Juntar los x²: 5 − 2 = ___ → juntar los x: 3 − 7 = ___ → resultado: 3x² − 4x', ['3', ['−4', '-4']], 'Se suman los coeficientes de cada grupo de semejantes con su signo. El exponente no cambia.'),
 NUM('¿Cuál es el grado del monomio que resulta de multiplicar 3a²b por −a⁴b³?', 10, 'a² · a⁴ = a⁶ y b · b³ = b⁴. El producto es −3a⁶b⁴ y su grado es 6 + 4 = 10.')],
'3': [
 ORD('[[etapas]] Ordená los pasos para resolver (4x² − x + 3) − (x² − 5x + 8).', ['Escribir el opuesto del segundo: −x² + 5x − 8', 'Juntar los x²: 4x² − x² = 3x²', 'Juntar los x: −x + 5x = 4x', 'Juntar los números: 3 − 8 = −5 y escribir 3x² + 4x − 5'], 'Primero se cambia el signo de todo el segundo polinomio; después se reducen los semejantes de cada grado.'),
 TAP('[[error]] Joaquín restó (6x + 2) − (4x − 3). Tocá la línea que tiene el error.', ['Quito el paréntesis: 6x + 2 − 4x − 3', 'Junto las x: 6x − 4x = 2x', 'Junto los números: 2 − 3 = −1', 'Resultado: 2x − 1'], 0, 'El menos cambia los dos signos del segundo: −(4x − 3) = −4x + 3. Queda 6x + 2 − 4x + 3 = 2x + 5.'),
 NUM('Sumá (3x² − 5x + 1) + (−x² + 2x + 6). ¿Cuál es el coeficiente de x del resultado? Podés usar el signo menos.', -3, 'Se juntan los términos con x: −5x + 2x = −3x. El resultado completo es 2x² − 3x + 7.'),
 MS('Marcá todas las expresiones equivalentes a 2x + 4. Podés probar con x = 1 y con x = 2.', ['(x + 1) + (x + 3)', '(3x + 4) − x', '(5x + 1) − (3x − 3)', '2x · 4', '(3x + 4) − (x − 4)', '6x − (4x + 4)'], ['(x + 1) + (x + 3)', '(3x + 4) − x', '(5x + 1) − (3x − 3)'], 'Las tres primeras se reducen a 2x + 4. 2x · 4 = 8x; (3x + 4) − (x − 4) = 2x + 8; 6x − (4x + 4) = 2x − 4.', 'analizar')],
'4': [
 MC('[[comparar]] ¿Quién resolvió bien (x − 4)(x + 3)?', ['Sol: | x² + 3x − 4x − 12 | x² − x − 12', 'Bruno: | x² − 12 | x² − 12', 'Lara: | x² + 3x − 4x + 12 | x² − x + 12'], 'Sol: | x² + 3x − 4x − 12 | x² − x − 12', 'Son cuatro productos: x · x, x · 3, (−4) · x y (−4) · 3 = −12. Bruno olvidó los del medio y Lara se equivocó con el signo de −4 · 3.', 'error'),
 FB('[[secuencia]] Multiplicá −2x · (3x² − x + 5). −2x · 3x² = ___x³ → −2x · (−x) = ___x² → −2x · 5 = −10x', [['−6', '-6'], ['2', '+2']], 'En cada producto se multiplican los coeficientes con su signo y se suman los exponentes. En el segundo, menos por menos da más. Resultado: −6x³ + 2x² − 10x.'),
 CLA('¿Cuántos productos parciales hay que hacer antes de reducir?', ['4 productos', '6 productos', '3 productos'], [('(x + 2)(x − 5)', 0), ('(x + 1)(x² + x + 3)', 1), ('2x(x² − x + 4)', 2), ('(3x − 1)(2x + 7)', 0), ('(x² − 2)(x² + x − 1)', 1), ('−x(5x² + 2x − 1)', 2)], 'Se multiplica la cantidad de términos de cada factor: 2 · 2 = 4, 2 · 3 = 6 y 1 · 3 = 3.'),
 NUM('[[problema]] Un rectángulo mide (x + 6) cm de largo y (x + 2) cm de ancho. Su área es x² + bx + 12. ¿Cuánto vale b?', 8, 'Se multiplica (x + 6)(x + 2) = x² + 2x + 6x + 12 = x² + 8x + 12. Los dos productos del medio se juntan: 2x + 6x = 8x.')],
'5': [
 escape(MC('Relámpago. ¿Qué expresión es «el triple de la suma de un número y 2»?', ['3(x + 2)', '3x + 2', 'x + 3 · 2'], '3(x + 2)', 'El triple es de toda la suma, por eso va entre paréntesis.')),
 crucigrama([('VARIABLE', 'Letra que representa un número que puede cambiar'), ('COEFICIENTE', 'Número que multiplica a la parte literal'), ('GRADO', 'Suma de los exponentes de un monomio'), ('SEMEJANTES', 'Monomios con la misma parte literal'), ('POLINOMIO', 'Suma de monomios'), ('DISTRIBUTIVA', 'Propiedad para multiplicar un monomio por un polinomio')], 'Completá el crucigrama del álgebra.', 'Son las palabras clave de la misión.', 'recordar'),
 MEM('Relámpago. Uní cada operación con su resultado.', [('3x + 5x', '8x'), ('3x · 5x', '15x²'), ('(x + 1) − (x − 1)', '2'), ('2x(x − 1)', '2x² − 2x')], 'Al sumar semejantes el exponente no cambia; al multiplicar se suman. El menos cambia el signo del −1. La distributiva multiplica a los dos términos.'),
 TF('Relámpago. (x + 3)(x + 3) = x² + 9.', 'Falso', 'Faltan los productos del medio: x · 3 + 3 · x = 6x. El resultado es x² + 6x + 9.', 'error')]}

EX7 = [
 [1, SA('Escribí con símbolos «la mitad de un número, aumentada en 9». Usá la letra x.', ['x/2 + 9', 'x/2+9', '9 + x/2', 'x ÷ 2 + 9', '9+x/2'], 'La mitad es x/2 y «aumentada en 9» es sumar 9.')],
 [1, NUM('¿Cuál es el valor numérico de 3a² − 2b para a = −2 y b = 5?', 2, '3 · (−2)² − 2 · 5 = 3 · 4 − 10 = 12 − 10 = 2.')],
 [1, MC('Un plomero cobra 4.000 pesos por ir al domicilio y 6.500 por cada hora de trabajo. ¿Qué expresión da lo que cobra por h horas?', ['6.500h + 4.000', '4.000h + 6.500', '10.500h', '6.500 + 4.000h'], '6.500h + 4.000', 'Lo que se repite por hora va multiplicado por h; la visita se cobra una sola vez.', 'analizar')],
 [2, NUM('¿Cuál es el grado de −8x³y²z?', 6, '3 + 2 + 1 = 6. La z sin exponente escrito tiene exponente 1.')],
 [2, CLA('Ubicá cada par según si los monomios son semejantes o no.', ['Semejantes', 'No semejantes'], [('5ab² y −ab²', 0), ('3a²b y 3ab²', 1), ('x y −7x', 0), ('4x² y 4x', 1)], 'Son semejantes los que tienen la misma parte literal, con los mismos exponentes; el coeficiente no importa.')],
 [2, KW('Un compañero escribió 3x + 2x = 5x². Explicá cuál es el error y cuál es el resultado correcto.', [['exponente*', 'grado', 'cuadrado'], ['5x', 'coeficiente*', 'igual', 'no cambia']], 'Al sumar semejantes se suman los coeficientes y la parte literal queda igual: el exponente no cambia. 3x + 2x = 5x.', 2, 'error')],
 [3, NUM('Restá (6x² − 2x + 5) − (2x² − 7x + 1). ¿Cuál es el coeficiente de x del resultado?', 5, '−2x − (−7x) = −2x + 7x = 5x. El resultado es 4x² + 5x + 4.')],
 [3, TAP('Valentina sumó (3x² + 4x − 2) + (x² − 6x + 9). Tocá la primera línea en la que aparece un error.', ['Junto los x²: 3x² + x² = 4x⁴', 'Junto los x: 4x − 6x = −2x', 'Junto los números: −2 + 9 = 7', 'Resultado: 4x⁴ − 2x + 7'], 0, 'Al sumar semejantes el exponente no cambia: 3x² + x² = 4x². El resultado es 4x² − 2x + 7.')],
 [3, TF('(5x + 3) − (5x − 3) y 6 son expresiones equivalentes.', 'Verdadero', '5x + 3 − 5x + 3 = 6 para cualquier valor de x.', 'analizar')],
 [4, NUM('Multiplicá (x − 7)(x + 2). ¿Cuál es el término independiente del resultado? Podés usar el signo menos.', -14, '(−7) · 2 = −14. El resultado completo es x² − 5x − 14.')],
 [4, MC('¿Cuál es el resultado de −3x(2x² − 5)?', ['−6x³ + 15x', '−6x³ − 15x', '−6x³ − 5', '6x³ + 15x'], '−6x³ + 15x', '−3x · 2x² = −6x³ y −3x · (−5) = +15x: menos por menos da más.')],
 [4, KW('Un compañero dice que el resultado de (x + 5)(x − 2) tiene cuatro términos porque se hacen cuatro productos. Explicá si tiene razón.', [['no', 'tres', '3'], ['semejante*', 'junt*', 'reduc*', '3x']], 'No: se hacen cuatro productos, x² − 2x + 5x − 10, pero los dos del medio son semejantes y se juntan. Queda x² + 3x − 10, con tres términos.', 2, 'error')],
 [4, ORD('Ordená los pasos para multiplicar (2x + 1)(x² − 3).', ['Multiplicar 2x por x² y por −3', 'Multiplicar 1 por x² y por −3', 'Buscar términos semejantes y reducirlos', 'Ordenar de mayor a menor grado'], 'Cada término del primero por todos los del segundo; después se reduce y se ordena: 2x³ + x² − 6x − 3.')]]

CAR7 = {
 '1': CARPETA(['Escribí con letras: a) el doble de un número, disminuido en 7; b) el cuadrado de la suma de un número y 1; c) la tercera parte del anterior de un número.',
               'Calculá el valor numérico de 2x² − 5x + 3 para x = 3 y para x = −1. Mostrá el reemplazo.',
               'Un taxi cobra 1.200 pesos al subir y 450 por cada cuadra. Escribí la expresión del costo de un viaje de c cuadras y calculá cuánto sale uno de 18 cuadras.',
               'Un compañero dice que 3n con n = 5 vale 35. Explicá su error y escribí el valor correcto.'],
              ['aplicar', 'aplicar', 'analizar', 'error'],
              ['a) 2x − 7. b) (x + 1)². c) (x − 1)/3.', 'Con x = 3: 2 · 9 − 15 + 3 = 6. Con x = −1: 2 · 1 + 5 + 3 = 10.', '1.200 + 450c. Con 18 cuadras: 1.200 + 8.100 = 9.300 pesos.', '3n es 3 por n: 3 · 5 = 15. Escribir 35 es pegar las cifras.']),
 '2': CARPETA(['Para cada monomio escribí el coeficiente, la parte literal y el grado: −6a³b, x²y⁴ y −m.',
               'Reducí: 7x² − 3x + 4 − 2x² + 8x − 9.',
               'Multiplicá: a) (−4x³) · (2x⁵); b) (3ab²) · (−5a²b).',
               'Un compañero escribió 2x² + 3x² = 5x⁴ y también 2x² · 3x² = 5x⁴. Explicá qué está mal en cada cuenta y corregilas.'],
              ['aplicar', 'aplicar', 'aplicar', 'error'],
              ['−6a³b: −6, a³b, grado 4. x²y⁴: 1, x²y⁴, grado 6. −m: −1, m, grado 1.', '5x² + 5x − 5.', 'a) −8x⁸. b) −15a³b³.', 'En la suma el exponente no cambia: 5x². En el producto los coeficientes se multiplican: 6x⁴.']),
 '3': CARPETA(['Ordená de mayor a menor grado y escribí el grado y el término independiente: 5 − 3x + x³ − 2x².',
               'Calculá (4x² − 3x + 7) + (−x² + 5x − 10).',
               'Calculá (2x³ − x + 6) − (x³ + 4x² − x + 1) y controlá el resultado reemplazando x = 1 en la resta original y en tu resultado.',
               'Un compañero resolvió (3x − 2) − (x − 5) = 2x − 7. Encontrá el error y corregilo.'],
              ['aplicar', 'aplicar', 'analizar', 'error'],
              ['x³ − 2x² − 3x + 5: grado 3, término independiente 5.', '3x² + 2x − 3.', 'x³ − 4x² + 5. Con x = 1: (2 − 1 + 6) − (1 + 4 − 1 + 1) = 7 − 5 = 2, y 1 − 4 + 5 = 2.', 'El menos cambia los dos signos: 3x − 2 − x + 5 = 2x + 3.']),
 '4': CARPETA(['Multiplicá: a) 4x(3x² − x + 2); b) −2x²(x − 5).',
               'Multiplicá (x − 6)(x + 4) y (2x + 3)(x − 1).',
               'Un terreno rectangular mide (x + 8) metros de largo y (x + 3) metros de ancho. Escribí su área como polinomio y calculala para x = 2. Controlá multiplicando 10 por 5.',
               'Un compañero dice que (x + 2)(x² − x + 4) = x³ + 8. Hacé la cuenta completa y explicá qué productos le faltaron.'],
              ['aplicar', 'aplicar', 'analizar', 'error'],
              ['a) 12x³ − 4x² + 8x. b) −2x³ + 10x².', 'x² − 2x − 24 y 2x² + x − 3.', 'x² + 11x + 24. Con x = 2: 4 + 22 + 24 = 50 = 10 · 5.', 'x³ − x² + 4x + 2x² − 2x + 8 = x³ + x² + 2x + 8. Le faltaron los productos del medio.'])}

# =====================================================================================================
# MISIÓN 8 · ECUACIONES DE PRIMER GRADO
# =====================================================================================================
L8 = {}
L8['1'] = {'temas': [
 T('Quitar los paréntesis',
   m('ecuaciones2', modo='parentesis'),
   m('ecuaciones2_x', modo='parentesis'),
   ('Ecuación con paréntesis', 'Es una ecuación en la que la incógnita aparece dentro de un paréntesis multiplicado por un número, y se resuelve aplicando primero la propiedad distributiva.'),
   'El número de afuera multiplica a todos los términos de adentro, así que al quitar el paréntesis queda una ecuación como las ya conocidas, del tipo ax + b = c. Desde ahí se despeja con operaciones inversas, haciendo lo mismo en los dos miembros para que la igualdad se mantenga.',
   ['3(x − 2) = 12 → 3x − 6 = 12 → 3x = 18 → x = 6.', 'Error típico: escribir 3(x − 2) = 3x − 2.', 'Otra forma: dividir primero por 3, x − 2 = 4.']),
 T('Un signo menos delante del paréntesis',
   cuenta(('20 − 2(x + 3) = 8', [
     ('20 [− 2(x + 3)] = 8', 'El −2 multiplica a los dos términos de adentro: −2 · x = −2x y −2 · 3 = −6.'),
     ('[20 − 6] − 2x = 8', 'Se juntan los números del primer miembro: 20 − 6 = 14.'),
     ('14 − 2x = 8 → [−2x = 8 − 14]', 'Se resta 14 en los dos miembros: −2x = −6.'),
     ('x = [−6 ÷ (−2)] = 3', 'Se divide por −2: menos dividido menos da más, x = 3. Control: 20 − 2 · 6 = 8.')])),
   eleg('Elegí cómo queda cada expresión al quitar el paréntesis.', [
     ('5 − (x − 4)', ['5 − x + 4', '5 − x − 4', '5 + x − 4'], 'El menos cambia los dos signos.'),
     ('−3(2x − 1)', ['−6x + 3', '−6x − 3', '6x − 3'], 'Menos por menos da más.'),
     ('10 − 2(x + 5)', ['10 − 2x − 10', '10 − 2x + 5', '8x + 10'], 'El −2 multiplica a x y a 5.'),
     ('x − (3 − x)', ['x − 3 + x', 'x − 3 − x', '3 − x'], 'La x de adentro pasa a sumar.')]),
   ('Signo menos y paréntesis', 'Cuando delante del paréntesis hay un signo menos o un número negativo, todos los términos de adentro cambian de signo al aplicar la distributiva.'),
   'El signo forma parte del número que multiplica: en 20 − 2(x + 3) el que multiplica es −2, no 2, y por eso no se puede restar 20 − 2 primero. Un menos solo, como en −(x − 4), equivale a multiplicar por −1. Olvidar cambiar el signo del segundo término es el error más frecuente, y se detecta verificando.',
   ['−(x − 4) = −x + 4.', '−2(x + 3) = −2x − 6.', 'Si la x queda con coeficiente negativo, se divide con su signo: −2x = −6 → x = 3.']),
 T('La incógnita en los dos miembros',
   m('ecuaciones', modo='dos_miembros'),
   m('ecuacion', modo='dos_miembros'),
   ('Agrupar la incógnita', 'Cuando hay términos con x en los dos miembros, se resta o se suma el mismo término con x en ambos lados para dejar la incógnita de un solo lado.'),
   'Si había paréntesis, primero se quitan en los dos miembros y recién después se agrupa. Conviene sacar la x del lado donde tiene menor coeficiente, así el que queda es positivo. Luego se juntan los números del otro lado y se divide por el coeficiente, igual que antes.',
   ['3(x + 2) = 2(x + 5) → 3x + 6 = 2x + 10.', 'Se resta 2x: x + 6 = 10 → x = 4.', 'Control: 3 · 6 = 18 y 2 · 9 = 18.'])],
 'recuerda': [
  R('Distributiva primero', 'En una ecuación con paréntesis, el número de afuera multiplica a cada término de adentro antes de despejar.', '3(x − 2) = 3x − 6'),
  R('Signo menos', 'Un menos o un número negativo delante del paréntesis cambia el signo de todos los términos que encierra.', '−2(x + 3) = −2x − 6'),
  R('Operaciones inversas', 'Para despejar se hace en los dos miembros la operación contraria, y así la igualdad se mantiene.', '3x − 6 = 12 → 3x = 18'),
  R('Agrupar las x', 'Si la incógnita está en los dos miembros, se resta el término con x de un lado en ambos miembros.', '3x + 6 = 2x + 10 → x + 6 = 10'),
  R('Verificar', 'Se reemplaza la solución en la ecuación original y los dos miembros tienen que dar el mismo número.', 'x = 4: 3 · 6 = 2 · 9')]}

L8['2'] = {'temas': [
 T('Sacar los denominadores con el mcm',
   m('ecuaciones2', modo='denominadores'),
   m('ecuacion_denominadores'),
   ('Ecuación con denominadores', 'Es una ecuación con fracciones que se transforma en otra equivalente sin denominadores multiplicando los dos miembros por el mínimo común múltiplo de todos ellos.'),
   'Se elige el mcm porque es el menor número que todos los denominadores dividen exactamente: al multiplicar, cada fracción se convierte en un número entero por x. Como se multiplican los dos miembros por lo mismo, la ecuación nueva tiene la misma solución que la original y se resuelve con los pasos conocidos.',
   ['x/3 + x/6 = 9: el mcm de 3 y 6 es 6.', '6 · x/3 = 2x y 6 · x/6 = x: queda 2x + x = 54.', '3x = 54 → x = 18.']),
 T('Multiplicar todos los términos',
   cuenta(('x/4 + 3 = x/6 + 5', [
     ('mcm(4, 6) = [12]', 'Los denominadores son 4 y 6. Sus múltiplos comunes son 12, 24…; el menor es 12.'),
     ('[12 · x/4] + [12 · 3] = [12 · x/6] + [12 · 5]', 'Se multiplica por 12 cada término, también los números que no tienen denominador.'),
     ('3x + 36 = 2x + 60', 'Ya no quedan fracciones: 12 ÷ 4 = 3 y 12 ÷ 6 = 2.'),
     ('[3x − 2x] = 60 − 36 → x = 24', 'Se agrupan las x y los números. Control: 24/4 + 3 = 9 y 24/6 + 5 = 9.')])),
   eleg('Elegí cómo queda cada ecuación al multiplicar todo por el número indicado.', [
     ('x/2 + 1 = 5 (por 2)', ['x + 2 = 10', 'x + 1 = 10', 'x + 2 = 5'], 'El 1 y el 5 también se multiplican.'),
     ('x/3 − 2 = 4 (por 3)', ['x − 6 = 12', 'x − 2 = 12', 'x − 6 = 4'], 'Cada término por 3.'),
     ('x/5 + x/2 = 7 (por 10)', ['2x + 5x = 70', '5x + 2x = 70', '2x + 5x = 7'], '10 ÷ 5 = 2 y 10 ÷ 2 = 5.'),
     ('x/4 = x/6 + 1 (por 12)', ['3x = 2x + 12', '3x = 2x + 1', '4x = 6x + 12'], '12 ÷ 4 = 3 y 12 ÷ 6 = 2.')]),
   ('Todos los términos', 'Al multiplicar por el mcm se multiplica cada término de los dos miembros, incluidos los números enteros que no tienen denominador.'),
   'Un número entero también puede pensarse como una fracción con denominador 1, así que recibe la multiplicación como cualquier otro término. Si se lo deja igual, la ecuación cambia y la solución sale mal. Una buena costumbre es contar los términos antes y después: tiene que haber la misma cantidad.',
   ['x/4 + 3 = x/6 + 5 por 12: 3x + 36 = 2x + 60.', 'Error típico: escribir 3x + 3 = 2x + 5.', 'Al final se verifica en la ecuación con fracciones.']),
 T('Numeradores con más de un término',
   tabla('(x + 1)/2 = (x − 3)/3 + 2 · todo por 6', ['Término', 'Por 6', 'Queda'], [['(x + 1)/2', '6 ÷ 2 = 3', '3(x + 1) = 3x + 3'], ['(x − 3)/3', '6 ÷ 3 = 2', '2(x − 3) = 2x − 6'], ['2', '6 · 2', '12']], '3x + 3 = 2x − 6 + 12, entonces x = 3.'),
   clas('¿El paso está bien hecho?', ['Está bien', 'Está mal'], [['(x + 2)/3 por 6 → 2x + 4', 0], ['(x + 2)/3 por 6 → 2x + 2', 1], ['(x − 1)/4 por 4 → x − 1', 0], ['(2x − 5)/2 por 6 → 6x − 5', 1], ['−(x − 3)/2 por 2 → −x + 3', 0], ['−(x + 1)/3 por 3 → −x + 1', 1]]),
   ('Paréntesis invisible', 'Cuando un numerador tiene más de un término, la raya de fracción funciona como un paréntesis: lo que la multiplica afecta a todo el numerador.'),
   'Por eso, después de simplificar el mcm con el denominador, conviene escribir el numerador entre paréntesis y aplicar la distributiva. Esto es todavía más importante si delante de la fracción hay un signo menos, porque ese signo tiene que cambiar todos los términos del numerador, no solo el primero.',
   ['6 · (x + 1)/2 = 3(x + 1) = 3x + 3.', '−(x − 3)/2 por 2 da −x + 3.', 'Error típico: multiplicar solo el primer término del numerador.'])],
 'recuerda': [
  R('Mínimo común múltiplo', 'Es el menor número que todos los denominadores de la ecuación dividen sin dejar resto.', 'mcm(4, 6) = 12'),
  R('Quitar denominadores', 'Se multiplican los dos miembros por el mcm y cada fracción se convierte en un término entero.', '12 · x/4 = 3x'),
  R('Todos los términos', 'Los números sin denominador también se multiplican por el mcm, para que la igualdad no cambie.', 'x/2 + 1 = 5 → x + 2 = 10'),
  R('Numerador con dos términos', 'El numerador va entre paréntesis y el número que queda multiplica a todos sus términos.', '6 · (x + 1)/2 = 3x + 3'),
  R('Control', 'La solución se verifica en la ecuación original, la que todavía tiene las fracciones.', 'x = 24: 24/4 + 3 = 24/6 + 5')]}

L8['3'] = {'temas': [
 T('Cuando la x desaparece',
   m('ecuaciones2', modo='casos'),
   m('ecuaciones2_x', modo='casos'),
   ('Cantidad de soluciones', 'Una ecuación de primer grado puede tener una sola solución, ninguna solución o infinitas soluciones, según lo que queda al agrupar las incógnitas.'),
   'Si al juntar las x queda un número multiplicado por x, hay un único valor que la cumple. Si las x se cancelan y queda una igualdad falsa entre números, como 3 = 7, ningún número la cumple: la ecuación es incompatible. Si queda una igualdad siempre verdadera, como 6 = 6, cualquier número la cumple.',
   ['2x + 3 = x + 7 → x = 4: una solución.', '2x + 3 = 2x + 7 → 3 = 7: ninguna.', '2(x + 3) = 2x + 6 → 6 = 6: infinitas.']),
 T('Decidir mirando los coeficientes',
   tabla('Forma reducida ax + b = cx + d', ['Ecuación', '¿a y c?', '¿b y d?', 'Soluciones'], [['5x − 1 = 2x + 8', '5 ≠ 2', 'no hace falta', 'Una: x = 3'], ['4x + 2 = 4x − 3', '4 = 4', '2 ≠ −3', 'Ninguna'], ['3x − 6 = 3x − 6', '3 = 3', '−6 = −6', 'Infinitas']], 'Primero se comparan los coeficientes de x; si son iguales, se miran los números.'),
   clas('¿Cuántas soluciones tiene?', ['Una', 'Ninguna', 'Infinitas'], [['7x + 1 = 3x + 9', 0], ['6x − 2 = 6x + 5', 1], ['x + 4 = 4 + x', 2], ['9 − 2x = 1 − 2x', 1], ['5x = 2x', 0], ['3(x − 1) = 3x − 3', 2]]),
   ('Comparar coeficientes', 'Con la ecuación reducida a la forma ax + b = cx + d, la cantidad de soluciones se decide comparando los coeficientes de x de cada miembro y sus números.'),
   'Si los coeficientes de x son distintos, al restarlos queda algo de x y hay exactamente una solución. Si son iguales, las x se van a cancelar: entonces todo depende de los números. Distintos dan una igualdad falsa y no hay solución; iguales dan una igualdad verdadera y la hay para todo número.',
   ['a ≠ c: una solución.', 'a = c y b ≠ d: ninguna; a = c y b = d: infinitas.', 'Ojo: 5x = 2x tiene una solución, x = 0.']),
 T('Identidades escondidas',
   cuenta(('2(x + 4) − x = x + 8', [
     ('[2x + 8] − x = x + 8', 'A primera vista no se sabe qué pasa. Primero se aplica la distributiva: 2 · x + 2 · 4.'),
     ('[2x − x] + 8 = x + 8', 'Se reducen los semejantes del primer miembro: 2x − x = x.'),
     ('x + 8 = x + 8', 'Los dos miembros quedaron exactamente iguales.'),
     ('[x − x] = 8 − 8 → 0 = 0', 'Al agrupar, las x se cancelan y queda una igualdad siempre verdadera: es una identidad.')]),
    ('3(x − 1) = 2x + (x − 5)', [
     ('[3x − 3] = 2x + x − 5', 'Distributiva a la izquierda; a la derecha, el paréntesis con + se quita sin cambiar signos.'),
     ('3x − 3 = [3x] − 5', 'Se reduce el segundo miembro: 2x + x = 3x.'),
     ('−3 = −5', 'Al restar 3x se cancelan las x y queda una igualdad falsa: no tiene solución.')])),
   orden('Ordená los pasos para decidir cuántas soluciones tiene una ecuación.', ['Quitar paréntesis y denominadores', 'Reducir los semejantes de cada miembro', 'Comparar los coeficientes de x', 'Si son iguales, comparar los números'], ['Aplicar la distributiva', 'Juntar las x de cada miembro', 'Pasar las x a un lado y ver si se cancelan', 'Leer si queda una igualdad verdadera o falsa']),
   ('Identidad', 'Una identidad es una igualdad entre dos expresiones equivalentes, que por eso se cumple para cualquier valor que se le dé a la incógnita.'),
   'Muchas veces no se nota a simple vista: hay que quitar paréntesis y reducir cada miembro antes de decidir. Recién con la forma reducida se compara. Por eso no conviene apurarse a decir que una ecuación no tiene solución o que tiene una sola: primero se simplifica todo lo que se pueda.',
   ['2(x + 4) − x = x + 8 es una identidad.', '3(x − 1) = 2x + (x − 5) queda −3 = −5: ninguna.', 'Probar con dos valores ayuda a confirmar una identidad.'])],
 'recuerda': [
  R('Una solución', 'Si al agrupar queda un número multiplicado por x, la ecuación tiene exactamente un valor que la cumple.', '2x + 3 = x + 7 → x = 4'),
  R('Sin solución', 'Si las x se cancelan y queda una igualdad falsa entre números, ningún valor cumple la ecuación.', '2x + 3 = 2x + 7 → 3 = 7'),
  R('Identidad', 'Si las x se cancelan y queda una igualdad verdadera, cualquier número es solución de la ecuación.', '2(x + 3) = 2x + 6 → 6 = 6'),
  R('Comparar coeficientes', 'En la forma ax + b = cx + d, si a y c son distintos hay una única solución.', '5x − 1 = 2x + 8'),
  R('Reducir antes', 'Hay que quitar paréntesis y juntar semejantes en cada miembro antes de decidir cuántas soluciones hay.', '2(x + 4) − x = x + 8 → 0 = 0')]}

L8['4'] = {'temas': [
 T('Reemplazar en la ecuación original',
   m('ecuaciones', modo='verificar'),
   m('ecuaciones_x', modo='verificar'),
   ('Verificar', 'Verificar una solución es reemplazar la incógnita por el valor obtenido en la ecuación original y comprobar que los dos miembros den el mismo número.'),
   'Se usa la ecuación del enunciado y no una de los pasos intermedios, porque si hubo un error al transformarla, la ecuación intermedia ya está mal y la verificación lo escondería. Si los miembros coinciden, el valor es solución; si no, hay que revisar los pasos desde el principio.',
   ['5x − 1 = 9 con x = 2: 5 · 2 − 1 = 9 ✓.', 'Con x = 3: 14 ≠ 9, no es solución.', 'Los valores negativos se reemplazan entre paréntesis.']),
 T('Los dos miembros por separado',
   tabla('¿x = 4 es solución de 3(x − 2) = x + 2?', ['Miembro', 'Reemplazo', 'Valor'], [['Izquierdo', '3 · (4 − 2)', '3 · 2 = 6'], ['Derecho', '4 + 2', '6'], ['Comparación', '6 y 6', 'Sí, es solución']], 'Cada miembro se calcula solo, respetando la jerarquía.'),
   unir('Uní cada ecuación con su solución. Verificá reemplazando.', [('2(x − 1) = x + 3', 'x = 5'), ('x/2 + 1 = 4', 'x = 6'), ('4x − 7 = 2x + 1', 'x = 4'), ('5 − (x − 2) = 4', 'x = 3')], [('x/3 + x/6 = 3', 'x = 6'), ('3(x + 1) = 2x + 5', 'x = 2'), ('10 − 2(x + 1) = 2', 'x = 3'), ('x/4 − 1 = 1', 'x = 8')]),
   ('Comparar los miembros', 'Cuando hay operaciones o incógnitas en los dos lados, se calcula el valor numérico de cada miembro por separado y después se comparan.'),
   'Hacer las dos cuentas por separado evita mezclar los números de un lado con los del otro. Dentro de cada miembro se respeta la jerarquía: primero paréntesis y fracciones, después multiplicaciones y al final sumas y restas. Si los resultados no coinciden, la diferencia ayuda a buscar en qué paso apareció el error.',
   ['3(x − 2) = x + 2 con x = 4: 6 y 6 ✓.', 'x/3 + x/6 = 3 con x = 6: 2 + 1 = 3 ✓.', 'Si da 6 y 8, x = 4 no es solución.']),
 T('Escribir la solución de un problema',
   m('ecuaciones', modo='problema'),
   m('ecuaciones_x', modo='problema'),
   ('Respuesta', 'Resolver un problema con una ecuación termina con una respuesta escrita en una oración, con la unidad que corresponda y verificada en el enunciado.'),
   'El valor de x no siempre es la respuesta: a veces la pregunta pide otra cantidad que se calcula con él. Además, la solución tiene que tener sentido en la situación: una cantidad de personas no puede ser negativa ni decimal. Por eso se vuelve al enunciado y se comprueba cada dato con el número encontrado.',
   ['«El doble de un número más 7 es 31»: 2x + 7 = 31, x = 12.', 'Respuesta: «El número es 12». Control: 24 + 7 = 31.', 'Si una edad da negativa, hay un error.'])],
 'recuerda': [
  R('Verificar', 'Se reemplaza el valor encontrado en la ecuación original y se comprueba que los dos miembros den igual.', '5 · 2 − 1 = 9'),
  R('Ecuación original', 'Se verifica en la ecuación del enunciado, porque un paso intermedio con error escondería la falla.', 'en 3(x − 2) = x + 2, no en 3x − 6 = x + 2'),
  R('Cada miembro por separado', 'Se calcula el valor de cada lado respetando la jerarquía y después se comparan los dos resultados.', 'x = 4: 6 y 6'),
  R('No es solución', 'Si los dos miembros dan números distintos, el valor no cumple la ecuación y hay que revisar los pasos.', 'x = 3 en 5x − 1 = 9: 14 ≠ 9'),
  R('Respuesta del problema', 'Se escribe una oración con la cantidad pedida y su unidad, después de comprobar que tenga sentido.', 'El número es 12.')]}

ACT8 = {
'1': [
 TAP('[[error]] Agustina resolvió 4(x − 3) = 20. Tocá la línea que tiene el error.', ['Aplico la distributiva: 4x − 3 = 20', 'Sumo 3 en los dos miembros: 4x = 23', 'Divido por 4: x = 5,75'], 0, 'El 4 multiplica también al 3: 4x − 12 = 20, entonces 4x = 32 y x = 8.'),
 FB('[[secuencia]] Resolvé 5(x + 2) = 3x + 18. Distributiva: 5x + ___ = 3x + 18 → resto 3x en los dos miembros: 2x + 10 = 18 → x = ___', ['10', '4'], '5 · 2 = 10. Después 2x = 8 y x = 4. Control: 5 · 6 = 30 y 12 + 18 = 30.'),
 NUM('[[problema]] Martina tiene 12 años más que su hermano. Dentro de 3 años, el doble de la edad del hermano será igual a la edad de Martina. Si el hermano tiene x años, la ecuación es 2(x + 3) = x + 15. ¿Cuántos años tiene el hermano hoy?', 9, '2x + 6 = x + 15, entonces x = 9. Control: en 3 años él tendrá 12 y ella 24, que es el doble.', 'analizar'),
 MC('¿Cuál es la solución de 15 − 3(x − 1) = 6?', ['x = 4', 'x = 2', 'x = 10/3', 'x = −4'], 'x = 4', '−3(x − 1) = −3x + 3. Queda 18 − 3x = 6, entonces −3x = −12 y x = 4. El 2 sale si se escribe −3x − 3, sin cambiar el signo.')],
'2': [
 MC('[[comparar]] ¿Quién quitó bien los denominadores de x/3 − 1 = x/4 + 2?', ['Nico: | multiplica todo por 12 | 4x − 12 = 3x + 24', 'Ana: | multiplica todo por 12 | 4x − 1 = 3x + 2', 'Leo: | multiplica todo por 7 | 7x − 7 = 7x + 14'], 'Nico: | multiplica todo por 12 | 4x − 12 = 3x + 24', 'El mcm de 3 y 4 es 12 y multiplica a todos los términos, también al 1 y al 2. Nico llega a x = 36: 12 − 1 = 11 y 9 + 2 = 11.', 'error'),
 MEM('Uní cada ecuación con el número por el que conviene multiplicarla.', [('x/2 + x/5 = 7', '10'), ('x/4 − x/6 = 1', '12'), ('x/3 + 2 = x/9', '9'), ('x/8 = x/6 − 1', '24')], 'Es el mcm de los denominadores: de 2 y 5, 10; de 4 y 6, 12; de 3 y 9, 9; de 8 y 6, 24.'),
 NUM('Resolvé (x − 2)/3 = (x + 4)/5. ¿Cuánto vale x?', 11, 'Por 15: 5(x − 2) = 3(x + 4), o sea 5x − 10 = 3x + 12. Entonces 2x = 22 y x = 11. Control: 9/3 = 3 y 15/5 = 3.'),
 ORD('[[etapas]] Ordená los pasos para resolver x/2 + x/6 = 8.', ['Buscar el mcm de 2 y 6: es 6', 'Multiplicar cada término por 6: 3x + x = 48', 'Reducir: 4x = 48', 'Dividir por 4: x = 12'], 'Control: 12/2 + 12/6 = 6 + 2 = 8.', 'aplicar')],
'3': [
 CLA('[[esquema]] Ubicá cada ecuación según cuántas soluciones tiene.', ['Una', 'Ninguna', 'Infinitas'], [('4x − 1 = x + 8', 0), ('2(x + 5) = 2x + 1', 1), ('3x + 6 = 3(x + 2)', 2), ('x/2 + x/2 = x', 2), ('5 − x = 7 − x', 1), ('6x = 6', 0)], 'Se reduce cada miembro: si las x quedan con distinto coeficiente hay una solución; si se cancelan, una igualdad falsa da ninguna y una verdadera, infinitas.'),
 TAP('[[error]] Facundo analizó 3(x + 1) = 3x + 3. Tocá la línea que tiene el error.', ['Distributiva: 3x + 3 = 3x + 3', 'Resto 3x en los dos miembros: 3 = 3', 'Como no queda x, no tiene solución'], 2, 'Quedó una igualdad verdadera, 3 = 3: se cumple para cualquier x. Es una identidad, con infinitas soluciones.'),
 TF('La ecuación 7x + 2 = 2 + 7x se cumple para x = 100.', 'Verdadero', 'Es una identidad: los dos miembros son iguales para cualquier valor, también para 100.', 'analizar'),
 NUM('¿Qué número tiene que ir en el lugar de k para que 4x + k = 2(2x + 3) sea una identidad?', 6, '2(2x + 3) = 4x + 6. Para que los dos miembros sean iguales, k tiene que valer 6.', 'analizar')],
'4': [
 NUM('[[simulador:x,0,8,1;Primer miembro 3x − 4,3*x-4;Segundo miembro x + 6,x+6]] Mové el control hasta que los dos miembros den lo mismo. ¿Cuál es la solución de 3x − 4 = x + 6?', 5, 'Con x = 5 el primer miembro da 3 · 5 − 4 = 11 y el segundo 5 + 6 = 11. Es el único valor en el que coinciden.'),
 MC('[[comparar]] El problema dice: «Un número más su tercera parte da 32». ¿Qué respuesta está bien?', ['Juli: | x + x/3 = 32 → x = 24 | El número es 24.', 'Pedro: | x + x/3 = 32 → x = 24 | La tercera parte es 24.', 'Mica: | x + 3x = 32 → x = 8 | El número es 8.'], 'Juli: | x + x/3 = 32 → x = 24 | El número es 24.', 'Por 3: 3x + x = 96 y x = 24. Control: 24 + 8 = 32. Pedro confunde qué es 24 y Mica escribió el triple en lugar de la tercera parte.', 'analizar'),
 MS('Marcá todas las ecuaciones que tienen solución x = 3. Verificá reemplazando.', ['2(x + 1) = 8', 'x/3 + 4 = 5', '5x − 6 = 2x + 3', 'x/6 + x/2 = 2', '4(x − 2) = x', '7 − x = 2x'], ['2(x + 1) = 8', 'x/3 + 4 = 5', '5x − 6 = 2x + 3', 'x/6 + x/2 = 2'], 'Con x = 3: 2 · 4 = 8; 1 + 4 = 5; 9 y 9; 0,5 + 1,5 = 2. En cambio 4 · 1 = 4 no es 3, y 7 − 3 = 4 no es 6.'),
 FB('[[secuencia]] Verificá si x = −2 es solución de 4 − 3x = x + 12. Primer miembro: 4 − 3 · (−2) = ___ → segundo miembro: −2 + 12 = ___ → como dan igual, sí es solución', ['10', '10'], '4 + 6 = 10 y −2 + 12 = 10: los dos miembros coinciden.')],
'5': [
 escape(NUM('Relámpago. Resolvé 2(x + 4) = 18.', 5, '2x + 8 = 18, 2x = 10 y x = 5.')),
 sopa(['MIEMBRO', 'IDENTIDAD', 'VERIFICAR', 'DESPEJAR', 'DENOMINADOR', 'IGUALDAD'], 'Encontrá en la sopa de letras seis palabras clave de las ecuaciones.', 'Son las palabras clave de la misión.'),
 MEM('Relámpago. Uní cada ecuación con su solución.', [('x/5 = 3', '15'), ('3(x − 1) = 9', '4'), ('2x + 1 = x + 1', '0'), ('x/2 + x/2 = 7', '7')], 'x = 15 porque 15/5 = 3; 3x − 3 = 9 da x = 4; restando x + 1 queda x = 0; x/2 + x/2 = x, así que x = 7.'),
 MC('Relámpago. 6x − 2 = 6x + 2 tiene…', ['ninguna solución', 'una solución', 'infinitas soluciones'], 'ninguna solución', 'Las x se cancelan y queda −2 = 2, que es falso.', 'analizar')]}

EX8 = [
 [1, NUM('Resolvé 6(x − 2) = 4x + 6. ¿Cuánto vale x?', 9, '6x − 12 = 4x + 6, entonces 2x = 18 y x = 9.')],
 [1, MC('¿Cuál es el primer paso correcto para resolver 9 − 2(x + 4) = 5?', ['9 − 2x − 8 = 5', '9 − 2x + 8 = 5', '7(x + 4) = 5', '9 − 2x + 4 = 5'], '9 − 2x − 8 = 5', 'El −2 multiplica a x y a 4: −2x − 8. No se puede restar 9 − 2 antes, porque el 2 está multiplicando al paréntesis.', 'error')],
 [1, TAP('Emilia resolvió 3(2x − 1) = 15. Tocá la primera línea que tiene un error.', ['6x − 3 = 15', '6x = 12', 'x = 2'], 1, 'Para sacar el −3 se suma 3 en los dos miembros: 6x = 18, entonces x = 3.')],
 [2, NUM('Resolvé x/4 + x/12 = 8. ¿Cuánto vale x?', 24, 'Por 12: 3x + x = 96, entonces 4x = 96 y x = 24.')],
 [2, FB('Para resolver x/6 − 2 = x/9 se multiplica todo por ___ y queda 3x − ___ = 2x.', ['18', '36'], 'El mcm de 6 y 9 es 18. El 2 también se multiplica: 18 · 2 = 36. Después x = 36.')],
 [2, KW('Un compañero multiplicó x/2 + 3 = 7 por 2 y escribió x + 3 = 14. Explicá cuál es el error.', [['tambien', 'también', 'todos', 'cada', 'olvid*'], ['6', 'multiplic*', 'por 2']], 'El 3 también se multiplica por 2: queda x + 6 = 14, entonces x = 8.', 2, 'error')],
 [3, CLA('Ubicá cada ecuación según su cantidad de soluciones.', ['Una', 'Ninguna', 'Infinitas'], [('8x − 3 = 5x', 0), ('4(x − 2) = 4x − 2', 1), ('x + x + x = 3x', 2), ('2x/2 = x + 1', 1)], '8x − 3 = 5x da x = 1. 4x − 8 = 4x − 2 queda −8 = −2, falso. x + x + x = 3x siempre. 2x/2 = x, así que queda 0 = 1, falso.')],
 [3, TF('Si al resolver una ecuación queda 0 = 0, la ecuación no tiene solución.', 'Falso', 'Una igualdad verdadera significa que cualquier número cumple la ecuación: tiene infinitas soluciones.', 'error')],
 [3, NUM('¿Qué valor tiene que tener a para que ax + 5 = 3x + 1 NO tenga solución?', 3, 'Si a = 3, las x se cancelan y queda 5 = 1, que es falso.', 'analizar')],
 [4, MC('¿Cuál de estos valores es solución de 2(x − 3) = x − 1?', ['5', '3', '1', '−1'], '5', 'Con 5: 2 · 2 = 4 y 5 − 1 = 4. Con 3: 0 y 2; con 1: −4 y 0; con −1: −8 y −2.')],
 [4, KW('Explicá por qué conviene verificar una solución en la ecuación original y no en uno de los pasos intermedios.', [['error*', 'equivoc*', 'mal'], ['original', 'enunciado', 'primera', 'principio']], 'Si hubo un error al transformar la ecuación, los pasos que siguen ya están mal y la verificación lo escondería. En la original se ve si el valor la cumple de verdad.', 2, 'analizar')],
 [4, NUM('La suma de tres números consecutivos es 87. Si el menor es x, la ecuación es x + (x + 1) + (x + 2) = 87. ¿Cuál es el mayor de los tres?', 30, '3x + 3 = 87 y x = 28. Los números son 28, 29 y 30: el mayor es 30. La pregunta no pide x.', 'analizar')],
 [4, ORD('Ordená los pasos para resolver: «el triple de un número menos 5 es igual al número más 9».', ['Llamar x al número', 'Plantear 3x − 5 = x + 9', 'Resolver: 2x = 14, x = 7', 'Verificar: 21 − 5 = 16 y 7 + 9 = 16', 'Responder: el número es 7'], 'Se plantea, se resuelve, se verifica en el enunciado y se responde con una oración.', 'aplicar')]]

CAR8 = {
 '1': CARPETA(['Resolvé y verificá: 5(x − 3) = 2x + 6.',
               'Resolvé: 12 − 3(x + 2) = 0.',
               'Resolvé 4(x + 1) − 2(x − 3) = 3x + 4 mostrando cada paso.',
               'Un compañero resolvió 2(x + 5) = 18 escribiendo 2x + 5 = 18 y x = 6,5. Explicá el error y resolvé bien.'],
              ['aplicar', 'aplicar', 'aplicar', 'error'],
              ['5x − 15 = 2x + 6 → 3x = 21 → x = 7. Control: 5 · 4 = 20 y 14 + 6 = 20.', '12 − 3x − 6 = 0 → 6 − 3x = 0 → x = 2.', '4x + 4 − 2x + 6 = 3x + 4 → 2x + 10 = 3x + 4 → x = 6.', 'El 2 multiplica también al 5: 2x + 10 = 18 → x = 4.']),
 '2': CARPETA(['Resolvé: x/3 + x/5 = 16.',
               'Resolvé: x/2 − 3 = x/5 + 3.',
               'Resolvé (x + 4)/3 = (x − 2)/2 y verificá en la ecuación original.',
               'Un compañero multiplicó (x − 1)/4 + 2 = 5 por 4 y escribió x − 1 + 2 = 20. Explicá el error y resolvé bien.'],
              ['aplicar', 'aplicar', 'analizar', 'error'],
              ['Por 15: 5x + 3x = 240 → x = 30.', 'Por 10: 5x − 30 = 2x + 30 → 3x = 60 → x = 20.', 'Por 6: 2(x + 4) = 3(x − 2) → 2x + 8 = 3x − 6 → x = 14. Control: 18/3 = 6 y 12/2 = 6.', 'El 2 también se multiplica por 4: x − 1 + 8 = 20 → x = 13.']),
 '3': CARPETA(['Decidí cuántas soluciones tiene cada ecuación: a) 3x + 7 = 3x − 1; b) 5x − 2 = 2x + 7; c) 2(x − 4) = 2x − 8.',
               'Escribí una ecuación con x en los dos miembros que no tenga solución y otra que sea una identidad.',
               'Analizá 3(x + 2) − x = 2(x + 3): ¿cuántas soluciones tiene? Mostrá cómo lo decidiste.',
               'Un compañero dice que 4x = 2x no tiene solución porque «no hay números sueltos». Explicá si tiene razón.'],
              ['aplicar', 'analizar', 'analizar', 'error'],
              ['a) Ninguna: queda 7 = −1. b) Una: x = 3. c) Infinitas: queda −8 = −8.', 'Por ejemplo, 2x + 1 = 2x + 4 (ninguna) y 3(x + 1) = 3x + 3 (identidad).', '3x + 6 − x = 2x + 6 → 2x + 6 = 2x + 6: es una identidad, con infinitas soluciones.', 'No: 2x = 0, entonces x = 0. Tiene una solución.']),
 '4': CARPETA(['Verificá si x = 3 es solución de 4(x − 1) = 2x + 2.',
               'Verificá si x = 12 es solución de x/4 + x/6 = 5.',
               '«Si al doble de un número le restás 9, obtenés lo mismo que si a su mitad le sumás 3.» Planteá la ecuación, resolvela, verificá en el enunciado y escribí la respuesta.',
               'Un compañero resolvió 3x + 2 = x + 10, obtuvo x = 4 y verificó en 2x = 8. Explicá por qué esa verificación no alcanza y verificá bien.'],
              ['aplicar', 'aplicar', 'analizar', 'error'],
              ['4 · 2 = 8 y 6 + 2 = 8: sí es solución.', '12/4 + 12/6 = 3 + 2 = 5: sí es solución.', '2x − 9 = x/2 + 3 → por 2: 4x − 18 = x + 6 → 3x = 24 → x = 8. Control: 16 − 9 = 7 y 4 + 3 = 7. El número es 8.', 'Verificó en un paso intermedio, que podía estar mal. En la original: 3 · 4 + 2 = 14 y 4 + 10 = 14, sí es solución.'])}


def ajustes(act, ex, car):
    def f(M):
        M['act'] = act; M['examen'] = ex
        for n, fn in car.items(): fn(M['niveles'][n])
    return f

solo = sys.argv[1:] or ['7', '8']
if '7' in solo: guardar('contenido/matematica-2/mision-7/mision-7.json', L7, ajustes=ajustes(ACT7, EX7, CAR7))
if '8' in solo: guardar('contenido/matematica-2/mision-8/mision-8.json', L8, ajustes=ajustes(ACT8, EX8, CAR8))
