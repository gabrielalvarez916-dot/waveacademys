# -*- coding: utf-8 -*-
# Tecnología II (Avanzado, Año 2) · Misiones 3 y 4 (COMÚN): lecciones, actividades, examen y carpeta. Misiones nuevas.
import sys, os, json
_aqui = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _aqui)
from tec1_3_4 import *
_base = open(os.path.join(_aqui, 'tec2_1_2.py'), encoding='utf-8').read()
exec(_base[_base.index("OP = lambda"):_base.index("YOG = ")])                     # ayudas de la lección
exec(_base[_base.index("def NUM("):_base.index("A1 = {")])                        # ayudas de actividades
RC = lambda modo: m('ruta_critica', modo=modo)
SC = lambda modo: m('sistemas_control', modo=modo)
def versiones(rotulo, *items): return m('versiones', rotulo=rotulo, items=[{'nombre': a, 'texto': b} for a, b in items])

# ================================ MISIÓN 3 · Planificar proyectos ================================
L3 = {}
L3['1'] = {'temas': [
 T('Partir un proyecto en tareas', reco('Pintar un mural en el patio', '🎨', ['Definir', '🎯', 'acordar el tema y la pared', 'qué se quiere lograr'], ['Preparar', '🧽', 'limpiar la pared y juntar pinturas', 'antes de pintar'], ['Pintar', '🖌️', 'trazar el dibujo y darle color', 'la obra en sí'], ['Cerrar', '🧹', 'lavar pinceles y mostrar el resultado', 'fin del proyecto']),
   clas('En el proyecto del mural, ¿es el objetivo o es una tarea?', ['Objetivo', 'Tarea'], [['Tener un patio con un mural terminado', 0], ['Que el curso deje su marca en la escuela', 0], ['Lijar la pared', 1], ['Comprar los pinceles', 1], ['Dibujar el boceto', 1], ['Lavar los rodillos', 1]]),
   ('Proyecto', 'Un proyecto es un trabajo con principio y final que se hace para lograr un resultado concreto.'),
   'Un trabajo grande asusta cuando se lo mira entero. Si se lo divide en tareas chicas, cada una se puede repartir, medir y controlar. Una buena tarea se nombra con un verbo y tiene un final que se puede comprobar.',
   ['Un objetivo claro primero.', 'Tareas chicas y concretas.', 'Cada tarea termina en algo visible.']),
 T('Escribir tareas que se entiendan', versiones('Tarea', ('La huerta', '{{Huerta.|No dice qué hay que hacer.}} → {{Remover la tierra del cantero|Verbo y objeto concreto.}} {{del fondo del patio,|Dice dónde.}} {{lo hace el equipo verde en dos días.|Responsable y duración.}}'), ('La invitación', '{{Ver lo de las familias.|Nadie sabe cuándo está terminado.}} → {{Enviar la invitación a las familias|Acción que se puede comprobar.}} {{antes del viernes,|Plazo.}} {{a cargo de Nico.|Responsable.}}')),
   unir('Uní cada tarea mal escrita con su versión clara.', [['Cosas del sonido', 'probar el micrófono del acto'], ['La comida', 'comprar pan para veinte personas'], ['El tema de las sillas', 'colocar cuarenta sillas en el patio'], ['Fotos', 'sacar fotos de cada puesto']]),
   ('Tarea', 'Una tarea es una acción concreta del proyecto que alguien realiza y que tiene un comienzo y un final.'),
   'Si una tarea se anota con una sola palabra, cada persona imagina algo distinto. Conviene escribir qué se hace, quién lo hace y cuánto tarda. Así se puede saber sin discutir si ya está terminada.',
   ['Empieza con un verbo.', 'Tiene responsable.', 'Tiene duración estimada.']),
 T('Quién espera a quién', RC('dependencias'),
   eleg('Elegí cuál tarea tiene que esperar en cada situación.', [('Hay que comprar harina y después hornear bizcochuelos para vender.', ['Hornear espera a comprar', 'Comprar espera a hornear', 'Ninguna espera'], 'Sin harina no hay horno.'), ('Un grupo escribe el guion mientras otro busca los disfraces de la obra.', ['Ninguna espera a la otra', 'El guion espera a los disfraces', 'Los disfraces esperan al final'], 'No se usan entre sí.')]),
   ('Dependencia', 'Hay dependencia cuando una tarea no puede empezar hasta que otra tarea anterior esté terminada.'),
   'No todas las tareas pueden empezar el primer día. Algunas necesitan lo que produce otra, como una medida o un permiso. Las que no se necesitan entre sí se pueden repartir para trabajar al mismo tiempo.',
   ['Sucesivas: una tras otra.', 'Simultáneas: a la vez.', 'Anotar siempre la anterior.'])],
 'recuerda': [
  R('Objetivo', 'El objetivo es el resultado que se quiere lograr cuando el proyecto llegue a su final.', 'Un mural terminado.'),
  R('Duración', 'La duración es el tiempo que se calcula que va a llevar terminar una tarea.', 'Lijar: un día.'),
  R('Predecesora', 'Una tarea predecesora es la que tiene que terminar antes de que empiece otra.', 'Medir antes de cortar.'),
  R('Simultáneas', 'Las tareas simultáneas se hacen al mismo tiempo porque ninguna necesita a la otra.', 'Pintar y escribir.')]}
L3['2'] = {'temas': [
 T('Calcular sobre la red', RC('calcular'), m('ruta_critica_x'),
   ('Ruta crítica', 'La ruta crítica es el camino de tareas que suma más tiempo desde el inicio hasta el final.'),
   'La red dibuja cada tarea y une con flechas las que dependen. Para saber cuánto dura el proyecto se suman las duraciones de cada camino. Cuando dos caminos se juntan, la tarea siguiente espera al que termina más tarde.',
   ['Sumar cada camino.', 'Quedarse con el más largo.', 'Ese marca la duración mínima.']),
 T('Comparar los caminos', m('comparar_caminos', caso={'caminos': [{'nombre': 'Camino de los títeres', 'tareas': [['guion', 2], ['títeres', 4], ['ensayo', 2]]}, {'nombre': 'Camino del telón', 'tareas': [['guion', 2], ['telón', 1], ['ensayo', 2]]}]}),
   ordena('Ordená los pasos para encontrar la ruta crítica de un proyecto.', ['Hacer la lista de tareas', 'Anotar cuánto dura cada una', 'Marcar qué tarea espera a cuál', 'Sumar cada camino de punta a punta', 'Elegir el camino más largo']),
   ('Camino', 'Un camino es una cadena de tareas unidas por dependencias que va desde el comienzo hasta el final.'),
   'Un proyecto puede tener varios caminos que avanzan a la vez. Sumar todas las tareas juntas da un número demasiado grande, porque algunas se hacen al mismo tiempo. Lo correcto es sumar camino por camino.',
   ['No se suman todas las tareas.', 'Cada camino se calcula solo.', 'Gana el más largo.']),
 T('Verlo en barras', ORG('tiempo'), clas('En un proyecto de 2, 4, 2 y 1 días, ¿la tarea está en la ruta crítica o tiene tiempo libre?', ['Ruta crítica', 'Con tiempo libre'], [['Los títeres, que tardan cuatro días', 0], ['El guion, del que dependen todos', 0], ['El ensayo, que cierra el proyecto', 0], ['El telón, que tarda solo un día', 1], ['Los carteles, listos antes de necesitarse', 1], ['Las entradas, hechas con varios días de sobra', 1]]),
   ('Diagrama de Gantt', 'El diagrama de Gantt representa cada tarea con una barra ubicada en los días en que se hace.'),
   'La red muestra bien quién depende de quién, pero no deja ver el calendario. Las barras muestran cuándo arranca cada tarea y cuáles se superponen. Los dos dibujos se completan y conviene revisarlos juntos.',
   ['Una barra por tarea.', 'El largo es la duración.', 'Se ve qué va a la vez.'])],
 'recuerda': [
  R('Red de tareas', 'La red de tareas es un dibujo que muestra cuáles dependen de cuáles usando flechas.', 'A lleva a B.'),
  R('Duración mínima', 'La duración mínima es el menor tiempo en que puede terminarse todo el proyecto.', 'Ocho días.'),
  R('Margen', 'El margen es el tiempo que una tarea puede atrasarse sin mover la fecha final.', 'Dos días de sobra.'),
  R('Barra', 'En un diagrama de tiempo la barra indica cuándo empieza y termina una tarea.', 'Del día 2 al 4.')]}
