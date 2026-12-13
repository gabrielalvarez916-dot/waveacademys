# -*- coding: utf-8 -*-
# Historia I (Avanzado, Año 2) · Misiones 3 y 4: lección interactiva (reemplaza al PDF), 4 actividades por nivel, 4 generales, examen y carpeta nueva.
# Escrito en sesión. La carpeta se reescribe (consignas para hacer en papel, sin referirse al PDF).
import sys, random
sys.path.insert(0, 'tools/interactiva'); from armar import *

AZ = random.Random(5334)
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
# ===== MISIÓN 3 · REFORMA PROTESTANTE Y REACCIÓN CATÓLICA
L1 = {}
L1['1'] = {'temas': [
 T('Por qué la protesta llegó tan lejos',
   causas('La difusión de Lutero', [('La imprenta copiaba sus escritos en pocos días', 'tecnológica'), ('Varios príncipes querían depender menos de Roma', 'política'), ('Muchos alemanes estaban cansados de enviar dinero afuera', 'económica'), ('Escribía en una lengua que la gente entendía', 'social')], ['Apoyos fuertes', 'Iglesias nuevas', 'Europa dividida']),
   clas('Ubicá cada ayuda según de quién o de qué venía.', ['Técnica', 'Política'], [['Prensas que reimprimen sus folletos', 0], ['Un príncipe que lo esconde en su castillo', 1], ['Grabados baratos con dibujos y textos', 0], ['Ciudades que adoptan sus reformas por decreto', 1]]),
   ('Reforma protestante', 'Movimiento religioso del siglo XVI que cuestionó a la Iglesia de Roma y terminó formando iglesias separadas de ella.'),
   'Antes de Lutero ya hubo quienes reclamaron cambios, como Juan Hus, que fue condenado y ejecutado en 1415. La diferencia estuvo en el momento. Un siglo después había imprentas capaces de repetir un folleto miles de veces y gobernantes dispuestos a proteger al autor. Por eso una discusión entre estudiosos se convirtió en un asunto de toda Europa.',
   ['Hubo críticas anteriores.', 'La imprenta aceleró las ideas.', 'Los príncipes dieron protección.']),
 T('El camino de una indulgencia',
   reco('La campaña de un predicador', 'El fiel', ('Anuncio', '📣', 'un predicador llega al pueblo y anuncia el perdón de las penas', 'un oyente'), ('Pago', '🪙', 'los vecinos entregan monedas según sus posibilidades', 'un donante'), ('Constancia', '📄', 'reciben un documento que certifica la indulgencia obtenida', 'alguien con papel'), ('Envío', '🏛️', 'parte del dinero viaja a Roma para obras como la basílica de San Pedro', 'un aportante')),
   orden('Ordená lo que ocurría en una campaña de indulgencias.', ['El predicador anuncia el perdón en la plaza', 'Los vecinos entregan sus monedas', 'Cada uno recibe una constancia escrita', 'Parte de lo reunido se envía a Roma']),
   ('Tesis', 'Afirmación que una persona presenta para que se discuta, ofreciendo razones a favor y aceptando que otros las rebatan.'),
   'En 1517 se predicaba en tierras alemanas una campaña para juntar fondos, en buena parte destinados a la basílica de San Pedro. Algunos fieles creían que con el pago quedaban libres de toda pena y ya no necesitaban arrepentirse. A Lutero, que era monje y profesor de teología, esa idea le pareció gravísima y decidió abrir el debate.',
   ['Se entregaba dinero.', 'Se recibía una constancia.', 'Parte iba a Roma.']),
 T('La cristiandad antes y después',
   periodos('Occidente hacia 1500', 'Occidente hacia 1600', [('⛪', 'Iglesias', 'una sola iglesia reconocida en occidente', 'varias iglesias enfrentadas entre sí', 'c'), ('📖', 'Lengua', 'la Biblia se lee casi siempre en latín', 'hay traducciones a varias lenguas', 'c'), ('✝️', 'Fe', 'la sociedad es cristiana', 'la sociedad sigue siendo cristiana', 'p'), ('👑', 'Poder', 'reyes y religión muy unidos', 'reyes y religión muy unidos', 'p')]),
   periodos_x('Antes de 1517', 'Después de 1555', [('🏛️', 'Autoridad religiosa', 'el papa en todo occidente', 'el papa solo en tierras católicas', 'c'), ('🗺️', 'Mapa religioso', 'bastante uniforme', 'dividido por regiones', 'c'), ('🌾', 'Trabajo', 'la mayoría vive del campo', 'la mayoría vive del campo', 'p'), ('👨‍👩‍👧', 'Desigualdad', 'sociedad jerárquica', 'sociedad jerárquica', 'p')]),
   ('Cisma', 'Separación de un grupo dentro de una comunidad religiosa que deja de reconocer la autoridad que antes aceptaba.'),
   'La ruptura no borró el cristianismo ni cambió de golpe la vida de todos. Las personas siguieron trabajando la tierra, obedeciendo a sus señores y celebrando fiestas. Lo que sí cambió fue que ya no había una única autoridad religiosa en el oeste de Europa. Elegir una iglesia pasó a ser también una decisión política de cada territorio.',
   ['Se rompió la unidad.', 'Creció la lectura en lenguas propias.', 'Muchas jerarquías continuaron.'])],
 'recuerda': [
  R('Indulgencia', 'Perdón de penas por los pecados que la Iglesia concedía y que llegó a ofrecerse por dinero.', 'La campaña de 1517.'),
  R('Excomunión', 'Castigo que expulsa a una persona de la comunidad de la Iglesia y de sus sacramentos.', 'La sanción a Lutero.'),
  R('Reforma protestante', 'Movimiento que cuestionó a la Iglesia de Roma y formó iglesias separadas de ella.', 'Las comunidades luteranas.'),
  R('Tesis', 'Afirmación que se presenta para ser discutida con razones a favor y en contra.', 'Los noventa y cinco puntos.')]}
