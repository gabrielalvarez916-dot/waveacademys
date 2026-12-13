# -*- coding: utf-8 -*-
# Geografía I (Avanzado, Año 2) · Misiones 3 y 4: lección interactiva (reemplaza al PDF), 4 actividades por nivel, 4 generales, examen y carpeta nueva.
# Escrito en sesión. La carpeta se reescribe (consignas para hacer en papel, sin referirse al PDF).
import sys, random
sys.path.insert(0, 'tools/interactiva'); from armar import *

AZ = random.Random(6134)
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
# ===== MISIÓN 3 · GLOBALIZACIÓN DE MERCADO
L1 = {}
L1['1'] = {'temas': [
 T('Un celular que viaja por el mundo',
   reco('La vuelta al mundo de un celular', 'El teléfono', ('Diseño', '✏️', 'un equipo lo diseña en la sede de la marca', 'un plano'), ('Piezas', '🔩', 'chips, pantalla y batería llegan de varios países', 'un montón de piezas'), ('Armado', '🏭', 'una fábrica, muchas veces en Asia, lo ensambla', 'un aparato'), ('Venta', '🛍️', 'se vende con la misma publicidad en muchos países', 'un producto')),
   orden('Ordená el recorrido habitual de un teléfono.', ['Se diseña el modelo', 'Se consiguen las piezas', 'Se arma en una fábrica', 'Se vende en muchos países']),
   ('Cadena global', 'Conjunto de etapas para fabricar y vender un producto, repartidas entre empresas y países diferentes.'),
   'Un objeto pequeño puede reunir trabajo de miles de personas que no se conocen. La marca suele quedarse con el diseño, el nombre y buena parte de la ganancia, mientras encarga el armado a otras empresas. Si una sola etapa se detiene, por un puerto cerrado o una fábrica sin energía, la demora se siente en tiendas de todo el planeta.',
   ['Cada etapa puede estar en otro país.', 'La marca controla el diseño.', 'Las etapas dependen entre sí.']),
 T('Acuerdos para comerciar',
   m('bloques_mapa'),
   m('bloques_mapa_x'),
   ('Bloque comercial', 'Acuerdo entre países, por lo general vecinos, para bajar los impuestos y facilitar el comercio entre ellos.'),
   'La globalización convive con acuerdos regionales. Varios gobiernos deciden cobrarse menos impuestos entre sí o fijar reglas comunes, y así sus empresas venden con más facilidad. Algunos bloques solo tratan temas de comercio y otros avanzan más, permitiendo que las personas circulen o usando una misma moneda. Entrar en un bloque trae ventajas y también compromisos.',
   ['Son acuerdos entre países.', 'Bajan trabas al comercio.', 'No todos se integran igual.']),
 T('Qué circula y cómo',
   tabla('Cuatro flujos', ['Flujo', 'Ejemplo', 'Velocidad'], [['Bienes', 'autos y frutas', 'días o semanas'], ['Capital', 'inversiones', 'segundos'], ['Información', 'videos y datos', 'instantánea'], ['Personas', 'migrantes y turistas', 'con controles']], 'No todo cruza las fronteras con la misma facilidad.'),
   clas('Ubicá cada ejemplo en el tipo de flujo.', ['Bienes o dinero', 'Información o personas'], [['Un contenedor con bananas', 0], ['Una videollamada entre dos continentes', 1], ['La compra de acciones de otra empresa', 0], ['Un estudiante que se va a vivir afuera', 1]]),
   ('Flujo', 'Movimiento continuo de mercaderías, dinero, datos o personas entre distintos lugares y regiones del mundo.'),
   'Mirar qué se mueve ayuda a entender la globalización sin reducirla a las compras. El dinero puede cambiar de país con un clic, una mercadería necesita barcos y aduanas, y una persona suele encontrar visas y controles. Esa diferencia muestra que el mundo no está igual de abierto para todo, y que las reglas favorecen unos movimientos más que otros.',
   ['Circulan bienes, dinero, datos y personas.', 'El dinero es el más veloz.', 'Las personas enfrentan más trabas.'])],
 'recuerda': [
  R('Globalización de mercado', 'Proceso por el que empresas producen, venden e invierten en muchos países como en un gran mercado.', 'Marcas presentes en todos lados.'),
  R('Cadena global', 'Etapas de un producto repartidas entre empresas y países diferentes del mundo.', 'El armado de un celular.'),
  R('Bloque comercial', 'Acuerdo entre países para bajar impuestos y facilitar el comercio entre sí.', 'El Mercosur.'),
  R('Flujo', 'Movimiento continuo de mercaderías, dinero, datos o personas entre distintos lugares.', 'Una inversión extranjera.')]}
