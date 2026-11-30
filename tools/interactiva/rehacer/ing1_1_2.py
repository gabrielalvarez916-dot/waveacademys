# -*- coding: utf-8 -*-
# Inglés I (Avanzado) · Misiones 1 y 2: lección interactiva (escrita en sesión), 4 actividades por nivel, generales y examen.
# La carpeta NO se toca.
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tec1_3_4 import *

def FR(*pasos): return m('arma_oracion_en', pasos=[dict(zip(('ch', 'f', 't'), p)) for p in pasos])
def CH(titulo, *msj): return m('chat_en', titulo=titulo, msj=[{'de': d, 'en': e, 'yo': y, 't': t} for d, e, y, t in msj])
def PAL(*items): return m('palabras_en', items=[list(i) for i in items])
def TRA(mira, *casos): return m('transforma_en', mira=mira, casos=[list(c) for c in casos])
def RESP(*items): return m('chat_en_x', items=[{'msj': [{'de': d, 'en': e} for d, e in mm], 'cons': c, 'ops': o, 'ayuda': a} for mm, c, o, a in items])
S_, V_, A_, R_, W_ = 'suj', 'verb', 'aux', 'resto', 'wh'

# =====================================================================================================
# MISIÓN 1 · BACK TO ENGLISH
# =====================================================================================================
L1 = {}
L1['1'] = {'temas': [
 T('Rutinas: present simple',
   m('conjugar_en'),
   m('conjugar_en_x', modo='tercera'),
   ('Present simple', 'El present simple es el tiempo del inglés que se usa para contar hábitos, rutinas y cosas que son siempre verdad.'),
   'Con I, you, we y they el verbo queda como en el diccionario. Con he, she y it hay que agregarle una terminación, casi siempre una s. Es un detalle chico que cambia si la oración está bien escrita.',
   ['I walk, pero she walks.', 'Algunos agregan es o cambian: goes, studies, has.', 'Palabras que avisan: every day, always, usually.']),
 T('Ahora mismo: present continuous',
   FR(([['He', S_]], '', 'Queremos contar algo que <b>está pasando ahora</b>. Empezamos con quién: <b>He</b> (él).'),
      ([['He', S_], ['is', A_, 'am / is / are']], '', 'Después va el verbo <b>to be</b>: am con I, is con he, she, it, y are con you, we, they.'),
      ([['He', S_], ['is', A_], ['cooking', V_, 'verbo + -ing']], 'He is cooking.', 'Al verbo se le agrega <b>-ing</b>: cook pasa a <b>cooking</b>. Escuchalo.'),
      ([['They', S_], ['are', A_], ['dancing', V_]], 'They are dancing.', 'Algunos cambian un poco: <b>dance</b> pierde la e y queda <b>dancing</b>.')),
   eleg('Elegí la palabra que completa la oración.', [
     ('Look! My dad ___ making lunch.', ['is', 'are', 'am'], 'My dad es él.'),
     ('Shh! The babies ___ sleeping.', ['are', 'is', 'am'], 'The babies son varios.'),
     ('Right now I ___ writing an email.', ['am', 'is', 'are'], 'Mirá quién hace la acción.'),
     ('Listen! Lucy is ___ in the shower.', ['singing', 'sings', 'sing'], 'Después de is va el verbo con una terminación.')]),
   ('Present continuous', 'El present continuous cuenta una acción que está pasando en este momento, mientras hablamos, y que todavía no terminó.'),
   'Siempre lleva dos partes juntas: el verbo to be, que cambia según la persona, y el verbo principal terminado en ing. Si falta una de las dos, la oración queda incompleta.',
   ['Se arma: persona + am, is o are + verbo con ing.', 'Palabras que avisan: now, right now, look, listen.', 'Error típico: decir He cooking, sin el is.']),
 T('¿Rutina o ahora?',
   m('tiempos_en', solo=[3, 4]),
   clas('¿La oración cuenta una rutina o algo que pasa ahora?', ['Rutina', 'Pasa ahora'], [['I brush my teeth every night.', 0], ['She is brushing her hair now.', 1], ['We usually have breakfast at seven.', 0], ['Look! The baby is crying.', 1], ['My mum drives to work on Mondays.', 0], ['They are waiting for the bus right now.', 1], ['He always wears a cap.', 0], ['Listen! Someone is knocking.', 1]]),
   ('Contraste de presentes', 'El present simple cuenta lo que se repite y el present continuous cuenta lo que está en marcha justo en este momento.'),
   'Para elegir no alcanza con mirar el verbo: hay que pensar cuándo pasa. Las palabras que acompañan a la oración suelen dar la pista. A veces las dos formas aparecen juntas para comparar la costumbre con lo de hoy.',
   ['Every day, usually y on Saturdays piden present simple.', 'Now, right now y look piden present continuous.', 'Ejemplo: I usually walk, but today I am riding.'])],
 'recuerda': [
  R('Present simple', 'El present simple cuenta hábitos, rutinas y verdades que valen en general, no solamente ahora.', 'I walk to school.'),
  R('Tercera persona', 'Con he, she e it el verbo del present simple lleva una terminación, casi siempre una s.', 'She walks to school.'),
  R('Present continuous', 'El present continuous se arma con am, is o are y el verbo principal terminado en ing.', 'He is cooking.'),
  R('Pistas', 'Las palabras de tiempo ayudan a decidir si la acción es una rutina o si pasa ahora.', 'Every day o right now.')]}

L1['2'] = {'temas': [
 T('Verbos regulares: terminan en ed',
   TRA('Esta oración está en presente: es una rutina.', ['I play with my dog.', 'I played with my dog.', 'Para contar que ya terminó, a <b>play</b> le agregamos <b>-ed</b>: <b>played</b>.'], ['We dance at home.', 'We danced at home.', '<b>Dance</b> ya termina en e: solo se agrega <b>d</b>.'], ['She studies maths.', 'She studied maths.', '<b>Study</b> termina en consonante + y: cambia a <b>-ied</b>. En pasado, con she no se agrega s.']),
   eleg('Elegí el pasado bien escrito.', [
     ('Yesterday I ___ my room. (clean)', ['cleaned', 'cleand', 'cleans'], 'Es un verbo regular.'),
     ('Last night we ___ a lot. (laugh)', ['laughed', 'laughied', 'laugh'], 'Se agrega la terminación del pasado.'),
     ('On Sunday Jack ___ to help me. (try)', ['tried', 'tryed', 'tries'], 'Mirá cómo termina el verbo.'),
     ('She ___ her aunt last week. (call)', ['called', 'calls', 'calld'], 'Pasó la semana pasada.')]),
   ('Past simple', 'El past simple es el tiempo que se usa para contar acciones que empezaron y terminaron en un momento del pasado.'),
   'Muchos verbos son regulares: forman el pasado agregando ed al final. La forma es la misma para todas las personas, así que con he, she o it no hay que sumar ninguna s.',
   ['Play pasa a played y call pasa a called.', 'Si termina en e, se suma solo d: danced.', 'Palabras que avisan: yesterday, last week, last night.']),
 T('Verbos irregulares',
   m('irregulares', soloPasado=True),
   m('irregulares_x'),
   ('Verbo irregular', 'Un verbo irregular es el que no forma su pasado con la terminación ed, sino que cambia de una manera propia.'),
   'No hay una única regla, así que conviene aprenderlos de a poco y en grupos que se parecen. Algunos cambian una vocal, otros cambian casi toda la palabra y unos pocos quedan iguales.',
   ['Go pasa a went y see pasa a saw.', 'Cut y put quedan igual en pasado.', 'Error típico: inventar goed o seed.']),
 T('Negar y preguntar con did',
   CH('Charla del lunes', ('Lucy', 'I went to the beach.', False, 'Lucy cuenta algo en afirmativa: el verbo <b>went</b> está en pasado.'),
      ('Sam', "I didn't go. I stayed home.", True, "Para negar usamos <b>didn't</b> y el verbo <b>vuelve a la forma base</b>: go."),
      ('Lucy', 'Did you watch a film?', False, 'Para preguntar, <b>did</b> va adelante y el verbo sigue en forma base: watch.'),
      ('Sam', 'Yes, I did.', True, 'La respuesta corta repite <b>did</b>.'),
      ('Lucy', 'What did you watch?', False, 'Si queremos un dato, la palabra de pregunta va <b>antes</b> de did.')),
   ordena('Ordená las palabras para armar la oración.', ['Did', 'you', 'see', 'the', 'game?'], ['I', "didn't", 'eat', 'the', 'soup.'], ['Where', 'did', 'she', 'go?'], ['What', 'did', 'they', 'buy?']),
   ('Auxiliar did', 'Did es el auxiliar del past simple: ayuda a negar y a preguntar sobre cosas que pasaron, y vale para todas las personas.'),
   'Como did ya muestra que se habla del pasado, el verbo principal no lo repite y queda en forma base. Esa es la parte en la que más se equivocan quienes recién empiezan.',
   ["Negación: persona + didn't + verbo base.", 'Pregunta: did + persona + verbo base.', 'Error típico: Did you went, en lugar de Did you go.'])],
 'recuerda': [
  R('Past simple', 'El past simple cuenta acciones que ya terminaron en un momento del pasado, como ayer o la semana pasada.', 'I called him yesterday.'),
  R('Regulares', 'Los verbos regulares forman el pasado agregando la terminación ed, igual para todas las personas.', 'clean → cleaned'),
  R('Irregulares', 'Los verbos irregulares cambian de una forma propia en pasado y conviene aprenderlos de a poco.', 'see → saw'),
  R('Did', 'Para negar o preguntar en pasado se usa did y el verbo principal queda en forma base.', 'Did you see it?')]}

