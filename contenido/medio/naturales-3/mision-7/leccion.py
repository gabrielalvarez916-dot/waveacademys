# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 · Misión 7: lección interactiva, carpeta de 4, actividades (4 por nivel) y examen de 13.
Corre DESPUÉS de mision.py (que arma el borrador): python3 mision.py && python3 leccion.py"""
import json, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', '..', '..', 'tools'))
from juegos_actividad import crucigrama
R = os.path.join(AQUI, 'mision-7.json')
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
 T('¿FABRICA O COME?', 'TODOS LOS SERES VIVOS NECESITAN ALIMENTO, PERO NO TODOS LO CONSIGUEN DE LA MISMA MANERA.', ['LAS PLANTAS LO FABRICAN.', 'LOS ANIMALES LO COMEN.', 'NOSOTROS TAMBIÉN COMEMOS.'], {'motor': 'productor_consumidor', 'p': {}}, {'motor': 'productor_consumidor_x', 'p': {}}),
 T('LA FÁBRICA VERDE', 'LAS HOJAS DE LA PLANTA SON COMO UNA FÁBRICA: JUNTAN LO QUE NECESITAN Y PREPARAN SU COMIDA.', ['USAN LA LUZ DEL SOL.', 'TOMAN AGUA Y AIRE.', 'SIN LUZ, NO HAY ALIMENTO.'], {'motor': 'luz_alimento', 'p': {}}, {'motor': 'luz_alimento_x', 'p': {}})],
 'recuerda': [rec('PRODUCTORES', 'SON LOS SERES VIVOS QUE FABRICAN SU PROPIO ALIMENTO: LAS PLANTAS.', 'EL PASTO Y EL ÁRBOL 🌱.'), rec('CONSUMIDORES', 'SON LOS SERES VIVOS QUE COMEN A OTROS: LOS ANIMALES.', 'LA VACA Y EL ZORRO 🍽️.'), rec('LUZ DEL SOL', 'LA PLANTA LA NECESITA, CON AGUA Y AIRE, PARA FABRICAR SU ALIMENTO.', 'LA PLANTA DE LA VENTANA ☀️.')]}
L['2'] = {'temas': [
 T('¿QUÉ COME CADA UNO?', 'LOS CONSUMIDORES SE AGRUPAN SEGÚN LO QUE COMEN: SOLO PLANTAS, SOLO ANIMALES O DE TODO.', ['HERBÍVOROS: PLANTAS.', 'CARNÍVOROS: ANIMALES.', 'OMNÍVOROS: DE TODO.'], {'motor': 'dieta_tipo', 'p': {}}, {'motor': 'dieta_tipo_x', 'p': {}}),
 T('LA PISTA DE LOS DIENTES', 'MIRANDO LA BOCA DE UN ANIMAL PODEMOS ADIVINAR QUÉ TIPO DE COMIDA PREFIERE.', ['PLANOS PARA MOLER.', 'FILOSOS PARA DESGARRAR.', 'LOS DOS: COMEN DE TODO.'], {'motor': 'dientes_dieta', 'p': {}}, {'motor': 'dientes_dieta_x', 'p': {}})],
 'recuerda': [rec('HERBÍVORO', 'ES EL ANIMAL QUE COME SOLO PLANTAS.', 'LA VACA 🐄.'), rec('CARNÍVORO', 'ES EL ANIMAL QUE COME OTROS ANIMALES.', 'EL LEÓN 🦁.'), rec('OMNÍVORO', 'ES EL ANIMAL QUE COME PLANTAS Y ANIMALES.', 'LAS PERSONAS Y EL OSO 🐻.')]}
L['3'] = {'temas': [
 T('PASO A PASO', 'PARA ARMAR UNA CADENA ALIMENTARIA SE PONE PRIMERO A UNA PLANTA Y DESPUÉS A QUIEN SE LA COME.', ['EL PRIMER ESLABÓN ES UN PRODUCTOR.', 'DESPUÉS, QUIEN LO COME.', 'Y ASÍ SIGUE.'], {'motor': 'cadena_armar', 'p': {}}, {'motor': 'cadena_armar_x', 'p': {}}),
 T('HACIA DÓNDE VA LA FLECHA', 'ENTRE DOS ESLABONES SE DIBUJA UNA FLECHA QUE INDICA HACIA DÓNDE VIAJA EL ALIMENTO.', ['SALE DEL QUE ES COMIDO.', 'LLEGA AL QUE COME.', 'AL REVÉS ESTÁ MAL.'], {'motor': 'flecha_sentido', 'p': {}}, {'motor': 'flecha_sentido_x', 'p': {}})],
 'recuerda': [rec('CADENA ALIMENTARIA', 'ES UN DIBUJO QUE MUESTRA QUIÉN COME A QUIÉN.', 'PASTO ➜ CONEJO ➜ ZORRO 🔗.'), rec('ESLABÓN', 'ES CADA SER VIVO DE LA CADENA.', 'LA ORUGA ES UN ESLABÓN 🐛.'), rec('FLECHA', 'VA DEL SER VIVO QUE ES COMIDO AL QUE LO COME.', 'HOJA ➜ ORUGA ➡️.')]}
L['4'] = {'temas': [
 T('SI FALTA UNO', 'EN UNA CADENA, CADA SER VIVO NECESITA AL OTRO: SI DESAPARECE UNO, LOS DEMÁS TAMBIÉN CAMBIAN.', ['SIN PASTO, POCOS CONEJOS.', 'SIN ZORROS, DEMASIADOS.', 'TODOS DEPENDEN.'], {'motor': 'falta_eslabon', 'p': {}}, {'motor': 'falta_eslabon_x', 'p': {}}),
 T('CUIDAR LA CADENA', 'ALGUNAS COSAS QUE HACEMOS LAS PERSONAS PUEDEN ROMPER UNA CADENA SIN QUE NOS DEMOS CUENTA.', ['QUEMAR O TALAR.', 'CAZAR.', 'ENSUCIAR EL AGUA.'], {'motor': 'eslabon_cuidar', 'p': {}}, {'motor': 'eslabon_cuidar_x', 'p': {}})],
 'recuerda': [rec('DEPENDER', 'ES NECESITAR DE OTRO PARA VIVIR.', 'EL ZORRO DEPENDE DEL CONEJO 🦊.'), rec('EQUILIBRIO', 'ES CUANDO CADA ESLABÓN ESTÁ EN SU LUGAR Y LA CADENA FUNCIONA.', 'NI MUCHOS NI POCOS CONEJOS ⚖️.'), rec('CUIDAR', 'CUIDANDO CADA SER VIVO CUIDAMOS TODA LA CADENA.', 'NO CAZAR NI ENSUCIAR 💚.')]}
for k in L: M['niveles'][k]['leccion'] = L[k]
CAR = {
 '1': [('TARJETA 1: EL PASTO, ¿ES PRODUCTOR O CONSUMIDOR?', 'aplicar', 'PRODUCTOR.', acepta('PRODUCTOR', 'ES PRODUCTOR')),
       ('TARJETA 2: EL CONEJO, ¿ES PRODUCTOR O CONSUMIDOR?', 'aplicar', 'CONSUMIDOR.', acepta('CONSUMIDOR', 'ES CONSUMIDOR')),
       ('¿QUÉ NECESITA UNA PLANTA PARA FABRICAR SU ALIMENTO? ESCRIBÍ TRES COSAS.', 'analizar', 'LUZ, AGUA Y AIRE.', ['MI RESPUESTA']),
       ('LEO DICE QUE LAS PLANTAS COMEN COMO LOS ANIMALES. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: FABRICAN SU ALIMENTO.', ['NO', 'no', 'No'])],
 '2': [('TARJETA 1: LA OVEJA COME SOLO PASTO. ¿QUÉ ES?', 'aplicar', 'HERBÍVORA.', acepta('HERBÍVORO', 'HERBIVORO', 'HERBÍVORA', 'HERBIVORA', 'ES HERBÍVORA', 'ES HERBIVORA')),
       ('TARJETA 2: EL ZORRO COME CONEJOS. ¿QUÉ ES?', 'aplicar', 'CARNÍVORO.', acepta('CARNÍVORO', 'CARNIVORO', 'ES CARNÍVORO', 'ES CARNIVORO')),
       ('UN ANIMAL TIENE DIENTES PLANOS Y COLMILLOS. ¿QUÉ ES?', 'analizar', 'OMNÍVORO.', acepta('OMNÍVORO', 'OMNIVORO', 'ES OMNÍVORO', 'ES OMNIVORO')),
       ('LEO DICE QUE LAS PERSONAS SOMOS CARNÍVORAS. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: SOMOS OMNÍVORAS.', ['NO', 'no', 'No'])],
 '3': [('TARJETA 1: ALGAS, PEZ CHICO Y YACARÉ. ¿CON QUÉ EMPIEZA LA CADENA?', 'aplicar', 'CON LAS ALGAS.', acepta('ALGAS', 'LAS ALGAS', 'CON LAS ALGAS')),
       ('TARJETA 2: ¿QUIÉN COME AL PEZ CHICO?', 'aplicar', 'EL YACARÉ.', acepta('YACARÉ', 'YACARE', 'EL YACARÉ', 'EL YACARE')),
       ('DIBUJÁ UNA CADENA CON TRES ESLABONES Y SUS FLECHAS.', 'analizar', 'TU CADENA.', ['MI CADENA']),
       ('LEO DICE QUE LA CADENA EMPIEZA CON EL YACARÉ. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: EMPIEZA CON LAS ALGAS.', ['NO', 'no', 'No'])],
 '4': [('TARJETA 1: SI FALTA EL PASTO, ¿QUÉ LES PASA A LOS CONEJOS?', 'analizar', 'NO TIENEN QUÉ COMER.', acepta('NO TIENEN QUÉ COMER', 'NO TIENEN QUE COMER', 'PASAN HAMBRE', 'SE MUEREN', 'HAY MENOS')),
       ('TARJETA 2: SI FALTAN LOS ZORROS, ¿HAY MÁS O MENOS CONEJOS?', 'analizar', 'MÁS.', acepta('MÁS', 'MAS', 'HAY MÁS', 'HAY MAS', 'MÁS CONEJOS', 'MAS CONEJOS')),
       ('ESCRIBÍ UNA FORMA DE CUIDAR UNA CADENA ALIMENTARIA.', 'analizar', 'POR EJEMPLO: NO CAZAR.', ['MI IDEA']),
       ('LEO DICE QUE SI FALTA UN ESLABÓN NO PASA NADA. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: CAMBIAN TODOS.', ['NO', 'no', 'No'])]}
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
A['1'] = [clas('[[esquema]] ¿PRODUCTOR O CONSUMIDOR?', {'🌾 PASTO': 'PRODUCTOR', '🌳 ÁRBOL': 'PRODUCTOR', '🐄 VACA': 'CONSUMIDOR', '🦊 ZORRO': 'CONSUMIDOR'}, ['PRODUCTOR', 'CONSUMIDOR'], 'LAS PLANTAS FABRICAN SU ALIMENTO.', 'aplicar'),
 ms('¿QUÉ NECESITA LA PLANTA PARA FABRICAR SU ALIMENTO? ELEGÍ TODOS.', ['☀️ LUZ', '💧 AGUA', '💨 AIRE', '🍕 PIZZA'], ['☀️ LUZ', '💧 AGUA', '💨 AIRE'], 'NO COME COMO NOSOTROS.', 'recordar'),
 mc('[[problema]] NINA GUARDA UNA PLANTA EN UN ARMARIO OSCURO. ¿QUÉ PASA?', ['NO PUEDE FABRICAR SU ALIMENTO', 'CRECE MÁS RÁPIDO', 'NO LE PASA NADA'], 'NO PUEDE FABRICAR SU ALIMENTO', 'LE FALTA LA LUZ.', 'analizar'),
 tap('[[error]] LEO HABLÓ DE PRODUCTORES. TOCÁ EL ERROR.', ['EL PASTO ES PRODUCTOR', 'LAS PLANTAS COMEN COMO LOS ANIMALES', 'LA VACA ES CONSUMIDORA'], 1, 'FABRICAN SU ALIMENTO.')]
A['2'] = [match('[[memorama]] UNÍ CADA ANIMAL CON LO QUE ES.', ['🐄 VACA', '🦁 LEÓN', '🐻 OSO'], ['HERBÍVORO', 'CARNÍVORO', 'OMNÍVORO'], 'PENSÁ EN LO QUE COME.', 'aplicar'),
 clas('[[esquema]] ¿QUÉ DIENTES TIENE?', {'🐄 VACA': 'PLANOS', '🐑 OVEJA': 'PLANOS', '🦁 LEÓN': 'COLMILLOS', '🦊 ZORRO': 'COLMILLOS'}, ['PLANOS', 'COLMILLOS'], 'PLANOS PARA MOLER, COLMILLOS PARA DESGARRAR.', 'analizar'),
 fb('LAS PERSONAS COMEMOS DE TODO: SOMOS ___ .', [['OMNÍVOROS', 'OMNIVOROS', 'omnívoros', 'omnivoros', 'OMNÍVORAS', 'OMNIVORAS']], 'TENEMOS DIENTES PLANOS Y COLMILLOS.', 'recordar'),
 tap('[[error]] LEO HABLÓ DE LO QUE COMEN. TOCÁ EL ERROR.', ['LA VACA ES HERBÍVORA', 'LAS PERSONAS SOMOS CARNÍVORAS', 'EL LEÓN ES CARNÍVORO'], 1, 'SOMOS OMNÍVORAS.')]
A['3'] = [orden('[[etapas]] ORDENÁ LA CADENA DEL CAMPO.', ['🦊 ZORRO', '🌾 PASTO', '🐇 CONEJO'], ['🌾 PASTO', '🐇 CONEJO', '🦊 ZORRO'], 'EMPIEZA CON EL PRODUCTOR.', 'aplicar'),
 orden('[[linea]] ORDENÁ LA CADENA DEL JARDÍN.', ['🐦 PÁJARO', '🍃 HOJA', '🐛 ORUGA'], ['🍃 HOJA', '🐛 ORUGA', '🐦 PÁJARO'], 'LA HOJA ES EL PRODUCTOR.', 'aplicar'),
 mc('[[comparar]] ¿CUÁL FLECHA ESTÁ BIEN?', ['PASTO ➜ CONEJO', 'CONEJO ➜ PASTO'], 'PASTO ➜ CONEJO', 'VA HACIA EL QUE COME.', 'analizar'),
 tap('[[error]] LEO HABLÓ DE LAS CADENAS. TOCÁ EL ERROR.', ['EMPIEZA CON UN PRODUCTOR', 'LA CADENA EMPIEZA CON EL YACARÉ', 'CADA SER VIVO ES UN ESLABÓN'], 1, 'EMPIEZA CON LAS ALGAS.')]
A['4'] = [match('[[causas]] UNÍ CADA CAMBIO CON LO QUE PASA.', ['❌🌾 FALTA EL PASTO', '❌🦊 FALTAN LOS ZORROS', '🧪 SE ENSUCIA EL RÍO'], ['LOS CONEJOS PASAN HAMBRE', 'HAY MUCHÍSIMOS CONEJOS', 'LOS PECES SE QUEDAN SIN COMIDA'], 'TODOS DEPENDEN.', 'analizar'),
 clas('[[esquema]] ¿CUIDA O ROMPE LA CADENA?', {'🌱 PLANTAR ÁRBOLES': 'CUIDA', '🗑️ NO ENSUCIAR EL RÍO': 'CUIDA', '🔥 QUEMAR PASTIZALES': 'ROMPE', '🎯 CAZAR ZORROS': 'ROMPE'}, ['CUIDA', 'ROMPE'], 'CUIDANDO CADA ESLABÓN, CUIDAMOS LA CADENA.', 'aplicar'),
 mc('[[problema]] EN UN CAMPO NO QUEDAN ZORROS. ¿QUÉ PASA CON EL PASTO?', ['SE LO COMEN TODO', 'CRECE MÁS', 'NO CAMBIA'], 'SE LO COMEN TODO', 'HAY MUCHÍSIMOS CONEJOS.', 'analizar'),
 fb('LEO DICE QUE SI FALTA UN ESLABÓN NO PASA NADA. ¡NO! EN UNA CADENA, TODOS ___ UNOS DE OTROS.', [['DEPENDEN', 'dependen', 'Dependen']], 'SI FALTA UNO, CAMBIAN TODOS.', 'error')]
cru = crucigrama([('PRODUCTOR', 'FABRICA SU ALIMENTO'), ('CARNIVORO', 'COME OTROS ANIMALES'), ('ESLABON', 'CADA SER VIVO DE LA CADENA'), ('FLECHA', 'VA HACIA EL QUE COME')], 'COMPLETÁ EL CRUCIGRAMA CON LAS PISTAS.', e='PRODUCTOR, CARNÍVORO, ESLABÓN Y FLECHA.', n='recordar')
A['5'] = [mc('[[escape]] ¿CON QUÉ EMPIEZA UNA CADENA ALIMENTARIA?', ['UN PRODUCTOR', 'UN CARNÍVORO', 'UN OMNÍVORO'], 'UN PRODUCTOR', 'UNA PLANTA.', 'recordar'),
 cru,
 {'t': 'short_answer', 'p': '[[armar:PASTO:🌾]] PLANTA QUE COMEN LA VACA Y EL CONEJO. ES EL… ARMÁ LA PALABRA.', 'o': {}, 'r': {'acepta': acepta('PASTO', 'EL PASTO')}, 'e': 'ES UN PRODUCTOR.', 'n': 'aplicar'},
 mc('HOJA ➜ ORUGA ➜ PÁJARO. SI FALTAN LAS ORUGAS, ¿QUÉ LE PASA AL PÁJARO?', ['SE QUEDA SIN COMIDA', 'COME MÁS', 'NO LE PASA NADA'], 'SE QUEDA SIN COMIDA', 'LA ORUGA ERA SU ALIMENTO.', 'analizar')]
M['act'] = A
M['examen'] = [
 [1, mc('¿QUÉ ES UN PRODUCTOR?', ['FABRICA SU ALIMENTO', 'COME OTROS ANIMALES', 'COME DE TODO'], 'FABRICA SU ALIMENTO', 'COMO LAS PLANTAS.', 'recordar')],
 [1, clas('¿PRODUCTOR O CONSUMIDOR?', {'LECHUGA': 'PRODUCTOR', 'ÁRBOL': 'PRODUCTOR', 'CONEJO': 'CONSUMIDOR', 'PÁJARO': 'CONSUMIDOR'}, ['PRODUCTOR', 'CONSUMIDOR'], 'LAS PLANTAS FABRICAN.', 'aplicar')],
 [1, mc('LEO DICE QUE LAS PLANTAS COMEN COMO LOS ANIMALES. ¿TIENE RAZÓN?', ['NO, FABRICAN SU ALIMENTO', 'SÍ, COMEN IGUAL', 'NO, NO NECESITAN NADA'], 'NO, FABRICAN SU ALIMENTO', 'CON LUZ, AGUA Y AIRE.', 'error')],
 [2, match('UNÍ CADA GRUPO CON LO QUE COME.', ['HERBÍVORO', 'CARNÍVORO', 'OMNÍVORO'], ['PLANTAS', 'ANIMALES', 'DE TODO'], 'TRES GRUPOS.', 'recordar')],
 [2, mc('UN ANIMAL TIENE COLMILLOS FILOSOS. ¿QUÉ ES?', ['CARNÍVORO', 'HERBÍVORO', 'PRODUCTOR'], 'CARNÍVORO', 'DESGARRA CARNE.', 'aplicar')],
 [2, mc('LEO DICE QUE LAS PERSONAS SOMOS CARNÍVORAS. ¿TIENE RAZÓN?', ['NO, SOMOS OMNÍVORAS', 'SÍ, SOLO CARNE', 'NO, SOLO PLANTAS'], 'NO, SOMOS OMNÍVORAS', 'COMEMOS DE TODO.', 'error')],
 [3, orden('ORDENÁ LA CADENA DE LA LAGUNA.', ['YACARÉ', 'ALGAS', 'PEZ CHICO'], ['ALGAS', 'PEZ CHICO', 'YACARÉ'], 'EMPIEZA CON EL PRODUCTOR.', 'aplicar')],
 [3, mc('PASTO ➜ CONEJO. ¿QUÉ QUIERE DECIR LA FLECHA?', ['EL CONEJO COME PASTO', 'EL PASTO COME CONEJOS', 'NO SE COMEN'], 'EL CONEJO COME PASTO', 'VA HACIA EL QUE COME.', 'analizar')],
 [3, fb('COMPLETÁ: CADA SER VIVO DE LA CADENA ES UN ___ .', [['ESLABÓN', 'ESLABON', 'eslabón', 'eslabon']], 'COMO LA ORUGA.', 'recordar')],
 [4, mc('SI FALTA EL PASTO, ¿QUÉ LES PASA A LOS CONEJOS?', ['PASAN HAMBRE', 'COMEN MÁS', 'NO CAMBIA NADA'], 'PASAN HAMBRE', 'NO TIENEN QUÉ COMER.', 'aplicar')],
 [4, mc('SI FALTAN LOS ZORROS, ¿QUÉ PASA?', ['HAY MUCHOS CONEJOS', 'HAY MÁS PASTO', 'NO PASA NADA'], 'HAY MUCHOS CONEJOS', 'NADIE LOS COME.', 'analizar')],
 [4, mc('¿QUÉ ROMPE UNA CADENA ALIMENTARIA?', ['CAZAR ANIMALES', 'PLANTAR ÁRBOLES', 'CUIDAR EL RÍO'], 'CAZAR ANIMALES', 'FALTA UN ESLABÓN.', 'aplicar')],
 [4, mc('LEO DICE QUE SI FALTA UN ESLABÓN NO PASA NADA. ¿TIENE RAZÓN?', ['NO, CAMBIAN TODOS', 'SÍ, NO PASA NADA', 'NO, SE ARREGLA SOLO'], 'NO, CAMBIAN TODOS', 'TODOS DEPENDEN.', 'error')]]
M['actualizar_preguntas'] = True
json.dump(M, open(R, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