L1['2'] = {'temas': [
 T('Otros focos de la reforma',
   tabla('Tres lugares y sus cambios', ['Lugar', 'Referente', 'Rasgo'], [['Zúrich', 'Ulrico Zuinglio', 'quitó imágenes y simplificó el culto'], ['Escocia', 'John Knox', 'iglesia gobernada por pastores y ancianos'], ['Comunidades anabautistas', 'Menno Simons, entre otros', 'bautismo de adultos y rechazo de las armas']], 'Cada grupo organizó su iglesia de una manera propia.'),
   unir('Uní cada referente con su aporte.', [('Zuinglio', 'reforma en Zúrich'), ('Knox', 'reforma en Escocia'), ('Menno Simons', 'guía de anabautistas'), ('Calvino', 'gobierno religioso en Ginebra')]),
   ('Protestantismo', 'Conjunto de iglesias nacidas de la Reforma que no reconocen al papa y dan un lugar central a la Biblia.'),
   'La reforma no tuvo un solo jefe. En Zúrich, Zuinglio predicó desde 1519 y discutió con Lutero sobre el sentido de la comunión. En Escocia, Knox llevó las ideas que había conocido en Ginebra. Los anabautistas fueron perseguidos tanto por católicos como por otros protestantes, porque su manera de vivir la fe ponía en duda el orden establecido.',
   ['Hubo varios líderes.', 'Discutían entre ellos.', 'Algunos fueron muy perseguidos.']),
 T('Hechos para ubicar',
   linea(('Acta de Supremacía en Inglaterra', 1534, '👑'), ('Calvino publica su Institución', 1536, '📘'), ('Calvino se instala en Ginebra', 1541, '🏙️'), ('El Parlamento escocés adopta la Reforma', 1560, '🏴')),
   eleg('Elegí la respuesta correcta.', [('El Acta de Supremacía es de 1534. ¿A qué siglo corresponde?', ['XVI', 'XV', 'XVII'], 'Del 1501 al 1600 es el siglo XVI.'), ('Calvino publicó su obra en 1536 y se instaló en Ginebra en 1541. ¿Cuántos años pasaron?', ['5 años', '15 años', '3 años'], 'Restá 1536 a 1541.'), ('¿Qué ocurrió primero?', ['La ruptura del rey inglés con Roma', 'La adopción de la Reforma en Escocia', 'La instalación definitiva de Calvino en Ginebra'], '1534 es la fecha más antigua.')]),
   ('Acta de Supremacía', 'Ley aprobada por el Parlamento inglés en 1534 que reconoció al rey como máxima autoridad de la iglesia.'),
   'En pocos años el mapa religioso cambió en varios países a la vez. En Inglaterra la decisión vino desde la corona y siguió con idas y vueltas: María I volvió por un tiempo al catolicismo y luego Isabel I restableció la iglesia anglicana. En Escocia la reforma avanzó enfrentada a sus reyes, apoyada por parte de la nobleza.',
   ['Todo ocurrió en pocas décadas.', 'La corona pesó en Inglaterra.', 'Hubo avances y retrocesos.']),
 T('Cómo se transformaba un templo',
   marcar('Cambios dentro de la iglesia', ('Un templo calvinista', 'En muchos templos {{se retiraron las imágenes|qué se sacó}}, {{el púlpito ocupó un lugar central|qué se destacó}} y {{la comunidad cantaba salmos|cómo participaba}}.', 'El edificio mostraba la importancia dada a la palabra predicada.'), ('Un templo católico renovado', 'Se levantaron {{altares muy decorados|qué se realzó}}, {{pinturas de santos y de María|qué se veneraba}} y {{confesionarios de madera|qué sacramento se impulsó}}.', 'El arte buscaba enseñar y conmover a quienes entraban.')),
   mx('Tocá los rasgos frecuentes de un templo calvinista.', '[[Paredes sin imágenes de santos|1]] [[Sermón como momento central|1]] [[Altares cubiertos de estatuas|0]] [[Canto de salmos en lengua propia|1]] [[Culto a las reliquias|0]]'),
   ('Sermón', 'Discurso que un pastor o sacerdote dirige a la comunidad para explicar un texto religioso y orientar la conducta.'),
   'Las diferencias de creencias se veían en los edificios. Muchos calvinistas pensaban que las imágenes distraían de Dios o podían volverse objetos de adoración, y algunos grupos llegaron a romperlas. La Iglesia católica, en cambio, defendió su valor para enseñar a quienes no leían. Por eso un templo puede usarse como fuente para estudiar ideas religiosas.',
   ['El espacio expresa creencias.', 'Las imágenes fueron discutidas.', 'Un edificio también es fuente.'])],
 'recuerda': [
  R('Predestinación', 'Creencia de que Dios ya decidió desde siempre quiénes se salvarán y quiénes no.', 'La enseñanza de Calvino.'),
  R('Anglicanismo', 'Iglesia nacida en Inglaterra que reconoce al monarca como su máxima autoridad de gobierno.', 'La iglesia de Isabel I.'),
  R('Anabautistas', 'Grupos que bautizaban a personas adultas porque entendían la fe como una decisión consciente.', 'Las comunidades de Menno.'),
  R('Sermón', 'Discurso dirigido a la comunidad para explicar un texto religioso y orientar la conducta.', 'La prédica del domingo.')]}
L1['3'] = {'temas': [
 T('El recorrido de una decisión en Trento',
   reco('Del concilio a la parroquia', 'La norma', ('Convocatoria', '📨', 'el papa llama a obispos y teólogos a reunirse en Trento', 'un pedido'), ('Debate', '🗣️', 'se discuten doctrinas y abusos durante varias sesiones', 'una propuesta'), ('Decreto', '📜', 'se aprueba por escrito lo que se debe creer y corregir', 'un decreto'), ('Aplicación', '🏫', 'los obispos abren seminarios y controlan sus parroquias', 'una práctica')),
   orden('Ordená cómo una reforma de Trento llegaba a la gente.', ['El papa convoca a los obispos', 'Se debaten los problemas en sesiones', 'Se aprueba un decreto escrito', 'Cada obispo lo aplica en su diócesis']),
   ('Concilio', 'Reunión de obispos y otras autoridades de la Iglesia para discutir y resolver asuntos de doctrina y de organización.'),
   'El concilio no solo respondió a los protestantes. También intentó corregir problemas que muchos católicos señalaban desde hacía tiempo. Prohibió la venta de indulgencias, exigió que los obispos vivieran en sus diócesis y ordenó preparar mejor a los sacerdotes. Sus decisiones guiaron a la Iglesia católica durante varios siglos, aunque aplicarlas llevó mucho tiempo.',
   ['Corrigió abusos internos.', 'Fijó la doctrina católica.', 'Se aplicó lentamente.']),
 T('Las guerras de religión en Francia',
   causas('Guerras en Francia', [('Grandes familias nobles competían por influir en la corona', 'política'), ('Católicos y hugonotes se consideraban mutuamente un peligro', 'social'), ('El reino arrastraba deudas y cargas pesadas', 'económica')], ['Matanzas', 'Reino debilitado', 'Edicto de tolerancia']),
   bcomp('Completá con la palabra que corresponde.', 'Los calvinistas franceses recibían el nombre de [[hugonotes]].', 'En 1572 ocurrió en París la matanza de San [[Bartolomé]].', 'En 1598 el rey firmó el Edicto de [[Nantes]].'),
   ('Hugonotes', 'Nombre que se dio a los protestantes franceses, en su mayoría seguidores de las ideas religiosas de Calvino.'),
   'Entre 1562 y 1598 Francia vivió una serie de guerras. La fe se mezclaba con la lucha entre familias poderosas por el control del reino. En 1572 miles de hugonotes fueron asesinados en París y otras ciudades. Más tarde Enrique IV, que había sido protestante y se hizo católico, les permitió practicar su religión en ciertos lugares.',
   ['Se mezclaron fe y política.', 'Hubo matanzas de civiles.', 'Se llegó a una tolerancia limitada.']),
 T('Acuerdos y conflictos en el tiempo',
   linea(('Paz de Augsburgo', 1555, '🤝'), ('Matanza de San Bartolomé', 1572, '⚔️'), ('Edicto de Nantes', 1598, '📜'), ('Paz de Westfalia', 1648, '🕊️')),
   eleg('Elegí la opción que corresponde.', [('En 1555 se acordó que cada príncipe alemán decidiera la religión de su territorio. ¿Qué acuerdo fue?', ['Paz de Augsburgo', 'Paz de Westfalia', 'Edicto de Nantes'], 'Fue el acuerdo de Augsburgo.'), ('La Paz de Westfalia cerró la guerra de los Treinta Años. ¿En qué siglo se firmó?', ['XVII', 'XVI', 'XVIII'], 'El año 1648 pertenece al siglo XVII.'), ('El Edicto de Nantes daba cierta libertad a los hugonotes. ¿Qué pasó en 1685?', ['Un rey lo revocó', 'Se extendió a toda Europa', 'Lo firmó Lutero'], 'Luis XIV lo dejó sin efecto.')]),
   ('Tolerancia religiosa', 'Permiso para que quienes tienen una fe distinta de la oficial puedan practicarla, aunque sea con límites.'),
   'La paz de 1555 reconoció a católicos y luteranos, pero dejó afuera a los calvinistas. El problema volvió a estallar en 1618 con la guerra de los Treinta Años, que devastó buena parte de las tierras alemanas. Los tratados de 1648 ampliaron el reconocimiento. Con el tiempo, muchos gobiernos entendieron que no podían imponer una sola fe por las armas.',
   ['Los acuerdos fueron parciales.', 'La guerra siguió en el siglo XVII.', 'La tolerancia avanzó de a poco.'])],
 'recuerda': [
  R('Contrarreforma', 'Medidas con que la Iglesia católica corrigió abusos propios y enfrentó el avance protestante.', 'Los seminarios de Trento.'),
  R('Jesuitas', 'Orden religiosa católica dedicada a la enseñanza y a las misiones en varios continentes.', 'Los colegios de Ignacio.'),
  R('Hugonotes', 'Protestantes franceses, en su mayoría seguidores de las ideas religiosas de Calvino.', 'Los perseguidos de 1572.'),
  R('Tolerancia religiosa', 'Permiso para practicar una fe distinta de la oficial, aunque sea con límites.', 'El Edicto de Nantes.')]}