L1['3'] = {'temas': [
 T('Preguntas con palabra de pregunta',
   m('wh_preguntas'),
   m('wh_preguntas_x'),
   ('Wh-question', 'Una wh-question es una pregunta que empieza con una palabra como what, where o when y pide un dato concreto.'),
   'La palabra del principio dice qué dato queremos. Después viene un auxiliar, luego la persona y al final el verbo en su forma base. En una entrevista estas preguntas hacen que la otra persona cuente algo.',
   ['What pide una cosa y where pide un lugar.', 'When pide un momento y why pide un motivo.', 'Orden: pregunta + auxiliar + persona + verbo.']),
 T('Preguntas personales con to be',
   CH('Primer día en el club', ('Coach', "What's your name?", False, 'Para saber el nombre: <b>What\'s your name?</b> What\'s es lo mismo que <b>What is</b>.'),
      ('Valen', "I'm Valen.", True, 'Se contesta con <b>I\'m</b>, que significa <b>soy</b>.'),
      ('Coach', 'How old are you?', False, 'Para la edad se pregunta <b>How old are you?</b> Fijate que usa el verbo to be: <b>are</b>.'),
      ('Valen', "I'm thirteen.", True, 'En inglés la edad se dice con to be: <b>I\'m</b> + número. No se usa have.'),
      ('Coach', 'Where are you from?', False, '<b>Where are you from?</b> pregunta de dónde sos.'),
      ('Valen', "I'm from Mendoza.", True, 'Respuesta: <b>I\'m from</b> + lugar.')),
   unir('Uní cada pregunta con su respuesta.', [["What's your name?", "I'm Bruno."], ['How old are you?', "I'm fourteen."], ['Where are you from?', "I'm from Uruguay."]], [['Who is your best friend?', 'My best friend is Emma.'], ['Where is your school?', "It's near the station."], ['What is your favourite sport?', "It's basketball."]]),
   ('Preguntas con to be', 'Cuando la pregunta usa el verbo to be, am, is o are van delante de la persona y no hace falta ningún auxiliar extra.'),
   'Sirven para pedir datos personales como el nombre, la edad o el lugar de origen. La respuesta usa el mismo verbo, pero con la persona que corresponde: si preguntan con you, se contesta con I.',
   ['Are you...? se contesta con I am.', 'La edad se dice con to be: I am twelve.', 'Error típico: decir I have twelve years.']),
 T('Respuestas que cuentan algo más',
   FR(([['I', S_], ['play', V_], ['chess', R_]], 'I play chess.', 'La pregunta es <i>What do you do in your free time?</i> Esta respuesta sirve, pero es corta.'),
      ([['I', S_], ['play', V_], ['chess', R_], ['on Fridays', R_, 'cuándo']], 'I play chess on Fridays.', 'Sumamos <b>cuándo</b> lo hacés.'),
      ([['I', S_], ['play', V_], ['chess', R_], ['on Fridays', R_], ['with my uncle', R_, 'con quién']], 'I play chess on Fridays with my uncle.', 'Y <b>con quién</b>. Ahora la otra persona puede seguir la charla.'),
      ([['And', R_], ['you?', S_]], 'And you?', 'Para devolver la pregunta alcanza con <b>And you?</b> (¿Y vos?).')),
   RESP(([('Amy', 'What do you do on Saturdays?')], 'Elegí la respuesta más completa y que contesta la pregunta.', ['I swim with my cousins on Saturdays.', 'Yes, I do.', "I'm from Salta."], 'Preguntan qué hacés.'),
        ([('Noah', 'Where do you study English?')], 'Elegí la respuesta más completa y que contesta la pregunta.', ['I study it at home with my sister.', 'I study it on Mondays.', 'Yes, English.'], 'Preguntan dónde.'),
        ([('Emma', 'When do you play video games?')], 'Elegí la respuesta más completa y que contesta la pregunta.', ['I play after dinner on Fridays.', 'I play in my room.', 'I like my console.'], 'Preguntan cuándo.'),
        ([('Jack', 'Who do you walk to school with?')], 'Elegí la respuesta más completa y que contesta la pregunta.', ['I walk with my neighbour Noah.', 'I walk at eight.', 'I walk to school.'], 'Preguntan con quién.')),
   ('Respuesta completa', 'Una respuesta completa contesta lo que preguntaron con una oración entera y suma un dato que ayuda a seguir conversando.'),
   'En una charla, un sí o un nombre suelto deja a la otra persona sin tema. Alcanza con agregar cuándo, dónde o con quién, y después devolver la pregunta para escuchar también al otro.',
   ['Primero contestá exactamente lo que preguntaron.', 'Después sumá un dato: cuándo, dónde o con quién.', 'Cerrá con And you? para seguir la charla.'])],
 'recuerda': [
  R('Wh-question', 'Las preguntas con what, where, when o why piden un dato concreto y empiezan con esa palabra.', 'Where do you live?'),
  R('Orden', 'En esas preguntas va primero la palabra de pregunta, luego el auxiliar, la persona y el verbo.', 'When do you train?'),
  R('To be', 'Para el nombre, la edad y el origen las preguntas usan am, is o are delante de la persona.', 'How old are you?'),
  R('Respuesta completa', 'Una buena respuesta contesta la pregunta y agrega un dato para que la charla siga.', 'I swim on Sundays.')]}

