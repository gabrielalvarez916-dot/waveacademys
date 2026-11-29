# -*- coding: utf-8 -*-
"""Carpeta de Tecnología I (Avanzado · 29/11/2026): dos preguntas del tema + un trabajo técnico que rota + un desafío de diseño
cuya dificultad sube lección a lección. Solo cambia la carpeta. Uso (desde la raíz): python tools/carpeta/tecnologia1.py"""
import json, re

# 'm.k': (preguntas que se conservan, tipo, trabajo, solución, desafío, un diseño posible, para revisar)
C = {}
def L(id, quedan, tipo, trabajo, sol, titulo, pasos, posible, revisa):
    desafio = f'Desafío de diseño: {titulo}\n\n' + '\n'.join(f'{i}. {p}' for i, p in enumerate(pasos, 1))
    C[id] = (quedan, tipo, trabajo, sol, desafio, f'No hay una única solución. Un diseño posible: {posible}\nRevisá: {revisa}')

L('1.1', (0, 1), 'analizar',
  'Analizá un objeto que ya existe.\n\nElegí tu mochila o una cartuchera.\n\nCopiá y completá en tu carpeta: qué problema resuelve y para quién; dos requisitos que cumple; una restricción que pudo tener quien la fabricó.',
  'Ejemplo con una cartuchera. Problema: un estudiante necesita llevar sus útiles sin que se pierdan. Requisitos: que se cierre y que entren los lápices. Restricción: no pasarse de un costo de fabricación. Un requisito dice qué tiene que cumplir; una restricción es un límite.',
  'un lugar para tus llaves',
  ['Escribí qué problema querés resolver y para quién.', 'Anotá dos requisitos y una restricción.', 'Dibujá dos ideas distintas.', 'Elegí una y escribí en un renglón por qué.'],
  'una bandeja de cartón junto a la puerta, con borde para que las llaves no se caigan, hecha solo con material reciclado.',
  '¿El problema dice quién lo tiene? ¿Los requisitos se pueden comprobar? ¿Las dos ideas son realmente distintas?')

L('1.2', (1, 3), 'comparar',
  'Compará y elegí.\n\nHay tres organizadores de cables. Cada criterio vale de 1 a 3 puntos (función, materiales, seguridad y costo):\nA, caja de cartón: 2, 3, 3 y 3.\nB, ganchos de alambre con puntas: 3, 3, 1 y 3.\nC, soporte de madera: 3, 1, 3 y 2.\nRegla del grupo: si una alternativa tiene 1 en seguridad, queda descartada.\n\nSumá los puntos, decidí cuál conviene y explicá por qué B no se elige aunque funcione bien.',
  'A suma 11, B suma 10 y C suma 9. Conviene A: es la de mayor puntaje y es segura. B queda descartada porque tiene 1 en seguridad: sus puntas pueden lastimar, y la regla pesa más que la suma.',
  'un organizador para tu mesa de estudio',
  ['Escribí qué cosas tiene que ordenar.', 'Dibujá tres alternativas distintas.', 'Armá una tabla con tres criterios y puntuá cada alternativa de 1 a 3.', 'Elegí una y justificá la elección con los puntos de tu tabla.'],
  'tres alternativas (vasos reciclados, caja con divisiones y bolsillos colgantes) comparadas por función, materiales y seguridad.',
  '¿Usaste los mismos criterios para las tres? ¿La suma está bien? ¿La justificación habla de criterios y no de gusto?')

L('1.3', (1, 2), 'representar',
  'Dibujá las tres vistas.\n\nUna caja cerrada mide 8 cm de ancho, 5 cm de profundidad y 3 cm de alto.\n\nCon regla, dibujá la vista de frente, la superior y la lateral, y escribí las dos medidas que muestra cada una.',
  'Frente: un rectángulo de 8 cm de ancho por 3 cm de alto. Superior: un rectángulo de 8 cm de ancho por 5 cm de profundidad. Lateral: un rectángulo de 5 cm de profundidad por 3 cm de alto. Cada medida aparece en dos vistas.',
  'el plano de una caja para tus útiles',
  ['Medí dos o tres útiles que tengan que entrar.', 'Decidí el ancho, la profundidad y el alto de la caja.', 'Dibujá las tres vistas con regla y escribí las medidas.', 'Hacé un corte que muestre el grosor de la pared y el fondo.'],
  'una caja de 20 cm de ancho, 8 cm de profundidad y 5 cm de alto, con paredes de cartón de 3 mm.',
  '¿Entra el útil más largo? ¿Una misma medida coincide en las dos vistas donde aparece? ¿El corte muestra el interior?')

