# Ciencias Naturales Integradas I · Misiones 9 y 10: lección (ejemplo y práctica por pantalla), actividades, generales, examen y carpeta.
# Las clases animadas NO se tocan.
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.dirname(__file__))
from armar import *
from lengua1_1_2 import MC, TF, ORD, UNI, CLA, TAP, MS, SA, KW, FB, ODD
RAIZ = os.path.join(os.path.dirname(__file__), '..', '..', '..')
def NUM(p, v, e, n='aplicar'): return {"t": "numeric", "p": p, "o": {}, "r": {"acepta": [v]}, "e": e, "n": n}
def LIN(p, seg, tocar, e, n='analizar'): return {"t": "tap_text", "p": p, "o": {"segmentos": seg, "modo": "lineas"}, "r": {"tocar": tocar}, "e": e, "n": n}

# ===================== MISIÓN 9 · Problemas ambientales y sostenibilidad =====================
L9 = {
 '1': {'temas': [
  T('Contaminar el agua',
    m('transformar', rotulo='Eutrofización', items=[
      {'nombre': 'Una laguna con fertilizantes', 'antes': 'La lluvia arrastra fertilizantes de un campo hasta una laguna.', 'pasos': [
        {'v': 'Llegan muchos {{nutrientes}} al agua.', 'txt': 'Son alimento para las algas.'},
        {'v': 'Las algas {{crecen sin control}}.', 'txt': 'Cubren la superficie y tapan la luz.'},
        {'v': 'Al morir, las bacterias que las descomponen {{consumen oxígeno}}.', 'txt': 'Queda muy poco disuelto en el agua.'},
        {'v': 'Los {{peces}} pueden morir.', 'txt': 'Les falta oxígeno.'}], 'cierre': 'Este proceso se llama eutrofización.'}]),
    m('unir_x', consigna='Uní cada contaminante del agua con su efecto principal.', items=[
      {'pares': [['Fertilizantes', 'hacen crecer algas en exceso'], ['Basura flotante', 'puede enredar o ser tragada por animales'], ['Petróleo derramado', 'cubre plumas, pelos y la superficie'], ['Metales pesados', 'se acumulan dentro de los seres vivos']]}]),
    ('Contaminación', 'Es la presencia en el ambiente de sustancias o formas de energía en cantidades que dañan la salud o a los seres vivos.'),
    'En el agua, los contaminantes pueden venir de las cloacas sin tratamiento, de los campos, de las industrias, de la minería o de la basura. Algunos se ven a simple vista y otros no, así que un río de aspecto transparente puede no ser seguro para beber.',
    ['Tiene fuentes distintas.', 'No siempre se ve.']),
  T('Contaminar el aire',
    m('esquema', items=[
      {'nombre': 'Qué ensucia el aire', 'cols': ['Contaminante', 'De dónde sale', 'Qué provoca'], 'filas': [['Dióxido de carbono', 'quemar combustibles', 'más efecto invernadero'], ['Partículas', 'humo y polvo', 'problemas respiratorios'], ['Óxidos de nitrógeno y azufre', 'vehículos e industrias', 'lluvia ácida'], ['Ozono cercano al suelo', 'otros contaminantes con luz', 'irritación']], 'inicio': 'Leemos cada fila: <b>origen y consecuencia</b>.', 'cierre': 'Contaminantes distintos causan problemas distintos.'}]),
    m('clasificar_x', consigna='¿El problema afecta principalmente al agua o al aire?', cajas=['Agua', 'Aire'], cuantos=6, items=[
      ['Derrame de petróleo en el mar', 0], ['Cloacas sin tratar que llegan a un río', 0], ['Fertilizantes arrastrados a una laguna', 0], ['Humo de una quema', 1], ['Polvo fino que se respira', 1], ['Gases de los caños de escape', 1]]),
    ('Lluvia ácida', 'Es la precipitación que se vuelve más ácida cuando ciertos gases contaminantes reaccionan con el agua de la atmósfera.'),
    'Los principales responsables son los óxidos de nitrógeno y de azufre. Esa lluvia puede caer lejos del lugar donde se emitieron los gases, porque el viento los traslada. Daña bosques, cambia el agua de los lagos y también desgasta edificios y monumentos de ciertas piedras.',
    ['Puede caer lejos.', 'Daña lagos y bosques.']),
  T('Medir para saber',
    m('ph'),
    m('ph_x'),
    ('Indicador ambiental', 'Es una medida que informa sobre el estado de un ambiente y que permite compararlo con valores considerados seguros.'),
    'Para el agua se pueden medir el pH, el oxígeno disuelto y la turbidez, que indica cuánto la enturbian las partículas. En el aire se mide, por ejemplo, la concentración de partículas. Repetir las mediciones en distintos momentos muestra si la situación mejora o empeora.',
    ['Se compara con un valor seguro.', 'Conviene repetir la medición.'])],
  'recuerda': [
    R('Eutrofización', 'Es el exceso de nutrientes en el agua que dispara las algas y reduce el oxígeno.', 'una laguna verde'),
    R('Material particulado', 'Es el conjunto de partículas muy pequeñas suspendidas en el aire que podemos respirar.', 'humo y polvo'),
    R('Turbidez', 'Es la falta de transparencia del agua causada por partículas que están suspendidas.', 'agua con barro'),
    R('Oxígeno disuelto', 'Es el oxígeno mezclado en el agua que usan los peces y otros seres.', 'baja con la eutrofización')]},
 '2': {'temas': [
  T('Qué es la biodiversidad',
    m('capas', items=[
      {'nombre': 'Tres niveles de variedad', 'texto': 'En una región hay {{distintas clases de ambientes|ecosistemas|Es variedad de <b>ambientes</b>.}}, en ellos viven {{muchas especies|especies|Es variedad de <b>especies</b>.}} y dentro de cada una {{los individuos tienen diferencias heredadas|genes|Es variedad <b>genética</b>.}}.', 'cierre': 'La biodiversidad abarca ecosistemas, especies y genes.'}]),
    m('clasificar_x', consigna='¿Qué nivel de la biodiversidad describe cada frase?', cajas=['Genes', 'Especies', 'Ecosistemas'], cuantos=6, items=[
      ['Gatos de una misma especie con distinto pelaje heredado', 0], ['Plantas de maíz iguales en especie con granos de colores diferentes', 0], ['En un jardín hay abejas, hormigas y mariposas', 1], ['En un río viven varias clases de peces', 1], ['Una región con bosques, lagunas y pastizales', 2], ['Una costa con playas, humedales y mar', 2]]),
    ('Biodiversidad', 'Es la variedad de vida de un lugar, considerando sus ecosistemas, las especies que habitan y las diferencias genéticas.'),
    'Cuando hay más variedad, suele haber más de un organismo capaz de cumplir una tarea, como polinizar o descomponer. Por eso un ambiente diverso tiende a resistir mejor una sequía o una enfermedad que otro donde casi todos los habitantes son iguales.',
    ['Tres niveles.', 'La variedad aporta resistencia.']),
  T('Por qué se pierde',
    m('marcar', rotulo='Informe', items=[
      {'nombre': 'Lo que pasó en un humedal', 'texto': '{{Rellenaron una parte para construir un barrio.|<b>Pérdida del hábitat</b>.}} {{Pescan más ejemplares de los que nacen.|<b>Sobreexplotación</b>.}} {{Apareció un caracol de otro continente que desplaza a los locales.|<b>Especie invasora</b>.}} {{Los veranos son cada vez más cálidos y secos que antes.|Se relaciona con el <b>cambio climático</b>, que se evalúa con datos de muchos años.}}', 'cierre': 'En un mismo lugar pueden sumarse varias causas.'}]),
    m('elegir_x', consigna='Elegí la causa de pérdida de biodiversidad de cada caso.', items=[
      {'cons': 'Se capturan aves silvestres para venderlas hasta que quedan muy pocas.', 'ops': ['Sobreexplotación', 'Especie invasora', 'Reciclaje'], 'ayuda': 'Se extraen demasiadas.'},
      {'cons': 'Se tala un monte entero para extender una ciudad.', 'ops': ['Pérdida del hábitat', 'Sobrepesca', 'Polinización'], 'ayuda': 'Desaparece el lugar donde viven.'}]),
    ('Extinción', 'Es la desaparición definitiva de una especie, que ocurre cuando muere el último de los individuos que quedaban vivos.'),
    'Las extinciones ocurrieron siempre a lo largo de la historia de la Tierra, pero en la actualidad suceden muchísimo más rápido que el ritmo natural, sobre todo por las actividades humanas. Una especie extinguida no se puede recuperar, y por eso conviene actuar mientras todavía está amenazada.',
    ['Es definitiva.', 'Hoy ocurre mucho más rápido.']),
  T('Qué perdemos',
    m('transformar', rotulo='Cadena', items=[
      {'nombre': 'Menos polinizadores', 'antes': 'En una zona disminuyen mucho las abejas y otros polinizadores.', 'pasos': [
        {'v': 'Muchas flores quedan {{sin polinizar}}.', 'txt': 'El polen no llega de una a otra.'},
        {'v': 'Se forman {{menos frutos y semillas}}.', 'txt': 'La planta se reproduce menos.'},
        {'v': 'Bajan algunas {{cosechas}} y el alimento de animales silvestres.', 'txt': 'El efecto llega a las personas.'}], 'cierre': 'Perder un grupo puede afectar a muchos otros.'}]),
    m('unir_x', consigna='Uní lo que se pierde con una consecuencia.', items=[
      {'pares': [['Polinizadores', 'menos frutos en muchos cultivos'], ['Bosques', 'suelo más expuesto a la erosión'], ['Una especie clave', 'cambios en cadena'], ['Variedad genética', 'menos opciones frente a una enfermedad']]}]),
    ('Servicios de los ecosistemas', 'Son los beneficios que las personas obtienen del funcionamiento de la naturaleza, como alimento, agua y suelo fértil.'),
    'También incluyen la polinización, la regulación del clima y los lugares para disfrutar. Muchos medicamentos tuvieron origen en sustancias descubiertas en seres vivos. Si una especie desaparece antes de ser estudiada, se pierde para siempre la posibilidad de conocer lo que podía aportar.',
    ['La naturaleza brinda beneficios.', 'Perder especies tiene costos.'])],
  'recuerda': [
    R('Hábitat', 'Es el lugar donde una especie encuentra lo necesario para vivir y reproducirse.', 'un monte nativo'),
    R('Sobreexplotación', 'Es la extracción de seres vivos a un ritmo mayor del que pueden reponerse.', 'pesca excesiva'),
    R('Amenazada', 'Se dice de una especie que corre peligro de desaparecer si no se la protege.', 'pocos ejemplares'),
    R('Cambio climático', 'Es la modificación del clima a largo plazo que hoy se debe sobre todo a actividades humanas.', 'olas de calor frecuentes')]},
 '3': {'temas': [
  T('Qué es la huella de carbono',
    m('esquema', items=[
      {'nombre': 'La huella de una familia', 'raiz': 'Huella de carbono', 'ramas': [
        ['Transporte', ['auto', 'colectivo', 'avión'], 'Muchos usan <b>combustibles fósiles</b>.'],
        ['Energía', ['electricidad', 'gas'], 'Depende de <b>cuánto se usa y cómo se genera</b>.'],
        ['Alimentación', ['producción', 'traslado'], 'Producir comida también <b>emite gases</b>.'],
        ['Consumo', ['ropa', 'electrónicos'], 'Fabricar cosas nuevas <b>requiere energía</b>.']], 'cierre': 'La huella suma emisiones de varias actividades.'}]),
    m('marcar_x', consigna='Tocá las decisiones que en general reducen la huella.', items=[
      {'cons': 'Revisá cada opción.', 'texto': '[[ir caminando a un lugar cercano|1]] [[dejar luces encendidas sin uso|0]] [[reparar una mochila|1]] [[cambiar el celular sin necesitarlo|0]] [[compartir el auto|1]]'},
      {'cons': 'Revisá esta otra lista.', 'texto': '[[apagar lo que no se usa|1]] [[calefaccionar con las ventanas abiertas|0]] [[reutilizar un frasco|1]] [[usar el auto para una cuadra|0]] [[sumar comidas con más vegetales|1]]'}]),
    ('Huella de carbono', 'Es la cantidad de gases de efecto invernadero que genera una persona, una actividad o la vida de un producto.'),
    'Para poder sumar gases diferentes se los expresa como una cantidad equivalente de dióxido de carbono. Conocer la huella ayuda a descubrir qué actividades pesan más, y así elegir los cambios que tienen mayor efecto en lugar de decidir por intuición.',
    ['Se expresa en CO₂ equivalente.', 'Sirve para priorizar.']),
  T('Calcularla',
    m('transformar', rotulo='Cálculo', items=[
      {'nombre': 'Un viaje en auto', 'antes': 'Un auto emite cerca de 0,2 kg de CO₂ por kilómetro y recorre 80 km.', 'pasos': [
        {'v': 'actividad × {{factor de emisión}}', 'txt': 'Esa es la operación.'},
        {'v': '80 × 0,2 = {{16}}', 'txt': 'Multiplicamos los kilómetros por lo que se emite en cada uno.'},
        {'v': '{{16 kg de CO₂}}', 'txt': 'Es la estimación para el viaje.'}], 'cierre': 'Si viajan 4 personas, a cada una le corresponden 4 kg.'}]),
    m('completar_x', consigna='Calculá con un factor de 0,2 kg de CO₂ por kilómetro.', items=[
      {'texto': 'Un viaje de 30 km emite [[6/60/30,2]] kg. Uno de 150 km emite [[30/300/150,2]] kg.'},
      {'texto': 'Un viaje de 100 km emite [[20/200/2]] kg. Repartido entre 4 pasajeros, a cada uno le tocan [[5/20/80]] kg.'}]),
    ('Factor de emisión', 'Es el número que indica cuántos gases se emiten, aproximadamente, por cada unidad de una actividad determinada.'),
    'La unidad puede ser un kilómetro recorrido, una cantidad de energía consumida o un kilogramo de un producto. El valor cambia según el vehículo, la forma de generar electricidad o el modo de producción, por lo que el resultado es una estimación y conviene indicar de dónde salió el dato.',
    ['Huella = actividad × factor.', 'Es una estimación.']),
  T('Reducirla',
    m('capas', items=[
      {'nombre': 'El plan de Vera', 'texto': 'Vera decidió {{ir en bicicleta a la escuela|transporte|Casi <b>no emite</b> al moverse.}}, {{apagar las luces que no usa|energía|Se necesita <b>generar menos</b>.}}, {{sumar días con más verduras y legumbres|alimentación|En general <b>emiten menos</b>.}} y {{arreglar su campera|consumo|Evita <b>fabricar otra</b>.}}.', 'cierre': 'Hay acciones posibles en cada fuente de la huella.'}]),
    m('elegir_x', consigna='Elegí la opción con menor huella.', items=[
      {'cons': 'Cuatro vecinos van al mismo lugar, que queda a 15 km.', 'ops': ['Compartir un solo auto', 'Usar cuatro autos iguales', 'Usar un auto cada uno y hacer un desvío largo'], 'ayuda': 'Pensá cuántos motores funcionan.'},
      {'cons': 'Se rompió el cierre de una mochila en buen estado.', 'ops': ['Cambiar solo el cierre', 'Tirarla y comprar dos nuevas', 'Comprar una nueva aunque tenga arreglo'], 'ayuda': 'Fabricar también emite.'}]),
    ('Reducción de emisiones', 'Es el conjunto de cambios que logran que una actividad genere menos gases de efecto invernadero que antes.'),
    'No todas las personas tienen las mismas posibilidades, porque dependen del transporte disponible, del lugar donde viven y de sus necesidades. Por eso conviene elegir cambios realistas y sostenerlos, y también pedir y apoyar soluciones colectivas que faciliten esas decisiones.',
    ['Cambios realistas.', 'También soluciones colectivas.'])],
  'recuerda': [
    R('Gas de efecto invernadero', 'Es un gas que retiene parte del calor que la Tierra emite hacia el espacio.', 'dióxido de carbono'),
    R('CO₂ equivalente', 'Es la unidad que permite sumar el efecto de distintos gases en una sola cifra.', '16 kg equivalentes'),
    R('Emisión', 'Es la liberación de un gas o de otra sustancia hacia la atmósfera.', 'un caño de escape'),
    R('Estimación', 'Es un valor aproximado que se obtiene con datos y factores, sin ser una medida exacta.', 'huella de un viaje')]},
 '4': {'temas': [
  T('Desarrollo sostenible',
    m('oracion', items=[
      {'nombre': 'Evaluar un proyecto', 'partes': [['Cuida el agua, el suelo y los seres vivos.', 'Ambiental', 'Mira el <b>efecto sobre la naturaleza</b>.'], ['Mejora la vida de las personas sin dejar a nadie afuera.', 'Social', 'Mira el <b>efecto sobre la comunidad</b>.'], ['Puede sostenerse con los recursos disponibles.', 'Económica', 'Mira si <b>se puede pagar y mantener</b>.']], 'cierre': 'Una solución sostenible atiende las tres dimensiones.'}]),
    m('clasificar_x', consigna='¿A qué dimensión pertenece cada pregunta?', cajas=['Ambiental', 'Social', 'Económica'], cuantos=6, items=[
      ['¿Contamina el río?', 0], ['¿Afecta a la fauna del lugar?', 0], ['¿Mejora la salud del barrio?', 1], ['¿Participan los vecinos?', 1], ['¿Cuánto cuesta mantenerlo?', 2], ['¿Alcanza el presupuesto para varios años?', 2]]),
    ('Desarrollo sostenible', 'Es el que cubre las necesidades del presente sin quitar a las generaciones futuras la posibilidad de cubrir las suyas.'),
    'No propone frenar toda actividad, sino hacerla de un modo que pueda mantenerse en el tiempo. Una idea que cuida mucho la naturaleza pero deja a la gente sin trabajo, o una muy barata que contamina, necesita revisarse antes de considerarla sostenible.',
    ['Piensa en el futuro.', 'Equilibra tres dimensiones.']),
  T('Las tres R',
    m('marcar', rotulo='Botellas en el club', items=[
      {'nombre': 'Tres medidas en orden', 'texto': '{{Primero ponen un bebedero.|<b>Reducir</b>: se generan menos envases.}} {{Después cada uno lleva su cantimplora.|<b>Reutilizar</b>: el mismo objeto sirve muchas veces.}} {{Por último separan las botellas que igual aparezcan.|<b>Reciclar</b>: el material sirve para fabricar de nuevo.}}', 'cierre': 'El orden importa: lo mejor es no generar el residuo.'}]),
    m('ordenar_x', consigna='Ordená las tres R según la prioridad.', items=[
      {'lista': ['Reducir', 'Reutilizar', 'Reciclar']}]),
    ('Las tres R', 'Son tres acciones ordenadas por prioridad que buscan disminuir la basura y el uso de materiales nuevos.'),
    'Reciclar ayuda mucho, pero requiere juntar, transportar y procesar los materiales, lo que también consume energía. Por eso conviene preguntarse antes si algo hace falta y si puede usarse otra vez. Los restos de comida y de poda pueden transformarse en compost.',
    ['Primero reducir.', 'El compost aprovecha restos orgánicos.']),
  T('Energías y acción colectiva',
    m('esquema', items=[
      {'nombre': 'Energías renovables', 'raiz': 'Fuentes renovables', 'ramas': [
        ['Solar', ['luz del Sol'], 'Con paneles puede producir <b>electricidad</b>.'],
        ['Eólica', ['viento'], 'El viento hace girar <b>aerogeneradores</b>.'],
        ['Hidráulica', ['agua en movimiento'], 'El agua mueve <b>turbinas</b>.'],
        ['Biomasa', ['restos orgánicos'], 'Se aprovechan para obtener <b>energía</b>.']], 'cierre': 'Cada una tiene ventajas y también efectos que hay que evaluar.'}]),
    m('unir_x', consigna='Uní cada nivel de acción con un ejemplo.', items=[
      {'pares': [['Decisión personal', 'llevar una bolsa reutilizable'], ['Acción comunitaria', 'armar una huerta con compost en el barrio'], ['Política pública', 'mejorar el transporte colectivo']]}]),
    ('Energía renovable', 'Es la que proviene de una fuente que se repone naturalmente y que no se agota a escala de la vida humana.'),
    'En general emiten mucho menos dióxido de carbono que los combustibles fósiles, aunque ninguna carece totalmente de efectos: una represa, por ejemplo, modifica un río. Los resultados más importantes aparecen cuando se combinan las decisiones personales, las acciones comunitarias y las políticas públicas.',
    ['Se reponen.', 'También se evalúan sus efectos.'])],
  'recuerda': [
    R('Reducir', 'Significa consumir menos para que se generen menos residuos y se usen menos materiales.', 'evitar envases'),
    R('Reutilizar', 'Significa volver a usar un objeto, para la misma función o para otra distinta.', 'un frasco como vaso'),
    R('Compost', 'Es el abono que se obtiene al descomponerse de forma controlada los restos orgánicos.', 'cáscaras y hojas'),
    R('Generaciones futuras', 'Son las personas que vivirán más adelante y que también van a necesitar recursos.', 'quienes nacerán después')]},
}

