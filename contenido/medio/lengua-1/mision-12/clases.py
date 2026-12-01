# -*- coding: utf-8 -*-
"""Lengua 1 (Nivel Medio, 1.º año) · Misión 12 · Las letras que faltan: las 4 clases animadas.
Vía fonológica: la VOZ dice sonidos y palabras ancla («como en yoyo», «la que no suena»), nunca nombres de letras. Una letra nueva por vez: primero el sonido, después la sílaba y recién después la palabra.
Metáfora: el álbum del abecedario de Sofi. Genera tools/medio/clase/lecciones/medio-leng1-m12-n<N>.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
STEP = {1: '846e1a8d-044a-4abd-a795-1b3c625403fc', 2: 'be82999d-330e-46ad-b510-797de78d8084', 3: '62e19cf0-e9ff-430d-8862-3101bd153d35', 4: '95cf7e47-5aac-4b9c-831f-2221e6347363'}
TIT = {1: 'Conocer la Y y la Z', 2: 'Conocer la H y la Q', 3: 'Conocer la K y la X', 4: 'Leer y escribir palabras con todas las letras'}
FIN = {'titulo': '¡CLASE TERMINADA!', 'sub': 'Ahora, a practicar 🚀'}
CIERRE = "¡Muy bien! Ahora, *a practicar*."
SOFI = {"nombre": "Sofi", "emoji": "👧"}

N1 = [
 {"t": "historia", "personaje": SOFI, "lugar": "📒", "lineas": ["SOFI TIENE UN ÁLBUM DE LETRAS.", "¡LE FALTAN SEIS!", "HOY BUSCA DOS."], "titulo": "DOS LETRAS", "sub": "de a una",
  "voz": ["Sofi tiene un *álbum* de letras.", "¡Le faltan seis figuritas!", "Hoy: *dos letras nuevas, de a una*."]},
 {"t": "pizarra", "titulo": "LA PRIMERA", "lineas": [{"txt": "Y", "color": "coral", "marca": "circulo"}, {"txt": "YA · YE · YO · YU"}, {"txt": "YOYO", "color": "verde", "marca": "subraya"}],
  "voz": ["Primero, esta letra.", "Suena así: yyyy…", "Pegada a una vocal: ya… ye… yo… yu.", "yo… yo: *YOYO*."]},
 {"t": "silabas", "palabra": "YEMA", "silabas": ["YE", "MA"], "tonica": 0, "tipo": "2 SÍLABAS",
  "voz": ["Con esa letra leemos otra palabra.", "ye… ma.", "¡*YEMA*! Lo amarillo del huevo."]},
 {"t": "zoom", "niveles": [{"emoji": "🐍", "txt": "LA LETRA Z"}, {"emoji": "👄", "txt": "ZA · ZO · ZU"}, {"emoji": "👟", "txt": "ZAPATO"}],
  "voz": ["Ahora, la otra letra.", "Suena como una serpiente: ssss…", "Pegada a una vocal: ssss… a: *ZA*.", "ssss… o: *ZO*. ssss… u: *ZU*.", "za… pa… to: *ZAPATO*."]},
 {"t": "antesdespues", "antes": {"cab": "SE ESCUCHA", "emoji": "👂", "texto": "SSSS"}, "despues": {"cab": "SE ESCRIBE", "emoji": "✍️", "texto": "ZORRO"},
  "voz": ["En *zorro* escuchamos ssss…", "Suena igual que en *sopa*.", "¡Pero se escribe con la letra nueva!"]},
 {"t": "pregunta", "pregunta": "¿CUÁL EMPIEZA COMO ZAPATO?", "opciones": ["ZORRO", "YOYO", "MESA"], "correcta": 0,
  "voz": ["Ahora vos: ¿cuál empieza como zapato?", "Mirá la primera letra.", "¡*ZORRO*! zo… rro."]},
 {"t": "resumen", "items": [["YOYO", "YA, YE, YO, YU"], ["ZAPATO", "ZA, ZO, ZU"], ["¡DOS MÁS!", "PARA EL ÁLBUM"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "La de *yoyo*: ya, ye, yo, yu.", "La de *zapato*: za, zo, zu.", "¡Dos figuritas más para el álbum!", CIERRE]},
]
N2 = [
 {"t": "noticia", "cinta": "MISTERIO", "titular": "¡UNA LETRA QUE NO SUENA!", "bajada": "SOFI LA ENCONTRÓ EN HUEVO", "emoji": "🥚", "titulo": "DOS LETRAS", "sub": "de a una",
  "voz": ["¡Misterio: una letra que *no suena*!", "Sofi la encontró en *huevo*.", "Hoy: *dos letras nuevas, de a una*."]},
 {"t": "definicion", "palabra": "LA LETRA CALLADA", "texto": "LA H SE ESCRIBE PERO NO SUENA", "emoji": "🤫",
  "voz": ["Primero, la letra *callada*.", "Escuchá: ue… vo: *HUEVO*.", "Está escrita, pero no se escucha."]},
 {"t": "bloques", "titulo": "LA CALLADA NO SE ESCUCHA", "items": [{"cab": "HADA", "txt": "SUENA: A · DA"}, {"cab": "HOJA", "txt": "SUENA: O · JA"}, {"cab": "HELADO", "txt": "SUENA: E · LA · DO"}],
  "voz": ["Leemos sin hacer ningún sonido para ella.", "a… da: *HADA*.", "o… ja: *HOJA*.", "e… la… do: *HELADO*."]},
 {"t": "fichas", "fichas": ["Q", "U", "E"], "grande": "QUE", "etiqueta": "Q · U · E",
  "voz": ["Ahora, la otra letra.", "Siempre va con una amiga que no suena.", "Juntas con la vocal: que… qui…", "que… so: *QUESO*."]},
 {"t": "completa", "antes": "", "despues": "UESO", "opciones": ["Q", "H"], "correcta": 0,
  "voz": ["Completá: …ueso.", "¿La callada o la de *queso*?", "¡La de *queso*! que… so."]},
 {"t": "resumen", "items": [["HUEVO", "LA LETRA CALLADA"], ["QUESO", "QUE, QUI"], ["¡DOS MÁS!", "PARA EL ÁLBUM"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "La de *huevo* no suena.", "La de *queso*: que, qui.", "¡Dos figuritas más para el álbum!", CIERRE]},
]
N3 = [
 {"t": "reto", "texto": "¿QUÉ FRUTA ES VERDE POR DENTRO Y PELUDA POR FUERA?", "segundos": 8, "respuesta": "¡EL KIWI!", "emoji": "🥝", "titulo": "LAS ÚLTIMAS", "sub": "de a una",
  "voz": ["Desafío: ¿qué fruta es verde por dentro?", "¡El *kiwi*!", "Hoy: *las dos últimas letras, de a una*."]},
 {"t": "comparar", "a": {"cab": "KILO", "texto": "KI", "emoji": "⚖️"}, "b": {"cab": "CASA", "texto": "CA", "emoji": "🏠"}, "signo": "=",
  "voz": ["Primero, la letra de *kiwi*.", "Suena como en *casa*: ka… ki… ko.", "*Kilo* y *casa* empiezan con el mismo sonido.", "¡Pero se escriben con letras distintas!"]},
 {"t": "pistas", "problema": "¿QUÉ ANIMAL ES?", "pistas": ["VIVE EN LOS ÁRBOLES", "ES GRIS Y PELUDO", "EMPIEZA COMO KIWI"], "respuesta": "KOALA 🐨",
  "voz": ["Adivinanza: ¿qué animal es?", "Pista uno: vive en los árboles.", "Pista dos: es gris y peludo.", "Pista tres: empieza como *kiwi*.", "¡El *koala*!"]},
 {"t": "silabas", "palabra": "TAXI", "silabas": ["TA", "XI"], "tonica": 0, "tipo": "2 SÍLABAS",
  "voz": ["Ahora, la otra letra.", "Suena con dos sonidos juntos: ks.", "ta… ksi: *TAXI*."]},
 {"t": "unir", "titulo": "¿CUÁL VA?", "pares": [["KIWI", "K"], ["TAXI", "X"], ["KOALA", "K"]],
  "voz": ["Unimos cada palabra con su letra.", "Kiwi: la que suena como en casa.", "Taxi: la que suena *ks*.", "Koala: la de *kiwi*."]},
 {"t": "resumen", "items": [["KIWI", "KA, KI, KO"], ["TAXI", "SUENA KS"], ["¡COMPLETO!", "EL ÁLBUM"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "La de *kiwi*: suena como en casa.", "La de *taxi*: suena ks.", "¡El álbum está *completo*!", CIERRE]},
]
N4 = [
 {"t": "chat", "contacto": {"nombre": "Tomi", "emoji": "👦"}, "mensajes": [{"yo": False, "txt": "¿COMPLETASTE EL ÁLBUM? 📒"}, {"yo": True, "txt": "¡SÍ! ¡TODAS LAS LETRAS!"}], "titulo": "LEER", "sub": "y escribir",
  "voz": ["Tomi pregunta: ¿completaste el álbum?", "Sofi responde: ¡sí, todas las letras!", "Hoy: *leer y escribir con todas*."]},
 {"t": "tipeo", "titulo": "LEEMOS", "items": [{"p": "HE · LA · DO", "r": "HELADO"}, {"p": "ZO · RRO", "r": "ZORRO"}, {"p": "QUE · SO", "r": "QUESO"}],
  "voz": ["e… la… do: *HELADO*. La callada no suena.", "zo… rro: *ZORRO*.", "que… so: *QUESO*."]},
 {"t": "escape", "titulo": "LA PUERTA DEL ÁLBUM", "candados": [{"p": "_ADA", "r": "H"}, {"p": "_APATO", "r": "Z"}, {"p": "_IWI", "r": "K"}],
  "voz": ["¡Para cerrar el álbum, abrimos los candados!", "Hada: la letra *callada*.", "Zapato: la que suena *ssss*.", "Kiwi: la de *kiwi*.", "¡Escapamos!"]},
 {"t": "errores", "items": [{"mal": "QESO", "bien": "QUESO"}, {"mal": "UEVO", "bien": "HUEVO"}],
  "voz": ["Cuidado con estos errores.", "Queso lleva su *amiga* que no suena.", "Huevo lleva la letra *callada*."]},
 {"t": "consejo", "titulo": "LEÉ DESPACIO", "texto": "JUNTÁ LAS SÍLABAS DE A UNA", "emoji": "🐢",
  "voz": ["Truco: juntá las sílabas *de a una*."]},
 {"t": "resumen", "items": [["YOYO · ZAPATO", "DOS LETRAS"], ["HUEVO · QUESO", "DOS MÁS"], ["KIWI · TAXI", "¡Y LAS ÚLTIMAS!"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Las de *yoyo* y *zapato*.", "Las de *huevo* y *queso*.", "¡Y las de *kiwi* y *taxi*!", CIERRE]},
]
for n, E in ((1, N1), (2, N2), (3, N3), (4, N4)):
    slug = f'medio-leng1-m12-n{n}'
    L = {"slug": slug, "step_id": STEP[n], "materia": "Lengua 1", "titulo": TIT[n], "sub": f"Lengua 1 · Misión 12 · Nivel {n}", "estilo": "primeros", "escenas": E}
    json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(E), 'escenas')
