# -*- coding: utf-8 -*-
# Tecnología I (Avanzado) · Misiones 3 y 4: lección interactiva (escrita en sesión), 4 actividades por nivel, generales y examen.
# Las clases animadas y la carpeta NO se tocan.
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tec1_1_2 import *

def unir(cons, *grupos): return m('unir_x', consigna=cons, items=[{'pares': g} for g in grupos])
def ordena(cons, *listas): return m('ordenar_x', consigna=cons, items=[{'lista': l} for l in listas])

# =====================================================================================================
# MISIÓN 3
# =====================================================================================================
L3 = {}
L3['1'] = {'temas': [
 T('Moldear: dar forma sin tallar',
   m('esquema', items=[{'nombre': 'Qué se moldea', 'raiz': 'Materiales que toman la forma de un molde o una matriz', 'ramas': [['Calientes', ['plásticos', 'metales calientes'], 'Con calor se ablandan y se pueden deformar sin romperse.'], ['Húmedos', ['masas de alimentos', 'arcilla'], 'El agua los vuelve blandos y moldeables.'], ['La pieza que da la forma', ['molde', 'matriz'], 'Es dura y el material blando copia su forma.']]}]),
   clas('¿Se puede moldear así como está, o no se deja deformar?', ['Se puede moldear', 'No se deja moldear'], [['Plástico caliente y blando', 0], ['Arcilla húmeda', 0], ['Masa de galletitas', 0], ['Metal al rojo', 0], ['Una piedra', 1], ['Una tabla de madera seca', 1], ['Un ladrillo ya cocido', 1], ['Un plato de loza terminado', 1]]),
   ('Moldeado', 'Moldear es dar forma a un material que está blando, haciendo que copie la forma de un molde o de una matriz.'),
   'Lo importante es el estado del material en ese momento. Un plástico frío y rígido se quiebra o resiste, pero el mismo plástico caliente se deja llevar y después conserva la forma nueva cuando se enfría.',
   ['El material tiene que estar blando: por calor o por humedad.', 'Casi no se saca material: lo que cambia es la forma.', 'Error típico: creer que cualquier material se moldea en frío.']),
 T('Extrusión: empujar por una abertura',
   m('dar_forma', solo=['extrusion'], desc={'extrusion': 'El material blando se <b>empuja a presión por una abertura</b> llamada <b>matriz</b>. Sale una pieza larga que tiene en el corte la misma figura que la abertura.'}),
   eleg('Elegí lo que muestra cómo funciona la extrusión.', [
     ('Una matriz tiene una abertura en forma de estrella. ¿Cómo sale la pieza?', ['Larga, con corte en forma de estrella', 'Como una bola maciza', 'Como una lámina plana y ancha'], 'El corte copia la abertura.'),
     ('Una fábrica quiere un burlete de goma largo, igual de punta a punta. ¿Qué necesita?', ['Una matriz con la figura del corte', 'Un molde en forma de taza', 'Una sierra para tallarlo'], 'La pieza sale continua por una abertura.'),
     ('Se cambia la matriz redonda por una cuadrada. ¿Qué cambia en la pieza?', ['La forma de su corte', 'El material del que está hecha', 'Nada, sale igual'], 'La matriz define el corte.')]),
   ('Extrusión', 'La extrusión es el moldeado en el que una presión empuja el material blando a través de una matriz, y sale una pieza continua.'),
   'Como la abertura no cambia mientras sale el material, la pieza tiene el mismo corte en todo su largo. Después se la deja enfriar o secar y se la corta a la medida que haga falta.',
   ['Sirve para piezas largas y parejas, como caños o varillas.', 'La matriz decide si el corte es redondo, cuadrado o con otra figura.', 'Para otra figura de corte hay que cambiar la matriz.']),
 T('Termoformado: lámina caliente sobre un molde',
   m('proceso_en_cadena', caso={'nombre': 'formar la tapa transparente de un envase', 'ini': 'lámina de plástico', 'b': [['calentar', [['e', 'calor']], []], ['aspirar', [['e', 'electricidad']], []], ['enfriar y recortar', [], [['m', 'sobrantes']]]], 'entre': ['lámina blanda', 'lámina con forma'], 'fin': 'tapa lista'}),
   ordena('Ordená los pasos del termoformado.', ['Sujetar la lámina de plástico', 'Calentarla hasta que se ablande', 'Apoyarla sobre el molde y aspirar el aire', 'Dejarla enfriar con la forma nueva', 'Desmoldar y recortar los bordes'], ['Colocar una lámina plana en el marco', 'Darle calor para ablandarla', 'Hacer que copie el molde sacando el aire', 'Esperar a que se endurezca', 'Separar la pieza del molde']),
   ('Termoformado', 'El termoformado consiste en calentar una lámina de plástico hasta ablandarla y hacer que copie un molde, muchas veces aspirando el aire.'),
   'Al sacar el aire que queda entre la lámina y el molde, el aire de afuera la empuja contra todos sus detalles. Sirve para piezas huecas de poca profundidad, como tapas o envases, y se repite muchas veces.',
   ['Empieza con una lámina; la extrusión, en cambio, empuja material por una matriz.', 'La extrusión da piezas largas; el termoformado, piezas huecas.', 'La forma de la pieza es una buena pista para elegir.'])],
 'recuerda': [
  R('Moldeado', 'Moldear es dar forma a un material blando haciendo que copie un molde o una matriz.', 'Arcilla húmeda en un molde.'),
  R('Extrusión', 'La extrusión empuja el material a presión por una matriz y obtiene una pieza larga y continua.', 'Un burlete de goma.'),
  R('Matriz', 'La matriz es la abertura con forma que define cómo es el corte de la pieza extruida.', 'Una abertura en estrella.'),
  R('Termoformado', 'El termoformado ablanda una lámina de plástico con calor para que copie la forma de un molde.', 'La tapa de un envase.')]}

