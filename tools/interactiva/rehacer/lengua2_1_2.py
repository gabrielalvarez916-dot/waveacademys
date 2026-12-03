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