L1['4'] = {'temas': [
 T('Verbos para estudiar inglés',
   PAL(('🎧', 'listen', 'escuchar', '<b>Listen</b> es escuchar. Tocá 🔊 y prestá atención al sonido.'),
       ('🗣️', 'repeat', 'repetir', '<b>Repeat</b> es repetir en voz alta lo que oíste.'),
       ('🎙️', 'record', 'grabar', '<b>Record</b> es grabar. Grabarte sirve para escucharte después.'),
       ('🔁', 'review', 'repasar', '<b>Review</b> es repasar lo que ya viste.'),
       ('📝', 'write down', 'anotar', '<b>Write down</b> es anotar, por ejemplo una palabra nueva.')),
   unir('Uní cada verbo con lo que significa.', [['listen', 'escuchar'], ['record', 'grabar'], ['review', 'repasar']], [['repeat', 'repetir'], ['write down', 'anotar'], ['practise', 'practicar']]),
   ('Hábito de estudio', 'Un hábito de estudio es una acción corta que repetís seguido, hasta que se vuelve parte de tu semana y ya no te cuesta empezar.'),
   'Para aprender un idioma rinde más practicar un rato muchas veces que estudiar muchas horas un solo día. Conocer estos verbos te ayuda a entender las consignas de las aplicaciones y a contar qué hacés para aprender.',
   ['Listen y repeat entrenan el oído y la pronunciación.', 'Record te deja comparar tu voz con el modelo.', 'Review evita que lo aprendido se olvide.']),
 T('Leer un consejo sin traducir todo',
   m('lectura_en', texto=['Ten minutes a day', 'You can learn a lot in <s>10 minutes</s> a day. First, choose a short <g>video</g> and listen to it <s>two</s> times. Then write down three new <g>words</g>. Finally, say them aloud before you go to <g>bed</g>.', 'cómo practicar un rato cada día', [['How many minutes a day?', '10']]], glosario={'video': 'video', 'words': 'palabras', 'bed': 'cama'}),
   eleg('Leé el consejo y elegí la respuesta.', [
     ('«Use your phone in English for one week.» ¿Qué propone?', ['Poner el teléfono en inglés una semana', 'Apagar el teléfono una semana', 'Comprar un teléfono nuevo'], 'Buscá use y week.'),
     ('«Read one comic every Sunday.» ¿Cuándo hay que leer?', ['Los domingos', 'Todos los días', 'Los lunes'], 'Scanning: buscá el día.'),
     ('«Sing your favourite song and record your voice.» ¿Qué dos acciones pide?', ['Cantar y grabarte', 'Escuchar y dibujar', 'Leer y copiar'], 'Mirá los dos verbos.'),
     ('«Study for fifteen minutes, then take a break.» ¿Qué se hace después?', ['Descansar', 'Estudiar más rápido', 'Rendir una prueba'], 'Then quiere decir después.')]),
   ('Lectura por estrategias', 'Leer por estrategias es buscar primero la idea general y después el dato que necesitás, sin detenerte en cada palabra que no conocés.'),
   'El título y la primera oración suelen decir de qué se trata. Después podés pasar la vista buscando números, días o verbos que ya sabés. El resto de las palabras muchas veces se entiende por lo que las rodea.',
   ['Primero la idea general: título y comienzo.', 'Después el dato: un número o un día.', 'Error típico: frenar en cada palabra nueva.']),
 T('Armar tu plan en inglés',
   FR(([['On Mondays', R_, 'cuándo']], '', 'Un plan empieza diciendo <b>qué día</b>. Con <b>On</b> y el día en plural queremos decir <i>todos los lunes</i>.'),
      ([['On Mondays', R_], ['I', S_], ['listen', V_]], '', 'Como es una rutina, usamos <b>present simple</b>.'),
      ([['On Mondays', R_], ['I', S_], ['listen', V_], ['to a podcast', R_, 'qué']], 'On Mondays I listen to a podcast.', 'Completamos con <b>qué</b>. Después de listen va <b>to</b>.'),
      ([['On Thursdays', R_], ['I', S_], ['review', V_], ['my notes', R_]], 'On Thursdays I review my notes.', 'Repetimos el molde con otro día y otra acción.')),
   ordena('Ordená las palabras para armar la oración del plan.', ['On', 'Tuesdays', 'I', 'watch', 'a', 'cartoon.'], ['On', 'Fridays', 'I', 'record', 'my', 'voice.'], ['On', 'Sundays', 'I', 'review', 'new', 'words.'], ['I', 'listen', 'to', 'music', 'on', 'Mondays.']),
   ('Plan de estudio', 'Un plan de estudio dice qué vas a practicar y qué día, con acciones chicas que de verdad podés cumplir durante la semana.'),
   'Escribirlo en inglés tiene doble ventaja: organiza la semana y te hace usar el present simple con frases que hablan de vos. Es mejor un plan corto que cumplís que uno enorme que dejás enseguida.',
   ['Cada oración lleva día, persona, verbo y actividad.', 'Con on y el día en plural: se repite cada semana.', 'Elegí pocas acciones y distintas entre sí.'])],
 'recuerda': [
  R('Verbos de estudio', 'Listen, repeat, record y review nombran acciones útiles para practicar un idioma por tu cuenta.', 'I record my voice.'),
  R('Idea general', 'El título y la primera oración de un texto suelen mostrar de qué se trata.', 'Mirá el título primero.'),
  R('Buscar un dato', 'Para encontrar un dato alcanza con pasar la vista buscando números, días o verbos conocidos.', 'fifteen minutes'),
  R('Plan semanal', 'Un plan semanal en inglés usa on, el día en plural y el verbo en present simple.', 'On Fridays I sing.')]}

