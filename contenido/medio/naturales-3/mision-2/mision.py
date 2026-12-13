# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 (Nivel Medio, 3.º año) · Misión 2 · Clasificar seres vivos. Genera mision-2.json.
Regla de primeros años. Metáfora del año: Nina, investigadora con su cuaderno de campo.
Niveles: 1 elegir un criterio · 2 claves para identificar · 3 vertebrados e invertebrados · 4 armo mi clasificación."""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
import figuras as FG

D = lambda t, x: {"tipo": "definicion", "titulo": t, "texto": x}
P = lambda x: {"tipo": "parrafo", "texto": x}
IMG = lambda t, pie, b64: {"tipo": "imagen", "imagen_tipo": "ilustracion", "titulo": t, "texto": pie, "png_base64": b64}
S = lambda e, t, b: {"etapa": e, "titulo": t, "bloques": b}
MC = lambda p, o, ok, e, **k: {"t": "multiple_choice", "p": p, "o": o, "r": {"correcta": ok}, "e": e, **k}
TF = lambda p, ok, e, **k: {"t": "true_false", "p": p, "o": ["VERDADERO", "FALSO"], "r": {"correcta": ok}, "e": e, **k}
ESTILO = {"estilo": "primeros"}
low = lambda w: [w, w.lower(), w.capitalize()]
NO = ["NO", "no", "No"]

N1 = {**ESTILO,
"objetivo": "Vas a clasificar seres vivos con un criterio.",
"vas_a_ver": ["Clasificar", "El criterio", "Lo que tienen en común"],
"secciones": [
 S(1, "Clasificar", [
  D("Clasificar", "Armar grupos con lo que se parece."),
  P("Nina tiene fotos de muchos animales."),
  P("Los quiere <b>ordenar en grupos</b>."),
  D("Criterio", "La característica que elegimos para armar los grupos."),
  IMG("Las fotos de Nina", "Están mezcladas.", FG.nombres(["PALOMA", "PERRO", "PEZ", "MARIPOSA"], cols=4)),
 ]),
 S(1, "Un criterio, otros grupos", [
  P("Si el criterio es <b>cómo se mueven</b>: vuelan, caminan o nadan."),
  P("Si el criterio es <b>dónde viven</b>: en el agua o en la tierra."),
  P("¡Con otro criterio, los grupos cambian!"),
  IMG("Criterios", "Elegimos uno por vez.", FG.nombres(["CÓMO SE MUEVE", "DÓNDE VIVE", "SI TIENE ALAS"], cols=3)),
 ]),
 S(2, "Para practicar", [
  P("Mirá los grupos. Los vas a usar en la carpeta."),
  IMG("Los grupos de Leo", "¿Qué tienen en común?", FG.tiras(["1. PEZ, PULPO, BALLENA", "2. PALOMA, MARIPOSA, MURCIÉLAGO"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "Cómo se mueven", "planteo": "¿Qué grupos arma Nina?", "pasos": ["Vuelan: paloma y mariposa.", "Caminan: perro.", "Nadan: pez."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "La característica que elegimos para agrupar es el…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tus grupos", "planteo": "Elegí cuatro animales. Agrupalos según dónde viven."},
"tip": {"titulo": "Uno por vez", "texto": "Usamos un solo criterio a la vez."},
"ojo": ["Hay muchas formas de clasificar.", "Todos los del grupo cumplen el criterio."],
"resumen": [{"titulo": "Clasificar", "texto": "Armar grupos."}, {"titulo": "Criterio", "texto": "Lo que elegimos mirar."}, {"titulo": "Grupos", "texto": "Cambian con el criterio."}],
"glosario": [{"palabra": "Característica", "significado": "Algo que tiene un ser vivo, como alas o pelos."}, {"palabra": "Desplazarse", "significado": "Moverse de un lugar a otro."}],
"carpeta": ["¿Qué tiene en común el grupo 1?", "¿Qué tiene en común el grupo 2?", "Leo dice que hay una sola forma de clasificar. ¿Tiene razón?"],
"carpeta_nivel": ["analizar", "analizar", "error"],
"respuestas_carpeta": [low("VIVEN EN EL AGUA") + low("EN EL AGUA") + low("EL AGUA") + low("AGUA") + low("NADAN"), low("VUELAN") + low("TIENEN ALAS") + low("ALAS"), NO],
"soluciones": {"incompleto": "CRITERIO.", "solo": "Tus grupos.", "carpeta": ["Viven en el agua.", "Vuelan.", "No: hay muchas."]},
}

N2 = {**ESTILO,
"objetivo": "Vas a usar una clave para saber qué ser vivo es.",
"vas_a_ver": ["La clave", "Preguntas de sí o no", "Llegar al nombre"],
"secciones": [
 S(1, "La clave", [
  D("Clave", "Lista de preguntas de sí o no para identificar un ser vivo."),
  P("Cada respuesta nos lleva a la <b>próxima pregunta</b>."),
  P("Al final, la clave nos dice el <b>nombre</b>."),
  IMG("La clave de Nina", "Se lee en orden.", FG.tiras(["¿TIENE PATAS?", "¿TIENE 6 PATAS?", "¿TIENE PLUMAS?"], numeros=True, cols=1)),
 ]),
 S(1, "Una buena pregunta", [
  P("Una buena pregunta <b>separa</b> a dos seres vivos."),
  P("¿Tiene plumas? La paloma dice sí. El perro dice no."),
  P("¿Es un ser vivo? Los dos dicen sí: <b>no sirve</b>."),
  IMG("Separar", "Uno dice sí y el otro no.", FG.nombres(["PALOMA: SÍ", "PERRO: NO"], cols=2)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las respuestas. Las vas a usar en la carpeta."),
  IMG("¿Qué ser vivo es?", "Seguí la clave.", FG.tiras(["1. PATAS: NO · VIVE EN EL AGUA: SÍ", "2. PATAS: SÍ · 6 PATAS: SÍ"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La gallina", "planteo": "¿Cómo la identifica Nina?", "pasos": ["¿Tiene patas? Sí.", "¿Tiene 6 patas? No.", "¿Tiene plumas? Sí: gallina."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Las preguntas de una clave se responden con…", "pasos": ["…SÍ O ___ ."]},
"ejemplo_solo": {"titulo": "Tu pregunta", "planteo": "Escribí una pregunta que separe a un gato de una gallina."},
"tip": {"titulo": "En orden", "texto": "La clave se lee de arriba abajo."},
"ojo": ["En una clave no se adivina.", "Una buena pregunta tiene respuestas distintas."],
"resumen": [{"titulo": "Clave", "texto": "Preguntas de sí o no."}, {"titulo": "Pregunta", "texto": "Separa a dos."}, {"titulo": "Final", "texto": "Llegamos al nombre."}],
"glosario": [{"palabra": "Identificar", "significado": "Descubrir qué es o cómo se llama."}, {"palabra": "Separar", "significado": "Poner en lugares distintos."}],
"carpeta": ["¿Qué ser vivo es en la tarjeta 1?", "¿Qué ser vivo es en la tarjeta 2?", "Leo dice que la clave se usa adivinando. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("PEZ") + low("UN PEZ") + low("EL PEZ"), low("HORMIGA") + low("UNA HORMIGA") + low("LA HORMIGA"), NO],
"soluciones": {"incompleto": "NO.", "solo": "Por ejemplo: ¿tiene plumas?", "carpeta": ["El pez.", "La hormiga.", "No: se responde."]},
}

N3 = {**ESTILO,
"objetivo": "Vas a separar vertebrados e invertebrados.",
"vas_a_ver": ["La columna vertebral", "Vertebrados", "Invertebrados"],
"secciones": [
 S(1, "Vertebrados", [
  D("Vertebrados", "Animales con huesos y columna vertebral."),
  P("La <b>columna vertebral</b> es una fila de huesitos en la espalda."),
  P("El perro, el pez, la gallina y la serpiente son vertebrados."),
  IMG("Vertebrados", "Tienen huesos por dentro.", FG.nombres(["PERRO", "PEZ", "GALLINA", "SERPIENTE"], cols=4)),
 ]),
 S(1, "Invertebrados", [
  D("Invertebrados", "Animales sin huesos ni columna vertebral."),
  P("La lombriz es <b>blanda</b>. El caracol tiene <b>caparazón</b>."),
  P("La hormiga tiene una <b>cubierta dura</b> por fuera."),
  IMG("Invertebrados", "No tienen huesos.", FG.nombres(["LOMBRIZ", "CARACOL", "HORMIGA", "ARAÑA"], cols=4)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Tiene huesos?", "Pensá en cada uno.", FG.tiras(["1. EL PERRO", "2. EL CARACOL"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "El pez", "planteo": "¿Es vertebrado?", "pasos": ["Tiene espinas: son huesos.", "Tiene columna vertebral.", "Es vertebrado."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Los animales sin huesos son…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu lista", "planteo": "Escribí dos vertebrados y dos invertebrados."},
"tip": {"titulo": "Tocá tu espalda", "texto": "¡Tu columna vertebral está ahí!"},
"ojo": ["Las personas también somos vertebrados.", "Un caparazón no es un hueso."],
"resumen": [{"titulo": "Vertebrados", "texto": "Con huesos."}, {"titulo": "Columna", "texto": "Huesitos de la espalda."}, {"titulo": "Invertebrados", "texto": "Sin huesos."}],
"glosario": [{"palabra": "Esqueleto", "significado": "Todos los huesos del cuerpo juntos."}, {"palabra": "Caparazón", "significado": "Cubierta dura que protege."}],
"carpeta": ["¿El perro es vertebrado o invertebrado?", "¿El caracol es vertebrado o invertebrado?", "Leo dice que todos los animales tienen huesos. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("VERTEBRADO") + low("ES VERTEBRADO"), low("INVERTEBRADO") + low("ES INVERTEBRADO"), NO],
"soluciones": {"incompleto": "INVERTEBRADOS.", "solo": "Tu lista.", "carpeta": ["Vertebrado.", "Invertebrado.", "No: los invertebrados no."]},
}

N4 = {**ESTILO,
"objetivo": "Vas a armar tu propia clasificación en un cuadro.",
"vas_a_ver": ["Los pasos", "El cuadro", "Revisar"],
"secciones": [
 S(1, "Armo mi cuadro", [
  P("Nina elige seis seres vivos y <b>un criterio</b>."),
  P("Arma un <b>cuadro</b>: una columna por cada grupo."),
  P("Cada ser vivo va en <b>un solo grupo</b>."),
  IMG("Los pasos", "En orden.", FG.tiras(["ELIJO LOS SERES VIVOS", "ELIJO EL CRITERIO", "ARMO EL CUADRO", "UBICO CADA UNO"], numeros=True, cols=1)),
 ]),
 S(1, "Reviso", [
  P("Al terminar, Nina <b>revisa</b> uno por uno."),
  P("Si alguno no cumple el criterio, lo <b>cambia</b> de columna."),
  IMG("El cuadro de Nina", "Dos columnas.", FG.nombres(["AGUA", "TIERRA"], cols=2)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Dónde va?", "Pensá en cada uno.", FG.tiras(["1. LA ARAÑA: ¿VERTEBRADOS O INVERTEBRADOS?", "2. LA BALLENA: ¿AGUA O TIERRA?"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "Mi cuadro", "planteo": "¿Dónde viven?", "pasos": ["Agua: pez y pulpo.", "Tierra: vaca y hormiga.", "Cada uno en un grupo."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "En un cuadro, cada grupo tiene su…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu cuadro", "planteo": "Armá un cuadro con seis animales y un criterio."},
"tip": {"titulo": "Ponele nombre", "texto": "Cada columna lleva el nombre del grupo."},
"ojo": ["Un solo criterio por cuadro.", "Nadie queda en dos grupos."],
"resumen": [{"titulo": "Criterio", "texto": "Uno solo."}, {"titulo": "Cuadro", "texto": "Una columna por grupo."}, {"titulo": "Revisar", "texto": "Uno por uno."}],
"glosario": [{"palabra": "Cuadro", "significado": "Dibujo con columnas para ordenar datos."}, {"palabra": "Columna", "significado": "Parte de un cuadro, de arriba abajo."}],
"carpeta": ["¿En qué grupo va la araña?", "¿En qué grupo va la ballena?", "Leo dice que un ser vivo va en dos grupos. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("INVERTEBRADOS") + low("INVERTEBRADO"), low("AGUA") + low("EN EL AGUA") + low("EL AGUA"), NO],
"soluciones": {"incompleto": "COLUMNA.", "solo": "Tu cuadro.", "carpeta": ["Invertebrados.", "Agua.", "No: va en uno solo."]},
}

ACT = {
"1": [MC("CON EL CRITERIO «DÓNDE VIVE», EL PEZ VA EN…", ["AGUA", "TIERRA"], "AGUA", "VIVE EN EL AGUA.", n="aplicar"), TF("HAY UNA SOLA FORMA DE CLASIFICAR.", "FALSO", "HAY MUCHOS CRITERIOS.", n="error")],
"2": [MC("¿QUÉ PREGUNTA SEPARA A LA PALOMA DEL PERRO?", ["¿TIENE PLUMAS?", "¿ES UN SER VIVO?"], "¿TIENE PLUMAS?", "UNO DICE SÍ Y EL OTRO NO.", n="aplicar"), TF("LA CLAVE SE USA ADIVINANDO.", "FALSO", "SE RESPONDE.", n="error")],
"3": [MC("EL CARACOL ES…", ["INVERTEBRADO", "VERTEBRADO"], "INVERTEBRADO", "NO TIENE HUESOS.", n="aplicar"), TF("TODOS LOS ANIMALES TIENEN HUESOS.", "FALSO", "LOS INVERTEBRADOS NO.", n="error")],
"4": [MC("EN UN CUADRO, CADA SER VIVO VA EN…", ["UN SOLO GRUPO", "DOS GRUPOS"], "UN SOLO GRUPO", "NO SE REPITE.", n="aplicar"), TF("UN SER VIVO PUEDE IR EN LOS DOS GRUPOS.", "FALSO", "VA EN UNO SOLO.", n="error")],
"5": [MC("RELÁMPAGO. LO QUE ELEGIMOS PARA AGRUPAR ES EL…", ["CRITERIO", "CUADRO"], "CRITERIO", "UNO POR VEZ.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. PREGUNTAS DE SÍ O NO PARA IDENTIFICAR…", ["LA CLAVE", "EL CUADRO"], "LA CLAVE", "LLEVA AL NOMBRE.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. EL PERRO ES…", ["VERTEBRADO", "INVERTEBRADO"], "VERTEBRADO", "TIENE HUESOS.", tiempo=30, n="aplicar"),
      MC("RELÁMPAGO. LA LOMBRIZ ES…", ["INVERTEBRADO", "VERTEBRADO"], "INVERTEBRADO", "ES BLANDA.", tiempo=30, n="aplicar")],
}
EXAMEN = [
 [1, MC("¿QUÉ ES UN CRITERIO?", ["LO QUE ELEGIMOS PARA AGRUPAR", "UN ANIMAL"], "LO QUE ELEGIMOS PARA AGRUPAR", "COMO DÓNDE VIVE.", n="recordar")],
 [2, MC("¿QUÉ ES UNA CLAVE?", ["PREGUNTAS DE SÍ O NO", "UN DIBUJO"], "PREGUNTAS DE SÍ O NO", "PARA IDENTIFICAR.", n="recordar")],
 [3, MC("¿QUÉ TIENEN LOS VERTEBRADOS?", ["COLUMNA VERTEBRAL", "CAPARAZÓN"], "COLUMNA VERTEBRAL", "Y HUESOS.", n="recordar")],
 [4, MC("EN UN CUADRO, ¿CUÁNTOS CRITERIOS USAMOS?", ["UNO", "MUCHOS"], "UNO", "UNO POR VEZ.", n="recordar")],
]
M = {"subject_id": "6d524570-8953-4105-9fc4-f937d67f13b3", "tema": 2, "estilo": "primeros",
     "practica": "Práctica general: clasificar seres vivos", "examen_titulo": "Nivel jefe: clasificar seres vivos",
     "niveles": {"1": N1, "2": N2, "3": N3, "4": N4}, "act": ACT, "examen": EXAMEN}
json.dump(M, open(os.path.join(AQUI, "mision-2.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
