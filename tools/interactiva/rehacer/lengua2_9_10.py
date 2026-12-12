# -*- coding: utf-8 -*-
# Lengua y Literatura II (Avanzado, Año 2) · Misiones 9 y 10: lección interactiva (reemplaza al PDF), 4 actividades por nivel, 4 generales, examen y carpeta nueva.
# Escrito en sesión. La carpeta se reescribe (consignas para hacer en papel, sin referirse al PDF).
import sys, random
sys.path.insert(0, 'tools/interactiva'); from armar import *

AZ = random.Random(2910)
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


def pun(c, signos, *it): return m('puntuar_x', consigna=c, signos=signos, items=[{'texto': t, 'ayuda': a} for t, a in it])
def armar_(c, *it): return m('armar_x', consigna=c, items=[{'cons': a, 'piezas': p} for a, p in it])
def bcomp(c, *t): return m('completar_banco_x', consigna=c, items=[{'texto': x} for x in t])
def forma(tipo, partes): return m('formato', items=[{'tipo': tipo, 'partes': [[a, b, '', c] for a, b, c in partes]}])
def refor(c, *it): return m('transformar_x', consigna=c, items=[{'cons': a, 'texto': t, 'pide': p, 'modelo': mo, 'ayuda': h} for a, t, p, mo, h in it])
def escr(c, *it): return m('escribir_x', consigna=c, items=[{'cons': a, 'criterios': cr, 'modelo': mo} for a, cr, mo in it])

def ajustes(act, ex, car, tit):
    def f(M):
        M['act'] = act; M['examen'] = ex; M['practica'] = 'Actividades generales'; M['examen_titulo'] = tit
        for n, fn in car.items(): fn(M['niveles'].setdefault(n, {}))
    return f
# ===== MISIÓN 9 · PREDICATIVO Y VOZ PASIVA
L9 = {}
L9['1'] = {'temas': [
 T('Ser, estar, parecer',
   colores(('El club', 'La cancha {{está|une el sujeto con su estado}} {{embarrada|dice cómo está la cancha}}.'), ('El examen', 'Las consignas {{parecen|une el sujeto con una impresión}} {{sencillas|dice cómo parecen}}.'), ('La abuela', 'Mi abuela {{es|une el sujeto con una cualidad}} {{costurera|dice qué es}}.')),
   eleg('Elegí el verbo copulativo que completa cada idea.', [('El agua del termo ___ tibia, la toqué recién.', ['está', 'corre', 'llega'], 'Buscá el verbo que solo une.'), ('Ese perro ___ manso, aunque no lo conozco.', ['parece', 'ladra', 'salta'], 'Es una impresión.'), ('Los murciélagos ___ mamíferos.', ['son', 'vuelan', 'duermen'], 'Es una característica permanente.')]),
   ('Verbos copulativos', 'Los verbos copulativos, como ser, estar y parecer, sirven para unir al sujeto con una cualidad, una identidad o un estado.'),
   'No aportan casi ningún significado propio: lo importante de la oración queda en la palabra que viene después. Por eso una frase como «La cancha está» resulta incompleta. Ser suele indicar lo que algo es, estar un estado pasajero y parecer una impresión.',
   ['ser: identidad o cualidad.', 'estar: estado.', 'parecer: impresión.']),
 T('El predicativo y la concordancia',
   ora(([['Tus zapatillas', 'sujeto'], ['están', 'verbo copulativo'], ['mojadas.', 'predicativo']], 'Zapatillas es femenino plural y el predicativo también.'), ([['El pasillo', 'sujeto'], ['parecía', 'verbo copulativo'], ['oscuro.', 'predicativo']], 'Masculino singular en las dos puntas.')),
   unir('Uní cada sujeto con el predicativo que concuerda con él.', [('Las ventanas del aula están', 'empañadas'), ('El mate está', 'frío'), ('La sopa parece', 'salada'), ('Los guantes son', 'nuevos')], [('Las noches de invierno son', 'largas'), ('El camino parece', 'corto'), ('La mochila está', 'pesada'), ('Los vasos están', 'limpios')]),
   ('Predicativo subjetivo obligatorio', 'Es la palabra o construcción que completa a un verbo copulativo y dice cómo es, cómo está o qué es el sujeto.'),
   'Como habla del sujeto, copia su género y su número. Para reconocerlo se puede reemplazar por «lo», que no cambia aunque el predicativo sea femenino o plural: «Están mojadas» pasa a «Lo están». Si se quita, la oración queda sin terminar.',
   ['Concuerda con el sujeto.', 'Se reemplaza por «lo».', 'No se puede quitar.']),
 T('Copulativo o no',
   forma('el mismo verbo con dos usos', [('Une', 'Mi papá está cansado.', '«cansado» dice cómo está: es predicativo.'), ('Ubica', 'Mi papá está en la cocina.', '«en la cocina» dice dónde: no es predicativo.'), ('Une', 'La tarta parece rica.', '«rica» describe a la tarta.'), ('Muestra', 'Apareció una tarta.', '«apareció» cuenta algo que pasa.')]),
   mx('Tocá las oraciones que tienen predicativo subjetivo obligatorio.', '[[El cuaderno está roto.|1]] [[El cuaderno está en el banco.|0]] [[Mi vecino es electricista.|1]] [[Mi vecino salió temprano.|0]]', '[[La tele está encendida.|1]] [[La fiesta es en el patio.|0]] [[Ese chiste parece viejo.|1]] [[El gato duerme.|0]]'),
   ('Predicativo y circunstancial', 'El predicativo dice cómo o qué es el sujeto, mientras que el circunstancial indica dónde, cuándo o de qué modo ocurre algo.'),
   'El verbo «estar» no siempre es copulativo. Cuando señala un lugar, significa encontrarse y lo que sigue es un circunstancial. Una pregunta ayuda: si la respuesta es «dónde», es lugar; si describe al sujeto y admite «lo», es predicativo.',
   ['¿Cómo o qué? Predicativo.', '¿Dónde o cuándo? Circunstancial.', 'Probar con «lo».'])],
 'recuerda': [
  R('Copulativos', 'Son verbos que unen al sujeto con lo que se dice de él.', 'ser, estar, parecer'),
  R('Predicativo obligatorio', 'Completa al verbo copulativo y describe o identifica al sujeto de la oración.', 'La cancha está embarrada.'),
  R('Concordancia', 'El predicativo toma el mismo género y número que tiene el sujeto.', 'ventanas empañadas'),
  R('Prueba del «lo»', 'El predicativo puede reemplazarse por «lo» sin importar su género o número.', 'Están mojadas → Lo están')]}