A9 = {
 '1': [
  UNI('Uní cada contaminante con el problema que produce.', [('Óxidos de azufre', 'lluvia ácida'), ('Exceso de nutrientes en una laguna', 'eutrofización'), ('Dióxido de carbono extra', 'más efecto invernadero'), ('Humo con partículas finas', 'molestias respiratorias')], 'Pensá origen y efecto.'),
  ORD('Ordená lo que ocurre en una eutrofización.', ['Llegan nutrientes al agua', 'Crecen muchísimo las algas', 'Las bacterias descomponen las algas muertas y gastan oxígeno', 'Mueren peces por falta de oxígeno'], 'Todo empieza con los nutrientes.', 'analizar'),
  MC('Tomi asegura que el agua de un arroyo es segura porque se ve transparente. ¿Cómo se corrige?', ['Puede tener contaminantes invisibles: hay que medir', 'Tiene razón: lo transparente nunca contamina', 'Solo está contaminada el agua de color verde'], 'Puede tener contaminantes invisibles: hay que medir', 'Mirar no alcanza.', 'error'),
  KW('Un equipo quiere saber si un río mejoró en un año. Nombrá un indicador que pueda medir y explicá cómo comparar.', 'Un indicador y qué hacer con los datos.', [['ph', 'oxigeno', 'oxígeno', 'turbidez'], ['compar', 'antes', 'despues', 'después', 'repet', 'año', 'valor']], 2, 'Medir un indicador y compararlo en el tiempo.', 'analizar')],
 '2': [
  CLA('Ubicá cada caso en la causa de pérdida de biodiversidad que corresponde.', ['Pérdida del hábitat', 'Sobreexplotación', 'Especie invasora'], [('Se rellena un humedal para construir', 'Pérdida del hábitat'), ('Se cazan más animales de los que nacen', 'Sobreexplotación'), ('Un pez traído de lejos se come a los nativos', 'Especie invasora'), ('Se desmonta para sembrar', 'Pérdida del hábitat')], 'Buscá qué provoca el daño.'),
  MS('Elegí las DOS situaciones que muestran más biodiversidad o ayudan a conservarla.', ['Un campo con franjas de plantas nativas donde viven muchos insectos', 'Una reserva que protege varios ambientes', 'Un terreno donde solo queda una variedad de una planta', 'Un monte totalmente talado'], ['Un campo con franjas de plantas nativas donde viven muchos insectos', 'Una reserva que protege varios ambientes'], 'Más variedad y hábitats.', 'analizar'),
  FB('Cuando muere el último individuo de una especie se produce su ___.', [['extinción', 'extincion']], 'Es definitiva.', 'aplicar'),
  KW('En un cultivo de frutales casi desaparecieron las abejas. Explicá qué puede pasar con la cosecha y por qué.', 'Relacioná las abejas con las flores.', [['polin', 'polen'], ['menos', 'baja', 'disminu', 'reduc']], 2, 'Habrá menos polinización y menos frutos.', 'analizar')],
 '3': [
  NUM('Un auto emite 0,2 kg de CO₂ por km. ¿Cuántos kg emite en un viaje de 90 km?', 18, '90 por 0,2 es 18.'),
  UNI('Uní cada actividad con la fuente de la huella.', [('Cargar y usar una computadora', 'energía'), ('Viajar en avión', 'transporte'), ('Comprar zapatillas nuevas', 'consumo'), ('Producir lo que comemos', 'alimentación')], 'Hay cuatro grandes fuentes.', 'aplicar'),
  ORD('Ordená estos viajes de menor a mayor emisión total, con el mismo factor por km y un auto en cada caso.', ['Un viaje de 5 km', 'Un viaje de 20 km', 'Un viaje de 60 km', 'Un viaje de 200 km'], 'A más kilómetros, más emisión.', 'analizar'),
  MC('Luli sumó 40 km más 0,2 kg para calcular la huella de un viaje. ¿Qué debe hacer?', ['Multiplicar 40 por 0,2 y obtener 8 kg', 'Restar 0,2 a 40 y obtener 39,8 kg', 'Dividir 40 por 0,2 y obtener 200 kg'], 'Multiplicar 40 por 0,2 y obtener 8 kg', 'Actividad por factor.', 'error')],
 '4': [
  CLA('¿Cada acción corresponde a reducir, reutilizar o reciclar?', ['Reducir', 'Reutilizar', 'Reciclar'], [('No pedir sorbete', 'Reducir'), ('Usar una lata como portalápices', 'Reutilizar'), ('Llevar vidrio a una planta que lo funde', 'Reciclar'), ('Comprar a granel para evitar envases', 'Reducir')], 'Preguntá si se evita, se reusa o se procesa.'),
  MS('Elegí las DOS fuentes de energía renovables.', ['La eólica', 'La solar', 'El carbón', 'El petróleo'], ['La eólica', 'La solar'], 'Se reponen naturalmente.', 'recordar'),
  MC('Una fábrica propone una solución barata que contamina el río del pueblo. ¿Qué dimensión está descuidando sobre todo?', ['La ambiental', 'La económica', 'Ninguna, porque es barata'], 'La ambiental', 'Barato no alcanza.', 'analizar'),
  KW('¿Por qué conviene reducir antes que reciclar? Explicá.', 'Compará qué pasa con el residuo y la energía.', [['residuo', 'basura', 'energia', 'energía', 'material', 'envase'], ['no se genera', 'menos', 'evit', 'procesar', 'gasta', 'consume']], 2, 'Se evita el residuo y la energía para procesarlo.', 'analizar')],
 '5': [
  ODD('Tres acciones ayudan al ambiente y una no. ¿Cuál es la intrusa?', ['Tirar pilas con la basura común del patio', 'Compostar cáscaras', 'Reparar un juguete', 'Cuidar un humedal'], 'Tirar pilas con la basura común del patio', 'Las pilas pueden liberar metales.', 'analizar'),
  UNI('Repaso: uní cada pista con su concepto.', [('Algas en exceso y poco oxígeno', 'eutrofización'), ('Variedad de vida', 'biodiversidad'), ('Gases que genera una actividad', 'huella de carbono'), ('Pensar también en el futuro', 'desarrollo sostenible')], 'Son temas de toda la misión.'),
  NUM('Cinco personas comparten un viaje que emite en total 25 kg de CO₂. ¿Cuántos kg le corresponden a cada una?', 5, '25 dividido 5.'),
  TF('Si una energía es renovable, entonces ningún proyecto que la use necesita evaluarse.', 'Falso', 'Toda obra tiene efectos que se evalúan.', 'analizar')],
}

