# -*- coding: utf-8 -*-
# Ciencias Naturales Integradas II (Avanzado, Año 2) · Misiones 1 y 2: lección interactiva (reemplaza al PDF), 4 actividades por nivel, 4 generales, examen y carpeta nueva.
# Escrito en sesión. La carpeta se reescribe (consignas para hacer en papel, sin referirse al PDF).
import sys, random
sys.path.insert(0, 'tools/interactiva'); from armar import *

AZ = random.Random(4212)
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

# ===== MISIÓN 1 · VOLVER A LA INVESTIGACIÓN (profundiza el método visto en 1º: estado del conocimiento, plan, modelos, lectura)
L1 = {}
L1['1'] = {'temas': [
 T('Saber, creer, preguntar',
   tabla('El bebedero del curso', ['Frase', 'Tipo', 'Por qué'], [['El agua sale tibia al mediodía: 26 °C medidos.', 'Dato', 'Hay una medición.'], ['Seguro que el caño pasa al sol.', 'Suposición', 'Nadie lo revisó.'], ['¿A qué hora empieza a entibiarse?', 'Pregunta abierta', 'Todavía no se midió.']], 'Antes de investigar, cada frase va a su lugar.'),
   clas('Ubicá cada frase sobre la biblioteca del colegio.', ['Dato comprobado', 'Suposición', 'Pregunta abierta'], [['Ayer se prestaron 14 libros, según la planilla', 0], ['El termómetro marcó 29 grados a las 15', 0], ['Los de primero leen menos, me imagino', 1], ['Debe haber humedad por la ventana', 1], ['¿Qué estante junta más polvo?', 2], ['¿Cuánta luz llega a las mesas?', 2]]),
   ('Estado del conocimiento', 'Es el resumen de lo que ya está respaldado por pruebas sobre un tema y de lo que todavía falta averiguar.'),
   'Antes de empezar una investigación conviene ordenar lo que circula. Un dato tiene una observación o una medición detrás. Una suposición suena lógica, pero nadie la comprobó. Lo que no se sabe se escribe como pregunta, y esa pregunta guía el trabajo.',
   ['Dato: tiene pruebas.', 'Suposición: falta comprobar.', 'Pregunta abierta: se investiga.']),
 T('Preguntas que se pueden responder',
   colores(('Sombra', '{{¿Cuántos grados de diferencia hay|se responde midiendo}} {{entre el patio al sol y a la sombra|dice qué se compara}}?'), ('Ruido', '{{¿En qué recreo|delimita el momento}} {{se registran más decibeles|se puede medir}}?'), ('Gusto', '{{¿Es lindo|es una opinión}} {{el patio de la escuela|no hay instrumento que lo mida}}?')),
   mx('Tocá las preguntas que se pueden responder observando o midiendo.', '[[¿Cuánta agua pierde la canilla en una hora?|1]] [[¿Está bien gastar agua?|0]] [[¿Qué maceta se seca antes?|1]] [[¿Es la planta más linda?|0]]', '[[¿A qué temperatura está el aula a las ocho?|1]] [[¿Debería gustarnos el frío?|0]] [[¿Cuántas aves llegan al comedero?|1]] [[¿Quién tiene razón siempre?|0]]'),
   ('Pregunta investigable', 'Es la que puede responderse con observaciones o mediciones, porque dice qué se quiere comparar, contar o medir.'),
   'Las preguntas de gusto o de valor son importantes, pero no se resuelven con un instrumento. Para volver investigable una duda general conviene precisar qué se mide, dónde y cuándo. Así cualquiera puede repetir la búsqueda y comparar resultados.',
   ['Dice qué se mide.', 'Indica dónde o cuándo.', 'No pide una opinión.']),
 T('Buscar y anotar fuentes',
   m('ciclo', items=[cic('Saber', ('Pregunta', '❓', 'se escribe lo que no se sabe'), ('Búsqueda', '📚', 'se consultan textos con autor y personas que conocen el tema'), ('Contraste', '⚖️', 'se comparan las fuentes entre sí y con las propias observaciones'), ('Nueva duda', '💡', 'la respuesta abre otra pregunta'))]),
   eleg('Elegí la opción que mejor cuida la información.', [('Querés saber cuándo se plantó el árbol de la plaza.', ['Consultar el archivo municipal y anotar el origen.', 'Usar lo primero que aparezca sin autor.', 'Inventar una fecha probable.'], 'Buscá una fuente identificable.'), ('Dos páginas dan cifras distintas sobre la altura de un cerro.', ['Buscar una tercera fuente oficial y registrar las dos.', 'Quedarte con la cifra más grande.', 'Promediar sin decir nada.'], 'Se contrasta antes de elegir.'), ('Un vecino recuerda inundaciones de hace años.', ['Anotar que es su recuerdo y buscar registros.', 'Darlo por comprobado.', 'Descartarlo sin escucharlo.'], 'Es útil, pero se contrasta.')]),
   ('Fuente confiable', 'Es la que permite saber quién produjo la información, cuándo lo hizo y en qué se basó para afirmarlo.'),
   'Cualquier fuente, incluso una seria, puede tener errores o datos viejos. Por eso se contrastan varias y se anota el origen de cada dato, para que otra persona pueda revisarlo. El conocimiento no queda cerrado: cada respuesta suele abrir preguntas nuevas.',
   ['Autor o institución identificable.', 'Fecha de la información.', 'Se contrasta con otras.'])],
 'recuerda': [
  R('Estado del conocimiento', 'Resume lo que ya tiene pruebas sobre un tema y lo que falta averiguar.', 'El bebedero sale a 26 °C.'),
  R('Suposición', 'Es una explicación posible que todavía nadie puso a prueba con datos.', 'El caño pasa al sol.'),
  R('Pregunta investigable', 'Es la que se puede responder observando, contando o midiendo algo concreto.', '¿Qué maceta se seca antes?'),
  R('Contraste de fuentes', 'Consiste en comparar varios orígenes antes de dar un dato por bueno.', 'Archivo y testimonio.')]}
