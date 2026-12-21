# Banco de la lección interactiva (Matemática) — catálogo
Solo para la lección interactiva (`js/leccion-banco.js` + `js/leccion-banco2.js`). Separado del banco de actividades: no se mezclan.
En la lección: `"ejemplo": {"motor": "<id>", "p": {...}}` (escena para explorar cambiando los números) y `"ejercicio": {"motor": "<id>", "p": {...}}` (botón del tema, con Comprobar y Otros números).

## Ejemplos (explorar)
| Área | Motor (`p`) |
|---|---|
| Divisibilidad | `explorador` (`modo`: multiplos, divisores, primo) · `explorador2` (`modo`: mcd, mcm) · `escalera_factores` |
| Números | `pasoapaso` (`u`: /actividades/pasoapaso/…html) · `binario_lamparas` · `sexagesimal` · `redondeo` · `notacion_cientifica` · `periodo` · `recta_explorar` · `signos` · `potencias_explorar` · `raiz_explorar` · `jerarquia` · `porcentaje_barra` (`modo`: parte, aumento, descuento) |
| Fracciones | `fraccion_barras` (`op`: suma, resta) · `fraccion_area` · `fraccion_cantidad` |
| Proporcionalidad | `proporcionalidad` (`modo`: directa, inversa) · `escala` · `velocidad` |
| Medidas | `escalera_unidades` (`magnitud`: longitud, capacidad, masa, superficie, volumen) |
| Geometría | `transportador` · `triangulo` · `poligono_angulos` · `area_figura` (`figura`: rectangulo, triangulo, paralelogramo, rombo, trapecio) · `volumen_cubitos` · `circulo` |
| Álgebra | `valor_numerico` · `terminos_semejantes` · `patron_figuras` · `balanza` · `monomio` · `distributiva` |
| Funciones | `plano_cartesiano` · `funcion_lineal` |
| Estadística y probabilidad | `frecuencias` · `medidas` · `urna` · `combinaciones_tabla` |

## Ejercicios (botón del tema)
| Área | Motor (`p`) |
|---|---|
| Divisibilidad | `cajas` (`modo`: multiplos, divisores, primos, divisible, fraccion1) · `mcd_guiado` · `mcd_mcm_problemas` |
| Números | `llevar` (`modo`: equivalentes, irreducibles, potencias, raices, sumas) · `ordenar` (`modo`: enteros, decimales, fracciones) · `recta` · `posicional` (`modo`: ubicar, decimal) · `columnas` (`op`: suma, resta, mixta) · `letras` (`modo`: pagare, dictado, fraccion) · `binario_conv` · `sexagesimal_conv` · `redondear` · `notacion` · `decimal_tipo` · `combinadas` · `porcentaje` (`modo`: parte, que, aumento, descuento) |
| Fracciones | `fraccion_operar` (`op`: suma, resta, producto, division) · `fraccion_cantidad_x` |
| Proporcionalidad | `proporcional` · `regla_de_tres` (`modo`: directa, inversa) · `regla_tres_compuesta` · `escala_x` · `velocidad_x` |
| Medidas y geometría | `convertir_unidades` (`magnitud`) · `angulo_tipo` · `angulo_falta` (`modo`: triangulo, cuadrilatero, complementario, suplementario) · `area_perimetro` (`que`: area, perimetro; `figura`) · `volumen` |
| Álgebra | `valor_numerico_x` · `reducir_terminos` · `patron_termino` · `ecuacion` (`modo`: simple, dos_miembros) · `ecuacion_denominadores` · `traducir` · `monomio_x` · `polinomio_operar` (`op`: suma, resta) · `distributiva_x` |
| Funciones | `coordenadas_plano` · `funcion_tabla` |
| Estadística y probabilidad | `tabla_frecuencias` · `media_moda_mediana` (`que`: media, moda, mediana) · `barras_armar` · `probabilidad` · `combinaciones` |

Si un tema necesita un motor que no está, se crea en el banco (con su prueba automática) antes de escribir la lección: no se fuerza uno que no corresponde.

## Agregados (26/11/2026)
| Motor | Tipo | Para qué | `p` |
|---|---|---|---|
| `valor_posicional` | ejemplo | escribís un número y ves cada cifra en su lugar, cuánto vale y la descomposición; con `leer`, los períodos y cómo se lee | `{"modo":"valor"\|"leer"}` |
| `comparar_naturales` | ejemplo | dos números: cuenta cifras y marca la primera cifra distinta | — |
| `sexa_operar` | ejemplo | suma y resta de tiempos (o ángulos con `angulo`) con los canjes de a 60 a la vista | `{"modo":"angulo"}` opcional |
| `descomponer` | ejemplo | cada cifra se convierte en un bloque de color con su valor | `{"modo":"aditiva"\|"potencias"}` |
| `descomponer_x` | ejercicio | escribir el valor de cada cifra (o el exponente de cada potencia) | `{"modo":"potencias"}` opcional |
| `binario_pasar` | ejemplo | escalera de divisiones por 2 (a_binario) o valor de cada lugar (a_decimal) | `{"modo":"a_binario"\|"a_decimal"}` |
| `sexa_operar_x` | ejercicio | sumar o restar dos tiempos (o ángulos con `angulo`) | `{"modo":"angulo"}` opcional |

`pasoapaso` NO va como ejemplo de la lección: repite en texto la explicación. Queda para otros usos.
| `potencias10_x` | ejercicio | solo potencias de 10 (exponentes naturales) y ×÷ por 10, 100, 1.000 | — |
| `binario_lugares_x` | ejercicio | valores de los lugares en binario y qué números pueden ser binarios (sin pasar de sistema) | — |

Modos agregados: `binario_conv` `{"modo":"a_binario"|"a_decimal"|"ambos"}` · `sexagesimal_conv` `{"modo":"convertir"|"ambos"}` (convertir = sin sumar).
Para cargar actividades o examen cambiados en una misión YA cargada, el archivo lleva `"actualizar_preguntas": true` (si no, la máquina no las toca).

## Ejemplos PASO A PASO (26/11/2026)
TODOS los ejemplos del banco (45) muestran el procedimiento de a un paso: helper `pasoAPaso(v, P)` en `js/leccion-banco2.js` (`P = [{vis, txt}]`, "Siguiente paso ▶", una línea por paso) y marca `pasos: true`. En `escena()`, `dibujar` puede devolver la lista de pasos. Un ejemplo NUEVO se hace igual; el control no deja usar en una lección un ejemplo sin `pasos: true`. (`pasoapaso`, el de texto largo, no va en lecciones.)

## Naturales y potencias (Matemática I, Misiones 2 y 3)
| Motor | Tipo | `modo` |
|---|---|---|
| `naturales` | ejemplo paso a paso | asociativa, inversa, descomposicion, compensacion, multiplicar, distributiva (`op`: resta), mental, division, relacion, falta, redondear, estimar, pasos |
| `naturales_x` | ejercicio | asociativa, inversa, descomposicion, compensacion, multiplicar, distributiva (`op`: resta), mental, division, relacion, redondear, estimar, pasos |
| `potencias_n` | ejemplo paso a paso (solo naturales) | potencia, cuadrado_cubo, crecen, producto, cociente, potencia_potencia, distributiva, no_suma, raiz_cubica, raiz_grande, lado_area, arista_volumen, perfectos |
| `potencias_n_x` | ejercicio | potencia, base_exp, cuadrado_cubo, producto, cociente, potencia_potencia, distributiva, no_suma, raiz_cuadrada, raiz_cubica, raiz_grande, estimar_raiz, lado_area, arista_volumen, perfectos |

## Combinadas, calculadora y divisibilidad (Matemática I, Misiones 4 y 5)
| Motor | Tipo | `modo` |
|---|---|---|
| `jerarquia` / `combinadas` | ejemplo / ejercicio | basica, izq, terminos, parentesis, corchetes, enunciado, potencias, raiz (sin modo: mezcla, no usar en lecciones) |
| `calculadora` / `calculadora_x` | ejemplo / ejercicio | comun, estimar, tipeo |
| `divis` | ejemplo | patron, suma, multiplo, contraejemplo, reparto, cual, pistas |
| `divis_x` | ejercicio | multiplo_n, repite, cuantos_div, suma, multiplo, contraejemplo, reparto, cual, pistas |
En la práctica, un campo puede llevar `acepta: function (x) {…}` cuando hay varias respuestas válidas.

## Criterios y factorización (Matemática I, Misiones 6 y 7)
| Motor | Tipo | `modo` |
|---|---|---|
| `criterios` / `criterios_x` | ejemplo / ejercicio | 2_5_10, 3_9, 4_8, 6, 11, combinar |
| `factores` | ejemplo | criba, esprimo, divisores, mcd_desc, mcm_desc, producto, tres |
| `factores_x` | ejercicio | esprimo, desc, cuantos, mcd, mcm, coprimos, producto, tres |

### Fracciones (Matemática I · Misiones 8 y 9)
- `fracciones` (ejemplo, paso a paso) y `fracciones_x` (ejercicio, `modo` obligatorio). Modos: parte, cociente, tipos (propias/impropias/mixtos), equivalentes, irreducible, cruzados, recta, entre (densidad), comparar, referentes, mixtos (suma), inverso, division (cuántas veces entra), combinadas, potencia.
## Primer grado (Nivel Medio · Matemática 1, Misiones 1 y 2) — 26/11/2026
Todo en imprenta mayúscula, con dibujos grandes y números chicos.
| Motor | Tipo | `modo` |
|---|---|---|
| `primeros` | ejemplo paso a paso | contar (`max`), cantidad (`max`), mas_menos (`igual`), uno_a_uno (`igual`), igualar (`op`: agregar, quitar), tren (`desde`, `hasta`), decena (`ini`), leer (`forma`: escribir), anterior_siguiente, mayor_menor |
| `primeros_x` | ejercicio | contar (`min`, `max`), grupo, mas_menos, igual, parejas, alcanza, agregar, quitar, falta (`desde`, `hasta`), decena, leer, escribir, anterior_siguiente, mayor_menor |

### Decimales y enteros (Matemática I · Misiones 10 y 11)
- `decimales` / `decimales_x` (`modo` obligatorio): frac_dec, dec_frac, comparar, cual (¿exacto o periódico?), puro_frac, suma, resta, producto, division, estimar.
- `enteros` / `enteros_x` (`modo` obligatorio): situacion, opuesto, distancia, comparar, intervalo, absoluto; `enteros_x` además abs_opuesto.
- Misiones 12 y 13: `enteros` / `enteros_x` suman modos suma, resta, suprimir, division, combinadas, cuadrado (−3² y (−3)²), raiz; `enteros_x` además producto y potencia.
- Misiones 14 y 15: `razones` / `razones_x` (razon, proporcion, fundamental, desconocido) y `algebra` / `algebra_x` (equivalentes, un_valor, recursiva). `modo` obligatorio.

## Primer grado hasta 100 (Nivel Medio · Matemática 1, Misiones 3 y 4) — 26/11/2026
Cuadro desde el 0, de a 10 por fila (los redondos quedan en el margen izquierdo).
| Motor | Tipo | `modo` (y `p`) |
|---|---|---|
| `primeros` | ejemplo paso a paso | cuadro (`que`: contar, fila, columna, bajar; `hasta`: 30, 50, 100) · saltos (`de`: 2, 5, 10) · anterior_siguiente y tren ahora aceptan `min`/`max` y `desde`/`hasta` hasta 100 |
| `primeros_x` | ejercicio | cuadro (`que`: falta, fila, columna, bajar; `hasta`) · saltos (`de`) · redondo (`max`: después de un 9) · redondos (nombre de los redondos) · anterior_siguiente con `min`/`max` |
| `primeros` / `primeros_x` (Misiones 5 y 6) | ejemplo / ejercicio | comparar2 (hasta 99, decenas primero) · ordenar3 (`orden`: asc, desc) · recta100 (`que`: ubicar o saltar con `dir`: adelante, atras) · decenas (`que`: contar, escribir, desarmar; ejercicio: contar con `max`, cuantas, armar, desarmar) |
| `primeros` / `primeros_x` (Misiones 7 y 8) | ejemplo / ejercicio | dinero (`que`: contar, pagar, falta, caro; sin palabras de Argentina) · sumar (`que`: juntar, agregar, palitos, cuenta) |
| `primeros` / `primeros_x` (Misiones 9 y 10) | ejemplo / ejercicio | restar (`que`: sacar, atras, comparar, cuenta) · diez (`que`: cuadro, falta, parejas, dados) |
| `primeros` / `primeros_x` (Misiones 11 y 12) | ejemplo / ejercicio | dobles (`que`: espejo, iguales, casi, tabla) · decenas_op (`que`: sumar, restar, atras10; ejercicio también contar10) |
| `primeros` / `primeros_x` (Misiones 13 y 14) | ejemplo / ejercicio | problema (`tipo`: juntar, agregar, avanzar, completar, quitar, comparar, falta_resta; ejercicio también mezcla y operacion = ¿suma o resta?) |
| `primeros` / `primeros_x` (Misión 15) | ejemplo / ejercicio | calcu (`que`: partes, teclas con `op`: suma o resta, controlar, uno_diez con `op`: mas1, mas10, menos10) |
| `primeros` / `primeros_x` (Matemática 2, Misiones 1 y 2) | ejemplo / ejercicio | centenas (`que`: contar, escribir; ejercicio también leer; `min`/`max` de cajas) · serie (`de`: 1, 10, 100; `dir`: sube, baja, mezcla; `desde`/`hasta`) |
| `primeros` / `primeros_x` (Matemática 2, Misiones 3 y 4) | ejemplo / ejercicio | valor (ejercicio también `que`: desarmar); ejemplo acepta `c`, `d`, `u` iniciales (p. ej. d: 0 para el cero en el medio); desarmar acepta `cmax` y `cero` · comparar3 · orden3 (`orden`: desc) · recta1000 (ejercicio también `que`: entre) · redondos3 (ejercicio) |
| `primeros` / `primeros_x` (Matemática 2, Misiones 5 y 6) | ejemplo / ejercicio | cambia (`op`: 1, 10, 100); `max` e `ini` acotan el número (p. ej. max 199, ini 199 para mostrar 199 + 1) · dinero2 (`que`: contar, vuelto, sumar, caro; billetes de $50 a $500, sin la palabra vuelto) |
| `primeros` / `primeros_x` (Matemática 2, Misiones 7 y 8) | ejemplo / ejercicio | mental (`que`: chica con `esc` 10 o 100, falta100, desarmar, truco; `op`: suma o resta) |
| `primeros` / `primeros_x` (Matemática 2, Misiones 9 y 10) | ejemplo / ejercicio | columna (`op`: suma o resta; `lleva`: true para me llevo 1 / canje; ejercicio también `que`: estimar, control) |
| `primeros` / `primeros_x` (Matemática 2, Misiones 11 y 12) | ejemplo / ejercicio | problema ahora acepta `esc` (números grandes: 50 → de 100 a 450) y `tipo`: dospasos · prop (`que`: conmuta, amigos, dobles, familia) |
| `primeros` / `primeros_x` (Matemática 2, Misiones 13 y 14) | ejemplo / ejercicio | mult (`que`: grupos, signo, arreglo, girar; ejercicio también filas) |
| `primeros` / `primeros_x` (Matemática 2, Misión 15) | ejemplo / ejercicio | por10 (`de`: 10 o 100; `que`: cifras; ejercicio también problema, cuantos0) |
- `primeros` / `primeros_x` modo `miles`: números de 4 cifras con camiones de 1.000, cajas de 100, paquetes de 10 y sueltos (que: contar | escribir | leer). `serie` acepta pasos de 1.000 y muestra el punto de miles. (Mat3 m1)
- `primeros` / `primeros_x` modos de 4 cifras (Mat3 m2 y m3): `comparar4`, `orden4` (orden: desc), `vecinos4` (anterior y siguiente), `recta10000` (que: entre), `valor4` (que: desarmar | juntar), `armar4` (tarjetas; que: menor | mezcla), `cambia4` (op: 1 | 10 | 100 | 1000).
- Misiones 16 y 17: `ecuaciones` (verificar, inversa, dos_miembros, problema) / `ecuaciones_x` (verificar, problema) y `geometria` (relaciones, rectas, bisectriz, mediatriz, copiar) / `geometria_x` (relaciones, rectas, bisectriz, mediatriz, triangulo). `modo` obligatorio.
- Misiones 18 y 19: `figuras` / `figuras_x` (exterior, isosceles, ecuacion, paralelogramo, cuadrilateros, diagonales, suma360; `figuras_x` además clasificar) y `medida` / `medida_x` (perimetro, misma_unidad, circulo, compuesta, capacidad). `modo` obligatorio.

