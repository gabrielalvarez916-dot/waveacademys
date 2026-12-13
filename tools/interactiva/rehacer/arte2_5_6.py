# -*- coding: utf-8 -*-
# Arte y Comunicación II (Avanzado, Año 2) · Misiones 5 y 6 (COMÚN). Regla de música: proyectos musicales; no se piden notas,
# figuras ni sacar sonidos de oído.
import sys, json, os, hashlib
exec(open('tools/interactiva/rehacer/arte2_head.py', encoding='utf-8').read())
DIB = {}; exec(open('tools/carpeta/musica_dibujo.py', encoding='utf-8').read(), DIB)
P, pr, s, dibujo, V, N, AZ_, G = DIB['P'], DIB['pr'], DIB['s'], DIB['dibujo'], DIB['V'], DIB['N'], DIB['AZ'], DIB['G']
MO = lambda n: m(n)

L5 = {}
L5['1'] = {'temas': [
 T('Lo que vuelve', reco('Escuchar lo que se repite', '🔁', ['Primera idea', '🎵', 'escuchar el primer fragmento y recordarlo', 'algo para comparar'], ['Vuelta', '🔁', 'notar cuándo ese fragmento aparece otra vez', 'una repetición'], ['Cambio pequeño', '✨', 'detectar un detalle distinto al volver', 'una variación'], ['Parte nueva', '🚪', 'reconocer una idea que no sonó antes', 'un contraste']),
   orden('Vas a inventar una secuencia de palmas. Ordená el trabajo.', ['Inventar una idea corta', 'Repetirla igual', 'Repetirla cambiando un detalle', 'Sumar una idea distinta']),
   ('Repetición', 'Recurso que consiste en volver a presentar una idea musical para que quien escucha la reconozca y la recuerde.'),
   'Una canción que nunca repite nada cuesta mucho de recordar. Cuando una idea vuelve, el oído la saluda como a algo conocido. Por eso casi todas las canciones insisten varias veces con su parte principal.',
   ['Ayuda a recordar.', 'Da unidad a la obra.', 'Se nota al volver a escuchar.']),
 T('Cambiar sin perder', m('forma_musical'), m('forma_musical_x'),
   ('Variación', 'Manera de repetir una idea cambiando algún detalle, como la fuerza o la velocidad, sin que deje de reconocerse.'),
   'Repetir siempre igual puede aburrir después de un rato. Con un cambio chico la idea se renueva: sonar más suave, ir más rápido o sumar palmas. Lo importante es que todavía se note de dónde viene.',
   ['Se reconoce la idea original.', 'Cambia un detalle.', 'Renueva la atención.']),
 T('El contraste', tabla('Tres decisiones al componer', ['Decisión', 'Qué produce'], [['Repetir', 'Se recuerda'], ['Variar', 'Se renueva'], ['Contrastar', 'Sorprende']], 'Una obra combina las tres.'),
   eleg('Elegí la respuesta que corresponde.', [('Una murga canta una parte suave y de golpe otra fuerte y rápida. ¿Qué hizo?', ['Un contraste', 'Una repetición exacta', 'Un silencio'], 'Pensá en lo distinto que suena.'), ('Vuelve el mismo estribillo, ahora con palmas. ¿Qué es?', ['Una variación', 'Una parte totalmente nueva', 'Un corte'], 'Sigue siendo reconocible.')]),
   ('Contraste', 'Aparición de una parte claramente distinta de la anterior en velocidad, fuerza, voces o carácter.'),
   'El contraste despierta al que escucha porque rompe lo que esperaba. Después de una parte tranquila, una parte enérgica parece todavía más grande. Si todo contrastara todo el tiempo, costaría mucho seguir la obra entera.',
   ['Trae algo nuevo.', 'Hace brillar lo anterior.', 'Conviene usarlo con medida.'])],
 'recuerda': [
  R('Repetición', 'Es volver a presentar una idea para que la reconozca quien está escuchando.', 'El estribillo que regresa.'),
  R('Variación', 'Es repetir una idea cambiando un detalle sin que deje de reconocerse.', 'Cantarlo más suave.'),
  R('Contraste', 'Es sumar una parte claramente distinta de lo que venía sonando antes.', 'De lento a rápido.'),
  R('Unidad', 'Es la sensación de que todas las partes pertenecen a una misma obra.', 'Una idea que vuelve.')]}
L5['2'] = {'temas': [
 T('Estrofa y estribillo', m('mapa_escucha'), m('mapa_escucha_x'),
   ('Estribillo', 'Parte de una canción que vuelve varias veces con la misma letra y la misma música, y suele recordarse primero.'),
   'Las estrofas cuentan la historia y cambian la letra cada vez. El estribillo resume la idea principal y regresa igual. Por eso el público suele cantarlo aunque no sepa las estrofas completas.',
   ['La estrofa cambia la letra.', 'El estribillo vuelve igual.', 'El estribillo resume la idea.']),
 T('El puente', causas('El puente', [('Aparece una melodía que no había sonado', 'música'), ('La letra mira el tema desde otro lado', 'letra'), ('Cambia la fuerza o el acompañamiento', 'sonido'), ('Prepara la vuelta del estribillo', 'función')], ['Rompe la costumbre', 'Genera espera', 'El estribillo vuelve con más fuerza']),
   unir('Uní cada parte de una canción con lo que hace.', [('Introducción', 'abre antes de la voz'), ('Estrofa', 'cuenta la historia'), ('Estribillo', 'repite la idea central'), ('Puente', 'trae algo distinto')]),
   ('Puente', 'Sección distinta que aparece una sola vez, casi siempre hacia el final, y prepara el regreso del estribillo.'),
   'Después de dos estrofas y dos estribillos el oído ya sabe lo que viene. El puente cambia el paisaje durante unos segundos. Cuando el estribillo regresa, se siente como volver a casa.',
   ['Suele sonar una sola vez.', 'Cambia música y letra.', 'Prepara el regreso.']),
 T('La forma entera', tabla('Recorrido de una canción común', ['Orden', 'Parte'], [['Primero', 'Introducción'], ['Segundo', 'Estrofa y estribillo'], ['Tercero', 'Estrofa y estribillo'], ['Cuarto', 'Puente y estribillo final']], 'Cada canción puede cambiar este orden.'),
   clas('¿A qué parte pertenece cada pista?', ['Estrofa', 'Estribillo', 'Puente'], [['Letra nueva que sigue el relato', 0], ['La frase que todo el estadio canta', 1], ['Una parte que aparece una vez', 2], ['Cuenta qué le pasó a alguien', 0], ['Vuelve con las mismas palabras', 1], ['Cambia el clima antes del final', 2]]),
   ('Forma', 'Orden en que se presentan las partes de una obra, con las que vuelven y las que aparecen nuevas.'),
   'Conocer la forma ayuda a ensayar y a orientarse al escuchar. Un grupo puede decir que empieza desde el segundo estribillo y todos saben dónde es. También sirve para planear una canción propia antes de escribirla.',
   ['Ordena las secciones.', 'Muestra lo que vuelve.', 'Sirve para ensayar.'])],
 'recuerda': [
  R('Estrofa', 'Es la parte que sigue contando la historia con una letra nueva cada vez.', 'Los primeros versos.'),
  R('Estribillo', 'Es la parte que regresa igual y concentra la idea principal de la canción.', 'El coro de cancha.'),
  R('Puente', 'Es una sección distinta que rompe la costumbre y prepara el regreso final.', 'Antes del cierre.'),
  R('Introducción', 'Es el comienzo, casi siempre sin voz, que presenta el clima de la canción.', 'Unos rasgueos solos.')]}
