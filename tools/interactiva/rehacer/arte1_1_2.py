# Arte y Comunicación I · Misiones 1 y 2 (COMUNES): lección interactiva, actividades, generales, examen y carpeta.
# Las clases animadas NO se tocan.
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

# ============ MISIÓN 1 · Aprender a mirar ============
L1 = {
'1': {'temas': [
 T('Tres maneras de mirar', REC('Frente a un mural', '👤', [['Ver', '👀', 'la persona pasa y nota que hay algo pintado', 'alguien que vio'], ['Observar', '🔍', 'se detiene y busca colores, formas y detalles', 'alguien que observó'], ['Apreciar', '💬', 'valora lo que transmite y explica por qué', 'alguien que aprecia']]),
   CL('¿Qué está haciendo la persona en cada caso?', ['Ver', 'Observar', 'Apreciar'], [['Cruza la plaza sin fijarse en la estatua', 0], ['Pasa junto a un afiche mientras charla', 0], ['Cuenta cuántos colores usa un afiche', 1], ['Compara el tamaño de dos figuras pintadas', 1], ['Explica que un cuadro le da calma por sus azules', 2], ['Dice qué hace expresiva a una foto y por qué', 2]]),
   ('Observar', 'Es mirar con atención y con un propósito, buscando detalles, relaciones y diferencias que antes pasaban inadvertidos.'),
   'Cada día pasan delante de nuestros ojos muchísimas imágenes y casi no reparamos en ellas: eso es ver, algo que ocurre sin esfuerzo. Cuando decidimos detenernos aparece la observación. A partir de lo observado se puede dar un paso más y apreciar.',
   ['Ver sucede sin esfuerzo.', 'Observar pide atención.']),
 T('Apreciar es poder explicar', ESQ('Dos formas de opinar sobre la misma foto', ['Opinión', '¿Da razones?', 'Qué aporta'], [['«Me gusta»', 'no', 'dice una preferencia'], ['«Me gusta por el contraste entre la sombra y la pared clara»', 'sí', 'señala algo que se puede mirar'], ['«No me convence»', 'no', 'dice un rechazo'], ['«No me convence: lo importante queda tapado»', 'sí', 'permite conversar sobre la imagen']], 'Se puede apreciar algo que gusta y también algo que no.'),
   EL([('¿Cuál de estas opiniones muestra apreciación?', ['«Es expresivo porque la figura inclinada parece caerse»', '«Está bueno»', '«No sé, me da igual»'], 'Busca la que explica.'), ('Una obra no te gusta. ¿Podés apreciarla igual?', ['Sí, reconociendo qué la hace significativa', 'No, solo se aprecia lo que gusta', 'Solo si es famosa'], 'Apreciar no es lo mismo que gustar.'), ('¿Qué le falta a la frase «qué lindo dibujo» para ser una apreciación?', ['El porqué, apoyado en lo que se ve', 'El precio', 'El nombre de un museo'], 'Faltan razones.')]),
   ('Apreciar', 'Es valorar lo que se observa, reconociendo y explicando qué lo vuelve interesante, bello, expresivo o importante.'),
   'No alcanza con decir si algo agrada. Quien aprecia puede mostrar en qué parte de la imagen se apoya su opinión: un color, una forma, un gesto o la manera en que se ordenan las cosas. Esa capacidad no viene dada, porque se aprende practicando.',
   ['Se opina con razones.', 'Se puede aprender.']),
 T('Entrenar la mirada', CIC('Mirada', [['Mirar despacio', '⏱️', 'dedicá un minuto entero a un solo objeto'], ['Preguntar', '❓', 'qué forma, color y textura tiene'], ['Comparar', '⚖️', 'qué cambia frente a otro parecido'], ['Anotar', '✏️', 'escribí o dibujá lo que descubriste']]),
   O('Vas a entrenar la mirada con una hoja de árbol. Ordená lo que hacés.', ['La mirás sin apuro durante un minuto', 'Te preguntás cómo son su borde y su color', 'La ponés al lado de otra hoja parecida', 'Anotás y dibujás las diferencias']),
   ('Entrenar la mirada', 'Es practicar de manera repetida distintas acciones que ayudan a descubrir cada vez más cosas en lo que observamos.'),
   'Funciona como cualquier habilidad: mejora con el uso. Un buen ejercicio es elegir un objeto común, como una taza, y quedarse con él un rato largo. Al principio parece que no hay nada nuevo, pero de a poco aparecen sombras, marcas y diferencias de color.',
   ['La práctica se repite.', 'Anotar fija lo descubierto.'])],
 'recuerda': [
   R('Ver', 'Es percibir con los ojos de forma automática, sin prestar una atención especial.', 'pasar junto a un cartel'),
   R('Observar', 'Es mirar con atención y con un propósito para descubrir detalles.', 'contar las formas de un mural'),
   R('Apreciar', 'Es valorar lo observado y poder explicar por qué llama la atención.', 'decir qué transmite y por qué'),
   R('Comparar', 'Es mirar dos cosas a la vez para encontrar parecidos y diferencias.', 'dos hojas casi iguales')]},
'2': {'temas': [
 T('El punto y la línea', m('elementos_visuales', parte='punto_linea'),
   EL([('En una hoja en blanco hay una sola marca pequeña. ¿Qué es probable que pase?', ['Atrae la mirada hacia ella', 'Nadie la puede ver', 'Se convierte sola en un plano'], 'Un punto aislado concentra la atención.'), ('Un artista junta muchísimos puntos en una zona de la hoja. ¿Qué puede lograr?', ['Una sombra o una figura', 'Que la hoja quede vacía', 'Borrar la imagen'], 'Acumulados construyen zonas.'), ('Un punto se desplaza y deja su recorrido marcado. ¿Qué aparece?', ['Una línea', 'Un volumen real', 'Un color nuevo'], 'La línea es un recorrido.')]),
   ('Punto', 'Es la marca más pequeña del lenguaje visual: ocupa un lugar en el espacio y puede atraer la mirada.'),
   'Cuando aparece solo, el ojo va directo hacia él. Si se juntan muchos, pueden formar texturas, sombras e incluso imágenes completas. Y si imaginamos un punto que se mueve, el camino que deja es una línea, capaz de unir, separar o indicar hacia dónde mirar.',
   ['Solo, concentra la atención.', 'En movimiento, forma una línea.']),
 T('Lo que transmite una línea', ESQ('Tipos de línea y sensaciones frecuentes', ['Línea', 'Cómo es', 'Suele transmitir'], [['Horizontal', 'recta y acostada', 'calma'], ['Vertical', 'recta y parada', 'firmeza y altura'], ['Diagonal', 'recta e inclinada', 'movimiento y tensión'], ['Curva', 'cambia de dirección con suavidad', 'fluidez'], ['Quebrada', 'tramos rectos con ángulos', 'inquietud y energía']], 'Son tendencias: el resto de la imagen también influye.'),
   U('Uní cada línea con la sensación que suele dar.', [['Horizontal', 'calma'], ['Vertical', 'firmeza'], ['Diagonal', 'movimiento'], ['Quebrada', 'inquietud']]),
   ('Línea', 'Es el recorrido que deja un punto al moverse; sirve para unir, separar y marcar una dirección.'),
   'No todas producen el mismo efecto. Pensá en el horizonte del mar, en el tronco de un árbol alto o en un rayo: cada uno tiene una dirección y una forma distintas. Quien crea una imagen puede elegir sus líneas según la sensación que quiere provocar.',
   ['La dirección influye.', 'La forma también.']),
 T('El plano y la profundidad', m('planos_profundidad'),
   CL('¿Qué elemento visual predomina en cada ejemplo?', ['Punto', 'Línea', 'Plano'], [['Una sola estrella diminuta en un cielo liso', 0], ['Un lunar en medio de una tela', 0], ['Un cable que cruza el cielo', 1], ['El borde de un camino visto a lo lejos', 1], ['Una pared pintada de un solo color', 2], ['Un rectángulo de cartulina roja', 2]]),
   ('Plano', 'Es una superficie con dos dimensiones, ancho y alto, que puede aparecer cuando una línea se cierra o se extiende.'),
   'Hay planos de color, de textura y de luz. Cuando uno tapa parte de otro, parece que está adelante, y así una hoja lisa sugiere profundidad. En casi todas las imágenes conviven los tres elementos: puntos que marcan focos, líneas que guían y planos que organizan.',
   ['Tiene ancho y alto.', 'Superpuestos, crean profundidad.'])],
 'recuerda': [
   R('Foco', 'Es el lugar de una imagen que atrae primero la atención de quien mira.', 'un punto solo en la hoja'),
   R('Dirección', 'Es el sentido hacia donde una línea parece llevar la mirada.', 'hacia arriba en una vertical'),
   R('Quebrada', 'Es la línea formada por tramos rectos que se unen haciendo ángulos.', 'el dibujo de un rayo'),
   R('Superponer', 'Es colocar una cosa de manera que tape parte de otra.', 'un plano delante de otro')]},
'3': {'temas': [
 T('Forma y figura', m('elementos_visuales', parte='forma'),
   EL([('Dibujás un contorno cerrado y regular de tres lados. ¿Qué clase de forma es?', ['Geométrica', 'Orgánica', 'No tiene forma'], 'Es un triángulo.'), ('Una mancha de borde irregular, parecida a un charco, es una forma…', ['Orgánica', 'Geométrica', 'Sin contorno'], 'Es irregular, como en la naturaleza.'), ('¿En cuál caso reconocemos algo concreto?', ['Un contorno que dibuja un árbol', 'Una mancha que no representa nada', 'Un trazo abierto sin sentido'], 'Reconocer algo es clave.')]),
   ('Forma', 'Es el aspecto exterior de algo, es decir, su contorno, sin importar todavía qué cosa esté representando.'),
   'Algunas son geométricas, como el círculo o el cuadrado, y otras orgánicas, como una hoja o una nube. También existen formas abstractas, inventadas sin copiar nada real. Cuando en un contorno identificamos algo concreto, por ejemplo una casa, solemos llamarlo figura.',
   ['La forma es el contorno.', 'La figura se reconoce.']),
 T('Cómo se destaca una figura', ESQ('Contrastes que separan figura y fondo', ['Contraste', 'Ejemplo', 'Qué se nota'], [['Claro y oscuro', 'una silueta negra sobre cielo amarillo', 'se recorta el borde'], ['Grande y pequeño', 'una flor enorme sobre puntitos', 'una domina'], ['Lleno y vacío', 'una taza sola sobre una mesa despejada', 'la mirada va a la taza'], ['Casi sin contraste', 'un gato gris sobre una manta gris', 'cuesta distinguirlo']], 'Cuanto menor es la diferencia, más se confunden.'),
   U('Uní cada ejemplo con el contraste que usa.', [['Luna blanca en la noche', 'claro y oscuro'], ['Un edificio gigante entre casitas', 'grande y pequeño'], ['Un banco solo en una plaza vacía', 'lleno y vacío'], ['Hoja verde sobre pasto verde', 'casi sin contraste']]),
   ('Fondo', 'Es la zona que rodea a la figura y que, según cómo se diferencie de ella, la hace destacar.'),
   'Para que algo se vea, tiene que distinguirse de lo que está alrededor. Una remera blanca se pierde sobre una pared blanca, pero resalta contra una oscura. Quien diseña un afiche o toma una foto usa ese recurso para dirigir la atención adonde quiere.',
   ['El contraste separa.', 'Sin diferencia, se confunden.']),
 T('Figura, fondo y espacio vacío', m('elementos_visuales', parte='figura'),
   X('completar_banco_x', 'Dibujás una silla. Llevá cada ficha a su hueco.', [{'texto': 'La madera de las patas ocupa el espacio [[positivo]]. El hueco entre las patas es espacio [[negativo]]. La silla es la [[figura]] y la pared de atrás es el [[fondo]].', 'extra': ['contorno', 'punto']}]),
   ('Espacio negativo', 'Es el espacio vacío que rodea a la figura o que queda entre sus partes cuando la miramos.'),
   'Al mirar, el cerebro separa una figura de un fondo, y en algunas imágenes los dos pueden intercambiarse: aparece una copa o aparecen dos perfiles. El lugar que ocupa la figura es el espacio positivo. Dibujar los huecos, y no solo el objeto, ayuda a lograr contornos más precisos.',
   ['Positivo: lo ocupado.', 'Negativo: lo que lo rodea.'])],
 'recuerda': [
   R('Contorno', 'Es la línea o el borde que marca por dónde termina una forma.', 'el borde de una hoja'),
   R('Orgánica', 'Se dice de la forma irregular, parecida a las que aparecen en la naturaleza.', 'una nube'),
   R('Abstracta', 'Se dice de la forma inventada que no representa un objeto real.', 'una figura imaginaria'),
   R('Espacio positivo', 'Es el lugar que ocupa la figura dentro de una imagen.', 'el cuerpo de la silla')]},
'4': {'temas': [
 T('Primero, describir', m('leer_obra', parte='describir'),
   CL('¿La frase describe o ya opina?', ['Describe', 'Opina'], [['Hay dos personas sentadas en un banco', 0], ['El árbol ocupa el lado izquierdo', 0], ['El piso está pintado de marrón', 0], ['Es la mejor pintura del mundo', 1], ['Los colores son horribles', 1], ['La escena es preciosa', 1]]),
   ('Describir', 'Es decir qué aparece en una obra, como personajes, objetos, colores y lugares, sin agregar opiniones propias.'),
   'Es el primer paso porque obliga a mirar con calma antes de sacar conclusiones. Una buena descripción permite que otra persona imagine lo que hay, aunque no tenga la imagen delante. Si dos observadores pueden comprobar una frase mirando, esa frase pertenece a la descripción.',
   ['Se dice lo que se ve.', 'La opinión viene después.']),
 T('Después, analizar', m('composicion', modo='tercios'),
   U('Uní cada pregunta de análisis con lo que estudia.', [['¿Hay puntos, líneas y planos?', 'elementos'], ['¿Cuáles predominan: azules o rojos?', 'color'], ['¿Cómo se ordena lo que se ve?', 'composición'], ['¿Con qué materiales se hizo?', 'técnica']]),
   ('Analizar', 'Es estudiar cómo está construida una obra: sus elementos visuales, sus colores, su composición, su técnica y sus materiales.'),
   'Ya no se pregunta solo qué hay, sino cómo se hizo. Por ejemplo, la composición indica dónde está ubicada cada cosa. Una ayuda conocida divide el cuadro en tercios y observa qué queda cerca de los cruces; es una guía para mirar, no una obligación para crear.',
   ['Importa cómo está hecha.', 'La composición es el orden.']),
 T('Interpretar y valorar', m('leer_obra', parte='interpretar', obra=1), m('leer_obra_x'),
   ('Interpretar', 'Es proponer qué significa una obra o qué transmite, apoyando esa idea en cosas que se pueden observar.'),
   'Dos personas pueden entender algo distinto y las dos tener buenos argumentos. El último paso es valorar: dar una opinión fundamentada sobre lo que la obra logra y lo que provoca. Seguir el orden de describir, analizar, interpretar y valorar evita juzgar antes de haber mirado.',
   ['Puede haber varias lecturas.', 'Valorar pide razones.'])],
 'recuerda': [
   R('Descripción', 'Es la parte de la lectura que cuenta qué se ve, sin juzgarlo.', 'hay un barco y un sol'),
   R('Composición', 'Es la manera en que se organizan los elementos dentro de la imagen.', 'el árbol a un costado'),
   R('Técnica', 'Es el modo y los materiales con los que se realiza una obra.', 'acuarela sobre papel'),
   R('Fundamentar', 'Es acompañar una idea con razones que otra persona pueda revisar.', 'me transmite calma por sus azules')]},
}

