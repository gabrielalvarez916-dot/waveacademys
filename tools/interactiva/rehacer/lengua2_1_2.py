# -*- coding: utf-8 -*-
# Lengua y Literatura II (Avanzado, Año 2) · Misiones 1 y 2: lección interactiva (reemplaza al PDF), 4 actividades por nivel, 4 generales, examen y carpeta nueva.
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

# =====================================================================================================
# MISIÓN 1 · REPASO DE LA ORACIÓN SIMPLE
# =====================================================================================================
L1 = {}
L1['1'] = {'temas': [
 T('El verbo conjugado y el sujeto tácito',
   m('conjugador', verbos=['caminar', 'temer', 'escribir'], tiempos=['presente', 'pretérito perfecto simple', 'pretérito imperfecto', 'futuro']),
   mx('Tocá el verbo conjugado de cada oración.', '[[Al final del pasillo|0]] [[apareció|1]] [[una sombra|0]] [[enorme|0]].', '[[Mis primos|0]] [[viajarán|1]] [[a Córdoba|0]] [[en el verano|0]].', '[[Esa tarde|0]] [[nadie|0]] [[contestaba|1]] [[el teléfono|0]] [[de la casa|0]].', '[[Corrimos|1]] [[hasta la esquina|0]] [[sin parar|0]].'),
   ('Verbo conjugado', 'El verbo conjugado es la palabra que cambia de forma según la persona, el número y el tiempo, y es el núcleo de toda oración bimembre.'),
   'Para encontrarlo conviene cambiar el tiempo de la oración: la palabra que cambia de forma es el verbo. Su terminación, la desinencia, indica la persona que realiza la acción. Por eso, cuando el sujeto no está escrito, el verbo alcanza para saber quién es: ese sujeto se llama tácito o desinencial.',
   ['«Corrimos» → «correremos»: cambia, es el verbo.', '«Corrimos hasta la esquina»: sujeto tácito, nosotros.', 'La persona del sujeto y la del verbo siempre coinciden.']),
 T('Sujeto y predicado',
   ora(([['Al final del pasillo', 'P', 'Empieza el <b>predicado</b>: no siempre va después del sujeto.'], ['apareció', 'P', 'El verbo conjugado.'], ['una sombra enorme', 'S', 'Pregunta: ¿qué apareció? Una sombra enorme. Ese es el <b>sujeto</b>.']], 'El sujeto puede ir al final: se busca preguntando al verbo.'),
       ([['Los chicos del tercer piso', 'S', '¿Quiénes juegan? Los chicos del tercer piso: <b>sujeto</b>.'], ['juegan al vóley en la terraza', 'P', 'El resto es el <b>predicado</b>.']], 'Si cambiamos el sujeto a singular, el verbo también cambia: concordancia.')),
   etiq('Tocá una etiqueta y después la parte de la oración. Ojo con el orden.', '[[Me asustó|Predicado]] [[el ruido de la ventana|Sujeto]]', '[[Por la avenida|Predicado]] [[pasaban|Predicado]] [[los camiones del puerto|Sujeto]]', '[[La biblioteca del barrio|Sujeto]] [[cierra a las ocho|Predicado]]'),
   ('Sujeto', 'El sujeto es la parte de la oración que concuerda en persona y número con el verbo conjugado; el predicado es todo lo demás, que contiene al verbo.'),
   'Para encontrar el sujeto no sirve buscar lo que está primero: hay que preguntarle al verbo quién o qué realiza la acción y comprobar la concordancia. Si al pasar esa parte al plural el verbo también tiene que cambiar, esa parte es el sujeto. Así se resuelven las oraciones con el sujeto al final o en el medio.',
   ['¿Qué apareció? Una sombra → sujeto.', 'Prueba: «aparecieron unas sombras»: el verbo cambia.', 'El predicado puede quedar partido en dos lugares.']),
 T('Núcleo, modificadores y aposición',
   colores(('Sujeto 1', '{{Las|MD}} {{ventanas|N}} {{viejas|MD}} {{del caserón|MI}} golpeaban con el viento.'),
           ('Sujeto 2', '{{Ramón|N}}, {{el cuidador del parque|aposición}}, cerró el portón temprano.'),
           ('Sujeto 3', '{{Un|MD}} {{perro|N}} {{sin collar|MI}} {{y|nexo}} {{dos|MD}} {{gatos|N}} dormían en la entrada.')),
   anal('Analizá el sujeto: llevá cada etiqueta a su palabra o grupo.', ([['Aquella', 'MD'], ['noche', 'N'], ['de tormenta', 'MI']], None), ([['Mi', 'MD'], ['abuela', 'N'], ['la mejor cocinera del pueblo', 'aposición']], ['MI']), ([['Los', 'MD'], ['cuadernos', 'N'], ['nuevos', 'MD'], ['de Lucía', 'MI']], None)),
   ('Construcción sustantiva', 'El sujeto se organiza alrededor de un núcleo, que es un sustantivo o pronombre, y puede llevar modificadores directos, indirectos y aposición.'),
   'El modificador directo se une al núcleo sin ninguna palabra que lo enlace: artículos y adjetivos. El indirecto empieza con una preposición, como «de», «con» o «sin». La aposición es otro sustantivo que nombra lo mismo que el núcleo y suele ir entre comas. Si hay dos núcleos unidos por «y», el sujeto es compuesto.',
   ['MD: «las», «viejas» → pegados al núcleo.', 'MI: «del caserón» → empieza con preposición.', 'Sujeto compuesto: «un perro y dos gatos».'])],
 'recuerda': [
  R('Verbo conjugado', 'Es la palabra que cambia de forma con la persona, el número y el tiempo, y es el núcleo del predicado.', '«apareció» → «aparecerá»'),
  R('Sujeto tácito', 'Es el sujeto que no está escrito, pero se reconoce por la persona que indica la desinencia del verbo.', '«Corrimos»: nosotros'),
  R('Sujeto', 'Es la parte que concuerda con el verbo en persona y número, esté al principio, en el medio o al final.', '«Me asustó el ruido»: sujeto «el ruido»'),
  R('Modificadores', 'El directo se une al núcleo sin nexo y el indirecto empieza con una preposición.', '«las ventanas del caserón»: MD y MI'),
  R('Aposición', 'Es un sustantivo que nombra lo mismo que el núcleo, y suele ir entre comas junto a él.', '«Ramón, el cuidador del parque,»')]}

L1['2'] = {'temas': [
 T('El objeto directo',
   colores(('Ejemplo 1', 'El guardaparques {{encontró|NV}} {{un zorro herido|OD}} junto al arroyo.'),
           ('Ejemplo 2', 'Mi hermana {{escribió|NV}} {{tres cartas|OD}} esa semana.'),
           ('Ejemplo 3', 'Los vecinos {{saludaron|NV}} {{a la nueva maestra|OD}}.')),
   m('transformar_x', consigna='Reemplazá el objeto directo por el pronombre que corresponde.', items=[
     {'cons': 'Cambiá «la bicicleta» por un pronombre.', 'texto': 'Pablo arregló la bicicleta.', 'pide': ['la arregló'], 'prohibe': ['bicicleta'], 'modelo': 'Pablo la arregló.', 'ayuda': 'Femenino singular: «la».', 'bien': '¡Bien! «la bicicleta» era el OD.'},
     {'cons': 'Cambiá «los libros» por un pronombre.', 'texto': 'Devolví los libros a la biblioteca.', 'pide': ['los devolví'], 'prohibe': ['libros'], 'modelo': 'Los devolví a la biblioteca.', 'ayuda': 'Masculino plural: «los».', 'bien': '¡Bien! «los libros» era el OD.'},
     {'cons': 'Cambiá «a mi primo» por un pronombre.', 'texto': 'Esperamos a mi primo en la terminal.', 'pide': ['lo esperamos'], 'prohibe': ['primo'], 'modelo': 'Lo esperamos en la terminal.', 'ayuda': 'Aunque lleve «a», es OD: se reemplaza por «lo».', 'bien': '¡Bien! «a mi primo» era el OD.'}]),
   ('Objeto directo', 'El objeto directo es el complemento que completa el significado del verbo nombrando aquello sobre lo que recae directamente la acción.'),
   'La prueba más segura es reemplazarlo por los pronombres «lo», «la», «los» o «las»: si la oración sigue teniendo sentido, esa parte es el objeto directo. Cuando nombra a una persona, lleva delante la preposición «a», pero sigue siendo objeto directo. No todos los verbos lo tienen: «dormir» o «llegar» no lo necesitan.',
   ['«Encontró un zorro» → «lo encontró».', '«Saludaron a la maestra» → «la saludaron».', 'Error típico: creer que con «a» siempre es OI.']),
 T('El objeto indirecto',
   ora(([['La directora', 'S', 'Sujeto.'], ['les entregó los diplomas a los egresados', 'P', 'Predicado verbal.', [['les', 'OI'], ['entregó', 'NV'], ['los diplomas', 'OD'], ['a los egresados', 'OI']]]], '«Les» y «a los egresados» nombran a los mismos destinatarios: es frecuente que el OI aparezca dos veces.'),
       ([['Tomás', 'S', 'Sujeto.'], ['le prestó su campera a Joaquín', 'P', 'Predicado verbal.', [['le', 'OI'], ['prestó', 'NV'], ['su campera', 'OD'], ['a Joaquín', 'OI']]]], 'OD: lo prestado. OI: quien lo recibe.')),
   m('completar_banco_x', consigna='Llevá cada pronombre al hueco que le corresponde.', items=[
     {'texto': 'Mi tío [[le]] regaló un libro a mi hermana. A ella [[le]] encantó.', 'extra': ['lo', 'la']},
     {'texto': 'El cartero [[les]] dejó un paquete a los vecinos. Ellos [[lo]] abrieron enseguida.', 'extra': ['la', 'le']},
     {'texto': 'A los chicos [[les]] contamos un cuento de miedo. [[Lo]] escucharon en silencio.', 'extra': ['Las', 'le']}]),
   ('Objeto indirecto', 'El objeto indirecto nombra a la persona o cosa que recibe el beneficio o el daño de la acción, y se reemplaza por los pronombres «le» o «les».'),
   'Suele empezar con la preposición «a» o «para» y responde a las preguntas a quién o para quién se hace algo. En el español de todos los días aparece muchas veces duplicado: el pronombre «le» y el grupo con «a» se refieren a lo mismo, y los dos son objeto indirecto. Puede haber OI sin que haya OD.',
   ['«Le prestó su campera a Joaquín»: OI «le» y «a Joaquín».', 'OI → «le» o «les»; OD → «lo», «la», «los», «las».', '«A Lucía le duele la cabeza»: OI sin OD.']),
 T('Distinguir el objeto directo del indirecto',
   tabla('Dos pruebas para decidir', ['Oración', 'Prueba con pronombre', 'Es…'], [['Llamé a Sofía.', 'La llamé.', 'OD'], ['Le escribí a Sofía.', 'Le escribí.', 'OI'], ['Ayudamos a los abuelos.', 'Los ayudamos.', 'OD'], ['Les compramos flores a los abuelos.', 'Les compramos flores.', 'OI (y «flores», OD)']], 'Los dos pueden empezar con «a»: lo que decide es el pronombre que acepta.'),
   clas('¿El grupo subrayado es objeto directo u objeto indirecto?', ['Objeto directo', 'Objeto indirecto'], [['Visitamos a nuestra tía.', 0], ['Le mandamos fotos a nuestra tía.', 1], ['Encontré las llaves.', 0], ['Le devolví las llaves al portero.', 1], ['Invitaron a todo el curso.', 0], ['Les explicaron el juego a los chicos.', 1]]),
   ('Pronombre que acepta', 'Para distinguir los dos objetos se reemplaza el grupo por un pronombre: si acepta «lo» o «la» es directo, y si acepta «le» es indirecto.'),
   'La preposición «a» confunde, porque puede encabezar tanto un objeto directo de persona como un objeto indirecto. Por eso no alcanza con mirar cómo empieza el grupo. Otra pista ayuda: cuando la oración ya tiene un objeto directo de cosa, el grupo de persona con «a» casi siempre es el indirecto.',
   ['«Llamé a Sofía» → «la llamé»: OD.', '«Le escribí a Sofía»: OI.', 'Si ya hay OD de cosa, la persona suele ser OI.'])],
 'recuerda': [
  R('Objeto directo', 'Completa al verbo nombrando aquello sobre lo que recae la acción y se reemplaza por lo, la, los o las.', '«Encontró un zorro» → «lo encontró»'),
  R('OD de persona', 'Cuando el objeto directo nombra a una persona lleva la preposición «a» delante, pero sigue siendo directo.', '«Saludaron a la maestra» → «la saludaron»'),
  R('Objeto indirecto', 'Nombra a quien recibe el beneficio o el daño de la acción y se reemplaza por le o les.', '«Le prestó su campera a Joaquín»'),
  R('Duplicación', 'Es frecuente que el objeto indirecto aparezca dos veces, como pronombre y como grupo con «a».', '«Les entregó los diplomas a los egresados»'),
  R('Prueba del pronombre', 'Para distinguir los objetos se usa el pronombre que acepta cada grupo, no la preposición con que empieza.', '«a Sofía»: «la llamé» (OD) · «le escribí» (OI)')]}

