# -*- coding: utf-8 -*-
# Inglés I (Avanzado) · Misiones 5 y 6: lección interactiva (escrita en sesión), 4 actividades por nivel, generales y examen.
# La carpeta NO se toca.
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from ing1_3_4 import *

def AG(*pasos): return m('agenda_en', pasos=[dict((k, v) for k, v in zip(('dia', 'hora', 'icono', 'plan', 'f', 't'), p) if v is not None) for p in pasos])
def MED(*pasos): return m('medidor_en', pasos=[dict(zip(('nivel', 'icono', 'f', 't'), p)) for p in pasos])

# =====================================================================================================
# MISIÓN 5 · TECHNOLOGY IN MY LIFE
# =====================================================================================================
L5 = {}
L5['1'] = {'temas': [
 T('Aparatos y partes',
   PAL(('🔋', 'battery', 'batería', '<b>Battery</b> es la batería: guarda la energía.'),
       ('🔌', 'charger', 'cargador', '<b>Charger</b> es el cargador.'),
       ('🎧', 'headphones', 'auriculares', '<b>Headphones</b> son los auriculares.'),
       ('🖥️', 'screen', 'pantalla', '<b>Screen</b> es la pantalla.'),
       ('⌨️', 'keyboard', 'teclado', '<b>Keyboard</b> es el teclado.'),
       ('🖱️', 'mouse', 'ratón', '<b>Mouse</b> es el ratón de la computadora.')),
   unir('Uní cada palabra con su significado.', [['charger', 'cargador'], ['screen', 'pantalla'], ['keyboard', 'teclado']], [['battery', 'batería'], ['headphones', 'auriculares'], ['mouse', 'ratón']]),
   ('Aparato', 'Un aparato es un objeto que funciona con energía y que usás para hacer una tarea, como comunicarte, escuchar música, escribir o sacar fotos.'),
   'Casi todos los aparatos tienen partes con nombre propio. Si conocés esas palabras en inglés podés pedir algo que necesitás, explicar qué se rompió o entender las indicaciones que aparecen en un equipo nuevo.',
   ['Energía: battery y charger.', 'Para ver y escribir: screen y keyboard.', 'Headphones va en plural.']),
 T('Acciones con apps',
   CH('Un juego nuevo', ('Ruby', 'I want to play this game.', False, '<b>Game</b> es juego. Ruby quiere usar uno nuevo.'),
      ('Oscar', 'First, download the app.', True, '<b>Download</b>: descargar, traer el archivo a tu aparato.'),
      ('Oscar', 'Then install it.', True, '<b>Install</b>: instalar, dejarla lista para usar.'),
      ('Oscar', 'Now log in with your password.', True, '<b>Log in</b>: iniciar sesión. <b>Password</b> es contraseña.'),
      ('Ruby', 'Can I share my score?', False, '<b>Share</b>: compartir. <b>Score</b> es el puntaje.')),
   eleg('Elegí el verbo que corresponde.', [
     ('Querés traer una app a tu teléfono.', ['download', 'share', 'log in'], 'Es descargar.'),
     ('La app ya se descargó. Ahora hay que dejarla lista.', ['install', 'share', 'download'], 'Es instalar.'),
     ('Escribís tu usuario y tu contraseña para entrar.', ['log in', 'install', 'share'], 'Es iniciar sesión.'),
     ('Querés que tu prima vea tu dibujo.', ['share', 'install', 'log in'], 'Es compartir.')]),
   ('App', 'Una app es un programa que se instala en un teléfono, una tablet o una computadora y que sirve para una actividad determinada.'),
   'Las acciones con apps siguen casi siempre un orden: primero se descarga, después se instala y recién entonces se entra. Como app empieza con sonido de vocal, delante lleva an en lugar de a.',
   ['download → install → log in.', 'share es compartir.', 'Se dice an app.']),
 T('Para qué se usan',
   FR(([['I', S_], ['use', V_], ['a tablet', R_]], '', 'Empezamos con <b>quién</b>, el verbo <b>use</b> y el aparato.'),
      ([['I', S_], ['use', V_], ['a tablet', R_], ['to', A_, 'para']], '', 'Para explicar <b>para qué</b> sumamos <b>to</b>.'),
      ([['I', S_], ['use', V_], ['a tablet', R_], ['to', A_], ['draw', V_, 'verbo base']], 'I use a tablet to draw.', 'Después de <b>to</b>, el verbo en forma base: uso una tablet para dibujar.'),
      ([['She', S_], ['uses', V_], ['a mouse', R_], ['to', A_], ['click', V_]], 'She uses a mouse to click.', 'Con she, el primer verbo suma <b>s</b>; el de después de to, no.')),
   ordena('Ordená las palabras para decir para qué se usa algo.', ['We', 'use', 'a', 'printer', 'to', 'print.'], ['He', 'uses', 'an', 'app', 'to', 'cook.'], ['They', 'use', 'a', 'camera', 'to', 'film.'], ['I', 'use', 'headphones', 'to', 'relax.']),
   ('Expresar el uso', 'Para expresar el uso de un aparato se nombra quién lo usa, el objeto y después la palabra to seguida de la acción que permite hacer.'),
   'Es una estructura corta que sirve para casi cualquier cosa de la casa o de la escuela. La palabra to, en este caso, equivale a para, y por eso la acción que la sigue no cambia según la persona.',
   ['I use + objeto + to + verbo base.', 'He, she, it: uses.', 'El verbo después de to no lleva s.'])],
 'recuerda': [
  R('Aparatos', 'Las partes de un aparato tienen nombres propios que conviene aprender juntos.', 'screen and keyboard'),
  R('Acciones', 'Con una app, primero se descarga, después se instala y luego se entra.', 'download and install'),
  R('To', 'La palabra to seguida de un verbo base explica para qué se usa algo.', 'to draw'),
  R('An app', 'Delante de la palabra app va an porque empieza con sonido vocal.', 'an app')]}

