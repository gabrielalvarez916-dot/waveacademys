# -*- coding: utf-8 -*-
# Lengua y Literatura II (Avanzado, Año 2) · Misiones 7 y 8: lección interactiva (reemplaza al PDF), 4 actividades por nivel, 4 generales, examen y carpeta nueva.
# Escrito en sesión. La carpeta se reescribe (consignas para hacer en papel, sin referirse al PDF).
import sys, random
sys.path.insert(0, 'tools/interactiva'); from armar import *

AZ = random.Random(278)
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


# ===== MISIÓN 7 · ORTOGRAFÍA Y PUNTUACIÓN (Profundiza: coma especificativa/explicativa, elíptica y parte adelantada; series; raya; comillas; revisión; tilde diacrítica)
def pun(c, signos, *it): return m('puntuar_x', consigna=c, signos=signos, items=[{'texto': t, 'ayuda': a} for t, a in it])
def armar_(c, *it): return m('armar_x', consigna=c, items=[{'cons': a, 'piezas': p} for a, p in it])
def bcomp(c, *t): return m('completar_banco_x', consigna=c, items=[{'texto': x} for x in t])
def forma(tipo, partes): return m('formato', items=[{'tipo': tipo, 'partes': [[a, b, '', c] for a, b, c in partes]}])
L7 = {}
L7['1'] = {'temas': [
 T('¿Algunos o todos?',
   colores(('La biblioteca', 'Los libros {{que estaban mojados|sin comas: solo una parte de los libros}} fueron a secarse.'), ('La biblioteca, con comas', 'Los libros, {{que estaban mojados|entre comas: todos los libros estaban mojados}}, fueron a secarse.'), ('El club', 'Los socios {{que pagaron la cuota|selecciona a algunos socios}} entran gratis.')),
   eleg('Elegí qué entiende quien lee cada oración.', [('«Las plantas que están junto a la ventana crecieron más».', ['Solo crecieron más las de la ventana', 'Todas las plantas están junto a la ventana', 'Ninguna planta creció'], 'Sin comas, la frase elige un grupo.'), ('«Las plantas, que están junto a la ventana, crecieron más».', ['Todas están junto a la ventana', 'Solo algunas están junto a la ventana', 'La ventana creció'], 'Entre comas, comenta algo de todas.'), ('«Mi único hermano, que vive lejos, vendrá».', ['Tengo un solo hermano y vive lejos', 'Tengo varios hermanos y viene uno', 'Nadie vive lejos'], '«Único» no deja elegir: la aclaración solo comenta.')]),
   ('Aclaración explicativa', 'Una aclaración explicativa va entre comas y agrega un comentario sobre todo lo nombrado; la especificativa, sin comas, selecciona una parte.'),
   'La diferencia no está en las palabras sino en la intención. Cuando se quiere identificar de cuáles se habla, la información es necesaria y no se encierra. Cuando ya se sabe de quiénes se habla y solo se suma un dato, ese dato podría quitarse y por eso va entre dos comas.',
   ['Sin comas: elige a algunos.', 'Entre comas: comenta sobre todos.', 'Las comas de la aclaración van de a dos.']),
 T('La coma que reemplaza un verbo',
   transf('Oración', ('El reparto de tareas', 'Sofía barre el aula y Dante barre el pasillo.', 'El verbo aparece dos veces.', [('Sofía barre el aula y Dante {{el pasillo}}.', 'Se calla el verbo repetido.'), ('Sofía barre el aula; Dante{{,}} el pasillo.', 'La coma ocupa el lugar de «barre» y el punto y coma separa las dos ideas.')], 'La coma elíptica evita repetir sin perder claridad.')),
   pun('Tocá entre las palabras y poné la coma o el punto y coma que falta.', ['', ',', ';'], ('Los lunes ensayamos teatro[[;]] los viernes[[,]] coro.', 'La coma ocupa el lugar de «ensayamos».'), ('Mi primo juega al vóley[[;]] mi prima[[,]] al hockey.', 'Falta un verbo en la segunda parte.'), ('En el norte hace calor[[;]] en el sur[[,]] frío.', 'El verbo «hace» no se repite.')),
   ('Coma elíptica', 'La coma elíptica es la que ocupa el lugar de un verbo que ya se dijo antes y que no se quiere repetir en la segunda parte.'),
   'Funciona porque el lector todavía recuerda el verbo de la primera parte y lo repone sin esfuerzo. Suele acompañarse de un punto y coma que separa las dos ideas, para que las comas no se confundan. Si el verbo de la segunda parte es distinto, hay que escribirlo.',
   ['Reemplaza un verbo ya dicho.', 'Se apoya en el paralelismo de las partes.', 'Si cambia la acción, el verbo se escribe.']),
 T('Cuando algo pasa al principio',
   ora(([['Cuando sonó la alarma,', 'momento adelantado'], ['todos salieron', 'oración principal'], ['en orden.', 'modo']], 'La coma marca dónde termina la parte que se adelantó.'), ([['Si traés tu cuaderno,', 'condición adelantada'], ['te explico', 'oración principal'], ['el ejercicio.', 'qué cosa']], 'Primero la condición, coma, y después lo principal.')),
   armar_('Armá la oración empezando por la parte que indica el momento o la condición.', ('Empezá por la condición.', ['Si terminás temprano,', 'podemos', 'jugar', 'un partido.']), ('Empezá por el momento.', ['Cuando bajó el río,', 'los vecinos', 'volvieron', 'a sus casas.']), ('Empezá por la concesión.', ['Aunque estaba cansada,', 'Irene', 'siguió', 'estudiando.'])),
   ('Parte adelantada', 'Cuando una condición, un momento o una concesión se escribe antes de la oración principal, se separa de ella con una coma.'),
   'En el orden habitual lo principal va primero y no hace falta ninguna marca. Al invertir el orden, el lector necesita saber dónde termina la introducción y dónde empieza lo central. La coma hace ese trabajo, sobre todo cuando la parte adelantada es larga o empieza con «si», «cuando» o «aunque».',
   ['Si, cuando, aunque: atención al orden.', 'La coma cierra la parte adelantada.', 'En el orden habitual suele no hacer falta.'])],
 'recuerda': [
  R('Explicativa', 'Va entre dos comas y comenta algo sobre todo el grupo que se nombra.', 'Los libros, que estaban mojados, se secaron.'),
  R('Especificativa', 'No lleva comas porque elige de qué parte del grupo se está hablando.', 'Los socios que pagaron entran gratis.'),
  R('Coma elíptica', 'Ocupa el lugar de un verbo dicho antes para no tener que repetirlo.', 'Los viernes, coro.'),
  R('Parte adelantada', 'La condición o el momento escrito al principio se cierra con una coma.', 'Cuando sonó la alarma, todos salieron.')]}
L7['2'] = {'temas': [
 T('Series que tienen comas adentro',
   tabla('Cómo ordenar una serie compleja', ['Paso', 'Qué se hace'], [['1', 'encontrar los grupos'], ['2', 'comas dentro de cada grupo'], ['3', 'punto y coma entre grupos']], 'Fueron al museo Ana, Luz y Pedro; al río, Simón y Vera.'),
   pun('Separá los grupos: coma dentro, punto y coma entre ellos.', ['', ',', ';'], ('Pintan el mural Rita[[,]] Joel y Uma[[;]] barren el patio Ian y Sol.', 'Primero los que pintan, después los que barren.'), ('Para la sopa usamos zapallo[[,]] puerro y apio[[;]] para el postre[[,]] peras y miel.', 'Hay dos comidas: dos grupos.'), ('El tren para en Lobos[[,]] los martes[[;]] en Roque Pérez[[,]] los jueves.', 'Cada pueblo va con su día.')),
   ('Serie compleja', 'Una serie compleja es una enumeración cuyos elementos ya tienen comas en su interior y por eso se separan entre sí con punto y coma.'),
   'Si todo se separa con comas, el lector no sabe dónde termina un grupo y empieza el otro. El punto y coma funciona como una pared entre habitaciones: adentro de cada una los elementos siguen separados por comas. Así una oración larga se lee de una sola vez.',
   ['Comas adentro del grupo.', 'Punto y coma entre grupos.', 'El punto cierra toda la serie.']),
 T('Antes de un conector, en oraciones largas',
   m('conectores', items=[{'relacion': 'oposición', 'a': 'Ensayamos la obra durante semanas, incluso los sábados', 'b': 'la función salió con varios olvidos', 'ok': ['; sin embargo,', '; no obstante,'], 'mal': [', por eso,', '; además,'], 'porque_mal': 'Esos conectores no marcan oposición.'}, {'relacion': 'consecuencia', 'a': 'Cortaron la calle principal, la de la estación, por las obras', 'b': 'el colectivo cambió su recorrido', 'ok': ['; por lo tanto,', '; en consecuencia,'], 'mal': ['; aunque,', ', pero,'], 'porque_mal': 'Acá un hecho provoca el otro, no lo contradice.'}]),
   bcomp('Completá con los signos y el conector en su lugar.', 'Estudiamos el mapa, las rutas y los horarios[[;]] sin embargo[[,]] nos perdimos.', 'El club cerró la pileta, la más grande[[;]] por lo tanto[[,]] las clases pasan al gimnasio.'),
   ('Punto y coma ante conector', 'Cuando las dos ideas son largas o ya tienen comas, el conector que las une lleva punto y coma antes y coma después.'),
   'En oraciones cortas alcanza con una coma o con un punto. El problema aparece cuando cada idea trae sus propias comas: hace falta un signo más fuerte para marcar dónde empieza la segunda. El punto también es posible, pero el punto y coma muestra que las dos ideas siguen muy ligadas.',
   ['Punto y coma antes del conector.', 'Coma después del conector.', 'Sirve para sin embargo, por lo tanto, en consecuencia.']),
 T('El punto y los otros signos',
   forma('un cartel con signos combinados', [('Comillas', 'La portera avisó: «Hoy se sale por atrás».', 'El punto va después de la comilla de cierre.'), ('Paréntesis', 'La salida es a las cinco (no a las seis).', 'Primero se cierra el paréntesis y después va el punto.'), ('Pregunta', '¿Trajiste la autorización?', 'El signo de cierre ya termina la oración: no se agrega punto.'), ('Título', 'Aviso a las familias', 'Los títulos no llevan punto final.')]),
   mx('Tocá las oraciones que están bien puntuadas.', '[[El cartel decía «Cerrado».|1]] [[El cartel decía «Cerrado.»|0]] [[¿Quién tiene la llave?.|0]] [[Llegamos tarde (otra vez).|1]]', '[[¡Qué susto!|1]] [[¡Qué susto!.|0]] [[Volvió sin nada (ni las zapatillas.)|0]] [[Gritó «¡gol!».|1]]'),
   ('Punto con otros signos', 'El punto se escribe después de las comillas y del paréntesis de cierre, y nunca se agrega detrás de un signo de pregunta o exclamación.'),
   'Estos casos generan dudas porque dos signos quedan juntos. La regla general en castellano es que el punto cierra toda la oración, así que queda por fuera de lo que encierran comillas y paréntesis. Los signos de pregunta y de exclamación, en cambio, ya funcionan como cierre.',
   ['Comillas y paréntesis: punto afuera.', 'Después de ? o ! no va punto.', 'Los títulos van sin punto.'])],
 'recuerda': [
  R('Serie compleja', 'Los grupos que ya tienen comas se separan entre sí con punto y coma.', 'Rita, Joel y Uma; Ian y Sol'),
  R('Conector en oración larga', 'Lleva punto y coma antes y una coma después para marcar el corte.', 'ensayamos; sin embargo, nos olvidamos'),
  R('Comillas y punto', 'El punto se escribe siempre después de la comilla que cierra la cita.', 'Avisó: «Hoy no».'),
  R('Signos de cierre', 'Después de un signo de pregunta o exclamación no se agrega otro punto.', '¿Venís temprano?')]}
