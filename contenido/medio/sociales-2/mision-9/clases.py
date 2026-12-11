# -*- coding: utf-8 -*-
"""Ciencias Sociales 2 (Nivel Medio, 2.º año) · Misión 9 · Acceso desigual a bienes y servicios: las 4 clases animadas.
Regla de primeros años. Metáfora del año: Lola, reportera del barrio (compara barrios y propone mejoras).
Genera tools/medio/clase/lecciones/medio-soc2-m9-n<N>.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
STEP = {1: '9c8702e9-97eb-4992-bd74-dcf333e07659', 2: 'a8a2c51f-3dfc-4c2b-a147-981d646916af', 3: 'ddbb783f-e82e-479e-a6e8-de0f7cca62d9', 4: 'e23030d2-b9e9-4c92-91ba-4cb1c4479d7a'}
TIT = {1: 'Quién tiene un servicio y quién no', 2: 'El derecho a una vivienda y a la salud', 3: 'La ayuda solidaria entre vecinos', 4: 'Propuestas para mejorar el barrio'}
FIN = {'titulo': '¡CLASE TERMINADA!', 'sub': 'Ahora, a practicar 🚀'}
CIERRE = "¡Muy bien! Ahora, *a practicar*."

N1 = [
 {"t": "reto", "texto": "¿De dónde sale el agua en todas las casas?", "segundos": 8, "respuesta": "¡No en todas sale de la canilla!", "emoji": "🚰", "titulo": "¿QUIÉN TIENE", "sub": "un servicio y quién no?",
  "voz": ["Desafío: ¿de dónde sale el agua en *todas* las casas?", "¡No en todas sale de la *canilla*!", "Hoy: *quién tiene un servicio y quién no*."]},
 {"t": "clasificar", "cajas": [{"cab": "BIENES", "emoji": "🛍️"}, {"cab": "SERVICIOS", "emoji": "🚰"}], "fichas": [{"txt": "ROPA", "caja": 0}, {"txt": "JUGUETE", "caja": 0}, {"txt": "AGUA", "caja": 1}, {"txt": "COLECTIVO", "caja": 1}],
  "voz": ["Lola separa *bienes* y *servicios*.", "La ropa y los juguetes se compran: son *bienes*.", "El agua y el colectivo nos los dan: son *servicios*."]},
 {"t": "versus", "titulo": "DOS BARRIOS", "a": {"txt": "LAS FLORES", "emoji": "🏘️", "datos": ["agua de la canilla", "calles con luz"]}, "b": {"txt": "EL MONTE", "emoji": "🏚️", "datos": ["agua con baldes", "calles oscuras"]}, "gana": "empate", "veredicto": "¡Los dos merecen lo mismo!",
  "voz": ["Lola compara *dos barrios* con su micrófono.", "En Las Flores el agua sale de la *canilla*.", "En El Monte buscan el agua con *baldes*.", "¡Los dos merecen tener lo mismo!"]},
 {"t": "datoloco", "texto": "Hay familias que caminan cada día para buscar agua", "emoji": "🪣",
  "voz": ["¿Sabías qué?", "¡Hay familias que *caminan* cada día para buscar agua!"]},
 {"t": "pregunta", "pregunta": "Si no todos tienen lo mismo, ¿cómo es?", "opciones": ["DESIGUAL", "IGUAL"], "correcta": 0,
  "voz": ["Ahora vos: si no todos tienen lo mismo, ¿cómo es?", "Pensá en los dos barrios.", "¡Es *desigual*!"]},
 {"t": "errores", "items": [{"mal": "Todos tienen los mismos servicios", "bien": "Algunos barrios no los tienen"}],
  "voz": ["Ojo con este error.", "No todos tienen los servicios: algunos barrios *no los tienen*."]},
 {"t": "resumen", "items": [["BIEN", "algo que se compra"], ["SERVICIO", "agua, luz, colectivo"], ["DESIGUAL", "no todos tienen lo mismo"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Un *bien* es algo que se compra.", "Un *servicio* es agua, luz o colectivo.", "*Desigual* es cuando no todos tienen lo mismo.", CIERRE]},
]
N2 = [
 {"t": "historia", "personaje": {"nombre": "Mati", "emoji": "👦"}, "lugar": "🏠", "lineas": ["Llueve fuerte en el barrio.", "En la casa de Mati entra agua por el techo."], "titulo": "VIVIENDA", "sub": "y salud",
  "voz": ["Llueve fuerte en el barrio de Lola.", "En la casa de Mati entra agua por el *techo*.", "Hoy: *el derecho a una vivienda y a la salud*."]},
 {"t": "definicion", "palabra": "VIVIENDA DIGNA", "texto": "Una casa segura para vivir", "emoji": "🏠",
  "voz": ["Una *vivienda digna* es una casa *segura*.", "Nos cuida de la lluvia y del frío."]},
 {"t": "partes", "emoji": "🏠", "titulo": "UNA VIVIENDA DIGNA", "partes": [{"txt": "TECHO SIN GOTERAS", "x": 0, "y": -0.8}, {"txt": "PAREDES FIRMES", "x": -0.8, "y": 0}, {"txt": "AGUA Y BAÑO", "x": 0.8, "y": 0}, {"txt": "LUZ", "x": 0, "y": 0.8}],
  "voz": ["¿Qué tiene una *vivienda digna*?", "Un *techo* que no deja pasar la lluvia.", "*Paredes* firmes.", "*Agua* y baño.", "Y *luz*."]},
 {"t": "mazo", "titulo": "DERECHOS DE TODOS", "items": [{"frente": "VIVIENDA", "dorso": "una casa segura", "emoji": "🏠"}, {"frente": "SALUD", "dorso": "que nos curen y cuiden", "emoji": "🩺"}, {"frente": "HOSPITAL PÚBLICO", "dorso": "atiende sin pagar", "emoji": "🏥"}],
  "voz": ["*Vivienda*: todos tenemos derecho a una casa segura.", "*Salud*: que nos curen y nos cuiden.", "El *hospital público* atiende sin pagar."]},
 {"t": "pregunta", "pregunta": "¿Hay que pagar en el hospital público?", "opciones": ["NO", "SÍ"], "correcta": 0,
  "voz": ["Ahora vos: ¿hay que pagar en el hospital público?", "Pensá en el derecho a la salud.", "¡*No*! Es para todos."]},
 {"t": "consejo", "titulo": "ES PARA TODOS", "texto": "La salud y la vivienda son derechos", "emoji": "🤝",
  "voz": ["Truco: la salud y la vivienda son *derechos de todos*."]},
 {"t": "resumen", "items": [["VIVIENDA DIGNA", "casa segura"], ["SALUD", "que nos curen y cuiden"], ["DERECHO", "para todas las personas"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Una *vivienda digna* es una casa segura.", "La *salud* es que nos curen y nos cuiden.", "Son *derechos* de todas las personas.", CIERRE]},
]
N3 = [
 {"t": "chat", "contacto": {"nombre": "Vecinos del barrio", "emoji": "🏘️"}, "mensajes": [{"yo": False, "txt": "Se rompió el techo de Doña Ana 😟"}, {"yo": True, "txt": "¡Vamos todos a ayudar!"}], "titulo": "AYUDA", "sub": "solidaria",
  "voz": ["Llega un mensaje: se rompió el techo de Doña Ana.", "Lola responde: ¡vamos *todos* a ayudar!", "Hoy: *la ayuda solidaria entre vecinos*."]},
 {"t": "historieta", "titulo": "EL TECHO DE DOÑA ANA", "vinetas": [{"emojis": ["🏚️", "🌧️"], "txt": "Se rompió el techo"}, {"emojis": ["👨‍👩‍👧", "🔨"], "txt": "Llegan los vecinos"}, {"emojis": ["🏠", "✨"], "txt": "¡Techo nuevo!"}, {"emojis": ["👵", "💛"], "txt": "¡Gracias, vecinos!"}],
  "voz": ["Con la lluvia se rompió el techo de Doña Ana.", "Llegan los vecinos con *herramientas*.", "Entre todos arreglan el techo.", "¡Eso es ser *solidario*!"]},
 {"t": "definicion", "palabra": "SOLIDARIDAD", "texto": "Ayudar sin esperar nada a cambio", "emoji": "🤝",
  "voz": ["Eso tiene un nombre: *solidaridad*.", "Es ayudar sin esperar *nada* a cambio."]},
 {"t": "dilema", "situacion": "Llega el frío y un compañero no tiene abrigo", "emoji": "🧥", "a": {"txt": "Juntamos abrigos en el ropero", "consecuencia": "Todos pasan el invierno abrigados", "emoji": "🤝"}, "b": {"txt": "No hacemos nada", "consecuencia": "El compañero pasa frío", "emoji": "🥶"},
  "voz": ["Llega el frío y un compañero no tiene *abrigo*.", "Si juntamos abrigos, todos están *abrigados*.", "Si no hacemos nada, el compañero pasa frío."]},
 {"t": "pregunta", "pregunta": "¿Qué es la solidaridad?", "opciones": ["AYUDAR SIN ESPERAR NADA", "VENDER COSAS"], "correcta": 0,
  "voz": ["Ahora vos: ¿qué es la *solidaridad*?", "Pensá en el techo de Doña Ana.", "¡Ayudar *sin esperar nada* a cambio!"]},
 {"t": "consejo", "titulo": "JUNTOS", "texto": "Solos se puede poco, juntos se puede mucho", "emoji": "🤝",
  "voz": ["Truco: solos se puede poco, *juntos* se puede mucho."]},
 {"t": "resumen", "items": [["SOLIDARIDAD", "ayudar sin esperar nada"], ["COMEDOR", "cocinar y compartir"], ["ROPERO", "juntar y regalar ropa"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "*Solidaridad* es ayudar sin esperar nada.", "En el *comedor* se cocina y se comparte.", "En el *ropero* se junta y se regala ropa.", CIERRE]},
]
N4 = [
 {"t": "noticia", "cinta": "BARRIO", "titular": "¡La plaza está a oscuras!", "bajada": "Los vecinos buscan una solución", "emoji": "🌙", "titulo": "PROPUESTAS", "sub": "para mejorar el barrio",
  "voz": ["¡Noticia: la plaza del barrio está *a oscuras*!", "Los vecinos buscan una solución.", "Hoy: *propuestas para mejorar el barrio*."]},
 {"t": "flujo", "titulo": "PASO A PASO", "items": ["VEMOS EL PROBLEMA", "PENSAMOS UNA PROPUESTA", "VOTAMOS", "ESCRIBIMOS UNA CARTA"],
  "voz": ["Primero, *vemos* el problema.", "Después, pensamos una *propuesta*.", "La charlamos y la *votamos*.", "Y escribimos una *carta* al municipio."]},
 {"t": "pasos", "titulo": "LA PLAZA DE LOLA", "items": [{"txt": "Ven la plaza oscura", "emoji": "🌑"}, {"txt": "Proponen poner luces", "emoji": "💡"}, {"txt": "Votan en la plaza", "emoji": "🗳️"}, {"txt": "Mandan la carta", "emoji": "✉️"}],
  "voz": ["Veamos qué hicieron Lola y sus vecinos.", "Vieron que la plaza estaba *oscura*.", "Propusieron poner *luces*.", "Lo *votaron* entre todos.", "Y mandaron una *carta* al municipio."]},
 {"t": "escape", "titulo": "LA PUERTA DEL BARRIO", "candados": [{"p": "PLAZA A OSCURAS", "r": "LUCES"}, {"p": "CALLE CON POZOS", "r": "ARREGLARLA"}, {"p": "ESQUINA PELIGROSA", "r": "SEMÁFORO"}],
  "voz": ["¡Para mejorar el barrio, abrimos los candados!", "Plaza a oscuras: poner *luces*.", "Calle con pozos: *arreglarla*.", "Esquina peligrosa: un *semáforo*.", "¡Escapamos!"]},
 {"t": "pregunta", "pregunta": "¿Los chicos pueden proponer ideas?", "opciones": ["SÍ", "NO"], "correcta": 0,
  "voz": ["Ahora vos: ¿los chicos pueden proponer ideas?", "Pensá en Lola y su micrófono.", "¡*Sí*! Tu idea puede mejorar el barrio."]},
 {"t": "logro", "titulo": "¡NIVEL SUPERADO!", "items": ["Veo el problema", "Pienso una propuesta", "La pido con una carta"], "xp": 30,
  "voz": ["Aprendiste a *ver* el problema.", "A pensar una *propuesta*.", "Y a pedirla con una *carta*.", CIERRE]},
]
for n, E in ((1, N1), (2, N2), (3, N3), (4, N4)):
    slug = f'medio-soc2-m9-n{n}'
    L = {"slug": slug, "step_id": STEP[n], "materia": "Ciencias Sociales 2", "titulo": TIT[n], "sub": f"Ciencias Sociales 2 · Misión 9 · Nivel {n}", "estilo": "primeros", "escenas": E}
    json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(E), 'escenas')
