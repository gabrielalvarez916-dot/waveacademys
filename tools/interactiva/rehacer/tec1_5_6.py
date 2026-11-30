# -*- coding: utf-8 -*-
# Tecnología I (Avanzado) · Misiones 5 y 6: lección interactiva (escrita en sesión), 4 actividades por nivel, generales y examen.
# Las clases animadas y la carpeta NO se tocan.
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tec1_3_4 import *

# =====================================================================================================
# MISIÓN 5 · CONVERSIÓN DE ENERGÍA
# =====================================================================================================
L5 = {}
L5['1'] = {'temas': [
 T('Cinco formas de energía',
   m('formas_energia'),
   clas('¿Qué forma de energía aparece sobre todo en cada caso?', ['Térmica', 'Mecánica', 'Química'], [['El calor de una taza de té', 0], ['El calor de la arena al mediodía', 0], ['Una hamaca que va y viene', 1], ['Una pelota rodando', 1], ['La nafta guardada en un tanque', 2], ['Una banana antes de comerla', 2]]),
   ('Forma de energía', 'Una forma de energía es la manera en que la energía se presenta, por ejemplo como electricidad, calor, luz, movimiento o reserva química.'),
   'Reconocer la forma ayuda a entender qué hace un objeto. Para eso conviene mirar de dónde viene la energía y qué efecto se nota, porque en un mismo aparato pueden aparecer varias formas al mismo tiempo.',
   ['Si llega por un cable o una pila al circuito: eléctrica.', 'Si se nota como calor: térmica; si es movimiento: mecánica.', 'Si está guardada en comida, combustible o batería: química.']),
 T('Conversión: qué entra y qué sale',
   m('conversor', items=['secador', 'dinamo']),
   unir('Uní cada aparato con su conversión principal.', [['Licuadora', 'Eléctrica en mecánica'], ['Estufa a leña', 'Química en térmica'], ['Farol de calle', 'Eléctrica en luminosa']], [['Calefón solar', 'Luminosa en térmica'], ['Plancha', 'Eléctrica en térmica'], ['Molino de viento que mueve una bomba', 'Mecánica del aire en mecánica de la bomba']]),
   ('Conversión de energía', 'Una conversión de energía es el cambio de una forma de energía en otra, que ocurre en un aparato o en un proceso.'),
   'La energía no aparece de la nada ni se pierde en la nada: se transforma. Por eso para analizar un aparato se pregunta primero qué forma recibe y después qué formas entrega, incluidas las que nadie estaba buscando.',
   ['Entra: la forma de energía que el aparato recibe.', 'Sale: la que buscamos y también las otras.', 'Error típico: decir que un aparato fabrica energía de la nada.']),
 T('Cadenas de conversión',
   m('cadena_viva', p=[{'rot': 'ESLABÓN 1', 'r': [['🥪', 'comida: química']], 't': 'Seguimos la energía de una bici con luz. Empieza <b>guardada en la comida</b>.'}, {'rot': 'ESLABÓN 2', 'r': [['🥪', 'química'], ['🦵', 'mecánica: pedaleo']], 't': 'El cuerpo la usa y pedalea: ahora hay <b>energía mecánica</b>. El cuerpo además se calienta.'}, {'rot': 'ESLABÓN 3', 'r': [['🥪', 'química'], ['🦵', 'mecánica'], ['⚡', 'eléctrica: dínamo']], 't': 'La rueda mueve un <b>dínamo</b>, un pequeño generador, que entrega <b>electricidad</b>.'}, {'rot': 'ESLABÓN 4', 'r': [['🥪', 'química'], ['🦵', 'mecánica'], ['⚡', 'eléctrica'], ['💡', 'luminosa']], 't': 'La luz de la bici convierte la electricidad en <b>luz</b> y algo de calor.'}, {'rot': 'LA CADENA ENTERA', 'r': [['🥪', 'química'], ['🦵', 'mecánica'], ['⚡', 'eléctrica'], ['💡', 'luminosa']], 't': 'Lo que <b>sale</b> de un eslabón es lo que <b>entra</b> en el siguiente. En cada paso sale también algo de calor.'}]),
   ordena('Ordená cada cadena de conversión.', ['Energía química en una pila', 'Energía eléctrica en el circuito', 'Energía mecánica en un autito'], ['Energía luminosa que llega a un panel', 'Energía eléctrica en los cables', 'Energía mecánica en una bomba de agua']),
   ('Cadena de conversión', 'Una cadena de conversión es una serie de cambios en la que la forma de energía que sale de un paso entra en el siguiente.'),
   'Dibujarla con flechas deja ver todo el camino y no solo el resultado final. Se escribe en orden, desde la energía de partida hasta el efecto que se quiere, y al costado se anotan las salidas que no se buscaban.',
   ['Cada flecha es una conversión.', 'Se empieza por la energía que hay al principio.', 'Las salidas no buscadas se anotan aparte.'])],
 'recuerda': [
  R('Formas de energía', 'Las formas de energía incluyen la eléctrica, la térmica, la luminosa, la mecánica y la química.', 'Una pila guarda energía química.'),
  R('Conversión', 'En una conversión una forma de energía cambia en otra por medio de un aparato o un proceso.', 'Eléctrica en luz.'),
  R('Entra y sale', 'Para analizar un aparato se anota qué forma de energía entra y todas las formas que salen.', 'Televisor: luz, sonido y calor.'),
  R('Cadena', 'Una cadena de conversión une varios cambios seguidos y muestra el camino completo de la energía.', 'Comida, pedaleo, electricidad y luz.')]}

