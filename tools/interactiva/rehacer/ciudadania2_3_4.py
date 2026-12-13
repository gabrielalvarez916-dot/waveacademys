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
def NE(o, **p): o['neutro'] = {'p': p}; return o       # otra versión del ejemplo o la práctica
def LN(*h): return {'siglos': False, 'items': [{'t': t, 'a': a, 'e': e} for t, a, e in h]}
# ===================== MISIÓN 3 · PODER JUDICIAL =====================
L3 = {}
L3['1'] = {'temas': [
 T('Del conflicto a la sentencia',
   reco('Un celular que llegó fallado', 'El reclamo', ('Compra', '📱', 'el teléfono deja de funcionar a la semana', 'un problema'), ('Reclamo', '✉️', 'la compradora pide una solución al comercio', 'sin respuesta'), ('Demanda', '📄', 'presenta el caso ante la autoridad que puede decidir', 'en trámite'), ('Resolución', '✅', 'se ordena cambiar el equipo o devolver el dinero', 'resuelto')),
   eleg('Elegí la respuesta que corresponde.', [('Un comercio no responde un reclamo por una heladera fallada. ¿Qué conviene reunir?', ['Factura, mensajes y fotos', 'Rumores de otros clientes', 'Nada, alcanza con enojarse'], 'Las pruebas sostienen el pedido.'), ('¿Qué hace un juez antes de decidir?', ['Escucha a las partes y analiza las pruebas', 'Tira una moneda', 'Pregunta a sus amigos'], 'Debe oír a ambos lados.'), ('¿Qué distingue una sentencia de un consejo?', ['La sentencia es obligatoria', 'El consejo tiene más fuerza', 'No hay diferencia'], 'Hay que cumplirla.')]),
   ('Demanda', 'Presentación escrita con la que una persona pide a un juez que resuelva un conflicto a su favor.'),
   'Un tribunal no sale a buscar problemas: interviene cuando alguien se los presenta. Quien reclama tiene que explicar qué pasó, qué pide y con qué pruebas lo sostiene. La otra parte recibe esa información y puede defenderse. Recién después de escuchar a ambas se decide, y la decisión tiene que explicar por qué se aplica una norma y no otra.',
   ['Alguien tiene que presentar el caso.', 'Ambas partes pueden defenderse.', 'La decisión se explica con razones.']),
 NP(T('Instancias para revisar',
   tabla('Tres niveles', ['Nivel', 'Qué hace', 'Quién lo integra'], [['Juzgado', 'resuelve primero', 'un juez'], ['Cámara', 'revisa apelaciones', 'varios jueces'], ['Corte', 'último control', 'ministros']], 'Una decisión discutida puede ser revisada por jueces de un nivel superior.'),
   clas('Ubicá cada caso en el fuero que corresponde.', ['Familia', 'Laboral', 'Penal'], [['Acordar el cuidado de un hijo tras una separación', 0], ['Reclamar sueldos que no se pagaron', 1], ['Investigar el ingreso violento a una casa', 2], ['Fijar la cuota de alimentos de una niña', 0]]),
   ('Apelación', 'Pedido para que un tribunal superior revise una decisión que una de las partes considera equivocada.'),
   'Los jueces pueden equivocarse, y por eso existen distintos niveles. En Argentina hay justicia nacional y federal, y además cada provincia organiza sus propios tribunales. Después de la primera sentencia, quien no está de acuerdo puede apelar ante una cámara. La Corte Suprema de Justicia de la Nación está en la cima y solo trata determinados casos, sobre todo cuando se discute la Constitución.',
   ['Hay varios niveles de tribunales.', 'Apelar es pedir una revisión.', 'La Corte trata casos especiales.']),
   'Los jueces pueden equivocarse, y por eso existen distintos niveles. Cada país organiza sus tribunales a su manera, muchas veces con juzgados, cámaras de apelación y un tribunal máximo. Quien no está de acuerdo con la primera sentencia puede pedir que otros jueces la revisen dentro de un plazo. El tribunal más alto suele ocuparse solo de determinados casos, sobre todo cuando se discute la constitución.'),
 T('Barreras para acceder',
   causas('Justicia lejana', [('Contratar ayuda legal puede ser muy caro', 'económica'), ('El tribunal queda a muchos kilómetros', 'geográfica'), ('El lenguaje de los escritos cuesta entenderlo', 'cultural'), ('Los trámites demoran años', 'práctica')], ['Derechos sin reclamar', 'Abandono del caso', 'Desconfianza']),
   unir('Uní cada barrera con una medida que ayude a superarla.', [('No poder pagar un abogado', 'defensa gratuita'), ('Vivir lejos del juzgado', 'audiencias a distancia'), ('No entender la sentencia', 'redacción en lenguaje claro')]),
   ('Acceso a la justicia', 'Posibilidad real de que cualquier persona reclame por sus derechos y obtenga una respuesta en un tiempo razonable.'),
   'Tener derechos escritos sirve poco si no se puede reclamar cuando no se respetan. Por eso muchos sistemas ofrecen defensores públicos, consultorios jurídicos gratuitos, mediación y oficinas cercanas a los barrios. También importa que las personas con discapacidad puedan entrar y comunicarse, y que quienes hablan otra lengua cuenten con intérprete. Una respuesta que llega demasiado tarde también es una forma de injusticia.',
   ['Los derechos deben poder reclamarse.', 'Existen apoyos gratuitos.', 'La demora también perjudica.'])],
 'recuerda': [
  R('Tribunal', 'Órgano formado por uno o varios jueces que resuelve conflictos aplicando las normas.', 'Una cámara laboral.'),
  R('Fuero', 'Área de la justicia que se especializa en un tipo de conflictos determinado.', 'El de familia.'),
  R('Apelación', 'Pedido de revisión de una sentencia ante un tribunal de un nivel superior.', 'Ir a la cámara.'),
  R('Defensor público', 'Abogado que el Estado ofrece para asistir a quienes no pueden pagar uno.', 'En un juicio penal.')]}