L1['3'] = {'temas': [
 T('Los circunstanciales y sus clases',
   colores(('Ejemplo 1', 'Los pescadores salieron {{de madrugada|tiempo}} {{desde el muelle|lugar}} {{en silencio|modo}}.'),
           ('Ejemplo 2', 'Cancelaron el partido {{por la lluvia|causa}} {{sin aviso|modo}}.'),
           ('Ejemplo 3', 'Viajó {{a Mendoza|lugar}} {{con su abuelo|compañía}} {{en tren|instrumento}}.')),
   etiq('Tocá una etiqueta y después el circunstancial que le corresponde.', 'Mañana [[a la tarde|C. de tiempo]] jugamos [[en el club|C. de lugar]] [[con mis primos|C. de compañía]].', 'Cortó el pan [[con un cuchillo|C. de instrumento]] [[cuidadosamente|C. de modo]].', 'No vino [[por la tormenta|C. de causa]] [[ayer|C. de tiempo]].'),
   ('Circunstancial', 'El circunstancial es el complemento del verbo que agrega una circunstancia de la acción, como el tiempo, el lugar, el modo, la causa, la compañía o el instrumento.'),
   'Su clase se reconoce por la pregunta que le responde al verbo: cuándo, dónde, cómo, por qué, con quién o con qué. Puede ser un adverbio, como «ayer» o «rápido», o un grupo encabezado por una preposición, como «en el club». Una misma oración puede tener varios circunstanciales.',
   ['¿Cuándo? «de madrugada»: tiempo.', '¿Por qué? «por la lluvia»: causa.', '¿Con qué? «en tren», «con un cuchillo»: instrumento.']),
 T('Circunstanciales que se mueven',
   transf('Oración', ('Mover', 'Todas las tardes Mariana riega las plantas del balcón.', 'Una oración con un circunstancial de tiempo al principio.',
      [('Mariana riega las plantas del balcón {{todas las tardes}}.', 'El circunstancial se puede pasar al final y el sentido no cambia.'),
       ('Mariana, {{todas las tardes}}, riega las plantas del balcón.', 'También puede ir en el medio, entre comas.'),
       ('Mariana riega las plantas del balcón.', 'Si se borra, la oración sigue completa: el circunstancial agrega información, no es indispensable.')],
      'Los circunstanciales se mueven y se pueden borrar; los objetos no.')),
   m('armar_x', consigna='Armá la oración empezando por el circunstancial que se indica.', items=[
     {'cons': 'Empezá por el circunstancial de tiempo.', 'piezas': ['Después de la cena', 'los chicos', 'miraron', 'una película'], 'extra': []},
     {'cons': 'Empezá por el circunstancial de lugar.', 'piezas': ['En el fondo del cajón', 'encontré', 'una foto vieja']},
     {'cons': 'Empezá por el circunstancial de causa.', 'piezas': ['Por el frío', 'cerraron', 'la pileta', 'temprano']}]),
   ('Movilidad', 'Los circunstanciales tienen movilidad: pueden cambiar de lugar dentro de la oración y hasta borrarse sin que la oración quede incompleta.'),
   'Esa libertad sirve para escribir mejor, porque permite destacar una circunstancia poniéndola al principio o evitar que dos complementos largos queden juntos. Cuando el circunstancial va al principio y es largo, conviene separarlo con una coma. También es una prueba de análisis: lo que se puede mover y borrar suele ser circunstancial.',
   ['«Todas las tardes Mariana riega…» = «Mariana riega… todas las tardes».', 'Si se borra, la oración sigue completa.', 'Al principio y largo: va seguido de coma.']),
 T('¿Circunstancial u objeto?',
   revis(('Análisis de Leo', '«Leyó toda la noche» y «Leyó toda la novela»: en las dos, Leo marcó «toda la…» como circunstancial de tiempo.',
      [('¿Se puede reemplazar por «la»?', False, '«La leyó» funciona solo con «toda la novela»: esa es OD.'), ('¿Responde a ¿cuándo? o ¿cuánto tiempo?', True, '«Toda la noche» responde ¿cuánto tiempo?: es circunstancial.'), ('¿Se puede mover sin cambiar el sentido?', True, '«Toda la noche leyó» funciona; «toda la novela» depende del verbo.')],
      '«Leyó [toda la noche: C. de tiempo]». «Leyó [toda la novela: OD]».')),
   eleg('Elegí la función del grupo marcado.', [
     ('Vive en Salta. → «en Salta»', ['Circunstancial de lugar', 'Objeto directo', 'Objeto indirecto'], 'Responde ¿dónde? y no se reemplaza por «lo».'),
     ('Esperamos dos horas. → «dos horas»', ['Circunstancial de tiempo', 'Objeto directo', 'Sujeto'], '¿Cuánto tiempo esperamos? No se dice «las esperamos».'),
     ('Esperamos el colectivo. → «el colectivo»', ['Objeto directo', 'Circunstancial de tiempo', 'Circunstancial de lugar'], '«Lo esperamos».'),
     ('Le compré un regalo a Ana con mis ahorros. → «con mis ahorros»', ['Circunstancial de instrumento', 'Objeto indirecto', 'Objeto directo'], 'Responde ¿con qué?')]),
   ('No confundir', 'Un grupo sin preposición que expresa tiempo o medida puede parecer objeto directo, pero si no acepta los pronombres «lo» o «la», es circunstancial.'),
   'Las pruebas se combinan: el objeto directo se reemplaza por «lo», «la», «los» o «las» y suele ser necesario para que el verbo tenga sentido completo; el circunstancial responde preguntas de circunstancia, se mueve con libertad y se puede borrar. Si una prueba deja dudas, se aplica la otra.',
   ['«Leyó toda la novela» → «la leyó»: OD.', '«Leyó toda la noche»: C. de tiempo.', 'Dos pruebas: pronombre y movilidad.'])],
 'recuerda': [
  R('Circunstancial', 'Es el complemento que agrega una circunstancia de la acción del verbo y se clasifica por la pregunta que responde.', '¿dónde? «en el club»: lugar'),
  R('Clases', 'Los más frecuentes son de tiempo, lugar, modo, causa, compañía e instrumento, y puede haber varios juntos.', '«de madrugada», «por la lluvia», «en tren»'),
  R('Movilidad', 'Los circunstanciales pueden cambiar de lugar en la oración y borrarse sin dejarla incompleta.', '«Todas las tardes riega…» / «Riega… todas las tardes»'),
  R('Coma', 'Cuando un circunstancial largo va al principio de la oración, conviene separarlo del resto con una coma.', '«Después de la cena, los chicos…»'),
  R('Circunstancial u objeto', 'Si el grupo no acepta «lo» o «la» y expresa tiempo o medida, es circunstancial y no objeto directo.', '«Leyó toda la noche»: C. de tiempo')]}

L1['4'] = {'temas': [
 T('Los pasos del análisis',
   ora(([['El viejo farolero del pueblo', 'S', 'Pasos 1 y 2: el verbo es «encendía»; ¿quién encendía? El viejo farolero del pueblo: sujeto.', [['El', 'MD'], ['viejo', 'MD'], ['farolero', 'N'], ['del pueblo', 'MI']]], ['encendía las lámparas de la plaza cada noche', 'P', 'Paso 3: el resto es el predicado.', [['encendía', 'NV'], ['las lámparas de la plaza', 'OD'], ['cada noche', 'C. de tiempo']]]], 'Paso 4: «las lámparas» → «las encendía»: OD. «Cada noche» responde ¿cuándo?: circunstancial.'),
       ([['Nos', 'P', 'Pronombre de objeto: va en el predicado.'], ['contó', 'P', 'Verbo conjugado.'], ['la abuela', 'S', '¿Quién contó? La abuela: sujeto, en el medio.'], ['una historia de fantasmas en la cocina', 'P', 'Más predicado.', [['nos', 'OI'], ['contó', 'NV'], ['una historia de fantasmas', 'OD'], ['en la cocina', 'C. de lugar']]]], 'El sujeto puede quedar en el medio y partir el predicado en dos.')),
   anal('Analizá la oración completa: llevá cada etiqueta a su bloque.', ([['Mi', 'MD'], ['vecino', 'N'], ['arregló', 'NV'], ['el techo', 'OD'], ['el sábado', 'C. de tiempo']], None), ([['Los', 'MD'], ['bomberos', 'N'], ['rescataron', 'NV'], ['a un gato', 'OD'], ['con una escalera', 'C. de instrumento']], ['OI']), ([['La', 'MD'], ['profesora', 'N'], ['les', 'OI'], ['devolvió', 'NV'], ['las pruebas', 'OD']], ['MI'])),
   ('Orden del análisis', 'Analizar una oración simple es seguir siempre el mismo orden: encontrar el verbo, buscar el sujeto con la concordancia, separar el predicado y analizar cada parte.'),
   'Empezar por el verbo evita los errores más comunes, porque todo lo demás se define en relación con él. Después se analiza la estructura interna del sujeto, con su núcleo y sus modificadores, y la del predicado, con el núcleo verbal, los objetos y los circunstanciales. Cada decisión se comprueba con una prueba.',
   ['1. Verbo conjugado. 2. Sujeto por concordancia.', '3. Predicado: todo lo que no es sujeto.', '4. Funciones, cada una con su prueba.']),
 T('El sujeto que no parece: verbos como «gustar»',
   marcar('Oración', ('Gustar', 'A mí {{me|OI: a quien le pasa}} {{gustan|Verbo en plural}} {{las películas de terror|Sujeto: lo que gusta, concuerda con «gustan»}}.', 'El sujeto es lo que gusta, no la persona.'),
          ('Doler', 'A Martín {{le|OI: a quien le duele}} {{duelen|Verbo en plural}} {{las rodillas|Sujeto: concuerda con «duelen»}}.', 'La persona es objeto indirecto.'),
          ('Faltar', '{{Nos|OI}} {{faltan|Verbo en plural}} {{dos jugadores|Sujeto}} para el partido.', 'Prueba: «nos falta un jugador» → el verbo cambia.')),
   compl('Elegí la forma del verbo que concuerda con el sujeto.', 'A mis abuelos les [[encantan/encanta]] los boleros. A mí me [[gusta/gustan]] el helado de dulce de leche.', 'Nos [[sobraron/sobró]] tres entradas. A Paula le [[duelen/duele]] los pies.', 'Te [[preocupa/preocupan]] la prueba de mañana. Les [[molestan/molesta]] los ruidos de la obra.'),
   ('Sujeto pospuesto', 'Con verbos como «gustar», «encantar», «doler» o «faltar», el sujeto es lo que gusta, duele o falta, y la persona que lo siente es el objeto indirecto.'),
   'Por eso el verbo concuerda con la cosa y no con la persona: se dice «me gustan las películas» y no «me gusto». Estas oraciones suelen tener el sujeto al final, lo que vuelve indispensable la prueba de concordancia: se cambia el número de la cosa y se mira si el verbo cambia con ella.',
   ['«Me gustan las películas»: sujeto «las películas».', 'La persona («me», «a mí») es OI.', 'Error típico: «a mí me gustan» con sujeto «yo».']),
 T('Revisar un análisis',
   revis(('Análisis de Ana', '«En la feria, Lucas les vendió tortas a los turistas.» Ana marcó: sujeto «En la feria»; NV «vendió»; OD «tortas»; OI «les» y «a los turistas».',
      [('¿El sujeto concuerda con el verbo?', False, '«En la feria» no concuerda: ¿quién vendió? Lucas.'), ('¿El OD acepta «las»?', True, '«Las vendió»: «tortas» es OD.'), ('¿El OI acepta «les»?', True, '«Les» y «a los turistas» son OI.'), ('¿Quedó algún grupo sin función?', False, '«En la feria» es circunstancial de lugar.')],
      'S: «Lucas». P: «En la feria … les vendió tortas a los turistas»: C. de lugar, OI, NV, OD, OI.')),
   mx('Tocá el bloque que está mal analizado.', '[[S: Las hojas secas|0]] [[NV: cubrían|0]] [[OD: el patio|0]] [[OI: durante el otoño|1]]', '[[S: Me|1]] [[NV: encantan|0]] [[S: las tormentas|0]]', '[[C. de lugar: En el río|0]] [[NV: pescamos|0]] [[C. de tiempo: tres truchas|1]]'),
   ('Revisar', 'Revisar un análisis es volver sobre cada función marcada y comprobarla con su prueba, para detectar los errores antes de darlo por terminado.'),
   'Los errores más frecuentes tienen pruebas sencillas: un sujeto que no concuerda con el verbo, un objeto que no acepta el pronombre que le corresponde o un grupo al que nadie le asignó función. Revisar con una lista ordenada evita depender de la intuición y permite explicar por qué cada parte es lo que es.',
   ['¿Concuerda el sujeto con el verbo?', '¿Cada objeto acepta su pronombre?', '¿Todo grupo tiene función?'])],
 'recuerda': [
  R('Empezar por el verbo', 'El análisis comienza siempre por el verbo conjugado, porque todas las funciones se definen en relación con él.', 'en «El farolero encendía las lámparas», primero «encendía»'),
  R('Estructura completa', 'Se analiza el sujeto con su núcleo y modificadores, y el predicado con el núcleo verbal y sus complementos.', 'NV + OD + C. de tiempo'),
  R('Verbos como gustar', 'El sujeto es lo que gusta, duele o falta, y la persona que lo siente funciona como objeto indirecto.', '«Me gustan las películas»'),
  R('Concordancia', 'Cambiar el número de un grupo y ver si el verbo cambia con él es la prueba para confirmar el sujeto.', '«nos falta un jugador» / «nos faltan dos»'),
  R('Revisar', 'Cada función marcada se comprueba con su prueba y ningún grupo de la oración puede quedar sin función.', '«En la feria»: C. de lugar')]}

