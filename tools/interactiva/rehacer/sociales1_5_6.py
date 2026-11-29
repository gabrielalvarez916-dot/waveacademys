# Ciencias Sociales I · Misiones 5 y 6 (variantes): lección interactiva, actividades, generales, examen y versión para otros países.
# Las clases animadas NO se tocan.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.dirname(__file__))
from armar import *
from lengua1_1_2 import MC, TF, ORD, UNI, CLA, MS, KW, FB, ODD
RAIZ = os.path.join(os.path.dirname(__file__), '..', '..', '..')
def NUM(p, v, e, n='aplicar'): return {"t": "numeric", "p": p, "o": {}, "r": {"acepta": [v]}, "e": e, "n": n}
def SH(p, ac, e, n='aplicar'): return {"t": "short_answer", "p": p, "o": {}, "r": {"acepta": ac}, "e": e, "n": n}
def X(motor, consigna, items, **k): return m(motor, consigna=consigna, items=items, **k)
def LH(items): return m('linea_historica', siglos=False, items=[{'t': t, 'a': a, 'e': e} for t, a, e in items])
ESTADO = {'Atlántico': 'en el Atlántico', 'Índico': 'en el Índico', 'Pacífico': 'en el Pacífico', 'Glacial Ártico': 'en el Ártico', 'Ciudad de salida': 'en la ciudad de salida', 'Control de salida': 'en el primer control', 'El límite': 'sobre la línea del límite', 'Control de ingreso': 'en el segundo control', 'Ciudad de llegada': 'en la ciudad de llegada', 'Negociación': 'texto en discusión', 'Firma': 'texto firmado', 'Aprobación interna': 'texto aprobado en el país', 'Ratificación': 'acuerdo ratificado', 'Aplicación': 'acuerdo en vigencia', 'Río original': 'río libre', 'Obra': 'río en obra', 'Embalse': 'agua embalsada', 'Nuevos usos': 'ambiente transformado', 'Base: 24 grados': '24 grados', '1000 m más: 18 grados': '18 grados', '2000 m más: 12 grados': '12 grados', '3000 m más: 6 grados': '6 grados', '4000 m más: 0 grados': '0 grados', 'Pastizal': 'pastizal natural', 'Ganadería': 'campo ganadero', 'Agricultura': 'campo sembrado', 'Ciudades y puertos': 'región transformada'}
ESTADO = {'Exploración': 'yacimiento ubicado', 'Extracción': 'petróleo crudo', 'Transporte': 'crudo en viaje', 'Refinería': 'nafta y otros productos', 'Consumo': 'combustible en uso', 'Río arriba': 'agua con pocos residuos', 'Industrias': 'agua con efluentes', 'Barrios sin cloacas': 'agua con aguas servidas', 'Basura': 'agua con basura', 'Río abajo': 'agua muy contaminada', 'Observar': 'problema detectado', 'Investigar': 'problema con datos', 'Proponer': 'propuesta armada', 'Participar': 'propuesta presentada', 'Evaluar': 'resultado revisado'}
def REC(nombre, ficha, est): return m('recorrido', items=[{'nombre': nombre, 'ficha': ficha, 'est': [list(x) + [ESTADO[x[0]]] for x in est]}])

def LHS(items): return m('linea_historica', siglos=False, items=[{'t': t, 'a': a, 'e': e} for t, a, e in items])
def O(cons, lista): return X('ordenar_x', cons, [{'lista': lista}])
def U(cons, pares): return X('unir_x', cons, [{'pares': pares}])
def EL(items): return X('elegir_x', 'Elegí la respuesta correcta.', [{'cons': c, 'ops': o, 'ayuda': a} for c, o, a in items])
def CL(cons, cajas, items): return X('clasificar_x', cons, items, cajas=cajas, cuantos=6)
def GR(nombre, x, y, serie, pts, cierre): return {'nombre': nombre, 'x': x, 'y': y, 'series': [{'n': serie, 'pts': pts}], 'marcas': [], 'cierre': cierre}
def NB(tema, texto):
    for b in tema['explicacion']:
        if b['tipo'] == 'parrafo': b['neutro'] = {'texto': texto}

