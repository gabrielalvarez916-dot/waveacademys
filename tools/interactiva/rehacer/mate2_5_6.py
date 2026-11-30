# -*- coding: utf-8 -*-
# Matemática II (Avanzado, Año 2) · Misiones 5 y 6: lección interactiva (reemplaza al PDF), 4 actividades por nivel, 4 generales y examen.
# La carpeta NO se toca.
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
def KW(p, grupos, ref, e, n='analizar'): return Q('keywords', p, {}, {'grupos': grupos, 'minimo': 1}, ref, n)

# =====================================================================================================
# MISIÓN 5 · PORCENTAJE, INTERÉS Y VARIACIÓN
# =====================================================================================================
L5 = {}
L5['1'] = {'temas': [
 T('Qué significa un porcentaje',
   m('porcentaje_barra', modo='parte'),
   eleg('Elegí la forma que vale lo mismo que cada porcentaje.', [
     ('40 % escrito como fracción simplificada', ['2/5', '1/40', '4/5'], '40/100: dividí arriba y abajo por 20.'),
     ('60 % escrito como número decimal', ['0,6', '6,0', '0,06'], 'Dividí 60 por 100.'),
     ('5 % escrito como fracción simplificada', ['1/20', '1/5', '5/10'], '5/100: dividí por 5.'),
     ('0,45 escrito como porcentaje', ['45 %', '4,5 %', '0,45 %'], 'Multiplicá por 100.')]),
   ('Porcentaje', 'Un porcentaje indica cuántas partes se toman de cada cien, y por eso se puede escribir como una fracción que tiene cien abajo.'),
   'Para pasarlo a fracción se escribe sobre cien y se simplifica dividiendo arriba y abajo por el mismo número. Para pasarlo a decimal se divide por cien. El total completo siempre es el cien por ciento.',
   ['40 % = 40/100 = 2/5, dividiendo por 20.', '40 % = 40 ÷ 100 = 0,4.', 'El total entero es el 100 %.']),
 T('Calcular una parte',
   cuenta(('45 % de 360', [
     ('[360 × 45] ÷ 100', 'El 45 % son 45 de cada 100. Primero se multiplica el total por 45: 360 × 45 = 16.200.'),
     ('[16.200 ÷ 100]', 'Después se divide por 100, porque el porcentaje es sobre cien.'),
     ('162', 'El 45 % de 360 es 162. Es un poco menos que la mitad, que sería 180.')])),
   unir('Uní cada cálculo con su resultado.', [('10 % de 350', '35'), ('25 % de 120', '30'), ('75 % de 60', '45'), ('30 % de 500', '150')], [('50 % de 86', '43'), ('20 % de 450', '90'), ('5 % de 240', '12'), ('40 % de 150', '60')]),
   ('Parte de un total', 'Para calcular un porcentaje de una cantidad se multiplica esa cantidad por el número del porcentaje y después se divide por cien.'),
   'También se puede multiplicar directamente por el decimal, porque ya trae hecha la división por cien. Conviene estimar antes con porcentajes fáciles, como la mitad o la décima parte, para revisar el resultado.',
   ['360 × 45 ÷ 100 = 162.', 'Con decimal: 360 × 0,45 = 162.', 'El 10 % se obtiene dividiendo por 10.']),
 T('Qué porcentaje representa',
   tabla('¿Qué porcentaje es 42 de 120?', ['Paso', 'Cuenta', 'Resultado'], [['Parte sobre total', '42 ÷ 120', '0,35'], ['Pasar a porcentaje', '0,35 × 100', '35 %'], ['Control', '120 × 35 ÷ 100', '42']], 'Primero se divide y después se multiplica por 100.'),
   m('porcentaje', modo='que'),
   ('La parte sobre el total', 'Para saber qué porcentaje representa una parte se divide la parte por el total y al resultado se lo multiplica por cien.'),
   'La división muestra qué porción del total es la parte. Al multiplicar por cien se la expresa sobre cien. Después se puede controlar el resultado calculando ese porcentaje del total: tiene que volver a salir la parte.',
   ['42 ÷ 120 = 0,35.', '0,35 × 100 = 35 %.', 'Control: 120 × 35 ÷ 100 = 42.'])],
 'recuerda': [
  R('Porcentaje', 'Es una cantidad de partes tomadas de cada cien y se puede escribir como fracción o como número decimal.', '40 % = 2/5 = 0,4'),
  R('Parte', 'Se multiplica el total por el número del porcentaje y el resultado obtenido se divide después por cien.', '360 × 45 ÷ 100 = 162'),
  R('Qué porcentaje', 'Se divide la parte conocida por el total y después ese cociente se multiplica por cien.', '42 ÷ 120 × 100 = 35'),
  R('Total', 'La cantidad completa de la que se está hablando siempre representa el cien por ciento de esa situación.', '120 es el 100 %')]}

L5['2'] = {'temas': [
 T('Un solo número para subir o bajar',
   m('porcentaje_barra', modo='aumento', pc=35, t=600, factor=True),
   m('porcentaje', modo='descuento'),
   ('Factor', 'Es el número por el que se multiplica un precio para obtener directamente el precio final después de un aumento o de un descuento.'),
   'En un aumento se suma el porcentaje a cien, y en un descuento se lo resta. Ese resultado se divide por cien. Así se hace todo en una sola multiplicación, sin calcular aparte cuánto sube o baja.',
   ['Sube 35 %: 100 + 35 = 135, factor 1,35.', 'Baja 35 %: 100 − 35 = 65, factor 0,65.', '600 con 35 % menos: 600 × 0,65 = 390.']),
 T('Dos cambios seguidos',
   m('porcentajes', modo='sucesivos'),
   m('porcentajes_x', modo='sucesivos'),
   ('Cambios sucesivos', 'Cuando hay dos cambios porcentuales uno detrás del otro, el segundo se calcula sobre el precio que dejó el primero.'),
   'Se multiplica el precio por el primer factor y el resultado por el segundo. Cada paso tiene su propia base. Por eso, aunque los dos porcentajes sean iguales, subir y después bajar no devuelve el precio inicial.',
   ['400 sube 50 %: 400 × 1,5 = 600.', 'Después baja 50 %: 600 × 0,5 = 300.', 'No volvió a 400.']),
 T('Por qué no se suman',
   tabla('Precio 500 con 30 % menos y después 10 % menos', ['Paso', 'Cuenta', 'Precio'], [['Primer descuento', '500 × 0,70', '350'], ['Segundo descuento', '350 × 0,90', '315'], ['Descuento total', '500 − 315 = 185 · 185 ÷ 500 × 100', '37 %']], 'Es 37 % y no 40 %.'),
   clas('¿El factor total está bien calculado?', ['Está bien', 'Está mal'], [['Baja 20 % y baja 20 %: 0,8 × 0,8 = 0,64', 0], ['Baja 20 % y baja 20 %: factor 0,60', 1], ['Sube 10 % y sube 20 %: 1,1 × 1,2 = 1,32', 0], ['Sube 10 % y sube 20 %: factor 1,30', 1], ['Sube 50 % y baja 20 %: 1,5 × 0,8 = 1,2', 0], ['Baja 40 % y sube 40 %: factor 1', 1]]),
   ('Multiplicar factores', 'El efecto total de varios cambios seguidos se obtiene multiplicando todos los factores entre sí, y nunca sumando los porcentajes.'),
   'El factor total dice qué parte del precio original queda al final. Si es menor que uno hubo una rebaja total, y si es mayor que uno hubo un aumento. Restando cien al factor por cien se obtiene el porcentaje.',
   ['0,7 × 0,9 = 0,63.', 'Se paga el 63 %: 100 − 63 = 37 % menos.', 'Sumando daría 40 %, que está mal.'])],
 'recuerda': [
  R('Aumento', 'El factor de un aumento se consigue sumando el porcentaje a cien y dividiendo ese total por cien.', '+35 % → 1,35'),
  R('Descuento', 'El factor de un descuento se consigue restando el porcentaje a cien y dividiendo lo que queda por cien.', '−35 % → 0,65'),
  R('Sucesivos', 'El segundo cambio se aplica siempre sobre el precio que quedó después de haber aplicado el primero.', '400 × 1,5 × 0,5 = 300'),
  R('Total', 'Para conocer el efecto completo se multiplican los factores entre sí en lugar de sumar los porcentajes.', '0,7 × 0,9 = 0,63')]}

