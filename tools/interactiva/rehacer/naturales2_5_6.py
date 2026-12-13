# -*- coding: utf-8 -*-
# Ciencias Naturales Integradas II (Avanzado, Año 2) · Misiones 5 y 6: lección interactiva (reemplaza al PDF), 4 actividades por nivel, 4 generales, examen y carpeta nueva.
# Escrito en sesión. La carpeta se reescribe (consignas para hacer en papel, sin referirse al PDF).
import sys, random
sys.path.insert(0, 'tools/interactiva'); from armar import *

AZ = random.Random(4256)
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

# ===== MISIÓN 5 · DEFENSA Y SALUD
L5 = {}
L5['1'] = {'temas': [
 T('Conocer a las bacterias',
   m('partes', figura='bacteria'),
   m('partes_x', figura='bacteria', consigna='Señalá cada parte de la bacteria.'),
   ('Bacteria', 'Es un ser vivo formado por una sola célula sin núcleo, que puede ser beneficioso o causar enfermedades.'),
   'Muchas bacterias viven en la piel y en el intestino sin hacer daño, y hasta ocupan el lugar que podrían usar otras peligrosas. Algunas, en cambio, liberan sustancias que lastiman los tejidos. El sistema inmune aprende a distinguirlas.',
   ['No tienen núcleo.', 'Muchas son útiles.', 'Algunas enferman.']),
 T('La respuesta a una infección',
   m('recorrido', items=[{'nombre': 'Una astilla en el dedo', 'ficha': '🦠', 'est': [['Entrada', '🪵', 'la astilla rompe la piel y mete microbios', 'microbios adentro'], ['Alarma', '📣', 'las células dañadas liberan señales', 'aviso'], ['Inflamación', '🔥', 'llega más sangre y la zona se enrojece', 'más defensas'], ['Fagocitosis', '⚪', 'los glóbulos blancos engullen a los invasores', 'atrapados'], ['Reparación', '🩹', 'el tejido se cierra y la zona se deshincha', 'curado']]}]),
   orden('Ordená lo que ocurre cuando algo entra al cuerpo.', ['Se rompe una barrera', 'Las células avisan', 'La zona se inflama', 'Los fagocitos engullen', 'El tejido se repara'], ['Entra un virus por la nariz', 'Infecta unas células', 'Se activan los linfocitos', 'Aparecen los anticuerpos', 'Quedan células de memoria']),
   ('Inflamación', 'Es la reacción en la que llega más sangre a una zona dañada, que se pone roja, tibia e hinchada.'),
   'La inflamación lleva células defensoras justo al lugar donde hacen falta. Por eso molesta, pero suele ser útil y pasajera. Si el enrojecimiento avanza, aparece pus o sube la fiebre, conviene que lo revise un profesional.',
   ['Aumenta la sangre.', 'Llegan defensas.', 'Debe ir bajando.']),
 T('Las barreras del cuerpo',
   tabla('Defensas que no preguntan quién es', ['Barrera', 'Dónde está', 'Qué hace'], [['Cilios', 'vías respiratorias', 'barren el moco con polvo'], ['Saliva', 'boca', 'arrastra y daña microbios'], ['Flora intestinal', 'intestino', 'ocupa el espacio'], ['Cera', 'oído', 'atrapa suciedad']], 'Antes de cualquier célula especializada ya hay protección.'),
   unir('Uní cada barrera con su forma de proteger.', [('Piel', 'impide la entrada'), ('Lágrimas', 'lavan el ojo'), ('Jugo gástrico', 'destruye con ácido'), ('Cilios', 'barren el moco')], [('Fiebre', 'sube la temperatura'), ('Fagocito', 'engulle microbios'), ('Anticuerpo', 'marca un antígeno'), ('Célula de memoria', 'recuerda al invasor')]),
   ('Barreras naturales', 'Son las partes y sustancias del cuerpo que impiden que los microorganismos entren o sobrevivan al llegar.'),
   'Actúan todo el tiempo y contra casi cualquier cosa, sin necesidad de reconocer al invasor. Cuidar esas barreras es una tarea sencilla y muy eficaz. Lavarse las manos, limpiar las heridas y evitar el humo del cigarrillo ayudan a que sigan funcionando.',
   ['Frenan la entrada.', 'Son generales.', 'Se pueden cuidar.'])],
 'recuerda': [
  R('Fagocito', 'Es el glóbulo blanco que rodea a un microbio y lo digiere por dentro.', 'neutrófilos y macrófagos'),
  R('Inmunidad innata', 'Es la defensa que actúa enseguida y de la misma forma contra muchos invasores.', 'piel e inflamación'),
  R('Inmunidad adquirida', 'Es la defensa específica que aprende a reconocer un invasor y lo recuerda.', 'linfocitos y anticuerpos'),
  R('Antígeno', 'Es la marca de un invasor que las defensas reconocen como algo ajeno.', 'proteína del virus')]}
L5['2'] = {'temas': [
 T('Cómo es un virus',
   m('partes', figura='virus'),
   m('partes_x', figura='virus', consigna='Señalá cada parte del virus.'),
   ('Virus', 'Es una partícula muy pequeña con material genético que solo puede multiplicarse dentro de una célula que infecta.'),
   'Fuera de una célula el virus no se alimenta ni se reproduce. Al entrar, usa la maquinaria de la célula para fabricar copias. Sus proteínas externas funcionan como antígenos, y contra ellas apuntan los anticuerpos.',
   ['Necesita una célula.', 'Lleva ADN o ARN.', 'Tiene antígenos.']),
 T('Primer y segundo encuentro',
   m('grafico', items=[gr('Anticuerpos ante el mismo antígeno', 'días', 'anticuerpos (unidades)', [{'n': 'primer contacto', 'pts': [[0, 0], [5, 4], [10, 15], [15, 20], [20, 12]]}, {'n': 'segundo contacto', 'pts': [[0, 8], [5, 70], [10, 95], [15, 80], [20, 65]]}], [], 'Con memoria, la respuesta es antes y mucho más grande.')]),
   m('grafico_x', consigna='Leé el gráfico de anticuerpos.', items=[gr('Anticuerpos después de una primera dosis', 'semanas', 'unidades', [{'n': 'anticuerpos', 'pts': [[0, 0], [1, 10], [2, 35], [3, 50], [4, 40]]}], [], 'Sube en las primeras semanas y después desciende.'), gr('Anticuerpos después de un refuerzo', 'semanas', 'unidades', [{'n': 'anticuerpos', 'pts': [[0, 40], [1, 90], [2, 120], [3, 110], [4, 100]]}], [], 'El refuerzo reactiva la memoria.')]),
   ('Memoria inmunológica', 'Es la capacidad de responder más rápido y con más fuerza a un antígeno que el cuerpo ya conoció.'),
   'La primera vez se tarda varios días en fabricar suficientes anticuerpos, y en ese tiempo puede aparecer la enfermedad. Después del encuentro quedan guardadas algunas células de memoria. Ante un nuevo contacto reaccionan enseguida, muchas veces antes de que haya síntomas.',
   ['La primera es lenta.', 'Queda memoria.', 'La segunda es veloz.']),
 T('Vacunar o dar anticuerpos',
   transf('Comparación', ('Situación', 'Hace falta protegerse de un microbio o de un veneno.', '¿Qué aporta cada opción?', [('La vacuna hace que {{el propio cuerpo fabrique anticuerpos}}', 'Tarda, pero deja memoria.'), ('El suero entrega {{anticuerpos ya preparados}}', 'Actúa enseguida y dura poco.'), ('La elección depende de {{si hay tiempo o hay urgencia}}', 'La indica un profesional.')], 'Una enseña al cuerpo y el otro lo ayuda en el momento.')),
   eleg('Elegí lo que corresponde a cada situación.', [('Una persona fue picada por una yarará hace una hora.', ['Suero antiofídico en un centro de salud', 'Vacuna contra la gripe', 'Antibiótico que quedó en casa'], 'Se necesitan anticuerpos ya hechos.'), ('A un bebé le toca la dosis de su calendario.', ['Vacuna, para que genere memoria', 'Suero contra venenos', 'Esperar a que se enferme'], 'Hay tiempo para aprender.'), ('Pasaron muchos años desde la última dosis antitetánica.', ['Consultar por un refuerzo', 'No hacer nada porque dura siempre', 'Tomar un antiviral'], 'La memoria se reaviva.')]),
   ('Vacuna', 'Es una preparación que presenta un antígeno sin provocar la enfermedad, para que el cuerpo genere memoria.'),
   'En Argentina las vacunas del calendario son gratuitas y obligatorias, y acompañan toda la vida. Pueden causar dolor en el brazo o un poco de fiebre. Esas molestias suelen pasar pronto y son parte de la respuesta.',
   ['Entrena defensas.', 'Deja memoria.', 'Tiene calendario.'])],
 'recuerda': [
  R('Anticuerpo', 'Es una proteína que se une a un antígeno específico y lo marca para eliminarlo.', 'forma de Y'),
  R('Linfocito B', 'Es el glóbulo blanco que fabrica anticuerpos y puede guardar memoria.', 'de la sangre'),
  R('Suero', 'Es un preparado con anticuerpos ya formados que da una protección rápida y breve.', 'ante una yarará'),
  R('Refuerzo', 'Es una dosis posterior que reactiva las células de memoria y sostiene la protección.', 'antitetánica cada tanto')]}
