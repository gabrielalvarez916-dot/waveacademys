# Ciencias Naturales Integradas I · Misiones 5 y 6: lección (ejemplo y práctica por pantalla), actividades, generales, examen y carpeta.
# Las clases animadas NO se tocan.
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.dirname(__file__))
from armar import *
from lengua1_1_2 import MC, TF, ORD, UNI, CLA, TAP, MS, SA, KW, FB, ODD
RAIZ = os.path.join(os.path.dirname(__file__), '..', '..', '..')
def NUM(p, v, e, n='aplicar'): return {"t": "numeric", "p": p, "o": {}, "r": {"acepta": [v]}, "e": e, "n": n}
def LIN(p, seg, tocar, e, n='analizar'): return {"t": "tap_text", "p": p, "o": {"segmentos": seg, "modo": "lineas"}, "r": {"tocar": tocar}, "e": e, "n": n}

# ===================== MISIÓN 5 · Clasificación de los seres vivos =====================
L5 = {
 '1': {'temas': [
  T('Para qué sirve clasificar',
    m('capas', items=[
      {'nombre': 'Tres formas de agrupar', 'texto': 'Agrupamos una bacteria aparte porque {{no tiene núcleo|estructura|Miramos <b>cómo son sus células</b>.}}, juntamos al roble con el pasto porque {{fabrican su alimento|nutrición|Miramos <b>cómo se alimentan</b>.}} y reunimos al gato con el tigre porque {{comparten un antepasado cercano|parentesco|Miramos su <b>historia evolutiva</b>.}}.', 'cierre': 'Cada agrupación usa un criterio que se puede explicar.'}]),
    m('elegir_x', consigna='Elegí qué criterio se usó en cada caso.', items=[
      {'cons': 'Se separan los seres vivos que hacen fotosíntesis de los que comen a otros.', 'ops': ['La nutrición', 'El tamaño', 'El lugar donde viven'], 'ayuda': 'Pensá cómo consiguen el alimento.'},
      {'cons': 'Se comparan fragmentos de ADN para saber qué especies descienden de un antepasado común.', 'ops': ['El parentesco evolutivo', 'El color', 'La forma de moverse'], 'ayuda': 'El ADN habla de la herencia.'}]),
    ('Criterio de clasificación', 'Es la característica elegida para decidir qué seres vivos van juntos y cuáles quedan en grupos distintos.'),
    'Un buen criterio tiene que poder comprobarse y dar el mismo resultado sin importar quién lo use. Los científicos prefieren los rasgos que reflejan la historia compartida, porque el aspecto puede engañar: un delfín se parece a un pez, pero está emparentado con las vacas.',
    ['El aspecto puede engañar.', 'El ADN aporta pruebas de parentesco.']),
  T('Las categorías, una dentro de otra',
    m('esquema', items=[
      {'nombre': 'Dónde se ubica un gato', 'cols': ['Categoría', 'Gato doméstico'], 'filas': [['Reino', 'Animalia'], ['Filo', 'Chordata'], ['Clase', 'Mammalia'], ['Orden', 'Carnivora'], ['Familia', 'Felidae'], ['Género', 'Felis'], ['Especie', 'Felis catus']], 'inicio': 'Bajamos <b>de lo más amplio a lo más específico</b>.', 'cierre': 'En cada paso quedan menos seres, pero más parecidos.'}]),
    m('ordenar_x', consigna='Ordená las categorías de la más amplia a la más específica.', items=[
      {'lista': ['Reino', 'Filo', 'Clase', 'Orden', 'Familia', 'Género', 'Especie']}]),
    ('Categorías taxonómicas', 'Son los niveles en que se ordenan los grupos de seres vivos, desde los más amplios hasta los más pequeños.'),
    'Funcionan como cajas guardadas unas dentro de otras. Un reino contiene varios filos, cada filo contiene clases, y así hasta llegar a la especie. Por eso dos animales de la misma familia también comparten el orden, la clase, el filo y el reino.',
    ['Arriba: muchos seres distintos.', 'Abajo: pocos y muy parecidos.']),
  T('Quién está más emparentado',
    m('transformar', rotulo='Comparación', items=[
      {'nombre': 'Gato, tigre y perro', 'antes': 'Queremos saber con quién comparte más categorías el gato.', 'pasos': [
        {'v': 'El gato y el perro comparten el {{orden}} Carnivora.', 'txt': 'Sus familias son distintas.'},
        {'v': 'El gato y el tigre comparten también la {{familia}} Felidae.', 'txt': 'Coinciden en un nivel más bajo.'},
        {'v': 'El gato está más emparentado con el {{tigre}}.', 'txt': 'Cuanto más baja es la categoría compartida, mayor es el parentesco.'}], 'cierre': 'Para comparar, buscamos hasta dónde coinciden.'}]),
    m('completar_x', consigna='Completá las comparaciones.', items=[
      {'texto': 'Dos especies del mismo género comparten además la misma [[familia/especie]]. El grupo que reúne a los individuos más parecidos es la [[especie/clase/reino]].'},
      {'texto': 'Dos seres que solo comparten el reino están [[poco/muy]] emparentados. Dentro de una clase puede haber [[varios órdenes/varios reinos/varios filos]].'}]),
    ('Especie', 'Es el grupo de seres parecidos que pueden reproducirse entre sí y tener hijos que también puedan reproducirse.'),
    'Es la categoría más específica del sistema. El caballo y el burro pueden tener una cría, la mula, pero esa cría casi nunca puede tener descendencia, y por eso se consideran especies diferentes. La idea de reproducción no sirve igual para todos, como las bacterias.',
    ['Es la categoría más específica.', 'Caballo y burro: dos especies.'])],
  'recuerda': [
    R('Taxonomía', 'Es la rama de la biología que ordena y nombra a los seres vivos.', 'grupos y nombres'),
    R('Criterio', 'Es el rasgo que usamos para decidir en qué grupo queda cada ser vivo.', 'tener o no núcleo'),
    R('Parentesco evolutivo', 'Es la relación que existe entre especies que descienden de un mismo antepasado.', 'gato y tigre'),
    R('Especie', 'Es la categoría más específica y reúne a individuos capaces de dejar descendencia fértil.', 'Felis catus')]},
 '2': {'temas': [
  T('Los cinco reinos',
    m('esquema', items=[
      {'nombre': 'Mapa de los reinos', 'raiz': 'Seres vivos', 'ramas': [
        ['Monera', ['sin núcleo', 'bacterias'], 'Es el único reino de <b>procariotas</b>.'],
        ['Protista', ['con núcleo, casi siempre una célula'], 'Incluye <b>amebas y muchas algas</b>.'],
        ['Fungi', ['absorben el alimento'], 'Son los <b>hongos</b>.'],
        ['Plantae', ['hacen fotosíntesis'], 'Son las <b>plantas</b>.'],
        ['Animalia', ['ingieren el alimento'], 'Son los <b>animales</b>.']], 'cierre': 'Esta clasificación en cinco reinos se usa mucho para estudiar.'}]),
    m('unir_x', consigna='Uní cada ser vivo con su reino.', items=[
      {'pares': [['Bacteria del intestino', 'Monera'], ['Paramecio', 'Protista'], ['Levadura del pan', 'Fungi'], ['Helecho', 'Plantae'], ['Estrella de mar', 'Animalia']]}]),
    ('Reino', 'Es una de las categorías más amplias y agrupa a seres vivos que comparten rasgos muy básicos de sus células.'),
    'El modelo de cinco reinos fue propuesto por Robert Whittaker en 1969. Para armarlo tuvo en cuenta el tipo de célula, la cantidad de células y la manera de alimentarse. Hoy la ciencia también usa categorías mayores llamadas dominios, que separan dos grupos distintos de procariotas.',
    ['Cinco reinos: modelo de Whittaker.', 'La clasificación se revisa con nuevas pruebas.']),
  T('Una clave para los reinos',
    m('clave', clave='reinos'),
    m('clave_x', clave='reinos'),
    ('Rasgos diagnósticos', 'Son las características que permiten decidir con seguridad a qué grupo pertenece un ser vivo que observamos.'),
    'Conviene hacer las preguntas siguiendo siempre un orden. Primero se revisa si las células tienen núcleo. Después se mira cuántas células hay y cómo se organizan. Por último se averigua de qué manera consigue el alimento, que separa muy bien a los tres reinos con más organismos de muchas células.',
    ['Primero el núcleo.', 'Al final, la nutrición.']),
  T('Hongos, plantas y animales no se confunden',
    m('marcar', rotulo='Pista', items=[
      {'nombre': 'El champiñón', 'texto': '{{No se desplaza de un lugar a otro.|<b>No alcanza</b>: las plantas tampoco se desplazan.}} {{No tiene clorofila ni fabrica su alimento.|<b>Importante</b>: entonces no es una planta.}} {{Libera sustancias afuera y absorbe lo digerido.|<b>Clave</b>: así se alimentan los hongos.}} {{Su pared tiene quitina.|<b>Confirma</b>: es del reino Fungi.}}', 'cierre': 'Aunque crezca en la tierra, un champiñón no es una planta.'}]),
    m('clasificar_x', consigna='¿La descripción es de un hongo, de una planta o de un animal?', cajas=['Hongo', 'Planta', 'Animal'], cuantos=6, items=[
      ['Absorbe su alimento y tiene quitina', 0], ['Descompone un tronco caído desde afuera', 0], ['Fabrica azúcares con luz', 1], ['Tiene pared de celulosa y cloroplastos', 1], ['Ingiere el alimento y lo digiere adentro', 2], ['No tiene pared celular y come otros seres', 2]]),
    ('Autótrofos y heterótrofos', 'Los autótrofos producen su propio alimento, mientras que los heterótrofos lo obtienen a partir de otros seres vivos.'),
    'Las plantas son autótrofas gracias a la fotosíntesis. Los animales y los hongos dependen de materia producida por otros, aunque lo hacen de maneras distintas: unos tragan el alimento y los otros lo digieren fuera del cuerpo y después lo absorben.',
    ['Planta: produce su alimento.', 'Hongo: absorbe; animal: ingiere.'])],
  'recuerda': [
    R('Monera', 'Es el reino que reúne a organismos de una sola célula sin núcleo.', 'bacterias del yogur'),
    R('Protista', 'Es el reino de organismos con núcleo, en general sencillos y de una célula.', 'una ameba de charco'),
    R('Fungi', 'Es el reino de los hongos, que absorben su alimento y tienen quitina.', 'levaduras y mohos'),
    R('Autótrofo', 'Es el ser vivo capaz de fabricar su propio alimento a partir de sustancias simples.', 'un helecho')]},
 '3': {'temas': [
  T('Un nombre para todo el mundo',
    m('marcar', rotulo='Problema', items=[
      {'nombre': 'Nombres que confunden', 'texto': '{{En un lugar le dicen puma.|Es un <b>nombre común</b>.}} {{En otro le dicen león de montaña.|Es el <b>mismo animal</b> con otro nombre.}} {{Un libro de cualquier país escribe Puma concolor.|Es el <b>nombre científico</b>: se entiende en todas partes.}}', 'cierre': 'El nombre científico evita malentendidos entre idiomas y regiones.'}]),
    m('elegir_x', consigna='Elegí la explicación correcta.', items=[
      {'cons': 'Dos personas de distintos países llaman de la misma manera a dos peces diferentes.', 'ops': ['Un nombre común puede referirse a especies distintas', 'Los dos peces son obligatoriamente la misma especie', 'Los peces no tienen nombre científico'], 'ayuda': 'El nombre común cambia según el lugar.'},
      {'cons': 'Una investigadora quiere que su informe se entienda en cualquier idioma.', 'ops': ['Debe incluir el nombre científico de la especie', 'Debe usar solo el apodo local', 'Debe inventar un nombre nuevo cada vez'], 'ayuda': 'Hace falta un nombre compartido.'}]),
    ('Nombre científico', 'Es el nombre único y aceptado internacionalmente que identifica a una especie entre científicos de todos los países.'),
    'Se escribe con palabras en latín o tratadas como latinas, una lengua que ya no cambia por el uso diario. Antes se usaban descripciones larguísimas para nombrar cada especie, difíciles de recordar y de comparar entre un autor y otro.',
    ['Es el mismo en todo el mundo.', 'Se apoya en el latín.']),
  T('Las dos palabras',
    m('oracion', items=[
      {'nombre': 'Felis catus', 'partes': [['Felis', 'Género', 'La primera palabra indica el <b>género</b>, un grupo de especies cercanas.'], ['catus', 'Epíteto específico', 'La segunda, junto con la primera, señala la <b>especie</b>.']], 'cierre': 'Solo las dos palabras juntas nombran a la especie.'},
      {'nombre': 'Canis lupus', 'partes': [['Canis', 'Género', 'Lo comparten el <b>lobo</b> y otras especies cercanas.'], ['lupus', 'Epíteto específico', 'Combinado con Canis nombra al <b>lobo</b>.']], 'cierre': 'El epíteto solo no alcanza para identificar.'}]),
    m('unir_x', consigna='Uní cada elemento del nombre Panthera onca con lo que representa.', items=[
      {'pares': [['Panthera', 'el género'], ['onca', 'el epíteto específico'], ['Panthera onca', 'la especie completa'], ['Linneo', 'quien difundió el sistema']]}]),
    ('Sistema binomial', 'Es la forma de nombrar a cada especie combinando el nombre de su género con una segunda palabra propia.'),
    'Carlos Linneo lo aplicó de manera ordenada en el siglo XVIII y desde entonces se mantiene. Si dos especies comienzan con la misma palabra, pertenecen al mismo género, y eso informa que están muy emparentadas, como el lobo y el coyote del género Canis.',
    ['Primera palabra: género.', 'Mismo género: parientes cercanos.']),
  T('Cómo se escribe bien',
    m('transformar', rotulo='Corrección', items=[
      {'nombre': 'Un nombre mal escrito', 'antes': 'En un trabajo aparece: homo Sapiens, en letra común.', 'pasos': [
        {'v': 'El género lleva {{mayúscula}}: Homo', 'txt': 'La primera palabra comienza en grande.'},
        {'v': 'El epíteto va en {{minúscula}}: queda Homo sapiens', 'txt': 'La segunda palabra no lleva mayúscula.'},
        {'v': 'Se destaca en cursiva: {{<i>Homo sapiens</i>}}', 'txt': 'Si se escribe a mano, se subraya.'}], 'cierre': 'Son tres detalles que siempre hay que revisar.'}]),
    m('marcar_x', consigna='Tocá los nombres bien escritos en cuanto a mayúsculas.', items=[
      {'cons': 'En todos falta la cursiva: mirá solo las mayúsculas.', 'texto': '[[Canis lupus|1]] [[canis Lupus|0]] [[Felis catus|1]] [[FELIS CATUS|0]] [[Panthera leo|1]]'},
      {'cons': 'Revisá estos otros nombres.', 'texto': '[[Zea mays|1]] [[Zea Mays|0]] [[Apis mellifera|1]] [[apis mellifera|0]] [[Equus asinus|1]]'}]),
    ('Reglas de escritura', 'Son las normas compartidas que indican cómo anotar un nombre científico para que cualquiera pueda reconocerlo.'),
    'Después de haberlo escrito completo una vez, es habitual abreviar el género con su inicial y un punto, por ejemplo H. sapiens en lugar de repetir cada vez la forma larga. El epíteto nunca se abrevia de esa forma ni se usa solo, porque la misma palabra puede repetirse en géneros distintos.',
    ['Cursiva o subrayado.', 'Se puede abreviar solo el género.'])],
  'recuerda': [
    R('Nombre común', 'Es la denominación de uso diario, que puede cambiar según la región o el idioma.', 'león de montaña'),
    R('Género', 'Es la primera palabra del nombre científico y reúne especies muy cercanas.', 'Canis, en Canis lupus'),
    R('Epíteto específico', 'Es la segunda palabra del nombre científico y va escrita toda en minúscula.', 'lupus, en Canis lupus'),
    R('Linneo', 'Fue el naturalista que ordenó y difundió el sistema de nombres de dos palabras.', 'siglo XVIII')]},
 '4': {'temas': [
  T('Usar una clave paso a paso',
    m('clave', clave='vertebrados'),
    m('clave_x', clave='vertebrados'),
    ('Clave dicotómica', 'Es una guía formada por preguntas de dos opciones que lleva paso a paso hasta identificar un ser vivo.'),
    'Se empieza siempre por la primera pregunta y se elige la respuesta que coincide con lo observado. Cada elección descarta algunos grupos y deja otros. No conviene saltearse pasos ni adivinar por el aspecto general, porque así aparecen los errores de identificación.',
    ['Empezar desde el principio.', 'Observar antes de responder.']),
  T('Qué preguntas sirven',
    m('marcar', rotulo='Preguntas', items=[
      {'nombre': 'Cuatro preguntas para un caracol', 'texto': '{{¿Tiene concha?|<b>Sirve</b>: se puede ver.}} {{¿Cuántas patas tiene?|<b>Sirve</b>: se puede contar.}} {{¿Es lindo?|<b>No sirve</b>: depende de quién mira.}} {{¿Es peligroso?|<b>No sirve</b>: no es un rasgo claro del cuerpo.}}', 'cierre': 'Las buenas preguntas dan la misma respuesta a cualquier persona.'}]),
    m('clasificar_x', consigna='¿La pregunta se responde observando el cuerpo o depende de una opinión?', cajas=['Se observa', 'Es una opinión'], cuantos=6, items=[
      ['¿Tiene antenas?', 0], ['¿Tiene alas?', 0], ['¿Cuántas patas tiene?', 0], ['¿Tiene el cuerpo en anillos?', 0], ['¿Es simpático?', 1], ['¿Es feo?', 1], ['¿Da asco?', 1], ['¿Es bonito su color?', 1]]),
    ('Rasgo observable', 'Es una característica del organismo que se puede ver o contar y que sirve para formular una pregunta.'),
    'La cantidad de patas, la presencia de antenas o de una concha son buenas pistas. En cambio, palabras como lindo, grande o peligroso dependen de quién mira y llevan a caminos diferentes. Una clave solo sirve para los grupos que fueron incluidos al armarla.',
    ['Se puede contar o ver.', 'Cada clave tiene un alcance.']),
  T('Construir tu propia clave',
    m('esquema', items=[
      {'nombre': 'Cuatro objetos del patio', 'raiz': 'Helecho, caracol, hormiga y araña', 'ramas': [
        ['¿Hace fotosíntesis?', ['sí: helecho'], 'La primera pregunta separa a <b>uno</b> de los cuatro.'],
        ['¿Tiene patas?', ['no: caracol'], 'Entre los que quedan, separa al <b>caracol</b>.'],
        ['¿Tiene seis patas?', ['sí: hormiga', 'no: araña'], 'La última pregunta separa a <b>los dos</b> restantes.']], 'cierre': 'Con cuatro seres alcanzaron tres preguntas.'}]),
    m('ordenar_x', consigna='Ordená los pasos para construir una clave dicotómica.', items=[
      {'lista': ['Elegir los seres que se van a identificar', 'Observar y anotar sus rasgos', 'Hacer una pregunta que los divida en dos grupos', 'Repetir con cada grupo hasta que quede uno solo', 'Probar la clave con otra persona']}]),
    ('Construcción de una clave', 'Consiste en dividir un conjunto de seres en dos grupos una y otra vez hasta separarlos a todos.'),
    'Una buena pregunta deja al menos un ser de cada lado y tiene una respuesta clara para todos. Cuando una persona que no conoce los ejemplares logra llegar a los nombres correctos usando solamente tus preguntas, la herramienta está bien armada.',
    ['Cada pregunta divide en dos.', 'Se prueba con otra persona.'])],
  'recuerda': [
    R('Dicotómico', 'Significa que en cada paso la guía ofrece solamente dos caminos para elegir.', 'sí o no'),
    R('Identificar', 'Es averiguar a qué grupo o especie pertenece un ser vivo que observamos.', 'con una clave'),
    R('Rasgo útil', 'Es una característica clara que se puede observar y que separa a los ejemplares.', 'tener antenas'),
    R('Alcance', 'Es el conjunto de seres vivos que una clave permite reconocer correctamente.', 'solo vertebrados')]},
}