L1['2'] = {'temas': [
 T('Objetivos claros',
   transf('Objetivo', ('El comedero', 'Ver lo de los pájaros.', 'No dice qué se quiere saber.', [('{{Contar}} las aves que visitan el comedero.', 'Ahora hay una acción que se puede cumplir.'), ('Contar las aves que visitan el comedero {{a la mañana y a la tarde}}.', 'Se suma qué se va a comparar.')], 'Un buen objetivo se puede comprobar al final.')),
   escr('Reescribí el objetivo para que sea claro y se pueda cumplir.', ('«Hacer algo con el ruido del aula.»', [{'txt': 'Usás un verbo de acción (medir, contar, comparar)', 're': 'medir|contar|comparar|registrar|averiguar'}, {'txt': 'Decís qué se mide o cuándo', 'min': 8}], 'Medir el nivel de ruido del aula en la primera y en la última hora durante una semana.')),
   ('Objetivo de investigación', 'Es la frase que dice qué se quiere averiguar, con un verbo que permita saber después si se logró.'),
   'Un objetivo vago no orienta: cada integrante entiende algo distinto. Conviene empezar con verbos como medir, comparar o registrar, y aclarar sobre qué y en qué momento. Con eso ya se puede pensar qué tareas hacen falta.',
   ['Verbo de acción.', 'Qué se estudia.', 'Se puede comprobar.']),
 T('El cronograma',
   m('recorrido', items=[{'nombre': 'Cronograma para medir el ruido', 'ficha': '🔊', 'est': [['Preparar', '📋', 'armar la planilla y probar el medidor', 'semana 1'], ['Medir', '📏', 'registrar a la misma hora cada día', 'semana 2'], ['Ordenar', '🗂️', 'pasar los datos a una tabla', 'semana 3'], ['Analizar', '📊', 'comparar promedios entre horarios', 'semana 4'], ['Compartir', '📢', 'contar resultados y límites', 'semana 5']]}]),
   orden('Ordená las tareas de cada investigación.', ['Elegir los dos rincones', 'Poner los termómetros', 'Anotar cada hora', 'Comparar los registros', 'Contar la conclusión'], ['Armar la planilla de aves', 'Colocar el comedero', 'Observar diez días', 'Sumar las visitas', 'Presentar al curso']),
   ('Cronograma', 'Es la distribución de las tareas en el tiempo, con lo que se hace primero, lo que sigue y el plazo de cada parte.'),
   'Algunas tareas dependen de otras: no se puede analizar lo que todavía no se registró. El cronograma muestra ese orden y permite notar atrasos a tiempo. También conviene dejar un margen para repetir una medición que haya fallado.',
   ['Orden de las tareas.', 'Plazo de cada una.', 'Margen para imprevistos.']),
 T('Revisar el plan antes de empezar',
   revis(('Plan de Sol', 'Objetivo: ver las plantas. Vamos a regar cuando nos acordemos y alguien anota.', [('¿El objetivo dice qué se va a averiguar?', False, '«Ver las plantas» no dice qué se compara.'), ('¿El método se mantiene igual?', False, 'Regar «cuando nos acordemos» cambia las condiciones.'), ('¿Hay responsable de anotar?', False, '«Alguien» no es un responsable.')], 'Objetivo: comparar el crecimiento de porotos con riego diario y día por medio. Riega Sol, a las 9, la misma cantidad; anota Bruno.')),
   unir('Uní cada imprevisto con la solución que mantiene el método.', [('Falta quien mide', 'Reemplazo que sabe el procedimiento'), ('Se rompe el termómetro', 'Otro igual, anotando el cambio'), ('Un día no hay clases', 'Dejar el hueco registrado'), ('Se moja la planilla', 'Usar la foto del día anterior')]),
   ('Control del plan', 'Antes de empezar se revisa que el objetivo sea claro, que el método no cambie y que cada tarea tenga responsable.'),
   'Los imprevistos aparecen en cualquier trabajo. Lo importante es decidir de antemano qué hacer y anotar todo cambio, porque un dato tomado de otra manera puede no ser comparable con los demás. Inventar el dato que falta nunca es una opción.',
   ['Mismo método siempre.', 'Cambios anotados.', 'Responsables con nombre.'])],
 'recuerda': [
  R('Objetivo', 'Indica con un verbo de acción lo que se quiere averiguar.', 'Comparar el ruido de dos horas.'),
  R('Cronograma', 'Ordena las tareas en el tiempo y fija un plazo para cada una.', 'Semana 2: medir.'),
  R('Método constante', 'La forma de medir se mantiene igual para que los datos se puedan comparar.', 'Misma hora, mismo aparato.'),
  R('Imprevisto', 'Se resuelve sin inventar datos y dejando anotado lo que cambió.', 'Un día sin registro.')]}
L1['3'] = {'temas': [
 T('Tipos de modelos',
   colores(('Maqueta', 'Una {{maqueta del esqueleto|modelo físico: se puede tocar}} muestra {{la posición de los huesos|lo que representa}}.'), ('Dibujo', 'El {{esquema de un volcán cortado al medio|modelo gráfico}} deja ver {{el interior|algo que no se observa directamente}}.'), ('Cuenta', 'La {{fórmula distancia = velocidad × tiempo|modelo matemático}} sirve para {{predecir cuándo llega un colectivo|para qué se usa}}.')),
   eleg('Elegí qué modelo conviene en cada caso.', [('Querés calcular cuánto tarda un tren en recorrer un tramo.', ['Un modelo matemático', 'Una maqueta del tren', 'Un dibujo de la estación'], 'Hay que calcular.'), ('Querés mostrar cómo encajan las piezas de una articulación.', ['Un modelo físico que se mueva', 'Una fórmula', 'Una lista de nombres'], 'Conviene ver y tocar.'), ('Querés explicar las capas del suelo en una hoja.', ['Un modelo gráfico', 'Un modelo matemático', 'Un cronómetro'], 'En una hoja se dibuja.')]),
   ('Tipos de modelos', 'Los modelos pueden ser físicos, como una maqueta, gráficos, como un esquema, o matemáticos, como una fórmula que predice.'),
   'Ninguno reproduce la realidad completa, con todos sus detalles. Cada tipo responde mejor ciertas preguntas: la maqueta muestra formas y posiciones, el esquema aclara partes ocultas y la fórmula permite anticipar cantidades. Elegir bien depende de lo que se quiera averiguar.',
   ['Físico: se toca.', 'Gráfico: se dibuja.', 'Matemático: se calcula.']),
 T('Órdenes de tamaño',
   m('tamanos'),
   m('tamanos_x', consigna='Ordená de mayor a menor tamaño.'),
   ('Orden de magnitud', 'Es una forma de comparar tamaños muy distintos, pensando cuántas veces más grande es una cosa que otra.'),
   'Entre una persona y un átomo hay muchísimos saltos de tamaño. Por eso se usan unidades como el milímetro o el micrómetro, y por eso casi ningún dibujo puede respetar el tamaño real de todo lo que muestra junto.',
   ['Cada salto multiplica o divide.', 'Cambia la unidad que conviene.', 'El dibujo se agranda o achica.']),
 T('Leer una escala',
   m('grafico', items=[gr('Plano a escala 1:200', 'medida en el plano (cm)', 'medida real (m)', [{'n': 'real', 'pts': [[0, 0], [1, 2], [2, 4], [3, 6], [4, 8], [5, 10]]}], [[3, 6, '3 cm son 6 m']], 'Cada centímetro del plano representa 200 cm, o sea 2 m reales.')]),
   m('grafico_x', consigna='Leé la escala en el gráfico y escribí la medida real.', items=[gr('Mapa del barrio', 'cm en el mapa', 'metros reales', [{'n': 'real', 'pts': [[0, 0], [1, 50], [2, 100], [3, 150], [4, 200], [5, 250]]}], [], 'Cada centímetro son 50 m.'), gr('Dibujo de una hoja ampliada', 'mm en el dibujo', 'mm reales', [{'n': 'real', 'pts': [[0, 0], [10, 2], [20, 4], [30, 6], [40, 8]]}], [], 'El dibujo está ampliado cinco veces.')]),
   ('Escala', 'Es la relación entre la medida de un modelo y la medida real, y dice cuántas veces se achicó o agrandó.'),
   'En una escala 1:200, una unidad del plano vale doscientas unidades reales. Para pasar al tamaño real se multiplica. Cuando el objeto es diminuto, el modelo lo agranda, y entonces la cuenta se hace al revés, dividiendo.',
   ['1:200 achica 200 veces.', 'Real = dibujo × escala.', 'Siempre se aclara la unidad.'])],
 'recuerda': [
  R('Modelo', 'Representa de forma simplificada algo que se quiere explicar o predecir.', 'Maqueta, esquema, fórmula.'),
  R('Límite de un modelo', 'Es lo que el modelo deja afuera o muestra distinto de la realidad.', 'Colores inventados.'),
  R('Orden de magnitud', 'Permite comparar tamaños muy distintos según cuántas veces uno supera al otro.', 'Célula, bacteria, átomo.'),
  R('Escala', 'Indica cuántas veces se agrandó o achicó lo representado en el modelo.', '1:200: 1 cm son 2 m.')]}
