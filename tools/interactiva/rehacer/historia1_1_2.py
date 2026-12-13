# -*- coding: utf-8 -*-
# Historia I (Avanzado, Año 2) · Misiones 1 y 2: lección interactiva (reemplaza al PDF), 4 actividades por nivel, 4 generales, examen y carpeta nueva.
# Escrito en sesión. La carpeta se reescribe (consignas para hacer en papel, sin referirse al PDF).
import sys, random
sys.path.insert(0, 'tools/interactiva'); from armar import *

AZ = random.Random(5312)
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
# ===== MISIÓN 1 · DEL FEUDALISMO AL MUNDO MERCANTIL
L1 = {}
L1['1'] = {'temas': [
 T('Un mundo ya frágil antes de la peste',
   causas('Europa antes de 1347', [('Varios años de lluvias arruinaron las cosechas', 'económica'), ('Había mucha población para tierras cada vez más cansadas', 'social'), ('Los reinos cobraban impuestos para sostener guerras largas', 'política')], ['Hambrunas', 'Cuerpos debilitados', 'Descontento en el campo']),
   clas('Ubicá cada hecho según su tipo.', ['Problema previo', 'Efecto de la peste'], [['Hambruna iniciada en 1315', 0], ['Guerra entre Francia e Inglaterra desde 1337', 0], ['Aldeas abandonadas por la mortandad', 1], ['Falta de brazos para la cosecha de 1349', 1]]),
   ('Crisis del siglo XIV', 'Período en que el hambre, las guerras y las epidemias golpearon juntas a la sociedad feudal europea y la obligaron a cambiar.'),
   'Cuando la peste llegó, Europa ya venía con problemas serios. Durante siglos la población había crecido y se cultivaban tierras cada vez peores. Entre 1315 y 1317 las lluvias arruinaron las cosechas y hubo hambre en el norte. Además, Francia e Inglaterra comenzaron una guerra muy larga. Muchas personas llegaron a la epidemia débiles y sin reservas.',
   ['El hambre fue anterior a la peste.', 'Las guerras agravaron la situación.', 'La crisis tuvo varias causas.']),
 T('Cómo intentó defenderse un puerto',
   reco('La cuarentena de Ragusa, 1377', 'El barco', ('Llega al puerto', '⛵', 'el barco viene de una zona con peste y todavía no puede desembarcar', 'un barco sospechoso'), ('Aislamiento', '🏝️', 'la tripulación espera apartada de la ciudad, en un islote o en un lugar cercano', 'un barco aislado'), ('Espera', '⏳', 'pasan treinta días para ver si alguien enferma', 'un barco en observación'), ('Ingreso', '🏙️', 'si nadie enfermó, las personas y las cargas pueden entrar', 'un barco autorizado')),
   orden('Ordená los pasos del control de un barco.', ['El barco llega desde una zona con peste', 'La tripulación queda apartada de la ciudad', 'Se espera para ver si aparecen enfermos', 'Las personas sanas entran al puerto']),
   ('Cuarentena', 'Medida que aísla durante un tiempo a personas o cargas para comprobar que no traen una enfermedad antes de dejarlas entrar.'),
   'Nadie sabía que la causa era una bacteria, pero muchos observaron que la enfermedad viajaba con la gente y las mercancías. En 1377 la ciudad de Ragusa, hoy Dubrovnik, obligó a los recién llegados a esperar treinta días antes de entrar. Más tarde el plazo llegó en algunos lugares a cuarenta días, y de allí viene la palabra cuarentena.',
   ['Separaba a quienes llegaban.', 'Daba tiempo para ver síntomas.', 'El nombre viene de cuarenta.']),
 T('Lo que cambió y lo que siguió',
   periodos('Europa hacia 1340', 'Europa hacia 1400', [('👩‍🌾', 'Mano de obra', 'muchos campesinos para pocas parcelas', 'pocos campesinos y muchas tierras libres', 'c'), ('🪙', 'Pagas', 'salarios bajos en el campo', 'salarios más altos para quienes trabajan', 'c'), ('🏰', 'Poder', 'los señores dominan la tierra', 'los señores siguen dominando la tierra', 'p'), ('⛪', 'Religión', 'la Iglesia ordena la vida', 'la Iglesia sigue teniendo gran peso', 'p')]),
   periodos_x('Antes de la peste', 'Después de la peste', [('👩‍🌾', 'Trabajadores', 'abundaban', 'escaseaban', 'c'), ('🌾', 'Tierras', 'casi todas ocupadas', 'muchas abandonadas', 'c'), ('👑', 'Gobierno', 'había reyes', 'seguía habiendo reyes', 'p'), ('⛪', 'Creencias', 'mayoría cristiana', 'mayoría cristiana', 'p')]),
   ('Cambio y continuidad', 'Manera de comparar dos momentos distinguiendo aquello que se transformó de aquello que se mantuvo parecido a como era antes.'),
   'La peste no destruyó el mundo feudal de un día para otro. Al morir tanta gente, quienes trabajaban la tierra pudieron negociar mejor y algunos se mudaron. Los señores intentaron mantener las viejas obligaciones con leyes que fijaban los salarios. Por eso, al comparar antes y después, conviene mirar a la vez lo que cambió y lo que continuó.',
   ['Faltaron trabajadores.', 'Subieron muchas pagas.', 'El poder señorial no desapareció.'])],
 'recuerda': [
  R('Peste negra', 'Epidemia que desde 1347 recorrió Europa y provocó la muerte de al menos un tercio de su población.', 'Los barcos de Sicilia.'),
  R('Hambruna', 'Es la falta grave y prolongada de alimentos que afecta a gran parte de una población entera.', 'Las cosechas perdidas de 1315.'),
  R('Cuarentena', 'Aislamiento por un tiempo para comprobar que alguien no trae una enfermedad antes de dejarlo entrar.', 'La espera impuesta en Ragusa.'),
  R('Salario', 'Es la paga que recibe una persona a cambio del trabajo que hace para otra.', 'La paga de un jornalero.')]}
