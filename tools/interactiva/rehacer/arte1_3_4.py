# Arte y Comunicación I · Misiones 3 y 4 (COMUNES): lección interactiva, actividades, generales, examen y carpeta.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.dirname(__file__))
from armar import *
from lengua1_1_2 import MC, TF, ORD, UNI, CLA, MS, KW, FB, ODD
RAIZ = os.path.join(os.path.dirname(__file__), '..', '..', '..')
def NUM(p, v, e, n='aplicar'): return {"t": "numeric", "p": p, "o": {}, "r": {"acepta": [v]}, "e": e, "n": n}
def ERR(p, seg, i, e): return {"t": "tap_text", "p": '[[error]] ' + p, "o": {"segmentos": seg, "modo": "lineas"}, "r": {"tocar": [i]}, "e": e, "n": 'error'}
def TABLA(p, cols, filas, celdas, e, n='aplicar'): return {"t": "table_fill", "p": '[[comparativa]] ' + p, "o": {"columnas": cols, "filas": filas}, "r": {"celdas": celdas}, "e": e, "n": n}
def X(motor, consigna, items, **k): return m(motor, consigna=consigna, items=items, **k)
def O(cons, lista): return X('ordenar_x', cons, [{'lista': lista}])
def U(cons, pares): return X('unir_x', cons, [{'pares': pares}])
def EL(items): return X('elegir_x', 'Elegí la respuesta correcta.', [{'cons': c, 'ops': o, 'ayuda': a} for c, o, a in items])
def CL(cons, cajas, items): return X('clasificar_x', cons, items, cajas=cajas, cuantos=6)
def ESQ(nombre, cols, filas, cierre): return m('esquema', items=[{'nombre': nombre, 'cols': cols, 'filas': filas, 'cierre': cierre}])
def REC(nombre, ficha, est): return m('recorrido', items=[{'nombre': nombre, 'ficha': ficha, 'est': est}])
def CIC(nombre, et): return m('ciclo', items=[{'nombre': nombre, 'et': [[a, b, c, ''] for a, b, c in et]}])

# Regla: en una misión cada ejemplo usa un dibujo distinto (no se parte un mismo dibujo en dos pantallas).

