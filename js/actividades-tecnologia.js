/* ACTIVIDADES DE TECNOLOGÍA (banco de ACTIVIDADES; actividades de nivel y generales, nunca examen).
   La marca va al principio del enunciado; lo que arma el alumno se escribe en el campo de siempre (la corrección no cambia).
   Usa los dibujos del banco de la lección (H.nat.tec). Las respuestas correctas van en la pregunta, como siempre.
   Mecanismos y motores:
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
     [[engano:premio|cuenta|paquete|viral]]  short_answer, respuesta: detectado · mensaje inventado: el alumno marca SOLO las señales de alerta */
(function () {
  'use strict';
  var A = {}, NOMBRE = {};
  function reg(marca, icono, titulo, fn) { A[marca] = fn; NOMBRE[marca] = [icono, titulo]; }
  function H() { return window.WaveLeccionBanco && WaveLeccionBanco._h; }
  function T() { var h = H(); return h && h.nat && h.nat.tec; }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function fire(el) { el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true })); }
  function setVal(el, v) { if (!el) return; el.value = v; fire(el); }
  function sonar(n) { try { if (window.WaveJuego) WaveJuego.sonar(n); } catch (_) {} }
  function mk(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function enun(blk) { return blk.querySelector('.mt-preg-c > p, .mt-preg-c > .mt-hueco-p'); }
  function despues(blk, el) { var p = enun(blk); if (p && p.parentNode) p.parentNode.insertBefore(el, p.nextSibling); else blk.querySelector('.mt-preg-c').appendChild(el); }
  function caja(t) { return mk('div', 'an-caja atc', t ? '<small class="mt-ayuda">' + t + '</small>' : ''); }
  function radios(blk) { return [].slice.call(blk.querySelectorAll('.mt-op input[type=radio]')); }
  function textoOp(r) { return (r.closest('.mt-op') || r.parentNode).textContent.trim(); }
  function ocultarOps(L) { L.forEach(function (r) { var op = r.closest('.mt-op'); if (op) op.classList.add('an-oculto'); }); }
  function norm(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').trim(); }
  function mirar(blk, html, ayuda) { var w = caja(ayuda); var v = mk('div', 'atc-vista', html); w.appendChild(v); despues(blk, w); return w; }
  // tocar en el dibujo (elementos con data-l = letra de la opción)
  function tocarLetra(blk, html, ayuda) { var rs = radios(blk); if (!rs.length) return; var w = mirar(blk, html, ayuda); ocultarOps(rs);
    w.addEventListener('click', function (e) { var g = e.target.closest('[data-l]'); if (!g) return; var l = norm(g.getAttribute('data-l')), r = rs.filter(function (x) { return norm(textoOp(x)) === l; })[0]; if (!r) return; r.checked = true; fire(r); [].forEach.call(w.querySelectorAll('[data-l]'), function (x) { x.classList.toggle('nat-sel', x === g); }); sonar('bien'); }); }

  // ---------- mecanismos y motores ----------
  reg('mecanismo', '⚙️', 'Reconocé el mecanismo', function (blk, arg) { var t = T(), k = norm(arg); if (!t || ['biela', 'ciguenal', 'leva', 'cremallera'].indexOf(k) < 0) return; mirar(blk, t.anim(function (a) { return t.mecDibujo(k, a); }, 40), 'Miralo y tocá Mover.'); });
  function tren(t, L, ang) { var N = H().nat, x = 20, s = '', cx = [], R = L.map(function (n) { return Math.max(18, n * 2); }), cy = 100;
    R.forEach(function (r, i) { x += i ? R[i - 1] + r + 5 : r + 8; cx.push(x); }); var w = x + R[R.length - 1] + 20, a = ang || 0;
    L.forEach(function (n, i) { var g = a * (L[0] / n) * (i % 2 ? -1 : 1); s += t.engranaje(cx[i], cy, R[i], g + (i % 2 ? 180 / Math.max(8, Math.round(R[i] / 4.2)) : 0), ['#FFE082', '#90CAF9', '#A5D6A7', '#FFAB91'][i]); s += N.tx(cx[i], i % 2 ? 196 : 176, String.fromCharCode(65 + i) + ': ' + n + ' dientes', { a: 'middle', s: 12, w: 800 }); });
    s += t.giro(cx[0], cy, R[0] + 10, true); return N.S(Math.max(340, w), 206, s); }
  reg('engranajes', '⚙️', 'Predecí el giro', function (blk, arg) { var t = T(), L = String(arg || '').split(',').map(Number).filter(function (n) { return n >= 6 && n <= 40; }); if (!t || L.length < 2 || L.length > 4) return; var w = mirar(blk, tren(t, L, 0), 'La flecha muestra cómo gira A. Respondé y después probalo.');
    var b = mk('p', '', '<button type="button" class="tec-mover atc-probar" disabled>▶ Probar</button>'); w.appendChild(b); var btn = b.firstChild, on = false;
    blk.addEventListener('input', function () { btn.disabled = false; }); blk.addEventListener('change', function () { btn.disabled = false; });
    btn.addEventListener('click', function () { if (on) return; on = true; var t0 = null; function paso(ts) { if (!w.isConnected) return; if (t0 == null) t0 = ts; var a = (ts - t0) * .09; w.querySelector('.atc-vista').innerHTML = tren(t, L, a); if (a < 360) requestAnimationFrame(paso); else on = false; } requestAnimationFrame(paso); }); });
  reg('pieza', '🔧', 'Tocá la pieza', function (blk, arg) { var t = T(), q = String(arg || '').split(',').map(norm), k = q.shift(); if (!t || !t.ART[k] || q.length !== 4 || q.some(function (x) { return !t.FUN[x]; })) return; tocarLetra(blk, t.artefacto(k, null, { puntos: q, letras: ['A', 'B', 'C', 'D'] }), 'Tocá la letra en el dibujo.'); });
  reg('torno', '🪣', 'Calculá el esfuerzo', function (blk, arg) { var t = T(), n = +arg; if (!t || !(n >= 5 && n <= 30)) return; mirar(blk, t.torno(0, n).replace(/<text[^>]*>(fuerza en la mano|como [^<]*)<\/text>/g, ''), 'Mirá cuánto miden el eje y la manivela.'); });
  reg('fuente_motor', '💨', '¿Qué lo mueve?', function (blk, arg) { var t = T(), s = t && t.fuente(norm(arg), 30); if (!s) return; mirar(blk, t.anim(function (a) { return t.fuente(norm(arg), a); }, 30), 'Miralo y tocá Mover.'); });
  reg('tiempo_motor', '🔥', 'El tiempo del motor', function (blk, arg) { var t = T(), k = +arg - 1; if (!t || !(k >= 0 && k <= 3)) return; mirar(blk, t.cilindro(k, true), 'Mirá el pistón, las válvulas y la flecha.'); });

  // ---------- materiales y estructuras ----------
  reg('armazon', '📐', 'Tocá el armazón', function (blk, arg) { var t = T(), L = String(arg || '').split(',').map(norm); if (!t || L.length < 2 || L.length > 4 || L.some(function (x) { return ['cuadrado', 'diagonal', 'triangulo'].indexOf(x) < 0; })) return; var N = H().nat;
    tocarLetra(blk, '<div class="atc-marcos">' + L.map(function (k, i) { var l = String.fromCharCode(65 + i); return '<button type="button" data-l="' + l + '">' + N.S(160, 170, '<g transform="translate(0 -30)">' + t.suelo().replace('width="340"', 'width="140"') + t.marco(k, 0, 28, 104) + '</g>') + '<b>' + l + '</b></button>'; }).join('') + '</div>', 'Las uniones pueden girar. Tocá un armazón.'); });
  reg('conformado', '🛠️', '¿Qué operación es?', function (blk, arg) { var t = T(), k = norm(arg); if (!t || !t.formar(k)) return; var f = function (a) { return t.formar(k, a).replace(/<text[^>]*>[^<]*<\/text>/g, ''); }; mirar(blk, t.anim(f, k === 'tejer' ? 700 : 110), 'Miralo y tocá Mover.'); });
  reg('vuelco', '⚖️', '¿Vuelve o se cae?', function (blk, arg) { var t = T(), q = String(arg || '').split(',').map(Number); if (!t || q.length !== 3 || q.some(function (x) { return !(x > 0); })) return; mirar(blk, t.inclinada(q[0], q[1], q[2], true), 'El punto rojo es el centro de gravedad. La soltamos así.'); });
  reg('puente_papel', '🌉', 'El puente de papel', function (blk, arg) { var t = T(), k = +arg; if (!t || !(k >= 0 && k <= 2)) return; mirar(blk, t.puente(k, 0), 'Mirá la forma de la hoja.'); });

  // ---------- procesos y producción ----------
  reg('red_tareas', '🕸️', 'Leé la red de tareas', function (blk, arg) { var t = T(), q = String(arg || '').split(',').map(Number); if (!t || q.length !== 4 || q.some(function (x) { return !(x >= 1); })) return; mirar(blk, t.red({ A: q[0], B: q[1], C: q[2], D: q[3] }), 'B y C esperan a A. D espera a B y a C.'); });
  reg('linea', '🏭', 'La línea de producción', function (blk, arg) { var t = T(), L = String(arg || '').split(',').map(Number); if (!t || L.length < 2 || L.length > 4 || L.some(function (x) { return !(x > 0); })) return; tocarLetra(blk, t.lineaProd(L, true), 'Tocá un puesto en el dibujo.'); });
  reg('simbolo_proceso', '🔣', 'Reconocé el símbolo', function (blk, arg) { var t = T(), k = norm(arg); if (!t || 'otida'.indexOf(k) < 0 || k.length !== 1) return; mirar(blk, t.simbolo(k).replace('<svg ', '<svg style="max-width:150px" '), 'Símbolo de un diagrama de proceso.'); });
  reg('planta', '🏗️', '¿Cómo está organizada?', function (blk, arg) { var t = T(), k = norm(arg); if (!t || ['proyecto', 'intermitente', 'lotes', 'linea', 'continua'].indexOf(k) < 0) return; mirar(blk, t.planta(k, 1), 'Mirá cómo se mueven las cosas.'); });
  reg('gantt', '📊', 'Leé el diagrama de tiempo', function (blk, arg) { var t = T(), L = String(arg || '').split('|').map(function (x) { var q = x.split(','); return [esc(String(q[0] || '').trim()), +q[1], +q[2]]; }); if (!t || L.length < 2 || L.length > 6 || L.some(function (q) { return !q[0] || !(q[1] >= 0) || !(q[2] > 0); })) return; var tot = Math.max.apply(null, L.map(function (q) { return q[1] + q[2]; })) + 1; mirar(blk, t.gantt(L, tot), 'Cada barra muestra cuándo se hace la tarea.'); });
  reg('bloques_proceso', '🔲', 'Leé el diagrama de bloques', function (blk, arg) { var t = T(), q = String(arg || '').split('>'); if (!t || q.length !== 2) return; var a = q[0].split('|'), nom = esc(a.shift().trim()); function lado(L) { return L.filter(Boolean).map(function (x) { var i = x.indexOf(':'); return [x.slice(0, i).trim(), esc(x.slice(i + 1).trim())]; }).filter(function (x) { return 'mei'.indexOf(x[0]) >= 0 && x[0].length === 1; }).slice(0, 3); }
    var E = lado(a), Sa = lado(q[1].split('|')); if (!nom || !E.length || !Sa.length) return; mirar(blk, t.bloque(nom, E, Sa, 9, true).replace(/stroke="#(6D4C41|E65100|1565C0)"/g, 'stroke="#253638"').replace(/ stroke-dasharray="[^"]*"/g, '').replace(/fill="#(6D4C41|E65100|1565C0)"/g, 'fill="#253638"'), 'Izquierda: lo que entra. Derecha: lo que sale.'); });

  // ---------- dibujo técnico ----------
  function filas(t) { var L = String(t || '').trim().split('/'); return L.length >= 1 && L.length <= 3 && L.every(function (f) { return /^[0-3]{1,3}$/.test(f); }) && /[1-3]/.test(t) ? L : null; }
  reg('vistas', '📐', 'Elegí la vista', function (blk, arg) { var t = T(), q = String(arg || '').split(','), P = filas(q[0]), v = norm(q[1]), letra = String(q[2] || 'A').trim().toUpperCase(), k = 'ABC'.indexOf(letra); if (!t || !P || ['frente', 'superior', 'lateral'].indexOf(v) < 0 || k < 0) return; var N = H().nat, L = t.preguntaVista(P, v); if (L.length < 3) return;
    // orden estable (no cambia al volver a dibujar): las dos incorrectas se ordenan por su forma y la correcta va en la letra pedida
    var malas = L.slice(1).sort(function (a, b) { return JSON.stringify(a) < JSON.stringify(b) ? -1 : 1; }); var o = malas.slice(0, 2); o.splice(k, 0, L[0]);
    tocarLetra(blk, t.iso(P, { flechas: 1 }) + '<div class="atc-marcos">' + o.map(function (G, i) { var l = 'ABC'.charAt(i); return '<button type="button" data-l="' + l + '">' + t.soloVista(G) + '<b>' + l + '</b></button>'; }).join('') + '</div>', 'Tocá el dibujo que corresponde.'); });
  reg('pieza_cubos', '🧊', 'Mirá la pieza', function (blk, arg) { var t = T(), P = filas(arg); if (!t || !P) return; mirar(blk, t.iso(P), 'Pieza armada con cubos iguales.'); });

  // ---------- control ----------
  function sinRespuesta(h) { return h.replace(/#A33F1D/g, '#546E7A').replace(/#FFAB91|#C62828|#A5D6A7|#FFF176/g, '#ECEFF1').replace(/>estufa (ENCENDIDA|apagada)</, '>estufa ¿?<').replace(/ [▲—]</g, '<').replace(/<path d="M268,46 l0,-0[^>]*>/, ''); }
  reg('lazo', '🔁', 'Mirá el sistema de control', function (blk, arg) { var t = T(), v = norm(arg); if (!t || ['abierto', 'cerrado'].indexOf(v) < 0) return; mirar(blk, v === 'cerrado' ? t.lazo(true).replace('realimentación: la medición vuelve', '') : t.lazo(false), 'Seguí las flechas.'); });
  reg('senal', '📈', 'Mirá la señal', function (blk, arg) { var t = T(), v = norm(arg); if (!t || ['discreta', 'analogica'].indexOf(v) < 0) return; mirar(blk, t.senal(v === 'analogica', true), 'Fijate cómo cambia con el tiempo.'); });
  reg('rele', '🧲', 'Mirá el relé', function (blk, arg) { var t = T(), v = norm(arg); if (!t || ['cerrada', 'abierta'].indexOf(v) < 0) return; mirar(blk, sinRespuesta(t.rele(v === 'cerrada', true)), 'La llave es la de la izquierda.'); });
  reg('termostato', '🌡️', 'Mirá el control de temperatura', function (blk, arg) { var t = T(), q = String(arg || '').split(',').map(Number); if (!t || q.length !== 2 || !(q[0] >= 0 && q[0] <= 32 && q[1] >= 5 && q[1] <= 30)) return; mirar(blk, sinRespuesta(t.termo(q[0], q[1])), 'La estufa se enciende si la temperatura es menor que el límite.'); });
  reg('tarjeta', '🎟️', 'Leé la tarjeta perforada', function (blk, arg) { var t = T(), c = parseInt(arg, 10); if (!t || !(c >= 1 && c <= 6)) return; mirar(blk, sinRespuesta(t.tarjeta(c - 1)), 'Agujero oscuro = se mueve esa pieza.'); });
  reg('brazo_robot', '🦾', 'Mirá el brazo robot', function (blk, arg) { var t = T(), n = parseInt(arg, 10); if (!t || !(n >= 2 && n <= 4)) return; mirar(blk, H().nat.tec.anim(function (a) { return t.brazo(n, a, 1); }, 30), 'Cada punto rojo es una articulación que se mueve sola.'); });

  // ---------- electrónica y robots ----------
  reg('protoboard', '🔌', '¿Están conectados?', function (blk, arg) { var t = T(), q = String(arg || '').split(',').map(norm); if (!t || q.length !== 2 || q.some(function (x) { return !/^[a-j]([1-9]|10)$/.test(x); })) return; mirar(blk, t.proto(q), 'Mirá los dos puntos de color.'); });
  reg('serie_led', '💡', 'Mirá el circuito', function (blk, arg) { var t = T(), v = norm(arg); if (!t || ['cerrado', 'abierto'].indexOf(v) < 0) return; mirar(blk, t.serie({ cerrado: v === 'cerrado', mudo: 1, apagado: 1 }), 'Seguí el camino desde las pilas.'); });
  reg('puente_h', '🔀', 'Leé el puente H', function (blk, arg) { var t = T(), v = norm(arg); if (!t || ['der', 'izq'].indexOf(v) < 0) return; mirar(blk, t.puenteH(v, 1).replace(/ ✔/g, ''), 'Los interruptores derechos están cerrados.'); });
  reg('servo', '🎚️', 'Leé el ángulo', function (blk, arg) { var t = T(), a = Number(arg); if (!t || [0, 45, 90, 135, 180].indexOf(a) < 0) return; mirar(blk, t.servo(a), 'Mirá el brazo del servo.'); });
  reg('ruedas', '🛞', '¿Hacia dónde va?', function (blk, arg) { var t = T(), q = String(arg || '').split(',').map(Number); if (!t || q.length !== 2 || q.some(function (x) { return !(x >= -1 && x <= 1); })) return; mirar(blk, t.ruedas(q[0], q[1]), 'Las flechas muestran cómo gira cada rueda. El frente es hacia arriba.'); });
  reg('seguidor', '〰️', 'El seguidor de línea', function (blk, arg) { var t = T(), q = String(arg || '').split(',').map(Number); if (!t || q.length !== 2 || (q[0] && q[1])) return; mirar(blk, t.linea(!!q[0], !!q[1]), 'Mirá qué ve cada sensor.'); });

  // armar un circuito en serie: se tocan dos bornes para poner un cable; "Probar" revisa que quede UN solo camino
  reg('armar_circuito', '🔋', 'Armá el circuito', function (blk, arg) { var inp = blk.querySelector('input.mt-txt'); if (!inp) return; var conP = norm(arg) === 'pulsador';
    var P = [{ id: 'pila', n: 'pilas', e: '🔋', b: ['+', '−'] }, { id: 'res', n: 'resistencia', e: '〰️', b: ['a', 'b'] }, { id: 'led', n: 'LED', e: '💡', b: ['+', '−'] }]; if (conP) P.splice(1, 0, { id: 'pul', n: 'pulsador', e: '🔘', b: ['a', 'b'] });
    var cab = [], sel = null; (inp.closest('.nu-fila') || inp).classList.add('an-oculto'); var w = caja('Para poner un cable, tocá un borne y después otro. Tiene que quedar un solo camino. El LED tiene polaridad: su + va hacia el + de las pilas.'); despues(blk, w); var z = mk('div', 'atc-circ'); w.appendChild(z);
    var POS = conP ? { pila: [60, 130], pul: [180, 44], res: [300, 130], led: [180, 214] } : { pila: [60, 130], res: [180, 44], led: [300, 130] };
    function pos(k) { var q = k.split(':'), p = POS[q[0]], vert = q[0] === 'pila' || (conP ? q[0] === 'res' : q[0] === 'led'), i = +q[1]; return vert ? [p[0], p[1] + (i ? 40 : -40)] : [p[0] + (i ? 46 : -46) * (conP && q[0] === 'led' ? -1 : 1), p[1]]; }
    function pintar(msg, ok) { var s = ''; cab.forEach(function (c, i) { var a = pos(c[0]), b = pos(c[1]); s += '<g data-x="' + i + '"><line x1="' + a[0] + '" y1="' + a[1] + '" x2="' + b[0] + '" y2="' + b[1] + '" stroke="#C2552E" stroke-width="5" stroke-linecap="round"/></g>'; });
      P.forEach(function (c) { var p = POS[c.id]; s += '<rect x="' + (p[0] - 34) + '" y="' + (p[1] - 24) + '" width="68" height="48" rx="9" fill="' + (ok && c.id === 'led' ? '#FFF176' : '#E0F2F1') + '" stroke="#253638" stroke-width="2"/><text x="' + p[0] + '" y="' + (p[1] - 1) + '" text-anchor="middle" font-size="18">' + c.e + '</text><text x="' + p[0] + '" y="' + (p[1] + 17) + '" text-anchor="middle" font-size="11" font-weight="800">' + c.n + '</text>';
        c.b.forEach(function (n, i) { var k = c.id + ':' + i, q = pos(k); s += '<g data-b="' + k + '" data-toca="1" style="cursor:pointer"><circle cx="' + q[0] + '" cy="' + q[1] + '" r="13" fill="' + (sel === k ? '#FFCA28' : '#fff') + '" stroke="#087E83" stroke-width="3"/><text x="' + q[0] + '" y="' + (q[1] + 4) + '" text-anchor="middle" font-size="13" font-weight="900">' + (n === 'a' || n === 'b' ? '' : n) + '</text></g>'; }); });
      z.innerHTML = '<svg viewBox="0 0 360 260" style="width:100%;max-width:440px;touch-action:manipulation">' + s + '</svg><p class="atc-bots"><button type="button" class="an-btn" data-a="probar">▶ Probar</button> <button type="button" class="an-btn" data-a="borrar">↺ Sacar los cables</button></p>' + (msg ? '<p class="atc-msg">' + msg + '</p>' : ''); }
    function revisar() { var n = {}; cab.forEach(function (c) { (n[c[0]] = n[c[0]] || []).push(c[1]); (n[c[1]] = n[c[1]] || []).push(c[0]); });
      var todos = []; P.forEach(function (c) { todos.push(c.id + ':0', c.id + ':1'); }); if (cab.length < P.length || todos.some(function (k) { return !n[k]; })) return [false, 'Quedó algún borne sin cable: el camino está abierto.']; if (todos.some(function (k) { return n[k].length !== 1; })) return [false, 'Hay un borne con dos cables. Tiene que ser un solo camino.'];
      // recorrido desde el + de las pilas, atravesando cada pieza
      var k = 'pila:0', visto = {}, entraLed = null, pasos = 0; while (pasos++ < 10) { var d = n[k][0], q = d.split(':'); if (q[0] === 'pila') break; if (visto[q[0]]) break; visto[q[0]] = 1; if (q[0] === 'led') entraLed = q[1]; k = q[0] + ':' + (1 - +q[1]); }
      var cuantos = Object.keys(visto).length; if (cuantos !== P.length - 1 || n[k][0] !== 'pila:1') return [false, n[k][0] === 'pila:1' ? 'La corriente puede volver a las pilas sin pasar por todas las piezas.' : 'Ese camino no vuelve al otro borne de las pilas.']; if (entraLed !== '0') return [false, 'El camino está completo, pero el LED quedó al revés.']; return [true, '¡El LED enciende!']; }
    z.addEventListener('click', function (e) { var b = e.target.closest('[data-b]'), a = e.target.closest('[data-a]'), x = e.target.closest('[data-x]');
      if (b) { var k = b.getAttribute('data-b'); if (!sel) sel = k; else if (sel === k) sel = null; else if (sel.split(':')[0] === k.split(':')[0]) sel = k; else { cab.push([sel, k]); sel = null; sonar('click'); } setVal(inp, ''); pintar(); }
      else if (x) { cab.splice(+x.getAttribute('data-x'), 1); setVal(inp, ''); pintar('Sacaste un cable.'); }
      else if (a) { if (a.getAttribute('data-a') === 'borrar') { cab = []; sel = null; setVal(inp, ''); pintar(); } else { var r = revisar(); setVal(inp, r[0] ? 'enciende' : 'no enciende'); sonar(r[0] ? 'bien' : 'click'); pintar(r[1], r[0]); } } });
    pintar(); });

  // robot en la grilla: el alumno arma el programa
  reg('robot_grilla', '🤖', 'Programá el robot', function (blk, arg) { var inp = blk.querySelector('input.mt-txt'), q = String(arg || '').split('|'); if (!inp || q.length < 2) return; var ini = q[0].split(','), meta = q[1].split(',').map(Number), R = ['N', 'E', 'S', 'O'], r0 = R.indexOf(String(ini[2] || '').trim().toUpperCase()), muros = String(q[2] || '').split(';').filter(Boolean).map(function (x) { return x.split(',').map(Number).join(','); });
    var x0 = +ini[0], y0 = +ini[1]; function dentro(x, y) { return x >= 0 && x < 5 && y >= 0 && y < 4; } if (r0 < 0 || !dentro(x0, y0) || !dentro(meta[0], meta[1])) return;
    var prog = [], corre = false, TXT = { A: '⬆️ avanzar', I: '↺ girar a la izquierda', D: '↻ girar a la derecha' }; (inp.closest('.nu-fila') || inp).classList.add('an-oculto'); var w = caja('Tocá las órdenes para armar el programa y llevá al robot hasta la bandera. Después tocá Probar.'); despues(blk, w); var z = mk('div', 'atc-circ'); w.appendChild(z);
    function pintar(x, y, r, paso, msg) { var s = ''; for (var j = 0; j < 4; j++) for (var i = 0; i < 5; i++) s += '<rect x="' + (i * 60 + 2) + '" y="' + (j * 60 + 2) + '" width="58" height="58" rx="6" fill="' + (muros.indexOf(i + ',' + j) >= 0 ? '#8D6E63' : '#F1F8F7') + '" stroke="#9dbdb9" stroke-width="2"/>';
      s += '<text x="' + (meta[0] * 60 + 31) + '" y="' + (meta[1] * 60 + 44) + '" text-anchor="middle" font-size="34">🏁</text><g transform="translate(' + (x * 60 + 31) + ' ' + (y * 60 + 31) + ') rotate(' + r * 90 + ')"><circle r="21" fill="#FFCA28" stroke="#253638" stroke-width="2.5"/><path d="M-10,2 L0,-14 L10,2 Z" fill="#253638"/><circle cx="-7" cy="9" r="3.5" fill="#253638"/><circle cx="7" cy="9" r="3.5" fill="#253638"/></g>';
      z.innerHTML = '<svg viewBox="0 0 302 242" style="width:100%;max-width:360px">' + s + '</svg><p class="atc-bots">' + ['A', 'I', 'D'].map(function (k) { return '<button type="button" class="an-btn" data-c="' + k + '" data-toca="1">' + TXT[k] + '</button>'; }).join(' ') + '</p><ol class="atc-prog">' + prog.map(function (k, i) { return '<li' + (i === paso ? ' class="on"' : '') + '>' + TXT[k] + '</li>'; }).join('') + '</ol><p class="atc-bots"><button type="button" class="an-btn" data-a="probar"' + (prog.length ? '' : ' disabled') + '>▶ Probar</button> <button type="button" class="an-btn" data-a="atras">⌫ Borrar la última</button> <button type="button" class="an-btn" data-a="borrar">↺ Empezar de nuevo</button></p>' + (msg ? '<p class="atc-msg">' + msg + '</p>' : ''); }
    function probar() { corre = true; var x = x0, y = y0, r = r0, i = 0; function fin(ok, msg) { corre = false; setVal(inp, ok ? 'llego' : 'no llego'); sonar(ok ? 'bien' : 'click'); pintar(x, y, r, -1, msg); }
      function paso() { if (!w.isConnected) return; if (i >= prog.length) return fin(x === meta[0] && y === meta[1], x === meta[0] && y === meta[1] ? '¡Llegó a la bandera!' : 'El programa terminó antes de la bandera.'); var k = prog[i]; if (k === 'I') r = (r + 3) % 4; else if (k === 'D') r = (r + 1) % 4; else { var nx = x + [0, 1, 0, -1][r], ny = y + [-1, 0, 1, 0][r]; if (!dentro(nx, ny) || muros.indexOf(nx + ',' + ny) >= 0) { pintar(x, y, r, i); return fin(false, 'En la orden ' + (i + 1) + ' chocó. Revisá esa parte.'); } x = nx; y = ny; } pintar(x, y, r, i); i++; setTimeout(paso, 380); } paso(); }
    z.addEventListener('click', function (e) { if (corre) return; var c = e.target.closest('[data-c]'), a = e.target.closest('[data-a]'); if (c) { if (prog.length < 20) prog.push(c.getAttribute('data-c')); setVal(inp, ''); pintar(x0, y0, r0, -1); } else if (a) { var k = a.getAttribute('data-a'); if (k === 'probar') { if (prog.length) probar(); return; } if (k === 'atras') prog.pop(); else prog = []; setVal(inp, ''); pintar(x0, y0, r0, -1); } });
    pintar(x0, y0, r0, -1); });
  reg('ultrasonido', '📡', 'Calculá la distancia', function (blk, arg) { var t = T(), d = Number(arg); if (!t || !(d > 0 && d <= 400)) return; mirar(blk, t.ultra(d, 2), 'El sonido va hasta el objeto y vuelve.'); });

  // ---------- programación ----------
  function lineas(arg) { return String(arg || '').replace(/\{\{/g, '[').replace(/\}\}/g, ']').split('~').filter(function (l) { return l.trim(); }).map(function (l) { var n = /^\.*/.exec(l.replace(/^\s+/, ''))[0].length; return new Array(n + 1).join('    ') + l.replace(/^\s*\.*/, ''); }); }
  reg('codigo', '💻', 'Leé el código', function (blk, arg) { var t = T(), L = lineas(arg); if (!t || !L.length) return; mirar(blk, t.codigo(L, -1), 'Seguí el programa línea por línea.'); });
  reg('error_codigo', '🐞', 'Encontrá el error', function (blk, arg) { var L = lineas(arg); if (L.length < 2 || L.length > 6) return; tocarLetra(blk, '<div class="atc-cod">' + L.map(function (l, i) { var x = 'ABCDEF'.charAt(i); return '<button type="button" data-l="' + x + '"><b>' + x + '</b><code>' + esc(l) + '</code></button>'; }).join('') + '</div>', 'Tocá la línea que tiene el error.'); });
  reg('ordenar_codigo', '🧩', 'Ordená el programa', function (blk, arg) { var inp = blk.querySelector('input.mt-txt'), L = lineas(arg); if (!inp || L.length < 3 || L.length > 8) return; (inp.closest('.nu-fila') || inp).classList.add('an-oculto'); var w = caja('Tocá las líneas en orden. Para sacar una, tocala en tu programa.'); despues(blk, w); var z = mk('div', 'atc-circ'); w.appendChild(z);
    // mezcla estable: orden alfabético invertido; si queda igual al correcto, se rota
    var orden = L.map(function (_, i) { return i; }).sort(function (a, b) { return L[a].trim() < L[b].trim() ? 1 : -1; }); if (orden.every(function (v, i) { return v === i; })) orden.push(orden.shift()); var puestas = [];
    function btn(i, a) { return '<button type="button" ' + a + '="' + i + '" data-toca="1"><code>' + esc(L[i]) + '</code></button>'; }
    function pintar() { z.innerHTML = '<div class="atc-cod">' + orden.filter(function (i) { return puestas.indexOf(i) < 0; }).map(function (i) { return btn(i, 'data-p'); }).join('') + '</div><p class="atc-msg">Tu programa:</p><div class="atc-cod mio">' + (puestas.length ? puestas.map(function (i) { return btn(i, 'data-s'); }).join('') : '<em>todavía vacío</em>') + '</div>'; }
    z.addEventListener('click', function (e) { var a = e.target.closest('[data-p]'), b = e.target.closest('[data-s]'); if (a) puestas.push(+a.getAttribute('data-p')); else if (b) puestas.splice(puestas.indexOf(+b.getAttribute('data-s')), 1); else return; pintar(); var lleno = puestas.length === L.length; setVal(inp, lleno ? (puestas.every(function (v, i) { return L[v] === L[i]; }) ? 'ordenado' : 'desordenado') : ''); sonar('click'); }); pintar(); });
  reg('casillas', '🔢', 'Mirá la lista', function (blk, arg) { var t = T(), V = String(arg || '').split(',').map(function (x) { return x.trim(); }).filter(Boolean); if (!t || V.length < 2 || V.length > 9) return; mirar(blk, t.cajitas(V.map(esc)), 'Cada valor tiene una posición.'); });
  reg('grafico_barras', '📊', 'Leé el gráfico', function (blk, arg) { var t = T(), q = String(arg || '').split(',').map(function (x) { return x.trim(); }), ver = norm(q[q.length - 1]) === 'valores'; if (ver) q.pop(); var D = q.map(function (x) { var i = x.indexOf('='); return [esc(x.slice(0, i)), Number(x.slice(i + 1))]; }); if (!t || D.length < 2 || D.length > 7 || D.some(function (d) { return !d[0] || !(d[1] >= 0); }) || !D.some(function (d) { return d[1] > 0; })) return;
    var max = Math.max.apply(null, D.map(function (d) { return d[1]; })), N = H().nat, w = 300 / D.length, sv = ''; for (var k = 0; k <= 4; k++) { var val = max * k / 4; if (val === Math.round(val)) sv += N.ln(40, 170 - 130 * k / 4, 346, 170 - 130 * k / 4, '#CFD8DC', 1) + N.tx(34, 174 - 130 * k / 4, val, { a: 'end', s: 10, w: 700 }); }
    var barras = t.barras(D.map(function (d) { return d[0]; }), D.map(function (d) { return d[1]; }), !ver); mirar(blk, barras.replace('<line', sv + '<line'), 'Compará la altura de las barras.'); });

  // ---------- información y seguridad ----------
  reg('morse', '📻', 'Decodificá', function (blk, arg) { var t = T(), w = String(arg || '').trim().toUpperCase(); if (!t || !w || w.length > 8 || !w.split('').every(function (l) { return t.MORSE[l]; })) return; mirar(blk, t.palabraMorse(w) + t.tablaMorse(), 'La barra separa las letras.'); });
  reg('binario', '0️⃣', 'Leé los bits', function (blk, arg) { var t = T(), n = Number(arg); if (!t || !(n >= 0 && n <= 255 && n === Math.floor(n))) return; mirar(blk, t.bits(n, true), 'Cada lugar vale lo que dice arriba.'); });
  reg('armar_bits', '💾', 'Formá el número', function (blk, arg) { var t = T(), inp = blk.querySelector('input.mt-txt'), meta = Number(arg); if (!t || !inp || !(meta > 0 && meta <= 255)) return; var n = 0; (inp.closest('.nu-fila') || inp).classList.add('an-oculto'); var w = caja('Prendé y apagá los bits hasta formar el número.'); despues(blk, w); var z = mk('div', 'atc-circ'); w.appendChild(z);
    function pintar() { z.innerHTML = t.bits(n, true) + '<p class="atc-bots">' + [128, 64, 32, 16, 8, 4, 2, 1].map(function (v) { return '<button type="button" class="an-btn' + (n & v ? ' on' : '') + '" data-v="' + v + '" data-toca="1">' + v + ': ' + (n & v ? '1' : '0') + '</button>'; }).join('') + '</p>'; }
    z.addEventListener('click', function (e) { var b = e.target.closest('[data-v]'); if (!b) return; n ^= +b.getAttribute('data-v'); pintar(); setVal(inp, n ? String(n) : ''); sonar('click'); }); pintar(); });
  reg('cesar', '🔐', 'Cifrado por corrimiento', function (blk, arg) { var t = T(), k = Number(arg); if (!t || !(k >= 1 && k <= 25 && k === Math.floor(k))) return; mirar(blk, t.cinta(k), 'Arriba la letra normal, abajo la cifrada. (Sin Ñ.)'); });
  reg('pixeles', '🟦', 'La imagen de píxeles', function (blk, arg) { var t = T(), F = String(arg || '').trim().split('/'); if (!t || F.length > 12 || F.some(function (f) { return !/^[01]{2,12}$/.test(f) || f.length !== F[0].length; })) return; mirar(blk, t.pixeles(F, F[0].length > 8 ? 20 : 28), 'Cada cuadradito es un píxel.'); });
  reg('riesgo', '🛡️', 'La matriz de riesgo', function (blk, arg) { var t = T(), q = String(arg || '').split(',').map(Number); if (!t || q.length !== 2 || q.some(function (x) { return !(x >= 1 && x <= 3); })) return; mirar(blk, t.riesgo(q), 'La estrella marca el riesgo.'); });
  // mensaje engañoso inventado: cada parte se puede marcar; hay partes normales mezcladas
  reg('engano', '🕵️', 'Detectá el engaño', function (blk, arg) { var t = T(), k = norm(arg), q = t && t.MSJ[k], inp = blk.querySelector('input.mt-txt'); if (!q || !inp) return; var normales = k === 'viral' ? ['Duración: 40 segundos.', 'Tiene música de fondo.'] : ['Hola:', 'Saludos.'], partes = [[q[0], 1, q[4][0]], [normales[0], 0], [q[1], 1, q[4][1]], [q[2], 1, q[4][2]], [q[3], 1, q[4][3]], [normales[1], 0]], marc = []; (inp.closest('.nu-fila') || inp).classList.add('an-oculto'); var w = caja('Mensaje inventado. Marcá todas las partes que son señales de alerta (y solo esas). Después tocá Revisar.'); despues(blk, w); var z = mk('div', 'atc-circ'); w.appendChild(z);
    function pintar(rev) { var bien = 0, mal = 0; partes.forEach(function (x, i) { if (marc[i]) { if (x[1]) bien++; else mal++; } }); z.innerHTML = '<div class="atc-msj">' + partes.map(function (x, i) { return '<button type="button" data-i="' + i + '" data-toca="1" aria-pressed="' + !!marc[i] + '" class="' + (marc[i] ? 'on' : '') + '">' + (marc[i] ? '🚩 ' : '') + esc(x[0]) + (rev === 'ok' && x[1] ? '<small>' + esc(x[2]) + '</small>' : '') + '</button>'; }).join('') + '</div><p class="atc-bots"><button type="button" class="an-btn" data-a="rev">🔎 Revisar</button></p>' + (rev ? '<p class="atc-msg">' + (rev === 'ok' ? '¡Detectaste todas las señales! ' + (k === 'viral' ? 'Antes de compartir: frenar y verificar.' : 'Ante algo así: no tocar el enlace, no responder y avisar.') : mal ? 'Marcaste una parte que sola no es una señal. Revisá.' : 'Encontraste ' + bien + ' de 4. Mirá quién lo manda, qué promete o amenaza, el apuro y qué pide.') + '</p>' : ''); }
    z.addEventListener('click', function (e) { var b = e.target.closest('[data-i]'), a = e.target.closest('[data-a]'); if (b) { var i = +b.getAttribute('data-i'); marc[i] = !marc[i]; setVal(inp, ''); pintar(); } else if (a) { var ok = partes.every(function (x, i) { return !!marc[i] === !!x[1]; }); setVal(inp, ok ? 'detectado' : 'no detectado'); sonar(ok ? 'bien' : 'click'); pintar(ok ? 'ok' : 'no'); } }); pintar(); });

  // ---------- inteligencia artificial y economía digital ----------
  reg('matriz_modelo', '🧮', 'Aciertos y errores', function (blk, arg) { var t = T(), q = String(arg || '').split(',').map(Number); if (!t || q.length !== 4 || q.some(function (x) { return !(x >= 0 && x === Math.floor(x)); })) return; var w = mirar(blk, t.matriz(q[0], q[1], q[2], q[3]).replace(/ class="(ok|mal)"/g, ''), 'Filas: lo que era. Columnas: lo que dijo el modelo.'); });
  reg('embudo', '🔻', 'Leé el embudo', function (blk, arg) { var t = T(), V = String(arg || '').split(',').map(Number); if (!t || V.length < 2 || V.length > 4 || V.some(function (x, i) { return !(x >= 0) || (i && x > V[i - 1]); }) || !V[0]) return; var nom = V.length === 3 ? ['vieron', 'entraron', 'compraron'] : V.length === 2 ? ['vieron', 'compraron'] : null; mirar(blk, t.embudo(V, nom), 'Cada etapa muestra cuántas personas llegaron.'); });
  reg('cadena', '⛓️', 'Mirá los bloques', function (blk, arg) { var t = T(), v = norm(arg); if (!t || ['sana', 'cambiada'].indexOf(v) < 0) return; mirar(blk, t.cadena(v === 'cambiada', true), 'Compará cada «anterior» con la huella del bloque de antes.'); });

  // ---------- motor del banco ----------
  var RE = null;
  function re() { return RE || (RE = new RegExp('\\[\\[(' + Object.keys(A).join('|') + ')(?::([^\\]]*))?\\]\\]\\s*', 'g')); }
  function quitar(root) { var tw = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), nn, L = []; while ((nn = tw.nextNode())) if (nn.nodeValue.indexOf('[[') >= 0) L.push(nn); L.forEach(function (x) { x.nodeValue = x.nodeValue.replace(re(), ''); }); }
  function recorrer() {
    [].forEach.call(document.querySelectorAll('.wvp.act .mt-preg:not([data-atc])'), function (blk) { var m = new RegExp(re().source).exec(blk.textContent || ''); if (!m) return; blk.setAttribute('data-atc', '1');
      quitar(blk); var tp = blk.querySelector('.mt-tipo'), nm = NOMBRE[m[1]]; if (tp && nm) tp.innerHTML = '<span aria-hidden="true">' + nm[0] + '</span> ' + esc(nm[1]);
      try { A[m[1]](blk, m[2]); } catch (e) { if (window.console) console.warn('Actividad de Tecnología', m[1], e); } });
  }
  var css = document.createElement('style');
  css.textContent = '.atc-marcos{display:grid;grid-template-columns:1fr 1fr;gap:8px}.atc-marcos button{border:3px solid #E3ECEA;border-radius:14px;background:#fff;font:inherit;font-weight:900;cursor:pointer;padding:6px}.atc-marcos button.nat-sel{border-color:#C2552E;background:#FFF3C4}.atc{text-align:center}.atc-vista svg{width:100%;max-width:440px}.atc-probar:disabled{opacity:.4;cursor:default}.atc-bots{display:flex;gap:6px;flex-wrap:wrap;justify-content:center;margin:6px 0}.atc-msg{font-weight:800}.wvp .atc+*.an-oculto,.wvp input.an-oculto,.wvp .nu-fila.an-oculto{display:none!important}.atc-prog{display:flex;flex-wrap:wrap;gap:4px;justify-content:center;list-style-position:inside;padding:0;margin:4px 0;min-height:1.6em}.atc-prog li{background:#E0F2F1;border-radius:8px;padding:2px 8px;font-weight:700}.atc-prog li.on{background:#FFD54F}.atc-cod{display:flex;flex-direction:column;gap:5px;max-width:440px;margin:0 auto}.atc-cod button{display:flex;gap:10px;align-items:center;text-align:left;background:#1F2D30;color:#E8F5F3;border:3px solid #1F2D30;border-radius:10px;padding:7px 10px;cursor:pointer;font:inherit}.atc-cod code{font:600 13px ui-monospace,Menlo,Consolas,monospace;white-space:pre-wrap}.atc-cod button.nat-sel{border-color:#FFCA28;background:#37474F}.atc-cod.mio{border:2px dashed #9dbdb9;border-radius:12px;padding:6px;min-height:2.4em}.atc-bots .an-btn.on{background:#FFD54F}.atc-msj{display:flex;flex-direction:column;gap:4px;max-width:440px;margin:0 auto;border:2px solid #90A4AE;border-radius:14px;padding:8px;background:#fff}.atc-msj button{text-align:left;border:2px solid transparent;border-radius:8px;background:#F5F7F7;padding:6px 8px;font:inherit;cursor:pointer;overflow-wrap:anywhere}.atc-msj button.on{border-color:#C2552E;background:#FFEBEE}.atc-msj small{display:block;font-weight:800;color:#A33F1D}';
  document.head.appendChild(css);
  var pend = false;
  function prog() { if (pend) return; pend = true; requestAnimationFrame(function () { pend = false; try { recorrer(); } catch (e) {} }); }
  function iniciar() { new MutationObserver(prog).observe(document.body, { childList: true, subtree: true }); prog(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar); else iniciar();
})();
