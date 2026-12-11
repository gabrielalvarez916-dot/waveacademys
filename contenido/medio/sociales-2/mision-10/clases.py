# -*- coding: utf-8 -*-
"""Ciencias Sociales 2 (Nivel Medio, 2.º año) · Misión 10 · Cómo conocemos el pasado: las 4 clases animadas.
Regla de primeros años. Metáfora del año: Lola, reportera del barrio (investiga el pasado).
Genera tools/medio/clase/lecciones/medio-soc2-m10-n<N>.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
STEP = {1: 'dd6fa7d0-8e42-4fb3-bbb1-2c1fe9a6448a', 2: 'a298af44-aa74-4d3f-aab9-4367e617bc5e', 3: 'ef67c92f-9817-4690-9066-55d5b55746d9', 4: '14e32aee-aacd-4e61-a9c8-c1214b1b1cde'}
TIT = {1: 'Preguntas para un testimonio', 2: 'Fotos antiguas como fuentes', 3: 'Objetos que cuentan historias', 4: 'Comparamos dos épocas'}
FIN = {'titulo': '¡CLASE TERMINADA!', 'sub': 'Ahora, a practicar 🚀'}
CIERRE = "¡Muy bien! Ahora, *a practicar*."

N1 = [
 {"t": "chat", "contacto": {"nombre": "Abuelo Juan", "emoji": "👴"}, "mensajes": [{"yo": True, "txt": "Abuelo, ¿cómo era el barrio antes?"}, {"yo": False, "txt": "¡Vení que te cuento! 😄"}], "titulo": "PREGUNTAS", "sub": "para un testimonio",
  "voz": ["Lola le escribe al abuelo: ¿cómo era el barrio *antes*?", "El abuelo responde: ¡vení que te cuento!", "Hoy: *preguntas para un testimonio*."]},
 {"t": "definicion", "palabra": "TESTIMONIO", "texto": "Lo que cuenta alguien que vivió algo", "emoji": "🎤",
  "voz": ["Un *testimonio* es lo que cuenta una persona.", "Una persona que *vivió* lo que cuenta."]},
 {"t": "unir", "titulo": "PALABRAS PARA PREGUNTAR", "pares": [["¿DÓNDE?", "un lugar"], ["¿CUÁNDO?", "un momento"], ["¿QUIÉN?", "una persona"]], "mezclar": True,
  "voz": ["Unimos cada palabra con lo que pregunta.", "*¿Dónde?* pregunta por un lugar.", "*¿Cuándo?* pregunta por un momento.", "*¿Quién?* pregunta por una persona."]},
 {"t": "personaje", "personaje": {"nombre": "Abuelo Juan", "emoji": "👴"}, "lineas": [{"txt": "Vivía en una casa con patio.", "animo": "feliz"}, {"txt": "Jugaba a la bolita en la vereda.", "animo": "feliz"}, {"txt": "¡La calle era de tierra!", "animo": "sorpresa"}],
  "voz": ["Vivía en una casa con *patio*.", "Jugaba a la *bolita* en la vereda.", "¡La calle era de *tierra*!"]},
 {"t": "pregunta", "pregunta": "¿Qué hace Lola mientras el abuelo habla?", "opciones": ["ESCUCHA Y ANOTA", "SE VA A JUGAR"], "correcta": 0,
  "voz": ["Ahora vos: ¿qué hace Lola mientras el abuelo habla?", "Pensá en una buena reportera.", "¡*Escucha* y *anota*!"]},
 {"t": "consejo", "titulo": "PREGUNTÁ Y ESCUCHÁ", "texto": "Los mayores saben mucho del pasado", "emoji": "👂",
  "voz": ["Truco: preguntá y *escuchá* a los mayores."]},
 {"t": "resumen", "items": [["TESTIMONIO", "lo que cuenta alguien"], ["PASADO", "lo que ya pasó"], ["PREGUNTAS", "dónde, cuándo, quién"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Un *testimonio* es lo que cuenta alguien.", "El *pasado* es lo que ya pasó.", "Preguntamos *dónde*, cuándo y quién.", CIERRE]},
]
N2 = [
 {"t": "gancho", "emoji": "📷", "final": "🕵️", "titulo": "FOTOS ANTIGUAS", "sub": "como fuentes",
  "voz": ["El abuelo le muestra a Lola una *foto vieja*.", "¿Qué pistas esconde?", "Hoy: *fotos antiguas como fuentes*."]},
 {"t": "definicion", "palabra": "FUENTE", "texto": "Algo que nos da pistas del pasado", "emoji": "🔎",
  "voz": ["Una *fuente* nos da pistas del pasado.", "Una *foto antigua* es una fuente."]},
 {"t": "zoom", "niveles": [{"emoji": "🖼️", "txt": "LA FOTO"}, {"emoji": "🛤️", "txt": "CALLE DE TIERRA"}, {"emoji": "🐴", "txt": "UN CARRO"}, {"emoji": "🎩", "txt": "UN SOMBRERO"}],
  "voz": ["Miramos la foto con *lupa*.", "La calle es de *tierra*.", "Pasa un *carro* con caballo.", "¡Y un señor con *sombrero*!"]},
 {"t": "prediccion", "pregunta": "¿Por qué la foto es en blanco y negro?", "a": {"txt": "ANTES NO HABÍA FOTOS DE COLORES", "emoji": "⚫"}, "b": {"txt": "SE BORRARON LOS COLORES", "emoji": "🎨"}, "correcta": "a", "resultado": "Antes las fotos eran en blanco y negro",
  "voz": ["¿Por qué la foto es en *blanco y negro*?", "Pensá…", "¡Antes *no había* fotos de colores!"]},
 {"t": "pregunta", "pregunta": "Una foto de colores con celulares, ¿es vieja o nueva?", "opciones": ["NUEVA", "VIEJA"], "correcta": 0,
  "voz": ["Ahora vos: una foto con *celulares*, ¿es vieja o nueva?", "Pensá en los detalles.", "¡Es *nueva*!"]},
 {"t": "consejo", "titulo": "MIRÁ LOS DETALLES", "texto": "La ropa y los autos dan pistas", "emoji": "🔍",
  "voz": ["Truco: mirá los *detalles* de la foto."]},
 {"t": "resumen", "items": [["FUENTE", "da pistas del pasado"], ["FOTO ANTIGUA", "muestra cómo era"], ["DETALLES", "ropa, calles, autos"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Una *fuente* da pistas del pasado.", "La *foto antigua* muestra cómo era.", "Miramos los *detalles*.", CIERRE]},
]
N3 = [
 {"t": "historia", "personaje": {"nombre": "Abuela Rosa", "emoji": "👵"}, "lugar": "🧳", "lineas": ["La abuela abre un baúl viejo.", "¡Adentro hay objetos misteriosos!"], "titulo": "OBJETOS", "sub": "que cuentan historias",
  "voz": ["La abuela de Lola abre un *baúl* viejo.", "¡Adentro hay objetos *misteriosos*!", "Hoy: *objetos que cuentan historias*."]},
 {"t": "memoria", "titulo": "EL BAÚL", "items": ["PLANCHA DE HIERRO", "TELÉFONO DE DISCO", "RADIO", "MÁQUINA DE ESCRIBIR"], "falta": 1,
  "voz": ["Mirá los objetos del baúl.", "Se tapan… ¡y uno desapareció!", "¡Faltaba el *teléfono de disco*!"]},
 {"t": "antesdespues", "antes": {"cab": "ANTES", "emoji": "☎️", "texto": "Teléfono de disco, fijo en la pared"}, "despues": {"cab": "HOY", "emoji": "📱", "texto": "Celular en el bolsillo"},
  "voz": ["Antes, el teléfono tenía un *disco* y estaba fijo.", "Hoy, el *celular* va en el bolsillo."]},
 {"t": "definicion", "palabra": "MUSEO", "texto": "Donde se guardan y muestran objetos", "emoji": "🏛️",
  "voz": ["En el *museo* se guardan objetos antiguos.", "Los miramos, pero *no los tocamos*."]},
 {"t": "pregunta", "pregunta": "En el museo, ¿se tocan los objetos?", "opciones": ["NO, SE MIRAN", "SÍ, TODOS"], "correcta": 0,
  "voz": ["Ahora vos: ¿se tocan los objetos del museo?", "Pensá en cuidarlos.", "¡*No*! Se miran y se cuidan."]},
 {"t": "errores", "items": [{"mal": "Un objeto viejo no sirve", "bien": "Un objeto viejo cuenta historias"}],
  "voz": ["Ojo con este error.", "Un objeto viejo *cuenta* cómo se vivía antes."]},
 {"t": "resumen", "items": [["OBJETO ANTIGUO", "cuenta cómo se vivía"], ["MUSEO", "guarda y muestra"], ["CUIDAR", "para que duren"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Un *objeto antiguo* cuenta cómo se vivía.", "El *museo* guarda y muestra.", "Los *cuidamos* para que duren.", CIERRE]},
]
N4 = [
 {"t": "reto", "texto": "¿Con qué escribía el abuelo en la escuela?", "segundos": 8, "respuesta": "¡Con pluma y tinta!", "emoji": "✒️", "titulo": "DOS ÉPOCAS", "sub": "antes y hoy",
  "voz": ["Desafío: ¿con qué escribía el abuelo en la escuela?", "¡Con *pluma y tinta*!", "Hoy: *comparamos dos épocas*."]},
 {"t": "linea", "titulo": "TRES ÉPOCAS", "eventos": [{"fecha": "ABUELOS", "txt": "PLUMA Y TINTA", "emoji": "✒️"}, {"fecha": "PAPÁS", "txt": "LAPICERA", "emoji": "🖊️"}, {"fecha": "HOY", "txt": "LÁPIZ Y COMPU", "emoji": "💻"}],
  "voz": ["Cuando los abuelos eran chicos: *pluma y tinta*.", "Cuando los papás eran chicos: *lapicera*.", "¡Hoy: lápiz y *computadora*!"]},
 {"t": "venn", "a": "ESCUELA DE ANTES", "b": "ESCUELA DE HOY", "itemsA": ["TINTA", "CARTAS"], "itemsB": ["COMPU", "MENSAJES"], "ambos": ["GUARDAPOLVO", "RECREO"],
  "voz": ["Comparamos las dos escuelas.", "Antes había *tinta* y cartas.", "Hoy hay *computadoras* y mensajes.", "¡En las dos hay *guardapolvo* y recreo!"]},
 {"t": "definicion", "palabra": "COMPARAR", "texto": "Ver en qué se parecen y en qué no", "emoji": "⚖️",
  "voz": ["*Comparar* es ver en qué se parecen.", "Y en qué son *distintas* dos cosas."]},
 {"t": "pregunta", "pregunta": "¿Todo cambió desde la época del abuelo?", "opciones": ["NO, ALGO SIGUE IGUAL", "SÍ, TODO"], "correcta": 0,
  "voz": ["Ahora vos: ¿todo cambió desde la época del abuelo?", "Pensá en el recreo.", "¡No! Algunas cosas *siguen igual*."]},
 {"t": "resumen", "items": [["ANTES", "pluma, tinta y cartas"], ["HOY", "compu y mensajes"], ["IGUAL", "recreo y guardapolvo"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "*Antes*: pluma, tinta y cartas.", "*Hoy*: computadora y mensajes.", "*Igual*: el recreo y el guardapolvo.", CIERRE]},
]
for n, E in ((1, N1), (2, N2), (3, N3), (4, N4)):
    slug = f'medio-soc2-m10-n{n}'
    L = {"slug": slug, "step_id": STEP[n], "materia": "Ciencias Sociales 2", "titulo": TIT[n], "sub": f"Ciencias Sociales 2 · Misión 10 · Nivel {n}", "estilo": "primeros", "escenas": E}
    json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(E), 'escenas')
