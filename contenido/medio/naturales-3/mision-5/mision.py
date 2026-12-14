# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 (Nivel Medio, 3.º año) · Misión 5 · Invertebrados. Genera mision-5.json.
Regla de primeros años. Metáfora del año: Nina, investigadora con su cuaderno de campo.
Niveles: 1 insectos de seis patas · 2 arañas y escorpiones · 3 caracoles, lombrices y medusas · 4 su papel en el ambiente."""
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
"objetivo": "Vas a conocer cómo son los insectos.",
"vas_a_ver": ["Las tres partes", "Las seis patas", "Las antenas"],
"secciones": [
 S(1, "Cómo es un insecto", [
  D("Insectos", "Invertebrados con seis patas y el cuerpo en tres partes."),
  P("Las partes son <b>cabeza</b>, <b>tórax</b> y <b>abdomen</b>."),
  P("Tienen dos <b>antenas</b> para tocar y oler."),
  P("No tienen huesos: tienen una <b>cubierta dura</b> por fuera."),
  IMG("Las partes", "De adelante hacia atrás.", FG.nombres(["CABEZA", "TÓRAX", "ABDOMEN"], cols=3)),
 ]),
 S(1, "Muchos insectos", [
  P("La hormiga, la abeja y la mariposa son insectos."),
  P("Muchos tienen <b>alas</b>, como la mosca."),
  P("Para saber si es insecto, contamos las <b>patas</b>."),
  IMG("Insectos", "Todos con seis patas.", FG.nombres(["HORMIGA", "ABEJA", "MARIPOSA", "MOSCA"], cols=4)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("El insecto", "Pensá en cada una.", FG.tiras(["1. LAS PATAS DE UN INSECTO", "2. LAS PARTES DE SU CUERPO"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La abeja", "planteo": "¿Es insecto?", "pasos": ["Tiene seis patas.", "Tiene dos antenas.", "Es un insecto."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Los insectos tienen seis…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu insecto", "planteo": "Dibujá un insecto con sus tres partes."},
"tip": {"titulo": "Contá las patas", "texto": "Seis patas: es insecto."},
"ojo": ["La araña no es un insecto.", "No toques bichos que no conocés."],
"resumen": [{"titulo": "Insectos", "texto": "Seis patas."}, {"titulo": "Cuerpo", "texto": "Tres partes."}, {"titulo": "Antenas", "texto": "Dos."}],
"glosario": [{"palabra": "Tórax", "significado": "Parte del medio del cuerpo del insecto."}, {"palabra": "Abdomen", "significado": "Parte de atrás del cuerpo del insecto."}],
"carpeta": ["¿Cuántas patas tiene un insecto?", "¿En cuántas partes se divide su cuerpo?", "Leo dice que la araña es un insecto. ¿Tiene razón?"],
"carpeta_nivel": ["recordar", "recordar", "error"],
"respuestas_carpeta": [low("6") + low("SEIS") + low("6 PATAS") + low("SEIS PATAS"), low("3") + low("TRES") + low("3 PARTES") + low("TRES PARTES"), NO],
"soluciones": {"incompleto": "PATAS.", "solo": "Tu insecto.", "carpeta": ["Seis.", "Tres.", "No: tiene ocho patas."]},
}

N2 = {**ESTILO,
"objetivo": "Vas a conocer a las arañas y los escorpiones.",
"vas_a_ver": ["Los arácnidos", "La tela de araña", "El aguijón"],
"secciones": [
 S(1, "Los arácnidos", [
  D("Arácnidos", "Invertebrados con ocho patas y el cuerpo en dos partes."),
  P("No tienen <b>antenas</b> ni <b>alas</b>."),
  P("La araña teje una <b>tela</b> para atrapar insectos."),
  P("El escorpión tiene <b>pinzas</b> y un aguijón en la cola."),
  IMG("Arácnidos", "Ocho patas.", FG.nombres(["ARAÑA", "ESCORPIÓN"], cols=2)),
 ]),
 S(1, "Con cuidado", [
  P("Algunas arañas y escorpiones tienen <b>veneno</b>."),
  P("Si ves uno, no lo toques: <b>avisá a un adulto</b>."),
  P("Sacudí la ropa y el calzado antes de ponértelos."),
  IMG("Para cuidarte", "Siempre.", FG.tiras(["NO LOS TOQUES", "AVISÁ A UN ADULTO", "SACUDÍ EL CALZADO"], numeros=False, cols=1)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("Los arácnidos", "Pensá en cada una.", FG.tiras(["1. LAS PATAS DE UNA ARAÑA", "2. LA PUNTA DE LA COLA DEL ESCORPIÓN"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La araña", "planteo": "¿Es insecto?", "pasos": ["Tiene ocho patas.", "No tiene antenas.", "Es un arácnido."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Los arácnidos tienen ocho…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu dibujo", "planteo": "Dibujá una araña con sus ocho patas y su tela."},
"tip": {"titulo": "Contá otra vez", "texto": "Ocho patas: es arácnido."},
"ojo": ["Nunca toques arañas ni escorpiones.", "Los arácnidos no tienen antenas."],
"resumen": [{"titulo": "Arácnidos", "texto": "Ocho patas."}, {"titulo": "Araña", "texto": "Teje su tela."}, {"titulo": "Escorpión", "texto": "Pinzas y aguijón."}],
"glosario": [{"palabra": "Aguijón", "significado": "Punta con veneno en la cola."}, {"palabra": "Veneno", "significado": "Sustancia que hace mal al cuerpo."}],
"carpeta": ["¿Cuántas patas tiene una araña?", "¿Qué tiene el escorpión en la punta de la cola?", "Leo dice que si ve un escorpión lo agarra con la mano. ¿Está bien?"],
"carpeta_nivel": ["recordar", "recordar", "error"],
"respuestas_carpeta": [low("8") + low("OCHO") + low("8 PATAS") + low("OCHO PATAS"), low("AGUIJÓN") + low("AGUIJON") + low("UN AGUIJÓN") + low("UN AGUIJON") + low("VENENO"), NO],
"soluciones": {"incompleto": "PATAS.", "solo": "Tu dibujo.", "carpeta": ["Ocho.", "Un aguijón.", "No: avisa a un adulto."]},
}

N3 = {**ESTILO,
"objetivo": "Vas a conocer invertebrados de cuerpo blando.",
"vas_a_ver": ["El caracol", "La lombriz", "La medusa"],
"secciones": [
 S(1, "Cuerpo blando", [
  D("Cuerpo blando", "Cuerpo sin huesos ni cubierta dura, que se dobla."),
  P("El <b>caracol</b> lleva un caparazón en la espalda."),
  P("La <b>babosa</b> es parecida, pero no tiene caparazón."),
  P("La <b>lombriz</b> vive bajo la tierra y tiene anillos."),
  IMG("Blanditos", "No tienen patas.", FG.nombres(["CARACOL", "BABOSA", "LOMBRIZ"], cols=3)),
 ]),
 S(1, "En el agua", [
  P("La <b>medusa</b> vive en el mar y parece gelatina."),
  P("Tiene <b>tentáculos</b> que pican: no hay que tocarla."),
  P("El pulpo y la estrella de mar también viven en el agua."),
  IMG("En el mar", "Invertebrados del agua.", FG.nombres(["MEDUSA", "PULPO", "ESTRELLA DE MAR"], cols=3)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Qué sabés?", "Pensá en cada una.", FG.tiras(["1. LO QUE LLEVA EL CARACOL EN LA ESPALDA", "2. EL LUGAR DONDE VIVE LA MEDUSA"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "El caracol", "planteo": "¿Cómo es?", "pasos": ["Tiene cuerpo blando.", "Lleva un caparazón.", "Se arrastra y deja baba."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "La medusa tiene tentáculos que…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu búsqueda", "planteo": "Buscá caracoles en el jardín después de la lluvia. Dibujalos."},
"tip": {"titulo": "Después de la lluvia", "texto": "Salen caracoles y lombrices."},
"ojo": ["La medusa no es un pez.", "No toques medusas en la playa."],
"resumen": [{"titulo": "Caracol", "texto": "Con caparazón."}, {"titulo": "Lombriz", "texto": "Con anillos."}, {"titulo": "Medusa", "texto": "En el mar."}],
"glosario": [{"palabra": "Tentáculo", "significado": "Brazo largo y blando."}, {"palabra": "Gelatina", "significado": "Algo blando que tiembla."}],
"carpeta": ["¿Qué lleva el caracol en la espalda?", "¿Dónde vive la medusa?", "Leo dice que la medusa es un pez. ¿Tiene razón?"],
"carpeta_nivel": ["recordar", "recordar", "error"],
"respuestas_carpeta": [low("CAPARAZÓN") + low("CAPARAZON") + low("UN CAPARAZÓN") + low("UN CAPARAZON") + low("SU CASITA") + low("CASITA"), low("MAR") + low("EN EL MAR") + low("EL MAR") + low("AGUA") + low("EN EL AGUA"), NO],
"soluciones": {"incompleto": "PICAN.", "solo": "Tus caracoles.", "carpeta": ["Un caparazón.", "En el mar.", "No: es invertebrado."]},
}

N4 = {**ESTILO,
"objetivo": "Vas a descubrir para qué sirven los invertebrados.",
"vas_a_ver": ["Las abejas y las flores", "Las lombrices y el suelo", "Las arañas y los mosquitos"],
"secciones": [
 S(1, "Trabajos importantes", [
  P("Las <b>abejas</b> llevan el polen de flor en flor."),
  P("Así las flores se convierten en <b>frutos</b>."),
  P("Las <b>lombrices</b> dejan la tierra rica para las plantas."),
  P("Las <b>arañas</b> comen mosquitos y moscas."),
  IMG("Sus trabajos", "Todos ayudan.", FG.tiras(["ABEJA: POLEN", "LOMBRIZ: SUELO", "ARAÑA: MOSQUITOS"], numeros=False, cols=1)),
 ]),
 S(1, "Comida para otros", [
  P("Muchos insectos son la <b>comida</b> de aves, sapos y lagartos."),
  P("Si no hubiera abejas, habría <b>menos frutas</b>."),
  P("Por eso no matamos bichos sin razón."),
  IMG("Todo se conecta", "Unos dependen de otros.", FG.nombres(["ABEJA", "FLOR", "FRUTO"], cols=3)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Qué hacen?", "Pensá en cada una.", FG.tiras(["1. LO QUE LLEVAN LAS ABEJAS DE FLOR EN FLOR", "2. EL BICHO QUE COME MOSQUITOS"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La lombriz", "planteo": "¿Para qué sirve?", "pasos": ["Hace túneles.", "Entra aire y agua.", "Las plantas crecen mejor."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Las abejas llevan el…", "pasos": ["…___ de flor en flor."]},
"ejemplo_solo": {"titulo": "Tu dibujo", "planteo": "Dibujá una abeja trabajando en una flor."},
"tip": {"titulo": "Pequeños pero importantes", "texto": "Cada bichito tiene su trabajo."},
"ojo": ["No matamos bichos sin razón.", "Mirar sí; molestar, no."],
"resumen": [{"titulo": "Abejas", "texto": "Polen y frutos."}, {"titulo": "Lombrices", "texto": "Suelo rico."}, {"titulo": "Arañas", "texto": "Comen mosquitos."}],
"glosario": [{"palabra": "Polen", "significado": "Polvito amarillo de las flores."}, {"palabra": "Ambiente", "significado": "El lugar con todo lo que hay en él."}],
"carpeta": ["¿Qué llevan las abejas de flor en flor?", "¿Qué bicho come los mosquitos de la casa?", "Leo dice que todos los bichitos son malos. ¿Tiene razón?"],
"carpeta_nivel": ["recordar", "aplicar", "error"],
"respuestas_carpeta": [low("POLEN") + low("EL POLEN"), low("ARAÑA") + low("LA ARAÑA") + low("ARAÑAS") + low("LAS ARAÑAS"), NO],
"soluciones": {"incompleto": "POLEN.", "solo": "Tu dibujo.", "carpeta": ["El polen.", "La araña.", "No: cada uno tiene su trabajo."]},
}

ACT = {
"1": [MC("LOS INSECTOS TIENEN…", ["SEIS PATAS", "OCHO PATAS"], "SEIS PATAS", "Y TRES PARTES.", n="aplicar"), TF("LA ARAÑA ES UN INSECTO.", "FALSO", "TIENE OCHO PATAS.", n="error")],
"2": [MC("LA ARAÑA TIENE…", ["OCHO PATAS", "SEIS PATAS"], "OCHO PATAS", "ES ARÁCNIDO.", n="aplicar"), TF("SI VEO UN ESCORPIÓN, LO AGARRO.", "FALSO", "AVISO A UN ADULTO.", n="error")],
"3": [MC("EL CARACOL LLEVA EN LA ESPALDA UN…", ["CAPARAZÓN", "ALA"], "CAPARAZÓN", "SU CASITA.", n="aplicar"), TF("LA MEDUSA ES UN PEZ.", "FALSO", "ES INVERTEBRADO.", n="error")],
"4": [MC("LAS ABEJAS LLEVAN EL…", ["POLEN", "BARRO"], "POLEN", "DE FLOR EN FLOR.", n="aplicar"), TF("TODOS LOS BICHITOS SON MALOS.", "FALSO", "CADA UNO TIENE SU TRABAJO.", n="error")],
"5": [MC("RELÁMPAGO. SEIS PATAS Y DOS ANTENAS…", ["INSECTO", "ARÁCNIDO"], "INSECTO", "COMO LA HORMIGA.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. OCHO PATAS Y SIN ANTENAS…", ["ARÁCNIDO", "INSECTO"], "ARÁCNIDO", "COMO LA ARAÑA.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. VIVE BAJO LA TIERRA Y TIENE ANILLOS…", ["LOMBRIZ", "MEDUSA"], "LOMBRIZ", "MEJORA EL SUELO.", tiempo=30, n="aplicar"),
      MC("RELÁMPAGO. SIN ABEJAS HABRÍA MENOS…", ["FRUTAS", "PIEDRAS"], "FRUTAS", "LLEVAN EL POLEN.", tiempo=30, n="aplicar")],
}
EXAMEN = [
 [1, MC("¿CUÁNTAS PATAS TIENEN LOS INSECTOS?", ["SEIS", "OCHO"], "SEIS", "Y TRES PARTES.", n="recordar")],
 [2, MC("¿QUÉ TEJE LA ARAÑA?", ["UNA TELA", "UN NIDO"], "UNA TELA", "PARA ATRAPAR INSECTOS.", n="recordar")],
 [3, MC("¿DÓNDE VIVE LA MEDUSA?", ["EN EL MAR", "BAJO LA TIERRA"], "EN EL MAR", "TIENE TENTÁCULOS.", n="recordar")],
 [4, MC("¿PARA QUÉ SIRVEN LAS LOMBRICES?", ["MEJORAN EL SUELO", "COMEN FRUTAS"], "MEJORAN EL SUELO", "HACEN TÚNELES.", n="recordar")],
]
M = {"subject_id": "6d524570-8953-4105-9fc4-f937d67f13b3", "tema": 5, "estilo": "primeros",
     "practica": "Práctica general: invertebrados", "examen_titulo": "Nivel jefe: invertebrados",
     "niveles": {"1": N1, "2": N2, "3": N3, "4": N4}, "act": ACT, "examen": EXAMEN}
json.dump(M, open(os.path.join(AQUI, "mision-5.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
