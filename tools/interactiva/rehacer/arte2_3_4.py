# -*- coding: utf-8 -*-
# Arte y Comunicación II (Avanzado, Año 2) · Misiones 3 y 4 (COMÚN): lección interactiva, actividades, examen y carpeta.
import sys, json, os
exec(open('tools/interactiva/rehacer/arte2_head.py', encoding='utf-8').read())
sys.path.insert(0, 'tools/carpeta'); from arte2b_producciones import PRODUCCIONES

# ================= MISIÓN 3 · VOZ Y CANTO =================
L1 = {}
L1['1'] = {'temas': [
 T('Respirar para cantar', reco('Preparar el aire', '🫁', ['Pararse', '🧍', 'apoyar los dos pies y soltar los hombros', 'un cuerpo sin tensión'], ['Inhalar', '👃', 'tomar aire sin levantar los hombros', 'las costillas que se abren'], ['Sostener', '🕯️', 'soltar el aire en una ese larga y pareja', 'una salida controlada'], ['Cantar', '🎵', 'usar ese mismo control en una nota', 'un sonido estable']),
   orden('Antes del ensayo te toca guiar la preparación. Ordená los pasos.', ['Aflojar hombros y apoyar los pies', 'Tomar aire sin subir los hombros', 'Soltarlo en una ese pareja', 'Cantar una nota cómoda']),
   ('Respiración para el canto', 'Manera de tomar y soltar el aire de forma controlada para que la voz salga estable y sin forzar.'),
   'La voz se produce cuando el aire hace vibrar las cuerdas vocales, que están en la garganta. Si el aire sale todo junto, la nota se cae antes de terminar. Por eso se practica soltarlo de a poco, sin apretar el cuello.',
   ['Hombros quietos al inhalar.', 'Salida de aire pareja.', 'Cuello sin fuerza.']),
 T('Que se entienda la letra', m('diccion'), m('diccion_x'),
   ('Articulación', 'Movimiento de labios, lengua y mandíbula que da forma a cada sonido para que las palabras se entiendan.'),
   'Cuando cantamos, las vocales llevan el sonido y las consonantes marcan dónde empieza cada sílaba. Con la boca casi cerrada todo suena parecido. Abrirla según cada vocal permite que el público reconozca la letra sin necesidad de gritar.',
   ['Las vocales sostienen la nota.', 'Las consonantes la recortan.', 'Articular no es gritar.']),
 T('Afinar', m('teclado', modo='melodia'),
   eleg('Elegí la respuesta que corresponde.', [('Tu compañero canta la nota un poco más abajo que la guitarra. ¿Qué conviene hacer?', ['Escuchar la guitarra y subir de a poco', 'Cantar mucho más fuerte', 'Tapar la guitarra'], 'Primero hay que escuchar la referencia.'), ('Antes de empezar una canción, alguien toca una sola nota. ¿Para qué sirve?', ['Para que todos partan del mismo sonido', 'Para que el público aplauda', 'Para apurar el tempo'], 'Pensá en un punto de partida común.')]),
   ('Afinación', 'Ajuste de la altura de la voz o de un instrumento para que coincida con la nota que se busca.'),
   'Afinar consiste en escuchar con atención y corregir. Primero se toma una nota de referencia, se la imagina antes de cantarla y después se compara. Si está apenas abajo o arriba, se acerca de a poco. Esta habilidad mejora con práctica, no es un don fijo.',
   ['Escuchar antes de cantar.', 'Comparar con la referencia.', 'Corregir sin forzar.'])],
 'recuerda': [
  R('Cuerdas vocales', 'Son pliegues de la garganta que vibran cuando pasa el aire y así producen la voz.', 'Vibran al decir aaa.'),
  R('Apoyo del aire', 'Es soltar el aire de manera controlada para sostener una nota sin apretar el cuello.', 'Una ese larga.'),
  R('Articulación', 'Es el trabajo de labios, lengua y mandíbula que hace entendible cada palabra cantada.', 'Abrir bien la a.'),
  R('Nota de referencia', 'Es el sonido que se escucha antes de cantar para saber desde dónde partir.', 'El la de una flauta.')]}

L1['2'] = {'temas': [
 T('Cantar todos lo mismo', tabla('Cuidar el unísono', ['Qué escuchar', 'Cómo se corrige'], [['Alguien se adelanta', 'Mirar a quien dirige'], ['Una voz sobresale', 'Bajar el volumen'], ['Cortes distintos', 'Acordar una señal'], ['Notas diferentes', 'Volver a la referencia']], 'El objetivo es que parezca una sola voz.'),
   clas('¿Qué hay que corregir en cada ensayo de coro?', ['La entrada', 'El volumen', 'La altura'], [['Dos chicos arrancan antes', 0], ['Una voz tapa a las demás', 1], ['La fila de atrás canta otra nota', 2], ['El grupo de la izquierda entra tarde', 0], ['Nadie oye al que tiene al lado', 1], ['El final suena desafinado', 2]]),
   ('Unísono', 'Forma de cantar en la que todas las personas hacen la misma melodía con las mismas notas y al mismo tiempo.'),
   'Parece lo más fácil, pero exige mucha atención. Cada persona tiene que escuchar a las demás y ajustar su voz para no sobresalir. Cuando sale bien, treinta gargantas suenan como una sola línea, más llena que cualquiera por separado.',
   ['Misma melodía y mismo momento.', 'Volumen parejo.', 'Escuchar al de al lado.']),
 T('El canon', m('varias_voces'), m('varias_voces_x'),
   ('Entrada escalonada', 'Momento propio en que cada grupo comienza la melodía, después de que otro grupo ya la empezó.'),
   'En el canon la melodía es una sola, pero se superpone consigo misma. Cada grupo tiene que aprender dónde entra y seguir su camino sin copiar al vecino. Las canciones que mejor funcionan son las que suenan bien encimadas.',
   ['Primero aprender todos la melodía.', 'Acordar en qué verso entra cada grupo.', 'No mirar la parte ajena.']),
 T('Ensayar en grupo', tabla('Un ensayo en orden', ['Momento', 'Qué se hace'], [['Comienzo', 'Calentar la voz suave'], ['Primero', 'Aprender la melodía juntos'], ['Después', 'Practicar entradas por separado'], ['Cierre', 'Cantar completo y comentar']], 'Se va de lo simple a lo combinado.'),
   orden('Tu división prepara un canon para un acto. Ordená el ensayo.', ['Calentar la voz', 'Aprender la melodía al unísono', 'Practicar cada entrada', 'Cantar el canon completo']),
   ('Ensayo', 'Encuentro de práctica en el que un grupo prepara una obra, corrige dificultades y acuerda señales comunes.'),
   'Ensayar no es repetir la canción entera muchas veces. Rinde más aislar el fragmento que falla, resolverlo despacio y volver a unirlo. También conviene grabarse: desde adentro del grupo cuesta notar quién corre o quién tapa.',
   ['Aislar lo difícil.', 'Acordar señales de entrada y corte.', 'Grabar y escuchar.'])],
 'recuerda': [
  R('Unísono', 'Es cantar entre varias personas la misma melodía, con las mismas notas y a la vez.', 'El feliz cumpleaños.'),
  R('Canon', 'Es superponer una melodía consigo misma porque cada grupo la comienza en otro momento.', 'Fray Santiago en ronda.'),
  R('Dirección', 'Es la guía de una persona que marca con las manos cuándo entrar y cuándo cortar.', 'Cerrar el puño.'),
  R('Calentamiento', 'Es una serie de ejercicios suaves que preparan la voz antes de exigirla.', 'Bostezar y tararear.')]}

