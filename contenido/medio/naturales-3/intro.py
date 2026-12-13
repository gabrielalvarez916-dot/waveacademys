# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 (Nivel Medio, 3.º año) · Introducción de la materia (clase animada de bienvenida).
Mismo molde que las otras introducciones del Medio. Regla de primeros años.
Metáfora del año: Nina, investigadora con su cuaderno de campo (pregunta, observa, mide y cuenta lo que descubre).
Se carga en la introducción de la materia (subject_id). Genera tools/medio/clase/lecciones/medio-intro-nat3.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
NINA = {"nombre": "Nina", "emoji": "👩‍🔬"}
E = [
 {"t": "historia", "personaje": NINA, "lugar": "📓", "lineas": ["Nina empieza tercer grado.", "Tiene un cuaderno de campo.", "¡Ahí anota todo lo que descubre!"], "titulo": "¡BIENVENIDOS!", "sub": "a Ciencias Naturales 3",
  "voz": ["¡Hola! Ella es *Nina*.", "Empieza *tercer grado* y es investigadora.", "Tiene un *cuaderno de campo* para anotar.", "¡Bienvenidos a *Ciencias Naturales 3*!"]},
 {"t": "ciclo", "titulo": "¿CÓMO INVESTIGA NINA?", "items": ["Se pregunta", "Observa", "Mide", "Cuenta lo que encontró"],
  "voz": ["¿Cómo investiga Nina?", "Primero se hace una *pregunta*.", "Después *observa* con atención.", "Mide y *anota* los datos.", "Y al final *cuenta* lo que encontró."]},
 {"t": "linea", "titulo": "TU VIAJE: 20 MISIONES", "eventos": [
   {"fecha": "1", "txt": "Volver a investigar", "emoji": "🔍"},
   {"fecha": "2", "txt": "Animales y plantas", "emoji": "🦎"},
   {"fecha": "3", "txt": "Alimentos y cuerpo", "emoji": "🦴"},
   {"fecha": "4", "txt": "Materiales, luz y sonido", "emoji": "💡"},
   {"fecha": "5", "txt": "Agua, Tierra y feria", "emoji": "🌎"}],
  "voz": ["Tu viaje tiene *20 misiones*. Primero: volver a *investigar*.", "Vas a clasificar *animales* y *plantas*.", "Vas a conocer los *alimentos* y tu cuerpo.", "Vas a probar *materiales*, luz y *sonido*.", "¡Y al final, una *feria de ciencias*!"]},
 {"t": "experimento", "titulo": "UN EXPERIMENTO DE PRUEBA", "variable": "EL AGUA", "a": {"cab": "CON AGUA", "emojis": ["🌱", "💧"], "txt": "Una planta", "res": "ESTÁ VERDE Y FUERTE"}, "b": {"cab": "SIN AGUA", "emojis": ["🥀", "🚫"], "txt": "Otra planta", "res": "¡SE SECA!"},
  "voz": ["Probemos un experimento: dos plantas iguales.", "Una recibe *agua* y la otra no.", "¡La que no recibe agua se *seca*!"]},
 {"t": "pasos", "titulo": "¿CÓMO SE JUEGA?", "items": [{"txt": "Mirás la clase", "emoji": "🎬"}, {"txt": "Hacés la lección", "emoji": "🧠"}, {"txt": "Hacés las actividades", "emoji": "✏️"}],
  "voz": ["Cada misión tiene *niveles*.", "Primero mirás una *clase*, como esta.", "Después hacés la *lección*: mirás ejemplos y practicás.", "Y hacés las *actividades*."]},
 {"t": "frase", "texto": "Al final de cada misión: ¡el NIVEL JEFE!", "emoji": "🏆",
  "voz": ["Al final te espera el *nivel jefe*."]},
 {"t": "consejo", "titulo": "UN CONSEJO", "texto": "Tené a mano un cuaderno para anotar", "emoji": "📓",
  "voz": ["Un consejo: tené un *cuaderno* para anotar, como Nina."]},
 {"t": "frase", "texto": "Tu primera misión: volver a investigar. ¡Vamos!", "emoji": "🚀",
  "voz": ["¿Listos? Primera misión: *volver a investigar*. ¡Vamos!"]},
]
L = {"slug": "medio-intro-nat3", "subject_id": "6d524570-8953-4105-9fc4-f937d67f13b3", "materia": "Ciencias Naturales 3", "titulo": "Bienvenidos a Ciencias Naturales 3",
     "sub": "Introducción · Nivel medio", "estilo": "primeros", "escenas": E}
json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', 'medio-intro-nat3.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('medio-intro-nat3', len(E), 'escenas')
