# Arte y Comunicación I · Misiones 5 y 6 (COMUNES): lección interactiva, actividades, generales, examen y carpeta.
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

# ============ MISIÓN 5 · Componer el espacio ============
L5 = {
'1': {'temas': [
 T('Componer y equilibrar', m('composicion', modo='asimetrico'), m('composicion_x'),
   ('Composición', 'Es la manera en que se organizan todos los elementos de una obra dentro del espacio que tiene.'),
   'Componer es decidir dónde va cada cosa, qué tamaño tiene y cuánto aire queda alrededor. El equilibrio puede ser simétrico, cuando los dos lados se repiten, o asimétrico, cuando son distintos pero se compensan. Un tamaño, un color intenso o la distancia al centro cambian cuánto pesa algo a la vista.',
   ['Simétrico: lados parejos.', 'Asimétrico: distintos que se compensan.']),
 T('Crear ritmo', m('ritmo_visual'),
   CL('¿El ritmo de cada ejemplo es regular o variado?', ['Regular', 'Variado'], [['Columnas iguales a la misma distancia', 0], ['Baldosas idénticas una tras otra', 0], ['Barrotes parejos de una reja', 0], ['Olas cada vez más grandes', 1], ['Ventanas de distintos tamaños y colores', 1], ['Círculos que se amontonan y se separan', 1]]),
   ('Ritmo visual', 'Es la sensación de movimiento que aparece cuando uno o varios elementos se repiten dentro de una imagen.'),
   'Lo reconocemos en una fila de árboles, en las ventanas de un edificio o en las rayas de una tela. Cuando todo se repite igual, el recorrido de la mirada es parejo. Si cambian el tamaño, el color o la separación, aparecen acentos y pausas, y la imagen suele sentirse más movida.',
   ['Repetir genera movimiento.', 'Variar suma acentos.']),
 T('Dónde mira primero', m('foco_interes'),
   EL([('En un campo verde hay una sola casa roja. ¿Por qué la miramos primero?', ['Porque contrasta con el resto', 'Porque es de ladrillo', 'Porque tiene techo'], 'Pensá en la diferencia de color.'), ('Querés destacar una figura sin cambiar su color. ¿Qué podés probar?', ['Hacerla más grande que las demás', 'Hacerlas todas idénticas', 'Taparla con otra'], 'Hay otras maneras de diferenciar.'), ('En un afiche gritan cinco cosas a la vez. ¿Qué suele pasar?', ['La mirada no sabe por dónde empezar', 'Se entiende mucho más rápido', 'Todas se ven principales'], 'Si todo compite, nada manda.')]),
   ('Punto de interés', 'Es la zona de una imagen que atrae primero la mirada y desde donde se empieza a recorrer lo demás.'),
   'Se puede lograr con una diferencia de color, de tamaño o de forma, y también con el lugar. Si dividís el cuadro en tres franjas horizontales y tres verticales, los cruces de esas líneas suelen ser buenos lugares. Es una guía para probar, no una obligación.',
   ['Lo distinto llama.', 'Los cruces de tercios ayudan.'])],
 'recuerda': [
   R('Equilibrio', 'Es el reparto de los pesos visuales que hace que una imagen no parezca caerse hacia un lado.', 'una figura grande y varias chicas'),
   R('Simetría', 'Es lo que ocurre cuando las dos mitades de una imagen se repiten como en un espejo.', 'las alas de una mariposa'),
   R('Repetición', 'Es volver a usar un elemento varias veces dentro de la misma obra.', 'una fila de faroles'),
   R('Contraste', 'Es una diferencia marcada entre elementos que hace que alguno se destaque del resto.', 'un punto claro en fondo oscuro')]},
'2': {'temas': [
 T('Los planos', m('planos_cine'), m('planos_cine_x'),
   ('Plano', 'Es la porción de una escena que entra en la imagen según lo cerca o lejos que se muestra lo importante.'),
   'El plano general muestra el lugar completo y sirve para ubicarnos. El plano medio corta a la persona cerca de la cintura y acerca sus gestos. El primer plano muestra sobre todo la cara, y el detalle se queda con una parte muy chica. También se usan el entero y el americano.',
   ['Lejos: dónde pasa.', 'Cerca: qué siente.']),
 T('Encuadrar es elegir', m('encuadre_ventana'),
   U('Uní cada intención con el encuadre que conviene.', [['Mostrar que la plaza está vacía', 'abarcar todo el lugar'], ['Contar que alguien perdió un botón', 'acercarse a la campera'], ['Esconder una sorpresa un rato más', 'dejarla fuera del recorte'], ['Mostrar a dos personas que charlan', 'recortar alrededor de ellas']]),
   ('Encuadre', 'Es el recorte que elegimos de una escena, decidiendo qué queda adentro de la imagen y qué queda afuera.'),
   'Antes de dibujar o sacar una foto podés armar una ventanita con las manos o con un cartón recortado. Al moverla, la misma escena cuenta cosas diferentes. Lo que dejás afuera no se ve, así que quien mira solo puede entender a partir de lo que elegiste mostrar.',
   ['Se elige qué entra.', 'Lo de afuera no se ve.']),
 T('El punto de vista', m('angulos_camara'), m('angulos_camara_x'),
   ('Punto de vista', 'Es el lugar desde el que se mira una escena y que cambia la forma en que vemos sus elementos.'),
   'A la altura de los ojos la mirada suele sentirse cercana. En picado se mira desde arriba, y la persona puede verse pequeña. En contrapicado se mira desde abajo, y puede parecer enorme. Esos efectos no son automáticos: también influyen la expresión, la luz y la historia que se cuenta.',
   ['Picado: desde arriba.', 'Contrapicado: desde abajo.'])],
 'recuerda': [
   R('Plano general', 'Es el que abarca el lugar completo para que se entienda dónde sucede la escena.', 'todo un patio con chicos'),
   R('Primer plano', 'Es el que se acerca tanto que la cara ocupa casi toda la imagen.', 'un rostro sorprendido'),
   R('Picado', 'Es la vista que se toma desde un lugar más alto que aquello que se mira.', 'una mesa vista desde una escalera'),
   R('Contrapicado', 'Es la vista que se toma desde un lugar más bajo que aquello que se mira.', 'un edificio desde la vereda')]},
'3': {'temas': [
 T('Tipos de espacios', ESQ('Lugares conocidos, dos preguntas', ['Lugar', '¿Interior o exterior?', '¿Público o privado?'], [['Una plaza', 'exterior', 'público'], ['Una biblioteca del barrio', 'interior', 'público'], ['El jardín de una casa', 'exterior', 'privado'], ['Un dormitorio', 'interior', 'privado']], 'Son dos preguntas distintas: una no responde la otra.'),
   CL('¿Cada lugar es interior o exterior?', ['Interior', 'Exterior'], [['Una cocina', 0], ['La sala de un museo', 0], ['Un pasillo de escuela', 0], ['Una vereda', 1], ['Un patio sin techo', 1], ['Una playa', 1]]),
   ('Espacio público', 'Es un lugar pensado para el uso de la comunidad, donde pueden estar distintas personas respetando sus reglas.'),
   'Un espacio privado, en cambio, está reservado a quienes viven en él o tienen permiso para entrar. Por otro lado, decimos que un lugar es interior cuando está dentro de una construcción, y exterior cuando está al aire libre. Por eso un patio puede ser exterior y privado a la vez.',
   ['Interior o exterior: dónde está.', 'Público o privado: quién lo usa.']),
 T('Dibujar un lugar', m('lugar_representar'),
   O('Vas a dibujar el patio de la escuela. Ordená cómo hacerlo.', ['Observar el lugar y elegir desde dónde mirarlo', 'Marcar el piso y los límites del patio', 'Ubicar lo grande cuidando los tamaños', 'Sumar detalles que cuenten cómo se usa']),
   ('Escala', 'Es la relación entre los tamaños de las cosas representadas, para que unas se vean coherentes con las otras.'),
   'Para representar un lugar no hace falta copiar todo. Conviene elegir lo que lo identifica y cuidar los tamaños entre sí: una puerta tiene que verse más alta que una silla. Además, lo que está cerca suele dibujarse más grande que lo que está lejos, aunque en la realidad midan lo mismo.',
   ['Elegí lo que identifica.', 'Cerca se ve más grande.']),
 T('La atmósfera', m('atmosfera'),
   EL([('Querés que un dormitorio se sienta tranquilo. ¿Qué probás?', ['Luz suave y pocos objetos', 'Muchos colores que compiten', 'Luces que parpadean'], 'Pensá qué ayuda a descansar.'), ('Dos dibujos muestran la misma calle y se sienten distintos. ¿Qué pudo cambiar?', ['La luz, los colores y lo que pasa', 'El nombre de la calle', 'El tamaño de la hoja nada más'], 'Mirá qué crea el clima.'), ('Alguien siente miedo y otra persona calma ante tu paisaje nocturno. ¿Qué es cierto?', ['Cada una puede explicar qué vio', 'Una de las dos miró mal', 'El dibujo no transmite nada'], 'Las sensaciones pueden variar.')]),
   ('Atmósfera', 'Es la sensación general que produce un lugar representado a partir de su luz, sus colores y lo que contiene.'),
   'Un mismo sitio puede parecer tranquilo, alegre o misterioso. Cambian la cantidad de luz, de dónde viene, los colores que dominan, cuántas personas u objetos hay y cuánto espacio queda libre. Estas decisiones orientan lo que se siente, aunque cada persona puede vivirlo de una manera algo diferente.',
   ['Luz y color crean clima.', 'Vacío y lleno también cuentan.'])],
 'recuerda': [
   R('Interior', 'Es el espacio que está dentro de una construcción, rodeado por paredes y casi siempre techado.', 'un aula'),
   R('Exterior', 'Es el espacio que está al aire libre, fuera de las paredes de una construcción.', 'una cancha descubierta'),
   R('Privado', 'Es el lugar que usan solo ciertas personas o aquellas a quienes se les permite entrar.', 'el living de una familia'),
   R('Detalle', 'Es una parte pequeña que suma información sobre un lugar o sobre quienes lo usan.', 'una mochila colgada')]},
'4': {'temas': [
 T('De lo plano al volumen', m('dos_tres_d'),
   CL('¿Cada cosa es bidimensional o tridimensional?', ['Bidimensional', 'Tridimensional'], [['Un dibujo en una hoja', 0], ['Una foto impresa', 0], ['Un afiche pegado', 0], ['Una maceta', 1], ['Una figura de plastilina', 1], ['Una silla', 1]]),
   ('Tridimensional', 'Es aquello que tiene alto, ancho y profundidad reales, por lo que ocupa un volumen en el espacio.'),
   'Una pintura o un dibujo son bidimensionales porque su superficie tiene alto y ancho. Pueden dar una gran sensación de profundidad usando líneas, sombras y tamaños, pero siguen siendo planos. En cambio, a una escultura o a una caja la podés rodear y descubrir partes que desde adelante no veías.',
   ['Plano: alto y ancho.', 'Volumen: suma profundidad.']),
 T('Planta y vista', m('planta_vista'),
   U('Uní cada pregunta sobre un aula con el dibujo o modelo que mejor la responde.', [['¿Cómo están distribuidos los bancos?', 'la planta'], ['¿A qué altura está el pizarrón?', 'la vista frontal'], ['¿Cómo se ve al rodearla en pequeño?', 'la maqueta']]),
   ('Planta', 'Es la representación de un espacio mirado desde arriba, que muestra cómo se distribuye todo sobre el piso.'),
   'La vista frontal muestra lo que se ve al mirar de frente y deja claras las alturas y las aberturas de una pared. Ninguna de las dos cuenta todo por sí sola, así que suelen usarse juntas. Con ellas podés planear dónde va cada mueble antes de construir algo en volumen.',
   ['Planta: distribución.', 'Vista frontal: alturas.']),
 T('Construir y ajustar', REC('La maqueta de un rincón de lectura', '📦', [['Planear', '📝', 'dibujar la planta y anotar las medidas', 'un plan'], ['Elegir escala', '📏', 'decidir que cada paso real será un centímetro', 'tamaños coherentes'], ['Armar', '✂️', 'levantar paredes y muebles con cartón sin fijarlos', 'un primer modelo'], ['Probar', '👀', 'mirar desde varios lados y mover lo que estorba', 'una maqueta ajustada']]),
   O('Vas a hacer la maqueta de una plaza. Ordená el trabajo.', ['Dibujar la planta con medidas', 'Decidir la escala', 'Armar las piezas sin pegarlas del todo', 'Probar la distribución y recién después fijar']),
   ('Maqueta', 'Es un modelo en volumen, casi siempre más chico, que permite ver y probar cómo será un espacio u objeto.'),
   'Para que se entienda, todas sus partes tienen que respetar la misma escala: si achicás las paredes, también hay que achicar los muebles en la misma proporción. Armarla antes de fijar todo permite descubrir problemas, como una puerta tapada, y corregirlos cuando todavía es fácil hacerlo.',
   ['Una sola escala.', 'Probar antes de fijar.'])],
 'recuerda': [
   R('Profundidad', 'Es la medida que va de adelante hacia atrás y que distingue a un cuerpo de una figura plana.', 'el fondo de un cajón'),
   R('Vista frontal', 'Es el dibujo que muestra algo mirado de frente, con sus anchos y sus alturas.', 'una pared con su puerta'),
   R('Proporción', 'Es la relación de tamaño que guardan entre sí las partes de una representación.', 'una puerta más alta que la mesa'),
   R('Prueba', 'Es un ensayo que se hace antes de terminar para ver si algo funciona.', 'mover un mueble de cartón')]},
}

