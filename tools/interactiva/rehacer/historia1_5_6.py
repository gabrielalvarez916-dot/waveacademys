# -*- coding: utf-8 -*-
# Historia I (Avanzado, Año 2) · Misiones 5 y 6: lección interactiva (reemplaza al PDF), 4 actividades por nivel, 4 generales, examen y carpeta nueva.
# Escrito en sesión. La carpeta se reescribe (consignas para hacer en papel, sin referirse al PDF).
import sys, random
sys.path.insert(0, 'tools/interactiva'); from armar import *

AZ = random.Random(5356)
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
# ===== MISIÓN 5 · EUROPA SALE AL OCÉANO
L1 = {}
L1['1'] = {'temas': [
 T('Por qué Portugal empezó primero',
   causas('Portugal toma la delantera', [('Tenía una larga costa sobre el océano Atlántico', 'social'), ('Su corona se había consolidado antes que otras', 'política'), ('Sus mercaderes buscaban oro y nuevos negocios', 'económica'), ('Sus pilotos acumularon experiencia en viajes largos', 'tecnológica')], ['Exploración de África', 'Factorías', 'Ruta a la India']),
   clas('Ubicá cada ventaja de Portugal según su tipo.', ['Geografía', 'Gobierno o saber'], [['Puertos que miran al océano abierto', 0], ['Un reino sin grandes guerras internas en ese tiempo', 1], ['Cercanía a las costas del norte de África', 0], ['Apoyo del príncipe Enrique a los viajes', 1]]),
   ('Corona', 'Institución que reúne el poder del rey o de la reina y sus bienes, y que podía autorizar y financiar expediciones.'),
   'Portugal era un reino pequeño, con pocas tierras fértiles y mucha costa. Desde comienzos del siglo XV la familia real impulsó viajes hacia el sur, entre ellos los que apoyó el príncipe Enrique, llamado el Navegante. Cada expedición avanzaba un poco más por la costa africana, aprendía sus vientos y abría nuevos lugares de comercio.',
   ['Miraba al océano.', 'La corona apoyaba.', 'Se avanzó de a poco.']),
 T('Cómo consiguió Colón su viaje',
   reco('El proyecto de Colón', 'El plan', ('Propuesta', '🗺️', 'Colón presenta en Portugal la idea de llegar a Asia por el oeste', 'una idea'), ('Rechazo', '🚪', 'los expertos portugueses consideran que la distancia era mucho mayor', 'un plan sin apoyo'), ('Acuerdo', '✒️', 'los reyes firman con él las capitulaciones', 'un contrato'), ('Partida', '⛵', 'tres naves salen de Palos', 'un viaje')),
   orden('Ordená lo que hizo Colón antes de zarpar.', ['Presenta su idea en Portugal', 'Recibe una negativa de los expertos', 'Firma un acuerdo con los reyes', 'Parte desde el puerto de Palos']),
   ('Capitulación', 'Contrato entre la corona y un particular que fijaba las obligaciones, los premios y el reparto de lo que se obtuviera.'),
   'Los expertos que rechazaron el plan tenían motivos serios: Colón calculaba una Tierra bastante más chica de lo que es. Si no hubiera existido un continente en el medio, sus naves no habrían tenido provisiones suficientes para llegar a Asia. Los reyes aceptaron porque acababan de conquistar Granada y querían alcanzar las riquezas que Portugal buscaba por otro lado.',
   ['Portugal dijo que no.', 'Castilla aceptó en 1492.', 'El cálculo de distancia estaba mal.']),
 T('Dos reinos, dos rutas',
   tabla('Portugal y Castilla en el océano', ['Reino', 'Rumbo', 'Llegó a'], [['Portugal', 'sur y este', 'la India'], ['Castilla', 'oeste', 'América']], 'Los dos buscaban Asia, pero siguieron caminos opuestos.'),
   unir('Uní cada navegante o gobernante con su papel.', [('Vasco da Gama', 'llegó a la India'), ('Bartolomé Dias', 'rodeó el sur de África'), ('Enrique de Portugal', 'impulsó viajes'), ('Isabel de Castilla', 'apoyó a Colón')]),
   ('Expedición', 'Viaje organizado con un objetivo definido, como explorar, comerciar o conquistar, que necesitaba dinero, naves y tripulación.'),
   'La competencia entre los dos reinos obligó a negociar. En 1494 firmaron un tratado que trazó una línea de norte a sur en el océano: lo que quedaba al este era para Portugal y al oeste para Castilla. Otros reyes europeos no aceptaron ese reparto, y los pueblos que vivían en esas tierras ni siquiera sabían que se discutía sobre ellas.',
   ['Portugal fue por el este.', 'Castilla fue por el oeste.', 'Se repartieron zonas sin consultar.'])],
 'recuerda': [
  R('Expansión ultramarina', 'Proceso por el que reinos europeos exploraron y dominaron tierras del otro lado del mar.', 'Los viajes portugueses.'),
  R('Capitulación', 'Contrato entre la corona y un particular que fijaba obligaciones, premios y reparto de ganancias.', 'El acuerdo de Santa Fe.'),
  R('Corona', 'Institución que reúne el poder real y sus bienes, y que podía financiar viajes.', 'El apoyo de Castilla.'),
  R('Tratado', 'Acuerdo escrito entre gobiernos que fija derechos y obligaciones para cada parte.', 'Tordesillas en 1494.')]}
L1['2'] = {'temas': [
 T('Cómo nacía un mapa',
   reco('De la nave al mapa', 'El dato', ('Observación', '👀', 'el piloto mira la costa, mide distancias y anota rumbos', 'una anotación'), ('Regreso', '⚓', 'al volver entrega sus notas a las autoridades del puerto', 'un informe'), ('Dibujo', '✒️', 'un cartógrafo compara varios informes y traza la costa', 'un trazo'), ('Mapa patrón', '🗺️', 'la corona guarda el modelo y lo actualiza con cada viaje', 'un secreto real')),
   orden('Ordená cómo una costa nueva llegaba a un mapa.', ['El piloto observa y anota', 'Entrega sus notas al volver', 'El cartógrafo dibuja la costa', 'La corona actualiza su mapa modelo']),
   ('Cartógrafo', 'Persona que dibuja mapas reuniendo y comparando los datos que traen navegantes y viajeros de distintos lugares.'),
   'Los mapas valían muchísimo, porque quien conocía una ruta podía llegar antes que sus rivales. Portugal y Castilla guardaban con cuidado sus modelos y castigaban a quien los entregara. Aun así, los datos se filtraban: se copiaban mapas a escondidas y los pilotos cambiaban de patrón. Cada versión mezclaba mediciones, errores y partes imaginadas.',
   ['Se reunían datos de muchos viajes.', 'Eran secretos valiosos.', 'Se corregían con el tiempo.']),
 T('El mundo en los mapas',
   linea(('Gil Eanes pasa el cabo Bojador', 1434, '⛵'), ('Behaim construye un globo terráqueo', 1492, '🌐'), ('Planisferio de Cantino', 1502, '🗺️'), ('Un mapa usa el nombre América', 1507, '📍')),
   eleg('Elegí la respuesta correcta.', [('El globo de Behaim es de 1492 y no muestra América. ¿Por qué?', ['Europa todavía no la conocía', 'Se había borrado con agua', 'Behaim prefería no dibujarla'], 'Se hizo antes del regreso de Colón.'), ('Un mapa de 1507 usó el nombre América. ¿A quién homenajea?', ['Américo Vespucio', 'Vasco da Gama', 'Gil Eanes'], 'Viene de Américo.'), ('El cabo Bojador se superó en 1434. ¿A qué siglo corresponde?', ['XV', 'XIV', 'XVI'], 'Del 1401 al 1500 es el siglo XV.')]),
   ('Planisferio', 'Mapa que representa sobre una superficie plana toda la superficie conocida de la Tierra en el momento de dibujarlo.'),
   'Comparar mapas de distintos años muestra cómo cambiaba lo que se sabía. En pocas décadas aparecieron costas africanas, islas del Caribe y un continente entero que en Europa no figuraba. También se ve que ningún mapa es neutral: quien lo hace decide qué poner en el centro, qué nombres usar y qué banderas dibujar sobre cada tierra.',
   ['Los mapas cambian con los viajes.', 'América aparece tarde en ellos.', 'Muestran intereses de quien dibuja.']),
 T('Leer una anotación de a bordo',
   marcar('Qué dice un cuaderno de piloto', ('Un día con buen viento', '{{Rumbo al sudoeste|dirección}} durante {{toda la jornada|tiempo}}; anduvimos {{unas treinta leguas|distancia}}.', 'Con estos datos se estimaba la posición.'), ('Un día con señales', 'Vimos {{ramas flotando|indicio en el agua}} y {{aves que vuelan hacia el oeste|indicio en el aire}}; {{sondamos sin hallar fondo|medición}}.', 'Las señales ayudaban a suponer si había tierra cerca.')),
   mx('Tocá los datos que un piloto usaba para orientarse.', '[[El rumbo que marca la brújula|1]] [[La distancia recorrida cada día|1]] [[El color de la ropa del capitán|0]] [[La altura de una estrella|1]] [[El nombre del cocinero|0]]'),
   ('Bitácora', 'Cuaderno en el que se anotaban a diario el rumbo, la distancia recorrida, el clima y las novedades del viaje.'),
   'Sin instrumentos para conocer con exactitud la longitud, los pilotos estimaban dónde estaban sumando rumbos, velocidades y tiempos. Un error pequeño repetido durante semanas podía alejarlos cientos de kilómetros. Las bitácoras que se conservan son fuentes históricas muy valiosas, aunque algunas solo llegaron hasta nosotros en copias o resúmenes hechos por otras personas.',
   ['Se anotaba cada día.', 'La posición se estimaba.', 'Hoy son fuentes del pasado.'])],
 'recuerda': [
  R('Carabela', 'Barco ligero y ágil que permitía avanzar aun con viento en contra durante las exploraciones.', 'Las naves de Dias.'),
  R('Astrolabio', 'Instrumento que medía la altura de un astro y ayudaba a calcular la latitud.', 'Mirar el sol al mediodía.'),
  R('Cartógrafo', 'Persona que dibuja mapas reuniendo datos traídos por navegantes y viajeros.', 'El autor de 1507.'),
  R('Bitácora', 'Cuaderno donde se anotaban a diario rumbo, distancia, clima y novedades del viaje.', 'El registro de un piloto.')]}
