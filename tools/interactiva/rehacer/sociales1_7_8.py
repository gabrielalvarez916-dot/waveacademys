# Ciencias Sociales I · Misiones 7 y 8 (COMUNES): lección interactiva, actividades, generales, examen y carpeta.
# Las clases animadas NO se tocan.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.dirname(__file__))
from armar import *
from lengua1_1_2 import MC, TF, ORD, UNI, CLA, MS, KW, FB, ODD
RAIZ = os.path.join(os.path.dirname(__file__), '..', '..', '..')
def NUM(p, v, e, n='aplicar'): return {"t": "numeric", "p": p, "o": {}, "r": {"acepta": [v]}, "e": e, "n": n}
def ERR(p, seg, i, e): return {"t": "tap_text", "p": '[[error]] ' + p, "o": {"segmentos": seg, "modo": "lineas"}, "r": {"tocar": [i]}, "e": e, "n": 'error'}
def TABLA(p, cols, filas, celdas, e, n='aplicar'): return {"t": "table_fill", "p": '[[comparativa]] ' + p, "o": {"columnas": cols, "filas": filas}, "r": {"celdas": celdas}, "e": e, "n": n}
def X(motor, consigna, items, **k): return m(motor, consigna=consigna, items=items, **k)
def O(cons, lista): return X('ordenar_x', cons, [{'lista': lista}])
def U(cons, pares): return X('unir_x', cons, [{'pares': pares}])
def EL(items): return X('elegir_x', 'Elegí la respuesta correcta.', [{'cons': c, 'ops': o, 'ayuda': a} for c, o, a in items])
def CL(cons, cajas, items): return X('clasificar_x', cons, items, cajas=cajas, cuantos=6)
def GR(nombre, x, y, series, cierre): return {'nombre': nombre, 'x': x, 'y': y, 'series': [{'n': n, 'pts': p} for n, p in series], 'marcas': [], 'cierre': cierre}
def ESQ(nombre, cols, filas, cierre): return m('esquema', items=[{'nombre': nombre, 'cols': cols, 'filas': filas, 'cierre': cierre}])
def REC(nombre, ficha, est): return m('recorrido', items=[{'nombre': nombre, 'ficha': ficha, 'est': est}])

MIGR = [['Del campo a la ciudad', 'Zona rural', 'Ciudad grande', [['Poco trabajo en el campo', 'exp'], ['Faltan escuelas y hospitales cerca', 'exp'], ['Más empleos en industria y servicios', 'atr'], ['Más oportunidades de estudio', 'atr']]],
        ['Salir de un país en guerra', 'País en guerra', 'País en paz', [['Guerra y violencia', 'exp'], ['Persecución por las ideas', 'exp'], ['Seguridad y protección', 'atr'], ['Familiares que ya viven allí', 'atr']]],
        ['Irse después de una sequía', 'Región con sequía', 'Región con agua y trabajo', [['Cosechas perdidas por la sequía', 'exp'], ['Falta de agua', 'exp'], ['Agua potable disponible', 'atr'], ['Trabajo estable', 'atr']]]]