L1['2'] = {'temas': [
 T('Protestas en distintos lugares',
   tabla('Dos reclamos del final de la Edad Media', ['Levantamiento', 'Quiénes', 'Qué pedían'], [['Los ciompi, Florencia, 1378', 'trabajadores de la lana', 'tener gremio y voz en el gobierno'], ['Los remensas, Cataluña, siglo XV', 'campesinos atados a la tierra', 'liberarse de pagos para irse']], 'Cambian el lugar y el grupo, pero en los dos casos se discutían cargas y derechos.'),
   unir('Uní cada concepto con su significado.', [('revuelta', 'levantamiento contra una autoridad'), ('gremio', 'asociación de un mismo oficio'), ('remensa', 'pago para dejar la tierra'), ('impuesto', 'pago obligatorio al poder')]),
   ('Revuelta', 'Levantamiento de un grupo que protesta, a veces con violencia, contra una autoridad o contra cargas que considera injustas.'),
   'Las protestas no ocurrieron solo en el campo. En Florencia, los obreros de la lana conocidos como ciompi reclamaron formar su propio gremio y participar del gobierno. En Cataluña, los campesinos de remensa pelearon durante años para poder dejar la tierra sin pagar un rescate, algo que se les reconoció en 1486. Muchos de esos levantamientos terminaron reprimidos por la fuerza.',
   ['Hubo protestas rurales y urbanas.', 'Se discutían cargas y derechos.', 'La represión fue frecuente.']),
 T('Quién mandaba en el mundo feudal',
   m('piramide_social', sociedad='feudal'),
   eleg('Elegí el grupo que corresponde a cada situación.', [('Debe entregar parte de su cosecha y trabajar las tierras de otro.', ['Campesino', 'Noble', 'Rey'], 'Trabaja y paga tributos.'), ('Tiene tierras a su cargo y guerrea a caballo cuando lo llaman.', ['Noble', 'Siervo', 'Jornalero'], 'Es dueño de tierras.'), ('Encabeza el reino, aunque necesita el apoyo de los grandes señores.', ['Rey', 'Artesano', 'Siervo'], 'Gobierna con apoyo de la nobleza.')]),
   ('Feudalismo', 'Forma de organización en la que la tierra y el poder se repartían entre señores, mientras los campesinos trabajaban y pagaban cargas.'),
   'Para entender las revueltas hay que mirar cómo estaba ordenada la sociedad. Pocos tenían tierras, armas y poder para juzgar; la gran mayoría trabajaba el campo. El lugar de cada persona dependía sobre todo de la familia en la que había nacido. Cuando faltaron brazos, los de abajo tuvieron más fuerza para discutir ese orden.',
   ['La tierra era la base del poder.', 'El nacimiento pesaba mucho.', 'Los campesinos sostenían al resto.']),
 T('La ciudad y sus gremios',
   marcar('Las partes de una regla', ('El gremio de tintoreros', '{{Solo los maestros admitidos|quién puede}} podrán teñir paños en la ciudad, {{usando colores aprobados|qué se exige}}, {{bajo pena de multa|qué pasa si no}}.', 'Las reglas protegían la calidad y también limitaban la competencia.'), ('La carta de la villa', '{{Los vecinos de la villa|a quiénes}} elegirán a sus autoridades y {{pagarán un tributo fijo al señor|a cambio de qué}}.', 'Muchas ciudades compraron o pelearon parte de su gobierno.')),
   mx('Tocá las tareas que sí correspondían a un gremio.', '[[Controlar la calidad de los productos|1]] [[Decidir quién podía ejercer el oficio|1]] [[Coronar a los reyes|0]] [[Ayudar a familias de sus miembros|1]] [[Dirigir ejércitos en guerras lejanas|0]]'),
   ('Gremio', 'Asociación de personas de un mismo oficio que fijaba reglas de trabajo, precios y calidad, y cuidaba a sus miembros.'),
   'Las ciudades crecieron con el comercio y atrajeron a gente del campo. Allí los oficios se organizaban en gremios, donde había maestros, oficiales y aprendices. Un aprendiz podía pasar años formándose antes de abrir su taller. Los gremios defendían a sus miembros, pero también dejaban afuera a quienes no eran admitidos, como muchos trabajadores sin especialidad.',
   ['Organizaban cada oficio.', 'Cuidaban la calidad.', 'No admitían a cualquiera.'])],
 'recuerda': [
  R('Siervo', 'Campesino que no podía abandonar la tierra de su señor y le debía trabajo y pagos.', 'Un remensa catalán.'),
  R('Revuelta', 'Levantamiento de un grupo que protesta contra una autoridad o contra cargas que considera injustas.', 'Los ciompi de Florencia.'),
  R('Gremio', 'Asociación de un mismo oficio que fijaba reglas de trabajo y cuidaba a sus miembros.', 'Los tintoreros de una ciudad.'),
  R('Burgo', 'Barrio o ciudad donde vivían comerciantes y artesanos, fuera del trabajo directo de la tierra.', 'Un mercado junto a las murallas.')]}
L1['3'] = {'temas': [
 T('El viaje de un rollo de seda',
   reco('De China a una sastrería de Europa', 'La seda', ('Taller en China', '🐛', 'se crían gusanos y se teje la tela', 'tela recién tejida'), ('Caravana', '🐫', 'los camellos la llevan por desiertos y oasis de Asia Central', 'carga de caravana'), ('Puerto del mar Negro', '⚓', 'un comerciante la compra y la embarca', 'carga de barco'), ('Génova', '🧵', 'se vende a sastres y a familias ricas', 'un lujo en la ciudad')),
   orden('Ordená el camino de una carga de seda hacia Europa.', ['Se teje en un taller de China', 'Cruza Asia en caravanas de camellos', 'Se embarca en un puerto del mar Negro', 'Se vende en una ciudad italiana']),
   ('Intermediario', 'Persona o grupo que compra un producto a unos y se lo vende a otros, quedándose con una ganancia en el paso.'),
   'Casi ningún comerciante recorría todo el camino. La carga cambiaba de dueño en mercados y oasis, y cada intermediario sumaba su ganancia y los impuestos del lugar. Los tramos podían ser peligrosos por el clima, los ladrones o las guerras. Por eso la seda que llegaba a Italia costaba mucho más que en su lugar de origen.',
   ['La carga pasaba de mano en mano.', 'Cada paso encarecía el producto.', 'Había caminos de tierra y mar.']),
 T('Por qué se enriqueció Venecia',
   causas('El auge de Venecia', [('Su ubicación sobre el Adriático la acercaba al Mediterráneo oriental', 'social'), ('El gobierno protegía sus barcos con flotas armadas', 'política'), ('Las familias de mercaderes invertían juntas en cada viaje', 'económica'), ('Sus astilleros permitían construir naves en serie', 'tecnológica')], ['Control de rutas', 'Palacios y arte', 'Rivalidad con Génova']),
   bcomp('Completá con la palabra que corresponde.', 'Los barcos comerciales de Venecia viajaban protegidos por [[flotas]] armadas.', 'La gran rival marítima de Venecia era la ciudad de [[Génova]].', 'En el norte, las ciudades comerciantes se unieron en la [[Hansa]].'),
   ('República mercantil', 'Ciudad que se gobernaba a sí misma, sin rey propio, y cuyo poder venía sobre todo del comercio de sus familias ricas.'),
   'Venecia no tenía grandes campos, así que miró hacia el mar. Compraba especias y telas en el Mediterráneo oriental y las revendía en Europa. Su gobierno estaba en manos de familias comerciantes, que cuidaban las rutas como asunto de Estado. Con esas ganancias levantó palacios, encargó obras de arte y sostuvo una flota temida.',
   ['Vivía del comercio marítimo.', 'Gobernaban familias mercaderes.', 'Competía con Génova.']),
 T('Viajes y hechos para ubicar',
   linea(('Marco Polo parte hacia Asia', 1271, '🧭'), ('Regresa a Venecia', 1295, '🏠'), ('La peste llega a Sicilia', 1347, '🐀'), ('Los otomanos toman Constantinopla', 1453, '🏰')),
   eleg('Elegí la opción correcta en cada caso.', [('Marco Polo volvió en 1295. ¿A qué siglo corresponde ese año?', ['XIII', 'XII', 'XIV'], 'Los años 1201 a 1300 forman el siglo XIII.'), ('Constantinopla cayó en 1453. ¿Qué buscaron después muchos comerciantes?', ['Otros caminos hacia Oriente', 'Dejar de comerciar', 'Cerrar sus puertos'], 'El comercio buscó rutas nuevas.'), ('Entre la partida de Marco Polo y su regreso pasaron:', ['24 años', '14 años', '40 años'], 'Restá 1271 a 1295.')]),
   ('Ruta comercial', 'Camino de tierra o de mar por el que circulan con frecuencia mercancías, personas e ideas entre regiones alejadas entre sí.'),
   'Las rutas comerciales no eran fijas ni permanentes. Cambiaban según las guerras, los impuestos y los gobiernos de cada zona. Cuando los otomanos tomaron Constantinopla en 1453, el paso hacia Oriente quedó bajo otro poder y el comercio se encareció para muchos europeos. Ese fue uno de los motivos que impulsó la búsqueda de caminos por el océano.',
   ['Cambiaban con la política.', 'Unían regiones lejanas.', 'Movían productos e ideas.'])],
 'recuerda': [
  R('Ruta de la seda', 'Red de caminos que unía China con el Mediterráneo y por la que circulaban productos e ideas.', 'Caravanas de Asia Central.'),
  R('Especias', 'Productos vegetales muy apreciados para dar sabor y conservar comidas, traídos de Asia a gran precio.', 'La pimienta y la canela.'),
  R('Intermediario', 'Quien compra a unos y vende a otros, quedándose con una ganancia en cada paso.', 'Un mercader del mar Negro.'),
  R('Hansa', 'Unión de ciudades del norte de Europa que comerciaban y se protegían entre ellas.', 'Lübeck y sus socias.')]}