L3['2'] = {'temas': [
 T('Depender o decidir libre',
   periodos('Juez que depende del gobierno', 'Juez con garantías', [('📞', 'Llamados para influir', 'frecuentes y eficaces', 'se rechazan y se denuncian', 'c'), ('🚪', 'Riesgo de ser echado por un fallo', 'alto', 'muy bajo', 'c'), ('📜', 'Normas que debe aplicar', 'las vigentes', 'las vigentes', 'p'), ('👥', 'Deber de escuchar a las partes', 'existe', 'existe', 'p')]),
   periodos_x('Designación a dedo', 'Designación por concurso', [('📝', 'Antecedentes comparados', 'no', 'sí', 'c'), ('🤝', 'Favores que quedan pendientes', 'más probables', 'menos probables', 'c'), ('⚖️', 'Función que cumplirá', 'juzgar', 'juzgar', 'p'), ('📚', 'Necesidad de saber derecho', 'existe', 'existe', 'p')]),
   ('Imparcialidad', 'Actitud del juez que decide sin favorecer de antemano a ninguna de las partes del conflicto.'),
   'La independencia mira hacia afuera: que nadie con poder pueda ordenar el resultado. La imparcialidad mira hacia el caso: que el juez no tenga interés ni prejuicio a favor de alguien. Si es pariente de una parte, tiene un negocio en juego o ya opinó sobre el asunto, debe apartarse o puede pedirse que lo aparten. Las dos condiciones sostienen la confianza en la sentencia.',
   ['Independencia y imparcialidad no son iguales.', 'Un interés personal obliga a apartarse.', 'La confianza depende de ambas.']),
 T('Discutir las garantías',
   balanza('¿Conviene que los jueces permanezcan en el cargo mientras actúen correctamente?', [('No temen perder el puesto por un fallo', 'favor', 2), ('Ganan experiencia con los años', 'favor', 1), ('Puede haber poca renovación', 'contra', 1), ('Remover a quien actúa mal puede ser lento', 'contra', 2)]),
   balanza_x('¿Conviene que los jueces se elijan por voto popular?', [('La ciudadanía participa en la selección', 'favor', 1), ('Podría aumentar el interés por la justicia', 'favor', 1), ('Tendrían que hacer campaña y buscar apoyos', 'contra', 2), ('Podrían fallar para caer bien y no según la ley', 'contra', 2)]),
   ('Inamovilidad', 'Garantía que impide separar a un juez de su cargo sin una causa prevista y un procedimiento especial.'),
   'Los países no coinciden en cómo elegir y controlar a sus jueces. Algunos usan concursos y acuerdos parlamentarios, otros nombramientos del gobierno y en unos pocos hay elecciones. Cada sistema busca un equilibrio entre independencia, idoneidad y control. Por eso conviene preguntar quién elige, cuánto dura el cargo, quién puede remover y por qué motivos, antes de juzgar si protege bien.',
   ['No existe un único sistema.', 'Toda opción tiene riesgos.', 'Importa quién puede remover.']),
 NP(T('El camino de una designación',
   NE(reco('Cómo se designa un juez federal', 'La candidatura', ('Concurso', '📝', 'el Consejo de la Magistratura evalúa antecedentes y exámenes', 'en evaluación'), ('Terna', '3️⃣', 'eleva tres nombres al Poder Ejecutivo', 'propuesta'), ('Elección', '🖊️', 'el Ejecutivo elige y envía el pliego', 'postulado'), ('Acuerdo', '🏛️', 'el Senado aprueba o rechaza', 'designado')),
      items=[{'nombre': 'Cómo puede designarse un juez', 'ficha': 'La candidatura', 'est': [['Postulación', '📝', 'las personas interesadas presentan sus antecedentes', 'anotada'], ['Evaluación', '🔎', 'un órgano revisa estudios y experiencia', 'evaluada'], ['Propuesta', '🖊️', 'una autoridad elige un nombre', 'propuesta'], ['Aprobación', '🏛️', 'otra autoridad confirma o rechaza', 'designada']]}]),
   NE(orden('Ordená los pasos para designar un juez federal.', ['Concurso en el Consejo de la Magistratura', 'Terna de candidatos', 'Propuesta del Poder Ejecutivo', 'Acuerdo del Senado']),
      consigna='Ordena los pasos de una designación con controles.', items=[{'lista': ['Postulación de candidatos', 'Evaluación de antecedentes', 'Propuesta de un nombre', 'Aprobación por otra autoridad']}]),
   ('Consejo de la Magistratura', 'Órgano previsto por la Constitución argentina que selecciona candidatos a jueces y administra el Poder Judicial.'),
   'En Argentina la reforma de 1994 creó el Consejo de la Magistratura, integrado por representantes de distintos sectores, para reducir la discrecionalidad en las designaciones. Para la Corte Suprema el camino es otro: el Poder Ejecutivo propone y el Senado debe aprobar con dos tercios de los presentes. Los jueces de la Corte solo pueden ser removidos mediante juicio político.',
   ['Intervienen varios órganos.', 'La Corte tiene un trámite propio.', 'Repartir decisiones evita abusos.']),
   'Muchos países repartieron la designación de jueces entre varias instituciones para reducir la discrecionalidad. En algunos hay consejos que evalúan candidatos; en otros, el gobierno propone y el parlamento aprueba. Para el tribunal más alto suele exigirse un trámite especial, con mayorías amplias. La remoción también requiere un procedimiento propio, con derecho de defensa y causas definidas de antemano.')],
 'recuerda': [
  R('Independencia judicial', 'Garantía de que los jueces decidan sin presiones de otros poderes ni de particulares.', 'Rechazar un pedido.'),
  R('Imparcialidad', 'Falta de preferencia o interés del juez respecto de las partes de un caso.', 'Apartarse por parentesco.'),
  R('Inamovilidad', 'Protección que impide quitar el cargo a un juez sin causa y sin procedimiento.', 'No echar por un fallo.'),
  R('Recusación', 'Pedido de que un juez se aparte porque su imparcialidad está en duda.', 'Ante un conflicto de interés.')]}

L3['3'] = {'temas': [
 NP(T('Las reglas para adolescentes',
   NE(tabla('El régimen argentino', ['Tema', 'Qué establece'], [['Edad alcanzada', 'de 14 a 17 años'], ['Pena máxima', '15 años'], ['Prisión perpetua', 'prohibida'], ['Norma', 'Ley 27.801']], 'Rige desde 2026 y reemplazó un régimen dictado en 1980.'),
      items=[{'nombre': 'Principios internacionales', 'cols': ['Tema', 'Qué pide'], 'filas': [['Especialización', 'jueces preparados'], ['Defensa', 'abogado desde el inicio'], ['Privación de libertad', 'último recurso'], ['Identidad', 'reserva de datos']], 'cierre': 'Surgen de la Convención sobre los Derechos del Niño y de otras normas.'}]),
   NE(eleg('Elegí la respuesta que corresponde.', [('Según la ley 27.801, ¿a quién alcanza el régimen?', ['A adolescentes desde los 14 años', 'A niños de cualquier edad', 'Solo a mayores de 18'], 'Hasta antes de cumplir 18.'), ('¿Qué pena está prohibida para adolescentes?', ['La prisión perpetua', 'La reparación del daño', 'Las reglas de conducta'], 'El tope es de 15 años.'), ('Una chica de 16 años es acusada. ¿Qué le corresponde?', ['Un proceso especializado con defensa', 'El mismo trato que a un adulto', 'Una condena sin juicio'], 'Tiene garantías propias.')]),
      consigna='Elige la respuesta que corresponde.', items=[{'cons': a, 'ops': b, 'ayuda': h} for a, b, h in [('¿Qué significa que la justicia juvenil es especializada?', ['Que tiene jueces y reglas preparados para adolescentes', 'Que no hay ningún juicio', 'Que decide la escuela'], 'Atiende la edad.'), ('¿Cuándo se puede usar la privación de libertad?', ['Como último recurso', 'Como primera respuesta', 'Ante cualquier falta leve'], 'Antes van otras medidas.'), ('Una chica de 16 años es acusada. ¿Qué le corresponde?', ['Un proceso con defensa y garantías', 'Una condena sin juicio', 'No ser escuchada'], 'Tiene derechos.')]]),
   ('Punibilidad', 'Posibilidad de que una persona reciba una sanción penal, según la edad y las condiciones que fije la ley.'),
   'La ley argentina de 2026 bajó la edad de punibilidad de 16 a 14 años. Prevé jueces y equipos especializados, derechos para las víctimas y sanciones que incluyen reglas de conducta, tareas comunitarias, reparación del daño y, en los casos graves, privación de libertad. Las personas menores de 14 años no reciben penas, aunque sí pueden necesitar protección y acompañamiento del Estado y de sus familias.',
   ['Hay un régimen especial.', 'La prisión no es la única respuesta.', 'La víctima también tiene derechos.']),
   'Cada país fija desde qué edad un adolescente puede responder penalmente, y el comité de la ONU que sigue los derechos del niño recomienda no hacerlo antes de los catorce. Un sistema juvenil suele prever jueces especializados, defensa desde el inicio y medidas como reglas de conducta, tareas comunitarias o reparación. La privación de libertad queda para los casos graves y como último recurso.'),
 T('El debate sobre la edad',
   balanza('¿Conviene bajar la edad desde la que un adolescente puede ser juzgado?', [('Habría respuesta judicial ante hechos graves', 'favor', 2), ('Las víctimas podrían participar de un proceso', 'favor', 1), ('El sistema penal puede marcar la vida de un chico', 'contra', 2), ('Sin escuelas y apoyos el delito no disminuye', 'contra', 2)]),
   balanza_x('¿Conviene invertir en programas educativos para adolescentes acusados?', [('Ayudan a que no vuelvan a cometer delitos', 'favor', 2), ('Permiten terminar la escuela', 'favor', 1), ('Cuestan dinero y personal', 'contra', 1), ('Sin seguimiento pueden quedar en el papel', 'contra', 2)]),
   ('Reincidencia', 'Situación en la que una persona que ya fue sancionada vuelve a cometer un nuevo delito.'),
   'La edad de punibilidad es uno de los temas más discutidos. Quienes apoyan bajarla sostienen que los hechos graves no pueden quedar sin respuesta y que las víctimas merecen un proceso. Quienes se oponen argumentan que entrar antes al sistema penal puede empeorar la situación y que conviene actuar sobre las causas. Para opinar con fundamento ayudan los datos sobre delitos, reincidencia y resultados de cada medida.',
   ['Hay posiciones enfrentadas.', 'Las dos presentan razones.', 'Los datos mejoran la discusión.']),
 T('Cómo se informa un caso',
   marcar('Dos titulares sobre un mismo hecho', ('Primer titular', '{{Pequeño monstruo|etiqueta}} de 15 años {{ya no tiene arreglo|juicio anticipado}}.', 'Insulta y da por cerrado el futuro de una persona.'), ('Segundo titular', '{{Investigan a un adolescente|dato}} por un robo; {{la causa está en trámite|estado real}}.', 'Informa sin condenar ni revelar quién es.')),
   mx('Tocá las frases que respetan los derechos de las personas involucradas.', '[[La justicia todavía no determinó responsabilidades|1]] [[Publicamos la foto y el nombre del chico|0]] [[La víctima recibe asistencia|1]] [[Todos en ese barrio son delincuentes|0]] [[Su identidad se mantiene en reserva|1]]'),
   ('Presunción de inocencia', 'Principio según el cual toda persona acusada se considera inocente hasta que una sentencia demuestre lo contrario.'),
   'La forma de contar un hecho también afecta derechos. Publicar el nombre o la imagen de un adolescente acusado puede perseguirlo durante años, incluso si después se demuestra que no fue. Los medios y las redes deberían distinguir entre una acusación y una condena, evitar etiquetas y cuidar además a la víctima, que no siempre quiere que su historia circule ni se discuta en público.',
   ['Acusar no es condenar.', 'La identidad se protege.', 'La víctima también merece cuidado.'])],
 'recuerda': [
  R('Punibilidad', 'Posibilidad legal de aplicar una sanción penal a una persona por un hecho.', 'Depende de la edad.'),
  R('Presunción de inocencia', 'Derecho a ser tratado como inocente mientras no haya una sentencia condenatoria.', 'Antes del juicio.'),
  R('Garantías', 'Protecciones que aseguran un proceso justo para toda persona acusada de un delito.', 'Tener un abogado.'),
  R('Especialización', 'Preparación específica de jueces y equipos para trabajar con adolescentes acusados.', 'Un juzgado juvenil.')]}

