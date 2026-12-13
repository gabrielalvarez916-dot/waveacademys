# -*- coding: utf-8 -*-
# Ciencias Naturales Integradas II (Avanzado, Año 2) · Misiones 9 y 10: lección interactiva (reemplaza al PDF), 4 actividades por nivel, 4 generales, examen y carpeta nueva.
# Escrito en sesión. La carpeta se reescribe (consignas para hacer en papel, sin referirse al PDF).
import sys, random
sys.path.insert(0, 'tools/interactiva'); from armar import *

AZ = random.Random(4290)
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

# ===== MISIÓN 9 · ORIGEN DE LA VIDA Y TIEMPO GEOLÓGICO
L9 = {}
L9['1'] = {'temas': [
 T('Una discusión de siglos',
   m('recorrido', items=[{'nombre': 'La discusión sobre los microbios', 'ficha': '🫙', 'est': [['Needham', '🍲', 'hirvió caldo poco tiempo y luego aparecieron microbios', 'a favor'], ['Spallanzani', '🔥', 'hirvió más tiempo y selló los frascos', 'en contra'], ['Objeción', '💨', 'sus críticos dijeron que faltaba aire', 'duda'], ['Pasteur', '🦢', 'dejó entrar aire pero frenó el polvo', 'resuelto']]}]),
   orden('Ordená cómo avanza una discusión científica.', ['Se propone una idea', 'Se la pone a prueba', 'Alguien señala una falla', 'Se diseña un ensayo mejor'], ['Se observa un fenómeno', 'Se hace una pregunta', 'Se experimenta', 'Se comparten los resultados']),
   ('Biogénesis', 'Es la idea de que en las condiciones actuales todo ser vivo proviene de otro ser vivo anterior.'),
   'Durante mucho tiempo se discutió de dónde salían los microbios de un caldo. Cada experimento respondió una duda y abrió otra. Gracias a ese intercambio se llegó a un acuerdo amplio, que además cambió la manera de conservar alimentos y de cuidar la higiene.',
   ['Se discutió con ensayos.', 'Las críticas sirvieron.', 'Cambió la higiene.']),
 T('El frasco de cuello curvo',
   m('experimento', items=[ex_('¿Aparecen microbios si el aire entra pero el polvo no llega al caldo?', 'El caldo seguirá limpio si el polvo queda atrapado.', 'la forma del cuello', 'los microbios en el caldo', 'el caldo, el hervido y el tiempo', ['🦢', 'cuello curvo', 0], ['🧪', 'cuello roto', 30], 'colonias', 'Los microbios llegaban de afuera y no nacían del caldo.')]),
   m('experimento_x', consigna='Reconocé las variables de cada ensayo.', items=[ex_('¿El frío cambia cuánto tarda en aparecer moho en el pan?', '', 'la temperatura', 'los días hasta ver moho', 'el mismo pan y la misma humedad', ['', '', 0], ['', '', 0], '', ''), ex_('¿Hervir la leche cambia cuántas colonias crecen después?', '', 'hervirla o no', 'las colonias que crecen', 'la misma leche y los mismos días', ['', '', 0], ['', '', 0], '', '')]),
   ('Control experimental', 'Es el grupo que queda sin el cambio y sirve para comparar lo que ocurre con el otro.'),
   'Pasteur curvó el cuello de sus frascos para que el aire pudiera pasar y el polvo quedara atrapado en la curva. Mientras el cuello estaba entero, el caldo se mantuvo limpio. Cuando se rompió el cuello, los microbios aparecieron. Así respondió a quienes decían que faltaba aire.',
   ['El aire entraba.', 'El polvo no.', 'Con control se compara.']),
 T('Ideas sobre el primer ser vivo',
   marcar('Texto', ('Caldo primitivo', '{{Moléculas simples se acumulan en el agua|Primer paso.}}, {{la energía ayuda a formar otras más complejas|Segundo paso.}} y {{algunas quedan dentro de membranas|Tercer paso.}}.', 'Es una hipótesis que se sigue investigando.'),
          ('Fuentes del fondo', '{{Hay chimeneas calientes en el océano|Dato.}}, {{allí sobran sustancias y energía|Condiciones.}}, así que {{podrían haber favorecido las primeras reacciones|Propuesta.}}.', 'Otra hipótesis posible, todavía abierta.')),
   clas('¿Es un hecho comprobado o una hipótesis en estudio?', ['Comprobado', 'En estudio'], [['Hoy las células vienen de células', 0], ['Se pueden formar aminoácidos sin seres vivos', 0], ['El hervido elimina muchos microbios', 0], ['La vida empezó en fuentes del fondo marino', 1], ['El ARN fue anterior al ADN', 1], ['Moléculas clave llegaron en meteoritos', 1]]),
   ('Hipótesis', 'Es una explicación posible que todavía se está poniendo a prueba con observaciones y con experimentos.'),
   'Sobre cómo apareció la primera célula hay varias propuestas y ninguna está cerrada. Que no se sepa todo no significa que cualquier respuesta valga. Cada una tiene que apoyarse en datos y poder revisarse cuando aparece información nueva en laboratorios o en rocas antiguas.',
   ['Hay varias propuestas.', 'Ninguna está cerrada.', 'Los datos deciden.'])],
 'recuerda': [
  R('Abiogénesis', 'Es el proceso por el que la vida habría surgido a partir de materia sin vida.', 'en la Tierra joven'),
  R('Pasteur', 'Fue quien mostró que los microbios no nacen solos en un caldo hervido.', 'frascos de cuello curvo'),
  R('Molécula orgánica', 'Es una sustancia con carbono como las que forman parte de los seres vivos.', 'un aminoácido'),
  R('Protocélula', 'Es una esfera con membrana que se propone como antecesora de las células.', 'una burbuja grasa')]}
