# Ciencias Naturales Integradas I · Misiones 1 y 2: lección (ejemplo y práctica por pantalla), actividades, generales y examen.
# Las clases animadas NO se tocan. La carpeta que ya tenía cada nivel se mantiene.
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.dirname(__file__))
from armar import *
from lengua1_1_2 import MC, TF, ORD, UNI, CLA, TAP, MS, SA, KW, FB, ODD
RAIZ = os.path.join(os.path.dirname(__file__), '..', '..', '..')
def NUM(p, v, e, n='aplicar'): return {"t": "numeric", "p": p, "o": {}, "r": {"acepta": [v]}, "e": e, "n": n}

# ===================== MISIÓN 1 · Ciencia y método =====================
HIELO = [{'nombre': '¿La sal hace que el hielo se derrita más rápido?', 'hip': 'Si le ponemos sal a un cubito, entonces se derrite en menos tiempo.', 'ind': 'la sal', 'dep': 'el tiempo en derretirse', 'ctl': 'cubitos iguales, mismo plato y mismo lugar', 'a': ['🧂🧊', 'con sal', 9], 'b': ['🧊', 'sin sal', 16], 'u': 'min', 'conc': 'La hipótesis se confirma: con sal el cubito tardó menos.'}]
PAPEL = [{'nombre': '¿El tipo de papel influye en cuánta agua absorbe?', 'hip': 'Si el papel es de cocina, entonces absorbe más que el de cuaderno.', 'ind': 'el tipo de papel', 'dep': 'el agua absorbida', 'ctl': 'tiras del mismo tamaño y mismo tiempo en el agua', 'a': ['🧻💧', 'papel de cocina', 12], 'b': ['📄💧', 'hoja de cuaderno', 3], 'u': 'ml', 'conc': 'Se confirma: el papel de cocina absorbió mucha más agua.'}]
GTE = [{'nombre': 'Un chocolate caliente que se enfría', 'x': 'tiempo (min)', 'y': 'temperatura (°C)', 'series': [{'n': 'chocolate', 'pts': [[0, 70], [5, 55], [10, 45], [15, 38], [20, 33]]}], 'marcas': [[5, 55, 'baja rápido'], [20, 33, 'termina en 33 °C']], 'cierre': 'Al principio baja rápido y después cada vez más despacio.'},
       {'nombre': 'Un brote de poroto', 'x': 'días', 'y': 'altura (cm)', 'series': [{'n': 'brote', 'pts': [[0, 0], [3, 2], [6, 5], [9, 9], [12, 12]]}], 'marcas': [[12, 12, 'llega a 12 cm']], 'cierre': 'La altura aumenta en cada medición, aunque no siempre lo mismo.'}]

