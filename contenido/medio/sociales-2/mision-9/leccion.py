# -*- coding: utf-8 -*-
"""Ciencias Sociales 2 · Misión 9: lección interactiva, carpeta de 4, actividades (4 por nivel) y examen de 13.
Corre DESPUÉS de mision.py (que arma el borrador): python3 mision.py && python3 leccion.py"""
import json, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', '..', '..', 'tools'))
from juegos_actividad import crucigrama
R = os.path.join(AQUI, 'mision-9.json')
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
 T('BIENES Y SERVICIOS', 'LOS BIENES SON COSAS QUE SE COMPRAN, COMO LA ROPA; LOS SERVICIOS NOS LOS DAN PARA VIVIR MEJOR, COMO EL AGUA.', ['EL PAN ES UN BIEN.', 'LA LUZ ES UN SERVICIO.', 'LOS DOS SON NECESARIOS.'], {'motor': 'bien_servicio', 'p': {}}, {'motor': 'bien_servicio_x', 'p': {}}),
 T('DOS BARRIOS DISTINTOS', 'LOS SERVICIOS NO LLEGAN IGUAL A TODOS LADOS: HAY BARRIOS CON CANILLAS Y OTROS QUE BUSCAN EL AGUA EN BALDES.', ['UN BARRIO TIENE LUZ EN LAS CALLES.', 'EL OTRO ESTÁ A OSCURAS.', 'LOS DOS MERECEN LO MISMO.'], {'motor': 'dos_barrios', 'p': {}}, {'motor': 'dos_barrios_x', 'p': {}})],
 'recuerda': [rec('BIEN', 'ES ALGO QUE SE COMPRA Y SE USA.', 'LA ROPA 👕 Y EL PAN 🍞.'), rec('SERVICIO', 'ES ALGO QUE NOS DAN PARA VIVIR MEJOR.', 'EL AGUA 🚰 Y EL COLECTIVO 🚌.'), rec('DESIGUAL', 'ES CUANDO NO TODOS TIENEN LO MISMO.', 'UN BARRIO SIN AGUA DE RED 🪣.')]}
L['2'] = {'temas': [
 T('UNA CASA SEGURA', 'UNA VIVIENDA DIGNA PROTEGE A LA FAMILIA: TIENE TECHO SIN GOTERAS, PAREDES FIRMES, AGUA, BAÑO Y LUZ.', ['ES UN DERECHO DE TODAS LAS FAMILIAS.', 'ALGUNAS TODAVÍA NO LA TIENEN.', 'NOS CUIDA DE LA LLUVIA Y DEL FRÍO.'], {'motor': 'vivienda_digna', 'p': {}}, {'motor': 'vivienda_digna_x', 'p': {}}),
 T('LA SALUD ES DE TODOS', 'CUANDO NOS ENFERMAMOS O NECESITAMOS UNA VACUNA, LA SALITA DEL BARRIO NOS ATIENDE, AUNQUE LA FAMILIA NO TENGA DINERO.', ['NOS DAN VACUNAS.', 'NOS HACEN CONTROLES.', 'NO IMPORTA SI HAY DINERO.'], {'motor': 'salud_derecho', 'p': {}}, {'motor': 'salud_derecho_x', 'p': {}})],
 'recuerda': [rec('VIVIENDA DIGNA', 'ES UNA CASA SEGURA CON AGUA, BAÑO Y LUZ.', 'UN TECHO SIN GOTERAS 🏠.'), rec('DERECHO', 'ES ALGO QUE TODAS LAS PERSONAS DEBEN TENER.', 'LA SALUD 🩺 Y LA VIVIENDA.'), rec('HOSPITAL PÚBLICO', 'NOS ATIENDE SIN PAGAR CUANDO ESTAMOS ENFERMOS.', 'LA SALITA DEL BARRIO 🏥.')]}