L3['4'] = {'temas': [
 T('Por qué buscar otra respuesta',
   causas('Reparar', [('El castigo solo no siempre devuelve lo perdido', 'práctica'), ('Las víctimas quieren ser escuchadas', 'personal'), ('Quien dañó puede comprender lo que causó', 'educativa'), ('Las personas seguirán viviendo cerca', 'social')], ['Acuerdos concretos', 'Menos repetición', 'Confianza recuperada']),
   unir('Uní cada necesidad con la acción que la atiende.', [('La víctima quiere saber por qué ocurrió', 'escuchar una explicación'), ('Se perdió un objeto de valor', 'reponerlo o pagarlo'), ('El grupo teme que vuelva a pasar', 'acordar un compromiso y seguirlo')]),
   ('Reparación', 'Acción con la que se compensa o se remedia, en lo posible, el daño que se causó a otros.'),
   'La justicia penal suele preguntar qué norma se rompió y qué castigo corresponde. La mirada restaurativa agrega otras preguntas: quién sufrió, qué necesita y quién debe hacerse cargo. Reparar puede ser devolver algo, pagar un arreglo, hacer una tarea, pedir disculpas o cambiar una conducta. No borra lo ocurrido, pero permite que la respuesta tenga sentido para las personas afectadas.',
   ['Se mira a las personas dañadas.', 'Reparar tiene muchas formas.', 'El daño no se borra.']),
 T('Un acuerdo en la escuela',
   reco('Una bicicleta rota en el patio', 'El conflicto', ('Daño', '🚲', 'un estudiante rompe la rueda jugando sin permiso', 'una pérdida'), ('Invitación', '✉️', 'un adulto preparado consulta si ambos quieren hablar', 'voluntario'), ('Diálogo', '🗣️', 'cuentan lo que pasó y cómo les afectó', 'escuchados'), ('Acuerdo', '🤝', 'pactan arreglar la rueda en dos semanas y revisarlo', 'reparado')),
   clas('Ubicá cada propuesta.', ['Repara', 'No repara'], [['Pagar el arreglo con ahorros y ayuda familiar', 0], ['Humillar al responsable delante del curso', 1], ['Acompañar a la víctima mientras no tiene bicicleta', 0], ['Prohibirle hablar de lo que sintió', 1]]),
   ('Mediación', 'Forma de resolver un conflicto en la que una tercera persona facilita el diálogo sin imponer la solución.'),
   'En escuelas, barrios y tribunales se usan espacios de diálogo guiados por una persona preparada. Su tarea no es decidir quién gana, sino cuidar que cada uno hable con respeto y que el acuerdo sea posible de cumplir. Nadie debe participar por obligación ni bajo amenaza. Cuando hay violencia grave o una gran desigualdad entre las partes, hace falta evaluar con especial cuidado.',
   ['Quien facilita no impone.', 'El acuerdo debe ser realizable.', 'Algunos casos exigen más cuidado.']),
 T('Comparar dos respuestas',
   periodos('Solo castigo', 'Respuesta restaurativa', [('🎯', 'Pregunta central', 'qué pena corresponde', 'qué daño hay que reparar', 'c'), ('🗣️', 'Lugar de la víctima', 'limitado', 'protagonista si quiere', 'c'), ('📌', 'El hecho ocurrido', 'se reconoce', 'se reconoce', 'p'), ('🛡️', 'Derechos del acusado', 'se respetan', 'se respetan', 'p')]),
   periodos_x('Antes del encuentro', 'Después de un buen acuerdo', [('❓', 'Dudas de la víctima', 'muchas', 'menos', 'c'), ('🛠️', 'Plan para reparar', 'no existe', 'definido', 'c'), ('🕰️', 'Lo que pasó', 'no cambia', 'no cambia', 'p'), ('⚖️', 'Derecho a decir que no', 'existe', 'existe', 'p')]),
   ('Responsabilidad', 'Capacidad de reconocer los propios actos, responder por sus consecuencias y hacer algo para remediarlas.'),
   'El enfoque restaurativo puede funcionar en lugar de una sanción en casos leves, o junto con ella en otros, según lo que permita cada ley. Las Naciones Unidas aprobaron principios básicos sobre estos programas en 2002, que destacan el consentimiento libre y el derecho a retirarse. Sus resultados dependen de la preparación de los equipos, del seguimiento de los acuerdos y del tipo de conflicto.',
   ['Puede complementar otras medidas.', 'El consentimiento es indispensable.', 'El seguimiento es parte del proceso.'])],
 'recuerda': [
  R('Justicia restaurativa', 'Enfoque que busca reparar el daño con la participación de las personas afectadas.', 'Un círculo de diálogo.'),
  R('Mediación', 'Diálogo guiado por un tercero que ayuda a las partes a llegar a un acuerdo.', 'Entre dos vecinos.'),
  R('Víctima', 'Persona que sufrió un daño como consecuencia de la conducta de otra persona.', 'El dueño del objeto.'),
  R('Seguimiento', 'Control posterior para comprobar que lo acordado se esté cumpliendo en los hechos.', 'Revisar a las dos semanas.')]}