L5['3'] = {'temas': [
 T('Capital, tasa y tiempo',
   m('porcentajes', modo='interes'),
   eleg('Elegí qué dato es el marcado en cada situación.', [
     ('Nora deposita 7.000 pesos en un banco. ¿Qué son los 7.000?', ['El capital', 'La tasa', 'El interés'], 'Es lo que se pone al principio.'),
     ('El banco paga 6 % por año. ¿Qué es ese 6 %?', ['La tasa', 'El monto', 'El tiempo'], 'Dice cuánto se gana en cada período.'),
     ('A los 2 años Nora cobra 840 pesos extra. ¿Qué son?', ['El interés', 'El capital', 'La tasa'], 'Es lo que se ganó.'),
     ('Al final se lleva 7.840 pesos. ¿Qué es esa cantidad?', ['El monto', 'El interés', 'El capital'], 'Junta lo puesto y lo ganado.')]),
   ('Interés simple', 'Es la ganancia que se calcula en cada período siempre sobre el capital que se depositó al principio, sin importar cuánto se haya acumulado.'),
   'Primero se calcula lo que se gana en un año, multiplicando el capital por la tasa escrita como decimal. Como todos los años se gana lo mismo, después se multiplica ese valor por la cantidad de años.',
   ['6 % = 6 ÷ 100 = 0,06.', 'Un año: 7.000 × 0,06 = 420.', 'Dos años: 420 × 2 = 840.']),
 T('El monto final',
   cuenta(('8.000 al 6 % anual, 4 años · primero el interés', [
     ('[8.000 × 0,06] × 4', 'El monto es el capital más el interés. Primero, el interés de un año: 8.000 × 0,06 = 480. El 0,06 sale de 6 ÷ 100.'),
     ('[480 × 4]', 'Cada año se ganan 480 y son 4 años: se multiplica 480 × 4.'),
     ('1.920', 'El interés de los 4 años es 1.920. Ahora falta sumarle el capital: elegí la segunda cuenta.')]),
    ('Después, el monto', [
     ('[8.000 + 1.920]', 'Al capital, 8.000, se le suma todo el interés, 1.920.'),
     ('9.920', 'Al terminar los 4 años hay 9.920 pesos.')])),
   m('porcentajes_x', modo='interes'),
   ('Monto', 'El monto es el dinero total que se tiene al final del plazo, y se obtiene sumando el capital inicial con todo el interés ganado.'),
   'Conviene no confundir interés con monto: el primero es solamente la ganancia y el segundo incluye además lo que se había puesto. Leyendo bien la pregunta se sabe cuál de los dos hay que responder.',
   ['Interés de 4 años: 1.920.', 'Monto: 8.000 + 1.920 = 9.920.', 'El capital no cambia durante el plazo.']),
 T('Averiguar el tiempo',
   tabla('9.000 al 5 % anual ganó 1.350. ¿Cuántos años?', ['Paso', 'Cuenta', 'Resultado'], [['Interés de un año', '9.000 × 0,05', '450'], ['Cantidad de años', '1.350 ÷ 450', '3'], ['Control', '450 × 3', '1.350']], 'Pasaron 3 años.'),
   orden('Ordená los pasos para calcular el monto de un depósito.', ['Pasar la tasa a número decimal', 'Calcular el interés de un año', 'Multiplicar por la cantidad de años', 'Sumar el capital al interés'], ['Anotar el interés total y el capital', 'Calcular el interés de un año', 'Dividir el interés total por el de un año', 'Controlar multiplicando por los años']),
   ('Despejar', 'Despejar un dato es averiguar el valor que falta de la fórmula haciendo las operaciones inversas con los datos que sí se conocen.'),
   'Si se conoce el interés total y falta el tiempo, primero se calcula cuánto se gana en un año. Después se divide el total ganado por esa cantidad, porque así se sabe cuántas veces entra, es decir, cuántos años pasaron.',
   ['Un año: 9.000 × 0,05 = 450.', 'Años: 1.350 ÷ 450 = 3.', 'Control: 450 × 3 = 1.350.'])],
 'recuerda': [
  R('Un año', 'El interés de un año se calcula multiplicando el capital inicial por la tasa escrita como número decimal.', '7.000 × 0,06 = 420'),
  R('Interés total', 'Se multiplica el interés de un año por la cantidad de años que dura el depósito realizado.', '420 × 2 = 840'),
  R('Monto', 'El dinero que hay al final es la suma del capital depositado y de todo el interés ganado.', '7.000 + 840 = 7.840'),
  R('Tiempo', 'Para averiguar los años se divide el interés total ganado por el interés que corresponde a un año.', '1.350 ÷ 450 = 3')]}

