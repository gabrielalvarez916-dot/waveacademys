# -*- coding: utf-8 -*-
# Lengua y Literatura II (Avanzado, Año 2) · Misiones 5 y 6: lección interactiva (reemplaza al PDF), 4 actividades por nivel, 4 generales, examen y carpeta nueva.
# Escrito en sesión. La carpeta se reescribe (consignas para hacer en papel, sin referirse al PDF).
import sys, random
sys.path.insert(0, 'tools/interactiva'); from armar import *

AZ = random.Random(256)
def mez(l):
    l = list(l); o = l[:]
    for _ in range(20):
        AZ.shuffle(l)
        if l != o or len(l) < 2: break
    return l
def eleg(c, items): return m('elegir_x', consigna=c, items=[{'cons': a, 'ops': b, 'ayuda': h} for a, b, h in items])
def clas(c, cajas, items): return m('clasificar_x', consigna=c, items=[list(i) for i in items], cajas=cajas, cuantos=len(items))
def unir(c, *tandas): return m('unir_x', consigna=c, items=[{'pares': [list(p) for p in t]} for t in tandas])
def orden(c, *listas): return m('ordenar_x', consigna=c, items=[{'lista': l} for l in listas])
def reco(nombre, ficha, *est): return m('recorrido', items=[{'nombre': nombre, 'ficha': ficha, 'est': [list(e) for e in est]}])
def cuenta(*cuentas): return m('cuenta_renglones', items=[{'nombre': n, 'pasos': [{'c': c, 't': t} for c, t in p]} for n, p in cuentas])
def tabla(nombre, cols, filas, cierre): return m('esquema', items=[{'nombre': nombre, 'cols': cols, 'filas': filas, 'cierre': cierre}])

def Q(t, p, o, r, e, n='aplicar'): return {'t': t, 'p': p, 'o': o, 'r': r, 'e': e, 'n': n}
def MC(p, ops, ok, e, n='aplicar'): return Q('multiple_choice', p, mez(ops), {'correcta': ok}, e, n)
def TF(p, ok, e, n='analizar'): return Q('true_false', p, ['Verdadero', 'Falso'], {'correcta': ok}, e, n)
def NUM(p, v, e, n='aplicar'): return Q('numeric', p, {}, {'acepta': [v]}, e, n)
def SA(p, ac, e, n='aplicar'): return Q('short_answer', p, {}, {'acepta': ac}, e, n)
def FB(p, huecos, e, n='aplicar'): return Q('fill_blank', p, [], {'huecos': [h if isinstance(h, list) else [h] for h in huecos]}, e, n)
def UNI(p, pares, e, n='aplicar'): return Q('matching', p, {'izquierda': [a for a, _ in pares], 'derecha': mez([b for _, b in pares])}, {'pares': dict(pares)}, e, n)
def CLA(p, cats, items, e, n='analizar'): return Q('classify', p, {'elementos': mez([a for a, _ in items]), 'categorias': cats}, {'categorias': {a: cats[i] for a, i in items}}, e, n)
def ORD(p, lista, e, n='analizar'): return Q('ordering', p, mez(lista), {'orden': lista}, e, n)
def MS(p, ops, ok, e, n='aplicar'): return Q('multi_select', p, mez(ops), {'correctas': ok}, e, n)
def TAP(p, seg, i, e): return Q('tap_text', p, {'segmentos': seg, 'modo': 'lineas'}, {'tocar': [i]}, e, 'error')
# keywords con la clave documentada (grupos de sinónimos + mínimo), no texto suelto
def KW(p, grupos, e, minimo=2, n='analizar'): return Q('keywords', p, {'ayuda': 'Escribí una o dos frases.'}, {'grupos': grupos, 'minimo': minimo}, e, n)
# memorama: la pareja k de la izquierda es la k de la derecha (sin mezclar)
def MEM(p, pares, e, n='aplicar'): return Q('matching', '[[memorama]] ' + p, {'izquierda': [a for a, _ in pares], 'derecha': [b for _, b in pares]}, {'pares': dict(pares)}, e, n)
sys.path.insert(0, 'tools'); from juegos_actividad import crucigrama, sopa, escape
def CARPETA(cons, niv, sol, tipo):
    def f(N):
        N['carpeta'] = cons; N['carpeta_nivel'] = niv; N['carpeta_tipo'] = tipo; N.pop('respuestas_carpeta', None)
        N.setdefault('soluciones', {})['carpeta'] = sol
    return f

def ora(*items): return m('oracion', items=[{'partes': [list(x) for x in pt], 'cierre': c} for pt, c in items])
def anal(c, *items): return m('analizar_x', consigna=c, items=[dict(bloques=[list(b) for b in bl], **({'extra': ex} if ex else {})) for bl, ex in items])
def etiq(c, *textos): return m('etiquetar_x', consigna=c, items=[{'texto': t} for t in textos])
def compl(c, *textos): return m('completar_x', consigna=c, items=[{'texto': t} for t in textos])
def mx(c, *textos): return m('marcar_x', consigna=c, items=[{'texto': t} for t in textos])
def colores(*items): return m('clases', items=[{'nombre': n, 'texto': t} for n, t in items])
def marcar(rot, *items): return m('marcar', rotulo=rot, items=[{'nombre': n, 'texto': t, 'cierre': c} for n, t, c in items])
def revis(*items): return m('revision', items=[{'nombre': n, 'borrador': b, 'criterios': [list(x) for x in cr], 'final': f} for n, b, cr, f in items])
def transf(rot, *items): return m('transformar', rotulo=rot, items=[{'nombre': n, 'antes': a, 'inicio': i, 'pasos': [{'v': v, 'txt': t} for v, t in ps], 'cierre': c} for n, a, i, ps, c in items])

def TOK(p, fichas, sol, e, n='aplicar'): return Q('tokens', p, {'fichas': mez(fichas)}, {'soluciones': [sol]}, e, n)
def KWIA(p, ref, e, n='analizar', ayuda='Escribí dos o tres oraciones.'): return Q('keywords', p, {'ayuda': ayuda}, ref, e, n)  # escritura en actividades: la corrige la IA


