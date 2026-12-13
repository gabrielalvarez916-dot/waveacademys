# -*- coding: utf-8 -*-
# Tecnología II (Avanzado, Año 2) · Misiones 5 y 6 (COMÚN): lecciones, actividades, examen y carpeta. Misiones nuevas.
import sys, os, json
_aqui = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _aqui)
from tec1_3_4 import *
_base = open(os.path.join(_aqui, 'tec2_1_2.py'), encoding='utf-8').read()
exec(_base[_base.index("OP = lambda"):_base.index("YOG = ")])                     # ayudas de la lección
exec(_base[_base.index("def NUM("):_base.index("A1 = {")])                        # ayudas de actividades
RC = lambda modo: m('ruta_critica', modo=modo)
SC = lambda modo: m('sistemas_control', modo=modo)
def versiones(rotulo, *items): return m('versiones', rotulo=rotulo, items=[{'nombre': a, 'texto': b} for a, b in items])

ID = lambda modo: m('info_digital', modo=modo)
RD = lambda modo: m('redes_datos', modo=modo)

# ================================ MISIÓN 5 · Información digital ================================
L5 = {}
L5['1'] = {'temas': [
 T('Una imagen hecha de puntos', ID('pixeles'), m('info_digital_x'),
   ('Píxel', 'Un píxel es cada uno de los cuadraditos de color que, todos juntos, forman una imagen digital.'),
   'Para guardar una foto, el aparato la divide en una grilla muy fina y anota con un número el color de cada cuadradito. Cuantos más píxeles tiene la grilla, más detalle se conserva y más espacio ocupa el archivo. Por eso una foto chica ampliada en un cartel se ve cuadriculada.',
   ['La imagen se divide en una grilla.', 'Cada color se anota con un número.', 'Más píxeles: más detalle y más peso.']),
 T('El texto también son números', tabla('Una tabla de códigos para letras', ['Letra', 'Número', 'En 8 bits'], [['H', '72', '01001000'], ['O', '79', '01001111'], ['L', '76', '01001100'], ['A', '65', '01000001']], 'La palabra HOLA se guarda como 72, 79, 76, 65.'),
   unir('Uní cada contenido con lo que el aparato anota para guardarlo.', [['Un mensaje escrito', 'un número por cada letra'], ['Una fotografía', 'un color por cada píxel'], ['Una canción', 'medidas de la onda en el tiempo'], ['Un video', 'muchas imágenes seguidas y su sonido']]),
   ('Digitalizar', 'Se digitaliza un contenido cuando se lo reemplaza por cifras que una máquina logra almacenar y procesar.'),
   'Al apretar una tecla, lo que recibe la máquina es la posición de ese carácter dentro de una lista internacional. Como fabricantes distintos respetan la misma lista, lo que redactás en una tableta aparece idéntico en una notebook. Hasta el espacio en blanco y el punto ocupan un lugar propio.',
   ['Cada tecla envía una cifra.', 'La lista es compartida.', 'También cuentan espacios y signos.']),
 T('El sonido por muestras', ID('sonido'), ordena('Ordená lo que ocurre al grabar un audio con el teléfono.', ['La voz hace vibrar el aire', 'El micrófono produce una señal eléctrica', 'Se mide la señal muchas veces por segundo', 'Cada medida se anota como número', 'Los números se guardan en un archivo']),
   ('Muestreo', 'El muestreo es medir una señal continua cada cierto tiempo para representarla con una lista de números.'),
   'El sonido es una onda continua y no se puede guardar entera, así que se toman fotografías muy rápidas de su altura. Si se toman pocas, la copia pierde detalles y suena distinta. La música suele medirse más de cuarenta mil veces cada segundo, por eso el oído no nota los saltos.',
   ['Se mide a intervalos.', 'Pocas muestras: peor calidad.', 'Muchas muestras: más peso.'])],
 'recuerda': [
  R('Resolución', 'La resolución indica cuántos píxeles tiene una imagen a lo ancho y a lo alto.', '1920 por 1080.'),
  R('Código', 'Un código es un acuerdo sobre qué significa cada señal o cada número que se usa.', 'El 65 es la A.'),
  R('Analógico', 'Una información analógica varía de forma continua y puede tomar valores intermedios.', 'La voz en el aire.'),
  R('Archivo', 'Un archivo es un conjunto de números guardados con un nombre y un formato.', 'El archivo foto.jpg.')]}
L5['2'] = {'temas': [
 T('Dos estados alcanzan', m('senal_codigo'), eleg('Elegí qué permite entender el mensaje en cada caso.', [('Dos amigos acordaron que una toalla roja en el balcón significa «bajo en cinco».', ['El código acordado entre ellos', 'El color por sí mismo', 'El tamaño de la toalla'], 'Sin acuerdo no hay mensaje.'), ('Una luz de tablero parpadea y el conductor no sabe qué significa.', ['Le falta conocer el código', 'La luz no es una señal', 'La señal no llegó'], 'Ve la señal, no la entiende.')]),
   ('Bit', 'Un bit es la unidad mínima de información digital y solo puede valer cero o uno.'),
   'Las máquinas trabajan con dos estados porque son muy fáciles de distinguir: pasa corriente o no pasa, hay luz o no hay. Con un solo bit se contestan dos cosas. Al sumar más bits, las combinaciones se duplican: dos bits dan cuatro, tres dan ocho y ocho bits dan doscientas cincuenta y seis.',
   ['Solo existen 0 y 1.', 'Cada bit duplica las opciones.', 'Ocho bits forman un byte.']),
 T('Cuánto vale cada lugar', m('binario_lamparas'), m('binario_lugares_x'),
   ('Sistema binario', 'El sistema binario es la forma de escribir números usando solamente las cifras cero y uno.'),
   'En los números de todos los días cada lugar vale diez veces más que el de su derecha. En binario cada lugar vale el doble: uno, dos, cuatro, ocho y así sigue. Para saber qué número está escrito, se suman solamente los valores de los lugares que tienen un uno y se ignoran los que tienen cero.',
   ['El lugar de la derecha vale 1.', 'Cada lugar vale el doble.', 'Se suman los lugares con 1.']),
 T('Del número de siempre al binario', m('binario_pasar'), m('binario_conv', modo='a_binario'),
   ('Byte', 'Un byte es un grupo de ocho bits y permite representar doscientas cincuenta y seis combinaciones.'),
   'Para escribir en binario un número conocido se lo divide por dos, una y otra vez, anotando lo que sobra en cada división. El resto siempre es cero o uno, porque al dividir por dos no puede sobrar otra cosa. Cuando el cociente llega a cero, los restos se leen de abajo hacia arriba.',
   ['Dividir por 2 y anotar el resto.', 'Seguir hasta cociente 0.', 'Leer los restos de abajo hacia arriba.'])],
 'recuerda': [
  R('Combinación', 'Una combinación es cada forma distinta de ordenar ceros y unos en un grupo.', '101 es una.'),
  R('Cociente', 'El cociente es el resultado de una división, sin contar lo que sobra de ella.', '13 ÷ 2 da 6.'),
  R('Resto', 'El resto es lo que sobra de una división cuando no se puede repartir más.', 'Sobra 1.'),
  R('Valor de posición', 'El valor de posición es cuánto vale una cifra según el lugar que ocupa.', 'En 100₂ el 1 vale 4.')]}