L('1.4', (0, 2), 'ensayo',
  'Leé el ensayo y decidí.\n\nSe probaron tres soportes para celular. Para aprobar, no tienen que volcarse en 5 toques, deben armarse en menos de 2 minutos y usar como máximo 1 hoja de cartón.\nA: 0 vuelcos, 1 min 30 s, 1 hoja.\nB: 2 vuelcos, 1 min, 1 hoja.\nC: 0 vuelcos, 1 min, 2 hojas.\n\n¿Cuál aprueba? Elegí uno que no apruebe, proponé un cambio y explicá qué volverías a probar.',
  'Aprueba A, porque cumple los tres criterios. B no aprueba porque se volcó 2 veces: se puede agrandar la base y repetir los 5 toques. C no aprueba porque usa 2 hojas: se puede rediseñar con 1 y volver a probar los tres criterios, porque el cambio puede afectar la estabilidad.',
  'hacé un soporte para celular con una hoja de cartón',
  ['Escribí dos criterios que tenga que cumplir.', 'Dibujalo de frente y de costado, con medidas.', 'Armalo y probalo 5 veces. Si se puede caer, usá un objeto de forma y peso parecidos en lugar del celular.', 'Anotá los resultados.', 'Cambiá una cosa, volvé a probarlo y contá si mejoró.'],
  'un soporte plegado en forma de L con dos apoyos laterales; criterios: no se vuelca en 5 toques y el objeto no se resbala.',
  '¿Escribiste los criterios antes de probar? ¿Anotaste los resultados? ¿Cambiaste una sola cosa antes de repetir?')

L('2.1', (1, 2), 'analizar',
  'Analizá los tres flujos de un proceso.\n\nEn un lavado con lavarropas entran ropa sucia, agua, jabón, electricidad y el programa que se elige. Salen ropa limpia, agua sucia, calor, ruido y la señal de fin.\n\nCopiá una tabla con dos filas (entradas y salidas) y tres columnas (materia, energía e información) y ubicá cada elemento.',
  'Entradas. Materia: ropa sucia, agua y jabón. Energía: electricidad. Información: el programa elegido. Salidas. Materia: ropa limpia y agua sucia. Energía: calor y ruido. Información: la señal de fin.',
  'la ficha de un proceso de tu casa',
  ['Elegí un proceso que puedas contar, como preparar una merienda fría o regar plantas.', 'Escribí cuál es el producto o resultado.', 'Anotá al menos dos entradas de materia, una de energía y una de información.', 'Hacé lo mismo con las salidas y marcá cuál es un desecho.'],
  'ficha de regar plantas: entran agua, la fuerza de quien riega y la indicación de cuánta agua poner; salen plantas regadas y el agua que sobra.',
  '¿Cada elemento está en un solo flujo? ¿Hay salidas además del producto? ¿La información indica cómo o cuándo actuar?')

L('2.2', (0, 1), 'falla',
  'Encontrá la falla en la secuencia.\n\nUn taller planificó así la fabricación de una repisa de madera: 1) cortar las tablas, 2) barnizar, 3) lijar, 4) armar, 5) controlar.\n\nReescribí la secuencia en un orden que funcione, explicá qué problema causaba el orden original y marcá dos tareas que podrían hacerse al mismo tiempo si trabajan dos personas.',
  'Un orden posible: cortar, lijar, armar, barnizar y controlar. El problema era lijar después de barnizar, porque el lijado quita el barniz. Con dos personas, mientras una lija las piezas ya cortadas, otra puede seguir cortando. También se acepta barnizar antes de armar, siempre que se lije antes y se respete el secado.',
  'la organización de un taller para hacer señaladores',
  ['Escribí todas las operaciones, desde el material hasta el control.', 'Ordenalas en una secuencia.', 'Repartí el trabajo entre 3 personas y marcá qué se hace al mismo tiempo.', 'Indicá qué operación sería manual, cuál podría ser automática y quién controla.'],
  'medir, cortar, decorar, perforar, poner la cinta y controlar; mientras una persona corta, otra prepara las cintas.',
  '¿Ninguna operación necesita otra que viene después? ¿Lo simultáneo puede hacerse de verdad a la vez? ¿Quedó claro quién controla?')