L5['3'] = {'temas': [
 T('Elegir de qué hablar', reco('De la idea a la canción', '✍️', ['Tema', '💡', 'decidir de qué va a hablar la canción', 'una idea clara'], ['Palabras', '📝', 'anotar frases y palabras relacionadas', 'material para elegir'], ['Estribillo', '⭐', 'escribir primero la idea principal', 'el centro'], ['Estrofas', '📖', 'contar detalles que sostengan esa idea', 'la historia']),
   eleg('Elegí la opción que más ayuda a componer.', [('Juli quiere una canción sobre su barrio y escribe sobre diez cosas a la vez. ¿Qué le conviene?', ['Elegir una sola idea principal', 'Sumar otros diez temas', 'No escribir nada'], 'Una canción necesita un centro.'), ('Tiene el tema pero no sabe cómo empezar. ¿Qué puede hacer?', ['Anotar palabras sueltas sobre el tema', 'Copiar otra canción entera', 'Esperar a que salga perfecta'], 'Primero se junta material.')]),
   ('Tema', 'Idea principal sobre la que trata una canción y que ayuda a decidir qué palabras entran y cuáles no.'),
   'Componer no empieza por tener todo resuelto. Primero conviene juntar palabras, escenas y sensaciones sobre una sola idea. Después se eligen las que mejor la cuentan y se descartan las demás.',
   ['Una idea principal.', 'Juntar antes de elegir.', 'Borrar lo que se va del tema.']),
 T('Que la letra cante', balanza('¿Conviene usar frases muy largas en el estribillo?', [('Permiten dar muchos detalles', 'favor', 1), ('Cuestan más de recordar', 'contra', 3), ('Obligan a cantar apurado', 'contra', 2), ('Pueden sonar como un relato', 'favor', 1)]),
   orden('Ordená cómo probar un verso nuevo hasta que salga cómodo.', ['Escribirlo', 'Decirlo en voz alta', 'Cantarlo despacio', 'Cambiar lo que se traba']),
   ('Verso', 'Cada una de las líneas de una letra, que se canta de una vez y suele terminar con una pausa.'),
   'Una frase que se lee bien no siempre se canta bien. Al cantarla aparecen palabras apretadas o acentos raros. Probar en voz alta permite cambiar el orden o elegir una palabra más corta.',
   ['Frases de largo parecido.', 'Probar en voz alta.', 'Acomodar lo que sobra.']),
 T('Guardar y corregir', causas('Grabar el borrador', [('La melodía inventada se olvida rápido', 'memoria'), ('Desde afuera se notan las trabas', 'escucha'), ('Otra persona puede opinar después', 'opinión'), ('Se pueden comparar versiones', 'proceso')], ['Se conserva la idea', 'Se corrige mejor', 'La canción avanza']),
   unir('Uní cada problema del borrador con su arreglo.', [('No recuerdo la melodía', 'grabarla apenas sale'), ('El verso no entra', 'usar menos palabras'), ('Se pierde el tema', 'volver a la idea central'), ('Todo suena igual', 'sumar un contraste')]),
   ('Borrador', 'Primera versión de una obra que todavía se puede probar, cambiar y mejorar antes de darla por terminada.'),
   'Casi ninguna canción sale lista de una sola vez. Grabar el borrador en un teléfono evita perder la idea. Escucharlo al día siguiente muestra con más claridad qué conviene conservar y qué cambiar.',
   ['Grabar apenas aparece.', 'Escuchar después.', 'Cambiar de a una cosa.'])],
 'recuerda': [
  R('Tema', 'Es la idea central que decide qué entra y qué queda afuera de la canción.', 'La amistad del barrio.'),
  R('Verso', 'Es cada línea de la letra, que se canta seguida y suele cerrar con pausa.', 'Una línea sola.'),
  R('Borrador', 'Es la primera versión de la obra, abierta todavía a pruebas y cambios.', 'La primera grabación.'),
  R('Estribillo propio', 'Es la parte que resume tu idea y vuelve varias veces durante la canción.', 'Tu frase preferida.')]}
L5['4'] = {'temas': [
 T('Improvisar con una base', m('ostinato'), m('ostinato_x'),
   ('Improvisación', 'Creación de sonidos en el momento, sin tenerlos preparados, escuchando lo que ya está sonando.'),
   'Improvisar no es hacer cualquier cosa sin escuchar. Conviene tener una base que se repite y animarse a jugar encima. Las primeras veces alcanza con pocos sonidos y muchos silencios, siempre atendiendo a lo que hacen las otras personas.',
   ['Escuchar la base.', 'Probar ideas cortas.', 'Dejar silencios.']),
 T('La voz y otros sonidos', m('varias_voces'), m('varias_voces_x'),
   ('Sonido vocal', 'Cualquier sonido producido con la boca y la garganta, como tarareos, sílabas, soplidos o chasquidos de lengua.'),
   'La voz sirve para mucho más que cantar palabras. Puede imitar un tambor, soplar como el viento o sostener un zumbido largo. En una improvisación cada persona elige un papel y lo cambia cuando escucha a las demás.',
   ['Sílabas que marcan ritmo.', 'Soplidos para crear clima.', 'Sonidos largos como fondo.']),
 T('Turnos y reglas', reco('Una ronda de improvisación', '🔄', ['Base', '🥁', 'una persona sostiene un patrón sencillo', 'un piso común'], ['Turno', '🙋', 'otra improvisa mientras el resto escucha', 'una voz clara'], ['Respuesta', '💬', 'quien sigue contesta la idea anterior', 'un diálogo'], ['Cierre', '✋', 'una señal avisa que todos terminan', 'un final juntos']),
   clas('¿Qué ayuda y qué complica una ronda de improvisación?', ['Ayuda', 'Complica'], [['Esperar el propio turno', 0], ['Tapar a quien improvisa', 1], ['Acordar una señal de cierre', 0], ['Cambiar la base a cada rato', 1], ['Contestar la idea anterior', 0], ['Sonar todos a la vez fuerte', 1]]),
   ('Regla de juego', 'Acuerdo previo del grupo que ordena los turnos, la base y la manera de terminar una improvisación.'),
   'Un grupo improvisa mejor cuando sabe algunas cosas de antemano. Acordar quién sostiene la base evita que todo se desarme. Las reglas no quitan libertad, sino que permiten que cada idea se escuche.',
   ['Decidir quién sostiene.', 'Respetar los turnos.', 'Tener una señal final.'])],
 'recuerda': [
  R('Improvisar', 'Es inventar sonidos en el momento mientras se escucha lo que está sonando.', 'Jugar sobre palmas.'),
  R('Base', 'Es un patrón que se repite y da apoyo a quien está improvisando encima.', 'Golpes en la mesa.'),
  R('Turno', 'Es el momento de cada persona para sonar mientras las demás la escuchan.', 'Uno por vuelta.'),
  R('Señal de cierre', 'Es un gesto acordado para que todo el grupo termine al mismo tiempo.', 'El puño cerrado.')]}

