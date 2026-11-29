# Reglas fijas del PDF de Wave Academy

Versión del 22/11/2026 (3.ª). Copia también guardada en Supabase, tabla `reglas_fijas`, nombre "Reglas fijas del PDF".

## Quién hace qué

- El contenido de cada lección lo escribe Claude en sesión con Gaby. No se usa la API de IA para esto (es cara; la API queda solo para el Tutor y las correcciones).
- El contenido se guarda como borrador listo en `lesson_drafts.contenido` (JSON).
- GitHub dibuja el PDF con `tools/pdf/render_leccion.py` (lo llama `tools/pdf/generar.py`, workflow `pdfs-lecciones.yml`) y lo sube a la lección sin publicarla. GitHub no crea contenido: solo dibuja lo que está en el JSON.
- Por eso todo lo que el PDF necesite (texto, tablas, figuras) tiene que venir ya dentro del JSON.

## Cómo es una misión (tema)

1. Videos: uno o varios, se cargan y se ven todos al principio.
2. PDF 1, actividad de carpeta del PDF 1, entrega de respuestas, 2 preguntas de práctica sobre ese PDF.
3. PDF 2, con lo mismo.
4. PDF 3, con lo mismo.
5. Práctica general: 4 preguntas que mezclan los 3 PDF y repasan temas de misiones anteriores (en la primera misión solo mezclan los 3 PDF).
6. Pase al siguiente nivel.

- Total de práctica por misión: 10 preguntas (6 de PDF + 4 generales). Salen del banco de actividades y se escriben junto con el contenido; las 4 generales al final.
- Proyecto: uno cada 5 misiones. Integra lo de esas 5 misiones y se arma cuando existen. Recorrido propio: consigna, borrador, devolución, entrega.
- Examen del tema: banco aparte, pendiente de armar.

## Entrega de respuestas

- La carpeta se hace en papel (hoy, en Nivel Avanzado). **No se corrige**: el alumno no escribe respuestas en la app (regla del 29/11/2026).
- Cuando el alumno marca que terminó en su carpeta, la app solo muestra las soluciones para que compare.
- Las soluciones se ven recién después de marcar que terminó, y explican el porqué.
- Los ejemplos NO se entregan: la respuesta del ejemplo incompleto y del hacelo solo va chica, abajo de todo en el PDF ("Respuestas de los ejemplos"), para que el alumno se corrija solo.
- La clave sale del mismo borrador del PDF: `carpeta` (consignas), `respuestas_carpeta` (respuestas válidas) y `soluciones.carpeta` (solución que se muestra después). Cuando GitHub sube el PDF, la función `fabrica-pdf` carga también la carpeta del nivel (consignas + clave). No hay que cargar nada a mano; el admin sirve para revisar o editar. Sin API.

## Formato del PDF

- Portada: ocupa una hoja entera (título, objetivo, "lo que vas a ver").
- Contenido: máximo 4 hojas sin contar la portada.
- La tipografía queda como está (legible). No se achica para entrar.
- Lo que ocupe lugar y no sea explicación ni ejemplo (resumen, glosario) va en una franja compacta; si no entra, se omite en ese PDF. Nunca se recorta contenido ni ejemplos para hacerle lugar.
- Mismo estilo estético de siempre.

## Estructura del contenido de cada PDF, en este orden

1. Portada: título, objetivo y lo que vas a ver (4 a 6 puntos).
2. Etapa 1, conceptos principales: 2 a 3 conceptos, cada uno con definición y ejemplo.
3. Etapa 2, profundizamos: 2 a 3 ideas que amplían la etapa 1, cada una con ejemplo. Solo usa lo definido en la etapa 1.
4. Ejemplo completo: problema resuelto paso a paso, integrando las dos etapas.
5. Ejemplo incompleto: mismo tipo de problema con 2 a 4 huecos `___`, que se completan con lo ya explicado.
6. Hacelo solo: mismo tipo, un poco más difícil, una única respuesta.
7. Tip: consejo práctico, no repite nada.
8. Ojo con esto: 1 o 2 errores típicos de la ficha.
9. Resumen (franja compacta): 4 a 6 tarjetas.
10. Glosario (franja compacta): 5 a 8 términos que aparecen en el PDF, en lenguaje del alumno.
11. Actividad de carpeta: 3 o 4 consignas, de simple a pensada, una apunta a un error típico. Sin soluciones. Mínimo de consignas pensadas: ver "Calidad de carpeta, actividades y examen".

Abajo de todo, en letra chica: respuestas del ejemplo incompleto y del hacelo solo.

## Reglas de contenido: explicar todo