### Matemática I M20 y Matemática II (todas) · `modo` obligatorio
- `datos` / `datos_x`: circular, lineas, media_moda (sin mediana), muestral, azar.
- `racionales` / `racionales_x`: recta_neg, punto_medio, mixto (periódico mixto → fracción), mezcla (fracción + decimal), pot_neg, exp_neg, raiz_frac.
- `porcentajes` / `porcentajes_x`: factor, sucesivos, interes, variacion, compuesta (regla de tres compuesta).
- `ecuaciones2` / `ecuaciones2_x`: parentesis, denominadores, casos (una / ninguna / infinitas), despejar; `ecuaciones2_x` además densidad.
- `funciones` / `funciones_x`: es_funcion, grafico (creciente/decreciente, ordenada al origen).
- `geometria2` / `geometria2_x`: paralelas (transversal), pitagoras, congruencia (LLL, LAL, ALA), cuerpos (caras, aristas, vértices, Euler).

### Lengua (Lengua y Literatura I y II) · datos escritos en sesión en `p.items`
Marcas en textos: `{{frase|explicación}}` (ejemplos) y `[[frase|etiqueta]]` / `[[ok/mal1/mal2]]` / `[[palabra]]` (ejercicios). Prueba automática: `tools/interactiva/prueba-lengua.html` (abre cada motor con datos de muestra y verifica que la respuesta correcta pase).
- Ejemplos paso a paso: `marcar`, `versiones` (narrador, registro, variedades), `transformar` (reescritura: cohesión, registro, mostrar, expandir, unir, directo→indirecto), `palabra` (tilde), `vocales` (diptongo/hiato), `oracion` (análisis con bloques: S/P, núcleos, MD/MI/aposición, tácito, compuesta), `conjugador` (genera verbos regulares; perfecto vs imperfecto), `clases` (clases de palabras por color), `formacion` (prefijo+raíz+sufijo), `capas` (idea principal + prueba del borrado, estructura, causa-efecto, hecho/opinión, preguntas de la noticia), `esquema` (cuadro sinóptico o cuadro comparativo), `linea_tiempo` (orden del relato vs cronológico), `recursos` (metáfora, comparación, personificación, hipérbole, ironía), `verso` (versos, estrofas, rima), `personaje` (rasgos al inicio y al final), `conectores`, `formato` (carta, mail, formulario, reseña…), `revision` (lista de revisión sobre un borrador), `citar` (cita, paráfrasis y referencia).
- Ejercicios: `marcar_x` (tocar), `etiquetar_x`, `analizar_x` (etiquetas sintácticas a bloques), `completar_x` (huecos con opciones), `completar_banco_x` (fichas a huecos), `conjugar_x` (genera casos), `tilde_x`, `silabas_x`, `puntuar_x`, `ordenar_x`, `clasificar_x`, `elegir_x`, `unir_x`, `armar_x`, `borrar_x` (prueba del borrado), `transformar_x` (reescribir con control de lo pedido), `escribir_x` (producción con lista que se tilda sola), `relacion_x` (relación + conector), `dictado_x` (lee en voz alta y marca errores).
- `primeros` / `primeros_x` (Mat3 m4 y m5): `dinero4` (que: contar | formar | caro | vuelto; vuelto con `pago: 10000`) y `sumar4` (que: redondos | descomp | estimar | dobles | falta1000).
- `primeros` / `primeros_x` (Mat3 m6 y m7): `columna` acepta `cifras: 4` (cuentas de 4 cifras en columnas, con lleva, op resta, que estimar/control) y nuevo `problema4` (tipo: distancia | inicio (dir: quitar | mezcla) | pasos | inventar).
- `primeros` / `primeros_x` (Mat3 m8 y m9): `calcu4` (que: estimar | control | rota | problema; calculadora con números de 4 cifras) y `serie_prop` (que: serie | tabla | problema; tablas de una cantidad que se repite).
- `primeros` / `primeros_x` (Mat3 m10 y m11): `pitagorica` (que: armar | regular | tabla con min/max; ejercicio `solo`: lista de tablas) y `por10m` (de: 10 | 100 | 1000; que: redondos | problema).
- `primeros` / `primeros_x` (Mat3 m12 y m13): `mult1` (que: descomp | columna | lleva | estimar; multiplicar por una cifra) y `combina` (que: arreglo | grande | prendas | problema; organizaciones rectangulares y combinaciones).
- `primeros` / `primeros_x` (Mat3 m14 y m15): `divide3` (que: grande | grupos | resto | restando | tabla | comprobar | problema; repartos, grupos y división con resto).

## Naturales (todas las materias del área, secundaria y Nivel Medio) · `js/leccion-banco-nat.js` (27/11/2026)
Regla del área: cada ejemplo tiene su propio formato visual (no se repite el mismo molde). Todos paso a paso. Prueba: `python3 tools/interactiva/prueba-nat.py` (casos en `tools/interactiva/casos-nat.json`).
| Ejemplo | Ejercicio | Qué muestra | `p` |
|---|---|---|---|
| `partes` | `partes_x` (tocar el número) | dibujo con rótulos de a uno | `figura` o `figuras`: celula_animal, celula_vegetal, flor, planta, ojo, corazon, tierra, neurona, bacteria, virus, suelo · o `items` propios con emoji |
| `recorrido` | `recorrido_x` (ordenar) | una ficha viaja por estaciones y se transforma | `recorrido(s)`: digestion, sangre, aire, savia, reflejo, orina |
| `ciclo` | `ciclo_x` (etapa que falta) | rueda de etapas | `ciclo(s)`: agua, carbono, nitrogeno, rana, mariposa, celular, rocas, planta |
| `red_trofica` | `red_trofica_x` (`que`: rol, energia, quitar) | niveles, flechas, regla del 10 %, quitar una especie | `red`: pastizal, laguna, monte |
| `clave` | `clave_x` | clave dicotómica en escalera | `clave(s)`: vertebrados, invertebrados, plantas, reinos |
| `plato` | `plato_x` (grupos de alimentos) | plato recomendado contra una comida | `items` opcional |
| `osmosis` | `osmosis_x` | membrana, agua y célula que se hincha o arruga | `celula` |
| `enzima` | `enzima_x` | llave y cerradura, curva de actividad | — |
| `punnett` | `punnett_x` | gametos, cuadro y proporciones | `rasgo`: arveja, flor, grupo, daltonismo |
| `adn` | `adn_x` (`que`: complementaria, arn, aminoacido) | replicación, transcripción, traducción, mutación | `secuencia`, `modo` |
| `mitosis` | `mitosis_x` (`que`: orden, cuenta) | cromosomas fase por fase | `modo`: mitosis, meiosis |
| `tiempo_geo` | `tiempo_geo_x` (ordenar) | historia de la Tierra en un día o en una cancha | `modo`: reloj, cancha |
| `poblacion` | `poblacion_x` | curvas J y S | `modelo` |
| `epidemia` | `epidemia_x` | cadena de contagios, R₀ y vacunación | — |
Herramientas comunes en `H.nat` (dibujo SVG, elegir, ordenar, tocar) para los archivos que siguen: `leccion-banco-nat2.js` (materia y química) y `leccion-banco-nat3.js` (física, Tierra y espacio).

### Naturales parte 2 · `js/leccion-banco-nat2.js`: materia, química y laboratorio
| Ejemplo | Ejercicio | Qué muestra |
|---|---|---|
| `particulas` | `particulas_x` | modelo de partículas, estados y cambios de estado (agua, alcohol, hierro, nitrógeno, mercurio) |
| `mezclas` | `mezclas_x` | separar mezclas con el aparato dibujado (filtración, evaporación, imantación, decantación, tamización) |
| `densidad` | `densidad_x` | d = m/V, el objeto flota o se hunde en distintos líquidos |
| `atomo` | `atomo_x` | modelo de Bohr de Z = 1 a 20, iones (`p.z`) |
| `tabla_periodica` | `tabla_periodica_x` (tocar) | período, grupo, valencia, metales y tendencias |
| `enlace` | `enlace_x` (clasificar) | iónico y covalente con puntos de Lewis (NaCl, H₂O, O₂, CO₂, CH₄) |
| `ecuacion_quimica` | `ecuacion_quimica_x` | balancear contando átomos |
| `ph` | `ph_x` | escala de pH con sustancias de la casa |
| `gases` | `gases_x` | pistón: Boyle, Charles y Gay-Lussac (`p.ley`) |
| `carbono` | `carbono_x` | cadenas de carbono, hidrógenos, fórmula y nombre (alcanos, alquenos, alquinos, alcoholes, ácidos) |
| `radiactividad` | `radiactividad_x` | semivida con grilla de átomos |
| `instrumento` | `instrumento_x` | leer termómetro, probeta, regla y balanza; apreciación (`p.instrumentos`) |
| `tamanos` | `tamanos_x` (ordenar) | escala de potencias de 10, de una persona a un átomo |
| `grafico` | `grafico_x` | gráfico que se dibuja punto por punto; `p.items` propios {nombre, x, y, series, marcas, cierre} |
| `experimento` | `experimento_x` | pregunta, hipótesis, variables, montaje, resultados, conclusión; `p.items` propios |

### Naturales parte 3 · `js/leccion-banco-nat3.js`: física, Tierra y espacio
| Ejemplo | Ejercicio | Qué muestra |
|---|---|---|
| `circuito` | `circuito_x` | ley de Ohm, serie y paralelo, lámparas que brillan, qué pasa si se quita una (`p.modo`) |
| `movimiento` | `movimiento_x` | MRU, MRUV, caída libre y tiro vertical: el móvil y los gráficos x-t y v-t (`p.modo`) |
| `fuerzas` | `fuerzas_x` | diagrama de cuerpo libre en el piso o en un plano inclinado, leyes de Newton |
| `vectores` | `vectores_x` | suma gráfica, resultante y componentes |
| `palanca` | `palanca_x` | ley de la palanca y los tres géneros (`p.genero`) |
| `energia` | `energia_x` | montaña rusa o péndulo con barras de energía (`p.escena`) |
| `onda` | `onda_x` | amplitud, longitud de onda, frecuencia, v = λ·f, sonido |
| `luz` | `luz_x` | sombras, reflexión y refracción (`p.modo`) |
| `calor` | `calor_x` | equilibrio térmico y Q = m·c·ΔT |
| `fluidos` | `fluidos_x` | presión hidrostática y empuje (`p.modo`: presion, empuje) |
| `iman` | `iman_x` | polos, campo magnético, brújula y electroimán (`p.modo`) |
| `tierra_luna` | `tierra_luna_x` | día y noche, estaciones y fases de la Luna (`p.modo`: dia, estaciones, fases) |
| `sistema_solar` | `sistema_solar_x` (ordenar) | distancias y tamaños a escala (`p.modo`: dist, tam) |
En total el banco de Naturales tiene 42 ejemplos y 42 ejercicios. La prueba `prueba-nat.py` corre 91 casos.

## Sociales · `js/leccion-banco-soc.js` (27/11/2026)
Historia, Geografía, Ciudadanía, Filosofía, Economía y Ciencias Sociales. Cada ejemplo con formato visual propio, paso a paso, y su práctica. Prueba: `python3 tools/interactiva/prueba-nat.py <motor>`.
| Ejemplo | Ejercicio | Qué muestra | `p` |
|---|---|---|---|
| `linea_historica` | `linea_historica_x` (siglo, años entre fechas, también a. C.) | línea de tiempo con siglos y años transcurridos | `linea`: america, antigua, contemporanea · o `items` [{t, a, e}] |
| `coordenadas` | `coordenadas_x` (tocar la ciudad) | latitud y longitud en la grilla | — |
| `escala_mapa` | `escala_mapa_x` | medir con regla y pasar a km | — |
| `husos` | `husos_x` | husos horarios y relojes | — |
| `piramide_poblacion` | `piramide_poblacion_x` | pirámide joven, adulta y envejecida (datos aproximados) | — |
| `indicadores` | `indicadores_x` | densidad, natalidad, mortalidad, crecimiento natural | — |
| `circuito_productivo` | `circuito_productivo_x` (sectores) | etapas, sectores y valor agregado | `producto`: pan, yerba, remera |
| `mercado` | `mercado_x` | oferta, demanda, escasez, exceso y equilibrio | — |
| `inflacion` | `inflacion_x` | canasta que se encarece y poder de compra | — |
| `flujo_circular` | `flujo_circular_x` | familias, empresas y Estado | — |
| `desigualdad` | `desigualdad_x` | ingreso por quintiles y brecha | — |
| `estado` | `estado_x` (poderes) | tres poderes en tres niveles | `nivel` |
| `ley` | `ley_x` (ordenar) | cómo se hace una ley | — |
| `dhondt` | `dhondt_x` | reparto de bancas | — |
| `fuente` | `fuente_x` (primaria o secundaria) | análisis de una fuente: autor, fecha, intención | — |
| `causas` | `causas_x` (tipo de causa) | árbol de causas y consecuencias | `proceso`: mayo, industrial, crisis29 |
| `piramide_social` | `piramide_social_x` (ordenar) | sociedad feudal y colonial | `sociedad` |
| `migraciones` | `migraciones_x` (expulsión o atracción) | origen, destino y factores | `caso`: europea, regional, campo |
| `balanza_argumentos` | `balanza_argumentos_x` | argumentos a favor y en contra que inclinan la balanza | `debate`: uniforme, celulares, voto16 |
| `dilema` | `dilema_x` | un dilema desde la ética de las consecuencias, del deber y de la virtud | — |

## Nivel Medio: todas las áreas (js/leccion-banco-medio.js) — 27/11/2026
Para primaria, sobre todo de 1.º a 3.º: dibujos grandes y poco texto. Cada motor tiene su ejemplo paso a paso y su práctica (`_x`). Con `may: true` todo va en IMPRENTA MAYÚSCULA (1.º y 2.º); Tecnología y Ciudadanía escriben la explicación en minúscula. Para 4.º a 6.º sirven además los motores de secundaria que encajan (Naturales: partes, ciclo, red_trofica, recorrido, particulas, mezclas, densidad, circuito, iman, luz, calor, fuerzas, energia, sistema_solar, tierra_luna; Sociales: linea_historica, coordenadas, escala_mapa, circuito_productivo; Lengua: los de gramática y tildes de leccion-banco2.js).

