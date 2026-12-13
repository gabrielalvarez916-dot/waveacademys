# -*- coding: utf-8 -*-
"""Bienestar I · Misión 1: El ambiente como sistema complejo. Uso: python3 tools/interactiva/rehacer/bie1_1.py"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from bie_comun import *

def par(motor, caso): return m(motor, caso=caso), m(motor + '_x', caso=caso)
def TT(titulo, motor, caso, d, pa, li): ej, x = par(motor, caso); return T(titulo, ej, x, d, pa, li)

ARROYO = {'fondo': 'arroyo', 'nombre': 'este arroyo', 'natural': [['🌳', 'Sauces', 40, 140], ['🐟', 'Peces', 140, 200], ['🦆', 'Patos', 266, 190], ['⛰️', 'Lomas', 236, 80]],
  'social': [['🏠', 'Casas', 112, 130], ['🌉', 'Puente', 205, 184], ['🏭', 'Taller', 318, 136], ['🥕', 'Huerta', 180, 132]],
  'lazos': [[1, 2, 'El taller vuelca agua usada al arroyo y los peces reciben esa carga.'], [0, 0, 'Los sauces dan sombra a las casas y las raíces sujetan la orilla donde están.'], [2, 1, 'Desde el puente la gente alimenta a los patos, y eso cambia su comportamiento.']]}
CONCEPTOS = {'titulo': '¿Naturaleza o ambiente?', 'cols': [['🌿', 'Naturaleza'], ['🧩', 'Ambiente']], 'cartas': [
  ['🌋', 'La lava que formó una meseta millones de años atrás', 0, 'No intervino ninguna persona: se describe como proceso natural.'],
  ['🚰', 'El agua del río que un pueblo potabiliza para tomar', 1, 'Hay un recurso natural y una sociedad que lo usa y lo transforma.'],
  ['🐧', 'La muda de plumas de un pingüino', 0, 'Es un proceso propio del animal, sin decisiones humanas de por medio.'],
  ['🌾', 'Un campo donde antes había pastizal y hoy se siembra', 1, 'El suelo es natural, pero el cultivo responde a decisiones sociales.'],
  ['🏖️', 'Una playa con muelle, paradores y dunas', 1, 'Conviven procesos del mar con obras, usos y reglas.']]}
PLAZA = {'titulo': 'La plaza de una ciudad', 'fondo': 'barrio', 'puntos': [
  ['🌳', 'Árboles', 46, 140, 'Algo vivo que alguien decidió plantar ahí.', 'Son seres vivos, y su ubicación la definió un plan de la ciudad.'],
  ['⛲', 'Fuente', 140, 160, 'Una obra que hace circular un recurso natural.', 'El agua es natural; las cañerías y el gasto son decisiones sociales.'],
  ['🗑️', 'Cestos', 226, 164, 'Muestra cómo se organiza lo que se descarta.', 'Sin recolección, los residuos terminan en el suelo y en los desagües.'],
  ['🚌', 'Parada', 310, 196, 'Define cómo llega la gente hasta acá.', 'El transporte influye en el aire y en quiénes pueden usar la plaza.'],
  ['🐦', 'Gorriones', 100, 62, 'Fauna que aprendió a vivir entre edificios.', 'Encuentran alimento y refugio en un lugar construido por personas.']]}
HUMEDAL = {'titulo': 'Se rellena un humedal para construir', 'nodos': [['🚜', 'Relleno del humedal'], ['💧', 'Agua que se absorbe'], ['🌊', 'Inundaciones'], ['🏚️', 'Daños en casas'], ['🧱', 'Obras de defensa'], ['🐸', 'Animales del lugar']],
  'lazos': [[0, 1, 'baja', 'El suelo tapado ya no funciona como esponja y absorbe menos agua.'], [1, 2, 'sube', 'El agua que no se absorbe corre por las calles y las inundaciones aumentan.'], [2, 3, 'sube', 'Con más inundaciones crecen los daños en las viviendas cercanas.'], [3, 4, 'sube', 'Los vecinos reclaman y se construyen más terraplenes y paredones.'], [4, 1, 'baja', 'Esas obras tapan todavía más suelo: el problema vuelve a alimentarse.'], [0, 5, 'baja', 'Sin agua ni plantas, ranas, aves e insectos pierden su lugar.']]}
INUNDA = {'titulo': 'Después de una lluvia fuerte', 'fondo': 'barrio', 'puntos': [
  ['🌧️', 'Lluvia', 70, 46, 'Un fenómeno de la atmósfera que dispara el problema.', 'La lluvia es natural, pero sola no explica cuánto se inunda cada barrio.'],
  ['🛣️', 'Asfalto', 180, 164, 'Una superficie que impide que el agua entre al suelo.', 'Cuanto más suelo sellado hay, más agua corre por encima.'],
  ['🕳️', 'Desagüe tapado', 82, 190, 'Una vía de salida que dejó de funcionar.', 'Basura y hojas la obstruyen; limpiarla depende de vecinos y municipio.'],
  ['🏚️', 'Casa baja', 296, 160, 'El lugar donde el daño se siente primero.', 'Quien vive en la parte baja sufre más, y no siempre pudo elegir.']]}
CAUSAS = {'titulo': '¿De dónde viene cada causa?', 'cols': [['🌿', 'Natural'], ['🏙️', 'Social'], ['🧶', 'Entrelazada']], 'cartas': [
  ['🌡️', 'El giro de la Tierra que produce las estaciones', 0, 'Ocurre con o sin personas: es una causa natural.'],
  ['🏗️', 'Una norma que permite edificar en la costa', 1, 'Es una decisión de una sociedad, escrita y aprobada.'],
  ['🔥', 'Incendio en pasto seco que alguien encendió', 2, 'La sequedad y el viento se combinan con una acción humana.'],
  ['🌪️', 'Médanos que avanzan al sacar la vegetación', 2, 'El viento es natural; quitar las plantas fue una decisión.'],
  ['💸', 'Falta de presupuesto para limpiar canales', 1, 'Depende de cómo se reparte el dinero público.']]}
BOTELLA = {'objeto': 'una botella de plástico', 'escalas': [
  ['vereda', 'barrio', [['🏠', 66, 156, 40], ['🧴', 190, 196, 26], ['🚶', 270, 160, 40]], 'Una botella tirada junto al cordón', 'quien la tiró y quien barre la cuadra'],
  ['arroyo', 'arroyo', [['🌉', 182, 180, 50], ['🧴', 132, 204, 22], ['🛍️', 158, 206, 22], ['🌳', 46, 138, 40], ['🏘️', 304, 138, 38]], 'Residuos amontonados contra un puente tras la lluvia', 'el municipio y las organizaciones del barrio'],
  ['cuenca', 'campo', [['🏘️', 60, 130, 34], ['🏭', 182, 126, 34], ['🏙️', 304, 132, 36], ['🧴', 230, 199, 16]], 'Varias ciudades descargan en el mismo sistema de ríos', 'varias provincias con un acuerdo común'],
  ['océano', 'costa', [['⛵', 70, 130, 36], ['🐢', 180, 186, 36], ['🧴', 252, 172, 13], ['🧴', 282, 196, 10], ['🧴', 138, 208, 9]], 'Fragmentos pequeños de plástico flotando lejos de la costa', 'muchos países mediante tratados internacionales']]}
CUENCA = {'titulo': 'Una cuenca de arriba hacia abajo', 'fondo': 'sierra', 'puntos': [
  ['🏔️', 'Nacientes', 44, 74, 'El sector alto donde empieza el recorrido del agua.', 'Lo que pasa acá arriba llega después a todos los que están más abajo.'],
  ['🌾', 'Chacras', 132, 130, 'Un uso del suelo que toma agua para producir.', 'Si sacan mucha agua, queda menos para quienes están después.'],
  ['🏭', 'Fábrica', 224, 160, 'Devuelve al río un agua distinta de la que tomó.', 'Sin tratamiento, la descarga viaja aguas abajo y afecta a otros.'],
  ['🏘️', 'Pueblo final', 312, 170, 'Recibe todo lo que ocurrió en el camino.', 'Puede tener un problema cuya causa está a muchos kilómetros.']]}
HUMO = {'objeto': 'el humo de una quema', 'escalas': [
  ['patio', 'barrio', [['🏠', 70, 152, 44], ['🔥', 236, 184, 32], ['💨', 222, 138, 34], ['🚶', 130, 170, 34]], 'Ropa tendida con olor y ojos que pican en la casa vecina', 'las personas de la casa y sus vecinos'],
  ['ciudad', 'barrio', [['🏘️', 62, 162, 40], ['🏥', 188, 160, 40], ['🏫', 304, 160, 40], ['💨', 120, 76, 46], ['💨', 228, 92, 34]], 'Más consultas por problemas respiratorios en la guardia', 'el municipio con controles y ordenanzas'],
  ['región', 'campo', [['🔥', 70, 160, 22], ['🔥', 122, 176, 26], ['💨', 100, 116, 30], ['💨', 168, 80, 46], ['💨', 248, 76, 40], ['🏙️', 300, 130, 40]], 'Una nube de humo que cubre ciudades a gran distancia', 'los gobiernos provinciales y el nacional'],
  ['planeta', 'espacio', [['🌍', 180, 120, 110], ['💨', 112, 66, 34], ['💨', 258, 92, 26]], 'Gases que se acumulan en la atmósfera compartida', 'los países reunidos en acuerdos climáticos']]}
BALDIO = {'lugar': 'Un terreno vacío junto a la estación', 'opciones': [['🌳', 'Plaza', 'vecinos y chicos sin espacio verde', 'quien quería alquilar locales'], ['🏬', 'Galería comercial', 'la inversora y quienes buscan empleo', 'quienes perdían el último terreno libre'], ['🅿️', 'Estacionamiento', 'quienes llegan en auto', 'quienes caminan por la zona']],
  'actores': [['👨‍👩‍👧', 'Vecinos', 0, 2, 'Los vecinos piden sombra y juegos; son muchos, pero cada uno influye poco.'], ['💼', 'Inversora', 1, 4, 'Una empresa ofrece construir y pagar la obra: tiene dinero y contactos.'], ['🚗', 'Comerciantes', 2, 1, 'Algunos comerciantes quieren lugar para estacionar y vender más.'], ['🏛️', 'Municipio', 1, 1, 'El municipio se inclina por la obra que le suma ingresos.']]}
QUIEN = {'titulo': '¿Qué está mostrando cada frase?', 'cols': [['🎯', 'Interés'], ['📜', 'Norma'], ['💪', 'Poder']], 'cartas': [
  ['🐄', 'Un productor quiere drenar el bajo para tener más pasto', 0, 'Dice qué busca obtener: es su interés.'],
  ['📘', 'La ordenanza prohíbe construir a menos de treinta metros del agua', 1, 'Es una regla escrita que obliga a todos.'],
  ['📺', 'Una empresa paga publicidad en el único canal local', 2, 'Tiene una capacidad de hacerse oír que otros no tienen.'],
  ['🎣', 'Los pescadores necesitan que el agua siga limpia', 0, 'Expresa lo que les conviene proteger.'],
  ['🖊️', 'El concejo puede aprobar o frenar el proyecto', 2, 'Quien firma la decisión tiene poder formal.']]}
ENTUBAR = {'lugar': 'Un arroyo que pasa por el centro', 'opciones': [['🚇', 'Entubarlo', 'quienes quieren más calle para construir', 'quienes viven aguas abajo'], ['🦆', 'Recuperar la orilla', 'el barrio entero y la fauna', 'quienes querían edificar encima']],
  'actores': [['🏗️', 'Constructoras', 0, 4, 'Las constructoras ganan suelo edificable si el arroyo desaparece.'], ['🏘️', 'Barrio bajo', 1, 2, 'El barrio de abajo teme que el agua baje con más fuerza.'], ['🔬', 'Universidad', 1, 1, 'Un equipo universitario presenta datos sobre el riesgo de inundación.'], ['🏪', 'Centro comercial', 0, 2, 'Los locales del centro quieren más lugar para sus clientes.']]}

L = {
'1': {'temas': [
 TT('Dos capas en un mismo paisaje', 'bio_capas', ARROYO, ('Ambiente', 'El ambiente es el conjunto que forman la naturaleza y la sociedad cuando se relacionan y se transforman mutuamente.'),
    'Separar las dos capas sirve para descubrir qué pone cada una y, sobre todo, dónde se tocan. Un arroyo con casas cerca no es una foto de la naturaleza con adornos: lo que hacen los habitantes modifica el agua, y el agua condiciona cómo viven.', ['Natural: lo que no fabricó nadie.', 'Social: obras, usos y decisiones.', 'Cuidado: ambiente no es sinónimo de campo.']),
 TT('Dos palabras que no dicen lo mismo', 'bio_columnas', CONCEPTOS, ('Naturaleza', 'La naturaleza reúne los seres, materiales y procesos que existen y funcionan sin que las personas los hayan creado.'),
    'Usarlas como si fueran iguales lleva a creer que los problemas ambientales ocurren lejos, en la selva o en el hielo. La pregunta útil es si en el caso intervienen personas que usan, deciden o sufren consecuencias. Si aparecen, ya estamos hablando de ambiente.', ['Naturaleza: sin intervención necesaria.', 'Ambiente: incluye a la sociedad.', 'Un caso puede mirarse de las dos formas.']),
 TT('La ciudad también es ambiente', 'bio_lupa', PLAZA, ('Ambiente urbano', 'Llamamos ambiente urbano al que se forma en pueblos y ciudades, donde la mayor parte del entorno fue construido.'),
    'Mucha gente pasa toda su vida entre veredas y edificios. Allí también se respira, se toma agua, se generan residuos y conviven plantas y animales. Mirar una plaza con atención muestra que cada objeto trae detrás una decisión y un recurso.', ['Lo construido usa materiales naturales.', 'La fauna también habita la ciudad.', 'Cada obra responde a una decisión.'])],
 'recuerda': [
  R('Recurso natural', 'Es un elemento de la naturaleza que una sociedad aprovecha para cubrir sus necesidades.', 'El viento en un molino.'),
  R('Sociedad', 'Es un grupo de personas organizado con reglas, trabajos, costumbres y formas de decidir.', 'Los habitantes de un pueblo.'),
  R('Entorno', 'Es todo lo que rodea a un ser vivo e influye en la manera en que vive.', 'El aula y sus ruidos.'),
  R('Transformación', 'Es un cambio en un lugar que puede venir de un proceso natural o de una acción humana.', 'Un bosque convertido en barrio.')]},
'2': {'temas': [
 TT('Un cambio que arrastra otros', 'bio_red', HUMEDAL, ('Sistema complejo', 'Un sistema complejo es un conjunto de partes conectadas donde modificar una produce efectos en varias otras, incluso inesperados.'),
    'Por eso casi nunca alcanza con buscar una sola causa. Un efecto puede volver sobre el punto de partida y agravarlo, como cuando una defensa contra el agua termina tapando más terreno. A ese recorrido circular se lo llama realimentación.', ['Los efectos se encadenan.', 'Algunos regresan y amplifican.', 'Cuidado: la solución rápida puede empeorar.']),
 TT('Lo que la lluvia deja a la vista', 'bio_lupa', INUNDA, ('Vulnerabilidad', 'La vulnerabilidad es la poca capacidad de una persona o un lugar para resistir un daño y recuperarse después.'),
    'La misma tormenta puede ser una molestia en un barrio y una pérdida grave en otro. La diferencia está en cómo se construyó, qué obras existen y con qué recursos cuenta cada familia. Por eso se habla de riesgo socioambiental y no solamente de clima.', ['El fenómeno solo no explica el daño.', 'Lo construido cambia el resultado.', 'No todos están igual de expuestos.']),
 TT('Causas que se mezclan', 'bio_columnas', CAUSAS, ('Problema socioambiental', 'Es una situación que afecta al ambiente y a las personas, con causas naturales y sociales que actúan combinadas.'),
    'Clasificar las causas ayuda a saber dónde se puede intervenir. Sobre el viento o la estación del año no decidimos nada; sobre una norma, una obra o una costumbre sí. Cuando las dos clases se cruzan, la respuesta tiene que considerar ambas.', ['Natural: no depende de decisiones.', 'Social: puede cambiarse con acuerdos.', 'Entrelazada: necesita las dos miradas.'])],
 'recuerda': [
  R('Realimentación', 'Ocurre cuando la consecuencia de un proceso regresa y modifica aquello que la originó.', 'Más calor, menos hielo, más calor.'),
  R('Riesgo', 'Es la posibilidad de sufrir un daño cuando una amenaza alcanza a alguien vulnerable.', 'Vivir junto a un río crecido.'),
  R('Amenaza', 'Es un fenómeno o una actividad que puede provocar daños en un lugar determinado.', 'Una ola de calor.'),
  R('Humedal', 'Es un terreno cubierto de agua buena parte del tiempo, con plantas y animales adaptados.', 'Un bañado junto al río.')]},
'3': {'temas': [
 TT('El viaje de una botella', 'bio_escalas', BOTELLA, ('Escala', 'La escala es el tamaño del espacio que elegimos observar para entender un problema y pensar quién interviene.'),
    'Un mismo objeto plantea preguntas distintas según desde dónde se lo mire. Cerca se ve una conducta; más lejos aparece una red de desagües y ríos; y en lo más amplio, acuerdos entre países. Ninguna mirada reemplaza a las otras.', ['Local, regional y global se conectan.', 'Cada escala tiene sus actores.', 'Cuidado: actuar en una sola puede no alcanzar.']),
 TT('Aguas arriba y aguas abajo', 'bio_lupa', CUENCA, ('Cuenca', 'Una cuenca es todo el territorio cuyas aguas de lluvia y de arroyos terminan bajando hacia un mismo río.'),
    'La cuenca no respeta los límites que dibujan los mapas políticos. Dos municipios pueden pelearse por un agua que ambos comparten sin haberlo acordado. Ubicarse arriba o abajo cambia lo que cada uno puede hacer y lo que le toca soportar.', ['El agua une lugares alejados.', 'Arriba se causa, abajo se recibe.', 'Las soluciones piden acuerdos.']),
 TT('El humo no respeta medianeras', 'bio_escalas', HUMO, ('Efecto global', 'Un efecto global es una consecuencia que alcanza a todo el planeta porque se acumula en elementos compartidos.'),
    'Encender basura en el fondo de una casa parece un asunto privado. Sin embargo, lo que se libera entra en un aire que no tiene dueño y suma a lo que hacen millones. Pensar en escalas permite pasar de la queja puntual a las reglas necesarias.', ['El aire circula sin fronteras.', 'Lo pequeño se acumula.', 'Las reglas existen en varios niveles.'])],
 'recuerda': [
  R('Escala local', 'Abarca el entorno cercano donde las personas viven y pueden intervenir de manera directa.', 'El barrio y la escuela.'),
  R('Escala regional', 'Comprende un territorio amplio que comparte ríos, relieves, climas o actividades productivas.', 'El delta de un río.'),
  R('Escala global', 'Incluye procesos que afectan al planeta entero y requieren la cooperación entre países.', 'El cambio del clima.'),
  R('Jurisdicción', 'Es el territorio y los temas sobre los que una autoridad tiene permitido decidir.', 'El municipio y sus calles.')]},
'4': {'temas': [
 TT('Un terreno y varios deseos', 'bio_mesa', BALDIO, ('Actor social', 'Un actor social es una persona, grupo o institución que tiene algo en juego y busca influir en una decisión.'),
    'En un conflicto ambiental rara vez decide quien más sufre las consecuencias. Influyen el dinero, la información, los contactos, la organización y el lugar que cada uno ocupa en el Estado. Reconocer ese reparto permite entender resultados que parecían inexplicables.', ['Cada actor defiende un interés.', 'El poder no está repartido parejo.', 'Organizarse puede cambiar el equilibrio.']),
 TT('Intereses, reglas y fuerza', 'bio_columnas', QUIEN, ('Poder', 'Es la capacidad de lograr que una decisión tome el rumbo que uno quiere, aun cuando otros se opongan.'),
    'Para analizar una discusión conviene separar tres cosas que suelen aparecer juntas: qué quiere cada parte, qué dicen las normas y quién tiene medios para imponerse. Así se evita tomar el pedido más ruidoso como si fuera un derecho.', ['Interés: lo que se busca.', 'Norma: lo que está permitido.', 'Poder: con qué se puede influir.']),
 TT('El arroyo que quieren esconder', 'bio_mesa', ENTUBAR, ('Participación ciudadana', 'Es la intervención de la población en asuntos públicos mediante audiencias, consultas, reclamos, asambleas u otras vías.'),
    'Cuando una obra cambia un curso de agua, sus efectos duran décadas. Por eso muchas leyes prevén instancias para escuchar a los afectados antes de resolver. Participar con datos y en grupo suele pesar más que protestar cuando la obra ya empezó.', ['Informarse antes de opinar.', 'Intervenir a tiempo.', 'Cuidado: escuchar no es decidir en igualdad.'])],
 'recuerda': [
  R('Interés', 'Es aquello que una persona o un grupo quiere obtener o proteger en una situación.', 'Vender más, tener sombra.'),
  R('Audiencia pública', 'Es una reunión abierta donde cualquiera puede exponer antes de que la autoridad resuelva.', 'Antes de una autopista.'),
  R('Estado', 'Es el conjunto de instituciones que dictan normas y administran lo que es de todos.', 'Un concejo deliberante.'),
  R('Conflicto ambiental', 'Es una disputa entre actores por el uso, el control o el cuidado de un lugar.', 'La pelea por un bosque.')]}}

A = {
'1': [
 CLA('[[sectores]] En una escuela rural ordenan lo que ven al salir. Ubicá cada elemento en la capa que corresponde.', ['Capa natural', 'Capa social'], [('El cerro del fondo', 'Capa natural'), ('La bandada de loros', 'Capa natural'), ('El alambrado nuevo', 'Capa social'), ('El horario del colectivo', 'Capa social')], 'Las obras y las reglas pertenecen a la capa social.'),
 MS('[[chequeo]] Marcá las situaciones en las que ya se puede hablar de ambiente y no solo de naturaleza.', ['Un barrio que saca agua de pozo', 'Una ruta que atraviesa un monte', 'Una estrella que se apaga lejos', 'Una familia que cría abejas'], ['Un barrio que saca agua de pozo', 'Una ruta que atraviesa un monte', 'Una familia que cría abejas'], 'En tres casos intervienen personas que usan o modifican.'),
 LIN('[[error]] Un compañero escribió estas cuatro ideas. Tocá la que confunde los conceptos.', ['Un glaciar puede estudiarse como parte de la naturaleza.', 'En el centro de una ciudad no existe ningún ambiente.', 'Una represa transforma un río y la vida de la gente.', 'Los materiales de una casa salieron de la naturaleza.'], [2], 'La ciudad es un ambiente, en gran parte construido.'),
 KWIA('Tu abuela dice que cuidar el ambiente es cosa de quienes viven en el campo. ¿Qué le contestarías con un ejemplo de tu cuadra?', 'Debe explicar que el ambiente incluye a la sociedad y la ciudad, con un ejemplo cercano como agua, residuos, aire o árboles de la vereda.', 'La ciudad también es ambiente.')],
'2': [
 UNI('[[causas]] Se tala el monte de una ladera. Uní cada hecho con lo que provoca de manera directa.', [('Se sacan los árboles', 'las raíces dejan de sujetar'), ('El suelo queda suelto', 'la lluvia lo arrastra'), ('El barro llega al arroyo', 'el cauce pierde profundidad'), ('El cauce se rellena', 'el agua desborda más')], 'Cada eslabón empuja al siguiente.'),
 ORD('[[etapas]] Ordená la cadena que se forma cuando en una ciudad se suman cada vez más autos.', ['Más personas usan el auto', 'Las calles se congestionan', 'Los colectivos se atrasan', 'Más gente deja el colectivo', 'Vuelven a sumarse autos'], 'El final realimenta el principio.'),
 MC('En un pueblo ponen más aires acondicionados porque hace calor, y la calle se calienta todavía más. ¿Qué describe mejor la situación?', ['Un efecto que vuelve y refuerza su causa', 'Una causa única y sin consecuencias', 'Dos hechos sin ninguna relación'], 'Un efecto que vuelve y refuerza su causa', 'El calor expulsado aumenta el calor exterior.'),
 CLA('[[balanza]] Proponen entubar una zanja que se desborda. Pesá los argumentos.', ['A favor', 'En contra'], [('Se gana un sector de vereda', 'A favor'), ('Se evitan caídas al cauce', 'A favor'), ('El agua baja más rápido al vecino', 'En contra'), ('Cuesta más destaparla', 'En contra')], 'Una obra resuelve algo y puede crear otra cosa.')],
'3': [
 UNI('[[esquema]] La falta de agua puede mirarse a distintas distancias. Uní cada observación con su escala.', [('Una canilla que pierde en casa', 'escala doméstica'), ('Un barrio con poca presión', 'escala local'), ('Un embalse que abastece cinco ciudades', 'escala regional'), ('Glaciares que retroceden en el mundo', 'escala global')], 'Cambia el tamaño de lo que se mira.'),
 MC('Un pueblo tiene el río contaminado, pero no hay ninguna industria en su territorio. ¿Qué conviene investigar primero?', ['Qué ocurre aguas arriba en la cuenca', 'Cuántas plazas tiene el pueblo', 'El nombre antiguo del río'], 'Qué ocurre aguas arriba en la cuenca', 'La causa puede estar lejos, río arriba.'),
 CLA('[[argumento]] Ante la quema de pastizales, separá quién puede hacer cada cosa.', ['Una familia', 'Un gobierno'], [('No encender fuego en su terreno', 'Una familia'), ('Avisar al ver una columna de humo', 'Una familia'), ('Multar las quemas prohibidas', 'Un gobierno'), ('Coordinar brigadas entre provincias', 'Un gobierno')], 'Cada escala tiene herramientas distintas.'),
 KWIA('En tu ciudad juntan tapitas, pero los envases siguen llegando al río. Explicá en qué escalas habría que actuar además de la casa.', 'Debe mencionar al menos una escala más amplia, como municipio, cuenca, provincia o país, y una medida concreta para ella.', 'La acción individual no alcanza sola.')],
'4': [
 UNI('[[memorama]] Quieren instalar una cantera cerca de un pueblo. Uní cada actor con su interés más probable.', [('La empresa minera', 'extraer piedra y vender'), ('Las familias cercanas', 'evitar polvo y explosiones'), ('El sector del turismo', 'conservar el paisaje'), ('Quienes buscan trabajo', 'conseguir un empleo')], 'Cada actor tiene algo distinto en juego.'),
 ORD('[[sociedad]] Ordená los pasos para que un reclamo vecinal llegue con fuerza al concejo.', ['Reunir a los afectados', 'Buscar datos sobre el problema', 'Redactar un pedido concreto', 'Presentarlo ante el concejo', 'Seguir qué respuesta dan'], 'Primero se organiza y se informa.'),
 MS('[[chequeo]] ¿Qué cosas le dan más peso a un grupo de vecinos frente a una empresa grande?', ['Estar organizados', 'Contar con datos verificables', 'Conocer la norma que se aplica', 'Insultar en las redes'], ['Estar organizados', 'Contar con datos verificables', 'Conocer la norma que se aplica'], 'El insulto no suma poder de decisión.'),
 KW('En una audiencia solo habla la empresa porque el horario coincide con el trabajo de los vecinos. ¿Qué problema ves y qué pedirías?', 'Pensá quién queda afuera y cómo cambiarlo.', [['horario', 'particip*', 'escuch*', 'desigual*', 'afuera', 'voz'], ['cambi*', 'otro', 'nueva', 'fin de semana', 'noche', 'escrito', 'pedir*', 'pediría']], 2, 'La participación debe ser posible para los afectados.')],
'5': [
 CLA('[[sectores]] Un club junto a una laguna anota lo que observa. Separá elementos y decisiones.', ['Elemento natural', 'Decisión humana'], [('Los juncos de la orilla', 'Elemento natural'), ('Las nutrias', 'Elemento natural'), ('Permitir lanchas a motor', 'Decisión humana'), ('Iluminar la costanera', 'Decisión humana')], 'Las decisiones pueden revisarse.'),
 ORD('[[etapas]] Ordená el encadenamiento que sigue a volcar fertilizante de más junto a una laguna.', ['El sobrante llega con la lluvia', 'Las algas se multiplican', 'El agua queda con poco oxígeno', 'Mueren muchos peces'], 'Un exceso arrastra varias consecuencias.'),
 UNI('[[causas]] Uní cada situación de una ciudad con la escala en la que se decide principalmente.', [('El recorrido del camión de residuos', 'el municipio'), ('Una ley de bosques nativos', 'el país y las provincias'), ('Un acuerdo sobre emisiones', 'muchos países'), ('Separar la basura en casa', 'cada hogar')], 'Cada asunto tiene su nivel de decisión.'),
 SA('El territorio cuyas aguas bajan todas hacia un mismo río se llama ___.', ['cuenca', 'una cuenca', 'la cuenca', 'cuenca hídrica'], 'Es la cuenca.', 'recordar')]}

E = [
 [1, MC('Un grupo dice que en una fábrica abandonada no hay ambiente porque nadie vive allí. ¿Qué observación lo corrige?', ['Hay suelo, agua y plantas, y restos de decisiones humanas', 'Solo cuenta lo que ocurre en la selva', 'Sin personas presentes no existe nada'], 'Hay suelo, agua y plantas, y restos de decisiones humanas', 'Las dos capas siguen presentes.')],
 [1, CLA('Clasificá lo que se observa en un puerto pequeño.', ['Natural', 'Social'], [('La marea', 'Natural'), ('Los lobos marinos', 'Natural'), ('El muelle', 'Social'), ('La cuota de pesca', 'Social')], 'Mareas y animales no dependen de una decisión.')],
 [1, TF('Las palabras naturaleza y ambiente se pueden usar siempre como si significaran exactamente lo mismo.', 'Falso', 'El ambiente incluye la relación con la sociedad.')],
 [2, ORD('Ordená la cadena que empieza cuando se cubre con cemento un terreno que absorbía agua.', ['Se sella el suelo', 'El agua no puede filtrarse', 'Corre hacia las calles bajas', 'Se inundan las viviendas'], 'Del suelo sellado a la casa inundada.')],
 [2, KW('Explicá por qué una misma tormenta puede dañar mucho más a un barrio que a otro.', 'Pensá en obras, ubicación y recursos.', [['desag*', 'obra*', 'asfalto', 'bajo', 'ubic*', 'constru*'], ['recurso*', 'dinero', 'vulnerab*', 'recuper*', 'vivienda*', 'casa*']], 2, 'La vulnerabilidad es distinta.')],
 [2, UNI('Uní cada término con la situación que lo muestra.', [('Amenaza', 'una crecida del río'), ('Vulnerabilidad', 'una casa precaria en la orilla'), ('Realimentación', 'más calor por usar más refrigeración')], 'Tres ideas para leer un problema.')],
 [3, MC('Dos provincias comparten un río y una desvía gran parte del agua. ¿En qué escala hay que acordar?', ['Regional, sobre toda la cuenca', 'Doméstica, en cada cocina', 'Solo en la escuela'], 'Regional, sobre toda la cuenca', 'El agua es compartida.')],
 [3, NUM('En un arroyo se contaron 40 envases el lunes y el triple después de la tormenta. ¿Cuántos había entonces?', '120', 'El triple de 40 es 120.') if 'NUM' in dir() else SA('En un arroyo se contaron 40 envases y después de la tormenta el triple. Escribí cuántos había, con cifras.', ['120'], 'El triple de 40 es 120.')],
 [3, CLA('Ubicá cada acción frente al plástico en la escala que corresponde.', ['Local', 'Global'], [('Limpiar la orilla del arroyo', 'Local'), ('Poner cestos en la plaza', 'Local'), ('Firmar un tratado entre países', 'Global'), ('Acordar límites de producción mundial', 'Global')], 'Cada escala pide actores distintos.')],
 [4, MC('Una inversora consigue reunirse con las autoridades y los vecinos no. ¿Qué muestra ese hecho?', ['El poder para influir está repartido de forma desigual', 'Todos los actores pesan lo mismo', 'Los vecinos no tienen ningún interés'], 'El poder para influir está repartido de forma desigual', 'Acceder a quien decide es una forma de poder.')],
 [4, UNI('Uní cada frase con lo que expresa en un conflicto por un bosque.', [('Queremos sembrar más superficie', 'un interés'), ('La ley impide desmontar esa zona', 'una norma'), ('Tenemos abogados y medios de difusión', 'un recurso de poder')], 'Interés, norma y poder son distintos.')],
 [4, LIN('Tocá la afirmación equivocada sobre la participación en decisiones ambientales.', ['Informarse antes permite discutir con argumentos.', 'Intervenir a tiempo es más eficaz.', 'Ser escuchado garantiza ganar la decisión.', 'Organizarse puede cambiar el equilibrio.'], [3], 'Ser escuchado no asegura el resultado.')],
 [4, KW('Proponé dos maneras en que los estudiantes podrían participar en una decisión sobre la plaza del barrio.', 'Pensá en informarse y hacerse oír.', [['encuesta*', 'dato*', 'observ*', 'entrevist*', 'relev*', 'inform*'], ['reunión', 'reunion', 'concejo', 'carta', 'propuesta', 'audiencia', 'present*', 'pedido']], 2, 'Con datos y por un canal de participación.')]]

# ---------- carpeta: dos preguntas, una observación real y el aporte al expediente del barrio ----------
CAR = {
'1': [('Una estancia tiene un monte, un galpón y un molino. Separá lo natural de lo social y explicá dónde se relacionan.', 'Natural: monte, viento. Social: galpón y molino. Se relacionan porque el molino usa el viento y el agua del suelo, y el galpón ocupa terreno del monte.'),
      ('¿Por qué no es correcto decir que en una ciudad grande no hay naturaleza? Usá dos ejemplos.', 'Porque hay aire, agua, suelo, plantas y animales, además de materiales naturales en las obras; por ejemplo palomas y lluvia.'),
      ('Observación: mirá durante diez minutos desde la puerta o la ventana de tu casa.\n\nAnotá cinco elementos naturales, cinco sociales y dos lugares donde se tocan.', 'Ejemplo: árbol y gorriones; poste y vereda. Se tocan donde la raíz levanta baldosas y donde los pájaros anidan en el cableado.'),
      ('Expediente del barrio, hoja 1: elegí el lugar que vas a estudiar. Dibujalo, ponele nombre y señalá con dos colores las capas natural y social. Escribí por qué lo elegiste.', 'Se espera un dibujo rotulado de un lugar concreto, con dos colores y una razón para estudiarlo.')],
'2': [('En un barrio sacaron los árboles de una avenida para ensancharla. Escribí una cadena de tres consecuencias.', 'Menos sombra, veredas más calientes y más uso de ventiladores o aire acondicionado; también menos aves.'),
      ('Dos casas reciben la misma lluvia: una está en alto y otra en una zona baja sin desagüe. ¿Cuál es más vulnerable y por qué?', 'La de la zona baja, porque el agua se acumula allí y no tiene salida para escurrir.'),
      ('Observación: acompañado por un adulto, recorré una cuadra y buscá por dónde se iría el agua de una lluvia.\n\nAnotá pendientes, desagües y suelo tapado o libre.', 'Ejemplo: la calle baja hacia la esquina, hay dos bocas de tormenta, una con hojas, y casi todo el suelo es cemento.'),
      ('Expediente, hoja 2: elegí un cambio que haya ocurrido en tu lugar y armá su telaraña con al menos cuatro consecuencias unidas con flechas. Marcá si alguna vuelve al principio.', 'Se espera un diagrama con un cambio inicial, cuatro efectos conectados y, si existe, una flecha que regresa.')],
'3': [('En una ciudad se junta basura en una plaza. Nombrá quién puede actuar a escala de la cuadra y quién a escala municipal.', 'En la cuadra, vecinos y comercios cuidando y sacando la basura a horario; en el municipio, recolección y cestos.'),
      ('¿Por qué un pueblo ubicado río abajo puede sufrir un problema que no provocó?', 'Porque el agua arrastra lo que otros vuelcan o extraen más arriba dentro de la misma cuenca.'),
      ('Observación: elegí un residuo que encuentres en tu vereda, sin tocarlo con las manos.\n\nAnotá de dónde pudo venir y adónde iría si lloviera fuerte.', 'Ejemplo: un envoltorio de un kiosco cercano; con lluvia iría a la boca de tormenta y de allí al arroyo.'),
      ('Expediente, hoja 3: dibujá cuatro círculos, uno dentro de otro, y ubicá un problema de tu lugar a escala casa, barrio, región y planeta, con un actor en cada una.', 'Se espera un mismo problema seguido en cuatro escalas, con un responsable posible distinto en cada círculo.')],
'4': [('Quieren cerrar un campito para hacer depósitos. Nombrá tres actores y el interés de cada uno.', 'La empresa quiere espacio para guardar mercadería, los chicos un lugar para jugar y el municipio recaudar impuestos.'),
      ('Un actor tiene mucho dinero y otro reúne a doscientas personas. ¿Qué formas de poder usa cada uno?', 'El primero paga estudios, abogados y publicidad; el segundo presiona con organización, presencia y difusión.'),
      ('Consulta: preguntale a una persona adulta cómo se decidió una obra o un cambio en tu zona.\n\nAnotá quiénes opinaron, quién resolvió y quién quedó afuera.', 'Ejemplo: opinaron comerciantes, resolvió el municipio y no se consultó a quienes viven en la cuadra del fondo.'),
      ('Expediente, hoja 4: armá la mesa de decisión de tu lugar. Dibujá cada actor con lo que quiere y entre una y cinco estrellas de poder, y escribí una propuesta tuya para equilibrarla.', 'Se espera una ficha con al menos tres actores, sus intereses, su poder estimado y una propuesta de participación.')]}

armar_mision(1, 'Nivel jefe: el ambiente es un sistema', L, A, E, CAR)