L1['4'] = {'temas': [
 T('Método, resultado o interpretación',
   marcar('Fragmento', ('Hielo', '{{Pusimos tres cubos iguales en platos de distinto material|Método: cómo se hizo.}}. {{En el plato de metal el cubo tardó 9 minutos y en el de madera 21|Resultado: dato medido.}}. {{Esto podría deberse a que el metal transfiere calor más rápido|Interpretación: explicación propuesta.}}.', 'Las tres oraciones cumplen funciones distintas.'),
          ('Semillas', '{{Colocamos 20 semillas en cada frasco|Método.}}. {{Germinaron 17 en el cálido y 6 en el frío|Resultado.}}. {{Creemos que la temperatura influye en la germinación|Interpretación.}}.', 'El verbo «creemos» avisa que no es un dato.')),
   clas('¿Qué parte de un informe es cada frase?', ['Método', 'Resultado', 'Interpretación'], [['Medimos cada mañana a las ocho', 0], ['Usamos dos frascos de un litro', 0], ['El agua perdió 40 mililitros en tres días', 1], ['Aparecieron 12 caracoles en la zona húmeda', 1], ['Quizá el viento aceleró la pérdida', 2], ['Esto sugiere que prefieren la humedad', 2]]),
   ('Partes de un artículo', 'Un informe científico separa el método, que cuenta cómo se hizo, de los resultados y de su interpretación.'),
   'Distinguir esas tres partes permite juzgar con criterio cualquier trabajo. Los datos son lo que se obtuvo, y la interpretación es lo que los autores piensan que significan. Palabras como sugiere, podría o creemos muestran que todavía hay margen de duda.',
   ['Método: cómo.', 'Resultado: qué se obtuvo.', 'Discusión: qué significa.']),
 T('Leer una figura',
   m('grafico', items=[gr('Cubos de hielo que se derriten', 'minutos', 'hielo que queda (g)', [{'n': 'metal', 'pts': [[0, 30], [3, 20], [6, 9], [9, 0]]}, {'n': 'madera', 'pts': [[0, 30], [3, 26], [6, 21], [9, 17]]}], [[9, 0, 'metal: ya no queda']], 'El hielo se derrite antes sobre metal que sobre madera.')]),
   m('grafico_x', consigna='Leé los datos en el gráfico.', items=[gr('Semillas germinadas en frasco cálido', 'día', 'semillas', [{'n': 'germinadas', 'pts': [[1, 0], [2, 3], [3, 9], [4, 14], [5, 17]]}], [], 'La mayoría germina entre el día 3 y el 4.'), gr('Agua que queda en un vaso al sol', 'día', 'mililitros', [{'n': 'agua', 'pts': [[0, 200], [1, 170], [2, 145], [3, 120]]}], [], 'El agua disminuye por evaporación.')]),
   ('Figura o gráfico', 'Resume resultados de manera visual, y se entiende leyendo primero el título, los ejes y las unidades.'),
   'Un gráfico bien leído dice cuánto, cuándo y respecto de qué. Antes de comentar una subida o una bajada hay que mirar qué mide cada eje y desde qué valor empieza, porque una escala distinta puede agrandar visualmente una diferencia chica.',
   ['Título: de qué trata.', 'Ejes y unidades.', 'Comparar valores, no dibujos.']),
 T('Qué se cambió y qué se midió',
   m('experimento', items=[ex_('¿El material del plato cambia cuánto tarda en derretirse el hielo?', 'Sobre metal el hielo se derretirá antes que sobre madera.', 'el material del plato', 'los minutos que tarda en derretirse', 'el mismo tamaño de cubo y el mismo lugar', ['🍽️🧊', 'plato de metal', 9], ['🪵🧊', 'tabla de madera', 21], 'min', 'En este ensayo el metal aceleró el derretimiento.')]),
   m('experimento_x', consigna='Reconocé las variables de cada estudio.', items=[ex_('¿La temperatura influye en cuántas semillas germinan?', '', 'la temperatura', 'la cantidad de semillas germinadas', 'la misma especie, cantidad de agua y frasco', ['', '', 0], ['', '', 0], '', ''), ex_('¿El viento cambia cuánta agua se evapora?', '', 'la presencia de viento', 'los mililitros que se pierden', 'el mismo recipiente y la misma cantidad inicial', ['', '', 0], ['', '', 0], '', '')]),
   ('Alcance de un resultado', 'Un estudio permite afirmar algo sobre las condiciones que probó, sin generalizar a todos los casos posibles.'),
   'Para evaluar un artículo conviene identificar qué se cambió, qué se midió y qué se mantuvo igual. Si la prueba fue pequeña o se hizo una sola vez, la conclusión es provisoria y hace falta repetirla antes de darla por firme.',
   ['Variable que se cambia.', 'Variable que se mide.', 'Lo demás queda igual.'])],
 'recuerda': [
  R('Resultado', 'Es el dato que se obtuvo al observar o medir durante el estudio.', 'Germinaron 17 de 20.'),
  R('Interpretación', 'Es la explicación que los autores proponen a partir de sus datos.', 'La temperatura influiría.'),
  R('Ejes de un gráfico', 'Indican qué magnitud se representa y en qué unidad se mide.', 'Minutos y gramos.'),
  R('Alcance', 'Señala hasta dónde se puede extender lo que un estudio encontró.', 'Vale para lo probado.')]}

ACT1 = {
'1': [
 CLA('[[esquema]] Ubicá cada frase sobre la huerta.', ['Dato', 'Suposición', 'Pregunta abierta'], [('La lechuga midió 9 centímetros el lunes.', 0), ('El suelo está a 18 grados según el termómetro.', 0), ('Seguro que las hormigas comen las hojas.', 1), ('El cantero del fondo debe ser peor.', 1), ('¿Cuánta agua retiene cada cantero?', 2), ('¿Qué horas de sol recibe la huerta?', 2)], 'Solo los datos tienen una medición detrás.'),
 MC('[[comparar]] ¿Cuál es la pregunta que se puede investigar?', ['A: | «¿Es lindo | el laurel del patio?»', 'B: | «¿Cuántas hojas caen del laurel | por semana en otoño?»', 'C: | «¿Merece el laurel | que lo cuiden?»'], 'B: | «¿Cuántas hojas caen del laurel | por semana en otoño?»', 'Se puede contar.', 'analizar'),
 TAP('[[error]] Tocá la anotación que presenta una suposición como si fuera un dato.', ['El martes había 3 centímetros de agua en el balde.', 'Está comprobado que anoche llovió fuerte porque lo imagino.', 'La foto del lunes muestra el balde vacío.'], 1, 'Imaginar no comprueba nada.'),
 KWIA('Un compañero dice: «Todos saben que el aula del fondo es la más fría, no hace falta medir». Respondele explicando qué falta.', 'Falta comprobarlo con datos: medir la temperatura de las aulas a la misma hora y varios días. Que muchos lo repitan no lo demuestra.', 'Se valora que pida mediciones comparables y aclare que repetir no prueba.')],
'2': [
 ORD('[[etapas]] Ordená el plan para saber qué rincón del patio junta más calor.', ['Escribir qué se quiere averiguar', 'Elegir los rincones y el termómetro', 'Medir a la misma hora cinco días', 'Comparar los promedios', 'Contar la conclusión y sus límites'], 'Primero el objetivo, al final la comunicación.'),
 UNI('[[causas]] Uní cada falla del plan con su consecuencia.', [('Medir un rincón a las 8 y otro a las 15', 'Los datos no se pueden comparar'), ('No repartir las tareas', 'Algo queda sin hacer'), ('No fijar plazos', 'El trabajo se atrasa sin que se note'), ('No escribir el objetivo', 'Cada uno busca algo distinto')], 'Cada falla rompe una parte del plan.', 'analizar'),
 MC('¿Qué objetivo está mejor escrito?', ['Comparar cuánta basura hay en dos cestos al final del día.', 'Ocuparse del tema de la basura de la escuela.', 'Hacer un buen trabajo sobre los cestos.'], 'Comparar cuánta basura hay en dos cestos al final del día.', 'Tiene verbo, objeto y momento.', 'analizar'),
 FB('La distribución de las tareas en el tiempo se llama ___ y la frase que dice qué se quiere averiguar es el ___.', ['cronograma', 'objetivo'], 'Las dos piezas centrales del plan.')],
'3': [
 CLA('[[esquema]] Clasificá cada modelo.', ['Físico', 'Gráfico', 'Matemático'], [('Maqueta de un puente con palitos', 0), ('Torso desarmable del laboratorio', 0), ('Dibujo de las capas de la Tierra', 1), ('Diagrama de una pila', 1), ('Fórmula del área de un terreno', 2), ('Ecuación que predice el costo de la luz', 2)], 'Se toca, se dibuja o se calcula.'),
 Q('numeric', '[[graficar:0,0;1,4;2,8;3,12|cm en el plano|m reales]] En este plano cada centímetro vale 4 metros. ¿Cuántos metros son 6 cm?', {}, {'acepta': ['24']}, '6 × 4 = 24.'),
 MC('[[comparar]] Un dibujo muestra un glóbulo rojo del tamaño de una moneda. ¿Qué indica?', ['A: | «El modelo está ampliado | para poder verlo.»', 'B: | «El glóbulo mide | lo mismo que una moneda.»', 'C: | «El dibujo está reducido | para que entre.»'], 'A: | «El modelo está ampliado | para poder verlo.»', 'Lo diminuto se representa agrandado.', 'analizar'),
 TAP('[[error]] Tocá la afirmación equivocada sobre los modelos.', ['Un modelo deja detalles afuera.', 'Un buen modelo es idéntico a la realidad en todo.', 'Un modelo puede servir para predecir.'], 1, 'Siempre simplifica.')],
'4': [
 CLA('[[experimento]] Un equipo quiere saber si el color de una botella cambia cuánto se calienta el agua. Ubicá cada elemento.', ['Cambia', 'Se mide', 'Queda igual'], [('Color de la botella', 0), ('Temperatura del agua', 1), ('Cantidad de agua', 2), ('Tiempo al sol', 2), ('Lugar donde se apoyan', 2)], 'Se cambia una sola cosa.'),
 UNI('[[secuencia]] Uní cada parte del informe con la pregunta que responde.', [('Introducción', '¿Por qué se investigó?'), ('Método', '¿Cómo se hizo?'), ('Resultados', '¿Qué se obtuvo?'), ('Discusión', '¿Qué significa?')], 'Cada parte tiene su función.'),
 MS('[[graficar:0,20;5,27;10,33;15,41|minutos|temperatura (°C)]] Ubicá los datos de la botella negra al sol. Después marcá las frases que son resultados.', ['La botella negra llegó a 41 °C.', 'La botella blanca llegó a 33 °C.', 'Creemos que el negro absorbe más luz.', 'Llenamos las dos botellas con medio litro.'], ['La botella negra llegó a 41 °C.', 'La botella blanca llegó a 33 °C.'], 'Los resultados son datos medidos.', 'analizar'),
 KWIA('Un informe probó dos botellas un solo día y concluye: «Todas las cosas negras siempre se calientan más». Explicá el problema y reescribí la conclusión.', 'Exagera el alcance: solo probó dos botellas un día. Mejor: en este ensayo, la botella negra se calentó más que la blanca.', 'Se valora que señale la generalización y la limite a lo probado.', 'error')],
'5': [
 escape(MC('Relámpago. ¿Qué parte del informe cuenta cómo se hizo?', ['El método', 'El resumen', 'La discusión'], 'El método', 'Permite repetir el trabajo.')),
 MEM('Relámpago. Uní cada término con su ejemplo.', [('dato', 'midió 9 cm'), ('suposición', 'debe ser el viento'), ('modelo', 'una maqueta'), ('escala', '1:100')], 'Las ideas de la misión.'),
 sopa(['DATO', 'MODELO', 'ESCALA', 'METODO', 'FUENTE', 'PLAN'], 'Encontrá seis palabras de la misión.', 'Investigación.'),
 TF('Relámpago. Si una explicación la repite todo el curso, ya está comprobada.', 'Falso', 'Hace falta evidencia.', 'error')]}