L5['4'] = {'temas': [
 T('Cuánto cambió',
   m('porcentajes', modo='variacion'),
   m('porcentajes_x', modo='variacion'),
   ('Variación porcentual', 'Es el porcentaje que indica cuánto aumentó o disminuyó una cantidad comparada con el valor que tenía al principio.'),
   'Primero se resta el valor inicial al final, para saber cuánto cambió. Después se divide esa diferencia por el valor inicial y se multiplica por cien. Si el resultado es positivo hubo un aumento, y si es negativo, una baja.',
   ['De 800 a 1.000: 1.000 − 800 = 200.', '200 ÷ 800 = 0,25.', '0,25 × 100 = 25 % de aumento.']),
 T('Cuando baja',
   cuenta(('De 240 a 180 socios · primero comparar', [
     ('([180 − 240]) ÷ 240', 'Siempre final menos inicial: 180 − 240 = −60. El signo menos avisa que bajó.'),
     ('[−60 ÷ 240]', 'La diferencia se divide por el valor inicial, 240, porque se compara con lo que había al principio.'),
     ('−0,25', 'Falta pasarlo a porcentaje: elegí la segunda cuenta.')]),
    ('Después, el porcentaje', [
     ('[−0,25 × 100]', 'Se multiplica por 100 para expresarlo sobre cien.'),
     ('−25', 'La cantidad de socios bajó un 25 %.')])),
   eleg('Elegí la variación porcentual de cada cambio.', [
     ('Un club pasa de 500 a 450 socios.', ['−10 %', '−50 %', '+10 %'], 'Restá y dividí por 500.'),
     ('Una entrada pasa de 160 a 200 pesos.', ['+25 %', '+20 %', '+40 %'], 'Dividí por el valor inicial.'),
     ('Un tanque pasa de 900 a 270 litros.', ['−70 %', '−30 %', '−63 %'], '¿Cuánto se fue respecto de 900?'),
     ('Una planta pasa de 12 a 21 centímetros.', ['+75 %', '+43 %', '+90 %'], 'La diferencia es 9 y la base es 12.')]),
   ('Signo', 'El signo de la variación porcentual muestra el sentido del cambio: positivo cuando la cantidad creció y negativo cuando se redujo.'),
   'Al restar en el orden correcto, final menos inicial, el signo aparece solo. Una variación de cero quiere decir que no hubo cambio. Al responder con palabras se puede decir que bajó ese porcentaje, sin repetir el signo.',
   ['180 − 240 = −60.', '−60 ÷ 240 × 100 = −25 %.', 'Se lee: bajó un 25 %.']),
 T('La base cambia',
   m('porcentaje_barra', modo='descuento', pc=20, t=1000),
   unir('Uní cada cambio con su variación porcentual.', [('de 40 a 50', '+25 %'), ('de 50 a 40', '−20 %'), ('de 20 a 30', '+50 %'), ('de 30 a 20', 'cerca de −33 %')], [('de 200 a 400', '+100 %'), ('de 400 a 200', '−50 %'), ('de 160 a 200', '+25 %'), ('de 200 a 160', '−20 %')]),
   ('Valor inicial', 'La base de la variación es siempre el valor de partida, y por eso un cambio de ida y otro de vuelta tienen porcentajes distintos.'),
   'Si un precio sube de 800 a 1.000, creció 25 %, porque 200 se compara con 800. Para volver de 1.000 a 800 se bajan los mismos 200, pero ahora se comparan con 1.000, así que la baja es del 20 %.',
   ['Ida: 200 ÷ 800 × 100 = 25 %.', 'Vuelta: 200 ÷ 1.000 × 100 = 20 %.', 'La diferencia es igual, la base no.'])],
 'recuerda': [
  R('Diferencia', 'Lo primero es restar el valor inicial al valor final para saber cuánto cambió la cantidad.', '1.000 − 800 = 200'),
  R('Comparar', 'La diferencia obtenida se divide por el valor inicial y el resultado se multiplica por cien.', '200 ÷ 800 × 100 = 25'),
  R('Signo', 'Un resultado positivo indica un aumento y un resultado negativo indica que la cantidad disminuyó.', '240 → 180 es −25 %'),
  R('Base', 'Como el valor de partida es distinto, la ida y la vuelta no tienen el mismo porcentaje.', '+25 % y −20 %')]}

ACT5 = {
'1': [
 NUM('En una escuela de 640 alumnos, el 15 % va en bicicleta. ¿Cuántos alumnos van en bicicleta?', 96, '640 × 15 = 9.600 y 9.600 ÷ 100 = 96 alumnos.'),
 UNI('[[memorama]] Uní cada porcentaje con la fracción que vale lo mismo.', [('20 %', '1/5'), ('5 %', '1/20'), ('60 %', '3/5'), ('12 %', '3/25')], 'Cada uno se escribe sobre 100 y se simplifica: 20/100 ÷ 20 = 1/5; 5/100 ÷ 5 = 1/20; 60/100 ÷ 20 = 3/5; 12/100 ÷ 4 = 3/25.'),
 TAP('[[error]] Ramiro quiso calcular el 30 % de 150 figuritas. Tocá la línea que tiene el error.', ['Quiero el 30 % de 150', 'Hago 150 × 30', 'Me da 4.500', 'Entonces son 4.500 figuritas'], 3, 'Falta dividir por 100, porque el 30 % son 30 de cada 100: 4.500 ÷ 100 = 45 figuritas.'),
 NUM('De 160 entradas de un recital se vendieron 56. ¿Qué porcentaje se vendió? Escribí solo el número.', 35, 'La parte se divide por el total: 56 ÷ 160 = 0,35. Después 0,35 × 100 = 35 %.')],
'2': [
 MC('[[comparar]] Una campera de $ 6.000 tiene 15 % de descuento. ¿Quién calculó bien el precio final?', ['Ema: | multiplicó 6.000 × 0,85 | $ 5.100', 'Juli: | restó 15 pesos | $ 5.985', 'Fede: | multiplicó 6.000 × 0,15 | $ 900'], 'Ema: | multiplicó 6.000 × 0,85 | $ 5.100', 'Con 15 % menos se paga 100 − 15 = 85 %, o sea 0,85. 6.000 × 0,85 = 5.100. Con 0,15 se obtiene solo el descuento.', 'error'),
 FB('[[secuencia]] Completá: un precio de 900 sube 20 %. Se multiplica por ___ y queda en ___ pesos.', [['1,2', '1.2', '1,20'], ['1080', '1.080']], '100 + 20 = 120, y 120 ÷ 100 = 1,2. Después 900 × 1,2 = 1.080.'),
 NUM('Una bici de $ 40.000 sube 25 % y después baja 30 %. ¿Cuál es el precio final? Escribí solo el número.', 35000, 'Primero sube: 40.000 × 1,25 = 50.000. Después baja sobre ese precio: 50.000 × 0,7 = 35.000.'),
 CLA('[[balanza]] Un precio se multiplica por estos factores totales. Ubicá cada caso según si al final queda más caro o más barato.', ['Más caro', 'Más barato'], [('Sube 30 % y baja 20 %', 0), ('Sube 20 % y baja 30 %', 1), ('Baja 10 % y sube 25 %', 0), ('Baja 50 % y sube 60 %', 1)], 'Se multiplican los factores: 1,3 × 0,8 = 1,04, más caro. 1,2 × 0,7 = 0,84, más barato. 0,9 × 1,25 = 1,125, más caro. 0,5 × 1,6 = 0,8, más barato.')],
'3': [
 NUM('Iara deposita $ 12.000 al 7 % anual de interés simple durante 3 años. ¿Cuánto interés gana? Escribí solo el número.', 2520, 'Un año: 12.000 × 0,07 = 840, porque 7 ÷ 100 = 0,07. Tres años: 840 × 3 = 2.520.'),
 NUM('Un club deposita $ 25.000 al 8 % anual de interés simple durante 2 años. ¿Qué monto tiene al final?', 29000, 'Un año: 25.000 × 0,08 = 2.000. Dos años: 4.000. El monto suma el capital: 25.000 + 4.000 = 29.000.'),
 TAP('[[error]] Dante calculó el interés de $ 4.000 al 3 % anual durante 2 años. Tocá la línea que tiene el error.', ['El capital es 4.000 y el tiempo es 2', 'La tasa 3 % la escribo como 0,3', 'El interés de un año es 4.000 × 0,3 = 1.200', 'En 2 años son 2.400'], 1, '3 % es 3 ÷ 100 = 0,03, no 0,3. Un año: 4.000 × 0,03 = 120. Dos años: 240.'),
 FB('[[secuencia]] $ 6.000 al 4 % anual ganaron $ 960. Completá: en un año ganan ___ pesos, así que pasaron ___ años.', ['240', '4'], 'Un año: 6.000 × 0,04 = 240. Se divide el total ganado por el de un año: 960 ÷ 240 = 4.')],
'4': [
 NUM('Una huerta pasó de dar 150 tomates a dar 210. ¿Cuál fue la variación porcentual? Escribí solo el número.', 40, '210 − 150 = 60. Se divide por el valor inicial: 60 ÷ 150 = 0,4. Por 100: 40 %.'),
 MC('El agua de un tanque bajó de 750 a 600 litros. ¿Cuál fue la variación porcentual?', ['−20 %', '−25 %', '+20 %', '−150 %'], '−20 %', '600 − 750 = −150. Se divide por el inicial: −150 ÷ 750 = −0,2. Por 100: −20 %.'),
 CLA('[[balanza]] Ubicá cada cambio según si la variación supera el 30 % o no lo supera.', ['Supera el 30 %', 'No lo supera'], [('de 50 a 70', 0), ('de 80 a 100', 1), ('de 20 a 29', 0), ('de 300 a 360', 1)], 'Cada diferencia se divide por el valor inicial: 20 ÷ 50 = 40 %; 20 ÷ 80 = 25 %; 9 ÷ 20 = 45 %; 60 ÷ 300 = 20 %.'),
 ORD('[[etapas]] Ordená los pasos para calcular la variación de un precio que pasa de 320 a 400.', ['Restar 400 − 320 y obtener 80', 'Dividir 80 por 320, que es el valor inicial', 'Multiplicar 0,25 por 100', 'Responder que el precio subió 25 %'], 'Primero la diferencia, 80. Después se compara con el inicial: 80 ÷ 320 = 0,25. Por 100 es 25 %.')],
'5': [
 FB('[[secuencia]] Relámpago. El 10 % de 440 es ___ → entonces el 5 % es ___ .', ['44', '22'], 'El 10 % es 440 ÷ 10 = 44. El 5 % es la mitad de eso: 44 ÷ 2 = 22.'),
 MC('Relámpago. ¿Por qué número se multiplica un precio para rebajarlo 45 %?', ['0,55', '0,45', '1,45'], '0,55', 'Se paga 100 − 45 = 55 %, y 55 ÷ 100 = 0,55.'),
 TF('Relámpago. Subir 40 % y después bajar 40 % deja el mismo precio.', 'Falso', '1,4 × 0,6 = 0,84: el precio queda 16 % más bajo, porque la baja se calcula sobre un precio mayor.', 'error'),
 UNI('[[memorama]] Relámpago. Uní cada cambio con su variación.', [('de 10 a 13', '+30 %'), ('de 10 a 7', '−30 %'), ('de 25 a 50', '+100 %'), ('de 50 a 25', '−50 %')], 'Diferencia sobre el valor inicial: 3 ÷ 10 = 30 %; −3 ÷ 10 = −30 %; 25 ÷ 25 = 100 %; −25 ÷ 50 = −50 %.')]}

