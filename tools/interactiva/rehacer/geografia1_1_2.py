# -*- coding: utf-8 -*-
# Geografía I (Avanzado, Año 2) · Misiones 1 y 2: lección interactiva (reemplaza al PDF), 4 actividades por nivel, 4 generales, examen y carpeta nueva.
# Escrito en sesión. La carpeta se reescribe (consignas para hacer en papel, sin referirse al PDF).
import sys, random
sys.path.insert(0, 'tools/interactiva'); from armar import *

AZ = random.Random(6112)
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
def ex_(nombre, hip, ind, dep, ctl, a, b, u, conc): return {'nombre': nombre, 'hip': hip, 'ind': ind, 'dep': dep, 'ctl': ctl, 'a': a, 'b': b, 'u': u, 'conc': conc}
def gr(nombre, x, y, series, marcas, cierre): return {'nombre': nombre, 'x': x, 'y': y, 'series': series, 'marcas': marcas, 'cierre': cierre}
def cic(nombre, *et): return {'nombre': nombre, 'et': [list(e) for e in et]}
def car(cons, sols): return CARPETA(cons, ['recordar', 'aplicar', 'analizar', 'analizar'], sols, ['pregunta', 'pregunta', 'caso', 'caso'])

def causas(titulo, cs, cons): return m('causas', items=[[titulo, [list(c) for c in cs], cons]])
def periodos(a, b, filas): return m('periodos', items=[[a, b, [list(f) for f in filas]]])
def periodos_x(a, b, filas): return m('periodos_x', items=[[a, b, [list(f) for f in filas]]])
def linea(*hitos): return m('linea_historica', items=[{'t': t, 'a': a, 'e': e} for t, a, e in hitos])
def balanza(preg, args): return m('balanza_argumentos', items=[[preg, [list(a) for a in args]]])
def balanza_x(preg, args): return m('balanza_argumentos_x', items=[[preg, [list(a) for a in args]]])
# ===== MISIÓN 1 · ESTADOS, NACIONES Y TERRITORIOS
L1 = {}
L1['1'] = {'temas': [
 T('Las piezas de un Estado',
   m('estado_elementos'),
   m('estado_elementos_x'),
   ('Estado', 'Organización política que gobierna con autoridad propia a una población dentro de un territorio delimitado por límites reconocidos.'),
   'Cuando se habla de un país en los mapas políticos, casi siempre se está hablando de un Estado. No alcanza con un pedazo de tierra ni con un grupo de personas: tienen que existir a la vez un territorio, habitantes, autoridades que manden allí y la capacidad de decidir sin obedecer a otro. Si falta una de esas piezas, se trata de otra cosa.',
   ['Hacen falta cuatro elementos.', 'Todos deben estar juntos.', 'El mapa político muestra Estados.']),
 T('El Estado sigue, el gobierno cambia',
   periodos('Un país antes de una elección', 'El mismo país después', [('🧑‍💼', 'Autoridades', 'gobierna un partido', 'gobierna otro partido', 'c'), ('📋', 'Prioridades', 'se invierte más en rutas', 'se invierte más en escuelas', 'c'), ('🗺️', 'Territorio', 'los mismos límites', 'los mismos límites', 'p'), ('📜', 'Constitución', 'rige la misma ley principal', 'rige la misma ley principal', 'p')]),
   clas('Ubicá cada ejemplo según pertenezca al Estado o al gobierno de turno.', ['Estado, permanece', 'Gobierno, se renueva'], [['El territorio nacional', 0], ['El equipo de ministros actual', 1], ['La constitución vigente', 0], ['El plan de obras de esta gestión', 1]]),
   ('Gobierno', 'Conjunto de personas e instituciones que dirigen un Estado durante un período determinado y toman las decisiones de cada día.'),
   'Es frecuente usar las dos palabras como si fueran iguales, pero nombran cosas distintas. El gobierno es quien conduce por un tiempo, y en una democracia se renueva con elecciones. El Estado es la estructura que permanece: sus escuelas, sus tribunales, su territorio y sus normas principales siguen existiendo aunque lleguen autoridades con ideas muy diferentes.',
   ['El gobierno es temporal.', 'El Estado permanece.', 'Las elecciones renuevan autoridades.']),
 T('Tres funciones que se controlan',
   tabla('La división de poderes', ['Poder', 'Función', 'Ejemplo'], [['Legislativo', 'hace las leyes', 'Congreso'], ['Ejecutivo', 'aplica y administra', 'Presidencia'], ['Judicial', 'resuelve conflictos', 'Tribunales']], 'Cada poder pone límites a los otros dos.'),
   unir('Uní cada acción con el poder que la realiza.', [('Aprobar el presupuesto anual', 'Legislativo'), ('Organizar la vacunación', 'Ejecutivo'), ('Dictar una sentencia', 'Judicial')]),
   ('División de poderes', 'Principio por el cual las funciones de legislar, gobernar y juzgar quedan en manos de órganos distintos que se controlan.'),
   'Muchos Estados reparten el poder en tres partes para que nadie concentre todas las decisiones. Quien escribe las reglas no es quien las ejecuta, y quien juzga debe poder decir que no a cualquiera de los otros. El reparto no garantiza por sí solo que todo funcione, pero da herramientas para reclamar cuando una autoridad se excede.',
   ['Uno legisla.', 'Otro ejecuta.', 'El tercero juzga.'])],
 'recuerda': [
  R('Estado', 'Organización política con autoridad sobre una población dentro de un territorio delimitado.', 'Uruguay o Japón.'),
  R('Gobierno', 'Conjunto de personas e instituciones que dirigen el Estado durante un período determinado.', 'Una gestión de cuatro años.'),
  R('Soberanía', 'Capacidad de un Estado para decidir sus leyes sin depender de otro.', 'Fijar sus propios impuestos.'),
  R('División de poderes', 'Reparto de las funciones de legislar, gobernar y juzgar entre órganos distintos.', 'Un juez frena un decreto.')]}