EX1 = [
 [1, MC('¿Cuál de estas frases es un dato?', ['El cantero recibió 5 horas de sol el jueves.', 'El cantero debe recibir poco sol.', 'El cantero es el más lindo.'], 'El cantero recibió 5 horas de sol el jueves.', 'Hay una medición.', 'analizar')],
 [1, TF('Una fuente sin autor ni fecha es igual de confiable que un informe firmado.', 'Falso', 'No se puede revisar su origen.')],
 [1, SA('Ema cree que su planta se seca por el sol, pero todavía no comparó nada. ¿Cómo se llama esa explicación sin comprobar? (una palabra)', ['suposición', 'suposicion', 'hipótesis', 'hipotesis'], 'Falta ponerla a prueba.')],
 [2, ORD('Ordená las tareas de una investigación.', ['Definir el objetivo', 'Preparar la planilla', 'Registrar los datos', 'Analizarlos'], 'Sin registro no hay análisis.')],
 [2, MC('Un equipo cambia de instrumento a mitad del trabajo. ¿Qué corresponde?', ['Anotar el cambio y revisar si los datos se comparan.', 'No decir nada y seguir.', 'Borrar la planilla completa.'], 'Anotar el cambio y revisar si los datos se comparan.', 'El método debe mantenerse.', 'analizar')],
 [2, FB('El documento que ordena las tareas por fecha es el ___.', ['cronograma'], 'Organiza el tiempo.')],
 [3, NUM('En un plano a escala 1:100, un pasillo mide 12 cm. ¿Cuántos metros mide en la realidad?', '12', '12 × 100 = 1200 cm = 12 m.')],
 [3, CLA('Clasificá.', ['Modelo gráfico', 'Modelo matemático'], [('Plano de una casa', 0), ('Fórmula de la velocidad', 1), ('Esquema de una flor', 0), ('Ecuación del consumo', 1)], 'Se dibuja o se calcula.')],
 [3, TF('Ningún modelo representa todos los detalles de la realidad.', 'Verdadero', 'Todos simplifican.')],
 [4, MC('«Los datos sugieren que el viento acelera el secado.» ¿Qué parte del informe es?', ['Interpretación', 'Método', 'Título'], 'Interpretación', 'Propone un significado.', 'analizar')],
 [4, UNI('Uní cada elemento de un estudio sobre secado de ropa.', [('Se cambia', 'haber o no viento'), ('Se mide', 'minutos hasta secarse'), ('Queda igual', 'tipo de tela')], 'Las tres clases de variables.')],
 [4, FB('Antes de leer los valores de un gráfico hay que mirar qué dice cada ___ y en qué unidad está.', ['eje'], 'Los ejes dicen qué se mide.')]]

CAR1 = {
'1': car(['¿Qué diferencia hay entre un dato y una suposición? Escribí un ejemplo propio de cada uno.', 'Elegí un problema de tu casa y armá una tabla con tres columnas: sé, creo y no sé.', 'En el aula del primer piso hay 24 °C a las ocho y 29 °C a las catorce. Luz dice que la causa es el techo de chapa. Explicá qué está comprobado, qué no y cómo lo averiguarías.', 'Dos compañeras discuten si las plantas del pasillo crecen poco. Una midió 2 cm en un mes; la otra dice que se nota a simple vista. Compará las dos afirmaciones y justificá cuál aporta más.'],
   ['El dato tiene una observación o medición; la suposición todavía no se comprobó.', 'Ejemplo posible: sé que la canilla gotea; creo que es la junta; no sé cuánta agua se pierde.', 'Están comprobadas las dos temperaturas. La causa es una suposición: habría que comparar con un aula de otro techo a las mismas horas.', 'Aporta más la medición, porque dice cuánto y cuándo y otra persona puede repetirla; la impresión visual no se puede comparar.']),
'2': car(['¿Qué partes tiene un plan de trabajo? Nombrá cada una con un ejemplo.', 'Escribí un objetivo y un cronograma de tres semanas para averiguar cuánto crece un brote.', 'Un grupo midió el ruido el lunes a las ocho en el aula A y el viernes a las doce en el aula B. Explicá por qué no puede concluir cuál es más ruidosa y cómo corregirías el plan.', 'Para estudiar la basura del recreo, un equipo no eligió responsables y al cuarto día faltaban dos registros. Explicá qué consecuencia tiene ese hueco y compará dos formas de resolverlo.'],
   ['Objetivo, tareas, recursos, roles y cronograma, cada uno con un ejemplo coherente.', 'Ejemplo: comparar la altura del brote cada semana; semana 1 sembrar, semana 2 medir, semana 3 analizar.', 'Cambiaron el aula, el día y la hora a la vez, así que no se sabe qué produjo la diferencia; hay que medir ambas aulas en los mismos momentos.', 'Inventar los datos falsea el resultado; dejarlos vacíos y anotarlo es honesto, y conviene sumar días para completar la muestra.']),
'3': car(['¿Qué es un modelo científico y por qué siempre tiene límites?', 'Dibujá tu habitación a escala 1:50 y anotá dos medidas reales y sus medidas en el dibujo.', 'En una maqueta a escala 1:100 una torre mide 30 cm y un árbol 8 cm. Calculá las alturas reales, compará las dos y explicá qué muestra la maqueta y qué deja afuera.', 'Un libro dibuja el núcleo de un átomo tan grande como sus electrones separados apenas unos milímetros. Explicá qué muestra bien ese modelo y qué puede hacer entender mal.'],
   ['Es una representación simplificada; deja afuera detalles porque se centra en una pregunta.', 'Ejemplo: una pared de 3 m se dibuja de 6 cm y una cama de 2 m, de 4 cm.', 'La torre mide 30 m y el árbol 8 m; la torre es casi cuatro veces más alta. Muestra formas y proporciones, pero no materiales ni funcionamiento.', 'Muestra que hay un núcleo y electrones, pero hace creer que las distancias y tamaños son así, cuando el átomo real es casi todo espacio vacío.']),
'4': car(['¿Qué cuenta cada parte de un artículo científico?', 'Buscá en un diario o revista una noticia sobre un estudio y separá un dato de una opinión.', 'Un estudio regó diez plantas con agua y diez con té: a los quince días midieron en promedio 12 cm y 11 cm. Explicá qué se puede concluir, con qué alcance y qué harías después.', 'Un aviso dice que un jabón elimina más bacterias porque se probó en una sola mano durante un día. Compará esa prueba con una bien diseñada y justificá tus cambios.'],
   ['Introducción: por qué; método: cómo; resultados: qué datos; discusión: qué significan.', 'El dato es una cifra o hecho comprobable; la opinión es una valoración del autor.', 'La diferencia es de 1 cm y puede deberse al azar: en este ensayo no se ve un efecto claro; habría que repetir con más plantas.', 'Una sola mano no permite comparar: hacen falta varias personas, otro jabón como control, el mismo lavado y repetir la medición.'])}

