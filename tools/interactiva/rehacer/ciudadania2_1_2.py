# -*- coding: utf-8 -*-
# Ciudadanía II (Avanzado, Año 2) · Misiones 1 y 2 (VARIANTE): lección interactiva, actividades, examen y carpeta.
import sys, random
sys.path.insert(0, 'tools/interactiva'); from armar import *

AZ = random.Random(7212)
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

def N(o, **k): o['neutro'] = k; return o            # versión para alumnos de otros países
def NP(t, texto): N(t['explicacion'][1], texto=texto); return t   # párrafo de la lección
def linea(*hitos): return m('linea_historica', siglos=False, items=[{'t': t, 'a': a, 'e': e} for t, a, e in hitos])   # sin la explicación de siglos: no es el tema
# ===================== MISIÓN 1 · CÓMO SE HACE UNA LEY =====================
L1 = {}
L1['1'] = {'temas': [
 T('Del problema al proyecto',
   reco('Una idea que se vuelve proyecto', 'La idea', ('Problema', '🚲', 'muchos chicos van en bicicleta por calles peligrosas', 'una queja'), ('Propuesta', '✍️', 'un grupo escribe qué habría que hacer y por qué', 'un borrador'), ('Apoyo', '🤝', 'vecinos y especialistas suman datos y mejoras', 'un texto firme'), ('Ingreso', '🏛️', 'alguien con iniciativa lo presenta al cuerpo legislativo', 'un proyecto')),
   eleg('Elegí la respuesta que corresponde.', [('Un grupo quiere pedir bicisendas. ¿Qué conviene preparar primero?', ['Una descripción del problema con datos', 'Un festejo por la ley', 'Una multa para los vecinos'], 'Sin problema claro no hay propuesta.'), ('¿Qué diferencia una queja de un proyecto?', ['El proyecto propone normas concretas', 'La queja siempre es obligatoria', 'No existe ninguna diferencia'], 'Un proyecto dice qué se ordena.'), ('¿Para qué sirven los fundamentos de un proyecto?', ['Para explicar por qué hace falta', 'Para elegir al presidente', 'Para evitar el debate'], 'Dan las razones.')]),
   ('Proyecto de ley', 'Texto ordenado que propone crear, cambiar o eliminar una norma y explica las razones para hacerlo.'),
   'Una ley empieza mucho antes de la votación. Alguien detecta un problema, reúne información y lo convierte en una propuesta escrita. Ese texto tiene que decir qué cambia, a quiénes alcanza, quién lo controla y con qué recursos se cumple. Cuanto más claro esté, más fácil será discutirlo, corregirlo y saber después si resolvió lo que se proponía.',
   ['Primero se define el problema.', 'La propuesta se escribe con claridad.', 'Los datos fortalecen el pedido.']),
 NP(T('Quién puede presentar',
   causas('Poca iniciativa', [('Muchas personas no saben que pueden presentar ideas', 'información'), ('Reunir firmas exige tiempo y organización', 'práctica'), ('Las condiciones legales son exigentes', 'legal'), ('No todos confían en que los escuchen', 'social')], ['Pocos proyectos ciudadanos', 'Voces que no llegan', 'Problemas sin tratar']),
   clas('Ubicá quién actúa en cada caso.', ['Representante', 'Ciudadanía'], [['Una diputada presenta un proyecto en su cámara', 0], ['Vecinos juntan firmas para proponer una norma', 1], ['Un senador ingresa un texto sobre transporte', 0], ['Estudiantes adultos organizan una iniciativa popular', 1]]),
   ('Iniciativa popular', 'Mecanismo por el que un grupo de ciudadanos presenta un proyecto reuniendo la cantidad de firmas exigida.'),
   'En Argentina pueden presentar proyectos los diputados, los senadores y el Poder Ejecutivo. La Constitución también permite la iniciativa popular, que se presenta en la Cámara de Diputados con un mínimo de firmas repartidas en varios distritos. No sirve para cualquier tema: quedan afuera la reforma constitucional, los tratados internacionales, los impuestos, el presupuesto y las leyes penales.',
   ['Hay varios actores con iniciativa.', 'Las firmas tienen requisitos.', 'Algunos temas quedan excluidos.']),
   'En la mayoría de los países pueden presentar proyectos los legisladores y el gobierno. Algunas constituciones permiten además la iniciativa popular, que exige reunir una cantidad mínima de firmas y entregarlas al parlamento. No suele servir para cualquier tema: en muchos lugares quedan afuera la reforma de la constitución, los tratados internacionales, los impuestos, el presupuesto y las leyes penales.'),
 T('Escribir con precisión',
   marcar('Dos borradores sobre ruidos', ('Primer borrador', '{{Hay que hacer algo|pedido vago}} con {{los ruidos molestos|sin medida}}.', 'No dice qué se manda ni quién controla.'), ('Segundo borrador', '{{Se prohíben parlantes en la calle|acción}} {{entre las 22 y las 8|límite}}, y {{controla el municipio|responsable}}.', 'Se entiende qué se pide y quién lo hace cumplir.')),
   mx('Tocá las frases escritas con la precisión de un artículo.', '[[El comercio debe entregar un comprobante|1]] [[Estaría bueno portarse mejor|0]] [[La escuela publicará el menú cada semana|1]] [[Alguien debería ocuparse de todo|0]] [[Se colocará una rampa en cada edificio público|1]]'),
   ('Artículo', 'Cada una de las partes numeradas de una ley que establece una orden, un permiso o una prohibición.'),
   'Un proyecto no es una opinión: es un texto que, si se aprueba, habrá que cumplir. Por eso usa frases concretas y ordenadas en artículos. Conviene revisar que no tenga palabras ambiguas, que no contradiga otras normas y que indique un plazo, un responsable y lo que ocurre si no se respeta. Un detalle mal escrito puede volver inaplicable una buena idea.',
   ['Las palabras vagas generan dudas.', 'Cada artículo ordena algo concreto.', 'Hace falta un responsable claro.'])],
 'recuerda': [
  R('Proyecto de ley', 'Texto que propone una norma nueva o un cambio y explica sus razones.', 'Uno sobre bicisendas.'),
  R('Iniciativa', 'Facultad de presentar un proyecto para que el cuerpo legislativo lo estudie y decida.', 'La de una diputada.'),
  R('Fundamentos', 'Explicación de los motivos por los que se considera necesaria la norma propuesta.', 'Datos de accidentes.'),
  R('Artículo', 'Parte numerada de una ley que ordena, permite o prohíbe algo concreto.', 'El artículo primero.')]}