L1['4'] = {'temas': [
 T('Dos maneras de tener poder',
   periodos('Mundo feudal', 'Mundo mercantil', [('🌾', 'Riqueza', 'sobre todo tierras', 'también dinero, barcos y talleres', 'c'), ('🪙', 'Pagos', 'muchos en especie o trabajo', 'cada vez más en moneda', 'c'), ('🏘️', 'Vida urbana', 'ciudades pequeñas', 'ciudades más grandes e influyentes', 'c'), ('👑', 'Jerarquías', 'sociedad desigual', 'sociedad todavía desigual', 'p')]),
   clas('Ubicá cada rasgo en el grupo que corresponde.', ['Señor feudal', 'Mercader'], [['Cobra cargas a quienes viven en sus tierras', 0], ['Invierte en un cargamento que viaja por mar', 1], ['Encabeza hombres armados de su señorío', 0], ['Lleva libros de cuentas de sus ventas', 1]]),
   ('Economía mercantil', 'Forma de producir e intercambiar en la que el comercio y el dinero tienen cada vez más peso en la vida de las personas.'),
   'El mundo feudal no desapareció de golpe. Durante mucho tiempo convivieron señores que vivían de sus tierras con mercaderes que vivían de comprar y vender. Algunos nobles se casaron con hijas de familias ricas y algunos burgueses compraron tierras y títulos. Poco a poco el dinero abrió caminos que antes dependían casi solo del nacimiento.',
   ['Creció el uso de moneda.', 'La burguesía ganó influencia.', 'Lo viejo y lo nuevo convivieron.']),
 T('Pagar a distancia',
   reco('Un pago entre Génova y Brujas', 'El pago', ('Depósito', '🪙', 'el mercader entrega monedas a un banquero en Génova', 'monedas entregadas'), ('Documento', '📜', 'el banquero escribe una orden de pago para su socio', 'una orden escrita'), ('Viaje', '🚶', 'el papel viaja sin que las monedas se muevan', 'un papel en camino'), ('Cobro', '💰', 'en Brujas el socio paga en moneda local', 'dinero cobrado')),
   bcomp('Completá el mecanismo del pago.', 'El documento que ordenaba pagar en otra ciudad se llamaba letra de [[cambio]].', 'Quien guardaba, prestaba y cambiaba monedas era el [[banquero]].', 'Así se evitaba viajar cargando [[monedas]] por caminos peligrosos.'),
   ('Letra de cambio', 'Documento por el que una persona ordenaba que se pagara cierta suma en otra ciudad, sin trasladar las monedas.'),
   'Viajar con bolsas de oro era arriesgado y cada región usaba monedas distintas. Los banqueros italianos resolvieron el problema con documentos que sus socios reconocían en otras plazas. Además cambiaban moneda y prestaban a comerciantes y reyes. Como la Iglesia condenaba cobrar interés, muchas veces la ganancia se escondía en el cambio de una moneda a otra.',
   ['Evitaba transportar metal.', 'Se basaba en la confianza.', 'Daba ganancias al banquero.']),
 T('Herramientas de los negocios',
   linea(('Galeras genovesas llegan a Flandes', 1277, '⛵'), ('Venecia acuña su ducado de oro', 1284, '🪙'), ('Cuentas por partida doble en Génova', 1340, '📒'), ('Se funda el Banco de San Jorge', 1407, '🏦')),
   eleg('Elegí la herramienta que sirve en cada situación.', [('Un comerciante quiere saber cuánto le deben y cuánto debe él.', ['Llevar libros de cuentas', 'Acuñar una moneda propia', 'Pedir un feudo'], 'Las cuentas ordenan deudas y cobros.'), ('Varias familias quieren repartir el riesgo de un viaje.', ['Formar una compañía entre socios', 'Viajar sin barcos', 'Vender la ciudad'], 'Entre socios se comparten pérdidas y ganancias.'), ('Un mercader recibe monedas de muchos lugares distintos.', ['Acudir a un cambista', 'Tirarlas', 'Pagar con trigo'], 'El cambista compara y cambia monedas.')]),
   ('Compañía comercial', 'Sociedad en la que varias personas juntan dinero para un negocio y luego reparten entre ellas las ganancias y las pérdidas.'),
   'Los mercaderes crearon instrumentos para manejar negocios cada vez más grandes. Anotaban ingresos y gastos con orden, aseguraban cargamentos y formaban compañías con socios. Las monedas de oro de algunas ciudades eran aceptadas en muchos lugares. Estas novedades permitieron comerciar más lejos, aunque una mala noticia podía arruinar a una familia entera.',
   ['Libros de cuentas ordenados.', 'Socios que comparten riesgos.', 'Monedas reconocidas lejos.'])],
 'recuerda': [
  R('Burguesía', 'Grupo de habitantes de las ciudades dedicado al comercio, a la banca y a los oficios.', 'Un banquero genovés.'),
  R('Letra de cambio', 'Documento que ordenaba pagar una suma en otra ciudad sin trasladar las monedas.', 'Un pago en Brujas.'),
  R('Partida doble', 'Forma de registrar cada operación dos veces para controlar de dónde sale y adónde va el dinero.', 'Los libros de Génova.'),
  R('Compañía', 'Sociedad de varias personas que juntan dinero y comparten las ganancias y las pérdidas.', 'Socios de un cargamento.')]}

ACT1 = {
'1': [
 CLA('[[esquema]] Clasificá cada causa de la crisis en una aldea de 1320.', ['Natural', 'Humana'], [('Tres veranos de lluvias pudren el trigo', 0), ('El señor exige un impuesto extra para la guerra', 1), ('Una helada tardía quema los brotes', 0), ('Los soldados saquean los graneros', 1)], 'Algunas dependen del clima y otras de decisiones de personas.'),
 MC('[[comparar]] Dos cronistas explican la mortandad. ¿Quién reúne más causas?', ['A: | «Murieron solo por | un aire malo.»', 'B: | «La peste halló gente | débil por el hambre.»', 'C: | «Fue la guerra | y nada más.»'], 'B: | «La peste halló gente | débil por el hambre.»', 'Relaciona la enfermedad con los problemas anteriores.', 'analizar'),
 FB('Una ciudad aísla a los viajeros antes de dejarlos pasar: está aplicando una ___.', ['cuarentena'], 'Se aísla para observar.'),
 KWIA('Un señor ve que quedan pocos campesinos y muchas parcelas vacías. Explicá por qué los campesinos pueden exigir mejores condiciones.', 'Como hay pocos trabajadores y mucha tierra, los señores los necesitan; pueden pedir mejor paga, menos cargas o irse a otro lugar.', 'Se valora que relacione la escasez de trabajadores con la posibilidad de negociar.')],
'2': [
 ORD('[[etapas]] Ordená cómo pudo gestarse un levantamiento en una comarca.', ['La epidemia deja menos trabajadores', 'Los campesinos piden mejor paga', 'El rey prohíbe subir los salarios', 'Los campesinos se niegan y se levantan'], 'Cada paso provoca el siguiente.'),
 UNI('[[causas]] Uní cada decisión de un señor con la reacción más probable.', [('Sube las cargas de la cosecha', 'Los campesinos protestan'), ('Impide que se muden', 'Algunos huyen de noche a la ciudad'), ('Ofrece arrendar tierras vacías', 'Llegan familias a cultivarlas')], 'Cada medida genera una respuesta distinta.'),
 MC('Un joven quiere ser zapatero en una ciudad con gremio. ¿Qué camino debe seguir?', ['Entrar como aprendiz de un maestro', 'Abrir su taller sin avisar', 'Pedirle un título al señor feudal'], 'Entrar como aprendiz de un maestro', 'El oficio se aprendía y se autorizaba dentro del gremio.'),
 TF('En una ciudad con gremios, cualquier recién llegado podía vender pan sin pedir permiso.', 'Falso', 'El gremio decidía quién podía ejercer.')],
'3': [
 TAP('[[error]] Tocá la anotación equivocada de un cuaderno sobre las rutas.', ['La seda cambiaba de dueño varias veces antes de llegar.', 'Un mismo camellero la llevaba desde China hasta Londres.', 'Parte del viaje se hacía por mar.'], 1, 'Nadie hacía todo el recorrido: había intermediarios.'),
 CLA('[[esquema]] Separá lo que viajaba hacia Europa de lo que viajaba hacia Oriente.', ['Hacia Europa', 'Hacia Oriente'], [('canela', 0), ('paños de lana', 1), ('porcelana', 0), ('monedas de plata', 1)], 'Europa compraba lujos y pagaba con paños y metales.'),
 MC('Una bolsa de clavo de olor vale poco en Asia y muchísimo en Flandes. ¿Qué lo explica?', ['Los intermediarios, impuestos y riesgos del viaje', 'Que en Flandes crecía peor', 'Que nadie quería comprarla'], 'Los intermediarios, impuestos y riesgos del viaje', 'Cada tramo sumaba costos.', 'analizar'),
 FB('La unión de ciudades que dominaba el comercio del mar Báltico era la ___.', ['Hansa'], 'Reunía puertos del norte.')],
'4': [
 MC('[[comparar]] ¿Qué familia representa mejor a la nueva burguesía?', ['A: | «Vive de las cargas | de sus campesinos.»', 'B: | «Presta dinero y | tiene talleres.»', 'C: | «Cultiva su parcela | para comer.»'], 'B: | «Presta dinero y | tiene talleres.»', 'Su riqueza viene de los negocios urbanos.'),
 UNI('[[causas]] Uní cada problema de un mercader con la solución.', [('Teme que lo asalten en el camino', 'Usar una letra de cambio'), ('No recuerda quién le debe', 'Anotar en un libro de cuentas'), ('No le alcanza para armar un barco', 'Asociarse con otros inversores')], 'Cada herramienta resuelve un problema.'),
 ORD('[[etapas]] Ordená el pago de unos paños sin mover monedas.', ['El comprador deposita dinero en su ciudad', 'El banquero redacta la orden de pago', 'El documento llega a la otra ciudad', 'El vendedor cobra en moneda local'], 'El papel viaja y el dinero queda.'),
 KWIA('Una alumna dice que con el comercio el feudalismo terminó de un día para otro. Corregí la idea y dá un ejemplo.', 'Fue un cambio lento: convivieron señores que vivían de la tierra con mercaderes y banqueros; la tierra siguió siendo importante durante mucho tiempo.', 'Se valora que hable de un proceso gradual y dé un ejemplo de convivencia.')],
'5': [
 escape(MC('Relámpago. ¿Qué grupo creció en las ciudades con el comercio?', ['La burguesía', 'La servidumbre', 'La caballería'], 'La burguesía', 'Vivía de negocios y oficios.')),
 MEM('Relámpago. Uní cada ciudad o grupo con lo que lo identifica.', [('Venecia', 'barcos y especias'), ('Florencia', 'lana y bancos'), ('Ragusa', 'cuarentena'), ('Hansa', 'mar Báltico')], 'Cada lugar tuvo su sello.'),
 sopa(['PESTE', 'GREMIO', 'SIERVO', 'SEDA', 'BANCO', 'PUERTO'], 'Encontrá seis palabras de la misión.', 'Crisis y comercio.'),
 TF('Relámpago. La peste fue el único problema que tuvo Europa en el siglo XIV.', 'Falso', 'También hubo hambre y guerras.', 'error')]}