| Área | Motor | Parámetros (`p`) |
|---|---|---|
| Lengua | `letras` / `letras_x` | `letras` (lista, ej. ["M","P"]); práctica `modo`: inicial, dibujo |
| Lengua | `silabas` / `silabas_x` | `palabras`; práctica `modo`: contar, armar |
| Lengua | `armar_palabra` / `armar_palabra_x` | — |
| Lengua | `oracion` / `oracion_x` | `modo`: (orden, mayúscula y punto) o signos (¿? ¡!) |
| Lengua | `rimas` / `rimas_x` | — |
| Lengua | `abecedario` / `abecedario_x` | orden alfabético |
| Lengua | `numero_genero` / `numero_genero_x` | `modo`: (singular y plural) o genero |
| Lengua | `ortografia` / `ortografia_x` | `modo`: mp_mb, r_rr, gue_gui, b_v, c_s_z, h |
| Lengua | `cuento` / `cuento_x` | inicio, problema y final con viñetas; práctica: ordenar el cuento |
| Naturales | `cuerpo` / `cuerpo_x` | `modo`: (partes) o sentidos |
| Naturales | `animales` / `animales_x` | ficha por fuera; práctica `criterio` 0 a 4 (cubierta, se mueve, come, vive, nace) |
| Naturales | `planta` / `planta_x` | `modo`: (partes) o ciclo |
| Naturales | `materiales` / `materiales_x` | pruebas de propiedades; práctica `prop` 0 a 3 |
| Naturales | `calor_frio` / `calor_frio_x` | `t`: temperatura inicial; estados del agua |
| Naturales | `sombras` / `sombras_x` | `h`: hora; día, noche y sombras |
| Naturales | `clima` / `clima_x` | tiempo atmosférico y ropa |
| Naturales | `crecer` / `crecer_x` | `ser`: personas, gallina, rana, mariposa, vaca |
| Naturales | `lavado` / `lavado_x` | lavarse las manos: los cinco pasos (selector del momento); práctica: qué paso falta |
| Naturales | `registro` / `registro_x` | observar, contar y anotar en una tabla; práctica: contar y elegir qué se anota |
| Naturales | `medir` / `medir_x` | medir partes del cuerpo con cuadraditos y comparar; práctica: contar cuadraditos o elegir la tira más larga |
| Naturales | `cubierta` / `cubierta_x` | la lupa muestra de cerca pelos, plumas, escamas, caparazón o piel desnuda; `solo` (cubiertas del selector); práctica: qué cubierta o qué animal ve la lupa (`todas` suma caparazón y piel desnuda) |
| Naturales | `desplazamiento` / `desplazamiento_x` | pista con aire, tierra y agua: la parte del cuerpo y el camino que deja (camina, vuela, nada, salta, repta); `solo` (formas ya explicadas); práctica: por la parte del cuerpo o por el camino |
| Naturales | `dieta` / `dieta_x` | el plato del animal: cada alimento es planta o animal → come plantas, otros animales o de todo; práctica: cómo come o de quién es el plato |
| Naturales | `dientes` / `dientes_x` | la boca da pistas: dientes filosos, chatos o de los dos, pico en gancho o pico fuerte; práctica: qué come por la boca |
| Naturales | `agrupar` / `agrupar_x` | los mismos seis animales en aros según el rasgo elegido (cubierta, se mueve, come); práctica: quién no va en el grupo o qué rasgo se usó |
| Naturales | `animales` (agregado) | `rasgos` (índices de lo que muestra la ficha) y `solo` (animales del selector, en ese orden); `animales_x` acepta `valores` (solo esas categorías) |
| Naturales | `hojas` / `hojas_x` | hoja dibujada: forma (alargada, redonda, como una mano, como una aguja) y borde (liso o con dientes); con `modo: partes`, lámina, nervaduras y pecíolo (la práctica es tocar en la hoja); práctica `que`: forma o borde |
| Naturales | `comparar_hojas` | dos hojas lado a lado: forma, borde y tamaño, y en qué se parecen (sin práctica propia: usar una genérica) |
| Naturales | `porte` / `porte_x` | árbol, arbusto o hierba al lado de un chico: tamaño y tallo |
| Naturales | `necesita` / `necesita_x` | la planta (ser vivo) y lo que necesita: luz, agua, suelo y aire (seres inertes); práctica: qué le pasa a la planta en cada lugar |
| Naturales | `maceta` / `maceta_x` | experimento con dos macetas iguales y un solo cambio (luz, agua o demasiada agua), día 1, 5 y 10; práctica: qué cambió o cómo va a estar |
| Naturales | `cuaderno` / `cuaderno_x` | página del cuaderno de campo: lugar, dibujo y anotaciones; práctica: qué le falta a la página o qué se puede anotar |
| Naturales | `ambientes` / `ambientes_x` | escena de aire, tierra y agua: los animales de cada ambiente (`zona`: TIERRA, AGUA, AGUA Y TIERRA); práctica: dónde vive (`solo` limita los ambientes) |
| Naturales | `necesidades` / `necesidades_x` | agua, alimento, aire y un lugar para un perro, un pez, una planta o un chico; práctica: qué le falta |
| Naturales | `laguna` / `laguna_x` | la laguna por partes (agua, orilla con barro, aire) y quién vive en cada una; práctica: tocar la parte donde vive |
| Naturales | `habitantes` | los habitantes de la laguna (también las plantas) y lo que no es habitante (seres inertes); práctica con una genérica |
| Naturales | `vivo_inerte` / `vivo_inerte_x` | cuatro preguntas (nace, crece, se alimenta, tiene crías o semillas) → ser vivo o ser inerte; práctica: clasificar |
| Naturales | `material_de` / `material_de_x` | objeto → material → de dónde viene (madera, vidrio, metal, plástico, lana, papel, arcilla); práctica: de qué es o qué material es |
| Naturales | `partes_objeto` | un objeto con varios materiales (lápiz, zapatilla, mochila, silla), parte por parte; práctica con una genérica |
| Naturales | `linterna` / `linterna_x` | linterna, material y pared: transparente, translúcido u opaco (`solo`: tipos ya explicados) |
| Naturales | `a_traves` / `a_traves_x` | un gato detrás del material: se ve clarito, borroso o nada |
| Naturales | `doblar` / `doblar_x` | tira que se dobla o no: flexible o rígido (el vidrio se rompe) |
| Naturales | `elegir_material` / `elegir_material_x` | para qué sirve el objeto → se prueba cada material → el adecuado |
| Naturales | `materiales` (agregado) | `props` (pruebas que se muestran) y `solo` (objetos del selector) |
| Naturales | `mezcla_solidos` / `mezcla_solidos_x` | dos cosas separadas → juntas en un bol → se ven las partes; una sola cosa no es mezcla; práctica: ¿es una mezcla? |
| Naturales | `separar_mano` / `separar_mano_x` | sacar con los dedos una de las cosas, de a una; la práctica es tocar los granos para sacarlos |
| Naturales | `vaso_agua` / `vaso_agua_x` | vaso con agua: arena, piedra, aceite, corcho, tierra u hojita; al fondo, flota o se asienta esperando |
| Naturales | `colador` / `colador_x` | colador con agujeros: qué queda arriba y qué pasa (la tierra pasa) |
| Naturales | `filtro` / `filtro_x` | filtro de papel: atrapa tierra, café o arena fina; práctica: ¿colador o filtro? |
| Naturales | `disolver` / `disolver_x` | echar y revolver: se disuelve (ya no se ve, pero sigue: el agua queda dulce o salada) o no |
| Naturales | `prueba_disolver` | tabla de pruebas que se llena fila por fila (sin práctica propia: usar una genérica) |
| Naturales | `camino_sol` / `camino_sol_x` | el sol de un lado al otro: amanecer, mañana, mediodía, tarde, atardecer y noche, con las comidas del día |
| Naturales | `gira_tierra` / `gira_tierra_x` | la Tierra gira frente al sol y Tomi pasa del día a la noche; práctica: ¿día o noche para Tomi? |
| Naturales | `luna_luz` | la luna no tiene luz propia: el sol la ilumina (como una pelota con linterna); también se ve de día |
| Naturales | `fases` / `fases_x` | nueva, creciente, llena y menguante (vista desde el hemisferio sur); práctica: nombre o fase que sigue |
| Naturales | `cielo` | cielo de día y de noche, con lo que se ve en cada uno (práctica con una genérica) |
| Naturales | `registro_cielo` / `registro_cielo_x` | hoja con dos cuadros (día y noche), dibujo y hora; práctica: qué está mal o qué falta |
| Naturales | `nubes` / `nubes_x` | nubes blancas o grises; con la lupa se ven las gotitas; práctica: ¿puede llover? |
| Naturales | `lluvia` / `lluvia_x` | de las gotitas en la nube a los charcos (práctica: ordenar) |
| Naturales | `viento` / `viento_x` | control de fuerza (sin viento, brisa, viento, ventarrón): bandera, árbol, hojas y barrilete |
| Naturales | `termometro` / `termometro_x` | termómetro de 0 a 50 °C que sube y baja; leer el número y comparar días |
| Naturales | `calendario_tiempo` / `calendario_tiempo_x` | semana de lunes a viernes con sol, nublado o lluvia |
| Naturales | `barras_tiempo` / `barras_tiempo_x` | contar los días de cada tiempo con cuadraditos y comparar |
| Naturales | `fuentes_luz` / `fuentes_luz_x` | Cuarto oscuro que se ilumina con cada fuente de luz (sol, lámpara, linterna, vela); espejo, luna y osito no dan luz. Práctica: clasificar da luz / no da luz. |
| Naturales | `sombra_tapa` / `sombra_tapa_x` | Linterna, objeto opaco y pared: aparece la sombra del lado contrario. Práctica: de qué lado queda la sombra y sin luz no hay sombra. |
| Naturales | `vibrar` / `vibrar_x` | Regla, elástico, tambor o garganta: quieto no suena, vibra y suena, deja de vibrar y se calla. Práctica: ¿está sonando? |
| Naturales | `viaja_sonido` / `viaja_sonido_x` | Ondas por el aire hasta la oreja; fuerte/suave según el sonido; de lejos llega más suave. Práctica: fuerte o suave, y de lejos. |
| Naturales | `instrumentos_nat` / `instrumentos_nat_x` | Instrumento elegido: cómo se toca (golpear, soplar, puntear, sacudir, frotar) y qué vibra. Práctica: cómo se toca cada uno. |
| Naturales | `patio` / `patio_x` | Patio que se va llenando (árboles, plantas, bichitos, pájaros, bancos, tachos) y registro con cuántos hay. Práctica: contar en el patio. |
| Naturales | `cuida_dana` / `cuida_dana_x` | Acción, qué le pasa al ambiente y si cuida o daña. Práctica: clasificar acciones en cuida / daña. |
| Naturales | `cartel` / `cartel_x` | Cartel que se arma: título arriba, dibujo en el medio, mensaje abajo. Práctica: tocar la parte pedida. |
| Naturales | `mensaje` / `mensaje_x` | Mensaje largo vs. corto que dice qué hacer, escritura palabra por palabra y relectura. Práctica: armar el mensaje con las palabras en orden. |
| Naturales | `repaso_anio` / `repaso_anio_x` | Los temas del año (cuerpo, animales, plantas, cielo) con ejemplos. Práctica: clasificar ejemplos por tema. |
| Naturales | `tres_r` / `tres_r_x` | Usar menos, reutilizar y separar con una botella. Práctica: qué idea se usa en cada situación. |
| Naturales | `bebe_ahora` / `bebe_ahora_x` | Tomi de bebé y ahora: crecer es cambiar. Práctica: ¿de bebé o ahora? |
| Naturales | `ritmo_crecer` | Chicos de la misma edad con alturas distintas: cada uno crece a su ritmo. Solo ejemplo. |
| Naturales | `necesita_edad` / `necesita_edad_x` | Qué necesita cada edad (bebé, niño, adolescente, adulto, mayor) y lo que necesitan todos. Práctica: quién lo necesita. |
| Naturales | `grupos_alim` / `grupos_alim_x` | Los cuatro grupos de alimentos, golosinas a veces y agua siempre. Práctica: de qué grupo es. |
| Naturales | `plato_variado` / `plato_variado_x` | Plato con alimentos de varios grupos o no. Práctica: ¿es variado? |
| Naturales | `vacunas` / `vacunas_x` | Centro de salud, vacuna que defiende al cuerpo y libreta. Práctica: preguntas sobre las vacunas. |
| Naturales | `habitos_x` | ¿Este hábito cuida la salud? Solo ejercicio. |
| Naturales | `nace_huevo` / `nace_panza` · `como_nace_x` / `cual_nace_x` | Cómo nacen: de huevo (gallina, tortuga, pato) o de la panza (perra, vaca, gata), paso a paso. Práctica: ¿de huevo o de la panza? y ¿cuál nace así? |
| Naturales | `cria_padre` / `cria_padre_x` | La cría al lado de su mamá: se parecen. Práctica: quién es la mamá. |
| Naturales | `cuidan_crias` / `cuidan_crias_x` | Cómo cuidan a sus crías la vaca, la gallina, el hornero y la perra. Práctica: preguntas sobre el cuidado. |
| Naturales | `crias_solas` / `crias_solas_x` | Crías que se arreglan solas (tortuga marina, pez, rana). Práctica: ¿lo cuidan o se arregla solo? |
| Naturales | `grupos_anim` / `grupos_anim_x` | Animales en grupo y el nombre del grupo (colmena, hormiguero, cardumen, rebaño, bandada). Práctica: cómo se llama el grupo. |
| Naturales | `para_que_grupo` / `ventaja_grupo_x` | Para qué sirve vivir en grupo: defenderse, comida, crías, abrigo. Práctica: para qué les sirve en cada caso. |
| Naturales | `flor_fruto` / `es_fruto_x` | De la flor al fruto (tomate, manzana, zapallo) paso a paso. Práctica: ¿es un fruto? |
| Naturales | `abrir_fruto` | Abrir un fruto y ver sus semillas (manzana, tomate, naranja, zapallo, durazno). Solo ejemplo. |
| Naturales | `viaje_semilla` / `viaje_semilla_x` | Cómo viajan las semillas: viento, animales, pájaros, agua. Práctica: cómo viaja cada una. |
| Naturales | `gajo` / `gajo_x` · `brote_papa` / `sin_semilla_x` | Plantas nuevas sin semillas: gajo y brotes de papa. Práctica: ordenar los pasos del gajo; ¿de semilla, gajo o brote? |
| Naturales | `semillero` / `semillero_x` · `registro_semillero` / `registro_semillero_x` | Armar un semillero y anotar en una tabla lo que pasa cada día. Práctica: cuidados del semillero; qué pasó tal día. |
| Naturales | `adaptacion` / `adaptacion_x` | Partes del cuerpo que ayudan (patas del pato, picos, garras, lana). Práctica: para qué le sirve. |
| Naturales | `planta_seca` / `agua_planta_x` · `planta_humeda` / `planta_lugar_x` | Plantas de lugares secos (cactus) y húmedos (selva, camalote, helecho). Práctica: ¿mucha o poca agua? y ¿qué planta es? |
| Naturales | `cuerpo_mueve` / `cuerpo_mueve_x` | La forma del cuerpo y cómo se mueve (salta, nada, vuela, corre, repta, trepa). Práctica: cómo se mueve según su cuerpo. |
| Naturales | `ambientes_arg` / `ambientes_arg_x` · `comparar_amb` / `comparar_amb_x` | Ambientes de la Argentina (selva, montaña, mar, llanura) y comparación en tabla. Práctica: dónde vive y en qué ambiente pasa algo. |
| Naturales | `calentar` / `calentar_x` | El calor cambia las cosas: chocolate, manteca, vela, helado. Práctica: qué le pasa con calor. |
| Naturales | `derretir_congelar` / `derretir_x` | Derretir (hielo al sol) y solidificar (agua en el freezer) paso a paso. Práctica: ¿hubo calor o frío? |
| Naturales | `evaporar` / `evap_cond_x` · `condensar` / `gotitas_x` | Evaporar (charco, olla) y condensar (tapa, espejo, vaso con hielo). Práctica: ¿evaporar o condensar? y ordenar cómo se forman las gotitas. |
| Naturales | `cocinar` / `cocinar_x` · `vuelve_atras` / `vuelve_x` | Cocinar cambia la comida (huevo, pan, papa, fideos) y cambios que vuelven o no vuelven. Práctica: cómo queda y ¿vuelve atrás? |
| Naturales | `empujar_tirar` / `empujar_tirar_x` · `fuerza_mueve` | Empujar (alejar) y tirar (acercar) en una pista; sin fuerza no se mueve. Práctica: ¿empujás o tirás? |
| Naturales | `patada` / `patada_x` · `frenar` / `frenar_x` | Fuerza fuerte o suave (llega lejos o cerca) y frenar también es fuerza. Práctica: con qué fuerza; ¿la mueve o la frena? |
| Naturales | `rozamiento` / `rozamiento_x` · `no_resbalar` / `resbala_x` | El autito en hielo, cerámica y alfombra; suelas con dibujo para no resbalar. Práctica: dónde frena más; ¿resbala mucho o poco? |
| Naturales | `iman_atrae` / `iman_atrae_x` · `iman_distancia` / `iman_usos_x` | Qué atrae el imán (metales sí; papel, madera, vidrio no) y que atrae sin tocar. Práctica: ¿lo atrae?; preguntas sobre imanes. |
| Naturales | `precip_x` | ¿Lluvia, granizo o nieve? Solo ejercicio. |
| Naturales | `aguas` / `aguas_x` · `dulce_salada` / `dulce_salada_x` | Río, lago, laguna y mar (corre, quieta, olas) y agua dulce o salada. Práctica: por la pista, qué es; ¿dulce o salada? |
| Naturales | `ciclo_agua` / `ciclo_agua_x` | El ciclo del agua en un círculo con flechas: sol, vapor, nubes, lluvia, río y mar. Práctica: ordenar el viaje del agua. |
| Naturales | `pluviometro` / `pluviometro_x` · `tabla_lluvia` / `tabla_lluvia_x` | Pluviómetro con regla (leer los cm) y tabla de lluvia de la semana con barras. Práctica: cuántos cm; qué día llovió más o no llovió. |
| Naturales | `luna_propia_x` · `estaciones_4` / `estaciones_4_x` · `ciclo_estaciones` / `ciclo_estaciones_x` | Práctica de luna_luz (¿tiene razón Tomi?); las cuatro estaciones (tiempo, plantas, ropa); la rueda de las estaciones. Práctica: qué estación es; cuál viene después. |
| Naturales | `suelo_lupa` / `suelo_lupa_x` | 2.º m9: suelo y rocas | sí |
| Naturales | `frasco_capas` / `frasco_capas_x` | 2.º m9: suelo y rocas | sí |
| Naturales | `rocas_dureza` / `rocas_dureza_x` | 2.º m9: suelo y rocas | sí |
| Naturales | `canto_rodado` / `canto_rodado_x` | 2.º m9: suelo y rocas | sí |
| Naturales | `bichos_suelo` / `bichos_suelo_x` | 2.º m9: suelo y rocas | sí |
| Naturales | `lombriz_ayuda` / `lombriz_ayuda_x` | 2.º m9: suelo y rocas | sí |
| Naturales | `tres_suelos` / `tres_suelos_x` | 2.º m9: suelo y rocas | sí |
| Naturales | `sembrar_porotos` / `sembrar_porotos_x` | 2.º m9: suelo y rocas | sí |
| Naturales | `museo_aula` / `museo_aula_x` | 2.º m10: museo de ciencias | sí |
| Naturales | `temas_pista` / `temas_pista_x` | 2.º m10: museo de ciencias | sí |
| Naturales | `puesto_partes` / `puesto_partes_x` | 2.º m10: museo de ciencias | sí |
| Naturales | `cartel_bueno` / `cartel_bueno_x` | 2.º m10: museo de ciencias | sí |
| Naturales | `explicar_pasos` / `explicar_pasos_x` | 2.º m10: museo de ciencias | sí |
| Naturales | `hablar_claro` / `hablar_claro_x` | 2.º m10: museo de ciencias | sí |
| Naturales | `buen_visitante` / `buen_visitante_x` | 2.º m10: museo de ciencias | sí |
| Naturales | `palabras_amables` / `palabras_amables_x` | 2.º m10: museo de ciencias | sí |
| Naturales | `pregunta_inv` / `pregunta_inv_x` | 3.º m1: volver a investigar | sí |
| Naturales | `anticipa_maceta` / `anticipa_maceta_x` | 3.º m1: volver a investigar | sí |
| Naturales | `lupa_agranda` / `lupa_agranda_x` | 3.º m1: volver a investigar | sí |
| Naturales | `dibujo_cient` / `dibujo_cient_x` | 3.º m1: volver a investigar | sí |
| Naturales | `medir_regla` / `medir_regla_x` | 3.º m1: volver a investigar | sí |
| Naturales | `tabla_datos` / `tabla_datos_x` | 3.º m1: volver a investigar | sí |
| Naturales | `barras_planta` / `barras_planta_x` | 3.º m1: volver a investigar | sí |
| Naturales | `afiche_partes` / `afiche_partes_x` | 3.º m1: volver a investigar | sí |
| Naturales | `criterio_cambia` / `criterio_cambia_x` | 3.º m2: clasificar seres vivos | sí |
| Naturales | `agrupar_comun` / `agrupar_comun_x` | 3.º m2: clasificar seres vivos | sí |
| Naturales | `clave_dico` / `clave_dico_x` | 3.º m2: clasificar seres vivos | sí |
| Naturales | `clave_pregunta` / `clave_pregunta_x` | 3.º m2: clasificar seres vivos | sí |
| Naturales | `esqueleto_vert` / `esqueleto_vert_x` | 3.º m2: clasificar seres vivos | sí |
| Naturales | `invert_sosten` / `invert_sosten_x` | 3.º m2: clasificar seres vivos | sí |
| Naturales | `mi_cuadro` / `mi_cuadro_x` | 3.º m2: clasificar seres vivos | sí |
| Naturales | `revisar_cuadro` / `revisar_cuadro_x` | 3.º m2: clasificar seres vivos | sí |
| Naturales | `pez_partes` / `pez_partes_x` | 3.º m3: peces, anfibios y reptiles | sí |
| Naturales | `branquias_agua` / `branquias_agua_x` | 3.º m3: peces, anfibios y reptiles | sí |
| Naturales | `metamorfosis_rana` / `metamorfosis_rana_x` | 3.º m3: peces, anfibios y reptiles | sí |
| Naturales | `doble_vida` / `doble_vida_x` | 3.º m3: peces, anfibios y reptiles | sí |
| Naturales | `reptil_piel` / `reptil_piel_x` | 3.º m3: peces, anfibios y reptiles | sí |
| Naturales | `reptil_sol` / `reptil_sol_x` | 3.º m3: peces, anfibios y reptiles | sí |
| Naturales | `cuadro_tres` / `cuadro_tres_x` | 3.º m3: peces, anfibios y reptiles | sí |
| Naturales | `que_grupo3` / `que_grupo3_x` | 3.º m3: peces, anfibios y reptiles | sí |
| Naturales | `ave_partes` / `ave_partes_x` | 3.º m4: aves y mamíferos | sí |
| Naturales | `pico_comida` / `pico_comida_x` | 3.º m4: aves y mamíferos | sí |
| Naturales | `mamifero_rasgos` / `mamifero_rasgos_x` | 3.º m4: aves y mamíferos | sí |
| Naturales | `cria_leche` / `cria_leche_x` | 3.º m4: aves y mamíferos | sí |
| Naturales | `peligro_causas` / `peligro_causas_x` | 3.º m4: aves y mamíferos | sí |
| Naturales | `cuidar_fauna` / `cuidar_fauna_x` | 3.º m4: aves y mamíferos | sí |
| Naturales | `comparo_am` / `comparo_am_x` | 3.º m4: aves y mamíferos | sí |
| Naturales | `casos_raros` / `casos_raros_x` | 3.º m4: aves y mamíferos | sí |
| Naturales | `insecto_partes` / `insecto_partes_x` | 3.º m5: invertebrados | sí |
| Naturales | `insecto_cuenta` / `insecto_cuenta_x` | 3.º m5: invertebrados | sí |
| Naturales | `aracnido_partes` / `aracnido_partes_x` | 3.º m5: invertebrados | sí |
| Naturales | `insecto_vs_aracnido` / `insecto_vs_aracnido_x` | 3.º m5: invertebrados | sí |
| Naturales | `blandos_tres` / `blandos_tres_x` | 3.º m5: invertebrados | sí |
| Naturales | `donde_viven5` / `donde_viven5_x` | 3.º m5: invertebrados | sí |
| Naturales | `papel_ambiente` / `papel_ambiente_x` | 3.º m5: invertebrados | sí |
| Naturales | `sin_abejas` / `sin_abejas_x` | 3.º m5: invertebrados | sí |
| Naturales | `monte_seco` / `monte_seco_x` | 3.º m6: plantas de mi región | sí |
| Naturales | `pastizal` / `pastizal_x` | 3.º m6: plantas de mi región | sí |
| Naturales | `selva_pisos` / `selva_pisos_x` | 3.º m6: plantas de mi región | sí |
| Naturales | `puna_frio` / `puna_frio_x` | 3.º m6: plantas de mi región | sí |
| Naturales | `planta_uso` / `planta_uso_x` | 3.º m6: plantas de mi región | sí |
| Naturales | `usos_cajas` / `usos_cajas_x` | 3.º m6: plantas de mi región | sí |
| Naturales | `arbol_partes` / `arbol_partes_x` | 3.º m6: plantas de mi región | sí |
| Naturales | `arbol_regala` / `arbol_regala_x` | 3.º m6: plantas de mi región | sí |
| Naturales | `productor_consumidor` / `productor_consumidor_x` | 3.º m7: cadenas alimentarias | sí |
| Naturales | `luz_alimento` / `luz_alimento_x` | 3.º m7: cadenas alimentarias | sí |
| Naturales | `dieta_tipo` / `dieta_tipo_x` | 3.º m7: cadenas alimentarias | sí |
| Naturales | `dientes_dieta` / `dientes_dieta_x` | 3.º m7: cadenas alimentarias | sí |
| Naturales | `cadena_armar` / `cadena_armar_x` | 3.º m7: cadenas alimentarias | sí |
| Naturales | `flecha_sentido` / `flecha_sentido_x` | 3.º m7: cadenas alimentarias | sí |
| Naturales | `falta_eslabon` / `falta_eslabon_x` | 3.º m7: cadenas alimentarias | sí |
| Naturales | `eslabon_cuidar` / `eslabon_cuidar_x` | 3.º m7: cadenas alimentarias | sí |
| Naturales | `origen_alimento` / `origen_alimento_x` | 3.º m8: alimentos y salud | sí |
| Naturales | `del_campo_mesa` / `del_campo_mesa_x` | 3.º m8: alimentos y salud | sí |
| Naturales | `grupo_alimento` / `grupo_alimento_x` | 3.º m8: alimentos y salud | sí |
| Naturales | `para_que_sirve` / `para_que_sirve_x` | 3.º m8: alimentos y salud | sí |
| Naturales | `plato_armar` / `plato_armar_x` | 3.º m8: alimentos y salud | sí |
| Naturales | `cada_dia` / `cada_dia_x` | 3.º m8: alimentos y salud | sí |
| Naturales | `etiqueta_sellos` / `etiqueta_sellos_x` | 3.º m8: alimentos y salud | sí |
| Naturales | `ingredientes_orden` / `ingredientes_orden_x` | 3.º m8: alimentos y salud | sí |
| Naturales | `esqueleto_partes` / `esqueleto_partes_x` | 3.º m9: huesos y músculos | sí |
| Naturales | `esqueleto_funcion` / `esqueleto_funcion_x` | 3.º m9: huesos y músculos | sí |
| Naturales | `articulacion_donde` / `articulacion_donde_x` | 3.º m9: huesos y músculos | sí |
| Naturales | `articulacion_tipo` / `articulacion_tipo_x` | 3.º m9: huesos y músculos | sí |
| Naturales | `musculo_mover` / `musculo_mover_x` | 3.º m9: huesos y músculos | sí |
| Naturales | `musculo_solo` / `musculo_solo_x` | 3.º m9: huesos y músculos | sí |
| Naturales | `postura_buena` / `postura_buena_x` | 3.º m9: huesos y músculos | sí |
| Naturales | `cuidar_huesos` / `cuidar_huesos_x` | 3.º m9: huesos y músculos | sí |
| Naturales | `conduce_cuchara` / `conduce_cuchara_x` | 3.º m10: calor y materiales | sí |
| Naturales | `conductor_lista` / `conductor_lista_x` | 3.º m10: calor y materiales | sí |
| Naturales | `aislante_mango` / `aislante_mango_x` | 3.º m10: calor y materiales | sí |
| Naturales | `hielo_envuelto` / `hielo_envuelto_x` | 3.º m10: calor y materiales | sí |
| Naturales | `abrigo_guarda` / `abrigo_guarda_x` | 3.º m10: calor y materiales | sí |
| Naturales | `enfriar_formas` / `enfriar_formas_x` | 3.º m10: calor y materiales | sí |
| Naturales | `taza_material` / `taza_material_x` | 3.º m10: calor y materiales | sí |
| Naturales | `taza_diseno` / `taza_diseno_x` | 3.º m10: calor y materiales | sí |
| Naturales | `puntos_card` / `puntos_card_x` · `brujula_n` / `brujula_n_x` | Rosa de los vientos que se arma (sol que sale por el este y se esconde por el oeste); la brújula y su aguja al norte. Práctica: qué punto marca la flecha; preguntas de la brújula. |
| Naturales | `sol_camino` / `sol_camino_x` · `truco_brazo` / `truco_brazo_x` | El camino del sol en el cielo (mañana, mediodía, tarde) y el truco del brazo (derecha al este). Práctica: dónde está el sol según la hora; qué punto queda adelante, atrás o a la izquierda. |
| Sociales | `mp_producto` / `mp_producto_x` | Materia prima de la naturaleza que se transforma en producto (tomate, leche, trigo, madera, lana, naranja). Práctica: ¿materia prima o producto? |
| Sociales | `salsa_fabrica` / `salsa_fabrica_x` | Los pasos de la fábrica de salsa. Práctica: ordenar los pasos. |
| Sociales | `tambo_leche` / `tambo_leche_x` · `prod_leche` / `prod_leche_x` | El viaje de la leche (tambo, tanque frío, camión, fábrica) y los productos de la leche. Práctica: preguntas del tambo; ¿viene de la leche? |
| Sociales | `etapas_prod` / `etapas_prod_x` · `trigo_pan` / `trigo_pan_x` | Etapas campo, fábrica y negocio; del trigo al pan. Práctica: ordenar las etapas; dónde pasa cada cosa. |
| Sociales | `trabajos_prod` / `trabajos_prod_x` · `cuidarse_trab` / `cuidarse_trab_x` | Quiénes trabajan para hacer un producto y la ropa de trabajo. Práctica: ¿quién es?; ¿se cuida? |
| Sociales | `alfajor_mano` / `alfajor_mano_x` · `artesanal_pocos` / `artesanal_pocos_x` | Los pasos de Doña Elsa haciendo alfajores a mano; pocos, distintos y vendidos en el barrio. Práctica: ordenar pasos; preguntas de lo artesanal. |
| Sociales | `fabrica_alf` / `fabrica_alf_x` · `art_ind` / `art_ind_x` | La fábrica de alfajores con máquinas y personas; cuadro artesanal / industrial. Práctica: ¿persona o máquina?; ¿artesanal o industrial? |
| Sociales | `herramienta_mano` / `herramienta_mano_x` · `maquina_motor` / `maquina_motor_x` | Herramientas que se usan con la mano (palote, martillo, aguja, tijera, cuchara) y máquinas con motor. Práctica: qué herramienta usa; ¿herramienta o máquina? |
| Sociales | `alfajores_pais` / `alfajores_pais_x` · `pueblo_fabrica` / `pueblo_fabrica_x` | Alfajores de maicena, chocolate, merengue y fruta dibujados; pueblo y ciudad. Práctica: qué alfajor es; ¿pueblo o fábrica? |
| Sociales | `proteger_trab` / `proteger_trab_x` · `carteles_trab` / `carteles_trab_x` | Normas de seguridad: qué se pone cada trabajador y qué cuida; carteles de peligro, salida, matafuego, uso de casco y prohibido. Práctica: qué se pone; qué avisa el cartel. |
| Sociales | `etiqueta_prod` / `etiqueta_prod_x` · `vencimiento_prod` / `vencimiento_prod_x` | Etiqueta con nombre, ingredientes, peso, vencimiento (día) y fabricante; comparar hoy con el día de vencimiento. Práctica: leer la etiqueta; ¿se puede comer? |
| Sociales | `consumidor_der` / `consumidor_der_x` · `reclamar` / `reclamar_x` | Derechos del consumidor y cómo reclamar con respeto (también un sueldo sin pagar). Práctica: ¿se respetan?; ¿se puede reclamar? |
| Sociales | `trabajo_antes` / `trabajo_antes_x` · `chicos_estudian` / `chicos_estudian_x` | El trabajo antes y ahora (horario, descanso, vacaciones, leyes) y los chicos no trabajan. Práctica: antes / ahora; ¿se respetan sus derechos? |
| Sociales | `serv_todos` / `serv_todos_x` · `trab_herram` / `trab_herram_x` | Servicios para todos (colectivo, hospital, escuela, luces, recolección) y trabajadores de los servicios con su herramienta. Práctica: qué servicio es; quién es. |
| Sociales | `normas_serv` / `normas_serv_x` · `semaforo_cruce` / `semaforo_cruce_x` | Qué pasa si no se cumple la norma de cada servicio y la norma correcta; semáforo dibujado con sus colores. Práctica: bien / mal; qué hacemos con cada color. |
| Sociales | `ciudad_campo_serv` / `ciudad_campo_serv_x` · `campo_soluciones` / `campo_soluciones_x` | Servicios en la ciudad y en el campo; soluciones del campo (pozo, panel solar, viajar a la escuela). Práctica: ciudad / campo; cómo lo resuelven. |
| Sociales | `caminos_tipo` / `caminos_tipo_x` · `lluvia_camino` / `lluvia_camino_x` | Ruta, camino de tierra y vías dibujados; qué pasa con la lluvia. Práctica: qué camino es; qué pasa cuando llueve. |
| Sociales | `carga_transp` / `carga_transp_x` · `cuanta_carga` / `cuanta_carga_x` | Camión, tren y barco de carga: por dónde van y qué llevan; cuánta carga y el viaje combinado. Práctica: qué transporte es; ordenar por carga o el viaje. |
| Sociales | `viaje_lechuga` / `viaje_lechuga_x` · `mercado_central` / `mercado_central_x` | De la quinta a la mesa y el mercado central con sus trabajadores. Práctica: ordenar el viaje; quién es. |
| Sociales | `mapa_recorrido` / `mapa_recorrido_x` · `referencias_mapa` / `referencias_mapa_x` | Mapa visto desde arriba con recorridos (Lola, camión, Tomi) y cuadro de referencias. Práctica: por dónde pasa y dónde termina; qué lugar es cada dibujito. |
| Sociales | `casa_colonial` / `casa_colonial_x` · `aljibe_patio` / `aljibe_patio_x` | Plano de la casa colonial que se arma (zaguán, patio, habitaciones, aljibe, tejas); el agua del aljibe y casas ricas / ranchos. Práctica: qué parte es; preguntas del aljibe. |
| Sociales | `velas_sebo` / `velas_sebo_x` · `farolero` / `farolero_x` | Sin luz eléctrica: velas de sebo; el trabajo del farolero paso a paso. Práctica: antes / hoy; ordenar el trabajo. |
| Sociales | `vendedores_col` / `vendedores_col_x` · `desiguales_col` / `desiguales_col_x` | Vendedores de la colonia (aguatero, lechero, mazamorrera, velero); no todos tenían los mismos derechos y hoy la ley dice que somos libres e iguales. Práctica: qué trabajo es; colonia u hoy. |
| Sociales | `cambio_col` / `cambio_col_x` · `sigue_igual` / `sigue_igual_x` | Qué cambió (agua, luz, transporte) y qué sigue igual (comer en familia, rayuela, mancha, empanadas, mazamorra). Práctica: qué usamos hoy; cambió / sigue igual. |
| Sociales | `conflicto_que` / `conflicto_que_x` · `territorio_orig` / `territorio_orig_x` | Qué es un conflicto (escuela, familia, barrio) y el conflicto por la tierra entre pueblos originarios y españoles. Práctica: ¿hay conflicto?; ordenar lo que pasó. |
| Sociales | `reclamo_trab` / `reclamo_trab_x` · `huelga_sind` / `huelga_sind_x` | Por qué reclamaban los trabajadores; sindicato, carteles, marcha, huelga y leyes. Práctica: preguntas del reclamo; qué es cada cosa. |
| Sociales | `resolver_antes` / `resolver_antes_x` · `no_opinaban` / `no_opinaban_x` | Cómo se resolvían antes los conflictos (guerra, el más fuerte, el rey) y quiénes no podían opinar. Práctica: preguntas de antes; justo / injusto. |
| Sociales | `resolver_hoy` / `resolver_hoy_x` · `votar_idea` / `votar_idea_x` | Pasos para resolver un conflicto hablando, con un acuerdo de ejemplo; votar y contar votos, leyes y jueces. Práctica: ordenar los pasos; qué idea gana. |
| Sociales | `cultura_que` / `cultura_que_x` · `comidas_respeto` / `comidas_respeto_x` | Familias del barrio con su comida, ropa, cómo llevan al bebé e idioma; comidas de muchos lugares, ninguna es mejor. Práctica: qué es (aguayo, poncho, arepa…); respeta / no respeta. |
| Sociales | `historia_vida` / `historia_vida_x` · `cuento_heredado` / `cuento_heredado_x` | La historia de vida de Doña Rosa y el cuento que pasa de abuela a nieta. Práctica: ordenar su vida; preguntas de heredar y entrevistar. |
| Sociales | `prejuicio_conocer` / `prejuicio_conocer_x` · `discriminar_no` / `discriminar_no_x` | Casos de prejuicio que se desarman al conocer a la persona; qué es discriminar y qué hacemos. Práctica: ¿es prejuicio?; bien / mal. |
| Sociales | `carnaval_fiesta` / `carnaval_fiesta_x` · `fiestas_culturas` / `fiestas_culturas_x` | El carnaval (música, disfraces, murga, comparsa, espuma) y fiestas de otras culturas (año nuevo chino, Pachamama). Práctica: qué es; qué fiesta es. |
| Sociales | `bien_servicio` / `bien_servicio_x` · `dos_barrios` / `dos_barrios_x` | Bienes (se compran) y servicios (nos los dan); dos barrios con servicios distintos: desigual. Práctica: ¿bien o servicio?; ¿lo tienen o no? |
| Sociales | `vivienda_digna` / `vivienda_digna_x` · `salud_derecho` / `salud_derecho_x` | Qué tiene una vivienda digna; el derecho a la salud (salita, vacunas, controles, sin pagar). Práctica: ¿es digna?; preguntas de salud. |
| Sociales | `solidaridad_que` / `solidaridad_que_x` · `juntos_ayudar` / `juntos_ayudar_x` | Problema del barrio y la ayuda solidaria (comedor, ropero, útiles, arreglar una casa); juntos se puede más (bolsas que se suman). Práctica: qué es; solidario / no. |
| Sociales | `propuesta_pasos` / `propuesta_pasos_x` · `problema_propuesta` / `problema_propuesta_x` | Pasos para mejorar el barrio con un problema elegido; cada problema con su propuesta. Práctica: ordenar los pasos; qué propuesta sirve. |
| Sociales | `preguntas_test` / `preguntas_test_x` · `entrevista_abuelo` / `entrevista_abuelo_x` | Palabras para preguntar (dónde, cuándo, quién, cómo, qué) con pregunta y respuesta del abuelo; pasos de la entrevista. Práctica: con qué palabra empieza; ordenar la entrevista. |
| Sociales | `fuente_foto` / `fuente_foto_x` · `foto_pistas` / `foto_pistas_x` | Foto antigua dibujada que va mostrando sus pistas (fuente); qué nos dice cada pista. Práctica: ¿foto vieja o nueva?; qué nos dice. |
| Sociales | `objeto_antiguo` / `objeto_antiguo_x` · `museo_cuidar` / `museo_cuidar_x` | Objetos del baúl (plancha de hierro, teléfono de disco, máquina de escribir, radio): cómo se usaban y qué usamos hoy; la visita al museo. Práctica: qué objeto es; se hace / no se hace. |
| Sociales | `linea_epocas` / `linea_epocas_x` · `antes_hoy_esc` / `antes_hoy_esc_x` | Línea de tiempo abuelos, papás, hoy (escribir, comunicarse, música); la escuela antes y hoy y lo que sigue igual. Práctica: ordenar del más viejo al más nuevo; antes, hoy o en las dos. |
| Sociales | `tiempo` (agregado) | con `modo: dia` y `may: true`, todo en mayúscula |
| Sociales | `plano` / `plano_x` | plano del barrio, puntos cardinales y recorridos |
| Sociales | `campo_ciudad` / `campo_ciudad_x` | — |
| Sociales | `campo_mesa` / `campo_mesa_x` | `producto`: leche, pan, dulce |
| Sociales | `servicios` / `servicios_x` | servicios que llegan a casa |
| Sociales | `antes_ahora` / `antes_ahora_x` | objetos de antes y de ahora |
| Sociales | `tiempo` / `tiempo_x` | `modo`: (semana: ayer, hoy, mañana) o dia |
| Sociales | `instituciones` / `instituciones_x` | — |
| Sociales | `familias` / `familias_x` | Casa con los integrantes de distintas familias (Sofi, Lucas, Tomi, Ana, Ema, Juan) y qué hacen para cuidarse. Práctica: elegir la familia que cuenta un chico. |
| Sociales | `familia_tam` / `familia_tam_x` | Contar los integrantes uno por uno: familia grande o chica. Práctica: cuántos son. |
| Sociales | `tareas_casa` / `tareas_casa_x` | Tarea de la casa, para qué sirve y cómo ayuda un chico. Práctica: cómo puede ayudar un chico. |
| Sociales | `reparto` / `reparto_x` | Tabla de tareas y quién las hace. Práctica: leer la tabla. |
| Sociales | `viviendas` / `viviendas_x` | Casa, departamento, casa de campo y cabaña dibujadas, dónde están y para qué sirven. Práctica: qué vivienda es. |
| Sociales | `casa_materiales` / `casa_materiales_x` | Casa que se arma por partes (paredes, techo, puerta, ventanas) con su material y textura. Práctica: de qué es cada parte. |
| Sociales | `mi_historia` / `mi_historia_x` | Línea de vida: nací, caminar, jardín, primer grado. Práctica: ordenar la historia. |
| Sociales | `album` / `album_x` | Pasos para armar el álbum y álbum terminado. Práctica: qué foto está mal ubicada. |
| Sociales | `escuela_para` / `escuela_para_x` | Para qué vamos a la escuela: aprender, jugar, hacer amigos y que nos cuiden. Práctica: para qué fue cada chico. |
| Sociales | `trabajos_escuela` / `trabajos_escuela_x` | Quién trabaja en la escuela, qué hace y que cobra un sueldo. Práctica: quién hace cada tarea. |
| Sociales | `sin_trabajo` / `sin_trabajo_x` | Qué pasaría si nadie hiciera ese trabajo: todos son importantes. Práctica: elegir la consecuencia. |
| Sociales | `normas_aula` / `normas_aula_x` | Problema del aula, la norma que lo resuelve y para qué sirve; cartel de normas. Práctica: qué norma ayuda. Todo en mayúscula (1.º). |
| Sociales | `sin_normas` / `sin_normas_x` | Aula sin normas y con normas. Práctica: clasificar cumple / no cumple. |
| Sociales | `plano_escuela` / `plano_escuela_x` | Plano de la escuela visto desde arriba que se arma espacio por espacio. Práctica: tocar el espacio en el plano. |
| Sociales | `espacio_uso` / `espacio_uso_x` | Lo que quiero hacer, lo busco en el plano y el uso del espacio. Práctica: a dónde voy. |
| Sociales | `instituciones` (agregado) | con `may: true`, la práctica no pasa a minúscula |
| Sociales | `barrio` / `barrio_x` | Calle de un barrio que se llena de lugares (casas, negocios, plaza, escuela, árboles). Práctica: qué lugar sirve para algo. |
| Sociales | `recorrido_barrio` / `recorrido_barrio_x` | Recorrer la cuadra con un adulto: miramos, escuchamos, anotamos; registro. Práctica: qué había más en el registro. |
| Sociales | `manzana` / `manzana_x` | Manzana vista desde arriba con sus 4 calles y 4 esquinas. Práctica: tocar esquina, calle o manzana. |
| Sociales | `croquis` / `croquis_x` | Croquis de la cuadra de la escuela con lo que hay a cada lado. Práctica: qué hay a la derecha o a la izquierda. |
| Sociales | `plaza_publica` / `plaza_publica_x` | Plaza como espacio público con hamacas, tobogán, canchita, bancos, arenero y bebedero. Práctica: tocar dónde se hace algo. |
| Sociales | `lugares_encuentro` / `lugares_encuentro_x` | Plaza, club, biblioteca y centro cultural. Práctica: a qué lugar voy. |
| Sociales | `monumento` / `monumento_x` | Monumento que se arma: pedestal, estatua y placa; lo cuidamos. Práctica: tocar la parte. |
| Sociales | `placa` / `placa_x` | Placa que dice quién, qué hizo, en qué año y quién la puso. Práctica: leer la placa. |
| Sociales | `centro_salud` / `centro_salud_x` | Centro de salud: vamos a vacunarnos, a hacernos controles o a curarnos. Práctica: para qué vamos en cada caso. |
| Sociales | `salud_trab` / `salud_trab_x` | Médica, enfermero y dentista: qué hacen y cuándo vamos. Práctica: quién ayuda a Sofi. |
| Sociales | `biblioteca_presta` / `biblioteca_presta_x` | Los pasos del préstamo de un libro. Práctica: ordenar los pasos. |
| Sociales | `club_barrio` / `club_barrio_x` | El club: deportes y encuentro. Práctica: clasificar biblioteca o club. |
| Sociales | `inst_trabajo` / `inst_trabajo_x` | Trabajo de cada institución y los objetos que usa. Práctica: clasificar objetos por institución. |
| Sociales | `respeto` / `respeto_x` | Situación, lo que no respeta y lo que sí. Práctica: clasificar respeta / no respeta. |
| Sociales | `cooperar` / `cooperar_x` | Una tarea hecha por una persona o entre tres: cooperar es más rápido. Práctica: ¿coopera? |
| Sociales | `paisaje_campo` / `paisaje_campo_x` | Paisaje del campo que se arma: sembrados, vacas, tractor, casa y molino. Práctica: tocar en el paisaje. |
| Sociales | `vivir_campo` / `vivir_campo_x` | Un día de Juan en el campo: casas lejos, escuela rural, silencio. Práctica: cómo es vivir en el campo. |
| Sociales | `paisaje_ciudad` / `paisaje_ciudad_x` | Paisaje de la ciudad: edificios, calle, semáforo, negocios y colectivos. Práctica: tocar en el paisaje. |
| Sociales | `contar_autos` / `contar_autos_x` | Contar autos en la ciudad y en el campo y comparar. Práctica: cuántos autos pasaron. |
| Sociales | `comparar_dos` / `comparar_dos_x` | Cuadro campo / los dos / ciudad. Práctica: clasificar en tres cajas. |
| Sociales | `pueblo` / `pueblo_x` | Pueblo frente a ciudad. Práctica: clasificar pueblo o ciudad. |
| Sociales | `pueblo_crece` / `pueblo_crece_x` | Un pueblo que crece hasta hacerse ciudad. Práctica: ordenar las etapas. |
| Sociales | `de_donde` / `de_donde_x` | De dónde viene un alimento: árbol, planta baja o bajo la tierra, y qué parte comemos. Práctica: dónde crece. |
| Sociales | `yerba` / `yerba_x` | De la hoja al mate: cosechar, secar, moler y envasar. Práctica: qué pasa después y qué parte se usa. |
| Sociales | `etapas_cultivo` / `etapas_cultivo_x` | Siembro, riego y cuido, crece, cosecho, con dibujo. Práctica: qué etapa es. |
| Sociales | `herramientas_campo` / `herramientas_campo_x` | Pala, azada, regadera, tractor y carretilla. Práctica: qué uso para cada tarea. |
| Sociales | `antes_ahora_campo` / `antes_ahora_campo_x` | Cómo se hacía antes y cómo ahora cada tarea del campo. Práctica: clasificar antes / ahora. |
| Sociales | `trabajan_mesa` / `trabajan_mesa_x` | Las personas que trabajan para que la manzana llegue a la mesa. Práctica: quién hace cada etapa. |
| Sociales | `igualdad_trabajo` / `igualdad_trabajo_x` | Mujeres y varones pueden hacer cualquier trabajo. Práctica: está bien / está mal. |
| Sociales | `luz_gas` / `luz_gas_x` | Aparatos que funcionan con luz o con gas, y qué hacer si hay olor a gas. Práctica: clasificar luz / gas. |
| Sociales | `recorrido_basura` / `recorrido_basura_x` | Tacho, bolsa, vereda, camión y lugar de tratamiento. Práctica: ordenar el recorrido. |
| Sociales | `reciclar` / `reciclar_x` | Separar papel, plástico y vidrio y qué se hace con cada uno. Práctica: clasificar en tres grupos. |
| Sociales | `servicios_publicos` / `servicios_publicos_x` | Cartero, bomberos y policía: cómo ayudan. Práctica: quién ayuda en cada situación. |
| Sociales | `emergencia` / `emergencia_x` | Qué hacer si hay humo y números de emergencia (100, 107, 911). Práctica: ordenar los pasos. |
| Sociales | `trab_servicios` / `trab_servicios_x` | Problema en casa y quién lo arregla (electricista, gasista, plomero, recolectora, cartero). Práctica: a quién llamamos. |
| Sociales | `turnos` / `turnos_x` | Turno de día o de noche de cada trabajo. Práctica: en qué turno trabaja. |
| Sociales | `entrevista` / `entrevista_x` | Pasos de la entrevista a la abuela: preparar, preguntar, escuchar, anotar y agradecer. Práctica: ordenar los pasos. |
| Sociales | `abuela_cuenta` / `abuela_cuenta_x` | Preguntas y respuestas de la abuela sobre cómo vivía. Práctica: comprensión de lo que contó. |
| Sociales | `telefono` / `telefono_x` | Del teléfono de disco al celular. Práctica: ordenar del más antiguo al actual. |
| Sociales | `egipto` / `egipto_x` | El antiguo Egipto junto al Nilo: adobe, pan y pescado, juegos y papiro. Práctica: preguntas sobre su vida. |
| Sociales | `egipto_hoy` / `egipto_hoy_x` | Tabla Egipto / hoy. Práctica: clasificar Egipto, en los dos u hoy. |
| Sociales | `cambio_perm` / `cambio_perm_x` | Cambio y permanencia: lo que cambió y lo que sigue igual. Práctica: clasificar. |
| Sociales | `viajar_tiempo` / `viajar_tiempo_x` | Caballo, tren, auto y avión a lo largo del tiempo. Práctica: ordenar. |
| Sociales | `ayer_hoy_man` / `ayer_hoy_man_x` | Ayer, hoy y mañana con lo que cuenta Sofi y las pistas «fui / estoy / voy a». Práctica: clasificar en tres cajas. |
| Sociales | `mi_dia` / `mi_dia_x` | Mañana, tarde y noche con sus actividades. Práctica: en qué momento lo hacés. |
| Sociales | `calendario_escolar` / `calendario_escolar_x` | Hoja de un mes (sin nombre de mes): días de escuela, fin de semana, feriado, cumpleaños y vacaciones. Práctica: ¿hay escuela ese día? |
| Sociales | `momentos_imp` / `momentos_imp_x` | Elegir los momentos importantes para la línea de tiempo. Práctica: importante / pasa todos los días. |
| Sociales | `huellas` / `huellas_x` | Huellas del pasado (foto, carta, juguete, radio, edificio) y qué nos cuentan. Práctica: ¿es una huella? |
| Sociales | `foto_vieja` / `foto_vieja_x` | Leer una foto vieja en blanco y negro: quién, dónde y cómo sabemos que es vieja. Práctica: preguntas sobre la foto. |
| Sociales | `fechas_patrias` / `fechas_patrias_x` | Día de la Patria, de la Bandera y de la Independencia (sin fechas del calendario): qué recordamos. Práctica: qué recordamos en cada una.  Con `neutro: true` (dentro del bloque `neutro` de la pantalla) usa una versión sin datos argentinos para alumnos de otros países. |
| Sociales | `acto_escolar` / `acto_escolar_x` | Los momentos del acto y el respeto a los símbolos patrios. Práctica: preguntas sobre el acto. |
| Sociales | `costumbres` / `costumbres_x` | La costumbre de cada familia: fiesta, comida y canción. Práctica: comprensión de lo que cuenta cada chico. |
| Sociales | `cada_familia` / `cada_familia_x` | Cada familia festeja distinto y respetamos sus costumbres. Práctica: respeta / no respeta. |
| Sociales | `derechos_chicos` / `derechos_chicos_x` | Derechos de niñas y niños en mayúscula y diferencia con un deseo. Práctica: derecho o deseo. |
| Sociales | `ser_escuchados` / `ser_escuchados_x` | La ronda del aula: opinar, escuchar y decidir juntos. Práctica: ¿se respeta el derecho a opinar? |
| Sociales | `repaso_soc` / `repaso_soc_x` | Repaso del año de Sociales por temas. Práctica: clasificar por tema. |
| Sociales | `album_final` / `album_final_x` | Pasos para armar el álbum del año. Práctica: ordenar los pasos. |
| Matemática (Medio) | `escalera` / `escalera_x` | Escalera de números (Matemática 2, misión 1): la serie sube o baja de 1 o de 10 escalón por escalón (`de`, `dir`: baja, `desde`: lista de inicios). Práctica: el número del escalón que falta (`min`, `max`, `dir`: baja o mezcla). |
| Matemática (Medio) | `comparar_cifras` / `comparar_cifras_x` | Comparar dos números de tres cifras columna por columna (centenas, decenas, unidades) hasta encontrar el mayor; signos > y <. Práctica: elegir el signo. |
| Matemática (Medio) | `desarmar` / `desarmar_x` | Desarmar un número de tres cifras en centenas + decenas + unidades (p.nums); el 0 no se suma. Práctica: escribir lo que vale cada parte (p.cero). |
| Matemática (Medio) | `armar_num` / `armar_num_x` | Armar un número desde sus partes, aunque vengan desordenadas (p.sumas); si falta una parte va un 0. Práctica: escribir el número. |
| Matemática (Medio) | `formar_monto` / `formar_monto_x` | Formar un monto con billetes empezando por el más grande (p.montos). Práctica: elegir el grupo de billetes que forma el monto. |
| Matemática (Medio) | `vuelto_saltos` | Lo que te devuelven: saltos en la recta desde el precio hasta lo que se paga (p.casos [[precio, pago]]). Solo ejemplo. |
| Matemática (Medio) | `vidriera` | Ordenar precios de una vidriera del más barato al más caro (p.precios). Solo ejemplo. |
| Matemática (Medio) | `ticket` / `ticket_x` | Sumar dos precios en un ticket (centenas y lo que queda) y ver si alcanza (p.casos [[a, b, tengo]]). Práctica: ¿alcanza o no? |
| Matemática (Medio) | `cajas_suma` / `cajas_suma_x` | Sumar cienes o dieces con cajas de 100 o paquetes de 10 y la cuenta chica (p.esc, p.cuentas). Práctica: la suma con piezas. |
| Matemática (Medio) | `pareja100` / `pareja100_x` | Parejas del 100 con una tira de 10 paquetes (p.nums). Práctica: elegir la pareja. |
| Matemática (Medio) | `falta_recta` | Cuánto falta para 100 desde un número no redondo: salto al redondo y después al 100 (p.nums). Solo ejemplo. |
| Matemática (Medio) | `suma_cdu` / `suma_cdu_x` | Sumar desarmando en columnas C, D y U, sin dificultad (p.cuentas). Práctica: cada parte y el total. |
| Matemática (Medio) | `dobles` / `dobles_x` | El doble como espejo y con la cuenta chica (p.nums). Práctica: elegir el doble. |
| Matemática (Medio) | `cajas_resta` / `cajas_resta_x` | Restar cienes o dieces sacando cajas de 100 o paquetes de 10 y la cuenta chica (p.esc, p.cuentas). Práctica: la resta con piezas tachadas. |
| Matemática (Medio) | `contar_adelante_x` | Restar contando para adelante con saltos de 10 o de 100 (p.esc). Solo ejercicio. |
| Matemática (Medio) | `encolumnar` / `encolumnar_x` | Armar una suma en columnas: mal corrida vs alineada a la derecha (p.cuentas). Práctica: ¿está bien armada? |
| Matemática (Medio) | `canje10` / `canje10_x` | Me llevo 1: 10 sueltos forman un paquete que pasa a las decenas (p.cuentas de unidades). Práctica: qué escribo y cuánto me llevo. |
| Matemática (Medio) | `estimar_suma` / `estimar_x` | Estimar una suma redondeando a los cienes en la recta (p.cuentas). Práctica: elegir el resultado aproximado. |
| Matemática (Medio) | `control_suma` / `control_suma_x` | Controlar una suma comparándola con lo estimado (p.casos [[a, b, resultado]]). Práctica: ¿tiene sentido? |
| Matemática (Medio) | `canje_resta` / `canje_resta_x` | Resta cuando no alcanza: abrir un paquete de 10 (p.cuentas). Práctica: paquetes que quedan, sueltos y unidades del resultado. |
| Matemática (Medio) | `control_resta` / `deshace_x` | La suma deshace la resta: sumar lo que quedó y lo que se sacó (p.cuentas). Práctica: hacer la suma de control. |
| Matemática (Medio) | `error_resta` / `control_resta_x` | Encontrar el error de una resta con la suma de control (p.casos [[a, b, resultado]]). Práctica: ¿está bien o hay error? |
| Matemática (Medio) | `historia_cuenta` / `suma_o_resta_x` | Problema contado como historia: la palabra clave dice si se suma o se resta (`dos: true` para problemas de dos pasos). Práctica: elegir la cuenta. |
| Matemática (Medio) | `barras_comparar` / `barras_comparar_x` | Comparar dos cantidades con barras: quién tiene más y cuántos más (p.casos [[nombre, n, nombre, n]]). Práctica: la diferencia. |
| Matemática (Medio) | `falta_hasta` | Cuánto falta de un número a otro con saltos hasta el cien y de 100 en 100 (p.casos [[tengo, quiero]]). Solo ejemplo. |
| Matemática (Medio) | `dos_pasos` / `dos_pasos_x` | Problema de dos pasos en una cadena de cajas: el resultado de la primera cuenta se usa en la segunda (p.casos). Práctica: las dos cuentas. |
| Matemática (Medio) | `contar_grande` / `contar_grande_x` | Dar vuelta la suma y contar desde el número grande (p.cuentas [[chico, grande]]). Práctica: la suma contando pasitos. |
| Matemática (Medio) | `agrupar_suma` / `agrupar_suma_x` | Sumar tres números juntando primero la pareja amiga que da redondo (p.cuentas). Práctica: elegir la pareja. |
| Matemática (Medio) | `casi_doble` / `casi_doble_x` | Casi dobles: el doble y uno más o uno menos (p.cuentas). Práctica: usar el doble dado. |
| Matemática (Medio) | `familia` / `familia_x` | Familia de cuentas: con tres números, dos sumas y dos restas (p.familias). Práctica: la resta a partir de la suma. |
| Matemática (Medio) | `bandejas` / `bandejas_x` | Grupos iguales en bandejas: cuántos grupos, cuántos en cada uno y la suma repetida (p.casos [[grupos, cada uno]]). Práctica: grupos, en cada uno y total. |
| Matemática (Medio) | `por_a_suma` / `suma_a_por_x` | Leer una multiplicación como grupos (p.cuentas). Práctica: escribir una suma repetida con ×. |
| Matemática (Medio) | `problema_grupos` | Problema de grupos iguales: encontrar grupos y cantidad, dibujar y multiplicar. Solo ejemplo. |
| Matemática (Medio) | `sumar_o_por` | Error típico: sumar grupos y cantidad en vez de multiplicar (p.casos). Solo ejemplo. |
| Matemática (Medio) | `fila_columna` / `fila_columna_x` | Filas (acostadas) y columnas (paradas) en un arreglo (p.casos [[filas, columnas]]). Práctica: contar filas y columnas. |
| Matemática (Medio) | `es_arreglo` / `es_arreglo_x` | Qué es un arreglo rectangular: filas iguales; si falta uno, no lo es (p.casos [[f, c, faltan]]). Práctica: ¿es o no es? |
| Matemática (Medio) | `armar_arreglo` / `armar_arreglo_x` | Formas de ordenar una cantidad en filas iguales (p.nums). Práctica: elegir el arreglo que sirve. |
| Matemática (Medio) | `contar_arreglo` / `contar_arreglo_x` | Contar un arreglo fila por fila y con filas × columnas (p.casos). Práctica: filas, columnas y total. |
| Matemática (Medio) | `girar_x` | Girar un arreglo no cambia el total. Solo ejercicio. |
| Matemática (Medio) | `arreglo_problema` | Problema de arreglo: filas, cada fila, dibujo y multiplicación. Solo ejemplo. |
| Matemática (Medio) | `agrega_cero` / `agrega_cero_x` | Multiplicar por 10 o por 100: contar paquetes o cajas y el atajo de agregar uno o dos ceros (p.de, p.nums). Práctica: la cuenta. |
| Matemática (Medio) | `corre_cifras` / `corre_cifras_x` | Al multiplicar por 10 o 100 las cifras se corren uno o dos lugares en el tablero (p.de, p.nums). Práctica: elegir el resultado. |
| Matemática (Medio) | `por10_o_100` / `por10_o_100_x` | Problemas con paquetes de 10 y cajas de 100: qué cuenta hacer. Práctica: elegir la cuenta. |
| Matemática (Medio) | (opción) | `encolumnar` / `encolumnar_x` aceptan `op: "resta"`. |
| Matemática (Medio) | (opción) | `suma_cdu` acepta `u: true` para resolver desde las unidades. |
| Matemática (Medio) | (opciones) | `falta_recta` y `pareja100`/`pareja100_x` aceptan `resta: true` (100 − n); `suma_cdu`/`suma_cdu_x` aceptan `op: "resta"`. |
| Inglés | `vocab` / `vocab_x` | `tema`: numbers, colours, family, body, animals, food, clothes, house, weather, feelings, places, jobs; práctica `modo`: escuchar, leer. Con audio 🔊 |
| Inglés | `rutina` / `rutina_x` | daily routine con reloj (o'clock) |
| Inglés | `frase_en` / `frase_en_x` | quién + qué hace + el resto |
| Tecnología | `herramientas` / `herramientas_x` | herramienta, operación y seguridad |
| Tecnología | `fabricar` / `fabricar_x` | `objeto`: mesa, remera, maceta; secuencia y producción en serie |
| Tecnología | `engranajes` / `engranajes_x` | `modo`: (engranajes) o polea; sentido y vueltas |
| Tecnología | `compu` / `compu_x` | entrada, proceso, salida y almacenamiento |
| Tecnología | `robot` / `robot_x` | programar con flechas (la práctica es programar de verdad) |
| Tecnología | `control` / `control_x` | sensor, controlador y actuador |
| Ciudadanía | `emociones` / `emociones_x` | emoción, cuerpo, termómetro y qué hacer |
| Ciudadanía | `normas` / `normas_x` | acuerdos de convivencia |
| Ciudadanía | `conflictos` / `conflictos_x` | semáforo: paro, pienso, actúo |
| Ciudadanía | `derechos` / `derechos_x` | derechos de chicas y chicos |

**Modo Medio en motores de secundaria (4.º a 6.º):** con `"medio": true` en `p`, los motores partes, ciclo, red_trofica, recorrido, clave, plato, particulas, mezclas, densidad, instrumento, grafico, experimento, circuito, fuerzas, palanca, energia, luz, calor, iman, tierra_luna, sistema_solar, linea_historica, coordenadas, escala_mapa, circuito_productivo, causas y fuente (y sus `_x`) se ven con letra y dibujo más grandes, y cada palabra técnica lleva al lado, la primera vez en cada paso, su explicación en palabras simples (glosario en js/leccion-banco-medio.js).

## Sociales, parte 2 (js/leccion-banco-soc2.js) — 27/11/2026
Geografía física, mapas históricos, períodos, Filosofía y Constitución. Cada uno con su práctica (`_x`).

| Motor | Qué muestra | Parámetros (`p`) |
|---|---|---|
| `relieve` / `relieve_x` | curvas de nivel → corte A–B → perfil topográfico; práctica: curva más alta | `forma`: cerro, dos, asim |
| `climograma` / `climograma_x` | barras de lluvia, línea de temperatura, amplitud y tipo de clima (valores aproximados) | práctica `modo`: (amplitud) o tipo |
| `biomas` / `biomas_x` | paisaje: clima → vegetación → fauna | — |
| `cuenca` / `cuenca_x` | partes de la cuenca y cursos del río; práctica: tocar en el mapa | — |
| `placas` / `placas_x` | bordes convergente, divergente y transformante, con caso real | `borde` |
| `tematico` / `tematico_x` | mapa coroplético: dato → rangos → colores → lectura | — |
| `mapa_historico` / `mapa_historico_x` | territorio que cambia con los años (Imperio inca) o ruta (Cruce de los Andes) | `modo`: (expansión) o ruta |
| `periodos` / `periodos_x` | comparar dos períodos por aspectos: cambios y continuidades | — |
| `argumento` / `argumento_x` | premisas, conclusión, indicadores; deductivo e inductivo | — |
| `falacias` / `falacias_x` | diálogo, sello con el nombre, la trampa y cómo responder | — |
| `corrientes` / `corrientes_x` | mesa de debate: una pregunta, tres pensadores (ética, conocimiento, política) | — |
| `constitucion` / `constitucion_x` | estructura de la Constitución; derechos y garantías | `modo`: (estructura) o garantias |

## Inglés (js/leccion-banco-ing.js) — 27/11/2026
Explicación en castellano y ejemplos en inglés con audio 🔊. Cada uno con su práctica (`_x`).

| Motor | Qué muestra | Parámetros (`p`) |
|---|---|---|
| `tiempos_en` / `tiempos_en_x` | línea del tiempo: past simple y continuous, present perfect, present simple y continuous, future | — |
| `conjugar_en` / `conjugar_en_x` | present simple: -s/-es/-ies, don't/doesn't, Do/Does, short answers | práctica `modo`: tercera, negativa |
| `irregulares` / `irregulares_x` | tarjetas base → past → participle por patrón (A-A-A, A-B-B, A-B-C, A-B-A) | práctica `modo`: (past) o participio |
| `comparar_en` / `comparar_en_x` | barras: comparativo + than, superlativo con the, reglas | práctica `modo`: comparativo, superlativo |
| `preposiciones_en` / `preposiciones_en_x` | el gato y la caja: in, on, under, next to, behind, in front of, between | — |
| `there_is` / `there_is_x` | habitación: there is/are, isn't/aren't, some/any, incontables | — |
| `modales` / `modales_x` | carteles: can, must, mustn't, should, have to, don't have to | — |
| `condicionales` / `condicionales_x` | cadena condición → resultado: zero, first, second | — |
| `pasiva` / `pasiva_x` | los bloques de la oración cambian de lugar (be + participio, by) | — |
| `reported` / `reported_x` | del globo al reported speech: un paso atrás en el tiempo | — |
| `wh_preguntas` / `wh_preguntas_x` | de la respuesta a la pregunta: Wh + aux + sujeto + verbo | — |
| `pronunciacion` / `pronunciacion_x` | pares mínimos con audio; terminación -ed (/t/, /d/, /ɪd/) | `modo`: (pares) o ed |
| `lectura_en` / `lectura_en_x` | skimming, scanning y glosario sobre un texto corto | — |
| `false_friends` / `false_friends_x` | falsos amigos: actually, embarrassed, carpet, library, exit… | — |
Para Medio, además: `vocab`, `rutina` y `frase_en` (js/leccion-banco-medio.js).

## Arte I · artes visuales (js/leccion-banco-arte.js) — 27/11/2026
Dibujos propios (no se reproducen obras de otros artistas). Cada uno con su práctica (`_x`).

| Motor | Qué muestra | Parámetros (`p`) |
|---|---|---|
| `mezcla_color` | mezcla de pigmentos con cantidades (sustractiva) o de luces RGB (aditiva) | `modo`: (pigmento) o luz |
| `armonias` | círculo cromático: primarios, secundarios, terciarios, complementarios, análogos, cálidos y fríos; práctica: tocar el complementario | — |
| `luz_sombra` | esfera con la luz que se mueve: brillo, sombra propia, proyectada, escala de valores | — |
| `perspectiva` | horizonte, punto de fuga y líneas de fuga; práctica: tocar el punto de fuga | `modo`: 1 o 2 |
| `composicion` | regla de los tercios, equilibrio simétrico y asimétrico | `modo`: tercios, simetrico, asimetrico |
| `textura` | texturas táctiles y visuales, frotado | — |
| `grabado` | matriz, tinta, presión y copia en espejo | — |
| `leer_obra` | describir, analizar la forma, interpretar y valorar (obras propias del banco) | — |
| `proporcion` | canon de 8 cabezas y proporciones del rostro; práctica: calcular la altura | `modo`: cuerpo, rostro |
| `escultura` | relieve y bulto redondo; técnicas sustractiva, aditiva y constructiva | — |
| `movimientos` | impresionismo, expresionismo, cubismo, surrealismo, abstracto y pop (dibujos de estilo) | — |
| `muestra` | etapas para armar una muestra (curaduría) | — |

## Arte II · música (js/leccion-banco-musica.js) — 27/11/2026
Con sonido real (▶). Cada uno con su práctica (`_x`).

| Motor | Qué muestra | Parámetros (`p`) |
|---|---|---|
| `sonido_param` | altura, duración, intensidad y timbre con onda y barras | — |
| `ritmo` | pulso, compás (acento), figuras y un compás completo en pentagrama | `compas`: 2, 3, 4 |
| `teclado` | teclado que suena: escalas mayor y menor, intervalos, melodía y su contorno | `modo`: escala, intervalo, melodia |
| `acordes` | tríada: fundamental, tercera (mayor o menor) y quinta; carácter alegre o triste | — |
| `forma_musical` | secciones con letras: AB, ABA, rondó, canción, que suenan | — |
| `instrumentos` | familias y cómo producen el sonido, con un timbre parecido | — |
| `estudio` | estudio digital: pistas por capas y mezcla con volúmenes que suenan | — |
| `registros_voz` | soprano a bajo en una franja de notas | — |
| `musica_imagen` | la misma escena con tres músicas: cambia el sentido (leitmotiv) | — |
| `industria` | de la autoría al público: derechos de autor | — |

## Arte III · voz, teatro y cuerpo (js/leccion-banco-escena.js) — 28/11/2026
Dibujos propios. Cada uno con su práctica (`_x`).

| Motor | Qué muestra | Parámetros (`p`) |
|---|---|---|
| `voz_onda` | volumen, tono y velocidad con onda y voz del navegador | — |
| `curva_dramatica` | inicio, conflicto, desarrollo, clímax y desenlace | — |
| `espacio_cuerpo` | niveles y ubicación en el escenario | — |
| `improvisacion` | la regla «sí, y…» y el bloqueo | — |
| `no_verbal` | gesto y postura (la lectura depende del contexto) | — |
| `escucha_activa` | atender, parafrasear, preguntar abierto, validar | — |
| `respiracion` | respiración con exhalación larga y enfoque | — |
| `personaje_objetivo` | objetivo, obstáculo y acciones | — |
| `formatos_orales` | podcast, stand-up, slam, entrevista, discurso | — |

## Arte IV · audiovisual y cine (js/leccion-banco-audiovisual.js) — 28/11/2026
Dibujos propios. Cada uno con su práctica (`_x`).

| Motor | Qué muestra | Parámetros (`p`) |
|---|---|---|
| `planos_cine` | la misma escena en seis planos | — |
| `angulos_camara` | normal, picado y contrapicado | — |
| `montaje_raccord` | tomas, raccord y elipsis | — |
| `storyboard` | del guion a las viñetas | — |
| `luz_tres_puntos` | principal, relleno y contraluz | — |
| `generos_av` | convenciones de género | — |
| `tipos_documental` | modos de documental | — |
| `narrativa_interactiva` | decisiones ramificadas, mecánicas y relato | — |
| `analisis_av` | cómo analizar una secuencia | — |

## Arte V · diseño (js/leccion-banco-diseno.js) — 28/11/2026
Dibujos propios. Cada uno con su práctica (`_x`).

| Motor | Qué muestra | Parámetros (`p`) |
|---|---|---|
| `tipografia` | familias, interletrado y jerarquía | — |
| `grilla_jerarquia` | retícula y orden de lectura | — |
| `contraste_acceso` | contraste calculado según WCAG | — |
| `identidad_visual` | versiones de una marca inventada | — |
| `wireframe` | zonas de una pantalla | — |
| `infografia` | partes y proceso de una infografía | — |
| `pictogramas` | pictogramas y señalética | — |
| `packaging` | del plano al envase | — |

## Arte VI · debate y comunicación (argumento y falacias: bancos de Sociales) (js/leccion-banco-debate.js) — 28/11/2026
Dibujos propios. Cada uno con su práctica (`_x`).

| Motor | Qué muestra | Parámetros (`p`) |
|---|---|---|
| `estructura_debate` | turnos y tiempos de un formato de ejemplo | — |
| `refutacion` | retomar, afirmación, prueba, razonamiento | — |
| `moderar` | tareas de quien modera | — |
| `negociacion` | posiciones, intereses y acuerdo | — |
| `comunicacion_crisis` | mensaje clave y respuesta en crisis | — |
| `comunicar_ciencia` | divulgar con claridad y rigor | — |

## Arte · lecciones que no tenían recurso — 28/11/2026
Dibujos propios. Cada uno con su práctica (`_x`). La columna «Lecciones» dice para cuáles se pensó (materia: tema.lección).

| Motor | Qué muestra | Lecciones | Parámetros (`p`) |
|---|---|---|---|
| `elementos_visuales` | punto, línea, plano, forma, figura y fondo | I: 1.2, 1.3 | — |
| `color_emocion` | el mismo paisaje con cuatro paletas | I: 3.3 | — |
| `tecnicas_mixtas` | frotage, collage y capas | I: 4.2, 4.4 | selector en pantalla |
| `serigrafia` | impresión con plantilla | I: 7.3 | — |
| `arte_accion` | arte efímero, land art, performance, body art | I: 8.2, 8.4 | selector en pantalla |
| `mapa_escucha` | partitura dibujada, con sonido | II: 1.3 | — |
| `ostinato` | percusión corporal por capas y clave de son 3-2 | II: 2.2, 2.3 | selector en pantalla |
| `varias_voces` | unísono, canon, dos y tres voces, con sonido | II: 3.2, 3.4, 6.2 | selector en pantalla |
| `diccion` | boca en las vocales y puntos de articulación | III: 1.3 | selector en pantalla |
| `danza` | calidades del movimiento, coreografía, grupo, danzas y sentido (general: no describe una danza regional concreta) | III: 8.1–8.4 | selector en pantalla |
| `direccion_arte` | ambientación, vestuario y maquillaje | IV: 8.1 | — |
| `historia_diseno` | seis momentos con afiches de muestra | V: 1.2 | — |
| `lettering` | guías, esqueleto, grosor y adorno | V: 3.4 | — |
| `ilustracion` | un mismo dibujo en cinco estilos | V: 5.1 | — |
| `retoque_imagen` | recorte, brillo, contraste, fondo y resolución | V: 5.3 | — |

## Tecnología · Avanzado I–VI y Medio 1–4 (js/leccion-banco-tec-*.js) — 28/11/2026
54 ejemplos con dibujos propios, cada uno con su práctica (`_x`). Las ayudas comunes (`H.nat.tec`) están en `leccion-banco-tec-mecanismos.js`, que se carga primero. Los datos, marcas y mensajes son inventados; la seguridad informática se enseña solo en forma defensiva.

Clasificación por título de las 360 lecciones: 78 reutilizan un ejemplo que ya existía, 64 pueden usar una plantilla de texto (pendientes) y 218 necesitaban ejemplo nuevo (la tabla). Los ejemplos **todavía no están asignados** a las lecciones.

Código de lección: A = Avanzado Tecnología I–VI, M = Medio Tecnología 1–4; después, tema.lección. Varios motores tienen un selector con modos (`p.modo`).

| Motor(es) | Lecciones para las que se pensó |
|---|---|
| `proceso_diseno` | A1 1.1, A1 1.2, A1 1.4, M1 1.1, M1 1.4 |
| `vistas_dibujo` | A1 1.3, M1 6.3, M2 8.1, M3 5.4 |
| `flujos_bloques`, `operaciones_proceso` | A1 2.1, A1 2.3, A1 2.4, M3 1.4, M4 1.2, M4 5.3 |
| `dar_forma`, `energia_procesos` | A1 3.1, A1 3.2, M2 1.1, M2 1.2, M2 1.3, M2 1.4, M3 2.1, M3 2.2, M3 2.3 |
| `biotecnologia` | A1 4.1, A1 4.2, A1 4.3 |
| `comunicacion_distancia` | A1 6.1, A1 6.2, A1 6.3, A1 6.4 |
| `python_basico`, `python_control` | A1 7.1, A1 7.2, A1 7.3, A1 7.4, A3 2.1, A3 2.2, A3 2.3, A3 2.4, A3 3.1, A3 3.2, A3 3.3, A3 3.4, A3 4.1, A4 1.3, M4 7.1, M4 7.2, M4 7.3, M4 7.4 |
| `sistemas_control` | A1 8.2, A1 8.3, A2 4.1, A2 4.2, A2 4.3 |
| `flujos_bloques` | A2 1.1, A2 1.4, A2 7.4 |
| `organizacion_produccion` | A2 2.1, A2 2.2, A2 2.3, M3 4.1, M3 4.2, M3 4.3, M3 5.1, M3 5.2, M4 4.3 |
| `ruta_critica` | A2 3.1, A2 3.2, A2 3.3, M4 4.1, M4 4.2, M4 4.4 |
| `info_digital` | A2 5.1, A2 5.3, A3 9.1, A4 8.1 |
| `info_digital`, `comunicacion_distancia`, `redes_datos` | A2 6.1, A2 6.2, A2 6.3, M3 9.1, M3 9.2, M3 9.3 |
| `cifrado_claves` | A2 6.4 |
| `robots` | A2 7.1, M4 8.1 |
| `sensores_lectura` | A2 7.2, A4 3.1, A4 3.2, A4 3.3, A4 3.4 |
| `electromecanico` | A2 8.1, A2 8.3, A2 8.4 |
| `pensamiento_computacional` | A3 1.1, A3 1.2, A3 1.3, A3 1.4 |
| `python_colecciones` | A3 4.2, A3 4.3, A3 4.4 |
| `datos_codigo` | A3 5.1, A3 5.2, A3 5.3, A3 5.4 |
| `circuito_basico` | A3 6.2, A3 6.3, A3 6.4 |
| `placa_programable` | A3 7.1, A3 7.2, A3 7.3, A3 7.4 |
| `seguridad_diaria`, `ciberseguridad` | A3 8.1, A3 8.2, A3 8.3, A3 8.4, A5 8.1, A5 8.2, A5 8.3, A5 8.4 |
| `imagen_vectorial` | A3 9.4 |
| `buenas_practicas` | A4 1.2 |
| `algoritmos_datos` | A4 2.1, A4 2.2, A4 2.3, A4 2.4 |
| `actuadores_tipos` | A4 4.1, A4 4.2, A4 4.3, A4 4.4 |
| `robot_movil` | A4 5.1, A4 5.2, A4 5.3, A4 5.4 |
| `internet_cosas`, `ciudad_inteligente` | A4 6.1, A4 6.2, A4 6.3, A4 6.4, A4 7.1, A4 7.2, A4 7.3, A4 7.4 |
| `paginas_web` | A4 9.1, A4 9.2, A4 9.3, A4 9.4 |
| `aprendizaje_ia`, `datos_modelo` | A5 1.1, A5 1.2, A5 1.3, A5 1.4, A5 2.1, A5 2.2, A5 2.3, A5 2.4, A5 5.2 |
| `ia_generativa` | A5 3.1, A5 3.2, A5 3.3, A5 3.4 |
| `verificar_contenido` | A5 9.1, A5 9.2, A5 9.3, A5 9.4 |
| `economia_plataformas` | A6 1.1, A6 1.2, A6 1.3 |
| `comercio_linea` | A6 2.1, A6 2.2, A6 2.3 |
| `marketing_datos` | A6 3.3, A6 3.4 |
| `cadena_bloques` | A6 5.3 |
| `realidad_inmersiva` | A6 8.1 |
| `artefacto_partes` | M1 5.2, M2 5.1, M2 5.2, M2 5.4, M2 6.1, M2 6.3, M2 7.2 |
| `instructivos` | M1 6.1, M1 6.2 |
| `archivos_carpetas` | M1 7.4 |
| `programa_bloques` | M1 8.3, M1 8.4, M1 9.2, M1 9.3 |
| `estructuras` | M2 2.4, M2 8.4, M3 3.1, M3 3.2, M3 3.3, M3 3.4 |
| `transmitir_movimiento`, `manivela_rueda` | M2 4.4, M2 6.4, M3 8.1, M3 8.2, M3 8.3, M3 8.4 |
| `fuentes_movimiento`, `motores_tipos` | M2 7.1, M3 6.1, M3 6.2, M3 6.3, M3 6.4, M4 2.1, M4 2.2, M4 2.3, M4 2.4 |
| `almacenar_transportar` | M3 1.1, M3 1.2, M3 1.3, M4 1.1, M4 1.3, M4 9.2 |
| `quien_controla` | M3 7.1, M3 7.4, M4 6.1, M4 6.2 |
| `quien_controla`, `sistemas_control` | M4 5.4 |

**Agregados 30/11/2026 (Tecnología I, misiones 1 y 2):** `matriz_decision` / `_x` (puntuar alternativas; `p.caso = {alts:[[emoji,nombre]x3], crit, pts}`), `medidas_vistas` / `_x` (qué medida muestra cada vista), `banco_ensayo` (`modo`: criterio, mejora) / `_x`, `registro_ensayo`, `rutas_industria` / `_x` (maderera, textil, alimentaria), `proceso_en_cadena` / `_x` (varios bloques; `p.caso = {nombre, ini?, b:[[bloque, entradas, salidas]x3], entre, fin}`). Casos propios: `proceso_diseno` acepta `det` y `filtro`, `flujos_bloques` y `_x` aceptan `proc`, `vistas_dibujo` acepta `pieza`. `fijo: true` oculta el selector (se ve solo lo de esa pantalla). Los ejemplos usados en lecciones se registran como `M.id = { tipo: 'ejemplo', pasos: true, ... }` para que el control los reconozca.

### Actividades generales (js/actividades-tecnologia.js)
El marcador va al principio de la consigna. Los argumentos no pueden llevar `]` (en código: `{{ }}` para corchetes, `~` para salto de línea, puntos iniciales para sangría).

```
     [[mecanismo:biela]]          multiple_choice (Biela y manivela, Cigüeñal, Leva y seguidor, Piñón y cremallera) · mira el mecanismo y lo mueve (biela, ciguenal, leva, cremallera)
     [[engranajes:20,10,16]]      multiple_choice o short_answer · tren de engranajes (dientes de A, B, C…; de 2 a 4); el alumno puede ponerlo a girar con "Probar" recién después de elegir
     [[pieza:batidor,tra,acc,sos,act]] multiple_choice (A, B, C, D) · toca la parte en el dibujo (batidor, rallador, sacapuntas); el orden de las siglas decide qué letra es cada parte
     [[torno:20]]                 multiple_choice o short_answer · torno con balde de 20 kg, eje de 5 cm y manivela de N cm (el dibujo no dice la fuerza)
     [[fuente_motor:agua]]        multiple_choice (nombres de la fuente) · mira qué mueve la máquina (persona, animal, agua, viento, combustible, electrica)
     [[tiempo_motor:3]]           multiple_choice (Admisión, Compresión, Explosión, Escape) · reconoce el tiempo del motor de 4 tiempos (1 a 4)
   Materiales y estructuras:
     [[armazon:cuadrado,diagonal,cuadrado]] multiple_choice (A, B, C, D) · 2 a 4 marcos (cuadrado, diagonal, triangulo): toca el que pide el enunciado
     [[conformado:extrusion]]     multiple_choice (nombres de operaciones) · mira y mueve la operación (cortar, limar, perforar, tornear, doblar, modelar, extrusion, termoformado, forja, tejer)
     [[vuelco:50,128,26]]         multiple_choice (Vuelve a su lugar, Se cae) · caja de base, alto e inclinación en grados (el dibujo no dice qué pasa)
     [[puente_papel:1]]           multiple_choice o short_answer · hoja como puente: 0 plana, 1 plegada, 2 en tubos (se ve sin monedas encima)
   Procesos y producción:
     [[red_tareas:2,5,3,1]]       multiple_choice o short_answer · red A → B y C → D con esas duraciones en días (pedir duración mínima, ruta crítica o margen)
     [[linea:4,9,5]]              multiple_choice (A, B, C…) · 2 a 4 puestos en línea con sus minutos: toca el puesto que pide el enunciado (p. ej. el cuello de botella)
     [[simbolo_proceso:d]]        multiple_choice (Operación, Transporte, Inspección, Demora, Almacenamiento) · símbolo o, t, i, d, a
     [[planta:linea]]             multiple_choice (formas de organización) · mira la planta (proyecto, intermitente, lotes, linea, continua)
     [[gantt:cortar,0,3|unir,3,2]] multiple_choice o short_answer · diagrama de tiempo: nombre, inicio, duración (hasta 6 tareas)
     [[bloques_proceso:tostar|m:pan|e:electricidad|i:perilla>m:tostada|e:calor]] multiple_choice o multi_select · diagrama de bloques; antes de > entran y después salen (m materia, e energía, i información); sin rótulo de colores
   Dibujo técnico:
     [[vistas:31/11,superior]]    multiple_choice (A, B, C) · pieza de cubos (filas de atrás hacia adelante, cada cifra es una altura de 0 a 3) y vista pedida (frente, superior, lateral): toca el dibujo.
                                  La correcta es SIEMPRE la letra que da la 3.ª parte: [[vistas:31/11,frente,B]] → la respuesta es B
     [[pieza_cubos:321/111]]      multiple_choice o short_answer · solo la perspectiva (p. ej. contar cubos)
   Control (todas: solo muestran; se corrige con multiple_choice o short_answer):
     [[lazo:abierto|cerrado]]     diagrama de bloques (con o sin sensor)
     [[senal:discreta|analogica]] gráfico de la señal, sin rótulo
     [[rele:cerrada|abierta]]     relé con la llave en esa posición (la lámpara no se muestra encendida)
     [[termostato:15,20]]         temperatura y límite (no dice si la estufa se enciende)
     [[tarjeta:3]]                tarjeta perforada con la columna 1 a 6 marcada (no dice qué se mueve)
     [[brazo_robot:3]]            brazo con 2 a 4 articulaciones marcadas y botón Mover
   Electrónica y robots:
     [[protoboard:a3,e3]]         dos puntos en la protoboard (filas a-j, columnas 1-10): multiple_choice (¿conectados?)
     [[serie_led:cerrado|abierto]] circuito pila-pulsador-resistencia-LED sin mostrar si enciende
     [[armar_circuito:pulsador]]  short_answer, respuesta: enciende · el alumno une los bornes y toca Probar ("pulsador" es opcional)
     [[puente_h:der|izq]]         puente H con dos interruptores cerrados (sin la flecha de giro)
     [[servo:135]]                ángulo del brazo (0, 45, 90, 135, 180)
     [[ultrasonido:68]]           esquema de ida y vuelta, sin la distancia (el tiempo va en la consigna)
     [[ruedas:1,0.4]]             robot con las flechas de cada rueda (1, 0.4, 0, -1)
     [[seguidor:1,0]]             sensores del seguidor de línea (izq, der: 1 = ve negro)
     [[robot_grilla:0,3,N|3,0|1,1;2,2]]  short_answer, respuesta: llego · salida columna,fila,rumbo (N S E O) | meta | paredes.
                                  Grilla de 5×4 (columnas 0-4, filas 0-3). El alumno arma el programa y toca Probar; vale cualquier camino que llegue.
   Programación. En el código: las líneas se separan con ~, cada punto inicial es un nivel de sangría y los corchetes se escriben {{ y }}:
     [[codigo:x = 3~if x > 2:~.print("sí")]]   muestra el código (multiple_choice o short_answer: qué muestra)
     [[error_codigo:línea A~línea B~línea C]]   multiple_choice (A, B, C…): tocar la línea que tiene el error
     [[ordenar_codigo:línea 1~línea 2~línea 3]] short_answer, respuesta: ordenado · se escriben EN EL ORDEN CORRECTO y se muestran mezcladas (3 a 8 líneas)
     [[casillas:3,8,12,17]]                    lista de valores con sus posiciones
     [[grafico_barras:lun=4,mar=7,mié=2]]      gráfico de barras sin números sobre las barras: agregar ",valores" para mostrarlos
   Información y seguridad:
     [[morse:SOL]]                 palabra en Morse + tabla (letras A E I L M N O S T U) · short_answer: la palabra
     [[binario:13]]                8 bits ya puestos (0 a 255) · short_answer o multiple_choice: qué número es
     [[armar_bits:13]]             short_answer, respuesta: el mismo número · el alumno prende bits hasta formarlo (el número va también en la consigna)
     [[cesar:3]]                   las dos filas del alfabeto corrido (1 a 25)
     [[pixeles:0110/1001/0110]]    imagen de píxeles (1 negro, 0 blanco)
     [[riesgo:3,2]]                matriz de riesgo con la estrella (probabilidad 1-3, impacto 1-3)
     [[matriz_modelo:18,2,5,75]]   aciertos y errores de un filtro (era spam: bien, mal · era normal: mal, bien)
     [[embudo:1000,200,50,10]]     etapas: vieron, entraron, agregaron, compraron (2 a 4 números que no suben)
     [[cadena:sana|cambiada]]      tres bloques con sus huellas, sin rótulo
     [[engano:premio|cuenta|paquete|viral]]  short_answer, respuesta: detectado · mensaje inventado: el alumno marca SOLO las señales de alerta
```

## Sociales I (Avanzado) · recursos que muestran justo el concepto (js/leccion-banco-soc2.js) — 29/11/2026

Cada uno con paso a paso; los que tienen `_x` suman práctica.

- `continentes` / `continentes_x`: continentes con la línea del Ecuador.
- `estado_elementos` / `estado_elementos_x`: territorio, población, gobierno y soberanía en un mapa inventado.
- `mapa_anios` / `mapa_anios_x`: cómo cambia el mapa político de una región inventada.
- `limite_frontera` / `limite_frontera_x`, `organismos` / `organismos_x`, `disputa_territorial` (solo ejemplo).
- `factores_clima`, `cordillera`, `recurso_natural`, `consecuencias_clima`, `acuerdos_clima` (solo ejemplo).
- `reparto_agua` / `reparto_agua_x` (agua disponible y necesaria), `acuifero` / `acuifero_x`.
- `amplitud_x`: práctica de amplitud térmica (restar la mínima a la máxima).

## Sociales I · población, campo y ciudad (js/leccion-banco-soc2.js) — 29/11/2026

- `tipos_migracion` / `tipos_migracion_x`: interna y externa, emigrante e inmigrante.
- `zonas_ciudad` / `zonas_ciudad_x`: zonas y usos del suelo.
- `redes_ciudad` / `redes_ciudad_x`: redes de servicios y un barrio al que no llegan.
- `idh`: salud, educación e ingreso en un número de 0 a 1 (solo ejemplo).
- `indicadores` / `_x` aceptan `modo`: densidad o tasas. `migraciones` / `_x` aceptan `items` (casos propios).
- `ciudad_inteligente` y `comercio_linea` aceptan `fijo: true` (muestran solo el caso de `modo`).

## Sociales I · primeros humanos y Neolítico — 29/11/2026

- Nuevos (js/leccion-banco-soc2.js): `poblamiento` / `poblamiento_x` (expansión del Homo sapiens en un planisferio) y `centros_neoliticos` / `centros_neoliticos_x` (cuatro centros de domesticación).
- `periodos` / `_x`, `balanza_argumentos` / `_x` aceptan `items` (casos propios). `causas` acepta `items` (solo el ejemplo; su `_x` sigue con los procesos fijos: usar `clasificar_x`). Nombre del proceso corto (hasta 22 letras) para que entre en el recuadro; el mismo cuidado con el nombre de un `ciclo`.
- `[[cronologia]]` es para años (1810): con textos del tipo «hace unos 300.000 años» corta las fechas; usar un ordenar común.

## Arte I, misiones 1 y 2 — 29/11/2026
- Nuevos (js/leccion-banco-plastica.js), con dibujos propios: `planos_profundidad` (de la línea cerrada al plano y la superposición) y `bocetos` (la misma taza en gesto, contorno ciego y con valores). Su práctica va con una genérica del banco.
- `p.parte` muestra solo lo de esa pantalla: `elementos_visuales` (punto_linea, forma, figura), `luz_sombra` (fuente, valores), `leer_obra` (describir, interpretar).
- OJO: validar.js busca las clases animadas de Arte con el prefijo `art1` y los archivos se llaman `arte1-…`, así que NO las compara. En estas dos misiones la comparación se hizo aparte (dentro del máximo).

## Arte I, misiones 3 y 4

En una misión, cada ejemplo usa un dibujo distinto: no se parte un mismo dibujo en dos pantallas. Ejemplos nuevos (js/leccion-banco-plastica.js): escala_tonos, temperatura_color, complementarios, armonia_flor, intencion_cartel, paleta_obra, hoja_pruebas, tactil_visual, textura_dibujada, soportes, reciclado, armonia_texturas (paleta_obra y soportes con práctica _x).

## Arte I, misiones 5 y 6

Ejemplos nuevos (js/leccion-banco-plastica.js): ritmo_visual, foco_interes, encuadre_ventana, lugar_representar, atmosfera, dos_tres_d, planta_vista, tecnicas_masa, ensamblar_objetos, unir_piezas, mensaje_pez, objeto_obra, transformar_objeto, mostrar_obra, armar_portalapices, volumenes_basicos. Cada uno con su propio dibujo.

### Tecnología I · misiones 3 y 4 (30/11/2026)
Archivo `js/leccion-banco-tec-materiales.js`. Ejemplos paso a paso nuevos: `ensayo_golpe` (dureza y fragilidad), `ensayo_estirar` (elasticidad y plasticidad), `control_hilo`, `control_tela`, `muestra_lote`, `control_biologico`, `silo_forraje`, `compostera`, `biodigestor`, `depuradora`, `cadena_viva` (`p=[{rot,r:[[emoji,texto]],t}]`) y `ventajas_riesgos` (`caso`, `items=[['v'|'r',texto,explicación]]`, `fin`). Prácticas nuevas (`_x`): `ensayo_golpe_x`, `ensayo_estirar_x`, `control_hilo_x`, `control_tela_x`, `muestra_lote_x`, `control_biologico_x`, `compostera_x`, `biodigestor_x`.
Parámetros nuevos: `dar_forma` acepta `solo=[operaciones]` + `desc={operación: texto}` y `filas=[[propiedad, operación, texto]]`; `energia_procesos` acepta `prod={rot, filas}` y `desde/hasta`; `biotecnologia` acepta `desde/hasta`; `matriz_decision_x` acepta `crit` y `alts`.

**Agregados 30/11/2026 (Tecnología I, misiones 5 y 6).** En `leccion-banco-tec-materiales.js` (energía): `formas_energia`, `conversor` (`items`), `energia_util` (`items`), `eficiencia` / `_x` (`caso`), `casa_aislada`, `fuentes_energia`, `impacto_fuente` / `_x`, `central_electrica` / `_x`, `red_electrica`, `almacenar_energia`. En `leccion-banco-tec-informacion.js` (comunicación): `senal_codigo`, `morse_palabra_x`, `elegir_senal`, `repetidora` / `_x`, `ruido_senal`, `falla_telegrafo` / `_x`, `transduccion`, `operadora`, `rele_paso` / `_x`, `antes_despues` (`caso`, `filas`, `fin`). `comunicacion_distancia` acepta `desde`, `hasta` y `palabra`.

## Inglés: recursos parametrizados (js/leccion-banco-ing.js)
Ejemplos: `arma_oracion_en` (frase por piezas), `chat_en`, `palabras_en`, `transforma_en`. Práctica: `chat_en_x`. `tiempos_en`/`tiempos_en_x` aceptan `solo`, `irregulares` acepta `soloPasado`, `lectura_en` acepta `texto` y `glosario`.

**Ojo con los nombres:** todos los bancos comparten el mismo registro de motores y se cargan en el orden de `alumno.html`; un nombre repetido pisa al del banco anterior. Antes de agregar un motor, buscá el nombre en todos los `js/leccion-banco*.js`.

- 03/12/2026: `plano` y `coordenadas` de Matemática pasan a llamarse `plano_cartesiano` (ejemplo) y `coordenadas_plano` (ejercicio): los pisaban el `plano` de primaria (barrio) y `coordenadas` de Sociales (latitud y longitud), que se cargan después en alumno.html. Antes de crear un motor, buscar que el nombre no exista en ningún `leccion-banco*.js`.