L6 = {}
L6['1'] = {'temas': [
 T('Cómo nace el sonido', m('instrumentos'), m('instrumentos_x'),
   ('Familia de instrumentos', 'Grupo de instrumentos que producen el sonido de manera parecida, por ejemplo soplando, frotando o golpeando.'),
   'Para saber a qué familia pertenece un instrumento conviene preguntarse qué es lo que vibra. Puede ser una cuerda, el aire de un tubo o un parche. La manera de hacerlo vibrar también cambia el resultado.',
   ['Cuerdas que vibran.', 'Aire dentro de un tubo.', 'Golpes y sacudidas.']),
 T('Tamaño y sonido', tabla('El tamaño cambia la altura', ['Instrumento', 'Cómo suena'], [['Cuerda larga y gruesa', 'Más grave'], ['Cuerda corta y fina', 'Más agudo'], ['Tubo largo', 'Más grave'], ['Tambor chico', 'Más agudo']], 'Lo grande suele sonar más grave.'),
   clas('¿Suele sonar más grave o más agudo?', ['Más grave', 'Más agudo'], [['Un bombo grande', 0], ['Un silbato pequeño', 1], ['Un contrabajo', 0], ['Un triángulo chico', 1], ['Una tuba', 0], ['Una flautita', 1]]),
   ('Caja de resonancia', 'Parte hueca de un instrumento que hace que la vibración se escuche con más fuerza y color.'),
   'Una cuerda tensada en el aire casi no se oye. Cuando está sobre una caja hueca, la madera y el aire vibran con ella. Por eso una guitarra criolla suena mucho más que una gomita estirada entre los dedos.',
   ['Amplifica sin electricidad.', 'Aporta color al sonido.', 'Cambia según el material.']),
 T('Instrumentos del mundo cercano', reco('Mirar un instrumento', '🔎', ['Forma', '👀', 'observar de qué está hecho y qué partes tiene', 'una primera pista'], ['Acción', '✋', 'ver si se sopla, se frota o se golpea', 'cómo se toca'], ['Vibración', '〰️', 'descubrir qué parte se mueve', 'la fuente'], ['Uso', '🎉', 'preguntar en qué ocasiones suena', 'su contexto']),
   eleg('Elegí la respuesta que corresponde.', [('El charango tiene cuerdas que se hacen sonar con los dedos. ¿De qué familia es?', ['De cuerda', 'De viento', 'De percusión'], 'Pensá qué vibra.'), ('En la quena el aire vibra dentro de un tubo. ¿De qué familia es?', ['De viento', 'De cuerda', 'De percusión'], 'Se sopla.')]),
   ('Instrumento tradicional', 'Instrumento que una comunidad usa desde hace mucho tiempo y que suele acompañar sus fiestas y costumbres.'),
   'En cada región hay instrumentos que la gente reconoce como propios. El bombo legüero, el charango y la quena suenan en muchas músicas de nuestro continente. Conocer su uso ayuda a entender por qué suenan en ciertos momentos.',
   ['Tiene historia en un lugar.', 'Acompaña costumbres.', 'Se aprende de otras personas.'])],
 'recuerda': [
  R('Cuerda', 'Es la familia en la que vibran cuerdas frotadas, pulsadas o golpeadas.', 'Guitarra y violín.'),
  R('Viento', 'Es la familia en la que vibra el aire que está dentro de un tubo.', 'Quena y trompeta.'),
  R('Percusión', 'Es la familia que suena al golpear, sacudir o raspar un objeto.', 'Bombo y maracas.'),
  R('Resonancia', 'Es el refuerzo que da una parte hueca a la vibración de un instrumento.', 'La caja de guitarra.')]}
L6['2'] = {'temas': [
 T('Cada uno con su parte', causas('Repartir funciones', [('Una persona sostiene el pulso', 'base'), ('Otra lleva la melodía', 'voz'), ('Otra suma apoyo suave', 'fondo'), ('Alguien marca las entradas', 'guía')], ['Menos choques', 'Se escucha cada parte', 'El grupo suena ordenado']),
   unir('Uní cada función de un ensamble con su ejemplo.', [('Sostener el pulso', 'golpear un balde parejo'), ('Llevar la melodía', 'cantar la canción'), ('Acompañar', 'rasguear suave de fondo'), ('Dirigir', 'marcar la entrada con la mano')]),
   ('Ensamble', 'Grupo que toca o canta en conjunto, donde cada integrante cumple una función distinta y necesaria.'),
   'Un grupo no necesita que todos hagan lo mismo para sonar bien. Repartir funciones permite que cada persona se concentre en lo suyo. Quien tiene un papel sencillo es tan importante como quien canta adelante.',
   ['Funciones claras.', 'Ninguna parte sobra.', 'Cada uno escucha al resto.']),
 T('Empezar y terminar juntos', reco('Coordinar un grupo', '🤝', ['Mirada', '👀', 'todos miran a quien dirige antes de empezar', 'atención compartida'], ['Cuenta', '🔢', 'se cuenta en voz alta a la misma velocidad', 'un arranque parejo'], ['Escucha', '👂', 'cada uno sigue el pulso común', 'un grupo unido'], ['Corte', '✋', 'un gesto claro indica el final', 'un cierre prolijo']),
   orden('Tu grupo va a tocar en el recreo largo. Ordená el arranque.', ['Acomodarse para verse', 'Acordar la señal', 'Contar juntos', 'Empezar a tocar']),
   ('Señal', 'Gesto o palabra acordada de antemano que avisa a todo el grupo cuándo entrar, cambiar o cortar.'),
   'La mayoría de los tropiezos aparece al empezar y al terminar. Contar en voz alta antes de arrancar fija la velocidad. Un gesto grande y visible evita que alguien quede sonando solo al final.',
   ['Verse entre sí.', 'Contar antes de empezar.', 'Acordar el corte.']),
 T('Escucharse', m('varias_voces'), m('varias_voces_x'),
   ('Escucha grupal', 'Atención que cada integrante presta a las demás partes mientras sostiene la suya sin perderse.'),
   'Tocar en grupo pide hacer dos cosas a la vez. Hay que cuidar la propia parte y al mismo tiempo oír el conjunto. Si alguien no logra escuchar a los demás, probablemente esté sonando demasiado fuerte.',
   ['Volumen que deje oír.', 'Atención al conjunto.', 'Ajustar sin frenar.'])],
 'recuerda': [
  R('Ensamble', 'Es un grupo que hace música junto, con funciones distintas repartidas entre todos.', 'Una banda escolar.'),
  R('Director', 'Es quien guía al grupo con gestos para entrar, cambiar y terminar.', 'Levanta la mano.'),
  R('Pulso común', 'Es el latido parejo que todo el grupo sigue para mantenerse unido.', 'Contar de cuatro.'),
  R('Balance', 'Es el reparto de volumen que permite oír cada parte del grupo.', 'Bajar el bombo.')]}