L1['3'] = {'temas': [
 T('Por qué hubo cañones en el comercio',
   causas('La fuerza en el Índico', [('Ya existían mercaderes asiáticos y árabes con sus redes', 'económica'), ('Los barcos portugueses llevaban artillería pesada', 'tecnológica'), ('La corona quería controlar quién podía navegar', 'política')], ['Bombardeo de puertos', 'Permisos obligatorios', 'Fortalezas costeras']),
   bcomp('Completá con la palabra que corresponde.', 'Portugal tomó en 1511 el puerto de [[Malaca]], paso entre dos mares.', 'Los puestos fortificados de comercio se llamaban [[factorías]].', 'La ciudad india a la que llegó Vasco da Gama fue [[Calicut]].'),
   ('Monopolio', 'Control por el que un solo grupo o gobierno puede comerciar un producto o usar una ruta, excluyendo a los demás.'),
   'En el océano Índico se comerciaba desde hacía siglos entre africanos, árabes, indios, malayos y chinos. Los portugueses tenían poco para ofrecer que interesara allí, y usaron sus barcos armados para imponerse. Exigían que las naves llevaran un permiso suyo. Nunca controlaron todo el comercio, pero alteraron un sistema que antes funcionaba sin un dueño único.',
   ['El comercio ya existía.', 'Se usó la fuerza naval.', 'El control fue parcial.']),
 T('La costa africana cambia',
   periodos('África occidental hacia 1400', 'África occidental hacia 1550', [('🐫', 'Rutas', 'sobre todo caravanas por el Sahara', 'se suman rutas por el Atlántico', 'c'), ('⛓️', 'Trata', 'existía esclavitud y tráfico regional', 'crece el traslado de cautivos por mar', 'c'), ('👑', 'Gobiernos', 'reinos africanos con su propio poder', 'los reinos africanos siguen gobernando', 'p'), ('🌾', 'Vida rural', 'la mayoría cultiva la tierra', 'la mayoría cultiva la tierra', 'p')]),
   periodos_x('Antes de los portugueses', 'Un siglo después', [('⛵', 'Visitantes por mar', 'no llegaban europeos a la costa', 'llegan barcos europeos con frecuencia', 'c'), ('🏰', 'Fortalezas', 'no había fuertes europeos', 'hay fuertes como el de Elmina', 'c'), ('🗣️', 'Lenguas', 'gran variedad de lenguas africanas', 'gran variedad de lenguas africanas', 'p'), ('🤝', 'Acuerdos', 'los reyes locales negocian', 'los reyes locales siguen negociando', 'p')]),
   ('Trata de personas esclavizadas', 'Captura, venta y traslado forzado de seres humanos, tratados como mercancía para hacerlos trabajar sin libertad.'),
   'Cuando los portugueses llegaron, en África había reinos con ejércitos, ciudades y redes de intercambio. Los europeos no avanzaron hacia el interior en esta etapa y dependían de acuerdos con gobernantes y comerciantes locales. La demanda de cautivos para islas y luego para América hizo crecer la trata a una escala enorme, con consecuencias terribles.',
   ['Los reinos africanos negociaban.', 'La costa ganó importancia.', 'La trata creció muchísimo.']),
 T('¿Fue solo un intercambio?',
   balanza('¿Alcanza la palabra comercio para describir la llegada portuguesa?', [('Hubo compra y venta de oro, marfil y especias', 'favor', 1), ('Algunos gobernantes buscaron la alianza', 'favor', 1), ('Se atacaron puertos que no aceptaban condiciones', 'contra', 2), ('Se vendieron y trasladaron personas por la fuerza', 'contra', 2)]),
   balanza_x('¿Se puede llamar pacífica a la expansión en África y Asia?', [('Algunos tratos se acordaron entre las partes', 'favor', 1), ('En muchos puertos hubo trueque habitual', 'favor', 1), ('Los barcos usaron cañones contra ciudades', 'contra', 2), ('La trata se sostuvo con violencia', 'contra', 2)]),
   ('Perspectiva histórica', 'Forma de analizar un hecho teniendo en cuenta la época, los distintos protagonistas y las consecuencias para cada uno.'),
   'La misma llegada de un barco podía ser vista de maneras muy diferentes. Para un rey aliado podía significar nuevas armas y prestigio; para un mercader de la India, un competidor violento; para una persona capturada, el final de su vida anterior. Comparar esas miradas evita repetir solo la versión de quienes escribieron más documentos.',
   ['Hubo comercio y violencia.', 'Cada grupo vivió algo distinto.', 'Conviene comparar miradas.'])],
 'recuerda': [
  R('Factoría', 'Puesto comercial fortificado en una costa extranjera para comprar, vender y guardar mercadería.', 'El fuerte de Elmina.'),
  R('Monopolio', 'Control por el que un solo grupo puede comerciar un producto o usar una ruta.', 'Los permisos portugueses.'),
  R('Trata', 'Captura, venta y traslado forzado de personas para hacerlas trabajar sin libertad.', 'Cautivos embarcados en África.'),
  R('Alianza', 'Acuerdo entre grupos que se apoyan para lograr un objetivo que les conviene.', 'El trato con el Congo.')]}