EX5 = [
 [1, NUM('Un libro tiene 280 páginas y Mora leyó el 65 %. ¿Cuántas páginas leyó?', 182, '280 × 65 = 18.200 y 18.200 ÷ 100 = 182 páginas.')],
 [1, SA('Escribí el 36 % como fracción simplificada.', ['9/25'], '36 % es 36/100. Se divide arriba y abajo por 4: 36 ÷ 4 = 9 y 100 ÷ 4 = 25.')],
 [1, NUM('En un curso de 45 personas, 27 aprobaron el primer intento. ¿Qué porcentaje es? Escribí solo el número.', 60, '27 ÷ 45 = 0,6 y 0,6 × 100 = 60 %.')],
 [2, MC('Un monitor de $ 90.000 tiene un descuento del 12 %. ¿Cuál es el precio final?', ['$ 79.200', '$ 89.988', '$ 10.800', '$ 78.000'], '$ 79.200', 'Se paga 100 − 12 = 88 %: 90.000 × 0,88 = 79.200. 10.800 es solo lo que se descuenta.')],
 [2, FB('Dos descuentos seguidos de 25 % y 20 %: el factor total es ___ y el descuento total es de ___ %.', [['0,6', '0.6', '0,60'], '40'], '0,75 × 0,8 = 0,6. Se paga el 60 %, así que se descuenta 100 − 60 = 40 %. Sumando daría 45, que está mal.')],
 [2, KW('Un comercio subió sus precios 20 % y la semana siguiente los bajó 20 %. El dueño dice que quedaron igual. Explicá si tiene razón y por qué.', [['no', 'menos', 'barato'], ['nuevo', 'base', '96', '0,96', 'sobre el precio']], 'No quedan igual: la baja se calcula sobre el precio nuevo, que es mayor. 1,2 × 0,8 = 0,96: quedan 4 % más baratos.', 'Quedan 4 % más baratos.', 'error')],
 [3, NUM('Se depositan $ 18.000 al 6 % anual de interés simple durante 5 años. ¿Cuál es el interés total? Escribí solo el número.', 5400, 'Un año: 18.000 × 0,06 = 1.080. Cinco años: 1.080 × 5 = 5.400.')],
 [3, NUM('Un capital de $ 15.000 al 4 % anual de interés simple ganó $ 1.800. ¿Cuántos años pasaron?', 3, 'Un año: 15.000 × 0,04 = 600. Años: 1.800 ÷ 600 = 3.')],
 [3, TF('En el interés simple, el segundo año se gana más que el primero porque ya hay más dinero.', 'Falso', 'En el interés simple se calcula siempre sobre el capital inicial, así que todos los años se gana lo mismo.', 'error')],
 [4, NUM('La cantidad de visitas a un museo pasó de 1.200 a 1.560. ¿Cuál fue la variación porcentual? Escribí solo el número.', 30, '1.560 − 1.200 = 360. 360 ÷ 1.200 = 0,3. Por 100: 30 %.')],
 [4, MC('Un teléfono pasó de $ 64.000 a $ 48.000. ¿Cuál fue la variación porcentual?', ['−25 %', '−33 %', '+25 %', '−16 %'], '−25 %', '48.000 − 64.000 = −16.000. Se divide por el inicial: −16.000 ÷ 64.000 = −0,25, o sea −25 %.')],
 [4, MS('Marcá todas las afirmaciones correctas sobre un valor que pasa de 125 a 150.', ['La diferencia es 25', 'La variación es +20 %', 'Se divide por 125', 'La variación es +25 %'], ['La diferencia es 25', 'La variación es +20 %', 'Se divide por 125'], '150 − 125 = 25. Se divide por el inicial: 25 ÷ 125 = 0,2, que es 20 %.', 'analizar')],
 [4, KW('Una compañera calculó la variación de 50 a 80 haciendo 30 ÷ 80. Explicá cuál es el error y cuál es el resultado correcto.', [['inicial', '50', 'partida'], ['60']], 'Hay que dividir por el valor inicial, 50, y no por el final. 30 ÷ 50 = 0,6: subió 60 %.', 'Subió 60 %.', 'error')]]