def TOK(p, fichas, sol, e, n='aplicar'): return Q('tokens', p, {'fichas': mez(fichas)}, {'soluciones': [sol]}, e, n)

ACT1 = {
'1': [
 TOK('[[oracion:Sujeto,Verbo,Resto del predicado]] Armá una oración en la que el sujeto concuerde con el verbo. Sobra una ficha.', ['Los perros del refugio', 'ladraban', 'ladraba', 'toda la noche'], ['Los perros del refugio', 'ladraban', 'toda la noche'], '«Los perros» es plural: el verbo también tiene que ir en plural, «ladraban».'),
 TAP('[[error]] Iván buscó el sujeto de «Ayer llegaron las cartas de mi tía». Tocá la línea que tiene el error.', ['El verbo conjugado es «llegaron»', 'Pregunto: ¿qué llegó?', 'Como «Ayer» está primero, el sujeto es «Ayer»', 'El predicado es el resto'], 2, 'El sujeto no es lo que está primero: es lo que concuerda con el verbo. «Llegaron las cartas de mi tía»: sujeto «las cartas de mi tía».'),
 CLA('[[esquema]] Ubicá cada grupo del sujeto «La casa vieja de mis abuelos, un caserón de piedra,» en su función.', ['Núcleo', 'Modificador directo', 'Modificador indirecto', 'Aposición'], [('casa', 0), ('La', 1), ('vieja', 1), ('de mis abuelos', 2), ('un caserón de piedra', 3)], 'El núcleo es el sustantivo central; «la» y «vieja» se unen sin nexo; «de mis abuelos» empieza con preposición; la aposición nombra lo mismo, entre comas.'),
 MC('¿Cuál es el sujeto de «Viajaremos a Bariloche en julio»?', ['Tácito: nosotros', 'Bariloche', 'En julio', 'No tiene sujeto'], 'Tácito: nosotros', 'La desinencia de «viajaremos» indica primera persona del plural: el sujeto es tácito, nosotros.', 'analizar')],
'2': [
 MEM('Uní cada oración con su forma con pronombre.', [('Vi a tus hermanas en el centro.', 'Las vi en el centro.'), ('Le mandé un audio a Juli.', 'Se lo mandé.'), ('Compraron el pan temprano.', 'Lo compraron temprano.'), ('Les explicamos el juego a los nenes.', 'Se lo explicamos.')], 'OD: lo, la, los, las. OI: le, les, que se convierte en «se» cuando va junto a otro pronombre.', 'analizar'),
 MC('[[comparar]] ¿Quién analizó bien «Le regalé un libro a mi hermano»?', ['Sol: | OD «un libro» · OI «le» y «a mi hermano» | prueba: «se lo regalé»', 'Fede: | OD «a mi hermano» · OI «un libro» | prueba: «lo regalé»', 'Bauti: | OD «le» · OI «un libro» | prueba: «le regalé»'], 'Sol: | OD «un libro» · OI «le» y «a mi hermano» | prueba: «se lo regalé»', '«Un libro» acepta «lo»: es OD. «A mi hermano» acepta «le»: es OI, duplicado en «le».', 'error'),
 FB('[[secuencia]] Analizá «Esperamos a Lucía en la puerta». Verbo: esperamos → ¿se dice «la esperamos»? sí → «a Lucía» es objeto ___ → «en la puerta» responde ¿dónde?: circunstancial de ___', [['directo', 'OD'], ['lugar']], 'Aunque lleva «a», acepta «la»: es objeto directo. «En la puerta» responde ¿dónde?'),
 NUM('¿Cuántos objetos indirectos (contando los dos, si está duplicado) hay en «A mis abuelos les llevamos empanadas»?', 2, '«A mis abuelos» y «les» nombran a los mismos destinatarios: los dos son objeto indirecto.', 'analizar')],
'3': [
 UNI('[[causas]] Uní cada pregunta con el circunstancial que la responde.', [('¿Cuándo?', 'al amanecer'), ('¿Dónde?', 'bajo el puente'), ('¿Con qué?', 'con una linterna'), ('¿Por qué?', 'por el apagón')], 'Cada clase de circunstancial responde una pregunta distinta al verbo.', 'recordar'),
 TOK('[[oracion:Circunstancial de tiempo,Sujeto,Verbo,Objeto directo]] Armá la oración destacando el tiempo al principio. Sobra una ficha.', ['Antes del amanecer,', 'los pescadores', 'revisaron', 'las redes', 'ellos revisó'], ['Antes del amanecer,', 'los pescadores', 'revisaron', 'las redes'], 'El circunstancial va primero y con coma; después, sujeto, verbo y objeto directo.'),
 TAP('[[error]] Mora analizó «Esperé dos horas en la guardia». Tocá la línea que tiene el error.', ['Verbo conjugado: «esperé»', 'Sujeto tácito: yo', '«Dos horas»: objeto directo', '«En la guardia»: circunstancial de lugar'], 2, '«Dos horas» no acepta «las»: no se dice «las esperé». Responde ¿cuánto tiempo?: es circunstancial de tiempo.'),
 CLA('Ubicá cada grupo marcado según su función.', ['Objeto directo', 'Circunstancial'], [('Leímos «toda la novela».', 0), ('Leímos «toda la tarde».', 1), ('Cruzamos «el río».', 0), ('Caminamos «tres kilómetros».', 1), ('Visitamos «a la abuela».', 0), ('Nos visitó «el domingo».', 1)], 'El objeto directo acepta lo, la, los o las. Los grupos de tiempo o medida que no lo aceptan son circunstanciales.', 'analizar')],
'4': [
 ORD('[[etapas]] Ordená los pasos para analizar «Anoche nos cocinó un guiso la tía Marta».', ['Buscar el verbo conjugado: «cocinó»', 'Buscar el sujeto con la concordancia: «la tía Marta»', 'Separar el predicado: todo lo demás', 'Asignar funciones: «anoche» C. de tiempo, «nos» OI, «un guiso» OD'], 'Siempre se empieza por el verbo, que define todo lo demás.', 'aplicar'),
 MC('[[comparar]] ¿Quién reconoció bien el sujeto de «A Tomás le encantan los dibujos animados»?', ['Lara: | sujeto «los dibujos animados» | concuerda con «encantan»', 'Pía: | sujeto «Tomás» | es quien siente', 'Gael: | sujeto tácito «él» | no está escrito'], 'Lara: | sujeto «los dibujos animados» | concuerda con «encantan»', 'Con «encantar», el sujeto es lo que encanta. Tomás, que lo siente, es objeto indirecto.', 'error'),
 SA('¿Cuál es el núcleo del sujeto en «Me duelen mucho las muelas de atrás»? Escribí una palabra.', ['muelas'], '«Las muelas de atrás» es el sujeto, porque concuerda con «duelen»; su núcleo es «muelas».', 'analizar'),
 FB('[[secuencia]] Revisá el análisis de «En el recreo, Juan les prestó la pelota a los de primero». Sujeto: Juan → OD: la ___ (acepta «la») → OI: les y a los de ___ → «En el recreo»: circunstancial de tiempo', ['pelota', 'primero'], 'Cada función se comprueba con su prueba: «la prestó» (OD), «les prestó» (OI), «¿cuándo?» (circunstancial).')],
'5': [
 escape(MC('Relámpago. ¿Cuál es el sujeto de «Por la ventana entraba un viento helado»?', ['un viento helado', 'Por la ventana', 'entraba'], 'un viento helado', '¿Qué entraba? Un viento helado: concuerda con el verbo.')),
 crucigrama([('SUJETO', 'Concuerda con el verbo en persona y número'), ('TACITO', 'Sujeto que no está escrito'), ('APOSICION', 'Sustantivo que nombra lo mismo que el núcleo, entre comas'), ('DIRECTO', 'Objeto que se reemplaza por lo, la, los o las'), ('INDIRECTO', 'Objeto que se reemplaza por le o les'), ('CIRCUNSTANCIAL', 'Complemento que dice cuándo, dónde o cómo')], 'Completá el crucigrama de la oración simple.', 'Son las funciones repasadas en la misión.', 'recordar'),
 MEM('Relámpago. Uní cada grupo de «Ayer le dejé una nota a mi vecina en la puerta» con su función.', [('le', 'objeto indirecto'), ('una nota', 'objeto directo'), ('en la puerta', 'circunstancial de lugar'), ('Ayer', 'circunstancial de tiempo')], '«Le» y «a mi vecina» son OI; «una nota» acepta «la»; «ayer» y «en la puerta» son circunstanciales.', 'aplicar'),
 TF('Relámpago. En «Me gustan las tortas», el sujeto es «me».', 'Falso', 'El sujeto es «las tortas», que concuerda con «gustan». «Me» es objeto indirecto.', 'error')]}