L1['4'] = {'temas': [
 T('El largo viaje de la papa',
   reco('De los Andes a una mesa europea', 'La papa', ('Cultivo andino', '🏔️', 'pueblos de los Andes la cultivan desde hace miles de años', 'alimento andino'), ('Barco', '⛵', 'en el siglo XVI algunos barcos la llevan a España', 'una novedad'), ('Desconfianza', '🤨', 'muchos europeos la miran con recelo o la usan para animales', 'algo sospechoso'), ('Alimento básico', '🍲', 'siglos después sostiene a gran parte de la población', 'comida diaria')),
   orden('Ordená la historia de la papa hasta volverse comida habitual.', ['Se cultiva en los Andes', 'Cruza el océano en barcos', 'Muchos europeos desconfían de ella', 'Se vuelve un alimento básico']),
   ('Intercambio colombino', 'Traslado de plantas, animales, personas y enfermedades entre América y el resto del mundo a partir de 1492.'),
   'El intercambio cambió la alimentación de medio planeta. Sin América no habría tomates en la salsa italiana ni cacao en el chocolate europeo. A la inversa, América recibió trigo, vacas, caballos y caña de azúcar. Algunos cambios enriquecieron la comida de muchas personas; otros transformaron paisajes enteros y quitaron tierras a quienes las cultivaban.',
   ['Fue en los dos sentidos.', 'Cambió dietas y paisajes.', 'Tuvo beneficios y daños.']),
 T('Dos mares comparados',
   tabla('Dónde pasaba el gran comercio', ['Aspecto', 'Mediterráneo', 'Atlántico'], [['Antes de 1492', 'centro de las rutas europeas', 'navegación sobre todo costera'], ['Productos', 'especias y sedas de Oriente', 'plata, azúcar y personas cautivas'], ['Puertos destacados', 'Venecia y Génova', 'Sevilla, Lisboa y luego Amberes']], 'El nuevo eje se sumó al anterior y le quitó protagonismo.'),
   clas('Ubicá cada elemento en el mar que le corresponde.', ['Mediterráneo', 'Atlántico'], [['Galeras venecianas rumbo a Alejandría', 0], ['Barcos con plata americana hacia Sevilla', 1], ['Mercaderes genoveses en el mar Negro', 0], ['Flotas que cruzan hacia el Caribe', 1]]),
   ('Metrópoli', 'Reino que gobierna territorios lejanos y organiza su economía para obtener de ellos riquezas y productos.'),
   'El cambio no fue de un día para otro. Venecia siguió comerciando con Oriente durante el siglo XVI. Pero la plata que llegaba de América, la nueva ruta a Asia y las plantaciones movieron cada vez más dinero por el océano. Con el tiempo, puertos y países del Atlántico europeo pasaron a tener el papel principal.',
   ['El Mediterráneo siguió activo.', 'El océano ganó peso.', 'Cambiaron los puertos líderes.']),
 T('La vuelta al mundo y otros hitos',
   linea(('Se firma el Tratado de Tordesillas', 1494, '📜'), ('Cabral llega a la costa de Brasil', 1500, '🌴'), ('Balboa ve el océano Pacífico', 1513, '🌊'), ('Vuelve la nave que dio la vuelta al mundo', 1522, '🌐')),
   eleg('Elegí la opción que corresponde.', [('La expedición iniciada por Magallanes volvió en 1522. ¿Quién la completó?', ['Juan Sebastián Elcano', 'Bartolomé Dias', 'Cristóbal Colón'], 'Magallanes murió en el viaje.'), ('Balboa vio el Pacífico en 1513. ¿Qué confirmó esto?', ['Que había otro océano más allá', 'Que América era una isla chica', 'Que Asia estaba pegada'], 'Del otro lado había un mar enorme.'), ('Cabral llegó a Brasil en 1500. ¿Para qué reino navegaba?', ['Portugal', 'Castilla', 'Inglaterra'], 'Por eso allí se habla portugués.')]),
   ('Circunnavegación', 'Viaje por mar que rodea por completo la Tierra y termina regresando al punto desde donde había partido.'),
   'La expedición que encabezó Magallanes salió de España en 1519 con cinco naves y más de doscientos hombres. Tres años después volvió una sola, con menos de veinte. Demostró en la práctica que se podía rodear el planeta y mostró que el océano Pacífico era mucho más grande de lo que se imaginaba en Europa.',
   ['Fue un viaje muy duro.', 'Lo terminó Elcano.', 'Mostró el tamaño del planeta.'])],
 'recuerda': [
  R('Intercambio colombino', 'Traslado de plantas, animales, personas y enfermedades entre continentes a partir de 1492.', 'La papa en Europa.'),
  R('Economía atlántica', 'Red que unió Europa, África y América por el océano con productos y personas.', 'La plata hacia Sevilla.'),
  R('Metrópoli', 'Reino que gobierna territorios lejanos para obtener de ellos riquezas y productos.', 'Castilla y sus dominios.'),
  R('Circunnavegación', 'Viaje por mar que rodea toda la Tierra y regresa al punto de partida.', 'El regreso de Elcano.')]}

ACT1 = {
'1': [
 CLA('[[esquema]] Clasificá cada motivo para salir a navegar.', ['Económico', 'Religioso', 'Político'], [('conseguir pimienta sin revendedores', 0), ('bautizar a otros pueblos', 1), ('ganar poder frente al reino vecino', 2), ('encontrar minas de oro', 0), ('enviar frailes a tierras lejanas', 1)], 'Los motivos se combinaban.'),
 MC('[[comparar]] ¿Qué explicación sobre los viajes es más completa?', ['A: | «Navegaron solo por | curiosidad.»', 'B: | «Había negocios, fe | y apoyo real.»', 'C: | «Se perdieron y | llegaron sin querer.»'], 'B: | «Había negocios, fe | y apoyo real.»', 'Reúne varias causas.', 'analizar'),
 FB('El extremo sur de África fue rodeado en 1488 por Bartolomé ___.', ['Dias', 'Díaz'], 'Abrió el paso al Índico.'),
 KWIA('Un joven dice que Colón quería demostrar que la Tierra era redonda. Corregí esa idea.', 'La gente instruida ya sabía que era redonda; Colón quería llegar a Asia por el oeste para comerciar y obtener riquezas, y creía que la distancia era corta.', 'Se valora que diga que la forma ya se conocía y explique el objetivo real del viaje.')],
'2': [
 ORD('[[etapas]] Ordená cómo un piloto estimaba su latitud.', ['Elegir el astro que va a observar', 'Medir su altura con el astrolabio', 'Consultar las tablas', 'Anotar la latitud en el cuaderno'], 'Primero se observa y después se calcula.'),
 UNI('[[causas]] Uní cada problema en alta mar con la herramienta que ayudaba.', [('No se sabe dónde queda el norte', 'La brújula'), ('No se sabe cuán al sur se está', 'El astrolabio'), ('Se necesita reconocer un puerto', 'El portulano')], 'Cada herramienta resolvía algo.'),
 MC('Un barco debe avanzar aunque el viento venga casi de frente. ¿Qué le conviene?', ['Velas triangulares y navegar en zigzag', 'Bajar todas las velas', 'Esperar que el mar lo empuje'], 'Velas triangulares y navegar en zigzag', 'La carabela lo permitía.'),
 TF('Los mapas del siglo XVI eran secretos valiosos porque mostraban rutas que otros reinos querían conocer.', 'Verdadero', 'Daban ventaja en el comercio.')],
'3': [
 TAP('[[error]] Tocá la anotación equivocada sobre Asia y África.', ['En el océano Índico se comerciaba antes de 1498.', 'Portugal conquistó toda la India en pocos meses.', 'En el Congo gobernaba un rey con quien se negoció.'], 1, 'Dominó algunos puertos, no todo el territorio.'),
 CLA('[[esquema]] Separá las formas de relación.', ['Acuerdo', 'Imposición'], [('un rey local autoriza un depósito', 0), ('bombardear una ciudad costera', 1), ('intercambiar telas por marfil', 0), ('obligar a comprar un permiso para navegar', 1)], 'Convivieron el trato y la fuerza.'),
 MC('Una compañía de mercaderes es la única autorizada a traer un producto. ¿Qué tiene?', ['Un monopolio', 'Una bitácora', 'Una confederación'], 'Un monopolio', 'Nadie más puede comerciarlo.'),
 FB('El fuerte portugués levantado en la costa africana para comerciar oro fue ___.', ['Elmina', 'San Jorge de la Mina'], 'Se construyó en 1482.')],
'4': [
 MC('[[comparar]] ¿Qué frase describe mejor la nueva economía del océano?', ['A: | «Benefició por igual | a todos.»', 'B: | «Unió continentes de | forma muy desigual.»', 'C: | «No movió personas, | solo cosas.»'], 'B: | «Unió continentes de | forma muy desigual.»', 'Hubo ganancias y enormes daños.', 'analizar'),
 UNI('[[causas]] Uní cada traslado con su efecto.', [('Llega el caballo a las llanuras americanas', 'Cambia la forma de moverse y cazar'), ('Llega el maíz a África', 'Aparece un cultivo alimenticio nuevo'), ('Llega la plata americana a Europa', 'Circula mucha más moneda')], 'Cada viaje tuvo consecuencias.'),
 ORD('[[etapas]] Ordená un circuito atlántico posible.', ['Un barco sale de Europa con mercadería', 'En África embarcan personas cautivas', 'En América las obligan a trabajar', 'Los productos viajan hacia Europa'], 'El recorrido unía tres continentes.'),
 KWIA('Alguien dice que el intercambio colombino solo trajo cosas buenas. Respondele con un ejemplo positivo y uno negativo.', 'Llevó alimentos como la papa a otros continentes, pero también enfermedades a América, pérdida de tierras y traslado forzado de personas.', 'Se valora que dé un beneficio y un daño concretos.')],
'5': [
 escape(MC('Relámpago. ¿Qué tratado repartió zonas del océano en 1494?', ['Tordesillas', 'Augsburgo', 'Westfalia'], 'Tordesillas', 'Lo firmaron Portugal y Castilla.')),
 MEM('Relámpago. Uní cada navegante con su hazaña.', [('Dias', 'sur de África'), ('Gama', 'India'), ('Colón', 'Caribe'), ('Elcano', 'vuelta al mundo')], 'Cada uno en su ruta.'),
 sopa(['PUERTO', 'BRUJULA', 'RUTA', 'ESPECIA', 'MAPA', 'VELA'], 'Encontrá seis palabras de la misión.', 'Navegación.'),
 TF('Relámpago. En el océano Índico no existía comercio antes de la llegada europea.', 'Falso', 'Era un comercio muy antiguo.', 'error')]}