L1['2'] = {'temas': [
 T('El trabajo en comisión',
   periodos('Proyecto recién ingresado', 'Proyecto con dictamen', [('📄', 'El texto', 'como lo presentó su autor', 'con cambios sugeridos', 'c'), ('🔍', 'El análisis', 'todavía no empezó', 'hubo reuniones y consultas', 'c'), ('🎯', 'El problema que atiende', 'es el mismo', 'es el mismo', 'p'), ('🗳️', 'Valor de ley', 'ninguno', 'ninguno', 'p')]),
   periodos_x('Antes de escuchar especialistas', 'Después de escucharlos', [('🧑‍⚕️', 'Información técnica', 'escasa', 'más completa', 'c'), ('⚠️', 'Errores detectados', 'pocos', 'varios corregibles', 'c'), ('🏛️', 'Quién decide al final', 'el pleno', 'el pleno', 'p'), ('📌', 'Tema del proyecto', 'sin cambios', 'sin cambios', 'p')]),
   ('Comisión', 'Grupo reducido de legisladores que estudia los proyectos de un área antes de que los trate el pleno.'),
   'Ningún representante puede dominar todos los temas. Por eso los proyectos pasan primero por comisiones especializadas, como las de salud, educación o ambiente. Allí se piden informes, se escucha a personas afectadas y se proponen cambios. El resultado es un dictamen, que recomienda aprobar, modificar o rechazar. Si hay desacuerdo, puede haber un dictamen de mayoría y otro de minoría.',
   ['Las comisiones trabajan por temas.', 'El dictamen recomienda, no sanciona.', 'Puede haber más de una postura.']),
 T('Argumentos en el recinto',
   balanza('¿Conviene que un proyecto se debata durante varias reuniones?', [('Permite detectar errores antes de votar', 'favor', 2), ('Da lugar a distintas opiniones', 'favor', 2), ('Puede demorar una respuesta urgente', 'contra', 2), ('A veces se repiten las mismas ideas', 'contra', 1)]),
   balanza_x('¿Conviene que las sesiones se transmitan en vivo?', [('La ciudadanía puede controlar a sus representantes', 'favor', 2), ('Las posturas quedan registradas', 'favor', 1), ('Algunos pueden hablar solo para las cámaras', 'contra', 1), ('Se corre el riesgo de difundir frases sin contexto', 'contra', 1)]),
   ('Argumento', 'Razón o conjunto de razones que se ofrece para sostener una postura y convencer a quienes escuchan.'),
   'En el recinto cada bloque explica por qué apoya, rechaza o quiere cambiar el proyecto. Un buen argumento se apoya en datos, ejemplos y principios, y responde a las objeciones de otros. No alcanza con repetir una consigna ni con atacar a quien piensa distinto. El debate público permite que la sociedad conozca las razones antes y después de la votación.',
   ['Argumentar es dar razones.', 'Las objeciones merecen respuesta.', 'El debate deja constancia pública.']),
 NP(T('Contar los votos',
   reco('Un proyecto pasa por las dos cámaras', 'El texto', ('Ingreso', '📥', 'entra por una de las cámaras, llamada de origen', 'en estudio'), ('Origen', '✋', 'se vota y consigue los apoyos necesarios', 'media sanción'), ('Revisión', '🔁', 'la otra cámara lo analiza y puede cambiarlo', 'en revisión'), ('Sanción', '✅', 'las dos cámaras coinciden en el texto', 'sancionado')),
   orden('Ordená los pasos dentro del parlamento.', ['Ingresa en una cámara', 'Lo estudia una comisión', 'Se vota en el recinto', 'Pasa a la otra cámara']),
   ('Mayoría', 'Cantidad de votos a favor que una regla exige para que una decisión quede aprobada.'),
   'Para sesionar tiene que haber quórum, y para aprobar tiene que reunirse la mayoría que corresponda. Algunas decisiones se toman con más votos a favor que en contra, y otras exigen más de la mitad de todos los miembros o incluso dos tercios. Cuando una cámara aprueba un proyecto se habla de media sanción. Todavía falta que la otra lo trate.',
   ['El quórum habilita la sesión.', 'No todas las leyes piden igual apoyo.', 'Media sanción no es ley.']),
   'Para sesionar tiene que haber quórum, y para aprobar tiene que reunirse la mayoría que corresponda. Algunas decisiones se toman con más votos a favor que en contra, y otras exigen más de la mitad de todos los miembros o incluso dos tercios. En los parlamentos de dos cámaras, la aprobación de una sola no alcanza. En los de una cámara, el camino es más corto.')],
 'recuerda': [
  R('Comisión', 'Grupo de legisladores que estudia un proyecto antes de que llegue al recinto.', 'La comisión de salud.'),
  R('Dictamen', 'Informe en el que una comisión recomienda qué hacer con el proyecto estudiado.', 'Dictamen de mayoría.'),
  R('Quórum', 'Cantidad mínima de miembros presentes para que un cuerpo pueda sesionar válidamente.', 'La mitad más uno.'),
  R('Enmienda', 'Cambio que se propone sobre el texto de un proyecto durante su tratamiento.', 'Agregar un plazo.')]}

L1['3'] = {'temas': [
 T('Por qué se veta',
   causas('El veto', [('El gobierno cree que no hay recursos para cumplir', 'económica'), ('Considera que una parte choca con la Constitución', 'legal'), ('Detecta un error que la volvería inaplicable', 'técnica'), ('No coincide con la política que propone', 'política')], ['Vuelve al parlamento', 'Nuevo debate', 'Posible insistencia']),
   unir('Uní cada objeción con su tipo.', [('No hay dinero para pagar el programa', 'económica'), ('Un artículo contradice la Constitución', 'legal'), ('Las fechas del texto hacen imposible aplicarlo', 'técnica')]),
   ('Veto', 'Decisión del Poder Ejecutivo de rechazar, total o parcialmente, un proyecto aprobado por el poder legislativo.'),
   'El veto es un freno previsto por muchas constituciones presidenciales. No borra el debate: devuelve el texto con observaciones para que el parlamento vuelva a considerarlo. Las razones deben explicarse, porque la ciudadanía y los legisladores necesitan saber qué se objeta. Según las reglas de cada país, el parlamento puede aceptar los cambios, abandonar el proyecto o insistir con una mayoría más alta.',
   ['El veto exige razones.', 'El texto vuelve a discutirse.', 'Puede haber insistencia.']),
 NP(T('Promulgar y publicar',
   tabla('Tres momentos distintos', ['Momento', 'Qué ocurre', 'Quién actúa'], [['Sanción', 'se aprueba el texto', 'poder legislativo'], ['Promulgación', 'se ordena cumplirlo', 'poder ejecutivo'], ['Publicación', 'se da a conocer', 'boletín oficial']], 'Cada paso cumple una función distinta antes de que la norma obligue.'),
   eleg('Elegí la respuesta que corresponde.', [('El Congreso aprobó un texto ayer. ¿Qué falta?', ['Promulgarlo y publicarlo', 'Nada, ya obliga a todos', 'Que lo vote cada vecino'], 'Faltan dos pasos.'), ('¿Por qué hay que publicar una ley?', ['Para que se la pueda conocer y cumplir', 'Para que deje de existir', 'Para evitar que se aplique'], 'Nadie puede cumplir lo que no se conoce.'), ('Una ley publicada dice que rige en seis meses. ¿Cuándo obliga?', ['Al cumplirse ese plazo', 'Desde que se presentó', 'Nunca'], 'La propia norma fija la fecha.')]),
   ('Publicación', 'Acto de dar a conocer oficialmente el texto de una norma para que toda la población pueda cumplirla.'),
   'Después de la sanción, en Argentina el Poder Ejecutivo tiene diez días útiles para promulgar o vetar. Si no dice nada, el proyecto se considera aprobado. Luego la ley se publica en el Boletín Oficial y empieza a regir en la fecha que indique el texto. Si no la indica, rige a partir de los ocho días de su publicación.',
   ['Sancionar no es lo mismo que publicar.', 'El plazo evita demoras indefinidas.', 'La vigencia tiene una fecha.']),
   'Después de la aprobación parlamentaria, en muchos países el jefe de Estado o de gobierno tiene un plazo para promulgar u objetar. Cada constitución establece qué ocurre si no responde a tiempo. Luego la norma se publica en un diario o boletín oficial y empieza a regir en la fecha que indique el texto, o en el plazo que fijen las reglas generales.'),
 NP(T('Controlar una ley aprobada',
   reco('Una ley puesta a prueba', 'La norma', ('Vigencia', '📘', 'la ley ya se aplica a las personas alcanzadas', 'obligatoria'), ('Reclamo', '🙋', 'alguien sostiene que viola un derecho suyo', 'cuestionada'), ('Juicio', '⚖️', 'un juez analiza el caso y escucha a las partes', 'en examen'), ('Fallo', '📝', 'resuelve si la norma se ajusta a la Constitución', 'con sentencia')),
   clas('Ubicá cada acción en el poder que la realiza.', ['Legislativo', 'Ejecutivo', 'Judicial'], [['Debate y sanciona el texto', 0], ['Promulga o veta el proyecto', 1], ['Resuelve si afecta un derecho en un caso', 2], ['Insiste después de un veto', 0]]),
   ('Control judicial', 'Facultad de los jueces de revisar, en un caso concreto, si una norma respeta la Constitución.'),
   'La historia de una ley no termina cuando se publica. En Argentina cualquier juez puede declarar que una norma es inconstitucional en el caso que tiene que resolver, y la Corte Suprema tiene la última palabra. Esa decisión no borra la ley para todos, pero impide aplicarla en ese caso y sirve de guía para otros parecidos.',
   ['Las leyes también se controlan.', 'El juez resuelve casos concretos.', 'La Constitución está por encima.']),
   'La historia de una ley no termina cuando se publica. En muchos países los jueces o un tribunal constitucional pueden revisar si una norma respeta la constitución. Según el sistema, la decisión vale solo para el caso que se juzga o anula la norma para todos. En cualquiera de los dos, el objetivo es que ninguna ley quede por encima de la constitución.')],
 'recuerda': [
  R('Sanción', 'Aprobación de un proyecto por el poder legislativo siguiendo el procedimiento previsto.', 'El voto final.'),
  R('Promulgación', 'Acto con el que la autoridad aprueba la ley sancionada y ordena cumplirla.', 'La firma del Ejecutivo.'),
  R('Vigencia', 'Período durante el cual una norma es obligatoria para las personas que alcanza.', 'Desde una fecha fijada.'),
  R('Inconstitucional', 'Calidad de una norma o un acto que contradice lo que establece la Constitución.', 'Una prohibición abusiva.')]}