L9['2'] = {'temas': [
 T('Toda la historia en un reloj',
   m('tiempo_geo'),
   m('tiempo_geo_x'),
   ('Tiempo geológico', 'Es la enorme extensión de tiempo transcurrida desde que se formó la Tierra hasta la actualidad.'),
   'Como los números son difíciles de imaginar, conviene llevarlos a algo conocido. Si toda la historia del planeta durara un solo día, las bacterias aparecerían temprano y las personas recién en los últimos segundos. La comparación ayuda a ver cuánto duró cada etapa.',
   ['Son miles de millones.', 'Las bacterias, primero.', 'Las personas, al final.']),
 T('Los eones',
   tabla('Cuatro grandes eones', ['Eón', 'Empezó hace (millones de años)', 'Qué pasaba'], [['Hádico', '4600', 'se formaba el planeta'], ['Arcaico', '4000', 'primeros microorganismos'], ['Proterozoico', '2500', 'se acumulaba oxígeno'], ['Fanerozoico', '539', 'abundan animales y plantas']], 'El eón que vivimos es el más corto de los cuatro.'),
   bcomp('Completá sobre la escala.', 'El [[eón]] se divide en [[eras]] más cortas.', 'Los microorganismos ya existían en el [[Arcaico]], mucho antes del [[Fanerozoico]].'),
   ('Eón', 'Es la división más grande de la escala geológica y abarca cientos o miles de millones de años.'),
   'Los geólogos separan la historia según los cambios que quedaron registrados en las rocas, como la aparición o la desaparición de grupos de seres vivos. Los límites no son fechas elegidas al azar. Cuando se descubren datos nuevos, las cifras pueden ajustarse un poco.',
   ['Se lee en las rocas.', 'Cuatro eones.', 'Las cifras se afinan.']),
 T('El oxígeno del aire',
   m('grafico', items=[gr('Oxígeno en el aire a lo largo del tiempo (aproximado)', 'hace miles de millones de años', 'oxígeno (%)', [{'n': 'oxígeno', 'pts': [[0, 0], [1, 0], [2, 1], [3, 4], [4, 21]]}], [], 'Cada paso a la derecha se acerca al presente: hoy ronda el 21 %.')]),
   m('grafico_x', consigna='Leé cada gráfico.', items=[gr('Duración de la jornada en la Tierra antigua', 'hace cientos de millones de años', 'horas', [{'n': 'horas', 'pts': [[0, 24], [2, 23], [4, 22], [6, 21]]}], [], 'Antes los días eran más cortos.'), gr('Familias de animales tras un gran cambio', 'millones de años', 'familias', [{'n': 'familias', 'pts': [[0, 10], [5, 20], [10, 45], [15, 80]]}], [], 'La variedad crece de a poco.')]),
   ('Gran Oxidación', 'Es el período en que el oxígeno empezó a acumularse en el aire por acción de bacterias fotosintéticas.'),
   'Al principio el aire casi no tenía oxígeno libre. Unas bacterias capaces de hacer fotosíntesis lo liberaron durante muchísimo tiempo. Primero reaccionó con minerales y con el agua, y después se fue acumulando. Ese cambio permitió con el tiempo la aparición de organismos más grandes.',
   ['Lo liberaron bacterias.', 'Se acumuló de a poco.', 'Cambió la vida.'])],
 'recuerda': [
  R('Era', 'Es una división de la escala más corta que un eón y más larga que un período.', 'la era Mesozoica'),
  R('Fósil guía', 'Es el resto de un grupo que vivió poco tiempo y en muchos lugares.', 'un amonite'),
  R('Datación relativa', 'Es ordenar qué capa o qué resto es más antiguo sin decir los años.', 'arriba o abajo'),
  R('Fanerozoico', 'Es el eón actual, en el que abundan los animales y las plantas visibles.', 'desde hace 539 millones')]}
L9['3'] = {'temas': [
 T('Qué cambia en el ambiente',
   colores(('Volcanes', 'Erupciones enormes liberan {{gases|causas}}, esos gases {{cambian el clima|efectos}} y muchos seres vivos {{no logran adaptarse|consecuencias}}.'), ('Océano', 'El agua {{se calienta|causas}}, pierde {{oxígeno disuelto|efectos}} y mueren {{peces y corales|consecuencias}}.'), ('Hielo', 'Avanzan {{los glaciares|causas}}, baja {{el nivel del mar|efectos}} y desaparecen {{ambientes costeros|consecuencias}}.')),
   unir('Uní cada causa con su efecto.', [('Mucha ceniza en el aire', 'llega menos luz'), ('Menos luz', 'las plantas producen menos'), ('Baja el nivel del mar', 'se secan las costas'), ('Agua sin oxígeno', 'los peces no respiran')], [('Más dióxido de carbono', 'sube la temperatura'), ('Sube la temperatura', 'el agua retiene menos oxígeno'), ('Agua más ácida', 'se dañan las conchas'), ('Sin plantas', 'faltan alimentos')]),
   ('Efecto en cadena', 'Es la sucesión de cambios en la que cada consecuencia provoca la siguiente dentro del ambiente.'),
   'Una crisis grande rara vez tiene un solo motivo. Un cambio en el aire modifica la temperatura, eso altera el agua y después faltan alimentos. Como los seres vivos dependen unos de otros, la pérdida de unos pocos grupos puede arrastrar a muchos más en cadena.',
   ['Varias causas.', 'Todo se conecta.', 'Unos arrastran a otros.']),
 T('Leer la variedad de la vida',
   m('grafico', items=[gr('Familias de animales marinos antes y después de una crisis', 'momento', 'familias', [{'n': 'familias', 'pts': [[0, 500], [1, 510], [2, 250], [3, 320], [4, 450]]}], [], 'Cae de golpe y tarda en recuperarse.')]),
   m('grafico_x', consigna='Interpretá la crisis en cada gráfico.', items=[gr('Especies de un mar durante una crisis', 'etapa', 'especies', [{'n': 'especies', 'pts': [[0, 90], [1, 90], [2, 30], [3, 40], [4, 60]]}], [], 'La mayor caída ocurre entre la etapa 1 y la 2.'), gr('Tipos de plantas después de una crisis', 'millones de años', 'tipos', [{'n': 'tipos', 'pts': [[0, 12], [2, 25], [4, 38], [6, 50]]}], [], 'Se recuperan lentamente.')]),
   ('Biodiversidad', 'Es la variedad de seres vivos que existe en un lugar o en todo el planeta en un momento.'),
   'Contando los fósiles de cada capa se puede estimar cuántos grupos había en distintas épocas. Las grandes crisis se ven como caídas bruscas. La subida posterior es lenta y no devuelve lo perdido: aparecen grupos diferentes que ocupan los lugares que quedaron libres.',
   ['Se estima con fósiles.', 'Cae de golpe.', 'Se recupera distinta.']),
 T('Después de la crisis',
   m('recorrido', items=[{'nombre': 'Cómo se recupera un ambiente', 'ficha': '🌱', 'est': [['Crisis', '🌫️', 'desaparecen muchas especies', 'vacío'], ['Pioneros', '🍄', 'hongos y helechos ocupan el terreno', 'primeros'], ['Nuevas cadenas', '🐛', 'llegan quienes se alimentan de ellos', 'redes'], ['Diversificación', '🦜', 'surgen muchas especies nuevas', 'variedad']]}]),
   eleg('Elegí lo que se puede concluir.', [('En una capa hay muchísimas esporas de helecho justo después de la crisis.', ['Los helechos ocuparon rápido el terreno', 'No sobrevivió ninguna planta', 'Los helechos causaron la crisis'], 'Son buenos pioneros.'), ('Un grupo pequeño sobrevive y luego tiene muchas especies distintas.', ['Ocupó lugares que quedaron libres', 'Ya eran muchas especies antes', 'Volvieron los extinguidos'], 'Se diversificó.'), ('La cantidad de especies recién se iguala millones de años después.', ['La recuperación es muy lenta', 'No hubo ninguna pérdida', 'Las especies son las mismas'], 'Lleva muchísimo tiempo.')]),
   ('Radiación adaptativa', 'Es la aparición de muchas especies distintas a partir de un grupo que ocupa ambientes disponibles.'),
   'Cuando muchas especies desaparecen quedan alimentos y espacios sin usar. Los sobrevivientes pueden aprovecharlos de maneras diferentes y, con las generaciones, dar origen a especies nuevas. Por eso una extinción es un final para algunos grupos y una oportunidad para otros.',
   ['Quedan lugares libres.', 'Surgen especies.', 'No vuelven las perdidas.'])],
 'recuerda': [
  R('Extinción de fondo', 'Es la desaparición de especies que ocurre de a poco en cualquier época.', 'una por vez'),
  R('Pionero', 'Es el ser vivo que ocupa primero un ambiente después de un desastre.', 'un helecho'),
  R('Iridio', 'Es un elemento escaso en la superficie que puede indicar el choque de un asteroide.', 'capa de arcilla'),
  R('Crisis actual', 'Es la pérdida acelerada de especies relacionada sobre todo con actividades humanas.', 'desmonte y contaminación')]}