L3['3'] = {'temas': [
 T('Cuando se atrasa una tarea', RC('atraso'), eleg('Elegí qué le pasa a la fecha final en cada atraso.', [('En una obra, el techo está en la ruta crítica y se atrasa dos días.', ['La obra termina dos días después', 'No cambia nada', 'Termina antes'], 'Las críticas no tienen margen.'), ('Los carteles tienen tres días de margen y se atrasan un solo día.', ['La fecha final no se mueve', 'Todo se atrasa tres días', 'Hay que cancelar'], 'El atraso entra en el margen.')]),
   ('Tarea crítica', 'Una tarea crítica es la que no tiene margen, porque su atraso mueve el final del proyecto.'),
   'No todos los atrasos pesan igual. Si la tarea tiene margen, el proyecto puede absorber la demora. Si no lo tiene, cada día perdido corre la entrega. Además, un atraso grande puede cambiar cuál es la ruta crítica.',
   ['Sin margen: mueve el final.', 'Con margen: se absorbe.', 'Si supera el margen, cambia la ruta.']),
 T('Reaccionar a tiempo', reco('Se atrasó una tarea de la kermés', '⏰', ['Detectar', '👀', 'comparar el avance real con el plan', 'a tiempo'], ['Revisar', '🔎', 'ver si la tarea tiene margen', 'cuánto pesa'], ['Decidir', '🤝', 'sumar ayuda o cambiar el orden posible', 'una medida'], ['Actualizar', '📝', 'corregir el plan y avisar a todos', 'plan al día']),
   m('ruta_critica_x'),
   ('Seguimiento', 'El seguimiento es comparar cada cierto tiempo lo que se hizo con lo que estaba planificado.'),
   'Un plan no sirve si queda guardado en un cajón. Revisarlo seguido permite descubrir la demora cuando todavía es chica. Ahí se puede reforzar la tarea crítica con más personas o empezar otra mientras tanto.',
   ['Mirar el avance seguido.', 'Reforzar primero lo crítico.', 'Avisar cambios al equipo.']),
 T('Avisar lo que pasa', versiones('Aviso', ('Atraso en la obra', '{{Venimos mal.|No dice qué ni cuánto.}} → {{La pintura se atrasó dos días|Qué tarea y cuánto.}} {{y es crítica, así que la entrega se corre.|Qué efecto tiene.}} {{Proponemos pintar entre cuatro.|Qué se puede hacer.}}'), ('Atraso sin apuro', '{{No llegamos con nada.|Exagera y confunde.}} → {{El cartel se demora un día,|El dato concreto.}} {{tiene tres de margen|Por qué no preocupa.}} {{y la fecha se mantiene.|La conclusión.}}')),
   unir('Uní cada problema de un proyecto con una respuesta razonable.', [['Se atrasa una tarea crítica', 'sumar personas a esa tarea'], ['Se atrasa una con mucho margen', 'seguir y controlarla'], ['Falta un material clave', 'adelantar otra que no lo use'], ['Nadie sabe el estado', 'revisar el plan en una reunión']]),
   ('Plan actualizado', 'Un plan actualizado es el que incorpora los atrasos y cambios que ya ocurrieron en el proyecto.'),
   'Cuando una tarea se demora, el resto del equipo necesita saberlo para reorganizarse. Por ejemplo, si quien monta las luces no se entera de que la pintura sigue fresca, va a perder la tarde esperando. Un buen aviso dice qué tarea es, cuántos días se corre, si mueve la fecha final y qué se propone hacer.',
   ['Qué se atrasó.', 'Cuánto afecta.', 'Qué se propone.'])],
 'recuerda': [
  R('Atraso', 'Un atraso es la diferencia entre el día planificado y el día real en que termina.', 'Terminó dos días tarde.'),
  R('Reforzar', 'Reforzar una tarea es sumarle personas o herramientas para que termine antes.', 'Dos pintores más.'),
  R('Holgura', 'La holgura es otro nombre para el margen de tiempo que tiene una tarea.', 'Tres días libres.'),
  R('Entrega', 'La entrega es el momento en que el resultado del proyecto queda terminado y disponible.', 'El día del acto.')]}
L3['4'] = {'temas': [
 T('La planilla ordena los datos', tabla('Planilla del campeonato de vóley', ['Columna', 'Qué guarda'], [['A: Tarea', 'qué hay que hacer'], ['B: Días', 'cuánto tarda'], ['C: Costo', 'cuánto se gasta'], ['Celda B2', 'los días de la primera tarea']], 'Una fila por tarea y una columna por dato.'),
   ordena('Ordená cómo armar una planilla para el campeonato.', ['Escribir los títulos de las columnas', 'Cargar una tarea por fila', 'Completar días y costos', 'Escribir la fórmula del total', 'Revisar que los números tengan sentido']),
   ('Celda', 'Se llama celda a cada recuadro de la planilla, identificado por una letra y un número.'),
   'Antes de calcular conviene decidir qué informa cada columna: en el campeonato, una para la tarea, otra para su duración y otra para el gasto. Así cualquiera del equipo encuentra un número sin preguntar, y una equivocación se localiza mirando su dirección, por ejemplo B2.',
   ['Las columnas llevan letras.', 'Las filas llevan números.', 'Un dato en cada celda.']),
 T('Las fórmulas calculan solas', m('planilla_calculo', caso={'cols': ['Material', 'Cantidad', 'Precio'], 'filas': [['pintura', '3', '900'], ['pinceles', '5', '200']], 'formulas': [{'col': 'Subtotal', 'fila': 0, 'f': '=B2*C2', 'v': '2700', 'txt': 'Multiplica cantidad por precio de la pintura.'}, {'col': 'Subtotal', 'fila': 1, 'f': '=B3*C3', 'v': '1000', 'txt': 'La misma cuenta para los pinceles.'}, {'col': 'Total', 'fila': 1, 'f': '=D2+D3', 'v': '3700', 'txt': 'Suma los dos subtotales.'}], 'cambio': {'fila': 0, 'col': 2, 'nuevo': '1000', 'v': ['3000', '1000', '4000'], 'txt': 'Sube la pintura a <b>1000</b>: cambiamos <b>una sola celda</b> y el subtotal y el total se rehacen solos.'}}),
   clas('¿Es un dato que se carga a mano o una fórmula que calcula?', ['Dato', 'Fórmula'], [['El precio de un tarro de pintura', 0], ['La cantidad de rollos comprados', 0], ['El nombre de la persona responsable', 0], ['=B2*C2', 1], ['=SUMA(C2:C9)', 1], ['=B7-B3', 1]]),
   ('Fórmula', 'Una fórmula es una instrucción que empieza con igual y calcula a partir de otras celdas.'),
   'La gran ventaja de la planilla es que rehace las cuentas cuando cambia un dato. Por eso no conviene escribir a mano un total. La fórmula usa las direcciones de las celdas y siempre toma el valor nuevo.',
   ['Empieza con igual.', 'Usa direcciones de celdas.', 'Se recalcula sola.']),
 T('Tiempos y costos juntos', reco('Revisar el presupuesto de la peña', '💰', ['Cargar', '⌨️', 'cada gasto en una fila', 'datos'], ['Multiplicar', '✖️', 'cantidad por precio de cada cosa', 'subtotales'], ['Sumar', '➕', 'todos los subtotales con una fórmula', 'total'], ['Comparar', '⚖️', 'el total con el dinero disponible', 'decidir']),
   eleg('Elegí la mejor forma de resolverlo con una planilla.', [('El precio de las empanadas cambió y hay veinte gastos cargados.', ['Cambiar esa celda y dejar que recalcule', 'Sumar todo otra vez a mano', 'Borrar la planilla'], 'Las fórmulas se actualizan.'), ('Hay que saber cuánto cuesta en total lo anotado de C2 a C9.', ['=SUMA(C2:C9)', '=C2*C9', 'Escribir un número estimado'], 'Se suma el rango completo.')]),
   ('Presupuesto', 'Un presupuesto es el cálculo anticipado de lo que va a costar hacer todo un proyecto.'),
   'Planificar también es saber si el dinero alcanza antes de empezar. Con la planilla se prueba qué pasa si un material sube o si se compra menos. Esas pruebas evitan sorpresas a mitad del trabajo.',
   ['Cantidad por precio.', 'Total con una fórmula.', 'Comparar con lo disponible.'])],
 'recuerda': [
  R('Columna', 'Una columna es una tira vertical de celdas que se identifica con una letra.', 'La columna B.'),
  R('Fila', 'Una fila es una tira horizontal de celdas que se identifica con un número.', 'La fila 2.'),
  R('Rango', 'Un rango es un grupo de celdas seguidas que se nombra con la primera y la última.', 'Las celdas B2 a B5.'),
  R('Total', 'El total es el resultado de sumar todos los valores parciales de una lista.', 'El gasto completo.')]}

