# Ciencias Sociales I · Misión 3 (variante): lección interactiva, actividades, generales, examen y versión para otros países.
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
def LH(items): return m('linea_historica', items=[{'t': t, 'a': a, 'e': e} for t, a, e in items])
ESTADO = {'Atlántico': 'en el Atlántico', 'Índico': 'en el Índico', 'Pacífico': 'en el Pacífico', 'Glacial Ártico': 'en el Ártico', 'Ciudad de salida': 'en la ciudad de salida', 'Control de salida': 'en el primer control', 'El límite': 'sobre la línea del límite', 'Control de ingreso': 'en el segundo control', 'Ciudad de llegada': 'en la ciudad de llegada', 'Negociación': 'texto en discusión', 'Firma': 'texto firmado', 'Aprobación interna': 'texto aprobado en el país', 'Ratificación': 'acuerdo ratificado', 'Aplicación': 'acuerdo en vigencia', 'Río original': 'río libre', 'Obra': 'río en obra', 'Embalse': 'agua embalsada', 'Nuevos usos': 'ambiente transformado', 'Base: 24 grados': '24 grados', '1000 m más: 18 grados': '18 grados', '2000 m más: 12 grados': '12 grados', '3000 m más: 6 grados': '6 grados', '4000 m más: 0 grados': '0 grados', 'Pastizal': 'pastizal natural', 'Ganadería': 'campo ganadero', 'Agricultura': 'campo sembrado', 'Ciudades y puertos': 'región transformada'}
def REC(nombre, ficha, est): return m('recorrido', items=[{'nombre': nombre, 'ficha': ficha, 'est': [list(x) + [ESTADO[x[0]]] for x in est]}])

