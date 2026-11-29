# Ciencias Sociales I · Misiones 9 y 10 (COMUNES): lección interactiva, actividades, generales, examen y carpeta.
# Las clases animadas NO se tocan.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.dirname(__file__))
from armar import *
from lengua1_1_2 import MC, TF, ORD, UNI, CLA, MS, KW, FB, ODD
RAIZ = os.path.join(os.path.dirname(__file__), '..', '..', '..')
def NUM(p, v, e, n='aplicar'): return {"t": "numeric", "p": p, "o": {}, "r": {"acepta": [v]}, "e": e, "n": n}
def ERR(p, seg, i, e): return {"t": "tap_text", "p": '[[error]] ' + p, "o": {"segmentos": seg, "modo": "lineas"}, "r": {"tocar": [i]}, "e": e, "n": 'error'}
def TABLA(p, cols, filas, celdas, e, n='aplicar'): return {"t": "table_fill", "p": '[[comparativa]] ' + p, "o": {"columnas": cols, "filas": filas}, "r": {"celdas": celdas}, "e": e, "n": n}
def X(motor, consigna, items, **k): return m(motor, consigna=consigna, items=items, **k)
def O(cons, lista): return X('ordenar_x', cons, [{'lista': lista}])
def U(cons, pares): return X('unir_x', cons, [{'pares': pares}])
def EL(items): return X('elegir_x', 'Elegí la respuesta correcta.', [{'cons': c, 'ops': o, 'ayuda': a} for c, o, a in items])
def CL(cons, cajas, items): return X('clasificar_x', cons, items, cajas=cajas, cuantos=6)
def ESQ(nombre, cols, filas, cierre): return m('esquema', items=[{'nombre': nombre, 'cols': cols, 'filas': filas, 'cierre': cierre}])
def REC(nombre, ficha, est): return m('recorrido', items=[{'nombre': nombre, 'ficha': ficha, 'est': est}])
def CAU(nombre, causas, cons): return m('causas', items=[[nombre, causas, cons]])
def BAL(preg, args, extra=''): 
    return [preg, [[t, l, p] for t, l, p in args]]
def PER(a, b, filas): return [[a, b, filas]]