L1['4'] = {'temas': [
 T('Una vida registrada por la parroquia',
   reco('Un registro parroquial', 'El nombre', ('Nacimiento', '👶', 'la familia lleva al recién nacido a la iglesia para bautizarlo', 'un recién nacido'), ('Anotación', '✒️', 'el párroco escribe la fecha, los padres y los padrinos', 'una inscripción'), ('Archivo', '🗄️', 'el libro se guarda durante años en la parroquia', 'un dato guardado'), ('Investigación', '🔎', 'hoy quienes estudian historia leen el libro para conocer a la población', 'una pista')),
   clas('Ubicá qué dato puede salir de un registro parroquial.', ['Lo muestra', 'No lo muestra'], [['Cuántos bautismos hubo en un año', 0], ['Qué soñaba cada recién nacido', 1], ['Los nombres de padres y padrinos', 0], ['Lo que cada vecino pensaba en secreto', 1]]),
   ('Parroquia', 'Comunidad de fieles de una zona a cargo de un sacerdote, que también llevaba registros de la vida de sus habitantes.'),
   'En el siglo XVI las iglesias comenzaron a anotar de forma más ordenada bautismos, casamientos y entierros. Trento lo exigió a las parroquias católicas y varios países protestantes hicieron algo parecido. Esos libros servían para controlar quién pertenecía a la comunidad. Hoy permiten estudiar cuántas personas nacían, a qué edad se casaban y cómo las golpeaban las epidemias.',
   ['Se anotaban los momentos de la vida.', 'Servían para controlar.', 'Hoy son fuentes valiosas.']),
 T('¿Podían convivir dos religiones?',
   balanza('¿Convenía que un reino permitiera más de una religión?', [('Evitaba guerras y destierros', 'favor', 2), ('Permitía conservar artesanos y comerciantes', 'favor', 1), ('Muchos creían que dividía la lealtad al rey', 'contra', 1), ('Se temía que una fe quisiera imponerse a la otra', 'contra', 1)]),
   balanza_x('¿Convenía expulsar a quienes tenían otra fe?', [('Daba una apariencia de unidad al reino', 'favor', 1), ('El gobernante controlaba mejor la iglesia', 'favor', 1), ('Se perdían trabajadores y conocimientos', 'contra', 2), ('Familias enteras quedaban sin hogar', 'contra', 2)]),
   ('Exilio', 'Situación de quien debe dejar su tierra y vivir en otra porque allí corre peligro o se le prohíbe quedarse.'),
   'Para muchos gobernantes del siglo XVI, dos religiones en un mismo reino eran una amenaza. Por eso hubo expulsiones y huidas en distintas direcciones. Cuando Francia revocó el Edicto de Nantes, muchísimos hugonotes partieron hacia Inglaterra, los Países Bajos o Prusia, y llevaron con ellos sus oficios. Las sociedades que los recibieron se beneficiaron de sus saberes.',
   ['La unidad se consideraba necesaria.', 'Muchos debieron irse.', 'El exilio movió oficios.']),
 T('Disciplina en la vida diaria',
   tabla('Formas de control de la conducta', ['Institución', 'Dónde actuaba', 'Qué hacía'], [['Consistorio', 'ciudades calvinistas', 'citaba a quienes faltaban a las normas'], ['Inquisición', 'España e Italia, entre otros', 'investigaba y juzgaba ideas y prácticas'], ['Visita pastoral', 'diócesis y parroquias', 'revisaba la conducta de clérigos y fieles']], 'Católicos y protestantes buscaron ordenar las creencias y las costumbres.'),
   bcomp('Completá las frases sobre los controles.', 'En Ginebra las faltas se trataban ante un [[consistorio]].', 'El tribunal católico que perseguía las herejías era la [[Inquisición]].', 'Una idea que la Iglesia consideraba contraria a la fe se llamaba [[herejía]].'),
   ('Herejía', 'Creencia que una autoridad religiosa declara contraria a la doctrina aceptada y que por eso persigue o castiga.'),
   'Las nuevas y las viejas iglesias quisieron formar fieles que conocieran su doctrina y se comportaran según sus reglas. Para eso usaron catecismos, escuelas, sermones y también tribunales. La mayoría de la gente no discutía teología todos los días, pero sentía esos controles en las fiestas, el trabajo, el matrimonio y hasta en la forma de divertirse.',
   ['Hubo catecismos y escuelas.', 'Hubo tribunales y visitas.', 'Alcanzó la vida privada.'])],
 'recuerda': [
  R('Religión oficial', 'Fe que un gobernante reconoce como propia de su territorio y favorece sobre las demás.', 'La iglesia del príncipe.'),
  R('Parroquia', 'Comunidad de una zona a cargo de un sacerdote, que además llevaba registros.', 'Los libros de bautismos.'),
  R('Herejía', 'Creencia declarada contraria a la doctrina aceptada y por eso perseguida o castigada.', 'Un juicio inquisitorial.'),
  R('Exilio', 'Situación de quien deja su tierra porque allí corre peligro o no puede quedarse.', 'Los hugonotes en Prusia.')]}

ACT1 = {
'1': [
 CLA('[[esquema]] Clasificá cada motivo de apoyo a la Reforma en una ciudad alemana.', ['Religioso', 'Económico o político'], [('Deseo de escuchar el culto en alemán', 0), ('El concejo quiere administrar los bienes de la Iglesia', 1), ('Dudas sobre cómo se alcanza la salvación', 0), ('Un príncipe busca gobernar sin interferencias de Roma', 1)], 'La fe y los intereses se combinaban.'),
 MC('[[comparar]] ¿Quién explica mejor el éxito de Lutero?', ['A: | «Triunfó porque era | el único que protestó.»', 'B: | «Tenía ideas, imprenta | y protectores.»', 'C: | «Nadie se opuso | a sus escritos.»'], 'B: | «Tenía ideas, imprenta | y protectores.»', 'Une varias condiciones.', 'analizar'),
 FB('El emperador exigió a Lutero que se retractara en la ciudad de ___.', ['Worms'], 'Fue en 1521.'),
 KWIA('Un vecino de 1520 cree que pagando una indulgencia ya no necesita arrepentirse. Explicá qué le respondería Lutero.', 'Diría que el perdón no se compra, que la salvación depende de la fe y que hace falta arrepentimiento sincero.', 'Se valora que mencione la fe, el arrepentimiento y el rechazo a pagar por el perdón.')],
'2': [
 ORD('[[etapas]] Ordená cómo Enrique VIII llegó a encabezar la iglesia inglesa.', ['El rey quiere anular su matrimonio', 'El papa no concede la anulación', 'El Parlamento vota nuevas leyes', 'El rey dirige la iglesia del reino'], 'Cada paso abrió el siguiente.'),
 UNI('[[causas]] Uní cada idea religiosa con la práctica que produjo.', [('Las imágenes pueden distraer de Dios', 'Se retiran estatuas de los templos'), ('La fe debe ser una decisión consciente', 'Se bautiza a personas adultas'), ('Todos deben conocer la Biblia', 'Se promueve aprender a leer')], 'Las creencias cambiaban costumbres.'),
 MC('Una ciudad del siglo XVI es gobernada con consejos de pastores y ancianos que vigilan las costumbres. ¿A qué modelo se parece?', ['Al calvinista de Ginebra', 'Al imperio otomano', 'Al feudo de un noble'], 'Al calvinista de Ginebra', 'Calvino organizó así la iglesia.'),
 TF('Todos los grupos protestantes compartían exactamente las mismas creencias y ritos.', 'Falso', 'Discutían mucho entre sí.')],
'3': [
 TAP('[[error]] Tocá la anotación equivocada sobre el Concilio de Trento.', ['Se reunió en varias etapas entre 1545 y 1563.', 'Aprobó las ideas de Lutero sobre la salvación.', 'Ordenó formar sacerdotes en seminarios.'], 1, 'Las rechazó y reafirmó la doctrina católica.'),
 CLA('[[esquema]] Separá las medidas según su objetivo principal.', ['Reformar la propia Iglesia', 'Frenar a los protestantes'], [('abrir seminarios', 0), ('armar un índice de libros prohibidos', 1), ('obligar a los obispos a residir en su diócesis', 0), ('perseguir herejes con la Inquisición', 1)], 'La respuesta tuvo dos caras.'),
 MC('Un joven del siglo XVI quiere estudiar en un colegio de una orden nueva, obediente al papa. ¿Cuál es?', ['La Compañía de Jesús', 'La iglesia anglicana', 'Los anabautistas'], 'La Compañía de Jesús', 'Los jesuitas fundaron colegios.'),
 FB('El acuerdo de 1555 que dejó a cada príncipe elegir la religión de su territorio fue la paz de ___.', ['Augsburgo'], 'Reconoció a católicos y luteranos.')],
'4': [
 MC('[[comparar]] ¿Qué conclusión respeta mejor las pruebas sobre la libertad religiosa?', ['A: | «Desde 1517 cada uno | eligió sin problemas.»', 'B: | «Hubo acuerdos, pero | con muchos límites.»', 'C: | «Nunca existió ningún | acuerdo de paz.»'], 'B: | «Hubo acuerdos, pero | con muchos límites.»', 'Reconoce avances parciales.', 'analizar'),
 UNI('[[causas]] Uní cada situación con su consecuencia probable.', [('Un rey revoca un permiso de culto', 'Muchas familias se exilian'), ('Las parroquias anotan bautismos', 'Hoy se puede estudiar la población'), ('Un tribunal persigue herejías', 'La gente oculta sus ideas')], 'Las decisiones del poder dejaban huellas.'),
 ORD('[[etapas]] Ordená cómo investigar un juicio por herejía.', ['Formular una pregunta sobre el caso', 'Buscar las actas del tribunal', 'Tener en cuenta quién escribió y con qué fin', 'Redactar una conclusión prudente'], 'La fuente se lee con cuidado.'),
 KWIA('Un compañero dice que las guerras de religión fueron solamente por la fe. Respondele con un ejemplo que muestre otros intereses.', 'También pesó el poder: en Francia las familias nobles peleaban por influir en la corona y en Alemania los príncipes querían más autonomía.', 'Se valora que nombre un interés político o económico y lo apoye con un caso.')],
'5': [
 escape(MC('Relámpago. ¿Qué reunión de la Iglesia terminó en 1563?', ['El Concilio de Trento', 'La Dieta de Worms', 'La Paz de Westfalia'], 'El Concilio de Trento', 'Fue la gran respuesta católica.')),
 MEM('Relámpago. Uní cada persona con su lugar.', [('Lutero', 'Wittenberg'), ('Calvino', 'Ginebra'), ('Zuinglio', 'Zúrich'), ('Knox', 'Escocia')], 'Cada reforma tuvo su centro.'),
 sopa(['REFORMA', 'TRENTO', 'SERMON', 'TESIS', 'PAPA', 'EXILIO'], 'Encontrá seis palabras de la misión.', 'Reforma y Contrarreforma.'),
 TF('Relámpago. La imprenta casi no influyó en la difusión de la Reforma.', 'Falso', 'Multiplicó folletos y Biblias.', 'error')]}

