# -*- coding: utf-8 -*-
"""Bienestar I · Misión 2: Conocer el ambiente de mi lugar. Uso: python3 tools/interactiva/rehacer/bie1_2.py"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from bie_comun import *

def par(motor, caso): return m(motor, caso=caso), m(motor + '_x', caso=caso)
def TT(titulo, motor, caso, d, pa, li): ej, x = par(motor, caso); return T(titulo, ej, x, d, pa, li)

MAPA = {'nombre': 'Villa Las Totoras', 'simbolos': [['💧', 'Agua para aprovechar', '#2a7ab8'], ['🌳', 'Árboles y sombra', '#3c8d2f'], ['⚠️', 'Basural', '#C2552E'], ['🌊', 'Se inunda', '#7a3fa0']],
  'fijos': [[0, 0, '🏫', 'escuela'], [2, 1, '🏘️', 'casas'], [5, 0, '🏭', 'aserradero'], [4, 3, '🏠', 'sala'], [1, 3, '⛲', 'plaza']],
  'marcas': [[4, 4, 0, 'una surgente que todavía usan algunas familias.'], [1, 2, 1, 'la arboleda de la plaza da la única sombra amplia.'], [5, 1, 2, 'detrás del aserradero se acumulan restos y bolsas.'], [2, 3, 3, 'con lluvia intensa el agua tapa esta esquina.'], [0, 4, 2, 'un segundo punto con escombros junto al arroyo.']]}
TIPOS_MAPA = {'titulo': '¿Qué marca es en el plano?', 'cols': [['🎁', 'Recurso'], ['⚠️', 'Problema'], ['📍', 'Referencia']], 'cartas': [
  ['🌳', 'Una arboleda que refresca la cuadra', 0, 'Es algo valioso que el barrio aprovecha.'],
  ['🛢️', 'Un tanque que pierde un líquido oscuro', 1, 'Puede causar un daño: hay que señalarlo como problema.'],
  ['🏫', 'La escuela de la esquina', 2, 'Sirve para ubicarse: no es bueno ni malo para el mapa ambiental.'],
  ['🚰', 'Una canilla comunitaria con agua segura', 0, 'Cubre una necesidad de las familias.'],
  ['🗑️', 'Un lote donde se queman residuos', 1, 'El humo afecta a quienes viven alrededor.'],
  ['⛪', 'La capilla que todos conocen', 2, 'Permite orientarse al leer el plano.']]}
RECORRIDA = {'titulo': 'Una recorrida con ojos atentos', 'fondo': 'barrio', 'puntos': [
  ['🌳', 'Árbol sin vereda', 46, 140, 'Un ser vivo que tiene poco espacio para crecer.', 'Las raíces levantan las baldosas; conviene anotar dónde y cuántas.'],
  ['🕳️', 'Boca de tormenta', 120, 192, 'Por acá debería irse el agua de la lluvia.', 'Se registra si está libre o tapada, sin suponer quién la tapó.'],
  ['🗑️', 'Contenedor', 204, 160, 'Dice cómo se juntan los residuos de la cuadra.', 'Anotamos si desborda y en qué momento del día lo vimos.'],
  ['🏭', 'Galpón', 282, 148, 'Una actividad que puede emitir olores o ruido.', 'Se describe lo que se percibe; para saber qué produce hay que preguntar.']]}
AGUA = {'que': 'agua', 'metodo': 'Tres frascos iguales, llenados con agua de lugares distintos. Se comparan a la misma luz y sin probarlos.',
  'muestras': [['canilla', 0], ['zanja', 3], ['laguna', 2]], 'registro': ['Transparente, sin partículas visibles.', 'Marrón oscuro, con muchas partículas.', 'Turbia, verdosa amarronada, con algunos restos.'],
  'inferencia': 'La zanja está contaminada por el aserradero.', 'otraInferencia': 'El agua transparente se puede tomar sin peligro.', 'confirmar': 'Un análisis de laboratorio y saber qué se vuelca.'}
SUELO = {'que': 'suelo', 'metodo': 'En tres lugares se vierte el mismo vaso de agua y se mira cuánto queda arriba después de un minuto. Siempre igual, para poder comparar.',
  'muestras': [['huerta', 0], ['potrero', 2], ['playón', 3]], 'registro': ['Tierra oscura y suelta: el agua entró casi toda.', 'Tierra clara y apretada: queda un charco mediano.', 'Superficie dura y gris: el agua quedó toda arriba.'],
  'inferencia': 'En el potrero la tierra se apretó porque juegan a la pelota.', 'otraInferencia': 'En la huerta van a crecer todas las plantas.', 'confirmar': 'Preguntar cómo se usa y repetir la prueba en otros puntos.'}
AIRE = {'titulo': 'Pistas sobre el aire de una cuadra', 'fondo': 'barrio', 'puntos': [
  ['🌳', 'Líquenes', 50, 140, 'Manchas vivas en la corteza de un tronco.', 'Muchas especies de líquenes son sensibles a la contaminación; verlos o no es un indicio, no una medición.'],
  ['🏠', 'Hollín', 132, 150, 'Polvo oscuro que se deposita en una fachada.', 'Indica partículas que viajaron por el aire; no dice por sí solo de dónde salieron.'],
  ['🚌', 'Tránsito', 222, 196, 'Una fuente móvil de gases y ruido.', 'Se pueden contar vehículos en diez minutos y repetir en otro horario.'],
  ['🔥', 'Quema', 302, 162, 'Una fuente puntual que se ve y se huele.', 'Se anota fecha del registro, hora y hacia dónde iba el humo.']]}
NELIDA = {'persona': ['👵', 'Nélida, 72 años'], 'tema': 'vive en el barrio desde chica', 'consigna': 'Queremos saber cómo era el arroyo', 'preguntas': [
  ['¿Cómo era el arroyo cuando usted era chica?', 'abierta', 'Ah, veníamos a bañarnos. Había sauces de los dos lados y se veían las mojarras. Después pusieron el aserradero y empezamos a ir menos.', ['se bañaban en el arroyo', 'había sauces en ambas orillas', 'se veían mojarras', 'el aserradero cambió la costumbre']],
  ['¿El arroyo estaba limpio?', 'cerrada', 'Sí, bastante.', ['lo recuerda bastante limpio']],
  ['Ahora está todo horrible por culpa de la fábrica, ¿no?', 'inducida', 'Y… sí, debe ser.', []],
  ['¿Qué cambios notó después de las lluvias fuertes?', 'abierta', 'Antes el agua subía despacio. Desde que rellenaron el bajo, en una tarde ya está en la calle Los Ceibos.', ['antes la crecida era lenta', 'se rellenó el bajo', 'hoy inunda la calle Los Ceibos']]],
  'comentarios': ['Una pregunta amplia trae una historia con lugares, hechos y un antes y un después.', 'Con una pregunta que se contesta con sí o no, la conversación se apaga.', 'Cuando la pregunta ya trae la respuesta, lo que se consigue es nuestra opinión repetida.', 'Pedir cambios concretos ayuda a recordar y a ubicar en el espacio.']}
RAMON = {'persona': ['👨‍🌾', 'Ramón, quintero'], 'tema': 'cultiva junto a la laguna', 'consigna': 'Averiguar qué pasa con el suelo', 'preguntas': [
  ['¿Usa fertilizantes?', 'cerrada', 'A veces.', ['usa fertilizantes en ocasiones']],
  ['¿Cómo fue cambiando la forma de trabajar la tierra?', 'abierta', 'Antes rotábamos: un año zapallo, otro descansaba. Ahora alquilo menos hectáreas y siembro lo mismo seguido. La tierra pide más abono.', ['antes rotaba cultivos', 'dejaba descansar la tierra', 'hoy repite el mismo cultivo', 'necesita más abono']],
  ['¿No le parece que está arruinando la laguna?', 'inducida', 'Yo no arruino nada. ¿Algo más?', []],
  ['¿Qué hace con el agua cuando riega?', 'abierta', 'La saco de la laguna con una bomba. Lo que sobra vuelve por la zanja del fondo.', ['bombea agua de la laguna', 'el sobrante vuelve por una zanja']]],
  'comentarios': ['La respuesta es corta: habría que repreguntar.', 'Sale un relato de cambios que no se ve mirando la quinta.', 'Una acusación cierra la charla y rompe la confianza.', 'Preguntar por una acción concreta muestra un recorrido del agua.']}
FUENTES = {'titulo': '¿Qué clase de información es?', 'cols': [['📏', 'Dato'], ['💭', 'Recuerdo'], ['🗣️', 'Opinión']], 'cartas': [
  ['📄', 'Un plano municipal archivado que muestra el bajo sin casas', 0, 'Es un documento que cualquiera puede revisar.'],
  ['🛶', '«De joven cruzaba en bote por donde está la cancha»', 1, 'Es una experiencia vivida: vale mucho y conviene contrastarla.'],
  ['👎', '«La plaza de antes era mucho más linda»', 2, 'Expresa un gusto; otra persona puede pensar distinto.'],
  ['📷', 'Una foto del puente con el agua sobre el piso', 0, 'La imagen permite comprobar hasta dónde llegó.'],
  ['🐸', '«De noche no se podía dormir por las ranas»', 1, 'Es memoria de quien estuvo ahí.'],
  ['⚖️', '«El municipio tendría que haberlo impedido»', 2, 'Es un juicio sobre lo que se debió hacer.']]}
COMPARAR = {'titulo': '¿Cómo lo puedo comprobar?', 'cols': [['📷', 'Imagen'], ['📜', 'Documento'], ['🎙️', 'Testimonio']], 'cartas': [
  ['🛰️', 'Vistas satelitales del mismo barrio en distintas épocas', 0, 'Permiten comparar la superficie construida.'],
  ['🏛️', 'El acta del concejo que autorizó el loteo', 1, 'Es un registro escrito de una decisión.'],
  ['👴', 'El relato de quien trabajó en el viejo tambo', 2, 'Aporta lo que no quedó anotado en ningún lado.'],
  ['🖼️', 'Una fotografía familiar tomada en la orilla', 0, 'Muestra cómo se veía ese punto.'],
  ['📰', 'Una nota de diario guardada en la biblioteca', 1, 'Es un texto publicado que se puede consultar.'],
  ['👩', 'Lo que cuenta una enfermera sobre las inundaciones', 2, 'Suma su experiencia atendiendo a los afectados.']]}
RIBERA = {'fondo': 'arroyo', 'lugar': 'la costa del arroyo', 'epocas': [
  ['hace 60 años', [['🌳', 'Sauces', 44, 134, 40], ['🌳', 'Ceibos', 112, 150, 34], ['🏠', 'Rancho', 304, 128, 32], ['🐟', 'Peces', 150, 200, 26], ['🦆', 'Patos', 262, 190, 28]], 'Se escuchaban las ranas toda la noche'],
  ['hace 30 años', [['🌳', 'Sauces', 44, 134, 40], ['🏠', 'Rancho', 304, 128, 32], ['🏭', 'Aserradero', 214, 120, 42], ['🌉', 'Puente', 190, 182, 46], ['🐟', 'Peces', 120, 202, 22]], 'Con el aserradero llegó trabajo, y también aserrín al agua'],
  ['hoy', [['🏘️', 'Loteo', 92, 128, 40], ['🏠', 'Rancho', 304, 128, 32], ['🏭', 'Aserradero', 214, 120, 42], ['🌉', 'Puente', 190, 182, 46], ['🛍️', 'Basura', 116, 204, 20]], 'Los chicos ya no se bañan: miran el agua desde el puente']],
  'cambios': ['Aparecen la industria y el puente; se van los ceibos y los patos.', 'Donde había sauces hay casas, ya no se ven peces y se junta basura.']}
CENTRO = {'fondo': 'barrio', 'lugar': 'la esquina de la estación', 'epocas': [
  ['hace 50 años', [['🌳', 'Paraísos', 50, 140, 40], ['🏫', 'Escuela', 150, 138, 40], ['🏠', 'Casas bajas', 270, 140, 40], ['🐦', 'Pájaros', 110, 56, 24]], 'La calle era de tierra y se jugaba sin mirar'],
  ['hace 20 años', [['🌳', 'Paraísos', 50, 140, 40], ['🏫', 'Escuela', 150, 138, 40], ['🏙️', 'Edificios', 290, 128, 44], ['🚗', 'Autos', 190, 208, 30], ['🐦', 'Pájaros', 110, 56, 24]], 'Cuando asfaltaron, el agua empezó a juntarse en la esquina'],
  ['hoy', [['🏫', 'Escuela', 150, 138, 40], ['🏙️', 'Edificios', 290, 128, 44], ['🚗', 'Autos', 80, 208, 30], ['🚌', 'Colectivo', 210, 208, 34], ['🗑️', 'Contenedores', 56, 162, 34]], 'Ahora cuesta cruzar y casi no hay donde sentarse a la sombra']],
  'cambios': ['Se suman edificios y autos; las casas bajas van desapareciendo.', 'Ya no están los árboles ni los pájaros, y aumenta el tránsito.']}

L = {
'1': {'temas': [
 TT('Un plano con referencias', 'bio_mapa', MAPA, ('Mapa ambiental', 'Un mapa ambiental es un dibujo de un lugar visto desde arriba que ubica sus recursos y sus problemas mediante símbolos.'),
    'Contar que hay basura no alcanza para resolverlo: hace falta decir dónde está y qué tiene cerca. Al marcarlo sobre un plano aparecen coincidencias que en la charla pasan inadvertidas, como un depósito de escombros junto al agua que beben algunas familias.', ['Cada símbolo figura en las referencias.', 'La grilla nombra cada punto.', 'Se marca lo observado, no lo imaginado.']),
 TT('Recursos, problemas y referencias', 'bio_columnas', TIPOS_MAPA, ('Referencia', 'Una referencia es la explicación que acompaña a un mapa y dice qué representa cada símbolo, color o línea.'),
    'Si cada integrante del grupo dibuja a su manera, después nadie puede leer el trabajo completo. Conviene acordar antes pocas categorías, con un signo distinto para cada una. Así otra persona entiende el plano sin que su autor esté presente para explicarlo.', ['Acordar los símbolos antes de salir.', 'Separar lo valioso de lo dañino.', 'Cuidado: demasiados signos confunden.']),
 TT('Salir a mirar con método', 'bio_lupa', RECORRIDA, ('Relevamiento', 'Un relevamiento es la recorrida ordenada de un lugar para registrar lo que se encuentra, dónde está y en qué estado.'),
    'Mirar al pasar no es lo mismo que observar. Antes de salir se define qué se va a anotar y cómo, para que dos equipos que recorran calles distintas puedan juntar la información. Se camina en grupo, acompañados por un adulto y sin tocar residuos.', ['Llevar plano, lápiz y preguntas.', 'Anotar lugar y estado.', 'Primero la seguridad.'])],
 'recuerda': [
  R('Símbolo', 'Es un dibujo sencillo que representa siempre la misma cosa dentro de un mapa determinado.', 'Una gota para el agua.'),
  R('Escala gráfica', 'Es una línea dibujada que indica a cuánta distancia real equivale un tramo del plano.', 'Un tramo que vale cien metros.'),
  R('Orientación', 'Es la indicación de dónde queda el norte para leer el mapa en la posición correcta.', 'Una flecha con la letra N.'),
  R('Cartografía participativa', 'Es un mapa construido entre varias personas que aportan lo que conocen de su propio territorio.', 'Vecinos y alumnos juntos.')]},
'2': {'temas': [
 TT('Tres frascos a la misma luz', 'bio_estacion', AGUA, ('Observación', 'Observar es registrar con atención lo que los sentidos captan, sin agregar todavía explicaciones sobre por qué sucede.'),
    'Separar lo que se ve de lo que se piensa evita acusar sin pruebas y confiar de más. Un líquido transparente puede tener microorganismos que ningún ojo distingue. Por eso la mirada sirve para comparar y detectar señales, pero no para declarar que algo es potable.', ['Describir color, olor y partículas.', 'Comparar en iguales condiciones.', 'Cuidado: nunca probar las muestras.']),
 TT('El aire deja huellas', 'bio_lupa', AIRE, ('Indicio', 'Un indicio es una señal observable que sugiere que algo puede estar pasando, aunque no alcanza para demostrarlo.'),
    'El aire no se puede mirar en un frasco como el agua, pero deja rastros en paredes, troncos y ventanas. Juntar varios, en distintos días y horarios, permite plantear una pregunta más precisa a quienes miden con instrumentos, como un municipio o una universidad.', ['Buscar varias señales, no una.', 'Registrar hora y condiciones.', 'Medir requiere instrumentos.']),
 TT('Cuánta agua entra en la tierra', 'bio_estacion', SUELO, ('Permeabilidad', 'La permeabilidad es la capacidad de un suelo para dejar que el agua lo atraviese y penetre hacia abajo.'),
    'Una prueba casera permite comparar rincones de un mismo barrio. Lo importante es repetirla siempre de la misma manera: igual cantidad de agua, igual tiempo y el mismo modo de volcarla. Si cambia algo más que el lugar, ya no se sabe qué produjo la diferencia.', ['Cambiar una sola cosa por vez.', 'Suelo suelto absorbe más.', 'El cemento casi no deja pasar.'])],
 'recuerda': [
  R('Inferencia', 'Es una explicación que alguien propone a partir de lo que observó y que todavía debe comprobarse.', 'Quizá pasó un camión.'),
  R('Muestra', 'Es una pequeña porción de agua, suelo o aire que se toma para estudiar el total.', 'Un frasco de la laguna.'),
  R('Agua potable', 'Es la que puede beberse sin riesgo porque cumple controles que no se hacen a simple vista.', 'El agua de red controlada.'),
  R('Registro', 'Es la anotación ordenada de lo observado, con lugar, momento y forma en que se obtuvo.', 'Una planilla con horarios.')]},
'3': {'temas': [
 TT('Preguntar para que cuenten', 'bio_entrevista', NELIDA, ('Entrevista', 'Una entrevista es una conversación preparada en la que se hacen preguntas a alguien para conocer lo que sabe o vivió.'),
    'Quien pasó décadas en un lugar vio cosas que no figuran en ningún archivo. Para que las comparta, hay que darle espacio: preguntar de a una, escuchar sin interrumpir y pedir ejemplos. También se avisa para qué se usará lo que diga y se respeta si prefiere no responder.', ['Abierta: invita a narrar.', 'Cerrada: sirve para precisar.', 'Cuidado: no sugerir la respuesta.']),
 TT('No todo lo que se dice es igual', 'bio_columnas', FUENTES, ('Testimonio', 'Un testimonio es el relato de una persona sobre algo que ella misma presenció, hizo o experimentó.'),
    'En una misma respuesta suelen mezclarse cosas distintas: un hecho, una vivencia y un juicio. Distinguirlas no significa desconfiar de la persona, sino saber qué puede usarse como prueba, qué necesita una segunda fuente y qué expresa una forma de valorar.', ['Dato: se puede verificar.', 'Recuerdo: vivido y parcial.', 'Opinión: valora o propone.']),
 TT('Repreguntar sin acusar', 'bio_entrevista', RAMON, ('Repregunta', 'Una repregunta es la consulta que surge de una respuesta para aclarar, ampliar o precisar lo que se acaba de escuchar.'),
    'Las personas que trabajan la tierra o el agua conocen detalles decisivos, y a la vez pueden sentirse señaladas. Preguntar por lo que hacen y por cómo cambió su tarea consigue información; culparlas consigue silencio. El objetivo es entender antes de juzgar.', ['Pedir un ejemplo concreto.', 'Evitar el tono de reproche.', 'Agradecer al terminar.'])],
 'recuerda': [
  R('Consentimiento', 'Es el permiso que da la persona entrevistada luego de saber para qué se usarán sus palabras.', '¿Podemos anotar lo que cuente?'),
  R('Guion', 'Es la lista de preguntas pensadas antes del encuentro, que puede ajustarse durante la charla.', 'Cinco preguntas en una hoja.'),
  R('Historia oral', 'Es la reconstrucción del pasado a partir de los relatos de quienes lo vivieron.', 'Recuerdos sobre una crecida.'),
  R('Fuente', 'Es cualquier persona, objeto o registro del que se obtiene información sobre un tema.', 'Un álbum de fotos.')]},
'4': {'temas': [
 TT('El mismo punto en tres momentos', 'bio_cortina', RIBERA, ('Cambio ambiental', 'Es la modificación de un lugar a lo largo del tiempo en sus seres vivos, su agua, su suelo o sus construcciones.'),
    'Para notar una transformación lenta hay que comparar el mismo sitio desde la misma posición. Lo que hoy parece natural puede haber empezado hace pocas generaciones. Ver qué se perdió, qué apareció y qué permanece ayuda a preguntar quién tomó cada decisión.', ['Comparar el mismo punto.', 'Mirar pérdidas y apariciones.', 'No todo cambio es un daño.']),
 TT('Con qué se comprueba', 'bio_columnas', COMPARAR, ('Triangulación', 'Triangular es contrastar una información con al menos dos fuentes de distinto tipo para saber cuánto se sostiene.'),
    'La memoria guarda lo que impresionó y olvida lo cotidiano; una foto muestra un instante; un documento dice lo que alguien decidió escribir. Cada fuente deja fuera cosas que otra sí puede conservar. Cuando los tres coinciden, la afirmación gana fuerza; si se contradicen, aparece una pregunta nueva.', ['Buscar fuentes diferentes.', 'Anotar de dónde salió cada cosa.', 'Cuidado: una sola voz no basta.']),
 TT('La esquina que ya no es', 'bio_cortina', CENTRO, ('Urbanización', 'Es el proceso por el cual un territorio se cubre de viviendas, calles y servicios y concentra cada vez más habitantes.'),
    'La ciudad trae cosas que la gente busca, como transporte, escuela y trabajo cercano. También sella el suelo, quita sombra y multiplica los residuos. Evaluar el cambio con justicia pide mirar las dos caras y preguntar quiénes ganaron y quiénes perdieron con él.', ['Aporta servicios y vivienda.', 'Reduce verde y absorción.', 'Los efectos no se reparten parejo.'])],
 'recuerda': [
  R('Línea de tiempo', 'Es un esquema que ordena los hechos de un lugar desde el más antiguo hasta el más reciente.', 'Puente, loteo, asfalto.'),
  R('Archivo', 'Es un conjunto ordenado de documentos, planos o fotos que se conserva para consultar.', 'La biblioteca del pueblo.'),
  R('Loteo', 'Es la división de un terreno grande en parcelas más chicas para venderlas y construir.', 'Un campo convertido en cuadras.'),
  R('Memoria colectiva', 'Es el conjunto de recuerdos que una comunidad comparte y transmite sobre su propio pasado.', 'La crecida que todos nombran.')]}}

A = {
'1': [
 CLA('[[sectores]] Un grupo vuelve de recorrer su barrio. Ubicá cada anotación en la categoría del mapa.', ['Recurso', 'Problema'], [('Una huerta compartida', 'Recurso'), ('Una canilla que no para de perder', 'Problema'), ('Un sector con árboles grandes', 'Recurso'), ('Un zanjón tapado con botellas', 'Problema')], 'Lo que aporta es recurso; lo que daña, problema.'),
 ORD('[[etapas]] Ordená el trabajo para armar un mapa ambiental que otros puedan entender.', ['Acordar qué se va a registrar', 'Conseguir un plano base', 'Recorrer y anotar en cada punto', 'Pasar los símbolos al plano', 'Escribir las referencias'], 'Primero se acuerda, después se recorre.'),
 LIN('[[error]] Tocá la decisión que arruinaría el mapa de un grupo.', ['Usar el mismo símbolo para el mismo tipo de cosa.', 'Marcar un basural donde alguien supone que podría haberlo.', 'Anotar en las referencias lo que significa cada color.', 'Escribir la calle junto a cada punto registrado.'], [1], 'Se registra lo que se comprobó.'),
 KWIA('En el mapa de tu curso aparece un depósito de escombros pegado a la única surgente. ¿Por qué esa ubicación cambia la urgencia?', 'Debe relacionar la cercanía entre el problema y el recurso: puede afectar el agua que usan las familias y por eso es prioritario.', 'El mapa muestra relaciones de cercanía.')],
'2': [
 MS('[[chequeo]] Marcá las frases que solo describen, sin explicar causas.', ['El agua tiene un color amarronado', 'El piso quedó con un charco', 'La fábrica envenenó la zanja', 'La pared tiene polvo oscuro'], ['El agua tiene un color amarronado', 'El piso quedó con un charco', 'La pared tiene polvo oscuro'], 'Atribuir culpa es una explicación.'),
 UNI('[[causas]] Uní cada señal con lo que permite sospechar.', [('Charcos que duran dos días', 'suelo poco permeable'), ('Polvo negro en las ventanas', 'partículas en el aire'), ('Agua turbia tras la lluvia', 'tierra arrastrada'), ('Olor fuerte en la zanja', 'materia en descomposición')], 'Son sospechas que se pueden investigar.'),
 MC('Dos equipos comparan cuánto absorbe el suelo. Uno usa medio vaso y el otro un balde. ¿Qué falla?', ['No se puede comparar porque cambió la cantidad', 'El balde siempre da el resultado correcto', 'El suelo no absorbe agua de un vaso'], 'No se puede comparar porque cambió la cantidad', 'Solo debe cambiar el lugar.'),
 CLA('[[balanza]] Un vecino asegura que su pozo da agua buena porque se ve clara.', ['Sirve como dato', 'No alcanza para afirmarlo'], [('Se ve transparente', 'Sirve como dato'), ('No tiene olor extraño', 'Sirve como dato'), ('No tiene bacterias', 'No alcanza para afirmarlo'), ('Se puede beber sin riesgo', 'No alcanza para afirmarlo')], 'Lo invisible exige análisis.')],
'3': [
 CLA('[[argumento]] Antes de visitar a un antiguo lechero, revisen el guion y separen las preguntas.', ['Abierta', 'Inducida'], [('¿Cómo era un día en el tambo?', 'Abierta'), ('¿Qué recuerda del monte?', 'Abierta'), ('Antes todo era mejor, ¿verdad?', 'Inducida'), ('El loteo fue un desastre, ¿no?', 'Inducida')], 'Las inducidas traen la respuesta puesta.'),
 ORD('[[sociedad]] Ordená los momentos de una entrevista respetuosa.', ['Presentarse y explicar el motivo', 'Pedir permiso para registrar', 'Hacer preguntas abiertas', 'Repreguntar lo que quedó dudoso', 'Agradecer y contar qué se hará'], 'El permiso va antes de anotar.'),
 UNI('[[memorama]] Uní cada respuesta de la vecina con la clase de información que aporta.', [('Yo vendía huevos en esa esquina', 'un testimonio'), ('El acta dice que se loteó el campo', 'un dato documentado'), ('Deberían plantar más árboles', 'una opinión'), ('Me contó mi padre que hubo un molino', 'un relato heredado')], 'Cada una se comprueba de distinto modo.'),
 KW('Tu entrevistado contesta solo sí y no. ¿Qué cambiarías para que cuente más? Escribí un ejemplo.', 'Pensá en cómo empieza una pregunta abierta.', [['abiert*', 'cómo', 'como', 'qué', 'que', 'contame', 'cuénteme', 'cuenteme'], ['ejemplo', 'recuerd*', 'pas*', 'cambi*', 'era', 'antes']], 2, 'Una pregunta amplia invita a narrar.')],
'4': [
 CLA('[[sectores]] Comparás una foto antigua de tu plaza con lo que ves hoy.', ['Apareció', 'Desapareció'], [('Una antena de telefonía', 'Apareció'), ('Juegos de plástico', 'Apareció'), ('El molino de la esquina', 'Desapareció'), ('El zanjón a cielo abierto', 'Desapareció')], 'La comparación muestra altas y bajas.'),
 MC('Una señora recuerda que nunca se inundaba, pero hay fotos de una crecida grande. ¿Qué conviene hacer?', ['Contrastar con más fuentes y ubicar cuándo fue cada cosa', 'Descartar todo lo que dijo', 'Romper las fotos porque contradicen el relato'], 'Contrastar con más fuentes y ubicar cuándo fue cada cosa', 'Las contradicciones abren preguntas.'),
 ORD('[[etapas]] Ordená de lo más antiguo a lo más reciente los cambios de un paraje.', ['Monte junto al agua', 'Desmonte para sembrar', 'Instalación de una estación', 'Loteo con calles de tierra', 'Asfalto y edificios'], 'Así se arma una línea de tiempo.'),
 SA('Contrastar una información con fuentes de distinto tipo se llama ___.', ['triangulación', 'triangulacion', 'triangular', 'la triangulación'], 'Es la triangulación.', 'recordar')],
'5': [
 CLA('[[sectores]] Un equipo junta materiales para estudiar su laguna.', ['Lo observé', 'Me lo contaron'], [('Vi espuma junto al desagüe', 'Lo observé'), ('Medí un charco de tres pasos', 'Lo observé'), ('El abuelo pescaba bagres', 'Me lo contaron'), ('Dicen que antes había islas', 'Me lo contaron')], 'Lo propio y lo ajeno se anotan aparte.'),
 UNI('[[esquema]] Uní cada pregunta de investigación con la herramienta más adecuada.', [('¿Dónde se junta la basura?', 'un mapa con símbolos'), ('¿Cuánto absorbe la tierra?', 'una prueba comparativa'), ('¿Cómo era hace medio siglo?', 'relatos y fotos'), ('¿Se puede tomar el agua?', 'un análisis de laboratorio')], 'Cada pregunta pide su método.'),
 ORD('[[causas]] Ordená los pasos de una investigación del barrio.', ['Formular qué se quiere saber', 'Observar y preguntar', 'Registrar lo obtenido', 'Comparar las fuentes', 'Comunicar lo encontrado'], 'Se comunica al final, con pruebas.'),
 KWIA('Tu curso quiere contarle al municipio lo que encontró sobre el arroyo. ¿Qué incluirías para que lo tomen en serio?', 'Debe mencionar pruebas concretas, como mapa con ubicaciones, observaciones registradas, testimonios o fotos, separando datos de suposiciones.', 'La evidencia ordenada convence.')]}

E = [
 [1, MC('¿Qué debe tener un mapa ambiental para que lo lea alguien que no participó?', ['Referencias que expliquen cada símbolo', 'Muchos colores sin explicación', 'Solo los nombres de quienes lo hicieron'], 'Referencias que expliquen cada símbolo', 'Sin referencias los signos no se entienden.')],
 [1, CLA('Clasificá lo que anotó un equipo.', ['Recurso', 'Problema'], [('Una vertiente limpia', 'Recurso'), ('Sombra de una arboleda', 'Recurso'), ('Humo de una quema', 'Problema'), ('Desagüe obstruido', 'Problema')], 'Aporta o perjudica.')],
 [1, TF('En un mapa ambiental conviene dibujar también los problemas que uno imagina que podrían existir, aunque no los haya visto.', 'Falso', 'Se marca lo relevado.')],
 [2, UNI('Uní cada frase con lo que es.', [('Hay espuma blanca en la orilla', 'una observación'), ('Seguro la tira el lavadero', 'una inferencia'), ('El informe del laboratorio', 'una comprobación')], 'Ver, suponer y comprobar.')],
 [2, SA('Tres charcos midieron 2, 5 y 8 minutos en desaparecer. ¿Cuántos minutos hay entre el más rápido y el más lento? Escribí el número.', ['6', '6 minutos', 'seis'], 'De 2 a 8 hay 6.')],
 [2, LIN('Tocá la conclusión que no se puede sacar mirando un frasco.', ['El agua tiene partículas en suspensión.', 'La muestra es más oscura que la de la canilla.', 'Esta agua no tiene ningún microorganismo.', 'En el fondo se juntó arena.'], [2], 'Los microorganismos no se ven.')],
 [3, ORD('Ordená lo que hay que hacer en una entrevista.', ['Explicar para qué es', 'Pedir permiso', 'Preguntar y escuchar', 'Agradecer'], 'Del motivo al agradecimiento.')],
 [3, MC('¿Cuál de estas preguntas permite obtener más información?', ['¿Cómo cambió la zona desde que usted llegó?', '¿Cambió la zona?', 'La zona empeoró mucho, ¿cierto?'], '¿Cómo cambió la zona desde que usted llegó?', 'Es abierta y no sugiere.')],
 [3, CLA('Separá hechos verificables de valoraciones.', ['Se puede verificar', 'Es una valoración'], [('El puente se construyó de hormigón', 'Se puede verificar'), ('La escuela tiene dos pisos', 'Se puede verificar'), ('El barrio era más lindo', 'Es una valoración'), ('El asfalto fue una mala idea', 'Es una valoración')], 'Las valoraciones expresan preferencias.')],
 [3, KW('¿Por qué hay que pedir permiso antes de grabar o anotar lo que cuenta alguien?', 'Pensá en sus derechos.', [['permiso', 'consentimiento', 'respet*', 'derecho*', 'decid*', 'acuerdo'], ['palabra*', 'dice', 'cuenta', 'información', 'informacion', 'voz', 'usar', 'uso']], 2, 'La persona decide sobre lo que cuenta.')],
 [4, UNI('Uní cada material con lo que aporta sobre el pasado.', [('Una fotografía', 'cómo se veía un punto'), ('Un acta municipal', 'qué se decidió'), ('Un relato de vecino', 'cómo se vivía')], 'Fuentes distintas, aportes distintos.')],
 [4, MC('En una imagen antigua había un bañado y hoy hay casas que se inundan. ¿Qué pregunta conviene investigar?', ['Si al rellenar el bañado se perdió el lugar donde quedaba el agua', 'De qué color eran las casas de antes', 'Cuántas letras tiene el nombre del barrio'], 'Si al rellenar el bañado se perdió el lugar donde quedaba el agua', 'El cambio de uso puede explicar el problema.')],
 [4, KW('Nombrá una mejora y una pérdida que puede traer que un campo se transforme en barrio.', 'Pensá en servicios y en naturaleza.', [['vivienda*', 'casa*', 'escuela', 'transporte', 'trabajo', 'luz', 'agua', 'servicio*'], ['árbol*', 'arbol*', 'suelo', 'animal*', 'verde', 'inund*', 'sombra', 'planta*', 'residuo*', 'basura']], 2, 'Todo cambio tiene dos caras.')]]

CAR = {
'1': [('En el plano de un paraje hay un símbolo de agua junto a uno de basural. ¿Qué información da esa vecindad y qué revisarías?', 'Que los residuos pueden afectar el agua; revisaría la distancia, la pendiente y si la usan para beber o regar.'),
      ('Inventá tres símbolos para un mapa ambiental y explicá por qué se entienden sin palabras.', 'Se esperan signos distintos entre sí y fáciles de reconocer, como una gota, un árbol y un triángulo de alerta.'),
      ('Observación: acompañado por un adulto, recorré dos cuadras y registrá tres recursos y tres problemas, con la calle donde están.', 'Ejemplo: recursos, árboles en una calle, una plaza y una canilla; problemas, un desagüe tapado, escombros y una pérdida de agua.'),
      ('Expediente, hoja 5: dibujá el plano de tu lugar, marcá lo que registraste y agregá las referencias y una flecha hacia el norte.', 'Se espera un plano legible con símbolos coherentes, referencias completas y orientación.')],
'2': [('Alguien escribe: «La zanja está sucia porque el vecino es descuidado». Separá la observación de la suposición.', 'Observación: la zanja está sucia. Suposición: que la causa es el descuido de ese vecino.'),
      ('Diseñá una prueba para comparar dos suelos. ¿Qué dejarías igual?', 'La cantidad de agua, el tiempo de espera, la altura desde donde se vierte y el tamaño de la superficie; solo cambia el lugar.'),
      ('Observación: en dos lugares de tu casa o vereda, volcá medio vaso de agua y mirá qué pasa durante un minuto. Anotá solo lo que ves.', 'Ejemplo: en la maceta el agua entró enseguida; en la baldosa quedó un charco que corrió hacia la calle.'),
      ('Expediente, hoja 6: armá una ficha de agua, suelo y aire de tu lugar, con una observación y una duda para cada uno.', 'Se espera una tabla con tres filas, observaciones descriptivas y preguntas que se puedan investigar.')],
'3': [('Convertí en abiertas estas preguntas: «¿Había árboles?» y «¿Se inundaba?».', '¿Cómo eran los árboles que había en la zona? ¿Qué pasaba cuando llovía mucho?'),
      ('¿Qué problema tiene preguntar «¿Verdad que antes se vivía mejor?» y cómo la reformularías?', 'Sugiere la respuesta. Se puede preguntar: ¿qué cosas cambiaron en la forma de vivir?'),
      ('Consulta: entrevistá a una persona adulta que conozca tu zona desde hace años. Pedile permiso y anotá tres cosas que cuente.', 'Ejemplo: había una quinta donde está la escuela, se juntaban a pescar y el asfalto llegó de grandes.'),
      ('Expediente, hoja 7: elegí una frase de la entrevista y clasificá qué parte es dato, recuerdo u opinión. Indicá cómo comprobarla.', 'Se espera la frase separada en sus partes y al menos una fuente para contrastarla, como una foto o un documento.')],
'4': [('Una foto vieja muestra eucaliptos donde hoy hay un supermercado. Nombrá una pérdida y una ganancia posibles.', 'Se perdió sombra y refugio de aves; se ganó acceso a compras y puestos de trabajo.'),
      ('¿Por qué no alcanza con un solo recuerdo para afirmar cómo era un lugar?', 'Porque la memoria es parcial y puede mezclar momentos; conviene contrastarla con otras fuentes.'),
      ('Observación: conseguí una foto antigua o pedí una descripción de un punto de tu zona y andá a mirarlo hoy con un adulto. Anotá tres diferencias.', 'Ejemplo: antes la calle era de tierra, ahora hay asfalto; había un baldío y hoy una casa; el árbol sigue.'),
      ('Expediente, hoja 8: hacé una línea de tiempo de tu lugar con al menos tres momentos y señalá de qué fuente salió cada uno.', 'Se espera una línea ordenada con tres hechos y su fuente: persona, foto o documento.')]}

armar_mision(2, 'Nivel jefe: investigá tu lugar', L, A, E, CAR)