E9 = [
 [1, MC('Un lago se cubre de algas después de recibir fertilizantes y luego mueren peces. ¿Qué proceso ocurrió?', ['Eutrofización', 'Lluvia ácida', 'Polinización'], 'Eutrofización', 'Los nutrientes disparan las algas.')],
 [1, UNI('Uní cada problema del aire con su causa.', [('Lluvia ácida', 'óxidos de nitrógeno y azufre'), ('Más efecto invernadero', 'exceso de dióxido de carbono'), ('Molestia al respirar polvo', 'material particulado')], 'Cada contaminante tiene efectos.')],
 [1, TF('Para saber si el agua de una laguna empeoró conviene comparar mediciones tomadas en distintos momentos.', 'Verdadero', 'Los indicadores se comparan.', 'analizar')],
 [2, MC('Se pesca una especie a un ritmo mayor del que puede reponerse. ¿Qué causa de pérdida de biodiversidad es?', ['Sobreexplotación', 'Especie invasora', 'Reutilización'], 'Sobreexplotación', 'Se saca de más.')],
 [2, FB('La variedad de ecosistemas, especies y genes de un lugar se llama ___.', [['biodiversidad']], 'Abarca tres niveles.')],
 [2, MS('Elegí las DOS causas de pérdida de biodiversidad.', ['El desmonte', 'La llegada de especies invasoras', 'La creación de una reserva', 'La plantación de especies nativas'], ['El desmonte', 'La llegada de especies invasoras'], 'Dañan hábitats o especies.')],
 [3, NUM('Con un factor de 0,2 kg de CO₂ por km, ¿cuántos kg emite un auto en 120 km?', 24, '120 por 0,2.')],
 [3, MC('¿Cuál de estas opciones suele tener menor huella para ir a un lugar a tres cuadras?', ['Caminar', 'Ir en auto a solas', 'Ir en dos autos'], 'Caminar', 'Casi no emite.')],
 [3, KW('Dos familias iguales usan distinta cantidad de gas y electricidad. ¿Cuál tendrá en general mayor huella y por qué?', 'Respondé y relacioná consumo con emisión.', [['mas', 'más', 'mayor'], ['energia', 'energía', 'gas', 'electricidad', 'consum', 'emi', 'combust']], 2, 'La que consume más energía emite más.', 'analizar')],
 [4, ORD('Ordená según la prioridad para manejar envases.', ['Evitar el envase que no hace falta', 'Volver a usar el que ya se tiene', 'Reciclar el que no se puede seguir usando'], 'Reducir, reutilizar y reciclar.')],
 [4, CLA('Clasificá cada fuente de energía.', ['Renovable', 'No renovable'], [('Viento', 'Renovable'), ('Carbón', 'No renovable'), ('Luz solar', 'Renovable'), ('Gas natural', 'No renovable')], 'Se repone o se agota.')],
 [4, FB('El desarrollo que atiende el presente sin comprometer a las generaciones futuras se llama desarrollo ___.', [['sostenible', 'sustentable']], 'Piensa en el futuro.')],
 [4, MC('Un proyecto de compostaje cuida el suelo, pero nadie previó quién lo va a mantener ni con qué dinero. ¿Qué falta revisar?', ['La dimensión económica y social', 'Nada, porque cuidar el suelo alcanza', 'El color de los recipientes solamente'], 'La dimensión económica y social', 'Son tres dimensiones.')],
]