# =====================================================================================================
# MISIÓN 6 · RAZONES Y PROPORCIONES
# =====================================================================================================
L6 = {}
L6['1'] = {'temas': [
 T('Comparar dividiendo',
   m('razones', modo='razon'),
   m('razones_x', modo='razon'),
   ('Razón', 'Una razón es la comparación de dos cantidades por medio de una división, y se puede escribir con dos puntos o como una fracción.'),
   'El orden es muy importante: la cantidad que se nombra primero va arriba. Al simplificar se divide a las dos por el mismo número, y la comparación sigue diciendo lo mismo con cantidades más chicas y fáciles de leer.',
   ['15 perros y 10 gatos: 15 : 10.', 'Dividiendo por 5: 3 : 2.', 'Gatos y perros sería 2 : 3.']),
 T('Simplificar una razón',
   m('simplificar_barras', a=25, b=35),
   eleg('Elegí la forma más simple de cada razón.', [
     ('14 : 49', ['2 : 7', '7 : 2', '1 : 3'], 'Los dos se dividen por 7.'),
     ('45 : 27', ['5 : 3', '3 : 5', '9 : 5'], 'Buscá el mayor divisor de los dos.'),
     ('32 : 56', ['4 : 7', '8 : 14', '3 : 7'], 'Podés dividir por 8.'),
     ('60 : 36', ['5 : 3', '10 : 6', '6 : 5'], 'El mayor divisor común es 12.')]),
   ('Razón simplificada', 'Es la razón escrita con los números más chicos posibles, que se obtiene dividiendo las dos cantidades por su mayor divisor común.'),
   'El mayor divisor común es el número más grande que divide exactamente a las dos cantidades. Si se usa un divisor más chico, la razón todavía se puede seguir achicando hasta que no quede ninguno que sirva para ambas.',
   ['25 y 35 se dividen por 5.', '25 ÷ 5 = 5 y 35 ÷ 5 = 7.', '25 : 35 = 5 : 7.']),
 T('Qué cuenta una razón',
   tabla('Jugo: vasos de concentrado y de agua', ['Preparación', 'Cómo se simplifica', 'Razón'], [['2 y 8', '2 ÷ 2 y 8 ÷ 2', '1 : 4'], ['3 y 12', '3 ÷ 3 y 12 ÷ 3', '1 : 4'], ['5 y 15', '5 ÷ 5 y 15 ÷ 5', '1 : 3']], 'La tercera mezcla sale más fuerte.'),
   clas('¿La razón lleva unidad?', ['Sin unidad', 'Con unidad'], [['Alumnas y alumnos de un curso', 0], ['Pesos por cada kilo', 1], ['Largo y ancho de una cancha en metros', 0], ['Litros por cada minuto', 1], ['Tazas de arroz y tazas de agua', 0], ['Habitantes por kilómetro cuadrado', 1]]),
   ('Interpretar', 'Interpretar una razón es explicar con palabras cuántas unidades de la primera cantidad corresponden a cierta cantidad de la segunda.'),
   'Dos preparaciones con la misma razón simplificada tienen la misma proporción de ingredientes, aunque una sea más grande. Si la razón cambia, la mezcla cambia. Cuando las cantidades son de distinto tipo, la razón conserva las dos unidades.',
   ['1 : 4 es un vaso cada cuatro de agua.', '2 : 8 y 3 : 12 saben igual.', 'Pesos por kilo lleva unidad.'])],
 'recuerda': [
  R('Razón', 'Es una división que compara dos cantidades, y se puede escribir con dos puntos o en forma de fracción.', '15 : 10'),
  R('Orden', 'La cantidad que se menciona en primer lugar es la que se escribe primero dentro de la razón.', 'gatos : perros = 2 : 3'),
  R('Simplificar', 'Se dividen las dos cantidades por el mayor número que sea divisor de ambas al mismo tiempo.', '25 : 35 = 5 : 7'),
  R('Igualdad', 'Dos situaciones con la misma razón simplificada mantienen la misma relación entre sus dos cantidades.', '2 : 8 = 3 : 12')]}

L6['2'] = {'temas': [
 T('Del mapa a la realidad',
   m('escala'),
   m('escala_x'),
   ('Escala', 'La escala es la razón entre una medida del dibujo y la medida real, expresadas las dos en la misma unidad de longitud.'),
   'En una escala de uno a veinte mil, cada centímetro dibujado vale veinte mil centímetros reales. Para ir a la realidad se multiplica. Después se pasa a metros dividiendo por cien, y de metros a kilómetros dividiendo por mil.',
   ['7 cm en 1 : 20.000: 7 × 20.000 = 140.000 cm.', '140.000 ÷ 100 = 1.400 m.', '1.400 ÷ 1.000 = 1,4 km.']),
 T('De la realidad al plano',
   cuenta(('Una pared de 6 m en un plano 1 : 40', [
     ('([6 × 100]) ÷ 40', 'Primero, la misma unidad. Un metro tiene 100 cm: 6 × 100 = 600 cm.'),
     ('[600 ÷ 40]', 'De la realidad al plano se hace lo contrario que a la ida: se divide por la escala.'),
     ('15', 'En el plano la pared mide 15 cm.')])),
   eleg('Elegí cuánto mide cada cosa en el plano.', [
     ('Un patio de 15 m en un plano 1 : 100', ['15 cm', '150 cm', '1,5 cm'], '15 m son 1.500 cm.'),
     ('Una ventana de 3 m en un plano 1 : 25', ['12 cm', '75 cm', '8 cm'], '300 cm divididos por la escala.'),
     ('Una calle de 400 m en un plano 1 : 2.000', ['20 cm', '2 cm', '80 cm'], '400 m son 40.000 cm.'),
     ('Un aula de 9 m en un plano 1 : 75', ['12 cm', '9 cm', '67 cm'], '900 ÷ 75.')]),
   ('Camino de vuelta', 'Para saber cuánto mide algo en el plano se pasa la medida real a centímetros y después se la divide por el número de la escala.'),
   'La conversión de unidades va primero, porque la escala compara medidas expresadas de la misma manera. Como el dibujo es una versión reducida, el resultado tiene que ser mucho más chico que la medida real.',
   ['6 m = 600 cm.', '600 ÷ 40 = 15 cm.', 'El plano achica, por eso se divide.']),
 T('Averiguar la escala',
   tabla('Un mueble de 3 m se dibuja de 5 cm', ['Paso', 'Cuenta', 'Resultado'], [['Misma unidad', '3 × 100', '300 cm'], ['Real por cada cm', '300 ÷ 5', '60 cm'], ['Escala', '1 cm del dibujo : 60 cm reales', '1 : 60']], 'Se busca cuánto vale 1 cm del dibujo.'),
   unir('Uní cada escala con lo que representa 1 cm.', [('1 : 400', '4 metros'), ('1 : 25', '25 centímetros'), ('1 : 20.000', '200 metros'), ('1 : 500.000', '5 kilómetros')], [('1 : 500', '5 metros'), ('1 : 75', '75 centímetros'), ('1 : 25.000', '250 metros'), ('1 : 200.000', '2 kilómetros')]),
   ('Hallar la escala', 'La escala se averigua dividiendo la medida real por la medida del dibujo, siempre que las dos estén en la misma unidad.'),
   'El resultado indica cuántos centímetros reales entran en un centímetro del dibujo, y es el número que se escribe después del uno y los dos puntos. Sin igualar las unidades, ese número no tendría ningún sentido.',
   ['3 m = 300 cm.', '300 ÷ 5 = 60.', 'La escala es 1 : 60.'])],
 'recuerda': [
  R('Escala', 'Es la razón que compara una medida del dibujo con la medida real escrita en la misma unidad.', '1 : 20.000'),
  R('Ida', 'Para pasar del mapa a la realidad se multiplica la medida dibujada por el número de la escala.', '7 × 20.000 = 140.000 cm'),
  R('Vuelta', 'Para pasar de la realidad al plano se divide la medida real en centímetros por la escala.', '600 ÷ 40 = 15 cm'),
  R('Unidades', 'Cien centímetros forman un metro y mil metros forman un kilómetro al convertir las medidas.', '140.000 cm = 1,4 km')]}

