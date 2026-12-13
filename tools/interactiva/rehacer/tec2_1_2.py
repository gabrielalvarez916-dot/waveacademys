# -*- coding: utf-8 -*-
# Tecnología II (Avanzado, Año 2) · Misiones 1 y 2 (COMÚN): lecciones, actividades, examen y carpeta. Misiones nuevas.
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tec1_3_4 import *
OP = lambda modo: m('operaciones_proceso', modo=modo, fijo=True)
ORG = lambda modo: m('organizacion_produccion', modo=modo, fijo=True)
def cadena(nombre, b, entre, fin, ini=None):
    c = {'nombre': nombre, 'b': b, 'entre': entre, 'fin': fin}
    if ini: c['ini'] = ini
    return c
def reco(nombre, ficha, *est): return m('recorrido', items=[{'nombre': nombre, 'ficha': ficha, 'est': [list(e) for e in est]}])
def tabla(nombre, cols, filas, cierre): return m('esquema', items=[{'nombre': nombre, 'cols': cols, 'filas': filas, 'cierre': cierre}])

YOG = cadena('hacer yogur casero', [['calentar', [['m', 'leche'], ['e', 'calor']], []], ['fermentar', [['m', 'fermento'], ['i', 'tiempo']], []], ['enfriar', [['e', 'frío']], [['e', 'calor que sale']]]], ['leche tibia', 'leche cuajada'], 'yogur')
LAD = cadena('hacer jugo en una fábrica', [['lavar', [['m', 'naranjas'], ['m', 'agua']], [['m', 'agua sucia']]], ['exprimir', [['e', 'electricidad']], [['m', 'cáscaras']]], ['envasar', [['m', 'botellas'], ['i', 'medida']], []]], ['fruta limpia', 'jugo'], 'botellas de jugo')

L1 = {}
L1['1'] = {'temas': [
 T('Las cinco operaciones', OP('simbolos'), m('operaciones_proceso_x'),
   ('Proceso productivo', 'Un proceso productivo es una secuencia ordenada de operaciones que convierte insumos en un producto útil para alguien.'),
   'Cuando se mira un proceso de cerca aparecen cinco tipos de paso. Algunos cambian el material y otros solo lo mueven, lo hacen esperar, lo controlan o lo guardan. Distinguirlos ayuda a descubrir dónde se pierde tiempo.',
   ['Transformar cambia el material.', 'Transportar y demorar no lo cambian.', 'Inspeccionar controla y almacenar guarda.']),
 T('Seguir lo que pasa de un paso a otro', m('proceso_en_cadena', caso=LAD), m('proceso_en_cadena_x', caso=LAD),
   ('Operación', 'Una operación es un paso en el que el material cambia de forma, de tamaño o de composición.'),
   'En una fábrica lo que sale de un puesto suele entrar en el siguiente. Además, cada paso puede pedir energía o información y puede dejar restos. Dibujarlo en bloques muestra todo eso de una sola mirada.',
   ['Cada bloque es un paso.', 'La salida de uno entra al otro.', 'También se anotan los restos.']),
 T('Procesos distintos, pasos parecidos', OP('iguales'), clas('¿El paso cambia el material o no lo cambia?', ['Lo cambia', 'No lo cambia'], [['Amasar harina con agua', 0], ['Cortar una tabla de madera', 0], ['Hornear las galletitas', 0], ['Llevar cajas en un carro', 1], ['Contar las piezas guardadas', 1], ['Esperar turno para el horno', 1]]),
   ('Inspección', 'La inspección es el paso en el que se revisa si algo cumple lo esperado, sin transformarlo.'),
   'Hacer harina y preparar tablas parecen trabajos sin nada en común. Sin embargo, en los dos hay que mover, guardar y dividir en partes. Reconocer esa estructura permite aprovechar ideas de un proceso en otro.',
   ['Cambian los materiales.', 'Se repiten muchos pasos.', 'Las ideas pueden viajar entre procesos.'])],
 'recuerda': [
  R('Transformar', 'Transformar es cambiar el material, por ejemplo cortándolo, mezclándolo, doblándolo o cocinándolo.', 'Hornear el pan.'),
  R('Transportar', 'Transportar es mover el material de un lugar a otro sin modificar lo que es.', 'Una cinta con cajas.'),
  R('Demorar', 'Demorar es una espera en la que el material no cambia ni avanza hacia el paso siguiente.', 'Cola frente al horno.'),
  R('Almacenar', 'Almacenar es guardar a propósito hasta que haga falta usar o entregar ese material.', 'Harina en el depósito.')]}
L1['2'] = {'temas': [
 T('Del campo a la mesa', m('rutas_industria'), m('rutas_industria_x'),
   ('Materia prima', 'La materia prima es el material que se obtiene de la naturaleza y se transforma para fabricar otra cosa.'),
   'Muchos alimentos empiezan en el campo, con un cultivo o con la cría de animales. Después pasan por una industria que los limpia, los transforma y los envasa. Cada etapa agrega trabajo antes de llegar a la mesa.',
   ['Agricultura: cultivar y cosechar.', 'Ganadería: criar y cuidar animales.', 'Industria: transformar y envasar.']),
 T('Un proceso alimentario por dentro', m('proceso_en_cadena', caso=YOG), m('proceso_en_cadena_x', caso=YOG),
   ('Insumo', 'Un insumo es todo lo que se necesita para producir, como materiales, energía o ingredientes.'),
   'Para hacer yogur no alcanza con tener leche. Hace falta calor, un fermento, tiempo medido y después frío. Si uno de esos insumos falta o llega en mal momento, el resultado cambia o se echa a perder.',
   ['La materia se transforma.', 'La energía calienta y enfría.', 'La información indica tiempos y medidas.']),
 T('Conservar y trasladar alimentos', m('almacenar_transportar', modo='guardar'), unir('Uní cada producto con la forma de cuidarlo.', [['Leche recién ordeñada', 'tanque con frío'], ['Trigo cosechado', 'silo seco'], ['Agua para la granja', 'cisterna tapada'], ['Tablas recién cortadas', 'depósito ventilado']]),
   ('Cadena de frío', 'La cadena de frío es el cuidado que mantiene un alimento refrigerado en cada tramo hasta que se consume.'),
   'Un alimento puede estar muy bien elaborado y arruinarse después por guardarlo mal. Por eso cada producto pide un recipiente, una temperatura y un transporte adecuados. Cortar el frío aunque sea un rato ya es un riesgo.',
   ['Lo fresco necesita frío.', 'Los granos necesitan sequedad.', 'Los líquidos necesitan envases limpios.'])],
 'recuerda': [
  R('Agricultura', 'La agricultura es la producción de vegetales mediante la siembra, el cuidado y la cosecha.', 'Cultivar trigo.'),
  R('Ganadería', 'La ganadería es la cría de animales para obtener alimentos, fibras y otros materiales.', 'Ordeñar en un tambo.'),
  R('Envasar', 'Envasar es colocar el producto en un recipiente que lo proteja e informe qué contiene.', 'Un pote con fecha.'),
  R('Frío', 'El frío frena el desarrollo de microorganismos y por eso conserva muchos alimentos frescos.', 'Camión refrigerado.')]}