L5['3'] = {'temas': [
 T('Copiar sin perder calidad', ID('copias'), clas('¿La copia sale idéntica o pierde calidad respecto del original?', ['Idéntica', 'Pierde calidad'], [['Copiar una foto a un pendrive', 0], ['Mandar el archivo original por cable', 0], ['Duplicar una carpeta en la computadora', 0], ['Fotocopiar una fotocopia', 1], ['Grabar con el teléfono otra pantalla', 1], ['Comprimir muchas veces una misma foto', 1]]),
   ('Copia digital', 'Una copia digital repite exactamente los mismos números del archivo original, sin agregar ni quitar nada.'),
   'Al copiar un archivo no se vuelve a dibujar la imagen ni a grabar la canción: se transcriben sus números. Si todos llegan bien, la copia número cien es igual a la primera. Cambia cuando se vuelve a capturar, por ejemplo sacando una foto a otra foto, porque ahí se mide todo de nuevo.',
   ['Se copian los números.', 'Volver a capturar degrada.', 'Los soportes pueden fallar.']),
 T('El ruido en el camino', m('ruido_senal'), unir('Uní cada problema al enviar datos con la forma de resolverlo.', [['Llega un paquete dañado', 'pedir que se envíe otra vez'], ['No se sabe si llegó', 'esperar una confirmación'], ['Hay interferencia en un canal', 'cambiar de canal'], ['El archivo es demasiado grande', 'partirlo en partes']]),
   ('Ruido', 'El ruido es cualquier alteración que se mete en la señal mientras viaja y la deforma.'),
   'En el viaje, una señal puede mezclarse con interferencias y algún cero llegar convertido en uno. Los sistemas digitales lo descubren porque envían, junto con los datos, una cuenta de control. Si la cuenta no coincide al llegar, se pide esa parte de nuevo y el archivo termina completo.',
   ['La señal se puede alterar.', 'Se revisa con una cuenta de control.', 'La parte dañada se vuelve a pedir.']),
 T('Cuánto pesa lo que guardamos', m('planilla_calculo', caso={'cols': ['Contenido', 'Cantidad', 'MB cada uno'], 'filas': [['fotos', '200', '3'], ['videos', '4', '500']], 'formulas': [{'col': 'MB', 'fila': 0, 'f': '=B2*C2', 'v': '600', 'txt': 'Doscientas fotos de 3 MB.'}, {'col': 'MB', 'fila': 1, 'f': '=B3*C3', 'v': '2000', 'txt': 'Cuatro videos de 500 MB.'}, {'col': 'Total MB', 'fila': 1, 'f': '=D2+D3', 'v': '2600', 'txt': 'Todo junto: unos 2,6 GB.'}]}),
   eleg('Elegí la mejor decisión de almacenamiento en cada situación.', [('Quedan 1000 MB libres y hay que guardar 300 fotos de 4 MB cada una.', ['No entran todas: hacen falta 1200 MB', 'Entran sobradas', 'Entran justas'], '300 por 4.'), ('Un trabajo importante está guardado solamente en el teléfono.', ['Hacer una copia en otro lugar', 'Borrarlo para que no ocupe', 'No hacer nada'], 'Un solo soporte es un riesgo.')]),
   ('Capacidad de almacenamiento', 'La capacidad de almacenamiento es la cantidad de datos que un soporte puede guardar como máximo.'),
   'El tamaño de los archivos se mide en bytes: mil kilobytes forman aproximadamente un megabyte y mil megabytes un gigabyte. Un video ocupa muchísimo más que una foto porque son muchas imágenes por segundo. Antes de guardar conviene multiplicar la cantidad por el peso de cada uno y compararlo con el espacio libre.',
   ['KB, MB y GB miden el tamaño.', 'El video es lo más pesado.', 'Comparar con el espacio libre.'])],
 'recuerda': [
  R('Comprimir', 'Comprimir es achicar un archivo, a veces descartando detalles que casi no se notan.', 'Un MP3.'),
  R('Copia de seguridad', 'La copia de seguridad es un duplicado guardado en otro lugar por si falla el original.', 'En la nube.'),
  R('Gigabyte', 'Un gigabyte es una unidad de tamaño que equivale aproximadamente a mil megabytes.', 'Unas 300 fotos.'),
  R('Soporte', 'Un soporte es el objeto o equipo físico donde quedan guardados los datos.', 'Un pendrive.')]}
L5['4'] = {'temas': [
 T('Un aparato, muchos medios', m('antes_despues', caso='Contarle a la familia cómo estuvo un viaje', filas=[['Sacar fotos', 'cámara y rollo', 'teléfono', 'La foto se ve en el momento y no hay que revelarla.'], ['Contar lo que pasó', 'carta por correo', 'audio o mensaje', 'El relato llega en segundos en vez de días.'], ['Mostrar el lugar', 'mapa de papel', 'mapa en pantalla', 'Además se puede compartir el recorrido hecho.']], fin=['Tres tareas, un solo aparato.', 'Se ganó rapidez, pero todo depende ahora de la batería y la señal.']),
   clas('¿Qué función del teléfono reemplaza a cada aparato de antes?', ['Imagen', 'Sonido'], [['La cámara de rollo', 0], ['El álbum de fotos', 0], ['El proyector de diapositivas', 0], ['La radio portátil', 1], ['El grabador de casetes', 1], ['El tocadiscos', 1]]),
   ('Convergencia', 'La convergencia es la unión de funciones de distintos medios en un mismo aparato o red.'),
   'Antes cada medio necesitaba su propio aparato y su propio soporte: rollo para la foto, casete para el audio, papel para la carta. Como hoy todo se convierte en bits, un mismo equipo puede capturar, guardar, mostrar y enviar cualquiera de esos contenidos sin cambiar de máquina.',
   ['Todo se vuelve bits.', 'Un equipo hace varias tareas.', 'Los medios se combinan.']),
 T('Seguir una videollamada', reco('Una videollamada con una abuela', '📱', ['Capturar', '🎥', 'la cámara y el micrófono toman imagen y voz', 'señales'], ['Convertir', '🔢', 'se transforman en números y se comprimen', 'bits'], ['Enviar', '📡', 'viajan en paquetes por la red', 'transmisión'], ['Reproducir', '🖥️', 'el otro equipo arma imagen y sonido', 'pantalla y parlante']),
   ordena('Ordená el camino de una foto desde que se saca hasta que la ve un amigo.', ['La cámara capta la luz', 'Se convierte en píxeles numerados', 'Se comprime el archivo', 'Viaja por la red', 'El otro teléfono la muestra']),
   ('Multimedia', 'Se llama multimedia al contenido que combina texto, imagen, sonido y video en una misma presentación.'),
   'En una videollamada ocurren a la vez casi todas las cosas que estudiamos: se capturan imagen y sonido, se convierten en números, se comprimen para que pesen menos y se envían en paquetes. Si la conexión es lenta, el sistema baja la calidad de la imagen para que la conversación no se corte.',
   ['Capturar y convertir.', 'Comprimir y enviar.', 'Reconstruir del otro lado.']),
 T('Lo que se gana y lo que se arriesga', tabla('Todo en el teléfono', ['Ventaja', 'Riesgo'], [['Se lleva un solo aparato', 'si se pierde, se pierde todo'], ['Se comparte al instante', 'algo privado puede difundirse'], ['Ocupa poco lugar', 'depende de la batería'], ['Se actualiza solo', 'un equipo viejo queda afuera']], 'Conviene decidir qué se guarda y dónde.'),
   unir('Uní cada riesgo de tener todo en un aparato con una medida razonable.', [['Perder el teléfono', 'tener copia de las fotos'], ['Quedarse sin batería', 'anotar los teléfonos urgentes'], ['Que otra persona lo abra', 'bloquear la pantalla'], ['Distraerse todo el tiempo', 'silenciar avisos al estudiar']]),
   ('Dependencia tecnológica', 'Hay dependencia tecnológica cuando una actividad no puede hacerse si falla un aparato o un servicio.'),
   'Reunir todo en un equipo es cómodo, pero concentra los riesgos. Una batería agotada deja al mismo tiempo sin mapa, sin dinero digital y sin forma de avisar. Por eso es razonable pensar de antemano qué información conviene tener también en otro lugar o anotada en papel.',
   ['Comodidad y riesgo juntos.', 'Proteger el acceso.', 'Tener un plan alternativo.'])],
 'recuerda': [
  R('Dispositivo', 'Un dispositivo es un aparato que recibe, procesa, guarda o muestra información digital.', 'Una tableta.'),
  R('Medio', 'Un medio es la forma en que se comunica un contenido, como la radio o la prensa.', 'La televisión.'),
  R('Sincronizar', 'Sincronizar es mantener iguales los datos guardados en dos o más aparatos.', 'La agenda compartida.'),
  R('Capturar', 'Capturar es tomar información del mundo mediante un sensor, una cámara o un micrófono.', 'Grabar un audio.')]}

