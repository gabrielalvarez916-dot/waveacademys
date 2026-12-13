# -*- coding: utf-8 -*-
# Ciencias Naturales Integradas II (Avanzado, Año 2) · Misiones 7 y 8: lección interactiva (reemplaza al PDF), 4 actividades por nivel, 4 generales, examen y carpeta nueva.
# Escrito en sesión. La carpeta se reescribe (consignas para hacer en papel, sin referirse al PDF).
import sys, random
sys.path.insert(0, 'tools/interactiva'); from armar import *

AZ = random.Random(4278)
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

# ===== MISIÓN 7 · GENÉTICA BÁSICA
L7 = {}
L7['1'] = {'temas': [
 T('Dónde se guarda el ADN',
   m('partes', figura='celula_animal'),
   m('partes_x', figura='celula_animal', consigna='Señalá cada parte de la célula.'),
   ('Núcleo celular', 'Es el compartimento de la célula animal que guarda la mayor parte del material hereditario.'),
   'Dentro del núcleo el ADN está empaquetado en cromosomas. Una pequeña porción aparte se encuentra en las mitocondrias. En las bacterias no existe núcleo, y por eso su ADN flota en el citoplasma junto con los ribosomas.',
   ['El núcleo guarda el ADN.', 'Se organiza en cromosomas.', 'Las mitocondrias tienen un poco.']),
 T('De una cadena a otra',
   m('adn'),
   m('adn_x', que='complementaria'),
   ('Complementariedad', 'Es la regla por la cual la adenina se une con la timina y la citosina con la guanina.'),
   'Gracias a esta regla una cadena sirve de molde para fabricar la otra. Antes de que una célula se divida, el ADN se copia así. Cuando ocurre un error al copiar aparece una mutación, que puede no tener ningún efecto visible.',
   ['A se une con T.', 'C se une con G.', 'Una cadena es molde.']),
 T('Del gen a la proteína',
   tabla('Tres moléculas y lo que hacen', ['Molécula', 'Dónde actúa', 'Tarea'], [['ADN', 'núcleo', 'guarda la información'], ['ARN mensajero', 'del núcleo al ribosoma', 'lleva una copia'], ['Proteína', 'en toda la célula', 'cumple funciones']], 'La información pasa de guardada a puesta en acción.'),
   orden('Ordená el camino de la información.', ['Gen en el ADN', 'Se copia a ARN mensajero', 'Sale del núcleo', 'Llega al ribosoma', 'Se arma la proteína'], ['Célula por dividirse', 'Se abre la doble hélice', 'Se aparean bases nuevas', 'Quedan dos moléculas', 'Se reparten en las hijas']),
   ('Expresión de un gen', 'Es el proceso por el que la información de un gen se usa para fabricar una proteína o un ARN.'),
   'Cada tipo de célula expresa un grupo distinto de genes, aunque todas tengan el mismo ADN. Así una neurona y una célula muscular terminan siendo muy diferentes. El ambiente también puede influir en cuáles se encienden y cuáles se apagan.',
   ['Primero se copia.', 'Después se traduce.', 'No todos los genes se usan.'])],
 'recuerda': [
  R('ADN', 'Es la molécula en forma de doble hélice que guarda la información hereditaria.', 'en el núcleo'),
  R('Gen', 'Es un fragmento de ADN con la instrucción para fabricar una proteína o un ARN.', 'como una receta'),
  R('Cromosoma', 'Es una molécula de ADN enrollada y empaquetada junto con proteínas.', '46 en humanos'),
  R('Mutación', 'Es un cambio en la secuencia de bases que puede pasar desapercibido o tener efectos.', 'error de copia')]}
L7['2'] = {'temas': [
 T('Fases de la división',
   m('mitosis'),
   m('mitosis_x'),
   ('Ciclo celular', 'Es la serie de etapas en las que una célula crece, copia su ADN y finalmente se divide.'),
   'La mayor parte del tiempo la célula no se está dividiendo, sino creciendo y trabajando. La división tiene controles que la detienen si el ADN está dañado. Cuando esos controles fallan, pueden formarse tumores, que requieren atención médica.',
   ['Crece.', 'Copia el ADN.', 'Se divide con controles.']),
 T('Para qué sirve cada división',
   colores(('Raspón', 'Para cerrar un raspón, las células de la piel hacen {{mitosis|divisiones}} y dan {{dos células iguales|resultados}}.'), ('Gametos', 'Para formar óvulos ocurre {{meiosis|divisiones}} y quedan {{células con la mitad de cromosomas|resultados}}.'), ('Planta', 'Un gajo que echa raíces crece por {{mitosis|divisiones}} y produce {{una planta genéticamente igual|resultados}}.')),
   clas('¿Qué división interviene en cada caso?', ['Mitosis', 'Meiosis'], [['Crecer un hueso', 0], ['Renovar el intestino', 0], ['Regenerar la cola de una lagartija', 0], ['Formar polen', 1], ['Formar espermatozoides', 1], ['Formar óvulos', 1]]),
   ('Célula haploide', 'Es la que tiene un solo juego de cromosomas, como ocurre en los óvulos y en los espermatozoides.'),
   'Las células del cuerpo tienen dos juegos, uno de cada progenitor, y se llaman diploides. Al unirse dos gametos se recupera ese número. Si la meiosis no redujera a la mitad, la cantidad de cromosomas se duplicaría en cada generación.',
   ['Cuerpo: dos juegos.', 'Gametos: uno.', 'La fecundación los suma.']),
 T('El ADN a lo largo del ciclo',
   m('grafico', items=[gr('Cantidad de ADN en una célula que hace mitosis', 'momento', 'ADN (unidades)', [{'n': 'ADN', 'pts': [[0, 2], [1, 2], [2, 4], [3, 4], [4, 2], [5, 2]]}], [], 'Se duplica al copiar y vuelve a la mitad al dividirse.')]),
   m('grafico_x', consigna='Leé las células en el gráfico.', items=[gr('Células a partir de una que se divide', 'rondas', 'células', [{'n': 'células', 'pts': [[0, 1], [1, 2], [2, 4], [3, 8], [4, 16]]}], [], 'En cada ronda se duplica la cantidad.'), gr('Cromosomas por célula en la meiosis humana', 'etapa', 'cromosomas', [{'n': 'cromosomas', 'pts': [[0, 46], [1, 23], [2, 23]]}], [], 'Se reducen en la primera división.')]),
   ('Duplicación del ADN', 'Es la copia completa del material genético que una célula realiza antes de empezar a dividirse.'),
   'Sin esa copia las células hijas quedarían con la mitad de las instrucciones. En la mitosis hay una copia y una división. En la meiosis hay una sola copia seguida de dos divisiones, y por eso el resultado final queda reducido.',
   ['Primero se copia.', 'Mitosis: una división.', 'Meiosis: dos.'])],
 'recuerda': [
  R('Mitosis', 'Es la división que produce dos células con los mismos cromosomas que la original.', 'crecer y reparar'),
  R('Meiosis', 'Es la división que produce cuatro células con la mitad de los cromosomas.', 'óvulos y espermatozoides'),
  R('Diploide', 'Es la célula que tiene dos juegos de cromosomas, uno de cada progenitor.', '46 en humanos'),
  R('Entrecruzamiento', 'Es el intercambio de fragmentos entre cromosomas de un par durante la meiosis.', 'genera variedad')]}