L5['2'] = {'temas': [
 T('Energía útil y energía no aprovechada',
   m('energia_util', items=['cargador', 'radio']),
   eleg('Elegí cuál es la energía útil en cada aparato.', [
     ('Una batidora hace girar sus paletas, hace ruido y se calienta.', ['El movimiento de las paletas', 'El calor del motor', 'El ruido'], 'Pensá para qué se la usa.'),
     ('Una estufa eléctrica calienta un cuarto y además brilla un poco.', ['El calor que da', 'El brillo', 'La electricidad que todavía no entró'], 'Para eso se la prende.'),
     ('Un reflector ilumina una cancha y su carcasa quema al tacto.', ['La luz', 'El calor de la carcasa', 'El peso del reflector'], 'Buscá el objetivo.')]),
   ('Energía útil', 'La energía útil es la parte de la energía que entra a un aparato y termina haciendo lo que queríamos que hiciera.'),
   'Cuál es la útil depende del objetivo. El calor sobra en una lámpara, pero es justamente lo que se busca en una estufa. La parte no aprovechada no desaparece: sale al ambiente en otra forma, muchas veces como calor.',
   ['Primero preguntá para qué sirve el aparato.', 'Útil más no aprovechada da lo que entró.', 'Error típico: creer que la parte no aprovechada se destruye.']),
 T('Calcular la eficiencia',
   m('eficiencia', caso='bomba'),
   m('eficiencia_x'),
   ('Eficiencia', 'La eficiencia indica qué porcentaje de la energía que entra en un aparato se aprovecha como energía útil para su objetivo.'),
   'Se calcula dividiendo la energía útil por la energía que entra y multiplicando por cien. Los dos datos tienen que estar en la misma unidad, y el resultado permite comparar aparatos que hacen el mismo trabajo.',
   ['Eficiencia = útil ÷ entra × 100.', 'Más eficiencia: se aprovecha una parte mayor.', 'Error típico: dividir por la energía no aprovechada.']),
 T('Usar mejor la energía',
   m('casa_aislada'),
   clas('¿La acción evita pérdidas de calor en invierno o deja que se escape?', ['Evita pérdidas', 'Deja escapar calor'], [['Poner un burlete debajo de la puerta', 0], ['Cerrar la cortina gruesa de noche', 0], ['Agregar material aislante en el techo', 0], ['Tapar una rendija de la ventana', 0], ['Dejar la puerta de calle abierta', 1], ['Dejar un vidrio roto sin cambiar', 1], ['Tener la ventana abierta toda la tarde con la estufa encendida', 1], ['Calentar un cuarto con la puerta al patio abierta', 1]]),
   ('Ahorro de energía', 'Ahorrar energía es lograr lo que se necesita usando menos, ya sea con aparatos más eficientes, con menos pérdidas o con mejores costumbres.'),
   'Ningún aparato ni edificio aprovecha todo, pero muchas pérdidas se pueden reducir. Antes de cambiar algo conviene mirar dónde se va la energía y cuánto tiempo se usa cada artefacto en un día cualquiera.',
   ['Elegir aparatos que hagan lo mismo con menos.', 'Evitar que el calor o el frío se escapen.', 'Apagar lo que no se está usando; si ventilás con gas, hacelo siempre: es por seguridad.'])],
 'recuerda': [
  R('Energía útil', 'La energía útil es la parte que cumple el objetivo para el que se usa un aparato.', 'La luz de un velador.'),
  R('No aprovechada', 'La energía no aprovechada sale en otras formas, como calor o ruido, y no se destruye.', 'El motor que se calienta.'),
  R('Eficiencia', 'La eficiencia se calcula dividiendo la energía útil por la que entra y multiplicando por cien.', '60 de 80 J es 75 %.'),
  R('Ahorrar', 'Para ahorrar energía se eligen aparatos más eficientes, se reducen pérdidas y se apaga lo innecesario.', 'Aislar un techo.')]}

L5['3'] = {'temas': [
 T('Renovables y no renovables',
   m('fuentes_energia'),
   clas('¿La fuente que usa cada instalación es renovable o no renovable?', ['Renovable', 'No renovable'], [['Un molino de viento para sacar agua', 0], ['Un calefón que usa el sol', 0], ['Una rueda movida por un arroyo', 0], ['Un horno que quema restos de poda que se vuelve a plantar', 0], ['Un generador a gasoil', 1], ['Una caldera a carbón mineral', 1], ['Una cocina a gas natural', 1], ['Una central que usa uranio', 1]]),
   ('Fuente renovable', 'Una fuente renovable se repone de forma natural o no se agota al ritmo en que la usamos, como el sol o el viento.'),
   'Las no renovables existen en una cantidad que tarda muchísimo en formarse o que directamente no vuelve a formarse. Entre ellas están los combustibles fósiles y el uranio, así que cada parte usada ya no está disponible.',
   ['La pregunta clave es si se repone.', 'Fósiles: petróleo, gas natural y carbón mineral.', 'La biomasa es renovable si lo que se corta se vuelve a producir.']),
 T('Cada fuente tiene su impacto',
   m('impacto_fuente'),
   m('impacto_fuente_x'),
   ('Impacto ambiental', 'El impacto ambiental es el cambio que una actividad produce en el ambiente, como gases en el aire, residuos o terrenos modificados.'),
   'Que una fuente sea renovable no quiere decir que no afecte nada. También hay que mirar cuándo está disponible: algunas dependen del clima o de la hora, y esas son intermitentes aunque no quemen ningún combustible.',
   ['El dióxido de carbono contribuye al calentamiento global.', 'Intermitente: no está disponible todo el tiempo.', 'Error típico: creer que renovable significa sin impacto.']),
 T('Comparar para un lugar concreto',
   m('matriz_decision', caso={'alts': [['☀️', 'paneles y baterías'], ['🌬️', 'molino y baterías'], ['⛽', 'generador a gasoil']], 'crit': ['Sirve en un lugar soleado y con poco viento', 'Pocos gases al funcionar', 'Costo de empezar', 'Facilidad de cuidado'], 'pts': [[3, 1, 3], [3, 3, 1], [1, 1, 3], [3, 2, 2]]}),
   m('matriz_decision_x', crit=['Disponibilidad', 'Cuidado del ambiente', 'Costo (3 = más barato)'], alts=[[['🌿', 'plan verde'], ['🌻', 'plan sol'], ['🌊', 'plan río']], [['🍎', 'plan manzana'], ['🍐', 'plan pera'], ['🍇', 'plan uva']]]),
   ('Comparar fuentes', 'Comparar fuentes es puntuar varias opciones con los mismos criterios, teniendo en cuenta el lugar, la disponibilidad, los impactos y el costo.'),
   'Una fuente que conviene en un sitio puede no servir en otro. Por eso primero se anotan los datos del lugar, como el sol, el viento, el agua y los horarios en que se necesita la electricidad, y recién después se puntúa.',
   ['Mismos criterios para todas las opciones.', 'Anotá lo bueno y lo que se pierde con la elegida.', 'Si cambian los datos del lugar, puede cambiar la decisión.'])],
 'recuerda': [
  R('Renovables', 'Las fuentes renovables se reponen de forma natural, como el sol, el viento, el agua y la biomasa bien manejada.', 'El viento.'),
  R('No renovables', 'Las no renovables, como los combustibles fósiles y el uranio, no se reponen al ritmo en que se usan.', 'El petróleo.'),
  R('Impacto', 'Toda fuente tiene algún impacto o límite, aunque algunas no emitan gases mientras generan electricidad.', 'Una represa inunda terrenos.'),
  R('Elegir', 'La fuente que conviene se elige comparando criterios con los datos del lugar donde se va a usar.', 'Sol, viento y horarios.')]}

