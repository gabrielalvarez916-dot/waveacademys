# -*- coding: utf-8 -*-
"""Ciencias Sociales 2 (Nivel Medio, 2.º año) · Misión 9 · Acceso desigual a bienes y servicios. Genera mision-9.json.
Regla de primeros años. Metáfora del año: Lola, reportera del barrio (hoy compara barrios y propone mejoras).
Niveles: 1 quién tiene un servicio y quién no · 2 vivienda y salud · 3 ayuda solidaria · 4 propuestas para mejorar el barrio."""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
import figuras as FG

D = lambda t, x: {"tipo": "definicion", "titulo": t, "texto": x}
P = lambda x: {"tipo": "parrafo", "texto": x}
IMG = lambda t, pie, b64: {"tipo": "imagen", "imagen_tipo": "ilustracion", "titulo": t, "texto": pie, "png_base64": b64}
S = lambda e, t, b: {"etapa": e, "titulo": t, "bloques": b}
MC = lambda p, o, ok, e, **k: {"t": "multiple_choice", "p": p, "o": o, "r": {"correcta": ok}, "e": e, **k}
SA = lambda p, acepta, e, **k: {"t": "short_answer", "p": p, "o": {}, "r": {"acepta": acepta}, "e": e, **k}
ORD = lambda p, desorden, orden, e, **k: {"t": "ordering", "p": p, "o": desorden, "r": {"orden": orden}, "e": e, **k}
TF = lambda p, ok, e, **k: {"t": "true_false", "p": p, "o": ["VERDADERO", "FALSO"], "r": {"correcta": ok}, "e": e, **k}
UNI = lambda p, pares, e, **k: {"t": "matching", "p": p, "o": {"izquierda": [a for a, _ in pares], "derecha": [b for _, b in pares]}, "r": {"pares": dict(pares)}, "e": e, **k}
ESTILO = {"estilo": "primeros"}
low = lambda w: [w, w.lower(), w.capitalize()]
NO = ["NO", "no", "No"]