L1['3'] = {'temas': [
 T('Qué hace el acompañamiento', reco('Del canto solo al canto acompañado', '🎸', ['Voz sola', '🎤', 'aprender la melodía sin nada detrás', 'una línea segura'], ['Pulso', '👏', 'sumar palmas suaves y parejas', 'un apoyo rítmico'], ['Armonía', '🎹', 'agregar acordes de guitarra o teclado', 'un fondo que sostiene'], ['Equilibrio', '⚖️', 'bajar lo que tape la voz', 'la letra clara']),
   unir('Uní cada aporte con quien lo hace en una canción acompañada.', [('Lleva la letra y la melodía', 'la voz'), ('Marca un latido parejo', 'las palmas'), ('Toca varios sonidos juntos', 'la guitarra'), ('Indica cuándo entrar', 'quien dirige')]),
   ('Acompañamiento', 'Conjunto de sonidos que sostiene a la melodía principal y le da pulso, apoyo y carácter.'),
   'Cantar con acompañamiento cambia el trabajo: la voz tiene que escuchar el fondo para no correrse, y quienes tocan tienen que dejar lugar. Una introducción corta sirve además para dar el tono y la velocidad antes de la primera palabra.',
   ['La melodía va adelante.', 'El fondo sostiene sin tapar.', 'La introducción avisa tono y velocidad.']),
 T('Con qué acompañar', m('instrumentos'), m('instrumentos_x'),
   ('Instrumento armónico', 'Instrumento capaz de hacer sonar varias notas a la vez, como la guitarra, el teclado o el acordeón.'),
   'No todos los instrumentos cumplen el mismo papel. Los que pueden sonar en acordes visten la melodía; los de percusión marcan el pulso; los que tocan una nota por vez pueden hacer una segunda línea o responder entre frases.',
   ['Guitarra y teclado: varias notas.', 'Percusión: el pulso.', 'Flauta: una línea por vez.']),
 T('El equilibrio', m('sonido_param'), m('sonido_param_x'),
   ('Balance', 'Relación de volumen entre las partes de un grupo, que permite oír con claridad lo más importante.'),
   'Muchas veces el problema no es cantar despacio sino que el fondo suena demasiado fuerte. Antes de pedirle a la voz que grite, se baja el acompañamiento. Probar desde el lugar del público ayuda a decidir cuánto necesita cada parte.',
   ['La letra tiene que entenderse.', 'Bajar el fondo antes que forzar la voz.', 'Escuchar desde lejos.'])],
 'recuerda': [
  R('Introducción', 'Es el fragmento instrumental inicial que anticipa el tono y la velocidad de la canción.', 'Cuatro rasgueos antes.'),
  R('Acorde', 'Es un grupo de notas que suenan a la vez y sirve de apoyo a la melodía.', 'Do, mi y sol.'),
  R('Balance', 'Es repartir el volumen para que la parte principal se oiga sin que nadie fuerce.', 'Guitarra más suave.'),
  R('Interludio', 'Es un pasaje instrumental entre estrofas que deja descansar a las voces del grupo.', 'Un solo de flauta.')]}

L1['4'] = {'temas': [
 T('Dos líneas a la vez', m('varias_voces'), unir('Uní cada manera de cantar con lo que se escucha.', [('Unísono', 'una sola melodía reforzada'), ('Canon', 'la misma melodía que se persigue'), ('Dos voces', 'dos líneas distintas a la vez')]),
   ('Segunda voz', 'Melodía distinta que se canta al mismo tiempo que la principal y la acompaña desde otra altura.'),
   'A diferencia del canon, acá cada grupo canta notas propias. Una manera sencilla de crear la segunda voz es seguir el dibujo de la principal un poco más arriba o más abajo. Cada parte se aprende sola antes de juntarlas.',
   ['Dos melodías simultáneas.', 'Cada grupo aprende la suya.', 'La principal no se pierde.']),
 T('Quién canta cada parte', m('registros_voz'), m('registros_voz_x'),
   ('Tesitura', 'Conjunto de notas, desde la más grave hasta la más aguda, que una voz canta con comodidad.'),
   'Repartir las partes según la zona cómoda de cada persona evita forzar la garganta. En la adolescencia la voz cambia, así que conviene volver a probar cada tanto. Si una nota duele o se quiebra, se cambia de parte.',
   ['Elegir por comodidad.', 'La voz puede cambiar.', 'Si molesta, se cambia.']),
 T('Voces que forman acordes', m('acordes'), m('acordes_x'),
   ('Armonía', 'Combinación de sonidos diferentes que suenan a la vez y que se relacionan entre sí.'),
   'Cuando tres grupos cantan notas distintas al mismo tiempo pueden armar un acorde. Un acorde mayor suele percibirse luminoso y uno menor más sombrío, aunque la impresión también depende de la velocidad, la letra y la costumbre de quien escucha.',
   ['Tres voces pueden formar una tríada.', 'Mayor y menor suenan distinto.', 'Importa afinar cada nota.'])],
 'recuerda': [
  R('Segunda voz', 'Es una línea cantada a la vez que la principal, con notas propias y distintas.', 'Un poco más aguda.'),
  R('Tesitura', 'Es el tramo de sonidos que una persona puede cantar cómodamente y sin lastimarse.', 'De grave a agudo.'),
  R('Tríada', 'Es un acorde formado por tres notas que suenan juntas y se relacionan.', 'La, do y mi.'),
  R('Armonía', 'Es el efecto que producen varios sonidos distintos cuando suenan al mismo tiempo.', 'Tres voces juntas.')]}

