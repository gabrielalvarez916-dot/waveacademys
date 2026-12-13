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
def NE(o, **p): o['neutro'] = {'p': p}; return o
def LN(*h): return {'siglos': False, 'items': [{'t': t, 'a': a, 'e': e} for t, a, e in h]}
# ===================== MISIÓN 5 · ORGANIZACIÓN TERRITORIAL =====================
L5 = {}
L5['1'] = {'temas': [
 T('Por qué algunos países reparten el poder',
   causas('Federalismo', [('El territorio es muy extenso', 'geográfica'), ('Las regiones tienen historias distintas', 'histórica'), ('Conviven varias lenguas o culturas', 'cultural'), ('Unidades que ya existían deciden unirse', 'política')], ['Gobiernos propios', 'Normas diversas', 'Acuerdos comunes']),
   eleg('Elegí la respuesta que corresponde.', [('Varias regiones con gobiernos propios pactan formar un país y conservan poderes. ¿Qué forman?', ['Un Estado federal', 'Un Estado unitario', 'Una empresa privada'], 'Conservan poderes propios.'), ('Un país tiene un solo parlamento que legisla para todo el territorio. ¿Cómo se organiza?', ['De forma unitaria', 'De forma federal', 'Sin gobierno'], 'El poder nace de un centro.'), ('¿Qué comparten las partes de un país federal?', ['Una constitución y un gobierno común', 'Nada en absoluto', 'Solo el clima'], 'Siguen siendo un país.')]),
   ('Soberanía', 'Poder supremo de un Estado para decidir sobre su territorio y su población sin depender de otro país.'),
   'La forma de Estado casi nunca surge por casualidad. Algunos países nacieron de regiones que ya tenían sus propias autoridades y aceptaron unirse sin desaparecer. Otros se construyeron desde una capital que fue organizando el territorio. También influyen el tamaño, la diversidad cultural y los conflictos del pasado. En los dos modelos la soberanía pertenece al país entero, no a una de sus partes.',
   ['La historia deja su marca.', 'El tamaño y la diversidad influyen.', 'La soberanía es del país entero.']),
 NP(T('El federalismo argentino',
   NE(periodos('Proyecto unitario', 'Proyecto federal', [('🏛️', 'Quién nombra a los gobernadores', 'el poder central', 'cada provincia', 'c'), ('📜', 'Constituciones provinciales', 'no', 'sí', 'c'), ('🇦🇷', 'Un solo país', 'sí', 'sí', 'p'), ('⚖️', 'Constitución nacional', 'existe', 'existe', 'p')]),
      items=[['Modelo unitario', 'Modelo federal', [['🏛️', 'Quién nombra a las autoridades regionales', 'el poder central', 'cada región', 'c'], ['📜', 'Constituciones regionales', 'no', 'sí', 'c'], ['🌎', 'Un solo país', 'sí', 'sí', 'p'], ['⚖️', 'Constitución del país', 'existe', 'existe', 'p']]]]),
   NE(clas('Ubicá cada rasgo en el modelo que corresponde.', ['Unitario', 'Federal'], [['Las provincias dictan su propia constitución', 1], ['El gobierno central puede cambiar los límites internos solo', 0], ['Cada provincia elige a su gobernador', 1], ['Los poderes locales son concedidos desde la capital', 0]]),
      consigna='Ubica cada rasgo en el modelo que corresponde.', cajas=['Unitario', 'Federal'], items=[['Cada estado dicta su propia constitución', 1], ['El gobierno central puede cambiar los límites internos solo', 0], ['Cada estado elige a su gobernador', 1], ['Los poderes locales son concedidos desde la capital', 0]]),
   ('Autonomía', 'Capacidad de una parte del país para darse normas y autoridades propias dentro de los límites constitucionales.'),
   'En el siglo XIX, el enfrentamiento entre unitarios y federales marcó buena parte de la historia argentina. La Constitución de 1853 adoptó el sistema representativo, republicano y federal. Las provincias conservan todo el poder que no delegaron en la Nación, dictan sus constituciones y eligen sus autoridades sin intervención del presidente. Hoy son veintitrés, además de la Ciudad Autónoma de Buenos Aires.',
   ['La Constitución eligió el federalismo.', 'Las provincias conservan poderes.', 'La ciudad capital tiene autonomía.']),
   'En muchos países el debate entre concentrar o repartir el poder marcó largos períodos de su historia. Las constituciones federales suelen reconocer que los estados o regiones conservan los poderes que no entregaron al gobierno central. Por eso pueden dictar sus propias normas y elegir sus autoridades. El límite es la constitución del país, que ninguna de las partes puede desconocer.'),
 T('No todo es blanco o negro',
   tabla('Cuatro maneras de organizarse', ['Modelo', 'Rasgo', 'Ejemplo'], [['Centralizado', 'decide la capital', 'Francia antes de 1982'], ['Descentralizado', 'delega tareas', 'Colombia'], ['Autonómico', 'regiones con estatuto', 'España'], ['Federal', 'poder compartido', 'Suiza']], 'Entre los extremos hay muchos grados y combinaciones posibles.'),
   unir('Uní cada país con la descripción que le corresponde.', [('España', 'comunidades con estatutos propios'), ('Suiza', 'cantones de una federación'), ('Colombia', 'unitario que delega tareas')]),
   ('Estatuto', 'Norma que establece cómo se organiza una institución o región y qué asuntos puede manejar por sí misma.'),
   'Dividir los países en unitarios y federales ayuda a empezar, pero la realidad tiene matices. Hay Estados unitarios que entregan muchas tareas a sus municipios y regiones. España reconoce comunidades autónomas con parlamentos propios sin llamarse federal. Y existen federaciones donde el gobierno central concentra gran parte del dinero. Para comparar conviene mirar quién decide, quién paga y quién puede modificar el reparto.',
   ['Los modelos tienen matices.', 'El nombre no lo dice todo.', 'Importa quién decide y paga.'])],
 'recuerda': [
  R('Estado unitario', 'Organización en la que el poder político nace de un gobierno central del país.', 'El caso de Uruguay.'),
  R('Estado federal', 'Organización en la que el poder se comparte entre un centro y sus partes.', 'El caso de Brasil.'),
  R('Soberanía', 'Poder máximo de un Estado para decidir sin obedecer a otro país.', 'Fijar sus leyes.'),
  R('Matiz', 'Diferencia de grado que impide clasificar una realidad en solo dos casilleros.', 'Regiones autónomas.')]}