# =====================================================================================================
# MISIÓN 5 · TEXTO EXPLICATIVO (las clases animadas ya existen y no se tocan)
# Ya visto antes: idea principal, subrayar, esquemas (Lengua I M5); causas y consecuencias básicas (primaria).
# Acá se profundiza: leer con propósito, contexto, reformulación, cadenas causales, analogía y sus límites.
# =====================================================================================================
L5 = {}
L5['1'] = {'temas': [
 T('Leer con una pregunta',
   marcar('Texto', ('Las mareas', 'Pregunta: ¿por qué sube y baja el mar? {{La Luna atrae el agua de los océanos con su fuerza de gravedad|Responde el porqué: es la causa.}}. Por eso, {{en las costas que quedan frente a ella el agua se acumula y sube|Explica el efecto.}}. Las playas tienen distintos colores de arena.', 'La última oración no responde la pregunta: se puede dejar de lado.'),
          ('Los volcanes', 'Pregunta: ¿qué hace que un volcán entre en erupción? {{Debajo de la superficie, la roca fundida acumula gases|Primera parte de la respuesta.}} y {{cuando la presión es muy alta, el magma sale por las grietas|La respuesta completa.}}. Hay volcanes en casi todos los continentes.', 'Leer con la pregunta en mente ayuda a separar lo que importa.')),
   eleg('Elegí qué pregunta responde cada texto.', [
     ('«Los murciélagos emiten sonidos agudos que rebotan en los objetos; al oír el eco, calculan dónde están las cosas aunque haya oscuridad».', ['¿Cómo se orientan los murciélagos en la oscuridad?', '¿Qué comen los murciélagos?', '¿Dónde viven los murciélagos?'], 'El texto explica un mecanismo: el cómo.'),
     ('«El pan se pone duro porque el agua del interior se evapora y el almidón se reorganiza en cristales rígidos».', ['¿Por qué el pan se pone duro?', '¿Cómo se hace el pan?', '¿Quién inventó el pan?'], 'Hay un «porque»: responde un porqué.'),
     ('«Las abejas se comunican con una danza: el ángulo y la duración del baile indican la dirección y la distancia de las flores».', ['¿Cómo se comunican las abejas?', '¿Por qué pican las abejas?', '¿Cuántas abejas hay en una colmena?'], 'Explica un modo de hacer algo.')]),
   ('Propósito de lectura', 'Leer con propósito es abordar un texto explicativo con una pregunta clara, para reconocer qué partes la responden y cuáles son información accesoria.'),
   'Los textos explicativos responden preguntas del tipo por qué, cómo o qué es. Si el lector sabe qué está buscando, distingue mejor el corazón de la explicación de los datos que la rodean. Cuando no hay una pregunta explícita, conviene formularla a partir del título: «Las mareas» se puede leer como «¿por qué sube y baja el mar?».',
   ['Formular la pregunta antes de leer.', 'Por qué, cómo, qué es: preguntas típicas.', 'Lo que no responde la pregunta es accesorio.']),
 T('El significado por el contexto',
   colores(('Ejemplo 1', 'Los animales {{nocturnos|palabra difícil}} {{duermen de día y salen a buscar comida cuando oscurece|pista del contexto}}.'),
           ('Ejemplo 2', 'El río tiene un {{caudal|palabra difícil}} enorme: {{transporta miles de litros de agua por segundo|pista del contexto}}.'),
           ('Ejemplo 3', 'Algunas plantas son {{caducas|palabra difícil}}: {{pierden todas sus hojas en otoño|pista del contexto}}, a diferencia de las perennes.')),
   compl('Elegí el significado de la palabra marcada según el contexto.', '«El glaciar retrocede: cada año ocupa menos terreno». Retroceder significa [[achicarse/crecer/moverse de lugar]].', '«El agua de mar es salobre: tiene sal, aunque menos que una salmuera». Salobre significa [[que contiene sal/muy dulce/congelada]].', '«Los animales herbívoros, como la vaca o el ciervo, se alimentan solo de plantas». Herbívoro significa [[que come plantas/que come carne/que vive en el agua]].'),
   ('Contexto', 'El contexto son las palabras y oraciones que rodean a un término desconocido y que muchas veces dan pistas suficientes para deducir su significado.'),
   'Los textos explicativos suelen ayudar al lector: definen con dos puntos, agregan un ejemplo, ponen un sinónimo o un contraste. Antes de ir al diccionario conviene buscar esas pistas, porque permiten seguir leyendo sin cortar la comprensión. Después, si la palabra es clave, se confirma su significado.',
   ['Pistas: dos puntos, ejemplo, sinónimo o contraste.', 'Deducir primero, confirmar después.', 'Las palabras clave sí conviene verificarlas.']),
 T('Reformular: decirlo de otra manera',
   transf('Texto', ('Fotosíntesis', 'Las plantas realizan la fotosíntesis.', 'Una oración con un término técnico.', [('Las plantas realizan la fotosíntesis, {{es decir}}, fabrican su alimento con luz, agua y aire.', 'Con «es decir» se explica el término con palabras más simples.'), ('Las plantas realizan la fotosíntesis, {{o sea}}, transforman la luz en alimento.', '«O sea» y «en otras palabras» también reformulan.')], 'La reformulación repite la idea de otra manera para que se entienda mejor.')),
   mx('Tocá la parte que reformula la idea anterior.', 'La Tierra rota sobre su eje, [[es decir, gira sobre sí misma|1]], y [[eso tarda un día|0]].', 'Los anfibios son [[animales de vida doble|0]]: [[en otras palabras, viven en el agua y en la tierra|1]].', 'El Sol es una estrella mediana, [[o sea, no es de las más grandes ni de las más chicas|1]], y [[está a 150 millones de kilómetros|0]].'),
   ('Reformulación', 'La reformulación es un recurso explicativo que vuelve a decir una idea con otras palabras, más simples o más claras, introducida por expresiones como «es decir», «o sea» o «en otras palabras».'),
   'Quien escribe un texto explicativo anticipa que un término puede resultar difícil y lo traduce enseguida. Para el lector, esas expresiones son señales valiosas: lo que viene después aclara lo anterior. También es una estrategia de estudio: reformular con palabras propias es la mejor manera de comprobar que se entendió.',
   ['Marcadores: es decir, o sea, en otras palabras.', 'Lo que sigue aclara lo anterior.', 'Reformular con palabras propias prueba que se entendió.'])],
 'recuerda': [
  R('Propósito de lectura', 'Leer con una pregunta clara permite reconocer qué partes del texto la responden y cuáles son accesorias.', '¿por qué sube y baja el mar?'),
  R('Preguntas típicas', 'Los textos explicativos suelen responder por qué ocurre algo, cómo funciona o qué es.', '¿cómo se orientan los murciélagos?'),
  R('Contexto', 'Las palabras que rodean a un término desconocido dan pistas para deducir su significado.', 'nocturnos: duermen de día y salen de noche'),
  R('Reformulación', 'Es volver a decir una idea con otras palabras más claras, con marcadores como «es decir».', 'fotosíntesis, es decir, fabricar alimento con luz'),
  R('Estudiar reformulando', 'Explicar una idea con palabras propias es la mejor prueba de haberla entendido.', 'o sea, la planta transforma la luz en alimento')]}

