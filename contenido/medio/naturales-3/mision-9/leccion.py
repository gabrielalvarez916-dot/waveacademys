# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 · Misión 9: lección interactiva, carpeta de 4, actividades (4 por nivel) y examen de 13.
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
 T('MIS HUESOS', 'ADENTRO DEL CUERPO HAY HUESOS DUROS. CADA UNO ESTÁ EN SU LUGAR Y TIENE SU TRABAJO.', ['EL CRÁNEO, EN LA CABEZA.', 'LAS COSTILLAS, EN EL PECHO.', 'EL FÉMUR, EN EL MUSLO.'], {'motor': 'esqueleto_partes', 'p': {}}, {'motor': 'esqueleto_partes_x', 'p': {}}),
 T('TRES TRABAJOS', 'SIN ESQUELETO SERÍAMOS BLANDITOS COMO UN MUÑECO DE TRAPO.', ['NOS MANTIENE PARADOS.', 'CUIDA LO QUE ESTÁ ADENTRO.', 'NOS AYUDA A MOVERNOS.'], {'motor': 'esqueleto_funcion', 'p': {}}, {'motor': 'esqueleto_funcion_x', 'p': {}})],
 'recuerda': [rec('ESQUELETO', 'ES EL CONJUNTO DE TODOS LOS HUESOS DEL CUERPO.', 'TENEMOS MÁS DE 200 HUESOS 🦴.'), rec('PROTEGER', 'ALGUNOS HUESOS CUIDAN LAS PARTES DE ADENTRO.', 'EL CRÁNEO CUIDA EL CEREBRO 💀.'), rec('SOSTENER', 'LOS HUESOS NOS MANTIENEN DE PIE.', 'LA COLUMNA EN LA ESPALDA 🧍.')]}
L['2'] = {'temas': [
 T('DONDE SE UNEN', 'LOS HUESOS NO SE DOBLAN. NOS DOBLAMOS EN LOS LUGARES DONDE UN HUESO SE JUNTA CON OTRO.', ['EL CODO.', 'LA RODILLA.', 'EL HOMBRO Y LA MUÑECA.'], {'motor': 'articulacion_donde', 'p': {}}, {'motor': 'articulacion_donde_x', 'p': {}}),
 T('¿GIRA O SE DOBLA?', 'CADA ARTICULACIÓN TIENE SU FORMA DE MOVERSE. ALGUNAS, NI SIQUIERA SE MUEVEN.', ['EL HOMBRO DA VUELTAS.', 'LA RODILLA VA Y VIENE.', 'EL CRÁNEO QUEDA QUIETO.'], {'motor': 'articulacion_tipo', 'p': {}}, {'motor': 'articulacion_tipo_x', 'p': {}})],
 'recuerda': [rec('ARTICULACIÓN', 'ES EL LUGAR DONDE SE JUNTAN DOS HUESOS.', 'EL CODO 💪.'), rec('GIRAR', 'ALGUNAS ARTICULACIONES SE MUEVEN PARA TODOS LADOS.', 'EL HOMBRO 🔄.'), rec('DOBLAR', 'OTRAS SE MUEVEN COMO UNA PUERTA, PARA UN SOLO LADO.', 'LA RODILLA 🚪.')]}
L['3'] = {'temas': [
 T('¿QUIÉN LOS MUEVE?', 'LOS HUESOS SOLOS NO PUEDEN MOVERSE. LOS MÚSCULOS, PEGADOS A ELLOS, HACEN LA FUERZA.', ['EL MÚSCULO SE ACORTA.', 'TIRA DEL HUESO.', 'LA PARTE SE MUEVE.'], {'motor': 'musculo_mover', 'p': {}}, {'motor': 'musculo_mover_x', 'p': {}}),
 T('¿LO MANDO YO?', 'CUANDO DECIDIMOS CORRER, MANDAMOS A LOS MÚSCULOS. PERO ALGUNOS NO ESPERAN ÓRDENES.', ['PIERNAS Y MANOS: LOS MANDO.', 'CORAZÓN: NUNCA PARA.', 'RESPIRAR: AUNQUE DUERMA.'], {'motor': 'musculo_solo', 'p': {}}, {'motor': 'musculo_solo_x', 'p': {}})],
 'recuerda': [rec('MÚSCULOS', 'SON PARTES BLANDAS QUE MUEVEN EL CUERPO TIRANDO DE LOS HUESOS.', 'EL MÚSCULO DEL BRAZO 💪.'), rec('LOS MANDO YO', 'SON LOS MÚSCULOS QUE MOVEMOS CUANDO QUEREMOS.', 'LOS DE LAS PIERNAS 🏃.'), rec('TRABAJAN SOLOS', 'SON LOS QUE SE MUEVEN SIN QUE LO PENSEMOS.', 'EL CORAZÓN ❤️.')]}