L5['2'] = {'temas': [
 NP(T('Un problema, varios escalones',
   NE(reco('Un hospital que necesita ampliarse', 'La obra', ('Barrio', '🏥', 'las salas se llenan y faltan camas', 'una necesidad'), ('Municipio', '🏘️', 'informa el problema y ofrece un terreno lindero', 'apoyada'), ('Provincia', '🏞️', 'aprueba el proyecto porque administra el hospital', 'a cargo'), ('Nación', '🏛️', 'aporta parte del dinero mediante un programa', 'financiada')),
      items=[{'nombre': 'Un hospital que necesita ampliarse', 'ficha': 'La obra', 'est': [['Barrio', '🏥', 'las salas se llenan y faltan camas', 'una necesidad'], ['Municipio', '🏘️', 'informa el problema y ofrece un terreno lindero', 'apoyada'], ['Región', '🏞️', 'aprueba el proyecto porque administra el hospital', 'a cargo'], ['Centro', '🏛️', 'aporta parte del dinero mediante un programa', 'financiada']]}]),
   NE(clas('Ubicá cada asunto en el nivel que suele ocuparse.', ['Nacional', 'Municipal'], [['Controlar las fronteras', 0], ['Recolectar los residuos de las casas', 1], ['Acuñar billetes', 0], ['Habilitar un puesto en la feria del barrio', 1]]),
      consigna='Ubica cada asunto en el nivel que suele ocuparse.', cajas=['Central', 'Local'], items=[['Controlar las fronteras', 0], ['Recolectar los residuos de las casas', 1], ['Acuñar billetes', 0], ['Habilitar un puesto en la feria del barrio', 1]]),
   ('Jurisdicción territorial', 'Espacio y conjunto de asuntos sobre los cuales una autoridad tiene permiso legal para actuar y decidir.'),
   'Muchos problemas cotidianos involucran a más de un gobierno. En Argentina las provincias administran la mayor parte de los hospitales y las escuelas, los municipios atienden servicios urbanos y la Nación fija políticas generales y puede aportar fondos. Cuando los tres actúan sobre lo mismo necesitan ponerse de acuerdo sobre quién proyecta, quién paga y quién mantiene la obra después de inaugurada.',
   ['Cada nivel aporta algo distinto.', 'Las obras pueden combinar gobiernos.', 'El mantenimiento también se acuerda.']),
   'Muchos problemas cotidianos involucran a más de un gobierno. Según el país, los hospitales y las escuelas pueden depender del nivel central o de las regiones, mientras los municipios atienden servicios urbanos. Con frecuencia el gobierno central fija políticas generales y aporta fondos. Cuando varios actúan sobre lo mismo necesitan acordar quién proyecta, quién paga y quién mantiene la obra inaugurada.'),
 T('Frases sobre el reparto',
   marcar('Dos respuestas ante un arroyo contaminado', ('Primera respuesta', '{{Eso no es asunto mío|se desentiende}}; {{que se arregle otro|sin destinatario}}.', 'Nadie asume una tarea y el daño sigue.'), ('Segunda respuesta', '{{El control nos corresponde a ambos|competencia compartida}} y {{firmamos un plan común|coordinación}}.', 'Reconoce el tema compartido y propone actuar juntos.')),
   mx('Tocá las frases que muestran una buena coordinación entre gobiernos.', '[[Repartimos las tareas y fijamos fechas de revisión|1]] [[Cada uno hace lo suyo sin avisar|0]] [[Compartimos los datos de las mediciones|1]] [[Culpamos al otro en público y no hacemos nada|0]] [[Acordamos quién paga cada etapa|1]]'),
   ('Competencias concurrentes', 'Asuntos en los que dos o más niveles de gobierno tienen permiso para actuar y deben coordinar.'),
   'El ambiente, la educación, la salud o la defensa civil suelen interesar a varios gobiernos a la vez. Esa superposición tiene una ventaja: si uno falla, otro puede actuar. Pero también un riesgo, que es duplicar gastos o dejar huecos porque cada cual supone que se ocupa el vecino. Para evitarlo sirven las mesas de trabajo, los convenios y los registros compartidos con responsables claros.',
   ['Algunos temas tienen varios responsables.', 'La superposición puede duplicar esfuerzos.', 'Los convenios ordenan las tareas.']),
 T('El dinero para cumplir',
   balanza('¿Conviene que un fondo común entregue más dinero a las regiones con menos recursos?', [('Todas las personas podrían tener servicios parecidos', 'favor', 2), ('Las zonas pobres pueden invertir y crecer', 'favor', 1), ('Las regiones que más aportan reciben menos', 'contra', 1), ('Puede quitar incentivos para recaudar lo propio', 'contra', 2)]),
   orden('Ordená el recorrido de un impuesto que se comparte.', ['Las personas pagan el impuesto', 'Se junta en un fondo común', 'Se reparte según criterios fijados', 'Cada gobierno lo incluye en su presupuesto']),
   ('Coparticipación', 'Sistema por el cual distintos niveles de gobierno comparten el dinero de ciertos impuestos que se recaudan.'),
   'Ninguna tarea se cumple sin recursos. Cada nivel cobra algunos tributos propios, pero a menudo el gobierno central recauda la mayor parte y luego transfiere una porción. Los criterios de reparto pueden considerar la población, las necesidades o lo que cada región aporta. Como cada criterio beneficia a unos y perjudica a otros, la discusión sobre los fondos es una de las más permanentes.',
   ['Hay impuestos propios y compartidos.', 'El criterio de reparto se discute.', 'Sin fondos no hay servicios.'])],
 'recuerda': [
  R('Competencia exclusiva', 'Asunto que corresponde a un solo nivel de gobierno y a ningún otro.', 'La moneda.'),
  R('Competencia concurrente', 'Asunto en el que pueden actuar varios niveles de gobierno al mismo tiempo.', 'El ambiente.'),
  R('Tributo', 'Pago obligatorio que un gobierno cobra para financiar sus gastos y servicios.', 'Una tasa local.'),
  R('Transferencia', 'Dinero que un nivel de gobierno envía a otro para cumplir funciones.', 'Fondos para escuelas.')]}

L5['3'] = {'temas': [
 T('Acercar las decisiones',
   periodos('Gestión centralizada', 'Gestión descentralizada', [('📍', 'Quién define los horarios de una biblioteca', 'una oficina de la capital', 'la ciudad', 'c'), ('🗓️', 'Tiempo para resolver un arreglo', 'largo', 'más corto', 'c'), ('📚', 'La biblioteca sigue siendo pública', 'sí', 'sí', 'p'), ('⚖️', 'Debe cumplir las leyes del país', 'sí', 'sí', 'p')]),
   balanza_x('¿Conviene que cada municipio administre sus centros de salud?', [('Se adaptan a las necesidades del barrio', 'favor', 2), ('Los vecinos pueden reclamar más cerca', 'favor', 1), ('Los municipios pobres tendrían menos medios', 'contra', 2), ('Comprar por separado puede salir más caro', 'contra', 1)]),
   ('Subsidiariedad', 'Principio según el cual conviene que resuelva el nivel más cercano capaz de hacerlo de manera adecuada.'),
   'Descentralizar significa mucho más que abrir una oficina en cada barrio. Si las decisiones siguen tomándose lejos, solo se trata de desconcentrar la atención. Hay descentralización cuando otro nivel puede decidir, cuenta con dinero y responde por los resultados. El principio de subsidiariedad propone empezar por el nivel más cercano y subir solo cuando el problema supera sus posibilidades reales.',
   ['No alcanza con mudar oficinas.', 'Decidir exige recursos propios.', 'Se sube de nivel cuando hace falta.']),
 NP(T('Ciudades que se gobiernan',
   NE(reco('Una ciudad escribe su carta orgánica', 'La carta', ('Convocatoria', '📣', 'se llama a elegir a quienes van a redactarla', 'en marcha'), ('Elección', '🗳️', 'los vecinos votan convencionales municipales', 'con autores'), ('Debate', '💬', 'la convención discute cómo se organizará la ciudad', 'en redacción'), ('Sanción', '✅', 'se aprueba y empieza a regir en el municipio', 'vigente')),
      items=[{'nombre': 'Una ciudad escribe su norma fundamental', 'ficha': 'La norma', 'est': [['Convocatoria', '📣', 'se llama a elegir a quienes van a redactarla', 'en marcha'], ['Elección', '🗳️', 'los vecinos votan a las personas redactoras', 'con autores'], ['Debate', '💬', 'se discute cómo se organizará la ciudad', 'en redacción'], ['Sanción', '✅', 'se aprueba y empieza a regir en la ciudad', 'vigente']]}]),
   eleg('Elegí la respuesta que corresponde.', [('¿Qué puede hacer una ciudad con autonomía?', ['Dictar normas locales y elegir autoridades', 'Declarar la guerra', 'Emitir su propia moneda nacional'], 'Actúa en lo local.'), ('Una norma municipal contradice la constitución del país. ¿Qué pasa?', ['No puede aplicarse', 'Vale más que la constitución', 'Se vuelve ley nacional'], 'La autonomía tiene límites.'), ('¿Quiénes suelen elegir a las autoridades de un municipio autónomo?', ['Sus propios habitantes', 'El gobierno de otro país', 'Una empresa'], 'Eligen quienes viven allí.')]),
   ('Carta orgánica', 'Norma principal que algunos municipios argentinos se dan para organizar su propio gobierno y sus funciones.'),
   'La reforma constitucional de 1994 ordenó que las provincias aseguren la autonomía municipal. Cada provincia define su alcance, por eso no todos los municipios tienen las mismas facultades. Algunos pueden dictar una carta orgánica y organizar su gobierno, y otros se rigen por una ley provincial. La autonomía abarca aspectos institucionales, políticos, administrativos, económicos y financieros, siempre dentro de las normas superiores.',
   ['La autonomía municipal tiene respaldo constitucional.', 'Su alcance varía entre provincias.', 'Algunas ciudades tienen carta propia.']),
   'Muchas constituciones reconocen que los municipios pueden gobernarse en los asuntos locales, aunque el alcance cambia mucho de un país a otro y hasta entre regiones. En algunos lugares las ciudades pueden redactar su propia norma fundamental y en otros se rigen por una ley común. La autonomía puede abarcar la elección de autoridades, la administración y los ingresos, siempre dentro de las normas superiores.'),
 T('Cuando la tarea llega sola',
   causas('Traspaso sin apoyo', [('Se entregan escuelas sin presupuesto suficiente', 'económica'), ('Falta personal preparado para administrarlas', 'práctica'), ('Las zonas parten de condiciones muy desiguales', 'social'), ('Nadie fijó metas ni controles', 'política')], ['Peor servicio', 'Más desigualdad', 'Culpas cruzadas']),
   unir('Uní cada dificultad con la medida que ayuda a resolverla.', [('El municipio no tiene técnicos', 'capacitar y sumar personal'), ('La tarea nueva no tiene fondos', 'transferir recursos junto con ella'), ('Las zonas pobres quedan atrás', 'crear un fondo de compensación')]),
   ('Capacidad estatal', 'Conjunto de personas, recursos y conocimientos que permiten a un gobierno cumplir de verdad sus funciones.'),
   'Entregar una función no garantiza que se cumpla mejor. Un municipio pequeño puede recibir una responsabilidad para la que no tiene equipos ni dinero, y entonces el servicio empeora justo donde más se necesitaba. Por eso un traspaso responsable define qué se entrega, con qué fondos, en qué plazos y cómo se medirán los resultados. También prevé apoyo para los lugares que parten más atrás.',
   ['La tarea necesita medios.', 'Las diferencias de partida pesan.', 'Los resultados se miden.'])],
 'recuerda': [
  R('Descentralización', 'Entrega de funciones y recursos desde un gobierno central a otros más cercanos.', 'Escuelas locales.'),
  R('Desconcentración', 'Apertura de oficinas en distintos lugares sin traspasar el poder de decidir.', 'Una delegación.'),
  R('Autonomía municipal', 'Capacidad de una ciudad para organizarse y decidir sobre sus asuntos locales.', 'Elegir intendente.'),
  R('Fondo de compensación', 'Dinero destinado a reducir las diferencias entre zonas con distintos recursos.', 'Ayuda a pueblos chicos.')]}