EX1 = [
 [1, MC('Un particular firma con la corona cómo se repartirán las ganancias de un viaje. ¿Qué firma?', ['Una capitulación', 'Una indulgencia', 'Una bitácora'], 'Una capitulación', 'Era un contrato con la corona.')],
 [1, CLA('Separá a cada protagonista según el reino para el que actuó.', ['Portugal', 'Castilla'], [('Vasco da Gama', 0), ('Cristóbal Colón', 1), ('el príncipe Enrique', 0), ('la reina Isabel', 1)], 'Cada reino tuvo sus figuras.')],
 [1, FB('El acuerdo de 1494 que trazó una línea en el océano fue el Tratado de ___.', ['Tordesillas'], 'Lo firmaron dos reinos.')],
 [2, UNI('Uní cada término con su significado.', [('carabela', 'barco ágil'), ('bitácora', 'cuaderno de viaje'), ('cartógrafo', 'quien dibuja mapas')], 'Vocabulario de la navegación.')],
 [2, MC('Un globo terráqueo de Europa no tiene América. ¿Cuál es la fecha posible?', ['1492', '1600', '1700'], '1492', 'Es anterior a que se difundiera el viaje.')],
 [2, TF('La brújula indicaba al piloto la distancia exacta que faltaba para llegar.', 'Falso', 'Solo señalaba el norte.')],
 [3, ORD('Ordená estos hechos del más antiguo al más reciente.', ['Toma de Ceuta', 'Cabo del sur de África', 'Llegada a la India', 'Conquista de Malaca'], 'De 1415 a 1511.')],
 [3, SA('Un reino levanta un puesto con muros en una costa lejana para comprar y guardar mercadería. ¿Cómo se llama ese puesto?', ['factoría', 'factoria', 'una factoría', 'una factoria'], 'Era la base del comercio portugués.')],
 [3, MC('¿Por qué un mercader de la India podía rechazar a los portugueses?', ['Imponían condiciones con sus cañones', 'No sabían navegar en el mar', 'Regalaban toda su mercadería'], 'Imponían condiciones con sus cañones', 'Alteraban un comercio antiguo.')],
 [4, UNI('Uní cada producto con su lugar de origen.', [('papa', 'Andes'), ('trigo', 'Europa y Asia'), ('cacao', 'Mesoamérica')], 'Antes de 1492 no se conocían en el otro lado.')],
 [4, FB('El viaje que rodea toda la Tierra y vuelve al inicio se llama ___.', ['circunnavegación', 'circunnavegacion'], 'La completó Elcano.')],
 [4, CLA('Separá lo que cruzó hacia América y hacia Europa.', ['Hacia América', 'Hacia Europa'], [('caballos', 0), ('tomate', 1), ('vacas', 0), ('cacao', 1)], 'El intercambio fue en ambos sentidos.')]]

CAR1 = {
'1': car(['¿Qué buscaban Portugal y Castilla cuando salieron al océano?', 'Escribí un pedido breve a un rey del siglo XV para que financie un viaje, con dos argumentos.', 'Compará la ruta portuguesa con la castellana y explicá en qué coincidía su objetivo.', 'Un sabio de 1485 rechaza el plan de Colón porque calcula que Asia queda muchísimo más lejos. Explicá quién tenía razón sobre la distancia y por qué.'],
   ['Buscaban especias, oro, nuevos mercados, difundir su fe y aumentar el poder de la corona.', 'El pedido debe explicar la ruta y prometer beneficios como riquezas, comercio o prestigio para el reino.', 'Portugal fue rodeando África y Castilla cruzó al oeste; ambos querían llegar a Asia.', 'Tenía razón el sabio: la distancia era mucho mayor y sin América las provisiones no habrían alcanzado.']),
'2': car(['¿Qué instrumentos usaban los pilotos para orientarse en el mar?', 'Escribí tres anotaciones de bitácora de un viaje inventado, con rumbo, distancia y una señal observada.', 'Compará un mapa antiguo con un mapa actual y anotá qué puede haber cambiado y por qué.', 'Un piloto se equivoca cada día en cinco leguas durante veinte días seguidos sin corregirlo. Calculá el error total y explicá qué riesgo corre.'],
   ['Usaban la brújula, el astrolabio, los portulanos y la observación del sol y las estrellas.', 'Cada anotación debe indicar rumbo, distancia aproximada y algo observado, como aves o ramas.', 'Cambian las costas dibujadas, los nombres y el centro, porque hoy hay mediciones y otros puntos de vista.', 'Son cien leguas de error; puede no encontrar la isla buscada y quedarse sin agua ni comida.']),
'3': car(['¿Qué era una factoría y para qué la usaban los portugueses?', 'Armá un cuadro con tres lugares de África o Asia y anotá qué se buscaba en cada uno.', 'Compará cómo vivirían la llegada de un barco portugués un rey aliado y una persona capturada.', 'El rey del Congo se bautiza, comercia con Portugal y luego protesta porque los traficantes esclavizan a su gente. Explicá qué muestra esta situación sobre la alianza.'],
   ['Era un puesto fortificado para comprar, vender y guardar mercadería sin ocupar todo el territorio.', 'Por ejemplo: Elmina, oro; Calicut, especias; Malaca, el control de un paso entre mares.', 'El rey podía ganar armas y prestigio; la persona capturada perdía la libertad, su familia y su tierra.', 'Muestra que no era una relación pareja: había acuerdo, pero los intereses portugueses dañaban al reino africano.']),
'4': car(['¿Qué se conoce como intercambio colombino?', 'Elegí una comida de tu casa e indicá qué ingredientes vinieron de América y cuáles de otros continentes.', 'Compará el comercio del Mediterráneo con el del Atlántico y señalá un cambio.', 'En 1590 llegan a Sevilla barcos cargados de plata americana, mientras en los Andes miles trabajan por turnos en las minas. Explicá cómo se conectan ambos hechos.'],
   ['Es el traslado de plantas, animales, personas y enfermedades entre continentes desde 1492.', 'Por ejemplo, en una pizza el tomate es americano y el trigo y el queso vienen de Europa o Asia.', 'El Mediterráneo llevaba sobre todo bienes de Oriente; el Atlántico sumó plata, azúcar y personas cautivas.', 'La plata que enriquecía a la corona salía del trabajo forzado: la ganancia europea tenía un costo humano americano.'])}

