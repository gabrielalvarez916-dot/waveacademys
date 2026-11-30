# Errores que ya pasaron y no pueden volver a pasar (leer antes de armar contenido)
| Error | Qué lo evita |
|---|---|
| Pantalla sin ejemplo o sin práctica | `validar.js` lo rechaza |
| Ejemplo con texto largo que repite la explicación | `pasoapaso` prohibido; bloques `pasos`/`ejemplo`/`error` prohibidos en el texto |
| Ejemplo que muestra el resultado de golpe | solo ejemplos `pasos: true` (Siguiente paso) |
| Práctica que pide algo de otra pantalla o de otro año | regla 6 + `modo` obligatorio en motores que mezclan contenidos; leer qué pide el motor antes de usarlo |
| Menos de 4 actividades por lección o de 4 generales | `control_calidad.py` lo rechaza |
| Actividades cambiadas que no llegan a la base (misión ya cargada) | `"actualizar_preguntas": true` + verificar en la base, no en el workflow |
| Decir "está listo" sin verlo | verificar en la base y, si hay pantalla nueva, mirarla con las herramientas de accesibilidad cargadas |
| Botón de dictar enorme en cada casilla | micrófono chico adentro de la casilla en la lección (`apoyos.js`) |

## 26/11/2026 — El control de calidad salteaba misiones "existentes"
Las misiones de `tools/calidad_existentes.txt` no pasaban el control de actividades, examen ni carpeta, y se dijo que estaban controladas. Desde ahora `control_calidad.py` revisa SIEMPRE lección, actividades, examen y carpeta en todas las misiones. Lo único que se saltea en las existentes es el control de las clases animadas (no se tocan). Nunca decir "pasó el control" si el control dijo "no se revisa".
- 26/11/2026 (2): al sacar Matemática I 1-9 de `calidad_existentes.txt` volvió a controlarse su clase animada y la máquina frenó TODO lo que vino después (misiones 10 a 17 sin cargar). La lista ahora solo sirve para saltear el control de clases animadas: una misión con clase ya hecha NO se saca de la lista. En local el control de clases no se ve si las clases no están en el checkout parcial: después de subir, mirar que el workflow haya dado success.
- 26/11/2026 (3): un nivel que existe en la base pero no en el JSON (ej. Matemática I M19 N4, que vino de otra misión) también lleva lección y 4 actividades. Se agrega en `niveles.N` con `"pdf_en_otra_mision": true` y solo `leccion`: los controles no le piden PDF ni carpeta y `cargar.py` no toca sus prácticas.
- 26/11/2026 (4): el workflow de Avanzado agarraba también `contenido/medio/…` (el comodín de git cruza carpetas) y la carga fallaba con «Esa materia no es del Nivel Avanzado». Ahora se filtra `contenido/medio/`.

## 26/11/2026 (5) — Lecciones de baja calidad en Matemática I M9-M19
Se inventaron pantallas para llegar a un mínimo de 3 (regla que nunca dio Gabriel), repitiendo ejemplo y práctica, con frases de relleno y títulos/orden calcados del PDF. Reglas desde ahora (las hace cumplir `validar.js`): sin mínimo de pantallas; ninguna pantalla repite ejemplo o práctica de otra del nivel; sin oraciones de relleno; copia de la clase o el PDF ≤ 10 %; tarjetas del Recordá como oración completa (concepto + definición). Lo que no es un saber nuevo va dentro de otra pantalla. El contenido lo escribe Claude: nunca se copia el PDF.
- 26/11/2026 (Mat3 m6-m9): al sacar el armado de PDF, la regla de publicar (`private.mision_completa`) seguía exigiendo PDF y nada nuevo se publicaba. Ahora cada nivel 1-4 pide clase + (PDF o lección en `leccion_medio`), y el nivel 5 pide PDF o sus actividades (migración `mision_completa_leccion_reemplaza_pdf`).

- **29/11/2026 · El control local daba «OK» sin comparar contra la clase animada.** En una copia parcial del repo sin `tools/clase/lecciones/`, `validar.js` saltea esa comparación sin avisar y la carga falla después. Antes de controlar una misión: `git sparse-checkout add /tools/clase/lecciones/` y comprobar que estén sus archivos (`<materia>-m<N>-n1..4.json`).

- **30/11/2026 · Clases que no detallaban el proceso** (ej. en Matemática «÷ 8» sin decir por qué; resultados que aparecían de golpe). Se había controlado que las clases pasaran los controles, no que el alumno entendiera lo que se hacía. **Regla para TODAS las clases (todas las materias, años y niveles): cuando se explica algo, se detalla el proceso: qué se hace, paso por paso, cómo y por qué.** Control: leer cada escena antes de subir (ver `tools/clase/GUIA.md`); ningún programa lo reemplaza. `revisar_explicado.py` es solo una ayuda parcial en Matemática. Al corregir una clase ya hecha se agrega solo lo que falta.