L7['3'] = {'temas': [
 T('La raya en un diálogo',
   forma('un diálogo de cuento', [('Parlamento', '—La puerta está trabada.', 'La raya abre y va pegada a la primera palabra.'), ('Verbo de decir', '—La puerta está trabada —avisó Gael.', 'El inciso del narrador empieza con raya y en minúscula.'), ('Sigue hablando', '—La puerta está trabada —avisó Gael—. Probemos la ventana.', 'Se cierra el inciso con otra raya y el punto va después.'), ('Responde otro', '—Voy yo.', 'Cada cambio de hablante va en una línea nueva.')]),
   armar_('Armá la línea de diálogo bien puntuada.', ('El narrador usa un verbo de decir.', ['—No hay luz', '—susurró', 'Olga.']), ('El parlamento sigue después del inciso.', ['—Esperen', '—pidió Juan—.', 'Falta uno.']), ('Es una acción, no un verbo de decir.', ['—Listo.', '—Guardó', 'la linterna.'])),
   ('Raya de diálogo', 'En un relato, la raya introduce cada intervención de un personaje y separa lo que dice de las palabras que agrega el narrador.'),
   'El lector distingue dos voces gracias a la raya. Lo que dice el narrador con verbos como «avisó» o «susurró» va en minúscula porque completa la misma oración. Si el narrador cuenta una acción distinta, como guardar una linterna, se cierra la oración y se empieza con mayúscula.',
   ['Una línea nueva por cada hablante.', 'Verbo de decir: minúscula.', 'Otra acción: punto y mayúscula.']),
 T('La raya que encierra un inciso',
   colores(('Inciso', 'El puente —{{el único que cruza el arroyo|dato intercalado que se quiere destacar}}— está en obra.'), ('Comparemos', 'El puente, {{el único que cruza el arroyo|con comas el inciso llama menos la atención}}, está en obra.')),
   pun('Encerrá el inciso con dos rayas.', ['', '—'], ('La directora[[—]] y nadie más[[—]] tiene esa llave.', 'El inciso es «y nadie más».'), ('Aquel verano[[—]] el más caluroso que recuerdo[[—]] aprendí a nadar.', 'El inciso describe el verano.'), ('Su respuesta[[—]] un simple gesto[[—]] bastó.', 'El inciso aclara cuál fue la respuesta.')),
   ('Inciso con rayas', 'Dos rayas pueden encerrar un comentario intercalado dentro de una oración para destacarlo más de lo que lo harían las comas.'),
   'Comas, rayas y paréntesis sirven para intercalar información, pero no suenan igual. Las comas integran el dato, el paréntesis lo deja en segundo plano y la raya lo pone de relieve. En los incisos, la raya de apertura va separada de la palabra anterior y pegada a la que sigue.',
   ['Siempre de a dos dentro de la oración.', 'Destacan el dato intercalado.', 'Si se quita el inciso, la oración sigue entera.']),
 T('Citar con comillas',
   m('citar', items=[{'original': 'Los humedales filtran el agua y frenan las crecidas.', 'cita': 'filtran el agua y frenan las crecidas', 'parafrasis': 'Según la autora, estos ambientes limpian el agua y reducen las inundaciones', 'f': {'autor': 'Ríos, Marta', 'anio': 2024, 'titulo': 'Cuadernos del delta', 'editorial': 'Escolar'}}]),
   unir('Uní cada oración con el uso de sus comillas.', [('Su cartel decía «Se busca gato»', 'copia palabras textuales'), ('Me gustó el poema «La siesta»', 'nombra una parte de un libro'), ('Qué «ordenado» dejaste todo', 'marca ironía'), ('«Sol» tiene tres letras', 'habla de la palabra misma')], [('El jurado dictaminó «empate»', 'copia palabras textuales'), ('Leé el capítulo «El regreso»', 'nombra una parte de un libro'), ('Fue un viaje «cortito» de doce horas', 'marca ironía'), ('«Ayer» es un adverbio', 'habla de la palabra misma')]),
   ('Comillas', 'Las comillas señalan que un fragmento tiene un estatus especial: es de otra persona, es un título parcial, es irónico o nombra una palabra.'),
   'Quien lee interpreta las comillas según el contexto. Por eso conviene no usarlas para resaltar cualquier cosa: una palabra entrecomillada sin motivo se entiende como burla o duda. Cuando se cita, lo que queda adentro debe copiarse exactamente como estaba en el original.',
   ['Cita, título parcial, ironía o la palabra misma.', 'La cita no se modifica.', 'No sirven para dar énfasis.'])],
 'recuerda': [
  R('Raya de diálogo', 'Abre cada intervención de un personaje y va pegada a la primera palabra.', '—Voy yo.'),
  R('Verbo de decir', 'El comentario del narrador con ese tipo de verbo se escribe en minúscula.', '—No hay luz —susurró Olga.'),
  R('Inciso', 'Dos rayas destacan un comentario intercalado que podría quitarse de la oración.', 'La directora —y nadie más— la tiene.'),
  R('Usos de comillas', 'Marcan citas, títulos de partes, ironías o la mención de una palabra.', 'el poema «La siesta»')]}