# ============ MISIÓN 7 · La población mundial ============
L7 = {
'1': {'temas': [
 T('Cuántos somos', m('grafico', items=[GR('Población del mundo', 'años desde 1900', 'miles de millones', [('personas', [[50, 2.5], [75, 4.1], [100, 6.1], [122, 8]])], 'El 50 es 1950 y el 122 es 2022: pasamos de unos 2.500 millones a unos 8.000 millones.')]),
   m('grafico_x', items=[GR('Ejemplo: habitantes de una ciudad inventada', 'años desde 2000', 'miles de habitantes', [('habitantes', [[0, 120], [5, 140], [10, 175], [15, 190], [20, 230]])], '')]),
   ('Población', 'Es el conjunto de personas que viven en un lugar determinado, como una ciudad, un país o el planeta.'),
   'La población del mundo superó los ocho mil millones en 2022. No está repartida en partes iguales: más de la mitad de las personas vive en Asia, donde están India y China, los dos países más poblados.',
   ['El total mundial creció mucho.', 'Asia reúne más de la mitad.']),
 T('La densidad de población', m('indicadores', modo='densidad'), m('indicadores_x', modo='densidad'),
   ('Densidad de población', 'Es la cantidad de habitantes que hay, en promedio, por cada kilómetro cuadrado de un territorio.'),
   'Para obtenerla, repartís el total de personas entre los kilómetros cuadrados del lugar. Sirve para comparar lugares de distinto tamaño: un país pequeño puede tener pocos habitantes en total y, sin embargo, estar mucho más densamente poblado que uno enorme con millones de personas.',
   ['Habitantes ÷ superficie.', 'Un total grande puede dar densidad baja.']),
 T('Zonas muy y poco pobladas', ESQ('Dónde vive la gente', ['Ambiente', '¿Cómo se puebla?', 'Por qué'], [['Llanuras fértiles', 'mucho', 'se puede producir alimento'], ['Costas y valles de ríos', 'mucho', 'hay agua y comunicación'], ['Desiertos', 'poco', 'falta agua'], ['Zonas polares', 'poco', 'hace muchísimo frío'], ['Altas montañas', 'poco', 'cuesta cultivar y llegar']], 'También pesan la historia y el trabajo disponible.'),
   CL('¿Esa zona suele estar muy poblada o poco poblada?', ['Muy poblada', 'Poco poblada'], [['Valle de un gran río', 0], ['Llanura fértil', 0], ['Costa con puertos', 0], ['Desierto', 1], ['Interior de la Antártida', 1], ['Cumbres de alta montaña', 1]]),
   ('Distribución de la población', 'Es la manera en que las personas se reparten sobre un territorio, con zonas llenas y otras casi vacías.'),
   'La gente tiende a instalarse donde hay agua, tierra para producir y posibilidades de trabajar y comunicarse. Los ambientes extremos dificultan la vida, aunque no la impiden: con tecnología y dinero también existen ciudades en medio de zonas muy secas.',
   ['Influye el ambiente.', 'También influyen la historia y el trabajo.'])],
 'recuerda': [
   R('Población mundial', 'Es la cantidad total de personas que viven en el planeta en un momento dado.', 'unos 8.000 millones en 2022'),
   R('Densidad', 'Es el promedio de habitantes por cada kilómetro cuadrado de un territorio.', '900 hab. en 30 km² son 30 por km²'),
   R('Superficie', 'Es el tamaño de un territorio y se suele medir en kilómetros cuadrados.', '10.000 km²'),
   R('Distribución', 'Es la forma en que las personas se reparten por los distintos lugares.', 'muchas en un valle, pocas en un desierto')]},
'2': {'temas': [
 T('Nacimientos y muertes', m('indicadores', modo='tasas'), m('indicadores_x', modo='tasas'),
   ('Crecimiento natural', 'Es la diferencia entre la tasa de natalidad y la tasa de mortalidad de una población.'),
   'La natalidad cuenta los nacimientos y la mortalidad las muertes, las dos por cada mil habitantes en un año. Usar la misma medida permite comparar una ciudad chica con un país enorme. Las migraciones no entran en esta cuenta.',
   ['Natalidad menos mortalidad.', 'Se mide por cada mil.']),
 T('Leer una pirámide', m('piramide_poblacion'), m('piramide_poblacion_x'),
   ('Pirámide de población', 'Es un gráfico que muestra cuántas personas hay en cada grupo de edad, separadas entre varones y mujeres.'),
   'La forma del gráfico cuenta una historia. Una base ancha señala que nacen muchos chicos; una base angosta con bastante gente en las edades altas indica pocos nacimientos y vidas largas. Por eso, de un vistazo, se pueden comparar poblaciones muy distintas.',
   ['Abajo, los más chicos.', 'La forma dice la estructura.']),
 T('Cómo cambia una población', m('grafico', items=[GR('Ejemplo: un país inventado', 'años desde el inicio', 'por mil habitantes', [('natalidad', [[0, 40], [20, 38], [40, 28], [60, 16], [80, 12]]), ('mortalidad', [[0, 36], [20, 20], [40, 12], [60, 9], [80, 10]])], 'Primero bajó la mortalidad y la distancia entre las líneas creció; después bajó la natalidad y se acercaron.')]),
   EL([('En un país bajó mucho la mortalidad y la natalidad sigue alta. ¿Qué pasa con su crecimiento natural?', ['Aumenta', 'Se vuelve cero', 'Se hace negativo'], 'Nacen muchos más de los que mueren.'), ('Después baja también la natalidad. ¿Qué le pasa al crecimiento natural?', ['Se achica', 'Se agranda', 'No puede cambiar'], 'Las dos tasas se acercan.'), ('¿Qué dos datos hay que mirar para saber el crecimiento natural?', ['Natalidad y mortalidad', 'Superficie y habitantes', 'Salud y escuelas'], 'Es una resta.')]),
   ('Cambio demográfico', 'Es la transformación en el tiempo de los nacimientos, las muertes y las edades de una población.'),
   'Cuando mejoran la higiene, la alimentación y la atención de la salud, suele morir menos gente. Si los nacimientos siguen altos, la población crece rápido. Si más adelante las familias tienen menos hijos, el crecimiento se frena y aumenta la proporción de personas mayores.',
   ['Las tasas cambian con el tiempo.', 'No todos los países van al mismo ritmo.'])],
 'recuerda': [
   R('Natalidad', 'Es la cantidad de nacimientos por cada mil habitantes durante un año.', '21 nacimientos cada 1.000 habitantes'),
   R('Mortalidad', 'Es la cantidad de muertes por cada mil habitantes durante un año.', '6 muertes cada 1.000 habitantes'),
   R('Crecimiento natural', 'Se obtiene al restar la mortalidad a la natalidad de una población.', '21 − 6 = 15 por mil'),
   R('Envejecimiento', 'Es el aumento de la proporción de personas mayores dentro de una población.', 'base angosta en la pirámide')]},
'3': {'temas': [
 T('Quién se mueve y cómo se lo nombra', m('tipos_migracion'), m('tipos_migracion_x'),
   ('Migración', 'Es el traslado de personas desde un lugar hacia otro para vivir allí por un tiempo largo o para siempre.'),
   'Irse de vacaciones no es migrar, porque se vuelve a casa enseguida. En cambio, mudarse para trabajar o estudiar durante años sí cambia el lugar de residencia. Ese traslado puede quedar dentro de las fronteras de un país o cruzarlas.',
   ['Interna: dentro del país.', 'Externa: de un país a otro.']),
 T('Por qué se migra', m('migraciones', items=MIGR), m('migraciones_x', items=MIGR),
   ('Causas de la migración', 'Son los motivos que empujan a dejar un lugar y los que atraen hacia otro para empezar a vivir allí.'),
   'Pueden ser económicas, como buscar trabajo; políticas, como escapar de una guerra; ambientales, como una sequía, o familiares. Es frecuente que en una misma decisión se combinen varios de estos motivos. Quien huye porque corre peligro en su país puede pedir protección como refugiado.',
   ['Expulsión: empuja a irse.', 'Atracción: invita a llegar.']),
 T('Qué cambia con las migraciones', ESQ('Efectos en los dos lugares', ['Lugar', 'Un efecto posible', 'Un desafío'], [['De salida', 'las familias reciben dinero de quien se fue', 'puede faltar gente joven'], ['De llegada', 'se suman trabajadores y costumbres', 'hacen falta viviendas y servicios']], 'Quienes llegan tienen los mismos derechos humanos.'),
   CL('¿El efecto se nota en el lugar de salida o en el de llegada?', ['Salida', 'Llegada'], [['Quedan menos jóvenes', 0], ['Familias reciben dinero de quien se fue', 0], ['Cierran aulas porque hay menos chicos', 0], ['Aumenta la demanda de viviendas', 1], ['Se suman nuevos trabajadores', 1], ['Aparecen comidas y fiestas traídas de afuera', 1]]),
   ('Integración', 'Es el proceso por el cual quienes llegan y quienes ya vivían allí logran convivir con los mismos derechos.'),
   'Una migración transforma los dos lugares. Puede aportar trabajo, conocimientos y diversidad cultural, y también exige planificar escuelas, viviendas y atención de la salud. La discriminación dificulta la convivencia y perjudica a las personas recién llegadas.',
   ['Cambian los dos lugares.', 'Convivir requiere respeto.'])],
 'recuerda': [
   R('Emigrante', 'Es la persona vista desde el lugar que deja para ir a vivir a otro.', 'sale de su país'),
   R('Inmigrante', 'Es la persona vista desde el lugar al que llega para vivir.', 'llega a un país nuevo'),
   R('Refugiado', 'Es quien sale de su país porque allí corre peligro y necesita protección.', 'huye de una guerra'),
   R('Éxodo rural', 'Es el traslado de muchas personas desde el campo hacia las ciudades.', 'jóvenes que van a la ciudad')]},
'4': {'temas': [
 T('Indicadores de condiciones de vida', ESQ('Dos países inventados', ['Indicador', 'País Alba', 'País Brisa'], [['Esperanza de vida', '81 años', '63 años'], ['Mortalidad infantil', '4 por mil', '40 por mil'], ['Personas con agua potable', '99 %', '70 %'], ['Adultos que leen y escriben', '98 %', '72 %']], 'En mortalidad infantil, un número más bajo es mejor.'),
   EL([('Un país tiene mortalidad infantil de 5 por mil y otro de 38 por mil. ¿En cuál es mejor ese indicador?', ['En el de 5 por mil', 'En el de 38 por mil', 'Son iguales'], 'Cuentan muertes de bebés.'), ('¿Qué indicador dice cuántos años se espera que viva una persona?', ['Esperanza de vida', 'Mortalidad infantil', 'Acceso al agua'], 'Habla de años de vida.'), ('¿Por qué conviene mirar varios indicadores juntos?', ['Cada uno muestra una parte distinta', 'Porque todos miden lo mismo', 'Para que el número sea más grande'], 'La vida tiene muchos aspectos.')]),
   ('Indicador', 'Es un dato que se puede medir y que ayuda a conocer un aspecto de la vida de una población.'),
   'La mortalidad infantil cuenta los bebés que mueren antes de cumplir un año por cada mil nacidos vivos. Junto con la esperanza de vida, el acceso al agua y la alfabetización, permite comparar lugares y detectar dónde hacen falta más escuelas, obras o atención médica.',
   ['Se miran varios juntos.', 'Algunos mejoran al bajar.']),
 T('El Índice de Desarrollo Humano', m('idh'),
   U('Uní cada parte del IDH con el dato que mira.', [['Salud', 'esperanza de vida'], ['Educación', 'años de estudio'], ['Ingreso', 'dinero por habitante'], ['Resultado', 'un número de 0 a 1']]),
   ('Índice de Desarrollo Humano', 'Es un número que combina salud, educación e ingreso para comparar el desarrollo de las personas entre países.'),
   'Lo publica el Programa de las Naciones Unidas para el Desarrollo. Sirve para mostrar que el desarrollo no depende solo del dinero: dos países con ingresos parecidos pueden obtener resultados distintos si en uno la gente vive más años o estudia más tiempo.',
   ['Reúne tres dimensiones.', 'Cerca de 1 es más alto.']),
 T('Desigualdades', m('desigualdad'), m('desigualdad_x'),
   ('Desigualdad', 'Es la diferencia en el acceso a ingresos, servicios u oportunidades entre personas, grupos o lugares distintos.'),
   'Existe entre países y también dentro de cada uno. Por eso un promedio nacional puede engañar: un país puede mostrar un ingreso medio aceptable mientras una parte de su población recibe muy poco. Mirar cómo se reparte permite descubrirlo.',
   ['Entre países y dentro de ellos.', 'El promedio puede ocultarla.'])],
 'recuerda': [
   R('Esperanza de vida', 'Es la cantidad de años que se espera que viva una persona al nacer.', '81 años'),
   R('Mortalidad infantil', 'Cuenta los bebés que mueren antes de cumplir un año por cada mil nacidos vivos.', '4 por mil'),
   R('IDH', 'Es un índice que combina salud, educación e ingreso en un número de 0 a 1.', 'un país con IDH de 0,80'),
   R('Brecha', 'Es la distancia que separa a dos grupos cuando se compara un mismo dato.', 'el más rico recibe 8 veces más')]},
}

