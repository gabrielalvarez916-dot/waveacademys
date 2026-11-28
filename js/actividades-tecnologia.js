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
     [[puente_papel:1]]           multiple_choice o short_answer · hoja como puente: 0 plana, 1 plegada, 2 en tubos (se ve sin monedas encima) */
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