L1['2'] = {'temas': [
 T('Hitos que achicaron las distancias',
   linea(('Se usa el primer barco con contenedores', 1956, '🚢'), ('Se envía el primer mensaje entre computadoras', 1969, '💻'), ('La web se abre al público', 1991, '🌐'), ('China entra a la organización del comercio', 2001, '🤝')),
   eleg('Elegí la respuesta correcta.', [('El contenedor se usó por primera vez en 1956. ¿A qué siglo corresponde?', ['XX', 'XIX', 'XXI'], 'Del 1901 al 2000.'), ('La web se abrió al público en 1991. ¿Qué facilitó?', ['Compartir información al instante', 'Construir los primeros puertos', 'Inventar la moneda'], 'Conectó personas y empresas.'), ('¿Qué ocurrió primero?', ['El barco con contenedores', 'La apertura de la web', 'El ingreso de China'], '1956 es la fecha más antigua.')]),
   ('Contenedor', 'Caja metálica de medidas iguales en todo el mundo que se traslada de barco a tren o camión sin vaciarla.'),
   'Ningún invento explica solo la globalización. Las cajas metálicas iguales redujeron el tiempo en los puertos; las computadoras y las redes permitieron coordinar fábricas lejanas; y los acuerdos entre gobiernos abrieron mercados que estaban cerrados. Cuando esos cambios se juntaron, producir en un continente y vender en otro dejó de ser una rareza.',
   ['El contenedor abarató el transporte.', 'Las redes permiten coordinar.', 'Las decisiones políticas abrieron mercados.']),
 T('Por qué conviene fabricar lejos',
   causas('Fabricar lejos', [('Mover mercadería por barco cuesta poco', 'tecnológica'), ('Los salarios son muy distintos entre países', 'económica'), ('Muchos gobiernos bajaron impuestos a la importación', 'política'), ('Las redes permiten controlar la producción a distancia', 'tecnológica')], ['Fábricas en otros continentes', 'Productos más baratos', 'Dependencia entre países']),
   clas('Ubicá cada causa según el área.', ['Transporte y comunicación', 'Dinero y reglas'], [['Barcos cada vez más grandes', 0], ['Menos impuestos para importar', 1], ['Internet de alta velocidad', 0], ['Libertad para invertir en otro país', 1]]),
   ('Finanzas', 'Actividades relacionadas con conseguir, prestar, invertir y mover dinero entre las personas, las empresas y los países.'),
   'Las empresas comparan costos en muchos lugares antes de decidir dónde producir. Si el transporte es barato y la información llega al instante, una diferencia de salarios o de impuestos puede pesar más que la distancia. A eso se suma que el dinero para construir una planta se puede conseguir y enviar desde otro país con relativa facilidad.',
   ['Se comparan costos.', 'La distancia pesa menos.', 'El dinero viaja para invertir.']),
 T('Antes y ahora',
   periodos('Comprar ropa hacia 1960', 'Comprar ropa hoy', [('🧵', 'Dónde se cose', 'muchas veces en el propio país', 'muchas veces en otro continente', 'c'), ('🛒', 'Cómo se compra', 'en el negocio', 'en el negocio o por internet', 'c'), ('👕', 'Para qué sirve', 'vestirse', 'vestirse', 'p'), ('🧑‍🏭', 'Quién la hace', 'trabajadoras y trabajadores', 'trabajadoras y trabajadores', 'p')]),
   periodos_x('Una carta a otro país hacia 1970', 'Un mensaje hoy', [('⏱️', 'Demora', 'días o semanas', 'segundos', 'c'), ('📨', 'Soporte', 'papel', 'pantalla', 'c'), ('🗣️', 'Objetivo', 'comunicarse con alguien lejos', 'comunicarse con alguien lejos', 'p'), ('🌍', 'Distancia', 'los kilómetros son los mismos', 'los kilómetros son los mismos', 'p')]),
   ('Compresión del espacio', 'Sensación de que las distancias se acortan porque viajar y comunicarse lleva cada vez menos tiempo.'),
   'Los kilómetros entre dos ciudades no cambiaron, pero sí lo que se tarda en recorrerlos o en hablar entre ellas. Por eso en Geografía se dice que el espacio parece achicarse. Ese efecto no llega igual a todos: un pueblo sin buena conexión puede quedar más aislado en comparación, aunque en un mapa esté cerca de una gran ciudad.',
   ['Los tiempos se acortaron.', 'Las distancias físicas son iguales.', 'No todos acceden por igual.'])],
 'recuerda': [
  R('Contenedor', 'Caja metálica de medidas iguales que pasa de barco a tren sin vaciarse.', 'Las pilas de un puerto.'),
  R('Finanzas', 'Son las actividades que permiten conseguir, prestar, invertir y mover dinero entre distintos países.', 'Un préstamo para una fábrica.'),
  R('Tecnologías de la información', 'Herramientas que permiten guardar, procesar y enviar datos a gran velocidad.', 'Computadoras y redes.'),
  R('Apertura comercial', 'Reducción de impuestos y trabas para que entren y salgan productos de un país.', 'Bajar un arancel.')]}
L1['3'] = {'temas': [
 T('Pesar beneficios y costos',
   balanza('¿La globalización mejoró la vida de las personas?', [('Bajó el precio de muchos productos', 'favor', 2), ('Creó empleos en países que exportan', 'favor', 2), ('Cerraron industrias que no pudieron competir', 'contra', 2), ('Creció la distancia entre algunos ricos y pobres', 'contra', 1)]),
   balanza_x('¿Conviene que un país abra del todo sus importaciones?', [('Hay más variedad para elegir', 'favor', 1), ('Las empresas locales tienen que mejorar', 'favor', 1), ('Se pueden perder muchos empleos', 'contra', 2), ('El país queda expuesto a crisis de afuera', 'contra', 2)]),
   ('Competencia', 'Situación en la que varias empresas intentan vender lo mismo y buscan atraer compradores con precio o calidad.'),
   'Preguntar si la globalización es buena o mala en general lleva a respuestas pobres. Es más útil preguntar para quién, en qué lugar y en qué momento. La misma apertura que permite a una productora de frutas vender lejos puede dejar sin clientes a un taller de calzado de otra ciudad del mismo país, que no logra igualar los precios.',
   ['Hay beneficios y costos.', 'Depende del grupo y del lugar.', 'Conviene precisar la pregunta.']),
 T('Cuando llegan productos baratos',
   m('mercado'),
   m('mercado_x'),
   ('Precio de equilibrio', 'Precio en el que la cantidad que quieren comprar los consumidores coincide con la que quieren vender los productores.'),
   'Cuando un país empieza a recibir mucha mercadería desde afuera, aumenta la cantidad disponible y los precios suelen bajar. Para quien compra es una buena noticia. Para un productor local que gasta más en fabricar, ese precio puede no alcanzarle y obligarlo a achicarse o cerrar. Por eso algunos gobiernos cobran impuestos a ciertas importaciones.',
   ['Más oferta suele bajar precios.', 'El comprador gana.', 'El productor local puede sufrir.']),
 T('Escuchar distintos testimonios',
   marcar('Quién gana y quién pierde', ('Habla una exportadora', '{{Ahora vendo en tres continentes|beneficio}}, pero {{dependo del precio internacional|riesgo}}.', 'Ganar acceso también trae nuevos riesgos.'), ('Habla un zapatero', '{{Entran zapatos a mitad de precio|cambio}} y {{tuve que despedir a dos personas|costo}}.', 'El costo se siente en personas concretas.')),
   mx('Tocá las frases que describen un costo de la apertura.', '[[Cerró el taller donde trabajaba|1]] [[Consigo repuestos que antes no había|0]] [[Mi sueldo bajó para poder competir|1]] [[Exporto el doble que antes|0]] [[Los negocios del barrio venden menos|1]]'),
   ('Proteccionismo', 'Política que busca cuidar la producción nacional poniendo impuestos o límites a los productos que llegan de afuera.'),
   'Las cifras generales pueden ocultar historias muy distintas. Un país puede crecer en total mientras una región entera pierde sus fábricas. Escuchar a quienes viven el cambio ayuda a hacer preguntas mejores, aunque un solo testimonio tampoco alcanza para sacar conclusiones: hay que reunir varios y compararlos con datos de empleo, precios y producción.',
   ['El total puede ocultar diferencias.', 'Los testimonios suman miradas.', 'También hacen falta datos.'])],
 'recuerda': [
  R('Competencia', 'Situación en la que varias empresas intentan vender lo mismo a los compradores.', 'Dos marcas de calzado.'),
  R('Precio de equilibrio', 'Precio en el que lo que se quiere comprar coincide con lo que se quiere vender.', 'El cruce de las curvas.'),
  R('Proteccionismo', 'Política que cuida la producción nacional con impuestos o límites a lo importado.', 'Un arancel alto.'),
  R('Vulnerabilidad', 'Mayor posibilidad de sufrir daños cuando ocurre una crisis o un cambio brusco.', 'Depender de un solo comprador.')]}