L['4'] = {'temas': [
 T('MI POSTURA', 'LA FORMA EN QUE NOS SENTAMOS Y CARGAMOS COSAS PUEDE CUIDAR O LASTIMAR LA ESPALDA.', ['EN LA SILLA, DERECHO.', 'LA MOCHILA, CON LAS DOS TIRAS.', 'PARA LEVANTAR, DOBLAR RODILLAS.'], {'motor': 'postura_buena', 'p': {}}, {'motor': 'postura_buena_x', 'p': {}}),
 T('CUIDO MI CUERPO', 'ALGUNAS COSTUMBRES DE TODOS LOS DÍAS HACEN BIEN A HUESOS Y MÚSCULOS; OTRAS, NO.', ['BIEN: LECHE, JUEGO Y SUEÑO.', 'MAL: QUEDARSE QUIETO.', 'MAL: MOCHILA MUY PESADA.'], {'motor': 'cuidar_huesos', 'p': {}}, {'motor': 'cuidar_huesos_x', 'p': {}})],
 'recuerda': [rec('POSTURA', 'ES LA FORMA EN QUE PONEMOS EL CUERPO.', 'ESPALDA DERECHA EN LA SILLA 🪑.'), rec('MOCHILA', 'SE LLEVA CON LAS DOS TIRAS PARA REPARTIR EL PESO.', 'UNA TIRA EN CADA HOMBRO 🎒.'), rec('HÁBITOS SANOS', 'MOVERSE, COMER BIEN Y DORMIR CUIDAN HUESOS Y MÚSCULOS.', 'JUGAR EN EL RECREO ⚽.')]}
