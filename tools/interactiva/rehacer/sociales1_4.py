# Ciencias Sociales I · Misión 4 (variante): lección interactiva, actividades, generales, examen y versión para otros países.
# Las clases animadas NO se tocan.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.dirname(__file__))
from armar import *
from lengua1_1_2 import MC, TF, ORD, UNI, CLA, MS, KW, FB, ODD
RAIZ = os.path.join(os.path.dirname(__file__), '..', '..', '..')
def NUM(p, v, e, n='aplicar'): return {"t": "numeric", "p": p, "o": {}, "r": {"acepta": [v]}, "e": e, "n": n}
def SH(p, ac, e, n='aplicar'): return {"t": "short_answer", "p": p, "o": {}, "r": {"acepta": ac}, "e": e, "n": n}
def X(motor, consigna, items, **k): return m(motor, consigna=consigna, items=items, **k)
def LH(items): return m('linea_historica', items=[{'t': t, 'a': a, 'e': e} for t, a, e in items])
ESTADO = {'Atlántico': 'en el Atlántico', 'Índico': 'en el Índico', 'Pacífico': 'en el Pacífico', 'Glacial Ártico': 'en el Ártico', 'Ciudad de salida': 'en la ciudad de salida', 'Control de salida': 'en el primer control', 'El límite': 'sobre la línea del límite', 'Control de ingreso': 'en el segundo control', 'Ciudad de llegada': 'en la ciudad de llegada', 'Negociación': 'texto en discusión', 'Firma': 'texto firmado', 'Aprobación interna': 'texto aprobado en el país', 'Ratificación': 'acuerdo ratificado', 'Aplicación': 'acuerdo en vigencia', 'Río original': 'río libre', 'Obra': 'río en obra', 'Embalse': 'agua embalsada', 'Nuevos usos': 'ambiente transformado', 'Base: 24°': '24 grados', '1 km: 18°': '18 grados', '2 km: 12°': '12 grados', '3 km: 6°': '6 grados', '4 km: 0°': '0 grados', 'Pastizal': 'pastizal natural', 'Ganadería': 'campo ganadero', 'Agricultura': 'campo sembrado', 'Ciudades y puertos': 'región transformada'}
def REC(nombre, ficha, est): return m('recorrido', items=[{'nombre': nombre, 'ficha': ficha, 'est': [list(x) + [ESTADO[x[0]]] for x in est]}])