EX1 = [
 [1, MC('Un profesor presenta afirmaciones para que otros las discutan. ¿Cómo se llaman?', ['Tesis', 'Indulgencias', 'Tributos'], 'Tesis', 'Se proponen para el debate.')],
 [1, CLA('Ubicá cada hecho respecto de 1517.', ['Antes', 'Después'], [('La condena de Juan Hus', 0), ('La excomunión de Lutero', 1), ('El Nuevo Testamento de Lutero en alemán', 1), ('Las primeras biblias de Gutenberg', 0)], 'El orden aclara los antecedentes.')],
 [1, FB('El castigo que expulsa a alguien de la Iglesia se llama ___.', ['excomunión', 'excomunion'], 'Lutero lo recibió en 1521.')],
 [2, UNI('Uní cada iglesia o grupo con su rasgo.', [('anglicanos', 'el monarca es la cabeza'), ('calvinistas', 'predestinación'), ('anabautistas', 'bautismo de adultos')], 'Cada uno se distinguía.')],
 [2, MC('¿Qué problema personal del rey desató la ruptura de Inglaterra con Roma?', ['La anulación de su matrimonio', 'Una deuda con Lutero', 'La falta de imprentas'], 'La anulación de su matrimonio', 'El papa no la concedió.')],
 [2, TF('El rey de Inglaterra rompió con Roma porque desde joven seguía las ideas de Calvino.', 'Falso', 'El motivo inicial fue político y familiar.')],
 [3, ORD('Ordená estos hechos del más antiguo al más reciente.', ['Aprobación de los jesuitas', 'Apertura del Concilio de Trento', 'Paz de Augsburgo', 'Paz de Westfalia'], 'De 1540 a 1648.')],
 [3, SA('¿Con qué nombre se conoce a los protestantes franceses?', ['hugonotes', 'los hugonotes'], 'Seguían sobre todo a Calvino.')],
 [3, MC('¿Qué sostuvo el Concilio de Trento sobre la autoridad religiosa?', ['Valen la Biblia y también la tradición', 'Vale únicamente lo que dice la Biblia', 'La decide cada príncipe en su reino'], 'Valen la Biblia y también la tradición', 'Fue una diferencia central.')],
 [4, UNI('Uní cada término con su significado.', [('herejía', 'creencia condenada'), ('parroquia', 'comunidad con un sacerdote'), ('exilio', 'vivir fuera de la propia tierra')], 'Vocabulario de la vida cotidiana.')],
 [4, FB('El tribunal católico que investigaba las creencias se llamaba la ___.', ['Inquisición', 'inquisicion'], 'Juzgaba herejías.')],
 [4, CLA('Separá lo que aumentaba el control de lo que daba más libertad.', ['Más control', 'Más libertad'], [('visitas de inspección a las parroquias', 0), ('un edicto que permite otro culto', 1), ('listas de libros prohibidos', 0), ('un acuerdo que reconoce otra iglesia', 1)], 'Hubo presiones en ambos sentidos.')]]

CAR1 = {
'1': car(['¿Qué fue la Reforma protestante y en qué siglo comenzó?', 'Escribí un anuncio breve de 1517 que convoque a discutir las indulgencias en una universidad alemana.', 'Dos vecinos de 1521 opinan distinto sobre Lutero. Escribí un argumento que podría dar cada uno.', 'Juan Hus reclamó cambios en 1415 y fue ejecutado; Lutero lo hizo en 1517 y sobrevivió. Explicá qué condiciones nuevas lo ayudaron.'],
   ['Fue un movimiento del siglo XVI que cuestionó a la Iglesia de Roma y creó iglesias separadas.', 'El anuncio debe presentar el tema, invitar al debate y señalar por qué el pago preocupaba.', 'Uno puede defender la unidad de la Iglesia; el otro, que el perdón no se compra.', 'La imprenta difundió rápido sus escritos y algunos príncipes lo protegieron, algo que Hus no tuvo.']),
'2': car(['¿Qué diferencia principal hubo entre el origen de la reforma en Alemania y en Inglaterra?', 'Armá un cuadro con tres iglesias nacidas de la Reforma y anotá un rasgo de cada una.', 'Una familia del siglo XVI aprende a leer para estudiar la Biblia. Explicá cómo puede cambiar su vida diaria.', 'Un rey quiere anular su boda, el papa se niega y luego el monarca encabeza la iglesia. Explicá por qué muchos ven un motivo político.'],
   ['En Alemania partió de una discusión sobre la fe; en Inglaterra, de un problema y una decisión del rey.', 'Por ejemplo: luteranos, la fe; calvinistas, predestinación; anglicanos, el monarca como cabeza.', 'Puede leer juntos, discutir sermones, enviar a los hijos a aprender y participar más en el culto.', 'Porque la ruptura resolvió un interés del rey y le dio poder y bienes de la Iglesia.']),
'3': car(['¿Qué fue la Contrarreforma y cuáles fueron sus dos objetivos principales?', 'Ubicá en una línea de tiempo 1545, 1555, 1572 y 1598, y escribí qué pasó en cada año.', 'Compará un colegio jesuita con un tribunal de la Inquisición como formas de defender el catolicismo.', 'En 1572 miles de hugonotes mueren en Francia, y en 1598 un rey les permite su culto. Explicá por qué pudo cambiar la política.'],
   ['Fue la respuesta católica que buscó corregir abusos internos y frenar el avance protestante.', 'Comienza Trento, se firma la paz de Augsburgo, ocurre San Bartolomé y se dicta el Edicto de Nantes.', 'El colegio convence enseñando; el tribunal presiona investigando y castigando a quienes se apartan.', 'Décadas de guerra debilitaban el reino y un acuerdo ofrecía paz, aunque con límites para los hugonotes.']),
'4': car(['¿Qué información guardaban los registros de una parroquia del siglo XVI?', 'Inventá una anotación de bautismo con fecha, nombres de padres y padrinos, y señalá qué permite averiguar.', 'Compará el control de un consistorio calvinista con el de la Inquisición y anotá una semejanza.', 'Un artesano hugonote deja Francia en 1685, se instala en Prusia y abre un taller de telas. Explicá qué pierde un país y gana el otro.'],
   ['Anotaban bautismos, casamientos y entierros, con fechas y nombres de las personas y sus familias.', 'La anotación permite saber cuándo nació alguien, quiénes eran sus padres y con quién se vinculaban.', 'Los dos vigilaban creencias o costumbres y podían sancionar a quien no cumplía las normas.', 'Francia pierde un trabajador con su oficio y sus impuestos; Prusia gana conocimientos, producción y nuevos habitantes.'])}

