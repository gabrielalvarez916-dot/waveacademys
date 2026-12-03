# -*- coding: utf-8 -*-
# Lengua y Literatura II (Avanzado, Año 2) · Misiones 3 y 4: lección interactiva (reemplaza al PDF), 4 actividades por nivel, 4 generales, examen y carpeta nueva.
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
# MISIÓN 3 · EL CUENTO REALISTA (Quiroga adulto, fragmentos)
# =====================================================================================================
L3 = {}
L3['1'] = {'temas': [
 T('Qué es el realismo',
   tabla('Tres maneras de contar', ['Género', 'Qué mundo muestra', 'Qué busca en el lector'], [['Realista', 'un mundo como el nuestro, sin nada imposible', 'que crea que eso podría pasar'], ['Gótico', 'lugares sombríos y amenazas a veces sobrenaturales', 'miedo'], ['Fantástico', 'un hecho imposible dentro de lo cotidiano', 'duda: ¿cómo es posible?']], 'En el realismo, todo lo que ocurre podría ocurrir de verdad.'),
   clas('¿El fragmento es realista o no?', ['Realista', 'No realista'], [['Un peón se corta con el machete mientras limpia el monte.', 0], ['Una mujer descubre que su sombra camina sola.', 1], ['Un chico pierde el último colectivo y vuelve caminando bajo la lluvia.', 0], ['Un retrato envejece en lugar de su dueño.', 1], ['Una familia pierde la cosecha por una sequía.', 0], ['Un río habla y le pide al pescador que se vaya.', 1]]),
   ('Cuento realista', 'El cuento realista narra hechos que podrían ocurrir en el mundo real, con personajes, lugares y conflictos que el lector reconoce como posibles.'),
   'No aparece nada sobrenatural ni inexplicable: la tensión nace de situaciones de la vida, como un accidente, la pobreza, la enfermedad o la naturaleza. El realismo quiere que el lector acepte la historia como algo que pudo pasar, y por eso cuida que cada hecho tenga una causa lógica dentro del relato.',
   ['Nada imposible: todo tiene explicación natural.', 'Personajes y lugares reconocibles.', 'Los hechos se encadenan con causas lógicas.']),
 T('Los detalles que hacen real',
   colores(('Fragmento 1', 'El {{hachero|oficio}} cruzó el {{Paraná|lugar real}} en {{canoa|objeto}} {{a eso de las cuatro|tiempo preciso}}, con el {{machete|objeto}} atado a la cintura.'),
           ('Fragmento 2', 'En el {{obraje|lugar real}}, los {{mensús|oficio}} cobraban en {{vales para la proveeduría|objeto}} y {{trabajaban de sol a sol|tiempo preciso}}.')),
   mx('Tocá los detalles que le dan realidad al relato.', '[[El peón ató la canoa al tronco de un timbó|1]] y [[sintió que el mundo entero lo miraba|0]].', '[[Llevaba dos días sin cobrar la quincena del aserradero|1]] y [[el destino lo había elegido para sufrir|0]].', '[[El sol del verano rajaba la tierra colorada del camino|1]] y [[todo era un sueño extraño|0]].'),
   ('Precisión', 'El realismo construye la sensación de verdad con detalles precisos: nombres de lugares reales, oficios, herramientas, horarios y maneras de hablar de una región.'),
   'Cuantos más datos concretos aparecen, más fácil es para el lector imaginar la escena como algo que existe. Por eso los cuentos de Quiroga nombran el río Paraná, la tierra colorada de Misiones, los obrajes y los oficios del monte. El detalle no adorna: sostiene la credibilidad de lo que se cuenta.',
   ['Lugares reales: el Paraná, Misiones.', 'Oficios y objetos: hachero, machete, canoa.', 'Un detalle preciso vale más que un adjetivo vago.']),
 T('Quiroga y el cuento breve',
   m('formato', items=[{'tipo': 'un cuento breve al estilo de Quiroga', 'partes': [['Comienzo directo', 'El hombre pisó algo blando y sintió la mordedura en el pie.', '', 'Sin presentación larga: el conflicto empieza en la primera línea.'], ['Una sola línea de acción', 'Sube a la canoa y baja por el río buscando ayuda.', '', 'Nada sobra: todo empuja hacia el final.'], ['Intensidad', 'El dolor, el calor y la distancia crecen sin pausa.', '', 'La tensión no afloja en ningún momento.'], ['Final contundente', 'Una última línea breve cierra todo de golpe.', '', 'El final ya estaba decidido desde el principio.']]}]),
   eleg('Elegí qué comienzo es más propio del cuento breve de Quiroga.', [
     ('Un cuento sobre un accidente en el monte', ['El machete se le escapó de la mano y se clavó en la tierra, a un palmo de su pie.', 'Era una vez un hombre que vivía en el monte y tenía muchos recuerdos de su infancia.', 'Antes de contar lo que pasó, conviene describir el país, su historia y su clima.'], 'Quiroga empieza en el conflicto.'),
     ('Un cuento sobre una creciente del río', ['Cuando se despertó, el agua ya golpeaba las patas de la cama.', 'El río Paraná es uno de los más largos de América del Sur.', 'Había una vez un pueblo muy lindo al lado de un río.'], 'El comienzo va directo a la acción.'),
     ('Un cuento sobre una picadura de víbora', ['Sintió el pinchazo en el tobillo y vio alejarse a la yarará.', 'Las víboras son animales que viven en muchos lugares.', 'Este cuento es triste y tiene un final malo.'], 'Empieza en el hecho que desata todo.')]),
   ('Efecto único', 'Horacio Quiroga pensaba el cuento como una historia breve e intensa, en la que cada palabra empuja hacia un final que el autor tiene decidido desde el principio.'),
   'Para él, un buen cuento no se demora en presentaciones ni en episodios que no sirven: empieza cerca del conflicto, sigue una sola línea de acción y mantiene la tensión hasta la última línea. Lo dejó escrito en sus consejos para escribir cuentos. Ese modo de contar se suma al realismo y explica por qué sus relatos golpean tanto.',
   ['Comienzo directo, en el conflicto.', 'Nada sobra: una sola línea de acción.', 'El final está pensado desde el principio.'])],
 'recuerda': [
  R('Cuento realista', 'Narra hechos que podrían ocurrir en el mundo real, sin nada sobrenatural ni imposible.', 'un peón se corta con el machete en el monte'),
  R('Causas lógicas', 'En el realismo cada hecho tiene una explicación natural que el lector puede reconstruir.', 'la sequía arruina la cosecha'),
  R('Detalle preciso', 'Los nombres de lugares reales, oficios y objetos concretos sostienen la sensación de verdad.', 'el hachero cruzó el Paraná en canoa'),
  R('Efecto único', 'Quiroga pensaba el cuento como un relato breve e intenso que avanza sin desvíos hacia su final.', 'comienza con la mordedura de la víbora'),
  R('Comienzo directo', 'El cuento breve empieza cerca del conflicto, sin presentaciones largas que demoren la acción.', '«Sintió el pinchazo en el tobillo»')]}