# ============ MISIÓN 3 · El color ============
L3 = {
'1': {'temas': [
 T('Mezclar pigmentos', m('mezcla_color'), m('mezcla_color_x'),
   ('Color pigmento', 'Es el color que está en pinturas, témperas y tintas, y que podemos mezclar sobre una hoja o una tela.'),
   'Vemos rojo una manzana porque su superficie devuelve esa parte de la luz y se queda con el resto. Cada pintura que agregás a una mezcla retiene todavía más luz. Por eso, cuando juntás muchas, el resultado suele apagarse y acercarse a un marrón o un gris.',
   ['Mezclar oscurece.', 'La proporción cambia el resultado.']),
 T('El orden del círculo', m('armonias', parte='circulo'),
   CL('¿Qué clase de color es cada uno, según la mezcla de pinturas?', ['Primario', 'Secundario', 'Terciario'], [['Rojo', 0], ['Amarillo', 0], ['Naranja', 1], ['Violeta', 1], ['Verde azulado', 2], ['Rojo anaranjado', 2]]),
   ('Círculo cromático', 'Es un esquema que ubica los colores en ronda para mostrar cómo se relacionan unos con otros.'),
   'En la pintura tradicional se parte del rojo, el amarillo y el azul. Al unir dos de ellos aparece un secundario, y si después sumás un primario con su vecino obtenés un terciario. La posición de cada uno en la ronda cuenta de dónde viene.',
   ['Tres de partida.', 'Los terciarios quedan en el medio.']),
 T('Aclarar y oscurecer', m('escala_tonos'),
   O('Pintaste cinco muestras de verde. Ordenalas de la más clara a la más oscura.', ['Verde con muchísimo blanco', 'Verde con un poco de blanco', 'Verde tal como sale del pomo', 'Verde con una pizca de rojo', 'Verde con bastante rojo']),
   ('Tono', 'Es cada versión más clara o más oscura que se puede conseguir a partir de un mismo color de partida.'),
   'Para aclarar se suele agregar blanco de a poco. Para oscurecer conviene sumar muy poca cantidad de un color profundo o del opuesto, porque el negro puro a veces ensucia la mezcla. Probar en un papel aparte te muestra cuánto cambia con cada agregado.',
   ['Blanco para aclarar.', 'Oscurecé de a muy poco.'])],
 'recuerda': [
   R('Primario', 'Es el color de pigmento que se toma como punto de partida y no se consigue mezclando otros.', 'el amarillo'),
   R('Secundario', 'Es el color que resulta de unir dos primarios en la misma mezcla.', 'el verde'),
   R('Terciario', 'Es el color que sale de unir un primario con un secundario que está al lado.', 'el azul verdoso'),
   R('Proporción', 'Es la cantidad de cada pintura que ponés en una mezcla comparada con las otras.', 'dos partes de azul y una de rojo')]},
'2': {'temas': [
 T('Cálidos y fríos', m('temperatura_color'),
   CL('¿La pintura se describe con colores cálidos o fríos?', ['Cálidos', 'Fríos'], [['Una fogata naranja y roja', 0], ['Un campo de girasoles amarillos', 0], ['Un tejado rojo al mediodía', 0], ['Un glaciar celeste', 1], ['El fondo del mar azul', 1], ['Un bosque verde azulado en sombra', 1]]),
   ('Temperatura del color', 'Es la sensación de calor o de frescura que solemos asociar con cada zona del círculo cromático.'),
   'No se mide con un termómetro: es una asociación. Los rojos, naranjas y amarillos recuerdan al fuego y al sol, mientras que muchos azules, verdes y violetas hacen pensar en el agua o la sombra. En un paisaje, esta diferencia ayuda a separar lo cercano de lo lejano.',
   ['Los cálidos suelen avanzar.', 'Los fríos suelen alejarse.']),
 T('Los opuestos del círculo', m('complementarios'), m('armonias_x'),
   ('Colores complementarios', 'Son los dos colores que quedan enfrentados en el círculo cromático y que, puestos juntos, se realzan.'),
   'Pegados uno al otro, cada uno hace que el otro parezca más intenso. Por eso sirven cuando querés que algo salte a la vista, como un cartel o un detalle importante. En cambio, si los mezclás como pintura, se apagan entre sí y aparece un tono agrisado o amarronado.',
   ['Juntos contrastan.', 'Mezclados se apagan.']),
 T('Tres maneras de combinar', m('armonia_flor'),
   U('Uní cada combinación de un paisaje con la armonía que usa.', [['Verde, verde azulado y azul', 'análoga'], ['Azul y naranja', 'complementaria'], ['Rosa claro, rojo y bordó', 'monocromática']]),
   ('Armonía', 'Es una manera de elegir y combinar colores siguiendo una relación entre ellos para que la imagen funcione como conjunto.'),
   'No hay una sola que sirva siempre. Una combinación de vecinos suele sentirse tranquila y unida, una de opuestos genera mucho contraste y la que usa un único color se apoya en las diferencias entre claro y oscuro. Elegís según lo que quieras lograr.',
   ['Vecinos, opuestos o uno solo.', 'La intención decide.'])],
 'recuerda': [
   R('Contraste', 'Es la diferencia que se nota entre dos colores cuando están uno junto al otro.', 'amarillo sobre violeta'),
   R('Análogos', 'Son colores que están uno al lado del otro en la ronda cromática.', 'naranja y amarillo'),
   R('Monocromático', 'Es lo que se resuelve con un único color, usando sus versiones claras y oscuras.', 'un dibujo todo en azules'),
   R('Protagonista', 'Es el color o la forma que conviene que llame primero la atención.', 'una flor roja entre hojas')]},
'3': {'temas': [
 T('Lo que un color despierta', m('color_emocion'), m('color_emocion_x'),
   ('Asociación de color', 'Es la relación que una persona hace entre un color y una sensación, un recuerdo o una idea.'),
   'El mismo paisaje puede sentirse alegre, sereno o inquietante según cómo se lo pinte. Sin embargo, ninguna de estas respuestas es obligatoria: influyen la experiencia de quien mira, los otros colores que aparecen alrededor y la escena que se está mostrando.',
   ['El color cambia el clima.', 'No todos sienten lo mismo.']),
 T('Significados que cambian', ESQ('Un color según dónde aparece', ['Dónde aparece', 'Color', 'Qué suele indicar'], [['Un semáforo', 'rojo', 'detenerse'], ['Una tarjeta del Día de los Enamorados', 'rojo', 'afecto'], ['Una planilla de gastos', 'rojo', 'algo en negativo'], ['La camiseta de un club', 'rojo', 'identidad del equipo']], 'El contexto cambia lo que un color comunica.'),
   EL([('En un país el blanco se usa en casamientos y en otro en despedidas. ¿Qué muestra eso?', ['Que su significado depende de la cultura', 'Que uno de los dos países se equivoca', 'Que el blanco no es un color'], 'Pensá quién le da el sentido.'), ('Vas a diseñar para una comunidad que no conocés. ¿Qué conviene hacer con un color simbólico?', ['Averiguar qué significa para esa comunidad', 'Suponer que significa lo mismo que para vos', 'Elegirlo al azar'], 'Antes de suponer, informate.'), ('Un cartel rojo en una ruta y un moño rojo en un regalo, ¿comunican lo mismo?', ['No, cambia el contexto', 'Sí, porque el color es igual', 'Sí, siempre indica peligro'], 'Mirá dónde está cada uno.')]),
   ('Valor simbólico', 'Es el sentido que un grupo de personas le atribuye a un color y que va más allá de su aspecto.'),
   'Estos significados se aprenden viviendo en una comunidad y pueden transformarse con el paso del tiempo. Aparecen en banderas, uniformes, celebraciones y señales. Por eso, al interpretar una imagen conviene preguntarse quién la hizo, para quién y en qué situación se usa.',
   ['Se aprende en comunidad.', 'Puede cambiar con el tiempo.']),
 T('Elegir con intención', m('intencion_cartel'),
   CL('Querés pintar un rincón de descanso. ¿Cada decisión ayuda o complica?', ['Ayuda', 'Complica'], [['Usar azules y verdes suaves', 0], ['Dejar zonas claras y despejadas', 0], ['Preguntar a quienes lo van a usar', 0], ['Sumar muchos rojos intensos en todas partes', 1], ['Poner diez colores fuertes que compiten', 1], ['Elegir sin pensar en quién lo usa', 1]]),
   ('Intención', 'Es el propósito que tiene quien crea una imagen y que guía las decisiones sobre qué colores usar.'),
   'Antes de abrir las pinturas ayuda escribir en una frase qué querés que sienta o entienda quien mire. Con esa frase podés evaluar cada color: si acompaña, se queda, y si la contradice, se cambia. Después, la reacción de otra persona te dice si se entendió.',
   ['Primero el mensaje.', 'Después se comprueba.'])],
 'recuerda': [
   R('Cultura', 'Es el conjunto de costumbres e ideas que comparte un grupo de personas.', 'las fiestas de un pueblo'),
   R('Contexto', 'Es la situación y el lugar en que aparece algo y que ayuda a entenderlo.', 'un rojo en un semáforo'),
   R('Clima', 'Es la sensación general que produce una imagen en quien la mira.', 'un paisaje sereno'),
   R('Mensaje', 'Es la idea o la sensación que quien crea quiere hacer llegar.', 'invitar a leer')]},
'4': {'temas': [
 T('Armar una paleta', REC('La paleta de una tapa de cuento', '🎨', [['Propósito', '🎯', 'definir que el cuento es de misterio', 'una intención'], ['Dominante', '🟦', 'elegir el color que más se va a ver', 'una base'], ['Apoyos', '🤝', 'sumar dos que acompañen al principal', 'un conjunto'], ['Acento', '✨', 'agregar un toque chico que resalte', 'una paleta lista']]),
   O('Vas a elegir la paleta para el cartel de una huerta. Ordená las decisiones.', ['Definir qué querés transmitir', 'Elegir el color que va a dominar', 'Sumar los colores de apoyo', 'Agregar un acento pequeño']),
   ('Paleta', 'Es el grupo reducido de colores que elegís antes de empezar y con el que vas a resolver toda la obra.'),
   'Trabajar con pocas opciones ayuda a que las partes se vean relacionadas y evita decidir de nuevo a cada pincelada. Dentro de ese grupo todavía hay mucha variedad, porque cada color puede aclararse, oscurecerse o mezclarse con los otros que elegiste.',
   ['Pocos colores dan unidad.', 'Cada uno cumple un papel.']),
 T('Cuánto lugar ocupa cada color', m('paleta_obra'), m('paleta_obra_x'),
   ('Color dominante', 'Es el que ocupa la mayor superficie de una obra y por eso marca la impresión general que da.'),
   'Los apoyos ocupan menos y le dan variedad sin quitarle el primer lugar. El acento aparece en una zona muy chica y, como es distinto del resto, atrae la mirada. Las cantidades que a veces se sugieren son orientativas y podés modificarlas según tu idea.',
   ['El acento ocupa poco.', 'La cantidad cambia el efecto.']),
 T('Probar y ajustar', m('hoja_pruebas'),
   EL([('En tu prueba, un amarillo tapa todo lo demás. ¿Qué probarías primero?', ['Usar menos cantidad de ese amarillo y volver a mirar', 'Cambiar todos los colores a la vez', 'Pintar la obra final igual'], 'Un cambio por vez.'), ('¿Por qué conviene probar en una hoja aparte?', ['Porque permite corregir sin arruinar la obra', 'Porque así la obra no necesita colores', 'Porque la pintura no cambia al secarse'], 'Pensá en lo que se puede arreglar.'), ('Cambiaste dos cosas a la vez y mejoró. ¿Qué problema te queda?', ['No sabés cuál de los dos cambios sirvió', 'La prueba ya no se puede mirar', 'Los colores dejan de combinar'], 'Compará con un solo cambio.')]),
   ('Hoja de pruebas', 'Es un papel aparte donde se ensayan las mezclas y las combinaciones antes de pintar la obra definitiva.'),
   'Allí los colores se ven unos al lado de otros, que es distinto de mirarlos por separado en sus pomos. Anotar qué mezcla hiciste te permite repetirla más tarde. Conviene esperar a que seque, porque algunas pinturas cambian un poco su aspecto.',
   ['Anotá cada mezcla.', 'Cambiá una cosa por vez.'])],
 'recuerda': [
   R('Apoyo', 'Es el color que acompaña al principal y suma variedad sin competir.', 'un verde junto al azul'),
   R('Acento', 'Es el toque pequeño y distinto que atrae la mirada hacia un punto.', 'una ventana naranja'),
   R('Unidad', 'Es la sensación de que las partes de una obra pertenecen al mismo conjunto.', 'colores repetidos'),
   R('Ensayo', 'Es un intento previo que sirve para decidir antes de hacer la versión final.', 'una muestra pintada')]},
}