L1['4'] = {'temas': [
 NP(T('Derechos que llegaron por ley',
   N(linea(('Se establece en Argentina el divorcio vincular', 1987, '📜'), ('Se aprueba la ley de matrimonio igualitario', 2010, '💍'), ('Se reconoce el derecho a la identidad de género', 2012, '🪪'), ('Se sanciona la ley de etiquetado de alimentos', 2021, '🏷️')), p={'siglos': False, 'items': [{'t': 'Uruguay aprueba su ley de divorcio', 'a': 1907, 'e': '📜'}, {'t': 'Países Bajos habilita el matrimonio entre personas del mismo sexo', 'a': 2001, 'e': '💍'}, {'t': 'Argentina aprueba su ley de identidad de género', 'a': 2012, 'e': '🪪'}, {'t': 'Chile sanciona su ley de etiquetado de alimentos', 'a': 2012, 'e': '🏷️'}]}),
   mx('Tocá las frases que muestran un cambio logrado con una ley.', '[[Las parejas pudieron divorciarse y volver a casarse|1]] [[Un verano hizo más calor que otro|0]] [[Los envases empezaron a advertir excesos de azúcar|1]] [[Un equipo ganó un campeonato|0]] [[Parejas del mismo sexo pudieron casarse|1]]'),
   ('Ampliación legal', 'Cambio de las normas que reconoce derechos o protecciones a personas y situaciones antes no contempladas.'),
   'Muchas cosas que hoy parecen normales se discutieron durante años. En Argentina el divorcio que permite volver a casarse llegó en 1987, el matrimonio igualitario en 2010 y la identidad de género en 2012. Cada una tuvo reclamos, debates intensos y posturas enfrentadas. Las leyes no surgen solas: reflejan cambios en la sociedad y, a la vez, los impulsan.',
   ['Los cambios llevan tiempo.', 'Hubo debates y desacuerdos.', 'La sociedad y la ley se influyen.']),
   'Muchas cosas que hoy parecen normales se discutieron durante años. Países como Uruguay aprobaron leyes de divorcio a comienzos del siglo XX, los Países Bajos habilitaron el matrimonio entre personas del mismo sexo en 2001, y varios Estados reconocieron después la identidad de género. Cada cambio tuvo reclamos, debates intensos y posturas enfrentadas. Las leyes reflejan cambios sociales y, a la vez, los impulsan.'),
 T('Sopesar efectos de una norma',
   balanza('¿Conviene prohibir las bolsas plásticas de un solo uso?', [('Se reduce la basura en ríos y calles', 'favor', 2), ('Anima a reutilizar bolsas', 'favor', 1), ('Algunas fábricas tendrán que adaptarse', 'contra', 1), ('Hay que ofrecer alternativas accesibles', 'contra', 1)]),
   balanza_x('¿Conviene una ley que limite las pantallas en el aula?', [('Disminuyen las distracciones en clase', 'favor', 2), ('Favorece el diálogo entre compañeros', 'favor', 1), ('Se pierden usos educativos del celular', 'contra', 2), ('Es difícil de controlar en cada escuela', 'contra', 1)]),
   ('Efecto', 'Consecuencia buscada o inesperada que produce una norma sobre las personas, las instituciones o el ambiente.'),
   'Antes de aprobar una norma conviene preguntarse a quién ayuda, a quién le exige un esfuerzo y cómo se va a controlar. Algunas consecuencias se prevén y otras aparecen con el tiempo. Por eso muchas leyes ordenan hacer informes para evaluar los resultados. Si la norma no logra lo que buscaba, puede reformarse con el mismo procedimiento con el que se creó.',
   ['Toda norma tiene costos y beneficios.', 'Los resultados se deben evaluar.', 'Una ley puede reformarse.']),
 T('Del texto a la realidad',
   periodos('El día que se publica la ley', 'Unos años después', [('🏫', 'Recursos asignados', 'apenas planeados', 'en funcionamiento', 'c'), ('📣', 'Personas informadas', 'pocas', 'muchas más', 'c'), ('📜', 'Texto vigente', 'el aprobado', 'el aprobado', 'p'), ('⚖️', 'Obligación de cumplirlo', 'existe', 'existe', 'p')]),
   periodos_x('Ley sin controles', 'Ley con controles', [('🔎', 'Incumplimientos detectados', 'casi ninguno', 'muchos más', 'c'), ('🛠️', 'Problemas corregidos', 'pocos', 'varios', 'c'), ('🎯', 'Objetivo de la norma', 'el mismo', 'el mismo', 'p'), ('👥', 'Personas protegidas en el texto', 'las mismas', 'las mismas', 'p')]),
   ('Reglamentación', 'Conjunto de normas que detallan cómo se va a aplicar en la práctica una ley ya aprobada.'),
   'Aprobar una ley es un paso decisivo, pero no el último. Para que se cumpla hacen falta presupuesto, personal preparado, campañas de información y alguien que controle. Muchas veces el Poder Ejecutivo debe reglamentarla y detallar plazos y responsables. La ciudadanía también participa cuando conoce la norma, la respeta, reclama su cumplimiento y señala lo que habría que mejorar.',
   ['Cumplir exige recursos.', 'La reglamentación detalla la aplicación.', 'Conocer la norma ayuda a reclamar.'])],
 'recuerda': [
  R('Reforma', 'Cambio que se hace a una norma vigente mediante el procedimiento correspondiente.', 'Actualizar una ley vieja.'),
  R('Reglamentación', 'Detalle de cómo debe aplicarse una ley, con plazos, responsables y requisitos.', 'Un decreto reglamentario.'),
  R('Cumplimiento', 'Acción de respetar en los hechos lo que una norma ordena o prohíbe.', 'Usar el cinturón.'),
  R('Efecto', 'Consecuencia prevista o imprevista que una norma produce en la sociedad.', 'Menos basura.')]}

ACT1 = {
'1': [
 CLA('[[esquema]] Clasificá cada texto.', ['Parece un artículo', 'Es una opinión'], [('Se prohíbe arrojar aceite al desagüe', 0), ('Ojalá la gente fuera más limpia', 1), ('El municipio instalará puntos de recolección', 0), ('Me parece que todo está mal', 1)], 'Un artículo ordena algo concreto.'),
 MC('[[comparar]] ¿Qué pedido está mejor armado como propuesta?', ['A: | «Que mejore | el barrio.»', 'B: | «Iluminar la plaza | antes de fin de año.»', 'C: | «Que alguien | haga algo.»'], 'B: | «Iluminar la plaza | antes de fin de año.»', 'Dice qué, dónde y cuándo.', 'analizar'),
 FB('La facultad de presentar un proyecto para que se trate se llama ___.', ['iniciativa', 'la iniciativa'], 'Es el primer paso.'),
 N(KWIA('Un vecino dice que solo el presidente puede proponer leyes. Respondele.', 'También pueden presentar proyectos los diputados, los senadores y la ciudadanía mediante la iniciativa popular.', 'Se valora que nombre otros actores con iniciativa.'), p='Un vecino dice que solo el jefe de gobierno puede proponer leyes. Respóndele.')],
'2': [
 ORD('[[etapas]] Ordená el tratamiento de un proyecto en una cámara.', ['Ingreso del texto', 'Estudio en comisión', 'Dictamen', 'Votación en el recinto'], 'La comisión trabaja antes que el pleno.'),
 UNI('[[causas]] Uní cada situación con lo que ocurre.', [('No llega el mínimo de presentes', 'No se puede sesionar'), ('La comisión termina su estudio', 'Emite un dictamen'), ('La otra cámara cambia el texto', 'Debe volver a considerarse')], 'Cada regla tiene un efecto.'),
 MC('En una cámara votan 120 personas a favor y 100 en contra. Con mayoría simple, ¿qué pasa?', ['Se aprueba', 'Se rechaza', 'Queda sin quórum'], 'Se aprueba', 'Hay más votos a favor que en contra.'),
 TF('El dictamen de una comisión convierte el proyecto en ley.', 'Falso', 'Solo recomienda al pleno.')],
'3': [
 TAP('[[error]] Tocá la anotación equivocada sobre el veto.', ['El Ejecutivo debe explicar sus objeciones.', 'Un veto elimina la posibilidad de volver a discutir.', 'El parlamento puede considerar el texto otra vez.'], 1, 'El debate puede continuar.'),
 CLA('[[esquema]] Ubicá cada acto según quién lo realiza.', ['Poder legislativo', 'Poder ejecutivo'], [('sancionar un proyecto', 0), ('vetar un texto', 1), ('insistir con una mayoría especial', 0), ('promulgar una norma', 1)], 'Cada poder tiene su función.'),
 MC('Una norma fue publicada y dice que rige dentro de 90 días. ¿Qué pasa mañana?', ['Todavía no es obligatoria', 'Ya se aplican sanciones', 'Quedó vetada'], 'Todavía no es obligatoria', 'Hay que esperar el plazo.'),
 FB('El acto por el que el Ejecutivo aprueba la ley y ordena cumplirla es la ___.', ['promulgación', 'promulgacion'], 'Viene después de la sanción.')],
'4': [
 MC('[[comparar]] ¿Qué afirmación sobre las leyes es más precisa?', ['A: | «Al publicarse | se cumple sola.»', 'B: | «Necesita recursos | y control.»', 'C: | «Nunca puede | modificarse.»'], 'B: | «Necesita recursos | y control.»', 'Aprobar no alcanza.', 'analizar'),
 UNI('[[causas]] Uní cada norma imaginada con un efecto buscado.', [('Cinturón obligatorio en los autos', 'Menos heridos en choques'), ('Separación de residuos en origen', 'Más material reciclado'), ('Rampas en edificios públicos', 'Ingreso para más personas')], 'Cada norma persigue un fin.'),
 ORD('[[etapas]] Ordená cómo una demanda llega a cumplirse.', ['Surge un reclamo', 'Se aprueba una ley', 'Se reglamenta y se le asignan recursos', 'Se controla su cumplimiento'], 'El proceso sigue después de votar.'),
 KWIA('Proponé una ley para tu escuela o tu barrio e indicá quién controlaría que se cumpla.', 'Por ejemplo, una norma para separar residuos en las escuelas, controlada por la dirección o el municipio, con cestos y horarios definidos.', 'Se valora que la propuesta sea concreta y nombre un responsable.')],
'5': [
 escape(MC('Relámpago. ¿Cómo se llama el rechazo del Ejecutivo a un proyecto aprobado?', ['Veto', 'Quórum', 'Dictamen'], 'Veto', 'Devuelve el texto con objeciones.')),
 MEM('Relámpago. Uní cada palabra con su pista.', [('Comisión', 'estudia'), ('Quórum', 'presentes'), ('Boletín', 'publica'), ('Juez', 'revisa')], 'Vocabulario legislativo.'),
 sopa(['LEY', 'VETO', 'VOTO', 'DEBATE', 'CAMARA', 'FIRMAS'], 'Encontrá seis palabras de la misión.', 'El camino de una ley.'),
 TF('Relámpago. Una ley puede obligar a la población antes de ser publicada.', 'Falso', 'Primero hay que darla a conocer.', 'error')]}