L3['2'] = {'temas': [
 T('Torneado: gira la pieza',
   m('dar_forma', solo=['tornear'], desc={'tornear': 'En el <b>torneado</b> la <b>pieza gira</b> y una herramienta que se apoya contra ella le va <b>sacando material</b>, hasta que queda redonda. Es un trabajo para personas preparadas.'}),
   eleg('Elegí la respuesta sobre el torneado.', [
     ('Un artesano hace en el torno el mango redondo de un martillo. ¿Qué se mueve girando?', ['El trozo de madera que será el mango', 'La mesa del taller', 'Nada: se golpea con fuerza'], 'Mirá qué gira en el ejemplo.'),
     ('¿Qué le pasa al material mientras se tornea?', ['Se le saca una parte en forma de virutas', 'Se derrite y llena un molde', 'Se convierte en polvo fino a propósito'], 'La herramienta quita lo que sobra.'),
     ('¿Qué pieza se presta mejor para el torneado?', ['Un rodillo de amasar', 'Una caja de cartón', 'Una bufanda de lana'], 'Buscá una pieza redonda.')]),
   ('Torneado', 'El torneado es una operación en la que la pieza da vueltas mientras una herramienta le quita material para darle una forma redonda.'),
   'Como la pieza gira, la herramienta toca todo su contorno y por eso el resultado queda parejo alrededor del centro. Acercando más o menos la herramienta se logran zonas gruesas, zonas finas y adornos.',
   ['Gira la pieza; la herramienta se apoya y avanza de a poco.', 'Quita material, así que deja restos como virutas.', 'Lleva protección y la hace una persona preparada.']),
 T('Molienda: achicar el tamaño',
   m('energia_procesos', modo='fuerza', prod={'rot': ['cristales de azúcar', 'azúcar impalpable'], 'filas': [['azúcar en cristales', 'azúcar impalpable'], ['pimienta en grano', 'pimienta molida'], ['pan seco', 'pan rallado']]}),
   unir('Uní lo que entra al molino con lo que sale.', [['Azúcar en cristales', 'Azúcar impalpable'], ['Pan seco', 'Pan rallado'], ['Canela en rama', 'Canela en polvo']], [['Pimienta en grano', 'Pimienta molida'], ['Arroz', 'Harina de arroz'], ['Almendras', 'Almendra en polvo']]),
   ('Molienda', 'La molienda es la operación que tritura y aplasta un sólido hasta transformarlo en partículas mucho más chicas, como polvo o harina.'),
   'En un molino hay muelas, rodillos o piezas que golpean y aplastan el material varias veces. Lo que se busca no es una figura determinada sino un tamaño de partícula, que puede quedar más grueso o más fino.',
   ['Entra un sólido y salen partículas más pequeñas.', 'Cuanto más se muele, más fino suele quedar el resultado.', 'Genera polvo en el aire, por eso conviene cuidar la respiración.']),
 T('Elegir según el producto',
   m('versiones', rotulo='Pedido', items=[
     {'nombre': 'La baranda', 'texto': '{{Piden un barrote de madera redondo y con adornos.|El producto es una pieza con forma redonda.}} {{Hay que dar forma, no achicar.|Esa es la pregunta clave.}} → {{Se elige el torneado.|La pieza gira y se le saca lo que sobra.}}'},
     {'nombre': 'La especia', 'texto': '{{Piden comino en polvo a partir de las semillas.|El producto buscado es un polvo.}} {{Hay que achicar el tamaño, no dar una figura.|Esa es la pregunta clave.}} → {{Se elige la molienda.|Las semillas se trituran.}}'}]),
   clas('¿Qué operación hace falta para obtener cada cosa?', ['Torneado', 'Molienda'], [['Un palo de escoba redondo', 0], ['Un peón de ajedrez de madera', 0], ['El eje metálico de un carrito', 0], ['El mango de un destornillador de madera', 0], ['Harina de garbanzos', 1], ['Tiza en polvo para marcar', 1], ['Sal fina a partir de sal gruesa', 1], ['Cáscara de huevo en polvo para la huerta', 1]]),
   ('Producto buscado', 'El producto buscado es lo que queremos obtener al final, y mirar su forma y su tamaño ayuda a decidir qué operación conviene.'),
   'Las dos operaciones usan máquinas con partes que giran, y por eso a veces se confunden. La diferencia está en el resultado: una entrega una pieza entera con forma redonda y la otra entrega muchas partículas.',
   ['¿Quiero una pieza redonda? Torneado.', '¿Quiero polvo o granos más chicos? Molienda.', 'Error típico: elegir por «algo que gira» sin mirar el resultado.'])],
 'recuerda': [
  R('Torneado', 'El torneado hace girar la pieza mientras una herramienta le quita material y la deja redonda.', 'Un rodillo de amasar.'),
  R('Molienda', 'La molienda tritura un sólido hasta convertirlo en partículas mucho más chicas que al principio.', 'Pan rallado.'),
  R('Qué gira', 'En el torneado gira la pieza; en un molino giran las muelas o los rodillos.', 'El mango gira en el torno.'),
  R('Cómo elegir', 'La operación se elige mirando el producto buscado, que puede ser una pieza redonda o un polvo.', 'Comino en polvo: molienda.')]}

L3['3'] = {'temas': [
 T('Dureza y fragilidad',
   m('ensayo_golpe'), m('ensayo_golpe_x'),
   ('Propiedad', 'Una propiedad es una característica de un material que explica cómo se comporta cuando lo rayamos, lo golpeamos, lo estiramos o lo calentamos.'),
   'La dureza es la resistencia a que otro cuerpo lo raye o lo marque. La fragilidad es la tendencia a romperse de golpe, casi sin cambiar antes de forma. Son dos cosas distintas y un material puede tener las dos.',
   ['Duro: cuesta rayarlo.', 'Frágil: se parte en pedazos casi sin deformarse.', 'Error típico: creer que por ser duro no se puede romper.']),
 T('Elasticidad y plasticidad',
   m('ensayo_estirar'), m('ensayo_estirar_x'),
   ('Elasticidad y plasticidad', 'La elasticidad permite recuperar la forma cuando se deja de hacer fuerza, y la plasticidad hace que el material conserve la forma nueva.'),
   'Para distinguirlas no alcanza con ver que algo se estira o se dobla: hay que soltarlo y mirar qué pasa después. Además, la temperatura o la humedad pueden cambiar cómo se comporta un mismo material.',
   ['La pregunta clave es: ¿qué pasa al soltar?', 'Lo elástico tiene un límite: si se estira de más, no vuelve.', 'Algunos materiales ganan plasticidad cuando se calientan.']),
 T('La propiedad orienta la operación',
   m('dar_forma', modo='elegir', filas=[['se ablanda con calor', 'extrusión o termoformado', '<b>Plástico:</b> como el calor lo vuelve blando, se lo puede <b>moldear</b>.'], ['húmedo es plástico', 'moldear', '<b>Arcilla húmeda:</b> conserva la forma que le damos, así que se <b>moldea</b>.'], ['duro y frágil', 'moler', '<b>Sal gruesa:</b> sus granos se parten con presión, por eso se puede <b>moler</b>.'], ['rígido y firme', 'tornear', '<b>Madera seca:</b> mantiene su forma mientras gira y se le saca material: se puede <b>tornear</b>.']]),
   eleg('Mirá la propiedad y elegí la operación más conveniente.', [
     ('Un plástico se ablanda mucho al calentarlo y se quiere una varilla larga.', ['Extrusión', 'Molienda', 'Torneado en frío'], 'Aprovechá que se ablanda.'),
     ('Un terrón seco se desarma en pedacitos al apretarlo y se necesita polvo.', ['Molienda', 'Termoformado', 'Extrusión'], 'Se parte con facilidad.'),
     ('Un bloque de madera firme tiene que convertirse en una perilla redonda.', ['Torneado', 'Molienda', 'Termoformado'], 'Aguanta mientras gira.'),
     ('Una lámina de plástico se ablanda con calor y se quiere un envase hueco.', ['Termoformado', 'Molienda', 'Torneado'], 'Se parte de una lámina.')]),
   ('Elegir la operación', 'Elegir una operación es relacionar lo que el material permite hacer, según sus propiedades, con la forma o el tamaño que queremos lograr.'),
   'Las propiedades ponen límites a lo que se puede hacer. Un material que se parte al deformarlo no conviene doblarlo, y uno que se ablanda con calor ofrece la posibilidad de moldearlo. Antes de decidir, se prueba con una muestra pequeña.',
   ['Primero observá la propiedad; después pensá en la operación.', 'Tené en cuenta también qué producto querés obtener.', 'Si no conocés cómo se comporta, hacé una prueba segura.'])],
 'recuerda': [
  R('Dureza', 'La dureza es la resistencia de un material a que otro cuerpo lo raye o lo marque.', 'La cerámica esmaltada.'),
  R('Fragilidad', 'La fragilidad es la tendencia de un material a romperse de golpe casi sin deformarse antes.', 'Una tiza que se parte.'),
  R('Elasticidad', 'La elasticidad permite que el material vuelva a su forma cuando se deja de hacer fuerza.', 'Una colita para el pelo.'),
  R('Plasticidad', 'La plasticidad hace que el material conserve la forma nueva cuando se deja de hacer fuerza.', 'La arcilla húmeda.')]}