A5 = {
'1': [
 MC('[[tercios]] Vas a dibujar un faro y querés ubicarlo en un punto fuerte de los tercios. ¿Cuál elegís?', ['A', 'B', 'C', 'D'], 'B', 'Los puntos fuertes son los cruces de las líneas.'),
 CLA('[[balanza]] ¿Conviene poner la figura principal justo en el centro? Pesá cada argumento.', ['A favor', 'En contra'], [('Se ve enseguida', 'A favor'), ('Puede transmitir orden y calma', 'A favor'), ('La imagen puede sentirse muy quieta', 'En contra'), ('Puede partir el cuadro en dos mitades iguales', 'En contra')], 'Depende de lo que quieras lograr.', 'analizar'),
 ERR('Tiziano describió su collage. Tocá la frase equivocada.', ['Puse una figura grande a la izquierda.', 'A la derecha sumé tres chicas para compensar.', 'Como los lados no son iguales, es una composición simétrica.', 'Dejé aire alrededor de las figuras.'], 2, 'Si los lados son distintos, es asimétrica.'),
 UNI('[[memorama]] Uní cada imagen con lo que se destaca en ella.', [('Un pez rojo entre peces grises', 'contraste de color'), ('Un globo enorme entre globos chicos', 'contraste de tamaño'), ('Una estrella entre muchos círculos', 'contraste de forma'), ('Faroles iguales en fila', 'ritmo regular')], 'Mirá qué cambia o qué se repite.')],
'2': [
 MC('[[plano:medio]] ¿Qué plano muestra el recuadro?', ['Plano medio', 'Plano general', 'Primer plano'], 'Plano medio', 'Corta a la persona cerca de la cintura.'),
 MC('[[angulo:contrapicado]] ¿Desde qué ángulo mira la cámara?', ['Contrapicado', 'Picado', 'Ángulo normal'], 'Contrapicado', 'La cámara está abajo y apunta hacia arriba.'),
 UNI('[[causas]] Uní cada decisión con lo que suele permitir.', [('Abrir el encuadre', 'ubicar el lugar'), ('Acercarse a la cara', 'notar la emoción'), ('Dejar algo afuera', 'guardar información'), ('Mostrar solo una mano', 'dar importancia a un gesto')], 'Cada recorte cambia lo que se entiende.'),
 CLA('[[balanza]] Para presentar un lugar nuevo en una historieta, ¿conviene empezar con un primerísimo detalle? Pesá cada argumento.', ['A favor', 'En contra'], [('Genera intriga', 'A favor'), ('Despierta curiosidad por ver más', 'A favor'), ('No se sabe dónde pasa', 'En contra'), ('Puede confundir lo que se ve', 'En contra')], 'La intención decide qué conviene.', 'analizar')],
'3': [
 CLA('[[esquema]] Completá el esquema: ¿público o privado?', ['Público', 'Privado'], [('La plaza del barrio', 'Público'), ('La vereda', 'Público'), ('Tu dormitorio', 'Privado'), ('El patio de una casa', 'Privado')], 'Pensá quiénes pueden usarlo.'),
 MS('[[chequeo]] «Todo lugar al aire libre es público, así que puedo entrar a cualquier jardín».', ['Confunde exterior con público', 'No tiene en cuenta que hay exteriores privados', 'Habla de un jardín', 'Usa la palabra «puedo»'], ['Confunde exterior con público', 'No tiene en cuenta que hay exteriores privados'], 'Un jardín puede ser exterior y privado.'),
 ORD('[[etapas]] Ordená cómo dibujar tu aula.', ['Observar y elegir desde dónde mirar', 'Marcar paredes y piso', 'Ubicar los muebles grandes', 'Agregar los detalles'], 'De lo general a lo particular.'),
 MC('Querés que el dibujo de una feria transmita movimiento. ¿Qué decisión acompaña mejor?', ['Muchos puestos, gente y colores vivos', 'Una sola silla en un piso gris', 'Todo pintado de un celeste muy pálido'], 'Muchos puestos, gente y colores vivos', 'La cantidad y el color suman actividad.', 'analizar')],
'4': [
 MC('[[vistas:31/11,superior,B]] Esta pieza está armada con cubos. ¿Qué dibujo muestra su vista superior, como en una planta?', ['A', 'B', 'C'], 'B', 'Desde arriba se ven los lugares ocupados del piso.'),
 NUM('[[pieza_cubos:321/111]] ¿Cuántos cubos hacen falta para armar esta pieza?', 9, '3 + 2 + 1 + 1 + 1 + 1 = 9.'),
 ERR('Zoe contó cómo hizo su maqueta. Tocá la frase equivocada.', ['Primero dibujé la planta.', 'Usé una escala para las paredes y otra distinta para los muebles.', 'Probé las piezas antes de pegarlas.', 'La miré desde varios lados.'], 1, 'Todas las partes usan la misma escala.'),
 UNI('[[causas]] Uní cada acción con lo que permite.', [('Dibujar la planta', 'planear la distribución'), ('Usar una sola escala', 'que los tamaños coincidan'), ('No pegar enseguida', 'poder cambiar de lugar'), ('Rodear la maqueta', 'detectar problemas ocultos')], 'Cada paso tiene un para qué.')],
'5': [
 ORD('[[etapas]] Vas a ilustrar una escena de un cuento. Ordená las decisiones.', ['Definir qué querés contar', 'Elegir el plano y el punto de vista', 'Bocetar la composición', 'Terminar el dibujo'], 'De la idea al dibujo final.'),
 MC('[[plano:general]] ¿Qué plano muestra el recuadro?', ['Plano general', 'Plano medio', 'Plano detalle'], 'Plano general', 'Se ve el lugar completo.'),
 TABLA('Escribí INTERIOR o EXTERIOR.', ['Lugar', 'Tipo'], [['Un comedor', ''], ['Una calle', '']], {'1|Tipo': ['interior'], '2|Tipo': ['exterior']}, 'Depende de si está dentro de una construcción.'),
 MC('En tu dibujo la puerta quedó más baja que una silla. ¿Qué conviene revisar?', ['La escala entre los objetos', 'El título de la obra', 'El color del piso'], 'La escala entre los objetos', 'Los tamaños tienen que ser coherentes.', 'analizar')],
}