L('2.3', (1, 2), 'diagrama',
  'Armá el diagrama de bloques.\n\nUn lavadero de autos trabaja en tres operaciones: mojar y enjabonar, cepillar y enjuagar, y secar. Usa agua, jabón y electricidad, y el empleado elige el programa. Salen el auto limpio y agua sucia.\n\nDibujá los tres bloques en orden y usá una flecha distinta para materia, energía e información. Agregá la referencia.',
  'Tres bloques unidos de izquierda a derecha: mojar y enjabonar → cepillar y enjuagar → secar. Materia: entran el auto sucio, el agua y el jabón; salen el agua sucia y, al final, el auto limpio. Energía: la electricidad entra en los bloques que usan máquinas. Información: el programa elegido entra como indicación. La referencia explica los tres tipos de flecha.',
  'el diagrama de un proceso que elijas',
  ['Elegí un proceso con al menos tres operaciones.', 'Dibujá un bloque para cada operación y ponele nombre.', 'Agregá las entradas y salidas con una flecha distinta para cada flujo.', 'Escribí la referencia y pedile a otra persona que explique el proceso leyendo solo tu diagrama.'],
  'preparar una ensalada: lavar, cortar y mezclar, con las verduras como materia, la fuerza de las manos como energía y la receta como información.',
  '¿Cada flecha tiene nombre? ¿Los tres flujos se distinguen? ¿La otra persona entendió el orden sin tu ayuda?')

L('2.4', (0, 1), 'falla',
  'Revisá el análisis de otro grupo.\n\nSobre una panadería escribieron: «Operaciones: amasar, dejar leudar, hornear y vender. Entra harina, agua, sal y levadura. Sale pan. La máquina hace todo sola».\n\nEncontrá tres cosas que faltan o están mal y reescribí el análisis completo.',
  'Faltan los flujos de energía (electricidad de la amasadora, calor del horno) y de información (receta, tiempo y temperatura). También faltan salidas además del pan, como calor y restos de masa. No se puede afirmar que la máquina hace todo sola: hay personas que preparan, operan, supervisan o controlan. El análisis completo incluye operaciones, tres flujos, tareas de las personas y diagrama.',
  'el análisis completo de un proceso real',
  ['Elegí un proceso que puedas conocer sin riesgo, preguntando a un adulto o leyendo sobre él.', 'Escribí al menos 4 operaciones en orden.', 'Armá una tabla con los flujos de materia, energía e información de cada operación.', 'Indicá qué hacen las personas y dibujá el diagrama de bloques que reúna todo.'],
  'el análisis de una verdulería que recibe, clasifica, exhibe, pesa y cobra, con lo que entra, sale y se informa en cada operación.',
  '¿La tabla y el diagrama cuentan lo mismo? ¿Revisaste los tres flujos en cada operación? ¿Se ve qué hacen las personas?')

L('3.1', (1, 2), 'analizar',
  'Analizá cómo se moldeó cada objeto.\n\nPensá en estas piezas: una manguera, un vaso descartable, un fideo seco tipo macarrón y la bandeja de plástico de una caja de bombones.\n\nClasificá cada una en extrusión o termoformado y escribí qué pista de su forma usaste.',
  'Extrusión: la manguera y el macarrón, porque tienen la misma sección en todo su largo (el material sale por una matriz y después se corta). Termoformado: el vaso y la bandeja, porque parten de una lámina caliente que toma la forma de un molde y quedan huecos con paredes finas.',
  'una matriz para extruir plastilina o masa de sal',
  ['Decidí qué forma tiene que tener la sección de tu tira.', 'Dibujá la matriz de frente, con las medidas de la abertura.', 'Hacela en cartón grueso; pedí ayuda a un adulto para cortar.', 'Empujá plastilina blanda por la abertura y observá la sección que sale.', 'Anotá qué salió distinto de tu dibujo, cambiá la matriz y probá de nuevo.'],
  'una abertura en forma de estrella de 2 cm, en dos capas de cartón pegadas para que no se doble.',
  '¿La sección se mantiene a lo largo de la tira? ¿La matriz resistió el empuje? ¿Explicaste qué cambiaste?')

L('3.2', (1, 2), 'falla',
  'Corregí la ficha de producción.\n\nUn taller escribió: «Para hacer patas de mesa: la madera queda quieta y la herramienta gira hasta triturarla. Para hacer harina: el grano gira y una herramienta fija lo deja redondo».\n\nIdentificá qué operación corresponde a cada producto, reescribí las dos descripciones y explicá qué cambia en el material en cada caso.',
  'Las patas se hacen por torneado: la pieza de madera gira y una herramienta fija le quita material hasta darle forma redonda. La harina se obtiene por molienda: el grano se tritura en partículas más chicas. El torneado cambia la forma; la molienda cambia el tamaño de las partículas.',
  'la hoja de operaciones de una pieza torneada',
  ['Inventá una pieza redonda, como una perilla o la pata de un banco.', 'Dibujala de frente y desde arriba, con medidas.', 'Mostrá con un corte o una línea qué material hay que quitar al bloque inicial.', 'Explicá qué gira, qué queda fijo y cómo se controlan las medidas.', 'Indicá qué material usarías, por qué, y qué cuidado se toma con los restos.'],
  'una perilla de madera de 4 cm de diámetro con un cuello de 2 cm, que sale de un cilindro un poco más grande.',
  '¿La pieza se puede hacer haciéndola girar? ¿El material inicial es más grande que la pieza? ¿Las medidas coinciden entre las vistas?')

