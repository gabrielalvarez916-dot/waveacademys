# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 · Misión 3: lección interactiva, carpeta de 4, actividades (4 por nivel) y examen de 13.
Corre DESPUÉS de mision.py (que arma el borrador): python3 mision.py && python3 leccion.py"""
import json, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', '..', '..', 'tools'))
from juegos_actividad import crucigrama
R = os.path.join(AQUI, 'mision-3.json')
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
 T('LAS PARTES DEL PEZ', 'EL CUERPO DE LOS PECES ESTÁ HECHO PARA VIVIR SIEMPRE DENTRO DEL AGUA; CADA PARTE CUMPLE UNA TAREA.', ['LAS ESCAMAS PROTEGEN.', 'LAS ALETAS SIRVEN PARA NADAR.', 'LAS BRANQUIAS, PARA RESPIRAR.'], {'motor': 'pez_partes', 'p': {}}, {'motor': 'pez_partes_x', 'p': {}}),
 T('RESPIRAR BAJO EL AGUA', 'LOS PECES NO SALEN A TOMAR AIRE: SACAN EL OXÍGENO DEL AGUA QUE PASA POR SUS BRANQUIAS.', ['EL AGUA ENTRA POR LA BOCA.', 'PASA POR LAS BRANQUIAS.', 'SALE POR LOS COSTADOS.'], {'motor': 'branquias_agua', 'p': {}}, {'motor': 'branquias_agua_x', 'p': {}})],
 'recuerda': [rec('PECES', 'SON VERTEBRADOS QUE VIVEN SIEMPRE EN EL AGUA.', 'LA MOJARRA Y EL TIBURÓN 🐟.'), rec('ESCAMAS', 'SON PLAQUITAS QUE CUBREN Y PROTEGEN LA PIEL DEL PEZ.', 'BRILLAN CON EL SOL 🔷.'), rec('BRANQUIAS', 'SON LAS PARTES QUE SACAN EL OXÍGENO DEL AGUA.', 'ESTÁN A LOS COSTADOS DE LA CABEZA 🫧.')]}
L['2'] = {'temas': [
 T('LA RANA CAMBIA', 'MIENTRAS CRECE, LA RANA CAMBIA TANTO SU CUERPO QUE DE CRÍA PARECE OTRO ANIMAL.', ['NACE DE UN HUEVO.', 'PRIMERO ES RENACUAJO.', 'DESPUÉS LE SALEN PATAS.'], {'motor': 'metamorfosis_rana', 'p': {}}, {'motor': 'metamorfosis_rana_x', 'p': {}}),
 T('DOBLE VIDA', 'LOS ANFIBIOS PASAN UNA PARTE DE SU VIDA EN EL AGUA Y OTRA TAMBIÉN EN LA TIERRA.', ['EL RENACUAJO USA BRANQUIAS.', 'EL ADULTO USA PULMONES.', 'SU PIEL ES HÚMEDA.'], {'motor': 'doble_vida', 'p': {}}, {'motor': 'doble_vida_x', 'p': {}})],
 'recuerda': [rec('ANFIBIOS', 'SON VERTEBRADOS QUE VIVEN EN EL AGUA Y EN LA TIERRA.', 'LA RANA Y EL SAPO 🐸.'), rec('RENACUAJO', 'ES LA CRÍA DE LA RANA: TIENE COLA Y VIVE EN EL AGUA.', 'NADA EN LA LAGUNA 〰️.'), rec('METAMORFOSIS', 'ES EL GRAN CAMBIO DEL CUERPO MIENTRAS CRECE.', 'DE RENACUAJO A RANA 🔄.')]}
L['3'] = {'temas': [
 T('PIEL CON ESCAMAS', 'LOS REPTILES TIENEN LA PIEL SECA Y DURA, CUBIERTA DE ESCAMAS, Y RESPIRAN AIRE CON PULMONES.', ['EL LAGARTO CAMINA.', 'LA SERPIENTE SE ARRASTRA.', 'LA TORTUGA TIENE CAPARAZÓN.'], {'motor': 'reptil_piel', 'p': {}}, {'motor': 'reptil_piel_x', 'p': {}}),
 T('SOL, SOMBRA Y HUEVOS', 'EL CUERPO DE UN REPTIL SE ENFRÍA O SE CALIENTA SEGÚN EL LUGAR, ASÍ QUE BUSCA EL SOL O LA SOMBRA.', ['CON FRÍO, SE MUEVE LENTO.', 'AL SOL, SE CALIENTA.', 'PONE HUEVOS CON CÁSCARA.'], {'motor': 'reptil_sol', 'p': {}}, {'motor': 'reptil_sol_x', 'p': {}})],
 'recuerda': [rec('REPTILES', 'SON VERTEBRADOS DE PIEL SECA CUBIERTA DE ESCAMAS.', 'EL LAGARTO Y LA SERPIENTE 🦎.'), rec('CAPARAZÓN', 'ES LA CUBIERTA DURA QUE PROTEGE A LA TORTUGA.', 'SE ESCONDE ADENTRO 🐢.'), rec('TOMAR SOL', 'LOS REPTILES SE PONEN AL SOL PARA CALENTAR SU CUERPO.', 'EL LAGARTO SOBRE UNA PIEDRA ☀️.')]}
L['4'] = {'temas': [
 T('EL CUADRO DE LOS TRES', 'PARA COMPARAR LOS TRES GRUPOS, NINA ORDENA EN UN CUADRO DÓNDE VIVEN, CÓMO RESPIRAN Y CÓMO ES SU PIEL.', ['PECES: BRANQUIAS.', 'ANFIBIOS: PIEL HÚMEDA.', 'REPTILES: PIEL SECA.'], {'motor': 'cuadro_tres', 'p': {}}, {'motor': 'cuadro_tres_x', 'p': {}}),
 T('¿QUÉ GRUPO ES?', 'ANTE UN ANIMAL NUEVO, NINA USA UNA CLAVE CORTA CON PREGUNTAS SOBRE LA RESPIRACIÓN Y LA PIEL.', ['¿BRANQUIAS? PEZ.', '¿PIEL HÚMEDA? ANFIBIO.', '¿PIEL SECA? REPTIL.'], {'motor': 'que_grupo3', 'p': {}}, {'motor': 'que_grupo3_x', 'p': {}})],
 'recuerda': [rec('COMPARAR', 'ES BUSCAR EN QUÉ SE PARECEN Y EN QUÉ SON DISTINTOS.', 'EL CUADRO DE LOS TRES GRUPOS 🔎.'), rec('LA PISTA DE LA PIEL', 'CON ESCAMAS EN EL AGUA, HÚMEDA O SECA: CADA GRUPO TIENE LA SUYA.', 'LA PIEL HÚMEDA DEL SAPO 💧.'), rec('EN COMÚN', 'LOS TRES GRUPOS TIENEN COLUMNA VERTEBRAL Y PONEN HUEVOS.', 'PEZ, RANA Y LAGARTO 🦴🥚.')]}
for k in L: M['niveles'][k]['leccion'] = L[k]
CAR = {
 '1': [('PISTA 1: «SIRVE PARA RESPIRAR EN EL AGUA». ¿QUÉ PARTE DEL PEZ ES?', 'aplicar', 'LAS BRANQUIAS.', acepta('BRANQUIAS', 'LAS BRANQUIAS')),
       ('PISTA 2: «PLAQUITAS QUE CUBREN LA PIEL». ¿QUÉ PARTE DEL PEZ ES?', 'aplicar', 'LAS ESCAMAS.', acepta('ESCAMAS', 'LAS ESCAMAS')),
       ('DIBUJÁ UN PEZ Y ESCRIBÍ EL NOMBRE DE CUATRO PARTES.', 'analizar', 'ESCAMAS, ALETAS, COLA Y BRANQUIAS.', ['MI DIBUJO']),
       ('LEO DICE QUE LOS PECES RESPIRAN CON PULMONES. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: CON BRANQUIAS.', ['NO', 'no', 'No'])],
 '2': [('TARJETA 1: ¿CÓMO SE LLAMA LA CRÍA DE LA RANA, QUE TIENE COLA?', 'aplicar', 'RENACUAJO.', acepta('RENACUAJO', 'EL RENACUAJO')),
       ('TARJETA 2: LA PIEL DEL SAPO, ¿ES HÚMEDA O TIENE ESCAMAS?', 'aplicar', 'HÚMEDA.', acepta('HÚMEDA', 'HUMEDA', 'ES HÚMEDA', 'ES HUMEDA')),
       ('DIBUJÁ CÓMO CAMBIA LA RANA: HUEVO, RENACUAJO Y RANA.', 'analizar', 'TU DIBUJO.', ['MI DIBUJO']),
       ('LEO DICE QUE EL RENACUAJO ES UN PEZ. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: ES UN ANFIBIO.', ['NO', 'no', 'No'])],
 '3': [('TARJETA 1: ¿CÓMO ES LA PIEL DEL LAGARTO?', 'aplicar', 'SECA CON ESCAMAS.', acepta('SECA CON ESCAMAS', 'CON ESCAMAS', 'ESCAMAS', 'SECA')),
       ('TARJETA 2: LA TORTUGA, ¿PONE SUS HUEVOS EN EL AGUA O EN LA TIERRA?', 'aplicar', 'EN LA TIERRA.', acepta('TIERRA', 'EN LA TIERRA', 'EN LA ARENA', 'ARENA')),
       ('ES DE MAÑANA Y HACE FRÍO. ¿QUÉ HACE EL LAGARTO PARA CALENTARSE?', 'analizar', 'SE PONE AL SOL.', acepta('SE PONE AL SOL', 'TOMA SOL', 'AL SOL', 'SOL')),
       ('LEO DICE QUE LA SERPIENTE NO ES REPTIL PORQUE NO TIENE PATAS. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: TIENE PIEL SECA CON ESCAMAS.', ['NO', 'no', 'No'])],
 '4': [('PISTA 1: «PIEL HÚMEDA Y SIN ESCAMAS». ¿QUÉ GRUPO ES?', 'aplicar', 'LOS ANFIBIOS.', acepta('ANFIBIOS', 'ANFIBIO', 'LOS ANFIBIOS')),
       ('PISTA 2: ¿QUÉ TIENEN LOS TRES GRUPOS EN COMÚN?', 'analizar', 'COLUMNA VERTEBRAL Y HUEVOS.', acepta('COLUMNA VERTEBRAL', 'COLUMNA', 'SON VERTEBRADOS', 'VERTEBRADOS', 'PONEN HUEVOS', 'HUEVOS', 'HUESOS')),
       ('ARMÁ UN CUADRO CON UN PEZ, UN ANFIBIO Y UN REPTIL: CÓMO RESPIRAN Y CÓMO ES SU PIEL.', 'analizar', 'TU CUADRO.', ['MI CUADRO']),
       ('LEO DICE QUE LOS TRES GRUPOS RESPIRAN CON BRANQUIAS. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: SOLO LOS PECES.', ['NO', 'no', 'No'])]}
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
A['1'] = [match('[[memorama]] UNÍ CADA PARTE DEL PEZ CON PARA QUÉ SIRVE.', ['🔷 ESCAMAS', '🪭 ALETAS', '🫧 BRANQUIAS'], ['PROTEGEN LA PIEL', 'SIRVEN PARA NADAR', 'SIRVEN PARA RESPIRAR'], 'CADA PARTE TIENE SU TAREA.', 'aplicar'),
 orden('[[etapas]] ORDENÁ CÓMO RESPIRA EL PEZ.', ['↘️ SALE POR LOS COSTADOS', '💧 ENTRA POR LA BOCA', '🫧 PASA POR LAS BRANQUIAS'], ['💧 ENTRA POR LA BOCA', '🫧 PASA POR LAS BRANQUIAS', '↘️ SALE POR LOS COSTADOS'], 'ASÍ TOMA EL OXÍGENO.', 'aplicar'),
 mc('[[problema]] UN PEZ QUEDÓ FUERA DEL AGUA. ¿QUÉ LE PASA?', ['NO PUEDE RESPIRAR', 'RESPIRA MEJOR', 'NO LE PASA NADA'], 'NO PUEDE RESPIRAR', 'SUS BRANQUIAS NECESITAN AGUA.', 'analizar'),
 tap('[[error]] LEO HABLÓ DE LOS PECES. TOCÁ EL ERROR.', ['TIENEN ESCAMAS', 'RESPIRAN CON PULMONES', 'NADAN CON ALETAS'], 1, 'RESPIRAN CON BRANQUIAS.')]
A['2'] = [orden('[[etapas]] ORDENÁ CÓMO CRECE LA RANA.', ['🐸 RANA ADULTA', '🥚 HUEVOS', '🦵 LE SALEN PATAS', '〰️ RENACUAJO'], ['🥚 HUEVOS', '〰️ RENACUAJO', '🦵 LE SALEN PATAS', '🐸 RANA ADULTA'], 'ESE CAMBIO ES LA METAMORFOSIS.', 'aplicar'),
 clas('[[esquema]] ¿RENACUAJO O RANA ADULTA?', {'TIENE COLA': 'RENACUAJO', 'RESPIRA CON BRANQUIAS': 'RENACUAJO', 'TIENE 4 PATAS': 'RANA ADULTA', 'RESPIRA CON PULMONES': 'RANA ADULTA'}, ['RENACUAJO', 'RANA ADULTA'], 'CAMBIA MUCHO AL CRECER.', 'analizar'),
 fb('LA CRÍA DE LA RANA SE LLAMA ___ .', [['RENACUAJO', 'renacuajo', 'Renacuajo']], 'TIENE COLA Y VIVE EN EL AGUA.', 'recordar'),
 tap('[[error]] LEO HABLÓ DE LOS ANFIBIOS. TOCÁ EL ERROR.', ['LA RANA ES UN ANFIBIO', 'EL RENACUAJO ES UN PEZ', 'SU PIEL ES HÚMEDA'], 1, 'ES LA CRÍA DE LA RANA.')]
A['3'] = [clas('[[esquema]] ¿ES UN REPTIL?', {'🦎 LAGARTO': 'SÍ', '🐢 TORTUGA': 'SÍ', '🐸 SAPO': 'NO', '🐟 MOJARRA': 'NO'}, ['SÍ', 'NO'], 'MIRÁ SU PIEL.', 'aplicar'),
 match('[[causas]] UNÍ CADA MOMENTO CON LO QUE HACE EL LAGARTO.', ['🌅 HACE FRÍO', '☀️ SALE EL SOL', '🌳 HACE MUCHO CALOR'], ['SE MUEVE LENTO', 'SE CALIENTA', 'BUSCA LA SOMBRA'], 'SU CUERPO ESTÁ COMO EL LUGAR.', 'analizar'),
 ms('¿CÓMO SON LOS REPTILES? ELEGÍ TODOS.', ['🛡️ PIEL SECA CON ESCAMAS', '🫁 RESPIRAN CON PULMONES', '🥚 PONEN HUEVOS CON CÁSCARA', '🫧 RESPIRAN CON BRANQUIAS'], ['🛡️ PIEL SECA CON ESCAMAS', '🫁 RESPIRAN CON PULMONES', '🥚 PONEN HUEVOS CON CÁSCARA'], 'COMO EL YACARÉ.', 'aplicar'),
 tap('[[error]] LEO HABLÓ DE LOS REPTILES. TOCÁ EL ERROR.', ['EL LAGARTO TOMA SOL', 'LA SERPIENTE NO ES REPTIL', 'LA TORTUGA TIENE CAPARAZÓN'], 1, 'TIENE PIEL SECA CON ESCAMAS.')]
A['4'] = [match('[[memorama]] UNÍ CADA GRUPO CON SU PIEL.', ['🐟 PECES', '🐸 ANFIBIOS', '🦎 REPTILES'], ['CON ESCAMAS, EN EL AGUA', 'HÚMEDA, SIN ESCAMAS', 'SECA, CON ESCAMAS'], 'LA PIEL ES LA MEJOR PISTA.', 'aplicar'),
 mc('[[comparar]] ¿QUÉ TIENEN EN COMÚN EL PEZ Y EL LAGARTO?', ['COLUMNA VERTEBRAL', 'BRANQUIAS'], 'COLUMNA VERTEBRAL', 'LOS DOS SON VERTEBRADOS.', 'analizar'),
 clas('¿PEZ, ANFIBIO O REPTIL?', {'🦈 TIBURÓN': 'PEZ', '🐸 SAPO': 'ANFIBIO', '🦎 IGUANA': 'REPTIL', '🐊 YACARÉ': 'REPTIL'}, ['PEZ', 'ANFIBIO', 'REPTIL'], 'MIRÁ LA PIEL Y CÓMO RESPIRA.', 'aplicar'),
 fb('SOLO LOS ___ RESPIRAN CON BRANQUIAS TODA SU VIDA.', [['PECES', 'peces', 'Peces']], 'LOS OTROS USAN PULMONES DE ADULTOS.', 'error')]
cru = crucigrama([('ESCAMAS', 'CUBREN LA PIEL DEL PEZ'), ('RENACUAJO', 'CRÍA DE LA RANA'), ('REPTIL', 'PIEL SECA CON ESCAMAS'), ('ALETAS', 'SIRVEN PARA NADAR')], 'COMPLETÁ EL CRUCIGRAMA CON LAS PISTAS.', e='ESCAMAS, RENACUAJO, REPTIL Y ALETAS.', n='recordar')
A['5'] = [mc('[[escape]] ¿CON QUÉ RESPIRAN LOS PECES?', ['BRANQUIAS', 'PULMONES', 'ALETAS'], 'BRANQUIAS', 'SACAN EL OXÍGENO DEL AGUA.', 'recordar'),
 cru,
 {'t': 'short_answer', 'p': '[[armar:SAPO:🐸]] ANFIBIO DE PIEL HÚMEDA, PARIENTE DE LA RANA. ES EL… ARMÁ LA PALABRA.', 'o': {}, 'r': {'acepta': acepta('SAPO', 'EL SAPO')}, 'e': 'VIVE EN EL AGUA Y EN LA TIERRA.', 'n': 'aplicar'},
 mc('¿POR QUÉ EL LAGARTO SE PONE AL SOL?', ['PARA CALENTARSE', 'PARA RESPIRAR', 'PARA MOJARSE'], 'PARA CALENTARSE', 'SU CUERPO ESTÁ COMO EL LUGAR.', 'analizar')]
M['act'] = A
M['examen'] = [
 [1, mc('¿PARA QUÉ SIRVEN LAS BRANQUIAS?', ['PARA RESPIRAR', 'PARA NADAR', 'PARA COMER'], 'PARA RESPIRAR', 'SACAN EL OXÍGENO DEL AGUA.', 'recordar')],
 [1, match('UNÍ CADA PARTE DEL PEZ.', ['ESCAMAS', 'ALETAS', 'BRANQUIAS'], ['PROTEGEN', 'NADAR', 'RESPIRAR'], 'CADA PARTE CON SU TAREA.', 'aplicar')],
 [1, mc('LEO DICE QUE LOS PECES RESPIRAN CON PULMONES. ¿TIENE RAZÓN?', ['NO, CON BRANQUIAS', 'SÍ, CON PULMONES', 'NO, CON LAS ALETAS'], 'NO, CON BRANQUIAS', 'DENTRO DEL AGUA.', 'error')],
 [2, orden('ORDENÁ CÓMO CRECE LA RANA.', ['RANA ADULTA', 'HUEVOS', 'RENACUAJO'], ['HUEVOS', 'RENACUAJO', 'RANA ADULTA'], 'ES LA METAMORFOSIS.', 'aplicar')],
 [2, mc('EL RENACUAJO, ¿CON QUÉ RESPIRA?', ['CON BRANQUIAS', 'CON PULMONES', 'CON ESCAMAS'], 'CON BRANQUIAS', 'VIVE EN EL AGUA.', 'analizar')],
 [2, mc('LEO DICE QUE EL RENACUAJO ES UN PEZ. ¿TIENE RAZÓN?', ['NO, ES UN ANFIBIO', 'SÍ, ES UN PEZ', 'NO, ES UN REPTIL'], 'NO, ES UN ANFIBIO', 'ES LA CRÍA DE LA RANA.', 'error')],
 [3, mc('¿CÓMO ES LA PIEL DE LOS REPTILES?', ['SECA CON ESCAMAS', 'HÚMEDA SIN ESCAMAS', 'CON PLUMAS SUAVES'], 'SECA CON ESCAMAS', 'COMO EL LAGARTO.', 'recordar')],
 [3, fb('COMPLETÁ: CON FRÍO, EL LAGARTO SE PONE AL ___ .', [['SOL', 'sol', 'Sol']], 'PARA CALENTARSE.', 'aplicar')],
 [3, mc('LEO DICE QUE LA SERPIENTE NO ES REPTIL. ¿TIENE RAZÓN?', ['NO, ES UN REPTIL', 'SÍ, NO LO ES', 'NO, ES UN ANFIBIO'], 'NO, ES UN REPTIL', 'TIENE PIEL SECA CON ESCAMAS.', 'error')],
 [4, clas('¿PEZ, ANFIBIO O REPTIL?', {'MOJARRA': 'PEZ', 'RANA': 'ANFIBIO', 'TORTUGA': 'REPTIL'}, ['PEZ', 'ANFIBIO', 'REPTIL'], 'MIRÁ LA PIEL.', 'aplicar')],
 [4, mc('PIEL HÚMEDA Y SIN ESCAMAS. ¿QUÉ GRUPO ES?', ['ANFIBIOS', 'REPTILES', 'PECES'], 'ANFIBIOS', 'COMO EL SAPO.', 'aplicar')],
 [4, mc('¿QUÉ TIENEN EN COMÚN LOS TRES GRUPOS?', ['COLUMNA VERTEBRAL', 'BRANQUIAS', 'PIEL HÚMEDA'], 'COLUMNA VERTEBRAL', 'SON VERTEBRADOS.', 'analizar')],
 [4, mc('LEO DICE QUE LOS TRES RESPIRAN CON BRANQUIAS. ¿TIENE RAZÓN?', ['NO, SOLO LOS PECES', 'SÍ, LOS TRES', 'NO, NINGUNO'], 'NO, SOLO LOS PECES', 'LOS OTROS, CON PULMONES.', 'error')]]
M['actualizar_preguntas'] = True
json.dump(M, open(R, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