L5['4'] = {'temas': [
 T('Cómo se genera',
   m('central_electrica'),
   m('central_electrica_x'),
   ('Generador', 'Un generador es una máquina que convierte energía mecánica de giro en energía eléctrica, y en muchas centrales lo mueve una turbina.'),
   'En las centrales con turbina cambia lo que la empuja, pero la idea se repite: algo hace girar las paletas y ese giro llega al generador. En las térmicas, el vapor se obtiene calentando agua con combustible o con energía nuclear.',
   ['Térmica: la empuja el vapor.', 'Hidroeléctrica: el agua; eólica: el viento.', 'El panel solar no usa turbina.']),
 T('Cómo se transporta',
   m('red_electrica'),
   ordena('Ordená el recorrido de la electricidad.', ['La central genera electricidad', 'Un transformador sube la tensión', 'Las líneas de alta tensión la transportan', 'Otro transformador baja la tensión', 'La red la reparte a las casas'], ['Un parque solar produce electricidad', 'Se eleva la tensión', 'Viaja muchos kilómetros', 'Se reduce la tensión cerca del pueblo', 'Llega a los hogares']),
   ('Transformador', 'Un transformador es un aparato que sube o baja la tensión eléctrica según lo que se necesita en cada tramo de la red.'),
   'Se sube la tensión para recorrer distancias largas con menos pérdidas en los cables, y se la baja antes de repartirla porque con valores tan altos no se la podría usar en las casas. Aun así, la tensión de un enchufe también es peligrosa.',
   ['Sube a la salida de la central.', 'Baja cerca de donde se consume.', 'Nunca se toca ni se abre una instalación eléctrica.']),
 T('Cómo se almacena',
   m('almacenar_energia'),
   eleg('Elegí la explicación correcta.', [
     ('Una casa aislada con paneles necesita luz de noche. ¿Qué le permite usar lo generado de día?', ['Un banco de baterías', 'Un cable más grueso', 'Un panel pintado de otro color'], 'Hace falta guardar.'),
     ('Sobra electricidad a la madrugada en una zona con dos embalses a distinta altura. ¿Qué se puede hacer?', ['Bombear agua al embalse de arriba', 'Vaciar el embalse de arriba sin generar', 'Subir la tensión de las casas'], 'El agua en altura guarda energía.'),
     ('¿En qué forma queda la energía dentro de una batería cargada?', ['Como energía química', 'Como luz encerrada', 'Como viento comprimido'], 'Mirá el rótulo de la batería.')]),
   ('Almacenamiento', 'Almacenar energía es convertirla a una forma que se pueda guardar para volver a obtener electricidad en el momento en que haga falta.'),
   'En una batería queda como energía química, y en el sistema de bombeo queda en el agua que está en altura. Los dos permiten usar más tarde lo que sobró, aunque en cada ida y vuelta una parte no se recupera.',
   ['Batería: energía química.', 'Bombeo: agua arriba que después baja y genera.', 'Guardar tiene un límite de capacidad y algunas pérdidas.'])],
 'recuerda': [
  R('Generar', 'En muchas centrales una turbina gira y mueve un generador, que produce la electricidad a partir de ese movimiento.', 'El viento mueve las palas.'),
  R('Panel solar', 'El panel solar convierte la luz directamente en electricidad, sin turbina ni generador que gire.', 'Panel en un techo.'),
  R('Transportar', 'Los transformadores suben la tensión para viajar lejos con menos pérdidas y la bajan antes de repartirla.', 'Líneas de alta tensión.'),
  R('Almacenar', 'La energía se puede guardar en baterías o bombeando agua hacia arriba para generar más tarde.', 'Usar de noche lo del día.')]}

