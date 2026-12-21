# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 (Nivel Medio, 3.º año) · Misión 10 · Calor y materiales: las 4 clases animadas.
Regla de primeros años. Metáfora del año: Nina, investigadora con su cuaderno de campo.
Genera tools/medio/clase/lecciones/medio-nat3-m10-n<N>.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
STEP = {1: 'c32622ad-43ba-4951-a56e-60d89ca484cf', 2: '2f971725-cbd7-4e65-898d-aa86fdedde11', 3: 'd73419d3-d30b-42dc-8316-3925fc3df086', 4: '1ac5e3ab-a64b-425c-97bd-3b43e3373511'}
TIT = {1: 'Materiales que conducen el calor', 2: 'Materiales que aíslan', 3: 'Abrigarse y enfriarse', 4: 'Elijo materiales para una taza'}
NINA = {"nombre": "Nina", "emoji": "👩‍🔬"}
FIN = {'titulo': '¡CLASE TERMINADA!', 'sub': 'Ahora, a practicar 🚀'}
CIERRE = "¡Muy bien! Ahora, *a practicar*."

N1 = [
 {"t": "gancho", "grande": "🍲🥄🔥", "final": "¿Por qué quema la cuchara?", "titulo": "EL CALOR", "sub": "viaja por los materiales",
  "voz": ["Nina deja una cuchara en la sopa.", "Al rato, ¡el mango *quema*!", "¿Cómo llegó el calor hasta ahí?"]},
 {"t": "definicion", "palabra": "CONDUCTOR", "texto": "Material por el que el calor pasa rápido", "emoji": "♨️",
  "voz": ["El calor puede *viajar* por los materiales.", "Si pasa rápido, es un *conductor*.", "Los *metales* son buenos conductores."]},
 {"t": "versus", "titulo": "DOS CUCHARAS", "a": {"txt": "METAL", "emoji": "🥄", "datos": ["En la sopa", "El mango quema"]}, "b": {"txt": "MADERA", "emoji": "🪵", "datos": ["En la misma sopa", "El mango sigue fresco"]}, "gana": "b", "veredicto": "¡La madera casi no conduce el calor!",
  "voz": ["Nina prueba con dos cucharas.", "La de *metal*: el mango quema.", "La de *madera*: el mango sigue fresco.", "¡La madera casi no *conduce* el calor!"]},
 {"t": "vof", "afirmacion": "Las ollas son de metal para cocinar rápido", "emoji": "🍲", "verdadero": True, "explicacion": "¡El metal lleva el calor a la comida!",
  "voz": ["¿Verdadero o falso? Las ollas de metal cocinan rápido.", "Pensá…", "¡*Verdadero*! El metal lleva el calor a la comida."]},
 {"t": "pregunta", "pregunta": "¿Qué cuchara se calienta en la sopa?", "opciones": ["LA DE METAL", "LA DE MADERA"], "correcta": 0,
  "voz": ["Ahora vos: ¿qué cuchara se calienta toda?", "Pensá en los conductores.", "¡La de *metal*!"]},
 {"t": "resumen", "items": [["CALOR", "viaja por los materiales"], ["METALES", "buenos conductores"], ["MADERA", "mala conductora"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "El *calor* viaja por los materiales.", "Los *metales* son buenos conductores.", "La *madera* y el plástico conducen mal.", CIERRE]},
]
N2 = [
 {"t": "chat", "contacto": {"nombre": "Leo", "emoji": "👦"}, "mensajes": [{"yo": False, "txt": "¿Por qué la olla tiene mango de plástico? 🍲"}, {"yo": True, "txt": "¡Para que no te quemes! 🖐️"}, {"yo": False, "txt": "¿El plástico frena el calor? 🤔"}], "titulo": "LOS AISLANTES", "sub": "frenan el calor",
  "voz": ["Leo mira la olla de su casa.", "¿Por qué el mango es de *plástico*?", "Hoy: los materiales que *frenan* el calor."]},
 {"t": "definicion", "palabra": "AISLANTE", "texto": "Material que no deja pasar el calor", "emoji": "🛡️",
  "voz": ["Un *aislante* no deja pasar el calor.", "El plástico del mango es aislante.", "Por eso no nos *quemamos*."]},
 {"t": "memoria", "titulo": "AISLANTES", "items": ["🪵 Madera", "🧶 Lana", "📦 Telgopor"], "falta": 2,
  "voz": ["Mirá estos tres aislantes.", "Ahora se tapan… ¿cuál falta?", "¡El *telgopor*, el de las cajas de helado!"]},
 {"t": "barras", "titulo": "¿CUÁNTO DURA EL HIELO?", "unidad": "min", "items": [{"txt": "SIN ENVOLVER", "valor": 20}, {"txt": "EN ALUMINIO", "valor": 25}, {"txt": "EN LANA", "valor": 60}],
  "voz": ["Nina envuelve tres cubitos de hielo.", "Sin envolver: dura *20* minutos.", "En aluminio: *25* minutos.", "¡En lana dura *60* minutos!"]},
 {"t": "pregunta", "pregunta": "Para llevar helado, ¿qué caja conviene?", "opciones": ["DE TELGOPOR", "DE METAL"], "correcta": 0,
  "voz": ["Ahora vos: ¿en qué caja llevás helado?", "Pensá en los aislantes.", "¡En la de *telgopor*!"]},
 {"t": "resumen", "items": [["AISLANTE", "frena el calor"], ["MANGOS", "de madera o plástico"], ["FRÍO", "el aislante lo conserva"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "El *aislante* frena el calor.", "Los *mangos* son de madera o plástico.", "Y los aislantes también conservan el *frío*.", CIERRE]},
]
N3 = [
 {"t": "reto", "texto": "¿La campera da calor?", "segundos": 8, "respuesta": "¡No! Guarda el calor del cuerpo", "emoji": "🧥", "titulo": "ABRIGARSE", "sub": "y enfriarse",
  "voz": ["Desafío: ¿la campera nos da *calor*?", "¡No! Guarda el calor del *cuerpo*.", "Hoy: abrigarse y enfriarse."]},
 {"t": "zoom", "niveles": [{"emoji": "🧥", "txt": "LA CAMPERA"}, {"emoji": "🧶", "txt": "TELA GRUESA"}, {"emoji": "🧍", "txt": "TU CUERPO"}, {"emoji": "♨️", "txt": "¡TU CALOR!"}],
  "voz": ["Miremos la campera de cerca.", "Es de una *tela* gruesa.", "Adentro está tu *cuerpo*.", "¡Y la tela guarda tu *calor*!"]},
 {"t": "errores", "items": [{"mal": "La campera fabrica calor", "bien": "La campera guarda el calor del cuerpo"}],
  "voz": ["Ojo con este error.", "La campera *no* fabrica calor.", "Guarda el calor que hace tu *cuerpo*."]},
 {"t": "tabla", "titulo": "¿QUÉ HAGO?", "columnas": ["CON FRÍO", "CON CALOR"], "filas": [["🧥 Campera", "👕 Ropa liviana"], ["🧣 Bufanda", "🌳 Sombra"], ["☕ Algo caliente", "💧 Agua fresca"]],
  "voz": ["Con *frío*, buscamos guardar el calor.", "Campera, bufanda y algo calentito.", "Con *calor*, buscamos refrescarnos.", "Ropa liviana, sombra y agua fresca."]},
 {"t": "unir", "titulo": "CADA COSA CON SU USO", "pares": [["SOPLAR LA SOPA", "enfriarla"], ["FRAZADA", "guardar calor"], ["SOMBRA", "refrescarse"]], "mezclar": True,
  "voz": ["Unamos cada cosa con su uso.", "*Soplar* la sopa la enfría.", "La *frazada* guarda el calor.", "La *sombra* nos refresca."]},
 {"t": "pregunta", "pregunta": "Hace mucho frío: ¿qué te ponés?", "opciones": ["UNA CAMPERA", "UNA REMERA"], "correcta": 0,
  "voz": ["Ahora vos: hace mucho frío.", "¿Qué guarda mejor tu calor?", "¡Una *campera*!"]},
 {"t": "resumen", "items": [["CUERPO", "hace su calor"], ["ABRIGO", "lo guarda"], ["CALOR", "ropa liviana y sombra"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "El *cuerpo* hace su propio calor.", "El *abrigo* lo guarda.", "Con calor: ropa liviana y *sombra*.", CIERRE]},
]
N4 = [
 {"t": "historia", "personaje": NINA, "lugar": "☕", "lineas": ["Nina quiere una taza nueva.", "¿De qué material la hace?"], "titulo": "ELIJO MATERIALES", "sub": "para una taza",
  "voz": ["Nina quiere tomar *chocolate caliente*.", "Va a diseñar su propia *taza*.", "¿De qué material la hace?"]},
 {"t": "pasos", "titulo": "DISEÑO MI TAZA", "items": [{"txt": "Pienso qué necesita", "emoji": "❓"}, {"txt": "Elijo el material", "emoji": "🧱"}, {"txt": "Le pongo manija", "emoji": "✋"}, {"txt": "La pruebo", "emoji": "🧪"}],
  "voz": ["Nina sigue estos pasos.", "Primero piensa qué *necesita* la taza.", "Después elige el *material*.", "Le pone una *manija*.", "¡Y la *prueba*!"]},
 {"t": "pistas", "problema": "¿Qué material elige?", "pistas": ["No quema la mano", "Aguanta lo caliente", "Es de barro cocido"], "respuesta": "¡La cerámica! 🍵",
  "voz": ["Un desafío: ¿qué material elige?", "Pista uno: no quema la *mano*.", "Pista dos: aguanta lo *caliente*.", "Pista tres: es de *barro* cocido.", "¡La *cerámica*!"]},
 {"t": "dilema", "situacion": "Leo quiere una taza de metal fino", "emoji": "🥫", "a": {"txt": "Taza de metal fino", "consecuencia": "¡Se quema la mano!", "emoji": "😣"}, "b": {"txt": "Taza de cerámica", "consecuencia": "Toma tranquilo", "emoji": "😊"},
  "voz": ["Leo quiere una taza de *metal* fino.", "Con chocolate caliente, ¡se quemaría la mano!", "Con *cerámica*, toma tranquilo."]},
 {"t": "pregunta", "pregunta": "Para una olla que hierve agua, ¿qué material?", "opciones": ["METAL", "PAPEL"], "correcta": 0,
  "voz": ["Ahora vos: ¿y para una *olla*?", "Ahí sí queremos que pase el calor.", "¡De *metal*!"]},
 {"t": "resumen", "items": [["PENSAR", "qué necesita"], ["ELEGIR", "el mejor material"], ["PROBAR", "antes de usar"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Primero *pensamos* qué necesita el objeto.", "Después *elegimos* el mejor material.", "Y lo *probamos* antes de usarlo.", CIERRE]},
]
for n, E in ((1, N1), (2, N2), (3, N3), (4, N4)):
    slug = f'medio-nat3-m10-n{n}'
    L = {"slug": slug, "step_id": STEP[n], "materia": "Ciencias Naturales 3", "titulo": TIT[n], "sub": f"Ciencias Naturales 3 · Misión 10 · Nivel {n}", "estilo": "primeros", "escenas": E}
    json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(E), 'escenas')