A1 = {}
A1['1'] = [
  MS('[[chequeo]] Antes de cantar en el acto, Milagros levanta los hombros y aprieta el cuello. ¿Qué le conviene cambiar?', ['Aflojar los hombros', 'Soltar el aire de a poco', 'Gritar para calentar', 'Contener el aire hasta el final'], ['Aflojar los hombros', 'Soltar el aire de a poco'], 'El control del aire evita forzar.'),
  ORD('[[etapas]] Ordená cómo preparar la voz antes de un ensayo de la tarde.', ['Aflojar el cuerpo', 'Respirar sin levantar hombros', 'Tararear suave', 'Cantar la canción'], 'De lo suave a lo exigente.'),
  Q('short_answer', '[[melodia:60,62,64,60]] Escuchá la frase corta y repetila en el teclado.', {}, {'acepta': ['Do Re Mi Do']}, 'Sube dos pasos y vuelve.', 'aplicar'),
  MEM('Uní cada problema de un cantante con lo que conviene practicar.', [('La nota se cae enseguida', 'soltar el aire de a poco'), ('No se entiende la letra', 'articular'), ('Canta abajo de la guitarra', 'afinar'), ('Se queda ronco al cantar', 'no forzar la voz')], 'Cada dificultad pide un trabajo distinto.')]
A1['2'] = [
  CLA('Se graba el coro de la escuela. ¿Cada comentario describe un unísono o un canon?', ['Unísono', 'Canon'], [('Todos dicen la misma sílaba juntos', 0), ('La fila dos empieza un verso después', 1), ('Se oye una sola línea llena', 0), ('La melodía se persigue a sí misma', 1)], 'La diferencia está en las entradas.'),
  UNI('[[causas]] Uní cada falla de un ensayo con su efecto más probable.', [('Nadie marca el corte', 'el final queda desparejo'), ('Un grupo canta muy fuerte', 'las demás partes se tapan'), ('No hay nota de referencia', 'cada uno arranca en otro tono'), ('Se olvida la entrada', 'el canon se desarma')], 'Cada acuerdo previene un problema.'),
  Q('tap_text', '[[error]] Bruno explica cómo armar un canon. Tocá la frase equivocada.', {'segmentos': ['Primero todos aprendemos la melodía.', 'Después acordamos cuándo entra cada grupo.', 'Cada grupo cambia las notas como quiera.', 'Ensayamos despacio las entradas.'], 'modo': 'lineas'}, {'tocar': [2]}, 'En el canon la melodía es la misma.', 'error'),
  FB('En el ensayo, la persona que marca entradas y cortes con las manos ejerce la ___ del grupo.', [['dirección', 'direccion']], 'Dirigir coordina al conjunto.')]
A1['3'] = [
  CLA('[[balanza]] Para un acto, ¿conviene sumar batería fuerte a una canción cantada muy suave? Pesá cada argumento.', ['A favor', 'En contra'], [('El pulso se siente con claridad', 0), ('Suma energía al estribillo', 0), ('La letra puede quedar tapada', 1), ('Los cantantes pueden forzar la voz', 1)], 'El acompañamiento tiene que sostener.'),
  Q('multiple_choice', '[[forma:ABA]] Escuchá el acompañamiento completo y elegí cómo se ordenan sus partes.', mez(['AB', 'ABA', 'ABACA']), {'correcta': 'ABA'}, 'La primera parte regresa al final.', 'analizar'),
  Q('table_fill', '[[comparativa]] Completá con MELODÍA o PULSO según lo que aporta cada uno en el acto.', {'columnas': ['Quién', 'Aporta'], 'filas': [['La solista que canta la letra', ''], ['El grupo que hace palmas parejas', '']]}, {'celdas': {'1|Aporta': ['melodía', 'melodia'], '2|Aporta': ['pulso']}}, 'Cada parte cumple un papel.', 'aplicar'),
  MC('Vas a cantar acompañado por un teclado y no sabés en qué nota empezar. ¿Qué pedís?', ['Una introducción corta', 'Que toquen más rápido', 'Que apaguen el teclado'], 'Una introducción corta', 'La introducción da tono y velocidad.')]
A1['4'] = [
  MS('[[chequeo]] Dos grupos quieren cantar a dos voces y se confunden. ¿Qué decisiones ayudan?', ['Aprender cada parte por separado', 'Ubicar juntos a quienes cantan lo mismo', 'Cambiar de parte en cada repaso', 'Cantar lo más fuerte posible'], ['Aprender cada parte por separado', 'Ubicar juntos a quienes cantan lo mismo'], 'Primero se afianza cada línea.'),
  MEM('Uní cada término con un ejemplo de coro.', [('Segunda voz', 'otra línea un poco más aguda'), ('Tesitura', 'las notas que me quedan cómodas'), ('Tríada', 'tres notas juntas'), ('Canon', 'entrar un verso después')], 'Cada término nombra algo distinto.'),
  Q('multiple_choice', '[[forma:AB]] El coro canta este arreglo de dos partes. Escuchalo y elegí su forma.', mez(['AB', 'ABA', 'ABACA']), {'correcta': 'AB'}, 'La primera idea no vuelve.', 'analizar'),
  MC('A Leo se le quiebra la voz en las notas altas de su parte. ¿Qué conviene?', ['Pasarlo a una parte que le quede cómoda', 'Pedirle que empuje más fuerte', 'Que deje de participar'], 'Pasarlo a una parte que le quede cómoda', 'La parte se elige según la tesitura.')]