A5 = {
'1': [
 MC('[[pixeles:0110/1001/1001/0110]] Mirá la imagen de píxeles. Si se amplía mucho, ¿qué se va a notar?', ['Los cuadraditos que la forman', 'Más detalles que antes', 'Colores nuevos'], 'Los cuadraditos que la forman', 'No hay más información que esa grilla.', 'analizar'),
 NUM('[[esquema]] Un dibujo de píxeles mide 20 de ancho por 15 de alto. ¿Cuántos píxeles tiene en total?', '300', '20 por 15 es 300.'),
 UNI('[[causas]] En la radio de la escuela graban un programa. Uní cada cosa que hacen con lo que ocurre con la voz.', [('Hablar frente al micrófono', 'la voz se vuelve señal eléctrica'), ('Medirla muchas veces por segundo', 'queda una lista de números'), ('Medirla muy pocas veces', 'la copia suena distinta'), ('Guardar la lista', 'se forma un archivo de audio')], 'De una onda continua a un archivo.', 'analizar'),
 KWIA('Una imagen chiquita bajada de internet se imprime para un cartel y sale borrosa. Explicá por qué y qué harías.', 'Debe explicar que la imagen tiene pocos píxeles y al agrandarla no aparece detalle nuevo, y que hay que usar una con más resolución.', 'Falta resolución: conviene una imagen con más píxeles.')],
'2': [
 MC('[[binario:6]] Mirá los ocho bits encendidos y apagados. ¿Qué número representan?', ['6', '12', '3'], '6', '4 más 2 es 6.'),
 SA('[[armar_bits:21]] Prendé los bits necesarios para formar el número 21 en binario.', ['21'], '16 más 4 más 1 es 21.'),
 LIN('[[error]] Tocá la frase equivocada sobre el sistema binario.', ['Solo usa las cifras 0 y 1.', 'Cada lugar vale el doble que el de su derecha.', 'Con tres bits hay ocho combinaciones.', 'El número 102 está escrito en binario.'], [3], 'El 2 no existe en binario.'),
 MS('[[chequeo]] ¿Cuáles de estos números binarios valen más que cuatro?', ['101', '110', '011', '1000'], ['101', '110', '1000'], 'Valen 5, 6 y 8; el otro vale 3.')],
'3': [
 NUM('[[esquema]] Quedan 800 MB libres. Se guardan 100 fotos de 3 MB. ¿Cuántos MB quedan?', '500', '800 menos 300 es 500.'),
 MC('[[grafico_barras:texto=1,foto=4,canción=5,video=90,valores]] El gráfico muestra MB de cuatro archivos. ¿Cuál conviene mover primero para liberar espacio?', ['video', 'canción', 'texto'], 'video', 'Es, por lejos, el más pesado.', 'analizar'),
 CLA('[[balanza]] Para entregar un video por mensaje, el grupo duda entre comprimirlo o no. Pesá cada argumento.', ['A favor', 'En contra'], [('El archivo se envía más rápido', 'A favor'), ('Ocupa menos lugar en el teléfono', 'A favor'), ('La imagen puede perder nitidez', 'En contra'), ('Los textos chicos pueden no leerse', 'En contra')], 'Comprimir es un intercambio.', 'analizar'),
 UNI('[[causas]] Uní cada situación con lo que pasó con los datos.', [('La foto llegó más borrosa', 'la aplicación la comprimió'), ('El audio se entrecorta', 'se perdieron paquetes'), ('El archivo no abre', 'la copia quedó incompleta'), ('No entra en el pendrive', 'pesa más que la capacidad')], 'Cada síntoma tiene su causa.', 'analizar')],
'4': [
 MEM('Uní cada tarea de un periodista actual con la función del teléfono que usa.', [('Entrevistar a una vecina', 'grabador de voz'), ('Registrar la inundación', 'cámara'), ('Escribir la nota', 'editor de texto'), ('Llegar al lugar', 'mapa')], 'Un aparato reúne varias herramientas.'),
 ORD('[[etapas]] Ordená cómo se publica un video de la feria en el canal de la escuela.', ['Filmar los puestos', 'Recortar y unir las tomas', 'Comprimir el archivo final', 'Subirlo al canal', 'Verlo desde otro aparato'], 'Cada paso usa lo que dejó el anterior.'),
 CLA('[[esquema]] ¿Es una ventaja o un riesgo de reunir todo en una tableta escolar?', ['Ventaja', 'Riesgo'], [('Los apuntes y los libros van juntos', 'Ventaja'), ('Se pueden buscar palabras al instante', 'Ventaja'), ('Si se rompe no hay apuntes', 'Riesgo'), ('Los avisos interrumpen la lectura', 'Riesgo')], 'La convergencia tiene las dos caras.', 'analizar'),
 KWIA('Alguien dice que la radio desapareció porque ahora se escucha en el teléfono. ¿Estás de acuerdo? Justificá.', 'Debe distinguir el medio del aparato: la radio como medio sigue existiendo, cambió el dispositivo y la forma de recibirla.', 'Cambió el aparato, no el medio.')],
'5': [
 MC('[[morse:SOL]] Mirá la palabra escrita en puntos y rayas. ¿Qué dice?', ['SOL', 'SAL', 'SUR'], 'SOL', 'Se lee letra por letra con la tabla.'),
 NUM('[[etapas]] Con un bit hay dos combinaciones y cada bit más las duplica. ¿Cuántas hay con cinco bits?', '32', '2, 4, 8, 16 y 32.'),
 CLA('Para el álbum digital del curso, ubicá cada archivo según lo que guarda.', ['Imagen', 'Sonido'], [('paseo.jpg', 'Imagen'), ('mapa.png', 'Imagen'), ('saludo.mp3', 'Sonido'), ('coro.wav', 'Sonido')], 'La extensión indica el formato.'),
 MS('[[chequeo]] Antes de borrar las fotos del teléfono para liberar espacio, ¿qué conviene hacer?', ['Copiarlas a otro soporte', 'Comprobar que la copia abre', 'Revisar cuáles se quieren conservar', 'Borrar primero y mirar después'], ['Copiarlas a otro soporte', 'Comprobar que la copia abre', 'Revisar cuáles se quieren conservar'], 'Primero se asegura y después se borra.')]}

E5 = [
 [1, MC('Una foto de un paisaje se ve cuadriculada al proyectarla en la pared. ¿Qué le falta?', ['Más píxeles', 'Más volumen', 'Más batería'], 'Más píxeles', 'Falta resolución.', 'analizar')],
 [1, UNI('Uní cada contenido con la forma en que se convierte en números.', [('Una carta', 'un número por carácter'), ('Un dibujo', 'un color por cuadradito'), ('Un canto', 'medidas repetidas en el tiempo')], 'Todo termina en números.')],
 [1, TF('Medir un sonido muy pocas veces por segundo lo representa mejor que medirlo muchas veces.', 'Falso', 'Con pocas muestras se pierde detalle.', 'analizar')],
 [2, NUM('¿Qué número decimal representa el número binario 1010? Escribilo con cifras comunes.', '10', '8 más 2 es 10.')],
 [2, SA('Escribí en binario el número siete, usando solamente ceros y unos.', ['111', '0111', '00000111'], '4 más 2 más 1 es 7.')],
 [2, MC('Con cuatro bits, ¿cuántas combinaciones distintas de ceros y unos se pueden formar?', ['16', '8', '4'], '16', 'Cada bit duplica.')],
 [3, MC('Se copia cinco veces seguidas el mismo archivo de texto sin errores. ¿Cómo es la quinta copia?', ['Igual al original', 'Un poco más borrosa', 'La mitad de grande'], 'Igual al original', 'Se copian los números.', 'analizar')],
 [3, NUM('Hay que guardar 50 canciones de 4 MB cada una. ¿Cuántos MB hacen falta?', '200', '50 por 4 es 200.')],
 [3, KW('Explicá qué hace un sistema cuando una parte del archivo llega alterada por el ruido.', 'Pensá en cómo se entera y qué pide.', [['control', 'revis*', 'compar*', 'detect*', 'verific*', 'cuenta'], ['pide', 'reenv*', 'vuelve*', 'otra vez', 'de nuevo', 'repet*']], 2, 'Detecta el error y pide la parte otra vez.', 'analizar')],
 [4, MC('¿Cuál de estos casos muestra convergencia de medios en un solo aparato?', ['Ver una película y leer el diario en la misma tableta', 'Escuchar la radio en una radio a pilas', 'Escribir una carta con lapicera'], 'Ver una película y leer el diario en la misma tableta', 'Reúne varios medios.')],
 [4, ORD('Ordená el recorrido de la voz en una llamada entre dos teléfonos.', ['Hablar al micrófono', 'Convertir la voz en números', 'Enviar los datos por la red', 'Reconstruir el sonido en el parlante'], 'De la voz a los bits y de vuelta.')],
 [4, TF('Guardar todo en un único aparato hace que una sola falla afecte muchas actividades.', 'Verdadero', 'Los riesgos se concentran.', 'analizar')],
 [4, KW('Una familia guarda sus fotos solamente en un teléfono. Proponé qué deberían hacer y por qué.', 'Pensá en pérdidas y copias.', [['copia*', 'respald*', 'otro', 'nube', 'pendrive', 'disco', 'computadora'], ['perd*', 'rompe*', 'roba*', 'falla*', 'borr*', 'recuper*', 'segur*']], 2, 'Una copia en otro lugar protege los recuerdos.', 'aplicar')]]