L6['3'] = {'temas': [
 T('Qué es un arreglo', tabla('La misma canción, otro traje', ['Cambio', 'Efecto'], [['Ir más lento', 'Se vuelve íntima'], ['Sumar percusión', 'Gana energía'], ['Cantar a dos voces', 'Suena más llena'], ['Quitar instrumentos', 'La letra resalta']], 'La canción se reconoce igual.'),
   clas('¿Cada cambio da más energía o más calma?', ['Más energía', 'Más calma'], [['Acelerar y sumar bombo', 0], ['Bajar la velocidad', 1], ['Palmas en todo el estribillo', 0], ['Dejar solo una voz suave', 1], ['Cantar más fuerte todos juntos', 0], ['Acompañar con pocos sonidos', 1]]),
   ('Arreglo', 'Nueva versión de una canción en la que se cambian instrumentos, velocidad o voces sin dejar de reconocerla.'),
   'Muchas canciones se hicieron famosas en versiones distintas de la original. Quien arregla decide qué conservar para que se reconozca. Todo lo demás puede cambiar para decir algo nuevo a quienes la escuchan.',
   ['Conserva la melodía.', 'Cambia el acompañamiento.', 'Propone otro clima.']),
 T('Sumar y sacar capas', m('estudio'), m('estudio_x'),
   ('Capa', 'Cada parte que suena al mismo tiempo que las demás, como la voz, la percusión o el fondo.'),
   'Un arreglo se puede pensar como una pila de capas. Empezar con pocas y sumar de a una hace crecer la canción. Sacarlas de golpe genera un momento de sorpresa antes del final.',
   ['Se suman de a una.', 'Sacar también es decidir.', 'Ninguna debe tapar la letra.']),
 T('Elegir con un motivo', balanza('¿Conviene hacer lenta una canción de cancha para un acto de despedida?', [('El clima se vuelve emotivo', 'favor', 3), ('La letra se entiende mejor', 'favor', 2), ('Puede perder la energía que la distingue', 'contra', 2), ('Algunos tal vez no la reconozcan', 'contra', 1)]),
   eleg('Elegí la decisión mejor justificada.', [('Quieren que una canción de cuna sirva para un festejo. ¿Qué cambio ayuda?', ['Acelerarla y sumar palmas', 'Cantarla casi en secreto', 'Dejar largas pausas'], 'Un festejo pide energía.'), ('En la nueva versión no se entiende la letra. ¿Qué conviene?', ['Sacar capas de fondo', 'Sumar otro bombo', 'Acelerar más'], 'La letra necesita lugar.')]),
   ('Intención', 'Motivo por el que se toma una decisión artística, pensando en lo que se quiere transmitir y a quién.'),
   'Cambiar por cambiar rara vez mejora una canción. Conviene preguntarse para qué ocasión es la nueva versión. Con esa respuesta, elegir velocidad, voces e instrumentos resulta mucho más fácil para todo el grupo.',
   ['Pensar para quién.', 'Elegir el clima.', 'Probar y comparar.'])],
 'recuerda': [
  R('Arreglo', 'Es una versión nueva que cambia el acompañamiento y mantiene reconocible la canción.', 'Un tango en rock.'),
  R('Versión', 'Es cada manera distinta de interpretar una misma canción ya conocida.', 'Lenta o rápida.'),
  R('Capa', 'Es cada una de las partes que suenan a la vez en una música.', 'Voz y bombo.'),
  R('Intención', 'Es lo que se busca transmitir y que orienta las decisiones del arreglo.', 'Emocionar en un acto.')]}
L6['4'] = {'temas': [
 T('Objetos que suenan', reco('Del objeto al instrumento', '♻️', ['Buscar', '🔍', 'elegir objetos irrompibles que haya en casa', 'material seguro'], ['Probar', '✋', 'golpear, sacudir o raspar suave cada uno', 'sus sonidos'], ['Ajustar', '🔧', 'cambiar relleno, tensión o tamaño', 'el sonido buscado'], ['Tocar', '🎶', 'darle una función dentro de una canción', 'un instrumento']),
   orden('Ordená cómo convertir una lata en un tambor seguro.', ['Lavarla y revisar los bordes', 'Cubrir los bordes con cinta', 'Tensar el parche', 'Probar el golpe']),
   ('Instrumento casero', 'Objeto cotidiano preparado para producir sonido a propósito y usado como parte de una música.'),
   'Muchas agrupaciones hacen música con tachos, tubos y botellas plásticas. No hace falta comprar nada para empezar a explorar sonidos nuevos en casa o en la escuela. Sí conviene revisar que no haya filos ni partes que puedan romperse.',
   ['Objetos irrompibles.', 'Bordes protegidos.', 'Un papel en la música.']),
 T('Cambiar su sonido', m('sonido_param'), m('sonido_param_x'),
   ('Timbre', 'Cualidad que permite distinguir de dónde viene un sonido aunque otro suene igual de fuerte.'),
   'El mismo envase suena distinto con arroz, con porotos o con botones. El material, el tamaño y la forma de tocarlo cambian el color del sonido. Probar de a un cambio permite saber cuál hizo la diferencia.',
   ['El relleno cambia el color.', 'El tamaño influye.', 'La manera de tocar también.']),
 T('Usarlos en grupo', tabla('Un lugar para cada objeto', ['Objeto', 'Función posible'], [['Balde dado vuelta', 'Marcar el pulso'], ['Frasco plástico con arroz', 'Sonido continuo'], ['Palitos de madera', 'Aviso de entrada'], ['Papel arrugado', 'Efecto de clima']], 'Elegir por el sonido que aporta.'),
   unir('Uní cada objeto con el efecto que puede crear.', [('Papel arrugado', 'fuego que crepita'), ('Arroz que cae', 'lluvia suave'), ('Cartón golpeado', 'un paso pesado'), ('Soplar un tubo', 'viento')]),
   ('Efecto sonoro', 'Sonido creado a propósito para que quien escucha imagine un lugar, una acción o un clima.'),
   'Además de acompañar canciones, los objetos sirven para contar. Un grupo puede crear una tormenta sin mostrar ninguna imagen. El secreto está en ordenar muy bien cuándo aparece cada sonido y cuánto dura.',
   ['Sirve para narrar.', 'Se ensaya el orden.', 'El silencio también cuenta.'])],
 'recuerda': [
  R('Casero', 'Es un instrumento armado con objetos de todos los días que ya había.', 'Un balde tambor.'),
  R('Timbre', 'Es lo que distingue una fuente de otra aunque suenen con igual fuerza.', 'Arroz o porotos.'),
  R('Efecto', 'Es un sonido pensado para que se imagine una acción o un lugar.', 'Lluvia con arroz.'),
  R('Seguridad', 'Es revisar que no haya filos, vidrio ni partes que puedan lastimar.', 'Cinta en bordes.')]}

def TB(p, col, filas, e): return Q('table_fill', p, {'columnas': col, 'filas': [[a, ''] for a, b in filas]}, {'celdas': {f'{i+1}|{col[1]}': [b] for i, (a, b) in enumerate(filas)}}, e, 'aplicar')
def FO(forma, p, e): return Q('multiple_choice', f'[[forma:{forma}]] ' + p, mez(['AB', 'ABA', 'ABACA']), {'correcta': forma}, e, 'analizar')