L1['4'] = {'temas': [
 T('Cómo se reparte el ingreso',
   m('desigualdad'),
   m('desigualdad_x'),
   ('Desigualdad', 'Diferencia en el reparto de ingresos, bienes u oportunidades que existe entre personas, grupos sociales o países.'),
   'La riqueza que produce el mundo creció muchísimo, pero no se reparte de forma pareja. Hay diferencias grandes entre países y también dentro de cada uno. Por eso un promedio puede engañar: dos lugares con el mismo ingreso por habitante pueden tener realidades opuestas si en uno el dinero está muy concentrado y en el otro no.',
   ['Hay desigualdad entre países.', 'También dentro de cada país.', 'El promedio no muestra el reparto.']),
 T('Dónde se agrega valor',
   m('circuito_productivo'),
   m('circuito_productivo_x'),
   ('Valor agregado', 'Aumento del valor que un producto gana en cada etapa en la que se lo transforma o se le suma un servicio.'),
   'Seguir un circuito productivo permite ver por qué no todas las etapas dejan la misma ganancia. Las primeras, ligadas al campo o a la mina, suelen pagar menos; la elaboración, la marca y la venta suman más. Un país que solo vende la materia prima recibe una parte chica del precio final y compra afuera productos mucho más caros.',
   ['Cada etapa suma valor.', 'La materia prima vale menos.', 'La industria y la marca suman más.']),
 T('El mapa de las posiciones',
   tabla('Tres posiciones en la economía mundial', ['Grupo', 'Rasgo', 'Ejemplo'], [['Centro', 'tecnología y finanzas', 'Alemania'], ['Semiperiferia', 'industria en crecimiento', 'México'], ['Periferia', 'materias primas', 'Zambia']], 'Son categorías para analizar, y los países pueden moverse entre ellas.'),
   unir('Uní cada rasgo con la posición que describe.', [('Concentra las sedes de grandes bancos', 'centro'), ('Arma autos para marcas extranjeras', 'semiperiferia'), ('Vende casi solo un mineral en bruto', 'periferia')]),
   ('Periferia', 'Conjunto de países con poca industria avanzada, que dependen de vender materias primas y de capitales externos.'),
   'La idea de centro y periferia ayuda a explicar relaciones desiguales: unos países venden conocimiento, maquinaria y crédito, y otros sobre todo productos de la tierra. No es una clasificación perfecta ni para siempre. Corea del Sur era muy pobre a mediados del siglo XX y hoy exporta tecnología, después de décadas de cambios en educación e industria.',
   ['Las relaciones son desiguales.', 'Existen posiciones intermedias.', 'Las posiciones pueden cambiar.'])],
 'recuerda': [
  R('Desigualdad', 'Diferencia en el reparto de ingresos u oportunidades entre personas, grupos o países.', 'La brecha entre quintiles.'),
  R('Valor agregado', 'Valor que un producto gana en cada etapa de transformación o servicio.', 'Del trigo al pan.'),
  R('Centro', 'Países con industria avanzada, tecnología y gran peso en la economía mundial.', 'Japón o Alemania.'),
  R('Periferia', 'Países que dependen de vender materias primas y de recibir capitales externos.', 'Una economía minera.')]}

ACT1 = {
'1': [
 CLA('[[esquema]] Clasificá cada ejemplo según lo que cruza la frontera.', ['Bienes', 'Capital', 'Información'], [('un barco con autos', 0), ('una empresa compra otra en el extranjero', 1), ('una serie vista en veinte países', 2), ('una carga de café', 0), ('un préstamo de un banco del exterior', 1)], 'Circulan cosas muy distintas.'),
 MC('[[comparar]] ¿Cuál describe mejor la globalización de mercado?', ['A: | «Cada país produce | todo solo.»', 'B: | «Producir y vender se | reparte por el mundo.»', 'C: | «Ya no existe | ningún país.»'], 'B: | «Producir y vender se | reparte por el mundo.»', 'Las etapas se distribuyen.', 'analizar'),
 FB('El impuesto que se cobra a un producto que entra desde otro país se llama ___.', ['arancel'], 'Encarece lo importado.'),
 KWIA('Alguien dice que la globalización es solo comprar cosas por internet. Respondele con otro ejemplo.', 'También incluye inversiones, fábricas repartidas en varios países, información que circula y personas que migran.', 'Se valora que nombre flujos distintos de la compra en línea.')],
'2': [
 ORD('[[etapas]] Ordená el viaje de una carga en contenedor.', ['Se carga la caja en la fábrica', 'Va en camión al puerto', 'Cruza el océano en barco', 'Se descarga y se reparte'], 'La caja no se vacía en el camino.'),
 UNI('[[causas]] Uní cada cambio con su efecto.', [('Barcos más grandes', 'Cada unidad cuesta menos de transportar'), ('Internet veloz', 'Se coordinan fábricas lejanas'), ('Menos aranceles', 'Entran más productos extranjeros')], 'Cada causa tiene su efecto.'),
 MC('Una fábrica avisa desde otro continente qué piezas necesita y recibe respuesta en segundos. ¿Qué lo permite?', ['Las redes de comunicación', 'El contenedor', 'El tipo de clima'], 'Las redes de comunicación', 'Los datos viajan al instante.'),
 TF('El dinero para invertir puede pasar de un país a otro mucho más rápido que una mercadería.', 'Verdadero', 'Se mueve de forma electrónica.')],
'3': [
 TAP('[[error]] Tocá la anotación equivocada sobre la apertura.', ['Puede bajar el precio de algunos productos.', 'Beneficia por igual a todas las personas.', 'Algunas industrias pueden cerrar.'], 1, 'Los efectos se reparten de manera desigual.'),
 CLA('[[esquema]] Ubicá cada efecto.', ['Beneficio', 'Costo'], [('más variedad en los comercios', 0), ('despidos en una fábrica local', 1), ('nuevos compradores para las frutas', 0), ('una ciudad pierde su industria', 1)], 'Conviene mirar los dos lados.'),
 MC('Un país pone un impuesto alto a los juguetes importados para cuidar sus fábricas. ¿Qué aplica?', ['Proteccionismo', 'Deslocalización', 'Descolonización'], 'Proteccionismo', 'Busca cuidar lo propio.'),
 FB('Cuando una empresa muda su producción a otro país para gastar menos hay ___.', ['deslocalización', 'deslocalizacion'], 'La fábrica cambia de lugar.')],
'4': [
 MC('[[comparar]] ¿Qué afirmación es más cuidadosa?', ['A: | «Un país pobre lo | será siempre.»', 'B: | «La posición de un país | puede cambiar.»', 'C: | «Todos los países ya | son iguales.»'], 'B: | «La posición de un país | puede cambiar.»', 'La historia muestra movimientos.', 'analizar'),
 UNI('[[causas]] Uní cada situación con su consecuencia.', [('Se vende el algodón sin hilar', 'Queda poco valor en el país'), ('Se crea una marca propia', 'Se retiene más ganancia'), ('El ingreso se concentra', 'Crece la brecha entre grupos')], 'El lugar en la cadena importa.'),
 ORD('[[etapas]] Ordená el circuito de una prenda de lana.', ['Criar y esquilar ovejas', 'Hilar la lana', 'Tejer la prenda', 'Venderla en un local'], 'Cada paso suma valor.'),
 KWIA('Explicá por qué un país que exporta cacao en grano puede recibir poco por el chocolate que se vende.', 'Porque la mayor parte del valor se agrega después, al procesarlo, ponerle marca y venderlo, etapas que suelen hacerse en otros países.', 'Se valora que mencione las etapas donde se agrega valor.')],
'5': [
 escape(MC('Relámpago. ¿Qué caja metálica abarató el transporte marítimo?', ['El contenedor', 'El silo', 'El barril'], 'El contenedor', 'Tiene medidas iguales.')),
 MEM('Relámpago. Uní cada palabra con su pista.', [('Arancel', 'impuesto'), ('Exportar', 'vender afuera'), ('Importar', 'comprar afuera'), ('Invertir', 'poner capital')], 'Vocabulario del comercio.'),
 sopa(['MARCA', 'PUERTO', 'BARCO', 'CAPITAL', 'PRECIO', 'RED'], 'Encontrá seis palabras de la misión.', 'Globalización.'),
 TF('Relámpago. El comercio entre continentes nació con internet.', 'Falso', 'Es muchos siglos anterior.', 'error')]}

