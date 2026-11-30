/* LECCIÓN INTERACTIVA (reemplaza al PDF dentro del nivel; el PDF queda en Recursos).
   Se arma sola desde el borrador de la lección (lesson_drafts.contenido): cada sección es un tema con
   explicación (bloques) + ejemplo paso a paso con números que cambian + botón de práctica de ese tema; al final, el resumen.
   La "practica" de cada sección (la escribe la máquina de misiones, ver docs/leccion-interactiva.md):
     { vars, calculadas, reglas,            // números al azar (wave-calc.js), opcional
       enunciado, pasos:[..], respuesta: {formula} | {acepta:[..]} | {opciones:[..], correcta},
       unidad, variantes:[{enunciado, pasos, respuesta}] }   // sin números al azar: ejemplos que se van rotando
   La práctica es formativa: se comprueba en el momento y no se guarda nota. */
window.WaveLeccion = (function () {
  'use strict';

  // ---------- ACCESIBILIDAD de la lección (como el visor de PDF): leer en voz alta y modo lectura ----------
  // Modo lectura: tipo de letra (Lexend, Atkinson, OpenDyslexic…), tamaño, espacio entre renglones, palabras y letras. Se guarda en el
  // mismo lugar que el del PDF (wave_modo_lectura), así el alumno lo configura una vez. La voz usa la misma velocidad (wave_voz_vel).
  var FUENTES_L = { normal: ['La de siempre', ''], lexend: ['Lexend', '"Lexend", Verdana, sans-serif', 'https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap'], atkinson: ['Atkinson Hyperlegible', '"Atkinson Hyperlegible", Verdana, sans-serif', 'https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&display=swap'], opendys: ['OpenDyslexic', '"OpenDyslexic", "Comic Sans MS", sans-serif', 'https://cdn.jsdelivr.net/npm/@fontsource/opendyslexic@5/400.css'], arial: ['Arial', 'Arial, Helvetica, sans-serif', ''], verdana: ['Verdana', 'Verdana, Geneva, sans-serif', ''] };
  function accesibilidad(el, main) {
    var LEC = { on: false, f: 'lexend', t: 1.15, i: 1.7, p: 0.15, l: 0 }, voz = { ses: 0, on: false };
    try { var g = JSON.parse(localStorage.getItem('wave_modo_lectura') || 'null'); if (g) { if (g.f && FUENTES_L[g.f]) LEC.f = g.f; LEC.t = Math.min(1.8, Math.max(0.9, (+g.t || 1.25) * 0.92)); LEC.i = +g.i || LEC.i; LEC.p = g.p === 0 ? 0 : (+g.p || LEC.p); LEC.l = +g.l || 0; LEC.on = !!g.leccion; } } catch (e) {}
    function guardar() { try { var g = JSON.parse(localStorage.getItem('wave_modo_lectura') || '{}') || {}; g.f = LEC.f === 'normal' ? g.f : LEC.f; g.t = +(LEC.t / 0.92).toFixed(2); g.i = LEC.i; g.p = LEC.p; g.l = LEC.l; g.leccion = LEC.on; localStorage.setItem('wave_modo_lectura', JSON.stringify(g)); } catch (e) {} }
    function fuente(k) { var f = FUENTES_L[k]; if (!f || !f[2] || document.querySelector('link[data-wfuente="' + k + '"]')) return; var ln = document.createElement('link'); ln.rel = 'stylesheet'; ln.href = f[2]; ln.setAttribute('data-wfuente', k); document.head.appendChild(ln); }
    var panel = document.createElement('div'); panel.className = 'li2-lec-ctl'; panel.hidden = true; panel.setAttribute('role', 'group'); panel.setAttribute('aria-label', 'Ajustes de lectura');
    el.querySelector('.li2-barra').insertAdjacentElement('afterend', panel);
    function aplicar() { var c = el.querySelector('.li2-caja'); c.classList.toggle('li2-lec', LEC.on); c.style.setProperty('--lt', LEC.t + 'rem'); c.style.setProperty('--li', String(LEC.i)); c.style.setProperty('--lp', LEC.p + 'em'); c.style.setProperty('--ll', LEC.l + 'em'); c.style.setProperty('--lf', FUENTES_L[LEC.f][1] || 'inherit'); fuente(LEC.f);
      var b = el.querySelector('[data-acc="lectura"]'); b.setAttribute('aria-pressed', LEC.on ? 'true' : 'false'); b.classList.toggle('on', LEC.on); panel.hidden = !LEC.on;
      panel.innerHTML = '<span>Letra <select data-acc-f="1" aria-label="Tipo de letra">' + Object.keys(FUENTES_L).map(function (k) { return '<option value="' + k + '"' + (k === LEC.f ? ' selected' : '') + '>' + FUENTES_L[k][0] + '</option>'; }).join('') + '</select></span>' +
        '<span>Tamaño <button type="button" data-acc="t-" aria-label="Letra más chica">A−</button><button type="button" data-acc="t+" aria-label="Letra más grande">A+</button></span>' +
        '<span>Renglones <button type="button" data-acc="i-" aria-label="Renglones más juntos">−</button><button type="button" data-acc="i+" aria-label="Renglones más separados">+</button></span>' +
        '<span>Palabras <button type="button" data-acc="p-" aria-label="Palabras más juntas">−</button><button type="button" data-acc="p+" aria-label="Palabras más separadas">+</button></span>' +
        '<span>Letras <button type="button" data-acc="l-" aria-label="Letras más juntas">−</button><button type="button" data-acc="l+" aria-label="Letras más separadas">+</button></span>'; }
    function ajustar(a) { if (a === 't-') LEC.t = Math.max(0.9, +(LEC.t - 0.1).toFixed(2)); else if (a === 't+') LEC.t = Math.min(1.8, +(LEC.t + 0.1).toFixed(2)); else if (a === 'i-') LEC.i = Math.max(1.3, +(LEC.i - 0.2).toFixed(2)); else if (a === 'i+') LEC.i = Math.min(3, +(LEC.i + 0.2).toFixed(2));
      else if (a === 'p-') LEC.p = Math.max(0, +(LEC.p - 0.1).toFixed(2)); else if (a === 'p+') LEC.p = Math.min(1, +(LEC.p + 0.1).toFixed(2)); else if (a === 'l-') LEC.l = Math.max(0, +(LEC.l - 0.03).toFixed(2)); else if (a === 'l+') LEC.l = Math.min(0.3, +(LEC.l + 0.03).toFixed(2)); guardar(); aplicar(); }
    // Voz: lee el título, la explicación y el paso visible del ejemplo (o las tarjetas de "Recordá"), marcando el bloque que está leyendo
    function bloques() { var L = []; [].forEach.call(main.querySelectorAll('.li2-hoja h2, .li2-obj, .li2-exp > *, .li2-rec-c, .li2-rc, .lb-pp-txt'), function (b) { var t = (b.innerText || b.textContent || '').replace(/\s+/g, ' ').trim(); if (t) L.push([b, t]); }); return L; }
    function vozES() { try { var vs = speechSynthesis.getVoices().filter(function (v) { return /^es/i.test(v.lang); }); return vs.filter(function (v) { return /AR|419|US|MX/i.test(v.lang); })[0] || vs[0] || null; } catch (e) { return null; } }
    function botonVoz() { var b = el.querySelector('[data-acc="leer"]'); b.textContent = voz.on ? '⏹ Parar' : '🔊 Leer'; b.setAttribute('aria-pressed', voz.on ? 'true' : 'false'); b.classList.toggle('on', voz.on); }
    function desmarcar() { [].forEach.call(el.querySelectorAll('.li2-leyendo'), function (x) { x.classList.remove('li2-leyendo'); }); }
    function parar() { voz.ses++; voz.on = false; try { speechSynthesis.cancel(); } catch (e) {} desmarcar(); if (el.querySelector('[data-acc="leer"]')) botonVoz(); }
    function leer() { if (!('speechSynthesis' in window)) { alertaSuave('Este navegador no puede leer en voz alta.'); return; } parar(); var L = bloques(), ses = ++voz.ses, k = 0, v = vozES();
      voz.on = true; botonVoz();
      (function decir() { if (ses !== voz.ses) return; desmarcar(); if (k >= L.length) { voz.on = false; botonVoz(); return; } var it = L[k++]; it[0].classList.add('li2-leyendo'); try { it[0].scrollIntoView({ block: 'nearest', behavior: 'smooth' }); } catch (e) {}
        var u = new SpeechSynthesisUtterance(it[1].replace(/\s*_{2,}\s*/g, ' … ').replace(/[·•]/g, ',')); u.lang = (v && v.lang) || 'es-AR'; if (v) u.voice = v; u.rate = velocidad(); u.onend = decir; u.onerror = decir; speechSynthesis.speak(u); })(); }
    var selVel = el.querySelector('[data-acc-vel]'); try { selVel.value = localStorage.getItem('wave_voz_vel') || '1'; if (!selVel.value) selVel.value = '1'; } catch (e) {}
    function velocidad() { return parseFloat(selVel.value) || 1; }
    selVel.addEventListener('change', function () { try { localStorage.setItem('wave_voz_vel', selVel.value); } catch (e) {} });
    function alertaSuave(t) { var n = document.createElement('div'); n.className = 'li2-aviso'; n.textContent = t; el.querySelector('.li2-caja').appendChild(n); setTimeout(function () { n.remove(); }, 3000); }
    el.addEventListener('click', function (e) { var b = e.target.closest('[data-acc]'); if (!b) return; var a = b.getAttribute('data-acc');
      if (a === 'leer') return voz.on ? parar() : leer(); if (a === 'lectura') { LEC.on = !LEC.on; guardar(); return aplicar(); } ajustar(a); });
    el.addEventListener('change', function (e) { var s2 = e.target.closest && e.target.closest('[data-acc-f]'); if (!s2 || !FUENTES_L[s2.value]) return; LEC.f = s2.value; guardar(); aplicar(); });
    aplicar(); return { parar: parar };
  }
  (function () { if (document.getElementById('li2-acc-css')) return; var st = document.createElement('style'); st.id = 'li2-acc-css';
    st.textContent = '.li2-imp.on{background:#087E83;color:#fff}.li2-vel{margin-left:4px;padding:5px 6px;border-radius:999px;border:2px solid #9dbdb9;font:inherit;font-size:.85rem;font-weight:700;background:#fff}.li2-lec-ctl{display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center;padding:8px 14px;background:#F3FBF7;border-bottom:1px solid #D7F0E9;font-size:.9rem}.li2-lec-ctl span{display:inline-flex;gap:4px;align-items:center;font-weight:700}.li2-lec-ctl button{min-width:34px;padding:4px 8px;border:2px solid #9dbdb9;border-radius:8px;background:#fff;font:inherit;font-weight:800;cursor:pointer}.li2-lec-ctl select{font:inherit;padding:3px}' +
      '.li2-lec .li2-exp,.li2-lec .li2-rec,.li2-lec .li2-resu,.li2-lec .lb-pp-txt,.li2-lec .lb-cons,.li2-lec .li2-hoja h2,.li2-lec .li2-obj,.li2-lec .li2-pv-b{font-family:var(--lf);word-spacing:var(--lp);letter-spacing:var(--ll)}' +
      '.li2-lec .li2-exp,.li2-lec .li2-rec,.li2-lec .li2-resu,.li2-lec .lb-pp-txt,.li2-lec .lb-cons,.li2-lec .li2-obj{font-size:var(--lt);line-height:var(--li)}.li2-lec .li2-exp *{line-height:inherit}' +
      '.li2-leyendo{background:#FFF3C4!important;outline:3px solid #C29A1E;outline-offset:3px;border-radius:6px}.li2-aviso{position:absolute;left:50%;bottom:16px;transform:translateX(-50%);padding:10px 16px;border-radius:12px;background:#253638;color:#fff;z-index:5}';
    document.head.appendChild(st); })();
  var C = function () { return window.WaveCalc; };
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  // el borrador trae <b>, <i>, <br>, <sup>, <sub>: se respetan solo esas etiquetas
  function rico(s) { return esc(s).replace(/&lt;(\/?)(b|i|em|strong|br|sup|sub)\s*\/?&gt;/gi, '<$1$2>'); }
  function sonar(n) { try { if (window.WaveJuego) WaveJuego.sonar(n); } catch (_) {} }
  var NO_TOCAR = { png_base64: 1, vars: 1, calculadas: 1, reglas: 1, formula: 1 };
  function neutral(o, k) {
    if (typeof o === 'string') return NO_TOCAR[k] || !window.WaveNeutro ? o : WaveNeutro.neutro(o);
    if (Array.isArray(o)) return o.map(function (x) { return neutral(x, k); });
    if (o && typeof o === 'object') {
      var r = {}; Object.keys(o).forEach(function (kk) { if (kk !== 'neutro') r[kk] = NO_TOCAR[kk] ? o[kk] : neutral(o[kk], kk); });
      if (o.neutro && typeof o.neutro === 'object') Object.keys(o.neutro).forEach(function (kk) { r[kk] = neutral(o.neutro[kk], kk); });
      return r;
    }
    return o;
  }
  function argentino(o) {
    if (Array.isArray(o)) return o.map(argentino);
    if (o && typeof o === 'object') { var r = {}; Object.keys(o).forEach(function (k) { if (k !== 'neutro') r[k] = argentino(o[k]); }); return r; }
    return o;
  }

  // ---------- Explicación: bloques del borrador ----------
  function lista(x) { return Array.isArray(x) ? x : []; }
  function txt(b) { return b.texto || ''; }
  function bloque(b) {
    var t = b.tipo, ti = b.titulo ? String(b.titulo).replace(/^\s*(importante|tip|ojo( con esto)?)\s*[:·-]\s*/i, '') : '';
    if (t === 'parrafo') return '<p>' + rico(txt(b)) + '</p>';
    if (t === 'definicion') return '<div class="li2-def"><small>' + esc(ti || 'Definición') + '</small><div>' + rico(txt(b)) + '</div></div>';
    if (t === 'importante' || t === 'tip' || t === 'ojo') {
      var ic = { importante: '✦', tip: '💡', ojo: '⚠️' }[t], rot = { importante: 'Importante', tip: 'Tip', ojo: 'Ojo con esto' }[t];
      return '<div class="li2-nota ' + t + '"><b>' + ic + ' ' + rot + (ti ? ': ' + esc(ti) : '') + '</b><div>' + rico(txt(b)) + '</div></div>';
    }
    if (t === 'lista') return (ti ? '<h4>' + esc(ti) + '</h4>' : '') + '<ul>' + lista(b.items).map(function (x) { return '<li>' + rico(x) + '</li>'; }).join('') + '</ul>' + (txt(b) ? '<p>' + rico(txt(b)) + '</p>' : '');
    if (t === 'pasos') return (ti ? '<h4>' + esc(ti) + '</h4>' : '') + '<ol class="li2-pasos">' + lista(b.items).map(function (x) { return '<li>' + rico(x) + '</li>'; }).join('') + '</ol>';
    if (t === 'ejemplo') return '<div class="li2-ej"><small>Ejemplo' + (ti ? '' : '') + '</small>' + (ti ? '<b>' + rico(ti) + '</b>' : '') + (txt(b) ? '<p>' + rico(txt(b)) + '</p>' : '') +
      (lista(b.items).length ? '<ul>' + lista(b.items).map(function (x) { return '<li>' + rico(x) + '</li>'; }).join('') + '</ul>' : '') + '</div>';
    if (t === 'error') return '<div class="li2-nota error"><b>✘ Error típico' + (ti ? ': ' + esc(ti) : '') + '</b><div>' + rico(txt(b)) + '</div></div>';
    if (t === 'tabla') return (ti ? '<h4>' + esc(ti) + '</h4>' : '') + '<div class="li2-tabla-w"><table class="li2-tabla"><thead><tr>' + lista(b.columnas).map(function (c) { return '<th>' + rico(c) + '</th>'; }).join('') +
      '</tr></thead><tbody>' + lista(b.filas).map(function (f) { return '<tr>' + lista(f).map(function (c) { return '<td>' + rico(c) + '</td>'; }).join('') + '</tr>'; }).join('') + '</tbody></table></div>';
    if (t === 'imagen') return b.png_base64 ? '<figure class="li2-fig"><img src="data:image/png;base64,' + esc(b.png_base64) + '" alt="' + esc(ti || b.descripcion || 'Imagen') + '">' + (ti ? '<figcaption>' + esc(ti) + '</figcaption>' : '') + '</figure>' : '';
    return txt(b) ? '<p>' + rico(txt(b)) + '</p>' : '';
  }

  // ---------- Ejemplos y prácticas desde la plantilla ----------
  function semilla() { return Math.random().toString(36).slice(2, 10); }
  // Devuelve { enunciado, pasos[], respuesta:{valor?, textos?, opciones?, correcta?}, unidad } listo para mostrar
  function instancia(pr, n) {
    if (!pr) return null;
    var vs = lista(pr.variantes);
    if (vs.length) { var v = vs[((n % vs.length) + vs.length) % vs.length]; return armar(v, null, pr.unidad); }
    var seed = typeof n === 'string' ? n : semilla(), vars = null;
    if (pr.vars && C()) { vars = C().instanciar(pr, seed); if (!vars) return null; }
    return armar(pr, vars, pr.unidad);
  }
  function armar(src, vars, unidad) {
    function p(s) { return vars && C() ? C().plantilla(s, vars) : String(s == null ? '' : s); }
    var r = src.respuesta || {}, out = { enunciado: p(src.enunciado), pasos: lista(src.pasos).map(p), unidad: src.unidad || unidad || '', respuesta: {} };
    if (r.formula != null && C()) { try { out.respuesta.valor = C().evaluar(String(r.formula), vars || {}); out.respuesta.tol = +r.tolerancia || 1e-9; out.respuesta.mostrar = C().fmtNum(out.respuesta.valor); } catch (_) { return null; } }
    if (lista(r.acepta).length) { out.respuesta.textos = r.acepta.map(function (x) { return p(x); }); out.respuesta.mostrar = out.respuesta.mostrar || out.respuesta.textos[0]; }
    if (lista(r.opciones).length) { out.respuesta.opciones = r.opciones.map(p); out.respuesta.correcta = p(r.correcta); out.respuesta.mostrar = out.respuesta.correcta; }
    return out;
  }
  function norm(s) { return String(s == null ? '' : s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[\s.¿?¡!]+/g, ' ').trim(); }
  function correcto(inst, a) {
    var r = inst.respuesta;
    if (r.opciones) return a === r.correcta;
    if (r.valor != null && C()) { var x = C().parseNum(a); if (isFinite(x) && Math.abs(x - r.valor) <= Math.max(r.tol, Math.abs(r.valor) * 1e-9)) return true; }
    if (r.textos) return r.textos.some(function (t) { return norm(t) === norm(a); });
    return false;
  }
  function mezclar(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }

  // ---------- Pantalla ----------
  function abrir(op) {
    var c = op.neutro ? neutral(op.contenido) : argentino(op.contenido);
    var B = window.WaveLeccionBanco, todas = lista(c.secciones), secs;
    if (c.leccion && lista(c.leccion.temas).length) { // armada por la máquina: temas (pueden juntar secciones) con motor del banco de la lección
      secs = c.leccion.temas.map(function (t) {
        var ss = lista(t.secs).map(function (i) { return todas[i]; }).filter(Boolean), pr = null;
        ss.forEach(function (x) { if (!pr && x.practica) pr = x.practica; });
        return { titulo: t.titulo, bloques: lista(t.explicacion).length ? t.explicacion : [].concat.apply([], ss.map(function (x) { return lista(x.bloques); })), practica: pr,
          ejemplo: t.ejemplo && B && B.tiene(t.ejemplo.motor) ? t.ejemplo : null, ejercicio: t.ejercicio && B && B.tiene(t.ejercicio.motor) ? t.ejercicio : null };
      }).filter(function (t) { return t.bloques.length; });
    } else { // borrador con prácticas: lo de concepto se acopla al tema práctico siguiente (o al anterior, si es lo último); cada pantalla tiene su ejemplo
      var vale = todas.filter(function (s) { return s && (lista(s.bloques).length || s.practica); }), pend = [];
      secs = [];
      if (!vale.some(function (s) { return s.practica; })) secs = vale;
      else {
        vale.forEach(function (s) {
          if (!s.practica) { pend = pend.concat(lista(s.bloques)); return; }
          secs.push({ titulo: s.titulo, bloques: pend.concat(lista(s.bloques)), practica: s.practica }); pend = [];
        });
        if (pend.length) secs[secs.length - 1].bloques = secs[secs.length - 1].bloques.concat(pend);
      }
    }
    if (!secs.length) throw new Error('Esta lección todavía no está lista.');
    var recuerda = c.leccion && lista(c.leccion.recuerda).length ? c.leccion.recuerda : null; // escrito en sesión (formato CIDEAD)
    var hayResumen = !!recuerda || lista(c.resumen).length > 0;
    var total = secs.length + (hayResumen ? 1 : 0), cur = 0, ejN = {}, ejPaso = {};
    var el = document.createElement('div'); el.className = 'li2';
    el.innerHTML = '<div class="li2-caja" role="dialog" aria-label="Lección interactiva"><div class="li2-barra"><b class="li2-t">' + esc(op.titulo) + '</b>' +
      '<button type="button" class="li2-imp li2-voz" data-acc="leer" aria-pressed="false" aria-label="Leer en voz alta esta pantalla">🔊 Leer</button>' +
      '<select class="li2-vel" data-acc-vel="1" aria-label="Velocidad de la voz"><option value="0.8">🐢 Lenta</option><option value="1">Normal</option><option value="1.25">🐇 Rápida</option></select>' +
      '<button type="button" class="li2-imp" data-acc="lectura" aria-pressed="false" aria-label="Modo lectura: tamaño de letra y espacios">Aa Modo lectura</button>' +
      '<button type="button" class="li2-imp" data-li="imprimir" aria-label="Imprimir la lección">🖨 Imprimir</button>' + '<button type="button" class="li2-x" data-li="cerrar" aria-label="Cerrar">✕</button></div><div class="li2-cuerpo"><nav class="li2-idx" aria-label="Temas de la lección"></nav><main class="li2-main"></main></div></div>';
    document.body.appendChild(el); document.body.classList.add('wvp-abierto');
    var idx = el.querySelector('.li2-idx'), main = el.querySelector('.li2-main'), acc = accesibilidad(el, main);
    function cerrar() { acc.parar(); document.body.classList.remove('wvp-abierto'); el.remove(); if (op.alCerrar) op.alCerrar(); }
    // Imprimir: toda la lección en papel, como el PDF (texto de cada tema + Recordá); los ejemplos vivos quedan en la plataforma
    function imprimir() {
      var cuerpo = '<h1>' + esc(op.titulo) + '</h1>' + secs.map(function (t) { return '<section><h2>' + esc(t.titulo) + '</h2>' + lista(t.bloques).map(bloque).join('') + '</section>'; }).join('') + (hayResumen ? '<section class="rec">' + resumen() + '</section>' : '');
      var css = 'body{font-family:Arial,Helvetica,sans-serif;color:#253638;margin:18mm 16mm;font-size:12pt;line-height:1.5}h1{color:#066A6E;font-size:20pt;margin:0 0 10px;border-bottom:3px solid #087E83;padding-bottom:6px}h2{color:#087E83;font-size:15pt;margin:18px 0 8px}h4{margin:10px 0 4px}' +
        'section{break-inside:avoid-page}.li2-def,.li2-nota{border:2px solid #087E83;border-radius:10px;padding:8px 12px;margin:8px 0;background:#F3FBF7}.li2-kick{display:none}.li2-rec{display:grid;grid-template-columns:1fr 1fr;gap:8px}.li2-rec-c{border:1.5px solid #087E83;border-radius:10px;padding:8px 10px;break-inside:avoid}.li2-rec-c p{margin:0}' +
        '.li2-rec-f{font-weight:700;margin:6px 0;padding:4px 8px;background:#D7F0E9;border-radius:6px}.li2-rec-x{margin-top:6px;font-style:italic}table{border-collapse:collapse}td,th{border:1px solid #9dbdb9;padding:4px 8px}img{max-width:100%}';
      var fr = document.createElement('iframe'); fr.style.cssText = 'position:fixed;right:0;bottom:0;width:0;height:0;border:0'; document.body.appendChild(fr);
      var d = fr.contentDocument; d.open(); d.write('<!doctype html><html><head><meta charset="utf-8"><title>' + esc(op.titulo) + '</title><style>' + css + '</style></head><body>' + cuerpo + '</body></html>'); d.close();
      setTimeout(function () { try { fr.contentWindow.focus(); fr.contentWindow.print(); } catch (e) {} setTimeout(function () { fr.remove(); }, 60000); }, 250);
    }

    function pintarIdx() {
      idx.innerHTML = '<small>Temas</small>' + secs.map(function (s, k) { return '<button type="button" data-ir="' + k + '" class="' + (k === cur ? 'on' : '') + '"><i>' + (k + 1) + '</i><span>' + esc(s.titulo || 'Tema ' + (k + 1)) + '</span></button>'; }).join('') +
        (hayResumen ? '<button type="button" data-ir="' + secs.length + '" class="' + (cur === secs.length ? 'on' : '') + '"><i>★</i><span>Recordá lo más importante</span></button>' : '');
    }
    function ejemploHtml(k) {
      var s = secs[k], pr = s.practica; if (!pr) return '';
      if (ejN[k] == null) ejN[k] = pr.variantes ? 0 : 'ej' + k;
      var inst = instancia(pr, ejN[k]); if (!inst) return '';
      var vis = ejPaso[k] || 0, todos = vis >= inst.pasos.length;
      return '<section class="li2-ejem" aria-live="polite"><div class="li2-ejem-h"><small>Ejemplo paso a paso</small><button type="button" class="li2-mini" data-li="otro">🔄 Otro ejemplo</button></div>' +
        '<p class="li2-enun">' + rico(inst.enunciado) + '</p><ol class="li2-ejpasos">' + inst.pasos.map(function (p, j) { return '<li class="' + (j < vis ? 'ver' : '') + '">' + (j < vis ? rico(p) : '') + '</li>'; }).join('') + '</ol>' +
        (todos ? (inst.respuesta.mostrar != null ? '<div class="li2-res">Resultado: <b>' + rico(inst.respuesta.mostrar) + (inst.unidad ? ' ' + esc(inst.unidad) : '') + '</b></div>' : '')
          : '<div class="li2-ejpie"><button type="button" class="li2-btn suave" data-li="paso">Siguiente paso ›</button><button type="button" class="li2-link" data-li="todos">Ver todos</button></div>') + '</section>';
    }
    function tema(k) {
      var s = secs[k], primero = k === 0 && c.objetivo;
      return '<div class="li2-kick">Tema ' + (k + 1) + ' de ' + secs.length + '</div><h2>' + esc(s.titulo || 'Tema ' + (k + 1)) + '</h2>' +
        (primero ? '<p class="li2-obj">🎯 ' + rico(c.objetivo) + '</p>' : '') +
        '<div class="li2-cols' + (s.ejemplo || s.practica ? '' : ' una') + '"><div class="li2-exp">' + lista(s.bloques).map(bloque).join('') + '</div>' +
        (s.ejemplo ? '<div class="li2-lado"><section class="li2-ejem"><div class="li2-ejem-h"><small>Ejemplo interactivo</small></div><div class="li2-motor"></div></section></div>'
          : s.practica ? '<div class="li2-lado">' + ejemploHtml(k) + '</div>' : '') + '</div>';
    }
    function resumen() {
      if (recuerda) return '<div class="li2-kick">Para cerrar</div><h2>Recordá lo más importante</h2><div class="li2-rec">' + recuerda.map(function (r, i) {
        return '<div class="li2-rec-c t' + (i % 4) + '"><p><b>' + rico(r.concepto) + '</b> ' + rico(r.definicion) + '</p>' +
          (r.formula ? '<div class="li2-rec-f">' + rico(r.formula) + '</div>' : '') +
          (lista(r.esquema).length ? '<ul class="li2-rec-e">' + r.esquema.map(function (x) { return '<li>' + rico(x) + '</li>'; }).join('') + '</ul>' : '') +
          (r.ejemplo ? '<div class="li2-rec-x">' + rico(r.ejemplo) + '</div>' : '') + '</div>';
      }).join('') + '</div>';
      var h = '<div class="li2-kick">Para cerrar</div><h2>Recordá lo más importante</h2><div class="li2-resu">' + lista(c.resumen).map(function (r) {
        return '<div class="li2-rc"><b>' + rico(r.titulo || '') + '</b><span>' + rico(r.texto || (typeof r === 'string' ? r : '')) + '</span></div>'; }).join('') + '</div>';
      return h;
    }
    function pintar() {
      acc.parar(); pintarIdx();
      var esRes = cur === secs.length, s = secs[cur];
      main.innerHTML = '<div class="li2-hoja">' + (esRes ? resumen() : tema(cur)) + '</div><div class="li2-nav">' +
        '<button type="button" class="li2-btn suave" data-li="ant"' + (cur ? '' : ' style="visibility:hidden"') + ' aria-label="Anterior">‹<span class="li2-lg"> Anterior</span></button>' +
        (!esRes && (s.ejercicio || s.practica) ? '<button type="button" class="li2-btn prac" data-li="practicar">✏️ Practicá<span class="li2-lg"> este tema</span></button>' : '<span></span>') +
        (cur < total - 1 ? '<button type="button" class="li2-btn" data-li="sig" aria-label="Siguiente"><span class="li2-lg">Siguiente </span>›</button>' : '<button type="button" class="li2-btn" data-li="fin">Terminar la lección ✓</button>') + '</div>';
      main.scrollTop = 0;
      var mt = main.querySelector('.li2-motor'); if (mt && s && s.ejemplo) B.render(mt, s.ejemplo);
    }

    // ---------- Práctica de un tema ----------
    function practicar(k) {
      if (secs[k].ejercicio) { // ejercicio del banco de la lección
        var pe = document.createElement('div'); pe.className = 'li2-pv';
        pe.innerHTML = '<div class="li2-pv-c" role="dialog" aria-label="Ejercicio del tema"><div class="li2-pv-h"><b>✏️ ' + esc(secs[k].titulo || 'Ejercicio') + '</b><span class="li2-cont"></span><button type="button" class="li2-x" data-pv="x" aria-label="Cerrar">✕</button></div><div class="li2-pv-b"></div></div>';
        el.appendChild(pe); var bien = 0, hechos = 0;
        B.render(pe.querySelector('.li2-pv-b'), secs[k].ejercicio, { alResultado: function (ok) { hechos++; if (ok) bien++; pe.querySelector('.li2-cont').textContent = bien + ' de ' + hechos + ' bien'; } });
        pe.addEventListener('click', function (e) { if (e.target === pe || e.target.closest('[data-pv="x"]')) pe.remove(); });
        return;
      }
      var pr = secs[k].practica, vN = pr.variantes ? (ejN[k] || 0) + 1 : null, bien = 0, hechas = 0, inst = null;
      var pv = document.createElement('div'); pv.className = 'li2-pv';
      pv.innerHTML = '<div class="li2-pv-c" role="dialog" aria-label="Práctica del tema"><div class="li2-pv-h"><b>✏️ Practicá: ' + esc(secs[k].titulo || '') + '</b><span class="li2-cont"></span><button type="button" class="li2-x" data-pv="x" aria-label="Cerrar">✕</button></div><div class="li2-pv-b"></div></div>';
      el.appendChild(pv);
      var cuerpo = pv.querySelector('.li2-pv-b');
      function nuevo() {
        for (var t = 0; t < 30 && !inst; t++) inst = instancia(pr, vN != null ? vN++ : semilla());
        if (!inst) { cuerpo.innerHTML = '<p>No pudimos armar el ejercicio.</p>'; return; }
        var r = inst.respuesta;
        cuerpo.innerHTML = '<p class="li2-enun">' + rico(inst.enunciado) + '</p>' +
          (r.opciones ? '<div class="li2-ops">' + mezclar(r.opciones).map(function (o) { return '<button type="button" class="li2-op" data-op="' + esc(o) + '">' + rico(o) + '</button>'; }).join('') + '</div>'
            : '<div class="li2-in"><input type="text" class="li2-inp" autocomplete="off" inputmode="' + (r.valor != null ? 'decimal' : 'text') + '" placeholder="Tu respuesta" aria-label="Tu respuesta">' + (inst.unidad ? '<span>' + esc(inst.unidad) + '</span>' : '') + '</div>') +
          '<div class="li2-fb" aria-live="polite"></div><div class="li2-pv-pie">' + (r.opciones ? '' : '<button type="button" class="li2-btn" data-pv="comp">Comprobar</button>') + '<button type="button" class="li2-btn suave" data-pv="otro">🔄 Otro ejercicio</button></div>';
        var i = cuerpo.querySelector('.li2-inp'); if (i) { i.focus(); i.addEventListener('keydown', function (e) { if (e.key === 'Enter') comprobar(i.value); }); }
        pv.querySelector('.li2-cont').textContent = hechas ? bien + ' de ' + hechas + ' bien' : '';
      }
      function comprobar(a) {
        if (!inst || !String(a).trim()) { cuerpo.querySelector('.li2-fb').innerHTML = '<span class="li2-av">Primero escribí o elegí tu respuesta.</span>'; return; }
        var ok = correcto(inst, String(a).trim()); hechas++; if (ok) bien++; sonar(ok ? 'bien' : 'mal');
        if (ok && window.WaveJuego) try { WaveJuego.confeti(cuerpo); } catch (_) {}
        cuerpo.querySelector('.li2-fb').innerHTML = (ok ? '<div class="li2-ok">✔ ¡Bien! Es correcto.</div>' : '<div class="li2-no">✘ Todavía no. La respuesta es <b>' + rico(inst.respuesta.mostrar) + (inst.unidad ? ' ' + esc(inst.unidad) : '') + '</b>.</div>') +
          (inst.pasos.length ? '<details class="li2-sol"' + (ok ? '' : ' open') + '><summary>Ver cómo se resuelve</summary><ol>' + inst.pasos.map(function (p) { return '<li>' + rico(p) + '</li>'; }).join('') + '</ol></details>' : '');
        [].forEach.call(cuerpo.querySelectorAll('.li2-op'), function (b) { b.disabled = true; var v = b.getAttribute('data-op'); if (v === inst.respuesta.correcta) b.classList.add('ok'); else if (v === a) b.classList.add('no'); });
        var cb = cuerpo.querySelector('[data-pv="comp"]'); if (cb) cb.remove(); var ii = cuerpo.querySelector('.li2-inp'); if (ii) ii.readOnly = true;
        pv.querySelector('.li2-cont').textContent = bien + ' de ' + hechas + ' bien';
      }
      pv.addEventListener('click', function (e) {
        var b = e.target.closest('[data-pv]'), o = e.target.closest('.li2-op');
        if (e.target === pv || (b && b.getAttribute('data-pv') === 'x')) { pv.remove(); return; }
        if (o && !o.disabled) return comprobar(o.getAttribute('data-op'));
        if (!b) return; var a = b.getAttribute('data-pv');
        if (a === 'comp') comprobar(cuerpo.querySelector('.li2-inp').value);
        if (a === 'otro') { inst = null; nuevo(); }
      });
      nuevo();
    }

    el.addEventListener('click', function (e) {
      if (e.target.closest('.li2-pv')) return;
      var ir = e.target.closest('[data-ir]'); if (ir) { cur = +ir.getAttribute('data-ir'); return pintar(); }
      var b = e.target.closest('[data-li]'); if (!b) return;
      if (b.getAttribute('data-li') === 'imprimir') return imprimir();
      var a = b.getAttribute('data-li');
      if (a === 'cerrar') return cerrar();
      if (a === 'ant' && cur > 0) { cur--; return pintar(); }
      if (a === 'sig' && cur < total - 1) { cur++; return pintar(); }
      if (a === 'paso') { ejPaso[cur] = (ejPaso[cur] || 0) + 1; sonar('bien'); return pintar(); }
      if (a === 'todos') { ejPaso[cur] = 99; return pintar(); }
      if (a === 'otro') { var pr = secs[cur].practica; ejN[cur] = pr.variantes ? (ejN[cur] || 0) + 1 : semilla(); ejPaso[cur] = 0; return pintar(); }
      if (a === 'practicar') return practicar(cur);
      if (a === 'fin') { if (op.alTerminar) op.alTerminar(); sonar('fanfarria'); return cerrar(); }
    });
    el.addEventListener('keydown', function (e) { if (e.key === 'Escape') { var pv = el.querySelector('.li2-pv'); if (pv) pv.remove(); else cerrar(); } });
    pintar();
  }

  var css = document.createElement('style');
  css.textContent = [
    '.li2{position:fixed;inset:0;z-index:9000;background:rgba(37,54,56,.55);display:flex;align-items:stretch;justify-content:center;padding:14px}',
    '.li2-caja{display:flex;flex-direction:column;width:100%;max-width:1180px;background:#F3FBF7;border-radius:24px;overflow:hidden;color:#253638}',
    '.li2-barra{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:12px 18px;background:#253638;color:#fff}.li2-t{font-size:1.02rem}',
    '.li2-x{width:38px;height:38px;border:0;border-radius:12px;background:rgba(255,255,255,.12);color:inherit;font-size:1.1rem;cursor:pointer}',
    '.li2-cuerpo{flex:1;min-height:0;display:grid;grid-template-columns:230px 1fr}',
    '.li2-idx{display:flex;flex-direction:column;gap:6px;padding:16px 12px;background:#fff;border-right:2px solid #E3ECEA;overflow-y:auto}.li2-idx small{font-weight:800;color:#4b6a6c;padding:0 8px 4px;text-transform:uppercase;font-size:.72rem;letter-spacing:.06em}',
    '.li2-idx button{display:flex;align-items:center;gap:10px;padding:9px 10px;border:0;border-radius:14px;background:none;font:inherit;font-weight:700;color:#4b6a6c;text-align:left;cursor:pointer}.li2-idx button:hover{background:#F3FBF7}',
    '.li2-idx i{flex:none;display:grid;place-items:center;width:28px;height:28px;border-radius:50%;border:2px solid #9dbdb9;font-style:normal;font-weight:800;font-size:.85rem}.li2-idx button.on{background:#D7F0E9;color:#253638}.li2-idx button.on i{background:#087E83;border-color:#087E83;color:#fff}',
    '.li2-main{display:flex;flex-direction:column;min-height:0;overflow-y:auto}.li2-hoja{flex:1;padding:22px 26px}',
    '.li2-kick{font-weight:800;font-size:.78rem;color:#087E83;text-transform:uppercase;letter-spacing:.06em}.li2-hoja h2{margin:4px 0 14px;font-size:1.5rem;color:#253638}',
    '.li2-obj{margin:-4px 0 14px;padding:10px 14px;border-radius:14px;background:#fff;border:2px solid #D7F0E9;font-weight:700}',
    '.li2-cols{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px;align-items:stretch}.li2-exp{font-size:1.05rem}.li2-cols.una{grid-template-columns:1fr}',
    '.li2-exp{line-height:1.6}.li2-exp p{margin:0 0 12px}.li2-exp h4{margin:14px 0 6px;color:#066A6E}.li2-exp ul,.li2-exp ol{margin:0 0 12px;padding-left:22px}',
    '.li2-def{margin:0 0 14px;padding:14px 16px;border-radius:16px;background:#253638;color:#fff}.li2-def small{display:block;font-weight:800;color:#7FD3C4;text-transform:uppercase;font-size:.75rem;letter-spacing:.05em;margin-bottom:4px}',
    '.li2-nota{margin:0 0 14px;padding:12px 16px;border-radius:16px;background:#fff;border:2px solid #D7F0E9}.li2-nota>b{display:block;margin-bottom:4px;color:#066A6E}.li2-nota.importante{border-color:#087E83}.li2-nota.ojo,.li2-nota.error{border-color:#253638}.li2-nota.error>b{color:#253638}.li2-nota.ojo>b{color:#253638}',
    '.li2-ej{margin:0 0 14px;padding:12px 16px;border-radius:16px;background:#D7F0E9}.li2-ej small{font-weight:800;color:#066A6E;text-transform:uppercase;font-size:.72rem}.li2-ej b{display:block}.li2-ej ul{margin:6px 0 0}',
    '.li2-tabla-w{overflow-x:auto;margin:0 0 14px}.li2-tabla{border-collapse:collapse;width:100%;background:#fff;border-radius:12px;overflow:hidden}.li2-tabla th{background:#087E83;color:#fff;text-align:left}.li2-tabla th,.li2-tabla td{padding:8px 10px;border:1px solid #E3ECEA}',
    '.li2-fig{margin:0 0 14px;text-align:center}.li2-fig img{max-width:100%;border-radius:14px;background:#fff;border:2px solid #E3ECEA}.li2-fig figcaption{font-size:.85rem;color:#4b6a6c;margin-top:4px}',
    '.li2-lado{position:sticky;top:0;display:flex}.li2-lado{min-width:0}.li2-lado .li2-ejem{flex:1;min-width:0;min-height:420px;overflow:hidden}.li2-motor{font-size:1.1rem}.li2-ejem{padding:20px;border-radius:20px;background:#fff;border:2px solid #087E83}.li2-ejem-h{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:8px}.li2-ejem-h small{font-weight:800;color:#087E83;text-transform:uppercase;font-size:.75rem;letter-spacing:.05em}',
    '.li2-mini{border:2px solid #D7F0E9;background:#F3FBF7;border-radius:99px;padding:5px 12px;font:inherit;font-weight:800;font-size:.82rem;color:#066A6E;cursor:pointer}',
    '.li2-enun{font-weight:800;font-size:1.06rem;margin:0 0 10px;line-height:1.5}.li2-ejpasos{margin:0;padding:0;list-style:none;counter-reset:ej}.li2-ejpasos li{counter-increment:ej;position:relative;min-height:34px;margin:6px 0;padding:7px 10px 7px 40px;border-radius:12px;background:#F3FBF7;border:2px dashed #D7F0E9}',
    '.li2-ejpasos li::before{content:counter(ej);position:absolute;left:8px;top:6px;display:grid;place-items:center;width:24px;height:24px;border-radius:50%;background:#9dbdb9;color:#fff;font-weight:800;font-size:.78rem}.li2-ejpasos li.ver{border-style:solid;border-color:#D7F0E9;background:#fff;animation:li2in .3s ease-out}.li2-ejpasos li.ver::before{background:#087E83}',
    '@keyframes li2in{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}.ap-sin-anim .li2-ejpasos li.ver{animation:none}',
    '.li2-ejpie{display:flex;align-items:center;gap:12px;margin-top:10px}.li2-link{border:0;background:none;font:inherit;font-weight:700;color:#4b6a6c;text-decoration:underline;cursor:pointer}',
    '.li2-res{margin-top:10px;padding:10px 12px;border-radius:12px;background:#087E83;color:#fff;font-weight:700}',
    '.li2-nav{position:sticky;bottom:0;display:flex;justify-content:space-between;align-items:center;gap:10px;padding:12px 26px;background:#fff;border-top:2px solid #E3ECEA}',
    '.li2-btn{padding:12px 22px;border:0;border-radius:16px;background:#087E83;color:#fff;font:inherit;font-weight:800;cursor:pointer;box-shadow:0 4px 0 #066A6E}.li2-btn:active{transform:translateY(2px);box-shadow:0 2px 0 #066A6E}',
    '.li2-btn.suave{background:#fff;color:#066A6E;border:2px solid #087E83;box-shadow:none}.li2-btn.prac{background:#253638;box-shadow:0 4px 0 #111c1d}',
    '.li2-resu{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin-bottom:14px}.li2-rc{padding:14px;border-radius:16px;background:#fff;border:2px solid #D7F0E9}.li2-rc b{display:block;color:#087E83;margin-bottom:4px}',
    '.li2-imp{margin-left:auto;margin-right:8px;border:2px solid #087E83;background:#fff;color:#066A6E;font-weight:800;border-radius:999px;padding:6px 14px;cursor:pointer;font-family:inherit}.li2-imp:hover{background:#D7F0E9}',
    '.li2-rec{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.li2-rec-c{padding:14px 16px;border-radius:16px;line-height:1.5}.li2-rec-c p{margin:0}',
    '.li2-rec-c.t0{background:#D7F0E9}.li2-rec-c.t1{background:#E3ECEA}.li2-rec-c.t2{background:#fff;border:2px solid #D7F0E9}.li2-rec-c.t3{background:#F3FBF7;border:2px solid #9dbdb9}',
    '.li2-rec-f{margin:10px auto 2px;width:fit-content;padding:6px 16px;border:2px solid #087E83;border-radius:10px;background:#fff;font-weight:900;font-size:1.15rem;color:#087E83}',
    '.li2-rec-e{margin:8px 0 0;padding-left:18px;font-size:.95rem}.li2-rec-x{margin-top:8px;text-align:center;font-weight:800;color:#253638;font-size:.98rem}',
    '@media (max-width:820px){.li2-rec{grid-template-columns:1fr}}',
    '.li2-glos{margin-top:8px;padding:12px 16px;border-radius:16px;background:#fff;border:2px solid #E3ECEA}.li2-glos summary{font-weight:800;cursor:pointer}.li2-glos dt{font-weight:800;margin-top:8px}.li2-glos dd{margin:0}',
    '.li2-pv{position:absolute;inset:0;z-index:2;display:grid;place-items:center;padding:16px;background:rgba(37,54,56,.45)}.li2-pv-c{width:100%;max-width:640px;max-height:100%;overflow-y:auto;border-radius:22px;background:#fff}',
    '.li2-pv-h{display:flex;align-items:center;gap:10px;padding:12px 16px;background:#087E83;color:#fff}.li2-pv-h b{flex:1}.li2-cont{font-weight:700;font-size:.85rem}.li2-pv-b{padding:18px}',
    '.li2-in{display:flex;align-items:center;gap:10px}.li2-inp{flex:1;min-width:0;padding:14px 16px;border:2px solid #E3ECEA;border-radius:16px;font:inherit;font-size:1.15rem;font-weight:700}.li2-inp:focus{outline:none;border-color:#087E83;box-shadow:0 0 0 3px #D7F0E9}.li2-in span{font-weight:800;color:#4b6a6c}',
    '.li2-ops{display:grid;gap:8px}.li2-op{padding:12px 14px;border:2px solid #E3ECEA;border-radius:14px;background:#fff;font:inherit;font-weight:700;text-align:left;cursor:pointer}.li2-op:hover{border-color:#9dbdb9}.li2-op.ok{border-color:#087E83;background:#D7F0E9}.li2-op.no{border-color:#253638;background:#E3ECEA}',
    '.li2-fb{margin-top:12px}.li2-ok,.li2-no{padding:10px 12px;border-radius:12px;font-weight:700}.li2-ok{background:#D7F0E9;color:#253638}.li2-no{background:#E3ECEA;color:#253638}.li2-av{color:#4b6a6c;font-weight:700}',
    '.li2-sol{margin-top:10px}.li2-sol summary{font-weight:800;color:#066A6E;cursor:pointer}.li2-sol ol{margin:8px 0 0;padding-left:22px;line-height:1.6}.li2-pv-pie{display:flex;gap:10px;flex-wrap:wrap;margin-top:14px}',
    '@media (max-width:820px){.li2{padding:0}.li2-caja{border-radius:0}.li2-cuerpo{grid-template-columns:1fr;grid-template-rows:auto 1fr}.li2-idx{flex-direction:row;overflow-x:auto;border-right:0;border-bottom:2px solid #E3ECEA;padding:8px}.li2-idx small{display:none}.li2-idx button{flex:none}.li2-idx button span{max-width:150px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.li2-cols{grid-template-columns:1fr}.li2-lado{position:static}.li2-hoja{padding:16px}.li2-nav{padding:10px 12px}.li2-btn{padding:11px 16px;font-size:.95rem;white-space:nowrap}.li2-lg{display:none}}'
  ].join('');
  document.head.appendChild(css);
  return { abrir: abrir, instancia: instancia, correcto: correcto };
})();