EX1 = [
 [1, SA('Escribí el sujeto de «Desde el balcón miraban el desfile mis tíos de Rosario».', ['mis tíos de Rosario'], '¿Quiénes miraban? Mis tíos de Rosario: concuerda con «miraban».')],
 [1, CLA('Ubicá cada palabra o grupo del sujeto «Lola, mi perra salchicha,» en su función.', ['Núcleo', 'Aposición'], [('Lola', 0), ('mi perra salchicha', 1)], 'La aposición nombra lo mismo que el núcleo y va entre comas.', 'aplicar')],
 [1, MC('¿Qué oración tiene sujeto tácito?', ['Llegamos tarde al cine.', 'Mi hermano llegó tarde.', 'Llegaron tarde los invitados.', 'El tren llegó tarde.'], 'Llegamos tarde al cine.', 'En «llegamos» el sujeto no está escrito: la desinencia indica «nosotros».', 'analizar')],
 [2, ORD('Ordená las palabras para obtener la oración con el objeto directo reemplazado por un pronombre: «Ayer vi a tus primas en el parque».', ['Ayer', 'las', 'vi', 'en el parque'], '«A tus primas» es OD femenino plural: se reemplaza por «las», delante del verbo.', 'aplicar')],
 [2, TAP('Tocá el objeto indirecto en esta oración.', ['A la profe', 'le', 'entregamos', 'el trabajo', 'el lunes'], 1, '«Le» es OI y repite a «a la profe», que también lo es. En esta pregunta se pide tocar el pronombre.')],
 [2, KW('Un compañero dice que en «Saludé a la directora», «a la directora» es objeto indirecto porque empieza con «a». Explicá si tiene razón y por qué.', [['no', 'directo', 'od'], ['la saludé', 'la', 'pronombre']], 'No: el OD de persona también lleva «a». La prueba es el pronombre: se dice «la saludé», entonces es objeto directo.', 2, 'error')],
 [3, NUM('¿Cuántos circunstanciales tiene «El domingo, en la plaza, jugamos al fútbol con mis primos»?', 3, '«El domingo» (tiempo), «en la plaza» (lugar) y «con mis primos» (compañía). «Al fútbol» completa al verbo jugar.', 'analizar')],
 [3, MC('¿Qué función cumple «toda la tarde» en «Estudiamos toda la tarde»?', ['Circunstancial de tiempo', 'Objeto directo', 'Sujeto', 'Objeto indirecto'], 'Circunstancial de tiempo', 'No acepta «la»: no se dice «la estudiamos» con ese sentido. Responde ¿cuánto tiempo?')],
 [3, FB('En «Cortó la torta con un cuchillo», «con un cuchillo» es circunstancial de ___ y «la torta» es objeto ___.', ['instrumento', 'directo'], '«¿Con qué cortó?»: instrumento. «La cortó»: objeto directo.')],
 [4, SA('En «A Juli le preocupan las pruebas», escribí el sujeto.', ['las pruebas'], 'Con «preocupar», el sujeto es lo que preocupa: concuerda con «preocupan».', 'analizar')],
 [4, MS('Marcá todas las funciones que aparecen en «Anoche les contamos un cuento a los chicos».', ['Circunstancial de tiempo', 'Objeto indirecto', 'Objeto directo', 'Sujeto expreso', 'Aposición'], ['Circunstancial de tiempo', 'Objeto indirecto', 'Objeto directo'], '«Anoche» (C. de tiempo), «les» y «a los chicos» (OI), «un cuento» (OD). El sujeto es tácito y no hay aposición.', 'aplicar')],
 [4, KW('Explicá por qué el análisis de una oración conviene empezarlo por el verbo conjugado.', [['sujeto', 'concord*'], ['predicado', 'funcion*', 'complement*', 'relación']], 'Porque el sujeto se encuentra por la concordancia con el verbo, y los objetos y circunstanciales se definen como complementos de ese verbo.', 2, 'analizar')],
 [4, TF('En «Nos faltan dos sillas», el sujeto es «dos sillas».', 'Verdadero', '«Dos sillas» concuerda con «faltan»: si fuera una, diríamos «nos falta una silla».', 'analizar')]]

CAR1 = {
 '1': CARPETA(['¿Cómo se encuentra el sujeto de una oración cuando no está al principio? Explicá la prueba con un ejemplo propio.',
               '¿Qué es un sujeto tácito y cómo se reconoce? Escribí dos oraciones con sujeto tácito y aclará cuál es.',
               '«Detrás del mostrador atendía, siempre de buen humor, Don Ernesto, el almacenero del barrio.»\n\nMarcá el verbo, el sujeto y su estructura (núcleo, modificadores y aposición). Explicá por qué el sujeto está al final y qué efecto produce ese orden.',
               'Escribí un párrafo de cinco o seis oraciones que describa un lugar de tu barrio a la noche. Al menos dos oraciones tienen que tener el sujeto pospuesto y una, sujeto tácito.'],
              ['analizar', 'recordar', 'analizar', 'aplicar'],
              ['Se pregunta al verbo quién o qué realiza la acción y se comprueba la concordancia: si al pasar ese grupo al plural cambia el verbo, es el sujeto. Ej.: «Me asustó el ruido» → «me asustaron los ruidos».',
               'Es el sujeto que no aparece escrito; se reconoce por la desinencia del verbo. Ej.: «Salimos temprano» (nosotros); «¿Viniste solo?» (vos).',
               'Verbo: «atendía». Sujeto: «Don Ernesto, el almacenero del barrio» (N: Don Ernesto; aposición: el almacenero del barrio). Al ponerlo al final, el lector conoce primero el lugar y la actitud, y el personaje aparece como una presentación.',
               'Ejemplo posible: «En la esquina brilla un cartel de neón. Pasan pocos autos. Debajo del puente duermen dos perros. Caminamos rápido hasta la parada…». Revisá: ¿hay al menos dos sujetos pospuestos? ¿Hay un sujeto tácito? ¿Cada verbo concuerda con su sujeto?'],
              ['pregunta', 'pregunta', 'gramatica', 'escritura']),
 '2': CARPETA(['¿Cuál es la diferencia entre el objeto directo y el objeto indirecto? Explicá la prueba del pronombre con un ejemplo de cada uno.',
               '¿Por qué la preposición «a» no alcanza para decidir si un grupo es objeto directo o indirecto? Dalo con dos oraciones.',
               '«El sábado le compré un regalo a mi abuela. Le compré un regalo a mi abuela porque cumplía años. El regalo era un libro. A mi abuela le encantó el libro.»\n\nReescribí el texto reemplazando los objetos que se repiten por pronombres. Explicá qué objeto reemplazaste en cada caso.',
               'Escribí un mensaje de seis o siete oraciones para agradecerle a alguien un favor. Usá al menos dos objetos directos y dos indirectos, y en una oración reemplazalos por pronombres («se lo», «se la»).'],
              ['aplicar', 'analizar', 'aplicar', 'aplicar'],
              ['El OD nombra aquello sobre lo que recae la acción y acepta lo, la, los, las: «Leí el cuento» → «lo leí». El OI nombra a quien recibe el beneficio o el daño y acepta le, les: «Le escribí a Ana» → «le escribí».',
               'Porque el OD de persona también lleva «a»: «Llamé a Sofía» (la llamé, OD) y «Le escribí a Sofía» (le escribí, OI).',
               'Ejemplo: «El sábado le compré un regalo a mi abuela porque cumplía años. Era un libro. Le encantó.» Se reemplazó «un regalo a mi abuela» por «se lo», y «el libro» (sujeto de encantar) se dejó tácito.',
               'Ejemplo posible: «Querida Pau: te agradezco el favor de ayer. Me prestaste tus apuntes justo a tiempo… Te los devuelvo el lunes». Revisá: ¿hay dos OD y dos OI? ¿Probaste cada uno con su pronombre? ¿Los pronombres dejan claro a qué se refieren?'],
              ['pregunta', 'pregunta', 'transformar', 'escritura']),
 '3': CARPETA(['¿Qué es un circunstancial y cómo se reconoce su clase? Escribí un ejemplo de tiempo, de lugar, de modo y de causa.',
               '¿Cómo se diferencia «Esperé dos horas» de «Esperé el colectivo»? Explicá qué prueba usaste.',
               'A: «Los vecinos limpiaron la plaza el sábado con escobas y bolsas por la mañana entre todos.»\nB: «El sábado por la mañana, los vecinos limpiaron la plaza entre todos, con escobas y bolsas.»\n\nCompará las dos versiones. ¿Cuál se lee mejor y por qué? Señalá los circunstanciales y explicá qué cambió de lugar.',
               'Escribí la crónica breve de un acontecimiento de tu escuela o tu barrio, en seis o siete oraciones. Usá al menos cinco circunstanciales de clases distintas y ubicá uno al principio, con coma.'],
              ['recordar', 'analizar', 'analizar', 'aplicar'],
              ['Es un complemento del verbo que agrega una circunstancia; su clase se reconoce por la pregunta que responde. Ej.: ayer (tiempo), en el club (lugar), despacio (modo), por la lluvia (causa).',
               '«El colectivo» acepta «lo» («lo esperé»): es OD. «Dos horas» no lo acepta: responde ¿cuánto tiempo? y es circunstancial de tiempo.',
               'B se lee mejor: los circunstanciales de tiempo pasaron al principio y separan con coma; el de modo y el de compañía quedan al final sin amontonarse. Circunstanciales: el sábado, por la mañana (tiempo); con escobas y bolsas (instrumento); entre todos (modo o compañía).',
               'Ejemplo posible: «El viernes por la tarde, en el patio de la escuela, se hizo la feria de ciencias. Los grupos expusieron con entusiasmo…». Revisá: ¿hay cinco circunstanciales de clases distintas? ¿El del principio lleva coma? ¿Se entiende qué pasó, cuándo y dónde?'],
              ['pregunta', 'pregunta', 'comparar', 'escritura']),
 '4': CARPETA(['¿En qué orden conviene analizar una oración simple? Explicá por qué se empieza por el verbo.',
               '¿Cuál es el sujeto en las oraciones con verbos como «gustar» o «doler»? Explicá con dos ejemplos.',
               'Borrador de análisis: «A los chicos les dio miedo la película.» → Sujeto: «A los chicos». NV: «dio». OD: «miedo». Circunstancial: «la película».\n\nRevisá el análisis: decí qué funciones están mal, por qué, y escribí el análisis correcto.',
               'Escribí cuatro oraciones sobre una película o una serie que te haya gustado, con verbos como «gustar», «encantar», «aburrir» o «sorprender». Después analizá dos de ellas completas.'],
              ['analizar', 'aplicar', 'error', 'aplicar'],
              ['Primero el verbo conjugado, después el sujeto por concordancia, después el predicado y por último las funciones de cada parte, con sus pruebas. Se empieza por el verbo porque todo se define en relación con él.',
               'El sujeto es lo que gusta o duele, y la persona es OI: «Me gustan los chocolates» (sujeto: los chocolates); «A Ana le duele la panza» (sujeto: la panza).',
               'El sujeto es «la película», que concuerda con «dio»; «A los chicos» y «les» son OI; «miedo» es OD. Análisis correcto: S: la película. P: a los chicos les dio miedo (OI, OI, NV, OD).',
               'Ejemplo posible: «Me encantó el final de la serie. A mi hermano le aburrieron los primeros capítulos…». Revisá: ¿el verbo concuerda con lo que gusta y no con la persona? ¿Marcaste el OI? ¿Cada grupo tiene su función?'],
              ['pregunta', 'pregunta', 'revisar', 'escritura'])}

