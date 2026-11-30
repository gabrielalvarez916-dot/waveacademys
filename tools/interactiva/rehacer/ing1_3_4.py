# -*- coding: utf-8 -*-
# Inglés I (Avanzado) · Misiones 3 y 4: lección interactiva (escrita en sesión), 4 actividades por nivel, generales y examen.
# La carpeta NO se toca.
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from ing1_1_2 import *

def AA(*pasos, **k): return m('antes_ahora_en', pasos=[dict((kk, v) for kk, v in zip(('antes', 'ahora', 'f', 't'), p) if v) for p in pasos], **k)
def VJ(*pasos): return m('viaje_en', pasos=[dict(zip(('pos', 'quien', 'lugar', 'icono', 'f', 't'), p)) for p in pasos])
def OW(*frases): return ordena('Ordená las palabras para armar la oración.', *[f.split(' ') for f in frases])

# =====================================================================================================
# MISIÓN 3 · LIFE IN THE PAST
# =====================================================================================================
L3 = {}
L3['1'] = {'temas': [
 T('Qué es used to',
   AA((['🧸', 'play with blocks'], None, '', 'Pensá en alguien que de chico jugaba todo el día con bloques. Miramos el <b>antes</b>.'),
      (None, ['⚽', 'plays football'], '', 'Hoy ya no: <b>ahora</b> juega al fútbol. La costumbre de antes se terminó.'),
      (None, None, 'He used to play with blocks.', 'Para contar esa costumbre que ya no existe decimos <b>used to</b> + verbo base.'),
      (['🏡', 'live in a village'], ['🏢', 'lives in a city'], 'She used to live in a village.', 'También sirve para <b>situaciones</b> que cambiaron, como dónde vivía alguien.')),
   eleg('Elegí la oración que cuenta una costumbre que ya no existe.', [
     ('Ruby comía golosinas todos los días. Ahora no.', ['Ruby used to eat sweets every day.', 'Ruby eats sweets every day.', 'Ruby is eating sweets now.'], 'Buscá la que habla de antes.'),
     ('Oscar andaba en monopatín. Ya no lo hace.', ['Oscar used to ride a scooter.', 'Oscar rides a scooter.', 'Oscar will ride a scooter.'], 'La costumbre terminó.'),
     ('Grace vivía cerca del mar. Ahora vive en las sierras.', ['Grace used to live near the sea.', 'Grace lives near the sea.', 'Grace is living near the sea.'], 'Ya no vive ahí.'),
     ('Mi tío tenía un loro. Hoy no tiene.', ['My uncle used to have a parrot.', 'My uncle has a parrot.', 'My uncle is having a parrot.'], 'Antes sí, hoy no.')]),
   ('Used to', 'Used to es la expresión que se usa para contar costumbres o situaciones del pasado que duraron un tiempo y que hoy ya no ocurren.'),
   'Va delante del verbo en su forma base y es igual para todas las personas. Al escucharla, la otra persona entiende dos cosas a la vez: que antes pasaba seguido y que ahora cambió.',
   ['Persona + used to + verbo base.', 'Es igual con I, he, she, we y they.', 'No cuenta algo que pasó una sola vez.']),
 T('Negar y preguntar',
   TRA('Partimos de una afirmación sobre una costumbre.', ['She used to wear glasses.', "She didn't use to wear glasses.", "Para negar aparece <b>didn't</b> y <b>used</b> pierde la d: <b>use to</b>."], ['She used to wear glasses.', 'Did she use to wear glasses?', 'Para preguntar, <b>did</b> va adelante y también queda <b>use to</b>.']),
   OW("I didn't use to drink coffee.", 'Did you use to swim here?', "They didn't use to have a dog.", 'Did he use to play chess?'),
   ('Negación de used to', 'Para negar o preguntar con used to se usa el auxiliar did, y la palabra used vuelve a escribirse use, sin la letra d final.'),
   'La razón es la misma que en el pasado simple: did ya muestra que se habla del pasado, así que lo que viene después no repite la marca. Las respuestas cortas son Yes, I did o No, I did not.',
   ["Negativa: didn't use to + verbo base.", 'Pregunta: did + persona + use to + verbo base.', 'Error típico: Did you used to.']),
 T('Costumbres de la infancia',
   PAL(('🌳', 'climb trees', 'trepar árboles', '<b>Climb trees</b> es trepar árboles. Escuchalo.'),
       ('🎨', 'colour pictures', 'pintar dibujos', '<b>Colour pictures</b> es pintar dibujos.'),
       ('🏖️', 'build sandcastles', 'hacer castillos de arena', '<b>Build sandcastles</b>: armar castillos de arena.'),
       ('🛏️', 'take a nap', 'dormir la siesta', '<b>Take a nap</b> es dormir la siesta.'),
       ('📺', 'watch cartoons', 'mirar dibujitos', '<b>Watch cartoons</b>: mirar dibujitos. Con <b>When I was little, I used to...</b> ya podés contar los tuyos.')),
   unir('Uní cada actividad con su significado.', [['climb trees', 'trepar árboles'], ['take a nap', 'dormir la siesta'], ['build sandcastles', 'hacer castillos de arena']], [['colour pictures', 'pintar dibujos'], ['watch cartoons', 'mirar dibujitos'], ['skip rope', 'saltar la soga']]),
   ('When I was little', 'La frase When I was little significa cuando era chico y sirve para ubicar en la infancia las costumbres que querés contar después.'),
   'Se pone al comienzo, seguida de una coma, y después viene la persona con used to. Es una forma muy natural de empezar una charla sobre recuerdos, porque la otra persona sabe de qué época hablás.',
   ['When I was little, I used to + verbo base.', 'La coma separa el momento de la costumbre.', 'Podés sumar varias actividades con and.'])],
 'recuerda': [
  R('Used to', 'Used to cuenta una costumbre o una situación del pasado que hoy ya no ocurre.', 'I used to skip rope.'),
  R('Verbo base', 'Después de used to el verbo va siempre en forma base, sin la terminación del pasado.', 'used to swim'),
  R("Didn't use to", 'En la negativa y en la pregunta aparece did y se escribe use sin la d.', 'Did you use to sing?'),
  R('Infancia', 'La frase When I was little ubica en la infancia lo que se cuenta después.', 'When I was little, I used to draw.')]}