L7['4'] = {'temas': [
 T('Revisar en capas',
   revis(('Aviso de la kermés', 'la kermes es el sabado si llueve se pasa al salon traigan su vaso', [('Se entiende qué, cuándo y dónde', True), ('Cada oración termina con punto', False, 'están todas pegadas'), ('La condición adelantada lleva coma', False, 'falta después de «llueve»'), ('Tildes puestas', False, 'kermés, sábado, salón')], 'La kermés es el sábado. Si llueve, se pasa al salón. Traigan su vaso.')),
   orden('Ordená las vueltas de una revisión.', ['Comprobar que se entiende la idea', 'Marcar dónde termina cada oración', 'Revisar tildes y homófonos', 'Releer en voz alta'], ['Ver que no falte información', 'Ordenar la puntuación', 'Corregir las tildes', 'Hacer una lectura final']),
   ('Revisión por capas', 'Revisar por capas consiste en releer un texto varias veces, atendiendo en cada vuelta a un solo tipo de problema.'),
   'El orden importa: si primero se corrigen las tildes y después se cambian oraciones enteras, hay que volver a empezar. Por eso se va de lo grande a lo chico: sentido, puntuación, ortografía y lectura final. Cada vuelta es corta porque se busca una sola cosa.',
   ['De lo grande a lo chico.', 'Una sola búsqueda por vuelta.', 'Cerrar leyendo en voz alta.']),
 T('La tilde que distingue',
   marcar('Par', ('Té y te', 'Ella {{te|pronombre, sin tilde}} preparó un {{té|bebida, con tilde}}.', 'Misma forma, distinta función.'), ('De y dé', 'Quiere que le {{dé|verbo dar}} una mano {{de|preposición}} pintura.', 'La tilde señala al verbo.'), ('Mí y mi', 'Para {{mí|pronombre}}, {{mi|posesivo}} barrio es el mejor.', 'Delante de un sustantivo, mi no lleva tilde.'), ('Sí y si', 'Dijo que {{sí|afirmación}}, {{si|condición}} no llovía.', 'La afirmación lleva tilde.')),
   compl('Elegí la forma correcta.', '¿Querés un [[té/te]] o preferís jugo?', 'Guardá esto para [[mí/mi]].', 'No creo que [[él/el]] lo sepa.', 'Ojalá me [[dé/de]] permiso.', 'Claro que [[sí/si]] voy.', 'Yo no [[sé/se]] andar en bici.'),
   ('Tilde diacrítica', 'La tilde diacrítica es la que diferencia dos palabras que se escriben igual pero cumplen funciones distintas en la oración.'),
   'No depende de las reglas de agudas y graves: casi todas estas palabras tienen una sola sílaba. Para decidir hay que mirar qué hace la palabra. Si nombra una bebida, reemplaza a una persona o es un verbo, suele llevar tilde; si acompaña o conecta, no.',
   ['Mirar la función, no el sonido.', 'té, dé, mí, sí, sé, él, tú, más.', 'El corrector automático no siempre las distingue.']),
 T('Los cuatro porqués',
   colores(('Pregunta', '¿{{Por qué|pregunta por la causa}} cerraron?'), ('Respuesta', 'Cerraron {{porque|da la causa}} están pintando.'), ('Sustantivo', 'Nadie explicó el {{porqué|el motivo: lleva artículo}}.'), ('Por el cual', 'Ese es el motivo {{por que|equivale a «por el cual»}} luchamos.')),
   clas('¿Qué forma corresponde en cada hueco?', ['por qué', 'porque', 'porqué'], [['No entiendo ___ gritan', 0], ['¿___ no avisaste?', 0], ['Faltó ___ tenía fiebre', 1], ['Me río ___ es gracioso', 1], ['Quiero saber el ___', 2], ['Cada ___ tiene respuesta', 2]]),
   ('Porqués', 'La familia del porqué tiene formas que suenan igual y se escriben distinto según pregunten, respondan o nombren un motivo.'),
   'Para elegir la forma correcta conviene probar un reemplazo: si se puede agregar «razón», como en «por qué razón», va separado y con tilde. Si se puede cambiar por «ya que», va junto y sin tilde. Si lleva «el» o «un» delante, es un sustantivo y va junto y con tilde.',
   ['por qué: pregunta, directa o indirecta.', 'porque: da la causa.', 'el porqué: el motivo.'])],
 'recuerda': [
  R('Revisión por capas', 'Cada relectura atiende un solo problema, empezando por el sentido del texto.', 'idea, puntos, tildes, voz alta'),
  R('Tilde diacrítica', 'Distingue palabras de igual escritura que cumplen funciones diferentes en la oración.', 'mi barrio / para mí'),
  R('Por qué y porque', 'El primero pregunta por la causa y el segundo la responde en la oración.', '¿Por qué? Porque sí.'),
  R('El porqué', 'Es un sustantivo que significa motivo y suele llevar un artículo delante.', 'el porqué del retraso')]}

ACT7 = {
'1': [
 MC('[[comparar]] Un cartel avisa a un curso de treinta chicos que solo algunos deben volver. ¿Cuál lo dice bien?', ['A: | «Los chicos que deben materias | vuelven en febrero.»', 'B: | «Los chicos, que deben materias, | vuelven en febrero.»', 'C: | «Los chicos que, deben materias | vuelven en febrero.»'], 'A: | «Los chicos que deben materias | vuelven en febrero.»', 'Sin comas, la aclaración selecciona a una parte del curso.', 'analizar'),
 TAP('[[error]] En este mensaje hay una línea mal puntuada. Tocala.', ['Si refresca, llevá un abrigo.', 'Mi mamá, que cocina muy bien hará una tarta.', 'Yo llevo los vasos; Lara, los platos.'], 1, 'La aclaración se abre con coma y hay que cerrarla después de «bien».'),
 FB('Completá la regla con las dos palabras: en «Los sábados voy al club; los domingos, a la plaza», la coma ocupa el lugar del verbo «___» y se llama coma ___.', ['voy', ['elíptica', 'eliptica']], 'El verbo no se repite y la coma lo reemplaza.'),
 MS('Marcá las oraciones en las que la coma después de la primera parte es necesaria y está bien puesta.', ['Cuando llegó el micro, subimos todos.', 'Aunque había viento, armaron la carpa.', 'El perro de mi vecina, ladra de noche.', 'Los chicos del barrio, juegan en la cancha.'], ['Cuando llegó el micro, subimos todos.', 'Aunque había viento, armaron la carpa.'], 'La coma cierra una parte adelantada; nunca separa el sujeto de su verbo.', 'analizar')],
'2': [
 ORD('[[etapas]] Ordená las partes para formar una serie bien organizada que empieza por los que atienden.', ['En el puesto atienden Noa y Bruno;', 'cobran Iris y Valentín;', 'y arman las bolsas', 'los chicos de primero.'], 'Cada tarea queda separada por punto y coma.', 'aplicar'),
 MC('[[comparar]] ¿Cuál organiza bien los horarios de dos talleres?', ['Uno: | «Teatro, lunes y jueves; | huerta, martes.»', 'Dos: | «Teatro, lunes y jueves, | huerta, martes.»', 'Tres: | «Teatro; lunes y jueves, | huerta; martes.»'], 'Uno: | «Teatro, lunes y jueves; | huerta, martes.»', 'La coma une cada taller con sus días y el punto y coma separa los talleres.', 'analizar'),
 TF('En «Mi abuela repite «despacio se llega lejos.»» el punto está bien ubicado dentro de las comillas.', 'Falso', 'El punto va después de la comilla de cierre.', 'error'),
 FB('Completá los dos signos que faltan: «Regamos la huerta todos los días del verano___ sin embargo___ las acelgas se secaron».', [';', ','], 'Antes del conector va punto y coma y después, coma.')],
'3': [
 TAP('[[error]] Tocá la línea del diálogo que está mal escrita.', ['—¿Viste la luna? —preguntó Ciro.', '—Está enorme —Respondió Alma.', '—Saquemos una foto.'], 1, '«Respondió» es un verbo de decir: va en minúscula.'),
 CLA('[[esquema]] Ubicá cada oración según para qué usa las comillas.', ['Cita textual', 'Ironía', 'Parte de una obra'], [('El árbitro escribió «conducta antideportiva» en el informe.', 0), ('Tu «puntualidad» nos dejó media hora esperando.', 1), ('El cuento «La tormenta» abre la antología.', 2), ('El folleto promete «entrada libre».', 0), ('Qué «silencioso» tu ensayo de batería.', 1), ('La canción «Río abajo» cierra el disco.', 2)], 'El contexto indica qué función cumplen las comillas.'),
 MC('En «Nuestra profesora —la que canta en el coro— organizó el acto», ¿qué función cumplen las dos rayas?', ['Encierran un comentario intercalado y lo destacan', 'Indican que habla un personaje del relato', 'Separan los elementos de una lista larga'], 'Encierran un comentario intercalado y lo destacan', 'Es un inciso: si se quita, la oración sigue completa.', 'analizar'),
 TOK('Ordená las piezas para escribir una línea de diálogo correcta, con el verbo de decir después de lo que dice el personaje.', ['—Me', 'olvidé', 'las llaves', '—confesó', 'Renata.'], ['—Me', 'olvidé', 'las llaves', '—confesó', 'Renata.'], 'Primero el parlamento con su raya y después el inciso en minúscula.')],
'4': [
 CLA('[[esquema]] Cada error se detecta en una vuelta distinta de revisión. Ubicalo.', ['Sentido', 'Puntuación', 'Ortografía'], [('No se dice a qué hora es el encuentro', 0), ('Dos oraciones quedaron pegadas sin punto', 1), ('«Tambien» quedó sin tilde', 2), ('El segundo párrafo contradice al primero', 0), ('Falta la coma después de una condición larga', 1), ('«Avia» en lugar de «había»', 2)], 'Cada capa busca un tipo de problema.'),
 TAP('[[error]] Tocá la línea con un error de tilde o de porqué.', ['Para mí, el recreo es lo mejor.', 'No entiendo porque no atiende.', 'Él tomó un té con leche.'], 1, 'Es una pregunta indirecta: se escribe «por qué».'),
 FB('Completá con la forma correcta: «Todavía no sé el ___ de su enojo, ___ no me contó nada».', [['porqué'], ['porque']], 'Con artículo es «porqué»; para dar la causa, «porque».'),
 SA('Corregí esta oración y escribila completa: «Si queres mas te lo doy».', ['Si querés más, te lo doy.', 'Si querés más, te lo doy', 'Si quieres más, te lo doy.', 'Si quieres más, te lo doy'], '«Más» indica cantidad y la condición adelantada lleva coma.')],
'5': [
 escape(MC('Relámpago. ¿Qué signo separa dos grupos que ya tienen comas en su interior?', ['El punto y coma', 'La raya', 'Las comillas'], 'El punto y coma', 'Marca una separación mayor que la coma.')),
 MEM('Relámpago. Uní cada signo o marca con su trabajo.', [('Coma elíptica', 'reemplaza un verbo'), ('Raya', 'abre un parlamento'), ('Comillas', 'copian palabras'), ('Tilde diacrítica', 'distingue él de el')], 'Cada marca con su función.'),
 sopa(['COMA', 'PUNTO', 'RAYA', 'COMILLAS', 'TILDE', 'INCISO'], 'Encontrá seis palabras de la puntuación y la ortografía.', 'Son las marcas de la misión.'),
 TF('Relámpago. Después de un signo de exclamación que cierra la oración hay que agregar un punto.', 'Falso', 'El signo de cierre ya termina la oración.', 'error')]}