# ===== MISIÓN 4 · LAS SOCIEDADES AMERICANAS ANTES DE 1492
L2 = {}
L2['1'] = {'temas': [
 T('Dos organizaciones distintas',
   tabla('Cómo se gobernaban', ['Aspecto', 'Mayas del período clásico', 'Mexicas'], [['Centro de poder', 'muchas ciudades con su gobernante', 'una alianza encabezada desde Tenochtitlan'], ['Relación entre ciudades', 'alianzas y guerras cambiantes', 'cobro de tributos a pueblos sometidos'], ['Registro', 'escritura de signos en piedra y libros', 'libros pintados llamados códices']], 'Compartían una región, pero no tenían la misma organización política.'),
   clas('Ubicá cada rasgo en el pueblo que corresponde.', ['Mayas', 'Mexicas'], [['Tikal y Palenque competían entre sí', 0], ['La Triple Alianza cobraba tributos', 1], ['Estelas con fechas y nombres de reyes', 0], ['Capital levantada sobre un lago', 1]]),
   ('Ciudad-Estado', 'Ciudad con su territorio cercano que se gobierna a sí misma, con su propia autoridad, sin depender de un poder central.'),
   'No conviene hablar de un único imperio maya. Durante siglos hubo ciudades como Tikal, Calakmul, Copán o Palenque, cada una con su gobernante, que se aliaban y se enfrentaban. Los mexicas, mucho más tarde, construyeron un dominio amplio junto a Texcoco y Tlacopan. Desde Tenochtitlan exigían bienes a numerosos pueblos, que en general conservaban sus propias autoridades.',
   ['Los mayas tuvieron muchas ciudades.', 'Los mexicas dominaron por tributos.', 'No fueron un mismo pueblo.']),
 T('El viaje de un tributo',
   reco('Del pueblo sometido a la capital', 'El algodón', ('Cosecha', '🌿', 'una comunidad cultiva y junta el algodón en sus campos', 'una cosecha'), ('Tejido', '🧶', 'las tejedoras hilan y fabrican las mantas pedidas', 'una manta'), ('Cargadores', '🚶', 'hombres llevan los fardos a la espalda, sin animales de carga', 'una carga'), ('Depósito', '🏛️', 'un funcionario recibe y anota lo entregado en la capital', 'un tributo anotado')),
   orden('Ordená el camino de un tributo de mantas hasta Tenochtitlan.', ['Se cosecha el algodón en una aldea', 'Las tejedoras preparan las mantas', 'Los cargadores las llevan a pie', 'Un funcionario registra la entrega']),
   ('Tributo', 'Entrega obligatoria de productos o de trabajo que un pueblo debía hacer a quien lo dominaba.'),
   'El poder de Tenochtitlan se veía en lo que llegaba a sus depósitos: maíz, cacao, mantas, plumas y muchos otros bienes. Como no había caballos ni bueyes, las cargas viajaban sobre las espaldas de las personas o en canoas. Negarse a entregar podía provocar una campaña militar, por eso varios pueblos vivían el dominio mexica con enojo.',
   ['Se pagaba con productos.', 'El transporte era humano.', 'Generaba descontento.']),
 T('Momentos de Mesoamérica',
   linea(('Comienza el período clásico maya', 300, '🏛️'), ('Tikal vive un gran momento', 700, '🌴'), ('Se forma la Triple Alianza', 1428, '🤝'), ('Se amplía el Templo Mayor', 1487, '🔺')),
   eleg('Elegí la respuesta correcta.', [('La Triple Alianza se formó en 1428. ¿A qué siglo corresponde?', ['XV', 'XIV', 'XVI'], 'Del 1401 al 1500 es el siglo XV.'), ('El período clásico maya empezó cerca del año 300. ¿Qué siglo es?', ['III', 'IV', 'II'], 'Del 201 al 300 es el siglo III.'), ('¿Qué ocurrió antes?', ['El auge de Tikal', 'La Triple Alianza', 'La ampliación del Templo Mayor'], 'El auge de Tikal fue siglos anterior.')]),
   ('Códice', 'Libro antiguo de Mesoamérica, hecho de papel vegetal o de piel, que registraba datos con signos e imágenes.'),
   'Las sociedades de Mesoamérica tienen una historia muy larga, con etapas de crecimiento, crisis y cambios. Hacia el año 900 varias grandes ciudades mayas del sur perdieron población, probablemente por una combinación de sequías, guerras y agotamiento de recursos. Otras ciudades mayas del norte siguieron activas. Cuando nacieron los mexicas como potencia, los mayas ya tenían siglos de experiencia.',
   ['No todo ocurrió a la vez.', 'Hubo crisis y continuidades.', 'Los registros ayudan a fechar.'])],
 'recuerda': [
  R('Mesoamérica', 'Región de buena parte de México y Centroamérica donde muchos pueblos compartieron rasgos culturales.', 'El cultivo del maíz.'),
  R('Chinampa', 'Parcela de cultivo armada en un lago con capas de barro y plantas, muy productiva.', 'Las huertas de Xochimilco.'),
  R('Tributo', 'Entrega obligatoria de productos o trabajo que un pueblo hacía a quien lo dominaba.', 'Mantas para la capital.'),
  R('Códice', 'Libro antiguo mesoamericano que registraba datos con signos e imágenes pintadas.', 'Un registro de entregas.')]}
L2['2'] = {'temas': [
 T('Mensajes a toda velocidad',
   reco('El relevo de un chasqui', 'El mensaje', ('Cusco', '🏔️', 'un funcionario entrega un mensaje y un quipu al primer corredor', 'una orden'), ('Posta', '🛖', 'el corredor llega a un tambo pequeño y repite el mensaje a otro', 'un relevo'), ('Camino', '🏃', 'el nuevo chasqui corre su tramo por el Qhapaq Ñan', 'una noticia'), ('Destino', '📍', 'un gobernador provincial recibe la información en pocos días', 'una respuesta')),
   orden('Ordená el viaje de una noticia por los caminos incas.', ['El funcionario confía el mensaje en el Cusco', 'El primer corredor llega a la posta', 'Otro corredor continúa el recorrido', 'El gobernador recibe la noticia']),
   ('Chasqui', 'Corredor que llevaba mensajes y objetos livianos por relevos a lo largo de los caminos del Estado inca.'),
   'Para gobernar un territorio tan largo, los incas necesitaban que la información viajara rápido. Los chasquis esperaban en postas separadas por pocos kilómetros y se pasaban el encargo sin detener la marcha. Se calcula que una noticia podía recorrer más de doscientos kilómetros en un día. Junto a los caminos había además depósitos y alojamientos para quienes viajaban por orden del Estado.',
   ['Trabajaban por relevos.', 'Usaban la red de caminos.', 'Unían el centro con las provincias.']),
 T('Qué sostenía al Estado inca',
   causas('La fuerza del Tawantinsuyu', [('Cada comunidad cumplía turnos de trabajo para el Estado', 'económica'), ('El Inca negociaba y también combatía para sumar pueblos', 'política'), ('Las fiestas y ofrendas mostraban al Inca como hijo del Sol', 'social'), ('Las terrazas y canales aumentaban las cosechas', 'tecnológica')], ['Depósitos llenos', 'Grandes obras', 'Territorio extenso']),
   bcomp('Completá con la palabra que corresponde.', 'La comunidad de familias unidas por parentesco se llamaba [[ayllu]].', 'El trabajo por turnos para el Estado era la [[mita]].', 'Las terrazas de cultivo en las laderas se llaman [[andenes]].'),
   ('Redistribución', 'Sistema en el que una autoridad reúne bienes y trabajo y luego reparte una parte según sus criterios.'),
   'El Estado inca no funcionaba con moneda ni con impuestos en dinero. Pedía trabajo: cultivar ciertas tierras, construir, tejer o combatir. A cambio entregaba comida y bebida durante las tareas, organizaba fiestas y abría sus depósitos en malas cosechas. Esa relación no era pareja, porque el Inca decidía y podía trasladar comunidades enteras a regiones lejanas.',
   ['Se aportaba trabajo.', 'El Estado repartía bienes.', 'La relación era desigual.']),
 T('Ideas andinas en una frase',
   marcar('Cómo se organizaba la ayuda', ('Levantar una casa en el ayllu', '{{Las familias vecinas trabajan juntas|ayuda mutua}} y {{reciben comida de los dueños|atención a quienes ayudan}}, que {{quedan en devolver la ayuda|compromiso}}.', 'Ese intercambio de trabajo se llamaba ayni.'), ('Una obra del Estado', '{{Cada comunidad envía trabajadores|aporte}} {{durante un tiempo fijado|turno}} y {{el Estado los alimenta|contraparte}}.', 'Ese sistema de turnos se conocía como mita.')),
   mx('Tocá las situaciones que son ejemplos de ayni.', '[[Vecinos que siembran juntos y luego devuelven el favor|1]] [[Un turno obligatorio en las minas del Estado|0]] [[Parientes que ayudan a techar una vivienda|1]] [[Comprar trabajo con monedas|0]] [[Cuidar el rebaño de quien te ayudó|1]]'),
   ('Ayni', 'Forma de ayuda mutua entre familias andinas, en la que el trabajo recibido se devuelve más adelante.'),
   'Muchas prácticas andinas eran anteriores a los incas, que las usaron para organizar su Estado. La ayuda entre parientes y vecinos permitía hacer tareas que una sola familia no podía. El Estado tomó esa lógica de dar y devolver y la llevó a una escala enorme. Todavía hoy muchas comunidades de los Andes trabajan de manera comunitaria.',
   ['Eran prácticas antiguas.', 'El Estado las amplió.', 'Algunas continúan hoy.'])],
 'recuerda': [
  R('Tawantinsuyu', 'Estado inca formado por cuatro grandes regiones gobernadas desde la ciudad del Cusco.', 'Sus cuatro suyus.'),
  R('Ayllu', 'Comunidad de familias unidas por parentesco que compartían tierras y trabajos.', 'Vecinos que siembran juntos.'),
  R('Quipu', 'Conjunto de cordones con nudos que servía para registrar cantidades y otros datos.', 'La cuenta de un depósito.'),
  R('Mita', 'Trabajo por turnos que las comunidades debían cumplir para el Estado.', 'Un turno en los caminos.')]}
