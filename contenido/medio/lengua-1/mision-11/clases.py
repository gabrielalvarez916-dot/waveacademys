# -*- coding: utf-8 -*-
"""Lengua 1 (Nivel Medio, 1.º año) · Misión 11 · Letras V, Ñ y LL: las 4 clases animadas.
Vía fonológica: la VOZ dice sonidos y palabras ancla («como en vaca», «ñññ como en ñandú»), nunca nombres de letras.
Metáfora: un día de lluvia en la granja de la abuela. Genera tools/medio/clase/lecciones/medio-leng1-m11-n<N>.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
STEP = {1: '5db780ac-cfa8-43d1-84c2-a76585171737', 2: 'a5661981-f786-436c-86bb-851c0afe0651', 3: 'f34508e4-f898-491a-b2c9-dbde29472752', 4: '222fd634-804e-41c6-8d61-9f004f5224b0'}
TIT = {1: 'Conocer la V', 2: 'Conocer la Ñ y la LL', 3: 'Leer palabras con V, Ñ y LL', 4: 'Escribir palabras con V, Ñ y LL'}
FIN = {'titulo': '¡CLASE TERMINADA!', 'sub': 'Ahora, a practicar 🚀'}
CIERRE = "¡Muy bien! Ahora, *a practicar*."
SOFI = {"nombre": "Sofi", "emoji": "👧"}

N1 = [
 {"t": "historia", "personaje": SOFI, "lugar": "🐄", "lineas": ["Sofi visita la granja de la abuela.", "¡Hay una vaca!", "Muuu…"], "titulo": "LETRA NUEVA", "sub": "la de VACA",
  "voz": ["Sofi visita la *granja* de la abuela.", "¡Hay una *vaca*!", "Muuu…", "Hoy: *una letra nueva*."]},
 {"t": "pizarra", "titulo": "LA LETRA NUEVA", "lineas": [{"txt": "V", "color": "coral", "marca": "circulo"}, {"txt": "va · ve · vi · vo · vu"}, {"txt": "VACA", "color": "verde", "marca": "subraya"}],
  "voz": ["Esta es la letra nueva.", "Suena con los labios, pegada a una vocal.", "va… ve… vi… vo… vu.", "va… ca: *VACA*."]},
 {"t": "matriz", "titulo": "CON CADA VOCAL", "celdas": [{"cab": "VA", "txt": "V + A"}, {"cab": "VE", "txt": "V + E"}, {"cab": "VI", "txt": "V + I"}, {"cab": "VO", "txt": "V + O"}, {"cab": "VU", "txt": "V + U"}],
  "voz": ["Ahora despacio, una vocal por vez.", "va…: *VA*.", "ve…: *VE*.", "vi…: *VI*.", "vo…: *VO*.", "vu…: *VU*."]},
 {"t": "silabas", "palabra": "VASO", "silabas": ["VA", "SO"], "tonica": 0, "tipo": "2 SÍLABAS",
  "voz": ["Con esas sílabas leemos una palabra.", "va… so.", "¡*VASO*!"]},
 {"t": "comparar", "a": {"cab": "VACA", "texto": "va", "emoji": "🐄"}, "b": {"cab": "BOTE", "texto": "bo", "emoji": "⛵"}, "signo": "=",
  "voz": ["*Vaca* y *bote* empiezan con el mismo sonido.", "¡Pero se escriben con letras distintas!", "Hay que mirar bien cómo se escribe."]},
 {"t": "pregunta", "pregunta": "¿CUÁL EMPIEZA COMO VACA?", "opciones": ["VASO", "PATO", "MESA"], "correcta": 0,
  "voz": ["Ahora vos: ¿cuál empieza como vaca?", "Mirá la primera letra.", "¡*VASO*! va… so."]},
 {"t": "resumen", "items": [["VACA", "va, ve, vi, vo, vu"], ["SUENA", "igual que BOTE"], ["PALABRAS", "VASO, UVA"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "*VA, VE, VI, VO, VU*.", "Suena igual que en *bote*, pero se escribe distinto.", "Como en *vaso* y *uva*.", CIERRE]},
]
N2 = [
 {"t": "noticia", "cinta": "LA GRANJA", "titular": "¡EMPEZÓ A LLOVER!", "bajada": "Y APARECIÓ UN ÑANDÚ", "emoji": "🌧️", "titulo": "DOS LETRAS", "sub": "de a una",
  "voz": ["¡Noticia en la granja: empezó a *llover*!", "Y apareció un *ñandú*.", "Hoy: *dos letras nuevas, de a una*."]},
 {"t": "zoom", "niveles": [{"emoji": "🎩", "txt": "LA LETRA Ñ"}, {"emoji": "👃", "txt": "ña · ñe · ñi · ño · ñu"}, {"emoji": "👦", "txt": "NIÑO"}],
  "voz": ["Primero, esta letra: tiene un *sombrerito*.", "Suena por la nariz, pegada a una vocal.", "ña… ñe… ñi… ño… ñu.", "ni… ño: *NIÑO*."]},
 {"t": "patron", "titulo": "¿QUÉ SÍLABA SIGUE?", "items": ["ÑA", "ÑE", "ÑI", "ÑO", "ÑU"], "falta": 3, "regla": "CON LAS VOCALES EN ORDEN",
  "voz": ["ña… ñe… ñi…", "¿Qué sigue?", "¡ño! Como en niño."]},
 {"t": "tabla", "titulo": "DESPUÉS, LAS DOS JUNTAS", "columnas": ["SÍLABA", "PALABRA"], "filas": [["LLA", "LLAVE"], ["LLE", "LLENO"], ["LLI", "POLLITO"], ["LLO", "POLLO"], ["LLU", "LLUVIA"]],
  "voz": ["Ahora la otra: dos letras juntas.", "Suenan como una sola.", "lla…: *LLAVE*.", "lle…: *LLENO*.", "lli…: *POLLITO*.", "llo…: *POLLO*.", "llu…: *LLUVIA*."]},
 {"t": "pregunta", "pregunta": "¿CUÁL TIENE LA DEL SOMBRERITO?", "opciones": ["NIÑO", "POLLO", "VASO"], "correcta": 0,
  "voz": ["Ahora vos. Mirá cada palabra.", "¿Cuál tiene la del sombrerito?", "¡*NIÑO*! ni… ño."]},
 {"t": "resumen", "items": [["Ñ", "ña, ñe, ñi, ño, ñu"], ["LL", "lla, lle, lli, llo, llu"], ["DE A UNA", "una letra por vez"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "La del *sombrerito*: ña, ñe, ñi, ño, ñu.", "Las *dos juntas*: lla, lle, lli, llo, llu.", "Las aprendimos *de a una*.", CIERRE]},
]
N3 = [
 {"t": "reto", "texto": "LEÉ: EL POLLITO VE LA LLUVIA", "segundos": 8, "respuesta": "¡EL POLLITO VE LA LLUVIA!", "emoji": "🐥", "titulo": "LEER", "sub": "palabras nuevas",
  "voz": ["Desafío: leé la oración de Sofi.", "¡El pollito ve la lluvia!", "Hoy: *leer palabras nuevas*."]},
 {"t": "fichas", "fichas": ["N", "I", "Ñ", "O"], "grande": "NIÑO", "etiqueta": "N · I · Ñ · O",
  "voz": ["Primero, letra por letra: nnnn… i… ño.", "Después, de a sílabas: ni… ño.", "¡Todo junto: *NIÑO*!"]},
 {"t": "tipeo", "titulo": "JUNTAMOS SÍLABAS", "items": [{"p": "VA · SO", "r": "VASO"}, {"p": "PI · ÑA", "r": "PIÑA"}, {"p": "PO · LLO", "r": "POLLO"}],
  "voz": ["va… so: *VASO*.", "pi… ña: *PIÑA*.", "po… llo: *POLLO*."]},
 {"t": "contrarreloj", "titulo": "LECTURA RÁPIDA", "segundos": 20, "items": [{"p": "U · ÑA", "r": "UÑA"}, {"p": "SI · LLA", "r": "SILLA"}, {"p": "U · VA", "r": "UVA"}],
  "voz": ["¡Lectura rápida!", "u… ña: *UÑA*.", "ssss… i… lla: *SILLA*.", "u… va: *UVA*."]},
 {"t": "pregunta", "pregunta": "¿QUÉ DICE? PO · LLI · TO", "opciones": ["POLLITO", "PALITO"], "correcta": 0,
  "voz": ["Ahora vos: po… lli… to.", "¿Qué dice?", "¡*POLLITO*!"]},
 {"t": "resumen", "items": [["LETRAS", "nnnn… i…"], ["SÍLABAS", "NI · ÑO"], ["PALABRA", "NIÑO"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Primero, *letra por letra*.", "Después, *de a sílabas*.", "Y al final, *la palabra entera*.", CIERRE]},
]
N4 = [
 {"t": "chat", "contacto": {"nombre": "Abuela", "emoji": "👵"}, "mensajes": [{"yo": False, "txt": "SOFI, ¿ME ESCRIBÍS LO QUE VISTE EN LA GRANJA? 🐄"}, {"yo": True, "txt": "¡SÍ, ABUELA!"}], "titulo": "ESCRIBIR", "sub": "palabras nuevas",
  "voz": ["La abuela le pide: ¿me escribís lo que viste?", "Sofi responde: ¡sí, abuela!", "Hoy: *escribir palabras nuevas*."]},
 {"t": "completa", "antes": "ESTRE", "despues": "A", "opciones": ["LL", "Ñ"], "correcta": 0,
  "voz": ["Completá: estre… a.", "¿Las dos juntas o la del sombrerito?", "¡Las *dos juntas*: estrella!"]},
 {"t": "jefe", "jefe": {"nombre": "Monstruo Borrón", "emoji": "👹"}, "preguntas": [{"p": "MO_O (PARA EL PELO)", "r": "Ñ"}, {"p": "_ASO", "r": "V"}],
  "voz": ["¡Apareció el *Monstruo Borrón*! Borró letras.", "Las volvemos a escribir.", "mo… ño: la del *sombrerito*.", "va… so: la de *vaca*. ¡Ganamos!"]},
 {"t": "errores", "items": [{"mal": "NINO", "bien": "NIÑO"}, {"mal": "ESTRELA", "bien": "ESTRELLA"}],
  "voz": ["Cuidado con estos errores.", "Niño lleva el *sombrerito*.", "Estrella lleva *dos juntas*."]},
 {"t": "consejo", "titulo": "DECILO DESPACIO", "texto": "Escuchá cada sílaba antes de escribir", "emoji": "👂",
  "voz": ["Truco: decí la palabra *despacio* antes de escribir."]},
 {"t": "resumen", "items": [["VASO", "la de vaca"], ["MOÑO", "la del sombrerito"], ["ESTRELLA", "dos juntas"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "*Vaso*, con la de vaca.", "*Moño*, con la del sombrerito.", "*Estrella*, con las dos juntas.", CIERRE]},
]
for n, E in ((1, N1), (2, N2), (3, N3), (4, N4)):
    slug = f'medio-leng1-m11-n{n}'
    L = {"slug": slug, "step_id": STEP[n], "materia": "Lengua 1", "titulo": TIT[n], "sub": f"Lengua 1 · Misión 11 · Nivel {n}", "estilo": "primeros", "escenas": E}
    json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(E), 'escenas')