L5['2'] = {'temas': [
 T('Cadenas de causas',
   m('conectores', items=[{'relacion': 'consecuencia', 'a': 'Se talaron los árboles de la ladera', 'b': 'la lluvia arrastró la tierra', 'ok': ['por lo tanto', 'por eso'], 'mal': ['sin embargo', 'aunque'], 'porque_mal': 'Con «sin embargo» parece que las dos ideas se oponen, y en realidad una provoca la otra.'},
                          {'relacion': 'consecuencia', 'a': 'La lluvia arrastró la tierra', 'b': 'el río se llenó de barro', 'ok': ['en consecuencia', 'por eso'], 'mal': ['además', 'en cambio'], 'porque_mal': 'Con «además» solo se suma un dato y se pierde la relación causal.'}]),
   orden('Ordená la cadena causal, del primer eslabón al último.', ['Una sequía larga', 'Los pastos se secan', 'El ganado no tiene qué comer', 'Los productores venden animales a bajo precio'], ['Sube la temperatura del mar', 'Se derrite parte del hielo polar', 'Aumenta el nivel del mar', 'Las costas bajas se inundan']),
   ('Cadena causal', 'Una cadena causal es una serie de hechos en la que cada efecto se convierte, a su vez, en la causa del hecho siguiente.'),
   'Muchos textos explicativos no presentan una sola causa y un solo efecto, sino un proceso encadenado. Para entenderlo conviene reconstruir los eslabones en orden y preguntarse, en cada paso, qué provocó qué. Los conectores consecutivos, como «por lo tanto» o «en consecuencia», marcan el paso de un eslabón al siguiente.',
   ['Cada efecto es la causa del siguiente.', 'Se reconstruye eslabón por eslabón.', '«Por lo tanto», «en consecuencia»: pasos de la cadena.']),
 T('Varias causas, varios efectos',
   colores(('Inundación', 'La ciudad se inundó por {{las lluvias intensas|causa}}, {{los desagües tapados|causa}} y {{la construcción sobre zonas bajas|causa}}. Como resultado, {{cerraron las escuelas|efecto}} y {{se cortó la luz en varios barrios|efecto}}.'),
           ('Incendio forestal', 'El incendio se extendió por {{la sequía|causa}} y {{el viento fuerte|causa}}; {{se perdieron miles de hectáreas|efecto}} y {{muchas especies quedaron sin hogar|efecto}}.')),
   clas('¿Es una causa o un efecto del fenómeno?', ['Causa', 'Efecto'], [['Fenómeno: la obesidad infantil · comer muchos ultraprocesados', 0], ['Fenómeno: la obesidad infantil · más problemas de salud en la adultez', 1], ['Fenómeno: la contaminación del río · desagües industriales sin tratar', 0], ['Fenómeno: la contaminación del río · mueren los peces', 1], ['Fenómeno: el tránsito lento · demasiados autos particulares', 0], ['Fenómeno: el tránsito lento · más tiempo de viaje', 1]]),
   ('Causalidad múltiple', 'Muchos fenómenos tienen varias causas que actúan juntas y producen varios efectos a la vez, y un buen texto explicativo las presenta de manera organizada.'),
   'Pensar en una única causa suele simplificar demasiado: una inundación no se explica solo por la lluvia, sino también por cómo está construida la ciudad. Al leer, conviene listar las causas y los efectos por separado, como en un esquema, y fijarse si el texto les da a todos el mismo peso o destaca alguno como el principal.',
   ['Un fenómeno puede tener varias causas.', 'Y puede producir varios efectos.', 'Conviene separarlos en un esquema.']),
 T('Después no siempre es por causa de',
   m('balanza_argumentos', items=[['¿Comer chocolate antes de la prueba hizo que me fuera bien?', [['Comí chocolate y después saqué buena nota', 'favor', 1], ['Me siento con más energía cuando como algo dulce', 'favor', 1], ['Estudié toda la semana para esa prueba', 'contra', 2], ['Otras veces comí chocolate y me fue mal', 'contra', 2]]]]),
   m('balanza_argumentos_x', items=[['¿Usar la camiseta de la suerte hizo ganar al equipo?', [['El equipo ganó el día que la usé', 'favor', 1], ['Me siento más seguro cuando la llevo', 'favor', 1], ['El equipo entrenó mucho toda la semana', 'contra', 2], ['También perdimos algunos partidos con la camiseta puesta', 'contra', 2]]]]),
   ('Causa y sucesión', 'Que un hecho ocurra después de otro no prueba que lo haya causado: para afirmar una relación de causa hace falta una explicación de cómo uno produce el otro.'),
   'Confundir sucesión con causa es un error frecuente en las explicaciones y en las conversaciones de todos los días. Un buen texto explicativo no se conforma con «primero pasó esto y después aquello»: muestra el mecanismo que une los hechos y descarta otras posibles causas. Al leer, conviene preguntarse si se explica el porqué o solo el orden.',
   ['Después no significa por causa de.', 'Hace falta explicar el mecanismo.', 'Revisar si hay otras causas posibles.'])],
 'recuerda': [
  R('Cadena causal', 'Es una serie de hechos en la que cada efecto se vuelve la causa del hecho siguiente.', 'sequía → pastos secos → ganado sin comida'),
  R('Conectores consecutivos', 'Expresiones como «por lo tanto» y «en consecuencia» marcan el paso de un eslabón al siguiente.', 'se talaron los árboles; por lo tanto, la lluvia arrastró la tierra'),
  R('Causalidad múltiple', 'Muchos fenómenos tienen varias causas que actúan juntas y producen varios efectos.', 'lluvia, desagües tapados y zonas bajas → inundación'),
  R('Sucesión no es causa', 'Que un hecho ocurra después de otro no demuestra que uno haya provocado al otro.', 'comí chocolate y después me fue bien'),
  R('Mecanismo', 'Una explicación causal sólida muestra cómo un hecho produce el otro y descarta otras causas.', 'estudiar toda la semana explica la buena nota')]}