A1['5'] = [
  ORD('[[etapas]] Ordená el trabajo para llevar una canción a dos voces a una muestra.', ['Aprender la melodía principal', 'Aprender la segunda voz aparte', 'Juntar las dos despacio', 'Probar el balance en el salón'], 'Cada etapa apoya la siguiente.'),
  CLA('En la sala de música hay varios recursos. ¿Cada uno sirve para sostener la armonía o el pulso?', ['Armonía', 'Pulso'], [('Guitarra rasgueando acordes', 0), ('Bombo parejo', 1), ('Teclado con tres notas juntas', 0), ('Palmas en cada tiempo', 1)], 'Los acordes visten; los golpes ordenan.'),
  Q('short_answer', '[[melodia:64,65,67,65]] Escuchá este pedacito de segunda voz y tocalo.', {}, {'acepta': ['Mi Fa Sol Fa']}, 'Sube dos pasos y baja uno.', 'aplicar'),
  KWIA('Una compañera dice que para que se entienda la letra hay que gritar. Respondele y proponé otra solución.', 'Debe explicar que gritar fuerza la voz, y proponer articular mejor, bajar el acompañamiento o sostener el aire.', 'La claridad viene de articular y equilibrar.')]

EX1 = [
 [1, MC('Al cantar una frase larga te quedás sin aire antes del final. ¿Qué practicás?', ['Soltar el aire de manera pareja', 'Levantar más los hombros', 'Cantar más fuerte'], 'Soltar el aire de manera pareja', 'El aire se administra.')],
 [1, TF('Para que la voz salga estable conviene apretar el cuello mientras se canta.', 'Falso', 'La tensión estorba.')],
 [1, SA('Cantaste una nota apenas más abajo que la flauta. ¿Qué habilidad vas a ajustar?', ['afinación', 'afinacion', 'la afinación', 'la afinacion'], 'Se trata de la altura.')],
 [2, MC('Toda la división canta la misma melodía y al mismo tiempo. ¿Cómo se llama?', ['Unísono', 'Canon', 'Solo'], 'Unísono', 'Una sola línea entre todos.')],
 [2, ORD('Ordená los pasos para enseñar un canon a un grado más chico.', ['Cantar la melodía todos juntos', 'Repartir los grupos', 'Practicar las entradas', 'Cantarlo completo'], 'Primero la melodía.')],
 [2, TF('En un canon, cada grupo inventa una melodía distinta a la de los demás.', 'Falso', 'La melodía es la misma.')],
 [3, UNI('Uní cada parte de una canción acompañada con su tarea.', [('Introducción', 'anticipar el tono'), ('Interludio', 'dar descanso a las voces'), ('Acordes', 'sostener la melodía'), ('Palmas', 'marcar el pulso')], 'Cada una cumple su función.')],
 [3, MC('En la prueba de sonido la guitarra tapa a la solista. ¿Qué hacés primero?', ['Bajar el volumen de la guitarra', 'Pedirle a la solista que grite', 'Sacar la canción'], 'Bajar el volumen de la guitarra', 'Se cuida la voz.')],
 [3, MS('¿Cuáles pueden tocar varias notas a la vez para acompañar?', ['Guitarra', 'Teclado', 'Silbato', 'Bombo'], ['Guitarra', 'Teclado'], 'Son instrumentos armónicos.')],
 [4, MC('Tres grupos cantan do, mi y sol al mismo tiempo. ¿Qué forman?', ['Un acorde', 'Un unísono', 'Un silencio'], 'Un acorde', 'Tres notas juntas.')],
 [4, CLA('¿Cada situación corresponde a unísono o a dos voces?', ['Unísono', 'Dos voces'], [('Un grupo sostiene notas más graves distintas', 1), ('Todos entonan las mismas notas', 0), ('Hay dos líneas que avanzan juntas', 1), ('Suena una sola melodía reforzada', 0)], 'Se cuenta cuántas líneas hay.')],
 [4, KW('Vas a repartir las partes en un coro. Explicá qué tendrías en cuenta.', [['comod', 'tesitura', 'registro'], ['forzar', 'agud', 'grave', 'voz']], 'La comodidad de cada voz.')],
 [4, TF('La tesitura de una persona puede cambiar, sobre todo durante la adolescencia.', 'Verdadero', 'Conviene volver a probar.')]]