L3['2'] = {'temas': [
 T('El personaje realista',
   m('personaje', items=[{'nombre': 'Un hachero del monte', 'inicio': 'Un trabajador común de Misiones, como los de los cuentos de Quiroga.', 'antes': {'f': ['manos curtidas', 'piel quemada por el sol'], 'p': ['confiado', 'acostumbrado al peligro', 'orgulloso de su trabajo']}, 'despues': {'f': ['herido', 'agotado'], 'p': ['solo', 'consciente de su error']}, 'cierre': 'No es un héroe: es una persona común frente a algo más grande que él.', 'porque': 'El exceso de confianza en lo que hace todos los días es lo que lo pone en peligro.'}]),
   unir('Uní cada personaje con lo que lo vuelve realista.', [('Un peón de un obraje', 'trabaja y cobra como los trabajadores de la época'), ('Una madre de colonos', 'se preocupa por sus hijos y por la cosecha'), ('Un hachero con años de oficio', 'confía de más en lo que sabe hacer'), ('Un chico que vive junto al río', 'conoce el agua pero no sus crecidas')]),
   ('Personaje realista', 'El personaje realista es una persona común, con un oficio, una vida cotidiana y reacciones que el lector reconoce como humanas y posibles.'),
   'No tiene poderes ni virtudes extraordinarias: se equivoca, tiene miedo, se cansa y confía de más. Sus rasgos psicológicos explican lo que hace, y por eso sus decisiones resultan creíbles. En los cuentos de Quiroga suelen ser trabajadores del monte, colonos o peones, gente que conoce su medio pero que no puede dominarlo del todo.',
   ['Persona común, con oficio y vida cotidiana.', 'Sus rasgos explican sus decisiones.', 'Conoce su medio, pero no lo domina.']),
 T('Los tipos de conflicto',
   tabla('Con qué choca el personaje', ['Conflicto', 'Qué enfrenta', 'Ejemplo'], [['Con la naturaleza', 'una fuerza que no puede controlar', 'una víbora, una crecida, el sol'], ['Con otros', 'personas con intereses opuestos', 'un patrón que no le paga'], ['Consigo mismo', 'sus miedos, su orgullo o su error', 'no quiere aceptar que está herido']], 'En el realismo de Quiroga, el conflicto con la naturaleza es el más frecuente.'),
   clas('¿Con qué choca el personaje?', ['Con la naturaleza', 'Con otros', 'Consigo mismo'], [['La creciente se lleva el rancho de la familia.', 0], ['El capataz le niega el pago de la quincena.', 1], ['No quiere admitir que el dolor es grave.', 2], ['El sol de la siesta lo deja sin fuerzas en mitad del camino.', 0], ['Dos vecinos se pelean por un pedazo de tierra.', 1], ['Le da vergüenza pedir ayuda a su hermano.', 2]]),
   ('Conflicto', 'El conflicto es el problema central que enfrenta el personaje, la fuerza que se le opone y que pone en marcha toda la historia.'),
   'Puede venir de la naturaleza, de otras personas o del propio personaje, y muchas veces se combinan. En el cuento realista el conflicto es verosímil: no hay monstruos ni fuerzas mágicas, sino un río que crece, una enfermedad o un patrón injusto. Identificar con qué choca el personaje ayuda a entender el sentido del cuento.',
   ['Naturaleza: la víbora, el río, el sol.', 'Otros: un patrón, un vecino.', 'Consigo mismo: el orgullo, el miedo, la negación.']),
 T('El descuido que desencadena',
   m('conectores', items=[{'relacion': 'consecuencia', 'a': 'El hombre caminó sin mirar el suelo entre las hojas secas', 'b': 'pisó una yarará', 'ok': ['y por eso', 'entonces'], 'mal': ['sin embargo', 'aunque'], 'porque_mal': 'Con «sin embargo» parece que una cosa se opone a la otra, y en realidad una provoca la otra.'},
                          {'relacion': 'causa', 'a': 'El machete se le resbaló de la mano', 'b': 'tenía las palmas mojadas por la lluvia', 'ok': ['porque', 'ya que'], 'mal': ['pero', 'o'], 'porque_mal': 'Con «pero» desaparece la causa: el lector no entiende por qué pasó.'}]),
   orden('Ordená la cadena de hechos que lleva a la tragedia.', ['El hachero se confía y salta el alambrado sin mirar', 'Se le resbala el machete', 'Cae sobre la hoja', 'Queda herido, solo, lejos de la casa'], ['Un peón decide cruzar el río aunque está crecido', 'La corriente arrastra la canoa', 'Pierde el remo contra unas piedras', 'Queda a la deriva sin poder volver']),
   ('Encadenamiento causal', 'En el cuento realista los hechos se encadenan por causa y consecuencia: un descuido mínimo provoca un efecto que ya no se puede detener.'),
   'La tragedia no llega por azar mágico ni por un castigo del destino, sino por una cadena lógica que el lector puede seguir paso a paso. Por eso conviene leer buscando el primer eslabón: casi siempre es una acción cotidiana hecha con exceso de confianza, como cruzar un alambrado o pisar sin mirar.',
   ['Un descuido cotidiano abre la cadena.', 'Cada hecho provoca el siguiente.', 'El lector puede reconstruir el porqué.'])],
 'recuerda': [
  R('Personaje realista', 'Es una persona común con oficio y reacciones humanas que el lector reconoce como posibles.', 'un hachero confiado en su trabajo'),
  R('Conflicto', 'Es el problema central que enfrenta el personaje y la fuerza que se le opone en la historia.', 'la creciente del río contra la familia'),
  R('Tipos de conflicto', 'El personaje puede chocar con la naturaleza, con otras personas o consigo mismo.', 'un patrón injusto: conflicto con otros'),
  R('Encadenamiento causal', 'Los hechos se unen por causa y consecuencia, y un descuido mínimo desata la tragedia.', 'pisó sin mirar y lo mordió la víbora'),
  R('Exceso de confianza', 'Muchos personajes de Quiroga se ponen en peligro haciendo lo que hacen todos los días.', 'saltar el alambrado con el machete en la mano')]}