L9['2'] = {'temas': [
 T('Un dato que se suma',
   transf('Oración', ('La salida', 'Los chicos volvieron del campamento.', 'La oración está completa.', [('Los chicos volvieron {{agotados}} del campamento.', 'Se suma cómo volvieron.'), ('Las chicas volvieron {{agotadas}} del campamento.', 'Cambia el sujeto y cambia el predicativo.')], 'Se puede quitar, pero cuenta algo importante.')),
   clas('¿Se puede quitar la palabra destacada sin que la oración quede incompleta?', ['Sí: no obligatorio', 'No: obligatorio'], [['Nora entró DESCALZA', 0], ['Nora está DESCALZA', 1], ['El tren llegó REPLETO', 0], ['El tren parecía REPLETO', 1], ['Dormimos TRANQUILOS', 0], ['Somos TRANQUILOS', 1]]),
   ('Predicativo no obligatorio', 'Es el que acompaña a un verbo de acción, describe a un sustantivo y puede quitarse sin que la oración quede incompleta.'),
   'Une dos informaciones en una sola oración: qué se hizo y en qué estado estaba alguien al hacerlo. En lugar de escribir dos oraciones separadas sobre los chicos y su cansancio, todo queda reunido en una sola. Al concordar con el sustantivo, muestra con claridad de quién habla.',
   ['Verbo de acción.', 'Se puede quitar.', 'Condensa dos ideas.']),
 T('No confundirlo con un adverbio',
   colores(('Predicativo', 'La nadadora salió {{feliz|describe a la nadadora y varía en número}} del agua.'), ('Adverbio', 'La nadadora salió {{rápido|dice cómo fue la salida y no cambia}} del agua.'), ('Plural', 'Las nadadoras salieron {{felices|cambió con el sujeto}} y {{rápido|quedó igual}}.')),
   compl('Elegí la forma correcta de cada predicativo o adverbio.', 'Las viajeras llegaron [[dormidas/dormido/dormidos]] a la terminal.', 'Mis hermanos comen [[rápido/rápidos/rápidas]].', 'La perra esperó [[quieta/quieto/quietas]] junto a la puerta.', 'Las luces se apagaron [[temprano/tempranas/tempranos]].'),
   ('Prueba del cambio', 'Para distinguirlos se cambia el género o el número del sustantivo y se observa si la palabra dudosa cambia también.'),
   'El adverbio modifica solo al verbo y es invariable. El predicativo mira a dos lados: acompaña a la acción y además concuerda con un sustantivo. Esta prueba funciona con casi todos los casos y evita decidir por cómo suena la palabra.',
   ['Si cambia, es predicativo.', 'Si no cambia, es adverbio.', 'Probar con femenino o plural.']),
 T('Cuando describe al objeto',
   ora(([['El árbitro', 'sujeto'], ['declaró', 'verbo'], ['ganadores', 'predicativo del objeto'], ['a los visitantes.', 'objeto directo']], '«ganadores» habla de los visitantes.'), ([['Encontramos', 'verbo (sujeto: nosotros)'], ['vacía', 'predicativo del objeto'], ['la heladera.', 'objeto directo']], '«vacía» habla de la heladera.')),
   eleg('Elegí a quién describe el predicativo.', [('El nene dejó limpios los pinceles.', ['A los pinceles', 'Al nene', 'A nadie'], 'Mirá el número.'), ('La entrenadora vio nerviosas a las jugadoras.', ['A las jugadoras', 'A la entrenadora', 'Al partido'], 'Nerviosas es plural.'), ('Mi tía escuchó emocionada el himno.', ['A mi tía', 'Al himno', 'A los dos'], 'Femenino singular.')]),
   ('Predicativo del objeto', 'Cuando el predicativo describe a quien recibe la acción, concuerda con el objeto directo en lugar de concordar con el sujeto.'),
   'Aparece mucho con verbos como encontrar, dejar, ver, declarar o considerar. Para saber de quién habla hay que mirar la concordancia. Si sujeto y objeto tienen igual género y número, conviene reordenar la oración para que no quede ambigua.',
   ['Concuerda con el objeto directo.', 'Encontrar, dejar, ver, declarar.', 'Cuidar la ambigüedad.'])],
 'recuerda': [
  R('No obligatorio', 'Acompaña a un verbo de acción y se puede quitar de la oración.', 'Volvieron agotados.'),
  R('Frente al adverbio', 'El predicativo cambia con el sustantivo y el adverbio queda siempre igual.', 'felices / rápido'),
  R('Del sujeto', 'Describe a quien hace la acción y concuerda con esa persona o cosa.', 'Nora entró descalza.'),
  R('Del objeto', 'Describe a quien recibe la acción y concuerda con el objeto directo.', 'Dejó limpios los pinceles.')]}
L9['3'] = {'temas': [
 T('El mismo hecho, dos focos',
   ora(([['La cocinera', 'sujeto agente'], ['preparó', 'verbo en activa'], ['el guiso.', 'objeto directo']], 'Activa: el sujeto hace la acción.'), ([['El guiso', 'sujeto paciente'], ['fue preparado', 'ser + participio'], ['por la cocinera.', 'complemento agente']], 'Pasiva: el sujeto recibe la acción.')),
   etiq('Etiquetá las partes de cada oración pasiva.', '[[La pared|sujeto paciente]] [[fue pintada|verbo en pasiva]] [[por los vecinos|complemento agente]].', '[[Los premios|sujeto paciente]] [[serán entregados|verbo en pasiva]] [[por la directora|complemento agente]].'),
   ('Voz activa y voz pasiva', 'En la voz activa el sujeto realiza la acción y en la voz pasiva el sujeto es quien la recibe o la padece.'),
   'Las dos formas cuentan lo mismo, pero ordenan la atención de otra manera. Si interesa quién actuó, conviene la activa. Si interesa lo que resultó afectado, como una obra, un edificio o un premio, la pasiva lo pone en primer lugar.',
   ['Activa: el sujeto hace.', 'Pasiva: el sujeto recibe.', 'Mismo hecho, distinto foco.']),
 T('Las piezas de la pasiva',
   forma('una noticia del club', [('Sujeto paciente', 'La pileta', 'Recibe la acción.'), ('Ser', 'La pileta fue', 'Marca el tiempo y el número.'), ('Participio', 'La pileta fue inaugurada', 'Concuerda con el sujeto.'), ('Agente', 'La pileta fue inaugurada por el intendente.', 'Dice quién lo hizo; puede faltar.')]),
   armar_('Armá cada oración en voz pasiva.', ('Con agente.', ['El trofeo', 'fue ganado', 'por las chicas', 'de tercero.']), ('En futuro.', ['Las aulas', 'serán pintadas', 'durante', 'el receso.']), ('En presente.', ['El pan', 'es amasado', 'cada mañana', 'por mi tío.'])),
   ('Estructura pasiva', 'La voz pasiva se forma con el verbo ser conjugado más un participio que concuerda en género y número con el sujeto.'),
   'El verbo ser es el que indica el tiempo: es, fue, será. El participio termina casi siempre en -ado o -ido, aunque hay irregulares como escrito, hecho o roto. El agente se introduce con «por» y se puede omitir.',
   ['ser + participio.', 'El tiempo lo marca «ser».', 'Agente con «por», opcional.']),
 T('Elegir la voz según el propósito',
   marcar('Aviso', ('Calle cortada', 'La calle {{fue cerrada|pasiva sin agente: importa el corte}} desde temprano.', 'No hace falta decir quién.'), ('Ganadora', 'El concurso {{fue ganado por Iara|pasiva: el foco está en el concurso}}.', 'El agente queda al final.'), ('Responsable', 'Iara {{ganó el concurso|activa: el foco está en Iara}}.', 'Se destaca quién actuó.')),
   clas('¿Activa o pasiva?', ['Activa', 'Pasiva'], [['El viento movió las hamacas', 0], ['Las hamacas fueron movidas', 1], ['La biblioteca presta libros', 0], ['Los libros son prestados', 1], ['Abrirán el comedor', 0], ['El comedor será abierto', 1]]),
   ('Propósito comunicativo', 'La elección de la voz depende de qué se quiere destacar: a quien actúa, a lo afectado o el hecho en sí mismo.'),
   'En carteles, noticias e informes la pasiva sin agente es frecuente porque el autor no se conoce o no interesa. Usarla para todo vuelve el texto pesado. Y cuando ocultar al responsable puede confundir al lector, es mejor escribir en activa.',
   ['Pasiva: destaca lo afectado.', 'Activa: destaca a quien actúa.', 'No abusar de la pasiva.'])],
 'recuerda': [
  R('Activa', 'El sujeto es quien realiza la acción que expresa el verbo.', 'La cocinera preparó el guiso.'),
  R('Pasiva', 'El sujeto recibe la acción y el verbo lleva ser más participio.', 'El guiso fue preparado.'),
  R('Complemento agente', 'Indica quién hizo la acción en una pasiva y empieza con la palabra por.', 'por la cocinera'),
  R('Participio', 'Forma verbal que en la pasiva concuerda en género y número con el sujeto.', 'aulas pintadas')]}