EX1 = [
 [1, MC('Un grupo quiere proponer una norma sobre veredas accesibles. ¿Qué debe tener su texto?', ['Artículos claros y fundamentos', 'Solo una queja en voz alta', 'El resultado de un partido'], 'Artículos claros y fundamentos', 'Hay que decir qué y por qué.')],
 [1, FB('La parte de un proyecto que explica por qué hace falta la norma se llama ___.', ['fundamentos', 'los fundamentos', 'exposición de motivos'], 'Da las razones.')],
 [1, CLA('Separá quién presenta cada proyecto.', ['Representantes', 'Ciudadanía'], [('una senadora ingresa un texto', 0), ('mil vecinos juntan firmas', 1), ('un diputado propone una reforma del tránsito', 0), ('una asamblea barrial reúne adhesiones', 1)], 'Hay distintos caminos.')],
 [2, ORD('Ordená el camino en un parlamento de dos cámaras.', ['Comisión de la cámara de origen', 'Recinto de origen', 'Cámara revisora', 'Sanción definitiva'], 'Dos cámaras, dos miradas.')],
 [2, SA('Una cámara quiere empezar a sesionar y cuenta cuántos miembros llegaron. ¿Qué mínimo está verificando?', ['quórum', 'quorum', 'el quórum', 'el quorum'], 'Sin él no hay sesión válida.')],
 [2, TF('En un debate conviene responder las objeciones con razones y datos.', 'Verdadero', 'Eso es argumentar.')],
 [3, MC('El Ejecutivo objeta dos artículos y devuelve el resto del texto observado. ¿Qué hizo?', ['Un veto parcial', 'Una sentencia', 'Una iniciativa popular'], 'Un veto parcial', 'Objeta solo una parte.')],
 [3, ORD('Ordená estos momentos.', ['Sanción', 'Promulgación', 'Publicación', 'Entrada en vigencia'], 'Primero se aprueba y después se difunde.')],
 [3, UNI('Uní cada poder con su acción.', [('legislativo', 'sanciona'), ('ejecutivo', 'promulga'), ('judicial', 'revisa en un caso')], 'Los poderes se controlan.')],
 [4, MC('Una ley crea un servicio, pero no le asigna dinero ni personal. ¿Qué es probable?', ['Que cueste cumplirla', 'Que funcione mejor', 'Que deje de ser un texto'], 'Que cueste cumplirla', 'Faltan recursos.')],
 [4, FB('El detalle de plazos y responsables para aplicar una ley es su ___.', ['reglamentación', 'reglamentacion'], 'Lleva la norma a la práctica.')],
 [4, CLA('Ubicá cada consecuencia de prohibir las bolsas plásticas.', ['Beneficio', 'Dificultad'], [('menos basura en los ríos', 0), ('comercios que deben adaptarse', 1), ('más envases reutilizados', 0), ('buscar reemplazos accesibles', 1)], 'Se evalúan ambos lados.')]]

CAR1 = {
'1': car(['Un grupo de estudiantes adultos quiere que las paradas de transporte tengan techo y luz. Explicá qué debería contener su proyecto y por qué.', 'Elegí un problema de tu barrio y escribí dos artículos cortos que ayuden a resolverlo, con un responsable en cada uno.', 'Compará la iniciativa de un legislador con la iniciativa popular: escribí una semejanza, una diferencia y qué ventaja tiene cada una.', 'Una propuesta dice solamente que todos deben cuidar la ciudad. Explicá qué problema tendría al aplicarla y proponé cómo reescribirla.'],
   ['Debe describir el problema, dar fundamentos y ordenar en artículos qué se hará, quién lo hará y en qué plazo.', 'Se esperan dos frases concretas que ordenen una acción y nombren quién debe cumplirla o controlarla.', 'Ambas presentan proyectos; la popular exige firmas y acerca demandas directas, y la del legislador es más rápida.', 'Es vaga y no se puede controlar; conviene indicar acciones, responsables, plazos y qué pasa si no se cumple.']),
'2': car(['Una comisión quiere aprobar en una sola tarde una norma sobre vacunas sin escuchar a nadie. Explicá qué riesgos tiene esa decisión.', 'Escribí un argumento a favor y otro en contra de extender el horario de una biblioteca pública.', 'Compará el quórum con la mayoría: decí para qué sirve cada uno y da un ejemplo con números inventados.', 'Una cámara aprueba un proyecto y la otra le cambia varios artículos. Explicá por qué todavía no es ley y qué puede pasar después.'],
   ['Puede haber errores sin detectar, falta información de especialistas y las personas afectadas no son escuchadas.', 'Cada argumento debe tener una razón, por ejemplo más acceso al estudio frente a mayor gasto en personal.', 'El quórum permite sesionar y la mayoría permite aprobar; por ejemplo, 129 presentes y 70 votos a favor.', 'Falta acordar el texto; vuelve a la cámara de origen, que decide según las reglas si acepta los cambios.']),
'3': car(['El parlamento aprueba un programa de becas y el Ejecutivo lo veta por falta de dinero. Explicá qué opciones quedan abiertas.', 'Armá un esquema con los pasos que van desde la sanción hasta que una norma resulta obligatoria.', 'Compará un veto total con uno parcial usando como ejemplo una ley imaginaria sobre transporte escolar.', 'Una persona cree que una ley aprobada viola su libertad de expresión. Explicá a quién puede recurrir y qué puede decidir esa autoridad.'],
   ['El parlamento puede aceptar el veto, modificar el proyecto o insistir si reúne la mayoría que exige la regla.', 'El esquema debe incluir promulgación, publicación y entrada en vigencia, en ese orden y con una breve explicación.', 'El total rechaza toda la ley; el parcial objeta una parte, como el artículo del recorrido o el del costo.', 'Puede acudir a la justicia; un juez o tribunal puede resolver que la norma contradice la constitución y no aplicarla.']),
'4': car(['Una ciudad aprueba ciclovías, pero un año después casi no existen. Explicá qué pudo fallar entre el texto y la realidad.', 'Preguntá a una persona adulta por una norma que haya visto cambiar y anotá cómo era antes y cómo quedó.', 'Compará los beneficios y las dificultades de una norma que prohíba fumar en los espacios cerrados.', 'Un gobierno quiere saber si una ley contra la contaminación funcionó. Explicá qué datos compararía y qué haría si no mejoró nada.'],
   ['Pudieron faltar presupuesto, reglamentación, responsables o controles, y por eso lo aprobado no llegó a las calles.', 'La respuesta debe nombrar la norma o costumbre legal, la situación anterior, la actual y un efecto del cambio.', 'Protege la salud de quienes no fuman; exige controles y que locales y fumadores cambien sus hábitos.', 'Compararía mediciones de antes y después; si no hay mejora, revisaría el cumplimiento y propondría reformar la norma.'])}