A5 = {
'1': [
 FO('ABA', 'Escuchá la música entera y elegí cómo se ordenan sus partes.', 'La primera parte vuelve al final.'),
 MS('[[chequeo]] Cata inventa una secuencia de palmas y quiere que se recuerde. ¿Qué le conviene?', ['Repetir la idea principal', 'Cambiar un detalle al volver', 'No repetir nada', 'Cambiar todo en cada golpe'], ['Repetir la idea principal', 'Cambiar un detalle al volver'], 'Volver ayuda a recordar.'),
 MEM('Uní cada ejemplo con el recurso que usa.', [('El mismo coro otra vez', 'repetición'), ('El coro, ahora susurrado', 'variación'), ('Una parte rapidísima nueva', 'contraste'), ('Todo suena a la misma obra', 'unidad')], 'Cada recurso cumple un papel.'),
 MC('Una banda toca siempre igual durante cinco minutos y el público se distrae. ¿Qué cambio conviene?', ['Variar o contrastar una parte', 'Repetir todavía más', 'Cortar sin avisar'], 'Variar o contrastar una parte', 'El cambio renueva la atención.')],
'2': [
 ORD('[[etapas]] Ordená las partes de esta canción inventada para el festival.', ['Comienzo sin voz', 'Primera estrofa', 'Estribillo', 'Puente', 'Estribillo final'], 'El puente prepara el último estribillo.'),
 UNI('[[causas]] Uní cada decisión en una canción con su efecto.', [('Repetir el estribillo', 'la gente lo canta'), ('Cambiar la letra en la estrofa', 'el relato avanza'), ('Sumar un puente', 'aparece una sorpresa'), ('Abrir sin voz', 'se presenta el clima')], 'Cada parte aporta algo.'),
 Q('tap_text', '[[error]] Ramiro explica cómo está armada una canción. Tocá la frase equivocada.', {'segmentos': ['Las estrofas cuentan la historia.', 'El estribillo cambia toda su letra cada vez.', 'El puente trae algo distinto.', 'La introducción aparece al principio.'], 'modo': 'lineas'}, {'tocar': [1]}, 'El estribillo vuelve con la misma letra.', 'error'),
 FB('La parte que vuelve con la misma letra y que casi todos cantan es el ___.', [['estribillo', 'coro']], 'Concentra la idea principal.')],
'3': [
 CLA('[[balanza]] Para su primera canción, Ian quiere usar quince ideas distintas. Pesá cada argumento.', ['A favor', 'En contra'], [('Tiene mucho material para elegir', 0), ('Puede descubrir asociaciones nuevas', 0), ('La canción pierde su centro', 1), ('El público no sabe de qué trata', 1)], 'Juntar ayuda, pero después hay que elegir.'),
 TB('[[comparativa]] Completá con ESTROFA o ESTRIBILLO dónde pondrías cada frase de una canción nueva.', ['Frase', 'Parte'], [('Ayer salí temprano y llovía en la parada', 'estrofa'), ('Volvé, volvé, que el barrio te espera (la idea que se repite)', 'estribillo')], 'El relato va en la estrofa.'),
 MC('Al cantar un verso nuevo, te trabás siempre en el mismo lugar. ¿Qué hacés?', ['Cambiar o acortar esas palabras', 'Cantarlo más rápido', 'Borrar la canción entera'], 'Cambiar o acortar esas palabras', 'La letra tiene que cantarse cómoda.'),
 KWIA('Escribí dos versos propios para un estribillo sobre algo de tu escuela y contá por qué esa idea merece repetirse.', 'Debe presentar dos líneas originales sobre la escuela y explicar por qué esa idea es la central o la que conviene recordar.', 'El estribillo resume la idea principal.')],
'4': [
 FO('AB', 'Escuchá la improvisación completa y elegí su forma.', 'Hay dos partes y la primera no regresa.'),
 MS('[[chequeo]] En una ronda de improvisación nadie se entiende. ¿Qué acuerdos ayudan?', ['Sostener una base pareja', 'Sonar por turnos', 'Tocar todos lo más fuerte', 'Cambiar la base sin avisar'], ['Sostener una base pareja', 'Sonar por turnos'], 'Los acuerdos hacen lugar a cada idea.'),
 UNI('[[causas]] Uní cada situación de una ronda con lo que provoca.', [('Nadie sostiene la base', 'la ronda se desarma'), ('Alguien deja silencios', 'se oye la respuesta'), ('No hay señal final', 'terminan desparejos'), ('Se escucha la idea anterior', 'surge un diálogo')], 'Improvisar también es escuchar.'),
 MC('Te toca improvisar y no se te ocurre nada. ¿Cuál es un buen comienzo?', ['Repetir un sonido corto y cambiarlo de a poco', 'Esperar callado toda la canción', 'Copiar fuerte encima de otra persona'], 'Repetir un sonido corto y cambiarlo de a poco', 'Con poco material ya se puede jugar.')],
'5': [
 ORD('[[etapas]] Ordená el camino de una canción propia.', ['Elegir el tema', 'Anotar palabras', 'Armar el estribillo', 'Grabar un borrador', 'Corregir'], 'Primero se junta, después se pule.'),
 MEM('Uní cada necesidad del grupo con la parte de la canción que la resuelve.', [('Que el público cante', 'estribillo'), ('Contar lo que pasó', 'estrofa'), ('Romper la costumbre', 'puente'), ('Anticipar el clima', 'introducción')], 'Cada parte tiene un trabajo.'),
 Q('tap_text', '[[error]] Mora da consejos para improvisar. Tocá el consejo que no conviene.', {'segmentos': ['Escuchá la base antes de entrar.', 'Probá ideas cortas.', 'Tapá a quien está en su turno.', 'Dejá algún silencio.'], 'modo': 'lineas'}, {'tocar': [2]}, 'Cada turno se respeta.', 'error'),
 SA('El grupo canta una parte tranquila y después una muy distinta y enérgica. ¿Cómo se llama ese recurso?', ['contraste', 'un contraste'], 'El contraste sorprende.')]}

EX5 = [
 [1, MC('Un coro vuelve a cantar su idea principal agregando palmas. ¿Qué recurso es?', ['Variación', 'Contraste total', 'Silencio'], 'Variación', 'Se reconoce pero cambia un detalle.')],
 [1, TF('Repetir una idea ayuda a que quien escucha la recuerde.', 'Verdadero', 'El oído reconoce lo que vuelve.')],
 [1, SA('¿Cómo se llama sumar una parte claramente distinta de la anterior?', ['contraste', 'un contraste'], 'Rompe lo esperado.', 'recordar')],
 [2, ORD('Ordená una canción: empieza sin voz y termina con la parte que más se canta.', ['Introducción', 'Estrofa', 'Puente', 'Estribillo final'], 'La forma ordena las partes.')],
 [2, MC('¿Qué parte suele aparecer una sola vez y prepara el regreso?', ['El puente', 'El estribillo', 'La estrofa'], 'El puente', 'Trae algo nuevo.')],
 [2, FB('La parte que cuenta la historia con letra nueva cada vez es la ___.', [['estrofa']], 'El relato avanza en las estrofas.')],
 [3, MC('Querés componer sobre la amistad y no sabés cómo empezar. ¿Qué hacés primero?', ['Anotar palabras y escenas', 'Grabar la versión final', 'Copiar otra letra'], 'Anotar palabras y escenas', 'Primero se junta material.')],
 [3, CLA('¿Cada acción ayuda o complica un borrador?', ['Ayuda', 'Complica'], [('Grabar la melodía apenas aparece', 0), ('Probar el verso en voz alta', 0), ('Cambiar todo a la vez sin escuchar', 1), ('Sumar temas que no tienen relación', 1)], 'Corregir de a una cosa sirve.')],
 [3, KW('Explicá por qué conviene grabar un borrador de una canción.', [['olvid', 'record', 'guard', 'perder', 'perd'], ['escuch', 'corregir', 'corrij', 'mejorar', 'cambi']], 'Guarda la idea y permite corregirla.')],
 [4, MC('En una ronda, ¿para qué sirve la señal de cierre?', ['Para terminar juntos', 'Para sonar más fuerte', 'Para elegir la letra'], 'Para terminar juntos', 'Ordena el final.')],
 [4, TF('Improvisar bien significa sonar sin escuchar a las demás personas.', 'Falso', 'Se improvisa escuchando.')],
 [4, MS('¿Qué puede hacer la voz en una improvisación?', ['Marcar ritmo con sílabas', 'Soplar como el viento', 'Sostener un zumbido', 'Cambiar un parche roto'], ['Marcar ritmo con sílabas', 'Soplar como el viento', 'Sostener un zumbido'], 'La voz hace más que cantar palabras.')],
 [4, UNI('Uní cada acuerdo con su función.', [('Base', 'sostiene a todos'), ('Turno', 'da lugar a cada uno'), ('Señal', 'marca el final')], 'Los acuerdos ordenan.')]]