L5['3'] = {'temas': [
 T('Según quién la causa',
   colores(('Gripe', 'La gripe la causa un {{virus|agentes}}, se pasa por {{gotitas al toser|caminos}} y se previene con {{vacuna y lavado de manos|cuidados}}.'), ('Tétanos', 'El tétanos lo causa una {{bacteria|agentes}}, entra por {{heridas sucias|caminos}} y se previene con {{vacunación|cuidados}}.'), ('Sarna', 'La sarna la causa un {{ácaro parásito|agentes}}, se pasa por {{contacto de piel prolongado|caminos}} y se resuelve con {{tratamiento indicado|cuidados}}.')),
   clas('¿Infecciosa o no infecciosa?', ['Infecciosa', 'No infecciosa'], [['Gripe', 0], ['Tuberculosis', 0], ['Hepatitis A', 0], ['Diabetes', 1], ['Asma', 1], ['Anemia por falta de hierro', 1]]),
   ('Agente infeccioso', 'Es el virus, la bacteria, el hongo o el parásito que entra al cuerpo y produce una enfermedad.'),
   'Saber cuál es el agente cambia el tratamiento. Los antibióticos sirven contra bacterias y no hacen nada frente a un virus. Tomarlos sin indicación favorece que algunas bacterias se vuelvan resistentes y después sea más difícil curarlas.',
   ['Hay varios agentes.', 'Cada uno se trata distinto.', 'No automedicarse.']),
 T('La cadena del contagio',
   m('recorrido', items=[{'nombre': 'Una intoxicación por salmonela', 'ficha': '🦠', 'est': [['Reservorio', '🐔', 'la bacteria vive en el intestino de algunos animales', 'en el origen'], ['Alimento', '🥚', 'un huevo contaminado se usa crudo en una salsa', 'en la comida'], ['Entrada', '🍽️', 'alguien come esa preparación', 'ingerida'], ['Multiplicación', '🦠', 'las bacterias se reproducen en el intestino', 'creciendo'], ['Síntomas', '🤢', 'aparecen dolor, diarrea y fiebre', 'enfermedad']]}]),
   orden('Ordená cómo se cortaría o se completa cada cadena.', ['Germen en las manos', 'Toca una manija', 'Otra persona la toca', 'Se lleva la mano a la boca', 'Se infecta'], ['Agua contaminada', 'Se usa sin potabilizar', 'El germen llega al intestino', 'Se multiplica', 'Aparecen los síntomas']),
   ('Cadena de transmisión', 'Es la sucesión de pasos por la que un agente sale de un origen y llega a otra persona.'),
   'Cortar un solo eslabón alcanza para evitar el contagio. Cocinar bien los alimentos, lavarse las manos antes de comer y usar agua segura son formas simples de hacerlo. Los mosquitos y otros vectores agregan un eslabón más.',
   ['Hay un origen.', 'Hay un camino.', 'Se puede cortar.']),
 T('Las que no se contagian',
   marcar('Texto', ('Asma', 'El asma {{inflama las vías respiratorias|Qué pasa.}} y {{el humo y el polvo pueden desencadenar crisis|Factor.}}. Con {{control médico y el tratamiento indicado se puede hacer deporte|Cuidado.}}.', 'Qué pasa, qué lo empeora y cómo se cuida.'),
          ('Anemia', 'En la anemia {{la sangre transporta menos oxígeno|Qué pasa.}} y {{una dieta pobre en hierro puede causarla|Factor.}}. {{Un análisis permite detectarla a tiempo|Cuidado.}}.', 'No se contagia, pero sí se puede prevenir.')),
   bcomp('Completá sobre las enfermedades no infecciosas.', 'No se [[transmiten]] de una [[persona]] a otra.', 'Sus causas suelen ser varias: la [[herencia]], los [[hábitos]] y el [[ambiente]].'),
   ('Factor de riesgo', 'Es una condición o un hábito que aumenta la probabilidad de que una enfermedad llegue a aparecer.'),
   'Tener un factor de riesgo no asegura que alguien vaya a enfermarse, y no tenerlo tampoco lo descarta. Algunos no se pueden cambiar, como la edad o la herencia. Otros sí, como el sedentarismo o el consumo de tabaco.',
   ['Aumenta la probabilidad.', 'No es una certeza.', 'Algunos se cambian.'])],
 'recuerda': [
  R('Infecciosa', 'Es la enfermedad producida por un agente que puede pasar de un ser vivo a otro.', 'gripe y tétanos'),
  R('No infecciosa', 'Es la enfermedad que no se transmite y suele tener varias causas combinadas.', 'asma y diabetes'),
  R('Vector', 'Es el animal que transporta un agente de un ser vivo a otro.', 'mosquitos y vinchucas'),
  R('Antibiótico', 'Es un medicamento contra bacterias que se usa solo con indicación de un profesional.', 'no cura resfríos')]}
