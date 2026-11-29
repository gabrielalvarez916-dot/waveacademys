# Ciencias Naturales Integradas I · Misiones 3 y 4: lección (ejemplo y práctica por pantalla), actividades, generales, examen y carpeta.
# Las clases animadas NO se tocan.
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.dirname(__file__))
from armar import *
from lengua1_1_2 import MC, TF, ORD, UNI, CLA, TAP, MS, SA, KW, FB, ODD
RAIZ = os.path.join(os.path.dirname(__file__), '..', '..', '..')
def NUM(p, v, e, n='aplicar'): return {"t": "numeric", "p": p, "o": {}, "r": {"acepta": [v]}, "e": e, "n": n}
def LIN(p, seg, tocar, e, n='analizar'): return {"t": "tap_text", "p": p, "o": {"segmentos": seg, "modo": "lineas"}, "r": {"tocar": tocar}, "e": e, "n": n}

# ===================== MISIÓN 3 · Qué es un ser vivo =====================
L3 = {
 '1': {'temas': [
  T('Las propiedades de la vida',
    m('esquema', items=[
      {'nombre': 'Un perro', 'raiz': 'El perro es un ser vivo', 'ramas': [
        ['Organización', ['su cuerpo está hecho de células'], 'Tiene <b>organización celular</b>.'],
        ['Nutrición', ['come y aprovecha el alimento'], 'Así obtiene <b>materia y energía</b>.'],
        ['Relación', ['para las orejas ante un ruido'], 'Responde a un <b>estímulo</b>.'],
        ['Homeostasis', ['jadea cuando tiene calor'], 'Cuida el equilibrio de su <b>medio interno</b>.'],
        ['Reproducción', ['puede tener cachorros'], 'Origina <b>nuevos seres vivos</b>.']], 'cierre': 'El perro reúne todas las propiedades, no solo una.'}]),
    m('unir_x', consigna='Uní cada situación con la propiedad que muestra.', items=[
      {'pares': [['Una lombriz se aleja de la luz fuerte', 'Relación'], ['Un hongo absorbe sustancias de un tronco', 'Nutrición'], ['Una ameba se divide en dos', 'Reproducción'], ['Tiritás cuando hace mucho frío', 'Homeostasis']]}]),
    ('Ser vivo', 'Un ser vivo es el que está formado por células y reúne al mismo tiempo todas las propiedades de la vida.'),
    'Algunas cosas sin vida parecen cumplir una de esas propiedades: una llama crece y se mueve, y un cristal puede aumentar de tamaño. Pero no están hechas de células ni cumplen el conjunto completo, así que no las consideramos vivas.',
    ['Se mira el conjunto, no una sola señal.', 'Sin células no hay ser vivo.']),
  T('El ciclo de vida',
    m('ciclo', ciclo='rana'),
    m('ordenar_x', consigna='Ordená la metamorfosis de la mariposa, empezando por el huevo.', items=[{'lista': ['Huevo', 'Oruga', 'Crisálida', 'Mariposa adulta']}]),
    ('Ciclo de vida', 'Es la serie de etapas que atraviesa un ser vivo desde que se origina hasta que muere.'),
    'Durante ese recorrido puede aumentar de tamaño y también cambiar de forma, como pasa con los animales que tienen metamorfosis. Si llega a reproducirse, comienza el ciclo de un individuo nuevo, y al morir sus materiales regresan al ambiente.',
    ['Crecer es aumentar de tamaño.', 'Desarrollarse es cambiar y madurar.']),
  T('La vida viene de la vida',
    m('transformar', rotulo='Experimento', items=[
      {'nombre': 'Los frascos de Pasteur', 'antes': 'Muchas personas creían que los microbios aparecían solos en el caldo.', 'pasos': [
        {'v': 'Pasteur {{hirvió caldo}} en frascos con distinto cuello.', 'txt': 'Al hervirlo eliminó los microbios que había.'},
        {'v': 'En el de {{cuello curvo}} el caldo siguió limpio.', 'txt': 'El aire pasaba, pero el polvo quedaba atrapado en la curva.'},
        {'v': 'Cuando el polvo pudo llegar al caldo, {{aparecieron microbios}}.', 'txt': 'Los microbios venían de afuera.'}], 'cierre': 'El caldo no fabricaba vida por sí solo.'}]),
    m('elegir_x', consigna='Elegí la explicación que corresponde.', items=[
      {'cons': 'En una fruta tapada con una tela muy fina no aparecen gusanos.', 'ops': ['Las moscas no pudieron dejar sus huevos sobre la fruta', 'La tela impide que la fruta invente gusanos', 'La fruta tapada deja de ser un alimento'], 'ayuda': 'Los gusanos nacen de otros seres vivos.'},
      {'cons': 'En el experimento de Pasteur, ¿por qué usó caldo hervido?', 'ops': ['Para empezar sin microbios dentro del frasco', 'Para que el caldo tuviera más sabor', 'Para que el cuello se curvara solo'], 'ayuda': 'Pensá desde dónde tenía que partir.'}]),
    ('Origen de los seres vivos', 'Todo ser vivo se origina a partir de otro ser vivo que existía antes que él.'),
    'Durante mucho tiempo se pensó que de la materia sin vida podían surgir gusanos o microbios; esa idea se llamó generación espontánea. Los experimentos controlados, comparando recipientes que solo se diferenciaban en una cosa, permitieron rechazarla.',
    ['Generación espontánea: idea descartada.', 'Pasteur comparó frascos distintos.'])],
  'recuerda': [
    R('Organización celular', 'Es la característica de estar formado por una célula o por muchas células.', 'una bacteria o un árbol'),
    R('Homeostasis', 'Es la capacidad de mantener bastante estable el interior aunque el ambiente cambie.', 'transpirar con calor'),
    R('Ciclo de vida', 'Es el recorrido de etapas que va desde el origen hasta la muerte.', 'huevo, renacuajo, rana'),
    R('Experimento de Pasteur', 'Mostró que los microbios del caldo llegaban desde afuera y no surgían solos.', 'frascos de cuello curvo')]},
 '2': {'temas': [
  T('De la célula al organismo',
    m('transformar', rotulo='Cuerpo', items=[
      {'nombre': 'El estómago', 'antes': 'Una célula muscular del estómago.', 'pasos': [
        {'v': 'Muchas células parecidas forman un {{tejido}}.', 'txt': 'Cumplen juntas una misma tarea.'},
        {'v': 'Varios tejidos forman un {{órgano}}: el estómago.', 'txt': 'Cada tejido aporta algo distinto.'},
        {'v': 'El estómago trabaja con otros órganos en el {{sistema}} digestivo.', 'txt': 'Entre todos digieren el alimento.'},
        {'v': 'Los sistemas juntos forman el {{organismo}}.', 'txt': 'Es el ser vivo completo.'}], 'cierre': 'Cada nivel está formado por el anterior.'}]),
    m('ordenar_x', consigna='Ordená del nivel más chico al más grande.', items=[
      {'lista': ['célula de la hoja', 'tejido de la hoja', 'hoja', 'planta entera']}, {'lista': ['neurona', 'tejido nervioso', 'cerebro', 'sistema nervioso', 'persona']}]),
    ('Niveles de organización', 'Son los distintos grados en que se ordena la materia viva, desde la célula hasta todo el planeta.'),
    'Dentro del cuerpo, cada nivel se arma con las piezas del nivel anterior y consigue funciones que esas piezas no logran por separado. Una sola célula muscular no puede vaciar el estómago, pero millones organizadas en tejidos sí colaboran para hacerlo.',
    ['Célula, tejido, órgano, sistema, organismo.', 'En las plantas, la hoja es un órgano.']),
  T('Los niveles ecológicos',
    m('marcar', rotulo='Lugar', items=[
      {'nombre': 'El monte', 'texto': '{{Los quebrachos colorados de este monte.|Una <b>población</b>: una sola especie en un lugar.}} {{Los quebrachos, los zorros, las hormigas y los pájaros.|Una <b>comunidad</b>: varias poblaciones que conviven.}} {{Esos seres vivos con el suelo, el agua, el aire y la luz.|Un <b>ecosistema</b>: la comunidad y su ambiente.}}', 'inicio': 'Miramos qué se incluye en cada frase.', 'cierre': 'Cada nivel agrega algo al anterior.'}]),
    m('clasificar_x', consigna='¿Es una población o una comunidad?', cajas=['Población', 'Comunidad'], cuantos=6, items=[
      ['Los flamencos de una salina', 0], ['Las truchas de un lago', 0], ['Los ceibos de una isla', 0], ['Las vizcachas de un campo', 0],
      ['Las ranas, los juncos y los insectos de un charco', 1], ['Los pumas, los guanacos y los pastos de un valle', 1], ['Los peces, las algas y los cangrejos de una costa', 1], ['Los árboles, los hongos y las aves de un bosque', 1]]),
    ('Población y comunidad', 'La población reúne individuos de una especie, y la comunidad reúne a las distintas poblaciones de un mismo lugar.'),
    'Cuando además tenemos en cuenta lo que no está vivo, como el agua, el suelo, la luz o la temperatura, y sus relaciones con los seres vivos, hablamos de ecosistema. El conjunto de todos los ecosistemas de la Tierra recibe el nombre de biosfera.',
    ['Ecosistema: seres vivos y ambiente.', 'Biosfera: todos los ecosistemas.']),
  T('Cómo reconocer un nivel',
    m('capas', items=[
      {'nombre': 'Tres preguntas', 'texto': '{{«Las gaviotas de esta playa»|una especie|Si hay <b>una sola especie</b> en un lugar, es una población.}} · {{«las gaviotas, los caracoles y las algas»|varias especies|Con <b>varias especies</b> juntas es una comunidad.}} · {{«con la arena, el agua salada y el viento»|se suma el ambiente|Al sumar <b>lo no vivo</b> es un ecosistema.}}', 'cierre': 'Las preguntas son: cuántas especies hay y si se cuenta el ambiente.'}]),
    m('completar_x', consigna='Completá con el nivel que corresponde.', items=[
      {'texto': 'Las abejas de un colmenar forman una [[población/comunidad/biosfera]]. El corazón de un gato es un [[órgano/tejido/sistema]].'},
      {'texto': 'La nariz, la tráquea y los pulmones forman un [[sistema/órgano/tejido]]. Un río con sus peces, piedras y agua es un [[ecosistema/población/organismo]].'}]),
    ('Reconocer niveles', 'Para identificar un nivel hay que observar qué partes incluye el ejemplo y cuáles quedan afuera.'),
    'Dentro de un ser vivo conviene preguntarse si hablamos de células parecidas, de una parte formada por varios tejidos o de un grupo de órganos. Fuera de él, importa contar cuántas especies aparecen y fijarse si el ambiente forma parte de la descripción.',
    ['¿Cuántas especies hay?', '¿Se incluye lo que no está vivo?'])],
  'recuerda': [
    R('Tejido', 'Es un conjunto de células parecidas que cumplen juntas una misma función.', 'tejido muscular'),
    R('Órgano', 'Es una estructura formada por varios tejidos que trabajan juntos en una tarea.', 'el corazón o una hoja'),
    R('Población', 'Es el conjunto de individuos de la misma especie que viven en un lugar.', 'truchas de un lago'),
    R('Ecosistema', 'Es la unión de una comunidad con el ambiente sin vida que la rodea.', 'un río con sus peces')]},
 '3': {'temas': [
  T('La teoría celular',
    m('oracion', items=[
      {'nombre': 'Tres ideas', 'partes': [['Los seres vivos están hechos de células.', 'Estructura', 'Primera idea: la célula es la <b>pieza que forma</b> a todos.'], ['En la célula ocurren las funciones de la vida.', 'Función', 'Segunda idea: es la unidad que <b>funciona</b>.'], ['Cada célula nace de otra célula.', 'Origen', 'Tercera idea: explica <b>de dónde salen</b>.']], 'cierre': 'Las tres ideas juntas forman la teoría celular.'}]),
    m('elegir_x', consigna='Elegí qué idea de la teoría celular explica cada caso.', items=[
      {'cons': 'Una herida cierra porque aparecen células nuevas a partir de las que quedaron.', 'ops': ['Cada célula nace de otra célula', 'Todas las células son idénticas', 'Las células aparecen del aire'], 'ayuda': 'Pensá en el origen.'},
      {'cons': 'Al mirar con el microscopio un musgo y la piel de una cebolla, en ambos hay células.', 'ops': ['Los seres vivos están formados por células', 'Solo los animales tienen células', 'Las plantas son una sola célula gigante'], 'ayuda': 'Pensá de qué están hechos.'}]),
    ('Teoría celular', 'Es la explicación científica que reconoce a la célula como la unidad básica de todos los seres vivos.'),
    'Se construyó con las observaciones de muchas personas a medida que mejoraban los microscopios. Sostiene que los organismos están hechos de células, que las funciones vitales dependen de ellas y que ninguna célula aparece de la nada, sino de una anterior.',
    ['Estructura, función y origen.', 'El microscopio permitió estudiarla.']),
  T('Las partes de la célula',
    m('partes', figuras=['celula_animal', 'celula_vegetal']),
    m('partes_x', figuras=['celula_vegetal', 'celula_animal']),
    ('Célula', 'La célula es la unidad más pequeña que puede realizar por sí misma las funciones propias de la vida.'),
    'Las células animales y las vegetales comparten la membrana, el citoplasma, el núcleo y las mitocondrias. Las vegetales suman una pared que las vuelve firmes, cloroplastos para fabricar alimento con luz y una vacuola muy grande donde guardan agua.',
    ['Compartidas: membrana, citoplasma y núcleo.', 'De la vegetal: pared y cloroplastos.']),
  T('Con núcleo, sin núcleo, una o muchas',
    m('capas', items=[
      {'nombre': 'Dos maneras de clasificar', 'texto': 'Una bacteria {{no tiene núcleo|tipo de célula|Por eso es <b>procariota</b>.}} y está formada por {{una sola célula|cantidad de células|Por eso es <b>unicelular</b>.}}. Un sapo tiene {{células con núcleo|tipo de célula|Son <b>eucariotas</b>.}} y posee {{millones de células|cantidad de células|Es <b>pluricelular</b>.}}.', 'cierre': 'Son dos preguntas distintas: cómo es la célula y cuántas tiene el ser vivo.'}]),
    m('clasificar_x', consigna='¿Es unicelular o pluricelular?', cajas=['Unicelular', 'Pluricelular'], cuantos=6, items=[
      ['Una ameba', 0], ['Una bacteria del yogur', 0], ['Una levadura', 0], ['Un paramecio', 0], ['Un caracol', 1], ['Un helecho', 1], ['Un champiñón', 1], ['Una persona', 1]]),
    ('Clases de seres según sus células', 'Los seres vivos se pueden distinguir por el tipo de célula que tienen y por la cantidad de células.'),
    'La presencia o ausencia de núcleo separa a las células procariotas de las eucariotas. La cantidad separa a los organismos de una sola célula de los que tienen muchas. Una levadura muestra que ser unicelular no impide tener núcleo.',
    ['Procariota: sin núcleo.', 'Unicelular: una sola célula.'])],
  'recuerda': [
    R('Teoría celular', 'Sostiene que todo ser vivo tiene células y que cada célula surge de otra.', 'tres ideas principales'),
    R('Núcleo', 'Es la parte de la célula eucariota donde se guarda el material genético.', 'allí está el ADN'),
    R('Cloroplasto', 'Es la organela verde de las células vegetales donde ocurre la fotosíntesis.', 'en una hoja'),
    R('Procariota', 'Es el tipo de célula que no tiene un núcleo rodeado por membrana.', 'las bacterias')]},
 '4': {'temas': [
  T('Las partes del microscopio',
    m('esquema', items=[
      {'nombre': 'Microscopio óptico', 'raiz': 'Microscopio óptico', 'ramas': [
        ['Para mirar', ['ocular', 'objetivos'], 'Son las <b>lentes</b> que agrandan la imagen.'],
        ['Para apoyar', ['platina', 'pinzas'], 'Sostienen el <b>portaobjetos</b>.'],
        ['Para ver claro', ['luz', 'diafragma'], 'Controlan la <b>iluminación</b>.'],
        ['Para enfocar', ['tornillo macrométrico', 'tornillo micrométrico'], 'Primero el ajuste <b>grueso</b> y después el <b>fino</b>.']], 'cierre': 'Cada grupo de partes tiene una función.'}]),
    m('unir_x', consigna='Uní cada parte del microscopio con su función.', items=[
      {'pares': [['Ocular', 'es la lente donde se apoya el ojo'], ['Objetivo', 'es la lente que queda cerca de la muestra'], ['Platina', 'sostiene el portaobjetos'], ['Diafragma', 'regula cuánta luz pasa'], ['Micrométrico', 'afina el enfoque']]}]),
    ('Microscopio óptico', 'Es un instrumento que usa luz y lentes para ver ampliados objetos que a simple vista no se distinguen.'),
    'La muestra se coloca sobre una base plana y la luz la atraviesa desde abajo. Arriba hay dos juegos de lentes que trabajan en equipo. Con los tornillos se acerca o se aleja la platina hasta que la imagen se ve nítida.',
    ['Dos lentes: ocular y objetivo.', 'Dos tornillos para enfocar.']),
  T('El aumento total',
    m('transformar', rotulo='Cálculo', items=[
      {'nombre': 'Objetivo de 4×', 'antes': 'Ocular de 10× y objetivo de 4×.', 'pasos': [
        {'v': '{{10 × 4}}', 'txt': 'Se <b>multiplican</b> los dos aumentos; no se suman.'},
        {'v': '10 × 4 = {{40}}', 'txt': 'El resultado es el aumento total.'},
        {'v': 'Aumento total: {{40×}}', 'txt': 'La imagen se ve 40 veces más grande en largo.'}], 'cierre': 'Al cambiar de objetivo, cambia el aumento total.'}]),
    m('completar_x', consigna='Calculá el aumento total de cada combinación.', items=[
      {'texto': 'Ocular 10× y objetivo 10×: [[100×/20×/1000×]]. Ocular 5× y objetivo 40×: [[200×/45×/400×]].'},
      {'texto': 'Ocular 15× y objetivo 4×: [[60×/19×/150×]]. Ocular 10× y objetivo 100×: [[1000×/110×/100×]].'}]),
    ('Aumento total', 'Es la cantidad de veces que el microscopio agranda la imagen usando juntos el ocular y el objetivo.'),
    'Se calcula multiplicando el número del ocular por el del objetivo que está en posición. Al usar más aumento se ven detalles más chicos, pero se observa una porción menor de la muestra y suele hacer falta más luz.',
    ['Ocular × objetivo.', 'Más aumento: menos porción a la vista.']),
  T('Preparar y observar una muestra',
    m('marcar', rotulo='Práctica', items=[
      {'nombre': 'El preparado de Tadeo', 'texto': '{{Cortó una capa muy fina de cebolla.|<b>Bien</b>: la luz tiene que poder atravesarla.}} {{Puso encima una gota de colorante.|<b>Bien</b>: ayuda a distinguir las partes.}} {{Dejó caer el cubreobjetos de golpe.|<b>Error</b>: así quedan burbujas; se apoya de costado.}} {{Empezó a mirar con el objetivo más grande.|<b>Error</b>: se empieza con el de menor aumento.}}', 'cierre': 'Un preparado cuidado se observa mucho mejor.'}]),
    m('ordenar_x', consigna='Ordená los pasos para observar una muestra.', items=[
      {'lista': ['Poner la muestra fina en el portaobjetos', 'Agregar una gota de agua o colorante', 'Apoyar el cubreobjetos de costado', 'Enfocar con el objetivo de menor aumento', 'Pasar a un aumento mayor y ajustar con el tornillo fino']}]),
    ('Preparado', 'Es la muestra lista para observar, colocada entre un portaobjetos y un cubreobjetos de vidrio muy fino.'),
    'Si el material es grueso, la luz no lo cruza y solo se ve una mancha oscura. Las burbujas aparecen como círculos de borde marcado y pueden confundirse con partes de la muestra. Con poco aumento resulta más fácil encontrar qué mirar.',
    ['Muestra fina y sin burbujas.', 'De menor a mayor aumento.'])],
  'recuerda': [
    R('Ocular', 'Es la lente del microscopio por la que mira la persona que observa.', 'suele ser de 10×'),
    R('Platina', 'Es la base plana donde se apoya y se sujeta el portaobjetos.', 'tiene pinzas'),
    R('Aumento total', 'Es el resultado de multiplicar el aumento del ocular por el del objetivo.', '10 × 4 = 40×'),
    R('Enfoque', 'Es el ajuste que se hace primero con poco aumento y después con más.', 'imagen nítida')]},
}

