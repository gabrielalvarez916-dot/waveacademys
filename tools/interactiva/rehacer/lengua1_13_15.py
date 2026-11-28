# Lengua y Literatura I · Misiones 13, 14 y 15: lección (ejemplo y práctica por pantalla), actividades, generales y examen.
# Las clases animadas NO se tocan. La carpeta que ya tenía cada nivel se mantiene.
import sys, os, json, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.dirname(__file__))
from armar import *
from lengua1_1_2 import MC, TF, ORD, UNI, CLA, TAP, MS, SA, KW, FB, ODD
RAIZ = os.path.join(os.path.dirname(__file__), '..', '..', '..')
def TOK(p, sol, extra, e, n='aplicar'):
    f = sol + extra
    return {"t": "tokens", "p": p, "o": {"fichas": f[1::2] + f[0::2]}, "r": {"soluciones": [sol]}, "e": e, "n": n}

# =====================================================================================================
# MISIÓN 13 · Argumentar una opinión
# =====================================================================================================
L13 = {
 '1': {'temas': [
  T('Un hecho se puede comprobar',
    m('marcar', rotulo='Caso', items=[
      {'nombre': 'La pileta', 'texto': '{{La pileta del club mide 25 metros.|Es un <b>hecho</b>: se puede medir con una cinta.}} {{Es la más linda de la ciudad.|Es una <b>opinión</b>: cada persona puede pensar distinto.}}', 'inicio': 'Probamos cada oración con la misma pregunta: ¿cómo lo comprobaría?', 'cierre': 'La primera se verifica; la segunda se defiende con razones.'},
      {'nombre': 'La película', 'texto': '{{La película dura una hora y cuarenta.|Un <b>hecho</b>: alcanza con mirar el reloj.}} {{El final decepciona a cualquiera.|Una <b>opinión</b>: otra persona puede haberlo disfrutado.}}', 'cierre': 'Que algo suene muy seguro no lo convierte en hecho.'}]),
    m('clasificar_x', consigna='¿Se puede comprobar o es un punto de vista?', cajas=['Hecho', 'Opinión'], cuantos=6, items=[
      ['El kiosco de la escuela cierra al mediodía.', 0], ['El puente tiene tres arcos de piedra.', 0], ['Mi equipo entrena dos veces por semana.', 0], ['La biblioteca presta hasta dos libros por persona.', 0],
      ['Los gatos son mejores mascotas que los perros.', 1], ['El uniforme nuevo queda horrible.', 1], ['La matemática es la materia más entretenida.', 1], ['Esa plaza debería tener juegos más divertidos.', 1]]),
    ('Hecho y opinión', 'Un hecho es algo que cualquiera puede verificar; una opinión expresa lo que alguien piensa, siente o valora.'),
    'Para distinguirlos conviene preguntarse cómo se podría comprobar la oración: midiendo, contando, observando o consultando una fuente confiable. Un hecho puede resultar falso al revisarlo, pero igual se puede revisar.',
    ['Hecho: admite una prueba que otros pueden repetir.', 'Opinión: se sostiene con razones, no con mediciones.']),
  T('Las marcas que delatan una opinión',
    m('capas', items=[
      {'nombre': 'El festival', 'texto': '{{Me parece que|verbo de opinión|Un <b>verbo de opinión</b> anuncia que habla alguien con su punto de vista.}} el festival de este año fue {{maravilloso|adjetivo que valora|Un <b>adjetivo que valora</b>: califica según el gusto de quien habla.}} y que {{absolutamente nadie|exageración|Una <b>exageración</b>: afirma algo total que es difícil de sostener.}} quería volver a su casa.', 'inicio': 'Buscamos las palabras que muestran la mirada de quien escribe.', 'cierre': 'Sin esas marcas quedaría solo lo que se puede comprobar: hubo un festival.'},
      {'nombre': 'La cancha', 'texto': '{{Creo que|verbo de opinión|Anuncia una postura personal.}} arreglar la cancha es {{urgente|adjetivo que valora|Otra persona podría considerar que puede esperar.}} porque {{siempre, sin excepción,|exageración|Habría que comprobar que pasa todas las veces.}} termina inundada.'}]),
    m('marcar_x', consigna='Tocá las palabras que muestran la opinión de quien habla.', items=[
      {'cons': 'Comentario sobre un recital.', 'texto': '[[Considero|1]] [[que|0]] [[el|0]] [[recital|0]] [[del|0]] [[sábado|0]] [[fue|0]] [[espectacular.|1]]'},
      {'cons': 'Comentario sobre el transporte.', 'texto': '[[El|0]] [[colectivo|0]] [[pasa|0]] [[cada|0]] [[hora,|0]] [[algo|0]] [[vergonzoso.|1]]'},
      {'cons': 'Comentario sobre una comida.', 'texto': '[[Pienso|1]] [[que|0]] [[las|0]] [[empanadas|0]] [[del|0]] [[puesto|0]] [[son|0]] [[riquísimas.|1]]'}]),
    ('Marcas de subjetividad', 'Las marcas de subjetividad son palabras que dejan ver la mirada, el gusto o el juicio de la persona que habla.'),
    'Aparecen como verbos que anuncian una postura, adjetivos que califican o palabras que exageran. Encontrarlas ayuda a leer con atención, aunque una opinión también puede escribirse sin ninguna de ellas.',
    ['Verbos de opinión: creo, considero, me parece.', 'Adjetivos que valoran: injusto, brillante, vergonzoso.', 'Exageraciones: siempre, jamás, absolutamente nadie.']),
  T('Cuando una oración mezcla las dos cosas',
    m('transformar', rotulo='Oración', items=[
      {'nombre': 'El mural', 'antes': 'El increíble mural, pintado por alumnos de tercero, ocupa toda la pared del patio.', 'pasos': [
        {'v': '{{El mural fue pintado por alumnos de tercero.}}', 'txt': 'Primer hecho: se puede confirmar preguntando quién lo pintó.'},
        {'v': 'El mural fue pintado por alumnos de tercero. {{Ocupa toda la pared del patio.}}', 'txt': 'Segundo hecho: basta con ir a mirarlo.'},
        {'v': 'Hechos: lo pintaron alumnos de tercero y ocupa la pared. {{Opinión: el mural es increíble.}}', 'txt': 'Lo que valora queda aparte.'}], 'cierre': 'Separar las partes permite saber qué verificar y qué discutir.'}]),
    m('elegir_x', consigna='Elegí la parte de la oración que corresponde.', items=[
      {'cons': '«La aburrida reunión empezó a las siete.» ¿Cuál es la parte de opinión?', 'ops': ['que fue aburrida', 'que hubo una reunión', 'que empezó a las siete'], 'ayuda': 'Buscá la palabra que valora.'},
      {'cons': '«El club, que tiene dos canchas, organiza torneos geniales.» ¿Cuál es un hecho?', 'ops': ['que el club tiene dos canchas', 'que los torneos son geniales', 'que conviene anotarse ya'], 'ayuda': 'Elegí lo que se puede contar o ver.'},
      {'cons': '«Mi hermana, que cumplió quince, tiene un gusto musical espantoso.» ¿Qué se puede discutir con razones?', 'ops': ['que su gusto es espantoso', 'que cumplió quince', 'que es mi hermana'], 'ayuda': 'Lo discutible depende de quién lo mire.'}]),
    ('Oraciones mezcladas', 'Muchas oraciones juntan información comprobable con una valoración, y conviene separar las dos partes antes de aceptarlas.'),
    'Cuando la valoración viaja pegada a un dato verdadero, el lector puede aceptar todo junto sin darse cuenta. Pasa muy seguido en las publicidades, en las redes sociales y en las conversaciones de todos los días.',
    ['Primero se extrae lo que se puede verificar.', 'Después se identifica lo que alguien valora.'])],
  'recuerda': [
    R('Hecho', 'Es algo que se puede verificar midiendo, observando o consultando una fuente.', 'La pileta mide 25 metros'),
    R('Opinión', 'Expresa lo que una persona piensa, siente o valora sobre un tema.', 'La pileta es la más linda'),
    R('Marca de subjetividad', 'Es una palabra que deja ver el juicio o el gusto de quien habla.', 'me parece, maravilloso, jamás'),
    R('Oración mezclada', 'Junta en la misma frase información comprobable y una valoración personal.', 'El increíble mural ocupa la pared')]},
 '2': {'temas': [
  T('Premisas y conclusión',
    m('argumento'),
    m('argumento_x'),
    ('Argumento', 'Un argumento es un grupo de oraciones en el que algunas dan razones para que se acepte otra.'),
    'Las razones se llaman premisas y la idea que se quiere demostrar se llama conclusión. En un texto de opinión, esa idea central recibe el nombre de tesis. No siempre aparece al final del texto.',
    ['Premisa: razón que sirve de apoyo.', 'Conclusión: lo que se quiere demostrar.', 'Los conectores como «porque» ayudan a encontrarlas.']),
  T('Distintos tipos de apoyo',
    m('esquema', items=[
      {'nombre': 'Huerta escolar', 'raiz': 'Tesis: la escuela debería tener una huerta', 'ramas': [
        ['Ejemplo', ['en la escuela del barrio vecino ya cosechan lechuga'], 'Un <b>ejemplo</b> muestra un caso concreto.'],
        ['Dato', ['en la encuesta del curso, 19 de 26 quieren participar'], 'Un <b>dato</b> aporta cantidades que se pueden revisar.'],
        ['Autoridad', ['una ingeniera agrónoma lo recomienda para aprender ciencias'], 'La <b>autoridad</b> es alguien que sabe del tema.'],
        ['Causa y efecto', ['si cuidamos plantas, entendemos mejor cómo crecen'], 'La <b>causa y efecto</b> explica qué se consigue y por qué.']], 'cierre': 'Combinar apoyos distintos hace más fuerte la tesis.'}]),
    m('unir_x', consigna='Tesis: «Conviene ir a la escuela en bicicleta». Uní cada apoyo con su tipo.', items=[
      {'pares': [['Ejemplo', 'mi vecina va pedaleando y llega puntual'], ['Dato', 'de mi casa son 2 kilómetros, unos diez minutos'], ['Autoridad', 'la médica del centro de salud aconseja moverse a diario'], ['Causa y efecto', 'si pedaleamos más, hacemos ejercicio sin buscar otro horario']]}]),
    ('Tipos de argumentos', 'Los argumentos se distinguen por la clase de apoyo que usan para sostener la misma idea principal.'),
    'No todos pesan igual en cualquier situación. Un caso personal muestra cómo es algo, pero no alcanza para hablar de todos. Una cifra necesita decir de dónde salió, y un especialista debe saber de ese tema.',
    ['Ejemplo y dato: muestran casos y cantidades.', 'Autoridad: recurre a quien conoce el tema.', 'Causa y efecto: explica una consecuencia.']),
  T('El párrafo argumentativo',
    m('oracion', items=[
      {'nombre': 'La merienda', 'partes': [['La escuela debería ofrecer fruta en los recreos.', 'Tesis', 'La <b>tesis</b> dice qué se defiende.'], ['Porque comer algo liviano ayuda a llegar con energía a la última hora.', 'Argumento', 'El <b>argumento</b> da la razón.'], ['Por ejemplo, el día de la feria saludable nos costó menos concentrarnos.', 'Ejemplo', 'El <b>ejemplo</b> acerca la razón a un caso.'], ['Por eso vale la pena sumar fruta al kiosco.', 'Cierre', 'El <b>cierre</b> retoma la tesis con otras palabras.']], 'cierre': 'Cada oración cumple una función distinta.'}]),
    m('ordenar_x', consigna='Armá el párrafo: tesis, argumento, ejemplo y cierre.', items=[
      {'lista': ['El patio necesita un sector con sombra.', 'Porque al mediodía el sol vuelve difícil quedarse afuera.', 'Por ejemplo, la semana pasada varios pasaron el recreo en el pasillo.', 'Por eso conviene plantar árboles o poner un techo.']},
      {'lista': ['Sería bueno que el curso tuviera una cartelera propia.', 'Porque así los avisos no se pierden entre mensajes.', 'Por ejemplo, el cambio de horario de gimnasia no lo vimos varios.', 'En conclusión, una cartelera nos ayudaría a organizarnos.']}]),
    ('Párrafo argumentativo', 'Un párrafo argumentativo presenta una tesis, la apoya con razones y casos, y termina retomando la idea principal.'),
    'Los conectores muestran qué función cumple cada oración y guían a quien lee. El cierre no copia la tesis palabra por palabra: la vuelve a decir y puede sumar una propuesta.',
    ['Argumento: porque, ya que, además.', 'Ejemplo: por ejemplo, es el caso de.', 'Cierre: por eso, en conclusión.'])],
  'recuerda': [
    R('Premisa', 'Es una razón que se presenta para que el lector acepte la conclusión.', 'porque al mediodía no hay sombra'),
    R('Tesis', 'Es la idea principal que la persona quiere defender en su texto argumentativo.', 'El patio necesita sombra'),
    R('Argumento de autoridad', 'Se apoya en lo que afirma alguien que conoce bien ese tema.', 'una médica aconseja moverse a diario'),
    R('Cierre', 'Retoma la tesis con otras palabras y puede agregar una propuesta concreta.', 'Por eso conviene poner un techo')]},
 '3': {'temas': [
  T('Una carta que lee mucha gente',
    m('formato', items=[
      {'tipo': 'una carta de lectores', 'partes': [
        ['Título', 'Una senda segura frente a la escuela', 'text-align:center;font-weight:700', 'El <b>título</b> adelanta el tema en pocas palabras.'],
        ['Saludo', 'Señora directora del diario:', '', 'Se saluda a quien dirige el medio, aunque el mensaje es para todos los lectores.'],
        ['Motivo y tesis', 'Escribo porque cruzar la avenida a la salida es peligroso y hace falta una senda peatonal.', '', 'En las primeras líneas se entiende <b>de qué habla</b> y <b>qué opina</b>.'],
        ['Argumentos', 'Salimos más de cien chicos a la misma hora y los autos no tienen dónde frenar.', '', 'Las <b>razones</b> se apoyan en lo que otros pueden comprobar.'],
        ['Pedido', 'Les pido a las autoridades que la pinten antes de que empiecen las lluvias.', '', 'El <b>cierre</b> propone algo concreto.'],
        ['Firma', 'Julián Pereyra, vecino de Luján', 'text-align:right', 'La <b>firma con la localidad</b> muestra quién se hace cargo.']]}]),
    m('elegir_x', consigna='Decidí qué conviene en una carta de lectores.', items=[
      {'cons': 'Querés responder una nota que salió en el diario. ¿Qué conviene decir al empezar?', 'ops': ['A qué nota respondés y qué pensás de ella', 'Cómo estás y qué hiciste esta semana', 'Todos los datos que juntaste, sin explicar para qué'], 'ayuda': 'El lector necesita ubicarse enseguida.'},
      {'cons': '¿Para quién se escribe, en el fondo, una carta de lectores?', 'ops': ['Para las personas que leen ese medio', 'Solo para un amigo cercano', 'Para guardarla sin que nadie la vea'], 'ayuda': 'Se publica para que muchos la lean.'},
      {'cons': '¿Qué título orienta mejor al lector?', 'ops': ['Faltan cestos en la costanera', 'Algo que quería contarles', 'Carta número dos'], 'ayuda': 'El título tiene que adelantar el tema.'}]),
    ('Carta de lectores', 'La carta de lectores es un texto breve y público en el que alguien opina sobre un tema o responde una nota.'),
    'Comparte partes con otras cartas formales, pero cambia el destinatario real: la lee la comunidad. Por eso explica el problema para quien no lo conoce y lleva un título que lo anuncia.',
    ['Se publica en un diario, una revista o un sitio.', 'Presenta pronto el tema y la postura.', 'Va firmada con nombre y localidad.']),
  T('Del enojo al reclamo con razones',
    m('transformar', rotulo='Borrador', items=[
      {'nombre': 'La plaza', 'antes': '¡Es una VERGÜENZA cómo está la plaza! A nadie del municipio le importa nada.', 'pasos': [
        {'v': '{{En la plaza San Martín hay dos hamacas rotas desde hace un mes.}} A nadie del municipio le importa nada.', 'txt': 'El grito se cambia por el problema concreto: qué, dónde y desde cuándo.'},
        {'v': 'En la plaza San Martín hay dos hamacas rotas desde hace un mes. {{Los chicos igual intentan usarlas y pueden lastimarse.}}', 'txt': 'La acusación general se reemplaza por una razón.'},
        {'v': 'En la plaza San Martín hay dos hamacas rotas desde hace un mes. Los chicos igual intentan usarlas y pueden lastimarse. {{Pido que las reparen o que las retiren mientras tanto.}}', 'txt': 'Se cierra con un pedido que se puede cumplir.'}], 'cierre': 'La carta sigue siendo firme, pero ahora se puede tomar en serio.'}]),
    m('marcar_x', consigna='Tocá las expresiones que habría que cambiar antes de publicar.', items=[
      {'cons': 'Borrador sobre los residuos.', 'texto': '[[En mi cuadra falta un contenedor.|0]] [[Los encargados son unos vagos.|1]] [[La basura queda en la vereda.|0]] [[¡¡Hagan algo, che!!|1]]'},
      {'cons': 'Borrador sobre el alumbrado.', 'texto': '[[Hay tres luces apagadas en mi calle.|0]] [[De noche cuesta ver los pozos.|0]] [[Se nota que no sirven para nada.|1]] [[Solicito que las revisen.|0]]'}]),
    ('Reclamo con razones', 'Un reclamo con razones describe el problema, explica por qué importa y pide una solución posible sin insultar a nadie.'),
    'El enojo puede ser el motivo para escribir, pero los insultos hacen que el lector discuta el tono y olvide el problema. Los datos de lugar y tiempo vuelven creíble el pedido.',
    ['Se describe: qué pasa, dónde y desde cuándo.', 'Se explica a quiénes afecta y cómo.', 'Se pide algo concreto y posible.']),
  T('Revisar antes de enviar',
    m('revision', items=[
      {'nombre': 'El borrador', 'borrador': 'Señor director: los horarios de la pileta municipal están mal. Deberían cambiarlos. Gracias.', 'criterios': [
        ['La postura se entiende al comienzo', True, 'dice que los horarios están mal'], ['Explica cuál es el problema', False, 'no dice qué horarios ni por qué'], ['Tiene al menos dos argumentos', False, 'no da ninguna razón'], ['El tono es respetuoso', True, 'no insulta'], ['Está firmada con localidad', False, 'falta quién la envía']],
        'final': 'Señor director: la pileta municipal abre solo de mañana y quienes vamos a la escuela en ese turno no podemos ir. Además, a la tarde hace más calor. Pido que sumen un horario después de las cinco. Abril Medina, Junín.'}]),
    m('clasificar_x', consigna='Revisión de una carta: ¿está lista o hay que corregir?', cajas=['Está bien', 'Hay que corregir'], cuantos=6, items=[
      ['La tesis aparece en las primeras líneas.', 0], ['Hay dos razones distintas.', 0], ['Termina con un pedido posible.', 0], ['El medio pide 150 palabras y tiene 140.', 0],
      ['No se sabe quién la escribe.', 1], ['Repite tres veces la misma razón.', 1], ['Usa abreviaturas de chat.', 1], ['El medio pide 150 palabras y tiene 400.', 1]]),
    ('Revisión de la carta', 'Revisar es releer el borrador con una lista de criterios para corregir lo que falta antes de enviarlo.'),
    'Los medios suelen poner un límite de extensión y pueden recortar o descartar lo que lo supera. Leer la carta en voz alta ayuda a notar frases confusas y razones repetidas.',
    ['Contenido: postura clara y razones distintas.', 'Forma: extensión pedida, firma y tono respetuoso.'])],
  'recuerda': [
    R('Carta de lectores', 'Es un texto breve que se publica para opinar ante la comunidad que lee.', 'un reclamo por la senda peatonal'),
    R('Título', 'Adelanta en pocas palabras el tema para que el lector se ubique enseguida.', 'Faltan cestos en la costanera'),
    R('Pedido concreto', 'Es una propuesta que las personas responsables podrían llevar a la práctica.', 'sumar un horario de tarde'),
    R('Extensión', 'Es el largo permitido por el medio, que puede recortar lo que se pase.', 'hasta 150 palabras')]},
 '4': {'temas': [
  T('Los pasos de una buena respuesta',
    m('oracion', items=[
      {'nombre': 'La tarea del finde', 'partes': [['Tenés razón en que descansar el fin de semana es importante.', 'Reconozco', 'Primero se <b>reconoce</b> algo valioso de la otra idea.'], ['Sin embargo, no creo que haya que eliminar toda la tarea.', 'Discrepo', 'Después se dice con claridad el <b>desacuerdo</b>.'], ['Porque leer un rato ayuda a no perder el hilo de lo trabajado.', 'Argumento', 'El desacuerdo se <b>justifica</b>.'], ['Una alternativa es dejar solo una lectura corta.', 'Propongo', 'La <b>propuesta</b> abre una salida.']]}]),
    m('armar_x', consigna='Armá la respuesta en orden. Sobra una ficha.', items=[
      {'cons': 'Opinión recibida: «El recreo largo es una pérdida de tiempo».', 'piezas': ['Es cierto que el tiempo de clase es valioso.', 'Pero no coincido con esa conclusión,', 'porque después de descansar cuesta menos prestar atención.', 'Se podría probar un mes y comparar.'], 'extra': ['Qué idea tan tonta la tuya.']},
      {'cons': 'Opinión recibida: «No hacen falta libros, está todo en internet».', 'piezas': ['Es verdad que en internet se encuentra mucho.', 'Aun así, no alcanza con eso,', 'porque no todo lo publicado está revisado.', 'Conviene combinar libros y sitios confiables.'], 'extra': ['Se ve que nunca leíste nada.']}]),
    ('Responder una opinión', 'Responder una opinión es dialogar con ella: reconocer lo valioso, explicar el desacuerdo con razones y proponer algo.'),
    'Empezar reconociendo muestra que se escuchó de verdad y vuelve más fácil que la otra persona atienda el desacuerdo. No hace falta reconocer algo con lo que no se está de acuerdo: se elige lo que sí es válido.',
    ['Reconocer, discrepar, argumentar y proponer.', 'Se discute la idea, nunca a quien la dice.']),
  T('Encontrar la falla de una razón',
    m('falacias'),
    m('falacias_x'),
    ('Falacia', 'Una falacia es un razonamiento que parece convincente, pero tiene una trampa y por eso no prueba lo que afirma.'),
    'Para contraargumentar hay que mirar si la razón del otro sostiene su conclusión. Puede apoyarse en muy pocos casos, deformar lo que alguien dijo o atacar a la persona en lugar de la idea.',
    ['Preguntá: ¿esta razón prueba lo que dice?', 'Nombrar la falla no alcanza: hay que explicarla.']),
  T('El conector que anuncia el desacuerdo',
    m('conectores', items=[
      {'relacion': 'oposición', 'a': 'Los videojuegos entretienen;', 'b': 'quitan horas de sueño si no hay un límite.', 'ok': ['sin embargo,', 'pero'], 'mal': ['por eso'], 'porque_mal': '«Por eso» diría que quitan sueño porque entretienen y borraría el contraste.'},
      {'relacion': 'concesión', 'a': '', 'b': 'la idea suena práctica, deja afuera a quienes no tienen celular.', 'ok': ['Aunque', 'Si bien'], 'mal': ['Porque'], 'porque_mal': '«Porque» presenta una causa y la frase queda sin sentido.'}]),
    m('completar_x', consigna='Elegí el conector que cumple la función pedida.', items=[
      {'texto': '[[Es cierto que/Por ejemplo,/Es decir,]] el comedor es chico, pero se puede organizar por turnos.', 'ayuda': 'Hace falta reconocer algo del otro.'},
      {'texto': 'Entiendo tu preocupación; [[no obstante,/por lo tanto,/además,]] la prueba duraría solo una semana.', 'ayuda': 'Hace falta marcar oposición.'},
      {'texto': 'Los dos horarios tienen problemas. [[Una alternativa es/Sin embargo,/Porque]] probar un horario intermedio.', 'ayuda': 'Hace falta proponer.'}]),
    ('Conectores para discrepar', 'Los conectores de oposición y de concesión muestran cómo se relaciona la respuesta con la idea que se está discutiendo.'),
    'La oposición pone dos ideas una frente a la otra. La concesión admite un obstáculo o un punto del otro, pero mantiene la propia postura. Elegir mal el conector puede decir lo contrario de lo que se quería.',
    ['Oposición: pero, sin embargo, no obstante.', 'Concesión: aunque, si bien.', 'Propuesta: por eso, una alternativa es.'])],
  'recuerda': [
    R('Reconocer', 'Es admitir con honestidad algo válido de la idea que se va a discutir.', 'Es cierto que cuesta organizarlo'),
    R('Contraargumento', 'Es una razón que muestra por qué el argumento de otra persona no alcanza.', 'dos casos no prueban nada general'),
    R('Falacia', 'Es un razonamiento con una trampa que no demuestra lo que afirma.', 'atacar a la persona'),
    R('Concesión', 'Admite un obstáculo o un punto ajeno sin abandonar la propia postura.', 'Aunque suena práctico, deja afuera a varios')]},
}