A5 = {
 '1': [
  UNI('Uní cada decisión con el criterio de clasificación usado.', [('Separar células con núcleo y sin núcleo', 'estructura'), ('Separar a quienes fabrican alimento', 'nutrición'), ('Comparar el ADN de dos aves', 'parentesco evolutivo')], 'Fijate qué se observa en cada caso.'),
  MC('Iván puso juntos a un murciélago y a una paloma en la misma clase porque los dos vuelan. ¿Cuál es el problema?', ['Volar no prueba parentesco: el murciélago es un mamífero', 'Ninguno de los dos puede clasificarse', 'Los dos son aves porque tienen alas'], 'Volar no prueba parentesco: el murciélago es un mamífero', 'El aspecto puede engañar.', 'error'),
  ORD('Ordená estas categorías de la que agrupa más seres a la que agrupa menos.', ['Filo', 'Orden', 'Familia', 'Especie'], 'Cada una incluye a la siguiente.', 'analizar'),
  FB('El león y el tigre pertenecen al mismo género, así que también comparten la misma ___ (la categoría inmediatamente superior).', [['familia']], 'La familia incluye al género.', 'aplicar')],
 '2': [
  CLA('Ubicá a cada organismo según tenga o no núcleo en sus células.', ['Sin núcleo (Monera)', 'Con núcleo (otros reinos)'], [('Una bacteria del suelo', 'Sin núcleo (Monera)'), ('Una ameba de un charco', 'Con núcleo (otros reinos)'), ('Una cianobacteria', 'Sin núcleo (Monera)'), ('Un moho del pan', 'Con núcleo (otros reinos)')], 'Solo las bacterias son procariotas.'),
  MS('Un organismo tiene muchas células con núcleo y no hace fotosíntesis. Elegí los DOS reinos en los que podría estar.', ['Fungi', 'Animalia', 'Plantae', 'Monera'], ['Fungi', 'Animalia'], 'Falta saber cómo se alimenta.', 'analizar'),
  KW('Encontrás un organismo de muchas células que absorbe su alimento y tiene quitina. ¿De qué reino es? Explicá con una pista.', 'Nombrá el reino y una característica.', [['fungi', 'hongo'], ['absorb', 'quitina']], 2, 'Es del reino Fungi.', 'aplicar'),
  MC('Sofi anotó a un hongo de sombrero como planta porque crece en el suelo. ¿Cómo se corrige?', ['Es del reino Fungi: no hace fotosíntesis y absorbe el alimento', 'Es una planta, porque no camina', 'Es del reino Monera porque vive en la tierra'], 'Es del reino Fungi: no hace fotosíntesis y absorbe el alimento', 'El lugar no define el reino.', 'error')],
 '3': [
  CLA('Pensá qué clase de nombre es cada uno y clasificalo.', ['Nombre común', 'Nombre científico'], [('Lobo', 'Nombre común'), ('Canis lupus', 'Nombre científico'), ('Maíz', 'Nombre común'), ('Zea mays', 'Nombre científico')], 'El científico tiene dos palabras en latín.', 'analizar'),
  LIN('Un alumno escribió cuatro anotaciones. Tocá las dos que tienen un error de mayúsculas.', ['Apis mellifera', 'panthera leo', 'Equus caballus', 'Canis Familiaris'], [1, 3], 'Mayúscula solo en el género.'),
  FB('Canis latrans y Canis lupus comparten el ___ llamado Canis.', [['género', 'genero']], 'Es la primera palabra.', 'aplicar'),
  MS('Mirás los nombres Panthera leo, Panthera onca y Felis catus. Elegí las DOS conclusiones correctas.', ['Panthera leo y Panthera onca son del mismo género', 'Felis catus es de otro género', 'Los tres son la misma especie', 'Leo es el nombre del género'], ['Panthera leo y Panthera onca son del mismo género', 'Felis catus es de otro género'], 'La primera palabra es el género.', 'analizar')],
 '4': [
  ORD('Una clave pregunta primero por las plumas, después por los pelos y por último por las aletas. Ordená las preguntas.', ['¿Tiene plumas?', '¿Tiene pelos?', '¿Tiene aletas?'], 'Se sigue el orden de la clave.'),
  SA('Clave: «¿Tiene plumas? Sí: ave. No: ¿tiene pelos? Sí: mamífero. No: pez». Un animal sin plumas y con pelos, ¿qué es? Escribí el grupo.', ['mamífero', 'mamifero', 'un mamífero', 'un mamifero'], 'Se responde no y después sí.', 'aplicar'),
  CLA('¿Cada pregunta sirve para una clave o es demasiado subjetiva?', ['Sirve', 'No sirve'], [('¿Tiene alas?', 'Sirve'), ('¿Es bonito?', 'No sirve'), ('¿Cuántas patas tiene?', 'Sirve'), ('¿Da miedo?', 'No sirve')], 'Tiene que poder observarse.', 'analizar'),
  MC('En una clave sobre trébol, pino y rosal, la primera pregunta es «¿Está vivo?». ¿Por qué no sirve?', ['Porque los tres responden lo mismo y no se separan', 'Porque las plantas no están vivas', 'Porque una clave no puede tener preguntas'], 'Porque los tres responden lo mismo y no se separan', 'Cada pregunta tiene que dividir.', 'error')],
 '5': [
  ODD('Tres nombres respetan las mayúsculas y uno no. ¿Cuál es el intruso?', ['homo Sapiens', 'Felis catus', 'Zea mays', 'Apis mellifera'], 'homo Sapiens', 'El género va con mayúscula.', 'analizar'),
  UNI('Repaso: uní cada pista con el concepto.', [('Célula sin núcleo', 'Monera'), ('La categoría más baja', 'especie'), ('Primera palabra de un nombre científico', 'género'), ('Preguntas de dos opciones', 'clave dicotómica')], 'Son temas de toda la misión.'),
  KW('Dos animales tienen forma parecida, pero su ADN es muy distinto. ¿Conviene ponerlos juntos? Explicá.', 'Respondé y nombrá en qué se basa la clasificación.', [['no'], ['adn', 'parentesco', 'antepasado']], 2, 'No: pesa el parentesco.', 'analizar'),
  TF('Un organismo de una sola célula con núcleo puede pertenecer al reino Monera.', 'Falso', 'Monera no tiene núcleo.', 'analizar')],
}

