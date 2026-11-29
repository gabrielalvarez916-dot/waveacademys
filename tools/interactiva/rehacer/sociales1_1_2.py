# Ciencias Sociales I · Misiones 1 y 2: lección (ejemplo y práctica por pantalla), actividades, generales, examen y carpeta.
# Las clases animadas NO se tocan.
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.dirname(__file__))
from armar import *
from lengua1_1_2 import MC, TF, ORD, UNI, CLA, TAP, MS, SA, KW, FB, ODD
RAIZ = os.path.join(os.path.dirname(__file__), '..', '..', '..')
def NUM(p, v, e, n='aplicar'): return {"t": "numeric", "p": p, "o": {}, "r": {"acepta": [v]}, "e": e, "n": n}
def LIN(p, seg, tocar, e, n='analizar'): return {"t": "tap_text", "p": p, "o": {"segmentos": seg, "modo": "lineas"}, "r": {"tocar": tocar}, "e": e, "n": n}

# ===================== MISIÓN 1 · Pensar las sociedades =====================
L1 = {
 '1': {'temas': [
  T('Qué miran las ciencias sociales',
    m('transformar', rotulo='Detrás de un objeto', items=[
      {'nombre': 'La historia de una remera', 'antes': 'Una remera de algodón está colgada en una tienda.', 'pasos': [
        {'v': 'Alguien {{cultivó}} el algodón.', 'txt': 'Hubo trabajo en el campo.'},
        {'v': 'Otras personas lo {{hilaron y cosieron}}.', 'txt': 'Participaron fábricas y talleres.'},
        {'v': 'Se {{transportó y vendió}}.', 'txt': 'Intervinieron comercios y caminos.'},
        {'v': 'En cada paso hubo {{decisiones y acuerdos}}.', 'txt': 'Eso interesa a las ciencias sociales.'}], 'cierre': 'Un objeto común muestra cómo se organiza una sociedad.'}]),
    m('clasificar_x', consigna='¿La pregunta corresponde más a las ciencias sociales o a las ciencias naturales?', cajas=['Sociales', 'Naturales'], cuantos=6, items=[
      ['¿Por qué se fundó este pueblo?', 0], ['¿Cómo se reparte el trabajo en una comunidad?', 0], ['¿Por qué cambiaron las costumbres de una familia?', 0], ['¿Cómo respiran los peces?', 1], ['¿A qué temperatura hierve el agua?', 1], ['¿Cómo crece una planta?', 1]]),
    ('Ciencias sociales', 'Son las disciplinas que investigan cómo las personas viven en grupo, se organizan y van cambiando a lo largo del tiempo.'),
    'También se preguntan dónde ocurren las cosas y por qué en cada lugar suceden de una manera distinta. Para responder no alcanza con opinar, porque hay que buscar información, compararla y explicar con razones lo que se encontró.',
    ['Estudian la vida en sociedad.', 'Investigan con información.']),
  T('Una familia de disciplinas',
    m('esquema', items=[
      {'nombre': 'Cinco miradas sobre un mercado', 'cols': ['Disciplina', 'Podría preguntar'], 'filas': [['Historia', '¿Desde cuándo existe el mercado?'], ['Geografía', '¿Por qué está en ese lugar?'], ['Economía', '¿Cómo se fijan los precios?'], ['Antropología', '¿Qué costumbres se comparten allí?'], ['Sociología', '¿Qué grupos se relacionan y cómo?']], 'inicio': 'El mismo lugar admite <b>preguntas diferentes</b>.', 'cierre': 'Las disciplinas se complementan.'}]),
    m('unir_x', consigna='Uní cada disciplina con la pregunta que haría sobre una fiesta popular.', items=[
      {'pares': [['Historia', '¿Cuándo se celebró por primera vez?'], ['Geografía', '¿En qué zonas se celebra?'], ['Economía', '¿Cuánto dinero mueve?'], ['Antropología', '¿Qué significado tiene para esa cultura?']]}]),
    ('Disciplina', 'Es un campo de estudio que tiene sus propias preguntas y maneras de investigar una parte de la realidad.'),
    'La historia se ocupa del tiempo, la geografía del espacio y la economía de la producción y el reparto de bienes. La antropología se interesa por las culturas, y la sociología por los grupos. Un problema real casi siempre necesita varias de ellas.',
    ['Cada una pregunta distinto.', 'Juntas explican mejor.']),
  T('Actores y causas',
    m('marcar', rotulo='Un caso', items=[
      {'nombre': 'Mudar la feria del barrio', 'texto': '{{La municipalidad quiere ordenar el tránsito.|<b>Actor</b>: el gobierno local, con su interés.}} {{Los feriantes temen vender menos.|<b>Actor</b>: trabajadores que cuidan su ingreso.}} {{Los vecinos de la cuadra piden menos ruido.|<b>Actor</b>: habitantes que buscan tranquilidad.}} {{Quienes compran quieren que quede cerca.|<b>Actor</b>: consumidores que cuidan su comodidad.}}', 'cierre': 'En un mismo hecho participan actores con intereses diferentes.'}]),
    m('elegir_x', consigna='Elegí la respuesta que reconoce actores o causas.', items=[
      {'cons': 'Un pueblo pierde habitantes. ¿Qué explicación es más completa?', 'ops': ['Se juntan la falta de trabajo, de estudios y de transporte', 'Se debe siempre a una sola causa', 'Pasa por casualidad y no se puede estudiar'], 'ayuda': 'Pensá en varias causas.'},
      {'cons': 'Se discute abrir una fábrica cerca de un río. ¿Quién es un actor social?', 'ops': ['El grupo de vecinos que opina y reclama', 'El agua del río', 'La forma del terreno'], 'ayuda': 'Tiene intereses y actúa.'}]),
    ('Actor social', 'Es una persona, un grupo o una institución que interviene en un hecho y que busca defender sus propios intereses.'),
    'Esos intereses pueden coincidir o chocar, y no todos los actores tienen la misma capacidad para influir. Además, un hecho social suele tener causas económicas, políticas y culturales que actúan juntas, y a esa combinación se la llama multicausalidad.',
    ['Hay distintos intereses.', 'Hay varias causas combinadas.'])],
  'recuerda': [
    R('Sociedad', 'Es un conjunto de personas que conviven, se relacionan y comparten normas y modos de organizarse.', 'un pueblo con sus reglas'),
    R('Interés', 'Es aquello que un actor quiere conseguir o proteger cuando participa en un hecho.', 'vender más en la feria'),
    R('Multicausalidad', 'Es la idea de que un hecho social se explica por varias causas que se combinan.', 'trabajo, estudio y transporte'),
    R('Institución', 'Es una organización con reglas y funciones propias que forma parte de la vida social.', 'una escuela pública')]},
 '2': {'temas': [
  T('Historia y geografía',
    m('oracion', items=[
      {'nombre': 'Dos miradas sobre un puerto', 'partes': [['¿Cómo funcionaba este puerto hace cien años?', 'Historia', 'Pregunta por <b>el tiempo</b>.'], ['¿Por qué dejó de usarse el muelle viejo?', 'Historia', 'Busca <b>cambios y causas</b>.'], ['¿Por qué el puerto está en esta costa?', 'Geografía', 'Pregunta por <b>el lugar</b>.'], ['¿Qué rutas lo conectan con otras ciudades?', 'Geografía', 'Mira <b>cómo se organiza el espacio</b>.']], 'cierre': 'La historia y la geografía miran el mismo lugar con preguntas distintas.'}]),
    m('clasificar_x', consigna='¿La pregunta es más de historia o de geografía?', cajas=['Historia', 'Geografía'], cuantos=6, items=[
      ['¿Cuándo llegó el tren al pueblo?', 0], ['¿Cómo vivían los chicos hace un siglo?', 0], ['¿Qué motivó la fundación de la ciudad?', 0], ['¿Dónde se concentra la población hoy?', 1], ['¿Qué rutas cruzan la provincia?', 1], ['¿Cómo se usa el suelo alrededor de la ciudad?', 1]]),
    ('Historia y geografía', 'La primera estudia las sociedades a través del tiempo y la segunda estudia cómo organizan y transforman el espacio.'),
    'Las dos miradas no trabajan separadas, y por eso, para entender por qué creció una ciudad conviene saber en qué momento ocurrió y también qué tenía ese lugar, como un río navegable, tierras fértiles o un cruce de caminos que facilitaba el comercio.',
    ['Tiempo y espacio.', 'Se necesitan entre sí.']),
  T('Cambios y continuidades',
    m('periodos'),
    m('periodos_x'),
    ('Cambio y continuidad', 'Un cambio es aquello que se transforma con el paso del tiempo y una continuidad es aquello que se mantiene.'),
    'Los dos aparecen juntos: mientras algunas costumbres o formas de gobierno se modifican, otras siguen casi iguales durante muchos años. También cambia la velocidad, porque hay transformaciones muy rápidas y otras tan lentas que una persona apenas las nota.',
    ['Algo cambia.', 'Algo permanece.']),
  T('El espacio y sus escalas',
    m('capas', items=[
      {'nombre': 'La yerba en varias escalas', 'texto': 'Para estudiar la yerba podemos mirar {{el almacén de la esquina|local|Un <b>área cercana</b> y pequeña.}}, {{lo que se produce en todo el país|nacional|El área es <b>un país</b>.}}, {{lo que se vende a los países vecinos|regional|Abarca <b>varios países cercanos</b>.}} o {{los envíos a otros continentes|mundial|El área es <b>el planeta</b>.}}.', 'cierre': 'Un mismo tema se puede analizar en distintas escalas.'}]),
    m('elegir_x', consigna='Elegí la escala de cada análisis.', items=[
      {'cons': 'Se estudia qué plazas hay en un barrio.', 'ops': ['Local', 'Nacional', 'Mundial'], 'ayuda': 'Es un área chica y cercana.'},
      {'cons': 'Se estudia el recorrido de un teléfono armado con piezas de varios continentes.', 'ops': ['Mundial', 'Local', 'Nacional'], 'ayuda': 'Participa todo el planeta.'}]),
    ('Espacio geográfico', 'Es el lugar que las sociedades usan, organizan y transforman con su trabajo a medida que pasa el tiempo.'),
    'Un campo sembrado, una ruta o un barrio son parte de ese espacio porque muestran decisiones humanas. Para analizarlo se elige una escala, es decir, el tamaño del área observada. Lo que pasa en una escala suele relacionarse con lo que pasa en las otras.',
    ['Lo construyen las sociedades.', 'Se analiza por escalas.'])],
  'recuerda': [
    R('Escala de análisis', 'Es el tamaño del área que elegimos observar para estudiar un tema o un problema.', 'barrial o mundial'),
    R('Paisaje', 'Es la parte del espacio que podemos observar, con elementos naturales y construidos por personas.', 'un valle con casas'),
    R('Territorio', 'Es un espacio sobre el que un grupo o un Estado ejerce control y toma decisiones.', 'una provincia'),
    R('Proceso', 'Es un conjunto de cambios relacionados que se desarrollan durante un período de tiempo.', 'el crecimiento de una ciudad')]},
 '3': {'temas': [
  T('Primarias y secundarias',
    m('fuente'),
    m('fuente_x'),
    ('Fuente', 'Es cualquier rastro o material que aporta información para conocer una sociedad del pasado o del presente.'),
    'Es primaria cuando se produjo en la época que se investiga, y secundaria cuando alguien la elaboró más tarde analizando otros materiales. La clasificación depende de la pregunta: un manual viejo puede ser primario si lo que se estudia es cómo se enseñaba entonces.',
    ['Primaria: de la época.', 'Secundaria: elaborada después.']),
  T('Fuentes de distintas formas',
    m('esquema', items=[
      {'nombre': 'Cuatro formas de fuente', 'raiz': 'Fuentes', 'ramas': [
        ['Escritas', ['cartas', 'leyes'], 'Se <b>leen</b>.'],
        ['Materiales', ['vasijas', 'edificios'], 'Son <b>objetos y construcciones</b>.'],
        ['Orales', ['entrevistas', 'relatos'], 'Se <b>escuchan</b>.'],
        ['Iconográficas', ['fotos', 'pinturas'], 'Comunican con <b>imágenes</b>.']], 'cierre': 'Cada forma de fuente aporta pistas distintas.'}]),
    m('unir_x', consigna='Uní cada material con su tipo de fuente.', items=[
      {'pares': [['El diario personal de una maestra', 'Escrita'], ['Una moneda antigua', 'Material'], ['El relato grabado de un abuelo', 'Oral'], ['Una fotografía de un acto', 'Iconográfica']]}]),
    ('Testimonio', 'Es el relato de una persona que cuenta lo que vivió, vio o escuchó sobre un hecho determinado.'),
    'Un testimonio permite conocer sensaciones y detalles que quizá no figuren en ningún papel. Como la memoria puede olvidar o mezclar recuerdos, conviene compararlo con otros materiales, igual que se hace con una carta, un objeto o una fotografía.',
    ['Aporta una mirada.', 'Se compara con otras.']),
  T('Leer datos y contrastar',
    m('grafico', items=[
      {'nombre': 'Población argentina según censos', 'x': 'años desde 1900', 'y': 'millones de habitantes', 'series': [{'n': 'habitantes (aprox.)', 'pts': [[14, 8], [60, 20], [110, 40], [122, 46]]}], 'marcas': [], 'cierre': 'El 14 es el censo de 1914 y el 122 el de 2022: la población creció en cada momento que se muestra.'}]),
    m('grafico_x', items=[
      {'nombre': 'Alumnos de una escuela de ejemplo', 'x': 'año de funcionamiento', 'y': 'alumnos', 'series': [{'n': 'inscriptos', 'pts': [[1, 120], [2, 180], [3, 240], [4, 210], [5, 300]]}], 'marcas': [], 'cierre': 'Hubo subas y también una baja.'}]),
    ('Contrastar fuentes', 'Consiste en comparar varias fuentes sobre un mismo tema para encontrar coincidencias, diferencias y datos que faltan.'),
    'Quien produce una fuente tiene su propia mirada y un propósito. Por eso preguntamos quién la hizo, en qué momento y para qué. En los datos numéricos también conviene revisar quién los reunió, a qué año corresponden y en qué unidad están expresados.',
    ['Quién, cuándo y para qué.', 'En los datos: año y unidad.'])],
  'recuerda': [
    R('Censo', 'Es el recuento de la población que reúne datos sobre las personas y sus viviendas.', 'el de 2022'),
    R('Autor', 'Es la persona o el grupo que produjo una fuente y le dio su propia mirada.', 'quien escribió una carta'),
    R('Intención', 'Es el propósito con el que alguien produjo un material, como informar, convencer o vender.', 'un aviso publicitario'),
    R('Fuente material', 'Es un objeto o una construcción que permite conocer cómo vivía una sociedad.', 'una vasija antigua')]},
 '4': {'temas': [
  T('Antes y después de Cristo',
    m('linea_historica', items=[
      {'t': 'Democracia en Atenas', 'a': -508, 'e': '🗳️'}, {'t': 'Caída de Roma de Occidente', 'a': 476, 'e': '🏚️'}, {'t': 'Revolución Francesa', 'a': 1789, 'e': '📜'}]),
    m('linea_historica_x'),
    ('Cronología', 'Es la ubicación de los hechos en el orden en que ocurrieron, desde el más antiguo hasta el más reciente.'),
    'Los años anteriores al nacimiento de Cristo se cuentan hacia atrás: cuanto mayor es el número, más antiguo es el hecho. Para medir la distancia hasta un año posterior se suman los dos números. En la cuenta exacta se resta uno, porque no existe el año cero.',
    ['a. C.: número mayor, más antiguo.', 'No hay año cero.']),
  T('Calcular el siglo',
    m('transformar', rotulo='Siglo', items=[
      {'nombre': '¿De qué siglo es 1816?', 'antes': 'Queremos saber el siglo del año 1816.', 'pasos': [
        {'v': 'Separamos las {{dos últimas cifras}}.', 'txt': 'Nos queda 18.'},
        {'v': '18 + 1 = {{19}}', 'txt': 'Como no es un año redondo, sumamos 1.'},
        {'v': '{{siglo XIX}}', 'txt': 'Se escribe en números romanos.'}], 'cierre': 'Un año redondo como 1900 cierra su siglo: es del XIX.'}]),
    m('completar_x', consigna='Completá el siglo de cada año.', items=[
      {'texto': 'El año 1492 es del siglo [[XV/XIV/XVI]] y el año 1945 es del siglo [[XX/XIX/XXI]].'},
      {'texto': 'El año 800 es del siglo [[VIII/IX/VII]] y el año 2001 es del siglo [[XXI/XX/XIX]].'}]),
    ('Siglo', 'Es un período de cien años que se identifica con números romanos y que sirve para ubicar hechos.'),
    'El siglo primero va del año 1 al 100, el segundo del 101 al 200, y así sucesivamente. Por eso el número del siglo suele ser uno más que las cifras que quedan al tapar las dos últimas. La excepción son los años terminados en dos ceros.',
    ['Cien años.', 'Cuidado con los años redondos.']),
  T('Los grandes períodos',
    m('esquema', items=[
      {'nombre': 'Una periodización tradicional', 'cols': ['Período', 'Hecho que lo inicia'], 'filas': [['Antigüedad', 'la escritura'], ['Edad Media', 'caída de Roma de Occidente'], ['Edad Moderna', 'llegada de Colón a América'], ['Edad Contemporánea', 'Revolución Francesa']], 'inicio': 'Antes de la escritura se habla de <b>Prehistoria</b>.', 'cierre': 'Cada corte se eligió para ordenar el pasado.'}]),
    m('ordenar_x', consigna='Ordená los períodos desde el más antiguo.', items=[
      {'lista': ['Prehistoria', 'Antigüedad', 'Edad Media', 'Edad Moderna', 'Edad Contemporánea']}]),
    ('Periodización', 'Es la división del pasado en etapas, usando como cortes algunos cambios que se consideran muy importantes.'),
    'La periodización más difundida se armó mirando sobre todo la historia de Europa. Para los pueblos originarios de América, la llegada europea significó el comienzo de la conquista. Otras sociedades pueden ordenar su pasado con cortes diferentes, así que conviene preguntar quién los eligió.',
    ['Ordena el pasado.', 'Depende de la mirada.'])],
  'recuerda': [
    R('Año redondo', 'Es el año terminado en dos ceros, que pertenece al siglo que está terminando.', '1900 es del XIX'),
    R('a. C.', 'Es la sigla que indica los años anteriores al nacimiento de Cristo en el calendario.', '500 a. C.'),
    R('Línea de tiempo', 'Es un recurso gráfico que ordena los hechos según el momento en que ocurrieron.', 'una recta con fechas'),
    R('Prehistoria', 'Es la etapa que va desde los primeros humanos hasta la aparición de la escritura.', 'antes de escribir')]},
}

