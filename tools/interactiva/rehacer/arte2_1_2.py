# -*- coding: utf-8 -*-
# Arte y Comunicación II (Avanzado, Año 2) · Misiones 1 y 2 (COMÚN): lección interactiva, actividades, examen y carpeta.
import sys, json
import os
exec(open(os.path.join('tools/interactiva/rehacer/arte2_head.py'), encoding='utf-8').read())
sys.path.insert(0, 'tools/carpeta'); from arte2_producciones import PRODUCCIONES

# ================= MISIÓN 1 · ESCUCHAR MÚSICA CON ATENCIÓN =================
L1 = {}
L1['1'] = {'temas': [
 T('Las capas de una canción', m('estudio'),
   clas('Ubicá cada sonido en la capa que ocupa en una canción.', ['Voz principal', 'Acompañamiento', 'Base rítmica'], [['La cantante que lleva la letra', 0], ['Los acordes de una guitarra detrás', 1], ['El golpe parejo de un bombo', 2], ['Un teclado sosteniendo acordes', 1], ['Los platillos marcando el tiempo', 2], ['Un saxo que toma el tema solo', 0]]),
   ('Capa sonora', 'Cada una de las partes que suenan al mismo tiempo en una canción y que se pueden seguir por separado.'),
   'Una canción parece un bloque, pero está hecha de partes superpuestas. Cuando elegís seguir una sola, por ejemplo el bajo o la percusión, aparecen detalles que antes pasaban de largo. Por eso conviene escuchar varias veces el mismo fragmento.',
   ['Voz o instrumento principal: lo que se recuerda.', 'Acompañamiento: sostiene por debajo.', 'Base rítmica: ordena el tiempo.']),
 T('Seguir la melodía', m('teclado', modo='melodia'),
   eleg('Elegí la respuesta que corresponde.', [('Silbás al salir de clase la parte de una canción que te quedó. ¿Qué estás repitiendo?', ['La melodía', 'El volumen del equipo', 'La tapa del disco'], 'Es lo que se puede cantar.'), ('En un tema, las notas suben de a poco antes del estribillo. ¿Qué cambia en la melodía?', ['Su dibujo: va hacia sonidos más agudos', 'La cantidad de parlantes', 'El nombre del grupo'], 'Pensá en una línea que sube.')]),
   ('Melodía', 'Sucesión de sonidos de distinta altura que se perciben como una sola línea que se puede cantar o tararear.'),
   'Seguir la melodía es seguir una línea: a veces sube, a veces baja y a veces repite la misma nota. A ese dibujo que arma la línea se lo llama contorno. Reconocerlo te ayuda a notar cuándo una parte vuelve igual y cuándo vuelve cambiada.',
   ['La melodía tiene un contorno.', 'Puede subir, bajar o quedarse.', 'No es lo mismo que la letra.']),
 T('Tres escuchas, tres preguntas', reco('Escuchar en tres vueltas', '🎧', ['Primera vuelta', '👂', 'escuchar entera sin anotar', 'una impresión general'], ['Segunda vuelta', '🔍', 'elegir una capa y seguirla', 'un detalle concreto'], ['Tercera vuelta', '🧭', 'ubicar dónde algo cambia', 'los momentos del tema'], ['Cierre', '✍️', 'escribir qué escuchaste antes de opinar', 'una descripción con pruebas']),
   orden('Vas a presentar una canción en clase. Ordená cómo escucharla.', ['Escucharla entera sin anotar', 'Seguir una sola capa', 'Marcar dónde cambia', 'Escribir lo escuchado y después opinar']),
   ('Escucha activa', 'Forma de escuchar en la que se presta atención a algo elegido y se puede contar después qué pasó en el sonido.'),
   'Oír es recibir sonidos aunque estés pensando en otra cosa. Escuchar con atención es decidir qué buscar en cada vuelta. Además, separar lo que suena de lo que te gusta permite conversar sobre una música aunque no sea de tus preferidas.',
   ['Primero la impresión general.', 'Después una cosa por vez.', 'Describir antes de juzgar.'])],
 'recuerda': [
  R('Capas', 'En una canción suenan a la vez varias partes que se pueden seguir una por una.', 'Voz, guitarra y bombo.'),
  R('Melodía', 'Es la línea de sonidos que suben y bajan y que se puede cantar de memoria.', 'El estribillo tarareado.'),
  R('Contorno', 'Es el dibujo que hace la melodía al subir, bajar o repetir una nota.', 'Sube antes del estribillo.'),
  R('Escuchar activamente', 'Es elegir qué atender en cada vuelta y poder contar después lo que sonó.', 'Seguir solo el bajo.')]}

L1['2'] = {'temas': [
 T('Cuatro rasgos de un sonido', m('sonido_param'), m('sonido_param_x'),
   ('Parámetros del sonido', 'Los cuatro rasgos que permiten describir un sonido y diferenciarlo de otros: su altura, su duración, su intensidad y su timbre.'),
   'Decir que un sonido es lindo no alcanza para reconocerlo. En cambio, si contás si es grave o agudo, largo o corto, fuerte o suave y con qué color suena, otra persona puede imaginarlo sin haberlo escuchado.',
   ['Altura: grave o agudo.', 'Duración e intensidad: cuánto dura y cuán fuerte.', 'Agudo no quiere decir fuerte.']),
 T('La altura en las voces', m('registros_voz'), m('registros_voz_x'),
   ('Registro de voz', 'Zona de sonidos graves o agudos en la que una voz canta cómodamente sin forzarse.'),
   'Las voces también se ordenan por altura. En un coro se suele hablar de soprano, contralto, tenor y bajo, de la más aguda a la más grave. Son orientaciones para repartir partes, no etiquetas de calidad: ninguna voz es mejor que otra.',
   ['Soprano y contralto: las más agudas.', 'Tenor y bajo: las más graves.', 'Cada persona tiene su zona cómoda.']),
 T('El timbre: quién está sonando', m('instrumentos'), m('instrumentos_x'),
   ('Timbre', 'Color propio de un sonido, que permite reconocer su fuente aunque otra suene con la misma altura.'),
   'Una flauta y un violín pueden tocar la misma nota con la misma fuerza y aun así los distinguís. La diferencia está en cómo vibra cada uno. Los instrumentos se agrupan por familias según qué parte vibra: cuerdas, aire o percusión.',
   ['El timbre identifica la fuente.', 'Cuerdas, vientos y percusión.', 'La misma nota suena distinta en cada una.'])],
 'recuerda': [
  R('Altura', 'Es el rasgo que ordena los sonidos de graves a agudos según cuánto vibran por segundo.', 'Un silbato es agudo.'),
  R('Duración', 'Es el tiempo que se mantiene un sonido desde que empieza hasta que se apaga.', 'Un acorde largo.'),
  R('Intensidad', 'Es la fuerza con la que llega un sonido, de muy suave a muy fuerte.', 'Un susurro.'),
  R('Timbre', 'Es el color que permite reconocer qué voz o instrumento está produciendo el sonido.', 'Flauta o violín.')]}