L3['2'] = {'temas': [
 T('Costumbre o hecho puntual',
   CH('Charla con la abuela', ('Grace', 'Where did you work, Grandma?', True, 'Grace pregunta por la vida de su abuela.'),
      ('Grandma', 'I used to work in a bakery.', False, 'Trabajar en la panadería <b>duró un tiempo</b> y ya terminó: va <b>used to</b>.'),
      ('Grandma', 'I made my first cake in 1975.', False, 'Hacer la <b>primera</b> torta pasó <b>una sola vez</b>, con fecha: va <b>past simple</b>.'),
      ('Grace', 'Did you sell it?', True, '¿Vendió esa torta? Es un hecho puntual: se pregunta con did.'),
      ('Grandma', 'Yes! My neighbour bought it.', False, '<b>Bought</b> es el pasado de buy: pasó una vez.')),
   clas('¿Es una costumbre del pasado o un hecho que pasó una vez?', ['Costumbre', 'Una vez'], [['I used to feed ducks.', 0], ['I broke my arm in May.', 1], ['He used to sing.', 0], ['She won a prize.', 1], ['We used to camp.', 0], ['They left in 2020.', 1], ['I used to nap.', 0], ['He fell yesterday.', 1]]),
   ('Hecho puntual', 'Un hecho puntual es algo que pasó en un momento concreto, muchas veces una sola vez, y que se cuenta con el past simple.'),
   'La diferencia no está en qué tan viejo es lo que contás sino en cómo pasó. Si se repetía durante una etapa, es una costumbre. Si ocurrió en un momento que podés marcar, es un hecho.',
   ['Se repetía durante una etapa: used to.', 'Pasó en un momento concreto: past simple.', 'Error típico: usar used to para algo único.']),
 T('Las palabras de tiempo ayudan',
   FR(([['In 2018', R_, 'fecha']], '', 'Si la oración trae una <b>fecha</b> o un momento exacto, ya tenemos la pista.'),
      ([['In 2018', R_], ['we', S_], ['painted', V_, 'past simple'], ['our house', R_]], 'In 2018 we painted our house.', 'Pasó <b>una vez</b>: <b>past simple</b>.'),
      ([['Last Friday', R_, 'momento'], ['I', S_], ['lost', V_, 'past simple'], ['my keys', R_]], 'Last Friday I lost my keys.', '<b>Last Friday</b> y <b>yesterday</b> también marcan un momento exacto.'),
      ([['As a child', R_, 'una etapa'], ['I', S_], ['used to', A_], ['hate', V_], ['carrots', R_]], 'As a child I used to hate carrots.', 'En cambio <b>as a child</b> (de chico) nombra una <b>etapa</b>: va used to.')),
   eleg('Elegí la forma correcta.', [
     ('Yesterday Oscar ___ his bike.', ['cleaned', 'used to clean', 'cleans'], 'Yesterday marca un momento.'),
     ('As a child, Ruby ___ spiders. Now she likes them.', ['used to fear', 'feared yesterday', 'is fearing'], 'Era así durante una etapa.'),
     ('In 2022 they ___ a new school.', ['opened', 'used to open', 'open'], 'Hay un año.'),
     ('Years ago, my dad ___ long hair. Now it is short.', ['used to have', 'is having', 'has'], 'Una situación que cambió.')]),
   ('Expresiones de tiempo', 'Las expresiones de tiempo son palabras o frases que dicen cuándo pasó algo, como ayer, el viernes pasado, en un año o de chico.'),
   'Algunas señalan un punto exacto y otras una época larga. Reconocer esa diferencia te ayuda a elegir el tiempo verbal sin traducir toda la oración al castellano antes de decidir.',
   ['Yesterday y last Friday: past simple.', 'In + año para un solo hecho: past simple.', 'Etapas como as a child combinan con used to.']),
 T('Contar el cambio',
   AA((['🚌', 'take the bus'], None, 'I used to take the bus.', 'Primero la <b>costumbre</b> de antes, con used to.'),
      (['🎁', 'got a bike (2023)'], None, 'In 2023 I got a bike.', 'Después el <b>hecho</b> que lo cambió, en past simple.'),
      (None, ['🚲', 'rides to school'], 'Now I ride to school.', 'Y al final el <b>presente</b>.'),
      (None, None, 'I used to take the bus, but in 2023 I got a bike.', 'Con <b>but</b> unís el antes con lo que lo cambió.')),
   RESP(([('Leah', 'Do you still play the flute?')], 'Querés decir que antes tocabas y que dejaste el año pasado.', ['I used to play it, but I stopped last year.', 'I play it every day.', 'I used to stop it, but I play last year.'], 'Primero la costumbre y después el hecho.'),
        ([('Sam', 'Do you live near here?')], 'Querés contar que antes vivías lejos y te mudaste en 2024.', ['Yes. I used to live far, but I moved in 2024.', 'Yes. I live far in 2024.', 'No. I used to moved in 2024.'], 'El cambio tiene fecha.'),
        ([('Amy', 'You are a great swimmer!')], 'Contá que antes le tenías miedo al agua y que tomaste clases.', ['Thanks! I used to fear water, but I took lessons.', 'Thanks! I fear water now.', 'Thanks! I used to took lessons.'], 'Después de used to va el verbo base.'),
        ([('Jack', 'Do you eat salad?')], 'Contá que antes la odiabas y la probaste otra vez el verano pasado.', ['Now I do. I used to hate it, but I tried it again last summer.', 'I used to tried it last summer.', 'No. I hated it tomorrow.'], 'Fijate el orden y los tiempos.')),
   ('Contraste antes y ahora', 'Un contraste entre antes y ahora cuenta cómo era una situación, qué hecho la cambió y, si hace falta, cómo es en este momento.'),
   'Combinar los dos tiempos hace que la historia se entienda sola. La costumbre muestra el punto de partida y el hecho puntual explica el cambio. Una palabra como but marca justo el lugar donde todo se modifica.',
   ['Antes: used to + verbo base.', 'El cambio: past simple con su momento.', 'Ahora: present simple.'])],
 'recuerda': [
  R('Costumbre', 'Lo que se repetía durante una etapa del pasado y ya cambió se cuenta con used to.', 'I used to feed ducks.'),
  R('Hecho', 'Lo que pasó en un momento concreto se cuenta con el past simple.', 'I broke my arm.'),
  R('Pistas', 'Palabras como yesterday o un año con un hecho único piden past simple.', 'yesterday, in 2022'),
  R('Combinar', 'Used to y past simple se pueden unir con but para contar un cambio.', 'but I moved')]}