L5['2'] = {'temas': [
 T('Comparativos cortos',
   m('comparar_en'),
   clas('¿Cómo se arma el comparativo de cada adjetivo?', ['-er', 'more'], [['small', 0], ['popular', 1], ['slow', 0], ['useful', 1], ['light', 0], ['modern', 1], ['old', 0], ['difficult', 1]]),
   ('Comparativo', 'Un comparativo es la forma que toma un adjetivo cuando ponés dos cosas frente a frente para decir cuál tiene más de esa cualidad.'),
   'Con los adjetivos cortos la marca va pegada al final de la palabra y después aparece than, que quiere decir que. Algunos cambian un poco la escritura, como los que terminan en y, que la cambian por ier.',
   ['Corto: adjetivo + er + than.', 'big → bigger; heavy → heavier.', 'Nunca more junto con er.']),
 T('Comparativos largos',
   TRA('Miramos adjetivos de distinto largo.', ['This game is fun. (modern)', 'This game is more modern than that one.', 'Con un adjetivo <b>largo</b> no se pega nada: va <b>more</b> adelante.'], ['This app is useful.', 'This app is more useful than the old one.', 'Lo mismo con <b>useful</b>: more useful than.'], ['This mouse is cheap.', 'This mouse is cheaper than mine.', 'En cambio <b>cheap</b> es corto: suma <b>er</b>.']),
   eleg('Elegí la comparación bien escrita.', [
     ('Ese juego es más popular que este.', ['That game is more popular than this one.', 'That game is popularer than this one.', 'That game is more popular that this one.'], 'Popular es largo.'),
     ('Mi mochila es más pesada que la tuya.', ['My bag is heavier than yours.', 'My bag is more heavier than yours.', 'My bag is heavyer than yours.'], 'Termina en y.'),
     ('La pantalla nueva es más grande.', ['The new screen is bigger than the old one.', 'The new screen is biger than the old one.', 'The new screen is more big than the old one.'], 'Big duplica la g.'),
     ('Esta clase es más difícil.', ['This class is more difficult than that one.', 'This class is difficulter than that one.', 'This class is most difficult than that one.'], 'Es un adjetivo largo.')]),
   ('Adjetivo largo', 'En inglés se considera largo el adjetivo que suele tener dos partes sonoras o más, como useful, modern o difficult, y que se compara con more.'),
   'Pegarle una terminación a una palabra larga la volvería difícil de pronunciar, y por eso se suma una palabra aparte. Los de dos sílabas que terminan en y, como heavy, son una excepción y usan la terminación.',
   ['Largo: more + adjetivo + than.', 'El adjetivo no cambia.', 'than va después de la comparación.']),
 T('Superlativos e irregulares',
   FR(([['This', S_], ['is', V_], ['the', A_]], '', 'Para destacar <b>uno entre todos</b> aparece <b>the</b>.'),
      ([['This', S_], ['is', V_], ['the', A_], ['lightest', R_, 'corto: -est'], ['laptop', R_]], 'This is the lightest laptop.', 'Adjetivo corto: termina en <b>-est</b>.'),
      ([['This', S_], ['is', V_], ['the', A_], ['most useful', R_, 'largo: most'], ['app', R_]], 'This is the most useful app.', 'Adjetivo largo: <b>the most</b>.'),
      ([['good', R_], ['better', R_], ['the best', R_]], 'good, better, the best', '<b>Good</b> es irregular. <b>Bad</b> también: bad, worse, the worst.')),
   RESP(([('Amy', 'Which of the five games do you like most?')], 'Querés decir que uno es el mejor de todos.', ['This one. It is the best game.', 'This one. It is the goodest game.', 'This one. It is better game.'], 'Good es irregular.'),
        ([('Jack', 'Is your internet bad today?')], 'Querés decir que hoy está peor que ayer.', ['Yes, it is worse than yesterday.', 'Yes, it is badder than yesterday.', 'Yes, it is the worst than yesterday.'], 'Comparás dos días.'),
        ([('Leah', 'Why did you choose that phone?')], 'Es el más barato de la tienda.', ['It is the cheapest in the shop.', 'It is cheaper in the shop.', 'It is the most cheap in the shop.'], 'Es uno entre todos.'),
        ([('Max', 'What about that app?')], 'Es la más popular de tu clase.', ['It is the most popular app in my class.', 'It is the popularest app in my class.', 'It is more popular app in my class.'], 'Popular es largo.')),
   ('Superlativo', 'El superlativo es la forma que señala que una cosa tiene una cualidad en mayor grado que todas las demás de un mismo grupo.'),
   'Por eso casi siempre va con the delante y muchas veces se aclara de qué grupo se habla. Los dos adjetivos irregulares más usados no siguen ninguna de las dos reglas, así que hay que recordarlos enteros.',
   ['Corto: the + adjetivo + est.', 'Largo: the most + adjetivo.', 'good, better, best; bad, worse, worst.'])],
 'recuerda': [
  R('Cortos', 'Los adjetivos cortos forman el comparativo agregando er al final de la palabra.', 'slower than'),
  R('Largos', 'Los adjetivos largos se comparan con more delante y than después.', 'more modern than'),
  R('Superlativo', 'El superlativo usa the para destacar una cosa entre todas las del grupo.', 'the lightest'),
  R('Irregulares', 'Los adjetivos good y bad cambian toda la palabra al compararse.', 'better, worse')]}

L5['3'] = {'temas': [
 T('Ventajas',
   PAL(('💬', 'stay in touch', 'mantenerse en contacto', '<b>Stay in touch</b>: seguir en contacto.'),
       ('🖼️', 'share photos', 'compartir fotos', '<b>Share photos</b> es compartir fotos.'),
       ('📰', 'get news', 'enterarse de noticias', '<b>Get news</b>: enterarte de lo que pasa.'),
       ('⏳', 'waste time', 'perder tiempo', 'Ahora los problemas. <b>Waste time</b>: perder tiempo.'),
       ('🤥', 'fake news', 'noticias falsas', '<b>Fake news</b> son noticias falsas.'),
       ('🔓', 'lose privacy', 'perder privacidad', '<b>Lose privacy</b>: perder privacidad.')),
   clas('¿Es una ventaja o una desventaja de las redes?', ['Ventaja', 'Desventaja'], [['stay in touch', 0], ['waste time', 1], ['share photos', 0], ['fake news', 1], ['get news', 0], ['lose privacy', 1], ['find friends', 0], ['sleep badly', 1]]),
   ('Red social', 'Una red social es un servicio de internet donde las personas publican fotos o mensajes, siguen a otras y conversan entre ellas desde cualquier lugar.'),
   'Como casi todo, tiene un lado bueno y un lado malo, y los dos pueden aparecer en la misma aplicación. Para opinar bien conviene tener palabras para nombrar cada uno y no quedarse solamente con una mitad.',
   ['Ventaja: advantage.', 'Desventaja: disadvantage.', 'Una misma app puede tener las dos.']),
 T('Presentar cada lado',
   CH('Debate corto', ('Grace', 'What do you think about social media?', False, 'La pregunta pide una opinión sobre las redes.'),
      ('Max', 'One advantage is that you can find old friends.', True, '<b>One advantage is…</b> presenta algo bueno.'),
      ('Grace', 'And the bad side?', False, 'Grace quiere el otro lado.'),
      ('Max', 'One disadvantage is that it can waste your time.', True, '<b>One disadvantage is…</b> presenta algo malo.')),
   unir('Uní cada expresión con lo que anuncia.', [['One advantage is', 'algo bueno'], ['One disadvantage is', 'algo malo'], ['On the other hand', 'el otro lado']], [['I think', 'mi opinión'], ['stay in touch', 'seguir en contacto'], ['fake news', 'noticias falsas']]),
   ('Ventaja y desventaja', 'Una ventaja es un aspecto que ayuda o beneficia, y una desventaja es un aspecto que perjudica o complica a quien usa algo.'),
   'Anunciar qué viene antes de decirlo ayuda a quien escucha o lee, porque ya sabe si va a oír algo a favor o en contra. Después de estas expresiones podés sumar that y una oración completa.',
   ['One advantage is that...', 'One disadvantage is that...', 'Después va una oración con sujeto y verbo.']),
 T('Conectar los dos lados',
   TRA('Tenemos dos ideas sueltas y opuestas.', ['Chats are quick. They can distract you.', 'Chats are quick. On the other hand, they can distract you.', '<b>On the other hand</b> avisa que ahora viene la otra cara.'], ['I get news. Some of it is false.', 'I get news. On the other hand, some of it is false.', 'Va al comienzo de la segunda oración y lleva una coma.']),
   eleg('Elegí lo que completa el texto.', [
     ('Videos help me learn. ___, I can watch them for hours.', ['On the other hand', 'One advantage', 'For friends'], 'Cambia de lado.'),
     ('___ of online maps is that you do not get lost.', ['One advantage', 'One disadvantage', 'On the other hand'], 'No perderse es bueno.'),
     ('___ of big screens is that they use a lot of battery.', ['One disadvantage', 'One advantage', 'Stay in touch'], 'Gastar mucho es malo.'),
     ('Games are fun. On the other hand, ___.', ['they can take a lot of time', 'they are very fun', 'I love them so much'], 'Falta el lado contrario.')]),
   ('Conector de contraste', 'Un conector de contraste es una palabra o expresión que une dos ideas distintas y avisa que la segunda va en otra dirección que la primera.'),
   'Cuando un texto muestra los dos lados, la persona que lee entiende que pensaste el tema antes de opinar. Sin el conector, las dos oraciones parecen una lista y no se nota que una se opone a la otra.',
   ['On the other hand + coma.', 'Va entre una idea y la contraria.', 'Una opinión equilibrada muestra los dos lados.'])],
 'recuerda': [
  R('Ventajas', 'Las redes permiten seguir en contacto, compartir fotos y enterarse de noticias.', 'stay in touch'),
  R('Desventajas', 'Las redes también pueden hacer perder tiempo o privacidad a una persona.', 'waste time'),
  R('Presentar', 'Las expresiones one advantage y one disadvantage anuncian lo que viene después.', 'One advantage is'),
  R('Contraste', 'La expresión on the other hand avisa que empieza la idea contraria.', 'On the other hand')]}