A3 = {
'1': [
 MEM('Uní cada tarea del acampe con lo que necesita tener terminado antes.', [('Armar la carpa', 'haber elegido el lugar'), ('Encender la cocina', 'haber comprado el gas'), ('Repartir las viandas', 'haber cocinado la comida'), ('Volver a casa', 'haber desarmado todo')], 'Cada una espera a una predecesora.'),
 CLA('[[esquema]] Para la revista digital del curso, ¿qué tareas pueden empezar ya y cuáles tienen que esperar?', ['Pueden empezar ya', 'Tienen que esperar'], [('Elegir los temas', 'Pueden empezar ya'), ('Formar los equipos', 'Pueden empezar ya'), ('Corregir las notas escritas', 'Tienen que esperar'), ('Publicar el número terminado', 'Tienen que esperar')], 'Sin texto no hay nada que corregir.', 'analizar'),
 LIN('[[error]] Tocá la frase mal hecha de la lista de tareas para organizar un bingo.', ['Conseguir los cartones antes del viernes, a cargo de Juli.', 'Premios y esas cosas.', 'Invitar a las familias con un mensaje el lunes.', 'Probar el micrófono una hora antes del comienzo.'], [2], 'No dice qué hacer ni quién.'),
 MS('[[chequeo]] Antes de repartir las tareas de una maqueta grupal, ¿qué conviene anotar de cada una?', ['Quién la hace', 'Cuánto tarda', 'Qué tarea tiene que terminar antes', 'El color favorito de quien la hace'], ['Quién la hace', 'Cuánto tarda', 'Qué tarea tiene que terminar antes'], 'Responsable, duración y dependencia.')],
'2': [
 NUM('[[red_tareas:3,2,6,1]] Mirá la red de un proyecto de huerta. ¿Cuántos días dura como mínimo?', '10', 'El camino más largo es 3 + 6 + 1.', 'analizar'),
 MC('[[red_tareas:4,5,2,3]] En la red de un taller de radio, ¿cuál es la ruta crítica del proyecto?', ['A → B → D', 'A → C → D', 'Solo A → D'], 'A → B → D', 'B dura más que C.', 'analizar'),
 ORD('[[etapas]] Ordená las tareas de un desayuno solidario según sus dependencias.', ['Juntar las donaciones', 'Contar lo que llegó', 'Preparar las bolsas', 'Entregar a las familias'], 'Cada tarea necesita la anterior.'),
 KWIA('Un compañero suma las cuatro tareas de un proyecto y dice que dura quince días, aunque dos se hacen a la vez. Explicá su error.', 'Debe explicar que las tareas simultáneas no se suman entre sí: se calcula cada camino y la duración es la del camino más largo.', 'Se suma camino por camino y gana el más largo.')],
'3': [
 MC('[[gantt:cortar,0,2|pintar,2,3|etiquetar,2,1|armar,5,1]] Mirá el diagrama. Etiquetar se atrasa un día, ¿qué pasa?', ['El final no se mueve', 'Todo termina un día después', 'El proyecto termina antes'], 'El final no se mueve', 'Etiquetar tiene margen.', 'analizar'),
 MC('[[gantt:excavar,0,4|comprar caños,0,2|colocarlos,4,2|tapar,6,1]] En esta obra, ¿qué tarea moviliza la fecha final si se atrasa?', ['excavar', 'comprar caños', 'ninguna de las dos'], 'excavar', 'Excavar no tiene margen.', 'analizar'),
 CLA('[[balanza]] La fiesta se atrasa y proponen que todo el equipo trabaje en la tarea crítica. Pesá cada argumento.', ['A favor', 'En contra'], [('Esa tarea terminaría antes', 'A favor'), ('Se protege la fecha de la fiesta', 'A favor'), ('Las otras tareas quedan sin nadie', 'En contra'), ('Muchas personas pueden estorbarse entre sí', 'En contra')], 'Reforzar ayuda, pero tiene costos.', 'analizar'),
 UNI('[[causas]] Uní cada descuido del seguimiento con lo que termina pasando.', [('No revisar el avance', 'la demora se nota tarde'), ('No avisar el cambio', 'otro equipo espera en vano'), ('No actualizar el plan', 'se decide con datos viejos'), ('Ignorar la tarea crítica', 'se corre la entrega')], 'El seguimiento evita sorpresas.', 'analizar')],
'4': [
 NUM('[[esquema]] En una planilla, B2 vale 12 rollos y C2 vale 50 pesos. ¿Qué número muestra la fórmula =B2*C2?', '600', '12 por 50 es 600.'),
 MC('[[grafico_barras:diseño=2,compra=1,armado=5,pruebas=3,valores]] El gráfico muestra días por tarea. ¿Cuál conviene revisar primero para ahorrar tiempo?', ['armado', 'compra', 'diseño'], 'armado', 'Es la tarea más larga del gráfico.', 'analizar'),
 TB('[[comparativa]] Escribí DATO o FÓRMULA para cada celda de la planilla de la rifa.', ['Contenido', 'Tipo'], [('El precio de cada número', ['dato']), ('=SUMA(D2:D30)', ['fórmula', 'formula'])], 'La fórmula empieza con igual.'),
 KWIA('En la planilla de la peña escribieron el total a mano y después subió el precio del pan. Explicá qué pasa y cómo arreglarlo.', 'Debe explicar que el total escrito a mano no se actualiza y queda mal, y que hay que usar una fórmula de suma sobre las celdas.', 'Con una fórmula el total se recalcula solo.')],
'5': [
 CLA('Para la feria de ciencias, clasificá cada anotación según lo que informa del proyecto.', ['Duración', 'Dependencia'], [('Armar el stand lleva dos horas', 'Duración'), ('Imprimir el afiche tarda un día', 'Duración'), ('Pegar el afiche espera a imprimirlo', 'Dependencia'), ('Exponer espera a armar el stand', 'Dependencia')], 'Una cosa es cuánto tarda y otra a quién espera.'),
 SA('El tiempo que una tarea puede demorarse sin correr la entrega del proyecto se llama ___.', ['margen', 'el margen', 'holgura', 'la holgura'], 'Es el margen u holgura.', 'recordar'),
 ORD('[[etapas]] Ordená qué hacer cuando se detecta que una tarea del festival viene atrasada.', ['Comparar el avance con el plan', 'Ver si la tarea tiene margen', 'Decidir una medida', 'Avisar y actualizar el plan'], 'Primero se mide y después se actúa.'),
 MEM('Uní cada herramienta de planificación con lo que mejor permite ver.', [('Lista de tareas', 'todo lo que hay que hacer'), ('Red de tareas', 'quién depende de quién'), ('Diagrama de Gantt', 'cuándo va cada tarea'), ('Planilla de cálculo', 'totales de tiempo y costo')], 'Cada una muestra algo distinto.')]}