L9['4'] = {'temas': [
 T('De activa a pasiva',
   transf('Oración', ('El acto', 'Los alumnos ensayan la canción.', 'El objeto directo es «la canción».', [('{{La canción}}…', 'El objeto pasa a ser sujeto.'), ('La canción {{es ensayada}}…', 'ser en presente + participio.'), ('La canción es ensayada {{por los alumnos}}.', 'El sujeto pasa a agente.')], 'El tiempo no cambia.')),
   refor('Pasá cada oración a voz pasiva.', ('Conservá el tiempo pasado.', 'El cartero entregó las cartas.', [['las cartas'], ['fueron'], ['entregadas'], ['por el cartero']], 'Las cartas fueron entregadas por el cartero.', 'El objeto pasa adelante.'), ('Conservá el tiempo futuro.', 'La comisión revisará el proyecto.', [['el proyecto'], ['será'], ['revisado'], ['por la comisión']], 'El proyecto será revisado por la comisión.', '«ser» en futuro.')),
   ('Transformación a pasiva', 'Para pasar a pasiva, el objeto directo se vuelve sujeto, el verbo usa ser con participio y el sujeto pasa a agente.'),
   'Solo se pueden transformar las oraciones que tienen objeto directo. El verbo ser copia el tiempo del verbo original y toma el número del nuevo sujeto. El participio concuerda también en género. Al final conviene releer para comprobar el sentido.',
   ['1. Objeto → sujeto.', '2. ser + participio.', '3. Sujeto → agente con «por».']),
 T('De pasiva a activa',
   revis(('Cambio hecho por un compañero', '«El mapa fue dibujado por Ema» → Por Ema dibuja el mapa.', [('El agente pasó a sujeto', True), ('Se quitó la preposición «por»', False, 'va «Ema», sin «por»'), ('Se conservó el tiempo', False, 'era pasado: «dibujó»'), ('El sujeto viejo volvió a objeto', True)], 'Ema dibujó el mapa.')),
   orden('Ordená los pasos para volver a la voz activa.', ['Encontrar el complemento agente', 'Convertirlo en sujeto sin «por»', 'Conjugar el verbo en el mismo tiempo', 'Pasar el sujeto paciente a objeto'], ['Ubicar quién lo hizo', 'Ponerlo adelante', 'Armar el verbo', 'Ubicar lo que recibió la acción']),
   ('Vuelta a la activa', 'Al volver a la activa, el agente recupera el lugar de sujeto y lo que era sujeto paciente queda como objeto directo.'),
   'El verbo principal se conjuga a partir del participio y toma el tiempo que tenía ser. Si la pasiva no nombra al agente, hay que reponerlo según el contexto o usar un sujeto en plural sin nombrar, como en «cerraron la calle».',
   ['El agente pierde «por».', 'Mismo tiempo que «ser».', 'Sin agente: «cerraron…».']),
 T('Lo que no se puede pasar',
   forma('tres pruebas antes de transformar', [('Tiene objeto', 'Luz abrió la caja. → La caja fue abierta por Luz.', 'Hay objeto directo: se puede.'), ('Sin objeto', 'Luz bostezó.', 'No hay nada que pase a sujeto.'), ('Copulativo', 'Luz está contenta.', 'No hay acción sobre un objeto.'), ('Lugar', 'Luz caminó por la plaza.', '«por la plaza» es lugar, no agente.')]),
   bcomp('Completá la pasiva con las palabras del banco.', 'La puerta [[fue]] abierta [[por]] el sereno.', 'Los carteles serán [[colocados]] por la [[comisión]].'),
   ('Condición para transformar', 'Una oración activa puede pasar a voz pasiva cuando tiene un verbo de acción acompañado por un objeto directo.'),
   'Antes de transformar conviene buscar el objeto preguntando qué o a quién recibe la acción. Los verbos copulativos y los que no llevan objeto quedan como están. Tampoco toda construcción con «por» es un agente: puede indicar lugar, causa o tiempo.',
   ['Sin objeto, no hay pasiva.', '«por» no siempre es agente.', 'Buscar: ¿qué? ¿a quién?'])],
 'recuerda': [
  R('Objeto directo', 'Es lo que recibe la acción y pasa a ser sujeto en la pasiva.', 'ensayan la canción'),
  R('Mismo tiempo', 'El verbo ser de la pasiva repite el tiempo del verbo original.', 'entregó → fueron entregadas'),
  R('Vuelta a activa', 'El agente vuelve a ser sujeto y se le quita la palabra por.', 'por Ema → Ema'),
  R('Sin pasiva', 'Las oraciones sin objeto directo no admiten transformación a voz pasiva.', 'Luz bostezó.')]}

ACT9 = {
'1': [
 CLA('[[esquema]] Ubicá cada oración según lo que dice la parte que sigue al verbo.', ['Cómo está', 'Qué es', 'Dónde está'], [('El colectivo está lleno.', 0), ('Mi madrina es enfermera.', 1), ('Las llaves están en el cajón.', 2), ('La pizza está fría.', 0), ('Ese edificio es un museo.', 1), ('Los remos están junto al bote.', 2)], 'Solo las dos primeras columnas tienen predicativo.', 'analizar'),
 TOK('[[oracion:Sujeto,Verbo,Predicativo]] Armá la oración en la que el predicativo concuerda con su sujeto.', ['Las sábanas', 'parecen', 'recién lavadas.'], ['Las sábanas', 'parecen', 'recién lavadas.'], 'Femenino plural en las dos puntas.'),
 TAP('[[error]] Tocá la oración que tiene un error de concordancia.', ['El cielo está despejado.', 'Las veredas parecen resbaladizo.', 'Los perros son guardianes.'], 1, '«Veredas» pide «resbaladizas».'),
 FB('Completá la prueba: en «Mis primas son veloces», el predicativo es ___ y se puede reemplazar así: «Mis primas ___ son».', ['veloces', 'lo'], '«Lo» reemplaza al predicativo sin cambiar.')],
'2': [
 MC('[[comparar]] ¿En cuál la palabra final habla del estado de las ciclistas y no solo de la forma de pedalear?', ['A: | «Las ciclistas pedalearon | preocupadas.»', 'B: | «Las ciclistas pedalearon | despacio.»', 'C: | «Las ciclistas pedalearon | mucho.»'], 'A: | «Las ciclistas pedalearon | preocupadas.»', 'Concuerda con ciclistas: es predicativo.', 'analizar'),
 UNI('[[causas]] Uní cada oración con aquello que describe la palabra destacada.', [('Dejé ABIERTO el frasco', 'el frasco'), ('Vimos CANSADOS a los bomberos', 'los bomberos'), ('Ana escribió CONCENTRADA el cuento', 'Ana'), ('Pintó AZUL la bicicleta', 'la bicicleta')], 'La concordancia muestra a quién describe.', 'analizar'),
 SA('Uní las dos ideas en una sola oración con predicativo no obligatorio: «Los hinchas salieron del estadio. Estaban roncos.»', ['Los hinchas salieron roncos del estadio.', 'Los hinchas salieron roncos del estadio', 'Los hinchas salieron del estadio roncos.', 'Los hinchas salieron del estadio roncos'], 'Se condensa la información.'),
 TF('En «Las gallinas corrieron rápido», «rápido» es un predicativo porque va después del verbo.', 'Falso', 'No concuerda con gallinas: es un adverbio.', 'error')],
'3': [
 CLA('[[esquema]] Ubicá cada fragmento de las pasivas según su función.', ['Sujeto paciente', 'Verbo', 'Agente'], [('El puente (fue reparado por obreros)', 0), ('serán elegidos', 1), ('por el jurado', 2), ('La merienda (es servida por Rosa)', 0), ('fue escrito', 1), ('por una vecina', 2)], 'Cada pieza cumple una función.'),
 MC('[[comparar]] Un cartel quiere avisar que no hay agua, sin importar quién la cortó. ¿Cuál conviene?', ['Uno: | «El agua fue cortada | en todo el edificio.»', 'Dos: | «El plomero Ramiro cortó el agua | en todo el edificio.»', 'Tres: | «El plomero Ramiro | es muy prolijo.»'], 'Uno: | «El agua fue cortada | en todo el edificio.»', 'La pasiva sin agente destaca lo afectado.', 'analizar'),
 TAP('[[error]] Tocá la oración pasiva mal construida.', ['La torta fue decorada por Ciro.', 'Las fotos fue publicadas ayer.', 'El himno será cantado por todos.'], 1, '«Las fotos» pide «fueron publicadas».'),
 ORD('[[etapas]] Ordená las piezas de una pasiva completa, empezando por quien recibe la acción.', ['Las donaciones', 'serán repartidas', 'por los voluntarios', 'del comedor.'], 'Sujeto paciente, verbo y agente.')],
'4': [
 CLA('[[esquema]] ¿Se puede pasar a voz pasiva? Ubicá cada oración.', ['Se puede', 'No se puede'], [('Mi hermana armó el rompecabezas.', 0), ('El bebé llora.', 1), ('Los bomberos apagaron el fuego.', 0), ('La tarde está linda.', 1), ('El jurado premiará el dibujo.', 0), ('Caminamos por el muelle.', 1)], 'Hace falta un objeto directo.', 'analizar'),
 FB('Completá la pasiva de «El veterinario curó a la gata»: «La gata ___ ___ por el veterinario».', ['fue', 'curada'], 'Pasado de «ser» y participio en femenino.'),
 TOK('[[oracion:Sujeto,Verbo,Objeto]] Armá en voz activa: «Las redes serán tejidas por los pescadores».', ['Los pescadores', 'tejerán', 'las redes.'], ['Los pescadores', 'tejerán', 'las redes.'], 'El agente vuelve a sujeto y el tiempo sigue en futuro.'),
 KWIA('Un compañero pasó «Los perros siguieron el rastro» a «El rastro es seguido por los perros». Explicá qué error cometió y escribí la versión correcta.', 'Cambió el tiempo verbal: la activa está en pasado (siguieron) y la pasiva quedó en presente (es seguido). Lo correcto es «El rastro fue seguido por los perros».', 'Se valora que identifique el cambio de tiempo y escriba la pasiva en pasado.', 'error')],
'5': [
 escape(MC('Relámpago. ¿Qué palabra introduce el complemento agente en la voz pasiva?', ['por', 'con', 'para'], 'por', 'El agente entra con «por».')),
 MEM('Relámpago. Uní cada término con su ejemplo.', [('copulativo', 'parecer'), ('predicativo', 'está roto'), ('agente', 'por Sol'), ('participio', 'cantado')], 'Los conceptos de la misión.'),
 sopa(['SUJETO', 'AGENTE', 'PASIVA', 'ACTIVA', 'ESTAR', 'PARECER'], 'Encontrá seis palabras de la misión.', 'Predicativo y voz.'),
 TF('Relámpago. Toda oración activa se puede pasar a voz pasiva.', 'Falso', 'Se necesita un objeto directo.', 'error')]}