# ================================ MISIÓN 6 · Transmisión de datos y seguridad ================================
L6 = {}
L6['1'] = {'temas': [
 T('Por dónde viajan los datos', RD('medios'), unir('Uní cada medio de transmisión con lo que viaja por él.', [['Cable de cobre', 'señales eléctricas'], ['Fibra óptica', 'pulsos de luz'], ['Wifi', 'ondas de radio'], ['Cable coaxil', 'señal eléctrica protegida por una malla']]),
   ('Medio de transmisión', 'El medio de transmisión es el camino físico por el que viaja la señal desde un punto a otro.'),
   'Los datos siempre viajan por algún camino. En un cable de cobre van como señales eléctricas; el coaxil agrega una malla que protege de interferencias. La fibra óptica guía luz por un hilo de vidrio y llega muy lejos. La radio no necesita cable y permite moverse, pero las paredes la debilitan.',
   ['Cobre y coaxil: electricidad.', 'Fibra: luz.', 'Radio: ondas sin cable.']),
 T('La señal se debilita', m('repetidora'), m('repetidora_x'),
   ('Repetidor', 'Un repetidor es un equipo que recibe una señal debilitada y la vuelve a enviar con fuerza.'),
   'Ninguna señal viaja para siempre: con la distancia pierde fuerza, y los obstáculos la debilitan todavía más. Si llega demasiado débil, el receptor no puede distinguir los ceros de los unos. Por eso se colocan antenas o repetidores antes de ese punto, como cuando el wifi no alcanza el fondo de la casa.',
   ['Con la distancia se pierde fuerza.', 'Los obstáculos debilitan.', 'El repetidor va donde todavía se entiende.']),
 T('Elegir el medio', tabla('Qué conviene en cada lugar', ['Necesidad', 'Medio'], [['Unir dos ciudades con muchos datos', 'fibra óptica'], ['Moverse por la casa con el celular', 'wifi'], ['Campo aislado sin cableado', 'enlace de radio o satélite'], ['Computadora fija junto al módem', 'cable de red']], 'Se mira distancia, cantidad de datos, movilidad y costo.'),
   eleg('Elegí el medio que resuelve mejor cada situación.', [('Una biblioteca quiere que las personas se conecten desde cualquier mesa.', ['Wifi', 'Un cable por persona', 'Una antena de televisión'], 'Hace falta moverse.'), ('Dos hospitales lejanos necesitan intercambiar estudios muy pesados.', ['Fibra óptica', 'Señales de humo', 'Un parlante'], 'Mucha capacidad y distancia.')]),
   ('Cobertura', 'La cobertura es la zona donde una señal llega con fuerza suficiente como para poder usarse.'),
   'No existe un medio que sea el mejor para todo. El cable es estable pero ata el equipo a un lugar; la radio da libertad y se ve afectada por paredes y otras señales; la fibra transporta muchísimo, aunque instalarla cuesta. La decisión sale de comparar lo que se necesita con lo que se puede pagar.',
   ['Distancia y cantidad de datos.', 'Movilidad.', 'Costo de instalación.'])],
 'recuerda': [
  R('Interferencia', 'La interferencia es otra señal o fuente que se mezcla y perturba la transmisión.', 'Un microondas cerca.'),
  R('Antena', 'Una antena es el elemento que emite o recibe ondas de radio por el aire.', 'La del módem.'),
  R('Módem', 'El módem es el equipo que conecta la red de la casa con la del proveedor.', 'La caja de internet.'),
  R('Inalámbrico', 'Un enlace inalámbrico transmite datos sin cables, usando ondas que viajan por el aire.', 'El bluetooth.')]}
L6['2'] = {'temas': [
 T('Redes cercanas y lejanas', RD('alcance'), clas('¿Es una red local o una red de gran alcance?', ['Red local', 'Gran alcance'], [['Las computadoras de un aula', 0], ['La impresora y la notebook de casa', 0], ['Los equipos de una biblioteca', 0], ['Internet', 1], ['La red que une sucursales de dos países', 1], ['Los cables submarinos entre continentes', 1]]),
   ('Alcance', 'El alcance es la distancia hasta la que una red o una señal puede comunicar equipos.'),
   'Cuando los equipos están en una misma casa o escuela forman una red local, rápida y administrada por quien la armó. Para unir lugares muy distantes se usan redes grandes, con cables submarinos, fibra y satélites. Internet es la unión de una enorme cantidad de redes, cada una con sus responsables.',
   ['Local: casa o escuela.', 'Gran alcance: ciudades y países.', 'Internet une muchas redes.']),
 T('Calcular cuánto tarda', m('planilla_calculo', caso={'cols': ['Archivo', 'Tamaño MB', 'MB por segundo'], 'filas': [['apunte', '20', '10'], ['video', '600', '10']], 'formulas': [{'col': 'Segundos', 'fila': 0, 'f': '=B2/C2', 'v': '2', 'txt': 'Se divide el tamaño por lo que pasa cada segundo.'}, {'col': 'Segundos', 'fila': 1, 'f': '=B3/C3', 'v': '60', 'txt': 'El video tarda un minuto.'}], 'cambio': {'fila': 1, 'col': 2, 'nuevo': '30', 'v': ['2', '20'], 'txt': 'Con una conexión de <b>30</b> MB por segundo, el mismo video tarda <b>20 segundos</b>.'}}),
   eleg('Elegí el tiempo que tarda cada descarga.', [('Un archivo de 90 MB baja a 3 MB cada segundo sin interrupciones.', ['30 segundos', '270 segundos', '3 segundos'], '90 dividido 3.'), ('Un juego de 1200 MB baja a 20 MB cada segundo.', ['60 segundos', '24000 segundos', '12 segundos'], '1200 dividido 20.')]),
   ('Velocidad de transmisión', 'La velocidad de transmisión es la cantidad de datos que pasan por una conexión en cada segundo.'),
   'Para estimar una descarga se divide el tamaño del archivo por la velocidad. Hay que mirar las unidades: los proveedores anuncian megabits y los archivos se miden en megabytes, que son ocho veces más grandes. Una conexión de 80 megabits mueve, como mucho, 10 megabytes por segundo.',
   ['Tiempo: tamaño dividido velocidad.', 'MB no es lo mismo que Mb.', '8 bits forman 1 byte.']),
 T('Capacidad compartida', m('antes_despues', caso='La misma conexión, antes y después de que lleguen tres primos', filas=[['Videollamada', 'se ve nítida', 'se congela a ratos', 'La llamada ahora comparte la conexión con otros.'], ['Bajar un apunte', 'tarda 5 segundos', 'tarda 20 segundos', 'Cada aparato recibe una parte más chica.'], ['Jugar en línea', 'responde al instante', 'responde con retraso', 'La demora aparece cuando todos piden datos a la vez.']], fin=['La conexión es la misma; cambió cuántos la usan.', 'Para mejorar se puede turnar lo pesado o priorizar la llamada.']), unir('Uní cada característica de una conexión con lo que se nota al usarla.', [['Poco alcance', 'sin señal en el patio'], ['Poca velocidad', 'las descargas tardan mucho'], ['Poca capacidad', 'se traba cuando todos se conectan'], ['Mucha demora', 'en una llamada se pisan al hablar']]),
   ('Capacidad', 'La capacidad de un canal es la cantidad máxima de datos que puede transportar a la vez.'),
   'Una conexión puede imaginarse como una calle: la velocidad es lo que avanza cada auto y la capacidad, cuántos carriles hay. Cuando muchos aparatos usan la misma red, se reparten esos carriles y cada uno recibe menos. Por eso una videollamada se traba si al mismo tiempo se descargan juegos.',
   ['La red se comparte.', 'Más usuarios, menos para cada uno.', 'Priorizar ayuda.'])],
 'recuerda': [
  R('Megabit', 'El megabit es una unidad de datos que se usa para anunciar velocidades de conexión.', '100 Mb por segundo.'),
  R('Megabyte', 'El megabyte se usa para medir archivos y equivale a ocho megabits.', 'Una foto de 3 MB.'),
  R('Latencia', 'La latencia es la demora que tarda un dato en llegar de un punto a otro.', 'El eco en una llamada.'),
  R('Router', 'El router es el equipo que decide por dónde seguir enviando cada paquete de datos.', 'El de casa.')]}