L5['4'] = {'temas': [
 T('Un problema en el límite',
   reco('Un basural entre dos municipios', 'El conflicto', ('Queja', '🗑️', 'el humo llega a las casas de la ciudad vecina', 'una disputa'), ('Reunión', '🤝', 'los dos gobiernos presentan datos y propuestas', 'en diálogo'), ('Convenio', '📝', 'pactan una planta común y reparten los costos', 'acordada'), ('Control', '🔎', 'una comisión mixta revisa el aire cada tres meses', 'vigilada')),
   orden('Ordená los pasos para encarar un desacuerdo entre gobiernos.', ['Definir qué se discute', 'Revisar qué dicen las normas', 'Negociar una solución', 'Acudir a la justicia si no hay acuerdo']),
   ('Convenio interjurisdiccional', 'Acuerdo firmado entre gobiernos de distintos territorios o niveles para atender juntos un asunto común.'),
   'Los problemas no respetan los límites dibujados en los mapas. El humo, el agua, el tránsito o una epidemia pasan de un territorio a otro. Ningún gobierno puede mandar sobre el vecino, así que hace falta acordar. Un buen convenio dice qué hará cada parte, cómo se repartirán los gastos, quién controlará el cumplimiento y qué sucederá si alguno no cumple lo que prometió.',
   ['Los problemas cruzan límites.', 'Ninguna parte manda sobre la otra.', 'El convenio fija obligaciones.']),
 T('Negociar o ir a juicio',
   balanza('¿Conviene llevar a un tribunal todo desacuerdo entre gobiernos?', [('Un tercero aplica la norma sin tomar partido', 'favor', 2), ('La decisión queda fijada y es obligatoria', 'favor', 1), ('Un juicio puede tardar muchos años', 'contra', 2), ('Las partes pierden margen para acordar detalles', 'contra', 2)]),
   periodos_x('Antes de firmar un convenio', 'Después de firmarlo', [('📋', 'Tareas asignadas a cada parte', 'no', 'sí', 'c'), ('💰', 'Reparto de los gastos', 'en discusión', 'definido', 'c'), ('🗺️', 'Límites de cada territorio', 'iguales', 'iguales', 'p'), ('⚖️', 'Posibilidad de ir a la justicia', 'existe', 'existe', 'p')]),
   ('Litigio', 'Disputa que se lleva ante un juez o un tribunal para que decida quién tiene razón según las normas.'),
   'Cuando la negociación fracasa, queda la vía judicial. Los países suelen reservar estos casos para su tribunal más alto, porque enfrentan a gobiernos y no a particulares. La sentencia aclara quién puede decidir y suele servir de guía para situaciones parecidas. Sin embargo, llegar a ese punto lleva tiempo y desgaste, por eso muchas constituciones alientan primero el diálogo entre las partes.',
   ['La justicia es una salida posible.', 'El tribunal más alto suele intervenir.', 'El diálogo ahorra tiempo.']),
 NP(T('Cuando interviene el centro',
   NE(linea(('Argentina incluye la intervención federal en su constitución', 1853, '📜'), ('Austria crea un tribunal para conflictos entre niveles', 1920, '⚖️'), ('Alemania prevé medidas contra un estado incumplidor', 1949, '🏛️'), ('España regula cómo actuar ante una región incumplidora', 1978, '📘')),
      **LN(('Estados Unidos prevé un tribunal para disputas entre estados', 1787, '📜'), ('Austria crea un tribunal para conflictos entre niveles', 1920, '⚖️'), ('Alemania prevé medidas contra un estado incumplidor', 1949, '🏛️'), ('España regula cómo actuar ante una región incumplidora', 1978, '📘'))),
   NE(clas('Ubicá cada caso según la vía que corresponde.', ['Acuerdo entre las partes', 'Decisión de un tribunal'], [['Dos provincias fijan turnos para usar un canal', 0], ['La Corte resuelve a quién pertenece un impuesto', 1], ['Dos ciudades comparten un centro de reciclado', 0], ['Un fallo anula una tasa que invadía otra competencia', 1]]),
      consigna='Ubica cada caso según la vía que corresponde.', cajas=['Acuerdo entre las partes', 'Decisión de un tribunal'], items=[['Dos regiones fijan turnos para usar un canal', 0], ['Un tribunal resuelve a quién pertenece un impuesto', 1], ['Dos ciudades comparten un centro de reciclado', 0], ['Un fallo anula una tasa que invadía otra competencia', 1]]),
   ('Intervención federal', 'Medida excepcional por la que el gobierno nacional asume funciones de una provincia en situaciones previstas.'),
   'La Constitución argentina permite que la Nación intervenga una provincia en casos determinados, como garantizar la forma republicana o repeler invasiones. Es una herramienta grave, porque reemplaza autoridades elegidas. Por eso desde 1994 la Constitución encarga la decisión al Congreso, y el presidente solo puede disponerla si las cámaras están en receso, que deberán tratarla enseguida. También se discutió su uso excesivo en el pasado.',
   ['Es una medida excepcional.', 'La decide principalmente el Congreso.', 'Su abuso debilita el federalismo.']),
   'Algunas constituciones permiten que el gobierno central actúe sobre una región en casos graves y previstos, como cuando no cumple obligaciones fundamentales. Es una herramienta delicada, porque puede reemplazar o limitar autoridades elegidas por la población. Por eso suele exigir la aprobación del parlamento y un tiempo definido. Si se usa sin motivo suficiente, debilita la autonomía y la confianza entre los niveles.')],
 'recuerda': [
  R('Conflicto de competencias', 'Discusión entre gobiernos sobre cuál de ellos tiene permiso para decidir algo.', 'Sobre un puerto.'),
  R('Convenio', 'Acuerdo por escrito que fija obligaciones y gastos entre dos o más gobiernos.', 'Tratar residuos.'),
  R('Litigio', 'Pleito que se presenta ante un tribunal para que resuelva con la ley.', 'Dos regiones enfrentadas.'),
  R('Excepcionalidad', 'Condición de una medida que solo puede usarse en situaciones graves y previstas.', 'Intervenir un gobierno.')]}

ACT5 = {
'1': [
 CLA('[[esquema]] Clasificá cada organización.', ['Unitaria', 'Federal'], [('un solo parlamento legisla para todo', 0), ('cada región tiene su propio parlamento y poderes', 1), ('la capital nombra delegados en las zonas', 0), ('las partes aprueban sus constituciones', 1)], 'Mirá de dónde sale el poder.'),
 MC('[[comparar]] ¿Qué frase describe mejor un Estado federal?', ['A: | «Un centro decide | todo.»', 'B: | «Se comparte el | poder por normas.»', 'C: | «Cada parte es | otro país.»'], 'B: | «Se comparte el | poder por normas.»', 'Las partes no son países separados.', 'analizar'),
 FB('El poder supremo de un país para decidir sin depender de otro es la ___.', ['soberanía', 'soberania', 'la soberanía'], 'Pertenece al país entero.'),
 KWIA('Alguien afirma que un país unitario no puede ser democrático. Respondele.', 'La forma de Estado indica cómo se reparte el poder en el territorio, no si hay democracia: existen países unitarios con elecciones libres y derechos.', 'Se valora que separe forma de Estado y democracia.')],
'2': [
 ORD('[[etapas]] Ordená cómo encaran varios gobiernos una inundación.', ['Se comparten los datos del río', 'Se reparten las tareas', 'Cada nivel actúa', 'Se evalúa lo realizado'], 'Coordinar evita huecos.'),
 UNI('[[causas]] Uní cada falla de coordinación con su efecto.', [('Nadie define responsables', 'La tarea queda sin hacer'), ('Dos gobiernos compran lo mismo', 'Se gasta de más'), ('No se comparten los datos', 'Se decide a ciegas')], 'La superposición necesita orden.'),
 MC('Un nivel de gobierno envía fondos a otro para sostener comedores escolares. ¿Qué es?', ['Una transferencia', 'Una intervención', 'Un litigio'], 'Una transferencia', 'El dinero cambia de nivel.'),
 TF('En los temas concurrentes solo puede actuar el gobierno central.', 'Falso', 'Pueden actuar varios niveles.')],
'3': [
 TAP('[[error]] Tocá la anotación equivocada sobre la descentralización.', ['Necesita recursos para funcionar.', 'Consiste solamente en mudar oficinas.', 'Puede adaptar servicios al lugar.'], 1, 'También traspasa decisiones.'),
 CLA('[[esquema]] Separá lo que traspasa poder de lo que solo acerca trámites.', ['Descentraliza', 'Solo desconcentra'], [('la ciudad decide su plan de plazas y lo financia', 0), ('una oficina barrial recibe papeles para la capital', 1), ('la región elige cómo organizar sus escuelas', 0), ('un mostrador nuevo entrega formularios centrales', 1)], 'Importa quién decide.'),
 MC('¿Qué propone el principio de subsidiariedad?', ['Que resuelva el nivel cercano capaz', 'Que todo lo decida el centro', 'Que nadie se haga cargo'], 'Que resuelva el nivel cercano capaz', 'Se sube solo si hace falta.'),
 FB('La capacidad de una ciudad para organizar sus asuntos locales es la ___ municipal.', ['autonomía', 'autonomia', 'la autonomía'], 'Tiene límites constitucionales.')],
'4': [
 MC('[[comparar]] ¿Qué respuesta ayuda a resolver un conflicto?', ['A: | «Actuar sin avisar | al vecino.»', 'B: | «Negociar con datos | y por escrito.»', 'C: | «Esperar a que | se canse.»'], 'B: | «Negociar con datos | y por escrito.»', 'El acuerdo necesita bases claras.', 'analizar'),
 UNI('[[causas]] Uní cada origen de un conflicto con un ejemplo.', [('Dinero', 'discutir el reparto de un impuesto'), ('Recursos naturales', 'disputar el agua de una laguna'), ('Tareas', 'no saber quién mantiene un puente')], 'Cada choque tiene su raíz.'),
 ORD('[[etapas]] Ordená la vida de un convenio.', ['Detectar el problema común', 'Negociar las condiciones', 'Firmar el acuerdo', 'Controlar su cumplimiento'], 'El control viene al final.'),
 KWIA('Imaginá que dos pueblos comparten un camino roto. Proponé cómo resolverlo.', 'Se reúnen, revisan a quién le corresponde cada tramo, acuerdan cómo repartir el costo, firman un convenio y controlan la obra entre los dos.', 'Se valora que incluya reparto de tareas y control.')],
'5': [
 escape(MC('Relámpago. ¿Cómo se llama el acuerdo escrito entre gobiernos?', ['Convenio', 'Sentencia', 'Sufragio'], 'Convenio', 'Fija obligaciones.')),
 MEM('Relámpago. Uní cada palabra con su pista.', [('Unitario', 'centro'), ('Federal', 'compartido'), ('Tributo', 'impuesto'), ('Litigio', 'pleito')], 'Vocabulario territorial.'),
 sopa(['CENTRO', 'REGION', 'FONDO', 'LIMITE', 'PACTO', 'CIUDAD'], 'Encontrá seis palabras de la misión.', 'Territorio.'),
 TF('Relámpago. Autonomía significa que una ciudad puede ignorar la constitución.', 'Falso', 'Actúa dentro de ella.', 'error')]}