# ============ MISIÓN 9 · Los primeros humanos y la vida paleolítica ============
PINT = BAL('¿Las pinturas de animales servían para atraer suerte en la caza?', [('Muchas muestran animales que se cazaban', 'favor', 2), ('Algunas están en rincones difíciles de alcanzar, quizá especiales', 'favor', 1), ('Ningún texto de la época explica para qué se hicieron', 'contra', 2), ('Lo más pintado no siempre era lo más comido', 'contra', 2)])
L9 = {
'1': {'temas': [
 T('Un largo camino hasta nosotros', ESQ('Cuatro de las especies conocidas', ['Especie', 'Antigüedad aproximada', 'Un rasgo'], [['Australopithecus', '4 a 2 millones de años', 'andaba en dos pies'], ['Homo habilis', 'unos 2,4 millones de años', 'hacía instrumentos de piedra'], ['Homo erectus', 'desde 1,9 millones de años', 'usó fuego y dejó África'], ['Homo sapiens', 'unos 300.000 años', 'es nuestra especie']], 'No es una fila: algunas especies vivieron en la misma época.'),
   EL([('Dos especies de homínidos existieron en el mismo tiempo. ¿Eso contradice lo que sabemos?', ['No, algunas convivieron', 'Sí, iban siempre de a una', 'Sí, solo hubo una especie'], 'Pensá en un arbusto con ramas.'), ('Según el cuadro, ¿cuál de estas es la especie más antigua?', ['Australopithecus', 'Homo sapiens', 'Homo erectus'], 'Mirá la columna de antigüedad.'), ('¿Cuál de estas especies dejó África, según el cuadro?', ['Homo erectus', 'Australopithecus', 'Ninguna de las humanas'], 'Mirá la columna de rasgos.')]),
   ('Hominización', 'Es la larga transformación que, desde antepasados capaces de andar erguidos, dio origen a los seres humanos de hoy.'),
   'Empezó en África y llevó millones de años. Conviene imaginarla como un arbusto con muchas ramas y no como una escalera: hubo varias clases de homínidos, algunas compartieron la misma época y la mayoría se extinguió. Tampoco venimos de los monos actuales: con ellos compartimos antepasados muy lejanos.',
   ['Comenzó en África.', 'Se ramificó como un arbusto.']),
 T('Cambios del cuerpo y de la vida', m('partes', items=[{'nombre': 'Cambios humanos', 'emoji': '🧍', 'partes': [['Cerebro más grande', 0.64, 0.17, 'creció la capacidad de aprender y planificar'], ['Lenguaje', 0.36, 0.25, 'permitió contar a otros lo aprendido'], ['Manos libres', 0.36, 0.52, 'pudieron llevar objetos y fabricar herramientas'], ['Bipedismo', 0.64, 0.74, 'es andar sobre dos pies']]}]),
   U('Uní cada cambio con lo que hizo posible.', [['Andar en dos pies', 'dejar las manos libres'], ['Un cerebro mayor', 'planificar mejor'], ['El lenguaje', 'enseñar a otros'], ['El control del fuego', 'cocinar y abrigarse']]),
   ('Bipedismo', 'Es la forma de desplazarse apoyando solamente las dos piernas, con el cuerpo en posición erguida.'),
   'Fue uno de los primeros cambios. Mucho después crecieron el cerebro y la capacidad de comunicarse. El control del fuego no modificó de un día para otro el cuerpo, pero sí la vida: sirvió para cocinar, dar calor, ahuyentar animales y reunirse alrededor de él.',
   ['Primero, caminar erguidos.', 'Los cambios no llegaron juntos.']),
 T('Cómo lo averigua la ciencia', REC('De un hallazgo a una explicación', '🔎', [['Hallazgo', '🦴', 'aparece un resto en el terreno', 'un resto hallado'], ['Excavación', '⛏️', 'se saca con cuidado y se anota dónde estaba', 'un resto registrado'], ['Datación', '⏳', 'se calcula su antigüedad aproximada', 'un resto con fecha estimada'], ['Comparación', '🔬', 'se lo compara con otros hallazgos', 'una pista comparada'], ['Revisión', '📝', 'la explicación se sostiene o se corrige', 'parte de una explicación']]),
   O('Un equipo encuentra un diente muy antiguo. Ordená lo que hace.', ['Ve el diente en el terreno', 'Lo saca con cuidado y anota dónde estaba', 'Calcula cuántos años tiene', 'Lo compara con dientes de otros sitios', 'Revisa si la explicación conocida alcanza']),
   ('Fósil', 'Es un resto o una huella de un ser vivo del pasado que se conservó durante muchísimo tiempo.'),
   'Además de huesos y dientes, quienes investigan estudian instrumentos de piedra, restos de fogones y el ADN cuando se conserva. Como cada pista cuenta solamente una parte de la historia, las fechas se presentan como aproximadas y una explicación puede cambiar cuando aparece nueva evidencia.',
   ['Se reúnen distintas pistas.', 'El conocimiento se actualiza.'])],
 'recuerda': [
   R('Hominización', 'Es la larga transformación que dio origen a los seres humanos actuales.', 'duró millones de años'),
   R('Homo sapiens', 'Es el nombre de la especie a la que pertenecemos todas las personas.', 'apareció hace unos 300.000 años'),
   R('Fósil', 'Es un resto o una huella de un ser vivo antiguo que se conservó.', 'un hueso o una pisada'),
   R('Evidencia', 'Es una pista que se puede examinar para sostener o discutir una explicación.', 'una piedra tallada')]},
'2': {'temas': [
 T('Vivir en movimiento', m('ciclo', items=[{'nombre': 'Una banda', 'et': [['Primavera', '🌱', 'acampan donde brotan plantas', ''], ['Verano', '🍒', 'se trasladan a un lugar con frutos maduros', ''], ['Otoño', '🦌', 'siguen a las manadas que cambian de zona', ''], ['Invierno', '🏔️', 'buscan abrigo y otras fuentes de alimento', '']]}]),
   EL([('Los animales que cazaba una banda se van a otra zona. ¿Qué es más probable?', ['La banda se traslada', 'Siembra y espera', 'Construye una ciudad'], 'Seguían el alimento.'), ('¿Cómo conseguían la comida estos grupos?', ['Cazando, pescando y recolectando', 'Cultivando grandes campos', 'Comprando en mercados'], 'No producían alimentos.'), ('¿Por qué no les convenía tener muchísimas cosas?', ['Tenían que trasladarlas', 'Estaba prohibido por escrito', 'No existían los materiales'], 'Se mudaban seguido.')]),
   ('Nómada', 'Es quien no tiene una vivienda fija y se traslada cada cierto tiempo para conseguir lo que necesita.'),
   'Durante el Paleolítico, los grupos humanos no producían su comida: la obtenían de la naturaleza. Cuando escaseaban los frutos o las manadas se alejaban, levantaban el campamento. Solían formar bandas pequeñas, de unas pocas decenas de integrantes. El recorrido variaba mucho según el ambiente.',
   ['Obtenían alimento del ambiente.', 'Se movían según los recursos.']),
 T('Repartir tareas y decidir', ESQ('La vida de una banda', ['Asunto', '¿Cómo solía resolverse?', 'Qué ayudaba a lograr'], [['Conseguir alimento', 'cazando, pescando y recolectando', 'variar la comida'], ['Repartir tareas', 'según edad y habilidades', 'aprovechar lo que cada uno sabía'], ['Lo obtenido', 'se compartía en gran parte', 'que el grupo resistiera'], ['Decisiones', 'conversando entre varios', 'elegir cuándo mudarse']], 'Se reconstruye con evidencias y con cuidado: no todas las bandas eran iguales.'),
   CL('¿Corresponde a lo que se sabe de aquellas bandas?', ['Corresponde', 'No corresponde'], [['Lo conseguido se repartía en gran parte', 0], ['Las tareas se distribuían según las habilidades', 0], ['Los temas importantes se conversaban', 0], ['Un rey daba las órdenes', 1], ['Cada familia juntaba grandes riquezas', 1], ['Había jefes de por vida', 1]]),
   ('Cooperación', 'Es actuar junto con otras personas para conseguir algo que beneficia a todo el grupo.'),
   'Rastrear animales, juntar semillas o cuidar a los más pequeños requería ayuda mutua. No se conocen señales de jefes permanentes ni de grandes diferencias de riqueza. Quienes habían vivido más o sabían más podían influir, y los temas importantes se conversaban.',
   ['Las tareas se repartían.', 'Compartir protegía al grupo.']),
 T('Herramientas, fuego y refugio', REC('De una piedra a una herramienta', '🪨', [['Elegir', '🪨', 'se busca una piedra que se parta bien', 'una piedra elegida'], ['Golpear', '🔨', 'con otra pieza dura se la golpea', 'una piedra con filo'], ['Retocar', '✋', 'se ajusta el borde con golpes suaves', 'una herramienta terminada'], ['Usar', '🥩', 'sirve para cortar o raspar', 'una herramienta en uso']]),
   U('Uní cada recurso con un uso.', [['Piedra tallada', 'cortar y raspar'], ['Hueso', 'hacer agujas y arpones'], ['Fuego', 'cocinar y dar calor'], ['Toldo de pieles', 'refugiarse']]),
   ('Técnica', 'Es una manera de hacer algo que se aprende, se practica y se puede enseñar a otras personas.'),
   'Tallar piedra exigía observar y practicar, porque no cualquier golpe produce un buen filo. También se trabajaban huesos y madera para fabricar lanzas, arpones o agujas. Para protegerse usaban cuevas, aleros o toldos armados con pieles, según lo que ofrecía cada lugar.',
   ['La técnica se enseñaba.', 'Usaban materiales del lugar.'])],
 'recuerda': [
   R('Paleolítico', 'Es el largo período en que se vivía de cazar, pescar y recolectar, usando piedra tallada.', 'bandas que se trasladaban'),
   R('Banda', 'Es un grupo pequeño de personas que vivían, se movían y cooperaban juntas.', 'unas pocas decenas'),
   R('Recolectar', 'Es juntar alimentos que crecen o aparecen solos, sin haberlos sembrado.', 'frutos y raíces'),
   R('Piedra tallada', 'Es la que se golpeaba para darle forma y conseguir un borde que cortara.', 'un raspador')]},
'3': {'temas': [
 T('Manos en la roca', REC('Una manera de pintar una mano en negativo', '✋', [['Preparar', '🟤', 'se muele un mineral o carbón para tener color', 'color en polvo'], ['Mezclar', '🥣', 'se lo une con agua o grasa', 'pintura'], ['Apoyar', '✋', 'se coloca la mano contra la roca', 'una mano apoyada'], ['Soplar', '💨', 'se esparce la pintura alrededor', 'un borde pintado'], ['Retirar', '🖐️', 'al sacar la mano queda su silueta', 'una mano en negativo']]),
   EL([('En una silueta en negativo, ¿qué parte queda sin pintar?', ['La que tapaba la mano', 'Todo el borde', 'La roca entera'], 'La mano protege la roca.'), ('¿Cuál de estos materiales podía dar color?', ['Carbón u ocre', 'Plástico', 'Tinta de impresora'], 'Venían de la naturaleza.'), ('¿Dónde está la Cueva de las Manos?', ['En Santa Cruz, Argentina', 'En Francia', 'En España'], 'Es un sitio de la Patagonia.')]),
   ('Arte rupestre', 'Es el conjunto de pinturas y grabados que personas del pasado hicieron sobre rocas y paredes de cuevas.'),
   'Se encuentra en lugares muy distantes: Altamira, en España; Lascaux, en Francia, o la Cueva de las Manos, en la Patagonia argentina. Aparecen animales, figuras humanas, formas geométricas y siluetas de manos. No todas las obras son de la misma época ni se hicieron igual.',
   ['Hay pinturas y grabados.', 'Está en muchas regiones.']),
 T('Entierros y símbolos', ESQ('Rastros y lo que permiten pensar', ['Rastro', 'Lo que se observa', 'Lo que podría indicar'], [['Entierro', 'un cuerpo colocado con cuidado', 'respeto por quien murió'], ['Ofrenda', 'objetos junto al cuerpo', 'una ceremonia o creencia'], ['Adorno', 'cuentas o colgantes', 'una forma de mostrar identidad'], ['Figura', 'un animal pintado', 'capacidad de representar']], 'La segunda columna se ve; la tercera es una interpretación.'),
   CL('¿Es algo que se observa o una interpretación?', ['Se observa', 'Se interpreta'], [['Hay un collar junto a los restos', 0], ['En la pared se ve la figura de un animal', 0], ['El cuerpo está en un pozo', 0], ['Querían honrar a esa persona', 1], ['Creían en algo después de la muerte', 1], ['El animal tenía un sentido sagrado', 1]]),
   ('Pensamiento simbólico', 'Es la capacidad de usar una imagen, un objeto o un gesto para representar otra cosa.'),
   'Algunos grupos enterraban a sus muertos y dejaban cerca herramientas o adornos. Esos gestos, junto con las imágenes en las rocas, hacen pensar en ideas compartidas. Es una capacidad muy desarrollada en nuestra especie, aunque se investiga qué otros homínidos también la tuvieron.',
   ['Un objeto puede representar ideas.', 'Los entierros dan pistas.']),
 T('Hipótesis y no certezas', m('balanza_argumentos', items=[PINT]), m('balanza_argumentos_x', items=[PINT]),
   ('Hipótesis', 'Es una explicación posible que se propone a partir de pistas y que todavía se puede discutir o corregir.'),
   'Como quienes pintaron no dejaron textos, nadie puede asegurar qué querían decir. Una idea propone que buscaban suerte para cazar; otras, que se trataba de lugares de ceremonias o de un modo de contar experiencias. Para valorar cada una hay que mirar qué evidencias la apoyan y cuáles no.',
   ['No hay una sola respuesta.', 'Pesan las evidencias.'])],
 'recuerda': [
   R('Rupestre', 'Se dice de las pinturas y grabados hechos sobre rocas o paredes de cuevas.', 'manos pintadas'),
   R('Pigmento', 'Es una sustancia que da color y que puede usarse para preparar pintura.', 'ocre o carbón'),
   R('Ofrenda', 'Es algo que se deja como parte de un rito, por ejemplo junto a un difunto.', 'un collar en un entierro'),
   R('Interpretar', 'Es proponer qué significa una pista, distinguiéndolo de lo que se ve a simple vista.', 'pensar para qué se pintó')]},
'4': {'temas': [
 T('Desde África al mundo', m('poblamiento'), m('poblamiento_x'),
   ('Poblamiento', 'Es el proceso por el cual los grupos humanos van llegando y estableciéndose en distintas regiones de la Tierra.'),
   'Nuestra especie surgió en África y allí vivió durante muchísimo tiempo. En distintas oleadas, desde hace unos 70.000 años o antes, algunos grupos salieron de ese continente. A lo largo de muchas generaciones alcanzaron Asia, Oceanía, Europa y, bastante después, América. Los hallazgos nuevos pueden mover estas fechas.',
   ['El origen fue africano.', 'La expansión fue muy lenta.']),
 T('Qué empujaba a moverse', CAU('Nuevos territorios', [['La caza se iba a otras zonas', 'alimento'], ['Los hielos avanzaban o retrocedían', 'clima'], ['El grupo crecía y necesitaba más recursos', 'población'], ['Los frutos de un lugar escaseaban', 'alimento']], ['Nuevos campamentos', 'Otros ambientes', 'Nuevas maneras de vivir']),
   CL('¿Qué clase de motivo es?', ['Alimento', 'Clima', 'Tamaño del grupo'], [['Las manadas se alejan', 0], ['Quedan pocas raíces para juntar', 0], ['Empieza un período mucho más frío', 1], ['Se retiran los hielos y se abre un paso', 1], ['Son demasiados para los recursos de la zona', 2], ['Nacen más chicos y la banda se divide', 2]]),
   ('Glaciación', 'Es un período muy largo de clima frío en el que los hielos cubren una parte mucho mayor del planeta.'),
   'Nadie partía con un mapa ni con la meta de llegar a otro continente. Una banda podía avanzar un poco tras los animales y, con el paso de muchas generaciones, ese recorrido se volvía enorme. Cada ambiente nuevo obligaba a conocer otros alimentos y a cambiar abrigos y herramientas.',
   ['Se combinaban varios motivos.', 'Cada ambiente traía desafíos.']),
 T('La llegada a América', m('partes', items=[{'nombre': 'Camino por América', 'emoji': '🌎', 'partes': [['Beringia', 0.24, 0.2, 'franja de tierra que unía Siberia con Alaska'], ['Costa del Pacífico', 0.28, 0.46, 'otra vía posible, bordeando en botes'], ['Hacia el sur', 0.66, 0.55, 'los grupos avanzaron por el continente'], ['Tierra del Fuego', 0.62, 0.8, 'en el extremo sur también se establecieron']]}]),
   O('Ordená una de las explicaciones sobre cómo se llegó a América.', ['El clima frío hace bajar el nivel del mar', 'Aparece tierra entre Siberia y Alaska', 'Algunos grupos pasan a América', 'Con el tiempo avanzan hacia el sur', 'Llegan al extremo sur del continente']),
   ('Beringia', 'Es el nombre de la amplia franja de tierra que unió Asia con América cuando el mar estaba más bajo.'),
   'Durante las glaciaciones, mucha agua quedaba retenida en los hielos y el mar descendía. Hoy ese paso está cubierto por el agua. Los primeros pobladores pudieron cruzarlo a pie, avanzar bordeando la costa o combinar ambas formas. Esto ocurrió hace más de 15.000 años, y la fecha exacta se discute.',
   ['Hay más de una vía propuesta.', 'La fecha se sigue investigando.'])],
 'recuerda': [
   R('Oleada', 'Es cada uno de los movimientos de población que ocurren en momentos distintos.', 'varias salidas de África'),
   R('Nivel del mar', 'Es la altura que alcanza el océano, que bajó cuando creció la cantidad de hielo.', 'quedaron tierras al descubierto'),
   R('Siberia y Alaska', 'Son dos regiones de continentes distintos que hoy están separadas por el mar.', 'allí estuvo Beringia'),
   R('Aproximado', 'Es un dato cercano que no pretende ser exacto y que puede ajustarse.', 'hace unos 45.000 años')]},
}