L7['3'] = {'temas': [
 T('El cuadro de Punnett',
   m('punnett', rasgo='arveja'),
   m('punnett_x', rasgos=['arveja']),
   ('Cuadro de Punnett', 'Es una tabla que combina los gametos posibles de dos progenitores para estimar sus descendientes.'),
   'En los costados se anotan los alelos que puede aportar cada uno, y en los casilleros, las combinaciones. Lo que muestra cada casillero se lee siempre como una probabilidad. Con pocos descendientes los números reales pueden alejarse bastante de lo que indica el cuadro.',
   ['Gametos afuera.', 'Combinaciones adentro.', 'Son probabilidades.']),
 T('Genotipo y fenotipo',
   transf('Semillas', ('Cruce', 'Dos plantas de semillas amarillas, ambas Aa.', '¿Qué puede salir?', [('Pueden salir plantas {{AA}}', 'Amarillas, con dos alelos dominantes.'), ('Pueden salir plantas {{Aa}}', 'Amarillas, portadoras del alelo verde.'), ('Pueden salir plantas {{aa}}', 'Verdes: el recesivo aparece.')], 'Dos que se ven iguales pueden esconder un alelo distinto.')),
   bcomp('Completá sobre los cruces.', 'El [[genotipo]] son los alelos y el [[fenotipo]] es lo que se observa.', 'Quien tiene dos alelos distintos es [[heterocigota]] para ese [[gen]].'),
   ('Fenotipo', 'Es el conjunto de características observables, que depende de los alelos y también del ambiente.'),
   'Dos individuos con el mismo genotipo pueden verse algo distintos si crecen en condiciones diferentes. Una planta con poca luz queda baja aunque tenga alelos para ser alta. Los genes marcan posibilidades, y el ambiente influye en el resultado.',
   ['Genotipo: alelos.', 'Fenotipo: lo visible.', 'El ambiente influye.']),
 T('Cuando no hay dominancia',
   m('punnett', rasgo='flor'),
   m('punnett_x', rasgos=['flor']),
   ('Dominancia incompleta', 'Ocurre cuando el individuo heterocigota muestra un rasgo intermedio entre los de los dos homocigotas.'),
   'No todos los genes siguen el modelo de Mendel. En la flor boca de dragón, al cruzar una roja con una blanca salen flores rosadas. Los alelos no se mezclan para siempre, porque al cruzar dos rosadas reaparecen el rojo y el blanco.',
   ['Aparece un intermedio.', 'Los alelos se conservan.', 'Reaparecen los colores.'])],
 'recuerda': [
  R('Alelo dominante', 'Es el que se expresa aunque esté presente una sola copia en el individuo.', 'se escribe en mayúscula'),
  R('Alelo recesivo', 'Es el que solo se expresa cuando el individuo tiene las dos copias.', 'se escribe en minúscula'),
  R('Homocigota', 'Es el individuo que tiene dos alelos iguales para un mismo gen.', 'AA o aa'),
  R('Segregación', 'Es la separación de los dos alelos de un gen al formarse los gametos.', 'primera idea de Mendel')]}
L7['4'] = {'temas': [
 T('Leer una historia familiar',
   marcar('Texto', ('Familia Sol', '{{Los abuelos no tienen el rasgo|Generación uno.}}. {{Su hija tampoco, pero tuvo un hijo que sí|Salto de generación.}}. {{Entonces la madre es portadora de un alelo recesivo|Conclusión.}}.', 'Datos, salto y conclusión.'),
          ('Familia Luna', '{{Un padre tiene el rasgo|Dato.}} y {{dos de sus tres hijos también, en cada generación|Patrón.}}. {{Es compatible con un alelo dominante|Conclusión prudente.}}.', 'Si aparece en todas las generaciones, puede ser dominante.')),
   eleg('Elegí la conclusión que se puede sostener.', [('Una pareja sin el rasgo tiene una hija que sí lo tiene.', ['El rasgo es recesivo y ambos son portadores', 'El rasgo es dominante', 'La hija no es pariente'], 'Cada uno aportó un alelo oculto.'), ('Un rasgo aparece en abuelo, madre y nieto.', ['Podría ser dominante, falta revisar más casos', 'Es seguro que es recesivo', 'No es hereditario'], 'No se concluye con certeza.'), ('Un rasgo cambia según cuánto sol recibe la persona.', ['El ambiente influye en él', 'Depende de un solo alelo', 'Se hereda igual siempre'], 'Como el tostado de la piel.')]),
   ('Patrón de herencia', 'Es la forma en que un rasgo se distribuye entre los parientes a lo largo de las generaciones.'),
   'Un rasgo recesivo puede saltar generaciones porque los portadores no lo muestran. Uno dominante suele aparecer en todas. Para sostener una conclusión conviene revisar a todos los integrantes y reconocer cuándo los datos todavía no alcanzan.',
   ['Recesivo: puede saltar.', 'Dominante: suele verse.', 'Revisar a todos.']),
 T('Muchos genes y ambiente',
   colores(('Estatura', 'La estatura depende de {{muchos genes|causas}} y de {{la alimentación|causas}}, por eso muestra {{una gran variedad|resultados}}.'), ('Piel', 'El color de piel depende de {{varios genes|causas}} y del {{sol|causas}}, con {{muchos tonos intermedios|resultados}}.'), ('Grupo', 'El grupo sanguíneo depende de {{un solo gen|causas}} y da {{cuatro grupos posibles|resultados}}.')),
   unir('Uní cada rasgo con de qué depende.', [('Grupo sanguíneo', 'un gen'), ('Estatura', 'muchos genes y ambiente'), ('Idioma que se habla', 'aprendizaje'), ('Cicatriz', 'una herida')], [('Portador', 'lleva sin mostrar'), ('Afectado', 'muestra el rasgo'), ('Cuadrado', 'varón'), ('Círculo', 'mujer')]),
   ('Herencia poligénica', 'Es la de los rasgos que dependen de varios genes a la vez y muestran una variación continua.'),
   'En estos casos no hay dos o tres opciones sino una gradación. Por eso no sirve un cuadro de Punnett sencillo para predecirlos. Además, no todo lo que se repite en una familia se hereda, porque también se comparten costumbres.',
   ['Varios genes.', 'Variación continua.', 'La familia comparte más que genes.']),
 T('Revisar lo que se afirma',
   revis(('Publicidad de un test', 'Con una gota de saliva te decimos qué profesión vas a tener. Todo está escrito en tus genes.', [('¿Una profesión depende solo de genes?', False, 'Influyen la historia, las oportunidades y los gustos.'), ('¿Muestra estudios que lo respalden?', False, 'No cita ninguno.'), ('¿Cuida tus datos genéticos?', False, 'No dice qué hará con ellos.')], 'Un análisis genético puede informar sobre algunos rasgos, pero no decide tu futuro, y conviene saber quién guarda los datos.')),
   escr('Escribí una respuesta con argumentos.', ('Un compañero dice que como sus padres no son buenos en deportes, él no puede serlo. ¿Qué le respondés?', [{'txt': 'Mencionás ambiente o práctica', 're': 'pr[áa]ctic|entren|ambiente|aprend'}, {'txt': 'No negás que los genes influyan', 're': 'gen|hered|influ'}], 'Los genes influyen en algunas cosas, pero la práctica, el ambiente y las ganas también cuentan, así que podés mejorar mucho.')),
   ('Determinismo genético', 'Es la idea equivocada de que los genes deciden por completo lo que una persona será.'),
   'La investigación muestra que casi siempre los genes actúan junto con el ambiente. Creer lo contrario puede desanimar o justificar discriminaciones. Los datos genéticos son información sensible, y cada persona tiene derecho a decidir quién puede conocerlos.',
   ['Genes y ambiente.', 'Sin destinos fijos.', 'Datos protegidos.'])],
 'recuerda': [
  R('Genealogía', 'Es el diagrama que muestra los parientes y quiénes presentan un rasgo.', 'árbol familiar'),
  R('Portador', 'Es quien lleva un alelo recesivo sin mostrar el rasgo en su cuerpo.', 'genotipo heterocigota Aa'),
  R('Poligénico', 'Es el rasgo que depende de varios genes que actúan al mismo tiempo.', 'la estatura'),
  R('Ambiente', 'Es todo lo externo que influye en cómo se expresa lo que se hereda.', 'sol y alimentación')]}