A1 = {
 '1': [
  UNI('Uní cada pregunta sobre una escuela con la disciplina que la haría.', [('¿En qué año abrió sus puertas?', 'Historia'), ('¿Desde qué zonas llegan sus alumnos?', 'Geografía'), ('¿Cuánto cuesta mantenerla?', 'Economía'), ('¿Cómo se relacionan los grupos en el recreo?', 'Sociología')], 'Cada disciplina pregunta distinto.', 'aplicar'),
  MS('Un municipio quiere cerrar un basural. Elegí los DOS actores sociales.', ['Las personas que viven de recuperar materiales', 'El gobierno municipal', 'El olor del lugar', 'La inclinación del terreno'], ['Las personas que viven de recuperar materiales', 'El gobierno municipal'], 'Son quienes actúan y tienen intereses.'),
  MC('Juli afirma que un pueblo perdió habitantes solamente porque se cerró una estación. ¿Qué le conviene revisar?', ['Si hubo otras causas que se combinaron', 'Nada, porque todo hecho tiene una causa', 'El color de la estación'], 'Si hubo otras causas que se combinaron', 'Los hechos sociales son multicausales.', 'error'),
  KW('En una plaza se discute poner una cancha. Nombrá un actor y decí qué podría querer.', 'Quién participa y cuál es su interés.', [['vecin', 'chic', 'club', 'municip', 'gobierno', 'comerci', 'jugador', 'famil'], ['quier', 'busc', 'necesit', 'pide', 'prefier', 'interes', 'jugar', 'ruido', 'verde']], 2, 'Un actor con un interés concreto.', 'aplicar')],
 '2': [
  CLA('En el barrio de Nico, ¿qué es cambio y qué es continuidad?', ['Cambio', 'Continuidad'], [('Donde había un baldío ahora hay un edificio', 'Cambio'), ('La plaza sigue en el mismo lugar', 'Continuidad'), ('La calle de tierra fue asfaltada', 'Cambio'), ('La feria se arma los sábados como siempre', 'Continuidad')], 'Mirá qué se transformó.'),
  ORD('Ordená estas escalas desde el área más chica hasta la más grande.', ['Local', 'Nacional', 'Regional entre países vecinos', 'Mundial'], 'Crece el área.', 'aplicar'),
  TF('Un campo sembrado forma parte del espacio geográfico porque muestra la transformación hecha por una sociedad.', 'Verdadero', 'Es un espacio transformado.', 'analizar'),
  LIN('Una ficha tiene un error. Tocalo.', ['La historia estudia las sociedades en el tiempo.', 'La geografía estudia únicamente montañas y ríos.', 'En un mismo proceso puede haber cambios y continuidades.'], [1], 'La geografía estudia cómo las sociedades organizan el espacio.')],
 '3': [
  CLA('Se investiga la vida en un pueblo en 1950. Clasificá cada fuente.', ['Primaria', 'Secundaria'], [('Una carta escrita allí en 1950', 'Primaria'), ('Una foto de la plaza tomada en 1950', 'Primaria'), ('Un libro actual que analiza esa época', 'Secundaria'), ('Un documental reciente que interpreta aquellos años', 'Secundaria')], 'Mirá cuándo se produjo.'),
  MC('Dos diarios de la misma fecha cuentan de forma distinta una protesta. ¿Qué conviene hacer?', ['Compararlos y preguntar quién escribió cada uno y para qué', 'Creer el que tiene el título más grande', 'Descartar los dos sin leerlos'], 'Compararlos y preguntar quién escribió cada uno y para qué', 'Eso es contrastar.', 'aplicar'),
  NUM('Según los censos, la población pasó de unos 20 millones en 1960 a unos 40 millones en 2010. ¿Cuántos millones aumentó?', 20, '40 menos 20.'),
  KW('Una señora cuenta cómo era su escuela hace sesenta años. ¿Qué tipo de fuente es y con qué la compararías?', 'El tipo y otra fuente.', [['oral', 'testimonio'], ['foto', 'cuaderno', 'document', 'carta', 'diario', 'acta', 'boletin', 'boletín', 'otro', 'registro']], 2, 'Es oral y se compara con otras fuentes.', 'analizar')],
 '4': [
  NUM('¿Cuántos años pasaron entre 1492 y 1810?', 318, '1810 menos 1492.'),
  UNI('Uní cada año con su siglo.', [('1580', 'XVI'), ('1789', 'XVIII'), ('1900', 'XIX'), ('2024', 'XXI')], 'Cuidado con el año redondo.', 'aplicar'),
  ORD('Ordená los años desde el más antiguo.', ['800 a. C.', '200 a. C.', '100 d. C.', '900 d. C.'], 'Antes de Cristo, el número mayor es más antiguo.', 'analizar'),
  MC('Bruno dijo que 1810 pertenece al siglo XVIII. ¿Cómo se corrige?', ['Es del XIX: a 18 se le suma 1', 'Es del XVII: a 18 se le resta 1', 'Es del XVIII y no hay error'], 'Es del XIX: a 18 se le suma 1', 'Va de 1801 a 1900.', 'error')],
 '5': [
  ODD('Tres son actores sociales y uno no. ¿Cuál es el intruso?', ['Un río', 'Un sindicato', 'Un grupo de vecinos', 'Un ministerio'], 'Un río', 'No actúa con intereses.', 'analizar'),
  UNI('Repaso: uní cada pista con su concepto.', [('Varias causas combinadas', 'multicausalidad'), ('Lo que se mantiene en el tiempo', 'continuidad'), ('Producida en la época estudiada', 'fuente primaria'), ('Cien años', 'siglo')], 'Son temas de toda la misión.'),
  FB('Comparar varias fuentes sobre un mismo tema se llama ___.', [['contrastar', 'contrastarlas', 'contraste']], 'Ayuda a ver coincidencias y diferencias.', 'aplicar'),
  TF('Si dos personas vivieron el mismo hecho, sus testimonios tienen que ser idénticos.', 'Falso', 'Cada una tiene su mirada y su memoria.', 'analizar')],
}

