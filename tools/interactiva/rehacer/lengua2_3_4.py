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

# =====================================================================================================
# MISIÓN 4 · ORACIÓN COMPUESTA (las clases animadas ya existen y no se tocan)
# =====================================================================================================
L4 = {}
L4['1'] = {'temas': [
 T('Contar verbos conjugados',
   ora(([['Llovió toda la noche', 'P1', 'Primera proposición: verbo conjugado «llovió».'], ['y', 'nexo', 'Une las dos ideas.'], ['el arroyo desbordó', 'P2', 'Segunda proposición: verbo conjugado «desbordó».']], 'Dos verbos conjugados: oración compuesta.'),
       ([['Mis primos', 'S', 'Sujeto.'], ['quieren aprender a nadar', 'P', 'Un solo verbo conjugado: «quieren». «Aprender» y «nadar» no están conjugados.']], 'Un solo verbo conjugado: oración simple, aunque tenga más verbos.')),
   clas('¿La oración es simple o compuesta?', ['Simple', 'Compuesta'], [['Quiero empezar a correr.', 0], ['Corrí hasta la esquina y esperé el colectivo.', 1], ['Los chicos del barrio juegan al fútbol en la plaza.', 0], ['Mi hermana estudia, mi papá cocina.', 1], ['Necesitamos terminar de pintar la cerca.', 0], ['No vino nadie ni llamaron por teléfono.', 1]]),
   ('Oración compuesta', 'Una oración compuesta tiene dos o más verbos conjugados, y cada verbo forma con sus complementos una proposición con su propio sentido.'),
   'Para decidir si una oración es simple o compuesta no alcanza con contar verbos: hay que contar solo los conjugados, los que cambian con la persona y el tiempo. En «Quiero empezar a correr» hay tres verbos, pero uno solo está conjugado, así que la oración es simple. En cambio, «Llovió y el arroyo desbordó» tiene dos.',
   ['Se cuentan solo los verbos conjugados.', '«Quiero empezar a correr»: un conjugado, simple.', 'Cada verbo conjugado arma una proposición.']),
 T('Cada proposición con su sujeto y su predicado',
   colores(('Ejemplo 1', '{{Los vecinos|sujeto 1}} {{limpiaron la plaza|predicado 1}} y {{los chicos|sujeto 2}} {{pintaron los bancos|predicado 2}}.'),
           ('Ejemplo 2', '{{El tren|sujeto 1}} {{llegó tarde|predicado 1}}, pero {{nadie|sujeto 2}} {{se quejó|predicado 2}}.')),
   anal('Analizá la oración compuesta: llevá cada etiqueta a su bloque.', ([['Mi abuela', 'S1'], ['teje bufandas', 'P1'], ['y', 'nexo'], ['mi abuelo', 'S2'], ['las vende en la feria', 'P2']], None), ([['El perro', 'S1'], ['ladró', 'P1'], ['pero', 'nexo'], ['nadie', 'S2'], ['abrió la puerta', 'P2']], None), ([['Los chicos', 'S1'], ['cantaban', 'P1'], ['y', 'nexo'], ['las chicas', 'S2'], ['tocaban la guitarra', 'P2']], None)),
   ('Proposición', 'Una proposición es cada parte de una oración compuesta que tiene su propio verbo conjugado y que, por eso, puede analizarse con su sujeto y su predicado.'),
   'Dentro de una oración compuesta cada proposición funciona casi como una oración simple: tiene su sujeto, que concuerda con su verbo, y su predicado, con sus propios complementos. El nexo no pertenece a ninguna de las dos: está en el medio y solo las relaciona. Analizar por proposiciones ordena la lectura de oraciones largas.',
   ['Cada proposición tiene su verbo conjugado.', 'Cada una tiene su sujeto y su predicado.', 'El nexo queda afuera de las dos.']),
 T('Proposiciones con sujeto tácito',
   marcar('Oración', ('Tácito', '{{Llegué temprano|P1: sujeto tácito, yo}} y {{ordené los libros|P2: sujeto tácito, yo}}.', 'Las dos proposiciones comparten el sujeto, que no está escrito.'),
          ('Distintos', '{{Mi tía cocinó|P1: sujeto «mi tía»}} y {{lavamos los platos|P2: sujeto tácito, nosotros}}.', 'Cada proposición tiene un sujeto distinto: uno expreso y otro tácito.')),
   etiq('Tocá una etiqueta y después la proposición que le corresponde.', '[[Llegaron tarde|Sujeto tácito: ellos]] y [[no saludaron|Sujeto tácito: ellos]]', '[[Mi hermano estudia|Sujeto expreso]] y [[yo|Sujeto expreso]] [[miro la tele|Sujeto expreso]]', '[[Comimos en el patio|Sujeto tácito: nosotros]] y [[después llovió|Sin sujeto]]'),
   ('Sujeto en cada proposición', 'Cada proposición tiene su propio sujeto, que puede estar escrito o ser tácito, y que puede coincidir o no con el de la otra proposición.'),
   'Cuando las dos proposiciones comparten el sujeto, casi siempre se escribe una sola vez o ninguna, y la desinencia de cada verbo lo indica. Cuando el sujeto cambia, conviene escribirlo para que el lector no se confunda. Algunas proposiciones, como las que hablan del clima, directamente no tienen sujeto.',
   ['«Llegué y ordené»: tácito en las dos, yo.', '«Mi tía cocinó y lavamos»: dos sujetos distintos.', '«Después llovió»: proposición sin sujeto.'])],
 'recuerda': [
  R('Oración compuesta', 'Tiene dos o más verbos conjugados y cada uno forma una proposición con su propio sentido.', 'Llovió y el arroyo desbordó'),
  R('Verbos conjugados', 'Para clasificar la oración se cuentan solo los verbos que cambian con la persona y el tiempo.', '«Quiero empezar a correr»: simple'),
  R('Proposición', 'Es cada parte de la oración compuesta que tiene su propio verbo conjugado, con su sujeto y su predicado.', '«los chicos pintaron los bancos»'),
  R('Nexo', 'Es la palabra que relaciona las proposiciones y no pertenece a ninguna de ellas.', 'y, pero, ni'),
  R('Sujeto de cada proposición', 'Cada proposición tiene su sujeto, escrito o tácito, que puede coincidir o no con el de la otra.', '«Mi tía cocinó y lavamos los platos»')]}