EX1 = [
 [1, MC('Una empresa diseña en un país, fabrica en otro y vende en veinte. ¿Qué muestra?', ['Una cadena global', 'Una frontera natural', 'Un Estado unitario'], 'Una cadena global', 'Las etapas están repartidas.')],
 [1, CLA('Separá los flujos.', ['De bienes', 'De dinero'], [('toneladas de trigo', 0), ('compra de acciones', 1), ('repuestos de motos', 0), ('un préstamo extranjero', 1)], 'No todo lo que cruza es mercadería.')],
 [1, FB('Un acuerdo entre países vecinos para bajar impuestos entre ellos forma un ___ comercial.', ['bloque'], 'Por ejemplo, el Mercosur.')],
 [2, ORD('Ordená estos hechos del más antiguo al más reciente.', ['Barco con contenedores', 'Mensaje entre computadoras', 'Web abierta al público', 'China en la organización del comercio'], 'De 1956 a 2001.')],
 [2, TF('La distancia en kilómetros entre los continentes se redujo por la tecnología.', 'Falso', 'Lo que bajó es el tiempo.')],
 [2, MC('¿Qué combinación explica que convenga fabricar lejos?', ['Transporte barato y salarios distintos', 'Fronteras cerradas y barcos lentos', 'Falta de comunicaciones'], 'Transporte barato y salarios distintos', 'La distancia pesa menos.')],
 [3, UNI('Uní cada persona con lo que le preocupa o le conviene.', [('consumidora', 'pagar menos'), ('dueño de un taller', 'poder competir'), ('exportador', 'vender afuera')], 'Cada uno mira desde su lugar.')],
 [3, SA('Un gobierno sube impuestos a lo importado para cuidar sus fábricas. ¿Cómo se llama esa política?', ['proteccionismo', 'el proteccionismo'], 'Protege la producción nacional.')],
 [3, MC('Entra mucho calzado barato. ¿Qué suele pasar con el precio en ese mercado?', ['Tiende a bajar', 'Se multiplica por diez', 'No puede cambiar'], 'Tiende a bajar', 'Aumenta la oferta.')],
 [4, UNI('Uní cada posición con su rasgo.', [('centro', 'tecnología y finanzas'), ('periferia', 'materias primas'), ('semiperiferia', 'industria en ascenso')], 'Son categorías para analizar.')],
 [4, FB('Lo que un producto gana de valor en cada etapa se llama valor ___.', ['agregado'], 'Por eso no todas las etapas ganan igual.')],
 [4, CLA('Ubicá cada etapa del circuito del chocolate.', ['Suele dar menos', 'Suele dar más'], [('cosechar cacao', 0), ('crear la marca', 1), ('secar el grano', 0), ('vender la tableta envasada', 1)], 'El valor crece al final.')]]

CAR1 = {
'1': car(['Una remera tiene etiqueta de un país y marca de otro. Explicá qué muestra eso sobre la forma de producir.', 'Elegí un objeto de tu casa y armá un esquema con los lugares por donde pudo pasar antes de llegar.', 'Compará un producto hecho cerca de tu casa con uno importado: anotá una ventaja de cada uno.', 'Un puerto muy importante cierra dos semanas y en otro continente faltan repuestos. Explicá por qué ocurre y qué riesgo muestra.'],
   ['Muestra que las etapas se reparten: una empresa tiene la marca y otra fabrica en un lugar distinto.', 'El esquema puede incluir diseño, materias primas, fábrica, transporte y comercio donde se compró.', 'El cercano suele sostener empleo del lugar; el importado puede ser más barato o no producirse aquí.', 'Las etapas dependen unas de otras; si se corta el transporte, la cadena se frena en muchos países.']),
'2': car(['Hace un siglo una carta a otro continente tardaba semanas. Explicá qué cambió y qué consecuencias tiene para las empresas.', 'Preguntá a una persona mayor cómo conseguía productos de otros países y anotá dos diferencias con hoy.', 'Compará el envío por barco y por avión y decidí cuál usarías para flores frescas y cuál para heladeras.', 'Una empresa puede fabricar en un país con salarios bajos, pero queda muy lejos de sus compradores. Explicá qué tiene que calcular antes de decidir.'],
   ['Cambiaron las comunicaciones: hoy es inmediato, y las empresas coordinan producción y ventas a distancia.', 'La respuesta debe nombrar dos cambios concretos, como el tiempo de espera y la variedad disponible.', 'Flores por avión, porque se arruinan; heladeras por barco, porque son pesadas y el costo es menor.', 'Debe sumar salarios, transporte, tiempo de entrega, impuestos y riesgos, no solo el sueldo.']),
'3': car(['En una ciudad cierra una fábrica de zapatos porque entran otros más baratos. Explicá quién gana y quién pierde.', 'Armá una tabla con dos beneficios y dos costos de abrir las importaciones de juguetes.', 'Compará lo que opinaría una exportadora de frutas con lo que opinaría un fabricante local de calzado.', 'Un gobierno quiere cuidar empleos subiendo impuestos a lo importado, y los precios suben. Explicá el problema y proponé una medida que ayude.'],
   ['Gana quien compra más barato y quien vende afuera; pierden los trabajadores y negocios ligados a la fábrica.', 'Por ejemplo, beneficios: precio y variedad; costos: despidos y dependencia del exterior.', 'La exportadora querrá mercados abiertos; el fabricante pedirá protección para poder competir.', 'Se protege el empleo pero paga más el consumidor; se puede combinar protección por un tiempo con apoyo para mejorar.']),
'4': car(['Un país vende café en grano y compra café envasado mucho más caro. Explicá por qué le conviene poco.', 'Dibujá el circuito de un producto de tu zona y marcá en qué etapa creés que se gana más.', 'Compará un país que exporta maquinaria con uno que exporta mineral sin procesar.', 'Dos países tienen el mismo ingreso promedio, pero en uno la mitad de la gente vive mal. Explicá cómo puede pasar y qué dato falta.'],
   ['Vende la etapa de menor valor y compra la que ya sumó tostado, envase, marca y distribución.', 'El circuito debe ir de la materia prima a la venta y señalar la etapa con más valor, con una razón.', 'El primero vende más valor y conocimiento; el segundo depende más del precio internacional.', 'El promedio no dice cómo se reparte; falta saber cuánto recibe cada grupo de la población.'])}

