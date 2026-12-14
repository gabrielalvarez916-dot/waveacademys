# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 (Nivel Medio, 3.º año) · Misión 3 · Peces, anfibios y reptiles: las 4 clases animadas.
Regla de primeros años. Metáfora del año: Nina, investigadora con su cuaderno de campo.
Genera tools/medio/clase/lecciones/medio-nat3-m2-n<N>.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
STEP = {1: '96b1b23b-7011-4928-8d4b-9be1f396ae39', 2: '493c0529-2ecd-409d-9772-eab76a21a638', 3: '622db311-ed0e-40b1-8271-44f66a710cc2', 4: '28eff3e7-2152-498e-88dd-58fd20277181'}
TIT = {1: 'Peces y sus branquias', 2: 'Anfibios y su doble vida', 3: 'Reptiles y su piel', 4: 'Comparo los tres grupos'}
NINA = {"nombre": "Nina", "emoji": "👩‍🔬"}
FIN = {'titulo': '¡CLASE TERMINADA!', 'sub': 'Ahora, a practicar 🚀'}
CIERRE = "¡Muy bien! Ahora, *a practicar*."


N1 = [
 {"t": "reto", "texto": "¿Cómo respira un pez debajo del agua?", "segundos": 8, "respuesta": "¡Con sus branquias!", "emoji": "🐟", "titulo": "PECES", "sub": "y sus branquias",
  "voz": ["Desafío: ¿cómo respira un pez debajo del agua?", "¡Con sus *branquias*!", "Hoy: los *peces* y sus branquias."]},
 {"t": "definicion", "palabra": "PECES", "texto": "Vertebrados que viven siempre en el agua", "emoji": "🐠",
  "voz": ["Los *peces* son vertebrados.", "Viven siempre en el *agua*."]},
 {"t": "partes", "emoji": "🐟", "titulo": "LAS PARTES DEL PEZ", "partes": [{"txt": "ESCAMAS", "x": 0.1, "y": -0.8}, {"txt": "ALETAS", "x": 0.2, "y": 0.8}, {"txt": "COLA", "x": 0.9, "y": 0}, {"txt": "BRANQUIAS", "x": -0.8, "y": 0.4}],
  "voz": ["Miremos las partes del pez.", "Las *escamas* cubren su piel.", "Con las *aletas* nada y dobla.", "La *cola* lo empuja.", "Y a los costados, las *branquias*."]},
 {"t": "flujo", "titulo": "ASÍ RESPIRA", "items": ["El agua entra por la boca", "Pasa por las branquias", "Sale por los costados"],
  "voz": ["El agua *entra* por la boca.", "Pasa por las *branquias*: ahí toman el oxígeno.", "Y *sale* por los costados de la cabeza."]},
 {"t": "dato", "numero": 30, "antes": "Hay peces que nadan a más de", "despues": "kilómetros por hora", "texto": "¡Como un auto en la ciudad!", "emoji": "🐟💨",
  "voz": ["¿Sabías qué? Hay peces *rapidísimos*.", "¡Nadan a más de *30 kilómetros* por hora!"]},
 {"t": "pregunta", "pregunta": "¿Qué parte del pez sirve para respirar?", "opciones": ["LAS BRANQUIAS", "LAS ALETAS"], "correcta": 0,
  "voz": ["Ahora vos: ¿con qué respira el pez?", "Pensá en los costados de la cabeza.", "¡Con las *branquias*!"]},
 {"t": "resumen", "items": [["PECES", "viven en el agua"], ["ESCAMAS", "cubren su piel"], ["BRANQUIAS", "para respirar"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Los *peces* viven en el agua.", "Las *escamas* cubren su piel.", "Respiran con *branquias*.", CIERRE]},
]
N2 = [
 {"t": "historia", "personaje": NINA, "lugar": "🏞️", "lineas": ["Nina mira el agua de la laguna.", "¡Hay bichitos negros con cola!"], "titulo": "ANFIBIOS", "sub": "y su doble vida",
  "voz": ["Nina mira el agua de la *laguna*.", "¡Hay bichitos negros con *cola*!", "Hoy: los *anfibios* y su doble vida."]},
 {"t": "definicion", "palabra": "ANFIBIOS", "texto": "Vertebrados que viven en el agua y en la tierra", "emoji": "🐸",
  "voz": ["Esos bichitos son crías de *rana*.", "Las ranas son *anfibios*: agua y tierra."]},
 {"t": "ciclo", "titulo": "LA RANA CAMBIA", "items": ["Huevos en el agua", "Renacuajo con cola", "Le salen patas", "Rana adulta"],
  "voz": ["La rana cambia mucho al crecer.", "Pone *huevos* en el agua.", "Nace el *renacuajo*, con cola.", "Le salen las *patas*.", "¡Y es una *rana* adulta!"]},
 {"t": "comparar", "a": {"cab": "RENACUAJO", "texto": "Agua y branquias", "emoji": "〰️"}, "b": {"cab": "RANA ADULTA", "texto": "Tierra, agua y pulmones", "emoji": "🐸"}, "signo": "≠",
  "voz": ["El renacuajo vive en el agua y respira con *branquias*.", "La rana adulta respira con *pulmones* y con su piel.", "¡Por eso decimos *doble vida*!"]},
 {"t": "consejo", "titulo": "PIEL HÚMEDA", "texto": "Los anfibios no tienen escamas", "emoji": "💧",
  "voz": ["Su piel es *húmeda* y no tiene escamas."]},
 {"t": "pregunta", "pregunta": "¿Cómo se llama la cría de la rana?", "opciones": ["RENACUAJO", "POLLITO"], "correcta": 0,
  "voz": ["Ahora vos: ¿cómo se llama la cría de la rana?", "Tiene cola y vive en el agua.", "¡El *renacuajo*!"]},
 {"t": "resumen", "items": [["ANFIBIOS", "agua y tierra"], ["RENACUAJO", "la cría"], ["PIEL", "húmeda"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Los *anfibios* viven en el agua y en la tierra.", "Su cría es el *renacuajo*.", "Su piel es *húmeda*.", CIERRE]},
]
N3 = [
 {"t": "gancho", "grande": "🦎☀️", "final": "¿Por qué toma sol?", "titulo": "REPTILES", "sub": "y su piel",
  "voz": ["Mirá este lagarto quieto sobre una piedra.", "¿Por qué estará tomando *sol*?", "Hoy: los *reptiles* y su piel."]},
 {"t": "definicion", "palabra": "REPTILES", "texto": "Vertebrados de piel seca con escamas", "emoji": "🦎",
  "voz": ["Los *reptiles* tienen la piel *seca*.", "Está cubierta de *escamas* duras."]},
 {"t": "matriz", "titulo": "ALGUNOS REPTILES", "celdas": [{"cab": "🦎 LAGARTO", "txt": "Patas cortas"}, {"cab": "🐍 SERPIENTE", "txt": "Se arrastra"}, {"cab": "🐢 TORTUGA", "txt": "Caparazón"}, {"cab": "🐊 YACARÉ", "txt": "Nada en ríos"}],
  "voz": ["Conozcamos algunos reptiles.", "El *lagarto* tiene patas cortas.", "La *serpiente* se arrastra.", "La *tortuga* tiene caparazón.", "El *yacaré* nada en los ríos."]},
 {"t": "linea", "titulo": "EL DÍA DEL LAGARTO", "eventos": [{"fecha": "MAÑANA", "txt": "Frío: va lento", "emoji": "🌅"}, {"fecha": "SOL", "txt": "Se calienta", "emoji": "☀️"}, {"fecha": "MEDIODÍA", "txt": "Calor: sombra", "emoji": "🌳"}],
  "voz": ["A la mañana está *frío* y se mueve lento.", "Se pone al *sol* para calentarse.", "Al mediodía, con mucho calor, busca la *sombra*."]},
 {"t": "vof", "afirmacion": "La serpiente no es reptil porque no tiene patas", "emoji": "🐍", "verdadero": False, "explicacion": "¡Tiene piel seca con escamas!",
  "voz": ["¿Verdadero o falso? La serpiente no es reptil.", "Pensá en su piel…", "¡*Falso*! Tiene piel seca con *escamas*: es reptil."]},
 {"t": "pregunta", "pregunta": "¿Dónde pone sus huevos la tortuga?", "opciones": ["EN LA TIERRA", "EN EL AGUA"], "correcta": 0,
  "voz": ["Ahora vos: ¿dónde pone los huevos la tortuga?", "Sus huevos tienen cáscara.", "¡En la *tierra* o en la arena!"]},
 {"t": "resumen", "items": [["REPTILES", "piel seca con escamas"], ["SOL", "para calentarse"], ["HUEVOS", "con cáscara"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Los *reptiles* tienen piel seca con escamas.", "Toman *sol* para calentarse.", "Ponen *huevos* con cáscara.", CIERRE]},
]
N4 = [
 {"t": "chat", "contacto": {"nombre": "Leo", "emoji": "👦"}, "mensajes": [{"yo": False, "txt": "¡Encontré un bicho de piel húmeda! 🫣"}, {"yo": False, "txt": "¿Es un pez, un anfibio o un reptil?"}, {"yo": True, "txt": "¡Comparemos los tres! 🔎"}], "titulo": "COMPARO", "sub": "los tres grupos",
  "voz": ["Leo encontró un bicho de piel *húmeda*.", "¿Será pez, anfibio o reptil?", "Nina tiene una idea: ¡*compararlos*!", "Hoy: comparo los tres grupos."]},
 {"t": "tabla", "titulo": "LOS TRES GRUPOS", "columnas": ["GRUPO", "RESPIRA", "PIEL"], "filas": [["🐟 Peces", "Branquias", "Escamas"], ["🐸 Anfibios", "Pulmones y piel", "Húmeda"], ["🦎 Reptiles", "Pulmones", "Seca, escamas"]],
  "voz": ["Nina arma un *cuadro*.", "Los *peces*: branquias y escamas.", "Los *anfibios*: pulmones y piel húmeda.", "Los *reptiles*: pulmones y piel seca."]},
 {"t": "venn", "a": "ANFIBIOS", "b": "REPTILES", "itemsA": ["Piel húmeda", "Renacuajo"], "itemsB": ["Piel seca", "Escamas"], "ambos": ["Pulmones", "Huevos"],
  "voz": ["Comparemos anfibios y reptiles.", "Los anfibios tienen piel *húmeda*.", "Los reptiles, piel *seca* con escamas.", "Los dos respiran con *pulmones* y ponen *huevos*."]},
 {"t": "consejo", "titulo": "LA MEJOR PISTA", "texto": "Mirá la piel del animal", "emoji": "🔎",
  "voz": ["La mejor pista es la *piel* del animal."]},
 {"t": "quiz4", "pregunta": "El bicho de Leo tiene piel húmeda. ¿Qué es?", "opciones": ["Anfibio", "Reptil", "Pez"], "correcta": 0,
  "voz": ["Ahora vos: el bicho de Leo tiene piel *húmeda*.", "¿Es pez, anfibio o reptil?", "¡Es un *anfibio*!"]},
 {"t": "resumen", "items": [["PECES", "branquias"], ["ANFIBIOS", "piel húmeda"], ["REPTILES", "piel seca"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Los *peces* respiran con branquias.", "Los *anfibios* tienen piel húmeda.", "Los *reptiles* tienen piel seca.", CIERRE]},
]
for n, E in ((1, N1), (2, N2), (3, N3), (4, N4)):
    slug = f'medio-nat3-m3-n{n}'
    L = {"slug": slug, "step_id": STEP[n], "materia": "Ciencias Naturales 3", "titulo": TIT[n], "sub": f"Ciencias Naturales 3 · Misión 3 · Nivel {n}", "estilo": "primeros", "escenas": E}
    json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(E), 'escenas')