L5['4'] = {'temas': [
 T('Cómo se propaga',
   m('epidemia'),
   m('epidemia_x'),
   ('Número de contagios', 'Se llama R cero a la cantidad promedio de personas que contagia cada enfermo cuando nadie está protegido.'),
   'Si cada enfermo contagia a más de una persona, los casos aumentan de una tanda a la siguiente. Si contagia a menos de una, el brote se apaga. Vacunar, aislarse al estar enfermo y ventilar ayudan a bajar ese número.',
   ['Más de uno: crece.', 'Menos de uno: se apaga.', 'Se puede reducir.']),
 T('Leer una curva de casos',
   m('grafico', items=[gr('Casos nuevos de un brote en una ciudad', 'semanas', 'casos nuevos', [{'n': 'casos', 'pts': [[1, 5], [2, 18], [3, 46], [4, 70], [5, 52], [6, 25], [7, 8]]}], [], 'La curva sube, llega a un máximo y baja cuando se cortan contagios.')]),
   mx('Tocá las medidas que ayudan a bajar la curva.', '[[Avisar y quedarse en casa con fiebre|1]] [[Compartir el vaso para no ensuciar más|0]] [[Ventilar las aulas|1]] [[Ocultar los síntomas para no faltar|0]]', '[[Lavarse las manos antes de comer|1]] [[Difundir curas sin fuente|0]] [[Completar el calendario de vacunas|1]] [[Toser sin cubrirse|0]]'),
   ('Curva epidémica', 'Es el gráfico que muestra cuántos casos nuevos aparecen en cada período de tiempo durante un brote.'),
   'Su forma ayuda a tomar decisiones. Una subida brusca avisa que hay que actuar rápido, y un descenso sostenido indica que las medidas funcionan. Aplanar la curva evita que muchas personas necesiten atención al mismo tiempo.',
   ['Muestra casos nuevos.', 'Tiene un pico.', 'Guía decisiones.']),
 T('Informar con cuidado',
   revis(('Mensaje reenviado', 'Hay miles de enfermos en el barrio y nadie lo dice. Tomen antibióticos por las dudas. Pasalo a todos.', [('¿Dice de dónde salen los datos?', False, 'No hay fuente ni fecha.'), ('¿El consejo es seguro?', False, 'Los antibióticos no se toman por las dudas.'), ('¿Conviene reenviarlo sin revisar?', False, 'Puede asustar y confundir.')], 'El centro de salud informa casos de fiebre en el barrio; ante síntomas, consultá y no tomes remedios sin indicación.')),
   escr('Escribí un aviso responsable.', ('En tu club varias personas tuvieron diarrea después de una comida compartida. ¿Qué escribirías en el grupo?', [{'txt': 'Indicás consultar o avisar a salud', 're': 'consult|salud|m[ée]dic|centro|hospital'}, {'txt': 'Das un cuidado concreto', 're': 'agua|mano|hidrat|comida|cocin|guard'}], 'Si tuviste diarrea, hidratate con agua segura, lavate bien las manos y consultá en el centro de salud; avisanos qué comiste.')),
   ('Salud pública', 'Es el trabajo organizado de una sociedad para prevenir enfermedades y cuidar la salud de toda la población.'),
   'Incluye vacunas, agua potable, cloacas, controles de alimentos e información confiable. Cada persona participa cuando avisa a tiempo, sigue las indicaciones y no difunde rumores. El acceso a la atención también forma parte de la salud.',
   ['Es de todos.', 'Usa datos.', 'Previene.'])],
 'recuerda': [
  R('Brote', 'Es la aparición de varios casos relacionados en un mismo lugar y momento.', 'en un club'),
  R('Incidencia', 'Es la cantidad de casos nuevos que aparecen en un período determinado.', 'casos por semana'),
  R('Prevalencia', 'Es el total de personas que tienen una enfermedad en un momento dado.', 'casos viejos y nuevos'),
  R('Prevención', 'Es el conjunto de acciones que evitan una enfermedad o la frenan temprano.', 'vacunas y controles')]}

ACT5 = {
'1': [
 UNI('[[rotular:bacteria]] Rotulá las partes de la bacteria numeradas.', [('1', 'Cápsula'), ('2', 'Pared celular'), ('3', 'ADN circular'), ('6', 'Flagelo')], 'El ADN está libre, sin núcleo.'),
 ORD('[[etapas]] Ordená la respuesta ante una herida.', ['Entran microbios', 'Se liberan señales de alarma', 'La zona se inflama', 'Los fagocitos engullen', 'El tejido se repara'], 'De la entrada a la cicatriz.'),
 MC('Una persona que fuma tiene dañados los cilios de sus vías respiratorias. ¿Qué es esperable?', ['Que le cueste más sacar el moco con partículas.', 'Que fabrique anticuerpos sin parar.', 'Que no pueda entrar ningún microbio.'], 'Que le cueste más sacar el moco con partículas.', 'Los cilios barren.', 'analizar'),
 TAP('[[error]] Tocá la afirmación equivocada sobre las bacterias.', ['Muchas viven en el cuerpo sin dañarlo.', 'Todas las bacterias causan enfermedades.', 'No tienen núcleo.'], 1, 'Muchas son útiles.')],
'2': [
 UNI('[[rotular:virus]] Rotulá las partes del virus numeradas.', [('1', 'Espículas'), ('2', 'Envoltura'), ('3', 'Cápside'), ('4', 'Material genético')], 'Las espículas se enganchan a la célula.'),
 Q('numeric', '[[graficar:0,0;5,4;10,15;15,20|días|anticuerpos]] En este primer contacto, ¿cuántas unidades aumentaron entre el día 5 y el día 15?', {}, {'acepta': ['16']}, '20 − 4 = 16.'),
 MC('[[comparar]] ¿Qué situación da protección inmediata pero poco duradera?', ['A: | «Recibir un suero | con anticuerpos.»', 'B: | «Recibir una vacuna | del calendario.»', 'C: | «Dormir ocho horas | cada noche.»'], 'A: | «Recibir un suero | con anticuerpos.»', 'Son anticuerpos prestados.', 'analizar'),
 FB('La marca de un invasor que el cuerpo reconoce se llama ___ y la proteína que se une a ella, ___.', ['antígeno', 'anticuerpo'], 'Cerradura y llave.')],
'3': [
 CLA('[[esquema]] Ubicá cada enfermedad según su grupo.', ['Infecciosa', 'No infecciosa'], [('varicela', 0), ('cólera', 0), ('hipertensión', 1), ('celiaquía', 1)], 'Depende de si hay un agente que se transmite.'),
 ORD('[[etapas]] Ordená la cadena de contagio por un alimento.', ['El germen está en un animal', 'Contamina un alimento', 'Alguien lo come', 'El germen se multiplica', 'Aparecen los síntomas'], 'Un eslabón tras otro.'),
 MC('Nico tiene gripe y pide el antibiótico que tomó su hermana. ¿Qué respuesta es correcta?', ['No sirve contra virus y debe consultar.', 'Sirve si toma la mitad de la dosis.', 'Sirve porque en la familia funcionó.'], 'No sirve contra virus y debe consultar.', 'La gripe es viral.', 'analizar'),
 KWIA('En una casa dejan la mayonesa casera con huevo crudo fuera de la heladera. Explicá qué riesgo hay y cómo cortar la cadena.', 'El huevo puede tener bacterias como la salmonela que se multiplican sin frío; conviene usar productos pasteurizados y guardar en la heladera.', 'Se valora que nombre las bacterias y una medida concreta.')],
'4': [
 Q('numeric', '[[graficar:1,5;2,18;3,46;4,70|semanas|casos nuevos]] ¿Cuántos casos nuevos más hubo en la semana 4 que en la semana 2?', {}, {'acepta': ['52']}, '70 − 18 = 52.'),
 UNI('[[causas]] Uní cada medida con lo que corta.', [('Potabilizar el agua', 'el paso de gérmenes al beber'), ('Usar tela mosquitera', 'la picadura del vector'), ('Quedarse en casa enfermo', 'el contacto con otros'), ('Vacunarse', 'que haya personas susceptibles')], 'Cada una actúa en un eslabón.', 'analizar'),
 CLA('[[experimento]] Se quiere saber si el jabón quita más microbios que el agua sola. Ubicá cada elemento.', ['Cambia', 'Se mide', 'Queda igual'], [('Usar jabón o no', 0), ('Colonias que crecen', 1), ('El tiempo de lavado', 2), ('La misma persona', 2)], 'Solo cambia el jabón.'),
 KWIA('Una enfermedad tiene R cero igual a 4. Explicá qué significa y qué pasa si la mayoría se vacuna.', 'Cada enfermo contagiaría en promedio a cuatro personas; con muchos vacunados contagia a menos de una y el brote se apaga.', 'Se valora el promedio de cuatro y que el brote frena.')],
'5': [
 escape(MC('Relámpago. ¿Qué célula fabrica anticuerpos?', ['Linfocito B', 'Glóbulo rojo', 'Neurona'], 'Linfocito B', 'De la respuesta específica.')),
 MEM('Relámpago. Uní cada agente o defensa con su ejemplo.', [('virus', 'gripe'), ('bacteria', 'tétanos'), ('barrera', 'piel'), ('vector', 'vinchuca')], 'Los ejemplos de la misión.'),
 sopa(['VACUNA', 'ANTIGENO', 'VIRUS', 'BACTERIA', 'BROTE', 'SUERO'], 'Encontrá seis palabras de la misión.', 'Defensa y salud.'),
 TF('Relámpago. Los antibióticos sirven contra los virus.', 'Falso', 'Actúan contra bacterias.', 'error')]}