# ===== MISIÓN 4 · PAÍSES CENTRALES Y PERIFÉRICOS FRENTE A LOS RECURSOS
L2 = {}
L2['1'] = {'temas': [
 T('Dónde están los minerales',
   m('minerales_mapa'),
   m('minerales_mapa_x'),
   ('Yacimiento', 'Lugar donde un mineral o un combustible está concentrado en cantidad suficiente como para extraerlo.'),
   'La naturaleza no repartió los minerales de manera pareja. Algunos países tienen mucho de un recurso y nada de otro, así que necesitan comerciar. Pero tener un yacimiento no significa usar lo que sale de él. Con frecuencia el mineral se extrae en un país, se procesa en otro y termina en productos que se venden sobre todo en los países más ricos.',
   ['El reparto es desigual.', 'Extraer no es consumir.', 'El comercio conecta las etapas.']),
 T('De elemento a recurso',
   m('recurso_natural'),
   clas('Ubicá cada caso según ya sea un recurso aprovechado o solo un elemento.', ['Recurso que se aprovecha', 'Elemento sin aprovechar'], [['El agua de un río usada para regar', 0], ['Un mineral que nadie sabe todavía separar', 1], ['El sol captado por paneles', 0], ['Una roca en una montaña sin uso conocido', 1]]),
   ('Recurso natural', 'Elemento de la naturaleza que una sociedad aprovecha con sus conocimientos para satisfacer alguna necesidad.'),
   'Un elemento natural se convierte en recurso cuando hay una necesidad y una técnica para usarlo. Por eso la lista cambia con el tiempo: el litio existía desde siempre, pero se volvió muy buscado al difundirse las baterías recargables. Quien tiene la tecnología para transformar un material suele obtener más beneficio que quien solo lo tiene bajo sus pies.',
   ['Hace falta necesidad y técnica.', 'La lista cambia con la historia.', 'La tecnología da ventaja.']),
 T('Por qué el consumo no es parejo',
   causas('Consumo desigual', [('Los ingresos de las familias son muy distintos', 'económica'), ('Hay países con mucha más industria y transporte', 'tecnológica'), ('Las costumbres de compra cambian según el lugar', 'social'), ('Las reglas de comercio favorecen a algunos', 'política')], ['Más materiales en pocos países', 'Residuos concentrados', 'Presión sobre quienes extraen']),
   eleg('Elegí la respuesta correcta.', [('¿Quién suele usar más energía por habitante?', ['Un país muy industrializado', 'Un país sin electricidad en el campo', 'Una isla deshabitada'], 'La industria y el transporte gastan mucho.'), ('Una mina exporta todo su cobre. ¿Qué indica?', ['Que se consume lejos de donde sale', 'Que el país no tiene cobre', 'Que el cobre no se usa'], 'Extracción y consumo se separan.'), ('¿Qué pasa con el consumo cuando suben los ingresos?', ['Suele aumentar', 'Desaparece', 'Nunca cambia'], 'Hay más capacidad de compra.')]),
   ('Huella de materiales', 'Cantidad total de recursos que se necesitan para producir todo lo que consume una persona o un país.'),
   'Un habitante de un país rico usa, en promedio, muchísimos más materiales y energía que uno de un país pobre. Parte de ese uso no se ve, porque la extracción y la contaminación ocurren lejos, donde están las minas y las fábricas. Contar la huella completa permite mirar quién se beneficia de los recursos y quién soporta los costos.',
   ['El consumo es desigual.', 'Parte del impacto queda lejos.', 'La huella lo hace visible.'])],
 'recuerda': [
  R('Yacimiento', 'Lugar donde un mineral o combustible está concentrado y se puede extraer.', 'Una mina de cobre.'),
  R('Recurso natural', 'Elemento de la naturaleza que una sociedad aprovecha para satisfacer una necesidad.', 'El litio de las baterías.'),
  R('Huella de materiales', 'Total de recursos necesarios para producir lo que consume una persona o país.', 'Lo que hay detrás de un auto.'),
  R('Materia prima', 'Producto de la naturaleza casi sin transformar, que sirve para fabricar otros bienes.', 'El mineral de hierro.')]}
L2['2'] = {'temas': [
 T('Por qué sube y baja un precio',
   m('mercado'),
   m('mercado_x'),
   ('Mercado internacional', 'Conjunto de compras y ventas entre países, donde se forma el precio de muchos productos.'),
   'El precio de productos como el trigo, el petróleo o el cobre no lo decide cada país productor por su cuenta. Depende de cuánto se ofrece y cuánto se pide en todo el mundo, y también de guerras, sequías o decisiones de grandes compradores. Un país puede producir igual que el año anterior y recibir mucho menos dinero solo porque cambió el precio.',
   ['Se forma a escala mundial.', 'Influyen oferta y demanda.', 'El productor no lo controla solo.']),
 T('Un país en dos momentos',
   periodos('Con precios altos', 'Con precios bajos', [('🪙', 'Dinero que entra', 'mucho', 'bastante menos', 'c'), ('🏗️', 'Obras públicas', 'se inician muchas', 'varias se frenan', 'c'), ('⛏️', 'Producto exportado', 'el mismo mineral', 'el mismo mineral', 'p'), ('🌍', 'Quién fija el precio', 'el mercado mundial', 'el mercado mundial', 'p')]),
   periodos_x('Un país que vende un solo producto', 'El mismo país diez años después, con varias industrias', [('📦', 'Exportaciones', 'casi un solo producto', 'productos variados', 'c'), ('🛡️', 'Ante una caída de precio', 'sufre muchísimo', 'resiste mejor', 'c'), ('🗺️', 'Ubicación', 'la misma', 'la misma', 'p'), ('⛰️', 'Recursos del subsuelo', 'siguen allí', 'siguen allí', 'p')]),
   ('Diversificación', 'Proceso de sumar distintos productos y actividades para no depender de una sola fuente de ingresos.'),
   'Los países que venden sobre todo una materia prima viven épocas muy distintas. Cuando el precio está alto entra mucho dinero y todo parece sencillo; cuando cae, faltan fondos para sueldos, obras e importaciones. Ahorrar en los buenos años y apoyar otras actividades son formas de no quedar a merced de un solo precio.',
   ['Hay épocas de auge y de caída.', 'Depender de uno es riesgoso.', 'Diversificar protege.']),
 T('Medir el desarrollo',
   m('idh'),
   eleg('Elegí la opción que corresponde.', [('¿Qué tres dimensiones mira el Índice de Desarrollo Humano?', ['Salud, educación e ingreso', 'Clima, relieve y ríos', 'Ejército, bandera y moneda'], 'Son tres aspectos de la vida.'), ('Un país exporta mucho pero su población estudia pocos años. ¿Qué pasa con su índice?', ['La educación lo hace bajar', 'No tiene ninguna relación', 'Sube automáticamente'], 'No todo es dinero.'), ('¿Para qué sirve comparar el índice de dos países?', ['Para ver algo más que la riqueza', 'Para saber su superficie', 'Para conocer sus límites'], 'Mira la vida de las personas.')]),
   ('Desarrollo', 'Mejora sostenida de las condiciones de vida de una población, que incluye salud, educación, ingresos y derechos.'),
   'Vender muchos recursos puede aumentar el dinero total sin que la vida de la mayoría mejore. Por eso se miran otros datos además de las exportaciones. Si la ganancia se invierte en escuelas, hospitales e industria, un recurso puede ser un impulso; si se concentra en pocas manos o se gasta sin plan, puede dejar muy poco cuando se agote.',
   ['No todo es crecimiento.', 'Se miran salud y educación.', 'Importa cómo se usa el dinero.'])],
 'recuerda': [
  R('Mercado internacional', 'Compras y ventas entre países donde se forma el precio de muchos productos.', 'La cotización del cobre.'),
  R('Diversificación', 'Sumar distintos productos y actividades para no depender de una sola fuente.', 'Industria además de minería.'),
  R('Desarrollo', 'Mejora sostenida de las condiciones de vida, con salud, educación e ingresos.', 'Más años de escuela.'),
  R('Dependencia', 'Situación en la que la economía de un país queda sujeta a decisiones externas.', 'Vivir de un solo comprador.')]}