ACT7 = {
'1': [
 UNI('[[rotular:celula_animal]] Rotulá las partes numeradas de la célula.', [('1', 'Membrana plasmática'), ('2', 'Citoplasma'), ('3', 'Núcleo'), ('4', 'Mitocondria')], 'El ADN está sobre todo en el núcleo.'),
 ORD('[[etapas]] Ordená desde el gen hasta la proteína.', ['Gen', 'ARN mensajero', 'Ribosoma', 'Proteína'], 'Se copia y se traduce.'),
 FB('La cadena complementaria de A T G es ___ ___ ___.', ['T', 'A', 'C'], 'A con T y G con C.'),
 TAP('[[error]] Tocá la afirmación equivocada.', ['Todas las células del cuerpo tienen casi el mismo ADN.', 'La neurona usa exactamente los mismos genes que el músculo.', 'Un gen es un fragmento de ADN.'], 1, 'Cada tipo expresa genes distintos.')],
'2': [
 ORD('[[etapas]] Ordená las fases de la mitosis.', ['Profase', 'Metafase', 'Anafase', 'Telofase'], 'De condensar a separar.'),
 CLA('[[esquema]] Ubicá cada característica.', ['Mitosis', 'Meiosis'], [('dos células hijas', 0), ('mismo número de cromosomas', 0), ('cuatro células', 1), ('mitad de cromosomas', 1)], 'Copiar o reducir.'),
 Q('numeric', 'Una célula de un perro tiene 78 cromosomas. ¿Cuántos tendrá cada uno de sus gametos?', {}, {'acepta': ['39']}, 'La mitad: 39.', 'aplicar'),
 MC('[[comparar]] ¿Cuál describe a las células que salen de una mitosis?', ['A: | «Dos iguales | entre sí.»', 'B: | «Cuatro distintas | entre sí.»', 'C: | «Una sola más | grande.»'], 'A: | «Dos iguales | entre sí.»', 'Conservan la información.', 'analizar')],
'3': [
 Q('numeric', 'Se cruzan dos plantas Aa. ¿Qué porcentaje de descendientes se espera que sea aa?', {}, {'acepta': ['25', '25%']}, 'Uno de cada cuatro casilleros.', 'aplicar'),
 UNI('[[causas]] Uní cada genotipo de flor boca de dragón con su color.', [('RR', 'roja'), ('RB', 'rosada'), ('BB', 'blanca')], 'Dominancia incompleta.'),
 MC('Una arveja de semilla amarilla se cruza con una verde y salen algunas verdes. ¿Cómo era la amarilla?', ['Heterocigota', 'Homocigota dominante', 'Sin ningún alelo'], 'Heterocigota', 'Tenía un alelo recesivo oculto.', 'analizar'),
 CLA('[[experimento]] Se quiere ver si la luz cambia la altura de plantas con el mismo genotipo. Ubicá cada elemento.', ['Cambia', 'Se mide', 'Queda igual'], [('Horas de luz', 0), ('Altura de la planta', 1), ('Genotipo', 2), ('Cantidad de agua', 2)], 'Solo cambia la luz.')],
'4': [
 CLA('[[esquema]] Ubicá cada rasgo.', ['Depende de un gen', 'Varios genes y ambiente'], [('grupo sanguíneo', 0), ('color de semilla de arveja', 0), ('estatura', 1), ('peso corporal', 1)], 'No todos siguen un cuadro simple.'),
 TAP('[[error]] Tocá la afirmación equivocada sobre genealogías.', ['El cuadrado representa un varón.', 'Un portador siempre muestra el rasgo.', 'El relleno indica que tiene el rasgo.'], 1, 'No lo muestra.'),
 MC('Dos personas sin un rasgo recesivo son portadoras. ¿Qué probabilidad tiene cada hijo de mostrarlo?', ['25 %', '75 %', '100 %'], '25 %', 'Necesita los dos alelos recesivos.', 'aplicar'),
 KWIA('Un test promete predecir tu carácter leyendo tus genes. Explicá por qué hay que desconfiar.', 'El carácter depende de muchos genes y del ambiente, así que ningún análisis puede predecirlo por completo, y además son datos privados.', 'Se valora que nombre ambiente o muchos genes.', 'error')],
'5': [
 escape(MC('Relámpago. ¿Con qué base se une la adenina en el ADN?', ['Timina', 'Guanina', 'Citosina'], 'Timina', 'A con T.')),
 MEM('Relámpago. Uní cada palabra de genética con su pista.', [('gen', 'instrucción'), ('alelo', 'versión'), ('gameto', 'mitad'), ('portador', 'oculto')], 'Vocabulario clave.'),
 sopa(['GENOTIPO', 'ALELO', 'MITOSIS', 'MEIOSIS', 'MENDEL', 'NUCLEO'], 'Encontrá seis palabras de la misión.', 'Genética.'),
 TF('Relámpago. Un alelo dominante es siempre el más frecuente.', 'Falso', 'Dominar no es abundar.', 'error')]}