L5['4'] = {'temas': [
 T('Las tres partes del texto',
   m('lectura_en', texto=['My view on tablets', "In my opinion, tablets are very useful at school. They can save many <g>pages</g>. For example, my sister keeps <s>20</s> books on hers. In conclusion, a tablet is a great <g>tool</g> when you use it well.", 'una opinión sobre las tablets', [['How many books does the sister keep?', '20']]], glosario={'pages': 'hojas', 'tool': 'herramienta'}),
   ordena('Ordená las partes de un texto de opinión.', ['Introducción:', 'Desarrollo:', 'Cierre:'], ['In my opinion,', 'for example,', 'in conclusion.'], ['Opinión,', 'razón,', 'ejemplo,', 'conclusión.'], ['Primero', 'opino,', 'después', 'explico.']),
   ('Texto de opinión', 'Un texto de opinión es un escrito donde decís qué pensás sobre un tema y lo defendés con razones y ejemplos antes de cerrar la idea.'),
   'Tener un orden fijo te ayuda a no mezclar todo. Primero se presenta lo que pensás, después se explica por qué y se muestra un caso, y al final se resume la postura con otras palabras para que quede clara.',
   ['Introducción: tu opinión.', 'Desarrollo: razones y ejemplos.', 'Cierre: conclusión.']),
 T('Opinar y dar la razón',
   FR(([['In my opinion,', R_, 'en mi opinión']], '', 'Empezamos avisando que es <b>tu</b> punto de vista.'),
      ([['In my opinion,', R_], ['e-books', S_], ['are', V_], ['practical', R_]], '', 'Después va la idea.'),
      ([['In my opinion,', R_], ['e-books', S_], ['are', V_], ['practical', R_], ['because', A_, 'porque']], '', 'Con <b>because</b> abrimos la razón.'),
      ([['e-books', S_], ['are', V_], ['practical', R_], ['because', A_], ['they', S_], ['are', V_], ['small', R_]], 'E-books are practical because they are small.', 'La razón es otra oración completa: son prácticos porque son chicos.')),
   RESP(([('Ruby', 'What do you think about online classes?')], 'Opinás que son útiles porque podés repetir los videos.', ['I think that they are useful because I can repeat the videos.', 'I think useful because can repeat.', 'Because I think they useful.'], 'Falta un sujeto en las incorrectas.'),
        ([('Oscar', 'Do you like video games?')], 'Opinás que sí y das un motivo.', ['In my opinion, they are fun because I play with friends.', 'In my opinion fun because friends.', 'I am opinion they are fun.'], 'Opinión + because + oración.'),
        ([('Leah', 'Are smartphones good for kids?')], 'Decís que depende del uso.', ['I think that they are good when kids use them well.', 'I think that good kids use.', 'I am think they good.'], 'I think that + oración.'),
        ([('Amy', 'Why do you prefer paper books?')], 'Porque descansás la vista.', ['Because my eyes can rest.', 'Because rest my eyes can.', 'For that eyes rest.'], 'Sujeto antes del verbo.')),
   ('Razón', 'Una razón es el motivo que explica por qué pensás algo y que ayuda a que otra persona entienda y tome en serio tu opinión.'),
   'Una opinión sola se puede aceptar o rechazar sin pensar. En cambio, cuando agregás el motivo, quien lee puede evaluarlo. Para empezar podés elegir entre dos fórmulas muy parecidas, según cómo te suene mejor.',
   ['In my opinion, + oración.', 'I think that + oración.', 'because + sujeto + verbo.']),
 T('Ejemplo y cierre',
   CH('Revisar un borrador', ('Grace', 'Your reason is good. Can you add an example?', False, 'Falta un caso que muestre la razón.'),
      ('Jack', 'For example, I use a map app to find streets.', True, '<b>For example</b> introduce un caso concreto.'),
      ('Grace', 'Great. Now close your text.', False, 'Falta la última parte.'),
      ('Jack', 'In conclusion, technology helps me every day.', True, '<b>In conclusion</b> cierra y resume la opinión.')),
   clas('¿A qué parte del texto pertenece?', ['Ejemplo', 'Cierre'], [['For example, I film my dog.', 0], ['In conclusion, I like it.', 1], ['For example, I read news.', 0], ['In conclusion, it helps.', 1], ['For example, we chat.', 0], ['In conclusion, use it well.', 1], ['For example, I count steps.', 0], ['In conclusion, it is great.', 1]]),
   ('Ejemplo', 'Un ejemplo es un caso concreto, algo que pasa de verdad o podría pasar, que sirve para mostrar que la razón que diste tiene sentido.'),
   'Las razones suelen ser generales, y el ejemplo las baja a tierra. Después viene el cierre, que no agrega ideas nuevas: vuelve a tu opinión y la dice de otra manera para que el lector la recuerde.',
   ['For example, + oración.', 'In conclusion, + oración.', 'El cierre no suma temas nuevos.'])],
 'recuerda': [
  R('Partes', 'Un texto de opinión tiene introducción, desarrollo y un cierre al final.', 'in three parts'),
  R('Because', 'La palabra because une una opinión con la razón que la explica.', 'because it helps'),
  R('Ejemplo', 'La expresión for example presenta un caso concreto que apoya la razón.', 'For example, I read.'),
  R('Cierre', 'La expresión in conclusion anuncia que el texto está por terminar.', 'In conclusion, yes.')]}