for k in L: M['niveles'][k]['leccion'] = L[k]
CAR = {
 '1': [('TARJETA 1: ¿QUÉ HUESO PROTEGE EL CEREBRO?', 'aplicar', 'EL CRÁNEO.', acepta('CRÁNEO', 'CRANEO', 'EL CRÁNEO', 'EL CRANEO')),
       ('TARJETA 2: ¿QUÉ HUESO NOS SOSTIENE DERECHOS?', 'aplicar', 'LA COLUMNA.', acepta('COLUMNA', 'LA COLUMNA')),
       ('ESCRIBÍ LOS TRES TRABAJOS DEL ESQUELETO.', 'analizar', 'SOSTENER, PROTEGER Y MOVERNOS.', ['MI RESPUESTA']),
       ('LEO DICE QUE LOS HUESOS SOLO SIRVEN PARA MOVERNOS. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: TAMBIÉN SOSTIENEN Y PROTEGEN.', ['NO', 'no', 'No'])],
 '2': [('TARJETA 1: PARA PATEAR UNA PELOTA, ¿QUÉ ARTICULACIÓN USÁS?', 'aplicar', 'LA RODILLA.', acepta('RODILLA', 'LA RODILLA')),
       ('TARJETA 2: PARA DOBLAR EL BRAZO, ¿QUÉ ARTICULACIÓN USÁS?', 'aplicar', 'EL CODO.', acepta('CODO', 'EL CODO')),
       ('MOVÉ TU HOMBRO Y TU CODO. ¿EN QUÉ SE DIFERENCIAN?', 'analizar', 'EL HOMBRO GIRA; EL CODO SE DOBLA.', ['MI RESPUESTA']),
       ('LEO DICE QUE TODAS LAS ARTICULACIONES SE MUEVEN IGUAL. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: UNAS GIRAN Y OTRAS SE DOBLAN.', ['NO', 'no', 'No'])],
 '3': [('TARJETA 1: ¿QUIÉN MUEVE LOS HUESOS?', 'recordar', 'LOS MÚSCULOS.', acepta('MÚSCULOS', 'MUSCULOS', 'LOS MÚSCULOS', 'LOS MUSCULOS')),
       ('TARJETA 2: EL CORAZÓN, ¿LO MANDÁS VOS O TRABAJA SOLO?', 'aplicar', 'TRABAJA SOLO.', acepta('SOLO', 'TRABAJA SOLO')),
       ('DOBLÁ EL BRAZO Y TOCÁ EL MÚSCULO. ¿QUÉ LE PASA?', 'analizar', 'SE PONE DURO Y SE ACORTA.', ['MI RESPUESTA']),
       ('LEO DICE QUE LOS HUESOS SE MUEVEN SOLOS. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: LOS MUEVEN LOS MÚSCULOS.', ['NO', 'no', 'No'])],
 '4': [('TARJETA 1: ¿CÓMO SE LLEVA LA MOCHILA?', 'aplicar', 'CON LAS DOS TIRAS.', acepta('CON LAS DOS TIRAS', 'DOS TIRAS', 'CON DOS TIRAS')),
       ('TARJETA 2: PARA LEVANTAR UNA CAJA, ¿QUÉ DOBLAMOS?', 'aplicar', 'LAS RODILLAS.', acepta('RODILLAS', 'LAS RODILLAS')),
       ('ESCRIBÍ ALGO QUE HACÉS PARA CUIDAR TUS HUESOS Y MÚSCULOS.', 'analizar', 'POR EJEMPLO: JUGAR.', ['MI RESPUESTA']),
       ('LEO DICE QUE SENTARSE ENCORVADO NO HACE NADA. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: DAÑA LA ESPALDA.', ['NO', 'no', 'No'])]}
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
A['1'] = [clas('[[esquema]] ¿PROTEGE O SOSTIENE?', {'💀 CRÁNEO': 'PROTEGE', '🦴 COSTILLAS': 'PROTEGE', '🧍 COLUMNA': 'SOSTIENE', '🦵 FÉMUR': 'SOSTIENE'}, ['PROTEGE', 'SOSTIENE'], 'EL CRÁNEO Y LAS COSTILLAS CUIDAN LO DE ADENTRO.', 'aplicar'),
 match('[[memorama]] UNÍ CADA HUESO CON SU LUGAR.', ['💀 CRÁNEO', '🦴 COSTILLAS', '🦵 FÉMUR'], ['CABEZA', 'PECHO', 'MUSLO'], 'TOCÁ TU CUERPO.', 'recordar'),
 mc('SIN ESQUELETO, ¿QUÉ NOS PASARÍA?', ['NO PODRÍAMOS ESTAR PARADOS', 'CRECERÍAMOS MÁS', 'NADA'], 'NO PODRÍAMOS ESTAR PARADOS', 'NOS SOSTIENE.', 'analizar'),
 tap('[[error]] LEO HABLÓ DE LOS HUESOS. TOCÁ EL ERROR.', ['EL CRÁNEO ESTÁ EN LA CABEZA', 'LOS HUESOS SOLO SIRVEN PARA MOVERNOS', 'LAS COSTILLAS PROTEGEN EL CORAZÓN'], 1, 'TAMBIÉN SOSTIENEN Y PROTEGEN.')]
A['2'] = [clas('[[esquema]] ¿CÓMO SE MUEVE?', {'🙆 HOMBRO': 'GIRA', '🦵 RODILLA': 'SE DOBLA', '💪 CODO': 'SE DOBLA', '💀 CRÁNEO': 'NO SE MUEVE'}, ['GIRA', 'SE DOBLA', 'NO SE MUEVE'], 'PROBÁ CON TU CUERPO.', 'aplicar'),
 mc('[[problema]] NINA SE ATA UNA REGLA AL BRAZO. ¿QUÉ NO PUEDE HACER?', ['DOBLAR EL CODO', 'CAMINAR', 'MIRAR'], 'DOBLAR EL CODO', 'LA REGLA NO DEJA MOVER LA ARTICULACIÓN.', 'analizar'),
 fb('DONDE SE UNEN DOS HUESOS HAY UNA ___ .', [['ARTICULACIÓN', 'ARTICULACION', 'articulación', 'articulacion']], 'COMO EL CODO.', 'recordar'),
 tap('[[error]] LEO HABLÓ DE LAS ARTICULACIONES. TOCÁ EL ERROR.', ['EL CODO SE DOBLA', 'TODAS SE MUEVEN IGUAL', 'EL HOMBRO GIRA'], 1, 'UNAS GIRAN Y OTRAS SE DOBLAN.')]