E5 = [
 [1, MC('Una investigadora agrupa especies comparando su ADN. ¿Qué criterio está usando?', ['El parentesco evolutivo', 'El tamaño del cuerpo', 'El lugar donde viven'], 'El parentesco evolutivo', 'El ADN muestra antepasados compartidos.')],
 [1, ORD('Ordená de la categoría más amplia a la más específica.', ['Reino', 'Clase', 'Familia', 'Género', 'Especie'], 'Se va achicando el grupo.', 'recordar')],
 [1, TF('Dos especies de la misma familia comparten también el mismo orden.', 'Verdadero', 'El orden incluye a la familia.', 'analizar')],
 [2, UNI('Uní cada descripción con su reino.', [('Una célula sin núcleo', 'Monera'), ('Muchas células y fotosíntesis', 'Plantae'), ('Muchas células e ingiere alimento', 'Animalia')], 'Núcleo y nutrición.')],
 [2, MC('Una levadura tiene una sola célula con núcleo y pared de quitina. ¿En qué reino se la ubica?', ['Fungi', 'Monera', 'Plantae'], 'Fungi', 'Es un hongo de una célula.')],
 [2, FB('Un ser vivo que fabrica su propio alimento se llama ___.', [['autótrofo', 'autotrofo', 'autótrofa', 'autotrofa']], 'Como las plantas.')],
 [3, MC('Un coyote se llama latrans en la segunda palabra y su género es Canis. ¿Cómo se anota bien?', ['Canis latrans', 'latrans Canis', 'latrans solamente'], 'Canis latrans', 'Género con mayúscula y luego el epíteto.')],
 [3, KW('¿Por qué un biólogo prefiere el nombre científico al nombre común?', 'Pensá en lo que pasa entre países o regiones.', [['unico', 'único', 'mismo', 'igual'], ['mundo', 'país', 'pais', 'lugar', 'idioma', 'region', 'región', 'confus']], 2, 'Es único en todo el mundo y evita confusiones.', 'analizar')],
 [3, CLA('En el nombre Apis mellifera y sus datos, clasificá cada afirmación.', ['Correcta', 'Incorrecta'], [('Apis es el género', 'Correcta'), ('mellifera es el género', 'Incorrecta'), ('Las dos palabras nombran la especie', 'Correcta'), ('Alcanza con escribir mellifera', 'Incorrecta')], 'Género primero.', 'analizar')],
 [4, SA('Clave: «¿Tiene 6 patas? Sí: insecto. No: ¿tiene 8 patas? Sí: arácnido. No: otro grupo». Un animal de 8 patas, ¿qué es?', ['arácnido', 'aracnido', 'un arácnido', 'un aracnido'], 'No y después sí.', 'aplicar')],
 [4, MS('Elegí las DOS preguntas que sirven para una clave dicotómica.', ['¿Tiene concha?', '¿Tiene antenas?', '¿Es simpático?', '¿Te gusta su color?'], ['¿Tiene concha?', '¿Tiene antenas?'], 'Se pueden observar.')],
 [4, ORD('Ordená cómo se usa una clave.', ['Observar el ejemplar', 'Leer la primera pregunta', 'Elegir el camino que coincide', 'Seguir hasta llegar a un nombre'], 'Primero se observa.')],
 [4, MC('Un compañero salteó la primera pregunta de una clave y llegó a un grupo equivocado. ¿Qué debe hacer?', ['Volver al principio y responder cada paso en orden', 'Elegir el nombre que más le guste', 'Cambiar las respuestas del final solamente'], 'Volver al principio y responder cada paso en orden', 'Cada paso descarta opciones.', 'error')],
]