ACT3 = {
'1': [
 CLA('[[esquema]] Clasificá cada conflicto.', ['Fuero penal', 'Fuero laboral'], [('amenaza con un arma', 0), ('despido sin indemnización', 1), ('hurto de una mochila', 0), ('horas extra sin pagar', 1)], 'Cada fuero trata temas distintos.'),
 MC('[[comparar]] ¿Qué frase describe mejor una sentencia?', ['A: | «Un consejo que | se puede ignorar.»', 'B: | «Una decisión con | razones y obligatoria.»', 'C: | «Una opinión de | los vecinos.»'], 'B: | «Una decisión con | razones y obligatoria.»', 'El juez debe fundarla.', 'analizar'),
 FB('El pedido para que un tribunal superior revise una sentencia se llama ___.', ['apelación', 'apelacion', 'la apelación'], 'Pide otra mirada.'),
 KWIA('Alguien dice que la justicia está disponible para todos porque los tribunales existen. Respondele.', 'Que existan no alcanza: hay barreras como el costo, la distancia, el lenguaje y la demora que impiden reclamar a muchas personas.', 'Se valora que nombre barreras concretas.')],
'2': [
 ORD('[[etapas]] Ordená qué pasa cuando un juez tiene un interés en el caso.', ['Se detecta el vínculo', 'Se pide que se aparte', 'Se evalúa el pedido', 'Sigue otro juez'], 'Protege la imparcialidad.'),
 UNI('[[causas]] Uní cada garantía con lo que evita.', [('Cargo estable', 'Que lo echen por un fallo'), ('Sueldo protegido', 'Castigos económicos'), ('Concurso previo', 'Designaciones por favores')], 'Cada una cuida un flanco.'),
 MC('Un ministro llama a un juez para indicarle cómo resolver. ¿Qué principio se afecta?', ['La independencia judicial', 'El sufragio universal', 'La libertad de reunión'], 'La independencia judicial', 'Otro poder intenta influir.'),
 TF('Un juez independiente no puede ser criticado ni sancionado por ningún motivo.', 'Falso', 'Responde por las faltas graves.')],
'3': [
 TAP('[[error]] Tocá la anotación equivocada sobre los derechos del acusado.', ['Tiene derecho a una defensa.', 'Se lo considera culpable desde la acusación.', 'Se protege la identidad de los adolescentes.'], 1, 'Es inocente hasta la sentencia.'),
 CLA('[[esquema]] Ubicá cada medida según su intensidad.', ['Sin privación de libertad', 'Con privación de libertad'], [('tareas comunitarias', 0), ('alojamiento en un centro cerrado', 1), ('reparar el daño causado', 0), ('detención en un establecimiento especial', 1)], 'La segunda es el último recurso.'),
 MC('Una red social publica nombre y foto de un adolescente acusado. ¿Qué se vulnera?', ['La reserva de su identidad', 'El derecho al voto', 'El veto'], 'La reserva de su identidad', 'El daño puede durar años.'),
 FB('El principio por el que nadie es culpable hasta que haya sentencia es la presunción de ___.', ['inocencia', 'la inocencia'], 'Protege a toda persona acusada.')],
'4': [
 MC('[[comparar]] ¿Qué propuesta es restaurativa?', ['A: | «Expulsarlo sin | escuchar a nadie.»', 'B: | «Dialogar y acordar | cómo reparar.»', 'C: | «Ocultar lo que | pasó.»'], 'B: | «Dialogar y acordar | cómo reparar.»', 'Pone el foco en el daño.', 'analizar'),
 UNI('[[causas]] Uní cada daño con una reparación posible.', [('Pared escrita con insultos', 'Limpiar y pintar'), ('Libro roto de la biblioteca', 'Reponer el ejemplar'), ('Rumor falso sobre un compañero', 'Desmentirlo ante quienes lo oyeron')], 'La reparación responde al daño.'),
 ORD('[[etapas]] Ordená un proceso restaurativo.', ['Consultar si quieren participar', 'Preparar el encuentro', 'Dialogar y acordar', 'Revisar el cumplimiento'], 'El consentimiento va primero.'),
 KWIA('Imaginá que alguien rompe un banco de la plaza. Proponé una respuesta que repare el daño.', 'Puede colaborar en arreglar el banco, escuchar a los vecinos que lo usan y comprometerse a cuidarlo, con un adulto que acompañe y revise.', 'Se valora una acción relacionada con el daño y con las personas afectadas.')],
'5': [
 escape(MC('Relámpago. ¿Cómo se llama la decisión final de un juez?', ['Sentencia', 'Demanda', 'Prueba'], 'Sentencia', 'Resuelve el conflicto.')),
 MEM('Relámpago. Uní cada palabra con su pista.', [('Apelar', 'revisar'), ('Recusar', 'apartar'), ('Mediar', 'dialogar'), ('Reparar', 'compensar')], 'Vocabulario judicial.'),
 sopa(['JUEZ', 'JUICIO', 'PRUEBA', 'CORTE', 'DIALOGO', 'PARTES'], 'Encontrá seis palabras de la misión.', 'Justicia.'),
 TF('Relámpago. En un proceso restaurativo la víctima está obligada a participar.', 'Falso', 'La participación es voluntaria.', 'error')]}

EX3 = [
 [1, MC('Una persona quiere reclamar sueldos impagos. ¿A qué fuero recurre?', ['Laboral', 'Penal', 'De familia'], 'Laboral', 'Es un conflicto de trabajo.')],
 [1, FB('La presentación escrita con la que se inicia un reclamo ante un juez es la ___.', ['demanda', 'la demanda'], 'Explica qué se pide.')],
 [1, CLA('Separá barreras de apoyos para acceder a la justicia.', ['Barrera', 'Apoyo'], [('costos muy altos', 0), ('consultorio jurídico gratuito', 1), ('lenguaje difícil de entender', 0), ('intérprete de lengua de señas', 1)], 'Los apoyos derriban barreras.')],
 [2, SA('Un juez es primo de una de las partes del juicio. ¿Qué condición de su función está en duda?', ['imparcialidad', 'la imparcialidad'], 'Podría favorecer a un familiar.')],
 [2, ORD('Ordená una designación de juez con varios controles.', ['Postulación', 'Evaluación de antecedentes', 'Propuesta', 'Aprobación'], 'Intervienen varias instituciones.')],
 [2, TF('La inamovilidad protege a un juez de ser echado por un fallo que no gustó.', 'Verdadero', 'Solo se lo remueve por causas previstas.')],
 [3, MC('En un sistema penal juvenil, ¿cuál debe ser el último recurso?', ['La privación de libertad', 'La reparación del daño', 'El acompañamiento educativo'], 'La privación de libertad', 'Es la medida más grave.')],
 [3, UNI('Uní cada principio con su significado.', [('especialización', 'equipos preparados para adolescentes'), ('reserva', 'no difundir la identidad'), ('defensa', 'contar con abogado')], 'Son garantías del proceso.')],
 [3, CLA('Separá información responsable de la que condena antes de tiempo.', ['Responsable', 'Condena anticipada'], [('investigan un hecho', 0), ('el chico es un delincuente sin remedio', 1), ('la causa sigue abierta', 0), ('ya sabemos que fue él', 1)], 'Acusar no es condenar.')],
 [4, MC('Dos compañeros acuerdan cómo reponer algo roto con ayuda de un adulto que no impone nada. ¿Qué es?', ['Una mediación', 'Una apelación', 'Un veto'], 'Una mediación', 'Un tercero facilita el diálogo.')],
 [4, FB('Compensar o remediar el daño causado se llama ___.', ['reparación', 'reparacion', 'reparar'], 'Es el centro del enfoque.')],
 [4, ORD('Ordená lo que ocurre después de un daño en un enfoque restaurativo.', ['Se reconoce lo sucedido', 'Se escucha a las personas afectadas', 'Se pacta la reparación', 'Se comprueba que se cumpla'], 'Cada paso prepara el siguiente.')]]

CAR3 = {
'1': car(['Una familia compra un lavarropas que no funciona y el comercio no responde. Explicá qué pasos seguiría y qué pruebas juntaría.', 'Preguntá a una persona adulta por un conflicto que haya necesitado a un tercero para resolverse y anotá cómo terminó.', 'Compará resolver un problema hablando con hacerlo en un juicio: decí una ventaja y una dificultad de cada camino.', 'En una zona rural el juzgado queda a cientos de kilómetros. Explicá cómo afecta eso a sus habitantes y proponé una solución.'],
   ['Primero reclamar por escrito y, si no hay respuesta, acudir a la autoridad; juntar factura, mensajes, fotos y garantía.', 'La respuesta debe contar el conflicto, quién intervino como tercero y cuál fue la solución alcanzada.', 'Hablar es rápido y barato pero exige acuerdo; el juicio obliga a cumplir, aunque demora y puede costar.', 'Muchos no reclaman por el viaje y el costo; ayudarían audiencias a distancia u oficinas judiciales itinerantes.']),
'2': car(['Un gobierno cambia a los jueces cada vez que fallan en su contra. Explicá qué riesgo corre una persona común.', 'Escribí tres preguntas que harías para saber si el sistema para elegir jueces de un país es confiable.', 'Compará la independencia de un juez con la imparcialidad: escribí un ejemplo en el que falle cada una.', 'Un juez es socio de la empresa que está siendo juzgada. Explicá qué debería hacer y por qué importa para las partes.'],
   ['Si el gobierno decide el resultado, quien reclame contra el Estado casi no tendrá oportunidad de un juicio justo.', 'Por ejemplo: quién los elige, con qué criterios, cuánto duran en el cargo y quién puede removerlos.', 'Falla la independencia si lo presiona un funcionario; la imparcialidad, si beneficia a un pariente.', 'Debe apartarse del caso, porque tiene un interés propio y la otra parte no podría confiar en la sentencia.']),
'3': car(['Un adolescente de quince años participa en un robo. Explicá qué garantías debería tener durante el proceso y por qué.', 'Buscá una noticia sobre un delito y anotá si distingue entre una persona acusada y una condenada.', 'Compará los argumentos de quienes quieren bajar la edad de punibilidad con los de quienes no quieren hacerlo.', 'Un programa logra que menos adolescentes vuelvan a delinquir, pero es caro. Explicá si lo mantendrías y qué datos mirarías.'],
   ['Defensa, ser escuchado, presunción de inocencia, identidad reservada y jueces especializados, porque está creciendo.', 'La respuesta debe citar las palabras de la noticia y decir si presenta una sospecha o una condena firme.', 'Unos piden respuesta ante hechos graves; otros temen que el sistema penal empeore la situación del chico.', 'Se puede mantener si la reincidencia baja de verdad; miraría resultados, costos y qué pasa sin el programa.']),
'4': car(['Un grupo de chicos ensucia la sala de un club. Explicá cómo organizarías un encuentro para que reparen el daño.', 'Pensá en una disculpa que te haya parecido sincera y explicá qué acciones la acompañaron.', 'Compará una sanción que solo castiga con una que repara, usando como ejemplo un vidrio roto.', 'La persona dañada no quiere reunirse con quien la perjudicó. Explicá qué se debe respetar y qué otras opciones quedan.'],
   ['Consultaría a todos si quieren participar, con un adulto que facilite, y acordaríamos limpiar y reponer lo roto.', 'La respuesta debe nombrar la disculpa y al menos una acción concreta que mostrara responsabilidad.', 'Castigar puede ser una suspensión; reparar es pagar o colocar el vidrio y escuchar a los afectados.', 'Su decisión se respeta; se puede recibir su pedido por escrito, usar un representante o seguir otra vía.'])}

