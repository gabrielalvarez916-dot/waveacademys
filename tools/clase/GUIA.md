# Clases animadas de Wave — guía para armar una lección

Una lección = **un archivo** `tools/clase/lecciones/<slug>.json`. Al subirlo a `main`, GitHub graba la voz (Jorge, Microsoft, +25 %) y arma el HTML (`tools/clase/dist/<slug>.html`). Después **la carga sola en la plataforma** (`tools/clase/cargar.py` → función `cargar_clase`): en el paso de video del nivel si la lección tiene `step_id`, o en la introducción de la materia si tiene `subject_id`.

## REGLA PRINCIPAL: cuando la clase explica algo, detalla el proceso (regla de Gabriel, 30/11/2026)
Vale para **TODAS las clases: todas las materias, años y niveles**. Cada vez que se explica algo, se muestra el proceso completo de lo que se hace: **qué se hace, paso por paso, cómo se hace y por qué**. Nunca se salta del planteo al resultado, ni se nombra un paso, una regla o una conclusión sin explicar cómo se llega.
- Ejemplos: una cuenta, una conversión, un análisis de una oración, una clasificación, un procedimiento técnico, la lectura de una obra o de un gráfico.
- Un ejemplo resuelto no es solo la respuesta: es el camino hasta ella.
- Al corregir una clase ya hecha se agrega solo lo que falta, sin tocar lo demás.

**Control obligatorio antes de subir cualquier clase:** leer escena por escena (voz y pantalla) preguntando «¿un alumno que lo ve por primera vez sabe qué se hizo, cómo y por qué?». Ningún programa puede juzgar esto: que los controles automáticos den OK **no alcanza**.
Ayuda parcial en Matemática: `revisar_explicado.py` frena solo MCD/MCM sin cómo se obtiene y fracciones equivalentes sin la operación (corre en `revisar_contenido.py` y en `armar.py` para `mat1-` y `mat2-`).

## Formato

```json
{ "slug": "mat1-m2-n1", "step_id": "<id del paso de video del nivel>", "materia": "Matemática I",
  "titulo": "Título de la clase", "sub": "Matemática I · Misión 2 · Nivel 1",
  "escenas": [ { "t": "gancho", "voz": ["frase 1", "frase 2", "frase 3"], "grande": "2", "final": "200", "titulo": "...", "sub": "..." } ] }
```

- `voz`: **una frase por paso** de la plantilla (la cantidad está en la tabla de abajo). Si no coincide, el reproductor avisa el error.
- Inglés: lo que va entre `{llaves}` en `voz` lo dice la voz nativa en inglés, más lenta (las llaves no se ven). Un hueco `___` se dice como pausa.
- Palabras clave entre `*asteriscos*` → salen en amarillo en el subtítulo.
- Números con punto de miles (`4.000`, `53.608`): la voz los dice bien ("cuatro mil"). Romanos en mayúsculas (`MMXXVI`): los deletrea. `+` se dice "más" y `×` se dice "por".

## Estilo (lo que hace que funcione)

1. **Gancho** en los primeros 5 segundos, y **variado**: rotar entre `gancho` (pregunta o paradoja con números), `historia` (algo que le pasó a Juan, a Marta…), `chat` (mensajes de celular), `noticia` (placa de "último momento") y `reto` (desafío con cuenta regresiva). Nunca el mismo tipo en dos niveles seguidos.
2. **Una metáfora que atraviesa la lección** (la fábrica de alfajores). Concreta, cotidiana y argentina.
3. Recorrer **todo** el contenido del PDF, pero explicado (no leído): definición → ejemplo visual → por qué importa.
4. Frases cortas (6 a 14 palabras), ritmo de TikTok, segunda persona ("mirá", "fijate").
5. Momento sorpresa (algo se rompe, cambia o explota) cerca de la mitad.
6. Cierre: errores comunes → resumen → "¡a practicar!".
7. De 8 a 14 escenas (4 a 7 minutos).
8. **Variedad de recursos (regla para todas las materias, años y niveles).** Las 4 clases de una misión NO pueden ser el mismo molde (gancho + definición + tabla + clasificar + pregunta + errores + resumen). Cada clase usa al menos 2 plantillas del banco fuera de las básicas (comparar, antesdespues, causas, ciclo, flujo, linea, venn, balanza, matriz, bloques, barras, dato, zoom, dialogo, partes, etc.), una plantilla (salvo pregunta, resumen, errores, definicion y los ganchos) no se repite en las 4 clases (máximo 3 de 4), y no puede haber dos clases con la misma secuencia de escenas. Cada escena tiene que tener exactamente las frases de voz que pide su plantilla (columna «pasos» del banco): si no, la imagen y la voz se desfasan (un círculo de 6 colores con frases para 4 no termina de ponerlos). `revisar_pasos.py` lo controla y lo corre `revisar_contenido.py`. `revisar_contenido.py` controla la variedad y no deja subir si no se cumple.