L1['3'] = {'temas': [
 T('Dibujar lo que suena', m('mapa_escucha'), m('mapa_escucha_x'),
   ('Mapa de escucha', 'Dibujo propio que representa en orden lo que suena en una música, usando posiciones, largos y figuras.'),
   'No hace falta saber leer partituras para registrar una música. En un mapa, lo agudo puede ir arriba, lo grave abajo, los sonidos largos como líneas y los cortos como puntos. Lo importante es anotar las reglas en una leyenda para que otro pueda leerlo.',
   ['Se lee de izquierda a derecha.', 'Arriba agudo, abajo grave.', 'La leyenda explica cada signo.']),
 T('Las partes que vuelven', m('forma_musical'), m('forma_musical_x'),
   ('Forma musical', 'Orden en que se organizan las secciones de una obra, según cuáles se repiten y cuáles son nuevas.'),
   'Para nombrar las secciones se usan letras: la primera idea es A, una distinta es B y otra más es C. Si la primera regresa, vuelve a llamarse A. Así una canción con estrofa, estribillo y estrofa se resume en tres letras.',
   ['Letra nueva: idea nueva.', 'Misma letra: idea que vuelve.', 'El rondó regresa varias veces a A.']),
 T('Armar tu propio mapa', reco('Del sonido al dibujo', '🗺️', ['Elegir', '🎵', 'un fragmento corto, de un minuto', 'algo que entra en una hoja'], ['Cortar', '✂️', 'marcar dónde cambia de sección', 'casilleros en orden'], ['Dibujar', '✏️', 'un signo para cada sonido que se destaca', 'el contenido de cada casillero'], ['Probar', '🔁', 'escuchar siguiendo el dibujo con el dedo', 'correcciones']),
   unir('Uní cada cosa que se escucha con la forma de anotarla en un mapa.', [('Un sonido agudo', 'Una marca ubicada arriba'), ('Una nota que se sostiene', 'Una línea larga'), ('Golpes sueltos', 'Puntos separados'), ('Cambio de sección', 'Una raya vertical con letra nueva')]),
   ('Leyenda', 'Lista breve que explica qué significa cada signo usado en un mapa para que otra persona lo entienda.'),
   'Un mapa no tiene que ser lindo para ser útil: tiene que poder seguirse mientras suena. Por eso se prueba escuchando otra vez y señalando con el dedo. Cuando el dedo se pierde, ahí falta un signo o sobra información.',
   ['Fragmentos cortos al principio.', 'Un signo, un significado.', 'Se corrige volviendo a escuchar.'])],
 'recuerda': [
  R('Mapa de escucha', 'Es un dibujo ordenado en el tiempo que muestra lo que suena en una música.', 'Líneas, puntos y alturas.'),
  R('Leyenda', 'Es la lista que aclara qué representa cada signo del mapa que hiciste.', 'Punto igual a golpe.'),
  R('Sección', 'Es una parte de la obra con una idea reconocible, que puede volver o no.', 'El estribillo.'),
  R('Forma ABA', 'Es la organización en la que una primera idea regresa después de una parte distinta.', 'Estrofa, puente, estrofa.')]}

L1['4'] = {'temas': [
 T('Para qué se hace música', tabla('Usos de la música', ['Situación', 'Qué función cumple'], [['Canción para dormir', 'Calmar y acompañar'], ['Cantos de una cancha', 'Unir a un grupo'], ['Música de una ceremonia', 'Marcar un momento importante'], ['Canción de trabajo', 'Coordinar un esfuerzo']], 'La misma música puede cumplir más de una función.'),
   clas('¿Qué función cumple la música en cada caso?', ['Acompañar o calmar', 'Reunir a un grupo', 'Coordinar movimientos'], [['Un arrullo a un bebé', 0], ['La hinchada antes del partido', 1], ['Una canción para remar parejo', 2], ['Música suave para concentrarse', 0], ['Un coro en una fiesta del pueblo', 1], ['La cuenta cantada al levantar algo pesado', 2]]),
   ('Función de la música', 'Para qué se usa una música en una situación concreta y qué produce en las personas que participan.'),
   'Muchas músicas no nacieron para escucharse sentado. Se cantan para trabajar, celebrar, despedir o pedir. Para entender una obra conviene preguntar quién la hace, dónde y con qué motivo, antes de compararla con lo que uno acostumbra escuchar.',
   ['Preguntar quién, dónde y para qué.', 'Escuchar es una de muchas funciones.', 'El contexto cambia el sentido.']),
 T('La música cambia lo que vemos', m('musica_imagen'), m('musica_imagen_x'),
   ('Sentido', 'Lo que una música hace entender o sentir al unirse con una escena, una historia o un momento.'),
   'La misma imagen puede parecer alegre, triste o de suspenso según lo que suena. El cine y las publicidades usan eso a propósito. Reconocerlo permite preguntarse qué parte de lo que sentís viene de la imagen y cuál viene del sonido.',
   ['Una escena admite varias músicas.', 'El sonido orienta la interpretación.', 'Se puede probar cambiándola.']),
 T('Escuchar sin prejuzgar', marcar('Dos comentarios sobre una música desconocida', ('Primer comentario', 'Esa música {{es ruido|juzga sin describir}} y {{no tiene nada de arte|descarta antes de escuchar}}.', 'Opina sin haber escuchado.'), ('Segundo comentario', 'Usa {{voces que se responden|describe lo que suena}} y {{tambores que repiten un patrón|describe lo que suena}}.', 'Describe y deja lugar a preguntar.')),
   mx('Tocá las frases que describen lo que suena y no solo juzgan.', '[[El coro contesta a una voz sola|1]] [[Es música de gente rara|0]] [[El ritmo se repite todo el tiempo|1]] [[Eso no sirve para nada|0]] [[La flauta toca notas muy agudas|1]]'),
   ('Prejuicio', 'Opinión formada antes de conocer algo, que se apoya en ideas previas y no en lo que realmente ocurre.'),
   'Lo que suena extraño suele parecer peor solo porque no conocemos sus reglas. No hace falta que todo guste, pero sí es posible separar dos frases distintas: a mí no me gusta y eso no vale. La primera habla de vos; la segunda descarta a otras personas.',
   ['Describir antes de opinar.', 'No gustar no es lo mismo que no valer.', 'Preguntar por el contexto.'])],
 'recuerda': [
  R('Función', 'Es el motivo por el que una música se hace o se usa en una situación.', 'Arrullar a un bebé.'),
  R('Contexto', 'Es el lugar, el momento y las personas que rodean a una música cuando suena.', 'Una fiesta del pueblo.'),
  R('Música e imagen', 'El sonido puede cambiar la manera en que se interpreta una misma escena.', 'Suspenso en un pasillo.'),
  R('Prejuicio', 'Es juzgar una música antes de escucharla, apoyándose en ideas que ya se traían.', '«Eso es ruido».')]}