A3 = {
 '1': [
  CLA('Pensá si cada caso reúne todas las propiedades de la vida y clasificalo.', ['Es un ser vivo', 'No es un ser vivo'], [('Un cactus del patio', 'Es un ser vivo'), ('Una nube que cambia de forma', 'No es un ser vivo'), ('El moho de una naranja', 'Es un ser vivo'), ('Un robot que esquiva paredes', 'No es un ser vivo')], 'No alcanza con moverse o cambiar.'),
  MC('Teo dice que el fuego está vivo porque crece y consume madera. ¿Qué le responderías?', ['No está vivo: no tiene células ni reúne todas las propiedades', 'Está vivo, porque alcanza con que algo crezca', 'Está vivo solo mientras haya madera'], 'No está vivo: no tiene células ni reúne todas las propiedades', 'Una sola señal no alcanza.', 'error'),
  ORD('Ordená el ciclo de vida de una gallina, empezando por el huevo.', ['Huevo fecundado', 'Pollito que sale del cascarón', 'Pollo joven que crece', 'Gallina adulta que pone huevos'], 'Cada etapa da paso a la siguiente.'),
  FB('Cuando una persona transpira en un día caluroso para cuidar su temperatura interna, muestra la ___.', [['homeostasis', 'la homeostasis']], 'Mantiene estable el interior.')],
 '2': [
  UNI('Uní cada ejemplo del cuerpo con su nivel de organización.', [('Un glóbulo rojo', 'Célula'), ('El conjunto de células musculares del brazo', 'Tejido'), ('El riñón', 'Órgano'), ('Los riñones, los uréteres y la vejiga', 'Sistema')], 'Mirá cuántas partes incluye cada uno.'),
  MS('Elegí las DOS descripciones que corresponden a una población.', ['Los pingüinos de una misma especie en una costa', 'Los sapos de una misma especie en una laguna', 'Los peces, las algas y las aves de una bahía', 'El suelo y el agua de un humedal'], ['Los pingüinos de una misma especie en una costa', 'Los sapos de una misma especie en una laguna'], 'Una sola especie en un lugar.'),
  ORD('Ordená estos niveles ecológicos del más chico al más grande.', ['Un ñandú', 'Los ñandúes de una estancia', 'Los ñandúes, los pastos y las liebres', 'Todo eso junto con el suelo, el agua y el aire'], 'Organismo, población, comunidad y ecosistema.', 'analizar'),
  MC('Lara escribió que los árboles, los hongos y los pájaros de un bosque son una población. ¿Cuál es el error?', ['Son varias especies, así que forman una comunidad', 'Son un órgano, porque están todos juntos', 'No forman ningún nivel porque no se mueven'], 'Son varias especies, así que forman una comunidad', 'La población es de una sola especie.', 'error')],
 '3': [
  CLA('Ubicá cada parte según en qué células aparece.', ['En animales y vegetales', 'Solo en las vegetales'], [('Membrana', 'En animales y vegetales'), ('Pared celular', 'Solo en las vegetales'), ('Núcleo', 'En animales y vegetales'), ('Cloroplasto', 'Solo en las vegetales')], 'Compará los dos tipos de célula.'),
  LIN('Tocá las dos frases que contradicen la teoría celular.', ['Un árbol está formado por muchísimas células.', 'Las células de una herida surgen del polvo del aire.', 'Cuando una célula se divide, origina otras.', 'Hay animales que no tienen ninguna célula.'], [1, 3], 'Toda célula viene de otra y todo ser vivo tiene células.'),
  KW('Mirás una célula y tiene pared celular y cloroplastos. ¿Es animal o vegetal? Explicá por qué.', 'Respondé qué tipo es y nombrá una pista.', [['vegetal'], ['pared', 'cloroplasto']], 2, 'Es vegetal: la pared y los cloroplastos no están en las animales.', 'analizar'),
  UNI('Uní cada ser vivo con su descripción según sus células.', [('Bacteria', 'unicelular y sin núcleo'), ('Levadura', 'unicelular y con núcleo'), ('Caballo', 'pluricelular y con núcleo')], 'Son dos preguntas: núcleo y cantidad.')],
 '4': [
  NUM('Nina usa un ocular de 12× y un objetivo de 10×. ¿Cuál es el aumento total?', 120, '12 por 10 es 120.'),
  MC('Un compañero sumó 10× y 40× y anotó 50×. ¿Cómo se corrige?', ['Se multiplican los aumentos: el total es 400×', 'Se restan los aumentos: el total es 30×', 'Se usa solamente el ocular: el total es 10×'], 'Se multiplican los aumentos: el total es 400×', 'Ocular por objetivo.', 'error'),
  CLA('¿Cada decisión ayuda a observar o complica la observación?', ['Ayuda', 'Complica'], [('Usar una muestra muy delgada', 'Ayuda'), ('Dejar burbujas debajo del cubreobjetos', 'Complica'), ('Buscar primero con poco aumento', 'Ayuda'), ('Poner un trozo grueso de zanahoria', 'Complica')], 'La luz tiene que atravesar el preparado.', 'analizar'),
  MS('La imagen se ve oscura y borrosa. Elegí las DOS acciones que conviene probar.', ['Abrir el diafragma para que pase más luz', 'Ajustar el tornillo de enfoque fino', 'Poner una muestra más gruesa', 'Tapar la fuente de luz'], ['Abrir el diafragma para que pase más luz', 'Ajustar el tornillo de enfoque fino'], 'Hacen falta luz y enfoque.', 'analizar')],
 '5': [
  ODD('Tres ejemplos son órganos y uno no. ¿Cuál es el intruso?', ['Un glóbulo blanco', 'El hígado', 'Una raíz', 'El pulmón'], 'Un glóbulo blanco', 'Es una célula.', 'analizar'),
  UNI('Uní cada observación con el concepto que le corresponde.', [('Un girasol se orienta hacia la luz', 'relación'), ('En una hoja hay cloroplastos', 'célula vegetal'), ('Los patos de una laguna', 'población'), ('Un ocular y un objetivo agrandan la imagen', 'microscopio')], 'Son temas de toda la misión.'),
  SA('Con un ocular de 10× se logra un aumento total de 250×. ¿De cuántos aumentos es el objetivo? Escribí el número.', ['25', '25x', '25×', 'veinticinco'], '250 dividido 10 es 25.', 'analizar'),
  CLA('Separá los ejemplos según el nivel de organización.', ['Dentro de un organismo', 'Más allá de un organismo'], [('Tejido óseo', 'Dentro de un organismo'), ('Una población de hormigas', 'Más allá de un organismo'), ('El sistema respiratorio', 'Dentro de un organismo'), ('El ecosistema de un arroyo', 'Más allá de un organismo')], 'Fijate si hace falta más de un ser vivo.')],
}