A1 = {
'1': [
 UNI('[[memorama]] Uní cada palabra con su pista.', [('Ver', 'sin prestar atención'), ('Observar', 'buscar detalles'), ('Apreciar', 'valorar y explicar'), ('Anotar', 'registrar lo descubierto')], 'Repasá las tres pantallas.'),
 ERR('Martín explicó cómo mira. Tocá la frase equivocada.', ['Paso por el mural todos los días.', 'Hoy me detuve a contar sus colores.', 'Comparé dos de sus figuras.', 'Para apreciarlo me alcanzó con decir «está bueno».'], 3, 'Apreciar pide explicar.'),
 MC('Querés descubrir detalles de tu zapatilla. ¿Qué conviene hacer?', ['Mirarla despacio y anotar lo que encontrás', 'Echarle un vistazo mientras caminás', 'Recordarla sin mirarla'], 'Mirarla despacio y anotar lo que encontrás', 'La atención descubre.'),
 KW('Elegí un objeto cercano. Contá un detalle que se note solo al observarlo y cómo hiciste para encontrarlo.', 'Nombrá un detalle y lo que hiciste.', [['color', 'forma', 'marca', 'raya', 'mancha', 'borde', 'textura', 'sombra', 'letra', 'brillo', 'punto', 'línea', 'linea'], ['mir', 'observ', 'compar', 'despacio', 'minuto', 'acerc', 'pregunt', 'anot', 'toqu', 'fij']], 2, 'Un detalle concreto y una acción de observación.', 'analizar')],
'2': [
 CLA('[[esquema]] Completá el esquema: ¿qué suele transmitir cada línea?', ['Calma', 'Tensión o energía'], [('El horizonte del mar en reposo', 'Calma'), ('Una línea acostada y recta', 'Calma'), ('El zigzag de un rayo', 'Tensión o energía'), ('Una diagonal muy inclinada', 'Tensión o energía')], 'Mirá la dirección y los ángulos.'),
 UNI('[[memorama]] Uní cada elemento con su pista.', [('Punto', 'marca mínima'), ('Línea', 'recorrido'), ('Plano', 'ancho y alto'), ('Superposición', 'profundidad')], 'Repasá los elementos.'),
 ORD('[[etapas]] Ordená cómo crece una imagen, de lo más simple a lo más armado.', ['Marcás un punto', 'El punto se mueve y deja una línea', 'La línea se cierra y forma un plano', 'Superponés varios planos'], 'Punto, línea y plano.'),
 MC('Querés que un afiche sobre una carrera dé sensación de movimiento. ¿Qué líneas conviene usar?', ['Diagonales', 'Solo horizontales', 'Puntos sueltos y quietos'], 'Diagonales', 'Suelen sugerir movimiento.', 'analizar')],
'3': [
 CLA('[[balanza]] En un afiche, el título es amarillo claro sobre fondo blanco. Pesá cada argumento sobre dejarlo así.', ['A favor', 'En contra'], [('El estilo se ve delicado', 'A favor'), ('Combina con otros tonos suaves', 'A favor'), ('De lejos casi no se lee', 'En contra'), ('La figura se confunde con el fondo', 'En contra')], 'Pensá en lo que gana y lo que pierde.'),
 CLA('[[esquema]] Completá el esquema: ¿forma geométrica u orgánica?', ['Geométrica', 'Orgánica'], [('Un círculo trazado con compás', 'Geométrica'), ('Un rectángulo', 'Geométrica'), ('El contorno de una hoja', 'Orgánica'), ('Una mancha de agua', 'Orgánica')], 'Regular o irregular.'),
 ERR('Lola explicó figura y fondo. Tocá la frase equivocada.', ['La figura se distingue del fondo.', 'El contraste ayuda a separarlos.', 'El espacio negativo es el que ocupa la figura.', 'En algunas imágenes se pueden intercambiar.'], 2, 'El que ocupa la figura es el positivo.'),
 KW('Un cartel gris está sobre una pared gris y nadie lo ve. ¿Qué cambiarías y por qué?', 'Proponé un cambio y explicá qué mejora.', [['color', 'fondo', 'claro', 'oscur', 'contraste', 'tamaño', 'grande', 'borde'], ['ve', 'destac', 'distingu', 'nota', 'resalt', 'lee', 'separ', 'atenci']], 2, 'Más contraste para que se destaque.', 'analizar')],
'4': [
 ORD('[[etapas]] Ordená los pasos para leer una obra.', ['Describir', 'Analizar', 'Interpretar', 'Valorar'], 'Del ver al opinar.'),
 MS('[[chequeo]] «¡Esta obra es la peor! No hace falta mirarla: todos saben que no dice nada».', ['Juzga sin haber observado', 'No da ninguna razón comprobable', 'Habla de una obra', 'Usa signos de exclamación'], ['Juzga sin haber observado', 'No da ninguna razón comprobable'], 'Una valoración se apoya en lo que se ve.', 'analizar'),
 MC('[[tercios]] Querés ubicar al protagonista en un punto fuerte según la regla de los tercios. ¿Cuál elegís?', ['A', 'B', 'C', 'D'], 'B', 'Los puntos fuertes están donde se cruzan las líneas.'),
 CLA('¿Es parte de describir o de interpretar?', ['Describir', 'Interpretar'], [('Hay una ventana abierta', 'Describir'), ('La pared es azul', 'Describir'), ('La habitación transmite espera', 'Interpretar'), ('Parece que alguien acaba de irse', 'Interpretar')], 'Lo que se ve frente a lo que sugiere.', 'analizar')],
'5': [
 UNI('[[causas]] Uní cada decisión con el efecto que suele producir.', [('Dejar un punto solo', 'concentrar la atención'), ('Superponer planos', 'sugerir profundidad'), ('Usar líneas quebradas', 'dar inquietud'), ('Aumentar el contraste', 'destacar la figura')], 'Seguí cada efecto.'),
 TABLA('Escribí SÍ o NO.', ['Frase', '¿Es descripción?'], [['Hay tres árboles', ''], ['El paisaje es aburrido', '']], {'1|¿Es descripción?': ['sí', 'si'], '2|¿Es descripción?': ['no']}, 'Describir no es opinar.'),
 MC('Dos compañeras interpretan distinto un cuadro y las dos señalan detalles que se ven. ¿Qué corresponde decir?', ['Las dos lecturas pueden ser válidas', 'Una tiene que callarse', 'Interpretar no se puede'], 'Las dos lecturas pueden ser válidas', 'Importa que se apoyen en la obra.', 'analizar'),
 KW('Pensá en una imagen que conozcas. Describí algo que se vea en ella y después contá qué te transmite.', 'Primero lo que se ve; después la sensación o idea.', [['hay', 'se ve', 'color', 'forma', 'persona', 'árbol', 'arbol', 'cielo', 'fondo', 'figura', 'línea', 'linea', 'aparece', 'tiene'], ['transmit', 'siento', 'me hace', 'parece', 'da ', 'provoca', 'calma', 'alegr', 'trist', 'miedo', 'energ', 'recuerd']], 2, 'Una descripción y una interpretación.', 'analizar')],
}