# ===================== MISIÓN 6 · Ecorregiones (textos que sirven para cualquier país: la misión es VARIANTE) =====================
L6 = {
 '1': {'temas': [
  T('Qué es una ecorregión',
    m('esquema', items=[
      {'nombre': 'Cómo se reconoce', 'raiz': 'Una ecorregión', 'ramas': [
        ['Clima', ['lluvias', 'temperaturas'], 'Se mira <b>cuánto llueve y qué temperatura hace</b>.'],
        ['Relieve', ['llanuras', 'montañas'], 'Se mira la <b>forma del terreno</b>.'],
        ['Seres vivos', ['plantas', 'animales'], 'Se reconoce la <b>vida característica</b>.']], 'cierre': 'Las tres miradas se combinan para distinguir una ecorregión de otra.'}]),
    m('marcar_x', consigna='Tocá los datos que sirven para describir una ecorregión.', items=[
      {'cons': 'Revisá cada dato.', 'texto': '[[cuánto llueve|1]] [[el nombre de una calle|0]] [[la forma del terreno|1]] [[las plantas que crecen|1]] [[el precio de una casa|0]]'},
      {'cons': 'Revisá esta otra lista.', 'texto': '[[las temperaturas|1]] [[el horario de un comercio|0]] [[los animales del lugar|1]] [[la marca de un auto|0]] [[el tipo de suelo|1]]'}]),
    ('Región natural', 'Es una porción extensa del territorio que se distingue de otras por sus condiciones ambientales y por la vida que sostiene.'),
    'Sus bordes no suelen ser líneas exactas como las de un mapa político. Entre una y otra hay franjas de transición donde se mezclan especies de las dos. Además, una misma ecorregión puede continuar en varios países, porque la naturaleza no se detiene en las fronteras.',
    ['Hay zonas de transición.', 'No respeta fronteras políticas.']),
  T('Qué cambia el clima',
    m('grafico', items=[
      {'nombre': 'Temperatura y altura', 'x': 'altura (km)', 'y': 'temperatura (°C)', 'series': [{'n': 'ladera de una montaña', 'pts': [[0, 24], [1, 18], [2, 12], [3, 6], [4, 1]]}], 'marcas': [], 'cierre': 'Al subir por la montaña, la temperatura baja.'}]),
    m('grafico_x', items=[
      {'nombre': 'Temperatura y altura', 'x': 'altura (km)', 'y': 'temperatura (°C)', 'series': [{'n': 'otra ladera', 'pts': [[0, 30], [1, 24], [2, 17], [3, 11], [4, 4]]}], 'marcas': [], 'cierre': 'A mayor altura, menor temperatura.'}]),
    ('Factores del clima', 'Son las condiciones del planeta y del lugar que explican por qué cada zona tiene sus temperaturas y sus lluvias.'),
    'La distancia al ecuador cambia la forma en que llegan los rayos del Sol. La altura enfría el aire a medida que ascendemos. El océano se calienta y se enfría lentamente, así que las costas tienen cambios más suaves que el interior de un continente. Los vientos, además, pueden llevar humedad desde un lugar hasta otro muy alejado.',
    ['Latitud, altura, mar y vientos.', 'Lejos del mar hay cambios más bruscos.']),
  T('Del clima a la vida',
    m('transformar', rotulo='Cadena de causas', items=[
      {'nombre': 'Una zona muy lluviosa y cálida', 'antes': 'Llueve mucho y hace calor durante todo el año.', 'pasos': [
        {'v': 'Hay {{mucha agua disponible}} para las plantas.', 'txt': 'El suelo se mantiene húmedo.'},
        {'v': 'Crecen {{muchos árboles}} que compiten por la luz.', 'txt': 'Algunos llegan muy alto.'},
        {'v': 'Aparecen {{muchos refugios y alimentos}} para los animales.', 'txt': 'Cada piso de la vegetación ofrece lugares distintos.'}], 'cierre': 'El ambiente resultante es una selva, con enorme diversidad.'}]),
    m('unir_x', consigna='Uní cada condición con el ambiente que favorece.', items=[
      {'pares': [['Mucha lluvia y calor todo el año', 'selva'], ['Muy pocas lluvias', 'desierto o arbustal'], ['Lluvias moderadas en una llanura templada', 'pastizal'], ['Frío y viento constante', 'estepa fría']]}]),
    ('Diversidad de ambientes', 'Es la variedad de paisajes y comunidades de seres vivos que se encuentran dentro de un mismo territorio.'),
    'Un país que se extiende mucho de norte a sur atraviesa zonas con distinta cantidad de energía solar. Si además tiene cordilleras, llanuras y costas, se multiplican las combinaciones posibles. Por eso en un territorio grande pueden convivir paisajes muy diferentes entre sí.',
    ['Extensión y relieve variados.', 'Más combinaciones, más ambientes.'])],
  'recuerda': [
    R('Ecorregión', 'Es una zona amplia con clima, relieve y seres vivos que la distinguen.', 'una selva'),
    R('Latitud', 'Es la distancia que separa a un lugar de la línea del ecuador.', 'más lejos, más frío'),
    R('Altitud', 'Es la altura de un lugar medida a partir del nivel del mar.', 'cumbres frías'),
    R('Relieve', 'Es el conjunto de formas que tiene la superficie de un terreno.', 'montañas y llanuras')]},
 '2': {'temas': [
  T('El pastizal',
    m('capas', items=[
      {'nombre': 'Leer un paisaje', 'texto': 'En una {{llanura extensa|relieve|El terreno es <b>casi plano</b>.}} de {{clima templado|clima|Las temperaturas son <b>intermedias</b>.}} crecen sobre todo {{pastos|vegetación|Hay <b>pocos árboles</b> naturales.}} sobre un {{suelo muy fértil|suelo|Por eso se usa mucho para <b>cultivar</b>.}}.', 'cierre': 'Relieve, clima, vegetación y suelo describen el pastizal.'}]),
    m('completar_x', consigna='Completá sobre el pastizal.', items=[
      {'texto': 'En el pastizal predominan los [[pastos/árboles altos/cactus]] y el terreno suele ser [[llano/muy montañoso]].'},
      {'texto': 'Su suelo es [[muy fértil/pobre y congelado]], por eso gran parte se usa para [[agricultura y ganadería/pesca]].'}]),
    ('Pastizal', 'Es un ambiente donde predominan las plantas herbáceas, en general sobre llanuras con lluvias moderadas y suelos aprovechables.'),
    'Muchos de sus animales corren rápido o cavan cuevas, porque casi no hay árboles donde esconderse. Cuando una parte grande del pastizal se transforma en campos sembrados, esas especies encuentran menos lugares para alimentarse y criar.',
    ['Pocos árboles naturales.', 'Muy transformado por las personas.']),
  T('El monte seco',
    m('marcar', rotulo='Adaptación', items=[
      {'nombre': 'Un arbusto del monte', 'texto': '{{Tiene hojas muy pequeñas.|<b>Ahorra agua</b>: pierde menos por las hojas.}} {{Sus raíces llegan lejos en el suelo.|<b>Consigue agua</b> que otras plantas no alcanzan.}} {{Muchos reptiles descansan a su sombra.|<b>Refugio</b>: evitan el calor más fuerte.}}', 'cierre': 'En un ambiente seco, cuidar el agua es fundamental.'}]),
    m('elegir_x', consigna='Elegí la explicación para cada rasgo del monte seco.', items=[
      {'cons': 'Muchas plantas tienen hojas diminutas o espinas.', 'ops': ['Así pierden menos agua', 'Así atraen más lluvia', 'Así soportan estar bajo el mar'], 'ayuda': 'El agua escasea.'},
      {'cons': 'Muchos animales salen al atardecer o de noche.', 'ops': ['Evitan las horas de más calor', 'De noche llueve siempre', 'Necesitan luz para respirar'], 'ayuda': 'Pensá en la temperatura del día.'}]),
    ('Monte seco', 'Es un ambiente de clima árido o semiárido donde se destacan arbustos y árboles preparados para soportar poca agua.'),
    'Puede parecer un lugar con poca vida, pero alberga gran cantidad de especies. El algarrobo y el quebracho son árboles conocidos de algunos montes, y entre sus animales hay reptiles, aves y mamíferos como el guanaco y el puma.',
    ['Poca agua disponible.', 'Mucha vida adaptada.']),
  T('La selva',
    m('oracion', items=[
      {'nombre': 'Los pisos de la selva', 'partes': [['Las copas de los árboles altos reciben la luz.', 'Arriba', 'Allí llega <b>casi toda la luz</b>.'], ['Las lianas y las epífitas se apoyan en troncos y ramas.', 'En el medio', 'Así se <b>acercan a la luz</b>.'], ['El suelo es sombrío y húmedo.', 'Abajo', 'Hongos y bacterias <b>descomponen rápido</b> los restos.']], 'cierre': 'Cada piso ofrece condiciones distintas para vivir.'}]),
    m('clasificar_x', consigna='¿El dato corresponde a la selva o al monte seco?', cajas=['Selva', 'Monte seco'], cuantos=6, items=[
      ['Llueve muchísimo', 0], ['Hay lianas y epífitas', 0], ['El suelo bajo los árboles es sombrío y húmedo', 0], ['El agua escasea', 1], ['Abundan arbustos de hojas pequeñas', 1], ['Las plantas ahorran agua', 1]]),
    ('Selva', 'Es un ambiente con lluvias abundantes y calor, donde la vegetación forma varios pisos y la diversidad es muy grande.'),
    'Las epífitas, como muchas orquídeas, crecen apoyadas sobre otras plantas sin sacarles el alimento. La competencia por la luz explica la forma de esa vegetación. Muchos animales pasan casi toda su vida en las copas, entre ellos tucanes y distintos monos.',
    ['Varios pisos de vegetación.', 'Diversidad muy alta.'])],
  'recuerda': [
    R('Vegetación', 'Es el conjunto de plantas que crece de manera característica en un lugar.', 'pastos o árboles'),
    R('Árido', 'Se dice del clima en el que las lluvias son muy escasas durante el año.', 'poca agua'),
    R('Epífita', 'Es una planta que crece apoyada sobre otra sin quitarle su alimento.', 'una orquídea'),
    R('Suelo fértil', 'Es el que tiene las condiciones y los nutrientes para que las plantas crezcan bien.', 'en el pastizal')]},
 '3': {'temas': [
  T('La montaña cambia con la altura',
    m('transformar', rotulo='Ascenso', items=[
      {'nombre': 'Subir una cordillera', 'antes': 'Empezamos a caminar desde la base de una montaña.', 'pasos': [
        {'v': 'Al subir, la temperatura {{baja}}.', 'txt': 'El aire se vuelve más frío.'},
        {'v': 'Más arriba hay {{menos oxígeno disponible}} en cada respiración.', 'txt': 'Cuesta más hacer esfuerzo.'},
        {'v': 'En las zonas muy altas quedan {{plantas bajas y resistentes}}.', 'txt': 'Los árboles ya no logran crecer.'}], 'cierre': 'La altura cambia las condiciones y con ellas la vida.'}]),
    m('ordenar_x', consigna='Ordená lo que se encuentra al subir una montaña, de abajo hacia arriba.', items=[
      {'lista': ['Base templada con árboles', 'Ladera más fresca con árboles resistentes', 'Zona alta con pastos duros', 'Cumbre con hielo o nieve']}]),
    ('Ambiente de montaña', 'Es el que se desarrolla en terrenos elevados, donde las condiciones y los seres vivos varían según la altura.'),
    'En las alturas andinas viven camélidos como la vicuña y la llama, y grandes aves como el cóndor. Los camélidos tienen una sangre capaz de captar el oxígeno con mucha eficacia, y un pelaje abrigado los protege de las noches heladas.',
    ['A más altura, más frío.', 'Animales adaptados a poco oxígeno.']),
  T('Estepa y bosque frío',
    m('esquema', items=[
      {'nombre': 'Dos ambientes del frío', 'cols': ['¿Qué miramos?', 'Estepa fría', 'Bosque frío de cordillera'], 'filas': [['Lluvias y nieve', 'escasas', 'abundantes'], ['Plantas', 'arbustos y pastos bajos', 'árboles como la lenga'], ['Viento', 'fuerte y constante', 'los árboles lo frenan']], 'inicio': 'Los dos son fríos; veamos en qué <b>se diferencian</b>.', 'cierre': 'La cantidad de agua explica buena parte de la diferencia.'}]),
    m('clasificar_x', consigna='¿Estepa fría o bosque frío?', cajas=['Estepa fría', 'Bosque frío'], cuantos=6, items=[
      ['Arbustos bajos y muy separados', 0], ['Precipitaciones escasas', 0], ['El viento barre el terreno abierto', 0], ['Árboles altos como lengas y cipreses', 1], ['Más lluvia y nieve', 1], ['Sombra debajo de las copas', 1]]),
    ('Estepa', 'Es un ambiente abierto con poca agua disponible, en el que crecen principalmente arbustos bajos y matas de pasto.'),
    'En la estepa fría las plantas suelen tener forma redondeada y crecer cerca del suelo, lo que reduce el efecto de las ráfagas. El guanaco y el choique, un ave corredora, se desplazan largas distancias por ese paisaje en busca de comida.',
    ['Forma baja contra el viento.', 'Animales que recorren distancias.']),
  T('El mar frío',
    m('capas', items=[
      {'nombre': 'Quién come a quién en el mar', 'texto': 'Las {{algas microscópicas|comienzo|Forman parte del plancton y <b>hacen fotosíntesis</b>.}} alimentan a {{animales diminutos|segundo paso|También <b>flotan</b> en el agua.}}, que sirven de comida a {{peces pequeños|tercer paso|Se mueven en <b>cardúmenes</b>.}}, cazados por {{pingüinos y lobos marinos|depredadores|Son <b>cazadores</b> del mar.}}.', 'cierre': 'Si disminuye el comienzo de la cadena, se afectan todos los demás.'}]),
    m('unir_x', consigna='Uní cada adaptación con el problema que ayuda a resolver.', items=[
      {'pares': [['Capa gruesa de grasa', 'conservar el calor en agua fría'], ['Cuerpo alargado y liso', 'avanzar con poco esfuerzo en el agua'], ['Sangre que capta mucho oxígeno', 'vivir a gran altura'], ['Planta baja y redondeada', 'resistir el viento']]}]),
    ('Adaptación', 'Es una característica heredada que ayuda a los seres de una especie a sobrevivir y reproducirse en su ambiente.'),
    'Las adaptaciones no aparecen porque un individuo las desee: se establecen a lo largo de muchas generaciones. En los mares fríos, ricos en plancton, viven ballenas, lobos marinos, pingüinos y muchos peces. La grasa abriga y además funciona como reserva de energía.',
    ['Se establecen en generaciones.', 'El plancton sostiene al mar.'])],
  'recuerda': [
    R('Montaña', 'Es un terreno elevado donde el clima y la vida cambian al subir.', 'una cordillera'),
    R('Estepa', 'Es un paisaje abierto y seco con arbustos bajos y matas de pasto.', 'con mucho viento'),
    R('Plancton', 'Es el conjunto de seres que flotan en el agua y alimentan a muchos otros.', 'base de la cadena'),
    R('Adaptación', 'Es un rasgo heredado que favorece la supervivencia en un ambiente determinado.', 'grasa de las ballenas')]},
 '4': {'temas': [
  T('Las amenazas',
    m('marcar', rotulo='Noticia', items=[
      {'nombre': 'Cambios en un valle', 'texto': '{{Talaron una parte grande del bosque para sembrar.|Es <b>desmonte</b>: se pierde hábitat.}} {{Soltaron peces traídos de otro continente.|Pueden volverse una <b>especie invasora</b>.}} {{Los desagües llegan sin tratar al río.|Es <b>contaminación</b> del agua.}} {{Un fuego mal apagado quemó una ladera.|Los <b>incendios</b> destruyen vegetación y refugios.}}', 'cierre': 'Varias amenazas pueden actuar a la vez sobre un mismo ambiente.'}]),
    m('unir_x', consigna='Uní cada situación con la amenaza que representa.', items=[
      {'pares': [['Sacar peces más rápido de lo que se reponen', 'sobrepesca'], ['Talar árboles para usar el terreno', 'desmonte'], ['Tirar químicos a un arroyo', 'contaminación'], ['Una especie traída desplaza a las del lugar', 'especie invasora']]}]),
    ('Amenaza ambiental', 'Es una acción o un proceso que puede dañar un ambiente y poner en peligro a los seres que viven allí.'),
    'Muchas surgen de actividades humanas que satisfacen necesidades reales, como producir comida o materiales. El problema aparece cuando se hacen sin planificación ni control, a un ritmo que la naturaleza no puede compensar. Reconocer la causa permite pensar soluciones adecuadas.',
    ['Pueden actuar juntas.', 'Conocer la causa orienta la solución.']),
  T('Perder el hábitat',
    m('transformar', rotulo='Consecuencias', items=[
      {'nombre': 'Un bosque partido en pedazos', 'antes': 'Un bosque continuo queda dividido en parches pequeños por los campos y las rutas.', 'pasos': [
        {'v': 'Cada parche ofrece {{menos alimento y refugio}}.', 'txt': 'Caben menos individuos.'},
        {'v': 'Los animales quedan {{aislados}} unos de otros.', 'txt': 'Les cuesta encontrar pareja.'},
        {'v': 'Con el tiempo, la población puede {{disminuir mucho}}.', 'txt': 'Los grandes mamíferos son muy sensibles.'}], 'cierre': 'Por eso importan los corredores que conectan los parches.'}]),
    m('elegir_x', consigna='Elegí la mejor explicación.', items=[
      {'cons': 'Un gran felino que necesita recorrer mucho territorio vive ahora en un parche pequeño de selva.', 'ops': ['Le puede faltar comida y le cuesta encontrar pareja', 'Va a necesitar menos comida porque el lugar es chico', 'Se va a convertir en un animal de estepa'], 'ayuda': 'Pensá qué necesita.'},
      {'cons': 'Se deja una franja de bosque que une dos parches.', 'ops': ['Los animales pueden pasar de un parche a otro', 'La franja hace llover más en el mar', 'Los árboles dejan de crecer'], 'ayuda': 'La franja conecta.'}]),
    ('Hábitat', 'Es el lugar que ofrece a una especie lo que necesita para alimentarse, refugiarse, crecer y tener crías.'),
    'Algunos animales conocidos que están en peligro son el yaguareté y el huemul. No alcanza con proteger a un individuo aislado: si desaparece el lugar donde vive su población, el riesgo continúa. Cuidar el ambiente completo ayuda al mismo tiempo a muchísimas otras especies.',
    ['Sin hábitat no hay población.', 'Cuidarlo protege a muchas especies.']),
  T('Proteger y actuar',
    m('esquema', items=[
      {'nombre': 'Quién puede hacer qué', 'raiz': 'Cuidar una ecorregión', 'ramas': [
        ['Gobiernos', ['leyes', 'control', 'áreas protegidas'], 'Fijan <b>reglas</b> y verifican que se cumplan.'],
        ['Comunidades', ['proyectos locales'], 'Conocen de cerca su <b>territorio</b>.'],
        ['Escuelas', ['educación ambiental'], 'Enseñan a <b>comprender y participar</b>.'],
        ['Cada persona', ['consumo responsable', 'no dejar residuos'], 'Sus <b>hábitos</b> también suman.']], 'cierre': 'Las medidas funcionan mejor cuando se complementan.'}]),
    m('clasificar_x', consigna='¿La acción protege el ambiente o lo daña?', cajas=['Lo protege', 'Lo daña'], cuantos=6, items=[
      ['Apagar por completo un fogón permitido', 0], ['Volver con los residuos propios', 0], ['Respetar los senderos de una reserva', 0], ['Soltar una mascota exótica en el campo', 1], ['Llevarse plantas de un área protegida', 1], ['Dejar brasas encendidas', 1]]),
    ('Área protegida', 'Es un territorio con reglas especiales para conservar sus ambientes y especies, como un parque nacional o una reserva.'),
    'Las normas indican qué actividades se permiten en cada sector. En muchos casos se puede visitar por senderos marcados, y también se realizan investigaciones científicas. Declarar el área es solo un paso, porque además hacen falta guardaparques, recursos y la participación de la gente.',
    ['Tiene reglas propias.', 'Necesita control y participación.'])],
  'recuerda': [
    R('Desmonte', 'Es la eliminación de la vegetación de un bosque o monte para otro uso.', 'talar para sembrar'),
    R('Especie invasora', 'Es la que llega de otro lugar, se expande y perjudica a las nativas.', 'compite por alimento'),
    R('En peligro', 'Se dice de una especie con riesgo muy alto de desaparecer en poco tiempo.', 'el huemul'),
    R('Parque nacional', 'Es un área protegida donde se conservan ambientes y especies con reglas especiales.', 'visitas controladas')]},
}