L = {
'1': {'temas': [
 T('Las cuatro esferas', m('esquema', items=[{'nombre': 'Las partes del planeta', 'raiz': 'La Tierra', 'ramas': [['Litósfera', ['rocas y suelo'], 'Es la capa <b>sólida</b>.'], ['Hidrósfera', ['agua'], 'Incluye el agua <b>líquida, sólida y en vapor</b>.'], ['Atmósfera', ['aire'], 'Es la capa de <b>gases</b>.'], ['Biósfera', ['seres vivos'], 'Es donde hay <b>vida</b>.']], 'cierre': 'Las cuatro se relacionan todo el tiempo.'}]),
   X('clasificar_x', '¿A qué esfera pertenece cada elemento?', [['Una montaña', 0], ['El suelo de un campo', 0], ['Un glaciar', 1], ['Un lago', 1], ['El oxígeno del aire', 2], ['La capa de ozono', 2], ['Un bosque con sus animales', 3], ['Las bacterias', 3]], cajas=['Litósfera', 'Hidrósfera', 'Atmósfera', 'Biósfera'], cuantos=6),
   ('Biósfera', 'Es el conjunto de los seres vivos y de los lugares del planeta donde la vida puede desarrollarse.'),
   'Para estudiar la Tierra conviene separarla en partes, aunque en la realidad funcionan juntas. Una planta tiene raíces en el suelo, absorbe agua, toma gases del aire y forma parte de los seres vivos, así que conecta las cuatro esferas a la vez.',
   ['Cuatro esferas.', 'Todas se conectan.']),
 T('El agua conecta todo', m('ciclo', ciclo='agua'), m('ciclo_x', ciclo='agua'),
   ('Ciclo del agua', 'Es el recorrido continuo por el cual el agua cambia de estado y pasa de un lugar a otro.'),
   'Casi toda el agua del planeta es salada y está en los océanos. De la poca que es dulce, la mayor parte se encuentra congelada o bajo tierra, de modo que la que vemos en ríos y lagos es una porción muy pequeña que conviene cuidar.',
   ['La mayoría es salada.', 'El agua dulce es escasa.']),
 T('El ambiente', REC('Cómo una represa cambia un ambiente', '🏞️', [['Río original', '🌊', 'el agua corre y los seres vivos se adaptaron a ese caudal'], ['Obra', '🏗️', 'la sociedad construye un muro para producir electricidad'], ['Embalse', '💧', 'el agua se acumula y cubre tierras que antes estaban secas'], ['Nuevos usos', '💡', 'hay energía y riego, y cambia la vida de plantas, animales y personas']]),
   X('elegir_x', 'Elegí la respuesta correcta.', [{'cons': '¿Qué incluye un ambiente?', 'ops': ['Elementos naturales y sociales relacionados', 'Solo plantas y animales', 'Solo lo que construyen las personas'], 'ayuda': 'Pensá en las dos clases de elementos.'}, {'cons': 'En un campo sembrado, ¿cuál es un elemento social?', 'ops': ['El sistema de riego', 'La lluvia', 'El relieve'], 'ayuda': 'Buscá lo que hicieron las personas.'}]),
   ('Ambiente', 'Es el resultado de las relaciones entre los elementos de la naturaleza y las actividades de una sociedad.'),
   'No hace falta que un lugar esté intacto para llamarlo ambiente: una ciudad también lo es. Cuando una sociedad modifica algo, como al hacer una obra o sembrar un campo, esa decisión repercute en el suelo, el agua, el aire y los seres vivos.',
   ['Natural y social.', 'Los cambios repercuten.'])],
 'recuerda': [
   R('Litósfera', 'Es la capa sólida y externa de la Tierra, formada por rocas y cubierta en parte por suelo.', 'una cordillera'),
   R('Hidrósfera', 'Es el conjunto de toda el agua del planeta, en cualquiera de sus estados.', 'un glaciar'),
   R('Atmósfera', 'Es la capa de gases que rodea al planeta y permite que haya vida.', 'el aire que respiramos'),
   R('Elemento social', 'Es aquello que las personas construyen o producen dentro de un ambiente.', 'una ruta')]},
'2': {'temas': [
 T('Tiempo y clima', m('grafico', items=[{'nombre': 'Temperatura de una semana', 'x': 'día', 'y': 'grados', 'series': [{'n': 'esta semana', 'pts': [[1, 18], [2, 24], [3, 15], [4, 11], [5, 17], [6, 22], [7, 20]]}], 'marcas': [], 'cierre': 'En pocos días la temperatura sube y baja: eso es el estado del tiempo. Para conocer el clima hacen falta muchos años de datos.'}]),
   X('clasificar_x', '¿La frase habla del tiempo o del clima?', [['Hoy llueve en la ciudad', 0], ['Mañana va a hacer calor', 0], ['Esta tarde habrá viento fuerte', 0], ['En esa región los inviernos son fríos', 1], ['En el desierto casi nunca llueve', 1], ['La selva es calurosa y húmeda todo el año', 1]], cajas=['Tiempo', 'Clima'], cuantos=6),
   ('Clima', 'Es el conjunto de condiciones de la atmósfera que se repiten en un lugar a lo largo de muchos años.'),
   'El estado del tiempo describe lo que ocurre en un momento y puede cambiar en pocas horas. Para describir un clima, en cambio, los especialistas reúnen mediciones durante unos treinta años y buscan las regularidades de la temperatura y de las lluvias.',
   ['Tiempo: un momento.', 'Clima: muchos años.']),
 T('Factores del clima', REC('Subimos una montaña', '🥾', [['Base: 24°', '🌳', 'abajo, a poca altura, hace más calor'], ['1 km: 18°', '🌲', 'el aire se enfría unos seis grados'], ['2 km: 12°', '🌿', 'la vegetación empieza a cambiar'], ['3 km: 6°', '🪨', 'quedan pocas plantas'], ['4 km: 0°', '🏔️', 'puede haber nieve y hielo']]),
   X('unir_x', 'Uní cada caso con el factor que lo explica.', [{'pares': [['La cima de una montaña es más fría que su base', 'altura'], ['Cerca del Ecuador hace más calor que cerca de los polos', 'latitud'], ['Una ciudad costera tiene temperaturas más suaves', 'cercanía al mar'], ['Una corriente fría baja la temperatura de la costa', 'corrientes marinas']]}]),
   ('Factor del clima', 'Es una característica de un lugar que influye en sus temperaturas, sus lluvias o sus vientos.'),
   'La latitud cambia la forma en que llegan los rayos del Sol, y la altura hace que el aire se enfríe a medida que subimos. También influyen la distancia al mar, los vientos y las corrientes, por eso dos lugares alineados en el mapa pueden ser muy distintos.',
   ['Latitud y altura.', 'Mar, vientos y corrientes.']),
 T('Los biomas', m('biomas'), m('biomas_x'),
   ('Bioma', 'Es una gran región con un clima parecido, donde viven plantas y animales adaptados a esas condiciones.'),
   'El clima influye en la vegetación, y la vegetación influye en los animales que pueden alimentarse y refugiarse allí. Por esa cadena encontramos paisajes parecidos en continentes muy lejanos, aunque las especies que viven en cada uno no sean exactamente las mismas.',
   ['Clima, plantas y animales.', 'Hay biomas en varios continentes.'])],
 'recuerda': [
   R('Latitud', 'Es la distancia en grados desde el Ecuador, que influye mucho en la temperatura.', 'zonas polares frías'),
   R('Precipitaciones', 'Es el agua que cae desde las nubes en forma de lluvia, nieve o granizo.', 'una nevada'),
   R('Taiga', 'Es el bosque de coníferas de las regiones frías del norte del planeta.', 'bosques de Siberia'),
   R('Sabana', 'Es un paisaje cálido de pastos altos con árboles dispersos y una estación seca.', 'centro de África')]},
'3': {'temas': [
 T('La cuenca del Amazonas', m('cuenca'), m('cuenca_x'),
   ('Cuenca hidrográfica', 'Es todo el territorio cuyas aguas terminan llegando a un mismo río principal y a sus afluentes.'),
   'La Amazonia se organiza alrededor de la cuenca del río Amazonas y se extiende por varios países de América del Sur. Su selva guarda una enorme biodiversidad y devuelve mucha humedad al aire, así que lo que le pasa importa también lejos de allí.',
   ['Varios países la comparten.', 'Enorme biodiversidad.']),
 T('Andes y Atacama', m('relieve', forma='dos'),
   X('elegir_x', 'Elegí la respuesta correcta.', [{'cons': '¿Qué mineral de la región andina se usa en las baterías?', 'ops': ['Litio', 'Sal de mesa', 'Arcilla'], 'ayuda': 'Se usa en celulares.'}, {'cons': '¿Por qué se destaca el desierto de Atacama?', 'ops': ['Es de los lugares más secos del mundo', 'Es la selva más grande', 'Está cubierto de hielo'], 'ayuda': 'Casi no llueve.'}]),
   ('Cordillera', 'Es un conjunto largo de montañas unidas entre sí que puede recorrer grandes distancias y varios países.'),
   'La cordillera de los Andes recorre el oeste de América del Sur y modifica los climas, porque frena vientos húmedos. De sus regiones se extraen minerales como el cobre y el litio, muy buscados en el mundo, y en el norte de Chile se encuentra el árido Atacama.',
   ['Los Andes influyen en el clima.', 'Hay cobre y litio.']),
 T('La Pampa transformada', REC('Cómo cambió el pastizal', '🌾', [['Pastizal', '🌱', 'predominaban los pastos, con venados y ñandúes'], ['Ganadería', '🐄', 'se criaron grandes cantidades de ganado'], ['Agricultura', '🚜', 'muchos campos pasaron a sembrarse'], ['Ciudades y puertos', '🚢', 'la producción se transporta y se vende a otros países']]),
   X('unir_x', 'Uní cada ambiente con una característica.', [{'pares': [['Amazonia', 'selva enorme y muy húmeda'], ['Andes', 'larga cadena de montañas'], ['Atacama', 'desierto muy árido'], ['Pampa', 'pastizal de suelos fértiles']]}]),
   ('Pastizal', 'Es un ambiente de clima templado donde predominan los pastos y casi no crecen árboles de forma natural.'),
   'La llanura pampeana de la Argentina y Uruguay tiene suelos muy fértiles, y por eso se transformó muchísimo con la ganadería y la agricultura. Hoy aporta cereales, aceites y carne a muchos países, pero quedan pocos sectores donde se conserva el pastizal original.',
   ['Suelos fértiles.', 'Ambiente muy transformado.'])],
 'recuerda': [
   R('Biodiversidad', 'Es la gran variedad de seres vivos que habitan un lugar y se relacionan entre sí.', 'miles de especies amazónicas'),
   R('Deforestación', 'Es la eliminación de grandes superficies de bosque, muchas veces para ganadería o cultivos.', 'desmonte para sembrar'),
   R('Recurso natural', 'Es un elemento de la naturaleza que una sociedad aprovecha para satisfacer necesidades.', 'el cobre'),
   R('Árido', 'Es el ambiente en el que llueve muy poco y el agua resulta escasa.', 'el desierto de Atacama')]},
'4': {'temas': [
 T('Leer un climograma', m('climograma'), m('climograma_x', modo='tipo'),
   ('Climograma', 'Es un gráfico que muestra juntas las temperaturas y las lluvias de cada mes en un lugar.'),
   'Para leerlo conviene mirar primero de qué lugar son los datos y después seguir un orden. Las barras indican cuánta agua cae y la línea marca cómo cambia la temperatura, por eso hay dos escalas distintas, una a cada lado del gráfico.',
   ['Barras: lluvias.', 'Línea: temperatura.']),
 T('La amplitud térmica', m('grafico', items=[{'nombre': 'Temperatura media de un lugar', 'x': 'mes', 'y': 'grados', 'series': [{'n': 'media', 'pts': [[1, 26], [3, 22], [5, 15], [7, 11], [9, 15], [11, 22]]}], 'marcas': [], 'cierre': 'La más alta es 26 y la más baja es 11: restamos y la diferencia es de 15 grados.'}]),
   m('grafico_x', items=[{'nombre': 'Temperatura media de otro lugar', 'x': 'mes', 'y': 'grados', 'series': [{'n': 'media', 'pts': [[1, 8], [3, 13], [5, 19], [7, 25], [9, 20], [11, 11]]}], 'marcas': [], 'cierre': ''}]),
   ('Amplitud térmica', 'Es la diferencia entre la temperatura más alta y la más baja de un período en un lugar.'),
   'Se calcula con una resta y sirve para comparar lugares. Cuando el resultado es pequeño, las temperaturas casi no cambian durante el año, como ocurre cerca del Ecuador; cuando es grande, las estaciones se distinguen mucho entre sí y hay que prepararse para ambas.',
   ['Máxima menos mínima.', 'Sirve para comparar.']),
 T('Mapas temáticos', m('tematico'), m('tematico_x'),
   ('Mapa temático', 'Es un mapa que representa la distribución de un solo tema sobre un territorio mediante colores o símbolos.'),
   'Antes de sacar conclusiones hay que leer el título y las referencias, porque cada color tiene un significado propio. Después se buscan dónde se concentra el dato y dónde aparece poco, y recién entonces se pueden pensar explicaciones usando otros conocimientos.',
   ['Leé título y referencias.', 'Buscá cómo se reparte.'])],
 'recuerda': [
   R('Referencias', 'Es el cuadro que explica qué significa cada color o símbolo usado en un mapa.', 'verde: selva'),
   R('Precipitación anual', 'Es la suma del agua que cae durante los doce meses en un lugar.', 'sumar las doce barras'),
   R('Hemisferio', 'Es cada una de las dos mitades de la Tierra, separadas por una línea imaginaria.', 'el hemisferio sur'),
   R('Dato extremo', 'Es el valor más alto o el más bajo que aparece en un conjunto de datos.', 'el mes más lluvioso')]},
}
# Versión para otros países
for b in L['3']['temas'][2]['explicacion']:
    if b['tipo'] == 'parrafo': b['neutro'] = {'texto': 'Las llanuras de pastizal del sudeste de América del Sur, como las de Uruguay, tienen suelos muy fértiles, y por eso se transformaron muchísimo con la ganadería y la agricultura. Hoy aportan cereales, aceites y carne a muchos países, pero quedan pocos sectores donde se conserva el pastizal original.'}