L3['3'] = {'temas': [
 T('El espacio realista: el monte misionero',
   colores(('El monte', 'El {{monte|lugar}} empezaba detrás del rancho, {{cerrado y verde|aspecto}}, y {{el calor de la siesta|clima}} aplastaba todo. {{A tres horas de canoa estaba el puerto más cercano|distancia}}.'),
           ('El río', 'El {{Paraná|lugar}} bajaba {{color chocolate|aspecto}} después de {{una semana de lluvias|clima}}; {{la otra orilla apenas se veía|distancia}}.')),
   etiq('Tocá una etiqueta y después la parte del espacio que describe.', '[[El rancho estaba a dos leguas del obraje|Distancia]] y [[el sol del verano partía la tierra|Clima]].', '[[La picada se cerraba entre tacuaras|Lugar]] y [[nadie pasaba por ahí en semanas|Distancia]].', '[[El agua barrosa del río arrastraba troncos|Lugar]] mientras [[la humedad no dejaba respirar|Clima]].'),
   ('Espacio realista', 'El espacio realista es un lugar reconocible y concreto, descripto con precisión geográfica, climática y social, que el lector puede ubicar en el mundo real.'),
   'En Quiroga ese lugar es Misiones: el monte, el río Paraná, los obrajes y los ranchos de los colonos. El espacio no solo sitúa la historia: define qué puede pasar. La distancia hasta el puerto, el calor o la crecida del río son datos que pesan en la trama tanto como las acciones de los personajes.',
   ['Lugar real y concreto: Misiones, el Paraná.', 'Clima y distancia también son parte del espacio.', 'El espacio define qué puede pasar.']),
 T('La naturaleza indiferente',
   m('versiones', rotulo='Versión', items=[
     {'nombre': 'Gótica', 'texto': '{{El cielo se rompió en truenos|El clima reacciona a lo que pasa: naturaleza expresiva.}} justo cuando él cayó. {{El viento gemía como si llorara por él|Se humaniza el paisaje.}}.', 'cierre': 'La naturaleza acompaña y comenta el horror.'},
     {'nombre': 'Realista', 'texto': '{{El sol seguía quemando igual que todas las siestas|La naturaleza no cambia: es indiferente.}}. {{En el bananal, el viento movía las hojas como siempre|Nada se entera de lo que le pasa al hombre.}}.', 'cierre': 'La naturaleza sigue su curso: no le importa el destino del personaje.'}]),
   eleg('Elegí si la naturaleza aparece como en el realismo o como en el gótico.', [
     ('«El río seguía bajando, tranquilo, mientras él se desangraba en la canoa».', ['Realista: la naturaleza es indiferente', 'Gótica: la naturaleza reacciona', 'Fantástica: el río tiene poderes'], 'El río no cambia por lo que le pasa al hombre.'),
     ('«La luna se escondió avergonzada cuando se cometió el crimen».', ['Gótica: la naturaleza reacciona', 'Realista: la naturaleza es indiferente', 'Realista: dato del clima'], 'La luna se comporta como una persona.'),
     ('«Al mediodía el calor era el mismo de todos los días, aunque él ya no se levantaría».', ['Realista: la naturaleza es indiferente', 'Gótica: la naturaleza reacciona', 'Fantástica: el tiempo se detiene'], 'El mundo sigue igual: nada se entera.')]),
   ('Naturaleza indiferente', 'En el cuento realista la naturaleza no reacciona ante lo que les pasa a los personajes: sigue su curso, poderosa e indiferente, y eso vuelve más dura la tragedia.'),
   'A diferencia del gótico, donde la tormenta acompaña el horror, en Quiroga el sol sigue quemando y el río sigue bajando mientras el personaje muere. Esa indiferencia muestra la pequeñez del ser humano frente al monte: no hay castigo ni compasión, solo leyes naturales que no se detienen por nadie.',
   ['La naturaleza no acompaña ni castiga.', 'Sigue su curso mientras el personaje sufre.', 'Muestra la pequeñez humana frente al monte.']),
 T('El monte transforma a quien lo habita',
   m('personaje', items=[{'nombre': 'Un colono recién llegado', 'inicio': 'Alguien que llega de la ciudad a vivir al monte.', 'antes': {'f': ['ropa de ciudad', 'manos sin callos'], 'p': ['entusiasta', 'subestima el lugar']}, 'despues': {'f': ['curtido', 'flaco'], 'p': ['desconfiado', 'atento a cada señal del clima', 'solitario']}, 'cierre': 'El espacio lo cambia: el monte impone sus reglas.', 'porque': 'El aislamiento, el clima y el trabajo duro moldean el carácter de quienes viven allí.'}]),
   unir('Uní cada rasgo del espacio con lo que provoca en los personajes.', [('El puerto queda a horas de canoa', 'nadie llega a tiempo para ayudar'), ('El sol de la siesta es implacable', 'el cansancio vuelve torpe al trabajador'), ('Las lluvias hacen crecer el río', 'la familia pierde la cosecha'), ('El obraje paga con vales', 'el peón queda atrapado en deudas')]),
   ('Espacio y personaje', 'En el realismo el espacio condiciona la vida y el carácter de quienes lo habitan: el aislamiento, el clima y el trabajo moldean lo que los personajes son y lo que pueden hacer.'),
   'Por eso muchos personajes de Quiroga llegan de otro lugar y el monte los cambia, o viven atrapados por las condiciones del obraje. El espacio funciona como una fuerza más de la historia: no es simbólico, como en el gótico, sino real y concreto, con distancias, jornales y estaciones que deciden destinos.',
   ['El aislamiento deja a los personajes sin ayuda.', 'El clima y el trabajo los moldean.', 'El espacio decide destinos de manera concreta.'])],
 'recuerda': [
  R('Espacio realista', 'Es un lugar concreto y reconocible, descripto con precisión geográfica, climática y social.', 'el monte misionero y el río Paraná'),
  R('Clima y distancia', 'También forman parte del espacio y pesan en la trama tanto como las acciones de los personajes.', 'el puerto queda a tres horas de canoa'),
  R('Naturaleza indiferente', 'La naturaleza no reacciona ante el sufrimiento del personaje: sigue su curso como siempre.', 'el sol sigue quemando mientras él muere'),
  R('Diferencia con el gótico', 'En el gótico el clima acompaña el horror; en el realismo la naturaleza no se entera.', 'tormenta gótica / siesta realista'),
  R('Espacio y personaje', 'El espacio condiciona la vida y el carácter de quienes lo habitan, y decide destinos concretos.', 'el colono que el monte vuelve desconfiado')]}