A1 = {}
A1['1'] = [
  MS('[[chequeo]] Lucas resume una canción así: «Está buena, es de mi grupo favorito». ¿Qué le falta para mostrar que escuchó?', ['Nombrar alguna capa que suena', 'Contar dónde algo cambia', 'Decir cuántos años tiene', 'Repetir que le gusta mucho'], ['Nombrar alguna capa que suena', 'Contar dónde algo cambia'], 'Escuchar se demuestra con datos del sonido.', 'analizar'),
  MEM('Uní cada vuelta de escucha con lo que se busca en ella.', [('Primera vuelta', 'la impresión general'), ('Segunda vuelta', 'una sola capa'), ('Tercera vuelta', 'dónde cambia'), ('Cierre', 'escribir lo escuchado')], 'Cada vuelta tiene un objetivo.'),
  MC('En una canción dejás de entender la letra, pero todavía reconocés la línea que sube y baja. ¿Qué seguís reconociendo?', ['La melodía', 'La tapa del disco', 'El volumen'], 'La melodía', 'La melodía no depende de las palabras.', 'aplicar'),
  CLA('Ana anotó lo que oyó en un recital. ¿Cada cosa pertenece a la base rítmica o a la voz principal?', ['Base rítmica', 'Voz principal'], [('Un bombo que golpea parejo', 0), ('El cantante que dice la letra', 1), ('Los platillos en cada tiempo', 0), ('Una voz que entona el estribillo', 1)], 'La base ordena el tiempo; la voz lleva el tema.')]
A1['2'] = [
  Q('short_answer', '[[melodia:60,64,67,64]] Escuchá la melodía que sube y vuelve a bajar, y tocala en el teclado.', {}, {'acepta': ['Do Mi Sol Mi']}, 'Sube dos saltos y baja uno.', 'aplicar'),
  MEM('Uní cada descripción con el parámetro del sonido del que habla.', [('Un silbido muy finito', 'altura'), ('Una sirena que no se corta', 'duración'), ('Un grito en una sala vacía', 'intensidad'), ('Saber que es una flauta', 'timbre')], 'Cada frase habla de un rasgo.'),
  Q('table_fill', '[[comparativa]] Completá con AGUDO o GRAVE según la altura de cada sonido de la plaza.', {'columnas': ['Sonido', 'Altura'], 'filas': [['El piar de un pichón', ''], ['El motor de un camión detenido', '']]}, {'celdas': {'1|Altura': ['agudo'], '2|Altura': ['grave']}}, 'La altura no depende del volumen.', 'aplicar'),
  MC('Dos compañeras tocan la misma nota, igual de fuerte: una en guitarra y otra en flauta. ¿Qué permite distinguirlas?', ['El timbre', 'La altura', 'La intensidad'], 'El timbre', 'Cada instrumento tiene su color.', 'analizar')]
A1['3'] = [
  Q('multiple_choice', '[[forma:ABA]] Escuchá la obra: una idea, otra distinta y después lo que sigue. ¿Cómo se ordena?', mez(['AB', 'ABA', 'ABACA']), {'correcta': 'ABA'}, 'La primera idea regresa al final.', 'analizar'),
  ORD('[[etapas]] Querés hacer el mapa de escucha de un fragmento. Ordená el trabajo.', ['Elegir un fragmento corto', 'Marcar dónde cambia de sección', 'Dibujar un signo para cada sonido', 'Escuchar otra vez y corregir'], 'Primero se divide, después se dibuja.', 'aplicar'),
  UNI('En un mapa de escucha, uní cada signo de la leyenda con lo que representa.', [('Línea larga abajo', 'un sonido grave que se sostiene'), ('Puntos arriba', 'sonidos agudos y cortos'), ('Línea que sube', 'notas cada vez más agudas'), ('Espacio vacío', 'un silencio')], 'Posición y largo dicen cosas distintas.', 'aplicar'),
  FB('Sofía anotó A, B, A, C, A porque la primera idea vuelve varias veces; esa organización se llama ___.', [['rondó', 'rondo', 'un rondó', 'un rondo']], 'El rondó regresa a A entre partes nuevas.', 'aplicar')]
A1['4'] = [
  UNI('[[causas]] Uní cada situación con lo que busca la música que suena en ella.', [('Un arrullo de noche', 'calmar'), ('Cantos de una hinchada', 'unir al grupo'), ('Una canción para remar', 'coordinar movimientos'), ('Música de una escena de miedo', 'crear suspenso')], 'La función depende de la situación.', 'aplicar'),
  CLA('[[balanza]] ¿Conviene opinar sobre una música después de una sola vuelta? Pesá cada argumento.', ['A favor', 'En contra'], [('Se guarda la primera impresión', 0), ('Es rápido si hay poco tiempo', 0), ('Pasan de largo muchas capas', 1), ('Se juzga sin saber para qué se hizo', 1)], 'Una impresión sirve para empezar, no para cerrar.'),
  MS('En una publicidad cambian una música alegre por una lenta y grave, sin tocar la imagen. ¿Qué puede pasar?', ['La escena puede parecer triste', 'Cambia lo que el público interpreta', 'Los colores se apagan solos', 'Los actores actúan de otra manera'], ['La escena puede parecer triste', 'Cambia lo que el público interpreta'], 'La imagen es la misma; cambia la lectura.', 'analizar'),
  Q('tap_text', '[[error]] Tomás comenta un canto de otro país. Tocá la frase que juzga sin escuchar.', {'segmentos': ['Canta una voz y le responde un grupo.', 'Se oyen palmas que se repiten.', 'Seguro que eso no es música de verdad.', 'Me gustaría saber cuándo se canta.'], 'modo': 'lineas'}, {'tocar': [2]}, 'Descarta antes de conocer.', 'error')]