# ===== MISIÓN 2 · NUTRICIÓN HUMANA
L2 = {}
L2['1'] = {'temas': [
 T('Cuánto se necesita de cada uno',
   tabla('Dos grupos de nutrientes', ['Grupo', 'Incluye', 'Cantidad'], [['Macronutrientes', 'hidratos, proteínas, grasas', 'grande'], ['Micronutrientes', 'vitaminas y minerales', 'muy pequeña'], ['Agua', 'bebidas y alimentos', 'grande y diaria']], 'La cantidad no indica la importancia: todos hacen falta.'),
   clas('¿Macronutriente o micronutriente?', ['Macronutriente', 'Micronutriente'], [['Glucosa de una fruta', 0], ['Proteínas de la carne', 0], ['Aceite de girasol', 0], ['Hierro de las lentejas', 1], ['Calcio del queso', 1], ['Vitamina A de la zanahoria', 1]]),
   ('Macronutrientes y micronutrientes', 'Los primeros se necesitan en cantidades grandes y los segundos en cantidades muy pequeñas, pero ambos son imprescindibles.'),
   'Hidratos, proteínas y grasas aportan la mayor parte del material y la energía. Vitaminas y minerales no dan energía, pero permiten que muchas reacciones ocurran. El agua no entra en esas dos listas y también es indispensable.',
   ['Macro: mucho.', 'Micro: poco.', 'Agua: todos los días.']),
 T('Qué hace cada nutriente',
   colores(('Energía', 'El {{pan|alimento}} aporta {{almidón|hidrato de carbono}}, que se usa como {{combustible|función energética}}.'), ('Construcción', 'El {{huevo|alimento}} aporta {{proteínas|nutriente}} para {{reparar tejidos|función estructural}}.'), ('Regulación', 'Las {{frutas|alimento}} aportan {{vitaminas|nutriente}} que {{regulan procesos|función reguladora}}.')),
   unir('Uní cada nutriente con su función principal.', [('Hidratos de carbono', 'dar energía rápida'), ('Proteínas', 'construir y reparar'), ('Grasas', 'reserva y membranas'), ('Vitaminas', 'regular reacciones')], [('Calcio', 'formar huesos'), ('Hierro', 'transportar oxígeno'), ('Agua', 'transportar sustancias'), ('Fibra', 'ayudar al intestino')]),
   ('Funciones de los nutrientes', 'Los nutrientes cumplen funciones energéticas, estructurales y reguladoras, y muchas veces uno participa en más de una.'),
   'Las proteínas, por ejemplo, forman parte de los músculos y además muchas actúan como enzimas. El calcio participa en huesos y dientes. Las grasas guardan energía y arman las membranas celulares. Por eso conviene pensar en el conjunto y no en un nutriente aislado.',
   ['Energética.', 'Estructural.', 'Reguladora.']),
 T('Micronutrientes en alimentos',
   revis(('Lo que anotó Nico', 'El hierro da energía porque te sentís fuerte. La vitamina C sirve solo para no resfriarse. El calcio está únicamente en la leche.', [('¿El hierro aporta energía como un macronutriente?', False, 'No da energía: participa en el transporte de oxígeno.'), ('¿La vitamina C tiene una sola función?', False, 'También ayuda a absorber hierro y a formar colágeno.'), ('¿El calcio está solo en la leche?', False, 'También hay en quesos, yogur, sardinas y algunas verduras.')], 'El hierro participa en el transporte de oxígeno; la vitamina C ayuda a absorberlo; el calcio está en lácteos y en otros alimentos.')),
   mx('Tocá las combinaciones que aportan hierro y ayudan a aprovecharlo.', '[[Lentejas con tomate y naranja|1]] [[Gaseosa con caramelos|0]] [[Garbanzos con pimiento crudo|1]] [[Pan blanco solo|0]]', '[[Espinaca con jugo de limón|1]] [[Agua sola|0]] [[Porotos con ensalada y kiwi|1]] [[Azúcar en el mate|0]]'),
   ('Hierro y vitamina C', 'El hierro de los vegetales se absorbe mejor cuando en la misma comida hay alimentos ricos en vitamina C.'),
   'Legumbres y verduras de hoja tienen hierro, pero el cuerpo aprovecha solo una parte. Sumar tomate crudo, pimiento o un cítrico mejora esa absorción. Es un ejemplo de cómo los nutrientes trabajan juntos.',
   ['Legumbres aportan hierro.', 'Cítricos aportan vitamina C.', 'Juntos se aprovecha más.'])],
 'recuerda': [
  R('Nutriente', 'Sustancia de los alimentos que el cuerpo usa para vivir y crecer.', 'almidón, hierro, agua'),
  R('Macronutrientes', 'Son los hidratos, las proteínas y las grasas, que se necesitan en cantidades grandes.', 'arroz, huevo, aceite'),
  R('Micronutrientes', 'Son las vitaminas y los minerales, que se necesitan en cantidades muy pequeñas.', 'hierro, calcio'),
  R('Función reguladora', 'Es el trabajo que permite que las reacciones del cuerpo ocurran de manera adecuada.', 'la vitamina K ayuda a coagular')]}