# ============ MISIÓN 5 ============
L5 = {
'1': {'temas': [
 T('Qué es un recurso', m('recurso_natural'),
   O('Ordená cómo un elemento llega a ser un recurso.', ['El elemento está en la naturaleza', 'La sociedad descubre para qué sirve', 'Desarrolla la tecnología para obtenerlo', 'Lo aprovecha para cubrir necesidades']),
   ('Recurso natural', 'Algo que ofrece el ambiente y que las personas usan porque les sirve para cubrir lo que necesitan.'),
   'Que algo se considere recurso depende de la época y de la tecnología disponible. Durante muchísimo tiempo el litio estuvo en la naturaleza sin demasiado interés, y cuando se inventaron las baterías recargables pasó a ser muy buscado en distintos lugares del mundo.',
   ['Depende de la época.', 'Depende de la tecnología.']),
 T('Renovables y no renovables', m('esquema', items=[{'nombre': 'Dos grupos de recursos', 'cols': ['Tipo', '¿Se repone?', 'Ejemplos'], 'filas': [['Renovable', 'Sí, si se usa con cuidado', 'viento, bosques, peces'], ['No renovable', 'No a escala humana', 'petróleo, gas, carbón, minerales']], 'cierre': 'La pregunta clave es cuánto tarda en reponerse.'}]),
   CL('¿El recurso es renovable o no renovable?', ['Renovable', 'No renovable'], [['El viento', 0], ['La luz del Sol', 0], ['Un bosque', 0], ['Los peces del mar', 0], ['El petróleo', 1], ['El gas natural', 1], ['El carbón', 1], ['El cobre', 1]]),
   ('Recurso renovable', 'Es el que la naturaleza vuelve a producir en un tiempo corto en comparación con la vida de las personas.'),
   'Un recurso no renovable, en cambio, se formó a lo largo de millones de años, de modo que lo que se extrae hoy no se repone para las próximas generaciones. Distinguir los dos grupos ayuda a decidir cómo y a qué ritmo conviene usarlos.',
   ['Renovable: se repone.', 'No renovable: se acaba.']),
 T('Usar sin agotar', m('reserva'), m('reserva_x'),
   ('Uso sostenible', 'Es el aprovechamiento que cubre las necesidades actuales sin impedir que las próximas generaciones cubran las suyas.'),
   'Ser renovable no alcanza para estar a salvo. Si se pesca o se tala más rápido de lo que la naturaleza repone, la reserva disminuye período tras período. Por eso se fijan temporadas, cupos y zonas protegidas que dan tiempo para que el recurso se recupere.',
   ['Importa el ritmo.', 'Lo renovable también se agota.'])],
 'recuerda': [
   R('Necesidad', 'Es algo que las personas requieren para vivir o para mejorar su forma de vida.', 'el abrigo en invierno'),
   R('Reserva', 'Es la cantidad de un recurso que se conoce y que podría aprovecharse.', 'gas bajo tierra'),
   R('Sobreexplotación', 'Es sacar un recurso más rápido de lo que la naturaleza puede volver a producirlo.', 'pesca excesiva'),
   R('Cupo', 'Es el límite de cantidad que se permite extraer durante un período determinado.', 'toneladas de pesca por año')]},
'2': {'temas': [
 T('Cómo se formaron', m('formacion_fosil'), m('formacion_fosil_x'),
   ('Combustibles fósiles', 'Son el petróleo, el gas y el carbón, formados a partir de restos de seres vivos enterrados hace millones de años.'),
   'El petróleo y gran parte del gas se originaron sobre todo a partir de organismos pequeños que vivían en el agua, mientras que el carbón proviene principalmente de restos de plantas de antiguos pantanos. En los dos casos, el proceso llevó muchísimo tiempo.',
   ['Restos de seres vivos.', 'Millones de años.']),
 T('Del pozo al surtidor', REC('El camino del petróleo', '🛢️', [['Exploración', '🔍', 'se estudian las rocas para encontrar un yacimiento'], ['Extracción', '🏗️', 'desde un pozo se saca el petróleo crudo'], ['Transporte', '🚢', 'viaja por oleoductos o en barcos'], ['Refinería', '🏭', 'se separa en nafta, gasoil y otros productos'], ['Consumo', '⛽', 'llega a estaciones de servicio e industrias']]),
   O('Ordená el camino del petróleo.', ['Se busca un yacimiento', 'Se extrae el crudo desde un pozo', 'Se transporta en barcos u oleoductos', 'La refinería lo separa en productos', 'Se consume en estaciones e industrias']),
   ('Recurso estratégico', 'Es un recurso del que dependen actividades muy importantes, y por eso interesa mucho a los países.'),
   'Del petróleo no solo salen combustibles: también se obtienen plásticos, telas sintéticas y asfalto. Como el transporte, las industrias y la electricidad dependen en buena medida de estas fuentes, los países que no producen lo suficiente tienen que comprarlas afuera.',
   ['Muchos usos.', 'Quien no produce, importa.']),
 T('El costo de quemarlos', m('grafico', items=[GR('Dióxido de carbono en el aire', 'años desde 1900', 'partes por millón', 'valores aproximados', [[60, 317], [80, 339], [100, 370], [120, 414]], 'El 60 es 1960 y el 120 es 2020: la concentración subió de unas 317 a unas 414 partes por millón.')]),
   EL([('Según las mediciones, ¿qué pasó con el dióxido de carbono del aire en las últimas décadas?', ['Fue aumentando', 'Fue disminuyendo', 'Se mantuvo igual'], 'Mirá hacia dónde va la línea.'), ('Para obtener la misma energía, ¿cuál de estos combustibles emite más?', ['El carbón', 'El gas natural', 'El petróleo'], 'Está en la explicación.')]),
   ('Dióxido de carbono', 'Es un gas que se libera al quemar combustibles y que ayuda a retener calor en la atmósfera.'),
   'Las mediciones muestran que la cantidad de este gas en el aire viene creciendo desde hace décadas, en buena parte por la quema de petróleo, gas y carbón. Entre los tres, el carbón es el que más emite para obtener la misma energía.',
   ['Quemarlos emite gas.', 'El carbón emite más.'])],
 'recuerda': [
   R('Yacimiento', 'Es el lugar donde se concentra un recurso del subsuelo en cantidad suficiente para extraerlo.', 'un yacimiento de gas'),
   R('Refinería', 'Es la planta industrial donde el petróleo crudo se separa y transforma en distintos productos.', 'de crudo a nafta'),
   R('Importar', 'Es comprar productos o recursos que vienen de otro país para usarlos en el propio.', 'comprar gas'),
   R('No renovable', 'Es un recurso que se usa mucho más rápido de lo que la naturaleza puede formarlo.', 'el carbón')]},
'3': {'temas': [
 T('Cuánta agua dulce hay', m('agua_planeta'), m('agua_planeta_x'),
   ('Agua dulce', 'Es la que tiene muy pocas sales disueltas, como la de los glaciares, los ríos y muchas aguas subterráneas.'),
   'Vista desde lejos, la Tierra parece tener agua de sobra, pero casi toda está en los océanos y es salada. Además, no toda la dulce está al alcance, porque una gran parte forma hielos lejanos o se encuentra a mucha profundidad.',
   ['Casi toda es salada.', 'Poca está a mano.']),
 T('Un reparto desigual', m('reparto_agua'),
   m('reparto_agua_x'),
   ('Estrés hídrico', 'Es la situación en la que el agua disponible no alcanza para cubrir las necesidades de una población.'),
   'Las lluvias no caen de forma pareja: hay regiones donde llueve muchísimo todo el año y otras donde casi no llueve. También influye cuántas personas dependen de cada fuente, así que una zona con ríos puede tener problemas si la demanda es muy grande.',
   ['Importan las lluvias.', 'Importa cuánta gente la usa.']),
 T('Aguas compartidas', m('acuifero'),
   m('acuifero_x'),
   ('Acuífero', 'Es una capa de rocas o sedimentos bajo la tierra que guarda agua y permite extraerla.'),
   'Los ríos y los acuíferos no respetan los límites del mapa. El acuífero Guaraní, por ejemplo, está bajo la Argentina, Brasil, Paraguay y Uruguay, así que lo que se haga con esa agua en un lugar interesa a todos y requiere acuerdos.',
   ['Cruzan límites.', 'Hacen falta acuerdos.'])],
 'recuerda': [
   R('Consumo agrícola', 'Es el agua que usa la producción de alimentos, el mayor uso de agua dulce del mundo.', 'regar cultivos'),
   R('Potabilizar', 'Es tratar el agua para que las personas puedan beberla sin riesgos para su salud.', 'una planta potabilizadora'),
   R('Afluente', 'Es un curso de agua que desemboca en otro más importante y le aporta caudal.', 'un arroyo que llega al río'),
   R('Glaciar', 'Es una gran masa de hielo que se forma con nieve acumulada y que se desplaza lentamente.', 'reserva de agua dulce')]},
'4': {'temas': [
 T('Materias primas y precios', m('mercado'), m('mercado_x'),
   ('Materia prima', 'Es un producto básico, con poca o ninguna elaboración, que se usa para fabricar otros productos.'),
   'Productos como la soja, el café, el cobre o el petróleo se compran y venden en mercados de todo el mundo. Su precio cambia según cuánto se ofrece y cuánto se quiere comprar, y quien los produce no puede fijarlo por su cuenta.',
   ['Se venden en el mundo.', 'El precio cambia.']),
 T('Dónde están los minerales', m('minerales_mapa'), m('minerales_mapa_x'),
   ('Mineral', 'Es un material natural de la corteza terrestre del que pueden obtenerse metales y otras sustancias útiles.'),
   'Algunos minerales se volvieron muy importantes porque están en cables, edificios, celulares y baterías. Como los depósitos se concentran en ciertos lugares, muchos países que los necesitan dependen de quienes los extraen, y eso influye en el comercio y en las relaciones internacionales.',
   ['Se concentran en pocos lugares.', 'Generan dependencia.']),
 T('El riesgo de depender', m('grafico', items=[GR('Ingresos de un país que vende un solo producto (ejemplo)', 'año', 'millones', 'ejemplo', [[1, 100], [2, 120], [3, 70], [4, 55], [5, 90]], 'Entre el año 2 y el año 4 el precio cayó, y los ingresos bajaron de 120 a 55 millones.')]),
   EL([('¿Qué ayuda a un país a depender menos de un solo producto?', ['Producir y vender cosas variadas', 'Vender solo ese producto', 'Dejar de producir'], 'Pensá en repartir el riesgo.'), ('¿Qué es agregar valor?', ['Elaborar la materia prima antes de venderla', 'Vender la materia prima más rápido', 'Guardarla sin usarla'], 'Pensá en transformar.')]),
   ('Diversificar', 'Es ampliar la variedad de actividades y productos para que la economía no dependa de uno solo.'),
   'Cuando casi todos los ingresos vienen de un único producto, una caída de su precio golpea de repente al trabajo y a las cuentas del país. Elaborar las materias primas antes de venderlas y desarrollar otras actividades permite repartir el riesgo entre varias fuentes.',
   ['No depender de uno solo.', 'Agregar valor ayuda.'])],
 'recuerda': [
   R('Precio internacional', 'Es el valor al que se compra y se vende un producto en el comercio entre países.', 'el precio del cobre'),
   R('Exportar', 'Es vender a otro país productos o servicios que se obtuvieron o fabricaron en el propio.', 'vender café afuera'),
   R('Valor agregado', 'Es lo que suma cada etapa de trabajo cuando transforma un producto en otro más elaborado.', 'de cacao a chocolate'),
   R('Cultivo comercial', 'Es el que se produce principalmente para venderlo y no para consumirlo en el lugar.', 'soja para exportar')]},
}
NB(L5['3']['temas'][2], 'Los ríos y los acuíferos no respetan los límites del mapa. Muchos están bajo varios países o los atraviesan, así que lo que se haga con esa agua en un lugar interesa también a los demás y por eso requiere acuerdos para cuidarla.')