L1 = {
 '1': {'temas': [
  T('Observar con datos',
    m('marcar', rotulo='Caso', items=[
      {'nombre': 'La maceta', 'texto': '{{La planta está medio fea.|Es una impresión: <b>no dice qué cambió</b> ni cuánto.}} {{El lunes tenía 6 hojas verdes y el viernes, 4 verdes y 2 amarillas.|Es una <b>observación científica</b>: tiene cantidades y fechas.}}', 'inicio': 'Comparamos dos maneras de contar lo que se ve.', 'cierre': 'La segunda se puede comparar con la próxima medición.'},
      {'nombre': 'El charco', 'texto': '{{El charco se secó enseguida.|«Enseguida» puede significar cosas distintas para cada persona.}} {{Medía 40 cm de ancho a las 10 y desapareció a las 13.|Tiene <b>medida y horario</b>: otra persona puede revisarlo.}}', 'cierre': 'Anotar números evita discusiones sobre lo que pasó.'}]),
    m('elegir_x', consigna='Elegí la anotación que sirve como observación científica.', items=[
      {'cons': 'Sobre una vela encendida.', 'ops': ['A los 15 minutos la vela medía 2 cm menos', 'La vela se gastó bastante', 'La llama es muy linda'], 'ayuda': 'Buscá la que tiene medida y tiempo.'},
      {'cons': 'Sobre un pan guardado en una bolsa.', 'ops': ['Al cuarto día había tres manchas verdes', 'El pan quedó asqueroso', 'El pan se arruinó pronto'], 'ayuda': 'Elegí la que otra persona podría revisar.'}]),
    ('Observar', 'En ciencia, observar es mirar con atención los detalles de algo y dejar registrado lo que se ve.'),
    'Una buena observación dice qué cambió, cuánto cambió, dónde pasó y en cuánto tiempo. Las palabras como «mucho», «poco» o «rápido» no alcanzan, porque cada persona las entiende a su manera y después no se pueden comparar.',
    ['Anotá cantidades con su unidad.', 'Anotá cuándo y dónde miraste.', 'Separá lo que ves de lo que te gusta.']),
  T('La pregunta que se puede investigar',
    m('transformar', rotulo='Pregunta', items=[
      {'nombre': 'Las plantas', 'antes': '¿Cuál es la planta más linda?', 'pasos': [
        {'v': '¿Qué planta {{crece más}}?', 'txt': 'Cambiamos el gusto por algo que se puede <b>medir</b>.'},
        {'v': '¿Qué planta crece más {{en quince días}}?', 'txt': 'Agregamos en cuánto tiempo vamos a mirar.'},
        {'v': '¿{{La cantidad de agua}} influye en cuánto crece un poroto en quince días?', 'txt': 'Nombramos qué vamos a probar.'}], 'cierre': 'Ahora se puede responder haciendo un experimento.'}]),
    m('clasificar_x', consigna='¿Se puede responder observando o experimentando?', cajas=['Se puede investigar', 'Es un gusto u opinión'], cuantos=6, items=[
      ['¿La ropa oscura se calienta más al sol?', 0], ['¿Cuánto tarda en secarse una remera a la sombra?', 0], ['¿Una pelota inflada rebota más alto?', 0], ['¿Las semillas germinan sin luz?', 0],
      ['¿Qué estación del año es la mejor?', 1], ['¿Los caracoles son simpáticos?', 1], ['¿Qué color queda más elegante?', 1], ['¿Es aburrido mirar las estrellas?', 1]]),
    ('Pregunta investigable', 'Es una pregunta que se puede responder juntando datos, ya sea con observaciones o con un experimento.'),
    'Las preguntas sobre gustos u opiniones no tienen una medición que las resuelva. Muchas veces una pregunta de ese tipo se puede transformar: se cambia la palabra que valora por algo que se pueda contar o medir.',
    ['Se puede medir, contar u observar.', 'Dice qué se quiere averiguar.']),
  T('La hipótesis',
    m('oracion', items=[
      {'nombre': 'La pelota', 'partes': [['Si la pelota tiene más aire,', 'Lo que se cambia', 'La primera parte dice <b>qué vamos a modificar</b>.'], ['entonces rebotará más alto,', 'Lo que esperamos', 'La segunda anuncia el <b>resultado posible</b>.'], ['porque estará más firme al chocar con el piso.', 'La razón', 'La razón explica <b>por qué</b> pensamos eso.']], 'cierre': 'La hipótesis todavía no está comprobada: hay que ponerla a prueba.'}]),
    m('ordenar_x', consigna='Ordená los pasos de la investigación.', items=[
      {'lista': ['Observo que la ropa se seca distinto', 'Me pregunto si el viento influye', 'Propongo que con viento se secará antes', 'Cuelgo dos trapos iguales y mido el tiempo', 'Comparo los tiempos y concluyo']}]),
    ('Hipótesis', 'Es una respuesta posible a la pregunta investigable, escrita de manera que se pueda poner a prueba.'),
    'Suele escribirse con la forma «si…, entonces…», porque así queda claro qué se va a cambiar y qué se espera ver. Si los datos no la confirman, el trabajo sirvió igual: ahora sabemos que conviene proponer otra respuesta.',
    ['No es una pregunta: es una respuesta posible.', 'Tiene que poder comprobarse.'])],
  'recuerda': [
    R('Observar', 'Es mirar con atención y registrar los detalles de lo que pasa.', '4 hojas verdes y 2 amarillas'),
    R('Pregunta investigable', 'Es la que se puede responder juntando datos con observaciones o experimentos.', '¿El viento seca más rápido?'),
    R('Hipótesis', 'Es una respuesta posible a la pregunta que se puede poner a prueba.', 'Si hay viento, entonces seca antes'),
    R('Camino de la investigación', 'Observar, preguntar, proponer una hipótesis, experimentar y concluir.', 'de la ropa tendida a la conclusión')]},
 '2': {'temas': [
  T('Lo que se cambia y lo que se mide',
    m('experimento', items=HIELO),
    m('experimento_x', items=PAPEL),
    ('Variable', 'Una variable es cualquier cosa que puede cambiar en un experimento, como la temperatura, el agua o el tiempo.'),
    'La variable independiente es la que la persona cambia a propósito para probar su idea. La variable dependiente es la que después mide para ver qué efecto produjo ese cambio. Conviene tener claras las dos antes de empezar la prueba.',
    ['Independiente: la que cambio.', 'Dependiente: la que mido.']),
  T('Las variables que quedan iguales',
    m('esquema', items=[
      {'nombre': 'Velas y frascos', 'raiz': '¿El tamaño del frasco influye en cuánto dura una vela?', 'ramas': [
        ['Se cambia', ['el tamaño del frasco que la tapa'], 'Es la <b>variable independiente</b>.'],
        ['Se mide', ['los segundos que dura la llama'], 'Es la <b>variable dependiente</b>.'],
        ['Queda igual', ['el tipo de vela', 'el largo de la mecha', 'el momento de taparla'], 'Son las <b>variables controladas</b>.']], 'cierre': 'Si algo más cambiara, no sabríamos qué causó la diferencia.'}]),
    m('marcar_x', consigna='Tocá lo que tiene que quedar IGUAL en los dos casos.', items=[
      {'cons': '¿La temperatura del agua influye en cuánto tarda en teñirse con una gota de colorante?', 'texto': '[[cantidad de agua|1]] [[temperatura del agua|0]] [[tipo de vaso|1]] [[tiempo que tarda en teñirse|0]] [[cantidad de colorante|1]]'},
      {'cons': '¿La altura de la rampa influye en la distancia que recorre un autito?', 'texto': '[[el autito|1]] [[altura de la rampa|0]] [[el tipo de piso|1]] [[distancia recorrida|0]] [[la forma de soltarlo|1]]'}]),
    ('Variables controladas', 'Son las condiciones que se mantienen iguales en todas las pruebas para que no mezclen sus efectos.'),
    'El grupo control es el montaje que no recibe el cambio que se quiere estudiar. Sirve como punto de comparación: gracias a él podemos saber si el resultado se debe al cambio o si habría pasado de todos modos.',
    ['Controladas: iguales en todos los montajes.', 'Grupo control: sin el cambio, para comparar.']),
  T('Una sola variable por vez',
    m('capas', items=[
      {'nombre': 'Un experimento mal armado', 'texto': 'Para probar un abono, Ema pone una planta {{con abono|lo que quería probar|Este es el único cambio que debería haber.}}, {{al sol|otro cambio|La luz también es distinta y puede modificar el resultado.}} y {{con el doble de agua|otro cambio|El riego es una tercera diferencia.}}; la otra queda sin abono, a la sombra y con poca agua.', 'inicio': 'Marcamos todas las diferencias entre las dos plantas.', 'cierre': 'Con tres cambios juntos no se sabe qué hizo crecer a la planta.'}]),
    m('elegir_x', consigna='Elegí cómo corregir el experimento.', items=[
      {'cons': 'Teo compara dos jabones: uno con agua caliente y el otro con agua fría.', 'ops': ['Usar agua a la misma temperatura con los dos jabones', 'Cambiar también la cantidad de agua', 'Probar un solo jabón y no comparar'], 'ayuda': 'Solo tiene que cambiar el jabón.'},
      {'cons': 'Lola prueba si la luz influye, pero usa dos plantas de especies distintas.', 'ops': ['Usar dos plantas de la misma especie y tamaño', 'Regar más a la que no tiene luz', 'Cambiar además las macetas'], 'ayuda': 'Todo debe ser igual menos la luz.'}]),
    ('Experimento controlado', 'Es una prueba en la que se cambia una sola variable y las demás condiciones se mantienen iguales.'),
    'Cuando cambian dos cosas al mismo tiempo, cualquiera de ellas pudo producir el resultado y ya no hay forma de separarlas. Por eso, si queremos estudiar dos factores, hacemos dos experimentos distintos, uno para cada factor.',
    ['Un cambio por experimento.', 'Lo demás, siempre igual.'])],
  'recuerda': [
    R('Variable independiente', 'Es la que se cambia a propósito en el experimento.', 'la cantidad de sal'),
    R('Variable dependiente', 'Es la que se mide para ver el efecto del cambio.', 'los minutos en derretirse'),
    R('Variable controlada', 'Es la que se mantiene igual en todos los montajes.', 'el tamaño de los cubitos'),
    R('Grupo control', 'Es el montaje sin el cambio, que se usa para comparar.', 'el cubito sin sal')]},
 '3': {'temas': [
  T('Registrar cada medición',
    m('capas', items=[
      {'nombre': 'Una anotación completa', 'texto': '{{Martes, 11:20|cuándo|Permite saber el <b>momento</b> de la medición.}} — {{vaso 2, junto a la ventana|dónde|Indica de <b>qué montaje</b> es el dato.}} — {{temperatura del agua|qué se midió|Nombra la <b>magnitud</b>.}}: {{23 °C|valor y unidad|El número va siempre con su <b>unidad</b>.}}', 'cierre': 'Con esos cuatro datos, otra persona entiende la medición.'}]),
    m('completar_x', consigna='Completá cada registro con la unidad que corresponde.', items=[
      {'texto': 'Altura del brote: 7 [[cm/°C/g]]. Agua del riego: 50 [[ml/min/cm]].'},
      {'texto': 'Temperatura del patio: 19 [[°C/ml/cm]]. Tiempo de secado: 35 [[min/g/°C]].'},
      {'texto': 'Masa de la piedra: 120 [[g/min/ml]]. Largo de la sombra: 85 [[cm/g/°C]].'}]),
    ('Registro', 'Registrar es anotar cada medición en el mismo momento en que se hace, junto con su unidad.'),
    'Lo que no se anota enseguida se olvida o se recuerda mal. Un número solo tampoco sirve, porque doce puede significar centímetros, minutos o gramos. Conviene sumar la fecha, la hora y el montaje al que pertenece.',
    ['Anotar en el momento.', 'Poner siempre la unidad.']),
  T('La tabla ordena los datos',
    m('esquema', items=[
      {'nombre': 'Riego de un brote', 'cols': ['Día', 'Agua (ml)', 'Altura (cm)'], 'filas': [['1', '30', '2'], ['4', '30', '4'], ['7', '30', '7']], 'inicio': 'Cada columna lleva su <b>nombre y unidad</b> en el encabezado.', 'cierre': 'La unidad se escribe una vez arriba y vale para toda la columna.'}]),
    m('unir_x', consigna='Uní cada dato con la columna donde va.', items=[
      {'pares': [['Día de la medición', '12'], ['Temperatura (°C)', '24,5'], ['Agua (ml)', '150 mililitros de riego'], ['Altura (cm)', 'el tallo llegó a 9 centímetros']]}]),
    ('Tabla de datos', 'Es un cuadro que ordena las mediciones en filas y columnas para leerlas y compararlas con facilidad.'),
    'En el encabezado de cada columna se escribe qué se midió y en qué unidad. Así los casilleros quedan limpios, solo con números, y se puede recorrer una columna de arriba hacia abajo para ver cómo fue cambiando ese valor.',
    ['Encabezado: nombre y unidad.', 'Cada fila es una medición.']),
  T('El gráfico muestra el cambio',
    m('grafico', items=GTE),
    m('grafico_x', items=GTE),
    ('Gráfico de líneas', 'Es un dibujo que une puntos de datos para mostrar cómo cambia una variable a lo largo del tiempo.'),
    'Para que se entienda necesita un título, los dos ejes con nombre y unidad, y una escala pareja, es decir, saltos del mismo tamaño. Muestra de un vistazo cosas que en una tabla cuestan más: dónde sube, dónde baja y con qué rapidez.',
    ['Título y ejes con unidades.', 'Escala con saltos iguales.'])],
  'recuerda': [
    R('Registro', 'Es la anotación de cada medición en el momento, con su unidad.', '11:20, agua a 23 °C'),
    R('Tabla', 'Es un cuadro que ordena las mediciones en columnas con nombre y unidad.', 'Día | Altura (cm)'),
    R('Gráfico de líneas', 'Une puntos para mostrar cómo cambia algo con el tiempo.', 'una bebida que se enfría'),
    R('Escala pareja', 'Es la que usa saltos del mismo tamaño en cada eje.', '0, 5, 10, 15')]},
 '4': {'temas': [
  T('Las partes del informe',
    m('esquema', items=[
      {'nombre': 'Globos y levadura', 'raiz': 'Informe: la levadura y el azúcar', 'ramas': [
        ['Antes de experimentar', ['título', 'pregunta', 'hipótesis'], 'Se escriben <b>antes</b> de hacer la prueba.'],
        ['Cómo se hizo', ['materiales', 'procedimiento'], 'Permiten que <b>otra persona lo repita</b>.'],
        ['Qué pasó', ['resultados', 'conclusión'], 'Primero los datos y después la <b>respuesta</b>.']], 'cierre': 'El orden ayuda a que el lector siga el experimento.'}]),
    m('ordenar_x', consigna='Ordená las partes del informe de un experimento.', items=[
      {'lista': ['Título', 'Pregunta', 'Hipótesis', 'Materiales', 'Procedimiento', 'Resultados', 'Conclusión']}]),
    ('Informe de laboratorio', 'Es un texto que cuenta un experimento para que otra persona pueda entenderlo y repetirlo de la misma manera.'),
    'Cada parte responde algo distinto: qué se quería averiguar, qué se pensaba que iba a pasar, qué se usó, cómo se hizo, qué datos salieron y qué se concluye. Compartirlo permite que otros revisen si llegan al mismo resultado.',
    ['Pregunta e hipótesis van antes de la prueba.', 'Resultados y conclusión van después.']),
  T('Procedimiento y resultados',
    m('transformar', rotulo='Texto', items=[
      {'nombre': 'De un relato a un procedimiento', 'antes': 'Pusimos agua en unos vasos, echamos sal y miramos qué pasaba con los huevos.', 'pasos': [
        {'v': '1) {{Poner 250 ml de agua en dos vasos iguales.}}', 'txt': 'Cada paso va numerado y con su <b>medida</b>.'},
        {'v': '1) Poner 250 ml de agua en dos vasos iguales. 2) {{Disolver 4 cucharadas de sal en uno.}}', 'txt': 'Se dice exactamente qué se cambia.'},
        {'v': '1) Poner 250 ml de agua en dos vasos iguales. 2) Disolver 4 cucharadas de sal en uno. 3) {{Colocar un huevo en cada vaso y observar si flota.}}', 'txt': 'El último paso dice qué mirar.'}], 'cierre': 'Ahora cualquiera puede repetir la prueba igual.'}]),
    m('clasificar_x', consigna='¿En qué parte del informe va cada oración?', cajas=['Procedimiento', 'Resultados'], cuantos=6, items=[
      ['1) Cortar dos tiras de papel de 10 cm.', 0], ['2) Sumergir la punta de cada tira durante un minuto.', 0], ['3) Marcar hasta dónde subió el agua.', 0], ['Tapar el frasco y poner en marcha el cronómetro.', 0],
      ['En la tira de cocina el agua subió 6 cm.', 1], ['En la tira de cuaderno el agua subió 1 cm.', 1], ['La vela del frasco chico duró 8 segundos.', 1], ['La vela del frasco grande duró 21 segundos.', 1]]),
    ('Procedimiento y resultados', 'El procedimiento cuenta los pasos que se siguieron y los resultados muestran los datos que se obtuvieron.'),
    'El procedimiento se escribe como una receta: pasos numerados, en orden y con las cantidades. En los resultados van solamente los datos, en texto, en una tabla o en un gráfico, sin opiniones ni explicaciones, que quedan para el final.',
    ['Procedimiento: pasos numerados y medidas.', 'Resultados: datos sin opinar.']),
  T('La conclusión usa los datos',
    m('oracion', items=[
      {'nombre': 'El huevo', 'partes': [['El agua con sal hace que el huevo flote.', 'Respuesta', 'Primero se <b>responde la pregunta</b>.'], ['En el vaso con 4 cucharadas flotó y en el de agua sola se hundió.', 'Datos', 'Los <b>datos</b> sostienen la respuesta.'], ['La hipótesis se confirmó.', 'Hipótesis', 'Se dice si la <b>hipótesis</b> se confirmó o no.']], 'cierre': 'Una conclusión sin datos es solo una afirmación.'}]),
    m('elegir_x', consigna='Elegí la mejor conclusión.', items=[
      {'cons': 'La vela duró 8 s en el frasco chico y 21 s en el grande. Hipótesis: en el grande dura más.', 'ops': ['En el frasco grande duró 21 s y en el chico 8 s: la hipótesis se confirmó', 'El experimento nos salió muy bien a todos', 'Las velas se apagan cuando uno las tapa'], 'ayuda': 'Buscá respuesta, datos e hipótesis.'},
      {'cons': 'Con música el brote midió 6 cm y sin música, 6 cm. Hipótesis: con música crece más.', 'ops': ['Los dos midieron 6 cm: la hipótesis no se confirmó', 'La música ayuda, aunque los datos no lo muestren', 'Hay que cambiar los datos para que den bien'], 'ayuda': 'Los datos mandan, aunque no den lo esperado.'}]),
    ('Conclusión', 'Es la parte que responde la pregunta inicial apoyándose en los datos que se obtuvieron en el experimento.'),
    'También tiene que decir si la hipótesis se confirmó o no. Cuando no se confirma, se escribe igual y sin modificar los datos, porque ese resultado también enseña algo y puede dar origen a una pregunta nueva para investigar.',
    ['Responde la pregunta.', 'Usa datos y menciona la hipótesis.'])],
  'recuerda': [
    R('Informe', 'Es el texto que cuenta un experimento para que otra persona pueda repetirlo.', 'título, pregunta, hipótesis…'),
    R('Procedimiento', 'Son los pasos numerados y con medidas, como en una receta.', '1) Poner 250 ml de agua'),
    R('Resultados', 'Son los datos que se obtuvieron en el experimento, escritos sin opiniones personales.', 'flotó con sal, se hundió sin sal'),
    R('Conclusión', 'Es la parte que responde la pregunta con los datos y menciona la hipótesis.', 'la hipótesis se confirmó')]},
}