# ---------- ACTIVIDADES M1 ----------
A1 = {
'1': [
 SA('[[audio:My uncle works in a bakery.]] Escuchá y escribí la oración.', ['My uncle works in a bakery.', 'My uncle works in a bakery', 'my uncle works in a bakery'], 'Con my uncle (he) el verbo lleva s: works.'),
 CLA('¿Present simple o present continuous?', ['Present simple', 'Present continuous'], [('We play cards on Sundays.', 'Present simple'), ('I am drawing a map now.', 'Present continuous'), ('Emma gets up early.', 'Present simple'), ('Look! They are jumping.', 'Present continuous')], 'Lo que se repite va en simple; lo de ahora, en continuous.', 'analizar'),
 FB('Completá con el verbo watch: Bruno ___ cartoons every morning.', [['watches']], 'Watch termina en ch: con he agrega es.'),
 LIN('[[error]] Leé lo que escribieron sobre Amy y tocá la oración que tiene un error de tiempo verbal.', ['Amy studies French on Mondays.', 'Right now Amy is eating an apple.', 'Amy usually walk to the club.', 'Look! Amy is waving.'], [2], 'Falta la s: Amy usually walks to the club.') ],
'2': [
 UNI('[[memorama]] Uní cada verbo con su pasado.', [('buy', 'bought'), ('swim', 'swam'), ('make', 'made'), ('have', 'had')], 'Son verbos irregulares.'),
 ORD('[[audio:Did you visit the museum?]] Escuchá y ordená la pregunta.', ['Did', 'you', 'visit', 'the museum?'], 'Did va adelante y el verbo queda en base.'),
 LIN('[[error]] Noah contó su sábado. Leé las cuatro oraciones y tocá la que tiene la negación mal armada.', ['I stayed at home on Saturday.', "I didn't played tennis.", 'I helped my mum in the garden.', "I didn't see my friends."], [1], "Después de didn't el verbo vuelve a la forma base: didn't play.", 'error'),
 SA('Amy dice: I walk to the library. Contá que lo hizo ayer: escribí la oración en pasado empezando con Yesterday.', ['Yesterday I walked to the library.', 'Yesterday I walked to the library', 'Yesterday, I walked to the library.', 'Yesterday, I walked to the library'], 'Walk es regular: walked.') ],
'3': [
 {"t": "keywords", "p": "[[entrevista:How old are you?|Where are you from?]] Contestá las dos preguntas con oraciones completas, como si fueras vos.", "o": {"ayuda": "Podés hablar o escribir."}, "r": {"grupos": [["i'm", "i am"], ["from"]], "minimo": 2}, "e": "I'm + edad. I'm from + lugar.", "n": "aplicar"},
 ORD('Ordená las palabras para preguntarle a la otra persona cuándo entrena.', ['When', 'do', 'you', 'train?'], 'Palabra de pregunta, auxiliar, persona y verbo.'),
 MC('[[audio:Where do you play football?]] Escuchá la pregunta. ¿Qué respuesta le corresponde?', ['I play in the park near my house.', 'I play on Saturdays.', 'I play with my brother.'], 'I play in the park near my house.', 'Where pregunta por un lugar.', 'analizar'),
 LIN('[[error]] Jack se presentó en el club de inglés. Tocá la línea que tiene un error.', ["Hi, I'm Jack.", 'I have thirteen years.', "I'm from Neuquén.", 'I play the drums on Fridays.'], [1], "La edad se dice con to be: I'm thirteen.") ],
'4': [
 {"t": "short_answer", "p": "[[hablar:I record my voice on Fridays.]] Escuchá la oración y decila en voz alta.", "r": {"acepta": ["I record my voice on Fridays.", "I record my voice on Fridays", "i record my voice on fridays"]}, "e": "Grabarte ayuda a escuchar cómo sonás.", "n": "aplicar"},
 MS('[[sopa]] Encontrá en la sopa de letras los verbos en inglés que significan escuchar, repetir, grabar y repasar.', ['LISTEN', 'REPEAT', 'RECORD', 'REVIEW'], ['LISTEN', 'REPEAT', 'RECORD', 'REVIEW'], 'Listen, repeat, record y review.', 'aplicar'),
 MC('Lucy olvida las palabras nuevas de inglés a los pocos días de estudiarlas. ¿Qué plan le sirve más?', ['I review five words on Mondays and Fridays.', 'I buy a new dictionary.', 'I study five hours one day a month.'], 'I review five words on Mondays and Fridays.', 'Repasar poco y seguido ayuda a no olvidar.', 'analizar'),
 {"t": "keywords", "p": "Escribí en inglés una oración de tu plan: un día y una acción para practicar.", "o": {"ayuda": "Usá on + el día en plural."}, "r": {"grupos": [["on mondays", "on tuesdays", "on wednesdays", "on thursdays", "on fridays", "on saturdays", "on sundays"], ["listen", "repeat", "record", "review", "watch", "read", "write", "sing", "practise", "practice", "study"]], "minimo": 2}, "e": "Ejemplo: On Saturdays I sing in English.", "n": "aplicar"} ],
'5': [
 MC('[[audio:Kevin went to the cinema yesterday.]] Escuchá la oración sobre Kevin y fijate bien: ¿cuándo fue él al cine?', ['Ayer', 'Hoy', 'Mañana'], 'Ayer', 'Yesterday es ayer y went es el pasado de go.'),
 UNI('[[memorama]] Uní cada pregunta de la charla con la respuesta que le corresponde.', [('What did you do on Sunday?', 'I visited my cousins.'), ('Are you studying now?', "No, I'm resting."), ('Do you like drawing?', 'Yes, I do.'), ('How old is your dog?', "He's five.")], 'Cada pregunta pide un tiempo y un dato distinto.', 'analizar'),
 FB('Completá: I usually take the bus, but today I ___ walking.', [['am', "'m"]], 'Hoy es distinto a la rutina: am walking.', 'analizar'),
 {"t": "keywords", "p": "[[dialogo:A: Hi! Where are you from?|B|A: What did you do yesterday?|B]] Contestá como si fueras vos.", "o": {"ayuda": "Contestá con oraciones completas."}, "r": {"grupos": [["from"], ["ed", "played", "watched", "studied", "went", "ate", "saw", "had", "visited", "did", "read", "was"]], "minimo": 1}, "e": "Primero el origen y después algo en pasado.", "n": "aplicar"} ]}

E1 = [
 [1, FB('Completá con el verbo go: My grandpa ___ for a walk every evening.', [['goes']], 'Con he, go agrega es.')],
 [1, ORD('Ordená la oración que cuenta algo que pasa ahora.', ['The', 'boys', 'are', 'cleaning', 'their', 'room.'], 'The boys + are + verbo con ing.')],
 [1, CLA('¿Qué pide cada oración?', ['Rutina', 'Ahora'], [('She takes the train on Tuesdays.', 'Rutina'), ('Listen! A bird is singing.', 'Ahora'), ('We never eat meat.', 'Rutina'), ('I am charging my phone right now.', 'Ahora')], 'Mirá las palabras de tiempo.', 'analizar')],
 [2, SA('Escribí el pasado de see.', ['saw'], 'See es irregular.')],
 [2, LIN('Tocá la oración que tiene un error.', ['Last week I tried sushi.', 'Did you liked it?', "I didn't finish my plate.", 'My friend ate all of it.'], [1], 'Con did va la forma base: Did you like it?')],
 [2, ORD('Ordená para preguntar en pasado.', ['What', 'did', 'your', 'sister', 'buy?'], 'Wh + did + persona + verbo base.')],
 [3, UNI('Uní cada pregunta con su respuesta.', [('How old are you?', "I'm twelve."), ('Where are you from?', "I'm from Chubut."), ('When do you swim?', 'On Thursdays.'), ('Who do you live with?', 'With my mum and my brother.')], 'Cada palabra de pregunta pide un dato distinto.', 'analizar')],
 [3, MC('Querés saber dónde vive tu compañero nuevo. ¿Qué preguntás?', ['Where do you live?', 'When do you live?', 'What do you live?'], 'Where do you live?', 'Where pregunta por un lugar.')],
 [3, KW('Te preguntan: What do you do in your free time? Contestá en inglés con una oración completa y sumá cuándo o con quién.', 'Escribí una sola oración.', [['i '], ['on ', 'with ', 'after ', 'every ', 'in the ']], 2, 'Ejemplo: I ride my skateboard with my friends.')],
 [4, MS('¿Qué acciones ayudan a mejorar la pronunciación?', ['Repeat aloud', 'Record your voice', 'Copy words in silence', 'Close the app'], ['Repeat aloud', 'Record your voice'], 'Para sonar mejor hay que usar la voz.')],
 [4, MC('«Watch the video twice and write down two new words.» ¿Cuántas veces se mira el video?', ['Dos veces', 'Una vez', 'Diez veces'], 'Dos veces', 'Twice quiere decir dos veces; también piden two words.', 'analizar')],
 [4, FB('Completá el plan: ___ Wednesdays I review my notes.', [['on']], 'Con los días se usa on.')],
 [4, TF('Para entender la idea general de un texto hay que traducir cada palabra.', 'Falso', 'Alcanza con el título, el comienzo y las palabras conocidas.', 'error')],
]