L3['3'] = {'temas': [
 T('Juguetes y juegos',
   PAL(('🪁', 'kite', 'barrilete', '<b>Kite</b> es barrilete.'),
       ('🧩', 'puzzle', 'rompecabezas', '<b>Puzzle</b> es rompecabezas.'),
       ('🔵', 'marbles', 'bolitas', '<b>Marbles</b> son las bolitas.'),
       ('🤖', 'toy robot', 'robot de juguete', '<b>Toy robot</b>: robot de juguete.'),
       ('🪀', 'yo-yo', 'yoyó', '<b>Yo-yo</b> es yoyó.'),
       ('🙈', 'hide and seek', 'las escondidas', '<b>Hide and seek</b> son las escondidas.')),
   unir('Uní cada palabra con su significado.', [['kite', 'barrilete'], ['marbles', 'bolitas'], ['puzzle', 'rompecabezas']], [['hide and seek', 'las escondidas'], ['yo-yo', 'yoyó'], ['toy robot', 'robot de juguete']]),
   ('Recuerdo de la infancia', 'Un recuerdo de la infancia es algo que viviste cuando eras chico, como un juego preferido, un juguete o un lugar donde pasabas las tardes.'),
   'Para contarlo en inglés primero necesitás los nombres de las cosas. Con esas palabras y las formas del pasado que ya conocés podés armar frases cortas sobre lo que tenías y lo que hacías.',
   ['Cosas: kite, puzzle, marbles, yo-yo.', 'Juegos: hide and seek.', 'I had a... sirve para decir qué tenías.']),
 T('Was y were',
   TRA('Estas oraciones hablan del presente.', ['I am quiet.', 'I was quiet.', 'En pasado, <b>am</b> pasa a <b>was</b>.'], ['My toy is new.', 'My toy was new.', '<b>Is</b> también pasa a <b>was</b>.'], ['We are neighbours.', 'We were neighbours.', '<b>Are</b> pasa a <b>were</b>.']),
   clas('¿Con cuál se completa cada comienzo?', ['was', 'were'], [['I ... six', 0], ['We ... happy', 1], ['She ... shy', 0], ['They ... noisy', 1], ['My kite ... red', 0], ['You ... little', 1], ['He ... funny', 0], ['The toys ... old', 1]]),
   ('Was y were', 'Was y were son el pasado del verbo to be y sirven para decir cómo era una persona o una cosa, o dónde estaba en otro momento.'),
   'La elección depende de quién se habla. Con una sola persona o cosa, y con el yo, va was. Con vos y con varios va were. No necesitan did para negar: alcanza con agregar not.',
   ['I, he, she, it: was.', 'You, we, they: were.', "Negativa: wasn't y weren't."]),
 T('Compartir un recuerdo',
   CH('Recuerdos en el recreo', ('Leah', 'What was your favourite toy?', False, 'Para preguntar por el juguete preferido: <b>What was...?</b>'),
      ('Max', 'I remember my yellow robot.', True, '<b>I remember</b> sirve para empezar un recuerdo.'),
      ('Max', 'When I was six, I used to talk to it.', True, 'Después: <b>cuándo</b> y <b>qué hacías</b>.'),
      ('Max', 'I was very happy with it.', True, 'Y <b>cómo te sentías</b>, con was.'),
      ('Leah', 'Did you use to sleep with it?', False, 'Una pregunta más ayuda a seguir la charla.')),
   OW('I remember my old puzzle.', 'When I was five, I had a kite.', 'We used to play in the garden.', 'My toys were in a box.'),
   ('Relato de un recuerdo', 'El relato de un recuerdo ordena la información en partes, para que quien escucha entienda de cuándo hablás, qué hacías y qué sentías entonces.'),
   'No hace falta usar oraciones largas. Con una frase para presentar el recuerdo, otra para ubicarlo, una con la costumbre y otra con la emoción ya queda una historia completa y clara.',
   ['Empezar: I remember...', 'Ubicar y contar: When I was..., I used to...', 'Sentir: I was very happy.'])],
 'recuerda': [
  R('Juguetes', 'Palabras como kite, puzzle y marbles nombran juguetes que podés usar en un recuerdo.', 'my old puzzle'),
  R('Was', 'Was es el pasado de to be para I, he, she e it.', 'I was quiet.'),
  R('Were', 'Were es el pasado de to be para you, we y they.', 'We were happy.'),
  R('Recuerdo', 'Un recuerdo claro dice cuándo fue, qué hacías y cómo te sentías.', 'I remember my robot.')]}

L3['4'] = {'temas': [
 T('Aparatos de antes',
   PAL(('📼', 'video tape', 'cinta de video', '<b>Video tape</b> es una cinta de video.'),
       ('☎️', 'landline phone', 'teléfono fijo', '<b>Landline phone</b>: teléfono fijo.'),
       ('📻', 'radio set', 'aparato de radio', '<b>Radio set</b> es un aparato de radio.'),
       ('📠', 'fax machine', 'máquina de fax', '<b>Fax machine</b>: manda hojas por teléfono.'),
       ('⌨️', 'typewriter', 'máquina de escribir', '<b>Typewriter</b> es la máquina de escribir.'),
       ('📷', 'film camera', 'cámara de rollo', '<b>Film camera</b>: cámara de rollo.')),
   RESP(([('Guide', 'This one printed letters while you typed.')], '¿De qué aparato habla el guía?', ["It's a typewriter.", "It's a landline phone.", "It's a film camera."], 'Escribe letras en papel.'),
        ([('Guide', 'It had a cable and it stayed at home.')], '¿De qué aparato habla el guía?', ["It's a landline phone.", "It's a typewriter.", "It's a video tape."], 'Servía para llamar.'),
        ([('Guide', 'You needed a roll to take photos with it.')], '¿De qué aparato habla el guía?', ["It's a film camera.", "It's a radio set.", "It's a fax machine."], 'Sacaba fotos.'),
        ([('Guide', 'We watched films on it.')], '¿De qué cosa habla el guía?', ["It's a video tape.", "It's a typewriter.", "It's a landline phone."], 'Guardaba películas.')),
   ('Gadget', 'Se llama gadget a un objeto pequeño, eléctrico o mecánico, pensado para ayudarte con algo puntual, como comunicarte, escribir o escuchar.'),
   'Muchos aparatos que usaban tus abuelos fueron reemplazados por otros que juntan varias funciones. Conocer sus nombres en inglés te permite hablar de cómo cambió la vida en las casas.',
   ['Para comunicarse: landline phone y fax machine.', 'Para escribir: typewriter.', 'Para guardar o escuchar: video tape y radio set.']),
 T('People used to...',
   m('lectura_en', texto=["Grandpa's living room", 'My grandpa used to keep a big <g>radio</g> in the living room. The family used to listen to football together. In <s>1982</s> he bought a <g>television</g>. After that, the radio stayed in the <g>kitchen</g>.', 'cómo cambió el uso de un aparato en una casa', [['When did he buy a television?', '1982']]], glosario={'radio': 'radio', 'television': 'televisor', 'kitchen': 'cocina'}),
   eleg('Leé y elegí la respuesta.', [
     ('«People used to send letters. Now they send messages.» ¿Qué se hacía antes?', ['Mandar cartas', 'Mandar mensajes', 'No escribirse'], 'Mirá la primera oración.'),
     ('«My mum used to rent films on Fridays.» ¿Qué hacía la mamá?', ['Alquilaba películas', 'Compraba aparatos', 'Filmaba videos'], 'Rent es alquilar.'),
     ('«We used to wait a week to see our photos.» ¿Qué había que esperar?', ['Ver las fotos', 'Sacar las fotos', 'Comprar la cámara'], 'Mirá el final.'),
     ('«Kids used to call from a phone box.» ¿Desde dónde llamaban?', ['Desde una cabina', 'Desde el celular', 'Desde la escuela'], 'Phone box es una cabina.')]),
   ('People used to', 'People used to se usa para contar qué hacía la gente en otra época con un aparato o de una manera que hoy ya no es común.'),
   'La palabra people ya es plural y significa la gente, así que no lleva ninguna s extra. Con esta frase podés explicar para qué servía un objeto sin hablar de una persona en particular.',
   ['People used to + verbo base.', 'Sirve para costumbres de una época.', 'Podés sumar with it para hablar del aparato.']),
 T('Comparar con hoy',
   AA((['☎️', 'call from home'], None, 'People used to call from home.', 'Antes se llamaba desde casa.'),
      (None, ['📱', 'call from anywhere'], 'Now they call from anywhere.', 'Hoy se llama desde cualquier lugar: <b>now</b> + present simple.'),
      (['📼', 'rewind tapes'], ['▶️', 'stream films'], 'People used to rewind tapes. Now they stream films.', 'Dos oraciones seguidas muestran el cambio.'),
      (None, None, 'I like film cameras because every photo is special.', 'Si querés opinar, sumá <b>because</b> y tu motivo.')),
   clas('¿La oración habla de antes o de ahora?', ['Antes', 'Ahora'], [['They used to fax it.', 0], ['Now we email it.', 1], ['He used to dial.', 0], ['Now he taps.', 1], ['We used to rewind.', 0], ['Now we skip.', 1], ['She used to type.', 0], ['Now she dictates.', 1]]),
   ('Comparación en el tiempo', 'Comparar en el tiempo es poner una al lado de la otra la forma en que se hacía algo antes y la forma en que se hace ahora.'),
   'La parte de antes se arma con used to y la de ahora con present simple, empezando con now. Si además querés dar tu opinión, because te deja explicar qué te gusta de uno de los dos aparatos.',
   ['Antes: People used to...', 'Ahora: Now they...', 'Opinión: I like... because...'])],
 'recuerda': [
  R('Gadgets', 'Los aparatos de antes, como typewriter o landline phone, tienen nombres propios en inglés.', 'a typewriter'),
  R('People used to', 'People used to cuenta qué hacía la gente en otra época y va con verbo base.', 'People used to dial.'),
  R('Now', 'La parte actual de la comparación empieza con now y usa present simple.', 'Now we email.'),
  R('Because', 'Para opinar sobre un aparato se suma because y después el motivo.', 'because it is small')]}