A7 = {
'1': [
 NUM('[[problema]] Una isla tiene 4.800 habitantes y 120 km². ¿Cuál es su densidad en habitantes por km²?', 40, '4.800 ÷ 120 = 40.'),
 CLA('[[esquema]] Completá el esquema: ¿cómo suele poblarse cada ambiente?', ['Muy poblado', 'Poco poblado'], [('Delta con tierra fértil', 'Muy poblado'), ('Costa con puerto y trabajo', 'Muy poblado'), ('Desierto sin ríos', 'Poco poblado'), ('Meseta helada', 'Poco poblado')], 'Pensá en agua, alimento y clima.'),
 ERR('Sofi comparó dos lugares. Tocá el paso equivocado.', ['El lugar A tiene 1.000 habitantes y 10 km².', 'El lugar B tiene 5.000 habitantes y 500 km².', 'A tiene 100 hab. por km² y B tiene 10.', 'B es el más denso porque tiene más habitantes.'], 3, 'La densidad de A es mayor.'),
 UNI('[[memorama]] Uní cada concepto con su pista.', [('Población', 'personas de un lugar'), ('Densidad', 'habitantes por km²'), ('Superficie', 'tamaño del territorio'), ('Asia', 'más de la mitad del mundo')], 'Repasá la lección.')],
'2': [
 MC('[[piramide:2]] Mirá la pirámide. ¿Qué tipo de población muestra?', ['Envejecida', 'Joven', 'Sin adultos'], 'Envejecida', 'La base es angosta y hay muchos mayores.', 'analizar'),
 TABLA('Calculá el crecimiento natural de cada pueblo (por mil).', ['Dato', 'Pueblo Norte', 'Pueblo Sur'], [['Natalidad', '22', '10'], ['Mortalidad', '7', '12'], ['Crecimiento natural', '', '']], {'1|x': []}, 'Natalidad menos mortalidad.'),
 UNI('[[causas]] Uní cada cambio con lo que puede provocar.', [('Mejora la atención de la salud', 'muere menos gente'), ('Las familias tienen menos hijos', 'se angosta la base de la pirámide'), ('Hay muchos niños pequeños', 'hacen falta más escuelas'), ('Hay cada vez más personas mayores', 'hacen falta más cuidados para ancianos')], 'Seguí la consecuencia.'),
 TF('Si en un año hay más muertes que nacimientos, el crecimiento natural es negativo.', 'Verdadero', 'La resta da menor que cero.')],
'3': [
 CLA('[[balanza]] Una persona piensa en mudarse a una ciudad. Pesá lo que la anima y lo que la frena.', ['A favor', 'En contra'], [('Allí hay una universidad', 'A favor'), ('Le ofrecieron un empleo', 'A favor'), ('Los alquileres son muy caros', 'En contra'), ('Quedaría lejos de su familia', 'En contra')], 'Mirá qué la acerca y qué la aleja.'),
 CLA('[[arbol:Muchos jóvenes dejan un pueblo]] Clasificá cada idea.', ['Causa', 'Consecuencia'], [('Hay poco trabajo en el pueblo', 'Causa'), ('No hay dónde seguir estudiando', 'Causa'), ('El pueblo queda con más personas mayores', 'Consecuencia'), ('Cierran aulas por falta de alumnos', 'Consecuencia')], 'Qué lo provoca y qué produce.'),
 MC('Una familia se muda desde un pueblo a la capital del mismo país porque se secaron sus campos. ¿Cómo se describe?', ['Interna y por causa ambiental', 'Externa y por causa ambiental', 'Interna y por causa política'], 'Interna y por causa ambiental', 'No cruza fronteras y la empuja la sequía.', 'analizar'),
 KW('En tu escuela entra una compañera que llegó de otro país y le cuesta participar. ¿Qué harías y por qué?', 'Contá una acción y un motivo.', [['invit', 'ayud', 'acompañ', 'incluir', 'incluy', 'sum', 'habl', 'explic', 'escuch'], ['respeto', 'derecho', 'sola', 'sentir', 'sienta', 'integr', 'conviv', 'igual', 'bien', 'amig']], 2, 'Integrar es tarea de todos.')],
'4': [
 CLA('[[esquema]] ¿Qué dimensión del IDH muestra cada dato?', ['Salud', 'Educación', 'Ingreso'], [('Esperanza de vida de 78 años', 'Salud'), ('Doce años de estudio en promedio', 'Educación'), ('Dinero que corresponde por habitante', 'Ingreso'), ('Años que se espera que estudie un niño', 'Educación')], 'Salud, educación o ingreso.'),
 MS('[[chequeo]] «¡En ese país todos viven bien! Su ingreso promedio es alto. No hace falta mirar nada más». Marcá las DOS señales de alerta.', ['Usa un solo promedio para hablar de todos', 'Pide no mirar otros datos', 'Menciona un país', 'Habla del ingreso'], ['Usa un solo promedio para hablar de todos', 'Pide no mirar otros datos'], 'Un promedio no cuenta cómo se reparte.', 'analizar'),
 NUM('[[problema]] El quinto más pobre recibe el 6 % del ingreso y el más rico, el 48 %. ¿Cuántas veces más recibe el más rico?', 8, '48 ÷ 6 = 8.'),
 ODD('Tres datos sirven como indicadores de condiciones de vida y uno no. ¿Cuál es el intruso?', ['Color de la bandera', 'Esperanza de vida', 'Acceso al agua potable', 'Mortalidad infantil'], 'Color de la bandera', 'No dice cómo vive la gente.')],
'5': [
 ORD('[[etapas]] Ordená lo que pasa en este país inventado.', ['Nacen y mueren muchas personas', 'Mejora la salud y mueren menos', 'La población crece rápido', 'Las familias tienen menos hijos y el crecimiento se frena'], 'Seguí el gráfico de las dos tasas.'),
 UNI('[[memorama]] Uní cada palabra con su pista.', [('Emigrante', 'se va'), ('Inmigrante', 'llega'), ('Refugiado', 'busca protección'), ('Éxodo rural', 'del campo a la ciudad')], 'Mirá desde dónde se lo nombra.'),
 MC('[[piramide:0]] ¿Qué necesidad será especialmente importante en una población con esta forma?', ['Escuelas y atención para la niñez', 'Menos escuelas', 'Solo hogares de ancianos'], 'Escuelas y atención para la niñez', 'La base ancha muestra muchos chicos.', 'analizar'),
 KW('Dos países tienen un ingreso promedio igual. Explicá por qué la vida de su gente puede ser muy distinta.', 'Pensá en el reparto y en otros indicadores.', [['repart', 'desigual', 'reparte', 'distribu', 'pocos', 'algunos'], ['salud', 'educ', 'agua', 'esperanza', 'escuela', 'mortalidad', 'indicador']], 2, 'Importa el reparto y también salud y educación.', 'analizar')],
}
A7['2'][1] = TABLA('Calculá el crecimiento natural de cada pueblo (por mil). El resultado puede ser negativo.', ['Dato', 'Pueblo Norte', 'Pueblo Sur'], [['Natalidad', '22', '10'], ['Mortalidad', '7', '12'], ['Crecimiento natural', '', '']], {'3|Pueblo Norte': ['15', '+15'], '3|Pueblo Sur': ['-2', '−2']}, 'Natalidad menos mortalidad.')