A9 = {
'1': [
 UNI('[[memorama]] Uní cada palabra con su pista.', [('Fósil', 'resto conservado'), ('Bipedismo', 'andar en dos pies'), ('Homo sapiens', 'nuestra especie'), ('África', 'continente de origen')], 'Repasá las tres pantallas.'),
 ERR('Nico resumió la hominización. Tocá la frase equivocada.', ['Empezó en África.', 'Llevó millones de años.', 'Algunas especies convivieron.', 'Venimos de los chimpancés de hoy.'], 3, 'Compartimos antepasados lejanos.'),
 ORD('Ordená de la más antigua a la más reciente.', ['Australopithecus (hace unos 4.000.000 de años)', 'Homo habilis (hace unos 2.400.000 años)', 'Homo erectus (hace unos 1.900.000 años)', 'Homo sapiens (hace unos 300.000 años)'], 'Cuantos más años atrás, más antiguo.'),
 MC('En una excavación aparece una piedra con filo trabajado, muy antigua. ¿Qué es lo más prudente?', ['Estudiarla junto con las demás pistas del lugar', 'Asegurar quién la hizo con solo verla', 'Descartarla porque no es un hueso'], 'Estudiarla junto con las demás pistas del lugar', 'Una pista se interpreta con su contexto.', 'analizar')],
'2': [
 CLA('[[balanza]] Una banda piensa si le conviene mudarse ahora. Ubicá cada argumento.', ['A favor', 'En contra'], [('Las manadas ya se alejaron', 'A favor'), ('Quedan muy pocos frutos', 'A favor'), ('Hay una persona que todavía no puede caminar', 'En contra'), ('El refugio actual protege bien del frío', 'En contra')], 'Mirá qué empuja a irse y qué a quedarse.'),
 TABLA('Completá con SÍ o NO sobre una banda del Paleolítico.', ['Pregunta', 'Banda paleolítica'], [['¿Cultivaba campos?', ''], ['¿Compartía gran parte del alimento?', ''], ['¿Tenía un rey?', '']], {'1|Banda paleolítica': ['no'], '2|Banda paleolítica': ['sí', 'si'], '3|Banda paleolítica': ['no']}, 'Obtenían, compartían y conversaban.'),
 UNI('[[memorama]] Uní cada material con lo que se hacía.', [('Piedra', 'filos'), ('Hueso', 'agujas'), ('Pieles', 'toldos'), ('Madera', 'mangos y lanzas')], 'Pensá en cada material.'),
 NUM('[[problema]] Una banda de 30 personas se divide en dos grupos iguales. ¿Cuántas quedan en cada uno?', 15, '30 ÷ 2 = 15.')],
'3': [
 CLA('[[balanza]] ¿Las manos pintadas eran una forma de decir «estuve aquí»? Pesá cada idea.', ['A favor', 'En contra'], [('Cada silueta sale de una mano concreta', 'A favor'), ('Hay muchas manos reunidas, como huellas de varias personas', 'A favor'), ('No hay textos que cuenten qué querían decir', 'En contra'), ('El mismo gesto pudo formar parte de un rito', 'En contra')], 'Apoya o pone en duda.'),
 CLA('[[esquema]] Completá el esquema: ¿qué se ve y qué se supone?', ['Se ve', 'Se supone'], [('Una figura de guanaco pintada', 'Se ve'), ('Cuentas junto a un cuerpo', 'Se ve'), ('La pintura traía suerte', 'Se supone'), ('El collar mostraba prestigio', 'Se supone')], 'Separá la pista de su explicación.'),
 MS('[[chequeo]] «¡CONFIRMADO! Ya sabemos con total seguridad para qué se pintó cada cueva. No hace falta ver pruebas». Marcá las DOS señales de alerta.', ['Asegura algo sin evidencias', 'Pide no mirar pruebas', 'Habla de cuevas', 'Menciona pinturas'], ['Asegura algo sin evidencias', 'Pide no mirar pruebas'], 'Sin textos de la época hay hipótesis.', 'analizar'),
 KW('¿Por qué una pintura antigua puede tener más de una explicación?', 'Pensá en lo que falta para saberlo con certeza.', [['escritur', 'texto', 'escrib', 'no dejaron', 'nadie', 'no se sabe', 'no hay'], ['hipótes', 'hipotes', 'interpret', 'idea', 'explica', 'pista', 'evidencia', 'segur', 'certeza']], 2, 'No hay textos: se proponen hipótesis a partir de pistas.', 'analizar')],
'4': [
 CLA('[[arbol:Una banda llega a un valle nuevo]] Clasificá cada idea.', ['Causa', 'Consecuencia'], [('Seguían a una manada', 'Causa'), ('El lugar anterior se volvió muy frío', 'Causa'), ('Aprenden a usar plantas que no conocían', 'Consecuencia'), ('Arman un campamento en otro sitio', 'Consecuencia')], 'Qué los llevó y qué pasó después.'),
 ERR('Vera explicó la llegada a América. Tocá la frase equivocada.', ['El mar estaba más bajo.', 'Apareció tierra entre Siberia y Alaska.', 'Llegaron en aviones.', 'Después avanzaron hacia el sur.'], 2, 'Fue a pie o bordeando la costa.'),
 ORD('Ordená las llegadas, de la más antigua a la más reciente.', ['Asia (hace más de 60.000 años)', 'Australia (hace unos 50.000 años)', 'Europa (hace unos 45.000 años)', 'América (hace más de 15.000 años)'], 'Mirá cuántos años atrás.'),
 MC('Un hallazgo bien estudiado muestra presencia humana en un lugar antes de lo que se creía. ¿Qué corresponde?', ['Revisar la fecha propuesta', 'Ocultar el hallazgo', 'Dejar la fecha porque nunca cambia'], 'Revisar la fecha propuesta', 'Las fechas dependen de la evidencia.', 'analizar')],
'5': [
 ORD('[[etapas]] Ordená el trabajo de quienes investigan un resto.', ['Se encuentra el resto', 'Se excava y se registra', 'Se calcula su antigüedad', 'Se compara y se explica'], 'Del terreno a la explicación.'),
 TABLA('Escribí SE VE o SE SUPONE.', ['Frase', 'Tipo'], [['Hay carbón en un fogón', ''], ['Allí contaban historias', '']], {'1|Tipo': ['se ve', 'SE VE'], '2|Tipo': ['se supone', 'SE SUPONE']}, 'Una cosa es la pista y otra la interpretación.'),
 UNI('[[causas]] Uní cada cambio con lo que permitió.', [('Controlar el fuego', 'cocinar los alimentos'), ('Usar el lenguaje', 'transmitir lo aprendido'), ('Bajar el nivel del mar', 'descubrir un paso de tierra'), ('Tallar la piedra', 'cortar con filo')], 'Seguí cada consecuencia.'),
 KW('Imaginá que tu banda llega a un ambiente desconocido. ¿Qué tendría que aprender y por qué cooperar ayudaría?', 'Nombrá algo para aprender y un motivo.', [['comida', 'aliment', 'agua', 'plant', 'animal', 'refugi', 'abrig', 'herramient', 'fuego', 'peligr'], ['compart', 'ayud', 'junto', 'enseñ', 'grupo', 'todos', 'cuid', 'reparti', 'sobreviv']], 2, 'Hay que conocer los recursos y cooperar.', 'analizar')],
}