A5 = {
'1': [
 MC('[[bloques_proceso:exprimir|m:naranja|e:electricidad>m:jugo|e:movimiento|e:calor]] En el diagrama de un exprimidor, ¿cuál es la salida de energía que se busca?', ['El movimiento', 'El calor', 'La electricidad'], 'El movimiento', 'Se busca que gire para exprimir; el calor sale sin buscarlo.'),
 CLA('[[esquema]] ¿En qué forma está la energía que usa cada objeto para funcionar?', ['Eléctrica', 'Química', 'Luminosa'], [('Una heladera enchufada', 'Eléctrica'), ('Un farol a querosén', 'Química'), ('Una calculadora solar', 'Luminosa'), ('Un brasero con carbón', 'Química'), ('Un router enchufado', 'Eléctrica')], 'Se mira lo que entra.'),
 KW('Lautaro dice: «El panel del techo inventa energía». Corregilo y nombrá la conversión.', 'Decí qué entra y qué sale.', [['convierte', 'transforma*', 'conversi*', 'cambia'], ['luz', 'luminosa', 'sol'], ['eléctric*', 'electric*']], 2, 'No la inventa: convierte energía luminosa en eléctrica.', 'error'),
 ORD('[[etapas]] Ordená la cadena de energía de un timbre a pilas.', ['Química guardada en la batería', 'Eléctrica en el circuito', 'Mecánica en la parte que vibra', 'Sonido que llega al oído'], 'La salida de cada paso entra en el siguiente.')],
'2': [
 MC('[[grafico_barras:A=30,B=70,C=50,valores]] El gráfico muestra la energía útil, en joules, de tres motores. A cada uno le entraron 100 J. ¿Cuál es más eficiente?', ['El B', 'El A', 'El C'], 'El B', 'Con la misma entrada, el que entrega más energía útil.', 'analizar'),
 SA('Un molinillo recibe 500 J y entrega 350 J útiles. ¿Qué porcentaje de eficiencia tiene? Escribí el número.', ['70', '70 %', '70%', '70 por ciento'], '350 ÷ 500 × 100 = 70 %.'),
 LIN('[[error]] Revisá la cuenta de un aparato que recibe 400 J y entrega 100 J útiles. Tocá la línea equivocada.', ['Entran 400 J y son útiles 100 J.', 'No se aprovechan 300 J.', 'La eficiencia es 100 ÷ 300 × 100.', 'La respuesta tiene que quedar entre 0 y 100 %.'], [2], 'Se divide por lo que entra: 400.'),
 CLA('[[comparar]] En un velador, ¿cada energía es la que entra, la útil o la que no se aprovecha?', ['Entra', 'Útil', 'No aprovechada'], [('Electricidad del enchufe', 'Entra'), ('Luz sobre el libro', 'Útil'), ('Calor en la pantalla del velador', 'No aprovechada')], 'La útil es la que cumple el objetivo.')],
'3': [
 UNI('[[causas]] Uní cada instalación con su impacto o límite.', [('Paneles en un campo', 'No generan de noche'), ('Represa en un valle', 'Queda tierra bajo el agua'), ('Caldera a carbón', 'Larga dióxido de carbono'), ('Reactor nuclear', 'Quedan residuos radiactivos')], 'Cada fuente tiene su costado a cuidar.', 'analizar'),
 MC('[[comparar]] Una isla tiene viento fuerte casi todo el año, cielo nublado y ningún río. Quiere quemar menos combustible. ¿Qué conviene estudiar primero?', ['Un parque eólico con respaldo', 'Una represa', 'Solo paneles sin respaldo'], 'Un parque eólico con respaldo', 'Se elige con los datos del lugar y pensando en los momentos sin viento.', 'analizar'),
 KW('Brenda dice que un molino de viento, como es renovable, no afecta nada ni tiene límites. Respondele.', 'Pensá en lo que puede molestar y en cuándo no genera.', [['ave*', 'pájaro*', 'pajaro*', 'ruido', 'paisaje', 'espacio', 'terreno*', 'impacto*'], ['viento', 'intermitente', 'no siempre', 'depende']], 2, 'Puede afectar aves, hace ruido, ocupa lugar y depende del viento.', 'error'),
 TF('El gas natural es una fuente renovable porque se extrae todos los días.', 'Falso', 'Sacarlo seguido no hace que se reponga.', 'aplicar')],
'4': [
 ORD('[[etapas]] Ordená lo que pasa en una central térmica.', ['Se quema combustible', 'El agua se convierte en vapor', 'El vapor hace girar la turbina', 'La turbina mueve el generador', 'Sale electricidad hacia la red'], 'El calor produce vapor y el vapor mueve la turbina.'),
 MC('[[comparar]] Hay que enviar la misma potencia a un pueblo lejano. Opción 1: subir la tensión para el viaje y bajarla al llegar. Opción 2: mandarla con tensión baja todo el camino. ¿Cuál pierde menos en los cables?', ['La opción 1', 'La opción 2', 'Las dos pierden igual'], 'La opción 1', 'Con más tensión circula menos corriente y hay menos pérdida.', 'analizar'),
 LIN('[[error]] Revisá el folleto de una cooperativa y tocá la línea equivocada.', ['En la represa el agua mueve la turbina.', 'La turbina hace girar el generador.', 'El panel solar genera porque su turbina gira.', 'Cerca de las casas se baja la tensión.'], [2], 'El panel solar no tiene turbina.'),
 UNI('[[causas]] Uní cada necesidad con la parte del sistema que la resuelve.', [('Mover el generador con el viento', 'Turbina'), ('Cambiar la tensión', 'Transformador'), ('Usar de noche lo que sobró de día', 'Batería'), ('Llevar la electricidad lejos', 'Líneas de la red')], 'Cada parte cumple una función.')],
'5': [
 MC('[[bloques_proceso:calentar agua|m:agua fría|e:luz del sol>m:agua caliente|e:calor que se escapa]] ¿Qué conversión busca el equipo del diagrama?', ['De luminosa a térmica', 'De eléctrica a mecánica', 'De química a luminosa'], 'De luminosa a térmica', 'Entra luz del sol y se busca calentar agua.'),
 CLA('[[esquema]] ¿Cada frase habla de generar, transportar o almacenar?', ['Generar', 'Transportar', 'Almacenar'], [('El vapor mueve una turbina', 'Generar'), ('Un transformador eleva la tensión antes del viaje', 'Transportar'), ('Un banco de baterías se carga al mediodía', 'Almacenar'), ('Los paneles reciben luz', 'Generar'), ('Se bombea agua hacia arriba con la energía que sobra', 'Almacenar')], 'Son tres momentos del sistema.'),
 SA('Una batidora recibe 60 J y entrega 45 J de movimiento útil. ¿Cuál es su eficiencia en %?', ['75', '75 %', '75%', '75 por ciento'], '45 ÷ 60 × 100 = 75 %.'),
 MS('Una escuela quiere gastar menos energía. ¿Qué medidas apuntan a eso?', ['Apagar luces en aulas vacías', 'Tapar rendijas por donde entra frío', 'Comparar el consumo de aparatos que hacen lo mismo', 'Dejar la estufa encendida con la puerta de calle abierta', 'Encender luces de día con las persianas cerradas'], ['Apagar luces en aulas vacías', 'Tapar rendijas por donde entra frío', 'Comparar el consumo de aparatos que hacen lo mismo'], 'Se reducen usos innecesarios y pérdidas.')],
}
E5 = [
 [1, SA('¿Qué forma de energía está guardada en los alimentos y en los combustibles?', ['química', 'quimica', 'energía química', 'energia quimica', 'la química', 'la quimica'], 'Es energía química.', 'recordar')],
 [1, UNI('Uní cada objeto con la conversión que se busca.', [('Exprimidor eléctrico', 'Eléctrica en mecánica'), ('Cafetera eléctrica', 'Eléctrica en térmica'), ('Vela', 'Química en luminosa')], 'Se mira qué entra y qué se busca.', 'aplicar')],
 [1, KW('Una radio a pilas suena y se entibia. Describí su cadena de energía, desde la pila.', 'Empezá por lo que guarda la pila.', [['químic*', 'quimic*'], ['eléctric*', 'electric*'], ['sonido', 'calor', 'térmic*', 'termic*', 'mecánic*', 'mecanic*']], 3, 'Química, después eléctrica, y salen sonido y calor.', 'analizar')],
 [2, SA('Una cortadora de pasto recibe 1500 J y aprovecha 900 J. ¿Qué eficiencia tiene en %?', ['60', '60 %', '60%', '60 por ciento'], '900 ÷ 1500 × 100 = 60 %.', 'aplicar')],
 [2, MC('El motor A recibe 200 J y entrega 120 J útiles. El motor B recibe 100 J y entrega 80 J útiles. ¿Cuál es más eficiente?', ['El B', 'El A, porque entrega más joules', 'Son iguales'], 'El B', 'A tiene 60 % y B tiene 80 %.', 'analizar')],
 [2, KW('Sofi afirma que la energía que un motor no aprovecha desaparece. Corregila.', 'Pensá en qué se nota al tocar un motor que trabajó.', [['calor', 'ruido', 'térmic*', 'termic*'], ['no desaparece', 'transforma*', 'convierte', 'sale', 'ambiente', 'otra*']], 2, 'Sale al ambiente en otras formas, como calor.', 'error')],
 [3, CLA('Clasificá cada fuente.', ['Renovable', 'No renovable'], [('Sol', 'Renovable'), ('Carbón mineral', 'No renovable'), ('Viento', 'Renovable'), ('Uranio', 'No renovable')], 'Se mira si se repone.', 'recordar')],
 [3, MC('Un paraje necesita electricidad sobre todo de noche y quiere usar paneles. ¿Qué le falta prever a un plan que solo pone paneles?', ['Cómo tener energía cuando no hay sol', 'Un color distinto para los paneles', 'Una turbina dentro de cada panel'], 'Cómo tener energía cuando no hay sol', 'Hace falta almacenamiento o un respaldo.', 'analizar')],
 [3, TF('Una central nuclear emite mucho dióxido de carbono mientras genera, y ese es su único problema.', 'Falso', 'Casi no emite al generar, pero deja residuos radiactivos.', 'error')],
 [4, ORD('Ordená el viaje de la electricidad.', ['Generación en la central', 'Suba de tensión', 'Transporte por alta tensión', 'Baja de tensión', 'Consumo en las casas'], 'Se sube antes de viajar y se baja antes de repartir.', 'aplicar')],
 [4, SA('¿Cómo se llama el aparato que sube o baja la tensión eléctrica?', ['transformador', 'el transformador', 'un transformador'], 'Es el transformador.', 'recordar')],
 [4, MS('¿Qué afirmaciones sobre la generación y el almacenamiento son correctas?', ['El viento puede hacer girar una turbina', 'Una batería guarda energía química', 'El agua bombeada hacia arriba puede generar después', 'El panel solar necesita vapor', 'Almacenar no tiene ninguna pérdida ni límite'], ['El viento puede hacer girar una turbina', 'Una batería guarda energía química', 'El agua bombeada hacia arriba puede generar después'], 'El panel no usa vapor y guardar tiene pérdidas y límites.', 'analizar')],
 [4, KW('Explicá cómo una represa llega a producir electricidad.', 'Seguí el recorrido del agua.', [['cae', 'caída', 'caida', 'baja'], ['turbina'], ['generador']], 3, 'El agua cae, hace girar la turbina y esta mueve el generador.', 'aplicar')],
]