E3 = [
 [1, MC('Un curso quiere armar un cine al aire libre. ¿Cuál de estas anotaciones es una tarea bien escrita?', ['Pedir el proyector el lunes', 'El proyector de la escuela', 'Un cine que quede lindo'], 'Pedir el proyector el lunes', 'Tiene acción y plazo.')],
 [1, TF('Dos tareas que no se necesitan entre sí pueden repartirse y hacerse al mismo tiempo.', 'Verdadero', 'Son simultáneas.', 'analizar')],
 [1, ORD('Ordená la preparación de una venta de plantines según lo que necesita cada paso.', ['Conseguir semillas', 'Sembrar en macetas', 'Regar hasta que broten', 'Vender los plantines'], 'Cada paso depende del anterior.')],
 [2, NUM('Un proyecto tiene A de 1 día, luego B de 4 y C de 2 a la vez, y al final D de 2. ¿Cuántos días dura?', '7', '1 + 4 + 2 es el camino más largo.', 'analizar')],
 [2, MC('En una red hay un camino de nueve días y otro de seis. ¿Cuál marca la duración del proyecto?', ['El de nueve días', 'El de seis días', 'La suma de quince'], 'El de nueve días', 'Manda el más largo.')],
 [2, UNI('Uní cada representación de un proyecto con su dibujo característico.', [('Red de tareas', 'cuadros unidos con flechas'), ('Diagrama de Gantt', 'barras sobre los días'), ('Planilla', 'filas y columnas')], 'Cada una organiza distinto.')],
 [3, MC('Una tarea con cuatro días de margen se atrasa dos. ¿Qué le pasa a la entrega final?', ['No cambia', 'Se atrasa dos días', 'Se atrasa cuatro días'], 'No cambia', 'El margen absorbe la demora.', 'analizar')],
 [3, KW('Se atrasó la única tarea crítica de la muestra escolar. Proponé qué harías para no correr la fecha.', 'Pensá en personas y orden.', [['ayud*', 'persona*', 'refor*', 'sum*', 'equipo', 'herramient*'], ['plan', 'avis*', 'orden', 'tarea*', 'adelant*', 'horas', 'tiempo']], 2, 'Reforzar la tarea y avisar el cambio.', 'analizar')],
 [3, FB('Comparar lo hecho con lo planificado cada cierto tiempo se llama hacer un ___.', [['seguimiento']], 'Permite reaccionar a tiempo.', 'recordar')],
 [4, MC('En la planilla del torneo hay que sumar los costos de las celdas C2 a C6. ¿Qué escribís?', ['=SUMA(C2:C6)', '=C2*C6', 'SUMAR TODO'], '=SUMA(C2:C6)', 'Se usa el rango.')],
 [4, NUM('En la planilla, B3 vale 8 cajas y C3 vale 250 pesos. ¿Qué muestra =B3*C3?', '2000', '8 por 250 es 2000.')],
 [4, CLA('En la planilla del viaje, clasificá cada contenido según sea dato o fórmula.', ['Dato', 'Fórmula'], [('Cantidad de pasajeros', 'Dato'), ('Precio del pasaje', 'Dato'), ('=B2*C2', 'Fórmula'), ('=SUMA(D2:D5)', 'Fórmula')], 'La fórmula empieza con igual.')],
 [4, TF('Si cambia un dato usado por una fórmula, la planilla vuelve a calcular el resultado.', 'Verdadero', 'Esa es su ventaja.', 'analizar')]]

# ================================ MISIÓN 4 · Control automático ================================
L4 = {}
L4['1'] = {'temas': [
 T('Mandar por reloj o por medición', SC('tiempo'), m('sistemas_control_x'),
   ('Control automático', 'El control automático es el que hace funcionar un aparato sin que una persona intervenga cada vez.'),
   'Un aparato automático necesita alguna regla para saber cuándo actuar. Puede guiarse por un horario fijado de antemano o por lo que mide un sensor en ese momento. La diferencia aparece cuando las condiciones cambian.',
   ['Por tiempo: sigue el reloj.', 'Por sensores: sigue una medición.', 'Muchos combinan las dos.']),
 T('Automatismos que repiten un horario', reco('El timbre de la escuela', '🔔', ['Programar', '⌨️', 'cargar los horarios de cada recreo', 'una sola vez'], ['Esperar', '⏳', 'el reloj avanza hasta la hora cargada', 'sin medir nada'], ['Actuar', '🔊', 'suena el timbre durante unos segundos', 'la acción'], ['Repetir', '🔁', 'al día siguiente vuelve a hacer lo mismo', 'siempre igual']),
   clas('¿Este aparato se manda por tiempo o por un sensor?', ['Por tiempo', 'Por sensor'], [['Timbre que suena a las diez', 0], ['Microondas que corta a los dos minutos', 0], ['Luces del patio programadas a las veinte', 0], ['Puerta que abre al detectar a alguien', 1], ['Ventilador que arranca al hacer calor', 1], ['Canilla que corre al acercar las manos', 1]]),
   ('Control por tiempo', 'El control por tiempo enciende o apaga según un horario o una duración fijada de antemano.'),
   'Es simple, barato y predecible, por eso se usa mucho. Su punto débil es que no mira lo que pasa alrededor. El timbre suena en su horario aunque ese día no haya clases ni nadie en la escuela.',
   ['Horario o duración.', 'No mide el entorno.', 'Simple y predecible.']),
 T('Elegir el control adecuado', tabla('Qué conviene en cada caso', ['Situación', 'Conviene'], [['Luz de un pasillo poco usado', 'sensor de movimiento'], ['Recreos siempre a la misma hora', 'horario'], ['Tanque de agua que no debe rebalsar', 'sensor de nivel'], ['Riego de noche en verano', 'horario y sensor']], 'Se elige según lo que cambia y lo que se repite.'),
   eleg('Elegí el control que resuelve mejor cada problema.', [('Las luces del baño quedan prendidas porque todos se olvidan de apagarlas.', ['Un sensor de presencia', 'Un horario a medianoche', 'Un cartel más grande'], 'Importa si hay alguien.'), ('Una bomba tiene que dejar de llenar cuando el tanque está lleno.', ['Un sensor de nivel', 'Un horario fijo', 'Mirar cada tanto'], 'Hay que medir el agua.')]),
   ('Sensor', 'Un sensor es la parte que mide algo del entorno y avisa al sistema lo que detecta.'),
   'Antes de elegir conviene preguntarse si lo que hay que controlar ocurre siempre igual o si cambia. Lo que se repite se resuelve con un reloj. Lo que varía pide un sensor que lo mida.',
   ['¿Se repite igual?', '¿Depende de algo que cambia?', '¿Qué pasa si falla?'])],
 'recuerda': [
  R('Automatismo', 'Un automatismo es un mecanismo o sistema que realiza una acción sin ayuda constante.', 'El portón eléctrico.'),
  R('Temporizador', 'Un temporizador cuenta un tiempo fijado y al cumplirse enciende o apaga algo.', 'El del horno.'),
  R('Medición', 'Medir es obtener un valor de una cosa, como la temperatura, la luz o el nivel.', 'Veinte grados.'),
  R('Actuador', 'El actuador es la parte que ejecuta la acción, como un motor, una válvula o una lámpara.', 'La bomba de agua.')]}