L3['4'] = {'temas': [
 T('Controlar un hilo',
   m('control_hilo'), m('control_hilo_x'),
   ('Control de calidad', 'El control de calidad reúne las pruebas que comprueban si un producto cumple las condiciones que se fijaron antes de entregarlo.'),
   'En un hilo importan tres cosas: que resista la fuerza necesaria sin cortarse, que su grosor sea parejo y que el color no destiña. Para cada una se define de antemano qué resultado alcanza para aprobar.',
   ['Resistencia: cuánta fuerza soporta antes de cortarse.', 'Regularidad: grosor parejo, sin partes finas ni nudos gruesos.', 'Color: no tiene que desteñir.']),
 T('Revisar una tela',
   m('control_tela'), m('control_tela_x'),
   ('Revisión de la tela', 'Revisar una tela es buscar defectos en el tejido, comprobar que tenga las medidas pedidas y mirar que el color sea parejo.'),
   'Cada aspecto se controla a su manera: el tejido y el color se miran con buena luz, y el ancho y el largo se miden con una cinta. Un defecto tiene que poder nombrarse para anotarlo y buscar su causa.',
   ['Tejido: sin agujeros, nudos ni hilos corridos.', 'Color: parejo en toda la superficie, sin manchas.', 'Medidas: dentro de lo que se pidió.']),
 T('Muestra, registro y decisión',
   m('muestra_lote'), m('muestra_lote_x'),
   ('Muestra', 'Una muestra es una parte del lote que se revisa para tomar una decisión sobre el conjunto sin tener que probar todos los productos.'),
   'Primero se escribe el criterio de aprobación, después se elige la muestra de distintos lugares del lote, se anotan los resultados y recién entonces se decide. Una muestra no asegura que no quede ninguna falla.',
   ['El criterio se fija antes de mirar los resultados.', 'Se registra lo que se encontró, sin acomodarlo.', 'Si no se cumple el criterio, el lote se revisa y se busca la causa.'])],
 'recuerda': [
  R('Control de calidad', 'El control de calidad comprueba si un producto cumple las condiciones fijadas antes de entregarlo.', 'Probar la fuerza de un hilo.'),
  R('Criterio de aprobación', 'El criterio de aprobación dice de antemano qué resultado hace falta para aceptar el producto.', 'Un defectuoso como máximo.'),
  R('Muestra', 'La muestra es la parte del lote que se revisa para decidir sobre todo el conjunto.', 'Ocho gorros de cuarenta.'),
  R('Registro', 'El registro es la anotación ordenada de lo que se probó, lo que se encontró y lo decidido.', 'Dos defectuosos: se revisa.')]}

A3 = {
'1': [
 MC('[[conformado:extrusion]] Mirá el dibujo del taller de plásticos. ¿Qué pieza conviene fabricar con esta operación?', ['Una canaleta larga para cables', 'Una cubetera hueca', 'Un peón de ajedrez de madera'], 'Una canaleta larga para cables', 'Es larga y tiene el mismo corte en todo su largo.'),
 CLA('[[esquema]] Una fábrica recibió estos pedidos. Mirá la forma de cada pieza y elegí la operación.', ['Extrusión', 'Termoformado'], [('Un sorbete', 'Extrusión'), ('Un riel para cortina', 'Extrusión'), ('Una cubetera', 'Termoformado'), ('La tapa abombada de una torta', 'Termoformado'), ('Una manija en forma de caño largo', 'Extrusión')], 'Las piezas largas y parejas se extruyen; las huecas hechas de una lámina se termoforman.'),
 KW('Nico dice que para hacer un blíster de pilas se empuja plástico por una matriz y sale ya con los huecos. Corregilo y explicá cómo se hace.', 'Pensá con qué material se empieza y qué le pasa.', [['termoform*'], ['lámina', 'lamina', 'plancha'], ['calor', 'calient*', 'calent*', 'ablanda*'], ['molde', 'aspira*', 'aire']], 2, 'Es termoformado: una lámina caliente copia un molde.', 'error'),
 LIN('[[error]] Revisá las instrucciones para extruir una varilla y tocá la línea equivocada.', ['Ablandar el material.', 'Colocar la matriz con la abertura elegida.', 'Dejar que el material salga sin empujarlo.', 'Cortar la varilla a la medida.'], [2], 'En la extrusión el material se empuja a presión.')],
'2': [
 MC('[[conformado:tornear]] En un taller usan la operación del dibujo. ¿Qué encargo pueden resolver con ella?', ['La pata redonda de una mesa ratona', 'Un frasco de pimienta molida', 'La tapa hueca de un envase de plástico'], 'La pata redonda de una mesa ratona', 'El torneado deja piezas redondas.'),
 CLA('[[esquema]] Clasificá cada cambio según la operación que lo produce.', ['Torneado', 'Molienda'], [('De un cilindro tosco sale un mango liso', 'Torneado'), ('De trozos de yeso sale yeso en polvo', 'Molienda'), ('De una barra de metal sale un perno redondo', 'Torneado'), ('De semillas de lino sale harina de lino', 'Molienda')], 'Una da forma redonda y la otra achica el tamaño.'),
 LIN('[[error]] Una alumna describió dos trabajos. Tocá la línea equivocada.', ['Para el bastón redondo de un telar se usa el torno.', 'En el torno gira la pieza de madera.', 'Para obtener cacao en polvo se tornea el grano.', 'El grano de cacao tostado se puede moler.'], [2], 'Para obtener un polvo hay que moler.'),
 SA('En una fábrica de cerámica rompen y trituran una piedra hasta que queda un polvo fino. ¿Qué operación hacen?', ['molienda', 'moler', 'la molienda', 'es molienda', 'una molienda'], 'Achicar un sólido hasta polvo es moler.')],
'3': [
 UNI('[[causas]] Uní cada situación con la propiedad que muestra.', [('Una llave raya una vela de cera y no raya un azulejo', 'Dureza del azulejo'), ('Un fideo seco se parte de golpe', 'Fragilidad'), ('Una pelota de tenis se aplasta al picar y recupera su forma', 'Elasticidad'), ('Una huella queda marcada en el barro blando', 'Plasticidad')], 'Cada prueba muestra una propiedad distinta.', 'analizar'),
 MC('[[comparar]] Para el mango de una resortera de juguete se compararon dos tiras. La tira 1, al estirarla y soltarla, vuelve a medir lo mismo. La tira 2 queda más larga. ¿Cuál sirve como parte que se estira?', ['La tira 1, porque es elástica', 'La tira 2, porque es plástica', 'Cualquiera, porque las dos se estiraron'], 'La tira 1, porque es elástica', 'Tiene que recuperar su forma.', 'analizar'),
 KW('Juli dice: «El azulejo es muy duro, así que no se va a romper si se cae». Explicá por qué está equivocada.', 'Usá el nombre de las dos propiedades.', [['frágil', 'fragil*'], ['dur*', 'rayar', 'raya*'], ['distint*', 'diferent*', 'no es lo mismo', 'también', 'tambien', 'romp*', 'part*']], 2, 'Duro es difícil de rayar; igual puede ser frágil y romperse.', 'error'),
 MC('Un material nuevo se ablanda con el calor y al enfriarse mantiene la forma que tenía caliente. Se quiere hacer con él un perfil largo. ¿Qué conviene?', ['Calentarlo y extruirlo', 'Molerlo en frío', 'Golpearlo en frío hasta alargarlo'], 'Calentarlo y extruirlo', 'Se aprovecha que el calor lo ablanda.', 'aplicar')],
'4': [
 ORD('[[etapas]] Una tejeduría va a controlar una partida de toallas. Ordená el trabajo.', ['Escribir el criterio de aprobación', 'Elegir toallas de distintas partes de la partida', 'Revisar cada toalla elegida', 'Anotar los defectos encontrados', 'Comparar con el criterio y decidir'], 'El criterio va primero y la decisión al final.'),
 MC('[[comparar]] El pedido dice: cada cordón debe sostener 200 g y no desteñir. El cordón rojo aguantó 260 g y destiñó. El azul aguantó 230 g y no destiñó. ¿Cuál aprueba?', ['Solo el azul', 'Solo el rojo, porque resiste más', 'Los dos, porque superan los 200 g'], 'Solo el azul', 'Tiene que cumplir todas las condiciones.', 'analizar'),
 CLA('En el control de unos manteles se anotaron estos problemas. ¿A qué aspecto corresponde cada uno?', ['Tejido', 'Medidas', 'Color'], [('Un agujero en una esquina', 'Tejido'), ('Mide 8 cm menos de largo que lo pedido', 'Medidas'), ('Una franja más clara que el resto', 'Color'), ('Un hilo corrido en el centro', 'Tejido')], 'Cada defecto se anota en su aspecto.'),
 KW('El criterio acepta como máximo 2 bufandas defectuosas en una muestra de 12. Se encontraron 4. Decí qué se decide y qué conviene registrar.', 'Primero compará con el máximo.', [['no aprueba', 'no sale', 'se rechaza', 'rechaz*', 'se revisa', 'revisar', 'no se aprueba'], ['4', 'cuatro', 'defect*', 'registr*', 'anot*', 'causa']], 2, 'Cuatro supera el máximo: se revisa el lote y se anota lo encontrado.', 'aplicar')],
'5': [
 MC('[[conformado:termoformado]] Mirá el dibujo. ¿Con qué material tiene que empezar esta operación?', ['Con una lámina de plástico', 'Con granos duros', 'Con un bloque de madera'], 'Con una lámina de plástico', 'El termoformado parte de una lámina que se calienta.', 'aplicar'),
 UNI('[[causas]] Uní cada pedido con la operación que lo resuelve.', [('Un cordón largo de silicona', 'Extrusión'), ('Una cubierta hueca de plástico fino', 'Termoformado'), ('Una manija de madera redonda', 'Torneado'), ('Orégano en polvo', 'Molienda')], 'Se mira la forma o el tamaño del producto.', 'analizar'),
 ORD('[[etapas]] Un taller fabrica envases por termoformado y los controla. Ordená.', ['Calentar la lámina', 'Hacer que copie el molde', 'Dejar enfriar y recortar', 'Tomar una muestra de envases', 'Decidir según el criterio'], 'Primero se fabrica y después se controla.'),
 MS('Un grupo quiere elegir un material para la suela de una sandalia, que tiene que aplastarse al pisar y volver. ¿Qué pruebas sirven?', ['Apretarlo, soltarlo y ver si recupera la forma', 'Repetirlo muchas veces y mirar si queda hundido', 'Probar todos los materiales con la misma fuerza', 'Elegir el de color más lindo', 'Probar cada uno con una fuerza distinta'], ['Apretarlo, soltarlo y ver si recupera la forma', 'Repetirlo muchas veces y mirar si queda hundido', 'Probar todos los materiales con la misma fuerza'], 'Se busca elasticidad y se compara en las mismas condiciones.', 'analizar')],
}
E3 = [
 [1, MC('Una máquina empuja goma blanda por una abertura en forma de letra D. ¿Cómo es la pieza que sale?', ['Larga y con corte en forma de D', 'Hueca y poco profunda como un plato', 'Un montón de bolitas sueltas'], 'Larga y con corte en forma de D', 'La abertura define el corte.')],
 [1, KW('Explicá en qué se diferencian la extrusión y el termoformado.', 'Pensá con qué empieza cada una y qué forma sale.', [['matriz', 'abertura', 'empuj*'], ['lámina', 'lamina', 'molde', 'aspira*'], ['larg*', 'continu*', 'huec*']], 2, 'Una empuja material por una matriz; la otra moldea una lámina caliente sobre un molde.', 'analizar')],
 [1, SA('¿Cómo se llama la pieza con una abertura que le da la figura del corte a lo que se extruye?', ['matriz', 'la matriz', 'una matriz'], 'Es la matriz.', 'recordar')],
 [2, CLA('Clasificá cada encargo.', ['Torneado', 'Molienda'], [('Un bolo de madera para jugar', 'Torneado'), ('Café de cebada en polvo', 'Molienda'), ('Un rodillo de metal para una prensa', 'Torneado'), ('Alimento en grano partido más chico para pollitos', 'Molienda')], 'Pieza redonda o partículas más chicas.')],
 [2, MC('Dos máquinas tienen partes que giran. En la primera gira un cilindro de madera y se le sacan virutas. En la segunda giran dos rodillos que aplastan semillas. ¿Qué es cada una?', ['La primera tornea y la segunda muele', 'La primera muele y la segunda tornea', 'Las dos tornean porque giran'], 'La primera tornea y la segunda muele', 'Importa qué le pasa al material.', 'analizar')],
 [2, TF('La molienda sirve para obtener una pieza entera y redonda a partir de un bloque.', 'Falso', 'La molienda achica el tamaño; la pieza redonda se logra torneando.', 'aplicar')],
 [3, UNI('Uní cada propiedad con la prueba que sirve para observarla.', [('Dureza', 'Intentar rayarlo'), ('Fragilidad', 'Ver si un golpe lo parte sin deformarlo'), ('Elasticidad', 'Estirarlo, soltarlo y ver que vuelve'), ('Plasticidad', 'Apretarlo y ver que conserva la marca')], 'Cada propiedad se observa de una manera.', 'aplicar')],
 [3, MC('Un material se quiebra si se lo intenta doblar en frío, pero se vuelve blando con calor. Hay que curvarlo. ¿Qué conviene?', ['Calentarlo de manera segura antes de darle forma', 'Doblarlo en frío con más fuerza', 'Molerlo y después doblar el polvo'], 'Calentarlo de manera segura antes de darle forma', 'El calor cambia cómo se comporta.', 'aplicar')],
 [3, SA('Una tira se estira cuando la tiramos y vuelve a su largo cuando la soltamos. ¿Qué propiedad muestra?', ['elasticidad', 'la elasticidad', 'es elástica', 'es elastica', 'elástica', 'elastica', 'elástico', 'elastico'], 'Muestra elasticidad.')],
 [4, MS('Antes de comprar un rollo de tela, ¿qué comprobaciones forman parte del control?', ['Que no tenga agujeros ni nudos', 'Que mida el ancho pedido', 'Que el color sea parejo', 'Que el vendedor sea simpático', 'Que el cartel del local sea grande'], ['Que no tenga agujeros ni nudos', 'Que mida el ancho pedido', 'Que el color sea parejo'], 'Se controlan el tejido, las medidas y el color.', 'aplicar')],
 [4, KW('En un taller revisan 10 pares de guantes y recién después discuten cuántas fallas van a aceptar. Explicá cuál es el error.', 'Pensá cuándo se escribe la regla para aprobar.', [['criterio', 'regla', 'condici*'], ['antes', 'primero', 'de antemano', 'previ*']], 2, 'El criterio se tiene que fijar antes de ver los resultados.', 'error')],
 [4, ORD('Ordená el control de un lote de carretes de hilo.', ['Definir cuánto tiene que resistir', 'Tomar carretes de distintos lugares', 'Probar el hilo de cada carrete elegido', 'Registrar los resultados', 'Decidir si el lote sale'], 'La decisión se toma con los datos registrados.')],
 [4, MC('Una muestra aprobó el control. ¿Qué se puede afirmar sobre el resto del lote?', ['Se puede aceptar según el criterio, aunque podría haber alguna falla suelta', 'Seguro no hay ni un solo producto fallado', 'No se puede tomar ninguna decisión'], 'Se puede aceptar según el criterio, aunque podría haber alguna falla suelta', 'Una muestra permite decidir, pero no asegura todo.', 'analizar')],
]

