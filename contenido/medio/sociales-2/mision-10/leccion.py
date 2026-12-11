# -*- coding: utf-8 -*-
"""Ciencias Sociales 2 · Misión 10: lección interactiva, carpeta de 4, actividades (4 por nivel) y examen de 13.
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
 T('PALABRAS PARA PREGUNTAR', 'PARA CONOCER EL PASADO HACEMOS PREGUNTAS QUE EMPIEZAN CON PALABRAS CLAVE: DÓNDE, CUÁNDO, QUIÉN, CÓMO Y QUÉ.', ['DÓNDE: UN LUGAR.', 'CUÁNDO: UN MOMENTO.', 'QUIÉN: UNA PERSONA.'], {'motor': 'preguntas_test', 'p': {}}, {'motor': 'preguntas_test_x', 'p': {}}),
 T('LA ENTREVISTA', 'EN UNA ENTREVISTA LOLA PREPARA PREGUNTAS, ESCUCHA AL ABUELO SIN INTERRUMPIR Y ANOTA SU TESTIMONIO.', ['PRIMERO PREPARA.', 'DESPUÉS ESCUCHA Y ANOTA.', 'AL FINAL LO CUENTA.'], {'motor': 'entrevista_abuelo', 'p': {}}, {'motor': 'entrevista_abuelo_x', 'p': {}})],
 'recuerda': [rec('TESTIMONIO', 'ES LO QUE CUENTA UNA PERSONA QUE VIVIÓ ALGO.', 'EL ABUELO CUENTA SU INFANCIA 👴.'), rec('PASADO', 'ES TODO LO QUE YA PASÓ, HACE POCO O HACE MUCHO.', 'CUANDO EL ABUELO ERA CHICO ⏳.'), rec('ENTREVISTA', 'ES HACER PREGUNTAS, ESCUCHAR LAS RESPUESTAS Y ANOTARLAS.', 'LOLA CON SU MICRÓFONO 🎤.')]}
L['2'] = {'temas': [
 T('LA FOTO COMO FUENTE', 'UNA FUENTE ES CUALQUIER COSA QUE NOS AYUDA A SABER CÓMO ERA LA VIDA ANTES; UNA FOTO VIEJA ES UNA.', ['MUCHAS SON EN BLANCO Y NEGRO.', 'TIENEN DETALLES PARA MIRAR.', 'LAS CUIDAMOS.'], {'motor': 'fuente_foto', 'p': {}}, {'motor': 'fuente_foto_x', 'p': {}}),
 T('LEER LAS PISTAS', 'CADA DETALLE DE UNA FOTO VIEJA NOS DICE ALGO: CÓMO ERAN LAS CALLES, LA ROPA O LA FORMA DE VIAJAR.', ['TIERRA: NO HABÍA ASFALTO.', 'CARRO: ASÍ SE VIAJABA.', 'SOMBRERO: ROPA DE ESA ÉPOCA.'], {'motor': 'foto_pistas', 'p': {}}, {'motor': 'foto_pistas_x', 'p': {}})],
 'recuerda': [rec('FUENTE', 'ES ALGO QUE NOS DA PISTAS DEL PASADO.', 'UNA FOTO VIEJA 📷.'), rec('FOTO ANTIGUA', 'MUESTRA CÓMO ERAN LAS COSAS HACE MUCHO.', 'EN BLANCO Y NEGRO ⚫.'), rec('PISTA', 'ES UN DETALLE QUE NOS AYUDA A DESCUBRIR.', 'UN CARRO CON CABALLO 🐴.')]}
L['3'] = {'temas': [
 T('OBJETOS DEL BAÚL', 'LOS OBJETOS ANTIGUOS SON FUENTES: NOS MUESTRAN CÓMO HACÍA LA GENTE LAS TAREAS DE TODOS LOS DÍAS.', ['LA PLANCHA SE CALENTABA CON BRASAS.', 'EL TELÉFONO TENÍA UN DISCO.', 'HOY USAMOS OTRAS COSAS.'], {'motor': 'objeto_antiguo', 'p': {}}, {'motor': 'objeto_antiguo_x', 'p': {}}),
 T('DE VISITA AL MUSEO', 'EN EL MUSEO SE GUARDAN OBJETOS MUY VIEJOS PARA QUE TODOS PUEDAN VERLOS Y APRENDER DE ELLOS.', ['MIRAMOS Y LEEMOS.', 'PREGUNTAMOS A LA GUÍA.', 'NO TOCAMOS NADA.'], {'motor': 'museo_cuidar', 'p': {}}, {'motor': 'museo_cuidar_x', 'p': {}})],
 'recuerda': [rec('OBJETO ANTIGUO', 'NOS CUENTA CÓMO SE VIVÍA ANTES.', 'EL TELÉFONO DE DISCO ☎️.'), rec('MUSEO', 'ES DONDE SE GUARDAN Y SE MUESTRAN OBJETOS.', 'LAS VITRINAS DEL MUSEO 🏛️.'), rec('CUIDAR', 'NO TOCAMOS LOS OBJETOS PARA QUE DUREN MUCHO.', 'SOLO LOS MIRAMOS 👀.')]}
L['4'] = {'temas': [
 T('LÍNEA DE TIEMPO', 'EN UNA LÍNEA DE TIEMPO PONEMOS EN ORDEN LO DE LOS ABUELOS, LO DE LOS PAPÁS Y LO DE HOY.', ['DE LA CARTA AL CELULAR.', 'DE LA PLUMA A LA COMPU.', 'DE LA RADIO A LOS AURICULARES.'], {'motor': 'linea_epocas', 'p': {}}, {'motor': 'linea_epocas_x', 'p': {}}),
 T('LA ESCUELA ANTES Y HOY', 'AL COMPARAR LA ESCUELA DEL ABUELO CON LA NUESTRA VEMOS COSAS QUE CAMBIARON Y OTRAS QUE NO.', ['CAMBIÓ CÓMO ESCRIBIMOS.', 'SIGUE EL RECREO.', 'SIGUE EL GUARDAPOLVO.'], {'motor': 'antes_hoy_esc', 'p': {}}, {'motor': 'antes_hoy_esc_x', 'p': {}})],
 'recuerda': [rec('COMPARAR', 'ES VER EN QUÉ SE PARECEN Y EN QUÉ NO DOS COSAS.', 'LA ESCUELA DE ANTES Y LA DE HOY 🏫.'), rec('ÉPOCA', 'ES UN TIEMPO DE LA HISTORIA.', 'CUANDO LOS ABUELOS ERAN CHICOS ⏳.'), rec('LÍNEA DE TIEMPO', 'ORDENA LAS COSAS DE LA MÁS VIEJA A LA MÁS NUEVA.', 'CARTA, TELÉFONO, CELULAR 📱.')]}
for k in L: M['niveles'][k]['leccion'] = L[k]
CAR = {
 '1': [('LOLA QUIERE SABER EL LUGAR DONDE JUGABA EL ABUELO. COMPLETÁ: «¿___ JUGABAS?»', 'aplicar', 'DÓNDE.', acepta('DÓNDE', 'DONDE', '¿DÓNDE?')),
       ('LOLA QUIERE SABER CÓMO ERA LA MAESTRA DEL ABUELO. COMPLETÁ: «¿___ ERA TU MAESTRA?»', 'aplicar', 'CÓMO.', acepta('CÓMO', 'COMO', '¿CÓMO?')),
       ('ESCRIBÍ UNA PREGUNTA PARA HACERLE A UN ABUELO O UNA ABUELA.', 'analizar', 'POR EJEMPLO: ¿A QUÉ JUGABAS?', ['MI RESPUESTA']),
       ('LOLA DICE QUE LOS ABUELOS NO SABEN NADA DEL PASADO. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO. LO VIVIERON.', ['NO', 'no', 'No'])],
 '2': [('TARJETA: «UNA FOTO EN BLANCO Y NEGRO CON UNA CALLE DE TIERRA Y UN CARRO». ¿ES VIEJA O NUEVA?', 'aplicar', 'VIEJA.', acepta('VIEJA', 'ES VIEJA', 'ANTIGUA')),
       ('TARJETA: «UNA FOTO DE COLORES CON AUTOS Y CELULARES». ¿ES VIEJA O NUEVA?', 'aplicar', 'NUEVA.', acepta('NUEVA', 'ES NUEVA')),
       ('PEDÍ EN CASA UNA FOTO VIEJA. ESCRIBÍ UNA PISTA QUE VES.', 'analizar', 'POR EJEMPLO: LA ROPA ERA DISTINTA.', ['MI RESPUESTA']),
       ('LOLA DICE QUE LAS FOTOS VIEJAS NO SIRVEN PARA NADA. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO. SON FUENTES.', ['NO', 'no', 'No'])],
 '3': [('PISTA: «SE GIRABA UN DISCO CON EL DEDO PARA LLAMAR». ¿QUÉ OBJETO ES?', 'aplicar', 'EL TELÉFONO DE DISCO.', acepta('TELÉFONO DE DISCO', 'TELEFONO DE DISCO', 'TELÉFONO', 'TELEFONO', 'EL TELÉFONO DE DISCO', 'EL TELÉFONO')),
       ('PISTA: «SE CALENTABA CON BRASAS PARA PLANCHAR LA ROPA». ¿QUÉ OBJETO ES?', 'aplicar', 'LA PLANCHA DE HIERRO.', acepta('PLANCHA DE HIERRO', 'PLANCHA', 'LA PLANCHA', 'LA PLANCHA DE HIERRO', 'PLANCHA A CARBÓN')),
       ('¿HAY ALGÚN OBJETO VIEJO EN TU CASA? DIBUJALO Y ESCRIBÍ PARA QUÉ SERVÍA.', 'analizar', 'POR EJEMPLO: UNA RADIO PARA ESCUCHAR NOTICIAS.', ['MI DIBUJO']),
       ('LOLA DICE QUE EN EL MUSEO SE PUEDEN TOCAR TODOS LOS OBJETOS. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO. SE MIRAN Y SE CUIDAN.', ['NO', 'no', 'No'])],
 '4': [('TARJETA: «ESCRIBIR CON PLUMA Y TINTA». ¿ES DE ANTES O DE HOY?', 'aplicar', 'DE ANTES.', acepta('ANTES', 'DE ANTES')),
       ('TARJETA: «MANDAR UN MENSAJE POR CELULAR». ¿ES DE ANTES O DE HOY?', 'aplicar', 'DE HOY.', acepta('HOY', 'DE HOY')),
       ('ESCRIBÍ ALGO DE TU ESCUELA QUE SIGUE IGUAL QUE EN LA ÉPOCA DEL ABUELO.', 'analizar', 'POR EJEMPLO: EL RECREO.', ['MI RESPUESTA']),
       ('LOLA DICE QUE TODO CAMBIÓ DESDE LA ÉPOCA DEL ABUELO. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO. ALGUNAS COSAS SIGUEN IGUAL.', ['NO', 'no', 'No'])]}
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
A['1'] = [match('[[memorama]] UNÍ CADA PALABRA CON LO QUE PREGUNTA.', ['📍 ¿DÓNDE?', '⏰ ¿CUÁNDO?', '🧑 ¿QUIÉN?'], ['UN LUGAR', 'UN MOMENTO', 'UNA PERSONA'], 'SON PALABRAS PARA PREGUNTAR.', 'aplicar'),
 orden('[[etapas]] ORDENÁ LA ENTREVISTA DE LOLA.', ['✍️ ANOTA', '📝 PREPARA LAS PREGUNTAS', '🎤 PREGUNTA', '👂 ESCUCHA'], ['📝 PREPARA LAS PREGUNTAS', '🎤 PREGUNTA', '👂 ESCUCHA', '✍️ ANOTA'], 'ASÍ SE HACE UNA ENTREVISTA.', 'aplicar'),
 fb('LO QUE CUENTA UNA PERSONA QUE VIVIÓ ALGO ES UN ___ .', [['TESTIMONIO']], 'COMO EL DEL ABUELO.', 'recordar'),
 tap('[[error]] LOLA HABLÓ DE LA ENTREVISTA. TOCÁ EL ERROR.', ['PREGUNTO DÓNDE VIVÍA', 'INTERRUMPO TODO EL TIEMPO', 'ANOTO LO QUE ME CUENTA'], 1, 'SE ESCUCHA SIN INTERRUMPIR.')]
A['2'] = [clas('[[esquema]] ¿FOTO VIEJA O NUEVA?', {'⚫ EN BLANCO Y NEGRO': 'VIEJA', '🐴 CON UN CARRO': 'VIEJA', '📱 CON CELULARES': 'NUEVA', '🚗 CON AUTOS MODERNOS': 'NUEVA'}, ['VIEJA', 'NUEVA'], 'LOS DETALLES DAN PISTAS.', 'aplicar'),
 match('[[causas]] UNÍ CADA PISTA CON LO QUE NOS DICE.', ['🛤️ CALLE DE TIERRA', '🐴 CARRO CON CABALLO', '🎩 SOMBRERO'], ['NO HABÍA ASFALTO', 'ASÍ SE VIAJABA', 'ROPA DE LA ÉPOCA'], 'CADA DETALLE CUENTA ALGO.', 'analizar'),
 mc('[[comparar]] ¿QUÉ ES UNA FOTO VIEJA PARA CONOCER EL PASADO?', ['UNA FUENTE', 'UN JUGUETE'], 'UNA FUENTE', 'NOS DA PISTAS.', 'recordar'),
 tap('[[error]] LOLA HABLÓ DE LAS FOTOS. TOCÁ EL ERROR.', ['LAS FOTOS VIEJAS SON FUENTES', 'LAS FOTOS VIEJAS NO SIRVEN PARA NADA', 'MUCHAS SON EN BLANCO Y NEGRO'], 1, 'SON FUENTES DEL PASADO.')]
A['3'] = [match('[[memorama]] UNÍ CADA OBJETO VIEJO CON EL DE HOY.', ['☎️ TELÉFONO DE DISCO', '⌨️ MÁQUINA DE ESCRIBIR', '🔥 PLANCHA DE HIERRO'], ['CELULAR', 'COMPUTADORA', 'PLANCHA ELÉCTRICA'], 'LOS OBJETOS CAMBIARON.', 'aplicar'),
 clas('¿SE HACE EN EL MUSEO?', {'👀 MIRAR CON ATENCIÓN': 'SE HACE', '🏷️ LEER EL CARTELITO': 'SE HACE', '✋ TOCAR TODO': 'NO SE HACE', '🏃 CORRER': 'NO SE HACE'}, ['SE HACE', 'NO SE HACE'], 'ASÍ CUIDAMOS LOS OBJETOS.', 'aplicar'),
 mc('[[comparar]] ¿POR QUÉ NO SE TOCAN LOS OBJETOS DEL MUSEO?', ['PARA QUE DUREN MUCHO', 'PORQUE QUEMAN'], 'PARA QUE DUREN MUCHO', 'SON MUY VIEJOS Y SE CUIDAN.', 'analizar'),
 tap('[[error]] LOLA HABLÓ DEL MUSEO. TOCÁ EL ERROR.', ['EN EL MUSEO MIRAMOS', 'EN EL MUSEO TOCAMOS TODO', 'LE PREGUNTAMOS A LA GUÍA'], 1, 'SE MIRA Y SE CUIDA.')]
A['4'] = [orden('[[secuencia]] ORDENÁ DEL MÁS VIEJO AL MÁS NUEVO.', ['📱 CELULAR', '✉️ CARTA', '☎️ TELÉFONO FIJO'], ['✉️ CARTA', '☎️ TELÉFONO FIJO', '📱 CELULAR'], 'ASÍ CAMBIÓ LA FORMA DE COMUNICARNOS.', 'aplicar'),
 clas('[[esquema]] ¿CAMBIÓ O SIGUE IGUAL?', {'✒️ PLUMA ➜ 💻 COMPU': 'CAMBIÓ', '✉️ CARTA ➜ 📱 MENSAJE': 'CAMBIÓ', '⚽ EL RECREO': 'SIGUE IGUAL', '🥼 EL GUARDAPOLVO': 'SIGUE IGUAL'}, ['CAMBIÓ', 'SIGUE IGUAL'], 'ALGO CAMBIÓ Y ALGO NO.', 'analizar'),
 match('[[causas]] UNÍ LO DE ANTES CON LO DE HOY.', ['✒️ PLUMA Y TINTA', '✉️ CARTA', '📻 RADIO'], ['COMPUTADORA', 'MENSAJE', 'AURICULARES'], 'ESO CAMBIÓ CON EL TIEMPO.', 'aplicar'),
 fb('UNA LÍNEA DE ___ ORDENA LAS COSAS DE LA MÁS VIEJA A LA MÁS NUEVA.', [['TIEMPO']], 'ABUELOS, PAPÁS, HOY.', 'recordar')]
cru = crucigrama([('FOTO', 'FUENTE CON IMAGEN'), ('MUSEO', 'GUARDA OBJETOS ANTIGUOS'), ('PASADO', 'LO QUE YA PASÓ'), ('DISCO', 'LO TENÍA EL TELÉFONO VIEJO')], 'COMPLETÁ EL CRUCIGRAMA CON LAS PISTAS.', e='FOTO, MUSEO, PASADO Y DISCO.', n='recordar')
A['5'] = [mc('[[escape]] ¿QUÉ ES UN TESTIMONIO?', ['LO QUE CUENTA QUIEN LO VIVIÓ', 'UN OBJETO NUEVO', 'UNA CALLE'], 'LO QUE CUENTA QUIEN LO VIVIÓ', 'COMO EL DEL ABUELO.', 'recordar'),
 cru,
 {'t': 'short_answer', 'p': '[[armar:TINTA:✒️]] CON PLUMA Y… ESCRIBÍA EL ABUELO. ARMÁ LA PALABRA.', 'o': {}, 'r': {'acepta': acepta('TINTA', 'LA TINTA')}, 'e': 'ERA LA FORMA DE ESCRIBIR ANTES.', 'n': 'aplicar'},
 mc('¿POR QUÉ SIRVEN LAS FOTOS Y LOS OBJETOS VIEJOS?', ['PARA CONOCER EL PASADO', 'PARA TIRARLOS', 'PARA NADA'], 'PARA CONOCER EL PASADO', 'SON FUENTES.', 'analizar')]
M['act'] = A
M['examen'] = [
 [1, mc('¿QUÉ ES UN TESTIMONIO?', ['LO QUE CUENTA QUIEN LO VIVIÓ', 'UN JUGUETE DEL RECREO', 'UNA FOTO DE COLORES'], 'LO QUE CUENTA QUIEN LO VIVIÓ', 'COMO EL ABUELO JUAN.', 'recordar')],
 [1, match('UNÍ CADA PALABRA CON LO QUE PREGUNTA.', ['¿DÓNDE?', '¿CUÁNDO?', '¿QUIÉN?'], ['UN LUGAR', 'UN MOMENTO', 'UNA PERSONA'], 'SON PALABRAS PARA PREGUNTAR.', 'aplicar')],
 [1, mc('LOLA DICE QUE LOS ABUELOS NO SABEN NADA DEL PASADO. ¿TIENE RAZÓN?', ['NO, LO VIVIERON', 'SÍ, NO SABEN', 'NO, SOLO SABEN DE HOY'], 'NO, LO VIVIERON', 'SU TESTIMONIO NOS ENSEÑA.', 'error')],
 [2, mc('UNA FOTO EN BLANCO Y NEGRO CON UN CARRO. ¿CÓMO ES?', ['VIEJA', 'NUEVA', 'DE HOY'], 'VIEJA', 'TIENE PISTAS DE ANTES.', 'aplicar')],
 [2, fb('COMPLETÁ: ALGO QUE NOS DA PISTAS DEL PASADO ES UNA ___ .', [['FUENTE']], 'COMO UNA FOTO VIEJA.', 'recordar')],
 [2, mc('LOLA DICE QUE LAS FOTOS VIEJAS NO SIRVEN. ¿QUÉ LE DECÍS?', ['QUE SON FUENTES', 'QUE TIENE RAZÓN', 'QUE HAY QUE TIRARLAS'], 'QUE SON FUENTES', 'NOS CUENTAN CÓMO ERA TODO.', 'error')],
 [3, mc('PISTA: «SE GIRABA UN DISCO PARA LLAMAR». ¿QUÉ ES?', ['TELÉFONO DE DISCO', 'CELULAR', 'RADIO'], 'TELÉFONO DE DISCO', 'ES UN OBJETO ANTIGUO.', 'aplicar')],
 [3, ms('¿QUÉ HACEMOS EN EL MUSEO? ELEGÍ TODOS.', ['MIRAR', 'LEER EL CARTELITO', 'TOCAR TODO', 'CORRER'], ['MIRAR', 'LEER EL CARTELITO'], 'ASÍ CUIDAMOS LOS OBJETOS.', 'aplicar')],
 [3, mc('LOLA DICE QUE EN EL MUSEO SE TOCA TODO. ¿TIENE RAZÓN?', ['NO, SE MIRA Y SE CUIDA', 'SÍ, SE TOCA TODO', 'NO, NO SE ENTRA'], 'NO, SE MIRA Y SE CUIDA', 'ASÍ LOS OBJETOS DURAN.', 'error')],
 [4, orden('ORDENÁ DEL MÁS VIEJO AL MÁS NUEVO.', ['CELULAR', 'CARTA', 'TELÉFONO FIJO'], ['CARTA', 'TELÉFONO FIJO', 'CELULAR'], 'ES UNA LÍNEA DE TIEMPO.', 'aplicar')],
 [4, mc('ESCRIBIR CON PLUMA Y TINTA. ¿ES DE ANTES O DE HOY?', ['DE ANTES', 'DE HOY', 'DE MAÑANA'], 'DE ANTES', 'HOY USAMOS LÁPIZ Y COMPU.', 'aplicar')],
 [4, mc('¿QUÉ SIGUE IGUAL EN LA ESCUELA DESDE LA ÉPOCA DEL ABUELO?', ['EL RECREO', 'LA PLUMA Y LA TINTA', 'LAS CARTAS EN PAPEL'], 'EL RECREO', 'TAMBIÉN EL GUARDAPOLVO.', 'analizar')],
 [4, mc('LOLA DICE QUE TODO CAMBIÓ DESDE LA ÉPOCA DEL ABUELO. ¿TIENE RAZÓN?', ['NO, ALGO SIGUE IGUAL', 'SÍ, TODO CAMBIÓ', 'NO, NADA CAMBIÓ'], 'NO, ALGO SIGUE IGUAL', 'COMO EL RECREO.', 'error')]]
M['actualizar_preguntas'] = True
json.dump(M, open(R, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