L4['2'] = {'temas': [
 T('Abierto y cerrado', SC('lazo'), unir('Uní cada parte del lazo de una heladera con su función.', [['Sensor', 'medir la temperatura interior'], ['Controlador', 'comparar con la temperatura buscada'], ['Actuador', 'encender o apagar el compresor'], ['Realimentación', 'devolver el dato al controlador']]),
   ('Realimentación', 'La realimentación es la información del resultado que vuelve al controlador para corregir lo que hace.'),
   'En un lazo abierto se da la orden y nadie comprueba qué pasó. En un lazo cerrado hay un sensor que mira el resultado y lo devuelve. Con ese dato el controlador decide si sigue, corta o corrige.',
   ['Abierto: no comprueba.', 'Cerrado: mide y corrige.', 'El sensor cierra el lazo.']),
 T('El termo que se regula', reco('Mantener cálida una pecera', '🐠', ['Medir', '🌡️', 'el sensor lee la temperatura del agua', 'dato real'], ['Comparar', '⚖️', 'el controlador mira cuánto falta', 'con lo buscado'], ['Actuar', '🔥', 'prende el calefactor si hace falta', 'corrección'], ['Volver a medir', '🔁', 'revisa otra vez y apaga al llegar', 'el ciclo']),
   m('sistemas_control_x'),
   ('Controlador', 'El controlador es la parte que recibe la información, la compara y decide qué orden enviar.'),
   'El ciclo de medir, comparar y actuar no ocurre una sola vez, sino que se repite mientras el aparato está encendido. Si alguien abre la ventana en invierno, el agua de la pecera se enfría, el sensor lo detecta y el calefactor vuelve a prender. Nadie programó ese momento: el sistema responde porque mira el resultado.',
   ['Medir.', 'Comparar.', 'Actuar y volver a medir.']),
 T('Reconocer un lazo', versiones('Aparato', ('Secarropas', '{{Gira cuarenta minutos.|Solo cuenta el tiempo.}} → {{Si sigue húmeda la ropa,|No lo sabe.}} {{igual se apaga:|Nadie mide el resultado.}} {{es lazo abierto.|Conclusión.}}'), ('Aire acondicionado', '{{Arranca y enfría.|Primer paso.}} → {{Mide la temperatura de la pieza,|Hay sensor.}} {{compara con la elegida y corta al llegar:|Corrige.}} {{es lazo cerrado.|Conclusión.}}')),
   ordena('Ordená lo que hace un tanque automático de agua en lazo cerrado.', ['El sensor detecta poco nivel', 'El controlador da la orden', 'La bomba carga el tanque', 'El sensor detecta lleno', 'El controlador apaga la bomba']),
   ('Lazo cerrado', 'En un lazo cerrado el sistema mide lo que logró y usa ese dato para ajustar.'),
   'Para reconocer el tipo de lazo sirve imaginar que algo sale mal. Si la ropa sigue húmeda al terminar el tiempo, ese secarropas no lo sabe y se detiene igual: es abierto. Si el aire acondicionado mide que la pieza sigue calurosa, continúa enfriando: es cerrado. Tener reloj, luces o muchos botones no cambia eso.',
   ['¿Se entera del resultado?', 'Sí: lazo cerrado.', 'No: lazo abierto.'])],
 'recuerda': [
  R('Lazo abierto', 'En un lazo abierto se ejecuta la orden sin comprobar después cuál fue el resultado.', 'Una tostadora con reloj.'),
  R('Valor buscado', 'El valor buscado es la medida que queremos que el sistema alcance y mantenga.', 'Veinticuatro grados.'),
  R('Corrección', 'La corrección es el cambio que hace el sistema cuando mide una diferencia.', 'Encender el calefactor.'),
  R('Perturbación', 'Una perturbación es un cambio de afuera que aparta al sistema de lo buscado.', 'Una ventana abierta.')]}
L4['3'] = {'temas': [
 T('Dos clases de señales', SC('senal'), clas('¿La señal es discreta o analógica?', ['Discreta', 'Analógica'], [['La luz está prendida o apagada', 0], ['El botón del ascensor está pulsado o no', 0], ['La puerta figura abierta o cerrada', 0], ['La temperatura del agua sube de a poco', 1], ['El volumen de una perilla giratoria', 1], ['La altura del agua en un tanque', 1]]),
   ('Señal discreta', 'Una señal discreta solo toma estados separados y sin intermedios, como encendido o apagado en una llave.'),
   'La información que usa un control puede ser de dos clases. Algunas preguntas se responden con sí o no, sin nada en el medio. Otras magnitudes cambian de a poco y pueden tomar muchísimos valores.',
   ['Discreta: pocos estados.', 'Analógica: valores continuos.', 'Depende de qué se quiere saber.']),
 T('Un sensor de sí o no', m('electromecanico', modo='magnetico'), eleg('Elegí la opción que corresponde a cada situación de control.', [('Una alarma solo necesita saber si la ventana está abierta o cerrada.', ['Alcanza una señal discreta', 'Hace falta un valor continuo', 'No hace falta sensor'], 'Son dos estados.'), ('Un invernadero quiere abrir más la ventana cuanto más calor haga.', ['Conviene una medición analógica', 'Alcanza con sí o no', 'Alcanza un horario'], 'Importa cuánto calor hay.')]),
   ('Señal analógica', 'Una señal analógica varía de forma continua y puede tomar cualquier valor dentro de un rango.'),
   'Muchos sensores sencillos funcionan como una llave: tocan o no tocan. Son baratos y claros, pero no dicen cuánto. Cuando importa la cantidad exacta hace falta una señal que varíe junto con lo medido.',
   ['El imán junta las láminas.', 'Solo informa dos estados.', 'No mide cantidades.']),
 T('De la perilla al número', reco('Cómo lee la luz un sistema digital', '💡', ['Medir', '🌤️', 'el sensor recibe la luz de la tarde', 'magnitud real'], ['Convertir', '🔢', 'la placa la pasa a un número', 'de 0 a 1023'], ['Comparar', '⚖️', 'mira si es menor que 300', 'el límite'], ['Decidir', '💡', 'enciende o deja apagada la lámpara', 'sí o no']),
   unir('Uní cada dato de un sistema de luces con su clase.', [['Interruptor de la pared', 'dos estados posibles'], ['Sensor de claridad', 'muchos valores intermedios'], ['Número que guarda la placa', 'una cifra dentro de un rango'], ['Límite programado', 'el valor para decidir']]),
   ('Umbral', 'Un umbral es el valor límite a partir del cual el sistema cambia lo que está haciendo.'),
   'Una placa no entiende la frase «hay poca luz», porque solo trabaja con números. El sensor entrega una señal que cambia con la claridad y la placa la convierte en un valor, por ejemplo entre 0 y 1023. Si el número baja de 300, enciende. Cambiando ese límite, la misma lámpara se prende más temprano o más tarde.',
   ['Se mide.', 'Se convierte en número.', 'Se compara con un límite.'])],
 'recuerda': [
  R('Señal', 'Una señal es la forma en que viaja la información de un sensor al controlador.', 'Un pulso eléctrico.'),
  R('Estado', 'Un estado es cada situación posible en la que puede encontrarse un sistema.', 'Motor detenido.'),
  R('Rango', 'El rango es el conjunto de valores que va desde el mínimo hasta el máximo.', 'De 0 a 100.'),
  R('Digitalizar', 'Digitalizar es convertir una medida continua en números que se puedan procesar.', 'Luz convertida en cifra.')]}