EX1 = [
 [1, MC('Un registro de 1316 anota cosechas perdidas y graneros vacíos. ¿Qué problema muestra?', ['Hambruna', 'Cuarentena', 'Conquista'], 'Hambruna', 'Faltaban alimentos antes de la peste.')],
 [1, CLA('Ubicá cada hecho respecto de la llegada de la peste en 1347.', ['Antes', 'Después'], [('La gran hambruna del norte', 0), ('Salarios rurales en alza', 1), ('Inicio de la guerra entre Francia e Inglaterra', 0), ('Aldeas vacías por la mortandad', 1)], 'El orden ayuda a distinguir causas y efectos.')],
 [1, FB('Lo que se mantiene parecido entre dos momentos se llama ___ y lo que se transforma es el cambio.', ['continuidad'], 'Toda comparación mira ambas cosas.')],
 [2, UNI('Uní cada grupo con su reclamo o función.', [('ciompi', 'gremio propio y voz en el gobierno'), ('remensas', 'irse sin pagar rescate'), ('maestros de gremio', 'controlar el oficio')], 'Cada grupo defendía algo distinto.')],
 [2, MC('Un campesino no puede dejar la tierra sin autorización y debe parte de su cosecha. ¿Qué es?', ['Siervo', 'Burgués', 'Cambista'], 'Siervo', 'Está atado a la tierra del señor.')],
 [2, TF('Las revueltas del final de la Edad Media ocurrieron únicamente en el campo.', 'Falso', 'También se levantaron trabajadores urbanos.')],
 [3, ORD('Ordená el viaje de la pimienta hasta una mesa europea.', ['Se cosecha en la India', 'Se embarca hacia Arabia y Egipto', 'La compra un mercader veneciano', 'Se vende en una feria de Europa'], 'Pasaba por varias manos.')],
 [3, SA('¿Qué ciudad tomada por los otomanos en 1453 era paso clave entre Europa y Asia?', ['Constantinopla', 'constantinopla'], 'Controlaba el paso hacia Oriente.')],
 [3, MC('¿Cuál de estas cosas llegó a Europa por los contactos comerciales con Asia?', ['El papel', 'La papa', 'El tomate'], 'El papel', 'La papa y el tomate llegaron después desde América.')],
 [4, UNI('Uní cada herramienta con su utilidad.', [('letra de cambio', 'pagar lejos'), ('libro de cuentas', 'registrar deudas'), ('compañía', 'compartir riesgos')], 'Cada una resolvió un problema.')],
 [4, FB('El grupo urbano dedicado al comercio y a la banca se conoce como ___.', ['burguesía'], 'Creció con las ciudades.')],
 [4, CLA('Separá las fuentes de riqueza.', ['Feudal', 'Mercantil'], [('cargas de los campesinos', 0), ('venta de paños lejanos', 1), ('posesión de un señorío', 0), ('préstamos a un rey', 1)], 'Una se basa en la tierra y otra en el dinero.')]]

CAR1 = {
'1': car(['¿Qué fue la peste negra y en qué siglo golpeó a Europa?', 'En una aldea de cien habitantes muere un tercio durante la peste. Calculá cuántos quedan y anotá dos efectos en el trabajo.', 'Una cronista escribe que el hambre de 1315 no tuvo relación con la mortandad de 1348. Evaluá su idea y justificá tu respuesta.', 'Antes de la peste, Juan cobraba poco porque sobraban brazos; en 1350 tres señores quieren contratarlo y le ofrecen más. Explicá por qué cambió su situación.'],
   ['Fue una epidemia que recorrió Europa en el siglo XIV y mató al menos a un tercio.', 'Quedan unas sesenta y siete personas; faltan brazos y algunas tierras quedan sin cultivar.', 'No es correcta: el hambre debilitó a muchas personas antes de la epidemia.', 'Murieron muchos trabajadores, escaseó la mano de obra y los señores compitieron ofreciendo mejor paga.']),
'2': car(['¿Qué era un gremio y qué tareas cumplía en una ciudad medieval?', 'Inventá una regla para un gremio de carpinteros que cuide la calidad de las mesas y explicá a quién protege.', 'Los remensas pagaban para irse de la tierra y los ciompi no tenían gremio. Compará sus reclamos y señalá una semejanza.', 'Un rey prohíbe subir salarios cuando faltan trabajadores, y meses después estalla una protesta. Explicá por qué esa ley pudo provocar el conflicto.'],
   ['Era una asociación de un oficio que fijaba reglas, controlaba la calidad y cuidaba a sus miembros.', 'Por ejemplo, usar madera seca; protege al comprador y el buen nombre de los carpinteros.', 'Unos querían libertad para irse y otros participación; ambos discutían derechos que les negaban.', 'La ley frenaba la mejora que los trabajadores podían conseguir y eso aumentó el enojo.']),
'3': car(['¿Qué era la Ruta de la seda y qué regiones conectaba?', 'Dibujá un recorrido de la canela desde Asia hasta Italia y marcá tres lugares donde cambia de dueño.', 'Un mercader vende una tela al triple de lo que se pagó en Asia. Explicá qué costos y ganancias pueden sumar ese precio.', 'Venecia tiene poca tierra para sembrar, pero muchos barcos, astilleros y familias que invierten juntas. Explicá por qué pudo volverse rica.'],
   ['Era una red de caminos de tierra y mar que unía China con el Mediterráneo.', 'Por ejemplo: un puerto de la India, un mercado de Egipto y un puerto de Venecia.', 'El transporte, los impuestos, los riesgos y la ganancia de cada intermediario del camino.', 'Aprovechó el mar: con barcos propios e inversiones compartidas controló el comercio y revendió con ganancia.']),
'4': car(['¿Qué actividades realizaba la burguesía en las ciudades?', 'Una mercadera debe pagar lana en otra ciudad. Escribí los pasos para hacerlo con una letra de cambio.', 'Compará a un señor que vive de sus campesinos con un banquero que presta a reyes, y decí en qué se necesitan.', 'Una familia de tintoreros enriquecida compra tierras y casa a su hija con un noble. Explicá qué muestra ese caso sobre lo viejo y lo nuevo.'],
   ['Comerciaban, prestaban y cambiaban dinero, y dirigían o trabajaban en talleres.', 'Deposita el dinero, recibe la orden escrita, la envía y el vendedor cobra allá.', 'El señor tiene tierras y el banquero dinero; el noble necesita préstamos y el banquero protección.', 'Muestra que convivían: el dinero daba ascenso, pero la tierra y los títulos seguían dando prestigio.'])}

