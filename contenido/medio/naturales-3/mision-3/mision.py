# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 (Nivel Medio, 3.º año) · Misión 3 · Peces, anfibios y reptiles. Genera mision-3.json.
Regla de primeros años. Metáfora del año: Nina, investigadora con su cuaderno de campo.
Niveles: 1 peces y sus branquias · 2 anfibios y su doble vida · 3 reptiles y su piel · 4 comparo los tres grupos."""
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
"objetivo": "Vas a conocer cómo son los peces y cómo respiran.",
"vas_a_ver": ["Las partes del pez", "Las escamas", "Las branquias"],
"secciones": [
 S(1, "Cómo es un pez", [
  D("Peces", "Vertebrados que viven siempre en el agua."),
  P("Su cuerpo es <b>alargado</b> y está cubierto de <b>escamas</b>."),
  P("Nadan moviendo sus <b>aletas</b> y la cola."),
  IMG("Las partes del pez", "Cada una sirve para algo.", FG.nombres(["ESCAMAS", "ALETAS", "COLA", "BRANQUIAS"], cols=4)),
 ]),
 S(1, "Las branquias", [
  D("Branquias", "Partes del pez que sacan el oxígeno del agua."),
  P("El agua entra por la <b>boca</b> y pasa por las branquias."),
  P("Después sale por los <b>costados</b> de la cabeza."),
  IMG("Así respira", "Siempre dentro del agua.", FG.tiras(["ENTRA POR LA BOCA", "PASA POR LAS BRANQUIAS", "SALE POR LOS COSTADOS"], numeros=True, cols=1)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las pistas. Las vas a usar en la carpeta."),
  IMG("¿Qué parte es?", "Pensá en cada una.", FG.tiras(["1. SIRVE PARA RESPIRAR EN EL AGUA", "2. PLAQUITAS QUE CUBREN LA PIEL"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La mojarra", "planteo": "¿Cómo es este pez?", "pasos": ["Tiene escamas.", "Nada con aletas.", "Respira con branquias."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Los peces respiran con…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu pez", "planteo": "Dibujá un pez y escribí el nombre de sus partes."},
"tip": {"titulo": "Mirá la cabeza", "texto": "Las branquias están a los costados."},
"ojo": ["Los peces no respiran aire.", "Fuera del agua, el pez no puede respirar."],
"resumen": [{"titulo": "Peces", "texto": "Viven en el agua."}, {"titulo": "Escamas", "texto": "Cubren su piel."}, {"titulo": "Branquias", "texto": "Para respirar."}],
"glosario": [{"palabra": "Oxígeno", "significado": "Parte del aire y del agua que necesitamos para vivir."}, {"palabra": "Aleta", "significado": "Parte del pez que sirve para nadar."}],
"carpeta": ["¿Qué parte del pez es la pista 1?", "¿Qué parte del pez es la pista 2?", "Leo dice que los peces respiran con pulmones. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("BRANQUIAS") + low("LAS BRANQUIAS"), low("ESCAMAS") + low("LAS ESCAMAS"), NO],
"soluciones": {"incompleto": "BRANQUIAS.", "solo": "Tu pez.", "carpeta": ["Las branquias.", "Las escamas.", "No: con branquias."]},
}

N2 = {**ESTILO,
"objetivo": "Vas a conocer a los anfibios y cómo cambian al crecer.",
"vas_a_ver": ["La metamorfosis", "El renacuajo", "La doble vida"],
"secciones": [
 S(1, "La rana cambia", [
  D("Anfibios", "Vertebrados que viven en el agua y en la tierra."),
  P("La rana pone sus <b>huevos</b> en el agua."),
  P("Nace un <b>renacuajo</b>: tiene cola y no tiene patas."),
  P("Le salen patas, se achica la cola… ¡y es una rana!"),
  IMG("Metamorfosis", "Un gran cambio.", FG.tiras(["HUEVOS", "RENACUAJO", "LE SALEN PATAS", "RANA ADULTA"], numeros=True, cols=1)),
 ]),
 S(1, "Doble vida", [
  P("El renacuajo vive en el agua y respira con <b>branquias</b>."),
  P("La rana adulta respira con <b>pulmones</b> y con su piel."),
  P("Su piel es <b>húmeda</b> y no tiene escamas."),
  IMG("Anfibios", "Viven cerca del agua.", FG.nombres(["RANA", "SAPO"], cols=2)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("La rana", "Pensá en cada una.", FG.tiras(["1. LA CRÍA DE LA RANA, CON COLA", "2. LA PIEL DEL SAPO"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "El sapo", "planteo": "¿Por qué es anfibio?", "pasos": ["Nace en el agua.", "De grande, vive en la tierra.", "Su piel es húmeda."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "La cría de la rana se llama…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu dibujo", "planteo": "Dibujá cómo cambia la rana, del huevo al adulto."},
"tip": {"titulo": "Doble vida", "texto": "Anfibio quiere decir doble vida."},
"ojo": ["El renacuajo no es un pez.", "Los anfibios no tienen escamas."],
"resumen": [{"titulo": "Anfibios", "texto": "Agua y tierra."}, {"titulo": "Renacuajo", "texto": "La cría."}, {"titulo": "Piel", "texto": "Húmeda."}],
"glosario": [{"palabra": "Metamorfosis", "significado": "Gran cambio del cuerpo al crecer."}, {"palabra": "Renacuajo", "significado": "Cría de la rana o del sapo."}],
"carpeta": ["¿Cómo se llama la cría de la tarjeta 1?", "La piel de la tarjeta 2, ¿es húmeda o tiene escamas?", "Leo dice que el renacuajo es un pez. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("RENACUAJO") + low("EL RENACUAJO"), low("HÚMEDA") + low("HUMEDA") + low("ES HÚMEDA") + low("ES HUMEDA"), NO],
"soluciones": {"incompleto": "RENACUAJO.", "solo": "Tu dibujo.", "carpeta": ["Renacuajo.", "Húmeda.", "No: es un anfibio."]},
}

N3 = {**ESTILO,
"objetivo": "Vas a conocer a los reptiles y su piel.",
"vas_a_ver": ["La piel con escamas", "El sol", "Los huevos"],
"secciones": [
 S(1, "Los reptiles", [
  D("Reptiles", "Vertebrados con piel seca cubierta de escamas."),
  P("Respiran con <b>pulmones</b>."),
  P("El lagarto tiene patas cortas. La serpiente se <b>arrastra</b>."),
  P("La tortuga tiene un <b>caparazón</b>."),
  IMG("Reptiles", "Piel seca con escamas.", FG.nombres(["LAGARTO", "SERPIENTE", "TORTUGA", "YACARÉ"], cols=4)),
 ]),
 S(1, "Sol y huevos", [
  P("A la mañana, el lagarto está frío y se mueve <b>lento</b>."),
  P("Se pone al <b>sol</b> para calentarse."),
  P("Si hace mucho calor, busca la <b>sombra</b>."),
  P("Ponen <b>huevos con cáscara</b> en la tierra o la arena."),
  IMG("El día del lagarto", "Según el calor.", FG.tiras(["FRÍO: LENTO", "SOL: SE CALIENTA", "MUCHO CALOR: SOMBRA"], numeros=False, cols=1)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("Los reptiles", "Pensá en cada una.", FG.tiras(["1. LA PIEL DEL LAGARTO", "2. LOS HUEVOS DE LA TORTUGA"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La serpiente", "planteo": "¿Por qué es reptil?", "pasos": ["Piel seca con escamas.", "Respira con pulmones.", "Pone huevos."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Para calentarse, el lagarto se pone al…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu reptil", "planteo": "Dibujá un reptil y escribí cómo es su piel."},
"tip": {"titulo": "Tocá con los ojos", "texto": "La piel de un reptil es seca."},
"ojo": ["La serpiente es reptil aunque no tenga patas.", "No tocamos animales que no conocemos."],
"resumen": [{"titulo": "Reptiles", "texto": "Piel seca con escamas."}, {"titulo": "Sol", "texto": "Para calentarse."}, {"titulo": "Huevos", "texto": "Con cáscara."}],
"glosario": [{"palabra": "Caparazón", "significado": "Cubierta dura de la tortuga."}, {"palabra": "Yacaré", "significado": "Reptil grande de nuestros ríos."}],
"carpeta": ["¿Cómo es la piel del lagarto?", "¿Dónde pone sus huevos la tortuga: en el agua o en la tierra?", "Leo dice que la serpiente no es reptil porque no tiene patas. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("SECA CON ESCAMAS") + low("CON ESCAMAS") + low("ESCAMAS") + low("SECA"), low("TIERRA") + low("EN LA TIERRA") + low("EN LA ARENA") + low("ARENA"), NO],
"soluciones": {"incompleto": "SOL.", "solo": "Tu reptil.", "carpeta": ["Seca con escamas.", "En la tierra.", "No: es reptil."]},
}

N4 = {**ESTILO,
"objetivo": "Vas a comparar peces, anfibios y reptiles.",
"vas_a_ver": ["El cuadro", "Las diferencias", "Lo que comparten"],
"secciones": [
 S(1, "Comparo", [
  P("Nina arma un <b>cuadro</b> con los tres grupos."),
  P("Peces: agua, branquias, escamas."),
  P("Anfibios: agua y tierra, piel <b>húmeda</b>."),
  P("Reptiles: pulmones, piel <b>seca</b> con escamas."),
  IMG("Los tres grupos", "Son distintos.", FG.nombres(["PECES", "ANFIBIOS", "REPTILES"], cols=3)),
 ]),
 S(1, "Lo que comparten", [
  P("Los tres tienen <b>columna vertebral</b>: son vertebrados."),
  P("Los tres ponen <b>huevos</b>."),
  P("La <b>piel</b> es la mejor pista para saber qué grupo es."),
  IMG("En común", "Los tres grupos.", FG.nombres(["COLUMNA", "HUEVOS"], cols=2)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las pistas. Las vas a usar en la carpeta."),
  IMG("¿Qué grupo es?", "Pensá en cada una.", FG.tiras(["1. PIEL HÚMEDA Y SIN ESCAMAS", "2. LO QUE TIENEN LOS TRES"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "El tiburón", "planteo": "¿Qué grupo es?", "pasos": ["Vive en el agua.", "Respira con branquias.", "Es un pez."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Los tres grupos tienen columna…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu cuadro", "planteo": "Armá un cuadro con un pez, un anfibio y un reptil."},
"tip": {"titulo": "Mirá la piel", "texto": "Escamas, húmeda o seca: es la pista."},
"ojo": ["Solo los peces usan branquias toda la vida.", "Los tres son vertebrados."],
"resumen": [{"titulo": "Peces", "texto": "Branquias."}, {"titulo": "Anfibios", "texto": "Piel húmeda."}, {"titulo": "Reptiles", "texto": "Piel seca."}],
"glosario": [{"palabra": "Comparar", "significado": "Buscar en qué se parecen y en qué no."}, {"palabra": "Diferencia", "significado": "Algo que los hace distintos."}],
"carpeta": ["¿Qué grupo tiene la piel de la pista 1?", "¿Qué tienen los tres grupos en común?", "Leo dice que los tres grupos respiran con branquias. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "analizar", "error"],
"respuestas_carpeta": [low("ANFIBIOS") + low("ANFIBIO") + low("LOS ANFIBIOS"), low("COLUMNA VERTEBRAL") + low("COLUMNA") + low("SON VERTEBRADOS") + low("VERTEBRADOS") + low("PONEN HUEVOS") + low("HUEVOS") + low("HUESOS"), NO],
"soluciones": {"incompleto": "VERTEBRAL.", "solo": "Tu cuadro.", "carpeta": ["Los anfibios.", "Columna vertebral y huevos.", "No: solo los peces."]},
}

ACT = {
"1": [MC("LOS PECES RESPIRAN CON…", ["BRANQUIAS", "PULMONES"], "BRANQUIAS", "SACAN EL OXÍGENO DEL AGUA.", n="aplicar"), TF("LOS PECES RESPIRAN CON PULMONES.", "FALSO", "CON BRANQUIAS.", n="error")],
"2": [MC("LA CRÍA DE LA RANA ES EL…", ["RENACUAJO", "POLLITO"], "RENACUAJO", "TIENE COLA.", n="aplicar"), TF("EL RENACUAJO ES UN PEZ.", "FALSO", "ES UN ANFIBIO.", n="error")],
"3": [MC("LA PIEL DE LOS REPTILES ES…", ["SECA CON ESCAMAS", "HÚMEDA"], "SECA CON ESCAMAS", "COMO EL LAGARTO.", n="aplicar"), TF("LA SERPIENTE NO ES REPTIL PORQUE NO TIENE PATAS.", "FALSO", "ES REPTIL.", n="error")],
"4": [MC("¿CUÁL TIENE LA PIEL HÚMEDA?", ["EL SAPO", "EL LAGARTO"], "EL SAPO", "ES ANFIBIO.", n="aplicar"), TF("LOS TRES GRUPOS RESPIRAN CON BRANQUIAS.", "FALSO", "SOLO LOS PECES.", n="error")],
"5": [MC("RELÁMPAGO. VIVE EN EL AGUA Y TIENE ALETAS…", ["EL PEZ", "LA TORTUGA"], "EL PEZ", "RESPIRA CON BRANQUIAS.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. CRÍA CON COLA DE LA RANA…", ["RENACUAJO", "HUEVO"], "RENACUAJO", "VIVE EN EL AGUA.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. PIEL SECA CON ESCAMAS…", ["REPTIL", "ANFIBIO"], "REPTIL", "COMO EL YACARÉ.", tiempo=30, n="aplicar"),
      MC("RELÁMPAGO. LOS TRES GRUPOS SON…", ["VERTEBRADOS", "INVERTEBRADOS"], "VERTEBRADOS", "TIENEN COLUMNA.", tiempo=30, n="aplicar")],
}
EXAMEN = [
 [1, MC("¿CON QUÉ RESPIRAN LOS PECES?", ["BRANQUIAS", "PULMONES"], "BRANQUIAS", "EN EL AGUA.", n="recordar")],
 [2, MC("¿QUÉ QUIERE DECIR ANFIBIO?", ["DOBLE VIDA", "PIEL SECA"], "DOBLE VIDA", "AGUA Y TIERRA.", n="recordar")],
 [3, MC("¿CÓMO ES LA PIEL DE LOS REPTILES?", ["SECA CON ESCAMAS", "HÚMEDA"], "SECA CON ESCAMAS", "COMO LA SERPIENTE.", n="recordar")],
 [4, MC("¿QUÉ TIENEN LOS TRES GRUPOS?", ["COLUMNA VERTEBRAL", "BRANQUIAS"], "COLUMNA VERTEBRAL", "SON VERTEBRADOS.", n="recordar")],
]
M = {"subject_id": "6d524570-8953-4105-9fc4-f937d67f13b3", "tema": 3, "estilo": "primeros",
     "practica": "Práctica general: peces, anfibios y reptiles", "examen_titulo": "Nivel jefe: peces, anfibios y reptiles",
     "niveles": {"1": N1, "2": N2, "3": N3, "4": N4}, "act": ACT, "examen": EXAMEN}
json.dump(M, open(os.path.join(AQUI, "mision-3.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