E1 = [
 [1, MC('Julián se detiene ante un grafiti y busca qué formas se repiten. ¿Qué está haciendo?', ['Observando', 'Solo viendo', 'Ignorándolo'], 'Observando', 'Mira con atención y propósito.', 'aplicar')],
 [1, KW('¿Por qué «me gusta» no alcanza para apreciar una obra?', 'Pensá en lo que hay que agregar.', [['porqué', 'por qué', 'porque', 'razón', 'razon', 'explic', 'fundament', 'motivo'], ['ve', 'obra', 'color', 'forma', 'detalle', 'transmit', 'observ', 'atención', 'atencion']], 2, 'Hay que explicar con razones tomadas de la obra.', 'analizar')],
 [1, MS('Elegí las DOS acciones que ayudan a entrenar la mirada.', ['Comparar dos objetos parecidos', 'Anotar lo que descubrís', 'Pasar rápido por todo', 'Opinar sin mirar'], ['Comparar dos objetos parecidos', 'Anotar lo que descubrís'], 'Piden atención.')],
 [2, MC('Un dibujo muestra el tronco recto y parado de un árbol muy alto. ¿Qué suele transmitir esa línea?', ['Firmeza y altura', 'Mucha inquietud', 'Ninguna dirección'], 'Firmeza y altura', 'Es una vertical.', 'aplicar')],
 [2, FB('La superficie con ancho y alto se llama ___.', [['plano']], 'Puede nacer de una línea cerrada.')],
 [2, TF('Cuando un plano tapa parte de otro, puede dar sensación de profundidad.', 'Verdadero', 'Parece estar adelante.')],
 [3, CLA('Clasificá cada forma.', ['Geométrica', 'Orgánica'], [('Un cuadrado', 'Geométrica'), ('Un triángulo', 'Geométrica'), ('Una nube', 'Orgánica'), ('Una piedra irregular', 'Orgánica')], 'Regular o irregular.')],
 [3, MC('En una foto de una taza, ¿qué es el espacio negativo?', ['El vacío que la rodea y el hueco del asa', 'La cerámica de la taza', 'El café'], 'El vacío que la rodea y el hueco del asa', 'No es la figura.', 'aplicar')],
 [3, TF('Una figura se destaca más cuando es casi igual a su fondo.', 'Falso', 'Hace falta contraste.', 'error')],
 [4, MC('Frente a un cuadro decís: «Hay una casa roja y un camino». ¿Qué paso hiciste?', ['Describir', 'Interpretar', 'Valorar'], 'Describir', 'Contás lo que se ve.', 'aplicar')],
 [4, ORD('Ordená estas frases como en una lectura de obra.', ['Hay un sol bajo y un barco', 'Los colores cálidos ocupan la parte de arriba', 'Transmite el final de un día', 'Me parece lograda porque esos colores dan calma'], 'Describir, analizar, interpretar, valorar.')],
 [4, MC('¿Cuál es una interpretación apoyada en la obra?', ['«Transmite apuro por sus diagonales»', '«Es fea porque a mí no me gustan»', '«Tiene un marco de madera clara»'], '«Transmite apuro por sus diagonales»', 'Propone un sentido y lo apoya.', 'analizar')],
]

