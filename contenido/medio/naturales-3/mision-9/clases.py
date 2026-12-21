# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 (Nivel Medio, 3.º año) · Misión 9 · Huesos y músculos: las 4 clases animadas.
Regla de primeros años. Metáfora del año: Nina, investigadora con su cuaderno de campo.
Genera tools/medio/clase/lecciones/medio-nat3-m9-n<N>.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
STEP = {1: 'de53c2d6-609e-44dc-b3bc-bc07e965901e', 2: '4355f305-10fb-4cfc-84b4-c7e2caa4e306', 3: 'e99ad843-28a4-4b49-8ccc-0ca38d369669', 4: 'a42d7612-6937-4b36-810d-2eecb292a452'}
TIT = {1: 'El esqueleto', 2: 'Articulaciones', 3: 'Los músculos', 4: 'Cuidamos la postura'}
NINA = {"nombre": "Nina", "emoji": "👩‍🔬"}
FIN = {'titulo': '¡CLASE TERMINADA!', 'sub': 'Ahora, a practicar 🚀'}
CIERRE = "¡Muy bien! Ahora, *a practicar*."

N1 = [
 {"t": "noticia", "cinta": "¿SABÍAS?", "titular": "Tenés más de 200 huesos", "bajada": "Y están todos adentro de tu cuerpo", "emoji": "🦴", "titulo": "EL ESQUELETO", "sub": "nuestros huesos",
  "voz": ["¡Noticia! Tenés más de *200* huesos.", "Están todos *adentro* de tu cuerpo.", "Hoy conocemos el *esqueleto*."]},
 {"t": "definicion", "palabra": "ESQUELETO", "texto": "Todos los huesos del cuerpo juntos", "emoji": "🩻",
  "voz": ["El *esqueleto* son todos los huesos juntos.", "Los huesos son *duros* y fuertes.", "Por eso nos sirven de *armazón*."]},
 {"t": "partes", "emoji": "🧍", "titulo": "ALGUNOS HUESOS", "partes": [{"txt": "CRÁNEO", "x": 0.6, "y": -0.8}, {"txt": "COSTILLAS", "x": 0.7, "y": -0.2}, {"txt": "COLUMNA", "x": -0.7, "y": 0}, {"txt": "FÉMUR", "x": 0.6, "y": 0.6}],
  "voz": ["Busquemos algunos huesos.", "Arriba, en la cabeza, el *cráneo*.", "En el pecho, las *costillas*.", "En la espalda, la *columna*.", "Y en el muslo, el *fémur*."]},
 {"t": "matriz", "titulo": "¿QUÉ HACE CADA UNO?", "celdas": [{"cab": "💀 CRÁNEO", "txt": "Protege el cerebro"}, {"cab": "🦴 COSTILLAS", "txt": "Protegen el corazón"}, {"cab": "🧍 COLUMNA", "txt": "Nos sostiene"}, {"cab": "🦵 FÉMUR", "txt": "Ayuda a caminar"}],
  "voz": ["Cada hueso tiene su *trabajo*.", "El cráneo *protege* el cerebro.", "Las costillas protegen el *corazón*.", "La columna nos *sostiene* derechos.", "El fémur nos ayuda a *caminar*."]},
 {"t": "pregunta", "pregunta": "¿Qué hueso protege el cerebro?", "opciones": ["EL CRÁNEO", "LAS COSTILLAS"], "correcta": 0,
  "voz": ["Ahora vos: ¿qué hueso cuida el cerebro?", "Pensá dónde está el cerebro.", "¡El *cráneo*, en la cabeza!"]},
 {"t": "resumen", "items": [["ESQUELETO", "todos los huesos"], ["PROTEGE", "cerebro y corazón"], ["SOSTIENE", "nos mantiene parados"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "El *esqueleto* son todos los huesos.", "*Protege* el cerebro y el corazón.", "Y nos *sostiene* para estar parados.", CIERRE]},
]
N2 = [
 {"t": "historia", "personaje": NINA, "lugar": "🤸", "lineas": ["Nina hace gimnasia.", "¿Dónde se dobla su cuerpo?"], "titulo": "ARTICULACIONES", "sub": "donde se unen los huesos",
  "voz": ["Nina hace *gimnasia* en el patio.", "Se dobla, gira y salta.", "¿Dónde se *dobla* su cuerpo?"]},
 {"t": "definicion", "palabra": "ARTICULACIÓN", "texto": "Lugar donde se unen dos huesos", "emoji": "🔗",
  "voz": ["Una *articulación* une dos huesos.", "Gracias a ellas nos podemos *doblar*."]},
 {"t": "experimento", "titulo": "NINA PRUEBA", "variable": "EL CODO", "a": {"cab": "BRAZO DURO", "emojis": ["📏", "💪"], "txt": "Con una regla atada", "res": "NO SE DOBLA"}, "b": {"cab": "BRAZO LIBRE", "emojis": ["💪", "🍎"], "txt": "Sin la regla", "res": "¡SE DOBLA EN EL CODO!"},
  "voz": ["Nina se ata una *regla* al brazo.", "¡No puede doblarlo para comer!", "Sin la regla, se dobla en el *codo*."]},
 {"t": "comparar", "a": {"cab": "HOMBRO", "texto": "Gira para todos lados", "emoji": "🔄"}, "b": {"cab": "CODO", "texto": "Se dobla como una puerta", "emoji": "🚪"}, "signo": "≠",
  "voz": ["No todas se mueven igual.", "El *hombro* gira para todos lados.", "El *codo* se dobla como una puerta."]},
 {"t": "prediccion", "pregunta": "Los huesos del cráneo, ¿se mueven?", "a": {"txt": "No se mueven", "emoji": "🔒"}, "b": {"txt": "Giran", "emoji": "🔄"}, "correcta": "a", "resultado": "¡Están unidos y no se mueven!",
  "voz": ["¿Y los huesos del *cráneo*?", "Tocá tu cabeza… ¿se mueve?", "¡No! Están *unidos* y no se mueven."]},
 {"t": "pregunta", "pregunta": "Para patear, ¿qué articulación usás?", "opciones": ["LA RODILLA", "EL CODO"], "correcta": 0,
  "voz": ["Ahora vos: ¿qué usás para patear?", "Pensá en tu pierna.", "¡La *rodilla*!"]},
 {"t": "resumen", "items": [["ARTICULACIÓN", "une dos huesos"], ["GIRAN", "como el hombro"], ["SE DOBLAN", "como el codo"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "La *articulación* une dos huesos.", "Algunas *giran*, como el hombro.", "Otras se *doblan*, como el codo.", CIERRE]},
]
N3 = [
 {"t": "reto", "texto": "¿Los huesos se mueven solos?", "segundos": 8, "respuesta": "¡No! Los mueven los músculos", "emoji": "💪", "titulo": "LOS MÚSCULOS", "sub": "mueven el cuerpo",
  "voz": ["Desafío: ¿los huesos se mueven *solos*?", "¡No! Los mueven los *músculos*.", "Hoy: cómo se mueve el cuerpo."]},
 {"t": "definicion", "palabra": "MÚSCULOS", "texto": "Partes blandas que mueven el cuerpo", "emoji": "💪",
  "voz": ["Los *músculos* son partes blandas.", "Están pegados a los *huesos*.", "Y los mueven."]},
 {"t": "flujo", "titulo": "ASÍ SE DOBLA EL BRAZO", "items": ["El músculo se acorta", "Tira del hueso", "¡El brazo se dobla!"],
  "voz": ["Mirá cómo se dobla el brazo.", "El músculo se *acorta*.", "*Tira* del hueso.", "¡Y el brazo se *dobla*!"]},
 {"t": "clasificar", "cajas": [{"cab": "LOS MANDO YO", "emoji": "🧠"}, {"cab": "TRABAJAN SOLOS", "emoji": "⚙️"}], "fichas": [{"txt": "Piernas", "caja": 0}, {"txt": "Corazón", "caja": 1}, {"txt": "Cara", "caja": 0}],
  "voz": ["A algunos músculos los mandamos *nosotros*.", "Las *piernas*: yo decido correr.", "El *corazón*: trabaja solo.", "La *cara*: yo decido sonreír."]},
 {"t": "dato", "numero": 80, "antes": "Tu corazón late unas", "despues": "veces por minuto", "texto": "¡Y nunca se toma vacaciones!", "emoji": "❤️",
  "voz": ["¿Sabías qué? El corazón es un *músculo*.", "¡Late unas *80* veces por minuto!"]},
 {"t": "pregunta", "pregunta": "¿Quién mueve los huesos?", "opciones": ["LOS MÚSCULOS", "LA PIEL"], "correcta": 0,
  "voz": ["Ahora vos: ¿quién mueve los huesos?", "Pensá en el brazo que se dobla.", "¡Los *músculos*!"]},
 {"t": "resumen", "items": [["MÚSCULOS", "mueven el cuerpo"], ["TIRAN", "de los huesos"], ["CORAZÓN", "trabaja solo"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Los *músculos* mueven el cuerpo.", "*Tiran* de los huesos.", "Y el *corazón* trabaja solo.", CIERRE]},
]
N4 = [
 {"t": "gancho", "grande": "🎒🪑📦📱", "final": "¿Cómo cuidamos la espalda?", "titulo": "LA POSTURA", "sub": "cuidamos el cuerpo",
  "voz": ["Mochila, silla, cajas y pantallas.", "Todos los días usamos la *espalda*.", "¿Cómo la *cuidamos*?"]},
 {"t": "antesdespues", "antes": {"cab": "UN HOMBRO", "emoji": "🎒😣", "texto": "La espalda se tuerce"}, "despues": {"cab": "DOS TIRAS", "emoji": "🎒😊", "texto": "El peso se reparte"},
  "voz": ["Con la mochila en *un* hombro, la espalda se tuerce.", "Con las *dos* tiras, el peso se reparte."]},
 {"t": "pasos", "titulo": "LEVANTAR UNA CAJA", "items": [{"txt": "Doblo las rodillas", "emoji": "🦵"}, {"txt": "Agarro la caja cerca", "emoji": "📦"}, {"txt": "Subo con la espalda derecha", "emoji": "🧍"}],
  "voz": ["Para levantar una caja, hay pasos.", "Primero, doblo las *rodillas*.", "Agarro la caja *cerca* del cuerpo.", "Y subo con la espalda *derecha*."]},
 {"t": "causas", "causa": {"txt": "Todo el día quieto", "emoji": "🛋️"}, "items": ["Los músculos se debilitan", "Cuesta más moverse", "Nos cansamos rápido"],
  "voz": ["¿Y si pasamos el día *quietos*?", "Los músculos se *debilitan*.", "Cuesta más moverse.", "¡Por eso hay que *jugar* y moverse!"]},
 {"t": "pregunta", "pregunta": "¿Cómo se lleva la mochila?", "opciones": ["CON LAS DOS TIRAS", "EN UN HOMBRO"], "correcta": 0,
  "voz": ["Ahora vos: ¿cómo llevás la mochila?", "Pensá en el peso.", "¡Con las *dos* tiras!"]},
 {"t": "resumen", "items": [["POSTURA", "espalda derecha"], ["MOCHILA", "con las dos tiras"], ["HÁBITOS", "moverse, comer y dormir"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Una buena *postura*: espalda derecha.", "La *mochila*, con las dos tiras.", "Y movernos, comer bien y *dormir*.", CIERRE]},
]
for n, E in ((1, N1), (2, N2), (3, N3), (4, N4)):
    slug = f'medio-nat3-m9-n{n}'
    L = {"slug": slug, "step_id": STEP[n], "materia": "Ciencias Naturales 3", "titulo": TIT[n], "sub": f"Ciencias Naturales 3 · Misión 9 · Nivel {n}", "estilo": "primeros", "escenas": E}
    json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(E), 'escenas')