EX7 = [
 [1, MC('Un club tiene diez canchas y todas se inundaron. ¿Qué oración lo cuenta correctamente?', ['«Las canchas, que se inundaron, están cerradas.»', '«Las canchas que se inundaron están cerradas.»', '«Las canchas que, se inundaron están cerradas.»'], '«Las canchas, que se inundaron, están cerradas.»', 'Entre comas, el comentario vale para todas.', 'analizar')],
 [1, FB('Completá: en «Julián estudia música; su hermana, danza», la coma reemplaza al verbo ___ para no repetirlo.', ['estudia'], 'Es una coma elíptica.')],
 [1, TAP('Tocá la oración que tiene una coma de más.', ['Cuando aclaró, seguimos viaje.', 'La maestra de mi hermano, vive enfrente.', 'Dani trae hielo; Pili, limones.'], 1, 'No se separa el sujeto de su verbo.')],
 [2, ORD('Ordená los pasos para puntuar una enumeración con varios grupos.', ['Identificar cuántos grupos hay', 'Separar con comas lo que está dentro de cada grupo', 'Poner punto y coma entre los grupos', 'Cerrar la oración con punto'], 'De adentro hacia afuera.')],
 [2, MS('Marcá las oraciones que tienen bien combinados el punto y los otros signos.', ['El aviso dice «No correr».', 'Cerramos el viernes (feriado).', '¿Quién viene?.', 'La nota decía «Volvé.»'], ['El aviso dice «No correr».', 'Cerramos el viernes (feriado).'], 'El punto queda fuera de comillas y paréntesis.', 'analizar')],
 [2, MC('¿Qué puntuación conviene en «Juntamos tapitas, papel y vidrio todo el año___ sin embargo, no llegamos a la meta»?', ['Punto y coma', 'Una coma sola', 'Ningún signo'], 'Punto y coma', 'La primera idea ya tiene comas y el conector inicia la segunda.')],
 [3, SA('Escribí bien esta línea de cuento: «-Apuren -Dijo el guía.»', ['—Apuren —dijo el guía.', '—Apuren —dijo el guía', '—¡Apuren! —dijo el guía.'], 'Raya larga y verbo de decir en minúscula.')],
 [3, CLA('Ubicá cada caso según el signo que necesita.', ['Raya', 'Comillas'], [('Abrir lo que dice un personaje en un cuento', 0), ('Copiar una frase de un folleto dentro de una nota', 1), ('Destacar un comentario intercalado', 0), ('Mostrar que una palabra se usa con burla', 1)], 'Cada signo tiene sus trabajos.')],
 [3, TF('En «Su «ayuda» consistió en mirar cómo trabajábamos», las comillas indican ironía.', 'Verdadero', 'Se dice «ayuda» para señalar lo contrario.')],
 [4, MC('¿Qué oración usa bien las tildes que distinguen palabras?', ['«Él quiere que le dé más té.»', '«El quiere que le de mas te.»', '«Él quiere que le de más te.»'], '«Él quiere que le dé más té.»', 'Pronombre, verbo, cantidad y bebida llevan tilde.')],
 [4, FB('Completá: «¿___ volviste tan tarde? ___ se rompió la cadena de la bici».', [['Por qué'], ['Porque']], 'El primero pregunta y el segundo responde.')],
 [4, KW('Un compañero corrige solo las tildes y entrega. Explicá qué le falta revisar antes.', [['sentido', 'idea*', 'entien*', 'informaci*'], ['puntua*', 'punto*', 'coma*', 'oracion*']], 'Antes de las tildes conviene revisar que el texto se entienda y que la puntuación esté bien.', 2, 'error')]]

def cn(*c): return CARPETA(*c)
CAR7 = {
 '1': CARPETA(['¿Qué diferencia de sentido hay entre «Los árboles que estaban secos se podaron» y la misma oración con comas? Explicalo.', '¿Qué es una coma elíptica? Dalo con un ejemplo tuyo.', '«Las entradas que no se retiren se venderán en la puerta. Mi tía que es fanática, ya retiró la suya. Si sobran lugares habrá una segunda función.»\n\nReescribí las tres oraciones con la puntuación corregida y explicá cada cambio.', 'Escribí una invitación de cinco o seis oraciones que use una aclaración entre comas, una coma elíptica y una condición adelantada.'],
   ['analizar', 'recordar', 'aplicar', 'analizar'], ['Sin comas, solo se podaron los que estaban secos. Con comas, todos estaban secos y todos se podaron.', 'Es la coma que reemplaza un verbo ya dicho. Ej.: «Yo llevo pan; Ana, queso».', '«Las entradas que no se retiren se venderán en la puerta» (sin comas: elige cuáles). «Mi tía, que es fanática, ya retiró la suya» (falta cerrar y abrir la aclaración). «Si sobran lugares, habrá una segunda función» (condición adelantada).', 'Ejemplo posible: «Si querés venir, avisá antes del viernes. La fiesta, que es en mi patio, empieza a las seis. Yo pongo la música; vos, las ganas.» Revisá: ¿usaste los tres casos? ¿Las comas de la aclaración son dos? ¿Se entiende a quiénes te referís?'], ['pregunta', 'pregunta', 'transformar', 'escritura']),
 '2': CARPETA(['¿Cuándo conviene usar punto y coma en una enumeración? Explicá con un ejemplo.', '¿Dónde va el punto cuando una oración termina entre paréntesis o entre comillas?', 'Datos sueltos: Grupo A, lunes, sala de música. Grupo B, miércoles, patio. Grupo C, viernes, biblioteca. Los tres grupos ensayan de tarde, pero el B suspende si llueve.\n\nOrganizá toda la información en dos oraciones usando comas, punto y coma y punto.', 'Escribí un aviso escolar de cinco o seis oraciones sobre el reparto de tareas de un festival, con al menos una serie de grupos y un conector precedido por punto y coma.'],
   ['recordar', 'recordar', 'analizar', 'analizar'], ['Cuando los elementos ya tienen comas adentro. Ej.: «Vinieron Ana, de Junín; Leo, de Azul».', 'Después del signo que cierra.', 'Ejemplo posible: «Los grupos ensayan de tarde: el A, los lunes, en la sala de música; el B, los miércoles, en el patio; el C, los viernes, en la biblioteca. El B, si llueve, suspende.»', 'Ejemplo posible: «Para el festival, Rocío y Amir arman el escenario; Tiago, el sonido. Faltan sillas; por lo tanto, cada curso trae diez.» Revisá: ¿separaste los grupos? ¿El conector tiene punto y coma antes y coma después?'], ['pregunta', 'pregunta', 'organizar', 'escritura']),
 '3': CARPETA(['¿En qué casos el comentario del narrador va en minúscula después de la raya?', 'Nombrá tres usos de las comillas y da un ejemplo de cada uno.', '«-Se cortó la soga- Gritó Pedro.- Traigan otra.\n-No hay otra- dijo Luz.»\n\nRevisá el diálogo: copialo corregido y explicá qué errores tenía.', 'Escribí una escena de seis u ocho líneas entre dos personas que encuentran algo perdido. Usá raya, un inciso del narrador y una cita entre comillas.'],
   ['recordar', 'aplicar', 'error', 'analizar'], ['Cuando usa un verbo de decir (dijo, preguntó, gritó).', 'Ejemplos: cita textual, título de una parte de una obra, ironía o mención de una palabra.', '«—Se cortó la soga —gritó Pedro—. Traigan otra.\n—No hay otra —dijo Luz.» Iban rayas y no guiones, pegadas a las palabras; el verbo de decir en minúscula y el punto después de la segunda raya.', 'Ejemplo posible: «—Mirá lo que había en el banco —dijo Teo—. Es un cuaderno.\n—Tiene escrito «Privado» en la tapa.» Revisá: ¿cada hablante tiene su línea? ¿Las rayas van pegadas? ¿La cita está copiada entre comillas?'], ['pregunta', 'pregunta', 'revisar', 'escritura']),
 '4': CARPETA(['¿Por qué conviene revisar el sentido antes que las tildes?', 'Explicá la diferencia entre «por qué», «porque» y «el porqué» con tres oraciones tuyas.', '«Lucas escribió: No te dije porque estaba enojado. Su amiga le contestó preguntando: porque.»\n\n¿Qué quiso preguntar la amiga y cómo debió escribirlo? ¿Qué podría entender mal Lucas? Justificá.', 'Escribí un mensaje de seis oraciones para pedir disculpas por una demora. Después revisalo en cuatro vueltas y anotá qué cambiaste en cada una.'],
   ['analizar', 'aplicar', 'analizar', 'aplicar'], ['Porque si después se cambian oraciones, las correcciones de tildes se pierden o hay que repetirlas.', 'Ejemplos: «¿Por qué lloviste?», «Me fui porque era tarde», «No sé el porqué».', 'Quiso preguntar la causa: «¿Por qué?». Escrito «porque» parece una respuesta que empieza y queda cortada.', 'Ejemplo posible: «Perdón por llegar tarde. Si te parece, mañana salgo antes.» Revisá: ¿hiciste las cuatro vueltas? ¿Anotaste los cambios? ¿Usaste bien los porqués?'], ['pregunta', 'pregunta', 'inferir', 'escritura'])}

def ajustes(act, ex, car, tit):
    def f(M):
        M['act'] = act; M['examen'] = ex; M['practica'] = 'Actividades generales'; M['examen_titulo'] = tit
        for n, fn in car.items(): fn(M['niveles'].setdefault(n, {}))
    return f