E5 = [
 [1, MC('Un dibujo tiene un árbol grande a un lado y tres arbustos al otro, y no parece caerse. ¿Qué equilibrio tiene?', ['Asimétrico', 'Simétrico', 'Ninguno'], 'Asimétrico', 'Cosas distintas que se compensan.', 'aplicar')],
 [1, CLA('Clasificá cada guarda según su ritmo.', ['Regular', 'Variado'], [('Triángulos idénticos', 'Regular'), ('Puntos a igual distancia', 'Regular'), ('Rombos que crecen', 'Variado'), ('Rayas de anchos distintos', 'Variado')], 'Fijate si algo cambia.')],
 [1, TF('Para que haya un punto de interés, todos los elementos tienen que ser igual de llamativos.', 'Falso', 'Alguno tiene que diferenciarse.', 'error')],
 [2, FB('El recorte que elegimos de una escena se llama ___.', [['encuadre', 'el encuadre']], 'Decide qué se ve.')],
 [2, MC('Una foto muestra solo los ojos llorosos de un personaje. ¿Qué logra ese acercamiento?', ['Dar importancia a su emoción', 'Mostrar dónde está', 'Mostrar a todo el grupo'], 'Dar importancia a su emoción', 'Lo cercano concentra la atención.', 'aplicar')],
 [2, ORD('Ordená del más abierto al más cercano.', ['Plano general', 'Plano entero', 'Plano medio', 'Primer plano'], 'Cada uno se acerca más.')],
 [3, MC('Una biblioteca barrial tiene techo y puede entrar la comunidad. ¿Cómo es ese espacio?', ['Interior y público', 'Exterior y público', 'Interior y privado'], 'Interior y público', 'Son dos preguntas distintas.', 'aplicar')],
 [3, MS('Elegí las DOS decisiones que cambian la atmósfera de un lugar dibujado.', ['La luz', 'Los colores', 'El nombre de quien dibuja', 'La marca del lápiz'], ['La luz', 'Los colores'], 'El clima se arma con lo que se ve.')],
 [3, MC('En un dibujo, un banco cercano se ve más chico que otro igual que está al fondo. ¿Qué conviene corregir?', ['Agrandar el de adelante', 'Agrandar el del fondo', 'Borrar el piso'], 'Agrandar el de adelante', 'Lo cercano suele verse más grande.', 'analizar')],
 [4, MC('Tenés que mostrar cómo están ubicados los muebles de un salón. ¿Qué dibujo conviene?', ['Una planta', 'Una vista frontal', 'Un primer plano'], 'Una planta', 'Desde arriba se ve la distribución.', 'aplicar')],
 [4, TF('Un dibujo con mucha sensación de profundidad pasa a ser una obra tridimensional.', 'Falso', 'La profundidad es aparente: la hoja sigue siendo plana.', 'error')],
 [4, ORD('Ordená cómo hacer una maqueta.', ['Dibujar la planta', 'Elegir la escala', 'Armar sin fijar', 'Probar, ajustar y pegar'], 'Primero se planea y al final se fija.')],
 [4, MS('Elegí las DOS cosas que ayudan a que una maqueta se vea coherente.', ['Usar una sola escala', 'Medir antes de cortar', 'Cambiar de escala en cada mueble', 'Cortar a ojo todas las piezas'], ['Usar una sola escala', 'Medir antes de cortar'], 'La proporción se cuida midiendo.', 'analizar')],
]