# =====================================================================================================
# MISIÓN 4 · LIFE EXPERIENCES
# =====================================================================================================
L4 = {}
L4['1'] = {'temas': [
 T('Have y has + participio',
   FR(([['She', S_]], '', 'Queremos contar algo que <b>empezó antes y sigue</b> hoy. Empezamos con la persona.'),
      ([['She', S_], ['has', A_, 'have / has']], '', 'Después va <b>have</b> o <b>has</b>. Con he, she, it: <b>has</b>.'),
      ([['She', S_], ['has', A_], ['worked', V_, 'participio'], ['here', R_]], 'She has worked here.', 'Y el <b>participio</b>. En los verbos regulares termina en <b>-ed</b>.'),
      ([['We', S_], ['have', A_], ['known', V_, 'participio'], ['Ruby', R_]], 'We have known Ruby.', 'Los irregulares tienen un participio propio: <b>know</b> → <b>known</b>.')),
   eleg('Elegí have o has.', [
     ('My aunt ___ taught music for years.', ['has', 'have', 'is'], 'My aunt es ella.'),
     ('I ___ lived in this house since March.', ['have', 'has', 'am'], 'Con I va...'),
     ('The twins ___ played tennis for a month.', ['have', 'has', 'are'], 'Son dos.'),
     ('Oscar ___ had that backpack since first grade.', ['has', 'have', 'does'], 'Oscar es él.')]),
   ('Present perfect', 'El present perfect es el tiempo verbal inglés que conecta lo que ocurrió antes con este momento, como una situación que sigue hasta ahora.'),
   'Este tiempo verbal se arma siempre con dos partes. La primera es have o has, que cambia según la persona. La segunda es el participio del verbo principal, que no cambia. En la charla se suele escuchar la forma corta.',
   ['I, you, we, they: have.', 'He, she, it: has.', 'Después va el participio.']),
 T('Participios irregulares',
   m('irregulares'),
   m('irregulares_x', modo='participio', verbos=['go', 'see', 'eat', 'write']),
   ('Participio', 'El participio es la forma del verbo que acompaña a have o has, y en muchos verbos irregulares es distinta de la forma del pasado simple.'),
   'En los verbos regulares el participio es igual al pasado y termina en ed. En los irregulares hay que aprenderlo junto con las otras dos formas. Conviene repetirlas en voz alta, siempre las tres seguidas.',
   ['Forma base, pasado y participio.', 'Algunos repiten el pasado: bought, bought.', 'Otros cambian: go, went, gone.']),
 T('For y since',
   TRA('Esta oración no dice cuánto tiempo hace.', ['I have had a hamster.', 'I have had a hamster for two years.', '<b>For</b> dice <b>cuánto tiempo</b>: la duración.'], ['I have had a hamster.', 'I have had a hamster since 2024.', '<b>Since</b> dice <b>desde cuándo</b>: el punto de partida.']),
   clas('¿Va con for o con since?', ['for', 'since'], [['ten minutes', 0], ['last night', 1], ['three weeks', 0], ['2021', 1], ['a year', 0], ['June', 1], ['many days', 0], ['Monday', 1]]),
   ('For y since', 'For indica durante cuánto tiempo pasa algo, y since señala el momento exacto en el que eso empezó y desde el que continúa.'),
   'Para decidir, fijate qué viene después. Si es una cantidad de tiempo, como unas horas o varios años, va for. Si es un punto, como un día, un mes, un año o un hecho, va since.',
   ['For + cantidad de tiempo.', 'Since + punto de partida.', 'How long...? pregunta cuánto tiempo hace.'])],
 'recuerda': [
  R('Present perfect', 'El present perfect se forma con have o has y el participio del verbo principal.', 'She has worked here.'),
  R('Has', 'Con he, she e it se usa has en lugar de have.', 'He has studied.'),
  R('For', 'For va delante de una cantidad de tiempo y dice cuánto dura algo.', 'for three weeks'),
  R('Since', 'Since va delante del momento exacto en el que algo empezó a pasar.', 'since Monday')]}

L4['2'] = {'temas': [
 T('Been: fue y volvió',
   VJ(('casa', '🙋‍♀️', 'MUSEUM', '🏛️', '', 'Ruby está en su casa. Miramos su viaje al museo.'),
      ('ida', '🙋‍♀️', 'MUSEUM', '🏛️', '', 'Va hacia el museo.'),
      ('alla', '🙋‍♀️', 'MUSEUM', '🏛️', '', 'Pasa un rato allá.'),
      ('vuelta', '🙋‍♀️', 'MUSEUM', '🏛️', 'Ruby has been to the museum.', 'Ya <b>volvió</b>. Para contar que fue y está de regreso usamos <b>has been to</b>.')),
   RESP(([('Mum', "Where's your sister? Oh, here she is!")], 'Tu hermana fue al kiosco y ya está de vuelta. ¿Qué decís?', ['She has been to the shop.', 'She has gone to the shop.', 'She is going to the shop.'], 'Ya volvió.'),
        ([('Teacher', 'Do you know the science park?')], 'Fuiste una vez y estás en la escuela.', ['Yes, I have been there once.', 'Yes, I have gone there.', 'Yes, I am there once.'], 'Fuiste y volviste.'),
        ([('Sam', 'You look tanned!')], 'Contá que estuviste en la playa y ya regresaste.', ['I have been to the beach.', 'I have gone to the beach.', 'I go to the beach tomorrow.'], 'Estás acá, hablando.'),
        ([('Jack', 'Does your dad know Salta?')], 'Tu papá fue dos veces y hoy está en casa.', ['He has been there twice.', 'He has gone there twice.', 'He is there twice.'], 'Contá las veces.')),
   ('Been to', 'Have been to se usa para decir que una persona fue a un lugar en algún momento y que ya regresó de ese viaje.'),
   'Habla de una experiencia completa, de ida y de vuelta. Por eso sirve para contar qué lugares conocés y cuántas veces fuiste a cada uno, agregando al final palabras como once, twice o three times.',
   ['Have o has + been to + lugar.', 'La persona ya volvió.', 'Con there no se usa to.']),
 T('Gone: se fue y sigue allá',
   CH('Una llamada a casa', ('Oscar', 'Hi! Is Grace at home?', False, 'Oscar busca a Grace por teléfono.'),
      ('Brother', "No. She has gone to the library.", True, 'Grace <b>se fue</b> y <b>todavía no volvió</b>: has gone to.'),
      ('Oscar', 'Is your mum there?', False, 'Pregunta por la mamá.'),
      ('Brother', 'No, she has gone to work.', True, 'La mamá tampoco está: sigue en el trabajo. Con <b>work</b> no va the.')),
   eleg('Elegí been o gone.', [
     ('Dad is not here now. He has ___ to the bank.', ['gone', 'been', 'went'], 'No está acá.'),
     ('I am back! I have ___ to the dentist.', ['been', 'gone', 'was'], 'Ya volvió.'),
     ('The house is empty. Everybody has ___ to the party.', ['gone', 'been', 'go'], 'Siguen en la fiesta.'),
     ('Leah knows a lot about Rome. She has ___ there twice.', ['been', 'gone', 'be'], 'Es una experiencia.')]),
   ('Gone to', 'Have gone to se usa para decir que una persona salió hacia un lugar y que, en el momento en que hablamos, todavía no regresó.'),
   'Por eso casi nunca lo decís sobre vos mismo en una charla cara a cara: si estás hablando con alguien, no te fuiste. Se usa mucho para explicar por qué otra persona no está en el lugar.',
   ['Have o has + gone to + lugar.', 'La persona está allá o en camino.', 'Responde por qué alguien no está.']),
 T('Contar viajes',
   VJ(('casa', '🧑‍🎒', 'CHILE', '🏔️', '', 'Leah conoce Chile y su primo está viajando.'),
      ('vuelta', '🧑‍🎒', 'CHILE', '🏔️', 'I have been to Chile twice.', 'Ella fue <b>dos veces</b> y volvió: <b>been</b> + twice.'),
      ('alla', '🧑', 'CHILE', '🏔️', 'My cousin has gone to Chile.', 'Su primo <b>está allá</b> ahora: <b>gone</b>.'),
      ('alla', '🧑', 'CHILE', '🏔️', 'He has gone to Chile. I have been there.', 'La misma ciudad o país, dos situaciones distintas.')),
   clas('¿La persona ya volvió o sigue allá?', ['Ya volvió', 'Sigue allá'], [['He has been to Rome.', 0], ['She has gone to Rome.', 1], ['I have been there.', 0], ['Dad has gone out.', 1], ['We have been to Jujuy.', 0], ['They have gone home.', 1], ['Ana has been twice.', 0], ['Tom has gone away.', 1]]),
   ('Veces', 'Para contar cuántas veces hiciste un viaje se usan once para una vez, twice para dos veces y un número con times de tres en adelante.'),
   'Estas palabras van al final de la oración y acompañan muy bien a been, porque cada vez contada es un viaje de ida y vuelta que ya terminó. Para preguntar se empieza con How many times.',
   ['Once: una vez. Twice: dos veces.', 'Three times, four times.', 'How many times have you been there?'])],
 'recuerda': [
  R('Been', 'Been to cuenta que alguien fue a un lugar y que ya está de regreso.', 'I have been to Chile.'),
  R('Gone', 'Gone to cuenta que alguien se fue a un lugar y todavía no volvió.', 'She has gone out.'),
  R('Veces', 'Las palabras once, twice y three times dicen cuántas veces pasó algo.', 'I went twice.'),
  R('Diferencia', 'Been es ida y vuelta, en cambio gone es solamente la ida.', 'been o gone')]}