A5 = {
'1': [
 CLA('[[esquema]] Completá el esquema de los recursos.', ['Renovable', 'No renovable'], [('Energía del viento', 'Renovable'), ('Hierro', 'No renovable'), ('Madera de un bosque cuidado', 'Renovable'), ('Gas natural', 'No renovable')], 'Cuánto tarda en reponerse.'),
 UNI('[[memorama]] Uní cada concepto con su ejemplo.', [('Recurso renovable', 'la luz solar'), ('Recurso no renovable', 'el carbón'), ('Sobreexplotación', 'pescar más de lo que se repone'), ('Uso sostenible', 'respetar la temporada de pesca')], 'Pensá en cada definición.'),
 NUM('Un bosque repone 30 árboles por año y se talan 50. ¿Cuántos árboles menos habrá después de 3 años?', 60, 'Se pierden 20 por año.'),
 MC('Tomi dice que, como los peces son renovables, se puede pescar sin ningún límite. ¿Qué error comete?', ['Olvida que importa el ritmo de uso', 'Olvida que los peces son minerales', 'No comete ningún error'], 'Olvida que importa el ritmo de uso', 'Lo renovable también se agota.', 'error')],
'2': [
 ORD('[[etapas]] Ordená cómo se formó un yacimiento.', ['Viven organismos en el agua', 'Sus restos se acumulan en el fondo', 'Los cubren capas de sedimentos', 'La presión y el calor los transforman'], 'De la vida al yacimiento.'),
 CLA('[[sectores]] Ubicá cada actividad en su sector.', ['Primario', 'Secundario', 'Terciario'], [('Extraer petróleo del pozo', 'Primario'), ('Refinar el crudo', 'Secundario'), ('Vender nafta en una estación', 'Terciario'), ('Fabricar plástico', 'Secundario')], 'Obtener, transformar o brindar un servicio.'),
 MS('Elegí los DOS productos que se obtienen del petróleo.', ['Asfalto', 'Plásticos', 'Madera', 'Sal marina'], ['Asfalto', 'Plásticos'], 'No solo sirve como combustible.'),
 KW('Un país usa mucho gas y produce muy poco. Explicá qué tiene que hacer y qué riesgo corre.', 'Pensá en comprar afuera y en los precios.', [['import', 'compr', 'traer'], ['depend', 'precio', 'falt', 'caro', 'cort', 'riesgo']], 2, 'Tiene que importar y depende de otros y del precio.', 'analizar')],
'3': [
 {'t': 'table_fill', 'p': '[[comparativa]] La Zona A tiene 90 unidades de agua y necesita 40. La Zona B tiene 60 y necesita 95. Completá con SÍ o NO.', 'o': {'columnas': ['Pregunta', 'Zona A', 'Zona B'], 'filas': [['¿Le alcanza el agua?', '', ''], ['¿Tiene estrés hídrico?', '', '']]}, 'r': {'celdas': {'1|Zona A': ['si', 'sí'], '1|Zona B': ['no'], '2|Zona A': ['no'], '2|Zona B': ['si', 'sí']}}, 'e': 'Compará lo que hay con lo que se necesita.', 'n': 'aplicar'},
 CLA('[[arbol:Un acuífero compartido queda contaminado]] Clasificá cada idea.', ['Causa', 'Consecuencia'], [('Se filtran desechos de una industria', 'Causa'), ('No hay controles ni acuerdos entre los países', 'Causa'), ('Otros países reciben agua dañada', 'Consecuencia'), ('Hay menos agua apta para beber', 'Consecuencia')], 'Qué lo provoca y qué trae.', 'analizar'),
 FB('Cuando el agua disponible no alcanza para la población hay estrés ___.', [['hídrico', 'hidrico']], 'Se relaciona con el agua.'),
 MC('¿Qué actividad usa más agua dulce en el mundo?', ['La agricultura', 'El consumo en los hogares', 'La navegación'], 'La agricultura', 'Producir alimentos requiere mucho riego.', 'recordar')],
'4': [
 NUM('[[mercado:100,1:0,1]] La demanda es 100 menos el precio y la oferta es igual al precio. Buscá el precio de equilibrio.', 50, 'Las dos cantidades dan 50.'),
 CLA('[[balanza]] Un país quiere vivir solo de exportar un mineral. Pesá los argumentos.', ['A favor', 'En contra'], [('Puede ingresar mucho dinero cuando el precio es alto', 'A favor'), ('La extracción puede dar empleo', 'A favor'), ('Si el precio cae, bajan de golpe los ingresos', 'En contra'), ('El mineral no se repone', 'En contra')], 'Cada argumento va de un lado.', 'analizar'),
 KW('[[dilema]] Una empresa quiere extraer un mineral cerca de un pueblo. ¿Qué harías? Justificá pensando en el trabajo y en el ambiente.', 'Nombrá los dos aspectos.', [['trabaj', 'empleo', 'dinero', 'ingreso', 'econom'], ['ambiente', 'agua', 'contamin', 'suelo', 'salud', 'pueblo']], 2, 'Hay que pesar los beneficios y los cuidados.', 'analizar'),
 ODD('Tres son materias primas y una es un producto elaborado. ¿Cuál es el intruso?', ['Una barra de chocolate', 'Grano de cacao', 'Mineral de cobre', 'Petróleo crudo'], 'Una barra de chocolate', 'Ya fue transformada.')],
'5': [
 CLA('[[sectores]] Repaso: ¿a qué sector pertenece?', ['Primario', 'Secundario', 'Terciario'], [('Cosechar café', 'Primario'), ('Tostar y envasar café', 'Secundario'), ('Transportar el café en camión', 'Terciario'), ('Extraer cobre', 'Primario')], 'Obtener, transformar o brindar un servicio.'),
 MS('[[chequeo]] Un mensaje dice: «¡URGENTE! En un mes se acaba toda el agua del mundo. No dice quién lo estudió. ¡Reenvialo ya!». Marcá las DOS señales de alerta.', ['No indica quién lo estudió', 'Pide reenviarlo con apuro', 'Habla sobre el agua', 'Está escrito en español'], ['No indica quién lo estudió', 'Pide reenviarlo con apuro'], 'Revisá la fuente y la presión para compartir.', 'analizar'),
 UNI('[[memorama]] Uní cada palabra con su pista.', [('Acuífero', 'agua bajo la tierra'), ('Yacimiento', 'concentración de un recurso'), ('Refinería', 'transforma el crudo'), ('Diversificar', 'no depender de un solo producto')], 'Repasá la misión.'),
 TF('El carbón se repone tan rápido como se usa.', 'Falso', 'Tarda millones de años en formarse.')],
}
E5 = [
 [1, MC('¿Cuál de estos es un recurso no renovable?', ['El petróleo', 'El viento', 'La luz solar'], 'El petróleo', 'No se repone a escala humana.', 'recordar')],
 [1, TF('Un recurso renovable nunca puede agotarse.', 'Falso', 'Si se usa muy rápido, se agota.', 'error')],
 [1, NUM('Una reserva de 200 unidades repone 5 y pierde 25 por período. ¿Cuántas quedan después de 4 períodos?', 120, 'Pierde 20 por período.')],
 [2, ORD('Ordená el camino del petróleo.', ['Exploración', 'Extracción', 'Refinería', 'Consumo'], 'Primero hay que encontrarlo.')],
 [2, MC('¿Qué combustible fósil emite más dióxido de carbono para la misma energía?', ['El carbón', 'El gas natural', 'El petróleo'], 'El carbón', 'Es el que más emite.', 'recordar')],
 [2, KW('Explicá por qué los combustibles fósiles son no renovables.', 'Compará el tiempo de formación y el de uso.', [['millones', 'mucho tiempo', 'tarda', 'lent'], ['rápido', 'rapido', 'usa', 'consum', 'gast', 'repon']], 2, 'Tardan millones de años y se consumen mucho más rápido.', 'analizar')],
 [3, MS('Elegí las DOS afirmaciones correctas.', ['Casi toda el agua es salada', 'Mucha agua dulce está congelada', 'Las lluvias son iguales en todos lados', 'Los acuíferos nunca cruzan límites'], ['Casi toda el agua es salada', 'Mucha agua dulce está congelada'], 'Repasá el reparto del agua.')],
 [3, FB('La capa subterránea que guarda agua y permite extraerla se llama ___.', [['acuífero', 'acuifero']], 'Está bajo la tierra.')],
 [3, MC('Dos países comparten un río. ¿Qué conviene para cuidarlo?', ['Acordar reglas entre ambos', 'Que cada uno lo use sin avisar', 'Borrarlo del mapa'], 'Acordar reglas entre ambos', 'El agua compartida requiere acuerdos.')],
 [4, MC('Si un país vende un solo producto y su precio cae, ¿qué es esperable?', ['Que bajen sus ingresos', 'Que suban sus ingresos', 'Que nada cambie'], 'Que bajen sus ingresos', 'Depende de ese precio.', 'analizar')],
 [4, UNI('Uní cada mineral o producto con un uso.', [('Cobre', 'cables'), ('Litio', 'baterías'), ('Hierro', 'acero'), ('Cacao', 'chocolate')], 'Pensá en cada industria.')],
 [4, TF('Elaborar una materia prima antes de venderla le agrega valor.', 'Verdadero', 'Cada etapa suma valor.')],
 [4, MC('¿Cuál es un ejemplo de diversificar?', ['Sumar nuevas actividades productivas', 'Vender más de lo mismo y nada más', 'Cerrar las demás industrias'], 'Sumar nuevas actividades productivas', 'Se reparte el riesgo.')],
]
CARP5 = {
'1': [('Una comunidad empieza a usar un material de sus rocas recién cuando aprende a trabajarlo. ¿Cómo se llama ese elemento al aprovecharlo?', ['recurso natural', 'un recurso natural', 'recurso', 'un recurso'], 'Un recurso natural.', 'aplicar'),
      ('Un molino produce electricidad con el viento de una llanura todos los días. ¿El viento es un recurso renovable o no renovable?', ['renovable', 'es renovable', 'un recurso renovable'], 'Renovable.', 'aplicar'),
      ('Un lago tiene 500 peces, nacen 40 por año y se pescan 90. ¿Cuántos peces menos hay al terminar el primer año?', ['50', 'cincuenta'], '50 peces menos.', 'analizar'),
      ('Bruno dijo que el cobre es renovable porque en la mina todavía queda mucho. ¿Cómo es en realidad ese recurso?', ['no renovable', 'es no renovable'], 'No renovable.', 'error')],
'2': [('En una excavación se explica que antiguos restos de plantas de pantano quedaron enterrados millones de años. ¿Qué combustible originaron principalmente?', ['carbon', 'carbón', 'el carbón', 'el carbon'], 'El carbón.', 'aplicar'),
      ('Una planta industrial recibe petróleo crudo y lo separa en nafta, gasoil y otros productos. ¿Cómo se llama esa planta?', ['refineria', 'refinería', 'una refinería', 'la refinería'], 'Refinería.', 'aplicar'),
      ('Las mediciones pasaron de 317 partes por millón de dióxido de carbono a 414. ¿Cuántas partes por millón aumentaron?', ['97'], '97 partes por millón.', 'analizar'),
      ('Caro escribió que del petróleo solamente se obtienen combustibles. Nombrá un material muy usado en envases que demuestra su error.', ['plastico', 'plástico', 'el plástico', 'plásticos', 'plasticos'], 'El plástico.', 'error')],
'3': [('En un lugar casi no llueve y el agua no alcanza para quienes viven allí. ¿Cómo se llama esa situación de falta?', ['estres hidrico', 'estrés hídrico', 'el estrés hídrico', 'escasez de agua', 'escasez'], 'Estrés hídrico.', 'aplicar'),
      ('Un pueblo perfora un pozo y saca agua de una capa de rocas que está bajo la tierra. ¿Cómo se llama esa capa?', ['acuifero', 'acuífero', 'un acuífero', 'el acuífero'], 'Acuífero.', 'aplicar'),
      ('De cada 100 litros de agua dulce, cerca de 69 están en un mismo estado, en zonas muy frías. ¿Dónde está esa parte?', ['en los hielos', 'hielos', 'en hielos', 'en los glaciares', 'glaciares', 'congelada'], 'En los hielos.', 'analizar'),
      ('Iván afirmó que como la Tierra se ve azul, casi toda su agua sirve para beber. ¿Cómo es casi toda esa agua?', ['salada', 'es salada'], 'Salada.', 'error')],
'4': [('Una empresa compra granos de cacao y fabrica barras de chocolate para venderlas. ¿Qué es el cacao para esa fábrica?', ['materia prima', 'una materia prima', 'la materia prima'], 'Materia prima.', 'aplicar'),
      ('Una fábrica de cables eléctricos necesita un metal que Chile y Perú producen en gran cantidad. ¿Cuál es?', ['cobre', 'el cobre'], 'El cobre.', 'aplicar'),
      ('Los ingresos de un país bajaron de 120 a 55 millones cuando cayó el precio de su producto. ¿Cuántos millones perdió?', ['65'], '65 millones.', 'analizar'),
      ('Nina propone que, para correr menos riesgo, el país venda un único producto. ¿Qué debería hacer en realidad con sus actividades?', ['diversificar', 'diversificarlas', 'diversificar la economía'], 'Diversificar.', 'error')],
}
NEU5 = {}