EX9 = [
 [1, MC('¿En cuál de estas oraciones «está» funciona como verbo copulativo?', ['La heladera está descompuesta.', 'La heladera está en el pasillo.', 'La heladera está junto a la mesa.'], 'La heladera está descompuesta.', 'Dice cómo está, no dónde.', 'analizar')],
 [1, FB('Completá el predicativo que concuerda: «Las medialunas parecen ___» (crocante).', ['crocantes'], 'Plural como el sujeto.')],
 [1, TAP('Tocá la oración que no tiene predicativo.', ['Tu idea es genial.', 'Los patos están en la laguna.', 'La siesta fue corta.'], 1, '«en la laguna» indica lugar.')],
 [2, CLA('Ubicá la palabra destacada.', ['Predicativo', 'Adverbio'], [('Llegaron EMPAPADAS las chicas', 0), ('Llegaron TARDE las chicas', 1), ('El nene comió SERIO', 0), ('El nene comió POCO', 1)], 'El predicativo concuerda.', 'analizar')],
 [2, MC('En «El jurado consideró excelentes las maquetas», ¿a quién describe «excelentes»?', ['A las maquetas', 'Al jurado', 'A nadie'], 'A las maquetas', 'Concuerda con el objeto directo.', 'analizar')],
 [2, SA('Escribí en femenino plural: «El alumno entró apurado».', ['Las alumnas entraron apuradas.', 'Las alumnas entraron apuradas'], 'El predicativo cambia con el sujeto.')],
 [3, MS('Marcá las oraciones que están en voz pasiva.', ['El gol fue festejado por el barrio.', 'Las ventanas son lavadas cada mes.', 'El barrio festejó el gol.', 'La fiesta fue muy divertida.'], ['El gol fue festejado por el barrio.', 'Las ventanas son lavadas cada mes.'], 'La pasiva usa ser + participio de una acción.', 'analizar')],
 [3, FB('Completá en futuro: «Las vacunas ___ ___ por la enfermera» (aplicar).', [['serán'], ['aplicadas']], '«Ser» en futuro y participio concordado.')],
 [3, TF('En una oración pasiva es obligatorio decir quién hizo la acción.', 'Falso', 'El agente puede faltar.')],
 [4, MC('¿Cuál es la voz activa de «La trampa fue descubierta por el zorro»?', ['El zorro descubrió la trampa.', 'El zorro descubre la trampa.', 'La trampa descubrió al zorro.'], 'El zorro descubrió la trampa.', 'Mismo tiempo y mismo sentido.')],
 [4, ORD('Ordená los pasos para pasar de activa a pasiva.', ['Encontrar el objeto directo', 'Ponerlo como sujeto', 'Armar ser con el participio', 'Agregar el agente con «por»'], 'Ese orden asegura la concordancia.')],
 [4, KW('Explicá por qué «Los chicos se reían» no puede pasarse a voz pasiva.', [['objeto', 'recibe', 'nada'], ['no', 'sin', 'falta']], 'No tiene objeto directo que pueda pasar a sujeto.', 2, 'analizar')]]

CAR9 = {
 '1': CARPETA(['¿Por qué se llaman copulativos los verbos ser, estar y parecer? Explicalo con un ejemplo tuyo.', 'Un compañero afirma que todo lo que va después de «está» es predicativo. ¿Tiene razón? Justificá con dos casos.', 'Anotaciones de un paseo: la laguna está quieta; las garzas están en la orilla; el guía es paciente; los botes parecen viejos.\n\nSeparalas en las que tienen predicativo y las que no, y justificá con la prueba del «lo».', 'Describí tu plaza o tu cuadra en cinco o seis oraciones con al menos cuatro predicativos obligatorios distintos.'],
   ['analizar', 'analizar', 'aplicar', 'aplicar'], ['Porque unen el sujeto con lo que se dice de él. Ej.: «El banco está roto».', 'No: en «está roto» hay predicativo, pero en «está en el patio» es un lugar.', 'Con predicativo: la laguna está quieta, el guía es paciente, los botes parecen viejos (lo está, lo es, lo parecen). Sin predicativo: las garzas están en la orilla.', 'Ejemplo posible: «Los árboles son altos. La fuente está seca.» Revisá: ¿hay cuatro predicativos? ¿Concuerdan? ¿Usaste más de un verbo copulativo?'], ['pregunta', 'pregunta', 'gramatica', 'escritura']),
 '2': CARPETA(['¿Cómo podés comprobar si una palabra es predicativo o adverbio? Aplicalo a un ejemplo.', '¿Qué problema de sentido tiene «Marta miró a Sofía preocupada» y cómo lo arreglarías?', '«La delegación llegó. Estaba entusiasmada. El público recibió a los atletas. El público estaba emocionado.»\n\nReescribí el párrafo en dos oraciones usando predicativos no obligatorios y señalalos.', 'Contá una llegada a meta en seis oraciones usando tres predicativos no obligatorios, uno de ellos referido al objeto directo.'],
   ['analizar', 'analizar', 'aplicar', 'aplicar'], ['Se cambia género o número del sustantivo: si la palabra cambia, es predicativo.', 'No se sabe quién estaba preocupada. «Marta, preocupada, miró a Sofía» o «Marta miró a Sofía, que estaba preocupada».', '«La delegación llegó entusiasmada. El público recibió emocionado a los atletas.» Predicativos: entusiasmada y emocionado.', 'Ejemplo posible: «Julián cruzó agotado la línea. Sus amigos lo vieron feliz.» Revisá: ¿se pueden quitar? ¿Concuerdan? ¿Hay uno del objeto?'], ['pregunta', 'pregunta', 'transformar', 'escritura']),
 '3': CARPETA(['¿Cuándo conviene usar voz pasiva sin agente? Da un ejemplo tuyo.', 'Si un informe dice «Los vidrios fueron rotos», ¿qué información falta y por qué puede importar?', 'Versión 1: «El municipio cerró el balneario.»\nVersión 2: «El balneario fue cerrado.»\n\nCompará las dos: qué destaca cada una, qué se pierde y cuál usarías en un cartel.', 'Escribí una noticia breve de cinco oraciones sobre una inauguración, con dos oraciones en pasiva y el resto en activa.'],
   ['analizar', 'analizar', 'analizar', 'aplicar'], ['Cuando no se sabe o no importa quién actuó. Ej.: «La calle fue asfaltada».', 'Falta quién los rompió; importa para saber quién se hace cargo.', 'La primera destaca al municipio; la segunda, al balneario y oculta quién decidió. En un cartel sirve la segunda.', 'Ejemplo posible: «La sala de lectura fue inaugurada ayer. Los vecinos llevaron libros.» Revisá: ¿hay dos pasivas? ¿Concuerda el participio? ¿Se entiende quién actuó cuando importa?'], ['pregunta', 'pregunta', 'comparar', 'escritura']),
 '4': CARPETA(['¿Qué tiene que tener una oración activa para poder pasarla a voz pasiva?', '¿Por qué «Paseamos por el parque» no tiene complemento agente aunque use «por»?', '«Activa: Las abuelas cocinaron los pastelitos. Pasiva de un alumno: Los pastelitos es cocinado por las abuelas.»\n\nRevisá la transformación: marcá cada error, explicalo y escribí la versión correcta.', 'Inventá tres oraciones activas sobre un taller de tu escuela, pasalas a pasiva y explicá qué cambió en una de ellas.'],
   ['recordar', 'analizar', 'error', 'aplicar'], ['Un objeto directo.', 'Porque «por el parque» indica lugar, no quién hace la acción.', 'Errores: número del verbo, concordancia del participio y tiempo. Correcto: «Los pastelitos fueron cocinados por las abuelas».', 'Ejemplo posible: «El profe repartió los delantales → Los delantales fueron repartidos por el profe.» Revisá: ¿todas tenían objeto directo? ¿Se conservó el tiempo? ¿Concuerda el participio?'], ['pregunta', 'pregunta', 'revisar', 'escritura'])}