A13 = {
 '1': [
  CLA('Leé el aviso de la feria y separá lo que se puede comprobar de lo que es un punto de vista.', ['Se puede comprobar', 'Es un punto de vista'], [('La feria dura tres días', 'Se puede comprobar'), ('Hay doce puestos de artesanos', 'Se puede comprobar'), ('Los puestos de este año son preciosos', 'Es un punto de vista'), ('Ningún paseo del barrio es más divertido', 'Es un punto de vista')], 'Preguntate cómo se podría verificar cada oración.'),
  TAP('Tocá las palabras que muestran el juicio de quien escribió esta reseña.', ['La', 'serie', 'tiene', 'ocho', 'capítulos', 'fascinantes', 'y', 'un', 'final', 'decepcionante.'], [5, 9], '«Fascinantes» y «decepcionante» valoran; la cantidad de capítulos se puede contar.'),
  MC('En el grupo del curso, Nadia escribe: «Está comprobado: el equipo azul es el mejor, porque todos lo alientan». ¿Qué le responderías?', ['Es una opinión: que muchos alienten no comprueba que sea el mejor', 'Es un hecho, porque ella escribió que está comprobado', 'Es un hecho, porque muchas personas piensan lo mismo'], 'Es una opinión: que muchos alienten no comprueba que sea el mejor', 'Decir que algo está comprobado no lo comprueba.', 'error'),
  MC('«El moderno gimnasio de la escuela, inaugurado el año pasado, tiene dos vestuarios.» ¿Qué palabra de la oración agrega una valoración?', ['moderno', 'inaugurado', 'vestuarios'], 'moderno', 'La fecha y los vestuarios se verifican; «moderno» califica.', 'analizar')],
 '2': [
  CLA('[[argumento]] «Hay que ventilar el aula en cada recreo, porque el aire encerrado da sueño y además circulan menos los resfríos.» Armá el esquema.', ['Premisa', 'Conclusión'], [('Hay que ventilar el aula en cada recreo', 'Conclusión'), ('El aire encerrado da sueño', 'Premisa'), ('Con ventilación circulan menos los resfríos', 'Premisa')], 'La conclusión es lo que se quiere lograr; las premisas la apoyan.', 'analizar'),
  MC('Para pedir una biblioteca de aula, Bruno dice: «Una bibliotecaria con muchos años de experiencia explicó que tener libros a mano invita a leer». ¿Qué apoyo usa?', ['Autoridad', 'Ejemplo personal', 'Causa y efecto con cifras'], 'Autoridad', 'Recurre a alguien que conoce el tema.'),
  ORD('Ordená el párrafo para que quede: tesis, argumento, ejemplo y cierre.', ['El club debería abrir la cancha los domingos.', 'Porque muchos chicos solo tienen libre ese día.', 'Por ejemplo, en mi cuadra tres entrenan a escondidas en la vereda.', 'Por eso conviene probar con un horario de mañana.'], 'Los conectores muestran la función de cada oración.'),
  KW('Tesis: «El curso debería tener plantas en el aula». Escribí un argumento que empiece con «porque» y agregá un ejemplo.', 'Una razón con «porque» y un caso que empiece con «por ejemplo».', [['porque', 'ya que'], ['por ejemplo', 'como cuando', 'como pasa', 'es el caso']], 2, 'La razón explica por qué conviene y el ejemplo la acerca a un caso concreto.')],
 '3': [
  ORD('Vas a armar una carta de lectores sobre una parada de colectivo sin techo. Ordená sus partes.', ['Una parada que necesita techo', 'Señor director:', 'Escribo porque la parada de la calle Mitre no protege de la lluvia y hay que techarla.', 'Allí esperan jubilados y estudiantes, a veces más de veinte minutos.', 'Pido que incluyan la obra en el plan de este año.', 'Rocío Campos, Azul'], 'Título, saludo, tesis, argumento, pedido y firma.'),
  MC('Una vecina quiere que su carta sobre los ruidos nocturnos sea tomada en serio. ¿Qué comienzo conviene?', ['Escribo porque en mi cuadra hay música muy fuerte después de medianoche', 'Estoy harta de la gente maleducada que no deja dormir a nadie en esta ciudad', 'Hola, quería contarles un montón de cosas que me pasaron últimamente'], 'Escribo porque en mi cuadra hay música muy fuerte después de medianoche', 'Presenta el problema concreto y sin insultos.', 'analizar'),
  MS('«Señor director: la ciclovía está llena de pozos hace dos meses. Los que la usan son más inteligentes que los automovilistas.» Elegí las DOS correcciones que hacen falta.', ['Reemplazar la burla a los automovilistas por una razón', 'Agregar un pedido concreto y la firma', 'Sacar el tiempo que llevan los pozos', 'Borrar el saludo a la dirección del medio'], ['Reemplazar la burla a los automovilistas por una razón', 'Agregar un pedido concreto y la firma'], 'El tiempo transcurrido y el saludo están bien.', 'error'),
  SA('Un diario acepta cartas de hasta 150 palabras. La de Ivo tiene 230. ¿Cuántas palabras, como mínimo, tiene que sacar? Escribí el número.', ['80', 'ochenta'], '230 menos 150 son 80.')],
 '4': [
  UNI('Respuesta a «Los perros no tendrían que entrar a ninguna plaza». Uní cada parte con su función.', [('Es cierto que algunos dueños no limpian', 'Reconozco'), ('Aun así, prohibirlos me parece exagerado', 'Discrepo'), ('porque la mayoría de los paseos no molesta a nadie', 'Argumento'), ('Se podría reservar un sector para ellos', 'Propongo')], 'Cada parte cumple un paso de la respuesta.'),
  MC('[[falacia]] —Pienso que deberíamos empezar el proyecto antes. —¿Y desde cuándo opinás vos, que siempre llegás tarde? ¿Qué falla tiene la respuesta?', ['Ataque a la persona', 'Generalización apresurada', 'Falso dilema'], 'Ataque a la persona', 'No discute la propuesta: ataca a quien la hizo.', 'error'),
  FB('Completá con «aunque» o «porque»: «___ el plan parece caro, a la larga ahorra, ___ evita arreglos repetidos».', [['Aunque', 'aunque'], ['porque']], 'Primero se admite un obstáculo y después se da la causa.'),
  KW('Alguien dice: «Hay que sacar los bancos de la plaza porque a veces los ensucian». Escribí una respuesta: reconocé algo, discrepá y proponé.', 'Usá «es cierto que», «sin embargo» y una alternativa.', [['es cierto', 'tenés razón', 'tienes razón', 'entiendo que'], ['sin embargo', 'pero', 'no obstante', 'aun así'], ['propongo', 'una alternativa', 'se podría', 'podríamos', 'convendría']], 3, 'Ejemplo: Es cierto que se ensucian; sin embargo, mucha gente los usa. Se podría sumar un cesto al lado.')],
 '5': [
  TAP('Detective: en esta carta hay frases que no deberían publicarse. Tocalas.', ['El semáforo de la esquina no funciona hace diez días.', 'Los responsables son unos inservibles.', 'Dos veces vi frenadas muy bruscas.', 'Ojalá les pase a ellos.', 'Pido que lo reparen esta semana.'], [1, 3], 'El insulto y el deseo de daño no son razones.', 'error') | {'o': {'segmentos': ['El semáforo de la esquina no funciona hace diez días.', 'Los responsables son unos inservibles.', 'Dos veces vi frenadas muy bruscas.', 'Ojalá les pase a ellos.', 'Pido que lo reparen esta semana.'], 'modo': 'lineas'}},
  UNI('Uní cada frase de un debate sobre el comedor con lo que hace.', [('Según la lista de inscriptos, almuerzan 90 chicos', 'Aporta un dato'), ('El comedor es el lugar más aburrido', 'Da una opinión sin razones'), ('Por eso propongo dos turnos', 'Cierra con una propuesta'), ('Es verdad que dos turnos exigen organización', 'Reconoce una dificultad')], 'Mirá qué aporta cada frase al diálogo.', 'analizar'),
  CLA('[[balanza]] ¿Hay que poner música en los recreos? Ubicá cada argumento.', ['A favor', 'En contra'], [('Puede volver más agradable el descanso', 'A favor'), ('Daría lugar a que cada curso comparta sus gustos', 'A favor'), ('Quienes quieren leer tendrían menos silencio', 'En contra'), ('Con volumen alto cuesta escuchar a los demás', 'En contra')], 'Pensá qué postura apoya cada razón.', 'analizar'),
  MC('«Probé una sola vez la merienda del kiosco y no me gustó: todo lo que venden es feo.» ¿Cuál es el problema de este razonamiento?', ['Saca una regla general de un solo caso', 'Ataca a la persona que atiende el kiosco', 'Presenta únicamente dos opciones posibles'], 'Saca una regla general de un solo caso', 'Un caso no alcanza para hablar de todo.', 'error')],
}