L3['4'] = {'temas': [
 T('El final trágico',
   m('linea_tiempo', items=[{'nombre': 'Río abajo', 'hechos': [{'t': 'Lo muerde una víbora y el pie se hincha', 'c': 1}, {'t': 'Baja por el río en canoa buscando ayuda', 'c': 2}, {'t': 'Siente alivio y recuerda a un viejo patrón', 'c': 3, 'flash': True}, {'t': 'Muere en la canoa, a la deriva', 'c': 4}], 'marca': 'El alivio aparece justo antes del final: es engañoso.', 'cierre': 'El lector entiende antes que el personaje que no hay salvación.'}]),
   orden('Ordená cómo avanza un cuento realista hacia su final trágico.', ['Un trabajador hace su tarea de siempre', 'Un descuido abre la cadena de hechos', 'Busca ayuda, pero la distancia lo vence', 'El final llega sin rescate ni milagro'], ['Una familia siembra junto al río', 'Las lluvias no paran durante semanas', 'El río crece y cubre la chacra', 'Pierden todo y nadie puede evitarlo']),
   ('Final trágico', 'El final trágico es el desenlace en el que el personaje pierde la vida o todo lo que tiene, sin rescate ni intervención extraordinaria que lo salve.'),
   'En el cuento realista de Quiroga la muerte llega por causas naturales y lógicas, como el veneno, la distancia o una caída. No hay castigo moral ni milagro: lo que ocurre es consecuencia de la cadena de hechos. A veces el relato muestra un alivio engañoso justo antes del final, y el lector intuye la verdad antes que el personaje.',
   ['Sin rescate ni milagro.', 'La causa del final es natural y lógica.', 'El alivio engañoso anticipa el golpe.']),
 T('Indicios del final',
   colores(('Fragmento 1', '{{El pie se había hinchado hasta tensar la piel|anticipa}}. Él {{pensó que con caña se le pasaría|confianza}}. {{El puerto quedaba a cinco horas de remo|anticipa}}.'),
           ('Fragmento 2', 'Saltó el alambrado {{como había hecho mil veces|confianza}}. {{El machete brillaba en su mano derecha|anticipa}} y {{el pasto estaba mojado|anticipa}}.')),
   mx('Tocá los detalles que anticipan el final trágico.', '[[Notó que la mano ya no le respondía|1]] y [[siguió remando con la otra|0]].', '[[El agua le llegaba a los tobillos dentro del rancho|1]] y [[la madre preparaba el mate|0]].', '[[Sentía una sed que no se calmaba con nada|1]] y [[miró el atardecer sobre el río|0]].'),
   ('Indicio', 'Un indicio es un detalle del relato que anticipa el final sin decirlo, y en el realismo suele ser un dato físico o una circunstancia concreta.'),
   'En Quiroga los indicios no son señales misteriosas, sino hechos verificables: una hinchazón que crece, una distancia imposible, un piso mojado. Combinados con la confianza excesiva del personaje, preparan al lector para lo que va a pasar. Releer un cuento buscando esos detalles muestra que el final estaba anunciado desde el principio.',
   ['Datos físicos: hinchazón, sed, mano que no responde.', 'Circunstancias: distancia, piso mojado.', 'La confianza del personaje contrasta con los indicios.']),
 T('Final cerrado y final abierto',
   m('balanza_argumentos', items=[['¿El final del cuento es cerrado?', [['El narrador cuenta que el personaje muere', 'favor', 2], ['La última línea cierra la acción', 'favor', 2], ['No se sabe qué pasa con la familia', 'contra', 1], ['Queda la pregunta de por qué nadie llegó', 'contra', 1]]]]),
   m('balanza_argumentos_x', items=[['¿El final del cuento es cerrado?', [['La crecida se lleva el rancho y el narrador lo cuenta', 'favor', 2], ['La familia queda a salvo en la loma', 'favor', 1], ['No se sabe si vuelven a sembrar', 'contra', 2], ['El cuento termina mirando el río que sigue subiendo', 'contra', 2]]]]),
   ('Final cerrado', 'Un final es cerrado cuando el conflicto se resuelve y el lector sabe qué pasó con el personaje; es abierto cuando deja preguntas importantes sin responder.'),
   'Muchos cuentos realistas de Quiroga tienen finales cerrados y contundentes: la muerte del personaje resuelve el conflicto en una última línea breve. Pero aun así pueden quedar resonancias abiertas, como la indiferencia del mundo que sigue igual. Decidir si un final es cerrado o abierto exige pesar qué se resuelve y qué queda pendiente.',
   ['Cerrado: se sabe cómo termina el conflicto.', 'Abierto: quedan preguntas importantes.', 'Muchos finales de Quiroga cierran con una línea breve.'])],
 'recuerda': [
  R('Final trágico', 'El personaje pierde la vida o todo lo que tiene, sin rescate ni intervención extraordinaria.', 'muere en la canoa, a la deriva'),
  R('Causas naturales', 'En el realismo el final llega por razones lógicas como el veneno, la distancia o una caída.', 'el puerto quedaba a cinco horas de remo'),
  R('Alivio engañoso', 'Una mejoría aparente justo antes del final hace que el lector intuya la verdad antes que el personaje.', 'siente alivio y recuerda a un viejo patrón'),
  R('Indicio realista', 'Es un dato físico o una circunstancia concreta que anticipa el final sin decirlo.', 'la mano ya no le respondía'),
  R('Cerrado o abierto', 'Un final es cerrado si se sabe cómo termina el conflicto y abierto si deja preguntas importantes.', 'la última línea breve cierra la acción')]}