E9 = [
 [1, MC('¿En qué continente comenzó el proceso que dio origen a los humanos?', ['África', 'Europa', 'América'], 'África', 'Allí están los orígenes.')],
 [1, FB('Andar sobre dos piernas con el cuerpo erguido se llama ___.', [['bipedismo']], 'Dejó las manos libres.')],
 [1, KW('Explicá por qué una explicación sobre los primeros humanos puede cambiar.', 'Pensá en las pistas.', [['hallazgo', 'fósil', 'fosil', 'evidencia', 'pista', 'descubr', 'resto', 'prueba'], ['nuev', 'cambi', 'revis', 'corrig', 'ciencia', 'fecha', 'aparec']], 2, 'Nuevas evidencias obligan a revisar.', 'analizar')],
 [2, MC('Un grupo deja su campamento porque los animales que caza se fueron. ¿Qué forma de vida muestra?', ['Nómada', 'Sedentaria', 'Urbana'], 'Nómada', 'Se traslada tras el alimento.', 'aplicar')],
 [2, MS('Elegí las TRES maneras en que conseguía comida una banda paleolítica.', ['Cazar', 'Pescar', 'Recolectar', 'Sembrar grandes campos', 'Comprar'], ['Cazar', 'Pescar', 'Recolectar'], 'No producían alimentos.')],
 [2, TF('En una banda había un jefe permanente mucho más rico que el resto.', 'Falso', 'No hay señales de eso.', 'error')],
 [3, MC('En una excursión ven animales pintados hace miles de años en la pared de una cueva. ¿Cómo se clasifica eso?', ['Arte rupestre', 'Cerámica', 'Escritura'], 'Arte rupestre', 'Se hicieron sobre la roca.')],
 [3, CLA('Separá lo observado de lo interpretado.', ['Observado', 'Interpretado'], [('Un pozo con restos humanos', 'Observado'), ('Adornos junto a los restos', 'Observado'), ('Pensaban en otra vida', 'Interpretado'), ('Era una ceremonia de despedida', 'Interpretado')], 'Lo que se ve y lo que se propone.', 'analizar')],
 [3, FB('Una explicación posible que todavía se puede discutir es una ___.', [['hipótesis', 'hipotesis']], 'No es una certeza.')],
 [4, ORD('Ordená estas llegadas de la más antigua a la más reciente.', ['Aparición del Homo sapiens en África', 'Llegada a Australia', 'Llegada a América'], 'América fue mucho después.')],
 [4, FB('La franja de tierra que unió Siberia y Alaska se llama ___.', [['Beringia', 'beringia']], 'Hoy está bajo el mar.')],
 [4, MC('¿Por qué apareció esa franja de tierra?', ['El mar bajó porque había más hielo', 'La gente la construyó', 'El mar subió'], 'El mar bajó porque había más hielo', 'El agua quedó retenida en los hielos.')],
]

CARP9 = {
'1': [('Lara encuentra una pisada de hace millones de años conservada en piedra y Tomás ve en la arena una pisada de esta mañana. ¿Quién encontró un fósil: Lara o Tomás?', ['lara'], 'Lara.', 'aplicar'),
      ('Un ser camina erguido apoyando solo sus dos piernas. ¿Cómo se llama esa forma de andar?', ['bipedismo', 'el bipedismo'], 'Bipedismo.', 'aplicar'),
      ('Entre Homo habilis y Homo sapiens, ¿cuál es más antiguo?', ['homo habilis', 'habilis', 'el homo habilis'], 'Homo habilis.', 'analizar'),
      ('Lía dice que las especies humanas aparecieron siempre de a una, en fila. ¿A qué se parece más ese proceso: a una escalera o a un arbusto?', ['arbusto', 'a un arbusto', 'un arbusto'], 'A un arbusto.', 'error')],
'2': [('Una banda se muda varias veces en el año para conseguir alimento. ¿Es nómada o sedentaria?', ['nomada', 'nómada', 'es nómada', 'es nomada'], 'Nómada.', 'aplicar'),
      ('Alguien junta semillas y raíces que crecieron solas. ¿Está cazando, recolectando o sembrando?', ['recolectando', 'esta recolectando', 'está recolectando'], 'Recolectando.', 'aplicar'),
      ('Para cortar un cuero, ¿conviene una piedra con filo o una piedra redonda y lisa?', ['piedra con filo', 'una piedra con filo', 'con filo', 'la piedra con filo', 'la de filo'], 'Una piedra con filo.', 'analizar'),
      ('Teo dice que cada uno guardaba su comida sin darle a nadie. Según lo estudiado, ¿qué hacían con gran parte de ella?', ['compartian', 'compartían', 'la compartian', 'la compartían', 'compartirla', 'compartir'], 'La compartían.', 'error')],
'3': [('Un equipo encuentra dibujos grabados en un alero de roca muy antiguo. ¿Qué nombre recibe ese tipo de arte?', ['rupestre', 'arte rupestre'], 'Arte rupestre.', 'aplicar'),
      ('Junto a un cuerpo enterrado hay adornos. «Hay adornos junto al cuerpo»: ¿es una observación o una interpretación?', ['observacion', 'observación', 'una observación', 'una observacion'], 'Una observación.', 'analizar'),
      ('«Esa pintura servía para llamar a la lluvia». Si nadie lo dejó escrito, ¿es una certeza o una hipótesis?', ['hipotesis', 'hipótesis', 'una hipótesis', 'una hipotesis'], 'Una hipótesis.', 'aplicar'),
      ('Juli afirma que quienes pintaron dejaron textos explicando sus dibujos. ¿Es verdadero o falso?', ['falso', 'es falso'], 'Falso.', 'error')],
'4': [('Entre dos costas hay un mar poco profundo. Si durante una glaciación el mar baja muchísimo, ¿qué puede aparecer entre ellas: tierra firme o aguas más hondas?', ['tierra firme', 'tierra', 'una franja de tierra', 'franja de tierra'], 'Tierra firme.', 'aplicar'),
      ('¿Desde qué continente se extendió el Homo sapiens hacia los demás?', ['africa', 'áfrica', 'desde áfrica', 'desde africa'], 'África.', 'aplicar'),
      ('Imaginá que los campamentos de una población se corren 10 km en cada generación, siempre en la misma dirección. ¿Cuántos kilómetros se corren en 200 generaciones? Respondé solo el número.', ['2000', '2.000'], '2.000.', 'analizar'),
      ('Sol dice que el único camino posible hacia América fue caminar. ¿Qué otra vía se propone: bordear la costa en botes o volar?', ['bordear la costa en botes', 'bordear la costa', 'en botes', 'por la costa en botes', 'la costa'], 'Bordear la costa en botes.', 'error')],
}