# ===================== MISIÓN 10 · El modelo de partículas =====================
L10 = {
 '1': {'temas': [
  T('Las ideas del modelo',
    m('oracion', items=[
      {'nombre': 'Cuatro ideas', 'partes': [['La materia está hecha de partículas diminutas.', 'Partículas', 'No se ven <b>a simple vista</b>.'], ['Las partículas se mueven sin parar.', 'Movimiento', 'Con más temperatura se mueven <b>más rápido</b>.'], ['Entre ellas hay espacio vacío.', 'Espacios', 'Ese espacio cambia <b>según el estado</b>.'], ['Entre las partículas hay fuerzas de atracción.', 'Fuerzas', 'Su intensidad <b>cambia lo que observamos</b>.']], 'cierre': 'Con estas ideas se explica el comportamiento de la materia.'}]),
    m('elegir_x', consigna='Elegí qué idea del modelo explica cada observación.', items=[
      {'cons': 'El olor de un perfume llega al otro lado de una habitación quieta.', 'ops': ['Las partículas se mueven', 'Las partículas están siempre inmóviles', 'El aire no tiene partículas'], 'ayuda': 'El olor viaja.'},
      {'cons': 'El aire encerrado en una jeringa tapada se puede apretar bastante.', 'ops': ['Entre sus partículas hay mucho espacio', 'Sus partículas desaparecen', 'El aire es un sólido'], 'ayuda': 'Pensá qué se puede achicar.'}]),
    ('Teoría cinético-molecular', 'Es el modelo que explica la materia como un conjunto de partículas que se mueven, se atraen y tienen espacios entre sí.'),
    'La palabra cinético se refiere al movimiento. Como las partículas son demasiado pequeñas para observarlas directamente en el aula, usamos el modelo para imaginarlas y comprobar si sus ideas permiten explicar lo que sí se puede ver y medir.',
    ['Cinético: relacionado con el movimiento.', 'Explica lo observable.']),
  T('Sólido, líquido y gas',
    m('particulas'),
    m('particulas_x'),
    ('Estados de la materia', 'Son las formas en que se presenta una sustancia según cómo se ordenan, se mueven y se atraen sus partículas.'),
    'En el sólido las partículas están muy ordenadas y solamente vibran en su lugar, porque las fuerzas son muy intensas. En el líquido pueden deslizarse unas sobre otras. En el gas están muy separadas, casi no se atraen y se desplazan libremente en todas direcciones.',
    ['Sólido: vibran en su lugar.', 'Gas: se mueven libres.']),
  T('Forma y volumen',
    m('esquema', items=[
      {'nombre': 'Lo que se observa', 'cols': ['Estado', 'Forma', 'Volumen'], 'filas': [['Sólido', 'propia', 'propio'], ['Líquido', 'la del recipiente', 'propio'], ['Gas', 'la del recipiente', 'ocupa todo el recipiente']], 'inicio': 'Comparamos <b>forma y volumen</b> en cada estado.', 'cierre': 'La organización de las partículas explica estas diferencias.'}]),
    m('clasificar_x', consigna='¿La descripción corresponde a un sólido, un líquido o un gas?', cajas=['Sólido', 'Líquido', 'Gas'], cuantos=6, items=[
      ['Mantiene su propia forma', 0], ['Una llave de metal sobre la mesa', 0], ['Toma la forma del vaso y conserva su volumen', 1], ['El aceite dentro de una botella', 1], ['Ocupa todo el recipiente cerrado', 2], ['Se comprime con facilidad', 2]]),
    ('Compresibilidad', 'Es la facilidad con la que se puede reducir el volumen de una porción de materia al ejercer fuerza sobre ella.'),
    'Los gases se comprimen mucho porque sus partículas tienen entre sí grandes espacios que pueden achicarse. En los líquidos y los sólidos las partículas ya están muy próximas, y por eso su volumen casi no cambia aunque se los apriete con fuerza.',
    ['Gas: se comprime mucho.', 'Líquido y sólido: casi nada.'])],
  'recuerda': [
    R('Partícula', 'Es cada una de las porciones diminutas que, según el modelo, forman toda la materia.', 'demasiado pequeña para verla'),
    R('Fuerzas de atracción', 'Son las que tienden a mantener unidas a las partículas, con intensidad distinta según el estado.', 'fuertes en el hielo'),
    R('Volumen propio', 'Es el espacio que ocupa un cuerpo sin cambiar al pasarlo de recipiente.', '250 mL de jugo'),
    R('Expandirse', 'Es ocupar un espacio mayor, algo que los gases hacen hasta llenar el recipiente.', 'el gas de una pieza')]},
 '2': {'temas': [
  T('Los seis cambios de estado',
    m('esquema', items=[
      {'nombre': 'Nombres de los cambios', 'cols': ['Cambio', 'De', 'A'], 'filas': [['Fusión', 'sólido', 'líquido'], ['Solidificación', 'líquido', 'sólido'], ['Vaporización', 'líquido', 'gas'], ['Condensación', 'gas', 'líquido'], ['Sublimación', 'sólido', 'gas'], ['Sublimación inversa', 'gas', 'sólido']], 'inicio': 'Cada cambio tiene un <b>punto de partida</b> y uno de llegada.', 'cierre': 'Van en parejas de ida y vuelta.'}]),
    m('unir_x', consigna='Uní cada situación con el cambio de estado.', items=[
      {'pares': [['Un helado se derrite', 'fusión'], ['Se forman cubitos en el congelador', 'solidificación'], ['Se empaña un vaso muy frío', 'condensación'], ['El hielo seco se vuelve gas sin mojar', 'sublimación']]}]),
    ('Cambio de estado', 'Es el paso de una sustancia de un estado a otro sin que deje de ser la misma sustancia.'),
    'El agua líquida, el hielo y el vapor de agua están formados por las mismas partículas. Lo que cambia es la manera en que se ordenan y se mueven. Por eso se trata de una transformación física y, al invertir las condiciones, se puede volver al estado anterior.',
    ['La sustancia es la misma.', 'Cambia la organización.']),
  T('El papel del calor',
    m('transformar', rotulo='Calentar', items=[
      {'nombre': 'Un trozo de manteca al fuego', 'antes': 'La manteca sólida recibe calor en una sartén.', 'pasos': [
        {'v': 'Sus partículas {{vibran más}}.', 'txt': 'Reciben energía.'},
        {'v': 'Logran {{vencer en parte las fuerzas}} que las mantenían fijas.', 'txt': 'Dejan sus posiciones.'},
        {'v': 'Empiezan a {{deslizarse}}: la manteca está líquida.', 'txt': 'Ocurrió el paso de sólido a líquido.'}], 'cierre': 'Al enfriarse ocurre el camino inverso.'}]),
    m('completar_x', consigna='Completá con lo que ocurre al entregar o quitar calor.', items=[
      {'texto': 'Al entregar calor, las partículas suelen moverse [[más/menos]] rápido y pueden ocurrir la fusión o la [[vaporización/condensación/solidificación]].'},
      {'texto': 'Al quitar calor, las partículas se mueven [[más despacio/más rápido]] y pueden ocurrir la condensación o la [[solidificación/fusión/vaporización]].'}]),
    ('Calor en los cambios de estado', 'Es la energía que se entrega o se quita a una sustancia y que permite que sus partículas cambien de organización.'),
    'La fusión, la vaporización y la sublimación necesitan recibir energía. La solidificación, la condensación y la sublimación inversa ocurren cuando la sustancia la entrega a su alrededor. El modelo explica ambos sentidos con el movimiento y las fuerzas de atracción.',
    ['Algunos cambios reciben energía.', 'Otros la entregan.']),
  T('Evaporación, ebullición y sublimación',
    m('marcar', rotulo='Observaciones', items=[
      {'nombre': 'En la casa de Lía', 'texto': '{{La ropa tendida se seca en un día fresco.|<b>Evaporación</b>: ocurre en la superficie y sin hervir.}} {{El agua de la olla burbujea en todo su interior.|<b>Ebullición</b>: ocurre en todo el líquido a cierta temperatura.}} {{Una bolita de naftalina se hace cada vez más chica sin mojar nada.|<b>Sublimación</b>: pasa de sólido a gas.}}', 'cierre': 'Hay distintas maneras de llegar al estado gaseoso.'}]),
    m('clasificar_x', consigna='¿Es evaporación o ebullición?', cajas=['Evaporación', 'Ebullición'], cuantos=6, items=[
      ['Ocurre solo en la superficie', 0], ['Puede pasar a cualquier temperatura del líquido', 0], ['Un charco desaparece de a poco', 0], ['Ocurre en todo el líquido', 1], ['Necesita llegar a una temperatura determinada', 1], ['Se forman burbujas desde el interior', 1]]),
    ('Vaporización', 'Es el paso de líquido a gas, que puede darse lentamente por evaporación o rápidamente por ebullición.'),
    'En la evaporación escapan de la superficie algunas partículas que tienen suficiente energía, y sucede incluso en días frescos. La ebullición requiere alcanzar una temperatura característica, que para el agua al nivel del mar es de cien grados, y forma burbujas de vapor en todo el líquido.',
    ['Evaporación: en la superficie.', 'Ebullición: en todo el líquido.'])],
  'recuerda': [
    R('Fusión', 'Es el paso del estado sólido al líquido que ocurre cuando la sustancia recibe calor.', 'hielo que se derrite'),
    R('Condensación', 'Es el paso del estado gaseoso al líquido que ocurre cuando el gas entrega calor.', 'espejo empañado'),
    R('Sublimación', 'Es el paso directo del estado sólido al gaseoso sin convertirse antes en líquido.', 'el hielo seco'),
    R('Punto de ebullición', 'Es la temperatura a la que un líquido hierve para una presión determinada del ambiente.', 'agua: 100 °C')]},
 '3': {'temas': [
  T('Qué es la presión de un gas',
    m('capas', items=[
      {'nombre': 'Dentro de una pelota', 'texto': 'En la pelota hay {{muchísimas partículas de aire|gas|Están <b>en movimiento</b>.}} que {{chocan contra la pared interior|choques|Cada choque <b>empuja un poco</b>.}}, y {{la suma de esos empujes sobre cada porción de pared|presión|Eso es la <b>presión</b>.}} mantiene {{la pelota firme|efecto|Con poca presión se siente <b>blanda</b>.}}.', 'cierre': 'La presión de un gas nace de los choques de sus partículas.'}]),
    m('elegir_x', consigna='Elegí la explicación con el modelo.', items=[
      {'cons': 'Al inflar una rueda se le agrega aire y queda más dura.', 'ops': ['Hay más partículas y más choques contra las paredes', 'Las partículas de aire se vuelven sólidas', 'El aire deja de moverse'], 'ayuda': 'Pensá cuántas chocan.'},
      {'cons': 'Una pelota pinchada pierde aire y queda blanda.', 'ops': ['Quedan menos partículas chocando adentro', 'Las partículas se hacen gigantes', 'La presión aumenta mucho'], 'ayuda': 'Se escapa gas.'}]),
    ('Presión de un gas', 'Es la fuerza que ejercen sus partículas al chocar contra las paredes del recipiente, repartida sobre la superficie.'),
    'Los choques ocurren en todas las direcciones, y por eso un globo se infla de manera pareja hacia todos lados. La presión aumenta si las partículas golpean más veces en cada segundo o si lo hacen con mayor fuerza, y disminuye cuando pasa lo contrario.',
    ['Más choques: más presión.', 'Empuja en todas las direcciones.']),
  T('Presión y volumen',
    m('gases', ley='boyle'),
    m('completar_x', consigna='Aplicá la relación entre presión y volumen con la temperatura fija.', items=[
      {'texto': 'Un gas ocupa 8 L a 1 atm. A 2 atm ocupa [[4/16/8]] L y a 4 atm ocupa [[2/32/4]] L.'},
      {'texto': 'Un gas ocupa 3 L a 4 atm. Si la presión baja a 2 atm, ocupa [[6/1,5/3]] L; a 1 atm ocupa [[12/0,75/4]] L.'}]),
    ('Ley de Boyle', 'Establece que, a temperatura constante, la presión de una cantidad fija de gas y su volumen son inversamente proporcionales.'),
    'Si el recipiente se achica, las mismas partículas tienen menos lugar y alcanzan las paredes con mayor frecuencia. Al duplicar la presión, el volumen queda en la mitad. En todos esos estados, el producto entre la presión y el volumen da el mismo número.',
    ['Menos volumen: más presión.', 'P × V se mantiene igual.']),
  T('Presión y temperatura',
    m('transformar', rotulo='Calentar un envase', items=[
      {'nombre': 'Un recipiente rígido y cerrado', 'antes': 'Un envase rígido con aire adentro queda al sol.', 'pasos': [
        {'v': 'Sube la {{temperatura}} del aire.', 'txt': 'El recipiente no cambia de tamaño.'},
        {'v': 'Las partículas se mueven {{más rápido}}.', 'txt': 'Tienen más energía.'},
        {'v': 'Chocan {{más seguido y con más fuerza}}.', 'txt': 'Golpean más las paredes.'},
        {'v': 'La presión {{aumenta}}.', 'txt': 'Puede llegar a romper el envase.'}], 'cierre': 'Por eso no hay que calentar envases cerrados.'}]),
    m('ordenar_x', consigna='Ordená lo que pasa al calentar un gas en un recipiente rígido.', items=[
      {'lista': ['El gas recibe calor', 'Sus partículas se mueven más rápido', 'Los choques contra las paredes son más intensos y frecuentes', 'La presión aumenta']}]),
    ('Presión y temperatura', 'En un recipiente de volumen fijo, la presión de un gas aumenta cuando sube su temperatura y baja cuando se enfría.'),
    'Los envases de aerosol advierten que no se los acerque al calor ni se los perfore. En una olla a presión el vapor queda retenido hasta cierto límite, la presión crece y el agua hierve a una temperatura más alta que la habitual, así los alimentos se cocinan antes.',
    ['Volumen fijo.', 'Nunca calentar envases cerrados.'])],
  'recuerda': [
    R('Choque', 'Es el golpe de una partícula contra la pared del recipiente que contiene al gas.', 'millones por instante'),
    R('Atmósfera', 'Es una unidad de presión parecida a la que ejerce el aire al nivel del mar.', '1 atm'),
    R('Inversamente proporcionales', 'Son dos magnitudes en las que al duplicarse una, la otra se reduce a la mitad.', 'presión y volumen'),
    R('Volumen constante', 'Es la condición en la que el recipiente no cambia el espacio que ocupa el gas.', 'un envase rígido')]},
 '4': {'temas': [
  T('Armar una curva de calentamiento',
    m('grafico', items=[
      {'nombre': 'Calentamiento de hielo', 'x': 'tiempo (min)', 'y': 'temperatura (°C)', 'series': [{'n': 'agua', 'pts': [[0, 0], [2, 0], [4, 50], [6, 100], [8, 100], [10, 115]]}], 'marcas': [], 'cierre': 'Hay dos tramos horizontales: uno a 0 °C, la fusión, y otro a 100 °C, la ebullición.'}]),
    m('grafico_x', items=[
      {'nombre': 'Otra sustancia', 'x': 'tiempo (min)', 'y': 'temperatura (°C)', 'series': [{'n': 'sustancia X', 'pts': [[0, 20], [2, 40], [4, 40], [6, 65], [8, 90], [10, 90], [12, 105]]}], 'marcas': [], 'cierre': 'Funde a 40 °C y hierve a 90 °C.'}]),
    ('Curva de calentamiento', 'Es el gráfico que muestra cómo cambia la temperatura de una sustancia a medida que pasa el tiempo y recibe calor.'),
    'Para construirla se calienta de manera pareja, se lee el termómetro a intervalos iguales y se anota cada dato en una tabla. El tiempo se ubica en el eje horizontal y la temperatura en el vertical. Los experimentos con calor los realiza o supervisa una persona adulta.',
    ['Tiempo en el eje horizontal.', 'Lecturas a intervalos iguales.']),
  T('El misterio de las mesetas',
    m('marcar', rotulo='Ideas sobre la meseta', items=[
      {'nombre': 'Mientras el hielo se funde', 'texto': '{{La fuente sigue entregando calor.|<b>Correcto</b>: la energía no deja de entrar.}} {{La temperatura se queda en 0 °C mientras hay hielo y agua.|<b>Correcto</b>: esa es la meseta.}} {{La energía se usa para vencer fuerzas entre partículas.|<b>Correcto</b>: así pasan de sólido a líquido.}} {{Como el termómetro no sube, no entra energía.|<b>Error</b>: entra, pero no acelera más a las partículas en ese tramo.}}', 'cierre': 'En la meseta el calor se usa para cambiar de estado.'}]),
    m('elegir_x', consigna='Elegí la explicación correcta de cada tramo.', items=[
      {'cons': 'El agua hierve, el fuego sigue prendido y el termómetro marca siempre lo mismo.', 'ops': ['La energía se usa para pasar de líquido a gas', 'El fuego ya no entrega energía', 'El agua dejó de tener partículas'], 'ayuda': 'Está cambiando de estado.'},
      {'cons': 'Ya no queda hielo y el agua líquida sigue recibiendo calor.', 'ops': ['La temperatura vuelve a subir', 'La temperatura baja a cero para siempre', 'El agua se vuelve sólida'], 'ayuda': 'Terminó la fusión.'}]),
    ('Calor latente', 'Es la energía que una sustancia recibe o entrega mientras cambia de estado sin que varíe su temperatura.'),
    'La palabra latente significa escondido, porque el termómetro no la delata. Para una sustancia pura, y a una presión fija, la temperatura permanece constante durante todo el cambio. Cuando termina la transformación, la energía vuelve a hacer que las partículas se muevan más rápido.',
    ['La temperatura no sube.', 'Hay dos estados juntos.']),
  T('Interpretar una curva',
    m('esquema', items=[
      {'nombre': 'Cómo leer cada parte', 'cols': ['Si ves…', 'Significa…'], 'filas': [['tramo inclinado hacia arriba', 'un estado que se calienta'], ['primera meseta', 'fusión'], ['segunda meseta', 'ebullición'], ['altura de una meseta', 'temperatura del cambio']], 'inicio': 'En una curva de calentamiento miramos <b>la forma de cada tramo</b>.', 'cierre': 'La curva cuenta qué le pasa a la sustancia a lo largo del tiempo.'}]),
    m('ordenar_x', consigna='Ordená los tramos al calentar hielo muy frío hasta obtener vapor.', items=[
      {'lista': ['El hielo sube de temperatura', 'Se funde en una meseta', 'El agua líquida sube de temperatura', 'Hierve en otra meseta', 'El vapor sube de temperatura']}]),
    ('Punto de fusión', 'Es la temperatura a la que una sustancia pura pasa de sólido a líquido para una presión determinada.'),
    'Como el punto de fusión y el de ebullición son propios de cada sustancia pura, las mesetas sirven como pistas para identificarla. El tiempo que dura cada una puede cambiar según cuánta materia haya y cuán intensa sea la fuente de calor.',
    ['Sirven para identificar.', 'La duración puede variar.'])],
  'recuerda': [
    R('Meseta', 'Es el tramo horizontal de la curva en el que ocurre un cambio de estado.', 'hielo y agua juntos'),
    R('Tramo inclinado', 'Es la parte de la curva en la que la sustancia aumenta su temperatura.', 'agua de 20 a 60 °C'),
    R('Termómetro', 'Es el instrumento que se utiliza para medir la temperatura de la sustancia estudiada.', 'una lectura por minuto'),
    R('Sustancia pura', 'Es la materia formada por una sola sustancia, con puntos de cambio de estado característicos.', 'agua destilada')]},
}