A1 = {
 '1': [
  TAP('Tocá las palabras que NO sirven en una observación científica porque no dicen cuánto.', ['La', 'espuma', 'subió', 'muchísimo', 'y', 'bajó', 'rapidito.'], [3, 6], 'Hay que reemplazarlas por una medida y un tiempo.'),
  MS('Elegí las DOS preguntas que se pueden investigar con un experimento.', ['¿Una cuchara de metal se calienta antes que una de madera?', '¿El agua con sal tarda más en congelarse?', '¿Qué merienda es la más rica?', '¿El invierno es más lindo que el verano?'], ['¿Una cuchara de metal se calienta antes que una de madera?', '¿El agua con sal tarda más en congelarse?'], 'Las otras dos dependen del gusto.'),
  ORD('Ordená lo que hizo Julia para investigar.', ['Notó que una banana se puso negra antes que otra', 'Se preguntó si el calor influía', 'Supuso que con calor maduraría más rápido', 'Dejó una en un lugar cálido y otra en uno fresco', 'Comparó cómo quedaron y sacó una conclusión'], 'Observación, pregunta, hipótesis, experimento y conclusión.'),
  KW('Pregunta: ¿el viento influye en cuánto tarda en secarse un trapo? Escribí una hipótesis.', 'Usá la forma «si…, entonces…».', [['si '], ['entonces'], ['viento', 'ventilador', 'aire'], ['seca', 'secará', 'secar', 'seco']], 4, 'Ejemplo: Si el trapo recibe viento, entonces se seca más rápido.')],
 '2': [
  UNI('¿La cantidad de pasajeros influye en cuánto frena un carrito de juguete? Uní.', [('Variable independiente', 'cuántos muñecos lleva el carrito'), ('Variable dependiente', 'los centímetros que tarda en frenar'), ('Variable controlada', 'el mismo piso en todas las pruebas'), ('Grupo control', 'el carrito sin muñecos')], 'Cambia, se mide, queda igual y sirve para comparar.'),
  FB('Completá: en un experimento, la variable que cambio a propósito es la ___ y la que mido es la ___.', [['independiente', 'variable independiente'], ['dependiente', 'variable dependiente']], 'La dependiente muestra el efecto.'),
  MC('Iván quiere saber si el tipo de tierra influye en el crecimiento. Usa dos tierras, pero riega más una maceta. ¿Cuál es el error?', ['Cambia dos variables a la vez: la tierra y el riego', 'Usa dos macetas en lugar de una sola', 'Mide el crecimiento de las dos plantas'], 'Cambia dos variables a la vez: la tierra y el riego', 'Así no se sabe qué causó la diferencia.', 'error'),
  CLA('¿La forma del recipiente influye en cuánto tarda en evaporarse el agua? Clasificá.', ['Se cambia', 'Se mide', 'Queda igual'], [('La forma del recipiente', 'Se cambia'), ('Los días que tarda en evaporarse', 'Se mide'), ('La cantidad de agua inicial', 'Queda igual'), ('El lugar donde se dejan', 'Queda igual')], 'Solo una cosa cambia a propósito.', 'analizar')],
 '3': [
  NUM('En la tabla, el brote medía 4 cm el día 5 y 11 cm el día 12. ¿Cuántos centímetros creció?', 7, 'Se resta 4 a 11.'),
  MS('Un gráfico no tiene nombres en los ejes y su escala va 0, 5, 6, 20. Elegí las DOS correcciones.', ['Escribir en cada eje qué se midió y su unidad', 'Usar saltos iguales en la escala', 'Borrar los puntos medidos', 'Cambiar los datos para que quede una recta'], ['Escribir en cada eje qué se midió y su unidad', 'Usar saltos iguales en la escala'], 'Los datos no se tocan.', 'error'),
  UNI('Uní cada situación con lo que conviene hacer.', [('Acabo de leer el termómetro', 'Anotar el valor y la unidad enseguida'), ('Tengo muchas mediciones sueltas', 'Ordenarlas en una tabla'), ('Quiero ver cómo cambió con las horas', 'Hacer un gráfico de líneas'), ('Escribí «15» sin nada más', 'Agregar qué se midió y en qué unidad')], 'Primero registrar, después ordenar y representar.'),
  SA('Una tabla registra la temperatura cada 3 minutos, empezando en el minuto 0. ¿En qué minuto se hace la quinta medición?', ['12', 'doce', 'minuto 12'], '0, 3, 6, 9 y 12.')],
 '4': [
  CLA('Ubicá cada fragmento en la parte del informe que corresponde.', ['Hipótesis', 'Materiales', 'Conclusión'], [('Si el vaso está tapado, entonces el agua se evaporará menos', 'Hipótesis'), ('Dos vasos iguales, agua, una tapa y una regla', 'Materiales'), ('Una regla y un marcador', 'Materiales'), ('El vaso tapado perdió menos agua: la hipótesis se confirmó', 'Conclusión')], 'La suposición, lo que se usó y la respuesta final.', 'analizar'),
  MC('En «Resultados», Nico escribió: «Fue re divertido y creo que ganó el vaso tapado». ¿Cómo lo mejorarías?', ['Poniendo cuánta agua quedó en cada vaso, sin opinar', 'Agregando cuánto le gustó cada parte', 'Pasando esa oración al título'], 'Poniendo cuánta agua quedó en cada vaso, sin opinar', 'En resultados van los datos.', 'error'),
  TF('Si los datos no confirman la hipótesis, conviene cambiarlos antes de entregar el informe.', 'Falso', 'Los datos no se cambian: se informa que no se confirmó.', 'analizar'),
  KW('La planta regada tiene 10 cm y la que no se regó, 3 cm. Hipótesis: con riego crece más. Escribí la conclusión.', 'Incluí los dos datos y decí si la hipótesis se confirmó.', [['10'], ['3'], ['confirm']], 3, 'Ejemplo: La planta regada llegó a 10 cm y la otra a 3 cm: la hipótesis se confirmó.')],
 '5': [
  ODD('Tres son preguntas investigables y una no. ¿Cuál es la intrusa?', ['¿Qué mascota es la más tierna?', '¿La miel fluye más lento que el agua?', '¿Un papel mojado pesa más que uno seco?', '¿El pan se pone duro antes al aire libre?'], '¿Qué mascota es la más tierna?', 'La ternura es una opinión.'),
  UNI('Experimento de la vela y los frascos: uní cada frase con su nombre.', [('¿El tamaño del frasco influye en lo que dura la llama?', 'Pregunta'), ('Si el frasco es más grande, entonces la llama dura más', 'Hipótesis'), ('1) Encender la vela. 2) Taparla. 3) Contar los segundos', 'Procedimiento'), ('Chico: 7 s. Grande: 19 s', 'Resultados')], 'Cada frase cumple una función en el informe.'),
  CLA('¿La temperatura influye en cuánto tarda en inflarse una masa con levadura? Clasificá.', ['Se cambia o se mide', 'Queda igual'], [('La temperatura del lugar', 'Se cambia o se mide'), ('La cantidad de harina', 'Queda igual'), ('Los minutos que tarda en duplicar su tamaño', 'Se cambia o se mide'), ('La cantidad de levadura', 'Queda igual')], 'Las controladas no cambian.', 'analizar'),
  NUM('Un té estaba a 76 °C y quince minutos después, a 49 °C. ¿Cuántos grados bajó?', 27, 'Se resta 49 a 76.')],
}