L1['3'] = {'temas': [
 T('Un evento también tiene entradas y salidas', reco('Organizar la feria del curso', '🎪', ['Objetivo', '🎯', 'acordar para qué se hace y para quién', 'una meta clara'], ['Recursos', '📦', 'juntar mesas, materiales, dinero y personas', 'lo que entra'], ['Tareas', '🛠️', 'armar, atender, cobrar y limpiar', 'la transformación'], ['Cierre', '✅', 'contar lo logrado y anotar mejoras', 'lo que sale']),
   clas('En la feria del curso, ¿es algo que entra o algo que sale?', ['Entra', 'Sale'], [['Las mesas prestadas', 0], ['La harina para las tortas', 0], ['Las horas de trabajo', 0], ['La plata recaudada', 1], ['Los vasos usados', 1], ['Las familias contentas', 1]]),
   ('Evento como proceso', 'Organizar un evento es un proceso porque usa recursos, sigue pasos ordenados y entrega un resultado.'),
   'No solo las fábricas tienen procesos. Una feria, un torneo o un acto necesitan insumos, tareas en orden y controles. Pensarlos así ayuda a no olvidar nada y a corregir a tiempo.',
   ['Entradas: lo que se necesita.', 'Tareas: lo que se hace.', 'Salidas: resultado y residuos.']),
 T('Repartir tareas y medios', ORG('tareas'), eleg('Elegí la mejor decisión de organización.', [('En la feria, una sola persona cobra, cocina y sirve, y se arma fila.', ['Repartir las tres tareas', 'Pedirle que corra más', 'Cerrar el puesto'], 'Cada tarea necesita a alguien.'), ('Hay dos equipos que quieren usar la única mesa larga a la misma hora.', ['Acordar turnos antes del evento', 'Usarla los dos juntos sin hablar', 'Dejar la mesa afuera'], 'El recurso es uno solo.')]),
   ('Recurso', 'Un recurso es algo disponible para hacer una tarea, como personas, tiempo, dinero, herramientas o lugar.'),
   'Organizar es decidir quién hace cada cosa, con qué, dónde y cuándo. A la tarea que más tarda conviene sumarle ayuda. También hay que revisar que las herramientas alcancen y que el lugar sea seguro.',
   ['Quién se hace cargo.', 'Con qué herramientas.', 'Dónde y en qué momento.']),
 T('El tiempo del evento', m('ruta_critica', modo='diagrama'), ordena('Ordená la preparación de un torneo de ajedrez escolar.', ['Acordar la fecha y el lugar', 'Anotar a las personas inscriptas', 'Armar el cruce de partidas', 'Jugar las partidas', 'Entregar los reconocimientos']),
   ('Diagrama de tiempo', 'Un diagrama de tiempo muestra con barras cuándo empieza, cuánto dura y cuándo termina cada una de las tareas.'),
   'Algunas tareas pueden hacerse a la vez y otras tienen que esperar. Los carteles se pintan mientras alguien pide permiso, pero no se pueden colgar antes de pintarlos. Un diagrama deja ver esas esperas antes de que aparezcan.',
   ['Sucesivas: una después de otra.', 'Simultáneas: al mismo tiempo.', 'Dependientes: una espera a la otra.'])],
 'recuerda': [
  R('Entradas', 'Las entradas de un evento son los recursos que hacen falta para poder realizarlo.', 'Mesas y voluntarios.'),
  R('Salidas', 'Las salidas son lo que el evento deja, tanto el resultado buscado como los residuos.', 'Recaudación y basura.'),
  R('Responsable', 'La persona responsable responde por que una tarea se haga bien y a tiempo.', 'Quien cuida la caja.'),
  R('Dependencia', 'Hay dependencia cuando una tarea no puede empezar hasta que otra haya terminado.', 'Colgar tras pintar.')]}
L1['4'] = {'temas': [
 T('Los símbolos del diagrama', tabla('Figuras de un diagrama de flujo', ['Figura', 'Qué indica'], [['Óvalo', 'inicio o fin'], ['Rectángulo', 'una acción'], ['Rombo', 'una pregunta de sí o no'], ['Flecha', 'el orden a seguir']], 'Cada figura tiene un solo significado.'),
   unir('Uní cada paso de una merienda con su figura.', [['Empieza la preparación', 'óvalo de inicio'], ['Calentar la leche', 'rectángulo'], ['¿Está tibia?', 'rombo'], ['Pasar al paso siguiente', 'flecha']]),
   ('Diagrama de flujo', 'Un diagrama de flujo es un dibujo que muestra con figuras y flechas el orden de un proceso.'),
   'Explicar un proceso solo con palabras puede dejar dudas sobre el orden. El diagrama usa siempre las mismas figuras, así cualquiera lo puede leer. Se recorre desde el inicio siguiendo las flechas hasta el final.',
   ['Óvalo para empezar y terminar.', 'Rectángulo para hacer algo.', 'Rombo para decidir.']),
 T('Decisiones y repeticiones', OP('flujo'), ordena('Ordená el diagrama para regar una planta.', ['Inicio', 'Tocar la tierra', '¿Está seca?', 'Agregar un poco de agua', 'Fin']),
   ('Decisión', 'Una decisión es un punto del diagrama donde el camino cambia según la respuesta sea sí o no.'),
   'No todos los procesos van en línea recta. Con una pregunta, el camino se abre en dos salidas y a veces vuelve atrás. Ese regreso sirve para repetir una acción hasta que se cumpla la condición.',
   ['Siempre tiene dos salidas.', 'Cada salida se rotula.', 'Puede volver a un paso anterior.']),
 T('Revisar un diagrama', m('flujos_bloques', modo='lavado'), eleg('Elegí cómo corregir cada diagrama.', [('En un diagrama, el rombo «¿hirvió?» tiene solamente la salida «sí».', ['Agregar la salida «no»', 'Borrar el rombo', 'Cambiarlo por un óvalo'], 'Toda pregunta necesita dos caminos.'), ('Un diagrama de preparar mate no tiene dónde termina.', ['Sumar un óvalo de fin', 'Agregar otro inicio', 'Quitar las flechas'], 'El recorrido tiene que cerrar.')]),
   ('Prueba de escritorio', 'La prueba de escritorio es recorrer el diagrama paso por paso para descubrir errores antes de aplicarlo.'),
   'Antes de dar por bueno un diagrama conviene seguirlo con el dedo. Hay que probar el camino del sí y también el del no. Además, el diagrama de bloques ayuda a revisar qué entra y qué sale del proceso.',
   ['Probar todos los caminos.', 'Buscar pasos que falten.', 'Verificar que termine.'])],
 'recuerda': [
  R('Óvalo', 'El óvalo marca dónde empieza y dónde termina el recorrido de un proceso.', 'Inicio y fin.'),
  R('Rectángulo', 'El rectángulo representa una acción concreta que se realiza dentro del proceso.', 'Lavar la taza.'),
  R('Rombo', 'El rombo plantea una pregunta que se responde con sí o con no.', '¿Ya hirvió?'),
  R('Flecha', 'La flecha indica en qué dirección se avanza de una figura a la siguiente.', 'Del paso al otro.')]}