E7 = [
 [1, MC('Un informe dice que más de la mitad de las personas del planeta vive en un mismo continente. ¿En cuál?', ['Asia', 'África', 'Europa'], 'Asia', 'Allí están los dos países más poblados.', 'aplicar')],
 [1, NUM('Un territorio tiene 6.000 habitantes y 200 km². ¿Cuál es su densidad?', 30, '6.000 ÷ 200 = 30.')],
 [1, KW('Explicá por qué un desierto suele estar poco poblado.', 'Pensá en lo que la gente necesita.', [['agua', 'seco', 'lluvia', 'clima'], ['cultiv', 'aliment', 'vivir', 'producir', 'trabaj', 'difícil', 'dificil']], 2, 'Falta agua y es difícil producir.')],
 [2, FB('La natalidad menos la mortalidad se llama crecimiento ___.', [['natural']], 'No incluye migraciones.')],
 [2, MC('Al mirar el gráfico de un país, las barras de abajo son mucho más largas que las demás. ¿Qué indica?', ['Muchos niños', 'Muchas personas mayores', 'Que no nacen bebés'], 'Muchos niños', 'La base son las edades más chicas.')],
 [2, TF('Cuando baja la mortalidad y la natalidad sigue alta, la población tiende a crecer más rápido.', 'Verdadero', 'Aumenta la diferencia entre las tasas.')],
 [3, CLA('Clasificá cada factor.', ['Expulsión', 'Atracción'], [('Guerra en el lugar de origen', 'Expulsión'), ('Pérdida de las cosechas', 'Expulsión'), ('Oferta de empleo en el destino', 'Atracción'), ('Buenas escuelas en el destino', 'Atracción')], 'Empuja o invita.')],
 [3, MC('Para el país al que llega, ¿cómo se llama la persona que se muda desde otro?', ['Inmigrante', 'Emigrante', 'Turista'], 'Inmigrante', 'Se mira desde el lugar de llegada.')],
 [3, TF('Una persona que viaja una semana de vacaciones es una migrante.', 'Falso', 'No cambia el lugar donde vive.', 'error')],
 [4, MS('Un estudiante quiere explicar qué se combina para calcular el IDH de un país. Elegí las TRES dimensiones.', ['Salud', 'Educación', 'Ingreso', 'Superficie', 'Idioma'], ['Salud', 'Educación', 'Ingreso'], 'Son tres.')],
 [4, MC('¿Qué país muestra mejor el indicador de mortalidad infantil?', ['El que tiene 3 por mil', 'El que tiene 25 por mil', 'El que tiene 60 por mil'], 'El que tiene 3 por mil', 'Cuanto más bajo, mejor.')],
 [4, ODD('Tres frases muestran una desigualdad y una no. ¿Cuál es la intrusa?', ['Dos ciudades tienen el mismo nombre', 'Un barrio tiene agua y otro no', 'Pocos reciben gran parte del ingreso', 'En el campo cuesta más llegar a un hospital'], 'Dos ciudades tienen el mismo nombre', 'No hay diferencia de acceso.')],
]

CARP7 = {
'1': [('Un municipio tiene 2.400 habitantes y 80 km². ¿Cuál es su densidad? Respondé solo el número.', ['30'], '30.', 'aplicar'),
      ('Un país chico tiene 500 habitantes por km² y uno enorme tiene 20. ¿Cuál es más denso: el chico o el enorme?', ['el chico', 'chico', 'el país chico'], 'El chico.', 'analizar'),
      ('Una familia quiere cultivar y necesita agua todo el año. ¿Qué lugar suele reunir más población: un valle con río o un desierto?', ['valle', 'un valle', 'el valle', 'valle con rio', 'valle con río', 'un valle con río'], 'El valle con río.', 'aplicar'),
      ('Leo dice que un país con más habitantes siempre tiene mayor densidad. ¿Qué otro dato se olvidó?', ['superficie', 'la superficie', 'el tamaño', 'tamaño'], 'La superficie.', 'error')],
'2': [('En una localidad la natalidad es 19 por mil y la mortalidad 8 por mil. ¿Cuál es el crecimiento natural? Respondé solo el número.', ['11'], '11.', 'aplicar'),
      ('Una pirámide tiene base angosta y muchas personas mayores. ¿Es una población joven o envejecida?', ['envejecida', 'poblacion envejecida', 'población envejecida'], 'Envejecida.', 'aplicar'),
      ('La natalidad y la mortalidad son iguales, de 10 por mil. ¿Cuál es el crecimiento natural? Respondé solo el número.', ['0', 'cero'], '0.', 'analizar'),
      ('Mara sumó natalidad y mortalidad para hallar el crecimiento natural. ¿Qué operación debía hacer?', ['resta', 'una resta', 'restar'], 'Una resta.', 'error')],
'3': [('Un joven deja su país para vivir en otro. Visto desde el país que deja, ¿es emigrante o inmigrante?', ['emigrante', 'un emigrante'], 'Emigrante.', 'aplicar'),
      ('Una persona se muda de una provincia a otra del mismo país. ¿La migración es interna o externa?', ['interna', 'es interna'], 'Interna.', 'aplicar'),
      ('Una familia escapa porque corre peligro en su país y pide protección. ¿Cómo se la puede reconocer?', ['refugiada', 'refugiados', 'refugiado', 'como refugiada', 'como refugiados'], 'Como refugiada.', 'analizar'),
      ('Ana dice que una oferta de trabajo en el destino es un factor de expulsión. ¿Qué tipo de factor es?', ['atraccion', 'atracción', 'de atracción', 'de atraccion'], 'De atracción.', 'error')],
'4': [('Un informe dice cuántos años se espera que viva una persona al nacer. ¿Cómo se llama ese indicador?', ['esperanza de vida', 'la esperanza de vida'], 'Esperanza de vida.', 'aplicar'),
      ('El IDH de un país es 0,91 y el de otro 0,55. ¿Cuál es el número más alto? Respondé solo el número.', ['0,91', '0.91'], '0,91.', 'aplicar'),
      ('El quinto más pobre recibe el 5 % del ingreso y el más rico el 45 %. ¿Cuántas veces más recibe el más rico? Respondé solo el número.', ['9'], '9.', 'analizar'),
      ('Tomi dice que el IDH mide solamente dinero. Además del ingreso y la educación, ¿qué dimensión falta?', ['salud', 'la salud'], 'La salud.', 'error')],
}