L1['2'] = {'temas': [
 T('Qué hace sentir parte de una nación',
   causas('Ser una nación', [('Recordar una historia que se cuenta como propia', 'social'), ('Compartir lenguas, fiestas y costumbres', 'social'), ('Querer decidir juntos sobre el futuro', 'política'), ('Intercambiar trabajo y productos durante generaciones', 'económica')], ['Identidad común', 'Símbolos compartidos', 'Reclamos colectivos']),
   eleg('Elegí la respuesta correcta.', [('Un grupo celebra las mismas fiestas y habla la misma lengua. ¿Qué está mostrando?', ['Rasgos de una identidad nacional', 'Que ya tiene un ejército', 'Que cobra sus impuestos'], 'Son rasgos culturales.'), ('¿Qué tiene un Estado que una nación puede no tener?', ['Autoridades que dictan leyes', 'Recuerdos en común', 'Canciones tradicionales'], 'Pensá en el gobierno.'), ('¿Cuál de estos pueblos conserva su lengua en varios países sudamericanos?', ['El quechua', 'El vikingo', 'El fenicio'], 'Se habla en los Andes.')]),
   ('Nación', 'Comunidad de personas que se reconocen unidas por una historia, una cultura o un proyecto, tengan o no un gobierno propio.'),
   'Una nación no aparece en un documento como un edificio o una frontera. Se apoya en lo que sus integrantes sienten que comparten, y por eso es difícil de medir. Ningún rasgo alcanza solo: hay comunidades unidas por la lengua, otras por la religión o por una historia, y también otras que hablan varios idiomas y aun así quieren vivir juntas.',
   ['Se basa en la identidad.', 'No exige un gobierno.', 'Ningún rasgo basta solo.']),
 T('Leer qué se está nombrando',
   marcar('Estado o nación en una frase', ('Una frase sobre un pueblo andino', 'Las comunidades aimaras {{comparten una lengua|rasgo de nación}} y viven en {{Bolivia, Perú y Chile|tres Estados}}.', 'Una misma nación puede quedar repartida.'), ('Una frase sobre un país europeo', 'En Bélgica {{un solo gobierno federal|Estado}} reúne a quienes hablan {{neerlandés, francés o alemán|varias comunidades}}.', 'Un Estado puede reunir identidades distintas.')),
   mx('Tocá las frases que hablan de un Estado y no solo de una nación.', '[[Emite pasaportes a sus ciudadanos|1]] [[Sus miembros comparten leyendas|0]] [[Firma un tratado internacional|1]] [[Celebran una danza antigua|0]] [[Tiene tribunales propios|1]]'),
   ('Ciudadanía', 'Vínculo legal entre una persona y un Estado, que le reconoce derechos y también le pide cumplir obligaciones.'),
   'En el habla diaria las dos ideas se mezclan, por ejemplo al decir organismo de las naciones cuando sus miembros son Estados. Para no confundirse sirve preguntar qué se está describiendo. Si aparecen leyes, documentos, tribunales o tratados, se habla de un Estado; si aparecen lengua, memoria y pertenencia, se habla de una nación.',
   ['Leyes y documentos indican Estado.', 'Lengua y memoria indican nación.', 'La ciudadanía une persona y Estado.']),
 T('Combinaciones posibles',
   balanza('¿Debe cada nación tener su propio Estado?', [('Podría proteger mejor su lengua y sus costumbres', 'favor', 2), ('Decidiría sus leyes sin depender de la mayoría', 'favor', 1), ('Muchas naciones comparten el mismo territorio', 'contra', 2), ('Nuevas fronteras pueden traer nuevos conflictos', 'contra', 2)]),
   clas('Ubicá cada caso en la situación que describe.', ['Nación en varios Estados', 'Estado con varias naciones'], [['Los mapuches en Chile y Argentina', 0], ['India, con decenas de pueblos y lenguas', 1], ['Los vascos en España y Francia', 0], ['Sudáfrica, con once lenguas oficiales o más', 1]]),
   ('Minoría nacional', 'Grupo con identidad propia que vive dentro de un Estado donde la mayoría de la población pertenece a otra comunidad.'),
   'Como la historia movió fronteras muchas veces, hay pueblos que quedaron divididos y países que reúnen a muchos. Algunas comunidades piden un Estado propio, otras buscan autonomía o el reconocimiento de su idioma, y muchas conviven sin reclamar separarse. Cada caso tiene su historia, así que conviene evitar explicaciones iguales para todos.',
   ['Hay naciones repartidas.', 'Hay Estados diversos.', 'Cada caso es distinto.'])],
 'recuerda': [
  R('Nación', 'Comunidad unida por una historia, una cultura o un proyecto común.', 'El pueblo aimara.'),
  R('Ciudadanía', 'Vínculo legal entre una persona y un Estado, con derechos y obligaciones.', 'Tener pasaporte.'),
  R('Estado plurinacional', 'Estado que reconoce en sus leyes a varios pueblos con derechos propios.', 'Ecuador y Bolivia.'),
  R('Minoría nacional', 'Grupo con identidad propia dentro de un Estado de mayoría distinta.', 'Los vascos en Francia.')]}
L1['3'] = {'temas': [
 T('El camino de una decisión',
   reco('Una escuela nueva en un país federal', 'La obra', ('Pedido', '🙋', 'las familias de un barrio reclaman más aulas', 'un reclamo'), ('Provincia', '🏢', 'el gobierno provincial decide y proyecta la escuela', 'un proyecto'), ('Fondos', '🪙', 'la provincia paga con dinero propio y con aportes del centro', 'una inversión'), ('Apertura', '🏫', 'la escuela funciona según normas provinciales y nacionales', 'una escuela')),
   orden('Ordená cómo avanza el pedido de una escuela.', ['Las familias presentan el reclamo', 'La provincia prepara el proyecto', 'Se reúne el dinero necesario', 'La escuela abre sus puertas']),
   ('Autonomía', 'Capacidad de una provincia, estado o municipio para darse normas y tomar decisiones propias dentro de lo que permite la constitución.'),
   'En un país federal no todas las decisiones salen de la capital. Cada provincia o estado puede elegir sus autoridades, dictar leyes sobre ciertos temas y administrar sus recursos. Eso permite adaptar las respuestas a realidades distintas, aunque también puede generar diferencias grandes entre una región que tiene mucho dinero y otra que tiene poco.',
   ['Hay autoridades en cada parte.', 'Cada una decide ciertos temas.', 'Pueden surgir desigualdades.']),
 T('Comparar países por su organización',
   tabla('Cuatro casos', ['País', 'Forma', 'Quién manda en las partes'], [['India', 'federal', 'gobiernos estatales'], ['Perú', 'unitario', 'regiones con poder delegado'], ['Austria', 'federal', 'gobiernos propios'], ['Uruguay', 'unitario', 'gobiernos departamentales']], 'Unitario no significa que todo se decida en la capital.'),
   clas('Ubicá cada característica en el modelo que le corresponde.', ['Federal', 'Unitario'], [['Las provincias tienen su propia constitución', 0], ['Las regiones reciben competencias del centro', 1], ['El reparto de poder está protegido y es difícil cambiarlo', 0], ['Hay una sola fuente de leyes para todo el país', 1]]),
   ('Descentralización', 'Traspaso de tareas y recursos desde el gobierno central hacia autoridades regionales o locales, sin que el país deje de ser unitario.'),
   'Las dos formas admiten muchos matices en la práctica. Muchos países unitarios entregan tareas a regiones y municipios, y algunos federales concentran mucho dinero en el centro. Por eso no alcanza con leer la palabra escrita en la constitución: hay que mirar quién recauda, quién gasta y si el gobierno central puede quitar por su cuenta las funciones que antes entregó.',
   ['Hay países intermedios.', 'Importa quién recauda y gasta.', 'La protección legal marca la diferencia.']),
 T('Ventajas y problemas',
   balanza('¿Conviene que la salud dependa de cada provincia?', [('Se conocen mejor las necesidades del lugar', 'favor', 2), ('Se pueden probar soluciones distintas', 'favor', 1), ('Las provincias pobres pueden quedar atrás', 'contra', 2), ('Coordinar una emergencia es más difícil', 'contra', 1)]),
   balanza_x('¿Conviene que un solo gobierno decida el calendario escolar?', [('Todos los alumnos reciben lo mismo', 'favor', 2), ('Es más simple organizarlo', 'favor', 1), ('No considera el clima de cada región', 'contra', 2), ('Las comunidades opinan menos', 'contra', 1)]),
   ('Coparticipación', 'Sistema por el que ciertos impuestos que cobra el gobierno central se reparten después entre el centro y las provincias.'),
   'Ningún modelo resuelve por sí solo todos los problemas. Repartir el poder acerca las decisiones a la gente, pero exige acuerdos sobre el dinero y sobre quién responde cuando algo sale mal. Concentrarlo permite actuar rápido y parejo, aunque puede ignorar lo que ocurre lejos de la capital. Para opinar conviene mirar un tema concreto y no el modelo en abstracto.',
   ['Cada modelo tiene costos.', 'El dinero es un punto clave.', 'Conviene mirar casos concretos.'])],
 'recuerda': [
  R('Federal', 'Forma de Estado con poder repartido entre un gobierno central y partes autónomas.', 'India o Brasil.'),
  R('Unitario', 'Forma de Estado en la que el poder principal está en un gobierno central.', 'Uruguay o Francia.'),
  R('Autonomía', 'Capacidad de una parte del país para decidir ciertos temas por sí misma.', 'Una ley provincial.'),
  R('Descentralización', 'Traspaso de tareas y recursos del centro hacia regiones o municipios.', 'Un municipio administra clínicas.')]}