EX5 = [
 [1, MC('Un país donde las regiones conservan poderes que no entregaron al centro es:', ['Federal', 'Unitario', 'Dictatorial'], 'Federal', 'El poder se comparte.')],
 [1, FB('La capacidad de darse normas y autoridades propias dentro de la constitución es la ___.', ['autonomía', 'autonomia', 'la autonomía'], 'No es separarse.')],
 [1, CLA('Ubicá cada país según su forma de Estado.', ['Federal', 'Unitario'], [('Brasil', 0), ('Uruguay', 1), ('Suiza', 0), ('Chile', 1)], 'Pensá quién tiene poderes propios.')],
 [2, SA('Dos niveles de gobierno pueden legislar sobre el cuidado de un bosque. ¿Cómo se llaman esas competencias?', ['concurrentes', 'compartidas', 'competencias concurrentes', 'competencias compartidas'], 'Actúan varios a la vez.')],
 [2, ORD('Ordená el camino de un impuesto compartido.', ['Se cobra', 'Se reúne en un fondo', 'Se distribuye', 'Se gasta en servicios'], 'Primero se recauda.')],
 [2, TF('Los criterios para repartir fondos comunes suelen ser motivo de discusión.', 'Verdadero', 'Cada criterio favorece a unos.')],
 [3, MC('Una ciudad recibe escuelas sin dinero para sostenerlas. ¿Qué faltó?', ['Traspasar recursos con la tarea', 'Cambiar el nombre de la ciudad', 'Cerrar la biblioteca'], 'Traspasar recursos con la tarea', 'Función y fondos van juntos.')],
 [3, UNI('Uní cada término con su significado.', [('descentralizar', 'entregar decisiones y recursos'), ('desconcentrar', 'abrir oficinas sin ceder poder'), ('subsidiariedad', 'resolver desde lo más cercano')], 'No son lo mismo.')],
 [3, CLA('Separá ventajas de riesgos de descentralizar.', ['Ventaja', 'Riesgo'], [('soluciones adaptadas al lugar', 0), ('desigualdad entre zonas', 1), ('control más cercano', 0), ('falta de equipos preparados', 1)], 'Toda decisión tiene dos caras.')],
 [4, MC('Dos regiones no logran acordar quién decide sobre un puerto. ¿Qué vía queda?', ['Un tribunal competente', 'Una campaña publicitaria', 'Una encuesta escolar'], 'Un tribunal competente', 'La justicia resuelve.')],
 [4, FB('Una disputa llevada ante un juez para que decida es un ___.', ['litigio', 'pleito', 'juicio'], 'Se resuelve con normas.')],
 [4, UNI('Uní cada herramienta con su característica.', [('convenio', 'lo construyen las partes'), ('sentencia', 'la dicta un tribunal'), ('intervención', 'es excepcional y la ejerce el centro')], 'Cada una funciona distinto.')]]

CAR5 = {
'1': car(['Dos amigas viven en países con distinta forma de Estado. Explicá qué le preguntarías a cada una para saber cuál es federal.', 'Averiguá con una persona adulta una norma que se decida en tu región y otra que valga en todo el país.', 'Compará un Estado unitario con uno federal: nombrá algo que tengan en común y dos cosas que cambien.', 'Un país muy extenso y con varias culturas discute cómo organizarse. Explicá qué forma le recomendarías y por qué.'],
   ['Quién elige a las autoridades regionales, si la región tiene constitución propia y quién puede cambiar sus poderes.', 'La respuesta debe nombrar una norma regional y una nacional, aclarando quién decide cada una de ellas.', 'Ambos son un solo país con constitución; cambian el origen del poder y la autonomía de las partes.', 'Puede convenir el federalismo, porque permite adaptar normas a cada región; exige acuerdos y reparto de fondos.']),
'2': car(['En una esquina de tu barrio falta un semáforo. Explicá a qué nivel de gobierno acudirías y cómo lo comprobarías.', 'Hacé una lista de tres servicios que usás y anotá qué gobierno creés que se encarga de cada uno.', 'Compará una competencia exclusiva con una concurrente usando un ejemplo distinto para cada una.', 'Un fondo común se reparte solo según la población. Explicá a quién puede favorecer ese criterio y qué otro sumarías.'],
   ['Al gobierno local en la mayoría de los casos; lo confirmaría consultando la norma o la oficina municipal.', 'La respuesta debe nombrar tres servicios concretos y el nivel responsable de cada uno, con su razón.', 'La exclusiva pertenece a un solo nivel, como la moneda; la concurrente la comparten, como el ambiente.', 'Favorece a las zonas más pobladas; convendría sumar necesidades, para no dejar atrás a las pequeñas.']),
'3': car(['Un municipio pide hacerse cargo del transporte de su zona. Explicá qué tres cosas debería tener asegurado antes de aceptar.', 'Buscá una oficina de tu ciudad y averiguá si decide por sí misma o solo recibe trámites para otro lugar.', 'Compará la gestión de un parque desde la capital y desde la ciudad: nombrá una ventaja de cada una.', 'Una ciudad rica y un pueblo pobre reciben la misma tarea nueva. Explicá qué podría pasar y cómo lo evitarías.'],
   ['Dinero suficiente, personal preparado y reglas claras sobre qué puede decidir y cómo se medirán los resultados.', 'La respuesta debe nombrar la oficina y explicar si hay descentralización o solo desconcentración.', 'Desde la capital hay criterios parejos; desde la ciudad se conocen mejor el uso y los problemas.', 'El pueblo podría dar un servicio peor; ayudaría un fondo de compensación y apoyo técnico.']),
'4': car(['Dos municipios discuten quién debe limpiar un arroyo que los separa. Explicá cómo redactarías un acuerdo entre ellos.', 'Contá un desacuerdo entre compañeros por una tarea compartida y anotá qué regla lo habría evitado.', 'Compará resolver una disputa con un convenio y con una sentencia: nombrá una ventaja de cada camino.', 'Un gobierno central quiere reemplazar a las autoridades de una región por una crítica que le hicieron. Explicá por qué está mal.'],
   ['Fijaría las tareas de cada uno, el reparto del costo, las fechas, quién controla y qué pasa ante un incumplimiento.', 'La respuesta debe describir el desacuerdo y proponer una regla clara sobre quién hace cada parte.', 'El convenio permite acordar detalles y cuidar el vínculo; la sentencia obliga aunque no haya acuerdo.', 'Porque la intervención es excepcional y solo procede por causas previstas, no para callar críticas.'])}