E1 = [
 [1, MC('¿Cuál de estas preguntas investigarían sobre todo las ciencias sociales?', ['¿Cómo se organizaba el trabajo en una aldea?', '¿Cómo se forma una nube?', '¿Cómo digiere una vaca?'], '¿Cómo se organizaba el trabajo en una aldea?', 'Trata sobre la vida en sociedad.')],
 [1, FB('La disciplina que estudia cómo se producen y reparten los bienes es la ___.', [['economía', 'economia']], 'Estudia producción e intercambio.')],
 [1, MS('En una discusión sobre el boleto escolar, elegí los DOS actores sociales.', ['Las familias', 'La empresa de transporte', 'El largo del recorrido', 'La lluvia'], ['Las familias', 'La empresa de transporte'], 'Participan con intereses.')],
 [2, CLA('Clasificá cada pregunta sobre un mercado antiguo.', ['Historia', 'Geografía'], [('¿Cuándo abrió?', 'Historia'), ('¿Por qué está junto a la ruta?', 'Geografía'), ('¿Cómo cambió con los años?', 'Historia'), ('¿Desde qué zonas llegan los productos?', 'Geografía')], 'Tiempo o espacio.')],
 [2, MC('Se analiza cómo un acuerdo entre países vecinos cambia el comercio entre ellos. ¿Qué escala se usa sobre todo?', ['Regional', 'Local', 'Barrial'], 'Regional', 'Abarca varios países cercanos.')],
 [2, TF('En una misma sociedad pueden ocurrir cambios mientras otras cosas se mantienen.', 'Verdadero', 'Hay cambios y continuidades.', 'analizar')],
 [3, UNI('Uní cada material con su tipo de fuente.', [('Una ley impresa', 'Escrita'), ('Los restos de una muralla', 'Material'), ('Una entrevista grabada', 'Oral'), ('Un cuadro', 'Iconográfica')], 'Mirá su forma.')],
 [3, MC('Para estudiar la Revolución de Mayo, un manual escrito este año es una fuente…', ['Secundaria', 'Primaria', 'Material de 1810'], 'Secundaria', 'Se elaboró mucho después.')],
 [3, KW('Un aviso asegura que un producto es el mejor del mundo. ¿Qué preguntas harías antes de usarlo como fuente?', 'Pensá en su origen y propósito.', [['quien', 'quién', 'autor'], ['para que', 'para qué', 'intencion', 'intención', 'cuando', 'cuándo', 'vender']], 2, 'Quién lo hizo, cuándo y para qué.', 'analizar')],
 [4, NUM('¿Cuántos años pasaron entre 1853 y 1994?', 141, '1994 menos 1853.')],
 [4, MC('¿A qué siglo pertenece el año 2000?', ['Siglo XX', 'Siglo XXI', 'Siglo XIX'], 'Siglo XX', 'Es el año que cierra el siglo XX.')],
 [4, ORD('Ordená desde el período más antiguo.', ['Antigüedad', 'Edad Media', 'Edad Moderna', 'Edad Contemporánea'], 'Sigue la periodización tradicional.')],
 [4, FB('El hecho que, en la periodización tradicional, inicia la Antigüedad es la aparición de la ___.', [['escritura']], 'Antes se habla de Prehistoria.')],
]

