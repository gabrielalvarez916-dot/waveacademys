# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 · Misión 8: lección interactiva, carpeta de 4, actividades (4 por nivel) y examen de 13.
Corre DESPUÉS de mision.py (que arma el borrador): python3 mision.py && python3 leccion.py"""
import json, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', '..', '..', 'tools'))
from juegos_actividad import crucigrama
R = os.path.join(AQUI, 'mision-8.json')
M = json.load(open(R, encoding='utf-8'))
def acepta(*ws):
    o = []
    for w in ws: o += [w.upper(), w.lower(), w.capitalize()]
    return list(dict.fromkeys(o))
def T(titulo, d, items, ej, pr): return {'titulo': titulo, 'explicacion': [{'tipo': 'definicion', 'texto': d}, {'tipo': 'lista', 'items': items}], 'ejemplo': ej, 'ejercicio': pr}
def rec(c, d, e): return {'concepto': c, 'definicion': d, 'ejemplo': e}
def it(cons, ops, bien, ayuda): return {'cons': cons, 'ops': ops, 'bien': bien, 'ayuda': ayuda}
L = {}
L['1'] = {'temas': [
 T('¿DE DÓNDE VIENE?', 'CADA ALIMENTO VIENE DE ALGÚN LUGAR: DE UNA PLANTA, DE UN ANIMAL O DE LA NATURALEZA SIN VIDA.', ['VEGETAL: DE LAS PLANTAS.', 'ANIMAL: DE LOS ANIMALES.', 'MINERAL: AGUA Y SAL.'], {'motor': 'origen_alimento', 'p': {}}, {'motor': 'origen_alimento_x', 'p': {}}),
 T('DEL CAMPO A LA MESA', 'MUCHOS ALIMENTOS HACEN UN VIAJE: SE COSECHAN, SE TRANSFORMAN Y LLEGAN AL NEGOCIO.', ['EMPIEZA EN EL CAMPO O LA HUERTA.', 'SIGUE EN UNA FÁBRICA.', 'TERMINA EN LA MESA.'], {'motor': 'del_campo_mesa', 'p': {}}, {'motor': 'del_campo_mesa_x', 'p': {}})],
 'recuerda': [rec('ORIGEN VEGETAL', 'SON LOS ALIMENTOS QUE VIENEN DE LAS PLANTAS.', 'LA MANZANA Y EL PAN 🍎.'), rec('ORIGEN ANIMAL', 'SON LOS ALIMENTOS QUE VIENEN DE LOS ANIMALES.', 'LA LECHE, EL HUEVO Y LA MIEL 🥚.'), rec('ORIGEN MINERAL', 'SON LOS QUE NO VIENEN DE UN SER VIVO.', 'EL AGUA Y LA SAL 🧂.')]}
L['2'] = {'temas': [
 T('CADA UNO EN SU GRUPO', 'PARA ORDENAR LO QUE COMEMOS, JUNTAMOS LOS ALIMENTOS QUE SE PARECEN.', ['EL QUESO VA CON LA LECHE.', 'EL POLLO VA CON EL HUEVO.', 'EL CARAMELO VA CON LOS DULCES.'], {'motor': 'grupo_alimento', 'p': {}}, {'motor': 'grupo_alimento_x', 'p': {}}),
 T('¿PARA QUÉ SIRVE?', 'CADA GRUPO LE DA ALGO DISTINTO AL CUERPO. POR ESO CONVIENE COMER UN POCO DE CADA UNO.', ['ENERGÍA PARA JUGAR.', 'HUESOS FUERTES.', 'CRECER SANOS.'], {'motor': 'para_que_sirve', 'p': {}}, {'motor': 'para_que_sirve_x', 'p': {}})],
 'recuerda': [rec('GRUPOS DE ALIMENTOS', 'SON CONJUNTOS DE ALIMENTOS PARECIDOS.', 'LECHE, YOGUR Y QUESO: LÁCTEOS 🥛.'), rec('CEREALES', 'NOS DAN ENERGÍA PARA MOVERNOS Y JUGAR.', 'EL ARROZ Y LOS FIDEOS 🍚.'), rec('COMER VARIADO', 'ES COMER UN POCO DE CADA GRUPO.', 'FRUTA, PAN, LECHE Y HUEVO 🍽️.')]}
L['3'] = {'temas': [
 T('MI PLATO', 'UN PLATO SALUDABLE TIENE UN POCO DE CADA GRUPO Y CADA PARTE OCUPA SU LUGAR.', ['MITAD: VERDURAS Y FRUTAS.', 'UN CUARTO: CEREALES.', 'UN CUARTO: CARNE O HUEVO.'], {'motor': 'plato_armar', 'p': {}}, {'motor': 'plato_armar_x', 'p': {}}),
 T('¿TODOS LOS DÍAS?', 'ALGUNOS ALIMENTOS NOS HACEN BIEN SIEMPRE. OTROS CONVIENE COMERLOS SOLO DE VEZ EN CUANDO.', ['FRUTAS, VERDURAS Y AGUA: SIEMPRE.', 'GOLOSINAS Y GASEOSA: A VECES.', 'TIENEN MUCHA AZÚCAR O GRASA.'], {'motor': 'cada_dia', 'p': {}}, {'motor': 'cada_dia_x', 'p': {}})],
 'recuerda': [rec('PLATO SALUDABLE', 'MITAD VERDURAS Y FRUTAS, UN CUARTO CEREALES Y UN CUARTO CARNE O HUEVO.', 'ENSALADA, ARROZ Y POLLO 🥗.'), rec('AGUA', 'ES LA MEJOR BEBIDA PARA ACOMPAÑAR LA COMIDA.', 'UN VASO DE AGUA 💧.'), rec('DE VEZ EN CUANDO', 'SON LOS ALIMENTOS CON MUCHA AZÚCAR, GRASA O SAL.', 'LA TORTA DEL CUMPLEAÑOS 🎂.')]}
L['4'] = {'temas': [
 T('LOS SELLOS NEGROS', 'ALGUNOS PAQUETES TIENEN SELLOS NEGROS. CADA SELLO AVISA QUE EL ALIMENTO TIENE ALGO DE MÁS.', ['AZÚCARES: MUCHA AZÚCAR.', 'SODIO: MUCHA SAL.', 'MÁS SELLOS: DE VEZ EN CUANDO.'], {'motor': 'etiqueta_sellos', 'p': {}}, {'motor': 'etiqueta_sellos_x', 'p': {}}),
 T('LA LISTA DE INGREDIENTES', 'ATRÁS DEL PAQUETE HAY UNA LISTA QUE DICE TODO LO QUE TIENE EL ALIMENTO.', ['SE LLAMA INGREDIENTES.', 'EL PRIMERO ES EL QUE MÁS HAY.', 'EL ÚLTIMO, EL QUE MENOS.'], {'motor': 'ingredientes_orden', 'p': {}}, {'motor': 'ingredientes_orden_x', 'p': {}})],
 'recuerda': [rec('SELLO', 'ES UN OCTÓGONO NEGRO QUE AVISA QUE UN ALIMENTO TIENE ALGO DE MÁS.', 'EXCESO EN AZÚCARES ⬛.'), rec('SODIO', 'ES OTRA FORMA DE DECIR SAL.', 'LAS PAPAS DE PAQUETE 🥔.'), rec('INGREDIENTES', 'ES LA LISTA DE LO QUE TIENE UN ALIMENTO: EL PRIMERO ES EL QUE MÁS HAY.', 'PAN: HARINA, AGUA, SAL 🍞.')]}
for k in L: M['niveles'][k]['leccion'] = L[k]
CAR = {
 '1': [('TARJETA 1: LA LECHE, ¿DE QUÉ ORIGEN ES?', 'aplicar', 'ANIMAL.', acepta('ANIMAL', 'ORIGEN ANIMAL', 'DE ORIGEN ANIMAL')),
       ('TARJETA 2: LA MANZANA, ¿DE QUÉ ORIGEN ES?', 'aplicar', 'VEGETAL.', acepta('VEGETAL', 'ORIGEN VEGETAL', 'DE ORIGEN VEGETAL')),
       ('CONTÁ EL VIAJE DEL PAN, DESDE EL CAMPO HASTA TU MESA.', 'analizar', 'TRIGO, HARINA Y PAN.', ['MI RESPUESTA']),
       ('LEO DICE QUE TODOS LOS ALIMENTOS VIENEN DE LAS PLANTAS. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: LA LECHE VIENE DE LA VACA.', ['NO', 'no', 'No'])],
 '2': [('TARJETA 1: EL QUESO, ¿EN QUÉ GRUPO VA?', 'aplicar', 'LÁCTEOS.', acepta('LÁCTEOS', 'LACTEOS', 'EN LÁCTEOS', 'EN LACTEOS')),
       ('TARJETA 2: EL ARROZ, ¿EN QUÉ GRUPO VA?', 'aplicar', 'CEREALES.', acepta('CEREALES', 'CEREALES Y LEGUMBRES', 'EN CEREALES')),
       ('¿POR QUÉ CONVIENE COMER DE TODOS LOS GRUPOS?', 'analizar', 'CADA GRUPO AYUDA DISTINTO.', ['MI RESPUESTA']),
       ('LEO DICE QUE LOS DULCES SON PARA TODOS LOS DÍAS. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: DE VEZ EN CUANDO.', ['NO', 'no', 'No'])],
 '3': [('TARJETA 1: ¿QUÉ VA EN LA MITAD DEL PLATO?', 'recordar', 'VERDURAS Y FRUTAS.', acepta('VERDURAS', 'VERDURAS Y FRUTAS', 'FRUTAS Y VERDURAS')),
       ('TARJETA 2: ¿QUÉ CONVIENE TOMAR CON LA COMIDA?', 'recordar', 'AGUA.', acepta('AGUA', 'EL AGUA')),
       ('DIBUJÁ TU PLATO SALUDABLE Y PONELE NOMBRE A CADA PARTE.', 'analizar', 'TU PLATO.', ['MI PLATO']),
       ('LEO DICE QUE UN PLATO CON SOLO FIDEOS ES SALUDABLE. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: LE FALTAN VERDURAS Y CARNE.', ['NO', 'no', 'No'])],
 '4': [('TARJETA 1: GALLETITAS CON 3 SELLOS O UNA MANZANA: ¿CUÁL CONVIENE MÁS?', 'aplicar', 'LA MANZANA.', acepta('MANZANA', 'LA MANZANA')),
       ('TARJETA 2: AZÚCAR, MAÍZ Y SAL: ¿QUÉ TIENE MÁS?', 'aplicar', 'AZÚCAR.', acepta('AZÚCAR', 'AZUCAR', 'MÁS AZÚCAR', 'MAS AZUCAR')),
       ('BUSCÁ UN PAQUETE EN TU CASA. ¿CUÁNTOS SELLOS TIENE?', 'analizar', 'TU RESPUESTA.', ['MI RESPUESTA']),
       ('LEO DICE QUE UN PRODUCTO CON MUCHOS SELLOS ES MÁS SANO. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: TIENE COSAS DE MÁS.', ['NO', 'no', 'No'])]}
for k, items in CAR.items():
    N = M['niveles'][k]
    N['carpeta'] = [c[0] for c in items]; N['carpeta_nivel'] = [c[1] for c in items]
    N['respuestas_carpeta'] = [c[3] for c in items]; N.setdefault('soluciones', {})['carpeta'] = [c[2] for c in items]
mc = lambda p, o, c, e, n: {'t': 'multiple_choice', 'p': p, 'o': o, 'r': {'correcta': c}, 'e': e, 'n': n}
def match(p, iz, de, e, n): return {'t': 'matching', 'p': p, 'o': {'izquierda': iz, 'derecha': de}, 'r': {'pares': dict(zip(iz, de))}, 'e': e, 'n': n}
def clas(p, m, cats, e, n): return {'t': 'classify', 'p': p, 'o': {'elementos': list(m.keys()), 'categorias': cats}, 'r': {'categorias': m}, 'e': e, 'n': n}
def tap(p, segs, k, e): return {'t': 'tap_text', 'p': p, 'o': {'segmentos': segs, 'modo': 'lineas'}, 'r': {'tocar': [k]}, 'e': e, 'n': 'error'}
def ms(p, ops, ok, e, n): return {'t': 'multi_select', 'p': p, 'o': ops, 'r': {'correctas': ok}, 'e': e, 'n': n}
def orden(p, des, ok, e, n): return {'t': 'ordering', 'p': p, 'o': des, 'r': {'orden': ok}, 'e': e, 'n': n}
fb = lambda p, hs, e, n: {'t': 'fill_blank', 'p': p, 'o': {}, 'r': {'huecos': hs}, 'e': e, 'n': n}
A = {}
A['1'] = [clas('[[esquema]] ¿DE DÓNDE VIENE?', {'🍎 MANZANA': 'VEGETAL', '🥕 ZANAHORIA': 'VEGETAL', '🥚 HUEVO': 'ANIMAL', '🍯 MIEL': 'ANIMAL', '💧 AGUA': 'MINERAL', '🧂 SAL': 'MINERAL'}, ['VEGETAL', 'ANIMAL', 'MINERAL'], 'PLANTAS, ANIMALES O NATURALEZA SIN VIDA.', 'aplicar'),
 orden('[[etapas]] ORDENÁ EL VIAJE DEL PAN.', ['🍞 PAN', '🌾 TRIGO', '⚙️ HARINA'], ['🌾 TRIGO', '⚙️ HARINA', '🍞 PAN'], 'DEL CAMPO A LA MESA.', 'aplicar'),
 mc('LA MIEL, ¿DE DÓNDE VIENE?', ['DE LAS ABEJAS', 'DE UNA FLOR', 'DEL MAR'], 'DE LAS ABEJAS', 'ES DE ORIGEN ANIMAL.', 'recordar'),
 tap('[[error]] LEO HABLÓ DE LOS ALIMENTOS. TOCÁ EL ERROR.', ['LA MANZANA ES VEGETAL', 'TODOS LOS ALIMENTOS VIENEN DE LAS PLANTAS', 'LA SAL ES MINERAL'], 1, 'LA LECHE VIENE DE LA VACA.')]
A['2'] = [match('[[memorama]] UNÍ CADA ALIMENTO CON SU GRUPO.', ['🧀 QUESO', '🍝 FIDEOS', '🐟 PESCADO'], ['LÁCTEOS', 'CEREALES', 'CARNES Y HUEVOS'], 'PENSÁ QUÉ TIPO DE ALIMENTO ES.', 'aplicar'),
 ms('¿QUÉ ALIMENTOS SON FRUTAS O VERDURAS? ELEGÍ TODOS.', ['🍌 BANANA', '🥕 ZANAHORIA', '🍞 PAN', '🍬 CARAMELO'], ['🍌 BANANA', '🥕 ZANAHORIA'], 'EL PAN ES CEREAL; EL CARAMELO, DULCE.', 'aplicar'),
 fb('LOS LÁCTEOS HACEN FUERTES LOS ___ .', [['HUESOS', 'huesos', 'Huesos']], 'Y LOS DIENTES.', 'recordar'),
 tap('[[error]] LEO HABLÓ DE LOS GRUPOS. TOCÁ EL ERROR.', ['EL QUESO ES UN LÁCTEO', 'LOS DULCES SON PARA TODOS LOS DÍAS', 'EL ARROZ ES UN CEREAL'], 1, 'SON DE VEZ EN CUANDO.')]
A['3'] = [clas('[[esquema]] ¿CUÁNDO CONVIENE?', {'🍎 FRUTA': 'TODOS LOS DÍAS', '💧 AGUA': 'TODOS LOS DÍAS', '🥛 LECHE': 'TODOS LOS DÍAS', '🍬 GOLOSINAS': 'DE VEZ EN CUANDO', '🥤 GASEOSA': 'DE VEZ EN CUANDO', '🍰 TORTA': 'DE VEZ EN CUANDO'}, ['TODOS LOS DÍAS', 'DE VEZ EN CUANDO'], 'LO QUE TIENE MUCHA AZÚCAR, DE VEZ EN CUANDO.', 'aplicar'),
 mc('[[comparar]] ¿CUÁL PLATO ES MÁS SALUDABLE?', ['🥗🍚🍗 VERDURAS, ARROZ Y POLLO', '🍟🌭 PAPAS FRITAS Y PANCHO'], '🥗🍚🍗 VERDURAS, ARROZ Y POLLO', 'TIENE UN POCO DE CADA GRUPO.', 'analizar'),
 mc('[[problema]] EL PLATO DE NINA TIENE ARROZ Y POLLO. ¿QUÉ LE FALTA?', ['VERDURAS', 'FIDEOS', 'GASEOSA'], 'VERDURAS', 'VAN EN LA MITAD DEL PLATO.', 'analizar'),
 tap('[[error]] LEO HABLÓ DEL PLATO. TOCÁ EL ERROR.', ['LA MITAD SON VERDURAS', 'LA GASEOSA ES LA MEJOR BEBIDA', 'UN CUARTO ES CARNE O HUEVO'], 1, 'LO MEJOR ES EL AGUA.')]
A['4'] = [match('[[memorama]] UNÍ CADA SELLO CON LO QUE AVISA.', ['EXCESO EN AZÚCARES', 'EXCESO EN SODIO', 'EXCESO EN GRASAS'], ['MUCHA AZÚCAR', 'MUCHA SAL', 'MUCHA GRASA'], 'EL SODIO ES SAL.', 'recordar'),
 mc('[[problema]] UN JUGO DICE: AGUA, AZÚCAR, NARANJA. ¿QUÉ TIENE MÁS?', ['AGUA', 'AZÚCAR', 'NARANJA'], 'AGUA', 'EL PRIMERO ES EL QUE MÁS HAY.', 'analizar'),
 mc('[[comparar]] ¿CUÁL CONVIENE PARA TODOS LOS DÍAS?', ['🥛 LECHE SIN SELLOS', '🍪 GALLETITAS CON 3 SELLOS', '🥤 GASEOSA CON 2 SELLOS'], '🥛 LECHE SIN SELLOS', 'MENOS SELLOS, MEJOR.', 'aplicar'),
 fb('LEO DICE QUE MUCHOS SELLOS ES MÁS SANO. ¡NO! CADA SELLO AVISA QUE TIENE ALGO DE ___ .', [['MÁS', 'MAS', 'más', 'mas']], 'MÁS SELLOS, MENOS SEGUIDO.', 'error')]
cru = crucigrama([('VEGETAL', 'VIENE DE LAS PLANTAS'), ('LACTEOS', 'LECHE, YOGUR Y QUESO'), ('AGUA', 'LA MEJOR BEBIDA'), ('SELLO', 'OCTÓGONO NEGRO DEL PAQUETE')], 'COMPLETÁ EL CRUCIGRAMA CON LAS PISTAS.', e='VEGETAL, LÁCTEOS, AGUA Y SELLO.', n='recordar')
A['5'] = [mc('[[escape]] ¿QUÉ VA EN LA MITAD DEL PLATO?', ['VERDURAS Y FRUTAS', 'CARNE', 'GOLOSINAS'], 'VERDURAS Y FRUTAS', 'LA PARTE MÁS GRANDE.', 'recordar'),
 cru,
 {'t': 'short_answer', 'p': '[[armar:HUEVO:🥚]] LO PONE LA GALLINA Y ES DE ORIGEN ANIMAL. ES EL… ARMÁ LA PALABRA.', 'o': {}, 'r': {'acepta': acepta('HUEVO', 'EL HUEVO')}, 'e': 'VA EN CARNES Y HUEVOS.', 'n': 'aplicar'},
 mc('UN CEREAL DICE: AZÚCAR, MAÍZ, SAL. ¿CONVIENE TODOS LOS DÍAS?', ['NO, TIENE MÁS AZÚCAR', 'SÍ, ES MUY SANO', 'SÍ, NO TIENE NADA'], 'NO, TIENE MÁS AZÚCAR', 'EL PRIMERO ES EL QUE MÁS HAY.', 'analizar')]
M['act'] = A
M['examen'] = [
 [1, mc('¿DE QUÉ ORIGEN ES LA SAL?', ['MINERAL', 'ANIMAL', 'VEGETAL'], 'MINERAL', 'NO VIENE DE UN SER VIVO.', 'recordar')],
 [1, clas('¿VEGETAL O ANIMAL?', {'LECHUGA': 'VEGETAL', 'PAN': 'VEGETAL', 'LECHE': 'ANIMAL', 'HUEVO': 'ANIMAL'}, ['VEGETAL', 'ANIMAL'], 'PLANTAS O ANIMALES.', 'aplicar')],
 [1, mc('LEO DICE QUE TODOS LOS ALIMENTOS VIENEN DE LAS PLANTAS. ¿TIENE RAZÓN?', ['NO, HAY DE ORIGEN ANIMAL Y MINERAL', 'SÍ, TODOS', 'NO, TODOS SON ANIMALES'], 'NO, HAY DE ORIGEN ANIMAL Y MINERAL', 'LA LECHE Y LA SAL.', 'error')],
 [2, match('UNÍ CADA GRUPO CON LO QUE NOS DA.', ['CEREALES', 'LÁCTEOS', 'CARNES Y HUEVOS'], ['ENERGÍA', 'HUESOS FUERTES', 'CRECER'], 'CADA GRUPO AYUDA DISTINTO.', 'recordar')],
 [2, mc('EL YOGUR, ¿EN QUÉ GRUPO VA?', ['LÁCTEOS', 'CEREALES', 'DULCES'], 'LÁCTEOS', 'SE HACE CON LECHE.', 'aplicar')],
 [2, mc('LEO DICE QUE LOS DULCES SON PARA TODOS LOS DÍAS. ¿TIENE RAZÓN?', ['NO, DE VEZ EN CUANDO', 'SÍ, TODOS LOS DÍAS', 'NO, NUNCA SE COMEN'], 'NO, DE VEZ EN CUANDO', 'TIENEN MUCHA AZÚCAR.', 'error')],
 [3, orden('ORDENÁ DE LA PARTE MÁS GRANDE A LA MÁS CHICA DEL PLATO.', ['ARROZ (UN CUARTO)', 'VERDURAS (LA MITAD)'], ['VERDURAS (LA MITAD)', 'ARROZ (UN CUARTO)'], 'LA MITAD ES MÁS QUE UN CUARTO.', 'aplicar')],
 [3, mc('¿QUÉ ES MEJOR TOMAR CON LA COMIDA?', ['AGUA', 'GASEOSA', 'JUGO EN POLVO'], 'AGUA', 'NO TIENE AZÚCAR.', 'recordar')],
 [3, fb('LA TORTA ES PARA COMER DE VEZ EN ___ .', [['CUANDO', 'cuando', 'Cuando']], 'TIENE MUCHA AZÚCAR.', 'recordar')],
 [4, mc('¿QUÉ AVISA EL SELLO EXCESO EN AZÚCARES?', ['QUE TIENE MUCHA AZÚCAR', 'QUE NO TIENE AZÚCAR', 'QUE ES UNA FRUTA'], 'QUE TIENE MUCHA AZÚCAR', 'AZÚCAR DE MÁS.', 'recordar')],
 [4, mc('UN PAN DICE: HARINA, AGUA, SAL. ¿QUÉ TIENE MÁS?', ['HARINA', 'SAL', 'AGUA'], 'HARINA', 'EL PRIMERO ES EL QUE MÁS HAY.', 'aplicar')],
 [4, mc('¿CUÁL CONVIENE MÁS SEGUIDO?', ['UNA MANZANA SIN SELLOS', 'PAPAS DE PAQUETE CON 3 SELLOS', 'UNA GASEOSA CON 2 SELLOS'], 'UNA MANZANA SIN SELLOS', 'MENOS SELLOS, MEJOR.', 'analizar')],
 [4, mc('LEO DICE QUE MUCHOS SELLOS ES MÁS SANO. ¿TIENE RAZÓN?', ['NO, TIENE COSAS DE MÁS', 'SÍ, ES MÁS SANO', 'NO, NO TIENE INGREDIENTES'], 'NO, TIENE COSAS DE MÁS', 'CADA SELLO AVISA ALGO DE MÁS.', 'error')]]
M['actualizar_preguntas'] = True
json.dump(M, open(R, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