EX7 = [
 [1, MC('En un análisis se lee la cadena C G A. ¿Cuál es su complementaria?', ['G C T', 'C G A', 'A T G'], 'G C T', 'C con G, A con T.', 'aplicar')],
 [1, UNI('Uní cada término con su significado.', [('ADN', 'guarda la información'), ('gen', 'una instrucción'), ('cromosoma', 'ADN empaquetado')], 'De lo grande a lo chico.')],
 [1, TF('Las proteínas se arman en los ribosomas.', 'Verdadero', 'Con el ARN mensajero.')],
 [2, MC('A Pipe se le cura una raspadura. ¿Qué división repone la piel?', ['Mitosis', 'Meiosis', 'Ninguna división'], 'Mitosis', 'Da células iguales.', 'analizar')],
 [2, FB('Un óvulo humano tiene ___ cromosomas.', ['23'], 'La mitad de 46.')],
 [2, TF('Antes de dividirse, la célula copia su ADN.', 'Verdadero', 'Para no perder información.')],
 [3, MC('Se cruzan una planta AA y una aa. ¿Cómo serán todos los descendientes?', ['Heterocigotas', 'Homocigotas dominantes', 'Homocigotas recesivos'], 'Heterocigotas', 'Uno de cada progenitor.', 'aplicar')],
 [3, CLA('Clasificá cada genotipo.', ['Homocigota', 'Heterocigota'], [('AA', 0), ('aa', 0), ('Aa', 1), ('Bb', 1)], 'Iguales o distintos.')],
 [3, FB('Lo que se observa de un individuo se llama ___.', ['fenotipo'], 'No el genotipo.')],
 [4, MC('En una familia un rasgo saltea una generación. ¿Qué es más probable?', ['Que sea recesivo', 'Que sea dominante', 'Que no exista'], 'Que sea recesivo', 'Los portadores no lo muestran.', 'analizar')],
 [4, TF('Los genes deciden por completo la vida de una persona.', 'Falso', 'Influye el ambiente.')],
 [4, ORD('Ordená cómo se lee una genealogía.', ['Buscar quiénes tienen el rasgo', 'Comparar padres e hijos', 'Proponer el tipo de herencia', 'Verificar con toda la familia'], 'Con método.')]]

CAR7 = {
'1': car(['¿Qué relación hay entre ADN, gen y cromosoma?', 'Dibujá una doble hélice corta, escribí seis parejas de bases y señalá cuál de las dos cadenas usaste como molde.', 'Una célula de la piel y una del corazón tienen el mismo ADN pero trabajan distinto. Explicá qué permite que eso ocurra.', 'Al copiar una cadena T A C G, una célula pone una base equivocada. Explicá qué muestra la regla de las parejas y qué puede pasar después.'],
   ['El cromosoma es ADN empaquetado y un gen es un fragmento de ese ADN con una instrucción.', 'Dos cadenas enrolladas con parejas A con T y C con G.', 'Cada célula usa genes distintos: unas fabrican unas proteínas y otras otras, aunque el ADN sea el mismo.', 'La cadena correcta sería A T G C; una base cambiada es una mutación, que puede no notarse o alterar una proteína.']),
'2': car(['¿En qué se diferencian la mitosis y la meiosis?', 'Armá un esquema que muestre cuántas células salen de cada división y cuántos cromosomas tiene cada una en las personas.', 'Una mosca tiene 8 cromosomas en sus células y sus gametos tienen 4. Explicá qué pasaría si los gametos tuvieran 8.', 'Dos hermanos de los mismos padres no son iguales entre sí. Explicá qué relación tiene eso con la meiosis y la fecundación.'],
   ['La mitosis da dos células iguales; la meiosis, cuatro con la mitad de cromosomas y distintas.', 'Mitosis: una célula a dos; meiosis: una célula a cuatro en dos divisiones.', 'La cría tendría 16 y el número se duplicaría en cada generación; por eso la meiosis reduce a la mitad.', 'La meiosis mezcla y reparte distinto en cada gameto, y la unión de dos gametos al azar da combinaciones nuevas.']),
'3': car(['¿Qué significa que un alelo sea recesivo?', 'Hacé el cuadro de Punnett del cruce entre una planta Aa y una aa e indicá qué porcentaje de cada genotipo aparece.', 'Dos plantas de semillas amarillas tienen una descendiente verde. Explicá qué genotipo tenían los padres y por qué.', 'En un cruce de dos heterocigotas salen 4 descendientes y los 4 tienen el rasgo dominante. Explicá si eso contradice la proporción esperada.'],
   ['Que solo se expresa cuando están las dos copias; con una sola queda oculto.', 'Dos casilleros Aa y dos aa, o sea la mitad de cada uno.', 'Los dos eran Aa, porque la verde necesitó recibir un alelo a de cada progenitor.', 'No la contradice: la proporción es una probabilidad para cada uno y con pocos casos puede no cumplirse exacto.']),
'4': car(['¿Qué información muestra una genealogía?', 'Dibujá el árbol de una familia inventada de tres generaciones con sus símbolos.', 'En una familia inventada, los padres no tienen un rasgo y su hija sí. Explicá qué relación tiene eso con ser portador.', 'Dos gemelos con los mismos genes crecen en ambientes distintos y uno es más alto. Explicá qué muestra ese caso.'],
   ['Los vínculos de parentesco y quiénes presentan un rasgo en cada generación.', 'Un árbol con cuadrados, círculos, líneas de pareja e hijos, y algunos símbolos rellenos.', 'Los padres son portadores de un alelo recesivo sin mostrarlo, y la hija recibió una copia de cada uno.', 'Que la estatura no depende solo de los genes: la alimentación y la salud también influyen.'])}