L9['4'] = {'temas': [
 T('Rasgos que cambiaron',
   colores(('Cadera', 'La cadera {{ancha y corta|rasgos}} permite {{caminar erguido|funciones}} y se reconoce en {{los fósiles|pruebas}}.'), ('Mano', 'El pulgar {{largo y móvil|rasgos}} permite {{agarrar con precisión|funciones}}, como muestran {{las herramientas|pruebas}}.'), ('Cara', 'Los dientes {{más pequeños|rasgos}} van con {{alimentos cocidos o cortados|funciones}}, según {{mandíbulas halladas|pruebas}}.')),
   orden('Ordená del más antiguo al más reciente.', ['Caminar erguido', 'Herramientas de piedra', 'Control del fuego', 'Agricultura'], ['Hallar un hueso', 'Fecharlo', 'Compararlo con otros', 'Publicar la conclusión']),
   ('Bipedismo', 'Es la forma de desplazarse apoyando solamente las dos piernas de manera habitual y con el cuerpo erguido.'),
   'Los cambios no llegaron todos juntos. Primero apareció la marcha en dos piernas y mucho después las primeras herramientas de piedra. El fuego y la agricultura son todavía más recientes. Cada avance se conoce por restos distintos, como huesos, piedras talladas, cenizas o semillas.',
   ['No fue de golpe.', 'Cada rasgo tiene pruebas.', 'La agricultura es reciente.']),
 T('Un árbol con ramas',
   m('recorrido', items=[{'nombre': 'Algunas ramas de nuestro árbol', 'ficha': '🌳', 'est': [['Antepasado común', '🐒', 'población de la que salen dos linajes', 'hace unos 7 millones'], ['Australopitecos', '🚶', 'caminan erguidos y tienen cerebro pequeño', 'varias especies'], ['Género Homo', '🪨', 'usan más herramientas', 'varias especies'], ['Homo sapiens', '🧍', 'surge en África y se dispersa', 'única hoy']]}]),
   clas('¿A cuál corresponde cada característica?', ['Australopitecos', 'Homo sapiens'], [['cerebro pequeño', 0], ['brazos largos para trepar', 0], ['vivieron hace unos 3 millones de años', 0], ['cerebro grande', 1], ['escritura', 1], ['presente en todos los continentes habitados', 1]]),
   ('Linaje', 'Es la línea de descendencia que conecta a una población con sus antepasados a lo largo del tiempo.'),
   'La evolución humana no fue una fila ordenada en la que uno se convertía en el siguiente. Hubo especies que vivieron en la misma época y varias ramas que terminaron sin descendientes. Hoy queda una sola especie humana, la nuestra, repartida por todo el planeta.',
   ['Hubo ramas.', 'Algunas convivieron.', 'Hoy queda una.']),
 T('Corregir lo que se dice',
   transf('Frases', ('Sobre el origen', 'El ser humano viene del mono y ya dejó de evolucionar.', '¿Cómo se corrige?', [('Primero: {{compartimos un antepasado}}', 'No venimos de los monos actuales.'), ('Segundo: {{hubo muchas ramas}}', 'No fue una escalera.'), ('Tercero: {{seguimos cambiando}}', 'Las poblaciones continúan variando.')], 'Una frase precisa evita ideas equivocadas sobre las personas.')),
   escr('Escribí una respuesta clara.', ('Alguien afirma que hay razas humanas muy distintas por dentro. ¿Qué le contestás?', [{'txt': 'Decís que somos una sola especie', 're': 'una (sola|misma) especie|misma especie|sola especie'}, {'txt': 'Mencionás el ADN o el parecido genético', 're': 'adn|gen[ée]tic|genes|parecid'}], 'Somos una sola especie y nuestro ADN es casi igual; las diferencias visibles son pequeñas y no definen razas biológicas.')),
   ('Diversidad humana', 'Es el conjunto de diferencias entre personas que forman parte de una misma especie muy parecida genéticamente.'),
   'Las diferencias de color de piel u otros rasgos visibles son adaptaciones y variaciones pequeñas dentro de una especie muy homogénea. La ciencia no reconoce razas biológicas separadas. Hablar con precisión sobre el origen compartido ayuda a discutir y rechazar ideas que justifican discriminaciones.',
   ['Una sola especie.', 'Diferencias pequeñas.', 'Sin razas biológicas.'])],
 'recuerda': [
  R('Australopiteco', 'Es un homínino antiguo que caminaba erguido y tenía un cerebro pequeño.', 'como Lucy'),
  R('Homo erectus', 'Es una especie que se dispersó fuera de África hace muchísimo tiempo.', 'llegó hasta Asia'),
  R('Homo sapiens', 'Es la especie humana actual, surgida en África hace unos 300.000 años.', 'todas las personas'),
  R('Neandertal', 'Es un pariente extinto que convivió con los primeros sapiens en algunas regiones.', 'Europa y Asia')]}