L4['2'] = {'temas': [
 T('El nexo dice la relación',
   m('conectores', items=[{'relacion': 'adición', 'a': 'Ana prepara el mate', 'b': 'Juli trae las facturas', 'ok': ['y'], 'mal': ['pero', 'o'], 'porque_mal': 'Con «pero» parece que una idea se opone a la otra, y solo se suman.'},
                          {'relacion': 'elección', 'a': '¿Vamos al cine', 'b': 'nos quedamos en casa?', 'ok': ['o'], 'mal': ['y', 'pero'], 'porque_mal': 'Con «y» se harían las dos cosas, y la pregunta es elegir una.'},
                          {'relacion': 'oposición', 'a': 'Estudié mucho', 'b': 'la prueba me salió mal', 'ok': ['pero'], 'mal': ['y', 'o'], 'porque_mal': 'Con «y» se pierde el contraste entre el esfuerzo y el resultado.'}]),
   m('relacion_x', consigna='Primero elegí qué relación hay entre las proposiciones y después el nexo.', relaciones=['adición', 'elección', 'oposición'], items=[
     {'a': 'El colectivo no pasaba', 'b': 'decidimos caminar', 'relacion': 'adición', 'ok': ['y'], 'mal': ['o', 'pero']},
     {'a': 'Podés pagar en efectivo', 'b': 'podés pagar con tarjeta', 'relacion': 'elección', 'ok': ['o'], 'mal': ['y', 'pero']},
     {'a': 'Hacía frío', 'b': 'salimos sin campera', 'relacion': 'oposición', 'ok': ['pero'], 'mal': ['y', 'o']},
     {'a': 'No cantó', 'b': 'bailó en toda la fiesta', 'relacion': 'adición', 'ok': ['ni'], 'mal': ['o', 'pero']}]),
   ('Nexo coordinante', 'El nexo coordinante une proposiciones del mismo nivel y, según cuál se elija, las ideas se suman, se presentan como opciones o se oponen.'),
   'Por eso el nexo no se elige al azar: primero hay que decidir qué relación hay entre las dos ideas y después buscar el nexo que la expresa. Los copulativos, como «y», «e» y «ni», suman; los disyuntivos, como «o» y «u», presentan opciones; y los adversativos, como «pero» y «sino», oponen.',
   ['Copulativos: y, e, ni → suman.', 'Disyuntivos: o, u → eligen.', 'Adversativos: pero, sino → oponen.']),
 T('«E», «u» y «ni»',
   transf('Cambio', ('Y → e', 'Necesito tijeras y hilo.', 'Con «y» delante de una palabra que empieza con «i», los sonidos se juntan.', [('Necesito hilo {{e}} tijeras.', 'Si la palabra siguiente empieza con «i» o «hi», «y» pasa a «e».')], '«E» evita que dos sonidos «i» se peguen.'),
     ('O → u', 'Llegan siete u ocho invitados.', 'Delante de una palabra que empieza con «o» u «ho», «o» pasa a «u».', [('¿Viene Martín {{u}} Omar?', 'Sin el cambio se escucharía «o Omar», que se confunde.')], '«U» evita que dos sonidos «o» se peguen.'),
     ('Ni', 'No vino a la reunión. No avisó.', 'Dos ideas negativas que se suman.', [('No vino a la reunión {{ni}} avisó.', '«Ni» suma ideas negativas en una sola oración.')], '«Ni» es un copulativo para negaciones.')),
   compl('Elegí el nexo correcto en cada hueco.', 'Compré pan [[e/y/u]] higos. ¿Preferís este [[u/o/e]] otro?', 'No estudió [[ni/y/o]] hizo la tarea. Padre [[e/y/u]] hijo llegaron juntos.', 'Siete [[u/o/e]] ocho chicos faltaron. Agua [[y/e/u]] hielo.'),
   ('Formas especiales', 'Los nexos «y» y «o» cambian de forma delante de ciertos sonidos, y «ni» es el copulativo que suma ideas negativas.'),
   '«Y» se transforma en «e» cuando la palabra siguiente empieza con el sonido «i», escrito «i» o «hi», salvo «hie» como en «agua y hielo». «O» se transforma en «u» delante del sonido «o». Estos cambios no alteran la relación entre las ideas: solo evitan que dos sonidos iguales se peguen al hablar.',
   ['«Padre e hijo», pero «agua y hielo».', '«Siete u ocho».', '«No vino ni avisó»: suma de negaciones.']),
 T('«Pero» y «sino»',
   colores(('Pero', 'El día estaba nublado, {{pero|opone: se mantienen las dos ideas}} igual fuimos a la playa.'),
           ('Sino', 'No fuimos a la playa {{sino|corrige: reemplaza lo negado}} al río.'),
           ('Si no', 'Avisame {{si no|condición: «si» + «no»}} podés venir.')),
   eleg('Elegí el nexo que corresponde.', [
     ('No es rojo, ___ naranja.', ['sino', 'pero', 'si no'], 'Hay una negación que se corrige.'),
     ('Es caro, ___ vale la pena.', ['pero', 'sino', 'si no'], 'Se mantienen las dos ideas y se oponen.'),
     ('Te espero en la puerta ___ llueve.', ['si no', 'sino', 'pero'], 'Es una condición: «si» y «no».'),
     ('No lo dijo Ana, ___ su hermana.', ['sino', 'pero', 'si no'], 'Se corrige quién lo dijo.')]),
   ('Pero y sino', '«Pero» opone dos ideas que se mantienen, mientras que «sino» va después de una negación y reemplaza lo negado por la información correcta.'),
   'La diferencia es de sentido: en «Estaba nublado, pero fuimos» las dos ideas siguen siendo verdad; en «No fuimos a la playa sino al río» la primera queda corregida por la segunda. Tampoco hay que confundir «sino» con «si no», que son dos palabras: la condición «si» y la negación «no».',
   ['«Pero»: las dos ideas valen.', '«Sino»: corrige lo negado.', '«Si no» = condición + negación.'])],
 'recuerda': [
  R('Nexo coordinante', 'Une proposiciones del mismo nivel y su elección depende de la relación entre las ideas.', 'y, o, pero'),
  R('Clases de nexos', 'Los copulativos suman, los disyuntivos presentan opciones y los adversativos oponen las ideas.', 'y / o / pero'),
  R('E y u', '«Y» pasa a «e» delante del sonido «i» y «o» pasa a «u» delante del sonido «o».', 'padre e hijo · siete u ocho'),
  R('Ni', 'Es el nexo copulativo que suma dos ideas negativas en una sola oración.', 'No vino ni avisó'),
  R('Pero, sino, si no', '«Pero» opone sin anular, «sino» corrige una negación y «si no» expresa una condición.', 'No es rojo sino naranja')]}