L4['4'] = {'temas': [
 T('Cuánto se delega', m('quien_controla', modo='grados'), ordena('Ordená estas formas de cortar pasto, de menor a mayor automatización.', ['Con una tijera, a mano', 'Con una bordeadora y una guía de altura', 'Con una máquina que repite un recorrido fijo', 'Con un robot que mide y esquiva obstáculos']),
   ('Automatización', 'Automatizar es pasar a un sistema tareas de fuerza o de decisión que antes hacía una persona.'),
   'Automatizar no es todo o nada. A veces la persona conserva las decisiones y solo recibe una ayuda. Otras veces el sistema mide, decide y actúa, mientras alguien se ocupa de vigilar que todo marche.',
   ['Quién pone la fuerza.', 'Quién decide.', 'Quién vigila.']),
 T('Quien programa', m('electromecanico', modo='interfaz'), clas('¿La tarea es de quien programa o de quien supervisa el sistema?', ['Programar', 'Supervisar'], [['Escribir la regla si hace calor, encender', 0], ['Elegir el umbral de temperatura', 0], ['Probar el programa antes de usarlo', 0], ['Mirar que la planta siga funcionando bien', 1], ['Detener la cinta ante un atasco', 1], ['Avisar que un sensor mide raro', 1]]),
   ('Programador', 'La persona que programa escribe las reglas que el sistema va a seguir para decidir.'),
   'Un sistema automático no sabe qué queremos si nadie se lo dice. Alguien define las condiciones, los límites y las acciones. Si la regla está mal pensada, la máquina la cumple igual y se equivoca.',
   ['Define las reglas.', 'Fija los límites.', 'Prueba antes de usar.']),
 T('Quien supervisa', versiones('Informe', ('La envasadora', '{{Anda rara.|No ayuda a corregir.}} → {{Desde las diez las botellas salen a medio llenar.|Qué y desde cuándo.}} {{Detuve la cinta y avisé|Qué hizo.}} {{para revisar el sensor de nivel.|Qué revisar.}}'), ('El riego', '{{El riego no sirve.|Opinión sin datos.}} → {{Hoy regó con la tierra mojada.|Hecho observado.}} {{Lo pasé a manual|Medida segura.}} {{y pido revisar el umbral programado.|Posible causa.}}')),
   eleg('Elegí cómo debe actuar la persona que supervisa.', [('Una puerta automática empieza a cerrarse mientras pasa gente.', ['Detenerla y avisar de inmediato', 'Esperar a ver si se arregla', 'Seguir con otra cosa'], 'Primero la seguridad.'), ('El sistema de riego funciona, pero las plantas se ven secas.', ['Revisar el sensor y la regla', 'Confiar porque es automático', 'Apagarlo para siempre'], 'Automático no significa infalible.')]),
   ('Supervisor', 'La persona que supervisa compara lo que hace el sistema con lo esperado, interviene ante fallas y avisa.'),
   'Que un sistema trabaje solo no quiere decir que siempre acierte. Si el sensor de humedad queda tapado de barro, puede informar tierra mojada mientras las plantas se secan, y el programa le va a creer. Quien supervisa compara lo que dice la máquina con lo que ve, detiene si hay riesgo y anota lo ocurrido para corregirlo.',
   ['Observa y registra.', 'Detiene si hay riesgo.', 'Informa con datos.'])],
 'recuerda': [
  R('Programa', 'Un programa es la lista ordenada de reglas que le indica al sistema cómo actuar.', 'Si llueve, no regar.'),
  R('Falla', 'Una falla es un funcionamiento distinto del esperado que puede tener varias causas.', 'Un sensor sucio.'),
  R('Modo manual', 'En modo manual la persona maneja el aparato sin que decida el sistema.', 'Abrir la canilla.'),
  R('Parada de emergencia', 'La parada de emergencia corta el funcionamiento rápidamente para proteger a las personas.', 'El botón rojo.')]}

A4 = {
'1': [
 MC('[[termostato:12,18]] La estufa del salón se guía por este sensor y este límite. ¿Qué tiene que hacer ahora?', ['Encenderse', 'Quedar apagada', 'Apagarse por la hora'], 'Encenderse', '12 es menor que 18.'),
 CLA('[[esquema]] En una casa, ¿cada aparato decide por horario o por algo que mide?', ['Por horario', 'Por medición'], [('Filtro de pileta que arranca a las ocho', 'Por horario'), ('Calefón programado para la madrugada', 'Por horario'), ('Farol que prende cuando oscurece', 'Por medición'), ('Alarma que suena si hay humo', 'Por medición')], 'Se mira qué dispara la acción.', 'analizar'),
 LIN('[[error]] Tocá la frase equivocada sobre el riego de la plaza del barrio.', ['Con horario, riega a la hora cargada.', 'Con sensor, mide la humedad de la tierra.', 'El horario sabe solo cuándo llovió.', 'Se pueden combinar las dos formas.'], [3], 'Un reloj no mide la lluvia.'),
 KWIA('En la escalera de un edificio la luz se apaga a los diez segundos y la gente queda a oscuras. Proponé una mejora.', 'Debe proponer cambiar el tiempo del temporizador o usar un sensor de presencia, explicando por qué así la luz dura lo necesario.', 'Se ajusta el tiempo o se mide la presencia.')],
'2': [
 MC('[[lazo:abierto]] Un horno de juguete sigue este diagrama para cocinar. ¿Qué no puede hacer el sistema?', ['Corregir si se pasa de temperatura', 'Recibir una orden', 'Mover el actuador'], 'Corregir si se pasa de temperatura', 'No mide el resultado.', 'analizar'),
 MC('[[lazo:cerrado]] Mirá el diagrama de un invernadero. ¿Qué pieza permite que el sistema se corrija solo?', ['El sensor que devuelve la medición', 'El actuador que se mueve', 'La orden inicial'], 'El sensor que devuelve la medición', 'Cierra el lazo.'),
 ORD('[[etapas]] Ordená el ciclo con que un aire acondicionado mantiene fresca la sala.', ['Medir la temperatura', 'Compararla con la elegida', 'Encender el compresor', 'Volver a medir', 'Apagar al llegar'], 'Es un lazo cerrado.'),
 MS('[[chequeo]] Se abre la puerta de un freezer con control en lazo cerrado. ¿Qué hace el sistema?', ['Mide que subió la temperatura', 'Compara con el valor buscado', 'Enciende para volver a enfriar', 'Ignora lo que pasó'], ['Mide que subió la temperatura', 'Compara con el valor buscado', 'Enciende para volver a enfriar'], 'Responde a la perturbación.')],
'3': [
 MC('[[senal:discreta]] Este gráfico registra un sensor de una fábrica. ¿Qué podría estar informando?', ['Si una caja está o no en la cinta', 'La temperatura exacta del horno', 'El peso de cada bolsa'], 'Si una caja está o no en la cinta', 'Solo tiene dos niveles.', 'analizar'),
 MC('[[senal:analogica]] Mirá la curva que dibuja este sensor. ¿Qué magnitud puede estar midiendo?', ['La temperatura a lo largo del día', 'Si un botón está apretado', 'Si la tapa está puesta'], 'La temperatura a lo largo del día', 'Cambia de forma continua.', 'analizar'),
 TB('[[comparativa]] Escribí DISCRETA o ANALÓGICA según la información que necesita cada sistema.', ['Sistema', 'Señal'], [('Contar si alguien tocó el timbre', ['discreta']), ('Seguir cuánto combustible queda', ['analógica', 'analogica'])], 'Sí o no frente a cuánto.'),
 NUM('[[esquema]] Una placa enciende la luz si la claridad es menor que 450. El sensor marca 380, ¿cuánto falta para el umbral?', '70', '450 menos 380 es 70.')],
'4': [
 MC('[[rele:cerrada]] Quien supervisa ve el relé así, con la llave de control cerrada. ¿Qué debería ocurrir?', ['La lámpara se enciende', 'La lámpara queda apagada', 'La pila se desconecta'], 'La lámpara se enciende', 'La bobina atrae el contacto.', 'analizar'),
 MEM('Uní cada rol en una planta embotelladora con lo que hace.', [('Quien programa', 'escribe las reglas'), ('Quien supervisa', 'vigila y detiene'), ('El sensor', 'detecta la botella'), ('El actuador', 'abre la válvula')], 'Personas y partes cumplen funciones distintas.'),
 CLA('[[balanza]] Un kiosco piensa automatizar el riego de sus macetas. Pesá cada argumento antes de decidir.', ['A favor', 'En contra'], [('Riega aunque nadie esté el fin de semana', 'A favor'), ('Usa solo el agua necesaria', 'A favor'), ('Hay que comprar y mantener equipos', 'En contra'), ('Un sensor sucio puede engañar al sistema', 'En contra')], 'Delegar tiene ventajas y costos.', 'analizar'),
 UNI('[[causas]] Uní cada problema de un sistema automático con su causa más probable.', [('Riega con la tierra mojada', 'sensor de humedad sucio'), ('Nunca enciende la estufa', 'umbral puesto muy bajo'), ('La puerta no detecta gente', 'sensor tapado con un cartel'), ('El motor no gira', 'cable desconectado')], 'Se busca la causa antes de cambiar piezas.', 'analizar')],
'5': [
 MC('[[tarjeta:3]] Una máquina de tejer antigua lee esta tarjeta. ¿Qué parte la convierte en programable?', ['El dibujo de agujeros que da las órdenes', 'El color del cartón', 'El peso de la máquina'], 'El dibujo de agujeros que da las órdenes', 'Cambiar la tarjeta cambia lo que hace.'),
 SA('El valor límite con el que una placa decide si enciende o no un aparato se llama ___.', ['umbral', 'el umbral', 'límite', 'limite'], 'Es el umbral.', 'recordar'),
 CLA('[[esquema]] Para la cortina automática de un aula, ubicá cada elemento en su función dentro del sistema.', ['Sensor', 'Actuador'], [('Medidor de claridad', 'Sensor'), ('Detector de viento', 'Sensor'), ('Motor que sube la tela', 'Actuador'), ('Luz que avisa el movimiento', 'Actuador')], 'Uno mide y el otro actúa.'),
 KWIA('Alguien dice que un sistema automático no necesita supervisión porque nunca se equivoca. Respondé con un ejemplo.', 'Debe explicar que los sistemas pueden fallar por sensores sucios, cables flojos o reglas mal programadas, con un ejemplo concreto, y que hace falta supervisarlos.', 'Automático no quiere decir infalible.')]}