CARP1 = {
'1': [('Ana camina mirando su celular y apenas nota un afiche. Bruno se para y compara sus colores. ¿Quién está observando: Ana o Bruno?', ['bruno'], 'Bruno.', 'aplicar'),
      ('Una compañera dice: «Me atrae esta foto porque la luz marca las arrugas de las manos». ¿Está apreciando o solo viendo?', ['apreciando', 'esta apreciando', 'está apreciando'], 'Apreciando.', 'analizar'),
      ('Para entrenar la mirada ponés dos hojas lado a lado y buscás qué cambia. ¿Estás comparando o adivinando?', ['comparando', 'estoy comparando'], 'Comparando.', 'aplicar'),
      ('Pedro asegura que si una obra no le gusta, es imposible apreciarla. ¿Es verdadero o falso?', ['falso', 'es falso'], 'Falso.', 'error')],
'2': [('Dibujás el zigzag de un rayo. ¿Qué tipo de línea es: curva o quebrada?', ['quebrada', 'una quebrada', 'línea quebrada', 'linea quebrada'], 'Quebrada.', 'aplicar'),
      ('Querés que un paisaje con agua quieta transmita calma. ¿Qué línea conviene que predomine: horizontal o quebrada?', ['horizontal', 'la horizontal'], 'La horizontal.', 'aplicar'),
      ('En una imagen, una montaña tapa parte de otra. ¿Cuál parece estar más cerca: la que tapa o la tapada?', ['la que tapa', 'que tapa'], 'La que tapa.', 'analizar'),
      ('Sofía dice que un rectángulo pintado de verde es un punto. ¿Qué elemento es en realidad?', ['plano', 'un plano'], 'Un plano.', 'error')],
'3': [('Recortás un círculo perfecto de cartulina. ¿Es una forma geométrica u orgánica?', ['geometrica', 'geométrica'], 'Geométrica.', 'aplicar'),
      ('Tenés una pared negra. Para que una estrella de papel se destaque, ¿la hacés blanca o gris muy oscuro?', ['blanca', 'la hago blanca'], 'Blanca.', 'aplicar'),
      ('Al dibujar una bicicleta mirás los huecos entre los caños. ¿Estás mirando el espacio positivo o el negativo?', ['negativo', 'el negativo', 'espacio negativo', 'el espacio negativo'], 'El negativo.', 'analizar'),
      ('Dante llama «contorno» a toda la pared lisa que queda detrás y alrededor de un gato pintado. ¿Cuál es el nombre correcto de esa zona?', ['fondo', 'el fondo'], 'El fondo.', 'error')],
'4': [('Mirás una pintura y decís: «Hay un perro junto a una puerta». ¿Estás describiendo o valorando?', ['describiendo', 'estoy describiendo'], 'Describiendo.', 'aplicar'),
      ('Te preguntás si una obra se hizo con acuarela o con recortes de papel. ¿En qué paso estás: analizar o valorar?', ['analizar', 'en analizar', 'analisis', 'análisis'], 'Analizar.', 'aplicar'),
      ('Alguien afirma que un cuadro transmite soledad porque hay una sola figura pequeña en un espacio enorme. ¿Está interpretando o solo describiendo?', ['interpretando', 'esta interpretando', 'está interpretando'], 'Interpretando.', 'analizar'),
      ('Eva quiere valorar una escultura antes de mirarla bien. En el orden aprendido, ¿cuál es el primer paso?', ['describir', 'la descripción', 'la descripcion'], 'Describir.', 'error')],
}

