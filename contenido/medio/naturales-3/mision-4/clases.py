# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 (Nivel Medio, 3.º año) · Misión 4 · Aves y mamíferos (VARIANTE: la clase 3 lleva bloques "neutro"; las demás, sin_variante): las 4 clases animadas.
Regla de primeros años. Metáfora del año: Nina, investigadora con su cuaderno de campo.
Genera tools/medio/clase/lecciones/medio-nat3-m2-n<N>.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
STEP = {1: '54325446-1f29-480f-a622-3d79a1028fce', 2: 'e17d7b46-55da-4147-9524-c16654f6a5e4', 3: '6c4a5242-dcf5-46d2-9fd3-3087ed670b08', 4: '322870b1-4f78-4e94-a64e-ab4fe3aa8de0'}
TIT = {1: 'Aves y el vuelo', 2: 'Mamíferos y la lactancia', 3: 'Animales argentinos en peligro', 4: 'Comparo aves y mamíferos'}
NINA = {"nombre": "Nina", "emoji": "👩‍🔬"}
FIN = {'titulo': '¡CLASE TERMINADA!', 'sub': 'Ahora, a practicar 🚀'}
CIERRE = "¡Muy bien! Ahora, *a practicar*."


N1 = [
 {"t": "gancho", "grande": "🕊️🐧", "final": "¿Todas las aves vuelan?", "titulo": "AVES", "sub": "y el vuelo",
  "voz": ["La paloma vuela. El pingüino, no.", "¿Los dos son *aves*?", "Hoy: las *aves* y el vuelo."]},
 {"t": "definicion", "palabra": "AVES", "texto": "Vertebrados con plumas, pico y dos patas", "emoji": "🐦",
  "voz": ["Las *aves* son vertebrados.", "Tienen *plumas*, pico y dos patas."]},
 {"t": "partes", "emoji": "🐦", "titulo": "LAS PARTES DEL AVE", "partes": [{"txt": "PLUMAS", "x": -0.2, "y": -0.8}, {"txt": "ALAS", "x": -0.9, "y": 0}, {"txt": "PICO", "x": 0.9, "y": -0.3}, {"txt": "DOS PATAS", "x": 0.1, "y": 0.9}],
  "voz": ["Miremos las partes del ave.", "Las *plumas* la abrigan.", "En lugar de brazos, tiene *alas*.", "Come con el *pico*: no tiene dientes.", "Y se para en *dos patas*."]},
 {"t": "unir", "titulo": "CADA PICO, SU COMIDA", "pares": [["PICO CORTO", "semillas"], ["PICO LARGO", "néctar"], ["PICO CON GANCHO", "carne"]], "mezclar": True,
  "voz": ["Cada pico sirve para su comida.", "El pico *corto* rompe semillas.", "El pico *largo* toma el néctar.", "El pico con *gancho* corta la carne."]},
 {"t": "dato", "numero": 50, "antes": "El colibrí mueve sus alas", "despues": "veces por segundo", "texto": "¡Por eso zumba!", "emoji": "🐦",
  "voz": ["¿Sabías qué? El *colibrí* es rapidísimo.", "¡Mueve sus alas *50 veces* por segundo!"]},
 {"t": "pregunta", "pregunta": "El pingüino no vuela. ¿Es un ave?", "opciones": ["SÍ, TIENE PLUMAS", "NO, PORQUE NO VUELA"], "correcta": 0,
  "voz": ["Ahora vos: el pingüino no vuela. ¿Es ave?", "Pensá en su cuerpo.", "¡Sí! Tiene *plumas* y pico: es un ave."]},
 {"t": "resumen", "items": [["AVES", "plumas y pico"], ["ALAS", "en lugar de brazos"], ["PICO", "según lo que come"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Las *aves* tienen plumas y pico.", "Tienen *alas* en lugar de brazos.", "Cada *pico* sirve para su comida.", CIERRE]},
]
N2 = [
 {"t": "historia", "personaje": NINA, "lugar": "🐄", "lineas": ["Nina visita un campo.", "¡Un ternero toma leche de su mamá!"], "titulo": "MAMÍFEROS", "sub": "y la lactancia",
  "voz": ["Nina visita un *campo*.", "¡Un ternero toma *leche* de su mamá!", "Hoy: los *mamíferos* y la lactancia."]},
 {"t": "definicion", "palabra": "MAMÍFEROS", "texto": "Vertebrados con pelos; sus crías toman leche", "emoji": "🍼",
  "voz": ["Los *mamíferos* tienen pelos.", "Sus crías toman *leche* de la mamá."]},
 {"t": "bloques", "titulo": "CÓMO SON", "items": [{"cab": "🦁", "txt": "Tienen pelos"}, {"cab": "🤰", "txt": "Nacen de la panza"}, {"cab": "🫁", "txt": "Respiran con pulmones"}],
  "voz": ["Veamos cómo son los mamíferos.", "Tienen *pelos*.", "Sus crías nacen de la *panza* de la mamá.", "Y respiran con *pulmones*."]},
 {"t": "matriz", "titulo": "MAMÁ Y CRÍA", "celdas": [{"cab": "🐄 VACA", "txt": "Ternero"}, {"cab": "🐕 PERRA", "txt": "Cachorro"}, {"cab": "🐎 YEGUA", "txt": "Potrillo"}, {"cab": "🐑 OVEJA", "txt": "Cordero"}],
  "voz": ["Cada cría tiene su nombre.", "La vaca tiene un *ternero*.", "La perra, un *cachorro*.", "La yegua, un *potrillo*.", "Y la oveja, un *cordero*."]},
 {"t": "vof", "afirmacion": "La ballena es un pez", "emoji": "🐋", "verdadero": False, "explicacion": "¡Es mamífero: toma leche!",
  "voz": ["¿Verdadero o falso? La ballena es un pez.", "Pensá en su cría…", "¡*Falso*! Respira aire y su cría toma leche: es *mamífero*."]},
 {"t": "pregunta", "pregunta": "¿Las personas somos mamíferos?", "opciones": ["SÍ", "NO"], "correcta": 0,
  "voz": ["Ahora vos: ¿las personas somos mamíferos?", "Pensá: ¿los bebés toman leche?", "¡Sí! Somos *mamíferos*."]},
 {"t": "resumen", "items": [["MAMÍFEROS", "con pelos"], ["CRÍAS", "toman leche"], ["NOSOTROS", "¡también!"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Los *mamíferos* tienen pelos.", "Sus *crías* toman leche.", "¡Las *personas* también somos mamíferos!", CIERRE]},
]
N3 = [
 {"t": "noticia", "cinta": "BUENA NOTICIA", "titular": "¡Nacieron cachorros de yaguareté!", "bajada": "En un parque nacional", "emoji": "🐆", "titulo": "ANIMALES", "sub": "en peligro",
  "voz": ["¡Buena noticia! Nacieron cachorros de *yaguareté*.", "Es un animal del que quedan muy pocos.", "Hoy: animales argentinos *en peligro*."],
  "neutro": {"titular": "¡Nacieron cachorros de jaguar!", "bajada": "En una reserva natural", "voz": ["¡Buena noticia! Nacieron cachorros de *jaguar*.", "Es un animal del que quedan muy pocos.", "Hoy: animales *en peligro*."]}},
 {"t": "definicion", "palabra": "EN PELIGRO", "texto": "Animal del que quedan muy pocos", "emoji": "⚠️",
  "voz": ["Un animal *en peligro* es uno del que quedan pocos.", "Si no lo cuidamos, puede *desaparecer*."]},
 {"t": "matriz", "titulo": "EN PELIGRO", "celdas": [{"cab": "🐆 YAGUARETÉ", "txt": "Selva"}, {"cab": "🦌 HUEMUL", "txt": "Montañas"}, {"cab": "🐾 OSO HORMIGUERO", "txt": "Pastizales"}, {"cab": "🐦 CARDENAL", "txt": "Montes"}],
  "voz": ["Conozcamos algunos animales en peligro.", "El *yaguareté* vive en la selva.", "El *huemul*, en las montañas.", "El *oso hormiguero*, en los pastizales.", "El *cardenal amarillo*, en los montes."],
  "neutro": {"celdas": [{"cab": "🐆 JAGUAR", "txt": "Selva"}, {"cab": "🦅 CÓNDOR", "txt": "Montañas"}, {"cab": "🐾 OSO HORMIGUERO", "txt": "Pastizales"}, {"cab": "🦜 GUACAMAYO", "txt": "Selva"}],
   "voz": ["Conozcamos algunos animales en peligro.", "El *jaguar* vive en la selva.", "El *cóndor*, en las montañas.", "El *oso hormiguero*, en los pastizales.", "El *guacamayo*, en la selva."]}},
 {"t": "causas", "causa": {"txt": "Quedan pocos", "emoji": "⚠️"}, "items": ["Talan sus bosques", "Queman sus campos", "Los cazan o los venden"],
  "voz": ["¿Por qué quedan tan pocos?", "Talan los *bosques* donde viven.", "Queman sus *campos*.", "Y los *cazan* o los venden en jaulas."]},
 {"t": "prediccion", "pregunta": "Si cuidamos la selva, ¿qué pasa con el yaguareté?", "a": {"txt": "Vuelven a ser más", "emoji": "📈"}, "b": {"txt": "Desaparecen igual", "emoji": "📉"}, "correcta": "a", "resultado": "¡Vuelven a ser más!",
  "voz": ["Si cuidamos la selva, ¿qué pasa con el yaguareté?", "¿Vuelven a ser más o desaparecen?", "¡Vuelven a ser *más*! Como los cachorros de la noticia."],
  "neutro": {"pregunta": "Si cuidamos la selva, ¿qué pasa con el jaguar?", "voz": ["Si cuidamos la selva, ¿qué pasa con el jaguar?", "¿Vuelven a ser más o desaparecen?", "¡Vuelven a ser *más*! Como los cachorros de la noticia."]}},
 {"t": "pasos", "titulo": "CÓMO AYUDAR", "items": [{"txt": "Parques nacionales", "emoji": "🏞️"}, {"txt": "No cazar", "emoji": "🚫"}, {"txt": "No comprar animales silvestres", "emoji": "🪤"}],
  "voz": ["Todos podemos ayudar.", "Los *parques nacionales* los protegen.", "No hay que *cazarlos*.", "Y no compramos animales *silvestres*."]},
 {"t": "resumen", "items": [["EN PELIGRO", "quedan pocos"], ["POR QUÉ", "talar, quemar, cazar"], ["AYUDAR", "cuidar su lugar"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "*En peligro*: quedan pocos.", "Talar, quemar y cazar los ponen en *peligro*.", "Cuidando su lugar, los *ayudamos*.", CIERRE]},
]
N4 = [
 {"t": "chat", "contacto": {"nombre": "Leo", "emoji": "👦"}, "mensajes": [{"yo": False, "txt": "¡El murciélago es un pájaro! 🦇"}, {"yo": True, "txt": "Mmm… ¿tiene plumas? 🤔"}, {"yo": True, "txt": "¡Comparemos aves y mamíferos!"}], "titulo": "COMPARO", "sub": "aves y mamíferos",
  "voz": ["Leo dice: ¡el murciélago es un *pájaro*!", "Nina pregunta: ¿tiene *plumas*?", "¡Comparemos aves y mamíferos!", "Hoy: comparo aves y mamíferos."]},
 {"t": "tabla", "titulo": "AVES Y MAMÍFEROS", "columnas": ["", "AVES", "MAMÍFEROS"], "filas": [["Cuerpo", "Plumas", "Pelos"], ["Boca", "Pico", "Dientes"], ["Crías", "Huevo", "Leche"]],
  "voz": ["Nina arma un *cuadro*.", "Las aves tienen *plumas*; los mamíferos, *pelos*.", "Las aves, *pico*; los mamíferos, *dientes*.", "Las aves ponen *huevos*; las crías de mamífero toman *leche*."]},
 {"t": "venn", "a": "AVES", "b": "MAMÍFEROS", "itemsA": ["Plumas", "Pico"], "itemsB": ["Pelos", "Leche"], "ambos": ["Pulmones", "Columna"],
  "voz": ["¿En qué se parecen?", "Las aves tienen *plumas* y pico.", "Los mamíferos, *pelos* y leche.", "Los dos respiran con *pulmones* y tienen *columna*."]},
 {"t": "pistas", "problema": "¿Qué animal es?", "pistas": ["Nada en el mar", "Respira aire", "Su cría toma leche"], "respuesta": "¡El delfín: mamífero! 🐬",
  "voz": ["Un desafío: ¿qué animal es?", "Pista uno: nada en el *mar*.", "Pista dos: respira *aire*.", "Pista tres: su cría toma *leche*.", "¡El *delfín*! Es un mamífero."]},
 {"t": "quiz4", "pregunta": "El murciélago vuela y tiene pelos. ¿Qué es?", "opciones": ["Mamífero", "Ave", "Reptil"], "correcta": 0,
  "voz": ["Ahora vos: el murciélago vuela y tiene *pelos*.", "¿Es ave o mamífero?", "¡Es *mamífero*! Leo se equivocó."]},
 {"t": "resumen", "items": [["AVES", "plumas y huevos"], ["MAMÍFEROS", "pelos y leche"], ["TRAMPAS", "mirá el cuerpo"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Las *aves* tienen plumas y ponen huevos.", "Los *mamíferos* tienen pelos y toman leche.", "Para no confundirte, mirá el *cuerpo*.", CIERRE]},
]
for n, E in ((1, N1), (2, N2), (3, N3), (4, N4)):
    slug = f'medio-nat3-m4-n{n}'
    L = {"slug": slug, "step_id": STEP[n], "materia": "Ciencias Naturales 3", "titulo": TIT[n], "sub": f"Ciencias Naturales 3 · Misión 4 · Nivel {n}", "estilo": "primeros", "escenas": E}
    if n != 3: L["sin_variante"] = True
    json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(E), 'escenas')