Cada concepto principal se explica siempre así: (1) qué es, definición corta en recuadro; (2) para qué sirve o cómo se reconoce; (3) ejemplo fácil, con tabla o esquema si hay posiciones, pasos o partes; (4) una frase que conecta el ejemplo con la definición.

- Nada se usa antes de definirse (ni en una lección anterior que figure como "ya vista").
- Se explica completo lo que la lección necesita. Ejemplo: en el sistema decimal hay que decir qué es un sistema de numeración, cuántas cifras tiene, cómo se agrupa y por qué el lugar cambia el valor.
- Etapa 1 = lo indispensable. Etapa 2 = ampliaciones, casos especiales y usos. Nunca se mezclan.
- Cada concepto y cada idea de la etapa 2 lleva su propio ejemplo. Un ejemplo muestra un solo punto a la vez, de lo simple a lo complejo.
- En matemática se muestran todas las cuentas, paso por paso, recalculadas una por una.
- Se respeta la ficha: lo que "no entra" no aparece y no se adelantan lecciones posteriores.
- Voseo rioplatense, tono cálido y directo. Notación argentina (punto en los miles, coma en los decimales). Negrita solo en términos clave. No se inventan datos ni anécdotas.
- Con el tope de 4 hojas, se prioriza explicación y ejemplos sobre todo lo demás.

## Cuadros e imágenes