L['3'] = {'temas': [
 T('SER SOLIDARIOS', 'CUANDO ALGO FALTA EN EL BARRIO, LOS VECINOS SE ORGANIZAN PARA AYUDAR SIN PEDIR NADA A CAMBIO.', ['ARMAN UN COMEDOR.', 'JUNTAN ROPA EN UN ROPERO.', 'ARREGLAN UNA CASA ENTRE TODOS.'], {'motor': 'solidaridad_que', 'p': {}}, {'motor': 'solidaridad_que_x', 'p': {}}),
 T('JUNTOS SE PUEDE MÁS', 'SI AYUDA UNA PERSONA SOLA SE LOGRA POCO; SI AYUDA TODO EL BARRIO, SE LOGRA MUCHÍSIMO MÁS.', ['CADA UNO TRAE ALGO.', 'LOS CHICOS TAMBIÉN AYUDAN.', 'NADIE QUEDA AFUERA.'], {'motor': 'juntos_ayudar', 'p': {}}, {'motor': 'juntos_ayudar_x', 'p': {}})],
 'recuerda': [rec('SOLIDARIDAD', 'ES AYUDAR A OTROS SIN ESPERAR NADA A CAMBIO.', 'ARREGLAR EL TECHO DE UNA VECINA 🔨.'), rec('COMEDOR COMUNITARIO', 'ES DONDE LOS VECINOS COCINAN Y COMPARTEN.', 'UNA OLLA GRANDE PARA TODOS 🍲.'), rec('ROPERO SOLIDARIO', 'ES DONDE SE JUNTA ROPA PARA REGALAR.', 'ABRIGOS PARA EL INVIERNO 🧥.')]}
L['4'] = {'temas': [
 T('PASO A PASO', 'PARA MEJORAR EL BARRIO SE SIGUEN PASOS: VER EL PROBLEMA, PENSAR UNA IDEA, VOTARLA Y PEDIRLA CON UNA CARTA.', ['LA CARTA VA AL MUNICIPIO.', 'SE PIDE CON RESPETO.', 'ES TRABAJO DE TODOS.'], {'motor': 'propuesta_pasos', 'p': {}}, {'motor': 'propuesta_pasos_x', 'p': {}}),
 T('UNA IDEA PARA CADA PROBLEMA', 'UNA BUENA PROPUESTA TIENE QUE ARREGLAR EL PROBLEMA QUE ENCONTRAMOS, NO OTRA COSA.', ['PLAZA OSCURA: LUCES.', 'CALLE ROTA: ARREGLARLA.', 'ESQUINA PELIGROSA: SEMÁFORO.'], {'motor': 'problema_propuesta', 'p': {}}, {'motor': 'problema_propuesta_x', 'p': {}})],
 'recuerda': [rec('PROBLEMA', 'ES ALGO DEL BARRIO QUE ESTÁ MAL.', 'LA PLAZA A OSCURAS 🌑.'), rec('PROPUESTA', 'ES UNA IDEA PARA ARREGLAR UN PROBLEMA.', 'PONER LUCES EN LA PLAZA 💡.'), rec('MUNICIPIO', 'ES EL GOBIERNO DE LA CIUDAD O DEL PUEBLO.', 'LE MANDAMOS UNA CARTA ✉️.')]}
