# -*- coding: utf-8 -*-
# Matemática II (Avanzado, Año 2) · Misiones 3 y 4: lección interactiva (reemplaza al PDF), 4 actividades por nivel, 4 generales y examen.
# La carpeta NO se toca.
import sys, random
sys.path.insert(0, 'tools/interactiva'); from armar import *

AZ = random.Random(234)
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
def KW(p, grupos, ref, e, n='analizar'): return Q('keywords', p, {}, {'grupos': grupos, 'minimo': 2, 'r': ref} if False else {'grupos': grupos, 'minimo': 1}, e, n)

# =====================================================================================================
# MISIÓN 3 · POTENCIACIÓN Y RADICACIÓN
# =====================================================================================================
L3 = {}
L3['1'] = {'temas': [
 T('Base y exponente',
   m('potencias_explorar'),
   m('potencias_n_x', modo='base_exp'),
   ('Potencia', 'Una potencia es una forma corta de escribir una multiplicación en la que todos los factores son el mismo número, llamado base.'),
   'El número chico de arriba es el exponente y cuenta cuántos factores hay. Con exponente uno queda la base sola, y con exponente cero el resultado es uno siempre que la base no sea cero.',
   ['7 × 7 × 7 se escribe 7³.', '(−6)² = 36, porque son dos factores.', '19⁰ = 1 y 19¹ = 19.']),
 T('Producto y cociente de igual base',
   m('potencias_n', modo='producto'),
   unir('Uní cada cuenta con la potencia que resulta.', [('4² × 4³', '4⁵'), ('4⁷ ÷ 4³', '4⁴'), ('9⁵ × 9', '9⁶'), ('9⁸ ÷ 9⁶', '9²')], [('3⁴ × 3⁴', '3⁸'), ('3⁹ ÷ 3²', '3⁷'), ('12³ × 12²', '12⁵'), ('12⁶ ÷ 12⁵', '12¹')]),
   ('Misma base', 'Cuando se multiplican potencias de igual base se suman los exponentes, y cuando se dividen se restan, sin tocar la base.'),
   'Las dos reglas salen de contar factores. Al multiplicar se juntan todos en una sola tira, y al dividir se van cancelando de a pares. Por eso solamente funcionan cuando la base es la misma.',
   ['(2/5)⁴ × (2/5)³ = (2/5)⁷.', '11⁹ ÷ 11⁶ = 11³.', 'Con 3² × 5² no se pueden sumar.']),
 T('Potencia de una potencia y de una fracción',
   m('fracciones', modo='potencia'),
   eleg('Elegí el resultado correcto de cada potencia.', [
     ('(7²)³ como una sola potencia de 7', ['7 elevado a 6', '7 elevado a 5', '7 elevado a 8'], 'Contá cuántas veces aparece el 7.'),
     ('(3/4)² escrito como fracción', ['9/16', '6/8', '9/4'], 'Se elevan las dos partes.'),
     ('(2 × 5)³', ['1000', '30', '100'], 'Podés elevar cada factor.'),
     ('(−5/3)² escrito como fracción', ['25/9', '−25/9', '10/6'], 'Mirá si el exponente es par.')]),
   ('Exponente sobre exponente', 'Elevar una potencia a otro exponente es repetirla varias veces, y por eso el resultado se escribe multiplicando los dos exponentes entre sí.'),
   'En una fracción el exponente alcanza al numerador y también al denominador. Lo mismo ocurre con un producto, porque cada factor queda elevado. Con una suma, en cambio, esto no se puede hacer.',
   ['(7²)³ = 7⁶.', '(3/4)² = 9/16.', '(2 × 5)³ = 2³ × 5³.'])],
 'recuerda': [
  R('Potencia', 'El exponente indica cuántas veces aparece la base como factor dentro de la multiplicación que se abrevia.', '7³ = 343'),
  R('Producto', 'Al multiplicar potencias que tienen la misma base se conserva la base y se suman sus exponentes.', '11² × 11⁵ = 11⁷'),
  R('Cociente', 'Al dividir potencias que tienen la misma base se conserva la base y se restan sus exponentes.', '11⁹ ÷ 11⁶ = 11³'),
  R('Potencia de potencia', 'Cuando una potencia se eleva a otro exponente se conserva la base y se multiplican los exponentes.', '(7²)³ = 7⁶')]}

L3['2'] = {'temas': [
 T('Dar vuelta la base',
   m('racionales', modo='exp_neg'),
   m('racionales_x', modo='exp_neg'),
   ('Exponente negativo', 'Un exponente negativo pide escribir la inversa de la base y después elevarla al mismo número, pero ya con signo positivo.'),
   'La inversa de una fracción se arma intercambiando numerador y denominador. Un entero se piensa con un uno debajo, así que su inversa es uno sobre ese número. La base nunca puede ser cero.',
   ['(2/7)⁻² = (7/2)² = 49/4.', '6⁻² = (1/6)² = 1/36.', 'El menos no pasa al resultado.']),
 T('De dónde sale la regla',
   tabla('Bajando el exponente de la base 5', ['Potencia', 'Cómo sale', 'Valor'], [['5²', '5 × 5', '25'], ['5¹', '25 ÷ 5', '5'], ['5⁰', '5 ÷ 5', '1'], ['5⁻¹', '1 ÷ 5', '1/5'], ['5⁻²', '1/5 ÷ 5', '1/25']], 'Cada renglón es el anterior dividido por 5.'),
   unir('Uní cada potencia con la fracción que vale lo mismo.', [('4⁻²', '1/16'), ('7⁻¹', '1/7'), ('3⁻³', '1/27'), ('10⁻³', '1/1000')], [('9⁻¹', '1/9'), ('2⁻⁵', '1/32'), ('6⁻²', '1/36'), ('5⁻³', '1/125')]),
   ('Un patrón que sigue', 'Cada vez que el exponente baja una unidad, el valor de la potencia se divide por la base, incluso después de pasar el cero.'),
   'Por eso los exponentes negativos no son un invento aparte, sino que continúan la misma lista. También así se entiende que el exponente cero valga uno: es la base dividida por sí misma.',
   ['De 5¹ a 5⁰ se divide por 5.', 'De 5⁰ a 5⁻¹ se vuelve a dividir.', 'Los valores se achican, pero siguen positivos.']),
 T('Cuentas con exponente negativo',
   cuenta(('5⁻¹ + 3/10', [
     ('[5⁻¹] + 3/10', 'Primero se resuelve la potencia. El exponente −1 pide invertir la base: la inversa de 5 es 1/5.'),
     ('[1/5] + 3/10', 'Para sumar hacen falta denominadores iguales. 10 es 5 × 2, así que multiplicamos por 2 arriba y abajo: 1/5 = 2/10.'),
     ('[2/10 + 3/10]', 'Con el mismo denominador se suman los numeradores, 2 + 3 = 5, y el 10 se mantiene.'),
     ('[5/10]', 'Arriba y abajo se pueden dividir por 5: 5 ÷ 5 = 1 y 10 ÷ 5 = 2.'),
     ('1/2', 'El resultado es un medio.')])),
   orden('Ordená las líneas de la resolución, de la primera a la última.', ['(3/2)⁻² + 5/9', '(2/3)² + 5/9', '4/9 + 5/9', '1'], ['6 × 4⁻¹ − 1/2', '6 × 1/4 − 1/2', '3/2 − 1/2', '1']),
   ('Primero la potencia', 'En una cuenta combinada, cada potencia con exponente negativo se convierte antes en una fracción, y después se respeta la jerarquía habitual.'),
   'Conviene reescribir una sola cosa en cada renglón, para ver con claridad qué cambió. Cuando todas las potencias quedan como fracciones, la cuenta se resuelve igual que las que ya conocés.',
   ['3⁻¹ + 1/6 = 2/6 + 1/6.', '8 × 2⁻² = 8 × 1/4 = 2.', 'La potencia va antes que el producto.'])],
 'recuerda': [
  R('Inversa', 'Un exponente negativo indica que hay que invertir la base y elevarla al mismo exponente pero positivo.', '(2/7)⁻² = 49/4'),
  R('Signo', 'El signo menos que está en el exponente no convierte en negativo el resultado de la potencia.', '6⁻² = 1/36'),
  R('Patrón', 'Cada vez que el exponente disminuye una unidad, el valor anterior de la potencia se divide por la base.', '5⁰ = 1 y 5⁻¹ = 1/5'),
  R('Combinadas', 'Primero se transforma cada potencia en una fracción y recién después se resuelven las demás operaciones.', '8 × 2⁻² = 2')]}