_t = L5['1']['temas'][1]; _t['explicacion'][0]; _t['neutro'] = {'titulo': 'El debate sobre el federalismo'}
_d = L5['3']['temas'][1]['explicacion'][0]; _d['neutro'] = {'titulo': 'Carta orgánica', 'texto': 'Norma principal que algunas ciudades pueden darse para organizar su propio gobierno y definir sus funciones.'}
guardar('contenido/ciudadania-2/mision-5/mision-5.json', L5, ajustes=ajustes(ACT5, EX5, CAR5, 'Nivel jefe: el territorio'))
def NE(o, **p): o['neutro'] = {'p': p}; return o
def LN(*h): return {'siglos': False, 'items': [{'t': t, 'a': a, 'e': e} for t, a, e in h]}
# ===================== MISIÓN 6 · ORGANISMOS INTERNACIONALES DE DERECHOS HUMANOS (ALTERNATIVA) =====================
L6 = {}
L6['1'] = {'temas': [
 T('Después de la guerra',
   causas('Sistema universal', [('Las atrocidades de la Segunda Guerra Mundial', 'histórica'), ('Muchos gobiernos habían violado derechos de su propia población', 'política'), ('Hacían falta reglas comunes entre países', 'jurídica'), ('La paz se vinculó con la dignidad humana', 'social')], ['Carta de las Naciones Unidas', 'Declaración Universal', 'Tratados posteriores']),
   eleg('Elegí la respuesta que corresponde.', [('¿Qué organización nació en 1945 para mantener la paz y cooperar?', ['La Organización de las Naciones Unidas', 'Un club deportivo mundial', 'Una empresa de viajes'], 'Su carta habla de derechos.'), ('¿Qué documento de 1948 enumera derechos para todas las personas?', ['La Declaración Universal de Derechos Humanos', 'Un reglamento escolar', 'Un contrato comercial'], 'Es la base del sistema.'), ('¿Por qué se buscó proteger derechos más allá de cada país?', ['Porque un Estado podía ser quien los violara', 'Para eliminar todos los países', 'Para que no existan leyes'], 'Hacía falta otra mirada.')]),
   ('Derechos humanos', 'Facultades y libertades que corresponden a toda persona por el solo hecho de serlo, sin distinciones.'),
   'Antes de 1945, lo que un gobierno hacía con sus habitantes se consideraba en gran medida un asunto interno. Las atrocidades de la guerra cambiaron esa idea. La Carta de las Naciones Unidas incluyó la cooperación en derechos humanos entre sus propósitos, y en 1948 la Asamblea General aprobó la Declaración Universal. Desde entonces se fueron sumando tratados que convierten principios en obligaciones concretas.',
   ['El sistema nació después de la guerra.', 'La Declaración marcó la base.', 'Los tratados crean obligaciones.']),
 NP(T('De la promesa a la obligación',
   NE(periodos('Solo una declaración', 'Declaración y tratados', [('📜', 'Compromisos que obligan a los países firmantes', 'no', 'sí', 'c'), ('🔎', 'Comités que examinan el cumplimiento', 'no', 'sí', 'c'), ('🕊️', 'Valor de la dignidad humana', 'reconocido', 'reconocido', 'p'), ('🏛️', 'Responsabilidad principal de cada Estado', 'existe', 'existe', 'p')]),
      items=[['Solo una declaración', 'Declaración y tratados', [['📜', 'Compromisos que obligan a los países firmantes', 'no', 'sí', 'c'], ['🔎', 'Comités que examinan el cumplimiento', 'no', 'sí', 'c'], ['🕊️', 'Valor de la dignidad humana', 'reconocido', 'reconocido', 'p'], ['🏛️', 'Responsabilidad principal de cada Estado', 'existe', 'existe', 'p']]]]),
   clas('Ubicá cada texto según su tipo.', ['Declaración', 'Tratado'], [['Declaración Universal de 1948', 0], ['Pacto de Derechos Civiles y Políticos', 1], ['Declaración sobre los defensores de derechos', 0], ['Convención sobre los Derechos del Niño', 1]]),
   ('Ratificación', 'Acto por el cual un Estado confirma formalmente que acepta quedar obligado por un tratado internacional.'),
   'Una declaración expresa principios, mientras que un tratado genera obligaciones para quienes lo ratifican. En 1966 se aprobaron dos pactos, uno de derechos civiles y políticos y otro de derechos económicos, sociales y culturales. En Argentina la reforma constitucional de 1994 dio jerarquía constitucional a varios tratados de derechos humanos, que por eso se ubican por encima de las leyes comunes.',
   ['Declarar no es lo mismo que obligarse.', 'Ratificar compromete al Estado.', 'Los pactos ampliaron la protección.']),
   'Una declaración expresa principios, mientras que un tratado genera obligaciones para quienes lo ratifican. En 1966 se aprobaron dos pactos, uno de derechos civiles y políticos y otro de derechos económicos, sociales y culturales. Cada país decide qué lugar ocupan esos tratados en su orden jurídico: algunos les dan rango constitucional, otros los ubican por encima de las leyes y otros al mismo nivel.'),
 T('Qué puede y qué no puede un comité',
   marcar('Dos explicaciones sobre los comités', ('Primera explicación', 'El comité {{manda policías a otro país|no tiene esa facultad}} y {{encarcela gobernantes|no es un tribunal penal}}.', 'Confunde a un comité con una fuerza armada.'), ('Segunda explicación', 'El comité {{examina informes|función real}} y {{publica recomendaciones|función real}}.', 'Describe el trabajo de expertos independientes.')),
   mx('Tocá las tareas que sí realiza un comité de derechos humanos.', '[[Hacer preguntas sobre un informe oficial|1]] [[Declarar la guerra a un país|0]] [[Recomendar cambios en una ley|1]] [[Cobrar impuestos a la población|0]] [[Recibir información de organizaciones civiles|1]]'),
   ('Comité de tratado', 'Grupo de expertos independientes que vigila cómo los Estados cumplen un tratado de derechos humanos determinado.'),
   'Cada uno de los principales tratados de la ONU tiene un comité. Sus integrantes actúan a título personal y no representan a sus gobiernos. Los países presentan informes periódicos, el comité pregunta, escucha también otras fuentes y entrega observaciones. Algunos comités pueden recibir denuncias de personas, siempre que el país lo haya aceptado. La fuerza de sus recomendaciones depende además de la presión pública y del compromiso estatal.',
   ['Los expertos son independientes.', 'Los informes se revisan.', 'Las recomendaciones requieren seguimiento.'])],
 'recuerda': [
  R('Declaración Universal', 'Documento de 1948 que enumera los derechos básicos reconocidos a todas las personas.', 'Treinta artículos en total.'),
  R('Tratado', 'Acuerdo escrito entre Estados que crea obligaciones para quienes deciden aceptarlo.', 'Un pacto ratificado.'),
  R('Ratificar', 'Confirmar de manera formal que un país queda obligado por un tratado.', 'Tras el aval parlamentario.'),
  R('Observaciones', 'Conclusiones y recomendaciones que un comité dirige a un Estado después de examinarlo.', 'Pedir una reforma.')]}

L6['2'] = {'temas': [
 T('Por qué además hay sistemas regionales',
   causas('Sistemas regionales', [('Los países vecinos comparten historia y problemas', 'histórica'), ('Un tribunal cercano puede entender mejor el contexto', 'práctica'), ('Los Estados de una región pueden acordar más detalles', 'política'), ('Las víctimas suman otra puerta donde reclamar', 'jurídica')], ['Convenciones propias', 'Órganos regionales', 'Sentencias de referencia']),
   unir('Uní cada órgano con la ciudad donde tiene su sede.', [('Corte Interamericana', 'San José de Costa Rica'), ('Tribunal Europeo', 'Estrasburgo'), ('Corte Africana', 'Arusha')]),
   ('Sistema regional', 'Conjunto de tratados y órganos que protege derechos humanos entre los países de una misma región.'),
   'El sistema universal convive con sistemas regionales que no lo reemplazan, sino que lo complementan. Los tres principales son el interamericano, el europeo y el africano. Cada uno tiene tratados propios y órganos encargados de vigilar su cumplimiento. En Asia y el Pacífico existen declaraciones y espacios de cooperación, pero no un tribunal regional de derechos humanos comparable para todos sus países.',
   ['Lo regional complementa lo universal.', 'Hay tres sistemas principales.', 'No todas las regiones tienen tribunal.']),
 NP(T('Los grandes acuerdos',
   NE(linea(('Europa firma su convenio de derechos humanos', 1950, '🇪🇺'), ('Se adopta la Convención Americana', 1969, '🌎'), ('África aprueba su carta de derechos', 1981, '🌍'), ('Argentina ratifica la Convención Americana', 1984, '🖊️')),
      **LN(('Europa firma su convenio de derechos humanos', 1950, '🇪🇺'), ('Se adopta la Convención Americana', 1969, '🌎'), ('África aprueba su carta de derechos', 1981, '🌍'), ('Se acuerda crear la Corte Africana', 1998, '⚖️'))),
   orden('Ordená el recorrido de una petición en el sistema interamericano.', ['Agotar los recursos del propio país', 'Presentar la petición a la Comisión', 'La Comisión analiza e intenta una solución', 'El caso puede pasar a la Corte']),
   ('Agotamiento de recursos', 'Requisito de haber intentado las vías judiciales del propio país antes de acudir a una instancia internacional.'),
   'El sistema interamericano tiene dos órganos principales: la Comisión, con sede en Washington, y la Corte, en San José de Costa Rica. Argentina ratificó la Convención Americana en 1984, apenas recuperada la democracia, y aceptó la competencia de la Corte. Las personas no llegan a ese tribunal de forma directa: presentan su petición ante la Comisión, que decide si el caso reúne los requisitos.',
   ['La Comisión recibe las peticiones.', 'La Corte dicta sentencias.', 'Primero se intenta en el país.']),
   'El sistema interamericano tiene dos órganos principales: la Comisión, con sede en Washington, y la Corte, en San José de Costa Rica. No todos los países de América aceptaron la competencia de la Corte. Las personas no llegan a ese tribunal de forma directa: presentan su petición ante la Comisión, que decide si el caso reúne los requisitos. En Europa, en cambio, se puede acudir directamente al tribunal.'),
 T('Ventajas y límites de lo regional',
   balanza('¿Conviene que cada región del mundo tenga su propio tribunal de derechos humanos?', [('Conoce mejor la realidad de sus países', 'favor', 1), ('Ofrece otra protección cuando fallan los jueces locales', 'favor', 2), ('Puede dar respuestas distintas según la región', 'contra', 1), ('Sostenerlo exige dinero y apoyo de los gobiernos', 'contra', 2)]),
   clas('Ubicá cada caso en el sistema que podría atenderlo.', ['Interamericano', 'Europeo'], [['Una periodista de Chile denuncia censura', 0], ['Un vecino de Italia reclama por un juicio demorado', 1], ['Una comunidad de Perú reclama sus tierras', 0], ['Una familia de Polonia alega un trato discriminatorio', 1]]),
   ('Complementariedad', 'Idea de que la protección internacional actúa cuando la protección del propio país resulta insuficiente.'),
   'Ningún órgano internacional sustituye a los jueces de cada país. La primera responsabilidad de respetar y garantizar derechos es del Estado. Las instancias regionales intervienen cuando esa protección falla o no llega. Sus decisiones pueden pedir reparaciones para las víctimas y también cambios generales, como modificar una norma. El desafío más habitual es lograr que los gobiernos cumplan por completo lo que se ordena.',
   ['El Estado es el primer responsable.', 'Se puede ordenar reparar.', 'Cumplir es el gran desafío.'])],
 'recuerda': [
  R('Comisión Interamericana', 'Órgano que recibe peticiones, investiga y recomienda medidas a los Estados americanos.', 'Con sede en Washington.'),
  R('Corte Interamericana', 'Tribunal que dicta sentencias sobre la Convención Americana y su cumplimiento.', 'Con sede en San José.'),
  R('Petición', 'Presentación por la que se denuncia una violación de derechos ante un órgano.', 'La firma una víctima.'),
  R('Reparación', 'Medida ordenada para compensar o remediar el daño sufrido por una víctima.', 'Indemnizar o restituir.')]}