L5['3'] = {'temas': [
 T('El ejemplo',
   colores(('Ejemplo 1', '{{Algunos animales cambian de color para esconderse|idea general}}. {{El camaleón, por ejemplo, toma el tono de las ramas donde está|caso concreto}}.'),
           ('Ejemplo 2', '{{Los materiales conductores dejan pasar la electricidad|idea general}}, {{como el cobre de los cables o el aluminio|caso concreto}}.')),
   unir('Uní cada idea general con un ejemplo que la ilustra.', [('Hay plantas que se defienden con espinas', 'el cactus y la rosa'), ('Algunos metales se oxidan con la humedad', 'el hierro de una reja vieja'), ('Ciertos animales migran con las estaciones', 'las golondrinas que vuelven en primavera'), ('Hay energías renovables', 'la solar y la eólica')]),
   ('Ejemplo', 'El ejemplo es un recurso explicativo que presenta un caso concreto y conocido para ilustrar una idea general o abstracta.'),
   'La idea general dice qué ocurre en muchos casos; el ejemplo muestra uno de esos casos para que el lector pueda imaginarlo. Suele introducirse con expresiones como «por ejemplo», «como» o «tal es el caso de». Un buen ejemplo es claro, conocido para el lector y realmente representativo de la idea que acompaña.',
   ['Idea general + caso concreto.', 'Marcadores: por ejemplo, como, tal es el caso de.', 'Tiene que ser representativo y conocido.']),
 T('La analogía',
   m('recursos', items=[{'recurso': 'Analogía', 'frase': 'El corazón funciona como una bomba que impulsa el agua por las cañerías de una casa.', 'a': 'el corazón y los vasos sanguíneos', 'b': 'una bomba de agua y las cañerías', 'rasgo': 'los dos impulsan un líquido por un circuito de tubos', 'literal': 'El corazón se contrae y envía la sangre por las arterias y las venas.', 'porque': 'Se explica algo desconocido comparándolo con algo cotidiano que funciona de manera parecida.'},
                        {'recurso': 'Analogía', 'frase': 'Una célula es como una fábrica: el núcleo es la oficina que da las órdenes.', 'a': 'la célula y su núcleo', 'b': 'una fábrica y su oficina de dirección', 'rasgo': 'una parte central organiza el trabajo de todas las demás', 'literal': 'El núcleo contiene la información que controla las funciones de la célula.', 'porque': 'La imagen de la fábrica ayuda a entender la organización de la célula.'}]),
   eleg('Elegí la analogía que mejor explica cada idea.', [
     ('Cómo funciona la memoria de una computadora', ['Como un escritorio donde se dejan a mano los papeles que se están usando', 'Como un perro que mueve la cola', 'Como una nube en el cielo'], 'Hay que buscar un funcionamiento parecido.'),
     ('Cómo protege la piel al cuerpo', ['Como una muralla que rodea una ciudad', 'Como una canción que se repite', 'Como un río que corre'], 'Las dos protegen lo que está adentro.'),
     ('Cómo circula la información en internet', ['Como cartas que viajan por distintos caminos hasta llegar a destino', 'Como una planta que crece', 'Como una piedra quieta'], 'Ambas viajan de un punto a otro.')]),
   ('Analogía', 'La analogía es un recurso explicativo que compara un fenómeno desconocido con algo cotidiano que funciona de manera parecida, para que el lector lo comprenda.'),
   'A diferencia del ejemplo, que muestra un caso del mismo fenómeno, la analogía trae algo de otro ámbito: el corazón no es una bomba, pero se le parece en lo que hace. Por eso toda analogía tiene un límite: si se la estira demasiado, aparecen diferencias que pueden confundir. Hay que saber en qué se parecen y en qué no.',
   ['Compara con algo de otro ámbito.', 'Se apoya en un funcionamiento parecido.', 'Tiene límites: no se parecen en todo.']),
 T('¿Ejemplo o analogía?',
   tabla('Dos recursos distintos', ['', 'Ejemplo', 'Analogía'], [['Qué presenta', 'un caso del mismo fenómeno', 'algo de otro ámbito que se parece'], ['Marcadores', 'por ejemplo, como, tal es el caso', 'es como, funciona igual que'], ['Muestra', 'el camaleón cambia de color', 'el corazón es como una bomba'], ['Riesgo', 'elegir un caso raro', 'estirar la comparación de más']], 'El ejemplo pertenece a la idea; la analogía viene de afuera.'),
   clas('¿Qué recurso usa cada fragmento?', ['Ejemplo', 'Analogía'], [['Hay aves que no vuelan, como el ñandú y el pingüino.', 0], ['El sistema nervioso funciona como una red de cables que lleva mensajes.', 1], ['Algunos minerales son muy duros, por ejemplo el diamante.', 0], ['Los anticuerpos actúan como guardias que reconocen a los intrusos.', 1], ['Existen frutas cítricas, tal es el caso de la naranja y el limón.', 0], ['El ADN es como un libro de instrucciones del cuerpo.', 1]]),
   ('Elegir el recurso', 'El ejemplo sirve para mostrar un caso concreto de una idea, y la analogía sirve para explicar el funcionamiento de algo complejo a partir de algo conocido.'),
   'Cuando la idea es una categoría, como «aves que no vuelan», conviene un ejemplo. Cuando lo difícil es entender cómo funciona algo invisible o abstracto, como el sistema inmune, ayuda una analogía. Muchas explicaciones combinan los dos: primero aclaran con una analogía y después muestran un caso real.',
   ['Categoría → ejemplo.', 'Funcionamiento abstracto → analogía.', 'Se pueden combinar en la misma explicación.'])],
 'recuerda': [
  R('Ejemplo', 'Es un caso concreto y conocido del mismo fenómeno que ilustra una idea general.', 'el camaleón cambia de color para esconderse'),
  R('Marcadores del ejemplo', 'Expresiones como «por ejemplo», «como» o «tal es el caso de» introducen los casos concretos.', 'materiales conductores, como el cobre'),
  R('Analogía', 'Compara algo desconocido con algo de otro ámbito que funciona de manera parecida.', 'el corazón es como una bomba de agua'),
  R('Límites de la analogía', 'Toda analogía se parece solo en algunos aspectos, y si se la estira de más confunde al lector.', 'el corazón impulsa, pero no es una máquina'),
  R('Elegir el recurso', 'Para una categoría conviene un ejemplo y para un funcionamiento abstracto, una analogía.', 'sistema inmune: guardias que reconocen intrusos')]}