L3['3'] = {'temas': [
 T('La operación que deshace la potencia',
   m('raiz_explorar'),
   m('potencias_n_x', modo='raiz_cubica'),
   ('Raíz', 'La raíz de un número es el valor que, elevado al índice indicado, vuelve a dar el número que está escrito debajo del signo.'),
   'En la raíz cuadrada el índice es dos y no hace falta escribirlo. En la raíz cúbica, en cambio, el índice es el número tres. Una raíz cuadrada se toma siempre positiva, y la cúbica de un número negativo da un resultado negativo.',
   ['√121 = 11, porque 11² = 121.', '∛64 = 4, porque 4³ = 64.', '∛(−125) = −5.']),
 T('Raíces de fracciones',
   m('racionales', modo='raiz_frac'),
   eleg('Elegí el valor de cada raíz.', [
     ('√(49/100)', ['7/10', '49/10', '7/50'], 'Buscá la raíz arriba y abajo.'),
     ('∛(1/64)', ['1/4', '1/8', '1/32'], '¿Qué número al cubo da 64?'),
     ('√(121/36)', ['11/6', '121/6', '11/18'], 'Son dos cuadrados conocidos.'),
     ('∛(−27/125)', ['−3/5', '3/5', '−9/25'], 'El índice impar conserva el signo.')]),
   ('Arriba y abajo', 'Para calcular la raíz de una fracción se saca la raíz del numerador y la raíz del denominador, usando en las dos el mismo índice.'),
   'Se comprueba elevando el resultado: tiene que volver a aparecer la fracción de partida. Si la fracción se puede simplificar antes, conviene hacerlo, porque a veces recién entonces aparecen cuadrados conocidos.',
   ['√(49/100) = 7/10.', '√(18/50) = √(9/25) = 3/5.', 'Control: (3/5)² = 9/25.']),
 T('Qué se puede separar',
   cuenta(('√(100 − 64) · hay una resta', [
     ('√([100 − 64])', 'Debajo de la raíz hay una resta, así que no se separa. Primero se resta: 100 − 64 = 36.'),
     ('[√36]', 'Ahora se busca qué número multiplicado por sí mismo da 36. Es 6, porque 6 × 6 = 36.'),
     ('6', 'Separando mal quedaba √100 − √64 = 10 − 8 = 2, que no es lo mismo.')]),
    ('√(25 × 4) · hay un producto', [
     ('[√(25 × 4)]', 'Debajo hay una multiplicación, así que la raíz se puede repartir en las dos partes.'),
     ('[√25] × [√4]', '√25 = 5 porque 5 × 5 = 25, y √4 = 2 porque 2 × 2 = 4.'),
     ('[5 × 2]', 'Se multiplican los dos resultados.'),
     ('10', 'Control: 25 × 4 = 100, y √100 = 10.')])),
   clas('¿La igualdad está bien separada?', ['Está bien', 'Está mal'], [['√(25 × 4) = √25 × √4', 0], ['√(81 ÷ 9) = √81 ÷ √9', 0], ['√(36 + 64) = √36 + √64', 1], ['√(169 − 25) = √169 − √25', 1], ['∛(8 × 27) = ∛8 × ∛27', 0], ['√(1 + 49) = √1 + √49', 1]]),
   ('Producto sí, suma no', 'La raíz se puede repartir cuando debajo hay una multiplicación o una división, pero no cuando hay una suma o una resta.'),
   'Alcanza con probar las dos maneras con números conocidos para ver que dan distinto. Si debajo del signo hay una suma o una resta, primero se resuelve esa cuenta y después se saca la raíz.',
   ['√(25 × 4) = 5 × 2 = 10.', '√(100 − 64) = √36 = 6.', 'En cambio 10 − 8 = 2.'])],
 'recuerda': [
  R('Raíz', 'Calcular una raíz es buscar qué número elevado al índice da el valor que está debajo del signo.', '∛64 = 4'),
  R('Fracción', 'La raíz de una fracción se calcula sacando por separado la raíz del numerador y la del denominador.', '√(49/100) = 7/10'),
  R('Producto', 'La raíz de una multiplicación es igual a la multiplicación de las raíces de cada uno de los factores.', '√(25 × 4) = 10'),
  R('Suma y resta', 'Cuando debajo de la raíz hay una suma o una resta, primero se resuelve esa cuenta completa.', '√(100 − 64) = 6')]}

L3['4'] = {'temas': [
 T('Escribir en notación científica',
   m('notacion_cientifica'),
   m('notacion'),
   ('Notación científica', 'Es una manera de escribir un número como un valor entre uno y diez, sin llegar al diez, multiplicado por una potencia de diez.'),
   'Sirve para trabajar con cantidades enormes o diminutas sin llenar la hoja de ceros. Se corre la coma hasta que quede una sola cifra distinta de cero adelante, y se cuentan los lugares que se movió.',
   ['93.000.000 = 9,3 × 10⁷.', '0,000058 = 5,8 × 10⁻⁵.', '12 × 10³ todavía no está bien.']),
 T('Volver a la forma común',
   m('potencias10'),
   m('potencias10_x'),
   ('Potencias de diez', 'Multiplicar por una potencia de diez corre la coma hacia la derecha, y usar un exponente negativo la corre hacia la izquierda.'),
   'El exponente dice exactamente cuántos lugares se mueve la coma. Cuando se acaban las cifras se completa con ceros. Un exponente positivo agranda el número y uno negativo lo achica, sin volverlo negativo.',
   ['7,2 × 10⁴ = 72.000.', '6,1 × 10⁻³ = 0,0061.', '10⁻² es lo mismo que 0,01.']),
 T('Multiplicar y ajustar',
   cuenta(('(7 × 10⁵) × (8 × 10⁻²)', [
     ('7 × 10⁵ × 8 × 10⁻²', 'Es todo una multiplicación, así que se puede cambiar el orden: los números de adelante juntos y las potencias de diez juntas.'),
     ('[7 × 8] × 10⁵ × 10⁻²', 'Primero los números de adelante: 7 × 8 = 56.'),
     ('56 × [10⁵ × 10⁻²]', 'Las dos potencias tienen base 10: se suman los exponentes, 5 + (−2) = 3.'),
     ('[56] × 10³', '56 no puede quedar adelante, porque tiene que ser menor que 10. Se escribe 56 = 5,6 × 10.'),
     ('5,6 × [10 × 10³]', 'Ese 10 tiene exponente 1 y se junta con 10³: 1 + 3 = 4.'),
     ('5,6 × 10⁴', 'Ya está en notación científica.')])),
   eleg('Elegí el resultado escrito en notación científica.', [
     ('(3 × 10⁶) × (2 × 10²)', ['6 × 10⁸', '6 × 10¹²', '5 × 10⁸'], 'Los exponentes se suman.'),
     ('(5 × 10⁴) × (6 × 10³)', ['3 × 10⁸', '30 × 10⁷', '3 × 10⁷'], 'Revisá si el primer número pasa de 10.'),
     ('(9 × 10⁷) ÷ (3 × 10²)', ['3 × 10⁵', '3 × 10⁹', '6 × 10⁵'], 'Al dividir, los exponentes se restan.'),
     ('(2 × 10⁻⁵) × (4 × 10⁸)', ['8 × 10³', '8 × 10⁻⁴⁰', '8 × 10¹³'], 'Sumá teniendo en cuenta el signo.')]),
   ('Dos cuentas separadas', 'Para multiplicar en notación científica se operan por un lado los números de adelante y por el otro las potencias de diez.'),
   'Al terminar hay que revisar el primer número. Si llegó a diez o lo superó, o si quedó menor que uno, se corre la coma y se corrige el exponente para que la cantidad no cambie.',
   ['56 × 10³ = 5,6 × 10⁴.', '0,4 × 10⁶ = 4 × 10⁵.', 'La cantidad es la misma antes y después.'])],
 'recuerda': [
  R('Formato', 'El número de adelante tiene que ser mayor o igual que uno y menor que diez, siempre por una potencia.', '9,3 × 10⁷'),
  R('Exponente', 'El exponente es positivo para cantidades grandes y negativo para cantidades menores que una unidad entera.', '5,8 × 10⁻⁵'),
  R('Vuelta', 'Para volver a la forma común se corre la coma tantos lugares como indica el exponente de diez.', '7,2 × 10⁴ = 72.000'),
  R('Ajuste', 'Si el número de adelante queda fuera del intervalo permitido, se corre la coma y se corrige el exponente.', '56 × 10³ = 5,6 × 10⁴')]}