ACT9 = {
'1': [
 ORD('[[etapas]] Ordená cómo trabajó Pasteur.', ['Hervir el caldo', 'Curvar el cuello del frasco', 'Esperar varios días', 'Comparar con un frasco roto'], 'Con un control para comparar.'),
 CLA('[[esquema]] Ubicá cada afirmación.', ['Generación espontánea', 'Biogénesis'], [('el barro produce ranas', 0), ('el trapo sucio produce ratones', 0), ('la mosca nace de un huevo', 1), ('la bacteria viene de otra', 1)], 'De dónde viene la vida.'),
 MC('Un caldo hervido y bien tapado sigue claro durante semanas. ¿Qué apoya ese resultado?', ['Que los microbios vienen de afuera', 'Que el caldo crea microbios', 'Que el frío no influye'], 'Que los microbios vienen de afuera', 'Si no entran, no aparecen.', 'analizar'),
 TAP('[[error]] Tocá la afirmación equivocada.', ['Pasteur usó frascos de cuello curvo.', 'Hoy está demostrado cómo apareció la primera célula.', 'Una hipótesis se puede revisar.'], 1, 'Sigue en estudio.')],
'2': [
 ORD('Ordená los eones del más antiguo al actual.', ['Hádico', 'Arcaico', 'Proterozoico', 'Fanerozoico'], 'De la formación a hoy.'),
 Q('numeric', 'El Fanerozoico empezó hace unos 539 millones de años y la Tierra tiene 4600. ¿Cuántos millones pasaron antes de ese eón?', {}, {'acepta': ['4061']}, '4600 − 539 = 4061.', 'aplicar'),
 UNI('[[causas]] Uní cada método o resto con lo que permite saber.', [('orden de las capas', 'qué es más antiguo'), ('radiometría', 'edad en años'), ('fósil guía', 'capas de la misma época')], 'Cada uno aporta algo.'),
 MC('[[comparar]] ¿Cuál es la división más larga?', ['A: | «Un período | geológico.»', 'B: | «Un eón | completo.»', 'C: | «Una época | reciente.»'], 'B: | «Un eón | completo.»', 'Contiene a las otras.', 'analizar')],
'3': [
 CLA('[[esquema]] Ubicá cada caso.', ['Extinción de fondo', 'Extinción masiva'], [('una especie de rana desaparece', 0), ('se pierde un caracol de una laguna', 0), ('cae la mayoría de la vida marina', 1), ('desaparecen grupos enteros en todo el planeta', 1)], 'Por la magnitud.'),
 ORD('[[etapas]] Ordená el efecto en cadena de una gran erupción.', ['Salen ceniza y gases', 'Llega menos luz', 'Las plantas producen menos', 'Faltan alimentos'], 'Cada paso provoca el siguiente.'),
 Q('numeric', 'En un mar había 200 familias y después de una crisis quedaron 80. ¿Qué porcentaje se perdió?', {}, {'acepta': ['60', '60%']}, '120 de 200 es el 60 %.', 'aplicar'),
 MS('¿Qué pistas sirven para estudiar un impacto de asteroide?', ['Capa rica en iridio.', 'Cráter de gran tamaño.', 'Nombre de la especie más grande.', 'Color de las rocas actuales.'], ['Capa rica en iridio.', 'Cráter de gran tamaño.'], 'Son huellas del choque.', 'analizar')],
'4': [
 ORD('[[etapas]] Ordená estos hechos humanos.', ['Andar en dos piernas', 'Tallar piedras', 'Manejar el fuego', 'Cultivar la tierra'], 'Del más antiguo al más reciente.'),
 CLA('[[esquema]] Ubicá cada prueba.', ['Resto del cuerpo', 'Resto cultural'], [('hueso de cadera', 0), ('diente fósil', 0), ('punta de piedra tallada', 1), ('pintura en una cueva', 1)], 'Huesos y objetos.'),
 TAP('[[error]] Tocá la afirmación equivocada sobre nuestra historia.', ['Hubo especies humanas que convivieron.', 'Los chimpancés actuales son nuestros antepasados.', 'Homo sapiens surgió en África.'], 1, 'Compartimos un antepasado.'),
 KWIA('Explicá por qué dibujar la evolución humana como una fila de figuras puede confundir.', 'Porque sugiere que una especie se convertía en la siguiente, cuando en realidad fue un árbol con ramas y varias especies vivieron al mismo tiempo.', 'Se valora que hable de ramas o de convivencia.')],
'5': [
 escape(MC('Relámpago. ¿Cómo se llama la idea de que todo ser vivo viene de otro?', ['Biogénesis', 'Fijismo', 'Radiometría'], 'Biogénesis', 'Vida de vida.')),
 MEM('Relámpago. Uní cada palabra con su pista.', [('estrato', 'capa'), ('eón', 'larguísimo'), ('iridio', 'asteroide'), ('bipedismo', 'dos piernas')], 'Vocabulario de la misión.'),
 sopa(['ESTRATO', 'PASTEUR', 'FOSIL', 'OXIGENO', 'LINAJE', 'CRATER'], 'Encontrá seis palabras de la misión.', 'Tiempo y vida.'),
 TF('Relámpago. Las personas convivieron con los dinosaurios gigantes.', 'Falso', 'Los separan millones de años.', 'error')]}

EX9 = [
 [1, MC('Alguien deja un zapato viejo y cree que de él nacerán ratones. ¿Qué idea usa?', ['Generación espontánea', 'Biogénesis', 'Selección natural'], 'Generación espontánea', 'Vida desde lo inerte.', 'aplicar')],
 [1, UNI('Uní cada nombre con su aporte.', [('Needham', 'defendió el origen espontáneo'), ('Spallanzani', 'hirvió más y selló'), ('Oparin', 'evolución química')], 'Ideas sobre el origen.')],
 [1, FB('Una explicación que todavía se está probando se llama ___.', ['hipótesis'], 'Se puede revisar.')],
 [2, ORD('Ordená de la división más grande a la más chica.', ['Eón', 'Era', 'Período', 'Época'], 'Como cajas.')],
 [2, TF('El oxígeno del aire empezó a acumularse gracias a la fotosíntesis de bacterias.', 'Verdadero', 'La Gran Oxidación.')],
 [2, MC('En un corte sin deformar, un caracol fósil está dos capas debajo de un hueso. ¿Cuál es más antiguo?', ['El caracol', 'El hueso', 'Tienen igual edad'], 'El caracol', 'Lo de abajo se formó antes.', 'analizar')],
 [3, CLA('Clasificá cada cambio.', ['Puede causar una crisis', 'No la causa'], [('erupciones enormes', 0), ('cambio brusco del clima', 0), ('el paso de un día', 1), ('una lluvia común', 1)], 'Por la escala.')],
 [3, FB('Muchas especies nuevas surgidas de un mismo grupo forman una radiación ___.', ['adaptativa'], 'Ocupan lugares libres.')],
 [3, TF('Tras una extinción masiva vuelven las mismas especies que se habían perdido.', 'Falso', 'No regresan.')],
 [4, ORD('Ordená la historia de nuestro linaje.', ['Antepasado común', 'Australopitecos', 'Primeros Homo', 'Homo sapiens'], 'Con ramas en el camino.')],
 [4, MC('Se halla una cadera ancha y corta en un fósil. ¿Qué sugiere?', ['Que caminaba erguido', 'Que volaba', 'Que escribía'], 'Que caminaba erguido', 'Rasgo del bipedismo.', 'analizar')],
 [4, FB('Las personas de todo el mundo pertenecemos a una sola ___.', ['especie'], 'Sin razas biológicas.')]]