L5['4'] = {'temas': [
 T('Planificar la explicación',
   m('formato', items=[{'tipo': 'una explicación', 'partes': [['Pregunta', '¿Por qué el pan se pone duro?', '', 'Toda explicación responde una pregunta clara.'], ['Destinatario', 'Chicos de primaria que no saben química.', '', 'Según quién lee, se elige el vocabulario.'], ['Introducción', 'Presenta el fenómeno y la pregunta.', '', 'Ubica al lector.'], ['Desarrollo', 'Causa, reformulación, ejemplo o analogía.', '', 'Acá van los recursos explicativos.'], ['Cierre', 'Resume la respuesta en una o dos oraciones.', '', 'Retoma la pregunta y la responde.']]}]),
   orden('Ordená los pasos para planificar una explicación.', ['Formular la pregunta que se va a responder', 'Pensar quién la va a leer', 'Reunir la información necesaria', 'Elegir los recursos: causas, ejemplos, analogías', 'Organizar introducción, desarrollo y cierre'], ['Elegir el fenómeno a explicar', 'Convertirlo en una pregunta', 'Buscar datos en fuentes confiables', 'Decidir qué recurso aclara mejor cada parte', 'Escribir el borrador']),
   ('Plan de la explicación', 'Planificar una explicación es decidir antes de escribir qué pregunta se va a responder, para quién, con qué información y con qué recursos explicativos.'),
   'La pregunta funciona como brújula: todo lo que no ayuda a responderla queda afuera. El destinatario define el vocabulario y la cantidad de reformulaciones o analogías necesarias: no se explica igual a un chico de primaria que a un especialista. Con el plan listo, la estructura de introducción, desarrollo y cierre se completa casi sola.',
   ['La pregunta guía todo el texto.', 'El destinatario define el vocabulario.', 'El plan ordena introducción, desarrollo y cierre.']),
 T('Combinar recursos en el desarrollo',
   m('conectores', items=[{'relacion': 'reformulación', 'a': 'El agua del pan se evapora', 'b': 'la miga pierde humedad y se endurece', 'ok': ['es decir', 'o sea'], 'mal': ['sin embargo', 'en cambio'], 'porque_mal': 'Con «sin embargo» se anuncia una oposición, y la segunda idea solo aclara la primera.'},
                          {'relacion': 'ejemplificación', 'a': 'Algunos alimentos se ponen duros al perder agua', 'b': 'el pan francés al día siguiente', 'ok': ['por ejemplo', 'como'], 'mal': ['por lo tanto', 'aunque'], 'porque_mal': '«Por lo tanto» anuncia una consecuencia, no un caso concreto.'}]),
   m('relacion_x', consigna='Elegí qué recurso explicativo une las ideas y el conector que lo marca.', relaciones=['causa', 'reformulación', 'ejemplificación', 'consecuencia'], items=[
     {'a': 'Los osos hibernan', 'b': 'pasan el invierno en un sueño profundo', 'relacion': 'reformulación', 'ok': ['es decir'], 'mal': ['por ejemplo', 'porque']},
     {'a': 'Hay mamíferos que viven en el agua', 'b': 'la ballena y el delfín', 'relacion': 'ejemplificación', 'ok': ['por ejemplo'], 'mal': ['es decir', 'por lo tanto']},
     {'a': 'El hielo flota', 'b': 'es menos denso que el agua líquida', 'relacion': 'causa', 'ok': ['porque'], 'mal': ['por ejemplo', 'o sea']},
     {'a': 'El suelo quedó sin plantas', 'b': 'la lluvia lo erosionó', 'relacion': 'consecuencia', 'ok': ['por eso'], 'mal': ['es decir', 'como']}]),
   ('Recursos en el desarrollo', 'El desarrollo de una explicación combina causas, reformulaciones, ejemplos y analogías, unidos por conectores que le muestran al lector qué tipo de relación hay entre las ideas.'),
   'Cada conector anuncia lo que viene: «porque» introduce una causa, «es decir» una aclaración, «por ejemplo» un caso y «por eso» una consecuencia. Un desarrollo bien armado alterna estos recursos según lo que el lector necesita en cada momento, sin repetir siempre el mismo. Así la explicación avanza y, a la vez, se entiende.',
   ['«Porque»: causa. «Por eso»: consecuencia.', '«Es decir»: reformulación. «Por ejemplo»: caso.', 'Alternar recursos según lo que necesita el lector.']),
 T('Revisar el registro y la precisión',
   revis(('Borrador de Tomás', 'Yo creo que el pan se pone re duro porque se le va el agua y queda horrible. Pasa siempre, es una cosa así medio química.',
      [('¿Está en tercera persona, sin «yo creo»?', False, 'La explicación presenta información, no opiniones personales.'), ('¿El vocabulario es preciso?', False, '«Una cosa así medio química» no explica nada.'), ('¿Hay una causa clara?', True, 'Sí: el pan pierde agua.'), ('¿Evita valoraciones como «horrible»?', False, 'En una explicación no van juicios personales.')],
      'El pan se endurece porque el agua de la miga se evapora y el almidón se reorganiza en estructuras rígidas.')),
   m('transformar_x', consigna='Reescribí cada oración en registro explicativo: tercera persona, sin opiniones y con palabras precisas.', items=[
     {'cons': 'Sacá la opinión y la palabra vaga.', 'texto': 'Yo creo que las hojas se caen en otoño porque sí, es algo re normal.', 'pide': ['porque'], 'prohibe': ['yo creo', 're normal', 'porque sí'], 'modelo': 'Las hojas caen en otoño porque el árbol deja de enviarles agua y nutrientes para protegerse del frío.', 'ayuda': 'Explicá la causa real, sin «yo creo».', 'bien': '¡Bien! Quedó objetiva y precisa.'},
     {'cons': 'Reemplazá la valoración por información.', 'texto': 'Los volcanes son súper peligrosos y dan miedo.', 'pide': ['lava|gases|ceniza|magma'], 'prohibe': ['súper', 'dan miedo'], 'modelo': 'Los volcanes pueden expulsar lava, ceniza y gases que dañan a las poblaciones cercanas.', 'ayuda': 'Decí qué hace peligrosos a los volcanes.', 'bien': '¡Bien!'}]),
   ('Registro explicativo', 'El registro explicativo es objetivo y preciso: se escribe en tercera persona, sin opiniones ni valoraciones, y con palabras que nombran exactamente los fenómenos.'),
   'Al revisar una explicación conviene leerla buscando marcas de opinión, como «yo creo» o «es horrible», y palabras vagas, como «cosa» o «algo así». Cada una se reemplaza por información verificable. También se comprueba que la pregunta inicial quede respondida en el cierre. El objetivo es que el lector entienda, no que conozca lo que opina el autor.',
   ['Tercera persona, sin «yo creo».', 'Sin valoraciones: informar, no opinar.', 'Palabras precisas en lugar de «cosa» o «algo».'])],
 'recuerda': [
  R('Planificar', 'Antes de escribir se decide qué pregunta se responde, para quién y con qué recursos explicativos.', '¿por qué el pan se pone duro?'),
  R('Destinatario', 'Según quién lea la explicación, se eligen el vocabulario y la cantidad de aclaraciones.', 'chicos de primaria: más reformulaciones'),
  R('Conectores de recursos', 'Cada conector anuncia un recurso: causa, reformulación, ejemplo o consecuencia.', 'porque · es decir · por ejemplo · por eso'),
  R('Registro explicativo', 'Es objetivo y preciso, en tercera persona y sin opiniones ni valoraciones personales.', 'el pan se endurece porque pierde agua'),
  R('Revisar', 'Se buscan marcas de opinión y palabras vagas, y se comprueba que el cierre responda la pregunta.', '«una cosa así medio química» → «el almidón se reorganiza»')]}