# =====================================================================================================
# MISIÓN 6 · THE FUTURE
# =====================================================================================================
L6 = {}
L6['1'] = {'temas': [
 T('Am, is, are + -ing',
   FR(([['Grace', S_]], '', 'Queremos contar un plan de Grace. Empezamos por la persona.'),
      ([['Grace', S_], ['is', A_, 'am / is / are']], '', 'Sigue el verbo <b>to be</b>: con ella, <b>is</b>.'),
      ([['Grace', S_], ['is', A_], ['seeing', V_, 'verbo + ing'], ['the dentist', R_]], 'Grace is seeing the dentist.', 'Después, el verbo con <b>-ing</b>.'),
      ([['Grace', S_], ['is', A_], ['seeing', V_], ['the dentist', R_], ['on Tuesday', R_, 'cuándo']], 'Grace is seeing the dentist on Tuesday.', 'La expresión de tiempo muestra que es un plan <b>futuro</b>.')),
   eleg('Elegí la forma que completa el plan.', [
     ('Max and I ___ painting the fence on Saturday.', ['are', 'is', 'am'], 'Son dos personas.'),
     ('I ___ sleeping at my cousin\'s tonight.', ['am', 'is', 'are'], 'Con I va...'),
     ('Leah ___ singing in the show next week.', ['is', 'are', 'am'], 'Leah es ella.'),
     ('They are ___ lunch with us tomorrow.', ['having', 'have', 'has'], 'Falta la terminación.')]),
   ('Presente continuo para planes', 'El presente continuo es una forma verbal que además de contar lo que pasa ahora sirve para hablar de planes que ya están organizados.'),
   'Se arma igual en los dos casos, así que lo que cambia el sentido es el resto de la oración. Si aparece un momento futuro, quien escucha entiende que todavía no pasó pero que ya está arreglado.',
   ['I am + verbo con ing.', 'He, she, it: is.', 'We, you, they: are.']),
 T('Planes y momentos',
   AG((0, '17:00', '🎻', 'violin lesson', 'I am having a violin lesson on Monday.', 'La clase ya tiene <b>día y hora</b>: es un plan acordado.'),
      (2, '18:30', '🏊', 'pool', 'I am swimming on Wednesday.', 'El miércoles ya está anotada la pileta.'),
      (4, '20:00', '🍕', 'dinner with Max', 'I am having dinner with Max on Friday.', 'El viernes también: se sabe <b>con quién</b>.')),
   clas('¿La expresión habla del futuro o de este momento?', ['Futuro', 'Ahora'], [['tomorrow', 0], ['right now', 1], ['next week', 0], ['at the moment', 1], ['on Sunday', 0], ['look!', 1], ['tonight', 0], ['listen!', 1]]),
   ('Plan acordado', 'Un plan acordado es una actividad que ya quedó organizada, porque se sabe cuándo va a ser, dónde se hace o con quién vas a participar.'),
   'Por eso se parece a lo que anotarías en una agenda. Las palabras que indican cuándo son importantes: sin ellas, la misma oración podría entenderse como algo que estás haciendo mientras hablás.',
   ['tomorrow, tonight.', 'next week, next Sunday.', 'on + día; at + hora.']),
 T('Preguntar por planes',
   CH('Planes para el finde', ('Oscar', 'What are you doing on Saturday?', False, 'Para preguntar, <b>are</b> va antes de la persona.'),
      ('Amy', 'I am helping my dad in the garden.', True, 'La respuesta usa la misma forma.'),
      ('Oscar', 'Are you coming to the park later?', False, 'Pregunta de sí o no: empieza con <b>Are</b>.'),
      ('Amy', 'Yes, I am.', True, 'Respuesta corta: <b>Yes, I am.</b> Si no: <b>No, I am not.</b>')),
   RESP(([('Jack', 'Are you playing chess tonight?')], 'No jugás.', ["No, I'm not.", "No, I don't.", "No, I won't am."], 'Se repite el verbo to be.'),
        ([('Leah', 'What are you doing tomorrow?')], 'Vas a andar en bici con tu tío.', ['I am cycling with my uncle.', 'I cycling with my uncle.', 'I am cycle with my uncle.'], 'am + verbo con ing.'),
        ([('Max', 'Is your sister travelling next week?')], 'Sí.', ['Yes, she is.', 'Yes, she does.', 'Yes, she are.'], 'La pregunta empieza con Is.'),
        ([('Ruby', 'When are they arriving?')], 'Llegan el domingo.', ['They are arriving on Sunday.', 'They arriving Sunday on.', 'They are arrive on Sunday.'], 'Verbo con ing.')),
   ('Pregunta sobre planes', 'Para preguntar por los planes de alguien se pone am, is o are delante de la persona y se mantiene el verbo principal terminado en ing.'),
   'Si querés un dato, agregás al comienzo una palabra como what, where o when. Si solo querés saber sí o no, la pregunta arranca con el verbo to be y la respuesta corta lo repite.',
   ['What are you doing...?', 'Are you meeting...?', "Yes, I am. / No, I'm not."])],
 'recuerda': [
  R('Forma', 'El presente continuo une am, is o are con un verbo terminado en ing.', 'She is singing.'),
  R('Futuro', 'Con una expresión de tiempo futuro, esa forma cuenta un plan ya acordado.', 'tomorrow, next week'),
  R('Pregunta', 'En la pregunta, el verbo to be pasa delante de la persona que hace el plan.', 'Are you coming?'),
  R('Respuesta', 'La respuesta corta repite la forma de to be que usa la pregunta.', 'Yes, I am.')]}

L6['2'] = {'temas': [
 T('Going to: ya estaba decidido',
   TRA('Partimos de una idea que ya decidiste.', ['I / learn / the guitar', "I'm going to learn the guitar.", '<b>Going to</b> + verbo base: un plan que ya estaba en tu cabeza.'], ['she / buy / a plant', "She's going to buy a plant.", 'Con ella: <b>is going to</b>.'], ['they / paint / the room', "They're going to paint the room.", 'Con ellos: <b>are going to</b>.']),
   ordena('Ordená las palabras para contar un plan.', ["I'm", 'going', 'to', 'call', 'her.'], ['He', 'is', 'going', 'to', 'run.'], ['We', 'are', 'going', 'to', 'camp.'], ['Are', 'you', 'going', 'to', 'stay?']),
   ('Going to', 'La expresión going to se usa con el verbo to be para hablar de algo que alguien ya decidió hacer antes del momento en que lo cuenta.'),
   'No hace falta que haya una fecha ni que esté todo organizado: alcanza con que la decisión esté tomada. Por eso la usamos mucho para contar intenciones, como estudiar algo o cambiar una costumbre.',
   ['am / is / are + going to + verbo base.', 'Es una decisión anterior.', 'La pregunta empieza con am, is o are.']),
 T('Will: lo decidís ahora',
   CH('En la cocina', ('Mum', "Oh no, there isn't any milk.", False, 'Aparece un problema que nadie esperaba.'),
      ('Max', "I'll go to the shop.", True, 'Max lo decide <b>en ese momento</b>: <b>will</b>. En la charla: <b>I\'ll</b>.'),
      ('Mum', 'This box is very heavy.', False, 'Ahora hace falta ayuda.'),
      ('Max', "I'll carry it for you.", True, 'Un <b>ofrecimiento</b> también usa will.')),
   eleg('Elegí la respuesta que muestra la intención correcta.', [
     ('Suena el timbre y decidís atender.', ["I'll open the door.", "I'm going to opening the door.", 'I open the door yesterday.'], 'Lo decidís recién.'),
     ('Tu amigo no entiende la tarea y te ofrecés.', ["I'll explain it.", "I'll to explain it.", 'I explaining it.'], 'Después de will, verbo base.'),
     ('Hace una semana decidiste anotarte en karate.', ["I'm going to join a karate class.", "I'll joined a karate class.", 'I join a karate class last week.'], 'Ya estaba decidido.'),
     ('Ves que hace frío y decidís cerrar la ventana.', ["I'll close the window.", 'I closing the window.', "I'll closes the window."], 'Es una decisión del momento.')]),
   ('Will para decisiones', 'Will es una palabra que va antes del verbo y que sirve para contar una decisión que tomás justo en el momento de hablar.'),
   'También aparece cuando ofrecés ayuda, porque esa oferta nace de lo que acabás de ver o escuchar. Es igual para todas las personas, y el verbo que viene después se escribe sin to y sin cambios.',
   ['will + verbo base.', "Forma corta: I'll, she'll.", 'Sirve para ofrecer ayuda.']),
 T('Predicciones',
   FR(([['Careful!', R_, 'hay una prueba']], '', 'Vemos algo <b>ahora</b>: un vaso al borde de la mesa.'),
      ([['The glass', S_], ['is going to', A_], ['fall', V_]], 'The glass is going to fall.', 'Con una <b>prueba a la vista</b>: <b>going to</b>.'),
      ([['I think', R_, 'opinión']], '', 'Ahora no hay prueba: es lo que vos pensás.'),
      ([['I think', R_], ['robots', S_], ['will', A_], ['cook', V_]], 'I think robots will cook.', 'Predicción por <b>opinión</b>: <b>will</b>.')),
   clas('¿Hay una prueba a la vista o es una opinión?', ['going to', 'will'], [['Look at him! He ... slip.', 0], ['I think people ... fly.', 1], ['Careful! It ... break.', 0], ['I guess she ... win one day.', 1], ['Watch out! The pot ... fall.', 0], ['Maybe in 2050 cars ... be silent.', 1], ['Look! The baby ... cry.', 0], ['I believe you ... love it.', 1]]),
   ('Predicción', 'Una predicción es una afirmación sobre algo que todavía no pasó, hecha a partir de lo que ves en este momento o de lo que opinás.'),
   'La diferencia está en de dónde sale la idea. Si podés señalar algo que lo anuncia, se usa going to. Si nace de tu forma de pensar, se usa will, muchas veces después de I think.',
   ['Con pruebas: going to.', 'Por opinión: will.', 'I think suele acompañar a will.'])],
 'recuerda': [
  R('Going to', 'La forma going to cuenta una intención que ya estaba decidida de antes.', 'going to learn'),
  R('Will', 'La palabra will cuenta una decisión que se toma mientras se habla.', "I'll help."),
  R('Verbo base', 'Después de will y de going to el verbo va siempre en forma base.', 'will carry'),
  R('Pruebas', 'Una predicción con algo a la vista se expresa con la forma going to.', 'It is going to fall.')]}