A1['5'] = [
  Q('multiple_choice', '[[forma:AB]] Escuchá este fragmento completo y elegí cómo se ordenan sus secciones.', mez(['AB', 'ABA', 'ABACA']), {'correcta': 'AB'}, 'Hay dos ideas y la primera no vuelve.', 'analizar'),
  MEM('Uní cada término con un ejemplo de una banda de la escuela.', [('Capa', 'el bajo que suena debajo'), ('Melodía', 'lo que el público tararea'), ('Timbre', 'saber que entró la trompeta'), ('Función', 'tocar para animar un acto')], 'Cada término se reconoce en la práctica.'),
  MS('[[chequeo]] Una ficha dice: «Música aburrida, igual a todas». ¿Qué señales muestran que no hubo escucha?', ['No describe ningún sonido', 'Compara sin dar un ejemplo', 'Usa pocas palabras largas', 'Está escrita en lápiz'], ['No describe ningún sonido', 'Compara sin dar un ejemplo'], 'Una ficha necesita pruebas del sonido.', 'error'),
  KWIA('Tu primo dice que una canción de cuna de otra cultura «no tiene gracia porque siempre repite». Respondé usando la función de esa música.', 'Debe explicar que la repetición ayuda a calmar o dormir, que la función es acompañar y que conviene conocer el contexto antes de juzgar.', 'La función explica decisiones de la música.')]

EX1 = [
 [1, MC('En un tema suenan voz, guitarra y batería. Seguís solo la batería para contar qué hace. ¿Qué estás escuchando?', ['Una capa de la canción', 'La forma completa', 'El nombre del estilo'], 'Una capa de la canción', 'Cada capa se puede seguir aparte.')],
 [1, ORD('Ordená cómo trabajar una canción que vas a explicar a otra división.', ['Escuchar entera', 'Elegir una capa', 'Marcar cambios', 'Escribir y opinar'], 'De lo general a lo particular.')],
 [1, TF('Si una canción no te gusta, no es posible describir con precisión lo que suena en ella.', 'Falso', 'Describir y gustar son cosas distintas.')],
 [2, UNI('Uní cada pedido de un director de coro con el parámetro que quiere cambiar.', [('Cantá más bajito', 'intensidad'), ('Sostené esa nota', 'duración'), ('Subí a una nota más aguda', 'altura'), ('Que suene como flauta', 'timbre')], 'Cada pedido toca un rasgo.')],
 [2, MC('Una voz canta cómoda en las notas más graves del coro. ¿En qué grupo conviene ubicarla?', ['Bajos', 'Sopranos', 'Contraltos'], 'Bajos', 'El bajo es el registro más grave.')],
 [2, SA('Escuchás sin mirar y sabés que entró un violín y no un clarinete. ¿Qué parámetro te lo dice?', ['timbre', 'el timbre'], 'El timbre identifica la fuente.')],
 [3, MC('Una obra presenta una idea, pasa a otra y vuelve a la primera. ¿Con qué letras se resume?', ['ABA', 'AAB', 'ABC'], 'ABA', 'La idea que vuelve conserva su letra.')],
 [3, CLA('En el mapa de un compañero, ¿cada decisión ayuda a leerlo o lo complica?', ['Ayuda', 'Complica'], [('Tiene una leyenda de signos', 0), ('Va de izquierda a derecha', 0), ('Un mismo punto significa dos cosas', 1), ('No marca dónde cambia la sección', 1)], 'Un mapa tiene que poder seguirse.')],
 [3, KW('Tu mapa se ve prolijo, pero al escuchar de nuevo te perdés en la mitad. Explicá qué revisarías.', [['leyenda', 'signo', 'signos'], ['escuchar', 'seccion', 'sección', 'cambio']], 'Revisar signos y marcas de cambio.')],
 [4, MC('En una cosecha, un grupo canta para mover las herramientas al mismo tiempo. ¿Qué función cumple el canto?', ['Coordinar el trabajo', 'Vender entradas', 'Dormir a alguien'], 'Coordinar el trabajo', 'El pulso común ordena el esfuerzo.')],
 [4, MS('Antes de escribir sobre una música que no conocés, ¿qué conviene averiguar?', ['Quiénes la hacen', 'En qué situación suena', 'Para qué se usa', 'Si se parece a tu favorita'], ['Quiénes la hacen', 'En qué situación suena', 'Para qué se usa'], 'El contexto permite entenderla.')],
 [4, MC('La misma escena de una calle vacía suena con notas lentas y graves. ¿Qué es más probable que interprete el público?', ['Que algo inquietante puede pasar', 'Que empieza una fiesta', 'Que es un aviso de ofertas'], 'Que algo inquietante puede pasar', 'La música orienta la lectura.')],
 [4, TF('Decir «no me gusta» y decir «eso no vale» expresan exactamente la misma idea sobre una música.', 'Falso', 'La primera habla del gusto propio.')]]

# ================= MISIÓN 2 · RITMO =================
L2 = {}
L2['1'] = {'temas': [
 T('El pulso', reco('Encontrar el pulso', '🦶', ['Escuchar', '👂', 'dejar pasar unos segundos de la música', 'una sensación de latido'], ['Marcar', '🦶', 'golpear suave con el pie de manera pareja', 'golpes a la misma distancia'], ['Comprobar', '🔁', 'seguir marcando cuando cambia la melodía', 'el pulso se mantiene'], ['Nombrar', '⏱️', 'decir si va rápido o lento', 'el tempo']),
   eleg('Elegí la respuesta que corresponde.', [('En una marcha, el público aplaude parejo mientras la melodía hace notas rápidas. ¿Qué marcan las palmas?', ['El pulso', 'La letra', 'El timbre'], 'Es el latido que no cambia.'), ('Una canción pasa a marcarse con golpes más juntos entre sí. ¿Qué cambió?', ['El tempo: ahora va más rápido', 'El color de los instrumentos', 'La cantidad de cantantes'], 'Pensá en la velocidad.')]),
   ('Pulso', 'Latido parejo que se percibe en una música y que se puede marcar con el pie o con las palmas.'),
   'El pulso es la base sobre la que se acomoda todo lo demás. La melodía puede correr o quedarse quieta, pero el latido sigue igual. A la velocidad de ese latido se la llama tempo y se puede medir en pulsos por minuto.',
   ['Es regular.', 'El tempo es su velocidad.', 'No es lo mismo que el ritmo de la letra.']),
 T('El acento', tabla('Dónde cae el golpe fuerte', ['Se cuenta', 'Compás'], [['FUERTE - suave', 'De dos tiempos'], ['FUERTE - suave - suave', 'De tres tiempos'], ['FUERTE - suave - medio - suave', 'De cuatro tiempos']], 'El golpe fuerte marca dónde vuelve a empezar la cuenta.'),
   clas('¿En cuántos tiempos se agrupa cada cuenta? La mayúscula es el acento.', ['De dos', 'De tres'], [['UN dos, UN dos', 0], ['UN dos tres, UN dos tres', 1], ['PUM pa, PUM pa', 0], ['PUM pa pa, PUM pa pa', 1]]),
   ('Acento', 'Pulso que se toca o se siente con más fuerza que los demás y que sirve para agruparlos.'),
   'Si todos los golpes fueran iguales sería difícil saber dónde estamos. Al reforzar uno cada cierta cantidad, el oído arma grupos. Por eso una marcha se siente distinta de un vals aunque las dos vayan a la misma velocidad.',
   ['El acento agrupa los pulsos.', 'Dos tiempos: como caminar.', 'Tres tiempos: como un vals.']),
 T('El compás', m('ritmo', compas='3'), m('ritmo_x'),
   ('Compás', 'Grupo de pulsos de igual cantidad que se repite y que se separa de otro con una línea de barra.'),
   'El compás ordena la música en casilleros del mismo tamaño. El número de arriba indica cuántos pulsos entran en cada uno. Las figuras dicen cuánto dura cada sonido y tienen que completar justo ese espacio, sin que sobre ni falte.',
   ['3/4: entran tres negras.', 'Negra: un pulso; blanca: dos.', 'Dos corcheas ocupan un pulso.'])],
 'recuerda': [
  R('Pulso', 'Es el latido parejo de la música, que se puede marcar con el cuerpo.', 'El pie que golpea.'),
  R('Tempo', 'Es la velocidad del pulso, desde muy lento hasta muy rápido.', 'Noventa pulsos por minuto.'),
  R('Acento', 'Es el pulso destacado que permite agrupar los demás y ubicar dónde empieza la cuenta.', 'UN dos tres.'),
  R('Compás', 'Es un grupo de pulsos de igual tamaño que se repite a lo largo de la obra.', 'Tres negras en 3/4.')]}