# ===================== MISIÓN 2 · La Tierra y el espacio geográfico =====================
L2 = {
 '1': {'temas': [
  T('La Tierra se mueve',
    m('esquema', items=[
      {'nombre': 'Dos movimientos a la vez', 'cols': ['Movimiento', 'Cómo es', 'Qué produce'], 'filas': [['Rotación', 'gira sobre su eje', 'el día y la noche'], ['Traslación', 'recorre su órbita alrededor del Sol', 'el paso del año']], 'inicio': 'La Tierra realiza <b>dos movimientos al mismo tiempo</b>.', 'cierre': 'Cada movimiento tiene su duración y sus efectos.'}]),
    m('unir_x', consigna='Uní cada dato con lo que corresponde.', items=[
      {'pares': [['Dura cerca de 24 horas', 'Rotación'], ['Dura cerca de 365 días', 'Traslación'], ['Línea imaginaria sobre la que gira el planeta', 'Eje terrestre'], ['Año de 366 días', 'Año bisiesto']]}]),
    ('Rotación', 'Es el giro que realiza la Tierra sobre su propio eje y que se completa aproximadamente en un día.'),
    'Como el Sol ilumina una mitad del planeta por vez, al girar vamos pasando de la zona iluminada a la oscura. La traslación es el recorrido alrededor del Sol y tarda unos 365 días y casi 6 horas. Esas horas sobrantes se compensan con los años bisiestos.',
    ['Rotación: día y noche.', 'Traslación: el año.']),
  T('Por qué hay estaciones',
    m('tierra_luna', modo='estaciones'),
    m('completar_x', consigna='Completá sobre las estaciones.', items=[
      {'texto': 'Cuando en el hemisferio sur es verano, en el norte es [[invierno/verano/primavera]]. La causa principal es la [[inclinación del eje/distancia a la Luna/velocidad de rotación]] junto con la traslación.'},
      {'texto': 'Cuando el hemisferio sur recibe los rayos más directos, sus días son más [[largos/cortos]] y allí es [[verano/invierno/otoño]].'}]),
    ('Inclinación del eje', 'Es la posición ladeada, de unos 23,5 grados, que mantiene el eje de la Tierra mientras recorre su órbita.'),
    'Por esa inclinación, durante una parte del año un hemisferio recibe los rayos solares de manera más directa y tiene días más largos. Meses después ocurre lo mismo con el otro. Por eso las estaciones son opuestas entre el norte y el sur.',
    ['El eje está inclinado.', 'Estaciones opuestas.']),
  T('Un error muy común',
    m('marcar', rotulo='Ideas a revisar', items=[
      {'nombre': '¿Hace calor por estar más cerca?', 'texto': '{{En enero hace calor en el sur y frío en el norte.|<b>Pista</b>: en el mismo momento pasan cosas opuestas.}} {{Si mandara la distancia, todo el planeta tendría verano a la vez.|<b>Razonamiento</b>: eso no ocurre.}} {{Lo decisivo es cómo llegan los rayos a cada hemisferio.|<b>Explicación</b>: depende de la inclinación.}}', 'cierre': 'Las estaciones no se explican por la cercanía al Sol.'}]),
    m('elegir_x', consigna='Elegí la mejor explicación.', items=[
      {'cons': 'Mientras en Argentina es invierno, en España es verano. ¿Qué lo explica?', 'ops': ['La inclinación del eje hace que cada hemisferio reciba los rayos distinto', 'España está pegada al Sol', 'La Tierra deja de rotar en un hemisferio'], 'ayuda': 'Pensá en el eje.'},
      {'cons': 'En una ciudad es de noche. ¿Por qué?', 'ops': ['La rotación la dejó del lado que no mira al Sol', 'El Sol se apagó por unas horas', 'La traslación se detuvo'], 'ayuda': 'Es el giro diario.'}]),
    ('Hemisferio', 'Es cada una de las dos mitades en que se puede dividir el planeta mediante una línea imaginaria.'),
    'El Ecuador separa el hemisferio norte del sur. Para comprobar una explicación conviene ver si sirve para todos los casos: la idea de que el verano llega por la cercanía al Sol falla, porque no logra explicar que los dos hemisferios vivan estaciones contrarias.',
    ['Norte y sur.', 'La explicación debe servir siempre.'])],
  'recuerda': [
    R('Traslación', 'Es el movimiento de la Tierra alrededor del Sol, que se completa en cerca de un año.', 'una vuelta anual'),
    R('Año bisiesto', 'Es el que tiene un día más para compensar las horas que sobran cada año.', 'febrero con 29 días'),
    R('Eje terrestre', 'Es la línea imaginaria que atraviesa el planeta y sobre la cual este gira.', 'inclinado unos 23,5°'),
    R('Órbita', 'Es el camino que describe un astro al moverse alrededor de otro en el espacio.', 'el recorrido alrededor del Sol')]},
 '2': {'temas': [
  T('La red de líneas imaginarias',
    m('capas', items=[
      {'nombre': 'Cuatro líneas clave', 'texto': 'En un globo vemos {{círculos que van de este a oeste|paralelos|Indican posiciones al <b>norte o al sur</b>.}}, con {{el que divide los hemisferios norte y sur|Ecuador|Es el paralelo de <b>0°</b>.}}, y {{semicírculos que van de polo a polo|meridianos|Indican posiciones al <b>este o al oeste</b>.}}, con {{el que se toma como punto de partida|Greenwich|Es el meridiano de <b>0°</b>.}}.', 'cierre': 'Paralelos y meridianos se cruzan y forman una red.'}]),
    m('clasificar_x', consigna='¿La descripción es de un paralelo o de un meridiano?', cajas=['Paralelo', 'Meridiano'], cuantos=6, items=[
      ['Va de este a oeste', 0], ['El Ecuador es el principal', 0], ['Sirve para medir la latitud', 0], ['Va de polo a polo', 1], ['El de Greenwich es el principal', 1], ['Sirve para medir la longitud', 1]]),
    ('Red de coordenadas', 'Es el conjunto de líneas imaginarias que se cruzan sobre el planeta y permiten indicar dónde está un lugar.'),
    'Esas líneas no se ven en el terreno: son una convención que se dibuja en globos y mapas. Los paralelos son círculos que se achican hacia los polos. Los meridianos, en cambio, tienen todos el mismo largo y se juntan en el polo norte y en el polo sur.',
    ['Son imaginarias.', 'Se cruzan entre sí.']),
  T('Latitud y longitud',
    m('coordenadas'),
    m('coordenadas_x'),
    ('Latitud y longitud', 'La latitud mide la distancia en grados al Ecuador y la longitud mide la distancia en grados a Greenwich.'),
    'La latitud va de 0 a 90 grados y se indica como norte o sur. La longitud llega hasta 180 grados y se indica como este u oeste. Sin esas letras el dato queda incompleto, porque el mismo número puede corresponder a lugares muy alejados entre sí.',
    ['Latitud: norte o sur.', 'Longitud: este u oeste.']),
  T('Leer coordenadas',
    m('transformar', rotulo='Ubicar', items=[
      {'nombre': 'Un punto en 12° S, 77° O', 'antes': 'Tenemos las coordenadas 12° S, 77° O.', 'pasos': [
        {'v': '12° S: {{al sur del Ecuador}}.', 'txt': 'Es la latitud.'},
        {'v': '77° O: {{al oeste de Greenwich}}.', 'txt': 'Es la longitud.'},
        {'v': 'El cruce está cerca de {{Lima}}.', 'txt': 'Las dos líneas señalan el lugar.'},
        {'v': 'En un GPS se escribe {{−12, −77}}.', 'txt': 'El signo menos indica sur y oeste.'}], 'cierre': 'Primero la latitud y después la longitud.'}]),
    m('elegir_x', consigna='Elegí las coordenadas que corresponden a cada descripción.', items=[
      {'cons': 'Un lugar al norte del Ecuador y al este de Greenwich.', 'ops': ['40° N, 30° E', '40° S, 30° E', '40° N, 30° O'], 'ayuda': 'N y E.'},
      {'cons': 'Un lugar al sur del Ecuador y al este de Greenwich.', 'ops': ['20° S, 45° E', '20° N, 45° E', '20° S, 45° O'], 'ayuda': 'S y E.'}]),
    ('Coordenadas geográficas', 'Son el par de datos, latitud y longitud, que señala la posición de un punto sobre la superficie terrestre.'),
    'Se leen siempre las dos: la primera dice a qué altura está el lugar respecto del Ecuador y la segunda hacia qué lado de Greenwich queda. Los teléfonos y navegadores usan este mismo sistema, muchas veces con decimales y con signos en lugar de letras.',
    ['Se usan las dos.', 'El GPS usa signos.'])],
  'recuerda': [
    R('Ecuador', 'Es el paralelo de cero grados que separa el hemisferio norte del hemisferio sur.', 'latitud 0°'),
    R('Greenwich', 'Es el meridiano de cero grados que se toma como referencia para medir la longitud.', 'longitud 0°'),
    R('Paralelo', 'Es una línea imaginaria que rodea la Tierra de este a oeste, igual que el Ecuador.', 'un círculo hacia los lados'),
    R('Meridiano', 'Es una línea imaginaria que une los dos polos pasando por la superficie terrestre.', 'de polo a polo')]},
 '3': {'temas': [
  T('Las franjas horarias',
    m('husos'),
    m('husos_x'),
    ('Huso horario', 'Es cada una de las franjas de quince grados de longitud en que se divide el planeta para ordenar la hora.'),
    'Como la Tierra da una vuelta de 360 grados en 24 horas, a cada hora le corresponden 15 grados. En la práctica, los límites suelen seguir fronteras de países y algunos usan diferencias de media hora, por eso los mapas de husos no muestran franjas perfectamente rectas.',
    ['15° equivalen a una hora.', 'Los límites siguen fronteras.']),
  T('Calcular la hora',
    m('transformar', rotulo='Hora', items=[
      {'nombre': 'De Buenos Aires a Madrid', 'antes': 'En Buenos Aires (UTC −3) son las 9. Queremos la hora de Madrid (UTC +1).', 'pasos': [
        {'v': 'De −3 a +1 hay {{4 horas}}.', 'txt': 'Calculamos la diferencia entre husos.'},
        {'v': 'Madrid está {{al este}}.', 'txt': 'Allí es más tarde.'},
        {'v': '9 + 4 = {{13}}', 'txt': 'Sumamos la diferencia.'},
        {'v': 'En Madrid son las {{13 h}}.', 'txt': 'No consideramos el horario de verano.'}], 'cierre': 'Hacia el este se suma y hacia el oeste se resta.'}]),
    m('completar_x', consigna='Cuando en Buenos Aires (UTC −3) son las 10, completá.', items=[
      {'texto': 'En Londres (UTC 0) son las [[13/7/10]] y en Los Ángeles (UTC −8) son las [[5/15/10]].'},
      {'texto': 'En Madrid (UTC +1) son las [[14/6/11]] y en Tokio (UTC +9) son las [[22/10/16]].'}]),
    ('UTC', 'Es la referencia horaria internacional a partir de la cual se indica cuántas horas se suman o restan.'),
    'Para comparar dos ciudades primero calculamos cuántas horas separan sus husos. Si el destino queda más al este según esos valores, sumamos, y si queda más al oeste, restamos. Cuando el resultado pasa de las 24 o queda debajo de cero, cambia también el día.',
    ['Primero la diferencia.', 'Después sumar o restar.']),
  T('Cuando cambia la fecha',
    m('marcar', rotulo='Viaje y calendario', items=[
      {'nombre': 'Cruzar cerca del meridiano 180°', 'texto': '{{Un barco avanza hacia el oeste y cruza la línea.|Su calendario <b>suma un día</b>.}} {{Otro avanza hacia el este y la cruza.|Su calendario <b>resta un día</b>.}} {{La línea no es completamente recta.|Se desvía para <b>no dividir algunos países o islas</b>.}}', 'cierre': 'La línea de cambio de fecha ordena el calendario del planeta.'}]),
    m('elegir_x', consigna='Elegí qué pasa en cada caso.', items=[
      {'cons': 'Un avión cruza la línea de cambio de fecha viajando hacia el oeste un lunes.', 'ops': ['Pasa a ser martes', 'Pasa a ser domingo', 'Cambia el año siempre'], 'ayuda': 'Hacia el oeste se suma un día.'},
      {'cons': 'Un barco la cruza hacia el este un viernes.', 'ops': ['Pasa a ser jueves', 'Pasa a ser sábado', 'No cambia nunca la fecha'], 'ayuda': 'Hacia el este se resta.'}]),
    ('Línea de cambio de fecha', 'Es la línea imaginaria, trazada cerca del meridiano de 180 grados, donde se pasa de un día a otro.'),
    'Está del lado opuesto a Greenwich. Quien la cruza hacia el oeste adelanta el calendario un día y quien la cruza hacia el este lo atrasa. No hay que confundir ese cambio con el cálculo de las horas, donde ir hacia el este significa sumar.',
    ['Cerca de los 180°.', 'Cambia el día.'])],
  'recuerda': [
    R('Hacia el este', 'En el cálculo de husos, ir en esa dirección significa que la hora es más tarde.', 'sumar horas'),
    R('Hacia el oeste', 'En el cálculo de husos, ir en esa dirección significa que la hora es más temprano.', 'restar horas'),
    R('Horario de verano', 'Es el adelanto del reloj que algunos países aplican durante una parte del año.', 'una hora más'),
    R('Quince grados', 'Es la porción de longitud que la Tierra gira, aproximadamente, en el transcurso de una hora.', '360 dividido 24')]},
 '4': {'temas': [
  T('Globo o planisferio',
    m('esquema', items=[
      {'nombre': 'Ventajas y límites', 'cols': ['Representación', 'Ventaja', 'Límite'], 'filas': [['Globo', 'conserva mejor formas y tamaños', 'no se ve todo a la vez'], ['Planisferio', 'muestra todo junto', 'deforma al aplanar']], 'inicio': 'Las dos representan <b>el mismo planeta</b>.', 'cierre': 'Se elige según lo que se quiere observar.'}]),
    m('clasificar_x', consigna='¿La característica es del globo terráqueo o del planisferio?', cajas=['Globo', 'Planisferio'], cuantos=6, items=[
      ['Tiene forma casi esférica', 0], ['Hay que girarlo para ver el otro lado', 0], ['Conserva mejor la proporción entre continentes', 0], ['Es una representación plana', 1], ['Permite ver todos los continentes a la vez', 1], ['Puede agrandar mucho las zonas polares', 1]]),
    ('Proyección', 'Es el procedimiento que se usa para trasladar la superficie curva de la Tierra a un mapa plano.'),
    'No se puede aplanar una esfera sin estirar o cortar alguna parte, así que todo planisferio deforma algo: tamaños, formas o distancias. En uno de los más difundidos, Groenlandia aparece comparable con África, aunque en la realidad África es unas catorce veces más grande.',
    ['Aplanar deforma.', 'Hay distintas proyecciones.']),
  T('Elementos y tipos de mapas',
    m('oracion', items=[
      {'nombre': 'Leer un mapa de lluvias', 'partes': [['Lluvias anuales en la provincia', 'Título', 'Dice <b>qué muestra</b>.'], ['Los azules más oscuros indican más lluvia', 'Referencias', 'Explican <b>colores y símbolos</b>.'], ['1 : 1.000.000', 'Escala', 'Indica <b>cuánto se redujo</b> la realidad.'], ['Una flecha que señala el norte', 'Orientación', 'Ayuda a <b>ubicar las direcciones</b>.']], 'cierre': 'Antes de sacar conclusiones, miramos los elementos del mapa.'}]),
    m('unir_x', consigna='Uní cada necesidad con el mapa que conviene.', items=[
      {'pares': [['Ver montañas y ríos', 'Físico'], ['Ver provincias y capitales', 'Político'], ['Ver cuánta gente vive en cada zona', 'Temático']]}]),
    ('Referencias', 'Son el cuadro que explica qué significan los colores, las líneas y los símbolos usados en un mapa.'),
    'Junto con el título, la escala y la orientación, permiten interpretar correctamente la información. Según lo que representan hay mapas físicos, que muestran relieve y aguas, políticos, con límites y capitales, y temáticos, dedicados a un asunto particular como las lluvias.',
    ['Leer las referencias.', 'Cada mapa tiene un propósito.']),
  T('Usar la escala',
    m('escala_mapa'),
    m('escala_mapa_x'),
    ('Escala', 'Es la relación entre una medida tomada en el mapa y la medida que le corresponde en la realidad.'),
    'Si dice 1 : 100.000, cada centímetro dibujado representa 100.000 centímetros reales, que equivalen a un kilómetro. Para saber una distancia se mide con la regla y se multiplica. Esa medida es en línea recta, así que un camino con curvas puede ser más largo.',
    ['Medir y multiplicar.', 'Cuidar las unidades.'])],
  'recuerda': [
    R('Planisferio', 'Es el mapa que representa toda la superficie del planeta sobre una hoja plana.', 'el mapamundi del aula'),
    R('Mapa temático', 'Es el que se dedica a mostrar cómo se distribuye un asunto determinado en un territorio.', 'mapa de lluvias'),
    R('Mapa político', 'Es el que muestra los límites entre países o provincias y sus ciudades principales.', 'provincias y capitales'),
    R('Rosa de los vientos', 'Es el dibujo que indica los puntos cardinales para orientar la lectura del mapa.', 'señala el norte')]},
}