A3 = {
'1': [
 MC('[[mezclar:#F28C28]] Querés conseguir este naranja con témperas. ¿Qué mezcla elegís?', ['1 rojo + 1 amarillo', '3 azul + 1 rojo', '2 amarillo + 2 azul'], '1 rojo + 1 amarillo', 'El naranja sale del rojo y el amarillo.'),
 ERR('Bautista contó cómo mezcló. Tocá la frase equivocada.', ['Uní azul con amarillo y salió verde.', 'Después sumé muchos colores para que quedara más luminoso.', 'Anoté cuánto puse de cada uno.', 'Probé la mezcla en un papel aparte.'], 1, 'Cada pigmento que sumás tiende a oscurecer.'),
 CLA('[[esquema]] Completá el esquema de colores pigmento.', ['Primario', 'Secundario'], [('Azul', 'Primario'), ('Amarillo', 'Primario'), ('Verde', 'Secundario'), ('Naranja', 'Secundario')], 'El secundario une dos primarios.'),
 UNI('[[memorama]] Uní cada mezcla con su resultado.', [('Rojo y azul', 'violeta'), ('Azul y amarillo', 'verde'), ('Azul y mucho blanco', 'celeste'), ('Rojo y mucho blanco', 'rosa')], 'Mezcla de dos colores o de un color con blanco.')],
'2': [
 MS('[[paleta]] Vas a pintar un atardecer con tres colores cálidos. Marcalos en el círculo.', ['Rojo', 'Naranja', 'Amarillo', 'Azul', 'Verde', 'Violeta'], ['Rojo', 'Naranja', 'Amarillo'], 'Los cálidos son rojos, naranjas y amarillos.', 'aplicar'),
 CLA('[[balanza]] En un volante quieren letras verdes sobre fondo rojo. Pesá cada argumento.', ['A favor', 'En contra'], [('Los opuestos llaman mucho la atención', 'A favor'), ('El conjunto se ve muy llamativo', 'A favor'), ('En letra chica puede cansar la vista', 'En contra'), ('Si tienen la misma claridad, cuesta leer', 'En contra')], 'Contraste de color y legibilidad no son lo mismo.', 'analizar'),
 UNI('[[causas]] Uní cada decisión con lo que suele producir.', [('Usar solo azules', 'un conjunto muy unido'), ('Poner naranja sobre azul', 'un contraste fuerte'), ('Pintar las montañas lejanas de azul', 'sensación de distancia'), ('Mezclar rojo con verde', 'un tono apagado')], 'Pensá en cada efecto.'),
 TABLA('Escribí el complementario de cada color.', ['Color', 'Complementario'], [['Rojo', ''], ['Azul', ''], ['Amarillo', '']], {'1|Complementario': ['verde'], '2|Complementario': ['naranja', 'anaranjado'], '3|Complementario': ['violeta', 'morado']}, 'Son los que quedan enfrentados.')],
'3': [
 MS('[[chequeo]] «¡El violeta pone triste a todo el mundo, en todos los países! Nunca lo uses».', ['Generaliza a todas las personas', 'No tiene en cuenta el contexto ni la cultura', 'Menciona un color', 'Usa signos de exclamación'], ['Generaliza a todas las personas', 'No tiene en cuenta el contexto ni la cultura'], 'Las asociaciones no son universales.'),
 CLA('[[esquema]] ¿La frase habla de lo que se ve o de lo que una persona asocia?', ['Se ve', 'Se asocia'], [('La puerta es amarilla', 'Se ve'), ('El cielo tiene un azul oscuro', 'Se ve'), ('Ese gris me recuerda la lluvia', 'Se asocia'), ('El verde me da tranquilidad', 'Se asocia')], 'Lo asociado puede cambiar entre personas.'),
 MC('Una heladería quiere un cartel que haga pensar en frescura. ¿Qué combinación es más coherente con esa intención?', ['Celestes y verdes claros', 'Rojos y naranjas intensos', 'Marrones muy oscuros'], 'Celestes y verdes claros', 'Los fríos claros suelen asociarse con lo fresco.', 'analizar'),
 ORD('[[etapas]] Ordená cómo elegir los colores de un mural escolar.', ['Acordar qué quieren comunicar', 'Proponer colores para ese mensaje', 'Mostrar bocetos a otras personas', 'Ajustar según lo que entendieron'], 'Del propósito a la comprobación.')],
'4': [
 CLA('[[balanza]] ¿Conviene pintar un cartel con doce colores distintos? Pesá cada argumento.', ['A favor', 'En contra'], [('Ofrece mucha variedad', 'A favor'), ('Permite diferenciar muchas partes', 'A favor'), ('Cuesta que se vea como un conjunto', 'En contra'), ('El dato principal puede perderse', 'En contra')], 'Una paleta reducida suele dar unidad.', 'analizar'),
 UNI('[[causas]] Uní cada acción con lo que permite lograr.', [('Elegir pocos colores', 'dar unidad'), ('Reservar un acento', 'marcar un punto'), ('Anotar las mezclas', 'poder repetirlas'), ('Cambiar una cosa por vez', 'saber qué sirvió')], 'Cada acción tiene un para qué.'),
 NUM('[[problema]] Un afiche tiene 100 cuadraditos: 60 del color dominante, 30 de apoyos y el resto de acento. ¿Cuántos son de acento?', 10, '100 − 60 − 30 = 10.'),
 ERR('Abril explicó su paleta. Tocá la frase equivocada.', ['Primero pensé qué quería transmitir.', 'Elegí un color principal.', 'Puse el acento en más de la mitad de la hoja.', 'Probé los colores juntos antes de pintar.'], 2, 'El acento ocupa muy poco.')],
'5': [
 ORD('[[etapas]] Vas a pintar la tapa de tu carpeta. Ordená el trabajo.', ['Decidir qué querés transmitir', 'Armar la paleta', 'Probarla en una hoja aparte', 'Pintar la tapa'], 'Del propósito a la obra.'),
 MS('[[paleta]] Querés una armonía análoga que vaya del amarillo al rojo pasando por el medio. Marcá esos tres colores.', ['Amarillo', 'Naranja', 'Rojo', 'Azul', 'Verde', 'Violeta'], ['Amarillo', 'Naranja', 'Rojo'], 'Los análogos son vecinos.', 'aplicar'),
 TABLA('Escribí CÁLIDO o FRÍO.', ['Color', 'Temperatura'], [['Naranja', ''], ['Azul', '']], {'1|Temperatura': ['cálido', 'calido'], '2|Temperatura': ['frío', 'frio']}, 'Se asocian con el fuego o con el agua.'),
 MC('Dos personas sienten cosas distintas ante el mismo cuadro verde. ¿Qué corresponde pensar?', ['Que las asociaciones pueden variar y cada una puede explicar la suya', 'Que una de las dos vio mal el color', 'Que el verde no transmite nada'], 'Que las asociaciones pueden variar y cada una puede explicar la suya', 'La experiencia de cada persona influye.', 'analizar')],
}