# =====================================================================================================
# MISIÓN 2 · FRIENDS AND SOCIAL LIFE
# =====================================================================================================
L2 = {}
L2['1'] = {'temas': [
 T('Palabras para describir',
   PAL(('💛', 'kind', 'amable', '<b>Kind</b> describe a alguien amable.'),
       ('😄', 'funny', 'gracioso/a', '<b>Funny</b> describe a quien te hace reír.'),
       ('🤝', 'loyal', 'leal', '<b>Loyal</b> es leal: no te falla.'),
       ('🙈', 'shy', 'tímido/a', '<b>Shy</b> es tímido o tímida.'),
       ('💬', 'talkative', 'charlatán/a', '<b>Talkative</b> es alguien que habla mucho.'),
       ('🧘', 'calm', 'tranquilo/a', '<b>Calm</b> es tranquilo o tranquila. En inglés estas palabras no cambian según el género.')),
   unir('Uní cada adjetivo con su significado.', [['kind', 'amable'], ['shy', 'tímido'], ['calm', 'tranquilo']], [['funny', 'gracioso'], ['loyal', 'leal'], ['talkative', 'charlatán']]),
   ('Adjetivo', 'Un adjetivo es una palabra que dice cómo es una persona, un animal o una cosa, por ejemplo si es amable o tímida.'),
   'En inglés los adjetivos de personas tienen una sola forma: sirven igual para un varón, para una mujer o para varios. Eso los hace más fáciles que en castellano, donde cambian el final.',
   ['Kind y loyal hablan de cómo trata a los demás.', 'Shy, calm y talkative hablan de su manera de ser.', 'Error típico: agregarles una s en plural.']),
 T('She is... / She has...',
   FR(([['Emma', S_], ['is', V_, 'ser'], ['calm', R_, 'adjetivo']], 'Emma is calm.', 'Para decir <b>cómo es</b> usamos <b>to be</b> + adjetivo.'),
      ([['Emma', S_], ['has', V_, 'tener'], ['curly hair', R_, 'cosa']], 'Emma has curly hair.', 'Para decir <b>qué tiene</b> usamos <b>have</b>. Con she cambia a <b>has</b>.'),
      ([['Bruno and Noah', S_], ['are', V_], ['funny', R_]], 'Bruno and Noah are funny.', 'Si son dos o más, to be es <b>are</b>. El adjetivo no cambia.'),
      ([['They', S_], ['have', V_], ['a band', R_]], 'They have a band.', 'Y con they se usa <b>have</b>.')),
   eleg('Elegí la palabra que completa la oración.', [
     ('My cousin Lola ___ green eyes.', ['has', 'is', 'have'], 'Es algo que tiene, y es una sola persona.'),
     ('Kevin ___ very talkative.', ['is', 'has', 'are'], 'Dice cómo es.'),
     ('My neighbours ___ two cats.', ['have', 'has', 'are'], 'Son varios y tienen algo.'),
     ('Amy and Jack ___ loyal.', ['are', 'is', 'have'], 'Dice cómo son dos personas.')]),
   ('Ser y tener', 'Para describir a alguien se usa to be cuando decimos cómo es, y have cuando contamos algo que esa persona tiene.'),
   'La elección depende de lo que viene después. Si es un adjetivo, va am, is o are. Si es una cosa, una mascota o una parte del cuerpo, va have, que con una sola persona pasa a has.',
   ['Cómo es: She is shy.', 'Qué tiene: She has a bike.', 'Error típico: She have, en lugar de She has.']),
 T('Dar el motivo con because',
   TRA('Tenemos una opinión sin explicación.', ['Noah is a good friend. He listens to me.', 'Noah is a good friend because he listens to me.', '<b>Because</b> (porque) une la opinión con el motivo en una sola oración.'], ['Lola is funny. She tells great stories.', 'Lola is funny because she tells great stories.', 'Después de because va otra vez la persona: <b>she</b>. En inglés no se puede saltear.']),
   ordena('Ordená las palabras para armar la oración.', ['Amy', 'is', 'kind', 'because', 'she', 'shares.'], ['I', 'like', 'Jack', 'because', 'he', 'is', 'calm.'], ['He', 'is', 'loyal', 'because', 'he', 'helps', 'me.'], ['We', 'laugh', 'because', 'Lola', 'is', 'funny.']),
   ('Because', 'Because significa porque y sirve para unir lo que opinás de una persona con el motivo o el ejemplo que lo demuestra.'),
   'Una descripción convence más cuando muestra una razón. Primero va la idea, después because y al final una oración completa, con su persona y su verbo. Así el que lee entiende por qué pensás eso.',
   ['Idea + because + persona + verbo.', 'El motivo muestra con un hecho el adjetivo.', 'Error típico: because is kind, sin la persona.'])],
 'recuerda': [
  R('Adjetivos', 'Los adjetivos como kind, loyal o shy dicen cómo es una persona y no cambian en plural.', 'They are shy.'),
  R('To be', 'Para decir cómo es alguien se usa am, is o are seguido de un adjetivo.', 'He is calm.'),
  R('Have y has', 'Para contar lo que alguien tiene se usa have, que con he y she pasa a has.', 'She has a dog.'),
  R('Because', 'Because une una opinión con el motivo, y después lleva una persona y un verbo.', 'because he helps me')]}

L2['2'] = {'temas': [
 T('Invitar: Do you want to...?',
   CH('Un mensaje para el sábado', ('Jack', 'Hi, Lola! Do you want to play basketball?', True, 'Para invitar usamos <b>Do you want to</b> + verbo en forma base. Significa <i>¿querés...?</i>'),
      ('Lola', 'Yes, I do! When?', False, 'Lola dice que sí y pregunta <b>When?</b> (¿cuándo?).'),
      ('Jack', 'Do you want to meet on Saturday?', True, 'El mismo molde sirve para proponer cuándo: solo cambia el verbo, <b>meet</b>.'),
      ('Lola', 'Great!', False, '<b>Great!</b> muestra que la idea le gusta.')),
   eleg('Elegí la invitación bien escrita.', [
     ('Querés invitar a alguien a nadar.', ['Do you want to swim?', 'Do you want swim?', 'Do you wants to swim?'], 'Después de want va to.'),
     ('Querés invitar a alguien a mirar una película.', ['Do you want to watch a film?', 'You want watch a film?', 'Do you want to watching a film?'], 'El verbo va en forma base.'),
     ('Querés invitar a alguien a almorzar.', ['Do you want to have lunch?', 'Are you want to have lunch?', 'Do you want to has lunch?'], 'La pregunta empieza con do.'),
     ('Querés invitar a alguien a andar en patines.', ['Do you want to skate?', 'Do want you to skate?', 'Do you to want skate?'], 'Mirá el orden de las palabras.')]),
   ('Invitación', 'Una invitación es un mensaje con el que le preguntás a otra persona si quiere participar con vos en una actividad o plan.'),
   'La forma Do you want to es muy común entre chicos y chicas porque es directa y amable. Lo único que cambia de una invitación a otra es la actividad, que va después de to en forma base.',
   ['Molde: Do you want to + verbo + resto?', 'Se contesta con Yes, I do o con una respuesta amable.', 'Error típico: olvidar el to después de want.']),
 T('Proponer: Let\'s y How about',
   TRA('Es una idea suelta: todavía no es una propuesta.', ['go to the beach', "Let's go to the beach.", '<b>Let\'s</b> + verbo base propone hacer algo juntos: <i>vamos a...</i>'], ['bake a cake', 'How about baking a cake?', '<b>How about</b> pregunta <i>¿qué te parece...?</i> y el verbo va con <b>-ing</b>.'], ['Friday', 'How about Friday?', 'También sirve con un día o un lugar, sin verbo.']),
   RESP(([('Amy', "I'm bored today.")], 'Elegí la propuesta bien escrita.', ["Let's make a video!", "Let's to make a video!", "Let's making a video!"], "Después de let's va el verbo sin nada más."),
        ([('Noah', "I can't go on Monday.")], 'Proponé otro día.', ['How about Tuesday?', "Let's Tuesday?", 'How about to Tuesday?'], 'Para un día solo se usa how about.'),
        ([('Emma', 'What can we do after school?')], 'Elegí la propuesta bien escrita.', ['How about playing cards?', 'How about play cards?', 'How about to play cards?'], 'Después de how about el verbo lleva ing.'),
        ([('Bruno', "It's very hot!")], 'Elegí la propuesta bien escrita.', ["Let's get an ice cream.", "Let's gets an ice cream.", 'Let get an ice cream.'], "El molde es let's + verbo base.")),
   ('Propuesta', 'Una propuesta es una idea que le ofrecés a otra persona para hacer algo juntos, y que ella puede aceptar o cambiar.'),
   "Let's suena decidido y con ganas, como cuando ya estás entusiasmado. How about deja la puerta más abierta porque está preguntando qué le parece al otro. Cada una pide el verbo de una manera distinta.",
   ["Let's + verbo base: Let's dance.", 'How about + verbo con ing: How about dancing?', 'How about + día o lugar: How about the gym?']),
 T('Acordar hora y lugar',
   FR(([["Let's meet", V_]], '', 'Un plan no está completo sin <b>cuándo</b> y <b>dónde</b>. Empezamos con <b>Let\'s meet</b> (juntémonos).'),
      ([["Let's meet", V_], ['at six', R_, 'hora: at']], "Let's meet at six.", 'Para la <b>hora</b> usamos <b>at</b>.'),
      ([["Let's meet", V_], ['at six', R_], ['on Friday', R_, 'día: on']], "Let's meet at six on Friday.", 'Para el <b>día</b> usamos <b>on</b>.'),
      ([["Let's meet", V_], ['at six', R_], ['on Friday', R_], ['at the library', R_, 'lugar']], "Let's meet at six on Friday at the library.", 'Para un <b>punto de encuentro</b> usamos <b>at the</b> + lugar.')),
   clas('¿Con qué palabra va cada dato?', ['at', 'on'], [['four o\'clock', 0], ['Monday', 1], ['half past two', 0], ['Saturday', 1], ['eight fifteen', 0], ['Sunday morning', 1], ['noon', 0], ['Wednesday', 1]]),
   ('Punto de encuentro', 'El punto de encuentro es la información que dice a qué hora, qué día y en qué lugar se juntan las personas del plan.'),
   'Si falta alguno de esos datos, la otra persona tiene que volver a preguntar o puede ir a otro sitio. Para no confundirse, en inglés se usa una palabra distinta delante de la hora y delante del día.',
   ['Hora: at seven.', 'Día: on Thursday.', 'Lugar de encuentro: at the bus stop.'])],
 'recuerda': [
  R('Do you want to', 'Do you want to sirve para invitar y va seguido del verbo en forma base.', 'Do you want to dance?'),
  R("Let's", "Let's propone hacer algo juntos y va seguido del verbo en forma base.", "Let's walk."),
  R('How about', 'How about pregunta qué le parece al otro y lleva el verbo con ing o un dato.', 'How about swimming?'),
  R('At y on', 'En un plan se usa at delante de la hora y on delante del día.', 'at five on Friday')]}

