# -*- coding: utf-8 -*-
"""Lengua 1 (Nivel Medio, 1.º año) · Misión 3 · Letras M y P: las 4 clases animadas.
Metáfora: la familia de Sofi (MAMÁ y PAPÁ). Regla de primeros años y de variedad del banco.
Genera tools/medio/clase/lecciones/medio-leng1-m3-n<N>.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
STEP = {1: 'f71fee4b-4cd6-425e-9b2d-06e34dde3b9a', 2: '707333ca-99be-4f80-b758-a4ecb3eb65c7', 3: '2006e2b7-0d9b-4abf-ad6e-1145da5fb15f', 4: '1481f210-5907-437f-be8a-0f9bcf6044ea'}
TIT = {1: 'Conocer la M y la P', 2: 'Leer sílabas con M y P', 3: 'Leer palabras con M y P', 4: 'Escribir palabras con M y P'}
FIN = {'titulo': '¡CLASE TERMINADA!', 'sub': 'Ahora, a practicar 🚀'}
CIERRE = "¡Muy bien! Ahora, *a practicar*."
SOFI = {"nombre": "Sofi", "emoji": "👧"}

N1 = [
 {"t": "historia", "personaje": SOFI, "lugar": "🏠", "lineas": ["Sofi escribe una carta.", "Es para su mamá y su papá.", "¡Usa dos letras nuevas!"], "titulo": "LA M Y LA P", "sub": "letras nuevas",
  "voz": ["Sofi escribe una *carta*.", "Es para su *mamá* y su *papá*.", "¡Necesita dos sonidos nuevos!", "Hoy los aprendemos *de a uno*."]},
 {"t": "zoom", "niveles": [{"emoji": "Ⓜ️", "txt": "LA LETRA M"}, {"emoji": "👄", "txt": "mmmm"}, {"emoji": "👩", "txt": "MAMÁ"}],
  "voz": ["Esta es la primera letra nueva.", "Suena así: mmmm. Con los labios juntos.", "mmmm… como al principio de mamá."]},
 {"t": "fichas", "fichas": ["M", "A", "M", "Á"], "grande": "MAMÁ", "etiqueta": "M · A · M · Á",
  "voz": ["Leemos letra por letra: mmmm… a… mmmm… a.", "Ahora de a sílabas: ma… má.", "¡Todo junto: *MAMÁ*!"]},
 {"t": "pizarra", "titulo": "LA SEGUNDA LETRA", "lineas": [{"txt": "P", "color": "coral", "marca": "circulo"}, {"txt": "pa · pe · pi · po · pu"}, {"txt": "PAPÁ", "color": "verde", "marca": "subraya"}],
  "voz": ["Ahora la segunda letra nueva.", "Suena cortito, de golpe, pegada a una vocal.", "pa… pe… pi… po… pu.", "pa… pá: ¡*PAPÁ*!"]},
 {"t": "comparar", "a": {"cab": "M", "texto": "mmmm · largo", "emoji": "👩"}, "b": {"cab": "P", "texto": "pa · cortito", "emoji": "👨"}, "signo": "y",
  "voz": ["Escuchá la diferencia.", "mmmm… es largo, como un zumbido.", "pa… es cortito, como un globito que explota."]},
 {"t": "pregunta", "pregunta": "¿Qué palabra empieza con mmmm?", "opciones": ["PATO", "MESA", "OSO"], "correcta": 1,
  "voz": ["Ahora vos. Escuchá cada palabra.", "¿Cuál empieza con mmmm?", "¡*MESA*! mmmm… e… ssss… a."]},
 {"t": "resumen", "items": [["M", "mmmm, largo"], ["P", "pa, cortito"], ["DE A UNA", "una letra por vez"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "mmmm… largo, con los labios juntos.", "pa… cortito, de golpe.", "Las aprendimos *de a una*.", CIERRE]},
]
N2 = [
 {"t": "reto", "texto": "¿Cómo suenan juntas la M y la A?", "segundos": 6, "respuesta": "¡MA!", "emoji": "🔊", "titulo": "SÍLABAS", "sub": "con M y P",
  "voz": ["Desafío: juntamos mmmm… y a.", "¡*MA*!", "Hoy: *cada sonido nuevo con las vocales*."]},
 {"t": "matriz", "titulo": "PRIMERO, LA M CON LAS VOCALES", "celdas": [{"cab": "MA", "txt": "M + A"}, {"cab": "ME", "txt": "M + E"}, {"cab": "MI", "txt": "M + I"}, {"cab": "MO", "txt": "M + O"}, {"cab": "MU", "txt": "M + U"}],
  "voz": ["Primero, mmmm con cada vocal.", "mmmm… a: *MA*.", "mmmm… e: *ME*.", "mmmm… i: *MI*.", "mmmm… o: *MO*.", "mmmm… u: *MU*."]},
 {"t": "silabas", "palabra": "MAMÁ", "silabas": ["MA", "MÁ"], "tonica": 1, "tipo": "2 SÍLABAS",
  "voz": ["Con esas sílabas ya leemos una palabra.", "ma… má.", "¡*MAMÁ*!"]},
 {"t": "tabla", "titulo": "DESPUÉS, LA P CON LAS VOCALES", "columnas": ["SÍLABA", "SE LEE"], "filas": [["PA", "P + A"], ["PE", "P + E"], ["PI", "P + I"], ["PO", "P + O"], ["PU", "P + U"]],
  "voz": ["Después, pa… pe… con cada vocal.", "pa…: *PA*.", "pe…: *PE*.", "pi…: *PI*.", "po…: *PO*.", "pu…: *PU*."]},
 {"t": "pregunta", "pregunta": "¿Cómo se lee P con O?", "opciones": ["OP", "PO", "MO"], "correcta": 1,
  "voz": ["Ahora vos. Juntá estos dos sonidos.", "¿Cómo se lee?", "¡*PO*!"]},
 {"t": "consejo", "titulo": "DE UN GOLPE", "texto": "Leé la consonante y la vocal juntas", "emoji": "⚡",
  "voz": ["Truco: las dos letras se leen *de un golpe*."]},
 {"t": "resumen", "items": [["SÍLABA", "de un golpe"], ["CON M", "MA, ME, MI, MO, MU"], ["CON P", "PA, PE, PI, PO, PU"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Una *sílaba* se dice de un golpe.", "*MA, ME, MI, MO, MU*.", "*PA, PE, PI, PO, PU*.", CIERRE]},
]
N3 = [
 {"t": "chat", "contacto": {"nombre": "Papá", "emoji": "👨"}, "mensajes": [{"yo": False, "txt": "¿Leíste mi mensaje?"}, {"yo": True, "txt": "Dice MAPA"}, {"yo": False, "txt": "¡Muy bien, Sofi!"}], "titulo": "LEER", "sub": "palabras con M y P",
  "voz": ["Papá le escribe a Sofi.", "Le pregunta si leyó su mensaje.", "¡Sofi lee *MAPA*!", "Hoy: *leer palabras nuevas*."]},
 {"t": "fichas", "fichas": ["M", "A", "P", "A"], "grande": "MAPA", "etiqueta": "M · A · P · A",
  "voz": ["Primero, letra por letra: mmmm… a… pa.", "Después, de a sílabas: ma… pa.", "¡Todo junto: *MAPA*!"]},
 {"t": "silabas", "palabra": "PUMA", "silabas": ["PU", "MA"], "tonica": 0, "tipo": "2 SÍLABAS",
  "voz": ["Otra palabra, letra por letra: pu… mmmm… a.", "De a sílabas: pu… ma.", "¡Todo junto: *PUMA*!"]},
 {"t": "bloques", "titulo": "MÁS PALABRAS", "items": [{"cab": "PIPA", "txt": "PI + PA"}, {"cab": "MIMO", "txt": "MI + MO"}, {"cab": "PAPA", "txt": "PA + PA"}],
  "voz": ["Leemos más palabras, de a sílabas.", "pi… pa: *PIPA*.", "mi… mo: *MIMO*.", "pa… pa: *PAPA*."]},
 {"t": "antesdespues", "antes": {"cab": "DE A PEDACITOS", "emoji": "🧩", "texto": "PE · PE"}, "despues": {"cab": "TODO JUNTO", "emoji": "🗣️", "texto": "PEPE"},
  "voz": ["Primero leemos *de a pedacitos*: pe… pe.", "Después *todo junto*: ¡PEPE!"]},
 {"t": "pregunta", "pregunta": "¿Qué palabra forman MA y PA?", "opciones": ["PAMA", "MAPA", "PAPA"], "correcta": 1,
  "voz": ["Ahora vos. Juntá ma… y pa.", "¿Qué palabra se forma?", "¡*MAPA*!"]},
 {"t": "resumen", "items": [["LETRAS", "mmmm… a…"], ["SÍLABAS", "MA · PA"], ["PALABRA", "MAPA"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Primero, *letra por letra*.", "Después, *de a sílabas*.", "Y al final, *la palabra entera*.", CIERRE]},
]
N4 = [
 {"t": "noticia", "cinta": "CARTA DE SOFI", "titular": "¡SOFI ESCRIBE SOLA!", "bajada": "Palabras con M y P", "emoji": "✉️", "titulo": "ESCRIBIR", "sub": "palabras con M y P",
  "voz": ["¡Noticia! Sofi escribe *sola*.", "Escribe palabras como mamá y papá.", "Hoy: *escribir palabras nuevas*."]},
 {"t": "flujo", "titulo": "CÓMO ESCRIBIR", "items": [{"txt": "Digo la palabra despacio", "emoji": "🗣️"}, {"txt": "Escribo sonido por sonido", "emoji": "✍️"}, {"txt": "Leo y reviso", "emoji": "👀"}],
  "voz": ["Primero *digo* la palabra despacio.", "Después *escribo* sonido por sonido.", "Al final *leo* y reviso."]},
 {"t": "orden", "titulo": "ARMAMOS PUMA", "items": [{"txt": "P", "emoji": "1️⃣"}, {"txt": "U", "emoji": "2️⃣"}, {"txt": "M", "emoji": "3️⃣"}, {"txt": "A", "emoji": "4️⃣"}], "relato": [2, 3, 0, 1],
  "voz": ["Las letras de PUMA se mezclaron.", "Las ponemos en *orden*, sonido por sonido.", "pu… mmmm… a: ¡*PUMA*!"]},
 {"t": "fichas", "fichas": ["M", "A", "P", "A"], "grande": "MAPA", "etiqueta": "¡NO FALTA NINGUNA!",
  "voz": ["Sofi escribe ma… y después pa.", "Revisa: mmmm… a… pa: *MAPA*.", "¡No le falta ninguna letra!"]},
 {"t": "pregunta", "pregunta": "¿Qué letra falta? MA_A", "opciones": ["M", "P", "S"], "correcta": 1,
  "voz": ["Ahora vos. mmmm… a… hueco… a.", "¿Qué letra falta?", "¡Falta *pa*! ma… pa."]},
 {"t": "resumen", "items": [["DECIR", "despacio"], ["ESCRIBIR", "sonido por sonido"], ["REVISAR", "leer lo escrito"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "*Decimos* la palabra despacio.", "*Escribimos* sonido por sonido.", "Y *revisamos* leyendo.", CIERRE]},
]
for n, E in ((1, N1), (2, N2), (3, N3), (4, N4)):
    slug = f'medio-leng1-m3-n{n}'
    L = {"slug": slug, "step_id": STEP[n], "materia": "Lengua 1", "titulo": TIT[n], "sub": f"Lengua 1 · Misión 3 · Nivel {n}", "estilo": "primeros", "escenas": E}
    json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(E), 'escenas')