L2 = {}
L2['1'] = {'temas': [
 T('Cinco maneras de organizar', ORG('tipos'), m('organizacion_produccion_x'),
   ('Organización de la producción', 'Es la manera de disponer personas, máquinas y materiales para fabricar un producto de forma ordenada.'),
   'No se fabrica igual un puente que miles de botellas de agua. Según qué se haga y cuánto, conviene mover las máquinas, mover el producto o no detenerse nunca. Por eso existen varias formas de organización.',
   ['Proyecto: una obra única.', 'Intermitente y lotes: con variedad.', 'Línea y continua: grandes cantidades.']),
 T('Comparar recorridos', tabla('Quién se mueve en cada forma', ['Forma', 'Recorrido'], [['Proyecto', 'todo va hacia la obra'], ['Intermitente', 'cada pedido arma su camino'], ['Por lotes', 'una tanda completa y luego otra'], ['En línea', 'el producto pasa puesto por puesto'], ['Continua', 'el material fluye sin cortes']], 'Mirar qué se mueve ayuda a reconocerlas.'),
   clas('¿Cómo conviene organizar cada producción?', ['Por proyecto', 'Por lotes', 'En línea'], [['Construir una escuela', 0], ['Levantar un escenario único', 0], ['Hornear tandas de pan de distintos tipos', 1], ['Fabricar helado de un gusto y después otro', 1], ['Armar miles de lapiceras iguales', 2], ['Ensamblar heladeras del mismo modelo', 2]]),
   ('Producción en línea', 'En la producción en línea los puestos están en orden y cada unidad sigue el mismo camino.'),
   'Para reconocer una forma de organización sirve observar quién se desplaza. En una obra grande el producto queda quieto y llegan las personas. En una línea sucede al revés: las personas permanecen y el producto avanza.',
   ['Obra: el producto no se mueve.', 'Línea: el producto avanza.', 'Continua: nunca se detiene.']),
 T('De una pieza a muchas', ORG('serie'), eleg('Elegí qué ayuda a producir en serie.', [('El curso quiere hacer cincuenta señaladores iguales para la feria.', ['Usar una plantilla para marcar', 'Cortar cada uno a ojo', 'Cambiar el tamaño en cada tanda'], 'Todos tienen que salir parecidos.'), ('Una panadería cambia de pan de salvado a pan dulce en la misma máquina.', ['Limpiar y ajustar entre tandas', 'Mezclar las dos masas', 'No avisar el cambio'], 'Cada lote necesita preparación.')]),
   ('Lote', 'Un lote es un grupo de unidades iguales que se fabrican juntas en una misma tanda.'),
   'Pasar de una pieza hecha a mano a muchas iguales exige acordar medidas y pasos. Las plantillas y los moldes evitan diferencias entre unidades. Cuando cambia el modelo, hay que parar para limpiar y ajustar las máquinas.',
   ['Medidas acordadas.', 'Plantillas y moldes.', 'Preparación entre tandas.'])],
 'recuerda': [
  R('Proyecto', 'La producción por proyecto fabrica una obra única y grande con un equipo que va hacia ella.', 'Un puente.'),
  R('Intermitente', 'La producción intermitente agrupa máquinas por tipo y cada pedido hace su recorrido.', 'Carpintería a medida.'),
  R('Lotes', 'La producción por lotes fabrica una tanda igual y después prepara la siguiente.', 'Helados por gusto.'),
  R('Continua', 'La producción continua hace fluir el material sin detenerse durante el día y la noche.', 'Refinar petróleo.')]}
L2['2'] = {'temas': [
 T('Preguntas antes de elegir', reco('Elegir la organización', '🧭', ['Qué', '📦', 'mirar si el producto es único o repetido', 'su variedad'], ['Cuánto', '🔢', 'estimar la cantidad que se necesita', 'el volumen'], ['Cambios', '🔁', 'pensar cada cuánto cambia el modelo', 'la flexibilidad'], ['Medios', '🏭', 'revisar máquinas, lugar y dinero', 'lo posible']),
   ordena('Ordená cómo decide un taller la forma de producir.', ['Definir qué se va a fabricar', 'Calcular cuántas unidades', 'Revisar máquinas y espacio', 'Elegir la organización', 'Probar y ajustar']),
   ('Volumen de producción', 'El volumen de producción es la cantidad de unidades que se fabrican en un período determinado.'),
   'La mejor organización no es siempre la más moderna. Conviene preguntar cuánta variedad hay y cuántas unidades se esperan vender. Con esos datos, la elección deja de ser un gusto y pasa a ser una decisión fundada.',
   ['Variedad alta pide flexibilidad.', 'Cantidad alta permite una línea.', 'El dinero disponible limita.']),
 T('Comparar con criterios', m('matriz_decision', caso={'alts': [['🪚', 'Intermitente'], ['🍞', 'Por lotes'], ['🚲', 'En línea']], 'crit': ['Variedad', 'Cantidad', 'Costo inicial'], 'pts': [[3, 1, 3], [2, 2, 2], [1, 3, 1]]}), unir('Uní cada taller con la forma de organización que mejor cumple sus criterios.', [['Muebles distintos para cada cliente', 'intermitente'], ['Jugo envasado sin parar', 'continua'], ['Tandas de dulce por sabor', 'por lotes'], ['Miles de mochilas iguales', 'en línea']]),
   ('Criterio', 'Un criterio es una condición acordada que sirve para comparar distintas alternativas entre sí antes de tomar una decisión.'),
   'Una tabla de puntajes ayuda a discutir con argumentos. Cada alternativa recibe puntos según los mismos criterios, y después se suman. El resultado orienta, aunque el grupo debe revisar que los puntajes tengan sentido.',
   ['Mismos criterios para todas.', 'Puntajes explicados.', 'Revisar antes de decidir.']),
 T('Flexibilidad frente a velocidad', tabla('Lo que se gana y lo que se pierde', ['Forma', 'Ventaja y costo'], [['Intermitente', 'cambia fácil, pero tarda más'], ['Por lotes', 'combina variedad y cantidad, con pausas'], ['En línea', 'muy rápida, pero cuesta cambiarla'], ['Continua', 'enorme volumen, casi sin variar']], 'Ninguna es mejor en todo.'),
   ordena('Ordená estas formas de producir, de la más fácil de cambiar a la más difícil.', ['Por proyecto', 'Intermitente', 'Por lotes', 'En línea', 'Continua']),
   ('Flexibilidad', 'La flexibilidad es la capacidad de un sistema para cambiar de producto sin grandes costos ni demoras.'),
   'Ganar velocidad en la producción suele costar bastante flexibilidad. Una línea especializada produce mucho, pero sufre cuando cambia la demanda. Un taller con máquinas generales acepta pedidos variados, aunque cada uno tarde más en salir.',
   ['Más velocidad, menos variedad.', 'Más variedad, más demora.', 'Se elige según la necesidad.'])],
 'recuerda': [
  R('Variedad', 'La variedad es la cantidad de modelos distintos que un sistema tiene que poder fabricar.', 'Muchos diseños.'),
  R('Demanda', 'La demanda es cuánto quieren comprar o recibir las personas en cierto tiempo.', 'Pedidos del mes.'),
  R('Criterio', 'Un criterio permite comparar opciones con la misma vara antes de elegir una.', 'El costo inicial.'),
  R('Especialización', 'Especializarse es dedicar una persona o máquina a una sola tarea muy concreta.', 'Solo poner tapas.')]}
L2['3'] = {'temas': [
 T('El costo se reparte', ORG('escala'), eleg('Elegí el costo por unidad que corresponde.', [('Un taller gasta $ 6000 fijos y $ 20 por llavero. Hace 300 llaveros.', ['$ 40', '$ 20', '$ 60'], 'Dividí el fijo y sumá el material.'), ('El mismo taller, con los mismos gastos, hace 600 llaveros.', ['$ 30', '$ 40', '$ 10'], 'El fijo se reparte entre más.')]),
   ('Escala de producción', 'La escala de producción indica si se fabrica una cantidad pequeña o una cantidad grande de unidades.'),
   'Algunos gastos hay que pagarlos aunque se fabrique una sola unidad. Al producir más, ese gasto se divide entre muchas y cada una resulta más barata. Claro que solo sirve si después se logran vender.',
   ['Gasto fijo: no cambia con la cantidad.', 'Gasto variable: crece con cada unidad.', 'Más unidades, menor costo de cada una.']),
 T('Sumar los gastos de una tanda', tabla('Una tanda de 100 velas (ejemplo)', ['Gasto', 'Monto'], [['Alquiler del puesto (fijo)', '$ 5000'], ['Moldes (fijo)', '$ 3000'], ['Cera y mecha por 100 velas', '$ 4000'], ['Total', '$ 12000']], 'Cada vela cuesta 12000 dividido 100: $ 120.'),
   clas('¿El gasto es fijo o variable para un taller de velas?', ['Fijo', 'Variable'], [['El alquiler del mes', 0], ['La compra de los moldes', 0], ['El seguro del local', 0], ['La cera de cada vela', 1], ['La mecha de cada vela', 1], ['La caja de cada vela', 1]]),
   ('Costo unitario', 'El costo unitario es lo que cuesta producir una sola unidad, contando todos los gastos repartidos.'),
   'Para calcularlo primero se suman los gastos fijos y los variables. Después se divide ese total por la cantidad fabricada. Vender por debajo de ese número significa perder dinero en cada unidad.',
   ['Sumar todos los gastos.', 'Dividir por la cantidad.', 'Comparar con el precio de venta.']),
 T('El puesto que marca el ritmo', m('ruta_critica', modo='linea'), m('ruta_critica_x'),
   ('Cuello de botella', 'El cuello de botella es el puesto más lento de una línea y limita cuánto se produce.'),
   'Para aumentar la escala no alcanza con comprar cualquier máquina. Si un puesto tarda más que los demás, las piezas se acumulan delante de él. Mejorar justo ese puesto es lo que permite producir más.',
   ['El más lento manda.', 'Antes de él se acumula trabajo.', 'Mejorarlo sube la producción.'])],
 'recuerda': [
  R('Gasto fijo', 'El gasto fijo se paga igual aunque la cantidad producida sea grande o pequeña.', 'El alquiler.'),
  R('Gasto variable', 'El gasto variable aumenta con cada unidad que se fabrica en el proceso.', 'La cera.'),
  R('Gran escala', 'La gran escala fabrica muchas unidades y suele usar máquinas especializadas y costosas.', 'Miles de botellas.'),
  R('Riesgo', 'Producir de más es un riesgo porque lo no vendido ocupa lugar y dinero.', 'Stock sin salida.')]}