L2['3'] = {'temas': [
 T('Pueblos y modos de vida',
   tabla('Tres pueblos fuera de los grandes imperios', ['Pueblo', 'Región', 'Forma de vida'], [['Caribes', 'Antillas menores y costas', 'navegaban en canoas, pescaban y cultivaban'], ['Tupíes', 'costa del actual Brasil', 'aldeas, cultivo de mandioca y guerras rituales'], ['Inuit', 'Ártico', 'caza de focas y ballenas, gran movilidad']], 'Cada forma de vida respondía a conocimientos acumulados sobre su ambiente.'),
   unir('Uní cada pueblo con lo que lo caracterizaba.', [('caribes', 'largas travesías en canoa'), ('inuit', 'caza en el hielo'), ('tupíes', 'mandioca en la costa atlántica'), ('taínos', 'jefes llamados caciques')]),
   ('Pueblo originario', 'Comunidad que habitaba un territorio antes de la llegada de los europeos y cuyos descendientes mantienen hoy su identidad.'),
   'En 1492 vivían en América millones de personas que hablaban cientos de lenguas. Algunas formaban Estados con ciudades, pero muchas otras se organizaban en aldeas, bandas o confederaciones. Sus formas de vida no eran restos del pasado ni etapas incompletas. Eran respuestas elaboradas a ambientes tan distintos como el hielo del norte, las islas del Caribe o la selva.',
   ['Había cientos de lenguas.', 'Las organizaciones variaban.', 'Hoy viven sus descendientes.']),
 T('Sembrar en la selva',
   reco('Una chacra de roza y quema', 'El suelo', ('Elección', '🌳', 'la comunidad elige un sector de selva cercano a la aldea', 'un sector de selva'), ('Roza y quema', '🔥', 'se cortan las plantas y se queman, y las cenizas aportan nutrientes', 'tierra con cenizas'), ('Siembra', '🌱', 'se plantan juntos mandioca, maíz, batata y otros cultivos', 'una chacra'), ('Descanso', '🍃', 'después de unos años se deja el lugar para que la selva vuelva', 'un monte nuevo')),
   clas('Ubicá cada práctica según su efecto en el ambiente.', ['Permite recuperar el suelo', 'Lo agota'], [['Dejar descansar la parcela muchos años', 0], ['Sembrar siempre lo mismo sin pausa', 1], ['Mezclar varios cultivos en la chacra', 0], ['Quemar la misma zona cada temporada', 1]]),
   ('Roza y quema', 'Técnica de cultivo que consiste en cortar y quemar la vegetación para sembrar, y luego dejar descansar la tierra.'),
   'Los suelos de la selva suelen ser pobres, porque los nutrientes están sobre todo en las plantas. La roza y quema los devolvía a la tierra en forma de ceniza. Como la fertilidad duraba poco, la aldea rotaba las parcelas. En algunas zonas de la Amazonía se crearon además suelos oscuros muy fértiles, enriquecidos con restos orgánicos y carbón.',
   ['La ceniza fertilizaba.', 'Las parcelas rotaban.', 'Hubo suelos mejorados por personas.']),
 T('Por qué hubo tanta diversidad',
   causas('Muchas formas de vida', [('Los ambientes ofrecían recursos muy diferentes', 'social'), ('Cada comunidad desarrolló técnicas propias de cultivo, caza y navegación', 'tecnológica'), ('Las redes de intercambio ponían en contacto a pueblos lejanos', 'económica'), ('Las alianzas y los conflictos modificaban las organizaciones', 'política')], ['Muchas lenguas', 'Distintos gobiernos', 'Saberes propios']),
   eleg('Elegí la mejor explicación.', [('Se encuentran conchas marinas en una aldea alejada de la costa.', ['Había intercambios a larga distancia', 'El mar llegaba cada noche', 'Las fabricaban los europeos'], 'Los objetos viajaban entre pueblos.'), ('Dos pueblos viven en ambientes parecidos y se organizan distinto.', ['El ambiente influye, pero no decide todo', 'Uno de los dos se equivocó', 'No podían tomar decisiones'], 'Las personas también eligen.'), ('Una comunidad construye canoas capaces de cruzar entre islas.', ['Tenía saberes de navegación', 'Dependía de caballos', 'No conocía el mar'], 'Era una técnica propia.')]),
   ('Diversidad cultural', 'Variedad de lenguas, creencias, técnicas y maneras de organizarse que existen entre distintos grupos humanos.'),
   'Explicar la diversidad exige mirar varias causas a la vez. El ambiente ponía posibilidades y límites, pero no determinaba todo: en regiones parecidas hubo organizaciones distintas. También contaban la historia propia de cada grupo, sus decisiones, los contactos y las guerras. Por eso conviene evitar frases generales sobre cómo vivían todos los indígenas de América.',
   ['Influyó el ambiente.', 'También las decisiones.', 'No hay un único modo de ser originario.'])],
 'recuerda': [
  R('Cacicazgo', 'Organización en la que un jefe encabeza varias aldeas con un poder ligado al prestigio.', 'Las aldeas taínas.'),
  R('Confederación', 'Unión de varios pueblos que conservan su gobierno propio y deciden juntos ciertos asuntos.', 'Las naciones iroquesas.'),
  R('Mandioca', 'Raíz comestible muy cultivada en las tierras cálidas de América, base de muchas comidas.', 'El pan de casabe.'),
  R('Roza y quema', 'Técnica que corta y quema vegetación para sembrar y después deja descansar el suelo.', 'Una chacra guaraní.')]}
