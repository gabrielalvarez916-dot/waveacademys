# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 · Misión 4 (VARIANTE): lección interactiva, carpeta de 4, actividades (4 por nivel) y examen de 13.
Corre DESPUÉS de mision.py (que arma el borrador): python3 mision.py && python3 leccion.py"""
import json, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', '..', '..', 'tools'))
from juegos_actividad import crucigrama
R = os.path.join(AQUI, 'mision-4.json')
M = json.load(open(R, encoding='utf-8'))
def acepta(*ws):
    o = []
    for w in ws: o += [w.upper(), w.lower(), w.capitalize()]
    return list(dict.fromkeys(o))
def T(titulo, d, items, ej, pr): return {'titulo': titulo, 'explicacion': [{'tipo': 'definicion', 'texto': d}, {'tipo': 'lista', 'items': items}], 'ejemplo': ej, 'ejercicio': pr}
def rec(c, d, e): return {'concepto': c, 'definicion': d, 'ejemplo': e}
def it(cons, ops, bien, ayuda): return {'cons': cons, 'ops': ops, 'bien': bien, 'ayuda': ayuda}
L = {}
NEU = {'p': {'r': 'n'}}  # VARIANTE: los motores de la pantalla 3 muestran animales de América para alumnos de otros países
L['1'] = {'temas': [
 T('CÓMO ES UN AVE', 'TODAS LAS AVES TIENEN EL CUERPO CUBIERTO DE PLUMAS, DOS ALAS, UN PICO Y DOS PATAS.', ['SUS HUESOS SON LIVIANOS.', 'PONEN HUEVOS CON CÁSCARA.', 'ALGUNAS NO VUELAN.'], {'motor': 'ave_partes', 'p': {}}, {'motor': 'ave_partes_x', 'p': {}}),
 T('CADA PICO, SU COMIDA', 'COMO LAS AVES NO TIENEN DIENTES, LA FORMA DE SU PICO DEPENDE DE LO QUE COMEN.', ['CORTO: SEMILLAS.', 'LARGO: NÉCTAR.', 'CON GANCHO: CARNE.'], {'motor': 'pico_comida', 'p': {}}, {'motor': 'pico_comida_x', 'p': {}})],
 'recuerda': [rec('AVES', 'SON VERTEBRADOS CON PLUMAS, PICO, ALAS Y DOS PATAS.', 'LA PALOMA Y EL PINGÜINO 🐦.'), rec('PICO', 'ES LA BOCA DURA DEL AVE, QUE NO TIENE DIENTES.', 'EL PICO LARGO DEL COLIBRÍ 👄.'), rec('HUEVOS', 'LAS AVES PONEN HUEVOS CON CÁSCARA Y LOS EMPOLLAN.', 'LA GALLINA EN SU NIDO 🥚.')]}
L['2'] = {'temas': [
 T('CÓMO ES UN MAMÍFERO', 'UN MAMÍFERO ES UN ANIMAL PELUDO QUE RESPIRA AIRE; ANTES DE NACER, CRECE ADENTRO DE SU MADRE.', ['DE BEBÉ SE ALIMENTA MAMANDO.', 'EL MURCIÉLAGO VUELA.', 'EL DELFÍN NADA.'], {'motor': 'mamifero_rasgos', 'p': {}}, {'motor': 'mamifero_rasgos_x', 'p': {}}),
 T('LAS CRÍAS', 'CADA CRÍA DE MAMÍFERO TIENE SU NOMBRE, Y TODAS SE ALIMENTAN DE LECHE MIENTRAS SON CHIQUITAS.', ['LA MAMÁ LAS AMAMANTA.', 'LA MAMÁ LAS CUIDA.', 'DESPUÉS CRECEN.'], {'motor': 'cria_leche', 'p': {}}, {'motor': 'cria_leche_x', 'p': {}})],
 'recuerda': [rec('MAMÍFEROS', 'SON VERTEBRADOS CON PELOS CUYAS CRÍAS TOMAN LECHE.', 'EL PERRO Y LA BALLENA 🐕.'), rec('MAMAR', 'ES TOMAR LECHE DE LA MAMÁ.', 'EL TERNERO TOMA LECHE 🍼.'), rec('PERSONAS', 'NOSOTROS TAMBIÉN SOMOS MAMÍFEROS, PORQUE DE BEBÉS TOMAMOS LECHE.', 'UN BEBÉ CON SU MAMÁ 👶.')]}
L['3'] = {'temas': [
 T('POR QUÉ QUEDAN POCOS', 'ALGUNOS ANIMALES ESTÁN EN PELIGRO: QUEDAN TAN POCOS QUE PODRÍAN DESAPARECER.', ['TALAN SU SELVA.', 'QUEMAN SUS CAMPOS.', 'LOS CAZAN O LOS VENDEN.'], {'motor': 'peligro_causas', 'p': {}, 'neutro': NEU}, {'motor': 'peligro_causas_x', 'p': {}}),
 T('CÓMO AYUDARLOS', 'LO QUE HACEMOS LAS PERSONAS PUEDE PONERLOS EN PELIGRO, PERO TAMBIÉN PUEDE SALVARLOS.', ['PARQUES NACIONALES.', 'NO CAZAR NI COMPRARLOS.', 'NO TIRAR BASURA.'], {'motor': 'cuidar_fauna', 'p': {}}, {'motor': 'cuidar_fauna_x', 'p': {}})],
 'recuerda': [{**rec('EN PELIGRO', 'UN ANIMAL ESTÁ EN PELIGRO CUANDO QUEDAN MUY POCOS.', 'EL YAGUARETÉ DE LA SELVA 🐆.'), 'neutro': {'ejemplo': 'EL JAGUAR DE LA SELVA 🐆.'}}, rec('SILVESTRE', 'ES EL ANIMAL QUE VIVE LIBRE EN LA NATURALEZA: NO ES MASCOTA.', 'UN PÁJARO DEL MONTE 🐦.'), rec('PARQUE NACIONAL', 'ES UN LUGAR CUIDADO DONDE NO SE CAZA NI SE TALA.', 'ALLÍ LOS ANIMALES ESTÁN A SALVO 🏞️.')]}
L['4'] = {'temas': [
 T('AVES Y MAMÍFEROS', 'NINA COMPARA LOS DOS GRUPOS MIRANDO SU CUERPO, SU BOCA, SUS CRÍAS Y CÓMO RESPIRAN.', ['PLUMAS O PELOS.', 'PICO O DIENTES.', 'HUEVO O LECHE.'], {'motor': 'comparo_am', 'p': {}}, {'motor': 'comparo_am_x', 'p': {}}),
 T('LAS TRAMPAS', 'ALGUNOS ANIMALES ENGAÑAN POR CÓMO SE MUEVEN; PARA SABER QUÉ SON, HAY QUE MIRAR SU CUERPO.', ['EL MURCIÉLAGO VUELA.', 'EL DELFÍN NADA.', 'LOS DOS SON MAMÍFEROS.'], {'motor': 'casos_raros', 'p': {}}, {'motor': 'casos_raros_x', 'p': {}})],
 'recuerda': [rec('COMPARAR', 'ES BUSCAR EN QUÉ SE PARECEN Y EN QUÉ SON DISTINTOS.', 'PLUMAS O PELOS 🔎.'), rec('EN COMÚN', 'AVES Y MAMÍFEROS TIENEN COLUMNA, PULMONES Y CUERPO CALENTITO.', 'LA PALOMA Y EL PERRO 🦴.'), rec('TRAMPA', 'ES ALGO QUE NOS CONFUNDE, COMO UN MAMÍFERO QUE VUELA.', 'EL MURCIÉLAGO 🦇.')]}
for k in L: M['niveles'][k]['leccion'] = L[k]
CAR = {
 '1': [('PISTA 1: «CUBREN SU CUERPO Y LO ABRIGAN». ¿QUÉ PARTE DEL AVE ES?', 'aplicar', 'LAS PLUMAS.', acepta('PLUMAS', 'LAS PLUMAS')),
       ('PISTA 2: «CON ÉL COME, PORQUE NO TIENE DIENTES». ¿QUÉ PARTE DEL AVE ES?', 'aplicar', 'EL PICO.', acepta('PICO', 'EL PICO')),
       ('UN AVE TIENE EL PICO LARGO Y FINITO. ¿QUÉ COME?', 'analizar', 'NÉCTAR DE LAS FLORES.', acepta('NÉCTAR', 'NECTAR', 'EL NÉCTAR', 'EL NECTAR', 'NÉCTAR DE LAS FLORES', 'NECTAR DE LAS FLORES')),
       ('LEO DICE QUE TODAS LAS AVES VUELAN. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: EL PINGÜINO NO VUELA.', ['NO', 'no', 'No'])],
 '2': [('TARJETA 1: ¿QUÉ TOMA EL TERNERO AL NACER?', 'aplicar', 'LECHE.', acepta('LECHE', 'LA LECHE', 'LECHE DE SU MAMÁ', 'LECHE DE SU MAMA')),
       ('TARJETA 2: LA BALLENA, ¿ES MAMÍFERO O PEZ?', 'aplicar', 'MAMÍFERO.', acepta('MAMÍFERO', 'MAMIFERO', 'ES MAMÍFERO', 'ES MAMIFERO')),
       ('ESCRIBÍ TRES MAMÍFEROS Y EL NOMBRE DE SUS CRÍAS.', 'analizar', 'POR EJEMPLO: VACA Y TERNERO.', ['MI LISTA']),
       ('LEO DICE QUE LA BALLENA ES UN PEZ. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: ES MAMÍFERO.', ['NO', 'no', 'No'])],
 '3': [('TARJETA 1: ¿QUÉ LE PASA AL ANIMAL DE LA SELVA?', 'aplicar', 'TALAN LOS ÁRBOLES DE SU SELVA.', acepta('TALAN LOS ÁRBOLES', 'TALAN LOS ARBOLES', 'TALAN LA SELVA', 'TALAN', 'PIERDE SU CASA', 'CORTAN LOS ÁRBOLES', 'CORTAN LOS ARBOLES')),
       ('TARJETA 2: ¿QUÉ LE PASA AL PÁJARO DEL MONTE?', 'aplicar', 'LO ENCIERRAN EN JAULAS.', acepta('LO ENCIERRAN EN JAULAS', 'LO ENCIERRAN', 'LO ATRAPAN', 'JAULAS', 'LO VENDEN', 'EN JAULAS')),
       ('DIBUJÁ UN ANIMAL EN PELIGRO Y ESCRIBÍ CÓMO PODEMOS CUIDARLO.', 'analizar', 'TU AFICHE.', ['MI AFICHE']),
       ('LEO DICE QUE UN PÁJARO SILVESTRE ES UNA BUENA MASCOTA. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: VIVE LIBRE.', ['NO', 'no', 'No'])],
 '4': [('TARJETA 1: EL MURCIÉLAGO, ¿ES AVE O MAMÍFERO?', 'analizar', 'MAMÍFERO.', acepta('MAMÍFERO', 'MAMIFERO', 'ES MAMÍFERO', 'ES MAMIFERO')),
       ('TARJETA 2: EL PINGÜINO, ¿ES AVE O MAMÍFERO?', 'analizar', 'AVE.', acepta('AVE', 'ES AVE', 'UN AVE', 'ES UN AVE')),
       ('ARMÁ UN CUADRO CON UN AVE Y UN MAMÍFERO: CUERPO, BOCA Y CRÍAS.', 'analizar', 'TU CUADRO.', ['MI CUADRO']),
       ('LEO DICE QUE TODO ANIMAL QUE VUELA ES UN AVE. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: EL MURCIÉLAGO ES MAMÍFERO.', ['NO', 'no', 'No'])]}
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
A['1'] = [match('[[memorama]] UNÍ CADA PICO CON SU COMIDA.', ['🐦 PICO CORTO', '🐦 PICO LARGO', '🦅 PICO CON GANCHO'], ['SEMILLAS', 'NÉCTAR', 'CARNE'], 'CADA PICO SIRVE PARA SU COMIDA.', 'aplicar'),
 ms('¿QUÉ TIENEN TODAS LAS AVES? ELEGÍ TODAS.', ['🪶 PLUMAS', '👄 PICO', '🐾 DOS PATAS', '🦷 DIENTES'], ['🪶 PLUMAS', '👄 PICO', '🐾 DOS PATAS'], 'NO TIENEN DIENTES.', 'recordar'),
 mc('[[comparar]] ¿POR QUÉ LOS HUESOS LIVIANOS AYUDAN A LAS AVES?', ['PARA VOLAR MEJOR', 'PARA NADAR MÁS'], 'PARA VOLAR MEJOR', 'PESAN POCO.', 'analizar'),
 tap('[[error]] LEO HABLÓ DE LAS AVES. TOCÁ EL ERROR.', ['TIENEN PLUMAS', 'TODAS LAS AVES VUELAN', 'PONEN HUEVOS'], 1, 'EL PINGÜINO NO VUELA.')]
A['2'] = [clas('[[esquema]] ¿ES UN MAMÍFERO?', {'🐋 BALLENA': 'SÍ', '🦇 MURCIÉLAGO': 'SÍ', '🦈 TIBURÓN': 'NO', '🐔 GALLINA': 'NO'}, ['SÍ', 'NO'], 'SUS CRÍAS TOMAN LECHE.', 'aplicar'),
 match('[[causas]] UNÍ CADA MAMÁ CON SU CRÍA.', ['🐄 VACA', '🐕 PERRA', '🐎 YEGUA'], ['TERNERO', 'CACHORRO', 'POTRILLO'], 'TODAS TOMAN LECHE.', 'aplicar'),
 fb('LAS CRÍAS DE LOS MAMÍFEROS TOMAN ___ DE SU MAMÁ.', [['LECHE', 'leche', 'Leche']], 'POR ESO SE LLAMAN MAMÍFEROS.', 'recordar'),
 tap('[[error]] LEO HABLÓ DE LOS MAMÍFEROS. TOCÁ EL ERROR.', ['TIENEN PELOS', 'LA BALLENA ES UN PEZ', 'SUS CRÍAS TOMAN LECHE'], 1, 'ES MAMÍFERO.')]
A['3'] = [clas('[[esquema]] ¿AYUDA O PERJUDICA A LOS ANIMALES?', {'🏞️ PARQUE NACIONAL': 'AYUDA', '🌳 PLANTAR ÁRBOLES': 'AYUDA', '🪓 TALAR LA SELVA': 'PERJUDICA', '🪤 COMPRAR UN PÁJARO SILVESTRE': 'PERJUDICA'}, ['AYUDA', 'PERJUDICA'], 'CUIDAR SU LUGAR LOS AYUDA.', 'aplicar'),
 match('[[memorama]] UNÍ CADA PELIGRO CON LO QUE PASA.', ['🪓 TALAR', '🔥 QUEMAR', '🎯 CAZAR'], ['SE QUEDAN SIN SELVA', 'SE QUEMA SU CAMPO', 'MATAN ANIMALES'], 'POR ESO QUEDAN POCOS.', 'analizar'),
 mc('[[problema]] EL YAGUARETÉ PERDIÓ SU SELVA. ¿QUÉ LO AYUDA?', ['UN PARQUE NACIONAL', 'UNA JAULA', 'UNA RUTA NUEVA'], 'UN PARQUE NACIONAL', 'ALLÍ ESTÁ CUIDADO.', 'analizar'),
 tap('[[error]] LEO HABLÓ DE LOS ANIMALES EN PELIGRO. TOCÁ EL ERROR.', ['QUEDAN MUY POCOS', 'UN PÁJARO SILVESTRE ES BUENA MASCOTA', 'LOS PARQUES LOS CUIDAN'], 1, 'VIVE LIBRE.')]
A['3'][2]['neutro'] = {'p': '[[problema]] EL JAGUAR PERDIÓ SU SELVA. ¿QUÉ LO AYUDA?'}
A['4'] = [match('[[memorama]] UNÍ CADA GRUPO CON SU CUERPO.', ['🐦 AVES', '🐕 MAMÍFEROS'], ['PLUMAS Y PICO', 'PELOS Y DIENTES'], 'MIRÁ EL CUERPO.', 'aplicar'),
 clas('[[esquema]] ¿AVE O MAMÍFERO?', {'🦇 MURCIÉLAGO': 'MAMÍFERO', '🐬 DELFÍN': 'MAMÍFERO', '🐧 PINGÜINO': 'AVE', '🐔 GALLINA': 'AVE'}, ['AVE', 'MAMÍFERO'], 'NO TE DEJES ENGAÑAR.', 'analizar'),
 mc('[[comparar]] ¿QUÉ TIENEN EN COMÚN AVES Y MAMÍFEROS?', ['RESPIRAN CON PULMONES', 'TIENEN PLUMAS'], 'RESPIRAN CON PULMONES', 'Y SON VERTEBRADOS.', 'analizar'),
 fb('EL MURCIÉLAGO VUELA, PERO TIENE PELOS: ES UN ___ .', [['MAMÍFERO', 'MAMIFERO', 'mamífero', 'mamifero']], 'SU CRÍA TOMA LECHE.', 'error')]
cru = crucigrama([('PLUMAS', 'CUBREN A LAS AVES'), ('LECHE', 'LA TOMAN LAS CRÍAS DE MAMÍFERO'), ('PICO', 'BOCA DEL AVE, SIN DIENTES'), ('TERNERO', 'CRÍA DE LA VACA')], 'COMPLETÁ EL CRUCIGRAMA CON LAS PISTAS.', e='PLUMAS, LECHE, PICO Y TERNERO.', n='recordar')
A['5'] = [mc('[[escape]] LA BALLENA ES…', ['MAMÍFERO', 'PEZ', 'AVE'], 'MAMÍFERO', 'SU CRÍA TOMA LECHE.', 'recordar'),
 cru,
 {'t': 'short_answer', 'p': '[[armar:AVE:🐦]] TIENE PLUMAS, PICO Y DOS PATAS. ES UN… ARMÁ LA PALABRA.', 'o': {}, 'r': {'acepta': acepta('AVE', 'UN AVE')}, 'e': 'COMO LA PALOMA.', 'n': 'aplicar'},
 mc('¿QUÉ AYUDA A UN ANIMAL EN PELIGRO?', ['CUIDAR SU LUGAR', 'CAZARLO', 'VENDERLO'], 'CUIDAR SU LUGAR', 'ASÍ VUELVEN A SER MÁS.', 'analizar')]
M['act'] = A
M['examen'] = [
 [1, mc('¿QUÉ TIENEN TODAS LAS AVES?', ['PLUMAS Y PICO', 'PELOS Y DIENTES', 'ESCAMAS Y ALETAS'], 'PLUMAS Y PICO', 'Y DOS PATAS.', 'recordar')],
 [1, match('UNÍ CADA PICO CON SU COMIDA.', ['PICO CORTO', 'PICO LARGO', 'PICO CON GANCHO'], ['SEMILLAS', 'NÉCTAR', 'CARNE'], 'SEGÚN LO QUE COMEN.', 'aplicar')],
 [1, mc('LEO DICE QUE TODAS LAS AVES VUELAN. ¿TIENE RAZÓN?', ['NO, EL PINGÜINO NO', 'SÍ, TODAS VUELAN', 'NO, NINGUNA VUELA'], 'NO, EL PINGÜINO NO', 'IGUAL ES UN AVE.', 'error')],
 [2, mc('¿QUÉ TOMAN LAS CRÍAS DE LOS MAMÍFEROS?', ['LECHE', 'NÉCTAR', 'AGUA'], 'LECHE', 'DE SU MAMÁ.', 'recordar')],
 [2, clas('¿ES MAMÍFERO?', {'VACA': 'SÍ', 'MURCIÉLAGO': 'SÍ', 'PALOMA': 'NO', 'TIBURÓN': 'NO'}, ['SÍ', 'NO'], 'PENSÁ EN LA LECHE.', 'aplicar')],
 [2, mc('LEO DICE QUE LA BALLENA ES UN PEZ. ¿TIENE RAZÓN?', ['NO, ES MAMÍFERO', 'SÍ, ES UN PEZ', 'NO, ES UN AVE'], 'NO, ES MAMÍFERO', 'RESPIRA AIRE.', 'error')],
 [3, mc('¿QUÉ PONE EN PELIGRO A LOS ANIMALES?', ['TALAR SU SELVA', 'UN PARQUE NACIONAL', 'NO TIRAR BASURA'], 'TALAR SU SELVA', 'SE QUEDAN SIN CASA.', 'aplicar')],
 [3, fb('COMPLETÁ: UN LUGAR CUIDADO DONDE NO SE CAZA ES UN PARQUE ___ .', [['NACIONAL', 'nacional', 'Nacional']], 'ALLÍ ESTÁN A SALVO.', 'recordar')],
 [3, mc('LEO DICE QUE UN PÁJARO SILVESTRE ES BUENA MASCOTA. ¿TIENE RAZÓN?', ['NO, VIVE LIBRE', 'SÍ, EN UNA JAULA', 'NO, ES PELIGROSO'], 'NO, VIVE LIBRE', 'NO ES MASCOTA.', 'error')],
 [4, clas('¿AVE O MAMÍFERO?', {'PINGÜINO': 'AVE', 'GALLINA': 'AVE', 'DELFÍN': 'MAMÍFERO', 'MURCIÉLAGO': 'MAMÍFERO'}, ['AVE', 'MAMÍFERO'], 'MIRÁ EL CUERPO.', 'analizar')],
 [4, mc('TIENE PELOS Y SU CRÍA TOMA LECHE. ¿QUÉ ES?', ['MAMÍFERO', 'AVE', 'REPTIL'], 'MAMÍFERO', 'COMO EL PERRO.', 'aplicar')],
 [4, mc('¿QUÉ TIENEN EN COMÚN AVES Y MAMÍFEROS?', ['PULMONES', 'PLUMAS', 'PELOS'], 'PULMONES', 'Y SON VERTEBRADOS.', 'analizar')],
 [4, mc('LEO DICE QUE TODO ANIMAL QUE VUELA ES AVE. ¿TIENE RAZÓN?', ['NO, EL MURCIÉLAGO NO', 'SÍ, TODOS SON AVES', 'NO, NINGUNO LO ES'], 'NO, EL MURCIÉLAGO NO', 'ES MAMÍFERO.', 'error')]]
M['actualizar_preguntas'] = True
json.dump(M, open(R, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