L = {
'1': {'temas': [
 T('Ubicar los continentes', m('coordenadas'),
   X('clasificar_x', '¿El continente tiene la mayor parte al norte o al sur del Ecuador?', [['Europa', 0], ['América del Norte', 0], ['Asia', 0], ['Oceanía', 1], ['Antártida', 1], ['América del Sur', 1]], cajas=['Norte', 'Sur'], cuantos=6),
   ('Continente', 'Es una gran extensión de tierra emergida que se distingue de otras por su ubicación, sus límites naturales y su historia.'),
   'En un planisferio los continentes se ubican usando referencias como el Ecuador y el meridiano de Greenwich. Con esas dos líneas podemos decir si un lugar está al norte o al sur, y al este o al oeste, aunque nunca hayamos estado allí.',
   ['Ecuador: norte y sur.', 'Greenwich: este y oeste.']),
 T('Los océanos conectan', REC('Una vuelta por los océanos', '⛵', [['Atlántico', '🌊', 'separa América de Europa y África'], ['Índico', '🐠', 'baña África, Asia y Oceanía'], ['Pacífico', '🐋', 'es el más extenso y llega hasta América'], ['Glacial Ártico', '🧊', 'rodea la zona del polo norte']]),
   X('unir_x', 'Uní cada océano con una pista.', [{'pares': [['Pacífico', 'El de mayor superficie'], ['Atlántico', 'Entre América y África'], ['Índico', 'Al sur de Asia'], ['Glacial Ártico', 'Alrededor del polo norte']]}]),
   ('Océano', 'Es una enorme masa de agua salada que separa continentes y que se comunica con las demás masas oceánicas.'),
   'Aunque tengan nombres distintos, las aguas oceánicas están conectadas entre sí. Por eso los barcos pueden unir puertos muy lejanos, y gran parte de las mercaderías que se intercambian entre países viaja por mar durante varias semanas.',
   ['Aguas conectadas.', 'Rutas para el comercio.']),
 T('Estados en el mapa', m('grafico', items=[{'nombre': 'Miembros de las Naciones Unidas', 'x': 'años desde 1900', 'y': 'Estados miembros', 'series': [{'n': 'miembros', 'pts': [[45, 51], [55, 76], [65, 117], [75, 144], [92, 179], [111, 193]]}], 'marcas': [], 'cierre': 'El 45 es 1945 y el 111 es 2011: la organización pasó de 51 a 193 miembros.'}]),
   X('elegir_x', 'Elegí la respuesta correcta.', [{'cons': 'Un territorio tiene población, pero depende del gobierno de otro país. ¿Es un Estado soberano?', 'ops': ['No, porque le falta decidir por sí mismo', 'Sí, porque vive gente', 'Sí, porque aparece en un mapa'], 'ayuda': 'Pensá en quién decide.'}, {'cons': '¿Qué muestra principalmente un mapa político?', 'ops': ['Estados, límites y capitales', 'La altura de las montañas', 'Los tipos de suelo'], 'ayuda': 'Son divisiones hechas por las sociedades.'}]),
   ('Estado', 'Es una organización política que tiene un territorio, una población, un gobierno propio y capacidad para decidir sin depender de otro.'),
   'No es lo mismo Estado que gobierno: las autoridades cambian cada cierto tiempo, mientras que el Estado permanece. La cantidad de miembros de las Naciones Unidas creció mucho porque numerosos territorios dejaron de ser colonias y se independizaron.',
   ['El gobierno cambia.', 'El Estado permanece.'])],
 'recuerda': [
   R('Planisferio', 'Es un mapa que representa toda la superficie de la Tierra sobre una hoja plana.', 'un mapamundi del aula'),
   R('Capital', 'Es la ciudad donde tienen su sede las principales autoridades de un Estado.', 'Lima, en Perú'),
   R('Colonia', 'Es un territorio que está gobernado por otro Estado y no decide por sí mismo.', 'India antes de 1947'),
   R('Mapa político', 'Es el que muestra las divisiones entre Estados, sus nombres y sus ciudades principales.', 'países de África coloreados')]},
'2': {'temas': [
 T('El mapa cambia', LH([('Se crean las Naciones Unidas', 1945, '🕊️'), ('India se independiza', 1947, '🇮🇳'), ('Alemania se reunifica', 1990, '🧱'), ('Se disuelve la Unión Soviética', 1991, '🗺️'), ('Nace Sudán del Sur', 2011, '🆕')]),
   X('ordenar_x', 'Ordená estos cambios del mapa, del más antiguo al más reciente.', [{'lista': ['Independencia de Ghana (1957)', 'Reunificación de Yemen (1990)', 'Independencia de Timor Oriental (2002)', 'Montenegro se separa de Serbia (2006)']}]),
   ('Cambio político', 'Es una transformación en los Estados, sus gobiernos o sus límites que modifica la forma en que se dibuja el mapa.'),
   'Durante el siglo veinte y lo que va del actual hubo muchas transformaciones: algunos Estados se dividieron, otros se unieron y numerosas colonias alcanzaron la independencia. Por eso conviene mirar siempre de qué año es el mapa que usamos.',
   ['Mirá la fecha del mapa.', 'Los límites pueden cambiar.']),
 T('Por qué cambia', m('esquema', items=[{'nombre': 'Cuatro caminos de cambio', 'cols': ['Causa', 'Qué ocurre', 'Caso'], 'filas': [['Independencia', 'un pueblo deja de depender de otro', 'Ghana'], ['Unión', 'dos Estados forman uno', 'Alemania'], ['División', 'un Estado se separa en varios', 'Checoslovaquia'], ['Votación', 'la población decide', 'Sudán del Sur']], 'cierre': 'Un mismo cambio puede combinar varias causas.'}]),
   X('clasificar_x', '¿El caso es una unión o una división de Estados?', [['Alemania en 1990', 0], ['Yemen en 1990', 0], ['Tanzania, formada en 1964', 0], ['Checoslovaquia en 1993', 1], ['Sudán en 2011', 1], ['La Unión Soviética en 1991', 1]], cajas=['Unión', 'División'], cuantos=6),
   ('Independencia', 'Es el proceso por el cual un territorio deja de depender de otro Estado y empieza a gobernarse por sí mismo.'),
   'Las fronteras también pueden cambiar después de una guerra o de un acuerdo negociado entre gobiernos. En cada caso conviene preguntar quiénes participaron, qué buscaban y cómo afectó la decisión a las personas que vivían en ese lugar.',
   ['Hay varias causas.', 'Afecta a personas concretas.']),
 T('Límite y frontera', REC('Cruzar de un país a otro', '🚌', [['Ciudad de salida', '🏘️', 'la gente vive cerca del paso y cruza seguido'], ['Control de salida', '🛂', 'las autoridades revisan los documentos'], ['El límite', '📍', 'es la línea que separa los dos Estados, por ejemplo en un río'], ['Control de ingreso', '🛃', 'el otro Estado aplica sus propias reglas'], ['Ciudad de llegada', '🏙️', 'toda la zona comparte vínculos: es la frontera']]),
   X('ordenar_x', 'Ordená lo que pasa al cruzar de un país a otro.', [{'lista': ['Salida desde la ciudad', 'Control del país que se deja', 'Cruce de la línea del límite', 'Control del país al que se entra', 'Llegada a la otra ciudad']}]),
   ('Límite', 'Es la línea establecida por acuerdos o decisiones que indica hasta dónde llega el territorio de cada Estado.'),
   'La frontera, en cambio, es una zona ancha ubicada a los dos lados de esa línea. Allí las personas suelen compartir trabajos, comercios, idiomas y costumbres, y por eso la vida cotidiana muestra relaciones que el trazo del mapa no alcanza a contar.',
   ['Límite: una línea.', 'Frontera: una zona.'])],
 'recuerda': [
   R('Tratado', 'Es un acuerdo escrito entre Estados que establece compromisos que ambas partes deben respetar.', 'uno que fija un límite'),
   R('Frontera viva', 'Es una zona de contacto donde las poblaciones de ambos lados se relacionan todos los días.', 'dos ciudades unidas por puente'),
   R('Plebiscito', 'Es una votación en la que la población responde sobre una decisión muy importante.', 'Sudán del Sur en 2011'),
   R('Límite natural', 'Es el que sigue un elemento del relieve o un curso de agua.', 'un río entre dos países')]},
'3': {'temas': [
 T('Bloques regionales', m('esquema', items=[{'nombre': 'Cuatro bloques', 'raiz': 'Bloques regionales', 'ramas': [['Mercosur', ['América del Sur'], 'Facilita el <b>comercio</b> entre sus miembros.'], ['Unión Europea', ['Europa'], 'Muchos de sus miembros usan el <b>euro</b>.'], ['T-MEC', ['América del Norte'], 'Reúne a <b>tres países</b>.'], ['ASEAN', ['Sudeste de Asia'], 'Promueve la <b>cooperación regional</b>.']], 'cierre': 'Cada bloque tiene reglas y alcances propios.'}]),
   X('unir_x', 'Uní cada bloque con su región.', [{'pares': [['Mercosur', 'América del Sur'], ['Unión Europea', 'Europa'], ['T-MEC', 'América del Norte'], ['ASEAN', 'Sudeste asiático']]}]),
   ('Bloque regional', 'Es un grupo de países que acuerdan cooperar y reducir trabas, en especial para comerciar entre ellos.'),
   'Pertenecer a un bloque puede facilitar la venta de productos, los viajes o los estudios, pero también obliga a negociar decisiones con otros. Cada acuerdo es diferente, así que no todos llegan al mismo grado de integración ni comparten una moneda.',
   ['Acuerdos entre países.', 'No todos se integran igual.']),
 T('Organismos internacionales', LH([('ONU y UNESCO', 1945, '🕊️'), ('OMS y OEA', 1948, '🏥'), ('Tratado que crea el Mercosur', 1991, '🤝'), ('Tratado que crea la Unión Europea', 1992, '🇪🇺')]),
   X('elegir_x', '¿Qué organismo se ocupa especialmente de cada asunto?', [{'cons': 'Coordinar acciones ante una epidemia.', 'ops': ['OMS', 'UNESCO', 'Mercosur'], 'ayuda': 'Es el de la salud.'}, {'cons': 'Proteger el Patrimonio de la Humanidad.', 'ops': ['UNESCO', 'OMS', 'ASEAN'], 'ayuda': 'Trabaja en educación y cultura.'}, {'cons': 'Reunir a Estados de América para dialogar.', 'ops': ['OEA', 'Unión Europea', 'ASEAN'], 'ayuda': 'Su nombre menciona a los Estados americanos.'}]),
   ('Organismo internacional', 'Es una institución creada por varios Estados para tratar asuntos comunes mediante reglas y espacios de diálogo.'),
   'Estas instituciones no funcionan como un gobierno del mundo. Reúnen información, proponen recomendaciones y ayudan a coordinar respuestas, mientras que cada Estado conserva siempre sus propias autoridades y decide cómo participa según los compromisos que asumió.',
   ['Coordinan y recomiendan.', 'No gobiernan el mundo.']),
 T('Cómo se logra un acuerdo', REC('El camino de un acuerdo', '📄', [['Negociación', '🗣️', 'representantes de cada Estado discuten el texto'], ['Firma', '✍️', 'los gobiernos manifiestan que están de acuerdo con ese texto'], ['Aprobación interna', '🏛️', 'cada país lo trata según sus propias leyes'], ['Ratificación', '📜', 'el Estado confirma que se compromete'], ['Aplicación', '✅', 'entra en vigencia y se empieza a cumplir']]),
   X('ordenar_x', 'Ordená los pasos de un acuerdo.', [{'lista': ['Negociación del texto', 'Firma de los gobiernos', 'Aprobación en cada país', 'Ratificación', 'Aplicación']}]),
   ('Ratificación', 'Es el acto por el cual un Estado confirma de manera formal que acepta quedar obligado por un acuerdo.'),
   'Que un gobierno firme un texto no siempre alcanza para que sea obligatorio. Muchos países exigen que su poder legislativo lo apruebe antes, y recién cuando se completan los pasos previstos y entra en vigencia, los compromisos tienen que cumplirse.',
   ['Firmar es un paso.', 'Después se ratifica.'])],
 'recuerda': [
   R('Integración', 'Es el proceso por el cual varios países estrechan sus vínculos y coordinan decisiones.', 'reglas comunes de comercio'),
   R('Arancel', 'Es un impuesto que se cobra a un producto cuando ingresa desde otro país.', 'pagar al importar zapatillas'),
   R('Cooperación', 'Es el trabajo conjunto entre países para resolver un problema que les interesa.', 'compartir datos de salud'),
   R('Estado miembro', 'Es un país que forma parte de una organización y asume sus compromisos.', 'Chile en la ONU')]},
'4': {'temas': [
 T('Soberanía y territorio', m('capas', items=[{'nombre': 'Las partes de un territorio', 'texto': 'El territorio de un Estado incluye {{el suelo y lo que hay debajo|Terrestre|Es la parte <b>más visible</b> del territorio.}}, {{una franja de mar junto a la costa|Marítimo|Solo la tienen los Estados <b>con costa</b>.}} y {{el aire que está encima|Aéreo|Por eso los aviones necesitan <b>permiso</b>.}}.'}]),
   X('clasificar_x', '¿A qué parte del territorio corresponde?', [['Un yacimiento bajo el suelo', 0], ['Una montaña', 0], ['La ruta de un avión sobre una ciudad', 1], ['El espacio por donde vuela un dron', 1], ['Las aguas cercanas a la costa', 2], ['Una bahía junto al puerto', 2]], cajas=['Terrestre', 'Aéreo', 'Marítimo'], cuantos=6),
   ('Soberanía', 'Es el poder que tiene un Estado para tomar decisiones y hacer cumplir sus leyes dentro de su territorio.'),
   'Ese poder alcanza a la superficie, al subsuelo, a una parte del mar y al espacio aéreo. Aun así, los Estados firman tratados y aceptan reglas internacionales, de modo que ejercer la soberanía no significa actuar sin ningún compromiso con los demás.',
   ['Mar territorial: hasta 12 millas.', 'Recursos: hasta 200 millas.']),
 T('Territorios en disputa', LH([('El Reino Unido ocupa las islas Malvinas', 1833, '🏝️'), ('Se firma el Tratado Antártico', 1959, '🐧'), ('Se firma la convención sobre el derecho del mar', 1982, '🌊'), ('Nueva Constitución argentina', 1994, '📘')]),
   X('elegir_x', 'Elegí la respuesta correcta.', [{'cons': '¿Qué establece el Tratado Antártico sobre los reclamos de soberanía?', 'ops': ['Quedan en suspenso mientras rige', 'Se resolvieron todos', 'Se repartió el continente entre todos'], 'ayuda': 'No se resolvieron ni se anularon.'}, {'cons': 'Dos Estados reclaman el mismo territorio. ¿Cuál es un camino pacífico?', 'ops': ['Negociar por vía diplomática', 'Ocupar por la fuerza', 'Borrar el otro país del mapa'], 'ayuda': 'Pensá en el diálogo.'}]),
   ('Disputa territorial', 'Es un desacuerdo entre Estados sobre cuál de ellos tiene derecho a ejercer soberanía en un lugar determinado.'),
   'Las islas Malvinas están bajo ocupación británica desde mil ochocientos treinta y tres, y la Argentina reclama su soberanía por vía diplomática. En la Antártida siete países presentaron reclamos, pero el tratado dedica el continente a la paz y a la investigación científica.',
   ['Reclamo por vía diplomática.', 'Antártida: paz y ciencia.'])],
 'recuerda': [
   R('Zona económica exclusiva', 'Es la franja del mar, hasta 200 millas, donde un Estado aprovecha los recursos.', 'pesca a 150 millas'),
   R('Subsuelo', 'Es la parte del terreno que está debajo de la superficie y también integra el territorio.', 'una reserva de gas'),
   R('Mar territorial', 'Es la franja de hasta 12 millas marinas, de unos 1852 metros cada una, donde hay soberanía.', 'un barco a 5 millas'),
   R('Diplomacia', 'Es la forma en que los Estados se relacionan y negocian por medio de representantes.', 'una reunión de cancilleres'),
   R('Plataforma continental', 'Es la prolongación del continente por debajo del mar, con recursos en su suelo.', 'petróleo bajo el fondo marino')]},
}
# Versión para otros países: se cambia lo que habla desde la Argentina.
t = L['4']['temas'][1]
t['neutro'] = {'ejemplo': LH([('Se firma el Tratado Antártico', 1959, '🐧'), ('Se firma la convención sobre el derecho del mar', 1982, '🌊'), ('La Corte Internacional resuelve el caso de la península de Bakassi', 2002, '⚖️'), ('La Corte Internacional fija el límite marítimo entre Perú y Chile', 2014, '🗺️')])}
for b in t['explicacion']:
    if b['tipo'] == 'parrafo': b['neutro'] = {'texto': 'Algunos desacuerdos se resuelven en la Corte Internacional de Justicia, como el límite marítimo entre Perú y Chile, y otros siguen abiertos durante muchos años. En la Antártida varios países presentaron reclamos, pero el tratado dedica el continente a la paz y a la investigación científica.'}

