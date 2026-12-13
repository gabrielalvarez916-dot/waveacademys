# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 (Nivel Medio, 3.º año) · Misión 2 · Clasificar seres vivos: las 4 clases animadas.
Regla de primeros años. Metáfora del año: Nina, investigadora con su cuaderno de campo.
Genera tools/medio/clase/lecciones/medio-nat3-m2-n<N>.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
STEP = {1: '5922f939-dce6-4222-a173-fa5fa6efe116', 2: 'fa5085bd-c26b-4d3e-99b0-94c1c635ab35', 3: '94127682-be78-4ad1-b32d-6f52c2655ea4', 4: '3a7fc398-c84a-4588-81c3-59ad2009faac'}
TIT = {1: 'Elegir un criterio', 2: 'Claves para identificar', 3: 'Vertebrados e invertebrados', 4: 'Armo mi clasificación'}
NINA = {"nombre": "Nina", "emoji": "👩‍🔬"}
FIN = {'titulo': '¡CLASE TERMINADA!', 'sub': 'Ahora, a practicar 🚀'}
CIERRE = "¡Muy bien! Ahora, *a practicar*."


N1 = [
 {"t": "gancho", "grande": "🐕🕊️🐟🦋", "final": "¿Cómo los ordenamos?", "titulo": "CLASIFICAR", "sub": "seres vivos",
  "voz": ["Nina tiene fotos de muchos animales.", "¡Están todas mezcladas! ¿Cómo las ordena?", "Hoy aprendemos a *clasificar* seres vivos."]},
 {"t": "definicion", "palabra": "CLASIFICAR", "texto": "Armar grupos con lo que se parece", "emoji": "🗂️",
  "voz": ["*Clasificar* es armar grupos.", "En cada grupo va lo que se *parece*."]},
 {"t": "definicion", "palabra": "CRITERIO", "texto": "Lo que elegimos mirar para agrupar", "emoji": "🔎",
  "voz": ["Primero elegimos un *criterio*.", "Es la característica que vamos a mirar."]},
 {"t": "clasificar", "cajas": [{"cab": "VUELAN", "emoji": "🪽"}, {"cab": "CAMINAN", "emoji": "🦶"}, {"cab": "NADAN", "emoji": "🌊"}], "fichas": [{"txt": "🕊️ Paloma", "caja": 0}, {"txt": "🐕 Perro", "caja": 1}, {"txt": "🐟 Pez", "caja": 2}],
  "voz": ["Criterio: *cómo se mueven*.", "La *paloma* vuela.", "El *perro* camina.", "Y el *pez* nada."]},
 {"t": "prediccion", "pregunta": "Si cambio el criterio, ¿los grupos cambian?", "a": {"txt": "Sí, cambian", "emoji": "🔄"}, "b": {"txt": "No, quedan iguales", "emoji": "🟰"}, "correcta": "a", "resultado": "¡Cambian! Otro criterio, otros grupos",
  "voz": ["¿Qué pasa si cambiamos el criterio?", "¿Los grupos cambian o quedan iguales?", "¡*Cambian*! Con otro criterio, salen otros grupos."]},
 {"t": "venn", "a": "VUELAN", "b": "VIVEN EN EL AGUA", "itemsA": ["🕊️ Paloma", "🦋 Mariposa"], "itemsB": ["🐟 Pez", "🐙 Pulpo"], "ambos": ["🦆 Pato"],
  "voz": ["Ahora miramos *dos* criterios juntos.", "La paloma y la mariposa *vuelan*.", "El pez y el pulpo viven en el *agua*.", "¡El *pato* vuela y también nada!"],
  "sticker": {"txt": "🦆✨", "paso": 3}},
 {"t": "pregunta", "pregunta": "Con el criterio «dónde vive», ¿dónde va la ballena?", "opciones": ["EN EL AGUA", "EN LA TIERRA"], "correcta": 0,
  "voz": ["Ahora vos: ¿dónde va la *ballena*?", "Pensá dónde vive.", "¡En el *agua*!"]},
 {"t": "resumen", "items": [["CLASIFICAR", "armar grupos"], ["CRITERIO", "lo que miramos"], ["GRUPOS", "cambian con el criterio"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "*Clasificar* es armar grupos.", "El *criterio* es lo que miramos.", "Con otro criterio, los *grupos* cambian.", CIERRE]},
]
N2 = [
 {"t": "historia", "personaje": NINA, "lugar": "🌳", "lineas": ["Nina encuentra un bichito en el patio.", "No sabe cómo se llama. ¿Qué será?"], "titulo": "LA CLAVE", "sub": "para identificar",
  "voz": ["Nina encuentra un *bichito* en el patio.", "No sabe cómo se llama.", "Hoy: la *clave* para identificar seres vivos."]},
 {"t": "definicion", "palabra": "CLAVE", "texto": "Preguntas de sí o no, una detrás de otra", "emoji": "🔑",
  "voz": ["Una *clave* es una lista de preguntas.", "Se responden con *sí* o *no*, en orden."]},
 {"t": "flujo", "titulo": "LA CLAVE DE NINA", "items": ["¿Tiene patas? SÍ", "¿Tiene 6 patas? SÍ", "¡Es una hormiga!"],
  "voz": ["Primera pregunta: ¿tiene *patas*? Sí.", "Segunda: ¿tiene *seis* patas? Sí.", "¡Llegamos al nombre: es una *hormiga*!"]},
 {"t": "pistas", "problema": "¿Qué ser vivo es?", "pistas": ["Tiene patas", "No tiene 6 patas", "Tiene plumas"], "respuesta": "¡La gallina! 🐔",
  "voz": ["Ahora un desafío: ¿qué ser vivo es?", "Pista uno: tiene *patas*.", "Pista dos: no tiene *seis* patas.", "Pista tres: tiene *plumas*.", "¡Es la *gallina*!"]},
 {"t": "errores", "items": [{"mal": "¿Es un ser vivo? (los dos dicen sí)", "bien": "¿Tiene plumas? (uno sí, otro no)"}],
  "voz": ["Ojo: una buena pregunta *separa* a dos.", "Si los dos dicen sí, la pregunta *no sirve*."]},
 {"t": "quiz4", "pregunta": "¿Qué pregunta separa a la paloma del perro?", "opciones": ["¿Tiene plumas?", "¿Respira?", "¿Come?"], "correcta": 0,
  "voz": ["Ahora vos: ¿qué pregunta *separa* a la paloma del perro?", "Pensá: uno tiene que decir sí y el otro no.", "¡*¿Tiene plumas?* La paloma sí, el perro no."]},
 {"t": "resumen", "items": [["CLAVE", "preguntas de sí o no"], ["EN ORDEN", "una detrás de otra"], ["AL FINAL", "el nombre"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "La *clave* tiene preguntas de sí o no.", "Se responden *en orden*.", "Al final, llegamos al *nombre*.", CIERRE]},
]
N3 = [
 {"t": "reto", "texto": "¿Tenés huesos en la espalda?", "segundos": 8, "respuesta": "¡Sí! Tocá tu columna", "emoji": "🦴", "titulo": "VERTEBRADOS", "sub": "e invertebrados",
  "voz": ["Desafío: ¿tenés *huesos* en la espalda?", "¡Sí! Tocate la espalda: es tu *columna*.", "Hoy: *vertebrados e invertebrados*."]},
 {"t": "zoom", "niveles": [{"emoji": "🐕", "txt": "EL PERRO"}, {"emoji": "🩻", "txt": "POR DENTRO"}, {"emoji": "🦴", "txt": "HUESOS"}, {"emoji": "🔗", "txt": "¡COLUMNA VERTEBRAL!"}],
  "voz": ["Miremos al *perro*.", "Ahora, *por dentro*.", "Tiene *huesos* que sostienen su cuerpo.", "En la espalda, la *columna vertebral*."]},
 {"t": "definicion", "palabra": "VERTEBRADOS", "texto": "Animales con huesos y columna vertebral", "emoji": "🦴",
  "voz": ["Los animales con columna son *vertebrados*.", "Como el perro, el pez y la gallina."]},
 {"t": "definicion", "palabra": "INVERTEBRADOS", "texto": "Animales sin huesos ni columna", "emoji": "🐌",
  "voz": ["Los animales sin huesos son *invertebrados*.", "Como la lombriz, el caracol y la hormiga."]},
 {"t": "matriz", "titulo": "¿CÓMO SE PROTEGEN?", "celdas": [{"cab": "🪱 LOMBRIZ", "txt": "Cuerpo blando"}, {"cab": "🐌 CARACOL", "txt": "Caparazón"}, {"cab": "🐜 HORMIGA", "txt": "Cubierta dura"}, {"cab": "🐙 PULPO", "txt": "Cuerpo blando"}],
  "voz": ["¿Cómo se protegen sin huesos?", "La *lombriz* es blanda.", "El *caracol* tiene caparazón.", "La *hormiga* tiene una cubierta dura.", "Y el *pulpo* también es blando."]},
 {"t": "vof", "afirmacion": "Todos los animales tienen huesos", "emoji": "🤔", "verdadero": False, "explicacion": "¡Los invertebrados no!",
  "voz": ["¿Verdadero o falso? Todos los animales tienen huesos.", "Pensá en la lombriz…", "¡*Falso*! Los invertebrados no tienen huesos."]},
 {"t": "pregunta", "pregunta": "El caracol, ¿es vertebrado o invertebrado?", "opciones": ["INVERTEBRADO", "VERTEBRADO"], "correcta": 0,
  "voz": ["Ahora vos: ¿el caracol tiene huesos?", "Su caparazón no es un hueso.", "¡Es *invertebrado*!"]},
 {"t": "resumen", "items": [["VERTEBRADOS", "con huesos"], ["COLUMNA", "huesitos de la espalda"], ["INVERTEBRADOS", "sin huesos"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Los *vertebrados* tienen huesos.", "La *columna* son los huesitos de la espalda.", "Los *invertebrados* no tienen huesos.", CIERRE]},
]
N4 = [
 {"t": "chat", "contacto": {"nombre": "Leo", "emoji": "👦"}, "mensajes": [{"yo": False, "txt": "Nina, ¿me ayudás con mis fotos? 📸"}, {"yo": False, "txt": "¡Son de animales y están todas mezcladas!"}, {"yo": True, "txt": "¡Armemos un cuadro! 🗂️"}], "titulo": "ARMO MI", "sub": "clasificación",
  "voz": ["Leo le escribe a Nina: ¿me ayudás?", "Tiene fotos de animales *mezcladas*.", "Nina tiene una idea: ¡un *cuadro*!", "Hoy: *armo mi clasificación*."]},
 {"t": "pasos", "titulo": "LOS PASOS", "items": [{"txt": "Elijo los seres vivos", "emoji": "📸"}, {"txt": "Elijo un criterio", "emoji": "🔎"}, {"txt": "Armo el cuadro", "emoji": "🗂️"}, {"txt": "Ubico cada uno", "emoji": "✅"}],
  "voz": ["Seguimos cuatro pasos.", "Elegimos los *seres vivos*.", "Elegimos *un* criterio.", "Armamos el *cuadro* con sus columnas.", "Y *ubicamos* a cada uno."]},
 {"t": "tabla", "titulo": "¿DÓNDE VIVEN?", "columnas": ["AGUA", "TIERRA"], "filas": [["🐟 Pez", "🐄 Vaca"], ["🐙 Pulpo", "🐜 Hormiga"]],
  "voz": ["El criterio es: *dónde viven*.", "El pez va en *agua*; la vaca, en *tierra*.", "El pulpo, en *agua*; la hormiga, en *tierra*."]},
 {"t": "personaje", "personaje": NINA, "lineas": [{"txt": "Ahora reviso uno por uno", "animo": "piensa"}, {"txt": "¡Leo puso el pulpo en tierra!", "animo": "sorpresa"}, {"txt": "Lo paso a la columna del agua", "animo": "feliz"}],
  "voz": ["Al final, Nina *revisa* uno por uno.", "¡Leo había puesto el pulpo en *tierra*!", "Nina lo pasa a la columna del *agua*."]},
 {"t": "consejo", "titulo": "UN SOLO GRUPO", "texto": "Cada ser vivo va en un solo grupo", "emoji": "☝️",
  "voz": ["Recordá: cada ser vivo va en *un solo* grupo."]},
 {"t": "pregunta", "pregunta": "Criterio: ¿tiene huesos? ¿Dónde va la araña?", "opciones": ["INVERTEBRADOS", "VERTEBRADOS"], "correcta": 0,
  "voz": ["Ahora vos: ¿dónde va la *araña*?", "Pensá: ¿tiene huesos?", "¡En *invertebrados*!"]},
 {"t": "logro", "titulo": "¡MISIÓN CUMPLIDA!", "items": ["Un criterio", "Un cuadro", "Revisar al final"], "xp": 50, "fin": FIN,
  "voz": ["¡Lo lograste! Ya sabés clasificar.", "Un *criterio*, un *cuadro* y revisar al final.", CIERRE]},
]
for n, E in ((1, N1), (2, N2), (3, N3), (4, N4)):
    slug = f'medio-nat3-m2-n{n}'
    L = {"slug": slug, "step_id": STEP[n], "materia": "Ciencias Naturales 3", "titulo": TIT[n], "sub": f"Ciencias Naturales 3 · Misión 2 · Nivel {n}", "estilo": "primeros", "escenas": E}
    json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(E), 'escenas')