E3 = [
 [1, MC('Un cristal de sal crece dentro de un frasco. ¿Por qué no se lo considera un ser vivo?', ['Porque no está formado por células ni reúne las demás propiedades', 'Porque crece demasiado despacio para estar vivo', 'Porque está guardado dentro de un frasco cerrado'], 'Porque no está formado por células ni reúne las demás propiedades', 'Crecer no alcanza.')],
 [1, UNI('Uní cada caso con la propiedad de la vida que muestra.', [('Una planta cierra sus hojas al tocarla', 'Relación'), ('Un conejo come pasto', 'Nutrición'), ('Una gata tiene gatitos', 'Reproducción')], 'Mirá qué hace cada uno.')],
 [1, TF('Pasteur mostró que en el caldo hervido los microbios aparecían solos aunque no llegara nada de afuera.', 'Falso', 'Llegaban desde afuera.', 'analizar')],
 [2, ORD('Ordená estos niveles de menor a mayor.', ['Célula', 'Tejido', 'Órgano', 'Sistema', 'Organismo'], 'Cada uno está formado por el anterior.', 'recordar')],
 [2, MC('Los sauces, las nutrias, los peces y las ranas que viven en un arroyo, ¿qué nivel forman?', ['Una comunidad', 'Una población', 'Un tejido'], 'Una comunidad', 'Son varias poblaciones.')],
 [2, FB('Si a los seres vivos de una laguna les sumamos el agua, el suelo y la luz, describimos un ___.', [['ecosistema']], 'Incluye el ambiente.')],
 [3, MC('En un preparado de una hoja se ven estructuras verdes dentro de las células. ¿Qué son?', ['Cloroplastos', 'Mitocondrias', 'Núcleos'], 'Cloroplastos', 'Hacen la fotosíntesis.')],
 [3, TF('Una levadura es unicelular, por lo tanto su célula no puede tener núcleo.', 'Falso', 'La levadura es eucariota.', 'analizar')],
 [3, KW('¿De dónde salen las células nuevas que cierran un raspón? Respondé según la teoría celular.', 'Explicá el origen de una célula.', [['otra', 'otras'], ['celula', 'célula']], 2, 'Salen de otras células.')],
 [4, NUM('Un microscopio tiene un ocular de 8× y se usa un objetivo de 40×. ¿Cuál es el aumento total?', 320, '8 por 40 es 320.')],
 [4, ORD('Ordená lo que hay que hacer al mirar un preparado ya armado.', ['Colocarlo en la platina', 'Poner el objetivo de menor aumento', 'Enfocar con el tornillo grueso', 'Cambiar a más aumento y usar el tornillo fino'], 'Se va de menos a más.')],
 [4, MC('¿Para qué conviene que la muestra que se pone en el portaobjetos sea muy fina?', ['Para que la luz pueda atravesarla', 'Para que pese menos sobre la platina', 'Para que no haga falta usar lentes'], 'Para que la luz pueda atravesarla', 'El microscopio óptico usa luz.')],
 [4, MS('Un compañero armó un preparado lleno de burbujas y empezó con el mayor aumento. Elegí las DOS correcciones.', ['Apoyar el cubreobjetos de costado y despacio', 'Empezar con el objetivo de menor aumento', 'Usar una muestra más gruesa', 'Apagar la luz'], ['Apoyar el cubreobjetos de costado y despacio', 'Empezar con el objetivo de menor aumento'], 'Así se evita el problema.', 'error')],
]