# ===== MISIÓN 10 · LA CRÓNICA
L10 = {}
L10['1'] = {'temas': [
 T('Noticia y crónica',
   forma('el mismo hecho contado de dos maneras', [('Noticia', 'El club inauguró ayer su huerta comunitaria.', 'Va directo al dato principal.'), ('Crónica: comienzo', 'Todavía había tierra en las uñas cuando sonó el primer aplauso.', 'Arranca con una escena.'), ('Crónica: desarrollo', 'Primero llegaron los chicos; después, las regaderas.', 'Sigue el orden del tiempo.'), ('Crónica: cierre', 'Nadie quería irse sin regar una vez más.', 'Deja una impresión.')]),
   clas('¿A qué género se parece más cada frase?', ['Noticia', 'Crónica'], [['La escuela suspendió las clases por un corte de luz.', 0], ['El pasillo se llenó de susurros y linternas.', 1], ['El torneo reunió a doce equipos.', 0], ['Cuando cayó la primera pelota, contuvimos el aire.', 1], ['La muestra abrirá de lunes a viernes.', 0], ['Entre cuadro y cuadro, olía a pintura fresca.', 1]]),
   ('Crónica', 'La crónica es un relato de hechos reales que sigue el orden del tiempo y deja ver la mirada de quien los cuenta.'),
   'Comparte con la noticia el compromiso con lo que ocurrió de verdad. Se diferencia en la forma: la noticia adelanta lo más importante y mantiene distancia, mientras la crónica reconstruye el recorrido con escenas, detalles e impresiones que acercan al lector.',
   ['Hechos reales.', 'Orden temporal.', 'Mirada personal.']),
 T('Detalles que hacen ver',
   colores(('La vista', 'El mantel {{a cuadros rojos|detalle que se ve}} flameaba en la mesa.'), ('El oído', 'Desde el fondo llegaba {{el golpeteo de los tambores|detalle que se oye}}.'), ('El olfato', 'La cocina olía {{a pan recién horneado|detalle que se huele}}.')),
   mx('Tocá las frases que muestran con los sentidos en lugar de calificar.', '[[Las zapatillas rechinaban sobre el piso.|1]] [[El partido fue muy bueno.|0]] [[El aire olía a lluvia.|1]] [[La gente estaba bien.|0]]', '[[Las banderines verdes chocaban entre sí.|1]] [[Todo resultó lindo.|0]] [[Un nene gritaba desde los hombros de su papá.|1]] [[Fue interesante.|0]]'),
   ('Detalle sensorial', 'Es un dato concreto que se percibe con la vista, el oído, el olfato, el tacto o el gusto y ayuda a imaginar.'),
   'Decir que algo fue lindo entrega una conclusión sin pruebas. En cambio, contar qué se veía o sonaba permite que el lector llegue solo a esa sensación. No hace falta llenar el texto: uno o dos detalles bien elegidos alcanzan para cada momento.',
   ['Mostrar antes que calificar.', 'Usar más de un sentido.', 'Elegir pocos y precisos.']),
 T('El esqueleto temporal',
   ora(([['Antes de que abrieran,', 'momento inicial'], ['ya había cola.', 'hecho']], 'Las marcas ubican al lector.'), ([['Al rato,', 'momento intermedio'], ['se largó a llover;', 'hecho'], ['al final,', 'momento de cierre'], ['salió el sol.', 'hecho']], 'Cada marca hace avanzar el relato.')),
   armar_('Armá cada oración de la crónica con la marca de tiempo adelante.', ('El comienzo.', ['Muy temprano,', 'los feriantes', 'armaron', 'sus mesas.']), ('El medio.', ['Cerca del mediodía,', 'llegó', 'la banda', 'del barrio.']), ('El cierre.', ['Cuando oscureció,', 'quedaron', 'solo', 'los barrenderos.'])),
   ('Marcadores temporales', 'Son palabras o expresiones que indican cuándo ocurre cada cosa y permiten seguir el orden en que avanzan los hechos.'),
   'Sin ellos, los sucesos parecen amontonados. «Primero», «mientras tanto», «un rato después» o «al anochecer» funcionan como carteles en un camino. Conviene variarlos para que el texto no repita «después» en cada oración y el ritmo se sienta.',
   ['antes, mientras, después.', 'al rato, al final, al anochecer.', 'Variar las marcas.'])],
 'recuerda': [
  R('Crónica', 'Relato de hechos reales ordenados en el tiempo desde la mirada de quien narra.', 'la inauguración de una huerta'),
  R('Diferencia con noticia', 'La noticia adelanta lo principal y la crónica reconstruye el recorrido con escenas.', 'dato primero o escena primero'),
  R('Detalle sensorial', 'Dato que se percibe con los sentidos y permite imaginar el momento.', 'olía a pan'),
  R('Marcadores', 'Expresiones que ubican cada hecho en el tiempo y ordenan el relato.', 'al rato, al final')]}
L10['2'] = {'temas': [
 T('Hecho u opinión',
   marcar('Fragmento', ('El concurso de barriletes', '{{Se presentaron quince barriletes|hecho: se puede contar}}. {{El azul era una maravilla|opinión: valora}}.', 'Una se comprueba; la otra se comparte o se discute.'), ('La función', '{{La obra duró cuarenta minutos|hecho}}. {{Se pasaron volando|opinión o sensación}}.', 'El reloj no vive igual que el público.')),
   eleg('Elegí cuál es la opinión de quien narra.', [('Sobre una kermés.', ['Los juegos daban una alegría contagiosa', 'Hubo siete juegos', 'La entrada costaba un alimento'], 'Buscá la que valora.'), ('Sobre una corrida.', ['El último tramo fue heroico', 'Corrieron ochenta personas', 'La largada fue en la plaza'], '¿Se puede medir «heroico»?'), ('Sobre un recital escolar.', ['La voz de Lara erizaba la piel', 'Lara cantó dos temas', 'El recital fue en el patio'], 'Es una impresión.')]),
   ('Hecho y opinión', 'Un hecho es algo que ocurrió y puede comprobarse; una opinión es la valoración que alguien hace sobre eso que ocurrió.'),
   'En la crónica conviven sin problema, siempre que se puedan distinguir. Los números, nombres, lugares y acciones suelen ser hechos. Los adjetivos que califican, las comparaciones y las frases como «sin duda» suelen mostrar lo que piensa quien escribe.',
   ['Hecho: se comprueba.', 'Opinión: se valora.', 'Conviven, pero se distinguen.']),
 T('Quién mira y desde dónde',
   forma('dos cronistas en el mismo torneo', [('Adentro', 'Desde el banco, me temblaban las rodillas.', 'Narra en primera persona: participó.'), ('Afuera', 'Desde la tribuna, el arquero parecía diminuto.', 'Observó sin jugar.'), ('Reconstruye', 'Según los jugadores, el vestuario estaba en silencio.', 'No estuvo: usa testimonios.')]),
   etiq('Etiquetá desde dónde cuenta cada cronista.', '[[Cuando me tocó patear, no sentía las piernas|participó]]. [[Desde la vereda vimos pasar la carroza|observó]].', '[[Los vecinos recuerdan que el agua llegó a la puerta|reconstruyó]]. [[Yo cargaba las bolsas con los demás|participó]].'),
   ('Punto de vista', 'Es el lugar desde el que cuenta quien escribe: como protagonista, como observador presente o como alguien que reconstruye después.'),
   'Ese lugar decide qué se puede saber. Quien participó conoce sus sensaciones, pero no lo que pasó en la otra punta. Quien reconstruye depende de lo que le contaron y conviene que lo aclare. Reconocerlo ayuda a leer con criterio.',
   ['Participó: «yo», «nosotros».', 'Observó: estuvo y miró.', 'Reconstruyó: cita a otros.']),
 T('Las partes de una crónica',
   tabla('Cómo está armada', ['Parte', 'Qué hace'], [['título', 'despierta curiosidad'], ['comienzo', 'mete en una escena'], ['desarrollo', 'avanza en el tiempo'], ['cierre', 'deja una impresión']], 'Cada parte tiene un trabajo.'),
   unir('Uní cada fragmento con la parte a la que pertenece.', [('«La tarde en que volaron las sillas»', 'título'), ('«El primer trueno nos agarró con el mate en la mano»', 'comienzo'), ('«Media hora más tarde, el toldo no aguantó»', 'desarrollo'), ('«Desde ese día, miro el cielo antes de salir»', 'cierre')], [('«Cien narices rojas»', 'título'), ('«El telón todavía olía a humedad»', 'comienzo'), ('«Entre número y número, los payasos improvisaban»', 'desarrollo'), ('«Me fui con la cara dolorida de reír»', 'cierre')]),
   ('Estructura de la crónica', 'Suele tener un título atractivo, un comienzo que sitúa, un desarrollo que avanza en el tiempo y un cierre con impresión.'),
   'No es un molde rígido: algunas crónicas empiezan por el final y vuelven atrás. Lo que no puede faltar es que el lector sepa dónde está y qué está pasando. Al leer, identificar las partes permite ver las decisiones de quien escribió.',
   ['El título invita.', 'El comienzo sitúa.', 'El cierre deja huella.'])],
 'recuerda': [
  R('Hecho', 'Algo que ocurrió y que puede comprobarse con datos o testigos.', 'Corrieron ochenta personas.'),
  R('Opinión', 'Es la valoración personal de quien escribe sobre aquello que está contando.', 'El tramo fue heroico.'),
  R('Punto de vista', 'Es el lugar desde donde se narra: participando, observando o reconstruyendo después.', 'desde la tribuna'),
  R('Partes', 'Título, comienzo, desarrollo y cierre cumplen trabajos distintos en el texto.', 'el cierre deja una impresión')]}