# ================= MISIÓN 4 · MELODÍA Y ARMONÍA =================
L2 = {}
L2['1'] = {'temas': [
 T('La escala', m('teclado', modo='escala'),
   eleg('Elegí la respuesta que corresponde.', [('Tocás las teclas blancas en orden desde un do hasta el siguiente. ¿Qué armaste?', ['Una escala', 'Un silencio', 'Un compás'], 'Son notas ordenadas por altura.'), ('Al subir por una escala, cada nota suena respecto de la anterior', ['más aguda', 'más larga', 'más fuerte'], 'Pensá en la altura.')]),
   ('Escala', 'Serie de notas ordenadas por altura que sirve como reserva de sonidos para construir melodías y acordes.'),
   'Una escala funciona como una caja de colores: de ahí se eligen las notas de una canción. No hace falta usarlas todas ni en orden. La nota de partida se siente como el lugar de reposo, al que la melodía suele regresar.',
   ['Notas ordenadas.', 'Hay una nota de reposo.', 'De ella salen las melodías.']),
 T('Mayor y menor', tabla('Dos maneras de ordenar', ['Modo', 'Cómo suele percibirse'], [['Mayor, por ejemplo desde do', 'Más luminoso'], ['Menor, por ejemplo desde la', 'Más sombrío'], ['Mismas teclas blancas', 'Cambia la nota de reposo'], ['Misma canción, otro modo', 'Cambia el carácter']], 'La impresión depende también de la velocidad y la costumbre.'),
   clas('¿A qué modo se refiere cada frase?', ['Modo mayor', 'Modo menor'], [['Escala que descansa en do, con teclas blancas', 0], ['Escala que descansa en la, con teclas blancas', 1], ['Suele sentirse más luminosa', 0], ['Suele sentirse más sombría', 1]]),
   ('Modo', 'Manera particular de ordenar las distancias de una escala, que le da un carácter reconocible a la música.'),
   'Las mismas teclas pueden producir climas distintos según en cuál se descansa. Decir que mayor es alegre y menor es triste es una simplificación útil al principio, pero hay canciones rápidas en modo menor que invitan a bailar.',
   ['Cambia el reposo, cambia el clima.', 'Mayor: más luminoso.', 'No es una regla fija.']),
 T('Tonos y semitonos', reco('Recorrer la escala de do', '🪜', ['De do a mi', '🎹', 'subir do, re y mi', 'dos pasos de un tono'], ['De mi a fa', '🔸', 'pasar de mi a fa sin tecla negra', 'un semitono'], ['De fa a si', '🎹', 'subir fa, sol, la y si', 'tres pasos de un tono'], ['De si a do', '🔸', 'cerrar en el do agudo', 'el segundo semitono']),
   bcomp('Completá sobre la escala de do mayor.', 'Entre mi y fa hay un [[semitono|tono|silencio]].', 'Entre do y re hay un [[tono|semitono|compás]].', 'La escala termina otra vez en [[do|fa|la]].'),
   ('Semitono', 'Distancia más pequeña entre dos teclas vecinas de un teclado, contando tanto blancas como negras.'),
   'Un tono equivale a dos semitonos. En el teclado se ve: entre do y re hay una tecla negra en el medio, así que es un tono; entre mi y fa no hay ninguna, así que es un semitono. Ese orden de distancias es el que define cada escala.',
   ['Un tono son dos semitonos.', 'Mi-fa y si-do: semitonos.', 'El orden arma la escala mayor.'])],
 'recuerda': [
  R('Escala', 'Es una sucesión ordenada de notas que se usa como base para componer música.', 'Do, re, mi.'),
  R('Modo mayor', 'Es un orden de distancias que suele percibirse con un carácter más luminoso.', 'Desde el do.'),
  R('Modo menor', 'Es un orden de distancias que suele percibirse con un carácter más sombrío.', 'Desde el la.'),
  R('Semitono', 'Es la distancia más corta entre una tecla del piano y su vecina inmediata.', 'De mi a fa.')]}

L2['2'] = {'temas': [
 T('Qué hace una melodía', m('teclado', modo='melodia'),
   eleg('Elegí la respuesta que corresponde.', [('Una idea musical avanza de nota en nota vecina. ¿Cómo se mueve?', ['Por grados', 'Por saltos grandes', 'No se mueve'], 'Son notas una al lado de la otra.'), ('Tu frase termina en una nota que deja ganas de seguir. ¿Qué probarías para cerrarla?', ['Volver a la nota de reposo', 'Cantarla más fuerte', 'Cambiar de instrumento'], 'Pensá dónde descansa la escala.')]),
   ('Frase musical', 'Tramo de melodía con sentido propio, parecido a una oración, que suele terminar con una pequeña pausa.'),
   'Para inventar una melodía no hace falta muchas notas. Se elige una idea de tres o cuatro, se la canta y se decide hacia dónde va. Los movimientos por notas vecinas resultan fáciles de cantar; un salto llama la atención.',
   ['Ideas cortas.', 'Pasos y saltos.', 'Un final que descansa.']),
 T('Dibujar el contorno', m('mapa_escucha'), m('mapa_escucha_x'),
   ('Contorno melódico', 'Dibujo que forma una melodía según sube, baja o se mantiene a lo largo del tiempo.'),
   'Antes de pensar en nombres de notas se puede dibujar la forma que querés: una subida suave, un salto y una bajada. Después se buscan en el instrumento los sonidos que la cumplen. Es una manera práctica de empezar a componer.',
   ['Arco: sube y baja.', 'Escalera: avanza de a poco.', 'Línea recta: repite la nota.']),
 T('Repetir y variar', m('forma_musical'), m('forma_musical_x'),
   ('Motivo', 'Idea musical muy breve y reconocible que puede repetirse o transformarse para construir una melodía.'),
   'Una melodía sin repeticiones cuesta recordarla, y una que solo repite aburre. El equilibrio está en presentar un motivo, volver a él y cambiar algo: el final, la altura o el ritmo. Así quien escucha reconoce y a la vez se sorprende.',
   ['Presentar la idea.', 'Repetirla.', 'Cambiar un detalle.'])],
 'recuerda': [
  R('Frase', 'Es un tramo de la melodía que tiene sentido y se cierra con una pausa.', 'Un verso cantado.'),
  R('Grado conjunto', 'Es el movimiento de una melodía entre notas que están una al lado de otra.', 'Do, re, mi.'),
  R('Salto', 'Es el paso de una nota a otra alejada, que suele llamar la atención.', 'De do a sol.'),
  R('Motivo', 'Es una idea breve que reaparece igual o cambiada a lo largo de una obra.', 'Cuatro notas que vuelven.')]}