L2['2'] = {'temas': [
 T('Ostinato: lo que no para', m('ostinato'), m('ostinato_x'),
   ('Ostinato', 'Patrón corto de sonidos que se repite una y otra vez mientras otras partes pueden ir cambiando.'),
   'Un ostinato funciona como un piso firme. Quien lo toca no inventa en cada vuelta: sostiene. Se puede leer en una grilla donde cada columna es un momento y cada casillero pintado es un golpe, así varias personas saben cuándo entrar.',
   ['Es corto y se repite.', 'En la grilla se lee de izquierda a derecha.', 'Permite que otros improvisen encima.']),
 T('Claves rítmicas', reco('La clave de son 3-2 en 16 casilleros', '🥢', ['Contar', '🔢', 'repartir la vuelta en dieciséis partes iguales', 'dos mitades de ocho'], ['Primera mitad', '3️⃣', 'golpear en los casilleros 1, 4 y 7', 'tres golpes'], ['Segunda mitad', '2️⃣', 'golpear en los casilleros 11 y 13', 'dos golpes'], ['Repetir', '🔁', 'volver al 1 sin frenar la cuenta', 'una guía para el grupo']),
   bcomp('Completá sobre la clave de son 3-2.', 'La primera mitad tiene [[tres|dos|cinco]] golpes y la segunda tiene [[dos|tres|cuatro]].', 'La vuelta entera se reparte en [[dieciséis|doce|diez]] partes iguales.'),
   ('Clave rítmica', 'Patrón breve y repetido que sirve de referencia para que todos los integrantes de un grupo se ubiquen.'),
   'En varias músicas del Caribe la clave se toca con dos palitos y el resto se acomoda a ella. Los golpes no están repartidos parejo, y justamente esa distribución le da su carácter. El nombre 3-2 cuenta cuántos golpes hay en cada mitad.',
   ['Guía a todo el grupo.', 'Sus golpes no van parejos.', '3-2: tres y después dos.']),
 T('Sumar capas', m('varias_voces', modo='canon'), unir('Uní cada manera de combinar partes con lo que pasa.', [('Todos hacen lo mismo a la vez', 'unísono'), ('La misma parte entra en momentos distintos', 'canon'), ('Cada grupo repite un patrón distinto y simultáneo', 'superposición de ostinatos')]),
   ('Canon', 'Forma de tocar o cantar en la que todas las voces hacen la misma parte pero empiezan en momentos diferentes.'),
   'Con pocos patrones se puede armar algo rico. Si un grupo entra, después otro y al final un tercero, el oído reconoce cómo crece la textura. La dificultad está en no contagiarse del vecino: cada uno cuenta desde su propio comienzo.',
   ['Unísono: todos juntos.', 'Canon: misma parte, entradas distintas.', 'Cada grupo sostiene su cuenta.'])],
 'recuerda': [
  R('Ostinato', 'Es un patrón corto que se repite sin parar y sostiene a las demás partes.', 'Palmas en cada vuelta.'),
  R('Grilla rítmica', 'Es una tabla de casilleros donde lo pintado indica cuándo golpear.', 'Ocho columnas.'),
  R('Clave', 'Es un patrón guía que ubica a todo el grupo mientras tocan.', 'La clave 3-2.'),
  R('Canon', 'Es la misma parte hecha por varios grupos que comienzan en momentos distintos.', 'Entradas escalonadas.')]}

L2['3'] = {'temas': [
 T('El cuerpo como instrumento', m('ostinato', m='capas'),
   orden('Van a armar una percusión corporal entre tres grupos. Ordená el ensayo.', ['Marcar juntos el pulso', 'Aprender cada patrón por separado', 'Sumar los grupos de a uno', 'Tocar todos y cerrar a la señal']),
   ('Percusión corporal', 'Manera de producir sonidos rítmicos golpeando o frotando distintas partes del propio cuerpo, sin necesidad de usar ningún otro instrumento.'),
   'Palmas, muslos, pecho, chasquidos y pies dan sonidos distintos, así que sirven para separar partes. No hace falta golpear fuerte: importa la precisión. Antes de sumar capas, el grupo marca el pulso y acuerda una señal para terminar.',
   ['Cada zona suena distinto.', 'Golpes suaves y precisos.', 'Primero el pulso, después las capas.']),
 T('Objetos que suenan', m('sonido_param'), m('sonido_param_x'),
   ('Objeto sonoro', 'Cosa de uso común que se hace sonar a propósito para producir un timbre dentro de una pieza.'),
   'Una lata, un balde o un manojo de llaves no fueron hechos para la música, pero tienen timbres propios. Conviene probar cada objeto de varias maneras, golpear, raspar o sacudir, y elegir los que se distinguen bien entre sí.',
   ['Probar golpear, raspar y sacudir.', 'Elegir timbres que contrasten.', 'Cuidar los oídos y evitar objetos filosos.']),
 T('Familias de percusión', tabla('Cómo se produce el sonido', ['Manera', 'Ejemplo casero'], [['Golpear', 'Un balde dado vuelta'], ['Sacudir', 'Un frasco cerrado con arroz'], ['Raspar', 'Una botella con estrías y un palito'], ['Entrechocar', 'Dos cucharas de madera']], 'La manera de tocar cambia el sonido aunque el objeto sea el mismo.'),
   clas('¿Cómo se hace sonar cada objeto?', ['Sacudiendo', 'Raspando', 'Golpeando'], [['Un tubo cerrado con lentejas', 0], ['Un rallador frotado con una cuchara', 1], ['Una olla vieja con un palo', 2], ['Un manojo de llaves que se agita', 0], ['Un cartón corrugado y un lápiz', 1], ['Un balde dado vuelta con la mano', 2]]),
   ('Instrumento de percusión', 'Cualquier fuente sonora que se hace sonar al golpearla, sacudirla, rasparla o entrechocar sus partes para marcar o acompañar un ritmo.'),
   'En muchos lugares se construyen instrumentos con lo que hay a mano: semillas, cañas, maderas o metales. Al armar un conjunto casero conviene tener un sonido grave para el pulso, uno medio para el acento y uno agudo para los detalles.',
   ['Grave: sostiene.', 'Agudo: adorna.', 'Se prueban antes de elegir.'])],
 'recuerda': [
  R('Percusión corporal', 'Es hacer ritmos usando palmas, muslos, pies y otras partes del cuerpo.', 'Dos palmas y un chasquido.'),
  R('Objeto sonoro', 'Es una cosa cotidiana que se usa a propósito por el sonido que produce.', 'Una lata.'),
  R('Maneras de tocar', 'La percusión suena al golpear, sacudir, raspar o entrechocar.', 'Entrechocar dos cucharas.'),
  R('Contraste', 'Es elegir sonidos bien diferentes entre sí para que cada parte del grupo se reconozca.', 'Un balde grave y unas llaves agudas.')]}