L6['3'] = {'temas': [
 T('Dos razones iguales',
   m('razones', modo='proporcion'),
   m('razones_x', modo='proporcion'),
   ('Proporción', 'Una proporción es una igualdad entre dos razones, es decir, dos comparaciones que al simplificarse o dividirse dan el mismo resultado.'),
   'Para comprobarlo se puede hacer la división de cada razón y comparar los dos cocientes, o simplificar ambas fracciones. Si dan lo mismo, forman una proporción. Si dan distinto, son solamente dos razones que no se pueden igualar.',
   ['10/15 y 14/21: las dos valen 2/3.', '10 ÷ 5 = 2 y 15 ÷ 5 = 3.', '14 ÷ 7 = 2 y 21 ÷ 7 = 3.']),
 T('La propiedad fundamental',
   cuenta(('3/7 = 12/28 · extremos', [
     ('[3 × 28]', 'Los extremos son el 3, arriba a la izquierda, y el 28, abajo a la derecha. Se multiplican entre sí.'),
     ('84', 'El producto de los extremos es 84. Ahora hay que compararlo con el de los medios.')]),
    ('3/7 = 12/28 · medios', [
     ('[7 × 12]', 'Los medios son el 7 y el 12, los otros dos números de la cruz. Se multiplican entre sí.'),
     ('84', 'También da 84. Como los dos productos son iguales, es una proporción.')])),
   clas('Multiplicá en cruz y clasificá cada igualdad.', ['Es proporción', 'No es proporción'], [['3/7 = 12/28', 0], ['5/6 = 15/18', 0], ['4/5 = 12/16', 1], ['7/9 = 14/20', 1], ['8/12 = 10/15', 0], ['2/9 = 6/25', 1]]),
   ('Productos cruzados', 'En toda proporción, multiplicar los extremos da el mismo resultado que multiplicar los medios; por eso se dice que se multiplica en cruz.'),
   'En la igualdad a sobre b igual a c sobre d, los extremos son a y d, y los medios son b y c. Se hacen las dos multiplicaciones y se comparan. Es una forma rápida de comprobar sin dividir.',
   ['3/7 = 12/28: 3 × 28 = 84.', 'Y 7 × 12 = 84.', 'Los dos dan igual: es proporción.']),
 T('El término que falta',
   m('razones', modo='desconocido'),
   m('razones_x', modo='desconocido'),
   ('Incógnita', 'Es el número desconocido de una proporción, que se puede calcular usando que los dos productos cruzados tienen que dar exactamente lo mismo.'),
   'Se escriben los dos productos igualados. El que no tiene la incógnita se calcula primero. Como la incógnita queda multiplicada por un número, para dejarla sola se divide por ese número. Al final se reemplaza para controlar.',
   ['6/7 = x/42: 7 · x = 6 × 42 = 252.', 'x = 252 ÷ 7 = 36.', 'Control: 6 × 42 = 7 × 36.'])],
 'recuerda': [
  R('Proporción', 'Es la igualdad entre dos razones que dan exactamente el mismo cociente al hacer cada división.', '10/15 = 14/21'),
  R('En cruz', 'En una proporción el producto de los extremos coincide siempre con el producto de los medios.', '3 × 28 = 7 × 12'),
  R('Despejar', 'La incógnita se obtiene calculando el producto conocido y dividiéndolo por el número que la acompaña.', 'x = 252 ÷ 7 = 36'),
  R('Control', 'Se reemplaza la incógnita por el valor hallado y se vuelven a comparar los productos cruzados.', '6 × 42 = 7 × 36')]}

L6['4'] = {'temas': [
 T('Velocidad',
   m('velocidad'),
   m('velocidad_x'),
   ('Velocidad', 'La velocidad es la razón entre la distancia que se recorre y el tiempo que se tarda, y dice cuánto se avanza en cada unidad de tiempo.'),
   'Se calcula dividiendo la distancia por el tiempo. A partir de ahí se puede averiguar cualquiera de los tres datos: la distancia es la velocidad por el tiempo, y el tiempo es la distancia dividida por la velocidad.',
   ['216 km en 3 h: 216 ÷ 3 = 72 km/h.', 'En 5 h: 72 × 5 = 360 km.', 'Para 144 km: 144 ÷ 72 = 2 h.']),
 T('Densidad',
   cuenta(('Un bloque de 540 g ocupa 200 cm³', [
     ('540/200', 'La densidad es la masa dividida por el volumen: 540 gramos sobre 200 cm³.'),
     ('[54/20]', 'Arriba y abajo se divide por 10: 540 ÷ 10 = 54 y 200 ÷ 10 = 20.'),
     ('[54 ÷ 20]', 'Se hace la división: 20 entra 2 veces en 54 y sobran 14; 14 ÷ 20 = 0,7. En total, 2 + 0,7 = 2,7.'),
     ('2,7', 'La densidad es 2,7 g/cm³: cada centímetro cúbico pesa 2,7 gramos.')])),
   eleg('Elegí el resultado correcto.', [
     ('Densidad de 240 g que ocupan 80 cm³', ['3 g/cm³', '320 g/cm³', '0,33 g/cm³'], 'Masa dividida por volumen.'),
     ('Masa de 60 cm³ de un material de 5 g/cm³', ['300 g', '12 g', '65 g'], 'Cada cm³ pesa 5 g.'),
     ('Volumen de 96 g de un material de 8 g/cm³', ['12 cm³', '768 cm³', '88 cm³'], '¿Cuántas veces entra 8 en 96?'),
     ('Densidad de 45 g que ocupan 90 cm³', ['0,5 g/cm³', '2 g/cm³', '135 g/cm³'], 'La masa es la mitad del volumen.')]),
   ('Densidad', 'La densidad es la razón entre la masa de un cuerpo y el volumen que ocupa, y dice cuánta masa hay en cada unidad de volumen.'),
   'Sirve para comparar materiales aunque los pedazos tengan tamaños distintos. Se calcula dividiendo la masa por el volumen. Si se conoce la densidad, la masa sale multiplicando por el volumen, y el volumen sale dividiendo la masa.',
   ['540 g en 200 cm³: 2,7 g/cm³.', 'Masa = densidad × volumen.', 'Volumen = masa ÷ densidad.']),
 T('Cambiar de unidad',
   tabla('Pasar 90 km/h a metros por segundo', ['Paso', 'Cuenta', 'Resultado'], [['Distancia en metros', '90 × 1.000', '90.000 m'], ['Una hora en segundos', '60 × 60', '3.600 s'], ['Metros en cada segundo', '90.000 ÷ 3.600', '25 m/s']], 'Dividir por 3,6 hace lo mismo de una sola vez.'),
   unir('Uní cada velocidad con su equivalente en metros por segundo.', [('18 km/h', '5 m/s'), ('36 km/h', '10 m/s'), ('108 km/h', '30 m/s'), ('144 km/h', '40 m/s')], [('54 km/h', '15 m/s'), ('72 km/h', '20 m/s'), ('126 km/h', '35 m/s'), ('180 km/h', '50 m/s')]),
   ('Conversión', 'Convertir una razón es escribirla con otras unidades sin cambiar lo que representa, transformando la cantidad de arriba y la de abajo.'),
   'Un kilómetro tiene mil metros y una hora tiene tres mil seiscientos segundos. Al convertir las dos cantidades y volver a dividir se obtienen metros por segundo. De ahí sale el atajo de dividir por tres coma seis.',
   ['90 km = 90.000 m.', '1 h = 60 × 60 = 3.600 s.', '90.000 ÷ 3.600 = 25 m/s.'])],
 'recuerda': [
  R('Velocidad', 'Se obtiene dividiendo la distancia recorrida por la cantidad de tiempo que se tardó en recorrerla.', '216 ÷ 3 = 72 km/h'),
  R('Despejar', 'La distancia es velocidad por tiempo, y el tiempo es la distancia dividida por la velocidad.', '72 × 5 = 360 km'),
  R('Densidad', 'Es la masa de un cuerpo dividida por el volumen que ocupa, con las dos unidades escritas.', '540 ÷ 200 = 2,7 g/cm³'),
  R('Convertir', 'Para pasar de kilómetros por hora a metros por segundo se divide la velocidad por tres coma seis.', '90 ÷ 3,6 = 25 m/s')]}