# ============ MISIÓN 2 · Dibujar lo que vemos ============
L2 = {
'1': {'temas': [
 T('Dibujar lo que está delante', ESQ('El mismo objeto, dos maneras de dibujarlo', ['Qué dibujamos', 'De memoria, como símbolo', 'Mirando el objeto real'], [['Una taza', 'un rectángulo con un asa igual siempre', 'se nota el óvalo de la boca desde ese lugar'], ['Una casa', 'cuadrado y techo en triángulo', 'aparecen sus ventanas, alturas y detalles propios'], ['Una mano', 'cinco palitos parejos', 'cada dedo tiene un largo y una posición'], ['Un árbol', 'tronco y bola verde', 'las ramas se abren de forma irregular']], 'El símbolo resume una idea; la observación muestra ese objeto en particular.'),
   CL('¿Quién dibuja de memoria y quién observa?', ['De memoria', 'Observando'], [['Hace el sol con rayos iguales sin mirar nada', 0], ['Repite la casita que aprendió de chico', 0], ['Dibuja una flor como siempre, sin tenerla cerca', 0], ['Mira la maceta y copia que está inclinada', 1], ['Compara el largo real de las hojas', 1], ['Levanta la vista a cada rato hacia el objeto', 1]]),
   ('Dibujo de observación', 'Es el dibujo que se hace mirando un objeto real, para representarlo como se ve y no como se imagina.'),
   'Todos guardamos en la cabeza dibujos rápidos de casi todo. Cuando dibujamos sin mirar, esos símbolos aparecen solos y reemplazan lo que tenemos delante. Para evitarlo conviene levantar la vista muchas veces y preguntarse cómo es de verdad cada borde, cada tamaño y cada inclinación.',
   ['Los símbolos pueden engañar.', 'Hay que mirar a menudo.']),
 T('De lo general a lo particular', REC('Dibujar una botella', '✏️', [['Encajar', '⬜', 'con trazos suaves se marca el tamaño y la posición total', 'una caja de guía'], ['Estructura', '🔷', 'dentro se ubican las formas simples', 'formas armadas'], ['Contorno', '🖊️', 'se afina el borde con líneas más firmes', 'un borde definido'], ['Detalle', '🔎', 'se suman etiqueta, texturas y marcas', 'un dibujo terminado']]),
   O('Vas a dibujar una pera. Ordená lo que hacés.', ['Marcás suavemente cuánto ocupa en la hoja', 'Armás dos formas simples, una grande y una chica', 'Afinás el borde mirando la fruta', 'Agregás las manchas de la cáscara']),
   ('Encaje', 'Es el primer paso del dibujo: marcar con trazos muy suaves el tamaño y la posición de todo el objeto.'),
   'Si empezás por un detalle, es fácil que el resto no entre en la hoja o quede desproporcionado. Los trazos livianos permiten corregir sin dejar marcas. Al afinar, un contorno más grueso en la sombra o en lo cercano ayuda a que el dibujo parezca tener volumen.',
   ['Primero el conjunto.', 'Los detalles van al final.']),
 T('Medir con la mirada', m('proporcion', modo='cuerpo'), m('proporcion_x'),
   ('Unidad de medida', 'Es una parte elegida del modelo que se usa para comparar cuántas veces entra en las demás partes.'),
   'Para hacerlo no se necesita ninguna regla escolar: alcanza con el propio lápiz. Se estira el brazo con el lápiz, se cierra un ojo y se marca con el pulgar el tamaño de una parte. Esa medida se compara con el resto. En una figura humana adulta suele usarse la cabeza, que entra cerca de ocho veces en la altura.',
   ['Se compara, no se adivina.', 'El brazo queda siempre estirado.'])],
 'recuerda': [
   R('Símbolo', 'Es un dibujo resumido que repetimos de memoria para representar una cosa.', 'el sol con rayos'),
   R('Encajar', 'Es ubicar con trazos suaves el espacio que va a ocupar el objeto.', 'una caja liviana'),
   R('Contorno', 'Es la línea que marca el borde de lo que se está dibujando.', 'el borde de una botella'),
   R('Detalle', 'Es una parte pequeña, como una textura o una marca, que se agrega al final.', 'las vetas de una madera')]},
'2': {'temas': [
 T('La fuente de luz', m('luz_sombra', parte='fuente'), m('luz_sombra_x'),
   ('Fuente de luz', 'Es el lugar desde donde llega la luz, que determina qué zonas quedan claras y cuáles quedan oscuras.'),
   'Puede ser el sol que entra por una ventana o una lámpara sobre la mesa. Antes de sombrear conviene ubicarla y mantener esa decisión en todo el dibujo. Si en un objeto la luz viene de la izquierda y en el de al lado de la derecha, la escena se vuelve confusa.',
   ['Se decide antes de sombrear.', 'Se mantiene en todo el dibujo.']),
 T('Las partes de la sombra', ESQ('Qué mirar en un objeto iluminado', ['Parte', 'Dónde está', 'Cómo se ve'], [['Luz', 'la zona que mira hacia la lámpara', 'es la más clara'], ['Sombra propia', 'en el objeto, del lado que no recibe luz', 'oscura'], ['Sombra proyectada', 'sobre la superficie de apoyo', 'sale hacia el lado contrario a la luz'], ['Luz reflejada', 'dentro de la zona oscura', 'un brillo suave que rebota']], 'Mirar cada parte por separado ayuda a dibujarla.'),
   CL('¿A qué parte corresponde cada descripción?', ['Luz', 'Sombra propia', 'Sombra proyectada'], [['El lado de la manzana que mira a la ventana', 0], ['La cara más clara de una caja', 0], ['El lado oscuro de la manzana', 1], ['La cara de la caja que no recibe luz', 1], ['La mancha oscura que deja la manzana en la mesa', 2], ['La forma oscura de la caja sobre el piso', 2]]),
   ('Sombra proyectada', 'Es la zona oscura que un objeto deja sobre otra superficie porque tapa parte de la luz que llega.'),
   'No es lo mismo que la sombra propia, que está sobre el mismo objeto. Dentro de esa zona oscura a veces aparece una claridad tenue: es luz que rebota en la mesa o en algo cercano y vuelve. Aunque parezca pequeña, ayuda mucho a que el volumen se vea creíble.',
   ['Propia: en el objeto.', 'Proyectada: sobre otra superficie.']),
 T('Valores y claroscuro', m('claroscuro_caja'),
   O('Ordená estas zonas de lápiz, de la más clara a la más oscura.', ['El papel sin tocar', 'Una pasada muy suave', 'Dos capas con algo más de presión', 'Muchas capas bien apretadas']),
   ('Claroscuro', 'Es el contraste entre zonas claras y oscuras que logra que una forma plana parezca tener volumen.'),
   'Los valores son los tonos que van del más claro al más oscuro. Con un solo lápiz se pueden lograr muchos, cambiando la presión o sumando capas. Conviene oscurecer de a poco, porque agregar gris es sencillo y recuperar un blanco ya cubierto cuesta mucho más.',
   ['Un degradé sugiere volumen.', 'Se oscurece en capas.'])],
 'recuerda': [
   R('Volumen', 'Es la sensación de que una forma tiene cuerpo y no es solamente plana.', 'un círculo que parece esfera'),
   R('Valor', 'Es cada tono, más claro o más oscuro, que aparece en un dibujo.', 'un gris intermedio'),
   R('Degradé', 'Es el paso gradual de un tono a otro, sin un corte brusco.', 'del gris claro al oscuro'),
   R('Luz reflejada', 'Es la claridad suave que rebota y se nota dentro de una sombra.', 'el borde claro bajo una esfera')]},
'3': {'temas': [
 T('Las proporciones del rostro', m('proporcion', modo='rostro'),
   EL([('Dibujás un rostro de frente. ¿A qué altura de la cabeza ubicás los ojos, aproximadamente?', ['A la mitad', 'Muy cerca de la punta de arriba', 'Junto al mentón'], 'Es una sorpresa frecuente.'), ('Según la guía vista, ¿cuánto espacio queda entre un ojo y el otro?', ['Más o menos otro ojo', 'Ninguno', 'Media cabeza'], 'Entre ambos entra uno.'), ('¿Para qué sirve la línea vertical del medio del óvalo?', ['Para ubicar las dos mitades', 'Para marcar el pelo', 'Para sombrear'], 'Ayuda con la simetría.')]),
   ('Proporción', 'Es la relación de tamaño que hay entre las partes de un objeto, o entre varios objetos distintos.'),
   'En un rostro de frente sirven algunas guías: los ojos quedan alrededor de la mitad de la altura de la cabeza y la nariz termina más abajo, entre ellos y el mentón. Se trata de referencias que sirven como punto de partida. Cada cara real tiene diferencias, y solo observando se pueden captar.',
   ['Se comparan tamaños.', 'Las guías no reemplazan mirar.']),
 T('Comparar y alinear', ESQ('Controles para revisar un dibujo', ['Control', 'Qué hacés', 'Qué descubrís'], [['Elegir unidad', 'tomás una parte, como el ancho de una taza', 'una medida de comparación'], ['Contar veces', 'ves cuántas veces entra en el alto', 'si quedó larga o corta'], ['Línea vertical', 'imaginás una recta de arriba abajo', 'qué cosas quedan una debajo de otra'], ['Línea horizontal', 'imaginás una recta de lado a lado', 'qué cosas quedan a la misma altura']], 'Conviene revisar antes de pasar a los detalles.'),
   U('Tenés delante una jarra y un frasco. Uní cada duda con la forma de resolverla.', [['¿La jarra me quedó petisa?', 'contar cuántos anchos entran en su alto'], ['¿Llegan a la misma altura?', 'imaginar una recta acostada'], ['¿El pico cae justo sobre la base?', 'imaginar una recta parada'], ['¿Con qué comparo los tamaños?', 'elegir una parte como medida']]),
   ('Alinear', 'Es comprobar con líneas imaginarias qué partes del modelo quedan a la misma altura o una encima de otra.'),
   'Medir los tamaños no alcanza si cada cosa queda en un lugar equivocado. Por eso, además de comparar cuántas veces entra la unidad, conviene sostener el lápiz derecho o acostado delante del modelo y mirar qué toca. Así se descubren errores cuando todavía son fáciles de corregir.',
   ['Se controla tamaño y posición.', 'Se corrige temprano.']),
 T('Perspectiva con un punto de fuga', m('perspectiva', modo='1'), m('perspectiva_x'),
   ('Perspectiva', 'Es una técnica para representar el espacio y la profundidad sobre una superficie que en realidad es plana.'),
   'Pensá en una fila de postes junto a un camino recto: cuanto más alejado está cada uno, más pequeño parece. Para dibujarlo se traza primero una raya acostada que representa hasta dónde llega tu mirada de frente, llamada horizonte. Sobre ella se elige un sitio y hacia él se dirigen los bordes del camino. Ese sitio es el punto de fuga.',
      ['Lo lejano se achica.', 'Las líneas buscan la fuga.'])],
 'recuerda': [
   R('Mitad', 'Es cada una de las dos partes iguales en que se puede dividir algo.', 'la altura de los ojos'),
   R('Horizonte', 'Es la línea que en un dibujo en perspectiva marca la altura de los ojos.', 'donde se ubica la fuga'),
   R('Punto de fuga', 'Es el lugar del horizonte donde parecen juntarse las líneas que se alejan.', 'el final de unas vías'),
   R('Profundidad', 'Es la sensación de que en una imagen hay cosas más cerca y más lejos.', 'una calle que se aleja')]},
'4': {'temas': [
 T('Qué es un boceto', REC('De una idea a su registro', '💡', [['Aparece', '👀', 'ves algo o se te ocurre una idea', 'una idea'], ['Trazar', '✏️', 'la dibujás rápido, sin buscar perfección', 'unas líneas'], ['Anotar', '📝', 'sumás palabras al margen sobre colores o dudas', 'un boceto con notas'], ['Revisar', '🔁', 'volvés a mirarlo para probar otra versión', 'un punto de partida']]),
   CL('¿Esto corresponde a un boceto o a un trabajo terminado?', ['Boceto', 'Trabajo terminado'], [['Tiene líneas de prueba que se superponen', 0], ['Lleva notas sobre los colores', 0], ['Se hizo en pocos minutos para no olvidar una pose', 0], ['Se limpió y corrigió cada zona para exponerlo', 1], ['Recibió los últimos retoques', 1], ['Está enmarcado como versión final', 1]]),
   ('Boceto', 'Es un apunte dibujado en poco tiempo, que se deja abierto porque busca atrapar una idea o probar una solución.'),
   'Lo importante no es que quede prolijo. Allí se puede tachar, repasar un borde varias veces o escribir al costado qué color imaginás. Antes de una obra definitiva suelen hacerse varios, para comparar distintas ubicaciones y quedarse con la que mejor funcione. Las pruebas fallidas también sirven, porque dejan ver el camino recorrido.',
      ['Es rápido.', 'Sirve para probar.']),
 T('El cuaderno de artista', CIC('Cuaderno', [['Practicar', '☕', 'dibujás objetos cotidianos'], ['Registrar', '📝', 'anotás ideas, colores y detalles'], ['Experimentar', '🖍️', 'probás materiales y técnicas'], ['Revisar', '📖', 'comparás páginas viejas con nuevas']]),
   U('Uní cada acción del cuaderno con un ejemplo.', [['Practicar', 'dibujar tu taza'], ['Registrar', 'anotar el color del cielo'], ['Experimentar', 'probar tinta con una rama'], ['Revisar', 'mirar la primera página']]),
   ('Cuaderno de artista', 'Es un cuaderno personal donde se practica, se guardan ideas, se prueban materiales y se sigue el propio progreso.'),
   'No es para mostrar páginas perfectas. Conviene ponerle fecha a cada una y agregar una nota corta sobre lo que se observó o lo que costó. Dibujar un rato cada día suele enseñar más que hacer una sola sesión larga cada tanto, porque la práctica se sostiene.',
   ['Fechar ayuda a comparar.', 'La constancia importa.']),
 T('Bocetar con tiempo limitado', m('bocetos'),
   EL([('Tenés 30 segundos para captar a un gato que se estira. ¿Qué ejercicio conviene?', ['Gesto', 'Boceto con valores', 'Un dibujo con todos los detalles'], 'Hay muy poco tiempo.'), ('¿En cuál ejercicio no se mira la hoja mientras se dibuja?', ['Contorno ciego', 'Gesto', 'Boceto con valores'], 'Los ojos siguen el modelo.'), ('Querés estudiar las luces y sombras de una fruta y tenés cinco minutos. ¿Cuál elegís?', ['Boceto con valores', 'Gesto de 30 segundos', 'Contorno ciego'], 'Necesitás grises.')]),
   ('Contorno ciego', 'Es un ejercicio en el que se dibuja el borde de un modelo siguiéndolo con la vista, sin mirar la hoja.'),
   'Ponerse un reloj obliga a elegir lo importante y a no quedarse atrapado en los detalles. El gesto busca la forma general en medio minuto; el contorno ciego entrena la atención durante un minuto, y el boceto con valores agrega luces y sombras en unos cinco minutos.',
   ['Cada ejercicio entrena algo.', 'El resultado puede ser imperfecto.'])],
 'recuerda': [
   R('Registrar', 'Es dejar anotado o dibujado algo para poder volver a mirarlo después.', 'una pose en el cuaderno'),
   R('Gesto', 'Es un dibujo muy veloz que busca la forma general y el movimiento del modelo.', 'treinta segundos'),
   R('Constancia', 'Es sostener una práctica en el tiempo, aunque cada vez sea breve.', 'un rato cada día'),
   R('Progreso', 'Es el avance que se nota al comparar lo que se hace hoy con lo de antes.', 'dos páginas con fecha')]},
}