E3 = [
 [1, MC('Se terminó la témpera verde. ¿Qué dos pinturas unirías para reemplazarla?', ['Azul y amarillo', 'Rojo y amarillo', 'Rojo y azul'], 'Azul y amarillo', 'Dos primarios dan un secundario.', 'aplicar')],
 [1, CLA('Clasificá cada color pigmento.', ['Primario', 'Secundario'], [('Rojo', 'Primario'), ('Azul', 'Primario'), ('Violeta', 'Secundario'), ('Verde', 'Secundario')], 'El secundario une dos primarios.')],
 [1, MC('Tu rosa quedó demasiado claro. ¿Qué agregás para acercarlo al rojo de partida?', ['Más rojo', 'Más blanco', 'Agua y blanco'], 'Más rojo', 'La proporción decide el tono.', 'analizar')],
 [2, FB('Los colores enfrentados en el círculo cromático se llaman ___.', [['complementarios', 'colores complementarios']], 'Juntos se realzan.')],
 [2, MC('Una pintura usa solo azul marino, azul y celeste. ¿Qué armonía tiene?', ['Monocromática', 'Complementaria', 'No tiene ninguna'], 'Monocromática', 'Es un solo color con claros y oscuros.', 'aplicar')],
 [2, TF('Dos colores vecinos en el círculo forman el contraste más fuerte posible.', 'Falso', 'El contraste fuerte de color lo dan los opuestos.', 'error')],
 [3, MC('En una señal de tránsito y en un adorno de fiesta aparece el rojo. ¿Qué ayuda a saber qué comunica cada uno?', ['El contexto en que aparece', 'El nombre de la pintura', 'El tamaño del pincel'], 'El contexto en que aparece', 'La situación orienta el sentido.', 'analizar')],
 [3, MS('Elegí las DOS cosas que pueden influir en lo que un color significa para alguien.', ['Su cultura', 'Sus experiencias', 'El precio del papel', 'La marca de la regla'], ['Su cultura', 'Sus experiencias'], 'El sentido se aprende y se vive.')],
 [3, ORD('Ordená cómo decidir el color de una invitación.', ['Pensar qué clima querés dar', 'Elegir colores que lo acompañen', 'Mostrarla a alguien', 'Corregir si se entendió otra cosa'], 'Intención, elección y prueba.')],
 [4, MC('En tu paisaje el verde ocupa casi todo y hay una sola flor roja diminuta. ¿Qué papel cumple el rojo?', ['Acento', 'Dominante', 'Fondo'], 'Acento', 'Ocupa poco y resalta.', 'aplicar')],
 [4, FB('El conjunto reducido de colores que elegís para una obra se llama ___.', [['paleta', 'la paleta']], 'Se arma antes de pintar.')],
 [4, TF('Si una prueba no funciona, conviene cambiar todo a la vez para saber qué falló.', 'Falso', 'Conviene cambiar una cosa por vez.', 'error')],
]

CARP3 = {
'1': [('Une quiere violeta y tiene témperas roja, amarilla y azul. ¿Qué dos mezcla?', ['rojo y azul', 'azul y rojo', 'el rojo y el azul', 'roja y azul'], 'Rojo y azul.', 'aplicar'),
      ('Un celeste le quedó muy pálido a Ciro. Para acercarlo al azul del pomo, ¿qué agrega: azul o blanco?', ['azul', 'más azul', 'mas azul'], 'Azul.', 'aplicar'),
      ('Una mezcla se hizo con un primario y el secundario que está a su lado. ¿Qué clase de color es?', ['terciario', 'un terciario', 'color terciario'], 'Terciario.', 'analizar'),
      ('Pía asegura que mezclando todas sus témperas va a conseguir pintura blanca. Al sumar tantos pigmentos, ¿la mezcla tiende a aclararse o a oscurecerse?', ['a oscurecerse', 'oscurecerse', 'se oscurece'], 'A oscurecerse.', 'error')],
'2': [('En un afiche hay un sol naranja. ¿Qué color de fondo, su complementario, lo haría resaltar?', ['azul', 'el azul', 'un azul'], 'Azul.', 'aplicar'),
      ('Un dibujo usa amarillo, naranja claro y naranja, que son vecinos. ¿Qué armonía es?', ['analoga', 'análoga', 'armonia analoga', 'armonía análoga'], 'Análoga.', 'aplicar'),
      ('En un paisaje, las sierras lejanas se pintan azuladas y el pasto cercano, amarillo. ¿Qué cualidad del color ayuda a separar las distancias: la temperatura o el nombre?', ['temperatura', 'la temperatura'], 'La temperatura.', 'analizar'),
      ('Gino asegura que rojo y naranja son complementarios porque se parecen. ¿Son vecinos u opuestos en el círculo?', ['vecinos', 'son vecinos'], 'Son vecinos.', 'error')],
'3': [('Un grupo prepara un cartel para pedir silencio en la biblioteca y duda entre celestes suaves y rojos brillantes. ¿Cuáles acompañan mejor un clima de calma?', ['celestes suaves', 'los celestes suaves', 'celestes', 'los celestes'], 'Los celestes suaves.', 'aplicar'),
      ('En la bandera de un club, sus socios le dan a un color un sentido propio. ¿Cómo se llama ese valor: simbólico o decorativo?', ['simbolico', 'simbólico', 'valor simbolico', 'valor simbólico'], 'Simbólico.', 'aplicar'),
      ('Para entender qué comunica un moño negro, ¿conviene mirar el contexto o solamente el pigmento con que se hizo?', ['el contexto', 'contexto'], 'El contexto.', 'analizar'),
      ('Eva afirma que el amarillo significa alegría para todas las personas del mundo. ¿Esa asociación es universal o puede variar?', ['puede variar', 'varia', 'varía', 'puede cambiar'], 'Puede variar.', 'error')],
'4': [('En un cartel, el azul cubre la mayor parte. ¿Qué papel cumple: dominante o acento?', ['dominante', 'el dominante', 'color dominante'], 'Dominante.', 'aplicar'),
      ('Mora quiere que el precio de la rifa se vea enseguida y usa un color distinto en un círculo chico. ¿Ese color es el acento o el dominante?', ['acento', 'el acento'], 'El acento.', 'aplicar'),
      ('Antes de pintar un mural, ¿dónde conviene ensayar la combinación: en una hoja aparte o directamente en la pared final?', ['en una hoja aparte', 'hoja aparte', 'una hoja aparte', 'en la hoja aparte'], 'En una hoja aparte.', 'analizar'),
      ('Lautaro cambió los cuatro colores de una vez y no sabe cuál arregló el problema. ¿De a cuántos cambios por prueba le convenía avanzar? Respondé con un número.', ['1', 'uno'], '1.', 'error')],
}