A10 = {
 '1': [
  CLA('Relacioná cada descripción de las partículas con su estado.', ['Sólido', 'Líquido', 'Gas'], [('Vibran en posiciones casi fijas', 'Sólido'), ('Se deslizan pero siguen muy juntas', 'Líquido'), ('Se mueven libres y muy separadas', 'Gas'), ('Se atraen tan fuerte que mantienen la forma', 'Sólido')], 'Mirá orden, movimiento y fuerzas.'),
  MC('Fede dice que en un bloque de hielo las partículas están totalmente quietas. ¿Cómo se corrige?', ['Vibran en su lugar: nunca están del todo inmóviles en el modelo', 'Tiene razón: en un sólido no hay movimiento', 'En el hielo no hay partículas'], 'Vibran en su lugar: nunca están del todo inmóviles en el modelo', 'El movimiento no se detiene.', 'error'),
  MS('Pasás 200 mL de leche de un jarro a una botella. Elegí las DOS cosas que ocurren.', ['Cambia su forma', 'Conserva su volumen', 'Se convierte en gas', 'Pasa a tener forma propia'], ['Cambia su forma', 'Conserva su volumen'], 'Es un líquido.', 'analizar'),
  KW('¿Por qué se puede comprimir el aire de un inflador tapado? Explicá con las partículas.', 'Hablá del espacio entre ellas.', [['espacio', 'separad', 'lejos', 'distancia'], ['juntar', 'junt', 'acerc', 'achic', 'reduc', 'menos', 'mucho']], 2, 'Hay mucho espacio entre las partículas y se pueden acercar.', 'analizar')],
 '2': [
  UNI('Uní cada situación cotidiana con su cambio.', [('Una vela encendida ablanda su cera hasta que chorrea', 'fusión'), ('La cera que chorreó se endurece', 'solidificación'), ('Aparecen gotas en la tapa de una olla', 'condensación'), ('Se seca un piso mojado', 'vaporización')], 'Pensá estado inicial y final.', 'aplicar'),
  LIN('Un apunte tiene dos errores. Tocalos.', ['En la fusión una sustancia pasa de sólido a líquido.', 'La evaporación ocurre solamente a 100 °C.', 'La condensación va de gas a líquido.', 'Al derretirse, el hielo se convierte en otra sustancia.'], [1, 3], 'Se evapora a distintas temperaturas y sigue siendo agua.'),
  FB('El paso directo de gas a sólido, sin pasar por líquido, se llama sublimación ___.', [['inversa']], 'Es la vuelta de la sublimación.', 'aplicar'),
  TF('Cuando un gas se condensa, entrega energía a su alrededor y sus partículas quedan más juntas.', 'Verdadero', 'Pierden energía y se acercan.', 'analizar')],
 '3': [
  NUM('Con la temperatura fija, un gas ocupa 10 L a 2 atm. ¿Cuántos litros ocupa a 4 atm?', 5, 'Al duplicar la presión, el volumen va a la mitad.'),
  ORD('Ordená lo que sucede al empujar el émbolo de una jeringa tapada.', ['Se reduce el volumen', 'Las partículas chocan más seguido con las paredes', 'Aumenta la presión'], 'Menos lugar, más choques.', 'analizar'),
  CLA('¿Cada cambio aumenta o disminuye la presión de un gas encerrado?', ['La aumenta', 'La disminuye'], [('Agregar más aire a una rueda', 'La aumenta'), ('Dejar escapar parte del gas', 'La disminuye'), ('Calentar un envase rígido cerrado', 'La aumenta'), ('Enfriar un envase rígido cerrado', 'La disminuye')], 'Pensá en los choques.'),
  MC('Alguien quiere poner un aerosol vacío cerca de una estufa porque «ya no tiene nada». ¿Qué le advertís?', ['Puede quedar gas y, al calentarse, la presión sube y puede explotar', 'No pasa nada, porque la presión baja con el calor', 'El envase se enfría y se achica sin riesgo'], 'Puede quedar gas y, al calentarse, la presión sube y puede explotar', 'Nunca hay que calentarlo.', 'aplicar')],
 '4': [
  NUM('En una curva, la primera meseta de una sustancia pura está en 55 °C y la segunda en 180 °C. ¿Cuál es su punto de fusión en °C?', 55, 'La primera meseta es la fusión.'),
  MS('Durante la meseta de ebullición de un líquido puro, elegí las DOS afirmaciones correctas.', ['Sigue entrando energía', 'Coexisten líquido y gas', 'La temperatura sube sin parar', 'Ya no queda nada de líquido'], ['Sigue entrando energía', 'Coexisten líquido y gas'], 'Es un cambio de estado.', 'analizar'),
  CLA('¿Cada tramo de una curva es inclinado o es una meseta?', ['Tramo inclinado', 'Meseta'], [('Agua líquida que pasa de 10 a 70 °C', 'Tramo inclinado'), ('Hielo y agua a 0 °C', 'Meseta'), ('Vapor que sube de 105 a 120 °C', 'Tramo inclinado'), ('Agua hirviendo con vapor a 100 °C', 'Meseta')], 'Mirá si cambia la temperatura.'),
  KW('Mientras se derrite el hielo, la hornalla sigue encendida y el termómetro no sube. ¿En qué se usa la energía?', 'Hablá de las fuerzas o del cambio de estado.', [['fuerza', 'union', 'unión', 'cambio de estado', 'fusion', 'fusión', 'derret', 'separ']], 1, 'En vencer fuerzas entre partículas para cambiar de estado.', 'analizar')],
 '5': [
  ODD('Tres cambios necesitan recibir energía y uno la entrega. ¿Cuál es el intruso?', ['Condensación', 'Fusión', 'Vaporización', 'Sublimación'], 'Condensación', 'Va de gas a líquido.', 'analizar'),
  UNI('Repaso: uní cada pista con su concepto.', [('Choques contra las paredes', 'presión'), ('Tramo horizontal de la curva', 'meseta'), ('De sólido a gas', 'sublimación'), ('Partículas que vibran en su lugar', 'sólido')], 'Son temas de toda la misión.'),
  NUM('A temperatura constante, un gas ocupa 12 L a 1 atm. ¿Qué volumen en litros ocupa a 3 atm?', 4, '12 dividido 3.'),
  KW('Dentro de un frasco un perfume se evapora y se esparce. ¿Qué idea del modelo explica que llegue a todos lados?', 'Nombrá qué hacen las partículas.', [['muev', 'movimiento', 'desplaz', 'viajan', 'libres']], 1, 'Las partículas del gas se mueven libremente.', 'analizar')],
}