L2['3'] = {'temas': [
 T('Armar un acorde', m('acordes'), m('acordes_x'),
   ('Fundamental', 'Nota sobre la que se construye un acorde y que habitualmente le da su nombre.'),
   'Para formar una tríada se toma una nota, se saltea la siguiente de la escala y se agrega la que viene, dos veces. Desde do quedan do, mi y sol. La distancia entre las dos primeras decide si el acorde es mayor o menor.',
   ['Tres notas alternadas.', 'La fundamental le da nombre.', 'La tercera define mayor o menor.']),
 T('Los intervalos', m('teclado', modo='intervalo'), m('teclado_x'),
   ('Intervalo', 'Distancia de altura entre dos notas, que se cuenta incluyendo tanto la primera como la última.'),
   'De do a mi hay una tercera porque se cuentan do, re y mi. De do a sol, una quinta. De do a re es una segunda, de do a fa una cuarta y de un do al siguiente, una octava. Con terceras se arman los acordes.',
   ['Se cuentan las dos puntas.', 'Tercera: tres nombres de nota.', 'Octava: la misma nota más aguda.']),
 T('Encadenar acordes', reco('Una vuelta de tres acordes', '🔗', ['Do', '🏠', 'empezar en el acorde de reposo', 'sensación de casa'], ['Fa', '🚶', 'pasar al acorde de fa', 'una salida'], ['Sol', '⚡', 'seguir con el acorde de sol', 'tensión que pide volver'], ['Do', '🏠', 'regresar al primero', 'sensación de cierre']),
   orden('Querés una vuelta que salga de casa y regrese. Ordená los acordes en do mayor.', ['Do para empezar', 'Fa para salir', 'Sol para generar tensión', 'Do para cerrar']),
   ('Progresión', 'Sucesión de acordes en un orden determinado, que genera sensaciones de movimiento, tensión y descanso.'),
   'Los acordes no suenan aislados: cada uno prepara al siguiente. Con los construidos sobre la primera, cuarta y quinta nota de la escala se acompañan muchísimas canciones populares. Probar otro orden cambia la historia que cuentan.',
   ['Reposo, salida, tensión, regreso.', 'En do: do, fa y sol.', 'El orden importa.'])],
 'recuerda': [
  R('Tríada', 'Es un acorde de tres notas tomadas de la escala salteando una entre cada una.', 'Do, mi, sol.'),
  R('Tercera', 'Es el intervalo que abarca tres nombres de nota contando la de partida.', 'De do a mi.'),
  R('Quinta', 'Es el intervalo que abarca cinco nombres de nota contando las dos puntas.', 'De do a sol.'),
  R('Progresión', 'Es una cadena ordenada de acordes que se repite para sostener una canción.', 'Do, fa, sol, do.')]}

L2['4'] = {'temas': [
 T('Un patrón para acompañar', m('ostinato'), m('ostinato_x'),
   ('Patrón de acompañamiento', 'Figura rítmica que se repite mientras cambian los acordes y da estabilidad a la melodía.'),
   'Elegir un patrón evita que cada acorde suene de una forma distinta. Conviene empezar por uno simple, sostenerlo sin apurarse y recién después sumar golpes. En una grilla se ve en qué momento cae cada uno antes de tocarlo.',
   ['Simple y parejo.', 'No cambia con el acorde.', 'Se practica solo antes.']),
 T('En bloque o desarmado', m('acordes'), eleg('Elegí la respuesta que corresponde.', [('Tocás do, mi y sol una después de otra, en vez de juntas. ¿Cómo estás tocando el acorde?', ['Arpegiado', 'En bloque', 'En silencio'], 'Las notas van de a una.'), ('Para un estribillo con mucha fuerza, ¿qué manera suele sumar más peso?', ['Las tres notas juntas', 'Una sola nota muy bajita', 'No tocar nada'], 'Pensá en cuántas suenan a la vez.')]),
   ('Arpegio', 'Manera de tocar un acorde haciendo sonar sus notas una después de otra en lugar de juntas.'),
   'El mismo acorde acompaña distinto según cómo se toque. En bloque suena firme y marca el pulso; desarmado en arpegio resulta más fluido y suave. Se puede usar uno en las estrofas y el otro en el estribillo para diferenciarlos.',
   ['Bloque: firme.', 'Arpegio: fluido.', 'Elegir según la sección.']),
 T('El compás del acompañamiento', m('ritmo', compas='3'), m('ritmo_x'),
   ('Compás ternario', 'Agrupación de tres pulsos en la que el primero se siente más fuerte, como ocurre en un vals.'),
   'El acompañamiento tiene que respetar el compás de la melodía. En un vals suele tocarse el bajo en el primer tiempo y el acorde en los otros dos. Si el patrón agrupa de otra manera, la voz y el instrumento parecen ir por caminos separados.',
   ['Tres pulsos por compás.', 'El primero es fuerte.', 'El acorde cambia al empezar un compás.'])],
 'recuerda': [
  R('Patrón', 'Es una figura que se repite igual y sirve de sostén al acompañar.', 'Bajo y dos acordes.'),
  R('Acorde en bloque', 'Es hacer sonar todas las notas de un acorde exactamente al mismo tiempo.', 'Un rasgueo seco.'),
  R('Arpegio', 'Es tocar las notas de un acorde separadas, una detrás de la otra.', 'Do, mi, sol subiendo.'),
  R('Cambio de acorde', 'Es el momento en que se pasa a otro acorde, normalmente al iniciar un compás.', 'En el tiempo uno.')]}

A2 = {}
A2['1'] = [
  Q('table_fill', '[[comparativa]] Completá con TONO o SEMITONO la distancia entre cada par de teclas.', {'columnas': ['De', 'Distancia'], 'filas': [['mi a fa', ''], ['fa a sol', '']]}, {'celdas': {'1|Distancia': ['semitono'], '2|Distancia': ['tono']}}, 'Depende de si hay tecla negra en medio.', 'aplicar'),
  Q('short_answer', '[[melodia:60,62,64,65]] Escuchá el comienzo de una escala y tocalo en el teclado.', {}, {'acepta': ['Do Re Mi Fa']}, 'Cuatro notas vecinas.', 'aplicar'),
  MEM('Uní cada idea sobre escalas con su ejemplo.', [('Reposo en do mayor', 'la nota do'), ('Un semitono', 'de si a do'), ('Un tono', 'de do a re'), ('Reposo en la menor', 'la nota la')], 'Cada ejemplo muestra un concepto.'),
  MC('Sofía toca las teclas blancas y siempre descansa en la. ¿Qué escala está usando?', ['La menor', 'Do mayor', 'Ninguna'], 'La menor', 'El reposo define el modo.', 'analizar')]