CARP5 = {
'1': [('Lara dibuja una puerta con dos macetas iguales, una a cada lado. ¿El equilibrio es simétrico o asimétrico?', ['simetrico', 'simétrico', 'es simetrico', 'es simétrico'], 'Simétrico.', 'aplicar'),
      ('Una reja tiene barrotes iguales y separados por la misma distancia. ¿Su ritmo es regular o variado?', ['regular', 'es regular', 'ritmo regular'], 'Regular.', 'aplicar'),
      ('Entre veinte botones negros hay uno solo amarillo. ¿Cuál se mira primero: el amarillo o uno negro?', ['el amarillo', 'amarillo', 'el boton amarillo', 'el botón amarillo'], 'El amarillo.', 'analizar'),
      ('Gael dice que una composición con una forma grande y dos chicas distintas es simétrica. ¿Cómo se llama en realidad su equilibrio?', ['asimetrico', 'asimétrico', 'equilibrio asimetrico', 'equilibrio asimétrico'], 'Asimétrico.', 'error')],
'2': [('Emma quiere que en su foto se vea toda la cancha con los equipos. ¿Usa un plano general o un primer plano?', ['plano general', 'general', 'un plano general'], 'Un plano general.', 'aplicar'),
      ('Dante se sube a un banco y dibuja a su gato desde arriba. ¿Es picado o contrapicado?', ['picado', 'es picado'], 'Picado.', 'aplicar'),
      ('En una historieta, la viñeta muestra solamente un reloj en una muñeca. ¿Es un plano detalle o un plano general?', ['plano detalle', 'detalle', 'un plano detalle'], 'Un plano detalle.', 'analizar'),
      ('Mirando desde el piso hacia lo alto de un mástil, Cata escribió «picado». ¿Cuál es el término correcto?', ['contrapicado', 'es contrapicado'], 'Contrapicado.', 'error')],
'3': [('El balcón de un departamento está al aire libre. ¿Es un espacio interior o exterior?', ['exterior', 'es exterior'], 'Exterior.', 'aplicar'),
      ('En la plaza de un pueblo pueden estar vecinos y visitantes. ¿Es un espacio público o privado?', ['publico', 'público', 'es publico', 'es público'], 'Público.', 'aplicar'),
      ('Para que su dibujo de un hospital se sienta calmo, Noa duda entre luz suave y luces que encandilan. ¿Cuál conviene probar?', ['luz suave', 'la luz suave', 'suave'], 'La luz suave.', 'analizar'),
      ('Iara afirma que el jardín de su abuela es público porque no tiene techo. ¿Cómo es en realidad: público o privado?', ['privado', 'es privado'], 'Privado.', 'error')],
'4': [('Una escultura de un pájaro se puede rodear. ¿Es bidimensional o tridimensional?', ['tridimensional', 'es tridimensional'], 'Tridimensional.', 'aplicar'),
      ('Ulises quiere mostrar la altura de las ventanas de una pared. ¿Dibuja la planta o la vista frontal?', ['vista frontal', 'la vista frontal', 'frontal'], 'La vista frontal.', 'aplicar'),
      ('Al armar su maqueta, Sol descubre que un ropero de cartón tapa la puerta. Todavía no lo pegó. ¿Le conviene moverlo o pegarlo así?', ['moverlo', 'mover', 'moverlo antes de pegar'], 'Moverlo.', 'analizar'),
      ('Pipo hizo las sillas de su maqueta enormes y las mesas diminutas, cada una con medidas al azar. ¿Qué le faltó respetar?', ['la escala', 'escala', 'la misma escala', 'una sola escala'], 'La escala.', 'error')],
}