L6['3'] = {'temas': [
 NP(T('Un caso que llega a sentencia',
   NE(reco('El caso Kimel: un periodista condenado por un libro', 'El caso', ('Condena', '📕', 'la justicia argentina lo condena por criticar a un juez', 'sancionado'), ('Comisión', '✉️', 'se presenta la petición y la Comisión la estudia', 'en análisis'), ('Corte', '⚖️', 'en 2008 resuelve que se violó su libertad de expresión', 'reconocido'), ('Reforma', '📝', 'en 2009 se modifican los delitos de calumnias e injurias', 'con cambios')),
      items=[{'nombre': 'Un periodista condenado por una crítica', 'ficha': 'El caso', 'est': [['Condena', '📕', 'un juez de su país lo sanciona por un libro', 'sancionado'], ['Comisión', '✉️', 'se presenta la petición y la Comisión la estudia', 'en análisis'], ['Corte', '⚖️', 'el tribunal concluye que se violó su libertad de expresión', 'reconocido'], ['Reforma', '📝', 'se le pide al país revisar su ley penal', 'con cambios']]}]),
   orden('Ordená las etapas de un proceso ante un tribunal internacional.', ['Se presenta el caso', 'Las partes exponen pruebas', 'El tribunal dicta sentencia', 'Se supervisa el cumplimiento']),
   ('Sentencia internacional', 'Decisión de un tribunal internacional que resuelve un caso y obliga a las partes que aceptaron su competencia.'),
   'En el caso Kimel contra Argentina, la Corte Interamericana examinó la condena a un periodista que había criticado en un libro la actuación de un juez. El tribunal consideró que la sanción afectaba la libertad de expresión y ordenó medidas de reparación. Después, el Congreso reformó las normas sobre calumnias e injurias. El ejemplo muestra que un fallo puede tener efectos más allá de una sola persona.',
   ['El fallo analizó un caso concreto.', 'Ordenó reparar el daño.', 'Impulsó un cambio en la ley.']),
   'Imaginemos un periodista condenado por criticar en un libro la actuación de un juez. Si agota las vías de su país y este aceptó la competencia del tribunal, el caso puede llegar a una corte regional. Si concluye que la sanción afectó la libertad de expresión, puede ordenar medidas de reparación y pedir que se reforme la ley. Así, un fallo puede tener efectos más allá de una sola persona.'),
 T('Dos cortes que se confunden',
   periodos('Corte Internacional de Justicia', 'Corte Penal Internacional', [('👥', 'A quién juzga', 'Estados', 'personas', 'c'), ('📌', 'Tipo de casos', 'disputas entre países', 'crímenes muy graves', 'c'), ('🏙️', 'Sede', 'La Haya', 'La Haya', 'p'), ('⚖️', 'Integrada por jueces', 'sí', 'sí', 'p')]),
   periodos_x('Antes de la Corte Penal Internacional', 'Desde que existe', [('🏛️', 'Tribunal permanente para juzgar individuos', 'no', 'sí', 'c'), ('🕰️', 'Tribunales creados para cada situación', 'la única vía', 'ya no la única', 'c'), ('🕊️', 'Los crímenes contra la humanidad son graves', 'sí', 'sí', 'p'), ('🏠', 'Los países pueden juzgarlos en sus tribunales', 'sí', 'sí', 'p')]),
   ('Crimen de lesa humanidad', 'Acto muy grave, como asesinato o tortura, cometido como parte de un ataque generalizado contra civiles.'),
   'La Corte Internacional de Justicia, creada en 1945, resuelve controversias entre Estados y responde consultas de órganos de la ONU. La Corte Penal Internacional, en funciones desde 2002 por el Estatuto de Roma, juzga a personas acusadas de genocidio, crímenes de guerra, crímenes de lesa humanidad y agresión. Actúa cuando los países no pueden o no quieren investigar de verdad, y no todos aceptaron su competencia.',
   ['Una juzga Estados y otra personas.', 'La penal interviene como complemento.', 'No todos los países la aceptan.']),
 T('Hasta dónde llega un fallo',
   balanza('¿Conviene que un tribunal internacional pueda revisar lo decidido en un país?', [('Protege cuando la justicia local no respondió', 'favor', 2), ('Fija criterios que sirven a otros casos', 'favor', 1), ('Algunos lo ven como una intromisión externa', 'contra', 1), ('Sin voluntad del gobierno el fallo puede incumplirse', 'contra', 2)]),
   balanza_x('¿Conviene que las personas puedan presentar su caso sin un intermediario ante el tribunal?', [('Tienen acceso más directo a la justicia', 'favor', 2), ('Se escuchan sus argumentos con voz propia', 'favor', 1), ('El tribunal podría quedar desbordado de casos', 'contra', 2), ('Sin asesoramiento es difícil cumplir los requisitos', 'contra', 1)]),
   ('Competencia', 'Permiso que tiene un tribunal para conocer un caso según el tema, las partes, el lugar y la fecha.'),
   'Un tribunal internacional no puede intervenir en cualquier asunto. Necesita que el Estado haya aceptado su competencia y que el caso trate derechos protegidos, ocurra dentro de su alcance y cumpla los requisitos. Tampoco cuenta con una policía propia para imponer sus sentencias. Por eso el cumplimiento se apoya en los compromisos asumidos, el seguimiento del tribunal, la presión diplomática y la atención pública.',
   ['Hace falta aceptar la competencia.', 'No tiene policía propia.', 'El seguimiento sostiene el cumplimiento.'])],
 'recuerda': [
  R('Competencia contenciosa', 'Facultad de un tribunal para resolver casos concretos entre partes enfrentadas.', 'Un caso contra un Estado.'),
  R('Genocidio', 'Actos cometidos para destruir un grupo nacional, étnico, racial o religioso.', 'Está prohibido siempre.'),
  R('Subsidiaridad', 'Regla según la cual lo internacional actúa solo si fallan las vías nacionales.', 'Primero el juez local.'),
  R('Cumplimiento', 'Realización efectiva de lo que una sentencia ordena hacer o dejar de hacer.', 'Pagar y reformar.')]}