def CU(p, e): return UNI(p, [('Naciente', '1'), ('Afluente', '2'), ('Desembocadura', '6'), ('Divisoria de aguas', '7')], e)

A = {
'1': [
 CLA('[[esquema]] Completá el esquema de las esferas.', ['Litósfera', 'Hidrósfera', 'Atmósfera'], [('Una roca', 'Litósfera'), ('Un río', 'Hidrósfera'), ('El viento', 'Atmósfera'), ('Un témpano', 'Hidrósfera')], 'Sólido, agua o gases.'),
 UNI('[[memorama]] Uní cada elemento con su esfera.', [('Suelo', 'litósfera'), ('Océano', 'hidrósfera'), ('Oxígeno del aire', 'atmósfera'), ('Hongos y animales', 'biósfera')], 'Pensá de qué está hecho.'),
 ORD('[[etapas]] Ordená una parte del ciclo del agua, empezando por el calor del Sol.', ['El agua del mar se evapora', 'El vapor se condensa en nubes', 'Llueve', 'El agua corre y se infiltra'], 'Primero sube y después cae.'),
 MC('Sofi dice que una ciudad no es un ambiente porque está construida. ¿Qué le responderías?', ['Que sí lo es: une lo natural y lo social', 'Que es así: solo hay ambiente sin gente', 'Que solo lo es si tiene una gran selva'], 'Que sí lo es: une lo natural y lo social', 'Una ciudad también es un ambiente.', 'error')],
'2': [
 CLA('[[bioma]] Llevá cada ser vivo a su bioma.', ['Selva', 'Desierto', 'Tundra'], [('Lianas', 'Selva'), ('Cactus', 'Desierto'), ('Musgos sobre suelo congelado', 'Tundra'), ('Monos entre árboles altos', 'Selva')], 'Mirá el clima de cada uno.'),
 UNI('[[memorama]] Uní cada pista con su factor del clima.', [('Subir una montaña', 'altura'), ('Estar cerca del Ecuador', 'latitud'), ('Vivir en la costa', 'cercanía al mar'), ('Aire que se mueve', 'vientos')], 'Qué cambia en cada caso.'),
 NUM('En una ladera la temperatura baja unos 6 grados cada 1000 metros. Abajo hay 20 grados. ¿Cuántos habrá 2000 metros más arriba?', 8, 'Son dos tramos: 20 menos 12.'),
 TF('Que hoy llueva en un lugar alcanza para afirmar que su clima es lluvioso.', 'Falso', 'El clima se define con muchos años de datos.', 'analizar')],
'3': [
 CU('[[cuenca]] Tocá cada parte de una cuenca y elegí su número.', 'Seguí el agua desde lo alto hasta el mar.'),
 CLA('[[arbol:El desmonte en la selva]] Clasificá cada idea.', ['Causa', 'Consecuencia'], [('Abrir campos para criar ganado', 'Causa'), ('Sembrar grandes cultivos', 'Causa'), ('Pérdida de hábitat para animales', 'Consecuencia'), ('Suelos más expuestos a la erosión', 'Consecuencia')], 'Qué lo provoca y qué trae.', 'analizar'),
 MS('Elegí las DOS características de la región pampeana.', ['Suelos fértiles', 'Predominio de pastos', 'Hielo permanente', 'Selva en varios pisos'], ['Suelos fértiles', 'Predominio de pastos'], 'Es un pastizal templado.'),
 KW('Una empresa quiere extraer litio en una zona seca. Nombrá un beneficio y un cuidado necesario.', 'Pensá en la economía y en el agua.', [['trabaj', 'empleo', 'bateri', 'dinero', 'vender', 'ingreso', 'econom'], ['agua', 'contamin', 'suelo', 'comunidad', 'poblacion', 'ambiente']], 2, 'Puede generar ingresos, pero hay que cuidar el agua y a las comunidades.', 'analizar')],
'4': [
 NUM('[[climograma:3]] Tocá los meses del climograma. ¿Cuál es la amplitud térmica, en grados?', 17, 'La máxima es 25 y la mínima es 8.'),
 NUM('[[recta:0:30:1]] En un lugar la media más alta es 24 grados y la más baja es 10. Marcá la amplitud térmica.', 14, '24 menos 10.'),
 FB('En un climograma, las barras muestran las ___.', [['precipitaciones', 'lluvias']], 'La línea muestra la temperatura.'),
 ORD('[[etapas]] Ordená los pasos para leer un mapa temático.', ['Leer el título', 'Mirar las referencias', 'Observar dónde se concentra el dato', 'Sacar una conclusión'], 'Primero entender y después concluir.')],
'5': [
 CLA('[[bioma]] Repaso: cada paisaje a su lugar.', ['Pastizal', 'Estepa', 'Bosque templado'], [('Pastos y casi ningún árbol', 'Pastizal'), ('Arbustos bajos con viento y frío seco', 'Estepa'), ('Pinos altos con lluvia y nieve', 'Bosque templado'), ('Llanura de suelos fértiles', 'Pastizal')], 'Mirá la vegetación.'),
 NUM('[[climograma:2]] Tocá los meses. ¿Cuántos milímetros llueven en el mes más lluvioso?', 310, 'Es la barra más alta.'),
 ODD('Tres son elementos naturales y uno es social. ¿Cuál es el intruso?', ['Una represa', 'Una montaña', 'Un río', 'El viento'], 'Una represa', 'La construyeron las personas.'),
 UNI('Uní cada concepto con su descripción.', [('Clima', 'condiciones de muchos años'), ('Tiempo', 'condiciones de un momento'), ('Bioma', 'región con vida adaptada'), ('Ambiente', 'relación entre naturaleza y sociedad')], 'Repasá las definiciones.')],
}