# ===================== MISIÓN 4 · REPRESENTACIÓN, CONTROL Y TRANSPARENCIA =====================
L4 = {}
L4['1'] = {'temas': [
 T('Cuando se sienten lejos',
   causas('Distancia', [('Las promesas de campaña no se cumplen', 'política'), ('No hay canales claros para preguntar', 'práctica'), ('El lenguaje técnico excluye', 'cultural'), ('Solo aparecen antes de votar', 'electoral')], ['Desconfianza', 'Poca participación', 'Reclamos sin destino']),
   eleg('Elegí la respuesta que corresponde.', [('Un diputado no informa nunca qué votó. ¿Qué se dificulta?', ['Evaluar su desempeño', 'Contar los habitantes', 'Cambiar el clima'], 'Sin datos no se puede juzgar.'), ('¿Qué acerca a representantes y representados?', ['Audiencias y vías abiertas de consulta', 'Decidir en secreto', 'Hablar solo en campaña'], 'El contacto debe ser constante.'), ('¿Qué puede hacer la ciudadanía entre elecciones?', ['Preguntar, proponer y reclamar', 'Nada hasta volver a votar', 'Solo mirar encuestas'], 'Participar no se detiene.')]),
   ('Legitimidad', 'Reconocimiento de que una autoridad ejerce el poder de manera válida según las reglas y la voluntad ciudadana.'),
   'Elegir representantes no garantiza que las personas se sientan representadas. La distancia crece cuando las decisiones se comunican mal, cuando las promesas se olvidan o cuando algunos grupos casi no tienen voz. Esa sensación puede llevar a no votar ni participar, y deja más espacio a quienes sí presionan. Mejorar la escucha y explicar las decisiones ayuda a recuperar confianza.',
   ['La confianza se construye.', 'El silencio aleja a la gente.', 'Participar equilibra presiones.']),
 T('¿A quién debe escuchar?',
   balanza('¿Conviene que un legislador vote siempre lo que decida su partido?', [('La gente sabe qué propuestas apoyó al votar', 'favor', 2), ('Permite sostener un programa común', 'favor', 1), ('Puede ignorar problemas de su región', 'contra', 2), ('Se reduce el debate dentro del recinto', 'contra', 1)]),
   balanza_x('¿Conviene que un representante consulte a la población antes de cada decisión?', [('Las decisiones reflejan mejor lo que se opina', 'favor', 2), ('Aumenta el interés por los asuntos públicos', 'favor', 1), ('Algunas cuestiones requieren respuesta rápida', 'contra', 2), ('Quienes más participan pueden no representar a todos', 'contra', 2)]),
   ('Mandato', 'Encargo que la ciudadanía entrega a una persona elegida para que actúe durante un período determinado.'),
   'Un representante recibe el voto de muchas personas que no piensan igual. Puede guiarse por el programa de su partido, por los intereses de la región que lo eligió o por su propio análisis, y a veces esas tres cosas chocan. En las democracias actuales no está obligado a obedecer cada pedido, pero sí debe actuar dentro de la constitución y explicar sus razones.',
   ['Hay lealtades que compiten.', 'El mandato dura un tiempo.', 'Las razones se hacen públicas.']),
 T('Un reclamo que llega',
   reco('Vecinos piden un semáforo', 'El pedido', ('Problema', '🚸', 'hay accidentes frente a una escuela', 'una alarma'), ('Reunión', '👥', 'las familias juntan datos y redactan una nota', 'organizado'), ('Concejo', '🏛️', 'un concejal presenta el tema y se debate', 'en la agenda'), ('Respuesta', '🚦', 'se aprueba la obra y se informa el plazo', 'con fecha')),
   orden('Ordená cómo un reclamo vecinal llega a tener respuesta.', ['Detectar el problema', 'Reunir datos y apoyos', 'Presentarlo a un representante', 'Seguir la decisión']),
   ('Petición', 'Pedido que una o varias personas presentan a una autoridad sobre un asunto que les preocupa.'),
   'Los representantes reciben muchos pedidos y los recursos son limitados. Un reclamo tiene más posibilidades cuando describe el problema con precisión, aporta datos, muestra a cuántas personas afecta y propone una solución posible. Además conviene registrar la fecha de presentación, preguntar quién lo estudia y volver a consultar. Participar no asegura obtener lo pedido, pero obliga a considerar y responder.',
   ['Los datos dan fuerza.', 'El seguimiento evita el olvido.', 'No todo pedido se aprueba.'])],
 'recuerda': [
  R('Representación', 'Relación por la que personas elegidas deciden en nombre de quienes las eligieron.', 'Una concejala.'),
  R('Mandato', 'Encargo por un tiempo determinado que se recibe a partir de una elección.', 'Cuatro años de cargo.'),
  R('Legitimidad', 'Aceptación de que una autoridad ejerce su poder de una manera válida.', 'Elecciones limpias.'),
  R('Petición', 'Pedido formal dirigido a una autoridad para que atienda un asunto concreto.', 'Una nota firmada.')]}

L4['2'] = {'temas': [
 NP(T('Quién mira las cuentas',
   NE(tabla('Tres controles en Argentina', ['Control', 'Qué revisa', 'Quién lo ejerce'], [['Parlamentario', 'actos del Ejecutivo', 'Congreso'], ['De auditoría', 'uso del dinero', 'Auditoría General'], ['Judicial', 'legalidad', 'jueces']], 'Ningún control reemplaza a los otros: cada uno mira algo diferente.'),
      items=[{'nombre': 'Tres controles', 'cols': ['Control', 'Qué revisa', 'Quién lo ejerce'], 'filas': [['Parlamentario', 'actos del gobierno', 'parlamento'], ['De auditoría', 'uso del dinero', 'órgano auditor'], ['Judicial', 'legalidad', 'jueces']], 'cierre': 'Ningún control reemplaza a los otros: cada uno mira algo diferente.'}]),
   unir('Uní cada duda con quién puede revisarla.', [('Si un gasto coincide con las facturas', 'un órgano de auditoría'), ('Por qué el gobierno tomó una medida', 'el poder legislativo con un pedido de informes'), ('Si un decreto viola un derecho', 'un juez')]),
   ('Auditoría', 'Examen ordenado de cuentas y procedimientos para comprobar si los recursos se usaron como correspondía.'),
   'En Argentina el control de las cuentas públicas se reparte entre varias instituciones. La Auditoría General de la Nación asiste al Congreso y analiza cómo gasta la administración. El Defensor del Pueblo atiende quejas sobre derechos afectados, y los legisladores pueden interpelar al jefe de gabinete y pedir informes. Para que sirvan, esos organismos necesitan independencia, presupuesto y acceso a los documentos.',
   ['Varios órganos controlan.', 'Cada uno tiene su función.', 'Sin independencia el control se debilita.']),
   'En muchos países el control de las cuentas públicas se reparte entre varias instituciones. Un órgano de auditoría analiza cómo gasta la administración, las defensorías atienden quejas sobre derechos afectados y los legisladores pueden pedir informes o citar a los ministros. Los nombres y las atribuciones cambian según la constitución. Para que sirvan, esos organismos necesitan independencia, presupuesto y acceso a los documentos.'),
 T('Informes que se entienden',
   periodos('Informe confuso', 'Informe claro', [('📊', 'Cifras explicadas', 'no', 'sí', 'c'), ('🔎', 'Posibilidad de comparar con lo previsto', 'casi nula', 'fácil', 'c'), ('💰', 'Dinero gastado', 'el mismo', 'el mismo', 'p'), ('📅', 'Período informado', 'un año', 'un año', 'p')]),
   periodos_x('Antes de un pedido de informes', 'Después de recibirlo', [('❓', 'Dudas sin responder', 'muchas', 'menos', 'c'), ('📄', 'Documentos disponibles', 'pocos', 'más', 'c'), ('👤', 'Responsable de la gestión', 'el mismo', 'el mismo', 'p'), ('⚖️', 'Obligación de explicar', 'existe', 'existe', 'p')]),
   ('Presupuesto', 'Plan que estima cuánto dinero ingresará y en qué se gastará durante un período determinado.'),
   'Rendir cuentas es comparar lo que se prometió con lo que se hizo. El presupuesto dice cuánto se pensaba gastar y en qué; el informe de ejecución muestra cuánto se gastó de verdad. Si una escuela tenía fondos para arreglar el techo y la obra no se hizo, hace falta saber por qué, dónde quedó el dinero y qué se hará. Un buen informe permite hacer esas preguntas.',
   ['Se compara lo previsto y lo hecho.', 'Las diferencias se explican.', 'La claridad permite preguntar.']),
 T('Respuestas que rinden cuentas',
   marcar('Dos respuestas de un funcionario', ('Primera respuesta', '{{Se hizo todo lo posible|sin datos}}; {{no voy a dar detalles|negativa sin motivo}}.', 'No permite comprobar nada de lo que afirma.'), ('Segunda respuesta', '{{Se arreglaron 12 de 20 plazas|dato}} y {{las demás esperan una licitación|explicación}}.', 'Da cifras y razones que se pueden verificar.')),
   mx('Tocá las frases que rinden cuentas de verdad.', '[[Gastamos el 80 por ciento de lo previsto y explico el resto|1]] [[Confíen en mí|0]] [[Publicamos las facturas para que las revisen|1]] [[Eso no le importa a nadie|0]] [[Nos equivocamos en el cálculo y lo corregimos así|1]]'),
   ('Responsabilidad política', 'Deber de quienes gobiernan de responder por sus decisiones ante la ciudadanía y sus representantes.'),
   'Las respuestas vagas protegen poco a la comunidad. Para evaluar una gestión hacen falta hechos que puedan comprobarse, motivos de las demoras y compromisos con fecha. Reconocer un error no elimina la responsabilidad, pero permite corregirlo. Cuando las faltas son graves pueden intervenir la justicia o el parlamento, y en la siguiente elección la ciudadanía también juzga lo que se hizo.',
   ['Los hechos se pueden verificar.', 'Las demoras necesitan explicación.', 'Las faltas graves tienen consecuencias.'])],
 'recuerda': [
  R('Rendición de cuentas', 'Deber de informar, explicar y responder por lo que se hizo con un cargo.', 'Presentar un balance.'),
  R('Auditoría', 'Revisión ordenada de cuentas para comprobar que el dinero se usó correctamente.', 'Cotejar facturas.'),
  R('Presupuesto', 'Previsión de los ingresos y los gastos que habrá durante un período.', 'El de una ciudad.'),
  R('Pedido de informes', 'Solicitud con la que el parlamento exige explicaciones y datos al gobierno.', 'Sobre una obra.')]}

