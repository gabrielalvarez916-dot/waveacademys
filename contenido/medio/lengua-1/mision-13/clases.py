# -*- coding: utf-8 -*-
"""Lengua 1 (Nivel Medio, 1.º año) · Misión 13 · El abecedario: las 4 clases animadas.
Vía fonológica: la VOZ no nombra letras; dice palabras ancla («la de dedo»). La pantalla muestra las letras.
Metáfora: el álbum completo de Sofi. Genera tools/medio/clase/lecciones/medio-leng1-m13-n<N>.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
STEP = {1: '4b70b402-9944-4d69-baf7-b7f0b3cdcb8f', 2: '5826d7a9-3cc5-4068-b1ed-fe5807cea656', 3: 'a39b506d-f193-45cb-9ec3-88be842d8030', 4: '32d175fc-ee16-448e-86b5-746890cf1567'}
TIT = {1: 'Cantar el abecedario', 2: 'Letras mayúsculas y minúsculas', 3: 'Ordenar nombres por la primera letra', 4: 'Buscar palabras en un listado'}
FIN = {'titulo': '¡CLASE TERMINADA!', 'sub': 'Ahora, a practicar 🚀'}
CIERRE = "¡Muy bien! Ahora, *a practicar*."
SOFI = {"nombre": "Sofi", "emoji": "👧"}

N1 = [
 {"t": "historia", "personaje": SOFI, "lugar": "📒", "lineas": ["¡SOFI COMPLETÓ SU ÁLBUM!", "TIENE LAS 27 LETRAS.", "AHORA LAS PONE EN ORDEN."], "titulo": "EL ABECEDARIO", "sub": "en orden",
  "voz": ["¡Sofi completó su *álbum*!", "Tiene las *27 letras*.", "Ahora las pone en orden.", "Hoy: *el abecedario*."]},
 {"t": "definicion", "palabra": "ABECEDARIO", "texto": "TODAS LAS LETRAS, SIEMPRE EN EL MISMO ORDEN", "emoji": "✏️",
  "voz": ["El *abecedario* son todas las letras juntas.", "Van siempre en el *mismo orden*."]},
 {"t": "patron", "titulo": "¿QUÉ LETRA SIGUE?", "items": ["A", "B", "C", "D", "E"], "falta": 3, "regla": "SIEMPRE EL MISMO ORDEN",
  "voz": ["Escuchá: a, como en *avión*.", "b… como en *barco*. c… como en *casa*.", "¿Cuál sigue?", "¡d… como en *dedo*!"]},
 {"t": "contrarreloj", "titulo": "¿CUÁL VA DESPUÉS?", "segundos": 20, "items": [{"p": "L, M, …", "r": "N"}, {"p": "N, …", "r": "Ñ"}, {"p": "X, Y, …", "r": "Z"}],
  "voz": ["¡Ronda rápida! ¿Cuál va después?", "Después de mmmm, como en *mamá*: nnnn, como en *nube*.", "Después de nnnn: ñññ… como en *ñandú*.", "Y al final de todo: ssss… como en *zapato*."]},
 {"t": "consejo", "titulo": "DE A PEDACITOS", "texto": "APRENDELO POR PARTES", "emoji": "🧩",
  "voz": ["Truco: aprendé el abecedario *de a pedacitos*."]},
 {"t": "resumen", "items": [["ABECEDARIO", "TODAS LAS LETRAS"], ["27", "DE LA A A LA Z"], ["ORDEN", "SIEMPRE EL MISMO"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "El *abecedario* son todas las letras.", "Son *27*: de *avión* a *zapato*.", "Siempre en el *mismo orden*.", CIERRE]},
]
N2 = [
 {"t": "noticia", "cinta": "ÁLBUM", "titular": "¡CADA LETRA TIENE DOS FORMAS!", "bajada": "UNA GRANDE Y UNA CHICA", "emoji": "✏️", "titulo": "MAYÚSCULAS", "sub": "y minúsculas",
  "voz": ["¡Noticia: cada letra tiene *dos formas*!", "Una *grande* y una *chica*.", "Hoy: *mayúsculas y minúsculas*."]},
 {"t": "comparar", "a": {"cab": "M", "texto": "MAYÚSCULA: LA GRANDE", "emoji": "🐘"}, "b": {"cab": "m", "texto": "MINÚSCULA: LA CHICA", "emoji": "🐭"}, "signo": "=",
  "voz": ["Esta es la *mayúscula*: la grande.", "Esta es la *minúscula*: la chica.", "¡Son la *misma letra*!"]},
 {"t": "mazo", "titulo": "GRANDE Y CHICA", "items": [{"frente": "A", "dorso": "a", "emoji": "✈️"}, {"frente": "S", "dorso": "s", "emoji": "☀️"}, {"frente": "T", "dorso": "t", "emoji": "🍅"}],
  "voz": ["a… como en *avión*: grande y chica.", "ssss… como en *sol*: grande y chica.", "t… como en *tomate*: grande y chica."]},
 {"t": "pregunta", "pregunta": "¿CÓMO EMPIEZA EL NOMBRE SOFI?", "opciones": ["CON MAYÚSCULA", "CON MINÚSCULA"], "correcta": 0,
  "voz": ["¿Cómo empieza el nombre Sofi?", "Pensá: es un nombre.", "¡Con *mayúscula*!"]},
 {"t": "consejo", "titulo": "NOMBRES CON GRANDE", "texto": "TU NOMBRE EMPIEZA CON MAYÚSCULA", "emoji": "✍️",
  "voz": ["Truco: tu nombre empieza siempre con *mayúscula*."]},
 {"t": "resumen", "items": [["MAYÚSCULA", "LA GRANDE"], ["MINÚSCULA", "LA CHICA"], ["NOMBRES", "CON MAYÚSCULA"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "La *mayúscula* es la grande.", "La *minúscula* es la chica.", "Los *nombres* empiezan con mayúscula.", CIERRE]},
]
N3 = [
 {"t": "chat", "contacto": {"nombre": "Seño Ana", "emoji": "👩‍🏫"}, "mensajes": [{"yo": False, "txt": "SOFI, ¿ME ORDENÁS LA LISTA DEL GRADO? 📋"}, {"yo": True, "txt": "¡SÍ! POR LA PRIMERA LETRA"}], "titulo": "ORDENAR", "sub": "nombres",
  "voz": ["La seño le pide a Sofi: ¿me ordenás la lista?", "Sofi responde: ¡sí, por la primera letra!", "Hoy: *ordenar nombres*."]},
 {"t": "transforma", "titulo": "ORDENAMOS LA LISTA", "pasos": [{"txt": "TOMI · ANA · SOFI · BETO", "nota": "SIN ORDEN"}, {"txt": "ANA · BETO · …", "nota": "PRIMERO A, DESPUÉS B"}, {"txt": "ANA · BETO · SOFI · TOMI", "nota": "¡EN ORDEN!"}],
  "voz": ["La lista está desordenada.", "Primero *Ana*: empieza con a. Después *Beto*: b…", "Después *Sofi*: ssss… y *Tomi*: t… ¡En orden!"]},
 {"t": "jefe", "jefe": {"nombre": "Monstruo Desorden", "emoji": "🌀"}, "preguntas": [{"p": "CARLA O PEPE, ¿QUIÉN VA PRIMERO?", "r": "CARLA"}, {"p": "LUZ O DANI, ¿QUIÉN VA PRIMERO?", "r": "DANI"}],
  "voz": ["¡Apareció el *Monstruo Desorden*!", "Ordenamos sus listas.", "Carla o Pepe: ¡primero *Carla*!", "Luz o Dani: ¡primero *Dani*! ¡Ganamos!"]},
 {"t": "consejo", "titulo": "MIRÁ EL ABECEDARIO", "texto": "SI DUDÁS, BUSCÁ LAS LETRAS", "emoji": "✏️",
  "voz": ["Truco: si dudás, mirá el *abecedario*."]},
 {"t": "errores", "items": [{"mal": "MATEO ANTES QUE DANI", "bien": "DANI ANTES QUE MATEO"}],
  "voz": ["Cuidado con este error.", "d… como en *dedo* va antes que mmmm.", "Primero *Dani*."]},
 {"t": "resumen", "items": [["MIRAR", "LA PRIMERA LETRA"], ["BUSCAR", "EN EL ABECEDARIO"], ["ORDENAR", "LA QUE VA ANTES"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "*Miramos* la primera letra.", "La *buscamos* en el abecedario.", "*Ordenamos*: la que va antes, primero.", CIERRE]},
]
N4 = [
 {"t": "reto", "texto": "¿DÓNDE BUSCO ZORRO EN UNA LISTA EN ORDEN?", "segundos": 8, "respuesta": "¡ABAJO DE TODO!", "emoji": "🦊", "titulo": "BUSCAR", "sub": "en un listado",
  "voz": ["Desafío: ¿dónde busco *zorro* en una lista en orden?", "¡*Abajo de todo*! Su letra es la última.", "Hoy: *buscar palabras en un listado*."]},
 {"t": "zoom", "niveles": [{"emoji": "📋", "txt": "LISTA DE FRUTAS"}, {"emoji": "🔎", "txt": "BUSCO PERA"}, {"emoji": "⬇️", "txt": "CASI AL FINAL"}, {"emoji": "🍐", "txt": "¡PERA!"}],
  "voz": ["Tenemos una *lista de frutas* en orden.", "Buscamos *pera*.", "Empieza con pa… como *pato*: casi al final.", "¡La encontramos!"]},
 {"t": "vof", "afirmacion": "ANA ESTÁ ARRIBA DE TODO EN UNA LISTA EN ORDEN", "emoji": "📋", "verdadero": True, "explicacion": "EMPIEZA CON A, LA PRIMERA",
  "voz": ["¿Verdadero o falso? Ana está arriba de todo.", "Pensá en la primera letra.", "¡*Verdadero*! Empieza con a, la primera."]},
 {"t": "pregunta", "pregunta": "GATO, LORO, OSO. ¿QUÉ VA DESPUÉS DE LORO?", "opciones": ["OSO", "GATO"], "correcta": 0,
  "voz": ["Lista: gato, loro, oso.", "¿Qué va después de loro?", "¡*Oso*!"]},
 {"t": "consejo", "titulo": "PRINCIPIO, MEDIO O FINAL", "texto": "PENSÁ DÓNDE ESTÁ LA LETRA", "emoji": "🧭",
  "voz": ["Truco: ¿está al principio, al medio o al final?"]},
 {"t": "resumen", "items": [["LISTADO", "EN ORDEN"], ["BUSCAR", "POR LA PRIMERA LETRA"], ["RÁPIDO", "SIN LEER TODO"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Muchos *listados* están en orden.", "*Buscamos* por la primera letra.", "¡Así encontramos *rápido*!", CIERRE]},
]
for n, E in ((1, N1), (2, N2), (3, N3), (4, N4)):
    slug = f'medio-leng1-m13-n{n}'
    L = {"slug": slug, "step_id": STEP[n], "materia": "Lengua 1", "titulo": TIT[n], "sub": f"Lengua 1 · Misión 13 · Nivel {n}", "estilo": "primeros", **({"minusculas": True} if n == 2 else {}), "escenas": E}
    json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(E), 'escenas')