L1['4'] = {'temas': [
 T('Por dónde se traza una línea',
   causas('Límites rectos', [('Se dibujaron sobre mapas lejos del lugar', 'política'), ('Se conocía poco el terreno y sus habitantes', 'social'), ('Una recta era fácil de acordar entre gobiernos', 'política'), ('Cada potencia quería asegurar recursos', 'económica')], ['Pueblos divididos', 'Reclamos posteriores', 'Nuevas negociaciones']),
   eleg('Elegí el tipo de límite de cada caso.', [('Un tratado fija que dos países se separen por la cumbre más alta de una sierra.', ['Natural', 'Geométrico', 'Marítimo'], 'Sigue el relieve.'), ('Egipto y Sudán usan en buena parte el paralelo 22.', ['Geométrico', 'Natural', 'Fluvial'], 'Un paralelo es una línea imaginaria.'), ('El río Uruguay separa en un tramo a Argentina de Uruguay.', ['Natural', 'Geométrico', 'Astronómico'], 'Es un curso de agua.')]),
   ('Límite geométrico', 'Línea de separación entre Estados que sigue una recta, un paralelo o un meridiano en lugar de un rasgo del terreno.'),
   'Se suele llamar natural a la frontera que sigue un río, una montaña o un lago, y política o artificial a la que se traza sin apoyo en el terreno. La distinción ayuda a leer mapas, pero tiene una trampa: en todos los casos fueron personas las que decidieron usar ese río o esa línea, muchas veces después de guerras o de largas negociaciones.',
   ['Algunos siguen el relieve.', 'Otros son líneas rectas.', 'Todos se deciden entre personas.']),
 T('Límite y frontera',
   m('limite_frontera'),
   m('limite_frontera_x'),
   ('Frontera', 'Franja de territorio a ambos lados de un límite, donde las poblaciones se relacionan y el Estado controla los cruces.'),
   'En la conversación las dos palabras se usan como sinónimos, pero en Geografía conviene separarlas. El límite es una línea precisa que dice hasta dónde llega cada Estado. La frontera es un espacio habitado, con ciudades, puentes y aduanas. Allí se mezclan acentos, monedas y familias, y una decisión tomada en la capital puede cambiar la vida diaria.',
   ['El límite es una línea.', 'La frontera es una zona.', 'En ella hay vida compartida.']),
 T('El territorio no es solo el suelo',
   m('territorio'),
   m('territorio_x'),
   ('Territorio', 'Espacio sobre el que un Estado ejerce autoridad, formado por el suelo, el subsuelo, las aguas y el aire que corresponden.'),
   'Al mirar un mapa vemos superficies de colores, pero la autoridad de un Estado llega más lejos. Incluye lo que está bajo la tierra, como minerales y agua, el espacio por donde vuelan los aviones y, si tiene costa, una franja de mar. Por eso algunas discusiones entre países no tratan sobre pueblos o campos sino sobre peces, gas o rutas aéreas.',
   ['Incluye suelo y subsuelo.', 'También aire y mar.', 'Allí hay recursos en juego.'])],
 'recuerda': [
  R('Límite', 'Línea precisa y acordada que separa hasta dónde llega la autoridad de dos Estados vecinos.', 'El paralelo 49.'),
  R('Frontera', 'Zona a ambos lados del límite donde las poblaciones se relacionan.', 'Un puente con aduana.'),
  R('Límite natural', 'Límite que se apoya en un río, una montaña o un lago.', 'Los Pirineos.'),
  R('Territorio', 'Suelo, subsuelo, aguas y aire sobre los que un Estado tiene autoridad.', 'Un yacimiento de gas.')]}

ACT1 = {
'1': [
 CLA('[[esquema]] Clasificá cada tarea según el poder que la realiza.', ['Legislativo', 'Ejecutivo', 'Judicial'], [('discutir un proyecto de ley', 0), ('nombrar a los ministros', 1), ('resolver una denuncia', 2), ('cambiar un impuesto por ley', 0), ('administrar los hospitales', 1)], 'Cada órgano tiene su función.'),
 MC('[[comparar]] ¿Qué afirmación sobre el Estado es correcta?', ['A: | «Es la persona | que preside.»', 'B: | «Permanece aunque | cambie el gobierno.»', 'C: | «Es solo la tierra | de un país.»'], 'B: | «Permanece aunque | cambie el gobierno.»', 'El gobierno pasa y el Estado queda.', 'analizar'),
 FB('La capacidad de un Estado para decidir sin obedecer a otro se llama ___.', ['soberanía', 'soberania'], 'Es uno de sus rasgos centrales.'),
 KWIA('Alguien dice que una isla sin habitantes ni autoridades ya es un Estado. Respondele.', 'No es un Estado porque además del territorio hacen falta población, gobierno propio y soberanía.', 'Se valora que nombre los elementos que faltan.')],
'2': [
 ORD('[[etapas]] Ordená cómo se comprueba si algo es un Estado.', ['Buscar un territorio delimitado', 'Ver si vive allí una población', 'Averiguar si hay autoridades propias', 'Comprobar que decide sin depender de otro'], 'Se revisa cada elemento.'),
 UNI('[[causas]] Uní cada situación con su consecuencia.', [('Un juez anula una norma ilegal', 'Se limita al poder que se excedió'), ('Gana otro partido las elecciones', 'Cambian los ministros'), ('Se reforma la constitución', 'Cambian las reglas principales')], 'Cada hecho afecta algo distinto.'),
 MC('Una presidenta termina su mandato y asume otra persona. ¿Qué cambió?', ['El gobierno', 'El territorio', 'El Estado entero'], 'El gobierno', 'Las instituciones continúan.'),
 TF('En una democracia, las autoridades también están obligadas a cumplir las leyes.', 'Verdadero', 'Nadie queda por encima de ellas.')],
'3': [
 TAP('[[error]] Tocá la anotación equivocada sobre el Estado.', ['El Poder Legislativo hace las leyes.', 'El gobierno es exactamente lo mismo que el Estado.', 'El territorio está delimitado.'], 1, 'El gobierno es solo quien lo dirige por un tiempo.'),
 CLA('[[esquema]] Separá lo que permanece de lo que puede cambiar en cada elección.', ['Permanece', 'Puede cambiar'], [('el nombre del país', 0), ('la persona que gobierna', 1), ('los tribunales como institución', 0), ('las prioridades del presupuesto', 1)], 'Estado y gobierno no son iguales.'),
 MC('Un mismo grupo hace las leyes, las aplica y juzga a quien las discute. ¿Qué falta?', ['División de poderes', 'Un territorio', 'Una población'], 'División de poderes', 'Nadie puede controlar a ese grupo.'),
 FB('Las personas que viven en el territorio de un Estado forman su ___.', ['población', 'poblacion'], 'Sin ellas no hay Estado.')],
'4': [
 MC('[[comparar]] ¿Qué expresión describe la soberanía?', ['A: | «Otro país aprueba | nuestras leyes.»', 'B: | «Decidimos sin | mandato externo.»', 'C: | «Tenemos la bandera | más antigua.»'], 'B: | «Decidimos sin | mandato externo.»', 'La autoridad es propia.', 'analizar'),
 UNI('[[causas]] Uní cada falta con lo que impide.', [('Sin población', 'No hay a quién gobernar'), ('Sin autoridades propias', 'Nadie toma las decisiones'), ('Sin soberanía', 'Otro decide por ese lugar')], 'Los elementos se necesitan.'),
 ORD('[[etapas]] Ordená el recorrido de una norma.', ['Se presenta el proyecto', 'El Congreso lo debate y lo vota', 'El Ejecutivo la pone en práctica', 'Un tribunal resuelve un reclamo sobre ella'], 'Intervienen los tres poderes.'),
 KWIA('Explicá con un ejemplo la diferencia entre Estado y gobierno.', 'El gobierno son las autoridades de un período, que cambian con elecciones; el Estado, como sus escuelas y leyes principales, permanece.', 'Se valora que diga qué cambia y qué se mantiene.')],
'5': [
 escape(MC('Relámpago. ¿Qué poder dicta las sentencias?', ['Judicial', 'Ejecutivo', 'Legislativo'], 'Judicial', 'Lo ejercen los jueces.')),
 MEM('Relámpago. Uní cada palabra con su pista.', [('Territorio', 'espacio'), ('Población', 'personas'), ('Gobierno', 'autoridades'), ('Soberanía', 'decidir solo')], 'Los cuatro elementos.'),
 sopa(['ESTADO', 'NACION', 'LIMITE', 'PUEBLO', 'JUEZ', 'MAPA'], 'Encontrá seis palabras de la misión.', 'Organización política.'),
 TF('Relámpago. Un país unitario no puede tener municipios.', 'Falso', 'Los municipios existen en ambos modelos.', 'error')]}