ACT3 = {
'1': [
 TAP('[[error]] Para saber cuántos cubitos hay en una torre, Ailén calculó 4³. Tocá la línea que tiene el error.', ['La base es 4 y el exponente es 3', 'Tengo que usar tres veces el 4', 'Entonces hago 4 × 3 = 12', 'Hay 12 cubitos'], 2, 'Se multiplica 4 × 4 × 4 = 64.'),
 UNI('[[memorama]] Uní cada cuenta con la potencia única que le corresponde.', [('6² × 6⁵', '6 elevado a 7'), ('6⁹ ÷ 6⁵', '6 elevado a 4'), ('(6²)⁵', '6 elevado a 10'), ('6⁸ ÷ 6', '6 elevado a 7 menos nada: 6⁷ por división')], 'Sumar, restar o multiplicar exponentes.'),
 NUM('Un juego reparte fichas en (2⁶ ÷ 2⁴) × 2³ casilleros. ¿Cuántos casilleros son?', 32, '2² × 2³ = 2⁵ = 32.'),
 SA('El vidrio de un acuario cúbico tiene aristas de 3/4 de metro. Escribí como fracción su volumen, (3/4)³.', ['27/64'], '3³ = 27 y 4³ = 64.')],
'2': [
 MC('[[comparar]] Tres chicos calcularon 5⁻² para una planilla. ¿Quién lo hizo bien?', ['Mía: | invirtió y elevó | 1/25', 'Toto: | puso el signo adelante | −25', 'Pau: | multiplicó 5 por −2 | −10'], 'Mía: | invirtió y elevó | 1/25', 'Se invierte la base y se eleva.', 'error'),
 CLA('[[balanza]] Sin usar calculadora, ubicá cada potencia según si vale más o menos que 1.', ['Más que 1', 'Menos que 1'], [('(1/5)⁻²', 0), ('(2/9)⁻¹', 0), ('7⁻²', 1), ('(8/3)⁻¹', 1)], 'Al invertir cambia cuál parte es mayor.'),
 FB('[[secuencia]] Completá: (4/5)⁻² = (___ /4)² = ___ /16', ['5', '25'], 'Se invierte y se elevan las dos partes.'),
 NUM('En un concurso hay que dar el valor de 12 × 2⁻³. ¿Qué número es? Podés escribirlo con coma.', 1.5, '12 × 1/8 = 1,5.')],
'3': [
 NUM('Una huerta cuadrada ocupa 196 metros cuadrados. ¿Cuántos metros mide cada lado?', 14, '14² = 196.'),
 SA('Un panel cuadrado tiene un área de 25/64 de metro cuadrado. Escribí como fracción cuánto mide su lado.', ['5/8'], '√25 = 5 y √64 = 8.'),
 TAP('[[error]] Simón calculó √(144 + 25) para medir un cable. Tocá la línea que tiene el error.', ['Tengo que calcular √(144 + 25)', 'Separo: √144 + √25', 'Eso da 12 + 5', 'El cable mide 17'], 1, 'Primero se suma: √169 = 13.'),
 UNI('[[memorama]] Uní cada raíz con su valor.', [('√(4 × 81)', '18'), ('∛216', '6'), ('√(400 ÷ 16)', '5'), ('√(225 − 144)', '9')], 'En la resta, primero se resta.')],
'4': [
 ORD('[[etapas]] Un museo ordena cuatro longitudes en metros para una muestra. Ordenalas de la más chica a la más grande.', ['2,5 × 10⁻⁶', '8 × 10⁻⁴', '1,2 × 10²', '3 × 10⁵'], 'Primero se miran los exponentes.'),
 MS('[[chequeo]] Marcá TODOS los números que ya están escritos en notación científica.', ['4,7 × 10⁵', '9 × 10⁻³', '47 × 10⁴', '0,47 × 10⁶', '1,06 × 10⁸'], ['4,7 × 10⁵', '9 × 10⁻³', '1,06 × 10⁸'], 'El primer número va de 1 a menos de 10.', 'analizar'),
 FB('Una bacteria mide 0,0000023 metros. En notación científica es 2,3 × 10 elevado a ___ .', [['−6', '-6']], 'La coma se corre 6 lugares a la derecha.'),
 MC('Un satélite recorre (8 × 10³) metros por segundo durante 5 × 10² segundos. ¿Cuántos metros recorre?', ['4 × 10⁶', '4 × 10⁵', '13 × 10⁵', '40 × 10⁶'], '4 × 10⁶', '40 × 10⁵ = 4 × 10⁶.')],
'5': [
 FB('[[secuencia]] Relámpago. Completá: 7⁶ ÷ 7⁴ = 7 elevado a ___ → y eso vale ___', ['2', '49'], 'Se restan los exponentes.'),
 MC('Relámpago. ¿Cuánto es 8⁻¹?', ['1/8', '−8', '8/1'], '1/8', 'Es la inversa.'),
 TF('Relámpago. √(64 + 36) es igual a 14.', 'Falso', 'Es √100 = 10.', 'error'),
 UNI('[[memorama]] Relámpago. Uní cada número con su notación científica.', [('6.000', '6 × 10³'), ('0,006', '6 × 10⁻³'), ('600.000', '6 × 10⁵'), ('0,6', '6 × 10⁻¹')], 'Contá los lugares de la coma.')]}
ACT3['1'][1] = UNI('[[memorama]] Uní cada cuenta con la potencia única que le corresponde.', [('6² × 6⁵', '6⁷'), ('6⁹ ÷ 6⁵', '6⁴'), ('(6²)⁵', '6¹⁰'), ('6³ × 6⁵', '6⁸')], 'Sumar, restar o multiplicar exponentes.')

EX3 = [
 [1, MC('Un dato se guarda como (5²)⁴. ¿Cómo se escribe con una sola potencia de 5?', ['5⁸', '5⁶', '5¹⁶', '25⁶'], '5⁸', 'Los exponentes se multiplican.')],
 [1, TF('Valentín afirma: «9⁰ y 9¹ valen lo mismo, porque son exponentes muy chicos». ¿Es verdadero lo que afirma?', 'Falso', '9⁰ = 1 y 9¹ = 9.', 'error')],
 [1, NUM('Una caja guarda 3⁷ ÷ 3⁴ cajitas. ¿Cuántas cajitas son?', 27, '3³ = 27.')],
 [1, SA('Una baldosa cuadrada mide 5/9 de metro de lado. Escribí como fracción su área, (5/9)².', ['25/81'], 'Se elevan las dos partes.')],
 [2, UNI('Una app pide convertir potencias en fracciones. Uní cada una con su valor.', [('(1/3)⁻²', '9'), ('3⁻²', '1/9'), ('(5/2)⁻¹', '2/5'), ('(2/5)⁻¹', '5/2')], 'Se invierte la base.')],
 [2, KW('Una compañera escribió que 4⁻² es igual a −16. Explicá su error y decí cuánto vale en realidad.', [['invert*', 'inversa', 'dar vuelta', 'da vuelta', 'invierte'], ['1/16']], 'El exponente negativo no cambia el signo: invierte la base. Vale 1/16.', '4⁻² = 1/16.', 'error')],
 [2, NUM('Para una receta de laboratorio se calcula 10 × 5⁻¹ + 7. ¿Qué número da?', 9, '10 × 1/5 = 2 y 2 + 7 = 9.')],
 [3, MC('Un cubo de hielo tiene un volumen de 343 centímetros cúbicos. ¿Cuánto mide su arista en centímetros?', ['7', '9', '49', '114'], '7', '7³ = 343.')],
 [3, CLA('Antes de resolver, ubicá cada expresión según si la raíz se puede separar en dos raíces.', ['Se puede separar', 'No se puede separar'], [('√(16 × 49)', 0), ('√(100 ÷ 4)', 0), ('√(16 + 49)', 1), ('√(100 − 4)', 1)], 'Solo con productos y cocientes.')],
 [3, FB('Para calcular √(64/225), la raíz del numerador es ___ y la del denominador es ___ .', ['8', '15'], '8² = 64 y 15² = 225.')],
 [4, SA('Un país tiene 47.000.000 de árboles registrados. Escribí esa cantidad en notación científica, así: número x 10^exponente.', ['4,7 x 10^7', '4,7x10^7', '4,7 × 10⁷', '4,7×10⁷', '4.7 x 10^7', '4.7x10^7', '4,7 x 10⁷', '4,7 x 10 ^ 7'], 'La coma se corre 7 lugares.')],
 [4, MC('Un compañero multiplicó (4 × 10⁶) × (7 × 10²) y dejó escrito 28 × 10⁸. ¿Cuál es la forma correcta en notación científica?', ['2,8 × 10⁹', '2,8 × 10⁷', '28 × 10¹²', '0,28 × 10⁸'], '2,8 × 10⁹', 'Se corre la coma y se suma 1 al exponente.', 'error')],
 [4, ORD('Cuatro distancias de un proyecto están en notación científica. Ordenalas de menor a mayor.', ['9 × 10⁻⁵', '2 × 10⁻²', '5 × 10³', '1,5 × 10⁴'], 'Se comparan primero los exponentes.')]]
