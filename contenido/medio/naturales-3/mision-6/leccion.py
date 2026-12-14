# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 · Misión 6 (VARIANTE): lección interactiva, carpeta de 4, actividades (4 por nivel) y examen de 13.
Corre DESPUÉS de mision.py (que arma el borrador): python3 mision.py && python3 leccion.py"""
import json, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', '..', '..', 'tools'))
from juegos_actividad import crucigrama
R = os.path.join(AQUI, 'mision-6.json')
M = json.load(open(R, encoding='utf-8'))
def acepta(*ws):
    o = []
    for w in ws: o += [w.upper(), w.lower(), w.capitalize()]
    return list(dict.fromkeys(o))
def T(titulo, d, items, ej, pr): return {'titulo': titulo, 'explicacion': [{'tipo': 'definicion', 'texto': d}, {'tipo': 'lista', 'items': items}], 'ejemplo': ej, 'ejercicio': pr}
def rec(c, d, e): return {'concepto': c, 'definicion': d, 'ejemplo': e}
def it(cons, ops, bien, ayuda): return {'cons': cons, 'ops': ops, 'bien': bien, 'ayuda': ayuda}
L = {}
NEU = {'p': {'r': 'n'}}  # VARIANTE: los motores muestran «zona seca, llanura, selva y montaña alta» para alumnos de otros países
def TN(t, nt, d, nd, items, ej, pr):
    o = T(t, d, items, ej, pr); o['neutro'] = {'titulo': nt, 'explicacion': [{'tipo': 'definicion', 'texto': nd}, {'tipo': 'lista', 'items': items}]}; return o
L['1'] = {'temas': [
 TN('PLANTAS DEL MONTE', 'PLANTAS DE LUGARES SECOS', 'EN EL MONTE CASI NO LLUEVE, ASÍ QUE SUS PLANTAS TIENEN TRUCOS PARA NO QUEDARSE SIN AGUA.', 'EN LAS ZONAS SECAS CASI NO LLUEVE, ASÍ QUE SUS PLANTAS TIENEN TRUCOS PARA NO QUEDARSE SIN AGUA.', ['ALGUNAS LA GUARDAN.', 'OTRAS LA BUSCAN HONDO.', 'OTRAS LA PIERDEN POCO.'], {'motor': 'monte_seco', 'p': {}, 'neutro': NEU}, {'motor': 'monte_seco_x', 'p': {}}),
 TN('PLANTAS DE LA PAMPA', 'PLANTAS DE LA LLANURA', 'LA PAMPA ES UNA LLANURA DONDE LLUEVE BASTANTE Y LA TIERRA ES FÉRTIL: AHÍ GANAN LOS PASTOS.', 'EN LAS LLANURAS DE PASTOS LLUEVE BASTANTE Y LA TIERRA ES FÉRTIL: AHÍ GANAN LOS PASTOS.', ['RAÍCES EN RED.', 'POCOS ÁRBOLES.', 'ALIMENTO DEL GANADO.'], {'motor': 'pastizal', 'p': {}, 'neutro': NEU}, {'motor': 'pastizal_x', 'p': {}, 'neutro': NEU})],
 'recuerda': [{**rec('MONTE', 'ES UN LUGAR SECO, CON POCA LLUVIA, ARBUSTOS Y CACTUS.', 'EL CACTUS Y EL ALGARROBO 🌵.'), 'neutro': {'concepto': 'ZONA SECA'}}, {**rec('PAMPA', 'ES UNA LLANURA CON LLUVIA, BUENA TIERRA Y MUCHOS PASTOS.', 'LAS VACAS COMIENDO PASTO 🌾.'), 'neutro': {'concepto': 'LLANURA DE PASTOS'}}, rec('AHORRAR AGUA', 'LAS PLANTAS DE LUGARES SECOS GUARDAN EL AGUA O LA PIERDEN POCO.', 'EL TALLO GORDO DEL CACTUS 🫙.')]}
L['2'] = {'temas': [
 TN('LOS PISOS DE LA SELVA', 'LOS PISOS DE LA SELVA', 'EN LA SELVA DE MISIONES LLUEVE MUCHÍSIMO; LAS PLANTAS SE ACOMODAN EN PISOS SEGÚN LA LUZ QUE NECESITAN.', 'EN LA SELVA LLUEVE MUCHÍSIMO; LAS PLANTAS SE ACOMODAN EN PISOS SEGÚN LA LUZ QUE NECESITAN.', ['ARRIBA, ÁRBOLES GIGANTES.', 'TREPANDO, ENREDADERAS.', 'ABAJO, HELECHOS.'], {'motor': 'selva_pisos', 'p': {}, 'neutro': NEU}, {'motor': 'selva_pisos_x', 'p': {}}),
 TN('PLANTAS DE LA PUNA', 'PLANTAS DE LA MONTAÑA ALTA', 'EN LA PUNA HACE FRÍO, SOPLA EL VIENTO Y HAY POCA AGUA: LAS PLANTAS TIENEN SUS TRUCOS.', 'EN LO ALTO DE LAS MONTAÑAS HACE FRÍO, SOPLA EL VIENTO Y HAY POCA AGUA: LAS PLANTAS TIENEN SUS TRUCOS.', ['CRECEN BAJITAS.', 'FORMAN MATAS.', 'TIENEN HOJAS CHIQUITAS.'], {'motor': 'puna_frio', 'p': {}, 'neutro': NEU}, {'motor': 'puna_frio_x', 'p': {}})],
 'recuerda': [rec('SELVA', 'ES UN LUGAR CON MUCHA LLUVIA, CALOR Y PLANTAS EN PISOS.', 'LOS HELECHOS EN LA SOMBRA 🌿.'), rec('ENREDADERA', 'ES UNA PLANTA QUE TREPA ENROSCÁNDOSE PARA LLEGAR A LA LUZ.', 'SUBE POR UN TRONCO 〰️.'), {**rec('PUNA', 'ES UN LUGAR MUY ALTO, FRÍO Y CON VIENTO, DE PLANTAS BAJITAS.', 'LAS MATAS PEGADAS AL SUELO 🏔️.'), 'neutro': {'concepto': 'MONTAÑA ALTA'}}]}
L['3'] = {'temas': [
 T('DE LA PLANTA A TU CASA', 'MUCHAS COSAS QUE USAMOS TODOS LOS DÍAS EMPEZARON SIENDO UNA PLANTA EN EL CAMPO O EN EL BOSQUE.', ['EL PAN, DEL TRIGO.', 'LA REMERA, DEL ALGODÓN.', 'LA SILLA, DE UN ÁRBOL.'], {'motor': 'planta_uso', 'p': {}}, {'motor': 'planta_uso_x', 'p': {}}),
 T('CUATRO GRUPOS', 'NINA ORDENA LO QUE NOS DAN LAS PLANTAS SEGÚN PARA QUÉ LO USAMOS.', ['COMIDA Y ROPA.', 'MADERA Y PAPEL.', 'REMEDIOS CASEROS.'], {'motor': 'usos_cajas', 'p': {}}, {'motor': 'usos_cajas_x', 'p': {}})],
 'recuerda': [rec('ALIMENTO', 'MUCHAS COMIDAS VIENEN DE PLANTAS: GRANOS, FRUTAS Y VERDURAS.', 'EL PAN SALE DEL TRIGO 🍞.'), rec('FIBRA', 'ES UN HILITO DE PLANTA CON EL QUE SE HACE ROPA.', 'EL ALGODÓN 👕.'), rec('MADERA', 'ES LO QUE SALE DEL TRONCO DE LOS ÁRBOLES: SIRVE PARA MUEBLES Y PAPEL.', 'UNA SILLA 🪑.')]}
L['4'] = {'temas': [
 T('LAS PARTES DEL ÁRBOL', 'UN ÁRBOL ES UNA PLANTA GRANDE QUE TIENE UN TRONCO DE MADERA BIEN FIRME.', ['ABAJO, LAS RAÍCES.', 'EN EL MEDIO, EL TRONCO.', 'ARRIBA, RAMAS Y COPA.'], {'motor': 'arbol_partes', 'p': {}, 'neutro': NEU}, {'motor': 'arbol_partes_x', 'p': {}}),
 T('REGALOS Y CUIDADOS', 'LOS ÁRBOLES DEL BARRIO NOS AYUDAN TODOS LOS DÍAS; A CAMBIO, NOSOTROS LOS CUIDAMOS.', ['NOS DAN SOMBRA.', 'LIMPIAN EL AIRE.', 'LOS REGAMOS Y NO LOS LASTIMAMOS.'], {'motor': 'arbol_regala', 'p': {}}, {'motor': 'arbol_regala_x', 'p': {}})],
 'recuerda': [rec('ÁRBOL', 'ES UNA PLANTA GRANDE CON UN TRONCO DE MADERA.', 'EL JACARANDÁ DE LA VEREDA 🌳.'), rec('COPA', 'ES LA PARTE DE ARRIBA DEL ÁRBOL, LLENA DE RAMAS Y HOJAS.', 'DA SOMBRA EN VERANO 😎.'), rec('CUIDAR', 'REGAMOS LOS ÁRBOLES Y NO LES CLAVAMOS NADA.', 'UN ARBOLITO CON SU TUTOR 💚.')]}
for k in L: M['niveles'][k]['leccion'] = L[k]
CAR = {
 '1': [('TARJETA 1: ¿PARA QUÉ LE SIRVE AL CACTUS EL TALLO GORDO?', 'aplicar', 'PARA GUARDAR AGUA.', acepta('GUARDAR AGUA', 'PARA GUARDAR AGUA', 'GUARDA AGUA', 'AGUA')),
       ('TARJETA 2: ¿QUÉ PLANTAS CRECEN MÁS EN LA LLANURA?', 'recordar', 'LOS PASTOS.', acepta('PASTOS', 'LOS PASTOS', 'PASTO', 'EL PASTO')),
       ('DIBUJÁ UN CACTUS Y UN PASTO. ESCRIBÍ DÓNDE VIVE CADA UNO.', 'analizar', 'TU DIBUJO.', ['MI DIBUJO']),
       ('LEO DICE QUE TODAS LAS PLANTAS NECESITAN MUCHA AGUA. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: EL CACTUS VIVE CON POCA.', ['NO', 'no', 'No'])],
 '2': [('TARJETA 1: ¿QUÉ HACEN LAS ENREDADERAS PARA LLEGAR A LA LUZ?', 'aplicar', 'TREPAN.', acepta('TREPAN', 'SE ENROSCAN', 'TREPAN POR LOS TRONCOS', 'SUBEN', 'TREPAR')),
       ('TARJETA 2: ¿CÓMO SON LAS PLANTAS DE LO ALTO DE LA MONTAÑA?', 'aplicar', 'BAJITAS.', acepta('BAJITAS', 'SON BAJITAS', 'BAJAS', 'PEGADAS AL SUELO')),
       ('DIBUJÁ LOS PISOS DE LA SELVA: ARRIBA, EN EL MEDIO Y ABAJO.', 'analizar', 'TU DIBUJO.', ['MI DIBUJO']),
       ('LEO DICE QUE EN LO ALTO DE LA MONTAÑA HAY ÁRBOLES GIGANTES. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: CASI NO HAY ÁRBOLES.', ['NO', 'no', 'No'])],
 '3': [('TARJETA 1: ¿DE QUÉ PLANTA SALE EL PAN?', 'aplicar', 'DEL TRIGO.', acepta('TRIGO', 'DEL TRIGO', 'EL TRIGO')),
       ('TARJETA 2: ¿DE QUÉ PLANTA SALE LA REMERA?', 'aplicar', 'DEL ALGODÓN.', acepta('ALGODÓN', 'ALGODON', 'DEL ALGODÓN', 'DEL ALGODON')),
       ('BUSCÁ EN TU CASA TRES COSAS QUE VENGAN DE PLANTAS. ESCRIBILAS.', 'analizar', 'POR EJEMPLO: PAN, MESA, REMERA.', ['MI LISTA']),
       ('LEO DICE QUE EL PAPEL NO VIENE DE LAS PLANTAS. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: VIENE DE LOS ÁRBOLES.', ['NO', 'no', 'No'])],
 '4': [('TARJETA 1: ¿QUÉ PARTE DEL ÁRBOL TOMA EL AGUA?', 'recordar', 'LAS RAÍCES.', acepta('RAÍCES', 'RAICES', 'LAS RAÍCES', 'LAS RAICES', 'RAÍZ', 'RAIZ')),
       ('TARJETA 2: ¿QUÉ NOS DAN LOS ÁRBOLES EN VERANO?', 'aplicar', 'SOMBRA.', acepta('SOMBRA', 'LA SOMBRA')),
       ('ELEGÍ UN ÁRBOL DE TU BARRIO Y DIBUJALO CON SUS PARTES.', 'analizar', 'TU DIBUJO.', ['MI DIBUJO']),
       ('LEO DICE QUE CLAVARLE CLAVOS A UN ÁRBOL NO LE HACE NADA. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: LO LASTIMA.', ['NO', 'no', 'No'])]}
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
A['1'] = [match('[[memorama]] UNÍ CADA TRUCO CON PARA QUÉ SIRVE.', ['🫙 TALLO GORDO', '📍 ESPINAS', '⬇️ RAÍCES LARGAS'], ['GUARDAR AGUA', 'PERDER MENOS AGUA', 'BUSCAR AGUA'], 'TODO ES PARA EL AGUA.', 'aplicar'),
 clas('[[esquema]] ¿LUGAR SECO O LLANURA DE PASTOS?', {'🌵 CACTUS': 'LUGAR SECO', '🌳 ALGARROBO': 'LUGAR SECO', '🌾 PASTOS': 'LLANURA', '🐄 VACAS PASTANDO': 'LLANURA'}, ['LUGAR SECO', 'LLANURA'], 'PENSÁ EN EL AGUA.', 'aplicar'),
 mc('[[comparar]] ¿DÓNDE LLUEVE MÁS?', ['EN LA LLANURA DE PASTOS', 'EN EL LUGAR SECO'], 'EN LA LLANURA DE PASTOS', 'POR ESO HAY PASTOS.', 'analizar'),
 tap('[[error]] LEO HABLÓ DE LAS PLANTAS. TOCÁ EL ERROR.', ['EL CACTUS GUARDA AGUA', 'TODAS LAS PLANTAS NECESITAN MUCHA AGUA', 'EN LA LLANURA HAY PASTOS'], 1, 'EL CACTUS VIVE CON POCA.')]
A['2'] = [orden('[[etapas]] ORDENÁ LOS PISOS DE LA SELVA, DE ABAJO HACIA ARRIBA.', ['🌳 ÁRBOLES ALTÍSIMOS', '🌿 HELECHOS', '〰️ ENREDADERAS'], ['🌿 HELECHOS', '〰️ ENREDADERAS', '🌳 ÁRBOLES ALTÍSIMOS'], 'ARRIBA HAY MÁS LUZ.', 'aplicar'),
 match('[[causas]] UNÍ CADA PROBLEMA DE LA MONTAÑA CON SU TRUCO.', ['🥶 FRÍO', '🌬️ VIENTO', '💧 POCA AGUA'], ['CRECEN BAJITAS', 'FORMAN MATAS', 'HOJAS CHIQUITAS'], 'CADA PROBLEMA, SU TRUCO.', 'analizar'),
 mc('[[comparar]] ¿DÓNDE HAY MÁS PLANTAS?', ['EN LA SELVA', 'EN LO ALTO DE LA MONTAÑA'], 'EN LA SELVA', 'LLUEVE MUCHÍSIMO.', 'analizar'),
 tap('[[error]] LEO HABLÓ DE LAS PLANTAS. TOCÁ EL ERROR.', ['LAS ENREDADERAS TREPAN', 'EN LO ALTO HAY ÁRBOLES GIGANTES', 'LOS HELECHOS VIVEN EN LA SOMBRA'], 1, 'LAS PLANTAS SON BAJITAS.')]
A['3'] = [orden('[[etapas]] ORDENÁ CÓMO SE HACE EL PAN.', ['🍞 PAN', '🌾 TRIGO', '🥣 HARINA'], ['🌾 TRIGO', '🥣 HARINA', '🍞 PAN'], 'DEL CAMPO A LA MESA.', 'aplicar'),
 match('[[memorama]] UNÍ CADA PLANTA CON LO QUE NOS DA.', ['🌸 ALGODÓN', '🌳 ÁRBOL', '🌼 MANZANILLA'], ['ROPA', 'MADERA', 'TÉ CASERO'], 'LAS PLANTAS NOS DAN MUCHO.', 'aplicar'),
 clas('[[esquema]] ¿COMIDA O ROPA?', {'🍎 MANZANA': 'COMIDA', '🍞 PAN': 'COMIDA', '👕 REMERA': 'ROPA', '🧦 MEDIAS DE ALGODÓN': 'ROPA'}, ['COMIDA', 'ROPA'], 'TODO VIENE DE PLANTAS.', 'aplicar'),
 tap('[[error]] LEO HABLÓ DE LAS PLANTAS. TOCÁ EL ERROR.', ['EL PAN SALE DEL TRIGO', 'EL PAPEL NO VIENE DE PLANTAS', 'LA REMERA SALE DEL ALGODÓN'], 1, 'VIENE DE LOS ÁRBOLES.')]
A['4'] = [orden('[[linea]] ORDENÁ LAS PARTES DEL ÁRBOL, DE ABAJO HACIA ARRIBA.', ['🍃 COPA', '〰️ RAÍCES', '🪵 TRONCO', '🌿 RAMAS'], ['〰️ RAÍCES', '🪵 TRONCO', '🌿 RAMAS', '🍃 COPA'], 'CUATRO PARTES.', 'aplicar'),
 mc('[[problema]] UN ARBOLITO DE LA VEREDA ESTÁ SECO EN VERANO. ¿QUÉ HACÉS?', ['LO REGO', 'LE CLAVO UN CARTEL', 'LE ARRANCO LAS RAMAS'], 'LO REGO', 'ASÍ LO CUIDAMOS.', 'analizar'),
 clas('[[esquema]] ¿CUIDA O LASTIMA AL ÁRBOL?', {'💧 REGARLO': 'LO CUIDA', '🌱 PONERLE UN TUTOR': 'LO CUIDA', '🔨 CLAVARLE UN CARTEL': 'LO LASTIMA', '✏️ RAYAR EL TRONCO': 'LO LASTIMA'}, ['LO CUIDA', 'LO LASTIMA'], 'NOS DA SOMBRA: LO CUIDAMOS.', 'aplicar'),
 fb('LEO DICE QUE CLAVARLE CLAVOS A UN ÁRBOL NO LE HACE NADA. ¡NO! LOS CLAVOS LO ___ .', [['LASTIMAN', 'lastiman', 'Lastiman']], 'POR ESO NO LE CLAVAMOS NADA.', 'error')]
cru = crucigrama([('CACTUS', 'GUARDA AGUA EN SU TALLO'), ('PASTOS', 'CRECEN EN LA LLANURA'), ('TRIGO', 'DE ÉL SALE EL PAN'), ('RAICES', 'TOMAN EL AGUA DEL ÁRBOL')], 'COMPLETÁ EL CRUCIGRAMA CON LAS PISTAS.', e='CACTUS, PASTOS, TRIGO Y RAÍCES.', n='recordar')
A['5'] = [mc('[[escape]] ¿QUÉ PLANTA TREPA EN LA SELVA?', ['LA ENREDADERA', 'EL CACTUS', 'EL PASTO'], 'LA ENREDADERA', 'BUSCA LA LUZ.', 'recordar'),
 cru,
 {'t': 'short_answer', 'p': '[[armar:ARBOL:🌳]] PLANTA GRANDE CON TRONCO DE MADERA. ES EL… ARMÁ LA PALABRA.', 'o': {}, 'r': {'acepta': acepta('ARBOL', 'ÁRBOL', 'EL ÁRBOL', 'EL ARBOL')}, 'e': 'NOS DA SOMBRA.', 'n': 'aplicar'},
 mc('¿POR QUÉ LAS PLANTAS DE LA MONTAÑA ALTA SON BAJITAS?', ['POR EL FRÍO Y EL VIENTO', 'POR LA MUCHA LLUVIA', 'POR EL CALOR'], 'POR EL FRÍO Y EL VIENTO', 'PEGADAS AL SUELO.', 'analizar')]
M['act'] = A
M['examen'] = [
 [1, mc('¿PARA QUÉ TIENE EL CACTUS EL TALLO GORDO?', ['PARA GUARDAR AGUA', 'PARA DAR FRUTOS', 'PARA TREPAR'], 'PARA GUARDAR AGUA', 'LLUEVE POCO.', 'recordar')],
 [1, match('UNÍ CADA LUGAR CON SUS PLANTAS.', ['LUGAR SECO', 'LLANURA'], ['CACTUS', 'PASTOS'], 'CADA LUGAR, SUS PLANTAS.', 'aplicar')],
 [1, mc('LEO DICE QUE TODAS LAS PLANTAS NECESITAN MUCHA AGUA. ¿TIENE RAZÓN?', ['NO, EL CACTUS NO', 'SÍ, TODAS IGUAL', 'NO, NINGUNA NECESITA'], 'NO, EL CACTUS NO', 'VIVE CON POCA AGUA.', 'error')],
 [2, orden('ORDENÁ LOS PISOS DE LA SELVA, DE ABAJO HACIA ARRIBA.', ['ÁRBOLES', 'HELECHOS', 'ENREDADERAS'], ['HELECHOS', 'ENREDADERAS', 'ÁRBOLES'], 'ARRIBA HAY MÁS LUZ.', 'aplicar')],
 [2, mc('¿POR QUÉ TREPAN LAS ENREDADERAS?', ['PARA LLEGAR A LA LUZ', 'PARA ESCONDERSE', 'PARA TOMAR AGUA'], 'PARA LLEGAR A LA LUZ', 'SE ENROSCAN.', 'analizar')],
 [2, mc('LEO DICE QUE EN LO ALTO DE LA MONTAÑA HAY ÁRBOLES GIGANTES. ¿TIENE RAZÓN?', ['NO, SON BAJITAS', 'SÍ, ALTÍSIMOS', 'NO, NO HAY NADA'], 'NO, SON BAJITAS', 'POR EL FRÍO Y EL VIENTO.', 'error')],
 [3, clas('¿COMIDA O ROPA?', {'PAN': 'COMIDA', 'MANZANA': 'COMIDA', 'REMERA': 'ROPA', 'MEDIAS': 'ROPA'}, ['COMIDA', 'ROPA'], 'TODO VIENE DE PLANTAS.', 'aplicar')],
 [3, fb('COMPLETÁ: LA REMERA SE HACE CON ___ .', [['ALGODÓN', 'ALGODON', 'algodón', 'algodon']], 'SE HACE HILO.', 'recordar')],
 [3, mc('LEO DICE QUE EL PAPEL NO VIENE DE LAS PLANTAS. ¿TIENE RAZÓN?', ['NO, DE LOS ÁRBOLES', 'SÍ, DE LAS PIEDRAS', 'NO, DEL AGUA'], 'NO, DE LOS ÁRBOLES', 'DE LA MADERA.', 'error')],
 [4, orden('ORDENÁ EL ÁRBOL, DE ABAJO HACIA ARRIBA.', ['COPA', 'RAÍCES', 'TRONCO'], ['RAÍCES', 'TRONCO', 'COPA'], 'CON RAMAS EN EL MEDIO.', 'aplicar')],
 [4, mc('¿QUÉ PARTE DEL ÁRBOL TOMA EL AGUA?', ['LAS RAÍCES', 'LA COPA', 'LAS HOJAS'], 'LAS RAÍCES', 'BAJO LA TIERRA.', 'recordar')],
 [4, mc('¿QUÉ NOS DAN LOS ÁRBOLES?', ['SOMBRA Y AIRE LIMPIO', 'BASURA Y HUMO', 'RUIDO Y CALOR'], 'SOMBRA Y AIRE LIMPIO', 'Y CASA PARA PÁJAROS.', 'analizar')],
 [4, mc('LEO DICE QUE CLAVAR CLAVOS NO LASTIMA AL ÁRBOL. ¿TIENE RAZÓN?', ['NO, LO LASTIMA', 'SÍ, NO LE HACE NADA', 'NO, LO HACE CRECER'], 'NO, LO LASTIMA', 'LO CUIDAMOS.', 'error')]]
M['act']['5'][0]['neutro'] = {'p': '[[escape]] ¿QUÉ PLANTA TREPA EN LA SELVA?'}
M['actualizar_preguntas'] = True
json.dump(M, open(R, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