A2 = {
'1': [
 ORD('[[etapas]] Ordená los pasos del dibujo de observación.', ['Encajar', 'Armar la estructura', 'Afinar el contorno', 'Sumar detalles'], 'De lo general a lo particular.'),
 UNI('[[memorama]] Uní cada palabra con su pista.', [('Encaje', 'trazos suaves'), ('Contorno', 'borde'), ('Detalle', 'al final'), ('Símbolo', 'de memoria')], 'Repasá la lección.'),
 ERR('Nahuel contó cómo dibujó su mochila. Tocá el paso equivocado.', ['La apoyé delante mío.', 'Empecé por la hebilla más chiquita, con toda precisión.', 'La miré muchas veces mientras dibujaba.', 'Comparé su ancho con su alto.'], 1, 'Primero va el conjunto.'),
 NUM('[[problema]] En un dibujo la cabeza mide 2 cm. Si la figura adulta mide 8 cabezas, ¿cuántos centímetros mide?', 16, '2 × 8 = 16.')],
'2': [
 CLA('[[esquema]] Completá el esquema: ¿la sombra está en el objeto o sobre otra superficie?', ['En el objeto', 'Sobre otra superficie'], [('El lado oscuro de una naranja', 'En el objeto'), ('La cara sin luz de un cubo', 'En el objeto'), ('La mancha oscura de la naranja en el mantel', 'Sobre otra superficie'), ('La silueta de una silla en el piso', 'Sobre otra superficie')], 'Propia o proyectada.'),
 TABLA('La lámpara está a la izquierda. Escribí IZQUIERDA o DERECHA.', ['Pregunta', 'Lado'], [['¿Dónde está la zona más iluminada?', ''], ['¿Hacia dónde cae la sombra proyectada?', '']], {'1|Lado': ['izquierda', 'IZQUIERDA'], '2|Lado': ['derecha', 'DERECHA']}, 'La sombra va hacia el lado contrario.'),
 ERR('Mica explicó cómo sombrea. Tocá la frase equivocada.', ['Primero ubico la luz.', 'Oscurezco en capas.', 'Cambio el lugar de la lámpara en cada objeto del mismo dibujo.', 'Dejo una zona clara donde pega la luz.'], 2, 'La fuente se mantiene.'),
 MC('Tu esfera dibujada parece un círculo plano. ¿Qué conviene hacer?', ['Agregar un degradé de claro a oscuro según la luz', 'Pintarla toda del mismo gris', 'Borrar la sombra'], 'Agregar un degradé de claro a oscuro según la luz', 'El claroscuro da volumen.', 'analizar')],
'3': [
 MC('[[fuga]] Seguí las líneas que se alejan. ¿En qué punto se juntan?', ['A', 'B', 'C', 'D'], 'B', 'Es el punto de fuga.'),
 NUM('[[problema]] Un florero es 3 veces más alto que ancho. Si lo dibujás con 5 cm de ancho, ¿cuántos centímetros de alto lleva?', 15, '5 × 3 = 15.'),
 UNI('[[causas]] Uní cada acción con lo que permite lograr.', [('Elegir una unidad', 'comparar tamaños'), ('Trazar una horizontal imaginaria', 'ver qué queda a la misma altura'), ('Achicar lo lejano', 'sugerir profundidad'), ('Marcar la mitad de la cabeza', 'ubicar los ojos')], 'Seguí cada efecto.'),
 TF('En un dibujo en perspectiva, dos personas de igual altura se dibujan iguales aunque una esté mucho más lejos.', 'Falso', 'La lejana se ve más chica.', 'error')],
'4': [
 CLA('[[balanza]] ¿Conviene ponerte un tiempo corto para bocetar? Pesá cada argumento.', ['A favor', 'En contra'], [('Obliga a captar lo esencial', 'A favor'), ('Permite hacer varios intentos', 'A favor'), ('No alcanza para trabajar texturas finas', 'En contra'), ('El resultado puede quedar muy incompleto', 'En contra')], 'Qué ayuda y qué limita.'),
 UNI('[[memorama]] Uní cada ejercicio con su tiempo o su regla.', [('Gesto', '30 segundos'), ('Contorno ciego', 'sin mirar la hoja'), ('Con valores', '5 minutos'), ('Cuaderno', 'páginas con fecha')], 'Repasá la lección.'),
 MS('[[chequeo]] «¡Dibujá perfecto en un día! Si tu boceto tiene un error, tiralo: no sirve para nada».', ['Promete un resultado perfecto en muy poco tiempo', 'Dice que un boceto con errores no sirve', 'Habla de dibujo', 'Usa signos de exclamación'], ['Promete un resultado perfecto en muy poco tiempo', 'Dice que un boceto con errores no sirve'], 'El progreso lleva práctica.', 'analizar'),
 KW('¿Para qué te serviría ponerle fecha a cada página de tu cuaderno?', 'Pensá en lo que podés hacer más adelante.', [['compar', 'ver', 'mirar', 'revis', 'saber', 'notar'], ['progres', 'avance', 'mejor', 'cambi', 'antes', 'aprend', 'evoluc', 'tiempo']], 2, 'Para comparar y ver el progreso.', 'analizar')],
'5': [
 ORD('[[etapas]] Vas a dibujar un jarrón con volumen. Ordená el trabajo.', ['Encajarlo con trazos suaves', 'Definir su contorno', 'Ubicar de dónde viene la luz y sombrear en capas', 'Agregar las marcas pequeñas'], 'Del conjunto al detalle.'),
 TABLA('Escribí MÁS CHICO o MÁS GRANDE.', ['En perspectiva', 'Cómo se dibuja'], [['Un árbol lejano frente a otro igual y cercano', '']], {'1|Cómo se dibuja': ['más chico', 'mas chico', 'MÁS CHICO', 'más pequeño']}, 'La distancia achica.'),
 MC('Dibujaste una mano de memoria y no se parece a la tuya. ¿Qué harías primero?', ['Mirarla y comparar largos y posiciones', 'Repetir el mismo símbolo', 'Agregarle uñas con detalle'], 'Mirarla y comparar largos y posiciones', 'Observar corrige el símbolo.', 'analizar'),
 KW('Elegí un objeto de tu casa. ¿Cómo empezarías a dibujarlo y cómo controlarías sus proporciones?', 'Contá un primer paso y una forma de medir.', [['encaj', 'suave', 'general', 'tamaño', 'conjunto', 'forma simple', 'observ', 'mirar', 'miro'], ['medi', 'mido', 'compar', 'unidad', 'lápiz', 'lapiz', 'veces', 'aline', 'línea', 'linea', 'proporc']], 2, 'Encajar y comparar medidas.', 'analizar')],
}