A2 = {
 '1': [
  UNI('Uní cada observación con lo que la explica.', [('Amanece y después anochece', 'rotación'), ('Cambian las estaciones durante el año', 'traslación con el eje inclinado'), ('Cada cuatro años suele haber un 29 de febrero', 'las horas que sobran de la traslación')], 'Mirá qué movimiento interviene.', 'aplicar'),
  MC('Vale dice que en enero hace calor en Argentina porque toda la Tierra está más cerca del Sol. ¿Qué dato muestra el error?', ['En enero es invierno en el hemisferio norte', 'En enero no hay rotación', 'En enero no hay días'], 'En enero es invierno en el hemisferio norte', 'Los hemisferios tienen estaciones opuestas.', 'error'),
  TF('Si en una ciudad del hemisferio sur empieza el invierno, en una del hemisferio norte empieza el verano.', 'Verdadero', 'Las estaciones son opuestas.', 'aplicar'),
  KW('Explicá por qué en un mismo momento es de día en un lugar y de noche en otro.', 'Pensá qué ilumina el Sol y cómo se mueve la Tierra.', [['mitad', 'lado', 'cara', 'parte'], ['rota', 'gira', 'esfer', 'redond', 'ilumina']], 2, 'El Sol ilumina una mitad y la Tierra rota.', 'analizar')],
 '2': [
  CLA('Clasificá cada dato.', ['Latitud', 'Longitud'], [('45° N', 'Latitud'), ('12° S', 'Latitud'), ('70° O', 'Longitud'), ('135° E', 'Longitud')], 'Las letras dan la pista.'),
  MS('Un punto está en 10° S, 60° O. Elegí las DOS afirmaciones correctas.', ['Está al sur del Ecuador', 'Está al oeste de Greenwich', 'Está al norte del Ecuador', 'Está al este de Greenwich'], ['Está al sur del Ecuador', 'Está al oeste de Greenwich'], 'S es sur y O es oeste.', 'analizar'),
  ORD('Ordená estos lugares desde el más cercano al Ecuador hasta el más lejano, mirando su latitud.', ['A: 5° S', 'B: 20° N', 'C: 45° S', 'D: 70° N'], 'Importa el número de grados, sea norte o sur.', 'analizar'),
  LIN('Un apunte tiene un error. Tocalo.', ['La latitud se mide desde el Ecuador.', 'La longitud se mide desde Greenwich.', 'La latitud se indica como este u oeste.'], [2], 'La latitud es norte o sur.')],
 '3': [
  NUM('En Buenos Aires (UTC −3) son las 14. ¿Qué hora es en Londres (UTC 0)? Respondé solo la hora.', 17, 'Hay 3 horas hacia el este.'),
  NUM('En Londres (UTC 0) son las 20. ¿Qué hora es en Nueva York (UTC −5), sin horario de verano? Respondé solo la hora.', 15, '20 menos 5.'),
  MC('En Buenos Aires (UTC −3) son las 18 del martes. ¿Qué momento es en Tokio (UTC +9)?', ['Las 6 del miércoles', 'Las 6 del martes', 'Las 12 del miércoles'], 'Las 6 del miércoles', 'Se suman 12 horas y cambia el día.', 'analizar'),
  FB('A cada hora de diferencia le corresponden aproximadamente ___ grados de longitud.', [['15', 'quince']], '360 dividido 24.', 'aplicar')],
 '4': [
  NUM('En un mapa a escala 1 : 100.000 dos pueblos están a 6 cm. ¿Cuántos kilómetros los separan en línea recta?', 6, 'Cada centímetro es 1 km.'),
  UNI('Uní cada elemento del mapa con lo que permite saber.', [('Título', 'qué se representa'), ('Referencias', 'qué significa cada símbolo'), ('Escala', 'cuánto se redujo la realidad'), ('Orientación', 'hacia dónde está el norte')], 'Cada elemento tiene su función.', 'aplicar'),
  MC('Un alumno compara Groenlandia y África en un planisferio y concluye que miden casi lo mismo. ¿Qué le responderías?', ['Ese planisferio agranda las zonas cercanas a los polos', 'Tiene razón, porque los mapas no deforman', 'Groenlandia es mucho más grande que África'], 'Ese planisferio agranda las zonas cercanas a los polos', 'Toda proyección deforma algo.', 'error'),
  KW('Querés saber dónde llueve más en tu provincia. ¿Qué tipo de mapa usarías y qué parte mirarías para entender los colores?', 'Tipo de mapa y elemento.', [['tematic', 'temátic', 'lluvia'], ['referencia', 'leyenda']], 2, 'Un mapa temático y sus referencias.', 'analizar')],
 '5': [
  ODD('Tres se relacionan con ubicar lugares y uno no. ¿Cuál es el intruso?', ['El año bisiesto', 'La latitud', 'La longitud', 'El meridiano de Greenwich'], 'El año bisiesto', 'Tiene que ver con el calendario.', 'analizar'),
  UNI('Repaso: uní cada pista con su concepto.', [('Giro diario', 'rotación'), ('Distancia en grados al Ecuador', 'latitud'), ('Franja de 15 grados', 'huso horario'), ('Cuánto se achicó la realidad', 'escala')], 'Son temas de toda la misión.'),
  NUM('En un mapa a escala 1 : 1.000.000 hay 3 cm entre dos ciudades. ¿Cuántos kilómetros son en línea recta?', 30, 'Cada centímetro son 10 km.'),
  TF('Al viajar hacia el este según los husos, la hora indicada suele ser más temprana.', 'Falso', 'Hacia el este es más tarde.', 'aplicar')],
}