ACT5 = {
'1': [
 MEM('Uní cada título con la pregunta que el texto probablemente responde.', [('Las mareas', '¿por qué sube y baja el mar?'), ('Cómo vuelan los aviones', '¿qué hace que un avión se sostenga en el aire?'), ('El ciclo del agua', '¿cómo circula el agua en la naturaleza?'), ('Qué es un eclipse', '¿qué pasa cuando la Luna tapa al Sol?')], 'Convertir el título en pregunta ayuda a leer con propósito.', 'aplicar'),
 TAP('[[error]] Lola buscó el significado de «árido» por el contexto en «El desierto es árido: casi no llueve y nada crece». Tocá la línea que tiene el error.', ['Leo la oración completa', 'Busco la pista: «casi no llueve y nada crece»', 'Entonces «árido» significa «lleno de agua»', 'Lo confirmo en el diccionario'], 2, 'La pista dice que casi no llueve: «árido» significa seco, sin humedad.'),
 FB('[[secuencia]] Completá la reformulación: «Los planetas giran alrededor del Sol, ___ ___, describen órbitas a su alrededor».', ['es', 'decir'], '«Es decir» introduce una reformulación: repite la idea con otras palabras.'),
 MC('¿Qué oración del texto «Los murciélagos» NO responde la pregunta «¿cómo se orientan en la oscuridad?»?', ['Hay murciélagos de más de mil especies distintas', 'Emiten sonidos agudos que rebotan en los objetos', 'Oyen el eco y calculan la distancia', 'Así esquivan las paredes sin ver'], 'Hay murciélagos de más de mil especies distintas', 'El dato sobre las especies es accesorio: no explica cómo se orientan.', 'analizar')],
'2': [
 ORD('[[etapas]] Ordená la cadena causal.', ['Se tapan los desagües con basura', 'El agua de lluvia no escurre', 'Las calles se inundan', 'Se suspenden las clases'], 'Cada efecto se vuelve la causa del siguiente.', 'aplicar'),
 CLA('[[esquema]] Ubicá cada hecho del fenómeno «la contaminación del aire en las ciudades».', ['Causa', 'Efecto'], [('El humo de los autos', 0), ('Más enfermedades respiratorias', 1), ('Las chimeneas de las fábricas', 0), ('El esmog que tapa el cielo', 1), ('La quema de basura', 0), ('Edificios ennegrecidos', 1)], 'Las causas producen el fenómeno; los efectos resultan de él.'),
 MC('[[comparar]] ¿Qué explicación muestra una relación causal y no solo un orden?', ['Ana: | «El hielo se derritió | porque la temperatura subió | por encima de cero grados.»', 'Beto: | «Primero salió el sol | y después el hielo | se derritió.»', 'Caro: | «Era verano, | el hielo estaba en la mesa | y desapareció.»'], 'Ana: | «El hielo se derritió | porque la temperatura subió | por encima de cero grados.»', 'Ana explica el mecanismo; Beto y Caro solo cuentan qué pasó antes y después.', 'analizar'),
 TF('Si un hecho ocurre después de otro, el primero es siempre su causa.', 'Falso', 'Sucesión no es causa: hace falta mostrar cómo uno produce el otro.', 'error')],
'3': [
 UNI('[[causas]] Uní cada idea difícil con la analogía que la aclara.', [('El corazón impulsa la sangre', 'una bomba de agua en una casa'), ('El núcleo dirige la célula', 'la oficina de una fábrica'), ('Los anticuerpos atacan virus', 'guardias que reconocen intrusos'), ('La memoria de la computadora', 'un escritorio con papeles a mano')], 'La analogía explica lo desconocido con algo cotidiano que funciona igual.', 'aplicar'),
 CLA('Ubicá cada fragmento según el recurso que usa.', ['Ejemplo', 'Analogía'], [('Hay mamíferos que vuelan, como el murciélago.', 0), ('El cerebro funciona como una central de comunicaciones.', 1), ('Algunos árboles pierden las hojas, por ejemplo el plátano.', 0), ('La atmósfera es como una manta que abriga al planeta.', 1)], 'El ejemplo es un caso del mismo fenómeno; la analogía viene de otro ámbito.', 'analizar'),
 TAP('[[error]] Un compañero estiró una analogía de más. Tocá la línea que se pasa del límite.', ['El corazón es como una bomba de agua', 'Las dos impulsan un líquido por tubos', 'Por eso el corazón se enchufa a la electricidad'], 2, 'La analogía vale para el funcionamiento, no para todo: el corazón no se enchufa.'),
 MC('Para explicar «qué son los anfibios», ¿qué recurso conviene más?', ['Un ejemplo: la rana y el sapo', 'Una analogía: son como un auto', 'Una opinión: son lindos', 'Un dato sin relación: hay muchas especies de aves'], 'Un ejemplo: la rana y el sapo', '«Anfibios» es una categoría: se aclara mejor con casos concretos.', 'analizar')],
'4': [
 ORD('[[etapas]] Ordená los pasos para escribir una explicación.', ['Formular la pregunta', 'Pensar en el destinatario', 'Reunir información', 'Elegir los recursos explicativos', 'Escribir y revisar'], 'Primero se planifica; después se escribe y se revisa.', 'aplicar'),
 MC('[[comparar]] ¿Qué versión tiene registro explicativo?', ['A: | «El agua hierve a cien grados | porque a esa temperatura | sus moléculas se separan.»', 'B: | «Yo creo que el agua hierve | cuando está re caliente | y es genial.»', 'C: | «El agua hierve, | qué sé yo, | es una cosa así.»'], 'A: | «El agua hierve a cien grados | porque a esa temperatura | sus moléculas se separan.»', 'A es objetiva y precisa; B opina y C usa palabras vagas.', 'error'),
 FB('[[secuencia]] Completá con el conector que corresponde: «El hielo flota ___ es menos denso que el agua líquida → hay animales que viven bajo el hielo, ___ algunos peces del Ártico».', ['porque', ['por ejemplo', 'como']], '«Porque» introduce la causa; «por ejemplo» introduce un caso concreto.'),
 KWIA('Escribí una explicación breve (cinco o seis oraciones) que responda: ¿por qué en invierno hace más frío? Usá al menos una causa, una reformulación con «es decir» y un ejemplo o una analogía, en registro objetivo.', 'Ejemplo: «En invierno hace más frío porque los rayos del Sol llegan más inclinados, es decir, calientan menos cada metro de suelo. Además, los días son más cortos y hay menos horas de sol. Pasa como con una linterna: si apunta derecho, ilumina fuerte; si apunta inclinada, la luz se reparte y calienta menos.» Debe tener una causa, una reformulación y un ejemplo o analogía, sin opiniones.', 'Respuesta posible: causa (rayos inclinados), reformulación y analogía de la linterna.', 'aplicar', ayuda='Escribí cinco o seis oraciones, en tercera persona.')],
'5': [
 escape(MC('Relámpago. ¿Qué expresión introduce una reformulación?', ['es decir', 'por lo tanto', 'sin embargo'], 'es decir', '«Es decir» anuncia que la idea se va a repetir con otras palabras.')),
 crucigrama([('ANALOGIA', 'Compara lo desconocido con algo cotidiano'), ('EJEMPLO', 'Caso concreto que ilustra una idea'), ('CONTEXTO', 'Palabras que rodean a un término difícil'), ('CAUSA', 'Lo que provoca un hecho'), ('REGISTRO', 'Forma de escribir: objetiva o personal')], 'Completá el crucigrama del texto explicativo.', 'Son las palabras clave de la misión.', 'recordar'),
 MEM('Relámpago. Uní cada conector con lo que anuncia.', [('porque', 'una causa'), ('por eso', 'una consecuencia'), ('es decir', 'una reformulación'), ('por ejemplo', 'un caso concreto')], 'Cada conector le avisa al lector qué tipo de idea viene.', 'aplicar'),
 TF('Relámpago. En una explicación conviene escribir «yo creo que…».', 'Falso', 'El registro explicativo es objetivo: informa, no opina.', 'error')]}