E10 = [
 [1, MC('Una muestra no tiene forma propia, ocupa todo el recipiente y se comprime con facilidad. ¿En qué estado está?', ['Gas', 'Líquido', 'Sólido'], 'Gas', 'Las partículas están muy separadas.')],
 [1, TF('Según el modelo, al aumentar la temperatura las partículas se mueven en general más rápido.', 'Verdadero', 'Tienen más energía.', 'recordar')],
 [1, UNI('Uní cada estado con el orden de sus partículas.', [('Sólido', 'muy ordenadas'), ('Líquido', 'juntas y poco ordenadas'), ('Gas', 'muy separadas y desordenadas')], 'Compará los tres.')],
 [2, MC('En una mañana fría aparecen gotitas sobre el vidrio. ¿Qué cambio de estado ocurrió?', ['Condensación', 'Fusión', 'Sublimación'], 'Condensación', 'El vapor pasa a líquido.')],
 [2, FB('El paso del estado sólido al líquido se llama ___.', [['fusión', 'fusion']], 'Como el hielo que se derrite.')],
 [2, CLA('Clasificá cada característica.', ['Evaporación', 'Ebullición'], [('Sucede en la superficie', 'Evaporación'), ('Sucede en todo el líquido', 'Ebullición'), ('Puede darse en un día fresco', 'Evaporación'), ('Se ven burbujas formándose adentro', 'Ebullición')], 'Dos formas de vaporizar.', 'analizar')],
 [3, NUM('Un gas ocupa 18 L a 1 atm. Sin cambiar la temperatura, ¿cuántos litros ocupa a 2 atm?', 9, 'La mitad.')],
 [3, MC('¿Por qué sube la presión al calentar un gas en un recipiente rígido?', ['Porque las partículas chocan con más fuerza y más seguido', 'Porque aparecen partículas nuevas', 'Porque el recipiente se hace más grande'], 'Porque las partículas chocan con más fuerza y más seguido', 'Se mueven más rápido.')],
 [3, KW('Inflás una pelota agregando aire. Explicá por qué queda más dura.', 'Relacioná partículas y choques.', [['particula', 'partícula', 'aire'], ['choqu', 'presion', 'presión']], 2, 'Hay más partículas chocando y sube la presión.', 'analizar')],
 [4, MC('En una curva de calentamiento aparece un tramo horizontal. ¿Qué indica en una sustancia pura?', ['Un cambio de estado', 'Que se apagó la fuente de calor', 'Que la sustancia desapareció'], 'Un cambio de estado', 'La temperatura se mantiene.')],
 [4, ORD('Ordená lo que se observa al calentar hielo a 0 °C.', ['El hielo se funde a 0 °C', 'El agua líquida se calienta', 'El agua hierve a 100 °C', 'Queda vapor que puede seguir calentándose'], 'Siempre hacia temperaturas mayores.')],
 [4, FB('La energía que se usa en un cambio de estado sin que suba la temperatura se llama calor ___.', [['latente']], 'No lo delata el termómetro.')],
 [4, MS('Una sustancia pura tiene mesetas a 30 °C y a 120 °C al calentarse. Elegí las DOS conclusiones.', ['Funde a 30 °C', 'Hierve a 120 °C', 'A 80 °C es sólida', 'A 150 °C es líquida'], ['Funde a 30 °C', 'Hierve a 120 °C'], 'La primera meseta es fusión.')],
]