CAR9 = {
'1': car(['¿Qué diferencia hay entre generación espontánea y biogénesis?', 'Dibujá dos frascos con caldo hervido, uno tapado y otro abierto, e indicá qué esperás ver en cada uno.', 'Una persona hierve caldo apenas un minuto, lo tapa y a la semana está turbio. Explicá qué puede haber pasado y cómo lo comprobarías.', 'En un laboratorio se forman aminoácidos a partir de gases, sin ninguna célula. Explicá qué relación tiene con el origen de la vida y qué no demuestra.'],
   ['La primera dice que la vida surge de materia sin vida; la biogénesis, que viene de otro ser vivo.', 'Tapado: sin cambios; abierto: se enturbia por microbios que entran.', 'El hervido fue corto y quedaron microbios; se comprueba hirviendo más tiempo y comparando con un control.', 'Muestra que moléculas de la vida pueden formarse sin seres vivos, pero no que así se formó una célula.']),
'2': car(['¿Qué información dan las capas de roca?', 'Armá una línea de tiempo de una tira de papel de un metro y marcá cuatro hechos de la historia de la Tierra.', 'En una barranca hay tres capas: conchas abajo, hojas en el medio y huesos arriba. Explicá qué historia del lugar se puede proponer.', 'Una bacteria fósil tiene 3500 millones de años y un hueso humano 0,2 millones. Compará las dos edades y explicá qué muestran sobre la vida.'],
   ['El orden en que se formaron y pistas del ambiente y los seres vivos de cada momento.', 'Una tira con la formación del planeta, primeras bacterias, dinosaurios y humanos a escala aproximada.', 'Primero hubo agua con conchas, después tierra con plantas y luego animales, si las capas no se plegaron.', 'La diferencia es enorme: durante casi toda la historia hubo vida microscópica y los humanos son muy recientes.']),
'3': car(['¿Qué es una extinción masiva?', 'Hacé un diagrama de flechas que empiece en una erupción enorme y termine en la falta de alimentos.', 'En una laguna desaparecen las algas por agua turbia. Explicá qué consecuencias en cadena podrían sufrir los caracoles, los peces y las garzas.', 'Después de una gran crisis, un grupo pequeño de animales termina ocupando bosques, ríos y desiertos. Explicá qué permitió que se diversificara.'],
   ['La desaparición de gran parte de las especies en poco tiempo geológico.', 'Erupción, ceniza y gases, menos luz, menos plantas, hambre en los animales.', 'Los caracoles pierden alimento, los peces que comen caracoles bajan y las garzas se quedan sin peces.', 'Quedaron muchos lugares sin ocupar y con las generaciones surgieron especies adaptadas a cada uno.']),
'4': car(['¿Qué cambios distinguen a nuestra rama de homíninos?', 'Dibujá un árbol con un antepasado común y al menos tres ramas, y marcá cuál sigue hasta hoy.', 'Se encuentran huellas de dos pies marcadas en ceniza muy antigua, sin herramientas cerca. Explicá qué se puede afirmar y qué no.', 'Un compañero dice que si venimos de los monos no deberían quedar monos. Explicá por qué su razonamiento está equivocado.'],
   ['Caminar erguido, manos precisas, cerebro grande y una cultura muy desarrollada.', 'Un árbol con ramas que se cortan y una que llega a Homo sapiens.', 'Que quien las dejó caminaba en dos piernas; no se puede afirmar que no usara herramientas.', 'No venimos de los monos actuales: compartimos un antepasado y cada linaje siguió su propio camino.'])}

# ===== MISIÓN 10 · ESTRUCTURA ATÓMICA Y ENLACES
L10 = {}
L10['1'] = {'temas': [
 T('Llenar las capas',
   m('atomo', z=15),
   m('atomo_x'),
   ('Número atómico', 'Es la cantidad de protones del núcleo y define de qué elemento se trata cada átomo.'),
   'En un átomo neutro hay tantos electrones como protones. Para ubicarlos se llenan primero las capas cercanas al núcleo y después las externas. La primera recibe dos y la segunda hasta ocho. Los neutrones se calculan restando el número atómico al número másico.',
   ['Z son los protones.', 'Neutro: igual de electrones.', 'De adentro hacia afuera.']),
 T('Leer la tabla periódica',
   m('tabla_periodica', z=19),
   m('tabla_periodica_x'),
   ('Grupo', 'Es cada columna de la tabla periódica y reúne elementos con comportamientos químicos muy parecidos.'),
   'La tabla está ordenada por número atómico. Las filas, llamadas períodos, indican cuántas capas están ocupadas. Las columnas reúnen elementos con la misma cantidad de electrones externos en los primeros veinte, salvo el helio. Por eso quienes comparten columna suelen reaccionar de forma parecida.',
   ['Filas: capas.', 'Columnas: electrones externos.', 'Se parecen entre sí.']),
 T('Estables e inestables',
   tabla('Cuatro átomos comparados', ['Elemento', 'Electrones por capa', 'Qué tiende a hacer'], [['Litio', '2 y 1', 'ceder uno'], ['Flúor', '2 y 7', 'ganar uno'], ['Neón', '2 y 8', 'casi no reacciona'], ['Aluminio', '2, 8 y 3', 'ceder tres']], 'La última capa explica cómo se comporta cada uno.'),
   bcomp('Completá sobre las capas.', 'Los electrones de la última capa se llaman de [[valencia]] y el [[neón]] la tiene completa.', 'En la primera capa entran [[dos]] y en la segunda hasta [[ocho]].'),
   ('Gas noble', 'Es un elemento de la última columna que casi no reacciona porque su capa externa está completa.'),
   'Los gases nobles casi no forman uniones porque ya tienen su última capa llena. Los demás átomos suelen ganar, perder o compartir electrones hasta quedar parecidos a ellos. Mirando cuántos hay afuera se puede anticipar qué hará cada elemento cuando se encuentre con otro.',
   ['Última capa llena: estable.', 'Pocos afuera: ceden.', 'Casi llena: ganan.'])],
 'recuerda': [
  R('Protón', 'Es la partícula con carga positiva que se encuentra en el núcleo del átomo.', '15 en el fósforo'),
  R('Neutrón', 'Es la partícula sin carga que acompaña a los protones en el núcleo.', '16 en el fósforo'),
  R('Período', 'Es cada fila de la tabla y señala cuántas capas de electrones hay ocupadas.', 'el potasio, cuatro'),
  R('Número másico', 'Es la suma de protones y neutrones que hay en el núcleo de un átomo.', 'A = Z + n')]}
L10['2'] = {'temas': [
 T('Ceder y recibir',
   colores(('Magnesio y oxígeno', 'El magnesio {{cede dos electrones|acciones}}, el oxígeno {{los recibe|acciones}} y se forma {{óxido de magnesio|resultados}}.'), ('Potasio y flúor', 'El potasio {{cede uno|acciones}}, el flúor {{lo gana|acciones}} y queda {{fluoruro de potasio|resultados}}.'), ('Calcio y cloro', 'El calcio {{entrega dos|acciones}}, cada cloro {{toma uno|acciones}} y resulta {{cloruro de calcio|resultados}}.')),
   unir('Uní cada átomo con el ion que forma.', [('Litio', 'Li⁺'), ('Magnesio', 'Mg²⁺'), ('Flúor', 'F⁻'), ('Oxígeno', 'O²⁻')], [('Potasio', 'K⁺'), ('Calcio', 'Ca²⁺'), ('Aluminio', 'Al³⁺'), ('Azufre', 'S²⁻')]),
   ('Enlace iónico', 'Es la unión que resulta de la atracción entre iones de carga opuesta después de transferir electrones.'),
   'Cuando un metal se encuentra con un no metal, el primero suele entregar electrones y el segundo recibirlos. La cantidad que se entrega tiene que coincidir con la que se recibe. Por eso un átomo de calcio, que da dos, necesita dos de cloro para quedar equilibrado.',
   ['Metal entrega.', 'No metal recibe.', 'Las cargas se compensan.']),
 T('El átomo que quedó cargado',
   m('atomo', z=12, q=2),
   m('atomo_x'),
   ('Catión', 'Es el ion con carga positiva que se forma cuando un átomo pierde uno o más electrones.'),
   'Al perder electrones el núcleo no cambia: sigue teniendo los mismos protones, así que el elemento es el mismo. Lo que cambia es el balance de cargas. El magnesio, con doce protones y diez electrones, queda con dos cargas positivas y una última capa completa.',
   ['El núcleo no cambia.', 'Cambian los electrones.', 'Queda la carga.']),
 T('Armar la fórmula',
   marcar('Texto', ('Cloruro de calcio', '{{El calcio tiene carga dos positiva|Primer dato.}}, {{cada cloruro tiene una negativa|Segundo dato.}}, así que {{la fórmula es CaCl₂|Se compensan.}}.', 'Las cargas tienen que sumar cero.'),
          ('Óxido de litio', '{{El litio tiene una carga positiva|Primer dato.}}, {{el óxido tiene dos negativas|Segundo dato.}}, así que {{la fórmula es Li₂O|Se compensan.}}.', 'Hacen falta dos de litio.')),
   eleg('Elegí la fórmula que queda sin carga.', [('Se unen K⁺ y Br⁻.', ['KBr', 'K₂Br', 'KBr₂'], 'Una carga con una carga.'), ('Se unen Mg²⁺ y F⁻.', ['MgF₂', 'MgF', 'Mg₂F'], 'Hacen falta dos fluoruros.'), ('Se unen Al³⁺ y Cl⁻.', ['AlCl₃', 'AlCl', 'Al₃Cl'], 'Tres cloruros compensan.')]),
   ('Fórmula iónica', 'Es la escritura que indica en qué proporción se combinan los iones para que la carga total sea cero.'),
   'En un compuesto iónico los números pequeños no describen una molécula aislada sino la proporción dentro del cristal. Para encontrarlos se cuentan las cargas de cada ion y se buscan cantidades que se anulen. Se escribe primero el ion positivo y después el negativo.',
   ['Carga total cero.', 'Primero el positivo.', 'Indica proporción.'])],
 'recuerda': [
  R('Anión', 'Es el ion con carga negativa que se forma cuando un átomo gana electrones.', 'el fluoruro F⁻'),
  R('Red cristalina', 'Es el orden repetido de iones que forma un sólido con enlace iónico.', 'un cristal de sal'),
  R('Octeto', 'Es la situación de tener ocho electrones en la última capa ocupada.', 'como el neón'),
  R('Transferencia', 'Es el paso de electrones de un átomo a otro en la unión iónica.', 'del potasio al flúor')]}
