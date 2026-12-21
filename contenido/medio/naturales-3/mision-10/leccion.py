# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 · Misión 10: lección interactiva, carpeta de 4, actividades (4 por nivel) y examen de 13.
Corre DESPUÉS de mision.py (que arma el borrador): python3 mision.py && python3 leccion.py"""
import json, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', '..', '..', 'tools'))
from juegos_actividad import crucigrama
R = os.path.join(AQUI, 'mision-10.json')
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
 T('LA CUCHARA EN LA SOPA', 'SI DEJAMOS UNA CUCHARA EN LA SOPA, A VECES EL MANGO TERMINA CALIENTE. DEPENDE DE QUÉ ESTÁ HECHA.', ['METAL: SE CALIENTA TODA.', 'MADERA: SIGUE FRESCA.', 'PLÁSTICO: SIGUE FRESCA.'], {'motor': 'conduce_cuchara', 'p': {}}, {'motor': 'conduce_cuchara_x', 'p': {}}),
 T('BUENOS Y MALOS', 'ALGUNOS MATERIALES DEJAN QUE EL CALOR LOS RECORRA ENSEGUIDA; OTROS LO DEJAN CASI QUIETO.', ['HIERRO, ACERO, ALUMINIO: RÁPIDO.', 'MADERA Y TELA: LENTO.', 'LANA Y PLÁSTICO: LENTO.'], {'motor': 'conductor_lista', 'p': {}}, {'motor': 'conductor_lista_x', 'p': {}})],
 'recuerda': [rec('CONDUCTOR DEL CALOR', 'ES EL MATERIAL QUE DEJA PASAR EL CALOR RÁPIDO.', 'LA CUCHARA DE METAL 🥄.'), rec('METALES', 'SON MATERIALES COMO EL HIERRO: EL CALOR LOS RECORRE MUY RÁPIDO.', 'LA OLLA Y LA SARTÉN 🍳.'), rec('MAL CONDUCTOR', 'ES EL MATERIAL POR EL QUE EL CALOR CASI NO PASA.', 'LA CUCHARA DE MADERA 🪵.')]}
L['2'] = {'temas': [
 T('¿POR QUÉ NO ME QUEMO?', 'LA OLLA ES DE METAL, PERO EL MANGO NO: ESTÁ HECHO PARA QUE PODAMOS AGARRARLA.', ['MANGO DE MADERA.', 'MANGO DE PLÁSTICO.', 'AGARRADERA DE TELA GRUESA.'], {'motor': 'aislante_mango', 'p': {}}, {'motor': 'aislante_mango_x', 'p': {}}),
 T('EL HIELO ABRIGADO', 'LO QUE FRENA EL CALOR TAMBIÉN AYUDA A QUE LAS COSAS FRÍAS SIGAN FRÍAS MÁS TIEMPO.', ['HIELO SUELTO: DURA POCO.', 'HIELO EN LANA: DURA MUCHO.', 'HELADO EN TELGOPOR: NO SE DERRITE.'], {'motor': 'hielo_envuelto', 'p': {}}, {'motor': 'hielo_envuelto_x', 'p': {}})],
 'recuerda': [rec('AISLANTE', 'ES EL MATERIAL QUE NO DEJA PASAR EL CALOR.', 'EL MANGO DE PLÁSTICO 🍴.'), rec('TELGOPOR', 'ES UN AISLANTE LIVIANO PARA CONSERVAR LO FRÍO.', 'LA CAJA DEL HELADO 📦.'), rec('LANA', 'ES UN AISLANTE QUE SIRVE PARA EL CALOR Y PARA EL FRÍO.', 'EL HIELO EN LA BUFANDA 🧶.')]}
L['3'] = {'temas': [
 T('MI ABRIGO', 'EN INVIERNO NOS PONEMOS CAMPERA. PERO, ¿DE DÓNDE SALE EL CALOR QUE SENTIMOS?', ['DE NUESTRO CUERPO.', 'LA ROPA NO LO DEJA ESCAPAR.', 'LA CAMPERA SOLA ESTÁ FRÍA.'], {'motor': 'abrigo_guarda', 'p': {}}, {'motor': 'abrigo_guarda_x', 'p': {}}),
 T('FRESQUITOS', 'EN VERANO HACEMOS LO CONTRARIO: BUSCAMOS QUE EL CALOR SE VAYA DEL CUERPO.', ['ROPA LIVIANA.', 'SOMBRA Y AGUA.', 'SOPLAR LO QUE QUEMA.'], {'motor': 'enfriar_formas', 'p': {}}, {'motor': 'enfriar_formas_x', 'p': {}})],
 'recuerda': [rec('CALOR DEL CUERPO', 'NUESTRO CUERPO FABRICA SU PROPIO CALOR.', 'POR ESO ESTAMOS TIBIOS 🧍.'), rec('ABRIGO', 'ES ROPA AISLANTE QUE GUARDA EL CALOR DEL CUERPO.', 'LA CAMPERA Y LA BUFANDA 🧥.'), rec('REFRESCARSE', 'ES AYUDAR A QUE EL CALOR SE VAYA DEL CUERPO.', 'QUEDARSE A LA SOMBRA 🌳.')]}
L['4'] = {'temas': [
 T('¿DE QUÉ LA HAGO?', 'PARA ELEGIR UN MATERIAL, PRIMERO HAY QUE PENSAR PARA QUÉ VA A SERVIR EL OBJETO.', ['¿ME QUEMA LA MANO?', '¿AGUANTA LO CALIENTE?', '¿SE ROMPE FÁCIL?'], {'motor': 'taza_material', 'p': {}}, {'motor': 'taza_material_x', 'p': {}}),
 T('MI DISEÑO', 'LOS INVENTORES NO HACEN LAS COSAS DE UNA. SIGUEN UNOS PASOS Y PRUEBAN SI FUNCIONA.', ['PIENSO Y ELIJO.', 'ARMO.', 'PRUEBO.'], {'motor': 'taza_diseno', 'p': {}}, {'motor': 'taza_diseno_x', 'p': {}})],
 'recuerda': [rec('CERÁMICA', 'ES BARRO COCIDO: AISLANTE Y RESISTENTE AL CALOR.', 'LA TAZA DEL DESAYUNO 🍵.'), rec('ELEGIR MATERIAL', 'ES BUSCAR EL QUE MEJOR SIRVE PARA ESE USO.', 'METAL PARA LA OLLA, MADERA PARA EL MANGO 🍳.'), rec('PROBAR', 'ES COMPROBAR SI EL OBJETO FUNCIONA ANTES DE USARLO.', 'AGUA TIBIA EN LA TAZA 🧪.')]}
for k in L: M['niveles'][k]['leccion'] = L[k]
CAR = {
 '1': [('TARJETA 1: UNA CUCHARA DE METAL, ¿ES BUENA O MALA CONDUCTORA?', 'aplicar', 'BUENA.', acepta('BUENA', 'BUENA CONDUCTORA', 'ES BUENA')),
       ('TARJETA 2: UNA TABLA DE MADERA, ¿ES BUENA O MALA CONDUCTORA?', 'aplicar', 'MALA.', acepta('MALA', 'MALA CONDUCTORA', 'ES MALA')),
       ('¿POR QUÉ LAS OLLAS SE HACEN DE METAL?', 'analizar', 'PORQUE CONDUCE EL CALOR Y COCINA.', ['MI RESPUESTA']),
       ('LEO DICE QUE TODOS LOS MATERIALES CONDUCEN IGUAL EL CALOR. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: EL METAL CONDUCE MEJOR.', ['NO', 'no', 'No'])],
 '2': [('TARJETA 1: PARA EL MANGO DE UNA OLLA, ¿METAL O MADERA?', 'aplicar', 'MADERA.', acepta('MADERA', 'DE MADERA')),
       ('TARJETA 2: PARA LLEVAR HELADO, ¿CAJA DE TELGOPOR O DE METAL?', 'aplicar', 'TELGOPOR.', acepta('TELGOPOR', 'DE TELGOPOR', 'CAJA DE TELGOPOR')),
       ('NOMBRÁ DOS AISLANTES QUE HAY EN TU CASA.', 'analizar', 'POR EJEMPLO: MANGO DE PLÁSTICO Y FRAZADA.', ['MI RESPUESTA']),
       ('LEO DICE QUE LA LANA SOLO SIRVE PARA EL CALOR. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: TAMBIÉN CONSERVA EL FRÍO.', ['NO', 'no', 'No'])],
 '3': [('TARJETA 1: HACE MUCHO FRÍO: ¿CAMPERA O REMERA?', 'aplicar', 'CAMPERA.', acepta('CAMPERA', 'LA CAMPERA', 'UNA CAMPERA')),
       ('TARJETA 2: LA SOPA QUEMA: ¿QUÉ HACÉS?', 'aplicar', 'LA SOPLO.', acepta('SOPLAR', 'LA SOPLO', 'SOPLARLA', 'ESPERAR')),
       ('TOCÁ UNA CAMPERA GUARDADA. ¿ESTÁ CALIENTE O FRÍA? ¿POR QUÉ?', 'analizar', 'FRÍA: NO FABRICA CALOR.', ['MI RESPUESTA']),
       ('LEO DICE QUE LA CAMPERA FABRICA CALOR. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: GUARDA EL CALOR DEL CUERPO.', ['NO', 'no', 'No'])],
 '4': [('TARJETA 1: PARA UNA TAZA DE TÉ CALIENTE, ¿QUÉ MATERIAL ELEGÍS?', 'aplicar', 'CERÁMICA.', acepta('CERÁMICA', 'CERAMICA', 'DE CERÁMICA', 'DE CERAMICA')),
       ('TARJETA 2: PARA UNA OLLA QUE HIERVE AGUA, ¿QUÉ MATERIAL ELEGÍS?', 'aplicar', 'METAL.', acepta('METAL', 'DE METAL')),
       ('DIBUJÁ TU TAZA Y ESCRIBÍ DE QUÉ MATERIAL ES.', 'analizar', 'TU DISEÑO.', ['MI DISEÑO']),
       ('LEO QUIERE TOMAR TÉ EN UNA TAZA DE METAL FINO. ¿ES BUENA IDEA? ESCRIBÍ SÍ O NO.', 'error', 'NO: EL METAL QUEMA.', ['NO', 'no', 'No'])]}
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
A['1'] = [clas('[[esquema]] ¿BUEN O MAL CONDUCTOR?', {'🍳 SARTÉN DE HIERRO': 'BUEN CONDUCTOR', '🪙 MONEDA': 'BUEN CONDUCTOR', '🪵 TABLA DE MADERA': 'MAL CONDUCTOR', '🧶 OVILLO DE LANA': 'MAL CONDUCTOR'}, ['BUEN CONDUCTOR', 'MAL CONDUCTOR'], 'LOS METALES CONDUCEN BIEN.', 'aplicar'),
 mc('[[problema]] NINA DEJA UNA CUCHARA DE ACERO EN EL TÉ. ¿QUÉ PASA CON EL MANGO?', ['SE CALIENTA', 'SE ENFRÍA', 'NO CAMBIA'], 'SE CALIENTA', 'EL ACERO ES METAL: CONDUCE.', 'analizar'),
 fb('LOS METALES SON BUENOS ___ DEL CALOR.', [['CONDUCTORES', 'conductores', 'Conductores']], 'EL CALOR PASA RÁPIDO.', 'recordar'),
 tap('[[error]] LEO HABLÓ DEL CALOR. TOCÁ EL ERROR.', ['EL METAL CONDUCE EL CALOR', 'TODOS LOS MATERIALES CONDUCEN IGUAL', 'LA MADERA CONDUCE MAL'], 1, 'EL METAL CONDUCE MEJOR.')]
A['2'] = [match('[[memorama]] UNÍ CADA OBJETO CON SU MATERIAL AISLANTE.', ['🍲 MANGO DE OLLA', '🍦 CAJA DE HELADO', '🧤 AGARRADERA'], ['PLÁSTICO', 'TELGOPOR', 'TELA GRUESA'], 'TODOS FRENAN EL CALOR.', 'aplicar'),
 mc('[[comparar]] TRES HIELOS: SUELTO, EN ALUMINIO Y EN LANA. ¿CUÁL DURA MÁS?', ['EN LANA', 'EN ALUMINIO', 'SUELTO'], 'EN LANA', 'LA LANA ES AISLANTE.', 'analizar'),
 ms('¿CUÁLES SON AISLANTES? ELEGÍ TODOS.', ['🪵 MADERA', '📦 TELGOPOR', '🔩 HIERRO', '🪙 COBRE'], ['🪵 MADERA', '📦 TELGOPOR'], 'EL HIERRO Y EL COBRE SON METALES.', 'aplicar'),
 tap('[[error]] LEO HABLÓ DE LOS AISLANTES. TOCÁ EL ERROR.', ['EL TELGOPOR ES AISLANTE', 'LA LANA SOLO SIRVE PARA EL CALOR', 'EL MANGO DE PLÁSTICO NO QUEMA'], 1, 'TAMBIÉN CONSERVA EL FRÍO.')]
A['3'] = [clas('[[esquema]] ¿PARA ABRIGARNOS O PARA REFRESCARNOS?', {'🧥 CAMPERA': 'ABRIGARNOS', '🧣 BUFANDA': 'ABRIGARNOS', '🌳 SOMBRA': 'REFRESCARNOS', '👕 ROPA LIVIANA': 'REFRESCARNOS'}, ['ABRIGARNOS', 'REFRESCARNOS'], 'CON FRÍO GUARDAMOS EL CALOR.', 'aplicar'),
 mc('[[problema]] LA CAMPERA ESTUVO TODA LA NOCHE EN LA SILLA. ¿CÓMO ESTÁ?', ['FRÍA', 'CALIENTE', 'TIBIA COMO EL CUERPO'], 'FRÍA', 'SOLA NO FABRICA CALOR.', 'analizar'),
 mc('LA SOPA QUEMA. ¿QUÉ HACÉS?', ['LA SOPLO', 'LE PONGO UNA TAPA', 'LA ENVUELVO EN LANA'], 'LA SOPLO', 'ASÍ EL CALOR SE VA MÁS RÁPIDO.', 'aplicar'),
 tap('[[error]] LEO HABLÓ DEL ABRIGO. TOCÁ EL ERROR.', ['EL CUERPO HACE SU CALOR', 'LA CAMPERA FABRICA CALOR', 'CON CALOR, ROPA LIVIANA'], 1, 'GUARDA EL CALOR DEL CUERPO.')]
A['4'] = [orden('[[etapas]] ORDENÁ CÓMO DISEÑA NINA SU TAZA.', ['🧪 LA PRUEBO', '❓ PIENSO QUÉ NECESITA', '✋ LE PONGO MANIJA', '🧱 ELIJO EL MATERIAL'], ['❓ PIENSO QUÉ NECESITA', '🧱 ELIJO EL MATERIAL', '✋ LE PONGO MANIJA', '🧪 LA PRUEBO'], 'PRIMERO SE PIENSA.', 'aplicar'),
 mc('[[comparar]] PARA CHOCOLATE CALIENTE, ¿QUÉ TAZA ES MEJOR?', ['DE CERÁMICA', 'DE METAL FINO', 'DE PAPEL'], 'DE CERÁMICA', 'NO QUEMA Y AGUANTA.', 'analizar'),
 mc('PARA UNA OLLA QUE HIERVE AGUA, ¿QUÉ MATERIAL?', ['METAL', 'TELGOPOR', 'PAPEL'], 'METAL', 'AHÍ QUEREMOS QUE PASE EL CALOR.', 'aplicar'),
 fb('LEO QUIERE TÉ EN TAZA DE METAL FINO. ¡NO! EL METAL CONDUCE EL CALOR Y ___ LA MANO.', [['QUEMA', 'quema', 'Quema']], 'MEJOR CERÁMICA.', 'error')]
cru = crucigrama([('METAL', 'BUEN CONDUCTOR'), ('AISLANTE', 'NO DEJA PASAR EL CALOR'), ('LANA', 'ABRIGA Y CONSERVA EL FRIO'), ('TAZA', 'LA DE NINA ES DE CERÁMICA')], 'COMPLETÁ EL CRUCIGRAMA CON LAS PISTAS.', e='METAL, AISLANTE, LANA Y TAZA.', n='recordar')
A['5'] = [mc('[[escape]] ¿QUÉ CUCHARA SE CALIENTA EN LA SOPA?', ['LA DE METAL', 'LA DE MADERA', 'LA DE PLÁSTICO'], 'LA DE METAL', 'CONDUCE EL CALOR.', 'recordar'),
 cru,
 {'t': 'short_answer', 'p': '[[armar:MANGO:🍳]] PARTE DE LA SARTÉN QUE SE HACE DE MADERA PARA NO QUEMARSE. ES EL… ARMÁ LA PALABRA.', 'o': {}, 'r': {'acepta': acepta('MANGO', 'EL MANGO')}, 'e': 'LA MADERA ES AISLANTE.', 'n': 'aplicar'},
 mc('PARA UNA CONSERVADORA DE PLAYA, ¿QUÉ MATERIAL?', ['TELGOPOR', 'METAL', 'PAPEL'], 'TELGOPOR', 'ES AISLANTE: CONSERVA LO FRÍO.', 'analizar')]
M['act'] = A
M['examen'] = [
 [1, mc('¿QUÉ ES UN BUEN CONDUCTOR DEL CALOR?', ['DEJA PASAR EL CALOR RÁPIDO', 'NO DEJA PASAR EL CALOR', 'ESTÁ SIEMPRE FRÍO'], 'DEJA PASAR EL CALOR RÁPIDO', 'COMO EL METAL.', 'recordar')],
 [1, clas('¿BUEN O MAL CONDUCTOR?', {'OLLA DE METAL': 'BUENO', 'CUCHARA DE ACERO': 'BUENO', 'TABLA DE MADERA': 'MALO', 'MUÑECO DE TELA': 'MALO'}, ['BUENO', 'MALO'], 'LOS METALES CONDUCEN BIEN.', 'aplicar')],
 [1, mc('LEO DICE QUE TODOS LOS MATERIALES CONDUCEN IGUAL EL CALOR. ¿TIENE RAZÓN?', ['NO, EL METAL CONDUCE MEJOR', 'SÍ, TODOS IGUAL', 'NO, NINGUNO CONDUCE'], 'NO, EL METAL CONDUCE MEJOR', 'LA MADERA CONDUCE MAL.', 'error')],
 [2, mc('¿POR QUÉ EL MANGO DE LA OLLA ES DE PLÁSTICO?', ['PORQUE ES AISLANTE', 'PORQUE ES METAL', 'PORQUE ES MÁS LINDO'], 'PORQUE ES AISLANTE', 'NO DEJA PASAR EL CALOR.', 'aplicar')],
 [2, match('UNÍ CADA OBJETO CON SU MATERIAL.', ['CAJA DE HELADO', 'AGARRADERA', 'MANGO DE SARTÉN'], ['TELGOPOR', 'TELA GRUESA', 'MADERA'], 'TODOS SON AISLANTES.', 'aplicar')],
 [2, mc('LEO DICE QUE LA LANA SOLO SIRVE PARA EL CALOR. ¿TIENE RAZÓN?', ['NO, TAMBIÉN CONSERVA EL FRÍO', 'SÍ, SOLO EL CALOR', 'NO, NO SIRVE PARA NADA'], 'NO, TAMBIÉN CONSERVA EL FRÍO', 'EL HIELO EN LANA DURA MÁS.', 'error')],
 [3, mc('¿DE DÓNDE SALE EL CALOR QUE SENTIMOS CON CAMPERA?', ['DE NUESTRO CUERPO', 'DE LA CAMPERA', 'DEL AIRE FRÍO'], 'DE NUESTRO CUERPO', 'LA CAMPERA LO GUARDA.', 'analizar')],
 [3, clas('¿PARA EL FRÍO O PARA EL CALOR?', {'BUFANDA': 'FRÍO', 'FRAZADA': 'FRÍO', 'SOMBRA': 'CALOR', 'AGUA FRESCA': 'CALOR'}, ['FRÍO', 'CALOR'], 'ABRIGARSE O REFRESCARSE.', 'aplicar')],
 [3, fb('LA CAMPERA NO DA CALOR: LO ___ .', [['GUARDA', 'guarda', 'Guarda']], 'ES AISLANTE.', 'recordar')],
 [4, mc('¿QUÉ MATERIAL ES MEJOR PARA UNA TAZA CALIENTE?', ['CERÁMICA', 'METAL FINO', 'PAPEL'], 'CERÁMICA', 'AISLA Y AGUANTA.', 'recordar')],
 [4, orden('ORDENÁ LOS PASOS PARA DISEÑAR UN OBJETO.', ['PRUEBO', 'PIENSO QUÉ NECESITA', 'ELIJO EL MATERIAL'], ['PIENSO QUÉ NECESITA', 'ELIJO EL MATERIAL', 'PRUEBO'], 'PRIMERO SE PIENSA.', 'aplicar')],
 [4, mc('PARA UNA OLLA QUE HIERVE AGUA, ¿QUÉ MATERIAL CONVIENE?', ['METAL', 'TELGOPOR', 'LANA'], 'METAL', 'ACÁ QUEREMOS QUE PASE EL CALOR.', 'analizar')],
 [4, mc('LEO QUIERE TÉ EN UNA TAZA DE METAL FINO. ¿ES BUENA IDEA?', ['NO, SE QUEMA LA MANO', 'SÍ, ES LA MEJOR', 'NO, EL TÉ SE CONGELA'], 'NO, SE QUEMA LA MANO', 'EL METAL CONDUCE EL CALOR.', 'error')]]
M['actualizar_preguntas'] = True
json.dump(M, open(R, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
