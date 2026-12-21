# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 (Nivel Medio, 3.º año) · Misión 8 · Alimentos y salud: las 4 clases animadas.
Regla de primeros años. Metáfora del año: Nina, investigadora con su cuaderno de campo.
Genera tools/medio/clase/lecciones/medio-nat3-m8-n<N>.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
STEP = {1: '762904f3-27b5-4622-8141-3a6d12e0deed', 2: '4d7fb20a-7a68-4737-98c2-96f9a774ac67', 3: '1b36d287-988d-4a99-8114-fe09a2cb33b3', 4: 'e78a0bd4-98ca-455e-8d4f-f35576a451b5'}
TIT = {1: 'De dónde vienen los alimentos', 2: 'Grupos de alimentos', 3: 'Un plato saludable', 4: 'Leemos etiquetas'}
NINA = {"nombre": "Nina", "emoji": "👩‍🔬"}
FIN = {'titulo': '¡CLASE TERMINADA!', 'sub': 'Ahora, a practicar 🚀'}
CIERRE = "¡Muy bien! Ahora, *a practicar*."

N1 = [
 {"t": "gancho", "grande": "🍎🥛🧂🍞", "final": "¿De dónde vienen?", "titulo": "LOS ALIMENTOS", "sub": "de dónde vienen",
  "voz": ["Nina mira su desayuno.", "¿De dónde viene cada *alimento*?", "Hoy lo vamos a *descubrir*."]},
 {"t": "zoom", "niveles": [{"emoji": "🍞", "txt": "EL PAN"}, {"emoji": "⚙️", "txt": "LA HARINA"}, {"emoji": "🌾", "txt": "EL TRIGO"}, {"emoji": "🚜", "txt": "¡EL CAMPO!"}],
  "voz": ["Nina mira el *pan* de cerca.", "Está hecho con *harina*.", "La harina sale del *trigo*.", "¡Y el trigo crece en el *campo*!"]},
 {"t": "definicion", "palabra": "ORIGEN", "texto": "El lugar de donde viene un alimento", "emoji": "📍",
  "voz": ["El *origen* es de dónde viene un alimento.", "El pan viene de una *planta*: el trigo."]},
 {"t": "bloques", "titulo": "TRES ORÍGENES", "items": [{"cab": "🌱", "txt": "Vegetal: de las plantas"}, {"cab": "🐄", "txt": "Animal: de los animales"}, {"cab": "🧂", "txt": "Mineral: agua y sal"}],
  "voz": ["Los alimentos tienen tres *orígenes*.", "*Vegetal*: vienen de las plantas.", "*Animal*: vienen de los animales.", "*Mineral*: el agua y la sal."]},
 {"t": "vof", "afirmacion": "La miel viene de una planta", "emoji": "🍯", "verdadero": False, "explicacion": "¡La hacen las abejas!",
  "voz": ["¿Verdadero o falso? La miel viene de una planta.", "Pensá…", "¡*Falso*! La hacen las *abejas*: es de origen animal."]},
 {"t": "pregunta", "pregunta": "La leche, ¿de qué origen es?", "opciones": ["ANIMAL", "VEGETAL"], "correcta": 0,
  "voz": ["Ahora vos: ¿de dónde viene la leche?", "Pensá en el tambo.", "¡De la vaca! Es de origen *animal*."]},
 {"t": "resumen", "items": [["VEGETAL", "de las plantas"], ["ANIMAL", "de los animales"], ["MINERAL", "agua y sal"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Origen *vegetal*: de las plantas.", "Origen *animal*: de los animales.", "Origen *mineral*: el agua y la sal.", CIERRE]},
]
N2 = [
 {"t": "reto", "texto": "¿El queso y la leche van juntos?", "segundos": 8, "respuesta": "¡Sí! Son lácteos", "emoji": "🧀", "titulo": "GRUPOS", "sub": "de alimentos",
  "voz": ["Desafío: ¿el queso y la leche van *juntos*?", "¡Sí! Los dos son *lácteos*.", "Hoy: los *grupos* de alimentos."]},
 {"t": "tabla", "titulo": "CINCO GRUPOS", "columnas": ["GRUPO", "EJEMPLO"], "filas": [["FRUTAS Y VERDURAS", "🍌 banana"], ["CEREALES Y LEGUMBRES", "🍚 arroz"], ["LÁCTEOS", "🧀 queso"], ["CARNES Y HUEVOS", "🍗 pollo"], ["DULCES Y GRASAS", "🍬 caramelo"]],
  "voz": ["Hay *cinco* grupos.", "Frutas y verduras, como la *banana*.", "Cereales y legumbres, como el *arroz*.", "Lácteos, como el *queso*.", "Carnes y huevos, como el *pollo*.", "Y dulces y grasas: solo un *poco*."]},
 {"t": "pistas", "problema": "¿Qué grupo es?", "pistas": ["Nos da energía", "Está en el pan", "También en los fideos"], "respuesta": "¡Los cereales! 🍞",
  "voz": ["Un desafío: ¿qué grupo es?", "Pista uno: nos da *energía*.", "Pista dos: está en el *pan*.", "Pista tres: también en los *fideos*.", "¡Son los *cereales*!"]},
 {"t": "memoria", "titulo": "PARA QUÉ SIRVEN", "items": ["🥦 No enfermarnos", "🥛 Huesos fuertes", "🍗 Crecer"], "falta": 1,
  "voz": ["Mirá para qué sirve cada grupo.", "Ahora se tapan… ¿qué falta?", "¡Los lácteos! Hacen fuertes los *huesos*."]},
 {"t": "pregunta", "pregunta": "El arroz, ¿en qué grupo va?", "opciones": ["CEREALES", "LÁCTEOS"], "correcta": 0,
  "voz": ["Ahora vos: ¿dónde va el arroz?", "Pensá en el pan y los fideos.", "¡Va con los *cereales*!"]},
 {"t": "resumen", "items": [["GRUPOS", "alimentos parecidos"], ["CINCO", "grupos distintos"], ["VARIADO", "un poco de cada uno"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Los alimentos se juntan en *grupos*.", "Hay *cinco* grupos.", "Comemos *variado*: un poco de cada uno.", CIERRE]},
]
N3 = [
 {"t": "historia", "personaje": NINA, "lugar": "🍽️", "lineas": ["Nina prepara el almuerzo.", "¿Cómo arma un plato saludable?"], "titulo": "UN PLATO", "sub": "saludable",
  "voz": ["Nina prepara el *almuerzo*.", "¿Cómo se arma un plato *saludable*?", "Hoy lo aprendemos."]},
 {"t": "definicion", "palabra": "SALUDABLE", "texto": "Que le hace bien a nuestro cuerpo", "emoji": "💪",
  "voz": ["Un plato *saludable* le hace bien al cuerpo.", "Tiene un poco de *cada* grupo."]},
 {"t": "partes", "emoji": "🍽️", "titulo": "EL PLATO DE NINA", "partes": [{"txt": "MITAD: VERDURAS", "x": -0.7, "y": -0.5}, {"txt": "CUARTO: ARROZ", "x": 0.7, "y": -0.5}, {"txt": "CUARTO: POLLO", "x": 0.6, "y": 0.7}],
  "voz": ["Nina divide su plato.", "La *mitad*: verduras y frutas.", "Un *cuarto*: arroz, un cereal.", "El otro cuarto: *pollo*."]},
 {"t": "versus", "titulo": "DOS PLATOS", "a": {"txt": "NINA", "emoji": "🥗", "datos": ["Verduras, arroz y pollo", "Agua"]}, "b": {"txt": "LEO", "emoji": "🍟", "datos": ["Papas fritas y pancho", "Gaseosa"]}, "gana": "a", "veredicto": "¡El plato de Nina es más variado!",
  "voz": ["Comparemos los dos platos.", "Nina: verduras, arroz, pollo y *agua*.", "Leo: papas fritas, pancho y *gaseosa*.", "¡El de Nina es más *variado*!"]},
 {"t": "consejo", "titulo": "PARA TOMAR", "texto": "Lo mejor es el agua", "emoji": "💧",
  "voz": ["Para tomar con la comida, lo mejor es el *agua*."]},
 {"t": "pregunta", "pregunta": "La torta, ¿es para todos los días?", "opciones": ["DE VEZ EN CUANDO", "TODOS LOS DÍAS"], "correcta": 0,
  "voz": ["Ahora vos: ¿la torta es para todos los días?", "Pensá en el azúcar que tiene.", "¡Es para *de vez en cuando*!"]},
 {"t": "resumen", "items": [["MITAD", "verduras y frutas"], ["CUARTOS", "cereales y carne"], ["AGUA", "para tomar"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "La *mitad* del plato: verduras y frutas.", "Los *cuartos*: cereales y carne o huevo.", "Para tomar: *agua*.", CIERRE]},
]
N4 = [
 {"t": "chat", "contacto": {"nombre": "Leo", "emoji": "👦"}, "mensajes": [{"yo": False, "txt": "Estoy en el súper 🛒"}, {"yo": False, "txt": "¿Qué son estos sellos negros? ⬛"}, {"yo": True, "txt": "¡Te explico! Avisan algo 🔍"}], "titulo": "LEEMOS", "sub": "etiquetas",
  "voz": ["Leo está en el *súper*.", "Ve unos *sellos negros* en un paquete.", "Hoy aprendemos a leer *etiquetas*."]},
 {"t": "definicion", "palabra": "SELLO", "texto": "Avisa que tiene algo de más", "emoji": "⬛",
  "voz": ["El *sello* negro avisa algo.", "Dice que el alimento tiene algo *de más*."]},
 {"t": "datoloco", "texto": "Una botella de gaseosa puede tener cucharaditas de azúcar", "emoji": "🥤", "numero": 10, "unidad": "o más",
  "voz": ["¿Sabías qué? Una gaseosa tiene mucha *azúcar*.", "¡Diez cucharaditas o *más* en una botella!"]},
 {"t": "dilema", "situacion": "Leo elige la merienda", "emoji": "🍪", "a": {"txt": "Galletitas con 3 sellos", "consecuencia": "Mucha azúcar y grasa", "emoji": "😟"}, "b": {"txt": "Una manzana", "consecuencia": "Sin sellos: ¡a comer!", "emoji": "😊"},
  "voz": ["Leo elige la *merienda*.", "Las galletitas tienen *tres* sellos.", "La manzana no tiene *ninguno*.", "¡Leo elige la *manzana*!"]},
 {"t": "pregunta", "pregunta": "Azúcar, maíz y sal: ¿qué tiene más?", "opciones": ["AZÚCAR", "SAL"], "correcta": 0,
  "voz": ["Ahora vos: mirá los *ingredientes*.", "El primero es el que más hay.", "¡Tiene más *azúcar*!"]},
 {"t": "resumen", "items": [["SELLOS", "avisan qué tiene de más"], ["INGREDIENTES", "el primero, el que más hay"], ["ELEGIR", "menos sellos"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Los *sellos* avisan qué tiene de más.", "El primer *ingrediente* es el que más hay.", "Elegimos lo que tiene *menos* sellos.", CIERRE]},
]
for n, E in ((1, N1), (2, N2), (3, N3), (4, N4)):
    slug = f'medio-nat3-m8-n{n}'
    L = {"slug": slug, "step_id": STEP[n], "materia": "Ciencias Naturales 3", "titulo": TIT[n], "sub": f"Ciencias Naturales 3 · Misión 8 · Nivel {n}", "estilo": "primeros", "escenas": E}
    json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(E), 'escenas')