# ===================== MISIÓN 4 · La célula en detalle =====================
L4 = {
 '1': {'temas': [
  T('Dos planes de construcción',
    m('partes', figuras=['bacteria', 'celula_animal']),
    m('partes_x', figuras=['bacteria']),
    ('Célula procariota', 'Es una célula sin núcleo, cuyo material genético queda en una región del citoplasma sin envoltura propia.'),
    'La célula eucariota, en cambio, encierra su ADN dentro de un núcleo rodeado por una membrana, y además tiene compartimientos internos donde se reparten las tareas. Las dos poseen membrana, citoplasma, ADN y ribosomas, porque son células vivas.',
    ['Procariota: sin núcleo.', 'Eucariota: núcleo verdadero.']),
  T('Compararlas sin confundirse',
    m('esquema', items=[
      {'nombre': 'Lo que comparten y lo que no', 'cols': ['¿Qué miramos?', 'Bacteria', 'Célula de gato'], 'filas': [['Membrana', 'sí', 'sí'], ['ADN', 'sí', 'sí'], ['Ribosomas', 'sí', 'sí'], ['Núcleo', 'no', 'sí'], ['Mitocondrias', 'no', 'sí']], 'inicio': 'Comparamos <b>una característica por vez</b>.', 'cierre': 'Comparten lo básico y difieren en la organización interna.'}]),
    m('clasificar_x', consigna='¿Está en las dos clases de célula o solo en la eucariota?', cajas=['En las dos', 'Solo en la eucariota'], cuantos=6, items=[
      ['Membrana plasmática', 0], ['Citoplasma', 0], ['ADN', 0], ['Ribosomas', 0], ['Núcleo con envoltura', 1], ['Mitocondrias', 1], ['Aparato de Golgi', 1], ['Retículo endoplasmático', 1]]),
    ('Comparación celular', 'Comparar células significa revisar las mismas características en cada una para encontrar parecidos y diferencias.'),
    'El tamaño ayuda, porque las procariotas suelen ser unas diez veces más chicas, pero la diferencia decisiva está adentro: la presencia del núcleo y de organelas rodeadas por membranas. Tener ADN no sirve para distinguirlas, ya que ambas lo tienen.',
    ['El ADN está en las dos.', 'El núcleo marca la diferencia.']),
  T('El origen de las eucariotas',
    m('transformar', rotulo='Teoría', items=[
      {'nombre': 'La asociación', 'antes': 'Hace muchísimo tiempo, una célula grande y una bacteria pequeña vivían por separado.', 'pasos': [
        {'v': 'La célula grande {{incorporó}} a la bacteria sin digerirla.', 'txt': 'La pequeña quedó viviendo adentro.'},
        {'v': 'Las dos {{se beneficiaron}} de vivir juntas.', 'txt': 'Cada una aportaba algo a la otra.'},
        {'v': 'Con el paso de muchas generaciones, la bacteria pasó a ser una {{mitocondria}}.', 'txt': 'Algo parecido habría ocurrido con los cloroplastos.'}], 'cierre': 'Una pista es que esas organelas conservan ADN propio.'}]),
    m('ordenar_x', consigna='Ordená la historia que propone la teoría endosimbiótica.', items=[
      {'lista': ['Existen células sin núcleo', 'Una célula incorpora una bacteria sin digerirla', 'Viven asociadas y se benefician', 'La bacteria termina siendo una organela de la célula']}]),
    ('Teoría endosimbiótica', 'Es la explicación según la cual las mitocondrias y los cloroplastos provienen de bacterias que vivieron dentro de otra célula.'),
    'Las primeras formas de vida conocidas eran procariotas y las eucariotas aparecieron mucho después. La explicación se apoya en pruebas: esas dos organelas tienen material genético propio, ribosomas parecidos a los de las bacterias y pueden dividirse.',
    ['Primero hubo procariotas.', 'Las pruebas están en las organelas.'])],
  'recuerda': [
    R('Procariota', 'Es la célula que no tiene núcleo y guarda su ADN en el nucleoide.', 'una bacteria'),
    R('Eucariota', 'Es la célula que tiene núcleo verdadero y organelas rodeadas por membranas.', 'célula de gato'),
    R('Nucleoide', 'Es la zona del citoplasma donde se encuentra el ADN de una procariota.', 'sin envoltura'),
    R('Endosimbiosis', 'Es la asociación en la que un organismo vive dentro de otro y ambos se benefician.', 'origen de las mitocondrias')]},
 '2': {'temas': [
  T('La membrana decide qué pasa',
    m('marcar', rotulo='Caso', items=[
      {'nombre': 'En la puerta de la célula', 'texto': '{{El oxígeno atraviesa la capa y entra.|<b>Pasa</b>: es una molécula muy pequeña que la cruza con facilidad.}} {{Una proteína de la membrana ayuda a entrar a la glucosa.|<b>Pasa con ayuda</b>: usa un canal o transportador.}} {{Una molécula muy grande no encuentra por dónde cruzar sola.|<b>No pasa libremente</b>: la membrana funciona como filtro.}}', 'cierre': 'No todo entra ni sale de la misma manera.'}]),
    m('elegir_x', consigna='Elegí la mejor explicación.', items=[
      {'cons': 'Una célula conserva adentro sus proteínas grandes, pero deja entrar oxígeno.', 'ops': ['La membrana deja pasar algunas sustancias y otras no', 'La membrana está llena de agujeros enormes', 'La membrana no permite pasar nada'], 'ayuda': 'Pensá en un filtro que elige.'},
      {'cons': 'Si la membrana de una célula se rompe por completo, ¿qué problema aparece?', 'ops': ['Ya no puede controlar lo que entra y sale', 'Se transforma enseguida en una célula vegetal', 'Gana un núcleo nuevo'], 'ayuda': 'Pensá cuál es su función.'}]),
    ('Permeabilidad selectiva', 'Es la propiedad de la membrana que permite el paso de ciertas sustancias y frena el paso de otras.'),
    'La membrana plasmática es una capa muy fina de lípidos con proteínas, presente en todas las células. Las sustancias pequeñas suelen cruzarla con más facilidad, mientras que otras necesitan proteínas que funcionan como canales o transportadores.',
    ['Rodea a todas las células.', 'Controla entradas y salidas.']),
  T('Transporte y ósmosis',
    m('osmosis', celula='animal'),
    m('osmosis_x'),
    ('Ósmosis', 'Es el paso del agua a través de la membrana hacia el lado donde hay mayor concentración de sales disueltas.'),
    'La ósmosis es un transporte pasivo, porque la célula no gasta energía en ella. Tampoco la gasta en la difusión del oxígeno. En el transporte activo, en cambio, se usa energía para mover sustancias hacia el lado donde ya hay más cantidad.',
    ['Pasivo: sin gasto de energía.', 'Activo: con gasto de energía.']),
  T('La pared celular',
    m('capas', items=[
      {'nombre': 'Una célula de planta con mucha agua', 'texto': '{{Entra agua en la célula|qué pasa|El agua llega por <b>ósmosis</b>.}}, {{la membrana empuja hacia afuera|presión|La célula <b>se llena</b> y presiona.}} y {{la pared rígida resiste|sostén|La pared <b>evita que estalle</b>.}}; por eso {{el tallo se mantiene firme|resultado|Las células llenas dan <b>firmeza</b> a la planta.}}.', 'cierre': 'Cuando falta agua, las células pierden presión y la planta se marchita.'}]),
    m('completar_x', consigna='Completá sobre la pared celular.', items=[
      {'texto': 'La pared de las plantas está formada por [[celulosa/queratina/almidón]] y está por [[fuera/dentro]] de la membrana.'},
      {'texto': 'Las células de un perro [[no tienen/sí tienen]] pared. Cuando una planta pierde mucha agua, se [[marchita/endurece]].'}]),
    ('Pared celular', 'Es una cubierta firme que está por fuera de la membrana en plantas, hongos y muchas bacterias.'),
    'No reemplaza a la membrana: la célula que tiene pared posee las dos capas. La pared aporta forma y resistencia, mientras que el control principal de las sustancias sigue a cargo de la membrana. Su composición cambia según el grupo de seres vivos.',
    ['No reemplaza a la membrana.', 'Los animales no tienen pared.'])],
  'recuerda': [
    R('Membrana plasmática', 'Es la capa delgada que rodea a la célula y controla el paso de sustancias.', 'en toda célula'),
    R('Transporte pasivo', 'Es el paso de sustancias a través de la membrana sin gasto de energía.', 'difusión del oxígeno'),
    R('Transporte activo', 'Es el paso de sustancias que necesita que la célula gaste energía.', 'hacia donde ya hay más'),
    R('Ósmosis', 'Es el movimiento del agua hacia el lado que tiene más sales disueltas.', 'célula en agua salada')]},
 '3': {'temas': [
  T('El núcleo por dentro',
    m('esquema', items=[
      {'nombre': 'Núcleo', 'raiz': 'Núcleo de una célula eucariota', 'ramas': [
        ['Borde', ['envoltura nuclear con poros'], 'Los <b>poros</b> permiten el intercambio con el citoplasma.'],
        ['Información', ['cromatina: ADN con proteínas'], 'Al dividirse la célula, se compacta en <b>cromosomas</b>.'],
        ['Taller', ['nucléolo'], 'Allí se arman las partes de los <b>ribosomas</b>.']], 'cierre': 'El núcleo guarda la información y dirige la actividad celular.'}]),
    m('unir_x', consigna='Uní cada parte del núcleo con su descripción.', items=[
      {'pares': [['Envoltura nuclear', 'doble membrana con poros'], ['Cromatina', 'ADN unido a proteínas'], ['Nucléolo', 'zona donde se arman los ribosomas'], ['Cromosoma', 'ADN muy compactado al dividirse']]}]),
    ('Núcleo', 'Es la estructura de la célula eucariota que contiene el ADN y dirige las actividades que se realizan.'),
    'El ADN lleva las instrucciones para fabricar proteínas. La mayor parte del tiempo está extendido, formando la cromatina, y así puede leerse. Antes de la división se enrolla mucho, lo que facilita repartirlo entre las células hijas. En las personas, la mayoría de las células tiene 46 cromosomas.',
    ['El ADN guarda las instrucciones.', '46 cromosomas en la célula humana común.']),
  T('El citoplasma',
    m('marcar', rotulo='Recorrido', items=[
      {'nombre': 'Adentro de la célula', 'texto': '{{Un líquido con agua, sales y proteínas.|Es el <b>citosol</b>.}} {{Una mitocondria sumergida en él.|Es una <b>organela</b>.}} {{Fibras finas que la sostienen.|Forman el <b>citoesqueleto</b>.}} {{El ADN encerrado en su envoltura.|Es el <b>núcleo</b>, que no forma parte del citoplasma.}}', 'cierre': 'El citoplasma reúne citosol, organelas y citoesqueleto.'}]),
    m('marcar_x', consigna='Tocá lo que forma parte del citoplasma.', items=[
      {'cons': 'Revisá cada opción.', 'texto': '[[citosol|1]] [[núcleo|0]] [[mitocondrias|1]] [[pared celular|0]] [[citoesqueleto|1]]'},
      {'cons': 'Revisá cada opción de esta otra lista.', 'texto': '[[ribosomas libres|1]] [[cromosomas del núcleo|0]] [[aparato de Golgi|1]] [[nucléolo|0]] [[lisosomas|1]]'}]),
    ('Citoplasma', 'Es la región que se extiende desde la membrana hasta el núcleo e incluye líquido, organelas y fibras.'),
    'No conviene usar citoplasma y citosol como si fueran sinónimos. El citosol es solamente la parte líquida, donde ocurren muchas reacciones químicas. El citoplasma es el nombre del conjunto, que además contiene las organelas y la red de fibras.',
    ['Citosol: la parte líquida.', 'Citoplasma: el conjunto.']),
  T('El citoesqueleto',
    m('oracion', items=[
      {'nombre': 'Tres trabajos', 'partes': [['Mantiene la forma de la célula.', 'Sostén', 'Funciona como un <b>armazón</b> interno.'], ['Sirve de camino para trasladar organelas.', 'Transporte', 'Las fibras actúan como <b>vías</b>.'], ['Permite que algunas células se desplacen.', 'Movimiento', 'Las fibras se arman y desarman para <b>moverlas</b>.']], 'cierre': 'Es una red que puede reorganizarse, no una estructura quieta.'}]),
    m('elegir_x', consigna='Elegí qué trabajo del citoesqueleto aparece en cada caso.', items=[
      {'cons': 'Una vesícula viaja desde una zona de la célula hasta otra.', 'ops': ['Servir de camino para el traslado', 'Fabricar el ADN', 'Hacer la fotosíntesis'], 'ayuda': 'Algo se mueve de un lugar a otro.'},
      {'cons': 'Una célula sin pared conserva una forma alargada.', 'ops': ['Sostener la forma', 'Digerir restos', 'Guardar las instrucciones'], 'ayuda': 'Pensá en un armazón.'}]),
    ('Citoesqueleto', 'Es una red de fibras de proteínas que recorre el citoplasma de la célula y cumple varias funciones.'),
    'Aunque el nombre recuerda a un esqueleto, no tiene huesos ni es rígido: sus fibras se pueden alargar, acortar y volver a ordenar. También participa cuando una célula se divide, ayudando a separar los cromosomas hacia lados opuestos.',
    ['Hecho de proteínas.', 'Participa en la división celular.'])],
  'recuerda': [
    R('Cromatina', 'Es el material del núcleo formado por el ADN junto con unas proteínas.', 'se ve extendida'),
    R('Nucléolo', 'Es la zona del núcleo donde se arman las partes de los ribosomas.', 'dentro del núcleo'),
    R('Citosol', 'Es la parte líquida del citoplasma donde ocurren muchas reacciones de la célula.', 'agua, sales y proteínas'),
    R('Citoesqueleto', 'Es la red de fibras que sostiene la célula y ayuda a mover sus partes.', 'como vías internas')]},
 '4': {'temas': [
  T('Fabricar y enviar',
    m('transformar', rotulo='Viaje', items=[
      {'nombre': 'Una proteína que sale', 'antes': 'La célula necesita fabricar una proteína y enviarla afuera.', 'pasos': [
        {'v': 'Los {{ribosomas}} adheridos al retículo arman la proteína.', 'txt': 'Ellos unen las piezas.'},
        {'v': 'El {{retículo endoplasmático}} la recibe y la transporta.', 'txt': 'Es una red de conductos.'},
        {'v': 'El {{aparato de Golgi}} la modifica y la empaqueta.', 'txt': 'La prepara en una vesícula.'},
        {'v': 'La vesícula llega a la membrana y {{libera}} la proteína.', 'txt': 'El producto sale de la célula.'}], 'cierre': 'Las organelas trabajan en cadena.'}]),
    m('ordenar_x', consigna='Ordená el camino de una proteína que la célula envía afuera.', items=[
      {'lista': ['El ribosoma la fabrica', 'El retículo la transporta', 'El aparato de Golgi la empaqueta', 'Una vesícula la lleva hasta la membrana', 'La proteína sale de la célula']}]),
    ('Organela', 'Es una estructura del interior de la célula que realiza una función determinada, como una sección de una fábrica.'),
    'Los ribosomas no tienen membrana y también existen en las procariotas. Algunos están sueltos en el citosol y otros unidos al retículo. El retículo y el aparato de Golgi, formados por membranas, son propios de las células eucariotas.',
    ['Ribosoma: arma proteínas.', 'Golgi: empaqueta y envía.']),
  T('Obtener y transformar energía',
    m('esquema', items=[
      {'nombre': 'Dos transformadoras', 'cols': ['¿Qué miramos?', 'Mitocondria', 'Cloroplasto'], 'filas': [['Proceso', 'respiración celular', 'fotosíntesis'], ['Usa', 'alimento y oxígeno', 'luz, agua y dióxido de carbono'], ['Produce', 'energía utilizable', 'azúcares y oxígeno'], ['Está en', 'animales y vegetales', 'vegetales y algas']], 'inicio': 'Comparamos qué recibe y qué entrega cada una.', 'cierre': 'Una célula de hoja tiene las dos organelas.'}]),
    m('clasificar_x', consigna='¿A qué organela corresponde cada dato?', cajas=['Mitocondria', 'Cloroplasto'], cuantos=6, items=[
      ['Hace la respiración celular', 0], ['Obtiene energía a partir del alimento', 0], ['Está en las células de un león', 0], ['Libera energía que la célula puede usar', 0],
      ['Hace la fotosíntesis', 1], ['Necesita luz para fabricar azúcares', 1], ['Tiene el pigmento verde llamado clorofila', 1], ['Libera oxígeno cuando fabrica alimento', 1]]),
    ('Organelas de la energía', 'Las mitocondrias y los cloroplastos son las organelas que transforman la energía para que la célula pueda aprovecharla.'),
    'Una idea equivocada muy común es que las plantas solo hacen fotosíntesis. Sus células también respiran, de día y de noche, y para eso usan mitocondrias. Con los cloroplastos fabrican azúcares cuando hay luz y después aprovechan parte de ese alimento.',
    ['Las plantas tienen las dos.', 'Los animales no tienen cloroplastos.']),
  T('Digerir y guardar',
    m('capas', items=[
      {'nombre': 'Limpieza y depósito', 'texto': '{{Un lisosoma se une a una parte gastada de la célula|quién digiere|El <b>lisosoma</b> lleva enzimas digestivas.}} y {{la desarma en piezas pequeñas|resultado|Muchas piezas se pueden <b>reutilizar</b>.}}. Mientras tanto, {{una vacuola guarda agua y sustancias|quién almacena|La <b>vacuola</b> funciona como depósito.}}.', 'cierre': 'La célula recicla materiales y también los almacena.'}]),
    m('unir_x', consigna='Uní cada situación con la organela que participa.', items=[
      {'pares': [['Se desarman restos que ya no sirven', 'Lisosoma'], ['Una célula de planta guarda mucha agua', 'Vacuola grande'], ['Se arma una proteína', 'Ribosoma'], ['Se empaqueta un producto para enviarlo', 'Aparato de Golgi']]}]),
    ('Digestión y reserva', 'Algunas organelas se ocupan de descomponer materiales y otras de almacenar agua, nutrientes o desechos de la célula.'),
    'Los lisosomas son típicos de las células animales y contienen sustancias que rompen moléculas grandes; su membrana las mantiene separadas del resto. Las vacuolas almacenan, y en una célula vegetal adulta una sola puede ocupar la mayor parte del espacio.',
    ['Lisosoma: digiere.', 'Vacuola: almacena.'])],
  'recuerda': [
    R('Ribosoma', 'Es la estructura pequeña y sin membrana que se encarga de fabricar proteínas.', 'en todas las células'),
    R('Aparato de Golgi', 'Es el conjunto de sacos que modifica, empaqueta y envía las sustancias.', 'arma vesículas'),
    R('Mitocondria', 'Es la organela donde ocurre la mayor parte de la respiración celular.', 'energía del alimento'),
    R('Lisosoma', 'Es la organela con enzimas que digiere sustancias y restos de la célula.', 'reciclaje interno')]},
}