L2['4'] = {'temas': [
 T('Figuras tradicionales', m('ritmo', compas='4'), m('ritmo_x'),
   ('Figura rítmica', 'Signo que indica cuánto dura un sonido en relación con el pulso de la música.'),
   'La escritura tradicional usa figuras para que cualquier persona pueda repetir un ritmo sin haberlo escuchado. Cada figura vale la mitad de la anterior: redonda, blanca, negra y corchea. Los silencios también se escriben y ocupan su tiempo.',
   ['Redonda: cuatro; blanca: dos.', 'Negra: uno; corchea: medio.', 'El silencio también se cuenta.']),
 T('Grafías propias', m('mapa_escucha'),
   unir('Uní cada signo inventado con lo que conviene que indique.', [('Un círculo grande', 'un golpe fuerte'), ('Un puntito', 'un golpe suave'), ('Una línea ondulada', 'un objeto que se sacude'), ('Un casillero vacío', 'un silencio')]),
   ('Grafía propia', 'Sistema de signos inventado para anotar sonidos, acompañado de una leyenda que aclara su significado.'),
   'Para algunos sonidos las figuras no alcanzan: un raspado o una hoja arrugada piden otros signos. Inventar una grafía es válido si es coherente. La prueba es entregársela a otra persona: si toca algo parecido a lo pensado, funciona.',
   ['Un signo, un sonido.', 'Siempre con leyenda.', 'Se prueba con otra persona.']),
 T('Del sonido al papel', tabla('Dos maneras de anotar', ['Sirve cuando', 'Escritura'], [['Querés precisar cuánto dura cada golpe', 'Figuras tradicionales'], ['El sonido es raro o sin altura clara', 'Grafía propia con leyenda'], ['Toca alguien que no leyó música', 'Grilla de casilleros']], 'Se elige la que mejor entiende quien va a tocar.'),
   bcomp('Completá sobre la escritura de ritmos.', 'Una negra dura un pulso y una blanca dura [[dos|uno|cuatro]].', 'Los signos inventados necesitan una [[leyenda|tapa|firma]].', 'El momento en que no se toca es un [[silencio|acento|tempo]].'),
   ('Partitura', 'Anotación ordenada de una pieza que permite volver a tocarla de manera parecida en otro momento.'),
   'Escribir un ritmo sirve para no olvidarlo y para compartirlo. No existe una sola manera correcta: la tradicional es muy precisa en las duraciones y las propias describen mejor ciertos timbres. Incluso pueden combinarse en la misma hoja.',
   ['Elegir según quién va a leer.', 'Se pueden combinar.', 'Se revisa tocando.'])],
 'recuerda': [
  R('Negra', 'Es la figura que ocupa un pulso en los compases más usados.', 'Un paso.'),
  R('Corcheas', 'Son figuras cortas: dos de ellas reparten un solo pulso en dos partes iguales.', 'Rápido, rápido.'),
  R('Silencio', 'Es una duración sin sonido que igual se cuenta y se escribe.', 'Esperar un pulso.'),
  R('Leyenda', 'Es la clave que explica los signos de una grafía inventada.', 'Círculo igual a palma.')]}

A2 = {}
A2['1'] = [
  SA('[[dictado:1,1,0.5,0.5,1]] Escuchá el compás de cuatro tiempos y armalo con las figuras, en orden.', ['negra negra corchea corchea negra'], 'Las dos corcheas entran en un pulso.'),
  Q('tap_text', '[[error]] Carla explica el pulso a un compañero. Tocá la frase equivocada.', {'segmentos': ['El pulso es un latido parejo.', 'Se puede marcar con el pie.', 'Cambia cada vez que la melodía hace una nota larga.', 'Su velocidad se llama tempo.'], 'modo': 'lineas'}, {'tocar': [2]}, 'La melodía cambia; el pulso se mantiene.', 'error'),
  CLA('En un acto se escuchan cuatro cuentas distintas. Clasificá cada una según cuántos pulsos agrupa.', ['De dos', 'De tres'], [('UN dos en la marcha', 0), ('UN dos tres en un vals', 1), ('IZ der al caminar', 0), ('PUM chin chin repetido', 1)], 'El acento marca dónde reinicia.'),
  FB('En un compás de 3/4 ya hay una blanca; para completarlo falta una figura llamada ___.', [['negra', 'una negra']], 'Blanca más negra suman tres pulsos.', 'aplicar')]
A2['2'] = [
  ORD('[[etapas]] Tu grupo quiere sostener un ostinato mientras otro canta. Ordenen la preparación.', ['Acordar el pulso', 'Aprender el patrón corto', 'Repetirlo sin cambiarlo', 'Sumar el canto encima'], 'El piso se arma antes de sumar.', 'aplicar'),
  MEM('Uní cada forma de combinar partes con un ejemplo del patio.', [('Ostinato', 'palmas iguales toda la canción'), ('Unísono', 'todos cantan lo mismo a la vez'), ('Canon', 'un grupo empieza más tarde'), ('Clave', 'dos palitos guían al resto')], 'Cada forma organiza distinto.'),
  MC('En una clave de son 3-2 dividida en dieciséis, ¿cuántos golpes suenan en total en cada vuelta?', ['Cinco', 'Ocho', 'Dieciséis'], 'Cinco', 'Tres en una mitad y dos en la otra.', 'analizar'),
  MS('Durante el canon, el segundo grupo termina imitando al primero y se pierde. ¿Qué puede ayudar?', ['Contar desde su propia entrada', 'Ensayar solo antes de juntarse', 'Tocar más fuerte que todos', 'Cambiar el patrón en cada vuelta'], ['Contar desde su propia entrada', 'Ensayar solo antes de juntarse'], 'Cada grupo sostiene su cuenta.', 'analizar')]