ACT6 = {
'1': [
 SA('En un vivero hay 36 rosales y 48 jazmines. Escribí la razón entre rosales y jazmines, simplificada, como fracción.', ['3/4', '3 : 4', '3:4'], 'El mayor divisor de 36 y 48 es 12: 36 ÷ 12 = 3 y 48 ÷ 12 = 4.'),
 UNI('[[memorama]] Uní cada razón con su forma simplificada.', [('16 : 40', '2 : 5'), ('42 : 12', '7 : 2'), ('27 : 63', '3 : 7'), ('55 : 22', '5 : 2')], 'Se dividen las dos cantidades: 16 y 40 por 8; 42 y 12 por 6; 27 y 63 por 9; 55 y 22 por 11.'),
 TAP('[[error]] En un coro hay 10 varones y 30 mujeres. Lola escribió la razón entre mujeres y varones. Tocá la línea que tiene el error.', ['Me piden mujeres y varones, en ese orden', 'Escribo 10 : 30', 'Divido los dos por 10', 'La razón es 1 : 3'], 1, 'Primero van las mujeres: 30 : 10. Dividiendo por 10 queda 3 : 1.'),
 CLA('[[balanza]] Tres vasos de pintura blanca y seis de azul dan un celeste. Ubicá cada mezcla según si da el mismo tono.', ['Mismo tono', 'Otro tono'], [('5 blancos y 10 azules', 0), ('4 blancos y 7 azules', 1), ('8 blancos y 16 azules', 0), ('6 blancos y 9 azules', 1)], 'El tono original es 3 : 6 = 1 : 2. 5 : 10 y 8 : 16 también dan 1 : 2. En 4 : 7 el doble de 4 es 8 y no 7, y 6 : 9 es 2 : 3.')],
'2': [
 NUM('En un mapa de escala 1 : 25.000, dos plazas están a 8 cm. ¿Cuántos kilómetros hay en la realidad?', 2, '8 × 25.000 = 200.000 cm. 200.000 ÷ 100 = 2.000 m y 2.000 ÷ 1.000 = 2 km.'),
 NUM('Un puente de 45 m se dibuja en un plano de escala 1 : 300. ¿Cuántos centímetros mide en el plano?', 15, '45 m = 4.500 cm. De la realidad al plano se divide: 4.500 ÷ 300 = 15 cm.'),
 MC('[[comparar]] En un plano 1 : 150, una puerta ocupa 2 cm. ¿Quién calculó bien su medida real?', ['Nico: | hizo 2 × 150 cm | 3 m', 'Sol: | hizo 150 ÷ 2 cm | 0,75 m', 'Axel: | sumó 150 + 2 cm | 1,52 m'], 'Nico: | hizo 2 × 150 cm | 3 m', 'Del plano a la realidad se multiplica: 2 × 150 = 300 cm, que son 3 m.', 'error'),
 FB('[[secuencia]] Una mesa de 1,2 m se dibuja de 3 cm. Completá: la mesa mide ___ cm y la escala es 1 : ___ .', ['120', '40'], '1,2 × 100 = 120 cm. Cada cm del dibujo vale 120 ÷ 3 = 40 cm reales: 1 : 40.')],
'3': [
 NUM('En la proporción 7/12 = x/60, ¿cuánto vale x?', 35, '12 · x = 7 × 60 = 420. Se divide por 12: 420 ÷ 12 = 35.'),
 MS('[[chequeo]] Marcá TODAS las igualdades que son proporciones.', ['4/10 = 6/15', '9/12 = 15/20', '5/8 = 10/18', '3/11 = 9/33', '6/7 = 12/15'], ['4/10 = 6/15', '9/12 = 15/20', '3/11 = 9/33'], 'En cruz: 4 × 15 = 10 × 6 = 60; 9 × 20 = 12 × 15 = 180; 3 × 33 = 11 × 9 = 99. En cambio 90 y 80 son distintos, y también 90 y 84.', 'analizar'),
 TAP('[[error]] Mateo resolvió 4/7 = 20/x. Tocá la línea que tiene el error.', ['Tengo 4/7 = 20/x', 'Multiplico en cruz: 4 · x = 7 × 20', 'Entonces 4 · x = 140', 'Para despejar hago 140 × 4 = 560'], 3, 'El 4 multiplica a la x, así que para dejarla sola se divide: 140 ÷ 4 = 35.'),
 ORD('[[etapas]] Ordená los pasos para resolver 9/15 = x/40.', ['Plantear 15 · x = 9 × 40', 'Calcular 9 × 40 = 360', 'Dividir 360 por 15', 'Obtener x = 24'], 'Se multiplica en cruz, se calcula el producto conocido, 360, y se divide por 15: 24.')],
'4': [
 MC('[[comparar]] Un tren recorre 340 km en 4 horas. ¿Quién calculó bien su velocidad?', ['Tomi: | hizo 340 ÷ 4 | 85 km/h', 'Abril: | hizo 340 × 4 | 1.360 km/h', 'Ian: | hizo 340 − 4 | 336 km/h'], 'Tomi: | hizo 340 ÷ 4 | 85 km/h', 'La velocidad es la distancia dividida por el tiempo, porque dice cuánto se avanza en una hora: 340 ÷ 4 = 85 km/h.', 'error'),
 FB('[[secuencia]] Una ciclista va a 18 km/h. Completá: en 3 horas recorre ___ km, y en 3 horas y media recorre ___ km.', ['54', '63'], 'Distancia es velocidad por tiempo: 18 × 3 = 54 km. En media hora hace la mitad de 18, 9 km, y 54 + 9 = 63 km.'),
 NUM('Una pieza de metal de 356 g ocupa 40 cm³. ¿Cuál es su densidad en g/cm³? Podés usar coma.', 8.9, 'Densidad es masa dividida por volumen: 356 ÷ 40 = 8,9 g/cm³.'),
 CLA('[[balanza]] Ubicá cada cuerpo según si su densidad es mayor o menor que 1 g/cm³.', ['Mayor que 1', 'Menor que 1'], [('300 g en 150 cm³', 0), ('75 g en 100 cm³', 1), ('520 g en 400 cm³', 0), ('48 g en 60 cm³', 1)], 'Masa dividida por volumen: 300 ÷ 150 = 2; 75 ÷ 100 = 0,75; 520 ÷ 400 = 1,3; 48 ÷ 60 = 0,8.')],
'5': [
 FB('[[secuencia]] Relámpago. Simplificá 40 : 56. Queda ___ : ___ .', ['5', '7'], 'Los dos se pueden dividir por 8: 40 ÷ 8 = 5 y 56 ÷ 8 = 7.'),
 MC('Relámpago. En escala 1 : 300.000, ¿cuántos kilómetros son 1 cm?', ['3 km', '30 km', '300 km'], '3 km', '300.000 cm ÷ 100 = 3.000 m y 3.000 ÷ 1.000 = 3 km.'),
 TF('Relámpago. 5/9 = 10/19 es una proporción.', 'Falso', 'En cruz, 5 × 19 = 95 y 9 × 10 = 90. Son distintos.', 'error'),
 UNI('[[memorama]] Relámpago. Uní cada viaje con su velocidad.', [('260 km en 4 h', '65 km/h'), ('270 km en 3 h', '90 km/h'), ('90 km en 2 h', '45 km/h'), ('550 km en 5 h', '110 km/h')], 'Distancia dividida por tiempo: 260 ÷ 4 = 65; 270 ÷ 3 = 90; 90 ÷ 2 = 45; 550 ÷ 5 = 110.')]}