# =====================================================================================================
# MISIÓN 4 · PROPORCIONALIDAD DIRECTA E INVERSA
# =====================================================================================================
L4 = {}
L4['1'] = {'temas': [
 T('Cuándo es directa',
   m('proporcionalidad', modo='directa'),
   clas('¿Las dos magnitudes son directamente proporcionales?', ['Sí, es directa', 'No es directa'], [['Cuadernos iguales y total a pagar', 0], ['Lado de un cuadrado y su perímetro', 0], ['Edad de una persona y su altura', 1], ['Horas con el mismo sueldo por hora y cobro', 0], ['Goles de un equipo y minutos jugados', 1], ['Corredores y tiempo de una carrera', 1]]),
   ('Directa', 'Dos magnitudes son directamente proporcionales cuando al multiplicar una por un número, la otra queda multiplicada por ese mismo número.'),
   'No alcanza con que las dos aumenten juntas. La altura de una persona crece con la edad, pero no se duplica cuando los años se duplican. Lo que se exige es que el cambio sea siempre en la misma proporción.',
   ['El triple de cuadernos cuesta el triple.', 'La mitad de horas paga la mitad.', 'Crecer juntas no es suficiente.']),
 T('La constante',
   tabla('Metros de cinta y precio', ['Metros', 'Precio', 'Precio ÷ metros'], [['2', '$ 900', '900 ÷ 2 = 450'], ['5', '$ 2.250', '2.250 ÷ 5 = 450'], ['8', '$ 3.600', '3.600 ÷ 8 = 450']], 'El cociente se repite en todas las filas.'),
   m('proporcional'),
   ('Constante de proporcionalidad', 'Es el número que se obtiene al dividir un valor de la segunda magnitud por el valor que le corresponde de la primera.'),
   'Ese cociente tiene que dar igual en todas las filas de la tabla. Además dice cuánto corresponde a una sola unidad, así que con la constante se puede completar cualquier casillero haciendo una multiplicación.',
   ['2.250 ÷ 5 = 450 por metro.', 'Para 12 metros: 12 × 450.', 'Si un cociente cambia, no es directa.']),
 T('Regla de tres directa',
   cuenta(('7 L de pintura cubren 84 m². ¿Y 12 L?', [
     ('[84 ÷ 7] × 12', 'Primero, cuánto cubre 1 litro: los 84 m² se reparten entre los 7 litros. 84 ÷ 7 = 12, porque 7 × 12 = 84.'),
     ('[12 × 12]', 'Cada litro cubre 12 m² y hay 12 litros: se multiplica 12 × 12.'),
     ('144', 'Con 12 litros se cubren 144 m². Hay más litros y salieron más metros: tiene sentido.')])),
   m('regla_de_tres', modo='directa'),
   ('Tres datos y una incógnita', 'La regla de tres directa permite hallar un cuarto valor cuando se conocen tres y las dos magnitudes mantienen una proporción directa.'),
   'Se puede calcular primero lo que corresponde a una unidad, o multiplicar los dos datos cruzados y dividir por el que sobra. Los dos caminos llegan a lo mismo, y conviene mirar si el resultado tiene sentido.',
   ['84 ÷ 7 = 12 m² por litro.', '12 × 12 = 144 m².', 'Con más litros se cubre más.'])],
 'recuerda': [
  R('Directa', 'Cuando una magnitud se multiplica por un número, la otra queda multiplicada exactamente por el mismo número.', 'triple de cuadernos, triple de precio'),
  R('Constante', 'El cociente entre cada valor de una magnitud y su correspondiente de la otra se mantiene siempre igual.', '2.250 ÷ 5 = 450'),
  R('Unidad', 'La constante indica cuánto le corresponde a una sola unidad y sirve para completar toda la tabla.', '12 × 450 = 5.400'),
  R('Regla de tres', 'Con tres datos conocidos de una proporción directa se puede calcular el cuarto que está faltando.', '7 L → 84 m², 12 L → 144 m²')]}

L4['2'] = {'temas': [
 T('Cuándo es inversa',
   m('proporcionalidad', modo='inversa'),
   eleg('Elegí lo que pasa en cada situación.', [
     ('Se reparte la misma torta entre el doble de personas.', ['Cada porción es la mitad', 'Cada porción es el doble', 'La porción no cambia'], 'La torta no se agranda.'),
     ('Un viaje se hace al triple de velocidad.', ['Tarda la tercera parte', 'Tarda el triple', 'Tarda tres horas menos'], 'El camino es el mismo.'),
     ('Pintan la misma pared la mitad de las personas.', ['Tardan el doble', 'Tardan la mitad', 'Tardan lo mismo'], 'Hay menos manos para el mismo trabajo.'),
     ('Con la misma plata, cada entrada cuesta el doble.', ['Alcanza para la mitad de entradas', 'Alcanza para el doble', 'Alcanza para las mismas'], 'La plata no cambia.')]),
   ('Inversa', 'Dos magnitudes son inversamente proporcionales cuando al multiplicar una por un número, la otra queda dividida por ese mismo número.'),
   'Aparece cuando hay una cantidad total que no cambia y se la reparte de distintas maneras. Tampoco alcanza con que una suba mientras la otra baja: el cambio tiene que ser exactamente el inverso.',
   ['El doble de personas, la mitad para cada una.', 'El triple de velocidad, un tercio del tiempo.', 'El total se mantiene fijo.']),
 T('El producto que no cambia',
   tabla('Repartir 180 figuritas', ['Chicos', 'Figuritas cada uno', 'Chicos × figuritas'], [['3', '180 ÷ 3 = 60', '3 × 60 = 180'], ['5', '180 ÷ 5 = 36', '5 × 36 = 180'], ['9', '180 ÷ 9 = 20', '9 × 20 = 180']], 'El producto es el total repartido.'),
   unir('La constante es el producto. Uní cada pareja con su producto.', [('4 y 15', '60'), ('6 y 12', '72'), ('8 y 25', '200'), ('9 y 11', '99')], [('5 y 18', '90'), ('7 y 12', '84'), ('16 y 6', '96'), ('3 y 35', '105')]),
   ('Producto constante', 'En una proporcionalidad inversa, cada valor de una magnitud multiplicado por su correspondiente de la otra da siempre el mismo resultado.'),
   'Ese producto suele tener un significado claro: es el total de figuritas, la distancia del viaje o el trabajo completo. Conocerlo permite calcular cualquier valor que falte dividiendo por el dato conocido.',
   ['3 × 60 = 180 y 9 × 20 = 180.', 'Para 12 chicos: 180 ÷ 12 = 15.', 'Acá no se divide una columna por otra.']),
 T('Regla de tres inversa',
   cuenta(('10 personas tardan 9 horas. ¿Y 15 personas?', [
     ('[10 × 9] ÷ 15', 'Con más personas se tarda menos: es inversa. Primero, el trabajo total: 10 personas × 9 horas = 90 horas de una persona.'),
     ('[90 ÷ 15]', 'Esas 90 horas se reparten entre las 15 personas.'),
     ('6', 'Tardan 6 horas. Hay más personas y salió menos tiempo: tiene sentido.')])),
   m('regla_de_tres', modo='inversa'),
   ('Multiplicar y dividir', 'En la regla de tres inversa se multiplican los dos datos que van juntos y ese producto se divide por el tercer dato conocido.'),
   'Antes de hacer la cuenta hay que decidir de qué tipo es la relación. Para eso conviene preguntarse qué le pasa al resultado si el otro dato aumenta, y al final comparar la respuesta con esa idea.',
   ['10 × 9 = 90 horas de trabajo.', '90 ÷ 15 = 6 horas.', 'Más personas dieron menos horas.'])],
 'recuerda': [
  R('Inversa', 'Cuando una magnitud se multiplica por un número, la otra queda dividida exactamente por el mismo número.', 'doble velocidad, mitad de tiempo'),
  R('Producto', 'Al multiplicar cada par de valores correspondientes se obtiene siempre la misma cantidad, que es la constante.', '5 × 36 = 180'),
  R('Valor que falta', 'Para hallar un valor desconocido se divide el producto constante por el dato que ya se conoce.', '180 ÷ 12 = 15'),
  R('Decidir', 'Antes de calcular se analiza si el resultado debe aumentar o disminuir cuando cambia el otro dato.', 'más personas, menos horas')]}