A2['3'] = [
  MS('[[chequeo]] Antes de usar objetos como instrumentos, ¿cuáles son señales de que uno no conviene?', ['Tiene un borde filoso', 'Es de vidrio que puede romperse', 'Suena distinto de los demás', 'Entra bien en la mano'], ['Tiene un borde filoso', 'Es de vidrio que puede romperse'], 'La seguridad va primero.', 'analizar'),
  UNI('[[causas]] Uní cada acción sobre un objeto con el sonido que produce.', [('Sacudir un frasco con arroz', 'un susurro de semillas'), ('Raspar una botella estriada', 'un sonido entrecortado'), ('Golpear un balde', 'un golpe grave'), ('Entrechocar cucharas', 'un chasquido agudo')], 'La acción decide el sonido.', 'aplicar'),
  MC('Tu conjunto tiene tres latas casi iguales y no se distingue quién toca qué. ¿Qué cambio conviene?', ['Sumar fuentes con timbres que contrasten', 'Tocar todos más fuerte', 'Sacar el pulso'], 'Sumar fuentes con timbres que contrasten', 'El contraste separa las partes.', 'analizar'),
  KWIA('Van a tocar percusión corporal con un grupo que nunca ensayó. Explicá por dónde empezarían y por qué.', 'Debe decir que primero se marca un pulso común, que cada patrón se aprende por separado y que los grupos se suman de a uno, porque así cada cual sostiene su parte.', 'Primero el pulso y cada patrón por separado.')]
A2['4'] = [
  SA('[[dictado:2,0.5,0.5,1]] Escuchá este compás y escribilo con figuras, en el orden en que suena.', ['blanca corchea corchea negra'], 'La blanca ocupa dos pulsos.'),
  Q('table_fill', '[[comparativa]] Completá con la cantidad de pulsos, en número, que dura cada figura.', {'columnas': ['Figura', 'Pulsos'], 'filas': [['Redonda', ''], ['Blanca', ''], ['Negra', '']]}, {'celdas': {'1|Pulsos': ['4'], '2|Pulsos': ['2'], '3|Pulsos': ['1']}}, 'Cada una vale la mitad de la anterior.', 'aplicar'),
  MC('Querés anotar el ruido de una hoja que se arruga, que no tiene una altura clara. ¿Qué escritura conviene?', ['Una grafía propia con leyenda', 'Solo el nombre de la canción', 'Una redonda sin explicación'], 'Una grafía propia con leyenda', 'La leyenda explica el signo.', 'analizar'),
  Q('tokens', 'Armá la regla para que otra persona pueda tocar tu grafía inventada.', {'fichas': mez(['Cada signo', 'representa', 'un solo sonido', 'y se explica', 'en la leyenda'])}, {'soluciones': [['Cada signo', 'representa', 'un solo sonido', 'y se explica', 'en la leyenda']]}, 'Coherencia y leyenda.', 'aplicar')]
A2['5'] = [
  SA('[[dictado:0.5,0.5,0.5,0.5,2]] Escuchá el cierre de la pieza y armalo con las figuras, en orden.', ['corchea corchea corchea corchea blanca'], 'Cuatro corcheas ocupan dos pulsos.'),
  ORD('[[etapas]] Ordená cómo crear una pieza de percusión para presentar.', ['Elegir los sonidos', 'Armar patrones cortos', 'Anotarlos en una hoja', 'Ensayar y ajustar'], 'De los sonidos a la partitura.', 'aplicar'),
  MEM('Uní cada situación con el concepto de ritmo que muestra.', [('Aplausos parejos', 'pulso'), ('El golpe fuerte cada tres', 'acento'), ('Un patrón que no para', 'ostinato'), ('Esperar sin tocar', 'silencio')], 'Cada escena muestra una idea.'),
  CLA('[[balanza]] ¿Conviene que una pieza escolar tenga seis patrones distintos a la vez? Pesá cada argumento.', ['A favor', 'En contra'], [('Hay mucha variedad de sonidos', 0), ('Participa más gente con partes propias', 0), ('Cuesta escuchar el pulso', 1), ('Se necesita mucho más ensayo', 1)], 'Más capas exigen más control.')]

EX2 = [
 [1, MC('Mientras suena una canción lenta, marcás golpes iguales con el pie. ¿Qué estás siguiendo?', ['El pulso', 'La letra', 'El timbre'], 'El pulso', 'Es el latido parejo.')],
 [1, ORD('Ordená las figuras de la que dura más a la que dura menos, como para armar una lámina.', ['Redonda', 'Blanca', 'Negra', 'Corchea'], 'Cada una vale la mitad.')],
 [1, SA('En un compás de 4/4 hay dos negras; falta una sola figura para completarlo. ¿Cuál es?', ['blanca', 'una blanca', 'la blanca'], 'Dos más dos son cuatro.')],
 [2, MC('Un grupo repite siempre las mismas cuatro palmadas mientras una compañera improvisa. ¿Qué sostiene el grupo?', ['Un ostinato', 'Un silencio', 'Un timbre'], 'Un ostinato', 'El patrón se repite.')],
 [2, MC('Tres grupos tocan el mismo patrón, pero cada uno empieza una vuelta después. ¿Cómo se llama?', ['Canon', 'Unísono', 'Solo'], 'Canon', 'Misma parte, distintas entradas.')],
 [2, TF('En la clave de son 3-2 los cinco golpes están separados siempre por la misma distancia.', 'Falso', 'No se reparten parejo.')],
 [3, UNI('Uní cada objeto de la cocina con la manera en que se suele hacerlo sonar.', [('Frasco con porotos', 'sacudir'), ('Rallador y cuchara', 'raspar'), ('Dos tapas', 'entrechocar'), ('Olla y palo', 'golpear')], 'Cuatro maneras de tocar.')],
 [3, MS('¿Qué acuerdos ayudan a que una percusión grupal termine junta?', ['Una señal de cierre', 'Un pulso común', 'Que cada uno decida solo', 'Aumentar la velocidad sin avisar'], ['Una señal de cierre', 'Un pulso común'], 'Se acuerda antes de tocar.')],
 [3, MC('En una pieza casera querés que el pulso se sienta bien abajo. ¿Qué fuente elegís para marcarlo?', ['Un balde grande dado vuelta', 'Dos llaves pequeñas', 'Un papel fino'], 'Un balde grande dado vuelta', 'El sonido grave sostiene.')],
 [4, MC('Anotaste un círculo para una palma y el mismo círculo para un chasquido. ¿Qué problema tiene tu grafía?', ['Un signo quiere decir dos cosas', 'Usa demasiados colores', 'Es muy corta'], 'Un signo quiere decir dos cosas', 'Cada sonido necesita su signo.')],
 [4, CLA('¿Cada anotación indica que se toca o que se espera?', ['Se toca', 'Se espera'], [('Una negra', 0), ('Un silencio de negra', 1), ('Un casillero pintado', 0), ('Un casillero vacío', 1)], 'El silencio también ocupa tiempo.')],
 [4, KW('Le diste tu partitura a un compañero y tocó algo muy distinto de lo que pensabas. Explicá qué revisarías.', [['leyenda', 'signo', 'signos'], ['duracion', 'duración', 'silencio', 'orden', 'pulso']], 'Revisar la leyenda y las duraciones.')],
 [4, TF('Una hoja puede combinar figuras tradicionales con signos propios si la leyenda lo explica.', 'Verdadero', 'Lo importante es que se entienda.')]]

