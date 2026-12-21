# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 (Nivel Medio, 3.º año) · Misión 9 · Huesos y músculos. Genera mision-9.json.
Regla de primeros años. Metáfora del año: Nina, investigadora con su cuaderno de campo.
Niveles: 1 el esqueleto · 2 articulaciones · 3 los músculos · 4 cuidamos la postura."""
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
"objetivo": "Vas a conocer los huesos de tu cuerpo.",
"vas_a_ver": ["El esqueleto", "Algunos huesos", "Para qué sirve"],
"secciones": [
 S(1, "El esqueleto", [
  D("Esqueleto", "Todos los huesos del cuerpo juntos."),
  P("Los huesos son <b>duros</b> y fuertes."),
  P("El <b>cráneo</b> está en la cabeza."),
  P("Las <b>costillas</b> están en el pecho."),
  IMG("Algunos huesos", "Cada uno en su lugar.", FG.nombres(["CRÁNEO", "COSTILLAS", "COLUMNA"], cols=3)),
 ]),
 S(1, "Para qué sirve", [
  P("El esqueleto nos <b>sostiene</b>."),
  P("<b>Protege</b> el cerebro y el corazón."),
  P("Nos ayuda a <b>movernos</b>."),
  IMG("Tres trabajos", "Del esqueleto.", FG.tiras(["SOSTENER", "PROTEGER", "MOVERNOS"], numeros=True, cols=1)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Qué hueso es?", "Pensá en cada una.", FG.tiras(["1. PROTEGE EL CEREBRO", "2. NOS SOSTIENE DERECHOS"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "Las costillas", "planteo": "¿Qué hacen?", "pasos": ["Están en el pecho.", "Rodean el corazón.", "Lo protegen."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Todos los huesos juntos forman el…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu dibujo", "planteo": "Dibujá tres huesos y escribí dónde están."},
"tip": {"titulo": "Tocá tus huesos", "texto": "Tocá tu cabeza y tu pecho: ahí hay huesos."},
"ojo": ["Los huesos están adentro del cuerpo.", "El cráneo cuida el cerebro."],
"resumen": [{"titulo": "Esqueleto", "texto": "Todos los huesos."}, {"titulo": "Proteger", "texto": "Cerebro y corazón."}, {"titulo": "Sostener", "texto": "Estar parados."}],
"glosario": [{"palabra": "Cráneo", "significado": "Hueso de la cabeza."}, {"palabra": "Columna", "significado": "Huesos de la espalda."}],
"carpeta": ["¿Qué hueso protege el cerebro?", "¿Qué hueso nos sostiene derechos?", "Leo dice que los huesos solo sirven para movernos. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("CRÁNEO") + low("CRANEO") + low("EL CRÁNEO") + low("EL CRANEO"), low("COLUMNA") + low("LA COLUMNA"), NO],
"soluciones": {"incompleto": "ESQUELETO.", "solo": "Tu dibujo.", "carpeta": ["El cráneo.", "La columna.", "No: también sostienen y protegen."]},
}

N2 = {**ESTILO,
"objetivo": "Vas a descubrir dónde se doblan los huesos.",
"vas_a_ver": ["Articulaciones", "Dónde están", "Cómo se mueven"],
"secciones": [
 S(1, "Articulaciones", [
  D("Articulación", "Lugar donde se unen dos huesos."),
  P("Gracias a ellas podemos <b>doblarnos</b>."),
  P("El codo, la rodilla y el hombro son articulaciones."),
  IMG("Algunas articulaciones", "En brazos y piernas.", FG.nombres(["CODO", "RODILLA", "HOMBRO"], cols=3)),
 ]),
 S(1, "Cómo se mueven", [
  P("El <b>hombro</b> gira para todos lados."),
  P("El <b>codo</b> se dobla como una puerta."),
  P("Los huesos del <b>cráneo</b> no se mueven."),
  IMG("Tres formas", "De moverse.", FG.tiras(["GIRA: HOMBRO", "SE DOBLA: CODO", "NO SE MUEVE: CRÁNEO"], numeros=False, cols=1)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Qué articulación?", "Pensá en cada una.", FG.tiras(["1. PATEAR UNA PELOTA", "2. DOBLAR EL BRAZO"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La rodilla", "planteo": "¿Qué hace?", "pasos": ["Une dos huesos de la pierna.", "Se dobla como una puerta.", "Nos deja patear."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Donde se unen dos huesos hay una…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Probalo", "planteo": "Doblá tu brazo y escribí qué articulación usaste."},
"tip": {"titulo": "Probá moverte", "texto": "Donde algo se dobla, hay una articulación."},
"ojo": ["No todas se mueven igual.", "Las del cráneo no se mueven."],
"resumen": [{"titulo": "Articulación", "texto": "Unión de dos huesos."}, {"titulo": "Moverse", "texto": "Giran o se doblan."}, {"titulo": "Cráneo", "texto": "No se mueve."}],
"glosario": [{"palabra": "Doblar", "significado": "Hacer que algo se curve."}, {"palabra": "Girar", "significado": "Dar vueltas."}],
"carpeta": ["Para patear una pelota, ¿qué articulación usás?", "Para doblar el brazo, ¿qué articulación usás?", "Leo dice que todas las articulaciones se mueven igual. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("RODILLA") + low("LA RODILLA"), low("CODO") + low("EL CODO"), NO],
"soluciones": {"incompleto": "ARTICULACIÓN.", "solo": "Tu respuesta.", "carpeta": ["La rodilla.", "El codo.", "No: unas giran y otras se doblan."]},
}

N3 = {**ESTILO,
"objetivo": "Vas a descubrir cómo se mueve el cuerpo.",
"vas_a_ver": ["Los músculos", "Tiran de los huesos", "Músculos que trabajan solos"],
"secciones": [
 S(1, "Los músculos", [
  D("Músculos", "Partes blandas que mueven el cuerpo."),
  P("Están pegados a los <b>huesos</b>."),
  P("Se acortan y <b>tiran</b> del hueso."),
  P("Así doblamos el brazo."),
  IMG("Brazo que se dobla", "El músculo tira.", FG.tiras(["EL MÚSCULO SE ACORTA", "TIRA DEL HUESO", "EL BRAZO SE DOBLA"], numeros=True, cols=1)),
 ]),
 S(1, "Músculos que trabajan solos", [
  P("A muchos músculos los <b>mandamos</b> nosotros."),
  P("Otros trabajan <b>solos</b>."),
  P("El <b>corazón</b> es un músculo que nunca para."),
  IMG("Dos tipos", "Para pensar.", FG.nombres(["PIERNAS: LOS MANDO", "CORAZÓN: SOLO"], cols=2)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Qué pasa?", "Pensá en cada una.", FG.tiras(["1. ¿QUIÉN MUEVE LOS HUESOS?", "2. ¿EL CORAZÓN LO MANDÁS VOS?"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "Sonreír", "planteo": "¿Qué músculos trabajan?", "pasos": ["Los de la cara.", "Tiran de la boca.", "¡Sonrisa!"]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Los músculos tiran de los…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu lista", "planteo": "Escribí dos movimientos y qué músculos usás."},
"tip": {"titulo": "Tocá tu brazo", "texto": "Doblá el brazo: el músculo se pone duro."},
"ojo": ["Los huesos no se mueven solos.", "El corazón también es un músculo."],
"resumen": [{"titulo": "Músculos", "texto": "Mueven el cuerpo."}, {"titulo": "Tiran", "texto": "De los huesos."}, {"titulo": "Corazón", "texto": "Trabaja solo."}],
"glosario": [{"palabra": "Acortarse", "significado": "Ponerse más corto."}, {"palabra": "Latir", "significado": "Moverse el corazón."}],
"carpeta": ["¿Quién mueve los huesos?", "El corazón, ¿lo mandás vos o trabaja solo?", "Leo dice que los huesos se mueven solos. ¿Tiene razón?"],
"carpeta_nivel": ["recordar", "aplicar", "error"],
"respuestas_carpeta": [low("MÚSCULOS") + low("MUSCULOS") + low("LOS MÚSCULOS") + low("LOS MUSCULOS"), low("SOLO") + low("TRABAJA SOLO"), NO],
"soluciones": {"incompleto": "HUESOS.", "solo": "Tu lista.", "carpeta": ["Los músculos.", "Trabaja solo.", "No: los mueven los músculos."]},
}

N4 = {**ESTILO,
"objetivo": "Vas a aprender a cuidar tus huesos y músculos.",
"vas_a_ver": ["La postura", "La mochila", "Hábitos que cuidan"],
"secciones": [
 S(1, "La postura", [
  D("Postura", "Forma en que ponemos el cuerpo."),
  P("Sentate con la espalda <b>derecha</b>."),
  P("Usá la mochila con las <b>dos</b> tiras."),
  P("Para levantar algo, doblá las <b>rodillas</b>."),
  IMG("Buena postura", "Para cuidar la espalda.", FG.tiras(["ESPALDA DERECHA", "DOS TIRAS", "DOBLAR RODILLAS"], numeros=False, cols=1)),
 ]),
 S(1, "Hábitos que cuidan", [
  P("Tomar <b>leche</b> fortalece los huesos."),
  P("<b>Moverse</b> fortalece los músculos."),
  P("<b>Dormir</b> bien ayuda a crecer."),
  IMG("Para cuidarlos", "Todos los días.", FG.nombres(["LECHE", "JUGAR", "DORMIR"], cols=3)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Cómo lo hago?", "Pensá en cada una.", FG.tiras(["1. ¿CÓMO LLEVO LA MOCHILA?", "2. ¿QUÉ DOBLO PARA LEVANTAR UNA CAJA?"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "En la silla", "planteo": "¿Cómo me siento?", "pasos": ["Espalda derecha.", "Pies en el piso.", "Así cuido la columna."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "La mochila se lleva con las dos…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu hábito", "planteo": "Escribí algo que hacés para cuidar tus huesos."},
"tip": {"titulo": "Mirate al espejo", "texto": "Fijate si tu espalda está derecha."},
"ojo": ["Una mochila muy pesada daña la espalda.", "Estar quieto todo el día no ayuda."],
"resumen": [{"titulo": "Postura", "texto": "Espalda derecha."}, {"titulo": "Mochila", "texto": "Dos tiras."}, {"titulo": "Hábitos", "texto": "Moverse, comer y dormir."}],
"glosario": [{"palabra": "Encorvado", "significado": "Con la espalda doblada."}, {"palabra": "Hábito", "significado": "Algo que hacemos seguido."}],
"carpeta": ["¿Cómo se lleva la mochila?", "Para levantar una caja, ¿qué doblamos?", "Leo dice que sentarse encorvado no hace nada. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("CON LAS DOS TIRAS") + low("DOS TIRAS") + low("CON DOS TIRAS"), low("RODILLAS") + low("LAS RODILLAS"), NO],
"soluciones": {"incompleto": "TIRAS.", "solo": "Tu hábito.", "carpeta": ["Con las dos tiras.", "Las rodillas.", "No: daña la espalda."]},
}

ACT = {
"1": [MC("EL CRÁNEO PROTEGE…", ["EL CEREBRO", "EL CORAZÓN"], "EL CEREBRO", "ESTÁ EN LA CABEZA.", n="aplicar"), TF("LOS HUESOS SOLO SIRVEN PARA MOVERNOS.", "FALSO", "TAMBIÉN SOSTIENEN Y PROTEGEN.", n="error")],
"2": [MC("PARA PATEAR USAMOS…", ["LA RODILLA", "EL CODO"], "LA RODILLA", "ESTÁ EN LA PIERNA.", n="aplicar"), TF("TODAS LAS ARTICULACIONES SE MUEVEN IGUAL.", "FALSO", "UNAS GIRAN Y OTRAS SE DOBLAN.", n="error")],
"3": [MC("LOS MÚSCULOS MUEVEN EL CUERPO…", ["TIRANDO DE LOS HUESOS", "EMPUJANDO LA PIEL"], "TIRANDO DE LOS HUESOS", "SE ACORTAN Y TIRAN.", n="recordar"), TF("LOS HUESOS SE MUEVEN SOLOS.", "FALSO", "LOS MUEVEN LOS MÚSCULOS.", n="error")],
"4": [MC("LA MOCHILA SE LLEVA…", ["CON LAS DOS TIRAS", "EN UN HOMBRO"], "CON LAS DOS TIRAS", "ASÍ EL PESO SE REPARTE.", n="aplicar"), TF("SENTARSE ENCORVADO NO HACE NADA.", "FALSO", "DAÑA LA ESPALDA.", n="error")],
"5": [MC("RELÁMPAGO. TODOS LOS HUESOS JUNTOS SON…", ["EL ESQUELETO", "LOS MÚSCULOS"], "EL ESQUELETO", "SOSTIENE Y PROTEGE.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. EL CODO ES UNA…", ["ARTICULACIÓN", "COSTILLA"], "ARTICULACIÓN", "UNE DOS HUESOS.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. EL CORAZÓN ES UN…", ["MÚSCULO", "HUESO"], "MÚSCULO", "TRABAJA SOLO.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. PARA LEVANTAR UNA CAJA, DOBLO…", ["LAS RODILLAS", "LA ESPALDA"], "LAS RODILLAS", "ASÍ CUIDO LA ESPALDA.", tiempo=30, n="aplicar")],
}
EXAMEN = [
 [1, MC("¿QUÉ ES EL ESQUELETO?", ["TODOS LOS HUESOS JUNTOS", "UN MÚSCULO"], "TODOS LOS HUESOS JUNTOS", "NOS SOSTIENE.", n="recordar")],
 [2, MC("¿QUÉ ES UNA ARTICULACIÓN?", ["DONDE SE UNEN DOS HUESOS", "UN HUESO LARGO"], "DONDE SE UNEN DOS HUESOS", "COMO EL CODO.", n="recordar")],
 [3, MC("¿QUIÉN MUEVE LOS HUESOS?", ["LOS MÚSCULOS", "LA PIEL"], "LOS MÚSCULOS", "TIRAN DE ELLOS.", n="recordar")],
 [4, MC("¿QUÉ CUIDA LOS HUESOS?", ["TOMAR LECHE", "ESTAR QUIETO"], "TOMAR LECHE", "LOS LÁCTEOS FORTALECEN.", n="recordar")],
]
M = {"subject_id": "6d524570-8953-4105-9fc4-f937d67f13b3", "tema": 9, "estilo": "primeros",
     "practica": "Práctica general: huesos y músculos", "examen_titulo": "Nivel jefe: huesos y músculos",
     "niveles": {"1": N1, "2": N2, "3": N3, "4": N4}, "act": ACT, "examen": EXAMEN}
json.dump(M, open(os.path.join(AQUI, "mision-9.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
