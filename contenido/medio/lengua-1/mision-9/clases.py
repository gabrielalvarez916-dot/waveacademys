# -*- coding: utf-8 -*-
"""Lengua 1 (Nivel Medio, 1.º año) · Misión 9 · Letras R, G y J: las 4 clases animadas.
Metáfora: la función del circo. Regla de primeros años, vía fonológica (la voz dice rrr, ga, jjj; nunca el nombre de la letra) y variedad del banco.
Usa "destino" (la máquina busca sola el paso de video de cada nivel).
Genera tools/medio/clase/lecciones/medio-leng1-m9-n<N>.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
SUBJECT = 'eee219b3-9188-4e94-be06-223054ed5a57'
TIT = {1: 'Conocer la R', 2: 'Conocer la G y la J', 3: 'Leer palabras con R, G y J', 4: 'Escribir palabras con R, G y J'}
FIN = {'titulo': '¡CLASE TERMINADA!', 'sub': 'Ahora, a practicar 🚀'}
CIERRE = "¡Muy bien! Ahora, *a practicar*."
SOFI = {"nombre": "Sofi", "emoji": "👧"}
TOMI = {"nombre": "Tomi", "emoji": "👦"}

N1 = [
 {"t": "historia", "personaje": SOFI, "lugar": "🎪", "lineas": ["Sofi va al circo.", "Una moto da vueltas en la pista.", "¡Hace un ruido de motor!"], "titulo": "UN SONIDO", "sub": "de motor",
  "voz": ["Sofi va al *circo*.", "Una *moto* da vueltas en la pista.", "¡Hace rrrr, como un motor!", "Hoy: *un sonido nuevo*."]},
 {"t": "zoom", "niveles": [{"emoji": "🏍️", "txt": "LA LETRA R"}, {"emoji": "👂", "txt": "rrrr"}, {"emoji": "🐸", "txt": "RANA"}],
  "voz": ["Esta es la letra nueva.", "Al principio suena fuerte: rrrr. La lengua tiembla.", "rrrr… a… nnnn… a: *RANA*."]},
 {"t": "matriz", "titulo": "LA R CON LAS VOCALES", "celdas": [{"cab": "RA", "txt": "R + A"}, {"cab": "RE", "txt": "R + E"}, {"cab": "RI", "txt": "R + I"}, {"cab": "RO", "txt": "R + O"}, {"cab": "RU", "txt": "R + U"}],
  "voz": ["rrrr con cada vocal.", "rrrr… a: *RA*.", "rrrr… e: *RE*.", "rrrr… i: *RI*.", "rrrr… o: *RO*.", "rrrr… u: *RU*."]},
 {"t": "silabas", "palabra": "RANA", "silabas": ["RA", "NA"], "tonica": 0, "tipo": "2 SÍLABAS",
  "voz": ["Con esas sílabas leemos una palabra.", "ra… na.", "¡*RANA*!"]},
 {"t": "antesdespues", "antes": {"cab": "AL PRINCIPIO", "emoji": "🌹", "texto": "ROSA · FUERTE"}, "despues": {"cab": "EN EL MEDIO", "emoji": "🍐", "texto": "PERA · SUAVE"},
  "voz": ["Al principio suena fuerte: rrrr… osa.", "En el medio suena suave: pe… ra."]},
 {"t": "pregunta", "pregunta": "¿QUÉ PALABRA EMPIEZA COMO RANA?", "opciones": ["LANA", "ROSA", "PALA"], "correcta": 1,
  "voz": ["Ahora vos. Escuchá: rrrr… ana.", "¿Qué palabra empieza igual?", "¡*ROSA*! rrrr… osa."]},
 {"t": "resumen", "items": [["R", "rrrr, como un motor"], ["CON VOCALES", "RA, RE, RI, RO, RU"], ["PERA", "suave en el medio"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "rrrr… fuerte, como un motor.", "*RA, RE, RI, RO, RU*.", "En el medio suena suave: pera.", CIERRE]},
]
N2 = [
 {"t": "chat", "contacto": TOMI, "mensajes": [{"yo": False, "txt": "¿Qué viste en el circo?"}, {"yo": True, "txt": "UN GATO Y UNA JIRAFA"}, {"yo": False, "txt": "¡Qué lindo!"}], "titulo": "DOS SONIDOS", "sub": "de a uno",
  "voz": ["Tomi le escribe a Sofi.", "¿Qué viste en el circo?", "Sofi vio un *gato* y una *jirafa*.", "Hoy: *dos sonidos nuevos, de a uno*."]},
 {"t": "pizarra", "titulo": "LA PRIMERA LETRA", "lineas": [{"txt": "G", "color": "coral", "marca": "circulo"}, {"txt": "ga · go · gu"}, {"txt": "GATO", "color": "verde", "marca": "subraya"}],
  "voz": ["Primero, esta letra.", "Suena suave y cortita, pegada a una vocal.", "ga… go… gu.", "ga… to: *GATO*."]},
 {"t": "zoom", "niveles": [{"emoji": "🦒", "txt": "LA LETRA J"}, {"emoji": "👂", "txt": "jjjj"}, {"emoji": "🧃", "txt": "JUGO"}],
  "voz": ["Ahora la segunda letra.", "Suena así: jjjj. Fuerte, desde la garganta.", "jjjj… u… go: *JUGO*."]},
 {"t": "tabla", "titulo": "LA J CON LAS VOCALES", "columnas": ["SÍLABA", "SE LEE"], "filas": [["JA", "J + A"], ["JE", "J + E"], ["JI", "J + I"], ["JO", "J + O"], ["JU", "J + U"]],
  "voz": ["jjjj con cada vocal.", "jjjj… a: *JA*.", "jjjj… e: *JE*.", "jjjj… i: *JI*.", "jjjj… o: *JO*.", "jjjj… u: *JU*."]},
 {"t": "pregunta", "pregunta": "¿QUÉ PALABRA EMPIEZA COMO GATO?", "opciones": ["JUGO", "GOMA", "ROSA"], "correcta": 1,
  "voz": ["Ahora vos. Escuchá: ga… to.", "¿Qué palabra empieza parecido?", "¡*GOMA*! go… ma."]},
 {"t": "resumen", "items": [["G", "ga, go, gu"], ["J", "jjjj, con la garganta"], ["DE A UNA", "una letra por vez"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "ga… go… gu: suave y cortito.", "jjjj… fuerte, con la garganta.", "Las aprendimos *de a una*.", CIERRE]},
]
N3 = [
 {"t": "reto", "texto": "¿Quién saca un conejo del gorro?", "segundos": 6, "respuesta": "¡EL MAGO!", "emoji": "🎩", "titulo": "LEER", "sub": "palabras del circo",
  "voz": ["Desafío: ¿quién saca un conejo del gorro?", "¡El *MAGO*!", "Hoy: *leer palabras nuevas*."]},
 {"t": "fichas", "fichas": ["R", "O", "J", "O"], "grande": "ROJO", "etiqueta": "R · O · J · O",
  "voz": ["Primero, letra por letra: rrrr… o… jjjj… o.", "Después, de a sílabas: ro… jo.", "¡Todo junto: *ROJO*!"]},
 {"t": "texto", "oracion": "EL MAGO TOMA JUGO", "marcas": [{"desde": 1, "hasta": 1, "etiqueta": "MA-GO", "color": "sol"}, {"desde": 2, "hasta": 2, "etiqueta": "TO-MA", "color": "sol"}, {"desde": 3, "hasta": 3, "etiqueta": "JU-GO", "color": "sol"}],
  "voz": ["Ahora una oración: el mago toma jugo.", "*MAGO*: mmmm… a… go.", "*TOMA*: to… mmmm… a.", "*JUGO*: jjjj… u… go."]},
 {"t": "venn", "a": "CON R", "b": "CON J", "itemsA": ["RANA", "PERA"], "itemsB": ["OJO", "JUGO"], "ambos": ["JIRAFA", "ROJO"],
  "voz": ["Separamos palabras por su sonido.", "*RANA* y *PERA* tienen ra.", "*OJO* y *JUGO* tienen jjjj.", "¡*JIRAFA* y *ROJO* tienen los dos!"]},
 {"t": "pregunta", "pregunta": "¿QUÉ PALABRA FORMAN LA Y GO?", "opciones": ["GOLA", "LAGO", "MAGO"], "correcta": 1,
  "voz": ["Ahora vos. Juntá la… y go.", "¿Qué palabra se forma?", "¡*LAGO*!"]},
 {"t": "resumen", "items": [["LETRAS", "rrrr… o…"], ["SÍLABAS", "RO · JO"], ["PALABRA", "ROJO"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Primero, *letra por letra*.", "Después, *de a sílabas*.", "Y al final, *la palabra entera*.", CIERRE]},
]
N4 = [
 {"t": "noticia", "cinta": "DIARIO DEL CIRCO", "titular": "¡SOFI ARMA UN CARTEL!", "bajada": "Con palabras del circo", "emoji": "🎪", "titulo": "ESCRIBIR", "sub": "palabras del circo",
  "voz": ["¡Sofi arma un *cartel* para el circo!", "Usa palabras con sonidos nuevos.", "Hoy: *escribir palabras nuevas*."]},
 {"t": "fichas", "fichas": ["M", "A", "G", "O"], "grande": "MAGO", "etiqueta": "¡NO FALTA NINGUNA!",
  "voz": ["Sofi dice despacio: mmmm… a… go.", "Escribe un sonido por vez: *MAGO*.", "¡No le falta ninguna letra!"]},
 {"t": "orden", "titulo": "ARMAMOS JUGO", "items": [{"txt": "J", "emoji": "1️⃣"}, {"txt": "U", "emoji": "2️⃣"}, {"txt": "G", "emoji": "3️⃣"}, {"txt": "O", "emoji": "4️⃣"}], "relato": [2, 0, 3, 1],
  "voz": ["Las letras de JUGO se mezclaron.", "Las ponemos en *orden*, sonido por sonido.", "jjjj… u… go: ¡*JUGO*!"]},
 {"t": "antesdespues", "antes": {"cab": "PALA", "emoji": "🪣", "texto": "LA LENGUA QUIETA"}, "despues": {"cab": "PERA", "emoji": "🍐", "texto": "LA LENGUA TIEMBLA"},
  "voz": ["En *pala*, la lengua queda quieta: llll.", "En *pera*, la lengua *tiembla*: ra."]},
 {"t": "pregunta", "pregunta": "¿QUÉ LETRA FALTA? LO_O", "opciones": ["L", "R", "J"], "correcta": 1,
  "voz": ["Ahora vos. llll… o… hueco… o.", "¿Qué falta para decir LORO?", "¡Falta ro! lo… ro."]},
 {"t": "resumen", "items": [["DECIR", "despacio"], ["ESCRIBIR", "sonido por sonido"], ["PALA O PERA", "la lengua tiembla"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "*Decimos* la palabra despacio.", "*Escribimos* sonido por sonido.", "Y sentimos si la *lengua tiembla*.", CIERRE]},
]
for n, E in ((1, N1), (2, N2), (3, N3), (4, N4)):
    slug = f'medio-leng1-m9-n{n}'
    L = {"slug": slug, "destino": {"subject_id": SUBJECT, "tema": 9, "nivel": n}, "materia": "Lengua 1", "titulo": TIT[n], "sub": f"Lengua 1 · Misión 9 · Nivel {n}", "estilo": "primeros", "escenas": E}
    json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(E), 'escenas')