CARP = {
 9: {
  '1': [('Una laguna recibe tantos fertilizantes que se llena de algas y los peces mueren. ¿Cómo se llama ese proceso?', ['eutrofizacion', 'eutrofización', 'la eutrofización'], 'Eutrofización.', 'aplicar'),
        ('Los óxidos de azufre de una industria se mezclan con el agua de las nubes. ¿Qué tipo de lluvia pueden formar?', ['acida', 'ácida', 'lluvia ácida', 'lluvia acida'], 'Lluvia ácida.', 'aplicar'),
        ('Un equipo mide cuánto enturbian el agua de un río las partículas suspendidas. ¿Qué indicador está midiendo?', ['turbidez', 'la turbidez'], 'La turbidez.', 'aplicar'),
        ('Un compañero afirma que en una laguna llena de algas en descomposición sobra oxígeno. ¿Qué pasa en realidad con el oxígeno: sube o baja?', ['baja', 'disminuye'], 'Baja.', 'error')],
  '2': [('En un humedal viven muchas especies, con diferencias genéticas, en varios ambientes. ¿Qué palabra nombra toda esa variedad?', ['biodiversidad', 'la biodiversidad'], 'Biodiversidad.', 'aplicar'),
        ('Un pez traído de otro continente se multiplica y desplaza a los peces del lugar. ¿Qué clase de especie es?', ['invasora', 'especie invasora', 'exotica invasora', 'exótica invasora'], 'Invasora.', 'aplicar'),
        ('Muere el último ejemplar que quedaba de una especie de rana. ¿Cómo se llama lo que ocurrió con la especie?', ['extincion', 'extinción', 'se extinguió', 'se extinguio'], 'Su extinción.', 'aplicar'),
        ('Un compañero dice que si desaparecen las abejas los frutales van a dar más frutos. ¿Qué proceso de las flores se vería perjudicado?', ['polinizacion', 'polinización', 'la polinización'], 'La polinización.', 'error')],
  '3': [('Un auto emite 0,2 kg de CO₂ por kilómetro. ¿Cuántos kg emite en un recorrido de 60 km? Respondé el número.', ['12', '12 kg'], '12 kg.', 'aplicar'),
        ('Un viaje en auto emite 18 kg de CO₂ y lo comparten 3 personas. ¿Cuántos kg le tocan a cada una?', ['6', '6 kg'], '6 kg.', 'aplicar'),
        ('Se calcula una huella multiplicando los kilómetros recorridos por un número que indica la emisión por kilómetro. ¿Cómo se llama ese número?', ['factor de emision', 'factor de emisión', 'el factor de emisión'], 'Factor de emisión.', 'aplicar'),
        ('Un compañero quiere ir en auto a dos cuadras para reducir su huella. ¿Qué forma de ir casi no emite?', ['caminando', 'caminar', 'a pie', 'en bicicleta', 'en bici', 'bicicleta'], 'Caminando o en bicicleta.', 'error')],
  '4': [('Una escuela pone un bebedero para que se usen menos botellas descartables. ¿Cuál de las tres R está aplicando primero?', ['reducir', 'reduce'], 'Reducir.', 'analizar'),
        ('Una familia usa los frascos vacíos de mermelada como vasos. ¿Cuál de las tres R está aplicando?', ['reutilizar', 'reutiliza'], 'Reutilizar.', 'aplicar'),
        ('Un parque instala molinos que producen electricidad con el viento. ¿Cómo se llama ese tipo de energía?', ['eolica', 'eólica', 'energía eólica', 'energia eolica'], 'Eólica.', 'aplicar'),
        ('Un compañero incluye al carbón entre las energías renovables. ¿Qué tipo de combustible es en realidad el carbón?', ['fosil', 'fósil', 'combustible fósil', 'combustible fosil'], 'Fósil.', 'error')]},
 10: {
  '1': [('Una muestra mantiene su propia forma y sus partículas solo vibran en su lugar. ¿En qué estado está?', ['solido', 'sólido', 'estado sólido', 'estado solido'], 'Sólido.', 'aplicar'),
        ('El jugo pasa de una jarra a un vaso: cambia de forma pero conserva el volumen. ¿En qué estado está?', ['liquido', 'líquido', 'estado líquido', 'estado liquido'], 'Líquido.', 'aplicar'),
        ('El aire de una jeringa tapada se comprime mucho. ¿Qué hay entre sus partículas que permite acercarlas?', ['espacio', 'espacios', 'espacio vacio', 'espacio vacío', 'mucho espacio'], 'Mucho espacio vacío.', 'analizar'),
        ('Un compañero dice que al calentar agua sus partículas se mueven más lento. ¿Cómo se mueven en realidad?', ['mas rapido', 'más rápido', 'rapido', 'rápido'], 'Más rápido.', 'error')],
  '2': [('Un cubito de hielo queda sobre un plato y se transforma en agua. ¿Cómo se llama ese cambio de estado?', ['fusion', 'fusión', 'la fusión'], 'Fusión.', 'aplicar'),
        ('El vapor de la ducha toca un espejo frío y forma gotitas. ¿Cómo se llama ese cambio de estado?', ['condensacion', 'condensación', 'la condensación'], 'Condensación.', 'aplicar'),
        ('Un trozo de hielo seco desaparece como gas sin formar líquido. ¿Cómo se llama ese cambio?', ['sublimacion', 'sublimación', 'la sublimación'], 'Sublimación.', 'aplicar'),
        ('Un compañero llama ebullición al secado lento de una toalla al aire. ¿Cuál es el nombre correcto?', ['evaporacion', 'evaporación', 'la evaporación'], 'Evaporación.', 'error')],
  '3': [('Con temperatura constante, un gas ocupa 6 L a 1 atm. ¿Cuántos litros ocupa a 2 atm? Respondé el número.', ['3', '3 l', '3 litros'], '3 L.', 'aplicar'),
        ('Las partículas de un gas golpean las paredes de un globo y lo mantienen inflado. ¿Qué magnitud producen esos choques?', ['presion', 'presión', 'la presión'], 'La presión.', 'aplicar'),
        ('Un envase rígido y cerrado con gas se calienta al sol. ¿Qué le pasa a la presión de adentro: sube o baja?', ['sube', 'aumenta'], 'Sube.', 'analizar'),
        ('Un compañero afirma que al reducir el volumen de un gas a igual temperatura la presión disminuye. ¿Qué hace en realidad la presión?', ['aumenta', 'sube'], 'Aumenta.', 'error')],
  '4': [('El termómetro de una olla se queda en 100 °C mientras el agua hierve. ¿Cómo se llama ese tramo horizontal en el gráfico?', ['meseta', 'una meseta', 'la meseta'], 'Meseta.', 'aplicar'),
        ('Una sustancia pura se derrite siempre a 45 °C en el laboratorio. ¿Qué nombre recibe esa temperatura?', ['punto de fusion', 'punto de fusión', 'el punto de fusión'], 'Punto de fusión.', 'aplicar'),
        ('Mientras hay hielo y agua juntos, el calor que entra no sube la temperatura. ¿Cómo se llama ese calor?', ['latente', 'calor latente'], 'Calor latente.', 'aplicar'),
        ('Un compañero puso la temperatura en el eje horizontal de una curva de calentamiento. ¿Qué magnitud tenía que ir en ese eje?', ['tiempo', 'el tiempo'], 'El tiempo.', 'error')]},
}