E13 = [
 [1, CLA('En un folleto turístico aparecen estas frases. Separalas.', ['Hecho', 'Opinión'], [('El museo abre de martes a domingo', 'Hecho'), ('La entrada para estudiantes es gratuita', 'Hecho'), ('Es una visita inolvidable', 'Opinión'), ('Tiene las salas más hermosas de la región', 'Opinión')], 'Lo comprobable es hecho.')],
 [1, MC('«Considero que la obra de teatro fue brillante y que duró una hora.» ¿Qué parte se puede comprobar?', ['La duración de la obra', 'Que la obra fue brillante', 'Lo que considera quien habla sobre la actuación'], 'La duración de la obra', 'La duración se mide.')],
 [1, TAP('Tocá las dos palabras que exageran en este reclamo de un alumno.', ['Siempre', 'llueve', 'cuando', 'hay', 'gimnasia', 'y', 'jamás', 'usamos', 'el', 'patio.'], [0, 6], '«Siempre» y «jamás» afirman algo total, difícil de sostener.')],
 [2, MC('«Si guardamos las pilas usadas en una caja, no terminan mezcladas con la basura.» ¿Qué tipo de apoyo es para la campaña de reciclado?', ['Causa y efecto', 'Autoridad', 'Dato con cifras'], 'Causa y efecto', 'Explica qué se logra con una acción.')],
 [2, ORD('Ordená el párrafo sobre las duchas del club: tesis, argumento, ejemplo y cierre.', ['El club tendría que arreglar las duchas.', 'Porque después de entrenar muchos no pueden usarlas.', 'Por ejemplo, el sábado solo funcionaba una.', 'En conclusión, el arreglo no puede seguir esperando.'], 'La tesis abre y el cierre la retoma.')],
 [2, MC('Martina escribe: «Mi tesis es que según una encuesta el 60 % del curso camina hasta la escuela». ¿Qué confundió?', ['Presentó un dato como si fuera la idea que defiende', 'Usó una cifra, y las cifras no sirven para argumentar', 'Puso la tesis sin escribir antes el nombre del encuestado'], 'Presentó un dato como si fuera la idea que defiende', 'El dato apoya una tesis, pero no la reemplaza.', 'error')],
 [3, MS('Un lector quiere responder una nota sobre el arbolado. Elegí las DOS cosas que conviene incluir al comienzo de su carta.', ['A qué nota responde', 'Qué opina sobre el tema', 'La lista de sus pasatiempos', 'Un insulto al periodista'], ['A qué nota responde', 'Qué opina sobre el tema'], 'Así el público se ubica y conoce la postura.')],
 [3, MC('«Pido que arreglen todo lo que está mal en la ciudad.» ¿Por qué este cierre de carta es flojo?', ['El pedido es tan amplio que no se puede cumplir', 'Una carta de lectores nunca debe pedir nada', 'Le faltan signos de exclamación para convencer'], 'El pedido es tan amplio que no se puede cumplir', 'Conviene pedir algo concreto y posible.', 'analizar')],
 [3, KW('Reescribí con tono respetuoso y con datos concretos: «¡La vereda de la escuela es un desastre y a nadie le importa!»', 'Decí qué pasa y dónde, y pedí una solución.', [['vereda'], ['rot*', 'pozo*', 'baldosa*', 'desnivel*', 'levantada*', 'daño*', 'mal estado'], ['pido', 'solicito', 'arregl*', 'repar*', 'sería necesario', 'conviene']], 3, 'Ejemplo: La vereda frente a la escuela tiene baldosas rotas. Pido que la reparen.')],
 [4, MC('Sofi dice: «O usamos solo pantallas en clase o seguimos en el siglo pasado». ¿Cómo conviene contraargumentar?', ['Mostrar que hay otras opciones, como combinar pantallas y libros', 'Responder que ella no entiende nada de tecnología', 'Repetir más fuerte que las pantallas no gustan'], 'Mostrar que hay otras opciones, como combinar pantallas y libros', 'La razón presenta solo dos salidas cuando hay más.', 'analizar')],
 [4, ORD('Ordená la respuesta a «Habría que suspender las salidas educativas».', ['Es verdad que organizarlas lleva trabajo.', 'Sin embargo, suspenderlas me parece un error.', 'Porque ver las cosas de cerca ayuda a comprenderlas.', 'Una alternativa es hacer una por trimestre.'], 'Reconocer, discrepar, argumentar y proponer.')],
 [4, FB('Completá con «sin embargo» o «por eso»: «Entiendo que el taller es largo; ___, enseña mucho. ___ propongo dividirlo en dos encuentros».', [['sin embargo', 'Sin embargo'], ['Por eso', 'por eso']], 'Primero se marca oposición y después se presenta la propuesta.')],
 [4, CLA('Respuestas a «El taller de radio no sirve». ¿Discuten la idea o atacan a la persona?', ['Discute la idea', 'Ataca a la persona'], [('En el taller practiqué cómo hablar con claridad', 'Discute la idea'), ('¿Probaste mirar lo que produjeron los grupos?', 'Discute la idea'), ('Lo decís porque nunca te sale nada', 'Ataca a la persona'), ('Con tu voz, mejor no opines de radio', 'Ataca a la persona')], 'Mirá si habla del tema o de quien opina.', 'analizar')],
]