L4['3'] = {'temas': [
 T('La fórmula y los puntos',
   m('plano'),
   m('coordenadas'),
   ('Función directa', 'La proporcionalidad directa se puede escribir como una función en la que la variable y se obtiene multiplicando x por la constante.'),
   'Cada par de valores de la tabla se convierte en un punto del plano: el primer número indica cuánto moverse en horizontal y el segundo cuánto en vertical. Todos esos puntos forman el gráfico de la función.',
   ['En y = 7x, con x = 2 resulta y = 14.', 'Ese par es el punto (2, 14).', 'La constante es y dividido por x.']),
 T('La recta por el origen',
   m('funcion_lineal'),
   eleg('Elegí la respuesta correcta sobre estos gráficos y fórmulas.', [
     ('¿Cuál fórmula es de proporcionalidad directa?', ['y = 6x', 'y = 6x + 2', 'y = 6 ÷ x'], 'Con x = 0 tiene que dar 0.'),
     ('Una recta pasa por (0, 0) y por (5, 35). ¿Cuál es la constante?', ['7', '30', '40'], 'Dividí y por x.'),
     ('Una recta corta el eje vertical en 3. ¿Qué se puede decir?', ['No es proporcionalidad directa', 'Es directa con constante 3', 'Es una proporcionalidad inversa'], '¿Pasa por el origen?'),
     ('¿Qué recta sube más rápido?', ['y = 8x', 'y = 2x', 'y = x'], 'Mirá cuánto sube por cada paso.')]),
   ('Siempre por el cero', 'El gráfico de una proporcionalidad directa es una línea recta que pasa por el origen, es decir por el punto de coordenadas cero y cero.'),
   'En el control de arriba conviene llevar la ordenada b hasta cero para ver ese caso. La constante indica la inclinación: cuanto más grande es, más rápido sube la recta al avanzar hacia la derecha.',
   ['Con b = 0 queda y = ax.', 'y = 2x + 5 no pasa por el origen.', 'Con constante positiva la recta sube.']),
 T('El gráfico de la inversa',
   m('proporcionalidad', modo='inversa'),
   clas('¿A qué tipo de función corresponde cada característica?', ['Directa', 'Inversa'], [['El gráfico es una recta', 0], ['El gráfico es una curva', 1], ['Pasa por el punto (0, 0)', 0], ['Nunca toca los ejes', 1], ['Se escribe como y = 4x', 0], ['Se escribe como y = 40 ÷ x', 1]]),
   ('Función inversa', 'La proporcionalidad inversa se escribe dividiendo la constante por x, y por eso al aumentar x el valor de y va disminuyendo.'),
   'Sus puntos no quedan alineados, sino que dibujan una curva llamada hipérbola. Se acerca a los ejes sin llegar a tocarlos, porque no se puede dividir por cero y el resultado tampoco llega a valer cero.',
   ['En y = 36 ÷ x, con x = 6 da 6.', 'No existe el valor para x = 0.', 'La curva baja y se va aplanando.'])],
 'recuerda': [
  R('Fórmula', 'En una función de proporcionalidad directa cada valor de y se consigue multiplicando x por la constante.', 'y = 7x'),
  R('Recta', 'El gráfico de la proporcionalidad directa es una recta que siempre pasa por el origen de coordenadas.', 'pasa por (0, 0)'),
  R('Constante', 'Para hallar la constante con un punto del gráfico se divide su coordenada y por su coordenada x.', '(5, 35): 35 ÷ 5 = 7'),
  R('Hipérbola', 'El gráfico de la proporcionalidad inversa es una curva que se acerca a los ejes sin tocarlos nunca.', 'y = 36 ÷ x')]}

L4['4'] = {'temas': [
 T('Analizar de a una magnitud',
   m('una_por_vez', items=[{'nombre': '3 hornos hacen 270 panes en 2 horas', 'cols': ['Hornos', 'Horas', 'Panes'], 'base': ['3', '2', '270'], 'pasos': [
     {'fila': ['5', '4', '?'], 'mira': -1, 't': 'Se quiere saber cuántos panes hacen 5 hornos en 4 horas. La incógnita son los panes, y cada otra magnitud se compara con ellos.'},
     {'fila': ['6', '2', '540'], 'mira': 0, 't': 'Probamos cambiando <b>solo los hornos</b>: el doble, de 3 a 6. En las mismas 2 horas salen el doble de panes: 270 × 2 = 540.', 'res': 'Hornos y panes: directa'},
     {'fila': ['3', '4', '540'], 'mira': 1, 't': 'Ahora cambiamos <b>solo las horas</b>: el doble, de 2 a 4. Con los mismos 3 hornos salen el doble de panes: 270 × 2 = 540.', 'res': 'Horas y panes: directa'},
     {'fila': ['5', '4', '?'], 'mira': -1, 't': 'Ya sabemos cómo es cada relación. Con eso se arma una razón por cada magnitud y se calcula.'}]}]),
   eleg('Mirando solo esas dos magnitudes, elegí cómo es la relación.', [
     ('Cantidad de albañiles y días para levantar la misma pared.', ['Inversa', 'Directa', 'No se relacionan'], 'La pared no cambia.'),
     ('Horas de trabajo y metros de pared levantados.', ['Directa', 'Inversa', 'No se relacionan'], 'Con más horas, ¿se hace más o menos?'),
     ('Cantidad de animales y días que dura el mismo alimento.', ['Inversa', 'Directa', 'No se relacionan'], 'Comen de la misma bolsa.'),
     ('Cantidad de máquinas y botellas llenadas en una hora.', ['Directa', 'Inversa', 'No se relacionan'], 'Cada máquina suma botellas.')]),
   ('Regla de tres compuesta', 'Se llama así al método que resuelve problemas con tres o más magnitudes relacionadas entre sí por proporciones directas o inversas.'),
   'La clave es comparar cada magnitud con la que se busca, imaginando que las demás quedan quietas. Así se decide una por una si la relación es directa o inversa, sin mezclar los datos.',
   ['Primero se identifica la incógnita.', 'Después se analiza una magnitud por vez.', 'Cada una puede ser de un tipo distinto.']),
 T('Armar la cuenta',
   tabla('De 3 hornos en 2 h a 5 hornos en 4 h', ['Paso', 'Cuenta', 'Panes'], [['Datos', '3 hornos, 2 h', '270'], ['Hornos: de 3 a 5', '270 × 5 = 1.350 · 1.350 ÷ 3', '450'], ['Horas: de 2 a 4', '450 × 4 = 1.800 · 1.800 ÷ 2', '900']], 'Cada cambio multiplica por una razón.'),
   m('regla_tres_compuesta'),
   ('Una razón por magnitud', 'Partiendo del valor conocido, se lo multiplica por una fracción para cada magnitud que cambia de la primera situación a la segunda.'),
   'Si la relación es directa, arriba va el dato nuevo y abajo el viejo. Si es inversa, la fracción se escribe al revés. Se puede resolver de a un paso, anotando el resultado parcial antes de seguir.',
   ['Hornos de 3 a 5: por 5/3.', 'Horas de 2 a 4: por 4/2.', 'El orden de las razones no importa.']),
 T('Cuando una es inversa',
   cuenta(('12 días con 4 obreros a 6 h por día. ¿Y 8 obreros a 9 h?', [
     ('12 × [4/8] × 6/9', 'Las dos son inversas, así que en cada razón va arriba el dato de antes. Obreros: 4/8. Horas: 6/9. La primera se simplifica: 4/8 = 1/2.'),
     ('[12 × 1/2] × 6/9', 'La mitad de 12 es 6. Con el doble de obreros, la mitad de días.'),
     ('[6 × 6/9]', 'Se multiplica 6 por el numerador: 6 × 6 = 36, y queda sobre 9.'),
     ('[36/9]', 'La raya de fracción significa dividir: 36 ÷ 9 = 4.'),
     ('4', 'Tardan 4 días. Hay más obreros y más horas por día, y salieron menos días.')])),
   orden('Ordená los pasos para resolver una regla de tres compuesta.', ['Identificar la magnitud que se busca', 'Decidir el tipo de relación de cada magnitud', 'Multiplicar por una razón para cada una', 'Controlar si el resultado tiene sentido'], ['Anotar los datos de las dos situaciones', 'Mirar qué pasa al cambiar una sola magnitud', 'Dar vuelta la razón de las que son inversas', 'Calcular y revisar la respuesta']),
   ('Razón invertida', 'Cuando una magnitud se relaciona en forma inversa con la incógnita, su razón se escribe con el dato anterior arriba y el nuevo abajo.'),
   'Por ejemplo, con más horas de trabajo por día se necesitan menos días para la misma obra. Antes de dar la respuesta se comprueba que cada razón haya movido el resultado hacia el lado esperado.',
   ['De 6 a 9 horas diarias: por 6/9.', '12 días × 6/9 = 8 días.', 'Más horas dieron menos días.'])],
 'recuerda': [
  R('Compuesta', 'La regla de tres compuesta sirve cuando en un problema se relacionan tres o más magnitudes diferentes.', 'hornos, horas y panes'),
  R('De a una', 'Cada magnitud se compara con la incógnita suponiendo que todas las demás se mantienen sin cambios.', 'más hornos, más panes'),
  R('Directa', 'En una relación directa la razón lleva arriba el dato nuevo y abajo el dato de antes.', '270 × 5/3 = 450'),
  R('Inversa', 'En una relación inversa la razón se invierte: arriba va el dato de antes y abajo el nuevo.', '12 × 6/9 = 8')]}