L2['4'] = {'temas': [
 T('Lo que sobra del producto', reco('Qué hacer con un excedente', '♻️', ['Evitar', '🛑', 'producir la cantidad que se va a usar', 'menos sobrante'], ['Guardar', '📦', 'conservar lo que sirve para más adelante', 'sin desperdicio'], ['Compartir', '🤝', 'donar o vender a quien lo necesite', 'otro destino'], ['Reciclar', '♻️', 'convertirlo en materia para otra cosa', 'un nuevo ciclo']),
   ordena('Ordená qué hacer con los tomates que sobran en una huerta escolar.', ['Sembrar solo lo que se va a usar', 'Cosechar y apartar los que están sanos', 'Compartirlos o hacer salsa', 'Compostar los que ya no sirven']),
   ('Excedente', 'Un excedente es la parte producida que supera lo que se necesita o se puede vender.'),
   'Un sobrante no es automáticamente basura. Antes de descartarlo conviene mirar con calma si se puede guardar, compartir o usar como materia de otro proceso. La mejor opción sigue siendo no producir de más.',
   ['Primero evitar.', 'Después aprovechar.', 'Al final reciclar o descartar bien.']),
 T('Energía en cada etapa', m('energia_procesos'), m('energia_procesos_x'),
   ('Energía en el proceso', 'Es la energía que las máquinas y las personas usan para transformar, mover y conservar los materiales.'),
   'Todas las etapas de un proceso consumen energía, aunque no se note. Calentar, enfriar, mover y alumbrar tienen un costo. Una parte se pierde como calor o ruido, así que conviene revisar dónde se puede gastar menos.',
   ['Cada etapa consume.', 'Una parte no se aprovecha.', 'Se puede usar con más cuidado.']),
 T('Seguir los desechos', m('flujos_bloques', modo='etapas'), clas('¿Qué salida es el producto y cuál es un desecho en una fábrica de jugo?', ['Producto', 'Desecho'], [['Botellas llenas de jugo', 0], ['Cajas listas para repartir', 0], ['Cáscaras de naranja', 1], ['Agua sucia del lavado', 1], ['Semillas sin usar', 1], ['Etiquetas mal impresas', 1]]),
   ('Desecho', 'Un desecho es lo que sale de un proceso y no forma parte del producto buscado.'),
   'En un diagrama de bloques los desechos salen por el costado, junto al producto principal. Anotarlos permite decidir qué hacer con cada uno. Las cáscaras pueden ir a compost y el agua necesita tratamiento.',
   ['Se anotan como salidas.', 'Cada uno tiene un destino.', 'Algunos se vuelven insumos.'])],
 'recuerda': [
  R('Excedente', 'El excedente es lo producido de más y puede guardarse, compartirse o transformarse.', 'Tomates que sobran.'),
  R('Residuo', 'El residuo es un resto del proceso que necesita un destino pensado y seguro.', 'Cáscaras al compost.'),
  R('Reutilizar', 'Reutilizar es volver a usar un objeto o resto sin transformarlo demasiado.', 'Frascos lavados.'),
  R('Eficiencia', 'Un proceso eficiente logra su producto gastando menos materia, energía y tiempo.', 'Apagar lo ocioso.')]}

def NUM(p, v, e, n="aplicar"): return {"t": "numeric", "p": p, "o": {}, "r": {"acepta": [v]}, "e": e, "n": n}
def MEM(p, pares, e, n='aplicar'): return UNI('[[memorama]] ' + p, pares, e, n)
def TB(p, col, filas, e, n='aplicar'): return {'t': 'table_fill', 'p': p, 'o': {'columnas': col, 'filas': [[a, ''] for a, b in filas]}, 'r': {'celdas': {f'{i+1}|{col[1]}': b for i, (a, b) in enumerate(filas)}}, 'e': e, 'n': n}
def KWIA(p, ref, e, n='analizar'): return {'t': 'keywords', 'p': p, 'o': {'ayuda': 'Escribí dos o tres oraciones.'}, 'r': ref, 'e': e, 'n': n}
SIMS = ['Operación', 'Transporte', 'Inspección', 'Demora', 'Almacenamiento']
def SIM(k, cons, ok, e): return MC(f'[[simbolo_proceso:{k}]] {cons}', list(SIMS), ok, e)