EX6 = [
 [1, SA('En una biblioteca hay 54 novelas y 30 cuentos. Escribí la razón entre novelas y cuentos, simplificada, como fracción.', ['9/5', '9 : 5', '9:5'], 'El mayor divisor de 54 y 30 es 6: 54 ÷ 6 = 9 y 30 ÷ 6 = 5.')],
 [1, TF('Bruno dice que las razones 4 : 6 y 6 : 4 significan lo mismo. ¿Es verdadero?', 'Falso', 'El orden importa: 4 ÷ 6 es menor que 1 y 6 ÷ 4 es mayor que 1.', 'error')],
 [1, MC('¿Cuál de estas mezclas tiene la misma razón que 4 de leche por cada 14 de agua?', ['6 y 21', '8 y 18', '10 y 20', '2 y 12'], '6 y 21', '4 : 14 dividido por 2 es 2 : 7. 6 : 21 dividido por 3 también es 2 : 7.')],
 [2, NUM('Un mapa tiene escala 1 : 400.000 y dos ciudades están a 9 cm. ¿Cuántos kilómetros las separan?', 36, '9 × 400.000 = 3.600.000 cm. ÷ 100 = 36.000 m y ÷ 1.000 = 36 km.')],
 [2, NUM('Una pileta de 25 m de largo se dibuja en escala 1 : 125. ¿Cuántos centímetros mide en el plano?', 20, '25 m = 2.500 cm, y 2.500 ÷ 125 = 20 cm.')],
 [2, KW('Un compañero calculó cuánto mide en la realidad una calle de 6 cm en un mapa 1 : 10.000 dividiendo 10.000 por 6. Explicá su error y decí cuántos metros son.', [['multiplic*'], ['600']], 'Del mapa a la realidad se multiplica: 6 × 10.000 = 60.000 cm, que son 600 m.', 'Son 600 m.', 'error')],
 [3, NUM('Calculá x en la proporción x/16 = 21/48.', 7, '48 · x = 16 × 21 = 336. Se divide por 48: 336 ÷ 48 = 7.')],
 [3, MC('Para 6 porciones se usan 250 g de fideos por cada 3. ¿Qué proporción sirve para hallar la cantidad de 6 porciones?', ['250/3 = x/6', '250/6 = x/3', '3/250 = x/6', '250/x = 6/3'], '250/3 = x/6', 'Las dos razones comparan en el mismo orden, gramos sobre porciones. 3 · x = 250 × 6, así que x = 1.500 ÷ 3 = 500 g.', 'analizar')],
 [3, FB('Para comprobar si 8/14 = 12/21 es proporción: 8 × 21 = ___ y 14 × 12 = ___ .', ['168', '168'], '8 × 21 = 168 y 14 × 12 = 168. Como dan lo mismo, es una proporción.')],
 [4, NUM('Un avión recorre 2.400 km a 600 km/h. ¿Cuántas horas tarda?', 4, 'Tiempo es distancia dividida por velocidad: 2.400 ÷ 600 = 4 horas.')],
 [4, NUM('Un aceite tiene densidad 0,92 g/cm³. ¿Cuántos gramos pesan 500 cm³?', 460, 'Masa es densidad por volumen: 0,92 × 500 = 460 g.')],
 [4, NUM('Un corredor va a 14,4 km/h. ¿Cuántos metros recorre en cada segundo?', 4, '14,4 km son 14.400 m y 1 hora son 3.600 s. 14.400 ÷ 3.600 = 4 m/s.')],
 [4, ORD('Ordená estas velocidades de la menor a la mayor.', ['8 m/s', '36 km/h', '12 m/s', '54 km/h'], 'Se pasan a la misma unidad: 36 km/h ÷ 3,6 = 10 m/s y 54 km/h ÷ 3,6 = 15 m/s. Orden: 8, 10, 12 y 15 m/s.')]]

for q in [x for a_ in (ACT5, ACT6) for l in a_.values() for x in l] + [e[1] for e in EX5 + EX6]:
    if q['t'] == 'keywords' and isinstance(q['r'], dict):
        ref = q['e']; q['o'] = {'ayuda': 'Escribí una o dos frases.'}; q['r'] = ref

def reemplazar(act, ex):
    def f(M):
        M['act'] = act; M['examen'] = ex
    return f

solo = sys.argv[1:] or ['5', '6']
if '5' in solo: guardar('contenido/matematica-2/mision-5/mision-5.json', L5, ajustes=reemplazar(ACT5, EX5))
if '6' in solo: guardar('contenido/matematica-2/mision-6/mision-6.json', L6, ajustes=reemplazar(ACT6, EX6))