L4['3'] = {'temas': [
 T('Proposiciones sin nexo',
   ora(([['Llegó el invierno', 'P1', 'Primera proposición.'], [',', 'signo', 'Una coma hace el trabajo del nexo.'], ['bajó la temperatura', 'P2', 'Segunda proposición.']], 'Yuxtapuestas: unidas solo por un signo.'),
       ([['Mañana no hay clase', 'P1', 'Primera proposición.'], [':', 'signo', 'Los dos puntos anuncian una explicación.'], ['es feriado', 'P2', 'La segunda explica la primera.']], 'Los dos puntos agregan una relación de causa o explicación.')),
   m('armar_x', consigna='Armá la oración yuxtapuesta tocando las piezas en orden.', items=[
     {'cons': 'Dos acciones seguidas, separadas por coma.', 'piezas': ['Llegó a casa,', 'se sacó las zapatillas,', 'prendió la radio.'], 'extra': ['pero']},
     {'cons': 'Dos ideas contrapuestas, con punto y coma.', 'piezas': ['Unos aplaudían;', 'otros silbaban.'], 'extra': ['y']},
     {'cons': 'Una idea y su explicación, con dos puntos.', 'piezas': ['No pudimos entrar:', 'la puerta estaba cerrada.'], 'extra': ['porque']}]),
   ('Yuxtaposición', 'La yuxtaposición une proposiciones sin ningún nexo, solo con un signo de puntuación que marca la pausa y la relación entre ellas.'),
   'El signo reemplaza al nexo y por eso hay que elegirlo bien: la coma separa acciones que se suceden, el punto y coma marca una pausa mayor entre ideas relacionadas y los dos puntos anuncian una explicación o una consecuencia. Sin nexo, el lector deduce la relación a partir del sentido y de la puntuación.',
   ['Coma: acciones seguidas.', 'Punto y coma: ideas relacionadas con pausa mayor.', 'Dos puntos: explicación o consecuencia.']),
 T('Elegir el signo entre proposiciones',
   tabla('¿Qué signo va entre las proposiciones?', ['Relación', 'Signo', 'Ejemplo'], [['Acciones que se suceden', 'coma', 'Llegó, saludó, se fue.'], ['Ideas relacionadas, con pausa mayor', 'punto y coma', 'Unos reían; otros lloraban.'], ['Una idea y su causa o explicación', 'dos puntos', 'No salgo: está lloviendo.'], ['Oposición con nexo', 'coma antes de «pero»', 'Corrí, pero no llegué.']], 'El signo depende de la relación entre las ideas.'),
   m('puntuar_x', consigna='Tocá entre las palabras para poner el signo que falta entre las proposiciones.', signos=['', ',', ';', ':'], items=[
     {'texto': 'Llegué[[,]] dejé la mochila[[,]] me puse a estudiar.', 'ayuda': 'Son acciones seguidas.'},
     {'texto': 'Los de cuarto ganaron el torneo[[;]] los de quinto quedaron segundos.', 'ayuda': 'Dos ideas relacionadas con una pausa mayor.'},
     {'texto': 'No fuimos a la plaza[[:]] llovía muchísimo.', 'ayuda': 'La segunda explica la primera.'},
     {'texto': 'Quería ir[[,]] pero no me dejaron.', 'ayuda': 'Antes de «pero» va coma.'}]),
   ('Puntuación entre proposiciones', 'Entre proposiciones, el signo de puntuación se elige según la relación entre las ideas, y antes de los nexos adversativos como «pero» va coma.'),
   'Un mismo par de proposiciones puede cambiar de sentido según el signo: «No salgo: llueve» explica la causa, mientras que «No salgo; llueve» solo yuxtapone dos datos. Con los nexos copulativos «y» o «ni» no se pone coma cuando unen dos proposiciones cortas, pero sí se pone delante de «pero», «sino» y «aunque».',
   ['Coma antes de «pero», «sino» y «aunque».', 'Sin coma antes de «y» entre proposiciones cortas.', 'Los dos puntos anuncian una explicación.']),
 T('La coma que sobra',
   revis(('Borrador de Lucas', 'Mi tío, vive en Rosario y viene a vernos cada verano. Los chicos del barrio, juegan en la plaza; las chicas, prefieren el club.',
      [('¿Hay coma entre un sujeto y su verbo?', False, '«Mi tío, vive» y «Los chicos del barrio, juegan»: esa coma sobra.'), ('¿El punto y coma separa dos proposiciones?', True, 'Separa lo que hacen los chicos y lo que hacen las chicas.'), ('¿La coma de «las chicas, prefieren» está justificada?', False, 'Tampoco: separa sujeto y verbo.')],
      'Mi tío vive en Rosario y viene a vernos cada verano. Los chicos del barrio juegan en la plaza; las chicas prefieren el club.')),
   mx('Tocá la coma que sobra en cada oración.', 'Mis compañeros de curso[[,|1]] organizaron la feria[[,|0]] y nosotros vendimos tortas.', 'Llegamos temprano[[,|0]] pero el profe[[,|1]] ya estaba en el aula.', 'La directora de la escuela[[,|1]] saludó a las familias[[,|0]] y les agradeció.'),
   ('Coma entre sujeto y verbo', 'Nunca va coma entre el sujeto y su verbo, aunque el sujeto sea largo; las comas de una oración compuesta van entre proposiciones, no dentro de ellas.'),
   'Al leer un sujeto largo en voz alta hacemos una pequeña pausa, y por eso aparece la tentación de poner una coma. Pero esa pausa no se escribe: separar al sujeto de su verbo rompe la unidad de la proposición. La excepción es cuando se intercala una aclaración entre comas, como una aposición.',
   ['«Mi tío, vive en Rosario»: la coma sobra.', 'Las comas separan proposiciones, no sujeto y verbo.', 'Excepción: una aclaración entre dos comas.'])],
 'recuerda': [
  R('Yuxtaposición', 'Une proposiciones sin nexo, solo con un signo de puntuación que marca la relación entre ellas.', 'Llegó el invierno, bajó la temperatura'),
  R('Coma, punto y coma', 'La coma separa acciones seguidas y el punto y coma marca una pausa mayor entre ideas relacionadas.', 'Unos reían; otros lloraban'),
  R('Dos puntos', 'Entre proposiciones, los dos puntos anuncian una explicación o una consecuencia de la primera idea.', 'No salgo: está lloviendo'),
  R('Coma antes de pero', 'Delante de los nexos adversativos «pero», «sino» y «aunque» se escribe coma.', 'Corrí, pero no llegué'),
  R('Coma que sobra', 'Nunca se pone coma entre el sujeto y su verbo, aunque el sujeto sea largo.', 'Mi tío vive en Rosario')]}