A1 = {
'1': [
 SIM('d', 'En la panadería, las bandejas quedan esperando turno frente al horno ocupado. ¿Qué tipo de paso marca este símbolo?', 'Demora', 'La espera no transforma ni mueve nada.'),
 CLA('[[esquema]] En un taller de dulces, ¿cada paso cambia la fruta o no la cambia?', ['La cambia', 'No la cambia'], [('Pelar los duraznos', 'La cambia'), ('Cocinar con azúcar', 'La cambia'), ('Llevar los frascos al estante', 'No la cambia'), ('Revisar que las tapas cierren', 'No la cambia')], 'Solo transformar modifica el material.', 'analizar'),
 ORD('[[etapas]] Ordená el recorrido de las naranjas en una fábrica de jugo.', ['Recibir la fruta', 'Lavar', 'Exprimir', 'Envasar', 'Guardar en frío'], 'Cada paso prepara el siguiente.'),
 MS('[[chequeo]] En un aserradero quieren ahorrar tiempo sin cambiar el producto. ¿Qué pasos conviene revisar primero?', ['Las esperas entre máquina y máquina', 'Los traslados de ida y vuelta', 'El corte que da forma a la tabla', 'El cepillado que alisa la madera'], ['Las esperas entre máquina y máquina', 'Los traslados de ida y vuelta'], 'Esperar y trasladar no agregan valor al material.')],
'2': [
 MEM('Uní cada etapa de la leche con la actividad a la que pertenece.', [('Ordeñar las vacas', 'ganadería'), ('Sembrar la alfalfa', 'agricultura'), ('Hacer queso en la planta', 'industria'), ('Llevar el queso al almacén', 'distribución')], 'Cada actividad hace una parte del recorrido.'),
 MC('[[bloques_proceso:fermentar|m:leche|m:fermento|i:tiempo>m:yogur]] Mirá el bloque: ¿qué flujo entra para avisar cuándo terminar?', ['El tiempo, que es información', 'La leche, que es materia', 'El yogur, que es el producto'], 'El tiempo, que es información', 'La información ordena cuándo actuar.', 'analizar'),
 LIN('[[error]] Tocá la frase equivocada sobre la producción de alimentos.', ['La cosecha da la materia prima.', 'La industria la limpia y la transforma.', 'La leche puede viajar sin frío aunque sea lejos.', 'El envase protege y lleva la fecha.'], [2], 'La leche necesita cadena de frío.'),
 KWIA('Un camión con carne se quedó sin refrigeración durante horas y la quieren vender igual. Explicá qué problema hay y qué harías.', 'Debe explicar que se cortó la cadena de frío, que los microorganismos crecen y es un riesgo para la salud, y que no corresponde venderla sin control.', 'Sin frío los microorganismos crecen y es un riesgo para la salud.')],
'3': [
 MC('[[gantt:pintar carteles,0,3|colgarlos,3,1|armar mesas,0,2]] Mirá el diagrama de la feria. ¿Cuándo se puede empezar a colgar los carteles?', ['Después de pintarlos', 'Al mismo tiempo que se pintan', 'Antes de armar las mesas'], 'Después de pintarlos', 'Colgar depende de haber pintado.', 'analizar'),
 CLA('[[balanza]] El curso piensa poner un solo puesto grande en la feria en lugar de tres chicos. Pesá cada argumento.', ['A favor', 'En contra'], [('Se necesita una sola caja', 'A favor'), ('Se comparten las herramientas', 'A favor'), ('Se puede armar una fila larga', 'En contra'), ('Muchas personas se chocan en poco espacio', 'En contra')], 'Organizar es pesar ventajas y costos.', 'analizar'),
 TB('[[comparativa]] Escribí ENTRADA o SALIDA para cada elemento del torneo de fútbol del barrio.', ['Elemento', 'Tipo'], [('Las pelotas y los conos', ['entrada']), ('La tabla de resultados final', ['salida'])], 'Lo que se usa entra; lo que queda sale.'),
 UNI('[[causas]] Uní cada olvido en un acto escolar con su consecuencia.', [('Nadie probó el micrófono', 'no se escucha el discurso'), ('No se contaron las sillas', 'hay gente de pie'), ('No se repartieron turnos', 'dos hacen lo mismo'), ('No hubo cestos', 'queda el patio sucio')], 'Cada tarea evita un problema.', 'analizar')],
'4': [
 MC('[[red_tareas:2,5,3,1]] Mirá la red de tareas de un proyecto. ¿Cuál es la duración mínima en días?', ['8', '11', '6'], '8', 'Se suma el camino más largo: 2, 5 y 1.', 'analizar'),
 ORD('[[etapas]] Ordená el diagrama de flujo para preparar un té.', ['Inicio', 'Calentar el agua', '¿Ya está caliente?', 'Servir sobre el saquito', 'Fin'], 'La pregunta va antes de servir.'),
 MEM('Uní cada figura del diagrama de flujo con un ejemplo de lavar la bici.', [('Óvalo', 'empiezo o termino'), ('Rectángulo', 'paso la esponja'), ('Rombo', '¿quedó barro?'), ('Flecha', 'y después sigo')], 'Cada figura significa algo distinto.'),
 LIN('[[error]] Tocá la línea mal hecha de este diagrama para inflar una rueda.', ['Inicio', 'Conectar el inflador', 'Rombo «¿está firme?» con una sola salida', 'Fin'], [2], 'Una decisión necesita salida sí y salida no.')],
'5': [
 SIM('i', 'Antes de guardar las cajas, alguien pesa una para ver que esté completa. ¿Qué tipo de paso es?', 'Inspección', 'Controlar no transforma el producto.'),
 CLA('[[esquema]] Clasificá lo que ocurre en la preparación de la fiesta del barrio.', ['Tarea', 'Recurso'], [('Armar el escenario', 'Tarea'), ('Cobrar las entradas', 'Tarea'), ('Los tablones', 'Recurso'), ('Las personas voluntarias', 'Recurso')], 'Las tareas se hacen con recursos.'),
 KWIA('Un compañero dice que su proceso no tiene demoras porque nadie las escribió en el diagrama. ¿Qué le respondés?', 'Debe explicar que las esperas existen aunque no se anoten, y que conviene observarlas y marcarlas en el diagrama para reducirlas.', 'El diagrama tiene que mostrar lo que pasa de verdad.'),
 MS('¿Qué muestra un buen diagrama de bloques de un molino de harina?', ['El grano que entra', 'La energía que usa la máquina', 'La harina que sale', 'El color de las paredes'], ['El grano que entra', 'La energía que usa la máquina', 'La harina que sale'], 'Se muestran entradas y salidas del proceso.')]}

E1 = [
 [1, MC('Las latas viajan por una cinta hasta el depósito. ¿Qué operación es?', ['Transporte', 'Transformación', 'Inspección'], 'Transporte', 'Se mueven sin cambiar.')],
 [1, TF('Una demora transforma el material aunque nadie lo toque.', 'Falso', 'Esperar no lo cambia.', 'analizar')],
 [1, CLA('En un taller de velas, ubicá cada paso.', ['Transforma', 'No transforma'], [('Derretir la cera', 'Transforma'), ('Volcar en moldes', 'Transforma'), ('Contar las velas', 'No transforma'), ('Guardarlas en cajas', 'No transforma')], 'Contar y guardar no cambian la vela.')],
 [2, UNI('Uní cada producto con su materia prima.', [('Harina', 'trigo'), ('Queso', 'leche'), ('Pulóver', 'lana')], 'Todos salen del campo o de la cría.')],
 [2, ORD('Ordená el camino de la harina hasta tu casa.', ['Cosechar el trigo', 'Guardar en el silo', 'Moler', 'Envasar', 'Repartir a los comercios'], 'Primero se obtiene, después se transforma y se distribuye.')],
 [2, KW('Explicá por qué la leche necesita frío durante todo el recorrido.', 'Pensá en lo que pasa si se corta.', [['frío', 'frio', 'refriger*', 'temperatura'], ['microb*', 'bacteri*', 'echa*', 'pudr*', 'descompon*', 'conserv*', 'salud']], 2, 'El frío frena a los microorganismos.', 'analizar')],
 [3, MC('En la feria, ¿cuál es una salida del proceso?', ['La basura que queda', 'Las mesas prestadas', 'La receta'], 'La basura que queda', 'Las salidas incluyen residuos.')],
 [3, MS('¿Qué hay que decidir al repartir una tarea?', ['Quién la hace', 'Con qué la hace', 'Cuándo la hace', 'Qué signo tiene'], ['Quién la hace', 'Con qué la hace', 'Cuándo la hace'], 'Persona, medios y momento.')],
 [3, FB('Las tareas que se hacen al mismo tiempo se llaman ___.', [['simultáneas', 'simultaneas']], 'Las otras son sucesivas.', 'recordar')],
 [4, MC('¿Qué figura se usa para una pregunta de sí o no?', ['Rombo', 'Óvalo', 'Rectángulo'], 'Rombo', 'El rombo abre dos caminos.', 'recordar')],
 [4, ORD('Ordená un diagrama para lavarse las manos.', ['Inicio', 'Mojar las manos', 'Poner jabón', 'Frotar', 'Enjuagar', 'Fin'], 'Empieza y termina con óvalos.')],
 [4, TF('Probar el diagrama siguiendo sus dos salidas ayuda a encontrar errores.', 'Verdadero', 'Es la prueba de escritorio.', 'analizar')],
 [4, KW('Un diagrama repite para siempre «calentar» porque nunca llega al fin. Proponé cómo arreglarlo.', 'Pensá en la pregunta.', [['rombo', 'decisión', 'decision', 'pregunta', 'condición', 'condicion'], ['salida', 'sí', 'fin', 'termin*', 'cortar*', 'salir']], 2, 'Se agrega una decisión con una salida que lleve al fin.', 'analizar')]]

PL = 'planta'
ORGS = ['Por proyecto', 'Intermitente', 'Por lotes', 'En línea', 'Continua']
def PLA(k, cons, ok, e): return MC(f'[[planta:{k}]] {cons}', list(ORGS), ok, e, 'analizar')