E2 = [
 [1, MC('Teo dibuja una silla mirándola y corrige sus patas según lo que ve. ¿Qué hace?', ['Un dibujo de observación', 'Un símbolo de memoria', 'Una copia sin mirar'], 'Un dibujo de observación', 'Parte del objeto real.', 'aplicar')],
 [1, ORD('Ordená cómo dibujarías una zapatilla.', ['Marcar su tamaño total', 'Ubicar las formas simples', 'Afinar el borde', 'Agregar los cordones y las costuras'], 'Del conjunto al detalle.')],
 [1, KW('¿Por qué conviene que los primeros trazos sean suaves?', 'Pensá en lo que puede pasar después.', [['borr', 'corre', 'corri', 'cambi', 'arregl', 'ajust'], ['error', 'equivoc', 'fácil', 'facil', 'marca', 'después', 'despues', 'sin', 'poder', 'puedo']], 2, 'Se pueden corregir sin que queden marcas.', 'analizar')],
 [2, MC('La luz entra por una ventana a la derecha de un vaso. ¿Hacia dónde cae su sombra proyectada?', ['Hacia la izquierda', 'Hacia la derecha', 'Hacia la ventana'], 'Hacia la izquierda', 'Es el lado opuesto.', 'aplicar')],
 [2, FB('El contraste de claros y oscuros que da sensación de volumen es el ___.', [['claroscuro']], 'Une dos palabras: claro y oscuro.')],
 [2, TF('La sombra propia es la que un objeto deja sobre la mesa.', 'Falso', 'Esa es la proyectada.', 'error')],
 [3, NUM('Una botella mide 4 veces el alto de su tapa. En tu dibujo la tapa mide 2 cm. ¿Cuántos centímetros mide la botella?', 8, '2 × 4 = 8.')],
 [3, MC('En el dibujo de una calle en perspectiva, ¿cómo se ven los postes más lejanos?', ['Más chicos', 'Más grandes', 'Iguales'], 'Más chicos', 'La distancia los achica.', 'aplicar')],
 [3, FB('El lugar del horizonte donde parecen juntarse las líneas que se alejan es el punto de ___.', [['fuga']], 'Las líneas llegan hasta allí.')],
 [4, MC('Querés captar en medio minuto cómo salta una persona. ¿Qué conviene hacer?', ['Un dibujo de gesto', 'Un dibujo con cada pliegue de la ropa', 'Esperar a tener una hora'], 'Un dibujo de gesto', 'Busca la forma general.', 'aplicar')],
 [4, MS('Elegí las DOS cosas que se pueden hacer en un cuaderno de artista.', ['Probar materiales', 'Anotar lo observado', 'Guardar solo obras perfectas', 'Arrancar toda página con errores'], ['Probar materiales', 'Anotar lo observado'], 'Es un espacio para practicar.')],
 [4, MC('¿Qué práctica suele ayudar más a progresar?', ['Dibujar un rato todos los días', 'Dibujar muchas horas una vez cada varios meses', 'Esperar la inspiración'], 'Dibujar un rato todos los días', 'La constancia sostiene el aprendizaje.', 'analizar')],
]