L('3.3', (0, 1), 'ensayo',
  'Leé los resultados y elegí el material.\n\nSe probaron tres materiales para una pulsera que se estira para entrar en la mano y vuelve a ajustarse.\nA: se estira y vuelve a su forma.\nB: se estira y queda estirado.\nC: casi no se estira y se quiebra al doblarlo.\n\nNombrá la propiedad que muestra cada uno, elegí el material y justificá.',
  'A muestra elasticidad, B plasticidad y C fragilidad. Conviene A, porque se estira para pasar la mano y después recupera su forma. Con B quedaría floja y C se rompería.',
  'un ensayo para comparar materiales de tu casa',
  ['Elegí tres materiales seguros, como papel, plastilina y una banda elástica.', 'Elegí una propiedad para comparar y escribí cómo la vas a probar.', 'Hacé la misma prueba con los tres, con poca fuerza y sin usar vidrio.', 'Registrá los resultados en una tabla.', 'Proponé un objeto para cada material y justificalo con lo que observaste.'],
  'doblar o estirar un poco cada material, soltarlo y registrar si vuelve a su forma, queda deformado o se rompe.',
  '¿Probaste los tres de la misma manera? ¿La conclusión sale de tus datos? ¿La propiedad que nombrás es la que probaste?')

L('3.4', (1, 3), 'calcular',
  'Calculá y decidí sobre un lote.\n\nDe un lote de remeras se controla una muestra de 20. Se encuentran 3 con defectos. El criterio escrito dice que el lote se aprueba si hay como máximo 10 % de remeras con defectos en la muestra.\n\nCalculá el porcentaje, decidí si se aprueba y explicá qué conviene registrar.',
  '3 ÷ 20 × 100 = 15 %. El lote no se aprueba porque 15 % supera el máximo de 10 % (como mucho 2 remeras de 20). Conviene registrar cuántas se controlaron, qué defecto tenía cada una, el resultado y la decisión.',
  'una ficha de control de calidad para una tela o una prenda',
  ['Elegí una tela, una media o una remera.', 'Escribí tres controles y cómo se hace cada uno sin dañar la prenda.', 'Poné para cada control un criterio claro para aprobar.', 'Aplicá la ficha y registrá los resultados en una tabla.', 'Decidí si aprueba y proponé qué se podría corregir en la fabricación.'],
  'controles de agujeros, de costuras abiertas y de medidas (las dos mangas no pueden diferir más de 1 cm).',
  '¿Otra persona podría aplicar tus criterios y llegar al mismo resultado? ¿Los registraste todos? ¿La decisión respeta los criterios?')

L('4.1', (1, 2), 'ensayo',
  'Interpretá un ensayo con levadura.\n\nSe taparon con un globo tres botellas con la misma cantidad de agua y levadura. A los 30 minutos:\nA, agua tibia con azúcar: el globo se infló bastante.\nB, agua tibia sin azúcar: casi no se infló.\nC, agua fría con azúcar: se infló poco.\n\n¿Qué se compara entre A y B? ¿Y entre A y C? Escribí qué conclusión permite sacar cada comparación.',
  'Entre A y B cambia solo el azúcar: con azúcar el globo se infló más, porque las levaduras la consumen y producen dióxido de carbono. Entre A y C cambia solo la temperatura: en este ensayo el agua tibia dio más actividad que la fría. El gas es lo que infla el globo.',
  'tu ensayo de fermentación',
  ['Escribí una pregunta y cambiá una sola condición: la cantidad de azúcar.', 'Prepará dos botellas limpias con la misma levadura y la misma agua tibia, nunca caliente.', 'Tapalas con globos y medí el contorno de cada globo cada 10 minutos, tres veces.', 'Registrá los datos en una tabla y escribí tu conclusión.', 'Al terminar, no pruebes el contenido y desechalo. Si no podés hacerlo, dejá el diseño completo y los resultados que esperás.'],
  'una botella con 1 cucharadita de azúcar y otra con 2, con la misma cantidad de agua y levadura.',
  '¿Cambiaste una sola condición? ¿Mediste en los mismos momentos? ¿Tu conclusión se apoya en los datos y no solo en lo que esperabas?')