A['3'] = [orden('[[etapas]] ORDENÁ CÓMO SE DOBLA EL BRAZO.', ['EL BRAZO SE DOBLA', 'EL MÚSCULO SE ACORTA', 'TIRA DEL HUESO'], ['EL MÚSCULO SE ACORTA', 'TIRA DEL HUESO', 'EL BRAZO SE DOBLA'], 'PRIMERO TRABAJA EL MÚSCULO.', 'aplicar'),
 ms('¿QUÉ MÚSCULOS TRABAJAN SOLOS? ELEGÍ TODOS.', ['❤️ CORAZÓN', '🫁 LOS DE RESPIRAR', '🏃 LOS DE LAS PIERNAS', '✍️ LOS DE LA MANO'], ['❤️ CORAZÓN', '🫁 LOS DE RESPIRAR'], 'LAS PIERNAS Y LA MANO LAS MANDÁS VOS.', 'aplicar'),
 mc('[[comparar]] ¿QUÉ ES BLANDO Y QUÉ ES DURO?', ['MÚSCULO BLANDO, HUESO DURO', 'MÚSCULO DURO, HUESO BLANDO'], 'MÚSCULO BLANDO, HUESO DURO', 'EL HUESO SOSTIENE; EL MÚSCULO TIRA.', 'analizar'),
 tap('[[error]] LEO HABLÓ DE LOS MÚSCULOS. TOCÁ EL ERROR.', ['LOS MÚSCULOS TIRAN DE LOS HUESOS', 'LOS HUESOS SE MUEVEN SOLOS', 'EL CORAZÓN ES UN MÚSCULO'], 1, 'LOS MUEVEN LOS MÚSCULOS.')]
A['4'] = [clas('[[esquema]] ¿CUIDA O DAÑA?', {'⚽ JUGAR': 'CUIDA', '😴 DORMIR BIEN': 'CUIDA', '🛋️ ESTAR QUIETO TODO EL DÍA': 'DAÑA', '🙇 SENTARSE ENCORVADO': 'DAÑA'}, ['CUIDA', 'DAÑA'], 'MOVERSE Y DESCANSAR CUIDAN EL CUERPO.', 'aplicar'),
 orden('[[linea]] ORDENÁ CÓMO SE LEVANTA UNA CAJA.', ['SUBO CON LA ESPALDA DERECHA', 'DOBLO LAS RODILLAS', 'AGARRO LA CAJA CERCA'], ['DOBLO LAS RODILLAS', 'AGARRO LA CAJA CERCA', 'SUBO CON LA ESPALDA DERECHA'], 'PRIMERO LAS RODILLAS.', 'aplicar'),
 mc('[[problema]] LEO LLEVA LA MOCHILA EN UN HOMBRO. ¿QUÉ LE CONVIENE?', ['USAR LAS DOS TIRAS', 'CARGAR MÁS LIBROS', 'CAMBIAR DE ZAPATILLAS'], 'USAR LAS DOS TIRAS', 'ASÍ EL PESO SE REPARTE.', 'analizar'),
 fb('LEO DICE QUE SENTARSE ENCORVADO NO HACE NADA. ¡NO! DAÑA LA ___ .', [['ESPALDA', 'espalda', 'Espalda']], 'HAY QUE SENTARSE DERECHO.', 'error')]
cru = crucigrama([('ESQUELETO', 'TODOS LOS HUESOS JUNTOS'), ('CODO', 'ARTICULACIÓN DEL BRAZO'), ('MUSCULO', 'TIRA DE LOS HUESOS'), ('POSTURA', 'FORMA DE PONER EL CUERPO')], 'COMPLETÁ EL CRUCIGRAMA CON LAS PISTAS.', e='ESQUELETO, CODO, MÚSCULO Y POSTURA.', n='recordar')
A['5'] = [mc('[[escape]] ¿QUÉ HUESO PROTEGE EL CORAZÓN?', ['LAS COSTILLAS', 'EL FÉMUR', 'EL CRÁNEO'], 'LAS COSTILLAS', 'ESTÁN EN EL PECHO.', 'recordar'),
 cru,
 {'t': 'short_answer', 'p': '[[armar:RODILLA:🦵]] ARTICULACIÓN DE LA PIERNA QUE USÁS PARA PATEAR. ES LA… ARMÁ LA PALABRA.', 'o': {}, 'r': {'acepta': acepta('RODILLA', 'LA RODILLA')}, 'e': 'SE DOBLA COMO UNA PUERTA.', 'n': 'aplicar'},
 mc('NINA CORRE EN EL RECREO. ¿QUÉ TRABAJA?', ['MÚSCULOS Y HUESOS JUNTOS', 'SOLO LOS HUESOS DEL BRAZO', 'SOLO EL CORAZÓN QUE LATE'], 'MÚSCULOS Y HUESOS JUNTOS', 'TODOS JUNTOS NOS MUEVEN.', 'analizar')]
