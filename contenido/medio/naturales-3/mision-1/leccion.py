# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 · Misión 1: lección interactiva, carpeta de 4, actividades (4 por nivel) y examen de 13.
Corre DESPUÉS de mision.py (que arma el borrador): python3 mision.py && python3 leccion.py"""
import json, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', '..', '..', 'tools'))
from juegos_actividad import crucigrama
R = os.path.join(AQUI, 'mision-1.json')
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
 T('¿SE PUEDE INVESTIGAR?', 'NINA EMPIEZA POR LO QUE YA SABE Y DESPUÉS ANOTA PREGUNTAS; SOLO SE INVESTIGAN LAS QUE SE PUEDEN PROBAR U OBSERVAR.', ['UN GUSTO NO SE PRUEBA.', 'UNA OPINIÓN TAMPOCO.', 'LO QUE PASA SÍ SE OBSERVA.'], {'motor': 'pregunta_inv', 'p': {}}, {'motor': 'pregunta_inv_x', 'p': {}}),
 T('CREO QUE…', 'ANTES DE PROBAR, NINA ESCRIBE LO QUE CREE QUE VA A PASAR; DESPUÉS LO COMPARA CON LO QUE DE VERDAD PASÓ.', ['PRIMERO LA PREGUNTA.', 'DESPUÉS «CREO QUE…».', 'AL FINAL, LO QUE PASÓ.'], {'motor': 'anticipa_maceta', 'p': {}}, {'motor': 'anticipa_maceta_x', 'p': {}})],
 'recuerda': [rec('PREGUNTA INVESTIGABLE', 'ES UNA PREGUNTA QUE SE RESPONDE OBSERVANDO O PROBANDO.', '¿LA PLANTA BUSCA LA LUZ? 🪴.'), rec('ANTICIPACIÓN', 'ES LO QUE CREEMOS QUE VA A PASAR, ANTES DE PROBAR.', '«CREO QUE SÍ, PORQUE ESTÁ TORCIDA» 💭.'), rec('LO QUE SABEMOS', 'ES EL PUNTO DE PARTIDA PARA INVESTIGAR ALGO NUEVO.', 'LAS PLANTAS NECESITAN LUZ Y AGUA 🌱.')]}
L['2'] = {'temas': [
 T('MIRAR CON LUPA', 'OBSERVAR ES USAR LOS SENTIDOS CON CALMA; CUANDO ALGO ES MUY CHIQUITO, LA LUPA LO MUESTRA MÁS GRANDE.', ['VISTA Y TACTO.', 'OÍDO Y OLFATO.', 'LA LUPA PARA LO PEQUEÑO.'], {'motor': 'lupa_agranda', 'p': {}}, {'motor': 'lupa_agranda_x', 'p': {}}),
 T('EL DIBUJO CIENTÍFICO', 'LO QUE NINA OBSERVA LO GUARDA EN UN DIBUJO ESPECIAL, HECHO CON CUIDADO Y SIN INVENTAR NADA.', ['LLEVA UN TÍTULO.', 'MUESTRA LOS DETALLES.', 'NOMBRA CADA PARTE.'], {'motor': 'dibujo_cient', 'p': {}}, {'motor': 'dibujo_cient_x', 'p': {}})],
 'recuerda': [rec('OBSERVAR', 'ES MIRAR CON MUCHA ATENCIÓN PARA DESCUBRIR DETALLES.', 'LAS PATAS DE LA HORMIGA 🐜.'), rec('LUPA', 'ES UN INSTRUMENTO QUE HACE VER MÁS GRANDE LO PEQUEÑO.', 'LOS NERVIOS DE UNA HOJA 🔍.'), rec('DIBUJO CIENTÍFICO', 'TIENE TÍTULO, DETALLES Y LOS NOMBRES DE LAS PARTES.', 'LA HORMIGA CON SUS ANTENAS ✏️.')]}
L['3'] = {'temas': [
 T('MEDIR CON LA REGLA', 'PARA SABER CUÁNTO MIDE ALGO USAMOS UN INSTRUMENTO; LA REGLA MIDE EL LARGO EN CENTÍMETROS.', ['LA REGLA EMPIEZA EN CERO.', 'SE ANOTA EL NÚMERO Y CM.', 'EL TERMÓMETRO MIDE EL CALOR.'], {'motor': 'medir_regla', 'p': {}}, {'motor': 'medir_regla_x', 'p': {}}),
 T('LA TABLA DE DATOS', 'CADA MEDIDA ANOTADA ES UN DATO; EN UNA TABLA LOS DATOS QUEDAN ORDENADOS Y NO SE PIERDEN.', ['UNA COLUMNA PARA EL DÍA.', 'OTRA PARA LA MEDIDA.', 'UNA FILA POR DÍA.'], {'motor': 'tabla_datos', 'p': {}}, {'motor': 'tabla_datos_x', 'p': {}})],
 'recuerda': [rec('MEDIR', 'ES SABER CUÁNTO MIDE ALGO USANDO UN INSTRUMENTO.', 'LA PLANTA MIDE 5 CM 📏.'), rec('TERMÓMETRO', 'ES EL INSTRUMENTO QUE MIDE SI ALGO ESTÁ FRÍO O CALIENTE.', 'EL AGUA DEL VASO 🌡️.'), rec('DATO', 'ES LO QUE MEDIMOS U OBSERVAMOS, ANOTADO.', 'LUNES: 2 CM 📝.')]}
L['4'] = {'temas': [
 T('EL GRÁFICO DE BARRAS', 'LOS DATOS DE LA TABLA SE PUEDEN DIBUJAR COMO BARRAS; CUANTO MÁS ALTA LA BARRA, MÁS GRANDE EL NÚMERO.', ['ABAJO VAN LOS DÍAS.', 'AL COSTADO, LOS CM.', 'SE COMPARAN LAS ALTURAS.'], {'motor': 'barras_planta', 'p': {}}, {'motor': 'barras_planta_x', 'p': {}}),
 T('EL AFICHE Y LA CONCLUSIÓN', 'PARA CONTARLES A OTROS LO QUE DESCUBRIÓ, NINA ARMA UN AFICHE QUE TERMINA CON LO QUE APRENDIÓ.', ['LA PREGUNTA Y LO QUE CREÍA.', 'LOS DATOS.', 'LA CONCLUSIÓN.'], {'motor': 'afiche_partes', 'p': {}}, {'motor': 'afiche_partes_x', 'p': {}})],
 'recuerda': [rec('GRÁFICO DE BARRAS', 'MUESTRA LOS DATOS CON BARRAS QUE SE COMPARAN POR SU ALTURA.', 'LA BARRA DEL VIERNES ES LA MÁS ALTA 📊.'), rec('CONCLUSIÓN', 'ES LO QUE APRENDIMOS AL TERMINAR DE INVESTIGAR.', '«LAS PLANTAS CRECEN HACIA LA LUZ» 💡.'), rec('COMUNICAR', 'ES CONTARLES A OTROS LO QUE ENCONTRAMOS.', 'EL AFICHE DE NINA 📣.')]}
for k in L: M['niveles'][k]['leccion'] = L[k]
CAR = {
 '1': [('TARJETA 1: «¿EL HIELO SE DERRITE MÁS RÁPIDO AL SOL?». ¿SE PUEDE INVESTIGAR? ESCRIBÍ SÍ O NO.', 'aplicar', 'SÍ: SE PUEDE PROBAR.', ['SÍ', 'sí', 'Sí', 'SI', 'si', 'Si']),
       ('TARJETA 2: «¿CUÁL ES EL COLOR MÁS LINDO?». ¿SE PUEDE INVESTIGAR? ESCRIBÍ SÍ O NO.', 'aplicar', 'NO: ES UN GUSTO.', ['NO', 'no', 'No']),
       ('ESCRIBÍ UNA PREGUNTA QUE PUEDAS PROBAR Y LO QUE CREÉS QUE VA A PASAR.', 'analizar', 'POR EJEMPLO: ¿LA PLANTA SE SECA SIN AGUA? CREO QUE SÍ.', ['MI PREGUNTA']),
       ('NINA DICE QUE UN CIENTÍFICO YA SABE TODAS LAS RESPUESTAS. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: INVESTIGA PARA SABER.', ['NO', 'no', 'No'])],
 '2': [('PISTA 1: NINA QUIERE VER LAS PATAS DE UNA HORMIGA. ¿QUÉ INSTRUMENTO USA?', 'aplicar', 'LA LUPA.', acepta('LUPA', 'LA LUPA', 'UNA LUPA')),
       ('PISTA 2: NINA QUIERE SABER SI UNA HOJA ES ÁSPERA. ¿QUÉ SENTIDO USA?', 'aplicar', 'EL TACTO.', acepta('TACTO', 'EL TACTO', 'LAS MANOS', 'LA MANO')),
       ('MIRÁ UNA HOJA CON ATENCIÓN. HACÉ SU DIBUJO CIENTÍFICO CON TÍTULO Y NOMBRES.', 'analizar', 'TU DIBUJO.', ['MI DIBUJO']),
       ('NINA DICE QUE PARA OBSERVAR ALCANZA CON MIRAR UN SEGUNDO. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: SE MIRA DESPACIO.', ['NO', 'no', 'No'])],
 '3': [('TARJETA 1: QUIERO SABER CUÁNTO CRECIÓ LA PLANTA. ¿QUÉ INSTRUMENTO USO?', 'aplicar', 'LA REGLA.', acepta('REGLA', 'LA REGLA', 'UNA REGLA')),
       ('TARJETA 2: QUIERO SABER SI EL AGUA ESTÁ FRÍA O CALIENTE. ¿QUÉ INSTRUMENTO USO?', 'aplicar', 'EL TERMÓMETRO.', acepta('TERMÓMETRO', 'TERMOMETRO', 'EL TERMÓMETRO', 'EL TERMOMETRO')),
       ('MEDÍ TU LÁPIZ CON LA REGLA, EMPEZANDO EN EL CERO. ANOTÁ CUÁNTO MIDE.', 'analizar', 'POR EJEMPLO: 15 CM.', ['MI MEDIDA']),
       ('NINA DICE QUE LOS DATOS SE RECUERDAN Y NO HACE FALTA ANOTARLOS. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: SE ANOTAN EN UNA TABLA.', ['NO', 'no', 'No'])],
 '4': [('TARJETA 1: LUNES 2 CM, MIÉRCOLES 4 CM, VIERNES 5 CM. ¿QUÉ DÍA LA BARRA ES MÁS ALTA?', 'aplicar', 'EL VIERNES.', acepta('VIERNES', 'EL VIERNES')),
       ('TARJETA 2: «LAS PLANTAS CRECEN HACIA LA LUZ». ¿ES UNA PREGUNTA O UNA CONCLUSIÓN?', 'analizar', 'UNA CONCLUSIÓN.', acepta('CONCLUSIÓN', 'CONCLUSION', 'UNA CONCLUSIÓN', 'UNA CONCLUSION')),
       ('DIBUJÁ UN AFICHE CON TU PREGUNTA, TUS DATOS Y TU CONCLUSIÓN.', 'analizar', 'TU AFICHE.', ['MI AFICHE']),
       ('NINA DICE QUE SI PASÓ OTRA COSA, LA INVESTIGACIÓN SALIÓ MAL. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: TAMBIÉN APRENDEMOS.', ['NO', 'no', 'No'])]}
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
A['1'] = [clas('[[esquema]] ¿SE PUEDE INVESTIGAR?', {'🪴 ¿LA PLANTA BUSCA LA LUZ?': 'SE PUEDE PROBAR', '🧊 ¿EL HIELO SE DERRITE AL SOL?': 'SE PUEDE PROBAR', '🌸 ¿CUÁL ES LA FLOR MÁS LINDA?': 'ES UN GUSTO', '🍎 ¿QUÉ FRUTA ES MÁS RICA?': 'ES UN GUSTO'}, ['SE PUEDE PROBAR', 'ES UN GUSTO'], 'SOLO SE INVESTIGA LO QUE SE PRUEBA.', 'aplicar'),
 orden('[[etapas]] ORDENÁ LA INVESTIGACIÓN DE NINA.', ['🧪 LO PRUEBA', '❓ SE PREGUNTA', '👀 MIRA QUÉ PASÓ', '💭 ANOTA LO QUE CREE'], ['❓ SE PREGUNTA', '💭 ANOTA LO QUE CREE', '🧪 LO PRUEBA', '👀 MIRA QUÉ PASÓ'], 'LA ANTICIPACIÓN VA ANTES DE PROBAR.', 'analizar'),
 fb('LO QUE CREEMOS QUE VA A PASAR, ANTES DE PROBAR, ES UNA ___ .', [['ANTICIPACIÓN', 'ANTICIPACION', 'anticipación', 'anticipacion']], 'SE ESCRIBE CON «CREO QUE…».', 'recordar'),
 tap('[[error]] NINA HABLÓ DE INVESTIGAR. TOCÁ EL ERROR.', ['EMPIEZO POR LO QUE SÉ', 'UN CIENTÍFICO YA SABE TODO', 'HAGO UNA PREGUNTA QUE SE PRUEBA'], 1, 'INVESTIGA PARA SABER.')]
A['2'] = [match('[[memorama]] UNÍ CADA SENTIDO CON LO QUE DESCUBRE.', ['👀 VISTA', '✋ TACTO', '👃 OLFATO'], ['EL COLOR', 'SI ES ÁSPERO', 'EL OLOR'], 'OBSERVAMOS CON LOS SENTIDOS.', 'aplicar'),
 ms('¿QUÉ LLEVA UN DIBUJO CIENTÍFICO? ELEGÍ TODOS.', ['🏷️ TÍTULO', '🔍 DETALLES', '✏️ NOMBRES DE LAS PARTES', '💖 CORAZONES'], ['🏷️ TÍTULO', '🔍 DETALLES', '✏️ NOMBRES DE LAS PARTES'], 'SIN ADORNOS.', 'aplicar'),
 mc('[[comparar]] ¿PARA QUÉ SIRVE LA LUPA?', ['PARA VER MÁS GRANDE LO PEQUEÑO', 'PARA MEDIR EL LARGO DE ALGO'], 'PARA VER MÁS GRANDE LO PEQUEÑO', 'COMO LAS PATAS DE LA HORMIGA.', 'recordar'),
 tap('[[error]] NINA HABLÓ DE OBSERVAR. TOCÁ EL ERROR.', ['USO LOS SENTIDOS', 'ALCANZA CON MIRAR UN SEGUNDO', 'LA LUPA AGRANDA LO PEQUEÑO'], 1, 'SE MIRA DESPACIO.')]
A['3'] = [match('[[causas]] UNÍ CADA INSTRUMENTO CON LO QUE MIDE.', ['📏 REGLA', '🌡️ TERMÓMETRO'], ['CUÁNTO MIDE DE LARGO', 'SI ESTÁ FRÍO O CALIENTE'], 'CADA INSTRUMENTO MIDE ALGO.', 'aplicar'),
 orden('[[etapas]] ORDENÁ CÓMO SE MIDE LA PLANTA.', ['🔢 LEO EL NÚMERO', '📏 APOYO EL CERO EN LA TIERRA', '📝 ANOTO: NÚMERO Y CM', '👀 MIRO DÓNDE LLEGA LA PUNTA'], ['📏 APOYO EL CERO EN LA TIERRA', '👀 MIRO DÓNDE LLEGA LA PUNTA', '🔢 LEO EL NÚMERO', '📝 ANOTO: NÚMERO Y CM'], 'ASÍ SE MIDE BIEN.', 'aplicar'),
 mc('[[problema]] LA TABLA DICE: LUNES 2 CM, VIERNES 6 CM. ¿CUÁNTO CRECIÓ?', ['4 CM', '8 CM', '2 CM'], '4 CM', 'DE 2 A 6 HAY 4.', 'analizar'),
 tap('[[error]] NINA HABLÓ DE LOS DATOS. TOCÁ EL ERROR.', ['LA REGLA EMPIEZA EN CERO', 'LOS DATOS NO HACE FALTA ANOTARLOS', 'LOS DATOS VAN EN UNA TABLA'], 1, 'SE ANOTAN PARA NO OLVIDARLOS.')]
A['4'] = [orden('[[linea]] ORDENÁ EL AFICHE DE ARRIBA ABAJO.', ['💡 CONCLUSIÓN', '❓ PREGUNTA', '📊 DATOS'], ['❓ PREGUNTA', '📊 DATOS', '💡 CONCLUSIÓN'], 'LA CONCLUSIÓN VA AL FINAL.', 'aplicar'),
 mc('[[comparar]] EN UN GRÁFICO DE BARRAS, ¿QUÉ MUESTRA LA BARRA MÁS ALTA?', ['EL NÚMERO MÁS GRANDE', 'EL NÚMERO MÁS CHICO'], 'EL NÚMERO MÁS GRANDE', 'SE COMPARAN LAS ALTURAS.', 'aplicar'),
 clas('[[esquema]] ¿PREGUNTA O CONCLUSIÓN?', {'❓ ¿LA PLANTA BUSCA LA LUZ?': 'PREGUNTA', '❓ ¿EL HIELO SE DERRITE AL SOL?': 'PREGUNTA', '💡 LAS PLANTAS CRECEN HACIA LA LUZ': 'CONCLUSIÓN', '💡 EL SOL DERRITE EL HIELO MÁS RÁPIDO': 'CONCLUSIÓN'}, ['PREGUNTA', 'CONCLUSIÓN'], 'LA CONCLUSIÓN ES LO QUE APRENDIMOS.', 'analizar'),
 fb('SI PASÓ OTRA COSA DE LO QUE CREÍAMOS, IGUAL ___ ALGO NUEVO.', [['APRENDEMOS', 'aprendemos', 'Aprendemos']], 'LA INVESTIGACIÓN NO SALIÓ MAL.', 'error')]
cru = crucigrama([('LUPA', 'AGRANDA LO PEQUEÑO'), ('REGLA', 'MIDE EL LARGO'), ('DATO', 'LO QUE MEDIMOS Y ANOTAMOS'), ('AFICHE', 'CARTEL PARA CONTAR LO QUE ENCONTRAMOS')], 'COMPLETÁ EL CRUCIGRAMA CON LAS PISTAS.', e='LUPA, REGLA, DATO Y AFICHE.', n='recordar')
A['5'] = [mc('[[escape]] ¿QUÉ VA PRIMERO AL INVESTIGAR?', ['LA PREGUNTA', 'LA CONCLUSIÓN', 'EL AFICHE'], 'LA PREGUNTA', 'DESPUÉS VIENE LO DEMÁS.', 'recordar'),
 cru,
 {'t': 'short_answer', 'p': '[[armar:LUPA:🔍]] HACE VER MÁS GRANDE LO PEQUEÑO. ES LA… ARMÁ LA PALABRA.', 'o': {}, 'r': {'acepta': acepta('LUPA', 'LA LUPA')}, 'e': 'SIRVE PARA OBSERVAR.', 'n': 'aplicar'},
 mc('UNA PLANTA MIDE 3 CM EL LUNES Y 7 CM EL VIERNES. ¿QUÉ PASÓ?', ['CRECIÓ 4 CM', 'SE ACHICÓ', 'NO CAMBIÓ'], 'CRECIÓ 4 CM', 'DE 3 A 7 HAY 4.', 'analizar')]
M['act'] = A
M['examen'] = [
 [1, mc('¿CUÁL ES UNA PREGUNTA INVESTIGABLE?', ['¿LA PLANTA SE SECA SIN AGUA?', '¿CUÁL ES LA FLOR MÁS LINDA?', '¿QUÉ COLOR ES MÁS BONITO?'], '¿LA PLANTA SE SECA SIN AGUA?', 'SE PUEDE PROBAR.', 'aplicar')],
 [1, orden('ORDENÁ LA INVESTIGACIÓN.', ['LO PRUEBO', 'ME PREGUNTO', 'ANOTO LO QUE CREO'], ['ME PREGUNTO', 'ANOTO LO QUE CREO', 'LO PRUEBO'], 'LA ANTICIPACIÓN VA ANTES.', 'analizar')],
 [1, mc('NINA DICE QUE UN CIENTÍFICO YA SABE TODO. ¿TIENE RAZÓN?', ['NO, INVESTIGA PARA SABER', 'SÍ, YA LO SABE TODO', 'NO, NO SABE NADA NUNCA'], 'NO, INVESTIGA PARA SABER', 'POR ESO SE PREGUNTA.', 'error')],
 [2, match('UNÍ CADA SENTIDO CON LO QUE DESCUBRE.', ['VISTA', 'TACTO', 'OÍDO'], ['EL COLOR', 'SI ES ÁSPERO', 'EL SONIDO'], 'OBSERVAMOS CON LOS SENTIDOS.', 'aplicar')],
 [2, mc('¿QUÉ USÁS PARA VER LAS PATAS DE UNA HORMIGA?', ['LA LUPA', 'LA REGLA', 'EL TERMÓMETRO'], 'LA LUPA', 'AGRANDA LO PEQUEÑO.', 'aplicar')],
 [2, mc('¿QUÉ NO VA EN UN DIBUJO CIENTÍFICO?', ['ADORNOS', 'DETALLES', 'NOMBRES'], 'ADORNOS', 'SOLO LO QUE OBSERVAMOS.', 'error')],
 [3, mc('¿DÓNDE SE APOYA LA REGLA PARA MEDIR LA PLANTA?', ['EN EL CERO', 'EN EL CINCO', 'EN EL DIEZ'], 'EN EL CERO', 'EN LA TIERRA.', 'aplicar')],
 [3, fb('COMPLETÁ: PARA SABER SI EL AGUA ESTÁ CALIENTE USO EL ___ .', [['TERMÓMETRO', 'TERMOMETRO', 'termómetro', 'termometro']], 'MIDE EL CALOR.', 'recordar')],
 [3, mc('NINA DICE QUE LOS DATOS NO SE ANOTAN. ¿TIENE RAZÓN?', ['NO, VAN EN UNA TABLA', 'SÍ, SE RECUERDAN', 'NO, SE BORRAN'], 'NO, VAN EN UNA TABLA', 'ASÍ NO SE OLVIDAN.', 'error')],
 [4, mc('EN UN GRÁFICO DE BARRAS, LA BARRA MÁS ALTA ES…', ['LA QUE MÁS MIDE', 'LA QUE MENOS MIDE', 'LA DEL PRIMER DÍA'], 'LA QUE MÁS MIDE', 'SE COMPARAN LAS ALTURAS.', 'aplicar')],
 [4, mc('«LAS PLANTAS CRECEN HACIA LA LUZ». ¿QUÉ PARTE DEL AFICHE ES?', ['LA CONCLUSIÓN', 'LA PREGUNTA', 'LOS DATOS'], 'LA CONCLUSIÓN', 'ES LO QUE APRENDIMOS.', 'analizar')],
 [4, clas('¿PREGUNTA O CONCLUSIÓN?', {'¿EL HIELO SE DERRITE AL SOL?': 'PREGUNTA', '¿LA PLANTA BUSCA LA LUZ?': 'PREGUNTA', 'EL SOL DERRITE EL HIELO': 'CONCLUSIÓN', 'LAS PLANTAS NECESITAN AGUA': 'CONCLUSIÓN'}, ['PREGUNTA', 'CONCLUSIÓN'], 'LA PREGUNTA LLEVA ¿?.', 'aplicar')],
 [4, mc('NINA DICE QUE SI PASÓ OTRA COSA, SALIÓ MAL. ¿TIENE RAZÓN?', ['NO, TAMBIÉN APRENDEMOS', 'SÍ, SALIÓ TODO MAL', 'NO, HAY QUE BORRARLO'], 'NO, TAMBIÉN APRENDEMOS', 'IGUAL ES UNA CONCLUSIÓN.', 'error')]]
M['actualizar_preguntas'] = True
json.dump(M, open(R, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