A6 = {
 '1': [
  MC('Dos lugares están a la misma latitud, pero uno está a 100 m de altura y el otro a 3.500 m. ¿Cuál será más frío?', ['El que está a 3.500 m', 'El que está a 100 m', 'Los dos tendrán siempre igual temperatura'], 'El que está a 3.500 m', 'La altura enfría.', 'aplicar'),
  UNI('Uní cada situación con el factor del clima que actúa.', [('Un pueblo lejos del ecuador es frío', 'latitud'), ('La cima de un cerro es helada', 'altitud'), ('Una ciudad costera tiene cambios suaves', 'cercanía al mar'), ('Llega aire húmedo desde el océano', 'vientos')], 'Pensá qué produce el efecto.'),
  CLA('¿Cada dato habla del clima o del relieve de una zona?', ['Clima', 'Relieve'], [('Llueve poco en todo el año', 'Clima'), ('Hay una cordillera alta', 'Relieve'), ('Los inviernos son muy fríos', 'Clima'), ('El terreno es una llanura', 'Relieve')], 'Relieve es la forma del terreno.', 'analizar'),
  KW('Un territorio muy largo de norte a sur y con montañas tiene paisajes muy distintos. Explicá por qué.', 'Nombrá qué cambia y qué produce.', [['clima', 'temperatura', 'lluvia'], ['altura', 'relieve', 'montaña', 'montana', 'latitud']], 2, 'La latitud y el relieve cambian el clima.', 'analizar')],
 '2': [
  CLA('Ubicá cada paisaje según su ambiente.', ['Pastizal', 'Monte seco', 'Selva'], [('Llanura templada cubierta de hierbas', 'Pastizal'), ('Arbustos espinosos donde casi no llueve', 'Monte seco'), ('Árboles enormes con lianas y lluvias constantes', 'Selva')], 'Mirá lluvias y plantas.'),
  MS('Una planta vive donde casi no llueve. Elegí las DOS características que le convienen.', ['Hojas pequeñas', 'Raíces profundas', 'Hojas enormes y muy finas', 'Raíces que solo viven en agua'], ['Hojas pequeñas', 'Raíces profundas'], 'Ahorrar y conseguir agua.', 'analizar'),
  MC('Lucas afirma que las epífitas son parásitas porque crecen sobre un árbol. ¿Cuál es el error?', ['Usan el árbol como apoyo, sin quitarle el alimento', 'Las epífitas crecen solamente bajo la tierra', 'Los árboles de la selva no pueden sostener plantas'], 'Usan el árbol como apoyo, sin quitarle el alimento', 'Apoyarse no es parasitar.', 'error'),
  FB('Un campo llano, de clima templado y suelo muy fértil, donde crecen sobre todo hierbas, es un ___.', [['pastizal']], 'Predominan los pastos.', 'aplicar')],
 '3': [
  ORD('Un grupo sube una montaña. Ordená lo que va encontrando.', ['Bosque en la parte baja', 'Arbustos más pequeños', 'Pastos duros muy arriba', 'Nieve en la cima'], 'La altura limita la vegetación.'),
  UNI('Uní cada ser vivo con el ambiente en el que se lo encuentra.', [('Vicuña', 'altura andina'), ('Choique', 'estepa fría'), ('Lenga', 'bosque frío de cordillera'), ('Pingüino', 'mar y costa fríos')], 'Pensá en las condiciones de cada lugar.', 'aplicar'),
  KW('Un lobo marino pasa horas en agua helada sin enfriarse demasiado. ¿Qué lo ayuda? Explicá.', 'Nombrá la adaptación y para qué sirve.', [['grasa'], ['calor', 'abriga', 'frío', 'frio', 'aisla', 'aísla']], 2, 'La grasa lo abriga.', 'analizar'),
  MS('Disminuye mucho el plancton de un mar. Elegí las DOS consecuencias esperables.', ['Algunos peces pequeños tienen menos alimento', 'Los pingüinos pueden conseguir menos presas', 'Los cazadores del mar tienen más comida', 'No cambia nada porque es diminuto'], ['Algunos peces pequeños tienen menos alimento', 'Los pingüinos pueden conseguir menos presas'], 'Es la base de la cadena.', 'analizar')],
 '4': [
  CLA('Clasificá cada caso según la amenaza principal.', ['Desmonte', 'Contaminación', 'Sobrepesca'], [('Se tala un monte para sembrar', 'Desmonte'), ('Un desagüe sin tratar llega a una laguna', 'Contaminación'), ('Se capturan tantos peces que no alcanzan a reponerse', 'Sobrepesca')], 'Buscá la causa.'),
  MC('Un pueblo quiere unir dos parches de bosque separados por campos. ¿Qué medida ayuda más?', ['Dejar un corredor de vegetación que los conecte', 'Levantar un muro alrededor de cada parche', 'Plantar especies invasoras entre los dos'], 'Dejar un corredor de vegetación que los conecte', 'Los animales necesitan moverse.', 'aplicar'),
  LIN('En un folleto de una reserva hay dos consejos equivocados. Tocalos.', ['Caminá por los senderos marcados.', 'Llevate una planta de recuerdo.', 'Volvé con tus residuos.', 'Dejá las brasas encendidas al irte.'], [1, 3], 'Cuidar es no sacar ni arriesgar.'),
  KW('Si se protege a un huemul, pero se destruye el bosque donde vive, ¿alcanza? Explicá.', 'Respondé y hablá de lo que necesita la especie.', [['no'], ['habitat', 'hábitat', 'bosque', 'lugar', 'ambiente', 'alimento', 'refugio']], 2, 'No: necesita su hábitat.', 'analizar')],
 '5': [
  ODD('Tres opciones son factores del clima y una no. ¿Cuál es el intruso?', ['El desmonte', 'La latitud', 'La altitud', 'La cercanía al mar'], 'El desmonte', 'Es una amenaza.', 'analizar'),
  UNI('Repaso: uní cada pista con su concepto.', [('Zona con clima, relieve y vida propios', 'ecorregión'), ('Rasgo heredado que ayuda a sobrevivir', 'adaptación'), ('Lugar que da alimento y refugio', 'hábitat'), ('Territorio con reglas para conservar', 'área protegida')], 'Son temas de toda la misión.'),
  CLA('¿Cada ambiente recibe mucha o poca lluvia?', ['Mucha lluvia', 'Poca lluvia'], [('Selva', 'Mucha lluvia'), ('Desierto', 'Poca lluvia'), ('Bosque tropical húmedo', 'Mucha lluvia'), ('Estepa', 'Poca lluvia')], 'Relacioná ambiente y agua.', 'aplicar'),
  TF('Si un ambiente tiene pocas plantas altas, eso demuestra que allí no hay adaptaciones.', 'Falso', 'La vida está adaptada.', 'analizar')],
}

E6 = [
 [1, MC('Una zona se reconoce por su clima, su relieve y sus plantas y animales. ¿Qué nombre recibe?', ['Ecorregión', 'Especie', 'Órgano'], 'Ecorregión', 'Combina ambiente y vida.')],
 [1, UNI('Uní cada factor con su efecto.', [('Mayor altura', 'más frío'), ('Cercanía al mar', 'cambios de temperatura suaves'), ('Menor distancia al ecuador', 'en general, más calor')], 'Son factores del clima.')],
 [1, TF('Un país con montañas, llanuras y costas puede reunir ambientes muy diferentes.', 'Verdadero', 'El relieve cambia las condiciones.', 'analizar')],
 [2, MC('Hay árboles altísimos, lianas, mucho calor y lluvias abundantes. ¿Qué ambiente es?', ['Selva', 'Estepa', 'Pastizal'], 'Selva', 'Mucha agua y varios pisos.')],
 [2, CLA('Clasificá cada dato.', ['Pastizal', 'Monte seco'], [('Suelo muy fértil cubierto de hierbas', 'Pastizal'), ('Arbustos de hojas diminutas', 'Monte seco'), ('Llanura templada', 'Pastizal'), ('El agua es muy escasa', 'Monte seco')], 'Compará lluvias y plantas.', 'analizar')],
 [2, FB('En un clima con lluvias muy escasas, llamado clima ___, las plantas deben ahorrar agua.', [['árido', 'arido', 'seco']], 'Poca lluvia.')],
 [3, MC('¿Qué adaptación ayuda a un animal a conservar el calor en un mar frío?', ['Una gruesa capa de grasa', 'Hojas pequeñas', 'Raíces profundas'], 'Una gruesa capa de grasa', 'Funciona como abrigo.')],
 [3, ORD('Ordená esta cadena del mar desde donde empieza.', ['Algas microscópicas', 'Animales diminutos', 'Peces pequeños', 'Pingüinos'], 'Cada uno se alimenta del anterior.')],
 [3, KW('En una estepa con viento constante crecen arbustos bajos y redondeados. ¿Qué ventaja les da esa forma?', 'Relacioná la forma con el viento.', [['viento'], ['resist', 'menos', 'protege', 'aguant', 'soport']], 2, 'Resisten mejor el viento.', 'analizar')],
 [4, MS('Elegí las DOS amenazas para los ambientes naturales.', ['Los incendios', 'Las especies invasoras', 'Un corredor de vegetación', 'La educación ambiental'], ['Los incendios', 'Las especies invasoras'], 'Dañan el hábitat o la vida nativa.')],
 [4, MC('¿Para qué se crea un parque nacional?', ['Para conservar ambientes y especies con reglas especiales', 'Para permitir cualquier actividad sin control', 'Para reemplazar los bosques por cultivos'], 'Para conservar ambientes y especies con reglas especiales', 'Es un área protegida.')],
 [4, FB('Cuando se corta la vegetación de un monte para usar el terreno en otra cosa, hay ___.', [['desmonte', 'deforestación', 'deforestacion']], 'Se pierde hábitat.')],
 [4, UNI('Uní quién actúa con su aporte.', [('Gobierno', 'dicta leyes y controla'), ('Escuela', 'ofrece educación ambiental'), ('Visitante', 'no deja residuos')], 'Todos suman.')],
]