L6['3'] = {'temas': [
 T('Might y may',
   MED((50, '🤔', 'It might snow.', 'No estás seguro: es <b>posible</b>. Usamos <b>might</b>.'),
       (50, '🤷', 'Ruby may come.', '<b>May</b> expresa la misma idea de posibilidad.'),
       (50, '🎈', 'We might win.', 'El verbo va en <b>forma base</b>, sin to.'),
       (50, '🧢', 'He might join us.', 'Y no suma <b>s</b> con he, she o it.')),
   eleg('Elegí la oración bien escrita.', [
     ('Quizás Max traiga un juego.', ['Max might bring a game.', 'Max mights bring a game.', 'Max might to bring a game.'], 'Sin s y sin to.'),
     ('Tal vez haga frío.', ['It may be cold.', 'It may to be cold.', 'It mays be cold.'], 'May + verbo base.'),
     ('Quizás nosotros salgamos temprano.', ['We might leave early.', 'We might leaving early.', 'We might left early.'], 'Verbo base.'),
     ('Tal vez ella estudie francés.', ['She may study French.', 'She may studies French.', 'She mays study French.'], 'May no cambia.')]),
   ('Posibilidad', 'Una posibilidad es algo que puede llegar a pasar o no pasar, porque todavía no hay nada que permita asegurarlo de una forma ni de otra.'),
   'Might y may son palabras que van antes del verbo y le suman esa duda. No se usan para dar órdenes ni para contar hechos seguros: solamente avisan que la persona que habla todavía no lo sabe.',
   ['might / may + verbo base.', 'Igual para todas las personas.', 'Nunca might to.']),
 T('Quizás no',
   TRA('Partimos de una posibilidad.', ['I might finish today.', 'I might not finish today.', 'Para negar, <b>not</b> va después de <b>might</b>: quizás no termine.'], ['They may agree.', 'They may not agree.', 'Con <b>may</b> pasa lo mismo.'], ['She might know.', 'She might not know.', 'No aparece <b>do</b> ni <b>does</b>.']),
   ordena('Ordená las palabras para decir que quizás algo no pase.', ['He', 'might', 'not', 'wake', 'up.'], ['We', 'may', 'not', 'need', 'it.'], ['It', 'might', 'not', 'work.'], ['I', 'may', 'not', 'go.']),
   ('Posibilidad negativa', 'La posibilidad negativa se usa para decir que quizás algo no ocurra, y se forma agregando la palabra not justo después de might o de may.'),
   'No es lo mismo que decir que seguro no va a pasar. La persona sigue dudando: puede que sí y puede que no, pero está pensando en la opción de que no. El verbo de después tampoco cambia.',
   ['might not + verbo base.', 'may not + verbo base.', 'No se usa do ni does.']),
 T('Cuánto de seguro',
   MED((100, '✅', 'I will be there.', '<b>Will</b>: estás muy seguro.'),
       (50, '🤔', 'I might be there.', '<b>Might</b>: puede ser.'),
       (0, '❌', "I won't be there.", "<b>Won't</b> (will not): seguro que no.")),
   clas('¿Cuánta seguridad muestra cada oración?', ['Seguro', 'No es seguro'], [['I will call.', 0], ['I might call.', 1], ["He won't lie.", 0], ['He may stay.', 1], ["We won't forget.", 0], ['We might forget.', 1], ['She will help.', 0], ['She may not help.', 1]]),
   ('Grado de seguridad', 'El grado de seguridad indica cuánto confía una persona en que algo va a suceder, y en inglés se muestra con la palabra que va antes del verbo.'),
   'Elegir bien la palabra evita malentendidos: si prometés algo con might, nadie puede contar con vos del todo. Pensá primero cuánto sabés y recién después elegí entre las tres opciones del medidor.',
   ['will: muy seguro.', 'might / may: posible.', "won't: seguro que no."])],
 'recuerda': [
  R('Might y may', 'Las palabras might y may muestran que algo es posible pero no seguro.', 'It might snow.'),
  R('Forma', 'Después de might o may el verbo va en forma base y sin la palabra to.', 'may come'),
  R('Negativa', 'Para negar una posibilidad se agrega not después de might o de may.', 'might not go'),
  R('Certeza', 'La palabra will expresa mucha seguridad y won\'t expresa que seguro no.', 'I will go.')]}