# ============ MISIÓN 8 · Campo y ciudad en el mundo actual ============
L8 = {
'1': {'temas': [
 T('Los tres sectores', m('circuito_productivo', producto='remera'), m('circuito_productivo_x'),
   ('Sector económico', 'Es un grupo de actividades que cumplen una función parecida dentro de la economía de una sociedad.'),
   'El sector primario obtiene recursos de la naturaleza, el secundario los transforma en productos y el terciario ofrece servicios. Para ubicar una actividad conviene preguntarse qué se hace en ella, y no solo qué objeto se usa o dónde está.',
   ['Primario obtiene; secundario transforma.', 'Terciario brinda servicios.']),
 T('Dónde trabaja la gente', m('grafico', items=[GR('Ejemplo: empleo en un país inventado', 'años desde 1950', 'de cada 100 trabajadores', [('campo', [[0, 55], [20, 40], [40, 22], [60, 10]]), ('industria', [[0, 20], [20, 30], [40, 28], [60, 22]]), ('servicios', [[0, 25], [20, 30], [40, 50], [60, 68]])], 'El empleo en el campo bajó mucho y el de los servicios creció hasta ser el mayor.')]),
   EL([('Con máquinas, un campo produce lo mismo con menos personas. ¿Qué pasa con el empleo rural?', ['Tiende a disminuir', 'Se multiplica', 'Desaparece la producción'], 'La máquina hace tareas.'), ('Hoy, a nivel mundial, ¿qué sector reúne más empleos?', ['El de servicios', 'La minería', 'La pesca'], 'Comercio, salud, educación, transporte.'), ('¿Cuál de estos empleos es de servicios?', ['Enfermera de un hospital', 'Minero', 'Operaria de una hilandería'], 'No extrae ni fabrica.')]),
   ('Tercerización de la economía', 'Es el crecimiento del peso de los servicios en el empleo y en la producción de una sociedad.'),
   'En el conjunto del mundo, los servicios son hoy el sector que más trabajo ofrece, aunque la situación cambia mucho entre países y en varios la agricultura sigue ocupando a gran parte de la población. La mecanización es una de las razones del cambio.',
   ['Crecieron los servicios.', 'No es igual en todos los países.']),
 T('La cadena productiva', m('circuito_productivo', producto='pan'),
   O('Ordená el camino de una caja de jugo de fruta.', ['Se cosecha la fruta', 'Una fábrica prepara y envasa el jugo', 'Un camión lo lleva a los comercios', 'Un negocio lo vende']),
   ('Cadena productiva', 'Es la serie de etapas conectadas por las que pasa un producto desde la materia prima hasta quien lo consume.'),
   'En cada paso se hace un trabajo que cambia el producto o lo acerca a la gente, y eso suma valor. Por eso un mismo alimento reúne actividades de los tres sectores, y un problema en una etapa termina afectando a las que vienen después.',
   ['Las etapas dependen unas de otras.', 'Cada una agrega valor.'])],
 'recuerda': [
   R('Materia prima', 'Es un recurso que todavía no fue transformado y se usa para elaborar productos.', 'el algodón antes de hilarlo'),
   R('Industria', 'Es la actividad que transforma materias primas en productos mediante trabajo y máquinas.', 'una hilandería que fabrica hilo'),
   R('Servicio', 'Es una actividad que cubre una necesidad sin fabricar un objeto.', 'las clases de una escuela'),
   R('Valor agregado', 'Es el valor que se suma a un producto en cada etapa del trabajo.', 'del trigo al pan')]},
'2': {'temas': [
 T('Dos formas de producir en el campo', ESQ('Comparar dos tipos de agricultura', ['Criterio', 'De subsistencia', 'Comercial'], [['Para qué se produce', 'para el consumo de la familia', 'para vender'], ['Tamaño habitual', 'pequeño', 'mediano o grande'], ['Máquinas e insumos', 'pocos', 'muchos']], 'Entre los dos extremos hay muchas situaciones intermedias.'),
   CL('¿Describe una agricultura de subsistencia o comercial?', ['Subsistencia', 'Comercial'], [['La familia come casi todo lo que cosecha', 0], ['Trabaja con herramientas manuales en una parcela chica', 0], ['Siembra para alimentar a su hogar', 0], ['Vende la cosecha a otros países', 1], ['Usa grandes cosechadoras para vender granos', 1], ['Produce en gran cantidad para el mercado', 1]]),
   ('Espacio rural', 'Es el territorio fuera de las ciudades, donde suelen tener mucho peso las actividades agrarias y hay población más dispersa.'),
   'No todo el campo funciona igual. En algunas parcelas una familia produce principalmente para comer, a veces vendiendo lo que sobra. En otras explotaciones la meta es vender en grandes cantidades y se invierte en maquinaria, semillas e insumos.',
   ['Cambian el fin y la escala.', 'Hay casos intermedios.']),
 T('La agroindustria', REC('Del girasol al aceite', '🌻', [['Campo', '🌻', 'se cultiva y se cosecha el girasol', 'semillas de girasol'], ['Transporte', '🚚', 'las semillas viajan a la planta', 'semillas en viaje'], ['Planta aceitera', '🏭', 'se prensan las semillas y se filtra el aceite', 'aceite'], ['Envasado', '🍾', 'se llenan las botellas', 'aceite envasado'], ['Venta', '🏪', 'llega a los comercios', 'producto en venta']]),
   O('Ordená el camino de la leche hasta el yogur.', ['El tambo obtiene la leche', 'La leche viaja refrigerada', 'La planta elabora el yogur', 'El yogur se envasa', 'El comercio lo vende']),
   ('Agroindustria', 'Es la actividad industrial que transforma productos del campo en alimentos u otros bienes para vender.'),
   'Conecta la producción del campo con las fábricas. Muchas plantas se instalan cerca de donde se obtiene la materia prima, sobre todo cuando se arruina rápido. Así aparecen empleos industriales y de transporte también en zonas rurales o en pueblos cercanos.',
   ['Une campo e industria.', 'Transforma antes de vender.']),
 T('Tecnología en el campo', m('ciudad_inteligente', modo='campo', fijo=True),
   EL([('Un sensor indica que un sector del campo está seco y no se espera lluvia. ¿Qué haría un riego de precisión?', ['Regar ese sector', 'Regar el doble todo el campo', 'No usar ningún dato'], 'Actúa donde hace falta.'), ('El suelo está seco, pero en un rato va a llover. ¿Qué conviene?', ['Esperar antes de regar', 'Regar igual al máximo', 'Apagar los sensores para siempre'], 'También cuenta el pronóstico.'), ('¿Por qué la mecanización puede empujar a algunas personas hacia la ciudad?', ['Se necesitan menos trabajadores para ciertas tareas', 'Las máquinas eliminan los campos', 'Las ciudades quedan sin gente'], 'Cambia el trabajo disponible.')]),
   ('Agricultura de precisión', 'Es el uso de datos, sensores y posicionamiento satelital para dar a cada parte del campo lo que necesita.'),
   'Junto con las máquinas y las semillas mejoradas, permite producir más y aprovechar mejor algunos recursos. También tiene costos que no todos los productores pueden pagar, y hacen falta menos personas para ciertas tareas, lo que influye en la migración hacia las ciudades.',
   ['Decide con datos.', 'No está al alcance de todos.'])],
 'recuerda': [
   R('Subsistencia', 'Es la producción destinada principalmente al consumo de quienes la realizan.', 'una huerta familiar para comer'),
   R('Agricultura comercial', 'Es la que produce principalmente para vender en distintos mercados.', 'granos para exportar'),
   R('Mecanización', 'Es el reemplazo de tareas manuales por trabajo hecho con máquinas.', 'una cosechadora'),
   R('Sensor', 'Es un dispositivo que mide algo y entrega un dato para decidir.', 'humedad del suelo')]},
'3': {'temas': [
 T('Zonas y usos del suelo', m('zonas_ciudad'), m('zonas_ciudad_x'),
   ('Uso del suelo', 'Es la actividad principal a la que se destina cada terreno, como vivir, comerciar, producir o descansar.'),
   'Mirar para qué se usa el suelo ayuda a entender cómo se organiza una ciudad. No hay un único modelo: muchas tienen más de un centro, y en numerosos barrios las viviendas se mezclan con comercios, talleres y oficinas.',
   ['Cada zona tiene usos principales.', 'Los usos pueden mezclarse.']),
 T('Servicios y redes', m('redes_ciudad'), m('redes_ciudad_x'),
   ('Redes de servicios', 'Son los sistemas conectados que llevan o retiran lo que la población de una ciudad necesita cada día.'),
   'El agua, las cloacas, la electricidad, el transporte y las comunicaciones requieren obras y mantenimiento. Cuando una ciudad se extiende más rápido que esas obras, algunos barrios quedan con servicios incompletos y sus habitantes viven en condiciones más difíciles.',
   ['Conectan los barrios.', 'No siempre llegan a todos.']),
 T('Problemas urbanos', ESQ('Problemas, causas y respuestas posibles', ['Problema', 'Una causa', 'Una respuesta posible'], [['Congestión', 'muchos autos a la misma hora', 'mejorar el transporte público'], ['Falta de vivienda', 'precios altos', 'planes de vivienda'], ['Basurales', 'residuos sin tratamiento', 'recolección y reciclado'], ['Pocas plazas', 'se construyó sin planificar', 'reservar terrenos verdes']], 'Un problema puede tener varias causas a la vez.'),
   U('Uní cada problema con una respuesta posible.', [['Calles trabadas por autos', 'mejor transporte público'], ['Residuos acumulados', 'recolección y reciclado'], ['Familias sin casa', 'planes de vivienda'], ['Barrios sin plazas', 'reservar terrenos verdes']]),
   ('Planificación urbana', 'Es la organización anticipada de cómo crecerá una ciudad y de qué obras y servicios va a necesitar.'),
   'Muchos problemas aparecen cuando la población aumenta y las obras no acompañan. Los gobiernos tienen responsabilidades centrales, y la participación vecinal ayuda a señalar qué falta en cada lugar y a controlar que las soluciones se cumplan.',
   ['Las causas se combinan.', 'Planificar ayuda a prevenir.'])],
 'recuerda': [
   R('Centro', 'Es la zona que concentra muchos comercios, oficinas y trámites de una ciudad.', 'bancos y municipio'),
   R('Periferia', 'Es el área del borde de la ciudad, por donde suele continuar creciendo.', 'barrios nuevos en las afueras'),
   R('Cloacas', 'Son las cañerías que retiran el agua usada de las casas y otros edificios.', 'agua de baños y cocinas'),
   R('Congestión', 'Es la acumulación de vehículos que vuelve lenta la circulación por las calles.', 'hora pico')]},
'4': {'temas': [
 T('Del clic a la puerta', m('comercio_linea', modo='logistica', fijo=True),
   O('Ordená lo que pasa después de comprar un libro por internet.', ['Entra el pedido', 'Se busca el libro en el depósito', 'Se embala', 'Se transporta', 'Se entrega en la casa']),
   ('Logística', 'Es la organización del almacenamiento, el movimiento y la entrega de los productos hasta quienes los compran.'),
   'El comercio por internet parece no ocupar lugar, pero necesita depósitos, rutas, vehículos y trabajadores. Por eso cambia el territorio: crecen los centros de distribución cerca de grandes caminos y aumentan los repartos dentro de los barrios.',
   ['La compra necesita espacios.', 'Hay más depósitos y repartos.']),
 T('Trabajar a distancia', ESQ('Qué puede cambiar con el teletrabajo', ['Aspecto', 'Trabajo en la oficina', 'Teletrabajo'], [['Viajes diarios', 'ida y vuelta', 'menos viajes'], ['Dónde vivir', 'conviene estar cerca', 'se puede elegir más lejos'], ['Qué se necesita', 'un puesto en la oficina', 'conexión y un equipo']], 'Muchos trabajos requieren estar en el lugar.'),
   EL([('¿Qué trabajo puede hacerse más fácilmente a distancia?', ['Diseñar una página web', 'Cosechar fruta a mano', 'Reparar una cañería'], 'Pensá cuál no exige estar en un lugar fijo.'), ('Si muchas personas teletrabajan, ¿qué puede disminuir?', ['Los viajes diarios a la oficina', 'La necesidad de conexión', 'Todos los trabajos presenciales'], 'No tienen que trasladarse cada día.'), ('¿Qué necesita una persona para teletrabajar?', ['Un equipo y buena conexión', 'Vivir junto a la oficina', 'Un camión propio'], 'Trabaja por internet.')]),
   ('Teletrabajo', 'Es el trabajo que se realiza a distancia del lugar de la empresa usando tecnologías de comunicación.'),
   'Cuando es posible, algunas personas dejan de viajar todos los días y pueden mudarse a ciudades más chicas o a pueblos. Esto modifica el movimiento en las zonas de oficinas. Sin embargo, muchísimas tareas, como atender pacientes o construir, siguen siendo presenciales.',
   ['Cambian los viajes diarios.', 'No sirve para toda tarea.']),
 T('La brecha digital', m('grafico', items=[GR('Ejemplo: hogares con internet en un país inventado', 'años desde 2010', 'de cada 100 hogares', [('ciudad', [[0, 45], [4, 62], [8, 78], [12, 90]]), ('campo', [[0, 10], [4, 18], [8, 34], [12, 52]])], 'Las dos líneas suben, pero en el año 12 todavía hay 38 hogares de diferencia por cada 100.')]),
   m('grafico_x', items=[GR('Ejemplo: escuelas con internet en otro lugar inventado', 'años desde 2012', 'de cada 100 escuelas', [('ciudad', [[0, 50], [3, 65], [6, 80], [9, 94]]), ('campo', [[0, 15], [3, 24], [6, 41], [9, 60]])], '')]),
   ('Brecha digital', 'Es la diferencia en el acceso a internet, a los dispositivos y a los conocimientos para usarlos entre personas o lugares.'),
   'Puede aparecer entre el campo y la ciudad, entre barrios o entre familias con distintos ingresos. Quien no logra conectarse tiene más dificultades para estudiar, hacer trámites, vender lo que produce o teletrabajar, y por eso la tecnología también puede aumentar desigualdades.',
   ['No todos acceden igual.', 'Afecta estudio y trabajo.'])],
 'recuerda': [
   R('Comercio electrónico', 'Es la compra y venta de productos o servicios por medio de internet.', 'pedir un libro en una tienda web'),
   R('Depósito', 'Es el lugar donde se guardan productos antes de enviarlos a su destino.', 'centro de distribución'),
   R('Conectividad', 'Es la posibilidad real de acceder a una red de internet que funcione.', 'señal estable'),
   R('Presencial', 'Es la tarea que exige que la persona esté en el lugar donde se realiza.', 'atender una guardia')]},
}