L4['4'] = {'temas': [
 T('Decidir la relación antes del nexo',
   m('conectores', items=[{'relacion': 'oposición', 'a': 'El partido estaba suspendido', 'b': 'igual fuimos a la cancha', 'ok': ['pero'], 'mal': ['y', 'o'], 'porque_mal': 'Con «y» se pierde que fuimos a pesar de la suspensión.'},
                          {'relacion': 'adición', 'a': 'Ordenamos el aula', 'b': 'decoramos las paredes', 'ok': ['y'], 'mal': ['pero', 'sino'], 'porque_mal': 'Con «pero» parece que una acción contradice a la otra.'}]),
   m('relacion_x', consigna='Elegí la relación y el nexo para unir las dos ideas en una oración compuesta.', relaciones=['adición', 'elección', 'oposición', 'corrección'], items=[
     {'a': 'No compramos pan', 'b': 'galletitas', 'relacion': 'corrección', 'ok': ['sino'], 'mal': ['pero', 'y']},
     {'a': 'Llovía', 'b': 'el sol se asomaba entre las nubes', 'relacion': 'oposición', 'ok': ['pero'], 'mal': ['sino', 'o']},
     {'a': '¿Venís hoy', 'b': 'mañana?', 'relacion': 'elección', 'ok': ['o'], 'mal': ['y', 'sino']},
     {'a': 'Cerraron la biblioteca', 'b': 'suspendieron el taller', 'relacion': 'adición', 'ok': ['y'], 'mal': ['sino', 'o']}]),
   ('Elegir el nexo', 'Para escribir una oración compuesta primero se decide qué relación hay entre las ideas y recién después se elige el nexo o el signo que la expresa.'),
   'Si se empieza por el nexo, es fácil usar siempre «y» y perder matices: el lector no sabe si las ideas se suman, se oponen o se corrigen. Preguntarse primero qué relación se quiere mostrar permite elegir entre sumar, presentar una opción, oponer o corregir, y así el texto dice exactamente lo que se pensó.',
   ['Primero la relación, después el nexo.', 'Sumar, elegir, oponer o corregir.', 'Usar siempre «y» borra los matices.']),
 T('De ideas sueltas a una oración',
   ora(([['Queríamos hacer la feria en el patio', 'P1', 'Primera idea.'], [',', 'signo', 'Coma antes del adversativo.'], ['pero', 'nexo', 'Opone: el plan y lo que pasó.'], ['se largó a llover', 'P2', 'Segunda idea.'], ['y', 'nexo', 'Suma una consecuencia.'], ['la pasamos al gimnasio', 'P3', 'Tercera idea.']], 'Tres ideas sueltas forman una sola oración compuesta, con dos nexos distintos.')),
   m('transformar_x', consigna='Uní las ideas en una sola oración compuesta con el nexo que se pide.', items=[
     {'cons': 'Uní las dos ideas con un nexo de oposición.', 'texto': 'Practicamos toda la semana. Perdimos el partido.', 'pide': ['pero'], 'prohibe': ['semana. Perdimos'], 'modelo': 'Practicamos toda la semana, pero perdimos el partido.', 'ayuda': 'Usá «pero» con coma delante.', 'bien': '¡Bien! El nexo marca el contraste.'},
     {'cons': 'Uní las dos ideas negativas con un nexo copulativo.', 'texto': 'No trajo el libro. No trajo la carpeta.', 'pide': ['ni'], 'prohibe': ['libro. No'], 'modelo': 'No trajo el libro ni la carpeta.', 'ayuda': 'Para sumar negaciones se usa «ni».', 'bien': '¡Bien!'},
     {'cons': 'Corregí la primera idea con el nexo que corresponde.', 'texto': 'No llegó el lunes. Llegó el martes.', 'pide': ['sino'], 'prohibe': ['lunes. Llegó'], 'modelo': 'No llegó el lunes, sino el martes.', 'ayuda': 'Después de una negación que se corrige va «sino».', 'bien': '¡Bien!'}]),
   ('Combinar proposiciones', 'Una oración compuesta bien armada combina proposiciones con nexos y signos variados, de modo que cada relación entre las ideas quede clara.'),
   'Juntar ideas cortas en oraciones compuestas hace que un texto se lea con fluidez y muestre cómo se conectan los hechos. Pero no conviene encadenar demasiadas proposiciones: si una oración tiene muchos nexos seguidos, el lector se pierde. Lo ideal es unir dos o tres ideas por oración, con la puntuación que corresponde.',
   ['Variar los nexos según la relación.', 'Dos o tres proposiciones por oración.', 'Puntuar cada unión.']),
 T('Revisar una oración compuesta',
   revis(('Borrador de Mica', 'No fuimos al museo pero al cine y la película, estuvo buenísima y comimos pochoclos y volvimos tarde y mi mamá se enojó.',
      [('¿El nexo expresa la relación?', False, 'Después de «no fuimos al museo» corresponde corregir: «sino al cine».'), ('¿Hay comas que sobran?', False, '«la película, estuvo»: separa sujeto y verbo.'), ('¿Hay demasiadas proposiciones con «y»?', False, 'Conviene cortar en dos oraciones.'), ('¿Cada verbo conjugado tiene su sujeto claro?', True, 'Sí: nosotros, la película, mi mamá.')],
      'No fuimos al museo, sino al cine. La película estuvo buenísima y comimos pochoclos. Volvimos tarde y mi mamá se enojó.')),
   compl('Revisá cada oración: elegí el nexo o la puntuación correcta.', 'Estudié mucho[[, pero/ y/ o]] me fue mal en la prueba. No pedí pizza[[, sino/ pero/ y]] empanadas.', 'Mi hermana[[ llegó/, llegó]] tarde y se fue a dormir. Llegamos temprano[[, pero/ pero,/ y]] la puerta estaba cerrada.', 'No trajo el libro[[ ni/ y/ o]] la carpeta. ¿Pedimos empanadas[[ o/ y/ ni]] pizza?'),
   ('Revisar', 'Revisar una oración compuesta es comprobar que cada nexo exprese la relación buscada, que la puntuación esté bien puesta y que la oración no tenga más proposiciones de las que se pueden seguir.'),
   'Una buena forma de revisar es leer la oración en voz alta y preguntarse, en cada unión, qué relación se quiso marcar. Si el nexo no la expresa, se cambia; si sobra una coma entre sujeto y verbo, se saca; si la oración se hace larga, se divide en dos. El objetivo es que el lector entienda las relaciones a la primera.',
   ['¿El nexo dice la relación buscada?', '¿Hay comas que sobran o que faltan?', '¿Conviene dividir la oración?'])],
 'recuerda': [
  R('Relación antes que nexo', 'Al escribir, primero se decide qué relación hay entre las ideas y después se elige el nexo.', 'oposición → pero'),
  R('Sumar, elegir, oponer, corregir', 'Son las cuatro relaciones principales entre proposiciones coordinadas, cada una con su nexo.', 'y · o · pero · sino'),
  R('Combinar', 'Una oración compuesta bien armada une dos o tres ideas con nexos y signos variados.', 'Queríamos hacer la feria, pero llovió y la pasamos al gimnasio'),
  R('No abusar de «y»', 'Encadenar muchas proposiciones con «y» borra las relaciones y cansa al lector.', 'mejor cortar en dos oraciones'),
  R('Revisar en voz alta', 'Leer la oración en voz alta ayuda a comprobar nexos y puntuación en cada unión.', '«No fuimos al museo, sino al cine»')]}