# ===================== MISIÓN 2 · AMPLIACIÓN DE DERECHOS =====================
L2 = {}
L2['1'] = {'temas': [
 NP(T('Quiénes quedaban afuera',
   N(linea(('Ley Sáenz Peña: voto secreto y obligatorio para varones', 1912, '🤫'), ('Se reconoce el voto femenino', 1947, '👩'), ('Las mujeres votan por primera vez a nivel nacional', 1951, '🗳️'), ('Se habilita el voto optativo desde los dieciséis', 2012, '🧑')), p={'siglos': False, 'items': [{'t': 'Nueva Zelanda reconoce el voto femenino', 'a': 1893, 'e': '👩'}, {'t': 'Finlandia permite a las mujeres votar y ser elegidas', 'a': 1906, 'e': '🗳️'}, {'t': 'Estados Unidos prohíbe trabas contra votantes afrodescendientes', 'a': 1965, 'e': '✊'}, {'t': 'Sudáfrica celebra su primera elección con voto universal', 'a': 1994, 'e': '🌍'}]}),
   N(orden('Ordená las ampliaciones del voto, de la más antigua a la más reciente.', ['Voto secreto para varones', 'Reconocimiento del voto femenino', 'Primera votación nacional de mujeres', 'Voto optativo desde los dieciséis']), p={'consigna': 'Ordená estas ampliaciones del voto, de la más antigua a la más reciente.', 'items': [{'lista': ['Voto femenino en Nueva Zelanda', 'Voto femenino en Finlandia', 'Ley de derechos electorales en Estados Unidos', 'Voto universal en Sudáfrica']}]}),
   ('Voto restringido', 'Sistema en el que solo una parte de la población adulta puede participar en las elecciones.'),
   'El derecho a votar se amplió por etapas. En Argentina la ley de 1912 garantizó el secreto del voto masculino, pero dejó afuera a las mujeres y a quienes vivían en territorios nacionales para las elecciones presidenciales. El voto femenino se reconoció en 1947 y se ejerció en 1951. Desde 2012 también pueden votar, de manera optativa, quienes tienen dieciséis y diecisiete años.',
   ['La inclusión fue gradual.', 'Hubo grupos excluidos por ley.', 'El derecho siguió ampliándose.']),
   'El derecho a votar se amplió por etapas y con ritmos distintos. En muchos países primero votaban solo los varones con propiedades o cierta renta. Después se quitaron esas condiciones, más tarde se sumaron las mujeres y en algunos lugares hubo que eliminar trabas contra grupos por su origen. También bajó la edad mínima, que hoy suele ser de dieciocho años y en algunos países de dieciséis.'),
 T('Requisitos que excluyen',
   tabla('Tres formas de excluir', ['Requisito', 'A quién deja afuera', 'Cómo se llama'], [['Tener propiedades', 'personas pobres', 'voto censitario'], ['Saber leer', 'quienes no estudiaron', 'voto calificado'], ['Ser varón', 'mujeres', 'voto masculino']], 'Cada condición reduce la cantidad de personas que puede decidir.'),
   eleg('Elegí la respuesta que corresponde.', [('Un reglamento solo deja votar a quien paga cierto impuesto. ¿Qué tipo de voto es?', ['Censitario', 'Universal', 'Secreto'], 'Depende del dinero.'), ('Se exige aprobar un examen de lectura para votar. ¿Qué efecto tiene?', ['Excluye a quienes no pudieron estudiar', 'Incluye a más personas', 'Protege el secreto'], 'Castiga la falta de escuela.'), ('¿Qué elimina el sufragio universal?', ['Las exclusiones por sexo, riqueza o estudios', 'La necesidad de elecciones', 'El secreto del voto'], 'Vota toda la ciudadanía adulta.')]),
   ('Voto censitario', 'Sistema que reserva el derecho a votar a quienes tienen cierto nivel de ingresos o propiedades.'),
   'Las exclusiones solían justificarse diciendo que solo algunas personas estaban capacitadas para decidir. Con ese argumento se pedían propiedades, impuestos pagados o estudios. El problema es que las decisiones del gobierno afectan a todos, también a quienes no cumplen esas condiciones. Por eso la democracia moderna sostiene que cada persona adulta tiene el mismo derecho a participar, sin importar cuánto tiene o sabe.',
   ['Excluir se justificaba con prejuicios.', 'Las decisiones afectan a todos.', 'Cada voto debe valer igual.']),
 T('Votar con libertad',
   reco('Un voto protegido de presiones', 'El votante', ('Llegada', '🚶', 'presenta su documento y figura en el padrón', 'habilitado'), ('Reserva', '🚪', 'elige a solas, sin que nadie mire', 'en secreto'), ('Urna', '🗳️', 'deposita el sobre junto con los demás', 'anónimo'), ('Recuento', '🔢', 'se cuentan los votos ante fiscales', 'contado')),
   clas('Ubicá cada situación.', ['Cuida el voto libre', 'Lo pone en riesgo'], [['Una cabina donde nadie mira', 0], ['Un jefe pide una foto de la boleta', 1], ['Fiscales de varios partidos controlan', 0], ['Entregan regalos a cambio del voto', 1]]),
   ('Voto secreto', 'Garantía de que nadie pueda saber qué eligió cada persona en el momento de votar en una elección.'),
   'Reconocer el derecho no alcanza si después se puede presionar a quien vota. Cuando el voto se decía en voz alta, los patrones y los caudillos sabían qué elegía cada uno y podían castigarlo. El secreto, las urnas, el padrón y los fiscales protegen esa libertad. También importa que los centros de votación sean accesibles para personas con dificultades de movilidad o de visión.',
   ['El secreto evita represalias.', 'El control da confianza.', 'La accesibilidad también es un derecho.'])],
 'recuerda': [
  R('Sufragio universal', 'Derecho a votar de toda la ciudadanía adulta, sin exclusiones por sexo o riqueza.', 'Las elecciones actuales.'),
  R('Voto censitario', 'Sistema en el que solo vota quien tiene determinados bienes o ingresos.', 'Exigir propiedades.'),
  R('Voto secreto', 'Garantía de que la elección de cada persona no pueda ser conocida.', 'La cabina de votación.'),
  R('Padrón', 'Lista oficial de las personas habilitadas para votar en una elección determinada.', 'La lista de la mesa.')]}

L2['2'] = {'temas': [
 NP(T('Obstáculos de ayer',
   causas('Desigualdad civil', [('Las leyes ponían a las casadas bajo la autoridad del marido', 'legal'), ('Muchas niñas no accedían a la escuela', 'educativa'), ('Se creía que la casa era su único lugar', 'cultural'), ('No tenían ingresos propios', 'económica')], ['Poca autonomía', 'Sin voz política', 'Menos oportunidades']),
   mx('Tocá las situaciones que limitan la autonomía de una mujer.', '[[Necesita permiso de su marido para firmar un contrato|1]] [[Elige qué carrera estudiar|0]] [[No puede abrir una cuenta a su nombre|1]] [[Administra su propio sueldo|0]] [[Se le prohíbe ejercer una profesión|1]]'),
   ('Autonomía', 'Capacidad de una persona para tomar decisiones sobre su vida sin depender del permiso de otra.'),
   'Durante mucho tiempo las leyes de numerosos países trataron a las mujeres casadas casi como menores de edad. No podían disponer libremente de sus bienes ni ejercer ciertas tareas sin autorización. En Argentina el Código Civil mantuvo esas limitaciones durante décadas, y recién las reformas de 1926 y 1968 ampliaron su capacidad. La patria potestad compartida llegó en 1985.',
   ['La desigualdad estaba escrita en normas.', 'La educación abrió caminos.', 'Las reformas fueron graduales.']),
   'Durante mucho tiempo las leyes de numerosos países trataron a las mujeres casadas casi como menores de edad. No podían disponer libremente de sus bienes, firmar contratos ni ejercer ciertas profesiones sin autorización del marido. Esas limitaciones se fueron eliminando mediante reformas de los códigos civiles, con fechas muy distintas según cada país. En algunos lugares todavía quedan normas que las tratan de forma desigual.'),
 T('Cambios que todavía siguen',
   periodos('Una joven hace cien años', 'Una joven hoy', [('🎓', 'Acceso a la universidad', 'excepcional', 'habitual en muchos países', 'c'), ('🗳️', 'Voto femenino', 'raro', 'reconocido casi en todo el mundo', 'c'), ('🧠', 'Capacidad para aprender', 'la misma', 'la misma', 'p'), ('💬', 'Deseo de decidir su vida', 'presente', 'presente', 'p')]),
   periodos_x('Trabajo femenino antes', 'Trabajo femenino ahora', [('👩‍🔬', 'Profesiones abiertas', 'pocas', 'muchas más', 'c'), ('👩‍⚖️', 'Cargos de decisión', 'casi ninguno', 'en aumento', 'c'), ('🧺', 'Cuidados en la casa', 'suelen recaer más en ellas', 'suelen recaer más en ellas', 'p'), ('⚖️', 'Reclamo de igual trato', 'vigente', 'vigente', 'p')]),
   ('Brecha', 'Distancia o diferencia que se observa entre dos grupos en sus ingresos, oportunidades o acceso.'),
   'Los avances son enormes, pero no parejos. Hoy muchas mujeres estudian, votan y dirigen instituciones, y al mismo tiempo suelen ganar menos en promedio y dedicar más horas al cuidado de hijos y familiares. Las diferencias se miden con datos, como encuestas sobre el uso del tiempo. Conocerlos permite pensar políticas, por ejemplo licencias compartidas o jardines cercanos.',
   ['La igualdad legal no alcanza sola.', 'Los datos muestran las brechas.', 'Compartir cuidados ayuda.']),
 T('Leer una oferta de trabajo',
   marcar('Dos avisos de empleo', ('Primer aviso', '{{Buscamos varón|exclusión}} de {{buena presencia|requisito ajeno}} para técnico.', 'Deja afuera por rasgos que no miden la tarea.'), ('Segundo aviso', '{{Buscamos técnico o técnica|apertura}} con {{experiencia en redes|requisito real}}.', 'Pide solo lo que el puesto necesita.')),
   unir('Uní cada medida con el problema que atiende.', [('Licencia para ambos progenitores', 'cuidados repartidos de forma despareja'), ('Igual pago por igual tarea', 'diferencias de salario'), ('Canal de denuncia en el trabajo', 'situaciones de acoso')]),
   ('Discriminación', 'Trato desigual e injustificado que perjudica a una persona por pertenecer a un determinado grupo.'),
   'La Convención sobre la eliminación de todas las formas de discriminación contra la mujer, aprobada por las Naciones Unidas en 1979, pide a los Estados cambiar leyes y prácticas. No se trata solo de prohibir: también de promover igualdad real en la educación, el empleo, la salud y la política. Un comité revisa los informes de cada país y hace recomendaciones.',
   ['Discriminar es tratar distinto sin razón.', 'Los Estados asumen compromisos.', 'Hay mecanismos de seguimiento.'])],
 'recuerda': [
  R('Autonomía', 'Posibilidad de decidir sobre la propia vida sin necesitar la autorización de otra persona.', 'Administrar su sueldo.'),
  R('Brecha', 'Diferencia que se puede medir entre dos grupos en ingresos, tiempo, oportunidades o acceso.', 'Distinto salario promedio.'),
  R('Sufragistas', 'Mujeres que se organizaron para reclamar el derecho a votar y ser elegidas.', 'Sus marchas.'),
  R('Convención', 'Acuerdo internacional que crea obligaciones para los Estados que deciden adherirse.', 'La de 1979.')]}

