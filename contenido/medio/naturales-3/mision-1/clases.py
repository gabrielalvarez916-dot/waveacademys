# -*- coding: utf-8 -*-
"""Ciencias Naturales 3 (Nivel Medio, 3.º año) · Misión 1 · Volver a investigar: las 4 clases animadas.
Regla de primeros años. Metáfora del año: Nina, investigadora con su cuaderno de campo.
Genera tools/medio/clase/lecciones/medio-nat3-m1-n<N>.json."""
import json, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
STEP = {1: 'ce24b8dd-97c5-4ca9-b5f7-c3ff6e1048bb', 2: '8a581cd1-b98b-4fef-be42-3655cc0dc95a', 3: '340616b7-f23f-4bde-8121-0fe00ec3338b', 4: '91c85118-eb46-4192-bda9-b275a603b58e'}
TIT = {1: 'Qué sabemos y qué nos preguntamos', 2: 'Observar con lupa', 3: 'Medir y anotar datos', 4: 'Comunicar lo que encontramos'}
NINA = {"nombre": "Nina", "emoji": "👩‍🔬"}
FIN = {'titulo': '¡CLASE TERMINADA!', 'sub': 'Ahora, a practicar 🚀'}
CIERRE = "¡Muy bien! Ahora, *a practicar*."