EX5 = [
 [1, MC('Lola se corta con una hoja y la zona queda roja y tibia un rato. ¿Qué está pasando?', ['Llegan defensas al lugar.', 'Se apagaron las defensas.', 'La piel dejó de tener sangre.'], 'Llegan defensas al lugar.', 'Es la inflamación.', 'analizar')],
 [1, CLA('Ubicá cada defensa en su tipo.', ['Barrera', 'Célula'], [('piel', 0), ('jugo gástrico', 0), ('fagocito', 1), ('linfocito', 1)], 'Unas frenan y otras atacan.')],
 [1, TF('La respuesta innata actúa de manera parecida contra muchos invasores distintos.', 'Verdadero', 'No es específica.')],
 [2, MC('Alguien ya tuvo varicela de chico y convive con un enfermo sin contagiarse. ¿Qué lo explica?', ['Sus células de memoria responden enseguida.', 'El virus dejó de existir.', 'La piel cambió para siempre.'], 'Sus células de memoria responden enseguida.', 'Memoria inmunológica.', 'analizar')],
 [2, ORD('Ordená cómo actúa una vacuna.', ['Se aplica el antígeno', 'Las defensas lo reconocen', 'Se fabrican anticuerpos', 'Queda memoria'], 'Entrenamiento.')],
 [2, FB('El preparado que da anticuerpos ya formados se llama ___.', ['suero'], 'Acción rápida.')],
 [3, MC('En una familia varios tienen presión alta, pero nadie la contagió. ¿Qué factor puede estar presente?', ['La herencia y hábitos compartidos', 'Un mosquito de la casa', 'Un virus en los cubiertos'], 'La herencia y hábitos compartidos', 'No es infecciosa.', 'analizar')],
 [3, UNI('Uní cada enfermedad con su agente.', [('gripe', 'virus'), ('tétanos', 'bacteria'), ('pie de atleta', 'hongo'), ('Chagas', 'protozoo')], 'Cuatro agentes.')],
 [3, TF('Cortar un solo paso de la cadena de transmisión puede evitar un contagio.', 'Verdadero', 'Sin camino no llega.')],
 [4, MC('Un pueblo registra 12 casos nuevos esta semana y había 40 en total. ¿Qué número es la incidencia?', ['12', '40', '52'], '12', 'Son los casos nuevos.', 'aplicar')],
 [4, FB('La aparición de casos relacionados en un mismo lugar se llama ___.', ['brote'], 'Antes de ser epidemia.')],
 [4, TF('Tener agua potable y cloacas es parte de la salud pública.', 'Verdadero', 'Previene muchas enfermedades.')]]

CAR5 = {
'1': car(['¿Cuáles son las primeras barreras del cuerpo contra los microorganismos?', 'Hacé un dibujo de una herida y marcá cómo actúan las defensas en orden.', 'Vero se raspa el codo y a las pocas horas está rojo e hinchado. Explicá qué significa que el cuerpo reaccione así y cuándo convendría consultar.', 'Una persona se quema una parte grande de la piel y los médicos cuidan mucho las infecciones. Explicá qué relación hay entre ambas cosas.'],
   ['La piel, las mucosas, los cilios, las lágrimas, la saliva y el ácido del estómago.', 'Entrada de microbios, señales de alarma, inflamación, fagocitos que engullen y reparación del tejido.', 'Es la inflamación, que lleva defensas; se consulta si avanza, aparece pus o hay fiebre.', 'La piel es una barrera; si falta, los microorganismos entran con facilidad y aumenta el riesgo de infección.']),
'2': car(['¿En qué se diferencian un antígeno y un anticuerpo?', 'Anotá qué vacunas figuran en tu carnet y para qué enfermedad es cada una.', 'En el primer contacto con un virus hay 20 unidades de anticuerpos y en el segundo 95. Explicá qué muestra esa diferencia.', 'Ante una picadura venenosa se usa suero y no vacuna. Compará qué aporta cada uno y justificá por qué se elige así.'],
   ['El antígeno es la marca ajena y el anticuerpo es la proteína propia que se une a ella.', 'Un registro con las vacunas del carnet y la enfermedad que previene cada una, pidiendo ayuda a un adulto.', 'Muestra la memoria inmunológica: la segunda respuesta es mayor y más rápida gracias a las células de memoria.', 'El suero trae anticuerpos listos y actúa ya; la vacuna tarda en generar defensas y sirve para prevenir.']),
'3': car(['¿Qué distingue a una enfermedad infecciosa de una no infecciosa?', 'Armá una tabla con cuatro enfermedades, su causa y una forma de prevenirlas.', 'En un comedor varios chicos tienen diarrea después de comer lo mismo. Explicá cómo pudo transmitirse y qué habría cortado la cadena.', 'Dos personas tienen antecedentes de diabetes: una se mueve a diario y otra casi nunca. Compará sus riesgos y explicá por qué no hay certeza.'],
   ['La infecciosa la produce un agente que puede transmitirse; la no infecciosa no pasa de persona a persona.', 'Ejemplo: gripe, virus, vacuna; tétanos, bacteria, vacuna; asma, varias causas, evitar humo; anemia, poco hierro, buena dieta.', 'Probablemente por un alimento o agua contaminados; lavarse las manos, cocinar bien y conservar en frío lo evitaban.', 'La que se mueve tiene menos riesgo, pero la herencia y otros factores también influyen, así que nada está asegurado.']),
'4': car(['¿Qué estudia la epidemiología y en qué se diferencia de atender a un paciente?', 'Averiguá qué hace el centro de salud de tu barrio para prevenir enfermedades.', 'Un brote pasa de 5 casos a 18 y luego a 46 en tres semanas. Explicá qué muestra esa tendencia y qué harías.', 'Dos pueblos tienen 50 casos cada uno: uno con 500 habitantes y otro con 10000. Compará la situación y justificá cuál preocupa más.'],
   ['Estudia cómo se distribuyen las enfermedades en poblaciones para prevenirlas, no solo a una persona.', 'Ejemplo: vacunación, controles, charlas y consejos sobre agua y mosquitos, con la fuente de la información.', 'Los casos crecen rápido; conviene buscar el origen, avisar a salud y reforzar medidas para cortar contagios.', 'Preocupa el de 500: son diez de cada cien, mientras que en el otro es medio caso de cada cien.'])}