# ============ MISIÓN 6 · Escultura y objeto ============
L6 = {
'1': {'temas': [
 T('Dar volumen con las manos', m('escultura'), m('escultura_x'),
   ('Modelado', 'Es la técnica que da forma a una materia blanda, como la arcilla o la masa, usando manos o herramientas.'),
   'En el modelado se puede sumar material, quitarlo o correrlo mientras sigue húmedo, así que permite probar y corregir. Es distinto de tallar, que parte de un bloque firme y solo saca, y de construir uniendo piezas que ya tienen su propia forma.',
   ['Modelar: materia blanda.', 'Se agrega, se quita y se corrige.']),
 T('Tres técnicas básicas', m('tecnicas_masa'),
   U('Uní cada pieza que querés hacer con una técnica que le sirve.', [['Un cuenco chico a partir de una bola', 'pellizcado'], ['Una jarra alta que crece en vueltas', 'rollitos'], ['Una cajita de lados rectos', 'placas']]),
   ('Pellizcado', 'Es la técnica que hunde el pulgar en una bola de arcilla y adelgaza sus paredes apretándolas con los dedos.'),
   'Antes de empezar se amasa para que el material quede parejo y tenga menos aire atrapado. Además del pellizcado, se pueden apilar rollitos o armar con placas. En esos dos casos conviene marcar las zonas de contacto, humedecerlas apenas y alisar la unión para que las partes no se separen.',
   ['Primero amasar.', 'Las uniones se trabajan bien.']),
 T('Secar sin apuro', REC('El secado de un cuenco de arcilla', '🏺', [['Revisar', '👀', 'alisar uniones y buscar partes demasiado gruesas', 'una pieza pareja'], ['Cubrir', '🛍️', 'taparlo flojo para que pierda humedad despacio', 'un secado lento'], ['Esperar', '🌥️', 'dejarlo en un lugar sin sol directo ni estufa', 'menos riesgo de grietas'], ['Terminar', '🎨', 'recién cuando está seco, decidir cómo decorarlo', 'una pieza lista']]),
   O('Terminaste de modelar una taza. Ordená lo que sigue.', ['Revisar y alisar las uniones', 'Cubrirla sin apretar', 'Esperar a la sombra hasta que seque', 'Decorarla']),
   ('Secado', 'Es el tiempo en que la pieza pierde el agua que tenía y pasa de estar blanda a estar firme.'),
   'Si una parte se seca mucho más rápido que otra, se encogen de manera despareja y pueden aparecer rajaduras. Por eso conviene que sea lento. La arcilla puede cocinarse después en un horno especial, siempre a cargo de personas adultas capacitadas, mientras que muchas masas caseras solo se dejan secar al aire.',
   ['Lento y parejo.', 'Lejos del sol fuerte.'])],
 'recuerda': [
   R('Amasar', 'Es presionar y plegar la masa varias veces para que quede pareja antes de modelar.', 'trabajar la arcilla sobre la mesa'),
   R('Rollitos', 'Son tiras redondeadas que se apilan y se unen para levantar las paredes de una pieza.', 'una vasija alta'),
   R('Placas', 'Son láminas de masa de grosor parejo que se cortan y se juntan por sus bordes.', 'los lados de una caja'),
   R('Grieta', 'Es una rajadura que puede aparecer en una pieza, por ejemplo cuando seca de manera despareja.', 'una línea abierta en la base')]},
'2': {'temas': [
 T('Ensamblar', m('ensamblar_objetos'),
   CL('Querés armar un animal con descartes. ¿Qué material puede usarse y cuál conviene dejar?', ['Se puede usar', 'Mejor dejarlo'], [['Una caja limpia y seca', 0], ['Tapas plásticas lavadas', 0], ['Un tubo de cartón sano', 0], ['Un vidrio roto', 1], ['Una pila usada que pierde líquido', 1], ['Un envase de un producto tóxico', 1]]),
   ('Ensamblaje', 'Es una obra con volumen que se arma reuniendo y uniendo objetos o partes que ya existían antes.'),
   'No hace falta fabricar cada forma desde cero: una lata, un tubo o una tapa ya traen la suya. Conviene probar distintas posiciones antes de fijar y rodear lo que vas armando. Los materiales tienen que estar limpios y secos, sin filos ni restos que puedan hacer daño.',
   ['Cada pieza aporta su forma.', 'Limpios y seguros.']),
 T('Formas de unir', m('unir_piezas'),
   EL([('Querés que dos ramas cruzadas queden firmes sin perforarlas. ¿Qué probás?', ['Atarlas con hilo o alambre', 'Apoyarlas y no tocarlas', 'Pintarlas'], 'Pensá en algo que dé vueltas.'), ('Dos cartones gruesos tienen ranuras que calzan. ¿Qué unión es?', ['Un encastre', 'Un pegado', 'Un atado'], 'No hace falta adhesivo.'), ('Una unión necesita clavos. ¿Cómo se hace?', ['Con ayuda de una persona adulta', 'A las apuradas', 'Sosteniendo el clavo con la boca'], 'La seguridad primero.')]),
   ('Unión', 'Es la manera en que dos partes quedan vinculadas para que la obra se sostenga y no se desarme.'),
   'Se puede pegar, atar, encastrar o, con ayuda, clavar y abrochar. Para elegir pensá cuánto pesa cada parte, de qué material es y si tiene que moverse. A veces conviene combinar dos formas. Antes de dar por terminada la obra, movela con cuidado y revisá que nada quede flojo.',
   ['El material decide la unión.', 'Siempre comprobar.']),
 T('Decir algo con descartes', m('mensaje_pez'),
   U('Uní cada material con una idea que podría ayudar a contar.', [['Relojes que ya no andan', 'el paso del tiempo'], ['Teclados viejos', 'la basura electrónica'], ['Boletos usados', 'los viajes de todos los días']]),
   ('Reutilizar', 'Es dar un nuevo uso a algo que ya existe, en lugar de descartarlo o comprar un material distinto.'),
   'En una obra, los objetos usados conservan pistas de lo que fueron, y eso puede ayudar a comunicar. Elegir envases para hablar de consumo no es lo mismo que usarlos solo porque estaban cerca. Igual, cada persona puede interpretar la obra desde su experiencia, así que conviene escuchar qué entiende.',
   ['El material también habla.', 'Elegir con intención.'])],
 'recuerda': [
   R('Descarte', 'Es un objeto o resto que ya no se usa para lo que fue pensado y puede tener otro destino.', 'un tubo de cartón'),
   R('Encastre', 'Es una unión en la que una parte entra en un corte o hueco de otra y queda trabada.', 'dos piezas con ranuras'),
   R('Estabilidad', 'Es la capacidad que tiene una obra de mantenerse en su posición sin caerse.', 'una base ancha'),
   R('Intención', 'Es lo que quien crea busca comunicar o provocar con las decisiones que toma.', 'hacer pensar en el consumo')]},
'3': {'temas': [
 T('Un objeto puede ser obra', m('objeto_obra'),
   EL([('Una llave colgada junto a la puerta se usa a diario. Otra se exhibe sola en una sala con un título. ¿Qué cambió en la segunda?', ['El contexto y la intención con que se muestra', 'El metal del que está hecha', 'La forma de sus dientes'], 'El objeto puede ser igual.'), ('Algunos artistas presentaron objetos comunes como arte. ¿Qué invitaron a pensar?', ['Qué hace que algo se considere obra', 'Que ya nadie puede dibujar', 'Que los objetos dejan de existir'], 'Abrieron una pregunta.'), ('Alguien dice que una silla exhibida «no es arte». ¿Qué conviene hacer?', ['Conversar y pedir razones', 'Prohibirle opinar', 'Romper la silla'], 'Se puede debatir con argumentos.')]),
   ('Objeto encontrado', 'Es una cosa ya existente que un artista elige, separa de su uso habitual y propone como parte de una obra.'),
   'No hace falta que lo haya fabricado con sus manos: la decisión de elegirlo, ubicarlo y presentarlo forma parte del trabajo. Al cambiar de lugar, dejamos de pensar solo en para qué sirve y empezamos a mirar su forma, su historia o las ideas que despierta. No todas las personas lo van a interpretar igual.',
   ['Elegir también es decidir.', 'Otro lugar, otra mirada.']),
 T('Tres maneras de transformar', m('transformar_objeto'),
   CL('¿Qué operación se hizo sobre cada objeto?', ['Descontextualizar', 'Combinar', 'Modificar'], [['Un colador exhibido en una vitrina', 0], ['Un tenedor colgado en un cuadro', 0], ['Un teléfono unido a un caracol', 1], ['Una bota con plumas pegadas a una jaula', 1], ['Una silla cubierta de lana', 2], ['Una valija pintada como un cielo', 2]]),
   ('Descontextualizar', 'Es sacar un objeto del lugar o la función en que solemos verlo para que se lo mire de una manera nueva.'),
   'También se lo puede combinar con otra cosa, y de esa unión nace una idea que ninguna de las dos tenía sola. O se lo puede modificar pintándolo, cubriéndolo o cambiando alguna parte. Antes de transformar algo que no es tuyo, siempre hay que pedir permiso.',
   ['Cambiar de lugar, unir o modificar.', 'Pedí permiso antes.']),
 T('Mostrar también comunica', m('mostrar_obra'),
   O('Vas a exhibir tu objeto transformado. Ordená la preparación.', ['Elegir dónde se va a ver', 'Colocar una base firme', 'Probar de dónde llega la luz', 'Escribir el título y ubicar el cartel']),
   ('Montaje', 'Es la manera en que se prepara y se ubica una obra para que el público pueda verla y recorrerla.'),
   'La altura, el fondo, el espacio libre alrededor, la luz y el título cambian la experiencia. Una base firme además protege la pieza y evita accidentes. El título no tiene que explicar todo: puede sumar una pista que abra preguntas. Probá varias opciones y pedí a alguien que te cuente qué ve.',
   ['Base, luz y título.', 'Seguridad al ubicar.'])],
 'recuerda': [
   R('Objeto cotidiano', 'Es una cosa que usamos con frecuencia en la vida diaria y que conocemos muy bien.', 'una cuchara'),
   R('Contexto', 'Es el lugar y la situación en que vemos algo, que influyen en cómo lo entendemos.', 'una sala de exposición'),
   R('Título', 'Es el nombre que acompaña a una obra y que puede orientar la manera de mirarla.', 'llamar «Descanso» a una figura recostada'),
   R('Base', 'Es el apoyo sobre el que se coloca una pieza para sostenerla y separarla de su entorno.', 'un cubo blanco')]},
'4': {'temas': [
 T('Del plano al envase', m('packaging'),
   EL([('Dibujaste una caja abierta y aplanada, con sus caras unidas. ¿Qué es ese dibujo?', ['El desarrollo plano', 'Una vista frontal', 'Un boceto de gesto'], 'Después se pliega.'), ('Al armar tu caja no queda dónde pegar una cara. ¿Qué faltó prever?', ['Una solapa', 'Un título', 'Una sombra'], 'Es una pestaña extra.'), ('Antes de usar cartón bueno querés saber si el desarrollo cierra. ¿Qué hacés?', ['Una prueba en papel', 'Cortar todo el cartón', 'Pegarlo sin mirar'], 'Probar barato primero.')]),
   ('Desarrollo plano', 'Es el dibujo de un cuerpo abierto y extendido sobre una superficie, con las caras que después se pliegan.'),
   'Para planearlo se piensa qué caras necesita el cuerpo y cuáles tienen que quedar unidas para cerrar bien. Se agregan solapas donde haga falta pegar. Una caja de cartón que ya no usás se puede abrir con cuidado para descubrir cómo está armada y tomarla como punto de partida.',
   ['Primero plano.', 'Las solapas permiten pegar.']),
 T('Cortar, plegar y pegar', m('armar_portalapices'),
   O('Vas a armar una caja para guardar botones. Ordená los pasos.', ['Medir y trazar el desarrollo', 'Cortar el contorno', 'Marcar y doblar los pliegues', 'Pegar las solapas']),
   ('Solapa', 'Es una pestaña que se agrega al borde de una cara para ponerle adhesivo y unirla con otra.'),
   'Conviene cortar por las líneas de afuera y no por las de plegado. Antes de doblar, se marca el pliegue sin atravesar el cartón. Si usás tijera, cortá con cuidado, y para cualquier herramienta filosa pedí ayuda adulta. Es más fácil decorar las caras cuando la pieza todavía está plana.',
   ['Marcar antes de doblar.', 'Decorar cuando está plano.']),
 T('Volúmenes básicos', m('volumenes_basicos'),
   U('Uní cada objeto con el volumen al que más se parece.', [['Un dado', 'cubo'], ['Una lata de conservas', 'cilindro'], ['Un gorro de cumpleaños', 'cono'], ['Una carpa de cuatro lados en punta', 'pirámide']]),
   ('Volumen básico', 'Es una forma tridimensional simple, como el cubo o el cilindro, que sirve de punto de partida para construir.'),
   'Muchos objetos se pueden pensar como una combinación de estas formas: un cohete puede salir de un cilindro con un cono arriba, y una casa de un cubo con una pirámide. Mirar así ayuda a planear qué piezas necesitás, en qué orden unirlas y cuál conviene usar como base.',
   ['Formas simples que se combinan.', 'La base tiene que sostener.'])],
 'recuerda': [
   R('Cara', 'Es cada una de las superficies que cierran un cuerpo con volumen, como una caja.', 'el frente de un cubo'),
   R('Pliegue', 'Es la línea por donde se dobla el cartón o el papel para levantar una cara.', 'una línea punteada'),
   R('Cilindro', 'Es un cuerpo con dos bases redondas iguales unidas por una superficie curva.', 'un tubo con tapas'),
   R('Cono', 'Es un cuerpo con una base redonda y una superficie curva que termina en punta.', 'un gorro de fiesta')]},
}

