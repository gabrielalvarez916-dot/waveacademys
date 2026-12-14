# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 (Nivel Medio, 3.º año) · Misión 4 · Aves y mamíferos (VARIANTE). Genera mision-4.json.
Regla de primeros años. Metáfora del año: Nina, investigadora con su cuaderno de campo.
Niveles: 1 aves y el vuelo · 2 mamíferos y la lactancia · 3 animales argentinos en peligro · 4 comparo aves y mamíferos.
VARIANTE: los bloques "neutro" llevan lo que ven los alumnos de otros países (animales de América en lugar de los argentinos)."""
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
"objetivo": "Vas a conocer cómo son las aves.",
"vas_a_ver": ["Las plumas y las alas", "El pico", "Los huevos"],
"secciones": [
 S(1, "Cómo es un ave", [
  D("Aves", "Vertebrados con plumas, pico y dos patas."),
  P("En lugar de brazos tienen <b>alas</b>."),
  P("Sus huesos son <b>livianos</b>: eso las ayuda a volar."),
  P("El pingüino no vuela, pero también es un ave."),
  IMG("Partes del ave", "Todas las aves las tienen.", FG.nombres(["PLUMAS", "ALAS", "PICO", "DOS PATAS"], cols=4)),
 ]),
 S(1, "Picos y nidos", [
  P("Las aves no tienen dientes: comen con el <b>pico</b>."),
  P("Pico corto para semillas. Pico largo para el néctar."),
  P("Ponen <b>huevos con cáscara</b> en un nido y los empollan."),
  {**P("El hornero arma su nido con <b>barro</b>, como un horno."), "neutro": {"texto": "Algunos pájaros arman su nido con <b>barro</b>."}},
  IMG("Los picos", "Según lo que comen.", FG.tiras(["CORTO: SEMILLAS", "LARGO: NÉCTAR", "GANCHO: CARNE"], numeros=False, cols=1)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las pistas. Las vas a usar en la carpeta."),
  IMG("¿Qué parte es?", "Pensá en cada una.", FG.tiras(["1. CUBREN SU CUERPO Y LO ABRIGAN", "2. CON ÉL COME, PORQUE NO TIENE DIENTES"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La paloma", "planteo": "¿Por qué es un ave?", "pasos": ["Tiene plumas.", "Tiene pico y dos patas.", "Pone huevos."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Las aves no tienen dientes: comen con el…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu ave", "planteo": "Dibujá un ave y escribí el nombre de sus partes."},
"tip": {"titulo": "Mirá el pico", "texto": "El pico cuenta qué come el ave."},
"ojo": ["No todas las aves vuelan.", "Los nidos no se tocan."],
"resumen": [{"titulo": "Aves", "texto": "Plumas y pico."}, {"titulo": "Alas", "texto": "En lugar de brazos."}, {"titulo": "Huevos", "texto": "Con cáscara."}],
"glosario": [{"palabra": "Empollar", "significado": "Dar calor a los huevos sentándose encima."}, {"palabra": "Néctar", "significado": "Juguito dulce de las flores."}],
"carpeta": ["¿Qué parte del ave es la pista 1?", "¿Qué parte del ave es la pista 2?", "Leo dice que todas las aves vuelan. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("PLUMAS") + low("LAS PLUMAS"), low("PICO") + low("EL PICO"), NO],
"soluciones": {"incompleto": "PICO.", "solo": "Tu ave.", "carpeta": ["Las plumas.", "El pico.", "No: el pingüino no vuela."]},
}

N2 = {**ESTILO,
"objetivo": "Vas a conocer cómo son los mamíferos.",
"vas_a_ver": ["Los pelos", "La leche", "Las crías"],
"secciones": [
 S(1, "Cómo es un mamífero", [
  D("Mamíferos", "Vertebrados con pelos, cuyas crías toman leche."),
  P("Las crías se forman en la <b>panza</b> de la mamá."),
  P("Al nacer, <b>maman</b>: toman leche de su mamá."),
  P("Respiran con <b>pulmones</b>. ¡Las personas somos mamíferos!"),
  IMG("Mamíferos", "Todos toman leche de chiquitos.", FG.nombres(["PERRO", "VACA", "BALLENA", "MURCIÉLAGO"], cols=4)),
 ]),
 S(1, "Las crías", [
  P("Cada cría tiene su nombre: la vaca tiene un <b>ternero</b>."),
  P("La perra tiene <b>cachorros</b>. La yegua, un <b>potrillo</b>."),
  P("La mamá cuida a su cría hasta que crece."),
  IMG("Mamá y cría", "Cada una con su nombre.", FG.tiras(["VACA: TERNERO", "PERRA: CACHORRO", "YEGUA: POTRILLO"], numeros=False, cols=1)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Qué toman?", "Pensá en cada una.", FG.tiras(["1. LO QUE TOMA EL TERNERO AL NACER", "2. LA BALLENA: ¿MAMÍFERO O PEZ?"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La ballena", "planteo": "¿Por qué es mamífero?", "pasos": ["Respira aire.", "Su cría nace de la panza.", "Toma leche."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Las crías de los mamíferos toman…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu lista", "planteo": "Escribí tres mamíferos y el nombre de sus crías."},
"tip": {"titulo": "Pensá en la leche", "texto": "Si la cría toma leche, es mamífero."},
"ojo": ["La ballena no es un pez.", "El murciélago vuela, pero es mamífero."],
"resumen": [{"titulo": "Mamíferos", "texto": "Con pelos."}, {"titulo": "Crías", "texto": "Toman leche."}, {"titulo": "Nos incluye", "texto": "¡Somos mamíferos!"}],
"glosario": [{"palabra": "Mamar", "significado": "Tomar leche de la mamá."}, {"palabra": "Cría", "significado": "El hijo de un animal."}],
"carpeta": ["¿Qué toma el ternero de la tarjeta 1?", "La ballena de la tarjeta 2, ¿es mamífero o pez?", "Leo dice que la ballena es un pez. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("LECHE") + low("LA LECHE"), low("MAMÍFERO") + low("MAMIFERO") + low("ES MAMÍFERO") + low("ES MAMIFERO"), NO],
"soluciones": {"incompleto": "LECHE.", "solo": "Tu lista.", "carpeta": ["Leche.", "Mamífero.", "No: es mamífero."]},
}

N3 = {**ESTILO,
"objetivo": "Vas a conocer animales en peligro y cómo cuidarlos.",
"vas_a_ver": ["Animales en peligro", "Por qué hay pocos", "Cómo ayudar"],
"secciones": [
 S(1, "En peligro", [
  D("Animal en peligro", "Un animal del que quedan muy pocos."),
  {**P("El <b>yaguareté</b> vive en la selva. ¡Quedan muy pocos!"), "neutro": {"texto": "El <b>jaguar</b> vive en la selva. ¡Quedan muy pocos!"}},
  {**P("El <b>huemul</b> y el <b>oso hormiguero</b> también están en peligro."), "neutro": {"texto": "El <b>cóndor</b> y el <b>oso hormiguero</b> también están en peligro."}},
  P("Talan sus bosques, queman sus campos y los cazan."),
  IMG("¿Por qué quedan pocos?", "Lo causan las personas.", FG.nombres(["TALAR", "QUEMAR", "CAZAR"], cols=3)),
 ]),
 S(1, "Cómo ayudar", [
  D("Parque nacional", "Lugar cuidado donde no se caza ni se tala."),
  P("No compramos animales <b>silvestres</b>: no son mascotas."),
  P("No tiramos basura ni prendemos fuego en el campo."),
  IMG("Para ayudar", "Todos podemos.", FG.tiras(["PARQUES NACIONALES", "NO CAZAR", "NO TIRAR BASURA"], numeros=False, cols=1)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Qué les pasa?", "Pensá en cada una.", FG.tiras(["1. ANIMAL DE LA SELVA: TALAN LOS ÁRBOLES", "2. PÁJARO DEL MONTE: LO ENCIERRAN EN JAULAS"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "Un animal en peligro", "planteo": "¿Por qué quedan pocos?", "pasos": ["Talan la selva.", "Pierde su casa.", "Quedan pocos."], "neutro": {"titulo": "El jaguar"}},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Un lugar donde no se caza ni se tala es un parque…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu afiche", "planteo": "Dibujá un animal en peligro y escribí cómo cuidarlo."},
"tip": {"titulo": "Cuidá su casa", "texto": "Si cuidamos su lugar, vuelven a ser más."},
"ojo": ["Los animales silvestres no son mascotas.", "El peligro casi siempre lo causan las personas."],
"resumen": [{"titulo": "En peligro", "texto": "Quedan pocos."}, {"titulo": "Por qué", "texto": "Talar, quemar, cazar."}, {"titulo": "Ayudar", "texto": "Parques y cuidado."}],
"glosario": [{"palabra": "Silvestre", "significado": "Animal que vive libre en la naturaleza."}, {"palabra": "Talar", "significado": "Cortar los árboles."}],
"carpeta": ["¿Qué le pasa al animal de la tarjeta 1?", "¿Qué le pasa al pájaro de la tarjeta 2?", "Leo dice que un pájaro silvestre es una buena mascota. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("TALAN LA SELVA") + low("TALAN SU SELVA") + low("PIERDE SU CASA") + low("TALAN") + low("CORTAN LOS ÁRBOLES") + low("CORTAN LOS ARBOLES"), low("LO ENCIERRAN EN JAULAS") + low("LO ENCIERRAN") + low("LO ATRAPAN") + low("JAULAS") + low("LO VENDEN"), NO],
"soluciones": {"incompleto": "NACIONAL.", "solo": "Tu afiche.", "carpeta": ["Talan la selva.", "Lo encierran en jaulas.", "No: es silvestre."]},
}

N4 = {**ESTILO,
"objetivo": "Vas a comparar aves y mamíferos.",
"vas_a_ver": ["El cuadro", "Las diferencias", "Las trampas"],
"secciones": [
 S(1, "Comparo", [
  P("Aves: <b>plumas</b>, pico y crías que nacen de un huevo."),
  P("Mamíferos: <b>pelos</b>, dientes y crías que toman leche."),
  P("Los dos respiran con pulmones y son vertebrados."),
  IMG("Aves y mamíferos", "Distintos y parecidos.", FG.nombres(["PLUMAS", "PELOS"], cols=2)),
 ]),
 S(1, "Las trampas", [
  P("El murciélago vuela, pero tiene pelos: es <b>mamífero</b>."),
  P("El pingüino nada, pero tiene plumas: es <b>ave</b>."),
  P("No miramos cómo se mueve: miramos su <b>cuerpo</b> y sus crías."),
  IMG("¡Cuidado!", "Engañan.", FG.tiras(["MURCIÉLAGO: MAMÍFERO", "PINGÜINO: AVE", "DELFÍN: MAMÍFERO"], numeros=False, cols=1)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Ave o mamífero?", "Pensá en cada uno.", FG.tiras(["1. EL MURCIÉLAGO", "2. EL PINGÜINO"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "El delfín", "planteo": "¿Qué es?", "pasos": ["Nada como un pez.", "Pero respira aire y toma leche.", "Es mamífero."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Las aves tienen plumas; los mamíferos tienen…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu cuadro", "planteo": "Armá un cuadro con un ave y un mamífero."},
"tip": {"titulo": "No te dejes engañar", "texto": "Mirá el cuerpo, no cómo se mueve."},
"ojo": ["Volar no hace a un animal ave.", "Nadar no hace a un animal pez."],
"resumen": [{"titulo": "Aves", "texto": "Plumas y huevos."}, {"titulo": "Mamíferos", "texto": "Pelos y leche."}, {"titulo": "Los dos", "texto": "Vertebrados."}],
"glosario": [{"palabra": "Trampa", "significado": "Algo que nos puede confundir."}, {"palabra": "Delfín", "significado": "Mamífero que vive en el mar."}],
"carpeta": ["El murciélago de la tarjeta 1, ¿es ave o mamífero?", "El pingüino de la tarjeta 2, ¿es ave o mamífero?", "Leo dice que todo animal que vuela es un ave. ¿Tiene razón?"],
"carpeta_nivel": ["analizar", "analizar", "error"],
"respuestas_carpeta": [low("MAMÍFERO") + low("MAMIFERO") + low("ES MAMÍFERO") + low("ES MAMIFERO"), low("AVE") + low("ES UN AVE") + low("UN AVE") + low("ES AVE"), NO],
"soluciones": {"incompleto": "PELOS.", "solo": "Tu cuadro.", "carpeta": ["Mamífero.", "Ave.", "No: el murciélago vuela y es mamífero."]},
}

ACT = {
"1": [MC("LAS AVES COMEN CON SU…", ["PICO", "DIENTES"], "PICO", "NO TIENEN DIENTES.", n="aplicar"), TF("TODAS LAS AVES VUELAN.", "FALSO", "EL PINGÜINO NO VUELA.", n="error")],
"2": [MC("LAS CRÍAS DE LOS MAMÍFEROS TOMAN…", ["LECHE", "NÉCTAR"], "LECHE", "DE SU MAMÁ.", n="aplicar"), TF("LA BALLENA ES UN PEZ.", "FALSO", "ES MAMÍFERO.", n="error")],
"3": [MC("¿QUÉ AYUDA A LOS ANIMALES EN PELIGRO?", ["UN PARQUE NACIONAL", "TALAR LA SELVA"], "UN PARQUE NACIONAL", "ALLÍ ESTÁN CUIDADOS.", n="aplicar", neutro={"p": "¿QUÉ AYUDA A LOS ANIMALES EN PELIGRO DE TU PAÍS?"}), TF("UN PÁJARO SILVESTRE ES UNA BUENA MASCOTA.", "FALSO", "VIVE LIBRE.", n="error")],
"4": [MC("EL MURCIÉLAGO ES…", ["MAMÍFERO", "AVE"], "MAMÍFERO", "TIENE PELOS.", n="aplicar"), TF("TODO ANIMAL QUE VUELA ES UN AVE.", "FALSO", "EL MURCIÉLAGO ES MAMÍFERO.", n="error")],
"5": [MC("RELÁMPAGO. TIENE PLUMAS Y PICO…", ["AVE", "MAMÍFERO"], "AVE", "COMO LA PALOMA.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. SUS CRÍAS TOMAN LECHE…", ["MAMÍFERO", "AVE"], "MAMÍFERO", "COMO LA VACA.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. LA CRÍA DE LA VACA ES EL…", ["TERNERO", "POTRILLO"], "TERNERO", "TOMA LECHE.", tiempo=30, n="aplicar"),
      MC("RELÁMPAGO. EL PINGÜINO ES…", ["AVE", "PEZ"], "AVE", "TIENE PLUMAS.", tiempo=30, n="aplicar")],
}
EXAMEN = [
 [1, MC("¿QUÉ TIENEN LAS AVES?", ["PLUMAS Y PICO", "PELOS Y DIENTES"], "PLUMAS Y PICO", "Y DOS PATAS.", n="recordar")],
 [2, MC("¿POR QUÉ SE LLAMAN MAMÍFEROS?", ["SUS CRÍAS MAMAN LECHE", "TIENEN PLUMAS"], "SUS CRÍAS MAMAN LECHE", "DE SU MAMÁ.", n="recordar")],
 [3, MC("¿QUÉ ES UN ANIMAL EN PELIGRO?", ["UNO DEL QUE QUEDAN POCOS", "UNO MUY PELIGROSO"], "UNO DEL QUE QUEDAN POCOS", "HAY QUE CUIDARLO.", n="recordar", neutro={"p": "¿QUÉ QUIERE DECIR QUE UN ANIMAL ESTÁ EN PELIGRO?"})],
 [4, MC("EL DELFÍN ES…", ["MAMÍFERO", "PEZ"], "MAMÍFERO", "RESPIRA AIRE Y TOMA LECHE.", n="recordar")],
]
M = {"subject_id": "6d524570-8953-4105-9fc4-f937d67f13b3", "tema": 4, "estilo": "primeros",
     "practica": "Práctica general: aves y mamíferos", "examen_titulo": "Nivel jefe: aves y mamíferos",
     "niveles": {"1": N1, "2": N2, "3": N3, "4": N4}, "act": ACT, "examen": EXAMEN}
json.dump(M, open(os.path.join(AQUI, "mision-4.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