N1 = {**ESTILO,
"objetivo": "Vas a ver que no todos tienen los mismos servicios.",
"vas_a_ver": ["Bienes y servicios", "Dos barrios distintos", "Qué es desigual"],
"secciones": [
 S(1, "Bienes y servicios", [
  D("Bien", "Algo que se compra, como la ropa o la comida."),
  D("Servicio", "Algo que nos dan para vivir mejor, como el agua."),
  P("Lola sale con su micrófono a comparar <b>dos barrios</b>."),
  IMG("Bienes y servicios", "Los dos son necesarios.", FG.tiras(["BIENES: ROPA, COMIDA, JUGUETES", "SERVICIOS: AGUA, LUZ, COLECTIVO"], numeros=False, cols=1)),
 ]),
 S(1, "No todos tienen lo mismo", [
  P("En el barrio de Lola, el agua sale de la <b>canilla</b>."),
  P("En otro barrio no llegan los caños: buscan el agua con <b>baldes</b> o esperan un camión."),
  P("Eso es <b>desigual</b>: no todos tienen lo mismo."),
  IMG("Cómo llega el agua", "Dos barrios, dos formas.", FG.nombres(["CANILLA", "BALDES", "CAMIÓN"], cols=3)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Tiene el servicio?", "Pensá en cada una.", FG.tiras(["1. SALE AGUA DE LA CANILLA", "2. BUSCAN EL AGUA CON BALDES"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "Dos barrios", "planteo": "¿Qué servicios tiene cada uno?", "pasos": ["Las Flores tiene agua, luz y colectivo.", "El Monte no tiene agua de red.", "No tienen lo mismo: es desigual."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Cuando no todos tienen lo mismo, es…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu barrio", "planteo": "¿Qué servicios hay donde vivís?"},
"tip": {"titulo": "Mirá a tu alrededor", "texto": "Los servicios no llegan igual a todos lados."},
"ojo": ["Un bien se compra; un servicio nos lo dan.", "Todos deberían tener los servicios."],
"resumen": [{"titulo": "Bien", "texto": "Algo que se compra."}, {"titulo": "Servicio", "texto": "Agua, luz, colectivo."}, {"titulo": "Desigual", "texto": "No todos tienen lo mismo."}],
"glosario": [{"palabra": "Desigual", "significado": "Que no es igual para todos."}, {"palabra": "Agua de red", "significado": "La que llega por caños a la canilla."}],
"carpeta": ["¿El barrio de la tarjeta 1 tiene agua de red?", "¿El barrio de la tarjeta 2 tiene agua de red?", "Lola dice que todas las casas tienen los mismos servicios. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("SÍ") + low("SI"), NO, NO],
"soluciones": {"incompleto": "DESIGUAL.", "solo": "Los servicios de tu barrio.", "carpeta": ["Sí.", "No.", "No: no todos tienen lo mismo."]},
}

N2 = {**ESTILO,
"objetivo": "Vas a conocer el derecho a una vivienda y a la salud.",
"vas_a_ver": ["Una vivienda digna", "El derecho a la salud", "Para todos"],
"secciones": [
 S(1, "Una vivienda digna", [
  D("Vivienda digna", "Una casa segura, con techo, paredes firmes, agua, baño y luz."),
  P("Todas las familias tienen <b>derecho</b> a una vivienda digna."),
  P("Pero en algunas casas se llueve el techo."),
  IMG("Lo que tiene una vivienda digna", "Una casa segura.", FG.tiras(["TECHO SIN GOTERAS", "PAREDES FIRMES", "AGUA Y BAÑO", "LUZ"], numeros=False)),
 ]),
 S(1, "El derecho a la salud", [
  D("Derecho", "Algo que todas las personas deben tener."),
  P("Todos tenemos derecho a la <b>salud</b>: a que nos curen y nos cuiden."),
  P("En la salita y en el hospital público nos atienden <b>sin pagar</b>."),
  IMG("Para cuidar la salud", "Para todos.", FG.nombres(["SALITA", "HOSPITAL", "VACUNAS"], cols=3)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Es digna?", "Pensá en cada casa.", FG.tiras(["1. CASA CON TECHO, PAREDES, AGUA Y BAÑO", "2. CASA SIN BAÑO Y CON GOTERAS"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La casa de Mati", "planteo": "¿Es una vivienda digna?", "pasos": ["Tiene techo y paredes firmes.", "Tiene agua, baño y luz.", "¡Sí, es una vivienda digna!"]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Algo que todas las personas deben tener es un…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu salita", "planteo": "¿Dónde queda la salita más cerca de tu casa?"},
"tip": {"titulo": "Es para todos", "texto": "La salud y la vivienda son derechos de todos."},
"ojo": ["En el hospital público no se paga.", "Las vacunas nos cuidan."],
"resumen": [{"titulo": "Vivienda digna", "texto": "Casa segura."}, {"titulo": "Salud", "texto": "Que nos curen y cuiden."}, {"titulo": "Derecho", "texto": "Para todas las personas."}],
"glosario": [{"palabra": "Gotera", "significado": "Agujero del techo por donde entra la lluvia."}, {"palabra": "Salita", "significado": "Centro de salud del barrio."}],
"carpeta": ["¿La casa de la tarjeta 1 es una vivienda digna?", "¿La casa de la tarjeta 2 es una vivienda digna?", "Lola dice que en el hospital público hay que pagar. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("SÍ") + low("SI"), NO, NO],
"soluciones": {"incompleto": "DERECHO.", "solo": "Tu salita.", "carpeta": ["Sí.", "No.", "No: no se paga."]},
}

N3 = {**ESTILO,
"objetivo": "Vas a conocer cómo se ayudan los vecinos.",
"vas_a_ver": ["Qué es ser solidario", "Comedor y ropero", "Juntos se puede más"],
"secciones": [
 S(1, "Ser solidario", [
  D("Solidaridad", "Ayudar a otros sin esperar nada a cambio."),
  P("En el barrio de Lola, los vecinos <b>se ayudan</b>."),
  P("Arman un <b>comedor comunitario</b>: cocinan juntos y comparten la comida."),
  IMG("Formas de ayudar", "Entre vecinos.", FG.tiras(["COMEDOR COMUNITARIO", "ROPERO SOLIDARIO", "JUNTAR ÚTILES", "ARREGLAR UNA CASA"], numeros=False)),
 ]),
 S(1, "Juntos se puede más", [
  P("En el <b>ropero solidario</b> juntan ropa de abrigo y la regalan."),
  P("Cuando se rompe un techo, los vecinos van a <b>ayudar a arreglarlo</b>."),
  P("Solos se puede poco. <b>Juntos</b>, se puede mucho más."),
  IMG("Los vecinos ayudan", "Cada uno con algo.", FG.nombres(["COCINAR", "DONAR", "ARREGLAR"], cols=3)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las pistas. Las vas a usar en la carpeta."),
  IMG("¿Qué es?", "Pensá en cada pista.", FG.tiras(["1. COCINAN Y COMPARTEN LA COMIDA", "2. JUNTAN ROPA Y LA REGALAN"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "El ropero del barrio", "planteo": "¿Cómo lo armaron?", "pasos": ["Llegó el invierno.", "Cada vecino trajo un abrigo.", "Se los dieron a quien lo necesitaba."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Ayudar sin esperar nada a cambio es…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu idea", "planteo": "¿Cómo podés ayudar en tu escuela?"},
"tip": {"titulo": "Todos pueden ayudar", "texto": "Los chicos también son solidarios."},
"ojo": ["Ayudar no es dar sobras: es compartir.", "Juntos se puede más."],
"resumen": [{"titulo": "Solidaridad", "texto": "Ayudar sin esperar nada."}, {"titulo": "Comedor", "texto": "Cocinar y compartir."}, {"titulo": "Ropero", "texto": "Juntar y regalar ropa."}],
"glosario": [{"palabra": "Comunitario", "significado": "Que es de todos los vecinos."}, {"palabra": "Donar", "significado": "Regalar algo para ayudar."}],
"carpeta": ["¿Qué es la pista 1?", "¿Qué es la pista 2?", "Lola dice que ayudar es solo para los adultos. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("COMEDOR COMUNITARIO") + low("COMEDOR") + low("UN COMEDOR"), low("ROPERO SOLIDARIO") + low("ROPERO") + low("UN ROPERO"), NO],
"soluciones": {"incompleto": "SOLIDARIDAD.", "solo": "Tu idea.", "carpeta": ["Un comedor comunitario.", "Un ropero solidario.", "No: los chicos también ayudan."]},
}

N4 = {**ESTILO,
"objetivo": "Vas a pensar propuestas para mejorar el barrio.",
"vas_a_ver": ["Ver el problema", "Pensar una propuesta", "Pedir que se haga"],
"secciones": [
 S(1, "Un problema en el barrio", [
  D("Propuesta", "Una idea para arreglar un problema."),
  P("La plaza del barrio está <b>a oscuras</b> de noche."),
  P("Lola y sus vecinos piensan una propuesta: <b>poner luces</b>."),
  IMG("Problemas y propuestas", "Una idea para cada problema.", FG.tiras(["PLAZA A OSCURAS: PONER LUCES", "CALLE CON POZOS: ARREGLARLA", "ESQUINA PELIGROSA: UN SEMÁFORO"], numeros=False, cols=1)),
 ]),
 S(1, "Paso a paso", [
  P("Primero vemos el problema. Después pensamos una propuesta."),
  P("La charlamos con los vecinos y la <b>votamos</b>."),
  P("Al final, escribimos una <b>carta</b> al municipio para pedirla."),
  IMG("Los pasos", "En orden.", FG.tiras(["1. VEMOS EL PROBLEMA", "2. PENSAMOS UNA PROPUESTA", "3. VOTAMOS", "4. ESCRIBIMOS UNA CARTA"], numeros=False)),
 ]),
 S(2, "Para practicar", [
  P("Mirá los problemas. Los vas a usar en la carpeta."),
  IMG("¿Qué propuesta sirve?", "Pensá en cada problema.", FG.tiras(["1. LA PLAZA ESTÁ A OSCURAS", "2. LA CALLE TIENE POZOS"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La plaza a oscuras", "planteo": "¿Qué hicieron los vecinos?", "pasos": ["Vieron el problema.", "Votaron poner luces.", "Mandaron una carta al municipio."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Una idea para arreglar un problema es una…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu barrio", "planteo": "¿Qué problema hay en tu barrio? ¿Qué propondrías?"},
"tip": {"titulo": "Los chicos también proponen", "texto": "Tu idea puede mejorar el barrio."},
"ojo": ["Una propuesta tiene que servir para el problema.", "Se pide con respeto."],
"resumen": [{"titulo": "Problema", "texto": "Algo que está mal."}, {"titulo": "Propuesta", "texto": "Una idea para arreglarlo."}, {"titulo": "Carta", "texto": "Para pedirla al municipio."}],
"glosario": [{"palabra": "Municipio", "significado": "El gobierno de la ciudad o del pueblo."}, {"palabra": "Votar", "significado": "Elegir una idea entre todos."}],
"carpeta": ["¿Qué propuesta sirve para el problema 1?", "¿Qué propuesta sirve para el problema 2?", "Lola dice que los chicos no pueden proponer nada. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("PONER LUCES") + low("LUCES"), low("ARREGLAR LA CALLE") + low("ARREGLARLA") + low("TAPAR LOS POZOS"), NO],
"soluciones": {"incompleto": "PROPUESTA.", "solo": "Tu propuesta.", "carpeta": ["Poner luces.", "Arreglar la calle.", "No: también pueden proponer."]},
}

ACT = {
"1": [MC("EN UN BARRIO BUSCAN EL AGUA CON BALDES. ¿TIENEN AGUA DE RED?", ["NO", "SÍ"], "NO", "NO LLEGAN LOS CAÑOS.", n="aplicar"),
      TF("LUCAS DICE QUE TODOS TIENEN LOS MISMOS SERVICIOS.", "FALSO", "ES DESIGUAL.", n="error")],
"2": [MC("UNA CASA TIENE TECHO, PAREDES, AGUA, BAÑO Y LUZ. ¿CÓMO ES?", ["DIGNA", "PELIGROSA"], "DIGNA", "ES SEGURA.", n="aplicar"),
      TF("EN EL HOSPITAL PÚBLICO HAY QUE PAGAR.", "FALSO", "ES GRATIS.", n="error")],
"3": [MC("LOS VECINOS COCINAN Y COMPARTEN LA COMIDA. ¿QUÉ ARMARON?", ["UN COMEDOR COMUNITARIO", "UN SEMÁFORO"], "UN COMEDOR COMUNITARIO", "ES SOLIDARIO.", n="aplicar"),
      TF("AYUDAR ES SOLO PARA LOS ADULTOS.", "FALSO", "LOS CHICOS TAMBIÉN.", n="error")],
"4": [ORD("ORDENÁ LOS PASOS.", ["VOTAMOS", "VEMOS EL PROBLEMA", "ESCRIBIMOS UNA CARTA"], ["VEMOS EL PROBLEMA", "VOTAMOS", "ESCRIBIMOS UNA CARTA"], "PRIMERO EL PROBLEMA.", n="analizar"),
      TF("LOS CHICOS NO PUEDEN PROPONER NADA.", "FALSO", "TAMBIÉN PROPONEN.", n="error")],
"5": [MC("RELÁMPAGO. AGUA Y LUZ SON…", ["SERVICIOS", "JUGUETES"], "SERVICIOS", "NOS LOS DAN.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. EN EL HOSPITAL PÚBLICO…", ["NO SE PAGA", "SE PAGA"], "NO SE PAGA", "ES UN DERECHO.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. AYUDAR SIN ESPERAR NADA ES…", ["SOLIDARIDAD", "COMPRAR"], "SOLIDARIDAD", "COMO EL ROPERO.", tiempo=30, n="aplicar"),
      MC("RELÁMPAGO. UNA IDEA PARA ARREGLAR UN PROBLEMA ES…", ["UNA PROPUESTA", "UN PROBLEMA"], "UNA PROPUESTA", "COMO PONER LUCES.", tiempo=30, n="aplicar")],
}
EXAMEN = [
 [1, MC("¿QUÉ ES UN SERVICIO?", ["ALGO PARA VIVIR MEJOR", "UN JUGUETE"], "ALGO PARA VIVIR MEJOR", "AGUA, LUZ, COLECTIVO.", n="recordar")],
 [2, MC("¿QUÉ ES UNA VIVIENDA DIGNA?", ["UNA CASA SEGURA", "UNA CASA SIN TECHO"], "UNA CASA SEGURA", "CON AGUA Y BAÑO.", n="recordar")],
 [3, MC("¿QUÉ ES LA SOLIDARIDAD?", ["AYUDAR SIN ESPERAR NADA", "VENDER COSAS"], "AYUDAR SIN ESPERAR NADA", "ENTRE VECINOS.", n="recordar")],
 [4, MC("¿QUÉ ES UNA PROPUESTA?", ["UNA IDEA PARA ARREGLAR UN PROBLEMA", "UN PROBLEMA"], "UNA IDEA PARA ARREGLAR UN PROBLEMA", "COMO PONER LUCES.", n="recordar")],
]
M = {"subject_id": "dda5fe04-3df1-47cd-bcb6-a27259db9f3d", "tema": 9, "estilo": "primeros",
     "practica": "Práctica general: acceso desigual a bienes y servicios", "examen_titulo": "Nivel jefe: acceso desigual a bienes y servicios",
     "niveles": {"1": N1, "2": N2, "3": N3, "4": N4}, "act": ACT, "examen": EXAMEN}
json.dump(M, open(os.path.join(AQUI, "mision-9.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