EX5 = [
 [1, MC('¿Qué pregunta responde un texto titulado «Cómo se forman las nubes»?', ['¿Qué proceso hace que aparezcan las nubes?', '¿Cuántas nubes hay en el cielo?', '¿Qué color tienen las nubes?', '¿Quién descubrió las nubes?'], '¿Qué proceso hace que aparezcan las nubes?', 'El título anuncia un «cómo»: un proceso.', 'aplicar')],
 [1, SA('En «Las especies endémicas, es decir, las que solo viven en un lugar, están en peligro», ¿qué significa «endémicas»? Escribila con tus palabras en pocas palabras.', ['que solo viven en un lugar', 'solo viven en un lugar', 'que viven en un solo lugar', 'de un solo lugar'], 'La reformulación con «es decir» da el significado: que solo viven en un lugar.', 'aplicar')],
 [1, KW('Explicá para qué sirve formular una pregunta antes de leer un texto explicativo.', [['pregunta*', 'propósito', 'busc*'], ['importa*', 'separ*', 'distingu*', 'accesori*', 'respond*']], 'Sirve para leer con propósito: permite reconocer qué partes del texto responden la pregunta y separar la información accesoria.', 2, 'analizar')],
 [2, ORD('Ordená la cadena causal.', ['Se deforestan los montes', 'El suelo queda sin raíces', 'La lluvia arrastra la tierra', 'Los ríos se llenan de barro'], 'Cada efecto provoca el siguiente.', 'aplicar')],
 [2, MS('Marcá las causas del fenómeno «el tránsito lento en la ciudad».', ['Demasiados autos particulares', 'Obras en las avenidas', 'Pocas líneas de transporte público', 'Más tiempo de viaje', 'Más estrés de los conductores'], ['Demasiados autos particulares', 'Obras en las avenidas', 'Pocas líneas de transporte público'], 'Más tiempo de viaje y más estrés son efectos, no causas.', 'analizar')],
 [2, TAP('Tocá la explicación que confunde sucesión con causa.', ['El puente se cayó porque las lluvias debilitaron sus bases.', 'Ayer comí pescado y hoy llovió, así que el pescado trae lluvia.', 'La planta se secó porque no la regamos en un mes.'], 1, 'Que algo pase después no prueba que lo haya causado.')],
 [3, CLA('Ubicá cada fragmento según el recurso que usa.', ['Ejemplo', 'Analogía'], [('Hay frutas con carozo, como el durazno.', 0), ('Los pulmones funcionan como dos fuelles.', 1), ('Existen mamíferos marinos, por ejemplo la orca.', 0), ('El sistema circulatorio es como una red de rutas.', 1)], 'Ejemplo: caso del mismo fenómeno. Analogía: algo de otro ámbito que se parece.', 'aplicar')],
 [3, MC('¿Cuál es el límite de la analogía «el corazón es como una bomba de agua»?', ['El corazón es un órgano vivo y no una máquina', 'Los dos impulsan un líquido', 'Los dos tienen tubos conectados', 'Los dos funcionan sin parar'], 'El corazón es un órgano vivo y no una máquina', 'Las otras opciones son justamente los parecidos; el límite es la diferencia.', 'analizar')],
 [3, TF('El ejemplo y la analogía son el mismo recurso.', 'Falso', 'El ejemplo muestra un caso del mismo fenómeno; la analogía compara con algo de otro ámbito.', 'error')],
 [4, FB('Completá los conectores: «La Luna brilla ___ refleja la luz del Sol; ___ ___, no tiene luz propia».', ['porque', 'es', 'decir'], '«Porque» introduce la causa y «es decir» reformula la idea.')],
 [4, MC('¿Qué oración tiene registro explicativo?', ['Las abejas polinizan las flores al transportar polen de una a otra', 'Las abejas son lo más lindo que hay', 'Yo creo que las abejas hacen algo con las flores', 'Las abejas, qué sé yo, andan por ahí'], 'Las abejas polinizan las flores al transportar polen de una a otra', 'Es objetiva y precisa; las demás opinan o son vagas.', 'aplicar')],
 [4, KW('Un compañero escribió: «Yo pienso que los terremotos son horribles y pasan porque sí». Explicá qué tiene que cambiar para que sea una explicación.', [['opini*', 'yo pienso', 'objetiv*', 'tercera'], ['causa', 'porque', 'placas', 'explic*', 'preci*']], 'Tiene que sacar la opinión y la valoración («yo pienso», «horribles») y explicar la causa real con palabras precisas: el movimiento de las placas de la Tierra.', 2, 'error')],
 [4, ORD('Ordená las partes de una explicación.', ['Introducción: presenta el fenómeno y la pregunta', 'Desarrollo: causas, ejemplos y analogías', 'Cierre: resume la respuesta'], 'Introducción, desarrollo y cierre.', 'aplicar')]]