EX1 = [
 [1, MC('Un lugar tiene habitantes y autoridades, pero otro país decide todas sus leyes. ¿Qué le falta?', ['Soberanía', 'Población', 'Gobierno'], 'Soberanía', 'No decide por sí mismo.')],
 [1, CLA('Ubicá cada ejemplo.', ['Estado', 'Gobierno'], [('las fronteras del país', 0), ('el gabinete de este año', 1), ('el sistema de tribunales', 0), ('la campaña de la gestión actual', 1)], 'Uno permanece y otro se renueva.')],
 [1, FB('El poder que aplica las leyes y administra el país es el Poder ___.', ['Ejecutivo'], 'Lo encabeza quien gobierna.')],
 [2, UNI('Uní cada caso con su situación.', [('pueblo rom', 'sin Estado propio'), ('Bélgica', 'varias comunidades en un Estado'), ('vascos', 'repartidos en dos Estados')], 'No siempre coinciden.')],
 [2, MC('Un documento dice que una persona tiene derechos y deberes ante un país. ¿De qué trata?', ['Ciudadanía', 'Nacionalidad cultural', 'Frontera'], 'Ciudadanía', 'Es un vínculo legal.')],
 [2, TF('Para que exista una nación todos sus integrantes deben hablar un único idioma.', 'Falso', 'La lengua es solo uno de los rasgos posibles.')],
 [3, ORD('Ordená de la autoridad más cercana a la de mayor alcance en un país federal.', ['Municipio', 'Provincia', 'Gobierno nacional', 'Organismo de varios países'], 'De lo local a lo internacional.')],
 [3, SA('Un país unitario entrega a sus regiones la gestión de las rutas, sin volverse federal. ¿Cómo se llama ese traspaso?', ['descentralización', 'descentralizacion', 'la descentralización'], 'El centro delega tareas.')],
 [3, MC('¿Qué riesgo es típico cuando cada provincia paga su salud sin apoyo del centro?', ['Que las más pobres atiendan peor', 'Que desaparezca el país', 'Que no existan hospitales'], 'Que las más pobres atiendan peor', 'Los recursos son desiguales.')],
 [4, UNI('Uní cada límite con su apoyo.', [('paralelo 49', 'línea imaginaria'), ('lago Titicaca', 'agua'), ('Pirineos', 'montañas')], 'Hay distintos tipos.')],
 [4, FB('La zona habitada a los dos lados de un límite se llama ___.', ['frontera'], 'Es un espacio, no una línea.')],
 [4, CLA('Separá lo que es parte del territorio de lo que no.', ['Parte del territorio', 'No es territorio'], [('el subsuelo', 0), ('la selección de fútbol', 1), ('el espacio aéreo', 0), ('el himno', 1)], 'El territorio es un espacio.')]]

CAR1 = {
'1': car(['Una región tiene tierra y habitantes, pero todavía no es un Estado. Explicá qué cuatro elementos necesita.', 'Armá un esquema con los tres poderes y anotá una tarea de cada uno que afecte tu vida.', 'Compará Estado y gobierno: escribí una semejanza y una diferencia.', 'Después de unas elecciones, un vecino dice que ahora vive en otro Estado porque cambió todo el gabinete. Explicá por qué se equivoca y qué cambió en realidad.'],
   ['Territorio, población, gobierno propio y soberanía.', 'Por ejemplo: el Congreso vota la ley educativa, el Ejecutivo abre escuelas y la Justicia protege derechos.', 'Los dos ejercen autoridad sobre el país; el gobierno se renueva y el Estado permanece.', 'Cambiaron las autoridades, es decir el gobierno; el territorio, la población y la constitución siguen siendo los mismos.']),
'2': car(['¿En qué se diferencia una nación de un Estado?', 'Escribí un ejemplo de una nación repartida en varios países y uno de un país con varias comunidades.', 'Compará lo que une a tu familia con lo que puede unir a una nación.', 'Un pueblo comparte lengua y memoria, vive en tres países y pide que se enseñe su idioma en las escuelas. Explicá si eso significa que quiere separarse.'],
   ['La nación se apoya en la identidad compartida y el Estado en leyes, autoridades y territorio.', 'Por ejemplo: los mapuches en Chile y Argentina; la India, con muchas lenguas y pueblos.', 'En ambos hay recuerdos y costumbres, pero la nación reúne a muchísimas personas que no se conocen.', 'No necesariamente: pedir educación en su lengua busca reconocimiento dentro de los países donde viven.']),
'3': car(['En un país cada provincia tiene constitución propia y en otro no. Explicá cuál es federal y por qué.', 'Averiguá quién administra la escuela, el hospital y la calle de tu casa y anotá el nivel de gobierno.', 'Compará una ventaja y un problema de que cada provincia decida sobre sus escuelas.', 'Una región con pocos recursos tiene derecho a manejar su salud, pero no le alcanza el dinero para sueldos. Explicá qué podría hacer un Estado federal.'],
   ['Es federal el primero, porque reparte el poder con autonomía protegida; en el unitario lo principal depende del centro.', 'La respuesta debe nombrar para cada servicio si depende del municipio, la provincia o la nación.', 'Se adapta mejor al lugar, pero pueden aparecer diferencias de calidad entre provincias.', 'Puede repartir parte de los impuestos nacionales para compensar, sin quitarle a la región su capacidad de decidir.']),
'4': car(['¿Qué diferencia hay entre límite y frontera?', 'Dibujá dos países inventados con un límite natural y otro geométrico y explicá cada uno.', 'Compará la vida de una persona que vive en una frontera con la de una que vive lejos.', 'Un río que separa dos países cambia de recorrido y una isla queda del otro lado. Explicá qué problema aparece y cómo podrían resolverlo.'],
   ['El límite es la línea que separa; la frontera es la zona habitada a ambos lados.', 'El dibujo debe mostrar un río o montaña como límite natural y una recta como geométrico.', 'En la frontera puede cruzar seguido, usar dos monedas y pasar controles que otros casi no viven.', 'Aparece la duda sobre a quién pertenece la isla; conviene negociar según el tratado o acudir a un tribunal.'])}