# ===== MISIÓN 8 · EL DISCURSO REFERIDO
def bcomp(c, *t): return m('completar_banco_x', consigna=c, items=[{'texto': x} for x in t])
def forma(tipo, partes): return m('formato', items=[{'tipo': tipo, 'partes': [[a, b, '', c] for a, b, c in partes]}])
def armar_(c, *it): return m('armar_x', consigna=c, items=[{'cons': a, 'piezas': p} for a, p in it])
def refor(c, *it): return m('transformar_x', consigna=c, items=[{'cons': a, 'texto': t, 'pide': p, 'modelo': mo, 'ayuda': h} for a, t, p, mo, h in it])
L8 = {}
L8['1'] = {'temas': [
 T('Citar o contar',
   colores(('En directo', 'El chofer avisó: {{«El micro sale en cinco minutos»|palabras exactas, entre comillas}}.'), ('En indirecto', 'El chofer avisó {{que|nexo que une}} {{el micro salía en cinco minutos|la idea contada por otro}}.'), ('Otro caso', 'La guardavidas gritó: {{«Salgan del agua»|palabras exactas}}.')),
   clas('¿Discurso directo o indirecto?', ['Directo', 'Indirecto'], [['«Ya llegué», avisó Beto.', 0], ['Beto avisó que ya había llegado.', 1], ['Mía dijo: «Me aburro».', 0], ['Mía dijo que se aburría.', 1], ['El cartero explicó que no había nadie.', 1], ['—Falta sal —opinó el cocinero.', 0]]),
   ('Directo e indirecto', 'El discurso directo reproduce las palabras tal como se dijeron y el indirecto las incorpora a la voz de quien cuenta, unidas por un nexo.'),
   'Elegir una forma u otra cambia el efecto. El directo acerca al lector a la escena y conserva el tono de quien habló, por eso aparece en cuentos y entrevistas. El indirecto resume y ordena, por eso es habitual en informes y noticias.',
   ['Directo: comillas o raya y palabras exactas.', 'Indirecto: nexo «que» y sin comillas.', 'No mezclar las dos formas en la misma cita.']),
 T('Quién es «yo» ahora',
   transf('Frase', ('Las zapatillas', 'Rocco dijo: «Yo lavo mis zapatillas».', '«Yo» y «mis» se refieren a Rocco.', [('Rocco dijo que {{él}} lavaba mis zapatillas.', 'La primera persona pasa a tercera.'), ('Rocco dijo que él lavaba {{sus}} zapatillas.', 'El posesivo también cambia: si no, parecerían las mías.')], 'Persona y posesivo cambian juntos.')),
   compl('Elegí la palabra que mantiene el sentido original.', 'Elena dijo: «Me gusta mi barrio». → Elena dijo que [[le/me/te]] gustaba su barrio.', 'Abel me dijo: «Te presto mi regla». → Abel me dijo que me prestaba [[su/mi/tu]] regla.', 'Las chicas dijeron: «Nosotras ganamos». → Las chicas dijeron que [[ellas/nosotras/ustedes]] habían ganado.'),
   ('Cambio de persona', 'Al pasar al indirecto, los pronombres y posesivos se ajustan según quién cuenta y a quién se refería la persona que habló.'),
   'No alcanza con reemplazar siempre yo por él. Hay que preguntarse a quién señalaba cada palabra en la situación original. Si me hablaron a mí, el «te» de quien hablaba se convierte en «me» cuando yo lo cuento. El verbo concuerda con la nueva persona.',
   ['yo → él o ella (si habla otro).', 'te → me (si me lo dijeron a mí).', 'mi → su; el verbo acompaña.']),
 T('Cuidar la ambigüedad',
   forma('una cita que se puede confundir', [('Lo que pasó', 'Flor le dijo a Pía: «Tu gata está en mi patio».', 'Partimos de las palabras exactas.'), ('Paso apurado', 'Flor le dijo a Pía que su gata estaba en su patio.', '¿De quién es la gata? ¿De quién es el patio?'), ('Aclaramos', 'Flor le dijo a Pía que la gata de Pía estaba en el patio de Flor.', 'Se nombra a la persona en lugar de usar «su».'), ('Más natural', 'Flor le avisó a Pía que tenía a su gata en el patio de casa.', 'Se reacomoda la frase para que no haya dudas.')]),
   eleg('Elegí la versión que no deja dudas.', [('Juli le dijo a Ramiro: «Perdí tu gorra».', ['Juli le dijo a Ramiro que había perdido la gorra de él', 'Juli le dijo a Ramiro que perdí tu gorra', 'Juli dijo que su gorra se perdió'], 'La gorra es de Ramiro y la perdió Juli.'), ('Omar le contó a Sergio: «Mi hermano te busca».', ['Omar le contó a Sergio que el hermano de Omar lo buscaba', 'Omar le contó a Sergio que su hermano su buscaba', 'Sergio contó que mi hermano te busca'], 'Hay que aclarar de quién es el hermano.'), ('Ada le dijo a su tía: «Te extraño».', ['Ada le dijo a su tía que la extrañaba', 'Ada le dijo a su tía que te extraño', 'La tía le dijo a Ada que se extrañaba'], 'El «te» señalaba a la tía.')]),
   ('Ambigüedad', 'Hay ambigüedad cuando una palabra como «su» puede referirse a más de una persona y el lector no sabe a cuál de ellas señala.'),
   'El indirecto junta en una sola voz personas que antes estaban bien separadas por el yo y el tú. Cuando hay dos personas del mismo tipo, conviene nombrarlas o cambiar la construcción. Releer pensando en alguien que no estuvo presente ayuda a detectar el problema.',
   ['«su» puede ser de varias personas.', 'Nombrar a quien corresponde.', 'Releer como quien no estuvo.'])],
 'recuerda': [
  R('Discurso directo', 'Reproduce las palabras tal cual se dijeron, marcadas con comillas o con raya.', '«Salgan del agua»'),
  R('Discurso indirecto', 'Cuenta lo dicho desde la voz de quien narra, unido con un nexo.', 'Avisó que el micro salía.'),
  R('Personas', 'Pronombres y posesivos se ajustan según quién cuenta y a quién señalaban.', 'te presto mi regla → me prestaba su regla'),
  R('Evitar ambigüedad', 'Si «su» puede ser de dos personas, hay que nombrar a la que corresponde.', 'la gata de Pía')]}
L8['2'] = {'temas': [
 T('Verbos que muestran la intención',
   tabla('Intención y verbo', ['Qué hace quien habla', 'Verbo que conviene'], [['da un dato', 'informó, señaló'], ['quiere que otro haga algo', 'pidió, exigió, sugirió'], ['se compromete', 'prometió, aseguró'], ['rechaza algo', 'negó, desmintió']], 'Primero se piensa la intención y después se elige el verbo.'),
   unir('Uní cada frase con el verbo que mejor la presenta.', [('«Les juro que devuelvo la pelota»', 'prometió'), ('«¿Falta mucho para llegar?»', 'preguntó'), ('«Cierren las ventanas ya»', 'ordenó'), ('«Eso que dicen es falso»', 'desmintió')], [('«Yo que vos probaría con menos sal»', 'sugirió'), ('«El museo abre a las nueve»', 'informó'), ('«Por favor, no se vayan»', 'rogó'), ('«Ojo, el piso está mojado»', 'advirtió')]),
   ('Intención comunicativa', 'La intención comunicativa es aquello que una persona busca lograr al hablar, como informar, pedir, prometer, advertir o rechazar.'),
   'El mismo contenido puede decirse con propósitos distintos, y el verbo elegido le permite al lector reconocerlos sin haber estado allí. Por eso, antes de escribir «dijo», vale la pena preguntarse para qué habló esa persona. La respuesta suele señalar un verbo más preciso.',
   ['Preguntarse para qué habló.', 'Un verbo preciso ahorra explicaciones.', '«Dijo» queda para cuando no hay otra intención.']),
 T('Verbos que opinan',
   colores(('Sin opinar', 'El capitán {{comentó|solo presenta las palabras}} que el equipo estaba listo.'), ('Con duda', 'El capitán {{alegó|sugiere que es una excusa}} que no había escuchado el silbato.'), ('Con aprobación', 'El capitán {{aclaró|presenta lo dicho como algo que despeja dudas}} que nadie fue expulsado.')),
   mx('Tocá los verbos que dejan ver la opinión de quien cuenta.', 'La vendedora [[dijo|0]] el precio, el cliente [[se quejó de|1]] la cuenta y el dueño [[pretextó|1]] un error.', 'El alumno [[alardeó de|1]] su nota, su amiga [[preguntó|0]] cuál era y él [[respondió|0]] que un nueve.', 'El vecino [[insinuó|1]] algo, la portera [[explicó|0]] el horario y él [[despotricó contra|1]] los cambios.'),
   ('Verbo valorativo', 'Un verbo valorativo es el que, además de presentar las palabras ajenas, deja ver lo que piensa sobre ellas quien las está contando.'),
   'En una noticia o en un informe, esta elección no es inocente. Escribir que alguien «alardeó» o «pretextó» invita al lector a desconfiar antes de conocer los hechos. Cuando se busca informar con equilibrio, conviene un verbo neutro y dejar que las pruebas hablen.',
   ['alardeó, pretextó, insinuó: opinan.', 'dijo, explicó, comentó: casi no opinan.', 'Al informar, usar los valorativos con pruebas.']),
 T('Cómo sigue la oración',
   m('conectores', items=[{'relacion': 'pedido', 'a': 'El árbitro exigió', 'b': 'se ubicaran detrás de la línea', 'ok': ['que', 'que todos'], 'mal': ['si', 'qué'], 'porque_mal': 'Después de un pedido va «que» y subjuntivo.'}, {'relacion': 'pregunta de sí o no', 'a': 'Mi mamá quiso saber', 'b': 'había comido', 'ok': ['si'], 'mal': ['que sí', 'qué'], 'porque_mal': 'Una pregunta de sí o no entra con «si».'}]),
   bcomp('Llevá cada forma verbal al hueco que le corresponde.', 'La enfermera explicó que la vacuna [[era]] gratuita y pidió que [[hiciéramos]] fila.', 'El guía avisó que la cueva [[estaba]] cerrada y sugirió que [[volviéramos]] otro día.'),
   ('Construcción del verbo', 'Cada verbo de decir admite cierta construcción: indicativo para informar, subjuntivo para pedir y «si» para las preguntas de sí o no.'),
   'La forma que sigue al verbo cambia el significado. «Me dijo que venía» informa; «me dijo que viniera» es un pedido, aunque el verbo principal sea el mismo. Por eso hay que mirar el par completo y no solo la primera palabra.',
   ['Informar: que + indicativo.', 'Pedir: que + subjuntivo.', 'Preguntar sí o no: si.'])],
 'recuerda': [
  R('Intención', 'Es lo que la persona busca al hablar y ayuda a elegir el verbo de decir.', 'prometió, rogó, advirtió'),
  R('Verbo neutro', 'Presenta las palabras ajenas sin juzgarlas y conviene para informar.', 'comentó que estaba listo'),
  R('Verbo valorativo', 'Deja ver la opinión de quien cuenta sobre lo que se dijo.', 'alardeó de su nota'),
  R('Informar o pedir', 'El indicativo informa un dato y el subjuntivo transmite un pedido.', 'dijo que venía / dijo que viniera')]}