L10['3'] = {'temas': [
 T('Compartir pares',
   m('enlace', i=3),
   orden('Ordená cómo se forma un enlace covalente.', ['Dos no metales se acercan', 'Cada uno aporta un electrón', 'El par queda en común', 'Los dos completan su capa'], ['Se cuentan los electrones externos', 'Se ve cuántos faltan', 'Se comparten esos pares', 'Se escribe la fórmula']),
   ('Par compartido', 'Son los dos electrones que pertenecen a la vez a los dos átomos unidos por el enlace.'),
   'En el dióxido de carbono el carbono está en el centro y tiene cuatro electrones externos. A cada oxígeno le faltan dos. Comparten dos pares con cada uno, así que se forman dos enlaces dobles. Contando los compartidos, los tres átomos quedan con ocho alrededor.',
   ['Carbono al centro.', 'Dos enlaces dobles.', 'Todos completan ocho.']),
 T('Cuántos enlaces forma cada uno',
   m('recorrido', items=[{'nombre': 'Cómo se arma el amoníaco', 'ficha': '🧪', 'est': [['Nitrógeno', '🔵', 'tiene cinco electrones externos', 'le faltan 3'], ['Primer H', '⚪', 'comparten un par', 'le faltan 2'], ['Segundo H', '⚪', 'comparten otro par', 'le falta 1'], ['Tercer H', '⚪', 'comparten el último', 'NH₃ completo']]}]),
   clas('¿Cuántos enlaces simples suele formar cada átomo?', ['Uno', 'Dos o más'], [['Hidrógeno', 0], ['Flúor', 0], ['Cloro', 0], ['Oxígeno', 1], ['Nitrógeno', 1], ['Carbono', 1]]),
   ('Valencia', 'Es la cantidad de enlaces que un átomo suele formar para completar su última capa de electrones.'),
   'Cuántos pares comparte un átomo depende de cuántos electrones le faltan. Al hidrógeno le falta uno, al oxígeno dos, al nitrógeno tres y al carbono le faltan cuatro. Con ese dato se puede anticipar la fórmula de muchas moléculas sencillas antes de dibujarlas.',
   ['H forma uno.', 'N forma tres.', 'C forma cuatro.']),
 T('Moléculas de todos los días',
   colores(('Amoníaco', 'El amoníaco tiene {{un nitrógeno|átomos}} y {{tres hidrógenos|átomos}} unidos por {{enlaces simples|enlaces}}.'), ('Oxígeno', 'El gas que respiramos tiene {{dos oxígenos|átomos}} unidos por {{un enlace doble|enlaces}}.'), ('Alcohol', 'El alcohol común tiene {{carbonos, hidrógenos y oxígeno|átomos}} unidos por {{enlaces covalentes|enlaces}}.')),
   escr('Explicá con tus palabras.', ('Dos átomos de cloro forman Cl₂. ¿Por qué comparten en lugar de pasarse un electrón?', [{'txt': 'Decís que a los dos les falta un electrón', 're': 'falta|necesita|busca'}, {'txt': 'Usás la idea de compartir', 're': 'compart'}], 'A los dos les falta un electrón y ninguno lo entrega, así que comparten un par y ambos completan ocho.')),
   ('Fórmula molecular', 'Es la escritura que indica qué átomos forman una molécula y cuántos hay de cada elemento.'),
   'Las moléculas pueden tener desde dos átomos hasta miles. En todas, los enlaces covalentes mantienen juntos a los átomos de cada una. Entre una molécula y otra las atracciones son mucho más débiles, y por eso muchas sustancias moleculares son gases o líquidos a temperatura ambiente.',
   ['Dos o miles de átomos.', 'Fuerte adentro.', 'Débil entre moléculas.'])],
 'recuerda': [
  R('Enlace simple', 'Es la unión en la que dos átomos comparten solamente un par de electrones.', 'en el cloro Cl₂'),
  R('Enlace doble', 'Es la unión en la que dos átomos comparten dos pares de electrones.', 'en el oxígeno O₂'),
  R('Amoníaco', 'Es una molécula formada por un nitrógeno unido a tres átomos de hidrógeno.', 'su fórmula NH₃'),
  R('No metal', 'Es un elemento que suele ganar o compartir electrones cuando se une con otro.', 'carbono u oxígeno')]}