L6['4'] = {'temas': [
 T('Planes: decidido y agendado',
   AG((1, None, '📘', 'start French', "I'm starting French on Tuesday.", 'Ya tiene <b>fecha</b>: presente continuo.'),
      (None, None, None, None, "I'm going to read more.", 'Es una <b>decisión</b> sin día fijo: going to.'),
      (3, '19:00', '👩‍🍳', 'cooking class', "I'm having a cooking class on Thursday.", 'Otro plan ya acordado.')),
   unir('Uní cada situación con la oración.', [['Ya decidiste cuidar plantas', "I'm going to grow plants."], ['Ya tenés turno el lunes', "I'm seeing the doctor on Monday."], ['Quedaron para el viernes', "We're meeting on Friday."]], [['Decidiste ahorrar', "I'm going to save."], ['Tenés pasaje para mañana', "I'm leaving tomorrow."], ['Hay ensayo agendado hoy', "We're rehearsing tonight."]]),
   ('Plan', 'Un plan es algo que pensás hacer más adelante porque ya lo decidiste, esté o no organizado con un día, un horario y otras personas.'),
   'Cuando ya está acordado, con fecha o con gente que te espera, el presente continuo suena natural. Cuando es una decisión tuya que todavía no tiene todos los detalles, conviene usar going to.',
   ['Con fecha acordada: presente continuo.', 'Decisión sin detalles: going to.', 'Los dos hablan del futuro.']),
 T('Posibilidades y sueños',
   FR(([['I', S_], ['might', A_, 'quizás'], ['try', V_], ['theatre', R_]], 'I might try theatre.', 'Una idea que <b>todavía no es segura</b>: might.'),
      ([['One day', R_, 'algún día']], '', 'Para los sueños aparece <b>one day</b>.'),
      ([['One day', R_], ['I', S_], ['will', A_], ['write', V_], ['a book', R_]], 'One day I will write a book.', 'Un <b>sueño</b> que decís con confianza: will.'),
      ([['I think', R_], ['I', S_], ['will', A_], ['live', V_], ['by a lake', R_]], 'I think I will live by a lake.', 'Una predicción personal también usa will.')),
   RESP(([('Grace', 'Are you going to study abroad?')], 'Todavía no estás seguro.', ["I'm not sure. I might.", "I'm not sure. I mights.", 'I not sure. I might to.'], 'Mostrá duda.'),
        ([('Jack', "What's your biggest dream?")], 'Ser inventor algún día.', ['One day I will be an inventor.', 'One day I will to be an inventor.', 'One day I be will inventor.'], 'will + verbo base.'),
        ([('Amy', 'Do you have any plans for the summer?')], 'Ya decidiste aprender a tejer.', ["Yes. I'm going to learn to knit.", 'Yes. I going learn knit.', 'Yes. I will to learn knit.'], 'Es un plan decidido.'),
        ([('Leah', 'Where do you see yourself in ten years?')], 'Creés que vas a vivir en una ciudad grande.', ['I think I will live in a big city.', 'I think I living in a big city.', 'I think I will lived in a big city.'], 'Predicción personal.')),
   ('Sueño', 'Un sueño es un deseo grande para el futuro, que quizás todavía no tiene pasos concretos pero que muestra cómo te gustaría que fuera tu vida.'),
   'Hablar de los sueños junto con los planes y las dudas hace que tu texto sea sincero. Cada forma cuenta algo distinto sobre vos: lo que ya resolviste, lo que estás pensando y lo que imaginás para dentro de mucho.',
   ['Posibilidad: might.', 'Sueño: one day I will...', 'Predicción personal: I think I will...']),
 T('Un texto sobre tu futuro',
   m('lectura_en', texto=['Ruby looks ahead', "Next month I'm starting a drama course. I'm going to practise <s>twice</s> a week. I might join a <g>theatre group</g> later. One day I will act on a big <g>stage</g>.", 'los planes y sueños de una chica', [['How often is she going to practise?', 'twice a week']]], glosario={'theatre group': 'grupo de teatro', 'stage': 'escenario'}),
   ordena('Ordená las partes del texto, desde lo más seguro hasta el sueño.', ['Acordado,', 'decidido,', 'posible,', 'sueño.'], ["I'm starting,", "I'm going to,", 'I might,', 'one day.'], ['Primero el plan,', 'después la duda,', 'al final el sueño.'], ['next month,', 'later,', 'one day.']),
   ('Texto sobre el futuro', 'Un texto sobre el futuro reúne en pocas oraciones lo que ya organizaste, lo que decidiste hacer, lo que quizás hagas y lo que soñás lograr.'),
   'Ordenarlo desde lo más seguro hacia lo más lejano ayuda a leerlo. Quien lo recibe puede distinguir de inmediato qué va a pasar casi con certeza y qué es todavía una idea que podría cambiar.',
   ['Empezá por lo que tiene fecha.', 'Seguí con la decisión y la duda.', 'Cerrá con un sueño.'])],
 'recuerda': [
  R('Agendado', 'Un plan con fecha acordada puede contarse con el presente continuo en inglés.', "I'm starting soon."),
  R('Decidido', 'Una intención ya resuelta se cuenta con going to y un verbo base.', "I'm going to read."),
  R('Posible', 'Una idea que todavía no es segura se cuenta usando la palabra might.', 'I might travel.'),
  R('Sueño', 'Un sueño o una predicción personal se cuenta usando la palabra will.', 'I will fly.')]}