A2 = {
'1': [
 PLA('linea', 'Mirá la planta dibujada. ¿Qué forma de organización muestra?', 'En línea', 'Los puestos están en orden y el producto avanza.'),
 MEM('Uní cada producción con la forma que le corresponde.', [('Un estadio nuevo', 'por proyecto'), ('Muebles a pedido', 'intermitente'), ('Tandas de alfajores', 'por lotes'), ('Gaseosa sin parar', 'continua')], 'Se mira cantidad y variedad.'),
 LIN('[[error]] Tocá la frase equivocada sobre las formas de producir.', ['En un proyecto, las personas van a la obra.', 'Por lotes se hace una tanda y después otra.', 'En línea cada pedido inventa su recorrido.', 'La continua casi no se detiene.'], [2], 'En línea el recorrido es siempre el mismo.'),
 CLA('[[esquema]] ¿Qué se mueve más en cada caso?', ['El producto', 'Las personas y máquinas'], [('Bicicletas en una línea', 'El producto'), ('Botellas en una envasadora', 'El producto'), ('La construcción de un puente', 'Las personas y máquinas'), ('El armado de una tribuna fija', 'Las personas y máquinas')], 'Lo que no puede moverse recibe al equipo.', 'analizar')],
'2': [
 UNI('[[causas]] Uní cada decisión de un taller con su efecto.', [('Armar una línea fija', 'cuesta cambiar de modelo'), ('Usar máquinas generales', 'acepta pedidos variados'), ('Trabajar por tandas', 'hay pausas para ajustar'), ('Sumar un puesto lento', 'se acumulan piezas')], 'Cada elección tiene consecuencias.', 'analizar'),
 CLA('[[balanza]] Una carpintería chica quiere pasar a línea de montaje para hacer mesas a pedido. Pesá los argumentos.', ['A favor', 'En contra'], [('Cada paso se haría más rápido', 'A favor'), ('Las piezas saldrían más parejas', 'A favor'), ('Cada cliente pide medidas distintas', 'En contra'), ('Las máquinas especiales son caras', 'En contra')], 'Con pedidos variados pesa la flexibilidad.', 'analizar'),
 TB('[[comparativa]] Escribí LOTES o LÍNEA según cómo conviene producir en cada caso.', ['Caso', 'Forma'], [('Tandas de jabón de distintos aromas', ['lotes', 'por lotes']), ('Miles de lámparas iguales', ['línea', 'linea', 'en línea', 'en linea'])], 'Variedad por tandas; cantidad en línea.'),
 MS('[[chequeo]] Antes de elegir cómo producir, ¿qué datos conviene tener?', ['Cuántas unidades se necesitan', 'Cuánto cambia el modelo', 'Qué máquinas y espacio hay', 'El nombre del cliente más antiguo'], ['Cuántas unidades se necesitan', 'Cuánto cambia el modelo', 'Qué máquinas y espacio hay'], 'Volumen, variedad y medios.')],
'3': [
 MC('[[linea:4,9,5]] Mirá la línea. ¿Qué puesto conviene mejorar primero?', ['B', 'A', 'C'], 'B', 'B es el más lento y marca el ritmo.', 'analizar'),
 MC('[[grafico_barras:100=80,200=50,400=35,valores]] El gráfico muestra el costo por unidad según cuántas se hacen. ¿Qué pasa al producir más?', ['Cada unidad cuesta menos', 'Cada unidad cuesta más', 'El costo no cambia'], 'Cada unidad cuesta menos', 'El gasto fijo se reparte.', 'analizar'),
 CLA('[[esquema]] ¿El gasto de un taller de remeras es fijo o variable?', ['Fijo', 'Variable'], [('El alquiler del local', 'Fijo'), ('La compra de la plancha', 'Fijo'), ('La tela de cada remera', 'Variable'), ('La tinta de cada estampa', 'Variable')], 'El variable crece con cada unidad.'),
 NUM('[[etapas]] Un puesto gasta $ 2000 fijos y $ 10 por cada pulsera. Si hace 200 pulseras, ¿cuánto cuesta cada una?', '20', '2000 dividido 200 es 10, más 10 de material.')],
'4': [
 ORD('[[etapas]] Ordená de la mejor a la última opción frente a un sobrante de pan del día.', ['Hornear solo lo que se va a vender', 'Ofrecer el que sobra a un comedor', 'Usarlo para hacer pan rallado', 'Tirar lo que ya no sirve'], 'Primero evitar, al final descartar.'),
 MC('[[bloques_proceso:exprimir|m:naranjas|e:electricidad>m:jugo|m:cáscaras|e:calor]] Mirá el bloque. ¿Cuál de las salidas puede ir al compost?', ['Las cáscaras', 'El jugo', 'El calor'], 'Las cáscaras', 'Son un resto orgánico aprovechable.'),
 UNI('[[causas]] Uní cada acción de la fábrica con lo que ahorra.', [('Apagar la cinta en el descanso', 'electricidad'), ('Ajustar mejor los moldes', 'material'), ('Acercar el depósito', 'traslados'), ('Cerrar la canilla del lavado', 'agua')], 'Eficiencia es gastar menos para lo mismo.', 'analizar'),
 KWIA('Una fábrica de dulces tira todos los carozos y la fruta que no se ve linda. Proponé dos destinos posibles y explicá cuál elegirías.', 'Debe proponer dos destinos concretos (compost, pulpa o mermelada, donación, alimento para animales con control, reducir el descarte) y justificar la elección.', 'Un sobrante puede ser insumo de otro proceso.')],
'5': [
 PLA('lotes', 'Observá el dibujo de la planta. ¿Cómo está organizada?', 'Por lotes', 'Se hace una tanda y se prepara la siguiente.'),
 MC('[[embudo:1000,900,700]] Se prepararon 1000 porciones, se sirvieron 900 y se comieron 700. ¿Qué conviene hacer la próxima vez?', ['Preparar una cantidad más cercana a la que se come', 'Preparar 1500 porciones', 'Servir platos más grandes'], 'Preparar una cantidad más cercana a la que se come', 'Así se evita el excedente.', 'analizar'),
 MEM('Uní cada forma de producir con su punto débil.', [('Por proyecto', 'tarda mucho y es cara'), ('Intermitente', 'recorridos largos'), ('En línea', 'poca flexibilidad'), ('Continua', 'detenerla cuesta muchísimo')], 'Cada forma tiene un costo.'),
 SA('En una fábrica, lo que se produce de más y no se logra vender se llama ___.', ['excedente', 'un excedente', 'el excedente'], 'Es el excedente.', 'recordar')]}