A2['2'] = [
  Q('tap_text', '[[error]] Nahuel da consejos para inventar una melodía. Tocá el consejo que no ayuda.', {'segmentos': ['Empezá con una idea de pocas notas.', 'Repetila y cambiá el final.', 'Usá una nota distinta cada vez y nunca repitas nada.', 'Cerrá en la nota de reposo.'], 'modo': 'lineas'}, {'tocar': [2]}, 'Sin repetición cuesta recordar.', 'error'),
  UNI('[[causas]] Uní cada decisión al componer con su efecto probable.', [('Terminar en la nota de reposo', 'sensación de final'), ('Dar un salto grande', 'llama la atención'), ('Avanzar por notas vecinas', 'resulta fácil de cantar'), ('Repetir el motivo', 'ayuda a recordarlo')], 'Cada recurso produce algo.'),
  CLA('En el cuaderno de una compañera hay varias frases. ¿Cada movimiento es por grado o por salto?', ['Por grado', 'Por salto'], [('De do a re', 0), ('De do a la', 1), ('De fa a mi', 0), ('De mi a si', 1)], 'Vecinas o alejadas.'),
  FB('Una idea de cuatro notas que vuelve varias veces en una canción se llama ___.', [['motivo', 'un motivo', 'el motivo']], 'Es la semilla de la melodía.')]
A2['3'] = [
  MS('[[chequeo]] Lautaro dice que armó el acorde de do. ¿Qué notas tienen que estar?', ['Do', 'Mi', 'Sol', 'Fa'], ['Do', 'Mi', 'Sol'], 'Se salta una nota de la escala.'),
  ORD('[[etapas]] Ordená cómo construir una tríada desde una nota cualquiera de la escala.', ['Elegir la fundamental', 'Saltear una y sumar la tercera', 'Saltear otra y sumar la quinta', 'Tocar las tres juntas'], 'Siempre salteando una.'),
  Q('multiple_choice', '[[forma:ABA]] Escuchá la pieza: la vuelta de acordes cambia y después regresa. ¿Cuál es su forma?', mez(['AB', 'ABA', 'ABACA']), {'correcta': 'ABA'}, 'La primera idea vuelve.', 'analizar'),
  MC('Tu canción en do suena en tensión sobre el acorde de sol y querés cerrarla. ¿A cuál vas?', ['A do', 'A sol otra vez', 'A ninguno'], 'A do', 'El reposo está en la casa.')]
A2['4'] = [
  CLA('[[balanza]] ¿Conviene un patrón muy complicado para acompañar a alguien que recién aprende a cantar? Pesá cada argumento.', ['A favor', 'En contra'], [('Suena más variado', 0), ('Quien toca practica coordinación', 0), ('La voz puede perder el pulso', 1), ('Cuesta sostenerlo parejo', 1)], 'El apoyo tiene que ser claro.'),
  Q('short_answer', '[[dictado:1,1,1]] Escuchá el compás de vals y armalo con las figuras.', {}, {'acepta': ['negra negra negra']}, 'Tres pulsos iguales.', 'aplicar'),
  MC('En una balada querés un fondo fluido y suave para la estrofa. ¿Cómo tocás los acordes?', ['Arpegiados', 'En bloques muy fuertes', 'Sin ningún orden'], 'Arpegiados', 'Las notas sueltas suavizan.'),
  Q('tokens', 'Armá la regla sobre cuándo cambiar de acorde al acompañar.', {'fichas': mez(['El acorde', 'suele cambiar', 'al empezar', 'un nuevo', 'compás'])}, {'soluciones': [['El acorde', 'suele cambiar', 'al empezar', 'un nuevo', 'compás']]}, 'El tiempo uno organiza.', 'aplicar')]
A2['5'] = [
  Q('short_answer', '[[dictado:2,1]] Escuchá este compás de acompañamiento ternario y escribilo con figuras.', {}, {'acepta': ['blanca negra']}, 'Dos pulsos y uno.', 'aplicar'),
  MEM('Uní cada momento de una composición propia con la herramienta que usás.', [('Elegir las notas', 'escala'), ('Dar forma a la idea', 'melodía'), ('Sostenerla por debajo', 'acordes'), ('Ordenar los golpes', 'patrón rítmico')], 'Cada herramienta tiene su momento.'),
  MS('Una melodía suena desordenada sobre los acordes. ¿Qué conviene revisar?', ['Que ambas usen el mismo compás', 'Que las notas de los tiempos fuertes combinen', 'El color de la partitura', 'La marca del instrumento'], ['Que ambas usen el mismo compás', 'Que las notas de los tiempos fuertes combinen'], 'Ritmo y notas tienen que encontrarse.', 'analizar'),
  KWIA('Un amigo dice que toda canción en modo menor es triste. Respondele con un argumento.', 'Debe decir que el modo influye pero no alcanza: la velocidad, el ritmo, la letra y la costumbre también cambian lo que se percibe.', 'El carácter depende de varios factores.')]

EX2 = [
 [1, MC('Tocás todas las teclas blancas de do a do en orden. ¿Qué escala es?', ['Do mayor', 'La menor', 'Una octava de silencios'], 'Do mayor', 'Empieza y reposa en do.')],
 [1, TF('Entre mi y fa hay un semitono porque no existe tecla negra entre ellas.', 'Verdadero', 'Son teclas vecinas.')],
 [1, SA('En el teclado vas de do a re pasando por la tecla negra, dos semitonos en total. ¿Cómo se llama esa distancia?', ['tono', 'un tono', 'el tono'], 'Dos semitonos suman un tono.')],
 [2, MC('Dibujaste un arco para tu melodía. ¿Qué tienen que hacer las notas?', ['Subir y después bajar', 'Repetir una sola', 'Callarse'], 'Subir y después bajar', 'El contorno guía las notas.')],
 [2, UNI('Uní cada recurso de composición con lo que logra.', [('Repetir el motivo', 'que se recuerde'), ('Variar el final', 'que sorprenda'), ('Pausa al final', 'separar frases'), ('Nota de reposo', 'cerrar la idea')], 'Cada recurso aporta.')],
 [2, TF('Para inventar una melodía es obligatorio usar todas las notas de la escala.', 'Falso', 'Alcanza con pocas.')],
 [3, MC('¿Qué intervalo hay de do a sol contando las dos puntas?', ['Una quinta', 'Una tercera', 'Una octava'], 'Una quinta', 'Do, re, mi, fa, sol.')],
 [3, ORD('Ordená esta vuelta que sale del reposo, genera tensión y regresa.', ['Do', 'Fa', 'Sol', 'Do'], 'La tensión va antes del regreso.')],
 [3, MS('¿Cuáles de estas notas forman el acorde de fa?', ['Fa', 'La', 'Do', 'Sol'], ['Fa', 'La', 'Do'], 'Salteando una desde fa.')],
 [4, MC('Las notas del acorde suenan de a una, subiendo. ¿Cómo se llama esa manera?', ['Arpegio', 'Bloque', 'Canon'], 'Arpegio', 'Desarmado.')],
 [4, SA('En un vals, ¿cuántos pulsos tiene cada compás?', ['3', 'tres'], 'Es ternario.')],
 [4, KW('Vas a acompañar a una cantante. Explicá cómo elegirías el patrón.', [['compas', 'compás', 'pulso'], ['simple', 'parejo', 'voz', 'tapar', 'suave']], 'Respetar compás y voz.')],
 [4, TF('El patrón de acompañamiento puede cambiar entre la estrofa y el estribillo para diferenciarlos.', 'Verdadero', 'Ayuda a marcar la forma.')]]