L6['3'] = {'temas': [
 T('Sin reglas no hay mensaje', RD('protocolos'), eleg('Elegí qué regla falta en cada comunicación.', [('En una radio, dos personas hablan a la vez y ninguna escucha a la otra.', ['Cómo tomar turnos para hablar', 'Un equipo más caro', 'Hablar más fuerte'], 'Falta acordar turnos.'), ('Un equipo manda datos en un formato que el otro no sabe leer.', ['Acordar un formato común', 'Repetir muchas veces', 'Apagar y prender'], 'Deben compartir el código.')]),
   ('Protocolo', 'Un protocolo es un conjunto de reglas acordadas que permite que dos equipos se entiendan al comunicarse.'),
   'Para conversar hacen falta acuerdos: en qué idioma, quién empieza, cómo avisar que se terminó y qué hacer si algo no se oyó. Los equipos necesitan lo mismo, escrito con precisión. Gracias a que fabricantes distintos respetan los mismos protocolos, un teléfono puede comunicarse con una computadora de otra marca.',
   ['Un idioma común.', 'Turnos y avisos.', 'Qué hacer ante un error.']),
 T('Los pasos de un envío', reco('Mandar un archivo grande', '📨', ['Saludar', '👋', 'un equipo pregunta si el otro está listo', 'conexión'], ['Partir', '✂️', 'el archivo se divide en paquetes numerados', 'orden'], ['Enviar', '🚚', 'cada paquete lleva la dirección de destino', 'viaje'], ['Confirmar', '✅', 'el receptor avisa cuáles llegaron bien', 'control']),
   ordena('Ordená cómo se envían los paquetes siguiendo un protocolo.', ['Pedir conexión', 'Recibir la respuesta de que está listo', 'Enviar los paquetes numerados', 'Confirmar los que llegaron', 'Reenviar el que faltó']),
   ('Paquete', 'Un paquete es una porción de los datos que viaja con su dirección y su número de orden.'),
   'Los archivos grandes no viajan enteros por la red. Se cortan en paquetes que pueden seguir caminos distintos y llegar desordenados. Como cada uno está numerado, el destino los acomoda y detecta si falta alguno. Entonces pide solo ese, en lugar de empezar todo de nuevo, y así se ahorra tiempo y capacidad.',
   ['Se parte y se numera.', 'Cada uno viaja con dirección.', 'Se reordena al llegar.']),
 T('Cuando algo no llega', m('ruido_senal'), clas('¿La frase describe un protocolo que respeta las reglas o un problema?', ['Cumple la regla', 'Problema'], [['El receptor confirma lo recibido', 0], ['Se pide de nuevo el paquete perdido', 0], ['Cada paquete lleva su número', 0], ['Nadie avisa que faltó una parte', 1], ['Los dos equipos transmiten a la vez sin turnos', 1], ['Se envía sin dirección de destino', 1]]),
   ('Confirmación', 'La confirmación es el aviso que devuelve el receptor para informar qué parte llegó correctamente.'),
   'Un buen protocolo prevé que algo puede salir mal. Si quien envía no recibe la confirmación en cierto tiempo, supone que el paquete se perdió y lo manda otra vez. Es lo mismo que repetir un número por teléfono para que la otra persona verifique que lo anotó bien.',
   ['Sin confirmación, se reenvía.', 'Se verifica lo entendido.', 'El error se corrige a tiempo.'])],
 'recuerda': [
  R('Dirección IP', 'La dirección IP es el número que identifica a un equipo dentro de una red.', 'La impresora tiene la 192.168.0.10.'),
  R('Servidor', 'Un servidor es una computadora o programa que responde los pedidos de otros equipos.', 'El de un correo.'),
  R('HTTPS', 'HTTPS es un protocolo para navegar que además cifra lo que se envía y recibe.', 'El candado del navegador.'),
  R('Navegador', 'El navegador es el programa que pide páginas web y las muestra en pantalla.', 'El de la computadora.')]}
L6['4'] = {'temas': [
 T('Escribir para que solo lea quien debe', m('cifrado_claves', modo='cifrado'), ordena('Ordená lo que pasa cuando dos amigos se mandan un mensaje cifrado.', ['Acordar en privado la clave', 'Escribir el mensaje', 'Cifrarlo con la clave', 'Enviar los signos cifrados', 'Descifrarlo con la misma clave']),
   ('Cifrado', 'El cifrado transforma un mensaje para que solo pueda leerlo quien tiene la clave correcta.'),
   'Como los paquetes pasan por equipos ajenos, alguien podría mirarlos en el camino. Cifrar no impide que los vean, pero hace que solo vean signos sin sentido. El ejemplo de correr letras sirve para entender la idea; los cifrados reales usan cálculos muchísimo más difíciles de romper.',
   ['Se transforma el mensaje.', 'La clave permite volver atrás.', 'Sin clave no se entiende.']),
 T('Reconocer un engaño', m('seguridad_diaria', modo='phishing'), m('seguridad_diaria_x'),
   ('Phishing', 'El phishing es un engaño que imita a alguien confiable para conseguir contraseñas, datos o dinero.'),
   'La mejor cerradura no sirve si la persona entrega la llave. Muchos ataques no rompen ningún cifrado: mandan un mensaje urgente, con un premio o una amenaza, para que la víctima escriba su contraseña en una página falsa. Ante la duda, se entra al sitio por el camino habitual y se consulta con una persona adulta.',
   ['Apura o promete premios.', 'Pide datos o claves.', 'Se verifica por otro camino.']),
 T('Contraseñas que resisten', m('cifrado_claves', modo='claves'), unir('Uní cada hábito con el riesgo que evita.', [['Usar una clave distinta en cada sitio', 'que una filtración abra todo'], ['Elegir una frase larga', 'que la adivinen probando'], ['Activar un segundo paso', 'que alcance con robar la clave'], ['No compartirla por chat', 'que quede guardada en otro teléfono']]),
   ('Contraseña', 'Una contraseña es una clave secreta que demuestra que la cuenta le pertenece a quien la escribe.'),
   'La longitud pesa más que los símbolos raros: cada carácter agregado multiplica las combinaciones que un atacante tendría que probar. Una frase inventada de varias palabras es fácil de recordar y difícil de adivinar. El nombre de la mascota o la fecha de cumpleaños no sirven, porque otras personas los conocen.',
   ['Larga y distinta en cada sitio.', 'Sin datos personales.', 'Con segundo paso si se puede.'])],
 'recuerda': [
  R('Clave', 'La clave es el dato secreto que permite cifrar un mensaje o volver a leerlo.', 'Correr 3 letras.'),
  R('Verificación en dos pasos', 'La verificación en dos pasos pide una segunda prueba además de la contraseña.', 'Un código al teléfono.'),
  R('Actualización', 'Una actualización es una versión nueva de un programa que suele corregir fallas de seguridad.', 'La del sistema.'),
  R('Dato personal', 'Un dato personal es información que permite identificar o ubicar a una persona.', 'La dirección.')]}