CARP = {
 5: {
  '1': [('Dos investigadores comparan el ADN de tres aves para agruparlas. ¿Qué tipo de parentesco quieren averiguar?', ['evolutivo', 'parentesco evolutivo', 'el evolutivo'], 'El parentesco evolutivo.', 'aplicar'),
        ('Un lince y un gato comparten la familia Felidae. ¿Qué categoría está justo por encima de la familia?', ['orden', 'el orden'], 'El orden.', 'aplicar'),
        ('Una bióloga quiere nombrar el grupo más específico, el de animales que dejan descendencia fértil. ¿Qué categoría es?', ['especie', 'la especie'], 'La especie.', 'aplicar'),
        ('Un compañero ordenó así de amplio a específico: género, familia, especie. ¿Cuál de las tres tenía que ir primera?', ['familia', 'la familia'], 'La familia.', 'error')],
  '2': [('En una muestra de yogur hay seres de una sola célula sin núcleo. ¿A qué reino pertenecen?', ['monera', 'reino monera', 'moneras'], 'Monera.', 'aplicar'),
        ('El moho que aparece en un pan viejo absorbe su alimento y tiene quitina. ¿De qué reino es?', ['fungi', 'hongos', 'reino fungi', 'de los hongos'], 'Fungi.', 'aplicar'),
        ('Una ameba de un charco tiene una sola célula con núcleo y cambia de forma. ¿En qué reino se la ubica?', ['protista', 'protistas', 'reino protista'], 'Protista.', 'aplicar'),
        ('Un compañero puso un musgo en el reino Fungi, pero el musgo hace fotosíntesis. ¿Cuál es su reino correcto?', ['plantae', 'plantas', 'vegetal', 'reino plantae'], 'Plantae.', 'error')],
  '3': [('En el nombre científico Equus caballus, que nombra al caballo, ¿qué palabra indica el género?', ['equus'], 'Equus.', 'analizar'),
        ('Una alumna debe anotar el nombre de la abeja y escribió «apis mellifera». ¿Cómo debe escribir la primera palabra?', ['apis', 'con mayúscula', 'con mayuscula'], 'Apis, con mayúscula.', 'error'),
        ('El lobo se llama Canis lupus y el coyote Canis latrans. ¿Qué categoría comparten, según sus nombres?', ['genero', 'género', 'el género', 'el genero'], 'El género.', 'analizar'),
        ('Un naturalista del siglo XVIII difundió los nombres de dos palabras que usamos hoy. ¿Quién fue?', ['linneo', 'carlos linneo', 'carl linneo'], 'Linneo.', 'aplicar')],
  '4': [('Clave: ¿tiene plumas? Sí: ave. No: pez. Observás un animal con plumas que no vuela. ¿Qué grupo indica la clave?', ['ave', 'aves', 'un ave'], 'Ave.', 'aplicar'),
        ('Una clave pregunta si el animal tiene seis patas y, si es así, dice insecto. ¿Qué grupo asignás a una hormiga?', ['insecto', 'insectos', 'un insecto'], 'Insecto.', 'aplicar'),
        ('Armás una clave con un caracol y un grillo. ¿Qué parte del cuerpo del caracol, que el grillo no tiene, podés preguntar?', ['concha', 'la concha', 'caparazon', 'caparazón'], 'La concha.', 'aplicar'),
        ('Un compañero armó una clave con la pregunta «¿es lindo?». Una buena pregunta debe basarse en un rasgo que se pueda ___.', ['observar', 'ver', 'contar', 'observar o contar'], 'Observar.', 'error')]},
 6: {
  '1': [('Dos pueblos tienen la misma latitud, pero uno está mucho más alto que el otro. ¿Qué factor explica que sea más frío?', ['altitud', 'altura', 'la altitud', 'la altura'], 'La altitud.', 'analizar'),
        ('Una ciudad junto a la costa tiene veranos e inviernos suaves. ¿Qué gran masa de agua modera sus temperaturas?', ['mar', 'el mar', 'oceano', 'océano', 'el océano', 'el oceano'], 'El mar.', 'aplicar'),
        ('Una región se distingue por su clima, su relieve y los seres vivos que la habitan. ¿Cómo se la llama?', ['ecorregion', 'ecorregión', 'una ecorregión', 'una ecorregion'], 'Ecorregión.', 'aplicar'),
        ('Un compañero afirma que las montañas no cambian el clima. ¿Qué pasa con la temperatura al subir: sube o baja?', ['baja', 'disminuye'], 'Baja.', 'error')],
  '2': [('En una llanura templada de suelos fértiles casi todo lo que crece son hierbas. ¿Qué ambiente es?', ['pastizal', 'el pastizal', 'un pastizal'], 'Pastizal.', 'aplicar'),
        ('En un lugar llueve muchísimo, hace calor y las lianas trepan por árboles enormes. ¿Qué ambiente es?', ['selva', 'la selva', 'una selva'], 'Selva.', 'aplicar'),
        ('Un arbusto de una zona con pocas lluvias tiene hojas diminutas. ¿Qué recurso ahorra gracias a ellas?', ['agua', 'el agua'], 'Agua.', 'analizar'),
        ('Un compañero escribió que una orquídea de la selva, apoyada en un tronco, es de tipo parásito. ¿Cómo se llama en realidad ese tipo de planta?', ['epifita', 'epífita', 'una epífita', 'una epifita'], 'Epífita.', 'error')],
  '3': [('Un guanaco recorre un paisaje frío, abierto, seco y con arbustos bajos. ¿Qué ambiente es?', ['estepa', 'la estepa', 'una estepa'], 'Estepa.', 'aplicar'),
        ('En el mar, muchos seres diminutos flotan y sirven de alimento a otros. ¿Cómo se llama ese conjunto?', ['plancton', 'el plancton'], 'Plancton.', 'aplicar'),
        ('Una ballena nada en aguas muy frías y no pierde demasiado calor. ¿Qué capa de su cuerpo la abriga?', ['grasa', 'la grasa', 'capa de grasa'], 'La grasa.', 'analizar'),
        ('Un compañero dice que en la cima de una montaña muy alta crecen árboles enormes. ¿Qué tipo de plantas bajas es más esperable encontrar: pastos o árboles?', ['pastos', 'los pastos', 'pastos duros'], 'Pastos.', 'error')],
  '4': [('Se talan muchas hectáreas de monte nativo para sembrar. ¿Cómo se llama esa amenaza?', ['desmonte', 'el desmonte', 'deforestacion', 'deforestación'], 'Desmonte.', 'aplicar'),
        ('Un animal traído de otro continente se expande y le quita comida a los del lugar. ¿Qué clase de especie es?', ['invasora', 'especie invasora', 'exotica invasora', 'exótica invasora'], 'Invasora.', 'aplicar'),
        ('Un yaguareté pierde la selva donde conseguía alimento y refugio. ¿Cómo se llama el lugar que perdió?', ['habitat', 'hábitat', 'su hábitat', 'su habitat'], 'Su hábitat.', 'aplicar'),
        ('Un compañero propone capturar en un año más peces de los que nacen en ese tiempo. ¿Qué amenaza estaría causando?', ['sobrepesca', 'la sobrepesca'], 'Sobrepesca.', 'error')]},
}