L2['3'] = {'temas': [
 T('Cómo se instala una explotación',
   reco('Un proyecto minero paso a paso', 'La mina', ('Exploración', '🔎', 'la empresa estudia dónde hay mineral y cuánto', 'un dato'), ('Permiso', '📋', 'el Estado evalúa el impacto y decide si autoriza', 'una autorización'), ('Explotación', '⛏️', 'se extrae el mineral durante años', 'una mina activa'), ('Cierre', '🌱', 'al agotarse hay que restaurar el terreno', 'una deuda')),
   orden('Ordená las etapas de un proyecto minero.', ['Explorar el terreno', 'Pedir la autorización', 'Extraer el mineral', 'Cerrar y restaurar']),
   ('Concesión', 'Permiso que un Estado otorga a una empresa para explotar un recurso durante un plazo y con ciertas condiciones.'),
   'En muchos países los recursos del subsuelo pertenecen al Estado, que decide quién puede extraerlos y bajo qué reglas. Las empresas transnacionales suelen tener el capital y la tecnología para grandes obras. El resultado para el país depende de lo que se acuerde: cuántos impuestos se pagan, cuánto empleo local se crea y quién se hace cargo de los daños.',
   ['El Estado autoriza.', 'La empresa aporta capital.', 'Las condiciones definen el resultado.']),
 T('Inversión extranjera en debate',
   balanza('¿Conviene que una empresa extranjera explote un yacimiento?', [('Aporta dinero y tecnología difíciles de conseguir', 'favor', 2), ('Paga impuestos y genera empleo', 'favor', 1), ('Gran parte de la ganancia sale del país', 'contra', 2), ('El daño ambiental puede quedar para la zona', 'contra', 2)]),
   balanza_x('¿Conviene que una empresa estatal explote el petróleo?', [('La ganancia puede quedar en el país', 'favor', 2), ('El gobierno puede planificar a largo plazo', 'favor', 1), ('Necesita muchísimo dinero para invertir', 'contra', 2), ('Puede administrarse mal y sin controles', 'contra', 1)]),
   ('Impacto ambiental', 'Cambio que una actividad produce en el agua, el suelo, el aire o los seres vivos de un lugar.'),
   'No existe un único modelo que sirva para todos los casos. Algunos países tienen empresas estatales, otros dan concesiones a privadas y muchos combinan las dos cosas. Noruega guarda parte de lo que gana con el petróleo en un fondo pensado para el futuro. Comparar casos muestra que las reglas y los controles pueden pesar tanto como la nacionalidad de la empresa.',
   ['Hay distintos modelos.', 'Los controles importan.', 'Se puede ahorrar para el futuro.']),
 T('Leer dos versiones',
   marcar('Un conflicto por el agua', ('Comunicado de la empresa', '{{Invertiremos en la región|promesa}} y {{usaremos el agua con total cuidado|afirmación sin datos}}.', 'Prometer no es lo mismo que demostrar.'), ('Carta de vecinos', '{{El arroyo baja con menos caudal|observación}}; {{pedimos una medición independiente|pedido concreto}}.', 'Un pedido de medición permite comprobar.')),
   mx('Tocá lo que se puede comprobar con datos.', '[[El caudal del arroyo en litros por segundo|1]] [[Somos la mejor empresa del mundo|0]] [[La cantidad de empleos contratados|1]] [[Los vecinos siempre exageran|0]] [[El monto de impuestos pagado|1]]'),
   ('Licencia social', 'Aceptación que una comunidad da a un proyecto cuando confía en que se la escucha y se cuidan sus intereses.'),
   'Cuando hay un conflicto por recursos, cada parte cuenta la historia desde sus intereses. Antes de tomar posición conviene separar promesas, opiniones y datos que se puedan verificar, y preguntar quién hizo las mediciones. En muchos lugares las comunidades tienen derecho a ser consultadas, y los pueblos indígenas cuentan con normas internacionales que lo respaldan.',
   ['Separar datos de opiniones.', 'Preguntar quién mide.', 'La consulta es importante.'])],
 'recuerda': [
  R('Concesión', 'Permiso del Estado para explotar un recurso durante un plazo y con condiciones.', 'Un contrato minero.'),
  R('Empresa transnacional', 'Compañía con sede en un país y filiales que operan en otros países.', 'Una petrolera internacional.'),
  R('Impacto ambiental', 'Cambio que una actividad produce en el agua, el suelo, el aire o la vida.', 'Menos caudal en un arroyo.'),
  R('Licencia social', 'Aceptación que una comunidad da a un proyecto cuando confía y es escuchada.', 'Una audiencia pública.')]}