# ===== MISIÓN 8 · EVOLUCIÓN
L8 = {}
L8['1'] = {'temas': [
 T('Ideas en el tiempo',
   m('recorrido', items=[{'nombre': 'Cómo cambió una idea', 'ficha': '💡', 'est': [['Fijismo', '🗿', 'las especies se consideran iguales desde siempre', 'sin cambios'], ['Cuvier', '🦣', 'los fósiles muestran especies desaparecidas', 'hay extinciones'], ['Lamarck', '🦒', 'las especies se transforman por el uso', 'hay cambios'], ['Lyell', '⛰️', 'la Tierra cambió lentamente durante muchísimo tiempo', 'hay tiempo'], ['Darwin y Wallace', '🐦', 'la selección natural explica cómo cambian', 'hay mecanismo']]}]),
   orden('Ordená cada historia.', ['Fijismo', 'Fósiles de Cuvier', 'Propuesta de Lamarck', 'Geología de Lyell', 'Selección natural'], ['Observar un hecho', 'Proponer una explicación', 'Buscar más datos', 'Discutirla con otros', 'Ajustarla o reemplazarla']),
   ('Teoría científica', 'Es una explicación amplia, apoyada en muchas pruebas, que permite hacer predicciones y volver a revisarlas.'),
   'En el habla diaria teoría quiere decir suposición, pero en ciencia significa otra cosa. Las ideas anteriores a Darwin no fueron tonterías. Cada una respondió preguntas con los datos disponibles y dejó problemas que otras personas intentaron resolver.',
   ['Se apoya en pruebas.', 'Se puede revisar.', 'Se construye entre muchos.']),
 T('Lamarck y Darwin',
   marcar('Texto', ('Lamarck', 'Según esta idea, {{el animal usa mucho un órgano|Uso.}}, {{ese órgano se desarrolla|Cambio en vida.}} y {{la cría nace con el cambio|Herencia propuesta.}}.', 'El tercer paso es el que no se sostiene.'),
          ('Darwin', 'Según esta idea, {{hay individuos distintos|Variación.}}, {{algunos dejan más crías|Diferencia.}} y {{su rasgo se vuelve común|Resultado.}}.', 'No hace falta que nadie se esfuerce por cambiar.')),
   unir('Uní cada idea con quien la defendió.', [('Las especies no cambian', 'Fijismo'), ('Grandes catástrofes', 'Cuvier'), ('Uso y desuso', 'Lamarck'), ('Cambios lentos de la Tierra', 'Lyell')], [('Selección natural', 'Darwin'), ('Llegó a la misma idea', 'Wallace'), ('Población y recursos', 'Malthus'), ('Leyes de la herencia', 'Mendel')]),
   ('Caracteres adquiridos', 'Son los cambios que un individuo tiene durante su vida y que no modifican la información de sus gametos.'),
   'Una persona que entrena desarrolla músculos, pero sus hijos no nacen musculosos por eso. Este ejemplo muestra el problema de la propuesta de Lamarck. Su gran aporte fue sostener que las especies se transforman y que el ambiente importa.',
   ['No pasan a las crías así.', 'Lamarck acertó en el cambio.', 'Falló en el mecanismo.']),
 T('Las piezas que faltaban',
   colores(('Malthus', 'Malthus observó que {{las poblaciones pueden crecer mucho|observaciones}} y que {{los recursos son limitados|límites}}.'), ('Lyell', 'Lyell mostró que {{los procesos actuales son lentos|observaciones}} y por eso {{la Tierra es muy antigua|conclusiones}}.'), ('Darwin', 'Darwin juntó {{la variación que vio en sus viajes|observaciones}} y concluyó que {{la naturaleza selecciona|conclusiones}}.')),
   clas('¿Es un dato observado o una explicación?', ['Observación', 'Explicación'], [['Hay fósiles de animales que ya no existen', 0], ['Los hijos no son idénticos', 0], ['Nacen más crías de las que sobreviven', 0], ['Las especies cambian por selección', 1], ['Las catástrofes borraron especies', 1], ['El uso agranda un órgano heredable', 1]]),
   ('Observación', 'Es un dato que se registra con los sentidos o con instrumentos y que otras personas pueden comprobar.'),
   'Darwin viajó durante años y juntó muchísimos registros antes de publicar. Distinguir lo que se ve de lo que se propone permite discutir con honestidad. Una explicación puede cambiar, mientras que los datos bien tomados siguen sirviendo.',
   ['Primero se observa.', 'Luego se explica.', 'No confundirlos.'])],
 'recuerda': [
  R('Fijismo', 'Es la idea de que las especies no cambian a lo largo del tiempo.', 'especies siempre iguales'),
  R('Catastrofismo', 'Es la idea que explicaba las desapariciones con grandes desastres repentinos.', 'propuesta de Cuvier'),
  R('Actualismo', 'Es la idea de que los procesos lentos de hoy también actuaron en el pasado.', 'propuesta de Lyell'),
  R('Selección natural', 'Es el mecanismo por el que ciertos rasgos heredables se vuelven más comunes.', 'Darwin y Wallace')]}
L8['2'] = {'temas': [
 T('Recursos que no alcanzan',
   m('poblacion'),
   m('poblacion_x'),
   ('Competencia', 'Es la disputa por alimento, espacio o pareja cuando no hay suficiente para todos los individuos.'),
   'Si nada frenara a una población, crecería cada vez más rápido. En la naturaleza los recursos se agotan y no todos logran reproducirse. Esa diferencia, sumada a que los individuos no son iguales, es la base de la selección natural.',
   ['Nacen muchos.', 'Los recursos alcanzan para algunos.', 'Las diferencias pesan.']),
 T('Un caso en números',
   m('grafico', items=[gr('Bacterias resistentes durante un antibiótico', 'días', 'resistentes (%)', [{'n': 'resistentes', 'pts': [[0, 2], [2, 10], [4, 35], [6, 70], [8, 92]]}], [], 'El antibiótico elimina a las sensibles y quedan las resistentes.')]),
   m('grafico_x', consigna='Leé la población en el gráfico.', items=[gr('Escarabajos verdes en un pastizal seco', 'generaciones', 'verdes (%)', [{'n': 'verdes', 'pts': [[0, 80], [1, 65], [2, 45], [3, 30], [4, 15]]}], [], 'Con pasto seco, las aves ven más a los verdes.'), gr('Escarabajos marrones en el mismo lugar', 'generaciones', 'marrones (%)', [{'n': 'marrones', 'pts': [[0, 20], [1, 35], [2, 55], [3, 70], [4, 85]]}], [], 'Los que se camuflan dejan más crías.')]),
   ('Resistencia', 'Es la capacidad que se hereda en algunos microorganismos para sobrevivir a la acción de un medicamento.'),
   'El antibiótico no crea la resistencia porque las bacterias la necesiten. Algunas ya la tenían por una mutación previa, y al morir las demás quedan con todo el espacio. Por eso hay que usar estos medicamentos solo cuando un profesional los indica.',
   ['Ya existía variación.', 'El medicamento selecciona.', 'Usar con indicación.']),
 T('Probar la idea con un modelo',
   m('experimento', items=[ex_('¿El color del fondo cambia qué porotos se salvan de un depredador?', 'Se salvarán más los del color parecido al fondo.', 'el color de la tela', 'los porotos oscuros que quedan', 'el mismo tiempo y la misma cantidad de porotos', ['🟫', 'tela oscura', 18], ['⬜', 'tela clara', 6], 'porotos', 'En la tela oscura sobrevivieron más porotos oscuros.')]),
   m('experimento_x', consigna='Reconocé las variables del modelo.', items=[ex_('¿La forma de la pinza cambia cuántas semillas se juntan?', '', 'la forma de la pinza', 'las semillas juntadas', 'el mismo tiempo y las mismas semillas', ['', '', 0], ['', '', 0], '', ''), ex_('¿El tamaño de la semilla cambia cuántas junta una pinza fina?', '', 'el tamaño de la semilla', 'las semillas juntadas', 'la misma pinza y el mismo tiempo', ['', '', 0], ['', '', 0], '', '')]),
   ('Modelo', 'Es una representación simplificada que sirve para estudiar un proceso que resulta difícil de observar de manera directa.'),
   'En el juego una persona hace de depredador y junta porotos sin mirar mucho. Después de varias rondas se ve cuáles quedan. El modelo ayuda a entender la idea, aunque no muestra la herencia verdadera ni todo lo que pasa en un ambiente.',
   ['Simplifica.', 'Permite contar.', 'Tiene límites.'])],
 'recuerda': [
  R('Variación', 'Son las diferencias que existen entre los individuos de una misma población.', 'color y tamaño'),
  R('Heredable', 'Es el rasgo que puede pasar de los progenitores a sus descendientes.', 'está en los genes'),
  R('Adaptación', 'Es un rasgo heredable que favorece sobrevivir o reproducirse en un ambiente.', 'el camuflaje del sapo'),
  R('Población', 'Es el conjunto de individuos de una especie que viven en un mismo lugar.', 'la que evoluciona')]}