# ===== MISIÓN 6 · CONQUISTA Y ENCUENTRO DE MUNDOS EN AMÉRICA
L2 = {}
L2['1'] = {'temas': [
 T('Las paradas del primer viaje',
   reco('El viaje de 1492', 'La flota', ('Palos', '⚓', 'salen dos carabelas y una nao con unos noventa hombres', 'una flota'), ('Canarias', '🛠️', 'se reparan las naves y se cargan provisiones', 'una escala'), ('Guanahaní', '🏝️', 'tras semanas de viaje ven tierra y desembarcan en una isla habitada', 'un desembarco'), ('Regreso', '🏰', 'al año siguiente Colón informa a los reyes con objetos y personas', 'una noticia')),
   orden('Ordená las etapas del primer viaje de Colón.', ['Salida desde el puerto de Palos', 'Escala en las islas Canarias', 'Llegada a una isla habitada', 'Informe ante los reyes']),
   ('Escala', 'Parada que hace una nave durante un viaje largo para reparar, descansar o cargar agua y alimentos.'),
   'El viaje combinó preparación y suerte. Las naves siguieron desde Canarias los vientos que soplan hacia el oeste, que Colón supo aprovechar. La tripulación llegó a inquietarse por la duración. En la isla los recibieron los lucayos, que hablaban una lengua emparentada con la de los taínos. Varios fueron llevados a España sin haberlo elegido.',
   ['Salieron de Palos.', 'Aprovecharon los vientos.', 'Llegaron a tierras habitadas.']),
 T('Por qué hubo malentendidos',
   causas('Un diálogo muy difícil', [('Ninguno conocía la lengua del otro', 'social'), ('Los europeos creían estar cerca de Asia', 'tecnológica'), ('Buscaban oro y preguntaban por él con gestos', 'económica'), ('Daban por tomada la tierra en nombre de sus reyes', 'política')], ['Interpretaciones erradas', 'Personas llevadas como intérpretes', 'Conflictos']),
   mx('Tocá las causas reales de malentendidos en el primer contacto.', '[[No compartían ninguna lengua|1]] [[Tenían ideas distintas sobre la propiedad|1]] [[Se habían escrito cartas antes|0]] [[Los recién llegados creían estar en Asia|1]] [[Ambos conocían los mismos mapas|0]]'),
   ('Toma de posesión', 'Ceremonia por la que los europeos declaraban que una tierra pasaba a pertenecer a su rey, sin consultar a quienes vivían allí.'),
   'Cuando dos grupos no comparten lengua ni costumbres, cada uno interpreta al otro desde lo que ya conoce. Colón anotó que los isleños serían fáciles de convertir y de someter. Los habitantes, por su parte, no podían imaginar que una ceremonia con banderas pretendía cambiar de dueño sus islas. Los textos que quedaron cuentan sobre todo una de las partes.',
   ['Faltaba una lengua común.', 'Cada uno interpretaba a su modo.', 'La posesión no fue consultada.']),
 T('Del Caribe al continente',
   linea(('Comienza la conquista de Cuba', 1511, '🏝️'), ('Solís llega al Río de la Plata', 1516, '⛵'), ('Cortés desembarca en México', 1519, '🌵'), ('Pizarro captura al Inca', 1532, '🏔️')),
   eleg('Elegí la respuesta correcta.', [('Las islas del Caribe fueron la primera base europea. ¿Para qué sirvieron después?', ['Para lanzar expediciones al continente', 'Para abandonar la navegación', 'Para volver a la Edad Media'], 'Desde allí salieron las huestes.'), ('Cortés desembarcó en 1519. ¿A qué siglo corresponde?', ['XVI', 'XV', 'XVII'], 'Del 1501 al 1600 es el siglo XVI.'), ('¿Qué ocurrió primero?', ['La conquista de Cuba', 'La captura del Inca', 'La llegada de Cortés a México'], '1511 es la fecha más antigua.')]),
   ('Conquista', 'Ocupación de un territorio y sometimiento de su población mediante la fuerza, acompañada de la imposición de un gobierno.'),
   'En los primeros veinte años los europeos se instalaron en las islas mayores del Caribe, donde obligaron a la población a buscar oro y a cultivar. Desde allí partieron nuevas expediciones hacia el continente, a veces sin permiso claro. En menos de medio siglo cayeron los dos Estados más poderosos de América, aunque otras regiones resistieron mucho más tiempo.',
   ['El Caribe fue la base.', 'Luego avanzaron al continente.', 'No todo se conquistó a la vez.'])],
 'recuerda': [
  R('Lucayos', 'Pueblo de las islas Bahamas que recibió a Colón en 1492 y hablaba una lengua emparentada con el taíno.', 'Los habitantes de Guanahaní.'),
  R('Toma de posesión', 'Ceremonia que declaraba una tierra propiedad de un rey sin consultar a sus habitantes.', 'Banderas en la playa.'),
  R('Conquista', 'Ocupación de un territorio y sometimiento de su población mediante la fuerza.', 'La caída de Tenochtitlan.'),
  R('Escala', 'Parada de una nave para reparar, descansar o cargar provisiones durante un viaje.', 'Las islas Canarias.')]}
L2['2'] = {'temas': [
 T('Por qué Tlaxcala se sumó',
   causas('La decisión de Tlaxcala', [('Llevaba años enfrentada con los mexicas', 'política'), ('Sufría el bloqueo de productos como la sal', 'económica'), ('Había combatido a los recién llegados y sufrido bajas', 'social')], ['Tropas aliadas', 'Refugio para Cortés', 'Privilegios pedidos']),
   clas('Ubicá qué podía ganar y qué podía arriesgar Tlaxcala.', ['Posible ganancia', 'Riesgo'], [['Librarse de un viejo enemigo', 0], ['Quedar sometida a un nuevo poder', 1], ['Conservar tierras y ciertos derechos', 0], ['Perder guerreros en campañas lejanas', 1]]),
   ('Agencia', 'Capacidad de las personas y los pueblos para decidir y actuar según sus intereses, aun en condiciones difíciles.'),
   'Los pueblos indígenas no fueron simples espectadores. Los tlaxcaltecas evaluaron su situación y decidieron aliarse, porque veían en los mexicas el peligro más cercano. Después reclamaron a la corona española que reconociera sus servicios, y lograron algunos privilegios. Ninguno de los dos aliados podía saber cómo sería el gobierno colonial que vendría.',
   ['Decidieron según sus intereses.', 'Aportaron miles de guerreros.', 'No conocían el futuro.']),
 T('Resistencias largas',
   tabla('Tres regiones que no cayeron rápido', ['Región', 'Pueblo', 'Qué pasó'], [['Sur de Chile', 'mapuches', 'resistieron durante siglos y pactaron fronteras'], ['Selva de Petén', 'mayas itzá', 'su capital fue tomada recién en 1697'], ['Valles Calchaquíes', 'diaguitas', 'se levantaron varias veces hasta el siglo XVII']], 'La conquista fue un proceso desparejo, con avances y frenos.'),
   unir('Uní cada pueblo con su región.', [('mapuches', 'sur de Chile'), ('itzaes', 'selva de Petén'), ('diaguitas', 'valles Calchaquíes'), ('tlaxcaltecas', 'centro de México')]),
   ('Resistencia', 'Conjunto de acciones, armadas o no, con las que un pueblo se opone a quienes intentan dominarlo.'),
   'Donde no había un gobierno central, capturar a un jefe no alcanzaba para controlar a todos. Muchos pueblos usaron el conocimiento del terreno, incorporaron el caballo y negociaron cuando les convenía. La resistencia no fue solamente militar: también se expresó en huidas, pleitos ante los tribunales y la decisión de conservar lenguas, creencias y costumbres.',
   ['Algunas duraron siglos.', 'Hubo formas armadas y no armadas.', 'El terreno fue importante.']),
 T('Cómo se armaba una hueste',
   reco('Una expedición de conquista', 'La hueste', ('Permiso', '✒️', 'un jefe firma con la corona qué puede conquistar y qué recibirá', 'un contrato'), ('Dinero', '🪙', 'el propio jefe y sus socios compran barcos, armas y caballos', 'una deuda'), ('Reclutamiento', '👥', 'se suman hombres que esperan una parte de lo que obtengan', 'un grupo armado'), ('Reparto', '⚖️', 'se distribuyen metales, tierras y encomiendas según el aporte', 'un botín repartido')),
   orden('Ordená cómo se organizaba una expedición de conquista.', ['Se acuerda un permiso con la corona', 'Se reúne dinero entre socios', 'Se reclutan los hombres', 'Se reparte lo obtenido']),
   ('Hueste', 'Grupo armado que un jefe reunía para una campaña, cuyos integrantes esperaban cobrar con parte de lo conquistado.'),
   'La mayoría de los conquistadores no eran soldados a sueldo de un ejército real. Eran hidalgos, artesanos, marineros o campesinos que arriesgaban lo que tenían con la esperanza de ascender. Muchos se endeudaban y pocos se hacían ricos. Ese modo de financiar las campañas explica en parte la presión por conseguir botín y mano de obra cuanto antes.',
   ['Se financiaba de forma privada.', 'La corona autorizaba.', 'El botín era la paga.'])],
 'recuerda': [
  R('Alianza', 'Acuerdo entre grupos que unen fuerzas para lograr un objetivo que les conviene a ambos.', 'Tlaxcala y los españoles.'),
  R('Hueste', 'Grupo armado reunido para una campaña, que esperaba cobrar con parte de lo conquistado.', 'Los hombres de Pizarro.'),
  R('Resistencia', 'Acciones armadas o no con las que un pueblo se opone a quienes quieren dominarlo.', 'Los mapuches del sur.'),
  R('Agencia', 'Capacidad de personas y pueblos para decidir y actuar según sus propios intereses.', 'La decisión de Tlaxcala.')]}