# =====================================================================================================
# MISIÓN 14 · Hablar en público
# =====================================================================================================
L14 = {
 '1': {'temas': [
  T('Del tema enorme al tema posible',
    m('transformar', rotulo='Tema', items=[
      {'nombre': 'Los animales', 'antes': 'Voy a hablar de los animales.', 'pasos': [
        {'v': 'Voy a hablar de {{los animales de la Patagonia}}.', 'txt': 'Se elige una zona: ya no entra cualquier animal.'},
        {'v': 'Voy a hablar de {{las aves marinas}} de la Patagonia.', 'txt': 'Después se elige un grupo.'},
        {'v': 'Voy a explicar {{cómo cría a sus pichones el pingüino de Magallanes}}.', 'txt': 'Ahora hay una pregunta concreta que se puede responder en pocos minutos.'}], 'cierre': 'Un tema acotado permite explicar bien en lugar de nombrar de todo.'}]),
    m('elegir_x', consigna='Elegí el tema que mejor se puede exponer en cinco minutos.', items=[
      {'cons': 'Área: el deporte.', 'ops': ['Cómo se cuentan los puntos en el vóley', 'Todos los deportes del mundo', 'El deporte'], 'ayuda': 'Tiene que entrar completo en el tiempo.'},
      {'cons': 'Área: el agua.', 'ops': ['Cómo se potabiliza el agua en mi ciudad', 'El agua en el planeta', 'Los ríos, mares, lagos y lluvias'], 'ayuda': 'Elegí el recorte más preciso.'},
      {'cons': 'Área: la música.', 'ops': ['Cómo suena y cómo se toca un bombo legüero', 'La historia de toda la música', 'Los instrumentos'], 'ayuda': 'Un solo objeto se explica mejor.'}]),
    ('Recorte del tema', 'Recortar un tema es elegir una parte precisa que se pueda explicar bien con el tiempo y la información disponibles.'),
    'Antes de buscar información conviene escribir la pregunta que la exposición va a responder. Esa pregunta sirve de filtro: lo que ayuda a contestarla se queda y lo demás se deja afuera.',
    ['Se achica por lugar, grupo o aspecto.', 'La pregunta guía ayuda a seleccionar.']),
  T('Un recorrido con principio y final',
    m('formato', items=[
      {'tipo': 'una exposición oral breve', 'partes': [
        ['Apertura', '«¿Sabían que el pingüino papá también cuida el huevo?»', '', 'Una <b>pregunta</b> o un caso curioso atrae la atención.'],
        ['Presentación', '«Soy Teo y voy a explicar cómo crían a sus pichones.»', '', 'Se anuncia <b>quién habla y de qué</b>.'],
        ['Desarrollo', '1) El nido. 2) El cuidado del huevo. 3) La alimentación del pichón.', '', 'Pocas ideas, en un <b>orden</b> que se puede seguir.'],
        ['Cierre', '«En resumen, criar es un trabajo de dos. ¿Alguna pregunta?»', '', 'Se <b>retoma lo principal</b> y se abre a preguntas.']]}]),
    m('ordenar_x', consigna='Ordená los momentos de esta exposición.', items=[
      {'lista': ['«¿Alguna vez miraron de cerca un panal?»', '«Hoy voy a contar cómo se organizan las abejas.»', '«Primero, la reina; después, las obreras; por último, los zánganos.»', '«Para terminar: cada grupo cumple una tarea. ¿Preguntas?»']},
      {'lista': ['«Levante la mano quien haya visto un eclipse.»', '«Les voy a explicar por qué ocurre un eclipse de Luna.»', '«La Tierra queda entre el Sol y la Luna y le hace sombra.»', '«En síntesis: lo que vemos es la sombra de nuestro planeta.»']}]),
    ('Estructura de la exposición', 'Una exposición oral se organiza con una apertura que presenta el tema, un desarrollo ordenado y un cierre que lo retoma.'),
    'El público no puede volver atrás como al leer una página. Por eso ayudan las señales que anuncian el recorrido, como decir cuántas partes habrá y avisar cuando se pasa a la siguiente.',
    ['Apertura: atraer y anunciar el tema.', 'Desarrollo: pocas ideas en orden.', 'Cierre: resumir y abrir preguntas.']),
  T('El ensayo antes del día',
    m('revision', items=[
      {'nombre': 'El ensayo de Mia', 'borrador': 'Ensayo grabado: dura 9 minutos (tenía 5) · lee las diapositivas, que tienen párrafos enteros · habla con volumen claro · mira casi siempre la pantalla.', 'criterios': [
        ['Respeta el tiempo', False, 'se pasa cuatro minutos'], ['Las diapositivas tienen pocas palabras', False, 'hay párrafos enteros'], ['Se la escucha bien', True, 'el volumen es claro'], ['Se dirige al público', False, 'mira la pantalla y lee']],
        'final': 'Nuevo ensayo: 5 minutos · diapositivas con una imagen y tres palabras · fichas en la mano para recordar el orden · se dirige a quienes escuchan.'}]),
    m('completar_x', consigna='Elegí la solución para cada problema que apareció en el ensayo.', items=[
      {'texto': 'La exposición se pasó de tiempo: conviene [[recortar ideas/hablar mucho más rápido/sacar el cierre]].', 'ayuda': 'Se tiene que seguir entendiendo.'},
      {'texto': 'La idea principal pasó inadvertida: puedo [[hacer una pausa antes de decirla/decirla en voz muy baja/esconderla en una lista larga]].', 'ayuda': 'La voz sirve para destacar.'},
      {'texto': 'Me olvido del orden: me sirve [[una ficha con palabras clave/escribir todo en la diapositiva/improvisar sin ninguna guía]].', 'ayuda': 'El apoyo recuerda, no se lee.'}]),
    ('Ensayo', 'Ensayar es practicar la exposición completa, en voz alta y con reloj, para detectar y corregir problemas antes del día.'),
    'Grabarse o practicar frente a alguien permite notar lo que desde adentro no se ve. Las diapositivas y las fichas son apoyos: recuerdan el orden y muestran imágenes, pero no se leen de corrido.',
    ['Se controla el tiempo con reloj.', 'La voz cambia para destacar lo importante.', 'Cada persona se dirige al público de la forma que le resulte cómoda.'])],
  'recuerda': [
    R('Recorte', 'Es elegir una parte precisa del tema que se pueda explicar bien.', 'cómo se potabiliza el agua local'),
    R('Apertura', 'Es el comienzo que atrae la atención y anuncia de qué se va a hablar.', 'una pregunta curiosa al público'),
    R('Apoyo', 'Es un material que acompaña la explicación sin reemplazar a quien habla.', 'una imagen con tres palabras'),
    R('Ensayo', 'Es practicar la exposición completa con reloj para corregirla a tiempo.', 'grabarse y volver a mirar')]},
 '2': {'temas': [
  T('Escuchar para entender',
    m('marcar', rotulo='Respuesta', items=[
      {'nombre': 'El proyecto', 'texto': 'Vale cuenta: «Mi maqueta se rompió». {{«A mí una vez se me rompió todo, escuchá.»|Cambia de protagonista: <b>no escucha</b> lo de Vale.}} {{«O sea que lo que armaste se dañó antes de entregarlo.»|<b>Parafrasea</b>: comprueba que entendió.}} {{«¿Qué parte se rompió?»|<b>Pregunta</b> para comprender mejor.}}', 'inicio': 'Comparamos tres respuestas posibles.', 'cierre': 'Parafrasear y preguntar muestran que se está siguiendo el relato.'}]),
    m('escucha_activa_x'),
    ('Escucha activa', 'La escucha activa consiste en prestar atención para comprender, y en comprobar con respeto que se entendió lo que otra persona dijo.'),
    'Cada persona atiende de maneras diferentes: algunas miran a quien habla y otras se concentran mejor mirando sus notas. Lo que importa es no interrumpir y responder a lo que realmente se dijo.',
    ['Esperar el turno antes de responder.', 'Decir con otras palabras lo entendido.', 'Preguntar lo que quedó poco claro.']),
  T('Quedarse con las palabras clave',
    m('capas', items=[
      {'nombre': 'La charla del museo', 'texto': '{{Bueno, como les venía diciendo,|relleno|El <b>relleno</b> no aporta información.}} {{el fuerte se construyó en 1779|idea clave|Una <b>idea clave</b>: qué pasó y cuándo.}} {{y la verdad es que a mí siempre me emociona contarlo,|comentario|Un <b>comentario</b> personal de quien habla.}} {{para proteger a los pobladores.|idea clave|Otra idea clave: para qué.}}', 'borrado': 'idea clave', 'cierre': 'Nota: «Fuerte, 1779: proteger pobladores».'}]),
    m('marcar_x', consigna='Tocá solo lo que conviene anotar.', items=[
      {'cons': 'Escuchás una explicación sobre las ballenas.', 'texto': '[[A ver, chicos,|0]] [[la ballena franca llega a la Península Valdés|1]] [[como les decía recién,|0]] [[para tener a sus crías.|1]]'},
      {'cons': 'Escuchás un aviso de la preceptora.', 'texto': '[[Les cuento una cosita:|0]] [[la reunión pasa al jueves|1]] [[y ojalá estén contentos,|0]] [[en el aula 4.|1]]'}]),
    ('Palabras clave', 'Las palabras clave son las que guardan lo esencial de lo escuchado y permiten reconstruir después la explicación completa.'),
    'Quien intenta escribir todo se queda atrás y deja de escuchar. Conviene esperar a que termine la idea y anotar nombres, cifras, causas y relaciones, sin las repeticiones ni los comentarios de paso.',
    ['Anotar: nombres, cifras, causas y avisos.', 'Dejar afuera: rellenos y repeticiones.']),
  T('Notas que se entienden después',
    m('transformar', rotulo='Apunte', items=[
      {'nombre': 'El suelo', 'antes': 'Cuando se cortan muchos árboles, el suelo queda sin protección y entonces la lluvia se lleva la tierra fértil.', 'pasos': [
        {'v': '{{muchos árboles cortados, suelo sin protección, lluvia se lleva tierra fértil}}', 'txt': 'Quedan las palabras que llevan la información.'},
        {'v': 'tala {{→}} suelo sin protección {{→}} lluvia arrastra tierra fértil', 'txt': 'Las flechas muestran qué provoca qué.'},
        {'v': '{{EROSIÓN:}} tala → suelo sin protección → lluvia arrastra tierra fértil', 'txt': 'Un título permite encontrar la nota más tarde.'}], 'cierre': 'Después de la charla se releen y se completa lo que quedó a medias.'}]),
    m('unir_x', consigna='Uní cada marca de los apuntes con su significado.', items=[
      {'pares': [['→', 'provoca o lleva a'], ['≠', 'es distinto de'], ['+', 'además se suma'], ['?', 'duda para preguntar']]},
      {'pares': [['=', 'significa lo mismo'], ['p. ej.', 'viene un caso'], ['↑', 'aumenta'], ['!', 'muy importante']]}]),
    ('Apuntes con símbolos', 'Los símbolos y las abreviaturas ahorran tiempo al anotar, siempre que quien escribe pueda interpretarlos después sin dudas.'),
    'Conviene usar pocas marcas y siempre con el mismo significado. El repaso se hace pronto, cuando todavía se recuerda lo escuchado: se completan huecos, se subraya lo principal y se anotan las dudas.',
    ['Usar un sistema corto y constante.', 'Repasar pronto y resumir en dos líneas.'])],
  'recuerda': [
    R('Paráfrasis', 'Es decir con palabras propias lo escuchado para comprobar que se entendió.', 'O sea que se dañó tu maqueta'),
    R('Pregunta abierta', 'Es la que invita a explicar más y no se responde con sí o no.', 'Qué pasó antes de eso'),
    R('Palabra clave', 'Es una palabra que guarda lo esencial y ayuda a reconstruir la explicación.', 'fuerte, pobladores, protección'),
    R('Repaso de notas', 'Es releer pronto los apuntes para completarlos y marcar las dudas pendientes.', 'subrayar y resumir en dos líneas')]},
 '3': {'temas': [
  T('Qué es debatir y quién hace qué',
    m('esquema', items=[
      {'nombre': 'Un debate de curso', 'raiz': 'Debate: ¿conviene tener huerta en la escuela?', 'ramas': [
        ['Moderación', ['abre, da la palabra y cuida el tiempo'], 'Quien <b>modera</b> no toma partido.'],
        ['Equipo a favor', ['defiende que conviene'], 'Presenta razones para el <b>sí</b>.'],
        ['Equipo en contra', ['sostiene que no conviene'], 'Presenta razones para el <b>no</b>.'],
        ['Público', ['escucha y pregunta al final'], 'También <b>participa</b>, en su momento.']], 'cierre': 'Cada rol tiene una tarea y todos respetan las mismas reglas.'}]),
    m('moderar_x'),
    ('Debate', 'Un debate es un intercambio organizado en el que se defienden posturas distintas sobre un tema, con razones, turnos y reglas.'),
    'A veces a cada persona le toca defender una postura que no es la suya. Eso obliga a buscar razones del otro lado y a entender por qué alguien puede pensar distinto.',
    ['Las reglas se acuerdan antes de empezar.', 'Quien modera es imparcial.']),
  T('Pesar los argumentos y respetar turnos',
    m('balanza_argumentos', debate='celulares'),
    m('balanza_argumentos_x'),
    ('Peso de un argumento', 'El peso de un argumento depende de lo bien fundamentado que esté y de cuánto se relacione con la pregunta que se discute.'),
    'No gana quien suma más frases ni quien habla más fuerte. Mientras habla la otra parte, conviene anotar sus razones para responderlas cuando llegue el propio turno, sin interrumpir.',
    ['Una razón fundamentada pesa más que muchas flojas.', 'El turno se pide y se respeta.', 'Anotar ayuda a no interrumpir.']),
  T('Refutar sin atacar',
    m('falacias', f=1),
    m('refutacion_x'),
    ('Refutación', 'Refutar es responder a un argumento ajeno mostrando con respeto por qué no alcanza para sostener lo que afirma.'),
    'Primero se resume con honestidad lo que dijo la otra parte. Después se presenta la afirmación propia, se la apoya con una prueba y se explica cómo esa prueba responde al argumento. Deformar esa idea o burlarse de ella son trampas que no la refutan.',
    ['Retomar la idea tal como fue dicha.', 'Afirmar, probar y explicar.', 'Discutir ideas y cuidar a las personas.'])],
  'recuerda': [
    R('Moderación', 'Es la tarea de ordenar el debate sin tomar partido por ningún equipo.', 'avisar que quedan treinta segundos'),
    R('Postura', 'Es la respuesta que cada equipo defiende frente a la pregunta del debate.', 'sí conviene tener huerta'),
    R('Refutación', 'Es mostrar con razones por qué un argumento de la otra parte no alcanza.', 'ese caso no prueba lo general'),
    R('Turno', 'Es el momento acordado en que una persona puede hablar sin ser interrumpida.', 'dos minutos por equipo')]},
 '4': {'temas': [
  T('Criterios que se pueden observar',
    m('marcar', rotulo='Criterio', items=[
      {'nombre': 'Para evaluar un debate', 'texto': '{{«Estuvo lindo.»|<b>No sirve</b> como criterio: no dice qué mirar.}} {{«Cada postura se apoyó con al menos dos razones.»|<b>Observable</b>: las razones se pueden contar.}} {{«Me cayó bien el equipo.»|Habla de las <b>personas</b>, no del trabajo.}} {{«Respondió a lo que dijo la otra parte.»|<b>Observable</b>: se puede señalar el momento.}}', 'cierre': 'Un buen criterio permite que dos personas miren lo mismo.'}]),
    m('clasificar_x', consigna='¿Sirve como criterio para la grilla?', cajas=['Se puede observar', 'No sirve así'], cuantos=6, items=[
      ['Cumplió el tiempo asignado', 0], ['Esperó su turno para hablar', 0], ['Explicó cuál era su postura', 0], ['Respondió un argumento de la otra parte', 0],
      ['Tiene buena onda', 1], ['Me gustó más que el otro', 1], ['Es inteligente', 1], ['Estuvo más o menos', 1]]),
    ('Criterio de evaluación', 'Un criterio de evaluación es un aspecto concreto del trabajo que se puede observar y que se conoce antes de empezar.'),
    'Los criterios se acuerdan de antemano para que quienes debaten sepan qué se va a mirar. Hablan de lo que se hizo, como el respeto de los turnos o el uso de razones, y no del carácter de nadie.',
    ['Se refieren a acciones que se pueden señalar.', 'Se comparten antes del debate.']),
  T('Usar la grilla',
    m('revision', items=[
      {'nombre': 'Equipo verde', 'borrador': 'Registro del debate: dijo su postura al empezar · dio una sola razón, sin ejemplos · interrumpió tres veces · respondió a un argumento del otro equipo · terminó a tiempo.', 'criterios': [
        ['Claridad de la postura', True, 'la dijo al comienzo'], ['Al menos dos razones', False, 'dio una sola'], ['Respeto de los turnos', False, 'interrumpió tres veces'], ['Respuesta a la otra parte', True, 'retomó un argumento'], ['Tiempo', True, 'terminó a horario']]}]),
    m('elegir_x', consigna='Usá la grilla: elegí la anotación que corresponde.', items=[
      {'cons': 'Ana dijo su postura recién en el último minuto. Criterio: «anuncia la postura al comenzar».', 'ops': ['En proceso, porque la dijo al final', 'Logrado, porque en algún momento la dijo', 'Sin marcar, porque habló con seguridad'], 'ayuda': 'Se mira exactamente lo que pide el criterio.'},
      {'cons': 'Leo es muy simpático, pero interrumpió varias veces. Criterio: «respeta los turnos».', 'ops': ['En proceso, porque interrumpió', 'Logrado, porque cae bien', 'Logrado, porque sus ideas eran buenas'], 'ayuda': 'La simpatía no es parte del criterio.'},
      {'cons': 'Nico habló bajo, pero dio dos razones con ejemplos. Criterio: «apoya con dos razones».', 'ops': ['Logrado, porque dio las dos razones', 'En proceso, porque habló bajo', 'En proceso, porque fue breve'], 'ayuda': 'El volumen se evalúa en otro criterio, si lo hay.'}]),
    ('Grilla de evaluación', 'Una grilla es una tabla que reúne los criterios acordados y permite registrar en cada uno cuánto se logró.'),
    'Mientras se escucha, se anota lo que pasó en el casillero que corresponde. Cada criterio se mira por separado: un buen desempeño en uno no compensa ni borra lo que falta en otro.',
    ['Un casillero por cada criterio.', 'Se registra lo observado, no la simpatía.']),
  T('Devolver y evaluarse',
    m('oracion', items=[
      {'nombre': 'Para Dani', 'partes': [['Explicaste tu postura desde el comienzo.', 'Acierto', 'Un <b>acierto</b> concreto.'], ['Además, esperaste cada turno aun cuando no estabas de acuerdo.', 'Acierto', 'Otro acierto que se pudo observar.'], ['La próxima, podrías sumar un ejemplo a tu segunda razón.', 'Mejora', 'Una <b>sola mejora</b>, posible y precisa.']], 'cierre': 'Dos aciertos y una mejora orientan sin desanimar.'}]),
    m('armar_x', consigna='Armá una devolución útil: dos aciertos y una mejora. Sobra una ficha.', items=[
      {'cons': 'Devolución para Sam, después del debate.', 'piezas': ['Tus dos razones se entendieron bien.', 'También escuchaste sin interrumpir.', 'Podrías mirar el reloj para llegar a cerrar tu idea.'], 'extra': ['Igual, hablás de una manera rara.']},
      {'cons': 'Devolución para Cata, después del debate.', 'piezas': ['Respondiste justo al argumento del otro equipo.', 'Además, usaste un ejemplo cercano.', 'La próxima, probá decir tu postura al comenzar.'], 'extra': ['Estuvo todo mal, empezá de nuevo.']}]),
    ('Devolución', 'Una devolución es un comentario respetuoso que señala aciertos concretos y propone una mejora posible sobre lo que se observó.'),
    'La autoevaluación usa los mismos criterios sobre el propio trabajo. Sirve para elegir un objetivo claro para la próxima vez, como llevar anotada una segunda razón o controlar mejor el tiempo.',
    ['Dos aciertos con ejemplos.', 'Una mejora que se pueda practicar.', 'Un objetivo propio para la próxima.'])],
  'recuerda': [
    R('Criterio observable', 'Es un aspecto que se puede señalar en lo que la persona hizo.', 'esperó su turno para hablar'),
    R('Grilla', 'Es una tabla donde se registra cuánto se logró cada criterio acordado.', 'logrado o en proceso'),
    R('Devolución', 'Es un comentario que marca aciertos concretos y una mejora que se puede practicar.', 'sumar un ejemplo la próxima'),
    R('Autoevaluación', 'Es revisar el propio trabajo con los mismos criterios para fijar un objetivo.', 'esta vez voy a cuidar el tiempo')]},
}