L8['3'] = {'temas': [
 T('Ordenar para ver parentescos',
   m('clave', clave='vertebrados'),
   m('clave_x', clave='vertebrados'),
   ('Antepasado común', 'Es una población que vivió en el pasado y de la que descienden dos o más grupos actuales.'),
   'Cuantos más rasgos heredados comparten dos grupos, más reciente suele ser el antepasado que tienen en común. Las claves de preguntas ayudan a reconocer cuáles son esos rasgos. Las aves, por ejemplo, comparten antepasados con los reptiles, algo que confirman los fósiles.',
   ['Rasgos compartidos.', 'Parentesco.', 'Los fósiles ayudan.']),
 T('Comparar el ADN',
   tabla('Diferencias en un mismo fragmento de gen', ['Especie comparada', 'Bases distintas de 100', 'Parentesco'], [['Chimpancé', '1', 'muy cercano'], ['Perro', '12', 'intermedio'], ['Gallina', '25', 'lejano'], ['Sapo', '40', 'más lejano']], 'Menos diferencias indican un antepasado común más reciente (datos de ejemplo).'),
   clas('Según las diferencias, ¿quién es pariente más cercano de la especie X?', ['Cercano', 'Lejano'], [['2 diferencias de 100', 0], ['3 diferencias de 100', 0], ['5 diferencias de 100', 0], ['28 diferencias de 100', 1], ['35 diferencias de 100', 1], ['42 diferencias de 100', 1]]),
   ('Evidencia molecular', 'Es la comparación de ADN o de proteínas para estimar cuán emparentadas están dos especies.'),
   'Las mutaciones se acumulan con el tiempo, así que los linajes que se separaron hace mucho suelen diferir más. Esta prueba se puede contrastar con los huesos y los fósiles. Cuando los tres caminos coinciden, la conclusión resulta mucho más sólida.',
   ['Se comparan secuencias.', 'Más diferencias, más lejos.', 'Se cruza con fósiles.']),
 T('El registro de las rocas',
   m('tiempo_geo', items=[{'t': 'Primeras células', 'ma': 3500, 'e': '🦠'}, {'t': 'Primeros peces', 'ma': 500, 'e': '🐟'}, {'t': 'Primeros anfibios', 'ma': 370, 'e': '🐸'}, {'t': 'Primeros mamíferos', 'ma': 200, 'e': '🐁'}, {'t': 'Primeras aves', 'ma': 150, 'e': '🐦'}]),
   m('tiempo_geo_x'),
   ('Registro fósil', 'Es el conjunto de restos y huellas conservados en las rocas que muestran la vida del pasado.'),
   'En general las capas más profundas son más antiguas que las de arriba. Al compararlas se ve un orden: ciertos grupos aparecen mucho antes que otros. El registro está incompleto porque fosilizarse es muy raro, pero aun así muestra cambios claros.',
   ['Capas ordenadas.', 'Aparecen en secuencia.', 'Está incompleto.'])],
 'recuerda': [
  R('Fósil', 'Es un resto o una huella de un ser vivo del pasado conservado en la roca.', 'un caracol en piedra'),
  R('Homología', 'Es el parecido entre estructuras que tienen un mismo origen evolutivo.', 'brazo y aleta'),
  R('Analogía', 'Es el parecido en la función de estructuras que tienen orígenes distintos.', 'ala de ave y de mosca'),
  R('Vestigio', 'Es una estructura reducida que ya no cumple la función principal que tenía.', 'muela de juicio')]}
L8['4'] = {'temas': [
 T('Cómo nace una especie',
   m('recorrido', items=[{'nombre': 'Lagartijas en dos islas', 'ficha': '🦎', 'est': [['Una población', '👥', 'las lagartijas viven juntas y se cruzan', 'una especie'], ['Separación', '🌊', 'sube el mar y quedan dos islas', 'aisladas'], ['Cambios', '🔀', 'en cada isla se acumulan mutaciones distintas', 'diferenciándose'], ['Aislamiento', '🚫', 'ya no logran tener crías fértiles entre sí', 'separadas'], ['Dos especies', '✌️', 'cada linaje sigue su camino', 'especiación']]}]),
   eleg('Elegí qué está pasando.', [('Dos grupos de ranas cantan distinto y ya no se reconocen como pareja.', ['Hay aislamiento reproductivo', 'Hay una extinción', 'Hay mitosis'], 'No se cruzan aunque convivan.'), ('Un río cambia de curso y divide una población de ratones.', ['Apareció una barrera geográfica', 'Ya son dos especies ese mismo día', 'Se volvieron un fósil'], 'La diferenciación lleva tiempo.'), ('Un burro y una yegua tienen una mula que no puede tener crías.', ['Siguen siendo especies distintas', 'Son la misma especie', 'La mula es una especie nueva'], 'La descendencia no es fértil.')]),
   ('Especiación', 'Es el proceso por el que a partir de una especie se originan dos o más especies distintas.'),
   'Suele empezar cuando algo interrumpe el intercambio de genes entre grupos. Con muchas generaciones las diferencias se acumulan. No es un salto de un día para otro, y por eso a veces cuesta decidir dónde termina una especie y empieza otra.',
   ['Separación.', 'Cambios acumulados.', 'Aislamiento reproductivo.']),
 T('Cuando una especie desaparece',
   colores(('Dodo', 'El dodo vivía en {{una isla sin depredadores grandes|condiciones}} y desapareció por {{la caza y animales introducidos|causas}}.'), ('Huemul', 'El huemul enfrenta {{pérdida de bosque|causas}}, {{perros sueltos|causas}} y por eso {{está en peligro|resultados}}.'), ('Recuperación', 'Con {{áreas protegidas|acciones}} y {{control de la caza|acciones}}, algunas poblaciones {{vuelven a crecer|resultados}}.')),
   bcomp('Completá sobre la extinción.', 'Cuando no queda ningún individuo, la especie está [[extinta]] y no [[vuelve]].', 'La pérdida de [[hábitat]] es una de las causas principales del [[riesgo]].'),
   ('Extinción', 'Es la desaparición definitiva de una especie porque mueren todos los individuos que la formaban.'),
   'La extinción es parte de la historia de la vida, pero hoy muchas especies desaparecen rápido por actividades humanas. Proteger ambientes, controlar especies introducidas y evitar el tráfico de fauna son medidas concretas que reducen ese riesgo.',
   ['Es irreversible.', 'Hay causas humanas.', 'Se puede prevenir.']),
 T('Argumentar con evidencias',
   revis(('Comentario en un foro', 'Los animales cambian cuando lo desean. Mi perro aprendió a sentarse, así que evolucionó.', [('¿Evolucionar es cuestión de deseo?', False, 'No hay intención en la selección.'), ('¿Aprender algo es evolucionar?', False, 'Es un cambio de un individuo y no se hereda.'), ('¿Usa datos de una población?', False, 'Habla de un solo perro.')], 'Las poblaciones evolucionan cuando cambia la proporción de rasgos heredables a lo largo de generaciones.')),
   escr('Escribí tu explicación.', ('Una amiga pregunta por qué no podemos ver a un mono transformarse en persona. ¿Qué le contestás?', [{'txt': 'Aclarás que hay un antepasado común', 're': 'antepasad|ancestr|com[úu]n'}, {'txt': 'Mencionás que evolucionan las poblaciones o que lleva mucho tiempo', 're': 'poblaci|generaci|millon|tiempo'}], 'No venimos de los monos actuales: compartimos un antepasado común, y los cambios ocurren en poblaciones durante millones de años.')),
   ('Argumento científico', 'Es una afirmación acompañada de pruebas y de un razonamiento que las conecta con ella.'),
   'Decir solo que algo es cierto no convence a nadie. Conviene nombrar el dato concreto que se observó, explicar por qué apoya la idea y reconocer qué falta saber. Así una discusión sobre evolución se vuelve un intercambio de pruebas en lugar de opiniones.',
   ['Afirmación.', 'Prueba.', 'Razonamiento.'])],
 'recuerda': [
  R('Aislamiento', 'Es la situación en la que dos grupos ya no intercambian genes entre sí.', 'una barrera'),
  R('Fértil', 'Es el individuo que tiene la capacidad de reproducirse y dejar su propia descendencia.', 'no como la mula'),
  R('Endémica', 'Es la especie que vive naturalmente en una sola región del mundo.', 'única de un lugar'),
  R('Conservación', 'Es el conjunto de acciones para proteger especies y ambientes en riesgo.', 'parques nacionales')]}