# ===== MISIÓN 6 · REPRODUCCIÓN HUMANA Y SEXUALIDAD
L6 = {}
L6['1'] = {'temas': [
 T('El camino del óvulo',
   m('recorrido', items=[{'nombre': 'El recorrido de un óvulo', 'ficha': '🟠', 'est': [['Ovario', '🥚', 'un óvulo madura y es liberado', 'recién liberado'], ['Trompa', '➡️', 'avanza empujado por cilios; acá puede unirse a un espermatozoide', 'en viaje'], ['Útero', '🏠', 'llega a la cavidad, cuya capa interna está preparada', 'en el útero'], ['Vagina', '⬇️', 'si no hubo fecundación, se elimina con la menstruación', 'eliminado']]}]),
   m('recorrido_x', consigna='Ordená el camino del óvulo.', items=[{'nombre': 'El recorrido de un óvulo sin fecundar', 'ficha': '🟠', 'est': [['Ovario', '🥚', 'madura', ''], ['Trompa', '➡️', 'viaja', ''], ['Útero', '🏠', 'llega', ''], ['Vagina', '⬇️', 'sale', '']]}]),
   ('Aparato reproductor femenino', 'Está formado por los ovarios, las trompas de Falopio, el útero y la vagina, además de la vulva.'),
   'Los ovarios cumplen dos tareas: madurar óvulos y fabricar hormonas. Las trompas los conducen hacia el útero, un órgano muscular que puede alojar un embarazo. Nombrar cada parte correctamente ayuda a explicar una molestia en una consulta.',
   ['Ovarios: óvulos y hormonas.', 'Trompas: conducen.', 'Útero: aloja.']),
 T('Órganos y tareas del varón',
   tabla('Aparato reproductor masculino', ['Órgano', 'Dónde está', 'Tarea'], [['Testículos', 'en el escroto', 'espermatozoides y testosterona'], ['Epidídimo', 'sobre cada testículo', 'maduración'], ['Conducto deferente', 'hacia la uretra', 'transporte'], ['Glándulas', 'junto a la vejiga', 'líquido del semen'], ['Pene', 'externo', 'salida por la uretra']], 'Cada órgano cumple un paso del mismo camino.'),
   unir('Uní cada órgano con su tarea.', [('Testículos', 'fabrican espermatozoides'), ('Epidídimo', 'los madura y guarda'), ('Conducto deferente', 'los transporta'), ('Próstata', 'aporta líquido')], [('Ovarios', 'maduran óvulos'), ('Trompas', 'lugar de fecundación'), ('Útero', 'aloja el embarazo'), ('Vulva', 'parte externa')]),
   ('Aparato reproductor masculino', 'Está formado por los testículos, los conductos, las glándulas anexas y el pene, que es un órgano externo.'),
   'Los testículos están fuera del abdomen porque los espermatozoides se forman mejor a una temperatura algo menor. El líquido de las glándulas los nutre y los transporta. Un dolor o un bulto nuevo en la zona se consulta sin vergüenza.',
   ['Testículos: producen.', 'Conductos: transportan.', 'Glándulas: aportan líquido.']),
 T('Pubertad y cambios',
   colores(('Cuerpo', 'En la pubertad {{se activan las hormonas|causas}} y aparecen {{vello, estirón y cambios en la piel|cambios del cuerpo}}.'), ('Emociones', 'También hay {{cambios de ánimo|cambios emocionales}} y {{más necesidad de intimidad|cambios emocionales}}.'), ('Cuidado', 'Conviene {{preguntar a un adulto de confianza|cuidados}} y {{respetar los ritmos de cada uno|cuidados}}.')),
   clas('¿Qué hormona o gameto corresponde a cada órgano?', ['Ovarios', 'Testículos', 'Los dos'], [['Óvulos', 0], ['Estrógenos', 0], ['Espermatozoides', 1], ['Testosterona en mayor cantidad', 1], ['Producen gametos', 2], ['Producen hormonas', 2]]),
   ('Pubertad', 'Es la etapa en la que las hormonas producen cambios en el cuerpo y este adquiere la capacidad de reproducirse.'),
   'Empieza y avanza a edades distintas en cada persona, por eso las comparaciones no sirven. Además de los cambios físicos hay cambios en las emociones y en la forma de vincularse. La sexualidad abarca también el respeto, los afectos y el cuidado.',
   ['Cada uno a su ritmo.', 'Cambia cuerpo y ánimo.', 'El respeto es central.'])],
 'recuerda': [
  R('Gameto', 'Es la célula sexual que lleva la mitad de la información genética.', 'óvulo o espermatozoide'),
  R('Útero', 'Es el órgano muscular donde puede implantarse y crecer un embarazo.', 'muy elástico'),
  R('Testículos', 'Son las dos glándulas que fabrican los espermatozoides y también la hormona testosterona.', 'dentro del escroto'),
  R('Trompas de Falopio', 'Son los conductos que llevan el óvulo desde el ovario hasta el útero.', 'ahí se fecunda')]}
L6['2'] = {'temas': [
 T('Las fases del ciclo',
   m('ciclo', items=[cic('Ciclo', ('Menstruación', '🩸', 'se desprende la capa interna del útero'), ('Folicular', '🌱', 'un óvulo madura y la capa vuelve a crecer'), ('Ovulación', '🟠', 'el óvulo sale del ovario'), ('Lútea', '🛏️', 'la capa queda preparada por si hay embarazo'))]),
   orden('Ordená lo que ocurre desde el primer día de sangrado.', ['Empieza la menstruación', 'Madura un folículo', 'Ocurre la ovulación', 'La capa uterina queda lista', 'Sin embarazo vuelve a sangrar'], ['Baja la progesterona', 'Se desprende la capa', 'Suben los estrógenos', 'Hay un pico de LH', 'Sale el óvulo']),
   ('Ciclo menstrual', 'Es el conjunto de cambios de ovarios y útero que va desde un primer día de sangrado hasta el siguiente.'),
   'La duración se cuenta en días y no es igual para todas las personas. Durante los primeros años suele ser irregular. Anotar las fechas y las molestias sirve para conocerse y para contar datos concretos en una consulta médica.',
   ['Empieza con el sangrado.', 'Tiene ovulación.', 'Se repite.']),
 T('Las hormonas en el tiempo',
   m('grafico', items=[gr('Progesterona durante un ciclo de 28 días', 'día del ciclo', 'progesterona (unidades)', [{'n': 'progesterona', 'pts': [[1, 1], [7, 1], [14, 3], [21, 15], [28, 2]]}], [], 'Sube después de la ovulación y cae antes del sangrado.')]),
   m('grafico_x', consigna='Leé el gráfico hormonal.', items=[gr('LH alrededor de la ovulación', 'día del ciclo', 'LH (unidades)', [{'n': 'LH', 'pts': [[10, 10], [12, 15], [14, 60], [16, 12], [18, 9]]}], [], 'Un pico breve dispara la ovulación.'), gr('Estrógenos en la primera mitad', 'día del ciclo', 'estrógenos (unidades)', [{'n': 'estrógenos', 'pts': [[2, 20], [5, 35], [8, 80], [11, 150], [13, 200]]}], [], 'Crecen mientras madura el folículo.')]),
   ('Control hormonal', 'La hipófisis y los ovarios se comunican por hormonas que suben y bajan y ordenan cada fase.'),
   'La FSH hace madurar folículos y la LH provoca la ovulación. Los estrógenos reconstruyen la capa del útero y la progesterona la mantiene. Cuando esta última cae porque no hubo embarazo, aparece la menstruación siguiente.',
   ['FSH y LH: hipófisis.', 'Estrógenos y progesterona: ovario.', 'Suben y bajan.']),
 T('La formación de espermatozoides',
   m('recorrido', items=[{'nombre': 'De célula inicial a espermatozoide maduro', 'ficha': '🔬', 'est': [['Testículo', '🧫', 'una célula inicial se divide y reduce su información a la mitad', 'en formación'], ['Cola', '〰️', 'la célula se alarga y desarrolla el flagelo', 'con cola'], ['Epidídimo', '⏳', 'completa su maduración y aprende a nadar', 'maduro'], ['Conducto', '➡️', 'avanza hacia la uretra', 'en camino'], ['Semen', '💧', 'se mezcla con el líquido de las glándulas', 'listo']]}]),
   eleg('Elegí la explicación correcta.', [('Un joven pregunta por qué los testículos quedan fuera del abdomen.', ['Porque se forman mejor con menos temperatura', 'Porque necesitan más calor', 'Porque no reciben sangre'], 'El escroto regula la temperatura.'), ('Se quiere saber desde cuándo se producen espermatozoides.', ['Desde la pubertad y de forma continua', 'Desde el nacimiento una sola vez', 'Una vez por mes como el óvulo'], 'No sigue un ciclo mensual.'), ('Hay espermatozoides que no llegan a salir.', ['El cuerpo los reabsorbe', 'Se acumulan para siempre', 'Se convierten en hormonas'], 'No se juntan sin límite.')]),
   ('Espermatogénesis', 'Es el proceso continuo por el que en los testículos se forman espermatozoides a partir de células iniciales.'),
   'Lleva más de dos meses desde que comienza hasta que hay un gameto maduro. Por eso algunos hábitos, como fumar, o la fiebre alta pueden afectar la calidad semanas después. La producción comienza en la pubertad y se mantiene durante la vida adulta.',
   ['Es continua.', 'Tarda más de dos meses.', 'La temperatura importa.'])],
 'recuerda': [
  R('Ovulación', 'Es la salida de un óvulo maduro desde el ovario hacia la trompa.', 'una por ciclo'),
  R('Progesterona', 'Es la hormona que mantiene preparada la capa interna del útero.', 'sube tras ovular'),
  R('LH', 'Es la hormona de la hipófisis cuyo pico provoca la ovulación.', 'pico a mitad'),
  R('Espermatogénesis', 'Es la producción de espermatozoides que ocurre sin pausa desde la pubertad.', 'en los testículos')]}