L6['4'] = {'temas': [
 NP(T('Quiénes defienden derechos',
   NE(tabla('Distintos actores', ['Actor', 'Qué hace', 'Ejemplo'], [['Organismo civil', 'investiga y litiga', 'CELS'], ['Movimiento social', 'acompaña víctimas', 'Servicio Paz y Justicia'], ['Organismo estatal', 'controla derechos', 'Defensoría de la niñez'], ['Red internacional', 'informa al mundo', 'Amnistía Internacional']], 'Cada actor aporta algo distinto y ninguno reemplaza a la justicia.'),
      items=[{'nombre': 'Distintos actores', 'cols': ['Actor', 'Qué hace', 'Ejemplo'], 'filas': [['Red internacional', 'informa y hace campañas', 'Amnistía Internacional'], ['Organismo de investigación', 'documenta abusos', 'Human Rights Watch'], ['Ayuda humanitaria', 'protege en conflictos', 'Cruz Roja'], ['Institución estatal', 'controla derechos', 'defensorías']], 'cierre': 'Cada actor aporta algo distinto y ninguno reemplaza a la justicia.'}]),
   unir('Uní cada actor con su manera de ayudar.', [('Un abogado de una organización', 'representa a la víctima en un reclamo'), ('Una periodista', 'difunde hechos comprobados'), ('Una vecina organizada', 'reúne testimonios del barrio')]),
   ('Defensor de derechos humanos', 'Persona que, sola o con otras, actúa de manera pacífica para promover y proteger los derechos humanos.'),
   'Los derechos no se sostienen solo con tratados y tribunales. En Argentina, el Servicio Paz y Justicia, cuyo referente Adolfo Pérez Esquivel recibió el premio Nobel de la Paz en 1980, y el Centro de Estudios Legales y Sociales mostraron el peso de la sociedad civil. En 1998 la ONU aprobó una declaración que reconoce el derecho de toda persona a defender los derechos humanos sin ser perseguida.',
   ['La sociedad civil cumple un papel clave.', 'Defender derechos es un derecho.', 'Hay actores estatales y no estatales.']),
   'Los derechos no se sostienen solo con tratados y tribunales. Organizaciones como Amnistía Internacional, nacida en 1961, o la Cruz Roja, fundada en 1863 para asistir a víctimas de conflictos, muestran el peso de la sociedad civil. También actúan vecinos, periodistas y abogados. En 1998 la ONU aprobó una declaración que reconoce el derecho de toda persona a defender los derechos humanos sin ser perseguida.'),
 T('Documentar con cuidado',
   reco('Un informe sobre agua contaminada en una escuela', 'El informe', ('Aviso', '🚰', 'las familias cuentan que varios chicos se enferman', 'una sospecha'), ('Registro', '📝', 'se guardan testimonios con fecha y permiso', 'documentado'), ('Análisis', '🧪', 'un laboratorio examina muestras del agua', 'comprobado'), ('Reclamo', '📨', 'se presenta el informe a las autoridades y a un relator', 'en trámite')),
   eleg('Elegí la respuesta que corresponde.', [('¿Qué se hace antes de publicar un testimonio?', ['Pedir consentimiento y cuidar la identidad', 'Cambiar lo que dijo la persona', 'Publicar su domicilio'], 'La seguridad va primero.'), ('¿Qué vuelve más confiable un informe?', ['Varias fuentes que se pueden comprobar', 'Un rumor repetido muchas veces', 'Un título escandaloso'], 'Importan las pruebas.'), ('¿Qué es un relator especial de la ONU?', ['Un experto que estudia un tema o un país', 'Un juez que dicta condenas', 'Un jefe de la policía'], 'Informa y recomienda.')]),
   ('Relator especial', 'Experto independiente que la ONU nombra para investigar e informar sobre un tema o país determinado.'),
   'Un reclamo sobre derechos necesita pruebas. Conviene anotar quién vio qué, cuándo y dónde, separar lo observado de lo supuesto y conservar documentos originales. También hay que proteger a quien cuenta: pedir permiso, explicar para qué se usará el relato y ocultar datos si existe riesgo. Los relatores de la ONU pueden recibir información, enviar comunicaciones a los gobiernos y publicar informes.',
   ['Las pruebas se comprueban.', 'Quien testimonia necesita protección.', 'Los relatores reciben información.']),
 T('Informar sin exagerar',
   marcar('Dos comunicados de una organización', ('Primer comunicado', '{{Todos saben lo que pasó|sin fuente}} y {{los culpables son obvios|condena sin prueba}}.', 'No permite verificar nada de lo que sostiene.'), ('Segundo comunicado', '{{Reunimos 18 testimonios|fuentes}} y {{pedimos una investigación independiente|pedido concreto}}.', 'Muestra la base de sus datos y lo que solicita.')),
   mx('Tocá las acciones de una organización que trabaja de manera responsable.', '[[Verifica los hechos con más de una fuente|1]] [[Inventa cifras para llamar la atención|0]] [[Corrige en público un error propio|1]] [[Expone a un testigo sin avisarle|0]] [[Explica cómo obtuvo sus datos|1]]'),
   ('Sociedad civil', 'Conjunto de organizaciones y grupos que la población forma fuera del gobierno para actuar en lo público.'),
   'Las organizaciones de derechos humanos ganan influencia cuando su información es seria. Pueden acompañar víctimas, litigar, capacitar, proponer leyes y aportar informes a los comités. A veces trabajan junto al Estado y otras veces lo critican. En muchos lugares quienes defienden derechos, especialmente los ambientales y territoriales, sufren amenazas. Protegerlos forma parte de las obligaciones de cada país.',
   ['La credibilidad se construye.', 'Las funciones son variadas.', 'Los defensores necesitan protección.'])],
 'recuerda': [
  R('Organización civil', 'Grupo formado por personas, fuera del gobierno, para lograr un fin común.', 'Una red de vecinos.'),
  R('Testimonio', 'Relato de una persona sobre hechos que vivió, vio o conoció directamente.', 'Con fecha y permiso.'),
  R('Incidencia', 'Acción organizada para influir en decisiones, leyes o políticas de las autoridades.', 'Presentar un informe.'),
  R('Represalia', 'Daño o amenaza que alguien sufre como castigo por haber reclamado.', 'Despedir a un testigo.')]}

ACT6 = {
'1': [
 CLA('[[esquema]] Clasificá cada afirmación sobre el sistema universal.', ['Declaración', 'Comité'], [('enumera derechos de todas las personas', 0), ('examina informes de los Estados', 1), ('fue aprobada en 1948', 0), ('está formado por expertos independientes', 1)], 'Uno es un texto y el otro un órgano.'),
 MC('[[comparar]] ¿Qué frase describe mejor una ratificación?', ['A: | «Una opinión sin | compromiso.»', 'B: | «Aceptar quedar | obligado.»', 'C: | «Abandonar un | tratado.»'], 'B: | «Aceptar quedar | obligado.»', 'El Estado se compromete.', 'analizar'),
 FB('La Declaración Universal de Derechos Humanos fue aprobada en el año ___.', ['1948', 'mil novecientos cuarenta y ocho'], 'Pocos años después de la guerra.'),
 KWIA('Alguien dice que los derechos humanos son un asunto interno de cada gobierno. Respondele.', 'Desde 1945 los Estados asumieron compromisos internacionales, porque un gobierno puede ser quien viola derechos, y existen órganos que examinan su conducta.', 'Se valora que mencione compromisos y control internacional.')],
'2': [
 ORD('[[etapas]] Ordená lo que hace una persona antes de llegar al sistema regional.', ['Sufre la violación de un derecho', 'Reclama ante los jueces de su país', 'No obtiene respuesta suficiente', 'Presenta su petición internacional'], 'Primero las vías internas.'),
 UNI('[[causas]] Uní cada límite de un sistema regional con su consecuencia.', [('Un país no acepta la corte', 'sus casos no llegan a sentencia'), ('Faltan fondos', 'los trámites se demoran'), ('El gobierno incumple', 'la víctima sigue sin reparación')], 'La protección depende de condiciones.'),
 MC('Una persona presenta su caso ante la Comisión Interamericana. ¿Qué está presentando?', ['Una petición', 'Un decreto', 'Un voto'], 'Una petición', 'Así empieza el trámite.'),
 TF('Los sistemas regionales reemplazan a los jueces de cada país.', 'Falso', 'Los complementan.')],
'3': [
 TAP('[[error]] Tocá la anotación equivocada sobre la Corte Penal Internacional.', ['Juzga a personas acusadas.', 'Resuelve disputas de límites entre países.', 'Trata crímenes muy graves.'], 1, 'Eso corresponde a otra corte.'),
 CLA('[[esquema]] Ubicá cada asunto en la corte que corresponde.', ['Entre Estados', 'Contra personas'], [('dos países discuten una frontera', 0), ('un jefe militar es acusado de genocidio', 1), ('un país reclama por un tratado incumplido', 0), ('un comandante es juzgado por crímenes de guerra', 1)], 'Mirá quiénes son parte.'),
 MC('Un Estado no aceptó la competencia de un tribunal. ¿Qué ocurre en general?', ['El tribunal no puede juzgar ese caso', 'El tribunal lo juzga igual siempre', 'El Estado deja de existir'], 'El tribunal no puede juzgar ese caso', 'La competencia se acepta.'),
 FB('La decisión final con la que un tribunal resuelve un caso es la ___.', ['sentencia', 'la sentencia'], 'Se fundamenta con razones.')],
'4': [
 MC('[[comparar]] ¿Qué informe es más confiable?', ['A: | «Me contaron que | pasó algo.»', 'B: | «Hay testimonios, | fechas y pruebas.»', 'C: | «Es evidente para | todo el mundo.»'], 'B: | «Hay testimonios, | fechas y pruebas.»', 'Se puede verificar.', 'analizar'),
 UNI('[[causas]] Uní cada acción de una organización con su efecto.', [('Acompañar a una víctima', 'no enfrenta sola el reclamo'), ('Publicar un informe', 'el problema se conoce'), ('Proponer una ley', 'puede prevenir nuevos casos')], 'Cada acción aporta algo.'),
 ORD('[[etapas]] Ordená cómo se arma un informe serio.', ['Recibir el aviso', 'Reunir testimonios y documentos', 'Comprobar los datos', 'Publicar y presentar el reclamo'], 'Comprobar va antes de publicar.'),
 KWIA('Imaginá que en tu escuela se vulnera un derecho. Proponé cómo lo documentarías.', 'Anotaría fechas y hechos observados, pediría permiso para registrar testimonios, cuidaría las identidades y llevaría la información a un adulto responsable.', 'Se valora que incluya pruebas y cuidado de las personas.')],
'5': [
 escape(MC('Relámpago. ¿Qué corte juzga a personas por genocidio?', ['Penal Internacional', 'De cuentas', 'Electoral'], 'Penal Internacional', 'Tiene sede en La Haya.')),
 MEM('Relámpago. Uní cada palabra con su pista.', [('Tratado', 'obliga'), ('Comité', 'expertos'), ('Relator', 'informa'), ('Petición', 'denuncia')], 'Vocabulario internacional.'),
 sopa(['PACTO', 'CORTE', 'FALLO', 'INFORME', 'DERECHO', 'VICTIMA'], 'Encontrá seis palabras de la misión.', 'Derechos humanos.'),
 TF('Relámpago. Solo los gobiernos pueden defender los derechos humanos.', 'Falso', 'Toda persona puede hacerlo.', 'error')]}