L2['3'] = {'temas': [
 T('Decir que sí con ganas',
   PAL(('👍', 'Sure!', '¡Claro!', '<b>Sure!</b> es un sí rápido y amable.'),
       ('😍', "I'd love to!", '¡Me encantaría!', '<b>I\'d love to!</b> muestra muchas ganas.'),
       ('🎉', 'Sounds great!', '¡Suena genial!', '<b>Sounds great!</b> dice que la idea te gusta.'),
       ('🙏', 'Thanks for inviting me.', 'Gracias por invitarme.', 'Agradecer la invitación hace que la respuesta sea todavía más amable.'),
       ('🕔', 'See you there.', 'Nos vemos ahí.', '<b>See you there</b> confirma que vas a ir.')),
   RESP(([('Lucy', 'Do you want to paint with us?')], 'Elegí la respuesta que acepta con ganas.', ["I'd love to! Thanks.", "Sorry, I can't.", "I'm twelve."], 'Tiene que decir que sí.'),
        ([('Kevin', "Let's have a picnic on Sunday.")], 'Elegí la respuesta que acepta.', ['Sounds great! See you there.', 'Maybe another day, sorry.', 'I had a picnic yesterday.'], 'Buscá la que confirma que va.'),
        ([('Amy', 'How about playing chess?')], 'Elegí la respuesta que acepta.', ['Sure! I like chess.', "No, thanks. I'm tired.", 'Chess is a game.'], 'Un sí claro.')),
   ('Aceptar una invitación', 'Aceptar una invitación es contestar que sí de una manera clara y amable, para que la otra persona sepa que puede contar con vos.'),
   'Un yes solo se entiende, pero suena con pocas ganas. Podés sumar una expresión de entusiasmo, agradecer y confirmar que vas. Con dos frases cortas la respuesta ya suena mucho más cálida.',
   ["Entusiasmo: I'd love to o Sounds great.", 'Gracias: Thanks for inviting me.', 'Confirmación: See you there.']),
 T('Decir que no sin sonar mal',
   CH('Una invitación que no podés aceptar', ('Noah', 'Do you want to come to the match tonight?', False, 'Noah te invita. Hoy no podés. Mirá cómo contestar.'),
      ('Vos', "I'd love to, but I can't.", True, 'Primero se muestra que la idea gusta, y con <b>but</b> (pero) se avisa que no se puede.'),
      ('Vos', "I'm sorry.", True, '<b>I\'m sorry</b> es la disculpa.'),
      ('Vos', 'I have to look after my brother.', True, 'La <b>razón</b>: <b>I have to</b> significa <i>tengo que</i>.'),
      ('Noah', 'No problem!', False, 'Con disculpa y razón, nadie se ofende.')),
   ordena('Ordená las partes de una respuesta cortés que dice que no.', ['Thanks for inviting me,', "but I can't go.", "I'm sorry.", 'I have to study.'], ["I'd love to,", "but I can't.", 'My grandma is visiting us.', 'Have fun!'], ['Sorry,', "I can't come today", 'because I am sick.', 'Enjoy the party!']),
   ('Rechazo cortés', 'Un rechazo cortés es una respuesta que dice que no puedes ir, pero cuida a la otra persona con una disculpa y una explicación.'),
   'Un no suelto puede parecer que no querés ver a esa persona. En cambio, si agradecés, pedís perdón y contás por qué, queda claro que el problema es el momento y no quien te invitó.',
   ['Agradecé o mostrá que te gusta la idea.', "Usá but y I can't para decir que no.", 'Da una razón corta y verdadera.']),
 T('Dejar abierta otra opción',
   FR(([['Sorry,', R_], ["I can't today.", V_]], "Sorry, I can't today.", 'Ya dijimos que no. Falta mostrar que querés hacer el plan en otro momento.'),
      ([['How about', W_, 'propuesta'], ['tomorrow?', R_]], 'How about tomorrow?', 'Con <b>How about</b> ofrecés <b>otro día</b>.'),
      ([['Maybe', R_, 'tal vez'], ['next time.', R_]], 'Maybe next time.', 'Si todavía no sabés cuándo: <b>Maybe next time</b>.'),
      ([["Let's do it", V_], ['next week.', R_, 'cuándo']], "Let's do it next week.", 'O proponés con <b>Let\'s</b>: hagámoslo la semana que viene.')),
   RESP(([('Lola', 'Can you come on Tuesday?')], 'No podés el martes, pero el jueves sí. ¿Qué contestás?', ['How about Thursday?', "I can't. Bye.", 'Thursday is a day.'], 'Tiene que proponer el jueves.'),
        ([('Kevin', 'Do you want to go fishing today?')], 'No sabés cuándo vas a poder, pero querés ir. ¿Qué contestás?', ['Sorry, I can\'t. Maybe next time.', 'No. Never.', 'I went last time.'], 'Dejá la puerta abierta.'),
        ([('Amy', 'That was fun!')], 'Querés repetir el plan el finde que viene.', ["Let's go again next weekend.", "Let's went last weekend.", 'I go every weekend.'], 'Buscá el futuro cercano.'),
        ([('Bruno', "Let's study today.")], 'Hoy tenés dentista, pero mañana estás libre.', ['Sorry, are you free tomorrow?', 'Do you like the dentist?', 'I was free yesterday.'], 'Preguntá por mañana.')),
   ('Contrapropuesta', 'Una contrapropuesta es una idea nueva que ofrecés cuando no podés aceptar el plan original, para que igual puedan verse en otro momento.'),
   'Es la parte que muestra interés de verdad. Puede ser otro día, otra hora u otra actividad. Si todavía no sabés cuándo vas a estar libre, alcanza con decir que quizás la próxima vez.',
   ['How about + otro día u hora.', "Let's + otra idea para más adelante.", 'Maybe next time, si no hay fecha.'])],
 'recuerda': [
  R('Aceptar', 'Para aceptar con ganas se puede usar una frase de entusiasmo, agradecer y confirmar.', 'Sounds great!'),
  R('Disculpa', 'Al rechazar una invitación conviene pedir perdón para cuidar a la otra persona.', "I'm sorry."),
  R('Razón', 'La razón explica por qué no podés y muestra que el problema es el momento.', 'I have to study.'),
  R('Otra opción', 'Proponer otro momento deja claro que el plan te interesa aunque hoy no puedas.', 'Maybe next time.')]}