# ===================== MISIÓN 6 · versión ARGENTINA (la genérica de arriba queda como "neutro" para otros países) =====================
AR6 = {
 ('1', 0): T('Qué es una ecorregión',
    m('esquema', items=[
      {'nombre': 'La Pampa como ecorregión', 'raiz': 'La Pampa', 'ramas': [
        ['Clima', ['templado', 'lluvias moderadas'], 'Se mira <b>cuánto llueve y qué temperatura hace</b>.'],
        ['Relieve', ['llanura'], 'El terreno es <b>casi plano</b>.'],
        ['Seres vivos', ['pastos', 'ñandú', 'vizcacha'], 'Se reconoce la <b>vida característica</b>.']], 'cierre': 'Clima, relieve y seres vivos distinguen a la Pampa de otras ecorregiones.'}]),
    m('marcar_x', consigna='Tocá los datos que sirven para describir una ecorregión como la Puna o el Chaco.', items=[
      {'cons': 'Revisá cada dato.', 'texto': '[[cuánto llueve|1]] [[el nombre de una calle|0]] [[la forma del terreno|1]] [[las plantas que crecen|1]] [[el precio de una casa|0]]'},
      {'cons': 'Revisá esta otra lista.', 'texto': '[[las temperaturas|1]] [[el horario de un comercio|0]] [[los animales del lugar|1]] [[la marca de un auto|0]] [[el tipo de suelo|1]]'}]),
    ('Región natural', 'Es una porción extensa del territorio que se distingue de otras por sus condiciones ambientales y por la vida que sostiene.'),
    'En nuestro país se reconocen, entre otras, la Pampa, el Chaco seco, el Monte, las Yungas, la selva misionera, la Puna, la estepa patagónica y los bosques andino-patagónicos. Sus bordes no son líneas exactas, porque hay franjas de transición, y varias continúan en países vecinos.',
    ['Pampa, Chaco, Puna, Yungas y más.', 'No respetan fronteras políticas.']),
 ('1', 1): T('Qué cambia el clima',
    m('grafico', items=[
      {'nombre': 'Una ladera de los Andes (valores de ejemplo)', 'x': 'altura (km)', 'y': 'temperatura (°C)', 'series': [{'n': 'ladera andina de ejemplo', 'pts': [[0, 24], [1, 18], [2, 12], [3, 6], [4, 1]]}], 'marcas': [], 'cierre': 'Al subir por los Andes, la temperatura baja.'}]),
    m('grafico_x', items=[
      {'nombre': 'Otra ladera de los Andes (valores de ejemplo)', 'x': 'altura (km)', 'y': 'temperatura (°C)', 'series': [{'n': 'otra ladera andina', 'pts': [[0, 30], [1, 24], [2, 17], [3, 11], [4, 4]]}], 'marcas': [], 'cierre': 'A mayor altura, menor temperatura.'}]),
    ('Factores del clima', 'Son las condiciones del planeta y del lugar que explican por qué cada zona tiene sus temperaturas y sus lluvias.'),
    'El noreste, donde está Misiones, es cálido y lluvioso. Gran parte del oeste, como Cuyo, recibe muy poca agua. La región pampeana tiene clima templado, mientras que la Patagonia y las cumbres de los Andes son frías. Los explican la latitud, la altura, la distancia al mar y los vientos.',
    ['Noreste lluvioso y oeste seco.', 'Patagonia y cumbres frías.']),
 ('1', 2): T('Del clima a la vida',
    m('transformar', rotulo='Cadena de causas', items=[
      {'nombre': 'La selva misionera', 'antes': 'En Misiones llueve mucho durante todo el año y suele hacer calor.', 'pasos': [
        {'v': 'Hay {{mucha agua disponible}} para las plantas.', 'txt': 'El suelo se mantiene húmedo.'},
        {'v': 'Crecen {{muchos árboles}} que compiten por la luz.', 'txt': 'Algunos llegan muy alto.'},
        {'v': 'Aparecen {{muchos refugios y alimentos}} para los animales.', 'txt': 'Cada piso de la vegetación ofrece lugares distintos.'}], 'cierre': 'Por eso la selva misionera tiene una diversidad enorme.'}]),
    m('unir_x', consigna='Uní cada condición con la ecorregión donde se destaca.', items=[
      {'pares': [['Mucha lluvia y calor en el extremo noreste', 'Selva misionera'], ['Muy poca lluvia y arbustos como la jarilla', 'Monte'], ['Llanura templada cubierta de pastos', 'Pampa'], ['Frío y viento constante en el sur', 'Estepa patagónica']]}]),
    ('Diversidad de ambientes', 'Es la variedad de paisajes y comunidades de seres vivos que se encuentran dentro de un mismo territorio.'),
    'Nuestro territorio se extiende muchísimo de norte a sur y además reúne cordillera, llanuras, mesetas y una larga costa. Por eso en un mismo país conviven la selva de Misiones, la altura seca de la Puna y la estepa de la Patagonia, que casi no se parecen entre sí.',
    ['País muy largo.', 'Relieve muy variado.']),
 ('2', 0): T('El pastizal pampeano',
    m('capas', items=[
      {'nombre': 'Leer la Pampa', 'texto': 'La Pampa es una {{llanura extensa|relieve|El terreno es <b>casi plano</b>.}} de {{clima templado|clima|Las temperaturas son <b>intermedias</b>.}} donde crecían sobre todo {{pastos|vegetación|Había <b>pocos árboles</b> naturales.}} sobre un {{suelo muy fértil|suelo|Por eso se usa mucho para <b>cultivar</b>.}}.', 'cierre': 'Relieve, clima, vegetación y suelo describen el pastizal pampeano.'}]),
    m('completar_x', consigna='Completá sobre la Pampa.', items=[
      {'texto': 'En la Pampa predominaban naturalmente los [[pastos/árboles altos/cactus]] y el terreno es sobre todo [[llano/muy montañoso]].'},
      {'texto': 'El suelo pampeano es [[muy fértil/pobre y congelado]], por eso gran parte se usa para [[agricultura y ganadería/pesca]].'}]),
    ('Pastizal', 'Es un ambiente donde predominan las plantas herbáceas, en general sobre llanuras con lluvias moderadas y suelos aprovechables.'),
    'En la Pampa viven o vivieron animales como el ñandú, la vizcacha y el venado de las pampas. Como casi no había árboles, muchos corren rápido o cavan cuevas. Hoy gran parte del pastizal original se transformó en campos de cultivo y de ganado, y quedan pocos sectores naturales.',
    ['Ñandú, vizcacha y venado.', 'Ambiente muy transformado.']),
 ('2', 1): T('El Monte y el Chaco seco',
    m('marcar', rotulo='Adaptación', items=[
      {'nombre': 'La jarilla del Monte', 'texto': '{{Tiene hojas muy pequeñas.|<b>Ahorra agua</b>: pierde menos por las hojas.}} {{Sus raíces aprovechan el agua del suelo.|<b>Consigue agua</b> en un lugar donde llueve poco.}} {{Algunos reptiles descansan a su sombra.|<b>Refugio</b>: evitan el calor más fuerte.}}', 'cierre': 'En el Monte, cuidar el agua es fundamental.'}]),
    m('elegir_x', consigna='Elegí la explicación para cada rasgo del Monte y del Chaco seco.', items=[
      {'cons': 'Muchas plantas del Monte tienen hojas diminutas o espinas.', 'ops': ['Así pierden menos agua', 'Así atraen más lluvia', 'Así soportan estar bajo el mar'], 'ayuda': 'El agua escasea.'},
      {'cons': 'En el Chaco seco, muchos animales salen al atardecer o de noche.', 'ops': ['Evitan las horas de más calor', 'De noche llueve siempre', 'Necesitan luz para respirar'], 'ayuda': 'Pensá en la temperatura del día.'}]),
    ('Monte seco', 'Es un ambiente de clima árido o semiárido donde se destacan arbustos y árboles preparados para soportar poca agua.'),
    'El Monte ocupa buena parte del oeste, y en él abundan arbustos como la jarilla. En el Chaco seco, en el norte, crecen árboles conocidos como el quebracho y el algarrobo. Entre sus animales hay reptiles, muchas aves y mamíferos como el puma y distintas especies de armadillos.',
    ['Monte: jarillas.', 'Chaco: quebracho y algarrobo.']),
 ('2', 2): T('Las Yungas y la selva misionera',
    m('oracion', items=[
      {'nombre': 'Los pisos de la selva misionera', 'partes': [['Las copas de árboles como el palo rosa reciben la luz.', 'Arriba', 'Allí llega <b>casi toda la luz</b>.'], ['Las lianas y las orquídeas se apoyan en troncos y ramas.', 'En el medio', 'Así se <b>acercan a la luz</b>.'], ['El suelo es sombrío y húmedo.', 'Abajo', 'Hongos y bacterias <b>descomponen rápido</b> los restos.']], 'cierre': 'Cada piso ofrece condiciones distintas para vivir.'}]),
    m('clasificar_x', consigna='¿El dato corresponde a la selva misionera o al Monte?', cajas=['Selva misionera', 'Monte'], cuantos=6, items=[
      ['Llueve muchísimo', 0], ['Hay lianas y epífitas', 0], ['El suelo bajo los árboles es sombrío y húmedo', 0], ['El agua escasea', 1], ['Abundan las jarillas', 1], ['Las plantas ahorran agua', 1]]),
    ('Selva', 'Es un ambiente con lluvias abundantes y calor, donde la vegetación forma varios pisos y la diversidad es muy grande.'),
    'Tenemos dos grandes selvas: las Yungas, en las laderas húmedas del noroeste, y la selva misionera, en el noreste. En ellas hay orquídeas que crecen apoyadas en otras plantas sin quitarles alimento, y viven tucanes, monos y el yaguareté, el felino más grande de América.',
    ['Yungas: noroeste.', 'Selva misionera: noreste.']),
 ('3', 0): T('La Puna y los Andes',
    m('transformar', rotulo='Ascenso', items=[
      {'nombre': 'Subir hacia la Puna', 'antes': 'Subimos desde un valle del noroeste hacia las alturas de los Andes.', 'pasos': [
        {'v': 'Al subir, la temperatura {{baja}}.', 'txt': 'El aire se vuelve más frío.'},
        {'v': 'Más arriba hay {{menos oxígeno disponible}} en cada respiración.', 'txt': 'Cuesta más hacer esfuerzo.'},
        {'v': 'En la Puna predominan {{plantas bajas y resistentes}}.', 'txt': 'Soportan frío, sequedad y viento.'}], 'cierre': 'La altura cambia las condiciones y con ellas la vida.'}]),
    m('ordenar_x', consigna='Ordená lo que se encuentra al subir una ladera húmeda de los Andes del noroeste.', items=[
      {'lista': ['Selva de las Yungas en la parte baja', 'Bosques más bajos al seguir subiendo', 'Pastizales de altura', 'Cumbres frías casi sin vegetación']}]),
    ('Ambiente de montaña', 'Es el que se desarrolla en terrenos elevados, donde las condiciones y los seres vivos varían según la altura.'),
    'La Puna es una altiplanicie fría y muy seca del noroeste. Allí viven la vicuña y la llama, y en los Andes planea el cóndor. La vicuña tiene una sangre que capta el oxígeno con mucha eficacia y un pelaje fino que la protege de las noches heladas.',
    ['Puna: alta, fría y seca.', 'Vicuña, llama y cóndor.']),
 ('3', 1): T('La Patagonia: estepa y bosques',
    m('esquema', items=[
      {'nombre': 'Dos ambientes patagónicos', 'cols': ['¿Qué miramos?', 'Estepa patagónica', 'Bosques andino-patagónicos'], 'filas': [['Lluvias y nieve', 'escasas', 'abundantes'], ['Plantas', 'arbustos y pastos bajos', 'lengas y otros árboles'], ['Viento', 'fuerte y constante', 'los árboles lo frenan']], 'inicio': 'Los dos son fríos; veamos en qué <b>se diferencian</b>.', 'cierre': 'La cantidad de agua explica buena parte de la diferencia.'}]),
    m('clasificar_x', consigna='¿Estepa patagónica o bosques andino-patagónicos?', cajas=['Estepa', 'Bosques'], cuantos=6, items=[
      ['Arbustos bajos y muy separados', 0], ['Precipitaciones escasas', 0], ['El viento barre el terreno abierto', 0], ['Árboles altos como lengas y cipreses', 1], ['Más lluvia y nieve junto a la cordillera', 1], ['Sombra debajo de las copas', 1]]),
    ('Estepa', 'Es un ambiente abierto con poca agua disponible, en el que crecen principalmente arbustos bajos y matas de pasto.'),
    'La cordillera frena gran parte de la humedad que llega desde el océano Pacífico. Por eso junto a ella crecen bosques con lengas y cipreses, y hacia el este se extiende la estepa seca y ventosa, donde se desplazan el guanaco y el choique, un ave corredora.',
    ['Bosques junto a la cordillera.', 'Estepa hacia el este.']),
 ('3', 2): T('El mar Argentino',
    m('capas', items=[
      {'nombre': 'Quién come a quién frente a la Patagonia', 'texto': 'Las {{algas microscópicas|comienzo|Forman parte del plancton y <b>hacen fotosíntesis</b>.}} alimentan a {{animales diminutos|segundo paso|También <b>flotan</b> en el agua.}}, que sirven de comida a {{peces como la anchoíta|tercer paso|Se mueve en <b>cardúmenes</b>.}}, cazados por {{pingüinos de Magallanes|depredadores|Son <b>cazadores</b> del mar.}}.', 'cierre': 'Si disminuye el comienzo de la cadena, se afectan todos los demás.'}]),
    m('unir_x', consigna='Uní cada adaptación de nuestra fauna con el problema que ayuda a resolver.', items=[
      {'pares': [['Grasa de la ballena franca', 'conservar el calor en agua fría'], ['Cuerpo liso del pingüino', 'avanzar con poco esfuerzo en el agua'], ['Sangre de la vicuña', 'vivir a gran altura'], ['Mata baja de la estepa', 'resistir el viento']]}]),
    ('Adaptación', 'Es una característica heredada que ayuda a los seres de una especie a sobrevivir y reproducirse en su ambiente.'),
    'El mar frente a nuestras costas es frío y rico en plancton. A Península Valdés llega la ballena franca austral para reproducirse, y en las costas patagónicas anidan pingüinos de Magallanes y descansan lobos marinos. Estas adaptaciones se establecieron a lo largo de muchas generaciones.',
    ['Península Valdés: ballena franca.', 'El plancton sostiene al mar.']),
 ('4', 0): T('Las amenazas',
    m('marcar', rotulo='Casos', items=[
      {'nombre': 'Problemas en distintas ecorregiones', 'texto': '{{En el Chaco se talan grandes superficies para sembrar.|Es <b>desmonte</b>: se pierde hábitat.}} {{En Tierra del Fuego, los castores traídos de América del Norte dañan los bosques.|Son una <b>especie invasora</b>.}} {{En algunos ríos entran desagües sin tratar.|Es <b>contaminación</b> del agua.}} {{Un fuego mal apagado puede quemar un bosque patagónico.|Los <b>incendios</b> destruyen vegetación y refugios.}}', 'cierre': 'Cada ecorregión puede sufrir varias amenazas a la vez.'}]),
    m('unir_x', consigna='Uní cada caso con la amenaza que representa.', items=[
      {'pares': [['Pescar en el mar más de lo que se repone', 'sobrepesca'], ['Talar el monte chaqueño para usar el terreno', 'desmonte'], ['Volcar químicos en un río', 'contaminación'], ['Castores en Tierra del Fuego', 'especie invasora']]}]),
    ('Amenaza ambiental', 'Es una acción o un proceso que puede dañar un ambiente y poner en peligro a los seres que viven allí.'),
    'El Chaco es una de las ecorregiones más afectadas por el desmonte, y la Pampa cambió muchísimo por la agricultura y la ganadería. Muchas actividades responden a necesidades reales, como producir alimentos, pero causan daños cuando se hacen sin planificación ni control y la naturaleza no llega a recuperarse.',
    ['Chaco: desmonte.', 'Pampa: muy transformada.']),
 ('4', 1): T('Perder el hábitat',
    m('transformar', rotulo='Consecuencias', items=[
      {'nombre': 'La selva misionera en parches', 'antes': 'Imaginemos un sector de selva misionera que queda dividido en parches por cultivos y rutas.', 'pasos': [
        {'v': 'Cada parche ofrece {{menos alimento y refugio}}.', 'txt': 'Caben menos individuos.'},
        {'v': 'Los yaguaretés quedan {{aislados}} unos de otros.', 'txt': 'Les cuesta encontrar pareja.'},
        {'v': 'Con el tiempo, la población puede {{disminuir mucho}}.', 'txt': 'Los grandes mamíferos son muy sensibles.'}], 'cierre': 'Por eso importan los corredores que conectan los parches.'}]),
    m('elegir_x', consigna='Elegí la mejor explicación.', items=[
      {'cons': 'Un yaguareté, que necesita recorrer mucho territorio, queda en un parche pequeño de selva misionera.', 'ops': ['Le puede faltar comida y le cuesta encontrar pareja', 'Va a necesitar menos comida porque el lugar es chico', 'Se va a convertir en un animal de estepa'], 'ayuda': 'Pensá qué necesita.'},
      {'cons': 'En Misiones se conserva una franja de selva que une dos parches.', 'ops': ['Los animales pueden pasar de un parche a otro', 'La franja hace llover más en el mar', 'Los árboles dejan de crecer'], 'ayuda': 'La franja conecta.'}]),
    ('Hábitat', 'Es el lugar que ofrece a una especie lo que necesita para alimentarse, refugiarse, crecer y tener crías.'),
    'En nuestro país están en peligro, entre otros, el yaguareté, el huemul de los bosques del sur y el venado de las pampas. No alcanza con proteger a un animal aislado: si desaparece el lugar donde vive la población, el riesgo continúa. Cuidar el ambiente completo ayuda además a muchas otras especies.',
    ['Yaguareté, huemul y venado.', 'Cuidar el hábitat los protege.']),
 ('4', 2): T('Parques nacionales y acción',
    m('esquema', items=[
      {'nombre': 'Quién puede hacer qué', 'raiz': 'Cuidar las ecorregiones', 'ramas': [
        ['Estado', ['leyes', 'Parques Nacionales'], 'Fija <b>reglas</b> y controla que se cumplan.'],
        ['Comunidades', ['proyectos locales'], 'Conocen de cerca su <b>territorio</b>.'],
        ['Escuelas', ['educación ambiental'], 'Enseñan a <b>comprender y participar</b>.'],
        ['Cada persona', ['consumo responsable', 'no dejar residuos'], 'Sus <b>hábitos</b> también suman.']], 'cierre': 'Las medidas funcionan mejor cuando se complementan.'}]),
    m('clasificar_x', consigna='Visitás un parque nacional. ¿La acción lo protege o lo daña?', cajas=['Lo protege', 'Lo daña'], cuantos=6, items=[
      ['Apagar por completo un fogón permitido', 0], ['Volver con los residuos propios', 0], ['Respetar los senderos', 0], ['Soltar una mascota en el parque', 1], ['Llevarse plantas del lugar', 1], ['Dejar brasas encendidas', 1]]),
    ('Área protegida', 'Es un territorio con reglas especiales para conservar sus ambientes y especies, como un parque nacional o una reserva.'),
    'El Parque Nacional Iguazú protege un sector de selva misionera, Los Glaciares resguarda hielos y bosques de Santa Cruz, y Nahuel Huapi conserva bosques y lagos andino-patagónicos. Declarar un parque es solo un paso, porque también hacen falta guardaparques, recursos, control y la participación de la gente.',
    ['Iguazú, Los Glaciares, Nahuel Huapi.', 'Necesitan control y participación.']),
}
for (k, i), ar in AR6.items():
    gen = L6[k]['temas'][i]
    ar['neutro'] = {c: gen[c] for c in gen if gen[c] != ar.get(c)}
    L6[k]['temas'][i] = ar