# ---------- ACTIVIDADES M5 ----------
A5 = {
'1': [
 SA('[[audio:I use my laptop to write stories.]] Escuchá y escribí la oración completa.', ['I use my laptop to write stories.', 'I use my laptop to write stories', 'i use my laptop to write stories'], 'To + verbo base: write.'),
 UNI('[[memorama]] Uní cada situación con la acción que hace falta.', [('La app no está en tu teléfono', 'download it'), ('Ya bajó y falta dejarla lista', 'install it'), ('Pide usuario y contraseña', 'log in'), ('Querés que otros vean tu récord', 'share it')], 'Cada paso tiene su verbo.', 'analizar'),
 FB('Completá con la palabra que va delante: My dad uses ___ app to check the bus times.', [['an']], 'Delante de app va an.'),
 MC('Nora no ve nada en su tablet y la batería está en cero. ¿Qué necesita?', ['A charger', 'A keyboard', 'A mouse'], 'A charger', 'Sin energía hace falta el cargador.', 'analizar') ],
'2': [
 LIN('[[error]] Felix comparó sus aparatos. Leé y tocá la comparación que está mal armada.', ['My new phone is faster than the old one.', 'This laptop is more heavy than that one.', 'My tablet is the most useful thing I have.', 'The old screen was worse.'], [1], 'Heavy se compara con heavier.'),
 {"t": "fill_blank", "p": "[[secuencia]] Completá las dos series: good → better → the ___ y después bad → ___ → the worst", "r": {"huecos": [["best"], ["worse"]]}, "e": "Good, better, best. Bad, worse, worst.", "n": "aplicar"},
 MC('Hay tres relojes: A cuesta 20, B cuesta 35 y C cuesta 50. ¿Qué oración es verdadera?', ['A is the cheapest.', 'B is the cheapest.', 'C is cheaper than A.'], 'A is the cheapest.', 'A es el de menor precio de los tres.', 'analizar'),
 CLA('Repartí cada adjetivo según cómo forma el comparativo.', ['Suma -er', 'Usa more'], [('quiet', 'Suma -er'), ('comfortable', 'Usa more'), ('thin', 'Suma -er'), ('powerful', 'Usa more')], 'Los largos usan more.', 'analizar') ],
'3': [
 MS('[[chequeo]] Nora escribe sobre un grupo de mensajes de su club. Marcá las dos ideas que son ventajas.', ['We can share photos of the matches.', 'I get news about training times.', 'I waste time with silly videos.', 'Some posts are fake.'], ['We can share photos of the matches.', 'I get news about training times.'], 'Compartir fotos y enterarse de horarios ayudan.', 'analizar'),
 AB('[[describir:📱 👵 📞 😄]] Contá en inglés una ventaja de que una abuela tenga un teléfono.', 'Escribí o decí una o dos oraciones.', 'Una o dos oraciones en inglés que presenten una ventaja, idealmente con One advantage is, por ejemplo que puede mantenerse en contacto con la familia.', 'Ejemplo: One advantage is that she can stay in touch.'),
 CLA('Leé cada oración y repartila.', ['Ventaja', 'Desventaja'], [('I can talk to my aunt abroad.', 'Ventaja'), ('Strangers can see my address.', 'Desventaja'), ('I learn recipes from videos.', 'Ventaja'), ('I go to bed very late.', 'Desventaja')], 'Fijate si ayuda o perjudica.', 'analizar'),
 MC('Felix escribió: «Group chats are useful. ___, they can be noisy at night.» ¿Qué falta?', ['On the other hand', 'One advantage', 'For example'], 'On the other hand', 'La segunda idea va en contra de la primera.', 'analizar') ],
'4': [
 ORD('[[etapas]] Ordená el texto de opinión de Felix, de la introducción al cierre.', ['In my opinion, e-books are practical.', 'They are practical because they weigh very little.', 'For example, I take ten stories on holiday.', 'In conclusion, I enjoy reading on a screen.'], 'Opinión, razón, ejemplo y cierre.', 'analizar'),
 AB('[[dialogo:A: What do you think about online maps?|B|A: Can you give me an example?|B]] Contestá con tu opinión.', 'Contestá con oraciones completas.', 'Respuestas en inglés: una opinión sobre los mapas en internet con una razón (I think / In my opinion y because) y un ejemplo con For example.', 'Usá because y For example.'),
 MC('Nora quiere cerrar su texto. ¿Qué oración le sirve?', ['In conclusion, my watch helps me.', 'For example, I count my steps.', 'My watch has a blue strap too.'], 'In conclusion, my watch helps me.', 'El cierre resume la opinión.'),
 FB('Completá con la palabra que presenta la razón: I like podcasts ___ I can listen while I tidy up.', [['because']], 'Because abre la razón.') ],
'5': [
 AB('[[entrevista:What do you use to study?|Which is better, a book or a tablet? Why?]] Contestá las dos preguntas.', 'Podés hablar o escribir.', 'Respuestas en inglés: qué usa para estudiar y para qué (to + verbo) y una comparación con una razón.', 'Usá to, un comparativo y because.'),
 LIN('[[error]] Leé la opinión de Felix y tocá la oración que tiene un error.', ['I use my watch to check the time.', 'It is smaller than my phone.', 'In my opinion, is very practical.', 'On the other hand, the battery is short.'], [2], 'Falta el sujeto: In my opinion, it is very practical.'),
 UNI('[[memorama]] Uní cada comienzo con el final que corresponde.', [('I use headphones to', 'listen without noise.'), ('My laptop is heavier', 'than my tablet.'), ('One disadvantage is', 'that it needs energy.'), ('In conclusion,', 'I use it with care.')], 'Cada comienzo pide un tipo de final.', 'analizar'),
 FB('Completá con el superlativo de fast: Of all the computers at school, this one is the ___.', [['fastest']], 'Es uno entre todos: fastest.') ]}

E5 = [
 [1, SA('Escribí en inglés la palabra para pantalla.', ['screen', 'the screen', 'a screen'], 'Pantalla es screen.')],
 [1, ORD('Ordená las palabras para decir para qué se usa un micrófono.', ['She', 'uses', 'a microphone', 'to', 'record', 'songs.'], 'Sujeto + uses + objeto + to + verbo base.')],
 [1, UNI('Uní cada verbo con su significado.', [('download', 'descargar'), ('install', 'instalar'), ('log in', 'iniciar sesión'), ('share', 'compartir')], 'Verbos para usar apps.')],
 [2, FB('Completá con el comparativo de thin: The new laptop is ___ than the old one.', [['thinner']], 'Thin duplica la n.')],
 [2, LIN('Tocá la comparación que está mal escrita.', ['This app is easier than that one.', 'My case is stronger than yours.', 'That game is more nicer than this one.', 'Her phone is more modern than mine.'], [2], 'No van juntos more y er: nicer than.')],
 [2, CLA('¿Comparativo o superlativo?', ['Comparativo', 'Superlativo'], [('quieter than', 'Comparativo'), ('the longest', 'Superlativo'), ('more useful than', 'Comparativo'), ('the most modern', 'Superlativo')], 'Than compara dos; the destaca uno.', 'analizar')],
 [3, MC('Leés: «Video calls help families. On the other hand, they use a lot of data.» ¿Qué hace la segunda oración?', ['Muestra una desventaja', 'Da otra ventaja', 'Cierra el texto'], 'Muestra una desventaja', 'On the other hand cambia de lado.', 'analizar')],
 [3, KW('Escribí en inglés una desventaja de usar el teléfono en la mesa.', 'Empezá con One disadvantage is.', [['one disadvantage'], ['is']], 2, 'Ejemplo: One disadvantage is that we do not talk.')],
 [3, MS('¿Cuáles de estas frases nombran un problema de las redes?', ['fake news', 'waste time', 'stay in touch', 'share photos'], ['fake news', 'waste time'], 'Las otras dos son ventajas.')],
 [4, ORD('Ordená las partes de un texto de opinión.', ['Opinión', 'Razón', 'Ejemplo', 'Conclusión'], 'Primero se opina y al final se concluye.')],
 [4, SA('Escribí las dos palabras en inglés que presentan un ejemplo.', ['for example', 'For example'], 'For example.')],
 [4, UNI('Uní cada expresión con su función.', [('I think that', 'opinar'), ('because', 'dar la razón'), ('For example', 'mostrar un caso'), ('In conclusion', 'cerrar')], 'Cada expresión ordena el texto.', 'analizar')],
 [2, TF('En «This is the most cheapest phone», el superlativo está bien armado.', 'Falso', 'Con est no va most: the cheapest.', 'error')],
]