# ============ MISIÓN 6 ============
ROT = {'nombre': 'Rotación', 'ficha': '🚜', 'centro': 'rotación', 'et': [['Trigo', '🌾', 'se siembra un cereal y quedan rastrojos que cubren el suelo'], ['Soja', '🌱', 'una legumbre que, con ciertas bacterias, aporta nitrógeno'], ['Maíz', '🌽', 'otro cereal, con raíces y restos distintos'], ['Descanso con cobertura', '🍀', 'plantas que protegen el suelo entre cosechas']]}
L6 = {
'1': {'temas': [
 T('El suelo por dentro', m('perfil_suelo'), m('perfil_suelo_x'),
   ('Suelo', 'Es la capa superficial de la Tierra, con minerales, restos orgánicos, agua, aire y seres vivos.'),
   'Parece algo quieto, pero está lleno de actividad: lombrices, hongos y bacterias descomponen restos y devuelven nutrientes que las plantas usan. Como su formación es lentísima, a escala de una vida humana conviene tratarlo como un bien que cuesta mucho recuperar.',
   ['Tiene vida.', 'Se forma muy lento.']),
 T('Erosión y desmonte', m('erosion'), m('erosion_x'),
   ('Erosión', 'Es el desgaste y el arrastre del suelo provocados por agentes como el agua y el viento.'),
   'La erosión existe en la naturaleza, pero se acelera cuando se quita la vegetación, se cría demasiado ganado en un mismo lugar o se trabaja mal la tierra. En el Gran Chaco argentino, el desmonte para sembrar dejó muchos suelos más expuestos.',
   ['Agua y viento arrastran.', 'La cobertura protege.']),
 T('Cuidar el suelo', m('ciclo', items=[ROT]),
   U('Uní cada práctica con la forma en que ayuda.', [['Alternar cultivos', 'cambia la especie que se siembra'], ['Dejar restos de la cosecha', 'mantiene tapada la tierra'], ['Plantar barreras de árboles', 'ponen un freno al viento'], ['Sembrar siempre lo mismo', 'puede agotar algunos nutrientes']]),
   ('Rotación de cultivos', 'Es la práctica de alternar distintas especies en un mismo campo a lo largo de las temporadas.'),
   'Sembrar siempre lo mismo puede agotar ciertos nutrientes y favorecer plagas. Alternar cultivos, dejar restos de la cosecha sobre la tierra y plantar barreras de árboles son decisiones que ayudan a producir y, al mismo tiempo, a conservar la capacidad del suelo.',
   ['Alternar cultivos.', 'Mantener cubierta la tierra.'])],
 'recuerda': [
   R('Desertificación', 'Es la degradación de tierras secas hasta que pierden gran parte de su capacidad productiva.', 'campos secos sin cobertura'),
   R('Deforestación', 'Es la eliminación de bosques, que deja el suelo sin la protección de árboles y raíces.', 'desmonte para sembrar'),
   R('Sobrepastoreo', 'Es tener más animales de los que un terreno soporta, hasta dejarlo casi sin pasto.', 'suelo pisoteado y pelado'),
   R('Siembra directa', 'Es sembrar sin arar, dejando sobre la tierra los restos del cultivo anterior.', 'sembrar sobre rastrojo')]},
'2': {'temas': [
 T('Aire, agua y tierra', m('esquema', items=[{'nombre': 'Tres tipos de contaminación', 'cols': ['Dónde', 'Una causa', 'Un efecto'], 'filas': [['Aire', 'humo de autos y fábricas', 'problemas para respirar'], ['Agua', 'desagües sin tratar', 'agua no apta y peces muertos'], ['Tierra', 'basurales y derrames', 'suelos y napas dañados']], 'cierre': 'Lo que contamina un ambiente puede pasar a otro.'}]),
   CL('¿Qué se contamina principalmente?', ['Aire', 'Agua', 'Tierra'], [['El humo de una chimenea', 0], ['El gas de los caños de escape', 0], ['Un desagüe industrial que cae al río', 1], ['Cloacas sin tratar en un arroyo', 1], ['Un basural a cielo abierto', 2], ['Pilas enterradas en un baldío', 2]]),
   ('Contaminación', 'Es la presencia en el ambiente de sustancias o energías que causan daño a los seres vivos.'),
   'El aire, el agua y la tierra están conectados, así que un problema rara vez se queda quieto. La lluvia puede arrastrar residuos desde un basural hasta un arroyo, y sustancias que salen por una chimenea terminan depositándose sobre campos y ciudades alejadas.',
   ['Tres ambientes.', 'Se conectan entre sí.']),
 T('Un río que cruza una ciudad', REC('Lo que recibe un río', '🌊', [['Río arriba', '🏞️', 'el agua llega con pocos residuos'], ['Industrias', '🏭', 'algunas descargan líquidos sin tratarlos'], ['Barrios sin cloacas', '🏘️', 'llegan aguas servidas'], ['Basura', '🗑️', 'los residuos se acumulan en las orillas'], ['Río abajo', '☣️', 'el agua llega muy contaminada']]),
   EL([('¿Cuál de estos es un efluente?', ['El líquido que sale de las cloacas al río', 'El agua de lluvia que recién cae', 'Un árbol de la orilla'], 'Es un líquido de desecho.'), ('¿Qué exige recuperar un río muy contaminado?', ['Controles, obras y trabajo durante años', 'Una sola limpieza en un día', 'Esperar sin hacer nada'], 'Está en la explicación.')]),
   ('Efluente', 'Es el líquido de desecho que sale de una industria o de las cloacas hacia el ambiente.'),
   'En muchas ciudades, un mismo río recibe efluentes de fábricas, aguas de las cloacas y basura. La cuenca Matanza-Riachuelo, en Buenos Aires, es un caso conocido en la Argentina: recuperarla exige controles, obras de saneamiento y la participación de muchas instituciones durante años.',
   ['Varias fuentes a la vez.', 'Recuperar lleva tiempo.']),
 T('Local, regional o global', m('escalas'), m('escalas_x'),
   ('Escala', 'Es el tamaño del área que abarca un problema y de la que participan quienes pueden resolverlo.'),
   'Reconocer el alcance ayuda a saber quién tiene que actuar. Un basural de un barrio puede tratarlo el municipio, una cuenca compartida requiere que varios gobiernos coordinen, y los gases que se acumulan en la atmósfera necesitan compromisos entre países de todo el mundo.',
   ['El alcance cambia.', 'También quién responde.'])],
 'recuerda': [
   R('Napa', 'Es el agua que se encuentra bajo la tierra y que puede extraerse mediante pozos.', 'agua de un pozo'),
   R('Basural', 'Es un lugar donde se arroja basura sin los cuidados necesarios para proteger el ambiente.', 'residuos a cielo abierto'),
   R('Saneamiento', 'Es el conjunto de obras y acciones para tratar los desechos y cuidar la salud.', 'una planta de tratamiento'),
   R('Lluvia ácida', 'Es la lluvia que arrastra sustancias contaminantes del aire y puede dañar plantas y edificios.', 'bosques dañados')]},
'3': {'temas': [
 T('El efecto invernadero', m('invernadero'), m('invernadero_x'),
   ('Efecto invernadero', 'Es lo que ocurre cuando algunos gases del aire no dejan escapar de inmediato toda la energía que devuelve la superficie.'),
   'Gracias a este fenómeno, que existe desde mucho antes de las fábricas, la superficie conserva un abrigo que permite vivir en ella. La dificultad surge cuando las sociedades agregan enormes cantidades de esos gases: el abrigo se vuelve más grueso y los promedios de temperatura aumentan.',
   ['Es natural.', 'Hoy está reforzado.']),
 T('El carbono se mueve', m('ciclo', ciclo='carbono'),
   U('Uní cada proceso con lo que pasa con el carbono.', [['Fotosíntesis', 'las plantas lo toman del aire'], ['Respiración', 'los seres vivos lo devuelven'], ['Combustión', 'al quemar se libera al aire'], ['Descomposición', 'se libera desde restos muertos']]),
   ('Ciclo del carbono', 'Es el recorrido por el cual el carbono pasa entre el aire, los seres vivos, el suelo y los océanos.'),
   'Las plantas toman dióxido de carbono para crecer y los seres vivos lo devuelven al respirar y descomponerse. Quemar combustibles fósiles agrega carbono que estuvo guardado bajo tierra millones de años, y talar bosques reduce la cantidad de árboles que lo absorben.',
   ['Quemar suma gas.', 'Talar reduce la absorción.']),
 T('Consecuencias', m('consecuencias_clima'),
   EL([('¿Por qué sube el nivel del mar?', ['Se derrite hielo de tierra y el agua se dilata', 'Llueve solamente sobre el mar', 'El fondo del mar desaparece'], 'Son dos causas ligadas al calor.'), ('¿Qué efecto se relaciona con el cambio climático?', ['Olas de calor más intensas', 'Días más largos', 'Menos gravedad'], 'Pensá en la temperatura.')]),
   ('Cambio climático', 'Es la modificación del clima que se mantiene durante décadas y que hoy se debe sobre todo a actividades humanas.'),
   'Un aumento que parece pequeño altera el funcionamiento de todo el sistema. Los glaciares retroceden, el nivel del mar sube y cambian las lluvias, con sequías en unos lugares e inundaciones en otros. En la Argentina esto se nota en el campo, el litoral y la cordillera.',
   ['Sube la temperatura.', 'Cambian las lluvias.'])],
 'recuerda': [
   R('Metano', 'Es un gas de efecto invernadero que producen, entre otras fuentes, el ganado y los arrozales.', 'la digestión de las vacas'),
   R('Temperatura media', 'Es el valor que resume muchas mediciones de temperatura tomadas en distintos momentos y lugares.', 'promedio anual'),
   R('Mitigación', 'Es el conjunto de acciones que buscan reducir las causas del cambio climático.', 'emitir menos gases'),
   R('Adaptación', 'Es prepararse para convivir con los efectos del cambio climático y reducir los daños.', 'obras contra inundaciones')]},
'4': {'temas': [
 T('Acuerdos mundiales', m('acuerdos_clima'),
   U('Uní cada acuerdo con lo que trató o buscó.', [['Cumbre de la Tierra de Río', 'tratar juntos clima y biodiversidad'], ['Protocolo de Kioto', 'metas para países desarrollados'], ['Acuerdo de París', 'quedar muy por debajo de 2 grados']]),
   ('Acuerdo internacional', 'Es un compromiso entre varios países para actuar frente a un problema que ninguno puede resolver solo.'),
   'En 1992 los países discutieron en Río de Janeiro cómo cuidar el clima y la biodiversidad. El Protocolo de Kioto fijó metas de reducción para países desarrollados, y el Acuerdo de París buscó que el calentamiento quede muy por debajo de los dos grados.',
   ['Problemas compartidos.', 'Compromisos entre países.']),
 T('Leyes que protegen', m('esquema', items=[{'nombre': 'Leyes ambientales argentinas', 'cols': ['Ley', 'Año', 'Qué protege'], 'filas': [['Bosques Nativos', '2007', 'ordena dónde se puede desmontar'], ['Glaciares', '2010', 'cuida reservas de agua']], 'cierre': 'Una ley sirve si además se controla que se cumpla.'}]),
   EL([('¿Qué hace falta además de aprobar una ley ambiental?', ['Controlar que se cumpla', 'Guardarla sin difundirla', 'Esperar que nadie la lea'], 'Pensá en la práctica.'), ('¿Qué puede ordenar una ley de bosques?', ['Dónde se permite desmontar y dónde no', 'Cuánto llueve cada año', 'La altura de las montañas'], 'Una ley regula actividades.')]),
   ('Ley ambiental', 'Es una norma obligatoria que regula actividades para proteger el ambiente y la salud de las personas.'),
   'Cada país dicta sus propias normas. En la Argentina, la ley de Bosques Nativos ordena el uso de esos bosques y la ley de Glaciares protege reservas de agua. Para que tengan efecto, el Estado tiene que controlar y la población necesita conocerlas.',
   ['Obligan a cumplir.', 'Necesitan control.']),
 T('Actuar en el barrio', REC('De un problema a una acción', '🙋', [['Observar', '👀', 'el grupo reconoce un problema de su entorno'], ['Investigar', '🔎', 'busca causas y datos confiables'], ['Proponer', '💡', 'piensa soluciones posibles'], ['Participar', '🗣️', 'presenta la propuesta a quienes deciden'], ['Evaluar', '✅', 'revisa si la acción dio resultado']]),
   CL('¿Es una acción personal o una acción colectiva?', ['Personal', 'Colectiva'], [['Cerrar la canilla al cepillarte', 0], ['Apagar la luz al salir', 0], ['Llevar tu propia botella', 0], ['Organizar una huerta del barrio', 1], ['Presentar un pedido vecinal al municipio', 1], ['Hacer una jornada de reforestación', 1]]),
   ('Participación ciudadana', 'Es la intervención de las personas en los asuntos comunes, aportando ideas, información y reclamos.'),
   'Las grandes decisiones se toman en gobiernos y cumbres, pero muchas mejoras empiezan cerca. Un grupo que observa, junta datos y presenta una propuesta puede lograr cambios en la escuela o la plaza, y además aprende a controlar lo que prometen las autoridades.',
   ['Personal: la hace una persona sola.', 'Colectiva: se hace en grupo, con datos.'])],
 'recuerda': [
   R('Cumbre', 'Es una reunión en la que representantes de muchos países tratan un tema de importancia.', 'cumbre sobre el clima'),
   R('Audiencia pública', 'Es una reunión abierta donde la población puede opinar antes de una decisión importante.', 'antes de una gran obra'),
   R('Reforestar', 'Es volver a plantar árboles en un lugar donde se habían perdido por distintas causas.', 'plantar especies nativas'),
   R('Biodiversidad', 'Es la variedad de seres vivos y de relaciones que existen en un lugar o en el planeta.', 'especies de un bosque')]},
}
NB(L6['1']['temas'][1], 'La erosión existe en la naturaleza, pero se acelera cuando se quita la vegetación, se cría demasiado ganado en un mismo lugar o se trabaja mal la tierra. En el Gran Chaco sudamericano, el desmonte para sembrar dejó muchos suelos más expuestos.')
NB(L6['2']['temas'][1], 'En muchas ciudades, un mismo río recibe efluentes de fábricas, aguas de las cloacas y basura. Muchos ríos que cruzan grandes ciudades latinoamericanas están en esa situación: recuperarlos exige controles, obras de saneamiento y la participación de muchas instituciones durante años.')
NB(L6['3']['temas'][2], 'Un aumento que parece pequeño altera el funcionamiento de todo el sistema. Los glaciares retroceden, el nivel del mar sube y cambian las lluvias, con sequías en unos lugares e inundaciones en otros. En América Latina esto se nota en el campo, las zonas bajas y la cordillera.')
NB(L6['4']['temas'][1], 'Cada país dicta sus propias normas. Muchos tienen leyes que ordenan el uso de los bosques y otras que protegen reservas de agua como los glaciares. Para que tengan efecto, el Estado tiene que controlar que se cumplan y la población necesita conocerlas bien.')
L6['4']['temas'][1]['neutro'] = {'ejemplo': m('esquema', items=[{'nombre': 'Qué pueden proteger las leyes', 'cols': ['Tema', 'Qué regula', 'Qué cuida'], 'filas': [['Bosques', 'dónde se puede desmontar', 'suelos y especies'], ['Glaciares', 'qué actividades se permiten', 'reservas de agua']], 'cierre': 'Una ley sirve si además se controla que se cumpla.'}])}