L4['3'] = {'temas': [
 T('Comprar con reglas',
   reco('Comprar computadoras para escuelas', 'La compra', ('Necesidad', '🏫', 'se define cuántos equipos faltan y para qué', 'justificada'), ('Llamado', '📢', 'se publican las condiciones para que compitan empresas', 'abierta'), ('Ofertas', '📨', 'se comparan precio y calidad con criterios previos', 'evaluada'), ('Entrega', '💻', 'se controla que llegue lo que se pagó', 'verificada')),
   clas('Ubicá cada práctica.', ['Protege la compra', 'La pone en riesgo'], [['Publicar las condiciones para todos', 0], ['Escribir requisitos que solo cumple un amigo', 1], ['Controlar la entrega contra la factura', 0], ['Dividir el gasto para evitar la competencia', 1]]),
   ('Licitación', 'Procedimiento público en el que varias empresas presentan ofertas y se elige según reglas conocidas.'),
   'Las compras del Estado mueven mucho dinero, por eso se establecen procedimientos. Cuando las condiciones se publican y varias empresas compiten, es más probable conseguir buen precio y calidad, y más difícil favorecer a alguien. En emergencias pueden usarse vías más rápidas, pero también deben quedar registradas y justificadas. Después de adjudicar hay que controlar que se entregue exactamente lo contratado.',
   ['La competencia protege recursos.', 'Las excepciones se justifican.', 'La entrega también se controla.']),
 T('Lo que se pierde',
   causas('Corrupción', [('Se pagan obras más caras de lo que valen', 'económica'), ('Se eligen proveedores por amistad', 'política'), ('La gente deja de creer en las instituciones', 'social'), ('Se entregan productos de mala calidad', 'práctica')], ['Menos recursos', 'Peores servicios', 'Desigualdad']),
   unir('Uní cada situación con la forma de corrupción.', [('Pagar a un inspector para que no multe', 'soborno'), ('Nombrar a la hija sin concurso', 'nepotismo'), ('Usar fondos de un hospital para otra cosa propia', 'desvío de fondos')]),
   ('Conflicto de interés', 'Situación en la que el interés personal de un funcionario puede influir en una decisión pública que debe tomar.'),
   'La corrupción no es solo una falta individual: sus consecuencias las paga la comunidad en hospitales, escuelas y caminos. Para prevenirla se usan declaraciones de bienes, reglas sobre regalos, concursos para los cargos y protección para quienes denuncian. También hay acuerdos internacionales, como la Convención de las Naciones Unidas contra la Corrupción de 2003, que comprometen a los Estados a prevenir y sancionar.',
   ['El daño lo sufre la comunidad.', 'Prevenir es tan importante como sancionar.', 'Denunciar necesita protección.']),
 T('Transparencia y privacidad',
   balanza('¿Conviene publicar los bienes declarados por los funcionarios?', [('Permite detectar enriquecimientos sin explicación', 'favor', 2), ('Aumenta la confianza en la gestión', 'favor', 1), ('Puede exponer datos de la familia', 'contra', 1), ('Alguien podría usar la información para amenazar', 'contra', 2)]),
   balanza_x('¿Conviene que las reuniones de funcionarios con empresas queden registradas?', [('Se sabe quién intenta influir', 'favor', 2), ('Facilita investigar favores', 'favor', 1), ('Aumenta el trabajo administrativo', 'contra', 1), ('Algunos encuentros podrían hacerse por fuera', 'contra', 1)]),
   ('Declaración de bienes', 'Informe en el que un funcionario detalla su patrimonio para que puedan compararse sus cambios.'),
   'La transparencia busca que se conozca lo necesario para controlar a quien ejerce un cargo. No significa publicar todo sin cuidado. Los datos sensibles, como el domicilio o la información de los hijos, suelen protegerse, mientras que el patrimonio y los ingresos del funcionario pueden interesar al público. El desafío es encontrar reglas que permitan controlar sin exponer innecesariamente a otras personas.',
   ['Controlar exige información.', 'La familia conserva derechos.', 'Se publica con criterio.'])],
 'recuerda': [
  R('Licitación', 'Concurso público de ofertas para contratar obras, bienes o servicios del Estado.', 'La compra de equipos.'),
  R('Soborno', 'Pago o regalo que se ofrece o se exige para obtener un favor indebido.', 'Evitar una multa.'),
  R('Conflicto de interés', 'Choque entre el beneficio personal de alguien y su deber público.', 'Contratar a un socio.'),
  R('Denuncia', 'Aviso a una autoridad sobre un hecho que podría ser una falta o delito.', 'Informar un pago irregular.')]}