L6['3'] = {'temas': [
 T('Cómo crece en el útero',
   m('grafico', items=[gr('Largo aproximado durante el embarazo', 'semana', 'largo (cm)', [{'n': 'largo', 'pts': [[8, 2], [12, 6], [20, 25], [28, 37], [36, 47], [40, 50]]}], [], 'El crecimiento es muy rápido en la mitad del embarazo.')]),
   m('grafico_x', consigna='Leé el crecimiento en el gráfico.', items=[gr('Masa aproximada del feto', 'semana', 'masa (gramos)', [{'n': 'masa', 'pts': [[20, 300], [24, 600], [28, 1000], [32, 1700], [36, 2600], [40, 3400]]}], [], 'Gana más masa en las últimas semanas.'), gr('Controles acumulados de un embarazo', 'mes', 'controles', [{'n': 'controles', 'pts': [[2, 1], [4, 3], [6, 5], [8, 7], [9, 9]]}], [], 'Los controles se repiten a lo largo del embarazo.')]),
   ('Desarrollo prenatal', 'Es el conjunto de cambios que ocurren desde la implantación hasta el nacimiento dentro del útero.'),
   'En las primeras ocho semanas se forman los órganos principales, y por eso es una etapa muy sensible. En los meses que siguen predomina el crecimiento del feto. Las medidas son aproximadas y cada embarazo se sigue con controles hechos por profesionales de la salud.',
   ['Primero se forman órganos.', 'Después crece.', 'Se controla.']),
 T('Del parto a los primeros días',
   transf('Parto', ('Inicio', 'El embarazo llega a término.', '¿Qué ocurre en cada etapa?', [('Primero {{el cuello del útero se abre}}', 'Se llama dilatación.'), ('Después {{sale el bebé}}', 'Las contracciones empujan.'), ('Al final {{se expulsa la placenta}}', 'Se llama alumbramiento.')], 'El parto tiene etapas ordenadas y acompañamiento profesional.')),
   orden('Ordená las etapas.', ['Comienzan contracciones regulares', 'Se dilata el cuello', 'Nace el bebé', 'Sale la placenta'], ['Fecundación', 'División del cigoto', 'Implantación', 'Etapa de embrión', 'Etapa de feto']),
   ('Parto', 'Es el proceso por el que el bebé sale del útero, por vía vaginal o mediante una cirugía llamada cesárea.'),
   'La persona gestante tiene derecho a recibir información, a estar acompañada y a un trato respetuoso. Después del nacimiento, la lactancia aporta alimento y anticuerpos. Cuando no es posible, existen otras formas seguras de alimentar al bebé.',
   ['Tiene etapas.', 'Hay derechos.', 'Se acompaña.']),
 T('Lo que atraviesa la placenta',
   m('recorrido', items=[{'nombre': 'El viaje del oxígeno hasta el feto', 'ficha': '🫧', 'est': [['Pulmones', '🫁', 'la persona gestante incorpora oxígeno al respirar', 'en el aire'], ['Sangre materna', '🩸', 'el oxígeno viaja unido a los glóbulos rojos', 'en la sangre'], ['Placenta', '🔄', 'cruza al lado del feto sin que las sangres se mezclen', 'intercambio'], ['Cordón', '🪢', 'una vena del cordón lo lleva hacia el feto', 'en camino'], ['Feto', '👶', 'sus células lo usan para obtener energía', 'usado']]}]),
   bcomp('Completá sobre el intercambio.', 'La [[placenta]] comunica sin mezclar las [[sangres]].', 'El [[cordón]] umbilical lleva [[oxígeno]] y nutrientes hasta el [[feto]].'),
   ('Placenta', 'Es el órgano temporal que se forma en el útero y permite el intercambio de sustancias durante el embarazo.'),
   'Lo que consume la persona gestante puede llegar al feto. Por eso no hay una cantidad segura de alcohol durante el embarazo, y los remedios se toman solo con indicación. El cuidado también es tarea de quienes la rodean.',
   ['Intercambia sin mezclar.', 'No frena todo.', 'Cero alcohol.'])],
 'recuerda': [
  R('Cigoto', 'Es la primera célula que resulta de la unión de los dos gametos.', 'información completa'),
  R('Implantación', 'Es el momento en que el blastocisto se adhiere a la pared del útero.', 'una semana después'),
  R('Embrión', 'Es el nombre del ser en desarrollo durante las primeras ocho semanas.', 'forma los órganos'),
  R('Feto', 'Es el nombre del ser en desarrollo desde la novena semana hasta nacer.', 'crece y madura')]}