# =====================================================================================================
# MISIÓN 2 · TERROR Y NOVELA GÓTICA (libro del nivel: Frankenstein)
# =====================================================================================================
L2 = {}
L2['1'] = {'temas': [
 T('La amenaza: el corazón del terror',
   colores(('Fragmento 1', '{{Algo arañaba la puerta del sótano|amenaza}}. Clara {{se quedó inmóvil, sin respirar|reacción}}. {{La casa estaba vacía desde hacía años|lo inexplicable}}.'),
           ('Fragmento 2', '{{Cada noche, el espejo tardaba un segundo más en copiar sus gestos|lo inexplicable}}. Martín {{dejó de mirarse|reacción}}, pero {{sentía que algo lo observaba desde el vidrio|amenaza}}.')),
   clas('¿El miedo viene de algo sobrenatural o de la mente del personaje?', ['Terror sobrenatural', 'Terror psicológico'], [['Un fantasma recorre los pasillos del hotel cada noche.', 0], ['Un hombre cree que su vecino lo vigila, aunque nadie lo ve.', 1], ['Una muñeca cambia de lugar sola.', 0], ['Una mujer no está segura de si oyó su nombre o lo imaginó.', 1], ['Un científico devuelve la vida a un cuerpo.', 0], ['Un chico revive una y otra vez el mismo recuerdo que lo angustia.', 1]]),
   ('Relato de terror', 'El relato de terror es una narración que busca provocar miedo en el lector a partir de una amenaza que se acerca y que los personajes no logran controlar ni entender.'),
   'La amenaza puede ser sobrenatural, como un fantasma o un ser imposible, o psicológica, cuando el peligro nace de la mente del personaje: una obsesión, una culpa o una percepción que no es confiable. En los dos casos, el lector siente miedo porque se pone en el lugar de alguien que no sabe qué va a pasar.',
   ['Amenaza: lo que pone en peligro al personaje.', 'Reacción: el miedo del personaje contagia al lector.', 'Lo inexplicable: lo que no encaja con lo normal.']),
 T('El suspenso: anticipar y demorar',
   m('linea_tiempo', items=[{'nombre': 'La visita', 'hechos': [{'t': 'Suena el timbre a las tres de la mañana', 'c': 2}, {'t': 'Lucía recuerda que su hermano murió hace un año', 'c': 1, 'flash': True}, {'t': 'Por la mirilla ve a alguien de espaldas', 'c': 3}, {'t': 'Al darse vuelta, tiene la cara de su hermano', 'c': 4}], 'marca': 'El recuerdo se cuenta en el medio: retrasa la revelación y la vuelve más inquietante.', 'cierre': 'El narrador ordena los hechos para demorar lo más temido.'}]),
   orden('Ordená las escenas para que el miedo crezca y lo más terrible quede al final.', ['Un ruido leve en el altillo', 'La linterna empieza a parpadear', 'La escalera cruje bajo los pasos de Nico', 'Algo respira detrás de las cajas'], ['El perro se niega a entrar a la casa', 'Las luces se apagan de golpe', 'Una voz susurra el nombre de Ana', 'La voz sale de su propio cuarto']),
   ('Suspenso', 'El suspenso es la tensión que siente el lector cuando sabe que algo malo puede pasar y el relato demora el momento de mostrarlo.'),
   'Se construye con indicios, pequeños detalles que anticipan el peligro, y con demoras: descripciones, recuerdos o acciones lentas que retrasan la revelación. Cuanto más se estira la espera, más crece la tensión. Por eso el orden en que se cuentan los hechos no siempre coincide con el orden en que ocurrieron.',
   ['Indicio: un detalle que anticipa la amenaza.', 'Demora: algo que retrasa lo que el lector teme.', 'La revelación suele guardarse para el final.']),
 T('Sugerir en lugar de mostrar',
   marcar('Fragmento', ('El cuarto', 'Cuando abrí la puerta, {{la cama estaba hundida, como si alguien acabara de levantarse|Sugiere una presencia sin mostrarla.}}. {{En el espejo empañado había un dibujo que yo no había hecho|Un detalle que no encaja: el lector imagina quién.}}. {{Desde el ropero llegaba un olor a tierra mojada|Los sentidos anticipan algo que no se ve.}}.', 'Nunca se nombra al intruso: el lector completa el miedo.'),
          ('El jardín', '{{Las huellas empezaban en el barro y terminaban en la ventana de mi cuarto|Indicio: alguien se acercó.}}. {{No había huellas de regreso|El detalle final inquieta más que una descripción del monstruo.}}.', 'Lo que falta asusta más que lo que se muestra.')),
   mx('Tocá las frases que sugieren la amenaza en lugar de mostrarla.', '[[La puerta del sótano estaba abierta, aunque la habían cerrado con llave.|1]] [[Un monstruo verde de tres metros salió rugiendo.|0]]', '[[El perro miraba fijo un rincón vacío y gruñía.|1]] [[El fantasma dijo: «Soy el fantasma de esta casa».|0]]', '[[En la foto del cumpleaños había un invitado que nadie recordaba.|1]] [[El asesino entró con un cuchillo y atacó a todos.|0]]'),
   ('Sugerir', 'Sugerir es mostrar solo algunos rastros de la amenaza, como un sonido, una huella o un objeto fuera de lugar, para que el lector imagine el resto.'),
   'Lo que no se ve asusta más porque cada lector lo completa con sus propios miedos. Cuando el relato describe al monstruo en detalle, el misterio se pierde y la amenaza se vuelve algo concreto que se puede enfrentar. Por eso muchos relatos de terror muestran la amenaza recién al final, o nunca.',
   ['Huellas, sonidos y olores sugieren una presencia.', 'Un detalle que no encaja inquieta.', 'Mostrar todo apaga el miedo.'])],
 'recuerda': [
  R('Relato de terror', 'Es una narración que busca provocar miedo con una amenaza que los personajes no pueden controlar ni entender.', 'algo araña la puerta de una casa vacía'),
  R('Terror sobrenatural y psicológico', 'La amenaza puede ser un ser imposible o nacer de la mente del personaje, de su culpa o su obsesión.', 'un fantasma / alguien que cree que lo vigilan'),
  R('Suspenso', 'Es la tensión del lector que sabe que algo malo puede pasar mientras el relato demora mostrarlo.', 'el timbre suena a las tres de la mañana'),
  R('Indicio', 'Es un detalle que anticipa el peligro antes de que aparezca, y prepara al lector para lo que vendrá.', 'el perro se niega a entrar'),
  R('Sugerir', 'Mostrar solo rastros de la amenaza hace que el lector imagine el resto, y eso aumenta el miedo.', 'huellas que llegan a la ventana y no vuelven')]}

L2['2'] = {'temas': [
 T('Los elementos del escenario gótico',
   tabla('El escenario gótico', ['Elemento', 'Ejemplos', 'Qué produce'], [['Lugar antiguo y aislado', 'castillo, abadía en ruinas, mansión lejos del pueblo', 'nadie puede ayudar a los personajes'], ['Espacios ocultos', 'pasadizos, sótanos, criptas, cuartos cerrados', 'secretos del pasado'], ['Noche y clima extremo', 'tormentas, niebla, viento', 'el peligro se oculta y se siente'], ['Paisaje salvaje', 'montañas, glaciares, bosques oscuros', 'la naturaleza supera al ser humano']], 'Cada elemento aísla, oculta o amenaza.'),
   unir('Uní cada elemento del escenario con lo que aporta al relato.', [('Un castillo lejos de todo', 'aislamiento: nadie llega a ayudar'), ('Una puerta tapiada en el sótano', 'un secreto del pasado'), ('Una tormenta toda la noche', 'tensión y oscuridad'), ('Un glaciar inmenso', 'la pequeñez del ser humano')], [('Un pasadizo detrás de la biblioteca', 'algo oculto por descubrir'), ('Una aldea que nadie visita', 'el miedo de los que saben algo'), ('La niebla sobre el lago', 'no se ve lo que se acerca'), ('Las ruinas de una abadía', 'el peso de un pasado oscuro')]),
   ('Novela gótica', 'La novela gótica es un tipo de relato de terror nacido a fines del siglo XVIII que ubica la amenaza en escenarios antiguos, aislados y sombríos.'),
   'En lo gótico, el lugar no es un simple fondo: funciona casi como un personaje que encierra a los protagonistas y guarda secretos. Castillos, criptas, pasadizos y paisajes salvajes crean la sensación de que el pasado y la naturaleza son más fuertes que la razón humana. Obras como «Drácula» o «Frankenstein» aprovechan esos espacios.',
   ['El lugar aísla a los personajes.', 'Los espacios ocultos guardan secretos.', 'La naturaleza salvaje muestra el límite humano.']),
 T('La atmósfera: describir con los sentidos',
   colores(('La cripta', '{{Un olor dulce y podrido|olfato}} llenaba la cripta. {{El agua goteaba en algún rincón|oído}}, {{la piedra helaba las manos|tacto}} y {{la vela apenas mostraba las letras borradas de las tumbas|vista}}.'),
           ('El bosque', '{{Las ramas crujían como huesos|oído}}. {{El barro se pegaba a las botas|tacto}} y {{el aire tenía gusto a hierro|gusto}}. {{Entre los árboles brillaban dos puntos rojos|vista}}.')),
   etiq('Tocá una etiqueta y después la frase que le corresponde.', '[[Las bisagras chirriaron|Oído]] y [[un frío húmedo me subió por los brazos|Tacto]]; [[en la pared se movía una sombra sin dueño|Vista]].', '[[Olía a cera quemada|Olfato]] y [[a lo lejos sonaba una campana|Oído]].', '[[Los dedos tocaron algo blando|Tacto]] y [[la boca se me llenó de un gusto amargo|Gusto]].'),
   ('Atmósfera', 'La atmósfera es la sensación general que produce un escenario en el lector, y en el terror se construye sobre todo con detalles percibidos por los sentidos.'),
   'Decir que un lugar «da miedo» no provoca miedo: el lector necesita percibirlo. Por eso el gótico combina sonidos, olores, texturas y luces escasas. Los sentidos que no son la vista son especialmente eficaces, porque en la oscuridad los personajes oyen, huelen o tocan lo que todavía no pueden ver.',
   ['«Daba miedo» no alcanza: hay que mostrar.', 'Oído, olfato y tacto funcionan en la oscuridad.', 'Pocos detalles bien elegidos crean la atmósfera.']),
 T('La naturaleza que acompaña',
   m('recursos', items=[{'recurso': 'Personificación', 'frase': 'El viento aullaba contra las ventanas y arañaba los postigos.', 'a': 'el viento', 'b': 'un animal que aúlla y araña', 'rasgo': 'la violencia, como si quisiera entrar', 'literal': 'Había mucho viento y golpeaba las ventanas.', 'porque': 'Se le dan acciones de un ser vivo al viento: el paisaje parece amenazar.'},
                        {'recurso': 'Metáfora', 'frase': 'La niebla era una mortaja sobre el pueblo.', 'a': 'la niebla', 'b': 'una mortaja, la tela que envuelve a los muertos', 'rasgo': 'cubre todo y anuncia la muerte', 'literal': 'Había una niebla espesa sobre el pueblo.', 'porque': 'La niebla se nombra con una imagen de muerte: el paisaje anticipa la tragedia.'}]),
   eleg('Elegí qué efecto produce cada frase.', [
     ('«El cielo se rompió en relámpagos justo cuando ella abrió el ataúd».', ['La naturaleza acompaña y subraya el momento de horror', 'Informa el pronóstico del tiempo', 'Muestra que era verano'], 'La tormenta coincide con la acción más tensa.'),
     ('«Los árboles se inclinaban hacia el camino como si quisieran atraparlo».', ['El paisaje parece amenazar al personaje', 'Describe un bosque tranquilo', 'Explica cómo crecen los árboles'], 'Personificación: los árboles actúan.'),
     ('«La luna, pálida y enferma, apenas se asomaba».', ['Anticipa algo malo con una imagen de enfermedad', 'Indica que era de día', 'Celebra la belleza de la noche'], 'La luna se describe como un ser enfermo.'),
     ('«Al morir el conde, cesó la tormenta y salió el sol».', ['El clima cambia con el destino de los personajes', 'Es un dato sin relación con la historia', 'Muestra que el conde era meteorólogo'], 'El paisaje refleja lo que pasa en la historia.')]),
   ('Naturaleza expresiva', 'En el gótico, la naturaleza y el clima reflejan lo que viven los personajes: se vuelven violentos, oscuros o enfermos cuando se acerca el horror.'),
   'Para lograrlo se usan recursos como la personificación, que le da acciones humanas o animales a algo que no las tiene, y la metáfora, que nombra una cosa con la imagen de otra. Así el paisaje deja de ser decorado y participa de la historia: anticipa, acompaña o cierra el momento de mayor tensión.',
   ['Personificación: «el viento aullaba».', 'Metáfora: «la niebla era una mortaja».', 'La tormenta suele coincidir con el horror.'])],
 'recuerda': [
  R('Novela gótica', 'Es un tipo de relato de terror que ubica la amenaza en escenarios antiguos, aislados y sombríos.', 'un castillo en las montañas'),
  R('Escenario gótico', 'El lugar funciona casi como un personaje que aísla a los protagonistas y guarda secretos del pasado.', 'una puerta tapiada en el sótano'),
  R('Atmósfera', 'Es la sensación que produce el escenario, y se construye con detalles percibidos por todos los sentidos.', 'olor a cera, agua que gotea, piedra helada'),
  R('Personificación', 'Es el recurso que le atribuye acciones humanas o animales a algo que no las tiene, como el clima.', '«El viento aullaba contra las ventanas»'),
  R('Naturaleza expresiva', 'El paisaje y el clima reflejan lo que viven los personajes y acompañan los momentos de horror.', 'la tormenta estalla al abrir el ataúd')]}