L2['3'] = {'temas': [
 T('Cómo avanzaba la viruela',
   reco('El camino de un brote', 'El virus', ('Llegada', '⛵', 'una persona enferma desembarca y contagia a quienes la rodean', 'un primer caso'), ('Aldea', '🛖', 'en pocos días se enferman muchas personas a la vez', 'un brote'), ('Camino', '🚶', 'quienes huyen o comercian llevan el mal a otros pueblos', 'una cadena'), ('Comunidad vacía', '🌾', 'no queda quien cuide, cocine ni siembre, y llega el hambre', 'una crisis total')),
   orden('Ordená cómo un brote terminaba en hambre.', ['Desembarca una persona enferma', 'Muchos enferman a la vez en la aldea', 'Los viajeros llevan el mal a otros pueblos', 'Nadie puede sembrar y llega el hambre']),
   ('Inmunidad', 'Defensa que el cuerpo desarrolla contra una enfermedad, por haberla tenido antes o por haber recibido una vacuna.'),
   'Las enfermedades fueron tan destructivas porque afectaban a casi todos al mismo tiempo. Sin adultos sanos, los enfermos quedaban sin agua ni comida y las cosechas se perdían. En los Andes la viruela se adelantó a Pizarro: mató al Inca Huayna Cápac antes de la conquista, y la pelea entre sus hijos dejó dividido al Estado.',
   ['No había defensas previas.', 'Enfermaban muchos juntos.', 'Llegaba antes que los conquistadores.']),
 T('Una isla en medio siglo',
   periodos('La Española antes de 1492', 'La Española hacia 1550', [('👥', 'Población originaria', 'numerosas aldeas taínas', 'quedan muy pocos taínos', 'c'), ('🌿', 'Trabajo', 'cultivos para la propia comunidad', 'trabajo forzado en minas y haciendas', 'c'), ('⛓️', 'Recién llegados', 'sin europeos ni africanos', 'colonos europeos y africanos esclavizados', 'c'), ('🌽', 'Alimentos', 'la mandioca es importante', 'la mandioca sigue siendo importante', 'p')]),
   periodos_x('La isla antes', 'La isla medio siglo después', [('🗣️', 'Lengua dominante', 'el taíno', 'el castellano', 'c'), ('🛖', 'Poder', 'caciques propios', 'autoridades españolas', 'c'), ('🌊', 'Geografía', 'una isla del Caribe', 'una isla del Caribe', 'p'), ('🍠', 'Saberes', 'se cultiva con montículos', 'algunas técnicas de cultivo se mantienen', 'p')]),
   ('Encomienda', 'Sistema por el que la corona asignaba a un español un grupo de indígenas que debía tributarle o trabajar para él.'),
   'La isla donde hoy están Haití y República Dominicana muestra con crudeza lo ocurrido. La búsqueda de oro separó familias y alejó a la gente de sus cultivos, y después llegaron las epidemias. En pocas décadas la población taína se derrumbó. Aun así, palabras como hamaca y canoa, además de saberes y descendientes, llegan hasta hoy.',
   ['La caída fue muy rápida.', 'Influyeron trabajo y enfermedad.', 'Quedaron herencias taínas.']),
 T('Por qué las cifras no coinciden',
   causas('Cifras que se discuten', [('No existía un censo de toda América antes de 1492', 'tecnológica'), ('Algunos cronistas exageraban para denunciar o para lucirse', 'política'), ('Los registros de tributo contaban familias y no personas', 'económica')], ['Estimaciones distintas', 'Debate entre especialistas', 'Acuerdo en la gran caída']),
   bcomp('Completá con la palabra que corresponde.', 'Una cifra calculada a partir de indicios se llama [[estimación]].', 'La enfermedad que mató a Huayna Cápac habría sido la [[viruela]].', 'El sistema que asignaba indígenas a un español era la [[encomienda]].'),
   ('Estimación', 'Cálculo aproximado de una cantidad que no se puede contar con exactitud, hecho a partir de indicios y registros.'),
   'Quienes investigan calculan la población de 1492 con métodos diferentes, y por eso sus resultados van desde algunas decenas de millones hasta cifras bastante mayores o menores. La discusión sobre el número no pone en duda lo central: en el siglo posterior hubo una caída enorme. Decir de dónde sale cada cifra es parte de trabajar con rigor.',
   ['No hubo censos completos.', 'Se calcula con indicios.', 'La gran caída está comprobada.'])],
 'recuerda': [
  R('Despoblación', 'Disminución muy grande de los habitantes de un territorio por muertes, huidas y menos nacimientos.', 'Aldeas taínas vacías.'),
  R('Inmunidad', 'Defensa del cuerpo contra una enfermedad que ya tuvo o contra la que fue vacunado.', 'Quien ya pasó viruela.'),
  R('Encomienda', 'Asignación de indígenas a un español para que le tributaran o trabajaran para él.', 'El reparto en las islas.'),
  R('Estimación', 'Cálculo aproximado hecho a partir de indicios cuando no se puede contar con exactitud.', 'La población de 1492.')]}