- Tabla siempre que haya posiciones, comparaciones, equivalencias o pasos paralelos. Las tablas se escriben como tablas, no como imágenes.
- Imagen solo si es necesaria para entender. Máximo 4 por PDF. Nunca decorativa.
- Las figuras las crea Claude en la sesión (matplotlib o PIL, con los colores de Wave: #0e7c7b, #243b3f, #d8f0ea), las exporta a PNG y las guarda dentro del bloque en el campo `png_base64`. Así GitHub las dibuja sin hacer nada más.
- Solo si Claude NO puede crear la imagen (fotos reales, mapas, obras de arte) se deja el bloque sin `png_base64`, con `imagen_descripcion` exacta e `imagen_fuente`: el PDF muestra el recuadro "A INSERTAR" y se carga desde el admin.
- Cada imagen lleva título corto y pie de una oración que dice qué mirar. El texto se entiende igual sin ella.

## Campos del JSON (contenido)

Los de siempre: `objetivo`, `vas_a_ver`, `secciones[]` (con `titulo` y `bloques[]`), `resumen[]` (`titulo`, `texto`), `glosario[]` (`palabra`, `significado`).

Tipos de bloque: `parrafo`, `definicion`, `importante`, `tip`, `ojo`, `ejemplo` (con `titulo`, `texto`, `items`), `pasos`, `lista`, `tabla` (`columnas`, `filas`, `iguales` para columnas del mismo ancho), `imagen` (`imagen_tipo`, `titulo`, `texto`, `imagen_descripcion`, `imagen_fuente`, `png_base64`).

Opcionales (un borrador viejo sin ellos se dibuja como antes):
- `secciones[].etapa`: 1 o 2. Muestra el banner "Etapa 1 / Etapa 2" al cambiar.
- `ejemplo_completo`, `ejemplo_incompleto`, `ejemplo_solo`: cada uno con `titulo`, `planteo`, `pasos[]` y, opcional, una tabla (`columnas`, `filas`, `iguales`).
- `tip`: `{titulo, texto}`. `ojo`: lista de textos.
- `carpeta`: lista de consignas.
- `respuestas_carpeta`: ya no se usa para corregir (la carpeta no se corrige). No es obligatorio.
- `soluciones`: `{incompleto: texto, solo: texto, carpeta: [texto, ...]}`. `incompleto` y `solo` se imprimen chicos al final del PDF; `carpeta` es la clave que usa la app para validar la entrega y mostrar la solución después, y el PDF NO la imprime.

## Calidad de carpeta, actividades y examen

**Variedad de tipos de pregunta (desde 23/11/2026, misiones nuevas):** en cada misión, contando actividades de los niveles 1 a 4 y el examen, ningún tipo puede pasar del 40 % en Nivel Avanzado (50 % en Medio, 60 % en 1.º a 3.º) y tiene que haber al menos 5 tipos distintos (4 en Medio, 3 en 1.º a 3.º). Lo controla `tools/control_calidad.py` y frena la carga si no se cumple. Variar entre: opción múltiple, V/F, completar, ordenar, unir, clasificar, tabla, numérica, tocá el texto, fichas, palabras clave, rotular, crucigrama, sopa de letras y escape room (ver docs/tipos-de-pregunta.md).

**Todas las actividades varían (desde 28/11/2026):** en cada grupo (cada nivel y las actividades generales) tiene que haber al menos 3 tipos distintos y ninguno más de 2 veces (1.º a 3.º: al menos 2 tipos y ninguno más de 3). Frena la carga. Las misiones ya hechas (tools/variedad_actividades_pendientes.txt) solo reciben aviso.


Regla del 22/11/2026. La controla sola la máquina con `tools/control_calidad.py`, en los workflows de Avanzado y Medio, ANTES de cargar: si una misión no cumple, no se carga nada y el log dice qué arreglar. Las misiones que ya estaban cargadas (`tools/calidad_existentes.txt`) no se revisan ni se tocan.

Por qué: el PDF enseña a pensar (explicar, comparar, argumentar) y la carpeta y el examen tienen que pedir lo mismo. Si solo piden recordar, el nivel jefe certifica un dominio que no existe.

**Cada consigna y cada pregunta lleva su nivel.** Se escribe junto con el contenido:
- carpeta: `carpeta_nivel` en cada nivel del PDF, una etiqueta por consigna, en el mismo orden;
- actividades y examen: campo `n` en cada pregunta.

Valores: `recordar` (un dato, un nombre, una definición) · `aplicar` (usar lo aprendido en un caso nuevo que no está en el PDF) · `analizar` (comparar, explicar una causa o una consecuencia, justificar, decidir entre dos opciones con un criterio) · `error` (encontrar y corregir un error típico: "un compañero dice…"). Aplicar, analizar y error son **pensadas**.

**Mínimos:**

| | Avanzado | Medio (4.º a 6.º) | Primeros años (Medio 1.º a 3.º) |
|---|---|---|---|
| Carpeta: pensadas por nivel | 2 | 1 | 1 |
| Actividades de los niveles 1 a 4: pensadas | 3 | 2 | 2 |
| Examen (banco de 13): pensadas | 5 | 4 | 3 |
| Examen: tope de opción múltiple + V/F | 60 % | 70 % | 80 % |
| Examen: pensadas que no son de elegir | 1 o más | 1 o más | — |

El Relámpago (nivel 5) no cuenta: es velocidad a propósito.

**Cómo escribir una consigna pensada sin IA.** En actividades y examen (que corrige la app) la respuesta es corta y única, pero el camino para llegar exige pensar:
- Caso nuevo: "Un barrio se inunda cada vez que llueve fuerte. ¿Qué le falta al suelo: cobertura vegetal o más pendiente?"
- Causa y consecuencia: "Si en un lago crecen muchas algas, ¿qué le pasa al oxígeno del agua: sube o baja?"
- Decidir con criterio: "¿Qué argumento es más fuerte para la tesis: un dato de una encuesta o lo que opina un amigo?"
- Error típico: "Un compañero escribió «las flores blanco». ¿Qué palabra está mal?"
En el examen, para explicar se usa `keywords` (se corrige sin IA, buscando las ideas clave). Nunca `open` ni `solve_complete`: llaman a la IA.

### Carpeta de C. Naturales y C. Sociales (Avanzado, lecciones nuevas · 29/11/2026)

Solo estas dos materias. Matemática queda como está. Arte tiene su propia regla (abajo). Inglés y Lengua tienen su propia regla (abajo). Tecnología va a tener una propia que todavía no está definida: no aplicarle esta.

En cada nivel, **al menos dos consignas de razonamiento, y una es la última**. Cada una:
- plantea un caso con datos;
- pide explicar, concluir o comparar y decir qué significa;
- no se resuelve con sí o no, eligiendo entre dos opciones ni completando una palabra;
- tiene una solución que explica el porqué.

Ejemplos de Gabriel (antes → ahora):
- «Fede dice que la agricultura empezó de un día para otro. ¿Fue un proceso rápido o gradual?» → «Una comunidad comenzó a cultivar y criar animales, pero durante varias generaciones siguió cazando y recolectando. ¿Por qué esto no contradice la idea de que estaba atravesando una transición hacia nuevas formas de vida?»
- «Bruno dice que el maíz viene del trigo. ¿De qué planta silvestre proviene?» → «Dos regiones domesticaron plantas diferentes sin contacto entre sí. ¿Qué permite concluir ese dato sobre el desarrollo de la agricultura en la historia humana?»
- «Un compañero afirma que en una laguna llena de algas en descomposición sobra oxígeno. ¿Sube o baja?» → «Después de una descarga de fertilizantes, una laguna se llena de algas. Cuando muchas algas mueren, los peces empiezan a morir también. ¿Qué ocurre con el oxígeno disuelto y por qué?»

El control revisa la forma (cantidad, largo del caso, lo que pide y que la solución no sea una palabra suelta). Que el razonamiento sea bueno se cuida al escribir. No acomodar palabras para pasar el control.

**Prohibido (frena la carga):**
- Etiquetar como pensada una consigna de memoria ("¿Cómo se llama…?", "Respondé sí o no").
- Distractores de relleno: "todas/ninguna de las anteriores", "no sé", opciones absurdas o de chiste.
- Que la correcta sea mucho más larga que las demás opciones (se delata).
- Opciones repetidas, o menos de 3 en opción múltiple (fuera de Primeros años).

**Distractores:** cada opción incorrecta tiene que ser un error que un alumno de verdad cometería. Primero se usan los errores típicos del "Ojo con esto" del PDF. Mismo largo y misma forma que la correcta. Evitar absolutos ("nunca", "siempre", "solo en…"): suelen descartarse solos (la máquina avisa).

## Qué hay de esto en el código

- Dibujo del PDF: `tools/pdf/render_leccion.py` (commits del 18/11/2026).
- Render ya ajustado a esta versión (commit del 18/11/2026): portada de una hoja con "lo que vas a ver", hasta 4 hojas de contenido (si no entra se omite glosario y luego resumen; avisa si igual se pasa) y sin imprimir la clave de la carpeta.
- No se toca: la fábrica de IA `generar-leccion` (no se usa).
- Pendiente: el texto para el Tutor (`aTexto` en `fabrica-pdf`) todavía no incluye los campos nuevos; confirmar antes de tocarlo.

## Pendiente de diseñar

- Frontend: recorrido de la misión (videos, 3 bloques PDF + entrega + 2 preguntas, 4 generales, pase) y guardado de cada entrega.
- Bancos de práctica (con repaso de misiones anteriores) y de examen.
- Proyecto cada 5 misiones, según aprendizaje basado en proyectos.

## Profundidad y no repetición (regla del 23/11/2026, Avanzado y Medio, todas las materias)

Por qué: las clases y los PDF se estaban acortando y las preguntas volviéndose básicas, y los temas se repetían entre años y entre misiones. La controla sola la máquina con `tools/control_calidad.py` (llamada desde `tools/control_calidad.py`, en los workflows de Avanzado y Medio), ANTES de cargar: si no cumple, no se carga nada y el log dice qué arreglar. Las misiones que ya estaban cargadas (`tools/calidad_existentes.txt`) no se revisan ni se tocan.

**1. Lo ya visto no se vuelve a explicar.** La máquina arma la lista de lo ya visto (términos, definiciones, glosario y ejemplos) de TODAS las misiones anteriores de la misma familia de materias: misiones anteriores del mismo año, años previos y el nivel Medio. Y lee la etiqueta de la misión en `mapa_curricular.relacion` (función `mision_relacion`):
- **Nuevo**: nada de lo anterior; un término ya definido no vuelve ni con redacción parecida (parecido ≥ 30 %).
- **Retoma**: se apoya en lo ya visto para explicar OTRA cosa; no se vuelve a explicar lo visto.
- **Profundiza**: el mismo tema pero MÁS a fondo, nunca igual; una definición parecida a la anterior (≥ 50 %) o un ejemplo repetido (≥ 60 %) frena la carga.
- **No hay repasos** en el PDF ni en la clase: el repaso va en las actividades y el examen.

**2. PDF**: mínimo de palabras por nivel sin contar la carpeta (Avanzado 400, Medio 320, primeros años 200); al menos 2 secciones de etapa 1 y 2 de etapa 2 (1 en primeros años); ejemplo completo con 3 pasos o más.

**3. Clases animadas**: mínimo de escenas y de palabras de voz por clase (Avanzado 8 y 220, Medio 8 y 180, primeros años 6 y 130), con un ejemplo resuelto paso a paso.

**4. Preguntas** (actividades de los niveles 1 a 4 + examen; el Relámpago no cuenta):
- La máquina ya no cree la etiqueta sola. Una pregunta cuenta como pensada si lleva `n` aplicar, analizar o error Y un caso o texto de 12 palabras o más (Medio 9, primeros 6). Los tipos que ya exigen armar o resolver (ordenar, unir, clasificar, tocar el texto, fichas, cuentas, palabras clave) valen por sí solos.
- Recordar: máximo 25 % (Medio 30 %, primeros 40 %).
- Respuestas de una sola palabra: máximo 25 % de las preguntas y consignas de carpeta (Medio 30 %, primeros 40 %).
- Carpeta: al menos 3 de 4 consignas por nivel con un caso o una cuenta (Medio 2, primeros 1).


**Ajuste 24/11:** la repetición solo frena la misma explicación casi idéntica (Retoma/Profundiza pueden reusar el término; en Matemática solo cuenta el ejemplo con los mismos números). La calidad se mide contra las primeras misiones: clase ≥ ~2 min de narración y PDF ≥ ~480 palabras por nivel en Avanzado. Rige solo para misiones nuevas; las ya cargadas siguen exentas.

### Carpeta de Arte (Avanzado · 29/11/2026)

Cada nivel lleva dos preguntas y, al final, una producción (`"tipo": "produccion"`).

**La producción termina en una obra concreta** (un paisaje, un afiche, una historieta, un cuenco, una maqueta…). Dibujar puntos, líneas o muestras sueltas sin crear algo no vale: la técnica de la lección es la herramienta para hacer la obra. Es para secundaria: ni infantil ni un proyecto de diseño enorme. La referencia aprobada es «Un paisaje en profundidad».

- Campos: `titulo`, `que_vas_a_crear`, `consigna`, `desafio` (lo nuevo de este trabajo), `materiales`, `pasos`, `tu_version` (qué decide el alumno), `revisa` (3 o más), `detalle`, `ejemplo_alt`, `ejemplo_pie`, `dificultad`.
- `pasos`: de 4 a 6, cada uno con `titulo`, `texto` (cómo se hace, 15 palabras o más) e `imagen` que muestra cómo va avanzando esa misma obra. El último dibujo es el resultado. Ningún dibujo ni obra se repite en la materia.
- **La dificultad sube un poco lección a lección, no es siempre la misma:** cada una suma una exigencia nueva (`desafio`), `dificultad` es mayor que la anterior y la cantidad de pasos no baja. Se empieza con 4 pasos y el ejemplo de cerca; más adelante hay más pasos y más decisiones propias. En modelado, ensamblado y volumen se construye el objeto de verdad.
- El control no puede juzgar si una obra es realmente más difícil ni si está bien dibujada: eso se revisa mirando las producciones en orden.
- Los dibujos van como archivos en `assets/producciones/` (así la materia no se vuelve pesada). Los de Arte I salen de `tools/carpeta/arte_producciones.py`.

## Carpeta de Lengua (Avanzado · 29/11/2026)

Los alumnos ya leen y escriben en castellano: se pide inferir, explicar el efecto de un texto y usar lo aprendido para cambiarlo.
Cada nivel lleva 4 consignas (`carpeta_tipo`):

1. y 2. `pregunta`: dos preguntas del tema visto.
3. Una de trabajar el texto o la lengua, que rota: `inferir` (leer entre líneas), `comparar`, `gramatica` (gramática con sentido), `revisar` (revisar un borrador), `organizar`, `opinar` (con fundamento) o `transformar`. Lleva el texto y, aparte, la tarea. No se repite el tipo del nivel anterior y la misión usa al menos tres.
4. `escritura`: 1.º y 2.º, textos breves con una base; 3.º y 4.º, textos más completos con condiciones y revisión del borrador; últimos años, producción propia con más autonomía.

La carpeta no se corrige: las cerradas muestran la solución explicada y las abiertas un ejemplo posible y preguntas para revisar.

## Carpeta de Tecnología (Avanzado · 29/11/2026)

Cada nivel lleva 4 consignas (`carpeta_tipo`):

1. y 2. `pregunta`: dos preguntas del tema.
3. Trabajo técnico, que rota según el tema y no repite el del nivel anterior (al menos tres tipos por misión): `analizar` (partes, material y función), `comparar` (alternativas con criterios), `representar` (vistas, medidas o códigos), `diagrama` (bloques de un proceso o sistema), `ensayo` (leer datos y decidir), `falla` (encontrar el error y proponer un arreglo) o `calcular` (con datos). Los datos van en la consigna y, aparte, la tarea.
4. `diseno`: desafío que termina en algo que hace el alumno (prototipo, plano, diagrama, ficha o plan), con pasos numerados.

La dificultad sube de a poco: al principio más guía; después el alumno define criterios, justifica decisiones y prevé fallas (mínimo 4 pasos en las misiones 1 y 2, 5 en la 3 y 4, 6 desde la 5, y dentro de una misión nunca menos que el nivel anterior). Lo que no se puede construir (energía nuclear, procesos industriales, electricidad) termina en un diagrama, plano o ficha. Materiales de casa y ningún experimento riesgoso. La carpeta no se corrige: queda la solución explicada y, para el desafío, un diseño posible y preguntas para revisar.