# ===== MISIÓN 2 · HUMANISMO Y RENACIMIENTO
L2 = {}
L2['1'] = {'temas': [
 T('Otra forma de mirar al ser humano',
   periodos('Escuela medieval', 'Escuela humanista', [('📚', 'Textos', 'comentarios de autoridades reconocidas', 'autores antiguos leídos en sus lenguas', 'c'), ('🗣️', 'Metas', 'formar sobre todo para la teología y las leyes', 'formar también para hablar y participar', 'c'), ('✝️', 'Fe', 'el cristianismo está presente', 'el cristianismo sigue presente', 'p'), ('👦', 'Alumnos', 'estudian pocos', 'siguen estudiando pocos', 'p')]),
   clas('Ubicá cada actitud.', ['Propia del humanista', 'Ajena al humanista'], [['Comparar dos copias antes de citar', 0], ['Repetir una frase sin saber de quién es', 1], ['Estudiar griego para leer el original', 0], ['Prohibir las preguntas sobre un texto', 1]]),
   ('Humanismo', 'Movimiento intelectual que desde Italia revalorizó las capacidades humanas y el estudio directo de los autores griegos y romanos.'),
   'Los humanistas creían que la educación podía mejorar a las personas. No dejaron de ser, en su mayoría, creyentes, pero dieron más lugar a preguntas sobre la vida en este mundo: cómo hablar bien, gobernar y actuar con virtud. Para eso leyeron a autores antiguos y discutieron la forma en que hasta entonces se los había interpretado.',
   ['Valoraban la educación.', 'Leían a los antiguos.', 'Se preguntaban por la vida presente.']),
 T('Rescatar un libro perdido',
   reco('Un hallazgo de 1416', 'El texto', ('Biblioteca olvidada', '🕯️', 'Poggio Bracciolini revisa libros en el monasterio de San Galo', 'una obra olvidada'), ('Hallazgo', '🔎', 'encuentra completa la obra de Quintiliano sobre la enseñanza', 'una obra hallada'), ('Copia', '✒️', 'lo transcribe a mano para poder compartirlo', 'una copia nueva'), ('Circulación', '📨', 'otros estudiosos lo copian y lo comentan', 'un texto leído')),
   orden('Ordená el rescate de un texto antiguo.', ['Se busca en bibliotecas de monasterios', 'Se encuentra un manuscrito completo', 'Se copia con cuidado a mano', 'Se comparte y se discute con colegas']),
   ('Manuscrito', 'Libro o documento escrito a mano, que puede conservar errores o cambios introducidos por quienes lo fueron copiando.'),
   'Muchas obras antiguas sobrevivieron porque en los monasterios medievales se las había copiado. Los humanistas viajaron a buscar esos ejemplares y celebraban cada hallazgo. Como cada copia podía traer errores, comparaban varias para acercarse al texto original. Esa paciencia para revisar las fuentes es una de sus grandes herencias para quienes hoy estudian historia.',
   ['Los monasterios conservaron copias.', 'Se buscaron textos perdidos.', 'Se comparaban versiones.']),
 T('Maestros y propuestas',
   tabla('Tres humanistas y la educación', ['Quién', 'Qué hizo', 'Idea'], [['Leonardo Bruni', 'escribió una historia de Florencia', 'aprender del pasado para la ciudad'], ['Vittorino da Feltre', 'dirigió una escuela en Mantua', 'unir estudio, juego y cuidado del cuerpo'], ['Luis Vives', 'escribió sobre cómo enseñar', 'observar cómo aprende cada alumno']], 'Cada uno puso el saber al servicio de la formación de las personas.'),
   unir('Uní cada autor con su aporte.', [('Bruni', 'historia de Florencia'), ('Vittorino', 'escuela en Mantua'), ('Vives', 'escritos sobre enseñanza'), ('Quintiliano', 'obra antigua rescatada')]),
   ('Studia humanitatis', 'Plan de estudios que reunía gramática, retórica, historia, poesía y moral para formar personas capaces de expresarse y actuar bien.'),
   'El humanismo fue también un proyecto educativo. Proponía una formación amplia, con lengua, historia y reflexión sobre la conducta, además de ejercicio físico en algunas escuelas. Vittorino recibía tanto a hijos de la nobleza como a algunos alumnos pobres. Sin embargo, la mayoría de la población no tenía acceso a ese tipo de estudios.',
   ['Formación amplia.', 'Lengua e historia al centro.', 'Acceso todavía limitado.'])],
 'recuerda': [
  R('Humanismo', 'Movimiento que revalorizó las capacidades humanas y el estudio de los autores griegos y romanos.', 'Las lecturas de Petrarca.'),
  R('Manuscrito', 'Texto escrito a mano que puede conservar errores de quienes lo copiaron antes.', 'El hallazgo de San Galo.'),
  R('Retórica', 'Arte de ordenar las ideas y expresarlas bien para convencer a quienes escuchan o leen.', 'Un discurso ante la ciudad.'),
  R('Fuente original', 'Es el texto en su lengua y versión más cercana a lo que escribió su autor.', 'Un autor leído en griego.')]}