for k in L: M['niveles'][k]['leccion'] = L[k]
CAR = {
 '1': [('TARJETA: «EN EL BARRIO LAS FLORES, EL AGUA SALE DE LA CANILLA». ¿TIENE AGUA DE RED? ESCRIBÍ SÍ O NO.', 'aplicar', 'SÍ.', acepta('SÍ', 'SI')),
       ('TARJETA: «EN EL BARRIO EL MONTE BUSCAN EL AGUA CON BALDES». ¿TIENE AGUA DE RED? ESCRIBÍ SÍ O NO.', 'aplicar', 'NO.', ['NO', 'no', 'No']),
       ('¿QUÉ SERVICIOS LLEGAN A TU CASA? ESCRIBÍ DOS.', 'analizar', 'POR EJEMPLO: AGUA Y LUZ.', ['MI RESPUESTA']),
       ('LOLA DICE QUE TODAS LAS CASAS TIENEN LOS MISMOS SERVICIOS. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO. ES DESIGUAL.', ['NO', 'no', 'No'])],
 '2': [('TARJETA: «UNA CASA CON TECHO, PAREDES FIRMES, AGUA, BAÑO Y LUZ». ¿ES UNA VIVIENDA DIGNA? ESCRIBÍ SÍ O NO.', 'aplicar', 'SÍ.', acepta('SÍ', 'SI')),
       ('TARJETA: «UNA CASA SIN BAÑO Y CON GOTERAS EN EL TECHO». ¿ES UNA VIVIENDA DIGNA? ESCRIBÍ SÍ O NO.', 'aplicar', 'NO.', ['NO', 'no', 'No']),
       ('¿DÓNDE QUEDA LA SALITA O EL HOSPITAL MÁS CERCA DE TU CASA?', 'analizar', 'POR EJEMPLO: A TRES CUADRAS.', ['MI RESPUESTA']),
       ('LOLA DICE QUE EN EL HOSPITAL PÚBLICO HAY QUE PAGAR. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO. ES GRATIS.', ['NO', 'no', 'No'])],
 '3': [('PISTA: «LOS VECINOS COCINAN JUNTOS Y COMPARTEN LA COMIDA CON QUIEN LA NECESITA». ¿QUÉ ES?', 'aplicar', 'UN COMEDOR COMUNITARIO.', acepta('COMEDOR COMUNITARIO', 'UN COMEDOR COMUNITARIO', 'COMEDOR', 'UN COMEDOR', 'EL COMEDOR')),
       ('PISTA: «LOS VECINOS JUNTAN ROPA DE ABRIGO Y LA REGALAN». ¿QUÉ ES?', 'aplicar', 'UN ROPERO SOLIDARIO.', acepta('ROPERO SOLIDARIO', 'UN ROPERO SOLIDARIO', 'ROPERO', 'UN ROPERO', 'EL ROPERO')),
       ('PENSÁ UNA FORMA DE AYUDAR EN TU ESCUELA Y ESCRIBILA.', 'analizar', 'POR EJEMPLO: JUNTAR ÚTILES.', ['MI RESPUESTA']),
       ('LOLA DICE QUE AYUDAR ES SOLO PARA LOS ADULTOS. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO. LOS CHICOS TAMBIÉN AYUDAN.', ['NO', 'no', 'No'])],
 '4': [('PROBLEMA: «LA PLAZA ESTÁ A OSCURAS DE NOCHE». ¿QUÉ PROPUESTA SIRVE: PONER LUCES O SACAR LOS JUEGOS?', 'aplicar', 'PONER LUCES.', acepta('PONER LUCES', 'LUCES')),
       ('PASOS: ESCRIBIMOS UNA CARTA · VEMOS EL PROBLEMA · VOTAMOS LA PROPUESTA. ¿QUÉ VA PRIMERO?', 'aplicar', 'VEMOS EL PROBLEMA.', acepta('VEMOS EL PROBLEMA', 'EL PROBLEMA', 'VER EL PROBLEMA')),
       ('ESCRIBÍ UN PROBLEMA DE TU BARRIO Y UNA PROPUESTA PARA ARREGLARLO.', 'analizar', 'POR EJEMPLO: CALLE CON POZOS; ARREGLARLA.', ['MI RESPUESTA']),
       ('LOLA DICE QUE LOS CHICOS NO PUEDEN PROPONER NADA. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO. TAMBIÉN PUEDEN PROPONER.', ['NO', 'no', 'No'])]}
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
A['1'] = [clas('[[esquema]] ¿BIEN O SERVICIO?', {'👕 ROPA': 'BIEN', '🍞 PAN': 'BIEN', '🚰 AGUA DE LA CANILLA': 'SERVICIO', '🚌 COLECTIVO': 'SERVICIO'}, ['BIEN', 'SERVICIO'], 'LOS BIENES SE COMPRAN.', 'aplicar'),
 match('[[comparar]] UNÍ CADA BARRIO CON CÓMO CONSIGUE EL AGUA.', ['🏘️ LAS FLORES', '🏚️ EL MONTE'], ['DE LA CANILLA', 'CON BALDES'], 'NO TODOS TIENEN LO MISMO.', 'aplicar'),
 fb('CUANDO NO TODOS TIENEN LO MISMO, ES ___ .', [['DESIGUAL']], 'COMO LOS DOS BARRIOS.', 'recordar'),
 tap('[[error]] LOLA HABLÓ DE LOS BARRIOS. TOCÁ EL ERROR.', ['EN LAS FLORES HAY AGUA DE RED', 'TODAS LAS CASAS TIENEN LOS MISMOS SERVICIOS', 'EN EL MONTE BUSCAN AGUA CON BALDES'], 1, 'ES DESIGUAL.')]