E4 = [
 [1, MC('Un cartel luminoso se prende todas las noches a las nueve. ¿Cómo está controlado?', ['Por tiempo', 'Por sensores', 'A mano cada vez'], 'Por tiempo', 'Sigue el horario.')],
 [1, CLA('En una estación de servicio, clasificá cada automatismo según qué lo activa.', ['Horario', 'Sensor'], [('Riego del cantero a las siete', 'Horario'), ('Cartel que se apaga a medianoche', 'Horario'), ('Surtidor que corta al llenar', 'Sensor'), ('Puerta que abre al acercarse', 'Sensor')], 'Reloj o medición.')],
 [1, TF('Un sistema que solo sigue un horario se entera de que afuera está lloviendo.', 'Falso', 'No mide nada.', 'analizar')],
 [2, MC('Una pava eléctrica corta sola cuando detecta que el agua hierve. ¿Qué tipo de lazo es?', ['Cerrado', 'Abierto', 'No tiene control'], 'Cerrado', 'Mide el resultado.', 'analizar')],
 [2, ORD('Ordená cómo actúa un sistema que mantiene tibia la jaula de unos pollitos.', ['Medir la temperatura', 'Comparar con la buscada', 'Prender la lámpara de calor', 'Volver a medir'], 'Medir, comparar y actuar.')],
 [2, KW('Explicá la diferencia entre un lazo abierto y uno cerrado usando un aparato de tu casa.', 'Pensá si mide el resultado.', [['mide', 'medir', 'sensor*', 'comprueba*', 'entera*'], ['corrig*', 'corrige*', 'ajust*', 'apaga*', 'resultado', 'abierto', 'cerrado']], 2, 'El cerrado mide y corrige.', 'analizar')],
 [3, MC('Un tanque necesita saber exactamente cuánta agua tiene. ¿Qué clase de señal conviene?', ['Analógica', 'Discreta', 'Ninguna'], 'Analógica', 'Varía de forma continua.')],
 [3, UNI('Uní cada dato de un auto con la clase de señal que corresponde.', [('Puerta abierta', 'sí o no'), ('Velocidad', 'valor que varía de a poco'), ('Número que guarda la computadora', 'medida digitalizada')], 'Cada dato es distinto.')],
 [3, FB('El valor a partir del cual el sistema cambia su acción se llama ___.', [['umbral', 'límite', 'limite']], 'Sirve para comparar.', 'recordar')],
 [4, MC('En una panadería automatizada, ¿quién decide a qué temperatura debe cortar el horno?', ['Quien programa el sistema', 'El propio calor', 'La puerta del horno'], 'Quien programa el sistema', 'Fija las reglas.')],
 [4, MS('Una cinta transportadora se traba con gente cerca. ¿Qué tiene que hacer quien supervisa?', ['Usar la parada de emergencia', 'Avisar a quien corresponde', 'Registrar lo que pasó', 'Meter la mano con la cinta andando'], ['Usar la parada de emergencia', 'Avisar a quien corresponde', 'Registrar lo que pasó'], 'Primero la seguridad.')],
 [4, TF('Si la regla está mal programada, el sistema la cumple igual y se equivoca.', 'Verdadero', 'La máquina no adivina la intención.', 'analizar')],
 [4, KW('Un ventilador automático arranca aunque haga frío. Proponé qué revisar y cómo comprobarlo.', 'Pensá en sensor y regla.', [['sensor*', 'regla*', 'umbral', 'programa*', 'cable*', 'límite', 'limite'], ['revis*', 'prob*', 'compar*', 'termómetro', 'termometro', 'cambi*', 'med*', 'limpi*']], 2, 'Se revisa el sensor y el umbral, y se prueba.', 'aplicar')]]

# ---------- carpeta ----------
CAR = {}
exec(_base[_base.index("def C(id"):_base.index("C('1.1'")])
C('3.1', 'Para hacer un periódico mural hay que escribir notas, imprimirlas y pegarlas. ¿Qué tarea depende de cuál y por qué?', 'Imprimir depende de escribir y pegar depende de imprimir, porque cada una usa lo que produce la anterior.',
  'En una lista figura solamente la palabra «bebidas». ¿Qué problema trae y cómo la reescribirías?', 'No dice qué hacer, quién ni cuándo; por ejemplo: comprar diez jugos antes del viernes, a cargo de Sol.',
  'diagrama', 'Dibujá la red de tareas de un picnic.\n\nTareas: elegir el lugar, comprar la comida (después de elegir), avisar a las familias (después de elegir) y preparar las canastas (después de comprar y avisar). Usá cuadros y flechas.',
  'Elegir el lugar va primero y de él salen dos flechas, hacia comprar y avisar; las dos llegan a preparar las canastas.',
  'el plan de tareas para ordenar tu rincón de estudio', ['Elegí qué querés lograr y escribilo en una oración.', 'Listá al menos seis tareas que empiecen con un verbo.', 'Anotá cuánto tarda cada una.', 'Marcá cuál espera a cuál.', 'Dibujá la red y hacé las dos primeras tareas.'],
  'vaciar el escritorio, limpiar, separar útiles, descartar, ubicar y etiquetar cajas.', '¿Cada tarea empieza con un verbo? ¿Las flechas respetan el orden real? ¿El objetivo se cumplió?')
C('3.2', 'Un camino de tareas suma siete días y otro que termina en la misma tarea suma cuatro. ¿Cuándo puede empezar esa tarea?', 'Cuando termina el más largo, o sea después de siete días, porque necesita los dos.',
  'Un equipo quiere entregar antes y acorta una tarea que no está en la ruta crítica. ¿Qué logra?', 'No adelanta la entrega, porque la duración la marca el camino crítico.',
  'calcular', 'Calculá la duración de la mudanza del aula.\n\nA: vaciar estantes, 1 día. B: pintar, 3 días, después de A. C: forrar cajas, 2 días, después de A. D: acomodar todo, 1 día, después de B y C.\n\nSumá cada camino y marcá la ruta crítica.',
  'A-B-D suma 5 días y A-C-D suma 4; la ruta crítica es A-B-D y el proyecto dura 5 días.',
  'la ruta crítica de una preparación de tu casa', ['Elegí algo con varias tareas, como preparar una merienda para visitas.', 'Listá las tareas y su duración en minutos.', 'Marcá las dependencias con flechas.', 'Calculá cada camino y pintá el más largo.', 'Hacelo de verdad y compará los minutos reales con tu cálculo.'],
  'lavar frutas, cortar, poner la mesa y servir; la mesa se pone mientras otra persona corta.', '¿Sumaste por caminos y no todo junto? ¿El camino pintado es el más largo? ¿Anotaste los minutos reales?')