def mezclar_pregunta(q):
    """Opciones, clasificar, ordenar y el intruso se guardan mezclados (siempre igual)."""
    az = random.Random(q['p'])
    def mez(lista, vale):
        l = list(lista)
        for _ in range(200):
            az.shuffle(l)
            if vale(l): break
        return l
    t = q['t']
    if t == 'multi_select':
        c = set(q['r']['correctas']); q['o'] = mez(q['o'], lambda l: set(l[:len(c)]) != c)
    elif t == 'odd_one_out':
        q['o'] = mez(q['o'], lambda l: l[0] != q['r']['correcta'])
    elif t == 'classify':
        cat = q['r']['categorias']
        def vale(l):
            seq = [cat[x] for x in l]
            return sum(a != b for a, b in zip(seq, seq[1:])) >= min(len(set(seq)), len(seq) - 1)
        q['o']['elementos'] = mez(q['o']['elementos'], vale)
    elif t == 'ordering':
        o = q['r']['orden']; n = len(o)
        malas = [o[i:] + o[:i] for i in range(n)] + [o[::-1]]
        q['o'] = mez(o, lambda l: l not in malas)

def ajustar(L, A, E, C):
    def f(M):
        for q in [q for v in A.values() for q in v] + [q for _, q in E]: mezclar_pregunta(q)
        M['act'] = A
        M['examen'] = E
        M['actualizar_preguntas'] = True
        for k in L: M['niveles'][k]['leccion'] = L[k]
        for k, v in C.items():
            N = M['niveles'][k]
            if N.get('leccion_carpeta_vieja'):  # 29/11/2026: la carpeta vigente es la del JSON (editada por Gabriel); no se pisa
                N['carpeta'] = [x[0] for x in v]; N['respuestas_carpeta'] = [x[1] for x in v]
                N['soluciones']['carpeta'] = [x[2] for x in v]; N['carpeta_nivel'] = [x[3] for x in v]
    return f

TOD = {9: (L9, A9, E9), 10: (L10, A10, E10)}
for n in ([int(x) for x in sys.argv[1:]] or [9, 10]):
    L, A, E = TOD[n]
    print('=== MISIÓN', n)
    guardar(os.path.join(RAIZ, f'contenido/naturales-1/mision-{n}/mision-{n}.json'), ajustes=ajustar(L, A, E, CARP[n]))