L2['2'] = {'temas': [
 T('El recorrido del alimento',
   m('recorrido', recorrido='digestion'),
   m('recorrido_x', recorrido='digestion', consigna='Ordená el recorrido del alimento.'),
   ('Digestión', 'Es el conjunto de procesos que transforma los alimentos en moléculas pequeñas que el cuerpo puede incorporar.'),
   'Tiene una parte mecánica, como masticar y mezclar, y una parte química, hecha por enzimas. La mecánica aumenta la superficie y la química rompe las moléculas. Las dos trabajan juntas a lo largo del tubo digestivo.',
   ['Mecánica: trocea y mezcla.', 'Química: rompe moléculas.', 'Cada órgano aporta algo.']),
 T('Enzimas y condiciones',
   m('enzima'),
   m('enzima_x', consigna='Predecí la actividad de la enzima.'),
   ('Actividad enzimática', 'Es la rapidez con la que una enzima transforma su sustrato, y depende de la temperatura y del pH.'),
   'Cada enzima tiene condiciones en las que trabaja mejor. Con temperaturas muy bajas trabaja mucho más lento, sin romperse. Con demasiado calor o con un pH muy distinto cambia de forma y deja de funcionar, porque el sustrato ya no encaja en ella.',
   ['Tiene un óptimo.', 'El frío la enlentece.', 'El calor la deforma.']),
 T('Poner a prueba una enzima',
   m('experimento', items=[ex_('¿El ananá fresco impide que cuaje la gelatina?', 'El ananá fresco, que tiene enzimas que cortan proteínas, impedirá que cuaje.', 'si el ananá está crudo o cocido', 'cuánta gelatina queda líquida', 'la misma cantidad de gelatina, agua y fruta, y la misma heladera', ['🍍', 'ananá crudo', 90], ['🍲', 'ananá cocido', 5], '% líquida', 'La enzima del ananá crudo corta la proteína; al cocinarlo se desnaturaliza.')]),
   m('experimento_x', consigna='Reconocé las variables de cada prueba.', items=[ex_('¿El pH influye en cuánto digiere la pepsina una clara de huevo?', '', 'el pH del líquido', 'cuánta clara queda sin digerir', 'la misma cantidad de clara, enzima y temperatura', ['', '', 0], ['', '', 0], '', ''), ex_('¿La temperatura cambia el trabajo de la amilasa?', '', 'la temperatura', 'el tiempo que tarda en desaparecer el almidón', 'la misma cantidad de saliva y de almidón', ['', '', 0], ['', '', 0], '', '')]),
   ('Desnaturalización', 'Es el cambio de forma de una proteína, por calor o por pH, que le hace perder su función.'),
   'La gelatina está formada por proteínas que arman una red. Ciertas frutas crudas traen enzimas que la cortan y no la dejan cuajar. Al cocinar la fruta, la enzima pierde su forma, y entonces la gelatina se arma con normalidad.',
   ['Las enzimas son proteínas.', 'Pierden la forma con calor.', 'Sin forma no actúan.'])],
 'recuerda': [
  R('Digestión química', 'Es la ruptura de moléculas grandes en otras pequeñas por acción de enzimas.', 'almidón → glucosa'),
  R('Amilasa', 'Enzima presente en la saliva que empieza a cortar el almidón.', 'pan en la boca'),
  R('Pepsina', 'Enzima del estómago que corta proteínas y trabaja en un medio ácido.', 'pH cercano a 2'),
  R('Bilis', 'Líquido que separa las grasas en gotitas sin ser una enzima.', 'facilita las lipasas')]}
L2['3'] = {'temas': [
 T('El viaje después de absorberse',
   m('recorrido', items=[{'nombre': 'Camino de la glucosa de una banana', 'ficha': '🍌', 'est': [['Intestino delgado', '〰️', 'la glucosa queda libre y toca las vellosidades', 'en la luz intestinal'], ['Vellosidad', '🖐️', 'la célula la toma y la pasa al otro lado', 'atraviesa la pared'], ['Capilar', '🩸', 'entra en la sangre', 'en la sangre'], ['Hígado', '🟤', 'guarda una parte como glucógeno y deja seguir otra', 'regulada'], ['Célula muscular', '💪', 'la usa para obtener energía', 'en uso']]}]),
   orden('Ordená cada recorrido.', ['Intestino delgado', 'Vellosidad', 'Capilar', 'Hígado', 'Célula muscular'], ['Grasa digerida', 'Célula de la vellosidad', 'Vaso linfático', 'Sangre', 'Tejido que la almacena']),
   ('Vías de absorción', 'La glucosa y los aminoácidos pasan a la sangre, mientras que la mayoría de las grasas entra primero en la linfa.'),
   'Lo que va por la sangre desde el intestino llega antes al hígado, que regula cuánto sigue hacia el resto del cuerpo. Las grasas toman otro camino: viajan por los vasos linfáticos y recién después se incorporan a la sangre.',
   ['Azúcares y aminoácidos: sangre.', 'Grasas: primero linfa.', 'El hígado regula.']),
 T('Romper y construir',
   colores(('Correr', 'Al correr, el cuerpo {{rompe glucosa|catabolismo}} y {{libera energía|para qué sirve}}.'), ('Crecer', 'Al crecer, las células {{unen aminoácidos|anabolismo}} y {{gastan energía|lo que requiere}}.'), ('Reserva', 'Después de comer, el hígado {{arma glucógeno|anabolismo}} que luego {{vuelve a romper|catabolismo}}.')),
   clas('¿Catabolismo o anabolismo?', ['Catabolismo', 'Anabolismo'], [['Degradar glucosa en la mitocondria', 0], ['Usar grasas de reserva en una caminata', 0], ['Separar glucógeno en glucosas', 0], ['Fabricar proteínas de un músculo', 1], ['Formar tejido para cerrar una herida', 1], ['Unir glucosas en glucógeno', 1]]),
   ('Metabolismo', 'Es el conjunto de reacciones químicas de las células, formado por el catabolismo y el anabolismo, que ocurren a la vez.'),
   'El catabolismo rompe moléculas grandes y libera energía. El anabolismo arma moléculas grandes a partir de otras chicas y usa energía. No son momentos separados: en este instante el cuerpo hace las dos cosas en distintos lugares.',
   ['Catabolismo: rompe.', 'Anabolismo: construye.', 'Ocurren juntos.']),
 T('Respiración celular',
   transf('Ecuación', ('En palabras', 'Glucosa + oxígeno', '¿Qué se obtiene?', [('Glucosa + oxígeno → {{dióxido de carbono}}', 'El carbono sale en este gas.'), ('Glucosa + oxígeno → dióxido de carbono + {{agua}}', 'El hidrógeno queda en el agua.'), ('Glucosa + oxígeno → dióxido de carbono + agua + {{energía}}', 'La célula guarda parte para usarla.')], 'Así se obtiene energía utilizable en las mitocondrias.')),
   bcomp('Completá sobre la respiración celular.', 'Ocurre en gran parte en las [[mitocondrias]] y necesita [[oxígeno]].', 'Produce agua y [[dióxido de carbono]], que la sangre lleva a los [[pulmones]].'),
   ('Respiración celular', 'Es el proceso por el que las células obtienen energía de la glucosa usando oxígeno, principalmente en las mitocondrias.'),
   'No es lo mismo que respirar aire. Los pulmones toman oxígeno y expulsan dióxido de carbono, pero la transformación ocurre dentro de cada célula. La sangre comunica las dos cosas llevando y trayendo gases.',
   ['Entra glucosa y oxígeno.', 'Sale CO₂ y agua.', 'Se obtiene energía.'])],
 'recuerda': [
  R('Vellosidades', 'Son pliegues diminutos del intestino que aumentan la superficie de absorción.', 'como dedos'),
  R('Catabolismo', 'Reúne todas las reacciones que rompen moléculas grandes y liberan energía utilizable.', 'degradar glucosa'),
  R('Anabolismo', 'Reúne todas las reacciones que construyen moléculas grandes a partir de otras chicas.', 'armar proteínas'),
  R('Respiración celular', 'Obtiene energía de la glucosa con oxígeno dentro de las células.', 'en las mitocondrias de las células')]}