# =====================================================================================================
# MISIÓN 6 · COMUNICACIÓN A DISTANCIA
# =====================================================================================================
L6 = {}
L6['1'] = {'temas': [
 T('La señal y el código',
   m('senal_codigo'),
   clas('¿Es la señal (lo que viaja) o el código (lo acordado sobre su significado)?', ['Señal', 'Código'], [['Un destello de linterna', 0], ['Un toque de silbato', 0], ['El humo que se ve a lo lejos', 0], ['Un golpe de tambor', 0], ['Acordar que un destello quiere decir «sí»', 1], ['La regla: tres silbidos avisan que hay que volver', 1], ['Una tabla que dice qué significa cada bandera', 1], ['Pactar que dos golpes significan «esperá»', 1]]),
   ('Señal y código', 'La señal es lo que viaja para llevar un mensaje, y el código es el acuerdo que dice qué significa cada señal.'),
   'La señal y el código se necesitan entre sí. Con una señal sin acuerdo, la otra persona nota que algo pasó pero no sabe qué quiere decir. Por eso quien envía y quien recibe tienen que conocer el mismo código antes de empezar.',
   ['Señal: se ve, se oye o llega como corriente.', 'Código: se acuerda antes entre las partes.', 'Error típico: usar «señal» y «código» como si fueran lo mismo.']),
 T('De las banderas al Morse',
   m('comunicacion_distancia', modo='codigos', desde=0, hasta=4, palabra='ISLA'),
   m('morse_palabra_x'),
   ('Código Morse', 'El código Morse representa letras mediante combinaciones de señales cortas y señales largas, llamadas puntos y rayas, separadas por pausas.'),
   'Antes de la electricidad se usaban humo, banderas, tambores y faros, cada uno hasta donde se pudiera ver u oír. El Morse se hizo famoso con el telégrafo, y además puede enviarse con luz o con sonido.',
   ['Punto: señal corta; raya: señal larga.', 'La pausa separa una letra de la siguiente.', 'La misma letra puede mandarse con luz, sonido o corriente.']),
 T('Elegir la señal según el lugar',
   m('elegir_senal'),
   eleg('Elegí la señal que mejor sirve en cada situación.', [
     ('Dos personas se ven desde lejos de día, al lado de una fiesta con música muy fuerte.', ['Una bandera o tarjeta grande de color', 'Un silbato suave', 'Un susurro'], 'La música tapa los sonidos.'),
     ('En una carpa, de noche y sin luz, alguien del otro lado de la lona tiene que enterarse.', ['Un silbato', 'Una tarjeta de color', 'Una seña con la mano'], 'No se ven.'),
     ('En una biblioteca hay que avisar sin hacer ruido a alguien que está a la vista.', ['Una seña con la mano', 'Un tambor', 'Un silbato'], 'No se puede usar sonido.')]),
   ('Señal adecuada', 'La señal adecuada es la que quien recibe puede percibir con claridad según la distancia, la luz, el ruido y los obstáculos del lugar.'),
   'No existe una señal que sea la mejor siempre. La niebla frena la vista, una máquina ruidosa tapa los sonidos y una pared corta la luz. Primero se describen las condiciones y después se elige y se prueba.',
   ['¿Se ven? Entonces sirve una señal visual.', '¿Hay mucho ruido? El sonido puede perderse.', 'Probá la señal en el lugar antes de confiar en ella.'])],
 'recuerda': [
  R('Señal', 'La señal es lo que viaja de un lugar a otro para llevar el mensaje, como luz, sonido o corriente.', 'Un toque de silbato.'),
  R('Código', 'El código es el acuerdo compartido que da un significado a cada una de las señales que se envían.', 'Tres silbidos: volver.'),
  R('Morse', 'El código Morse forma cada letra con señales cortas y largas separadas por pequeñas pausas.', 'Tres puntos es la S.'),
  R('Elegir señal', 'La señal se elige mirando la distancia, la luz, el ruido y los obstáculos que hay entre las personas.', 'Con niebla, la luz falla.')]}

L6['2'] = {'temas': [
 T('Las partes de una comunicación',
   m('comunicacion_distancia', modo='esquema', desde=0, hasta=5),
   unir('Uní cada parte con lo que ocurre en un aviso con banderines.', [['Emisor', 'La guardavidas que quiere avisar'], ['Canal', 'El aire, por donde llega la imagen del banderín'], ['Receptor', 'La persona que lo mira desde la orilla']], [['Codificar', 'Elegir el banderín que corresponde al mensaje'], ['Decodificar', 'Entender qué quiere decir el banderín'], ['Mensaje', 'La idea: hay peligro en el agua']]),
   ('Codificar y decodificar', 'Codificar es convertir un mensaje en señales según un código, y decodificar es recuperar el mensaje a partir de las señales recibidas.'),
   'El recorrido tiene un orden: alguien quiere comunicar algo, lo codifica, la señal viaja por un canal y otra persona la decodifica. Si una de esas partes falla, el mensaje puede no llegar o llegar cambiado.',
   ['Emisor envía y receptor recibe.', 'El canal es el camino de la señal.', 'Las dos partes usan el mismo código.']),
 T('Retransmitir para llegar más lejos',
   m('repetidora'),
   m('repetidora_x'),
   ('Retransmitir', 'Retransmitir es recibir una señal en un punto intermedio y volver a enviarla para que pueda llegar más lejos sin perderse.'),
   'La estación intermedia tiene que estar donde la señal todavía se entiende. Si se la pone demasiado lejos, ya no tiene nada claro que reenviar. En recorridos muy largos puede hacer falta una cadena de varias estaciones.',
   ['La señal pierde fuerza con la distancia.', 'La repetidora recibe y vuelve a enviar.', 'No cambia lo que dice el mensaje.']),
 T('Ruido y confirmación',
   m('ruido_senal'),
   eleg('Elegí qué conviene hacer frente al problema.', [
     ('Por una radio con estática te dictan un número y no oíste bien el final.', ['Pedir que lo repitan y decir qué entendiste', 'Inventar la parte que falta', 'Apagar la radio y suponer'], 'Hay que comprobar.'),
     ('Mandás un aviso importante y no sabés si llegó completo.', ['Pedir que te confirmen qué entendieron', 'Dar por hecho que llegó', 'Cambiar de mensaje sin avisar'], 'La confirmación cierra el recorrido.'),
     ('La niebla tapa los destellos de tu linterna y hay silbatos acordados.', ['Pasar el mensaje al silbato, con su código', 'Seguir igual sin comprobar', 'Usar destellos más cortos y seguidos'], 'Cambiá a un canal que se perciba.')]),
   ('Ruido', 'El ruido es cualquier interferencia que deforma o tapa una señal y puede hacer que el mensaje se entienda mal o no llegue.'),
   'En comunicación, ruido no significa solo un sonido fuerte. También lo son la estática de una radio o la niebla frente a una luz. Para defenderse se repite, se confirma o se cambia de canal cuando hace falta.',
   ['Mirá qué está deformando la señal.', 'Pedí confirmación en los mensajes importantes.', 'Si se cambia de canal, el código tiene que estar acordado.'])],
 'recuerda': [
  R('Partes', 'En una comunicación hay un emisor, un mensaje, un canal por donde viaja la señal y un receptor.', 'Guardavidas y bañista.'),
  R('Codificar', 'Codificar convierte el mensaje en señales y decodificar permite recuperarlo usando el mismo código.', 'Letras en destellos.'),
  R('Retransmitir', 'Retransmitir es recibir una señal en el camino y enviarla otra vez para que alcance más distancia.', 'Una antena intermedia.'),
  R('Ruido', 'El ruido es una interferencia que deforma la señal, y la confirmación ayuda a descubrir los errores.', 'Estática en una radio.')]}