E2 = [
 [1, MC('Un astillero construye un solo barco grande para un cliente. ¿Qué forma de producción usa?', ['por proyecto', 'continua', 'en línea'], 'por proyecto', 'Es una obra única y grande.')],
 [1, UNI('Uní cada forma con su rasgo.', [('Intermitente', 'máquinas agrupadas por tipo'), ('En línea', 'puestos en orden'), ('Continua', 'no se detiene')], 'Cada una ordena el trabajo distinto.')],
 [1, CLA('¿Muchas unidades iguales o pedidos variados?', ['Muchas iguales', 'Pedidos variados'], [('Envasar agua', 'Muchas iguales'), ('Armar lapiceras', 'Muchas iguales'), ('Trajes a medida', 'Pedidos variados'), ('Carpintería de encargo', 'Pedidos variados')], 'Volumen o variedad.')],
 [2, MC('Un taller recibe cada semana pedidos pequeños y muy distintos entre sí. ¿Qué forma de organizarse le conviene?', ['Organización intermitente', 'Producción continua', 'Una línea fija'], 'Organización intermitente', 'Necesita flexibilidad.')],
 [2, KW('Explicá por qué una línea de montaje no sirve para hacer un solo mueble a medida.', 'Pensá en cambios y costos.', [['cambi*', 'flexib*', 'distint*', 'único', 'unico', 'un solo', 'medida'], ['cost*', 'caro*', 'preparar*', 'muchas', 'cantidad', 'iguales']], 2, 'La línea está pensada para muchas unidades iguales.', 'analizar')],
 [2, ORD('Ordená cómo se decide la organización.', ['Definir el producto', 'Estimar la cantidad', 'Comparar las formas con criterios', 'Elegir y probar'], 'La decisión parte de los datos.')],
 [3, NUM('Gastos fijos $ 3000 y $ 5 por unidad. Haciendo 600, ¿cuánto cuesta cada una?', '10', '3000 dividido 600 es 5, más 5.')],
 [3, MC('En una línea, los puestos tardan 3, 8 y 4 minutos. ¿Cada cuánto sale una unidad?', ['8 minutos', '15 minutos', '3 minutos'], '8 minutos', 'Manda el más lento.', 'analizar')],
 [3, TF('Producir en gran escala conviene siempre, aunque no se venda.', 'Falso', 'Lo no vendido es pérdida.', 'analizar')],
 [4, MS('Al final del día una panadería revisa lo que quedó sobre la mesada. ¿Qué cosas son desechos?', ['Masa que se quemó', 'Bolsas rotas', 'El pan listo para vender', 'Cáscaras de huevo'], ['Masa que se quemó', 'Bolsas rotas', 'Cáscaras de huevo'], 'El pan es el producto.')],
 [4, MC('Un comedor prepara comida de más todos los viernes. ¿Cuál es la primera medida que conviene tomar?', ['Evitar producir de más', 'Tirarlos más rápido', 'Guardarlos sin límite'], 'Evitar producir de más', 'Lo mejor es no generarlos.')],
 [4, FB('El calor que sale de un motor y no se usa es energía ___.', [['no aprovechada', 'perdida', 'desaprovechada']], 'No todo lo que entra sirve al objetivo.', 'recordar')],
 [4, KW('Una fábrica tiene la sala vacía con todas las luces y máquinas encendidas. Proponé dos cambios para gastar menos energía.', 'Pensá qué se puede apagar.', [['apag*', 'desenchuf*', 'sensor*', 'horario*'], ['luz', 'luces', 'máquina*', 'maquina*', 'energ*', 'natural', 'ventana*', 'aisl*', 'manten*']], 2, 'Apagar lo que no se usa y organizar los horarios.', 'aplicar')]]

# ---------- carpeta: dos preguntas, un trabajo técnico que rota y un desafío de diseño ----------
CAR = {}
def C(id, q1, a1, q2, a2, tipo, trabajo, sol, titulo, pasos, posible, revisa):
    d = f'Desafío de diseño: {titulo}\n\n' + '\n'.join(f'{i}. {p}' for i, p in enumerate(pasos, 1))
    CAR[id] = ([q1, q2, trabajo, d], [a1, a2, sol, f'No hay una única solución. Un diseño posible: {posible}\nRevisá: {revisa}'], tipo)

C('1.1', 'En una fábrica de sillas, la madera espera dos días antes de cortarse. ¿Qué tipo de paso es y por qué conviene mirarlo?', 'Es una demora: no transforma el material y alarga el proceso, por eso conviene reducirla.',
  'Antes de cerrar las cajas, alguien revisa cada frasco. ¿Qué paso es y qué problema evita?', 'Es una inspección: evita que lleguen al cliente frascos mal llenados o mal tapados.',
  'analizar', 'Analizá cómo se prepara una merienda en tu casa.\n\nAnotá en tu carpeta cinco pasos en orden y clasificá cada uno como transformación, transporte, inspección, demora o almacenamiento. Marcá cuál podrías acortar y explicá por qué.',
  'Ejemplo: sacar la leche de la heladera (transporte), calentarla (transformación), esperar (demora), probar la temperatura (inspección) y guardar la leche (almacenamiento). Se puede acortar la demora preparando la taza mientras se calienta.',
  'una mesa de trabajo sin traslados de más', ['Elegí una tarea manual, como armar un regalo.', 'Listá los materiales y herramientas que usás.', 'Dibujá tu mesa vista desde arriba y ubicá cada cosa en el orden en que se usa.', 'Marcá con flechas el recorrido de tus manos y cambiá algo para acortarlo.'],
  'materiales a la izquierda en orden de uso, herramientas al frente y lo terminado a la derecha.', '¿El recorrido no se cruza? ¿Lo que más usás está cerca? ¿Las herramientas filosas quedaron seguras?')
C('1.2', 'Un productor cosecha duraznos maduros y el camión sin frío tarda dos días. ¿Qué puede pasar y qué cambiarías?', 'Se pueden echar a perder: conviene refrigerar, acortar el viaje o procesarlos cerca.',
  'En un tambo ordeñan leche y en una planta hacen queso. ¿Qué parte es ganadería y cuál industria?', 'Criar y ordeñar es ganadería; transformar la leche en queso es industria.',
  'diagrama', 'Dibujá el diagrama de bloques de cómo se hace el pan.\n\nUsá tres bloques: amasar, leudar y hornear. En cada uno marcá qué entra (materia, energía, información) y qué sale.',
  'Amasar: entran harina, agua, levadura y la fuerza de las manos; sale masa. Leudar: entra tiempo como información y calor suave; sale masa crecida. Hornear: entra calor; sale pan y calor que se pierde.',
  'la ficha de producción de un alimento casero', ['Elegí una preparación sencilla y sin fuego, como una ensalada de frutas.', 'Escribí de dónde viene cada ingrediente: cultivo, cría o industria.', 'Armá el diagrama con al menos tres pasos y sus entradas y salidas.', 'Indicá cómo se conserva y durante cuánto tiempo conviene comerla.'],
  'ficha de ensalada: fruta de cultivo, lavar, cortar y mezclar; salen cáscaras para compost y va a la heladera.', '¿Cada ingrediente tiene origen? ¿Anotaste los restos? ¿La conservación es segura?')
C('1.3', 'Para la feria del curso hay tres mesas y cinco puestos anotados. ¿Qué decisión hay que tomar antes del día?', 'Acordar turnos o compartir mesas, y repartirlas según la prioridad de cada puesto.',
  'Los carteles tardan en secarse y hay que colgarlos. ¿Qué dependencia hay y qué se puede hacer mientras?', 'Colgar depende de que estén secos; mientras se pueden armar mesas o preparar la caja.',
  'representar', 'Armá un diagrama de tiempo.\n\nTareas de un festival: pedir permiso (2 días), pintar carteles (2 días, sin esperar el permiso), pegarlos (1 día, después de pintar y con permiso). Dibujá las barras y decí cuántos días dura todo.',
  'Pedir permiso y pintar van a la vez (días 1 y 2); pegar va el día 3. En total son 3 días.',
  'el plan de un evento de tu curso', ['Definí el evento, el objetivo y para quién es.', 'Listá los recursos que hacen falta.', 'Escribí al menos cinco tareas y quién hace cada una.', 'Dibujá un diagrama de tiempo marcando lo simultáneo y lo que depende de otra tarea.'],
  'una maratón de lectura: reservar el aula, invitar, juntar libros, armar el rincón y recibir, con dos tareas a la vez.', '¿Cada tarea tiene responsable? ¿Ninguna empieza antes de lo que necesita? ¿Hay plan si algo falla?')
C('1.4', 'Un diagrama tiene el rombo «¿está limpio?» con una sola salida. ¿Qué le falta y adónde iría?', 'Falta la salida «no», que vuelve al paso de limpiar.',
  'Tu hermano sigue un diagrama y no sabe dónde empezar. ¿Qué figura debería buscar y qué indica?', 'El óvalo de inicio: marca dónde comienza el recorrido.',
  'falla', 'Encontrá las fallas.\n\nDiagrama para preparar una taza de cacao: inicio → revolver → poner leche en la taza → poner cacao → ¿está mezclado? (sí: fin; no: fin).\n\nReescribilo corregido y explicá cada cambio.',
  'Orden correcto: inicio, poner leche, poner cacao, revolver, ¿está mezclado? Si sí, fin; si no, volver a revolver. Las fallas eran revolver antes de tener ingredientes y que el «no» terminara igual.',
  'un diagrama de flujo para una rutina propia', ['Elegí una rutina con al menos una decisión, como prepararte para salir.', 'Escribí los pasos en orden.', 'Dibujá el diagrama con óvalos, rectángulos, rombos y flechas.', 'Pedile a otra persona que lo siga y corregí donde se confunda.'],
  'preparar la mochila: inicio, mirar el horario, ¿falta algo?, guardarlo y revisar de nuevo, fin.', '¿Empieza y termina? ¿Cada rombo tiene dos salidas? ¿La otra persona pudo seguirlo sin preguntar?')