L10['4'] = {'temas': [
 T('Probar si conduce',
   m('experimento', items=[ex_('¿Qué materiales dejan pasar la corriente de una pila a una lamparita?', 'Los metales encenderán la lamparita.', 'el material que cierra el circuito', 'si la lamparita enciende', 'la misma pila, cables y lamparita', ['🪙', 'moneda', 10], ['🕯️', 'cera', 0], 'brillo', 'El metal conduce y la cera no.')]),
   m('experimento_x', consigna='Reconocé las variables de cada ensayo.', items=[ex_('¿Qué sólido se derrite antes sobre la misma plancha tibia?', '', 'el sólido que se apoya', 'los segundos hasta fundir', 'la misma plancha y la misma cantidad', ['', '', 0], ['', '', 0], '', ''), ex_('¿El material de una cuchara cambia cuánto se calienta su mango?', '', 'el material de la cuchara', 'la temperatura del mango', 'el mismo agua y el mismo tiempo', ['', '', 0], ['', '', 0], '', '')]),
   ('Conductividad', 'Es la capacidad de un material para dejar pasar la corriente eléctrica o el calor a través suyo.'),
   'Para saber cómo están unidas las partículas de una sustancia conviene observar cómo se comporta. Con una pila de baja tensión, cables y una lamparita se puede probar si conduce. Estas pruebas nunca se hacen con la corriente de la pared, porque es muy peligrosa.',
   ['Se prueba con pila.', 'Nunca con el enchufe.', 'El resultado da pistas.']),
 T('Curvas de calentamiento',
   m('grafico', items=[gr('Calentar hielo hasta derretirlo y seguir', 'minutos', 'temperatura (°C)', [{'n': 'agua', 'pts': [[0, -10], [2, 0], [4, 0], [6, 0], [8, 20]]}], [], 'Mientras se funde, la temperatura queda en 0 °C.')]),
   m('grafico_x', consigna='Leé cada curva de calentamiento.', items=[gr('Calentar una parafina', 'minutos', 'temperatura (°C)', [{'n': 'parafina', 'pts': [[0, 20], [2, 55], [4, 55], [6, 70], [8, 90]]}], [], 'Se funde cerca de 55 °C.'), gr('Calentar estaño', 'minutos', 'temperatura (°C)', [{'n': 'estaño', 'pts': [[0, 150], [3, 232], [6, 232], [9, 300]]}], [], 'El tramo plano marca la fusión, a 232 °C.')]),
   ('Fusión', 'Es el cambio de estado de sólido a líquido que ocurre cuando las partículas reciben suficiente energía.'),
   'Al calentar un sólido la temperatura sube, pero cuando empieza a fundirse se mantiene un rato sin cambiar. En ese tramo la energía se usa para aflojar las uniones entre partículas. La altura del tramo plano es el punto de fusión y sirve para reconocer sustancias.',
   ['Sube la temperatura.', 'Hay un tramo plano.', 'Ese valor identifica.']),
 T('Elegir un material',
   revis(('Informe de un alumno', 'Toqué el cuarzo y es duro, así que es un metal y conduce.', [('¿La dureza alcanza para saber que es metal?', False, 'El cuarzo es duro y no es metal.'), ('¿Probó si conduce?', False, 'Lo supuso sin medir.'), ('¿Menciona más de una propiedad?', False, 'Solo la dureza.')], 'El cuarzo es duro, pero al probarlo con una pila no conduce; para saber su tipo de enlace conviene comparar varias propiedades.')),
   bcomp('Completá sobre materiales.', 'Un cable se hace de [[cobre]] porque conduce, y se cubre con [[plástico]] porque aísla.', 'Para una olla conviene un [[metal]] y para su mango un material que no transmita [[calor]].'),
   ('Aislante', 'Es el material que casi no deja pasar la corriente eléctrica o que transmite muy poco el calor.'),
   'Las propiedades que nacen del enlace deciden para qué sirve cada material. Los metales llevan la corriente por los cables, mientras los plásticos y las gomas la frenan y protegen a las personas. Al elegir se mira más de una característica: si conduce, cuánto resiste y a qué temperatura cambia.',
   ['Metales conducen.', 'Plásticos aíslan.', 'Se miran varias propiedades.'])],
 'recuerda': [
  R('Dureza', 'Es la resistencia que ofrece un material a ser rayado por otro.', 'el diamante, muchísima'),
  R('Ductilidad', 'Es la capacidad de un metal para estirarse y formar hilos sin romperse.', 'un cable de cobre'),
  R('Fragilidad', 'Es la tendencia de un material a romperse de golpe en lugar de doblarse.', 'un cristal iónico'),
  R('Red covalente', 'Es un sólido enorme en el que todos los átomos están unidos compartiendo electrones.', 'diamante o cuarzo')]}

ACT10 = {
'1': [
 Q('numeric', 'Un átomo tiene número atómico 13 y número másico 27. ¿Cuántos neutrones tiene?', {}, {'acepta': ['14']}, '27 − 13 = 14.', 'aplicar'),
 ORD('[[etapas]] Ordená cómo se completan las capas del cloro.', ['Primera capa con 2', 'Segunda capa con 8', 'Tercera capa con 7', 'Falta uno para ocho'], 'De adentro hacia afuera.'),
 UNI('[[causas]] Uní cada partícula con su carga y lugar.', [('protón', 'positivo en el núcleo'), ('neutrón', 'sin carga en el núcleo'), ('electrón', 'negativo alrededor')], 'Tres partículas.'),
 TAP('[[error]] Tocá la afirmación equivocada.', ['La primera capa admite dos electrones.', 'El número atómico cuenta neutrones.', 'Un átomo neutro iguala protones y electrones.'], 1, 'Cuenta protones.')],
'2': [
 CLA('[[esquema]] Ubicá cada ion.', ['Catión', 'Anión'], [('Na⁺', 0), ('Ca²⁺', 0), ('Cl⁻', 1), ('O²⁻', 1)], 'Según el signo.'),
 Q('numeric', 'Un ion tiene 20 protones y 18 electrones. ¿Cuál es el número de su carga positiva?', {}, {'acepta': ['2', '+2', '2+']}, '20 − 18 = 2.', 'aplicar'),
 MC('[[comparar]] ¿Qué pareja formará un compuesto iónico?', ['A: | «Potasio y | flúor.»', 'B: | «Carbono e | hidrógeno.»', 'C: | «Dos átomos | de cloro.»'], 'A: | «Potasio y | flúor.»', 'Metal con no metal.', 'analizar'),
 ORD('[[etapas]] Ordená la formación del fluoruro de potasio.', ['El potasio tiene un electrón externo', 'Lo entrega al flúor', 'Quedan dos iones', 'Se atraen en una red'], 'Transferir y atraer.')],
'3': [
 CLA('[[esquema]] Ubicá cada sustancia.', ['Covalente', 'Iónico'], [('NH₃', 0), ('O₂', 0), ('MgO', 1), ('KBr', 1)], 'Por los elementos.'),
 UNI('[[causas]] Uní cada átomo con los enlaces que suele formar.', [('hidrógeno', 'uno'), ('oxígeno', 'dos'), ('nitrógeno', 'tres'), ('carbono', 'cuatro')], 'Según lo que le falta.', 'analizar'),
 MC('Un átomo tiene seis electrones externos y se une solo con hidrógenos. ¿Cuántos necesita?', ['Dos', 'Uno', 'Seis'], 'Dos', 'Le faltan dos para ocho.', 'aplicar'),
 FB('En el dióxido de carbono hay ___ enlaces dobles.', ['dos'], 'Uno con cada oxígeno.')],
'4': [
 CLA('[[experimento]] Se prueba si distintos materiales conducen. Ubicá cada elemento.', ['Cambia', 'Se mide', 'Queda igual'], [('Material probado', 0), ('Si enciende la lamparita', 1), ('Pila usada', 2), ('Cables usados', 2)], 'Solo cambia el material.'),
 Q('numeric', '[[graficar:0,20;2,55;4,55;6,70|minutos|temperatura]] ¿A qué temperatura se funde el sólido?', {}, {'acepta': ['55', '55 °C', '55°C']}, 'Es el tramo plano.'),
 MS('¿Cuáles son propiedades típicas de un metal?', ['Conduce la corriente.', 'Se puede estirar en hilos.', 'Se rompe en granos al golpearlo.', 'Nunca brilla.'], ['Conduce la corriente.', 'Se puede estirar en hilos.'], 'Sus electrones se mueven.', 'analizar'),
 KWIA('Explicá por qué los cables son de cobre pero van cubiertos de plástico.', 'El cobre conduce porque sus electrones se mueven, y el plástico aísla y evita que la corriente toque a las personas.', 'Se valora que nombre conducir y aislar.')],
'5': [
 escape(MC('Relámpago. ¿Qué partícula del átomo tiene carga negativa?', ['Electrón', 'Protón', 'Neutrón'], 'Electrón', 'Rodea al núcleo.')),
 MEM('Relámpago. Uní cada palabra con su pista.', [('catión', 'positivo'), ('anión', 'negativo'), ('covalente', 'compartir'), ('metal', 'conduce')], 'Vocabulario de química.'),
 sopa(['ATOMO', 'NUCLEO', 'IONICO', 'METAL', 'OCTETO', 'PROTON'], 'Encontrá seis palabras de la misión.', 'Átomos y enlaces.'),
 TF('Relámpago. En un enlace covalente un átomo le regala sus protones al otro.', 'Falso', 'Se comparten electrones.', 'error')]}