ACT8 = {
'1': [
 ORD('Ordená las ideas según cuándo se propusieron.', ['Fijismo', 'Lamarck', 'Lyell', 'Darwin'], 'De lo fijo al mecanismo.'),
 CLA('[[esquema]] Ubicá cada afirmación.', ['Lamarck', 'Darwin'], [('el uso desarrolla el órgano', 0), ('lo adquirido se hereda', 0), ('ya hay individuos distintos', 1), ('unos dejan más crías', 1)], 'Dos mecanismos.'),
 MC('Una familia corta la cola de sus perros durante generaciones y los cachorros siguen naciendo con cola. ¿Qué muestra?', ['Que lo adquirido no se hereda.', 'Que los perros no cambian nunca.', 'Que la cola no es útil.'], 'Que lo adquirido no se hereda.', 'Contradice la herencia de lo adquirido.', 'analizar'),
 TAP('[[error]] Tocá la afirmación equivocada.', ['Cuvier estudió fósiles.', 'Antes de Darwin nadie pensó que las especies cambiaran.', 'Lyell habló de cambios lentos.'], 1, 'Lamarck ya lo había propuesto.')],
'2': [
 Q('numeric', '[[graficar:0,2;2,10;4,35;6,70|días|resistentes]] ¿Cuántos puntos porcentuales subieron las bacterias resistentes entre el día 2 y el 6?', {}, {'acepta': ['60']}, '70 − 10 = 60.'),
 ORD('[[etapas]] Ordená cómo actúa la selección.', ['Hay variación', 'Algunos sobreviven mejor', 'Dejan más crías', 'El rasgo se vuelve común'], 'Generación tras generación.'),
 MC('[[comparar]] En un campo nevado, ¿qué liebre tiene ventaja para no ser vista?', ['A: | «La de pelaje | blanco.»', 'B: | «La de pelaje | marrón oscuro.»', 'C: | «La de pelaje | negro.»'], 'A: | «La de pelaje | blanco.»', 'Se camufla y deja más crías.', 'analizar'),
 KWIA('Alguien dice que las bacterias se vuelven resistentes porque quieren sobrevivir. Explicá qué está mal.', 'No hay intención: algunas ya tenían una mutación que las protege, sobreviven al antibiótico y dejan más descendientes.', 'Se valora que nombre la variación previa y la selección.', 'error')],
'3': [
 CLA('[[esquema]] Ubicá cada par de estructuras.', ['Homólogas', 'Análogas'], [('brazo humano y aleta de delfín', 0), ('pata de gato y ala de murciélago', 0), ('ala de ave y ala de abeja', 1), ('aleta de pez y aleta de pingüino', 1)], 'Origen o función.'),
 ORD('[[etapas]] Ordená del grupo que apareció antes al que apareció después.', ['Peces', 'Anfibios', 'Mamíferos', 'Aves'], 'Según los fósiles.'),
 MC('Dos especies difieren en 2 de 100 bases y otra en 30 de 100 respecto de la primera. ¿Qué se concluye?', ['Las de 2 diferencias son parientes más cercanas.', 'Las de 30 son parientes más cercanas.', 'El ADN no dice nada de parentesco.'], 'Las de 2 diferencias son parientes más cercanas.', 'Tienen un antepasado más reciente.', 'analizar'),
 UNI('[[causas]] Uní cada evidencia con lo que muestra.', [('fósiles', 'formas de vida del pasado'), ('homologías', 'un origen compartido'), ('ADN', 'grado de parentesco'), ('vestigios', 'funciones que se perdieron')], 'Cada una aporta algo.', 'analizar')],
'4': [
 ORD('[[etapas]] Ordená la formación de dos especies.', ['Una población', 'Aparece una barrera', 'Se acumulan diferencias', 'Ya no se cruzan'], 'Aislamiento y tiempo.'),
 CLA('[[experimento]] Se estudia si las áreas protegidas ayudan a una especie. Ubicá cada dato.', ['Cambia', 'Se mide', 'Queda igual'], [('Zona protegida o no', 0), ('Cantidad de animales', 1), ('Método de conteo', 2), ('Tipo de ambiente', 2)], 'Se compara con criterio.'),
 MS('¿Cuáles son amenazas actuales para muchas especies?', ['Desmonte del hábitat.', 'Tráfico de fauna.', 'Crear reservas naturales.', 'Controlar especies invasoras.'], ['Desmonte del hábitat.', 'Tráfico de fauna.'], 'Las otras protegen.', 'analizar'),
 KWIA('Explicá por qué la mula muestra que el caballo y el burro son especies distintas.', 'Aunque pueden tener una cría, la mula no puede reproducirse, así que no hay descendencia fértil entre las dos especies.', 'Se valora que hable de descendencia fértil.')],
'5': [
 escape(MC('Relámpago. ¿Quién propuso la selección natural junto con Wallace?', ['Darwin', 'Lamarck', 'Cuvier'], 'Darwin', 'Siglo diecinueve.')),
 MEM('Relámpago. Uní cada pensador con su idea.', [('Lamarck', 'uso'), ('Cuvier', 'catástrofes'), ('Lyell', 'lentitud'), ('Darwin', 'selección')], 'Ideas sobre el cambio.'),
 sopa(['FOSIL', 'ESPECIE', 'DARWIN', 'EXTINCION', 'HOMOLOGO', 'MUTACION'], 'Encontrá seis palabras de la misión.', 'Evolución.'),
 TF('Relámpago. Un solo individuo puede evolucionar durante su vida.', 'Falso', 'Evolucionan las poblaciones.', 'error')]}