ACT3 = {
'1': [
 CLA('[[esquema]] Ubicá cada historia según el género al que pertenece.', ['Realista', 'Gótico', 'Fantástico'], [('Un pescador pierde la red en una tormenta y vuelve sin nada', 0), ('Un castillo en ruinas guarda la tumba de una condesa que regresa', 1), ('Un chico descubre que su reloj atrasa el tiempo de todo el barrio', 2), ('Una maestra rural camina dos horas para llegar a la escuela', 0), ('En una abadía aislada, un retrato llora sangre', 1), ('Una mujer recibe cartas escritas por ella misma dentro de diez años', 2)], 'En el realismo todo podría pasar; en el gótico la amenaza vive en lugares sombríos; en el fantástico irrumpe algo imposible en lo cotidiano.'),
 TAP('[[error]] Un compañero explicó por qué un cuento es realista. Tocá la línea que tiene el error.', ['El cuento pasa en el monte misionero', 'El protagonista es un hachero', 'Al final, un espíritu del río lo salva', 'Por eso es un cuento realista'], 2, 'Un espíritu que salva al personaje es un hecho sobrenatural: en el realismo no hay intervenciones mágicas.'),
 MC('¿Qué detalle aporta más realismo a «El hombre cruzó el río»?', ['«El hombre cruzó el Paraná en canoa, al amanecer, con el machete atado a la cintura»', '«El hombre cruzó un río muy lindo y muy grande que había por ahí»', '«El hombre cruzó el río porque así lo quería el destino»', '«El hombre cruzó un río mágico lleno de misterios»'], '«El hombre cruzó el Paraná en canoa, al amanecer, con el machete atado a la cintura»', 'Lugar real, hora precisa y objetos concretos sostienen la sensación de verdad.', 'analizar'),
 ORD('[[etapas]] Ordená cómo avanza un cuento breve al estilo de Quiroga.', ['Empieza directamente con el accidente', 'Sigue una sola línea de acción, sin desvíos', 'La tensión crece sin pausa', 'Cierra con una última línea breve'], 'Comienzo directo, acción única, intensidad y final contundente: el efecto único.', 'aplicar')],
'2': [
 MEM('Uní cada conflicto con su tipo.', [('Una víbora muerde al protagonista', 'con la naturaleza'), ('El capataz no le paga la quincena', 'con otros'), ('Le da vergüenza aceptar que se equivocó', 'consigo mismo'), ('El río crecido se lleva la canoa', 'con la naturaleza ')], 'Naturaleza, otras personas o el propio personaje: de ahí viene el conflicto.'),
 FB('[[secuencia]] Completá la cadena causal. El hachero salta el alambrado ___ mirar → el machete se le ___ de la mano → cae sobre la hoja y queda herido', ['sin', ['resbala', 'escapa', 'cae']], 'Cada hecho provoca el siguiente: el descuido es el primer eslabón.'),
 MC('[[comparar]] ¿Qué personaje es más propio del cuento realista?', ['Ana: | un peón cansado | que confía de más en su oficio', 'Beto: | un caballero invencible | que derrota a un dragón', 'Ciro: | un chico con poderes | que habla con los animales'], 'Ana: | un peón cansado | que confía de más en su oficio', 'El personaje realista es una persona común, con un oficio y reacciones humanas.', 'analizar'),
 KWIA('Explicá en dos o tres oraciones por qué en el cuento realista la tragedia no se debe al destino ni a la magia.', 'Porque los hechos se encadenan por causa y consecuencia: un descuido cotidiano provoca un efecto que ya no se detiene. Todo tiene una explicación natural que el lector puede seguir.', 'Respuesta posible: la tragedia es consecuencia lógica de un descuido.')],
'3': [
 CLA('[[esquema]] Ubicá cada descripción según cómo aparece la naturaleza.', ['Indiferente (realista)', 'Expresiva (gótica)'], [('El sol siguió quemando como todas las siestas', 0), ('El cielo lloró cuando él murió', 1), ('El río bajaba tranquilo junto a la canoa', 0), ('El viento gemía de pena entre los árboles', 1), ('En el bananal, las hojas se movían como siempre', 0), ('La luna se escondió avergonzada', 1)], 'En el realismo la naturaleza sigue su curso; en el gótico reacciona como si sintiera.'),
 UNI('[[causas]] Uní cada rasgo del espacio con su consecuencia en la historia.', [('El puerto queda a horas de canoa', 'nadie llega a tiempo'), ('Una semana de lluvias', 'el río crece y cubre la chacra'), ('El sol del verano', 'el trabajador se agota'), ('El obraje paga con vales', 'el peón queda endeudado')], 'En el realismo el espacio decide destinos de manera concreta.', 'analizar'),
 TF('En los cuentos de Quiroga, el espacio solo sirve de decorado.', 'Falso', 'El monte, el clima y las distancias condicionan lo que pasa y a quienes viven allí.', 'error'),
 SA('¿En qué provincia argentina transcurren muchos de los cuentos realistas de Quiroga? Escribí su nombre.', ['Misiones'], 'Quiroga vivió en Misiones y allí ubicó el monte, el río Paraná y los obrajes de sus cuentos.', 'recordar')],
'4': [
 ORD('[[linea]] Ordená los hechos de un cuento como «río abajo» tal como ocurren.', ['Lo muerde una víbora', 'El pie se hincha y busca ayuda', 'Baja por el río en canoa', 'Siente un alivio engañoso', 'Muere a la deriva'], 'El alivio aparece justo antes del final y lo vuelve más duro.', 'aplicar'),
 TAP('[[error]] Una compañera explicó el final de un cuento realista. Tocá la línea que tiene el error.', ['El hombre se desangra lejos del pueblo', 'La distancia hace imposible la ayuda', 'Al final un milagro lo cura', 'Es un final trágico típico de Quiroga'], 2, 'En el realismo no hay milagros: el final llega por causas naturales.'),
 MS('Marcá los indicios que anticipan un final trágico.', ['La mano ya no le responde', 'El puerto queda a cinco horas', 'El piso del rancho estaba mojado', 'El día era lindo', 'Tenía una camisa celeste'], ['La mano ya no le responde', 'El puerto queda a cinco horas', 'El piso del rancho estaba mojado'], 'Los indicios realistas son datos físicos o circunstancias concretas que preparan el final.', 'analizar'),
 MC('¿Por qué un alivio justo antes del final vuelve más dura la tragedia?', ['Porque el lector intuye la verdad antes que el personaje', 'Porque el personaje se salva', 'Porque el cuento cambia de género', 'Porque el final se vuelve alegre'], 'Porque el lector intuye la verdad antes que el personaje', 'El contraste entre lo que siente el personaje y lo que sabe el lector produce el golpe final.', 'analizar')],
'5': [
 escape(MC('Relámpago. ¿Qué cuento es realista?', ['Una familia pierde la cosecha por la sequía', 'Un río habla con un pescador', 'Un vampiro llega a la ciudad'], 'Una familia pierde la cosecha por la sequía', 'Solo esa historia podría ocurrir en el mundo real.')),
 crucigrama([('REALISMO', 'Corriente que muestra hechos que podrían ocurrir'), ('MONTE', 'Paisaje de Misiones en los cuentos de Quiroga'), ('CONFLICTO', 'Problema central que enfrenta el personaje'), ('INDICIO', 'Detalle que anticipa el final'), ('TRAGICO', 'Final en el que el personaje lo pierde todo')], 'Completá el crucigrama del cuento realista.', 'Son las palabras clave de la misión.', 'recordar'),
 MEM('Relámpago. Uní cada concepto con su ejemplo.', [('Detalle preciso', 'el machete atado a la cintura'), ('Naturaleza indiferente', 'el sol sigue quemando igual'), ('Conflicto con otros', 'el capataz no le paga'), ('Efecto único', 'una sola línea de acción')], 'Cada concepto de la misión con un caso concreto.'),
 TF('Relámpago. En el cuento realista, la naturaleza llora con el personaje.', 'Falso', 'La naturaleza es indiferente: sigue su curso.', 'error')]}