A14 = {
 '1': [
  ORD('Ordená estos temas del más amplio al más acotado.', ['La alimentación', 'Los alimentos que consumimos en la escuela', 'Las meriendas del kiosco de la escuela', 'Qué frutas se venden en el kiosco y cuánto cuestan'], 'Cada paso agrega un límite al tema.'),
  MS('Bruno expone sobre los murciélagos. Elegí las DOS frases que sirven para su cierre.', ['«En resumen, ayudan a controlar insectos.»', '«¿Quieren preguntar algo?»', '«Hoy voy a hablarles de los murciélagos.»', '«Pasemos ahora a la segunda parte.»'], ['«En resumen, ayudan a controlar insectos.»', '«¿Quieren preguntar algo?»'], 'El cierre resume y abre preguntas.'),
  MC('Lara copió en cada diapositiva todo lo que va a decir, así no se olvida de nada. ¿Qué cambio le conviene hacer?', ['Dejar pocas palabras en pantalla y usar fichas como ayuda', 'Achicar la letra para que entre todavía más texto', 'Leer más rápido lo que dice cada diapositiva'], 'Dejar pocas palabras en pantalla y usar fichas como ayuda', 'La pantalla apoya; no reemplaza a quien habla.', 'error'),
  MC('En el ensayo, Gael nota que todo suena igual y sus compañeros no distinguen cuál es la idea principal. ¿Qué puede probar?', ['Hacer una pausa y bajar la velocidad al decirla', 'Decir toda la exposición lo más rápido posible', 'Sacar la idea principal para ahorrar tiempo'], 'Hacer una pausa y bajar la velocidad al decirla', 'La pausa y el ritmo destacan lo importante.', 'analizar')],
 '2': [
  CLA('Mientras Ema cuenta un problema, sus compañeros reaccionan. Clasificá cada reacción.', ['Es escucha activa', 'No es escucha activa'], [('«Entonces te preocupa no llegar a tiempo, ¿es así?»', 'Es escucha activa'), ('Esperar a que termine antes de opinar', 'Es escucha activa'), ('Contar un problema propio mientras ella habla', 'No es escucha activa'), ('Decirle que no es para tanto y cambiar de tema', 'No es escucha activa')], 'Mirá si la reacción busca comprender.'),
  SA('En una charla dicen: «Las abejas llevan polen de flor en flor y gracias a eso muchas plantas dan frutos». Completá la nota escribiendo la palabra que falta: «abejas llevan polen → plantas dan ___».', ['frutos', 'fruto'], 'La nota guarda la consecuencia.'),
  MC('Tobi anotó durante una charla: «x → y !». A la noche no entiende nada. ¿Qué falló en su forma de tomar notas?', ['Usó marcas sin palabras que indiquen de qué hablaba', 'Usó una flecha, y las flechas no sirven para anotar', 'No copió cada oración completa tal como la escuchó'], 'Usó marcas sin palabras que indiquen de qué hablaba', 'Los símbolos acompañan a las palabras clave, no las reemplazan.', 'error'),
  ORD('Terminó la charla sobre reciclado. Ordená lo que conviene hacer con los apuntes.', ['Releerlos pronto y completar lo que quedó a medias', 'Subrayar las ideas principales', 'Escribir un resumen breve con lo subrayado', 'Anotar al final las dudas para preguntarlas'], 'Primero se completa, después se selecciona y se resume.')],
 '3': [
  UNI('En el debate sobre las mochilas con rueditas, uní cada intervención con quien la dice.', [('«Les quedan veinte segundos.»', 'Moderación'), ('«Convienen porque alivian la espalda.»', 'Equipo a favor'), ('«No convienen porque en las escaleras molestan.»', 'Equipo en contra'), ('«Una pregunta: ¿qué pasa si la escuela no tiene rampa?»', 'Público')], 'Cada rol interviene de una manera distinta.'),
  MC('Quien modera dice: «El equipo a favor tiene razón, así que sigamos con otro tema». ¿Cuál es el error?', ['Toma partido, y su tarea es mantenerse imparcial', 'Habla, y quien modera no puede decir nada', 'Debería haber dado la razón al otro equipo'], 'Toma partido, y su tarea es mantenerse imparcial', 'Quien modera ordena el debate sin juzgar quién tiene razón.', 'error'),
  ORD('Armá una refutación en orden: retomar, afirmar, probar y explicar.', ['«Dijeron que el taller de ajedrez no le interesa a nadie.»', '«No estamos de acuerdo: hay interés.»', '«En la lista de este mes se anotaron 22 chicos.»', '«Si tantos se anotan, no se puede decir que no le interesa a nadie.»'], 'La explicación une la prueba con la afirmación.'),
  UNI('El otro equipo dijo: «Queremos una hora más de plástica». Uní cada respuesta con lo que hace.', [('«Entonces quieren que nadie aprenda a sumar.»', 'Deforma el pedido'), ('«Ustedes piden eso porque son vagos.»', 'Ataca a las personas'), ('«Piden sumar una hora de plástica.»', 'Retoma con honestidad'), ('«En el horario actual no queda ningún módulo libre.»', 'Responde con una razón comprobable')], 'Solo las dos últimas sirven para refutar.', 'analizar')],
 '4': [
  MS('Tu curso arma la grilla para el próximo debate. Elegí los TRES criterios que se pueden observar.', ['Presenta su postura al comenzar', 'Escucha sin interrumpir', 'Apoya sus ideas con razones', 'Es una persona copada', 'Habla como a mí me gusta'], ['Presenta su postura al comenzar', 'Escucha sin interrumpir', 'Apoya sus ideas con razones'], 'Los criterios señalan acciones concretas.'),
  MC('En la grilla de un equipo quedó «Logrado» en todo, aunque nunca respondió a la otra parte. La evaluadora explica que son sus amigos. ¿Qué corresponde hacer?', ['Marcar cada criterio según lo que el equipo hizo', 'Dejar todo igual para que nadie se ofenda', 'Borrar el criterio que el equipo no cumplió'], 'Marcar cada criterio según lo que el equipo hizo', 'La grilla registra lo observado.', 'error'),
  TOK('[[oracion:Acierto,Otro acierto,Mejora]] Armá una devolución en este orden: lo primero que salió bien, otra cosa que salió bien y una mejora. Sobra una ficha.', ['«Tu postura quedó clara.»', '«Además, respetaste el tiempo.»', '«Podrías sumar un ejemplo.»'], ['«No servís para debatir.»'], 'La ficha que ataca a la persona queda afuera.'),
  KW('En tu autoevaluación ves que diste una sola razón y que interrumpiste dos veces. Escribí un objetivo concreto para el próximo debate.', 'Decí qué vas a hacer con las razones o con los turnos.', [['razón', 'razones', 'argumento*'], ['turno*', 'interrump*', 'esperar', 'anotar', 'preparar']], 1, 'Ejemplo: Voy a preparar dos razones y anotar mis ideas para no interrumpir.')],
 '5': [
  CLA('Después del debate sobre el recreo, ubicá cada comentario.', ['Devolución útil', 'No ayuda'], [('«Tu ejemplo del patio hizo clara la idea.»', 'Devolución útil'), ('«Podrías esperar a que terminen antes de responder.»', 'Devolución útil'), ('«Estuvo bien y punto.»', 'No ayuda'), ('«Se nota que no te da la cabeza.»', 'No ayuda')], 'Una devolución útil es concreta y respetuosa.', 'analizar'),
  FB('Completá con «moderación» o «público»: «La ___ da la palabra por orden. El ___ hace sus preguntas cuando llega su momento».', [['moderación', 'moderacion'], ['público', 'publico']], 'Cada rol tiene su momento y su tarea.'),
  ORD('Es el día de la exposición sobre los glaciares. Ordená lo que dice Julia.', ['«¿Quién vio alguna vez hielo flotando en un lago?»', '«Voy a explicar cómo se forma un glaciar.»', '«Primero cae nieve que no llega a derretirse.»', '«Después, con el peso, esa nieve se convierte en hielo.»', '«En resumen: nieve acumulada que con el tiempo se vuelve hielo.»'], 'Apertura, presentación, desarrollo y cierre.'),
  ODD('Tres de estas acciones ayudan a seguir una charla y una no. ¿Cuál no ayuda?', ['Anotar las palabras clave', 'Preguntar al final lo que no quedó claro', 'Pensar la respuesta mientras la otra persona todavía habla, sin atenderla', 'Marcar con un signo una duda'], 'Pensar la respuesta mientras la otra persona todavía habla, sin atenderla', 'Quien solo prepara su respuesta deja de escuchar.')],
}