M['act'] = A
M['examen'] = [
 [1, mc('¿QUÉ PROTEGE EL CRÁNEO?', ['EL CEREBRO', 'EL CORAZÓN', 'LAS PIERNAS'], 'EL CEREBRO', 'ESTÁ EN LA CABEZA.', 'recordar')],
 [1, match('UNÍ CADA HUESO CON SU TRABAJO.', ['COSTILLAS', 'COLUMNA', 'FÉMUR'], ['PROTEGEN EL CORAZÓN', 'NOS SOSTIENE', 'AYUDA A CAMINAR'], 'CADA HUESO TIENE SU TRABAJO.', 'aplicar')],
 [1, mc('LEO DICE QUE LOS HUESOS SOLO SIRVEN PARA MOVERNOS. ¿TIENE RAZÓN?', ['NO, TAMBIÉN SOSTIENEN Y PROTEGEN', 'SÍ, SOLO PARA ESO', 'NO, NO SIRVEN PARA NADA'], 'NO, TAMBIÉN SOSTIENEN Y PROTEGEN', 'TRES TRABAJOS.', 'error')],
 [2, clas('¿GIRA O SE DOBLA?', {'HOMBRO': 'GIRA', 'MUÑECA': 'GIRA', 'CODO': 'SE DOBLA', 'RODILLA': 'SE DOBLA'}, ['GIRA', 'SE DOBLA'], 'PROBÁ CON TU CUERPO.', 'aplicar')],
 [2, mc('PARA SALUDAR MOVIENDO LA MANO, ¿QUÉ ARTICULACIÓN USÁS?', ['LA MUÑECA', 'LA RODILLA', 'EL TOBILLO'], 'LA MUÑECA', 'UNE LA MANO Y EL BRAZO.', 'aplicar')],
 [2, mc('LEO DICE QUE LOS HUESOS DEL CRÁNEO GIRAN. ¿TIENE RAZÓN?', ['NO, NO SE MUEVEN', 'SÍ, GIRAN', 'NO, SE DOBLAN'], 'NO, NO SE MUEVEN', 'ESTÁN UNIDOS.', 'error')],
 [3, orden('ORDENÁ CÓMO SE DOBLA EL BRAZO.', ['TIRA DEL HUESO', 'EL MÚSCULO SE ACORTA', 'EL BRAZO SE DOBLA'], ['EL MÚSCULO SE ACORTA', 'TIRA DEL HUESO', 'EL BRAZO SE DOBLA'], 'EL MÚSCULO HACE LA FUERZA.', 'aplicar')],
 [3, mc('¿QUÉ MÚSCULO TRABAJA SOLO, DE DÍA Y DE NOCHE?', ['EL CORAZÓN', 'LOS DE LA MANO', 'LOS DE LAS PIERNAS'], 'EL CORAZÓN', 'NUNCA PARA.', 'recordar')],
 [3, fb('LOS MÚSCULOS MUEVEN EL CUERPO TIRANDO DE LOS ___ .', [['HUESOS', 'huesos', 'Huesos']], 'SE ACORTAN Y TIRAN.', 'recordar')],
 [4, mc('¿CÓMO TE SENTÁS BIEN EN LA SILLA?', ['CON LA ESPALDA DERECHA', 'CON LA ESPALDA DOBLADA', 'CON LOS PIES ARRIBA'], 'CON LA ESPALDA DERECHA', 'ASÍ CUIDÁS LA COLUMNA.', 'recordar')],
 [4, mc('PARA LEVANTAR UNA CAJA DEL PISO, ¿QUÉ DOBLÁS?', ['LAS RODILLAS', 'LA ESPALDA', 'LOS CODOS'], 'LAS RODILLAS', 'LA ESPALDA QUEDA DERECHA.', 'aplicar')],
 [4, mc('¿QUÉ CUIDA LOS HUESOS Y LOS MÚSCULOS?', ['JUGAR Y DORMIR BIEN', 'ESTAR QUIETO TODO EL DÍA', 'UNA MOCHILA MUY PESADA'], 'JUGAR Y DORMIR BIEN', 'MOVERSE Y DESCANSAR.', 'analizar')],
 [4, mc('LEO DICE QUE SENTARSE ENCORVADO NO HACE NADA. ¿TIENE RAZÓN?', ['NO, DAÑA LA ESPALDA', 'SÍ, NO PASA NADA', 'NO, HACE CRECER MÁS'], 'NO, DAÑA LA ESPALDA', 'MEJOR DERECHO.', 'error')]]
M['actualizar_preguntas'] = True
json.dump(M, open(R, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