CAR5 = {
 '1': CARPETA(['¿Para qué sirve leer un texto explicativo con una pregunta en mente? Explicalo con un título de ejemplo.',
               '¿Qué pistas da el contexto para entender una palabra desconocida? Nombrá tres.',
               '«Los pingüinos son aves que no vuelan; en cambio, son excelentes nadadores. Sus alas, es decir, sus aletas, funcionan como remos. Viven en el hemisferio sur. Hay pingüinos de muchos tamaños.»\n\nFormulá la pregunta principal que responde el texto, señalá qué oraciones la responden y cuáles son accesorias, y marcá la reformulación.',
               'Elegí un fenómeno que te interese (el arcoíris, el eco, la digestión). Escribí un párrafo de cinco o seis oraciones que lo explique e incluí al menos una reformulación con «es decir» o «o sea».'],
              ['aplicar', 'recordar', 'analizar', 'aplicar'],
              ['Para saber qué buscar y separar lo importante de lo accesorio. Ej.: «Las mareas» → ¿por qué sube y baja el mar?',
               'Una definición con dos puntos, un sinónimo, un ejemplo o un contraste («a diferencia de…»).',
               'Pregunta: ¿cómo se adaptan los pingüinos a la vida en el agua? La responden las dos primeras oraciones. Son accesorias: «Viven en el hemisferio sur» y «Hay pingüinos de muchos tamaños». Reformulación: «es decir, sus aletas».',
               'Ejemplo posible: «El eco se produce cuando un sonido choca contra una superficie dura y vuelve, es decir, rebota…». Revisá: ¿explicaste el fenómeno? ¿Usaste «es decir» u «o sea»? ¿Es objetivo, sin opiniones?'],
              ['pregunta', 'pregunta', 'inferir', 'escritura']),
 '2': CARPETA(['¿Qué es una cadena causal? Dalo con un ejemplo de al menos tres eslabones.',
               '¿Por qué que un hecho ocurra después de otro no prueba que lo haya causado?',
               '«Las ciudades se inundan por las lluvias fuertes, los desagües tapados y las construcciones sobre zonas bajas. Por eso se cortan las calles y se suspenden las clases.»\n\nArmá un esquema con las causas y los efectos del texto. Después explicá qué conector marca el paso de las causas a los efectos.',
               'Escribí un párrafo de cinco o seis oraciones que explique un problema de tu barrio o de tu ciudad (la basura, el ruido, el tránsito) con al menos dos causas y dos efectos, usando conectores causales y consecutivos.'],
              ['recordar', 'analizar', 'aplicar', 'aplicar'],
              ['Es una serie de hechos en la que cada efecto causa el siguiente. Ej.: sequía → pastos secos → ganado sin comida → venta de animales.',
               'Porque pueden ser hechos independientes o tener otras causas; hace falta mostrar el mecanismo que une uno con otro.',
               'Causas: lluvias fuertes, desagües tapados, construcciones en zonas bajas. Efectos: calles cortadas, clases suspendidas. El conector «por eso» marca el paso a los efectos.',
               'Ejemplo posible: «En mi barrio hay mucha basura en las calles porque faltan contenedores y el camión pasa pocas veces. Por eso los desagües se tapan…». Revisá: ¿hay dos causas y dos efectos? ¿Usaste conectores causales y consecutivos? ¿Evitaste confundir sucesión con causa?'],
              ['pregunta', 'pregunta', 'organizar', 'escritura']),
 '3': CARPETA(['¿Qué diferencia hay entre un ejemplo y una analogía? Dalo con uno de cada uno.',
               '¿Por qué toda analogía tiene un límite? Explicalo con la analogía del corazón y la bomba.',
               'A: «Los volcanes expulsan materiales del interior de la Tierra, por ejemplo lava, ceniza y gases.»\nB: «Un volcán es como una olla a presión: cuando el vapor no tiene salida, la tapa sale volando.»\n\nCompará los dos fragmentos. ¿Qué recurso usa cada uno? ¿Qué aclara mejor cada uno sobre los volcanes?',
               'Elegí un tema de otra materia (la célula, el sistema solar, la democracia). Escribí un párrafo de cinco o seis oraciones que lo explique con un ejemplo y una analogía, y aclará en qué no se parece la analogía.'],
              ['aplicar', 'analizar', 'analizar', 'aplicar'],
              ['El ejemplo presenta un caso del mismo fenómeno (el camaleón cambia de color); la analogía compara con algo de otro ámbito que funciona parecido (el corazón es como una bomba).',
               'Porque las dos cosas comparadas se parecen solo en algo: el corazón impulsa un líquido como una bomba, pero es un órgano vivo y no una máquina que se enchufa.',
               'A usa ejemplos: muestra qué materiales salen. B usa una analogía: explica el mecanismo de la presión. A aclara qué sale; B, por qué sale con fuerza.',
               'Ejemplo posible: «La célula es como una fábrica: cada parte cumple una tarea. Por ejemplo, las mitocondrias producen energía…». Revisá: ¿hay un ejemplo y una analogía? ¿Aclaraste el límite de la analogía? ¿Es objetivo?'],
              ['pregunta', 'pregunta', 'comparar', 'escritura']),
 '4': CARPETA(['Vas a explicarles a chicos de quinto grado por qué llueve. ¿Qué tenés que decidir antes de empezar a escribir?',
               '¿Cómo es el registro explicativo? Nombrá tres rasgos.',
               '«Yo creo que el arcoíris aparece porque sí cuando llueve, y es re lindo. Es una cosa de la luz.»\n\nRevisá el borrador: señalá las marcas de opinión, las palabras vagas y lo que falta explicar. Después escribí la versión corregida.',
               'Escribí una explicación de tres párrafos (introducción, desarrollo y cierre) que responda una pregunta sobre un fenómeno natural. Usá una causa, un ejemplo o una analogía y una reformulación, y revisá el registro.'],
              ['aplicar', 'recordar', 'aplicar', 'aplicar'],
              ['La pregunta que se va a responder, el destinatario, la información necesaria y los recursos explicativos que se van a usar.',
               'Tercera persona, sin opiniones ni valoraciones y con palabras precisas.',
               'Opinión: «yo creo», «es re lindo». Vago: «porque sí», «una cosa de la luz». Falta la causa. Corregida: «El arcoíris aparece cuando la luz del Sol atraviesa gotas de lluvia y se separa en colores, es decir, se descompone.»',
               'Ejemplo posible: «¿Por qué se forma el rocío? (introducción) … Durante la noche el aire se enfría y el vapor se condensa, es decir, se vuelve líquido… (desarrollo) … (cierre)». Revisá: ¿hay tres párrafos? ¿Respondiste la pregunta en el cierre? ¿Sacaste opiniones y palabras vagas?'],
              ['pregunta', 'pregunta', 'revisar', 'escritura'])}