E14 = [
 [1, MC('Tenés cuatro minutos para hablar sobre «el reciclado». ¿Qué recorte conviene?', ['Cómo separar los residuos en el aula', 'La contaminación en todo el planeta', 'El reciclado, desde el pasado hasta el futuro'], 'Cómo separar los residuos en el aula', 'Es un tema que entra en el tiempo.')],
 [1, ORD('Ordená el comienzo y el final de una exposición sobre el mate.', ['«¿Cuántos tomaron mate esta semana?»', '«Les voy a explicar cómo se prepara.»', '«Se coloca la yerba, se agrega agua caliente y se ceba.»', '«En síntesis, son pocos pasos con mucho detalle. ¿Preguntas?»'], 'Apertura, anuncio, desarrollo y cierre.')],
 [1, MC('Iara ensaya y tarda ocho minutos. Tiene cinco. Propone decir lo mismo mucho más rápido. ¿Qué le falla a su plan?', ['Se le va a entender menos: conviene recortar ideas', 'Nada, porque lo único que importa es decir todo', 'Debería hablar todavía más rápido y sin pausas'], 'Se le va a entender menos: conviene recortar ideas', 'Es mejor decir menos y que se entienda.', 'error')],
 [2, MC('Un compañero dice: «No quiero exponer, me van a mirar todos». ¿Qué respuesta parafrasea lo que dijo?', ['«Te preocupa quedar en el centro de las miradas.»', '«A mí me encanta exponer, es facilísimo.»', '«No pienses en eso y hablemos de otra cosa.»'], '«Te preocupa quedar en el centro de las miradas.»', 'Dice con otras palabras lo escuchado.')],
 [2, TAP('Escuchás: «Bueno, a ver, el taller empieza el martes, como les dije, en la biblioteca». Tocá las dos partes que conviene anotar.', ['Bueno, a ver,', 'el taller empieza el martes,', 'como les dije,', 'en la biblioteca.'], [1, 3], 'Quedan el cuándo y el dónde.')],
 [2, UNI('En tus apuntes sobre el clima usaste marcas. Uní cada nota con su lectura.', [('lluvia ↑', 'llueve más'), ('clima ≠ tiempo', 'no son lo mismo'), ('calor → evaporación', 'una cosa provoca la otra'), ('nubes ?', 'tengo una duda para preguntar')], 'Cada marca conserva un significado.')],
 [3, CLA('En un debate sobre las tareas grupales, ¿cada acción respeta las reglas?', ['Respeta las reglas', 'No las respeta'], [('Pide la palabra y espera', 'Respeta las reglas'), ('Anota una razón ajena para responderla después', 'Respeta las reglas'), ('Habla encima de quien tiene el turno', 'No las respeta'), ('Se burla de la forma de hablar de otra persona', 'No las respeta')], 'Las reglas cuidan los turnos y a las personas.')],
 [3, MC('«Nosotros dijimos cinco cosas y ustedes dos, así que ganamos.» Dos de las cinco no tienen relación con el tema. ¿Qué corresponde pensar?', ['Importa lo fundamentadas y pertinentes que son las razones', 'Siempre gana el equipo que dice más frases', 'Gana quien haya hablado con la voz más fuerte'], 'Importa lo fundamentadas y pertinentes que son las razones', 'La cantidad sola no prueba nada.', 'analizar')],
 [3, KW('La otra parte afirma: «Nadie usa la huerta». Tu curso la riega todos los viernes. Escribí una refutación: retomá la idea y respondela con esa prueba.', 'Empezá con «Dijeron que…» y usá lo que hace tu curso.', [['dijeron', 'dijiste', 'plantearon', 'afirmaron', 'sostienen', 'sostuvieron'], ['viernes', 'regamos', 'riega', 'curso']], 2, 'Ejemplo: Dijeron que nadie la usa, pero nuestro curso la riega todos los viernes.')],
 [4, MC('Una grilla tiene este criterio: «Es genial». ¿Por qué conviene reemplazarlo?', ['No indica qué acción hay que observar', 'Es demasiado corto para entrar en una tabla', 'Solo se pueden usar criterios sobre el tiempo'], 'No indica qué acción hay que observar', 'Dos personas podrían entender cosas distintas.', 'analizar')],
 [4, MS('Camila dio su postura con claridad y dos razones, pero se pasó tres minutos. Elegí las DOS marcas correctas.', ['Claridad de la postura: logrado', 'Tiempo: en proceso', 'Razones: en proceso', 'Tiempo: logrado'], ['Claridad de la postura: logrado', 'Tiempo: en proceso'], 'Cada criterio se mira por separado.')],
 [4, CLA('Devoluciones para Ian. Clasificá cada frase.', ['Señala un acierto', 'Propone una mejora', 'Ataca a la persona'], [('«Usaste un ejemplo que se entendió enseguida.»', 'Señala un acierto'), ('«Podrías decir tu postura antes.»', 'Propone una mejora'), ('«Sos un desastre hablando.»', 'Ataca a la persona'), ('«Esperaste tus turnos.»', 'Señala un acierto')], 'La devolución habla de acciones.')],
 [4, MC('Después de debatir, Noa escribe en su autoevaluación: «La próxima me va a salir mejor». ¿Qué le falta?', ['Un objetivo concreto que pueda practicar', 'Comparar su trabajo con el de la persona que mejor habló', 'Una felicitación para sentirse con más ánimo'], 'Un objetivo concreto que pueda practicar', 'Tiene que decir qué va a hacer distinto.', 'error')],
]