L2['2'] = {'temas': [
 T('Por qué floreció en Italia',
   causas('Arte en Italia', [('Las ciudades comerciantes reunían grandes fortunas', 'económica'), ('Gobiernos y familias competían por lucirse con obras', 'política'), ('Las ruinas romanas estaban a la vista como modelo', 'social'), ('Los artistas experimentaban con nuevas técnicas de pintura', 'tecnológica')], ['Encargos de obras', 'Artistas reconocidos', 'Ciudades transformadas']),
   eleg('Elegí la mejor explicación.', [('Una familia de banqueros paga un fresco enorme en una capilla.', ['Busca prestigio y mostrar su poder', 'Quiere que nadie la conozca', 'Cobra entrada como en un cine'], 'El mecenazgo daba fama.'), ('Un escultor mide estatuas romanas antes de tallar.', ['Toma a los antiguos como modelo', 'Quiere romperlas', 'No sabe usar el cincel'], 'La Antigüedad era referencia.'), ('Dos ciudades compiten por contratar al mismo pintor.', ['El talento daba prestigio a quien lo tenía', 'Los pintores eran siervos', 'El arte no le importaba a nadie'], 'Los artistas ganaron fama.')]),
   ('Mecenas', 'Persona o institución que paga y protege a artistas o estudiosos, y que a cambio suele ganar prestigio e influencia.'),
   'En las ciudades italianas había dinero del comercio y de la banca, y muchas familias querían mostrar su importancia. Encargaban para eso grandes palacios, retratos y capillas. Los gobiernos y los papas hacían lo mismo. Los artistas trabajaban por contrato, muchas veces con indicaciones precisas sobre el tema, los materiales y el plazo, y algunos alcanzaron una fama enorme.',
   ['Había riqueza urbana.', 'Los encargos daban prestigio.', 'Los artistas firmaban contratos.']),
 T('Obras y descubrimientos en el tiempo',
   linea(('Miguel Ángel termina el David', 1504, '🗿'), ('Se descubre el techo de la Capilla Sixtina', 1512, '🎨'), ('Vesalio publica su anatomía', 1543, '🫀'), ('Kepler describe órbitas elípticas', 1609, '🪐')),
   bcomp('Completá con la palabra que corresponde.', 'Vesalio estudió el cuerpo humano observando y haciendo [[disecciones]].', 'Kepler explicó que los planetas giran en órbitas con forma de [[elipse]].', 'El David es una escultura de mármol de Miguel [[Ángel]].'),
   ('Anatomía', 'Estudio de la forma y la ubicación de las partes del cuerpo, que avanzó mucho al observar cuerpos en lugar de repetir libros.'),
   'En esa época el arte y la ciencia caminaron muy cerca. Para pintar o esculpir cuerpos realistas había que entender músculos y huesos. El médico Andrés Vesalio corrigió errores que se repetían desde la Antigüedad porque se animó a mirar por sí mismo. En astronomía, las observaciones cada vez más precisas permitieron revisar ideas que parecían imposibles de discutir.',
   ['Se observó el cuerpo.', 'Se corrigieron errores antiguos.', 'El cielo se estudió con datos.']),
 T('Leer una obra',
   marcar('Qué mirar en un cuadro', ('El nacimiento de Venus, de Botticelli', 'La obra muestra {{una diosa de la mitología|tema antiguo}} en {{una figura de cuerpo entero|interés por lo humano}} que llega a la orilla {{sobre una gran concha|detalle del relato}}.', 'Un tema pagano convivía con una sociedad cristiana.'), ('La Trinidad, de Masaccio', 'El fresco usa {{líneas que se juntan al fondo|perspectiva}} y retrata {{a quienes pagaron la obra|mecenas}} {{arrodillados a los costados|su lugar en la escena}}.', 'Quien pagaba también podía aparecer en la pintura.')),
   mx('Tocá los rasgos frecuentes del arte renacentista.', '[[Uso de la perspectiva|1]] [[Interés por el cuerpo humano|1]] [[Figuras sin ningún volumen|0]] [[Temas de la Antigüedad clásica|1]] [[Rechazo de toda medida y proporción|0]]'),
   ('Perspectiva', 'Técnica que organiza líneas y tamaños para que una superficie plana dé la sensación de tener profundidad y distancia.'),
   'Una obra es también una fuente histórica. Al mirarla podemos preguntar qué tema eligió, cómo representó los cuerpos y el espacio, y quién la pagó. Las respuestas cuentan mucho sobre los intereses de su época. No alcanza con decir que es linda: conviene señalar detalles concretos que se ven y relacionarlos con lo que sabemos.',
   ['Observar tema y técnica.', 'Preguntar quién la encargó.', 'Apoyarse en detalles visibles.'])],
 'recuerda': [
  R('Mecenas', 'Quien paga y protege a un artista o estudioso y gana con ello prestigio e influencia.', 'La familia Médici.'),
  R('Perspectiva', 'Técnica que hace que una superficie plana parezca tener profundidad y distancia entre figuras.', 'El fresco de Masaccio.'),
  R('Fresco', 'Pintura hecha sobre una pared con el revoque todavía húmedo, para que el color quede fijado.', 'La Capilla Sixtina.'),
  R('Heliocentrismo', 'Idea de que la Tierra y los demás planetas giran alrededor del Sol.', 'El libro de Copérnico.')]}
L2['3'] = {'temas': [
 T('Cómo se hacía un libro a mano',
   reco('El taller del copista', 'El libro', ('Pergamino', '🐑', 'se prepara la piel de un animal para escribir sobre ella', 'hojas en blanco'), ('Copia', '✒️', 'el copista transcribe línea por línea con pluma y tinta', 'páginas escritas'), ('Iluminación', '🖍️', 'se pintan letras decoradas e imágenes', 'páginas decoradas'), ('Encuadernación', '📕', 'se cosen los cuadernos y se colocan las tapas', 'un libro terminado')),
   orden('Ordená las tareas para producir un libro manuscrito.', ['Preparar las hojas de pergamino', 'Copiar el texto con pluma', 'Decorar letras e imágenes', 'Coser y colocar las tapas']),
   ('Copista', 'Persona que reproducía textos a mano, letra por letra, en monasterios, universidades o talleres dedicados a fabricar libros.'),
   'Antes de la imprenta cada ejemplar era un trabajo largo y caro. Un copista podía tardar meses en terminar un solo libro, y el pergamino para una Biblia exigía las pieles de muchos animales. Por eso los libros eran pocos y se guardaban con cuidado, a veces encadenados a los estantes para que nadie se los llevara.',
   ['Cada ejemplar llevaba meses.', 'Los materiales eran costosos.', 'Los libros eran escasos.']),
 T('La imprenta se extiende',
   linea(('Biblia impresa por Gutenberg', 1455, '📖'), ('Primeras prensas en Venecia', 1469, '🖨️'), ('Aldo Manuzio lanza libros pequeños', 1501, '👜'), ('Juan Pablos imprime en México', 1539, '🌎')),
   eleg('Elegí la respuesta correcta.', [('Aldo Manuzio hizo libros pequeños. ¿Qué ventaja tenían?', ['Se podían llevar y eran más baratos', 'Pesaban más que antes', 'Solo servían para adornar'], 'El formato chico facilitó la lectura.'), ('La imprenta llegó a México en 1539. ¿Qué indica esto?', ['La técnica cruzó el océano en menos de un siglo', 'Se inventó en América', 'No salió nunca de Alemania'], 'Se difundió rápido.'), ('Venecia tuvo muchas imprentas. ¿Qué la favorecía?', ['Su comercio y sus compradores', 'Que no tenía puertos', 'Que prohibía el papel'], 'El mercado sostenía el negocio.')]),
   ('Impresor', 'Persona que dirigía un taller con prensa, elegía qué publicar y vendía los ejemplares como parte de un negocio.'),
   'En pocas décadas hubo talleres de impresión en muchas ciudades europeas. Los impresores eran artesanos y también comerciantes: debían comprar papel, pagar obreros y vender lo producido. Publicaban obras religiosas, textos antiguos, manuales y hojas con noticias. Los editores como Aldo Manuzio cuidaban las correcciones y crearon formatos cómodos para leer.',
   ['Se expandió muy rápido.', 'Era también un negocio.', 'Variaron los formatos.']),
 T('¿Había que controlar los libros?',
   balanza('¿Debían las autoridades revisar los libros antes de imprimirlos?', [('Podían difundirse errores y calumnias', 'favor', 1), ('El poder quería evitar críticas a la religión y al rey', 'favor', 1), ('Impedía que circularan ideas y descubrimientos', 'contra', 2), ('Quien leía no podía juzgar por sí mismo', 'contra', 2)]),
   balanza_x('¿Era buena idea prohibir libros?', [('Evitaba rumores dañinos', 'favor', 1), ('Protegía el orden que defendían las autoridades', 'favor', 1), ('Frenaba el debate de ideas', 'contra', 2), ('Perseguía a autores e impresores', 'contra', 2)]),
   ('Censura', 'Control que ejerce una autoridad para revisar, recortar o prohibir lo que se publica antes o después de que circule.'),
   'Cuando los mensajes empezaron a multiplicarse, reyes y autoridades religiosas quisieron vigilarlos. Exigieron permisos para imprimir y armaron listas de obras prohibidas, como el Índice que la Iglesia católica publicó en 1559. Aun así, algunos libros prohibidos circularon a escondidas. Para analizar una censura conviene preguntar quién prohíbe, qué teme y a quién perjudica la medida.',
   ['Hubo permisos y listas.', 'El poder temía críticas.', 'Algunos libros circularon ocultos.'])],
 'recuerda': [
  R('Tipos móviles', 'Letras sueltas de metal que se arman para imprimir una página y luego se reutilizan.', 'La prensa de Gutenberg.'),
  R('Copista', 'Persona que reproducía textos a mano, letra por letra, antes y después de la imprenta.', 'Un monje en su mesa.'),
  R('Censura', 'Control de una autoridad que revisa, recorta o prohíbe lo que se publica.', 'El Índice de 1559.'),
  R('Alfabetización', 'Proceso por el cual las personas aprenden a leer y a escribir textos.', 'Una lectora en su casa.')]}