L2['3'] = {'temas': [
 T('El monstruo',
   m('personaje', items=[{'nombre': 'La criatura de «Frankenstein»', 'inicio': 'Un ser creado por un joven científico con partes de cuerpos.', 'antes': {'f': ['enorme', 'piel amarillenta', 'aspecto aterrador'], 'p': ['inocente', 'curioso', 'busca afecto y compañía']}, 'despues': {'f': ['el mismo cuerpo'], 'p': ['solitario', 'resentido', 'vengativo']}, 'cierre': 'El monstruo no nace malvado: se vuelve violento.', 'porque': 'Lo transforman el abandono de su creador y el rechazo de todos los que lo ven.'}]),
   unir('Uní cada monstruo con el miedo que representa.', [('La criatura creada en un laboratorio', 'la ciencia que no reconoce límites'), ('El vampiro que llega de un país lejano', 'lo extranjero que invade y contagia'), ('El fantasma que vuelve a la casa', 'la culpa por un hecho del pasado'), ('El doble idéntico al protagonista', 'el lado oscuro de uno mismo')]),
   ('Monstruo', 'En el terror, el monstruo es el ser que encarna la amenaza; además de asustar, representa un miedo de la época o una parte oculta de los seres humanos.'),
   'Por eso los monstruos cambian con el tiempo: cada sociedad imagina los suyos según lo que teme. En el gótico, muchas veces el monstruo despierta también compasión, porque sufre o porque fue empujado a convertirse en lo que es. La pregunta de quién es realmente el monstruo atraviesa muchas de estas historias.',
   ['El monstruo encarna un miedo de su época.', 'Puede asustar y dar lástima a la vez.', 'A veces el verdadero monstruo es otro.']),
 T('Lo siniestro: lo familiar que se vuelve extraño',
   colores(('La muñeca', '{{La muñeca de mi infancia|lo conocido}} estaba en su silla de siempre. Pero {{tenía los ojos abiertos, y yo siempre la dejaba con los ojos cerrados|lo extraño}}.'),
           ('La casa', '{{Mi casa, la cocina, el olor del café|lo conocido}}: todo igual. Solo que {{en las fotos de la heladera mi cara ya no aparecía|lo extraño}}.')),
   eleg('Elegí el final que produce un efecto siniestro.', [
     ('Abuela tejiendo en su sillón.', ['La abuela teje sin parar, aunque murió hace un año', 'La abuela termina una bufanda roja', 'La abuela se queda dormida en el sillón'], 'Lo siniestro aparece cuando lo cotidiano muestra algo imposible.'),
     ('Un compañero de banco de siempre.', ['Un día te saluda con tu propia voz', 'Un día llega tarde a clase', 'Un día se olvida la carpeta'], 'Lo conocido se vuelve inquietante.'),
     ('El reflejo en el espejo del baño.', ['El reflejo se lava los dientes un segundo después que vos', 'El espejo está empañado por el vapor', 'El espejo tiene una mancha en un costado'], 'Un desfase mínimo en lo de siempre.'),
     ('La canción de cuna que te cantaba tu mamá.', ['La escuchás de noche en la casa vacía, con su voz', 'La escuchás en la radio, cantada por otra persona', 'La escribís en tu cuaderno para no olvidarla'], 'Lo íntimo aparece donde no debería.')]),
   ('Lo siniestro', 'Lo siniestro es la inquietud que produce algo conocido y familiar cuando, de pronto, se vuelve extraño, como si escondiera algo que no debería estar ahí.'),
   'Asusta más que lo totalmente desconocido porque ataca lo que se suponía seguro: la casa, la familia, el propio cuerpo. Muñecas, espejos, dobles y objetos de la infancia son típicos porque son cercanos y, a la vez, imitan lo humano. El efecto suele estar en un detalle mínimo que no encaja con lo de siempre.',
   ['Lo cotidiano se vuelve amenazante.', 'Un detalle mínimo alcanza para inquietar.', 'Espejos, muñecas y dobles son típicos.']),
 T('El monstruo como espejo',
   m('personaje', items=[{'nombre': 'Victor Frankenstein', 'inicio': 'El joven estudiante que crea a la criatura.', 'antes': {'f': ['joven', 'sano'], 'p': ['ambicioso', 'brillante', 'obsesionado con descubrir el secreto de la vida']}, 'despues': {'f': ['enfermo', 'agotado'], 'p': ['culpable', 'perseguido por el miedo', 'obsesionado con destruir a su creación']}, 'cierre': 'El creador y su criatura terminan pareciéndose.', 'porque': 'Los dos quedan solos, llenos de odio y persiguiéndose mutuamente: el monstruo funciona como espejo de su creador.'}]),
   clas('¿A quién corresponde cada rasgo en «Frankenstein»?', ['Victor', 'La criatura', 'Los dos'], [['Abandona a quien depende de él', 0], ['Aprende a hablar observando a una familia', 1], ['Termina solo y movido por la venganza', 2], ['Quiere saber más de lo que se le permite a un ser humano', 0], ['Pide una compañera para no estar solo', 1], ['Sufre por la muerte de seres queridos', 2]]),
   ('El doble', 'El doble es un personaje que refleja al protagonista y muestra lo que este oculta o no quiere ver de sí mismo.'),
   'En muchos relatos góticos, el monstruo y quien lo enfrenta se parecen más de lo que parece. El creador que abandona a su criatura se vuelve tan cruel como ella, y el perseguidor termina siendo perseguido. Así el terror deja de estar solo afuera: también está adentro de quien se cree normal.',
   ['El monstruo refleja algo de su creador.', 'El perseguidor y el perseguido se igualan.', 'El horror también está adentro.'])],
 'recuerda': [
  R('Monstruo', 'Es el ser que encarna la amenaza y representa un miedo de su época o una parte oculta de las personas.', 'la criatura: la ciencia sin límites'),
  R('Monstruo que da lástima', 'En el gótico el monstruo puede asustar y conmover, porque sufre o fue empujado a la violencia.', 'la criatura abandonada por su creador'),
  R('Lo siniestro', 'Es la inquietud que produce lo familiar cuando de pronto se vuelve extraño y amenazante.', 'la muñeca con los ojos abiertos'),
  R('El doble', 'Es un personaje que refleja al protagonista y muestra lo que este oculta de sí mismo.', 'Victor y su criatura terminan iguales'),
  R('El horror interior', 'El terror gótico sugiere que lo monstruoso también puede estar dentro de quien se cree normal.', '¿quién es el monstruo: el creador o la criatura?')]}

L2['4'] = {'temas': [
 T('La primera persona y el miedo',
   m('versiones', rotulo='Narrador', items=[
     {'nombre': 'Tercera persona', 'texto': '{{Lucas|Un narrador de afuera cuenta lo que hace el personaje.}} bajó al sótano. {{No vio que la puerta se cerraba detrás de él|El narrador sabe algo que el personaje ignora: el lector se adelanta.}}.', 'cierre': 'El lector sabe más que Lucas y teme por él.'},
     {'nombre': 'Primera persona', 'texto': '{{Bajé al sótano|El protagonista cuenta lo que vive.}}. {{Escuché un golpe a mis espaldas, pero no me animé a darme vuelta|Solo sabemos lo que él percibe: compartimos su miedo.}}.', 'cierre': 'El lector sabe tan poco como el personaje y siente su miedo de cerca.'}]),
   m('transformar_x', consigna='Reescribí cada fragmento en primera persona, contado por el protagonista.', items=[
     {'cons': 'Pasalo a primera persona (yo).', 'texto': 'Laura oyó pasos en la escalera y apagó la luz.', 'pide': ['oí|escuché', 'apagué'], 'prohibe': ['Laura oyó'], 'modelo': 'Oí pasos en la escalera y apagué la luz.', 'ayuda': 'Los verbos tienen que estar en primera persona: oí, apagué.', 'bien': '¡Bien! Ahora el lector oye lo mismo que ella.'},
     {'cons': 'Pasalo a primera persona (yo).', 'texto': 'Tomás abrió el cajón y encontró una carta con su propio nombre.', 'pide': ['abrí', 'encontré', 'mi'], 'prohibe': ['Tomás abrió'], 'modelo': 'Abrí el cajón y encontré una carta con mi propio nombre.', 'ayuda': 'Usá abrí, encontré y mi.', 'bien': '¡Bien!'}]),
   ('Narrador en primera persona', 'El narrador en primera persona es un personaje que cuenta lo que le pasa, y por eso el lector solo conoce lo que ese personaje ve, oye, siente o piensa.'),
   'En el terror esta elección es muy eficaz: el lector queda encerrado en la percepción del protagonista y comparte su miedo desde adentro. Lo que el personaje no ve, el lector tampoco lo ve. En cambio, un narrador en tercera persona puede saber más que el personaje y hacer que el lector tema por él.',
   ['Primera persona: «bajé», «escuché», «no me animé».', 'El lector sabe tan poco como el protagonista.', 'Tercera: el lector puede saber más y temer por él.']),
 T('El relato enmarcado',
   m('formato', items=[{'tipo': 'la estructura de «Frankenstein»', 'partes': [['Marco', 'Cartas del capitán Walton a su hermana desde un barco atrapado en el hielo del Ártico.', '', 'El marco: un narrador presenta la historia.'], ['Relato de Victor', 'Victor Frankenstein, rescatado por el barco, le cuenta a Walton cómo creó a la criatura.', '', 'Primer relato dentro del marco.'], ['Relato de la criatura', 'Dentro del relato de Victor, la criatura cuenta con su propia voz lo que vivió.', '', 'Una historia dentro de otra historia.'], ['Vuelta al marco', 'Walton cierra la novela con lo que ve en el barco.', '', 'El marco envuelve todo y da el final.']]}]),
   orden('Ordená los niveles de un relato enmarcado de afuera hacia adentro.', ['Un viajero escribe en su diario que conoció a un anciano', 'El anciano le cuenta lo que vivió en una casa abandonada', 'En la casa, el anciano encontró la carta de una niña desaparecida', 'La carta cuenta con la voz de la niña lo que vio'], ['Una periodista recibe una grabación', 'En la grabación habla un guardia de un museo', 'El guardia cuenta lo que le dijo un visitante esa noche', 'El visitante describe una sala que no figura en los planos']),
   ('Relato enmarcado', 'El relato enmarcado es una historia contada dentro de otra historia, de modo que hay un narrador que presenta y otros que cuentan lo que vivieron.'),
   'En el gótico esta estructura es frecuente: cartas, diarios o testimonios encadenados hacen que la historia parezca verdadera, porque llega a través de documentos y testigos. Además, cada narrador cuenta solo lo que sabe, así que el lector recibe la historia por partes y tiene que unir las piezas, lo que mantiene el misterio.',
   ['Marco: el narrador que presenta la historia.', 'Relatos internos: otros personajes cuentan.', 'Cartas y diarios dan sensación de verdad.']),
 T('¿Fue real? El narrador que duda',
   m('balanza_argumentos', items=[['¿Lo que vio el narrador fue real?', [['La vecina también oyó los golpes esa noche', 'favor', 2], ['Encontró barro fresco en el piso del cuarto', 'favor', 2], ['Hacía tres noches que casi no dormía', 'contra', 2], ['Él mismo dice que esa semana «veía cosas»', 'contra', 2]]]]),
   m('balanza_argumentos_x', items=[['¿La casa está realmente embrujada?', [['Tres familias distintas se fueron por lo mismo', 'favor', 2], ['El reloj se detiene siempre a la misma hora', 'favor', 1], ['La protagonista toma remedios que dan alucinaciones', 'contra', 2], ['Nadie más que ella vio a la mujer de blanco', 'contra', 2]]]]),
   ('Narrador no confiable', 'Un narrador no confiable es el que cuenta los hechos de un modo dudoso, porque está asustado, enfermo, confundido o tiene motivos para ocultar algo.'),
   'Cuando el que cuenta podría estar imaginando, el lector no sabe si lo que ocurre es sobrenatural o si nace de la mente del personaje. Esa duda es uno de los recursos más fuertes del terror: el relato deja pistas para las dos lecturas y el lector tiene que pesarlas, sin que nunca se le dé una respuesta segura.',
   ['El narrador puede estar asustado, enfermo o mentir.', 'Hay pistas para las dos lecturas.', 'La duda sin resolver aumenta el miedo.'])],
 'recuerda': [
  R('Primera persona', 'Un personaje cuenta lo que vive y el lector solo conoce lo que ese personaje percibe y piensa.', '«Escuché un golpe a mis espaldas»'),
  R('Efecto en el terror', 'La primera persona encierra al lector en el miedo del protagonista, sin saber más que él.', 'lo que él no ve, el lector tampoco'),
  R('Relato enmarcado', 'Es una historia contada dentro de otra, con un narrador que presenta y otros que relatan.', 'Walton → Victor → la criatura'),
  R('Cartas y diarios', 'En el gótico, los documentos encadenados hacen que la historia parezca verdadera y llegue por partes.', 'las cartas de Walton a su hermana'),
  R('Narrador no confiable', 'Es el que cuenta de modo dudoso, y deja al lector sin saber si lo sobrenatural fue real.', 'no dormía hace tres noches')]}

