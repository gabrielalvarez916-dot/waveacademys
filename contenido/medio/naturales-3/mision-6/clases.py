# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 (Nivel Medio, 3.º año) · Misión 6 · Plantas de mi región (VARIANTE: las clases 1, 2 y 4 llevan bloques "neutro"; la 3, sin_variante): las 4 clases animadas.
Regla de primeros años. Metáfora del año: Nina, investigadora con su cuaderno de campo.
Genera tools/medio/clase/lecciones/medio-nat3-m2-n<N>.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
STEP = {1: '45ac0caa-f548-4854-9b88-94598931b207', 2: '63265382-92e5-4f7b-9505-1769767df387', 3: '64c29e71-8da6-4626-bff3-48287dbb17f8', 4: '9836b412-ffdc-409c-bd04-d65f58b51d7c'}
TIT = {1: 'Plantas del monte y la pampa', 2: 'Plantas de la selva y la puna', 3: 'Plantas que usamos', 4: 'Árboles del barrio'}
NINA = {"nombre": "Nina", "emoji": "👩‍🔬"}
FIN = {'titulo': '¡CLASE TERMINADA!', 'sub': 'Ahora, a practicar 🚀'}
CIERRE = "¡Muy bien! Ahora, *a practicar*."


N1 = [
 {"t": "gancho", "grande": "🌵🌾", "final": "¿Por qué son tan distintas?", "titulo": "EL MONTE", "sub": "y la pampa",
  "voz": ["Un cactus y un pasto.", "¿Por qué son plantas tan *distintas*?", "Hoy: plantas del *monte* y de la *pampa*."],
  "neutro": {"titulo": "LUGARES SECOS", "sub": "y llanuras", "voz": ["Un cactus y un pasto.", "¿Por qué son plantas tan *distintas*?", "Hoy: plantas de lugares *secos* y de *llanuras*."]}},
 {"t": "definicion", "palabra": "MONTE", "texto": "Lugar seco, con poca lluvia y arbustos", "emoji": "🏜️",
  "voz": ["El *monte* es un lugar seco.", "Llueve muy poco y hay arbustos y *cactus*."],
  "neutro": {"palabra": "ZONA SECA", "voz": ["Una *zona seca* es un lugar con poca lluvia.", "Hay arbustos y *cactus*."]}},
 {"t": "partes", "emoji": "🌵", "titulo": "EL CACTUS AHORRA AGUA", "partes": [{"txt": "TALLO GORDO", "x": 0.8, "y": -0.2}, {"txt": "ESPINAS", "x": -0.8, "y": -0.5}, {"txt": "RAÍCES ANCHAS", "x": 0, "y": 0.9}],
  "voz": ["Mirá los trucos del *cactus*.", "En su *tallo gordo* guarda agua.", "Tiene *espinas* en lugar de hojas.", "Y raíces *anchas* para juntar la lluvia."]},
 {"t": "definicion", "palabra": "PAMPA", "texto": "Llanura con lluvia, buena tierra y pastos", "emoji": "🌾",
  "voz": ["La *pampa* es una llanura.", "Llueve bastante y crecen muchos *pastos*."],
  "neutro": {"palabra": "LLANURA DE PASTOS", "voz": ["Una *llanura de pastos* es un lugar plano.", "Llueve bastante y crecen muchos *pastos*."]}},
 {"t": "versus", "titulo": "DOS LUGARES", "a": {"txt": "MONTE", "emoji": "🌵", "datos": ["Poca lluvia", "Cactus y arbustos"]}, "b": {"txt": "PAMPA", "emoji": "🌾", "datos": ["Más lluvia", "Muchos pastos"]}, "gana": "empate", "veredicto": "¡Cada lugar tiene sus plantas!",
  "voz": ["Comparemos los dos lugares.", "En el *monte* llueve poco: cactus y arbustos.", "En la *pampa* llueve más: muchos pastos.", "¡Cada lugar tiene *sus* plantas!"],
  "neutro": {"a": {"txt": "ZONA SECA", "emoji": "🌵", "datos": ["Poca lluvia", "Cactus y arbustos"]}, "b": {"txt": "LLANURA", "emoji": "🌾", "datos": ["Más lluvia", "Muchos pastos"]},
   "voz": ["Comparemos los dos lugares.", "En la *zona seca* llueve poco: cactus y arbustos.", "En la *llanura* llueve más: muchos pastos.", "¡Cada lugar tiene *sus* plantas!"]}},
 {"t": "pregunta", "pregunta": "¿Para qué tiene el cactus el tallo gordo?", "opciones": ["PARA GUARDAR AGUA", "PARA DAR SOMBRA"], "correcta": 0,
  "voz": ["Ahora vos: ¿para qué tiene el cactus el tallo gordo?", "Pensá: llueve muy poco.", "¡Para *guardar agua*!"]},
 {"t": "resumen", "items": [["MONTE", "plantas que ahorran agua"], ["PAMPA", "muchos pastos"], ["CACTUS", "guarda agua"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "En el *monte*, las plantas ahorran agua.", "En la *pampa* crecen muchos pastos.", "El *cactus* guarda agua en su tallo.", CIERRE],
  "neutro": {"items": [["ZONA SECA", "plantas que ahorran agua"], ["LLANURA", "muchos pastos"], ["CACTUS", "guarda agua"]],
   "voz": ["Repasemos lo que aprendimos.", "En la *zona seca*, las plantas ahorran agua.", "En la *llanura* crecen muchos pastos.", "El *cactus* guarda agua en su tallo.", CIERRE]}},
]
N2 = [
 {"t": "noticia", "cinta": "DESDE LA SELVA", "titular": "¡Hay plantas en todos los pisos!", "bajada": "Arriba, en el medio y abajo", "emoji": "🌳", "titulo": "LA SELVA", "sub": "y la puna",
  "voz": ["¡Noticia desde la *selva*!", "Hay plantas arriba, en el medio y abajo.", "Hoy: plantas de la selva y de la *puna*."],
  "neutro": {"sub": "y la montaña alta", "voz": ["¡Noticia desde la *selva*!", "Hay plantas arriba, en el medio y abajo.", "Hoy: plantas de la selva y de la *montaña alta*."]}},
 {"t": "escala", "titulo": "LOS PISOS DE LA SELVA", "items": [{"txt": "Helecho", "emoji": "🌿", "valor": 1}, {"txt": "Enredadera", "emoji": "🍃", "valor": 15}, {"txt": "Árbol altísimo", "emoji": "🌳", "valor": 40}],
  "voz": ["Abajo, en la sombra, el *helecho*.", "En el medio, la *enredadera* que trepa.", "Arriba de todo, el *árbol altísimo* que busca luz."]},
 {"t": "definicion", "palabra": "ENREDADERA", "texto": "Planta que trepa enroscándose", "emoji": "〰️",
  "voz": ["La *enredadera* se enrosca en los troncos.", "Así *trepa* hasta la luz del sol."]},
 {"t": "definicion", "palabra": "PUNA", "texto": "Lugar muy alto, frío y con viento", "emoji": "🏔️",
  "voz": ["La *puna* está en lo alto de las montañas.", "Hace *frío*, hay viento y poca agua."],
  "neutro": {"palabra": "MONTAÑA ALTA", "voz": ["En la *montaña alta* la vida es difícil.", "Hace *frío*, hay viento y poca agua."]}},
 {"t": "matriz", "titulo": "PROBLEMA Y TRUCO", "celdas": [{"cab": "🥶 FRÍO", "txt": "Bajitas"}, {"cab": "🌬️ VIENTO", "txt": "En matas"}, {"cab": "💧 POCA AGUA", "txt": "Hojas chiquitas"}, {"cab": "☀️ SOL FUERTE", "txt": "Pelitos"}],
  "voz": ["Cada problema tiene su truco.", "Con *frío*, crecen bajitas.", "Con *viento*, forman matas.", "Con *poca agua*, hojas chiquitas.", "Con *sol fuerte*, pelitos."]},
 {"t": "vof", "afirmacion": "En la puna hay árboles gigantes", "emoji": "🏔️", "verdadero": False, "explicacion": "¡Las plantas son bajitas!",
  "voz": ["¿Verdadero o falso? En la puna hay árboles gigantes.", "Pensá en el frío y el viento…", "¡*Falso*! Las plantas son *bajitas*."],
  "neutro": {"afirmacion": "En la montaña alta hay árboles gigantes", "voz": ["¿Verdadero o falso? En la montaña alta hay árboles gigantes.", "Pensá en el frío y el viento…", "¡*Falso*! Las plantas son *bajitas*."]}},
 {"t": "pregunta", "pregunta": "¿Qué hacen las enredaderas para llegar a la luz?", "opciones": ["TREPAN", "SE ESCONDEN"], "correcta": 0,
  "voz": ["Ahora vos: ¿cómo llega la enredadera a la luz?", "Pensá en los troncos.", "¡*Trepa* enroscándose!"]},
 {"t": "resumen", "items": [["SELVA", "plantas en pisos"], ["ENREDADERAS", "trepan"], ["PUNA", "plantas bajitas"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "En la *selva* hay plantas en pisos.", "Las *enredaderas* trepan a la luz.", "En la *puna*, las plantas son bajitas.", CIERRE],
  "neutro": {"items": [["SELVA", "plantas en pisos"], ["ENREDADERAS", "trepan"], ["MONTAÑA ALTA", "plantas bajitas"]],
   "voz": ["Repasemos lo que aprendimos.", "En la *selva* hay plantas en pisos.", "Las *enredaderas* trepan a la luz.", "En la *montaña alta*, las plantas son bajitas.", CIERRE]}},
]
N3 = [
 {"t": "chat", "contacto": {"nombre": "Leo", "emoji": "👦"}, "mensajes": [{"yo": False, "txt": "Las plantas no sirven para nada 🙄"}, {"yo": True, "txt": "¿Y tu sándwich? ¿Y tu remera? 🥪👕"}, {"yo": False, "txt": "¿¡Eso viene de plantas!? 😮"}], "titulo": "PLANTAS", "sub": "que usamos",
  "voz": ["Leo dice que las plantas no sirven para nada.", "Nina le pregunta por su *sándwich* y su *remera*.", "¡Leo no sabía que vienen de plantas!", "Hoy: plantas que *usamos*."]},
 {"t": "pasos", "titulo": "DEL CAMPO A LA MESA", "items": [{"txt": "Trigo", "emoji": "🌾"}, {"txt": "Harina", "emoji": "🥣"}, {"txt": "Pan", "emoji": "🍞"}],
  "voz": ["¿De dónde sale el pan?", "Primero, el *trigo* en el campo.", "Se muelen los granos: *harina*.", "Y con harina se hace el *pan*."]},
 {"t": "tabla", "titulo": "LO QUE NOS DAN", "columnas": ["PLANTA", "NOS DA"], "filas": [["🌸 Algodón", "Ropa"], ["🌳 Árbol", "Madera y papel"], ["🌼 Manzanilla", "Té casero"]],
  "voz": ["Las plantas nos dan muchas cosas.", "El *algodón*, ropa.", "Los *árboles*, madera y papel.", "La *manzanilla*, un té casero."]},
 {"t": "pistas", "problema": "¿Qué planta es?", "pistas": ["Tiene motitas blancas", "Se hace hilo", "Con el hilo, ropa"], "respuesta": "¡El algodón! 🌸",
  "voz": ["Un desafío: ¿qué planta es?", "Pista uno: tiene motitas *blancas*.", "Pista dos: se hace *hilo*.", "Pista tres: con el hilo se hace *ropa*.", "¡El *algodón*!"]},
 {"t": "quiz4", "pregunta": "¿De dónde sale el papel?", "opciones": ["De los árboles", "De las piedras", "Del agua"], "correcta": 0,
  "voz": ["Ahora vos: ¿de dónde sale el *papel*?", "Pensá en la madera.", "¡De los *árboles*!"]},
 {"t": "consejo", "titulo": "CON UN ADULTO", "texto": "Los tés caseros los prepara un adulto", "emoji": "🍵",
  "voz": ["Recordá: los tés los prepara un *adulto*."]},
 {"t": "resumen", "items": [["COMIDA", "pan y frutas"], ["ROPA", "algodón"], ["MADERA", "muebles y papel"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Las plantas nos dan *comida*.", "Nos dan *ropa* de algodón.", "Y *madera* para muebles y papel.", CIERRE]},
]
N4 = [
 {"t": "historia", "personaje": NINA, "lugar": "🌳", "lineas": ["Hace mucho calor en la plaza.", "Nina se sienta debajo de un árbol: ¡qué fresquito!"], "titulo": "ÁRBOLES", "sub": "del barrio",
  "voz": ["Hace mucho *calor* en la plaza.", "Nina se sienta bajo un *árbol*: ¡qué fresquito!", "Hoy: los *árboles* del barrio."]},
 {"t": "partes", "emoji": "🌳", "titulo": "LAS PARTES DEL ÁRBOL", "partes": [{"txt": "COPA", "x": 0, "y": -0.8}, {"txt": "RAMAS", "x": 0.8, "y": -0.3}, {"txt": "TRONCO", "x": -0.7, "y": 0.3}, {"txt": "RAÍCES", "x": 0, "y": 0.9}],
  "voz": ["Miremos sus partes.", "Arriba, la *copa* con hojas.", "Las *ramas* salen del tronco.", "El *tronco* lo sostiene.", "Y las *raíces* toman el agua."]},
 {"t": "definicion", "palabra": "ÁRBOLES DEL BARRIO", "texto": "Jacarandá, tipa, palo borracho…", "emoji": "🌳",
  "voz": ["En las veredas hay muchos árboles.", "Jacarandás, tipas y *palos borrachos*."],
  "neutro": {"texto": "Jacarandá, pino y muchos más…", "voz": ["En las veredas hay muchos árboles.", "Jacarandás, *pinos* y muchos más."]}},
 {"t": "bloques", "titulo": "LO QUE NOS DAN", "items": [{"cab": "😎", "txt": "Sombra"}, {"cab": "🫁", "txt": "Aire limpio"}, {"cab": "🐦", "txt": "Casa para pájaros"}],
  "voz": ["Los árboles nos regalan mucho.", "*Sombra* fresquita.", "Aire *limpio*.", "Y *casa* para los pájaros."]},
 {"t": "causas", "causa": {"txt": "Árbol sano", "emoji": "💚"}, "items": ["Lo regamos", "No le clavamos clavos", "No arrancamos sus ramas"],
  "voz": ["¿Cómo lo mantenemos *sano*?", "Lo *regamos* en verano.", "No le clavamos *clavos*.", "No le arrancamos las *ramas*."]},
 {"t": "pregunta", "pregunta": "¿Qué parte del árbol toma el agua?", "opciones": ["LAS RAÍCES", "LA COPA"], "correcta": 0,
  "voz": ["Ahora vos: ¿qué parte toma el agua?", "Está bajo la tierra.", "¡Las *raíces*!"]},
 {"t": "resumen", "items": [["PARTES", "raíz, tronco, ramas, copa"], ["REGALOS", "sombra y aire"], ["CUIDADO", "regar, no lastimar"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "El árbol tiene *raíz*, tronco, ramas y copa.", "Nos regala *sombra* y aire limpio.", "Lo *cuidamos* y no lo lastimamos.", CIERRE]},
]
for n, E in ((1, N1), (2, N2), (3, N3), (4, N4)):
    slug = f'medio-nat3-m6-n{n}'
    L = {"slug": slug, "step_id": STEP[n], "materia": "Ciencias Naturales 3", "titulo": TIT[n], "sub": f"Ciencias Naturales 3 · Misión 6 · Nivel {n}", "estilo": "primeros", "escenas": E}
    if n == 3: L["sin_variante"] = True
    json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(E), 'escenas')