L2['4'] = {'temas': [
 T('Aprender según el grupo y el género',
   tabla('Qué se esperaba de cada quien', ['Persona', 'Formación habitual', 'Lugar esperado'], [['Hijo de mercader', 'cuentas, lectura y a veces latín', 'negocios y cargos'], ['Hija de familia noble', 'letras, música y modales', 'casa, corte o convento'], ['Hijo de campesinos', 'aprende trabajando', 'el campo'], ['Hija de campesinos', 'aprende trabajando', 'campo y hogar']], 'El género y la riqueza se combinaban para abrir o cerrar puertas.'),
   clas('Ubicá qué factor pesa más en cada situación.', ['Género', 'Riqueza'], [['Un gremio no admite maestras aunque tengan dinero', 0], ['Un niño pobre no puede pagar un maestro', 1], ['Una universidad rechaza a una joven noble', 0], ['Una familia sin recursos no compra libros', 1]]),
   ('Rol de género', 'Conjunto de tareas y conductas que una sociedad espera de las personas según las considere varones o mujeres.'),
   'No existía una sola experiencia de ser mujer o varón. Una dama de la corte, una viuda que dirigía un taller heredado y una campesina vivían realidades muy distintas. Tampoco todos los varones tenían las mismas posibilidades. Aun así, las leyes y las costumbres daban a los varones más autoridad dentro de la familia y en la vida pública.',
   ['Pesaban género y riqueza.', 'Había experiencias diversas.', 'Los varones tenían más autoridad.']),
 T('Mujeres que dejaron obra',
   causas('Pocas artistas reconocidas', [('Los talleres casi no recibían aprendizas', 'social'), ('Firmar contratos solía requerir permiso de un varón', 'política'), ('Formarse exigía una familia que pudiera sostenerlo', 'económica')], ['Menos obras firmadas', 'Nombres olvidados', 'Excepciones hijas de pintores']),
   unir('Uní cada mujer con lo que hizo.', [('Sofonisba Anguissola', 'pintó retratos en la corte de España'), ('Artemisia Gentileschi', 'pintó escenas de mujeres valientes'), ('Isabella d’Este', 'fue una gran mecenas'), ('Laura Cereta', 'defendió el estudio femenino en cartas')]),
   ('Excepción', 'Caso que se aparta de lo habitual y que por eso no sirve para describir cómo vivía la mayoría de las personas.'),
   'Algunas mujeres lograron destacarse, muchas veces porque su padre era pintor o su familia apoyaba sus estudios. Sofonisba Anguissola trabajó en la corte española y Artemisia Gentileschi fue admitida en la academia de dibujo de Florencia. Sus casos muestran talento y también los obstáculos que debieron superar. No prueban que las oportunidades fueran iguales.',
   ['Hubo pintoras y escritoras.', 'El apoyo familiar fue clave.', 'Eran excepciones.']),
 T('Discutir las ideas de la época',
   balanza('¿Alcanzaba el talento para triunfar como artista en esa época?', [('Algunas pintoras llegaron a las cortes', 'favor', 1), ('La fama de un artista podía atraer encargos', 'favor', 1), ('La formación estaba cerrada a la mayoría', 'contra', 2), ('Las normas limitaban lo que una mujer podía hacer', 'contra', 2)]),
   bcomp('Completá las conclusiones.', 'Quien paga y protege a artistas es un [[mecenas]].', 'La historia de una sola reina no muestra la vida de la [[mayoría]].', 'Para conocer a quienes no escribieron libros se comparan distintas [[fuentes]].'),
   ('Argumento', 'Razón que se ofrece para apoyar o discutir una idea, y que es más fuerte cuando se apoya en datos comprobables.'),
   'Ya en aquel tiempo hubo quienes discutieron si las mujeres podían aprender y gobernar igual que los varones. Ese largo debate se conoce como la querella de las mujeres. Para participar en una discusión histórica no alcanza con opinar: hay que dar razones, apoyarlas en ejemplos y evitar juzgar el pasado como si fuera idéntico al presente.',
   ['Hubo debate en la época.', 'Las razones necesitan datos.', 'El contexto importa.'])],
 'recuerda': [
  R('Rol de género', 'Tareas y conductas que una sociedad espera de las personas según sean varones o mujeres.', 'Quién podía firmar contratos.'),
  R('Excepción', 'Caso que se aparta de lo habitual y no describe la vida de la mayoría.', 'Una pintora de corte.'),
  R('Querella de las mujeres', 'Debate largo sobre la capacidad y los derechos de las mujeres, sostenido en libros y cartas.', 'Las cartas de Laura Cereta.'),
  R('Fuente histórica', 'Rastro del pasado, como una carta o un contrato, que permite investigar cómo se vivía.', 'Un testamento antiguo.')]}

ACT2 = {
'1': [
 CLA('[[esquema]] Clasificá las materias según el plan humanista.', ['Studia humanitatis', 'Otros saberes'], [('retórica', 0), ('cirugía', 1), ('historia', 0), ('arquitectura', 1), ('filosofía moral', 0)], 'El plan reunía lengua, historia, poesía y moral.'),
 MC('[[comparar]] ¿Qué estudiante trabaja como un humanista?', ['A: | «Copio la cita | sin mirar de dónde sale.»', 'B: | «Comparo dos versiones | antes de citar.»', 'C: | «Me alcanza con lo que | dice un vecino.»'], 'B: | «Comparo dos versiones | antes de citar.»', 'Revisar la fuente era central.'),
 FB('El plan de estudios humanista, con gramática, retórica e historia, se llamaba studia ___.', ['humanitatis'], 'Apuntaba a formar personas.'),
 KWIA('Un mensaje asegura que una figura famosa dijo una frase, pero no indica dónde. Explicá qué haría alguien con método humanista.', 'Buscaría la fuente original, vería quién la publicó y cuándo, compararía versiones y revisaría si el lenguaje corresponde a la época.', 'Se valora que busque el origen y compare antes de aceptar.')],
'2': [
 ORD('[[etapas]] Ordená los pasos para pintar un encargo en una capilla.', ['La familia mecenas firma el contrato', 'El artista dibuja bocetos', 'El taller prepara la pared y los colores', 'Se pinta y se entrega la obra'], 'El encargo guiaba el trabajo del taller.'),
 UNI('[[causas]] Uní cada decisión del pintor con el efecto buscado.', [('Hacer converger las líneas al fondo', 'Dar profundidad'), ('Estudiar músculos y huesos', 'Lograr cuerpos realistas'), ('Sombrear con suavidad', 'Dar volumen a los rostros')], 'La técnica tenía un propósito.'),
 MC('Un sabio antiguo dice una cosa y la observación muestra otra. ¿Qué hizo Vesalio en ese caso?', ['Confió en lo que observaba', 'Ocultó lo que vio', 'Cerró su escuela'], 'Confió en lo que observaba', 'Corrigió errores repetidos por siglos.'),
 TF('En el Renacimiento el arte y la ciencia no tenían ninguna relación entre sí.', 'Falso', 'La anatomía y la matemática ayudaban al arte.')],
'3': [
 TAP('[[error]] Tocá la afirmación equivocada sobre los libros.', ['Los impresos permitieron hacer muchas copias iguales.', 'Desde 1455 todos los europeos sabían leer.', 'Las autoridades prohibieron algunas obras.'], 1, 'La alfabetización avanzó muy lentamente.'),
 CLA('[[esquema]] Ubicá cada rasgo.', ['Manuscrito', 'Impreso'], [('lo produce un copista', 0), ('sale de una prensa', 1), ('cada ejemplar es único', 0), ('cientos de copias parecidas', 1)], 'Cambió la forma de reproducir textos.'),
 MC('Un reformador quiere que miles conozcan sus críticas en pocas semanas. ¿Qué le conviene?', ['Imprimir folletos breves', 'Copiar un libro a mano', 'Guardar sus ideas en un cofre'], 'Imprimir folletos breves', 'La prensa multiplicaba mensajes con rapidez.'),
 FB('El control que revisa o prohíbe publicaciones se llama ___.', ['censura'], 'Lo ejercían reyes e Iglesia.')],
'4': [
 MC('[[comparar]] ¿Qué afirmación usa mejor las pruebas?', ['A: | «Hubo reinas, así que | todas podían gobernar.»', 'B: | «Hubo pintoras, pero | con muchas barreras.»', 'C: | «No hubo ninguna mujer | que escribiera.»'], 'B: | «Hubo pintoras, pero | con muchas barreras.»', 'Reconoce casos y también límites.', 'analizar'),
 UNI('[[causas]] Uní cada norma con su consecuencia.', [('El taller no admite aprendizas', 'Cuesta aprender a pintar'), ('La universidad no recibe mujeres', 'No pueden obtener títulos'), ('El marido administra los bienes', 'Ella decide menos sobre su dinero')], 'Cada barrera limitaba algo concreto.'),
 ORD('[[etapas]] Ordená cómo investigar la vida de una viuda que dirigió un taller.', ['Plantear qué se quiere saber', 'Buscar contratos y testamentos', 'Comparar lo que dice cada documento', 'Escribir conclusiones con sus límites'], 'Primero la pregunta, al final la conclusión.'),
 KWIA('Una compañera afirma que no hubo artistas mujeres porque les faltaba talento. Respondele con dos razones históricas.', 'No faltaba talento: casi no podían entrar a talleres ni estudiar, necesitaban permiso para contratar y algunas obras se atribuyeron a varones.', 'Se valora que dé dos barreras concretas en lugar de explicar la ausencia por capacidad.')],
'5': [
 escape(MC('Relámpago. ¿Qué técnica da sensación de profundidad en un cuadro?', ['La perspectiva', 'La censura', 'La retórica'], 'La perspectiva', 'Organiza líneas y tamaños.')),
 MEM('Relámpago. Uní cada persona con su obra o tarea.', [('Gutenberg', 'imprenta'), ('Vesalio', 'anatomía'), ('Bruni', 'historia'), ('Anguissola', 'retratos')], 'Nombres de la misión.'),
 sopa(['PRENSA', 'FRESCO', 'MECENAS', 'FUENTE', 'CENSURA', 'TALLER'], 'Encontrá seis palabras de la misión.', 'Humanismo y Renacimiento.'),
 TF('Relámpago. Los humanistas rechazaban estudiar a los autores antiguos.', 'Falso', 'Era justamente lo que hacían.', 'error')]}