L2['4'] = {'temas': [
 T('Voces que cuestionaron',
   tabla('Tres religiosos ante la conquista', ['Quién', 'Dónde habló', 'Qué planteó'], [['Antonio de Montesinos', 'Santo Domingo, 1511', 'los colonos cometían una grave injusticia'], ['Francisco de Vitoria', 'Universidad de Salamanca', 'los indígenas eran dueños de sus tierras'], ['Bartolomé de las Casas', 'América y la corte', 'había que abandonar la violencia']], 'Desde dentro del propio reino se discutió si la conquista era justa.'),
   eleg('Elegí quién corresponde a cada caso.', [('Desde una cátedra universitaria discute con qué derecho se ocupan tierras ajenas.', ['Vitoria', 'Pizarro', 'Solís'], 'Enseñaba en Salamanca.'), ('En un sermón de 1511 acusa a los colonos de su propia parroquia.', ['Montesinos', 'Sepúlveda', 'Cortés'], 'Predicó en Santo Domingo.'), ('Cruza muchas veces el océano para pedir leyes que protejan a los indígenas.', ['Las Casas', 'Magallanes', 'Vespucio'], 'Dedicó su vida a esa causa.')]),
   ('Derecho de gentes', 'Conjunto de principios que se consideraban válidos para todos los pueblos y que limitaban lo que un gobierno podía hacerles.'),
   'Las críticas no detuvieron la conquista, pero obligaron a la corona a justificarla y a dictar normas. Vitoria sostuvo que ni el papa ni el emperador eran dueños del mundo entero. Esas reflexiones se consideran antecedentes de ideas actuales sobre las relaciones entre pueblos. Las personas indígenas también presentaron quejas y juicios para defender sus tierras.',
   ['Hubo críticas internas.', 'Se discutieron los derechos.', 'Las normas se cumplieron poco.']),
 T('¿Alcanza una buena intención?',
   balanza('¿Querer evangelizar permitía hacer la guerra?', [('La corona tenía permiso del papa para predicar', 'favor', 1), ('Algunos creían que sin poder no habría predicación', 'favor', 1), ('Una fe aceptada por miedo no es una elección', 'contra', 2), ('Los pueblos tenían gobiernos y bienes propios', 'contra', 2)]),
   balanza_x('¿Era aceptable someter a un pueblo para enseñarle una fe?', [('Quienes lo defendían decían salvar almas', 'favor', 1), ('Se sostenía que así habría orden', 'favor', 1), ('La violencia contradecía lo que se predicaba', 'contra', 2), ('Cada persona tiene razón para decidir', 'contra', 2)]),
   ('Justificación', 'Conjunto de razones con las que alguien intenta mostrar que una acción fue correcta o necesaria.'),
   'En Valladolid no se preguntaba si había que difundir el cristianismo, porque casi todos allí lo daban por hecho. Se discutía el método y qué tipo de seres humanos eran los otros. Analizar una justificación exige separar lo que se afirma de las pruebas que se presentan, y preguntarse a quién beneficia que se la acepte como verdadera.',
   ['Se discutía el método.', 'Hay que pedir pruebas.', 'Conviene ver quién se beneficia.']),
 T('Desarmar un argumento',
   marcar('Las partes de un razonamiento', ('Una defensa de la guerra', '{{Esos pueblos tienen costumbres que rechazamos|premisa}}, {{por lo tanto son inferiores|salto sin prueba}}, {{así que podemos someterlos|conclusión}}.', 'Que alguien sea distinto no demuestra que valga menos.'), ('Una respuesta', '{{Tienen lenguas, leyes y ciudades|datos}}, {{eso muestra que razonan|inferencia}}, {{deben ser tratados como libres|conclusión}}.', 'La conclusión se apoya en hechos observables.')),
   bcomp('Completá el análisis.', 'La frase de la que parte un razonamiento se llama [[premisa]].', 'La idea a la que se quiere llegar es la [[conclusión]].', 'Juzgar a otros solo con las costumbres propias es [[etnocentrismo]].'),
   ('Premisa', 'Afirmación que se toma como punto de partida de un razonamiento y sobre la cual se apoya lo que se concluye.'),
   'Muchos argumentos parecen sólidos hasta que se miran de a una sus partes. Si una premisa es falsa, o si la conclusión no se desprende de ella, el razonamiento falla. Esta herramienta sirve para leer los textos del siglo XVI y también los mensajes actuales que presentan a un grupo entero como peligroso o inferior sin aportar pruebas.',
   ['Separar premisa y conclusión.', 'Buscar saltos sin prueba.', 'Aplicarlo también hoy.'])],
 'recuerda': [
  R('Junta de Valladolid', 'Reunión de 1550 para debatir si era justa la guerra contra los indígenas antes de evangelizar.', 'El duelo de posturas.'),
  R('Derecho de gentes', 'Principios considerados válidos para todos los pueblos, que limitaban lo que un gobierno podía hacerles.', 'Las clases de Vitoria.'),
  R('Premisa', 'Afirmación que sirve de punto de partida a un razonamiento y sostiene la conclusión.', 'Tienen leyes propias.'),
  R('Justificación', 'Razones con las que alguien intenta mostrar que una acción fue correcta o necesaria.', 'El motivo de evangelizar.')]}

ACT2 = {
'1': [
 CLA('[[esquema]] Separá lo que Europa sabía de lo que ignoraba en 1492.', ['Sabía', 'Ignoraba'], [('que la Tierra era redonda', 0), ('que había un continente en el camino', 1), ('que en Asia había especias', 0), ('cuántos pueblos vivían al otro lado', 1)], 'Parte del viaje se basó en un error.'),
 MC('[[comparar]] ¿Qué expresión muestra la mirada de los habitantes de las islas?', ['A: | «Descubrimos una | tierra sin dueño.»', 'B: | «Llegaron extraños | a nuestra tierra.»', 'C: | «Fundamos el primer | lugar poblado.»'], 'B: | «Llegaron extraños | a nuestra tierra.»', 'Reconoce que ya había habitantes.', 'analizar'),
 FB('La primera isla americana en la que desembarcó Colón era llamada ___.', ['Guanahaní', 'Guanahani'], 'Está en las Bahamas.'),
 KWIA('Una placa dice que en 1492 se descubrió una tierra vacía. Proponé una corrección y explicá tus razones.', 'En 1492 europeos llegaron a tierras habitadas por millones de personas con sus culturas; para Europa fue desconocido, pero no estaba vacía.', 'Se valora que mencione a los habitantes y distinga el punto de vista europeo.')],
'2': [
 ORD('[[etapas]] Ordená la caída de la capital mexica.', ['Los españoles desembarcan en la costa', 'Suman aliados en el camino', 'Una epidemia golpea la ciudad', 'El asedio termina con la rendición'], 'Fue un proceso de dos años.'),
 UNI('[[causas]] Uní cada situación con su consecuencia.', [('Dos hermanos se disputan el poder en los Andes', 'El Estado llega debilitado'), ('Un pueblo no tiene un jefe único', 'Cuesta mucho más dominarlo'), ('Los mexicas cobran pesados tributos', 'Algunos pueblos buscan aliados')], 'El contexto previo pesó.'),
 MC('Un marinero vende su casa para sumarse a una campaña sin sueldo. ¿Qué espera recibir?', ['Una parte de lo que se obtenga', 'Un salario mensual del rey', 'Una beca para estudiar'], 'Una parte de lo que se obtenga', 'La hueste se pagaba con el botín.'),
 TF('Los pueblos aliados de los españoles actuaron según sus propios intereses y conflictos anteriores.', 'Verdadero', 'No formaban una sola nación.')],
'3': [
 TAP('[[error]] Tocá la anotación equivocada sobre la catástrofe.', ['La viruela encontró pueblos sin defensas previas.', 'El trabajo forzado no tuvo ninguna influencia.', 'Las cifras de población son estimaciones.'], 1, 'El trabajo forzado agravó muchísimo la mortalidad.'),
 CLA('[[esquema]] Clasificá cada causa de la caída.', ['Enfermedad', 'Acción humana'], [('sarampión', 0), ('turnos en las minas', 1), ('viruela', 0), ('quema de cultivos en la guerra', 1)], 'Las dos se potenciaron.'),
 MC('Un investigador calcula habitantes a partir de registros de tributos. ¿Qué debe aclarar?', ['Que es un cálculo aproximado y cómo lo hizo', 'Que es un conteo exacto de todos', 'Que ningún dato importa'], 'Que es un cálculo aproximado y cómo lo hizo', 'Así otros pueden revisarlo.'),
 FB('Las normas de 1542 que intentaron limitar la encomienda se llaman Leyes ___.', ['Nuevas'], 'Tuvieron mucha resistencia.')],
'4': [
 MC('[[comparar]] ¿Qué argumento respeta más la libertad de los otros?', ['A: | «Son distintos, así que | podemos mandar.»', 'B: | «Razonan y deben | decidir sin miedo.»', 'C: | «La fe se impone | con las armas.»'], 'B: | «Razonan y deben | decidir sin miedo.»', 'Reconoce su capacidad de decidir.', 'analizar'),
 UNI('[[causas]] Uní cada intervención con lo que provocó.', [('El sermón de 1511', 'Protestas de los colonos y nuevas leyes'), ('Las denuncias ante la corona', 'Normas para limitar abusos'), ('La convocatoria de 1550', 'Un debate sobre la guerra justa')], 'Las críticas tuvieron efectos.'),
 ORD('[[etapas]] Ordená cómo analizar un argumento.', ['Identificar qué quiere concluir', 'Buscar en qué afirmaciones se apoya', 'Revisar si hay pruebas', 'Decidir si la conclusión se sostiene'], 'Se examina antes de aceptar.'),
 KWIA('Alguien sostiene que la conquista fue justa porque los europeos tenían armas más fuertes. Respondele.', 'Tener más fuerza explica quién ganó, pero no demuestra que fuera justo; hay que preguntar por los derechos y la libertad de quienes fueron sometidos.', 'Se valora que distinga entre poder hacer algo y tener derecho a hacerlo.')],
'5': [
 escape(MC('Relámpago. ¿En qué ciudad se debatió en 1550 la guerra contra los indígenas?', ['Valladolid', 'Sevilla', 'Lisboa'], 'Valladolid', 'Allí se reunió la junta.')),
 MEM('Relámpago. Uní cada protagonista con su pista.', [('Malintzin', 'intérprete'), ('Atahualpa', 'Inca'), ('Montesinos', 'sermón'), ('Cortés', 'México')], 'Nombres de la conquista.'),
 sopa(['ALIADO', 'VIRUELA', 'HUESTE', 'ISLA', 'DEBATE', 'BOTIN'], 'Encontrá seis palabras de la misión.', 'Conquista.'),
 TF('Relámpago. Toda América quedó conquistada antes de 1540.', 'Falso', 'Muchas regiones resistieron durante siglos.', 'error')]}