A6 = {
'1': [
 CLA('[[arbol:La erosión acelerada del suelo]] Clasificá cada idea.', ['Causa', 'Consecuencia'], [('Quitar la vegetación', 'Causa'), ('Poner demasiados animales en un campo', 'Causa'), ('Pérdida de la capa fértil', 'Consecuencia'), ('Cosechas más pobres', 'Consecuencia')], 'Qué la provoca y qué trae.', 'analizar'),
 UNI('[[memorama]] Uní cada palabra con su pista.', [('Erosión', 'arrastre del suelo'), ('Siembra directa', 'sembrar sin arar'), ('Rotación', 'alternar cultivos'), ('Sobrepastoreo', 'demasiados animales')], 'Pensá en cada práctica.'),
 TF('El suelo que se pierde en una tormenta se vuelve a formar en pocas semanas.', 'Falso', 'Se forma muy lentamente.', 'error'),
 MC('En una ladera sin plantas llueve fuerte. ¿Qué ayudaría a que se pierda menos suelo?', ['Mantenerla cubierta con vegetación', 'Quitar también las raíces', 'Arar siguiendo la bajada'], 'Mantenerla cubierta con vegetación', 'La cobertura protege.')],
'2': [
 CLA('[[esquema]] Completá el esquema de la contaminación.', ['Aire', 'Agua', 'Tierra'], [('Humo de quemas', 'Aire'), ('Aguas servidas en un arroyo', 'Agua'), ('Basural a cielo abierto', 'Tierra'), ('Gases de una chimenea', 'Aire')], 'Dónde cae primero.'),
 ORD('[[etapas]] Ordená lo que le pasa a un río al cruzar una ciudad.', ['Llega con pocos residuos', 'Recibe descargas de fábricas', 'Se suman aguas de las cloacas', 'Sale de la ciudad muy contaminado'], 'Seguí el agua río abajo.'),
 MC('Una cuenca contaminada atraviesa tres provincias. ¿De qué escala es el problema?', ['Regional', 'Local', 'Global'], 'Regional', 'Abarca un área grande compartida.'),
 KW('Un basural está cerca de un arroyo. Explicá cómo podría llegar la contaminación al agua y qué harías.', 'Pensá en la lluvia y en una solución.', [['lluvia', 'arrastr', 'filtr', 'napa', 'escurr'], ['limpi', 'cerrar', 'trasladar', 'separar', 'tratar', 'reclam', 'municip', 'sacar']], 2, 'La lluvia arrastra o filtra residuos; hay que actuar sobre el basural.', 'analizar')],
'3': [
 NUM('[[recta:0:2:0,1]] La temperatura media subió de 0,5 a 1,2 grados por encima del valor de referencia. Marcá cuánto aumentó.', 0.7, '1,2 menos 0,5.'),
 CLA('[[esquema]] ¿La acción es de mitigación o de adaptación?', ['Mitigación', 'Adaptación'], [('Usar energía del viento', 'Mitigación'), ('Construir defensas contra inundaciones', 'Adaptación'), ('Reforestar para absorber gas', 'Mitigación'), ('Sembrar variedades que resisten la sequía', 'Adaptación')], 'Reducir la causa o prepararse para el efecto.', 'analizar'),
 FB('El gas que se libera al quemar combustibles fósiles y retiene calor es el dióxido de ___.', [['carbono']], 'Es el principal que sumamos.'),
 MC('Mora dice que el efecto invernadero es siempre malo y que habría que eliminarlo. ¿Qué le responderías?', ['El natural es necesario para la vida', 'Que sí, sobra por completo', 'Que no existe ningún efecto'], 'El natural es necesario para la vida', 'El problema es reforzarlo.', 'error')],
'4': [
 ORD('[[cronologia]] Ordená los acuerdos.', ['Protocolo de Montreal (1987)', 'Cumbre de la Tierra (1992)', 'Protocolo de Kioto (1997)', 'Acuerdo de París (2015)'], 'Mirá los años.'),
 KW('[[dilema]] En tu barrio quieren cortar árboles para hacer un estacionamiento. ¿Qué postura tomás? Justificá y proponé cómo participar.', 'Dá un motivo y una forma de participar.', [['árbol', 'arbol', 'sombra', 'aire', 'ambiente', 'auto', 'estacion', 'espacio'], ['reunión', 'reunion', 'audiencia', 'carta', 'firma', 'pedido', 'vecin', 'particip', 'municip', 'propon']], 2, 'Una postura con motivos y una forma de participar.', 'analizar'),
 MS('Elegí las DOS acciones colectivas.', ['Organizar una huerta del barrio', 'Presentar un pedido entre vecinos', 'Apagar tu velador', 'Cerrar tu canilla'], ['Organizar una huerta del barrio', 'Presentar un pedido entre vecinos'], 'Se hacen con otras personas.'),
 UNI('Uní cada hito con lo que buscó.', [('Montreal', 'proteger la capa de ozono'), ('Kioto', 'metas de reducción de emisiones'), ('París', 'limitar el calentamiento'), ('Audiencia pública', 'escuchar a la población')], 'Repasá cada uno.')],
'5': [
 MS('[[chequeo]] Un video dice: «¡El cambio climático es un invento! Lo asegura alguien que no da su nombre. ¡Compartilo antes de que lo borren!». Marcá las DOS señales de alerta.', ['No se sabe quién lo asegura', 'Apura para que se comparta', 'Habla del clima', 'Es un video'], ['No se sabe quién lo asegura', 'Apura para que se comparta'], 'Revisá quién habla y si te presiona.', 'analizar'),
 CLA('[[balanza]] Una ciudad quiere sumar carriles para bicicletas. Pesá los argumentos.', ['A favor', 'En contra'], [('Puede reducir el humo de los autos', 'A favor'), ('Facilita moverse haciendo actividad física', 'A favor'), ('Quita lugar para estacionar', 'En contra'), ('Requiere gastar en obras', 'En contra')], 'Cada argumento va de un lado.', 'analizar'),
 UNI('[[memorama]] Uní cada problema con una respuesta.', [('Erosión', 'cubrir el suelo'), ('Río contaminado', 'tratar los desagües'), ('Más gases en el aire', 'reducir emisiones'), ('Inundaciones', 'obras de defensa')], 'Pensá qué ataca cada uno.'),
 ODD('Tres son gases o fuentes de gases de efecto invernadero y uno no. ¿Cuál es el intruso?', ['Plantar un bosque', 'Quemar carbón', 'El metano', 'El dióxido de carbono'], 'Plantar un bosque', 'Los árboles absorben dióxido de carbono.')],
}
E6 = [
 [1, MC('¿Cómo se llama el desgaste y arrastre del suelo?', ['Erosión', 'Condensación', 'Reforestación'], 'Erosión', 'Lo hacen el agua y el viento.', 'recordar')],
 [1, MS('Elegí las DOS prácticas que cuidan el suelo.', ['Rotación de cultivos', 'Cortinas de árboles', 'Sobrepastoreo', 'Desmonte total'], ['Rotación de cultivos', 'Cortinas de árboles'], 'Protegen y reponen.')],
 [1, KW('Explicá por qué una ladera sin vegetación pierde más suelo cuando llueve.', 'Pensá en las raíces y en el agua.', [['raíz', 'raiz', 'raíces', 'raices', 'cubr', 'cobertura', 'proteg', 'sujet'], ['agua', 'lluvia', 'arrastr', 'gota', 'corre']], 2, 'Nada sujeta ni cubre el suelo y el agua lo arrastra.', 'analizar')],
 [2, UNI('Uní cada caso con su tipo de contaminación.', [('Humo de una fábrica', 'del aire'), ('Desagüe en un río', 'del agua'), ('Basural', 'de la tierra'), ('Bocinas constantes', 'sonora')], 'Mirá qué se afecta.')],
 [2, MC('¿Cuál es un problema de escala global?', ['La acumulación de gases en la atmósfera', 'Un volquete lleno en una esquina', 'Un charco sucio en un patio'], 'La acumulación de gases en la atmósfera', 'Afecta a todo el planeta.')],
 [2, TF('La contaminación del aire puede terminar afectando el suelo y el agua.', 'Verdadero', 'Los ambientes se conectan.')],
 [3, ORD('Ordená el recorrido de la energía.', ['Llega la luz del Sol', 'Se calienta la superficie', 'La superficie emite calor', 'Los gases retienen una parte'], 'Empieza en el Sol.')],
 [3, FB('Un gas que produce el ganado y retiene calor es el ___.', [['metano']], 'No es el dióxido de carbono.')],
 [3, MC('¿Por qué talar bosques influye en el cambio climático?', ['Quedan menos árboles que absorban gas', 'Los árboles fabrican petróleo', 'La tala enfría los océanos'], 'Quedan menos árboles que absorban gas', 'Las plantas toman dióxido de carbono.', 'analizar')],
 [4, MC('¿Qué acuerdo de 2015 buscó limitar el calentamiento?', ['El Acuerdo de París', 'El Protocolo de Montreal', 'El Protocolo de Kioto'], 'El Acuerdo de París', 'Se firmó en 2015.', 'recordar')],
 [4, CLA('Clasificá cada acción.', ['Personal', 'Colectiva'], [('Reutilizar tu bolsa', 'Personal'), ('Organizar una limpieza vecinal', 'Colectiva'), ('Cerrar la ducha a tiempo', 'Personal'), ('Participar en una audiencia con vecinos', 'Colectiva')], 'Solo o con otros.')],
 [4, TF('Aprobar una ley alcanza para proteger el ambiente, aunque nadie la controle.', 'Falso', 'Hay que hacerla cumplir.', 'error')],
 [4, ORD('Ordená cómo actuar ante un problema del barrio.', ['Observar el problema', 'Buscar datos y causas', 'Proponer una solución', 'Evaluar el resultado'], 'Primero entender.')],
]
CARP6 = {
'1': [('Después de talar una loma, cada tormenta se lleva parte de la tierra fértil pendiente abajo. ¿Cómo se llama ese proceso?', ['erosion', 'erosión', 'la erosión', 'la erosion'], 'Erosión.', 'aplicar'),
      ('Un productor siembra trigo una temporada y otra especie distinta en la siguiente, en el mismo campo. ¿Qué práctica usa?', ['rotacion de cultivos', 'rotación de cultivos', 'la rotación de cultivos', 'rotacion', 'rotación'], 'Rotación de cultivos.', 'aplicar'),
      ('En un campo hay tantas vacas que el pasto no llega a recuperarse y el suelo queda pelado. ¿Cómo se llama esa causa de degradación?', ['sobrepastoreo', 'el sobrepastoreo'], 'Sobrepastoreo.', 'analizar'),
      ('Lucas piensa que arar y dejar la tierra desnuda la protege del viento. ¿Qué necesita el suelo para protegerse? Respondé con una palabra.', ['cobertura', 'vegetacion', 'vegetación', 'cubierta', 'plantas'], 'Cobertura vegetal.', 'error')],
'2': [('Una fábrica descarga en un arroyo un líquido de desecho que sale de sus máquinas. ¿Cómo se llama ese líquido?', ['efluente', 'un efluente', 'el efluente'], 'Efluente.', 'aplicar'),
      ('Un basural de una sola cuadra afecta a las familias que viven alrededor. ¿Es un problema local, regional o global?', ['local', 'es local'], 'Local.', 'aplicar'),
      ('La lluvia atraviesa un basural y lleva sustancias hasta el agua que está bajo la tierra. ¿Cómo se llama esa agua?', ['napa', 'la napa', 'napas', 'agua subterránea', 'agua subterranea'], 'Napa.', 'analizar'),
      ('Sol afirma que el humo de las fábricas solo ensucia el aire que está justo encima. ¿Es verdadero o falso lo que afirma?', ['falso', 'es falso'], 'Falso: puede viajar y depositarse lejos.', 'error')],
'3': [('Una ciudad construye defensas porque las inundaciones son cada vez más fuertes. ¿Es una medida de mitigación o de adaptación?', ['adaptacion', 'adaptación', 'de adaptación', 'de adaptacion'], 'Adaptación.', 'aplicar'),
      ('Un país reemplaza centrales de carbón por parques eólicos para emitir menos gases. ¿Es una medida de mitigación o de adaptación?', ['mitigacion', 'mitigación', 'de mitigación', 'de mitigacion'], 'Mitigación.', 'aplicar'),
      ('La temperatura media estaba 0,2 grados sobre la referencia y llegó a 1,2 grados sobre ella. ¿Cuántos grados aumentó?', ['1', 'un', 'uno'], '1 grado.', 'analizar'),
      ('Pedro explica que el efecto invernadero apareció recién con las fábricas. ¿Cómo es el efecto que existía antes de ellas?', ['natural', 'es natural', 'efecto natural'], 'Natural.', 'error')],
'4': [('Antes de aprobar una gran obra, se convoca una reunión abierta para que la población opine. ¿Cómo se llama esa reunión?', ['audiencia publica', 'audiencia pública', 'una audiencia pública', 'audiencia'], 'Audiencia pública.', 'aplicar'),
      ('En 2015 muchos países se comprometieron en una ciudad europea a limitar el calentamiento del planeta. ¿En qué ciudad fue?', ['paris', 'parís', 'en parís', 'en paris'], 'En París.', 'aplicar'),
      ('La Cumbre de la Tierra se hizo en 1992 y el Acuerdo de París se firmó en 2015. ¿Cuántos años pasaron entre ambos?', ['23'], '23 años.', 'analizar'),
      ('Una vecina dice que, como hay una ley, ya no hace falta que nadie controle. ¿Qué falta para que la ley tenga efecto?', ['control', 'controlar', 'que se controle', 'que se cumpla'], 'Control.', 'error')],
}