A6 = {
'1': [
 MC('[[conformado:modelar]] ¿Qué operación muestra la animación?', ['Modelar', 'Cortar', 'Perforar'], 'Modelar', 'Se da forma a una materia blanda.'),
 CLA('[[esquema]] Completá el esquema: ¿se hace con materia blanda o con un bloque duro que se talla?', ['Modelado', 'Tallado'], [('Dar forma a una bola de arcilla', 'Modelado'), ('Sumar una nariz de masa', 'Modelado'), ('Sacar astillas de una madera', 'Tallado'), ('Raspar un jabón con un palito', 'Tallado')], 'Modelar permite sumar; tallar solo saca.'),
 ERR('Joaquín contó cómo hizo su vasija. Tocá la frase equivocada.', ['Amasé bien antes de empezar.', 'Apilé rollitos y alisé las uniones.', 'La puse junto a la estufa para que secara de golpe.', 'La decoré cuando estaba seca.'], 2, 'Un secado brusco puede agrietarla.'),
 UNI('[[causas]] Uní cada cuidado con lo que busca.', [('Amasar antes', 'que la masa quede pareja'), ('Alisar las uniones', 'que las partes no se separen'), ('Secar despacio', 'evitar rajaduras'), ('Hacer paredes parejas', 'que sequen de modo similar')], 'Cada cuidado previene un problema.')],
'2': [
 MS('[[chequeo]] «Si es reciclado, cualquier basura sirve y la obra ya cuida el planeta».', ['No revisa si el material es limpio y seguro', 'Da por hecho que usar descartes alcanza', 'Habla del planeta', 'Es una frase corta'], ['No revisa si el material es limpio y seguro', 'Da por hecho que usar descartes alcanza'], 'Hay que elegir los materiales con cuidado.'),
 CLA('[[balanza]] ¿Conviene unir con mucho pegamento una pieza pesada? Pesá cada argumento.', ['A favor', 'En contra'], [('No deja agujeros en el material', 'A favor'), ('Es fácil de aplicar', 'A favor'), ('Puede tardar mucho en secar', 'En contra'), ('El peso puede despegarla', 'En contra')], 'A veces conviene sumar un atado o un encastre.', 'analizar'),
 UNI('[[memorama]] Uní cada ejemplo con su forma de unir.', [('Cola vinílica entre dos cartones', 'pegar'), ('Piolín alrededor de dos palitos', 'atar'), ('Dos ranuras que calzan', 'encastrar'), ('Broches puestos con un adulto', 'abrochar')], 'Mirá qué sujeta las partes.'),
 ORD('[[etapas]] Ordená cómo crear un ensamblaje.', ['Pensar qué querés contar', 'Reunir y limpiar materiales', 'Probar posiciones sin fijar', 'Unir y revisar que no se desarme'], 'De la idea a la obra firme.')],
'3': [
 CLA('[[esquema]] ¿Cada acción combina o modifica un objeto?', ['Combinar', 'Modificar'], [('Unir una escoba con un sombrero', 'Combinar'), ('Sumar una rueda a una lámpara', 'Combinar'), ('Pintar una pava de dorado', 'Modificar'), ('Forrar un reloj con papel', 'Modificar')], 'Combinar suma otro objeto; modificar cambia el propio.'),
 MS('[[chequeo]] «No es arte porque no lo hizo con las manos. Punto, no hay nada que discutir».', ['No considera la elección y la presentación del artista', 'Cierra la discusión sin escuchar razones', 'Menciona las manos', 'Termina con «punto»'], ['No considera la elección y la presentación del artista', 'Cierra la discusión sin escuchar razones'], 'Se puede opinar distinto, con argumentos.'),
 MC('Un zapato viejo tiene un título que dice «Mil caminos». ¿Qué aporta ese título?', ['Una pista para pensar en su historia', 'La medida exacta del zapato', 'La prueba de que nadie lo usó'], 'Una pista para pensar en su historia', 'El título orienta la mirada.', 'analizar'),
 ORD('[[etapas]] Ordená cómo trabajar con un objeto cotidiano.', ['Elegirlo y pedir permiso', 'Observar su forma y su historia', 'Probar una transformación', 'Presentarlo con base y título'], 'De la elección al montaje.')],
'4': [
 NUM('[[problema]] Cada caja chica es un cubo y necesitás una cara de cartón por cada lado. Vas a armar 3 cajas con tapa. ¿Cuántas caras cuadradas tenés que dibujar?', 18, 'Un cubo tiene 6 caras: 3 × 6 = 18.'),
 UNI('[[causas]] Uní cada acción con lo que permite lograr.', [('Probar en papel', 'ver si la forma cierra'), ('Agregar solapas', 'tener dónde pegar'), ('Marcar el pliegue', 'doblar derecho'), ('Decorar en plano', 'trabajar con comodidad')], 'Cada paso prepara el siguiente.'),
 ERR('Malena explicó cómo armó su caja. Tocá la frase equivocada.', ['Dibujé el desarrollo con solapas.', 'Corté por todas las líneas de plegado.', 'Marqué los dobleces con una regla.', 'Usé poco pegamento.'], 1, 'Por las líneas de plegado se dobla, no se corta.'),
 MS('Elegí los DOS volúmenes que tienen al menos una base redonda.', ['Cilindro', 'Cono', 'Cubo', 'Pirámide de base cuadrada'], ['Cilindro', 'Cono'], 'Mirá la forma de las bases.')],
'5': [
 ORD('[[etapas]] Vas a construir un cohete de cartón. Ordená el trabajo.', ['Pensar qué volúmenes lo forman', 'Trazar y cortar los desarrollos', 'Armar cada volumen', 'Unirlos y revisar que se sostenga'], 'Del plan a la obra.'),
 TABLA('Escribí la técnica: ROLLITOS o PLACAS.', ['Descripción', 'Técnica'], [['Tiras redondeadas que se apilan', ''], ['Láminas cortadas y unidas por los bordes', '']], {'1|Técnica': ['rollitos', 'rollos'], '2|Técnica': ['placas', 'placa']}, 'Una crece en vueltas; la otra usa láminas.'),
 UNI('[[memorama]] Uní cada obra con lo que se hizo.', [('Una figura de arcilla', 'modelar'), ('Un robot de envases', 'ensamblar'), ('Una taza exhibida como obra', 'descontextualizar'), ('Una caja plegada', 'construir desde un desarrollo')], 'Mirá cómo nació cada una.'),
 MC('Tu escultura se cae cada vez que la apoyás. ¿Qué cambio probarías primero?', ['Ensanchar o reforzar la base', 'Cambiarle el título', 'Pintarla de otro color'], 'Ensanchar o reforzar la base', 'La estabilidad depende del apoyo.', 'analizar')],
}