ACT4 = {
'1': [
 CLA('[[esquema]] Ubicá cada oración según sea simple o compuesta.', ['Simple', 'Compuesta'], [('Queremos empezar a ensayar.', 0), ('Ensayamos y después cenamos.', 1), ('Mis amigas del club viajan a Córdoba.', 0), ('Unos llegaron temprano; otros, tarde.', 1), ('Necesito terminar de leer el libro.', 0), ('No llamó ni mandó mensajes.', 1)], 'Se cuentan solo los verbos conjugados: «queremos empezar a ensayar» tiene uno solo.'),
 TAP('[[error]] Julia clasificó «Quiero salir a correr». Tocá la línea que tiene el error.', ['Busco los verbos: quiero, salir, correr', 'Hay tres verbos', 'Entonces es una oración compuesta'], 2, 'Solo «quiero» está conjugado: «salir» y «correr» no cambian con la persona. Es una oración simple.'),
 TOK('[[oracion:Proposición 1,Nexo,Proposición 2]] Armá una oración compuesta. Sobra una ficha.', ['Los chicos limpiaron el aula', 'y', 'las chicas pintaron el mural', 'limpiar'], ['Los chicos limpiaron el aula', 'y', 'las chicas pintaron el mural'], 'Cada proposición tiene su verbo conjugado; el nexo queda en el medio.'),
 NUM('¿Cuántas proposiciones tiene «Llovió, el patio se inundó y suspendieron el acto»?', 3, 'Hay tres verbos conjugados: llovió, se inundó y suspendieron. Cada uno forma una proposición.', 'aplicar')],
'2': [
 MEM('Uní cada nexo con la relación que expresa.', [('y', 'suma'), ('o', 'elección'), ('pero', 'oposición'), ('sino', 'corrección')], 'Copulativo, disyuntivo, adversativo que opone y adversativo que corrige.', 'recordar'),
 MC('[[comparar]] ¿Quién eligió bien el nexo para «No es un perro ___ un zorro»?', ['Lu: | «sino» | corrige lo que se negó', 'Fede: | «pero» | opone dos ideas', 'Sol: | «si no» | expresa una condición'], 'Lu: | «sino» | corrige lo que se negó', 'Después de una negación que se corrige va «sino», en una sola palabra.', 'error'),
 FB('[[secuencia]] Completá: «Padre ___ hijo» → «siete ___ ocho» → «agua y hielo».', ['e', 'u'], '«Y» pasa a «e» delante del sonido «i»; «o» pasa a «u» delante del sonido «o». Con «hie» se mantiene «y».'),
 CLA('Ubicá cada oración según la relación entre sus proposiciones.', ['Suma', 'Elección', 'Oposición'], [('Llovía y hacía frío.', 0), ('¿Comemos acá o salimos?', 1), ('Estaba cansado, pero siguió.', 2), ('No vino ni avisó.', 0), ('Pagá en efectivo o con tarjeta.', 1), ('Es tarde, pero el kiosco sigue abierto.', 2)], 'El nexo dice la relación: y y ni suman, o elige, pero opone.', 'analizar')],
'3': [
 ORD('[[etapas]] Ordená los pasos para unir dos proposiciones sin nexo.', ['Leer las dos ideas', 'Decidir qué relación tienen', 'Elegir el signo: coma, punto y coma o dos puntos', 'Releer la oración completa'], 'Sin nexo, el signo hace su trabajo: hay que elegirlo según la relación.', 'aplicar'),
 TAP('[[error]] Tocá la coma que sobra en esta oración.', ['Los vecinos de mi cuadra,', 'organizaron una feria', 'y juntaron alimentos.'], 0, 'No va coma entre el sujeto «los vecinos de mi cuadra» y su verbo «organizaron».'),
 MC('¿Qué signo conviene en «No pudimos salir ___ llovía sin parar»?', ['Dos puntos, porque la segunda explica la primera', 'Coma, porque son acciones seguidas', 'Punto y coma, porque se oponen', 'Ninguno, porque no hace falta'], 'Dos puntos, porque la segunda explica la primera', 'Los dos puntos anuncian la causa: no pudimos salir: llovía sin parar.', 'analizar'),
 MS('Marcá las oraciones bien puntuadas.', ['Corrí, pero no llegué.', 'Unos aplaudían; otros silbaban.', 'Mi tío vive en Rosario.', 'Mi tío, vive en Rosario.', 'Corrí pero, no llegué.'], ['Corrí, pero no llegué.', 'Unos aplaudían; otros silbaban.', 'Mi tío vive en Rosario.'], 'La coma va antes de «pero», no después; y nunca entre sujeto y verbo.', 'analizar')],
'4': [
 TOK('[[oracion:Idea 1,Nexo,Idea 2]] Uní las ideas para mostrar una oposición. Sobra una ficha.', ['Practicamos toda la semana,', 'pero', 'perdimos el partido.', 'sino'], ['Practicamos toda la semana,', 'pero', 'perdimos el partido.'], 'Practicar y perder se oponen: «pero», con coma delante. «Sino» solo va después de una negación.'),
 MC('[[comparar]] ¿Qué versión expresa mejor las relaciones entre las ideas?', ['A: | «No fuimos al museo, sino al cine, | y volvimos tarde.»', 'B: | «No fuimos al museo y al cine | y volvimos tarde.»', 'C: | «No fuimos al museo, pero al cine, | o volvimos tarde.»'], 'A: | «No fuimos al museo, sino al cine, | y volvimos tarde.»', 'A corrige con «sino» y suma con «y». B no muestra la corrección y C usa nexos que no corresponden.', 'analizar'),
 FB('[[secuencia]] Revisá «Estudié mucho y me fue mal». La relación es de ___ → el nexo correcto es ___ → «Estudié mucho, pero me fue mal».', ['oposición', 'pero'], 'Estudiar mucho y que vaya mal se oponen: «pero», con coma delante.'),
 KWIA('Escribí una oración compuesta de dos o tres proposiciones sobre algo que te pasó esta semana. Usá un nexo que oponga o corrija y puntuala bien.', 'Por ejemplo: «Quería ir al club, pero llovió toda la tarde y me quedé leyendo.» Tiene que haber al menos dos verbos conjugados, un nexo adecuado a la relación y la coma delante de «pero» o «sino».', 'Respuesta posible: una oración con «pero» o «sino», bien puntuada.', 'aplicar', ayuda='Escribí una sola oración, de dos o tres proposiciones.')],
'5': [
 escape(NUM('Relámpago. ¿Cuántas proposiciones tiene «Sonó el timbre, salimos al patio y empezó el recreo»?', 3, 'Tres verbos conjugados: sonó, salimos y empezó.')),
 sopa(['NEXO', 'PROPOSICION', 'COMA', 'PERO', 'SINO', 'COPULATIVO'], 'Encontrá en la sopa de letras seis palabras de la oración compuesta.', 'Son las palabras clave de la misión.'),
 MEM('Relámpago. Uní cada oración con su forma de unión.', [('Llegó, saludó, se fue.', 'yuxtaposición con comas'), ('Llegó y saludó.', 'nexo copulativo'), ('Llegó, pero no saludó.', 'nexo adversativo'), ('¿Llegó o no llegó?', 'nexo disyuntivo')], 'Las proposiciones se unen con nexo o solo con un signo.', 'aplicar'),
 TF('Relámpago. En «Mi hermana, llegó tarde» la coma está bien puesta.', 'Falso', 'No va coma entre el sujeto y su verbo.', 'error')]}