# ============ MISIÓN 10 · La Revolución Neolítica ============
VIDA = PER('Antes: cazar y recolectar', 'Después: cultivar y criar', [['🍎', 'Alimento', 'se toma de lo que da la naturaleza', 'una parte se produce', 'c'], ['🏠', 'Vivienda', 'campamentos que se levantan y se mudan', 'casas en un lugar fijo', 'c'], ['🏺', 'Pertenencias', 'pocas, fáciles de llevar', 'más objetos, como vasijas', 'c'], ['🤝', 'Cooperación', 'la ayuda mutua es necesaria', 'la ayuda mutua sigue siendo necesaria', 'p']])
CONT_ = PER('Antes del Neolítico', 'Miles de años después', [['🛠️', 'Tecnología', 'piedra tallada', 'se suma la piedra pulida y la cerámica', 'c'], ['👥', 'Población', 'bandas pequeñas', 'aldeas con muchas más personas', 'c'], ['🔥', 'Fuego', 'se usa para cocinar y abrigarse', 'se sigue usando para cocinar y abrigarse', 'p'], ['🏹', 'Caza y recolección', 'son la base de la comida', 'muchos grupos las siguen practicando', 'p']])
REV = BAL('¿Está bien llamar «revolución» al paso a la agricultura?', [('Cambió profundamente la manera de vivir', 'favor', 2), ('Hizo posible aldeas y poblaciones más grandes', 'favor', 1), ('Duró miles de años: no fue de golpe', 'contra', 2), ('Muchos grupos siguieron cazando y recolectando', 'contra', 2)])
COSTO = BAL('Para una familia neolítica, ¿convenía vivir de la agricultura?', [('Podía producir más alimento', 'favor', 2), ('Podía guardar granos para épocas difíciles', 'favor', 2), ('Había que trabajar mucho durante el año', 'contra', 1), ('Si fallaba la cosecha, el riesgo era grande', 'contra', 2), ('Vivir juntos y con animales facilitaba contagios', 'contra', 1)])
L10 = {
'1': {'temas': [
 T('Cómo empezó', CAU('Nace el cultivo', [['Clima más templado tras la glaciación', 'ambiente'], ['Mucho conocimiento sobre las plantas', 'saberes'], ['Observar que una semilla caída vuelve a brotar', 'saberes'], ['Lugares donde crecían plantas aprovechables', 'ambiente']], ['Siembra de plantas', 'Cría de animales', 'Producción de alimentos']),
   CL('¿Es una condición previa o un resultado?', ['Condición previa', 'Resultado'], [['El clima se vuelve menos frío', 0], ['Se conocen bien las plantas del lugar', 0], ['Crecen cereales silvestres cerca', 0], ['Se siembran campos', 1], ['Se crían rebaños', 1], ['Parte de la comida se produce', 1]]),
   ('Neolítico', 'Es el período en el que distintos grupos humanos comenzaron a producir parte de su comida cultivando y criando animales.'),
   'Hace unos 12.000 años terminaba la última glaciación. En varias regiones, personas que llevaban generaciones observando la vegetación empezaron a sembrar y a cuidar animales. No hubo un inventor ni un día de inicio: fueron ensayos que se extendieron durante muchísimo tiempo.',
   ['Se empezó a producir comida.', 'Fue un proceso gradual.']),
 T('Domesticar plantas y animales', m('ciclo', items=[{'nombre': 'Semillas', 'et': [['Sembrar', '🌱', 'se ponen las semillas en la tierra', ''], ['Cosechar', '🌾', 'se juntan las plantas maduras', ''], ['Elegir', '🔍', 'se separan las semillas de las mejores plantas', ''], ['Guardar', '🏺', 'se reservan para la próxima siembra', '']]}]),
   EL([('Una familia guarda semillas de las plantas que dieron granos más grandes. ¿Qué busca?', ['Que las próximas se parezcan a ellas', 'Que no vuelvan a brotar', 'Cambiar el clima'], 'Se repiten rasgos útiles.'), ('Entre dos cabras, un grupo deja que tenga crías la más mansa. ¿Qué está haciendo?', ['Seleccionando', 'Cazando', 'Recolectando'], 'Elige qué rasgos continúan.'), ('¿La domesticación se logra en una sola temporada?', ['No, lleva muchas generaciones', 'Sí, en una semana', 'Sí, con una sola semilla'], 'Es muy lenta.')]),
   ('Domesticación', 'Es el proceso en el que las personas, al cuidar y elegir plantas o animales, van cambiando sus rasgos generación tras generación.'),
   'Una espiga silvestre suelta sus granos con facilidad; para quien cosecha convenían las que los retenían. Al sembrar una y otra vez lo que había podido juntar y escoger, esos rasgos se hicieron más comunes. Algo parecido ocurrió con animales, al favorecer la cría de los más dóciles.',
   ['Se eligen rasgos útiles.', 'Lleva muchas generaciones.']),
 T('Quedarse en un lugar', m('periodos', items=VIDA), m('periodos_x', items=VIDA),
   ('Sedentarismo', 'Es la forma de vida de quienes permanecen de manera estable en un mismo lugar.'),
   'Un cultivo necesita cuidados durante meses y los granos cosechados pesan. Por eso muchas familias que sembraban se establecieron cerca de sus campos y levantaron casas de barro, adobe o piedra, que al juntarse formaron las primeras aldeas. En general, producían más cantidad de comida, aunque a veces menos variada.',
   ['Los cultivos pedían permanecer.', 'Aparecieron casas y aldeas.'])],
 'recuerda': [
   R('Agricultura', 'Es la actividad que consiste en preparar la tierra, sembrar y cosechar plantas.', 'un campo de cebada'),
   R('Ganadería', 'Es la cría y el cuidado de animales para aprovechar lo que pueden dar.', 'un rebaño de cabras'),
   R('Silvestre', 'Se dice de una planta o un animal que vive sin haber sido domesticado.', 'un cereal que crece solo'),
   R('Sedentario', 'Es quien vive de manera estable en un lugar, sin mudarse cada cierto tiempo.', 'una familia de una aldea')]},
'2': {'temas': [
 T('Las primeras aldeas', ESQ('Partes frecuentes de una aldea', ['Parte', 'Para qué servía', 'Qué muestra'], [['Casas', 'vivir y protegerse', 'una vida estable'], ['Graneros', 'guardar la cosecha', 'planificación'], ['Corrales', 'cuidar animales', 'cría'], ['Muros, en algunos casos', 'proteger o contener', 'trabajo en común']], 'Jericó y Çatalhöyük son ejemplos conocidos; no todas las aldeas eran iguales.'),
   U('Uní cada construcción con su función.', [['Casa', 'vivir'], ['Granero', 'guardar granos'], ['Corral', 'cuidar animales'], ['Muro', 'proteger o contener']]),
   ('Aldea', 'Es un poblado pequeño y estable en el que varias familias viven muy cerca unas de otras.'),
   'En algunas aldeas del Neolítico llegaron a vivir cientos de familias, y en otras muchas menos. Jericó, cerca del río Jordán, y Çatalhöyük, en la actual Turquía, dejaron restos que permiten estudiarlas. Convivir tantos exigía ponerse de acuerdo sobre el agua, el espacio y el trabajo.',
   ['Eran poblados estables.', 'Convivir pedía organización.']),
 T('El excedente', REC('El viaje de un grano', '🌾', [['Cosecha', '🌾', 'se junta lo que maduró', 'grano cosechado'], ['Consumo', '🥣', 'una parte alimenta al grupo', 'lo que sobra'], ['Semillas', '🌱', 'otra parte se aparta para sembrar', 'reserva apartada'], ['Granero', '🏺', 'se almacena para meses difíciles', 'grano guardado'], ['Intercambio', '🤝', 'una porción puede cambiarse por otras cosas', 'algo para intercambiar']]),
   EL([('Una aldea cosecha más de lo que va a comer y sembrar. ¿Cómo se llama lo que sobra?', ['Excedente', 'Escasez', 'Glaciación'], 'Va más allá de lo necesario.'), ('Una sequía arruina la cosecha. ¿Qué puede ayudar?', ['El grano guardado', 'Haberlo tirado', 'Dejar de sembrar para siempre'], 'La reserva sirve en tiempos malos.'), ('¿Para qué se aparta una parte como semilla?', ['Para la próxima siembra', 'Para hacer muros', 'Para criar fuego'], 'Sin semillas no hay nuevo cultivo.')]),
   ('Excedente', 'Es la parte de la producción que queda después de cubrir lo que el grupo necesita.'),
   'No aparecía todos los años: una plaga o la falta de lluvia podían dejar los graneros vacíos. Cuando había sobrante, se podía conservar o cambiar por materiales que faltaban en la zona. Para cuidarlo hicieron falta recipientes, depósitos y acuerdos sobre quién recibía qué.',
   ['Se podía guardar.', 'También intercambiar.']),
 T('Oficios y desigualdades', CAU('Cuando sobra alimento', [['Hay reservas de comida', 'economía'], ['No todos deben producir alimento todo el tiempo', 'trabajo'], ['Alguien debe organizar el reparto', 'sociedad'], ['Algunas familias controlan más tierra', 'economía']], ['Más oficios', 'Intercambios', 'Desigualdades']),
   U('Uní cada ocupación con su tarea.', [['Alfarería', 'hacer vasijas'], ['Tejido', 'hacer telas'], ['Construcción', 'levantar casas'], ['Pastoreo', 'cuidar rebaños']]),
   ('División del trabajo', 'Es el reparto de las distintas tareas entre las personas, de modo que cada una se dedica más a algunas.'),
   'Con reservas, algunas personas pudieron dedicar más tiempo a hacer vasijas, telas o construcciones. A la vez, no todas las familias acumulaban lo mismo. Poco a poco, en varios lugares, ciertos individuos pasaron a dirigir el reparto, la defensa o las ceremonias, y las diferencias crecieron.',
   ['Surgieron oficios.', 'No todos tuvieron lo mismo.'])],
 'recuerda': [
   R('Granero', 'Es un lugar preparado para guardar granos y protegerlos hasta que se usen.', 'un depósito de trigo'),
   R('Intercambio', 'Es entregar un bien o un servicio y recibir otro a cambio.', 'granos por piedra'),
   R('Alfarería', 'Es el oficio de fabricar objetos de arcilla, como vasijas para guardar o cocinar.', 'una olla de barro'),
   R('Desigualdad', 'Es una diferencia en lo que las personas tienen o pueden decidir.', 'unas familias acumulan más')]},
'3': {'temas': [
 T('Más de un lugar de origen', m('centros_neoliticos'), m('centros_neoliticos_x'),
   ('Centro de domesticación', 'Es una región donde la población local comenzó a domesticar plantas o animales propios de ese ambiente.'),
   'La agricultura no se inventó una sola vez. Surgió por separado en lugares lejanos entre sí, como Medio Oriente, China, Mesoamérica y los Andes. En el primero hay un área llamada Creciente Fértil, que va desde los ríos Tigris y Éufrates hasta la costa oriental del Mediterráneo.',
   ['Hubo varios centros.', 'Cada uno tuvo su propio proceso.']),
 T('Qué dio cada región', ESQ('Ejemplos de cada centro', ['Centro', 'Plantas', 'Animales'], [['Medio Oriente', 'trigo, cebada, lentejas', 'ovejas, cabras'], ['China', 'arroz, mijo', 'cerdos'], ['Mesoamérica', 'maíz, frijol, calabaza', 'pavos'], ['Andes', 'papa, quinoa', 'llamas, alpacas']], 'Se domesticaba lo que había en cada ambiente. Es una selección de ejemplos.'),
   CL('¿De qué región es cada uno?', ['Medio Oriente', 'China', 'Mesoamérica', 'Andes'], [['Cebada', 0], ['Cabras', 0], ['Arroz', 1], ['Mijo', 1], ['Maíz', 2], ['Calabaza', 2], ['Papa', 3], ['Alpaca', 3]]),
   ('Especie', 'Es un grupo de seres vivos muy parecidos que pueden reproducirse entre sí y tener descendencia fértil.'),
   'Las comunidades trabajaron con lo que tenían a mano. Por eso las listas cambian de una región a otra. En China hubo cultivos a orillas de grandes ríos, como el Amarillo y el Yangtsé. En los Andes, la llama sirvió para cargar y también dio lana, mientras la papa se adaptó a las alturas.',
   ['Los recursos eran distintos.', 'Los usos también variaban.']),
 T('El maíz, un caso americano', REC('Del teosinte al maíz', '🌿', [['Teosinte', '🌿', 'planta silvestre de pocos granos, muy duros', 'una planta silvestre'], ['Recolección', '✋', 'se juntan sus granos', 'granos juntados'], ['Selección', '🔍', 'se siembran los de plantas más convenientes', 'una planta cultivada'], ['Cambio lento', '⏳', 'tras muchas generaciones hay espigas mayores', 'un maíz temprano'], ['Cultivo', '🌽', 'el maíz pasa a ser un alimento central', 'maíz']]),
   O('Ordená cómo cambia una planta silvestre de granos pequeños en este ejemplo.', ['La gente junta sus granos', 'Siembra los de las plantas más útiles', 'Repite la elección muchos años', 'La planta cultivada ya se ve distinta']),
   ('Teosinte', 'Es una planta silvestre de México y América Central a partir de la cual se domesticó el maíz.'),
   'A simple vista se parece poco a un choclo actual. El cambio llevó muchísimas generaciones de cultivo. Es un buen ejemplo de lo que tienen en común los distintos centros: grupos que conocían muy bien sus plantas, que las seleccionaron y que lo hicieron sin necesidad de copiar a pueblos de otros continentes.',
   ['El maíz viene del teosinte.', 'La selección fue prolongada.'])],
 'recuerda': [
   R('Creciente Fértil', 'Es una zona de Medio Oriente donde se cultivaron cereales muy temprano.', 'trigo y cebada'),
   R('Mesoamérica', 'Es una región que abarca buena parte de México y de América Central.', 'allí se domesticó el maíz'),
   R('Andes', 'Es la cordillera sudamericana en cuyas regiones se domesticaron plantas y animales.', 'papa y llama'),
   R('Independiente', 'Se dice de algo que ocurre por su cuenta, sin depender de otro proceso.', 'agricultura en China y en América')]},
'4': {'temas': [
 T('¿Fue una revolución?', m('balanza_argumentos', items=[REV]), m('balanza_argumentos_x', items=[REV]),
   ('Revolución Neolítica', 'Es el nombre que el historiador Gordon Childe dio a la gran transformación que trajo producir alimentos.'),
   'La palabra suele hacernos pensar en algo rápido, y por eso se discute. Quienes la defienden destacan lo hondo que fue el cambio en la manera de vivir. Quienes la cuestionan recuerdan que llevó miles de años y que avanzó a ritmos distintos en cada lugar.',
   ['El cambio fue profundo.', 'También fue muy lento.']),
 T('Lo que cambió y lo que siguió', m('periodos', items=CONT_), m('periodos_x', items=CONT_),
   ('Continuidad', 'Es un rasgo que se mantiene a lo largo del tiempo aunque a su alrededor haya grandes transformaciones.'),
   'No toda la humanidad pasó a ser agricultora. Hubo comunidades que siguieron cazando y recolectando, y otras que combinaron esas actividades con algunos cultivos o con la cría de animales. También se mantuvieron la cooperación familiar y las ceremonias, aunque cada sociedad las practicó a su manera.',
   ['Hubo cambios y permanencias.', 'Convivieron formas de vida.']),
 T('Beneficios y costos', m('balanza_argumentos', items=[COSTO]), m('balanza_argumentos_x', items=[COSTO]),
   ('Balance histórico', 'Es una valoración de un proceso que tiene en cuenta tanto lo que mejoró como lo que se volvió más difícil.'),
   'La agricultura permitió alimentar a más gente, pero eso no significa que todos vivieran mejor. Estudios de restos humanos indican que en varias comunidades agrícolas aumentaron ciertos problemas de salud. Además, depender de pocos cultivos volvía grave una mala temporada, y acumular bienes pudo ampliar las diferencias.',
   ['No fue solo progreso.', 'Hay que mirar los dos lados.'])],
 'recuerda': [
   R('Transformación', 'Es un cambio importante en la forma en que algo funciona o se organiza.', 'pasar a producir alimento'),
   R('Gradual', 'Se dice de lo que ocurre poco a poco, por pasos, a lo largo del tiempo.', 'miles de años'),
   R('Beneficio', 'Es una ventaja o una mejora que alguien obtiene de una situación.', 'guardar granos'),
   R('Costo', 'Es lo que se pierde o se paga, en esfuerzo o en problemas, a cambio de algo.', 'trabajar más')]},
}