# ===== MISIÓN 2 · EL MAPA POLÍTICO DESPUÉS DE 1945
L2 = {}
L2['1'] = {'temas': [
 T('Treinta años que movieron límites',
   linea(('Se firma el Tratado de Versalles', 1919, '✒️'), ('Alemania invade Polonia', 1939, '💥'), ('Termina la guerra y nace la ONU', 1945, '🕊️'), ('Alemania queda como dos países', 1949, '✂️')),
   eleg('Elegí la respuesta correcta.', [('La Segunda Guerra empezó en Europa en 1939. ¿Cuántos años duró hasta 1945?', ['Seis', 'Treinta', 'Uno'], 'Restá las dos fechas.'), ('En 1949 Alemania quedó organizada como dos países. ¿Qué mostraba esto?', ['La división entre dos bloques', 'El regreso de los imperios', 'El fin de todas las tensiones'], 'Cada uno se alineó con un bando.'), ('¿Qué hecho es anterior a los demás?', ['El Tratado de Versalles', 'La creación de la ONU', 'La invasión de Polonia'], '1919 es la fecha más antigua.')]),
   ('Tratado de paz', 'Acuerdo firmado entre Estados para terminar una guerra, que suele fijar límites, pagos y condiciones para los vencidos.'),
   'Entre 1914 y 1945 el mundo pasó por dos guerras de una escala nunca vista. Al terminar cada una, los vencedores se reunieron para decidir cómo quedaría repartido el territorio. Varios límites se corrieron y millones de personas quedaron de golpe en otro país o tuvieron que marcharse. Muchas tensiones posteriores nacieron de esas decisiones.',
   ['Dos guerras cambiaron límites.', 'Los vencedores decidieron.', 'Hubo grandes desplazamientos.']),
 T('Comparar antes y después',
   m('cambios_mapa'),
   m('cambios_mapa_x'),
   ('Mapa político', 'Representación que muestra la división de un territorio en Estados u otras unidades, con sus límites y capitales en una fecha.'),
   'Un mapa político es una foto de un momento. Si se comparan dos de distintos años, aparecen países que antes no estaban, otros que se unieron y algunos que se partieron. Los colores ayudan a distinguirlos, pero no explican las causas. Para eso hay que buscar qué ocurrió entre una fecha y la otra: una guerra, una independencia o un acuerdo.',
   ['Muestra una fecha concreta.', 'Comparar revela cambios.', 'Las causas se investigan aparte.']),
 T('Instituciones para la posguerra',
   m('organismos'),
   m('organismos_x'),
   ('Organismo internacional', 'Institución creada por varios Estados mediante un acuerdo para tratar juntos temas que ninguno puede resolver por separado.'),
   'Después de tanta destrucción, muchos gobiernos buscaron lugares donde negociar antes de pelear. La Organización de las Naciones Unidas se creó en 1945 y con el tiempo sumó agencias dedicadas a la salud, la educación o la ayuda a refugiados. No gobiernan el mundo y no siempre logran frenar los conflictos, pero ofrecen reglas y un espacio de diálogo.',
   ['La ONU nació en 1945.', 'Tienen temas específicos.', 'No reemplazan a los Estados.'])],
 'recuerda': [
  R('Tratado de paz', 'Acuerdo que termina una guerra y fija límites y condiciones.', 'Versalles en 1919.'),
  R('Mapa político', 'Representa los Estados y sus límites en una fecha determinada.', 'Un planisferio de 1950.'),
  R('ONU', 'Organización creada en 1945 para mantener la paz y cooperar entre Estados.', 'Sus asambleas anuales.'),
  R('Posguerra', 'Período que sigue a una guerra, de reconstrucción y nuevos acuerdos.', 'Europa después de 1945.')]}
L2['2'] = {'temas': [
 T('Un continente antes y después',
   periodos('África hacia 1945', 'África hacia 1975', [('🚩', 'Estados independientes', 'muy pocos', 'la gran mayoría', 'c'), ('🏛️', 'Quién gobierna', 'potencias europeas en casi todo', 'gobiernos africanos', 'c'), ('🗺️', 'Límites', 'trazados en la época colonial', 'casi los mismos trazos', 'p'), ('⛏️', 'Exportaciones', 'materias primas', 'materias primas', 'p')]),
   periodos_x('Una colonia típica', 'El país recién independizado', [('🗳️', 'Autoridades', 'nombradas desde la metrópoli', 'elegidas o surgidas en el país', 'c'), ('🏳️', 'Bandera', 'la de la potencia', 'una bandera propia', 'c'), ('🗣️', 'Idioma oficial', 'el de la potencia', 'muchas veces sigue siendo el mismo', 'p'), ('🚂', 'Trenes', 'van de las minas al puerto', 'siguen el mismo recorrido', 'p')]),
   ('Colonia', 'Territorio gobernado y explotado por un Estado lejano, cuyos habitantes no deciden sobre sus leyes ni sobre sus riquezas.'),
   'Al terminar la Segunda Guerra, buena parte de Asia y África todavía dependía de países europeos. En las tres décadas siguientes la mayoría de esos territorios logró la independencia. El cambio en el mapa fue enorme, pero no borró todo: muchos límites, idiomas y formas de producir heredados de la época colonial siguieron presentes en los nuevos Estados.',
   ['Nacieron muchos países.', 'Las herencias continuaron.', 'El proceso duró décadas.']),
 T('Por qué se aceleró la independencia',
   causas('Independencias', [('Las potencias europeas quedaron debilitadas por la guerra', 'económica'), ('Crecieron movimientos nacionales organizados', 'social'), ('La ONU defendió el derecho de los pueblos a decidir', 'política'), ('Las dos superpotencias criticaban los viejos imperios', 'política')], ['Nuevos Estados', 'Más miembros en la ONU', 'Guerras en algunos casos']),
   clas('Ubicá cada causa según venga de dentro o de fuera de las colonias.', ['Desde las colonias', 'Desde el contexto mundial'], [['Huelgas organizadas por trabajadores locales', 0], ['Gastos enormes de Europa tras la guerra', 1], ['Partidos que reclaman gobierno propio', 0], ['Presión de otros países en la ONU', 1]]),
   ('Autodeterminación', 'Derecho de un pueblo a decidir libremente su forma de gobierno y su destino sin que otro Estado lo imponga.'),
   'Ninguna causa explica todo por sí sola. La guerra dejó a las metrópolis con menos dinero y menos prestigio, mientras en las colonias había personas preparadas para dirigir movimientos de independencia. A eso se sumó un clima internacional que veía cada vez peor el dominio sobre otros pueblos. En cada país estos factores pesaron de manera distinta.',
   ['Hubo causas internas.', 'También causas mundiales.', 'Cada caso combinó ambas.']),
 T('El recorrido de Ghana',
   reco('De la Costa de Oro a Ghana', 'El país', ('Colonia', '🏰', 'bajo dominio británico se la llamaba Costa de Oro', 'una colonia'), ('Protestas', '✊', 'en 1948 hay reclamos y disturbios contra las autoridades', 'un reclamo'), ('Elecciones', '🗳️', 'el partido de Kwame Nkrumah gana y negocia', 'una mayoría'), ('Bandera', '🚩', 'en 1957 nace Ghana como Estado independiente', 'un Estado')),
   orden('Ordená el camino de Ghana a la independencia.', ['Gobiernan las autoridades británicas', 'Crecen las protestas y los reclamos', 'Un partido local gana las elecciones', 'Se proclama el nuevo Estado']),
   ('Metrópoli', 'Estado que domina colonias, decide desde lejos sobre ellas y organiza sus economías para su propio beneficio.'),
   'El caso de Ghana muestra un camino de presión y negociación. No todos los procesos se dieron de ese modo. Argelia atravesó una guerra de varios años contra Francia, y el Congo pasó a la independencia con muy poca preparación y graves conflictos. Comparar recorridos evita creer que la libertad llegó de la misma forma, o sin costos, en todos los lugares.',
   ['Ghana negoció con presión.', 'Argelia sufrió una guerra.', 'No hubo un solo camino.'])],
 'recuerda': [
  R('Colonia', 'Territorio gobernado por un Estado lejano sin que sus habitantes decidan.', 'Costa de Oro.'),
  R('Metrópoli', 'Estado que domina y administra colonias lejanas para obtener beneficios económicos y políticos.', 'Francia en Argelia.'),
  R('Descolonización', 'Proceso por el que las colonias se convirtieron en Estados independientes.', 'Asia y África tras 1945.'),
  R('Autodeterminación', 'Derecho de un pueblo a decidir su gobierno sin imposiciones externas.', 'Una votación de independencia.')]}
