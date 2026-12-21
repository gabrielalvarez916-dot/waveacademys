# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 (Nivel Medio, 3.º año) · Misión 10 · Calor y materiales. Genera mision-10.json.
Regla de primeros años. Metáfora del año: Nina, investigadora con su cuaderno de campo.
Niveles: 1 materiales que conducen el calor · 2 materiales que aíslan · 3 abrigarse y enfriarse · 4 elijo materiales para una taza."""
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
"objetivo": "Vas a descubrir por qué materiales viaja el calor.",
"vas_a_ver": ["El calor viaja", "Buenos conductores", "Malos conductores"],
"secciones": [
 S(1, "El calor viaja", [
  D("Conductor del calor", "Material por el que el calor pasa rápido."),
  P("Una cuchara de <b>metal</b> en la sopa se calienta toda."),
  P("Una cuchara de <b>madera</b> casi no se calienta."),
  IMG("Dos cucharas", "En la misma sopa.", FG.nombres(["METAL: QUEMA", "MADERA: FRESCA"], cols=2)),
 ]),
 S(1, "Conductores", [
  P("Los <b>metales</b> conducen bien el calor."),
  P("La madera, la tela y el plástico conducen <b>mal</b>."),
  P("Por eso las ollas son de metal."),
  IMG("Buenos conductores", "Son metales.", FG.tiras(["HIERRO", "ACERO", "ALUMINIO"], numeros=False, cols=1)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Conduce?", "Pensá en cada una.", FG.tiras(["1. UNA CUCHARA DE METAL", "2. UNA TABLA DE MADERA"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La sartén", "planteo": "¿Por qué es de hierro?", "pasos": ["El hierro es metal.", "Conduce bien el calor.", "Cocina rápido."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Los metales son buenos…", "pasos": ["…___ del calor."]},
"ejemplo_solo": {"titulo": "En tu cocina", "planteo": "Escribí dos objetos de metal de tu cocina."},
"tip": {"titulo": "Cuidado", "texto": "Nunca toques una olla caliente sin agarradera."},
"ojo": ["El metal se calienta rápido.", "La madera casi no deja pasar el calor."],
"resumen": [{"titulo": "Calor", "texto": "Viaja por los materiales."}, {"titulo": "Metales", "texto": "Buenos conductores."}, {"titulo": "Madera", "texto": "Mala conductora."}],
"glosario": [{"palabra": "Conducir", "significado": "Dejar pasar."}, {"palabra": "Metal", "significado": "Material duro y brillante, como el hierro."}],
"carpeta": ["Una cuchara de metal, ¿es buena o mala conductora?", "Una tabla de madera, ¿es buena o mala conductora?", "Leo dice que todos los materiales conducen igual el calor. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("BUENA") + low("BUENA CONDUCTORA") + low("ES BUENA"), low("MALA") + low("MALA CONDUCTORA") + low("ES MALA"), NO],
"soluciones": {"incompleto": "CONDUCTORES.", "solo": "Tu lista.", "carpeta": ["Buena.", "Mala.", "No: el metal conduce mejor."]},
}

N2 = {**ESTILO,
"objetivo": "Vas a conocer los materiales que frenan el calor.",
"vas_a_ver": ["Aislantes", "Mangos y agarraderas", "Mantener frío"],
"secciones": [
 S(1, "Aislantes", [
  D("Aislante", "Material que no deja pasar el calor."),
  P("La madera, el plástico, la lana y el <b>telgopor</b> son aislantes."),
  P("Las ollas tienen <b>mango</b> de plástico o madera."),
  IMG("Aislantes", "Frenan el calor.", FG.nombres(["MADERA", "LANA", "TELGOPOR"], cols=3)),
 ]),
 S(1, "Mantener frío", [
  P("Nina envuelve un hielo en <b>lana</b>."),
  P("Tarda mucho más en derretirse."),
  P("La lana no deja <b>entrar</b> el calor."),
  IMG("Tres hielos", "¿Cuál dura más?", FG.tiras(["SIN ENVOLVER: 20 MIN", "EN ALUMINIO: 25 MIN", "EN LANA: 60 MIN"], numeros=False, cols=1)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Qué conviene?", "Pensá en cada una.", FG.tiras(["1. EL MANGO DE UNA OLLA", "2. UNA CAJA PARA EL HELADO"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La agarradera", "planteo": "¿Por qué es de tela gruesa?", "pasos": ["La tela es aislante.", "No deja pasar el calor.", "No me quemo."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Un material que no deja pasar el calor es…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu lista", "planteo": "Escribí dos objetos aislantes de tu casa."},
"tip": {"titulo": "Mirá los mangos", "texto": "Casi siempre son de madera o plástico."},
"ojo": ["Un aislante sirve para el calor y para el frío.", "La lana también conserva el hielo."],
"resumen": [{"titulo": "Aislante", "texto": "Frena el calor."}, {"titulo": "Mangos", "texto": "De madera o plástico."}, {"titulo": "Frío", "texto": "El aislante lo conserva."}],
"glosario": [{"palabra": "Telgopor", "significado": "Material blanco y liviano de las cajas de helado."}, {"palabra": "Derretirse", "significado": "Pasar de hielo a agua."}],
"carpeta": ["Para el mango de una olla, ¿metal o madera?", "Para llevar helado, ¿caja de telgopor o de metal?", "Leo dice que la lana solo sirve para el calor. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("MADERA") + low("DE MADERA"), low("TELGOPOR") + low("DE TELGOPOR") + low("CAJA DE TELGOPOR"), NO],
"soluciones": {"incompleto": "AISLANTE.", "solo": "Tu lista.", "carpeta": ["Madera.", "Telgopor.", "No: también conserva el frío."]},
}

N3 = {**ESTILO,
"objetivo": "Vas a descubrir cómo funciona el abrigo.",
"vas_a_ver": ["El calor del cuerpo", "El abrigo guarda", "Para refrescarnos"],
"secciones": [
 S(1, "El abrigo", [
  P("El <b>cuerpo</b> fabrica su propio calor."),
  P("Con frío, ese calor se escapa."),
  P("La campera <b>no da</b> calor: lo guarda."),
  IMG("Ropa que abriga", "Son aislantes.", FG.nombres(["CAMPERA", "BUFANDA", "GUANTES"], cols=3)),
 ]),
 S(1, "Para refrescarnos", [
  P("Con calor usamos ropa <b>liviana</b>."),
  P("Buscamos la <b>sombra</b> y tomamos agua."),
  P("Si la sopa quema, la <b>soplamos</b>."),
  IMG("Para el calor", "Ideas.", FG.tiras(["ROPA LIVIANA", "SOMBRA", "AGUA FRESCA"], numeros=False, cols=1)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Qué hago?", "Pensá en cada una.", FG.tiras(["1. HACE MUCHO FRÍO", "2. LA SOPA QUEMA"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La bufanda", "planteo": "¿Qué hace?", "pasos": ["El cuello tiene calor.", "La lana no lo deja salir.", "Estoy calentito."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "El abrigo no da calor: lo…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu ropa", "planteo": "Escribí qué ropa usás en invierno y en verano."},
"tip": {"titulo": "Probalo", "texto": "Tocá una campera guardada: está fría."},
"ojo": ["La campera sola no calienta.", "Con calor, ropa liviana."],
"resumen": [{"titulo": "Cuerpo", "texto": "Hace su calor."}, {"titulo": "Abrigo", "texto": "Lo guarda."}, {"titulo": "Calor", "texto": "Ropa liviana y sombra."}],
"glosario": [{"palabra": "Abrigo", "significado": "Ropa para el frío."}, {"palabra": "Liviano", "significado": "Que pesa poco."}],
"carpeta": ["Hace mucho frío: ¿campera o remera?", "La sopa quema: ¿qué hacés?", "Leo dice que la campera fabrica calor. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("CAMPERA") + low("LA CAMPERA") + low("UNA CAMPERA"), low("SOPLAR") + low("LA SOPLO") + low("SOPLARLA") + low("ESPERAR"), NO],
"soluciones": {"incompleto": "GUARDA.", "solo": "Tu ropa.", "carpeta": ["Campera.", "La soplo.", "No: guarda el calor del cuerpo."]},
}

N4 = {**ESTILO,
"objetivo": "Vas a elegir el mejor material para una taza.",
"vas_a_ver": ["Qué necesita", "Comparar materiales", "Probar"],
"secciones": [
 S(1, "Qué necesita una taza", [
  P("Que no me <b>queme</b> la mano."),
  P("Que aguante lo <b>caliente</b>."),
  P("Que no se rompa fácil."),
  IMG("Materiales", "¿Cuál sirve?", FG.nombres(["CERÁMICA", "METAL", "PAPEL"], cols=3)),
 ]),
 S(1, "Diseñar paso a paso", [
  P("Primero pienso qué <b>necesita</b>."),
  P("Después elijo el <b>material</b>."),
  P("Le pongo manija y la <b>pruebo</b>."),
  IMG("Los pasos", "De Nina.", FG.tiras(["PIENSO", "ELIJO", "ARMO", "PRUEBO"], numeros=True, cols=1)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Qué material?", "Pensá en cada una.", FG.tiras(["1. TAZA PARA TÉ CALIENTE", "2. OLLA PARA HERVIR AGUA"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La taza", "planteo": "¿De qué la hago?", "pasos": ["No tiene que quemar.", "La cerámica es aislante.", "Elijo cerámica."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Para una taza caliente elijo…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu diseño", "planteo": "Dibujá tu taza y escribí de qué material es."},
"tip": {"titulo": "Pensá para qué", "texto": "El material depende de para qué sirve el objeto."},
"ojo": ["Una taza de metal quema.", "El papel se ablanda con lo caliente."],
"resumen": [{"titulo": "Necesita", "texto": "No quemar y aguantar."}, {"titulo": "Material", "texto": "Cerámica."}, {"titulo": "Probar", "texto": "Antes de usar."}],
"glosario": [{"palabra": "Cerámica", "significado": "Material de barro cocido."}, {"palabra": "Diseñar", "significado": "Pensar cómo hacer un objeto."}],
"carpeta": ["Para una taza de té caliente, ¿qué material elegís?", "Para una olla que hierve agua, ¿qué material elegís?", "Leo quiere tomar té en una taza de metal fino. ¿Es buena idea?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("CERÁMICA") + low("CERAMICA") + low("DE CERÁMICA") + low("DE CERAMICA"), low("METAL") + low("DE METAL"), NO],
"soluciones": {"incompleto": "CERÁMICA.", "solo": "Tu diseño.", "carpeta": ["Cerámica.", "Metal.", "No: el metal quema."]},
}

ACT = {
"1": [MC("LA CUCHARA QUE SE CALIENTA EN LA SOPA ES DE…", ["METAL", "MADERA"], "METAL", "CONDUCE EL CALOR.", n="aplicar"), TF("TODOS LOS MATERIALES CONDUCEN IGUAL EL CALOR.", "FALSO", "EL METAL CONDUCE MEJOR.", n="error")],
"2": [MC("EL MANGO DE LA OLLA ES DE…", ["PLÁSTICO", "ALUMINIO"], "PLÁSTICO", "ES AISLANTE.", n="aplicar"), TF("LA LANA SOLO SIRVE PARA EL CALOR.", "FALSO", "TAMBIÉN CONSERVA EL FRÍO.", n="error")],
"3": [MC("LA CAMPERA…", ["GUARDA EL CALOR DEL CUERPO", "FABRICA CALOR"], "GUARDA EL CALOR DEL CUERPO", "ES AISLANTE.", n="recordar"), TF("LA CAMPERA FABRICA CALOR.", "FALSO", "LO GUARDA.", n="error")],
"4": [MC("PARA UNA TAZA CALIENTE CONVIENE…", ["CERÁMICA", "METAL FINO"], "CERÁMICA", "NO QUEMA LA MANO.", n="aplicar"), TF("UNA TAZA DE METAL FINO ES LA MEJOR PARA EL TÉ.", "FALSO", "EL METAL QUEMA.", n="error")],
"5": [MC("RELÁMPAGO. EL METAL ES…", ["BUEN CONDUCTOR", "AISLANTE"], "BUEN CONDUCTOR", "EL CALOR PASA RÁPIDO.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. EL TELGOPOR ES…", ["AISLANTE", "BUEN CONDUCTOR"], "AISLANTE", "FRENA EL CALOR.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. CON CALOR, CONVIENE ROPA…", ["LIVIANA", "DE LANA"], "LIVIANA", "PARA REFRESCARNOS.", tiempo=30, n="aplicar"),
      MC("RELÁMPAGO. PARA EL MANGO DE LA SARTÉN…", ["MADERA", "HIERRO"], "MADERA", "NO DEJA PASAR EL CALOR.", tiempo=30, n="aplicar")],
}
EXAMEN = [
 [1, MC("¿QUÉ MATERIAL CONDUCE BIEN EL CALOR?", ["EL METAL", "LA MADERA"], "EL METAL", "COMO LA OLLA.", n="recordar")],
 [2, MC("¿QUÉ ES UN AISLANTE?", ["NO DEJA PASAR EL CALOR", "DEJA PASAR EL CALOR"], "NO DEJA PASAR EL CALOR", "COMO LA LANA.", n="recordar")],
 [3, MC("¿QUÉ HACE LA CAMPERA?", ["GUARDA EL CALOR", "FABRICA CALOR"], "GUARDA EL CALOR", "EL DEL CUERPO.", n="recordar")],
 [4, MC("¿QUÉ MATERIAL ES MEJOR PARA UNA TAZA CALIENTE?", ["CERÁMICA", "PAPEL"], "CERÁMICA", "AISLA Y AGUANTA.", n="recordar")],
]
M = {"subject_id": "6d524570-8953-4105-9fc4-f937d67f13b3", "tema": 10, "estilo": "primeros",
     "practica": "Práctica general: calor y materiales", "examen_titulo": "Nivel jefe: calor y materiales",
     "niveles": {"1": N1, "2": N2, "3": N3, "4": N4}, "act": ACT, "examen": EXAMEN}
json.dump(M, open(os.path.join(AQUI, "mision-10.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