# =====================================================================================================
# MISIÓN 4
# =====================================================================================================
L4 = {}
L4['1'] = {'temas': [
 T('Seres vivos diminutos que trabajan',
   m('esquema', items=[{'nombre': 'Quiénes trabajan', 'raiz': 'Microorganismos útiles en los alimentos', 'ramas': [['Levaduras', ['pan', 'pizza'], 'Son hongos microscópicos que participan en las masas que se inflan.'], ['Bacterias lácticas', ['yogur', 'queso'], 'Producen ácido láctico a partir de azúcares, por ejemplo los de la leche.'], ['Qué hacen los dos', ['fermentar'], 'Consumen azúcares y producen sustancias distintas.']]}]),
   eleg('Elegí la respuesta sobre los microorganismos.', [
     ('¿Qué es un microorganismo?', ['Un ser vivo tan chico que se ve con microscopio', 'Una máquina muy pequeña', 'Un polvo sin vida que se agrega al final'], 'Está vivo.'),
     ('Durante la fermentación, ¿qué hacen los microorganismos?', ['Consumen azúcares y producen otras sustancias', 'Se quedan quietos sin cambiar nada', 'Enfrían el alimento como una heladera'], 'Pensá qué consumen.'),
     ('¿Cuál de estas frases es correcta?', ['Hay microorganismos útiles y otros que dañan', 'Todos los microorganismos enferman', 'Ningún microorganismo sirve para hacer comida'], 'No son todos iguales.')]),
   ('Fermentación', 'La fermentación es un proceso en el que ciertos microorganismos consumen azúcares y producen otras sustancias que transforman el alimento.'),
   'Las levaduras y algunas bacterias son seres vivos que no vemos a simple vista. Cuando las usamos a propósito para elaborar un alimento, forman parte de un proceso tecnológico que hay que organizar y cuidar.',
   ['Están vivos: necesitan condiciones adecuadas para trabajar.', 'Algunos son útiles y otros pueden enfermar o arruinar la comida.', 'Error típico: pensar que todo microorganismo es dañino.']),
 T('Levaduras y bacterias lácticas',
   m('cadena_viva', p=[{'rot': 'LEVADURAS', 'r': [['🍕', 'masa de pizza'], ['🔬', 'levaduras']], 't': 'Primer caso: una <b>masa de pizza</b> con <b>levaduras</b>.'}, {'rot': 'LEVADURAS', 'r': [['🍕', 'masa de pizza'], ['🔬', 'levaduras'], ['🫧', 'dióxido de carbono'], ['⬆️', 'la masa se infla']], 't': 'Producen <b>dióxido de carbono</b>. El gas queda atrapado y la masa se infla. En algunas bebidas para adultos, como la cerveza o el vino, las levaduras producen además <b>alcohol</b>.'}, {'rot': 'BACTERIAS LÁCTICAS', 'r': [['🥛', 'leche'], ['🦠', 'bacterias lácticas']], 't': 'Segundo caso: leche con <b>bacterias lácticas</b> elegidas.'}, {'rot': 'BACTERIAS LÁCTICAS', 'r': [['🥛', 'leche'], ['🦠', 'bacterias lácticas'], ['🧪', 'ácido láctico'], ['🥣', 'leche cultivada']], 't': 'Producen <b>ácido láctico</b>: la leche se espesa y toma sabor ácido. Pasa en el yogur y en otras leches cultivadas.'}, {'rot': 'BACTERIAS LÁCTICAS', 'r': [['🥬', 'repollo y sal'], ['🦠', 'bacterias lácticas'], ['🫙', 'chucrut']], 't': 'En el <b>chucrut</b>, el ácido láctico ayuda a <b>conservar</b> el repollo. También intervienen en muchos quesos.'}]),
   unir('Uní cada elemento con lo que le corresponde.', [['Levaduras en una masa', 'Dióxido de carbono que la infla'], ['Bacterias en la leche', 'Ácido láctico que la espesa'], ['Chucrut', 'Repollo conservado']], [['Pan casero', 'Trabajan levaduras'], ['Yogur natural', 'Trabajan bacterias lácticas'], ['Bebidas como la cerveza', 'Se forman alcohol y gas']]),
   ('Dos grupos útiles', 'Las levaduras producen dióxido de carbono, y a veces alcohol, mientras que las bacterias lácticas producen principalmente ácido láctico.'),
   'Saber qué produce cada grupo permite explicar los cambios que se ven. Los huecos de una miga se deben al gas que quedó atrapado, y el sabor ácido de una leche cultivada se debe al ácido que se fue formando.',
   ['Masa que se infla: gas de las levaduras.', 'Leche espesa y ácida: ácido de las bacterias lácticas.', 'El queso necesita además otros pasos de elaboración.']),
 T('Condiciones para que funcione',
   m('biotecnologia', modo='alimentos', desde=3, hasta=6),
   eleg('Mirá el caso y elegí qué condición falla.', [
     ('Una masa con levaduras quedó toda la tarde en la heladera y casi no creció.', ['La temperatura: el frío las vuelve lentas', 'La higiene: faltaron microbios', 'El tiempo: no pasó ni un minuto'], 'Pensá dónde estuvo.'),
     ('Alguien agregó las levaduras a un líquido hirviendo y la masa nunca creció.', ['La temperatura: tanto calor las mata', 'El alimento: sobraba espacio', 'El tiempo: esperó demasiado poco'], 'El líquido hervía.'),
     ('Se usaron un frasco y una cuchara sucios y apareció un olor raro y manchas.', ['La higiene: crecieron microorganismos no deseados', 'La temperatura: siempre fue perfecta', 'El alimento: no había nada que fermentar'], 'Mirá los utensilios.'),
     ('Mezclaron todo y quisieron ver el resultado al instante.', ['El tiempo: la fermentación no es inmediata', 'La higiene: estaba todo limpio', 'La luz: faltaba una lámpara'], 'Es un proceso gradual.')]),
   ('Condiciones de trabajo', 'Los microorganismos útiles necesitan alimento, una temperatura adecuada, tiempo suficiente e higiene para que el proceso salga como se busca.'),
   'Si una condición falla, el resultado cambia. Por eso en las fábricas de alimentos se controla la temperatura, se limpia todo lo que se usa y se registra cuánto tiempo lleva cada tanda antes de seguir.',
   ['Frío: trabajan muy lento; calor excesivo: mueren.', 'Sin alimento, como azúcares, no pueden fermentar.', 'Un alimento con olor o aspecto extraño no se prueba.'])],
 'recuerda': [
  R('Microorganismo', 'Un microorganismo es un ser vivo tan pequeño que hace falta un microscopio para verlo.', 'Una levadura.'),
  R('Fermentación', 'En la fermentación, los microorganismos consumen azúcares y producen otras sustancias que cambian el alimento.', 'La masa se infla.'),
  R('Productos', 'Las levaduras producen dióxido de carbono y las bacterias lácticas producen sobre todo ácido láctico.', 'Gas en la masa.'),
  R('Condiciones', 'El proceso necesita alimento, temperatura adecuada, tiempo e higiene para que salga bien.', 'El frío lo hace lento.')]}