L2['4'] = {'temas': [
 T('Dos formas de vender',
   tabla('Comercio habitual y comercio justo', ['Aspecto', 'Habitual', 'Justo'], [['Intermediarios', 'varios', 'menos'], ['Precio al productor', 'según el mercado', 'con un mínimo'], ['Controles', 'los legales', 'además, del sello']], 'El comercio justo intenta repartir mejor, aunque es una parte pequeña del total.'),
   clas('Ubicá cada rasgo en la forma de comercio que corresponde.', ['Comercio justo', 'No es propio de él'], [['Precio mínimo para quien produce', 0], ['Trabajo infantil en la cosecha', 1], ['Organización en cooperativas', 0], ['Pagos demorados sin aviso', 1]]),
   ('Sello de certificación', 'Marca que indica que un tercero controló que un producto cumple ciertas condiciones sociales o ambientales.'),
   'El comercio justo nació para que pequeños productores pudieran vivir de su trabajo. Propone precios mínimos, pagos a tiempo, condiciones seguras y un premio para proyectos de la comunidad. No reemplaza al comercio mundial y sus productos suelen costar más, por lo que no todas las personas pueden elegirlos. Es una alternativa, con alcances y límites.',
   ['Busca un precio digno.', 'Se controla con sellos.', 'Tiene un alcance limitado.']),
 T('Unirse para tener más fuerza',
   reco('Una cooperativa de yerba', 'El grupo', ('Reunión', '👥', 'varias familias deciden trabajar juntas', 'un grupo'), ('Secadero', '🔥', 'entre todas compran equipos para secar la hoja', 'una planta propia'), ('Marca', '🏷️', 'envasan con nombre propio y buscan compradores', 'una marca'), ('Asamblea', '🗳️', 'cada socio vota cómo repartir lo ganado', 'un acuerdo')),
   unir('Uní cada paso de la cooperativa con lo que permite.', [('Comprar equipos entre todos', 'procesar la hoja'), ('Envasar con marca propia', 'vender con más valor'), ('Votar en asamblea', 'decidir el reparto')]),
   ('Cooperativa', 'Organización formada por personas que se asocian para producir o consumir, y que toman sus decisiones de manera democrática.'),
   'Un productor chico tiene poco poder para discutir precios con grandes compradores. Al asociarse, varias familias pueden comprar máquinas, almacenar la cosecha, esperar un mejor momento para vender y repartir los resultados. No es un camino fácil: exige acuerdos, administración y confianza, pero permite que una parte mayor del valor quede en el lugar.',
   ['Juntos negocian mejor.', 'Pueden agregar valor.', 'Las decisiones son compartidas.']),
 T('Usar sin agotar',
   m('reserva'),
   m('reserva_x'),
   ('Desarrollo sostenible', 'Forma de desarrollo que satisface las necesidades actuales sin impedir que las generaciones futuras satisfagan las suyas.'),
   'Las alternativas no tratan solo sobre quién gana dinero, sino también sobre cuánto duran los recursos. Un bosque o un banco de peces se renuevan si se los usa a un ritmo menor que el de su recuperación. Un mineral no vuelve a formarse en tiempos humanos, así que conviene usarlo con cuidado, reciclar y pensar qué quedará cuando se termine.',
   ['Algunos recursos se renuevan.', 'Otros se agotan.', 'Hay que pensar en el futuro.'])],
 'recuerda': [
  R('Comercio justo', 'Intercambio que busca un precio digno, trabajo seguro y cuidado del ambiente.', 'Un chocolate con sello.'),
  R('Cooperativa', 'Organización de personas asociadas que deciden de forma democrática cómo trabajar.', 'Una planta de yerba.'),
  R('Sello de certificación', 'Marca de un control externo sobre condiciones sociales o ambientales del producto.', 'Un sello en el envase.'),
  R('Desarrollo sostenible', 'Cubrir necesidades actuales sin quitar posibilidades a las generaciones futuras.', 'Pescar sin agotar.')]}

ACT2 = {
'1': [
 CLA('[[esquema]] Clasificá cada actividad según la etapa del recurso.', ['Extraer', 'Transformar', 'Consumir'], [('sacar hierro de una mina', 0), ('fundir el hierro para hacer acero', 1), ('usar una bicicleta nueva', 2), ('bombear petróleo de un pozo', 0), ('refinar combustible', 1)], 'Las etapas pueden estar lejos.'),
 MC('[[comparar]] ¿Cuál explica mejor cuándo algo es un recurso?', ['A: | «Cuando existe, | aunque no se use.»', 'B: | «Cuando hay necesidad | y técnica.»', 'C: | «Solo si es un | metal precioso.»'], 'B: | «Cuando hay necesidad | y técnica.»', 'La sociedad define su uso.', 'analizar'),
 FB('El lugar donde un mineral se concentra y puede extraerse se llama ___.', ['yacimiento'], 'Allí se instala la mina.'),
 KWIA('Alguien dice que un país con muchos minerales es siempre rico. Respondele.', 'Tener recursos no asegura riqueza: depende de quién los explota, cuánto queda en el país y si se agrega valor.', 'Se valora que dé al menos una razón por la que no alcanza con tenerlos.')],
'2': [
 ORD('[[etapas]] Ordená cómo una caída de precio afecta a un país minero.', ['Baja el precio mundial del mineral', 'Entra menos dinero por exportaciones', 'El Estado recauda menos', 'Se frenan obras y gastos'], 'El efecto se encadena.'),
 UNI('[[causas]] Uní cada hecho con su efecto probable en el precio.', [('Una sequía arruina cosechas', 'El grano se encarece'), ('Se descubren grandes yacimientos', 'El mineral puede abaratarse'), ('Crece mucho la demanda', 'El producto sube')], 'La oferta y la demanda influyen.'),
 MC('Un país vende casi solo café y el precio se derrumba. ¿Qué le habría ayudado?', ['Tener actividades variadas', 'Producir solamente más café', 'No ahorrar en los años buenos'], 'Tener actividades variadas', 'Diversificar reduce el riesgo.'),
 TF('El Índice de Desarrollo Humano mide únicamente cuánto dinero exporta un país.', 'Falso', 'Incluye salud, educación e ingreso.')],
'3': [
 TAP('[[error]] Tocá la anotación equivocada sobre los recursos.', ['El Estado puede poner condiciones a una empresa.', 'Una mina nunca deja efectos cuando cierra.', 'Algunos países ahorran parte de lo que ganan.'], 1, 'El cierre requiere restaurar el terreno.'),
 CLA('[[esquema]] Separá datos comprobables de opiniones.', ['Dato', 'Opinión'], [('la empresa contrató 80 personas', 0), ('es un proyecto maravilloso', 1), ('el arroyo lleva menos litros que antes', 0), ('los vecinos no entienden nada', 1)], 'Los datos se pueden verificar.'),
 MC('Un Estado permite a una compañía extraer gas durante veinte años con ciertas reglas. ¿Qué otorgó?', ['Una concesión', 'Una ciudadanía', 'Un arancel'], 'Una concesión', 'Es un permiso con condiciones.'),
 FB('La aceptación que una comunidad da a un proyecto se conoce como licencia ___.', ['social'], 'Se construye escuchando.')],
'4': [
 MC('[[comparar]] ¿Qué frase sobre el comercio justo es más precisa?', ['A: | «Elimina toda | la desigualdad.»', 'B: | «Mejora condiciones, | con límites.»', 'C: | «Es igual a | regalar dinero.»'], 'B: | «Mejora condiciones, | con límites.»', 'Ayuda, pero no resuelve todo.', 'analizar'),
 UNI('[[causas]] Uní cada práctica con su consecuencia.', [('Pescar más rápido de lo que se reproducen', 'La población de peces cae'), ('Reciclar metales', 'Se necesita extraer menos'), ('Asociarse en cooperativa', 'Se negocia con más fuerza')], 'Las decisiones tienen efectos.'),
 ORD('[[etapas]] Ordená cómo un producto llega a tener un sello justo.', ['Los productores se organizan', 'Cumplen las condiciones pedidas', 'Un tercero los controla', 'Venden con el sello'], 'El control viene antes del sello.'),
 KWIA('Proponé dos acciones para que un pueblo productor reciba más por su cosecha.', 'Podrían formar una cooperativa para negociar juntos y procesar o envasar el producto para venderlo con marca propia.', 'Se valora que proponga acciones concretas relacionadas con agregar valor u organizarse.')],
'5': [
 escape(MC('Relámpago. ¿Qué metal se usa mucho en los cables eléctricos?', ['El cobre', 'El carbón', 'La sal'], 'El cobre', 'Conduce muy bien.')),
 MEM('Relámpago. Uní cada país con un recurso destacado.', [('Chile', 'cobre'), ('Congo', 'cobalto'), ('Venezuela', 'petróleo'), ('Guinea', 'bauxita')], 'Recursos en el mundo.'),
 sopa(['COBRE', 'PRECIO', 'MINA', 'SELLO', 'SOCIO', 'LITIO'], 'Encontrá seis palabras de la misión.', 'Recursos.'),
 TF('Relámpago. Un mineral extraído vuelve a formarse en pocos años.', 'Falso', 'Tarda millones de años.', 'error')]}