ACT4 = {
'1': [
 CLA('[[balanza]] Una cooperativa revisa cuatro tablas. Ubicá cada una según si es de proporcionalidad directa.', ['Es directa', 'No es directa'], [('2 → 14 y 5 → 35', 0), ('3 → 24 y 7 → 56', 0), ('2 → 10 y 4 → 12', 1), ('1 → 6 y 3 → 9', 1)], 'El cociente tiene que repetirse.'),
 NUM('En una verdulería, 5 kilos de naranjas cuestan $ 4.500. ¿Cuánto cuestan 8 kilos? Escribí solo el número.', 7200, 'Cada kilo cuesta 900.'),
 TAP('[[error]] Para una receta, 4 porciones llevan 300 gramos de arroz. Brisa calculó 10 porciones. Tocá la línea que tiene el error.', ['4 porciones llevan 300 gramos', 'De 4 a 10 porciones hay 6 más', 'Entonces sumo 6 gramos: 306', 'Voy a pesar 306 gramos'], 2, 'Cada porción lleva 75 g: son 750 g.'),
 FB('[[secuencia]] Una bomba saca 135 litros en 9 minutos. Completá: en 1 minuto saca ___ litros → en 14 minutos saca ___ litros.', ['15', '210'], '135 ÷ 9 = 15 y 15 × 14 = 210.')],
'2': [
 MC('[[comparar]] Con 8 voluntarios se limpia una plaza en 6 horas. ¿Quién calculó bien el tiempo con 12 voluntarios?', ['Ivo: | hizo 8 × 6 ÷ 12 | 4 horas', 'Lu: | hizo 12 × 6 ÷ 8 | 9 horas', 'Max: | sumó 4 horas | 10 horas'], 'Ivo: | hizo 8 × 6 ÷ 12 | 4 horas', 'Es inversa: hay que tardar menos.', 'error'),
 NUM('Con una bolsa de alimento, 12 gallinas comen durante 20 días. ¿Cuántos días dura la bolsa para 15 gallinas?', 16, '12 × 20 = 240 y 240 ÷ 15 = 16.'),
 UNI('[[memorama]] Para llenar 240 botellas, uní cada cantidad de máquinas iguales con los minutos que tardan, si una sola tarda 120 minutos.', [('2 máquinas', '60 minutos'), ('3 máquinas', '40 minutos'), ('5 máquinas', '24 minutos'), ('8 máquinas', '15 minutos')], 'El producto es siempre 120.'),
 KW('Un compañero dice: «Si 3 amigos arman una carpa en 20 minutos, 6 amigos tardan 40 minutos». Explicá por qué se equivoca y decí cuánto tardan.', [['menos', 'inversa', 'mitad'], ['10']], 'Con más amigos se tarda menos: es inversa, así que tardan la mitad, 10 minutos.', 'Tardan 10 minutos.', 'error')],
'3': [
 MS('[[chequeo]] Marcá TODOS los puntos que pertenecen a la función y = 4x.', ['(2, 8)', '(0, 0)', '(5, 20)', '(3, 7)', '(8, 2)'], ['(2, 8)', '(0, 0)', '(5, 20)'], 'La segunda coordenada es 4 veces la primera.', 'analizar'),
 NUM('El gráfico del precio de las fotocopias es una recta que pasa por (0, 0) y por (6, 270). ¿Cuál es la constante?', 45, '270 ÷ 6 = 45.'),
 TAP('[[error]] Nina graficó la función y = 48 ÷ x. Tocá la frase que tiene el error.', ['Con x = 4 la función vale 12', 'Con x = 8 la función vale 6', 'Uno esos puntos con una recta que pasa por (0, 0)', 'Cuando x aumenta, y disminuye'], 2, 'Es una curva que no pasa por el origen.'),
 UNI('[[memorama]] Uní cada situación con la fórmula que la representa.', [('Cada entrada cuesta 9', 'y = 9x'), ('Se reparten 90 caramelos', 'y = 90 ÷ x'), ('Cada vuelta mide 400', 'y = 400x'), ('Se recorren 400 km a velocidad x', 'y = 400 ÷ x')], 'Repartir un total fijo da una división.')],
'4': [
 NUM('2 impresoras sacan 600 hojas en 5 minutos. ¿Cuántas hojas sacan 3 impresoras en 7 minutos?', 1260, '600 × 3/2 × 7/5 = 1260.'),
 ORD('[[etapas]] 4 pintores pintan una escuela en 15 días de 6 horas. Ordená los pasos para saber cuántos días tardan 5 pintores trabajando 8 horas.', ['Ver que con más pintores se tarda menos: 15 × 4/5 = 12', 'Ver que con más horas por día se tarda menos', 'Multiplicar el parcial por 6/8', 'Responder: tardan 9 días'], 'Las dos relaciones son inversas.'),
 MC('6 vacas comen 180 kilos de pasto en 3 días. ¿Qué cuenta sirve para saber cuánto comen 10 vacas en 4 días?', ['180 × 10/6 × 4/3', '180 × 6/10 × 3/4', '180 × 10/6 × 3/4', '180 + 4 + 1'], '180 × 10/6 × 4/3', 'Las dos son directas con el pasto.', 'analizar'),
 CLA('[[balanza]] La incógnita son los días que dura un viaje de excursión a pie. Ubicá cada magnitud según su relación con los días.', ['Directa con los días', 'Inversa con los días'], [('Kilómetros totales a recorrer', 0), ('Horas de caminata por día', 1), ('Kilómetros que se hacen por hora', 1), ('Cantidad de tramos iguales del camino', 0)], 'Más camino, más días; más ritmo, menos días.')],
'5': [
 FB('[[secuencia]] Relámpago. 3 panes cuestan 2.100 → un pan cuesta ___ → 5 panes cuestan ___', [['700'], ['3500', '3.500']], 'Primero la unidad.'),
 MC('Relámpago. ¿Qué par es de proporcionalidad inversa?', ['Velocidad y tiempo de un mismo viaje', 'Kilos y precio', 'Lado y perímetro de un cuadrado'], 'Velocidad y tiempo de un mismo viaje', 'Una sube y la otra baja en la misma proporción.'),
 TF('Relámpago. La recta y = 5x + 4 representa una proporcionalidad directa.', 'Falso', 'No pasa por (0, 0).', 'error'),
 UNI('[[memorama]] Relámpago. Uní cada dato con su constante.', [('Directa: 4 → 28', '7'), ('Inversa: 4 y 28', '112'), ('Directa: 5 → 60', '12'), ('Inversa: 5 y 60', '300')], 'Cociente en la directa, producto en la inversa.')]}

