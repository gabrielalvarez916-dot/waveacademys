# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 (Nivel Medio, 3.º año) · Misión 1 · Volver a investigar. Genera mision-1.json.
Regla de primeros años. Metáfora del año: Nina, investigadora con su cuaderno de campo.
Niveles: 1 qué sabemos y qué nos preguntamos · 2 observar con lupa · 3 medir y anotar datos · 4 comunicar lo que encontramos."""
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
SI = ["SÍ", "sí", "Sí", "SI", "si", "Si"]

N1 = {**ESTILO,
"objetivo": "Vas a aprender a hacer preguntas para investigar.",
"vas_a_ver": ["Lo que ya sabemos", "Preguntas para investigar", "Lo que creemos que pasará"],
"secciones": [
 S(1, "Lo que ya sabemos", [
  P("Nina mira las plantas de su ventana."),
  P("Están <b>torcidas</b>: todas apuntan hacia el vidrio."),
  P("Nina ya sabe que las plantas necesitan luz y agua."),
  IMG("Lo que sabe Nina", "Lo anota en su cuaderno.", FG.tiras(["LAS PLANTAS SON SERES VIVOS", "NECESITAN AGUA", "NECESITAN LUZ"], numeros=False, cols=1)),
 ]),
 S(1, "Preguntas para investigar", [
  D("Pregunta investigable", "Una pregunta que se responde observando o probando."),
  P("¿Las plantas crecen hacia la luz? <b>Se puede probar</b>."),
  P("¿Cuál es la planta más linda? Es un gusto: <b>no se prueba</b>."),
  D("Anticipación", "Lo que creemos que va a pasar antes de probar."),
  IMG("Nina se pregunta", "Y anota lo que cree.", FG.nombres(["PREGUNTO", "CREO QUE…", "PRUEBO"], cols=3)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Se puede investigar?", "Pensá en cada una.", FG.tiras(["1. ¿EL HIELO SE DERRITE MÁS RÁPIDO AL SOL?", "2. ¿CUÁL ES EL COLOR MÁS LINDO?"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La planta torcida", "planteo": "¿Cómo empieza Nina?", "pasos": ["Pregunta: ¿crece hacia la luz?", "Cree que sí.", "Lo va a probar."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Lo que creemos que va a pasar es una…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu pregunta", "planteo": "Escribí una pregunta que puedas probar."},
"tip": {"titulo": "Preguntá como científico", "texto": "Una buena pregunta se puede probar."},
"ojo": ["Un gusto no se investiga.", "Anotamos lo que creemos antes de probar."],
"resumen": [{"titulo": "Lo que sabemos", "texto": "Es el punto de partida."}, {"titulo": "Pregunta", "texto": "Se responde probando."}, {"titulo": "Anticipación", "texto": "Lo que creemos."}],
"glosario": [{"palabra": "Investigar", "significado": "Buscar respuestas probando y mirando."}, {"palabra": "Torcido", "significado": "Que no está derecho."}],
"carpeta": ["¿La tarjeta 1 se puede investigar?", "¿La tarjeta 2 se puede investigar?", "Nina dice que un científico ya sabe todas las respuestas. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [SI, NO, NO],
"soluciones": {"incompleto": "ANTICIPACIÓN.", "solo": "Tu pregunta.", "carpeta": ["Sí: se puede probar.", "No: es un gusto.", "No: investiga para saber."]},
}

N2 = {**ESTILO,
"objetivo": "Vas a observar con atención, con la lupa y con los sentidos.",
"vas_a_ver": ["Observar", "La lupa", "El dibujo científico"],
"secciones": [
 S(1, "Observar", [
  D("Observar", "Mirar con mucha atención para descubrir detalles."),
  P("Para observar usamos los <b>sentidos</b>: vista, tacto, oído y olfato."),
  P("Nina toca una hoja: es <b>áspera</b>. La huele: tiene olor a pasto."),
  IMG("Los sentidos", "Nos dan información.", FG.nombres(["VISTA", "TACTO", "OÍDO", "OLFATO"], cols=4)),
 ]),
 S(1, "La lupa", [
  D("Lupa", "Instrumento que hace ver más grande lo pequeño."),
  P("Con la lupa, Nina ve las <b>patas</b> de una hormiga."),
  P("Después hace un <b>dibujo científico</b>: con detalles y nombres."),
  IMG("El dibujo científico", "Tiene partes.", FG.tiras(["TÍTULO", "DIBUJO CON DETALLES", "NOMBRES DE LAS PARTES"], numeros=False, cols=1)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las pistas. Las vas a usar en la carpeta."),
  IMG("¿Qué usa Nina?", "Pensá en cada pista.", FG.tiras(["1. VER LAS PATAS DE UNA HORMIGA", "2. SABER SI UNA HOJA ES ÁSPERA"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La hormiga", "planteo": "¿Qué ve Nina con la lupa?", "pasos": ["Seis patas.", "Dos antenas.", "El cuerpo en tres partes."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "El instrumento que agranda lo pequeño es la…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu observación", "planteo": "Mirá una hoja con atención. Dibujala con sus partes."},
"tip": {"titulo": "Tomate tu tiempo", "texto": "Observar es mirar despacio."},
"ojo": ["Nunca probamos algo desconocido.", "En el dibujo científico no van adornos."],
"resumen": [{"titulo": "Observar", "texto": "Mirar con atención."}, {"titulo": "Sentidos", "texto": "Vista, tacto, oído y olfato."}, {"titulo": "Lupa", "texto": "Agranda lo pequeño."}],
"glosario": [{"palabra": "Detalle", "significado": "Una parte chiquita de algo."}, {"palabra": "Áspero", "significado": "Que no es suave al tocarlo."}],
"carpeta": ["¿Qué usa Nina en la pista 1?", "¿Qué sentido usa en la pista 2?", "Nina dice que para observar alcanza con mirar un segundo. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("LUPA") + low("LA LUPA") + low("UNA LUPA"), low("TACTO") + low("EL TACTO") + low("LAS MANOS"), NO],
"soluciones": {"incompleto": "LUPA.", "solo": "Tu dibujo.", "carpeta": ["La lupa.", "El tacto.", "No: se mira despacio."]},
}

N3 = {**ESTILO,
"objetivo": "Vas a medir y anotar datos en una tabla.",
"vas_a_ver": ["Medir con la regla", "Otros instrumentos", "La tabla de datos"],
"secciones": [
 S(1, "Medir", [
  D("Medir", "Saber cuánto mide algo usando un instrumento."),
  P("Nina mide su planta con una <b>regla</b>."),
  P("Apoya el <b>cero</b> en la tierra y mira hasta dónde llega."),
  P("Para saber si algo está frío o caliente usa el <b>termómetro</b>."),
  IMG("Instrumentos para medir", "Cada uno mide algo.", FG.tiras(["REGLA: CUÁNTO MIDE", "TERMÓMETRO: FRÍO O CALIENTE"], numeros=False, cols=1)),
 ]),
 S(1, "Anotar datos", [
  D("Dato", "Lo que medimos u observamos, anotado."),
  P("Nina anota cada día cuánto mide la planta."),
  P("Los datos van en una <b>tabla</b>: así no se olvidan."),
  IMG("La tabla de Nina", "La planta crece.", FG.tiras(["LUNES: 2 CM", "MIÉRCOLES: 4 CM", "VIERNES: 5 CM"], numeros=False, cols=1)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Qué instrumento uso?", "Pensá en cada una.", FG.tiras(["1. CUÁNTO CRECIÓ LA PLANTA", "2. SI EL AGUA ESTÁ FRÍA O CALIENTE"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La planta crece", "planteo": "¿Cuánto creció?", "pasos": ["El lunes medía 2 cm.", "El viernes medía 5 cm.", "Creció 3 cm."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Lo que medimos y anotamos es un…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu medida", "planteo": "Medí tu lápiz con la regla. ¿Cuánto mide?"},
"tip": {"titulo": "Empezá en cero", "texto": "La regla se apoya en el cero."},
"ojo": ["Siempre anotamos la unidad: cm.", "Los datos se escriben en el momento."],
"resumen": [{"titulo": "Medir", "texto": "Con un instrumento."}, {"titulo": "Regla", "texto": "Cuánto mide algo."}, {"titulo": "Tabla", "texto": "Guarda los datos."}],
"glosario": [{"palabra": "Centímetro", "significado": "Una medida chiquita de largo: cm."}, {"palabra": "Instrumento", "significado": "Herramienta para medir u observar."}],
"carpeta": ["¿Qué instrumento usás en la tarjeta 1?", "¿Qué instrumento usás en la tarjeta 2?", "Nina dice que los datos se recuerdan y no hace falta anotarlos. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("REGLA") + low("LA REGLA") + low("UNA REGLA"), low("TERMÓMETRO") + low("TERMOMETRO") + low("EL TERMÓMETRO") + low("EL TERMOMETRO"), NO],
"soluciones": {"incompleto": "DATO.", "solo": "Tu medida en cm.", "carpeta": ["La regla.", "El termómetro.", "No: se anotan."]},
}

N4 = {**ESTILO,
"objetivo": "Vas a contar a otros lo que descubriste.",
"vas_a_ver": ["El gráfico de barras", "La conclusión", "El afiche"],
"secciones": [
 S(1, "Mostrar los datos", [
  P("Nina pasa los datos de su tabla a un <b>gráfico de barras</b>."),
  P("Cada barra muestra cuánto medía la planta un día."),
  P("La barra <b>más alta</b> es el día que más medía."),
  IMG("Del cuadro a las barras", "Se ve de un vistazo.", FG.tiras(["LUNES: BARRA CORTA", "VIERNES: BARRA ALTA"], numeros=False, cols=1)),
 ]),
 S(1, "La conclusión", [
  D("Conclusión", "Lo que aprendimos al terminar de investigar."),
  P("Nina compara lo que <b>creía</b> con lo que <b>pasó</b>."),
  P("Arma un <b>afiche</b> y lo cuenta a sus compañeros."),
  IMG("El afiche de Nina", "Tiene partes.", FG.nombres(["PREGUNTA", "DATOS", "CONCLUSIÓN"], cols=3)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("El gráfico de Nina", "Pensá en cada una.", FG.tiras(["1. LUNES 2 CM · MIÉRCOLES 4 CM · VIERNES 5 CM", "2. «LAS PLANTAS CRECEN HACIA LA LUZ»"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "El afiche", "planteo": "¿Qué cuenta Nina?", "pasos": ["Su pregunta.", "Sus datos en barras.", "Su conclusión."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Lo que aprendimos al final es la…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu afiche", "planteo": "Dibujá un afiche con tu pregunta y lo que encontraste."},
"tip": {"titulo": "Contalo claro", "texto": "Pocas palabras y un buen dibujo."},
"ojo": ["Si pasó otra cosa, también aprendemos.", "Las barras se comparan por su altura."],
"resumen": [{"titulo": "Gráfico", "texto": "Muestra los datos."}, {"titulo": "Conclusión", "texto": "Lo que aprendimos."}, {"titulo": "Afiche", "texto": "Para contar a otros."}],
"glosario": [{"palabra": "Comunicar", "significado": "Contarles a otros."}, {"palabra": "Afiche", "significado": "Cartel grande con dibujos y textos."}],
"carpeta": ["En la tarjeta 1, ¿qué día la barra es más alta?", "La tarjeta 2, ¿es una pregunta o una conclusión?", "Nina dice que si pasó otra cosa, la investigación salió mal. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "analizar", "error"],
"respuestas_carpeta": [low("VIERNES") + low("EL VIERNES"), low("CONCLUSIÓN") + low("CONCLUSION") + low("UNA CONCLUSIÓN") + low("UNA CONCLUSION"), NO],
"soluciones": {"incompleto": "CONCLUSIÓN.", "solo": "Tu afiche.", "carpeta": ["El viernes.", "Una conclusión.", "No: también aprendemos."]},
}

ACT = {
"1": [MC("¿CUÁL SE PUEDE INVESTIGAR?", ["¿EL HIELO SE DERRITE AL SOL?", "¿CUÁL ES EL COLOR MÁS LINDO?"], "¿EL HIELO SE DERRITE AL SOL?", "SE PUEDE PROBAR.", n="aplicar"),
      TF("UN CIENTÍFICO YA SABE TODAS LAS RESPUESTAS.", "FALSO", "INVESTIGA PARA SABER.", n="error")],
"2": [MC("PARA VER LAS PATAS DE UNA HORMIGA USO…", ["LA LUPA", "LA REGLA"], "LA LUPA", "AGRANDA LO PEQUEÑO.", n="aplicar"),
      TF("PARA OBSERVAR ALCANZA CON MIRAR UN SEGUNDO.", "FALSO", "SE MIRA DESPACIO.", n="error")],
"3": [MC("PARA MEDIR CUÁNTO CRECIÓ LA PLANTA USO…", ["LA REGLA", "EL TERMÓMETRO"], "LA REGLA", "MIDE EL LARGO.", n="aplicar"),
      TF("LOS DATOS NO HACE FALTA ANOTARLOS.", "FALSO", "SE ANOTAN EN UNA TABLA.", n="error")],
"4": [MC("EN UN GRÁFICO DE BARRAS, LA BARRA MÁS ALTA ES…", ["LA QUE MÁS MIDE", "LA QUE MENOS MIDE"], "LA QUE MÁS MIDE", "SE COMPARA LA ALTURA.", n="aplicar"),
      TF("SI PASÓ OTRA COSA, LA INVESTIGACIÓN SALIÓ MAL.", "FALSO", "TAMBIÉN APRENDEMOS.", n="error")],
"5": [MC("RELÁMPAGO. LO QUE CREEMOS QUE VA A PASAR ES UNA…", ["ANTICIPACIÓN", "REGLA"], "ANTICIPACIÓN", "SE ANOTA ANTES DE PROBAR.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. AGRANDA LO PEQUEÑO…", ["LA LUPA", "EL TERMÓMETRO"], "LA LUPA", "PARA OBSERVAR.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. PARA SABER SI EL AGUA ESTÁ FRÍA…", ["EL TERMÓMETRO", "LA REGLA"], "EL TERMÓMETRO", "MIDE LA TEMPERATURA.", tiempo=30, n="aplicar"),
      MC("RELÁMPAGO. LO QUE APRENDIMOS AL FINAL ES LA…", ["CONCLUSIÓN", "PREGUNTA"], "CONCLUSIÓN", "VA EN EL AFICHE.", tiempo=30, n="aplicar")],
}
EXAMEN = [
 [1, MC("¿QUÉ ES UNA PREGUNTA INVESTIGABLE?", ["LA QUE SE RESPONDE PROBANDO", "UN GUSTO"], "LA QUE SE RESPONDE PROBANDO", "COMO LA DE NINA.", n="recordar")],
 [2, MC("¿QUÉ ES OBSERVAR?", ["MIRAR CON ATENCIÓN", "MIRAR UN SEGUNDO"], "MIRAR CON ATENCIÓN", "CON LOS SENTIDOS.", n="recordar")],
 [3, MC("¿QUÉ ES UN DATO?", ["LO QUE MEDIMOS Y ANOTAMOS", "UN DIBUJO LINDO"], "LO QUE MEDIMOS Y ANOTAMOS", "VA EN LA TABLA.", n="recordar")],
 [4, MC("¿QUÉ ES LA CONCLUSIÓN?", ["LO QUE APRENDIMOS", "LA PRIMERA PREGUNTA"], "LO QUE APRENDIMOS", "VA AL FINAL.", n="recordar")],
]
M = {"subject_id": "6d524570-8953-4105-9fc4-f937d67f13b3", "tema": 1, "estilo": "primeros",
     "practica": "Práctica general: volver a investigar", "examen_titulo": "Nivel jefe: volver a investigar",
     "niveles": {"1": N1, "2": N2, "3": N3, "4": N4}, "act": ACT, "examen": EXAMEN}
json.dump(M, open(os.path.join(AQUI, "mision-1.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
