# -*- coding: utf-8 -*-
"""Lengua 1 (Nivel Medio, 1.º año) · Misión 5 · Letras T, N y D: las 4 clases animadas.
Metáfora: la huerta de la abuela de Sofi. Regla de primeros años y de variedad del banco.
Genera tools/medio/clase/lecciones/medio-leng1-m5-n<N>.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
STEP = {1: 'd0d6b4e9-3265-493a-8fa6-445ff872ce42', 2: '7cab90e7-83ec-4710-b711-9e8faecdc727', 3: '601aa16a-7ab3-4c88-b3ac-ea2231667c90', 4: '54a91e6e-0a67-4484-80ae-55454bc76c41'}
TIT = {1: 'Conocer la T', 2: 'Conocer la N y la D', 3: 'Leer palabras con T, N y D', 4: 'Escribir palabras con T, N y D'}
FIN = {'titulo': '¡CLASE TERMINADA!', 'sub': 'Ahora, a practicar 🚀'}
CIERRE = "¡Muy bien! Ahora, *a practicar*."
SOFI = {"nombre": "Sofi", "emoji": "👧"}

N1 = [
 {"t": "historia", "personaje": SOFI, "lugar": "⏰", "lineas": ["Sofi visita a su abuela.", "Escucha el reloj de la cocina.", "¡Hace tic, tac!"], "titulo": "LA T", "sub": "un sonido cortito",
  "voz": ["Sofi visita a su *abuela*.", "En la cocina, el reloj hace: tic, tac.", "¡Ese sonido cortito tiene nuestra letra nueva!", "Hoy: *un sonido cortito nuevo*."]},
 {"t": "pizarra", "titulo": "LA LETRA NUEVA", "lineas": [{"txt": "T", "color": "coral", "marca": "circulo"}, {"txt": "ta · te · ti · to · tu"}, {"txt": "TAZA", "color": "verde", "marca": "subraya"}],
  "voz": ["Esta es la letra nueva.", "Suena cortito, de golpe, pegada a una vocal.", "ta… te… ti… to… tu.", "ta… za: *TAZA*."]},
 {"t": "matriz", "titulo": "LA T CON CADA VOCAL", "celdas": [{"cab": "TA", "txt": "T + A"}, {"cab": "TE", "txt": "T + E"}, {"cab": "TI", "txt": "T + I"}, {"cab": "TO", "txt": "T + O"}, {"cab": "TU", "txt": "T + U"}],
  "voz": ["Ahora despacio, una vocal por vez.", "ta… con a: *TA*.", "te… con e: *TE*.", "ti… con i: *TI*.", "to… con o: *TO*.", "tu… con u: *TU*."]},
 {"t": "fichas", "fichas": ["T", "A", "P", "A"], "grande": "TAPA", "etiqueta": "TA · PA",
  "voz": ["Con esas sílabas ya leemos palabras.", "ta… pa.", "¡Todo junto: *TAPA*!"]},
 {"t": "comparar", "a": {"cab": "AL PRINCIPIO", "texto": "TAPA", "emoji": "🫙"}, "b": {"cab": "EN EL MEDIO", "texto": "PATO", "emoji": "🦆"}, "signo": "y",
  "voz": ["¿Dónde escuchamos el sonido nuevo?", "En TAPA, al principio: ta… pa.", "En PATO, en el medio: pa… to."]},
 {"t": "pregunta", "pregunta": "¿Qué palabra empieza con TA?", "opciones": ["MESA", "TAZA", "SOPA"], "correcta": 1,
  "voz": ["Ahora vos. Escuchá cada palabra.", "¿Cuál empieza con ta?", "¡*TAZA*! ta… za."]},
 {"t": "resumen", "items": [["T", "cortito, de golpe"], ["CON VOCALES", "TA, TE, TI, TO, TU"], ["PALABRAS", "TAPA · TAZA"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "El sonido nuevo es *cortito*, de golpe.", "*TA, TE, TI, TO, TU*.", "Y ya leemos *TAPA* y *TAZA*.", CIERRE]},
]
N2 = [
 {"t": "reto", "texto": "Apretá tu nariz y decí nnnn", "segundos": 6, "respuesta": "¡No sale!", "emoji": "👃", "titulo": "LA N Y LA D", "sub": "de a una",
  "voz": ["Desafío: apretá tu nariz y decí nnnn.", "¡No sale! Porque nnnn sale por la nariz.", "Hoy: *dos sonidos nuevos, de a uno*."]},
 {"t": "zoom", "niveles": [{"emoji": "👃", "txt": "LA LETRA N"}, {"emoji": "👂", "txt": "nnnn"}, {"emoji": "👶", "txt": "NENE"}],
  "voz": ["Primero, esta letra.", "Suena así: nnnn. Por la nariz.", "nnnn… e… nnnn… e: *NENE*."]},
 {"t": "matriz", "titulo": "PRIMERO, LA N CON LAS VOCALES", "celdas": [{"cab": "NA", "txt": "N + A"}, {"cab": "NE", "txt": "N + E"}, {"cab": "NI", "txt": "N + I"}, {"cab": "NO", "txt": "N + O"}, {"cab": "NU", "txt": "N + U"}],
  "voz": ["nnnn con cada vocal.", "nnnn… a: *NA*.", "nnnn… e: *NE*.", "nnnn… i: *NI*.", "nnnn… o: *NO*.", "nnnn… u: *NU*."]},
 {"t": "tabla", "titulo": "DESPUÉS, LA D CON LAS VOCALES", "columnas": ["SÍLABA", "SE LEE"], "filas": [["DA", "D + A"], ["DE", "D + E"], ["DI", "D + I"], ["DO", "D + O"], ["DU", "D + U"]],
  "voz": ["Ahora la otra letra nueva.", "Suena suave, con la lengua en los dientes.", "da…: *DA*.", "de…: *DE*.", "di…: *DI*.", "do…: *DO*.", "du…: *DU*."]},
 {"t": "silabas", "palabra": "DEDO", "silabas": ["DE", "DO"], "tonica": 0, "tipo": "2 SÍLABAS",
  "voz": ["Con esas sílabas leemos una palabra.", "de… do.", "¡*DEDO*!"]},
 {"t": "pregunta", "pregunta": "¿Cómo se lee D con O?", "opciones": ["OD", "DO", "NO"], "correcta": 1,
  "voz": ["Ahora vos. Juntá estos dos sonidos.", "¿Cómo se lee?", "¡*DO*!"]},
 {"t": "resumen", "items": [["N", "nnnn, por la nariz"], ["D", "da, suave"], ["DE A UNA", "una letra por vez"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "nnnn… por la nariz.", "da… suave, con la lengua en los dientes.", "Las aprendimos *de a una*.", CIERRE]},
]
N3 = [
 {"t": "chat", "contacto": {"nombre": "Abuela", "emoji": "👵"}, "mensajes": [{"yo": False, "txt": "EL PATO NADA"}, {"yo": True, "txt": "¡Lo leí, abuela!"}, {"yo": False, "txt": "¡Qué bien lees, Sofi!"}], "titulo": "LEER", "sub": "palabras con T, N y D",
  "voz": ["La abuela le escribe a Sofi.", "Sofi lee el mensaje despacio.", "¡Y lo entiende todo!", "Hoy: *leer palabras nuevas*."]},
 {"t": "fichas", "fichas": ["N", "I", "D", "O"], "grande": "NIDO", "etiqueta": "N · I · D · O",
  "voz": ["Primero, letra por letra: nnnn… i… do.", "Después, de a sílabas: ni… do.", "¡Todo junto: *NIDO*!"]},
 {"t": "bloques", "titulo": "MÁS PALABRAS", "items": [{"cab": "DADO", "txt": "DA + DO"}, {"cab": "NADA", "txt": "NA + DA"}, {"cab": "TODO", "txt": "TO + DO"}],
  "voz": ["Leemos más palabras, de a sílabas.", "da… do: *DADO*.", "na… da: *NADA*.", "to… do: *TODO*."]},
 {"t": "texto", "oracion": "EL PATO NADA", "marcas": [{"desde": 1, "hasta": 1, "etiqueta": "PA-TO", "color": "sol"}, {"desde": 2, "hasta": 2, "etiqueta": "NA-DA", "color": "sol"}],
  "voz": ["Ahora una oración: el pato nada.", "*PATO*: pa… to.", "*NADA*: nnnn… a… da."]},
 {"t": "pregunta", "pregunta": "¿Qué palabra forman NU y DO?", "opciones": ["DUNO", "NUDO", "NIDO"], "correcta": 1,
  "voz": ["Ahora vos. Juntá nu… y do.", "¿Qué palabra se forma?", "¡*NUDO*!"]},
 {"t": "resumen", "items": [["LETRAS", "nnnn… i…"], ["SÍLABAS", "NI · DO"], ["PALABRA", "NIDO"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Primero, *letra por letra*.", "Después, *de a sílabas*.", "Y al final, *la palabra entera*.", CIERRE]},
]
N4 = [
 {"t": "noticia", "cinta": "HUERTA DE LA ABUELA", "titular": "¡HAY QUE PONER CARTELES!", "bajada": "Sofi escribe los nombres", "emoji": "🪧", "titulo": "ESCRIBIR", "sub": "palabras con T, N y D",
  "voz": ["¡Noticia! En la huerta faltan *carteles*.", "Sofi va a escribir los nombres.", "Hoy: *escribir palabras nuevas*."]},
 {"t": "fichas", "fichas": ["D", "A", "D", "O"], "grande": "DADO", "etiqueta": "¡NO FALTA NINGUNA!",
  "voz": ["Sofi dice despacio: da… do.", "Escribe un sonido por vez: *DADO*.", "¡No le falta ninguna letra!"]},
 {"t": "antesdespues", "antes": {"cab": "FUERTE", "emoji": "🦆", "texto": "PATO"}, "despues": {"cab": "SUAVE", "emoji": "🎲", "texto": "DADO"},
  "voz": ["Ojo: estos dos sonidos se parecen.", "En PATO suena fuerte: to.", "En DADO suena suave: do."]},
 {"t": "orden", "titulo": "ARMAMOS NIDO", "items": [{"txt": "N", "emoji": "1️⃣"}, {"txt": "I", "emoji": "2️⃣"}, {"txt": "D", "emoji": "3️⃣"}, {"txt": "O", "emoji": "4️⃣"}], "relato": [2, 0, 3, 1],
  "voz": ["Las letras de NIDO se mezclaron.", "Las ponemos en *orden*, sonido por sonido.", "nnnn… i… do: ¡*NIDO*!"]},
 {"t": "pregunta", "pregunta": "¿Qué letra falta? PA_O", "opciones": ["T", "D", "N"], "correcta": 0,
  "voz": ["Ahora vos. pa… hueco… o.", "¿Suena fuerte o suave?", "¡Fuerte! pa… to: *PATO*."]},
 {"t": "resumen", "items": [["DECIR", "despacio"], ["ESCRIBIR", "sonido por sonido"], ["FUERTE O SUAVE", "PATO · DADO"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "*Decimos* la palabra despacio.", "*Escribimos* sonido por sonido.", "Y escuchamos si suena *fuerte o suave*.", CIERRE]},
]
for n, E in ((1, N1), (2, N2), (3, N3), (4, N4)):
    slug = f'medio-leng1-m5-n{n}'
    L = {"slug": slug, "step_id": STEP[n], "materia": "Lengua 1", "titulo": TIT[n], "sub": f"Lengua 1 · Misión 5 · Nivel {n}", "estilo": "primeros", "escenas": E}
    json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(E), 'escenas')