A['2'] = [ms('¿QUÉ TIENE UNA VIVIENDA DIGNA? ELEGÍ TODOS.', ['🏠 TECHO SIN GOTERAS', '🚽 BAÑO', '🚰 AGUA', '🕳️ PAREDES CON AGUJEROS'], ['🏠 TECHO SIN GOTERAS', '🚽 BAÑO', '🚰 AGUA'], 'ES UNA CASA SEGURA.', 'aplicar'),
 clas('[[esquema]] ¿ES UNA VIVIENDA DIGNA?', {'🏠 TECHO, PAREDES, AGUA Y LUZ': 'SÍ', '🧱 PAREDES FIRMES Y BAÑO': 'SÍ', '🌧️ SE LLUEVE EL TECHO': 'NO', '🚱 NO TIENE AGUA': 'NO'}, ['SÍ', 'NO'], 'TODAS LAS FAMILIAS TIENEN DERECHO A UNA.', 'analizar'),
 mc('[[comparar]] ¿CUÁNTO SE PAGA EN EL HOSPITAL PÚBLICO?', ['NADA, ES GRATIS', 'MUCHO DINERO'], 'NADA, ES GRATIS', 'LA SALUD ES UN DERECHO.', 'recordar'),
 tap('[[error]] LOLA HABLÓ DE LA SALUD. TOCÁ EL ERROR.', ['LAS VACUNAS NOS CUIDAN', 'EN EL HOSPITAL PÚBLICO HAY QUE PAGAR', 'LA SALUD ES UN DERECHO'], 1, 'ES GRATIS.')]
A['3'] = [match('[[memorama]] UNÍ CADA PROBLEMA CON LA AYUDA.', ['🍲 FALTA COMIDA', '🧥 FALTAN ABRIGOS', '🔨 SE ROMPIÓ UN TECHO'], ['COMEDOR COMUNITARIO', 'ROPERO SOLIDARIO', 'ARREGLARLO ENTRE VECINOS'], 'ESO ES SER SOLIDARIO.', 'aplicar'),
 clas('¿SOLIDARIO O NO?', {'🍲 COCINO PARA EL COMEDOR': 'SOLIDARIO', '🧥 DONO UN ABRIGO': 'SOLIDARIO', '🙈 NO AYUDO AUNQUE PUEDO': 'NO SOLIDARIO', '💰 SOLO AYUDO SI ME PAGAN': 'NO SOLIDARIO'}, ['SOLIDARIO', 'NO SOLIDARIO'], 'SE AYUDA SIN ESPERAR NADA.', 'analizar'),
 orden('[[secuencia]] ORDENÁ CÓMO SE ARMÓ EL ROPERO.', ['🎁 REGALARON LOS ABRIGOS', '🥶 LLEGÓ EL FRÍO', '🧥 CADA VECINO TRAJO UN ABRIGO'], ['🥶 LLEGÓ EL FRÍO', '🧥 CADA VECINO TRAJO UN ABRIGO', '🎁 REGALARON LOS ABRIGOS'], 'JUNTOS SE PUEDE MÁS.', 'aplicar'),
 tap('[[error]] LOLA HABLÓ DE AYUDAR. TOCÁ EL ERROR.', ['LOS VECINOS ARMAN UN COMEDOR', 'AYUDAR ES SOLO PARA LOS ADULTOS', 'JUNTOS SE PUEDE MÁS'], 1, 'LOS CHICOS TAMBIÉN AYUDAN.')]