A8 = {
'1': [
 CLA('[[sectores]] Ubicá cada actividad en su sector.', ['Primario', 'Secundario', 'Terciario'], [('Pescar en altamar', 'Primario'), ('Fabricar muebles', 'Secundario'), ('Atender un consultorio', 'Terciario'), ('Criar ovejas', 'Primario'), ('Tejer telas en una fábrica', 'Secundario'), ('Manejar un colectivo', 'Terciario')], 'Obtener, transformar o servir.'),
 ORD('[[etapas]] Ordená la cadena de una silla de madera.', ['Se tala el árbol de una plantación', 'El aserradero corta tablas', 'La fábrica arma la silla', 'La mueblería la vende'], 'De la materia prima a la venta.'),
 ERR('Bruno describió una cadena. Tocá la línea con el error.', ['La cosecha de algodón es del sector primario.', 'La hilandería es del sector secundario.', 'La confección de ropa es del sector secundario.', 'La tienda que vende la ropa es del sector primario.'], 3, 'La venta es un servicio.'),
 TF('El crecimiento de los servicios es igual en todos los países del mundo.', 'Falso', 'Cambia mucho de un país a otro.', 'error')],
'2': [
 TABLA('Completá con VENDER o CONSUMIR y con CHICA o GRANDE.', ['Criterio', 'De subsistencia', 'Comercial a gran escala'], [['Fin principal', '', ''], ['Escala', '', '']], {'1|De subsistencia': ['consumir', 'consumo'], '1|Comercial a gran escala': ['vender', 'venta'], '2|De subsistencia': ['chica', 'pequeña'], '2|Comercial a gran escala': ['grande']}, 'Mirá para qué se produce.'),
 UNI('[[memorama]] Uní cada producto del campo con un producto agroindustrial.', [('Leche', 'queso'), ('Trigo', 'harina'), ('Uva', 'jugo de uva'), ('Girasol', 'aceite')], 'Pensá qué se elabora con cada uno.'),
 {"t": "multiple_choice", "p": '[[simulador:Humedad del suelo,10,80,10,%;Diferencia con lo que necesita,x-60,puntos]] El cultivo necesita 60 % de humedad y no se espera lluvia. Probá el control: ¿cuándo NO hace falta regar?', "o": ['Con 60 % o más', 'Con 20 %', 'Siempre hace falta'], "r": {"correcta": 'Con 60 % o más'}, "e": 'No falta agua.', "n": 'analizar'},
 MS('Elegí las DOS consecuencias que puede traer la mecanización del campo.', ['Hacen falta menos personas en ciertas tareas', 'Algunas familias migran a la ciudad', 'Dejan de necesitarse los suelos', 'Toda familia puede comprar las máquinas'], ['Hacen falta menos personas en ciertas tareas', 'Algunas familias migran a la ciudad'], 'Cambia el trabajo rural.')],
'3': [
 UNI('[[esquema]] Completá el esquema: ¿qué zona describe cada pista?', [('Bancos y oficinas', 'centro'), ('Sobre todo viviendas', 'zona residencial'), ('Fábricas y depósitos', 'zona industrial'), ('Borde que va creciendo', 'periferia')], 'Mirá el uso del suelo.'),
 CLA('[[arbol:Las calles de una ciudad se traban en hora pico]] Clasificá cada idea.', ['Causa', 'Consecuencia'], [('Muchos autos salen a la misma hora', 'Causa'), ('Hay poco transporte público', 'Causa'), ('Los viajes tardan más', 'Consecuencia'), ('Hay más humo y ruido', 'Consecuencia')], 'Qué lo provoca y qué produce.'),
 MC('Un barrio nuevo tiene luz, pero el agua usada de las casas no tiene por dónde salir. ¿Qué red falta?', ['Cloacas', 'Electricidad', 'Comunicaciones'], 'Cloacas', 'Retiran el agua usada.'),
 KW('En un terreno libre del barrio se puede hacer una plaza o un estacionamiento. ¿Qué elegirías? Justificá pensando en quienes viven allí.', 'Elegí y dá un motivo.', [['plaza', 'estacion', 'verde', 'auto'], ['vecin', 'chic', 'niñ', 'jugar', 'descans', 'encontr', 'tránsito', 'transito', 'lugar', 'aire', 'sombra', 'comerc', 'gente']], 2, 'Toda elección afecta a alguien.')],
'4': [
 CLA('[[balanza]] Una persona evalúa teletrabajar desde un pueblo. Pesá cada argumento.', ['A favor', 'En contra'], [('Se ahorra el viaje diario', 'A favor'), ('Puede vivir más cerca de su familia', 'A favor'), ('La conexión del pueblo se corta seguido', 'En contra'), ('Puede sentirse lejos de su equipo', 'En contra')], 'Mirá qué ayuda y qué complica.'),
 MS('[[chequeo]] «¡Celulares a un precio imposible! Solo hoy. Transferí ya a esta persona». Marcá las DOS señales de alerta.', ['Apura para pagar', 'Pide transferir a una persona desconocida', 'Habla de celulares', 'Es un mensaje escrito'], ['Apura para pagar', 'Pide transferir a una persona desconocida'], 'El apuro y el modo de pago son señales.', 'analizar'),
 NUM('[[problema]] En una región, tienen internet 85 de cada 100 hogares de la ciudad y 47 de cada 100 del campo. ¿Cuántos puntos de diferencia hay?', 38, '85 − 47 = 38.'),
 TF('Como el comercio es por internet, ya no necesita depósitos ni transporte.', 'Falso', 'Los productos tienen que guardarse y viajar.', 'error')],
'5': [
 CLA('[[esquema]] ¿Es un rasgo más habitual del espacio rural o del urbano?', ['Rural', 'Urbano'], [('Parcelas sembradas extensas', 'Rural'), ('Población más dispersa', 'Rural'), ('Muchos edificios juntos', 'Urbano'), ('Líneas de transporte entre barrios', 'Urbano')], 'Pensá en el paisaje y la población.'),
 ORD('[[etapas]] Ordená el camino de un alimento comprado por internet.', ['Se cosecha en el campo', 'La planta lo elabora y envasa', 'Se guarda en un depósito', 'Se lleva hasta la casa que lo pidió'], 'Primero la materia prima.'),
 UNI('[[memorama]] Uní cada palabra con su pista.', [('Agroindustria', 'procesa lo del campo'), ('Logística', 'guarda, mueve y entrega'), ('Teletrabajo', 'tareas a distancia'), ('Brecha digital', 'acceso desigual')], 'Repasá las cuatro lecciones.'),
 KW('Una escuela rural quiere usar clases por internet. Explicá qué problema puede tener y proponé una solución.', 'Pensá en la brecha digital.', [['conex', 'internet', 'señal', 'senal', 'dispositivo', 'computadora', 'celular', 'equipo'], ['antena', 'instal', 'prest', 'don', 'mejor', 'descarg', 'material', 'fibra', 'comprar', 'gobierno', 'pedir', 'impres', 'sala']], 2, 'Sin acceso la clase no llega.', 'analizar')],
}