L4['4'] = {'temas': [
 NP(T('Un derecho que se fue extendiendo',
   NE(linea(('Suecia aprueba una ley que abre documentos oficiales', 1766, '📜'), ('Estados Unidos sanciona su ley de libertad de información', 1966, '🗽'), ('Europa abre a firma un convenio de acceso a documentos', 2009, '🤝'), ('Argentina sanciona la ley 27.275 de acceso a la información', 2016, '🔎')),
      **LN(('Suecia aprueba una ley que abre documentos oficiales', 1766, '📜'), ('Estados Unidos sanciona su ley de libertad de información', 1966, '🗽'), ('Europa abre a firma un convenio de acceso a documentos', 2009, '🤝'), ('Brasil sanciona su ley de acceso a la información', 2011, '🔎'))),
   mx('Tocá las situaciones en las que se ejerce el acceso a la información.', '[[Pedir el listado de obras de una ciudad|1]] [[Revisar el celular de un funcionario a escondidas|0]] [[Consultar cuánto se gastó en comedores escolares|1]] [[Exigir la historia clínica de un vecino|0]] [[Solicitar el resultado de un estudio oficial del río|1]]'),
   ('Información pública', 'Datos y documentos que el Estado produce, obtiene o conserva y que las personas pueden solicitar.'),
   'La idea de que los papeles del Estado pertenecen también a la ciudadanía tardó mucho en difundirse. Suecia fue pionera en el siglo XVIII y gran parte de los países aprobó leyes recién en las últimas décadas. En Argentina la ley 27.275 rige para los tres poderes y fija que la regla es publicar, mientras que las excepciones deben estar previstas y explicarse.',
   ['Es un derecho relativamente reciente.', 'Publicar es la regla.', 'Las excepciones deben justificarse.']),
   'La idea de que los papeles del Estado pertenecen también a la ciudadanía tardó mucho en difundirse. Suecia fue pionera en el siglo XVIII y gran parte de los países aprobó leyes recién en las últimas décadas. Muchas establecen que la regla es publicar, y que las excepciones, como ciertos datos personales o de seguridad, deben estar previstas y explicarse en cada caso.'),
 T('Un pedido bien hecho',
   reco('Saber cuánto se gastó en plazas', 'La consulta', ('Pregunta', '💭', 'un grupo define qué gasto y qué año quiere conocer', 'precisa'), ('Envío', '📨', 'presenta el pedido y guarda la constancia', 'registrada'), ('Respuesta', '📬', 'llegan planillas con montos por barrio', 'recibida'), ('Análisis', '📊', 'compara los datos y comparte lo que encontró', 'aprovechada')),
   eleg('Elegí la respuesta que corresponde.', [('¿Qué pedido es más fácil de responder?', ['Gasto en veredas del año pasado, por barrio', 'Quiero saber todo de todo', 'Díganme algo interesante'], 'Precisa dato y período.'), ('La respuesta no llega en el plazo legal. ¿Qué conviene hacer?', ['Presentar el reclamo previsto', 'Inventar los datos', 'Borrar la constancia'], 'La ley suele prever una vía.'), ('Antes de compartir una cifra, ¿qué hay que hacer?', ['Comprobar qué mide y de qué año es', 'Cambiarla para que impacte', 'Quitar la fuente'], 'Una cifra sin contexto confunde.')]),
   ('Plazo', 'Tiempo que fija una norma para cumplir una obligación o para responder un pedido que se haya presentado.'),
   'Un pedido claro ahorra idas y vueltas. Conviene indicar qué información se busca, de qué período y en qué formato se prefiere recibirla. No hace falta ser periodista ni abogado, y en general no hay que explicar motivos. Si la respuesta es incompleta o negativa, se puede reclamar. Los datos obtenidos sirven para proponer mejoras, no solo para señalar problemas.',
   ['Precisar ayuda a responder.', 'Guardar constancia permite reclamar.', 'Los datos sirven para proponer.']),
 T('Participar además de preguntar',
   tabla('Herramientas de participación', ['Herramienta', 'Para qué sirve', 'Ejemplo'], [['Audiencia pública', 'opinar antes', 'una tarifa'], ['Presupuesto participativo', 'elegir proyectos', 'una plaza'], ['Consulta', 'reunir ideas', 'un plan']], 'La información permite participar con fundamentos y no solo con impresiones.'),
   clas('Ubicá cada caso en la herramienta adecuada.', ['Audiencia pública', 'Presupuesto participativo'], [['Opinar antes de que suba el boleto de colectivo', 0], ['Votar qué obra barrial financiar', 1], ['Exponer objeciones sobre una represa', 0], ['Proponer arreglar el patio de un centro vecinal', 1]]),
   ('Participación ciudadana', 'Intervención de las personas en los asuntos públicos para informarse, dar su opinión, proponer ideas y controlar lo decidido.'),
   'El control ciudadano no termina en recibir un documento. Con información se puede asistir a una audiencia, proponer un proyecto, sumarse a una organización o seguir la ejecución de una obra. Algunas ciudades permiten decidir una parte del presupuesto con los vecinos. Estas instancias funcionan mejor cuando se avisa con tiempo, se explica el tema en lenguaje claro y se informa qué se hizo con las opiniones.',
   ['Informarse es el primer paso.', 'Hay varias formas de intervenir.', 'Las opiniones merecen devolución.'])],
 'recuerda': [
  R('Acceso a la información', 'Derecho a pedir y recibir datos y documentos que conserva el Estado.', 'Pedir un gasto.'),
  R('Excepción', 'Caso previsto en la norma en el que una información puede no entregarse.', 'Datos de salud.'),
  R('Audiencia pública', 'Reunión abierta para que las personas opinen antes de una decisión.', 'Sobre una tarifa.'),
  R('Presupuesto participativo', 'Mecanismo por el que los vecinos eligen en qué usar parte del dinero.', 'Arreglar una plaza.')]}
# el colectivo es argentino: versión para otros países
L4['4']['temas'][2]['ejercicio']['neutro'] = {'p': {'consigna': 'Ubica cada caso en la herramienta adecuada.', 'cajas': ['Audiencia pública', 'Presupuesto participativo'], 'cuantos': 4, 'items': [['Opinar antes de que suba el pasaje del autobús', 0], ['Votar qué obra barrial financiar', 1], ['Exponer objeciones sobre una represa', 0], ['Proponer arreglar el patio de un centro vecinal', 1]]}}

ACT4 = {
'1': [
 CLA('[[esquema]] Clasificá cada conducta de un representante.', ['Fortalece el vínculo', 'Lo debilita'], [('abre días para escuchar consultas', 0), ('oculta cómo votó', 1), ('explica por qué cambió de postura', 0), ('ignora las notas que recibe', 1)], 'La escucha y la explicación acercan.'),
 MC('[[comparar]] ¿Qué frase describe mejor la representación?', ['A: | «Quien gana manda | sin explicar.»', 'B: | «Decide por otros | y responde ante ellos.»', 'C: | «Solo atiende a | quienes lo votaron.»'], 'B: | «Decide por otros | y responde ante ellos.»', 'Representar implica responder.', 'analizar'),
 FB('El encargo que recibe por un tiempo una persona elegida se llama ___.', ['mandato', 'el mandato'], 'Tiene un plazo.'),
 KWIA('Un amigo dice que después de votar ya no hay nada que hacer. Respondele.', 'Entre elecciones se puede preguntar, escribir a los representantes, ir a audiencias, organizarse y controlar lo que hacen.', 'Se valora que nombre formas concretas de participar.')],
'2': [
 ORD('[[etapas]] Ordená el control de un gasto público.', ['Se aprueba el presupuesto', 'Se gasta el dinero', 'Se revisa con una auditoría', 'Se publican las conclusiones'], 'Primero se prevé y después se controla.'),
 UNI('[[causas]] Uní cada falta de control con su consecuencia.', [('Nadie revisa las facturas', 'Pueden pagarse gastos falsos'), ('No se publica el presupuesto', 'No se sabe qué estaba previsto'), ('El auditor depende del auditado', 'Las conclusiones pierden credibilidad')], 'El control necesita condiciones.'),
 MC('El parlamento le exige al gobierno datos sobre una obra demorada. ¿Qué está usando?', ['Un pedido de informes', 'Un veto', 'Un juicio por jurados'], 'Un pedido de informes', 'Es control entre poderes.'),
 TF('Publicar cifras sin explicación alcanza para rendir cuentas.', 'Falso', 'Hay que explicar y responder preguntas.')],
'3': [
 TAP('[[error]] Tocá la anotación equivocada sobre las compras públicas.', ['Las condiciones deben conocerse de antemano.', 'Conviene redactarlas para que gane una empresa amiga.', 'La entrega se compara con lo contratado.'], 1, 'Eso elimina la competencia.'),
 CLA('[[esquema]] Separá prevención de corrupción.', ['Previene', 'Es corrupción'], [('concurso para cubrir un cargo', 0), ('cobrar para acelerar un trámite', 1), ('registro de los regalos recibidos', 0), ('usar el auto oficial para un negocio propio', 1)], 'Las reglas reducen los abusos.'),
 MC('Un funcionario debe decidir un contrato en el que compite la empresa de su hermano. ¿Qué hay?', ['Un conflicto de interés', 'Una iniciativa popular', 'Un voto censitario'], 'Un conflicto de interés', 'Debe declararlo y apartarse.'),
 FB('El pago que se ofrece para obtener un favor indebido se llama ___.', ['soborno', 'un soborno', 'coima'], 'Es un delito.')],
'4': [
 MC('[[comparar]] ¿Qué pedido de información está mejor redactado?', ['A: | «Manden datos | de la ciudad.»', 'B: | «Obras de plazas del | año pasado con su costo.»', 'C: | «Quiero saber si | todo está bien.»'], 'B: | «Obras de plazas del | año pasado con su costo.»', 'Indica qué y de cuándo.', 'analizar'),
 UNI('[[causas]] Uní cada acción ciudadana con su efecto.', [('Pedir datos de un gasto', 'Permite comprobarlo'), ('Asistir a una audiencia', 'Suma una opinión antes de decidir'), ('Seguir una obra semana a semana', 'Detecta demoras a tiempo')], 'Cada herramienta aporta algo.'),
 ORD('[[etapas]] Ordená un control ciudadano sobre una obra.', ['Pedir el contrato', 'Leer plazos y costos', 'Comparar con lo que se ve', 'Informar las diferencias'], 'Primero los datos, después la conclusión.'),
 KWIA('Elegí un dato público de tu ciudad que querrías conocer y explicá para qué serviría.', 'Por ejemplo, cuánto se gasta en el transporte escolar: serviría para comparar recorridos y proponer mejoras para quienes viven lejos.', 'Se valora que nombre un dato concreto y un uso posible.')],
'5': [
 escape(MC('Relámpago. ¿Cómo se llama el examen ordenado de las cuentas?', ['Auditoría', 'Audiencia', 'Petición'], 'Auditoría', 'Comprueba el uso del dinero.')),
 MEM('Relámpago. Uní cada palabra con su pista.', [('Mandato', 'encargo'), ('Licitación', 'ofertas'), ('Plazo', 'tiempo'), ('Consulta', 'ideas')], 'Vocabulario de control.'),
 sopa(['CARGO', 'GASTO', 'DATO', 'CONTROL', 'PLAZO', 'VECINO'], 'Encontrá seis palabras de la misión.', 'Transparencia.'),
 TF('Relámpago. Solo los periodistas pueden pedir información al Estado.', 'Falso', 'Cualquier persona puede.', 'error')]}