A['4'] = [orden('[[etapas]] ORDENÁ LOS PASOS PARA MEJORAR EL BARRIO.', ['✉️ ESCRIBIMOS UNA CARTA', '👀 VEMOS EL PROBLEMA', '🗳️ VOTAMOS LA PROPUESTA'], ['👀 VEMOS EL PROBLEMA', '🗳️ VOTAMOS LA PROPUESTA', '✉️ ESCRIBIMOS UNA CARTA'], 'PRIMERO EL PROBLEMA.', 'aplicar'),
 match('[[causas]] UNÍ CADA PROBLEMA CON SU PROPUESTA.', ['🌑 PLAZA A OSCURAS', '🕳️ CALLE CON POZOS', '⚠️ ESQUINA PELIGROSA'], ['PONER LUCES', 'ARREGLAR LA CALLE', 'PONER UN SEMÁFORO'], 'CADA IDEA ARREGLA SU PROBLEMA.', 'aplicar'),
 mc('¿A QUIÉN LE MANDAMOS LA CARTA CON LA PROPUESTA?', ['AL MUNICIPIO', 'AL KIOSCO', 'A UN AMIGO'], 'AL MUNICIPIO', 'ES EL GOBIERNO DE LA CIUDAD.', 'recordar'),
 mc('[[comparar]] ¿QUIÉNES PUEDEN PROPONER IDEAS PARA EL BARRIO?', ['TODOS, TAMBIÉN LOS CHICOS', 'SOLO LOS ADULTOS'], 'TODOS, TAMBIÉN LOS CHICOS', 'TU IDEA PUEDE MEJORAR EL BARRIO.', 'analizar')]
cru = crucigrama([('BIEN', 'ALGO QUE SE COMPRA'), ('SALUD', 'DERECHO A QUE NOS CUIDEN'), ('ROPERO', 'JUNTA ROPA PARA REGALAR'), ('CARTA', 'PARA PEDIR LA PROPUESTA')], 'COMPLETÁ EL CRUCIGRAMA CON LAS PISTAS.', e='BIEN, SALUD, ROPERO Y CARTA.', n='recordar')
A['5'] = [mc('[[escape]] ¿QUÉ ES EL AGUA DE LA CANILLA?', ['UN SERVICIO', 'UN JUGUETE', 'UNA CARTA'], 'UN SERVICIO', 'NOS LO DAN PARA VIVIR MEJOR.', 'recordar'),
 cru,
 {'t': 'short_answer', 'p': '[[armar:LUCES:💡]] SON LA PROPUESTA PARA LA PLAZA A OSCURAS. SON LAS… ARMÁ LA PALABRA.', 'o': {}, 'r': {'acepta': acepta('LUCES', 'LAS LUCES')}, 'e': 'ASÍ LA PLAZA QUEDA ILUMINADA.', 'n': 'aplicar'},
 mc('¿POR QUÉ ES IMPORTANTE QUE TODOS TENGAN AGUA Y LUZ?', ['PORQUE SON DERECHOS', 'PORQUE SON JUGUETES', 'PORQUE ES DIVERTIDO'], 'PORQUE SON DERECHOS', 'TODOS MERECEMOS VIVIR BIEN.', 'analizar')]