# ============ MISIÓN 4 · Textura y materia ============
L4 = {
'1': {'temas': [
 T('La superficie de las cosas', m('textura', parte='que'),
   EL([('¿Cuál de estas palabras describe una textura?', ['Áspera', 'Lejana', 'Ruidosa'], 'Pensá en la superficie.'), ('Una piedra de río gastada por el agua suele tener una superficie…', ['Lisa', 'Espinosa', 'Peluda'], 'El agua la fue puliendo.'), ('¿Qué mirás para describir la textura de una canasta?', ['Cómo es su superficie', 'Cuánto cuesta', 'Quién la usa'], 'La textura está en lo que se ve y se toca.')]),
   ('Textura', 'Es la cualidad de una superficie que podemos reconocer al tocarla o al mirarla, como lo liso o lo rugoso.'),
   'Está en la corteza de un árbol, en una toalla, en una pared o en la cáscara de una naranja. Para describirla solemos usar palabras como suave, áspera, granulada o escamosa. Observar de cerca ayuda a encontrar diferencias que de lejos no se notan.',
   ['Se toca o se mira.', 'Tiene palabras propias.']),
 T('La que se toca y la que se ve', m('tactil_visual'), m('textura_x'),
   ('Textura táctil', 'Es la que tiene relieve real, de modo que las diferencias de la superficie se pueden sentir con las manos.'),
   'Existe también la textura visual: parece tener relieve, pero la superficie donde está representada puede ser completamente lisa. Una fotografía de arena o una madera dibujada son ejemplos. En una misma obra podés encontrar las dos, según los materiales que se hayan usado.',
   ['Táctil: relieve real.', 'Visual: parece tenerlo.']),
 T('Dibujar una superficie', m('textura_dibujada'),
   U('Uní cada superficie que querés dibujar con las marcas que probarías.', [['El pelo de un gato', 'líneas cortas y finas'], ['La arena de una playa', 'muchos puntos pequeños'], ['El agua de un lago', 'ondas horizontales'], ['El techo de tejas', 'curvas repetidas en filas']]),
   ('Textura visual', 'Es la apariencia de una superficie lograda con puntos, líneas, manchas o colores sobre un plano que puede ser liso.'),
   'Para crearla, mirá el objeto y elegí una marca que se le parezca. Después repetila cambiando el tamaño, la distancia o la presión del lápiz, porque en las superficies reales rara vez todo es idéntico. Una prueba pequeña te muestra si se reconoce.',
   ['Se repiten marcas.', 'Las variaciones la hacen creíble.'])],
 'recuerda': [
   R('Relieve', 'Es la parte de una superficie que sobresale respecto de lo que la rodea.', 'las vetas gastadas de una tabla'),
   R('Rugosa', 'Se dice de la superficie que tiene arrugas o irregularidades que se notan.', 'la corteza de un pino'),
   R('Granulada', 'Se dice de la superficie que parece o está formada por pequeños granos.', 'la arena gruesa'),
   R('Trama', 'Es el conjunto de marcas o hilos que se cruzan o repiten en una superficie.', 'una arpillera')]},
'2': {'temas': [
 T('Frotage: copiar un relieve', m('tecnicas_mixtas', modo='frotage'),
   O('Vas a hacer un frotage de una rejilla. Ordená los pasos.', ['Elegir una superficie con relieve', 'Apoyar un papel fino encima', 'Sujetar el papel para que no se corra', 'Frotar con el lápiz de costado']),
   ('Frotage', 'Es una técnica que registra el relieve de una superficie al frotar un lápiz o un crayón sobre un papel apoyado en ella.'),
   'Las partes que sobresalen reciben más material y por eso quedan más marcadas que las hundidas. Funciona bien con monedas, tablas, suelas limpias o canastos. El resultado puede guardarse como muestra, o recortarse para formar parte de otra imagen más grande.',
   ['El papel queda quieto.', 'El relieve aparece al frotar.']),
 T('Collage: componer pegando', REC('Un collage de una ciudad', '🏙️', [['Juntar', '🗂️', 'reunir recortes de revistas, telas y papeles', 'unos materiales'], ['Recortar', '✂️', 'dar a cada trozo la forma que hace falta', 'unas piezas'], ['Probar', '🔀', 'mover las piezas sin pegarlas todavía', 'una composición'], ['Pegar', '🧴', 'fijar cada capa sobre el soporte', 'un collage']]),
   m('tecnicas_mixtas_x'),
   ('Collage', 'Es una obra que se compone pegando sobre un soporte fragmentos de distintos materiales, como papeles, telas o fotografías.'),
   'Un recorte puede cambiar de significado cuando se lo ubica junto a otros: una foto de hojas puede convertirse en el pelo de un personaje. Mover las piezas antes de fijarlas permite probar varias ubicaciones y elegir la que mejor comunica la idea.',
   ['Se reúnen fragmentos.', 'Se prueba antes de pegar.']),
 T('Ensamblaje: unir en volumen', m('escultura', parte='ensamblar'),
   CL('¿La obra descripta es un frotage, un collage o un ensamblaje?', ['Frotage', 'Collage', 'Ensamblaje'], [['La marca de un encaje copiada con crayón', 0], ['La textura de una pared registrada con lápiz', 0], ['Un rostro hecho con recortes pegados en una hoja', 1], ['Un paisaje de papeles de diario encolados', 1], ['Un robot armado con cajas y tapas', 2], ['Un pájaro hecho uniendo cucharas y alambre', 2]]),
   ('Ensamblaje', 'Es una obra con volumen que se arma al unir objetos, piezas o fragmentos que ya existían antes.'),
   'A diferencia de una imagen plana, ocupa espacio y puede verse distinta desde cada lado. Quien la arma tiene que pensar cómo va a sostenerse y qué unión resiste el peso. Los objetos conservan algo de su aspecto, pero juntos forman otra cosa.',
   ['Tiene volumen.', 'Las uniones deben resistir.'])],
 'recuerda': [
   R('Registrar', 'Es dejar en un papel la huella o los datos de algo para volver a verlos.', 'la marca de una rejilla'),
   R('Fragmento', 'Es una parte o un pedazo separado de algo más grande.', 'un recorte de revista'),
   R('Volumen', 'Es el espacio que ocupa un cuerpo con alto, ancho y profundidad.', 'una caja'),
   R('Unión', 'Es la manera en que dos piezas quedan sujetas una con la otra.', 'un nudo de alambre')]},
'3': {'temas': [
 T('El soporte cambia el resultado', m('soportes'), m('soportes_x'),
   ('Soporte', 'Es la superficie sobre la que se realiza una obra y que recibe los materiales que usa quien la crea.'),
   'El material es aquello que se aplica o se agrega, como grafito, tinta o acrílico. Una misma línea puede verse pareja en un lugar y cortada en otro, porque la superficie también participa. Por eso conviene pensar los dos juntos antes de empezar.',
   ['El soporte recibe.', 'El material se aplica.']),
 T('Elegir según el trabajo', ESQ('Qué soporte conviene probar', ['Si vas a…', 'Soporte para probar', 'Por qué'], [['dibujar detalles con lápiz', 'papel liso', 'permite trazos parejos'], ['pintar con acuarela', 'papel grueso para agua', 'aguanta mejor la humedad'], ['pegar tapas y maderitas', 'cartón rígido', 'sostiene el peso'], ['pintar con acrílico una obra grande', 'lienzo preparado', 'es firme y recibe la pintura']], 'Una prueba pequeña confirma la elección.'),
   U('Uní cada problema con lo que le conviene probar a quien crea.', [['La hoja se arruga con agua', 'un papel más grueso'], ['El collage pesado se dobla', 'un cartón rígido'], ['La pintura no se adhiere bien', 'una capa de base'], ['Las vetas tapan un detalle', 'una zona más lisa']]),
   ('Base', 'Es una capa preparatoria que se coloca sobre algunos soportes para que reciban mejor la pintura u otros materiales.'),
   'No todos la necesitan, y el tipo adecuado depende de la superficie y de la pintura. También importan el peso de lo que se va a pegar y la cantidad de agua que se usará. Leer las indicaciones del envase y probar en un trozo ayuda.',
   ['Importan el peso y el agua.', 'Algunos piden preparación.']),
 T('Reutilizar materiales', m('reciclado'),
   O('Vas a hacer un relieve con cartones de envases. Ordená el trabajo.', ['Juntar cartones y limpiarlos', 'Separarlos por tamaño', 'Acomodarlos sin pegar', 'Pegarlos sobre una base firme']),
   ('Material reutilizado', 'Es un objeto o un resto que ya tuvo un uso y que vuelve a emplearse, en este caso como parte de una obra.'),
   'Tapitas, retazos y cartones aportan colores, formas y superficies que no hace falta fabricar. Antes de usarlos hay que revisar que estén limpios, secos y que no tengan bordes que lastimen. Además, la elección de un descarte puede sumar un mensaje sobre el consumo.',
   ['Limpios, secos y seguros.', 'También comunican.'])],
 'recuerda': [
   R('Lienzo', 'Es una tela, generalmente tensada y preparada, que se usa para pintar.', 'un cuadro en un bastidor'),
   R('Grano', 'Es el pequeño relieve que tienen algunos papeles y que afecta el trazo.', 'una hoja para acuarela'),
   R('Veta', 'Es el dibujo de líneas que la madera muestra de manera natural.', 'las rayas de una tabla'),
   R('Adherir', 'Es lograr quedar bien pegado o sujeto encima de una superficie.', 'la pintura sobre la base')]},
'4': {'temas': [
 T('Trabajar por capas', m('tecnicas_mixtas', modo='mixta'),
   EL([('Querés pegar un recorte sobre una zona recién pintada. ¿Qué conviene hacer antes?', ['Esperar a que la pintura seque', 'Poner más agua', 'Frotar la zona con la mano'], 'Una capa húmeda puede arruinar la siguiente.'), ('Querés que unas líneas finas queden visibles al final. ¿Cuándo conviene sumarlas?', ['Después de las capas que podrían taparlas', 'Antes de cubrir toda la hoja con papel', 'Antes de elegir el soporte'], 'Pensá qué queda arriba.'), ('¿Cuál de estos trabajos es de técnica mixta?', ['Crayón, acuarela y recortes en una misma obra', 'Un dibujo hecho solo con un lápiz', 'Una hoja en blanco'], 'Buscá más de una técnica.')]),
   ('Técnica mixta', 'Es la manera de trabajar que combina en una misma obra dos o más técnicas o clases de materiales.'),
   'El orden depende de la idea y de cómo se comporta cada material, así que no hay una única receta. Como guía, suele convenir resolver primero lo que ocupa grandes zonas y dejar para después aquello que tiene que verse arriba. También hay que respetar el tiempo que necesita cada capa para secarse.',
   ['No hay un único orden.', 'El secado importa.']),
 T('Que las texturas convivan', m('armonia_texturas'),
   CL('En tu obra querés que se destaque un árbol rugoso. ¿Cada decisión ayuda o complica?', ['Ayuda', 'Complica'], [['Dejar el cielo liso', 0], ['Repetir la rugosidad solo en el árbol', 0], ['Usar una textura suave de apoyo', 0], ['Cubrir cada rincón con relieves distintos', 1], ['Pegar arena sobre todo el fondo', 1], ['Dar a todo la misma intensidad', 1]]),
   ('Armonía de texturas', 'Es la combinación de superficies pensada para que las diferencias aporten a la obra sin competir todas a la vez.'),
   'Una puede ocupar el primer lugar y otras acompañar en zonas más chicas. Las partes tranquilas funcionan como un descanso para la mirada y, por comparación, hacen que lo rugoso o lo brillante se note más. Alejarte unos pasos ayuda a evaluar el conjunto.',
   ['Una puede dominar.', 'Lo liso hace descansar.']),
 T('Revisar antes de entregar', ESQ('Una revisión de la obra final', ['Qué revisar', 'Pregunta', 'Si falla, podés…'], [['La idea', '¿se entiende sin que la expliques?', 'reforzar lo principal'], ['El equilibrio', '¿una zona pesa demasiado?', 'sumar o quitar elementos'], ['Las uniones', '¿algo se mueve o se despega?', 'volver a fijarlo'], ['El secado', '¿queda alguna parte húmeda?', 'esperar antes de guardarla']], 'Pedir otra mirada ayuda a descubrir lo que no viste.'),
   X('completar_banco_x', 'Estás por exponer tu obra. Llevá cada ficha a su hueco.', [{'texto': 'Antes de colgarla reviso que las [[uniones]] estén firmes y espero el [[secado]]. Después me alejo para mirar el [[equilibrio]] y pregunto si se entiende la [[idea]].', 'extra': ['precio', 'apuro']}]),
   ('Equilibrio', 'Es la distribución de formas, colores y texturas de modo que ninguna zona pese tanto que desarme el conjunto.'),
   'No exige que los dos lados sean iguales: un elemento grande puede compensarse con varios pequeños. Para revisarlo conviene mirar la obra a distancia, girar la atención por sus zonas y preguntarte adónde va primero la mirada. Después decidís si coincide con tu idea.',
   ['No es copiar los dos lados.', 'Se revisa a distancia.'])],
 'recuerda': [
   R('Capa', 'Es cada nivel de material que se apoya sobre el anterior en una obra.', 'pintura debajo de un recorte'),
   R('Secado', 'Es el tiempo que necesita un material húmedo para dejar de estarlo.', 'esperar la acuarela'),
   R('Resistir', 'Es soportar el uso o el peso sin romperse ni soltarse.', 'una unión firme'),
   R('Acabado', 'Es el aspecto final que se le da a una obra al terminarla.', 'los últimos retoques')]},
}