C('2.1', 'Una fábrica de fideos trabaja de corrido y apagar la máquina cuesta horas. ¿Qué forma de organización es y por qué?', 'Es producción continua: el material fluye sin parar y detenerla es costoso.',
  'Un equipo construye una plaza nueva en el barrio. ¿Qué se mueve y qué queda quieto?', 'La obra queda en su lugar y van hacia ella las personas, máquinas y materiales.',
  'comparar', 'Compará dos talleres.\n\nEl taller A hace remeras a pedido, cada una distinta. El taller B hace 500 remeras iguales por día.\n\nArmá una tabla con forma de organización, máquinas, cambios de diseño y tiempo por unidad.',
  'A: intermitente, máquinas generales, cambia fácil y tarda más por unidad. B: en línea, máquinas y puestos en orden, cambiar cuesta y cada unidad sale rápido.',
  'la planta de un taller pequeño', ['Elegí un producto que tu curso podría fabricar, como anotadores.', 'Decidí la forma de organización y justificala en una oración.', 'Dibujá la planta vista desde arriba con los puestos.', 'Marcá con flechas el recorrido del producto y dónde se guarda.'],
  'anotadores por lotes: cortar, perforar, encuadernar y guardar, en mesas en fila.', '¿La forma elegida coincide con la cantidad? ¿Las flechas no se cruzan? ¿Hay espacio para circular?')
C('2.2', 'Una panadería hace pan común a la mañana y pan integral a la tarde en el mismo horno. ¿Cómo produce y qué hace entre uno y otro?', 'Por lotes; entre tandas limpia y ajusta el horno y las herramientas.',
  'Un taller quiere comprar una máquina carísima para un pedido de diez unidades. ¿Qué le advertirías?', 'Que el gasto no se recupera con pocas unidades; conviene algo flexible y más barato.',
  'calcular', 'Calculá con la tabla de puntajes.\n\nCada forma recibe puntos de 1 a 3 en variedad, cantidad y costo inicial. Intermitente: 3, 1, 3. Por lotes: 2, 2, 2. En línea: 1, 3, 1.\n\nSumá y después calculá de nuevo si la cantidad vale el doble.',
  'Sumas simples: intermitente 7, lotes 6, línea 5. Con la cantidad doble: intermitente 8, lotes 8, línea 8: empatan, y entonces hay que mirar qué criterio importa más.',
  'una matriz para decidir cómo producir', ['Elegí un producto y escribí cuántas unidades harías.', 'Escribí tres criterios y explicá por qué importan.', 'Puntuá tres formas de organización de 1 a 3.', 'Sumá, elegí y contá qué dato podría cambiar tu decisión.'],
  'para 30 pulseras distintas: criterios variedad, costo y tiempo; gana la intermitente.', '¿Usaste los mismos criterios para las tres? ¿La suma está bien? ¿La decisión sale de la tabla?')
C('2.3', 'Un puesto de limonada paga $ 1000 de permiso por día venda lo que venda. ¿Qué tipo de gasto es y por qué?', 'Es un gasto fijo, porque no cambia con la cantidad vendida.',
  'En una línea el segundo puesto tarda el doble que los otros. ¿Qué pasa delante de él y qué harías?', 'Se acumulan piezas; conviene sumar ayuda o mejorar ese puesto, que es el cuello de botella.',
  'ensayo', 'Hacé una prueba de tiempos.\n\nArmá diez sobres de papel usado en tres pasos: marcar, doblar y pegar. Medí cuánto tarda cada paso, anotalo, señalá el más lento, cambiá una sola cosa y volvé a medir.',
  'Ejemplo: marcar 40 segundos, doblar 30 y pegar 60 por sobre: el cuello de botella es pegar. Preparando las tiras de cola antes, baja a 40 segundos y la línea sale más pareja.',
  'una plantilla para producir en serie', ['Elegí el objeto de papel que vas a repetir.', 'Dibujá una plantilla de cartón con las medidas.', 'Fabricá cinco unidades usando la plantilla y compará sus medidas.', 'Calculá cuánto gastaste y cuánto cuesta cada unidad.'],
  'plantilla de sobre de 16 por 11 cm; cinco sobres iguales con hojas reutilizadas y una barra de pegamento.', '¿Las cinco unidades miden lo mismo? ¿Separaste gasto fijo y variable? ¿La cuenta está bien?')
C('2.4', 'Después del acto sobran cuarenta vasos sin usar y cien usados. ¿Qué destino le darías a cada grupo?', 'Los limpios se guardan para otra vez; los usados se separan para reciclar o descartar según el material.',
  'Una fábrica calienta agua y la tira todavía caliente. ¿Qué se desperdicia y cómo aprovecharlo?', 'Se desperdicia agua y energía térmica; puede usarse para precalentar o lavar.',
  'analizar', 'Analizá los desechos de un día en tu casa o tu aula.\n\nAnotá cinco cosas que se tiraron. Para cada una indicá si se podía evitar, reutilizar, reciclar o compostar, y explicá tu elección en un renglón.',
  'Ejemplo: cáscaras (compost), botella (reutilizar o reciclar), hoja escrita de un solo lado (reutilizar), envoltorio (evitar comprando suelto), pan duro (hacer pan rallado).',
  'un proceso con menos desperdicio', ['Elegí un proceso que genere restos, como armar invitaciones.', 'Dibujá su diagrama de bloques con entradas, producto y desechos.', 'Elegí un desecho y pensá tres destinos posibles.', 'Rediseñá el proceso para evitar parte de ese desecho y dibujalo de nuevo.', 'Compará los dos diagramas y contá qué se ahorra.'],
  'invitaciones cortadas de a cuatro por hoja en lugar de dos; los recortes sirven de señaladores.', '¿El nuevo proceso genera menos restos? ¿El destino es seguro? ¿El producto sigue cumpliendo su función?')

TIT = {1: 'Nivel jefe: procesos productivos', 2: 'Nivel jefe: organizar la producción'}
for num, L, A, EX, tid in ((1, L1, A1, E1, 1), (2, L2, A2, E2, 2)):
    ruta = f'contenido/tecnologia-2/mision-{num}/mision-{num}.json'
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    json.dump({'subject_id': '0a3624aa-6be7-4523-b4ba-75abb6e613a4', 'tema': num, 'practica': 'Actividades generales', 'examen_titulo': TIT[num], 'niveles': {k: {} for k in '1234'}, 'act': {}, 'examen': []}, open(ruta, 'w'), ensure_ascii=False)
    def aj(M, num=num, A=A, EX=EX):
        for g in A.values():
            for q in g: mezclar_pregunta(q)
        for _, q in EX: mezclar_pregunta(q)
        M['act'] = A; M['examen'] = EX
        for k in (1, 2, 3, 4):
            N = M['niveles'][str(k)]
            car, sols, tipo = CAR[f'{num}.{k}']
            N['carpeta'] = car; N['soluciones'] = {'carpeta': sols}
            N['carpeta_tipo'] = ['pregunta', 'pregunta', tipo, 'diseno']
            N['carpeta_nivel'] = ['aplicar', 'aplicar', 'analizar', 'aplicar']
            N['carpeta_dificultad'] = (num - 1) * 4 + k
    guardar(ruta, L, ajustes=aj)
