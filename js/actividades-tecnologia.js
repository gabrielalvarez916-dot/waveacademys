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
     [[brazo_robot:3]]            brazo con 2 a 4 articulaciones marcadas y botón Mover */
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
  css.textContent = '.atc-marcos{display:grid;grid-template-columns:1fr 1fr;gap:8px}.atc-marcos button{border:3px solid #E3ECEA;border-radius:14px;background:#fff;font:inherit;font-weight:900;cursor:pointer;padding:6px}.atc-marcos button.nat-sel{border-color:#C2552E;background:#FFF3C4}.atc{text-align:center}.atc-vista svg{width:100%;max-width:440px}.atc-probar:disabled{opacity:.4;cursor:default}';
  document.head.appendChild(css);
  var pend = false;
  function prog() { if (pend) return; pend = true; requestAnimationFrame(function () { pend = false; try { recorrer(); } catch (e) {} }); }
  function iniciar() { new MutationObserver(prog).observe(document.body, { childList: true, subtree: true }); prog(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar); else iniciar();
})();