# Recordá: ejemplos con nombres propios para los alumnos argentinos
for k, i, ej in [('1', 0, 'las Yungas'), ('1', 3, 'la cordillera y la Pampa'), ('2', 0, 'pastos de la Pampa'), ('2', 1, 'el clima del Monte'), ('2', 3, 'el suelo de la Pampa'), ('3', 0, 'los Andes del noroeste'), ('3', 1, 'la estepa patagónica'), ('3', 3, 'grasa de la ballena franca'), ('4', 0, 'talar el Chaco'), ('4', 1, 'el castor en Tierra del Fuego'), ('4', 2, 'el yaguareté'), ('4', 3, 'el Parque Nacional Iguazú')]:
    r = L6[k]['recuerda'][i]
    r['neutro'] = {'ejemplo': r['ejemplo']}; r['ejemplo'] = ej

# Enunciados argentinos: solo cambia el enunciado (la plataforma no cambia opciones ni respuestas), la versión genérica queda como neutro
def enun(q, ar):
    q['neutro'] = {'p': q['p']}; q['p'] = ar
for (k, i), p in {
  ('1', 0): 'En los Andes, dos lugares están a la misma latitud, pero uno se encuentra a 100 m de altura y el otro a 3.500 m. ¿Cuál será más frío?',
  ('1', 2): 'Al describir una ecorregión argentina, ¿cada dato habla de su clima o de su relieve?',
  ('1', 3): 'La Argentina es muy larga de norte a sur y tiene la cordillera de los Andes. Explicá por qué sus paisajes son tan distintos.',
  ('2', 0): 'Compará la Pampa, el Monte y la selva misionera: ubicá cada paisaje según su ambiente.',
  ('2', 1): 'Una planta del Monte vive donde casi no llueve. Elegí las DOS características que le convienen.',
  ('2', 2): 'En Misiones, Lucas afirma que las orquídeas son parásitas porque crecen sobre un árbol. ¿Cuál es el error?',
  ('2', 3): 'La Pampa es un campo llano, de clima templado y suelo muy fértil, donde crecían sobre todo hierbas. Ese ambiente es un ___.',
  ('3', 0): 'Un grupo sube una ladera de los Andes patagónicos. Ordená lo que va encontrando.',
  ('3', 1): 'Uní cada ser vivo de nuestro país con el ambiente en el que se lo encuentra.',
  ('3', 2): 'En las costas de la Patagonia, un lobo marino pasa horas en agua helada sin enfriarse demasiado. ¿Qué lo ayuda? Explicá.',
  ('3', 3): 'Si disminuyera mucho el plancton del mar Argentino, ¿qué pasaría? Elegí las DOS consecuencias esperables.',
  ('4', 0): 'Estos casos pueden ocurrir en distintas ecorregiones argentinas. Clasificá cada uno según la amenaza principal.',
  ('4', 1): 'En Misiones se quiere unir dos parches de selva separados por cultivos. ¿Qué medida ayuda más?',
  ('4', 2): 'En un folleto del Parque Nacional Nahuel Huapi hay dos consejos equivocados. Tocalos.',
  ('4', 3): 'Si se protege a un huemul, pero se destruye el bosque andino-patagónico donde vive, ¿alcanza? Explicá.',
  ('5', 2): 'Compará distintos ambientes del país y del mundo: ¿cada uno recibe mucha o poca lluvia?',
}.items(): enun(A6[k][i], p)
for i, p in {
  0: 'La Puna se reconoce por su clima, su relieve y sus plantas y animales. ¿Qué nombre recibe una zona así definida?',
  2: 'La Argentina, con montañas, llanuras y costas, puede reunir ambientes muy diferentes.',
  3: 'En Misiones hay árboles altísimos, lianas, mucho calor y lluvias abundantes. ¿Qué ambiente es?',
  4: 'Compará la Pampa con el Monte y clasificá cada dato.',
  5: 'En el Monte las lluvias son muy escasas: tiene un clima ___ y sus plantas deben ahorrar agua.',
  6: '¿Qué adaptación ayuda a la ballena franca austral a conservar el calor en el mar frío?',
  7: 'Ordená esta cadena del mar Argentino desde donde empieza.',
  8: 'En la estepa patagónica, con viento constante, crecen arbustos bajos y redondeados. ¿Qué ventaja les da esa forma?',
  9: 'Pensando en las ecorregiones argentinas, elegí las DOS amenazas para sus ambientes.',
  10: '¿Para qué se crea un parque nacional como Iguazú?',
  11: 'Cuando en el Chaco se corta la vegetación del monte para usar el terreno en otra cosa, hay ___.',
}.items(): enun(E6[i][1], p)
# Carpeta: consignas argentinas (mismas respuestas) y las genéricas como carpeta_neutro
CARP6_NEUTRO = {k: [x[0] for x in v] for k, v in CARP[6].items()}
for k, lst in {
 '1': ['La Quiaca, en la altura de la Puna, es mucho más fría que otros lugares de latitud parecida pero más bajos. ¿Qué factor lo explica?',
       'Mar del Plata tiene veranos e inviernos más suaves que ciudades del interior. ¿Qué gran masa de agua modera sus temperaturas?',
       'La Pampa se distingue por su clima, su relieve y los seres vivos que la habitan. ¿Con qué nombre general se llama a una zona así?',
       'Un compañero afirma que la cordillera de los Andes no cambia el clima. ¿Qué pasa con la temperatura al subir: sube o baja?'],
 '2': ['En la Pampa, una llanura templada de suelos fértiles, casi todo lo que crecía naturalmente eran hierbas. ¿Qué tipo de ambiente es?',
       'En Misiones llueve muchísimo, hace calor y las lianas trepan por árboles enormes. ¿Qué tipo de ambiente es?',
       'La jarilla, un arbusto del Monte, tiene hojas diminutas. ¿Qué recurso ahorra gracias a ellas?',
       'Un compañero escribió que una orquídea de la selva misionera, apoyada en un tronco, es de tipo parásito. ¿Cómo se llama en realidad ese tipo de planta?'],
 '3': ['Un guanaco recorre un paisaje frío, abierto, seco y con arbustos bajos de la Patagonia. ¿Qué tipo de ambiente es?',
       'En el mar Argentino, muchos seres diminutos flotan y sirven de alimento a otros. ¿Cómo se llama ese conjunto?',
       'La ballena franca austral nada en aguas muy frías y no pierde demasiado calor. ¿Qué capa de su cuerpo la abriga?',
       'Un compañero dice que en la parte más alta de los Andes del noroeste crecen árboles enormes. ¿Qué es más esperable encontrar: pastos o árboles?'],
 '4': ['En el Chaco se talan muchas hectáreas de monte nativo para sembrar. ¿Cómo se llama esa amenaza?',
       'El castor, traído de América del Norte, se expandió por Tierra del Fuego y daña sus bosques. ¿Qué clase de especie es allí?',
       'En la selva misionera, un yaguareté pierde el lugar donde conseguía alimento y refugio. ¿Cómo se llama lo que perdió?',
       'Un compañero propone pescar en el mar Argentino en un año más peces de los que nacen en ese tiempo. ¿Qué amenaza estaría causando?']}.items():
    CARP[6][k] = [(p,) + tuple(x[1:]) for p, x in zip(lst, CARP[6][k])]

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
                if C is CARP[6]: N['carpeta_neutro'] = CARP6_NEUTRO[k]
    return f

TOD = {5: (L5, A5, E5), 6: (L6, A6, E6)}
for n in ([int(x) for x in sys.argv[1:]] or [5, 6]):
    L, A, E = TOD[n]
    print('=== MISIÓN', n)
    guardar(os.path.join(RAIZ, f'contenido/naturales-1/mision-{n}/mision-{n}.json'), ajustes=ajustar(L, A, E, CARP[n]))