A6 = {
'1': [
 MEM('Uní cada situación del club con el medio de transmisión que usa.', [('La cámara conectada al grabador', 'cable coaxil'), ('El celular en la cancha', 'ondas de radio'), ('El enlace que llega desde la ciudad', 'fibra óptica'), ('El teléfono fijo de la secretaría', 'cable de cobre')], 'Cada lugar pide su camino.'),
 CLA('[[balanza]] En la sala de computación discuten si usar cable o wifi. Pesá cada argumento para el cable.', ['A favor del cable', 'En contra del cable'], [('La conexión es más estable', 'A favor del cable'), ('Las paredes no lo afectan', 'A favor del cable'), ('No deja mover las máquinas', 'En contra del cable'), ('Hay que tender cables por el piso', 'En contra del cable')], 'Se elige según el uso.', 'analizar'),
 LIN('[[error]] Tocá la frase equivocada sobre los medios de transmisión.', ['La fibra óptica lleva pulsos de luz.', 'El cobre lleva señales eléctricas.', 'El wifi necesita un cable hasta el celular.', 'Una pared puede debilitar la señal de radio.'], [2], 'El wifi usa ondas, sin cable.'),
 KWIA('En el fondo de una casa la señal de wifi casi no llega. Explicá la causa y proponé dos soluciones.', 'Debe mencionar la distancia o las paredes, y proponer mover el router, sumar un repetidor o usar un cable.', 'La señal se debilita: se acorta el camino o se la retransmite.')],
'2': [
 NUM('[[esquema]] Un archivo de 240 MB se descarga a 8 MB por segundo. ¿Cuántos segundos tarda?', '30', '240 dividido 8 es 30.'),
 NUM('[[etapas]] Una conexión anuncia 40 megabits por segundo. ¿Cuántos megabytes mueve, como máximo, cada segundo?', '5', '40 dividido 8 es 5.'),
 MC('[[grafico_barras:solo=50,dos=25,cinco=10,valores]] El gráfico muestra la velocidad que recibe cada aparato según cuántos se conectan. ¿Qué se concluye?', ['La capacidad se reparte entre los conectados', 'Cada aparato nuevo acelera la red', 'La velocidad no depende de nada'], 'La capacidad se reparte entre los conectados', 'A más aparatos, menos para cada uno.', 'analizar'),
 UNI('[[causas]] Uní cada queja de una familia con lo que conviene revisar.', [('En el patio no hay señal', 'el alcance'), ('La película tarda en bajar', 'la velocidad'), ('Anda mal solo de noche', 'cuántos aparatos la usan'), ('En el juego hay retraso', 'la demora de la conexión')], 'Cada problema mira una característica distinta.', 'analizar')],
'3': [
 ORD('[[etapas]] Ordená el pedido de una página web desde el navegador.', ['Escribir la dirección', 'El pedido viaja al servidor', 'El servidor responde con la página', 'El navegador la muestra'], 'Primero se pide, después se responde.'),
 CLA('[[esquema]] ¿Cada regla indica cómo empezar, cómo seguir o qué hacer ante un error?', ['Empezar', 'Ante un error'], [('Preguntar si el otro está listo', 'Empezar'), ('Saludar antes de transmitir', 'Empezar'), ('Volver a enviar lo perdido', 'Ante un error'), ('Avisar que llegó dañado', 'Ante un error')], 'Un protocolo prevé cada momento.'),
 MC('[[cadena:sana]] Tres bloques con sus huellas viajan juntos. ¿Para qué sirve comprobar la huella al recibir datos?', ['Para saber si cambiaron en el camino', 'Para que viajen más rápido', 'Para que pesen menos'], 'Para saber si cambiaron en el camino', 'La huella permite verificar.', 'analizar'),
 MS('[[chequeo]] Dos grupos inventan un protocolo para mandarse mensajes con linternas. ¿Qué tienen que acordar?', ['Qué significa cada destello', 'Cómo avisar que terminó el mensaje', 'Qué hacer si no se entendió', 'La marca de las linternas'], ['Qué significa cada destello', 'Cómo avisar que terminó el mensaje', 'Qué hacer si no se entendió'], 'Las reglas importan, no la marca.')],
'4': [
 SA('[[cesar:3]] Con estas dos filas de alfabeto corrido tres lugares, escribí cifrada la palabra MAR.', ['pdu', 'PDU'], 'M pasa a P, A a D y R a U.'),
 MC('[[riesgo:3,3]] La estrella ubica el riesgo de usar la misma clave en todos lados. ¿Qué indica esa posición?', ['Es probable y haría mucho daño', 'Es casi imposible', 'No tendría consecuencias'], 'Es probable y haría mucho daño', 'Alta probabilidad e impacto alto.', 'analizar'),
 CLA('[[esquema]] Separá los mensajes que llegan a un grupo de estudio.', ['Sospechoso', 'Normal'], [('«Ganaste, cargá tu clave ya»', 'Sospechoso'), ('«Tu cuenta se borra en 1 hora»', 'Sospechoso'), ('«Mañana llevamos la maqueta»', 'Normal'), ('«Te paso el apunte de clase»', 'Normal')], 'La urgencia y el pedido de datos alertan.', 'analizar'),
 KWIA('Un amigo recibe un mensaje de un «banco» que le pide la clave con urgencia. Aconsejale qué hacer.', 'Debe aconsejar no responder ni entrar al enlace, verificar por un canal oficial y avisar a un adulto, explicando que es un posible engaño.', 'No entregar la clave y verificar por otro camino.')],
'5': [
 MC('[[matriz_modelo:18,2,5,75]] Un filtro separa correos engañosos. La tabla muestra aciertos y errores. ¿Qué conviene recordar?', ['El filtro ayuda, pero también se equivoca', 'El filtro nunca falla', 'No sirve para nada'], 'El filtro ayuda, pero también se equivoca', 'Hay aciertos y errores.', 'analizar'),
 SA('La porción de un archivo que viaja por la red con su dirección y su número se llama ___.', ['paquete', 'un paquete', 'el paquete'], 'Es un paquete.', 'recordar'),
 CLA('[[balanza]] La escuela piensa activar la verificación en dos pasos en sus cuentas. Pesá cada argumento.', ['A favor', 'En contra'], [('Una clave robada no alcanza para entrar', 'A favor'), ('Se protegen las notas del alumnado', 'A favor'), ('Entrar lleva un momento más', 'En contra'), ('Hace falta tener el teléfono a mano', 'En contra')], 'Más seguridad a cambio de un paso.', 'analizar'),
 MEM('Uní cada elemento de una red con la función que cumple en ella.', [('Router', 'elige el camino de los paquetes'), ('Servidor', 'responde pedidos'), ('Repetidor', 'refuerza la señal'), ('Cifrado', 'oculta el contenido')], 'Cada parte resuelve algo distinto.')]}