L10['3'] = {'temas': [
 T('Preguntas que abren',
   transf('Pregunta', ('Sobre una inundación', '¿Tuvo miedo?', 'Se responde con sí o no.', [('¿{{Qué}} hizo cuando vio el agua?', 'Pide contar acciones.'), ('¿Qué hizo {{primero}} cuando vio entrar el agua?', 'Además ordena el relato.')], 'La pregunta abierta trae un relato.')),
   refor('Convertí cada pregunta cerrada en una abierta.', ('Empezá con «Qué».', '¿Hubo mucho ruido?', [['qué'], ['oyó|escuchó|se oía|se escuchaba']], '¿Qué se escuchaba en ese momento?', 'Pedí que describa.'), ('Empezá con «Cómo».', '¿La gente ayudó?', [['cómo'], ['gente|vecinos|personas'], ['ayud|reaccion|actu']], '¿Cómo ayudó la gente?', 'Pedí una manera.')),
   ('Pregunta abierta', 'Es la que no puede contestarse con un sí o un no y por eso invita al testigo a describir y relatar.'),
   'Las preguntas cerradas sirven para confirmar un dato puntual, como una hora o un lugar. Para reconstruir una escena hacen falta las que empiezan con qué, cómo, dónde o qué pasó después. Conviene escuchar la respuesta antes de pasar a la siguiente.',
   ['Abiertas para relatar.', 'Cerradas para confirmar.', 'Repreguntar lo que falte.']),
 T('Visto, supuesto, contado',
   colores(('Lo que vio', '{{Vi salir humo del galpón|percibido por el testigo}}.'), ('Lo que supone', '{{Para mí fue un cortocircuito|interpretación del testigo}}.'), ('Lo que le contaron', '{{Mi primo dice que explotó algo|dato de otra persona}}.')),
   clas('¿De dónde sale cada dato?', ['Lo vio u oyó', 'Lo supone', 'Se lo contaron'], [['Escuché dos bocinazos', 0], ['Creo que iba apurado', 1], ['Dice mi vecina que era rojo', 2], ['Vi la rueda pinchada', 0], ['Seguro se quedó dormido', 1], ['Me dijeron que llamaron a la grúa', 2]]),
   ('Confiabilidad del testimonio', 'Un testimonio es más firme cuando cuenta lo que la persona percibió y más débil cuando supone o repite a otros.'),
   'No significa que la persona mienta: cada uno vio desde un lugar y completa huecos sin notarlo. Por eso conviene preguntar cómo lo sabe y buscar a alguien más. En el texto, lo que no se pudo confirmar se presenta como versión.',
   ['Preguntar: ¿cómo lo sabe?', 'Comparar testimonios.', 'Presentar las versiones como tales.']),
 T('Del testimonio al texto',
   m('citar', items=[{'original': 'El agua subió tan rápido que apenas pude levantar la heladera sobre dos ladrillos.', 'cita': 'El agua subió tan rápido', 'parafrasis': 'La vecina contó que casi no tuvo tiempo de proteger la heladera', 'f': {'autor': 'Testimonio', 'anio': 2024, 'titulo': 'Entrevista a una vecina', 'editorial': 'Revista escolar'}}]),
   armar_('Armá la oración que incorpora el testimonio.', ('Cita textual después de la atribución.', ['Según el kiosquero,', 'el ruido', 'fue', '«como un trueno seco».']), ('Testimonio contado.', ['Una alumna', 'recordó', 'que todos', 'salieron en fila.']), ('Cita al comienzo.', ['«Nunca vi algo así»,', 'repetía', 'el portero', 'en la puerta.'])),
   ('Incorporar testimonios', 'Consiste en sumar la voz de un testigo al texto, citando sus palabras exactas o contándolas y diciendo quién habló.'),
   'Se citan las frases que tienen fuerza o una forma de decir particular. Los datos y las explicaciones largas se cuentan con palabras propias. En los dos casos el lector tiene que saber de quién es la información y qué relación tiene con el hecho.',
   ['Citar lo expresivo.', 'Contar lo informativo.', 'Siempre decir quién habló.'])],
 'recuerda': [
  R('Pregunta abierta', 'No admite un sí o un no y le pide al testigo que relate.', '¿Qué pasó después?'),
  R('Lo percibido', 'Lo que el testigo vio u oyó por sí mismo es el dato más firme.', 'Vi salir humo.'),
  R('Versiones', 'Lo que no pudo confirmarse se presenta como lo que alguien cuenta o supone.', 'Según su primo...'),
  R('Atribución', 'Cada testimonio entra al texto diciendo quién lo dio y cómo lo sabe.', 'Según el kiosquero')]}
L10['4'] = {'temas': [
 T('Del apunte al borrador',
   revis(('Primer borrador sobre la visita al vivero', 'Fuimos al vivero. Había plantas. Nos explicaron cosas. Volvimos.', [('Se entiende el recorrido', True), ('Hay marcas de tiempo', False, 'faltan «al llegar», «después»'), ('Aparece algún detalle de los sentidos', False, 'no se ve ni se huele nada'), ('Entra alguna voz', False, 'falta quién explicó y qué dijo')], 'Al llegar al vivero nos envolvió el olor a tierra húmeda. Después, Rosa, la encargada, nos mostró cómo separar un gajo: «Sin apuro», repetía. Volvimos con las manos verdes.')),
   escr('Escribí un comienzo de crónica cumpliendo la lista.', ('Contá la llegada a una excursión en dos oraciones.', [{'txt': 'Al menos 20 palabras', 'min': 20}, {'txt': 'Una marca de tiempo (cuando, apenas, al llegar, temprano)', 're': 'cuando|apenas|al llegar|temprano|a las'}, {'txt': 'Un detalle que se huela, se oiga o se vea', 're': 'ol[ií]|ruido|son|ve[ií]|color|voz|grit'}], 'Apenas bajamos del micro, el olor a eucalipto nos despabiló. A lo lejos se oía el grito de unos teros que no querían visitas.')),
   ('Borrador', 'Es la primera versión completa de un texto, pensada para leerla, detectar lo que falta y mejorarla antes de publicarla.'),
   'Intentar que salga perfecto de una sola vez paraliza. Conviene escribir el recorrido entero a partir de los apuntes y después mejorar por partes: primero las marcas de tiempo, luego los detalles y finalmente las voces. Así cada relectura tiene un objetivo.',
   ['Primero completo, después mejor.', 'Una mejora por vuelta.', 'Releer con ojos de lector.']),
 T('Narrar y describir',
   forma('una escena de una kermés', [('Narración', 'Mateo tiró la pelota y la torre de latas cayó.', 'Verbos en pasado que hacen avanzar.'), ('Descripción', 'Las latas, abolladas y sin etiqueta, brillaban al sol.', 'Detiene el tiempo para mostrar.'), ('Combinadas', 'La torre de latas abolladas cayó con un estruendo.', 'Avanza y muestra a la vez.')]),
   compl('Elegí la forma verbal que corresponde en cada caso.', 'De repente, el globo [[explotó/explotaba/explotará]] y todos saltaron.', 'El patio [[estaba/estuvo/estará]] lleno de guirnaldas mientras esperábamos.', 'Primero [[sonó/sonaba/suena]] la campana y entramos.', 'Las paredes [[olían/olieron/olerán]] a pintura durante toda la muestra.'),
   ('Narración y descripción', 'La narración cuenta acciones que hacen avanzar el tiempo, mientras que la descripción detiene la mirada en cómo era algo.'),
   'En pasado se apoyan en tiempos distintos. Para las acciones puntuales que se suceden se usa el pretérito perfecto simple: llegó, saltó. Para el escenario y lo que duraba, el imperfecto: había, olía. Alternarlos le da ritmo a la crónica.',
   ['Acciones: llegó, cayó.', 'Escenario: había, brillaba.', 'Alternar para dar ritmo.']),
 T('Un cierre que quede',
   ora(([['Cuando apagaron las luces,', 'momento'], ['el último globo', 'imagen'], ['seguía flotando.', 'impresión']], 'Termina con una imagen.'), ([['Volvimos en silencio,', 'acción'], ['con las rodillas sucias', 'detalle'], ['y ganas de repetir.', 'mirada']], 'Deja ver lo que significó.')),
   orden('Ordená los momentos de una crónica sobre una siembra en la escuela.', ['El título: «Manos en la tierra»', 'Llegamos con las palas todavía limpias', 'A media mañana ya había veinte pozos', 'Nos fuimos mirando atrás, por si algo ya asomaba'], ['Título que invita', 'Escena de comienzo', 'Desarrollo en el tiempo', 'Cierre con impresión']),
   ('Cierre', 'Es la última parte de la crónica, donde se deja una imagen, una frase o una reflexión breve sobre lo vivido.'),
   'No conviene resumir todo lo que ya se contó ni terminar con «y eso fue todo». Funcionan mejor una imagen final, la frase de un testigo o una idea que el hecho despertó. Tiene que ser corta para que resuene en quien lee.',
   ['No repetir el resumen.', 'Imagen, voz o idea.', 'Breve.'])],
 'recuerda': [
  R('Borrador', 'Primera versión completa que se relee y se mejora antes de publicar.', 'mejorar por vueltas'),
  R('Narrar', 'Contar las acciones que se suceden y hacen avanzar el tiempo del relato.', 'llegó, tiró, cayó'),
  R('Describir', 'Mostrar cómo era el lugar, las personas o las cosas en ese momento.', 'había guirnaldas'),
  R('Buen cierre', 'Termina con una imagen, una voz o una idea breve sin resumir.', 'el globo seguía flotando')]}