L8['3'] = {'temas': [
 T('La cita dentro de mi oración',
   m('citar', items=[{'original': 'Los chicos que caminan a la escuela conocen mejor su barrio y sus peligros.', 'cita': 'conocen mejor su barrio', 'parafrasis': 'Para el autor, ir a pie enseña a reconocer el entorno y sus riesgos', 'f': {'autor': 'Sosa, Darío', 'anio': 2023, 'titulo': 'Caminar la ciudad', 'editorial': 'Aula'}}]),
   armar_('Armá la oración con la cita integrada.', ('La cita completa la idea.', ['Según Sosa,', 'caminar permite', 'conocer', '«mejor su barrio».']), ('La cita va después del verbo.', ['La entrenadora', 'describió el partido', 'como «una fiesta».']), ('La cita explica la causa.', ['El club cerró', 'porque, según su nota,', '«falta un sereno».'])),
   ('Cita integrada', 'Una cita integrada es un fragmento textual breve que forma parte de la oración de quien escribe y respeta su sintaxis.'),
   'No siempre hace falta copiar una frase entera. Elegir las pocas palabras que tienen fuerza propia y meterlas en la oración hace el texto más fluido. La condición es que el resultado se lea bien y que dentro de las comillas no se cambie nada.',
   ['Citar solo lo que vale la pena.', 'La oración completa debe leerse bien.', 'Lo entrecomillado no se toca.']),
 T('Atribuir sin verbo de decir',
   marcar('Texto', ('Según', '{{Según la encargada|introduce la postura de otra persona}}, la sala se usa poco.', 'No necesita verbo de decir.'), ('Para', '{{Para los de sexto|presenta el punto de vista de un grupo}}, el recreo es corto.', 'También marca de quién es la opinión.'), ('De acuerdo con', '{{De acuerdo con el reglamento|remite a un documento}}, no se entra con comida.', 'Sirve para fuentes escritas.')),
   refor('Reescribí la frase atribuyendo la idea a quien corresponde.', ('Atribuí la idea al bibliotecario con «según».', 'El bibliotecario dijo: «Faltan estantes».', [['según'], ['bibliotecario'], ['estantes']], 'Según el bibliotecario, faltan estantes.', 'Empezá con «Según».'), ('Atribuí la opinión a las familias con «para».', 'Las familias dicen: «El horario es cómodo».', [['para'], ['familias'], ['horario']], 'Para las familias, el horario es cómodo.', 'Empezá con «Para».')),
   ('Fórmulas de atribución', 'Expresiones como «según», «para» o «de acuerdo con» indican de quién es una idea sin necesidad de usar un verbo de decir.'),
   'Son útiles cuando se resumen posturas y no interesa la escena en la que se dijeron. Además evitan repetir «dijo que» una y otra vez. Hay que ubicarlas cerca de la idea que atribuyen, para que no se entienda que alcanzan a todo el párrafo.',
   ['Según, para, de acuerdo con.', 'No necesitan comillas.', 'Cerca de la idea que atribuyen.']),
 T('Voces que se enfrentan',
   ora(([['La delegada propone más bancos,', 'primera voz'], ['mientras que', 'conector de contraste'], ['el portero prefiere más sombra.', 'segunda voz']], 'El conector avisa que las posturas son distintas.'), ([['El club pide silencio;', 'primera voz'], ['en cambio,', 'conector de contraste'], ['los vecinos quieren música.', 'segunda voz']], 'Cada voz queda con su dueño.')),
   orden('Ordená las partes de un párrafo que presenta dos posturas.', ['Presentar el tema en discusión', 'Exponer la primera voz con su dueño', 'Introducir la otra voz con un conector de contraste', 'Cerrar con la idea propia'], ['Anunciar de qué se discute', 'Contar qué opina una parte', 'Contar qué opina la otra', 'Dar mi conclusión']),
   ('Contraste de voces', 'Contrastar voces es presentar dos posturas sobre un mismo tema, cada una con su dueño, unidas por un conector que muestre la diferencia.'),
   'Un texto informativo gana claridad cuando no mezcla opiniones. Conectores como «en cambio», «mientras que» o «por su parte» señalan el paso de una voz a otra. La conclusión propia se escribe aparte, para que nadie la confunda con la de las personas consultadas.',
   ['Cada postura con su dueño.', 'en cambio, mientras que, por su parte.', 'La voz propia va aparte.'])],
 'recuerda': [
  R('Cita integrada', 'Fragmento textual breve que se acomoda dentro de la oración de quien escribe.', 'caminar permite conocer «mejor su barrio»'),
  R('Atribución', 'Las fórmulas como «según» muestran de quién es una idea sin verbo de decir.', 'Según la encargada, se usa poco.'),
  R('Contraste de voces', 'Dos posturas sobre un tema se unen con un conector que marca la diferencia.', 'bancos, mientras que sombra'),
  R('Voz propia', 'La conclusión de quien escribe se separa claramente de las voces citadas.', 'Por eso propongo un turno.')]}
L8['4'] = {'temas': [
 T('Los tiempos retroceden',
   forma('un diálogo que se cuenta después', [('Presente', '«Busco mi campera», dijo Luca. → Dijo que buscaba su campera.', 'El presente pasa a imperfecto.'), ('Pasado', '«Rompí un vaso», dijo. → Dijo que había roto un vaso.', 'El pasado simple pasa a pluscuamperfecto.'), ('Futuro', '«Volveré temprano», dijo. → Dijo que volvería temprano.', 'El futuro pasa a condicional.'), ('Sigue siendo cierto', '«El Sol es una estrella», explicó. → Explicó que el Sol es una estrella.', 'Una verdad permanente puede quedar en presente.')]),
   compl('Elegí el tiempo que corresponde al contarlo después.', '«Tengo sueño» → Dijo que [[tenía/tiene/tendrá]] sueño.', '«Perdimos el tren» → Contaron que [[habían perdido/pierden/perderían]] el tren.', '«Te ayudaré» → Prometió que me [[ayudaría/ayuda/ayudó]].', '«Estoy pintando» → Comentó que [[estaba/estará/esté]] pintando.'),
   ('Correlación de tiempos', 'La correlación es el ajuste de los tiempos verbales al momento desde el que se cuenta, cuando el verbo de decir está en pasado.'),
   'Si el verbo principal está en presente, como «dice que», los tiempos se mantienen. El retroceso aparece cuando se narra con «dijo», «contaba» o «había avisado». Así el lector entiende que las palabras pertenecen a un momento anterior al del relato.',
   ['Presente → imperfecto.', 'Pasado simple → pluscuamperfecto.', 'Futuro → condicional.']),
 T('Aquí y ahora se mudan',
   colores(('El mensaje', 'El lunes, Vera escribió: «{{Hoy|ese día}} entreno {{acá|allí}}».'), ('Contado el viernes', 'Vera escribió que {{ese día|reemplaza a «hoy»}} entrenaba {{allí|reemplaza a «acá»}}.'), ('Otro mensaje', 'Gino escribió: «{{Ayer|el día anterior}} vine con {{este|ese}} bolso».')),
   eleg('El diálogo fue hace un mes y en otro lugar. Elegí cómo contarlo.', [('«Mañana rindo».', ['Dijo que al día siguiente rendía', 'Dijo que mañana rindo', 'Dijo que ayer rendía'], '«Mañana» se mide desde aquel día.'), ('«Anoche dormí acá».', ['Contó que la noche anterior había dormido allí', 'Contó que anoche dormí acá', 'Contó que esta noche dormiría allá'], 'Cambian el momento y el lugar.'), ('«Este año viajo».', ['Comentó que ese año viajaba', 'Comentó que este año viajo', 'Comentó que el año anterior viajará'], '«Este» pasa a «ese».')]),
   ('Deícticos', 'Los deícticos son palabras que señalan tiempo, lugar o personas según la situación en que se habla y por eso se actualizan al contar.'),
   'Si el relato ocurre el mismo día y en el mismo sitio, muchas pueden quedar igual. El cambio es necesario cuando pasó tiempo o hubo un traslado. Antes de reemplazar, conviene preguntarse desde dónde y cuándo se está contando ahora.',
   ['hoy → ese día; ayer → el día anterior.', 'acá → allí; este → ese.', 'Depende de cuándo y dónde se cuente.']),
 T('Un diálogo entero',
   revis(('Relato de una charla en el kiosco', 'El kiosquero preguntó que qué quería y yo le dije que dame un alfajor y él dijo que ahora no tengo.', [('Se nombra quién habla', True), ('La pregunta entra sin «que» de más', False, 'va «preguntó qué quería»'), ('El pedido usa subjuntivo', False, 'va «que me diera»'), ('Persona y tiempo adaptados', False, 'va «no tenía en ese momento»')], 'El kiosquero preguntó qué quería, yo le pedí que me diera un alfajor y él respondió que en ese momento no tenía.')),
   refor('Contá en indirecto, con «me».', ('Usá «preguntó» y «si».', 'Ayer una señora me dijo: «¿Sabés dónde queda el correo?».', [['preguntó'], [' si '], ['sabía'], ['correo']], 'Ayer una señora me preguntó si sabía dónde quedaba el correo.', 'Pregunta de sí o no: «si» + imperfecto.'), ('Usá «pidió que».', 'Ayer mi tío me dijo: «Regá las plantas».', [['pidió'], ['que'], ['regara|regase'], ['plantas']], 'Ayer mi tío me pidió que regara las plantas.', 'El pedido pasa a subjuntivo.')),
   ('Transformar un diálogo', 'Transformar un diálogo es contarlo en indirecto, adaptando personas, tiempos, lugares, preguntas y pedidos, y resumiendo lo que no aporta.'),
   'No se trata de pasar cada línea por separado. Saludos y muletillas se resumen con verbos como «saludó» o «dudó», y las intervenciones se enlazan con conectores. El resultado tiene que leerse como un relato continuo y fiel a lo que pasó.',
   ['Resumir saludos y muletillas.', 'Preguntas: si, qué, dónde. Pedidos: que + subjuntivo.', 'Enlazar para que sea un relato.'])],
 'recuerda': [
  R('Correlación', 'Con un verbo de decir en pasado, los tiempos de la cita retroceden un paso.', 'tengo → tenía; iré → iría'),
  R('Deícticos', 'Las palabras de tiempo y lugar se actualizan según cuándo y dónde se cuenta.', 'hoy acá → ese día allí'),
  R('Preguntas', 'Entran con «si» o con la palabra interrogativa y sin signos de pregunta.', 'preguntó si sabía'),
  R('Pedidos', 'Se cuentan con un verbo como «pidió», la palabra «que» y el subjuntivo.', 'pidió que regara')]}