E = [
 [1, MC('¿Cuál es la capa de gases que rodea al planeta?', ['Atmósfera', 'Litósfera', 'Hidrósfera'], 'Atmósfera', 'Está formada por gases.', 'recordar')],
 [1, TF('La mayor parte del agua del planeta es dulce.', 'Falso', 'Casi toda es salada.')],
 [1, MS('Elegí los DOS elementos sociales.', ['Un puente', 'Un campo sembrado', 'Un volcán', 'La lluvia'], ['Un puente', 'Un campo sembrado'], 'Intervienen las personas.')],
 [2, FB('Las condiciones que se repiten en un lugar durante muchos años forman su ___.', [['clima']], 'El tiempo es de un momento.')],
 [2, UNI('Uní cada bioma con una pista.', [('Selva', 'muy lluviosa todo el año'), ('Desierto', 'llueve muy poco'), ('Tundra', 'suelo congelado gran parte del año'), ('Pastizal', 'predominan los pastos')], 'Mirá el clima.')],
 [2, MC('Dos pueblos tienen la misma latitud, pero uno está a mucha más altura. ¿Qué es esperable?', ['Que el más alto sea más frío', 'Que el más alto sea más cálido', 'Que la altura no influya'], 'Que el más alto sea más frío', 'Con la altura baja la temperatura.', 'analizar')],
 [3, MC('¿Qué recorre el oeste de América del Sur y frena vientos?', ['La cordillera de los Andes', 'El río Amazonas', 'La llanura pampeana'], 'La cordillera de los Andes', 'Es una larga cadena montañosa.', 'recordar')],
 [3, CLA('Clasificá cada rasgo.', ['Amazonia', 'Atacama'], [('Muy húmeda', 'Amazonia'), ('Casi sin lluvias', 'Atacama'), ('Selva densa', 'Amazonia'), ('Suelo árido', 'Atacama')], 'Selva o desierto.')],
 [3, KW('Nombrá dos consecuencias de desmontar una gran zona de selva.', 'Pensá en los seres vivos, el suelo y el aire.', [['animal', 'especie', 'habitat', 'hábitat', 'biodiversidad'], ['suelo', 'erosi', 'lluvia', 'humedad', 'clima', 'agua']], 2, 'Se pierde hábitat y cambian el suelo y la humedad.', 'analizar')],
 [4, MC('En un climograma, ¿qué indica la línea?', ['La temperatura', 'La lluvia', 'La altura'], 'La temperatura', 'Las barras son la lluvia.', 'recordar')],
 [4, NUM('La temperatura media más alta de un lugar es 27 grados y la más baja, 9. ¿Cuál es la amplitud térmica?', 18, '27 menos 9.')],
 [4, ORD('Ordená estos lugares de menor a mayor amplitud térmica.', ['De 26 a 28 grados', 'De 10 a 19 grados', 'De 8 a 25 grados', 'De -10 a 20 grados'], 'Restá en cada caso: 2, 9, 17 y 30.')],
 [4, TF('Un mapa temático se puede interpretar sin mirar sus referencias.', 'Falso', 'Las referencias explican cada color.', 'error')],
]