A10 = {
'1': [
 CLA('[[arbol:Una comunidad empieza a sembrar]] Clasificá cada idea.', ['Causa', 'Consecuencia'], [('El clima se volvió más templado', 'Causa'), ('Conocían muy bien las plantas', 'Causa'), ('Permanecen cerca de los campos', 'Consecuencia'), ('Parte de la comida se produce', 'Consecuencia')], 'Antes y después de sembrar.'),
 UNI('[[memorama]] Uní cada palabra con su pista.', [('Agricultura', 'sembrar'), ('Ganadería', 'criar'), ('Sedentarismo', 'quedarse'), ('Silvestre', 'sin domesticar')], 'Repasá la lección.'),
 ERR('Dani explicó la domesticación. Tocá la frase equivocada.', ['Se juntaban plantas útiles.', 'Se elegían semillas para volver a sembrar.', 'Los rasgos cambiaron en una sola tarde.', 'Los animales dóciles se podían manejar mejor.'], 2, 'Llevó muchas generaciones.'),
 MC('Una comunidad pasa meses cuidando un campo y almacena su cosecha cerca. ¿Qué cambio es más probable?', ['Establecerse en ese lugar', 'Mudarse cada semana', 'Dejar de comer granos'], 'Establecerse en ese lugar', 'El cultivo y las reservas atan al lugar.', 'analizar')],
'2': [
 NUM('[[problema]] Una aldea cosecha 90 bolsas: consume 55 y aparta 20 para sembrar. ¿Cuántas bolsas de excedente le quedan?', 15, '90 − 55 − 20 = 15.'),
 CLA('[[esquema]] Completá el esquema: ¿producir alimento u otro oficio?', ['Producir alimento', 'Otro oficio'], [('Sembrar cebada', 'Producir alimento'), ('Cuidar cabras', 'Producir alimento'), ('Fabricar vasijas', 'Otro oficio'), ('Tejer mantas', 'Otro oficio')], 'Mirá qué se obtiene.'),
 ORD('[[etapas]] Ordená esta historia de una aldea.', ['Siembra y cuida sus campos', 'Obtiene una cosecha grande', 'Guarda lo que sobra', 'Cambia parte de la reserva por piedra'], 'Primero hay que producir.'),
 KW('En una aldea, una sola familia controla el granero. ¿Qué problema puede aparecer y qué regla propondrías?', 'Contá un problema y una solución.', [['desigual', 'injust', 'poder', 'hambre', 'más que', 'mas que', 'acumul', 'abus', 'pelea', 'conflict'], ['repart', 'compart', 'turno', 'acuerdo', 'entre todos', 'control', 'regla', 'igual', 'decidir', 'vot']], 2, 'Controlar la reserva da poder; un reparto acordado ayuda.', 'analizar')],
'3': [
 TABLA('Completá con la región: ANDES, CHINA o MESOAMÉRICA.', ['Producto', 'Región'], [['Quinoa', ''], ['Arroz', ''], ['Maíz', '']], {'1|Región': ['andes', 'ANDES', 'Andes'], '2|Región': ['china', 'CHINA', 'China'], '3|Región': ['mesoamerica', 'mesoamérica', 'Mesoamérica', 'MESOAMÉRICA']}, 'Mirá el cuadro de los centros.'),
 UNI('[[memorama]] Uní cada región con un ejemplo.', [('Medio Oriente', 'cebada'), ('China', 'mijo'), ('Mesoamérica', 'teosinte'), ('Andes', 'llama')], 'Cada centro tuvo lo suyo.'),
 MS('[[chequeo]] «¡La agricultura la inventó una sola persona y todo el mundo la copió! Compartí sin averiguar». Marcá las DOS señales de alerta.', ['Afirma algo que contradice la evidencia de varios centros', 'Pide compartir sin verificar', 'Habla de agricultura', 'Es un texto corto'], ['Afirma algo que contradice la evidencia de varios centros', 'Pide compartir sin verificar'], 'Hubo varios centros independientes.', 'analizar'),
 MC('Dos regiones muy alejadas domesticaron plantas distintas. ¿Qué apoya mejor esa observación?', ['Que cada una pudo desarrollar su propio proceso', 'Que una copió exactamente a la otra', 'Que no hubo agricultura'], 'Que cada una pudo desarrollar su propio proceso', 'Especies y lugares son distintos.', 'analizar')],
'4': [
 CLA('[[periodos:Antes:Miles de años después]] ¿Cambio o continuidad?', ['Cambio', 'Continuidad'], [('Aparecen vasijas de cerámica', 'Cambio'), ('Hay poblados mucho más grandes', 'Cambio'), ('Las familias siguen cooperando', 'Continuidad'), ('Se sigue usando el fuego', 'Continuidad')], 'Mirá qué es nuevo y qué se mantiene.'),
 CLA('[[balanza]] Un grupo evalúa sumar un cultivo a su vida de caza. Pesá cada argumento.', ['A favor', 'En contra'], [('Tendría otra fuente de comida', 'A favor'), ('Parte del grano se podría guardar', 'A favor'), ('Habría que quedarse más tiempo en un lugar', 'En contra'), ('Una helada podría arruinar el esfuerzo', 'En contra')], 'Ventajas y riesgos.'),
 TF('El paso a la agricultura ocurrió en pocos años y en todas partes a la vez.', 'Falso', 'Fue lento y desparejo.', 'error'),
 KW('¿Te parece buen nombre «Revolución Neolítica»? Respondé y justificá.', 'Da tu opinión con un motivo de la lección.', [['sí', 'si ', 'no', 'parece', 'creo', 'pienso', 'opino', 'depende'], ['cambi', 'vida', 'lent', 'miles', 'años', 'rápid', 'rapid', 'aldea', 'agricul', 'caza', 'profund', 'golpe']], 2, 'Vale cualquier postura si se apoya en el cambio o en su duración.', 'analizar')],
'5': [
 ORD('Ordená de lo más antiguo a lo más reciente.', ['Apareció el Homo sapiens (hace unos 300.000 años)', 'Hubo grupos en América (hace unos 15.000 años)', 'Comenzó la agricultura en Medio Oriente (hace unos 12.000 años)'], 'Mirá cuántos años atrás.'),
 TABLA('Completá con SÍ o NO.', ['Forma de vida', '¿Produce alimento?'], [['Sembrar y criar', ''], ['Cazar y recolectar', '']], {'1|¿Produce alimento?': ['sí', 'si'], '2|¿Produce alimento?': ['no']}, 'Producir no es lo mismo que obtener.'),
 UNI('[[causas]] Uní cada hecho con lo que puede provocar.', [('Guardar granos', 'resistir una mala temporada'), ('Vivir muchas personas juntas', 'que un contagio pase más fácil'), ('Dedicarse a la alfarería', 'tener más vasijas'), ('Acumular unos más que otros', 'que crezcan las diferencias')], 'Seguí la consecuencia.'),
 MC('Una comunidad cultiva un poco, pero sigue cazando. ¿Qué muestra?', ['Que podían combinarse formas de vida', 'Que eso era imposible', 'Que no producía nada'], 'Que podían combinarse formas de vida', 'El cambio no fue de todo o nada.', 'analizar')],
}