EX4 = [
 [1, MC('Una legisladora explica en una reunión abierta por qué votó distinto a lo prometido. ¿Qué hace?', ['Responde ante quienes representa', 'Aplica un veto', 'Dicta una sentencia'], 'Responde ante quienes representa', 'Explicar es parte del vínculo.')],
 [1, FB('El pedido que una o varias personas presentan a una autoridad se llama ___.', ['petición', 'peticion', 'una petición'], 'Sirve para hacerse oír.')],
 [1, ORD('Ordená el vínculo de representación.', ['La ciudadanía elige', 'La persona elegida decide', 'Explica lo que hizo', 'La ciudadanía evalúa'], 'Es un ciclo.')],
 [2, SA('Un grupo examina facturas y procedimientos para ver si el dinero se usó bien. ¿Qué está realizando?', ['auditoría', 'auditoria', 'una auditoría', 'una auditoria'], 'Es una revisión ordenada.')],
 [2, UNI('Uní cada control con lo que mira.', [('parlamentario', 'las decisiones del gobierno'), ('de auditoría', 'el uso de los fondos'), ('judicial', 'el respeto de la ley')], 'Se complementan.')],
 [2, TF('Comparar el presupuesto con lo gastado ayuda a detectar obras sin hacer.', 'Verdadero', 'Muestra diferencias.')],
 [3, MC('¿Qué medida reduce el riesgo de nepotismo?', ['Cubrir cargos por concurso', 'Elegir solo familiares', 'No publicar los nombramientos'], 'Cubrir cargos por concurso', 'Compara méritos.')],
 [3, CLA('Separá información del funcionario de datos que suelen protegerse.', ['Interesa para controlar', 'Suele protegerse'], [('su sueldo por el cargo', 0), ('el domicilio de sus hijos', 1), ('los contratos que firmó', 0), ('la salud de un familiar', 1)], 'Hay que equilibrar.')],
 [3, FB('El concurso público de ofertas para contratar una obra es la ___.', ['licitación', 'licitacion'], 'Permite comparar.')],
 [4, MC('Un organismo niega un dato sin dar motivo. ¿Qué corresponde?', ['Reclamar y exigir una justificación', 'Aceptar la negativa sin preguntar', 'Inventar la cifra que falta'], 'Reclamar y exigir una justificación', 'Las excepciones se fundan.')],
 [4, CLA('Ubicá cada acción.', ['Informarse', 'Participar en la decisión'], [('leer el presupuesto publicado', 0), ('exponer en una audiencia', 1), ('pedir un contrato', 0), ('votar un proyecto barrial', 1)], 'Una prepara a la otra.')],
 [4, UNI('Uní cada concepto con su ejemplo.', [('excepción', 'no entregar datos de salud de una persona'), ('plazo', 'responder antes de un límite fijado'), ('consulta', 'reunir ideas para un plan')], 'Son parte del acceso y la participación.')]]

CAR4 = {
'1': car(['Un concejal prometió arreglar una cancha y después apoyó otra obra. Explicá qué le preguntarías y qué respuesta aceptarías.', 'Escribí una nota breve a un representante con un problema concreto, un dato y una propuesta.', 'Compará votar lo que dice el partido con votar lo que pide la región: nombrá un beneficio de cada opción.', 'En una ciudad casi nadie asiste a las reuniones con representantes. Explicá por qué puede pasar y proponé dos cambios.'],
   ['Preguntaría por qué cambió la prioridad y qué pasará con la cancha; aceptaría datos, razones y un plazo posible.', 'La nota debe describir el problema, incluir un dato verificable y pedir una solución posible con respeto.', 'Seguir al partido sostiene un programa común; seguir a la región atiende necesidades propias del lugar.', 'Horarios incómodos, poca difusión o desconfianza; convendría avisar antes, cambiar horarios e informar resultados.']),
'2': car(['Un club informa que gastó mucho dinero pero no muestra comprobantes. Explicá qué pedirías y por qué.', 'Armá un presupuesto pequeño para un festejo de tu curso y anotá cómo mostrarías lo gastado.', 'Compará un control que hace un organismo del Estado con uno que hace la ciudadanía: decí en qué se ayudan.', 'Una obra tenía presupuesto para un año y lleva tres sin terminar. Explicá qué preguntas habría que responder y quién puede exigirlo.'],
   ['Pediría facturas y un detalle de gastos, para comprobar que el dinero se usó en lo que se dijo.', 'Debe mostrar ingresos previstos, gastos posibles y una forma de registrar y compartir los comprobantes.', 'El organismo tiene acceso a documentos; la ciudadanía observa en el terreno y avisa lo que falta.', 'Cuánto se gastó, por qué se demora y cuándo termina; pueden exigirlo el parlamento, la auditoría y los vecinos.']),
'3': car(['Un inspector acepta un regalo caro de un comercio que debe controlar. Explicá qué problema hay y qué regla propondrías.', 'Pensá una situación escolar en la que un interés personal pueda influir en una decisión y describila.', 'Compará una compra con varias ofertas y una hecha directamente a un amigo, teniendo en cuenta precio y calidad.', 'Una persona descubre pagos irregulares en su trabajo pero teme perder el empleo. Explicá cómo se la podría proteger y por qué.'],
   ['El regalo puede condicionar el control; convendría prohibirlo o registrarlo y apartar a quien lo reciba.', 'Por ejemplo, quien integra un jurado y debe puntuar a un pariente; lo justo es avisarlo y apartarse.', 'Con varias ofertas se comparan precios y calidad; la compra directa puede salir más cara y favorecer.', 'Con reserva de identidad y reglas contra represalias, porque sin protección muchos callan y el abuso sigue.']),
'4': car(['Un barrio quiere saber por qué se cerró un centro de salud. Explicá qué datos pedirían y cómo redactarían el pedido.', 'Buscá en un sitio oficial un dato de tu ciudad y anotá qué mide, de qué año es y quién lo publica.', 'Compará una audiencia pública con una consulta por internet: nombrá una ventaja y una dificultad de cada una.', 'Un gobierno publica miles de archivos sin ordenar. Explicá si eso garantiza transparencia y qué mejorarías.'],
   ['Pedirían el motivo, los informes y la cantidad de pacientes de un período, con un pedido breve y concreto.', 'La respuesta debe nombrar el dato, el año y el organismo, y aclarar qué representa la cifra.', 'La audiencia permite debatir cara a cara pero exige asistir; internet llega a más, aunque excluye a algunos.', 'No alcanza: habría que ordenarlos, explicarlos en lenguaje claro y permitir buscar y comparar.'])}

_t = L3['2']['temas'][2]['explicacion'][0]; _t['neutro'] = {'titulo': 'Consejo de la magistratura', 'texto': 'Órgano que en muchos países evalúa candidatos a jueces y administra parte del funcionamiento del poder judicial.'}
guardar('contenido/ciudadania-2/mision-3/mision-3.json', L3, ajustes=ajustes(ACT3, EX3, CAR3, 'Nivel jefe: la justicia'))
guardar('contenido/ciudadania-2/mision-4/mision-4.json', L4, ajustes=ajustes(ACT4, EX4, CAR4, 'Nivel jefe: control ciudadano'))