EX6 = [
 [1, MC('¿Qué órgano está formado por expertos que vigilan un tratado?', ['Un comité', 'Un ejército', 'Un partido'], 'Un comité', 'Examina informes.')],
 [1, FB('El acto por el que un Estado confirma que un tratado lo obliga es la ___.', ['ratificación', 'ratificacion', 'la ratificación'], 'Es un paso formal.')],
 [1, CLA('Separá declaraciones de tratados.', ['Declaración', 'Tratado'], [('Declaración Universal', 0), ('Pacto de Derechos Económicos', 1), ('proclama de principios sin ratificación', 0), ('convención ratificada por un país', 1)], 'Uno crea obligaciones.')],
 [2, SA('Antes de acudir a una instancia internacional hay que intentar las vías del propio país. ¿Cómo se llama ese requisito?', ['agotamiento de recursos', 'agotamiento de los recursos internos', 'agotar los recursos', 'agotamiento de recursos internos'], 'Primero actúa el Estado.')],
 [2, UNI('Uní cada sistema con su órgano.', [('interamericano', 'Comisión y Corte en América'), ('europeo', 'Tribunal de Estrasburgo'), ('africano', 'Corte de Arusha')], 'Cada región tiene el suyo.')],
 [2, TF('La Comisión Interamericana puede hacer recomendaciones a los Estados.', 'Verdadero', 'Es una de sus funciones.')],
 [3, MC('Dos países discuten a quién pertenece una isla. ¿Qué tribunal puede tratarlo?', ['La Corte Internacional de Justicia', 'La Corte Penal Internacional', 'Un comité escolar'], 'La Corte Internacional de Justicia', 'Es una disputa entre Estados.')],
 [3, ORD('Ordená el camino de un caso internacional.', ['Se presenta', 'Se prueba', 'Se decide', 'Se supervisa'], 'La supervisión va al final.')],
 [3, CLA('Separá lo que fortalece un fallo de lo que lo debilita.', ['Fortalece', 'Debilita'], [('seguimiento del tribunal', 0), ('gobierno que lo ignora', 1), ('atención pública', 0), ('falta de fondos para reparar', 1)], 'Cumplir es el desafío.')],
 [4, MC('Una persona reúne pruebas de forma pacífica para proteger derechos de otros. ¿Cómo se la llama?', ['Defensora de derechos humanos', 'Jueza encargada del fallo', 'Testigo que inventa hechos'], 'Defensora de derechos humanos', 'Actúa sin violencia.')],
 [4, FB('El daño que sufre alguien como castigo por reclamar es una ___.', ['represalia', 'una represalia'], 'El Estado debe evitarla.')],
 [4, UNI('Uní cada cuidado con su motivo.', [('pedir permiso', 'respetar la decisión de quien cuenta'), ('ocultar datos', 'evitar represalias'), ('comprobar fuentes', 'no difundir errores')], 'Documentar exige cuidado.')]]

CAR6 = {
'1': car(['Un país firmó un tratado de derechos humanos pero no cambió ninguna ley. Explicá qué le preguntaría un comité.', 'Buscá en la Declaración Universal un derecho que uses en un día común y explicá en qué momento.', 'Compará una declaración con un tratado: nombrá una semejanza y una diferencia entre los dos textos.', 'Un gobierno dice que no le importa lo que opinen los expertos internacionales. Explicá por qué sus compromisos siguen vigentes.'],
   ['Le preguntaría qué medidas tomó para cumplir, qué obstáculos tiene, qué datos puede mostrar y en qué plazos.', 'La respuesta debe nombrar un derecho, como la educación, y relacionarlo con una situación concreta propia.', 'Ambos reconocen derechos; el tratado crea obligaciones para quien lo ratifica y la declaración expresa principios.', 'Porque al ratificar aceptó obligaciones que no dependen del gusto del gobierno de turno.']),
'2': car(['Una persona perdió un juicio en su país y cree que se violó su derecho. Explicá qué debería revisar antes de ir a la Comisión.', 'Ubicá en un mapa las sedes de los tres tribunales regionales y anotá a qué continente sirve cada una.', 'Compará el sistema universal con uno regional: decí qué tienen en común y qué ofrece cada uno.', 'Una región no tiene tribunal propio de derechos humanos. Explicá qué otras vías les quedan a sus habitantes.'],
   ['Si agotó los recursos internos, si el caso trata un derecho protegido, si está dentro del plazo y qué pruebas tiene.', 'Estrasburgo para Europa, San José para América y Arusha para África, con su ubicación señalada.', 'Los dos protegen derechos; el universal abarca al mundo y el regional conoce mejor su contexto.', 'Los jueces nacionales, los comités y relatores de la ONU, las organizaciones civiles y la presión pública.']),
'3': car(['Un tribunal internacional ordena reformar una ley y el gobierno demora. Explicá qué pueden hacer las víctimas y la sociedad.', 'Buscá una noticia sobre una corte internacional y anotá si el acusado es un Estado o una persona.', 'Compará la Corte Internacional de Justicia con la Corte Penal Internacional usando un ejemplo para cada una.', 'Un grupo afirma que estos tribunales quitan independencia a los países. Explicá tu postura con un argumento y una objeción.'],
   ['Informar al tribunal que supervisa, difundir el incumplimiento, pedir apoyo a organizaciones y exigir plazos.', 'La respuesta debe nombrar la corte, la parte acusada y explicar por qué es Estado o persona.', 'La primera resuelve disputas entre países, como una frontera; la segunda juzga personas por crímenes graves.', 'Los países aceptan libremente su competencia y ganan protección; la objeción es que pierden la última palabra.']),
'4': car(['Una organización quiere denunciar que una comunidad no tiene agua segura. Explicá qué pruebas reuniría y a quién acudiría.', 'Entrevistá a una persona adulta que haya participado en una organización y anotá qué derecho ayudaba a defender.', 'Compará el trabajo de una organización civil con el de un tribunal: nombrá dos diferencias y cómo se complementan.', 'Una periodista recibe amenazas por publicar abusos comprobados. Explicá por qué protegerla importa para toda la comunidad.'],
   ['Análisis del agua, testimonios con permiso y fotos fechadas; acudiría a autoridades, defensorías y relatores.', 'La respuesta debe contar qué organización era, qué hacía esa persona y qué derecho defendía.', 'La organización investiga y acompaña sin dictar fallos; el tribunal decide y obliga; una aporta pruebas al otro.', 'Porque sin ella los abusos quedarían ocultos y otras personas tendrían miedo de contar lo que pasa.'])}
CAR6_ALT = dict(CAR6)

# ---- las dos versiones ----
import sys, copy, json
sys.path.insert(0, 'tools'); sys.path.insert(0, 'tools/interactiva')
from neutro import convertir, argentino
from armar import _etiquetar
RUTA6 = 'contenido/ciudadania-2/mision-6/mision-6.json'
TIT6 = {'1': 'El sistema universal: la ONU y sus comités', '2': 'Sistemas regionales de protección', '3': 'Cortes y tribunales internacionales', '4': 'Defensores y organizaciones de derechos humanos'}
base = ajustes(argentino(ACT6), argentino(EX6), CAR6, 'Nivel jefe: derechos humanos')
def _aj(M):
    base(M)
    M['actualizar_preguntas'] = True
    A = {'niveles': {n: {'leccion': convertir(copy.deepcopy(L6[n]))} for n in L6}, 'act': convertir(copy.deepcopy(ACT6)), 'examen': convertir(copy.deepcopy(EX6))}
    for n, fn in CAR6_ALT.items(): fn(A['niveles'][n])
    A['niveles'] = convertir(A['niveles'])
    _etiquetar(A)
    A.update({'titulo': 'Organismos internacionales de derechos humanos', 'lecciones': TIT6, 'practica': 'Actividades generales', 'examen_titulo': 'Nivel jefe: derechos humanos'})
    M['alternativa'] = A
guardar(RUTA6, argentino(L6), ajustes=_aj)