EX2 = [
 [1, MC('El cobalto de una mina africana termina en teléfonos vendidos en Europa. ¿Qué muestra?', ['Que extracción y consumo se separan', 'Que el metal no viaja', 'Que todos consumen igual'], 'Que extracción y consumo se separan', 'El recurso recorre el mundo.')],
 [1, CLA('Ubicá cada ejemplo.', ['Recurso aprovechado', 'Elemento sin uso todavía'], [('viento que mueve aerogeneradores', 0), ('mineral sin técnica para extraerlo', 1), ('agua para potabilizar', 0), ('roca sin utilidad conocida', 1)], 'Depende de la necesidad y la técnica.')],
 [1, FB('El total de recursos que hay detrás de lo que consumimos se llama huella de ___.', ['materiales'], 'Incluye lo que no se ve.')],
 [2, ORD('Ordená el ciclo de un precio, empezando por una gran demanda.', ['Sube el precio', 'Muchos producen más', 'Sobra producto', 'Baja el precio'], 'Los precios van y vienen.')],
 [2, SA('Un país suma industrias y turismo para no vivir de un solo mineral. ¿Cómo se llama ese proceso?', ['diversificación', 'diversificacion', 'la diversificación'], 'Reparte el riesgo.')],
 [2, TF('Un país puede exportar igual cantidad que antes y recibir menos dinero.', 'Verdadero', 'Puede haber bajado el precio.')],
 [3, UNI('Uní cada actor con lo que suele aportar.', [('empresa transnacional', 'capital y tecnología'), ('Estado', 'permisos y controles'), ('comunidad', 'conocimiento del lugar')], 'Intervienen varios.')],
 [3, MC('¿Qué decisión ayuda a que la ganancia del petróleo sirva a futuro?', ['Guardar una parte en un fondo', 'Gastar todo apenas entra', 'No controlar a las empresas'], 'Guardar una parte en un fondo', 'El recurso se agota.')],
 [3, FB('Los cambios que una actividad produce en el agua o el suelo son su impacto ___.', ['ambiental'], 'Hay que medirlo.')],
 [4, UNI('Uní cada término con su significado.', [('cooperativa', 'socios que deciden juntos'), ('sello', 'control externo'), ('sostenible', 'pensar en el futuro')], 'Alternativas y cuidado.')],
 [4, MC('Una familia quiere saber si un producto cumple condiciones justas. ¿Qué conviene mirar?', ['Quién otorga el sello que lleva', 'El color del envoltorio', 'El tamaño de la letra'], 'Quién otorga el sello que lleva', 'El control debe ser verificable.')],
 [4, CLA('Clasificá cada recurso.', ['Renovable', 'No renovable'], [('bosque bien manejado', 0), ('carbón', 1), ('energía solar', 0), ('oro', 1)], 'La diferencia importa para planificar.')]]

CAR2 = {
'1': car(['Un país extrae litio pero importa las baterías. Explicá qué etapas quedan afuera y qué efecto tiene.', 'Anotá tres objetos de tu casa y averiguá de qué recurso natural puede venir cada uno.', 'Compará el consumo de energía de tu casa con el de una vivienda sin electricidad y anotá dos diferencias.', 'Un yacimiento estuvo sin usarse durante siglos y hoy tres empresas quieren explotarlo. Explicá qué pudo cambiar para que ahora sea un recurso.'],
   ['Quedan afuera la transformación y el armado, que suman más valor, así que el país gana menos.', 'Por ejemplo: olla de aluminio, de la bauxita; cable, del cobre; cuaderno, de la madera.', 'Cambian los aparatos que se pueden usar y la forma de cocinar, iluminar o conservar alimentos.', 'Apareció una necesidad o una técnica nueva que permite extraerlo y usarlo con ganancia.']),
'2': car(['El precio del cobre cae a la mitad en un país que vive de él. Explicá qué puede pasar con las familias.', 'Buscá el precio de un producto del campo en dos fechas distintas y anotá si subió o bajó.', 'Compará un país con muchas actividades y uno con una sola frente a una sequía.', 'Durante cinco años entra mucho dinero por el petróleo y el gobierno lo gasta todo. Explicá qué riesgo corre y proponé otra decisión.'],
   ['Entra menos dinero, pueden frenarse obras, bajar sueldos o perderse empleos ligados a la mina.', 'La respuesta debe anotar el producto, las dos fechas, los precios y el cambio observado.', 'El diversificado compensa con otras ventas; el que depende de una pierde casi todo su ingreso.', 'Si el precio baja no habrá reservas; conviene ahorrar una parte e invertir en otras actividades.']),
'3': car(['Una empresa extranjera quiere explotar una mina cerca de un pueblo. Explicá tres condiciones que pediría el municipio.', 'Armá un cuadro con lo que ganan y lo que arriesgan la empresa, el Estado y los vecinos.', 'Compará una empresa estatal con una privada extranjera para explotar un recurso.', 'La empresa asegura que no afecta el agua y los vecinos dicen que el río bajó. Explicá cómo se podría saber quién tiene razón.'],
   ['Por ejemplo: estudio de impacto previo, controles del agua, empleo local y plan de cierre.', 'Debe mostrar para cada actor un beneficio y un riesgo concretos y distintos.', 'La estatal puede retener más ganancia pero necesita mucho dinero; la privada aporta capital y se lleva parte.', 'Hace falta medir el caudal y la calidad con un organismo independiente y comparar con datos anteriores.']),
'4': car(['Dos chocolates iguales tienen distinto precio y uno lleva sello justo. Explicá qué podría pagar esa diferencia.', 'Diseñá una cooperativa para tu barrio: qué produciría, quiénes participan y cómo deciden.', 'Compará un recurso renovable con uno que no lo es y anotá cómo conviene usar cada uno.', 'Un pueblo pesca cada año más de lo que los peces logran reproducir y ahora gana bien. Explicá qué pasará y qué regla propondrías.'],
   ['Un mejor pago al productor, controles de trabajo y ambiente, y a veces fondos para la comunidad.', 'La propuesta debe decir el producto, los socios y que cada uno tiene voz y voto.', 'El renovable se usa sin superar su recuperación; el no renovable se ahorra y se recicla.', 'La población de peces caerá y el trabajo también; conviene fijar un límite anual y épocas sin pesca.'])}

guardar('contenido/geografia-1/mision-3/mision-3.json', L1, ajustes=ajustes(ACT1, EX1, CAR1, 'Nivel jefe: globalización de mercado'))
guardar('contenido/geografia-1/mision-4/mision-4.json', L2, ajustes=ajustes(ACT2, EX2, CAR2, 'Nivel jefe: recursos entre centro y periferia'))