L4['3'] = {'temas': [
 T('Experiencia o momento exacto',
   m('tiempos_en', solo=[2, 0]),
   m('tiempos_en_x', solo=[0, 2]),
   ('Experiencia sin fecha', 'Una experiencia sin fecha es algo que viviste alguna vez en tu vida y que contás sin decir en qué momento exacto ocurrió.'),
   'En ese caso se usa el present perfect, porque lo importante es que pasó. Apenas aparece el momento concreto, la oración cambia al past simple, porque ahora la atención está en cuándo fue.',
   ['Sin fecha: I have seen a whale.', 'Con fecha: I saw a whale in 2022.', 'Cambian el auxiliar y la forma del verbo.']),
 T('Palabras guía',
   TRA('Miramos cómo una palabra cambia la elección.', ['I / try / surfing / never', 'I have never tried surfing.', '<b>Never</b> habla de toda tu vida hasta hoy: <b>present perfect</b>.'], ['I / try / surfing / last January', 'I tried surfing last January.', '<b>Last January</b> es un momento cerrado: <b>past simple</b>.'], ['She / finish / already', 'She has already finished.', '<b>Already</b> (ya) también pide present perfect.']),
   clas('¿Con qué tiempo suele ir cada expresión?', ['Present perfect', 'Past simple'], [['ever', 0], ['yesterday', 1], ['never', 0], ['last week', 1], ['already', 0], ['two days ago', 1], ['yet', 0], ['in 2020', 1]]),
   ('Palabra guía', 'Una palabra guía es una expresión de tiempo que aparece en la oración y te ayuda a decidir qué tiempo verbal conviene usar.'),
   'Ever, never, already y yet miran la vida o el período hasta ahora. En cambio ayer, la semana pasada, un año o cualquier expresión con ago señalan un momento que ya se cerró.',
   ['Perfect: ever, never, already, yet.', 'Past: yesterday, last..., ago.', 'Con una fecha concreta no va have.']),
 T('Primero la experiencia, después el detalle',
   CH('Charla en la fila', ('Max', 'Have you ever acted in a play?', False, 'Max pregunta por la <b>experiencia</b>: present perfect con ever.'),
      ('Leah', 'Yes, I have.', True, 'La respuesta corta repite <b>have</b>.'),
      ('Max', 'When did you do it?', False, 'Ahora quiere el <b>momento</b>: pasa al <b>past simple</b>.'),
      ('Leah', 'I did it two years ago.', True, '<b>Two years ago</b>: hace dos años.'),
      ('Leah', 'I was a pirate!', True, 'Y los detalles de ese momento siguen en pasado.')),
   OW('Have you ever baked bread?', 'When did you bake it?', 'I baked it last Sunday.', 'I have never made pizza.'),
   ('Cambio de tiempo', 'En una charla sobre experiencias se empieza con present perfect y se pasa a past simple cuando se preguntan o cuentan detalles de un momento.'),
   'Es un camino muy natural: primero querés saber si la otra persona vivió algo y después cómo fue. La pregunta con when siempre pide un momento, por eso se arma con did y no con have.',
   ['Have you ever...? para abrir el tema.', 'When did you...? para pedir el momento.', 'Los detalles van en past simple.'])],
 'recuerda': [
  R('Sin fecha', 'Una experiencia contada sin decir cuándo pasó se expresa con present perfect.', 'I have seen it.'),
  R('Con fecha', 'Un hecho con momento exacto se cuenta con past simple.', 'I saw it yesterday.'),
  R('Guías', 'Las palabras ever, never, already y yet suelen acompañar al present perfect.', 'never tried'),
  R('When', 'La pregunta con when pide un momento y se arma con did.', 'When did you go?')]}