E10 = [
 [1, MC('¿Qué actividad muestra que un grupo está produciendo su alimento?', ['Sembrar y cosechar', 'Juntar frutos silvestres', 'Cazar'], 'Sembrar y cosechar', 'Eso es producir.', 'aplicar')],
 [1, FB('Vivir de manera estable en un lugar se llama ___.', [['sedentarismo']], 'Es lo contrario del nomadismo.')],
 [1, KW('Explicá por qué domesticar una planta llevó muchas generaciones.', 'Pensá en lo que se repetía cada año.', [['eleg', 'selecc', 'escog', 'separ', 'semilla'], ['poco a poco', 'generacion', 'generaciones', 'año', 'tiempo', 'lent', 'repet', 'cambi']], 2, 'Se seleccionaba una y otra vez y los cambios eran lentos.', 'analizar')],
 [2, FB('Lo que sobra después de cubrir las necesidades del grupo es el ___.', [['excedente']], 'Se puede guardar.')],
 [2, MS('Elegí las DOS cosas que se podían hacer con el excedente.', ['Guardarlo', 'Intercambiarlo', 'Hacer volver la glaciación', 'Cambiar las estaciones'], ['Guardarlo', 'Intercambiarlo'], 'Reserva o intercambio.')],
 [2, TF('En las aldeas neolíticas todas las familias tuvieron siempre exactamente lo mismo.', 'Falso', 'Aparecieron desigualdades.', 'error')],
 [3, CLA('Ubicá cada ejemplo.', ['Medio Oriente', 'Andes'], [('Trigo', 'Medio Oriente'), ('Ovejas', 'Medio Oriente'), ('Papa', 'Andes'), ('Llamas', 'Andes')], 'Cada centro tuvo sus especies.')],
 [3, MC('¿A partir de qué planta silvestre se domesticó el maíz?', ['Teosinte', 'Cebada', 'Quinoa'], 'Teosinte', 'Es de Mesoamérica.')],
 [3, TF('La agricultura surgió por separado en distintas regiones del mundo.', 'Verdadero', 'Hubo varios centros.')],
 [4, MC('¿Por qué se discute la palabra «revolución» para este proceso?', ['Porque duró miles de años', 'Porque no cambió nada', 'Porque ocurrió en un día'], 'Porque duró miles de años', 'Sugiere algo rápido.', 'analizar')],
 [4, CLA('¿Beneficio o costo?', ['Beneficio', 'Costo'], [('Reservas para tiempos difíciles', 'Beneficio'), ('Alimento para más personas', 'Beneficio'), ('Más riesgo si falla la cosecha', 'Costo'), ('Contagios más fáciles', 'Costo')], 'Mirá si mejora o complica.')],
 [4, ODD('Tres cosas continuaron y una fue una novedad. ¿Cuál es la novedad?', ['La cerámica', 'La cooperación familiar', 'El uso del fuego', 'La caza en muchos grupos'], 'La cerámica', 'Las otras ya existían.', 'analizar')],
]