E1 = [
 [1, MC('¿Cuál de estas anotaciones es una observación científica?', ['El globo midió 12 cm de ancho a los 5 minutos', 'El globo se infló un montón', 'El globo quedó muy gracioso'], 'El globo midió 12 cm de ancho a los 5 minutos', 'Tiene medida y tiempo.')],
 [1, TF('«¿Qué deporte es el más entretenido?» es una pregunta investigable.', 'Falso', 'Depende del gusto de cada persona.')],
 [1, KW('Pregunta: ¿el tamaño de las hojas de un barrilete influye en cuánto vuela? Escribí una hipótesis.', 'Usá «si…, entonces…».', [['si '], ['entonces']], 2, 'Ejemplo: Si el barrilete es más grande, entonces vuela más tiempo.')],
 [2, UNI('¿El color de un envase influye en cuánto se calienta el agua al sol? Uní.', [('Independiente', 'el color del envase'), ('Dependiente', 'la temperatura del agua'), ('Controlada', 'la cantidad de agua')], 'Cambia, se mide y queda igual.')],
 [2, MC('¿Para qué sirve el grupo control?', ['Para comparar con el montaje que recibe el cambio', 'Para cambiar más variables a la vez', 'Para repetir la hipótesis con otras palabras'], 'Para comparar con el montaje que recibe el cambio', 'Es el punto de referencia.', 'recordar')],
 [2, TF('En un experimento controlado se cambia una sola variable por vez.', 'Verdadero', 'Así se sabe qué produjo el efecto.')],
 [3, NUM('Una sombra medía 34 cm a las 10 y 19 cm a las 12. ¿Cuántos centímetros se acortó?', 15, '34 menos 19 son 15.')],
 [3, FB('Completá: en el encabezado de cada columna de una tabla van el nombre y la ___.', [['unidad', 'unidad de medida']], 'Así los casilleros quedan solo con números.', 'recordar')],
 [3, MC('Querés mostrar cómo cambió la temperatura del patio durante el día. ¿Qué conviene?', ['Un gráfico de líneas con los ejes rotulados', 'Una lista de adjetivos sobre el clima', 'Un dibujo del patio sin ningún dato'], 'Un gráfico de líneas con los ejes rotulados', 'Muestra la evolución.')],
 [4, ORD('Ordená estas partes del informe.', ['Pregunta', 'Hipótesis', 'Procedimiento', 'Resultados', 'Conclusión'], 'Primero lo que se quiere saber y al final la respuesta.')],
 [4, MC('¿Para qué se escribe el procedimiento con pasos numerados y medidas?', ['Para que otra persona pueda repetir el experimento igual', 'Para que el informe parezca más largo', 'Para no tener que mostrar los resultados'], 'Para que otra persona pueda repetir el experimento igual', 'Funciona como una receta.', 'recordar')],
 [4, MS('Un compañero escribió la conclusión «Salió todo bien». Elegí las DOS cosas que le faltan.', ['Los datos que se obtuvieron', 'Decir si la hipótesis se confirmó', 'Contar si se divirtió', 'Copiar la lista de materiales'], ['Los datos que se obtuvieron', 'Decir si la hipótesis se confirmó'], 'La conclusión responde con datos.', 'error')],
 [4, CLA('Clasificá cada oración del informe.', ['Resultados', 'Conclusión'], [('El cubito al sol duró 7 minutos', 'Resultados'), ('El cubito a la sombra duró 18 minutos', 'Resultados'), ('El calor acelera el derretimiento y la hipótesis se confirmó', 'Conclusión')], 'Los datos van aparte de la respuesta.', 'analizar')],
]