L2['4'] = {'temas': [
 T('Armar el plato',
   m('plato'),
   m('plato_x', consigna='Ubicá cada alimento en su grupo.'),
   ('Plato saludable', 'Es una guía visual que muestra en qué proporción conviene incluir cada grupo de alimentos en lo habitual.'),
   'No es una receta ni una medida exacta: sirve para mirar el conjunto. Las verduras y frutas ocupan la mayor porción, acompañadas por cereales y legumbres, y por una parte menor de lácteos, carnes, huevos y aceites. El agua es la bebida principal.',
   ['Variedad de grupos.', 'Más verduras y frutas.', 'Agua para tomar.']),
 T('Leer el envase',
   marcar('Envase', ('Galletitas', '{{Harina de trigo|Primer lugar: es lo que más hay.}}, {{azúcar|Segundo lugar: también hay bastante.}}, aceite, {{sal|Hacia el final: hay poca.}}.', 'El orden va de mayor a menor cantidad.'),
          ('Jugo en caja', '{{Agua|Es el componente principal.}}, {{azúcar|Aparece antes que la fruta.}}, {{jugo de naranja|Hay menos jugo que azúcar.}}, aromatizante.', 'El dibujo de naranjas del frente no dice cuánta fruta hay.')),
   eleg('Elegí la conclusión correcta sobre cada envase.', [('«Ingredientes: azúcar, cacao, leche en polvo.»', ['Lo que más hay es azúcar.', 'Lo que más hay es cacao.', 'Hay partes iguales.'], 'Mirá el primero.'), ('El frente dice «con frutas» y la fruta figura última en la lista.', ['Tiene muy poca fruta.', 'Es casi todo fruta.', 'No tiene otros ingredientes.'], 'El último es el que menos hay.'), ('Un paquete tiene un sello de exceso en sodio.', ['Tiene mucho sodio.', 'No tiene nada de sal.', 'Es el más nutritivo.'], 'El sello avisa un exceso.')]),
   ('Etiquetado', 'La lista de ingredientes y los sellos informan qué tiene un producto envasado y ayudan a compararlo con otros.'),
   'El frente del envase busca llamar la atención. La información útil está en la lista, ordenada de mayor a menor, y en los sellos de advertencia. Comparar dos productos parecidos permite elegir con datos.',
   ['Primer ingrediente: el principal.', 'Sellos: excesos.', 'Comparar parecidos.']),
 T('Planear con variedad',
   m('ciclo', items=[cic('Menú', ('Mirar', '👀', 'se revisa qué hay en casa y qué está de estación'), ('Elegir', '📝', 'se arman comidas con distintos grupos'), ('Variar', '🔄', 'se alternan legumbres, verduras, carnes y cereales'), ('Revisar', '✅', 'se nota qué grupo faltó y se ajusta la semana siguiente'))]),
   escr('Proponé una comida variada.', ('Escribí una cena con al menos tres grupos de alimentos y decí cuáles son.', [{'txt': 'Nombrás al menos tres alimentos', 'min': 12}, {'txt': 'Decís a qué grupo pertenecen', 're': 'verdura|fruta|cereal|legumbre|lácteo|lacteo|carne|huevo|aceite'}], 'Tarta de acelga (verduras), con huevo (huevo y carnes) y una masa integral (cereales), y agua para tomar.')),
   ('Variedad', 'Significa incluir a lo largo de los días alimentos de distintos grupos y colores, para cubrir distintos nutrientes.'),
   'No existe un alimento que aporte por sí solo todos los nutrientes. Alternar lo que se come permite que lo que falta en una comida aparezca en otra. La cultura, los gustos, la estación y lo que hay disponible también forman parte de esas elecciones.',
   ['Distintos grupos.', 'Alternar en la semana.', 'Frutas de estación.'])],
 'recuerda': [
  R('Dieta equilibrada', 'Es la alimentación habitual variada, en proporciones adecuadas y con agua.', 'mirar la semana'),
  R('Lista de ingredientes', 'Ordena los componentes de un envasado de mayor a menor cantidad.', 'primero: el que más hay'),
  R('Sello de advertencia', 'Avisa que un producto tiene exceso de algún componente.', 'exceso en sodio'),
  R('Variedad', 'Permite cubrir nutrientes distintos al alternar los grupos de alimentos en la semana.', 'legumbres y verduras')]}

ACT2 = {
'1': [
 CLA('[[plato]] Ubicá cada alimento en su grupo.', ['Verduras y frutas', 'Legumbres y cereales', 'Lácteos, carnes y huevos'], [('brócoli', 0), ('mandarina', 0), ('avena', 1), ('arvejas', 1), ('ricota', 2), ('merluza', 2)], 'Cada grupo aporta distintos nutrientes.', 'aplicar'),
 UNI('[[causas]] Uní cada falta con el problema que puede traer.', [('Muy poco hierro', 'menos transporte de oxígeno'), ('Muy poco calcio', 'huesos más débiles'), ('Muy poca fibra', 'intestino más lento'), ('Muy poca agua', 'deshidratación')], 'Cada nutriente sostiene una función.', 'analizar'),
 TAP('[[error]] Tocá la afirmación equivocada.', ['Las proteínas sirven para construir tejidos.', 'Las vitaminas son la principal fuente de energía.', 'Las grasas forman parte de las membranas.'], 1, 'Las vitaminas regulan; no aportan energía.'),
 KWIA('Una amiga come lentejas porque tienen hierro, pero toma siempre té junto con ellas. Proponé un cambio y explicá por qué ayuda.', 'Sumar un alimento con vitamina C, como tomate crudo o una naranja, mejora la absorción del hierro vegetal; el té conviene tomarlo lejos de la comida.', 'Se valora que sume vitamina C y lo relacione con la absorción del hierro.')],
'2': [
 ORD('[[recorrido:digestion]] Ordená el camino del alimento.', ['Boca', 'Esófago', 'Estómago', 'Intestino delgado', 'Intestino grueso', 'Ano'], 'El recorrido del tubo digestivo.'),
 CLA('[[esquema]] Ubicá cada acción según el tipo de digestión.', ['Mecánica', 'Química'], [('Triturar con los dientes', 0), ('Mezclar en el estómago', 0), ('La amilasa corta almidón', 1), ('La pepsina corta proteínas', 1), ('La lipasa corta grasas', 1)], 'Una trocea; la otra rompe moléculas.'),
 MC('[[comparar]] ¿En qué tubo desaparece antes el almidón?', ['A: | «Saliva | a 37 °C.»', 'B: | «Saliva | hervida antes.»', 'C: | «Saliva | casi congelada.»'], 'A: | «Saliva | a 37 °C.»', 'La amilasa trabaja mejor a la temperatura del cuerpo.', 'analizar'),
 FB('El huevo del almuerzo llega al estómago: allí lo empieza a cortar la enzima ___, que trabaja en un medio ___.', ['pepsina', 'ácido'], 'Necesita pH bajo.')],
'3': [
 ORD('[[etapas]] Ordená el camino de un aminoácido desde un pedazo de queso.', ['La proteína se digiere', 'El aminoácido atraviesa la vellosidad', 'Viaja por la sangre', 'Pasa por el hígado', 'Una célula arma su propia proteína'], 'Digestión, absorción, transporte y uso.'),
 CLA('[[esquema]] Clasificá cada proceso.', ['Catabolismo', 'Anabolismo'], [('Degradar grasas de reserva', 0), ('Romper glucosa', 0), ('Construir tejido muscular', 1), ('Armar glucógeno', 1)], 'Romper libera; construir gasta.'),
 UNI('[[memorama]] Uní cada parte con su tarea.', [('vellosidad', 'absorbe'), ('mitocondria', 'obtiene energía'), ('hígado', 'regula la glucosa'), ('linfa', 'lleva grasas')], 'Cada una cumple una función.'),
 MC('Una persona tiene dañadas muchas vellosidades. ¿Qué cabe esperar?', ['Absorbe menos nutrientes aunque coma variado.', 'Digiere el almidón solo en la boca.', 'Respira menos aire por minuto.'], 'Absorbe menos nutrientes aunque coma variado.', 'Hay menos superficie para absorber.', 'analizar')],
'4': [
 CLA('[[plato]] Armá el plato de un almuerzo escolar.', ['Verduras y frutas', 'Legumbres y cereales', 'Lácteos, carnes y huevos', 'Aceites y semillas'], [('ensalada de repollo', 0), ('durazno', 0), ('polenta', 1), ('garbanzos', 1), ('huevo duro', 2), ('aceite de oliva', 3)], 'Variedad de grupos en una comida.', 'aplicar'),
 TOK('[[oracion:Dato,Conclusión]] Armá la idea correcta sobre las etiquetas.', ['El primer ingrediente', 'es el que', 'más cantidad tiene.'], ['El primer ingrediente', 'es el que', 'más cantidad tiene.'], 'La lista va de mayor a menor.'),
 MS('¿Qué conviene mirar para comparar dos cereales de desayuno?', ['La lista de ingredientes.', 'Los sellos de advertencia.', 'El personaje dibujado en la caja.', 'El color del envase.'], ['La lista de ingredientes.', 'Los sellos de advertencia.'], 'El dibujo y el color no informan.', 'analizar'),
 KWIA('Un video asegura que hay que dejar de comer todos los cereales y legumbres para estar sano. Evaluá esa idea.', 'No conviene eliminar grupos enteros: cereales y legumbres aportan energía, fibra, proteínas y minerales; los cambios grandes se consultan con profesionales de salud.', 'Se valora que rechace eliminar grupos, diga qué aportan y sugiera consultar.')],
'5': [
 escape(MC('Relámpago. ¿Qué enzima empieza a actuar en la boca?', ['Amilasa', 'Pepsina', 'Tripsina'], 'Amilasa', 'Corta el almidón.')),
 MEM('Relámpago. En el almuerzo del comedor hay varios alimentos. Uní cada nutriente con un alimento que lo aporta.', [('proteína', 'huevo'), ('grasa', 'aceite'), ('calcio', 'queso'), ('fibra', 'acelga')], 'Fuentes habituales.'),
 sopa(['ENZIMA', 'HIERRO', 'CALCIO', 'PLATO', 'BILIS', 'LINFA'], 'Encontrá seis palabras de la misión.', 'Nutrición.'),
 TF('Relámpago. La bilis es una enzima que corta las grasas.', 'Falso', 'Las separa en gotitas, pero no es enzima.', 'error')]}