ACT8 = {
'1': [
 CLA('[[esquema]] Ubicá cada oración según cómo incluye las palabras ajenas.', ['Directo', 'Indirecto', 'Mezcla mal hecha'], [('El profesor anunció: «Hay recreo doble».', 0), ('El profesor anunció que había recreo doble.', 1), ('El profesor anunció que «yo doy recreo doble».', 2), ('«No encuentro mi buzo», protestó Lisa.', 0), ('Lisa protestó que no encontraba su buzo.', 1), ('Lisa protestó que «no encuentro mi buzo».', 2)], 'No se combina el nexo «que» con la primera persona entre comillas.'),
 TOK('[[oracion:Quién,Nexo,Qué contó]] Armá en indirecto lo que dijo Camilo: «Yo cocino los domingos».', ['Camilo contó', 'que', 'él cocinaba', 'los domingos.'], ['Camilo contó', 'que', 'él cocinaba', 'los domingos.'], 'Quién habló, el nexo y sus palabras adaptadas.'),
 TAP('[[error]] Tocá el paso en el que se comete el error al pasar «Amo a mi perro», dicho por Irma.', ['1. Elijo el verbo: Irma contó', '2. Agrego el nexo: que', '3. Dejo «amo a mi perro» sin cambiar', '4. Cierro con punto'], 2, 'Faltó adaptar persona, posesivo y tiempo: «que amaba a su perro».'),
 MC('Noelia le dijo a su prima: «Usé tu bicicleta». ¿Qué versión deja claro de quién es la bicicleta?', ['Noelia le dijo a su prima que había usado la bicicleta de ella, la de la prima', 'Noelia le dijo a su prima que había usado su bicicleta nueva', 'Noelia dijo que la prima usó su propia bicicleta'], 'Noelia le dijo a su prima que había usado la bicicleta de ella, la de la prima', '«Su bicicleta» podría ser de cualquiera de las dos.', 'analizar')],
'2': [
 UNI('[[causas]] Uní cada verbo con la impresión que deja sobre quien habló.', [('alardeó', 'se está luciendo'), ('pretextó', 'puso una excusa'), ('insinuó', 'no lo dijo de frente'), ('explicó', 'quiso que se entendiera')], 'El verbo elegido orienta la lectura.', 'analizar'),
 MC('[[comparar]] Una nota debe informar sin opinar que un comerciante negó haber subido los precios. ¿Cuál lo logra?', ['A: | «El comerciante negó | haber subido los precios.»', 'B: | «El comerciante pretextó | que no subió nada.»', 'C: | «El comerciante juró y perjuró | que no subió nada.»'], 'A: | «El comerciante negó | haber subido los precios.»', '«Negó» informa; las otras sugieren que miente o exagera.', 'analizar'),
 FB('[[secuencia]] Completá el recorrido: «Apaguen la música» → la intención es un pedido → La celadora ___ que ___ la música.', [['pidió', 'ordenó', 'exigió'], ['apagáramos', 'apagaran', 'apagásemos']], 'Un pedido lleva un verbo de pedir y subjuntivo.'),
 TF('«Mi hermano me dijo que salía» y «mi hermano me dijo que saliera» significan lo mismo porque usan el verbo «decir».', 'Falso', 'El primero informa que él salía; el segundo me pide que yo salga.', 'error')],
'3': [
 MS('Marcá las oraciones que atribuyen bien la idea a alguien.', ['Según el médico de la salita, conviene tomar agua.', 'Para las chicas del coro, el escenario es chico.', 'Se dice por ahí que van a cerrar todo.', 'Es así y punto, lo sabe cualquiera.'], ['Según el médico de la salita, conviene tomar agua.', 'Para las chicas del coro, el escenario es chico.'], 'Las otras no dicen de quién es la información.', 'analizar'),
 ORD('[[etapas]] Ordená los pasos para sumar a tu informe lo que dijo una vecina.', ['Escuchar la opinión completa', 'Elegir la idea principal', 'Decidir si conviene citar o contar', 'Escribirla nombrando a la vecina', 'Revisar que las comillas cierren'], 'Primero se comprende y después se escribe.'),
 TAP('[[error]] El original decía «La plaza necesita luz». Tocá la línea que traiciona la cita.', ['La vecina Dora opinó sobre la plaza.', 'Sostuvo que «la plaza necesita mucha luz y guardias».', 'La comisión anotó el reclamo.'], 1, 'Entre comillas no se agregan palabras que no se dijeron.'),
 KWIA('Un informe dice: «Los alumnos quieren jugar. Los preceptores no quieren. Es peligroso». Explicá por qué no se sabe quién opina la última oración y cómo lo arreglarías.', 'La última oración no está atribuida: no se sabe si la opinión es de los preceptores, de los alumnos o de quien escribe. Se arregla diciendo de quién es, por ejemplo «según los preceptores, es peligroso», o uniéndola con un verbo de decir.', 'Se valora que diga que falta el dueño de la opinión y proponga una atribución concreta.', 'analizar', 'Escribí dos o tres oraciones.')],
'4': [
 CLA('[[esquema]] Al contar días después, ¿por qué se reemplaza cada expresión? Ubicala.', ['Tiempo', 'Lugar', 'Persona'], [('«hoy» → ese día', 0), ('«acá» → allí', 1), ('«yo» → él', 2), ('«mañana» → al día siguiente', 0), ('«este rincón» → aquel rincón', 1), ('«mi» → su', 2)], 'Los deícticos señalan tiempo, lugar o persona.', 'analizar'),
 MC('[[comparar]] Hace una semana, Santi dijo: «Mañana traeré la pelota». ¿Cuál lo cuenta bien?', ['Uno: | «Santi dijo que al día siguiente | traería la pelota.»', 'Dos: | «Santi dijo que mañana | traeré la pelota.»', 'Tres: | «Santi dijo que al día anterior | había traído la pelota.»'], 'Uno: | «Santi dijo que al día siguiente | traería la pelota.»', 'El futuro pasa a condicional y «mañana» a «al día siguiente».'),
 FB('Completá el relato de «¿Comiste? Vení a la mesa», dicho por el abuelo a Nina: «El abuelo le preguntó ___ había comido y le pidió que ___ a la mesa».', ['si', ['fuera', 'fuese', 'viniera', 'viniese']], 'Pregunta de sí o no con «si»; pedido con subjuntivo.'),
 SA('Pasá a indirecto y escribí la oración completa: Una turista preguntó: «¿Dónde está la terminal?».', ['Una turista preguntó dónde estaba la terminal.', 'Una turista preguntó dónde estaba la terminal', 'La turista preguntó dónde estaba la terminal.', 'La turista preguntó dónde estaba la terminal'], 'Se conserva «dónde», el verbo retrocede y se sacan los signos.')],
'5': [
 escape(MC('Relámpago. ¿Qué nexo introduce una pregunta de sí o no en el discurso indirecto?', ['si', 'que sí', 'porque'], 'si', 'Se dice «preguntó si».')),
 MEM('Relámpago. Uní cada palabra del diálogo con su versión contada después.', [('hoy', 'ese día'), ('ayer', 'el día anterior'), ('acá', 'allí'), ('iré', 'iría')], 'Tiempos y lugares se actualizan.'),
 sopa(['CITA', 'VERBO', 'NEXO', 'VOZ', 'DIALOGO', 'RELATO'], 'Encontrá seis palabras clave del discurso referido.', 'Son las ideas de la misión.'),
 TF('Relámpago. En el discurso indirecto se conservan los signos de pregunta de quien habló.', 'Falso', 'La pregunta indirecta se escribe sin signos.', 'error')]}