A6 = {
'1': [
 CLA('[[balanza]] Para cantar en el patio sin electricidad, ¿conviene llevar una guitarra criolla? Pesá cada argumento.', ['A favor', 'En contra'], [('Su caja amplifica sola', 0), ('Puede acompañar el canto', 0), ('Con viento o mucho ruido se oye poco', 1), ('Hay que cuidarla de golpes', 1)], 'La caja de resonancia ayuda, con límites.'),
 MEM('Uní cada instrumento con lo que vibra.', [('Quena', 'el aire del tubo'), ('Guitarra', 'las cuerdas'), ('Bombo', 'el parche'), ('Maracas', 'semillas que chocan')], 'La fuente define la familia.'),
 MS('[[chequeo]] ¿Cuáles pertenecen a la percusión?', ['Bombo', 'Maracas', 'Violín', 'Trompeta'], ['Bombo', 'Maracas'], 'Se golpean o se sacuden.'),
 MC('Estirás una gomita en el aire y casi no se oye. ¿Qué la ayudaría a sonar más?', ['Ponerla sobre una caja hueca', 'Envolverla en una manta', 'Guardarla en un bolsillo'], 'Ponerla sobre una caja hueca', 'La caja resuena.')],
'2': [
 ORD('[[etapas]] Ordená cómo arranca y termina un ensayo de tu grupo.', ['Acomodarse para verse', 'Contar en voz alta', 'Tocar la canción', 'Mirar el gesto de corte'], 'Se empieza y se termina juntos.'),
 UNI('[[causas]] Uní cada problema del ensamble con su causa probable.', [('El final queda desparejo', 'nadie acordó el corte'), ('No se oye la voz', 'la percusión suena muy fuerte'), ('Cada uno va a otra velocidad', 'no contaron antes'), ('Alguien entra tarde', 'no miraba a quien dirige')], 'Cada acuerdo evita un problema.'),
 TB('[[comparativa]] Completá con PULSO o MELODÍA lo que sostiene cada integrante.', ['Integrante', 'Sostiene'], [('Quien golpea un balde parejo', 'pulso'), ('Quien canta la canción', 'melodía')], 'Las funciones se reparten.'),
 Q('tap_text', '[[error]] Lisandro explica cómo tocar en grupo. Tocá la frase equivocada.', {'segmentos': ['Contamos antes de empezar.', 'Miramos a quien dirige.', 'Cada uno toca tan fuerte como puede.', 'Acordamos una señal de corte.'], 'modo': 'lineas'}, {'tocar': [2]}, 'El volumen tiene que dejar oír.', 'error')],
'3': [
 FO('ABA', 'Escuchá este arreglo completo y elegí cómo se ordenan sus partes.', 'La primera idea regresa.'),
 CLA('[[balanza]] ¿Conviene sumar percusión fuerte a una canción de despedida? Pesá cada argumento.', ['A favor', 'En contra'], [('Puede dar un final enérgico', 0), ('Invita a acompañar con palmas', 0), ('Puede tapar la letra', 1), ('Se pierde el clima emotivo', 1)], 'La intención decide.'),
 MC('Tu grupo quiere que una canción conocida suene íntima. ¿Qué arreglo conviene?', ['Más lenta y con pocas capas', 'Más rápida con mucho bombo', 'Todos cantando a los gritos'], 'Más lenta y con pocas capas', 'Menos capas dan calma.'),
 KWIA('Elegí una canción y contá qué dos cambios le harías para otra ocasión, y por qué.', 'Debe nombrar una canción, dos cambios concretos (velocidad, instrumentos, voces o fuerza) y el motivo ligado a la ocasión.', 'Un arreglo tiene una intención.')],
'4': [
 UNI('[[causas]] Uní cada cambio en un envase con su resultado.', [('Cambiar arroz por porotos', 'suena con otro timbre'), ('Sacudir con más fuerza', 'suena más fuerte'), ('No cerrar bien la tapa', 'se cae el relleno'), ('Dejarlo quieto', 'no suena')], 'Probar de a un cambio enseña.'),
 MS('[[chequeo]] Antes de usar un instrumento casero, ¿qué hay que revisar?', ['Que no tenga filos', 'Que la tapa cierre bien', 'Que sea de vidrio', 'Que tenga partes sueltas filosas'], ['Que no tenga filos', 'Que la tapa cierre bien'], 'La seguridad va primero.'),
 MEM('Uní cada objeto con el efecto que puede contar.', [('Papel arrugado', 'fogata'), ('Arroz cayendo', 'llovizna'), ('Soplo en un tubo', 'viento'), ('Cartón golpeado', 'pasos')], 'Los objetos también narran.'),
 FB('Lo que permite distinguir un sonido de otro aunque suenen igual de fuerte es el ___.', [['timbre']], 'Es el color del sonido.')],
'5': [
 ORD('[[etapas]] Ordená el armado de una maraca con una botella plástica.', ['Lavar y secar la botella', 'Poner semillas o arroz', 'Cerrar y asegurar la tapa', 'Probar cómo suena'], 'Primero se prepara, después se prueba.'),
 FO('ABACA', 'Escuchá lo que toca el ensamble y elegí su forma.', 'La primera parte vuelve entre partes distintas.'),
 Q('tap_text', '[[error]] Sofía cuenta cómo hizo su arreglo. Tocá la decisión que no conviene.', {'segmentos': ['Conservé la melodía.', 'Sumé las capas de a una.', 'Tapé la letra con todos los objetos.', 'Probé y escuché la grabación.'], 'modo': 'lineas'}, {'tocar': [2]}, 'La letra necesita lugar.', 'error'),
 SA('¿Cómo se llama la nueva versión de una canción con otros instrumentos o velocidad?', ['arreglo', 'un arreglo', 'versión', 'una versión'], 'Cambia el traje, no la canción.', 'recordar')]}

EX6 = [
 [1, MC('¿A qué familia pertenece un instrumento donde vibra el aire dentro de un tubo?', ['Viento', 'Cuerda', 'Percusión'], 'Viento', 'Se sopla.')],
 [1, CLA('Ubicá cada instrumento en su familia.', ['Cuerda', 'Percusión'], [('Charango', 0), ('Violín', 0), ('Bombo', 1), ('Maracas', 1)], 'Depende de qué vibra.')],
 [1, TF('En general, un tambor grande suena más grave que uno chico.', 'Verdadero', 'Lo grande suele sonar grave.')],
 [2, MC('¿Qué hace quien dirige un ensamble?', ['Marca entradas y cortes', 'Toca más fuerte que todos', 'Elige la ropa'], 'Marca entradas y cortes', 'Coordina al grupo.')],
 [2, ORD('Ordená lo que se hace para empezar juntos.', ['Verse entre todos', 'Acordar la señal', 'Contar', 'Empezar'], 'El arranque se prepara.')],
 [2, KW('Explicá por qué cada integrante tiene que escuchar a los demás.', [['junt', 'grupo', 'conjunto', 'coordin'], ['volumen', 'fuerte', 'tapar', 'velocidad', 'pulso', 'oir', 'oír', 'escuche', 'desarm']], 'Así el grupo suena unido y nadie tapa a otro.')],
 [3, MC('¿Qué es un arreglo?', ['Una versión nueva de una canción', 'Una guitarra reparada', 'El silencio final'], 'Una versión nueva de una canción', 'Cambia instrumentos, velocidad o voces.', 'recordar')],
 [3, TF('En un arreglo hay que cambiar todo para que no se reconozca la canción.', 'Falso', 'Algo se conserva.')],
 [3, SA('¿Cómo se llama cada parte que suena al mismo tiempo que las demás?', ['capa', 'una capa'], 'Las capas se suman.', 'recordar')],
 [4, MS('¿Qué puede cambiar el sonido de un envase con relleno?', ['El material del relleno', 'El tamaño del envase', 'La forma de sacudirlo', 'El día de la semana'], ['El material del relleno', 'El tamaño del envase', 'La forma de sacudirlo'], 'Material, tamaño y manera de tocar.')],
 [4, FB('Un sonido creado para que imaginemos una tormenta es un ___ sonoro.', [['efecto']], 'Ayuda a contar.')],
 [4, UNI('Uní cada objeto con su función posible.', [('Balde dado vuelta', 'marcar el pulso'), ('Palitos', 'avisar una entrada'), ('Frasco con arroz', 'sonido continuo')], 'Se eligen por lo que aportan.')],
 [4, MC('Querés un tambor casero seguro. ¿Qué objeto conviene?', ['Un tacho plástico', 'Una botella de vidrio', 'Una lata con filos'], 'Un tacho plástico', 'Tiene que ser irrompible y sin filos.')]]