L2['3'] = {'temas': [
 T('La rivalidad y su final',
   linea(('Se crea la alianza militar OTAN', 1949, '🛡️'), ('Se levanta el muro de Berlín', 1961, '🧱'), ('Cae el muro de Berlín', 1989, '🔨'), ('Se disuelve la Unión Soviética', 1991, '🚩')),
   eleg('Elegí la opción que corresponde.', [('El muro de Berlín estuvo en pie de 1961 a 1989. ¿Cuánto duró?', ['Veintiocho años', 'Diez años', 'Medio siglo'], 'Restá las fechas.'), ('¿A qué siglo corresponde la disolución de la Unión Soviética?', ['XX', 'XIX', 'XXI'], '1991 es del siglo XX.'), ('¿Qué se formó en 1949 como alianza militar occidental?', ['La OTAN', 'La Unión Africana', 'El Mercosur'], 'Reunió a países del Atlántico Norte.')]),
   ('Bloque', 'Grupo de Estados que se alinean detrás de una potencia o de un proyecto común en política, economía o defensa.'),
   'Durante más de cuarenta años el mundo quedó marcado por dos grandes bloques, uno encabezado por Estados Unidos y otro por la Unión Soviética. No todos los países eligieron un lado: varios formaron el grupo de los no alineados. Cuando el bloque soviético se derrumbó, a fines del siglo, cambiaron las alianzas y también el dibujo de Europa y Asia.',
   ['Hubo dos grandes bloques.', 'Algunos no se alinearon.', 'El final cambió el mapa.']),
 T('La misma región en distintos años',
   m('mapa_anios'),
   m('mapa_anios_x'),
   ('Anacronismo', 'Error que consiste en ubicar algo en una época a la que no corresponde, como buscar un país antes de que existiera.'),
   'Usar el mapa equivocado lleva a errores. Alguien que busque Ucrania como país independiente en un planisferio de 1980 no la va a encontrar, porque entonces era una república dentro de la Unión Soviética. Por eso, antes de sacar conclusiones, conviene mirar el año, el autor y la leyenda del mapa, y compararlo con otra fuente de una fecha cercana.',
   ['Mirar siempre el año.', 'Los países no existieron siempre.', 'Conviene comparar fuentes.']),
 T('Tres Estados que se dividieron',
   tabla('Divisiones de los años noventa', ['Estado anterior', 'Resultado', 'Cómo fue'], [['Unión Soviética', 'quince países', 'disolución'], ['Yugoslavia', 'varios países', 'con guerras'], ['Checoslovaquia', 'dos países', 'por acuerdo']], 'Separarse puede ser pacífico o muy violento.'),
   unir('Uní cada país actual con el Estado del que formaba parte.', [('Kazajistán', 'Unión Soviética'), ('Croacia', 'Yugoslavia'), ('Eslovaquia', 'Checoslovaquia'), ('Eritrea', 'Etiopía')]),
   ('Secesión', 'Separación de una parte del territorio de un Estado para formar otro nuevo o unirse a uno distinto.'),
   'En pocos años aparecieron en Europa y Asia central más de veinte Estados. Las razones mezclaron crisis económicas, reclamos nacionales y la debilidad de los gobiernos centrales. Checoslovaquia se dividió con acuerdos entre sus dirigentes, mientras en Yugoslavia hubo guerras con un enorme sufrimiento para la población civil. El modo de separarse importa tanto como el resultado.',
   ['Surgieron muchos Estados.', 'Las causas fueron varias.', 'No todo fue pacífico.'])],
 'recuerda': [
  R('Guerra Fría', 'Rivalidad prolongada entre dos grandes potencias y sus bloques, sin una guerra directa entre ellas.', 'La carrera espacial.'),
  R('Bloque', 'Grupo de Estados que se alinean en cuestiones de política, economía o defensa común.', 'La alianza atlántica.'),
  R('Secesión', 'Separación de una parte del territorio de un Estado para formar un Estado nuevo.', 'Eritrea en 1993.'),
  R('Anacronismo', 'Error que consiste en ubicar un objeto, un país o una idea fuera de su época.', 'Buscar Eslovaquia en 1970.')]}