A4 = {
 '1': [
  CLA('Leé cada descripción y decidí de qué tipo de célula habla.', ['Procariota', 'Eucariota'], [('Su ADN está en el nucleoide', 'Procariota'), ('Su ADN está rodeado por una envoltura', 'Eucariota'), ('Es la célula de una bacteria del suelo', 'Procariota'), ('Es la célula de la hoja de un rosal', 'Eucariota')], 'Fijate si hay núcleo.'),
  MC('Mora vio ADN en una célula y concluyó que tenía que ser eucariota. ¿Cuál es el error?', ['Las dos clases tienen ADN: hay que fijarse si hay núcleo', 'Ninguna célula tiene ADN, así que vio otra cosa', 'Solo las procariotas tienen ADN'], 'Las dos clases tienen ADN: hay que fijarse si hay núcleo', 'El ADN no las distingue.', 'error'),
  MS('Elegí las DOS pruebas que apoyan que las mitocondrias fueron bacterias.', ['Tienen ADN propio', 'Pueden dividirse', 'Son de color verde', 'Tienen pared de celulosa'], ['Tienen ADN propio', 'Pueden dividirse'], 'Son rasgos que recuerdan a una bacteria.', 'analizar'),
  SA('Una bacteria mide 2 µm y una célula eucariota mide 30 µm. ¿Cuántas veces más larga es la eucariota? Escribí el número.', ['15', 'quince', '15 veces'], '30 dividido 2 es 15.')],
 '2': [
  UNI('Uní cada caso con lo que ocurre en la membrana.', [('El oxígeno entra hacia donde hay menos', 'difusión sin gasto de energía'), ('El agua pasa hacia el lado más salado', 'ósmosis'), ('La célula gasta energía para meter más de lo que ya abunda adentro', 'transporte activo')], 'Preguntate si gasta energía y qué se mueve.'),
  MC('Una ensalada de lechuga con mucha sal queda blanda al rato. ¿Por qué?', ['El agua sale de las células por ósmosis', 'La sal fabrica agua dentro de las hojas', 'Las células ganan una pared nueva'], 'El agua sale de las células por ósmosis', 'El agua va hacia donde hay más sal.', 'analizar'),
  CLA('Clasificá según si cada célula tiene pared celular.', ['Tiene pared', 'No tiene pared'], [('Célula de un roble', 'Tiene pared'), ('Célula de un caballo', 'No tiene pared'), ('Célula de un hongo', 'Tiene pared'), ('Glóbulo rojo humano', 'No tiene pared')], 'Los animales no tienen pared.'),
  KW('Una planta que no se riega se marchita. Explicá qué les pasa a sus células.', 'Hablá del agua y de la presión o firmeza.', [['agua'], ['presion', 'presión', 'firme', 'firmeza', 'vacian', 'vacían', 'achic']], 2, 'Pierden agua y presión, y por eso la planta pierde firmeza.', 'analizar')],
 '3': [
  CLA('¿Cada parte está en el núcleo o en el citoplasma de una célula eucariota?', ['Núcleo', 'Citoplasma'], [('Nucléolo', 'Núcleo'), ('Citosol', 'Citoplasma'), ('Cromatina', 'Núcleo'), ('Citoesqueleto', 'Citoplasma')], 'Pensá dónde se guarda el ADN.'),
  NUM('Una célula humana común tiene 46 cromosomas. Al dividirse en dos células iguales, ¿cuántos tiene cada hija?', 46, 'Cada hija recibe una copia completa.', 'analizar'),
  LIN('Tocá las dos frases equivocadas.', ['La envoltura nuclear tiene poros.', 'El citosol es lo mismo que el núcleo.', 'La cromatina está formada por ADN y proteínas.', 'El citoesqueleto está hecho de huesos diminutos.'], [1, 3], 'El citosol es el líquido y el citoesqueleto es de proteínas.'),
  FB('Un medicamento desarma las fibras de una célula, que pierde su forma: está afectando al ___.', [['citoesqueleto', 'cito esqueleto']], 'El citoesqueleto sostiene.')],
 '4': [
  UNI('Una célula tiene un problema. Uní cada falla con la organela afectada.', [('No puede armar proteínas', 'ribosomas'), ('Se le acumulan restos sin digerir', 'lisosomas'), ('No logra obtener energía del alimento', 'mitocondrias'), ('No puede empaquetar lo que envía', 'aparato de Golgi')], 'Relacioná la falla con la función.', 'analizar'),
  MC('Juan afirma que las plantas no necesitan mitocondrias porque tienen cloroplastos. ¿Qué le dirías?', ['Las plantas también respiran, y para eso usan mitocondrias', 'Tiene razón: una organela reemplaza a la otra', 'Las plantas no obtienen energía de ninguna forma'], 'Las plantas también respiran, y para eso usan mitocondrias', 'Tienen las dos.', 'error'),
  MS('Una célula muscular trabaja mucho. Elegí las DOS afirmaciones correctas.', ['Necesita bastante energía', 'Sus mitocondrias participan en la respiración celular', 'Fabrica azúcar con sus cloroplastos', 'No usa oxígeno nunca'], ['Necesita bastante energía', 'Sus mitocondrias participan en la respiración celular'], 'Los animales no tienen cloroplastos.', 'analizar'),
  ORD('Ordená lo que ocurre cuando un lisosoma recicla una parte gastada.', ['Una organela queda dañada', 'Se la envuelve y se une a un lisosoma', 'Las enzimas la desarman', 'La célula reutiliza las piezas'], 'Primero el daño y al final el reciclaje.')],
 '5': [
  ODD('Tres estructuras son propias de las eucariotas y una también está en las bacterias. ¿Cuál?', ['Ribosoma', 'Núcleo', 'Mitocondria', 'Aparato de Golgi'], 'Ribosoma', 'Los ribosomas están en todas las células.', 'analizar'),
  UNI('Uní cada parte de la célula con la comparación que mejor la describe.', [('Membrana', 'un control de entrada'), ('Núcleo', 'un archivo de instrucciones'), ('Mitocondria', 'una central de energía'), ('Vacuola', 'un depósito')], 'Pensá en la función.'),
  CLA('¿Cada proceso necesita que la célula gaste energía?', ['No gasta energía', 'Gasta energía'], [('Ósmosis del agua', 'No gasta energía'), ('Transporte activo de sales', 'Gasta energía'), ('Difusión del dióxido de carbono', 'No gasta energía'), ('Llevar sustancias hacia donde ya abundan', 'Gasta energía')], 'Lo pasivo va sin gasto.'),
  KW('Observás una célula con núcleo, pared y cloroplastos. ¿De qué clase es? Explicá con una pista.', 'Decí si es procariota o eucariota y de qué tipo de ser vivo.', [['eucariota'], ['vegetal', 'planta', 'alga']], 2, 'Es eucariota, de una planta o un alga.', 'analizar')],
}