L2['4'] = {'temas': [
 T('Cómo discutir sobre el Estado',
   balanza('¿Es más avanzada una sociedad por tener Estado?', [('Puede levantar obras que requieren mucha gente', 'favor', 1), ('Puede llevar registros y guardar reservas', 'favor', 1), ('Los pueblos sin Estado crearon saberes muy complejos', 'contra', 2), ('El Estado también trae desigualdad y obligaciones', 'contra', 2)]),
   balanza_x('¿Conviene juzgar a un pueblo por el tamaño de sus edificios?', [('Las grandes obras muestran mucha organización', 'favor', 1), ('Los restos de piedra permiten comparar trabajos', 'favor', 1), ('La madera y las fibras casi no se conservan', 'contra', 2), ('Saber curar o navegar no deja monumentos', 'contra', 2)]),
   ('Etnocentrismo', 'Actitud de juzgar a otras culturas usando como medida las costumbres y los valores de la propia.'),
   'Durante mucho tiempo se ordenó a los pueblos en una escalera: arriba quienes tenían ciudades y Estado, abajo los demás. Hoy muchos historiadores discuten y revisan esa mirada. Una sociedad sin funcionarios puede tener conocimientos muy finos sobre plantas, navegación o negociación. Comparar es útil cuando describe diferencias con datos, y no cuando reparte premios según lo que valora quien compara.',
   ['Evitar escaleras de progreso.', 'Comparar con datos concretos.', 'Revisar la propia mirada.']),
 T('Cómo pudo surgir un Estado',
   causas('Nace un Estado', [('Las cosechas abundantes permiten mantener a especialistas', 'económica'), ('Las obras de riego exigen coordinar a mucha gente', 'tecnológica'), ('Las guerras fortalecen a quienes dirigen la defensa', 'política'), ('Algunas familias acumulan prestigio y lo heredan', 'social')], ['Autoridad permanente', 'Tributos', 'Funcionarios']),
   eleg('Elegí qué indicio apoya cada idea.', [('Se quiere saber si hubo grupos sociales muy desiguales.', ['Comparar las ofrendas de distintas tumbas', 'Medir la lluvia de hoy', 'Contar las nubes'], 'Las tumbas muestran diferencias.'), ('Se quiere saber si se guardaban reservas en común.', ['Buscar restos de grandes depósitos', 'Mirar una foto actual', 'Preguntar la moneda usada'], 'Los depósitos indican acopio.'), ('Se quiere saber si se coordinaban obras grandes.', ['Estudiar canales y terrazas', 'Leer un diario moderno', 'Contar turistas'], 'Las obras exigen organización.')]),
   ('Jerarquía', 'Orden en el que algunas personas o grupos tienen más autoridad, bienes o prestigio que otros.'),
   'No hubo una sola causa ni un momento único en que aparece un Estado. En distintos lugares se combinaron excedentes de comida, obras compartidas, conflictos y creencias que daban autoridad a ciertas familias. La arqueología busca indicios de esos procesos. Aun así, tener agricultura o muchos habitantes no obliga a formar un Estado, y varios pueblos resolvieron sus asuntos de otra manera.',
   ['Se combinan varias causas.', 'Los restos dan indicios.', 'No es un destino obligado.']),
 T('Dar y devolver',
   m('ciclo', items=[cic('Reciprocidad', ('Invitación', '📨', 'una aldea convoca a la vecina a una fiesta con comida'), ('Regalos', '🎁', 'se entregan bienes que muestran generosidad'), ('Compromiso', '🤝', 'quien recibe queda obligado a corresponder'), ('Devolución', '🔁', 'más adelante la otra aldea organiza su propia fiesta'))]),
   orden('Ordená el intercambio entre dos aldeas aliadas.', ['Una aldea invita a la otra', 'Se comparten comida y regalos', 'Los invitados quedan comprometidos', 'La aldea invitada devuelve la atención']),
   ('Reciprocidad', 'Relación en la que se da algo esperando que más adelante sea devuelto, y que así mantiene unidos a los grupos.'),
   'Muchas sociedades sin autoridades que obligaran usaban los regalos y las fiestas para sostener alianzas. Quien daba ganaba prestigio, y quien recibía quedaba en deuda hasta responder. De ese modo circulaban alimentos y objetos, se arreglaban matrimonios y se evitaban peleas. La reciprocidad también existía dentro de los Estados, como en los Andes, aunque allí una de las partes tenía mucho más poder.',
   ['Crea vínculos duraderos.', 'Da prestigio al generoso.', 'Existe con y sin Estado.'])],
 'recuerda': [
  R('Estado', 'Organización con autoridades permanentes que gobiernan un territorio y pueden imponer sus decisiones.', 'El dominio inca.'),
  R('Etnocentrismo', 'Actitud de juzgar otras culturas tomando como medida las costumbres de la propia.', 'Llamar atrasados a otros.'),
  R('Reciprocidad', 'Relación en la que lo que se da se devuelve más adelante y mantiene unidos a grupos.', 'Fiestas entre aldeas.'),
  R('Jerarquía', 'Orden en el que unos grupos tienen más autoridad, bienes o prestigio que otros.', 'Nobles y gente común.')]}

ACT2 = {
'1': [
 CLA('[[esquema]] Clasificá cada rasgo de Mesoamérica.', ['Alimentación', 'Saber', 'Gobierno'], [('cultivo de maíz y frijol', 0), ('uso del cero', 1), ('un señor que gobierna su ciudad', 2), ('cacao para bebidas', 0), ('observación de Venus', 1)], 'La región tuvo logros en muchos campos.'),
 MC('[[comparar]] ¿Qué afirmación sobre los mayas es correcta?', ['A: | «Tuvieron un solo rey | en toda su historia.»', 'B: | «Tenían varias ciudades | que competían.»', 'C: | «Desaparecieron todos | en el año 900.»'], 'B: | «Tenían varias ciudades | que competían.»', 'Cada ciudad tenía su autoridad.', 'analizar'),
 FB('La capital de los mexicas, fundada sobre un lago, se llamaba ___.', ['Tenochtitlan', 'Tenochtitlán'], 'Hoy es la ciudad de México.'),
 KWIA('Un turista dice que los mayas ya no existen porque sus ciudades están en ruinas. Corregí la idea con dos argumentos.', 'Muchas ciudades se abandonaron, pero los mayas siguieron viviendo en otros lugares; hoy millones de personas hablan lenguas mayas y mantienen costumbres.', 'Se valora que distinga el abandono de una ciudad de la desaparición de un pueblo.')],
'2': [
 ORD('[[etapas]] Ordená cómo se cumplía un turno de trabajo en los Andes.', ['El Estado pide trabajadores a las comunidades', 'El ayllu designa quiénes van', 'Trabajan en la obra y reciben alimento', 'Regresan y otros ocupan su turno'], 'La mita era rotativa.'),
 UNI('[[causas]] Uní cada solución andina con el problema que enfrentaba.', [('Construir terrazas en las laderas', 'La pendiente arrastraba el suelo'), ('Guardar alimentos en depósitos', 'Podía fallar una cosecha'), ('Tender puentes de fibra', 'Los ríos cortaban el paso')], 'Cada obra respondía a una necesidad.'),
 MC('Un funcionario del Cusco necesita saber cuántas mantas hay en un depósito. ¿Qué consulta?', ['Un quipu', 'Una moneda', 'Un códice mexica'], 'Un quipu', 'Los nudos registraban cantidades.'),
 TF('El Tawantinsuyu unía a pueblos que hablaban distintas lenguas y tenían costumbres propias.', 'Verdadero', 'Incorporó comunidades muy diversas.')],
'3': [
 TAP('[[error]] Tocá la anotación equivocada sobre los pueblos sin imperio.', ['Los guaraníes cultivaban y vivían en aldeas.', 'En la Amazonía no vivía prácticamente nadie.', 'Los iroqueses decidían asuntos en consejos.'], 1, 'Hubo poblaciones numerosas.'),
 CLA('[[esquema]] Ubicá cada pueblo en su región.', ['Caribe', 'Norte de América'], [('taínos', 0), ('iroqueses', 1), ('caribes', 0), ('inuit', 1)], 'La geografía ayuda a ubicarlos.'),
 MC('Varias aldeas reconocen a un jefe que reparte bienes y organiza fiestas, sin ejército fijo. ¿Qué organización es?', ['Un cacicazgo', 'Un imperio', 'Una república mercantil'], 'Un cacicazgo', 'El poder se apoya en el prestigio.'),
 FB('La raíz con la que los taínos preparaban el casabe era la ___.', ['mandioca', 'yuca'], 'Era su alimento principal.')],
'4': [
 MC('[[comparar]] ¿Qué comparación evita el etnocentrismo?', ['A: | «Los sin Estado eran | pueblos atrasados.»', 'B: | «Resolvían conflictos | de otra manera.»', 'C: | «Solo vale lo que | construyó en piedra.»'], 'B: | «Resolvían conflictos | de otra manera.»', 'Describe sin poner puntajes.', 'analizar'),
 UNI('[[causas]] Uní cada hallazgo con lo que permite suponer.', [('Una tumba con muchísimos objetos de lujo', 'Había personas con más prestigio'), ('Canales que cruzan varios kilómetros', 'Se coordinó el trabajo'), ('Conchas de mar lejos de la costa', 'Existían intercambios')], 'Los restos son pistas, no certezas.'),
 ORD('[[etapas]] Ordená los pasos para comparar dos sociedades antiguas.', ['Elegir qué aspectos se van a mirar', 'Reunir datos de cada una', 'Señalar semejanzas y diferencias', 'Concluir sin poner una por encima'], 'Primero los criterios, después el juicio prudente.'),
 KWIA('Alguien afirma que todos los pueblos americanos de 1492 vivían igual. Respondele comparando dos ejemplos concretos.', 'No vivían igual: los incas tenían un Estado con caminos y turnos de trabajo, mientras los taínos se organizaban en aldeas con caciques.', 'Se valora que compare dos pueblos con rasgos concretos y rechace la generalización.')],
'5': [
 escape(MC('Relámpago. ¿Qué Estado tenía su centro en el Cusco?', ['El inca', 'El mexica', 'El maya'], 'El inca', 'Desde allí se gobernaban cuatro regiones.')),
 MEM('Relámpago. Uní cada pueblo con una pista.', [('mayas', 'el cero'), ('mexicas', 'chinampas'), ('incas', 'quipus'), ('taínos', 'casabe')], 'Cada uno con su marca.'),
 sopa(['AYLLU', 'MITA', 'CACIQUE', 'MAIZ', 'QUIPU', 'CODICE'], 'Encontrá seis palabras de la misión.', 'América antes de 1492.'),
 TF('Relámpago. Antes de 1492 en América se hablaba una sola lengua.', 'Falso', 'Había cientos de lenguas.', 'error')]}