# ---------- Actividades ----------
A = {
'1': [
 SH('[[coordenadas]] Tocá en la grilla la ciudad que está a unos 34° S y 18° E y escribí su nombre. Pista: está en el extremo sur de África.', ['ciudad del cabo'], 'Está al sur del Ecuador y al este de Greenwich.'),
 UNI('[[memorama]] Uní cada capital con su continente.', [('Nairobi', 'África'), ('Ottawa', 'América'), ('Hanói', 'Asia'), ('Viena', 'Europa')], 'Ubicá primero el país.'),
 CLA('Clasificá cada nombre.', ['Continente', 'Océano'], [('Oceanía', 'Continente'), ('Índico', 'Océano'), ('Antártida', 'Continente'), ('Pacífico', 'Océano')], 'Tierra emergida o agua.'),
 MC('Leo dice que cada vez que cambia el presidente nace un Estado nuevo. ¿Qué le conviene corregir?', ['Cambia solo el gobierno', 'Nada: está en lo cierto', 'Cambia todo el continente'], 'Cambia solo el gobierno', 'Gobierno y Estado no son lo mismo.', 'error')],
'2': [
 ORD('[[cronologia]] Ordená estos hechos desde el más antiguo.', ['India se independiza (1947)', 'Alemania se reunifica (1990)', 'Checoslovaquia se divide (1993)', 'Nace Sudán del Sur (2011)'], 'Mirá el año de cada uno.'),
 CLA('[[arbol:La independencia de muchos países africanos]] Clasificá cada idea.', ['Causa', 'Consecuencia'], [('Movimientos que reclamaban gobernarse', 'Causa'), ('Debilitamiento de las potencias europeas', 'Causa'), ('Aparición de nuevos Estados en el mapa', 'Consecuencia'), ('Más miembros en las Naciones Unidas', 'Consecuencia')], 'Qué lo provocó y qué trajo.', 'analizar'),
 TF('La frontera es una zona a los dos lados del límite, donde las personas pueden relacionarse a diario.', 'Verdadero', 'El límite es la línea; la frontera, la zona.', 'aplicar'),
 KW('Un mapa de 1980 y uno actual muestran países distintos en Europa. Explicá por qué puede pasar.', 'Pensá qué les ocurre a los Estados con el tiempo.', [['cambi', 'transform', 'modific'], ['dividi', 'separ', 'unier', 'uni', 'independ', 'disol']], 2, 'Los Estados cambian: se dividen, se unen o se independizan.', 'analizar')],
'3': [
 CLA('[[esquema]] Completá el esquema: ¿es un bloque regional o un organismo especializado?', ['Bloque regional', 'Organismo especializado'], [('Mercosur', 'Bloque regional'), ('OMS', 'Organismo especializado'), ('ASEAN', 'Bloque regional'), ('UNESCO', 'Organismo especializado')], 'Mirá para qué se creó.'),
 CLA('[[balanza]] Un país evalúa sumarse a un bloque. Pesá los argumentos.', ['A favor', 'En contra'], [('Podría vender con menos aranceles', 'A favor'), ('Tendría un espacio para coordinar con vecinos', 'A favor'), ('Algunas industrias recibirían más competencia', 'En contra'), ('Debería negociar decisiones que antes tomaba solo', 'En contra')], 'Cada argumento va de un lado.', 'analizar'),
 MC('Un gobierno firmó un acuerdo que todavía debe tratar su Congreso. ¿Qué paso falta?', ['La aprobación y la ratificación', 'Ninguno: ya se aplica', 'Volver a dibujar el mapa'], 'La aprobación y la ratificación', 'Firmar no siempre alcanza.'),
 MS('Elegí las DOS acciones propias de un organismo internacional.', ['Recomendar medidas de salud', 'Reunir datos de muchos países', 'Nombrar al intendente de una ciudad', 'Cobrar los impuestos de un barrio'], ['Recomendar medidas de salud', 'Reunir datos de muchos países'], 'Coordinan, no gobiernan.')],
'4': [
 CLA('[[esquema]] Completá el esquema: ¿qué parte del territorio es?', ['Terrestre', 'Marítimo', 'Aéreo'], [('Minerales del subsuelo', 'Terrestre'), ('Aguas junto a la costa', 'Marítimo'), ('Cielo sobre una provincia', 'Aéreo'), ('Un valle de montaña', 'Terrestre')], 'Suelo, agua o aire.'),
 NUM('El mar territorial llega a 12 millas y la zona económica exclusiva a 200, contadas desde la costa. ¿Cuántas millas hay entre un borde y el otro?', 188, '200 menos 12.'),
 FB('El poder de un Estado para decidir y aplicar sus leyes en su territorio es la ___.', [['soberanía', 'soberania']], 'Define quién decide.'),
 ORD('[[cronologia]] Ordená estos hechos sobre territorios y mares.', ['Firma del Tratado Antártico (1959)', 'Convención sobre el derecho del mar (1982)', 'Fallo sobre la península de Bakassi (2002)', 'Fallo sobre el límite entre Perú y Chile (2014)'], 'Mirá los años.')],
'5': [
 CLA('[[balanza]] ¿Conviene usar un mapa viejo para estudiar los países de hoy? Pesá cada argumento.', ['A favor', 'En contra'], [('Sirve para comparar cómo eran antes', 'A favor'), ('Muestra continentes que siguen en su lugar', 'A favor'), ('Puede mostrar Estados que ya no existen', 'En contra'), ('Le faltan países creados después', 'En contra')], 'Pensá para qué lo vas a usar.', 'analizar'),
 SH('[[coordenadas]] Repaso: tocá la ciudad que está a unos 1° S y 37° E y escribí su nombre. Pista: es la capital de un país del este de África.', ['nairobi'], 'Está casi sobre el Ecuador.'),
 ODD('Tres son organismos o bloques y uno no. ¿Cuál es el intruso?', ['Océano Índico', 'OMS', 'Mercosur', 'OEA'], 'Océano Índico', 'Es una masa de agua.'),
 UNI('Uní cada pista con su concepto.', [('Línea entre dos Estados', 'límite'), ('Zona de contacto', 'frontera'), ('Poder de decidir en el territorio', 'soberanía'), ('Grupo de países que coopera', 'bloque regional')], 'Son temas de toda la misión.')],
}