L('4.2', (1, 2), 'comparar',
  'Compará dos formas de controlar una plaga.\n\nUn campo tiene orugas. Opción A: aplicar una bacteria que enferma a las orugas y no daña a las personas; actúa en unos días y sobre pocos tipos de insectos.\nOpción B: un insecticida de amplio alcance que actúa el mismo día y también afecta insectos útiles.\n\nCompará las dos con tres criterios y elegí una. Decí qué dato más pedirías antes de decidir.',
  'Se pueden comparar rapidez, efecto sobre insectos útiles y a cuántas plagas alcanza. B es más rápida y alcanza más insectos; A cuida mejor a los insectos útiles porque es más específica. Si hay tiempo para que actúe, A es una buena elección. Antes convendría saber cuánto daño están haciendo las orugas, qué cuesta cada opción y qué indica un especialista. Se acepta otra elección bien justificada.',
  'un folleto técnico para un productor',
  ['Elegí un uso: rizobios, control biológico o ensilado.', 'Explicá qué problema resuelve.', 'Dibujá en 3 o 4 pasos cómo actúa o cómo se hace.', 'Compará con la forma de hacerlo sin microorganismos usando dos criterios.', 'Cerrá con una ventaja, un límite o cuidado y la consulta que haría falta antes de aplicarlo.'],
  'un folleto de ensilado: picar el forraje, compactarlo, taparlo sin aire y dejarlo fermentar, comparado con el heno por conservación y dependencia del clima.',
  '¿Se entiende qué hace el microorganismo? ¿Comparaste con criterios? ¿Incluiste un límite y no solo ventajas?')

L('4.3', (0, 1), 'falla',
  'Encontrá las fallas en una compostera.\n\nUna familia puso en un tacho solo cáscaras y restos húmedos de verdura, lo cerró sin ningún agujero y no lo mezcló. A las dos semanas hay mal olor y el contenido está empapado.\n\nSeñalá tres fallas, explicá por qué afectan a los microorganismos y proponé cómo corregirlas.',
  'Faltan restos secos, como hojas, que ayudan a controlar la humedad; falta entrada de aire; y no se mezcla, así que no llega oxígeno a todo el contenido. Los microorganismos del compostaje necesitan oxígeno y una humedad adecuada. Se corrige agregando secos, haciendo aberturas y mezclando periódicamente.',
  'el plano de una compostera',
  ['Decidí dónde iría y qué restos de origen vegetal recibiría.', 'Dibujala de frente y desde arriba, con medidas.', 'Marcá por dónde entra el aire y por dónde se agregan y sacan los restos.', 'Hacé una tabla de lo que sí y lo que no se pone.', 'Escribí un plan semanal para controlar olor y humedad, y qué hacer si algo falla. No hace falta construirla.'],
  'un cajón de 60 cm de lado con separaciones entre las tablas y tapa, donde se alternan una capa de restos de verdura y otra de hojas secas.',
  '¿Entra aire? ¿Se puede mezclar? ¿El plan dice qué hacer ante mal olor o exceso de agua?')

L('4.4', (0, 1), 'comparar',
  'Decidí con ventajas y cuidados.\n\nEn una granja hay estiércol todos los días y quieren usarlo. Opción A: compostarlo; se obtiene abono, necesita aire, mezcla y espacio.\nOpción B: un biodigestor; se obtiene gas para cocinar, necesita un tanque cerrado, más inversión y controles porque el gas es inflamable.\n\nArmá una tabla con una ventaja, una dificultad y un cuidado de cada opción. Elegí una según lo que más necesite la granja y justificá.',
  'Compostaje: ventaja, produce abono; dificultad, ocupa espacio y requiere mezclar; cuidado, controlar aire, humedad y olor. Biodigestor: ventaja, produce gas para cocinar; dificultad, requiere más inversión; cuidado, revisar instalaciones y evitar fugas. Si la prioridad es el combustible, conviene el biodigestor con asistencia técnica; si es el abono con poca inversión, el compostaje.',
  'una propuesta para aprovechar los residuos orgánicos de un comedor',
  ['Describí qué residuos se generan y qué se quiere conseguir.', 'Proponé dos alternativas.', 'Elegí tres criterios y decí cuál pesa más.', 'Puntuá las alternativas en una tabla y elegí una.', 'Escribí los riesgos de la elegida, cómo prevenirlos, quién controla y cómo se sabría si funcionó. Es una propuesta en papel.'],
  'compostar restos vegetales o enviarlos a una planta de compostaje; se comparan seguridad, trabajo necesario y utilidad, y se prioriza la seguridad.',
  '¿La elección respeta el criterio que más pesa? ¿Cada riesgo tiene su prevención? ¿La forma de saber si funcionó se puede observar o medir?')