EX8 = [
 [1, CLA('Ubicá cada oración en discurso directo o indirecto.', ['Directo', 'Indirecto'], [('El locutor anunció: «Se suspende el partido».', 0), ('El locutor anunció que se suspendía el partido.', 1), ('—Tengo hambre —murmuró Ian.', 0), ('Ian murmuró que tenía hambre.', 1)], 'El indirecto usa nexo y adapta.')],
 [1, FB('Completá: Zoe me dijo «Te espero en mi casa». → Zoe me dijo que ___ esperaba en ___ casa.', ['me', 'su'], '«Te» pasa a «me» y «mi» a «su».')],
 [1, MC('Un abogado le dice a su cliente: «Revisé mi agenda». ¿Qué versión es fiel?', ['El abogado le dijo al cliente que había revisado su propia agenda', 'El abogado le dijo al cliente que revisé mi agenda', 'El cliente dijo que había revisado la agenda del abogado'], 'El abogado le dijo al cliente que había revisado su propia agenda', '«Propia» evita la duda sobre de quién es.')],
 [2, MC('Un chico dice: «Por favor, no tiren mi dibujo». ¿Qué verbo muestra mejor su intención?', ['rogó', 'informó', 'alardeó'], 'rogó', 'Es un pedido insistente.')],
 [2, MS('Marcá los verbos que dejan ver la opinión de quien cuenta.', ['pretextó', 'alardeó', 'comentó', 'preguntó'], ['pretextó', 'alardeó'], 'Los dos sugieren un juicio sobre lo dicho.', 'analizar')],
 [2, TAP('Tocá la oración que está mal construida.', ['El vecino explicó que el gas estaba cortado.', 'La jueza ordenó que se sientan.', 'El nene preguntó si había torta.'], 1, 'Con «ordenó» en pasado va «que se sentaran».')],
 [3, ORD('Ordená un párrafo con dos posturas sobre un kiosco.', ['En la escuela se discute qué vender en el kiosco.', 'Según la nutricionista, conviene ofrecer fruta.', 'En cambio, el kiosquero sostiene que la fruta se echa a perder.', 'Por eso, quizá convenga probar una vez por semana.'], 'Tema, primera voz, contraste y voz propia.')],
 [3, TF('En «Según Martín, la feria fue un éxito», la opinión es de quien escribe el texto.', 'Falso', '«Según Martín» la atribuye a él.', 'error')],
 [3, SA('Reescribí con «según»: La encargada dijo: «Hay goteras».', ['Según la encargada, hay goteras.', 'Según la encargada, hay goteras', 'Según la encargada había goteras.', 'Según la encargada, había goteras.'], 'La fórmula atribuye sin verbo de decir.')],
 [4, FB('Completá al contar un mes después «Ayer gané»: Pilar dijo que ___ ___ había ganado.', [['el'], ['día anterior']], '«Ayer» pasa a «el día anterior».')],
 [4, MC('Hace días, el profesor avisó: «Acá tomaremos la prueba». ¿Cómo se cuenta desde otro lugar?', ['Avisó que allí tomarían la prueba', 'Avisó que acá tomaremos la prueba', 'Avisó que allí habían tomado la prueba ayer'], 'Avisó que allí tomarían la prueba', '«Acá» pasa a «allí» y el futuro a condicional.')],
 [4, KW('Un compañero escribió: «Me preguntó que si yo quiero ir mañana». Fue la semana pasada. Explicá dos errores.', [['que si', '«que»', 'de más', 'sobra'], ['quería', 'queria', 'siguiente', 'tiempo', 'mañana']], 'Sobra «que» antes de «si», y deben cambiar «quiero» por «quería» y «mañana» por «al día siguiente».', 2, 'error')]]

CAR8 = {
 '1': CARPETA(['¿Qué diferencia hay entre discurso directo e indirecto? Explicala con un ejemplo tuyo.', '¿Por qué «su» puede generar confusión al contar lo que dijo alguien? Explicalo con un caso.', '«Nahuel le dijo a su hermana: “Yo guardé tus auriculares en mi mochila”.»\n\nContalo en discurso indirecto de modo que no queden dudas sobre de quién es cada cosa.', 'Escribí una anécdota de cinco o seis oraciones en la que aparezcan dos cosas que alguien dijo: una en directo y otra en indirecto.'],
   ['aplicar', 'analizar', 'aplicar', 'analizar'], ['El directo copia las palabras exactas; el indirecto las cuenta con un nexo. Ej.: «Vuelvo», dijo Ema / Ema dijo que volvía.', 'Porque puede referirse a él, a ella o a otra persona. Ej.: «Juan le dijo a Pedro que su perro ladraba».', 'Nahuel le dijo a su hermana que él había guardado los auriculares de ella en su propia mochila.', 'Ejemplo posible: «Ayer perdí el colectivo. El chofer me gritó: “¡Corré!”. Después mi mamá me dijo que ya estaba acostumbrada a mis demoras.» Revisá: ¿hay una cita y un indirecto? ¿Cambiaste personas y tiempos? ¿Se sabe quién habla?'], ['pregunta', 'pregunta', 'transformar', 'escritura']),
 '2': CARPETA(['¿Por qué no conviene usar siempre «dijo»? Dá dos verbos que lo reemplacen y explicá cuándo van.', '¿Qué cambia entre «me dijo que estudiaba» y «me dijo que estudiara»?', 'Noticia A: «El dirigente explicó que hubo un error en las cuentas.»\nNoticia B: «El dirigente pretextó un error en las cuentas.»\n\nCompará las dos versiones: qué piensa el lector del dirigente en cada una y cuál usarías para informar.', 'Escribí una crónica de seis oraciones sobre una reunión de curso usando cuatro verbos de decir distintos.'],
   ['analizar', 'analizar', 'analizar', 'analizar'], ['Porque no muestra la intención. Ej.: «prometió» si se compromete y «advirtió» si avisa de un peligro.', 'La primera informa que esa persona estudiaba; la segunda me pide que yo estudie.', 'En A se presenta una explicación; en B parece una excusa y el lector desconfía. Para informar conviene A, salvo que haya pruebas.', 'Ejemplo posible: «La delegada anunció que habría feria. Mateo preguntó la fecha y Luz propuso el patio.» Revisá: ¿usaste cuatro verbos distintos? ¿Cada uno coincide con la intención? ¿Alguno opina sin pruebas?'], ['pregunta', 'pregunta', 'comparar', 'escritura']),
 '3': CARPETA(['Un periodista tiene una frase muy expresiva de una vecina y una explicación larga de un técnico. ¿Cuál conviene citar textualmente y cuál contar con sus palabras? ¿Por qué?', '¿Para qué sirven fórmulas como «según» o «de acuerdo con»?', '«Entrevista. Vecina: “La esquina es un desastre, de noche no se ve nada”. Comerciante: “Desde que pusieron el semáforo está mucho mejor”.»\n\nEn tu opinión, ¿cuál de las dos frases conviene citar textualmente en una nota y cuál contar? Justificá y escribí las dos.', 'Escribí un párrafo de seis o siete oraciones que presente las dos posturas de la entrevista y termine con tu propia conclusión.'],
   ['analizar', 'aplicar', 'analizar', 'analizar'], ['Se cita cuando las palabras tienen fuerza propia; se cuenta cuando importa la idea.', 'Para indicar de quién es una idea sin usar un verbo de decir.', 'Ejemplo posible: conviene citar «un desastre» por su fuerza y contar la del comerciante: según él, la esquina mejoró desde el semáforo.', 'Ejemplo posible: «Según una vecina, la esquina es “un desastre”. El comerciante, en cambio, sostiene que mejoró. Creo que falta luz.» Revisá: ¿cada voz tiene dueño? ¿Usaste un conector de contraste? ¿Se distingue tu opinión?'], ['pregunta', 'pregunta', 'opinar', 'escritura']),
 '4': CARPETA(['¿Qué tiempos cambian al contar con «dijo» un presente, un pasado y un futuro?', '¿Por qué «mañana» no siempre puede quedar igual al contar un diálogo?', '«La semana pasada Fabi me contó que mañana voy a la cancha y me preguntó que si quiero ir con él, y yo le dije que dale.»\n\nRevisá el relato, corregilo y explicá cada error.', 'Inventá un diálogo de seis líneas en una verdulería y después contalo en un párrafo en indirecto, como si hubiera pasado hace una semana.'],
   ['recordar', 'analizar', 'error', 'analizar'], ['Presente a imperfecto, pasado simple a pluscuamperfecto y futuro a condicional.', 'Porque se mide desde el día en que se habló; si pasó tiempo, va «al día siguiente».', '«La semana pasada Fabi me contó que al día siguiente iba a la cancha y me preguntó si quería ir con él, y yo acepté.» Errores: el tiempo y «mañana», el «que» antes de «si» y la muletilla «dale».', 'Ejemplo posible: «El verdulero preguntó qué llevaba. Le pedí que me diera un kilo de peras.» Revisá: ¿adaptaste personas, tiempos y lugares? ¿Las preguntas quedaron sin signos? ¿Resumiste los saludos?'], ['pregunta', 'pregunta', 'revisar', 'escritura'])}

guardar('contenido/lengua-2/mision-7/mision-7.json', L7, ajustes=ajustes(ACT7, EX7, CAR7, 'Nivel jefe: ortografía y puntuación'))
guardar('contenido/lengua-2/mision-8/mision-8.json', L8, ajustes=ajustes(ACT8, EX8, CAR8, 'Nivel jefe: el discurso referido'))