L6['3'] = {'temas': [
 T('El telégrafo y su circuito',
   m('comunicacion_distancia', modo='telegrafo', desde=0, hasta=3),
   ordena('Ordená lo que pasa al enviar un punto por el telégrafo.', ['Se aprieta el manipulador', 'El circuito se cierra', 'Pasa corriente hasta el otro extremo', 'El electroimán atrae la pieza', 'Se oye un clic'], ['Se suelta el manipulador', 'El circuito se abre', 'Deja de pasar corriente', 'El electroimán deja de atraer']),
   ('Telégrafo', 'El telégrafo es un sistema que envía mensajes codificados mediante pulsos de corriente eléctrica que viajan por cables hasta un receptor.'),
   'El manipulador funciona como una llave que se aprieta y se suelta. Con el circuito cerrado pasa corriente y el electroimán del otro lado se activa. La duración de cada pulso permite distinguir un punto de una raya.',
   ['Circuito cerrado: pasa corriente.', 'Circuito abierto: no pasa.', 'El telégrafo no lleva la voz, lleva pulsos.']),
 T('Buscar la falla',
   m('falla_telegrafo'),
   m('falla_telegrafo_x'),
   ('Circuito cerrado', 'Un circuito cerrado es un camino completo, sin cortes, por el que la corriente puede salir de la pila, recorrer las partes y volver.'),
   'Cuando un telégrafo no responde, se piensa en el camino entero: la energía, la llave, los cables de ida y de vuelta y el receptor. Revisar de a una parte evita cambiar cosas que estaban funcionando bien.',
   ['Sin energía no hay corriente.', 'Un solo corte abre todo el circuito.', 'Anotá lo que observás antes de proponer la causa.']),
 T('El teléfono: dos transducciones',
   m('transduccion'),
   unir('Uní cada parte del teléfono con lo que hace.', [['Micrófono', 'Convierte sonido en señal eléctrica'], ['Cable', 'Lleva la señal eléctrica'], ['Auricular', 'Convierte señal eléctrica en sonido']], [['Voz de quien habla', 'Es sonido antes de entrar al aparato'], ['Señal en la línea', 'Cambia al ritmo de la voz'], ['Lo que llega al oído', 'Es sonido reconstruido']]),
   ('Transducción', 'La transducción es el cambio de una forma de señal en otra, como pasar de un sonido a una señal eléctrica que lo representa.'),
   'El teléfono necesita ese cambio dos veces: una al entrar la voz y otra al salir. Gracias a eso puede mandar la manera en que habla una persona, mientras que el telégrafo manda un código que alguien tiene que traducir.',
   ['Micrófono: de sonido a electricidad.', 'Auricular: de electricidad a sonido.', 'Error típico: confundir cuál es cuál.'])],
 'recuerda': [
  R('Telégrafo', 'El telégrafo envía pulsos eléctricos codificados por un cable, y el electroimán del receptor los hace notar.', 'Clic corto y clic largo.'),
  R('Circuito', 'La corriente circula solo si el circuito está cerrado, y un corte en cualquier parte lo interrumpe.', 'Un cable cortado.'),
  R('Falla', 'Para encontrar una falla se revisan una por una la energía, la llave, los cables y el receptor.', 'Primero la pila.'),
  R('Transducción', 'En el teléfono el micrófono pasa el sonido a señal eléctrica y el auricular hace el cambio inverso.', 'Voz que viaja por cable.')]}

L6['4'] = {'temas': [
 T('La central con operadora',
   m('operadora'),
   ordena('Ordená una llamada en una central manual.', ['Una persona levanta su teléfono', 'Aparece el aviso en el tablero', 'La operadora pregunta con quién quiere hablar', 'Conecta las dos líneas con un cable', 'Al terminar, saca el cable'], ['El tablero avisa que hay un pedido', 'La operadora atiende', 'Escucha a quién se busca', 'Une las líneas', 'Libera la conexión']),
   ('Central telefónica', 'Una central telefónica es el lugar donde llegan las líneas de muchos teléfonos para conectar entre sí las que quieren comunicarse.'),
   'Gracias a la central no hace falta un cable directo entre cada par de casas. En las centrales manuales la conexión dependía de una persona que escuchaba el pedido, tomaba una decisión y movía los cables en el tablero.',
   ['Cada teléfono tiene su línea hasta la central.', 'La operadora conectaba a mano.', 'Muchos pedidos juntos podían generar espera.']),
 T('El relé',
   m('rele_paso'),
   m('rele_paso_x'),
   ('Relé', 'Un relé es un interruptor que se acciona con un electroimán, de modo que una corriente de control abre o cierra otro circuito.'),
   'La ventaja es que nadie tiene que tocar el segundo circuito. Al combinar muchos relés, las señales que envía un teléfono pueden decidir qué líneas se unen, y así se construyeron centrales capaces de conectar de forma automática.',
   ['Corriente en el control: el electroimán atrae.', 'La pieza móvil cierra el otro circuito.', 'Sin control, ese circuito vuelve a abrirse.']),
 T('Qué cambió en el trabajo',
   m('antes_despues', caso='Una central deja de ser manual y pasa a usar relés.', filas=[['pedir una llamada', 'decirle el nombre a la operadora', 'marcar un número', 'Quien llama pasa a <b>marcar</b> el número en su aparato.'], ['unir las líneas', 'una persona mueve cables', 'los relés conectan', 'La tarea de <b>conectar a mano</b> la pasan a hacer los relés.'], ['cuidar la central', 'ordenar y revisar el tablero', 'mantener y reparar mecanismos', 'Cobra importancia un trabajo <b>técnico</b> de mantenimiento.'], ['puestos de operadora', 'muchas personas atendían', 'se necesitan muchas menos', 'Muchos puestos <b>se redujeron o desaparecieron</b>, y no todas las personas pasaron a las tareas nuevas.']], fin=['⚖️ Un cambio se analiza por lo que <b>mejora</b> y también por lo que les pasa a <b>las personas</b>.', 'Las dos partes forman parte de la respuesta.']),
   clas('¿Es una tarea de la central manual o de la automática?', ['Central manual', 'Central automática'], [['Preguntar en voz alta a quién se llama', 0], ['Enchufar un cable en el tablero', 0], ['Sacar a mano la conexión al terminar', 0], ['Marcar el número para que se conecte solo', 1], ['Conectar con relés las líneas', 1], ['Reparar un relé que dejó de responder', 1]]),
   ('Automatización', 'Automatizar es lograr que una máquina o un sistema haga por sí mismo una tarea que antes realizaba directamente una persona.'),
   'Un cambio así puede hacer más rápido un servicio y permitir más llamadas, y al mismo tiempo modificar empleos. Algunas tareas desaparecen, otras nuevas piden preparación distinta y el efecto no es igual para todas las personas.',
   ['Preguntá qué tarea dejó de hacerse a mano.', 'Buscá qué tareas nuevas aparecieron.', 'Mirá a quiénes benefició y a quiénes perjudicó.'])],
 'recuerda': [
  R('Operadora', 'En la central manual la operadora recibía el pedido y unía con cables las líneas que iban a hablar.', 'Tablero de enchufes.'),
  R('Relé', 'El relé es un interruptor con electroimán que permite manejar un circuito mediante la corriente de otro.', 'Cerrar sin tocar.'),
  R('Central automática', 'La central automática conecta las líneas con mecanismos y relés según las señales que envía el teléfono.', 'Marcar un número.'),
  R('Trabajo', 'La automatización redujo la conexión manual y muchos puestos, y dio importancia a tareas técnicas distintas.', 'Mantener la central.')]}