L('5.1', (1, 3), 'diagrama',
  'Dibujá cadenas de conversión.\n\nAnalizá tres artefactos: una linterna a pilas, un ventilador enchufado y un parlante enchufado.\n\nPara cada uno, dibujá con flechas qué forma de energía entra, en qué se convierte para cumplir su función y qué otra forma sale además. En el parlante, tratá al sonido como energía mecánica.',
  'Linterna: química (pilas) → eléctrica → luminosa, y además térmica. Ventilador: eléctrica → mecánica (movimiento), y además térmica y sonido. Parlante: eléctrica → mecánica (sonido), y además térmica.',
  'el mapa de energía de un artefacto o juguete',
  ['Elegí un artefacto que puedas observar apagado, sin abrirlo.', 'Escribí para qué sirve.', 'Dibujalo y señalá por dónde entra la energía y dónde se produce lo que buscamos.', 'Hacé la cadena completa desde la pila o el enchufe.', 'Marcá con otro color las salidas que no se buscan.', 'Proponé un cambio de diseño o de uso para desaprovechar menos energía y explicá por qué.'],
  'una lámpara: eléctrica a luminosa como salida buscada y térmica como salida no buscada; se propone usar una LED.',
  '¿La cadena empieza en la fuente que corresponde? ¿Separaste lo útil de lo que no se busca? ¿Tu propuesta tiene una explicación?')

L('5.2', (1, 3), 'calcular',
  'Calculá y compará dos lámparas.\n\nDos lámparas dan 12 J de luz. La lámpara A recibe 120 J y la lámpara B recibe 20 J.\n\nCalculá la eficiencia de cada una y la energía que no sale como luz. Decidí cuál aprovecha mejor la energía y explicá por qué.',
  'A: 12 ÷ 120 × 100 = 10 %, y 108 J no salen como luz. B: 12 ÷ 20 × 100 = 60 %, y 8 J no salen como luz. B aprovecha mejor la energía porque para dar la misma luz necesita mucha menos.',
  'un plan para ahorrar energía en un ambiente',
  ['Elegí un ambiente y hacé una lista de al menos 4 artefactos, sin tocar cables ni enchufes.', 'Anotá qué energía usa cada uno y cuál es su salida útil.', 'Estimá cuántas horas por día se usa cada uno.', 'Elegí dos cambios posibles de uso o de equipo.', 'Ordenalos con tres criterios: ahorro esperado, costo y facilidad.', 'Definí cómo comprobarías en una semana si el cambio se cumplió.'],
  'apagar luces cuando entra luz natural y reemplazar una lámpara vieja por una LED; se controla con un registro diario de horas encendidas.',
  '¿Separaste las estimaciones de las mediciones? ¿Los cambios mantienen lo que necesita quien usa el ambiente? ¿La comprobación tiene un dato para anotar?')

L('5.3', (0, 1), 'comparar',
  'Compará fuentes para un pueblo.\n\nOpción A: parque solar; no emite gases al generar, ocupa terreno y no genera de noche.\nOpción B: central a gas; genera de día y de noche, usa un recurso no renovable y emite dióxido de carbono.\nOpción C: represa; usa el agua, que es renovable, permite regular la generación e inunda terrenos.\n\nArmá una tabla con una ventaja y un problema de cada opción. Explicá qué fuente elegirías si el pueblo tiene mucho sol, poco río y necesita electricidad de noche.',
  'Solar: ventaja, no emite gases al generar; problema, no genera de noche. Gas: ventaja, genera de día y de noche; problema, emite dióxido de carbono y es no renovable. Represa: ventaja, es renovable y se puede regular; problema, inunda terrenos y necesita un río adecuado. Con esos datos, una respuesta posible es solar con almacenamiento o con otra fuente de respaldo para la noche, explicando el costo ambiental del respaldo.',
  'un informe para decidir cómo dar electricidad a una escuela rural',
  ['Inventá y anotá tres datos del lugar: clima, recursos disponibles y horarios de uso.', 'Proponé dos soluciones distintas.', 'Elegí cuatro criterios, incluido el impacto ambiental, y asignales un peso de 1 a 3.', 'Puntuá cada solución de 1 a 3, multiplicá cada puntaje por su peso y sumá.', 'Recomendá una y explicá qué se pierde o se arriesga con ella.', 'Escribí qué dato podría hacerte cambiar de decisión.'],
  'paneles con baterías frente a paneles con un generador de respaldo, comparados por impacto, continuidad, costo y mantenimiento.',
  '¿Las cuentas están bien? ¿La recomendación coincide con los datos del lugar? ¿Reconociste al menos una desventaja de tu elección?')

