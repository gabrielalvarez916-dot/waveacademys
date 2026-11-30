# -*- coding: utf-8 -*-
"""Lengua 1 (Nivel Medio, 1.º año) · Misión 7 · Letras C, F y B: las 4 clases animadas.
Metáfora: un paseo por el mar. Regla de primeros años, vía fonológica (la voz dice ca, fff, ba; nunca el nombre de la letra) y variedad del banco.
Genera tools/medio/clase/lecciones/medio-leng1-m7-n<N>.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
STEP = {1: '488886cb-6f0d-4c3b-a8ac-f67a7783dd67', 2: '19128ec8-46c6-4906-aae0-754bdf6ff5ad', 3: '719a22c2-1860-49b1-8be3-30030c033e6b', 4: 'fd7928cc-d488-4bf8-8814-80125c0e0b79'}
TIT = {1: 'Conocer la C y la F', 2: 'Conocer la B', 3: 'Leer palabras con C, F y B', 4: 'Escribir palabras con C, F y B'}
FIN = {'titulo': '¡CLASE TERMINADA!', 'sub': 'Ahora, a practicar 🚀'}
CIERRE = "¡Muy bien! Ahora, *a practicar*."
SOFI = {"nombre": "Sofi", "emoji": "👧"}

N1 = [
 {"t": "historia", "personaje": SOFI, "lugar": "🌊", "lineas": ["Sofi pasea por el mar.", "Ve una foca en una roca.", "¡Y una casa en la playa!"], "titulo": "LA C Y LA F", "sub": "en el mar",
  "voz": ["Sofi pasea por el *mar*.", "Ve una *foca* en una roca.", "¡Y una *casa* en la playa!", "Hoy: *dos sonidos nuevos, de a uno*."]},
 {"t": "pizarra", "titulo": "LA PRIMERA LETRA", "lineas": [{"txt": "C", "color": "coral", "marca": "circulo"}, {"txt": "ca · co · cu"}, {"txt": "CASA", "color": "verde", "marca": "subraya"}],
  "voz": ["Esta es la primera letra nueva.", "Suena cortito, de golpe, pegada a una vocal.", "ca… co… cu.", "ca… sa: *CASA*."]},
 {"t": "zoom", "niveles": [{"emoji": "🌬️", "txt": "LA LETRA F"}, {"emoji": "👂", "txt": "ffff"}, {"emoji": "🦭", "txt": "FOCA"}],
  "voz": ["Ahora la segunda letra nueva.", "Suena así: ffff. Soplando suavecito.", "ffff… o… ca: *FOCA*."]},
 {"t": "matriz", "titulo": "LA F CON LAS VOCALES", "celdas": [{"cab": "FA", "txt": "F + A"}, {"cab": "FE", "txt": "F + E"}, {"cab": "FI", "txt": "F + I"}, {"cab": "FO", "txt": "F + O"}, {"cab": "FU", "txt": "F + U"}],
  "voz": ["ffff con cada vocal.", "ffff… a: *FA*.", "ffff… e: *FE*.", "ffff… i: *FI*.", "ffff… o: *FO*.", "ffff… u: *FU*."]},
 {"t": "comparar", "a": {"cab": "C", "texto": "ca · cortito", "emoji": "🏠"}, "b": {"cab": "F", "texto": "ffff · soplando", "emoji": "🦭"}, "signo": "y",
  "voz": ["Escuchá la diferencia.", "ca… cortito, de golpe.", "ffff… largo, soplando."]},
 {"t": "pregunta", "pregunta": "¿QUÉ PALABRA EMPIEZA COMO FOCA?", "opciones": ["CASA", "FOTO", "BOTA"], "correcta": 1,
  "voz": ["Ahora vos. Escuchá: ffff… oca.", "¿Qué palabra empieza igual?", "¡*FOTO*! ffff… oto."]},
 {"t": "resumen", "items": [["C", "ca, co, cu"], ["F", "ffff, soplando"], ["DE A UNA", "una letra por vez"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "ca… co… cu: cortito.", "ffff… largo, soplando.", "Las aprendimos *de a una*.", CIERRE]},
]
N2 = [
 {"t": "reto", "texto": "¿Qué flota en el mar y lleva gente?", "segundos": 6, "respuesta": "¡UN BOTE!", "emoji": "⛵", "titulo": "UN SONIDO", "sub": "nuevo",
  "voz": ["Desafío: ¿qué flota en el mar y lleva gente?", "¡Un *BOTE*!", "Hoy: *un sonido nuevo*."]},
 {"t": "antesdespues", "antes": {"cab": "LABIOS JUNTOS", "emoji": "😶", "texto": "CIERRO LA BOCA"}, "despues": {"cab": "SE ABREN", "emoji": "😮", "texto": "¡BA!"},
  "voz": ["Primero juntamos los *labios*.", "Los abrimos con la voz: ¡ba!"]},
 {"t": "matriz", "titulo": "CON CADA VOCAL", "celdas": [{"cab": "BA", "txt": "B + A"}, {"cab": "BE", "txt": "B + E"}, {"cab": "BI", "txt": "B + I"}, {"cab": "BO", "txt": "B + O"}, {"cab": "BU", "txt": "B + U"}],
  "voz": ["Ahora con cada vocal, de a una.", "ba…: *BA*.", "be…: *BE*.", "bi…: *BI*.", "bo…: *BO*.", "bu…: *BU*."]},
 {"t": "silabas", "palabra": "BOTE", "silabas": ["BO", "TE"], "tonica": 0, "tipo": "2 SÍLABAS",
  "voz": ["Con esas sílabas leemos una palabra.", "bo… te.", "¡*BOTE*!"]},
 {"t": "pregunta", "pregunta": "¿QUÉ PALABRA EMPIEZA COMO BOTE?", "opciones": ["FOCA", "BOCA", "CASA"], "correcta": 1,
  "voz": ["Ahora vos. Escuchá: bo… te.", "¿Qué palabra empieza igual?", "¡*BOCA*! bo… ca."]},
 {"t": "resumen", "items": [["LABIOS", "se juntan y se abren"], ["SÍLABAS", "BA, BE, BI, BO, BU"], ["PALABRA", "BOTE"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Los *labios* se juntan y se abren: ba.", "*BA, BE, BI, BO, BU*.", "Y leemos *BOTE*.", CIERRE]},
]
N3 = [
 {"t": "chat", "contacto": {"nombre": "Tomi", "emoji": "👦"}, "mensajes": [{"yo": False, "txt": "¿Qué viste en el mar?"}, {"yo": True, "txt": "LA FOCA TOMA UN COCO"}, {"yo": False, "txt": "¡Ja! ¡Lo leí!"}], "titulo": "LEER", "sub": "palabras del mar",
  "voz": ["Tomi le escribe a Sofi.", "¿Qué viste en el mar?", "Sofi contesta con una oración.", "Hoy: *leer palabras nuevas*."]},
 {"t": "fichas", "fichas": ["F", "O", "C", "A"], "grande": "FOCA", "etiqueta": "F · O · C · A",
  "voz": ["Primero, letra por letra: ffff… o… ca.", "Después, de a sílabas: fo… ca.", "¡Todo junto: *FOCA*!"]},
 {"t": "texto", "oracion": "LA FOCA TOMA UN COCO", "marcas": [{"desde": 1, "hasta": 1, "etiqueta": "FO-CA", "color": "sol"}, {"desde": 2, "hasta": 2, "etiqueta": "TO-MA", "color": "sol"}, {"desde": 4, "hasta": 4, "etiqueta": "CO-CO", "color": "sol"}],
  "voz": ["Ahora una oración: la foca toma un coco.", "*FOCA*: fo… ca.", "*TOMA*: to… ma.", "*COCO*: co… co."]},
 {"t": "venn", "a": "CON F", "b": "CON B", "itemsA": ["FOTO", "FIDEO"], "itemsB": ["BOTE", "NUBE"], "ambos": ["FÚTBOL", "FIEBRE"],
  "voz": ["Separamos palabras por su sonido.", "*FOTO* y *FIDEO* tienen ffff.", "*BOTE* y *NUBE* tienen bo… be.", "¡*FÚTBOL* tiene los dos!"]},
 {"t": "pregunta", "pregunta": "¿QUÉ PALABRA FORMAN CU Y NA?", "opciones": ["NACU", "CUNA", "CUBA"], "correcta": 1,
  "voz": ["Ahora vos. Juntá cu… y na.", "¿Qué palabra se forma?", "¡*CUNA*!"]},
 {"t": "resumen", "items": [["LETRAS", "ffff… o…"], ["SÍLABAS", "FO · CA"], ["PALABRA", "FOCA"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Primero, *letra por letra*.", "Después, *de a sílabas*.", "Y al final, *la palabra entera*.", CIERRE]},
]
N4 = [
 {"t": "noticia", "cinta": "DIARIO DEL MAR", "titular": "¡SOFI ESCRIBE UNA POSTAL!", "bajada": "Con palabras del mar", "emoji": "💌", "titulo": "ESCRIBIR", "sub": "palabras del mar",
  "voz": ["¡Sofi escribe una *postal* desde el mar!", "Usa palabras con sonidos nuevos.", "Hoy: *escribir palabras nuevas*."]},
 {"t": "fichas", "fichas": ["C", "U", "N", "A"], "grande": "CUNA", "etiqueta": "¡NO FALTA NINGUNA!",
  "voz": ["Sofi dice despacio: cu… nnnn… a.", "Escribe un sonido por vez: *CUNA*.", "¡No le falta ninguna letra!"]},
 {"t": "orden", "titulo": "ARMAMOS BOTA", "items": [{"txt": "B", "emoji": "1️⃣"}, {"txt": "O", "emoji": "2️⃣"}, {"txt": "T", "emoji": "3️⃣"}, {"txt": "A", "emoji": "4️⃣"}], "relato": [2, 3, 0, 1],
  "voz": ["Las letras de BOTA se mezclaron.", "Las ponemos en *orden*, sonido por sonido.", "bo… ta: ¡*BOTA*!"]},
 {"t": "comparar", "a": {"cab": "BOTA", "texto": "la voz vibra", "emoji": "👢"}, "b": {"cab": "PATO", "texto": "sale aire", "emoji": "🦆"}, "signo": "vs",
  "voz": ["En *bota*, la garganta vibra: bo.", "En *pato*, solo sale aire: pa.", "¡Tocá tu garganta y probá!"]},
 {"t": "pregunta", "pregunta": "¿QUÉ LETRA FALTA? NU_E", "opciones": ["P", "B", "F"], "correcta": 1,
  "voz": ["Ahora vos. nnnn… u… hueco… e.", "¿Qué falta para decir NUBE?", "¡Falta be! nu… be."]},
 {"t": "resumen", "items": [["DECIR", "despacio"], ["ESCRIBIR", "sonido por sonido"], ["BO O PA", "sentir la voz"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "*Decimos* la palabra despacio.", "*Escribimos* sonido por sonido.", "Y sentimos la *voz* en la garganta.", CIERRE]},
]
for n, E in ((1, N1), (2, N2), (3, N3), (4, N4)):
    slug = f'medio-leng1-m7-n{n}'
    L = {"slug": slug, "step_id": STEP[n], "materia": "Lengua 1", "titulo": TIT[n], "sub": f"Lengua 1 · Misión 7 · Nivel {n}", "estilo": "primeros", "escenas": E}
    json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(E), 'escenas')