# ===================== MISIÓN 2 · El laboratorio y la seguridad =====================
L2 = {
 '1': {'temas': [
  T('Instrumentos para medir',
    m('instrumento', instrumentos=['probeta', 'termometro', 'balanza', 'regla']),
    m('instrumento_x', instrumentos=['probeta', 'termometro', 'balanza', 'regla']),
    ('Medir', 'Medir es comparar una cantidad con una unidad, usando el instrumento que corresponde a esa magnitud.'),
    'La probeta mide el volumen de los líquidos, la balanza mide la masa, el termómetro la temperatura y la regla la longitud. Para medir el tiempo se usa el cronómetro. Antes de leer hay que mirar la escala y la unidad.',
    ['Probeta: mililitros.', 'Balanza: gramos.', 'Termómetro: grados Celsius.']),
  T('Instrumentos para contener y calentar',
    m('esquema', items=[
      {'nombre': 'La mesada', 'raiz': 'Contener, mezclar y calentar', 'ramas': [
        ['Contener', ['vaso de precipitado', 'tubo de ensayo', 'matraz'], 'Cada recipiente conviene para una <b>cantidad y un uso</b>.'],
        ['Calentar', ['mechero'], 'El <b>mechero</b> da calor con una llama.'],
        ['Sostener', ['gradilla'], 'La <b>gradilla</b> mantiene parados los tubos.']], 'cierre': 'Elegir bien el recipiente evita derrames.'}]),
    m('unir_x', consigna='Uní cada instrumento con su función.', items=[
      {'pares': [['Tubo de ensayo', 'mezclar cantidades muy chicas'], ['Matraz', 'agitar sin que salpique'], ['Gradilla', 'sostener los tubos parados'], ['Mechero', 'dar calor con una llama'], ['Vaso de precipitado', 'contener y calentar líquidos']]}]),
    ('Material de laboratorio', 'Son los recipientes y soportes que permiten guardar, mezclar, calentar y sostener las sustancias con seguridad.'),
    'El vaso de precipitado tiene marcas, aunque son aproximadas. El matraz es ancho abajo y angosto arriba, por eso se puede mover sin que el líquido salte. El tubo de ensayo sirve para poca cantidad y se apoya siempre en la gradilla.',
    ['Matraz: para agitar.', 'Gradilla: para sostener tubos.']),
  T('Ver lo pequeño y elegir bien',
    m('tamanos'),
    m('elegir_x', consigna='Elegí el instrumento adecuado para cada tarea.', items=[
      {'cons': 'Mirar las células de una capa fina de cebolla.', 'ops': ['Microscopio', 'Lupa', 'Regla'], 'ayuda': 'Las células no se distinguen a simple vista.'},
      {'cons': 'Observar mejor las nervaduras de una hoja.', 'ops': ['Lupa', 'Cronómetro', 'Probeta'], 'ayuda': 'Alcanza con aumentar unas pocas veces.'},
      {'cons': 'Medir con precisión 35 ml de agua.', 'ops': ['Probeta', 'Vaso de precipitado', 'Tubo de ensayo'], 'ayuda': 'Buscá el de marcas más precisas.'}]),
    ('Lupa y microscopio', 'La lupa aumenta unas pocas veces lo que miramos y el microscopio puede aumentarlo cientos de veces.'),
    'La lupa alcanza cuando queremos agrandar detalles que ya distinguíamos, como las patas de una hormiga. En cambio, para estudiar seres o partes invisibles para nuestros ojos hace falta un equipo mucho más potente. Antes de elegir conviene pensar el tamaño del objeto y la precisión necesaria.',
    ['Lupa: detalles pequeños.', 'Microscopio: células y microorganismos.'])],
  'recuerda': [
    R('Probeta', 'Es el instrumento angosto que mide con precisión el volumen de un líquido.', '35 ml de agua'),
    R('Balanza', 'Es el instrumento que se usa para medir la masa de un cuerpo.', '120 g de arena'),
    R('Matraz y gradilla', 'El matraz sirve para agitar y la gradilla sostiene los tubos.', 'mezclar sin salpicar'),
    R('Microscopio', 'Es el instrumento que aumenta cientos de veces y permite ver las células.', 'la capa de una cebolla')]},
 '2': {'temas': [
  T('Protegerse y trabajar con cuidado',
    m('marcar', rotulo='Escena', items=[
      {'nombre': 'La mesa de Bianca', 'texto': '{{Bianca trabaja con el pelo suelto.|<b>Riesgo</b>: el pelo puede tocar la llama o una sustancia.}} {{Tiene puestas las antiparras.|<b>Bien</b>: protegen los ojos de salpicaduras.}} {{Dejó un paquete de galletitas sobre la mesada.|<b>Riesgo</b>: en el laboratorio no se come, porque la comida se puede contaminar.}} {{Usa guardapolvo.|<b>Bien</b>: cuida la ropa y la piel.}}', 'inicio': 'Revisamos la escena frase por frase.', 'cierre': 'Antes de empezar hay que atarse el pelo y guardar la comida.'}]),
    m('clasificar_x', consigna='¿Es una acción segura o peligrosa?', cajas=['Segura', 'Peligrosa'], cuantos=6, items=[
      ['Leer la etiqueta antes de abrir un frasco', 0], ['Atarse el pelo antes de encender el mechero', 0], ['Oler abanicando el vapor con la mano', 0], ['Caminar despacio entre las mesadas', 0],
      ['Probar un polvo para saber si es azúcar', 1], ['Acercar la nariz a la boca del frasco', 1], ['Tomar agua en un vaso del laboratorio', 1], ['Jugar a las corridas junto a la mesada', 1]]),
    ('Normas de seguridad', 'Son las reglas que se cumplen en el laboratorio para cuidar el cuerpo propio y el de los compañeros.'),
    'Los ojos se protegen con antiparras, la ropa y la piel con guardapolvo, y las manos con guantes cuando hace falta. No se come, no se bebe y no se prueba nada. Para oler una sustancia se abanica el aire con la mano desde lejos.',
    ['Antiparras, guardapolvo y pelo atado.', 'No comer, beber ni probar.']),
  T('Las señales de las etiquetas',
    m('esquema', items=[
      {'nombre': 'Cuatro pictogramas', 'cols': ['Dibujo', 'Significa', 'Cuidado'], 'filas': [['🔥 Llama', 'Inflamable', 'Lejos del fuego'], ['☠️ Calavera', 'Tóxico', 'No tocar ni oler'], ['🧪 Mano corroída', 'Corrosivo', 'Quema la piel'], ['💥 Explosión', 'Explosivo', 'No golpear ni calentar']], 'inicio': 'Cada <b>pictograma</b> tiene borde rojo y avisa un peligro.', 'cierre': 'La señal se mira antes de tocar el envase.'}]),
    m('unir_x', consigna='Uní cada envase con el cuidado que necesita.', items=[
      {'pares': [['Tiene una llama', 'mantenerlo lejos del mechero'], ['Tiene una calavera', 'no tocarlo ni aspirar su vapor'], ['Tiene una mano corroída', 'evitar que salpique la piel'], ['Tiene una explosión', 'no golpearlo ni acercarle calor']]}]),
    ('Pictogramas de peligro', 'Son dibujos con borde rojo en las etiquetas que avisan qué riesgo tiene la sustancia del envase.'),
    'La llama indica que puede prenderse fuego, la calavera que es tóxica, la mano dañada que es corrosiva y la figura que estalla que puede explotar. Si un envase no tiene etiqueta, no se usa y se avisa al adulto responsable del laboratorio.',
    ['Mirar la etiqueta primero.', 'Sin etiqueta, no se usa.']),
  T('Qué hacer ante un accidente',
    m('transformar', rotulo='Caso', items=[
      {'nombre': 'Una salpicadura', 'antes': 'A Dante le salpicó una sustancia en el brazo.', 'pasos': [
        {'v': 'Dante {{avisa enseguida}} a la profesora.', 'txt': 'Avisar permite <b>actuar rápido</b>.'},
        {'v': 'Dante avisa y {{se lava el brazo con mucha agua}}.', 'txt': 'El agua abundante arrastra la sustancia.'},
        {'v': 'Dante avisa, se lava y {{muestra qué frasco estaba usando}}.', 'txt': 'La etiqueta ayuda a saber qué más hacer.'}], 'cierre': 'Ocultar un accidente puede empeorarlo.'}]),
    m('ordenar_x', consigna='Se rompió un tubo de ensayo. Ordená qué hacer.', items=[
      {'lista': ['Frenar y alejar las manos de los vidrios', 'Avisar al adulto a cargo', 'Esperar mientras se despeja la zona', 'El adulto junta los vidrios con una escoba y los descarta']}]),
    ('Ante un accidente', 'Cuando algo se rompe, se derrama o alguien se lastima, lo primero es avisar al adulto a cargo.'),
    'Cuando el problema llega al cuerpo, la persona afectada pone la zona bajo un chorro de agua durante varios minutos y otra busca ayuda. Los restos de vidrio quedan para el adulto, que usa elementos de limpieza. Contarlo, aunque haya sido un descuido propio, cuida al grupo entero.',
    ['Avisar enseguida.', 'Lavar con mucha agua.'])],
  'recuerda': [
    R('Protección', 'Se usan antiparras, guardapolvo y guantes cuando hacen falta, con el pelo atado.', 'antes de encender el mechero'),
    R('Oler con cuidado', 'Se abanica el vapor con la mano, sin acercar la nariz.', 'frasco a distancia'),
    R('Pictograma', 'Es un dibujo con borde rojo en la etiqueta que avisa un peligro.', 'llama: inflamable'),
    R('Accidente', 'Se avisa enseguida y, si toca la piel, se lava con agua.', 'nunca esconderlo')]},
 '3': {'temas': [
  T('La apreciación de un instrumento',
    m('instrumento', instrumentos=['regla', 'probeta']),
    m('completar_x', consigna='Completá con la apreciación correcta.', items=[
      {'texto': 'En una regla común, la menor división vale [[1 mm/1 cm/1 m]].'},
      {'texto': 'Si una probeta tiene rayitas cada 2 ml, su apreciación es de [[2 ml/10 ml/20 ml]].'},
      {'texto': 'Un termómetro con una marca cada medio grado aprecia [[0,5 °C/5 °C/1 °C]].'}]),
    ('Apreciación', 'Es la menor medida que un instrumento puede marcar, es decir, lo que vale la división más chica.'),
    'Toda medición tiene un margen de duda que se llama incertidumbre. Depende del instrumento, de la persona que mide y de la forma de hacerlo. Un instrumento con divisiones más pequeñas permite lecturas más finas, aunque nunca perfectas.',
    ['Mirar cuánto vale cada rayita.', 'Ninguna medida es exacta del todo.']),
  T('Cómo se escribe el resultado',
    m('capas', items=[
      {'nombre': 'El largo de una llave', 'texto': '{{5,7|valor|Es el <b>número que leímos</b> en el instrumento.}} {{± 0,1|incertidumbre|Es el <b>margen de duda</b> de la medición.}} {{cm|unidad|Dice <b>en qué unidad</b> está expresado.}}', 'cierre': 'El largo está entre 5,6 y 5,8 cm.'}]),
    m('elegir_x', consigna='Elegí entre qué valores está la medida.', items=[
      {'cons': '18 ± 1 °C', 'ops': ['entre 17 y 19 °C', 'entre 18 y 19 °C', 'entre 8 y 28 °C'], 'ayuda': 'Restá y sumá la incertidumbre.'},
      {'cons': '250 ± 5 g', 'ops': ['entre 245 y 255 g', 'entre 250 y 255 g', 'entre 200 y 300 g'], 'ayuda': 'El margen va hacia los dos lados.'},
      {'cons': '9,4 ± 0,1 cm', 'ops': ['entre 9,3 y 9,5 cm', 'entre 9,4 y 9,5 cm', 'entre 8,4 y 10,4 cm'], 'ayuda': 'Sumá y restá una décima.'}]),
    ('Resultado de una medición', 'Se escribe el valor leído, el signo más menos, la incertidumbre y la unidad en la que se midió.'),
    'El signo «±» indica que el valor real puede estar un poco por debajo o un poco por encima del número leído. Para conocer los extremos se resta y se suma la incertidumbre. Sin la unidad, el resultado queda incompleto y no se entiende.',
    ['Valor ± incertidumbre.', 'La unidad no se omite.']),
  T('Promediar y leer de frente',
    m('oracion', items=[
      {'nombre': 'La caída de un papel', 'partes': [['Tres tiempos: 6 s, 7 s y 8 s.', 'Mediciones', 'Medimos <b>tres veces</b> lo mismo.'], ['6 + 7 + 8 = 21', 'Suma', 'Primero <b>sumamos</b> todos los valores.'], ['21 ÷ 3 = 7', 'División', 'Después <b>dividimos</b> por la cantidad de mediciones.'], ['El promedio es 7 segundos.', 'Resultado', 'El resultado lleva su <b>unidad</b>.']], 'cierre': 'El promedio queda entre el valor más chico y el más grande.'}]),
    m('media_moda_mediana', que='media'),
    ('Promedio', 'Es el resultado de sumar todas las mediciones y dividir esa suma por la cantidad de veces que se midió.'),
    'Repetir una medición y promediar ayuda a compensar las pequeñas diferencias entre un intento y otro. También hay que evitar el error de paralaje, que aparece cuando se mira la escala en diagonal. Los ojos tienen que quedar a la altura de la marca.',
    ['Medir varias veces.', 'Mirar de frente la escala.'])],
  'recuerda': [
    R('Incertidumbre', 'Es el margen de duda que tiene cualquier medición, aunque se haga con cuidado.', '± 0,1 cm'),
    R('Apreciación', 'Es el valor que tiene la división más chica marcada en un instrumento.', '1 mm en una regla común'),
    R('Promedio', 'Es el resultado de sumar las medidas y dividir por la cantidad que se tomó.', '(8 + 9 + 10) ÷ 3 = 9'),
    R('Error de paralaje', 'Es la equivocación que aparece al leer una escala mirándola en diagonal.', 'ojos a la altura de la marca')]},
 '4': {'temas': [
  T('El Sistema Internacional y sus prefijos',
    m('escalera_unidades', magnitud='longitud'),
    m('convertir_unidades', magnitud='longitud'),
    ('Sistema Internacional', 'Es el conjunto de unidades que usan los científicos de todo el mundo para poder comunicar y comparar mediciones.'),
    'Gracias a ese acuerdo, un resultado obtenido en un país se entiende en cualquier otro. Longitud, masa, tiempo y temperatura tienen cada una su unidad principal. Cuando una cantidad es muy grande o muy chica, se le antepone un prefijo, que indica por cuánto hay que multiplicar o dividir.',
    ['kilo: mil veces.', 'centi: la centésima parte.', 'mili: la milésima parte.']),
  T('Potencias de 10',
    m('transformar', rotulo='Potencia', items=[
      {'nombre': 'Exponente positivo', 'antes': '10⁴', 'pasos': [
        {'v': '{{10 × 10 × 10 × 10}}', 'txt': 'El exponente 4 pide <b>cuatro factores</b> iguales a diez.'},
        {'v': '10 × 10 × 10 × 10 = {{10 000}}', 'txt': 'El resultado tiene <b>cuatro ceros</b>.'}], 'cierre': 'Con exponente positivo, el exponente cuenta los ceros.'},
      {'nombre': 'Exponente negativo', 'antes': '10⁻³', 'pasos': [
        {'v': '{{1 ÷ (10 × 10 × 10)}}', 'txt': 'El signo menos indica que <b>se divide</b>.'},
        {'v': '1 ÷ 1000 = {{0,001}}', 'txt': 'Queda una <b>milésima</b>.'}], 'cierre': 'Un exponente negativo da un número positivo menor que 1.'}]),
    m('potencias10_x'),
    ('Potencia de 10', 'Es una forma corta de escribir cuántas veces se multiplica el número diez por sí mismo.'),
    'Con exponente positivo, el número indica la cantidad de ceros: diez a la tercera es mil. Con exponente negativo se trata de partes de la unidad: diez a la menos uno es una décima y diez a la menos dos es una centésima.',
    ['10³ = 1000.', '10⁻² = 0,01.']),
  T('Notación científica',
    m('notacion_cientifica'),
    m('notacion'),
    ('Notación científica', 'Es una forma de escribir un número como otro entre uno y diez, multiplicado por una potencia de diez.'),
    'El exponente indica cuántos lugares se corrió la coma. En los números grandes el exponente es positivo, y en los números positivos menores que uno es negativo. Sirve para trabajar con distancias enormes o tamaños diminutos sin escribir muchos ceros.',
    ['Número grande: exponente positivo.', 'Menor que 1: exponente negativo.'])],
  'recuerda': [
    R('Unidades básicas', 'Metro, kilogramo, segundo y kelvin son unidades del Sistema Internacional.', 'm, kg, s, K'),
    R('Prefijos', 'Son las partes que se agregan a una unidad para indicar múltiplos o fracciones.', '1 km = 1000 m'),
    R('Potencia de 10', 'Es una forma corta de escribir las multiplicaciones o divisiones repetidas por diez.', '10³ = 1000'),
    R('Notación científica', 'Es la escritura de un número entre uno y diez por una potencia de diez.', '4,5 × 10⁴')]},
}

