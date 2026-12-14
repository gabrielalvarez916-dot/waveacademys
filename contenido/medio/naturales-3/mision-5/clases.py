# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 (Nivel Medio, 3.º año) · Misión 5 · Invertebrados: las 4 clases animadas.
Regla de primeros años. Metáfora del año: Nina, investigadora con su cuaderno de campo.
Genera tools/medio/clase/lecciones/medio-nat3-m2-n<N>.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
STEP = {1: 'de900d6d-4c42-4288-ad1b-7e8bce958edf', 2: 'b9617e43-ae5b-4938-977e-f7b31ff3deed', 3: 'a5b37f8b-2eef-426b-8096-a6948cae2013', 4: '73deb76d-fa22-4bb5-ad4b-42a6944ceb59'}
TIT = {1: 'Insectos de seis patas', 2: 'Arañas y escorpiones', 3: 'Caracoles, lombrices y medusas', 4: 'Su papel en el ambiente'}
NINA = {"nombre": "Nina", "emoji": "👩‍🔬"}
FIN = {'titulo': '¡CLASE TERMINADA!', 'sub': 'Ahora, a practicar 🚀'}
CIERRE = "¡Muy bien! Ahora, *a practicar*."


N1 = [
 {"t": "reto", "texto": "¿La araña es un insecto?", "segundos": 8, "respuesta": "¡No! Ya vas a ver por qué", "emoji": "🕷️", "titulo": "INSECTOS", "sub": "de seis patas",
  "voz": ["Desafío: ¿la araña es un *insecto*?", "¡No! Hoy vas a descubrir por qué.", "Hoy: los *insectos* de seis patas."]},
 {"t": "definicion", "palabra": "INSECTOS", "texto": "Invertebrados con seis patas y tres partes", "emoji": "🐜",
  "voz": ["Los *insectos* son invertebrados.", "Tienen *seis patas* y el cuerpo en tres partes."]},
 {"t": "zoom", "niveles": [{"emoji": "🐜", "txt": "UNA HORMIGA"}, {"emoji": "🔍", "txt": "CABEZA, TÓRAX, ABDOMEN"}, {"emoji": "🦵", "txt": "6 PATAS"}, {"emoji": "📡", "txt": "2 ANTENAS"}],
  "voz": ["Miremos una *hormiga* de cerca.", "Su cuerpo tiene tres partes: *cabeza*, *tórax* y *abdomen*.", "Del tórax salen sus *seis patas*.", "En la cabeza tiene dos *antenas*."]},
 {"t": "clasificar", "cajas": [{"cab": "INSECTO", "emoji": "✅"}, {"cab": "NO ES INSECTO", "emoji": "❌"}], "fichas": [{"txt": "🐝 Abeja: 6 patas", "caja": 0}, {"txt": "🕷️ Araña: 8 patas", "caja": 1}, {"txt": "🦋 Mariposa: 6 patas", "caja": 0}],
  "voz": ["Contamos las patas para saber.", "La *abeja* tiene seis: es insecto.", "La *araña* tiene ocho: no es insecto.", "La *mariposa* tiene seis: es insecto."]},
 {"t": "ciclo", "titulo": "LA MARIPOSA CAMBIA", "items": ["Huevo", "Oruga", "Capullo", "Mariposa"],
  "voz": ["Algunos insectos cambian mucho al crecer.", "La mariposa empieza como un *huevo*.", "Nace una *oruga* que come hojas.", "La oruga arma un *capullo*.", "¡Y sale una *mariposa*!"],
  "sticker": {"txt": "🦋✨", "paso": 4}},
 {"t": "pregunta", "pregunta": "¿Cuántas patas tiene un insecto?", "opciones": ["SEIS", "OCHO"], "correcta": 0,
  "voz": ["Ahora vos: ¿cuántas patas tiene un insecto?", "Pensá en la hormiga.", "¡*Seis* patas!"]},
 {"t": "resumen", "items": [["INSECTOS", "seis patas"], ["CUERPO", "tres partes"], ["ANTENAS", "dos"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Los *insectos* tienen seis patas.", "Su *cuerpo* tiene tres partes.", "Y tienen dos *antenas*.", CIERRE]},
]
N2 = [
 {"t": "chat", "contacto": {"nombre": "Leo", "emoji": "👦"}, "mensajes": [{"yo": False, "txt": "¡Hay una araña en mi zapatilla! 😱"}, {"yo": True, "txt": "¡No la toques! Avisale a un adulto"}, {"yo": True, "txt": "¿Sabés que no es un insecto? 🤓"}], "titulo": "ARAÑAS", "sub": "y escorpiones",
  "voz": ["Leo encontró una *araña* en su zapatilla.", "Nina le dice: ¡no la toques!", "Y le cuenta que no es un *insecto*.", "Hoy: arañas y *escorpiones*."]},
 {"t": "definicion", "palabra": "ARÁCNIDOS", "texto": "Invertebrados con ocho patas y dos partes", "emoji": "🕷️",
  "voz": ["Las arañas y los escorpiones son *arácnidos*.", "Tienen *ocho patas* y el cuerpo en dos partes."]},
 {"t": "comparar", "a": {"cab": "INSECTO", "texto": "6 patas, 3 partes, antenas", "emoji": "🐜"}, "b": {"cab": "ARÁCNIDO", "texto": "8 patas, 2 partes, sin antenas", "emoji": "🕷️"}, "signo": "≠",
  "voz": ["El insecto tiene *seis* patas y antenas.", "El arácnido tiene *ocho* patas y no tiene antenas.", "¡Son *distintos*!"]},
 {"t": "bloques", "titulo": "DOS ARÁCNIDOS", "items": [{"cab": "🕸️", "txt": "La araña teje tela"}, {"cab": "🦂", "txt": "El escorpión tiene pinzas"}, {"cab": "⚠️", "txt": "Y un aguijón en la cola"}],
  "voz": ["Conozcamos a dos arácnidos.", "La *araña* teje una tela para atrapar insectos.", "El *escorpión* tiene dos pinzas.", "Y en la cola, un *aguijón* con veneno."]},
 {"t": "flujo", "titulo": "SI VES UNO", "items": ["No lo toques", "Avisá a un adulto", "Sacudí el calzado"],
  "voz": ["Algunos tienen veneno: *no los toques*.", "*Avisale* a un adulto.", "Y sacudí la ropa y el *calzado* antes de ponértelos."]},
 {"t": "pregunta", "pregunta": "¿Cuántas patas tiene una araña?", "opciones": ["OCHO", "SEIS"], "correcta": 0,
  "voz": ["Ahora vos: ¿cuántas patas tiene una araña?", "Recordá: es un arácnido.", "¡*Ocho* patas!"]},
 {"t": "resumen", "items": [["ARÁCNIDOS", "ocho patas"], ["ARAÑA", "teje su tela"], ["CUIDADO", "no los toques"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Los *arácnidos* tienen ocho patas.", "La *araña* teje su tela.", "Y con *cuidado*: no los tocamos.", CIERRE]},
]
N3 = [
 {"t": "historia", "personaje": NINA, "lugar": "🌧️", "lineas": ["Llovió toda la noche.", "¡El jardín se llenó de caracoles!"], "titulo": "CUERPO BLANDO", "sub": "caracoles, lombrices y medusas",
  "voz": ["Llovió toda la noche.", "¡El jardín de Nina se llenó de *caracoles*!", "Hoy: caracoles, *lombrices* y medusas."]},
 {"t": "definicion", "palabra": "CUERPO BLANDO", "texto": "Sin huesos, sin patas y se dobla", "emoji": "🐌",
  "voz": ["Estos animales tienen el *cuerpo blando*.", "No tienen huesos ni *patas*."]},
 {"t": "antesdespues", "antes": {"cab": "CARACOL", "emoji": "🐌", "texto": "Con caparazón"}, "despues": {"cab": "BABOSA", "emoji": "🫧", "texto": "Sin caparazón"},
  "voz": ["El *caracol* lleva su caparazón en la espalda.", "La *babosa* es parecida, pero no tiene caparazón."]},
 {"t": "memoria", "titulo": "BLANDITOS", "items": ["🐌 Caracol", "🪱 Lombriz", "🪼 Medusa", "🐙 Pulpo"], "falta": 2,
  "voz": ["Mirá bien estos cuatro animales blanditos.", "Ahora se tapan… ¿cuál desapareció?", "¡La *medusa*! Vive en el mar y tiene tentáculos."]},
 {"t": "dilema", "situacion": "En la playa, Nina ve una medusa en la arena", "emoji": "🏖️", "a": {"txt": "La toca", "consecuencia": "¡Le pica la mano!", "emoji": "😣"}, "b": {"txt": "La mira de lejos", "consecuencia": "Aprende y se cuida", "emoji": "😊"},
  "voz": ["En la playa, Nina ve una *medusa*.", "Si la toca, sus tentáculos le *pican*.", "Si la mira de lejos, aprende y se *cuida*."]},
 {"t": "pregunta", "pregunta": "¿Qué lleva el caracol en la espalda?", "opciones": ["UN CAPARAZÓN", "UNAS ALAS"], "correcta": 0,
  "voz": ["Ahora vos: ¿qué lleva el caracol en la espalda?", "Es su casita.", "¡Un *caparazón*!"]},
 {"t": "resumen", "items": [["CARACOL", "con caparazón"], ["LOMBRIZ", "con anillos"], ["MEDUSA", "en el mar"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "El *caracol* tiene caparazón.", "La *lombriz* tiene anillos.", "La *medusa* vive en el mar.", CIERRE]},
]
N4 = [
 {"t": "noticia", "cinta": "ÚLTIMO MOMENTO", "titular": "¡Las abejas trabajan para todos!", "bajada": "Gracias a ellas hay frutas", "emoji": "🐝", "titulo": "SU PAPEL", "sub": "en el ambiente",
  "voz": ["¡Último momento! Las *abejas* trabajan para todos.", "Gracias a ellas hay *frutas*.", "Hoy: el papel de los invertebrados en el *ambiente*."]},
 {"t": "definicion", "palabra": "POLEN", "texto": "Polvito amarillo de las flores", "emoji": "🌸",
  "voz": ["Las abejas llevan *polen* de flor en flor.", "Así las flores se convierten en *frutos*."]},
 {"t": "unir", "titulo": "CADA UNO, SU TRABAJO", "pares": [["ABEJA", "lleva polen"], ["LOMBRIZ", "mejora el suelo"], ["ARAÑA", "come mosquitos"]], "mezclar": True,
  "voz": ["Cada invertebrado tiene su *trabajo*.", "La *abeja* lleva polen.", "La *lombriz* mejora el suelo.", "La *araña* come mosquitos."]},
 {"t": "prediccion", "pregunta": "Si no hubiera abejas, ¿habría más o menos frutas?", "a": {"txt": "Más frutas", "emoji": "📈"}, "b": {"txt": "Menos frutas", "emoji": "📉"}, "correcta": "b", "resultado": "¡Menos frutas!",
  "voz": ["Pensemos: ¿qué pasaría sin abejas?", "¿Habría más o menos frutas?", "¡*Menos*! Nadie llevaría el polen."]},
 {"t": "consejo", "titulo": "MIRAR SÍ, MOLESTAR NO", "texto": "No matamos bichos sin razón", "emoji": "💚",
  "voz": ["Por eso, no matamos bichos *sin razón*."]},
 {"t": "pregunta", "pregunta": "¿Qué bicho come los mosquitos de la casa?", "opciones": ["LA ARAÑA", "LA ABEJA"], "correcta": 0,
  "voz": ["Ahora vos: ¿quién come los mosquitos?", "Pensá en la tela.", "¡La *araña*!"]},
 {"t": "resumen", "items": [["ABEJAS", "polen y frutos"], ["LOMBRICES", "suelo rico"], ["ARAÑAS", "comen mosquitos"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Las *abejas* llevan polen y hay frutos.", "Las *lombrices* dejan el suelo rico.", "Las *arañas* comen mosquitos.", CIERRE]},
]
for n, E in ((1, N1), (2, N2), (3, N3), (4, N4)):
    slug = f'medio-nat3-m5-n{n}'
    L = {"slug": slug, "step_id": STEP[n], "materia": "Ciencias Naturales 3", "titulo": TIT[n], "sub": f"Ciencias Naturales 3 · Misión 5 · Nivel {n}", "estilo": "primeros", "escenas": E}
    json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(E), 'escenas')