L('5.4', (1, 2), 'diagrama',
  'Representá el recorrido de la electricidad.\n\nUn parque eólico abastece a una ciudad lejana. En el recorrido hay viento, turbina, generador, un transformador que sube la tensión, líneas de alta tensión, un transformador que la baja y las casas.\n\nDibujá un diagrama de bloques en orden, marcá dónde se pasa de movimiento a electricidad y explicá para qué hay dos transformadores.',
  'Viento → turbina → generador → transformador elevador → líneas de alta tensión → transformador reductor → casas. El paso de movimiento a electricidad ocurre en el generador. El primer transformador sube la tensión para perder menos energía en el transporte; el segundo la baja antes del uso.',
  'el sistema eléctrico de un pueblo aislado',
  ['Elegí una fuente de energía y justificá la elección con datos del lugar que vos definas.', 'Dibujá el recorrido completo desde la fuente hasta las casas.', 'Indicá cada conversión de energía.', 'Marcá dónde hacen falta transformadores y explicá su función.', 'Decidí si hace falta almacenamiento, de qué tipo y en qué momento se usa.', 'Señalá un punto donde podría fallar y proponé un respaldo. Es un diseño en papel: no trabajes con electricidad.'],
  'paneles solares, una instalación de conversión para las casas, baterías para la noche y revisión periódica por personal técnico.',
  '¿El recorrido no tiene saltos? ¿Cada conversión está donde ocurre? ¿Explicaste qué pasa cuando la fuente no alcanza?')

L('6.1', (1, 2), 'representar',
  'Codificá y decodificá en Morse.\n\nUsá estas letras: E es •, T es —, S es •••, O es ———, M es ——, A es •—.\nEl mensaje recibido es: —— / • / ••• / •—\n\nDecodificalo. Después codificá la palabra TOMA, separando las letras con una barra.',
  'El mensaje dice MESA. TOMA se escribe: — / ——— / —— / •—. La barra es necesaria para saber dónde termina cada letra.',
  'tu propio código de señales',
  ['Definí quién necesita comunicarse, a qué distancia y en qué condiciones, como de noche o con ruido.', 'Elegí una señal segura: gestos, golpes suaves o tarjetas de colores.', 'Armá un código para al menos 6 mensajes que no se confundan entre sí.', 'Agregá una señal para empezar, una para terminar y otra para pedir que se repita.', 'Probalo con otra persona con 5 mensajes y registrá los aciertos.', 'Corregí la señal que más se confundió, volvé a probar y compará los resultados.'],
  'tarjetas con combinaciones de forma y color para seis avisos, con una tarjeta especial para pedir repetición.',
  '¿Cada señal tiene un solo significado? ¿La otra persona conocía el código? ¿Comparaste los aciertos antes y después del cambio?')

L('6.2', (0, 1), 'falla',
  'Diagnosticá una comunicación que falla.\n\nAna envía un mensaje con destellos a Bruno, que está muy lejos. Ella usa Morse; Bruno cree que cada destello es una letra distinta. Además, hay niebla y la luz llega muy débil. No hay nadie en el medio.\n\nIdentificá emisor, receptor, canal y señal. Después señalá dos fallas distintas y proponé una solución para cada una.',
  'Emisor: Ana. Receptor: Bruno. Canal: el aire, por donde viaja la luz. Señal: los destellos. Falla 1: no comparten el código; se resuelve acordando Morse antes de transmitir. Falla 2: la niebla y la distancia debilitan la señal; se puede poner una estación intermedia que la reciba y la retransmita, o usar otro medio.',
  'una red para enviar avisos entre dos lugares alejados',
  ['Dibujá el lugar: distancia, obstáculos y quiénes se comunican.', 'Elegí canal, señal y código y justificá cada elección.', 'Dibujá el recorrido desde el emisor hasta el receptor, con codificación y decodificación.', 'Ubicá las retransmisoras que hagan falta y explicá por qué van ahí.', 'Anotá dos fuentes de ruido y cómo reducirlas.', 'Diseñá cómo confirma el receptor que entendió y qué se hace si no llega la confirmación.'],
  'dos puestos con linternas separados por una loma, con una persona en la cima que retransmite y una señal de respuesta para confirmar.',
  '¿La señal puede llegar a pesar de los obstáculos? ¿Todos conocen el código? ¿Hay un plan si el mensaje se pierde?')