A2 = {
 '1': [
  CLA('Ordená el material de la mesada según para qué se usa.', ['Sirve para medir', 'Sirve para contener o sostener'], [('Cronómetro', 'Sirve para medir'), ('Matraz', 'Sirve para contener o sostener'), ('Balanza', 'Sirve para medir'), ('Gradilla', 'Sirve para contener o sostener')], 'Medir entrega un número con su unidad.'),
  MC('Para preparar una mezcla, Sol midió 40 ml de agua con las marcas de un vaso de precipitado, pero necesitaba precisión. ¿Qué le dirías?', ['Que use una probeta, porque sus marcas son más precisas', 'Que use un tubo de ensayo sin marcas', 'Que calcule el volumen a ojo'], 'Que use una probeta, porque sus marcas son más precisas', 'Las marcas del vaso son aproximadas.', 'error'),
  FB('Para la práctica de hoy, la masa de arena se mide con una ___ y la temperatura del agua, con un ___.', [['balanza'], ['termómetro', 'termometro']], 'Cada magnitud tiene su instrumento.', 'aplicar'),
  MS('Elegí las DOS cosas para las que hace falta un microscopio.', ['Ver células de una hoja', 'Observar bacterias', 'Contar las patas de un perro', 'Leer el título de un libro'], ['Ver células de una hoja', 'Observar bacterias'], 'No se distinguen a simple vista.')],
 '2': [
  TAP('Tocá las dos frases que muestran una conducta peligrosa.', ['Lisandro se pone las antiparras.', 'Después prueba el líquido para reconocerlo.', 'Lee la etiqueta del frasco.', 'Al final sale corriendo con un tubo en la mano.'], [1, 3], 'Probar y correr con material son riesgos.') | {'o': {'segmentos': ['Lisandro se pone las antiparras.', 'Después prueba el líquido para reconocerlo.', 'Lee la etiqueta del frasco.', 'Al final sale corriendo con un tubo en la mano.'], 'modo': 'lineas'}},
  UNI('Uní cada elemento con lo que protege.', [('Antiparras', 'los ojos'), ('Guardapolvo', 'la ropa y la piel del cuerpo'), ('Guantes', 'las manos')], 'Cada elemento cuida una parte.', 'aplicar'),
  ODD('Tres envases no se deben acercar a una llama por lo que dice su aviso. ¿Cuál es el frasco que no tiene un pictograma de peligro?', ['Un frasco rotulado «agua destilada», sin dibujos de peligro', 'Un frasco con el dibujo de una llama', 'Un frasco con el dibujo de una explosión', 'Un frasco rotulado «inflamable»'], 'Un frasco rotulado «agua destilada», sin dibujos de peligro', 'Los otros avisan que el calor es un riesgo.'),
  KW('A una compañera le entró una gota de una sustancia en el ojo. ¿Qué hay que hacer?', 'Nombrá las dos acciones principales.', [['avis', 'llam', 'cont', 'pedir ayuda', 'pido ayuda'], ['agua']], 2, 'Se avisa enseguida y se lava con mucha agua.')],
 '3': [
  NUM('Midieron cuatro veces el tiempo de caída de una hoja: 3 s, 5 s, 4 s y 4 s. ¿Cuál es el promedio en segundos?', 4, 'La suma es 16 y se divide por 4.'),
  MC('Fran anotó «el volumen es 60 ± 2». ¿Qué le falta?', ['La unidad, por ejemplo ml', 'Un dibujo de la probeta', 'El nombre de quien midió dentro del número'], 'La unidad, por ejemplo ml', 'Sin unidad el resultado está incompleto.', 'error'),
  CLA('¿Cada acción mejora la medición o puede empeorarla?', ['Mejora', 'Empeora'], [('Leer con los ojos a la altura de la marca', 'Mejora'), ('Mirar la probeta desde arriba y en diagonal', 'Empeora'), ('Medir tres veces y promediar', 'Mejora'), ('Apoyar la regla corrida respecto del cero', 'Empeora')], 'Pensá qué hace la lectura más confiable.', 'analizar'),
  FB('El largo de un cajón se anotó como 30 ± 2 cm, así que el valor real está entre ___ cm y ___ cm.', [['28', 'veintiocho'], ['32', 'treinta y dos']], 'Se resta y se suma 2.')],
 '4': [
  UNI('Un equipo anota el largo, la masa, la duración y la temperatura: uní cada magnitud con su unidad básica.', [('Longitud', 'metro'), ('Masa', 'kilogramo'), ('Tiempo', 'segundo'), ('Temperatura', 'kelvin')], 'Son unidades que se usan en todo el mundo.', 'aplicar'),
  NUM('Para cortar un cable de 4 m, Joaquín necesita pasar esa medida a milímetros. ¿Cuántos son?', 4000, 'Cada metro tiene 1000 mm.'),
  ORD('Ordená de menor a mayor.', ['10⁻³', '10⁻¹', '10⁰', '10²'], 'Cuanto mayor es el exponente, mayor es el valor.', 'analizar'),
  MC('Mora escribió 52 000 como 52 × 10³ y le pidieron notación científica. ¿Cómo se corrige?', ['5,2 × 10⁴', '0,52 × 10⁵', '5,2 × 10⁻⁴'], '5,2 × 10⁴', 'El primer número debe estar entre 1 y 10.', 'error')],
 '5': [
  UNI('Antes de la práctica, uní cada necesidad con lo que vas a usar.', [('Saber cuántos mililitros hay', 'probeta'), ('Cuidar los ojos', 'antiparras'), ('Tomar el tiempo', 'cronómetro'), ('Dejar parados los tubos', 'gradilla')], 'Instrumentos y protección trabajan juntos.'),
  ORD('Ordená cómo medir líquido con una probeta de forma segura.', ['Ponerse las antiparras', 'Apoyar la probeta en una superficie plana', 'Verter el líquido despacio', 'Poner los ojos a la altura de la marca y leer', 'Anotar el valor con su unidad'], 'Primero protegerse y al final registrar.'),
  MS('Un frasco tiene el dibujo de una llama y hay un mechero encendido. Elegí las DOS decisiones correctas.', ['Alejar el frasco del mechero', 'Avisar al adulto a cargo', 'Calentar el frasco para probar', 'Quitarle la etiqueta'], ['Alejar el frasco del mechero', 'Avisar al adulto a cargo'], 'La llama indica que es inflamable.', 'analizar'),
  NUM('Tres lecturas de un termómetro dieron 21 °C, 23 °C y 22 °C. ¿Cuál es el promedio?', 22, '66 dividido 3 es 22.')],
}