EX2 = [
 [1, MC('Un deportista quiere reparar sus músculos después de entrenar. ¿Qué macronutriente cumple esa función?', ['Proteína', 'Hierro', 'Vitamina C'], 'Proteína', 'Se necesita en cantidad grande.')],
 [1, CLA('Ubicá cada nutriente según su función principal.', ['Energía', 'Regulación'], [('almidón', 0), ('vitamina A', 1), ('azúcar', 0), ('yodo', 1)], 'Unos dan energía; otros regulan.')],
 [1, FB('En un análisis le dicen a Ana que su sangre lleva poco oxígeno porque le falta el mineral de la hemoglobina: el ___.', ['hierro'], 'Lleva oxígeno.')],
 [2, ORD('Ordená las estaciones que recorre un bocado de tarta.', ['Boca', 'Esófago', 'Estómago', 'Intestino delgado'], 'Camino del alimento.')],
 [2, MC('¿Qué le pasa a una enzima que se hierve?', ['Cambia de forma y deja de actuar.', 'Trabaja el doble de rápido.', 'Se convierte en glucosa.'], 'Cambia de forma y deja de actuar.', 'Se desnaturaliza.', 'analizar')],
 [2, TF('Después de cortar una molécula de almidón, la amilasa queda gastada y no puede volver a actuar.', 'Falso', 'Pueden actuar muchas veces.')],
 [3, SA('Al mirar el intestino con lupa se ven miles de salientes como deditos que aumentan el contacto. ¿Cómo se llaman? (una palabra)', ['vellosidades', 'las vellosidades', 'microvellosidades'], 'Aumentan el contacto.')],
 [3, UNI('Uní cada concepto.', [('catabolismo', 'libera energía'), ('anabolismo', 'construye moléculas'), ('absorción', 'pasa a la sangre o linfa')], 'Procesos distintos.')],
 [3, MC('Mientras una célula muscular trabaja con glucosa y oxígeno, ¿qué desechos produce además de energía?', ['Dióxido de carbono y agua', 'Oxígeno y almidón', 'Grasa y nitrógeno'], 'Dióxido de carbono y agua', 'Son sus desechos.')],
 [4, MC('En la lista «azúcar, harina, cacao», ¿qué hay en mayor cantidad?', ['Azúcar', 'Harina', 'Cacao'], 'Azúcar', 'El primero es el principal.', 'analizar')],
 [4, TF('Una alimentación equilibrada se evalúa por lo habitual y no por una sola comida.', 'Verdadero', 'Importa el conjunto.')],
 [4, FB('En el recreo hace calor y querés hidratarte sin sumar azúcar: la bebida más conveniente es el ___.', ['agua'], 'Hidrata sin agregados.')]]

CAR2 = {
'1': car(['¿Qué diferencia hay entre macronutrientes y micronutrientes? Da dos ejemplos de cada uno.', 'Anotá lo que comiste en una merienda y señalá qué nutriente principal aporta cada alimento.', 'El almuerzo A es arroz blanco con manteca; el B es arroz con lentejas, zanahoria y una naranja. Compará qué nutrientes aporta cada uno y justificá cuál es más completo.', 'Una huerta escolar cosecha acelga, porotos y tomates. Explicá qué nutrientes aportan y qué relación hay entre comer el tomate crudo junto con los porotos.'],
   ['Macro en gran cantidad, como proteínas y grasas; micro en poca, como hierro y vitamina C.', 'Ejemplo: pan, hidratos; queso, proteínas y calcio; banana, hidratos y minerales.', 'A aporta sobre todo hidratos y grasa; B suma proteínas, fibra, hierro y vitaminas, por eso es más completo y aprovecha mejor el hierro.', 'La acelga aporta vitaminas y minerales, los porotos proteínas y hierro; la vitamina C del tomate ayuda a absorber ese hierro.']),
'2': car(['¿Qué diferencia hay entre digestión mecánica y digestión química?', 'Hacé un esquema del tubo digestivo y anotá qué enzima o líquido actúa en tres lugares.', 'Dos vasos tienen gelatina: a uno le pusieron kiwi crudo y quedó líquido; al otro, kiwi hervido, y cuajó. Explicá qué muestra la prueba y por qué pasó eso.', 'Una persona mastica muy poco y traga trozos grandes. Explicá qué consecuencia tiene sobre el trabajo de las enzimas y compará con masticar bien.'],
   ['La mecánica trocea y mezcla; la química rompe moléculas con enzimas.', 'Boca: amilasa; estómago: pepsina y ácido; intestino delgado: bilis y jugos con enzimas.', 'El kiwi crudo tiene enzimas que cortan la proteína de la gelatina; el calor las desnaturaliza y entonces puede cuajar.', 'Los trozos grandes ofrecen menos superficie y las enzimas tardan más; al masticar bien aumenta el contacto y la digestión es más eficaz.']),
'3': car(['¿Qué es el metabolismo y cuáles son sus dos partes?', 'Dibujá una vellosidad y explicá con flechas qué pasa a la sangre y qué a la linfa.', 'Durante un partido, Tomi usa mucha glucosa y respira más rápido. Explicá qué relación hay entre esas dos cosas y qué función cumple la sangre.', 'Después de una lesión, el cuerpo repara un músculo y a la vez camina y piensa. Compará qué reacciones serían anabólicas y cuáles catabólicas, y justificá.'],
   ['Es el conjunto de reacciones celulares: catabolismo, que rompe, y anabolismo, que construye.', 'A la sangre pasan azúcares y aminoácidos; a la linfa, la mayoría de las grasas.', 'Las células obtienen energía de la glucosa usando oxígeno; la sangre lleva ambos y retira el dióxido de carbono, por eso se respira más rápido.', 'Reparar fibras une aminoácidos y gasta energía, es anabólico; obtener esa energía rompiendo glucosa es catabólico; ocurren a la vez.']),
'4': car(['¿Qué muestra el plato saludable y para qué sirve?', 'Copiá la lista de ingredientes de un envase de tu casa y marcá los tres primeros.', 'Yogur A: leche, fermentos. Yogur B: leche, azúcar, colorante, fermentos. Compará las dos listas y explicá qué indica el orden para elegir uno de todos los días.', 'En el kiosco de la escuela solo hay gaseosas y alfajores. Explicá qué problema trae si es la merienda habitual y compará dos propuestas para mejorarlo.'],
   ['Muestra la proporción aproximada de cada grupo de alimentos y el agua como bebida.', 'Los tres primeros son los ingredientes que están en mayor cantidad.', 'El A tiene solo leche y fermentos; el B suma azúcar en segundo lugar, o sea en buena cantidad, y colorante: para todos los días conviene el A.', 'Si es habitual aporta mucha azúcar y poca variedad; sumar fruta y agua o yogur sin azúcar mejora el aporte de vitaminas y calcio.'])}

guardar('contenido/naturales-2/mision-1/mision-1.json', L1, ajustes=ajustes(ACT1, EX1, CAR1, 'Nivel jefe: volver a la investigación'))
guardar('contenido/naturales-2/mision-2/mision-2.json', L2, ajustes=ajustes(ACT2, EX2, CAR2, 'Nivel jefe: nutrición humana'))
