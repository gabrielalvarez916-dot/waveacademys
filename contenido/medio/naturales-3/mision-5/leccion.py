# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 · Misión 5: lección interactiva, carpeta de 4, actividades (4 por nivel) y examen de 13.
Corre DESPUÉS de mision.py (que arma el borrador): python3 mision.py && python3 leccion.py"""
import json, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', '..', '..', 'tools'))
from juegos_actividad import crucigrama
R = os.path.join(AQUI, 'mision-5.json')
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
 T('LAS PARTES DEL INSECTO', 'EL CUERPO DE UN INSECTO SE DIVIDE EN TRES PARTES Y NO TIENE HUESOS: LO PROTEGE UNA CUBIERTA DURA.', ['CABEZA CON ANTENAS.', 'TÓRAX CON PATAS.', 'ABDOMEN ATRÁS.'], {'motor': 'insecto_partes', 'p': {}}, {'motor': 'insecto_partes_x', 'p': {}}),
 T('¿ES UN INSECTO?', 'LA FORMA MÁS FÁCIL DE RECONOCER UN INSECTO ES CONTAR CUÁNTAS PATAS TIENE.', ['SEIS PATAS: INSECTO.', 'OCHO PATAS: NO LO ES.', 'MUCHÍSIMAS: TAMPOCO.'], {'motor': 'insecto_cuenta', 'p': {}}, {'motor': 'insecto_cuenta_x', 'p': {}})],
 'recuerda': [rec('INSECTOS', 'SON INVERTEBRADOS CON SEIS PATAS Y EL CUERPO EN TRES PARTES.', 'LA HORMIGA Y LA ABEJA 🐜.'), rec('ANTENAS', 'LOS INSECTOS TIENEN DOS ANTENAS PARA TOCAR Y OLER.', 'LAS ANTENAS DE LA MARIPOSA 📡.'), rec('TÓRAX', 'ES LA PARTE DEL MEDIO, DE DONDE SALEN LAS PATAS Y LAS ALAS.', 'EL TÓRAX DE LA ABEJA 🐝.')]}
L['2'] = {'temas': [
 T('LOS ARÁCNIDOS', 'LAS ARAÑAS Y LOS ESCORPIONES SON INVERTEBRADOS CON OCHO PATAS; ALGUNOS TIENEN VENENO.', ['NO TIENEN ANTENAS.', 'LA ARAÑA TEJE.', 'NO SE TOCAN.'], {'motor': 'aracnido_partes', 'p': {}}, {'motor': 'aracnido_partes_x', 'p': {}}),
 T('INSECTO O ARÁCNIDO', 'SE PARECEN, PERO CON UN CUADRO NINA DESCUBRE LO QUE LOS HACE DISTINTOS.', ['PATAS: 6 U 8.', 'PARTES: 3 O 2.', 'ANTENAS: SÍ O NO.'], {'motor': 'insecto_vs_aracnido', 'p': {}}, {'motor': 'insecto_vs_aracnido_x', 'p': {}})],
 'recuerda': [rec('ARÁCNIDOS', 'SON INVERTEBRADOS CON OCHO PATAS Y SIN ANTENAS.', 'LA ARAÑA Y EL ESCORPIÓN 🕷️.'), rec('AGUIJÓN', 'ES LA PUNTA CON VENENO DE LA COLA DEL ESCORPIÓN.', 'POR ESO NO SE TOCA 🦂.'), rec('CUIDADO', 'SI VES UNA ARAÑA O UN ESCORPIÓN, NO LO TOQUES Y AVISÁ A UN ADULTO.', 'SACUDIR EL CALZADO 👟.')]}
L['3'] = {'temas': [
 T('BLANDITOS', 'ALGUNOS INVERTEBRADOS NO TIENEN PATAS NI CUBIERTA DURA: SU CUERPO ES BLANDO Y SE DOBLA.', ['EL CARACOL TIENE CAPARAZÓN.', 'LA LOMBRIZ TIENE ANILLOS.', 'LA MEDUSA FLOTA.'], {'motor': 'blandos_tres', 'p': {}}, {'motor': 'blandos_tres_x', 'p': {}}),
 T('AGUA O TIERRA', 'HAY INVERTEBRADOS EN TODOS LADOS: EN EL MAR, EN LOS RÍOS Y DEBAJO DE NUESTROS PIES.', ['EN EL AGUA: MEDUSA Y PULPO.', 'EN LA TIERRA: LOMBRIZ Y BABOSA.', 'SON MUCHÍSIMOS.'], {'motor': 'donde_viven5', 'p': {}}, {'motor': 'donde_viven5_x', 'p': {}})],
 'recuerda': [rec('CUERPO BLANDO', 'ES UN CUERPO SIN HUESOS NI CUBIERTA DURA, QUE SE DOBLA.', 'LA BABOSA 🐌.'), rec('CAPARAZÓN', 'ES LA CASITA DURA QUE EL CARACOL LLEVA EN LA ESPALDA.', 'EL CARACOL DEL JARDÍN 🐚.'), rec('TENTÁCULOS', 'SON BRAZOS LARGOS Y BLANDOS; LOS DE LA MEDUSA PICAN.', 'LA MEDUSA DEL MAR 🪼.')]}
L['4'] = {'temas': [
 T('PEQUEÑOS TRABAJADORES', 'LOS INVERTEBRADOS SON CHIQUITOS, PERO CADA UNO HACE UN TRABAJO MUY IMPORTANTE EN EL AMBIENTE.', ['LA ABEJA, CON LAS FLORES.', 'LA LOMBRIZ, CON EL SUELO.', 'LA ARAÑA, CON LOS MOSQUITOS.'], {'motor': 'papel_ambiente', 'p': {}}, {'motor': 'papel_ambiente_x', 'p': {}}),
 T('SI NO HUBIERA ABEJAS', 'LO QUE HACE UN INVERTEBRADO LLEGA HASTA NUESTRA MESA: TODO EN EL AMBIENTE ESTÁ CONECTADO.', ['SIN POLEN, NO HAY FRUTOS.', 'SIN FRUTOS, HAY MENOS COMIDA.', 'POR ESO LOS CUIDAMOS.'], {'motor': 'sin_abejas', 'p': {}}, {'motor': 'sin_abejas_x', 'p': {}})],
 'recuerda': [rec('POLEN', 'ES EL POLVITO AMARILLO DE LAS FLORES QUE LLEVAN LAS ABEJAS.', 'DE FLOR EN FLOR 🌸.'), rec('AMBIENTE', 'ES EL LUGAR CON TODOS LOS SERES VIVOS Y LO QUE LOS RODEA.', 'EL JARDÍN, CON SUS BICHITOS 🌳.'), rec('CUIDARLOS', 'NO MATAMOS INVERTEBRADOS SIN RAZÓN: CADA UNO TIENE SU TRABAJO.', 'MIRAR SÍ, MOLESTAR NO 💚.')]}
for k in L: M['niveles'][k]['leccion'] = L[k]
CAR = {
 '1': [('TARJETA 1: ¿CUÁNTAS PATAS TIENE UN INSECTO?', 'recordar', 'SEIS.', acepta('6', 'SEIS', '6 PATAS', 'SEIS PATAS')),
       ('TARJETA 2: ¿EN CUÁNTAS PARTES SE DIVIDE SU CUERPO?', 'recordar', 'TRES.', acepta('3', 'TRES', '3 PARTES', 'TRES PARTES')),
       ('DIBUJÁ UN INSECTO Y ESCRIBÍ: CABEZA, TÓRAX Y ABDOMEN.', 'analizar', 'TU DIBUJO.', ['MI DIBUJO']),
       ('LEO DICE QUE LA ARAÑA ES UN INSECTO. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: TIENE OCHO PATAS.', ['NO', 'no', 'No'])],
 '2': [('TARJETA 1: ¿CUÁNTAS PATAS TIENE UNA ARAÑA?', 'recordar', 'OCHO.', acepta('8', 'OCHO', '8 PATAS', 'OCHO PATAS')),
       ('TARJETA 2: ¿QUÉ TIENE EL ESCORPIÓN EN LA PUNTA DE LA COLA?', 'recordar', 'UN AGUIJÓN.', acepta('AGUIJÓN', 'AGUIJON', 'UN AGUIJÓN', 'UN AGUIJON', 'VENENO')),
       ('UN BICHO TIENE 2 ANTENAS Y 6 PATAS. ¿ES INSECTO O ARÁCNIDO?', 'analizar', 'INSECTO.', acepta('INSECTO', 'ES INSECTO', 'UN INSECTO')),
       ('LEO DICE QUE SI VE UN ESCORPIÓN LO AGARRA CON LA MANO. ¿ESTÁ BIEN? ESCRIBÍ SÍ O NO.', 'error', 'NO: AVISA A UN ADULTO.', ['NO', 'no', 'No'])],
 '3': [('TARJETA 1: ¿QUÉ LLEVA EL CARACOL EN LA ESPALDA?', 'recordar', 'UN CAPARAZÓN.', acepta('CAPARAZÓN', 'CAPARAZON', 'UN CAPARAZÓN', 'UN CAPARAZON', 'SU CASITA', 'CASITA')),
       ('TARJETA 2: ¿DÓNDE VIVE LA MEDUSA?', 'recordar', 'EN EL MAR.', acepta('MAR', 'EN EL MAR', 'EL MAR', 'AGUA', 'EN EL AGUA')),
       ('DESPUÉS DE LA LLUVIA, BUSCÁ CARACOLES O LOMBRICES EN EL JARDÍN Y DIBUJALOS.', 'analizar', 'TU DIBUJO.', ['MI DIBUJO']),
       ('LEO DICE QUE LA MEDUSA ES UN PEZ. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: ES INVERTEBRADO.', ['NO', 'no', 'No'])],
 '4': [('TARJETA 1: ¿QUÉ LLEVAN LAS ABEJAS DE FLOR EN FLOR?', 'recordar', 'EL POLEN.', acepta('POLEN', 'EL POLEN')),
       ('TARJETA 2: ¿QUÉ BICHO COME LOS MOSQUITOS DE LA CASA?', 'aplicar', 'LA ARAÑA.', acepta('ARAÑA', 'LA ARAÑA', 'ARAÑAS', 'LAS ARAÑAS')),
       ('SI NO HUBIERA ABEJAS, ¿HABRÍA MÁS O MENOS FRUTAS? ESCRIBÍ POR QUÉ.', 'analizar', 'MENOS: NADIE LLEVARÍA EL POLEN.', acepta('MENOS', 'MENOS FRUTAS', 'HABRÍA MENOS', 'HABRIA MENOS')),
       ('LEO DICE QUE TODOS LOS BICHITOS SON MALOS. ¿TIENE RAZÓN? ESCRIBÍ SÍ O NO.', 'error', 'NO: CADA UNO TIENE SU TRABAJO.', ['NO', 'no', 'No'])]}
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
A['1'] = [clas('[[esquema]] ¿ES UN INSECTO?', {'🐜 HORMIGA': 'SÍ', '🐝 ABEJA': 'SÍ', '🕷️ ARAÑA': 'NO', '🐌 CARACOL': 'NO'}, ['SÍ', 'NO'], 'CONTÁ LAS PATAS.', 'aplicar'),
 orden('[[etapas]] ORDENÁ CÓMO CRECE LA MARIPOSA.', ['🦋 MARIPOSA', '🥚 HUEVO', '🫘 CAPULLO', '🐛 ORUGA'], ['🥚 HUEVO', '🐛 ORUGA', '🫘 CAPULLO', '🦋 MARIPOSA'], 'CAMBIA MUCHO AL CRECER.', 'aplicar'),
 match('[[memorama]] UNÍ CADA PARTE CON DÓNDE ESTÁ.', ['CABEZA', 'TÓRAX', 'ABDOMEN'], ['ADELANTE', 'EN EL MEDIO', 'ATRÁS'], 'TRES PARTES.', 'recordar'),
 tap('[[error]] LEO HABLÓ DE LOS INSECTOS. TOCÁ EL ERROR.', ['TIENEN SEIS PATAS', 'LA ARAÑA ES UN INSECTO', 'TIENEN DOS ANTENAS'], 1, 'LA ARAÑA TIENE OCHO PATAS.')]
A['2'] = [clas('[[esquema]] ¿INSECTO O ARÁCNIDO?', {'🐜 HORMIGA': 'INSECTO', '🦋 MARIPOSA': 'INSECTO', '🕷️ ARAÑA': 'ARÁCNIDO', '🦂 ESCORPIÓN': 'ARÁCNIDO'}, ['INSECTO', 'ARÁCNIDO'], 'CONTÁ LAS PATAS: 6 U 8.', 'aplicar'),
 orden('[[etapas]] SI VES UN ESCORPIÓN, ¿QUÉ HACÉS? ORDENÁ.', ['👟 SACUDO EL CALZADO ANTES DE PONÉRMELO', '🙅 NO LO TOCO', '🗣️ AVISO A UN ADULTO'], ['🙅 NO LO TOCO', '🗣️ AVISO A UN ADULTO', '👟 SACUDO EL CALZADO ANTES DE PONÉRMELO'], 'PRIMERO, NO TOCARLO.', 'aplicar'),
 mc('[[comparar]] ¿QUÉ TIENE EL INSECTO Y NO TIENE EL ARÁCNIDO?', ['ANTENAS', 'PATAS'], 'ANTENAS', 'LOS ARÁCNIDOS NO TIENEN ANTENAS.', 'analizar'),
 tap('[[error]] LEO HABLÓ DE LOS ARÁCNIDOS. TOCÁ EL ERROR.', ['TIENEN OCHO PATAS', 'SI VEO UN ESCORPIÓN, LO AGARRO', 'LA ARAÑA TEJE SU TELA'], 1, 'AVISO A UN ADULTO.')]
A['3'] = [match('[[causas]] UNÍ CADA ANIMAL CON CÓMO ES.', ['🐌 CARACOL', '🪱 LOMBRIZ', '🪼 MEDUSA'], ['TIENE CAPARAZÓN', 'TIENE ANILLOS', 'TIENE TENTÁCULOS'], 'CUERPO BLANDO.', 'aplicar'),
 clas('[[esquema]] ¿VIVE EN EL AGUA O EN LA TIERRA?', {'🪼 MEDUSA': 'AGUA', '🐙 PULPO': 'AGUA', '🪱 LOMBRIZ': 'TIERRA', '🐌 BABOSA': 'TIERRA'}, ['AGUA', 'TIERRA'], 'HAY INVERTEBRADOS EN TODOS LADOS.', 'aplicar'),
 mc('[[problema]] EN LA PLAYA VES UNA MEDUSA. ¿QUÉ HACÉS?', ['LA MIRO DE LEJOS', 'LA TOCO', 'LA AGARRO'], 'LA MIRO DE LEJOS', 'SUS TENTÁCULOS PICAN.', 'analizar'),
 tap('[[error]] LEO HABLÓ DE LOS BLANDITOS. TOCÁ EL ERROR.', ['EL CARACOL TIENE CAPARAZÓN', 'LA MEDUSA ES UN PEZ', 'LA LOMBRIZ TIENE ANILLOS'], 1, 'ES INVERTEBRADO.')]
A['4'] = [match('[[memorama]] UNÍ CADA BICHO CON SU TRABAJO.', ['🐝 ABEJA', '🪱 LOMBRIZ', '🕷️ ARAÑA'], ['LLEVA POLEN', 'MEJORA EL SUELO', 'COME MOSQUITOS'], 'CADA UNO TIENE SU TRABAJO.', 'aplicar'),
 orden('[[etapas]] ORDENÁ QUÉ PASA GRACIAS A LAS ABEJAS.', ['🍎 HAY FRUTAS', '🐝 LLEVAN EL POLEN', '🌸 LAS FLORES SE VUELVEN FRUTOS'], ['🐝 LLEVAN EL POLEN', '🌸 LAS FLORES SE VUELVEN FRUTOS', '🍎 HAY FRUTAS'], 'TODO ESTÁ CONECTADO.', 'analizar'),
 mc('[[comparar]] ¿QUÉ PASARÍA SI NO HUBIERA ABEJAS?', ['HABRÍA MENOS FRUTAS', 'HABRÍA MÁS FRUTAS'], 'HABRÍA MENOS FRUTAS', 'NADIE LLEVARÍA EL POLEN.', 'analizar'),
 fb('LAS ABEJAS LLEVAN EL ___ DE FLOR EN FLOR.', [['POLEN', 'polen', 'Polen']], 'ASÍ HAY FRUTOS.', 'recordar')]
cru = crucigrama([('INSECTO', 'TIENE SEIS PATAS'), ('ARAÑA', 'TEJE SU TELA'), ('POLEN', 'LO LLEVAN LAS ABEJAS'), ('MEDUSA', 'VIVE EN EL MAR Y PICA')], 'COMPLETÁ EL CRUCIGRAMA CON LAS PISTAS.', e='INSECTO, ARAÑA, POLEN Y MEDUSA.', n='recordar')
A['5'] = [mc('[[escape]] ¿CUÁNTAS PATAS TIENE LA ARAÑA?', ['OCHO', 'SEIS', 'CUATRO'], 'OCHO', 'ES ARÁCNIDO.', 'recordar'),
 cru,
 {'t': 'short_answer', 'p': '[[armar:ABEJA:🐝]] INSECTO QUE LLEVA POLEN DE FLOR EN FLOR. ES LA… ARMÁ LA PALABRA.', 'o': {}, 'r': {'acepta': acepta('ABEJA', 'LA ABEJA')}, 'e': 'GRACIAS A ELLA HAY FRUTOS.', 'n': 'aplicar'},
 mc('UN BICHO TIENE SEIS PATAS Y ALAS. ¿QUÉ ES?', ['UN INSECTO', 'UN ARÁCNIDO', 'UN CARACOL'], 'UN INSECTO', 'SEIS PATAS: INSECTO.', 'analizar')]
M['act'] = A
M['examen'] = [
 [1, mc('¿CUÁNTAS PATAS TIENE UN INSECTO?', ['SEIS', 'OCHO', 'CUATRO'], 'SEIS', 'Y TRES PARTES.', 'recordar')],
 [1, orden('ORDENÁ LAS PARTES DEL INSECTO, DE ADELANTE HACIA ATRÁS.', ['ABDOMEN', 'CABEZA', 'TÓRAX'], ['CABEZA', 'TÓRAX', 'ABDOMEN'], 'TRES PARTES.', 'aplicar')],
 [1, mc('LEO DICE QUE LA ARAÑA ES UN INSECTO. ¿TIENE RAZÓN?', ['NO, TIENE OCHO PATAS', 'SÍ, ES UN INSECTO', 'NO, ES UN CARACOL'], 'NO, TIENE OCHO PATAS', 'ES ARÁCNIDO.', 'error')],
 [2, clas('¿INSECTO O ARÁCNIDO?', {'ABEJA': 'INSECTO', 'MOSCA': 'INSECTO', 'ARAÑA': 'ARÁCNIDO', 'ESCORPIÓN': 'ARÁCNIDO'}, ['INSECTO', 'ARÁCNIDO'], 'CONTÁ LAS PATAS.', 'aplicar')],
 [2, mc('¿QUÉ TIENE EL ESCORPIÓN EN LA COLA?', ['UN AGUIJÓN', 'UNAS ANTENAS', 'UNAS ALAS'], 'UN AGUIJÓN', 'CON VENENO.', 'recordar')],
 [2, mc('LEO VE UN ESCORPIÓN Y QUIERE AGARRARLO. ¿QUÉ LE DECÍS?', ['QUE AVISE A UN ADULTO', 'QUE LO AGARRE YA', 'QUE LO PISE DESCALZO'], 'QUE AVISE A UN ADULTO', 'TIENE VENENO.', 'error')],
 [3, match('UNÍ CADA ANIMAL CON CÓMO ES.', ['CARACOL', 'LOMBRIZ', 'MEDUSA'], ['CAPARAZÓN', 'ANILLOS', 'TENTÁCULOS'], 'CUERPO BLANDO.', 'aplicar')],
 [3, fb('COMPLETÁ: LA MEDUSA VIVE EN EL ___ .', [['MAR', 'mar', 'Mar', 'AGUA', 'agua']], 'TIENE TENTÁCULOS.', 'recordar')],
 [3, mc('LEO DICE QUE LA MEDUSA ES UN PEZ. ¿TIENE RAZÓN?', ['NO, ES INVERTEBRADO', 'SÍ, ES UN PEZ', 'NO, ES UN AVE'], 'NO, ES INVERTEBRADO', 'NO TIENE HUESOS.', 'error')],
 [4, mc('¿QUÉ LLEVAN LAS ABEJAS DE FLOR EN FLOR?', ['POLEN', 'BARRO', 'AGUA'], 'POLEN', 'ASÍ HAY FRUTOS.', 'recordar')],
 [4, mc('¿QUIÉN MEJORA LA TIERRA PARA LAS PLANTAS?', ['LA LOMBRIZ', 'LA MEDUSA', 'EL ESCORPIÓN'], 'LA LOMBRIZ', 'HACE TÚNELES.', 'aplicar')],
 [4, mc('SI NO HUBIERA ABEJAS, ¿QUÉ PASARÍA?', ['HABRÍA MENOS FRUTAS', 'HABRÍA MÁS FRUTAS', 'NO CAMBIARÍA NADA'], 'HABRÍA MENOS FRUTAS', 'NADIE LLEVARÍA EL POLEN.', 'analizar')],
 [4, mc('LEO DICE QUE TODOS LOS BICHITOS SON MALOS. ¿TIENE RAZÓN?', ['NO, TIENEN SU TRABAJO', 'SÍ, SON TODOS MALOS', 'NO, NO HACEN NADA'], 'NO, TIENEN SU TRABAJO', 'COMO LA ABEJA.', 'error')]]
M['actualizar_preguntas'] = True
json.dump(M, open(R, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