E8 = [
 [1, MC('En un taller reciben madera cortada y con ella fabrican mesas para vender. ¿En qué sector trabajan?', ['Secundario', 'Primario', 'Terciario'], 'Secundario', 'Transforman una materia prima.', 'aplicar')],
 [1, CLA('Clasificá cada actividad.', ['Primario', 'Secundario', 'Terciario'], [('Extraer mineral', 'Primario'), ('Construir un puente', 'Secundario'), ('Dar clases', 'Terciario'), ('Cultivar arroz', 'Primario')], 'Obtener, transformar o servir.')],
 [1, KW('Explicá por qué en una cadena productiva un problema en el campo puede afectar a un comercio.', 'Pensá en cómo se conectan las etapas.', [['etapa', 'cadena', 'depend', 'conect', 'sigue', 'después', 'despues'], ['materia', 'product', 'falta', 'vender', 'fabric', 'llega', 'precio']], 2, 'Cada etapa depende de las anteriores.')],
 [2, MC('Una familia cultiva una parcela chica y come casi todo lo que cosecha. ¿Qué agricultura practica?', ['De subsistencia', 'Comercial a gran escala', 'Agroindustria'], 'De subsistencia', 'Produce sobre todo para consumir.')],
 [2, FB('La industria que transforma productos del campo se llama ___.', [['agroindustria']], 'Une campo y fábrica.')],
 [2, TF('Toda persona que trabaja en el campo usa sensores y agricultura de precisión.', 'Falso', 'El acceso a la tecnología es desigual.', 'error')],
 [3, MC('¿En qué zona se espera encontrar sobre todo fábricas y depósitos?', ['Industrial', 'Residencial', 'Espacio verde'], 'Industrial', 'Por su uso del suelo.')],
 [3, MS('Elegí las DOS redes que trabajan con el agua.', ['Agua potable', 'Cloacas', 'Electricidad', 'Telefonía'], ['Agua potable', 'Cloacas'], 'Una la trae y otra la retira.')],
 [3, ODD('Tres son problemas urbanos y uno no. ¿Cuál es el intruso?', ['Una plaza cuidada', 'Basurales', 'Falta de vivienda', 'Calles congestionadas'], 'Una plaza cuidada', 'No es un problema.')],
 [4, ORD('Ordená el recorrido de un pedido.', ['Se compra', 'Se prepara', 'Se embala', 'Se transporta', 'Se entrega'], 'Del pedido a la puerta.')],
 [4, FB('Trabajar a distancia usando tecnologías de comunicación se llama ___.', [['teletrabajo']], 'No exige ir a la oficina cada día.')],
 [4, MC('¿Cuál es un ejemplo de brecha digital?', ['Un barrio tiene buena conexión y otro casi no tiene', 'Dos personas usan celulares de distinto color', 'Una tienda vende por internet'], 'Un barrio tiene buena conexión y otro casi no tiene', 'Es una diferencia de acceso.')],
]