L('6.3', (1, 3), 'diagrama',
  'Explicá el circuito del telégrafo.\n\nEn un telégrafo simple hay una pila, un manipulador, un cable de ida, un electroimán en el receptor y un cable de vuelta.\n\nDibujá el circuito cerrado y rotulá las partes. Después explicá qué pasa al apretar el manipulador, qué pasa al soltarlo y qué ocurriría si se cortara el cable de vuelta.',
  'El circuito es un camino completo: pila → manipulador → cable de ida → electroimán → cable de vuelta → pila. Al apretar, el circuito se cierra, circula corriente y el electroimán se activa. Al soltar, se abre y el electroimán se desactiva. Si se corta el cable de vuelta, el camino queda abierto y no funciona aunque se apriete.',
  'un telégrafo de dos estaciones en maqueta',
  ['Definí qué tiene que poder hacer cada estación: enviar y recibir.', 'Dibujá primero el recorrido de un mensaje de la estación 1 a la 2.', 'Agregá en el dibujo lo necesario para responder.', 'Armá una maqueta con cartón e hilo que muestre las partes; no la conectes a pilas ni a enchufes.', 'Hacé una tabla de tres fallas posibles: qué se observa, cuál es la causa y cómo revisarla.', 'Pedile a otra persona que explique el recorrido con tu maqueta y mejorá lo que no se entienda.'],
  'dos estaciones con un manipulador y un receptor cada una, hilos de dos colores para los dos sentidos y una referencia.',
  '¿Cada circuito dibujado vuelve a su pila? ¿Se puede responder? ¿La maqueta muestra cuándo el circuito está abierto o cerrado?')

L('6.4', (0, 1), 'comparar',
  'Compará la central manual con la automática.\n\nEn una central manual, una operadora escucha el pedido y conecta cables. En una central con relés, las señales del teléfono accionan los electroimanes que conectan las líneas.\n\nHacé una tabla que compare quién decide la conexión, cuántas llamadas se pueden atender a la vez, qué errores o fallas puede haber y qué tareas hacen las personas.',
  'Manual: la operadora hace cada conexión; las llamadas simultáneas dependen de cuántas operadoras hay; puede conectar mal un cable; las personas atienden y conectan. Automática: los relés conectan según las señales recibidas; puede atender muchas llamadas a la vez dentro de su capacidad; puede fallar un relé o el circuito; las personas instalan, controlan y reparan.',
  'la automatización de una tarea cotidiana',
  ['Elegí una tarea repetida, como entregar turnos en un comercio.', 'Describí cómo se hace a mano y dibujá su diagrama.', 'Diseñá la versión automática: qué señal recibe, qué decide y qué acción hace.', 'Escribí sus reglas con la forma «si pasa esto, entonces hace aquello», con al menos 3 casos.', 'Compará las dos versiones con cuatro criterios, incluido el efecto sobre el trabajo de las personas.', 'Indicá qué pasa si falla, cómo interviene una persona y si recomendarías automatizar.'],
  'un turnero: al apretar un botón entrega el número siguiente; si no hay papel, avisa y una persona entrega turnos a mano.',
  '¿Las reglas cubren los casos que describiste? ¿Hay una salida cuando falla? ¿La recomendación sale de tu comparación?')

TIPOS_PREG = ['pregunta', 'pregunta']
n = 0
for m in range(1, 7):
    ruta = f'contenido/tecnologia-1/mision-{m}/mision-{m}.json'
    raw = open(ruta, encoding='utf-8').read(); M = json.loads(raw)
    for k, N in M['niveles'].items():
        if N.get('carpeta_tipo'): continue
        quedan, tipo, trabajo, sol, desafio, posible = C[f'{m}.{k}']
        car, sols, niv = N['carpeta'], N['soluciones']['carpeta'], N['carpeta_nivel']
        N['carpeta'] = [car[i] for i in quedan] + [trabajo, desafio]
        N['soluciones']['carpeta'] = [sols[i] for i in quedan] + [sol, posible]
        N['carpeta_nivel'] = [niv[i] for i in quedan] + ['analizar', 'aplicar']
        N['carpeta_tipo'] = TIPOS_PREG + [tipo, 'diseno']
        N['carpeta_dificultad'] = (m - 1) * 4 + int(k)
        rc = N.get('respuestas_carpeta') or []
        N['respuestas_carpeta'] = [rc[i] for i in quedan if i < len(rc)] if rc else []
        N.pop('carpeta_neutro', None); n += 1
    ind = re.search(r'\n( +)"', raw)
    open(ruta, 'w', encoding='utf-8').write(json.dumps(M, ensure_ascii=False, indent=len(ind.group(1)) if ind else None) + ('\n' if raw.endswith('\n') else ''))
print('niveles cambiados:', n)