E = [
 [1, MC('¿Cuál es el océano de mayor superficie?', ['Pacífico', 'Atlántico', 'Índico'], 'Pacífico', 'Es el más extenso.', 'recordar')],
 [1, MS('Elegí los DOS elementos que necesita un Estado.', ['Territorio', 'Gobierno propio', 'Salida al mar', 'Moneda compartida'], ['Territorio', 'Gobierno propio'], 'También necesita población y soberanía.')],
 [1, TF('Un mapa político representa principalmente la altura del relieve.', 'Falso', 'Muestra Estados, límites y capitales.')],
 [2, FB('La línea que separa el territorio de dos Estados se llama ___.', [['límite', 'limite']], 'La frontera es la zona.')],
 [2, ORD('Ordená desde el hecho más antiguo.', ['Creación de la ONU (1945)', 'Independencia de Ghana (1957)', 'Reunificación alemana (1990)', 'Creación de Sudán del Sur (2011)'], 'Compará los años.')],
 [2, MC('Dos Estados que eran separados pasan a formar uno solo. ¿Qué cambio es?', ['Una unión', 'Una división', 'Una frontera'], 'Una unión', 'Dos pasan a ser uno.')],
 [3, UNI('Uní cada sigla o bloque con su tema o región.', [('OMS', 'salud'), ('UNESCO', 'educación y cultura'), ('ASEAN', 'sudeste de Asia'), ('T-MEC', 'América del Norte')], 'Mirá para qué existe cada uno.')],
 [3, MC('¿Qué hace un Estado cuando ratifica un tratado?', ['Confirma que se compromete a cumplirlo', 'Abandona el acuerdo', 'Cambia su capital'], 'Confirma que se compromete a cumplirlo', 'Es la aceptación formal.')],
 [3, KW('Un bloque baja los aranceles entre sus miembros. Nombrá un beneficio y una dificultad posible.', 'Pensá en quien vende y en quien compite.', [['vend', 'exporta', 'barat', 'comerci', 'precio', 'mercado'], ['compet', 'industria', 'fabric', 'product', 'trabaj', 'negoci']], 2, 'Se vende más fácil, pero hay más competencia.', 'analizar')],
 [4, NUM('¿Hasta cuántas millas desde la costa llega la zona económica exclusiva?', 200, 'Son 200 millas.', 'recordar')],
 [4, CLA('Clasificá cada elemento.', ['Terrestre', 'Aéreo'], [('El subsuelo', 'Terrestre'), ('Una llanura', 'Terrestre'), ('El cielo de una ciudad', 'Aéreo'), ('El corredor que usan los aviones', 'Aéreo')], 'Suelo o aire.')],
 [4, MC('¿Qué dispone el Tratado Antártico sobre el uso del continente?', ['Fines pacíficos y científicos', 'Bases militares para cada país', 'La venta de sus tierras'], 'Fines pacíficos y científicos', 'Se dedica a la paz y la ciencia.')],
 [4, TF('Ejercer soberanía impide a un Estado firmar tratados con otros.', 'Falso', 'Firmarlos también es una decisión soberana.', 'analizar')],
]