L2['4'] = {'temas': [
 T('Siglas de los chats',
   PAL(('😂', 'LOL', 'me río mucho', '<b>LOL</b> viene de <i>laughing out loud</i>: reírse fuerte.'),
       ('💡', 'BTW', 'por cierto', '<b>BTW</b> es <i>by the way</i>: sirve para sumar un tema.'),
       ('⏳', 'BRB', 'ya vuelvo', '<b>BRB</b> es <i>be right back</i>.'),
       ('🤷', 'IDK', 'no sé', '<b>IDK</b> es <i>I don\'t know</i>.'),
       ('🙏', 'THX', 'gracias', '<b>THX</b> es una forma corta de <i>thanks</i>.')),
   unir('Uní cada sigla con la frase completa.', [['LOL', 'laughing out loud'], ['BRB', 'be right back'], ['IDK', "I don't know"]], [['BTW', 'by the way'], ['THX', 'thanks'], ['PLS', 'please']]),
   ('Abreviatura de chat', 'Una abreviatura de chat es una forma muy corta de escribir una palabra o una frase para mandar mensajes con más velocidad.'),
   'Muchas se forman con la primera letra de cada palabra. Conviene reconocerlas porque aparecen en juegos y redes, aunque no hace falta usarlas todas. Si no conocés una, podés preguntar qué quiere decir.',
   ['BTW: la inicial de by, the y way.', 'THX acorta thanks sacando letras.', 'Sirven solo en mensajes de confianza.']),
 T('Gonna, wanna y otras formas cortas',
   TRA('Así se escribe a veces en un chat entre amigos.', ["I'm gonna call you.", 'I am going to call you.', '<b>Gonna</b> es la forma informal de <b>going to</b> (voy a).'], ['I wanna sleep.', 'I want to sleep.', '<b>Wanna</b> es <b>want to</b> (quiero).'], ['See ya!', 'See you!', '<b>Ya</b> reemplaza a <b>you</b>.']),
   eleg('Elegí la forma completa.', [
     ('We are gonna win.', ['We are going to win.', 'We are want to win.', 'We are going win.'], 'Gonna son dos palabras.'),
     ('Do you wanna come?', ['Do you want to come?', 'Do you going to come?', 'Do you want come?'], 'Wanna son dos palabras.'),
     ('Love ya!', ['Love you!', 'Love yes!', 'Love year!'], 'Mirá el ejemplo de see ya.'),
     ('I wanna play too.', ['I want to play too.', 'I won to play too.', 'I am going play too.'], 'Es la forma de querer.')]),
   ('Contracción informal', 'Una contracción informal junta dos palabras como suenan al hablar rápido, y se escribe así sobre todo en chats y canciones.'),
   'Vas a escuchar estas formas en series y canciones, así que es útil entenderlas. En una tarea, un examen o un mensaje a un adulto que no es de confianza, se escriben las palabras completas.',
   ['Gonna equivale a going to.', 'Wanna equivale a want to.', 'En la escuela se escriben las dos palabras.']),
 T('Elegir el registro',
   CH('Dos mensajes con el mismo pedido', ('Para un amigo', 'hey! can u send me the photo? thx', True, 'A un <b>amigo</b> se le puede escribir <b>informal</b>: u por you, thx, sin mayúsculas.'),
      ('Para la directora', 'Good morning, Mrs. Brown.', False, 'A una <b>adulta de la escuela</b> se empieza con un saludo <b>formal</b> y su apellido.'),
      ('Para la directora', 'Could you send me the photo, please?', False, '<b>Could you... please?</b> es una manera muy respetuosa de pedir.'),
      ('Para la directora', 'Thank you very much.', False, 'Y se cierra con <b>Thank you</b>, completo.')),
   clas('¿Es un mensaje formal o informal?', ['Formal', 'Informal'], [['Good afternoon, Mr. Green.', 0], ['yo! wassup?', 1], ['Could you help me, please?', 0], ['gimme a sec', 1], ['Thank you for your answer.', 0], ['thx bro', 1], ['I am sorry for the delay.', 0], ['c u l8r', 1]]),
   ('Registro', 'El registro es la manera de hablar o escribir que elegís según la persona que recibe el mensaje y la situación en la que están.'),
   'El pedido puede ser el mismo, pero cambian el saludo, las palabras y el cierre. Antes de mandar un mensaje conviene preguntarse quién lo va a leer y cuánta confianza hay con esa persona.',
   ['Informal: amigos, familia y grupos de confianza.', 'Formal: docentes, directivos y desconocidos.', 'Formal: saludo, frases completas y please.'])],
 'recuerda': [
  R('Siglas', 'Las siglas de chat acortan frases usando pocas letras, como la inicial de cada palabra.', 'BRB: be right back'),
  R('Gonna y wanna', 'Gonna equivale a going to y wanna equivale a want to en mensajes informales.', 'I am going to read.'),
  R('Informal', 'El registro informal se usa con personas de confianza y admite formas cortas.', 'see ya'),
  R('Formal', 'El registro formal usa saludo, palabras completas y pedidos amables con please.', 'Could you help me, please?')]}