L2['3'] = {'temas': [
 T('Proteger sin aislar',
   balanza('¿Conviene que la escuela enseñe también la lengua de una comunidad minoritaria?', [('Ayuda a conservar la cultura propia', 'favor', 2), ('Mejora el vínculo de las familias con la escuela', 'favor', 1), ('Requiere docentes preparados', 'contra', 1), ('Exige materiales que no siempre existen', 'contra', 1)]),
   balanza_x('¿Conviene que todos los avisos oficiales sean en un solo idioma?', [('Es más barato de producir', 'favor', 1), ('Simplifica los trámites internos', 'favor', 1), ('Parte de la población no los entiende', 'contra', 2), ('Algunas personas pierden acceso a sus derechos', 'contra', 2)]),
   ('Diversidad cultural', 'Convivencia en una sociedad de distintas lenguas, creencias, costumbres y formas de ver el mundo.'),
   'Respetar a una minoría no significa separarla del resto, sino asegurar que pueda participar sin tener que renunciar a su identidad. La educación intercultural busca que las distintas lenguas y saberes tengan lugar en el aula. Cuando un Estado solo reconoce una forma de vivir, muchas personas quedan en desventaja para estudiar, hacer trámites o defenderse en un juicio.',
   ['Participar no exige renunciar.', 'La lengua es parte de la identidad.', 'La diversidad pide recursos.']),
 T('Del rechazo a la protección',
   reco('Un caso de trato desigual', 'El caso', ('Hecho', '🚫', 'un club niega la entrada a alguien por su religión', 'injusto'), ('Aviso', '📞', 'la persona lo cuenta y reúne testimonios', 'registrado'), ('Denuncia', '🏢', 'un organismo o la justicia recibe el reclamo', 'en trámite'), ('Reparación', '🤝', 'se ordena permitir el ingreso y evitar que se repita', 'resuelto')),
   clas('Ubicá cada acción.', ['Discrimina', 'Incluye'], [['Rechazar un alquiler por el origen del inquilino', 0], ['Adaptar el horario de un examen por una fiesta religiosa', 1], ['Burlarse del acento de un compañero', 0], ['Ofrecer un intérprete de lengua de señas', 1]]),
   ('Prejuicio', 'Opinión que se forma de antemano sobre personas o grupos, sin conocerlos ni tener razones suficientes para sostenerla.'),
   'La discriminación suele empezar con prejuicios y estereotipos que atribuyen a todo un grupo las mismas características. Puede ser abierta, como prohibir un ingreso, o más difícil de ver, como una regla igual para todos que perjudica siempre a los mismos. Frente a esos casos conviene registrar lo ocurrido, buscar testigos y acudir a los organismos o tribunales que reciben denuncias.',
   ['Los prejuicios generalizan.', 'Algunas barreras son poco visibles.', 'Denunciar permite reparar.']),
 NP(T('Territorio e identidad',
   causas('Reclamo indígena', [('Muchas comunidades no tienen títulos de sus tierras', 'legal'), ('Hay proyectos que afectan ríos y montes', 'ambiental'), ('Las lenguas propias pierden hablantes', 'cultural'), ('No siempre se las consulta', 'política')], ['Pedidos de títulos', 'Pedidos de consulta', 'Escuelas bilingües']),
   eleg('Elegí la respuesta que corresponde.', [('Un proyecto puede afectar el río del que vive una comunidad. ¿Qué corresponde?', ['Consultarla antes de decidir', 'Avisarle cuando esté terminado', 'No informarle nada'], 'La consulta es previa.'), ('¿Qué significa que un pueblo es preexistente?', ['Que habitaba el territorio antes de formarse el Estado', 'Que llegó el año pasado', 'Que no tiene derechos'], 'Estaba antes.'), ('¿Para qué sirve el título comunitario?', ['Para proteger las tierras que la comunidad ocupa', 'Para vender la lengua', 'Para evitar la escuela'], 'Da seguridad sobre el territorio.')]),
   ('Consulta previa', 'Derecho de los pueblos indígenas a ser escuchados antes de decidir medidas que puedan afectarlos.'),
   'La Constitución argentina, desde la reforma de 1994, reconoce la preexistencia étnica y cultural de los pueblos indígenas, su derecho a una educación bilingüe e intercultural y la propiedad comunitaria de las tierras que tradicionalmente ocupan. El país también adhirió al Convenio 169 de la Organización Internacional del Trabajo, que pide consultar a las comunidades. En los hechos, cumplir estos compromisos todavía sigue generando conflictos.',
   ['El reconocimiento está escrito.', 'La tierra es parte de la identidad.', 'Falta garantizar su cumplimiento.']),
   'El Convenio 169 de la Organización Internacional del Trabajo y la declaración de las Naciones Unidas de 2007 reconocen derechos de los pueblos indígenas sobre su cultura, sus lenguas y sus tierras. También piden consultarlos antes de decidir medidas que los afecten. Cada Estado los incorpora de manera diferente en su constitución y sus leyes, y en muchos casos cumplirlos sigue generando conflictos.')],
 'recuerda': [
  R('Minoría', 'Grupo con rasgos compartidos que tiene menor número o menor poder que el resto.', 'Una comunidad de otra lengua.'),
  R('Prejuicio', 'Idea que se tiene sobre alguien antes de conocerlo y sin razones suficientes.', 'Juzgar por el acento.'),
  R('Interculturalidad', 'Relación de respeto y aprendizaje mutuo entre personas de culturas diferentes.', 'Un aula bilingüe.'),
  R('Consulta previa', 'Obligación de escuchar a una comunidad antes de tomar decisiones que la afecten.', 'Antes de una obra.')]}