L6['4'] = {'temas': [
 T('Cada método, su forma de actuar',
   colores(('Preservativo', 'El preservativo {{impide el contacto|mecanismos}}, se usa {{una sola vez|modos de uso}} y {{previene ITS|beneficios}}.'), ('Implante', 'El implante {{libera hormonas|mecanismos}}, lo coloca {{un profesional|modos de uso}} y {{dura varios años|beneficios}}.'), ('DIU', 'El DIU {{actúa dentro del útero|mecanismos}}, lo coloca {{un profesional|modos de uso}} y {{es de larga duración|beneficios}}.')),
   clas('¿De qué tipo es cada método?', ['Barrera', 'Hormonal', 'Intrauterino'], [['Preservativo peneano', 0], ['Preservativo vaginal', 0], ['Pastilla diaria', 1], ['Inyección mensual', 1], ['DIU de cobre', 2], ['Sistema intrauterino', 2]]),
   ('Método anticonceptivo', 'Es un recurso que permite evitar un embarazo, ya sea impidiendo la fecundación o frenando la ovulación.'),
   'No hay un método mejor para todas las personas. La elección depende de la salud, de la edad y de lo que cada quien necesita, y conviene conversarla en una consulta. En los centros de salud se entregan sin costo y con reserva.',
   ['Hay varios.', 'Se elige con información.', 'Se consigue gratis.']),
 T('Probar una barrera',
   m('experimento', items=[ex_('¿Un guante evita que la brillantina pase al dar la mano?', 'Con guante no quedará brillantina en la piel.', 'usar o no guante', 'los puntos de brillantina en la piel', 'la misma brillantina y el mismo saludo', ['🧤', 'con guante', 0], ['✋', 'sin guante', 35], 'puntos', 'La barrera evitó el paso: es un modelo de cómo una barrera corta un contagio.')]),
   m('experimento_x', consigna='Reconocé las variables de cada prueba de clase.', items=[ex_('¿Un globo con aceite resiste menos que uno seco?', '', 'poner o no aceite', 'cuánto aire aguanta antes de romperse', 'el mismo tipo de globo', ['', '', 0], ['', '', 0], '', ''), ex_('¿El calor daña un guante de látex guardado?', '', 'el lugar donde se guarda', 'las grietas al estirarlo', 'la misma marca y el mismo tiempo', ['', '', 0], ['', '', 0], '', '')]),
   ('Protección de barrera', 'Es la que pone un material entre los cuerpos para que no pasen fluidos con microorganismos.'),
   'El preservativo es el único método que además reduce mucho el riesgo de infecciones de transmisión sexual. Para que funcione se revisa la fecha de vencimiento, se guarda lejos del calor y se usa desde el principio. Tampoco se debe combinar con productos que tengan aceite.',
   ['Separa fluidos.', 'Se usa bien desde el inicio.', 'Se guarda sin calor.']),
 T('Decidir con respeto',
   revis(('Consejo entre amigos', 'Si la otra persona no dijo que no, está de acuerdo. Además, si se ve sana, no tiene ninguna infección.', [('¿El silencio es un sí?', False, 'El consentimiento es un sí libre y claro.'), ('¿Se puede ver a simple vista una ITS?', False, 'Muchas no dan síntomas.'), ('¿Se puede cambiar de opinión?', True, 'Sí, en cualquier momento.')], 'Solo hay acuerdo con un sí libre, que puede retirarse cuando se quiera, y las infecciones se descartan con análisis.')),
   escr('Escribí una respuesta cuidadosa.', ('Una compañera te cuenta que alguien le insiste para que le mande fotos íntimas. ¿Qué le decís?', [{'txt': 'Decís que puede negarse o que no es su culpa', 're': 'no|culpa|derecho|obligad'}, {'txt': 'Proponés pedir ayuda', 're': 'adult|ayuda|confianza|profe|familia|137'}], 'No estás obligada y no es tu culpa; guardá los mensajes, no respondas y hablemos con un adulto de confianza. También podés llamar a la línea 137.')),
   ('Consentimiento', 'Es el acuerdo libre, claro y reversible de una persona, sin presiones, engaños ni miedo de por medio.'),
   'Vale también para besos, caricias e imágenes. Nadie está obligado a nada por ser pareja o amigo. La Educación Sexual Integral es un derecho en las escuelas argentinas y ayuda a reconocer situaciones de abuso y a pedir ayuda.',
   ['Libre y claro.', 'Se puede retirar.', 'Pedir ayuda vale.'])],
 'recuerda': [
  R('Doble protección', 'Es usar preservativo junto con otro método para cubrir embarazo e infecciones.', 'preservativo más pastilla'),
  R('ITS', 'Son las infecciones que se transmiten principalmente por las relaciones sexuales.', 'VIH y sífilis'),
  R('Emergencia', 'Es la anticoncepción que se usa después, solo como recurso excepcional.', 'cuanto antes mejor'),
  R('Consentimiento', 'Es el sí libre y claro que puede retirarse en cualquier momento.', 'sin presiones')]}

ACT6 = {
'1': [
 ORD('[[etapas]] Ordená el camino de un óvulo que no se fecunda.', ['Ovario', 'Trompa de Falopio', 'Útero', 'Vagina'], 'De donde madura a donde sale.'),
 CLA('[[esquema]] Ubicá cada órgano en su aparato.', ['Femenino', 'Masculino'], [('ovarios', 0), ('útero', 0), ('epidídimo', 1), ('próstata', 1)], 'Cada aparato tiene los suyos.'),
 MC('A un varón le operan los conductos deferentes para no tener hijos. ¿Qué es lo que deja de pasar?', ['Que los espermatozoides lleguen al semen.', 'Que fabrique testosterona.', 'Que pueda orinar.'], 'Que los espermatozoides lleguen al semen.', 'Se corta el transporte.', 'analizar'),
 TAP('[[error]] Tocá la afirmación equivocada sobre la pubertad.', ['Las hormonas producen cambios.', 'Empieza el mismo día para todos.', 'También cambian las emociones.'], 1, 'Cada persona tiene su ritmo.')],
'2': [
 ORD('[[etapas]] Ordená las fases desde el primer día de sangrado.', ['Menstruación', 'Fase folicular', 'Ovulación', 'Fase lútea'], 'Se repiten en ciclo.'),
 Q('numeric', '[[graficar:1,1;7,1;14,3;21,15|día del ciclo|progesterona]] ¿Cuántas unidades subió la progesterona entre el día 14 y el 21?', {}, {'acepta': ['12']}, '15 − 3 = 12.'),
 MC('[[comparar]] ¿Cuál describe la producción de gametos en los testículos?', ['A: | «Continua desde | la pubertad.»', 'B: | «Uno por ciclo | cada mes.»', 'C: | «Toda de una vez | antes de nacer.»'], 'A: | «Continua desde | la pubertad.»', 'No sigue un ciclo mensual.', 'analizar'),
 KWIA('Sofía anota que sus ciclos duraron 26, 34 y 29 días en su primer año. Explicá si eso es esperable y qué haría que consulte.', 'Es esperable que en los primeros años varíen; conviene consultar si hay dolor muy fuerte, sangrado muy abundante o pasan meses sin menstruar.', 'Se valora que diga que la variación es común y una señal de consulta.')],
'3': [
 ORD('[[secuencia]] Ordená el comienzo del desarrollo.', ['Fecundación', 'Cigoto', 'Blastocisto', 'Implantación', 'Embrión'], 'De la unión a la implantación.'),
 CLA('[[experimento]] Se estudia si fumar durante el embarazo se asocia con menor peso al nacer. Ubicá cada dato.', ['Cambia', 'Se mide', 'Queda igual'], [('Fumar o no fumar', 0), ('Peso al nacer', 1), ('Semanas de embarazo comparadas', 2), ('Edad de las personas', 2)], 'Se comparan grupos parecidos.'),
 UNI('[[causas]] Uní cada estructura con lo que hace posible.', [('placenta', 'intercambiar sustancias'), ('cordón umbilical', 'conectar con el feto'), ('líquido amniótico', 'amortiguar golpes'), ('útero', 'contraerse en el parto')], 'Cada una sostiene una tarea.', 'analizar'),
 FB('Hasta la semana ocho se habla de ___ y después, de ___.', ['embrión', 'feto'], 'Cambia el nombre.')],
'4': [
 CLA('[[esquema]] Ubicá cada método según lo que previene.', ['Embarazo e ITS', 'Solo embarazo'], [('preservativo peneano', 0), ('preservativo vaginal', 0), ('pastilla', 1), ('implante', 1)], 'La barrera cubre las dos cosas.'),
 MC('[[comparar]] ¿Qué situación muestra consentimiento?', ['A: | «Dice sí con ganas | y puede frenar.»', 'B: | «Acepta por miedo | a que se enojen.»', 'C: | «No contesta porque | está dormida.»'], 'A: | «Dice sí con ganas | y puede frenar.»', 'Libre, claro y reversible.', 'analizar'),
 TAP('[[error]] Tocá la frase equivocada.', ['Muchas ITS no dan síntomas.', 'La pastilla protege contra el VIH.', 'El preservativo se usa una sola vez.'], 1, 'La pastilla no frena infecciones.'),
 KWIA('Alguien guarda un preservativo en la billetera durante meses, al sol. Explicá por qué no conviene usarlo.', 'El calor y el roce dañan el látex y puede romperse, además hay que revisar el vencimiento y usar uno bien guardado.', 'Se valora que nombre el daño del material y la rotura.')],
'5': [
 escape(MC('Relámpago. ¿Dónde suele ocurrir la fecundación?', ['Trompa de Falopio', 'Vagina', 'Ovario'], 'Trompa de Falopio', 'Camino al útero.')),
 MEM('Relámpago. Uní cada palabra con su pista.', [('óvulo', 'ovario'), ('espermatozoide', 'testículo'), ('placenta', 'intercambio'), ('preservativo', 'barrera')], 'Las claves de la misión.'),
 sopa(['OVARIO', 'UTERO', 'CIGOTO', 'PLACENTA', 'EMBRION', 'PUBERTAD'], 'Encontrá seis palabras de la misión.', 'Reproducción humana.'),
 TF('Relámpago. El silencio de una persona significa que está de acuerdo.', 'Falso', 'Hace falta un sí libre.', 'error')]}