EX4 = [
 [1, NUM('¿Cuántos verbos conjugados tiene «Queríamos salir a pasear, pero empezó a llover»?', 2, 'Queríamos y empezó. «Salir», «pasear» y «llover» no están conjugados.', 'aplicar')],
 [1, CLA('Ubicá cada oración según sea simple o compuesta.', ['Simple', 'Compuesta'], [('Mis vecinos piensan mudarse.', 0), ('Mis vecinos se mudan y nosotros nos quedamos.', 1), ('Tengo que terminar la tarea.', 0), ('Terminé la tarea; ahora leo.', 1)], 'Se cuentan solo los verbos conjugados.', 'aplicar')],
 [1, KW('Un compañero dice que «Quiero empezar a correr» es compuesta porque tiene tres verbos. Explicá si tiene razón.', [['no', 'simple'], ['conjugad*', 'quiero', 'uno solo', 'un solo']], 'No: solo «quiero» está conjugado. Para que sea compuesta hacen falta dos o más verbos conjugados.', 2, 'error')],
 [2, MC('¿Qué nexo completa «No vino el lunes, ___ el martes»?', ['sino', 'pero', 'aunque', 'o'], 'sino', 'Después de una negación que se corrige va «sino».', 'analizar')],
 [2, FB('Completá con el nexo correcto: «Compré tiza ___ hilo» y «¿Querés agua ___ otra bebida?».', ['e', 'u'], '«Y» pasa a «e» delante de «hi»; «o» pasa a «u» delante de «o».')],
 [2, ORD('Ordená las palabras para formar una oración compuesta con nexo adversativo.', ['Estaba nublado,', 'pero', 'igual', 'fuimos', 'a la playa.'], 'Primera proposición, coma, «pero» y la segunda proposición.', 'aplicar')],
 [2, MS('Marcá las oraciones con relación de suma.', ['No llamó ni escribió.', 'Llovía y hacía frío.', 'Estaba cansado, pero siguió.', '¿Venís o te quedás?'], ['No llamó ni escribió.', 'Llovía y hacía frío.'], '«Ni» y «y» son copulativos: suman ideas.', 'aplicar')],
 [3, SA('¿Qué signo conviene entre «No salgo» y «está lloviendo» para mostrar que la segunda explica la primera? Escribí su nombre.', ['dos puntos', 'los dos puntos'], 'Los dos puntos anuncian una explicación o una causa.', 'aplicar')],
 [3, TAP('Tocá la parte donde está la coma mal puesta.', ['La profesora de música,', 'trajo una guitarra', 'y nos enseñó una canción.'], 0, 'Separa el sujeto «la profesora de música» de su verbo «trajo».')],
 [3, TF('Las proposiciones yuxtapuestas se unen sin nexo, solo con un signo de puntuación.', 'Verdadero', 'En la yuxtaposición el signo hace el trabajo del nexo.', 'recordar')],
 [4, MC('¿Qué versión está mejor escrita?', ['Practiqué toda la tarde, pero no me salió la canción.', 'Practiqué toda la tarde pero, no me salió la canción.', 'Practiqué toda la tarde y no me salió la canción y me enojé y lo dejé.', 'Practiqué toda la tarde sino no me salió la canción.'], 'Practiqué toda la tarde, pero no me salió la canción.', 'La oposición se marca con «pero», con coma delante; sin cadenas de «y».', 'analizar')],
 [4, KW('Explicá por qué conviene decidir la relación entre las ideas antes de elegir el nexo.', [['relaci*', 'sentido', 'idea*'], ['nexo', 'sumar', 'oponer', 'corregir', 'elegir', 'pero', 'sino']], 'Porque cada nexo expresa una relación distinta: si primero se decide si las ideas se suman, se oponen o se corrigen, se elige el nexo que dice exactamente eso.', 2, 'analizar')],
 [4, NUM('Una alumna escribió una oración con estas proposiciones unidas por «y»: fuimos a la plaza · jugamos · comimos · volvimos · cenamos. ¿Cuántas proposiciones tiene?', 5, 'Cinco verbos conjugados: demasiadas para una sola oración; conviene dividirla.', 'analizar')]]