L4['2'] = {'temas': [
 T('Microorganismos que ayudan a las plantas',
   m('esquema', items=[{'nombre': 'En el suelo', 'raiz': 'Microorganismos que ayudan al cultivo', 'ramas': [['Rizobios', ['raíces de legumbres', 'alfalfa', 'arvejas'], 'Toman nitrógeno del aire y se lo acercan a la planta.'], ['Biofertilizantes', ['suelo', 'raíces'], 'Son productos con microorganismos que mejoran la nutrición de las plantas.'], ['Qué se gana', ['menos fertilizante químico'], 'Puede hacer falta agregar menos nutrientes fabricados.']]}]),
   eleg('Elegí la respuesta correcta.', [
     ('Un productor siembra arvejas. ¿Qué pueden aportar los rizobios en sus raíces?', ['Nitrógeno tomado del aire', 'Agua de lluvia', 'Sombra para las hojas'], 'Pensá qué nutriente toman.'),
     ('¿En qué plantas viven los rizobios de este ejemplo?', ['En las legumbres, como la alfalfa', 'En cualquier objeto del campo', 'En las máquinas cosechadoras'], 'Es un grupo de plantas.'),
     ('¿Qué es un biofertilizante?', ['Un producto con microorganismos que ayudan a nutrir las plantas', 'Un veneno contra todos los insectos', 'Una herramienta para cavar'], 'Tiene seres vivos útiles.')]),
   ('Rizobios', 'Los rizobios son bacterias que viven en las raíces de las legumbres y transforman nitrógeno del aire en una forma que la planta aprovecha.'),
   'Las plantas necesitan nitrógeno para crecer y no pueden usar directamente el que está en el aire. Esta asociación les da una ayuda, y por eso permite reducir una parte del fertilizante químico en esos cultivos.',
   ['La planta y las bacterias se benefician mutuamente.', 'Los biofertilizantes llevan microorganismos útiles al cultivo.', 'No reemplazan siempre todo el cuidado del suelo.']),
 T('Control biológico de plagas',
   m('control_biologico'), m('control_biologico_x'),
   ('Control biológico', 'El control biológico consiste en usar seres vivos, como insectos o microorganismos, para disminuir una plaga que daña un cultivo.'),
   'También hay microorganismos que sirven para esto: por ejemplo, la bacteria Bacillus thuringiensis enferma a ciertas orugas. Antes de aplicar cualquier ser vivo se estudia a qué organismos afecta y cómo usarlo.',
   ['Puede ayudar a usar menos productos químicos.', 'Suele actuar sobre algunos organismos y no sobre todos.', 'Error típico: creer que consiste en tirar un veneno cualquiera.']),
 T('Ensilado y probióticos para el ganado',
   m('silo_forraje'),
   ordena('Ordená cómo se hace un ensilado.', ['Cortar y picar el forraje', 'Cargarlo en el depósito', 'Apretarlo para sacar el aire', 'Cerrarlo bien', 'Dejar que las bacterias lácticas fermenten'], ['Picar pasto fresco', 'Amontonarlo en el silo', 'Compactarlo con peso', 'Taparlo para que no entre aire', 'Esperar la fermentación']),
   ('Ensilado', 'El ensilado es un método que conserva forraje picado en un lugar cerrado y sin aire, gracias a la fermentación de bacterias lácticas.'),
   'Así los animales tienen alimento en las épocas en que falta pasto fresco. En la ganadería hay además probióticos, que son microorganismos vivos agregados a la alimentación para ayudar a la digestión de los animales.',
   ['No es pasto secado al sol: se guarda húmedo y tapado.', 'Si entra aire, el forraje puede echarse a perder.', 'Un probiótico animal ayuda a la digestión del ganado.'])],
 'recuerda': [
  R('Rizobios', 'Los rizobios son bacterias de las raíces de las legumbres que les acercan nitrógeno tomado del aire.', 'Raíces de alfalfa.'),
  R('Control biológico', 'El control biológico usa seres vivos para disminuir una plaga que está dañando un cultivo.', 'Vaquitas contra pulgones.'),
  R('Ensilado', 'El ensilado conserva forraje picado, apretado y tapado gracias a la fermentación de bacterias lácticas.', 'Comida para el invierno.'),
  R('Biofertilizante y probiótico', 'Un biofertilizante ayuda a nutrir las plantas y un probiótico animal ayuda a la digestión del ganado.', 'Suelo y animales.')]}