N1 = [
 {"t": "historia", "personaje": NINA, "lugar": "🪴", "lineas": ["Las plantas de Nina están torcidas.", "¡Todas apuntan a la ventana!"], "titulo": "¿QUÉ NOS PREGUNTAMOS?", "sub": "volver a investigar",
  "voz": ["Nina mira las plantas de su ventana.", "¡Están *torcidas*! Apuntan al vidrio.", "Hoy: *qué sabemos* y qué nos preguntamos."]},
 {"t": "bloques", "titulo": "LO QUE NINA YA SABE", "items": [{"cab": "🌱", "txt": "Son seres vivos"}, {"cab": "💧", "txt": "Necesitan agua"}, {"cab": "☀️", "txt": "Necesitan luz"}],
  "voz": ["Primero, Nina anota lo que *ya sabe*.", "Las plantas son *seres vivos*.", "Necesitan *agua*.", "Y necesitan *luz*."]},
 {"t": "definicion", "palabra": "PREGUNTA INVESTIGABLE", "texto": "Se responde observando o probando", "emoji": "❓",
  "voz": ["Nina se hace una *pregunta investigable*.", "Es una pregunta que se puede *probar*."]},
 {"t": "clasificar", "cajas": [{"cab": "SE PUEDE PROBAR", "emoji": "🧪"}, {"cab": "ES UN GUSTO", "emoji": "💛"}], "fichas": [{"txt": "¿Busca la luz?", "caja": 0}, {"txt": "¿Cuál es más linda?", "caja": 1}, {"txt": "¿Se seca sin agua?", "caja": 0}],
  "voz": ["Separamos las preguntas en dos grupos.", "*¿Busca la luz?* Se puede probar.", "*¿Cuál es más linda?* Es un gusto.", "*¿Se seca sin agua?* Se puede probar."]},
 {"t": "definicion", "palabra": "ANTICIPACIÓN", "texto": "Lo que creemos que va a pasar", "emoji": "💭",
  "voz": ["Antes de probar, Nina escribe una *anticipación*.", "Es lo que *cree* que va a pasar."]},
 {"t": "experimento", "titulo": "NINA GIRA LA MACETA", "variable": "LA LUZ", "a": {"cab": "ANTES", "emojis": ["🪴", "🪟"], "txt": "Torcida a la ventana", "res": "APUNTA A LA LUZ"}, "b": {"cab": "DÍAS DESPUÉS", "emojis": ["🔄", "🪴"], "txt": "Maceta girada", "res": "¡VUELVE HACIA LA LUZ!"},
  "voz": ["Nina gira la maceta para probar.", "La planta queda apuntando al revés.", "¡Días después vuelve hacia la *luz*!"],
  "sticker": {"txt": "🤯", "paso": 2}},
 {"t": "pregunta", "pregunta": "¿Cuál se puede investigar?", "opciones": ["¿EL HIELO SE DERRITE AL SOL?", "¿CUÁL ES EL COLOR MÁS LINDO?"], "correcta": 0,
  "voz": ["Ahora vos: ¿cuál se puede investigar?", "Pensá: ¿cuál se puede probar?", "¡La del *hielo*! El color es un gusto."]},
 {"t": "resumen", "items": [["LO QUE SABEMOS", "el punto de partida"], ["PREGUNTA", "se responde probando"], ["ANTICIPACIÓN", "lo que creemos"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "Empezamos por lo que *sabemos*.", "La *pregunta* se responde probando.", "La *anticipación* es lo que creemos.", CIERRE]},
]
N2 = [
 {"t": "reto", "texto": "¿Cuántas patas tiene una hormiga?", "segundos": 8, "respuesta": "¡Seis patas!", "emoji": "🐜", "titulo": "OBSERVAR", "sub": "con lupa",
  "voz": ["Desafío: ¿cuántas patas tiene una hormiga?", "¡Tiene *seis* patas!", "Hoy: *observar con lupa*."]},
 {"t": "definicion", "palabra": "OBSERVAR", "texto": "Mirar con mucha atención", "emoji": "👀",
  "voz": ["*Observar* es mirar con mucha atención.", "Así descubrimos los *detalles*."]},
 {"t": "unir", "titulo": "LOS SENTIDOS", "pares": [["VISTA", "los colores"], ["TACTO", "si es áspero"], ["OLFATO", "el olor"], ["OÍDO", "los sonidos"]], "mezclar": True,
  "voz": ["Para observar usamos los *sentidos*.", "Con la *vista*, los colores.", "Con el *tacto*, si es áspero.", "Con el *olfato*, el olor.", "Con el *oído*, los sonidos."]},
 {"t": "zoom", "niveles": [{"emoji": "🌿", "txt": "UNA HOJA"}, {"emoji": "🔍", "txt": "LA LUPA"}, {"emoji": "🐜", "txt": "UNA HORMIGA"}, {"emoji": "🦵", "txt": "¡SUS PATAS!"}],
  "voz": ["Nina mira una *hoja* del patio.", "Acerca la *lupa*.", "¡Hay una *hormiga* escondida!", "La lupa agranda: ¡se ven sus *patas*!"],
  "sticker": {"txt": "¡WOW!", "paso": 3}},
 {"t": "partes", "emoji": "🐜", "titulo": "EL DIBUJO DE NINA", "partes": [{"txt": "ANTENAS", "x": 0.6, "y": -0.7}, {"txt": "CABEZA", "x": 0.7, "y": 0.1}, {"txt": "PATAS", "x": -0.3, "y": 0.8}],
  "voz": ["Nina hace un *dibujo científico*.", "Le pone nombre a cada parte: las *antenas*.", "La *cabeza*.", "Y las *patas*."]},
 {"t": "errores", "items": [{"mal": "Dibujo con soles y corazones", "bien": "Dibujo con detalles y nombres"}],
  "voz": ["Ojo con este error.", "El dibujo científico no lleva *adornos*: lleva detalles."]},
 {"t": "pregunta", "pregunta": "Para saber si una hoja es áspera, ¿qué usás?", "opciones": ["EL TACTO", "EL OÍDO"], "correcta": 0,
  "voz": ["Ahora vos: ¿cómo sabés si una hoja es áspera?", "Pensá en tus manos.", "¡Con el *tacto*!"]},
 {"t": "resumen", "items": [["OBSERVAR", "mirar con atención"], ["SENTIDOS", "vista, tacto, oído, olfato"], ["LUPA", "agranda lo pequeño"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "*Observar* es mirar con atención.", "Usamos los *sentidos*.", "La *lupa* agranda lo pequeño.", CIERRE]},
]
N3 = [
 {"t": "chat", "contacto": {"nombre": "Abuela", "emoji": "👵"}, "mensajes": [{"yo": True, "txt": "¡Abu, mi planta creció!"}, {"yo": False, "txt": "¿Cuánto creció? 😊"}, {"yo": True, "txt": "Mmm… ¡no sé! 🤔"}], "titulo": "MEDIR", "sub": "y anotar datos",
  "voz": ["Nina le escribe a la abuela: ¡mi planta creció!", "La abuela pregunta: ¿*cuánto* creció?", "Nina no sabe. ¡Tiene que *medir*!", "Hoy: *medir y anotar datos*."]},
 {"t": "definicion", "palabra": "MEDIR", "texto": "Saber cuánto mide algo con un instrumento", "emoji": "📏",
  "voz": ["*Medir* es saber cuánto mide algo.", "Para eso usamos un *instrumento*."]},
 {"t": "medidor", "titulo": "LA PLANTA Y LA REGLA", "tipo": "regla", "min": 0, "max": 10, "valor": 5, "unidad": "cm", "nota": "Mide 5 cm",
  "voz": ["Nina apoya el *cero* de la regla en la tierra.", "Mira hasta dónde llega la punta de la planta.", "Llega al *cinco*: mide 5 centímetros."]},
 {"t": "medidor", "titulo": "EL AGUA DEL VASO", "tipo": "termometro", "min": 0, "max": 50, "valor": 40, "unidad": "°C", "nota": "Está caliente",
  "voz": ["Para saber si algo está *caliente*, usamos el termómetro.", "La raya roja sube mucho.", "¡El agua del vaso está *caliente*!"]},
 {"t": "definicion", "palabra": "DATO", "texto": "Lo que medimos u observamos, anotado", "emoji": "📝",
  "voz": ["Cada medida que anotamos es un *dato*.", "Los datos no se *olvidan* si los anotamos."]},
 {"t": "tabla", "titulo": "LA TABLA DE NINA", "columnas": ["DÍA", "MIDE"], "filas": [["LUNES", "2 cm"], ["MIÉRCOLES", "4 cm"], ["VIERNES", "5 cm"]],
  "voz": ["Nina anota los datos en una *tabla*.", "El *lunes* medía 2 centímetros.", "El *miércoles*, 4 centímetros.", "¡El *viernes*, 5 centímetros!"]},
 {"t": "pregunta", "pregunta": "Para saber si el agua está fría, ¿qué usás?", "opciones": ["EL TERMÓMETRO", "LA REGLA"], "correcta": 0,
  "voz": ["Ahora vos: ¿cómo sabés si el agua está fría?", "Pensá en la raya roja.", "¡Con el *termómetro*!"]},
 {"t": "datoloco", "texto": "Hay bambúes que crecen casi esto en un solo día", "emoji": "🎋", "numero": 90, "unidad": "cm",
  "voz": ["¿Sabías qué? Hay *bambúes* que crecen rapidísimo.", "¡Casi *90 centímetros* en un solo día!"]},
 {"t": "resumen", "items": [["MEDIR", "con un instrumento"], ["REGLA", "cuánto mide"], ["TABLA", "guarda los datos"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "*Medimos* con un instrumento.", "La *regla* dice cuánto mide algo.", "La *tabla* guarda los datos.", CIERRE]},
]
N4 = [
 {"t": "noticia", "cinta": "ÚLTIMO MOMENTO", "titular": "¡La planta de Nina creció hacia la luz!", "bajada": "Nina lo cuenta en la escuela", "emoji": "📣", "titulo": "COMUNICAR", "sub": "lo que encontramos",
  "voz": ["¡Último momento! La planta de Nina creció hacia la *luz*.", "Ahora Nina se lo quiere *contar* a todos.", "Hoy: *comunicar* lo que encontramos."]},
 {"t": "barras", "titulo": "LA PLANTA DE NINA", "unidad": "cm", "items": [{"txt": "LUNES", "valor": 2}, {"txt": "MIÉRCOLES", "valor": 4}, {"txt": "VIERNES", "valor": 5}],
  "voz": ["Nina pasa su tabla a un *gráfico de barras*.", "La barra del *lunes* es cortita: 2.", "La del *miércoles* llega a 4.", "¡La del *viernes* es la más alta: 5!"]},
 {"t": "comparar", "a": {"cab": "LO QUE CREÍA", "texto": "Crece hacia la luz", "emoji": "💭"}, "b": {"cab": "LO QUE PASÓ", "texto": "¡Creció hacia la luz!", "emoji": "🪴"}, "signo": "=",
  "voz": ["Nina compara lo que *creía*.", "Con lo que *pasó* de verdad.", "¡Son *iguales*! Su anticipación era correcta."]},
 {"t": "definicion", "palabra": "CONCLUSIÓN", "texto": "Lo que aprendimos al terminar", "emoji": "💡",
  "voz": ["Lo que aprendimos al final es la *conclusión*.", "Nina escribe: las plantas crecen hacia la *luz*."]},
 {"t": "pasos", "titulo": "EL AFICHE DE NINA", "items": [{"txt": "La pregunta", "emoji": "❓"}, {"txt": "Los datos", "emoji": "📊"}, {"txt": "La conclusión", "emoji": "💡"}],
  "voz": ["Nina arma un *afiche* para la clase.", "Arriba pone su *pregunta*.", "En el medio, sus *datos* en barras.", "Abajo, su *conclusión*."]},
 {"t": "vof", "afirmacion": "Si pasó otra cosa, la investigación salió mal", "emoji": "🤔", "verdadero": False, "explicacion": "¡También aprendemos!",
  "voz": ["¿Verdadero o falso? Si pasó otra cosa, salió mal.", "Pensá…", "¡*Falso*! Si pasa otra cosa, también *aprendemos*."]},
 {"t": "pregunta", "pregunta": "En un gráfico de barras, ¿cuál mide más?", "opciones": ["LA BARRA MÁS ALTA", "LA BARRA MÁS CORTA"], "correcta": 0,
  "voz": ["Ahora vos: ¿qué barra muestra el número mayor?", "Pensá en la planta del viernes.", "¡La barra *más alta*!"]},
 {"t": "resumen", "items": [["GRÁFICO", "muestra los datos"], ["CONCLUSIÓN", "lo que aprendimos"], ["AFICHE", "para contar a otros"]], "fin": FIN,
  "voz": ["Repasemos lo que aprendimos.", "El *gráfico* muestra los datos.", "La *conclusión* es lo que aprendimos.", "El *afiche* sirve para contar a otros.", CIERRE]},
]
for n, E in ((1, N1), (2, N2), (3, N3), (4, N4)):
    slug = f'medio-nat3-m1-n{n}'
    L = {"slug": slug, "step_id": STEP[n], "materia": "Ciencias Naturales 3", "titulo": TIT[n], "sub": f"Ciencias Naturales 3 · Misión 1 · Nivel {n}", "estilo": "primeros", "escenas": E}
    json.dump(L, open(os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(E), 'escenas')