CAR4 = {
 '1': CARPETA(['¿Cómo se distingue una oración simple de una compuesta? Explicá por qué «Necesito empezar a estudiar» es simple.',
               '¿Qué es una proposición y qué partes tiene?',
               '«Los vecinos limpiaron la plaza, los chicos pintaron los bancos y la municipalidad puso luces nuevas.»\n\nSeparala en proposiciones, marcá el verbo conjugado y el sujeto de cada una, y señalá cómo están unidas.',
               'Escribí un párrafo de cinco o seis oraciones sobre una actividad que hayan hecho en familia. Incluí dos oraciones simples y dos compuestas, y subrayá los verbos conjugados de cada una.'],
              ['analizar', 'recordar', 'aplicar', 'aplicar'],
              ['Se cuentan los verbos conjugados: una tiene uno y la otra, dos o más. «Necesito empezar a estudiar» es simple porque solo «necesito» está conjugado.',
               'Es cada parte de una oración compuesta con su propio verbo conjugado; tiene su sujeto (escrito o tácito) y su predicado.',
               'P1: «Los vecinos limpiaron la plaza» (S: los vecinos). P2: «los chicos pintaron los bancos» (S: los chicos). P3: «la municipalidad puso luces nuevas» (S: la municipalidad). P1 y P2 van yuxtapuestas con coma; P3 se une con «y».',
               'Ejemplo posible: «El domingo fuimos al río. Mi papá armó el fuego y mi hermana preparó la ensalada…». Revisá: ¿hay dos oraciones simples y dos compuestas? ¿Subrayaste solo los verbos conjugados? ¿Cada proposición tiene su sujeto claro?'],
              ['pregunta', 'pregunta', 'gramatica', 'escritura']),
 '2': CARPETA(['¿Qué relación expresa cada clase de nexo coordinante? Dalo con un ejemplo de cada una.',
               '¿Cuál es la diferencia entre «pero», «sino» y «si no»?',
               'A: «Estudié mucho y me fue mal.»\nB: «Estudié mucho, pero me fue mal.»\nC: «No estudié mucho, sino lo justo.»\n\nCompará las tres oraciones. ¿Qué relación expresa cada nexo? ¿Cuál cuenta mejor lo que pasó en A y en B?',
               'Escribí un párrafo de cinco o seis oraciones sobre un plan que salió distinto de lo esperado. Usá al menos un nexo que sume, uno que oponga y uno que corrija, sin repetir.'],
              ['aplicar', 'aplicar', 'analizar', 'aplicar'],
              ['Copulativos (y, e, ni) suman: «Llovía y hacía frío». Disyuntivos (o, u) presentan opciones: «¿Venís o te quedás?». Adversativos (pero, sino) oponen: «Estaba cansado, pero siguió».',
               '«Pero» opone dos ideas que se mantienen; «sino» corrige una negación; «si no» son dos palabras: la condición «si» y la negación «no».',
               'A suma dos hechos y pierde el contraste; B opone el esfuerzo y el resultado, por eso cuenta mejor lo que pasó; C corrige lo negado con «sino».',
               'Ejemplo posible: «Queríamos ir a la costa y pasar el día en la playa. Pero el auto no arrancó. No fuimos a la playa, sino a la plaza del barrio…». Revisá: ¿hay un nexo de suma, uno de oposición y uno de corrección? ¿Pusiste coma antes de «pero» y «sino»?'],
              ['pregunta', 'pregunta', 'comparar', 'escritura']),
 '3': CARPETA(['¿Qué es la yuxtaposición y qué signos puede usar?',
               '¿Por qué no va coma entre el sujeto y el verbo? Dalo con un ejemplo correcto y uno incorrecto.',
               '«Mi abuela, cocina los domingos, los primos traen el postre, nosotros ponemos la mesa pero, nadie lava los platos.»\n\nRevisá la puntuación: decí qué comas sobran, qué signo cambiarías y escribí la oración corregida.',
               'Escribí un párrafo de cinco o seis oraciones que cuente una mañana apurada. Usá al menos una yuxtaposición con comas, una con punto y coma y una con dos puntos.'],
              ['recordar', 'analizar', 'aplicar', 'aplicar'],
              ['Es la unión de proposiciones sin nexo, solo con un signo: coma (acciones seguidas), punto y coma (pausa mayor entre ideas relacionadas) o dos puntos (explicación o consecuencia).',
               'Porque el sujeto y su verbo forman una unidad que no se separa. Correcto: «Mi tío vive en Rosario». Incorrecto: «Mi tío, vive en Rosario».',
               'Sobran «Mi abuela, cocina» y «pero, nadie». Conviene un punto y coma antes de «nosotros». Corregida: «Mi abuela cocina los domingos, los primos traen el postre; nosotros ponemos la mesa, pero nadie lava los platos.»',
               'Ejemplo posible: «Sonó el despertador, salté de la cama, me vestí a las apuradas. Mi hermano desayunaba tranquilo; yo no llegaba ni a tomar la leche…». Revisá: ¿usaste coma, punto y coma y dos puntos? ¿Hay alguna coma entre sujeto y verbo?'],
              ['pregunta', 'pregunta', 'revisar', 'escritura']),
 '4': CARPETA(['¿Por qué conviene decidir la relación entre las ideas antes de elegir el nexo?',
               '¿Qué problema tiene una oración con muchas proposiciones unidas por «y»? ¿Cómo se arregla?',
               'Ideas sueltas: queríamos hacer la feria en el patio · se largó a llover · el patio no tiene techo · la pasamos al gimnasio · vino mucha gente.\n\nOrganizá las ideas en dos o tres oraciones compuestas, con nexos y signos que muestren la relación entre ellas.',
               'Escribí un texto de seis a ocho oraciones que cuente cómo resolvieron un problema en tu escuela o en tu barrio. Combiná oraciones simples y compuestas, usá nexos variados y revisá la puntuación.'],
              ['analizar', 'analizar', 'aplicar', 'aplicar'],
              ['Porque cada nexo expresa una relación distinta; si primero se decide si las ideas se suman, se oponen o se corrigen, se elige el nexo que dice exactamente eso y no se abusa de «y».',
               'Se vuelve difícil de seguir y se pierden las relaciones entre las ideas. Se arregla dividiéndola en dos o tres oraciones y usando nexos y signos variados.',
               'Ejemplo: «Queríamos hacer la feria en el patio, pero se largó a llover. El patio no tiene techo: la pasamos al gimnasio, y vino mucha gente.»',
               'Ejemplo posible: «En el club se rompió la bomba de agua y no había forma de limpiar los vestuarios. No esperamos al municipio, sino que organizamos una colecta…». Revisá: ¿combinaste simples y compuestas? ¿Los nexos son variados? ¿Revisaste las comas?'],
              ['pregunta', 'pregunta', 'organizar', 'escritura'])}


def ajustes(act, ex, car, extra=None):
    def f(M):
        M['act'] = act; M['examen'] = ex
        for n, fn in car.items(): fn(M['niveles'].setdefault(n, {}))
        if extra: extra(M)
    return f

def m3_extra(M):
    M['practica'] = 'Actividades generales'; M['examen_titulo'] = 'Nivel jefe: el cuento realista'
def m4_extra(M):
    M['practica'] = 'Actividades generales'; M['examen_titulo'] = 'Nivel jefe: la oración compuesta'

solo = sys.argv[1:] or ['3', '4']
if '3' in solo: guardar('contenido/lengua-2/mision-3/mision-3.json', L3, ajustes=ajustes(ACT3, EX3, CAR3, m3_extra))
if '4' in solo: guardar('contenido/lengua-2/mision-4/mision-4.json', L4, ajustes=ajustes(ACT4, EX4, CAR4, m4_extra))
