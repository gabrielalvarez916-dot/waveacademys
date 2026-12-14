# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 (Nivel Medio, 3.º año) · Misión 6 · Plantas de mi región (VARIANTE). Genera mision-6.json.
Regla de primeros años. Metáfora del año: Nina, investigadora con su cuaderno de campo.
Niveles: 1 plantas del monte y la pampa · 2 plantas de la selva y la puna · 3 plantas que usamos · 4 árboles del barrio.
VARIANTE: los bloques "neutro" llevan lo que ven los alumnos de otros países (zonas secas, llanuras, selva y montañas altas en lugar de monte, pampa, selva misionera y puna)."""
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
"objetivo": "Vas a conocer plantas de lugares secos y de llanuras.",
"vas_a_ver": ["Plantas que ahorran agua", "Los pastos", "Dos lugares distintos"],
"secciones": [
 S(1, "El monte", [
  {**D("Monte", "Lugar seco, con poca lluvia, arbustos y cactus."), "neutro": {"titulo": "Zona seca", "texto": "Lugar con poca lluvia, arbustos y cactus."}},
  P("El <b>cactus</b> guarda agua en su tallo gordo."),
  P("Tiene <b>espinas</b> en lugar de hojas: pierde menos agua."),
  P("El <b>algarrobo</b> tiene raíces largas que buscan agua."),
  IMG("Plantas de lugares secos", "Ahorran agua.", FG.nombres(["CACTUS", "ALGARROBO", "JARILLA"], cols=3)),
 ]),
 S(1, "La pampa", [
  {**D("Pampa", "Llanura con buena tierra, lluvia y mucho pasto."), "neutro": {"titulo": "Llanura de pastos", "texto": "Lugar plano con buena tierra, lluvia y mucho pasto."}},
  P("Crecen sobre todo <b>pastos</b>: plantas finitas y bajas."),
  P("Sus raíces forman una <b>red</b> que sostiene la tierra."),
  P("Hay pocos árboles. Los pastos alimentan a las vacas."),
  IMG("En la llanura", "Pastos por todos lados.", FG.nombres(["PASTOS", "VACAS", "LLUVIA"], cols=3)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Qué sabés?", "Pensá en cada una.", FG.tiras(["1. EL TALLO GORDO DEL CACTUS", "2. LAS PLANTAS QUE MÁS CRECEN EN LA LLANURA"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "El cactus", "planteo": "¿Cómo vive con poca agua?", "pasos": ["Guarda agua en el tallo.", "Tiene espinas.", "Raíces anchas."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "El cactus guarda agua en su…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu dibujo", "planteo": "Dibujá un cactus y un pasto. Escribí dónde vive cada uno."},
"tip": {"titulo": "Pensá en el agua", "texto": "Cada planta se prepara para el agua que hay."},
"ojo": ["El cactus tiene espinas: no lo toques.", "No todas las plantas necesitan mucha agua."],
"resumen": [{"titulo": "Lugar seco", "texto": "Plantas que ahorran agua."}, {"titulo": "Llanura", "texto": "Mucho pasto."}, {"titulo": "Raíces", "texto": "Buscan agua."}],
"glosario": [{"palabra": "Arbusto", "significado": "Planta más chica que un árbol, con muchas ramas."}, {"palabra": "Llanura", "significado": "Lugar grande y plano."}],
"carpeta": ["¿Para qué le sirve al cactus el tallo gordo?", "¿Qué plantas crecen más en la llanura?", "Leo dice que todas las plantas necesitan mucha agua. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "recordar", "error"],
"respuestas_carpeta": [low("GUARDAR AGUA") + low("PARA GUARDAR AGUA") + low("GUARDA AGUA") + low("AGUA"), low("PASTOS") + low("LOS PASTOS") + low("PASTO") + low("EL PASTO"), NO],
"soluciones": {"incompleto": "TALLO.", "solo": "Tu dibujo.", "carpeta": ["Para guardar agua.", "Los pastos.", "No: el cactus vive con poca."]},
}

N2 = {**ESTILO,
"objetivo": "Vas a conocer plantas de la selva y de la montaña.",
"vas_a_ver": ["Los pisos de la selva", "Plantas que trepan", "Plantas del frío"],
"secciones": [
 S(1, "La selva", [
  {**P("En la <b>selva de Misiones</b> llueve muchísimo y hace calor."), "neutro": {"texto": "En la <b>selva</b> llueve muchísimo y hace calor."}},
  P("Los árboles altísimos buscan la <b>luz</b>."),
  P("Las <b>enredaderas</b> trepan por los troncos."),
  P("Abajo, en la sombra, crecen los <b>helechos</b>."),
  IMG("Pisos de la selva", "De arriba abajo.", FG.tiras(["ÁRBOLES ALTÍSIMOS", "ENREDADERAS", "HELECHOS"], numeros=False, cols=1)),
 ]),
 S(1, "La puna", [
  {**D("Puna", "Lugar muy alto, frío, con viento y poca agua."), "neutro": {"titulo": "Montaña alta", "texto": "Lugar muy alto, frío, con viento y poca agua."}},
  P("Las plantas crecen <b>bajitas</b> y pegadas al suelo."),
  P("Forman <b>matas</b> redondas que el viento no arranca."),
  P("Tienen hojas chiquitas, a veces con pelitos."),
  IMG("Plantas del frío", "Bajitas.", FG.nombres(["MATAS", "HOJAS CHIQUITAS", "PELITOS"], cols=3)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Qué sabés?", "Pensá en cada una.", FG.tiras(["1. LAS ENREDADERAS Y LA LUZ", "2. LAS PLANTAS DE LO ALTO DE LA MONTAÑA"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La enredadera", "planteo": "¿Cómo llega a la luz?", "pasos": ["Se enrosca en un tronco.", "Trepa hacia arriba.", "Llega al sol."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "En lo alto de la montaña, las plantas son…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu dibujo", "planteo": "Dibujá los pisos de la selva."},
"tip": {"titulo": "Pensá en la luz", "texto": "En la selva todas buscan luz."},
"ojo": ["En lo alto casi no hay árboles.", "La selva tiene plantas en todos los pisos."],
"resumen": [{"titulo": "Selva", "texto": "Mucha lluvia."}, {"titulo": "Enredaderas", "texto": "Trepan."}, {"titulo": "Montaña alta", "texto": "Plantas bajitas."}],
"glosario": [{"palabra": "Enredadera", "significado": "Planta que trepa enroscándose."}, {"palabra": "Mata", "significado": "Planta bajita y redonda."}],
"carpeta": ["¿Qué hacen las enredaderas para llegar a la luz?", "¿Cómo son las plantas de lo alto de la montaña?", "Leo dice que en lo alto de la montaña hay árboles gigantes. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("TREPAN") + low("SE ENROSCAN") + low("TREPAN POR LOS TRONCOS") + low("SUBEN"), low("BAJITAS") + low("SON BAJITAS") + low("BAJAS") + low("PEGADAS AL SUELO"), NO],
"soluciones": {"incompleto": "BAJITAS.", "solo": "Tu dibujo.", "carpeta": ["Trepan.", "Bajitas.", "No: casi no hay árboles."]},
}

N3 = {**ESTILO,
"objetivo": "Vas a descubrir cuántas cosas nos dan las plantas.",
"vas_a_ver": ["Comida", "Ropa y madera", "Remedios caseros"],
"secciones": [
 S(1, "Comida", [
  P("Del <b>trigo</b> sale la harina, y de la harina, el pan."),
  P("Comemos frutas, verduras y granos como el <b>maíz</b>."),
  P("Todo eso viene de plantas."),
  IMG("Del campo a la mesa", "Paso a paso.", FG.tiras(["TRIGO", "HARINA", "PAN"], numeros=True, cols=1)),
 ]),
 S(1, "Ropa, madera y remedios", [
  P("Del <b>algodón</b> se hace hilo, y con el hilo, ropa."),
  P("De los árboles sale la <b>madera</b> y el papel."),
  P("Con <b>manzanilla</b> o menta se hacen tés caseros."),
  IMG("Lo que nos dan", "Cuatro grupos.", FG.nombres(["COMIDA", "ROPA", "MADERA", "REMEDIOS"], cols=4)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿De qué planta?", "Pensá en cada una.", FG.tiras(["1. EL PAN", "2. LA REMERA"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La remera", "planteo": "¿De dónde viene?", "pasos": ["Del algodón.", "Se hace hilo.", "Con el hilo, la remera."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "El papel se hace con la madera de los…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu búsqueda", "planteo": "Buscá en tu casa tres cosas que vengan de plantas."},
"tip": {"titulo": "Mirá a tu alrededor", "texto": "Hay plantas escondidas en muchas cosas."},
"ojo": ["Los tés caseros los prepara un adulto.", "El papel viene de los árboles."],
"resumen": [{"titulo": "Comida", "texto": "Pan, frutas, verduras."}, {"titulo": "Ropa", "texto": "Algodón."}, {"titulo": "Madera", "texto": "Muebles y papel."}],
"glosario": [{"palabra": "Harina", "significado": "Polvo que sale de moler granos."}, {"palabra": "Algodón", "significado": "Planta con motitas blancas para hacer hilo."}],
"carpeta": ["¿De qué planta sale el pan?", "¿De qué planta sale la remera?", "Leo dice que el papel no viene de las plantas. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("TRIGO") + low("DEL TRIGO") + low("EL TRIGO"), low("ALGODÓN") + low("ALGODON") + low("DEL ALGODÓN") + low("DEL ALGODON"), NO],
"soluciones": {"incompleto": "ÁRBOLES.", "solo": "Tus tres cosas.", "carpeta": ["Del trigo.", "Del algodón.", "No: viene de los árboles."]},
}

N4 = {**ESTILO,
"objetivo": "Vas a conocer los árboles del barrio y cómo cuidarlos.",
"vas_a_ver": ["Las partes del árbol", "Lo que nos dan", "Cómo cuidarlos"],
"secciones": [
 S(1, "Las partes del árbol", [
  D("Árbol", "Planta grande con tronco de madera."),
  P("Tiene <b>raíces</b>, <b>tronco</b>, <b>ramas</b> y <b>copa</b>."),
  {**P("En las veredas hay jacarandás, tipas y palos borrachos."), "neutro": {"texto": "En las veredas hay jacarandás, pinos y otros árboles."}},
  IMG("De abajo hacia arriba", "Cuatro partes.", FG.tiras(["RAÍCES", "TRONCO", "RAMAS", "COPA"], numeros=True, cols=1)),
 ]),
 S(1, "Lo que nos dan", [
  P("Nos dan <b>sombra</b> fresquita en verano."),
  P("Limpian el <b>aire</b> y son casa de pájaros."),
  P("Los cuidamos: los regamos y no les clavamos nada."),
  IMG("Regalos del árbol", "Para todos.", FG.nombres(["SOMBRA", "AIRE LIMPIO", "CASA"], cols=3)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("El árbol", "Pensá en cada una.", FG.tiras(["1. LA PARTE QUE TOMA EL AGUA", "2. LO QUE NOS DAN EN VERANO"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "El árbol de la plaza", "planteo": "¿Qué nos da?", "pasos": ["Sombra.", "Aire limpio.", "Casa para los pájaros."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "La parte del árbol que lo sostiene es el…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu árbol", "planteo": "Elegí un árbol de tu barrio. Dibujalo con sus partes."},
"tip": {"titulo": "Mirá para arriba", "texto": "La copa es la parte de las hojas."},
"ojo": ["No clavamos clavos en los árboles.", "No arrancamos sus ramas."],
"resumen": [{"titulo": "Partes", "texto": "Raíz, tronco, ramas, copa."}, {"titulo": "Regalos", "texto": "Sombra y aire limpio."}, {"titulo": "Cuidado", "texto": "Regar y no lastimar."}],
"glosario": [{"palabra": "Copa", "significado": "Parte de arriba del árbol, con hojas."}, {"palabra": "Vereda", "significado": "Camino al costado de la calle."}],
"carpeta": ["¿Qué parte del árbol toma el agua?", "¿Qué nos dan los árboles en verano?", "Leo dice que clavarle clavos a un árbol no le hace nada. ¿Tiene razón?"],
"carpeta_nivel": ["recordar", "aplicar", "error"],
"respuestas_carpeta": [low("RAÍCES") + low("RAICES") + low("LAS RAÍCES") + low("LAS RAICES") + low("RAÍZ") + low("RAIZ"), low("SOMBRA") + low("LA SOMBRA"), NO],
"soluciones": {"incompleto": "TRONCO.", "solo": "Tu árbol.", "carpeta": ["Las raíces.", "Sombra.", "No: lo lastima."]},
}

ACT = {
"1": [MC("EL CACTUS GUARDA AGUA EN SU…", ["TALLO", "FLOR"], "TALLO", "ES GORDO.", n="aplicar"), TF("TODAS LAS PLANTAS NECESITAN MUCHA AGUA.", "FALSO", "EL CACTUS VIVE CON POCA.", n="error")],
"2": [MC("EN LA SELVA, LAS ENREDADERAS…", ["TREPAN", "SE QUEDAN EN EL SUELO"], "TREPAN", "BUSCAN LA LUZ.", n="aplicar"), TF("EN LO ALTO DE LA MONTAÑA HAY ÁRBOLES GIGANTES.", "FALSO", "LAS PLANTAS SON BAJITAS.", n="error")],
"3": [MC("EL PAN SALE DEL…", ["TRIGO", "ALGODÓN"], "TRIGO", "DE LA HARINA.", n="aplicar"), TF("EL PAPEL NO VIENE DE LAS PLANTAS.", "FALSO", "VIENE DE LOS ÁRBOLES.", n="error")],
"4": [MC("LA PARTE DEL ÁRBOL QUE TOMA EL AGUA ES…", ["LA RAÍZ", "LA COPA"], "LA RAÍZ", "ESTÁ BAJO TIERRA.", n="aplicar"), TF("CLAVARLE CLAVOS A UN ÁRBOL NO LE HACE NADA.", "FALSO", "LO LASTIMA.", n="error")],
"5": [MC("RELÁMPAGO. EN LA PAMPA CRECEN SOBRE TODO…", ["PASTOS", "CACTUS"], "PASTOS", "ES UNA LLANURA.", tiempo=30, n="recordar", neutro={"p": "RELÁMPAGO. EN LAS LLANURAS DE PASTOS CRECEN SOBRE TODO…"}),
      MC("RELÁMPAGO. ABAJO, EN LA SOMBRA DE LA SELVA, CRECEN…", ["HELECHOS", "CACTUS"], "HELECHOS", "LES GUSTA LA HUMEDAD.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. LA REMERA SALE DEL…", ["ALGODÓN", "TRIGO"], "ALGODÓN", "SE HACE HILO.", tiempo=30, n="aplicar"),
      MC("RELÁMPAGO. LOS ÁRBOLES NOS DAN…", ["SOMBRA", "BASURA"], "SOMBRA", "Y AIRE LIMPIO.", tiempo=30, n="aplicar")],
}
EXAMEN = [
 [1, MC("¿POR QUÉ EL CACTUS TIENE ESPINAS?", ["PARA PERDER MENOS AGUA", "PARA TENER FLORES"], "PARA PERDER MENOS AGUA", "EN LUGAR DE HOJAS.", n="recordar")],
 [2, MC("¿CÓMO SON LAS PLANTAS DE LA PUNA?", ["BAJITAS", "ALTÍSIMAS"], "BAJITAS", "POR EL FRÍO Y EL VIENTO.", n="recordar", neutro={"p": "¿CÓMO SON LAS PLANTAS DE LAS MONTAÑAS MUY ALTAS?"})],
 [3, MC("¿DE QUÉ PLANTA SALE EL PAN?", ["TRIGO", "ALGODÓN"], "TRIGO", "DE LA HARINA.", n="recordar")],
 [4, MC("¿QUÉ PARTE DEL ÁRBOL TIENE LAS HOJAS?", ["LA COPA", "LA RAÍZ"], "LA COPA", "ARRIBA.", n="recordar")],
]
M = {"subject_id": "6d524570-8953-4105-9fc4-f937d67f13b3", "tema": 6, "estilo": "primeros",
     "practica": "Práctica general: plantas de mi región", "examen_titulo": "Nivel jefe: plantas de mi región",
     "niveles": {"1": N1, "2": N2, "3": N3, "4": N4}, "act": ACT, "examen": EXAMEN}
json.dump(M, open(os.path.join(AQUI, "mision-6.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