L4['4'] = {'temas': [
 T('Have you ever...?',
   CH('Entrevista para el club', ('Grace', 'Have you ever slept in a tent?', False, '<b>Have you ever...?</b> significa <b>¿alguna vez...?</b> Después va el participio.'),
      ('Sam', 'Yes, I have.', True, 'Si la respuesta es sí: <b>Yes, I have.</b>'),
      ('Grace', 'Have you ever touched a snake?', False, 'Otra pregunta con el mismo molde.'),
      ('Sam', "No, I haven't.", True, "Si es no: <b>No, I haven't.</b>"),
      ('Sam', 'I have never touched one.', True, 'También podés decirlo con <b>never</b>, sin not.')),
   RESP(([('Amy', 'Have you ever ridden a camel?')], 'Nunca lo hiciste.', ["No, I haven't.", "No, I didn't ever.", 'No, I am not.'], 'Se repite el auxiliar de la pregunta.'),
        ([('Jack', 'Have you ever seen snow?')], 'Sí, lo viste.', ['Yes, I have.', 'Yes, I did have.', 'Yes, I am.'], 'Mirá cómo empieza la pregunta.'),
        ([('Leah', 'Have you ever cooked rice?')], 'Querés decir que nunca lo cocinaste.', ['I have never cooked it.', "I haven't never cooked it.", 'I never have cook it.'], 'Never ya es negativo.'),
        ([('Max', 'Has your brother ever flown?')], 'Contestá que sí sobre tu hermano.', ['Yes, he has.', 'Yes, he have.', 'Yes, he does.'], 'Con he va has.')),
   ('Ever', 'Ever significa alguna vez y se usa en las preguntas para saber si una persona vivió una experiencia en cualquier momento de su vida.'),
   'La pregunta empieza con have o has, sigue la persona, después ever y por último el participio. Para contestar alcanza con una respuesta corta, y si querés seguir la charla podés sumar un dato.',
   ['Have + persona + ever + participio?', 'Yes, I have. / No, I have not.', 'Never se usa sin agregar not.']),
 T('Participios para tus experiencias',
   PAL(('🍣', 'eaten', 'comido', '<b>Eaten</b> es el participio de eat.'),
       ('👀', 'seen', 'visto', '<b>Seen</b> viene de see.'),
       ('✈️', 'flown', 'volado', '<b>Flown</b> viene de fly.'),
       ('🐴', 'ridden', 'montado', '<b>Ridden</b> viene de ride.'),
       ('🏊', 'swum', 'nadado', '<b>Swum</b> viene de swim.'),
       ('🎤', 'sung', 'cantado', '<b>Sung</b> viene de sing.')),
   unir('Uní cada verbo con su participio.', [['eat', 'eaten'], ['fly', 'flown'], ['swim', 'swum']], [['see', 'seen'], ['ride', 'ridden'], ['sing', 'sung']]),
   ('Participio de experiencia', 'Para hablar de experiencias necesitás el participio del verbo, que es la forma que aparece después de have, has, ever o never.'),
   'Los verbos de acciones que se suelen contar, como comer, ver, volar o nadar, son irregulares. Conviene aprenderlos de a pares, la forma base junto con el participio, y decirlos en voz alta.',
   ['eat → eaten, see → seen.', 'fly → flown, ride → ridden.', 'swim → swum, sing → sung.']),
 T('Armar un perfil',
   m('lectura_en', texto=["Ruby's profile", "Hi, I'm Ruby and I'm <s>thirteen</s>. I have visited a <g>lighthouse</g> and I have swum in a <g>lake</g>. I have never been on a <g>plane</g>. I visited the lighthouse in <s>2023</s>.", 'las experiencias de una chica', [['When did Ruby visit the lighthouse?', '2023']]], glosario={'lighthouse': 'faro', 'lake': 'lago', 'plane': 'avión'}),
   eleg('Elegí la oración que corresponde a cada parte del perfil.', [
     ('La presentación.', ["Hi, I'm Oscar.", 'I have never skied.', 'I went there in 2021.'], 'Es el saludo con el nombre.'),
     ('Una experiencia sin fecha.', ['I have seen a waterfall.', "Hi, I'm Oscar.", 'I saw it last May.'], 'Usa have.'),
     ('Algo que nunca hiciste.', ['I have never skied.', 'I have skied twice.', 'I skied yesterday.'], 'Buscá never.'),
     ('Un detalle con fecha.', ['I went there in 2021.', 'I have been there.', 'I have never gone.'], 'Tiene un año.')]),
   ('Perfil de experiencias', 'Un perfil de experiencias es un texto corto donde te presentás, contás cosas que viviste, aclarás algo que nunca hiciste y sumás algún detalle.'),
   'Cada parte usa la forma que le conviene. La presentación va en presente, las experiencias y lo que nunca hiciste en present perfect, y el detalle que tiene una fecha concreta en past simple.',
   ["Presentación: Hi, I'm...", 'Experiencias: I have... / I have never...', 'Detalle con fecha: I went there in...'])],
 'recuerda': [
  R('Ever', 'En las preguntas, ever significa alguna vez y va delante del participio.', 'Have you ever skied?'),
  R('Respuesta corta', 'La respuesta corta repite have o has según la persona.', 'Yes, I have.'),
  R('Never', 'La palabra never significa nunca y no se combina con la palabra not.', 'I have never skied.'),
  R('Perfil', 'Un perfil combina una presentación, varias experiencias y algún detalle que tiene fecha.', "Hi, I'm Oscar.")]}

# ---------- ACTIVIDADES M3 ----------
def AB(q, ayuda, ref, expl): return {"t": "keywords", "p": q, "o": {"ayuda": ayuda}, "r": ref, "e": expl, "n": "aplicar"}
def HAB(frase): return {"t": "short_answer", "p": "[[hablar:%s]] Escuchá la oración con atención y después decila en voz alta." % frase, "r": {"acepta": [frase, frase.rstrip('.?'), frase.rstrip('.?').lower()]}, "e": "Escuchá y repetí: %s" % frase, "n": "aplicar"}

