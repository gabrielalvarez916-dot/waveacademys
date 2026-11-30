# -*- coding: utf-8 -*-
"""Lengua 1 (Nivel Medio, 1.º año) · Misión 4 · Letras S y L: las 4 clases animadas.
Metáfora: un día de sol en la laguna. Regla de primeros años y de variedad del banco.
Genera tools/medio/clase/lecciones/medio-leng1-m4-n<N>.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
STEP = {1: '4bd75bb0-105d-4023-b668-ff3596f34893', 2: '8979d6de-4115-406c-badc-dcc9c7f4295f', 3: '15a22426-bba2-4f42-85c4-1e638d31a22d', 4: '0edd03d1-3361-439b-80a5-9dcbd6b14b60'}
TIT = {1: 'Conocer la S y la L', 2: 'Leer sílabas con S y L', 3: 'Leer palabras con S y L', 4: 'Escribir palabras con S y L'}
FIN = {'titulo': '¡CLASE TERMINADA!', 'sub': 'Ahora, a practicar 🚀'}
CIERRE = "¡Muy bien! Ahora, *a practicar*."
SOFI = {"nombre": "Sofi", "emoji": "👧"}

N1 = [
 {"t": "historia", "personaje": SOFI, "lugar": "☀️", "lineas": ["Hace sol en la laguna.", "Sofi lleva una lupa.", "¡Encuentra un sapo!"], "titulo": "LA S Y LA L", "sub": "en la laguna",
  "voz": ["Hace *sol* en la laguna.", "Sofi lleva una *lupa*.", "¡Y encuentra un *sapo*!", "Hoy: *dos sonidos nuevos, de a uno*."]},
 {"t": "zoom", "niveles": [{"emoji": "🐍", "txt": "LA LETRA S"}, {"emoji": "👂", "txt": "ssss"}, {"emoji": "🐸", "txt": "SAPO"}],
  "voz": ["Esta es la primera letra nueva.", "Suena así: ssss. Como una víbora.", "ssss… a… po: *SAPO*."]},
 {"t": "pizarra", "titulo": "LA SEGUNDA LETRA", "lineas": [{"txt": "L", "color": "coral", "marca": "circulo"}, {"txt": "llll"}, {"txt": "LUPA", "color": "verde", "marca": "subraya"}],
  "voz": ["Ahora la segunda letra nueva.", "Suena así: llll. La lengua toca arriba.", "llll… u… pa: *LUPA*."]},
 {"t": "comparar", "a": {"cab": "S", "texto": "ssss · SOL · SAPO", "emoji": "🐍"}, "b": {"cab": "L", "texto": "llll · LUPA · LOMA", "emoji": "👅"}, "signo": "y",
  "voz": ["Escuchá la diferencia.", "ssss… silba, como una víbora.", "llll… con la lengua arriba de los dientes."]},
 {"t": "pregunta", "pregunta": "¿Qué palabra empieza con llll?", "opciones": ["SAPO", "LOMA", "PALA"], "correcta": 1,
  "voz": ["Ahora vos. Escuchá cada palabra.", "¿Cuál empieza con llll?", "¡*LOMA*! llll… o… ma."]},
 {"t": "consejo", "titulo": "ESTIRÁ EL SONIDO", "texto": "ssss de SAPO · llll de LUPA", "emoji": "👂",
  "voz": ["Truco: estirá el primer sonido. ssss… apo. llll… upa."]},
 {"t": "resumen", "items": [["S", "ssss, como víbora"], ["L", "llll, lengua arriba"], ["DE A UNA", "una letra por vez"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "ssss… como una víbora.", "llll… con la lengua arriba.", "Las aprendimos *de a una*.", CIERRE]},
]
N2 = [
 {"t": "reto", "texto": "¿Cómo suenan juntas la S y la A?", "segundos": 6, "respuesta": "¡SA!", "emoji": "🐸", "titulo": "SÍLABAS", "sub": "con S y L",
  "voz": ["Desafío: juntamos ssss… y a.", "¡*SA*!", "Hoy: *cada sonido nuevo con las vocales*."]},
 {"t": "matriz", "titulo": "PRIMERO, LA S CON LAS VOCALES", "celdas": [{"cab": "SA", "txt": "S + A"}, {"cab": "SE", "txt": "S + E"}, {"cab": "SI", "txt": "S + I"}, {"cab": "SO", "txt": "S + O"}, {"cab": "SU", "txt": "S + U"}],
  "voz": ["Primero, ssss con cada vocal.", "ssss… a: *SA*.", "ssss… e: *SE*.", "ssss… i: *SI*.", "ssss… o: *SO*.", "ssss… u: *SU*."]},
 {"t": "silabas", "palabra": "SAPO", "silabas": ["SA", "PO"], "tonica": 0, "tipo": "2 SÍLABAS",
  "voz": ["Con esas sílabas leemos una palabra.", "sa… po.", "¡*SAPO*!"]},
 {"t": "tabla", "titulo": "DESPUÉS, LA L CON LAS VOCALES", "columnas": ["SÍLABA", "SE LEE"], "filas": [["LA", "L + A"], ["LE", "L + E"], ["LI", "L + I"], ["LO", "L + O"], ["LU", "L + U"]],
  "voz": ["Después, llll con cada vocal.", "llll… a: *LA*.", "llll… e: *LE*.", "llll… i: *LI*.", "llll… o: *LO*.", "llll… u: *LU*."]},
 {"t": "antesdespues", "antes": {"cab": "ASÍ", "emoji": "➡️", "texto": "LA"}, "despues": {"cab": "AL REVÉS", "emoji": "↩️", "texto": "AL"},
  "voz": ["Si llll va primero, dice *LA*.", "Si la a va primero, dice *AL*."]},
 {"t": "pregunta", "pregunta": "¿Cómo se lee S con O?", "opciones": ["OS", "SO", "LO"], "correcta": 1,
  "voz": ["Ahora vos. Juntá ssss… y o.", "¿Cómo se lee?", "¡*SO*!"]},
 {"t": "resumen", "items": [["CON S", "SA, SE, SI, SO, SU"], ["CON L", "LA, LE, LI, LO, LU"], ["AL REVÉS", "AL, EL"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "*SA, SE, SI, SO, SU*.", "*LA, LE, LI, LO, LU*.", "Y al revés: *AL, EL*.", CIERRE]},
]
N3 = [
 {"t": "chat", "contacto": {"nombre": "Tomi", "emoji": "👦"}, "mensajes": [{"yo": False, "txt": "¿Qué viste en la laguna?"}, {"yo": True, "txt": "EL SAPO ES MALO"}, {"yo": False, "txt": "¡Ja! ¡Lo leí solo!"}], "titulo": "LEER", "sub": "palabras con S y L",
  "voz": ["Tomi le escribe a Sofi.", "¿Qué viste en la laguna?", "Sofi contesta con una oración.", "Hoy: *leer palabras nuevas*."]},
 {"t": "fichas", "fichas": ["S", "A", "P", "O"], "grande": "SAPO", "etiqueta": "S · A · P · O",
  "voz": ["Primero, letra por letra: ssss… a… po.", "Después, de a sílabas: sa… po.", "¡Todo junto: *SAPO*!"]},
 {"t": "texto", "oracion": "EL SAPO ES MALO", "marcas": [{"desde": 1, "hasta": 1, "etiqueta": "SA-PO", "color": "sol"}, {"desde": 3, "hasta": 3, "etiqueta": "MA-LO", "color": "sol"}],
  "voz": ["Ahora una oración: el sapo es malo.", "*SAPO*: sa… po.", "*MALO*: ma… lo."]},
 {"t": "venn", "a": "CON S", "b": "CON L", "itemsA": ["SOPA", "MESA"], "itemsB": ["LUPA", "LOMA"], "ambos": ["SAL", "SOL"],
  "voz": ["Separamos palabras.", "*SOPA* y *MESA* tienen ssss.", "*LUPA* y *LOMA* tienen llll.", "¡*SAL* y *SOL* tienen las dos!"]},
 {"t": "pregunta", "pregunta": "¿Qué palabra forman PA y LA?", "opciones": ["LAPA", "PALA", "PAPA"], "correcta": 1,
  "voz": ["Ahora vos. Juntá pa… y la.", "¿Qué palabra se forma?", "¡*PALA*!"]},
 {"t": "resumen", "items": [["LETRAS", "ssss… a…"], ["SÍLABAS", "SA · PO"], ["PALABRA", "SAPO"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Primero, *letra por letra*.", "Después, *de a sílabas*.", "Y al final, *la palabra entera*.", CIERRE]},
]
N4 = [
 {"t": "noticia", "cinta": "LAGUNA", "titular": "¡SOFI HACE UN CARTEL!", "bajada": "Escribe con S y L", "emoji": "🪧", "titulo": "ESCRIBIR", "sub": "palabras con S y L",
  "voz": ["¡Sofi hace un *cartel* para la laguna!", "Escribe palabras con ssss y llll.", "Hoy: *escribir palabras nuevas*."]},
 {"t": "fichas", "fichas": ["S", "O", "L"], "grande": "SOL", "etiqueta": "S · O · L",
  "voz": ["Sofi dice despacio: ssss… o… llll.", "Escribe un sonido por vez: *SOL*.", "¡No se olvidó el llll del final!"]},
 {"t": "orden", "titulo": "ARMAMOS LUPA", "items": [{"txt": "L", "emoji": "1️⃣"}, {"txt": "U", "emoji": "2️⃣"}, {"txt": "P", "emoji": "3️⃣"}, {"txt": "A", "emoji": "4️⃣"}], "relato": [3, 0, 2, 1],
  "voz": ["Las letras de LUPA se mezclaron.", "Las ponemos en *orden*, sonido por sonido.", "llll… u… pa: ¡*LUPA*!"]},
 {"t": "matriz", "titulo": "EL CARTEL DE SOFI", "celdas": [{"cab": "SOL", "txt": "S · O · L"}, {"cab": "SAPO", "txt": "SA · PO"}, {"cab": "PALA", "txt": "PA · LA"}, {"cab": "LUPA", "txt": "LU · PA"}],
  "voz": ["Sofi escribe cuatro palabras.", "*SOL*.", "*SAPO*.", "*PALA*.", "Y *LUPA*. ¡Qué lindo cartel!"]},
 {"t": "pregunta", "pregunta": "¿Qué letra falta? SO_", "opciones": ["L", "P", "M"], "correcta": 0,
  "voz": ["Ahora vos. ssss… o… hueco.", "¿Qué letra falta?", "¡Falta llll! *SOL*."]},
 {"t": "resumen", "items": [["DECIR", "despacio"], ["ESCRIBIR", "sonido por sonido"], ["REVISAR", "leer lo escrito"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "*Decimos* la palabra despacio.", "*Escribimos* sonido por sonido.", "Y *revisamos* leyendo.", CIERRE]},
]
for n, E in ((1, N1), (2, N2), (3, N3), (4, N4)):
    slug = f'medio-leng1-m4-n{n}'
    L = {"slug": slug, "step_id": STEP[n], "materia": "Lengua 1", "titulo": TIT[n], "sub": f"Lengua 1 · Misión 4 · Nivel {n}", "estilo": "primeros", "escenas": E}
    json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(E), 'escenas')