E6 = [
 [1, MC('Con una bola de masa, Rita agrega orejas y saca un poco para marcar la boca. ¿Qué técnica usa?', ['Modelado', 'Frotage', 'Grabado'], 'Modelado', 'Trabaja una materia blanda.', 'aplicar')],
 [1, CLA('Clasificá cada acción según la técnica.', ['Pellizcado', 'Placas'], [('Hundir el pulgar en una bola', 'Pellizcado'), ('Apretar las paredes con los dedos', 'Pellizcado'), ('Estirar una lámina pareja', 'Placas'), ('Cortar lados rectos y unirlos', 'Placas')], 'Pensá cómo se forma la pared.')],
 [1, TF('Para que una pieza de arcilla no se raje, lo mejor es secarla rápido al sol fuerte.', 'Falso', 'Conviene un secado lento y parejo.', 'error')],
 [2, FB('La obra con volumen que se arma uniendo objetos que ya existían se llama ___.', [['ensamblaje', 'un ensamblaje', 'ensamblado']], 'Reúne piezas.')],
 [2, MC('Dos cartones quedan trabados porque uno entra en el corte del otro. ¿Cómo están unidos?', ['Con un encastre', 'Con un atado', 'Con cola'], 'Con un encastre', 'Las formas calzan entre sí.', 'aplicar')],
 [2, MS('Elegí los DOS materiales que se pueden reutilizar tal como están, si están limpios y secos.', ['Tapas plásticas', 'Un tubo de cartón', 'Un foco roto', 'Una lata con filo suelto'], ['Tapas plásticas', 'Un tubo de cartón'], 'Nada que corte.', 'analizar')],
 [3, MC('Un artista elige un balde común, lo pone en una sala y le da un título. ¿Cómo se llama ese tipo de pieza?', ['Objeto encontrado', 'Modelado', 'Desarrollo plano'], 'Objeto encontrado', 'Lo elige y lo presenta como obra.', 'aplicar')],
 [3, ORD('Ordená cómo montar una pieza para mostrarla.', ['Elegir el lugar', 'Poner una base firme', 'Probar la luz', 'Colocar el título'], 'Del espacio al cartel.')],
 [3, FB('Pegás alas de papel a un candado: al unir dos cosas para crear una idea nueva, la operación se llama ___.', [['combinar', 'combinacion', 'combinación']], 'La unión crea una idea nueva.', 'analizar')],
 [4, MC('Vas a hacer una pirámide de cartón. ¿Qué dibujás antes de cortar?', ['Su desarrollo plano', 'Su sombra', 'Su vista de costado'], 'Su desarrollo plano', 'Es el cuerpo abierto sobre el plano.', 'aplicar')],
 [4, UNI('Uní cada parte de un cuerpo de cartón con su función.', [('Cara', 'cerrar una parte del cuerpo'), ('Solapa', 'dar lugar al adhesivo'), ('Línea de pliegue', 'indicar por dónde doblar')], 'Cada parte cumple algo distinto.')],
 [4, ORD('Ordená cómo armar un cuerpo de cartón.', ['Trazar el desarrollo', 'Cortar el contorno', 'Marcar los pliegues', 'Pegar las solapas'], 'Del trazo al volumen.')],
 [4, MC('Querés construir una torre de castillo redonda con techo en punta. ¿Qué dos volúmenes combinás?', ['Cilindro y cono', 'Cubo y cubo', 'Pirámide y cubo'], 'Cilindro y cono', 'Uno es redondo y el otro termina en punta.', 'analizar')],
]