E2 = [
 [1, MC('¿Qué movimiento de la Tierra produce la sucesión del día y la noche?', ['La rotación', 'La traslación', 'El movimiento de la Luna'], 'La rotación', 'Es el giro sobre su eje.')],
 [1, MS('Elegí los DOS factores que juntos explican las estaciones.', ['La inclinación del eje', 'La traslación', 'La fase de la Luna', 'La hora del reloj'], ['La inclinación del eje', 'La traslación'], 'Cambian la forma en que llegan los rayos.')],
 [1, FB('La Tierra tarda cerca de 365 días y casi 6 horas en completar su movimiento de ___.', [['traslación', 'traslacion']], 'Es la vuelta al Sol.')],
 [2, UNI('Uní cada línea o medida con su definición.', [('Ecuador', 'paralelo de 0°'), ('Greenwich', 'meridiano de 0°'), ('Latitud', 'distancia en grados al Ecuador'), ('Longitud', 'distancia en grados a Greenwich')], 'Las dos referencias.')],
 [2, MC('¿Cuáles son las coordenadas de un punto al norte del Ecuador y al oeste de Greenwich?', ['25° N, 80° O', '25° S, 80° O', '25° N, 80° E'], '25° N, 80° O', 'Norte y oeste.')],
 [2, TF('Para ubicar un punto con precisión alcanza con indicar solamente su latitud.', 'Falso', 'También se necesita la longitud.', 'analizar')],
 [3, NUM('En Buenos Aires (UTC −3) son las 8. ¿Qué hora es en Madrid (UTC +1)? Respondé solo la hora.', 12, 'Se suman 4 horas.')],
 [3, NUM('En Buenos Aires (UTC −3) son las 11. ¿Qué hora es en Los Ángeles (UTC −8)? Respondé solo la hora.', 6, 'Se restan 5 horas.')],
 [3, MC('Al cruzar la línea de cambio de fecha hacia el oeste, ¿qué ocurre?', ['Se suma un día', 'Se resta un día', 'Se resta un mes'], 'Se suma un día', 'Hacia el oeste se adelanta el calendario.')],
 [4, CLA('¿Qué tipo de mapa es cada uno?', ['Físico', 'Político', 'Temático'], [('Muestra sierras y ríos', 'Físico'), ('Muestra países y capitales', 'Político'), ('Muestra la cantidad de lluvia', 'Temático')], 'Mirá qué representa.')],
 [4, NUM('En un mapa a escala 1 : 500.000 hay 4 cm entre dos puntos. ¿Cuántos kilómetros son?', 20, 'Cada centímetro son 5 km.')],
 [4, MC('¿Qué ventaja tiene un planisferio frente a un globo?', ['Permite ver toda la superficie a la vez', 'No deforma nada', 'Tiene la forma real del planeta'], 'Permite ver toda la superficie a la vez', 'Aunque deforma.')],
 [4, KW('¿Por qué un planisferio no puede mostrar la Tierra sin deformaciones?', 'Compará su forma con la del planeta.', [['plan', 'aplan'], ['esfer', 'redond', 'curv', 'estir']], 2, 'Porque pasa una superficie curva a un plano.', 'analizar')],
]

