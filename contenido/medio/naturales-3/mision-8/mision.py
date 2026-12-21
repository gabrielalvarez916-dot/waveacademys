# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 (Nivel Medio, 3.º año) · Misión 8 · Alimentos y salud. Genera mision-8.json.
Regla de primeros años. Metáfora del año: Nina, investigadora con su cuaderno de campo.
Niveles: 1 de dónde vienen los alimentos · 2 grupos de alimentos · 3 un plato saludable · 4 leemos etiquetas."""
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
"objetivo": "Vas a descubrir de dónde vienen los alimentos.",
"vas_a_ver": ["Origen vegetal", "Origen animal", "Origen mineral"],
"secciones": [
 S(1, "¿De dónde vienen?", [
  D("Origen vegetal", "Alimentos que vienen de las plantas."),
  D("Origen animal", "Alimentos que vienen de los animales."),
  D("Origen mineral", "Alimentos que no vienen de seres vivos."),
  IMG("Tres orígenes", "Un ejemplo de cada uno.", FG.nombres(["MANZANA", "LECHE", "SAL"], cols=3)),
 ]),
 S(1, "Del campo a la mesa", [
  P("El <b>trigo</b> crece en el campo."),
  P("En el molino se hace <b>harina</b>."),
  P("En la panadería se hornea el <b>pan</b>."),
  IMG("El viaje del pan", "Paso a paso.", FG.tiras(["TRIGO", "HARINA", "PAN"], numeros=True, cols=1)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿De dónde viene?", "Pensá en cada una.", FG.tiras(["1. LA LECHE", "2. LA MANZANA"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "El huevo", "planteo": "¿De dónde viene?", "pasos": ["Lo pone la gallina.", "La gallina es un animal.", "Es de origen animal."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "La zanahoria viene de una planta. Es de origen…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu lista", "planteo": "Escribí un alimento de cada origen."},
"tip": {"titulo": "Preguntá", "texto": "¿Viene de una planta, de un animal o de ninguno?"},
"ojo": ["El agua y la sal son de origen mineral.", "La miel viene de las abejas."],
"resumen": [{"titulo": "Vegetal", "texto": "De las plantas."}, {"titulo": "Animal", "texto": "De los animales."}, {"titulo": "Mineral", "texto": "Agua y sal."}],
"glosario": [{"palabra": "Origen", "significado": "Lugar de donde viene algo."}, {"palabra": "Molino", "significado": "Lugar donde se muele el trigo."}],
"carpeta": ["La leche, ¿de qué origen es?", "La manzana, ¿de qué origen es?", "Leo dice que todos los alimentos vienen de las plantas. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("ANIMAL") + low("ORIGEN ANIMAL") + low("DE ORIGEN ANIMAL"), low("VEGETAL") + low("ORIGEN VEGETAL") + low("DE ORIGEN VEGETAL"), NO],
"soluciones": {"incompleto": "VEGETAL.", "solo": "Tu lista.", "carpeta": ["Animal.", "Vegetal.", "No: la leche viene de la vaca."]},
}

N2 = {**ESTILO,
"objetivo": "Vas a ordenar los alimentos en grupos.",
"vas_a_ver": ["Cinco grupos", "Para qué sirve cada uno", "Comer variado"],
"secciones": [
 S(1, "Los grupos", [
  D("Grupos de alimentos", "Alimentos parecidos que van juntos."),
  P("Frutas y verduras. Cereales y legumbres."),
  P("Lácteos. Carnes y huevos."),
  P("Y <b>dulces y grasas</b>: solo un poco."),
  IMG("Cinco grupos", "Un ejemplo de cada uno.", FG.nombres(["BANANA", "ARROZ", "QUESO", "POLLO", "CARAMELO"], cols=3)),
 ]),
 S(1, "Para qué sirven", [
  P("Las frutas y verduras nos cuidan de <b>enfermarnos</b>."),
  P("Los cereales nos dan <b>energía</b>."),
  P("Los lácteos fortalecen los <b>huesos</b>."),
  P("Las carnes y huevos nos ayudan a <b>crecer</b>."),
  IMG("Cada grupo ayuda", "Por eso comemos variado.", FG.tiras(["FRUTAS: SALUD", "CEREALES: ENERGÍA", "LÁCTEOS: HUESOS"], numeros=False, cols=1)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Qué grupo es?", "Pensá en cada una.", FG.tiras(["1. EL QUESO", "2. EL ARROZ"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La leche", "planteo": "¿En qué grupo va?", "pasos": ["Viene de la vaca.", "Es como el yogur y el queso.", "Va en los lácteos."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Los cereales nos dan…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu lista", "planteo": "Escribí un alimento de cada grupo."},
"tip": {"titulo": "Comer variado", "texto": "Un poco de cada grupo, todos los días."},
"ojo": ["Los dulces no son para todos los días.", "Cada grupo ayuda de una forma distinta."],
"resumen": [{"titulo": "Grupos", "texto": "Alimentos parecidos."}, {"titulo": "Cinco", "texto": "Grupos distintos."}, {"titulo": "Variado", "texto": "Un poco de cada uno."}],
"glosario": [{"palabra": "Lácteos", "significado": "Leche, yogur y queso."}, {"palabra": "Legumbres", "significado": "Lentejas, porotos y garbanzos."}],
"carpeta": ["El queso, ¿en qué grupo va?", "El arroz, ¿en qué grupo va?", "Leo dice que los dulces son para todos los días. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("LÁCTEOS") + low("LACTEOS") + low("EN LÁCTEOS") + low("EN LACTEOS"), low("CEREALES") + low("CEREALES Y LEGUMBRES") + low("EN CEREALES"), NO],
"soluciones": {"incompleto": "ENERGÍA.", "solo": "Tu lista.", "carpeta": ["Lácteos.", "Cereales.", "No: de vez en cuando."]},
}

N3 = {**ESTILO,
"objetivo": "Vas a armar un plato saludable.",
"vas_a_ver": ["El plato", "Todos los días", "De vez en cuando"],
"secciones": [
 S(1, "Un plato saludable", [
  P("La <b>mitad</b> del plato: verduras y frutas."),
  P("Un <b>cuarto</b>: cereales o legumbres."),
  P("El otro <b>cuarto</b>: carne, pescado o huevo."),
  P("Para tomar: <b>agua</b>."),
  IMG("El plato de Nina", "Partes del plato.", FG.tiras(["MITAD: VERDURAS", "UN CUARTO: ARROZ", "UN CUARTO: POLLO"], numeros=False, cols=1)),
 ]),
 S(1, "¿Cuándo?", [
  D("Todos los días", "Frutas, verduras, leche, pan y agua."),
  D("De vez en cuando", "Golosinas, gaseosa, torta y papas fritas."),
  P("Tienen mucha <b>azúcar</b>, grasa o sal."),
  IMG("Dos grupos", "Para pensar.", FG.nombres(["FRUTA", "AGUA", "GASEOSA", "TORTA"], cols=2)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("El plato", "Pensá en cada una.", FG.tiras(["1. ¿QUÉ VA EN LA MITAD?", "2. ¿QUÉ TOMAMOS?"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La cena", "planteo": "¿Cómo la armo?", "pasos": ["Mitad: zapallo.", "Un cuarto: fideos.", "Un cuarto: huevo."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "La mitad del plato es de verduras y…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu plato", "planteo": "Dibujá tu plato saludable y ponele nombres."},
"tip": {"titulo": "Mirá los colores", "texto": "Un plato con muchos colores es más variado."},
"ojo": ["La torta es de vez en cuando.", "El agua es la mejor bebida."],
"resumen": [{"titulo": "Mitad", "texto": "Verduras y frutas."}, {"titulo": "Cuartos", "texto": "Cereales y carne."}, {"titulo": "Agua", "texto": "Para tomar."}],
"glosario": [{"palabra": "Saludable", "significado": "Que hace bien al cuerpo."}, {"palabra": "Mitad", "significado": "Una de dos partes iguales."}],
"carpeta": ["¿Qué va en la mitad del plato?", "¿Qué conviene tomar con la comida?", "Leo dice que un plato con solo fideos es saludable. ¿Tiene razón?"],
"carpeta_nivel": ["recordar", "recordar", "error"],
"respuestas_carpeta": [low("VERDURAS") + low("VERDURAS Y FRUTAS") + low("FRUTAS Y VERDURAS"), low("AGUA") + low("EL AGUA"), NO],
"soluciones": {"incompleto": "FRUTAS.", "solo": "Tu plato.", "carpeta": ["Verduras y frutas.", "Agua.", "No: le faltan verduras y carne."]},
}

N4 = {**ESTILO,
"objetivo": "Vas a leer las etiquetas de los alimentos.",
"vas_a_ver": ["Los sellos negros", "Los ingredientes", "Elegir mejor"],
"secciones": [
 S(1, "Los sellos negros", [
  D("Sello", "Octógono negro que avisa que algo tiene de más."),
  P("Exceso en azúcares: mucha <b>azúcar</b>."),
  P("Exceso en sodio: mucha <b>sal</b>."),
  P("Más sellos: comerlo <b>de vez en cuando</b>."),
  IMG("Los sellos", "Están adelante del paquete.", FG.nombres(["AZÚCARES", "GRASAS", "SODIO", "CALORÍAS"], cols=2)),
 ]),
 S(1, "Los ingredientes", [
  D("Ingredientes", "Lista de lo que tiene un alimento."),
  P("Está atrás del paquete."),
  P("El <b>primero</b> es el que más hay."),
  IMG("Jugo en caja", "Sus ingredientes.", FG.tiras(["AGUA", "AZÚCAR", "JUGO DE NARANJA"], numeros=True, cols=1)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Qué elijo?", "Pensá en cada una.", FG.tiras(["1. GALLETITAS CON 3 SELLOS O UNA MANZANA", "2. AZÚCAR, MAÍZ, SAL"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La gaseosa", "planteo": "¿Qué dice su etiqueta?", "pasos": ["Tiene sellos negros.", "Exceso en azúcares.", "Es de vez en cuando."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "El primer ingrediente es el que…", "pasos": ["…___ hay."]},
"ejemplo_solo": {"titulo": "En tu casa", "planteo": "Buscá un paquete y contá sus sellos."},
"tip": {"titulo": "Contá los sellos", "texto": "Menos sellos, mejor para todos los días."},
"ojo": ["El sodio es sal.", "El agua y la leche no tienen sellos."],
"resumen": [{"titulo": "Sellos", "texto": "Avisan qué tiene de más."}, {"titulo": "Ingredientes", "texto": "El primero es el que más hay."}, {"titulo": "Elegir", "texto": "Menos sellos."}],
"glosario": [{"palabra": "Exceso", "significado": "Demasiado, más de lo que hace bien."}, {"palabra": "Etiqueta", "significado": "Lo que está escrito en el paquete."}],
"carpeta": ["Galletitas con 3 sellos o una manzana: ¿cuál conviene más?", "Azúcar, maíz y sal: ¿qué tiene más?", "Leo dice que un producto con muchos sellos es más sano. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("MANZANA") + low("LA MANZANA"), low("AZÚCAR") + low("AZUCAR") + low("MÁS AZÚCAR") + low("MAS AZUCAR"), NO],
"soluciones": {"incompleto": "MÁS.", "solo": "Tus sellos.", "carpeta": ["La manzana.", "Azúcar.", "No: tiene cosas de más."]},
}

ACT = {
"1": [MC("LA LECHE ES DE ORIGEN…", ["ANIMAL", "VEGETAL"], "ANIMAL", "VIENE DE LA VACA.", n="aplicar"), TF("TODOS LOS ALIMENTOS VIENEN DE LAS PLANTAS.", "FALSO", "HAY DE ORIGEN ANIMAL Y MINERAL.", n="error")],
"2": [MC("EL QUESO VA EN…", ["LÁCTEOS", "CARNES Y HUEVOS"], "LÁCTEOS", "SE HACE CON LECHE.", n="aplicar"), TF("LOS DULCES SON PARA TODOS LOS DÍAS.", "FALSO", "SON DE VEZ EN CUANDO.", n="error")],
"3": [MC("LA MITAD DEL PLATO ES DE…", ["VERDURAS Y FRUTAS", "CARNE"], "VERDURAS Y FRUTAS", "LA PARTE MÁS GRANDE.", n="recordar"), TF("LA GASEOSA ES LA MEJOR BEBIDA PARA COMER.", "FALSO", "LO MEJOR ES EL AGUA.", n="error")],
"4": [MC("¿QUÉ AVISA UN SELLO NEGRO?", ["QUE TIENE ALGO DE MÁS", "QUE ES MUY SANO"], "QUE TIENE ALGO DE MÁS", "MUCHA AZÚCAR, GRASA O SAL.", n="recordar"), TF("UN PRODUCTO CON MUCHOS SELLOS ES MÁS SANO.", "FALSO", "TIENE COSAS DE MÁS.", n="error")],
"5": [MC("RELÁMPAGO. LA SAL ES DE ORIGEN…", ["MINERAL", "ANIMAL"], "MINERAL", "NO VIENE DE UN SER VIVO.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. NOS DAN ENERGÍA…", ["LOS CEREALES", "LAS GOLOSINAS"], "LOS CEREALES", "COMO EL ARROZ Y EL PAN.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. PARA TOMAR, LO MEJOR ES…", ["EL AGUA", "LA GASEOSA"], "EL AGUA", "NO TIENE AZÚCAR.", tiempo=30, n="aplicar"),
      MC("RELÁMPAGO. EL PRIMER INGREDIENTE ES EL QUE…", ["MÁS HAY", "MENOS HAY"], "MÁS HAY", "ESTÁ PRIMERO EN LA LISTA.", tiempo=30, n="aplicar")],
}
EXAMEN = [
 [1, MC("¿DE DÓNDE VIENE EL HUEVO?", ["DE UN ANIMAL", "DE UNA PLANTA"], "DE UN ANIMAL", "DE LA GALLINA.", n="recordar")],
 [2, MC("¿QUÉ NOS DAN LOS LÁCTEOS?", ["HUESOS FUERTES", "MUCHA AZÚCAR"], "HUESOS FUERTES", "Y DIENTES FUERTES.", n="recordar")],
 [3, MC("¿QUÉ VA EN LA MITAD DEL PLATO?", ["VERDURAS Y FRUTAS", "GOLOSINAS"], "VERDURAS Y FRUTAS", "LA PARTE MÁS GRANDE.", n="recordar")],
 [4, MC("¿QUÉ ES EL SODIO?", ["SAL", "AZÚCAR"], "SAL", "EXCESO EN SODIO: MUCHA SAL.", n="recordar")],
]
M = {"subject_id": "6d524570-8953-4105-9fc4-f937d67f13b3", "tema": 8, "estilo": "primeros",
     "practica": "Práctica general: alimentos y salud", "examen_titulo": "Nivel jefe: alimentos y salud",
     "niveles": {"1": N1, "2": N2, "3": N3, "4": N4}, "act": ACT, "examen": EXAMEN}
json.dump(M, open(os.path.join(AQUI, "mision-8.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