CARP8 = {
'1': [('Una empresa extrae cobre de una mina y lo envía sin elaborar. ¿A qué sector pertenece esa actividad?', ['primario', 'al primario', 'sector primario'], 'Primario.', 'aplicar'),
      ('Una peluquería de barrio atiende a sus clientes con turno y no fabrica ningún objeto. ¿A qué sector pertenece?', ['terciario', 'al terciario', 'sector terciario'], 'Terciario.', 'aplicar'),
      ('Una fábrica compra cuero y hace zapatillas. ¿Qué es el cuero para esa fábrica? Respondé con dos palabras.', ['materia prima', 'la materia prima', 'una materia prima'], 'Materia prima.', 'analizar'),
      ('Iván dice que una panadería que hornea pan solo ofrece servicios porque lo vende. ¿Qué otra cosa hace con la harina: la transforma o la extrae?', ['la transforma', 'transforma', 'transformarla'], 'La transforma.', 'error')],
'2': [('Una granja produce en gran cantidad para vender. ¿Es agricultura de subsistencia o comercial?', ['comercial', 'es comercial', 'agricultura comercial'], 'Comercial.', 'aplicar'),
      ('Una planta recibe tomates y fabrica salsa. ¿De qué actividad que une campo e industria se trata?', ['agroindustria', 'la agroindustria'], 'Agroindustria.', 'aplicar'),
      ('Un aparato mide la humedad del suelo para decidir el riego. ¿Cómo se llama ese aparato?', ['sensor', 'un sensor', 'el sensor', 'sensor de humedad'], 'Sensor.', 'analizar'),
      ('Rocío afirma que con más máquinas siempre hacen falta más personas para cosechar. ¿Qué proceso de reemplazo de tareas manuales muestra lo contrario?', ['mecanizacion', 'mecanización', 'la mecanización', 'la mecanizacion'], 'La mecanización.', 'error')],
'3': [('Un sector de la ciudad tiene casi todas casas y edificios de vivienda. ¿Cómo es esa zona?', ['residencial', 'zona residencial', 'es residencial'], 'Residencial.', 'aplicar'),
      ('¿Qué red retira el agua usada de los baños y las cocinas?', ['cloacas', 'las cloacas', 'cloaca', 'red cloacal'], 'Las cloacas.', 'aplicar'),
      ('Una ciudad crece por sus bordes y allí aparecen barrios nuevos. ¿Cómo se llama esa área?', ['periferia', 'la periferia'], 'La periferia.', 'analizar'),
      ('Nico dice que todos los barrios de una ciudad reciben siempre los mismos servicios. ¿Es verdadero o falso?', ['falso', 'es falso'], 'Falso.', 'error')],
'4': [('Una diseñadora hace desde su casa el trabajo para una empresa lejana, por internet. ¿Cómo se llama esa forma de trabajar?', ['teletrabajo', 'el teletrabajo'], 'Teletrabajo.', 'aplicar'),
      ('Una tienda web guarda sus productos antes de enviarlos. ¿Cómo se llama ese lugar?', ['deposito', 'depósito', 'un depósito', 'el depósito', 'centro de distribucion', 'centro de distribución'], 'Depósito.', 'aplicar'),
      ('En la ciudad tienen internet 90 de cada 100 hogares y en el campo 55. ¿Cuántos puntos de diferencia hay? Respondé solo el número.', ['35'], '35.', 'analizar'),
      ('Eli piensa que toda profesión puede hacerse a distancia. Para atender una guardia de hospital, ¿el trabajo es presencial o a distancia?', ['presencial', 'es presencial'], 'Presencial.', 'error')],
}

def aplicar(L, A, E, C):
    def f(M):
        from sociales1_comun import mezclar_pregunta
        for q in [q for v in A.values() for q in v] + [q for _, q in E]: mezclar_pregunta(q)
        M['act'] = A; M['examen'] = E; M['actualizar_preguntas'] = True; M.pop('variante', None)
        for k in L: M['niveles'][k]['leccion'] = L[k]
        for k, v in C.items():
            N = M['niveles'][k]
            if N.get('leccion_carpeta_vieja'):  # 29/11/2026: la carpeta vigente es la del JSON (editada por Gabriel); no se pisa
                N['carpeta'] = [x[0] for x in v]; N['respuestas_carpeta'] = [x[1] for x in v]
                N['soluciones']['carpeta'] = [x[2] for x in v]; N['carpeta_nivel'] = [x[3] for x in v]
                N.pop('carpeta_neutro', None)
    return f

TOD = {7: (L7, A7, E7, CARP7), 8: (L8, A8, E8, CARP8)}
for n in ([int(x) for x in sys.argv[1:]] or [7, 8]):
    print('=== MISIÓN', n)
    guardar(os.path.join(RAIZ, f'contenido/sociales-1/mision-{n}/mision-{n}.json'), ajustes=aplicar(*TOD[n]))