A4 = {
'1': [
 CLA('[[esquema]] Completá el esquema: ¿textura táctil o visual?', ['Táctil', 'Visual'], [('Una lija pegada en un cartón', 'Táctil'), ('Un trozo de corderito', 'Táctil'), ('La foto de una corteza', 'Visual'), ('Un empedrado pintado en papel liso', 'Visual')], 'Fijate si el relieve es real.'),
 UNI('[[memorama]] Uní cada cosa con una palabra para su superficie.', [('Un espejo', 'lisa'), ('Una lija', 'áspera'), ('Un peluche', 'suave y peluda'), ('Un pescado', 'escamosa')], 'Pensá en tocarlas o mirarlas.'),
 ERR('Joaco explicó las texturas. Tocá la frase equivocada.', ['La arena real tiene textura táctil.', 'Un dibujo de arena en papel liso tiene grandes granos que se sienten.', 'Las marcas repetidas pueden sugerir una superficie.', 'La vista ayuda a reconocer texturas.'], 1, 'El dibujo liso solo lo representa.'),
 MC('Querés que la lana de una oveja dibujada se reconozca sin pegar nada. ¿Qué conviene probar?', ['Repetir rulos chicos variando la presión', 'Pintar la oveja de un solo gris parejo', 'Trazar una única línea recta'], 'Repetir rulos chicos variando la presión', 'Las marcas parecidas al objeto crean textura visual.', 'analizar')],
'2': [
 ORD('[[etapas]] Ordená cómo se arma un collage.', ['Reunir materiales', 'Recortar las piezas', 'Probar ubicaciones', 'Pegar cada capa'], 'Se prueba antes de fijar.'),
 UNI('[[causas]] Uní cada acción con lo que permite lograr.', [('Sujetar el papel al frotar', 'que la marca no se duplique'), ('Mover recortes antes de pegar', 'comparar composiciones'), ('Reforzar una unión', 'que la pieza no se caiga'), ('Girar alrededor de un ensamblaje', 'ver todos sus lados')], 'Cada acción tiene un efecto.'),
 ERR('Sol contó su frotage. Tocá el paso equivocado.', ['Busqué una tabla con vetas marcadas.', 'Le apoyé un papel fino.', 'Moví el papel de un lado a otro mientras frotaba.', 'Pasé el crayón acostado.'], 2, 'El papel debe quedar quieto.'),
 MC('Tu figura de cartón y tapas se cae hacia un lado. ¿Qué revisarías primero?', ['La base y las uniones', 'El nombre de la obra', 'La cantidad de colores del fondo'], 'La base y las uniones', 'Un ensamblaje tiene que sostenerse.', 'analizar')],
'3': [
 CLA('[[balanza]] ¿Conviene pegar tapas pesadas sobre una hoja fina? Pesá cada argumento.', ['A favor', 'En contra'], [('La hoja es fácil de conseguir', 'A favor'), ('Ocupa poco lugar al empezar', 'A favor'), ('Se puede doblar con el peso', 'En contra'), ('Las piezas pueden despegarse al moverla', 'En contra')], 'El soporte tiene que aguantar el material.', 'analizar'),
 CLA('[[esquema]] En cada trabajo, ¿se nombra un soporte o un material que se aplica?', ['Soporte', 'Material'], [('La tabla donde se pinta', 'Soporte'), ('La hoja donde se dibuja', 'Soporte'), ('La tinta del dibujo', 'Material'), ('El acrílico del cuadro', 'Material')], 'El soporte recibe y el material se aplica.'),
 MS('[[chequeo]] «¡Cualquier descarte sirve así como está, aunque esté sucio o tenga puntas filosas!».', ['No pide limpiar el material', 'Ignora que algo puede lastimar', 'Habla de materiales usados', 'Usa signos de exclamación'], ['No pide limpiar el material', 'Ignora que algo puede lastimar'], 'Antes hay que revisar limpieza y seguridad.'),
 MC('Vas a usar mucha agua con acuarela. ¿Qué soporte conviene probar?', ['Un papel grueso para agua', 'Una servilleta de cocina', 'Un papel de seda fino'], 'Un papel grueso para agua', 'Resiste mejor la humedad.', 'aplicar')],
'4': [
 ORD('[[etapas]] Ordená el plan de Uma para su paisaje mixto.', ['Pintar las zonas grandes del fondo', 'Esperar que seque', 'Pegar las piezas con textura', 'Sumar las líneas finas de encima'], 'Cada capa se apoya en la anterior.'),
 UNI('[[memorama]] Uní cada pregunta de revisión con lo que controla.', [('¿Se reconoce el tema?', 'la idea'), ('¿Se despega algo?', 'las uniones'), ('¿Mancha al tocar?', 'el secado'), ('¿Un rincón pesa demasiado?', 'el equilibrio')], 'Cada pregunta mira algo distinto.'),
 CLA('[[balanza]] ¿Conviene sumar brillantina en toda la obra al final? Pesá cada argumento.', ['A favor', 'En contra'], [('Aporta una textura llamativa', 'A favor'), ('Refleja la luz y se hace notar', 'A favor'), ('Puede tapar lo que querías destacar', 'En contra'), ('No deja zonas de descanso', 'En contra')], 'Una textura en todas partes compite con el resto.', 'analizar'),
 NUM('[[problema]] Un trabajo tiene 3 capas y cada una necesita 20 minutos de secado antes de seguir o guardar. ¿Cuántos minutos de secado suma en total?', 60, '3 × 20 = 60.')],
'5': [
 ORD('[[etapas]] Vas a crear un árbol en técnica mixta. Ordená el trabajo.', ['Elegir un soporte que aguante', 'Probar las texturas', 'Armar la obra por capas', 'Revisar uniones y secado'], 'Del soporte a la revisión.'),
 TABLA('Escribí el nombre de la técnica: FROTAGE o ENSAMBLAJE.', ['Descripción', 'Técnica'], [['Copiar con lápiz el relieve de una moneda', ''], ['Unir piezas en tres dimensiones', '']], {'1|Técnica': ['frotage'], '2|Técnica': ['ensamblaje', 'ensamblado']}, 'Una registra; la otra construye en volumen.'),
 UNI('[[causas]] Uní cada elección con lo que busca resolver.', [('Un cartón firme', 'sostener peso'), ('Una zona lisa', 'dar descanso a la mirada'), ('Una muestra previa', 'ver cómo reacciona un material'), ('Un descarte limpio', 'reutilizar con cuidado')], 'Cada elección responde a una necesidad.'),
 MC('En tu obra todas las texturas compiten y el tema no se distingue. ¿Qué cambio probarías?', ['Dar protagonismo a una y calmar otras zonas', 'Agregar tres texturas nuevas', 'Cubrir todo con el mismo relieve fuerte'], 'Dar protagonismo a una y calmar otras zonas', 'La jerarquía ayuda a leer la imagen.', 'analizar')],
}