# ================= CARPETA: dos preguntas (la producción la agrega tools/carpeta/arte2_producciones.py) =================
Q1 = {'1': ('Mía escucha una canción una sola vez mientras chatea y dice que «no tiene nada». ¿Qué le propondrías cambiar en su manera de escuchar y para qué?', 'Escuchar más de una vez sin hacer otra cosa y seguir una capa por vuelta, para encontrar detalles que antes pasaron de largo.'),
      '2': ('En un ensayo alguien pide «más fuerte» y la guitarrista toca notas más agudas. ¿Qué parámetro cambió y cuál le pedían?', 'Cambió la altura, pero le pedían intensidad: tocar las mismas notas con más fuerza.'),
      '3': ('Un mapa de escucha usa puntos para dos sonidos distintos y no marca las secciones. Explicá qué le pasa a quien intenta seguirlo.', 'No puede saber qué sonido indica cada punto ni dónde cambia la música, por lo que se pierde al escuchar.'),
      '4': ('En un video, una misma caminata suena primero con música alegre y después con notas graves y lentas. Compará qué se entiende en cada caso.', 'Con la música alegre parece un paseo tranquilo; con la grave parece que puede pasar algo malo, aunque la imagen no cambia.')}
Q2 = {'1': ('Elegí una canción y explicá por qué describir una capa sirve más que decir solamente «me encanta» al recomendarla.', 'La descripción da un dato que el otro puede buscar al escuchar; «me encanta» solo cuenta el gusto propio.'),
      '2': ('Dos voces cantan la misma nota con igual fuerza y aun así sabés quién es cada una. ¿Cómo lo explicás?', 'Las distingue el timbre: cada voz tiene un color propio.'),
      '3': ('Una canción va estrofa, estribillo, estrofa. Escribí su forma con letras y justificá por qué una letra se repite.', 'ABA: la estrofa vuelve, así que conserva la letra A; el estribillo es una idea distinta, B.'),
      '4': ('Alguien dice que un canto de trabajo es «pobre» porque repite mucho. Respondé teniendo en cuenta para qué se canta.', 'La repetición ayuda a coordinar el esfuerzo de todos; se entiende por su función, no por comparación con otra música.')}
Q3 = {'1': ('En una fiesta las palmas empiezan parejas y de a poco se amontonan. ¿Qué se perdió y cómo lo recuperarían?', 'Se perdió el pulso estable; se recupera marcándolo entre todos con el pie antes de volver a sumar las palmas.'),
      '2': ('Tu grupo sostiene un ostinato y en cada vuelta alguien le agrega un golpe. Explicá qué problema trae a los demás.', 'El ostinato deja de ser una referencia fija y quienes tocan encima no saben dónde ubicarse.'),
      '3': ('Van a tocar en una biblioteca con poco espacio. Elegí tres fuentes sonoras suaves y explicá por qué se distinguen.', 'Por ejemplo chasquidos, frotar las manos y un frasco con arroz: cada uno tiene un timbre distinto y no suenan demasiado fuerte.'),
      '4': ('Un compañero anota solo «pum pum chas» y mañana no recuerda cómo iba. ¿Qué le falta a su escritura?', 'Le faltan las duraciones, los silencios y el orden en pulsos; con figuras o casilleros podría repetirlo.')}
Q4 = {'1': ('¿Por qué un vals y una marcha se sienten distintos aunque vayan a la misma velocidad? Explicalo con los acentos.', 'El vals agrupa de a tres y la marcha de a dos: el golpe fuerte vuelve en lugares distintos.'),
      '2': ('Compará tocar un patrón al unísono con tocarlo en canon: ¿qué escucha el público en cada caso?', 'Al unísono escucha una sola línea reforzada; en canon escucha el mismo patrón superpuesto y desfasado.'),
      '3': ('Un balde suena igual con la mano que con un palo para alguien que no lo probó. ¿Qué experiencia harías para comparar?', 'Golpear con la misma fuerza de las dos maneras y describir altura, duración, intensidad y timbre de cada sonido.'),
      '4': ('¿Cuándo elegirías una grilla de casilleros en vez de figuras tradicionales? Da un ejemplo y justificá.', 'Cuando quien va a tocar no lee figuras: por ejemplo un curso nuevo, porque los casilleros muestran cuándo golpear.')}
def carp(q1, q2):
    def f(N, k):
        N['carpeta'] = [q1[k][0], q2[k][0], {'tipo': 'produccion'}]
        N['carpeta_nivel'] = ['aplicar', 'analizar', 'aplicar']
        N['soluciones'] = {'carpeta': [q1[k][1], q2[k][1], 'No hay una única solución. Revisá tu obra con la lista «Revisá antes de entregar».']}
    return f

SID = '2f89a21c-f6a3-4e59-a456-42200a22c287'
for num, L, A, EX, qa, qb, tit in ((1, L1, A1, EX1, Q1, Q2, 'Nivel jefe: escuchar con atención'), (2, L2, A2, EX2, Q3, Q4, 'Nivel jefe: ritmo')):
    ruta = f'contenido/arte-2/mision-{num}/mision-{num}.json'
    json.dump({'subject_id': SID, 'tema': num, 'practica': 'Actividades generales', 'examen_titulo': tit, 'niveles': {k: {} for k in '1234'}, 'act': {}, 'examen': []}, open(ruta, 'w'), ensure_ascii=False)
    def aj(M, A=A, EX=EX, qa=qa, qb=qb, tit=tit):
        M['act'] = A; M['examen'] = EX
        for k in '1234': carp(qa, qb)(M['niveles'][k], k)
    exec_prod = globals().get('PRODUCCIONES')
    def aj2(M, aj=aj, num=num):
        aj(M)
        if exec_prod: exec_prod(M, num)
    guardar(ruta, L, ajustes=aj2)