E6 = [
 [1, MC('Se quiere llevar internet entre dos pueblos lejanos con mucho tráfico. ¿Qué medio conviene?', ['Fibra óptica', 'Bluetooth', 'Un cable de auriculares'], 'Fibra óptica', 'Distancia y capacidad.')],
 [1, TF('Una señal de radio mantiene la misma fuerza sin importar la distancia que recorra.', 'Falso', 'Se debilita con la distancia.', 'analizar')],
 [1, UNI('Uní cada medio con su característica principal.', [('Fibra', 'transporta luz'), ('Radio', 'permite moverse'), ('Coaxil', 'tiene una malla protectora')], 'Cada uno tiene su fortaleza.')],
 [2, NUM('Un video de 150 MB baja a 5 MB por segundo. ¿Cuántos segundos tarda en completarse?', '30', '150 dividido 5 es 30.')],
 [2, MC('En una casa se conectan seis aparatos a la vez y la videollamada se corta. ¿Qué pasa?', ['Se reparten la capacidad de la conexión', 'La pantalla es muy chica', 'El archivo está cifrado'], 'Se reparten la capacidad de la conexión', 'A más usuarios, menos para cada uno.', 'analizar')],
 [2, CLA('Clasificá cada red según la distancia que une.', ['Local', 'Gran alcance'], [('Las cajas de un supermercado', 'Local'), ('Los equipos de una oficina', 'Local'), ('Cajeros de todo el país', 'Gran alcance'), ('Dos universidades de continentes distintos', 'Gran alcance')], 'La distancia marca la diferencia.')],
 [3, ORD('Ordená el envío de un documento por paquetes.', ['Dividir el documento', 'Numerar cada parte', 'Enviar con la dirección', 'Reordenar al llegar'], 'Se parte, se envía y se rearma.')],
 [3, MC('Llegaron los paquetes 1, 2 y 4 de un archivo. ¿Qué hace el protocolo?', ['Pide otra vez el paquete 3', 'Borra todo y termina', 'Inventa el paquete que falta'], 'Pide otra vez el paquete 3', 'Solo se reenvía lo que falta.', 'analizar')],
 [3, KW('Explicá por qué dos equipos de marcas distintas pueden comunicarse entre sí.', 'Pensá en las reglas comunes.', [['protocolo*', 'regla*', 'acuerdo*', 'estándar*', 'estandar*'], ['mismo*', 'comparten', 'respetan', 'común', 'comun', 'entend*']], 2, 'Ambos respetan los mismos protocolos.', 'analizar')],
 [4, MC('Si cada letra se corre un lugar hacia adelante, ¿qué palabra se cifra como MBT?', ['LAS', 'MAS', 'NCU'], 'LAS', 'Se vuelve un lugar hacia atrás.')],
 [4, MS('¿Cuáles son señales de que un mensaje puede ser un engaño?', ['Apura para actuar ya', 'Pide la contraseña', 'El enlace tiene una dirección rara', 'Menciona la tarea de mañana'], ['Apura para actuar ya', 'Pide la contraseña', 'El enlace tiene una dirección rara'], 'Urgencia, pedido de datos y dirección extraña.')],
 [4, TF('Una frase larga e inventada suele resistir mejor que una fecha de cumpleaños.', 'Verdadero', 'Es larga y nadie la conoce.', 'analizar')],
 [4, KW('Una compañera usa la misma clave corta en todas sus cuentas. Explicale el riesgo y proponé un cambio.', 'Pensá qué pasa si se filtra.', [['filtr*', 'rob*', 'todas', 'adivin*', 'entrar*', 'acced*', 'riesgo'], ['larga', 'distinta*', 'diferente*', 'dos pasos', 'frase', 'cambi*', 'gestor']], 2, 'Claves largas, distintas y con segundo paso.', 'aplicar')]]

# ---------- carpeta ----------
CAR = {}
exec(_base[_base.index("def C(id"):_base.index("C('1.1'")])
C('5.1', 'Una foto de 4000 por 3000 píxeles y otra de 400 por 300 muestran lo mismo. ¿Cuál conviene para un afiche y por qué?', 'La de 4000 por 3000, porque tiene muchos más píxeles y no se ve cuadriculada al ampliarla.',
  '¿Por qué una grabación de voz no puede guardar la onda completa, punto por punto y sin saltos?', 'Porque habría infinitos valores; se toman muestras cada cierto tiempo y se anotan como números.',
  'representar', 'Representá una imagen con números.\n\nEn una grilla de 8 por 8 dibujá una figura simple. Debajo escribí cada fila como una tira de unos (negro) y ceros (blanco). Calculá cuántos bits necesitó la imagen.',
  'Una figura en 8 por 8 usa 64 píxeles; en blanco y negro alcanza un bit por píxel, o sea 64 bits.',
  'un código de imágenes para otra persona', ['Dibujá en secreto una figura en una grilla de 10 por 10.', 'Traducí cada fila a ceros y unos.', 'Escribí las instrucciones de lectura, con el significado de cada cifra.', 'Entregá solo los números y las instrucciones a otra persona para que dibuje.', 'Compará los dos dibujos y corregí la instrucción que haya fallado.', 'Probá de nuevo con una grilla de 16 por 16 y anotá cuántos números más hicieron falta.'],
  'una casita de 10 por 10 con la regla 1 pintar y 0 dejar en blanco.', '¿La otra persona pudo dibujarla? ¿Las instrucciones dicen por dónde empezar? ¿Coinciden las filas?')
C('5.2', 'Un tablero tiene cuatro luces que pueden estar prendidas o apagadas. ¿Cuántos mensajes distintos puede mostrar?', 'Dieciséis, porque cada luz duplica las combinaciones: 2, 4, 8 y 16.',
  '¿Qué número representa 11001 en binario y cómo lo calculaste a partir del valor de cada lugar?', 'Representa 25, porque se suman 16, 8 y 1, que son los lugares con un uno.',
  'calcular', 'Calculá en los dos sentidos.\n\nPasá a binario 9, 18 y 40 mostrando las divisiones por dos. Después pasá a decimal 1111 y 100100 mostrando el valor de cada lugar.',
  '9 es 1001, 18 es 10010 y 40 es 101000. 1111 vale 15 y 100100 vale 36.',
  'una pulsera o tarjeta con tus iniciales en binario', ['Armá una tabla de letras con un número para cada una, empezando con A igual a 1.', 'Buscá los números de tus iniciales.', 'Pasá cada número a cinco bits.', 'Elegí dos colores de cuentas o marcas, uno para el cero y otro para el uno.', 'Armala y pedí a alguien que la decodifique con tu tabla.', 'Calculá cuántos bits usó tu pieza y cuántos necesitaría tu nombre completo.'],
  'una tira de papel con cuadrados pintados y vacíos para las iniciales.', '¿Cada letra usa cinco lugares? ¿La tabla está completa? ¿Otra persona llegó a tus iniciales?')
C('5.3', 'Un pendrive de 8000 MB tiene ocupados 6500. ¿Entra un video de 2000 MB? Mostrá la cuenta.', 'No entra: quedan 1500 MB libres y el video necesita 2000.',
  'Fotocopiar una fotocopia empeora la imagen, pero copiar un archivo no. ¿A qué se debe?', 'La fotocopia vuelve a capturar la imagen; la copia digital repite exactamente los mismos números.',
  'comparar', 'Compará dos soportes.\n\nElegí un pendrive y un servicio en la nube. Armá una tabla con dónde quedan los datos, si hace falta internet, qué pasa si se pierde el aparato y quién puede verlos.',
  'El pendrive guarda en un objeto propio y no necesita internet, pero se puede perder; la nube está en servidores, pide conexión y una buena clave.',
  'un plan de copias de seguridad', ['Hacé una lista de los archivos que no querrías perder.', 'Estimá cuánto pesa cada grupo y sumá.', 'Elegí dos lugares distintos para guardar las copias.', 'Definí cada cuánto se copian y quién lo hace.', 'Probá recuperar un archivo y anotá si abrió bien.', 'Escribí qué parte del plan fallaría sin internet y cómo lo resolverías.'],
  'fotos y trabajos en la computadora y en la nube, el primer domingo de cada mes.', '¿Hay copias en lugares distintos? ¿Entran en el espacio? ¿Probaste que se puedan abrir?')