# ---------- ACTIVIDADES M2 ----------
A2 = {
'1': [
 {"t": "keywords", "p": "[[describir:👦 🎸 😂]] Describí a este chico en inglés: cómo es y qué tiene.", "o": {"ayuda": "Escribí o decí dos oraciones."}, "r": {"grupos": [["is "], ["has "]], "minimo": 2}, "e": "Ejemplo: He is funny. He has a guitar.", "n": "aplicar"},
 MC('[[audio:She never tells my secrets.]] Escuchá la pista sobre una amiga y elegí el adjetivo que mejor la describe.', ['loyal', 'shy', 'talkative'], 'loyal', 'Quien cuida tus secretos es leal.', 'analizar'),
 LIN('[[error]] Leé la descripción de Sam y su familia. Tocá la oración que tiene un error.', ['My friend Sam is calm.', 'He has short hair.', 'His brothers is shy.', 'I like them because they are kind.'], [2], 'Son varios: His brothers are shy.'),
 FB('Completá: Lola is kind ___ she helps new students.', [['because']], 'Because une la idea con el motivo.') ],
'2': [
 {"t": "short_answer", "p": "[[hablar:Do you want to play volleyball?]] Escuchá la invitación y decila en voz alta.", "r": {"acepta": ["Do you want to play volleyball?", "Do you want to play volleyball", "do you want to play volleyball"]}, "e": "Do you want to + verbo base.", "n": "aplicar"},
 ORD('[[audio:How about going to the fair?]] Escuchá y ordená la propuesta.', ['How', 'about', 'going', 'to the fair?'], 'Después de how about, el verbo lleva ing.'),
 UNI('[[memorama]] Uní cada mensaje del plan con lo que está haciendo la persona.', [('Do you want to cook with me?', 'Invita'), ("Let's meet at the corner.", 'Dice el lugar'), ('Yes, I do!', 'Acepta'), ('At eleven o\'clock.', 'Dice la hora')], 'Cada mensaje cumple una función en el plan.', 'analizar'),
 FB("Completá: Let's meet ___ nine ___ Saturday.", [['at'], ['on']], 'At para la hora y on para el día.') ],
'3': [
 {"t": "keywords", "p": "[[dialogo:A: Do you want to go skating on Friday?|B|A: Oh, why?|B]] No podés ir. Contestá con cortesía y da una razón.", "o": {"ayuda": "Pedí perdón y explicá."}, "r": {"grupos": [["sorry", "i'd love to"], ["can't", "cannot", "can not"], ["because", "have to", "i have", "i am", "i'm"]], "minimo": 2}, "e": "Ejemplo: Sorry, I can't. I have to help my dad.", "n": "aplicar"},
 MS('[[memorama]] ¿Cuáles de estas respuestas ACEPTAN la invitación?', ["I'd love to!", 'Sounds great!', "I'm sorry, I can't.", 'Maybe next time.'], ["I'd love to!", 'Sounds great!'], 'Las otras dos dicen que no.'),
 MC('Emma contestó solo «No.» a la invitación de una amiga. ¿Con qué mensaje le conviene cambiarlo?', ["Sorry, I can't today. How about Sunday?", 'No, I really do not want to go there.', 'No, because I do not like your plans.'], "Sorry, I can't today. How about Sunday?", 'Tiene disculpa, razón y otra propuesta.', 'error'),
 ORD('[[etapas]] Ordená las partes de una respuesta cortés que no acepta una invitación.', ['Thanks,', "but I can't.", 'I am busy today.', 'Maybe next time.'], 'Gracias, aviso, razón y otra oportunidad.', 'analizar') ],
'4': [
 UNI('[[memorama]] Uní la forma informal con la completa.', [('gonna', 'going to'), ('wanna', 'want to'), ('thx', 'thanks'), ('BTW', 'by the way')], 'Las formas cortas tienen su versión completa.'),
 SA("[[audio:I want to join the club.]] Escuchá y escribí la oración con las palabras completas.", ['I want to join the club.', 'I want to join the club', 'i want to join the club'], 'En la forma completa son dos palabras: want to.'),
 MS('Vas a escribirle un mensaje al profesor de música de tu escuela. ¿Qué frases usarías?', ['Good evening, Mr. White.', 'Could you help me, please?', 'hey bro', 'thx c u'], ['Good evening, Mr. White.', 'Could you help me, please?'], 'A un docente se le escribe de manera formal.'),
 LIN('[[error]] Este mensaje es para la bibliotecaria de la escuela. Tocá la línea que no es adecuada.', ['Good morning, Mrs. Hill.', 'Could you lend me this book?', 'gimme it 2day, k?', 'Thank you very much.'], [2], 'Es demasiado informal para ella.') ],
'5': [
 {"t": "keywords", "p": "[[entrevista:What is your best friend like?|What do you like doing together?]] Contestá en inglés.", "o": {"ayuda": "Podés hablar o escribir."}, "r": {"grupos": [["is ", "he's", "she's"], ["we ", "playing", "watching", "we like", "i like"]], "minimo": 1}, "e": "Usá is + adjetivo y we + actividad.", "n": "aplicar"},
 CLA('[[audio:I would love to, but I have a piano lesson.]] Escuchá y repartí las frases según para qué sirven.', ['Invitar', 'Rechazar con cortesía'], [('Do you want to come?', 'Invitar'), ("Let's go together.", 'Invitar'), ("I'm sorry, I can't.", 'Rechazar con cortesía'), ('I have a piano lesson.', 'Rechazar con cortesía')], 'La disculpa y la razón sirven para decir que no.', 'analizar'),
 ORD('[[etapas]] Ordená la conversación entre dos amigos.', ['Do you want to study together?', 'Sure! When?', 'At four on Monday.', 'Great, see you!'], 'Invitación, respuesta, datos y cierre.', 'analizar'),
 MC('Estás chateando con un amigo y te contesta «IDK, brb». ¿Qué te quiso decir?', ['No sé, ya vuelvo.', 'Por cierto, gracias.', 'Me río, chau.'], 'No sé, ya vuelvo.', "IDK es I don't know y BRB es be right back.") ]}

E2 = [
 [1, UNI('Uní cada conducta con el adjetivo.', [('Makes everybody laugh', 'funny'), ('Talks all the time', 'talkative'), ('Never gets nervous', 'calm'), ('Finds it hard to speak to new people', 'shy')], 'La conducta muestra cómo es cada uno.', 'analizar')],
 [1, FB('Estás describiendo cómo es la cara de tu mejor amiga. Completá: My best friend ___ brown eyes.', [['has']], 'Es algo que tiene, y es una sola persona.')],
 [1, ORD('Ordená la descripción con su motivo.', ['Bruno', 'is', 'kind', 'because', 'he', 'listens.'], 'Idea + because + persona + verbo.')],
 [2, SA("Completá la invitación escribiéndola entera: ___ you want to dance?", ['Do you want to dance?', 'Do you want to dance', 'Do'], 'La pregunta empieza con do.')],
 [2, LIN('Tocá la propuesta que tiene un error.', ["Let's ride our bikes.", 'How about visiting the zoo?', "Let's to play tag.", 'Do you want to read this comic?'], [2], "Después de let's no va to.")],
 [2, MC("Leé: «Let's meet at ten on Sunday at the pool.» ¿Qué opción es correcta?", ['Domingo a las 10 en la pileta', 'Sábado a las 10 en la pileta', 'Domingo a las 2 en la plaza'], 'Domingo a las 10 en la pileta', 'Sunday es domingo y pool es pileta.', 'analizar')],
 [3, CLA('¿Acepta o rechaza?', ['Acepta', 'Rechaza'], [('Sounds great!', 'Acepta'), ("I'd love to, but I have homework.", 'Rechaza'), ('Sure, see you there.', 'Acepta'), ('Sorry, maybe next time.', 'Rechaza')], 'Fijate si aparece but o sorry.', 'analizar')],
 [3, KW("Te invitan a una fiesta y no podés ir. Escribí en inglés una respuesta con disculpa y razón.", 'Una o dos oraciones.', [['sorry', "i'd love to"], ["can't", 'cannot'], ['because', 'have to', 'i have', 'i am', "i'm"]], 2, "Ejemplo: I'm sorry, I can't. I have to travel.")],
 [3, FB('Hoy no podés ir al plan y querés proponer otro día. Completá: I can\'t go today. How ___ Friday?', [['about']], 'How about propone otro día.')],
 [4, UNI('Uní cada sigla con su significado.', [('LOL', 'me río mucho'), ('BTW', 'por cierto'), ('BRB', 'ya vuelvo'), ('IDK', 'no sé')], 'Son siglas frecuentes en los chats.')],
 [4, MS('¿Qué frases corresponden a un registro formal?', ['Good morning, Mrs. Clark.', 'Thank you for your time.', 'see ya!', 'wanna talk?'], ['Good morning, Mrs. Clark.', 'Thank you for your time.'], 'El registro formal no usa formas cortas.')],
 [4, SA('Escribí con las palabras completas: gonna', ['going to'], 'Gonna equivale a going to.')],
 [4, TF('En un mail a la directora de la escuela conviene escribir thx y u para ahorrar tiempo.', 'Falso', 'A la directora se le escribe con las palabras completas.', 'error')],
]

# La escritura de las actividades la corrige la IA: «r» es el texto de referencia
REF = {'[[entrevista:How old': 'Dos oraciones completas en inglés: la edad con I am / I\'m y el origen con I am from / I\'m from.',
       'Escribí en inglés una oración de tu plan': 'Una oración en inglés en present simple con on + un día en plural y una acción para practicar inglés.',
       '[[dialogo:A: Hi! Where': 'Respuestas en inglés: de dónde es (I am from...) y algo que hizo ayer en past simple.',
       '[[describir:': 'Dos oraciones en inglés: cómo es el chico (He is + adjetivo) y qué tiene (He has...).',
       '[[dialogo:A: Do you want to go skating': 'Respuesta cortés en inglés que no acepta la invitación: disculpa, que no puede y una razón.',
       '[[entrevista:What is your best': 'Respuestas en inglés sobre un amigo: cómo es (He/She is + adjetivo) y qué les gusta hacer juntos.'}
for _A in (A1, A2):
    for _q in [q for v in _A.values() for q in v]:
        if _q['t'] == 'keywords':
            _q['r'] = [v for k, v in REF.items() if k in _q['p']][0]

if __name__ == '__main__':
    raiz = os.path.join(os.path.dirname(__file__), '..', '..', '..')
    os.chdir(raiz)
    for n, (L, A, E) in {1: (L1, A1, E1), 2: (L2, A2, E2)}.items():
        guardar('contenido/ingles-1/mision-%d/mision-%d.json' % (n, n), L, ajustes=ajustar(L, A, E))