CARP10 = {
'1': [('Un grupo cría cabras y las cuida en un corral. ¿Practica la ganadería o la recolección?', ['ganaderia', 'ganadería', 'la ganadería', 'la ganaderia'], 'La ganadería.', 'aplicar'),
      ('Una familia vive todo el año junto a sus campos. ¿Es nómada o sedentaria?', ['sedentaria', 'es sedentaria'], 'Sedentaria.', 'aplicar'),
      ('Para la próxima siembra, ¿conviene guardar semillas de las plantas que mejor rindieron o de las más débiles?', ['las que mejor rindieron', 'de las que mejor rindieron', 'mejor rindieron', 'las mejores', 'de las mejores'], 'De las que mejor rindieron.', 'analizar'),
      ('Fede dice que la agricultura empezó de un día para otro. ¿Fue un proceso rápido o gradual?', ['gradual', 'fue gradual', 'lento'], 'Gradual.', 'error')],
'2': [('Una aldea obtiene 40 bolsas y necesita 32 en total. ¿Cuántas bolsas sobran? Respondé solo el número.', ['8'], '8.', 'aplicar'),
      ('¿En qué construcción conviene guardar el trigo: en un granero o en un corral?', ['granero', 'en un granero', 'en el granero', 'un granero'], 'En un granero.', 'aplicar'),
      ('Una persona se dedica sobre todo a hacer ollas de barro. ¿Qué oficio tiene?', ['alfareria', 'alfarería', 'alfarero', 'alfarera', 'la alfarería'], 'Alfarería.', 'analizar'),
      ('Nina cree que con el excedente desaparecieron todas las diferencias. ¿Crecieron o desaparecieron las desigualdades en muchos lugares?', ['crecieron', 'aumentaron'], 'Crecieron.', 'error')],
'3': [('Si encontrás restos de cultivo antiguo de papa, ¿a cuál de estos centros lo asociás: China o los Andes?', ['andes', 'los andes', 'a los andes'], 'A los Andes.', 'aplicar'),
      ('Una lista dice «arroz, mijo y cerdos». ¿Qué centro es?', ['china'], 'China.', 'aplicar'),
      ('Dos centros muy lejanos domesticaron especies diferentes. ¿La agricultura tuvo un solo origen o varios?', ['varios', 'varios origenes', 'varios orígenes'], 'Varios.', 'analizar'),
      ('Bruno dice que el maíz viene del trigo. ¿De qué planta silvestre proviene?', ['teosinte', 'del teosinte', 'el teosinte'], 'Del teosinte.', 'error')],
'4': [('Un rasgo sigue igual aunque otras cosas cambien. ¿Es un cambio o una continuidad?', ['continuidad', 'una continuidad'], 'Una continuidad.', 'aplicar'),
      ('Poder guardar comida para una época mala, ¿es un beneficio o un costo?', ['beneficio', 'un beneficio'], 'Un beneficio.', 'aplicar'),
      ('Perder casi toda la comida porque falló el único cultivo, ¿muestra un beneficio o un riesgo de depender de él?', ['riesgo', 'un riesgo'], 'Un riesgo.', 'analizar'),
      ('Emi dice que todos los grupos dejaron de cazar. ¿Es verdadero o falso?', ['falso', 'es falso'], 'Falso.', 'error')],
}

def aplicar(L, A, E, C):
    def f(M):
        from sociales1_comun import mezclar_pregunta
        for q in [q for v in A.values() for q in v] + [q for _, q in E]: mezclar_pregunta(q)
        M['act'] = A; M['examen'] = E; M['actualizar_preguntas'] = True; M.pop('variante', None)
        for k in L: M['niveles'][k]['leccion'] = L[k]
        for k, v in C.items():
            N = M['niveles'][k]
            if N.get('leccion_carpeta_vieja'):  # 29/11/2026: la carpeta vigente es la del JSON (editada por Gabriel); no se pisa
                N['carpeta'] = [x[0] for x in v]; N['respuestas_carpeta'] = [x[1] for x in v]
                N['soluciones']['carpeta'] = [x[2] for x in v]; N['carpeta_nivel'] = [x[3] for x in v]
                N.pop('carpeta_neutro', None)
    return f

TOD = {9: (L9, A9, E9, CARP9), 10: (L10, A10, E10, CARP10)}
for n in ([int(x) for x in sys.argv[1:]] or [9, 10]):
    print('=== MISIÓN', n)
    guardar(os.path.join(RAIZ, f'contenido/sociales-1/mision-{n}/mision-{n}.json'), ajustes=aplicar(*TOD[n]))