E4 = [
 [1, MC('Acariciás una canasta y sentís sus tiras que suben y bajan. ¿Qué textura percibís?', ['Táctil', 'Solamente visual', 'Ninguna'], 'Táctil', 'El relieve es real.', 'aplicar')],
 [1, CLA('Clasificá cada ejemplo.', ['Táctil', 'Visual'], [('Algodón pegado', 'Táctil'), ('Arena adherida', 'Táctil'), ('Foto de una piel de víbora', 'Visual'), ('Madera dibujada en una hoja', 'Visual')], 'Importa si el relieve es real.')],
 [1, TF('Para sugerir una textura al dibujar siempre hace falta pegar un material con relieve.', 'Falso', 'Se puede crear con marcas sobre una hoja lisa.', 'error')],
 [2, FB('La técnica que copia un relieve al frotar un papel apoyado sobre él es el ___.', [['frotage', 'frotado', 'frottage']], 'Viene de frotar.')],
 [2, MC('Armás un animal uniendo botellas y alambre, y se puede rodear. ¿Qué hiciste?', ['Un ensamblaje', 'Un frotage', 'Un dibujo plano'], 'Un ensamblaje', 'Une objetos en volumen.', 'aplicar')],
 [2, ORD('Ordená cómo harías un frotage.', ['Elegir el relieve', 'Apoyar el papel', 'Sujetarlo', 'Frotar con el crayón de costado'], 'Primero se prepara y después se frota.')],
 [3, MC('Pintás un cuadro sobre una puerta vieja de madera. ¿Cuál es el soporte?', ['La puerta de madera', 'La pintura', 'El pincel'], 'La puerta de madera', 'Es la superficie que recibe la obra.', 'aplicar')],
 [3, MS('Elegí las DOS cosas que hay que revisar en un descarte antes de usarlo.', ['Que esté limpio', 'Que no pueda lastimar', 'Que sea caro', 'Que sea de moda'], ['Que esté limpio', 'Que no pueda lastimar'], 'Primero la higiene y la seguridad.')],
 [3, MC('Un soporte necesita recibir mejor la pintura. ¿Qué puede ayudar?', ['Una capa de base adecuada', 'Mojarlo justo antes de guardar', 'Doblarlo varias veces'], 'Una capa de base adecuada', 'Es una preparación previa.', 'analizar')],
 [4, MC('Una obra combina tinta, tela pegada y acuarela. ¿Cómo se llama esa manera de trabajar?', ['Técnica mixta', 'Frotage', 'Boceto de gesto'], 'Técnica mixta', 'Combina más de una técnica.', 'aplicar')],
 [4, TF('Una obra solo tiene equilibrio si su lado izquierdo y su lado derecho son idénticos.', 'Falso', 'También se puede equilibrar con elementos distintos.', 'error')],
 [4, ORD('Ordená cómo terminar una obra con partes pegadas y pintadas.', ['Esperar el secado', 'Revisar que nada se despegue', 'Mirarla a distancia', 'Ajustar lo que haga falta'], 'Se revisa antes de entregar.')],
]