EX4 = [
 [1, NUM('Una impresora 3D usa 96 gramos de material para 8 llaveros iguales. ¿Cuántos gramos usa para 13 llaveros?', 156, 'Cada llavero usa 12 g.')],
 [1, TF('Joaquín dice: «Como un bebé pesa más cuando tiene más meses, la edad y el peso son directamente proporcionales». ¿Es verdadero lo que dice?', 'Falso', 'Aumentan juntos, pero no en la misma proporción.', 'error')],
 [1, SA('En una tabla de proporcionalidad directa, a 14 le corresponde 63. Escribí la constante como número con coma o fracción.', ['4,5', '4.5', '9/2', '63/14'], '63 ÷ 14 = 4,5.')],
 [1, FB('Un auto gasta 9 litros cada 126 kilómetros. Con 1 litro recorre ___ km y con 25 litros recorre ___ km.', ['14', '350'], '126 ÷ 9 = 14.')],
 [2, NUM('Un grupo de 18 personas alquila un micro y cada una paga $ 3.500. Si viajan 21 personas por el mismo total, ¿cuánto paga cada una? Escribí solo el número.', 3000, '18 × 3500 = 63.000 y ÷ 21 = 3.000.')],
 [2, CLA('Una app de logística clasifica situaciones. Ubicá cada una según el tipo de proporcionalidad.', ['Directa', 'Inversa'], [('Cajas iguales y peso total', 0), ('Camiones iguales y viajes para llevar la misma carga', 1), ('Caudal de una bomba y tiempo para llenar el mismo tanque', 1), ('Tiempo de una bomba pareja y litros que saca', 0)], 'Si el total está fijo, es inversa.')],
 [2, MC('Cinco canillas iguales llenan una pileta en 12 horas. ¿Cuántas horas tardan 3 de esas canillas?', ['20', '7,2', '10', '14'], '20', '5 × 12 = 60 y 60 ÷ 3 = 20.')],
 [3, MC('El gráfico de una función es una recta que pasa por (0, 0) y por (8, 52). ¿Cuál es su fórmula?', ['y = 6,5x', 'y = 52x', 'y = x + 44', 'y = 416 ÷ x'], 'y = 6,5x', '52 ÷ 8 = 6,5.')],
 [3, MS('Marcá todas las afirmaciones correctas sobre la función y = 72 ÷ x.', ['Con x = 6 vale 12', 'Su gráfico es una curva', 'No pasa por el origen', 'Con x = 0 vale 72'], ['Con x = 6 vale 12', 'Su gráfico es una curva', 'No pasa por el origen'], 'No se puede dividir por 0.', 'analizar')],
 [3, UNI('Uní cada fórmula con el punto que pertenece a su gráfico.', [('y = 5x', '(7, 35)'), ('y = 60 ÷ x', '(5, 12)'), ('y = 0,5x', '(18, 9)'), ('y = 100 ÷ x', '(4, 25)')], 'Se reemplaza x y se compara.')],
 [4, NUM('3 operarios arman 72 sillas en 4 horas. ¿Cuántas sillas arman 5 operarios en 6 horas?', 180, '72 × 5/3 × 6/4 = 180.')],
 [4, NUM('8 obreros asfaltan una calle en 18 días de 5 horas. ¿Cuántos días tardan 12 obreros trabajando 6 horas por día?', 10, '18 × 8/12 × 5/6 = 10.')],
 [4, KW('Una compañera resolvió un problema en el que, con más horas por día, hacen falta menos días, y multiplicó por la razón «horas nuevas sobre horas viejas». Explicá cuál fue su error.', [['inversa', 'menos', 'disminu*'], ['invert*', 'dar vuelta', 'al revés', 'al reves', 'viejas arriba', 'viejas sobre']], 'La relación es inversa, así que la razón se escribe al revés: horas viejas sobre horas nuevas.', 'Hay que invertir la razón.', 'error')]]

# Matemática: cada respuesta explica el proceso completo (qué se hace, cómo y por qué).
EXP_A3 = {'1': [
 'El exponente 3 no se multiplica por la base: dice cuántas veces se usa el 4 como factor. 4 × 4 = 16 y 16 × 4 = 64 cubitos.',
 'En 6² × 6⁵ se juntan 2 + 5 = 7 factores: 6⁷. En 6⁹ ÷ 6⁵ se cancelan 5 y quedan 9 − 5 = 4: 6⁴. (6²)⁵ repite 2 factores 5 veces: 2 × 5 = 10. En 6³ × 6⁵ se suma 3 + 5 = 8.',
 'Primero el paréntesis: al dividir se restan los exponentes, 6 − 4 = 2, y queda 2². Después se multiplica por 2³: se suman, 2 + 3 = 5. 2⁵ = 2 × 2 × 2 × 2 × 2 = 32.',
 '(3/4)³ es 3/4 usado tres veces como factor. Arriba: 3 × 3 × 3 = 27. Abajo: 4 × 4 × 4 = 64. Queda 27/64.'],
'2': [
 'El exponente −2 pide invertir la base y elevarla a 2. La inversa de 5 es 1/5, y 1/5 × 1/5 = 1/25.',
 '(1/5)⁻² se invierte: 5 × 5 = 25, más que 1. (2/9)⁻¹ se invierte: 9/2 = 4,5, más que 1. 7⁻² = 1/(7 × 7) = 1/49, menos que 1. (8/3)⁻¹ = 3/8, menos que 1 porque 3 es menor que 8.',
 'El exponente negativo invierte 4/5: queda 5/4 con exponente 2. Arriba 5 × 5 = 25 y abajo 4 × 4 = 16.',
 'Primero la potencia: 2⁻³ es 1/2 usado tres veces, o sea 1/8. Después 12 × 1/8 = 12/8, y 12 ÷ 8 = 1,5.'],
'3': [
 'El lado multiplicado por sí mismo tiene que dar el área, así que se calcula √196. Como 14 × 14 = 196, cada lado mide 14 metros.',
 'El lado es √(25/64). Arriba √25 = 5, porque 5 × 5 = 25. Abajo √64 = 8, porque 8 × 8 = 64. Queda 5/8.',
 'La raíz no se separa cuando adentro hay una suma. Primero se suma: 144 + 25 = 169. Después √169 = 13, porque 13 × 13 = 169. Separando daba 17, que está mal.',
 '√(4 × 81) = √4 × √81 = 2 × 9 = 18. ∛216 = 6, porque 6 × 6 × 6 = 216. √(400 ÷ 16) = 20 ÷ 4 = 5. En √(225 − 144) primero se resta, da 81, y √81 = 9.'],
'4': [
 'Los números de adelante están todos entre 1 y 10, así que se comparan los exponentes de diez: −6, −4, 2 y 5. A mayor exponente, mayor longitud.',
 'El número de adelante tiene que ser 1 o más y menor que 10. 4,7, 9 y 1,06 cumplen. 47 se pasa de 10 y 0,47 es menor que 1.',
 'Se corre la coma hasta que quede 2,3: son 6 lugares. Como 0,0000023 es menor que 1, el exponente es negativo: −6.',
 'Los metros son velocidad por tiempo. Números: 8 × 5 = 40. Exponentes: 3 + 2 = 5, queda 40 × 10⁵. Como 40 = 4 × 10, ese 10 suma 1 al exponente: 4 × 10⁶.'],
'5': [
 'Las bases son iguales y se divide: se restan los exponentes, 6 − 4 = 2. Y 7² = 7 × 7 = 49.',
 'El exponente −1 pide invertir la base: la inversa de 8 es 1/8.',
 'Primero se suma lo de adentro: 64 + 36 = 100. √100 = 10, porque 10 × 10 = 100. No es 8 + 6 = 14.',
 'En 6.000 la coma se corre 3 lugares para dejar un 6: 10³. En 600.000 son 5 lugares: 10⁵. En 0,006 son 3 lugares y es menor que 1: 10⁻³. En 0,6 es 1 lugar: 10⁻¹.']}