EX3 = [
 [1, CLA('Ubicá cada historia según sea realista o no.', ['Realista', 'No realista'], [('Un colono pierde su rancho en una creciente', 0), ('Un espejo muestra el futuro', 1), ('Un peón se lastima con el machete', 0), ('Un fantasma cuida el obraje', 1)], 'En el realismo todo podría pasar en el mundo real.', 'aplicar')],
 [1, MC('¿Qué rasgo es propio del cuento breve de Quiroga?', ['Empieza directamente en el conflicto y no se desvía', 'Tiene muchas historias paralelas', 'Explica primero toda la historia del lugar', 'Termina con una moraleja'], 'Empieza directamente en el conflicto y no se desvía', 'Es el efecto único: intensidad y una sola línea de acción.')],
 [1, KW('Explicá cómo los detalles precisos ayudan a que un cuento parezca real.', [['lugar*', 'oficio*', 'objeto*', 'concret*', 'precis*'], ['imagin*', 'cre*', 'verdad', 'real', 'reconoc*']], 'Los nombres de lugares reales, oficios y objetos concretos permiten imaginar la escena como algo que existe, y así el lector cree que pudo pasar.', 2, 'analizar')],
 [2, ORD('Ordená la cadena de hechos de este cuento.', ['El peón decide cruzar el río crecido', 'La corriente arrastra la canoa', 'Pierde el remo contra las piedras', 'Queda a la deriva'], 'Un descuido abre una cadena de causas y consecuencias.', 'aplicar')],
 [2, MS('Marcá los rasgos de un personaje realista.', ['Tiene un oficio y una vida cotidiana', 'Se equivoca y tiene miedo', 'Confía de más en lo que sabe', 'Tiene poderes especiales', 'Nunca se equivoca'], ['Tiene un oficio y una vida cotidiana', 'Se equivoca y tiene miedo', 'Confía de más en lo que sabe'], 'El personaje realista es una persona común.', 'aplicar')],
 [2, TAP('Un compañero clasificó conflictos. Tocá la línea que tiene el error.', ['La víbora que muerde: con la naturaleza', 'El capataz que no paga: con otros', 'El orgullo que le impide pedir ayuda: con la naturaleza'], 2, 'El orgullo es un conflicto del personaje consigo mismo.')],
 [3, MC('¿Cómo aparece la naturaleza en el cuento realista?', ['Indiferente: sigue su curso aunque el personaje sufra', 'Expresiva: llora y se enoja con los personajes', 'Mágica: tiene poderes propios', 'Decorativa: no influye en nada'], 'Indiferente: sigue su curso aunque el personaje sufra', 'A diferencia del gótico, la naturaleza no reacciona.', 'analizar')],
 [3, FB('En los cuentos de Quiroga, el espacio es el ___ de Misiones, y la distancia hasta el ___ puede decidir si alguien se salva.', [['monte', 'monte misionero'], ['puerto', 'pueblo']], 'El espacio realista incluye geografía, clima y distancias que pesan en la trama.')],
 [3, KW('Un compañero dice que en el realismo el lugar no importa porque «lo importante son los personajes». Explicá si tiene razón.', [['no'], ['condicion*', 'decide', 'influ*', 'distancia', 'clima', 'aislamiento']], 'No: en el realismo el espacio condiciona la vida de los personajes y decide destinos, por ejemplo con la distancia, el clima o el aislamiento.', 2, 'error')],
 [4, MC('Un colono es mordido por una víbora, rema durante horas buscando ayuda y muere antes de llegar al puerto. ¿Qué clase de final es?', ['Trágico: lo pierde todo por causas naturales, sin rescate', 'Feliz: logra llegar a tiempo', 'Fantástico: interviene algo imposible', 'Abierto: no se sabe nada de lo que pasó'], 'Trágico: lo pierde todo por causas naturales, sin rescate', 'En el realismo no hay milagros: el final llega por el veneno y la distancia.', 'aplicar')],
 [4, NUM('¿Cuántos de estos detalles son indicios de un final trágico? «La mano no le respondía · el día estaba soleado · el puerto quedaba a cinco horas · llevaba un sombrero de paja · sentía una sed enorme».', 3, 'La mano que no responde, la distancia al puerto y la sed son datos físicos que anticipan el final.', 'analizar')],
 [4, TF('En el realismo, un alivio justo antes del final suele anunciar que el personaje se salva.', 'Falso', 'Es un alivio engañoso: el lector intuye que el final llega igual.', 'error')],
 [4, SA('Un cuento termina con el río que sigue subiendo y no se sabe si la familia podrá volver a sembrar. ¿Qué clase de final es? Escribí dos palabras.', ['final abierto', 'abierto'], 'Deja preguntas importantes sin responder: es un final abierto.', 'aplicar')]]