L2['4'] = {'temas': [
 T('Un lugar y dos reclamos',
   m('disputa_territorial'),
   clas('Ubicá cada acción según el camino que sigue.', ['Vía pacífica', 'Uso de la fuerza'], [['Pedir la intervención de un mediador', 0], ['Ocupar el lugar con tropas', 1], ['Presentar el caso ante un tribunal internacional', 0], ['Bloquear puertos con barcos de guerra', 1]]),
   ('Disputa territorial', 'Desacuerdo entre dos o más Estados sobre a quién le corresponde la soberanía de un espacio determinado.'),
   'El mapa del mundo no está cerrado. Algunas zonas son reclamadas por más de un Estado y cada uno las dibuja a su manera. En América del Sur, Venezuela y Guyana discuten la región del Esequibo. Argentina reclama la soberanía de las islas Malvinas, que administra el Reino Unido, y las Naciones Unidas han llamado a ambos países a negociar.',
   ['El mapa sigue en discusión.', 'Cada parte presenta razones.', 'Hay caminos pacíficos.']),
 T('Palabras que toman partido',
   marcar('Cómo se cuenta una disputa', ('Una nota periodística', 'El gobierno del país del norte {{asegura que la zona le pertenece|postura}}, según {{un comunicado oficial|fuente}}.', 'La nota atribuye la afirmación a quien la dice.'), ('Un folleto de propaganda', 'Los {{invasores de siempre|palabra cargada}} quieren {{robar lo nuestro|juicio sin prueba}}.', 'El texto busca emocionar más que informar.')),
   mx('Tocá las expresiones que informan sin tomar partido.', '[[El país reclama la zona|1]] [[Los usurpadores mienten otra vez|0]] [[Ambos gobiernos presentaron mapas|1]] [[Solo un traidor dudaría|0]] [[El tribunal fijó una audiencia|1]]'),
   ('Fuente', 'Documento, persona o registro del que se obtiene una información y que conviene identificar para poder evaluarla.'),
   'En los conflictos por territorios, las palabras pesan. Llamar a un lugar de una manera o de otra ya puede mostrar de qué lado está quien habla. Para informarse bien sirve distinguir los hechos de las opiniones, ver quién publica y buscar cómo lo cuentan las distintas partes. Tener una postura propia es legítimo, y es más sólida si se conocen los argumentos.',
   ['Los nombres pueden tomar partido.', 'Identificar quién habla.', 'Comparar versiones.']),
 T('Cómo se resuelve un conflicto',
   balanza('¿Conviene llevar la disputa a un tribunal internacional?', [('Evita que decida la fuerza', 'favor', 2), ('Las pruebas se examinan en público', 'favor', 1), ('Puede tardar muchos años', 'contra', 1), ('Una parte podría no cumplir el fallo', 'contra', 2)]),
   balanza_x('¿Conviene negociar de manera directa entre los dos gobiernos?', [('Las partes controlan el acuerdo', 'favor', 2), ('Puede resolverse sin intermediarios', 'favor', 1), ('El país más fuerte puede imponerse', 'contra', 2), ('El diálogo puede romperse pronto', 'contra', 1)]),
   ('Mediación', 'Intervención de un tercero aceptado por las partes, que ayuda a dialogar y propone salidas sin imponer una decisión.'),
   'Cuando dos países no se ponen de acuerdo, existen herramientas antes de llegar a la violencia: conversar, pedir ayuda a un mediador, someterse a un arbitraje o acudir a la Corte Internacional de Justicia. Entre Argentina y Chile, la mediación del Vaticano permitió firmar en 1984 un tratado sobre el canal Beagle, después de años de gran tensión.',
   ['Hay varias herramientas.', 'La mediación no impone.', 'El acuerdo del Beagle fue un ejemplo.'])],
 'recuerda': [
  R('Disputa territorial', 'Desacuerdo entre dos o más Estados sobre quién ejerce la soberanía de un espacio.', 'El Esequibo.'),
  R('Mediación', 'Ayuda de un tercero aceptado por ambas partes para dialogar, sin imponer ninguna decisión.', 'El caso del Beagle.'),
  R('Fuente', 'Persona, documento o registro del que proviene una información y que conviene identificar bien.', 'Un comunicado oficial.'),
  R('Diplomacia', 'Forma en que los Estados se relacionan y negocian entre sí por medio de sus representantes.', 'Una reunión de cancilleres.')]}

ACT2 = {
'1': [
 CLA('[[esquema]] Ordená los hechos según la guerra con la que se relacionan.', ['Primera Guerra', 'Segunda Guerra'], [('la firma de Versalles', 0), ('la creación de la ONU', 1), ('el fin del imperio austrohúngaro', 0), ('la división de Alemania en dos', 1), ('la disolución del imperio otomano', 0)], 'Cada una dejó su mapa.'),
 MC('[[comparar]] ¿Cuál es la mejor forma de usar un mapa político?', ['A: | «Sirve para | cualquier época.»', 'B: | «Se lee mirando | su fecha.»', 'C: | «Muestra cosas que | nunca cambian.»'], 'B: | «Se lee mirando | su fecha.»', 'Los límites cambian.', 'analizar'),
 FB('La organización creada en 1945 para cuidar la paz se conoce como ___.', ['ONU', 'Naciones Unidas', 'la ONU'], 'Reúne a casi todos los Estados.'),
 KWIA('Alguien dice que la ONU es el gobierno del mundo. Respondele.', 'La ONU reúne Estados para dialogar y cooperar, pero cada país conserva su soberanía y sus propias leyes.', 'Se valora que distinga cooperar de gobernar.')],
'2': [
 ORD('[[etapas]] Ordená los pasos para comparar dos mapas.', ['Mirar el año de cada uno', 'Ubicar la misma región en ambos', 'Anotar países y límites que cambian', 'Investigar qué ocurrió entre las fechas'], 'Primero se observa y después se explica.'),
 UNI('[[causas]] Uní cada causa con su efecto en las colonias.', [('Europa queda empobrecida', 'Le cuesta sostener sus imperios'), ('Se forman partidos locales', 'El reclamo se organiza'), ('La potencia rechaza negociar', 'Aumenta el riesgo de guerra')], 'Las causas se encadenan.'),
 MC('Un territorio es gobernado desde otro continente y sus habitantes no votan las leyes. ¿Qué es?', ['Una colonia', 'Una federación', 'Un Estado soberano'], 'Una colonia', 'Las decisiones vienen de la metrópoli.'),
 TF('La independencia política borró de inmediato todas las huellas coloniales en la economía.', 'Falso', 'Muchas formas de producir se mantuvieron.')],
'3': [
 TAP('[[error]] Tocá la anotación equivocada sobre los años noventa.', ['La Unión Soviética se disolvió en varios Estados.', 'Todas las separaciones fueron pacíficas.', 'Checoslovaquia se dividió en dos países.'], 1, 'En Yugoslavia hubo guerras muy duras.'),
 CLA('[[esquema]] Clasificá según el período.', ['Guerra Fría', 'Después de 1991'], [('dos bloques enfrentados', 0), ('nacen quince países de la URSS', 1), ('el muro divide Berlín', 0), ('Sudán del Sur se independiza', 1)], 'El orden aclara los cambios.'),
 MC('Un estudiante busca Croacia como país en un mapa de 1975 y no la encuentra. ¿Por qué?', ['Entonces era parte de Yugoslavia', 'El mapa está al revés', 'Croacia está en otro continente'], 'Entonces era parte de Yugoslavia', 'Se independizó en los noventa.'),
 FB('La separación de una parte de un Estado para formar otro se llama ___.', ['secesión', 'secesion'], 'Puede ser pactada o violenta.')],
'4': [
 MC('[[comparar]] ¿Qué frase informa con más cuidado sobre una disputa?', ['A: | «Ellos nos quieren | robar todo.»', 'B: | «Ambos países | reclaman la zona.»', 'C: | «No hay nada | que discutir.»'], 'B: | «Ambos países | reclaman la zona.»', 'Describe sin juzgar.', 'analizar'),
 UNI('[[causas]] Uní cada recurso en juego con el interés que despierta.', [('Petróleo en el fondo del mar', 'Energía y ganancias'), ('Un río compartido', 'Agua para riego y consumo'), ('Un estrecho muy transitado', 'Control del paso de barcos')], 'Los intereses explican muchas disputas.'),
 ORD('[[etapas]] Ordená un intento de solución pacífica.', ['Los países reconocen que hay desacuerdo', 'Conversan de forma directa', 'Piden ayuda a un mediador', 'Firman un tratado'], 'Se avanza de a pasos.'),
 KWIA('Contá cómo harías para informarte bien sobre un territorio en disputa.', 'Buscaría varias fuentes, incluyendo la versión de cada parte, separaría hechos de opiniones y miraría la fecha y el autor de los mapas.', 'Se valora que compare fuentes y distinga hechos de opiniones.')],
'5': [
 escape(MC('Relámpago. ¿En qué año cayó el muro de Berlín?', ['1989', '1945', '1919'], '1989', 'Fue poco antes del fin de la URSS.')),
 MEM('Relámpago. Uní cada fecha con su hecho.', [('1919', 'Versalles'), ('1945', 'ONU'), ('1957', 'Ghana'), ('1991', 'fin URSS')], 'Cuatro momentos del mapa.'),
 sopa(['COLONIA', 'BLOQUE', 'MURO', 'PAZ', 'TRATADO', 'IMPERIO'], 'Encontrá seis palabras de la misión.', 'El mapa del siglo XX.'),
 TF('Relámpago. Los mapas políticos no cambiaron desde 1945.', 'Falso', 'Surgieron muchos Estados.', 'error')]}