9. **Variedad sin fórmulas fijas (desde nov 2026).** No hay cupos obligatorios de ningún tipo de pantalla: la regla es que las clases no se vean iguales. Dentro de una misión, dos clases no pueden compartir más de la mitad de sus pantallas (sin contar pregunta, resumen, errores, definicion ni los ganchos); y una misión no puede repetir más del 60 % de las pantallas de la misión anterior de la misma materia. Repetir alguna a veces está bien; repetir todo, no. Hay un banco grande (plataformas, dato loco, ranking, escape, documental, etc.): usarlo y rotarlo. Efectos de sonido: salen solos (whoosh al entrar, ding al revelar, fanfarria al cerrar). **Stickers**: cualquier escena puede llevar `"sticker": {"txt": "🤯", "paso": 1}` (o una lista; txt puede ser un emoji o un texto corto como «¡PLOT TWIST!», opcional x, y, rot); usarlos en los momentos sorpresa, sin abusar (1 o 2 por clase).

## Banco de plantillas (pasos = frases de `voz`)

| t | pasos | datos |
|---|---|---|
| gancho | 3 | grande \| emoji, final, titulo, sub |
| historia | lineas + 1 | personaje:{nombre, emoji}, lugar (emoji), lineas (1-3), titulo, sub — gancho con un personaje: "A Marta le pasó…" |
| chat | mensajes + 1 | contacto:{nombre, emoji}, mensajes:[{yo, txt}] (2-5), titulo, sub — gancho como chat de celular |
| noticia | 3 | cinta, titular, bajada, emoji, titulo, sub — gancho como placa de noticiero |
| reto | 3 | texto, segundos, respuesta, emoji, titulo, sub — desafío con cuenta regresiva |
| portada | 1 | texto, sub, emoji |
| definicion | 2 | palabra, texto, emoji |
| dato | 2 | numero, antes, despues, texto, emoji |
| frase | 1 | texto, emoji, color |
| consejo | 1 | titulo, texto, emoji |
| errores | 1 + items | items:[{mal, bien}] (máx 3) |
| pregunta | 3 | pregunta, opciones:[...], correcta |
| resumen | 2 + items | items:[[cab, txt]] (máx 6), fin:{titulo, sub} |
| comparar | 3 (+1 con def) | a:{cab, texto, emoji, estilo:'piedra'}, b:{...}, signo, def:{cab, texto} |
| antesdespues | 2 | antes:{cab, emoji, texto}, despues:{...} |
| clasificar | 1 + cajas | cajas:[{cab, emoji}] (2-4), fichas:[{txt, caja}] |
| tabla | 1 + filas | titulo, columnas, filas |
| venn | 4 | a, b, itemsA, itemsB, ambos |
| balanza | 3 | izq:{cab, items}, der:{cab, items}, gana:'izq'\|'der' |
| matriz | 1 + celdas | titulo, celdas:[{cab, txt}] (4) |
| pasos | 1 + items | titulo, items:[txt \| {txt, emoji}] (máx 6) |
| ciclo | 1 + items | titulo, items (3-6) |
| flujo | items | titulo, items (2-5) |
| causas | 1 + items | causa:{txt, emoji}, items (2-4) |
| linea | eventos | titulo, eventos:[{fecha, txt, emoji}] (2-6) |
| mapa | 1 + pasos | zona:'mundo'\|'america'\|'sudamerica'\|'argentina', pasos:[{resaltar:[países en español], color, marcas:[{lon, lat, txt}], ruta:[[lon,lat],[lon,lat]], texto}] |
| barras | 1 + items | titulo, unidad, items:[{txt, valor}] |
| torta | 1 + items | titulo, items:[{txt, valor}] |
| curva | 2 + marcas | titulo, x, y, puntos:[[x,y]], marcas:[{x, y, txt}] |
| porcentaje | 2 | valor, txt, emoji |
| fichas | 3 | fichas:[...], grande, etiqueta |
| agrupar | niveles + 1 | niveles:[{nombre, valor, icono:'alf'\|'pack'\|'caja'\|'camion'\|emoji}], salto |
| estante | 5 | numero, cab, dig, val, flechas, destacar, etiqueta |
| quitar | 5 | tarjetas:[{cab, val}×2], cab, dig, quitar, resultado, sello, etiqueta |
| descomponer | 5 | numero, titulo, partes, signo, tachar, resultado |
| multiplicar | 3 + cifras (− 1 si apagar) | titulo, cab, dig, val, apagar, ecuacion |
| canje | 5 | titulo, grande:{n, txt}, chico:{n, txt}, sueltos, ec1, ec2 |
| ejemplo | 7 | numero, cab, dig, val, lineas:[a, m], suma:[...], destacar, etiqueta |
| recta | 1 + marcas | min, max, paso, marcas:[{v, txt}] |
| cuenta | 2 | filas, op, resultado |
| fraccion | 2 | num, den, forma:'pizza'\|'barra', txt |
| ecuacion | pasos | pasos:[...], notas:[...] |
| figura | 2 | tipo:'triangulo'\|'cuadrado'\|'rectangulo'\|'circulo'\|'angulo', grados, etiquetas |
| grilla | 1 + resaltar | filas, cols, titulo, resaltar:[{fila, col, txt}] |
| geo | pasos | titulo, vista:[xmin,xmax,ymin,ymax], pasos:[{el:[...], txt}] — geometría paso a paso. Elementos: `{seg:[[x,y],[x,y]], dash, flechas, color}`, `{pol:[[x,y]...]}`, `{pt:[x,y], txt}`, `{txt:[x,y], s}`, `{ang:[x,y], a1, a2, r, txt, recto}` (grados), `{arco:[x,y], r, a1, a2}` (compás), `{marca:[[x,y],[x,y]], n}`. Usar en TODA lección de geometría: cada figura que se nombra, se dibuja |
| saltos | 1 + saltos | titulo, min, max, cada, inicio, saltos:[{a, txt}] — saltos con flecha sobre la recta (sumas y restas de enteros, múltiplos, multiplicar como suma repetida) |
| platillos | estados | titulo, estados:[{izq:[...], der:[...], txt}] — balanza con bolsitas (emoji) y pesas (texto), un estado por paso (ecuaciones) |
| criba | 2 + tachar | hasta, cols, tachar:[2,3,5,7], txt (criba de Eratóstenes: tacha múltiplos, brillan los primos) |
| arbol | 2 + ramas | numero, ramas:[[primo, cociente]...], resultado (árbol de factores primos) |
| libro | 1 + partes | titulo, libro:{titulo, autor, editorial, emoji}, partes:[{parte:'contratapa'\|'lomo'\|'tapa'\|'indice', txt}] — dibuja un libro y marca sus partes (paratexto) |
| parrafo | 1 + marcas | titulo, lineas:[...], marcas:[{linea, pos:'inicio'\|'fin'\|'sangria', txt}] — párrafo real con marcas (sangría, mayúscula, punto) |
| ficha | 1 + campos | titulo, campos:[[cab, valor]] — ficha bibliográfica que se completa |
| orden | 3 | titulo, items:[{txt, emoji}] en orden cronológico, relato:[índices en el orden en que se cuenta] — reordena tarjetas: así se cuenta → así pasó (flashback, in medias res) |
| corrige | 1 + cambios | titulo, cambios:[{antes, despues, motivo}] (máx 3) — tacha lo incorrecto y escribe lo correcto (revisión de textos) |
| experimento | 3 | titulo, variable, a:{cab, emojis, txt, res}, b:{…} — grupo control vs grupo con cambio: montajes, variable, resultados (Naturales) |
| medidor | 3 | titulo, tipo:'termometro'\|'regla'\|'probeta', min, max, valor, unidad, nota — instrumento dibujado con su lectura (Naturales) |
| celula | 1 + partes | titulo, tipo:'animal'\|'vegetal', partes:[{p:'membrana'\|'citoplasma'\|'nucleo'\|'mitocondria'\|'pared'\|'cloroplasto'\|'vacuola', txt}] — célula dibujada con sus partes marcadas (Naturales) |
| globo | 1 + marcas | titulo, marcas:[{tipo:'ecuador'\|'greenwich'\|'paralelo'\|'meridiano'\|'punto', lat, lon, txt}] — la Tierra con paralelos y meridianos (Sociales/Geografía) |
| orbita | 1 + posiciones | titulo, posiciones:[{ang, txt}] — el Sol y la Tierra en su órbita (estaciones) |
| imagen | 1 + marcas | src (data:image/png;base64,…), ancho, alto, titulo, marcas:[{x, y (0 a 1 sobre la imagen), txt}] — muestra una imagen (la misma del PDF) y señala cada parte con un aro mientras se nombra. Regla: si el PDF tiene una imagen que la clase nombra (círculo cromático, esfera con sombras, mapa, esquema), la clase TIENE que mostrarla con esta plantilla |
| partes | 1 + partes | emoji, titulo, partes:[{txt, x, y}] (x, y entre −1 y 1) |
| molecula | 3 | titulo, atomos:[{el, x, y}], enlaces:[[i, j, orden]], nombre |
| fuerzas | 1 + fuerzas | cuerpo, inclinado, fuerzas:[{txt, ang, largo, color}] |
| zoom | niveles | niveles:[{emoji, txt}] (2-5) |
| texto | 1 + marcas | oracion, marcas:[{desde, hasta, etiqueta, color}] (índices de palabras) |
| silabas | 3 | palabra, silabas, tonica, tipo |
| bloques | 1 + items | titulo, items:[{cab, txt}] (2-5) |
| dialogo | lineas | personas:[{nombre, emoji}×2], lineas:[{quien, txt, trad}] (máx 4) |
| vocab | items | items:[{palabra, emoji, trad, pron}] (2-6) |
| sistema | 1 + entradas + salidas | titulo, proceso:{txt, emoji}, entradas:[{tipo:'materia'\|'energia'\|'info', txt}] (1-4), salidas:[{tipo, txt}] (1-4) — diagrama de bloques con flechas de color por tipo de flujo (Tecnología). Pasos: el proceso, cada entrada y cada salida |
| vistas | 4 | titulo, cubos:[[x,y,z],...] (máx. 4×4×4; x derecha, y hacia el observador, z arriba) — pieza en perspectiva y sus vistas de frente, superior y lateral (se calculan solas) (Tecnología) |
| tarjetas | len(items) | titulo, items:[{en, es, emoji?}] (1-4) — tarjetas que se dan vuelta: aparece en inglés y gira al español. Un paso por tarjeta (Inglés) |
| oracion | 1 + partes | titulo, partes:[{txt, rol}] (2-5; rol: sujeto/verbo/complemento/lugar/tiempo), traduccion — frase armada por colores. Pasos: una por parte + la traducción (Inglés) |
| pronunciacion | len(palabras) | titulo, palabras:[{en, como, es?}] (1-3) — palabra, cómo se lee en español y su significado. Un paso por palabra (Inglés) |
| fichas | 3 | consigna, fichas:[palabras en el orden correcto] (2-7), desorden:[índices] opcional, traduccion — **juego de idiomas**: fichas mezcladas que vuelan a armar la frase, ✓ y traducción |
| completa | 3 | antes, despues, opciones (2-4), correcta (índice), traduccion? — frase con hueco; la opción correcta vuela al hueco |
| personaje | lineas | personaje:{nombre, emoji}, lineas:[{txt, animo:'feliz'\|'sorpresa'\|'piensa'\|'ojo'\|'triste'}] (1-4) — personaje que habla con globo y reacciona |
| logro | 1 + items | titulo, items:[txt] (1-4), xp — pantalla de nivel superado con racha 🔥 y puntos que suben (sirve de cierre en lugar de resumen) |
| pizarra | lineas | titulo?, lineas:[{txt, color?:'sol'\|'coral'\|'verde'\|'azul'\|'lila', marca?:'circulo'\|'subraya'}] (1-5) — **pizarra de clase**: se escribe a mano con lápiz y se marca lo clave |
| pistas | 2 + pistas | problema, pistas:[...] (1-3), respuesta — problema con pistas que se destapan de a una y la respuesta |
| deslizador | paradas | titulo, min, max, unidad?, emoji, paradas:[{v, txt}] (2-5) — **explorar**: un control que se mueve y cambia lo que se ve (crece el emoji, sube el número) |
| prediccion | 3 | pregunta, a:{txt, emoji}, b:{txt, emoji}, correcta:'a'\|'b', resultado — ¿qué creés que pasa? Cuenta regresiva y resultado |
| patron | 3 | titulo, items:[...] (3-6), falta, regla — secuencia con hueco: ¿qué sigue? |
| contrarreloj | 1 + items | titulo, segundos, items:[{p, r}] (2-5) — **entrenamiento mental**: ronda rápida con reloj y contador |
| memoria | 3 | titulo?, items:[...] (4-6), falta (índice) — mirá, se tapan, ¿cuál desapareció? |
| unir | 1 + pares | titulo, pares:[[izq, der]] (2-5), mezclar? — **repaso**: dos columnas que se unen con líneas de colores |
| mazo | items | titulo?, items:[{frente, dorso, emoji?}] (1-5) — mazo de tarjetas: se da vuelta y pasa a la pila de aprendidas |
| tipeo | items | titulo?, items:[{p, r}] (1-4) — la respuesta se escribe letra por letra |
| documental | rotulos | emojis:[...] (1-4), lugar?, rotulos:[{txt, sub?}] (1-4) — **documental**: bandas de cine, zoom lento y rótulos |
| escala | items | titulo, items:[{txt, emoji, valor}] (2-5, de menor a mayor) — objetos que crecen para comparar tamaños o cantidades |
| dilema | 3 | situacion, emoji, a:{txt, consecuencia, emoji?}, b:{…} — **historia con dilema**: dos caminos y sus consecuencias |
| quiz4 | 3 | pregunta, opciones (2-4), correcta (índice) — **quiz de colores**: fichas de color con forma y barra de tiempo |
| transforma | pasos | titulo, pasos:[{txt, nota?}] (2-5) — **transformación**: una expresión que se convierte en la siguiente (cuentas, I am → I'm, fórmulas) |
| datoloco | 2 | texto, emoji, numero?, unidad? — **dato loco**: «¿Sabías qué…?» con estallido 🤯 y el dato (si hay número, cuenta) |
| ranking | 1 + items | titulo, items:[{txt, emoji, dato?}] en orden del 1.º al último (3-5) — **top**: cuenta regresiva del último al primero, redoble y el #1 en dorado |
| escape | 2 + candados | titulo?, candados:[{p, r}] (2-3) — **escape room**: una puerta con candados que se abren con cada respuesta y ¡escapaste! |
| vof | 3 | afirmacion, emoji?, verdadero: true\|false, explicacion — **verdadero o falso**: «3, 2, 1… pensá» y cae el sello VERDADERO o FALSO |
| versus | 4 | titulo?, a:{txt, emoji, datos:[…] (1-3)}, b:{…}, gana:'a'\|'b'\|'empate', veredicto — **este o ese**: cara a cara con VS, datos de cada lado y corona al ganador |
| jefe | 2 + preguntas | jefe:{nombre, emoji}, preguntas:[{p, r}] (2-4) — **jefe final** con barra de vida: cada respuesta le saca vida (ideal antes del resumen) |
| historieta | vinetas | titulo?, vinetas:[{emojis:[…] (1-3), txt, quien?}] (2-4) — **historieta**: viñetas con globos de diálogo |
| bola_forma | 3 | titulo? — **ARTE**: bola de masa que se ahueca y suma partes |
| movil_arma | 3 | titulo? — **ARTE**: móvil: estructura, piezas atadas y equilibrio |
| cuchara_marco | 3 | titulo? — **ARTE**: un cucharón en uso, solo y presentado como obra |
| cubo_arma | 3 | titulo? — **ARTE**: desarrollo en cruz que se pliega en cubo |
| armonia_paraguas | 3 | titulo? — **ARTE**: paraguas con armonía análoga, complementaria y monocromática |
| frotado_moneda | 3 | titulo? — **ARTE**: frotage de una medalla: relieve, papel encima y frotado |
| mirada | 3 | titulo? — **ARTE**: un cuadro propio visto de pasada, con los detalles marcados y con una opinión fundamentada |
| elementos | 4 | titulo? — **ARTE**: un punto, muchos puntos, la línea y el plano |
| lineas_sienten | 5 | titulo? — **ARTE**: horizontal, vertical, diagonal, curva y quebrada, cada una en una escena |
| figura_fondo | 3 | titulo? — **ARTE**: sin contraste, con contraste, figura y espacio que la rodea |
| obra_lectura | 4 | titulo? — **ARTE**: una pintura propia (puente) se describe, se analiza, se interpreta y se valora |
| encaje | 4 | titulo? — **ARTE**: un mate: encaje, estructura, contorno y detalle |
| lapiz_mide | 3 | titulo? — **ARTE**: elegir una unidad, contar cuántas veces entra y pasarlo a la hoja (farol) |
| rostro_guias | 3 | titulo? — **ARTE**: óvalo y ejes, ojos en la mitad, nariz y boca |
| bocetos_tiempo | 3 | titulo? — **ARTE**: un cactus como gesto, contorno ciego y con valores |
| mezcla | 3 | titulo?, a:{color, nombre}, b:{color, nombre}, resultado:{color, nombre} — **ARTE**: dos colores que se juntan y se mezclan |
| circulo | 3 | titulo? — **ARTE**: el círculo cromático se arma: primarios, secundarios y terciarios, y gira |
| perspectiva | 4 | titulo?, fuga: 1 \| 2 — **ARTE**: horizonte, punto(s) de fuga, líneas de fuga y el volumen que aparece |
| luz | 4 | titulo? — **ARTE**: esfera plana → luz → brillo y sombra propia → sombra proyectada (la luz se mueve) |
| ritmo | 1 + figuras | titulo?, compas (2, 3 o 4), figuras:[4, 2, 1, .5] (redonda, blanca, negra, corchea) — **MÚSICA**: pentagrama y pulso que suenan; cada figura aparece y suena |
| teclado | 1 + notas | titulo?, notas:[60, 64, 67] (60 = Do central), acorde? — **MÚSICA**: cada tecla se ilumina y suena; con acorde, al final suenan juntas |
| onda_voz | 3 | titulo? — **TEATRO**: volumen, tono y velocidad como tres ondas que se dibujan |
| curva_drama | hitos | titulo?, hitos:['Inicio','Conflicto','Clímax','Desenlace'] (3-5; el anteúltimo es la cima) — **TEATRO**: la tensión sube y baja |
| niveles_cuerpo | 3 | titulo? — **TEATRO**: siluetas en nivel alto, medio y bajo |
| zoom_planos | 4 | titulo? — **AUDIOVISUAL**: la cámara va de plano general a medio, primer plano y detalle |
| camara_angulo | 3 | titulo? — **AUDIOVISUAL**: la cámara se mueve: normal, picado y contrapicado |
| tres_puntos | 3 | titulo? — **AUDIOVISUAL**: se encienden luz principal, relleno y contraluz |
| tipo_cambia | 3 | titulo?, palabra? — **DISEÑO**: la misma palabra con serif, sin serif y decorativa |
| grilla_arma | 4 | titulo? — **DISEÑO**: columnas, título, imagen y texto se ordenan |
| contraste_texto | 3 | titulo?, palabra? — **DISEÑO**: una palabra pasa de no verse a leerse bien |
| turnos_debate | turnos | titulo?, turnos:[{lado:'favor'\|'contra', txt}] (2-6) — **DEBATE**: los turnos entran por cada lado |
| refuta_pasos | 3 | titulo?, afirmacion, prueba, razonamiento — **DEBATE**: tres bloques que se apilan |
| ganar_ganar | 3 | titulo?, a, b, acuerdo (textos cortos) — **DEBATE**: de dos posiciones a un acuerdo |

Ejemplo completo: `lecciones/leccion-mat1-m1-n1.json`. Todas las plantillas en uso: `pruebas/prueba-banco.json` (`python tools/clase/armar.py prueba-banco`).


## Cuándo va una imagen

Si la explicación habla de **las partes de algo** (un libro, una célula, una planta, una máquina) o de **cómo está ubicado algo** (un plano, un túnel, un mapa), la escena tiene que mostrarlo con una plantilla visual (`libro`, `partes`, `mapa`, `geo`, `figura`, `mundo`) y no solo con texto. Lo mismo en el PDF: una figura cuando sin ella no se entiende.


**Formato simple (decidido):** en todas las materias, `mundo` solo con `fondo:'nada'`, sin zoom ni movimientos; para Naturales preferir `experimento`, `medidor`, `partes`, `ciclo`, `molecula`.

## Antes de subir una misión (controles automáticos, sin capturas)

1. `python3 tools/clase/armar.py <slugs>`
2. `python3 tools/clase/revisar_contenido.py <slugs> --mision contenido/<materia>/mision-N/mision-N.json` — meses, formato simple, fichas, opciones, años, pronunciación, escritura en Lengua.
3. `python3 tools/clase/revisar_pantalla.py <slugs>` — textos que se salen o se pisan (solo los slugs nuevos: ~20 s por misión).
Si alguno marca algo, se corrige antes de subir.

## Dos versiones: voseo y español neutro

Cada clase y cada PDF existen en dos versiones, que arma la máquina sola:
- **Argentina** (voseo, voz de la materia): lo que se escribe.
- **Neutra** (tuteo latinoamericano, voz neutra de la materia): `tools/neutro.py` convierte el texto con un diccionario cerrado.

La ve el alumno según su **país** (`students.pais`): Argentina → voseo; otro país → neutro.
- Clases: `armar.py` arma `dist/<slug>.html` y `dist/<slug>.neutro.html`; `voz_edge.py` graba `voz/<slug>.json` y `voz/<slug>.neutro.json`.
- PDF: `tools/pdf/generar.py` arma también el PDF neutro de cada lección (`content.r2_key_neutro` del paso PDF).
- Si `revisar_contenido.py` avisa "voseo sin pasar al diccionario neutro", hay que sumar la palabra a `MAPA` (si es voseo) o a `OK` (si no lo es) en `tools/neutro.py`.

### Misiones COMÚN, VARIANTE y ALTERNATIVA (para alumnos de otros países)

Cada misión tiene su etiqueta en `topics.version` (copia en `tools/versiones.json`); se ve en el panel de Contenidos.
- **Común**: se escribe una vez; la versión neutra sale sola (voseo → tuteo).
- **Variante**: en el mismo archivo, cada bloque que cambia lleva al lado su parte para extranjeros con la clave `"neutro"`, ya escrita en neutro:
  - clase: `{"t": "definicion", "palabra": "Mar argentino", "texto": "...", "voz": [...], "neutro": {"palabra": "Mar territorial", "texto": "...", "voz": [...]}}`
  - PDF: igual, en cualquier bloque (`"neutro": {"texto": ...}`). Actividades y examen: solo el enunciado (`"neutro": {"p": ...}`); las opciones tienen que servir para los dos (si no, la corrección no coincide).
  - La interfaz de la plataforma (botones, mensajes, consignas) se pasa sola a neutro para extranjeros con `js/neutro.js`, que se genera desde `tools/neutro.py --js`: al sumar palabras al diccionario, regenerarlo.
  - Una clase de una misión variante que es igual para todos lleva `"sin_variante": true` (decisión consciente).
- **Alternativa**: el extranjero hace otra misión en ese lugar.
  - El archivo de la misión trae `"alternativa": {...}` con la misión entera para extranjeros (niveles, act, examen, practica, examen_titulo, titulo, lecciones).
  - `cargar_mision` la carga sola en su par (la misión de la otra versión de la materia o una misión hermana solo para internacionales que crea en el momento).
  - Cada clase argentina lleva `"alternativa": "<slug de la clase para extranjeros>"`, y esa clase lleva `"alternativa_de": "<slug argentino>"`.

**Controles**: `revisar_contenido.py` avisa antes de subir y `cargar_mision` **no carga** una variante sin partes `"neutro"` ni una alternativa sin `"alternativa"`.


## Modelo de calidad para Avanzado (obligatorio)
El modelo son las 4 clases de Lengua II, Misión 1 (`tools/clase/lecciones/leng2-m1-n1..n4.json`, contenido/lengua-2/mision-1.py). Cada clase de Avanzado se arma contra ese ejemplo, no de memoria:
- 10 escenas como mínimo, con al menos 8 plantillas distintas (no el mismo molde en todas).
- Al menos 5 escenas que enseñan (definición, pasos, errores, resumen, tabla, comparar, línea, flujo, causas, texto, corrige, matriz, escala o noticia).
- Un ejemplo resuelto paso a paso y un error típico explicado.
- Al menos 280 palabras de voz.
- «dato» solo para cifras reales.
- Armar de a una misión por vez: al armar muchas juntas la clase se acorta. El control de calidad corta la carga si no se cumple.