CARP4 = {
'1': [('Nina toca un felpudo y siente sus puntas. ¿La textura es táctil o solamente visual?', ['tactil', 'táctil', 'es tactil', 'es táctil'], 'Táctil.', 'aplicar'),
      ('En una hoja lisa, Beni dibuja ladrillos que parecen sobresalir. ¿Qué textura logró: táctil o visual?', ['visual', 'textura visual', 'es visual'], 'Visual.', 'aplicar'),
      ('Querés sugerir la arena de una plaza con un marcador. ¿Probás muchos puntos pequeños o una sola raya larga?', ['muchos puntos pequeños', 'puntos', 'muchos puntos', 'puntos pequeños'], 'Muchos puntos pequeños.', 'analizar'),
      ('Fran dice que la foto de un tejido tiene hilos en relieve porque así se ven. ¿Ese relieve es real o aparente?', ['aparente', 'es aparente'], 'Aparente.', 'error')],
'2': [('Olga apoya un papel sobre una rejilla y pasa el crayón acostado. ¿Qué técnica usa?', ['frotage', 'el frotage', 'frottage'], 'Frotage.', 'aplicar'),
      ('Tadeo forma un pez pegando trozos de mapas viejos sobre un cartón. ¿Es un collage o un frotage?', ['collage', 'un collage'], 'Un collage.', 'aplicar'),
      ('Una obra hecha con piezas unidas se ve distinta desde atrás y desde el costado. ¿Es plana o tiene volumen?', ['tiene volumen', 'volumen', 'con volumen'], 'Tiene volumen.', 'analizar'),
      ('A Lola la marca de su frotage le salió doble porque el papel se corrió. ¿Qué debía hacer con él: sujetarlo o moverlo más?', ['sujetarlo', 'sujetar'], 'Sujetarlo.', 'error')],
'3': [('Iván dibuja con carbonilla sobre una hoja. ¿Cuál es el soporte: la hoja o la carbonilla?', ['la hoja', 'hoja'], 'La hoja.', 'aplicar'),
      ('Para pegar piedritas, Ada duda entre papel de calcar y cartón grueso. ¿Cuál conviene probar?', ['carton grueso', 'cartón grueso', 'el carton grueso', 'el cartón grueso', 'carton', 'cartón'], 'El cartón grueso.', 'aplicar'),
      ('Las líneas naturales de una tabla quedan a la vista y forman parte de un paisaje. ¿Cómo se llaman esas líneas?', ['vetas', 'las vetas', 'veta'], 'Vetas.', 'analizar'),
      ('Simón quiere usar una lata con un borde cortante tal como la encontró. ¿Es seguro? Respondé con una palabra: sí o no.', ['no'], 'No.', 'error')],
'4': [('Mara combina frotage, pintura y recortes en un solo trabajo. ¿Qué nombre recibe: técnica mixta o técnica única?', ['tecnica mixta', 'técnica mixta', 'mixta'], 'Técnica mixta.', 'aplicar'),
      ('En un cuadro lleno de relieves, ¿qué zona conviene sumar para que la mirada descanse: una lisa o una más recargada?', ['una lisa', 'lisa', 'una zona lisa', 'la lisa'], 'Una lisa.', 'aplicar'),
      ('Al sacudir suavemente su obra, Leo nota una pieza floja. ¿Qué parte tiene que volver a fijar y revisar: la unión o el título?', ['la union', 'la unión', 'union', 'unión'], 'La unión.', 'analizar'),
      ('Vera quiere apilar su collage cuando el pegamento todavía está húmedo. ¿Qué le falta esperar?', ['el secado', 'secado', 'que seque', 'que se seque'], 'El secado.', 'error')],
}

def aplicar(L, A, E, C):
    def f(M):
        from sociales1_comun import mezclar_pregunta
        for q in [q for v in A.values() for q in v] + [q for _, q in E]: mezclar_pregunta(q)
        M['act'] = A; M['examen'] = E; M['actualizar_preguntas'] = True; M.pop('variante', None)
        for k in L: M['niveles'][k]['leccion'] = L[k]
        for k, v in C.items():
            N = M['niveles'][k]
            if N.get('leccion_carpeta_vieja'):  # la carpeta de Arte ahora es dos preguntas + producción (29/11/2026): no pisarla
                N['carpeta'] = [x[0] for x in v]; N['respuestas_carpeta'] = [x[1] for x in v]
                N['soluciones']['carpeta'] = [x[2] for x in v]; N['carpeta_nivel'] = [x[3] for x in v]
                N.pop('carpeta_neutro', None)
    return f

TOD = {3: (L3, A3, E3, CARP3), 4: (L4, A4, E4, CARP4)}
for n in ([int(x) for x in sys.argv[1:]] or [3, 4]):
    print('=== MISIÓN', n)
    guardar(os.path.join(RAIZ, f'contenido/arte-1/mision-{n}/mision-{n}.json'), ajustes=aplicar(*TOD[n]))