EX2 = [
 [1, MC('Dos países firman un documento que termina la guerra y corre un límite. ¿Qué es?', ['Un tratado de paz', 'Un censo', 'Un climograma'], 'Un tratado de paz', 'Fija las condiciones finales.')],
 [1, ORD('Ordená estos hechos del más antiguo al más reciente.', ['Tratado de Versalles', 'Comienzo de la Segunda Guerra', 'Creación de la ONU', 'Alemania dividida en dos países'], 'De 1919 a 1949.')],
 [1, FB('Un mapa que muestra Estados, límites y capitales es un mapa ___.', ['político', 'politico'], 'Muestra la división en una fecha.')],
 [2, UNI('Uní cada término con su significado.', [('colonia', 'territorio dominado'), ('metrópoli', 'Estado que domina'), ('descolonización', 'camino a la independencia')], 'Vocabulario del período.')],
 [2, MC('¿Qué combinación explica mejor la descolonización?', ['Potencias debilitadas y movimientos locales', 'Un solo decreto para todo el mundo', 'El fin de la navegación por mar'], 'Potencias debilitadas y movimientos locales', 'Actuaron causas internas y externas.')],
 [2, TF('Argelia y Ghana llegaron a la independencia de la misma forma.', 'Falso', 'Argelia atravesó una guerra larga.')],
 [3, CLA('Ubicá cada país actual según el Estado del que salió.', ['Unión Soviética', 'Yugoslavia'], [('Ucrania', 0), ('Eslovenia', 1), ('Armenia', 0), ('Serbia', 1)], 'Dos procesos distintos.')],
 [3, SA('En un trabajo ponen a Sudán del Sur como país en un mapa de 1960. ¿Qué error cometieron, ubicar algo fuera de su época?', ['anacronismo', 'un anacronismo'], 'Ese país nació en 2011.')],
 [3, MC('¿Qué caracterizó a la Guerra Fría?', ['Rivalidad de potencias sin choque directo', 'Una sola potencia sin rivales', 'La ausencia total de conflictos'], 'Rivalidad de potencias sin choque directo', 'Compitieron en muchos terrenos.')],
 [4, UNI('Uní cada vía con lo que hace.', [('negociación', 'las partes conversan'), ('mediación', 'un tercero ayuda'), ('tribunal', 'se dicta un fallo')], 'Son salidas sin violencia.')],
 [4, FB('El desacuerdo entre Estados sobre la soberanía de un lugar es una ___ territorial.', ['disputa'], 'Cada parte presenta sus razones.')],
 [4, CLA('Separá hechos de opiniones.', ['Hecho', 'Opinión'], [('el tratado se firmó en 1984', 0), ('ese gobierno es el peor', 1), ('el tribunal recibió la demanda', 0), ('solo nosotros tenemos razón', 1)], 'Los hechos se pueden comprobar.')]]

CAR2 = {
'1': car(['¿Qué cambios produjeron las dos guerras mundiales en el mapa político?', 'Armá una línea de tiempo con cuatro fechas entre 1914 y 1949 y anotá qué pasó en cada una.', 'Compará dos planisferios, de antes y después de 1945, y anotá un cambio que veas.', 'Una familia vivió siempre en la misma casa, pero en treinta años tuvo documentos de tres países distintos. Explicá cómo pudo pasar.'],
   ['Cayeron imperios, surgieron Estados nuevos y se corrieron muchos límites.', 'Por ejemplo: 1914 empieza la guerra, 1919 Versalles, 1945 la ONU y 1949 dos Alemanias.', 'La respuesta debe nombrar un país o límite que aparece, desaparece o se mueve.', 'Los límites cambiaron con las guerras y los tratados, así que el lugar pasó de un Estado a otro sin que se mudaran.']),
'2': car(['¿Qué fue la descolonización y en qué continentes tuvo más peso?', 'Elegí un país de África o Asia y averiguá de qué potencia dependía y cuándo se independizó.', 'Compará el camino de Ghana con el de Argelia y señalá una diferencia.', 'Un país logra tener bandera y gobierno propios, pero sigue exportando casi un solo mineral a la antigua metrópoli. Explicá qué cambió y qué no.'],
   ['El proceso por el que las colonias pasaron a ser Estados, sobre todo en Asia y África.', 'La respuesta debe nombrar el país, la potencia y el año de independencia.', 'Ghana llegó con presión y elecciones; Argelia tras una guerra larga contra Francia.', 'Cambió la autoridad política, pero la dependencia económica heredada siguió condicionando al país.']),
'3': car(['Dos potencias compitieron durante décadas sin atacarse de forma directa. Explicá cómo se llamó esa etapa y cómo terminó.', 'Hacé un cuadro con tres Estados que se dividieron en los noventa y sus resultados.', 'Compará la separación de Checoslovaquia con la de Yugoslavia.', 'Un atlas de la biblioteca muestra un solo país enorme donde hoy hay quince. Explicá de qué época puede ser y cómo lo sabés.'],
   ['Una rivalidad entre Estados Unidos y la Unión Soviética que terminó con la disolución soviética en 1991.', 'Unión Soviética en quince países, Yugoslavia en varios y Checoslovaquia en dos.', 'La primera fue acordada y pacífica; la segunda incluyó guerras con muchas víctimas.', 'Es anterior a 1991, porque muestra la Unión Soviética antes de que se disolviera en quince Estados.']),
'4': car(['¿Qué es una disputa territorial? Escribí un ejemplo.', 'Buscá una noticia sobre un territorio en disputa y subrayá un hecho y una opinión.', 'Compará la mediación con la decisión de un tribunal y señalá una diferencia.', 'Dos países reclaman una zona de mar donde acaban de encontrar gas. Explicá por qué puede crecer el conflicto y proponé una salida pacífica.'],
   ['Un desacuerdo sobre la soberanía de un lugar, como el Esequibo entre Venezuela y Guyana.', 'La respuesta debe distinguir algo comprobable de algo que es un juicio de quien escribe.', 'El mediador propone y las partes deciden; el tribunal dicta un fallo que deben cumplir.', 'El recurso aumenta los intereses; podrían negociar explotarlo en conjunto o pedir un mediador.'])}

guardar('contenido/geografia-1/mision-1/mision-1.json', L1, ajustes=ajustes(ACT1, EX1, CAR1, 'Nivel jefe: Estados, naciones y territorios'))
guardar('contenido/geografia-1/mision-2/mision-2.json', L2, ajustes=ajustes(ACT2, EX2, CAR2, 'Nivel jefe: el mapa político después de 1945'))