ACT2 = {
'1': [
 CLA('[[esquema]] Ubicá cada frase según el recurso del miedo que usa.', ['Indicio', 'Demora', 'Sugerencia'], [('El perro se negó a cruzar la puerta del galpón.', 0), ('Antes de abrir, recordó con detalle el día en que se mudaron.', 1), ('Sobre la almohada quedó un pelo largo y gris que no era de nadie.', 2), ('Esa mañana todos los relojes de la casa marcaban las tres.', 0), ('Subió los escalones de a uno, contando cada crujido.', 1), ('Del placard llegaba una respiración lenta.', 2)], 'El indicio anticipa, la demora retrasa la revelación y la sugerencia muestra solo un rastro.'),
 TAP('[[error]] Un compañero escribió el comienzo de un relato de terror buscando suspenso. Tocá la oración que arruina el suspenso.', ['Esa noche la casa estaba en silencio.', 'Desde el altillo llegó un golpe seco.', 'Era el fantasma del abuelo, que quería vengarse.', 'Martina tomó la linterna y subió.'], 2, 'Revela de golpe quién es la amenaza y por qué: ya no hay nada que temer ni que imaginar.'),
 MC('¿Qué cambio aumenta más el suspenso en «Abrió la puerta y vio a la criatura»?', ['Contar despacio cómo gira el picaporte y lo que oye antes de abrir', 'Agregar el color de la puerta', 'Decir que la criatura medía dos metros', 'Contarlo en una sola oración más corta'], 'Contar despacio cómo gira el picaporte y lo que oye antes de abrir', 'La demora estira la espera y la tensión crece.', 'analizar'),
 TF('En los relatos de terror, el miedo solo puede venir de algo sobrenatural.', 'Falso', 'También existe el terror psicológico: el peligro nace de la mente del personaje.', 'recordar')],
'2': [
 MEM('Uní cada detalle con el sentido que percibe.', [('Las bisagras chirriaban', 'oído'), ('Un aire con olor a humedad', 'olfato'), ('La baranda estaba helada', 'tacto'), ('Una luz verde temblaba en el pantano', 'vista')], 'La atmósfera se arma con detalles de distintos sentidos.', 'aplicar'),
 MC('[[comparar]] ¿Qué descripción construye mejor una atmósfera gótica?', ['A: | «El castillo era muy feo | y a todos les daba miedo | apenas llegaban de noche.»', 'B: | «Las torres se perdían en la niebla. | Del foso subía olor a agua quieta | y un portón suelto golpeaba.»', 'C: | «Era un castillo enorme | con muchas habitaciones | y un jardín muy grande.»'], 'B: | «Las torres se perdían en la niebla. | Del foso subía olor a agua quieta | y un portón suelto golpeaba.»', 'B muestra con la vista, el olfato y el oído; A solo dice que da miedo y C no crea ninguna sensación.', 'analizar'),
 UNI('[[causas]] Uní cada elemento del escenario con el efecto que produce en el relato.', [('Un castillo en lo alto de una montaña', 'los personajes quedan aislados y sin ayuda'), ('Una tormenta que no para', 'el clima acompaña el horror'), ('Un pasadizo secreto', 'aparece un misterio del pasado'), ('Una niebla espesa', 'la amenaza puede acercarse sin ser vista')], 'En el gótico, el escenario produce efectos: aísla, oculta y acompaña el miedo.', 'analizar'),
 SA('¿Qué recurso aparece en «La casa vieja gemía con cada ráfaga»? Escribí su nombre.', ['personificación', 'personificacion', 'una personificación'], 'A la casa se le atribuye una acción humana, gemir: es una personificación.', 'analizar')],
'3': [
 FB('[[secuencia]] La criatura de «Frankenstein» cambia: al principio es ___ y busca compañía → su creador lo abandona y todos lo rechazan → al final es ___ y busca venganza.', [['inocente', 'buena', 'bueno', 'curiosa'], ['vengativa', 'violenta', 'cruel', 'resentida']], 'El monstruo no nace malvado: el abandono y el rechazo lo transforman.'),
 CLA('Ubicá cada situación según produzca un efecto siniestro o no.', ['Siniestro', 'No siniestro'], [('Tu propia letra aparece en una carta que nunca escribiste', 0), ('Un dragón de fuego ataca un reino lejano', 1), ('Tu perro te mira y no te reconoce', 0), ('Un barco pirata llega a una isla desierta', 1), ('La foto familiar tiene a una persona de más', 0), ('Un caballero lucha contra un gigante', 1)], 'Lo siniestro necesita algo familiar que se vuelva extraño. Lo fantástico lejano no produce ese efecto.', 'analizar'),
 TOK('[[oracion:Lo familiar,Lo extraño]] Armá una situación siniestra con una parte conocida y una que no encaja. Sobra una ficha.', ['Mi hermana me dio las buenas noches desde la puerta,', 'pero mi hermana se había ido de viaje esa mañana.', 'y después apagó la luz del pasillo.'], ['Mi hermana me dio las buenas noches desde la puerta,', 'pero mi hermana se había ido de viaje esa mañana.'], 'Lo cotidiano (las buenas noches) se vuelve imposible: eso es lo siniestro.', 'aplicar'),
 KW('En muchos relatos góticos se pregunta quién es el verdadero monstruo. Explicá por qué en «Frankenstein» esa pregunta tiene sentido.', [['victor', 'creador', 'científico', 'cientifico'], ['abandon*', 'rechaz*', 'cruel', 'responsab*']], 'Porque Victor crea a la criatura y la abandona: su crueldad y su ambición lo vuelven tan monstruoso como ella.', 2, 'analizar')],
'4': [
 MC('[[comparar]] ¿Qué versión produce más miedo y por qué?', ['Ema: | «Escuché que alguien respiraba en mi cuarto, | pero no me animé a prender la luz.» | El lector comparte la ignorancia del personaje.', 'Teo: | «Un ladrón llamado Ramón entró al cuarto de Ana | para robarle el celular.» | Todo está explicado.', 'Juli: | «Ana dormía. | Era martes.» | No pasa nada.'], 'Ema: | «Escuché que alguien respiraba en mi cuarto, | pero no me animé a prender la luz.» | El lector comparte la ignorancia del personaje.', 'La primera persona encierra al lector en lo que el personaje percibe: sabe tan poco como él.', 'analizar'),
 ORD('[[etapas]] Ordená cómo se organiza «Frankenstein», de afuera hacia adentro.', ['Walton escribe cartas a su hermana desde el Ártico', 'Victor, rescatado, le cuenta su historia a Walton', 'La criatura le cuenta a Victor lo que vivió', 'Walton cierra la historia en el barco'], 'Es un relato enmarcado: las cartas de Walton envuelven el relato de Victor, que a su vez contiene el de la criatura.', 'aplicar'),
 MS('Marcá las pistas que hacen dudar de que el narrador sea confiable.', ['Hace días que no duerme', 'Dice que a veces confunde los sueños con la realidad', 'Toma un remedio que da alucinaciones', 'Su vecina también vio la sombra', 'Encontró huellas en la nieve', 'Es el único que oye los golpes'], ['Hace días que no duerme', 'Dice que a veces confunde los sueños con la realidad', 'Toma un remedio que da alucinaciones', 'Es el único que oye los golpes'], 'Las pistas de duda hablan del estado del narrador; la vecina y las huellas apoyan que lo sobrenatural fue real.', 'analizar'),
 TF('En un relato enmarcado, todos los narradores cuentan la historia completa desde el principio.', 'Falso', 'Cada narrador cuenta solo lo que sabe: la historia llega por partes y el lector las une.', 'error')],
'5': [
 escape(MC('Relámpago. ¿Qué es el suspenso?', ['La tensión del lector mientras se demora lo temido', 'El momento en que aparece el monstruo', 'El nombre del escenario gótico'], 'La tensión del lector mientras se demora lo temido', 'El suspenso es la espera tensa.')),
 sopa(['AMENAZA', 'SUSPENSO', 'INDICIO', 'CASTILLO', 'SINIESTRO', 'MONSTRUO'], 'Encontrá en la sopa de letras seis palabras clave del terror.', 'Son las palabras clave de la misión.'),
 MEM('Relámpago. Uní cada concepto con su ejemplo.', [('Lo siniestro', 'la muñeca de siempre con los ojos abiertos'), ('Personificación', 'el viento aullaba'), ('Relato enmarcado', 'un viajero cuenta lo que le contó otro'), ('Indicio', 'el perro no quiere entrar a la casa')], 'Cada concepto de la misión con un caso concreto.', 'aplicar'),
 TF('Relámpago. En el gótico, el escenario funciona casi como un personaje.', 'Verdadero', 'Aísla a los protagonistas, guarda secretos y acompaña el horror.', 'recordar')]}

EX2 = [
 [1, MC('¿Cuál de estas oraciones usa un indicio para anticipar la amenaza?', ['Los pájaros dejaron de cantar de golpe cuando llegaron a la casa', 'La casa tenía tres habitaciones y un patio lleno de plantas', 'Llegaron a la casa un martes, después del almuerzo familiar', 'La casa era blanca y tenía todas las ventanas de madera'], 'Los pájaros dejaron de cantar de golpe cuando llegaron a la casa', 'El silencio repentino anticipa que algo anda mal.', 'analizar')],
 [1, CLA('Ubicá cada relato según el tipo de terror.', ['Sobrenatural', 'Psicológico'], [('Un espíritu cierra las puertas de la casa', 0), ('Un hombre está seguro de que su sombra lo persigue, pero nadie más la ve', 1), ('Una criatura vuelve de la muerte', 0), ('Una chica no sabe si recuerda un crimen o lo soñó', 1)], 'El terror psicológico nace de la mente del personaje.', 'aplicar')],
 [1, KW('Explicá por qué en el terror sugerir la amenaza suele dar más miedo que mostrarla completa.', [['imagin*', 'complet*', 'lector'], ['misterio', 'no se ve', 'desconoc*', 'miedos']], 'Porque el lector completa lo que falta con su imaginación y sus propios miedos; si se muestra todo, se pierde el misterio.', 2, 'analizar')],
 [2, NUM('¿Cuántos sentidos distintos aparecen en «Olía a cera, la campana sonaba a lo lejos y la piedra helaba las manos»?', 3, 'Olfato (cera), oído (campana) y tacto (piedra helada).', 'aplicar')],
 [2, TAP('Tocá la frase que NO es propia de un escenario gótico.', ['un castillo aislado en la montaña', 'una cripta húmeda bajo la capilla', 'un shopping iluminado y lleno de gente', 'una tormenta que no se detiene'], 2, 'El gótico busca lugares antiguos, aislados y sombríos; un shopping lleno de gente no aísla ni oculta.')],
 [2, SA('¿Qué recurso aparece en «La niebla era una mortaja sobre el pueblo»? Escribí su nombre.', ['metáfora', 'metafora', 'una metáfora'], 'Nombra la niebla con la imagen de otra cosa, una mortaja: es una metáfora.', 'analizar')],
 [3, MC('¿Qué es lo siniestro?', ['La inquietud que produce algo familiar cuando se vuelve extraño', 'Un monstruo de otro planeta', 'Un escenario de castillos y ruinas', 'El final feliz de un relato'], 'La inquietud que produce algo familiar cuando se vuelve extraño', 'Lo siniestro ataca lo que se suponía seguro: la casa, la familia, uno mismo.', 'recordar')],
 [3, ORD('Ordená cómo cambia la criatura de «Frankenstein» a lo largo de la novela.', ['Despierta sin entender el mundo', 'Busca afecto y aprende observando a una familia', 'Es rechazada por todos los que la ven', 'Se vuelve vengativa contra su creador'], 'El abandono y el rechazo transforman a la criatura.', 'analizar')],
 [3, KW('Un compañero dice que el monstruo de un relato gótico siempre es malvado y no puede dar lástima. Explicá si tiene razón.', [['no', 'puede'], ['lastima', 'lástima', 'compas*', 'sufr*', 'abandon*', 'rechaz*']], 'No: en el gótico el monstruo puede despertar compasión porque sufre o fue empujado a la violencia, como la criatura de «Frankenstein».', 2, 'error')],
 [4, MC('¿Qué efecto produce un narrador en primera persona en un relato de terror?', ['El lector solo sabe lo que sabe el protagonista y comparte su miedo', 'El lector conoce todo lo que va a pasar', 'El narrador no participa de la historia', 'El relato pierde el suspenso'], 'El lector solo sabe lo que sabe el protagonista y comparte su miedo', 'Queda encerrado en la percepción del personaje.', 'analizar')],
 [4, FB('En «Frankenstein», la historia de la criatura está contada dentro del relato de ___, que a su vez está dentro de las cartas de ___.', [['Victor', 'Victor Frankenstein'], ['Walton', 'el capitán Walton']], 'Es un relato enmarcado: Walton → Victor → la criatura.')],
 [4, MS('Marcá las razones por las que un narrador puede no ser confiable.', ['Está muy asustado', 'Está enfermo o no duerme', 'Tiene motivos para ocultar algo', 'Cuenta en primera persona', 'Usa muchos adjetivos'], ['Está muy asustado', 'Está enfermo o no duerme', 'Tiene motivos para ocultar algo'], 'Contar en primera persona no lo vuelve no confiable por sí solo; sí su estado o sus intereses.', 'analizar')],
 [4, TF('Un relato que nunca aclara si lo sobrenatural fue real está incompleto.', 'Falso', 'La duda sin resolver es un recurso del terror: deja pistas para las dos lecturas.', 'error')]]