def aplicar(L, A, E, C, neu):
    def f(M):
        from sociales1_comun import mezclar_pregunta
        for q in [q for v in A.values() for q in v] + [q for _, q in E]: mezclar_pregunta(q)
        M['act'] = A; M['examen'] = E; M['variante'] = True; M['actualizar_preguntas'] = True
        for k in L: M['niveles'][k]['leccion'] = L[k]
        for k, v in C.items():
            N = M['niveles'][k]
            if N.get('leccion_carpeta_vieja'):  # 29/11/2026: la carpeta vigente es la del JSON (editada por Gabriel); no se pisa
                N['carpeta'] = [x[0] for x in v]; N['respuestas_carpeta'] = [x[1] for x in v]
                N['soluciones']['carpeta'] = [x[2] for x in v]; N['carpeta_nivel'] = [x[3] for x in v]
                N.pop('carpeta_neutro', None)
    return f

TOD = {5: (L5, A5, E5, CARP5, None), 6: (L6, A6, E6, CARP6, None)}
for n in ([int(x) for x in sys.argv[1:]] or [5, 6]):
    print('=== MISIÓN', n)
    guardar(os.path.join(RAIZ, f'contenido/sociales-1/mision-{n}/mision-{n}.json'), ajustes=aplicar(*TOD[n]))