CARP6 = {
'1': [('Alma hunde el pulgar en una bola de arcilla y aprieta las paredes para hacer un cuenco. ¿Qué técnica usa?', ['pellizcado', 'el pellizcado', 'pellizco'], 'Pellizcado.', 'aplicar'),
      ('Ciro quiere una caja de arcilla con lados rectos. ¿Le conviene usar placas o pellizcado?', ['placas', 'las placas', 'usar placas'], 'Placas.', 'aplicar'),
      ('Una figura tiene una parte finita y otra muy gruesa. Si secan a ritmos distintos, ¿qué puede aparecer?', ['grietas', 'una grieta', 'grieta', 'rajaduras', 'una rajadura'], 'Grietas.', 'analizar'),
      ('Para apurarse, Juana deja su cuenco húmedo al rayo del sol. ¿Dónde convenía dejarlo: a la sombra o al sol?', ['a la sombra', 'sombra', 'en la sombra'], 'A la sombra.', 'error')],
'2': [('Beto une tapas, un tubo y una caja para armar un perro que se puede rodear. ¿Hizo un ensamblaje o un dibujo?', ['ensamblaje', 'un ensamblaje'], 'Un ensamblaje.', 'aplicar'),
      ('Para sujetar dos cañas cruzadas, Luz da varias vueltas de hilo. ¿Qué forma de unir usa: atar o encastrar?', ['atar', 'las ata', 'atado'], 'Atar.', 'aplicar'),
      ('Un móvil tiene una pieza pesada colgada con una gota de cola y se bambolea. ¿Conviene reforzar la unión o dejarla así?', ['reforzar', 'reforzarla', 'reforzar la union', 'reforzar la unión'], 'Reforzar la unión.', 'analizar'),
      ('Nahuel pegó en su obra un pedazo de vidrio roto porque brilla, y alguien puede cortarse. ¿Qué tiene que hacer con ese vidrio: sacarlo o dejarlo?', ['sacarlo', 'sacar', 'quitarlo'], 'Sacarlo.', 'error')],
'3': [('Renata cuelga un peine dentro de un marco en una pared de exposición. ¿Lo descontextualiza o lo deja en su uso habitual?', ['lo descontextualiza', 'descontextualiza', 'descontextualizar'], 'Lo descontextualiza.', 'aplicar'),
      ('Octavio pinta de violeta una maceta vieja y le cambia el aspecto. ¿Qué hizo: modificarla o solo cambiarla de lugar?', ['modificarla', 'modificar', 'la modifico', 'la modificó'], 'Modificarla.', 'aplicar'),
      ('Entre muchas cosas apiladas, la pieza de Mía casi no se ve. ¿Qué puede separarla: una base o más cosas alrededor?', ['una base', 'base', 'la base'], 'Una base.', 'analizar'),
      ('Pedro quiere transformar el sombrero de su tía sin avisarle. ¿Qué tiene que hacer antes de tocarlo?', ['pedir permiso', 'pedirle permiso', 'preguntarle', 'pedir permiso a su tia', 'pedir permiso a su tía'], 'Pedir permiso.', 'error')],
'4': [('Isa dibuja las seis caras unidas de un cubo sobre un cartón, con pestañas. ¿Cómo se llama ese dibujo?', ['desarrollo plano', 'desarrollo', 'el desarrollo plano', 'un desarrollo plano'], 'Desarrollo plano.', 'aplicar'),
      ('Un tubo con dos tapas redondas iguales, ¿se parece a un cono o a un cilindro?', ['cilindro', 'un cilindro', 'a un cilindro'], 'A un cilindro.', 'aplicar'),
      ('Lisandro quiere dobleces derechos en un cartón grueso. ¿Le conviene marcarlos antes o doblar de golpe?', ['marcarlos antes', 'marcar antes', 'marcarlos', 'marcar'], 'Marcarlos antes.', 'analizar'),
      ('Al cortar, Amparo le sacó todas las pestañas a su desarrollo y no tiene dónde poner cola. ¿Cómo se llaman esas pestañas?', ['solapas', 'las solapas', 'solapa'], 'Solapas.', 'error')],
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

TOD = {5: (L5, A5, E5, CARP5), 6: (L6, A6, E6, CARP6)}
for n in ([int(x) for x in sys.argv[1:]] or [5, 6]):
    print('=== MISIÓN', n)
    guardar(os.path.join(RAIZ, f'contenido/arte-1/mision-{n}/mision-{n}.json'), ajustes=aplicar(*TOD[n]))