EX10 = [
 [1, MC('Un átomo neutro tiene 16 protones. ¿Cuántos electrones van en su última capa?', ['Seis', 'Dos', 'Ocho'], 'Seis', '2, 8 y 6.', 'aplicar')],
 [1, FB('Los elementos de una misma columna de la tabla forman un ___.', ['grupo'], 'Se comportan parecido.')],
 [1, ORD('Ordená por número atómico, de menor a mayor.', ['Helio', 'Carbono', 'Neón', 'Potasio'], '2, 6, 10 y 19.')],
 [2, CLA('Clasificá cada átomo según lo que suele hacer.', ['Cede', 'Recibe'], [('litio', 0), ('aluminio', 0), ('flúor', 1), ('azufre', 1)], 'Metales y no metales.')],
 [2, MC('Se unen Ca²⁺ y Br⁻. ¿Cuál es la fórmula?', ['CaBr₂', 'Ca₂Br', 'CaBr₃'], 'CaBr₂', 'Dos bromuros compensan.', 'analizar')],
 [2, TF('Un catión tiene menos electrones que protones.', 'Verdadero', 'Por eso es positivo.')],
 [3, UNI('Uní cada molécula con su unión.', [('Cl₂', 'un par'), ('O₂', 'dos pares'), ('N₂', 'tres pares')], 'Simple, doble, triple.')],
 [3, MC('¿Qué fórmula tendrá la molécula de un carbono con hidrógenos?', ['CH₄', 'CH₂', 'C₄H'], 'CH₄', 'El carbono forma cuatro enlaces.', 'aplicar')],
 [3, FB('Al unirse dos no metales suelen ___ electrones.', ['compartir'], 'Enlace covalente.')],
 [4, CLA('Clasificá cada material.', ['Conduce', 'Aísla'], [('alambre de aluminio', 0), ('clavo de hierro', 0), ('goma', 1), ('madera seca', 1)], 'Por sus electrones.')],
 [4, MC('Un sólido es duro, se quiebra al golpearlo y conduce solo disuelto en agua. ¿Qué enlace tiene?', ['Iónico', 'Metálico', 'Ninguno'], 'Iónico', 'Propiedades de la red de iones.', 'analizar')],
 [4, TF('La temperatura queda casi constante mientras una sustancia pura se funde.', 'Verdadero', 'Tramo plano.')]]

CAR10 = {
'1': car(['¿Qué partículas forman un átomo y dónde está cada una?', 'Dibujá las capas de un átomo de azufre, que tiene dieciséis electrones, y señalá los de valencia.', 'Un átomo tiene 11 protones, 12 neutrones y 11 electrones. Explicá cuál es su número másico y si tiene carga.', 'El litio y el potasio tienen un solo electrón en su última capa. Explicá qué relación hay entre ese dato y que reaccionen de forma parecida.'],
   ['Protones y neutrones en el núcleo y electrones alrededor.', 'Tres capas con 2, 8 y 6 electrones; los 6 externos son de valencia.', 'Número másico 23, porque suma protones y neutrones; es neutro porque iguala protones y electrones.', 'Los dos tienen un solo electrón externo y tienden a cederlo, por eso se comportan parecido.']),
'2': car(['¿Cómo se forma un enlace iónico?', 'Representá con puntos cómo un magnesio entrega sus electrones a un oxígeno y qué carga queda en cada uno.', 'El aluminio pierde tres electrones y el flúor gana uno. Explicá cuántos átomos de flúor hacen falta y por qué.', 'Un átomo de potasio pierde un electrón y queda con 19 protones y 18 electrones. Explicá por qué sigue siendo potasio.'],
   ['Un átomo cede electrones, otro los recibe y los iones opuestos se atraen.', 'Dos electrones pasan del magnesio al oxígeno: Mg²⁺ y O²⁻.', 'Tres, porque las tres cargas positivas se compensan con tres negativas: AlF₃.', 'El elemento lo definen los protones, que no cambiaron; solo quedó con carga positiva.']),
'3': car(['¿En qué se diferencia compartir electrones de transferirlos?', 'Dibujá con puntos la molécula de flúor F₂, donde cada átomo tiene siete electrones externos.', 'El fósforo tiene cinco electrones externos y se une con hidrógenos. Explicá qué fórmula esperás y justificá tu respuesta.', 'El agua es líquida y el cuarzo es un sólido muy duro, aunque ambos tienen uniones covalentes. Compará cómo están organizados sus átomos.'],
   ['Al compartir el par pertenece a los dos; al transferir uno cede y quedan iones.', 'Dos átomos con un par en común y seis electrones propios cada uno.', 'PH₃: le faltan tres electrones, así que forma tres enlaces simples.', 'El agua forma moléculas separadas con atracciones débiles entre ellas; el cuarzo es una red unida por completo.']),
'4': car(['¿Qué propiedades ayudan a reconocer un metal?', 'Armá una ficha de tres objetos de tu casa indicando material, si conduce y para qué sirve cada uno.', 'Una sustancia blanca se funde a 80 grados y no conduce ni disuelta. Explicá qué tipo de partículas puede tener y justificá.', 'Para el mango de una sartén se proponen acero o madera. Elegí uno y justificá tu decisión comparando cómo transmiten el calor.'],
   ['Brillo, conducción de calor y corriente, y capacidad de doblarse o estirarse.', 'Tres objetos con material, predicción de conducción y uso coherente, sin probar con el enchufe.', 'Probablemente moléculas: funde bajo y no forma iones que transporten la corriente.', 'La madera, porque transmite poco el calor y protege la mano, mientras el acero se calienta rápido.'])}

guardar('contenido/naturales-2/mision-9/mision-9.json', L9, ajustes=ajustes(ACT9, EX9, CAR9, 'Nivel jefe: origen y tiempo'))
guardar('contenido/naturales-2/mision-10/mision-10.json', L10, ajustes=ajustes(ACT10, EX10, CAR10, 'Nivel jefe: átomos y enlaces'))