EX2 = [
 [1, MC('Un estudioso aprende griego para leer un texto sin traducciones. ¿Qué rasgo muestra?', ['Volver a las fuentes', 'Censurar libros', 'Pagar una obra'], 'Volver a las fuentes', 'Buscaban el original.')],
 [1, UNI('Uní cada término con su significado.', [('manuscrito', 'texto escrito a mano'), ('retórica', 'arte de expresarse y convencer'), ('virtud', 'buena forma de actuar')], 'Vocabulario del humanismo.')],
 [1, TF('La mayoría de los humanistas dejó de creer en Dios para poder estudiar.', 'Falso', 'Muchos eran creyentes.')],
 [2, FB('La persona que paga y protege a un artista se llama ___.', ['mecenas'], 'Ganaba prestigio con las obras.')],
 [2, CLA('Separá arte y ciencia según la obra o el hallazgo.', ['Arte', 'Ciencia'], [('el David', 0), ('las órbitas elípticas', 1), ('la Capilla Sixtina', 0), ('el tratado de anatomía', 1)], 'Ambos campos se renovaron.')],
 [2, MC('Un cuadro muestra un piso cuyas líneas se juntan a lo lejos. ¿Qué recurso usa?', ['Perspectiva', 'Iluminación de manuscritos', 'Partida doble'], 'Perspectiva', 'Crea profundidad.')],
 [3, ORD('Ordená estos hechos del más antiguo al más reciente.', ['Biblia de Gutenberg', 'Libros pequeños de Aldo Manuzio', 'Imprenta en México', 'Índice de libros prohibidos de 1559'], 'La técnica se expandió y luego se intensificó el control.')],
 [3, SA('Un monasterio necesita otro ejemplar de un libro y no tiene prensa. ¿A qué trabajador se lo encarga?', ['copista', 'el copista', 'un copista', 'al copista'], 'Reproducía el texto letra por letra.')],
 [3, MC('¿Por qué la imprenta preocupó a muchas autoridades?', ['Las críticas podían llegar a mucha gente', 'Los libros se volvieron invisibles', 'Ya nadie quería leer'], 'Las críticas podían llegar a mucha gente', 'Multiplicaba los mensajes.')],
 [4, UNI('Uní cada mujer con su actividad.', [('Christine de Pizan', 'escritora'), ('Artemisia Gentileschi', 'pintora'), ('Isabella d’Este', 'mecenas')], 'Hubo distintos modos de participar.')],
 [4, CLA('Separá lo que abría puertas de lo que las cerraba.', ['Abría', 'Cerraba'], [('un padre que enseña a pintar', 0), ('la prohibición de ingresar a la universidad', 1), ('una familia con dinero para maestros', 0), ('un gremio solo para varones', 1)], 'El apoyo familiar podía compensar en parte.')],
 [4, FB('Un caso que se aparta de lo habitual es una ___ y no describe a la mayoría.', ['excepción'], 'No conviene generalizar.')]]

CAR2 = {
'1': car(['¿Qué fue el humanismo y en qué región de Europa comenzó?', 'Elegí una frase que hayas visto compartida y escribí tres preguntas para comprobar de dónde salió.', 'Dos copias de una misma carta antigua tienen fechas distintas. Explicá cómo investigarías cuál es más confiable.', 'Una escuela de 1430 enseña latín, historia y ejercicio físico a hijos de nobles y a pocos pobres. Explicá qué tiene de novedoso y qué límite mantiene.'],
   ['Fue un movimiento que revalorizó lo humano y a los autores antiguos; comenzó en Italia.', 'Por ejemplo: quién la dijo, en qué obra o fecha aparece y quién la publicó.', 'Compararía antigüedad, origen, lenguaje y otros documentos que mencionen los mismos hechos.', 'Novedoso es formar a la persona de modo amplio; el límite es que muy pocos podían acceder.']),
'2': car(['¿Qué era un mecenas y qué ganaba al apoyar a un artista?', 'Dibujá un pasillo usando un punto de fuga y marcá las líneas que dan profundidad.', 'Un médico repite un libro antiguo y otro examina cuerpos para corregirlo. Compará sus maneras de conocer.', 'Una familia de banqueros encarga una capilla y pide aparecer retratada junto a las figuras religiosas. Explicá por qué querría hacerlo.'],
   ['Pagaba y protegía artistas; ganaba prestigio, influencia y obras que recordaran su nombre.', 'Las líneas del piso, el techo y las paredes deben juntarse en un mismo punto.', 'Uno confía en la autoridad del texto y el otro observa y comprueba antes de aceptar.', 'Quería mostrar su riqueza y su fe, y que la ciudad la recordara como familia importante.']),
'3': car(['¿Qué eran los tipos móviles y para qué servían en una imprenta?', 'Calculá cuántas páginas copia a mano una persona en veinte días si hace cuatro por día, y explicá la diferencia con imprimir.', 'Un impreso y un rumor de boca en boca cuentan la misma noticia. Compará cómo circula cada uno y qué revisarías.', 'En 1559 una autoridad publica una lista de libros prohibidos y algunos lectores los esconden en sus casas. Explicá por qué se prohibía y qué muestra esa reacción.'],
   ['Eran letras sueltas reutilizables que se armaban para estampar muchas páginas iguales.', 'Son ochenta páginas; una prensa podía producir muchas copias de cada página en mucho menos tiempo.', 'El impreso llega igual a muchos lugares y el rumor cambia; en ambos revisaría autor y pruebas.', 'Se quería frenar críticas e ideas; esconderlos muestra que había interés y que el control no era total.']),
'4': car(['¿Qué obstáculos tenía una mujer que quería ser pintora en el Renacimiento?', 'Escribí una breve carta de una joven de esa época que pide a su padre permiso para estudiar.', 'Compará las posibilidades de estudiar de una joven noble y de una campesina, señalando algo que compartían.', 'En un museo, de cuarenta cuadros renacentistas solo uno tiene firma de mujer, y alguien concluye que no sabían pintar. Explicá por qué esa conclusión falla.'],
   ['No la admitían en talleres ni academias, debía obedecer a su familia y contratar era difícil.', 'La carta debe dar razones y mencionar algún obstáculo real, como no poder asistir a un taller.', 'La noble podía tener maestros y la campesina no; ambas tenían menos autoridad que los varones.', 'Faltan pinturas firmadas porque faltaban oportunidades de formarse y trabajar, no capacidad para pintar.'])}

guardar('contenido/historia-1/mision-1/mision-1.json', L1, ajustes=ajustes(ACT1, EX1, CAR1, 'Nivel jefe: la crisis del siglo XIV'))
guardar('contenido/historia-1/mision-2/mision-2.json', L2, ajustes=ajustes(ACT2, EX2, CAR2, 'Nivel jefe: humanismo y Renacimiento'))