# =====================================================================================================
# MISIÓN 15 · Cohesión del texto
# =====================================================================================================
L15 = {
 '1': {'temas': [
  T('De oraciones sueltas a un texto',
    m('transformar', rotulo='Texto', items=[
      {'nombre': 'La excursión', 'antes': 'Queríamos ir a la reserva. Amaneció nublado. Salimos igual. Vimos muchas aves.', 'pasos': [
        {'v': 'Queríamos ir a la reserva. Amaneció nublado, {{pero}} salimos igual. Vimos muchas aves.', 'txt': '«Pero» muestra que el cielo era un obstáculo.'},
        {'v': 'Queríamos ir a la reserva. Amaneció nublado, pero salimos igual {{y, además,}} vimos muchas aves.', 'txt': '«Además» suma algo que salió bien.'},
        {'v': 'Queríamos ir a la reserva. Amaneció nublado, pero salimos igual y, además, vimos muchas aves. {{Por eso}} pensamos en volver.', 'txt': '«Por eso» presenta el resultado.'}], 'cierre': 'Las mismas ideas ahora se leen como un relato unido.'}]),
    m('elegir_x', consigna='¿Cuál de las versiones está mejor enlazada?', items=[
      {'cons': 'Ideas: tenía sueño, terminé el trabajo.', 'ops': ['Tenía sueño; sin embargo, terminé el trabajo.', 'Tenía sueño; por eso terminé el trabajo.', 'Tenía sueño; por ejemplo, terminé el trabajo.'], 'ayuda': 'El sueño era un obstáculo.'},
      {'cons': 'Ideas: se cortó internet, mandé el archivo más tarde.', 'ops': ['Se cortó internet, así que mandé el archivo más tarde.', 'Se cortó internet, aunque mandé el archivo más tarde.', 'Se cortó internet, o sea, mandé el archivo más tarde.'], 'ayuda': 'Una cosa es resultado de la otra.'},
      {'cons': 'Ideas: el taller es gratis, entrega materiales.', 'ops': ['El taller es gratis y, además, entrega materiales.', 'El taller es gratis, pero entrega materiales.', 'El taller es gratis porque entrega materiales.'], 'ayuda': 'Son dos ventajas que se suman.'}]),
    ('Cohesión', 'La cohesión es la red de recursos que enlaza las oraciones y los párrafos para que un texto se lea como una unidad.'),
    'Los conectores son uno de esos recursos, junto con la puntuación y las palabras que remiten a algo ya dicho. Un texto sin enlaces obliga al lector a adivinar qué tiene que ver cada oración con la anterior.',
    ['Une oraciones y párrafos entre sí.', 'Muestra cómo se relacionan las ideas.']),
  T('Qué relación une dos ideas',
    m('conectores', items=[
      {'relacion': 'causa', 'a': 'Regamos las plantas temprano', 'b': 'a esa hora se evapora menos agua.', 'ok': ['porque', 'ya que'], 'mal': ['por lo tanto'], 'porque_mal': '«Por lo tanto» invierte la relación entre la razón y el resultado.'},
      {'relacion': 'consecuencia', 'a': 'El puente estaba en reparación;', 'b': 'tomamos otro camino.', 'ok': ['por eso', 'así que'], 'mal': ['en cambio'], 'porque_mal': '«En cambio» compara dos cosas distintas y acá hay un resultado.'},
      {'relacion': 'tiempo', 'a': 'Mezclamos la harina con los huevos;', 'b': 'agregamos la leche.', 'ok': ['luego', 'después'], 'mal': ['sin embargo'], 'porque_mal': '«Sin embargo» anuncia una oposición que no existe.'}]),
    m('relacion_x', relaciones=['adición', 'causa', 'consecuencia', 'oposición'], items=[
      {'a': 'No encontré las llaves', 'b': 'las había dejado en otra campera.', 'relacion': 'causa', 'ok': ['porque'], 'mal': ['por eso', 'aunque']},
      {'a': 'Estudiaron en grupo;', 'b': 'se repartieron los temas con facilidad.', 'relacion': 'consecuencia', 'ok': ['por lo tanto'], 'mal': ['sin embargo', 'porque']},
      {'a': 'El libro es largo;', 'b': 'se lee muy rápido.', 'relacion': 'oposición', 'ok': ['sin embargo'], 'mal': ['por lo tanto', 'además']},
      {'a': 'La plaza tiene juegos nuevos;', 'b': 'sumaron bancos con sombra.', 'relacion': 'adición', 'ok': ['además'], 'mal': ['en cambio', 'porque']}]),
    ('Relaciones entre ideas', 'Antes de elegir un conector hay que descubrir la relación entre las ideas: suma, causa, consecuencia, oposición o tiempo.'),
    'La causa y la consecuencia hablan del mismo vínculo mirado desde lados opuestos. Para no confundirlas, ayuda preguntar cuál de las dos cosas pasó primero y provocó la otra.',
    ['Causa: porque, ya que, como.', 'Consecuencia: por eso, así que.', 'Tiempo: primero, luego, finalmente.']),
  T('Ni de menos ni de más',
    m('marcar', rotulo='Versión', items=[
      {'nombre': 'El acto', 'texto': '{{Ensayamos y entonces llegó el acto y entonces cantamos y entonces aplaudieron.|<b>Abuso</b>: el mismo enlace repetido cansa y no precisa nada.}} {{Ensayamos. Acto. Cantamos. Aplausos.|<b>Faltan enlaces</b>: parece una lista.}} {{Ensayamos mucho. Cuando llegó el acto, cantamos tranquilos y al final aplaudieron.|<b>Equilibrada</b>: enlaces variados donde hacen falta.}}', 'inicio': 'Tres maneras de contar lo mismo.', 'cierre': 'No todas las oraciones necesitan un conector.'}]),
    m('completar_x', consigna='Elegí conectores variados y precisos.', items=[
      {'texto': 'Primero lavamos los frascos. [[Luego/Sin embargo/Porque]] los dejamos secar. [[Por último/En cambio/Ya que]] les pegamos las etiquetas.', 'ayuda': 'Es una secuencia de pasos.'},
      {'texto': 'La función fue corta; [[no obstante,/por lo tanto,/es decir,]] nos encantó. [[Además,/En cambio,/Porque]] conocimos a los actores.', 'ayuda': 'Primero hay contraste y después se suma algo.'}]),
    ('Uso medido', 'Un buen uso de los conectores combina variedad y medida: aparecen donde aclaran una relación que sin ellos se perdería.'),
    'Repetir siempre el mismo enlace empobrece el texto y puede confundir. A veces alcanza con un punto, porque la relación entre las dos oraciones se entiende sola y el texto queda más liviano.',
    ['Variar según la relación.', 'Sacar los que no aportan.'])],
  'recuerda': [
    R('Cohesión', 'Es el enlace entre las partes de un texto para que se lea unido.', 'conectores, referencias y puntuación'),
    R('Causa', 'Es la razón que explica por qué ocurre aquello que se está contando.', 'porque se evapora menos'),
    R('Consecuencia', 'Es el resultado que se produce a partir de algo que ya pasó.', 'así que tomamos otro camino'),
    R('Secuencia', 'Es el orden temporal de los hechos, señalado con enlaces como luego o después.', 'primero, luego, por último')]},
 '2': {'temas': [
  T('Pronombres que señalan hacia atrás',
    m('capas', items=[
      {'nombre': 'La bicicleta', 'texto': '{{Mi primo|primer referente|Una persona aparece nombrada por primera vez.}} encontró {{una bicicleta vieja|segundo referente|Aparece algo nuevo, también nombrado.}} y {{la|pronombre del segundo|«La» remite a la bicicleta: evita repetirla.}} arregló. Después {{él|pronombre del primero|«Él» remite a mi primo.}} salió a probarla.', 'inicio': 'Seguimos a quién o a qué se refiere cada palabra.', 'cierre': 'Cada pronombre tiene que llevar a un solo referente claro.'}]),
    m('marcar_x', consigna='Tocá las palabras que remiten a algo ya nombrado.', items=[
      {'cons': 'La maqueta.', 'texto': '[[Armamos|0]] [[una|0]] [[maqueta|0]] [[y|0]] [[la|1]] [[llevamos|0]] [[a|0]] [[la|0]] [[feria.|0]] [[Allí|1]] [[ganó|0]] [[un|0]] [[premio.|0]]'},
      {'cons': 'Las vecinas.', 'texto': '[[Ana|0]] [[y|0]] [[Luz|0]] [[viven|0]] [[enfrente.|0]] [[Ellas|1]] [[cuidan|0]] [[mi|0]] [[gato|0]] [[y|0]] [[lo|1]] [[alimentan.|0]]'}]),
    ('Referencia con pronombres', 'Un pronombre puede ocupar el lugar de un nombre ya mencionado y remitir a él sin necesidad de repetirlo.'),
    'La palabra a la que apunta se llama referente. Los pronombres personales, como «él» o «ellas», señalan personas, y otros, como «lo» o «la», acompañan al verbo. Algunas palabras de lugar, como «allí», también remiten.',
    ['Referente: aquello a lo que se remite.', 'El género y el número ayudan a encontrarlo.']),
  T('Nombrar de otra manera',
    m('esquema', items=[
      {'nombre': 'El hornero', 'raiz': 'Primera mención: el hornero', 'ramas': [
        ['Sinónimo o nombre popular', ['el alonsito'], 'Otro nombre para <b>lo mismo</b>.'],
        ['Palabra general', ['el ave'], 'Un <b>hiperónimo</b> nombra la clase que lo incluye.'],
        ['Descripción', ['el constructor de nidos de barro'], 'Una frase que lo <b>describe</b> y suma información.']], 'cierre': 'Las tres opciones evitan repetir, pero tienen que reconocerse como el mismo ser.'}]),
    m('unir_x', consigna='Uní cada palabra con la palabra general que la incluye.', items=[
      {'pares': [['rosa', 'flor'], ['martillo', 'herramienta'], ['guitarra', 'instrumento'], ['canoa', 'embarcación']]},
      {'pares': [['manzana', 'fruta'], ['silla', 'mueble'], ['trompo', 'juguete'], ['sauce', 'árbol']]}]),
    ('Sinónimos y palabras generales', 'Para no repetir un nombre se puede usar un sinónimo, una palabra más general o una descripción que se reconozca fácilmente.'),
    'La palabra general, o hiperónimo, incluye a la más específica: toda guitarra es un instrumento, pero no todo instrumento es una guitarra. Por eso se usa para volver a nombrar algo ya presentado.',
    ['Sinónimo: significado parecido.', 'Hiperónimo: palabra que incluye a otra.', 'Descripción: aporta un rasgo.']),
  T('Omitir sin confundir',
    m('transformar', rotulo='Frase', items=[
      {'nombre': 'La huerta', 'antes': 'Vera sembró rúcula y Vera regó la rúcula. Su amiga ayudó a su hermana y ella cosechó.', 'pasos': [
        {'v': 'Vera sembró rúcula {{y la regó}}. Su amiga ayudó a su hermana y ella cosechó.', 'txt': 'No hace falta repetir «Vera»: se sobreentiende. Eso es una <b>elipsis</b>.'},
        {'v': 'Vera sembró rúcula y la regó. Su amiga ayudó a su hermana y {{¿ella?}} cosechó.', 'txt': '«Ella» puede ser la amiga o la hermana: hay <b>ambigüedad</b>.'},
        {'v': 'Vera sembró rúcula y la regó. Su amiga ayudó a su hermana y {{la hermana}} cosechó.', 'txt': 'Cuando hay dos opciones, conviene volver a nombrar.'}], 'cierre': 'Se omite lo que se entiende y se aclara lo que puede confundir.'}]),
    m('clasificar_x', consigna='¿La frase se entiende o es ambigua?', cajas=['Se entiende', 'Es ambigua'], cuantos=6, items=[
      ['Pablo llegó, saludó y se sentó.', 0], ['Yo traje los vasos; Meli, los platos.', 0], ['La perra encontró su pelota y la mordió.', 0], ['Mi tío cocinó y después lavó todo.', 0],
      ['Lucía le avisó a Carla que había ganado.', 1], ['El profesor habló con el alumno en su aula.', 1], ['Mateo y Fran jugaron hasta que él se cansó.', 1], ['Rita vio a su vecina cuando salía.', 1]]),
    ('Elipsis y ambigüedad', 'La elipsis omite algo que el lector puede recuperar; la ambigüedad aparece cuando una expresión admite más de una interpretación.'),
    'Quien escribe sabe a quién se refiere, pero quien lee solo tiene el texto. Para detectar el problema, conviene preguntarse si el pronombre o la omisión podrían llevar a dos personas o cosas distintas.',
    ['Elipsis: se entiende por el contexto.', 'Ambigüedad: se resuelve nombrando o reordenando.'])],
  'recuerda': [
    R('Referente', 'Es la persona o cosa a la que remite una palabra del texto.', 'la bicicleta en «la arregló»'),
    R('Hiperónimo', 'Es una palabra general que incluye dentro de su significado a otras específicas.', 'ave incluye a hornero'),
    R('Elipsis', 'Es la omisión de algo que el lector puede entender por el contexto.', 'llegó, saludó y se sentó'),
    R('Ambigüedad', 'Es la posibilidad de entender una misma expresión de dos maneras distintas.', 'avisó a Carla que había ganado')]},
 '3': {'temas': [
  T('La coma cambia la lectura',
    m('marcar', rotulo='Uso', items=[
      {'nombre': 'Cuatro usos', 'texto': '{{En la mochila llevo cuaderno, cartuchera y botella.|<b>Enumeración</b>: la coma separa los elementos; antes de «y» no va.}} {{No obstante, preferimos quedarnos.|Después de un <b>conector</b> que abre la oración.}} {{La directora, que llegó recién, saludó a todos.|Encierra una <b>aclaración</b> que se puede sacar.}} {{Bianca, cerrá la ventana.|Separa el <b>vocativo</b>: la persona a la que se le habla.}}', 'cierre': 'Cada coma cumple una tarea que se puede explicar.'}]),
    m('puntuar_x', consigna='Tocá entre las palabras para poner las comas que faltan.', signos=['', ','], items=[
      {'texto': 'Compramos tiza[[,]] cartulina[[,]] pegamento y cinta.', 'ayuda': 'Es una enumeración.'},
      {'texto': 'Sin embargo[[,]] nadie quiso irse temprano.', 'ayuda': 'Hay un conector al comienzo.'},
      {'texto': 'Tomás[[,]] alcanzame ese mapa.', 'ayuda': 'Le hablan a alguien por su nombre.'},
      {'texto': 'El museo[[,]] que está frente a la plaza[[,]] abre hoy.', 'ayuda': 'Hay una aclaración en el medio.'}]),
    ('Usos de la coma', 'La coma separa partes dentro de una oración: elementos de una lista, aclaraciones, vocativos y algunos conectores.'),
    'No se pone coma solo porque al hablar se toma aire. Tampoco va entre el sujeto y el verbo cuando están seguidos: en «Los chicos del taller pintaron la pared» no hay ninguna.',
    ['Enumeración y vocativo.', 'Aclaración entre dos comas.', 'Conector inicial seguido de coma.']),
  T('Dos puntos y punto y coma',
    m('oracion', items=[
      {'nombre': 'Anuncio', 'partes': [['Para el campamento necesitamos tres cosas:', 'Anuncia con dos puntos', 'Los <b>dos puntos</b> avisan que viene la lista.'], ['linterna, abrigo y bolsa de dormir.', 'Lo anunciado', 'Acá aparece lo que se había prometido.']], 'cierre': 'Lo que sigue explica o completa lo anterior.'},
      {'nombre': 'Grupos', 'partes': [['El equipo rojo trajo bebidas, vasos y hielo;', 'Primer grupo', 'El primer grupo ya tiene <b>comas adentro</b>.'], ['el equipo azul, manteles y servilletas.', 'Segundo grupo', 'El <b>punto y coma</b> separa los grupos sin mezclarlos.']]}]),
    m('elegir_x', consigna='Elegí la versión bien puntuada.', items=[
      {'cons': 'Antes de una lista anunciada.', 'ops': ['Visitamos tres lugares: el puerto, el faro y la feria.', 'Visitamos tres lugares; el puerto, el faro y la feria.', 'Visitamos: tres lugares, el puerto el faro y la feria.'], 'ayuda': 'La lista se anuncia.'},
      {'cons': 'Dos grupos que ya tienen comas.', 'ops': ['Leo pintó las sillas, las mesas y el banco; Sol, los marcos.', 'Leo pintó las sillas, las mesas y el banco, Sol los marcos.', 'Leo pintó: las sillas, las mesas y el banco: Sol, los marcos.'], 'ayuda': 'Hace falta separar dos grupos.'},
      {'cons': 'Antes de copiar palabras textuales.', 'ops': ['El cartel decía: «Cuidemos el agua».', 'El cartel decía; «Cuidemos el agua».', 'El cartel: decía «Cuidemos el agua».'], 'ayuda': 'La cita se introduce con un signo.'}]),
    ('Dos puntos y punto y coma', 'Los dos puntos anuncian una lista, una cita o una explicación; el punto y coma separa partes relacionadas y más extensas.'),
    'El punto y coma marca una separación mayor que la coma y menor que el punto. Es útil cuando los grupos que hay que distinguir ya tienen comas en su interior.',
    ['Dos puntos: algo está por llegar.', 'Punto y coma: ordena grupos complejos.']),
  T('Un párrafo, una idea principal',
    m('capas', items=[
      {'nombre': 'La biblioteca', 'texto': '{{La biblioteca del barrio cambió mucho.|idea central|Anuncia de qué trata el párrafo.}} {{Pintaron las salas y agregaron mesas.|desarrollo|Desarrolla el cambio con un detalle.}} {{También sumaron un rincón de lectura.|desarrollo|Otro detalle sobre lo mismo.}} {{Mi perro aprendió a dar la pata.|fuera de tema|Esta oración habla de otra cosa: no va en este párrafo.}}', 'inicio': 'Miramos si todas las oraciones hablan de lo mismo.', 'cierre': 'La oración ajena se saca o pasa a otro texto.'}]),
    m('puntuar_x', consigna='Tocá para marcar con punto el final de cada oración.', signos=['', '.'], items=[
      {'texto': 'El taller empieza temprano[[.]] Cada uno lleva su delantal[[.]] Los materiales están en el aula[[.]]', 'ayuda': 'Después de cada punto empieza una oración con mayúscula.'},
      {'texto': 'La función terminó tarde[[.]] El público aplaudió de pie[[.]] Después salimos al patio[[.]]', 'ayuda': 'Mirá dónde hay una mayúscula.'}]),
    ('Párrafo y puntos', 'Un párrafo reúne oraciones que desarrollan una misma idea principal y se separa de otro con un punto y aparte.'),
    'El punto y seguido separa oraciones dentro del mismo párrafo. El punto y aparte avisa que cambia la idea que se desarrolla, y el punto final cierra el texto completo.',
    ['Punto y seguido: sigue la misma idea.', 'Punto y aparte: cambia la idea.', 'Punto final: termina el texto.'])],
  'recuerda': [
    R('Vocativo', 'Es el nombre o la expresión con que se llama a quien escucha.', 'Bianca, cerrá la ventana'),
    R('Dos puntos', 'Son el signo que anuncia una lista, una cita o una explicación.', 'necesitamos tres cosas: linterna y abrigo'),
    R('Punto y coma', 'Es el signo que separa grupos relacionados que suelen tener comas adentro.', 'uno trajo vasos y hielo; otro, manteles'),
    R('Punto y aparte', 'Es el punto que cierra un párrafo cuando cambia la idea principal.', 'se pasa a otro renglón')]},
 '4': {'temas': [
  T('Revisar de a una cosa por vez',
    m('revision', items=[
      {'nombre': 'La feria', 'borrador': 'La feria de ciencias fue el viernes la feria tuvo doce puestos la feria cerró a la tarde. Además llovió.', 'criterios': [
        ['Las oraciones están separadas', False, 'faltan puntos'], ['No hay repeticiones innecesarias', False, '«la feria» aparece tres veces'], ['Los conectores expresan la relación correcta', False, '«además» no explica qué tiene que ver la lluvia'], ['Se entiende el tema', True, 'habla de la feria de ciencias']],
        'final': 'La feria de ciencias fue el viernes. Tuvo doce puestos y cerró a la tarde, aunque llovió.'}]),
    m('ordenar_x', consigna='Ordená las pasadas de una revisión.', items=[
      {'lista': ['Leer todo el texto para ver si se entiende', 'Revisar si los conectores dicen la relación correcta', 'Buscar repeticiones y referencias confusas', 'Corregir la puntuación', 'Releer en voz alta la versión final']}]),
    ('Revisión por pasadas', 'Revisar por pasadas es releer el texto varias veces, mirando en cada lectura un solo aspecto de la cohesión.'),
    'Cuando se busca todo a la vez, la atención se reparte y algunos errores pasan sin verse. La primera lectura mira el sentido general, las siguientes se concentran en un aspecto y la última comprueba el resultado.',
    ['Un aspecto en cada lectura.', 'Una relectura final de todo el texto.']),
  T('Reescribir las repeticiones',
    m('transformar', rotulo='Borrador', items=[
      {'nombre': 'El delfín', 'antes': 'El delfín nada en grupo. El delfín respira aire. El delfín se comunica con sonidos.', 'pasos': [
        {'v': 'El delfín nada en grupo. {{Este mamífero}} respira aire. El delfín se comunica con sonidos.', 'txt': 'Una <b>palabra general</b> reemplaza la segunda mención y agrega información.'},
        {'v': 'El delfín nada en grupo. Este mamífero respira aire {{y se comunica}} con sonidos.', 'txt': 'La <b>elipsis</b> evita la tercera mención.'},
        {'v': 'El delfín nada en grupo. Este mamífero respira aire y, {{además,}} se comunica con sonidos.', 'txt': 'Un conector muestra que se suma otro rasgo.'}], 'cierre': 'Después de cada cambio se comprueba que siga claro de quién se habla.'}]),
    m('armar_x', consigna='Armá la versión sin repeticiones. Sobra una ficha.', items=[
      {'cons': 'Original: «El volcán estaba dormido. El volcán despertó. El volcán lanzó cenizas.»', 'piezas': ['El volcán estaba dormido,', 'pero un día despertó', 'y lanzó cenizas.'], 'extra': ['y el volcán, entonces el volcán,']},
      {'cons': 'Original: «Compré semillas. Planté las semillas. Regué las semillas.»', 'piezas': ['Compré semillas,', 'las planté', 'y después las regué.'], 'extra': ['planté ellas semillas semillas']}]),
    ('Reescritura', 'Reescribir es cambiar la forma de un texto para que sea más claro sin modificar la información que quería transmitir.'),
    'No todas las repeticiones están mal: a veces repetir evita una confusión o destaca una idea. Se reemplazan las que cansan, siempre que el lector siga sabiendo de qué se habla.',
    ['Combinar pronombres, generales y elipsis.', 'Comprobar que no aparezca ambigüedad.']),
  T('Comparar antes y después',
    m('marcar', rotulo='Cambio', items=[
      {'nombre': 'Qué mejoró', 'texto': '{{Antes: «Sofi vino. Sofi comió. Sofi se fue.»|El borrador <b>repite</b> y no enlaza.}} {{Después: «Sofi vino, comió y se fue.»|La versión nueva <b>une y omite</b> sin perder información.}} {{Otra: «Ella vino con ella y se fue.»|Esta <b>empeora</b>: no se sabe quién es cada «ella».}}', 'cierre': 'Un cambio sirve si el texto queda más claro, no solo más corto.'}]),
    m('marcar_x', consigna='Tocá las partes que todavía conviene mejorar.', items=[
      {'cons': 'Versión corregida sobre un paseo.', 'texto': '[[Fuimos al río el sábado.|0]] [[Llevamos mate y facturas.|0]] [[Entonces y entonces nadamos.|1]] [[Al atardecer volvimos.|0]] [[Él le dijo que se lo diera.|1]]'},
      {'cons': 'Versión corregida sobre una receta.', 'texto': '[[Primero pelamos las papas.|0]] [[Las papas, las papas se cortan.|1]] [[Luego las hervimos.|0]] [[Estaban crudas, por eso ya estaban listas.|1]]'}]),
    ('Comparar versiones', 'Comparar el borrador con la versión nueva permite comprobar si cada cambio aclaró el texto o si creó un problema distinto.'),
    'Ayuda que otra persona lea la versión final y cuente con sus palabras lo que entendió. Si su explicación no coincide con lo que se quiso decir, todavía hay algo para ajustar.',
    ['Verificar que no se perdió información.', 'Verificar que no surgió una confusión.'])],
  'recuerda': [
    R('Pasada de revisión', 'Es una lectura del texto en la que se controla un solo aspecto.', 'ahora miro solo las repeticiones'),
    R('Repetición útil', 'Es la que conviene conservar porque evita que el lector se confunda.', 'volver a nombrar entre dos personas'),
    R('Reescritura', 'Es cambiar la forma de un texto para que la información se entienda mejor.', 'vino, comió y se fue'),
    R('Lector de prueba', 'Es alguien que lee la versión final y cuenta con sus palabras lo comprendido.', 'una compañera resume el texto')]},
}