L2['4'] = {'temas': [
 T('Lo que cambió la tecnología',
   periodos('Guardar datos en papel', 'Guardar datos en internet', [('🗂️', 'Copias posibles', 'pocas', 'incontables', 'c'), ('🌍', 'Quién puede acceder', 'quien está en la oficina', 'personas de cualquier lugar', 'c'), ('🪪', 'Los datos hablan de una persona', 'sí', 'sí', 'p'), ('🔒', 'Necesidad de cuidarlos', 'existe', 'existe', 'p')]),
   periodos_x('Una foto en un álbum familiar', 'Una foto publicada en una red', [('👀', 'Cantidad de personas que la ven', 'muy pocas', 'potencialmente miles', 'c'), ('🧽', 'Facilidad para borrarla', 'alta', 'baja', 'c'), ('🙂', 'Persona que aparece', 'la misma', 'la misma', 'p'), ('🤝', 'Respeto que merece', 'el mismo', 'el mismo', 'p')]),
   ('Datos personales', 'Cualquier información que permite identificar a una persona, como su nombre, documento, ubicación o imagen.'),
   'La tecnología creó situaciones que las normas antiguas no imaginaban. Hoy una empresa puede reunir ubicaciones, gustos y horarios y armar un perfil detallado. Por eso muchas leyes exigen consentimiento para usar los datos, permiten saber qué se guarda y pedir que se corrija o elimine. Son derechos que hay que conocer, porque casi nadie lee las condiciones antes de aceptarlas.',
   ['Los datos revelan mucho.', 'El consentimiento importa.', 'Se puede pedir una corrección.']),
 NP(T('El ambiente como derecho',
   N(linea(('Conferencia de la ONU sobre el Medio Humano', 1972, '🌍'), ('Cumbre de la Tierra en Río de Janeiro', 1992, '🌱'), ('Reforma constitucional argentina: derecho a un ambiente sano', 1994, '📜'), ('La ONU reconoce el derecho a un ambiente sano', 2022, '🌿')), p={'siglos': False, 'items': [{'t': 'Conferencia de la ONU sobre el Medio Humano', 'a': 1972, 'e': '🌍'}, {'t': 'Cumbre de la Tierra en Río de Janeiro', 'a': 1992, 'e': '🌱'}, {'t': 'Acuerdo de París sobre el clima', 'a': 2015, 'e': '📜'}, {'t': 'La ONU reconoce el derecho a un ambiente sano', 'a': 2022, 'e': '🌿'}]}),
   mx('Tocá las acciones que ayudan a ejercer el derecho a un ambiente sano.', '[[Pedir información sobre la calidad del agua|1]] [[Tirar pilas al río|0]] [[Participar en una audiencia pública|1]] [[Ocultar un derrame|0]] [[Denunciar un basural clandestino|1]]'),
   ('Audiencia pública', 'Reunión abierta en la que la ciudadanía opina antes de que se decida un asunto de interés general.'),
   'El cuidado de la naturaleza pasó a pensarse como un derecho de las personas, incluso de las que todavía no nacieron. La Constitución argentina reformada en 1994 reconoce el derecho a un ambiente sano y equilibrado y el deber de preservarlo. Quien causa un daño tiene la obligación de recomponerlo. Para ejercer ese derecho son importantes la información y la participación.',
   ['Es un derecho y también un deber.', 'Alcanza a las generaciones futuras.', 'Participar ayuda a protegerlo.']),
   'El cuidado de la naturaleza pasó a pensarse como un derecho de las personas, incluso de las que todavía no nacieron. Muchas constituciones reconocen el derecho a un ambiente sano y el deber de preservarlo, y en 2022 la Asamblea General de las Naciones Unidas lo declaró un derecho humano. Para ejercerlo son importantes el acceso a la información, la participación y la posibilidad de acudir a la justicia.'),
 T('Sostener un reclamo nuevo',
   balanza('¿Debe reconocerse el derecho a desconectarse fuera del horario de trabajo?', [('Protege el descanso y la salud', 'favor', 2), ('Permite compartir tiempo con la familia', 'favor', 1), ('Algunas urgencias necesitan respuesta', 'contra', 1), ('Cuesta aplicarlo en ciertos empleos', 'contra', 1)]),
   balanza_x('¿Debe ser obligatorio que los servicios públicos sigan atendiendo sin internet?', [('Incluye a quienes no usan tecnología', 'favor', 2), ('Sirve cuando fallan los sistemas', 'favor', 1), ('Mantener dos vías cuesta más', 'contra', 1), ('Los trámites presenciales suelen ser más lentos', 'contra', 1)]),
   ('Reclamo', 'Pedido fundado que una persona o un grupo dirige a una autoridad para que atienda un derecho.'),
   'Cuando aparece una necesidad nueva, primero hay que explicarla y mostrar a quién afecta. Después se discute si alcanza con las normas existentes o hace falta otra. No todo deseo se convierte en derecho: se necesitan argumentos, acuerdos y una forma de garantizarlo. Ese debate es parte de la ciudadanía, porque los derechos se construyen, se defienden y a veces también se pierden.',
   ['Un reclamo necesita fundamentos.', 'Los derechos se debaten.', 'Reconocerlos no es el final.'])],
 'recuerda': [
  R('Privacidad', 'Derecho a decidir qué información propia se comparte, con quién y para qué.', 'Ajustar una cuenta.'),
  R('Consentimiento', 'Permiso claro y libre que una persona da después de entender qué está aceptando.', 'Aceptar el uso de datos.'),
  R('Ambiente sano', 'Entorno que permite vivir con salud y que las generaciones futuras también puedan disfrutar.', 'Agua limpia.'),
  R('Amparo', 'Acción judicial rápida para frenar un acto que amenaza o viola un derecho.', 'Ante un basural.')]}

ACT2 = {
'1': [
 CLA('[[esquema]] Clasificá cada regla electoral.', ['Restringe el voto', 'Amplía o protege el voto'], [('pedir propiedades para votar', 0), ('permitir votar sin saber leer', 1), ('excluir a las mujeres', 0), ('poner cabinas reservadas', 1)], 'Algunas reglas dejan gente afuera.'),
 MC('[[comparar]] ¿Qué frase define mejor el sufragio universal?', ['A: | «Votan quienes | pagan impuestos.»', 'B: | «Vota toda la | ciudadanía adulta.»', 'C: | «Votan solo los | que estudiaron.»'], 'B: | «Vota toda la | ciudadanía adulta.»', 'No excluye por dinero ni estudios.', 'analizar'),
 FB('El sistema que solo deja votar a quienes tienen ciertos bienes se llama voto ___.', ['censitario', 'restringido'], 'Depende de la riqueza.'),
 KWIA('Alguien propone que solo voten quienes terminaron la universidad. Respondele.', 'Sería excluir a la mayoría; las decisiones afectan a todas las personas y todas deben poder participar en igualdad.', 'Se valora que argumente sobre igualdad y a quiénes dejaría afuera.')],
'2': [
 ORD('[[etapas]] Ordená cómo un reclamo puede cambiar una norma.', ['Se detecta una desigualdad', 'Las afectadas se organizan', 'Se debate un proyecto', 'Se aprueba la reforma'], 'La organización impulsa los cambios.'),
 UNI('[[causas]] Uní cada dato con lo que muestra.', [('Más horas de cuidado en casa', 'Reparto desigual de tareas'), ('Menor salario promedio', 'Brecha de ingresos'), ('Pocas directoras en empresas', 'Barreras para llegar a decidir')], 'Los datos revelan desigualdades.'),
 MC('Dos personas hacen la misma tarea, con igual experiencia, y una cobra menos por ser mujer. ¿Qué ocurre?', ['Hay discriminación', 'Es un premio', 'Es voto censitario'], 'Hay discriminación', 'El trato desigual no tiene razón válida.'),
 TF('Reconocer la igualdad en la ley garantiza que ya no existan diferencias en la práctica.', 'Falso', 'Hay que hacerla cumplir y medir resultados.')],
'3': [
 TAP('[[error]] Tocá la anotación equivocada sobre las minorías.', ['Una minoría puede tener poco poder de decisión.', 'Todas las personas de un grupo piensan exactamente igual.', 'Sus integrantes tienen derecho a no ser discriminados.'], 1, 'Cada persona es distinta.'),
 CLA('[[esquema]] Ubicá cada medida según lo que protege.', ['Lengua y cultura', 'Acceso y participación'], [('materiales escolares bilingües', 0), ('rampas y ascensores', 1), ('respetar una celebración propia', 0), ('intérpretes en los trámites', 1)], 'Se protegen distintos aspectos.'),
 MC('Una regla exige el mismo uniforme y prohíbe cualquier símbolo religioso. ¿Qué conviene analizar?', ['Si perjudica a algunos grupos sin necesidad', 'Si el color está de moda', 'Si el club ganó'], 'Si perjudica a algunos grupos sin necesidad', 'Una regla igual puede afectar distinto.'),
 FB('La opinión formada sobre un grupo sin conocerlo se llama ___.', ['prejuicio', 'un prejuicio'], 'Suele llevar a discriminar.')],
'4': [
 MC('[[comparar]] ¿Cuál es el consentimiento más válido para usar datos?', ['A: | «Una casilla ya | marcada de antes.»', 'B: | «Un sí claro tras | leer para qué.»', 'C: | «El silencio de | la persona.»'], 'B: | «Un sí claro tras | leer para qué.»', 'Debe ser libre e informado.', 'analizar'),
 UNI('[[causas]] Uní cada cambio con el derecho que puso en discusión.', [('Aplicaciones que registran ubicaciones', 'Privacidad de los datos'), ('Ríos contaminados por desechos', 'Ambiente sano'), ('Mensajes de trabajo a toda hora', 'Derecho al descanso')], 'Los cambios crean reclamos.'),
 ORD('[[etapas]] Ordená los pasos para reclamar por un derecho afectado.', ['Reconocer el daño', 'Reunir pruebas', 'Presentar el reclamo', 'Seguir la respuesta'], 'Un reclamo ordenado tiene más fuerza.'),
 KWIA('Elegí una aplicación que uses y explicá qué datos pide y cuáles te parecen innecesarios.', 'Por ejemplo, una linterna que pide contactos y ubicación: esos permisos no hacen falta para que funcione.', 'Se valora que nombre datos concretos y justifique cuáles sobran.')],
'5': [
 escape(MC('Relámpago. ¿Qué garantiza que nadie sepa a quién votaste?', ['El voto secreto', 'El veto', 'El padrón'], 'El voto secreto', 'Protege de presiones.')),
 MEM('Relámpago. Uní cada palabra con su pista.', [('Sufragio', 'votar'), ('Brecha', 'diferencia'), ('Minoría', 'menos poder'), ('Privacidad', 'datos')], 'Vocabulario de derechos.'),
 sopa(['VOTO', 'IGUAL', 'MUJER', 'LENGUA', 'DATOS', 'RIO'], 'Encontrá seis palabras de la misión.', 'Derechos.'),
 TF('Relámpago. La lista de derechos quedó cerrada y no puede ampliarse.', 'Falso', 'Surgen necesidades nuevas.', 'error')]}