# ---------- carpeta: dos preguntas y un proyecto musical ----------
Q_ = {
5: [
 [('Tu primo dice que una buena canción nunca repite nada. ¿Qué le respondés y con qué ejemplo?', 'Repetir ayuda a reconocer y recordar; el ejemplo puede ser un estribillo que vuelve.'), ('En el acto, el coro canta suave y de golpe todos cantan fuerte con palmas. ¿Qué recurso es y qué provoca?', 'Es un contraste: cambia la fuerza, sorprende y renueva la atención.')],
 [('Nina quiere que el público cante con ella en el festival. ¿Qué parte de su canción conviene que repita y por qué?', 'El estribillo, porque vuelve igual, resume la idea y se recuerda rápido.'), ('Una canción tiene dos estrofas y dos estribillos y el grupo siente que ya aburre. ¿Qué parte sumarías y cómo?', 'Un puente: una parte distinta que cambie el clima y prepare el último estribillo.')],
 [('Bauti quiere escribir sobre su equipo, sus vacaciones y su perro en la misma canción. ¿Qué le aconsejás hacer primero?', 'Elegir una sola idea principal y después juntar palabras y escenas sobre ella.'), ('Un verso se lee bien en el papel, pero al cantarlo Lara se traba siempre. ¿Cómo puede resolverlo?', 'Probarlo en voz alta, acortarlo o cambiar el orden o alguna palabra.')],
 [('En una ronda de improvisación todos suenan a la vez y nadie se escucha. ¿Qué acuerdos propondrías al grupo?', 'Una base sostenida por alguien, turnos y una señal de cierre.'), ('A Teo no se le ocurre nada cuando llega su turno de improvisar con la voz. ¿Cómo puede empezar?', 'Con un sonido corto que repite y cambia de a poco, dejando silencios.')]],
6: [
 [('En el acto suenan una quena, un charango y un bombo. ¿Qué vibra en cada uno y de qué familia es?', 'Quena: aire, viento. Charango: cuerdas, cuerda. Bombo: parche, percusión.'), ('Gael estira una gomita entre sus dedos y casi no se oye. ¿Qué podría agregar y por qué?', 'Una caja hueca: resuena y hace que la vibración se escuche más.')],
 [('En el ensayo, el bombo suena tan fuerte que no se entiende la letra. ¿Qué cambios le proponés al grupo?', 'Bajar el volumen de la percusión, repartir funciones y escucharse entre todos.'), ('Tu grupo termina siempre desparejo y alguien queda tocando solo. ¿Qué pueden acordar antes de empezar?', 'Un gesto, mirada o palabra clara para cortar y quién la marca.')],
 [('Quieren que una canción tranquila sirva para un festejo del curso. ¿Qué cambiarían y qué dejarían igual?', 'Cambian velocidad, fuerza o instrumentos; conservan la melodía para que se reconozca.'), ('En la nueva versión sumaron muchas capas y ya no se entiende la canción. ¿Qué harías y por qué?', 'Sacar capas de fondo y sumarlas de a una para que la letra tenga lugar.')],
 [('Para la clase, Uma quiere llevar un frasco de vidrio con piedras como maraca. ¿Qué le aconsejás cambiar?', 'Usar un envase irrompible, sin filos y bien cerrado.'), ('Una botella con arroz suena distinto que la misma botella con porotos. ¿Cómo lo explicarías a tu compañero?', 'Cambia el material que choca, y con eso cambia el timbre.')]]}

pr(5,1,'El juego del cambio','Una secuencia de palmas y golpes en la mesa con una idea que vuelve, cambia y se interrumpe.','Inventá una idea corta con palmas, repetila, variala y sumale una parte distinta.','Que quien te escuche pueda decir en qué momento cambiaste.',['Tus manos','una mesa','una hoja'],[
 s('La idea','Inventá con palmas una idea muy corta que puedas recordar y repetila tres veces hasta que salga pareja.','manos nota','una idea corta'),
 s('Variar','Hacé la misma idea cambiando una sola cosa, como la fuerza o la velocidad, para que todavía se reconozca.','manos flechas','cambiar un detalle'),
 s('Contrastar','Sumá una parte muy distinta, con golpes en la mesa por ejemplo, y después volvé a tu idea del comienzo.','estrella manos','algo distinto'),
 s('Mostrar','Mostrale la secuencia completa a alguien de tu casa y pedile que levante la mano cuando note un cambio.','persona charla','probar con alguien')],'Elegís los sonidos, los cambios y el orden.',['La idea principal se reconoce.','Hay al menos un cambio pequeño.','Hay una parte claramente distinta.'],'¿Qué cambio notó primero la persona que te escuchó?')
pr(5,2,'El mapa de tu canción','Un cartel con las partes de una canción que conozcas, en el orden en que aparecen.','Escuchá una canción y marcá en una hoja dónde vuelve el estribillo y qué partes son nuevas.','Usar un color para lo que vuelve y otro para lo que aparece una sola vez.',['Una canción que puedas repetir','una hoja','dos colores'],[
 s('Primera escucha','Escuchá la canción entera sin anotar y prestá atención a la frase que vuelve más de una vez.','oreja nota','buscar lo que vuelve'),
 s('Marcar','Escuchala otra vez y hacé una marca en la hoja cada vez que empieza una parte, de izquierda a derecha.','lista lapiz','una marca por parte'),
 s('Colorear','Pintá con un mismo color las partes que se repiten y con otro las que suenan una sola vez en la canción.','hoja estrella','dos colores'),
 s('Explicar','Con tu cartel, contale a alguien cómo está armada la canción y en qué momento aparece algo distinto.','persona charla','contar la forma')],'Elegís la canción y cómo dibujar las marcas.',['Marcaste cada comienzo de parte.','Lo que vuelve tiene el mismo color.','Señalaste lo que aparece una vez.'],'¿La canción tenía una parte que no esperabas?')
pr(5,3,'Tu primer estribillo','Un estribillo propio, con letra corta y una melodía que puedas tararear.','Componé un estribillo de dos a cuatro versos sobre una idea que te importe.','Que otra persona pueda repetirlo después de escucharlo dos veces.',['Una hoja','lápiz','un teléfono para grabar'],[
 s('El tema','Elegí una sola idea sobre la que quieras cantar y anotá alrededor seis palabras que tengan relación con ella.','lapiz hoja','juntar palabras'),
 s('Los versos','Escribí de dos a cuatro líneas cortas usando algunas de esas palabras y leelas en voz alta para probarlas.','lista charla','líneas cortas'),
 s('La melodía','Cantá las líneas como te salga, probá dos maneras distintas y quedate con la que sea más fácil de recordar.','canta nota','probar dos maneras'),
 s('Grabar','Grabá tu estribillo, escuchalo y cambiá una sola cosa que no te convenza antes de hacer la versión final.','telefono oreja','grabar y corregir')],'Elegís el tema, las palabras y la melodía.',['Habla de una sola idea.','Se puede cantar sin trabarse.','Corregiste algo después de escucharte.'],'¿Qué cambiaste después de oír la grabación?')
pr(5,4,'La ronda improvisada','Una ronda corta de improvisación con una base pareja, turnos y un final acordado.','Organizá una ronda con una o dos personas: una sostiene la base y otra inventa encima.','Contestar la idea de la otra persona en lugar de tapar su turno.',['Tu voz y tus manos','una o dos personas','un teléfono'],[
 s('La base','Acordá un patrón sencillo de palmas o golpes suaves y practiquen hasta que salga parejo sin mirarse las manos.','manos grupo','una base pareja'),
 s('Los acuerdos','Decidan quién empieza, cuándo cambia el turno y qué gesto avisa que la ronda tiene que terminar para todos.','charla tilde','turnos y señal'),
 s('Improvisar','Mientras otra persona sostiene la base, inventá sonidos con la voz usando ideas cortas y dejando algún silencio.','canta nota','inventar encima'),
 s('Escuchar','Graben una ronda, escúchenla juntos y digan un momento en el que una idea respondió a la anterior.','telefono oreja','volver a escuchar')],'Elegís los sonidos y los acuerdos del grupo.',['La base se mantuvo.','Cada persona tuvo su turno.','Terminaron con la señal.'],'¿Qué idea de la otra persona te dio ganas de contestar?')