CARP2 = {
'1': [('Rita hace una flor igual a la de siempre sin mirar la que tiene en la mesa. ¿Está dibujando de memoria o por observación?', ['de memoria', 'memoria'], 'De memoria.', 'aplicar'),
      ('Vas a dibujar un termo. ¿Qué hacés primero: marcar su tamaño total o dibujar la marca de la etiqueta?', ['marcar su tamaño total', 'marcar el tamaño total', 'el tamaño total', 'tamaño total'], 'Marcar su tamaño total.', 'aplicar'),
      ('Una caja es tan ancha como alta. En el dibujo quedó el doble de alta que de ancha. ¿Hay que revisar la proporción o el color?', ['la proporcion', 'la proporción', 'proporcion', 'proporción'], 'La proporción.', 'analizar'),
      ('Gael aprieta muy fuerte el lápiz en el encaje y después no puede corregir. ¿Cómo debían ser esos trazos?', ['suaves', 'livianos', 'muy suaves'], 'Suaves.', 'error')],
'2': [('Una lámpara está a la izquierda de una pelota. ¿De qué lado queda la zona más iluminada de la pelota?', ['izquierdo', 'izquierda', 'del lado izquierdo', 'a la izquierda'], 'Del lado izquierdo.', 'aplicar'),
      ('La sombra de una taza se ve sobre el mantel. ¿Es sombra propia o proyectada?', ['proyectada', 'sombra proyectada', 'es proyectada'], 'Proyectada.', 'aplicar'),
      ('Dentro del lado oscuro de una esfera se ve una claridad tenue que rebota desde la mesa blanca. ¿Cómo se llama?', ['luz reflejada', 'la luz reflejada', 'reflejada'], 'Luz reflejada.', 'analizar'),
      ('Ian pasa la goma para que un gris quede más oscuro y cada vez le queda más claro. Con el mismo lápiz, ¿qué le conviene: sumar capas o seguir borrando?', ['sumar capas', 'capas'], 'Sumar capas.', 'error')],
'3': [('El ancho de una ventana entra 3 veces en el alto de una puerta. Si dibujás la ventana de 2 cm de ancho, ¿cuántos centímetros de alto tiene la puerta? Respondé solo el número.', ['6'], '6.', 'aplicar'),
      ('Querés controlar si dos objetos del modelo llegan a la misma altura. ¿Qué línea imaginaria usás: horizontal o vertical?', ['horizontal', 'una horizontal', 'la horizontal'], 'Horizontal.', 'aplicar'),
      ('En un dibujo, las vías del tren parecen juntarse en un lugar del horizonte. ¿Cómo se llama ese lugar?', ['punto de fuga', 'el punto de fuga'], 'Punto de fuga.', 'analizar'),
      ('Lu ubica los ojos de un rostro de frente casi en la punta de arriba. Según la guía, ¿a qué altura de la cabeza van?', ['a la mitad', 'mitad', 'en la mitad', 'la mitad'], 'A la mitad.', 'error')],
'4': [('Dibujás en 30 segundos la postura general de un perro que corre. ¿Hacés un gesto o un boceto con valores?', ['gesto', 'un gesto', 'dibujo de gesto'], 'Un gesto.', 'aplicar'),
      ('Seguís el borde de tu mano con los ojos mientras dibujás sin mirar la hoja. ¿Qué ejercicio es?', ['contorno ciego', 'el contorno ciego'], 'Contorno ciego.', 'aplicar'),
      ('Querés saber si mejoraste en dos meses. ¿Qué te ayuda más: páginas con fecha o páginas arrancadas?', ['paginas con fecha', 'páginas con fecha', 'con fecha', 'las paginas con fecha', 'las páginas con fecha'], 'Páginas con fecha.', 'analizar'),
      ('Noa tira un boceto porque tiene tachaduras. ¿Un boceto necesita ser perfecto para servir? Respondé con la palabra: obligatorio o innecesario.', ['innecesario', 'es innecesario'], 'Es innecesario.', 'error')],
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

TOD = {1: (L1, A1, E1, CARP1), 2: (L2, A2, E2, CARP2)}
for n in ([int(x) for x in sys.argv[1:]] or [1, 2]):
    print('=== MISIÓN', n)
    guardar(os.path.join(RAIZ, f'contenido/arte-1/mision-{n}/mision-{n}.json'), ajustes=aplicar(*TOD[n]))