C('5.4', 'Nombrá dos aparatos que un teléfono reemplaza en un viaje y un problema que puede traer eso.', 'Reemplaza la cámara y el mapa; si se agota la batería se pierden las dos funciones a la vez.',
  'Un diario se lee ahora en la pantalla. ¿Qué cambió y qué sigue siendo igual?', 'Cambió el soporte y puede sumar video; sigue siendo un medio que informa noticias.',
  'analizar', 'Analizá un día con tu dispositivo o el de tu familia.\n\nAnotá seis usos, qué aparato de antes reemplaza cada uno y qué pasaría si ese día no funcionara. Marcá los dos usos que más te complicarían.',
  'Reloj despertador, mapa, radio, cámara, agenda y calculadora; lo que más complica es quedarse sin avisos ni mapa.',
  'una pieza multimedia sobre un lugar de tu barrio', ['Elegí el lugar y qué querés contar de él.', 'Escribí un texto corto y hacé un dibujo o una foto.', 'Grabá o escribí el guion de un audio de treinta segundos.', 'Ordená las partes en una hoja como si fuera una pantalla.', 'Mostrala a alguien y anotá qué parte le informó más.', 'Anotá qué perdería la pieza si solo pudiera circular impresa en papel.'],
  'una ficha de la plaza con dibujo, tres datos y el relato de una vecina.', '¿Combina al menos tres formas de contar? ¿Se entiende el orden? ¿Pediste permiso antes de grabar a alguien?')
C('6.1', 'En una escuela rural no llegan cables. ¿Qué medio propondrías y qué dificultad puede tener?', 'Un enlace de radio o satelital; puede verse afectado por la distancia, el clima o los obstáculos.',
  '¿Por qué una repetidora no se coloca justo en el punto donde la señal ya no llega?', 'Porque ahí no recibe nada entendible; debe ir antes, donde todavía puede leer el mensaje.',
  'diagrama', 'Dibujá la red de tu casa o de tu aula.\n\nUbicá el módem o router y los aparatos. Uní con línea continua los que usan cable y con línea de puntos los inalámbricos. Marcá las paredes que atraviesa la señal.',
  'Módem en el comedor, computadora por cable, dos celulares y una tele por wifi; la pieza del fondo tiene dos paredes en el medio.',
  'una mejora de la señal en un plano', ['Dibujá el plano de un lugar con sus paredes.', 'Marcá dónde está el equipo que emite.', 'Probá la señal en cuatro puntos y puntuala del 1 al 5.', 'Proponé dónde mover el equipo o poner un repetidor.', 'Dibujá el plano nuevo y explicá por qué elegiste ese lugar.', 'Escribí qué cambiaría en tu propuesta si el lugar tuviera un piso más.'],
  'mover el router a un estante alto en el centro del pasillo.', '¿Probaste varios puntos? ¿La propuesta evita paredes? ¿No movés cables eléctricos sin un adulto?')
C('6.2', 'Un archivo de 500 MB baja a 25 MB por segundo. ¿Cuánto tarda y qué pasaría con la mitad de velocidad?', 'Tarda 20 segundos; con la mitad de velocidad tardaría el doble, 40 segundos.',
  'Un proveedor ofrece 200 megabits por segundo. ¿Cuántos megabytes por segundo son como máximo?', 'Son 25 megabytes por segundo, porque se divide por ocho.',
  'calcular', 'Calculá y decidí.\n\nHay que enviar 1800 MB de fotos. La conexión A mueve 3 MB por segundo y la B mueve 12. Calculá cuántos minutos tarda cada una y elegí una si la B cuesta el doble.',
  'A tarda 600 segundos, o sea 10 minutos; B tarda 150 segundos, 2 minutos y medio. La elección depende del apuro.',
  'una guía para compartir la conexión sin peleas', ['Listá quiénes usan la conexión en tu casa o grupo.', 'Anotá qué hace cada uno y si consume poco o mucho.', 'Detectá las horas en que coinciden.', 'Escribí tres acuerdos para repartir la capacidad.', 'Ponelos a prueba un día y anotá qué cambiarías.', 'Compartí la guía con quienes usan la conexión y sumá la opinión de cada uno.'],
  'descargas grandes de noche y prioridad para las clases en línea.', '¿Los acuerdos se pueden cumplir? ¿Tienen en cuenta a todos? ¿Se basan en lo que observaste?')
C('6.3', 'Dos chicos se mandan mensajes con golpes en la pared y se confunden siempre. ¿Qué reglas les faltan?', 'Acordar qué significa cada golpe, cómo marcar el final y cómo pedir que se repita.',
  '¿Para qué se numeran los paquetes si todos forman parte del mismo archivo?', 'Para ordenarlos al llegar y descubrir cuál falta, así se pide solamente ese.',
  'falla', 'Encontrá las fallas.\n\nProtocolo de un grupo: cualquiera habla cuando quiere; los mensajes no dicen para quién son; nunca se responde si llegó.\n\nReescribilo corregido y explicá cada cambio.',
  'Hablar por turnos, empezar nombrando al destinatario y contestar «recibido» o pedir que se repita.',
  'un protocolo de señas para tu equipo', ['Elegí una situación donde no se pueda hablar.', 'Definí al menos cinco señas y su significado.', 'Agregá cómo se empieza y cómo se termina un mensaje.', 'Agregá qué hacer si no se entendió.', 'Probalo con otra persona y corregí las señas que se confundan.', 'Escribí el protocolo final en una ficha para que otro equipo pueda usarlo sin explicaciones.'],
  'señas para un juego: levantar la mano para empezar, palma abierta para repetir.', '¿Cada seña tiene un solo significado? ¿Hay forma de pedir repetición? ¿Funcionó en la prueba?')
C('6.4', 'Con un corrimiento de dos letras, ¿cómo se escribe SOL y cómo lo recupera quien recibe?', 'Se escribe UQN; quien recibe corre cada letra dos lugares hacia atrás.',
  '¿Por qué conviene desconfiar de un mensaje que apura y pide una contraseña?', 'Porque es la forma típica de un engaño: la urgencia busca que no se verifique.',
  'analizar', 'Analizá un mensaje sospechoso inventado.\n\n«Atención: tu cuenta del juego se borra hoy. Entrá a este enlace y escribí tu clave para salvarla.»\n\nMarcá tres señales de alerta y escribí qué harías.',
  'Apura, amenaza y pide la clave por un enlace. No se entra: se revisa desde la aplicación oficial y se avisa a un adulto.',
  'una rueda de cifrado de cartón', ['Recortá dos círculos de distinto tamaño.', 'Escribí el alfabeto alrededor de cada uno.', 'Uní los centros para que puedan girar.', 'Elegí un corrimiento y cifrá una frase corta.', 'Pasale la frase y la clave a otra persona para que la descifre.', 'Explicá por escrito por qué alguien podría romper este cifrado probando claves.'],
  'rueda con clave 4 para cifrar «nos vemos».', '¿Las letras de los dos círculos coinciden? ¿La otra persona pudo leer? ¿No usaste una clave real de ninguna cuenta?')

TIT = {5: 'Nivel jefe: información digital', 6: 'Nivel jefe: transmisión y seguridad'}
for num, L, A, EX in ((5, L5, A5, E5), (6, L6, A6, E6)):
    ruta = f'contenido/tecnologia-2/mision-{num}/mision-{num}.json'
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    json.dump({'subject_id': '0a3624aa-6be7-4523-b4ba-75abb6e613a4', 'tema': num, 'practica': 'Actividades generales', 'examen_titulo': TIT[num], 'niveles': {k: {} for k in '1234'}, 'act': {}, 'examen': []}, open(ruta, 'w'), ensure_ascii=False)
    def aj(M, num=num, A=A, EX=EX):
        for g in A.values():
            for q in g: mezclar_pregunta(q)
        for _, q in EX: mezclar_pregunta(q)
        M['act'] = A; M['examen'] = EX
        for k in (1, 2, 3, 4):
            N = M['niveles'][str(k)]
            car, sols, tipo = CAR[f'{num}.{k}']
            N['carpeta'] = car; N['soluciones'] = {'carpeta': sols}
            N['carpeta_tipo'] = ['pregunta', 'pregunta', tipo, 'diseno']
            N['carpeta_nivel'] = ['aplicar', 'aplicar', 'analizar', 'aplicar']
            N['carpeta_dificultad'] = (num - 1) * 4 + k
    guardar(ruta, L, ajustes=aj)