EX8 = [
 [1, MC('Un texto dice que las especies están iguales desde que existen. ¿Qué idea defiende?', ['Fijismo', 'Selección natural', 'Uso y desuso'], 'Fijismo', 'Sin cambios.', 'aplicar')],
 [1, UNI('Uní cada persona con su aporte.', [('Cuvier', 'extinciones'), ('Lamarck', 'transformación'), ('Lyell', 'mucho tiempo')], 'Antes de Darwin.')],
 [1, TF('Una teoría científica está apoyada por muchas pruebas.', 'Verdadero', 'No es una simple suposición.')],
 [2, MC('En una población de insectos se usa un insecticida y años después casi todos resisten. ¿Qué pasó?', ['Sobrevivieron y se reprodujeron los que ya resistían.', 'Cada insecto aprendió a resistir.', 'El insecticida dejó de existir.'], 'Sobrevivieron y se reprodujeron los que ya resistían.', 'Selección.', 'analizar')],
 [2, FB('Para que haya selección, el rasgo ventajoso tiene que ser ___.', ['heredable'], 'Pasa a las crías.')],
 [2, CLA('Ubicá cada frase según lo que dice la selección natural.', ['Correcta', 'Incorrecta'], [('evoluciona la población', 0), ('depende del ambiente', 0), ('el animal decide cambiar', 1), ('siempre mejora', 1)], 'No hay intención ni meta.')],
 [3, MC('Un brazo humano y el ala de un murciélago tienen huesos equivalentes. ¿Qué indica?', ['Un origen común', 'Que hacen lo mismo', 'Que no están emparentados'], 'Un origen común', 'Son homólogos.', 'analizar')],
 [3, ORD('Ordená la formación de un fósil.', ['El organismo muere', 'Queda enterrado', 'Se mineraliza', 'La erosión lo descubre'], 'Lleva mucho tiempo.')],
 [3, TF('El registro fósil está completo y no falta ninguna especie.', 'Falso', 'Fosilizarse es raro.')],
 [4, MC('Una montaña separa dos grupos de escarabajos durante muchísimas generaciones. ¿Qué puede ocurrir?', ['Que se formen dos especies.', 'Que dejen de tener genes.', 'Que se vuelvan idénticos.'], 'Que se formen dos especies.', 'Aislamiento.', 'aplicar')],
 [4, FB('La desaparición definitiva de una especie se llama ___.', ['extinción'], 'No tiene vuelta.')],
 [4, TF('Proteger el hábitat ayuda a reducir el riesgo de extinción.', 'Verdadero', 'Es una medida clave.')]]

CAR8 = {
'1': car(['¿Qué proponían el fijismo y el catastrofismo?', 'Hacé una línea de tiempo con cuatro ideas sobre el cambio de las especies.', 'Lamarck decía que el cuello de la jirafa creció por estirarlo. Explicá por qué hoy se rechaza la herencia del cuello estirado que propuso.', 'Darwin juntó datos durante muchos años antes de publicar. Explicá qué relación hay entre juntar muchas observaciones y la fuerza de una explicación científica.'],
   ['El fijismo, que las especies no cambian; el catastrofismo, que desaparecieron por grandes desastres.', 'Fijismo, Cuvier, Lamarck y Darwin en orden, con una frase para cada uno.', 'Lo que se logra con el uso no modifica los gametos, así que las crías no nacen con ese cambio.', 'Muchos datos de lugares distintos permiten comprobar la idea y responder dudas, por eso es más sólida.']),
'2': car(['¿Qué condiciones hacen falta para que actúe la selección natural?', 'Jugá a ser ave: tirá porotos claros y oscuros sobre una tela y anotá cuáles quedan.', 'Después de usar mucho un veneno, casi todos los ratones de un galpón lo resisten. Explicá qué pasó sin usar la palabra quieren.', 'Una población vive en un bosque nevado y el clima se vuelve cálido. Explicá qué relación puede tener ese cambio con los colores que abundan.'],
   ['Variación entre individuos, que sea heredable y que no todos dejen la misma descendencia.', 'Un registro de las rondas que muestre que sobreviven más los que se parecen al fondo.', 'Algunos ya tenían resistencia; los demás murieron y los resistentes dejaron más crías, hasta ser mayoría.', 'Sin nieve, el blanco se ve más y los oscuros pueden sobrevivir mejor, así que con generaciones aumentan.']),
'3': car(['¿Qué tipos de evidencia apoyan la evolución?', 'Dibujá tu brazo y el miembro de otro animal marcando los huesos parecidos.', 'El ala de un pájaro y la de una mosca sirven para volar. Compará su origen y explicá si eso prueba un parentesco cercano.', 'Un fósil de pez aparece en una montaña lejos del mar. Explicá qué puede indicar sobre la historia de ese lugar.'],
   ['Fósiles, anatomía comparada, embriones, ADN y distribución geográfica.', 'Dos dibujos con hueso del brazo, antebrazo y dedos señalados en ambos.', 'Tienen origen distinto, son análogas, así que la función parecida no indica parentesco cercano.', 'Que esa roca se formó bajo el agua y después se elevó durante muchísimo tiempo.']),
'4': car(['¿Cómo puede originarse una especie nueva?', 'Averiguá una especie amenazada de tu provincia y anotá qué la pone en riesgo.', 'Un canal artificial divide un monte y los monos de cada lado ya no pueden cruzar. Explicá qué consecuencias puede tener con el tiempo.', 'Dos especies viven en riesgo: una en muchos países y otra solo en una laguna. Compará cuál es más vulnerable y justificá.'],
   ['Cuando un grupo queda aislado, acumula cambios y ya no puede cruzarse con descendencia fértil.', 'Un ejemplo con la especie, la amenaza, la fuente consultada y una acción de cuidado.', 'Cada grupo queda con menos variedad y podría diferenciarse o correr riesgo de desaparecer.', 'La de la laguna, porque un solo problema en ese lugar puede afectar a todos sus individuos.'])}

guardar('contenido/naturales-2/mision-7/mision-7.json', L7, ajustes=ajustes(ACT7, EX7, CAR7, 'Nivel jefe: genética básica'))
guardar('contenido/naturales-2/mision-8/mision-8.json', L8, ajustes=ajustes(ACT8, EX8, CAR8, 'Nivel jefe: evolución'))