CARP = {
'1': [('Una foto muestra rocas, un arroyo, nubes y un zorro. ¿A qué esfera pertenece el arroyo?', ['hidrosfera', 'hidrósfera', 'la hidrósfera', 'la hidrosfera'], 'A la hidrósfera.', 'aplicar'),
      ('Después de una mañana de sol, el agua de un charco desaparece porque pasa al aire. ¿Cómo se llama ese cambio?', ['evaporacion', 'evaporación', 'la evaporación', 'la evaporacion'], 'Evaporación.', 'aplicar'),
      ('Un árbol toma agua del suelo y gases del aire, y además tiene vida. ¿Cuántas esferas conecta en total con su propio cuerpo? Respondé el número.', ['4', 'cuatro'], 'Las cuatro.', 'analizar'),
      ('Juan dijo que en una plaza de la ciudad no hay ambiente porque la hicieron personas. ¿Es verdadero o falso?', ['falso', 'es falso'], 'Es falso: también es un ambiente.', 'error')],
'2': [('El informe dice que mañana habrá tormentas por la tarde en tu ciudad. ¿Está hablando del tiempo o del clima?', ['tiempo', 'del tiempo', 'el tiempo'], 'Del tiempo.', 'aplicar'),
      ('Al pie de un cerro hay 18 grados y la temperatura baja 6 grados cada 1000 metros. ¿Cuántos grados habrá 1000 metros más arriba?', ['12', 'doce'], '12 grados.', 'aplicar'),
      ('Dos ciudades tienen igual latitud, pero la costera tiene inviernos más suaves que la del interior. ¿Qué factor lo explica principalmente?', ['cercania al mar', 'cercanía al mar', 'la cercanía al mar', 'el mar', 'la cercania al mar'], 'La cercanía al mar.', 'analizar'),
      ('Lara afirmó que como ayer hizo frío, su región tiene clima polar. ¿Qué confundió con el clima? Respondé con una o dos palabras.', ['el tiempo', 'tiempo', 'estado del tiempo', 'el estado del tiempo'], 'El estado del tiempo.', 'error')],
'3': [('Un arroyo de montaña desemboca en un río más grande que llega al mar. ¿Cómo se llama ese curso que se suma?', ['afluente', 'un afluente', 'el afluente'], 'Afluente.', 'aplicar'),
      ('Una fábrica de baterías para celulares busca en la región andina un mineral muy liviano. ¿Cuál es ese mineral?', ['litio', 'el litio'], 'El litio.', 'aplicar'),
      ('Se desmonta una gran zona de selva y las lluvias arrastran la tierra que quedó sin cobertura. ¿Cómo se llama ese desgaste?', ['erosion', 'erosión', 'la erosión', 'la erosion'], 'Erosión.', 'analizar'),
      ('Nico escribió que la llanura pampeana se conserva casi igual que antes de la agricultura. ¿Es verdadero o falso?', ['falso', 'es falso'], 'Es falso: está muy transformada.', 'error')],
'4': [('En un lugar la temperatura media más alta es 22 grados y la más baja es 7. ¿Cuál es la amplitud térmica?', ['15', 'quince'], '15 grados.', 'aplicar'),
      ('En tres meses de un lugar cayeron 80, 120 y 100 milímetros de lluvia. ¿Cuántos milímetros cayeron en total?', ['300'], '300 milímetros.', 'aplicar'),
      ('Un lugar va de 26 a 28 grados en el año y otro va de 5 a 25. ¿Cuántos grados de diferencia hay entre sus amplitudes térmicas?', ['18'], 'Son 20 menos 2: 18.', 'analizar'),
      ('Para calcular la amplitud térmica entre 24 y 10 grados, Ema sumó y obtuvo 34. ¿Cuál es el resultado correcto?', ['14', 'catorce'], '14 grados.', 'error')],
}

def f(M):
    from sociales1_comun import mezclar_pregunta
    for q in [q for v in A.values() for q in v] + [q for _, q in E]: mezclar_pregunta(q)
    M['act'] = A; M['examen'] = E; M['variante'] = True; M['actualizar_preguntas'] = True
    for k in L: M['niveles'][k]['leccion'] = L[k]
    for k, v in CARP.items():
        N = M['niveles'][k]
        N['carpeta'] = [x[0] for x in v]; N['respuestas_carpeta'] = [x[1] for x in v]
        N['soluciones']['carpeta'] = [x[2] for x in v]; N['carpeta_nivel'] = [x[3] for x in v]

guardar(os.path.join(RAIZ, 'contenido/sociales-1/mision-4/mision-4.json'), ajustes=f)