ACT10 = {
'1': [
 CLA('[[esquema]] Ubicá cada rasgo en el género al que caracteriza.', ['Noticia', 'Crónica', 'Los dos'], [('Adelanta el dato principal', 0), ('Sigue el recorrido en el tiempo', 1), ('Trabaja con hechos reales', 2), ('Evita contar impresiones', 0), ('Se detiene en sonidos y olores', 1), ('Dice dónde y cuándo ocurrió', 2)], 'Comparten lo real y difieren en la forma.', 'analizar'),
 MC('[[comparar]] ¿Cuál es un comienzo de crónica?', ['A: | «El piso vibraba | antes de que entrara la murga.»', 'B: | «La murga del barrio | actuó el sábado.»', 'C: | «La murga es un género | popular.»'], 'A: | «El piso vibraba | antes de que entrara la murga.»', 'Abre con una escena y un detalle.', 'analizar'),
 TAP('[[error]] En esta crónica real hay una línea que no corresponde. Tocala.', ['A las tres empezó a llegar gente al puente.', 'Un dragón bajó a saludar al intendente.', 'Después, la orquesta tocó dos valses.'], 1, 'La crónica no inventa hechos.'),
 FB('Completá: la crónica cuenta hechos ___ y los ordena según el ___.', [['reales'], ['tiempo']], 'Son sus dos rasgos centrales.')],
'2': [
 CLA('[[esquema]] Ubicá cada frase de una crónica sobre una nevada.', ['Hecho', 'Opinión'], [('Nevó durante tres horas.', 0), ('El paisaje parecía un regalo.', 1), ('Se cortó la ruta vieja.', 0), ('Fue la tarde más mágica.', 1), ('Los bomberos repartieron sal.', 0), ('Daba gusto escuchar ese silencio.', 1)], 'Lo que se comprueba frente a lo que se valora.', 'analizar'),
 UNI('[[causas]] Uní cada frase con el lugar desde el que se cuenta.', [('Me tocó sostener la soga', 'participó'), ('Desde el balcón vi la caravana', 'observó'), ('Según mi abuela, hubo fuegos', 'reconstruyó')], 'El punto de vista cambia lo que se puede saber.', 'analizar'),
 ORD('[[etapas]] Ordená las partes de una crónica.', ['«El día que el río visitó la cancha»', '«Desayunábamos cuando vimos brillar el pasto»', '«A las dos horas, el agua tapaba los arcos»', '«Todavía hoy, al llover, miramos el río»'], 'Título, comienzo, desarrollo y cierre.'),
 TF('Si una crónica incluye una opinión de quien narra, deja de ser confiable.', 'Falso', 'La mirada es parte del género, siempre que los hechos sean reales.', 'error')],
'3': [
 MS('Marcá las preguntas que invitan al testigo a relatar.', ['¿Qué pasó cuando se apagaron las luces?', '¿Cómo reaccionó la gente de la fila?', '¿Eran las cinco?', '¿Estaba ahí?'], ['¿Qué pasó cuando se apagaron las luces?', '¿Cómo reaccionó la gente de la fila?'], 'Las abiertas no se contestan con sí o no.', 'analizar'),
 CLA('[[esquema]] Ubicá cada dato de un testigo.', ['Percibido', 'Supuesto', 'Contado por otro'], [('Vi caer la rama.', 0), ('Habrá sido el viento.', 1), ('Me dijo el diariero que hubo heridos.', 2), ('Oí un crujido.', 0)], 'El origen del dato indica cuánto pesa.'),
 TAP('[[error]] El testigo dijo: «Me parece que eran dos perros». Tocá la línea que lo cuenta mal.', ['El vecino cree haber visto dos perros.', 'Se confirmó que fueron dos perros.', '«Me parece que eran dos», comentó.'], 1, 'Una suposición no se presenta como dato confirmado.'),
 TOK('[[oracion:Fuente,Verbo,Testimonio]] Armá la oración que atribuye el testimonio.', ['La panadera', 'aseguró', 'que escuchó', 'una frenada.'], ['La panadera', 'aseguró', 'que escuchó', 'una frenada.'], 'Primero quién, después cómo lo dijo y qué.')],
'4': [
 MC('[[comparar]] ¿Qué versión muestra en lugar de calificar?', ['Uno: | «A mi lado, un señor | aplaudía de pie y lloraba.»', 'Dos: | «La función fue | muy emocionante.»', 'Tres: | «Estuvo todo | realmente bien.»'], 'Uno: | «A mi lado, un señor | aplaudía de pie y lloraba.»', 'El lector deduce la emoción por lo que ve.', 'analizar'),
 FB('[[secuencia]] Completá con los verbos: «El sol ___ fuerte (pegar, escenario) cuando de golpe ___ un trueno (sonar, acción)».', [['pegaba'], ['sonó']], 'Imperfecto para el escenario y pretérito simple para la acción.'),
 TAP('[[error]] Tocá el cierre que conviene cambiar.', ['«La última silla quedó mirando al escenario vacío.»', '«Y bueno, eso fue todo lo que pasó, fin.»', '«“Volvemos el año que viene”, gritó alguien.»'], 1, 'No deja ninguna imagen ni idea.'),
 KWIA('Te dan estos apuntes: «campaña de abrigos, gimnasio, muchas bolsas, una nena trajo su campera». Escribí dos oraciones de crónica con una marca de tiempo y un detalle de los sentidos.', 'Ejemplo: «A las diez, el gimnasio ya olía a ropa guardada. Un rato después, una nena dejó su campera sobre la montaña de bolsas y la alisó con las dos manos».', 'Se valoran dos oraciones con hechos de los apuntes, una marca temporal y un detalle sensorial, sin inventar hechos importantes.', 'aplicar')],
'5': [
 escape(MC('Relámpago. ¿Cómo ordena los hechos una crónica?', ['Según el tiempo', 'Por orden alfabético', 'De menor a mayor tamaño'], 'Según el tiempo', 'Sigue el recorrido.')),
 MEM('Relámpago. Uní cada término con su ejemplo.', [('hecho', 'sonó el timbre'), ('opinión', 'fue genial'), ('testigo', 'yo lo vi'), ('marcador', 'al rato')], 'Los conceptos de la misión.'),
 sopa(['CRONICA', 'TESTIGO', 'DETALLE', 'TIEMPO', 'CIERRE', 'MIRADA'], 'Encontrá seis palabras de la crónica.', 'Son sus ingredientes.'),
 TF('Relámpago. Lo que un testigo supone vale lo mismo que lo que vio.', 'Falso', 'Lo percibido es más firme.', 'error')]}