E2 = [
 [1, UNI('Uní cada instrumento de la mesada con la magnitud que mide.', [('Probeta', 'volumen'), ('Balanza', 'masa'), ('Cronómetro', 'tiempo')], 'Cada magnitud tiene el suyo.', 'aplicar')],
 [1, MC('Tenés que agitar con fuerza una mezcla de agua y sal sin que salpique. ¿Qué recipiente conviene?', ['Matraz', 'Gradilla', 'Regla'], 'Matraz', 'Es angosto arriba.')],
 [1, TF('Para ver células, a Julia le conviene la lupa porque aumenta más que el microscopio.', 'Falso', 'El microscopio aumenta mucho más.', 'analizar')],
 [2, MC('La docente le pide a Martín que reconozca el olor de una sustancia. ¿Cómo tiene que olerla?', ['Abanicando el vapor hacia la nariz con la mano', 'Acercando la nariz a la boca del frasco', 'Agitando el frasco cerca de la cara'], 'Abanicando el vapor hacia la nariz con la mano', 'Así llega poco vapor.', 'aplicar')],
 [2, MS('Elegí las DOS cosas que hay que hacer si se vuelca una sustancia.', ['Avisar al adulto a cargo', 'Alejarse de la zona derramada', 'Secarla con la mano', 'No decir nada'], ['Avisar al adulto a cargo', 'Alejarse de la zona derramada'], 'No se toca ni se oculta.')],
 [2, FB('En el armario hay un frasco cuyo pictograma muestra una calavera: eso avisa que la sustancia es ___.', [['tóxica', 'toxica', 'tóxico', 'toxico', 'venenosa']], 'No se toca ni se huele.', 'aplicar')],
 [3, NUM('Un grupo midió tres veces una piedra y obtuvo 14 g, 15 g y 19 g. ¿Cuál es el promedio?', 16, '48 dividido 3 es 16.')],
 [3, MC('En el informe de un equipo figura que la masa de la piedra es 45 ± 5 g. ¿Qué significa?', ['La masa está entre 40 y 50 g', 'La masa es de 50 g exactos', 'La masa está entre 45 y 50 g'], 'La masa está entre 40 y 50 g', 'Se resta y se suma 5.')],
 [3, MC('Un compañero leyó la probeta mirándola desde abajo y obtuvo otro valor. ¿Qué error cometió?', ['Error de paralaje', 'Error de etiqueta', 'Error de unidad básica'], 'Error de paralaje', 'Los ojos van a la altura de la marca.', 'error')],
 [4, NUM('La salida de campo recorre un sendero de 6 km. ¿Cuántos metros camina el grupo en total?', 6000, 'Cada kilómetro tiene 1000 m.')],
 [4, MC('Un grano de polvo mide 0,00007 metros. ¿Cómo se escribe esa medida en notación científica?', ['7 × 10⁻⁵', '7 × 10⁵', '0,7 × 10⁻⁴'], '7 × 10⁻⁵', 'La coma salta cinco lugares.')],
 [4, TF('Ramiro corrige 25 × 10² y lo escribe 2,5 × 10³ porque el primer número tiene que ser menor que 10.', 'Verdadero', 'Por eso 25 × 10² se escribe 2,5 × 10³.', 'analizar')],
 [4, CLA('Pensá en la notación científica de cada número y clasificalo.', ['Exponente positivo', 'Exponente negativo'], [('3 200 000', 'Exponente positivo'), ('0,0009', 'Exponente negativo'), ('84 000', 'Exponente positivo'), ('0,05', 'Exponente negativo')], 'Los menores que 1 llevan exponente negativo.', 'analizar')],
]

def mezclar_pregunta(q):
    """Opciones, clasificar, ordenar y el intruso se guardan mezclados (siempre igual)."""
    az = random.Random(q['p'])
    def mez(lista, vale):
        l = list(lista)
        for _ in range(200):
            az.shuffle(l)
            if vale(l): break
        return l
    t = q['t']
    if t == 'multi_select':
        c = set(q['r']['correctas']); q['o'] = mez(q['o'], lambda l: set(l[:len(c)]) != c)
    elif t == 'odd_one_out':
        q['o'] = mez(q['o'], lambda l: l[0] != q['r']['correcta'])
    elif t == 'classify':
        cat = q['r']['categorias']
        def vale(l):
            seq = [cat[x] for x in l]
            return sum(a != b for a, b in zip(seq, seq[1:])) >= min(len(set(seq)), len(seq) - 1)
        q['o']['elementos'] = mez(q['o']['elementos'], vale)
    elif t == 'ordering':
        o = q['r']['orden']; n = len(o)
        malas = [o[i:] + o[:i] for i in range(n)] + [o[::-1]]
        q['o'] = mez(o, lambda l: l not in malas)