A6 = {
'1': [
 SA('[[morse:MIEL]] Un puesto de apicultores manda esta palabra con destellos. ¿Cuál es?', ['miel'], 'Dice MIEL.'),
 MC('[[comparar]] De noche, sin niebla, dos campamentos se ven a 400 m. Pueden usar una linterna o tarjetas de colores. ¿Qué conviene?', ['La linterna', 'Las tarjetas de colores', 'Las dos se ven igual'], 'La linterna', 'De noche las tarjetas casi no se distinguen.', 'analizar'),
 CLA('[[esquema]] En un juego acordaron avisos. Clasificá.', ['Señal', 'Código'], [('El sonido de una corneta', 'Señal'), ('«Una corneta larga quiere decir que terminó el juego»', 'Código'), ('Un pañuelo verde en alto', 'Señal'), ('«Pañuelo verde significa que se puede pasar»', 'Código')], 'Una viaja; el otro dice qué significa.'),
 KW('Iara hace señas inventadas desde la otra punta del patio y se queja porque nadie le entiende, aunque la ven. Explicá qué falta.', 'La señal se ve. Pensá en el otro elemento.', [['código', 'codigo', 'acuerd*', 'regla*', 'pactar*'], ['signific*', 'mism*', 'compart*', 'ambos', 'las dos', 'entend*', 'antes', 'conoc*']], 2, 'Falta un código acordado y conocido por las dos partes.', 'error')],
'2': [
 ORD('[[etapas]] Ordená un aviso con destellos.', ['Pensar el mensaje', 'Codificarlo en destellos', 'Enviar los destellos', 'Verlos del otro lado', 'Decodificar y entender el aviso'], 'Se codifica antes de enviar y se decodifica al recibir.'),
 UNI('[[causas]] Uní cada falla con la ayuda más directa.', [('La señal se apaga antes de llegar', 'Poner una estación intermedia'), ('La estática tapó una cifra', 'Pedir que la repitan'), ('No se sabe si se entendió bien', 'Pedir que digan qué recibieron'), ('La niebla no deja ver la luz', 'Cambiar a otro canal acordado')], 'Cada problema pide una respuesta distinta.', 'analizar'),
 LIN('[[error]] Tocá la línea equivocada del plan de avisos.', ['La emisora codifica el mensaje.', 'La señal viaja por el canal.', 'La repetidora va donde ya no llega nada de señal.', 'El receptor decodifica con el mismo código.'], [2], 'La repetidora tiene que recibir una señal todavía entendible.'),
 MC('[[comparar]] Plan A: mandar una sola vez un horario por una radio con estática. Plan B: mandarlo y pedir que lo repitan. ¿Cuál permite descubrir un error?', ['El plan B', 'El plan A', 'Los dos por igual'], 'El plan B', 'La confirmación muestra qué se entendió.', 'analizar')],
'3': [
 MC('En un telégrafo, una persona mantiene apretado el manipulador y todo está en buen estado. ¿Qué pasa en el receptor?', ['El electroimán se activa y atrae la pieza', 'El electroimán queda sin corriente', 'Se oye la voz de la persona'], 'El electroimán se activa y atrae la pieza', 'Con el circuito cerrado pasa corriente.'),
 LIN('[[error]] Tocá la línea equivocada sobre el telégrafo.', ['Al apretar el manipulador se cierra el circuito.', 'La corriente llega al electroimán.', 'El cable lleva la voz de quien aprieta.', 'Los pulsos siguen un código.'], [2], 'El telégrafo lleva pulsos, no la voz.'),
 UNI('[[causas]] Uní cada observación con una causa que la explica.', [('No hace clic y la pila está descargada', 'Falta energía'), ('No hace clic y un cable está partido', 'El circuito quedó abierto'), ('No hace clic porque nadie aprieta', 'Es lo esperado con la llave suelta'), ('Hace clic al apretar', 'El camino está cerrado')], 'Se mira energía, llave y camino.', 'analizar'),
 ORD('[[etapas]] Ordená el recorrido de la voz por un teléfono.', ['Una persona habla', 'El micrófono recibe el sonido', 'Se produce una señal eléctrica', 'La señal viaja por la línea', 'El auricular la convierte en sonido'], 'Hay dos transducciones, al entrar y al salir.')],
'4': [
 MC('[[rele:abierta]] Mirá la llave del circuito de control. ¿Qué pasa con el otro circuito que maneja este relé?', ['Queda abierto', 'Queda cerrado por el electroimán', 'Se cierra porque la llave está abierta'], 'Queda abierto', 'Sin corriente de control el electroimán no atrae.'),
 CLA('[[esquema]] Un club reemplaza al empleado que prende las luces por un reloj eléctrico que las prende solo. Clasificá lo que cambia.', ['Mejora posible', 'Problema a considerar'], [('Las luces se prenden a la misma hora', 'Mejora posible'), ('Una persona puede quedarse con menos horas de trabajo', 'Problema a considerar'), ('Si el reloj falla, nadie se entera enseguida', 'Problema a considerar'), ('Nadie tiene que acordarse cada tarde', 'Mejora posible')], 'Se miran las mejoras y también los problemas.', 'analizar'),
 KW('Valen escribe: «La central automática solo trajo ventajas y nadie perdió nada». Completá lo que falta.', 'Pensá en las operadoras.', [['operadora*', 'trabaj*', 'puesto*', 'emple*'], ['perdi*', 'perdie*', 'reduj*', 'menos', 'desaparec*', 'cambi*']], 2, 'Muchos puestos de operadora se redujeron o desaparecieron.', 'error'),
 UNI('[[causas]] Uní cada pieza o persona con su tarea en las centrales.', [('Operadora', 'Atender pedidos y mover cables'), ('Relé', 'Abrir o cerrar un circuito con un electroimán'), ('Personal técnico', 'Mantener y reparar la central'), ('Quien llama a una central automática', 'Marcar el número')], 'Cada uno cumple una tarea distinta.')],
'5': [
 SA('[[morse:NOTA]] Antes de un acto, alguien pide algo con golpes cortos y largos. ¿Qué palabra es?', ['nota'], 'Dice NOTA.'),
 MS('Dos puestos de un parque grande, con árboles en el medio, quieren avisarse. ¿Qué conviene definir antes de empezar?', ['Qué señal se puede percibir en ese lugar', 'Qué significa cada señal', 'Cómo se confirma que llegó', 'De qué color es la ropa de cada uno', 'Que cada puesto invente su propio código'], ['Qué señal se puede percibir en ese lugar', 'Qué significa cada señal', 'Cómo se confirma que llegó'], 'Señal, código compartido y confirmación.'),
 ORD('[[etapas]] Ordená estos medios según cómo aparecieron en lo que estudiamos.', ['Señales a la vista, como humo o banderas', 'Telégrafo eléctrico con código', 'Teléfono que lleva la voz', 'Centrales automáticas que reemplazan conexiones manuales'], 'Primero las señales a distancia sin electricidad y después los sistemas eléctricos.'),
 CLA('[[esquema]] ¿Cada elemento usa o cambia electricidad de qué manera?', ['Transduce sonido', 'Abre o cierra un circuito'], [('Micrófono', 'Transduce sonido'), ('Auricular', 'Transduce sonido'), ('Manipulador', 'Abre o cierra un circuito'), ('Contacto de un relé', 'Abre o cierra un circuito')], 'Unos cambian la forma de la señal y otros cortan o cierran el camino.', 'analizar')],
}
E6 = [
 [1, SA('¿Cómo se llama el acuerdo que dice qué significa cada señal?', ['código', 'codigo', 'el código', 'el codigo', 'un código', 'un codigo'], 'Es el código.', 'recordar')],
 [1, MC('Un guardaparque tiene que avisar a otro que está detrás de una loma cercana. No se ven y no hay ruido. ¿Qué señal conviene probar?', ['Un silbato', 'Una bandera', 'Una seña con las manos'], 'Un silbato', 'Sin verse, sirve el sonido cercano.', 'aplicar')],
 [1, KW('Dos amigas inventan un sistema con luces. Explicá qué tiene que hacer cada una para entenderse.', 'Pensá en lo que se acuerda antes.', [['código', 'codigo', 'acuerd*', 'regla*'], ['signific*', 'quiere decir'], ['las dos', 'mismo', 'compart*', 'ambas', 'antes']], 2, 'Tienen que compartir un código que diga qué significa cada señal.', 'aplicar')],
 [2, UNI('Uní cada término con su significado.', [('Codificar', 'Pasar un mensaje a señales'), ('Decodificar', 'Recuperar el mensaje desde las señales'), ('Retransmitir', 'Recibir y volver a enviar')], 'Cada acción ocurre en un momento distinto.', 'aplicar')],
 [2, MC('Entre dos radios la señal llega entendible hasta un cerro del medio, pero no más allá. ¿Qué conviene?', ['Poner una repetidora en el cerro', 'Ponerla detrás de la radio que envía', 'Cambiar el significado de las palabras'], 'Poner una repetidora en el cerro', 'Ahí todavía se entiende y puede reenviarse.', 'analizar')],
 [2, KW('Un pedido de «60 vasos» se entendió como «6 vasos» por la interferencia. Proponé cómo evitar que pase sin que nadie lo note.', 'Pensá en qué puede hacer quien recibe.', [['confirm*', 'repet*', 'repit*', 'devolver*', 'preguntar*'], ['entend*', 'recib*', 'número', 'numero', 'cantidad', 'error', 'cifra*']], 2, 'Quien recibe repite lo que entendió para que se pueda corregir.', 'aplicar')],
 [3, ORD('Ordená lo que ocurre en un telégrafo al mandar una señal.', ['Apretar el manipulador', 'Cerrar el circuito', 'Activar el electroimán', 'Notar el clic'], 'La corriente aparece al cerrar el circuito.', 'aplicar')],
 [3, SA('¿Qué parte del teléfono convierte la voz en una señal eléctrica?', ['micrófono', 'microfono', 'el micrófono', 'el microfono'], 'Es el micrófono.', 'recordar')],
 [3, MS('Un telégrafo de museo, dibujado en un plano, no responde. ¿Qué causas pueden explicarlo?', ['La pila está agotada', 'El cable de vuelta está cortado', 'El manipulador no llega a cerrar', 'El mensaje es demasiado interesante', 'El circuito está completo y funcionando'], ['La pila está agotada', 'El cable de vuelta está cortado', 'El manipulador no llega a cerrar'], 'Sin energía o con el circuito abierto no responde.', 'analizar')],
 [4, TF('En un relé, alguien tiene que mover con la mano el contacto del segundo circuito.', 'Falso', 'Lo mueve el electroimán.', 'aplicar')],
 [4, CLA('Un comercio reemplaza los turnos anotados a mano por una máquina que los entrega. Clasificá.', ['Tarea que pasa a la máquina', 'Tarea de personas'], [('Dar el número siguiente', 'Tarea que pasa a la máquina'), ('Reponer el papel y arreglar fallas', 'Tarea de personas'), ('Ayudar a quien no puede usarla', 'Tarea de personas'), ('Llevar la cuenta de los turnos entregados', 'Tarea que pasa a la máquina')], 'La automatización cambia quién hace cada tarea.', 'aplicar')],
 [4, MC('¿Qué análisis del paso a las centrales automáticas está más completo?', ['Agilizó las conexiones y también redujo muchos puestos de operadora', 'Solo hizo las llamadas más rápidas', 'No cambió el trabajo de nadie'], 'Agilizó las conexiones y también redujo muchos puestos de operadora', 'Mira el efecto técnico y el social.', 'analizar')],
 [4, KW('Explicá cómo un relé permite conectar un circuito sin que nadie lo toque.', 'Nombrá lo que produce el movimiento.', [['electroimán', 'electroiman', 'imán', 'iman'], ['atrae', 'mueve', 'atraer'], ['cierra', 'cerrar', 'conecta*', 'abre']], 2, 'La corriente de control activa el electroimán, que mueve el contacto.', 'aplicar')],
]

TOD3 = {5: (L5, A5, E5), 6: (L6, A6, E6)}
if __name__ == '__main__':
    for n in ([int(x) for x in sys.argv[1:]] or [5, 6]):
        L, A, E = TOD3[n]
        print('=== MISIÓN', n)
        guardar(os.path.join(RAIZ, f'contenido/tecnologia-1/mision-{n}/mision-{n}.json'), ajustes=ajustar(L, A, E))