EX2 = [
 [1, MC('Un país permite votar solo a varones con propiedades. ¿Qué dos exclusiones aplica?', ['Por sexo y por riqueza', 'Por idioma y por edad', 'Por altura y por oficio'], 'Por sexo y por riqueza', 'Quedan afuera mujeres y personas sin bienes.')],
 [1, FB('El derecho a votar de toda la ciudadanía adulta se llama sufragio ___.', ['universal', 'el universal'], 'No excluye por sexo ni dinero.')],
 [1, CLA('Separá lo que protege el voto libre.', ['Lo protege', 'Lo amenaza'], [('el secreto', 0), ('la compra de votos', 1), ('los fiscales en las mesas', 0), ('las presiones de un jefe', 1)], 'La libertad necesita garantías.')],
 [2, ORD('Ordená de la más antigua a la más reciente.', ['Declaración de Olympe de Gouges', 'Primeros países con voto femenino', 'Convención de la ONU de 1979'], 'El reclamo tiene siglos.')],
 [2, SA('Una mujer necesita el permiso de su marido para vender un bien propio. ¿Qué capacidad de decidir sobre su vida le falta?', ['autonomía', 'autonomia', 'la autonomía', 'la autonomia'], 'No puede decidir por sí sola.')],
 [2, TF('Las tareas de cuidado repartidas de forma desigual pueden limitar el estudio o el empleo.', 'Verdadero', 'El tiempo disponible es menor.')],
 [3, MC('Una escuela suma intérprete de señas para un estudiante sordo. ¿Qué busca?', ['Que participe en igualdad', 'Separarlo del curso', 'Darle un privilegio sin motivo'], 'Que participe en igualdad', 'Quita una barrera.')],
 [3, UNI('Uní cada concepto con su ejemplo.', [('prejuicio', 'suponer cómo es alguien por su origen'), ('consulta previa', 'escuchar antes de una obra'), ('interculturalidad', 'aprender de ambas lenguas')], 'Son ideas relacionadas.')],
 [3, ORD('Ordená la respuesta ante un caso de discriminación.', ['Ocurre el trato injusto', 'Se registra lo sucedido', 'Se presenta la denuncia', 'Se ordena reparar'], 'Cada paso ayuda al siguiente.')],
 [4, MC('Una fábrica contamina un arroyo que usa un pueblo. ¿Qué derecho está en juego?', ['El derecho a un ambiente sano', 'El derecho de veto', 'El voto censitario'], 'El derecho a un ambiente sano', 'El daño afecta la salud.')],
 [4, FB('El permiso libre e informado para usar datos propios se llama ___.', ['consentimiento', 'el consentimiento'], 'Debe ser claro.')],
 [4, CLA('Ubicá cada acción sobre los datos.', ['Cuida la privacidad', 'La expone'], [('revisar los permisos de una aplicación', 0), ('publicar el documento en una red', 1), ('usar una clave distinta en cada cuenta', 0), ('compartir la ubicación con desconocidos', 1)], 'Cada hábito influye.')]]

CAR2 = {
'1': car(['En un club solo votan los socios que pagan la cuota más cara. Explicá a quiénes perjudica y qué regla propondrías.', 'Preguntá a una persona mayor de tu familia o conocida cómo recuerda la primera vez que votó y anotalo.', 'Compará el voto en voz alta con el voto secreto: decí qué riesgo tiene cada situación para quien vota.', 'Un país baja la edad para votar de dieciocho a dieciséis años. Explicá un argumento a favor y otro en contra del cambio.'],
   ['Perjudica a quienes no pueden pagar más; una regla justa daría un voto igual a cada socio al día.', 'La respuesta debe contar cuándo fue, cómo se sintió y algo que haya cambiado desde entonces en la votación.', 'En voz alta se puede castigar o presionar al votante; en secreto elige libremente sin que otros lo sepan.', 'A favor, suma la voz de jóvenes afectados; en contra, algunos creen que les falta experiencia o información.']),
'2': car(['Una empresa asciende casi siempre a varones aunque hay mujeres igual de preparadas. Explicá qué puede estar pasando y cómo comprobarlo.', 'Anotá durante un día quién hace cada tarea en una casa y sacá una conclusión sobre el reparto.', 'Compará la igualdad que figura en una ley con la que se vive: da un ejemplo de cada una.', 'Una ciudad quiere reducir la distancia entre los ingresos de mujeres y varones. Explicá qué medida elegirías y cómo sabrías si funcionó.'],
   ['Puede haber prejuicios o barreras; se comprueba comparando ascensos, experiencia y sueldos de ambos grupos.', 'La respuesta debe listar tareas y personas, y decir si el tiempo está repartido de manera pareja o no.', 'La ley puede fijar igual salario; en la práctica puede persistir una diferencia en cargos o ingresos.', 'Por ejemplo jardines o licencias compartidas; funcionaría si con datos se reduce la brecha en unos años.']),
'3': car(['Un estudiante recién llegado casi no habla el idioma del aula y queda aislado. Explicá qué medidas lo ayudarían y por qué.', 'Escribí un cartel breve para tu escuela que invite a respetar las diferencias sin usar estereotipos.', 'Compará dar exactamente lo mismo a todos con dar apoyos según la necesidad, usando un ejemplo de cada caso.', 'Van a construir una ruta sobre tierras de una comunidad indígena. Explicá qué debería hacer el gobierno antes de decidir y por qué.'],
   ['Materiales en dos idiomas, un compañero guía o un intérprete le permiten participar y aprender sin perder su lengua.', 'El cartel debe tener un mensaje respetuoso y concreto, que no burle ni generalice sobre ningún grupo.', 'Un mismo libro para todos es igualdad de trato; un libro en braille para quien no ve permite igualdad real.', 'Debe consultar a la comunidad antes, porque la obra afecta su territorio, su forma de vida y sus derechos.']),
'4': car(['Una aplicación de juegos pide acceso a tus contactos, fotos y ubicación. Explicá qué harías y por qué.', 'Buscá un problema ambiental cercano y anotá a quién afecta, quién debería actuar y qué se podría pedir.', 'Compará los derechos que preocupaban hace cien años con uno que haya surgido por la tecnología.', 'Un grupo pide que no se le exija responder mensajes laborales de noche. Explicá por qué puede considerarse un derecho y qué dificultad tendría.'],
   ['Conviene negar lo que no hace falta o no instalarla, porque esos datos revelan mucho y pueden usarse mal.', 'La respuesta debe nombrar el problema, las personas afectadas, un responsable y un pedido realizable.', 'Antes pesaban el voto o la jornada; hoy también importa proteger datos, algo ligado a internet.', 'Protege el descanso y la salud; podría ser difícil en tareas de urgencia, que necesitan guardias acordadas.'])}

guardar('contenido/ciudadania-2/mision-1/mision-1.json', L1, ajustes=ajustes(ACT1, EX1, CAR1, 'Nivel jefe: las leyes'))
guardar('contenido/ciudadania-2/mision-2/mision-2.json', L2, ajustes=ajustes(ACT2, EX2, CAR2, 'Nivel jefe: derechos'))