M['act'] = A
M['examen'] = [
 [1, mc('¿QUÉ ES UN SERVICIO?', ['ALGO PARA VIVIR MEJOR', 'UN JUGUETE NUEVO', 'UNA COMIDA RICA'], 'ALGO PARA VIVIR MEJOR', 'COMO EL AGUA Y LA LUZ.', 'recordar')],
 [1, match('UNÍ CADA COSA CON LO QUE ES.', ['ROPA', 'AGUA DE LA CANILLA', 'PAN'], ['BIEN', 'SERVICIO', 'BIEN TAMBIÉN'], 'LOS BIENES SE COMPRAN.', 'aplicar')],
 [1, mc('LOLA DICE QUE TODAS LAS CASAS TIENEN LOS MISMOS SERVICIOS. ¿TIENE RAZÓN?', ['NO, ES DESIGUAL', 'SÍ, TODAS IGUAL', 'NO, NADIE TIENE'], 'NO, ES DESIGUAL', 'ALGUNOS BARRIOS NO LOS TIENEN.', 'error')],
 [2, ms('¿QUÉ TIENE UNA VIVIENDA DIGNA? ELEGÍ TODOS.', ['TECHO SIN GOTERAS', 'AGUA', 'BAÑO', 'PAREDES ROTAS'], ['TECHO SIN GOTERAS', 'AGUA', 'BAÑO'], 'ES UNA CASA SEGURA.', 'aplicar')],
 [2, fb('COMPLETÁ: LA SALUD ES UN ___ DE TODAS LAS PERSONAS.', [['DERECHO']], 'NOS CURAN Y NOS CUIDAN.', 'recordar')],
 [2, mc('LOLA DICE QUE EN EL HOSPITAL PÚBLICO HAY QUE PAGAR. ¿QUÉ LE DECÍS?', ['QUE ES GRATIS', 'QUE TIENE RAZÓN', 'QUE ES CARÍSIMO'], 'QUE ES GRATIS', 'ES PARA TODOS.', 'error')],
 [3, mc('PISTA: «LOS VECINOS JUNTAN ROPA Y LA REGALAN». ¿QUÉ ES?', ['UN ROPERO SOLIDARIO', 'UN SEMÁFORO', 'UN HOSPITAL'], 'UN ROPERO SOLIDARIO', 'ES SER SOLIDARIO.', 'aplicar')],
 [3, orden('ORDENÁ CÓMO ARREGLARON EL TECHO.', ['LO ARREGLAN ENTRE TODOS', 'SE ROMPE EL TECHO', 'LLEGAN LOS VECINOS'], ['SE ROMPE EL TECHO', 'LLEGAN LOS VECINOS', 'LO ARREGLAN ENTRE TODOS'], 'JUNTOS SE PUEDE MÁS.', 'aplicar')],
 [3, mc('LOLA DICE QUE AYUDAR ES SOLO PARA ADULTOS. ¿TIENE RAZÓN?', ['NO, LOS CHICOS TAMBIÉN', 'SÍ, SOLO ADULTOS', 'NO, NADIE AYUDA'], 'NO, LOS CHICOS TAMBIÉN', 'TODOS PODEMOS SER SOLIDARIOS.', 'error')],
 [4, orden('ORDENÁ LOS PASOS PARA MEJORAR EL BARRIO.', ['ESCRIBIMOS UNA CARTA', 'VEMOS EL PROBLEMA', 'VOTAMOS LA PROPUESTA'], ['VEMOS EL PROBLEMA', 'VOTAMOS LA PROPUESTA', 'ESCRIBIMOS UNA CARTA'], 'PRIMERO EL PROBLEMA.', 'aplicar')],
 [4, mc('PROBLEMA: «LA CALLE TIENE POZOS». ¿QUÉ PROPUESTA SIRVE?', ['ARREGLAR LA CALLE', 'PINTAR LAS CASAS', 'PONER MÚSICA'], 'ARREGLAR LA CALLE', 'LA IDEA ARREGLA EL PROBLEMA.', 'analizar')],
 [4, mc('¿QUÉ ES EL MUNICIPIO?', ['EL GOBIERNO DE LA CIUDAD', 'UN NEGOCIO DE ROPA', 'UN JUEGO DE LA PLAZA'], 'EL GOBIERNO DE LA CIUDAD', 'LE MANDAMOS LA CARTA.', 'recordar')],
 [4, mc('LOLA DICE QUE LOS CHICOS NO PUEDEN PROPONER NADA. ¿TIENE RAZÓN?', ['NO, TAMBIÉN PROPONEN', 'SÍ, NO PUEDEN', 'NO, SOLO GRITAN'], 'NO, TAMBIÉN PROPONEN', 'TU IDEA PUEDE MEJORAR EL BARRIO.', 'error')]]
M['actualizar_preguntas'] = True
json.dump(M, open(R, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