E4 = [
 [1, MC('Al mirar una célula no se encuentra ningún núcleo y su ADN está en el citoplasma. ¿Qué es?', ['Una procariota', 'Una célula animal', 'Una célula vegetal'], 'Una procariota', 'No tiene núcleo.')],
 [1, FB('Según la teoría endosimbiótica, las mitocondrias y los cloroplastos antes fueron ___ que vivían por su cuenta.', [['bacterias', 'bacteria', 'procariotas']], 'Otra célula los incorporó.')],
 [1, TF('Las bacterias y las células de los animales tienen ribosomas, aunque solo las segundas tienen núcleo.', 'Verdadero', 'Los ribosomas están en las dos.', 'analizar')],
 [2, MC('Un glóbulo rojo se pone en agua destilada, sin sales. ¿Qué le puede pasar?', ['Se hincha porque le entra agua', 'Se arruga porque pierde agua', 'Le crece una pared de celulosa'], 'Se hincha porque le entra agua', 'El agua va hacia donde hay más sales.')],
 [2, UNI('Uní cada tipo de transporte o parte con su descripción.', [('Transporte pasivo', 'no gasta energía'), ('Transporte activo', 'gasta energía'), ('Pared celular', 'cubierta firme que da forma')], 'Compará las tres.')],
 [2, TF('Una célula vegetal tiene pared, así que no necesita tener membrana plasmática.', 'Falso', 'Tiene las dos.', 'error')],
 [3, MC('Una zona dentro del núcleo se dedica a armar las partes de los ribosomas. ¿Cómo se llama?', ['Nucléolo', 'Citosol', 'Vacuola'], 'Nucléolo', 'Está dentro del núcleo.')],
 [3, CLA('Clasificá cada elemento según forme parte o no del citoplasma.', ['Citoplasma', 'No es citoplasma'], [('Citosol', 'Citoplasma'), ('ADN dentro del núcleo', 'No es citoplasma'), ('Citoesqueleto', 'Citoplasma'), ('Pared celular', 'No es citoplasma')], 'El citoplasma va de la membrana al núcleo.', 'analizar')],
 [3, KW('Antes de dividirse, la cromatina se enrolla mucho. ¿Qué se forma y para qué ayuda?', 'Nombrá lo que se forma y relacionalo con la división.', [['cromosoma'], ['repart', 'separ', 'divi']], 2, 'Se forman cromosomas, que facilitan repartir el ADN.', 'analizar')],
 [4, MS('Elegí las DOS organelas que participan en armar y enviar una proteína.', ['Ribosoma', 'Aparato de Golgi', 'Cloroplasto', 'Lisosoma'], ['Ribosoma', 'Aparato de Golgi'], 'Uno fabrica y el otro empaqueta.')],
 [4, MC('Una célula de una hoja está al sol. ¿En qué organela fabrica azúcares usando la luz?', ['En el cloroplasto', 'En la mitocondria', 'En el lisosoma'], 'En el cloroplasto', 'Es la fotosíntesis.')],
 [4, FB('Para desarmar los restos de una organela vieja, una célula animal usa las enzimas de sus ___.', [['lisosomas', 'lisosoma']], 'Digieren restos.')],
 [4, ORD('Ordená el trabajo de las organelas con una proteína.', ['Ribosoma', 'Retículo endoplasmático', 'Aparato de Golgi', 'Vesícula que va a la membrana'], 'Se fabrica, se transporta, se empaqueta y sale.')],
]