L4['3'] = {'temas': [
 T('Compostaje: descomponer con aire',
   m('compostera'), m('compostera_x'),
   ('Compostaje', 'El compostaje es la descomposición controlada de residuos orgánicos, con oxígeno y microorganismos, para obtener un abono llamado compost.'),
   'Residuos orgánicos son los restos que vienen de seres vivos, como cáscaras u hojas. Para que los microorganismos trabajen hacen falta aire, humedad moderada y una mezcla de restos húmedos con restos secos.',
   ['Sin aire suficiente suele aparecer mal olor.', 'Seco por completo, el proceso casi se frena.', 'No se ponen plásticos, vidrios ni metales.']),
 T('Biodigestor: descomponer sin aire',
   m('biodigestor'), m('biodigestor_x'),
   ('Biodigestor', 'Un biodigestor es un recipiente cerrado donde microorganismos descomponen residuos orgánicos sin oxígeno y se obtienen biogás y abono.'),
   'La diferencia principal con el compostaje está en el oxígeno. El biogás tiene metano y se puede usar como combustible para cocinar o producir energía, pero como es inflamable la instalación exige controles.',
   ['Compostaje: con oxígeno; biodigestor: sin oxígeno.', 'El biodigestor entrega gas, además de material para abonar.', 'El metano obliga a evitar y revisar las fugas.']),
 T('Limpiar el agua con ayuda de microorganismos',
   m('depuradora'),
   ordena('Ordená las etapas de la planta depuradora del ejemplo.', ['Las rejas frenan los objetos grandes', 'En un reposo baja parte de la suciedad', 'En un tanque con aire trabajan los microorganismos', 'En otro reposo los microorganismos bajan al fondo'], ['Entra el agua y se retienen trapos y plásticos', 'El agua se queda quieta y decanta', 'Se agrega aire y los microorganismos consumen materia orgánica', 'Se separan del agua los microorganismos agrupados']),
   ('Depuración', 'La depuración trata el agua de las cloacas en varias etapas, y en una de ellas los microorganismos consumen la materia orgánica que contiene.'),
   'Así el agua que vuelve a un río contamina mucho menos que la que entró. Según para qué se la quiera usar después, puede necesitar más tratamientos y análisis, y nunca se la toma solo porque se vea transparente.',
   ['Las primeras etapas separan lo que se puede retener o decantar.', 'En el ejemplo, un tanque con aire ayuda a los microorganismos.', 'Que se vea clara no significa que sea potable.'])],
 'recuerda': [
  R('Compostaje', 'El compostaje descompone restos orgánicos con oxígeno y microorganismos y produce un abono llamado compost.', 'Cáscaras y hojas secas.'),
  R('Biodigestor', 'El biodigestor trabaja cerrado y sin oxígeno, y de él se obtienen biogás y material para abonar.', 'Un tanque con estiércol.'),
  R('Metano', 'El metano es el componente inflamable del biogás, que sirve de combustible y exige evitar fugas.', 'Cocinar con biogás.'),
  R('Depuradora', 'Una depuradora limpia el agua cloacal por etapas y usa microorganismos que consumen materia orgánica.', 'Tanque con aire.')]}

L4['4'] = {'temas': [
 T('Ventajas y riesgos, los dos lados',
   m('ventajas_riesgos', caso='Un club quiere elaborar yogur para vender en su feria.', items=[['v', 'alimento distinto hecho en el club', 'Una <b>ventaja</b> es lo bueno que el proceso permite lograr.'], ['r', 'puede contaminarse', 'Un <b>riesgo</b> es algo malo que podría pasar: que crezcan microorganismos dañinos.'], ['v', 'proceso conocido y repetible', 'Otra ventaja: con las mismas condiciones se puede repetir.'], ['r', 'lleva horas y controlar la temperatura', 'También hay <b>dificultades</b>: es lento y pide equipamiento.']], fin=['⚖️ Con los dos lados a la vista recién se puede pensar en la decisión.', 'Mirar solo las ventajas lleva a decisiones flojas.']),
   clas('¿Es una ventaja o un riesgo del proceso?', ['Ventaja', 'Riesgo'], [['Convertir restos de poda en abono', 0], ['Obtener un combustible a partir de estiércol', 0], ['Necesitar menos productos químicos contra una plaga', 0], ['Elaborar alimentos con otro sabor y textura', 0], ['Una pérdida de gas cerca de una llama', 1], ['Que crezcan microbios dañinos en un queso', 1], ['Olores fuertes en una compostera descuidada', 1], ['Que el resultado tarde más de lo esperado', 1]]),
   ('Ventajas y riesgos', 'Una ventaja es un beneficio que ofrece el proceso, y un riesgo es un daño o problema que podría ocurrir si algo sale mal.'),
   'Los procesos con seres vivos permiten aprovechar residuos, reducir algunos productos químicos, obtener energía y elaborar alimentos. A la vez pueden fallar: hay contaminación, fugas, demoras o malos olores.',
   ['Anotá siempre las dos columnas.', 'Un riesgo no obliga a descartar: pide pensar cómo prevenirlo.', 'Error típico: mirar solamente lo bueno.']),
 T('Un cuidado para cada riesgo',
   m('versiones', rotulo='Plan de cuidados', items=[
     {'nombre': 'Quesería', 'texto': '{{Riesgo: crecen microbios dañinos.|Primero se nombra qué puede salir mal.}} → {{Cuidado: lavar manos y utensilios y seguir las normas sanitarias.|La higiene previene la contaminación.}} {{Control: anotar la temperatura de cada tanda.|Así se sabe si se cumplió.}}'},
     {'nombre': 'Biodigestor', 'texto': '{{Riesgo: se escapa gas inflamable.|El problema es la fuga.}} → {{Cuidado: revisar caños y uniones con personal preparado.|Se previene antes de que pase.}} {{Control: una planilla con la fecha de cada revisión.|Queda registrado quién revisó.}}'}]),
   unir('Uní cada riesgo con el cuidado que ayuda a prevenirlo.', [['Contaminación de un alimento', 'Higiene y normas sanitarias'], ['Fuga de biogás', 'Revisar la instalación'], ['Mal olor en el compost', 'Controlar aire y humedad']], [['Los microorganismos útiles mueren de calor', 'Controlar la temperatura'], ['Nadie sabe si se revisó el tanque', 'Anotar cada revisión'], ['Alguien usa utensilios sucios', 'Lavarlos antes de empezar']]),
   ('Cuidado', 'Un cuidado es una acción concreta que se hace para prevenir un riesgo o para mantener a los microorganismos útiles en buenas condiciones.'),
   'Un buen plan une cada riesgo con una acción y con una forma de comprobar que se hizo. Algunas tareas, como revisar una instalación de gas, las tiene que realizar una persona preparada y no cualquiera.',
   ['Higiene contra la contaminación.', 'Temperatura y humedad controladas para los microorganismos útiles.', 'Revisión de instalaciones contra las fugas.']),
 T('Decidir comparando',
   m('matriz_decision', caso={'alts': [['🍂', 'compostar'], ['🛢️', 'biodigestor'], ['🚛', 'tirar todo']], 'crit': ['Aprovecha las ramas y hojas de la plaza', 'Costo de empezar', 'Facilidad de cuidado', 'Riesgo bajo'], 'pts': [[3, 2, 1], [3, 1, 2], [2, 1, 3], [3, 1, 2]]}),
   m('matriz_decision_x', crit=['Beneficio', 'Facilidad de cuidado', 'Costo (3 = más barato)'], alts=[[['🌿', 'plan verde'], ['🌻', 'plan sol'], ['🌊', 'plan río']], [['🍎', 'plan manzana'], ['🍐', 'plan pera'], ['🍇', 'plan uva']]]),
   ('Decisión', 'Decidir sobre un proceso es comparar alternativas con los mismos criterios, teniendo en cuenta ventajas, riesgos y los cuidados que exige cada una.'),
   'No hay un proceso que convenga siempre. Depende de qué se necesita, qué residuos hay, el lugar, el dinero, el tiempo y las personas que puedan cuidarlo. Por eso la elección se explica con datos del caso concreto.',
   ['Mismos criterios para todas las opciones.', 'Contá también el cuidado que habrá que sostener.', 'Si falta un dato importante, se averigua antes de decidir.'])],
 'recuerda': [
  R('Ventajas', 'Las ventajas son beneficios del proceso, como aprovechar residuos, obtener energía o elaborar alimentos.', 'Abono con restos de poda.'),
  R('Riesgos', 'Los riesgos son problemas que podrían ocurrir, como contaminación, fugas de gas, demoras o mal olor.', 'Una fuga de biogás.'),
  R('Cuidados', 'Los cuidados son acciones como mantener la higiene, controlar condiciones, revisar instalaciones y cumplir normas.', 'Revisar las uniones.'),
  R('Decidir', 'Para decidir se comparan las alternativas con ventajas, riesgos y cuidados según cada caso.', 'Depende del lugar y el costo.')]}