LIBRO2 = {'titulo': 'Frankenstein', 'act': [
 ORD('Ordená los hechos de «Frankenstein» como ocurrieron en la historia.', ['Victor estudia ciencias en la universidad', 'Victor da vida a la criatura y huye horrorizado', 'La criatura aprende a hablar observando a una familia', 'La criatura le pide a Victor que le cree una compañera', 'Victor destruye a la compañera antes de terminarla', 'Victor persigue a la criatura hasta el Ártico'], 'La novela se cuenta enmarcada, pero los hechos tienen este orden en el tiempo.', 'aplicar'),
 UNI('Uní cada narrador de «Frankenstein» con lo que cuenta.', [('El capitán Walton', 'su viaje al Ártico y el encuentro con Victor'), ('Victor Frankenstein', 'cómo creó a la criatura y lo que perdió'), ('La criatura', 'su soledad y el rechazo que sufrió')], 'Cada narrador cuenta solo lo que vivió: así se arma el relato enmarcado.', 'analizar'),
 MC('¿Por qué la criatura se vuelve violenta en la novela?', ['Porque su creador la abandona y todos la rechazan', 'Porque nació con instinto asesino', 'Porque Walton la ataca en el barco', 'Porque quiere ser científica'], 'Porque su creador la abandona y todos la rechazan', 'La criatura busca afecto al principio; el rechazo la transforma.', 'analizar'),
 CLA('Ubicá cada elemento de «Frankenstein» según el rasgo del gótico que muestra.', ['Escenario gótico', 'Monstruo', 'Relato enmarcado'], [('Los glaciares de los Alpes y el hielo del Ártico', 0), ('Un ser hecho con partes de cuerpos', 1), ('Las cartas del capitán a su hermana', 2), ('El laboratorio solitario a la luz de una vela', 0)], 'La novela reúne los rasgos del género vistos en la misión.', 'aplicar'),
 TF('En la novela, «Frankenstein» es el nombre de la criatura.', 'Falso', 'Frankenstein es el apellido de Victor, el creador. La criatura no tiene nombre, y eso también habla de su abandono.', 'error'),
 KW('¿Quién es el verdadero monstruo de «Frankenstein»? Justificá tu respuesta con dos hechos de la novela.', [['victor', 'criatura', 'los dos', 'ambos', 'creador'], ['abandon*', 'rechaz*', 'mat*', 'vengan*', 'destru*', 'huy*']], 'Respuesta posible: Victor, porque crea a la criatura, huye y la abandona, y después destruye a su compañera; o los dos, porque terminan iguales, solos y vengativos.', 2, 'analizar')]}

CAR2 = {
 '1': CARPETA(['¿Qué diferencia hay entre el terror sobrenatural y el terror psicológico? Dalo con un ejemplo de cada uno.',
               '¿Qué es un indicio y para qué sirve en un relato de terror?',
               '«Antes de acostarse, Julia cerró la ventana. A medianoche la encontró abierta. Vivía sola. Sobre el piso había marcas húmedas que llegaban hasta la puerta del ropero. De adentro no salía ningún ruido.»\n\n¿Qué puede sospechar el lector? ¿Qué datos lo llevan a pensarlo? Explicá qué agrega al suspenso que no se oiga nada.',
               'Continuá en cinco o seis oraciones este comienzo: «Julia vivía sola. A medianoche encontró abierta la ventana que había cerrado, y unas marcas húmedas llegaban hasta el ropero.» Demorá lo que ocurre al abrir el ropero y no muestres la amenaza por completo.'],
              ['aplicar', 'recordar', 'analizar', 'aplicar'],
              ['El sobrenatural presenta un ser o hecho imposible (un fantasma que cierra puertas); el psicológico hace nacer el miedo de la mente del personaje (alguien que cree que lo vigilan sin pruebas).',
               'Es un detalle que anticipa el peligro antes de que aparezca; prepara al lector y aumenta la tensión.',
               'Que algo o alguien entró por la ventana y está escondido en el ropero: la ventana abierta, que vive sola y las marcas húmedas. El silencio aumenta el suspenso porque no sabemos qué es ni qué está esperando.',
               'Ejemplo posible: «Julia se acercó al ropero contando sus propios pasos. Apoyó la mano en la manija fría…». Revisá: ¿se demora el momento de abrir? ¿Hay algún indicio nuevo? ¿La amenaza se sugiere sin mostrarse entera?'],
              ['pregunta', 'pregunta', 'inferir', 'escritura']),
 '2': CARPETA(['¿Cuáles son los elementos típicos del escenario gótico? Explicá qué efecto produce cada uno.',
               '¿Por qué en el gótico se dice que el escenario funciona casi como un personaje?',
               'A: «El pasillo era feo y daba miedo.»\nB: «El pasillo olía a tierra mojada. La luz parpadeaba. Al fondo, una puerta golpeaba sin que corriera viento.»\n\nCompará las dos descripciones. ¿Cuál construye mejor la atmósfera? Explicá qué sentidos usa y qué detalle produce una duda.',
               'Describí en cinco o seis oraciones un lugar cotidiano (tu escuela de noche, una plaza vacía, un supermercado cerrado) para que se vuelva inquietante. Usá al menos tres sentidos y una personificación, y no digas que da miedo.'],
              ['aplicar', 'analizar', 'analizar', 'aplicar'],
              ['Lugar antiguo y aislado (nadie ayuda), espacios ocultos (secretos), noche y clima extremo (el peligro se oculta) y paisaje salvaje (la naturaleza supera al ser humano).',
               'Porque no es un simple fondo: encierra a los personajes, guarda secretos del pasado y acompaña o anticipa el horror.',
               'B construye mejor la atmósfera: usa el olfato (tierra mojada), la vista (luz que parpadea) y el oído (la puerta que golpea). La duda está en que golpea «sin que corriera viento». A solo dice que da miedo.',
               'Ejemplo posible: «En la escuela vacía, los pasillos guardaban el eco de pasos que ya no estaban. Olía a lavandina y a polvo…». Revisá: ¿hay tres sentidos? ¿Hay una personificación? ¿Evitaste decir que da miedo?'],
              ['pregunta', 'pregunta', 'comparar', 'escritura']),
 '3': CARPETA(['¿Qué representa el monstruo en un relato de terror? Explicá con dos monstruos conocidos.',
               '¿Qué es lo siniestro? Dalo con un ejemplo propio.',
               '«Victor creó a la criatura, la vio moverse y huyó. La criatura, sola y rechazada por todos, terminó matando a quienes él quería. Victor dedicó el resto de su vida a perseguirla.»\n\n¿Quién te parece el verdadero monstruo de la historia? Opiná y fundamentá tu respuesta con al menos dos argumentos tomados del fragmento.',
               'Escribí una escena breve, de cinco o seis oraciones, en la que algo familiar (un objeto de tu casa, una persona cercana, tu reflejo) se vuelva siniestro por un detalle mínimo.'],
              ['aplicar', 'recordar', 'analizar', 'aplicar'],
              ['Representa un miedo de su época o una parte oculta de las personas: la criatura de Frankenstein, la ciencia sin límites; el vampiro, lo extranjero que contagia.',
               'Es la inquietud que produce lo familiar cuando de pronto se vuelve extraño. Ej.: tu perro te mira y no te reconoce.',
               'Respuesta posible: Victor, porque crea a la criatura y la abandona apenas la ve, y después la persigue. La criatura se vuelve violenta por la soledad y el rechazo. También se puede sostener que los dos lo son.',
               'Ejemplo posible: «Mi mamá me sirvió la leche como todas las mañanas, pero la taza tenía mi nombre escrito con una letra que no era la suya…». Revisá: ¿lo familiar está claro al principio? ¿El detalle extraño es mínimo? ¿Evitaste explicar todo?'],
              ['pregunta', 'pregunta', 'opinar', 'escritura']),
 '4': CARPETA(['¿Qué efecto produce el narrador en primera persona en un relato de terror?',
               '¿Qué es un relato enmarcado? Explicá cómo está organizado «Frankenstein».',
               '«Ana entró al cuarto oscuro. No sabía que alguien la esperaba detrás de la cortina. Buscó la llave de la luz con la mano temblorosa.»\n\nReescribí la escena en primera persona, contada por Ana. ¿Qué información tenés que cambiar o sacar? Explicá cómo cambia lo que sabe el lector.',
               'Escribí el comienzo de un relato, de seis o siete oraciones, contado por un narrador que no es confiable: dejá al menos una pista que haga dudar de lo que cuenta y otra que haga pensar que es verdad.'],
              ['analizar', 'recordar', 'aplicar', 'aplicar'],
              ['El lector solo sabe lo que el protagonista percibe y piensa: queda encerrado en su miedo y no sabe más que él.',
               'Es una historia contada dentro de otra. En «Frankenstein», las cartas de Walton enmarcan el relato de Victor, y dentro de este la criatura cuenta su propia historia.',
               'Ejemplo: «Entré al cuarto oscuro. Busqué la llave de la luz con la mano temblorosa.» Hay que sacar que alguien la esperaba detrás de la cortina, porque Ana no lo sabe: ahora el lector tampoco lo sabe y comparte su miedo.',
               'Ejemplo posible: «Hace tres noches que no duermo, así que tal vez no deba creerme. Pero esta mañana el diario de la puerta tenía la fecha de mañana…». Revisá: ¿hay una pista de duda y otra de verdad? ¿El narrador es un personaje? ¿Queda la pregunta sin responder?'],
              ['pregunta', 'pregunta', 'transformar', 'escritura'])}


def ajustes(act, ex, car, extra=None):
    def f(M):
        M['act'] = act; M['examen'] = ex
        for n, fn in car.items(): fn(M['niveles'].setdefault(n, {}))
        if extra: extra(M)
    return f

def m2_extra(M):
    M['libro'] = LIBRO2; M['practica'] = 'Actividades generales'; M['examen_titulo'] = 'Nivel jefe: terror y novela gótica'

solo = sys.argv[1:] or ['1', '2']
if '1' in solo: guardar('contenido/lengua-2/mision-1/mision-1.json', L1, ajustes=ajustes(ACT1, EX1, CAR1))
if '2' in solo: guardar('contenido/lengua-2/mision-2/mision-2.json', L2, ajustes=ajustes(ACT2, EX2, CAR2, m2_extra))