CARP = {
'1': [('Un barco sale de Brasil y navega hacia el este hasta llegar a la costa de África. ¿Qué océano cruza?', ['atlantico', 'atlántico', 'el atlantico', 'el atlántico'], 'El océano Atlántico.', 'aplicar'),
      ('Un territorio tiene habitantes y límites, pero otro país decide sus leyes. ¿Le falta soberanía o población?', ['soberania', 'soberanía', 'la soberania', 'la soberanía'], 'Le falta soberanía.', 'analizar'),
      ('Ana escribió que cuando asume un nuevo presidente aparece un nuevo Estado. ¿Qué es lo que en realidad cambia?', ['el gobierno', 'gobierno'], 'Cambia el gobierno.', 'error'),
      ('Un mapa del aula pinta cada país de un color y marca las capitales. ¿Es un mapa político o físico?', ['politico', 'político', 'mapa politico', 'mapa político'], 'Es un mapa político.', 'aplicar')],
'2': [('Un atlas muestra la Unión Soviética como un solo país. ¿El atlas es anterior o posterior a 1991?', ['anterior', 'es anterior', 'antes'], 'Es anterior a 1991.', 'aplicar'),
      ('En 1990 dos Estados alemanes pasaron a formar uno solo. ¿Fue una unión o una división?', ['union', 'unión', 'una union', 'una unión'], 'Fue una unión.', 'aplicar'),
      ('Dos ciudades separadas por un río comparten trabajos y compras todos los días. ¿Esa zona es límite o frontera?', ['frontera', 'la frontera', 'una frontera'], 'Es una frontera.', 'analizar'),
      ('Leo dijo que los límites entre países nunca cambian. ¿Es verdadero o falso lo que dijo?', ['falso', 'es falso'], 'Es falso: pueden cambiar.', 'error')],
'3': [('Una empresa vende a un país de su mismo bloque y paga menos impuesto de ingreso. ¿Cómo se llama ese impuesto?', ['arancel', 'el arancel'], 'Se llama arancel.', 'aplicar'),
      ('Hay que coordinar entre muchos países la respuesta ante una epidemia. ¿Qué organismo se ocupa especialmente? Escribí la sigla.', ['oms', 'la oms'], 'La OMS.', 'aplicar'),
      ('Un gobierno firmó un tratado, pero su Congreso todavía no lo aprobó. ¿Qué acto final lo confirma como obligatorio para el Estado?', ['ratificacion', 'ratificación', 'la ratificacion', 'la ratificación'], 'La ratificación.', 'analizar'),
      ('Mía escribió que las Naciones Unidas son el gobierno que manda sobre todos los países. ¿Es verdadero o falso?', ['falso', 'es falso'], 'Es falso: coordinan, no gobiernan.', 'error')],
'4': [('Un avión extranjero quiere pasar por encima de un país y pide permiso. ¿Qué parte del territorio va a usar?', ['aereo', 'aéreo', 'el aereo', 'el aéreo', 'espacio aereo', 'espacio aéreo'], 'El espacio aéreo.', 'aplicar'),
      ('Un barco pesquero extranjero trabaja a 100 millas de la costa. ¿En qué zona del mar está trabajando ese barco?', ['zona economica exclusiva', 'zona económica exclusiva', 'la zona económica exclusiva', 'la zona economica exclusiva'], 'En la zona económica exclusiva.', 'aplicar'),
      ('El mar territorial mide 12 millas y un barco está a 30 millas de la costa. ¿Cuántas millas le faltan recorrer hacia la costa para entrar en ese mar?', ['18'], 'Le faltan 18 millas.', 'analizar'),
      ('Tomás dijo que el Tratado Antártico repartió el continente entre los países. ¿Es verdadero o falso lo que dijo?', ['falso', 'es falso'], 'Es falso: dejó en suspenso los reclamos.', 'error')],
}

def f(M):
    from sociales1_comun import mezclar_pregunta
    for q in [q for v in A.values() for q in v] + [q for _, q in E]: mezclar_pregunta(q)
    M['act'] = A; M['examen'] = E; M['variante'] = True; M['actualizar_preguntas'] = True
    for k in L: M['niveles'][k]['leccion'] = L[k]
    for k, v in CARP.items():
        N = M['niveles'][k]
        N['carpeta'] = [x[0] for x in v]; N['respuestas_carpeta'] = [x[1] for x in v]
        N['soluciones']['carpeta'] = [x[2] for x in v]; N['carpeta_nivel'] = [x[3] for x in v]

guardar(os.path.join(RAIZ, 'contenido/sociales-1/mision-3/mision-3.json'), ajustes=f)