EX2 = [
 [1, MC('Un grupo clava una bandera y declara que la isla es de su rey. ¿Qué hace?', ['Toma de posesión', 'Trueque', 'Circunnavegación'], 'Toma de posesión', 'No se consultaba a los habitantes.')],
 [1, CLA('Ubicá cada hecho respecto del primer viaje de 1492.', ['Antes', 'Después'], [('el cabo del sur de África', 0), ('la conquista de Cuba', 1), ('la toma de Constantinopla', 0), ('la captura de Atahualpa', 1)], 'El orden ayuda a entender el proceso.')],
 [1, FB('Las islas Canarias sirvieron a la flota como una ___ para reparar y cargar provisiones.', ['escala'], 'Fue la parada antes de cruzar.')],
 [2, UNI('Uní cada pueblo o persona con su actuación.', [('tlaxcaltecas', 'aliados contra los mexicas'), ('mapuches', 'larga resistencia'), ('Malintzin', 'traducción')], 'Hubo decisiones muy distintas.')],
 [2, MC('¿Por qué capturar al Inca tuvo un efecto tan grande en los Andes?', ['El poder estaba muy concentrado en él', 'No existía ningún gobierno', 'Era un comerciante sin seguidores'], 'El poder estaba muy concentrado en él', 'Era la cabeza del Estado.')],
 [2, TF('Las expediciones de conquista las pagaba siempre y por completo el tesoro del rey.', 'Falso', 'En general las financiaban particulares.')],
 [3, ORD('Ordená estos hechos del más antiguo al más reciente.', ['Sermón de Montesinos', 'Caída de Tenochtitlan', 'Leyes Nuevas', 'Debate de Valladolid'], 'De 1511 a 1550.')],
 [3, SA('Un colono recibe un grupo de indígenas que debe entregarle tributos y trabajo. ¿En qué sistema está?', ['encomienda', 'la encomienda', 'una encomienda'], 'La corona hacía la asignación.')],
 [3, MC('¿Qué afirmación sobre la población es la más cuidadosa?', ['Cayó muchísimo, aunque las cifras se discuten', 'Se contó exactamente a cada habitante', 'No cambió durante todo el siglo'], 'Cayó muchísimo, aunque las cifras se discuten', 'Distingue lo seguro de lo estimado.')],
 [4, UNI('Uní cada autor con su postura.', [('Sepúlveda', 'la guerra era justa'), ('Las Casas', 'había que convencer en paz'), ('Vitoria', 'tenían dominio sobre sus tierras')], 'El debate fue intenso.')],
 [4, FB('La afirmación de la que parte un razonamiento se llama ___.', ['premisa'], 'Sostiene la conclusión.')],
 [4, CLA('Separá hechos comprobables de juicios de valor.', ['Hecho', 'Juicio'], [('la junta se reunió en 1550', 0), ('sus costumbres eran despreciables', 1), ('tenían ciudades y leyes', 0), ('merecían ser mandados', 1)], 'Un buen argumento no confunde ambos.')]]

CAR2 = {
'1': car(['¿A dónde quería llegar Colón en 1492 y a dónde llegó en realidad?', 'Escribí cómo pudo contar un habitante de la isla la llegada de las naves a su familia.', 'Compará la palabra descubrimiento con la palabra conquista y explicá qué deja ver cada una.', 'Un marinero europeo y un isleño intercambian un gorro por algodón sin entender sus lenguas. Explicá por qué cada uno pudo interpretar algo distinto.'],
   ['Quería llegar a Asia y llegó a islas de un continente que Europa no conocía.', 'El relato debe mostrar sorpresa y describir naves, ropas u objetos desde la mirada del isleño.', 'Descubrimiento muestra la mirada europea; conquista señala la ocupación violenta de pueblos que ya estaban.', 'Sin lengua ni reglas comunes, uno pudo verlo como negocio y otro como regalo que crea un vínculo.']),
'2': car(['¿Por qué los españoles pudieron vencer a los mexicas a pesar de ser pocos?', 'Armá una línea de tiempo con 1519, 1521 y 1532 y anotá qué ocurrió en cada año.', 'Compará lo que pasó en México con lo que pasó en el sur de Chile y señalá una diferencia.', 'Un jefe indígena paga tributos pesados a otro pueblo y recibe a extranjeros armados que buscan apoyo. Explicá por qué podría aliarse y qué arriesga.'],
   ['Contaron con miles de aliados indígenas, una epidemia debilitó la ciudad y aprovecharon divisiones previas.', 'En 1519 desembarca Cortés, en 1521 cae Tenochtitlan y en 1532 Pizarro captura a Atahualpa.', 'En México cayó la capital en dos años; los mapuches resistieron durante siglos sin un centro único.', 'Puede librarse de su dominador, pero arriesga guerreros y quedar sometido a un poder nuevo.']),
'3': car(['¿Cuáles fueron las principales causas de la caída de la población originaria?', 'Explicá con un esquema cómo una enfermedad puede terminar provocando hambre en una aldea.', 'Compará la situación de los taínos antes y después de la llegada europea en dos aspectos.', 'Dos libros dan cifras muy distintas sobre la población de 1492, pero ambos hablan de una caída enorme. Explicá qué podés afirmar y qué no.'],
   ['Las enfermedades nuevas, la guerra, el trabajo forzado, el hambre y las huidas actuaron juntas.', 'Enferman muchos a la vez, nadie siembra ni cuida, se pierden cosechas y aumentan las muertes.', 'Antes cultivaban para sus aldeas con caciques propios; después trabajaban a la fuerza bajo autoridades españolas.', 'Se puede afirmar la gran caída; la cifra exacta no, porque son estimaciones hechas con métodos diferentes.']),
'4': car(['¿Qué se discutió en la Junta de Valladolid y quiénes representaron cada postura?', 'Escribí un argumento con dos premisas y una conclusión para defender los derechos de un pueblo.', 'Compará lo que sostenían Sepúlveda y Las Casas y anotá algo en lo que coincidían.', 'En el debate de 1550 hablan teólogos y juristas europeos sobre los indígenas, sin que ningún indígena participe. Explicá por qué es un problema.'],
   ['Si era justa la guerra para someterlos; Sepúlveda la defendía y Las Casas la rechazaba.', 'Por ejemplo: toda persona razona; ellos razonan; por lo tanto deben decidir libremente sobre su vida.', 'Uno aceptaba la fuerza y el otro no, pero ambos querían que se difundiera el cristianismo.', 'Se decide sobre sus vidas sin escucharlos, y faltan sus datos, razones y deseos para juzgar.'])}

guardar('contenido/historia-1/mision-5/mision-5.json', L1, ajustes=ajustes(ACT1, EX1, CAR1, 'Nivel jefe: Europa sale al océano'))
guardar('contenido/historia-1/mision-6/mision-6.json', L2, ajustes=ajustes(ACT2, EX2, CAR2, 'Nivel jefe: conquista y encuentro de mundos'))