EX2 = [
 [1, MC('Un libro pintado en papel vegetal registra entregas de un pueblo. ¿Cómo se llama?', ['Códice', 'Quipu', 'Estela'], 'Códice', 'Era un soporte mesoamericano.')],
 [1, CLA('Separá los rasgos según el pueblo.', ['Maya', 'Mexica'], [('Palenque', 0), ('Tenochtitlan', 1), ('escritura en estelas de piedra', 0), ('Triple Alianza', 1)], 'Son sociedades distintas.')],
 [1, FB('La parcela fértil armada sobre el lago con barro y plantas se llama ___.', ['chinampa'], 'Daba varias cosechas.')],
 [2, UNI('Uní cada palabra andina con su significado.', [('ayllu', 'comunidad de parientes'), ('quipu', 'registro con nudos'), ('chasqui', 'corredor mensajero')], 'Vocabulario del Tawantinsuyu.')],
 [2, MC('¿Qué recibían las personas mientras cumplían la mita?', ['Comida y bebida del Estado', 'Un sueldo en monedas', 'Un título de nobleza'], 'Comida y bebida del Estado', 'Era parte de la reciprocidad.')],
 [2, TF('Los incas transportaban sus cargas en carros tirados por caballos.', 'Falso', 'Los caballos llegaron con los europeos.')],
 [3, ORD('Ordená el ciclo de una parcela en la selva desde el comienzo.', ['Elegir el sector', 'Cortar y quemar', 'Sembrar y cosechar', 'Dejar que la vegetación vuelva'], 'La parcela descansa al final.')],
 [3, SA('Cinco naciones mantienen su gobierno propio, pero deciden juntas sobre la guerra y la paz. ¿Qué forman?', ['confederación', 'confederacion', 'una confederación', 'una confederacion'], 'El caso iroqués es un ejemplo.')],
 [3, MC('¿Por qué conviene no decir cómo vivían todos los indígenas?', ['Porque había pueblos muy diferentes', 'Porque no quedó ningún resto', 'Porque todos eran iguales'], 'Porque había pueblos muy diferentes', 'La generalización borra la diversidad.')],
 [4, UNI('Uní cada concepto con un ejemplo.', [('reciprocidad', 'devolver una fiesta'), ('jerarquía', 'nobles sobre la gente común'), ('etnocentrismo', 'llamar salvaje al distinto')], 'Conceptos para comparar.')],
 [4, FB('Juzgar a otra cultura con la medida de la propia se llama ___.', ['etnocentrismo'], 'Dificulta comprender.')],
 [4, CLA('Separá los rasgos de una sociedad.', ['Propio de un Estado', 'Puede existir sin Estado'], [('funcionarios permanentes', 0), ('fiestas de intercambio', 1), ('cobro obligatorio de tributos', 0), ('consejos de mayores', 1)], 'Algunos rasgos exigen una autoridad permanente.')]]

CAR2 = {
'1': car(['¿Qué región se conoce como Mesoamérica y qué compartían sus pueblos?', 'Dibujá una chinampa vista de costado, rotulá sus partes y anotá qué cultivarías.', 'Compará la forma de gobierno de las ciudades mayas con la de los mexicas y señalá una diferencia.', 'Un pueblo sometido entrega cada ochenta días mantas y cacao a Tenochtitlan. Explicá por qué podría apoyar a unos extranjeros que la atacan.'],
   ['Comprende buena parte de México y Centroamérica; compartían maíz, calendarios, juego de pelota y templos.', 'El dibujo muestra barro y plantas en capas, estacas o raíces, canal y cultivos como maíz.', 'Los mayas tenían muchas ciudades independientes; los mexicas dominaban desde una capital y cobraban tributos.', 'Las entregas obligatorias eran una carga y generaban enojo; una alianza podía parecer una salida.']),
'2': car(['¿Qué era un quipu y quién sabía leer sus registros?', 'Armá un quipu con hilos de tu casa para registrar cuántos cubiertos, vasos y platos hay.', 'Compará el ayni entre vecinos con la mita para el Estado y señalá quién decide en cada caso.', 'Una helada arruina la cosecha de un valle andino, pero el Estado tiene depósitos con maíz y mantas. Explicá por qué ayuda a sostener su poder.'],
   ['Era un sistema de cordones y nudos para registrar datos; lo leían especialistas llamados quipucamayoc.', 'Debe usar un cordón por tipo de objeto y nudos que indiquen cada cantidad con claridad.', 'En el ayni deciden las familias y se devuelven ayudas; en la mita manda el Estado.', 'Al repartir reservas, la gente sobrevive y reconoce la autoridad que pide su trabajo en otros momentos.']),
'3': car(['¿Qué diferencia hay entre una aldea con cacique y una confederación de pueblos?', 'Dibujá una aldea de la selva con su chacra, su río y sus casas, y rotulá cada parte.', 'Compará cómo conseguían alimento los inuit del Ártico y los guaraníes de la selva.', 'Los guaraníes dejan una parcela después de algunos años de siembra y abren otra cercana. Explicá por qué no es desorden ni abandono.'],
   ['El cacicazgo une aldeas bajo un jefe; la confederación une pueblos que deciden juntos sin perder su gobierno.', 'El dibujo debe mostrar viviendas, río, parcela con mandioca o maíz y selva alrededor.', 'Los inuit cazaban y pescaban en el hielo; los guaraníes cultivaban y además pescaban y cazaban.', 'Es una forma planificada de cuidar la fertilidad: el suelo y la vegetación se recuperan mientras se usa otro.']),
'4': car(['¿Qué rasgos permiten decir que una sociedad tiene Estado?', 'Armá un cuadro que compare incas e iroqueses en quién decide y cómo se aporta a la comunidad.', 'Escribí un ejemplo de reciprocidad de tu vida y comparalo con una fiesta entre aldeas.', 'Un estudiante dice que los pueblos sin pirámides no sabían nada, aunque navegaban, curaban con plantas y cultivaban. Explicá qué error comete.'],
   ['Autoridades permanentes, territorio, tributos o trabajo obligatorio y capacidad de imponer sus decisiones.', 'En los incas decide el Inca y hay mita; en los iroqueses deciden consejos y se coopera por clanes.', 'En ambos se da algo y se espera devolución; la fiesta además sostiene una alianza entre grupos.', 'Juzga con una sola medida: los saberes no siempre dejan monumentos, y es un caso de etnocentrismo.'])}

guardar('contenido/historia-1/mision-3/mision-3.json', L1, ajustes=ajustes(ACT1, EX1, CAR1, 'Nivel jefe: Reforma y Contrarreforma'))
guardar('contenido/historia-1/mision-4/mision-4.json', L2, ajustes=ajustes(ACT2, EX2, CAR2, 'Nivel jefe: América antes de 1492'))