A15 = {
 '1': [
  MC('«Practicó penales toda la semana; ___, el sábado atajó dos.» ¿Qué conector muestra que lo segundo es resultado de lo primero?', ['por eso', 'sin embargo', 'por ejemplo'], 'por eso', 'Atajar es consecuencia de practicar.'),
  CLA('Para un instructivo y una opinión, ubicá cada conector según la relación que marca.', ['Suma', 'Oposición', 'Causa', 'Consecuencia'], [('asimismo', 'Suma'), ('no obstante', 'Oposición'), ('puesto que', 'Causa'), ('así que', 'Consecuencia')], 'Probá cada uno entre dos oraciones.'),
  MC('Nacho escribió: «Me abrigué mucho, porque dejé de tener frío». ¿Qué error cometió?', ['Invirtió la relación: dejar de tener frío es el resultado', 'Usó un conector de suma donde iba uno de orden', 'No hay error, porque causa y resultado son lo mismo'], 'Invirtió la relación: dejar de tener frío es el resultado', 'Corresponde «por eso dejé de tener frío».', 'error'),
  ORD('Estos son los pasos de un experimento y están mezclados. Ordenalos guiándote por los conectores.', ['Para empezar, llenamos un vaso con agua.', 'Después, le agregamos una cucharada de sal.', 'Luego, revolvimos hasta que dejó de verse.', 'Por último, anotamos lo observado.'], 'Los conectores de tiempo muestran la secuencia.')],
 '2': [
  UNI('«Julia le prestó a Omar una novela. Él la leyó en el tren y allí se olvidó el señalador.» Uní cada palabra con su referente.', [('Él', 'Omar'), ('la', 'la novela'), ('allí', 'el tren')], 'El género y el sentido ayudan a encontrar cada referente.', 'analizar'),
  SA('«En el acuario vimos un pulpo. El ___ cambiaba de color.» Escribí la palabra general que se usa para no repetir «pulpo»: ¿animal, mueble o planta?', ['animal'], 'Animal incluye a pulpo.'),
  MC('«Mara llamó a Celeste cuando estaba en el club.» ¿Cómo conviene reescribirlo si quien estaba en el club era Celeste?', ['Mara llamó a Celeste, que estaba en el club.', 'Mara la llamó cuando estaba en el club.', 'Cuando estaba en el club, ella la llamó.'], 'Mara llamó a Celeste, que estaba en el club.', 'La aclaración queda pegada a Celeste y no admite otra lectura.', 'analizar'),
  MC('Rafa quiso evitar repeticiones y escribió: «Mi perro y mi loro viven conmigo. Él habla todo el día». Se refería al loro. ¿Qué falla?', ['«Él» puede remitir a cualquiera de los dos animales', 'Los pronombres no se pueden usar para animales', 'Debería haber omitido también el verbo hablar'], '«Él» puede remitir a cualquiera de los dos animales', 'Conviene volver a nombrar: «El loro habla todo el día».', 'error')],
 '3': [
  MS('Elegí las DOS oraciones que usan bien la coma.', ['Valen, guardá las acuarelas.', 'Trajimos pinceles, hojas y témperas.', 'Los alumnos de primero, armaron el mural.', 'Pintamos la pared y, después lavamos.'], ['Valen, guardá las acuarelas.', 'Trajimos pinceles, hojas y témperas.'], 'Hay un vocativo y una enumeración. No se separa el sujeto del verbo.'),
  FB('Completá con «dos puntos» o «punto y aparte»: «Antes de una lista que se anuncia van ___. Al cambiar de idea principal se usa ___».', [['dos puntos', 'los dos puntos'], ['punto y aparte', 'el punto y aparte']], 'Uno anuncia y el otro separa párrafos.'),
  MC('«Mi abuela que vive en el campo cocina dulces.» Si tengo una sola abuela y quiero sumar dónde vive como aclaración, ¿cómo se escribe?', ['Mi abuela, que vive en el campo, cocina dulces.', 'Mi abuela que vive, en el campo cocina dulces.', 'Mi abuela que vive en el campo, cocina dulces.'], 'Mi abuela, que vive en el campo, cocina dulces.', 'La aclaración va entre dos comas.', 'analizar'),
  KW('Tenés estas oraciones: «Para la muestra falta lo siguiente. Faltan marcos. Faltan ganchos. Falta cinta.» Reunilas en una sola oración con dos puntos.', 'Anunciá con dos puntos y enumerá.', [[':'], ['marcos'], ['ganchos'], ['cinta']], 4, 'Ejemplo: Para la muestra falta lo siguiente: marcos, ganchos y cinta.')],
 '4': [
  ORD('Vas a revisar tu crónica del torneo. Ordená el trabajo.', ['Leerla entera para comprobar que se entiende', 'Mirar solo los conectores', 'Mirar solo las repeticiones y los referentes', 'Mirar solo los signos', 'Pedir a alguien que la lea y la cuente'], 'Un aspecto por vez y una prueba final.'),
  MC('«El robot juntó las pelotas. El robot las ordenó. El robot se apagó.» ¿Qué reescritura queda clara y sin repeticiones?', ['El robot juntó las pelotas, las ordenó y se apagó.', 'El robot juntó las pelotas y el robot, el robot se apagó.', 'Juntó, ordenó y apagó, y eso las pelotas.'], 'El robot juntó las pelotas, las ordenó y se apagó.', 'Combina referencia y elipsis sin perder información.', 'analizar'),
  MS('Para acortar su texto, Ciro cambió «La actriz saludó a la directora y la actriz se fue» por «Ella saludó a ella y se fue». Elegí las DOS observaciones correctas.', ['No se sabe quién es cada «ella»', 'Alcanza con «La actriz saludó a la directora y se fue»', 'Quedó mejor porque tiene menos palabras', 'Había que repetir «actriz» tres veces'], ['No se sabe quién es cada «ella»', 'Alcanza con «La actriz saludó a la directora y se fue»'], 'Acortar no sirve si confunde.', 'error'),
  KW('Reescribí para que se entienda la relación y no se repita «el puente»: «El puente es viejo. Cerraron el puente.»', 'Uní con un conector y usá un pronombre u omisión.', [['por eso', 'así que', 'porque', 'como', 'por lo tanto', 'entonces'], ['lo cerraron', 'lo han cerrado', 'fue cerrado', 'está cerrado', 'cerrado']], 2, 'Ejemplo: El puente es viejo, por eso lo cerraron.')],
 '5': [
  TAP('Detective de la cohesión: tocá las dos oraciones que rompen este texto.', ['El sábado limpiamos la plaza.', 'Primero juntamos los papeles.', 'En cambio los papeles papeles estaban.', 'Después pintamos dos bancos.', 'La capital de Francia es París.', 'Al final, el lugar quedó renovado.'], [2, 4], 'Una no se entiende y la otra cambia de tema.', 'error') | {'o': {'segmentos': ['El sábado limpiamos la plaza.', 'Primero juntamos los papeles.', 'En cambio los papeles papeles estaban.', 'Después pintamos dos bancos.', 'La capital de Francia es París.', 'Al final, el lugar quedó renovado.'], 'modo': 'lineas'}},
  TOK('[[oracion:Aclaración inicial,Idea principal,Consecuencia]] Armá una oración clara sobre el partido. Sobra una ficha.', ['Aunque hacía frío,', 'jugamos el partido', 'y por eso entramos en calor.'], ['sin embargo porque,'], 'La concesión abre y la consecuencia cierra.'),
  CLA('En un cuento hay varias maneras de no repetir «la tortuga». Clasificalas.', ['Pronombre', 'Palabra general', 'Descripción'], [('ella', 'Pronombre'), ('el reptil', 'Palabra general'), ('la lenta viajera del caparazón', 'Descripción'), ('el animal', 'Palabra general')], 'Mirá cómo remite cada expresión.', 'analizar'),
  SA('«Leímos el cuento, ___ nos gustó mucho el final.» Falta un conector de suma de una sola palabra, que empieza con «a». Escribilo.', ['además', 'ademas'], '«Además» suma una idea.')],
}

E15 = [
 [1, FB('Completá con «porque» o «por eso»: «No pudimos acampar ___ el suelo estaba inundado; ___ volvimos temprano».', [['porque'], ['por eso']], 'Primero va la causa y después el resultado.')],
 [1, UNI('Uní cada par de ideas con la relación que hay entre ellas.', [('Hacía calor / abrimos las ventanas', 'consecuencia'), ('Es chico / entran todos', 'oposición'), ('Canta / toca el teclado', 'suma'), ('Se lavó las manos / se sentó a comer', 'orden en el tiempo')], 'Pensá cómo se vinculan las dos ideas.')],
 [1, MC('«Llegamos y entonces comimos y entonces jugamos y entonces volvimos.» ¿Qué mejora conviene?', ['Variar los enlaces y sacar los que no aportan', 'Agregar «entonces» también al comienzo', 'Quitar todos los verbos para acortar'], 'Variar los enlaces y sacar los que no aportan', 'La repetición cansa y no precisa la relación.', 'analizar')],
 [2, SA('«Mi vecino adoptó una gata y la bautizó Nube.» ¿A qué sustantivo remite «la»?', ['gata', 'a la gata', 'la gata', 'una gata'], '«La» remite a la gata.')],
 [2, CLA('¿Qué recurso evita repetir en cada caso?', ['Elipsis', 'Pronombre', 'Palabra general'], [('Yo ordené los libros; Teo, las carpetas', 'Elipsis'), ('Busqué mi campera y la encontré', 'Pronombre'), ('Trajo un violín y afinó el instrumento', 'Palabra general'), ('Corrió hasta la esquina y frenó', 'Elipsis')], 'Mirá si se omite, se reemplaza o se generaliza.')],
 [2, MC('«El entrenador habló con el arquero porque estaba preocupado.» ¿Cuál es el problema?', ['No se sabe cuál de los dos estaba preocupado', 'Falta repetir la palabra «habló»', 'No se puede usar «porque» en una oración'], 'No se sabe cuál de los dos estaba preocupado', 'Hay que aclarar quién sentía preocupación.', 'analizar')],
 [3, MC('¿Qué oración está bien puntuada?', ['Por último, guardamos las sillas.', 'Por, último guardamos las sillas.', 'Por último guardamos, las sillas.'], 'Por último, guardamos las sillas.', 'La coma sigue al conector inicial.')],
 [3, TAP('Delfi puso una coma que no corresponde. Tocá la palabra que la tiene pegada de más.', ['Ayer,', 'las', 'chicas', 'del', 'coro,', 'cantaron', 'en', 'la', 'plaza.'], [4], 'No va coma entre el sujeto y el verbo.', 'error')],
 [3, MC('«Mi curso preparó afiches, folletos y carteles; el otro, la radio abierta.» ¿Para qué está el punto y coma?', ['Para separar dos grupos que no conviene mezclar', 'Para anunciar una cita textual que viene después', 'Para cerrar el texto antes de otro párrafo'], 'Para separar dos grupos que no conviene mezclar', 'El primer grupo ya tiene comas.', 'analizar')],
 [3, MS('Un texto habla primero de cómo es un faro y después de la vida de quien lo cuida. Elegí las DOS decisiones adecuadas.', ['Hacer punto y aparte al pasar al segundo tema', 'Empezar el segundo párrafo anunciando de quién va a hablar', 'Unir todo con comas en una sola oración', 'Poner punto final antes del segundo tema'], ['Hacer punto y aparte al pasar al segundo tema', 'Empezar el segundo párrafo anunciando de quién va a hablar'], 'Cambia la idea principal, así que cambia el párrafo.')],
 [4, ORD('Ordená la revisión de un informe.', ['Leer para ver si el sentido general se entiende', 'Corregir la relación que marca cada conector', 'Reemplazar las repeticiones que cansan', 'Ajustar comas y puntos', 'Releer completa la versión nueva'], 'Se revisa un aspecto por vez.')],
 [4, KW('Mejorá este texto: «Nico perdió el colectivo. Nico llegó tarde.» Usá un conector y no repitas el nombre.', 'Uní las dos ideas mostrando la relación.', [['por eso', 'así que', 'porque', 'como', 'por lo tanto', 'entonces'], ['perdió', 'perder'], ['tarde']], 3, 'Ejemplo: Nico perdió el colectivo, por eso llegó tarde.')],
 [4, MC('Al revisar, Zoe borró todas las veces que decía «Ana» y ahora no se entiende si habla de Ana o de su tía. ¿Qué debe hacer?', ['Volver a nombrar donde hace falta para evitar la confusión', 'Dejarlo así, porque toda repetición está mal', 'Agregar muchos pronombres iguales en cada oración'], 'Volver a nombrar donde hace falta para evitar la confusión', 'Algunas repeticiones ayudan.', 'error')],
]

def mezclar_pregunta(q):
    """La app muestra en el orden guardado las opciones de elegir varias, clasificar, ordenar y el intruso: acá se mezclan (siempre igual)."""
    az = random.Random(q['p'])
    def mez(lista, vale):
        l = list(lista)
        for _ in range(200):
            az.shuffle(l)
            if vale(l): break
        return l
    t = q['t']
    if t == 'multi_select':
        c = set(q['r']['correctas']); q['o'] = mez(q['o'], lambda l: set(l[:len(c)]) != c)
    elif t == 'odd_one_out':
        q['o'] = mez(q['o'], lambda l: l[0] != q['r']['correcta'])
    elif t == 'classify':
        cat = q['r']['categorias']
        def vale(l):
            seq = [cat[x] for x in l]
            return sum(a != b for a, b in zip(seq, seq[1:])) >= min(len(set(seq)), len(seq) - 1)
        q['o']['elementos'] = mez(q['o']['elementos'], vale)
    elif t == 'ordering':
        o = q['r']['orden']; n = len(o)
        malas = [o[i:] + o[:i] for i in range(n)] + [o[::-1]]
        q['o'] = mez(o, lambda l: l not in malas)

def ajustar(L, A, E):
    def f(M):
        for q in [q for v in A.values() for q in v] + [q for _, q in E]: mezclar_pregunta(q)
        M['act'] = A
        M['examen'] = E
        M['actualizar_preguntas'] = True
        M.pop('mudado', None)
        for k in L:
            M['niveles'][k]['leccion'] = L[k]
    return f

TOD = {13: (L13, A13, E13), 14: (L14, A14, E14), 15: (L15, A15, E15)}
solo = [int(x) for x in sys.argv[1:]] or [13, 14, 15]
for n in solo:
    L, A, E = TOD[n]
    print('=== MISIÓN', n)
    guardar(os.path.join(RAIZ, f'contenido/lengua-1/mision-{n}/mision-{n}.json'), ajustes=ajustar(L, A, E))
