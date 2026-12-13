# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 · Misión 2: lección interactiva, carpeta de 4, actividades (4 por nivel) y examen de 13.
Corre DESPUÉS de mision.py (que arma el borrador): python3 mision.py && python3 leccion.py"""
import json, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', '..', '..', 'tools'))
from juegos_actividad import crucigrama
R = os.path.join(AQUI, 'mision-2.json')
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
 T('UN CRITERIO PARA AGRUPAR', 'PARA ARMAR GRUPOS ELEGIMOS UNA CARACTERÍSTICA QUE MIRAMOS EN CADA SER VIVO; SI ELEGIMOS OTRA, LOS GRUPOS SON OTROS.', ['CÓMO SE MUEVE.', 'DÓNDE VIVE.', 'SI TIENE ALAS.'], {'motor': 'criterio_cambia', 'p': {}}, {'motor': 'criterio_cambia_x', 'p': {}}),
 T('¿QUÉ TIENEN EN COMÚN?', 'CUANDO VEMOS UN GRUPO YA ARMADO, DESCUBRIMOS SU CRITERIO BUSCANDO LO QUE COMPARTEN TODOS SUS INTEGRANTES.', ['MIRAMOS UNO POR UNO.', 'NO PUEDE FALTAR NINGUNO.', 'ESO ES EL CRITERIO.'], {'motor': 'agrupar_comun', 'p': {}}, {'motor': 'agrupar_comun_x', 'p': {}})],
 'recuerda': [rec('CLASIFICAR', 'ES ARMAR GRUPOS JUNTANDO LO QUE SE PARECE.', 'VUELAN, CAMINAN Y NADAN 🗂️.'), rec('CRITERIO', 'ES LA CARACTERÍSTICA QUE ELEGIMOS MIRAR PARA AGRUPAR.', 'DÓNDE VIVE: AGUA O TIERRA 🔎.'), rec('OTRO CRITERIO', 'CON OTRA CARACTERÍSTICA, LOS MISMOS SERES VIVOS FORMAN OTROS GRUPOS.', 'LA PALOMA VUELA Y VIVE EN LA TIERRA 🕊️.')]}
L['2'] = {'temas': [
 T('SEGUIR UNA CLAVE', 'UNA CLAVE ES UNA SERIE DE PREGUNTAS DE SÍ O NO; CADA RESPUESTA NOS MANDA A LA PREGUNTA SIGUIENTE HASTA LLEGAR AL NOMBRE.', ['SE EMPIEZA POR LA PRIMERA.', 'NO SE SALTEA NINGUNA.', 'NO SE ADIVINA.'], {'motor': 'clave_dico', 'p': {}}, {'motor': 'clave_dico_x', 'p': {}}),
 T('UNA BUENA PREGUNTA', 'PARA ARMAR UNA CLAVE HACE FALTA UNA PREGUNTA QUE DOS SERES VIVOS CONTESTEN DE MANERA DISTINTA.', ['UNO DICE SÍ.', 'EL OTRO DICE NO.', 'SI LOS DOS DICEN SÍ, NO SIRVE.'], {'motor': 'clave_pregunta', 'p': {}}, {'motor': 'clave_pregunta_x', 'p': {}})],
 'recuerda': [rec('CLAVE', 'ES UNA LISTA DE PREGUNTAS DE SÍ O NO PARA IDENTIFICAR UN SER VIVO.', '¿TIENE PATAS? ¿TIENE 6 PATAS? 🔑.'), rec('IDENTIFICAR', 'ES DESCUBRIR QUÉ SER VIVO ES Y CÓMO SE LLAMA.', '¡ES UNA HORMIGA! 🐜.'), rec('BUENA PREGUNTA', 'ES LA QUE UNO RESPONDE SÍ Y EL OTRO NO.', '¿TIENE PLUMAS? PALOMA SÍ, PERRO NO 🕊️.')]}
L['3'] = {'temas': [
 T('CON HUESOS', 'ALGUNOS ANIMALES TIENEN UN ESQUELETO DE HUESOS ADENTRO, CON UNA FILA DE HUESITOS EN LA ESPALDA.', ['ESA FILA ES LA COLUMNA.', 'LOS QUE LA TIENEN: VERTEBRADOS.', 'LOS QUE NO: INVERTEBRADOS.'], {'motor': 'esqueleto_vert', 'p': {}}, {'motor': 'esqueleto_vert_x', 'p': {}}),
 T('SIN HUESOS', 'LOS INVERTEBRADOS NO TIENEN HUESOS, PERO IGUAL SE SOSTIENEN Y SE PROTEGEN DE DISTINTAS FORMAS.', ['ALGUNOS SON BLANDOS.', 'OTROS LLEVAN CAPARAZÓN.', 'OTROS, UNA CUBIERTA DURA.'], {'motor': 'invert_sosten', 'p': {}}, {'motor': 'invert_sosten_x', 'p': {}})],
 'recuerda': [rec('VERTEBRADOS', 'SON LOS ANIMALES CON HUESOS Y COLUMNA VERTEBRAL.', 'EL PERRO Y EL PEZ 🦴.'), rec('COLUMNA VERTEBRAL', 'ES LA FILA DE HUESITOS QUE VA POR LA ESPALDA.', 'LA PODÉS TOCAR EN TU ESPALDA 🔗.'), rec('INVERTEBRADOS', 'SON LOS ANIMALES SIN HUESOS NI COLUMNA VERTEBRAL.', 'LA LOMBRIZ Y EL CARACOL 🐌.')]}
L['4'] = {'temas': [
 T('MI CUADRO', 'PARA MOSTRAR UNA CLASIFICACIÓN, NINA ARMA UN CUADRO CON UNA COLUMNA PARA CADA GRUPO DE SU CRITERIO.', ['UN SOLO CRITERIO.', 'CADA COLUMNA CON SU NOMBRE.', 'CADA UNO EN UN SOLO GRUPO.'], {'motor': 'mi_cuadro', 'p': {}}, {'motor': 'mi_cuadro_x', 'p': {}}),
 T('REVISAR EL CUADRO', 'AL TERMINAR, SE CONTROLA QUE CADA SER VIVO CUMPLA EL NOMBRE DE SU COLUMNA; SI NO, SE LO CAMBIA DE LUGAR.', ['SE REVISA UNO POR UNO.', 'SE BUSCA EL QUE NO CUMPLE.', 'SE LO MUEVE A SU GRUPO.'], {'motor': 'revisar_cuadro', 'p': {}}, {'motor': 'revisar_cuadro_x', 'p': {}})],
 'recuerda': [rec('CUADRO', 'ES UN DIBUJO CON COLUMNAS PARA ORDENAR LOS GRUPOS.', 'AGUA Y TIERRA 🗂️.'), rec('COLUMNA', 'ES LA PARTE DEL CUADRO DONDE VA UN GRUPO, CON SU NOMBRE ARRIBA.', 'LA COLUMNA «AGUA» 🌊.'), rec('REVISAR', 'ES CONTROLAR UNO POR UNO QUE ESTÉ EN SU GRUPO.', 'EL PULPO VA EN «AGUA» 🐙.')]}
for k in L: M['niveles'][k]['leccion'] = L[k]
CAR = {
 '1': [('GRUPO 1: PEZ, PULPO Y BALLENA. ¿QUÉ TIENEN EN COMÚN?', 'analizar', 'VIVEN EN EL AGUA.', acepta('VIVEN EN EL AGUA', 'EN EL AGUA', 'EL AGUA', 'AGUA', 'NADAN')),
       ('GRUPO 2: PALOMA, MARIPOSA Y MURCIÉLAGO. ¿QUÉ TIENEN EN COMÚN?', 'analizar', 'VUELAN.', acepta('VUELAN', 'TIENEN ALAS', 'ALAS')),
       ('ELEGÍ CUATRO ANIMALES Y AGRUPALOS SEGÚN DÓNDE VIVEN.', 'aplicar', 'POR EJEMPLO: AGUA: PEZ; TIERRA: PERRO.', ['MIS GRUPOS']),
       ('LEO DICE QUE HAY UNA SOLA FORMA DE CLASIFICAR. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: HAY MUCHOS CRITERIOS.', ['NO', 'no', 'No'])],
 '2': [('TARJETA 1: PATAS: NO; VIVE EN EL AGUA: SÍ. ¿QUÉ SER VIVO ES?', 'aplicar', 'EL PEZ.', acepta('PEZ', 'EL PEZ', 'UN PEZ')),
       ('TARJETA 2: PATAS: SÍ; 6 PATAS: SÍ. ¿QUÉ SER VIVO ES?', 'aplicar', 'LA HORMIGA.', acepta('HORMIGA', 'LA HORMIGA', 'UNA HORMIGA')),
       ('ESCRIBÍ UNA PREGUNTA DE SÍ O NO QUE SEPARE A UN GATO DE UNA GALLINA.', 'analizar', 'POR EJEMPLO: ¿TIENE PLUMAS?', ['MI PREGUNTA']),
       ('LEO DICE QUE LA CLAVE SE USA ADIVINANDO. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: SE RESPONDE EN ORDEN.', ['NO', 'no', 'No'])],
 '3': [('TARJETA 1: EL PERRO, ¿ES VERTEBRADO O INVERTEBRADO?', 'aplicar', 'VERTEBRADO.', acepta('VERTEBRADO', 'ES VERTEBRADO')),
       ('TARJETA 2: EL CARACOL, ¿ES VERTEBRADO O INVERTEBRADO?', 'aplicar', 'INVERTEBRADO.', acepta('INVERTEBRADO', 'ES INVERTEBRADO')),
       ('ESCRIBÍ DOS VERTEBRADOS Y DOS INVERTEBRADOS.', 'analizar', 'POR EJEMPLO: PERRO, PEZ; LOMBRIZ, HORMIGA.', ['MI LISTA']),
       ('LEO DICE QUE TODOS LOS ANIMALES TIENEN HUESOS. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: LOS INVERTEBRADOS NO.', ['NO', 'no', 'No'])],
 '4': [('TARJETA 1: LA ARAÑA, ¿VA EN VERTEBRADOS O EN INVERTEBRADOS?', 'aplicar', 'INVERTEBRADOS.', acepta('INVERTEBRADOS', 'INVERTEBRADO', 'EN INVERTEBRADOS')),
       ('TARJETA 2: LA BALLENA, ¿VA EN AGUA O EN TIERRA?', 'aplicar', 'AGUA.', acepta('AGUA', 'EN AGUA', 'EN EL AGUA', 'EL AGUA')),
       ('ARMÁ UN CUADRO CON SEIS ANIMALES Y UN CRITERIO.', 'analizar', 'TU CUADRO.', ['MI CUADRO']),
       ('LEO DICE QUE UN SER VIVO VA EN DOS GRUPOS. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: VA EN UNO SOLO.', ['NO', 'no', 'No'])]}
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
A['1'] = [clas('[[esquema]] CRITERIO: DÓNDE VIVE. ¿AGUA O TIERRA?', {'🐟 PEZ': 'AGUA', '🐙 PULPO': 'AGUA', '🐕 PERRO': 'TIERRA', '🐜 HORMIGA': 'TIERRA'}, ['AGUA', 'TIERRA'], 'UN CRITERIO POR VEZ.', 'aplicar'),
 match('[[memorama]] UNÍ CADA GRUPO CON SU CRITERIO.', ['🕊️🦋🦇', '🐟🐙🐋', '🪱🐌🐍'], ['VUELAN', 'VIVEN EN EL AGUA', 'SE ARRASTRAN'], 'BUSCÁ LO QUE TIENEN TODOS.', 'analizar'),
 mc('[[comparar]] SI CAMBIO EL CRITERIO, LOS GRUPOS…', ['CAMBIAN', 'QUEDAN IGUALES'], 'CAMBIAN', 'OTRO CRITERIO, OTROS GRUPOS.', 'recordar'),
 tap('[[error]] LEO HABLÓ DE CLASIFICAR. TOCÁ EL ERROR.', ['CLASIFICAR ES ARMAR GRUPOS', 'HAY UNA SOLA FORMA DE CLASIFICAR', 'EL CRITERIO ES LO QUE MIRAMOS'], 1, 'HAY MUCHOS CRITERIOS.')]
A['2'] = [orden('[[etapas]] ORDENÁ LA CLAVE PARA LLEGAR A LA GALLINA.', ['¿TIENE PLUMAS? SÍ', '¿TIENE PATAS? SÍ', '¿TIENE 6 PATAS? NO'], ['¿TIENE PATAS? SÍ', '¿TIENE 6 PATAS? NO', '¿TIENE PLUMAS? SÍ'], 'LA CLAVE SE SIGUE EN ORDEN.', 'aplicar'),
 mc('[[comparar]] ¿QUÉ PREGUNTA SEPARA A LA ABEJA DE LA HORMIGA?', ['¿TIENE ALAS?', '¿TIENE PATAS?'], '¿TIENE ALAS?', 'LA ABEJA SÍ, LA HORMIGA NO.', 'analizar'),
 fb('LAS PREGUNTAS DE UNA CLAVE SE RESPONDEN CON SÍ O ___ .', [['NO', 'no', 'No']], 'UNA DETRÁS DE OTRA.', 'recordar'),
 tap('[[error]] LEO HABLÓ DE LA CLAVE. TOCÁ EL ERROR.', ['SE RESPONDE EN ORDEN', 'LA CLAVE SE USA ADIVINANDO', 'AL FINAL DICE EL NOMBRE'], 1, 'SE RESPONDE, NO SE ADIVINA.')]
A['3'] = [clas('[[esquema]] ¿VERTEBRADO O INVERTEBRADO?', {'🐕 PERRO': 'VERTEBRADO', '🐔 GALLINA': 'VERTEBRADO', '🪱 LOMBRIZ': 'INVERTEBRADO', '🐌 CARACOL': 'INVERTEBRADO'}, ['VERTEBRADO', 'INVERTEBRADO'], 'MIRÁ SI TIENE HUESOS.', 'aplicar'),
 match('[[causas]] UNÍ CADA INVERTEBRADO CON CÓMO SE PROTEGE.', ['🪱 LOMBRIZ', '🐌 CARACOL', '🐜 HORMIGA'], ['CUERPO BLANDO', 'CAPARAZÓN', 'CUBIERTA DURA'], 'NINGUNO TIENE HUESOS.', 'analizar'),
 ms('¿CUÁLES TIENEN COLUMNA VERTEBRAL? ELEGÍ TODOS.', ['🐟 PEZ', '🐍 SERPIENTE', '🐋 BALLENA', '🕷️ ARAÑA'], ['🐟 PEZ', '🐍 SERPIENTE', '🐋 BALLENA'], 'SON VERTEBRADOS.', 'aplicar'),
 tap('[[error]] LEO HABLÓ DE LOS HUESOS. TOCÁ EL ERROR.', ['EL PERRO ES VERTEBRADO', 'TODOS LOS ANIMALES TIENEN HUESOS', 'EL CARACOL NO TIENE HUESOS'], 1, 'LOS INVERTEBRADOS NO TIENEN.')]
A['4'] = [orden('[[etapas]] ORDENÁ CÓMO SE ARMA UNA CLASIFICACIÓN.', ['🗂️ ARMO EL CUADRO', '📸 ELIJO LOS SERES VIVOS', '✅ REVISO UNO POR UNO', '🔎 ELIJO UN CRITERIO'], ['📸 ELIJO LOS SERES VIVOS', '🔎 ELIJO UN CRITERIO', '🗂️ ARMO EL CUADRO', '✅ REVISO UNO POR UNO'], 'EL CRITERIO VA ANTES DEL CUADRO.', 'aplicar'),
 mc('[[problema]] EN EL CUADRO «AGUA | TIERRA», LEO PUSO LA BALLENA EN TIERRA. ¿QUÉ HACE NINA?', ['LA PASA A AGUA', 'LA DEJA AHÍ', 'LA BORRA'], 'LA PASA A AGUA', 'LA BALLENA VIVE EN EL AGUA.', 'analizar'),
 clas('[[esquema]] ¿EN QUÉ COLUMNA VA? CRITERIO: ¿TIENE ALAS?', {'🐝 ABEJA': 'SÍ', '🕊️ PALOMA': 'SÍ', '🐄 VACA': 'NO', '🐌 CARACOL': 'NO'}, ['SÍ', 'NO'], 'CADA UNO EN UN SOLO GRUPO.', 'aplicar'),
 fb('EN UN CUADRO, CADA SER VIVO VA EN UN ___ GRUPO.', [['SOLO', 'solo', 'Solo', 'ÚNICO', 'UNICO']], 'NO SE REPITE.', 'error')]
cru = crucigrama([('CLAVE', 'PREGUNTAS DE SÍ O NO'), ('CRITERIO', 'LO QUE ELEGIMOS PARA AGRUPAR'), ('CUADRO', 'TIENE UNA COLUMNA POR GRUPO'), ('HUESOS', 'LOS TIENEN LOS VERTEBRADOS')], 'COMPLETÁ EL CRUCIGRAMA CON LAS PISTAS.', e='CLAVE, CRITERIO, CUADRO Y HUESOS.', n='recordar')
A['5'] = [mc('[[escape]] LA LOMBRIZ ES…', ['INVERTEBRADO', 'VERTEBRADO', 'UNA PLANTA'], 'INVERTEBRADO', 'NO TIENE HUESOS.', 'recordar'),
 cru,
 {'t': 'short_answer', 'p': '[[armar:CLAVE:🔑]] LISTA DE PREGUNTAS DE SÍ O NO PARA IDENTIFICAR. ES LA… ARMÁ LA PALABRA.', 'o': {}, 'r': {'acepta': acepta('CLAVE', 'LA CLAVE')}, 'e': 'LLEVA AL NOMBRE.', 'n': 'aplicar'},
 mc('CON EL CRITERIO «CÓMO SE MUEVE», ¿DÓNDE VA LA MARIPOSA?', ['VUELAN', 'NADAN', 'SE ARRASTRAN'], 'VUELAN', 'TIENE ALAS Y VUELA.', 'aplicar')]
M['act'] = A
M['examen'] = [
 [1, mc('¿QUÉ ES CLASIFICAR?', ['ARMAR GRUPOS', 'DIBUJAR ANIMALES', 'CONTAR PATAS'], 'ARMAR GRUPOS', 'CON UN CRITERIO.', 'recordar')],
 [1, mc('PEZ, PULPO Y BALLENA. ¿QUÉ CRITERIO SE USÓ?', ['VIVEN EN EL AGUA', 'TIENEN ALAS', 'SE ARRASTRAN'], 'VIVEN EN EL AGUA', 'LO TIENEN LOS TRES.', 'analizar')],
 [1, mc('LEO DICE QUE HAY UNA SOLA FORMA DE CLASIFICAR. ¿TIENE RAZÓN?', ['NO, HAY MUCHOS CRITERIOS', 'SÍ, HAY UNA SOLA', 'NO, NO SE CLASIFICA'], 'NO, HAY MUCHOS CRITERIOS', 'CON OTRO CRITERIO, OTROS GRUPOS.', 'error')],
 [2, mc('PATAS: SÍ; 6 PATAS: NO; PLUMAS: SÍ. ¿QUÉ ES?', ['LA GALLINA', 'LA HORMIGA', 'EL PEZ'], 'LA GALLINA', 'SEGUÍ LA CLAVE.', 'aplicar')],
 [2, orden('ORDENÁ LA CLAVE DE LA HORMIGA.', ['¿TIENE 6 PATAS? SÍ', '¿TIENE PATAS? SÍ', '¡ES UNA HORMIGA!'], ['¿TIENE PATAS? SÍ', '¿TIENE 6 PATAS? SÍ', '¡ES UNA HORMIGA!'], 'EN ORDEN.', 'aplicar')],
 [2, mc('¿QUÉ PREGUNTA NO SIRVE PARA SEPARAR AL PERRO DE LA PALOMA?', ['¿ES UN SER VIVO?', '¿TIENE PLUMAS?', '¿TIENE PELOS?'], '¿ES UN SER VIVO?', 'LOS DOS DICEN SÍ.', 'error')],
 [3, clas('¿VERTEBRADO O INVERTEBRADO?', {'PEZ': 'VERTEBRADO', 'VACA': 'VERTEBRADO', 'ARAÑA': 'INVERTEBRADO', 'LOMBRIZ': 'INVERTEBRADO'}, ['VERTEBRADO', 'INVERTEBRADO'], 'MIRÁ SI TIENE HUESOS.', 'aplicar')],
 [3, fb('COMPLETÁ: LA FILA DE HUESITOS DE LA ESPALDA ES LA COLUMNA ___ .', [['VERTEBRAL', 'vertebral', 'Vertebral']], 'LA TIENEN LOS VERTEBRADOS.', 'recordar')],
 [3, mc('LEO DICE QUE TODOS LOS ANIMALES TIENEN HUESOS. ¿TIENE RAZÓN?', ['NO, LOS INVERTEBRADOS NO', 'SÍ, TODOS TIENEN', 'NO, NINGUNO TIENE'], 'NO, LOS INVERTEBRADOS NO', 'COMO LA LOMBRIZ.', 'error')],
 [4, orden('ORDENÁ LOS PASOS DE LA CLASIFICACIÓN.', ['ARMO EL CUADRO', 'ELIJO UN CRITERIO', 'REVISO'], ['ELIJO UN CRITERIO', 'ARMO EL CUADRO', 'REVISO'], 'EL CRITERIO VA PRIMERO.', 'aplicar')],
 [4, mc('CUADRO «AGUA | TIERRA». ¿DÓNDE VA EL PULPO?', ['AGUA', 'TIERRA', 'EN LOS DOS'], 'AGUA', 'VIVE EN EL MAR.', 'aplicar')],
 [4, mc('¿QUÉ SE HACE AL TERMINAR EL CUADRO?', ['REVISAR UNO POR UNO', 'BORRAR TODO EL CUADRO', 'CAMBIAR EL CRITERIO'], 'REVISAR UNO POR UNO', 'ASÍ NO QUEDAN ERRORES.', 'analizar')],
 [4, mc('LEO DICE QUE UN SER VIVO VA EN DOS GRUPOS. ¿TIENE RAZÓN?', ['NO, VA EN UNO SOLO', 'SÍ, EN LOS DOS', 'NO, EN NINGUNO'], 'NO, VA EN UNO SOLO', 'CADA UNO EN SU GRUPO.', 'error')]]
M['actualizar_preguntas'] = True
json.dump(M, open(R, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