CARP = {
 1: {
  '1': [('Rita pregunta: «¿Es más linda la flor roja o la flor blanca?». No se puede investigar: ¿de qué depende la respuesta? Completá: del ___ de cada persona.', ['gusto', 'el gusto'], 'Del gusto: es una opinión.', 'aplicar'),
        ('Bruno quiere saber cuántos minutos tarda en secarse una media colgada al sol. ¿Qué instrumento le permite medirlo?', ['reloj', 'cronometro', 'cronómetro', 'un reloj', 'un cronómetro'], 'Un reloj o cronómetro.', 'aplicar'),
        ('Completá la hipótesis de Ana con la palabra que falta: «Si el pan queda al aire, ___ se pondrá duro antes».', ['entonces'], 'Entonces.', 'analizar'),
        ('Un compañero escribió como hipótesis: «¿La sombra conserva mejor el hielo?». ¿Eso es una pregunta o una hipótesis?', ['pregunta', 'una pregunta'], 'Es una pregunta: la hipótesis sería una respuesta posible.', 'error')],
  '2': [('Leo prueba si la temperatura del agua cambia cuánto tarda en disolverse una pastilla. ¿Qué variable cambia a propósito?', ['temperatura', 'la temperatura', 'temperatura del agua', 'la temperatura del agua'], 'La temperatura del agua.', 'aplicar'),
        ('Mía suelta una pelota desde distintas alturas y mide cuánto rebota. ¿El rebote es la variable independiente o la dependiente?', ['dependiente', 'la dependiente', 'variable dependiente'], 'La dependiente: es lo que se mide.', 'analizar'),
        ('Para saber si el viento seca más rápido, Teo cuelga dos trapos. ¿Los trapos tienen que ser iguales o distintos?', ['igual', 'iguales'], 'Iguales: es una variable controlada.', 'aplicar'),
        ('Un compañero cambió el abono y la cantidad de luz al mismo tiempo. Para corregirlo, ¿cuántas variables tiene que cambiar por vez? Respondé con un número.', ['1', 'una', 'uno'], 'Una sola.', 'error')],
  '3': [('Una sopa estaba a 65 °C en el minuto 5 y a 48 °C en el minuto 15. ¿Cuántos grados bajó? Respondé solo el número.', ['17', '17 °C', '17°C'], '17 °C: 65 − 48.', 'aplicar'),
        ('Zoe midió la temperatura del patio cada hora y quiere ver cómo fue cambiando. ¿Qué tipo de gráfico le conviene?', ['lineas', 'líneas', 'de lineas', 'de líneas', 'gráfico de líneas'], 'De líneas.', 'aplicar'),
        ('Un brote medía 4 cm el lunes y 9 cm el viernes. ¿Cuántos centímetros creció? Respondé solo el número.', ['5', '5cm', '5 cm'], '5 cm: 9 − 4.', 'aplicar'),
        ('Un compañero anotó en su carpeta solamente «agua del vaso: 47». ¿Qué le falta a esa medición?', ['unidad', 'la unidad'], 'La unidad, por ejemplo °C o ml.', 'error')],
  '4': [('Sofi escribió «1) Llenar dos vasos. 2) Tapar uno. 3) Esperar tres días». ¿Qué parte del informe es?', ['procedimiento', 'el procedimiento'], 'El procedimiento.', 'aplicar'),
        ('Nahuel armó una tabla con los mililitros que quedaron en cada vaso. ¿En qué parte del informe la pone?', ['resultados', 'los resultados', 'en resultados', 'en los resultados'], 'En los resultados.', 'aplicar'),
        ('Antes de tapar los vasos, Ema anotó lo que creía que iba a pasar. ¿Qué parte del informe escribió?', ['hipotesis', 'hipótesis', 'la hipótesis', 'la hipotesis'], 'La hipótesis.', 'analizar'),
        ('Un compañero puso como conclusión «el experimento nos salió muy bien». ¿Qué tiene que usar para corregirla?', ['datos', 'los datos'], 'Los datos, para responder la pregunta.', 'error')]},
 2: {
  '1': [('En la clase hay que saber a qué temperatura está el agua de una olla. ¿Con qué instrumento se mide?', ['termometro', 'termómetro', 'el termómetro', 'un termómetro'], 'El termómetro.', 'aplicar'),
        ('Juli necesita medir con precisión 30 ml de aceite para una mezcla. ¿Qué instrumento le conviene usar?', ['probeta', 'la probeta', 'una probeta'], 'La probeta.', 'aplicar'),
        ('El grupo tiene que calentar un líquido con una llama controlada por la docente. ¿Qué instrumento da esa llama?', ['mechero', 'el mechero', 'un mechero'], 'El mechero.', 'aplicar'),
        ('Un compañero quiere ver bacterias usando solamente una lupa. ¿Qué instrumento tendría que usar en su lugar?', ['microscopio', 'un microscopio', 'el microscopio'], 'Un microscopio.', 'error')],
  '2': [('Cami encontró un polvo blanco y no sabe qué es. En lugar de probarlo, ¿qué parte del envase tiene que leer para informarse?', ['etiqueta', 'la etiqueta'], 'La etiqueta: nunca se prueba una sustancia.', 'aplicar'),
        ('Un compañero acercó la nariz al frasco para olerlo. ¿Cómo tendría que haber acercado el olor? Completá: ___ con la mano.', ['abanicando'], 'Abanicando con la mano.', 'error'),
        ('Un envase del armario tiene en la etiqueta el dibujo de una calavera. ¿Qué significa esa señal?', ['toxico', 'tóxico', 'que es tóxico', 'es tóxico'], 'Que la sustancia es tóxica.', 'aplicar'),
        ('Durante la práctica, una sustancia le salpica la mano a Pedro y él avisa. ¿Con qué tiene que lavarse?', ['agua', 'con agua', 'mucha agua', 'con mucha agua'], 'Con mucha agua.', 'analizar')],
  '3': [('Tres personas midieron un estante y obtuvieron 40 cm, 42 cm y 41 cm. ¿Cuál es el promedio? Respondé solo el número.', ['41', '41 cm', '41cm'], '41 cm.', 'aplicar'),
        ('El informe de Lara dice que el agua está a 30 ± 2 °C. ¿Cuál es el valor más bajo posible? Respondé solo el número.', ['28', '28 °C', '28°C'], '28 °C.', 'analizar'),
        ('La regla de Santi tiene rayitas cada 1 mm y números cada 1 cm. ¿Cuál es su apreciación: 1 mm o 1 cm?', ['1 mm', '1mm', 'mm'], '1 mm: la división más chica.', 'aplicar'),
        ('Un compañero lee la probeta desde arriba. ¿A qué altura tendría que poner los ojos? Completá: a la altura de la ___.', ['marca', 'la marca', 'medida'], 'A la altura de la marca.', 'error')],
  '4': [('La escuela queda a 2 km de la casa de Uma. ¿Cuántos metros son esos 2 km? Respondé solo el número.', ['2000', '2000 m', '2.000'], '2000 m.', 'aplicar'),
        ('Para un trabajo hay que pasar una varilla de 3 m a milímetros. ¿Cuántos milímetros son? Respondé solo el número.', ['3000', '3000 mm', '3.000'], '3000 mm.', 'aplicar'),
        ('Gael tiene que escribir 7000 en notación científica como 7 × 10 elevado a un número. ¿Cuál es el exponente?', ['3'], '3: 7 × 10³.', 'aplicar'),
        ('Un compañero escribió 0,004 como 4 × 10³. ¿El exponente correcto es positivo o negativo?', ['negativo', 'es negativo'], 'Negativo: 4 × 10⁻³.', 'error')]},
}

def ajustar(L, A, E, C):
    def f(M):
        for q in [q for v in A.values() for q in v] + [q for _, q in E]: mezclar_pregunta(q)
        M['act'] = A
        M['examen'] = E
        M['actualizar_preguntas'] = True
        for k in L: M['niveles'][k]['leccion'] = L[k]
        for k, v in C.items():
            N = M['niveles'][k]
            if N.get('leccion_carpeta_vieja'):  # 29/11/2026: la carpeta vigente es la del JSON (editada por Gabriel); no se pisa
                N['carpeta'] = [x[0] for x in v]; N['respuestas_carpeta'] = [x[1] for x in v]
                N['soluciones']['carpeta'] = [x[2] for x in v]; N['carpeta_nivel'] = [x[3] for x in v]
    return f

TOD = {1: (L1, A1, E1), 2: (L2, A2, E2)}
for n in ([int(x) for x in sys.argv[1:]] or [1, 2]):
    L, A, E = TOD[n]
    print('=== MISIÓN', n)
    guardar(os.path.join(RAIZ, f'contenido/naturales-1/mision-{n}/mision-{n}.json'), ajustes=ajustar(L, A, E, CARP[n]))