A3 = {
'1': [
 SA('[[audio:My dad used to collect coins.]] Escuchá y escribí la oración completa.', ['My dad used to collect coins.', 'My dad used to collect coins', 'my dad used to collect coins'], 'Used to + verbo base: collect.'),
 LIN('[[error]] Felix escribió sobre su infancia. Leé y tocá la oración que está mal armada.', ['I used to sleep with a lamp on.', 'My sister used to bite her nails.', 'We used to went to the square.', "I didn't use to like cheese."], [2], 'Después de used to va el verbo base: used to go.'),
 FB('Completá la pregunta sobre la infancia de otra persona: Did you ___ to have a nickname?', [['use']], 'En la pregunta, used pierde la d.'),
 MC('Nora antes le tenía miedo a los perros y hoy tiene dos. ¿Qué oración lo cuenta bien?', ['Nora used to be afraid of dogs.', 'Nora is afraid of dogs.', 'Nora used to afraid dogs.'], 'Nora used to be afraid of dogs.', 'Era una situación que ya cambió.', 'analizar') ],
'2': [
 UNI('[[memorama]] Uní cada comienzo con el final que tiene sentido.', [('As a baby, I used to', 'cry at night.'), ('In 2019 my family', 'bought a tent.'), ('Last Monday I', 'missed the bus.'), ('Did you use to', 'have a pet?')], 'Used to va con costumbres; las fechas, con past simple.', 'analizar'),
 LIN('[[error]] Leé la historia de Felix y tocá la oración que usa mal el tiempo verbal.', ['I used to walk to my old school.', 'Yesterday I used to find a coin.', 'We moved in 2022.', 'My bedroom used to be blue.'], [1], 'Yesterday marca un momento: Yesterday I found a coin.'),
 ORD('[[etapas]] Ordená la historia del cambio, de lo primero a lo último.', ['Nora used to be a bad cook.', 'Last winter she took a cooking class.', 'She practised every weekend after that.', 'Now she makes great soup.'], 'Antes, el hecho que cambió todo y el presente.', 'analizar'),
 FB('Completá con el verbo start en pasado simple: I ___ judo in 2021, and I still practise it.', [['started']], 'Hay un año: past simple.') ],
'3': [
 AB('[[describir:🪁 🌳 👧 😄]] Describí en inglés este recuerdo: cómo era la nena y a qué solía jugar.', 'Escribí o decí dos oraciones.', 'Dos oraciones en inglés en pasado: cómo era la nena con was y qué solía hacer con used to.', 'Ejemplo: She was happy. She used to fly a kite.'),
 UNI('[[memorama]] Uní cada pregunta sobre la infancia con su respuesta.', [('What was your favourite game?', 'Hide and seek.'), ('Were you a noisy kid?', 'Yes, I was.'), ('Where did you use to play?', 'In the backyard.'), ('Who did you play with?', 'With my cousins.')], 'Cada pregunta pide un dato distinto.', 'analizar'),
 CLA('¿Con was o con were? Repartí los comienzos de oración.', ['was', 'were'], [('My favourite puzzle ...', 'was'), ('My marbles ...', 'were'), ('I ...', 'was'), ('My friends and I ...', 'were')], 'Uno solo lleva was; varios, were.'),
 MC('Querés empezar a contarle a un amigo algo lindo de cuando eras chico. ¿Cómo arrancás?', ['I remember my first bike.', 'I will remember my bike.', 'I remember to buy a bike.'], 'I remember my first bike.', 'I remember + cosa sirve para abrir un recuerdo.') ],
'4': [
 HAB('People used to write letters.'),
 MS('[[sopa]] Encontrá en la sopa de letras las palabras en inglés para barrilete, cámara, cinta y radio.', ['KITE', 'CAMERA', 'TAPE', 'RADIO'], ['KITE', 'CAMERA', 'TAPE', 'RADIO'], 'Kite, camera, tape y radio.', 'aplicar'),
 ORD('Ordená las palabras para contar qué hacía la gente con el teléfono fijo.', ['People', 'used to', 'call', 'from', 'home.'], 'People + used to + verbo base.'),
 MC('Un cartel de museo dice: «People used to type on it. It made a loud noise.» ¿Qué se exhibe al lado?', ['A typewriter', 'A film camera', 'A video tape'], 'A typewriter', 'Type es escribir en un teclado.', 'analizar') ],
'5': [
 AB('[[entrevista:What did you use to play?|Were you a shy kid?]] Contestá las dos preguntas sobre tu infancia.', 'Podés hablar o escribir.', 'Respuestas en inglés sobre la infancia: a qué solía jugar (I used to play...) y si era tímido (Yes, I was / No, I was not).', 'Usá used to y was.'),
 AB('[[dialogo:A: Did you use to live here?|B|A: When did you move?|B]] Contestá como si te hubieras mudado.', 'Contestá con oraciones completas.', 'Respuestas en inglés: si solía vivir ahí (con did o used to) y cuándo se mudó, en past simple.', 'Primero la costumbre y después el hecho con fecha.'),
 CLA('[[audio:I used to ride a pony. I fell off in 2020.]] Escuchá y después repartí: ¿costumbre o hecho de una sola vez?', ['Costumbre', 'Una vez'], [('I used to ride a pony.', 'Costumbre'), ('I fell off in 2020.', 'Una vez'), ('We used to sing in the car.', 'Costumbre'), ('Our car broke down on Sunday.', 'Una vez')], 'La fecha o el momento marcan el hecho único.', 'analizar'),
 FB('Completá la comparación de épocas: People used to buy tickets at the station. ___ they buy them online.', [['Now']], 'Now marca la parte actual.') ]}

E3 = [
 [1, SA('Completá la oración sobre una costumbre que ya no existe, escribiendo las dos palabras que faltan: My grandma ___ ___ knit.', ['used to'], 'Used to va delante del verbo base.')],
 [1, ORD('Ordená las palabras para formar una negación sobre la infancia.', ['I', "didn't", 'use to', 'like', 'onions.'], "Didn't + use to + verbo base.")],
 [1, LIN('Tocá la oración que está mal escrita.', ['He used to snore.', 'Did she used to dance?', 'We used to share a room.', "They didn't use to have a car."], [1], 'En la pregunta va use, sin d.', )],
 [2, CLA('¿Costumbre o hecho puntual?', ['Costumbre', 'Hecho puntual'], [('I used to suck my thumb.', 'Costumbre'), ('I lost a tooth on Friday.', 'Hecho puntual'), ('He used to cry a lot.', 'Costumbre'), ('He joined the choir in 2023.', 'Hecho puntual')], 'El momento concreto marca el hecho puntual.', 'analizar')],
 [2, MC('Contás que en 2021 tu familia adoptó un gato, una sola vez. ¿Cuál es correcta?', ['We adopted a cat in 2021.', 'We used to adopt a cat in 2021.', 'We use to adopt a cat in 2021.'], 'We adopted a cat in 2021.', 'Un hecho con fecha va en past simple.', 'analizar')],
 [2, KW('Contá en inglés algo que antes hacías y qué hecho lo cambió.', 'Usá used to y but.', [['used to'], ['but ', 'then ', 'last ', 'in ']], 2, 'Ejemplo: I used to hate dogs, but last year I got a puppy.')],
 [3, FB('Completá con el pasado de to be: When we were little, my room ___ full of toys.', [['was']], 'Room es una sola cosa: was.')],
 [3, UNI('Uní cada parte de un recuerdo con la oración que le corresponde.', [('Cuándo', 'When I was four'), ('Qué hacía', 'I used to hug a bear'), ('Cómo me sentía', 'I was very calm'), ('Para empezar', 'I remember my bear')], 'Cada parte aporta un dato distinto.', 'analizar')],
 [3, SA('Escribí en inglés la palabra para rompecabezas.', ['puzzle', 'a puzzle'], 'Rompecabezas es puzzle.')],
 [4, UNI('Uní cada aparato con lo que hacía la gente.', [('radio set', 'listen to the news'), ('typewriter', 'write reports'), ('landline phone', 'call a friend'), ('film camera', 'take holiday photos')], 'Cada aparato tenía su uso.')],
 [4, MS('¿Qué oraciones hablan de cómo se hacía algo ANTES?', ['People used to dial numbers.', 'We used to send postcards.', 'Now we send videos.', 'They read on tablets today.'], ['People used to dial numbers.', 'We used to send postcards.'], 'Used to señala el pasado.')],
 [4, ORD('Ordená la comparación entre antes y ahora.', ['People used to rent films.', 'Then the internet arrived.', 'Now they stream them.'], 'Antes, el cambio y el presente.', 'analizar')],
 [1, TF('En la oración «She used to played», el verbo está bien escrito.', 'Falso', 'Después de used to va el verbo base: used to play.', 'error')],
]