A4 = {
'1': [
 CLA('[[esquema]] ¿Qué grupo de microorganismos protagoniza cada cambio?', ['Levaduras', 'Bacterias lácticas'], [('La masa de unas medialunas se infla', 'Levaduras'), ('La leche se vuelve espesa y ácida', 'Bacterias lácticas'), ('La miga de un pan dulce queda llena de huecos', 'Levaduras'), ('Unos pepinos en salmuera se ponen ácidos al fermentar', 'Bacterias lácticas')], 'Gas en las masas; ácido láctico en lácteos y verduras fermentadas.'),
 MC('[[comparar]] Dos tazones tienen la misma masa con levaduras. El A quedó una hora en un lugar templado y creció mucho. El B quedó una hora en la heladera y creció muy poco. ¿Qué explica la diferencia?', ['La temperatura', 'La cantidad de masa', 'El tiempo de espera'], 'La temperatura', 'Todo fue igual menos la temperatura.', 'analizar'),
 LIN('[[error]] Revisá las instrucciones para hacer una masa y tocá la línea equivocada.', ['Lavarse las manos y usar un bol limpio.', 'Mezclar harina, azúcar y agua tibia.', 'Hervir las levaduras antes de agregarlas.', 'Dejar reposar la masa un rato.'], [2], 'El calor de la ebullición mata las levaduras.'),
 SA('En una fábrica, unas bacterias hacen que la leche se espese y tome gusto ácido. ¿Qué ácido producen?', ['ácido láctico', 'acido lactico', 'láctico', 'lactico', 'el ácido láctico', 'el acido lactico', 'ácido lactico', 'acido láctico'], 'Producen ácido láctico.')],
'2': [
 UNI('[[causas]] Uní cada necesidad del campo con la ayuda que corresponde.', [('Acercar nitrógeno a un cultivo de lentejas', 'Rizobios'), ('Frenar una plaga usando un ser vivo', 'Control biológico'), ('Guardar forraje para el invierno', 'Ensilado'), ('Ayudar a la digestión de los terneros', 'Probiótico animal')], 'Cada uso resuelve un problema distinto.', 'analizar'),
 MC('[[comparar]] Una huerta tiene una plaga. Opción 1: soltar un insecto estudiado que come solo a esa plaga y tarda semanas. Opción 2: un químico rápido que mata también a las abejas. Quieren cuidar a las abejas. ¿Cuál conviene según ese criterio?', ['La opción 1', 'La opción 2', 'Las dos las cuidan igual'], 'La opción 1', 'No afecta a las abejas, aunque es más lenta.', 'analizar'),
 ORD('[[etapas]] Un tambo prepara reserva de alimento. Ordená.', ['Cortar y picar el pasto', 'Llevarlo al silo y compactarlo', 'Taparlo sin dejar entrar aire', 'Esperar mientras fermenta', 'Revisar su estado antes de darlo a las vacas'], 'Se prepara, se encierra, fermenta y se revisa.'),
 KW('Mora dice que los rizobios sirven porque comen las plagas de la alfalfa. Corregila.', 'Pensá dónde viven y qué le aportan a la planta.', [['nitrógeno', 'nitrogeno'], ['raíz', 'raiz', 'raíces', 'raices'], ['aire', 'nutr*', 'fertiliz*', 'crece*']], 2, 'Viven en las raíces y acercan nitrógeno del aire; no se usan contra plagas.', 'error')],
'3': [
 UNI('[[causas]] Uní cada situación con el tratamiento que se está usando.', [('Un cajón ventilado con yerba usada y hojas secas que se mezclan', 'Compostaje'), ('Un tanque cerrado con estiércol que entrega gas', 'Biodigestor'), ('Una planta que trata el agua de las cloacas por etapas', 'Depuración')], 'Se reconoce por las condiciones y por lo que se obtiene.', 'analizar'),
 MC('Una chacra quiere combustible para una cocina y tiene estiércol todos los días. ¿Qué tratamiento le da gas?', ['El biodigestor', 'El compostaje', 'Las rejas de una depuradora'], 'El biodigestor', 'Trabaja sin oxígeno y produce biogás.', 'aplicar'),
 LIN('[[error]] Revisá el cartel de una compostera y tocá la línea equivocada.', ['Alternar restos húmedos con hojas secas.', 'Mezclar cada tanto para que entre aire.', 'Cerrarla sin ninguna entrada de aire.', 'Agregar material seco si queda empapada.'], [2], 'El compostaje necesita oxígeno.'),
 SA('En una planta que limpia agua cloacal, ¿qué seres vivos consumen la materia orgánica en el tanque con aire?', ['microorganismos', 'los microorganismos', 'bacterias', 'las bacterias', 'microbios', 'los microbios'], 'Son microorganismos, como las bacterias.')],
'4': [
 CLA('[[esquema]] Un comedor evalúa compostar. Clasificá cada anotación.', ['Ventaja', 'Riesgo', 'Cuidado'], [('Menos restos van a la basura', 'Ventaja'), ('Puede haber mal olor si falta aire', 'Riesgo'), ('Mezclar y controlar la humedad cada semana', 'Cuidado'), ('Se obtiene abono para los canteros', 'Ventaja')], 'Beneficio, problema posible y acción para prevenirlo.'),
 MC('[[comparar]] Una cooperativa compara dos planes para hacer queso. El plan A registra temperaturas y limpia los equipos. El plan B no anota nada y limpia cuando hay tiempo. ¿Cuál reduce más el riesgo?', ['El plan A', 'El plan B', 'Los dos por igual'], 'El plan A', 'Controla las condiciones y la higiene.', 'analizar'),
 KW('Teo dice: «El biodigestor aprovecha residuos, así que hay que instalarlo siempre». Explicá qué le falta pensar.', 'Pensá en riesgos, cuidados y en las condiciones del lugar.', [['riesgo*', 'fuga*', 'inflamable', 'peligr*'], ['cuidado*', 'control*', 'revis*', 'manten*'], ['cost*', 'plata', 'lugar', 'espacio', 'tiempo', 'depende', 'necesi*']], 2, 'Hay que comparar ventajas, riesgos, cuidados, costo, lugar y tiempo.', 'error'),
 MS('Un barrio quiere producir biogás. ¿Qué acciones ayudan a prevenir accidentes?', ['Revisar caños y uniones periódicamente', 'Pedir que lo instale personal preparado', 'No acercar llamas a una posible pérdida', 'Buscar pérdidas con un encendedor', 'Tapar las revisiones pendientes'], ['Revisar caños y uniones periódicamente', 'Pedir que lo instale personal preparado', 'No acercar llamas a una posible pérdida'], 'El metano es inflamable: se previenen y se controlan las fugas.', 'aplicar')],
'5': [
 CLA('[[esquema]] ¿El proceso usa oxígeno o trabaja sin oxígeno, según lo que viste?', ['Con oxígeno', 'Sin oxígeno'], [('Compostaje en un cajón ventilado', 'Con oxígeno'), ('Biodigestor cerrado', 'Sin oxígeno'), ('Forraje bien tapado en un silo', 'Sin oxígeno'), ('Tanque con aire de la depuradora', 'Con oxígeno')], 'El aire es una condición que cambia de un proceso a otro.', 'analizar'),
 UNI('[[causas]] Uní cada microorganismo o grupo con un uso.', [('Levaduras', 'Inflar la masa'), ('Rizobios', 'Acercar nitrógeno a legumbres'), ('Bacterias lácticas', 'Conservar forraje ensilado'), ('Microorganismos del biodigestor', 'Producir biogás')], 'Cada grupo hace un trabajo diferente.'),
 ORD('[[etapas]] Una escuela piensa un proyecto con compost. Ordená.', ['Ver qué residuos hay y qué se necesita', 'Comparar alternativas con ventajas y riesgos', 'Elegir y escribir los cuidados', 'Armar la compostera', 'Controlar olor y humedad y registrar'], 'Primero se analiza y decide; después se hace y se controla.'),
 MC('Una masa con levaduras no creció. Se usó agua muy caliente, todo estaba limpio y había azúcar. ¿Qué conviene cambiar en la próxima prueba?', ['Usar agua tibia en lugar de muy caliente', 'Quitar el azúcar', 'No dejarla reposar nada'], 'Usar agua tibia en lugar de muy caliente', 'Se corrige la condición que falló.', 'aplicar')],
}
E4 = [
 [1, SA('¿Cómo se llama el proceso en el que las levaduras consumen azúcares y producen otras sustancias?', ['fermentación', 'fermentacion', 'la fermentación', 'la fermentacion'], 'Es la fermentación.', 'recordar')],
 [1, KW('Explicá por qué una masa con levaduras aumenta de tamaño y queda con huecos.', 'Pensá qué consumen las levaduras y qué producen.', [['gas', 'dióxido', 'dioxido', 'co2'], ['levadura*', 'ferment*'], ['atrap*', 'adentro', 'infla*', 'burbuja*', 'azúcar*', 'azucar*']], 2, 'Las levaduras producen dióxido de carbono, que queda atrapado.', 'aplicar')],
 [1, MC('Dos frascos de leche con las mismas bacterias esperaron las mismas horas. Uno se preparó con utensilios limpios y otro con utensilios sucios. ¿Qué riesgo es mayor en el segundo?', ['Que crezcan microorganismos no deseados', 'Que desaparezca el azúcar al instante', 'Que la leche se convierta en gas combustible'], 'Que crezcan microorganismos no deseados', 'La higiene previene la contaminación.', 'analizar')],
 [2, CLA('¿Cada situación es de la agricultura o de la ganadería?', ['Agricultura', 'Ganadería'], [('Rizobios en un cultivo de garbanzos', 'Agricultura'), ('Ensilado para alimentar vacas', 'Ganadería'), ('Probiótico en la comida de los cabritos', 'Ganadería'), ('Insectos benéficos en un invernadero de tomates', 'Agricultura')], 'Se mira si ayuda a cultivos o a animales.')],
 [2, MC('En un invernadero cuentan 40 insectos plaga por planta antes de soltar a sus enemigos naturales y 6 tres semanas después. ¿Qué indica el registro?', ['La plaga disminuyó', 'La plaga aumentó', 'No se puede comparar nada'], 'La plaga disminuyó', 'Se compara el conteo de antes y el de después.', 'analizar')],
 [2, TF('Para hacer ensilado hay que dejar el forraje destapado para que entre mucho aire.', 'Falso', 'El ensilado se compacta y se tapa sin aire.', 'aplicar')],
 [3, UNI('Uní cada proceso con lo que se busca obtener.', [('Compostaje', 'Un abono sólido llamado compost'), ('Biodigestor', 'Biogás además de abono'), ('Depuración', 'Agua que contamine mucho menos')], 'Cada tratamiento tiene un resultado.')],
 [3, KW('Una compostera está empapada y huele mal. Proponé cómo corregirla y explicá por qué.', 'Pensá en el aire y la humedad.', [['seco*', 'seca*', 'hojas', 'cartón', 'carton'], ['aire', 'oxígeno', 'oxigeno', 'mezcl*', 'remov*', 'ventil*', 'agujer*']], 2, 'Agregar material seco y airear: faltaba oxígeno por el exceso de agua.', 'aplicar')],
 [3, MC('¿Cuál es la diferencia principal entre las condiciones del compostaje y las del biodigestor?', ['El compostaje usa oxígeno y el biodigestor trabaja sin él', 'El compostaje usa microorganismos y el biodigestor no', 'El biodigestor necesita estar destapado'], 'El compostaje usa oxígeno y el biodigestor trabaja sin él', 'Los dos usan microorganismos; cambia el oxígeno.', 'analizar')],
 [4, MS('Una familia va a hacer yogur en casa con una persona adulta. ¿Qué cuidados corresponden?', ['Lavar manos y utensilios', 'Respetar la temperatura indicada', 'Descartar el preparado si tiene olor o aspecto extraño', 'Probarlo aunque tenga manchas raras', 'Usar el frasco sin lavar'], ['Lavar manos y utensilios', 'Respetar la temperatura indicada', 'Descartar el preparado si tiene olor o aspecto extraño'], 'Higiene, temperatura y no consumir lo que se ve mal.', 'aplicar')],
 [4, MC('Un pueblo compara dos tratamientos. Uno cuesta menos y lo pueden cuidar los vecinos; el otro da gas pero exige personal preparado que hoy no tienen. Quieren empezar este mes sin ese personal. ¿Qué decisión está mejor fundada?', ['Empezar por el que pueden cuidar de forma segura', 'Elegir el del gas y no revisarlo', 'Elegir cualquiera sin mirar los cuidados'], 'Empezar por el que pueden cuidar de forma segura', 'La decisión depende de las condiciones del lugar.', 'analizar')],
 [4, ORD('Ordená cómo tomar una decisión sobre un proceso con seres vivos.', ['Definir qué se necesita', 'Buscar alternativas', 'Anotar ventajas, riesgos y cuidados de cada una', 'Compararlas con los mismos criterios', 'Elegir y justificar'], 'La elección llega después de comparar.')],
 [4, KW('Un folleto sobre un biodigestor solo dice: «Da gas gratis». Explicá qué información falta para decidir bien.', 'Pensá en lo que puede salir mal y en lo que hay que hacer.', [['riesgo*', 'fuga*', 'inflamable', 'peligr*'], ['cuidado*', 'control*', 'revis*', 'manten*'], ['cost*', 'precio', 'plata', 'lugar', 'espacio', 'invers*']], 2, 'Faltan riesgos, cuidados y costos.', 'error')],
]

TOD2 = {3: (L3, A3, E3), 4: (L4, A4, E4)}
if __name__ == '__main__':
    for n in ([int(x) for x in sys.argv[1:]] or [3, 4]):
        L, A, E = TOD2[n]
        print('=== MISIÓN', n)
        guardar(os.path.join(RAIZ, f'contenido/tecnologia-1/mision-{n}/mision-{n}.json'), ajustes=ajustar(L, A, E))
