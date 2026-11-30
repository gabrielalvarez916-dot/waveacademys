# -*- coding: utf-8 -*-
"""Lengua 1 (Nivel Medio, 1.º año) · Introducción de la materia (clase animada de bienvenida).
Mismo molde que las otras introducciones del Medio. Regla de primeros años y vía fonológica (la voz dice el sonido de las letras, no su nombre).
Metáfora del año: Sofi empieza primer grado y descubre que las letras forman su nombre.
Se carga en la introducción de la materia (subject_id). Genera tools/medio/clase/lecciones/medio-intro-leng1.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
SOFI = {"nombre": "Sofi", "emoji": "👧"}
E = [
 {"t": "historia", "personaje": SOFI, "lugar": "🏫", "lineas": ["Sofi empieza primer grado.", "Ve letras por todos lados.", "¡Quiere aprender a leer!"], "titulo": "¡BIENVENIDOS!", "sub": "a Lengua 1",
  "voz": ["¡Hola! Ella es *Sofi*.", "Empieza *primer grado* y ve letras por todos lados.", "¡Quiere aprender a *leer* y a *escribir*!", "¡Bienvenidos a *Lengua 1*!"]},
 {"t": "causas", "causa": {"txt": "Leer y escribir sirve para…", "emoji": "📖"}, "items": [{"txt": "Escribir tu nombre", "emoji": "✏️"}, {"txt": "Leer cuentos", "emoji": "🧚"}, {"txt": "Leer carteles", "emoji": "🪧"}],
  "voz": ["¿Para qué sirve leer y escribir?", "Para escribir *tu nombre*.", "Para leer *cuentos* solito.", "¡Y para leer los *carteles* de la calle!"]},
 {"t": "fichas", "consigna": "Armá el nombre", "fichas": ["S", "O", "F", "I"], "desorden": [2, 0, 3, 1], "traduccion": "¡Ya sabés armar un nombre!",
  "voz": ["Probemos. Las letras de Sofi se mezclaron.", "Las ordenamos: sss… o… fff… i.", "¡*SOFI*! ¡Ya sabés armar un nombre!"]},
 {"t": "linea", "titulo": "TU VIAJE: 30 MISIONES", "eventos": [
   {"fecha": "1", "txt": "Tu nombre y las vocales", "emoji": "🅰️"},
   {"fecha": "2", "txt": "Las letras, una por una", "emoji": "✏️"},
   {"fecha": "3", "txt": "Oraciones y poemas", "emoji": "🎵"},
   {"fecha": "4", "txt": "Carteles, mensajes y listas", "emoji": "🪧"},
   {"fecha": "5", "txt": "Escribir un cuento", "emoji": "📚"}],
  "voz": ["*30 misiones*: primero, *tu nombre* y las vocales.", "Después vas a conocer las *letras*, una por una.", "Vas a leer *oraciones*, rimas y poemas.", "Vas a escribir *carteles* y mensajes.", "¡Y al final vas a *escribir un cuento*!"]},
 {"t": "pasos", "titulo": "¿CÓMO SE JUEGA?", "items": [{"txt": "Mirás la clase", "emoji": "🎬"}, {"txt": "Hacés la lección", "emoji": "🧠"}, {"txt": "Hacés las actividades", "emoji": "✏️"}],
  "voz": ["Cada misión tiene *niveles*.", "Primero mirás una *clase*, como esta.", "Después hacés la *lección*: mirás ejemplos y practicás.", "Y hacés las *actividades*."]},
 {"t": "frase", "texto": "Al final de cada misión: ¡el NIVEL JEFE!", "emoji": "🏆",
  "voz": ["Al final te espera el *nivel jefe*."]},
 {"t": "consejo", "titulo": "UN CONSEJO", "texto": "Decí las palabras despacio, sonido por sonido", "emoji": "👂",
  "voz": ["Un consejo: decí las palabras *despacio*, sonido por sonido."]},
 {"t": "frase", "texto": "Tu primera misión: tu nombre y los del grado. ¡Vamos!", "emoji": "🚀",
  "voz": ["¿Listos? Primera misión: *tu nombre*. ¡Vamos!"]},
]
L = {"slug": "medio-intro-leng1", "subject_id": "eee219b3-9188-4e94-be06-223054ed5a57", "materia": "Lengua 1", "titulo": "Bienvenidos a Lengua 1",
     "sub": "Introducción · Nivel medio", "estilo": "primeros", "escenas": E}
json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', 'medio-intro-leng1.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('medio-intro-leng1', len(E), 'escenas')