pr(6,1,'Familias de tu casa','Una muestra sonora con un objeto o instrumento de cada familia: cuerda, viento y percusión.','Reuní un ejemplo de cada familia, hacelo sonar y explicá qué vibra en cada caso.','Encontrar algo de cuerda armado por vos, como una gomita sobre una caja.',['Una caja de cartón y una gomita ancha','un tubo de cartón','un tacho plástico'],[
 s('Percusión','Buscá un tacho o una caja firme y probá golpearlo suave con la mano en el centro y cerca del borde.','manos frasco','golpear'),
 s('Cuerda','Con ayuda de una persona adulta, estirá una gomita ancha alrededor de una caja abierta y pulsala con un dedo.','manos nota','pulsar'),
 s('Viento','Soplá a través de un tubo de cartón haciendo distintos sonidos con la boca y notá cómo cambia al pasar por el tubo.','canta flechas','soplar'),
 s('Presentar','Mostrá los tres a alguien, hacé sonar cada uno y explicá qué parte vibra y a qué familia representa.','persona charla','explicar cada uno')],'Elegís los objetos y el orden de la muestra.',['Hay un ejemplo de cada familia.','Explicaste qué vibra.','Los objetos son seguros.'],'¿Cuál de los tres sonó más fuerte y por qué creés que fue?')
pr(6,2,'Tu ensamble de tres','Una canción conocida interpretada en grupo con una función distinta para cada persona.','Armá un grupo de dos o tres, repartan funciones y toquen juntos con un comienzo y un final claros.','Que la voz se entienda aunque el acompañamiento siga sonando.',['Una canción que sepan','objetos para percutir','un teléfono'],[
 s('Repartir','Decidan quién canta, quién marca el pulso y quién suma un sonido suave, y anotenlo en una hoja.','grupo lista','una función cada uno'),
 s('Señales','Acuerden cómo van a contar antes de empezar y qué gesto van a usar para cortar todos al mismo tiempo.','manos tilde','contar y cortar'),
 s('Ensayar','Toquen la canción una vez, detengan donde se desarme y vuelvan a probar solamente esa parte más despacio.','grupo nota','ensayar de a partes'),
 s('Grabar','Graben la versión completa, escúchenla y ajusten el volumen de quien esté tapando a las demás personas.','telefono oreja','ajustar el volumen')],'Eligen la canción, las funciones y las señales.',['Empezaron juntos.','Se entiende la letra.','Terminaron con la señal.'],'¿Qué fue más difícil: empezar, sostener o terminar?')
pr(6,3,'La misma canción, otro clima','Dos versiones de un estribillo conocido: una para un festejo y otra para un momento tranquilo.','Cantá el mismo estribillo de dos maneras y explicá qué cambiaste en cada una.','Lograr dos climas distintos sin cambiar la letra.',['Un estribillo que sepas','tus manos','un teléfono'],[
 s('Elegir','Elegí un estribillo que sepas de memoria y cantalo una vez como suena normalmente para tenerlo presente.','canta nota','el original'),
 s('Festejo','Hacé una versión con más energía: probá ir más rápido, cantar más fuerte o acompañarte con palmas parejas.','manos estrella','versión con energía'),
 s('Calma','Hacé otra versión tranquila: probá ir más despacio, cantar suave y dejar pausas entre una frase y otra.','nube canta','versión tranquila'),
 s('Comparar','Grabá las dos, escuchalas seguidas y anotá qué cambio influyó más para que el clima fuera distinto.','telefono hoja','comparar las dos')],'Elegís el estribillo y los cambios de cada versión.',['Se reconoce la canción en las dos.','Los climas son distintos.','Explicaste los cambios.'],'¿Cuál cambio transformó más la canción?')
pr(6,4,'El cuento de los objetos','Un instrumento casero y una escena corta contada solamente con sonidos.','Armá un instrumento seguro y usalo con otros objetos para contar una escena de lluvia, viaje o fiesta.','Que alguien adivine la escena con los ojos cerrados.',['Una botella plástica y arroz','papel','una caja de cartón'],[
 s('Armar','Lavá y secá una botella plástica, ponele un puñado de arroz y asegurá bien la tapa antes de sacudirla.','frasco tilde','una maraca segura'),
 s('Explorar','Probá tres objetos de tu casa que no se rompan y anotá qué cosa te hace imaginar cada uno de sus sonidos.','oreja lista','qué sugiere cada uno'),
 s('Ordenar','Escribí en orden tres momentos de tu escena y elegí qué sonido va a contar cada uno y cuánto va a durar.','lista reloj','tres momentos'),
 s('Representar','Pedile a alguien que cierre los ojos, hacé sonar tu escena completa y preguntale qué imaginó al escucharla.','persona charla','¿qué imaginaste?')],'Elegís la escena, los objetos y el orden.',['Los objetos son seguros.','La escena tiene tres momentos.','Alguien pudo imaginar lo que pasaba.'],'¿Qué sonido fue el más fácil de reconocer?')

TIT = {5: ('Forma y composición', 'Nivel jefe: forma y composición'), 6: ('Instrumentos y ensambles', 'Nivel jefe: instrumentos y ensambles')}
for num, L, A, EX in ((5, L5, A5, EX5), (6, L6, A6, EX6)):
    ruta = f'contenido/arte-2/mision-{num}/mision-{num}.json'
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    json.dump({'subject_id': '2f89a21c-f6a3-4e59-a456-42200a22c287', 'tema': num, 'practica': 'Actividades generales', 'examen_titulo': TIT[num][1], 'niveles': {k: {} for k in '1234'}, 'act': {}, 'examen': []}, open(ruta, 'w'), ensure_ascii=False)
    def aj(M, num=num, A=A, EX=EX):
        M['act'] = A; M['examen'] = EX
        for k in (1, 2, 3, 4):
            N_ = M['niveles'][str(k)]
            (q1, a1), (q2, a2) = Q_[num][k-1]
            titulo, que, cons, des, mat, pasos, ver, rev, det = P[(num, k)]
            out = []
            for i, (t, x, iconos, pie) in enumerate(pasos, 1):
                svg = dibujo(iconos, pie, i, (V, N, AZ_, G)[k-1]).encode()
                nom = f'assets/producciones/arte-2/m{num}-{k}-paso{i}.svg'; open(nom, 'wb').write(svg)
                out.append({'titulo': t, 'texto': x, 'imagen': f'/{nom}?v={hashlib.sha256(svg).hexdigest()[:8]}'})
            N_['carpeta'] = [q1, q2, {'tipo': 'produccion', 'dificultad': (num-1)*4+k, 'titulo': titulo, 'que_vas_a_crear': que, 'consigna': cons, 'desafio': des, 'materiales': mat, 'pasos': out, 'tu_version': ver, 'revisa': rev, 'detalle': det,
                'ejemplo_alt': f'Ilustración del proyecto: {titulo}', 'ejemplo_pie': 'Es una ilustración del último paso: tu proyecto lleva tus propias decisiones.'}]
            N_['soluciones'] = {'carpeta': [a1, a2, 'No hay una única solución. Revisá tu obra con la lista «Revisá antes de entregar».']}
            N_['carpeta_nivel'] = ['aplicar', 'analizar', 'aplicar']
    guardar(ruta, L, ajustes=aj)