CARP = {
 1: {
  '1': [('Una investigadora estudia las costumbres, fiestas y creencias de una comunidad. ¿Qué disciplina se ocupa especialmente de las culturas?', ['antropologia', 'antropología', 'la antropología'], 'Antropología.', 'aplicar'),
        ('Un sindicato, el gobierno y un grupo de vecinos intervienen en un conflicto. ¿Cómo se llama a quienes participan con sus intereses?', ['actores sociales', 'actores', 'actor social'], 'Actores sociales.', 'aplicar'),
        ('Un pueblo creció por el tren, las tierras fértiles y la llegada de familias. ¿Cómo se llama explicar un hecho con varias causas combinadas?', ['multicausalidad', 'la multicausalidad'], 'Multicausalidad.', 'analizar'),
        ('Un compañero dice que la geografía es la que estudia cómo se producen y reparten los bienes. ¿Qué disciplina se ocupa sobre todo de eso?', ['economia', 'economía', 'la economía'], 'La economía.', 'error')],
  '2': [('La plaza de un pueblo se mantiene en el mismo lugar desde hace ochenta años. ¿Es un cambio o una continuidad?', ['continuidad', 'una continuidad'], 'Una continuidad.', 'aplicar'),
        ('Donde antes había una laguna hoy se levanta un barrio. ¿Es un cambio o una continuidad?', ['cambio', 'un cambio'], 'Un cambio.', 'aplicar'),
        ('Un grupo estudia solamente los problemas de transporte de su barrio. ¿Qué escala está usando: local o mundial?', ['local', 'escala local', 'la local'], 'Local.', 'analizar'),
        ('Un compañero dice que la que estudia sobre todo las sociedades en el tiempo es la geografía. ¿Qué disciplina es en realidad?', ['historia', 'la historia'], 'La historia.', 'error')],
  '3': [('Para investigar el año 1920 se usa una carta escrita ese mismo año. ¿Es una fuente primaria o secundaria?', ['primaria', 'fuente primaria'], 'Primaria.', 'aplicar'),
        ('Una historiadora publica hoy un libro sobre la vida en 1920. Para estudiar esa época, ¿es una fuente primaria o secundaria?', ['secundaria', 'fuente secundaria'], 'Secundaria.', 'aplicar'),
        ('Una alumna graba a su abuelo contando cómo viajaba a la escuela. ¿Qué tipo de fuente es según su forma?', ['oral', 'fuente oral'], 'Oral.', 'aplicar'),
        ('Un compañero dice que una vasija antigua es una fuente escrita, aunque no tiene letras. ¿Qué tipo de fuente es según su forma?', ['material', 'fuente material'], 'Material.', 'error')],
  '4': [('Un documento histórico está fechado en el año 1536. ¿A qué siglo pertenece? Escribilo en números romanos.', ['xvi', 'siglo xvi'], 'Siglo XVI.', 'aplicar'),
        ('Un edificio se construyó en 1905 y se restauró en 2005. ¿Cuántos años pasaron entre las dos fechas? Respondé el número.', ['100', '100 años', 'cien'], '100 años.', 'aplicar'),
        ('Dos hechos ocurrieron en el 900 a. C. y en el 300 a. C. Escribí el año del más antiguo de los dos.', ['900 a. c.', '900 a.c.', '900 ac', '900'], '900 a. C.', 'analizar'),
        ('Un compañero ubicó el año 1700 en el siglo XVIII. ¿A qué siglo pertenece en realidad ese año redondo?', ['xvii', 'siglo xvii'], 'Siglo XVII.', 'error')]},
 2: {
  '1': [('En una ciudad se hace de día y, horas después, de noche. ¿Qué movimiento de la Tierra lo produce?', ['rotacion', 'rotación', 'la rotación'], 'La rotación.', 'aplicar'),
        ('La Tierra completa una vuelta alrededor del Sol en aproximadamente un año. ¿Cómo se llama ese movimiento?', ['traslacion', 'traslación', 'la traslación'], 'La traslación.', 'aplicar'),
        ('En el hemisferio norte comienza el verano. ¿Qué estación comienza al mismo tiempo en el hemisferio sur?', ['invierno', 'el invierno'], 'El invierno.', 'analizar'),
        ('Un compañero dice que hay estaciones porque cambia mucho la distancia al Sol. ¿Qué característica del eje terrestre es clave para explicarlas?', ['inclinacion', 'inclinación', 'su inclinación', 'que está inclinado', 'inclinado'], 'Su inclinación.', 'error')],
  '2': [('Un punto se encuentra exactamente sobre la línea de latitud cero grados. ¿Cómo se llama esa línea?', ['ecuador', 'el ecuador'], 'El Ecuador.', 'aplicar'),
        ('Un barco informa que está a 30 grados al oeste de Greenwich. ¿Está informando su latitud o su longitud?', ['longitud', 'su longitud'], 'La longitud.', 'aplicar'),
        ('Un mapa muestra una línea imaginaria que une el polo norte con el polo sur. ¿Qué tipo de línea es?', ['meridiano', 'un meridiano'], 'Un meridiano.', 'aplicar'),
        ('Un compañero escribió las coordenadas de Buenos Aires como 34° N, 58° O. ¿Qué letra tiene que usar en la latitud?', ['s', 'sur'], 'S.', 'error')],
  '3': [('En Buenos Aires (UTC −3) son las 16. ¿Qué hora es en Londres (UTC 0)? Respondé solo el número.', ['19', '19 h', '19:00'], 'Las 19.', 'aplicar'),
        ('En Madrid (UTC +1) son las 15. ¿Qué hora es en Buenos Aires (UTC −3)? Respondé solo el número.', ['11', '11 h', '11:00'], 'Las 11.', 'aplicar'),
        ('Un viajero cruza la línea de cambio de fecha hacia el este un día sábado. ¿Qué día pasa a ser?', ['viernes', 'el viernes'], 'Viernes.', 'analizar'),
        ('Un compañero dice que cada huso horario abarca 24 grados de longitud. ¿Cuántos grados abarca en realidad?', ['15', '15 grados', '15°', 'quince'], '15 grados.', 'error')],
  '4': [('En un mapa a escala 1 : 100.000 un camino recto mide 9 cm. ¿Cuántos kilómetros representa? Respondé el número.', ['9', '9 km'], '9 km.', 'aplicar'),
        ('Una guía necesita ver el relieve, las montañas y los ríos de una zona. ¿Qué tipo de mapa le conviene?', ['fisico', 'físico', 'mapa físico', 'mapa fisico'], 'Físico.', 'aplicar'),
        ('En un mapa aparecen puntos rojos y no se sabe qué representan. ¿Qué elemento del mapa hay que consultar?', ['referencias', 'las referencias', 'leyenda', 'la leyenda'], 'Las referencias.', 'analizar'),
        ('Un compañero afirma que el planisferio conserva todos los tamaños reales. ¿Qué forma tiene la representación que los conserva mejor: globo o planisferio?', ['globo', 'el globo', 'globo terraqueo', 'globo terráqueo'], 'El globo.', 'error')]},
}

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
    guardar(os.path.join(RAIZ, f'contenido/sociales-1/mision-{n}/mision-{n}.json'), ajustes=ajustar(L, A, E, CARP[n]))