EXP_E3 = [
 '(5²)⁴ es 5² repetido 4 veces: hay 2 + 2 + 2 + 2 factores. Por eso se multiplican los exponentes: 2 × 4 = 8, queda 5⁸.',
 '9⁰ vale 1, porque toda base distinta de cero elevada a cero da 1. En 9¹ la base aparece una sola vez: vale 9. No valen lo mismo.',
 'Las bases son iguales y se divide: se restan los exponentes, 7 − 4 = 3. Y 3³ = 3 × 3 × 3 = 27.',
 'El área es el lado al cuadrado. Arriba 5 × 5 = 25 y abajo 9 × 9 = 81: queda 25/81.',
 '(1/3)⁻² se invierte y queda 3 × 3 = 9. 3⁻² se invierte y queda 1/3 × 1/3 = 1/9. (5/2)⁻¹ se invierte: 2/5. (2/5)⁻¹ se invierte: 5/2.',
 'El signo menos del exponente no hace negativo el resultado: pide invertir la base. 4 pasa a 1/4, y 1/4 × 1/4 = 1/16.',
 'Primero la potencia: 5⁻¹ = 1/5. Después la multiplicación: 10 × 1/5 = 10 ÷ 5 = 2. Al final la suma: 2 + 7 = 9.',
 'Se busca el número que usado tres veces como factor da 343, o sea ∛343. 7 × 7 = 49 y 49 × 7 = 343: la arista mide 7 centímetros.',
 'La raíz se separa cuando adentro hay una multiplicación o una división. Con una suma o una resta no: primero se resuelve la cuenta de adentro.',
 'Se calcula cada raíz por separado: √64 = 8, porque 8 × 8 = 64, y √225 = 15, porque 15 × 15 = 225.',
 'La coma se pone después del primer 4 y queda 4,7. Desde ahí hasta el final hay 7 lugares, y es un número grande: 4,7 × 10⁷.',
 'Números: 4 × 7 = 28. Exponentes: 6 + 2 = 8. Pero 28 es mayor que 10: se escribe 2,8 × 10, y ese 10 suma 1 al exponente: 2,8 × 10⁹.',
 'Los números de adelante están entre 1 y 10, así que se comparan los exponentes: −5, −2, 3 y 4, de menor a mayor.']
EXP_A4 = {'1': [
 'En cada par se divide el segundo valor por el primero. 14 ÷ 2 = 7 y 35 ÷ 5 = 7: directa. 24 ÷ 3 = 8 y 56 ÷ 7 = 8: directa. 10 ÷ 2 = 5 y 12 ÷ 4 = 3: no. 6 ÷ 1 = 6 y 9 ÷ 3 = 3: no.',
 'Primero el precio de 1 kilo: 4.500 ÷ 5 = 900. Después los 8 kilos: 900 × 8 = 7.200.',
 'No se suma, porque es directa. Primero una porción: 300 ÷ 4 = 75 gramos. Después 10 porciones: 75 × 10 = 750 gramos.',
 'En 1 minuto saca la novena parte: 135 ÷ 9 = 15 litros. En 14 minutos saca 15 × 14 = 210 litros.'],
'2': [
 'Con más voluntarios se tarda menos: es inversa. El trabajo total es 8 × 6 = 48 horas de una persona. Repartido entre 12: 48 ÷ 12 = 4 horas.',
 'Con más gallinas la bolsa dura menos: es inversa. Alcanza para 12 × 20 = 240 días de una sola gallina. Entre 15 gallinas: 240 ÷ 15 = 16 días.',
 'Con más máquinas se tarda menos. Una tarda 120 minutos, así que se divide 120 por las máquinas: 120 ÷ 2 = 60, 120 ÷ 3 = 40, 120 ÷ 5 = 24 y 120 ÷ 8 = 15.',
 'Con más amigos se tarda menos, así que es inversa. Son 3 × 20 = 60 minutos de trabajo de una persona, y 60 ÷ 6 = 10 minutos.'],
'3': [
 'Cada x se multiplica por 4. 4 × 2 = 8, 4 × 0 = 0 y 4 × 5 = 20: esos están. 4 × 3 = 12 y no 7. 4 × 8 = 32 y no 2.',
 'La constante es y dividido x en un punto de la recta: 270 ÷ 6 = 45.',
 'Los puntos (4, 12) y (8, 6) son parte de una curva y no de una recta. Además no pasa por (0, 0), porque no se puede dividir por 0.',
 'Si cada unidad suma lo mismo, se multiplica: y = 9x e y = 400x. Si un total fijo se reparte entre x, se divide: y = 90 ÷ x e y = 400 ÷ x.'],
'4': [
 'Impresoras de 2 a 3, directa: 600 × 3 = 1.800 y 1.800 ÷ 2 = 900. Minutos de 5 a 7, directa: 900 × 7 = 6.300 y 6.300 ÷ 5 = 1.260 hojas.',
 'Pintores de 4 a 5, inversa: 15 × 4 = 60 y 60 ÷ 5 = 12 días. Horas de 6 a 8, inversa: 12 × 6 = 72 y 72 ÷ 8 = 9 días.',
 'Con más vacas se come más: razón 10/6. Con más días también: razón 4/3. En las dos el dato nuevo va arriba. 180 × 10 ÷ 6 = 300 y 300 × 4 ÷ 3 = 400 kilos.',
 'Con más kilómetros o más tramos iguales hacen falta más días: son directas. Con más horas por día o más kilómetros por hora se termina antes: son inversas.'],
'5': [
 'Primero un pan: 2.100 ÷ 3 = 700. Después cinco panes: 700 × 5 = 3.500.',
 'En el mismo viaje, al doble de velocidad se tarda la mitad: velocidad por tiempo da siempre la distancia. En los otros pares las dos suben juntas.',
 'Con x = 0 queda 5 × 0 + 4 = 4, así que la recta no pasa por (0, 0). No es una proporcionalidad directa.',
 'En la directa la constante es el cociente: 28 ÷ 4 = 7 y 60 ÷ 5 = 12. En la inversa es el producto: 4 × 28 = 112 y 5 × 60 = 300.']}
EXP_E4 = [
 'Primero un llavero: 96 ÷ 8 = 12 gramos. Después los trece: 12 × 13 = 156 gramos.',
 'No alcanza con que dos cosas aumenten juntas. Si fuera directa, al doble de edad le tocaría el doble de peso, y eso no pasa.',
 'La constante es el segundo valor dividido por el primero: 63 ÷ 14 = 4,5.',
 'Con 1 litro: 126 ÷ 9 = 14 km. Con 25 litros: 14 × 25 = 350 km.',
 'El total no cambia: 18 × 3.500 = 63.000. Ahora se reparte entre 21: 63.000 ÷ 21 = 3.000.',
 'Es directa si al duplicar una se duplica la otra: cajas y peso, tiempo y litros. Es inversa si hay un total fijo, la carga o el tanque: con el doble de camiones o de caudal hace falta la mitad.',
 'Con menos canillas se tarda más: es inversa. Son 5 × 12 = 60 horas de una sola canilla. Entre 3 canillas: 60 ÷ 3 = 20 horas.',
 'La recta pasa por (0, 0), así que la fórmula es y = k por x. La constante sale del punto: 52 ÷ 8 = 6,5.',
 'Con x = 6 queda 72 ÷ 6 = 12. Es inversa: su gráfico es una curva que no pasa por el origen. Con x = 0 no hay valor, porque no se puede dividir por 0.',
 'En cada fórmula se reemplaza x: 5 × 7 = 35; 60 ÷ 5 = 12; 0,5 × 18 = 9; 100 ÷ 4 = 25.',
 'Operarios de 3 a 5, directa: 72 × 5 = 360 y 360 ÷ 3 = 120. Horas de 4 a 6, directa: 120 × 6 = 720 y 720 ÷ 4 = 180 sillas.',
 'Obreros de 8 a 12, inversa: 18 × 8 = 144 y 144 ÷ 12 = 12 días. Horas de 5 a 6, inversa: 12 × 5 = 60 y 60 ÷ 6 = 10 días.',
 'Si con más horas hacen falta menos días, la relación es inversa y la razón se da vuelta: horas viejas arriba y horas nuevas abajo.']
for ex_, act_ in ((EXP_A3, ACT3), (EXP_A4, ACT4)):
    for k_, l_ in ex_.items():
        assert len(l_) == len(act_[k_]), k_
        for q_, e_ in zip(act_[k_], l_): q_['e'] = e_
for ex_, E_ in ((EXP_E3, EX3), (EXP_E4, EX4)):
    assert len(ex_) == len(E_)
    for q_, e_ in zip(E_, ex_): q_[1]['e'] = e_

for q in [x for a_ in (ACT3, ACT4) for l in a_.values() for x in l] + [e[1] for e in EX3 + EX4]:
    if q['t'] == 'keywords' and isinstance(q['r'], dict):
        ref = q['e']; q['o'] = {'ayuda': 'Escribí una o dos frases.'}; q['r'] = ref

def reemplazar(act, ex):
    def f(M):
        M['act'] = act; M['examen'] = ex
    return f

solo = sys.argv[1:] or ['3', '4']
if '3' in solo: guardar('contenido/matematica-2/mision-3/mision-3.json', L3, ajustes=reemplazar(ACT3, EX3))
if '4' in solo: guardar('contenido/matematica-2/mision-4/mision-4.json', L4, ajustes=reemplazar(ACT4, EX4))