Q1 = {'1': ('Antes de cantar un solo, Iara toma aire de golpe y se le corta la frase. ¿Qué le aconsejás practicar y cómo?', 'Soltar el aire de a poco, por ejemplo en una ese larga y pareja, sin levantar los hombros ni apretar el cuello.'),
      '2': ('Compará cómo se organiza un coro para cantar al unísono y para cantar un canon.', 'En el unísono todos entran juntos con las mismas notas; en el canon se divide en grupos que cantan la misma melodía entrando en momentos distintos.'),
      '3': ('En la muestra, la letra no se entiende por culpa de la batería. Proponé dos cambios que no obliguen a gritar.', 'Bajar el volumen de la batería y articular mejor; también se puede usar un patrón más liviano durante las estrofas.'),
      '4': ('Explicá por qué en un canto a dos voces conviene aprender cada parte por separado antes de juntarlas.', 'Porque cada grupo necesita tener segura su melodía; si no, se contagia de la otra línea al escucharla.')}
Q2 = {'1': ('Dos compañeros cantan la misma nota y uno dice que el otro desafina. ¿Cómo lo comprobarían sin discutir?', 'Con una nota de referencia de un instrumento: cada uno la escucha y compara su voz con ella.'),
      '2': ('Elegí una canción para hacer en canon con un grado chico y justificá tu elección.', 'Una corta, repetitiva y conocida, porque es fácil de memorizar y suena bien al superponerse.'),
      '3': ('¿Para qué sirve una introducción instrumental cuando canta un grupo sin experiencia?', 'Para escuchar el tono y la velocidad antes de empezar y entrar todos juntos.'),
      '4': ('Alguien quiere cantar la parte más aguda aunque se le quiebra la voz. ¿Qué le dirías y por qué?', 'Que cambie a una parte cómoda, porque forzar puede lastimar la voz y no se oye afinado.')}
Q3 = {'1': ('Tenés una melodía en do mayor y la querés con un clima más sombrío. ¿Qué probarías y qué escucharías para decidir?', 'Probar que repose en la, en modo menor, y comparar escuchando si el clima cambió; también se puede bajar la velocidad.'),
      '2': ('Tu melodía suena como una escala sin gracia. Proponé dos cambios concretos para que se recuerde.', 'Armar un motivo corto que se repita y agregar un salto o variar el final de la segunda repetición.'),
      '3': ('Explicá cómo armás el acorde de sol usando las notas de la escala de do mayor.', 'Desde sol se toma sol, se saltea la, se toma si, se saltea do y se toma re: sol, si, re.'),
      '4': ('Compará un acompañamiento en bloque con uno en arpegio para una canción de cuna. ¿Cuál elegís?', 'El arpegio, porque las notas sueltas suenan más suaves y fluidas; el bloque marca demasiado.')}
Q4 = {'1': ('¿Por qué entre do y re se habla de un tono y entre mi y fa de un semitono? Usá el teclado para explicarlo.', 'Entre do y re hay una tecla negra en el medio, son dos semitonos; entre mi y fa no hay ninguna.'),
      '2': ('Dibujaste un contorno que sube de a poco y cae de golpe. ¿Qué sensación puede producir y por qué?', 'Puede dar la idea de tensión que crece y de un final sorpresivo, por el salto hacia abajo.'),
      '3': ('Una vuelta termina en sol y el público queda esperando. ¿Qué pasa y cómo lo resolverías?', 'Sol genera tensión; se resuelve agregando el acorde de do, que es el reposo.'),
      '4': ('En un vals, tu patrón agrupa de a cuatro. ¿Qué problema aparece y cómo lo corregís?', 'El acento no coincide con la melodía; hay que agrupar de a tres con el primero más fuerte.')}
def carp(q1, q2):
    def f(N, k):
        N['carpeta'] = [q1[k][0], q2[k][0], {'tipo': 'produccion'}]
        N['carpeta_nivel'] = ['aplicar', 'analizar', 'aplicar']
        N['soluciones'] = {'carpeta': [q1[k][1], q2[k][1], 'No hay una única solución. Revisá tu obra con la lista «Revisá antes de entregar».']}
    return f

SID = '2f89a21c-f6a3-4e59-a456-42200a22c287'
for num, L, A, EX, qa, qb, tit in ((3, L1, A1, EX1, Q1, Q2, 'Nivel jefe: voz y canto'), (4, L2, A2, EX2, Q3, Q4, 'Nivel jefe: melodía y armonía')):
    ruta = f'contenido/arte-2/mision-{num}/mision-{num}.json'
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    json.dump({'subject_id': SID, 'tema': num, 'practica': 'Actividades generales', 'examen_titulo': tit, 'niveles': {k: {} for k in '1234'}, 'act': {}, 'examen': []}, open(ruta, 'w'), ensure_ascii=False)
    def aj(M, A=A, EX=EX, qa=qa, qb=qb, num=num):
        M['act'] = A; M['examen'] = EX
        for k in '1234': carp(qa, qb)(M['niveles'][k], k)
        PRODUCCIONES(M, num)
    guardar(ruta, L, ajustes=aj)