C('3.3', 'En la maqueta, el pegamento tarda en secar y es parte de la ruta crítica. ¿Qué pasa si se atrasa un día?', 'La entrega se atrasa un día, porque una tarea crítica no tiene margen.',
  'Los carteles tienen dos días de margen y ya llevan tres de atraso. ¿Qué cambia ahora?', 'Superan su margen: la entrega se corre un día y los carteles pasan a ser críticos.',
  'analizar', 'Analizá un atraso.\n\nUn grupo debía filmar el lunes y filmó el miércoles. La edición dura dos días y la entrega es el viernes.\n\nExplicá en tu carpeta si llegan, qué tarea revisarías y qué medida tomarías.',
  'Filman miércoles y editan jueves y viernes: llegan justo. No queda margen, así que conviene repartir la edición y avisar.',
  'un tablero de seguimiento', ['Elegí un proyecto corto de tu semana.', 'Dibujá tres columnas: pendiente, en curso y terminado.', 'Escribí cada tarea en un papelito con su fecha.', 'Marcá con un color las que no tienen margen.', 'Movelas durante tres días y anotá qué cambiaste en el plan.'],
  'tablero en una hoja para preparar una exposición, con los papelitos críticos marcados en rojo.', '¿Cada tarea tiene fecha? ¿Se ve qué es crítico? ¿Actualizaste el plan cuando algo cambió?')
C('3.4', 'En una planilla, B2 es la cantidad de panes y C2 el precio de cada uno. ¿Qué fórmula da el gasto?', 'La fórmula =B2*C2, que multiplica la cantidad por el precio de cada pan.',
  '¿Por qué conviene que el total de la feria salga de una fórmula y no de un número escrito a mano?', 'Porque si cambia un dato, la fórmula lo recalcula sola y se evitan errores.',
  'representar', 'Representá una planilla en tu carpeta.\n\nDibujá columnas A (material), B (cantidad), C (precio) y D (subtotal) con tres materiales. Escribí la fórmula de cada subtotal y la del total.',
  'D2 es =B2*C2, D3 es =B3*C3, D4 es =B4*C4 y el total es =SUMA(D2:D4).',
  'el presupuesto de un juego de mesa casero', ['Elegí el juego que vas a fabricar y listá sus materiales.', 'Armá la tabla con cantidad y precio estimado de cada uno.', 'Calculá subtotales y total escribiendo al lado la fórmula.', 'Sumá una columna con los minutos de cada tarea.', 'Fabricá una pieza de muestra y corregí los datos que hayan fallado.'],
  'un memotest de cartón: cartulina, marcadores y pegamento reutilizado, con una ficha de muestra.', '¿Las fórmulas usan celdas? ¿El total coincide? ¿Corregiste los minutos después de probar?')
C('4.1', 'El riego de un club arranca a las seis aunque haya llovido toda la noche. ¿Qué tipo de control tiene y qué cambiarías?', 'Es un control por tiempo; conviene sumar un sensor de humedad para que no riegue con la tierra mojada.',
  'Una canilla de un baño público corta a los pocos segundos. ¿Qué la controla y qué ventaja tiene?', 'Un temporizador o mecanismo que mide la duración; ahorra agua porque nadie la deja abierta.',
  'comparar', 'Compará dos luces de pasillo.\n\nLa primera se prende de 20 a 6. La segunda se prende cuando detecta a alguien.\n\nArmá una tabla con qué decide cada una, cuándo gasta más, qué pasa si falla y cuál elegirías.',
  'La primera decide con el reloj y gasta toda la noche; la segunda decide con un sensor y gasta solo si pasa alguien, pero puede no detectar.',
  'el relevamiento de automatismos de tu casa o tu escuela', ['Buscá cinco aparatos que actúen solos, sin abrirlos ni tocar cables.', 'Anotá qué hace cada uno.', 'Clasificalos en control por tiempo o por sensor.', 'Elegí uno y escribí qué mejorarías.', 'Dibujá tu versión mejorada con sus partes señaladas.'],
  'microondas, timbre, heladera, luz con sensor y alarma; mejorar la luz para que no se apague con alguien adentro.', '¿Distinguiste reloj de sensor? ¿No tocaste nada eléctrico? ¿La mejora resuelve un problema real?')
C('4.2', 'Una estufa con termostato apaga al llegar a veinte grados. ¿Por qué se dice que trabaja en lazo cerrado?', 'Porque mide la temperatura que logró y usa ese dato para decidir si sigue o corta.',
  'Un molinillo muele treinta segundos y para, esté como esté el café. ¿Qué lazo es?', 'Lazo abierto, porque no comprueba el resultado y solo cuenta el tiempo.',
  'diagrama', 'Dibujá el lazo de un tanque de agua.\n\nUsá estos bloques: valor buscado, controlador, bomba, tanque y sensor de nivel. Uní con flechas y marcá la que lleva la realimentación.',
  'El valor buscado entra al controlador, que manda a la bomba; la bomba llena el tanque; el sensor mide y devuelve el dato al controlador.',
  'un juego de rol que simule un lazo cerrado', ['Repartí los papeles de sensor, controlador y actuador con otra persona o con muñecos.', 'Elegí qué van a controlar, como el nivel de un vaso con porotos.', 'Escribí la regla del controlador.', 'Jugá tres rondas y anotá cada medición.', 'Sacá porotos a mitad del juego y registrá cómo se corrige.'],
  'mantener diez porotos en un frasco: el sensor cuenta, el controlador compara y el actuador agrega.', '¿La regla es clara? ¿Se midió antes de actuar? ¿El sistema volvió al valor buscado?')
C('4.3', 'Un sensor avisa solamente si la tapa está puesta. ¿Qué clase de señal entrega y por qué?', 'Discreta, porque solo tiene dos estados posibles: puesta o no puesta.',
  'Una balanza informa gramo por gramo. ¿Por qué no alcanza con una señal de sí o no?', 'Porque importa cuánto pesa, y eso pide una señal que pueda tomar muchos valores.',
  'representar', 'Representá las dos señales.\n\nDurante una tarde anotaron la temperatura cada hora (18, 21, 23, 22, 19) y si la ventana estaba abierta (no, sí, sí, sí, no). Hacé un gráfico para cada dato y explicá la diferencia.',
  'La temperatura es una línea que sube y baja pasando por valores intermedios; la ventana es un gráfico escalonado de solo dos niveles.',
  'un indicador casero de claridad y umbral', ['Elegí una ventana y observala en cinco momentos del día.', 'Puntuá la claridad del 0 al 10 en cada momento.', 'Dibujá una escala de cartulina con una flecha móvil.', 'Marcá el umbral a partir del cual prenderías una lámpara.', 'Armá la tabla que muestre la decisión de cada momento.'],
  'escala de cartulina con un broche como flecha y el umbral en 4.', '¿La escala tiene un mínimo y un máximo? ¿El umbral se entiende? ¿Cada decisión respeta la regla?')
C('4.4', 'Una cinta automática se detiene sola y no hay nada trabado. ¿Qué haría quien supervisa antes de volver a encenderla?', 'Revisar la causa sin tocar partes en movimiento, avisar y registrar lo ocurrido antes de reiniciar.',
  '¿Qué debe decidir quien programa la puerta automática de un supermercado?', 'Cuándo abrir, cuánto tiempo quedar abierta y que no cierre si detecta a alguien.',
  'falla', 'Encontrá las fallas.\n\nRegla de un invernadero: si la temperatura es menor que 30, abrir la ventana; si llueve, abrir la ventana; nadie revisa los sensores.\n\nReescribila corregida y explicá cada cambio.',
  'Abrir si la temperatura es mayor que 30, cerrar si llueve y revisar los sensores cada semana.',
  'el manual de un sistema automático inventado', ['Inventá un sistema para un problema de tu casa o tu escuela.', 'Escribí al menos tres reglas con «si… entonces…».', 'Indicá qué hace quien programa y qué hace quien supervisa.', 'Anotá dos fallas posibles y cómo detenerlo en forma segura.', 'Pedile a otra persona que actúe el sistema siguiendo tu manual y corregí lo confuso.'],
  'un recordatorio de regar con luces de colores, simulado con tarjetas.', '¿Las reglas no se contradicen? ¿Se puede detener? ¿La otra persona entendió sin explicaciones?')

TIT = {3: 'Nivel jefe: planificar proyectos', 4: 'Nivel jefe: control automático'}
for num, L, A, EX in ((3, L3, A3, E3), (4, L4, A4, E4)):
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