EX10 = [
 [1, MC('¿Qué distingue a una crónica de un cuento?', ['Cuenta hechos que ocurrieron de verdad', 'Tiene un narrador que cuenta', 'Ordena las acciones en el tiempo'], 'Cuenta hechos que ocurrieron de verdad', 'Lo demás puede estar en los dos.', 'analizar')],
 [1, FB('Completá: «Las hojas crujían bajo las botas» es un detalle que se percibe con el ___.', [['oído', 'oido']], 'El crujido se oye.')],
 [1, ORD('Ordená una mini crónica usando las marcas de tiempo.', ['Al amanecer cargamos el camión.', 'A media mañana llegamos al comedor.', 'Más tarde repartimos las cajas.', 'Ya de noche, volvimos agotados.'], 'Las marcas guían el orden.')],
 [2, TAP('Tocá la oración que es una opinión.', ['La cola llegaba hasta la esquina.', 'Valió cada minuto de espera.', 'Abrieron a las cuatro.'], 1, 'Valora la experiencia.')],
 [2, MC('«Según quienes estaban adentro, hubo aplausos». ¿Desde dónde cuenta quien escribe?', ['Reconstruye con testimonios', 'Participó del hecho', 'Lo vio desde primera fila'], 'Reconstruye con testimonios', 'Se apoya en otros.', 'analizar')],
 [2, CLA('Ubicá cada fragmento en su parte.', ['Comienzo', 'Cierre'], [('«Recién colgaban el primer farol.»', 0), ('«Nadie sopló la última vela.»', 1), ('«El micro frenó y todos miramos.»', 0), ('«Desde entonces guardo la entrada.»', 1)], 'Uno sitúa y el otro deja huella.')],
 [3, MC('¿Cuál conviene preguntarle a quien vio un choque de bicicletas?', ['¿Qué vio desde donde estaba?', '¿La culpa fue del más chico, no?', '¿Fue grave o no?'], '¿Qué vio desde donde estaba?', 'Es abierta y no sugiere.')],
 [3, MS('Marcá los datos que el testigo percibió por sí mismo.', ['Sentí olor a goma quemada.', 'Vi que el semáforo estaba apagado.', 'Para mí venía distraído.', 'Cuentan que ya pasó antes.'], ['Sentí olor a goma quemada.', 'Vi que el semáforo estaba apagado.'], 'Lo demás es suposición o versión ajena.', 'analizar')],
 [3, TF('Las palabras exactas de un testigo se escriben entre comillas.', 'Verdadero', 'Las comillas marcan la cita textual.')],
 [4, MC('¿Qué oración usa bien los tiempos?', ['«Llovía sin parar cuando llegó el colectivo.»', '«Lloverá sin parar cuando llegó el colectivo.»', '«Llovió sin parar cuando llegaba mañana.»'], '«Llovía sin parar cuando llegó el colectivo.»', 'Escenario en imperfecto, acción en pretérito simple.')],
 [4, FB('Completá: antes de publicar, la primera versión completa de una crónica se llama ___.', [['borrador']], 'Se relee y se mejora.')],
 [4, KW('Explicá por qué «El acto fue lindo» no alcanza en una crónica y cómo lo mejorarías.', [['muestr*', 'detalle*', 'sentido*', 've', 'oy*', 'escena'], ['califica*', 'opini*', 'agreg*', 'cont*', 'describ*', 'mejor*']], 'Califica sin mostrar; conviene agregar qué se vio u oyó.', 2, 'analizar')]]

CAR10 = {
 '1': CARPETA(['¿En qué se parecen y en qué se diferencian una noticia y una crónica?', '¿Por qué un cronista no puede inventar un hecho aunque el texto quede más entretenido?', 'Frase: «El sábado hubo una maratón solidaria y participaron muchas personas».\n\nUn compañero quiere usarla para abrir su crónica. ¿Qué le falta para serlo? Deducí qué detalles tendría que averiguar.', 'Escribí una noticia de tres oraciones sobre un hecho real de tu semana y después un comienzo de crónica sobre el mismo hecho.'],
   ['analizar', 'analizar', 'analizar', 'aplicar'], ['Las dos cuentan hechos reales; la noticia adelanta lo principal y la crónica reconstruye con escenas y mirada.', 'Porque el lector confía en que todo ocurrió; inventar la convierte en ficción.', 'Faltan escena, detalles de los sentidos, marcas de tiempo y mirada. Habría que averiguar qué se veía y oía, cómo empezó y qué pasó después.', 'Ejemplo posible: noticia con el dato adelante y crónica que empiece por un sonido. Revisá: ¿son hechos reales? ¿La crónica muestra una escena? ¿Se nota la diferencia?'], ['pregunta', 'pregunta', 'inferir', 'escritura']),
 '2': CARPETA(['¿Cómo te das cuenta de si quien narra una crónica participó del hecho? Explicalo.', '¿Qué función cumple el cierre en una crónica?', 'Fragmentos desordenados: «Al final, el gato bajó solo» / «La siesta que trepó a un árbol» / «Los bomberos apoyaron la escalera» / «Un maullido despertó a toda la cuadra».\n\nOrganizalos como crónica y justificá qué parte es cada uno.', 'Escribí una crónica breve de seis oraciones desde el lugar de alguien que observó un partido, con dos hechos y dos opiniones.'],
   ['analizar', 'recordar', 'analizar', 'aplicar'], ['Usa primera persona y cuenta sensaciones o acciones propias.', 'Dejar una impresión o imagen sobre lo vivido.', 'Título: «La siesta que trepó a un árbol»; comienzo: el maullido; desarrollo: la escalera; cierre: el gato bajó solo.', 'Ejemplo posible: «Desde la grada vi entrar a los equipos...». Revisá: ¿se nota que observaste? ¿Hay dos hechos y dos opiniones? ¿Tiene cierre?'], ['pregunta', 'pregunta', 'organizar', 'escritura']),
 '3': CARPETA(['¿Para qué conviene preguntarle a un testigo cómo sabe lo que cuenta?', '¿Cuándo sirve una pregunta cerrada en una entrevista a un testigo?', '«Testigo A: Vi que la moto frenó antes del cruce. Testigo B: Seguro venía rapidísimo, me contó mi hermano.»\n\nEn tu opinión, ¿cuál es más confiable para una crónica? Justificá y escribí cómo incluirías cada uno.', 'Prepará cinco preguntas abiertas para alguien de tu casa sobre un día que recuerde y escribí un párrafo con sus respuestas.'],
   ['analizar', 'aplicar', 'analizar', 'aplicar'], ['Para distinguir lo que percibió de lo que supone o le contaron.', 'Para confirmar un dato puntual, como la hora o el lugar.', 'Ejemplo posible: A es más firme porque vio; B supone y repite. «Un testigo vio frenar la moto. Otro cree, por lo que le contaron, que venía rápido.»', 'Ejemplo posible: «Mi tía recordó que aquel día...». Revisá: ¿las preguntas son abiertas? ¿Se sabe quién habla? ¿Separaste lo que vio de lo que supone?'], ['pregunta', 'pregunta', 'opinar', 'escritura']),
 '4': CARPETA(['¿Qué diferencia hay entre narrar y describir? Da un ejemplo de cada uno.', '¿Por qué conviene mejorar un borrador de a una cosa por vez?', 'Comienzo A: «Fuimos a la granja y estuvo bueno».\nComienzo B: «El primer ganso nos recibió a los gritos».\n\nCompará los dos comienzos y explicá cuál invita más a seguir leyendo y por qué.', 'Escribí tu crónica de diez a doce oraciones sobre un hecho que hayas vivido, con título, marcas de tiempo, detalles, una voz y un cierre.'],
   ['aplicar', 'analizar', 'analizar', 'aplicar'], ['Narrar es contar acciones («saltó»); describir es mostrar cómo era («el piso brillaba»).', 'Porque la atención se concentra y se detectan mejor las fallas.', 'El B: arranca con una escena, un sonido y un personaje; el A califica sin mostrar.', 'Ejemplo posible: título, comienzo en escena, desarrollo ordenado, una cita y una imagen final. Revisá: ¿los hechos son reales? ¿Hay marcas de tiempo, detalles y una voz? ¿El cierre deja algo?'], ['pregunta', 'pregunta', 'comparar', 'escritura'])}
guardar('contenido/lengua-2/mision-9/mision-9.json', L9, ajustes=ajustes(ACT9, EX9, CAR9, 'Nivel jefe: predicativo y voz pasiva'))
guardar('contenido/lengua-2/mision-10/mision-10.json', L10, ajustes=ajustes(ACT10, EX10, CAR10, 'Nivel jefe: la crónica'))
