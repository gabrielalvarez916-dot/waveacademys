# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 (Nivel Medio, 3.º año) · Misión 7 · Cadenas alimentarias. Genera mision-7.json.
Regla de primeros años. Metáfora del año: Nina, investigadora con su cuaderno de campo.
Niveles: 1 productores y consumidores · 2 herbívoros, carnívoros y omnívoros · 3 armo una cadena · 4 qué pasa si falta un eslabón."""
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
"objetivo": "Vas a descubrir quién fabrica su alimento y quién come a otros.",
"vas_a_ver": ["Productores", "Consumidores", "La luz del sol"],
"secciones": [
 S(1, "Productores", [
  D("Productores", "Seres vivos que fabrican su propio alimento."),
  P("Las <b>plantas</b> son productores."),
  P("Usan <b>luz</b> del sol, agua y aire para fabricar su alimento."),
  IMG("Lo que usa la planta", "Para fabricar su alimento.", FG.nombres(["LUZ", "AGUA", "AIRE"], cols=3)),
 ]),
 S(1, "Consumidores", [
  D("Consumidores", "Seres vivos que comen a otros seres vivos."),
  P("Los <b>animales</b> son consumidores."),
  P("La vaca come pasto. El zorro come conejos."),
  IMG("Productor y consumidores", "Uno fabrica, los otros comen.", FG.nombres(["PASTO", "VACA", "ZORRO"], cols=3)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Productor o consumidor?", "Pensá en cada una.", FG.tiras(["1. EL PASTO", "2. EL CONEJO"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "El árbol", "planteo": "¿Es productor?", "pasos": ["Usa la luz del sol.", "Fabrica su alimento.", "Es productor."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Los animales que comen a otros son…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu lista", "planteo": "Escribí dos productores y dos consumidores."},
"tip": {"titulo": "Pensá en la luz", "texto": "Si fabrica su comida con luz, es productor."},
"ojo": ["Las personas también somos consumidores.", "Sin luz, la planta no fabrica su alimento."],
"resumen": [{"titulo": "Productores", "texto": "Las plantas."}, {"titulo": "Consumidores", "texto": "Los animales."}, {"titulo": "Luz", "texto": "Para fabricar alimento."}],
"glosario": [{"palabra": "Fabricar", "significado": "Hacer algo."}, {"palabra": "Alimento", "significado": "Lo que un ser vivo necesita para vivir y crecer."}],
"carpeta": ["El pasto, ¿es productor o consumidor?", "El conejo, ¿es productor o consumidor?", "Leo dice que las plantas comen como los animales. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("PRODUCTOR") + low("ES PRODUCTOR"), low("CONSUMIDOR") + low("ES CONSUMIDOR"), NO],
"soluciones": {"incompleto": "CONSUMIDORES.", "solo": "Tu lista.", "carpeta": ["Productor.", "Consumidor.", "No: fabrican su alimento."]},
}

N2 = {**ESTILO,
"objetivo": "Vas a clasificar a los animales según lo que comen.",
"vas_a_ver": ["Herbívoros", "Carnívoros", "Omnívoros"],
"secciones": [
 S(1, "Tres grupos", [
  D("Herbívoros", "Animales que comen solo plantas."),
  D("Carnívoros", "Animales que comen otros animales."),
  D("Omnívoros", "Animales que comen plantas y animales."),
  IMG("Lo que comen", "Tres grupos.", FG.nombres(["VACA: PASTO", "LEÓN: CARNE", "OSO: DE TODO"], cols=3)),
 ]),
 S(1, "Los dientes", [
  P("Los herbívoros tienen dientes <b>planos</b> para moler."),
  P("Los carnívoros tienen <b>colmillos</b> filosos."),
  P("Las personas tenemos de los dos: somos <b>omnívoros</b>."),
  IMG("Dientes", "Dan pistas.", FG.tiras(["PLANOS: HERBÍVORO", "COLMILLOS: CARNÍVORO", "LOS DOS: OMNÍVORO"], numeros=False, cols=1)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Qué es?", "Pensá en cada una.", FG.tiras(["1. LA OVEJA COME SOLO PASTO", "2. EL ZORRO COME CONEJOS"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "El oso", "planteo": "¿Qué es?", "pasos": ["Come frutas.", "Come peces.", "Es omnívoro."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Los animales que comen solo plantas son…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu lista", "planteo": "Escribí un herbívoro, un carnívoro y un omnívoro."},
"tip": {"titulo": "Mirá los dientes", "texto": "Los dientes cuentan qué come un animal."},
"ojo": ["Las personas somos omnívoras.", "No todos los consumidores comen lo mismo."],
"resumen": [{"titulo": "Herbívoros", "texto": "Plantas."}, {"titulo": "Carnívoros", "texto": "Animales."}, {"titulo": "Omnívoros", "texto": "De todo."}],
"glosario": [{"palabra": "Colmillo", "significado": "Diente filoso y puntiagudo."}, {"palabra": "Moler", "significado": "Romper en pedacitos."}],
"carpeta": ["La oveja de la tarjeta 1, ¿qué es?", "El zorro de la tarjeta 2, ¿qué es?", "Leo dice que las personas somos carnívoras. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("HERBÍVORO") + low("HERBIVORO") + low("HERBÍVORA") + low("HERBIVORA") + low("ES HERBÍVORA"), low("CARNÍVORO") + low("CARNIVORO") + low("ES CARNÍVORO") + low("ES CARNIVORO"), NO],
"soluciones": {"incompleto": "HERBÍVOROS.", "solo": "Tu lista.", "carpeta": ["Herbívora.", "Carnívoro.", "No: somos omnívoros."]},
}

N3 = {**ESTILO,
"objetivo": "Vas a armar cadenas alimentarias con flechas.",
"vas_a_ver": ["La cadena", "Los eslabones", "Las flechas"],
"secciones": [
 S(1, "La cadena alimentaria", [
  D("Cadena alimentaria", "Muestra quién come a quién."),
  P("Siempre empieza con un <b>productor</b>."),
  P("Cada ser vivo de la cadena es un <b>eslabón</b>."),
  IMG("Una cadena", "En el campo.", FG.tiras(["PASTO", "CONEJO", "ZORRO"], numeros=True, cols=1)),
 ]),
 S(1, "Las flechas", [
  P("La flecha va del que <b>es comido</b> al que <b>come</b>."),
  P("Pasto ➜ conejo: el conejo come pasto."),
  P("La flecha muestra hacia dónde pasa el alimento."),
  IMG("Otra cadena", "En el jardín.", FG.tiras(["HOJA", "ORUGA", "PÁJARO"], numeros=True, cols=1)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("La cadena de la laguna", "Pensá en cada una.", FG.tiras(["1. ALGAS · PEZ CHICO · YACARÉ", "2. ¿QUIÉN COME AL PEZ CHICO?"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "El jardín", "planteo": "¿Cómo es la cadena?", "pasos": ["Hoja.", "La come la oruga.", "Al final, el pájaro."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "La cadena siempre empieza con un…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu cadena", "planteo": "Dibujá una cadena con tres eslabones y sus flechas."},
"tip": {"titulo": "Empezá por la planta", "texto": "El primer eslabón es un productor."},
"ojo": ["La flecha no va al revés.", "Cada eslabón es un ser vivo."],
"resumen": [{"titulo": "Cadena", "texto": "Quién come a quién."}, {"titulo": "Primero", "texto": "Un productor."}, {"titulo": "Flecha", "texto": "Hacia el que come."}],
"glosario": [{"palabra": "Eslabón", "significado": "Cada parte de una cadena."}, {"palabra": "Algas", "significado": "Plantitas que viven en el agua."}],
"carpeta": ["¿Con qué empieza la cadena de la laguna?", "¿Quién come al pez chico?", "Leo dice que la cadena empieza con el yacaré. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("ALGAS") + low("LAS ALGAS") + low("CON LAS ALGAS"), low("YACARÉ") + low("YACARE") + low("EL YACARÉ") + low("EL YACARE"), NO],
"soluciones": {"incompleto": "PRODUCTOR.", "solo": "Tu cadena.", "carpeta": ["Con las algas.", "El yacaré.", "No: empieza con las algas."]},
}

N4 = {**ESTILO,
"objetivo": "Vas a descubrir qué pasa si falta un eslabón.",
"vas_a_ver": ["Si falta uno", "Todos dependen", "Cuidar la cadena"],
"secciones": [
 S(1, "Si falta un eslabón", [
  P("Cadena del campo: pasto, conejo y zorro."),
  P("Si falta el <b>pasto</b>, los conejos no tienen qué comer."),
  P("Si faltan los <b>zorros</b>, hay demasiados conejos."),
  P("Y los conejos se comen todo el pasto."),
  IMG("Si falta el pasto", "Cambia todo.", FG.tiras(["SIN PASTO", "MENOS CONEJOS", "MENOS ZORROS"], numeros=False, cols=1)),
 ]),
 S(1, "Cuidar la cadena", [
  P("Quemar pastizales o cazar animales rompe la cadena."),
  P("Tirar basura al río también daña a los peces."),
  P("Cuidando cada eslabón, cuidamos <b>toda</b> la cadena."),
  IMG("Para cuidar", "Todos podemos.", FG.nombres(["NO QUEMAR", "NO CAZAR", "NO ENSUCIAR"], cols=3)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Qué pasa?", "Pensá en cada una.", FG.tiras(["1. FALTA EL PASTO", "2. FALTAN LOS ZORROS"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "Sin zorros", "planteo": "¿Qué pasa?", "pasos": ["Hay muchos conejos.", "Se comen el pasto.", "Después pasan hambre."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "En una cadena, todos dependen de…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu idea", "planteo": "Escribí una forma de cuidar una cadena alimentaria."},
"tip": {"titulo": "Seguí las flechas", "texto": "Mirá quién se queda sin comida."},
"ojo": ["Si falta uno, cambian todos.", "Cazar animales rompe la cadena."],
"resumen": [{"titulo": "Eslabón", "texto": "Si falta, todo cambia."}, {"titulo": "Dependen", "texto": "Unos de otros."}, {"titulo": "Cuidar", "texto": "Cada ser vivo."}],
"glosario": [{"palabra": "Depender", "significado": "Necesitar de otro."}, {"palabra": "Pastizal", "significado": "Lugar con mucho pasto."}],
"carpeta": ["Si falta el pasto, ¿qué les pasa a los conejos?", "Si faltan los zorros, ¿hay más o menos conejos?", "Leo dice que si falta un eslabón no pasa nada. ¿Tiene razón?"],
"carpeta_nivel": ["analizar", "analizar", "error"],
"respuestas_carpeta": [low("NO TIENEN QUÉ COMER") + low("NO TIENEN QUE COMER") + low("PASAN HAMBRE") + low("SE MUEREN") + low("HAY MENOS"), low("MÁS") + low("MAS") + low("HAY MÁS") + low("HAY MAS") + low("MÁS CONEJOS") + low("MAS CONEJOS"), NO],
"soluciones": {"incompleto": "TODOS.", "solo": "Tu idea.", "carpeta": ["No tienen qué comer.", "Más conejos.", "No: cambian todos."]},
}

ACT = {
"1": [MC("EL PASTO ES…", ["PRODUCTOR", "CONSUMIDOR"], "PRODUCTOR", "FABRICA SU ALIMENTO.", n="aplicar"), TF("LAS PLANTAS COMEN COMO LOS ANIMALES.", "FALSO", "FABRICAN SU ALIMENTO.", n="error")],
"2": [MC("LA VACA COME SOLO PASTO. ES…", ["HERBÍVORA", "CARNÍVORA"], "HERBÍVORA", "COME PLANTAS.", n="aplicar"), TF("LAS PERSONAS SOMOS CARNÍVORAS.", "FALSO", "SOMOS OMNÍVORAS.", n="error")],
"3": [MC("LA CADENA EMPIEZA CON UN…", ["PRODUCTOR", "CARNÍVORO"], "PRODUCTOR", "UNA PLANTA.", n="aplicar"), TF("LA FLECHA VA DEL QUE COME AL QUE ES COMIDO.", "FALSO", "VA AL QUE COME.", n="error")],
"4": [MC("SI FALTAN LOS ZORROS, HAY…", ["MÁS CONEJOS", "MENOS CONEJOS"], "MÁS CONEJOS", "NADIE LOS COME.", n="aplicar"), TF("SI FALTA UN ESLABÓN, NO PASA NADA.", "FALSO", "CAMBIAN TODOS.", n="error")],
"5": [MC("RELÁMPAGO. FABRICA SU ALIMENTO CON LUZ…", ["PRODUCTOR", "CONSUMIDOR"], "PRODUCTOR", "COMO LA PLANTA.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. COME PLANTAS Y ANIMALES…", ["OMNÍVORO", "HERBÍVORO"], "OMNÍVORO", "COMO EL OSO.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. PASTO ➜ CONEJO: ¿QUIÉN COME?", ["EL CONEJO", "EL PASTO"], "EL CONEJO", "LA FLECHA VA AL QUE COME.", tiempo=30, n="aplicar"),
      MC("RELÁMPAGO. SIN PASTO, LOS CONEJOS…", ["PASAN HAMBRE", "CRECEN MÁS"], "PASAN HAMBRE", "NO TIENEN QUÉ COMER.", tiempo=30, n="aplicar")],
}
EXAMEN = [
 [1, MC("¿QUÉ ES UN PRODUCTOR?", ["FABRICA SU ALIMENTO", "COME A OTROS"], "FABRICA SU ALIMENTO", "COMO LAS PLANTAS.", n="recordar")],
 [2, MC("¿QUÉ COME UN CARNÍVORO?", ["OTROS ANIMALES", "SOLO PLANTAS"], "OTROS ANIMALES", "COMO EL LEÓN.", n="recordar")],
 [3, MC("¿QUÉ MUESTRA UNA CADENA ALIMENTARIA?", ["QUIÉN COME A QUIÉN", "DÓNDE VIVEN"], "QUIÉN COME A QUIÉN", "CON FLECHAS.", n="recordar")],
 [4, MC("SI FALTA UN ESLABÓN…", ["CAMBIA TODA LA CADENA", "NO PASA NADA"], "CAMBIA TODA LA CADENA", "TODOS DEPENDEN.", n="recordar")],
]
M = {"subject_id": "6d524570-8953-4105-9fc4-f937d67f13b3", "tema": 7, "estilo": "primeros",
     "practica": "Práctica general: cadenas alimentarias", "examen_titulo": "Nivel jefe: cadenas alimentarias",
     "niveles": {"1": N1, "2": N2, "3": N3, "4": N4}, "act": ACT, "examen": EXAMEN}
json.dump(M, open(os.path.join(AQUI, "mision-7.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
