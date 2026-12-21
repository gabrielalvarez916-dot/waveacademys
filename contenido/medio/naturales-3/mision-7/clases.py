# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 (Nivel Medio, 3.º año) · Misión 7 · Cadenas alimentarias: las 4 clases animadas.
Regla de primeros años. Metáfora del año: Nina, investigadora con su cuaderno de campo.
Genera tools/medio/clase/lecciones/medio-nat3-m2-n<N>.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
STEP = {1: '38741035-4c7f-40ca-a6d2-3d8f87a02952', 2: '9ca63d75-b317-4398-825c-a582745d83f7', 3: '6bcc0f18-f05b-457c-8966-a656c5e358b5', 4: 'd1a500cb-cc05-4dd1-83fc-172939bf4894'}
TIT = {1: 'Productores y consumidores', 2: 'Herbívoros, carnívoros y omnívoros', 3: 'Armo una cadena', 4: 'Qué pasa si falta un eslabón'}
NINA = {"nombre": "Nina", "emoji": "👩‍🔬"}
FIN = {'titulo': '¡CLASE TERMINADA!', 'sub': 'Ahora, a practicar 🚀'}
CIERRE = "¡Muy bien! Ahora, *a practicar*."


N1 = [
 {"t": "reto", "texto": "¿Las plantas comen?", "segundos": 8, "respuesta": "¡No! Fabrican su alimento", "emoji": "🌱", "titulo": "PRODUCTORES", "sub": "y consumidores",
  "voz": ["Desafío: ¿las plantas *comen*?", "¡No! Fabrican su propio *alimento*.", "Hoy: *productores* y consumidores."]},
 {"t": "definicion", "palabra": "PRODUCTORES", "texto": "Fabrican su propio alimento", "emoji": "🌱",
  "voz": ["Las plantas son *productores*.", "Fabrican su propio *alimento*."]},
 {"t": "flujo", "titulo": "LA PLANTA FABRICA", "items": ["Luz del sol", "Agua y aire", "¡Alimento!"],
  "voz": ["Usa la *luz* del sol.", "Toma *agua* y aire.", "¡Y con eso fabrica su *alimento*!"]},
 {"t": "definicion", "palabra": "CONSUMIDORES", "texto": "Comen a otros seres vivos", "emoji": "🍽️",
  "voz": ["Los animales son *consumidores*.", "Tienen que *comer* a otros seres vivos."]},
 {"t": "matriz", "titulo": "¿PRODUCTOR O CONSUMIDOR?", "celdas": [{"cab": "🌾 PASTO", "txt": "Productor"}, {"cab": "🐄 VACA", "txt": "Consumidor"}, {"cab": "🌳 ÁRBOL", "txt": "Productor"}, {"cab": "🦊 ZORRO", "txt": "Consumidor"}],
  "voz": ["Miremos a cada uno.", "El *pasto* fabrica su alimento: productor.", "La *vaca* come pasto: consumidor.", "El *árbol* fabrica su alimento: productor.", "El *zorro* come conejos: consumidor."]},
 {"t": "pregunta", "pregunta": "El conejo, ¿es productor o consumidor?", "opciones": ["CONSUMIDOR", "PRODUCTOR"], "correcta": 0,
  "voz": ["Ahora vos: ¿qué es el conejo?", "Pensá: ¿come o fabrica su alimento?", "¡Come zanahorias: es *consumidor*!"]},
 {"t": "resumen", "items": [["PRODUCTORES", "fabrican alimento"], ["CONSUMIDORES", "comen a otros"], ["LUZ", "la usan las plantas"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Los *productores* fabrican su alimento.", "Los *consumidores* comen a otros.", "Las plantas usan la *luz* del sol.", CIERRE]},
]
N2 = [
 {"t": "historia", "personaje": NINA, "lugar": "🚜", "lineas": ["Nina visita una granja.", "¡Cada animal come algo distinto!"], "titulo": "¿QUÉ COMEN?", "sub": "herbívoros, carnívoros y omnívoros",
  "voz": ["Nina visita una *granja*.", "¡Cada animal come algo *distinto*!", "Hoy: herbívoros, carnívoros y omnívoros."]},
 {"t": "unir", "titulo": "CADA UNO CON SU COMIDA", "pares": [["HERBÍVORO", "solo plantas"], ["CARNÍVORO", "otros animales"], ["OMNÍVORO", "de todo"]], "mezclar": True,
  "voz": ["Hay tres grupos de consumidores.", "El *herbívoro* come solo plantas.", "El *carnívoro* come otros animales.", "El *omnívoro* come de todo."]},
 {"t": "comparar", "a": {"cab": "VACA", "texto": "Dientes planos para moler", "emoji": "🐄"}, "b": {"cab": "LEÓN", "texto": "Colmillos para desgarrar", "emoji": "🦁"}, "signo": "≠",
  "voz": ["La *vaca* tiene dientes planos para moler pasto.", "El *león* tiene colmillos filosos para la carne.", "¡Los dientes dan una *pista*!"]},
 {"t": "prediccion", "pregunta": "Las personas, ¿qué somos?", "a": {"txt": "Omnívoros", "emoji": "🍽️"}, "b": {"txt": "Herbívoros", "emoji": "🌿"}, "correcta": "a", "resultado": "¡Omnívoros: comemos de todo!",
  "voz": ["¿Y las personas? ¿Qué somos?", "Pensá en lo que comés: verduras, fruta, carne…", "¡Somos *omnívoros*! Comemos de todo."]},
 {"t": "consejo", "titulo": "MIRÁ TUS DIENTES", "texto": "Tenemos dientes planos y colmillos", "emoji": "😁",
  "voz": ["Mirá tus dientes: tenés planos y *colmillos*."]},
 {"t": "pregunta", "pregunta": "El zorro come conejos. ¿Qué es?", "opciones": ["CARNÍVORO", "HERBÍVORO"], "correcta": 0,
  "voz": ["Ahora vos: el zorro come conejos.", "¿Come plantas o animales?", "¡Es *carnívoro*!"]},
 {"t": "resumen", "items": [["HERBÍVOROS", "plantas"], ["CARNÍVOROS", "animales"], ["OMNÍVOROS", "de todo"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Los *herbívoros* comen plantas.", "Los *carnívoros* comen animales.", "Los *omnívoros* comen de todo.", CIERRE]},
]
N3 = [
 {"t": "chat", "contacto": {"nombre": "Leo", "emoji": "👦"}, "mensajes": [{"yo": False, "txt": "Dibujé: 🦊 ➜ 🐇 ➜ 🌾"}, {"yo": True, "txt": "Mmm… ¿el zorro es comido por el conejo? 🤔"}, {"yo": False, "txt": "¡Uy! Está al revés 😅"}], "titulo": "ARMO", "sub": "una cadena",
  "voz": ["Leo dibujó una cadena con flechas.", "Nina se ríe: ¿el conejo se come al zorro?", "¡La dibujó *al revés*!", "Hoy: armamos una *cadena*."]},
 {"t": "definicion", "palabra": "CADENA ALIMENTARIA", "texto": "Muestra quién come a quién", "emoji": "🔗",
  "voz": ["Una *cadena alimentaria* muestra quién come a quién.", "Siempre empieza con un *productor*."]},
 {"t": "flujo", "titulo": "LA CADENA DEL CAMPO", "items": ["Pasto", "Conejo", "Zorro"],
  "voz": ["Empieza con el *pasto*.", "El *conejo* come pasto.", "Y el *zorro* come al conejo."]},
 {"t": "errores", "items": [{"mal": "Zorro ➜ conejo ➜ pasto", "bien": "Pasto ➜ conejo ➜ zorro"}],
  "voz": ["Ojo con las flechas.", "Van del que *es comido* al que *come*."]},
 {"t": "linea", "titulo": "EN LA LAGUNA", "eventos": [{"fecha": "1", "txt": "Algas", "emoji": "🌿"}, {"fecha": "2", "txt": "Pez chico", "emoji": "🐟"}, {"fecha": "3", "txt": "Yacaré", "emoji": "🐊"}],
  "voz": ["Otra cadena: empieza con las *algas*.", "El *pez chico* come algas.", "El *yacaré* come al pez chico."]},
 {"t": "memoria", "titulo": "ESLABONES", "items": ["🍃 Hoja", "🐛 Oruga", "🐦 Pájaro"], "falta": 1,
  "voz": ["Mirá esta cadena del jardín.", "Ahora se tapan… ¿qué eslabón falta?", "¡La *oruga*! Come la hoja y la come el pájaro."]},
 {"t": "pregunta", "pregunta": "¿Con qué empieza siempre una cadena?", "opciones": ["UN PRODUCTOR", "UN CARNÍVORO"], "correcta": 0,
  "voz": ["Ahora vos: ¿con qué empieza la cadena?", "Pensá en las plantas.", "¡Con un *productor*!"]},
 {"t": "resumen", "items": [["CADENA", "quién come a quién"], ["PRIMERO", "un productor"], ["FLECHA", "hacia el que come"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "La *cadena* muestra quién come a quién.", "Empieza con un *productor*.", "La *flecha* va hacia el que come.", CIERRE]},
]
N4 = [
 {"t": "noticia", "cinta": "¿QUÉ PASARÍA?", "titular": "Un campo sin zorros", "bajada": "¿Más conejos… y después qué?", "emoji": "🦊", "titulo": "SI FALTA", "sub": "un eslabón",
  "voz": ["Imaginemos un campo *sin zorros*.", "¿Qué pasaría con los conejos y el pasto?", "Hoy: qué pasa si falta un *eslabón*."]},
 {"t": "antesdespues", "antes": {"cab": "CON ZORROS", "emoji": "🌾🐇🦊", "texto": "Todo en equilibrio"}, "despues": {"cab": "SIN ZORROS", "emoji": "🐇🐇🐇", "texto": "Muchos conejos, poco pasto"},
  "voz": ["Con zorros, la cadena está en *equilibrio*.", "Sin zorros, hay *muchísimos* conejos y se acaba el pasto."]},
 {"t": "causas", "causa": {"txt": "Falta el pasto", "emoji": "❌🌾"}, "items": ["Los conejos no comen", "Hay menos conejos", "Los zorros pasan hambre"],
  "voz": ["¿Y si falta el *pasto*?", "Los conejos no tienen qué comer.", "Hay cada vez *menos* conejos.", "Y los *zorros* también pasan hambre."]},
 {"t": "dilema", "situacion": "Leo quiere cazar a los zorros del campo", "emoji": "🦊", "a": {"txt": "Los caza", "consecuencia": "Muchos conejos: se acaba el pasto", "emoji": "😟"}, "b": {"txt": "Los cuida", "consecuencia": "La cadena sigue sana", "emoji": "😊"},
  "voz": ["Leo quiere *cazar* a los zorros.", "Si los caza, sobran conejos y se acaba el *pasto*.", "Si los *cuida*, la cadena sigue sana."]},
 {"t": "pregunta", "pregunta": "Si faltan los zorros, ¿hay más o menos conejos?", "opciones": ["MÁS", "MENOS"], "correcta": 0,
  "voz": ["Ahora vos: si faltan los zorros, ¿qué pasa?", "Pensá: nadie come a los conejos.", "¡Hay *más* conejos!"]},
 {"t": "resumen", "items": [["ESLABÓN", "si falta, todo cambia"], ["DEPENDEN", "unos de otros"], ["CUIDAR", "a cada ser vivo"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Si falta un *eslabón*, todo cambia.", "Los seres vivos *dependen* unos de otros.", "Por eso *cuidamos* a cada uno.", CIERRE]},
]
for n, E in ((1, N1), (2, N2), (3, N3), (4, N4)):
    slug = f'medio-nat3-m7-n{n}'
    L = {"slug": slug, "step_id": STEP[n], "materia": "Ciencias Naturales 3", "titulo": TIT[n], "sub": f"Ciencias Naturales 3 · Misión 7 · Nivel {n}", "estilo": "primeros", "escenas": E}
    json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(E), 'escenas')