# ---------- ACTIVIDADES M6 ----------
A6 = {
'1': [
 SA('[[audio:We are visiting a farm on Saturday.]] Escuchá y escribí la oración completa.', ['We are visiting a farm on Saturday.', 'We are visiting a farm on Saturday', 'we are visiting a farm on saturday'], 'Are + visiting: plan acordado.'),
 LIN('[[error]] Nora escribió su semana. Leé y tocá la oración que está mal armada.', ['I am seeing my uncle tonight.', 'We are playing handball on Monday.', 'My mum is work late tomorrow.', 'Are you coming on Friday?'], [2], 'Falta la terminación: My mum is working late tomorrow.'),
 FB('Completá la pregunta sobre un plan: What ___ your parents doing next weekend?', [['are']], 'Your parents son dos: are.'),
 MC('Felix ya compró las entradas: el cine es mañana. ¿Cómo lo cuenta?', ['I am going to the cinema tomorrow.', 'I go to the cinema yesterday.', 'I going to cinema tomorrow.'], 'I am going to the cinema tomorrow.', 'Es un plan organizado y con fecha.', 'analizar') ],
'2': [
 UNI('[[memorama]] Uní cada situación con la oración que corresponde.', [('Lo decidiste el mes pasado', "I'm going to take up judo."), ('Ves que a alguien se le caen los libros', "I'll help you."), ('Ves un globo a punto de explotar', "It's going to pop."), ('Es solo tu opinión', 'I think it will be fun.')], 'Fijate cuándo se decidió y si hay pruebas.', 'analizar'),
 FB('[[secuencia]] Completá las dos oraciones: She is going ___ bake a pie. / Wait, I ___ open the oven for you.', [['to'], ["will", "'ll"]], 'Going to para el plan; will para el ofrecimiento.'),
 CLA('¿Estaba decidido de antes o se decide ahora?', ['De antes', 'Ahora'], [("I'm going to repaint my bike. I have the paint.", 'De antes'), ("The doorbell! I'll get it.", 'Ahora'), ("We're going to adopt a plant. We chose it last week.", 'De antes'), ("You look cold. I'll close the door.", 'Ahora')], 'La pista está en lo que pasó antes.', 'analizar'),
 MC('El cielo está negro y se oyen truenos. ¿Qué decís?', ["It's going to rain.", 'It will to rain.', 'It rains yesterday.'], "It's going to rain.", 'Hay pruebas a la vista: going to.', 'analizar') ],
'3': [
 LIN('[[error]] Felix habló de sus dudas. Leé y tocá la oración que tiene un error.', ['I might sleep over at Nora\'s.', 'My brother might comes too.', 'We may not take the dog.', 'It might be fun.'], [1], 'Después de might no va s: might come.'),
 AB('[[dialogo:A: Are you going to the school fair?|B|A: Will your friend be there?|B]] Contestá mostrando que no estás seguro.', 'Contestá con oraciones completas.', 'Respuestas en inglés que muestren duda con might o may sobre ir a la feria y sobre si el amigo va a estar.', 'Usá might o may.'),
 MS('[[chequeo]] Marcá las dos oraciones que muestran que algo NO es seguro.', ['I might be late.', 'She may join the team.', 'I will be late.', "They won't come."], ['I might be late.', 'She may join the team.'], 'Might y may expresan duda.', 'analizar'),
 MC('Nora todavía no sabe si va a poder ir. ¿Qué contesta?', ["I might not go. I'm not sure.", "I won't go. It's decided.", "I will go. That's for certain."], "I might not go. I'm not sure.", 'Might not muestra duda.', 'analizar') ],
'4': [
 HAB('One day I will visit the moon.'),
 ORD('[[etapas]] Ordená las oraciones de Felix, desde lo más seguro hasta el sueño más lejano.', ["I'm starting a robotics course on Monday.", "I'm going to practise at home.", 'I might enter a contest.', 'One day I will build a rescue robot.'], 'Acordado, decidido, posible y sueño.', 'analizar'),
 UNI('[[memorama]] Uní cada oración con lo que expresa.', [("I'm flying to Salta on Sunday.", 'algo ya acordado'), ("I'm going to eat more fruit.", 'una decisión'), ('I might learn to sew.', 'una duda'), ('One day I will have a farm.', 'un sueño')], 'La forma muestra la seguridad.', 'analizar'),
 MC('Nora quiere contar su sueño de ser astronauta. ¿Cuál es correcta?', ['One day I will be an astronaut.', 'One day I will to be astronaut.', 'One day I be will an astronaut.'], 'One day I will be an astronaut.', 'Will + verbo base.') ],
'5': [
 AB('[[describir:📅 ✈️ 👦 🌴]] El chico tiene el pasaje para el viernes. Contá en inglés su plan.', 'Escribí o decí una oración.', 'Una oración en inglés en presente continuo o con going to que cuente que el chico viaja el viernes.', 'Ejemplo: He is travelling on Friday.'),
 AB('[[entrevista:What are you going to learn next year?|What might you do after school one day?]] Contestá las dos preguntas.', 'Podés hablar o escribir.', 'Respuestas en inglés: un plan con going to y una posibilidad con might.', 'Usá going to y might.'),
 CLA('Repartí cada oración según la seguridad que muestra.', ['Muy seguro', 'Posible'], [('I will phone you.', 'Muy seguro'), ('I may phone you.', 'Posible'), ("We won't be rude.", 'Muy seguro'), ('We might be early.', 'Posible')], "Will y won't dan certeza.", 'analizar'),
 FB("Completá para negar una posibilidad: It's very late, so Grace might ___ answer.", [['not']], 'Might not + verbo base.') ]}

E6 = [
 [1, FB('Completá con el verbo to be: I ___ meeting my cousins next week.', [['am', "'m"]], 'Con I va am.')],
 [1, ORD('Ordená la pregunta sobre un plan.', ['What', 'are', 'you', 'doing', 'on', 'Sunday?'], 'Wh + are + persona + verbo con ing.')],
 [1, SA('Escribí en inglés la expresión para la semana que viene.', ['next week'], 'Next week.')],
 [2, CLA('¿Going to o will?', ['going to', 'will'], [('un plan decidido', 'going to'), ('un ofrecimiento', 'will'), ('una predicción con pruebas', 'going to'), ('una decisión del momento', 'will')], 'Cada situación pide una forma.', 'analizar')],
 [2, MC('Tu compañero no encuentra su lápiz y decidís prestarle uno. ¿Qué decís?', ["I'll lend you mine.", "I'm going to lent you mine.", 'I lending you mine.'], "I'll lend you mine.", 'Decisión del momento: will + verbo base.', 'analizar')],
 [2, LIN('Tocá la oración que está mal escrita.', ["I'm going to cut the paper.", "She will to hold it.", "We're going to hang it up.", "It'll look nice."], [1], 'Después de will no va to.')],
 [3, SA('Escribí una palabra que complete la idea de posibilidad (no es seguro): It ___ be windy later.', ['might', 'may'], 'Might o may.')],
 [3, UNI('Uní cada oración con su significado.', [('I will swim.', 'Seguro que nado.'), ('I might swim.', 'Quizás nade.'), ('I might not swim.', 'Quizás no nade.'), ("I won't swim.", 'Seguro que no nado.')], 'Cada forma indica un grado.', 'analizar')],
 [3, ORD('Ordená las palabras.', ['They', 'might', 'not', 'like', 'it.'], 'Might not + verbo base.')],
 [4, MS('¿Cuáles de estas oraciones cuentan un plan ya decidido o acordado?', ["I'm going to tidy my desk.", "I'm seeing the coach at five.", 'I might get a hamster.', 'Maybe I will be rich.'], ["I'm going to tidy my desk.", "I'm seeing the coach at five."], 'Las otras muestran duda.', 'analizar')],
 [4, KW('Escribí en inglés un plan que ya decidiste y una cosa que quizás hagas.', 'Dos oraciones.', [['going to'], ['might', 'may']], 2, "Ejemplo: I'm going to read more. I might join a choir.")],
 [4, MC('Leah todavía no resolvió nada, solo imagina lo que le gustaría lograr de grande. ¿Qué oración escribe?', ['One day I will open a bakery.', 'I am opening a bakery tonight.', 'One day I will to open a bakery.'], 'One day I will open a bakery.', 'Un sueño se cuenta con one day y will.', 'analizar')],
 [3, TF('En «He might to arrive soon», la oración está bien escrita.', 'Falso', 'Might va seguido del verbo base, sin to.', 'error')],
]

if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
    for n, (L, A, E) in {5: (L5, A5, E5), 6: (L6, A6, E6)}.items():
        guardar('contenido/ingles-1/mision-%d/mision-%d.json' % (n, n), L, ajustes=ajustar(L, A, E))