CAR3 = {
 '1': CARPETA(['¿Qué diferencia al cuento realista del gótico y del fantástico? Explicalo con un ejemplo de cada uno.',
               '¿Qué quería lograr Quiroga con el cuento breve? Nombrá tres rasgos de su manera de contar.',
               '«Al amanecer, el hachero ató la canoa al timbó, cargó el machete y subió por la picada hacia el obraje. El sol del verano ya calentaba la tierra colorada.»\n\n¿Qué detalles hacen que este fragmento parezca real? Explicá qué aporta cada uno a la sensación de verdad.',
               'Escribí un texto de seis o siete oraciones que explique qué es el cuento realista y por qué los detalles precisos son tan importantes en él. Usá como ejemplo el fragmento del hachero.'],
              ['aplicar', 'recordar', 'analizar', 'analizar'],
              ['El realista muestra hechos posibles (una sequía arruina la cosecha); el gótico, amenazas en lugares sombríos (un castillo con un fantasma); el fantástico, algo imposible en lo cotidiano (un reloj que atrasa el tiempo).',
               'Quería un relato breve e intenso, con efecto único: comienzo directo en el conflicto, una sola línea de acción sin desvíos y un final pensado desde el principio.',
               'El amanecer (hora precisa), el timbó y la picada (lugar concreto del monte), el machete y la canoa (objetos del oficio), el obraje y la tierra colorada (Misiones real). Todos permiten imaginar la escena como algo que existe.',
               'Ejemplo posible: «El cuento realista narra hechos que podrían pasar en el mundo real. Para que el lector lo crea, usa detalles precisos…». Revisá: ¿definiste el cuento realista? ¿Explicaste para qué sirven los detalles? ¿Usaste ejemplos del fragmento?'],
              ['pregunta', 'pregunta', 'inferir', 'escritura']),
 '2': CARPETA(['¿Qué es el conflicto de un cuento y qué tipos hay? Dalo con un ejemplo de cada uno.',
               '¿Cómo es el personaje realista? Explicá por qué sus decisiones resultan creíbles.',
               'A: «El peón se cortó porque el destino había decidido castigarlo.»\nB: «El peón trabajaba desde el amanecer; cansado, se le resbaló el machete y se cortó.»\n\nCompará las dos versiones. ¿Cuál es propia del realismo? Explicá cómo se encadenan los hechos en cada una.',
               'Escribí un texto de seis o siete oraciones que explique por qué en los cuentos de Quiroga la tragedia suele empezar con un descuido cotidiano. Mencioná el exceso de confianza del personaje.'],
              ['recordar', 'aplicar', 'analizar', 'analizar'],
              ['Es el problema central que enfrenta el personaje. Puede ser con la naturaleza (una creciente), con otros (un patrón que no paga) o consigo mismo (el orgullo que le impide pedir ayuda).',
               'Es una persona común, con oficio, que se equivoca, se cansa y confía de más. Sus decisiones son creíbles porque salen de sus rasgos y de su situación.',
               'B es realista: el cansancio provoca el descuido y el descuido, el corte; hay una causa natural. En A el hecho se explica por el destino, algo que el realismo evita.',
               'Ejemplo posible: «En Quiroga la tragedia nace de algo que el personaje hace todos los días: saltar un alambrado o pisar sin mirar…». Revisá: ¿mencionaste el exceso de confianza? ¿Explicaste la cadena de causas? ¿Diste un ejemplo?'],
              ['pregunta', 'pregunta', 'comparar', 'escritura']),
 '3': CARPETA(['¿Qué elementos forman el espacio realista? Explicá por qué la distancia y el clima también son parte del espacio.',
               '¿Qué diferencia hay entre la naturaleza en el gótico y en el realismo?',
               '«El hombre se arrastró hasta la sombra del bananal. El sol seguía quemando, igual que todas las siestas, y las hojas se movían como siempre.»\n\n¿Creés que la naturaleza «acompaña» al personaje? Opiná y fundamentá con datos del fragmento qué efecto produce esa forma de mostrarla.',
               'Escribí un texto de seis o siete oraciones que explique cómo el monte transforma a quienes lo habitan en los cuentos de Quiroga. Usá al menos dos ejemplos (el clima, el aislamiento, el trabajo).'],
              ['aplicar', 'recordar', 'analizar', 'analizar'],
              ['Un lugar real y concreto (el monte, el Paraná), con su clima, sus distancias y sus condiciones sociales. La distancia y el clima pesan en la trama: deciden si alguien llega a tiempo o si la cosecha se pierde.',
               'En el gótico la naturaleza reacciona y acompaña el horror; en el realismo es indiferente y sigue su curso aunque el personaje sufra.',
               'No lo acompaña: el sol y las hojas siguen igual. Esa indiferencia vuelve más dura la escena y muestra la pequeñez del ser humano frente al monte.',
               'Ejemplo posible: «En Quiroga el monte no es un fondo: cambia a las personas. El aislamiento las vuelve desconfiadas…». Revisá: ¿explicaste la transformación? ¿Usaste dos ejemplos concretos? ¿Diferenciaste del gótico si lo mencionaste?'],
              ['pregunta', 'pregunta', 'opinar', 'escritura']),
 '4': CARPETA(['Un colono mordido por una víbora rema horas río abajo y muere antes de llegar al puerto. ¿Qué rasgos del final trágico realista aparecen en ese caso?',
               '¿Qué es un indicio y cómo son los indicios en los cuentos de Quiroga?',
               '1. «Siente alivio y recuerda a un viejo patrón.»\n2. «Una víbora lo muerde y el pie se hincha.»\n3. «Muere a la deriva en la canoa.»\n4. «Sube a la canoa y baja por el río buscando ayuda.»\n\nOrdená los hechos como ocurren y explicá por qué el alivio aparece justo antes del final.',
               'Escribí un texto de seis o siete oraciones que explique si los finales de Quiroga suelen ser cerrados o abiertos. Justificá con lo que se resuelve y con lo que queda pendiente.'],
              ['aplicar', 'recordar', 'analizar', 'analizar'],
              ['El personaje pierde la vida o todo lo que tiene, sin rescate ni milagro, por causas naturales y lógicas como el veneno o la distancia.',
               'Es un detalle que anticipa el final sin decirlo. En Quiroga son datos físicos o circunstancias concretas: una hinchazón, la sed, la distancia al puerto.',
               'Orden: 2, 4, 1, 3. El alivio es engañoso: el lector intuye que el final llega igual, y el contraste entre lo que siente el personaje y lo que sabe el lector produce el golpe.',
               'Ejemplo posible: «Muchos finales de Quiroga son cerrados: la muerte del personaje resuelve el conflicto en una línea breve. Pero queda abierta…». Revisá: ¿tomaste posición? ¿Explicaste qué se resuelve? ¿Mencionaste qué queda pendiente?'],
              ['pregunta', 'pregunta', 'organizar', 'escritura'])}
