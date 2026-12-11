# -*- coding: utf-8 -*-
"""Ciencias Sociales 2 (Nivel Medio, 2.º año) · Misión 10 · Cómo conocemos el pasado. Genera mision-10.json.
Regla de primeros años. Metáfora del año: Lola, reportera del barrio (hoy investiga el pasado).
Niveles: 1 preguntas para un testimonio · 2 fotos antiguas · 3 objetos que cuentan historias · 4 comparamos dos épocas."""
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
"objetivo": "Vas a aprender a preguntar para conocer el pasado.",
"vas_a_ver": ["Qué es un testimonio", "Las preguntas", "Escuchar y anotar"],
"secciones": [
 S(1, "El testimonio", [
  D("Testimonio", "Lo que cuenta una persona que vivió algo."),
  D("Pasado", "Lo que ya pasó, hace poco o hace mucho."),
  P("Lola quiere saber cómo era el barrio <b>antes</b>."),
  P("Va a entrevistar a su abuelo Juan con el micrófono."),
  IMG("Lola pregunta", "Para conocer el pasado.", FG.tiras(["¿DÓNDE VIVÍAS?", "¿A QUÉ JUGABAS?", "¿CÓMO ERA LA ESCUELA?"], numeros=False, cols=1)),
 ]),
 S(1, "Las preguntas", [
  P("Las preguntas empiezan con <b>palabras clave</b>."),
  P("¿Quién? ¿Dónde? ¿Cuándo? ¿Cómo? ¿Qué?"),
  P("Lola escucha con atención y <b>anota</b> lo que le cuentan."),
  IMG("Palabras para preguntar", "Empiezan las preguntas.", FG.nombres(["¿QUIÉN?", "¿DÓNDE?", "¿CÓMO?"], cols=3)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Qué palabra falta?", "Pensá en cada una.", FG.tiras(["1. ¿___ JUGABAS? (UN LUGAR)", "2. ¿___ ERA TU MAESTRA? (CÓMO ERA)"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La entrevista", "planteo": "¿Qué le pregunta Lola al abuelo?", "pasos": ["¿Dónde vivías de chico?", "¿A qué jugabas?", "Anota todo lo que él cuenta."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Lo que cuenta alguien que vivió algo es un…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu entrevista", "planteo": "¿Qué le preguntarías a tu abuela?"},
"tip": {"titulo": "Preguntá y escuchá", "texto": "Los mayores saben mucho del pasado."},
"ojo": ["Las preguntas llevan signos ¿?", "Anotamos lo que nos cuentan."],
"resumen": [{"titulo": "Testimonio", "texto": "Lo que cuenta alguien."}, {"titulo": "Pasado", "texto": "Lo que ya pasó."}, {"titulo": "Preguntas", "texto": "Quién, dónde, cómo."}],
"glosario": [{"palabra": "Entrevista", "significado": "Hacer preguntas y escuchar."}, {"palabra": "Anotar", "significado": "Escribir para no olvidar."}],
"carpeta": ["¿Qué palabra falta en la tarjeta 1?", "¿Qué palabra falta en la tarjeta 2?", "Lola dice que los abuelos no saben nada del pasado. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("DÓNDE") + low("DONDE"), low("CÓMO") + low("COMO"), NO],
"soluciones": {"incompleto": "TESTIMONIO.", "solo": "Tu pregunta.", "carpeta": ["Dónde.", "Cómo.", "No: vivieron el pasado."]},
}

N2 = {**ESTILO,
"objetivo": "Vas a mirar fotos antiguas para conocer el pasado.",
"vas_a_ver": ["Qué es una fuente", "Fotos viejas", "Qué nos cuentan"],
"secciones": [
 S(1, "Las fuentes", [
  D("Fuente", "Algo que nos da pistas sobre el pasado."),
  P("Una <b>foto antigua</b> es una fuente."),
  P("Muchas son en <b>blanco y negro</b>: antes no había color."),
  IMG("Fuentes del pasado", "Nos dan pistas.", FG.tiras(["FOTOS", "OBJETOS", "TESTIMONIOS"], numeros=False)),
 ]),
 S(1, "Mirar con lupa", [
  P("En la foto hay una calle de <b>tierra</b> y un carro."),
  P("La gente usa sombrero y ropa distinta."),
  P("Así sabemos cómo era el barrio <b>antes</b>."),
  IMG("Pistas de la foto", "Mirá con atención.", FG.nombres(["CALLE DE TIERRA", "CARRO", "SOMBRERO"], cols=3)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las pistas. Las vas a usar en la carpeta."),
  IMG("¿Vieja o nueva?", "Pensá en cada foto.", FG.tiras(["1. FOTO EN BLANCO Y NEGRO CON UN CARRO", "2. FOTO DE COLORES CON CELULARES"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La foto del abuelo", "planteo": "¿Qué nos cuenta?", "pasos": ["Es en blanco y negro.", "La calle es de tierra.", "Hay un carro con caballo."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Algo que nos da pistas del pasado es una…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu foto", "planteo": "Pedí en casa una foto vieja. ¿Qué ves?"},
"tip": {"titulo": "Mirá los detalles", "texto": "La ropa y los autos dan pistas."},
"ojo": ["Una foto vieja puede ser en blanco y negro.", "Cuidamos las fotos de la familia."],
"resumen": [{"titulo": "Fuente", "texto": "Da pistas del pasado."}, {"titulo": "Foto antigua", "texto": "Muestra cómo era."}, {"titulo": "Detalles", "texto": "Ropa, calles, autos."}],
"glosario": [{"palabra": "Antiguo", "significado": "De hace mucho tiempo."}, {"palabra": "Pista", "significado": "Algo que ayuda a descubrir."}],
"carpeta": ["¿La foto 1 es vieja o nueva?", "¿La foto 2 es vieja o nueva?", "Lola dice que las fotos viejas no sirven para nada. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("VIEJA") + low("ES VIEJA"), low("NUEVA") + low("ES NUEVA"), NO],
"soluciones": {"incompleto": "FUENTE.", "solo": "Lo que ves.", "carpeta": ["Vieja.", "Nueva.", "No: son fuentes."]},
}

N3 = {**ESTILO,
"objetivo": "Vas a descubrir objetos que cuentan historias.",
"vas_a_ver": ["Objetos antiguos", "Para qué servían", "El museo"],
"secciones": [
 S(1, "Objetos del baúl", [
  P("La abuela de Lola abre un <b>baúl</b> viejo."),
  P("Adentro hay una plancha de hierro y un teléfono viejo."),
  P("Cada objeto <b>cuenta</b> cómo se vivía antes."),
  IMG("Lo que había en el baúl", "Objetos antiguos.", FG.tiras(["PLANCHA DE HIERRO", "TELÉFONO DE DISCO", "RADIO A VÁLVULAS", "MÁQUINA DE ESCRIBIR"], numeros=False)),
 ]),
 S(1, "El museo", [
  D("Museo", "Lugar donde se guardan y se muestran objetos para conocerlos."),
  P("En el museo vemos objetos <b>muy antiguos</b>."),
  P("No se tocan: así duran mucho tiempo."),
  IMG("En el museo", "Para mirar y aprender.", FG.nombres(["MIRAR", "PREGUNTAR", "CUIDAR"], cols=3)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las pistas. Las vas a usar en la carpeta."),
  IMG("¿Qué objeto es?", "Pensá en cada pista.", FG.tiras(["1. SE GIRABA UN DISCO PARA LLAMAR", "2. SE CALENTABA CON BRASAS PARA PLANCHAR"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "El teléfono de disco", "planteo": "¿Cómo se usaba?", "pasos": ["Se metía el dedo en un número.", "Se giraba el disco.", "Era fijo: no se llevaba en el bolsillo."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "El lugar donde se guardan objetos antiguos es el…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu objeto", "planteo": "¿Hay algún objeto viejo en tu casa? Dibujalo."},
"tip": {"titulo": "Preguntá para qué servía", "texto": "Cada objeto tiene su historia."},
"ojo": ["En el museo no se tocan los objetos.", "Los objetos viejos también son fuentes."],
"resumen": [{"titulo": "Objeto antiguo", "texto": "Cuenta cómo se vivía."}, {"titulo": "Museo", "texto": "Guarda y muestra."}, {"titulo": "Cuidar", "texto": "Para que duren."}],
"glosario": [{"palabra": "Baúl", "significado": "Caja grande para guardar cosas."}, {"palabra": "Brasa", "significado": "Carbón encendido."}],
"carpeta": ["¿Qué objeto es la pista 1?", "¿Qué objeto es la pista 2?", "Lola dice que en el museo se pueden tocar todos los objetos. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("TELÉFONO DE DISCO") + low("TELÉFONO") + low("TELEFONO"), low("PLANCHA DE HIERRO") + low("PLANCHA") + low("PLANCHA A CARBÓN"), NO],
"soluciones": {"incompleto": "MUSEO.", "solo": "Tu dibujo.", "carpeta": ["Un teléfono de disco.", "Una plancha de hierro.", "No: se miran y se cuidan."]},
}

N4 = {**ESTILO,
"objetivo": "Vas a comparar cómo era la vida antes y cómo es hoy.",
"vas_a_ver": ["La escuela antes", "La escuela hoy", "Qué cambió y qué no"],
"secciones": [
 S(1, "La escuela de antes", [
  P("Cuando el abuelo iba a la escuela, escribían con <b>pluma y tinta</b>."),
  P("Usaban guardapolvo blanco y pizarrón negro con tiza."),
  P("Hoy hay computadoras, pero <b>seguimos</b> usando guardapolvo."),
  IMG("Antes y hoy", "La escuela.", FG.tiras(["ANTES: PLUMA Y TINTA", "HOY: LÁPIZ Y COMPUTADORA"], numeros=False, cols=1)),
 ]),
 S(1, "Comparar", [
  D("Comparar", "Mirar en qué se parecen y en qué se diferencian dos cosas."),
  P("Algunas cosas <b>cambiaron</b>: antes se mandaban cartas, hoy mensajes."),
  P("Otras <b>siguen igual</b>: los chicos juegan en el recreo."),
  IMG("Cambió o sigue igual", "Comparamos.", FG.nombres(["CAMBIÓ", "SIGUE IGUAL"], cols=2)),
 ]),
 S(2, "Para practicar", [
  P("Mirá las tarjetas. Las vas a usar en la carpeta."),
  IMG("¿Antes u hoy?", "Pensá en cada una.", FG.tiras(["1. ESCRIBIR CON PLUMA Y TINTA", "2. MANDAR UN MENSAJE POR CELULAR"], numeros=False, cols=1)),
 ]),
],
"ejemplo_completo": {"titulo": "La carta y el mensaje", "planteo": "¿Cómo nos comunicamos?", "pasos": ["Antes: carta en papel.", "Tardaba muchos días.", "Hoy: mensaje que llega enseguida."]},
"ejemplo_incompleto": {"titulo": "Completá", "planteo": "Mirar en qué se parecen y se diferencian es…", "pasos": ["…___ ."]},
"ejemplo_solo": {"titulo": "Tu escuela", "planteo": "¿Qué hay en tu escuela que no había antes?"},
"tip": {"titulo": "Buscá parecidos", "texto": "No todo cambió: algunas cosas siguen igual."},
"ojo": ["Comparamos antes y hoy.", "Las fuentes nos ayudan a comparar."],
"resumen": [{"titulo": "Antes", "texto": "Pluma, tinta y cartas."}, {"titulo": "Hoy", "texto": "Computadoras y mensajes."}, {"titulo": "Igual", "texto": "Recreo y guardapolvo."}],
"glosario": [{"palabra": "Pluma", "significado": "Lapicera vieja que se mojaba en tinta."}, {"palabra": "Época", "significado": "Un tiempo de la historia."}],
"carpeta": ["¿La tarjeta 1 es de antes o de hoy?", "¿La tarjeta 2 es de antes o de hoy?", "Lola dice que todo cambió desde la época del abuelo. ¿Tiene razón?"],
"carpeta_nivel": ["aplicar", "aplicar", "error"],
"respuestas_carpeta": [low("ANTES") + low("DE ANTES"), low("HOY") + low("DE HOY"), NO],
"soluciones": {"incompleto": "COMPARAR.", "solo": "Lo nuevo de tu escuela.", "carpeta": ["De antes.", "De hoy.", "No: algunas cosas siguen igual."]},
}

ACT = {
"1": [MC("LOLA QUIERE SABER EL LUGAR. ¿CÓMO EMPIEZA SU PREGUNTA?", ["¿DÓNDE?", "¿CUÁNTO?"], "¿DÓNDE?", "PREGUNTA POR UN LUGAR.", n="aplicar"),
      TF("LOS ABUELOS NO SABEN NADA DEL PASADO.", "FALSO", "LO VIVIERON.", n="error")],
"2": [MC("UNA FOTO EN BLANCO Y NEGRO CON UN CARRO. ¿ES VIEJA O NUEVA?", ["VIEJA", "NUEVA"], "VIEJA", "ES ANTIGUA.", n="aplicar"),
      TF("LAS FOTOS VIEJAS NO SIRVEN PARA NADA.", "FALSO", "SON FUENTES.", n="error")],
"3": [MC("SE GIRABA UN DISCO PARA LLAMAR. ¿QUÉ ES?", ["TELÉFONO DE DISCO", "CELULAR"], "TELÉFONO DE DISCO", "ES ANTIGUO.", n="aplicar"),
      TF("EN EL MUSEO SE TOCA TODO.", "FALSO", "SE MIRA Y SE CUIDA.", n="error")],
"4": [MC("ESCRIBIR CON PLUMA Y TINTA. ¿ES DE ANTES O DE HOY?", ["DE ANTES", "DE HOY"], "DE ANTES", "HOY USAMOS LÁPIZ.", n="aplicar"),
      TF("TODO CAMBIÓ DESDE LA ÉPOCA DEL ABUELO.", "FALSO", "ALGO SIGUE IGUAL.", n="error")],
"5": [MC("RELÁMPAGO. LO QUE CUENTA ALGUIEN QUE LO VIVIÓ ES UN…", ["TESTIMONIO", "JUGUETE"], "TESTIMONIO", "COMO EL DEL ABUELO.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. ALGO QUE DA PISTAS DEL PASADO ES UNA…", ["FUENTE", "PLAZA"], "FUENTE", "COMO UNA FOTO.", tiempo=30, n="recordar"),
      MC("RELÁMPAGO. DONDE SE GUARDAN OBJETOS ANTIGUOS…", ["EL MUSEO", "EL KIOSCO"], "EL MUSEO", "SE MIRAN Y SE CUIDAN.", tiempo=30, n="aplicar"),
      MC("RELÁMPAGO. ANTES SE MANDABAN CARTAS; HOY…", ["MENSAJES", "PALOMAS"], "MENSAJES", "LLEGAN ENSEGUIDA.", tiempo=30, n="aplicar")],
}
EXAMEN = [
 [1, MC("¿QUÉ ES UN TESTIMONIO?", ["LO QUE CUENTA ALGUIEN QUE LO VIVIÓ", "UN JUEGO"], "LO QUE CUENTA ALGUIEN QUE LO VIVIÓ", "COMO EL ABUELO.", n="recordar")],
 [2, MC("¿QUÉ ES UNA FUENTE?", ["ALGO QUE DA PISTAS DEL PASADO", "UN AUTO NUEVO"], "ALGO QUE DA PISTAS DEL PASADO", "COMO UNA FOTO.", n="recordar")],
 [3, MC("¿QUÉ ES UN MUSEO?", ["DONDE SE GUARDAN OBJETOS", "UNA ESCUELA"], "DONDE SE GUARDAN OBJETOS", "PARA CONOCERLOS.", n="recordar")],
 [4, MC("¿QUÉ ES COMPARAR?", ["VER PARECIDOS Y DIFERENCIAS", "BORRAR"], "VER PARECIDOS Y DIFERENCIAS", "ANTES Y HOY.", n="recordar")],
]
M = {"subject_id": "dda5fe04-3df1-47cd-bcb6-a27259db9f3d", "tema": 10, "estilo": "primeros",
     "practica": "Práctica general: cómo conocemos el pasado", "examen_titulo": "Nivel jefe: cómo conocemos el pasado",
     "niveles": {"1": N1, "2": N2, "3": N3, "4": N4}, "act": ACT, "examen": EXAMEN}
json.dump(M, open(os.path.join(AQUI, "mision-10.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