# ---------- ACTIVIDADES M4 ----------
A4 = {
'1': [
 SA('[[audio:I have known Felix since kindergarten.]] Escuchá y escribí la oración completa.', ['I have known Felix since kindergarten.', 'I have known Felix since kindergarten', 'i have known felix since kindergarten'], 'Have + participio: known. Since marca el comienzo.'),
 LIN('[[error]] Leé lo que escribió Nora y tocá la oración que usa mal for o since.', ['I have played chess for a year.', 'My dog has been ill since Friday.', 'We have lived here since six months.', 'He has had a cold for two days.'], [2], 'Six months es una cantidad: for six months.'),
 FB('Completá con have o has: My grandparents ___ been married for forty years.', [['have']], 'My grandparents son dos: have.'),
 MC('Es viernes. Felix empezó a sentirse mal el lunes y sigue igual. ¿Qué oración es correcta?', ['He has felt ill since Monday.', 'He has felt ill for Monday.', 'He have felt ill since Monday.'], 'He has felt ill since Monday.', 'Monday es el punto de partida y con he va has.', 'analizar') ],
'2': [
 UNI('[[memorama]] Uní cada situación con la oración que la describe.', [('Mum is back from the bank.', 'She has been to the bank.'), ('Mum is still at the bank.', 'She has gone to the bank.'), ('I know Jujuy.', 'I have been to Jujuy.'), ('My brothers are out at the pool.', 'They have gone to the pool.')], 'Been: ya volvió. Gone: sigue allá.', 'analizar'),
 LIN('[[error]] Nora está al teléfono con vos. Leé y tocá la oración que no tiene sentido.', ['My dad has gone to the market.', 'I have been to the zoo twice.', "I can't talk with you: I have gone to Peru.", 'My sister has been to Brazil once.'], [2], 'Si está hablando con vos, no se fue: no puede decir eso de sí misma.'),
 AB('[[dialogo:A: Where is your friend today?|B|A: Have you been there too?|B]] Tu amigo se fue al cine y sigue allá.', 'Contestá con oraciones completas.', 'Respuestas en inglés: que su amigo se fue al cine (has gone to the cinema) y si él mismo estuvo ahí (Yes, I have been / No, I have not).', 'Usá gone para quien no está y been para tu experiencia.'),
 MC('Querés contar que fuiste dos veces a un parque de agua y ya volviste. ¿Qué decís?', ['I have been to a water park twice.', 'I have gone to a water park twice.', 'I have been a water park two time.'], 'I have been to a water park twice.', 'Been to + lugar + twice.') ],
'3': [
 CLA('[[audio:I have never baked a cake. I made cookies yesterday.]] Escuchá y repartí las oraciones según el tiempo verbal.', ['Present perfect', 'Past simple'], [('I have never baked a cake.', 'Present perfect'), ('I made cookies yesterday.', 'Past simple'), ('She has seen a shooting star.', 'Present perfect'), ('He broke a glass last night.', 'Past simple')], 'Sin fecha: perfect. Con momento: past.', 'analizar'),
 LIN('[[error]] Felix mandó este mensaje. Leé y tocá la oración que tiene mal el tiempo verbal.', ['I have tried skating.', 'I have bought new skates yesterday.', 'I fell twice on Sunday.', 'Have you ever skated?'], [1], 'Con yesterday va past simple: I bought new skates yesterday.'),
 AB('[[entrevista:Have you ever planted a tree?|When did you do it?]] Contestá las dos preguntas. Podés inventar.', 'Podés hablar o escribir.', 'Primera respuesta corta con have (Yes, I have / No, I have not) y segunda en past simple con un momento, o una explicación de que nunca lo hizo.', 'La primera usa have; la segunda, past simple.'),
 FB('Completá la pregunta que pide el momento exacto: When ___ you visit the aquarium?', [['did']], 'When pide un momento: se arma con did.') ],
'4': [
 HAB('Have you ever seen a rainbow?'),
 UNI('[[memorama]] Uní cada verbo con el participio que le corresponde.', [('take', 'taken'), ('write', 'written'), ('drive', 'driven'), ('sleep', 'slept')], 'Son participios irregulares.'),
 MC('Nora nunca probó el mango. ¿Qué oración lo dice correctamente en su perfil?', ['I have never tried mango.', "I haven't never tried mango.", 'I never have try mango.'], 'I have never tried mango.', 'Never ya es negativo y va con el participio.', 'error'),
 ORD('[[etapas]] Ordená las partes de un perfil, de la presentación al detalle final.', ["Hi, I'm Nora.", 'I have been to a farm.', 'I have never milked a cow.', 'I went to that farm last spring.'], 'Presentación, experiencia, lo que nunca hizo y detalle.', 'analizar') ],
'5': [
 AB('[[describir:✈️ ❌ 🏔️ ✅ 👦]] Este chico nunca voló y sí estuvo en la montaña. Contalo en inglés.', 'Escribí o decí dos oraciones.', 'Dos oraciones en inglés en present perfect: que nunca voló (He has never flown) y que estuvo en la montaña (He has been to the mountains).', 'Ejemplo: He has never flown. He has been to the mountains.'),
 {"t": "fill_blank", "p": "[[secuencia]] Completá las tres formas de los verbos: go → went → ___ → eat → ate → ___", "r": {"huecos": [["gone", "been"], ["eaten"]]}, "e": "Go, went, gone. Eat, ate, eaten.", "n": "aplicar"},
 CLA('Repartí cada expresión según con qué palabra se usa al hablar de cuánto hace.', ['for', 'since'], [('an hour', 'for'), ('breakfast', 'since'), ('five weeks', 'for'), ('I was ten', 'since')], 'Cantidad: for. Punto de partida: since.'),
 MC('Leé: «Dad has gone to the garage. Mum has been to the garage.» ¿Quién está ahora en el taller?', ['Dad', 'Mum', 'Dad and Mum'], 'Dad', 'Gone: todavía está allá.', 'analizar') ]}

E4 = [
 [1, FB('Completá la oración con have o has: Our neighbour ___ grown tomatoes for years.', [['has']], 'Our neighbour es una sola persona: has.')],
 [1, ORD('Ordená la oración que dice desde cuándo.', ['She', 'has', 'worn', 'glasses', 'since', 'April.'], 'Has + participio + since.')],
 [1, CLA('¿For o since?', ['for', 'since'], [('twenty minutes', 'for'), ('Tuesday', 'since'), ('a long weekend', 'for'), ('my birthday', 'since')], 'Cantidad o punto de partida.', 'analizar')],
 [2, SA('Escribí la palabra que falta (been o gone): The shop is closed. The owner has ___ home and she is there now.', ['gone'], 'Se fue y sigue allá: gone.')],
 [2, UNI('Uní cada expresión con su significado.', [('once', 'una vez'), ('twice', 'dos veces'), ('three times', 'tres veces'), ('How many times?', '¿Cuántas veces?')], 'Sirven para contar viajes.')],
 [2, MC('Tu prima está sentada con vos y cuenta un viaje a Mendoza que ya terminó. ¿Qué dice?', ['I have been to Mendoza.', 'I have gone to Mendoza.', 'I am gone to Mendoza.'], 'I have been to Mendoza.', 'Ya volvió: been.', 'analizar')],
 [3, LIN('Tocá la oración que tiene un error.', ['I have seen that film.', 'She has lost her ticket last week.', 'We went there two years ago.', 'Have you ever danced tango?'], [1], 'Con last week va past simple: She lost her ticket last week.')],
 [3, CLA('¿Con qué tiempo suele ir cada expresión?', ['Present perfect', 'Past simple'], [('just now, already', 'Present perfect'), ('an hour ago', 'Past simple'), ('ever', 'Present perfect'), ('last night', 'Past simple')], 'Ago y last señalan un momento cerrado.', 'analizar')],
 [3, SA('Escribí en pasado simple la forma de see para completar: I ___ a fox last night.', ['saw'], 'Last night pide past simple.')],
 [4, ORD('Ordená las palabras para preguntar por una experiencia.', ['Have', 'you', 'ever', 'swum', 'in', 'a river?'], 'Have + you + ever + participio.')],
 [4, KW('Escribí en inglés una experiencia que viviste y algo que nunca hiciste.', 'Dos oraciones con have.', [['i have', "i've"], ['never']], 2, "Ejemplo: I have visited a castle. I have never skied.")],
 [4, SA('Escribí el participio de ride.', ['ridden'], 'Ride, rode, ridden.')],
 [4, TF('En la respuesta «No, I have never not flown» las negaciones están bien usadas.', 'Falso', 'Never ya es negativo: no se agrega not.', 'error')],
]

if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
    for n, (L, A, E) in {3: (L3, A3, E3), 4: (L4, A4, E4)}.items():
        guardar('contenido/ingles-1/mision-%d/mision-%d.json' % (n, n), L, ajustes=ajustar(L, A, E))