CARP = {
 3: {
  '1': [('Una planta del balcón dobla sus tallos hacia la ventana. ¿Qué propiedad de los seres vivos está mostrando?', ['relacion', 'relación', 'la relación', 'la relacion'], 'La relación: responde a un estímulo.', 'aplicar'),
        ('Un compañero dice que una vela encendida está viva. ¿Qué tienen los seres vivos y la llama no? Completá: la llama no tiene ___.', ['celulas', 'células', 'celula', 'célula'], 'No tiene células.', 'error'),
        ('Al correr en un día de verano, Vera transpira y así cuida su temperatura interna. ¿Cómo se llama esa capacidad?', ['homeostasis', 'la homeostasis'], 'Homeostasis.', 'aplicar'),
        ('En el frasco de cuello curvo de Pasteur el caldo siguió limpio. ¿Qué quedaba atrapado en la curva?', ['polvo', 'el polvo', 'polvo del aire', 'los microbios', 'microbios'], 'El polvo del aire, con los microbios.', 'analizar')],
  '2': [('El estómago de un gato está formado por varios tejidos que trabajan juntos. ¿Qué nivel de organización es?', ['organo', 'órgano', 'un organo', 'un órgano'], 'Un órgano.', 'aplicar'),
        ('En un estanque viven muchos caracoles de una misma especie. ¿Qué nivel de organización forman todos juntos?', ['poblacion', 'población', 'una población', 'una poblacion'], 'Una población.', 'aplicar'),
        ('La nariz, la tráquea y los pulmones cooperan para respirar. ¿Qué nivel forman esos órganos?', ['sistema', 'un sistema', 'sistema respiratorio'], 'Un sistema.', 'aplicar'),
        ('Un compañero llamó comunidad a una laguna con sus peces, su agua y su barro. ¿Cuál es el nivel correcto?', ['ecosistema', 'un ecosistema', 'el ecosistema'], 'Ecosistema, porque incluye el ambiente.', 'error')],
  '3': [('Ana busca en una célula la parte que guarda el material genético. ¿Cómo se llama esa parte?', ['nucleo', 'núcleo', 'el núcleo', 'el nucleo'], 'El núcleo.', 'aplicar'),
        ('Con el microscopio, Bruno ve una célula de hoja que fabrica alimento con luz. ¿Qué organela lo hace?', ['cloroplasto', 'cloroplastos', 'el cloroplasto', 'los cloroplastos'], 'El cloroplasto.', 'aplicar'),
        ('Una bacteria del suelo no tiene núcleo. ¿Qué nombre recibe ese tipo de célula?', ['procariota', 'procariotas', 'célula procariota'], 'Procariota.', 'aplicar'),
        ('Un compañero afirma que las plantas no tienen mitocondrias porque tienen cloroplastos. ¿Qué organela está olvidando?', ['mitocondria', 'mitocondrias', 'la mitocondria', 'las mitocondrias'], 'La mitocondria: las plantas la tienen.', 'error')],
  '4': [('Dana usa un ocular de 10× y un objetivo de 40×. ¿Cuál es el aumento total? Respondé solo el número.', ['400', '400x', '400×'], '400×.', 'aplicar'),
        ('Eli va a buscar una célula en un preparado nuevo. ¿Con qué aumento le conviene empezar: el menor o el mayor?', ['menor', 'el menor', 'con el menor'], 'Con el menor.', 'aplicar'),
        ('Fede usa un microscopio y apoya el ojo en una lente para mirar la muestra. ¿Cómo se llama esa lente?', ['ocular', 'el ocular'], 'El ocular.', 'aplicar'),
        ('Un compañero dejó el portaobjetos apoyado al lado de la lámpara. ¿En qué parte del microscopio tiene que ponerlo?', ['platina', 'en la platina', 'la platina'], 'En la platina.', 'error')]},
 4: {
  '1': [('Una célula del suelo no tiene núcleo ni organelas con membrana. ¿De qué tipo de célula se trata?', ['procariota', 'procariotas', 'la procariota'], 'Procariota.', 'aplicar'),
        ('En una bacteria, el ADN queda en una zona del citoplasma sin envoltura. ¿Cómo se llama esa zona?', ['nucleoide', 'el nucleoide'], 'El nucleoide.', 'aplicar'),
        ('Una levadura es un hongo de una sola célula con núcleo. ¿Su célula es procariota o eucariota?', ['eucariota', 'es eucariota', 'la eucariota'], 'Eucariota.', 'analizar'),
        ('Un compañero dice que las mitocondrias nunca tuvieron relación con bacterias. ¿Qué material propio de ellas apoya lo contrario?', ['adn', 'el adn', 'su adn', 'adn propio'], 'Su ADN propio.', 'error')],
  '2': [('La membrana deja entrar algunas sustancias y frena otras. ¿Cómo se llama esa propiedad?', ['permeabilidad selectiva', 'selectiva', 'la permeabilidad selectiva'], 'Permeabilidad selectiva.', 'aplicar'),
        ('El oxígeno entra en una célula por difusión, sin que ella gaste energía. ¿Qué tipo de transporte es?', ['pasivo', 'transporte pasivo', 'el pasivo'], 'Transporte pasivo.', 'aplicar'),
        ('Una célula de lechuga se pone en agua muy salada. ¿El agua entra o sale de la célula?', ['sale', 'el agua sale'], 'Sale, por ósmosis.', 'analizar'),
        ('Un compañero dibujó una célula de perro con pared de celulosa. ¿Qué cubierta sí tiene que rodear a esa célula?', ['membrana', 'la membrana', 'membrana plasmática', 'membrana plasmatica'], 'La membrana plasmática.', 'error')],
  '3': [('La parte de la célula que dirige sus actividades guarda las instrucciones. ¿Cómo se llama la molécula que las lleva?', ['adn', 'el adn'], 'El ADN.', 'aplicar'),
        ('Una célula humana común se está por dividir y se ven sus cromosomas. ¿Cuántos tiene normalmente?', ['46'], '46.', 'aplicar'),
        ('Muchas reacciones ocurren en la parte líquida del citoplasma. ¿Cómo se llama ese líquido?', ['citosol', 'el citosol'], 'El citosol.', 'aplicar'),
        ('Un compañero escribió que los ribosomas se arman en el citoesqueleto. ¿En qué zona del núcleo se arman sus partes?', ['nucleolo', 'nucléolo', 'el nucleolo', 'el nucléolo'], 'En el nucléolo.', 'error')],
  '4': [('Una célula del páncreas tiene que fabricar muchas proteínas. ¿Qué estructuras se encargan de armarlas?', ['ribosoma', 'ribosomas', 'los ribosomas'], 'Los ribosomas.', 'aplicar'),
        ('Una célula muscular obtiene energía del alimento mediante la respiración celular. ¿En qué organela ocurre principalmente?', ['mitocondria', 'la mitocondria', 'mitocondrias', 'en la mitocondria'], 'En la mitocondria.', 'aplicar'),
        ('En una célula animal hay restos viejos que deben desarmarse. ¿Qué organela con enzimas lo hace?', ['lisosoma', 'lisosomas', 'el lisosoma', 'los lisosomas'], 'El lisosoma.', 'aplicar'),
        ('Un compañero ubicó cloroplastos en una célula de caballo. ¿Qué proceso no puede hacer esa célula con ellos porque no los tiene?', ['fotosintesis', 'fotosíntesis', 'la fotosíntesis', 'la fotosintesis'], 'La fotosíntesis.', 'error')]},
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

TOD = {3: (L3, A3, E3), 4: (L4, A4, E4)}
for n in ([int(x) for x in sys.argv[1:]] or [3, 4]):
    L, A, E = TOD[n]
    print('=== MISIÓN', n)
    guardar(os.path.join(RAIZ, f'contenido/naturales-1/mision-{n}/mision-{n}.json'), ajustes=ajustar(L, A, E, CARP[n]))