EX6 = [
 [1, MC('En una ecografía se ve el órgano muscular donde crece un embarazo. ¿Cuál es?', ['Útero', 'Ovario', 'Vejiga'], 'Útero', 'Es elástico y muscular.', 'aplicar')],
 [1, UNI('Uní cada órgano con su tarea.', [('ovario', 'madurar óvulos'), ('testículo', 'formar espermatozoides'), ('epidídimo', 'madurarlos')], 'Producir y madurar.')],
 [1, TF('Cada gameto lleva la mitad de la información genética.', 'Verdadero', 'Juntos la completan.')],
 [2, MC('El ciclo de Ana dura 32 días y el de su amiga 26. ¿Qué se puede concluir?', ['Que la duración varía entre personas.', 'Que una de las dos está enferma.', 'Que ninguna ovula.'], 'Que la duración varía entre personas.', 'Hay un rango habitual.', 'analizar')],
 [2, ORD('Ordená la formación de un espermatozoide.', ['Célula inicial', 'División', 'Desarrollo de la cola', 'Maduración en el epidídimo'], 'Proceso continuo.')],
 [2, FB('El pico de la hormona ___ provoca la ovulación.', ['LH'], 'De la hipófisis.')],
 [3, MC('Una persona gestante pregunta cuánto alcohol puede tomar. ¿Qué respuesta es correcta?', ['Ninguno, porque atraviesa la placenta.', 'Una copa por día.', 'Todo el que quiera después del tercer mes.'], 'Ninguno, porque atraviesa la placenta.', 'No hay cantidad segura.', 'analizar')],
 [3, ORD('Ordená las etapas del parto.', ['Dilatación', 'Nacimiento', 'Salida de la placenta'], 'Tres momentos.')],
 [3, TF('La sangre de la persona gestante y la del feto se mezclan en la placenta.', 'Falso', 'Se intercambian sustancias sin mezclarse.')],
 [4, MC('Una pareja adulta quiere evitar un embarazo y también infecciones. ¿Qué le conviene?', ['Preservativo más otro método', 'Solo la pastilla', 'Contar los días del ciclo'], 'Preservativo más otro método', 'Doble protección.', 'aplicar')],
 [4, FB('El único método que además previene ITS es el ___.', ['preservativo'], 'Es de barrera.')],
 [4, TF('El consentimiento se puede retirar en cualquier momento.', 'Verdadero', 'Es reversible.')]]

CAR6 = {
'1': car(['¿Qué órganos forman cada aparato reproductor?', 'Armá una tabla con cuatro órganos, el aparato al que pertenecen y su función.', 'Un médico explica que un testículo no bajó al escroto en un bebé. Explicá por qué la temperatura hace que sea importante tratarlo.', 'Dos compañeros empiezan la pubertad con dos años de diferencia y uno se preocupa. Compará sus situaciones y explicá qué le dirías.'],
   ['Femenino: ovarios, trompas, útero, vagina y vulva. Masculino: testículos, conductos, glándulas y pene.', 'Ejemplo: ovario, femenino, madura óvulos; trompa, conduce; testículo, masculino, produce; próstata, aporta líquido.', 'Los espermatozoides necesitan menos temperatura que la del abdomen; si queda adentro puede afectarse la producción.', 'Cada persona tiene su ritmo y ambas suelen ser normales; si hay dudas, puede consultar con un profesional.']),
'2': car(['¿Qué fases tiene el ciclo menstrual y qué ocurre en cada una?', 'Dibujá una línea de 28 días y marcá en ella las fases del ciclo.', 'La progesterona sube después de la ovulación y cae sobre el final del ciclo. Explicá qué relación tiene la caída de la progesterona con la menstruación.', 'Se comparan óvulos y espermatozoides en cantidad, tamaño y ritmo de producción. Compará los dos procesos y justificá la diferencia principal.'],
   ['Menstruación, folicular, ovulación y lútea, con sangrado, maduración, salida del óvulo y preparación del útero.', 'Una línea con sangrado al comienzo, maduración, ovulación cerca del medio y fase lútea hasta el final.', 'La progesterona sostiene la capa del útero; cuando baja sin embarazo, esa capa se desprende y sangra.', 'El óvulo es grande y madura de a uno por ciclo; los espermatozoides son pequeños, millones y producidos sin pausa.']),
'3': car(['¿Qué diferencia hay entre un cigoto, un embrión y un feto?', 'Hacé un esquema de la placenta y marcá con flechas qué pasa en cada sentido.', 'Las primeras ocho semanas se consideran muy sensibles. Explicá por qué un remedio tomado sin indicación puede ser riesgoso en esa etapa.', 'El feto no respira aire ni come por la boca. Explicá qué relación hay entre la placenta y esas dos necesidades.'],
   ['El cigoto es la primera célula, el embrión llega hasta la semana ocho y después se llama feto.', 'Hacia el feto: oxígeno y nutrientes; desde el feto: dióxido de carbono y desechos, sin mezclar sangres.', 'Se están formando los órganos y algunas sustancias atraviesan la placenta y pueden alterar su desarrollo.', 'La placenta le entrega oxígeno y nutrientes desde la sangre materna y retira lo que necesita eliminar.']),
'4': car(['¿Por qué el preservativo cumple una función que la pastilla no cumple?', 'Averiguá dónde queda el centro de salud más cercano y qué atiende sobre salud sexual.', 'Un chico cree que si su pareja se ve sana no hay riesgo de infecciones. Explicá por qué esa idea es equivocada.', 'Una persona dice que sí al principio y después pide frenar. Explicá qué significa el consentimiento en ese caso y qué corresponde hacer.'],
   ['Es una barrera que evita el contacto de fluidos, así que previene infecciones además del embarazo.', 'Un dato con el nombre del lugar, el horario y los servicios, como consejería y entrega de métodos.', 'Muchas infecciones no dan síntomas; solo un análisis puede detectarlas, por eso se usa preservativo y se hacen controles.', 'El sí se puede retirar en cualquier momento; corresponde frenar enseguida, sin insistir ni enojarse.'])}

guardar('contenido/naturales-2/mision-5/mision-5.json', L5, ajustes=ajustes(ACT5, EX5, CAR5, 'Nivel jefe: defensa y salud'))
guardar('contenido/naturales-2/mision-6/mision-6.json', L6, ajustes=ajustes(ACT6, EX6, CAR6, 'Nivel jefe: reproducción humana y sexualidad'))
