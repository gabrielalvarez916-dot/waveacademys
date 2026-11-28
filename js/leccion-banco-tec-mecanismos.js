/* BANCO DE LA LECCIÓN INTERACTIVA · TECNOLOGÍA (parte 1: mecanismos, artefactos, fuentes de movimiento y motores).
   Mismo banco que js/leccion-banco*.js (SOLO lección). Dibujos propios. Cada ejemplo es PASO A PASO y tiene su práctica (_x).
   Define las ayudas comunes de Tecnología en H.nat.tec (las usan los demás js/leccion-banco-tec-*.js y js/actividades-tecnologia.js). */
(function () {
  'use strict';
  var B = window.WaveLeccionBanco; if (!B || !B._h || !B._h.nat) return;
  var H = B._h, M = B.motores, N = H.nat, mezclar = H.mezclar;
  var escena = H.escena, cajas = H.cajas, ordenar = N.ordenar, tocar = N.tocar, C = N.C, S = N.S, tx = N.tx, ln = N.ln, fl = N.fl, ci = N.ci, rc = N.rc, em = N.em, sel = N.sel, otro = N.otro, elegir = N.elegir, rot = N.rot, nota = N.nota;

  // ---------- ayudas comunes de Tecnología ----------
  var T = {};
  function ej(nombre, fn) { M[nombre] = { tipo: 'ejemplo', pasos: true, render: fn }; }
  function pr(nombre, fn) { M[nombre + '_x'] = { tipo: 'ejercicio', render: function (el, p, api) { fn(el, p, api); otro(el); } }; }
  // L = [[consigna, correcta, [otras], dibujo()?, explicación?]]
  function prDibujo(nombre, L) { pr(nombre, function (el, p, api) { var u = {}; elegir(el, api, function () { var q = L[rot(L.length, u)]; return { cons: q[0], html: q[3] ? q[3]() : '', ops: mezclar([q[1]].concat(q[2])), ok: q[1], bien: '¡Bien! ' + (q[4] || q[1] + '.') }; }); }); }
  function prCajas(nombre, tit, nombres, items) { pr(nombre, function (el, p, api) { cajas(el, api, function () { return { tit: tit, cajas: nombres, items: mezclar(items.slice()).slice(0, 6).map(function (q, i) { return { v: nombre + i, t: q[0], c: q[1] }; }) }; }); }); }
  function prOrden(nombre, cons, items, bien) { pr(nombre, function (el, p, api) { ordenar(el, api, function () { return { cons: cons, items: items, bien: bien }; }); }); }
  function pa(d, f, s, w, x) { return '<path d="' + d + '" fill="' + (f || 'none') + '"' + (s ? ' stroke="' + s + '" stroke-width="' + (w || 2) + '" stroke-linecap="round" stroke-linejoin="round"' : '') + (x || '') + '/>'; }
  function g(t, s) { return '<g transform="' + t + '">' + s + '</g>'; }
  function hoja(s, w, h, f) { w = w || 360; h = h || 220; return S(w, h, rc(3, 3, w - 6, h - 6, f || '#FFFDF7', C.gris, 10) + s); }
  function lab(x, y, t, a, c, s) { return tx(x, y, t, { a: a || 'middle', s: s || 13, w: 800, c: c }); }
  function fila(L) { return '<div class="tec-fila">' + L.map(function (x) { return '<div>' + x[0] + '<b>' + x[1] + '</b></div>'; }).join('') + '</div>'; }
  function tabla(cab, filas) { return '<table class="tec-tabla"><tr>' + cab.map(function (c) { return '<th>' + c + '</th>'; }).join('') + '</tr>' + filas.map(function (f) { return '<tr>' + f.map(function (c, i) { return i ? '<td>' + c + '</td>' : '<th>' + c + '</th>'; }).join('') + '</tr>'; }).join('') + '</table>'; }
  function carta(t) { return '<p class="nat-card">' + t + '</p>'; }
  // dibujo con movimiento: anim(clave, f(ángulo en grados) → svg, ángulo inicial) + botón "Mover"
  var ANIM = {}, nAnim = 0;
  function anim(f, a0) { var k = 'a' + (++nAnim); ANIM[k] = f; if (nAnim > 400) delete ANIM['a' + (nAnim - 400)]; return '<div class="tec-anim" data-a="' + k + '" data-g="' + (a0 || 0) + '"><div>' + f(a0 || 0) + '</div><p><button type="button" class="tec-mover">▶ Mover</button></p></div>'; }
  if (!window._tecAnim) { window._tecAnim = 1; document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('.tec-mover'); if (!b) return; e.stopPropagation(); var box = b.closest('.tec-anim'), f = ANIM[box.getAttribute('data-a')]; if (!f) return;
    if (box._on) { box._on = false; b.textContent = '▶ Mover'; return; } box._on = true; b.textContent = '⏸ Parar'; var prev = null, a = +box.getAttribute('data-g');
    function paso(t) { if (!box._on || !box.isConnected) return; if (prev != null) a = (a + (t - prev) * .12) % 1440; prev = t; box.setAttribute('data-g', a); box.firstChild.innerHTML = f(a); requestAnimationFrame(paso); } requestAnimationFrame(paso); }, true); }
  function rad(a) { return a * Math.PI / 180; }
  // flecha curva de giro: horario = true
  function giro(cx, cy, r, hor, c) { var a0 = rad(hor ? -150 : -30), a1 = rad(hor ? -30 : -150); return '<path d="M' + (cx + r * Math.cos(a0)).toFixed(1) + ',' + (cy + r * Math.sin(a0)).toFixed(1) + ' A' + r + ',' + r + ' 0 0 ' + (hor ? 1 : 0) + ' ' + (cx + r * Math.cos(a1)).toFixed(1) + ',' + (cy + r * Math.sin(a1)).toFixed(1) + '" fill="none" stroke="' + (c || C.coral) + '" stroke-width="3.5" marker-end="url(#natfl)"/>'; }
  function engranaje(cx, cy, r, ang, f) { var n = Math.max(8, Math.round(r / 4.2)), d = ''; for (var i = 0; i < n * 4; i++) { var a = rad(ang) + i * Math.PI * 2 / (n * 4), q = (i % 4 < 2) ? r + 4 : r - 4; d += (i ? 'L' : 'M') + (cx + q * Math.cos(a)).toFixed(1) + ',' + (cy + q * Math.sin(a)).toFixed(1); } return pa(d + 'Z', f || '#FFE082', C.osc, 2) + ln(cx, cy, cx + (r - 9) * Math.cos(rad(ang)), cy + (r - 9) * Math.sin(rad(ang)), C.osc, 3) + ci(cx, cy, 5, '#fff', C.osc); }

  // =====================================================================================
  // 1) MECANISMOS QUE TRANSFORMAN EL MOVIMIENTO: biela-manivela, cigüeñal, leva, piñón-cremallera
  var R0 = 40, L0 = 120;
  function posPiston(a, cx, r, l) { return cx + r * Math.cos(rad(a)) + Math.sqrt(l * l - Math.pow(r * Math.sin(rad(a)), 2)); }
  function biela(a, o) { o = o || {}; var cx = 78, cy = 100, px = posPiston(a, cx, R0, L0), bx = cx + R0 * Math.cos(rad(a)), by = cy + R0 * Math.sin(rad(a)), min = cx + L0 - R0, max = cx + L0 + R0;
    var s = rc(min - 24, cy - 30, max - min + 52, 8, '#B0BEC5', C.osc, 2) + rc(min - 24, cy + 22, max - min + 52, 8, '#B0BEC5', C.osc, 2) + ci(cx, cy, R0 + 10, '#ECEFF1', C.osc) + ln(cx, cy, bx, by, '#C2552E', 11, ' stroke-linecap="round"') + ln(bx, by, px, cy, '#087E83', 9, ' stroke-linecap="round"') + rc(px - 20, cy - 21, 40, 42, '#FFCA28', C.osc, 5) + ci(cx, cy, 7, C.osc) + ci(bx, by, 6, '#fff', C.osc) + ci(px, cy, 6, '#fff', C.osc);
    if (!o.mudo) s += lab(cx, 172, 'manivela', 'middle', '#A33F1D') + lab(160, 54, 'biela', 'middle', '#066A6E') + lab(max - 6, 150, 'corredera') ;
    if (o.carrera) s += fl(min, 188, max, 188, C.osc, 2) + fl(max, 188, min, 188, C.osc, 2) + lab((min + max) / 2, 208, 'carrera = 2 × radio de la manivela');
    if (o.flechas === 1) s += giro(cx, cy, R0 + 22, true) + fl(262, 40, 318, 40, C.coral, 3) + fl(318, 40, 262, 40, C.coral, 3);
    if (o.flechas === 2) s += fl(318, 40, 252, 40, C.coral, 4) + lab(300, 28, 'empuja') + giro(cx, cy, R0 + 22, true);
    return hoja(s, 360, 218); }
  function ciguenal(a) { var s = '', cy = 168, F = [0, 180, 180, 0];
    s += ln(26, cy, 334, cy, '#78909C', 8, ' stroke-linecap="round"');
    F.forEach(function (f, i) { var x = 66 + i * 76, q = rad(a + f), py = cy + 26 * -Math.cos(q), top = py - 74; s += rc(x - 25, 14, 50, 120, 'rgba(176,190,197,.25)', C.gris, 4) + pa('M' + (x - 16) + ',' + cy + ' L' + (x - 16) + ',' + py.toFixed(1) + ' L' + (x + 16) + ',' + py.toFixed(1) + ' L' + (x + 16) + ',' + cy, null, '#C2552E', 8) + ln(x, py, x, top, '#087E83', 7) + rc(x - 22, top - 24, 44, 30, '#FFCA28', C.osc, 4) + ci(x, py, 6, '#fff', C.osc); });
    return hoja(s + lab(180, 215, 'cuatro manivelas en un mismo eje', 'middle'), 360, 224); }
  // leva: radio según el ángulo de la pieza (un resalte)
  function rLeva(t, forma) { t = ((t % 360) + 360) % 360; if (forma === 'excentrica') { var e = 18, R = 38; return e * Math.cos(rad(t)) + Math.sqrt(R * R - Math.pow(e * Math.sin(rad(t)), 2)); } if (forma === 'doble') return 30 + 24 * Math.pow(Math.cos(rad(t)), 6); return 30 + 28 * Math.pow(Math.max(0, Math.cos(rad(t))), 4); }
  function leva(a, forma, mudo) { var cx = 130, cy = 150, d = ''; for (var t = 0; t <= 360; t += 4) { var r = rLeva(t, forma), q = rad(t + a - 90); d += (t ? 'L' : 'M') + (cx + r * Math.cos(q)).toFixed(1) + ',' + (cy + r * Math.sin(q)).toFixed(1); }
    var h = rLeva(-a, forma), y = cy - h, s = pa(d + 'Z', '#FFAB91', C.osc, 2.5) + ci(cx, cy, 7, C.osc) + rc(cx - 24, y - 7, 48, 7, '#546E7A', C.osc, 2) + rc(cx - 6, y - 76, 12, 69, '#90A4AE', C.osc, 2) + rc(cx - 22, 34, 14, 26, '#CFD8DC', C.osc, 2) + rc(cx + 8, 34, 14, 26, '#CFD8DC', C.osc, 2);
    if (!mudo) s += lab(52, 176, 'leva', 'middle', '#A33F1D') + lab(66, 96, 'seguidor') + ln(78, 100, cx - 24, y - 4, C.osc, 1.5) + lab(180, 50, 'guía', 'start') + ln(160, 46, 156, 46, C.osc, 1);
    // gráfico de la altura del seguidor en una vuelta
    var gx = 238, p = ''; for (var k = 0; k <= 360; k += 6) p += (k ? 'L' : 'M') + (gx + k / 360 * 104).toFixed(1) + ',' + (190 - (rLeva(-k, forma) - 18) * 1.25).toFixed(1);
    s += rc(gx - 6, 110, 116, 88, '#fff', C.gris, 4) + pa(p, null, '#087E83', 2.5) + ci(gx + (((a % 360) + 360) % 360) / 360 * 104, 190 - (h - 18) * 1.25, 4.5, '#C2552E') + lab(gx + 52, 212, 'altura en 1 vuelta', 'middle', null, 11);
    return hoja(s, 360, 224); }
  function cremallera(a, mudo) { var cx = 180, cy = 92, r = 44, des = ((a % 360) / 360) * 90 - 45, off = Math.sin(rad(a)) * 60, s = '';
    var d = 'M' + (40 + off) + ',150'; for (var x = 0; x < 280; x += 20) d += ' l5,-12 l8,0 l5,12 l2,0'; d += ' l0,26 L' + (40 + off) + ',176 Z';
    s += rc(20, 178, 320, 10, '#B0BEC5', C.osc, 2) + pa(d, '#90CAF9', C.osc, 2) + engranaje(cx, cy, r, off / r * 180 / Math.PI * -1, '#FFE082');
    if (!mudo) s += lab(92, 56, 'piñón', 'middle') + ln(112, 60, 140, 74, C.osc, 1.5) + lab(180, 210, 'cremallera: una "rueda dentada" estirada');
    return hoja(s, 360, 220); }
  T.mec = { biela: function (a, m) { return biela(a, { mudo: m }); }, ciguenal: ciguenal, leva: function (a, m) { return leva(a, 'resalte', m); }, cremallera: cremallera };
  var MECN = { biela: 'Biela y manivela', ciguenal: 'Cigüeñal', leva: 'Leva y seguidor', cremallera: 'Piñón y cremallera' };
  ej('transmitir_movimiento', function (el, p) { var m0 = (p && p.modo) || 'biela';
    escena(el, sel('m', 'Mecanismo', [['biela', 'Biela y manivela'], ['ciguenal', 'Cigüeñal'], ['leva', 'Leva y seguidor'], ['cambio', 'De giro a vaivén y al revés'], ['disenar', 'Elegir el mecanismo']], m0), function (o) { var m = o.m || m0;
      if (m === 'biela') return [{ vis: anim(function (a) { return biela(a, {}); }, 320), txt: 'Tres piezas: la <b>manivela</b> gira, la <b>biela</b> une, y la <b>corredera</b> (o pistón) va y viene por una guía. Tocá <b>Mover</b>.' }, { vis: biela(0, { flechas: 1 }), txt: 'Con la manivela estirada hacia la corredera, esta llega <b>lo más lejos</b> del eje.' }, { vis: biela(180, { carrera: 1 }), txt: 'Media vuelta después queda <b>lo más cerca</b>. La distancia entre los dos extremos es la <b>carrera</b>.' }, { vis: biela(90, { flechas: 1 }), txt: 'Un <b>giro completo</b> (movimiento circular) produce <b>una ida y una vuelta</b> en línea recta (movimiento alternativo).' }, { vis: anim(function (a) { return biela(a, {}); }, 60), txt: 'Una manivela <b>más larga</b> daría una carrera más larga.' }];
      if (m === 'ciguenal') return [{ vis: ciguenal(0), txt: 'Un <b>cigüeñal</b> es un eje con <b>varias manivelas</b>. Cada una tiene su biela y su pistón.' }, { vis: ciguenal(60), txt: 'Las manivelas están <b>en posiciones distintas</b>: mientras unos pistones suben, otros bajan.' }, { vis: anim(ciguenal, 0), txt: 'Así el eje recibe empujes repartidos y gira más <b>parejo</b>. Se usa en muchos motores de autos y motos. (Dibujo simplificado.)' }];
      if (m === 'leva') return [{ vis: leva(180, 'resalte'), txt: 'Una <b>leva</b> es una pieza que gira y <b>no es redonda</b> (o tiene el eje corrido). El <b>seguidor</b> se apoya en ella.' }, { vis: leva(-50, 'resalte'), txt: 'Cuando llega el <b>resalte</b>, el seguidor <b>sube</b>.' }, { vis: leva(0, 'resalte'), txt: 'En la punta del resalte está en lo más alto. Después baja por su peso o por un resorte.' }, { vis: anim(function (a) { return leva(a, 'resalte'); }, 180), txt: 'La <b>forma de la leva decide el movimiento</b>: un resalte → sube una vez por vuelta.' }, { vis: anim(function (a) { return leva(a, 'doble'); }, 90), txt: 'Con <b>dos resaltes</b>, sube dos veces por vuelta.' }, { vis: anim(function (a) { return leva(a, 'excentrica'); }, 0), txt: 'Una <b>excéntrica</b> (redonda con el eje corrido) sube y baja suave.' }];
      if (m === 'cambio') return [{ vis: biela(40, { flechas: 1 }), txt: '<b>De circular a alternativo:</b> un motor gira la manivela y la corredera va y viene. Así funciona, por ejemplo, una bomba de pistón o una sierra caladora (con un mecanismo parecido).' }, { vis: biela(320, { flechas: 2 }), txt: '<b>De alternativo a circular:</b> el mismo mecanismo al revés. En un motor de auto el pistón empuja y el cigüeñal gira. En una máquina de coser a pedal, el pie va y viene y la rueda gira.' }, { vis: anim(cremallera, 0), txt: 'El <b>piñón y cremallera</b> también cambia giro por movimiento recto, y al revés. Se usa en la dirección de muchos autos y en portones automáticos.' }, { vis: tabla(['Mecanismo', '¿Sirve en los dos sentidos?'], [['Biela y manivela', 'Sí'], ['Piñón y cremallera', 'Sí'], ['Leva y seguidor', 'No en general: la leva mueve al seguidor']]), txt: 'Antes de elegir, hay que mirar <b>qué movimiento entra y cuál tiene que salir</b>.' }];
      return [{ vis: carta('🎯 <b>Necesidad:</b> un juguete con un pájaro que suba y baje mientras se gira una manija.'), txt: 'Para diseñar, empezamos por la <b>necesidad</b>.' }, { vis: tabla(['Pregunta', 'En este caso'], [['¿Qué movimiento entra?', 'Circular (la manija o un motor)'], ['¿Qué tiene que salir?', 'Subir y bajar'], ['¿Cómo es ese vaivén?', 'Un salto corto, una vez por vuelta']]), txt: 'Después definimos la <b>entrada</b> y la <b>salida</b>.' }, { vis: anim(function (a) { return leva(a, 'resalte'); }, 180), txt: 'Probamos con una <b>leva</b>: la forma permite elegir cuándo y cuánto sube.' }, { vis: tabla(['', 'Biela y manivela', 'Leva'], [['Vaivén', 'siempre ida y vuelta pareja', 'según su forma'], ['Para el salto del pájaro', 'no hace pausa', 'puede esperar y saltar']]), txt: 'Comparamos y elegimos con un motivo. Con un <b>motor</b> en lugar de la manija, además hay que elegir la <b>velocidad</b>.' }, { vis: carta('✅ Dibujar · armar con cartón y palitos · probar · corregir'), txt: 'Un diseño se <b>prueba</b> con un modelo simple y se mejora.' }]; }); });
  T.mecDibujo = function (k, a) { return k === 'leva' ? leva(a, 'resalte', 1) : k === 'cremallera' ? cremallera(a, 1) : k === 'ciguenal' ? ciguenal(a) : biela(a, { mudo: 1 }); };
  prDibujo('transmitir_movimiento', [
    ['¿Qué mecanismo es? Podés moverlo.', MECN.biela, [MECN.leva, MECN.cremallera], function () { return anim(function (a) { return biela(a, { mudo: 1 }); }, 40); }],
    ['¿Qué mecanismo es? Podés moverlo.', MECN.leva, [MECN.biela, MECN.cremallera], function () { return anim(function (a) { return leva(a, 'resalte', 1); }, 120); }],
    ['¿Qué mecanismo es? Podés moverlo.', MECN.cremallera, [MECN.biela, MECN.leva], function () { return anim(function (a) { return cremallera(a, 1); }, 0); }],
    ['¿Qué mecanismo es? Podés moverlo.', MECN.ciguenal, [MECN.leva, MECN.cremallera], function () { return anim(ciguenal, 30); }],
    ['La manivela tiene 4 cm de radio. ¿Cuánto mide la carrera de la corredera?', '8 cm', ['4 cm', '16 cm'], function () { return biela(180, {}); }, 'La carrera es el doble del radio.'],
    ['Una leva tiene dos resaltes. En 3 vueltas, ¿cuántas veces sube el seguidor?', '6 veces', ['3 veces', '2 veces'], function () { return leva(20, 'doble'); }, '2 veces por vuelta × 3 vueltas.'],
    ['En el motor de un auto, el pistón empuja y el eje gira. ¿Qué cambio de movimiento es?', 'De alternativo a circular', ['De circular a alternativo', 'De circular a circular'], function () { return biela(320, { flechas: 2 }); }]]);

  // =====================================================================================
  // 2) MANIVELAS Y RUEDAS: girar con menos esfuerzo · herramienta simple o con mecanismo
  var EJE = 5;
  function torno(a, largo) { var cx = 92, cy = 74, r = 20, brazo = 20 + largo * 2.2, mx = cx + brazo * Math.cos(rad(a)), my = cy + brazo * Math.sin(rad(a)), alt = 186 - (((a % 1440) + 1440) % 1440) / 1440 * 55;
    return hoja(rc(20, 190, 220, 14, '#BCAAA4', C.osc, 2) + rc(128, 150, 100, 40, '#90CAF9', C.osc, 4) + ci(cx, cy, brazo, 'none', null, ' stroke="#C2552E" stroke-width="1.5" stroke-dasharray="5 5"') + ci(cx, cy, r, '#A1887F', C.osc) + ln(cx + r, cy, 178, cy, '#6D4C41', 3) + ci(178, cy, 4, C.osc) + ln(178, cy, 178, alt - 26, '#6D4C41', 3) + pa('M158,' + (alt - 26) + ' l40,0 l-6,34 l-28,0 Z', '#78909C', C.osc, 2) + ln(cx, cy, mx, my, '#455A64', 9, ' stroke-linecap="round"') + ci(mx, my, 9, '#C2552E', C.osc) + ci(cx, cy, 5, '#fff', C.osc) +
      lab(292, 52, 'balde: 20 kg') + lab(292, 90, 'eje: ' + EJE + ' cm') + lab(292, 114, 'manivela: ' + largo + ' cm', 'middle', '#A33F1D') + lab(292, 152, 'fuerza en la mano') + lab(292, 176, 'como ' + String(Math.round(20 * EJE / largo * 10) / 10).replace('.', ',') + ' kg', 'middle', '#066A6E', 17), 360, 214); }
  T.torno = torno;
  function monigote(x, y, c) { return ci(x, y - 56, 11, '#FFCC80', C.osc) + pa('M' + x + ',' + (y - 45) + ' l8,24 M' + (x + 8) + ',' + (y - 21) + ' l-14,21 M' + (x + 8) + ',' + (y - 21) + ' l8,21 M' + (x + 2) + ',' + (y - 38) + ' l28,6', null, c || '#37474F', 6); }
  function arrastre(ruedas) { var s = rc(10, 170, 340, 8, '#A1887F', null, 2) + monigote(70, 168) + rc(104, 112 - (ruedas ? 14 : -8), 108, 50, '#FFCC80', C.osc, 4) + lab(158, 142 - (ruedas ? 14 : -8), 'carga');
    if (ruedas) s += ci(126, 158, 12, '#455A64', C.osc) + ci(190, 158, 12, '#455A64', C.osc) + fl(228, 130, 262, 130, '#087E83', 3) + lab(262, 108, 'poca fuerza', 'middle', '#066A6E');
    else { for (var i = 0; i < 12; i++) s += ln(108 + i * 9, 178, 100 + i * 9, 188, '#A33F1D', 2); s += fl(232, 146, 336, 146, '#C2552E', 6) + lab(284, 120, 'mucha fuerza', 'middle', '#A33F1D') + lab(158, 208, 'la caja roza el piso'); }
    return hoja(s, 360, 218); }
  ej('manivela_rueda', function (el) { escena(el, sel('m', 'Qué vemos', [['manivela', 'Manivela y eje'], ['rueda', 'Arrastrar o rodar'], ['comparar', 'Herramienta simple o con mecanismo']], 'manivela'), function (o) { var m = o.m || 'manivela';
    if (m === 'manivela') return [{ vis: torno(0, 10), txt: 'Para subir el balde hacemos girar una <b>manivela</b> unida a un eje, donde se enrolla la soga.' }, { vis: anim(function (a) { return torno(a, 10); }, 0), txt: 'La manivela mide <b>el doble</b> que el radio del eje: hacemos <b>la mitad</b> de fuerza (sin contar el roce).' }, { vis: torno(30, 20), txt: 'Con una manivela de 20 cm, 4 veces el eje, hacemos <b>la cuarta parte</b>.' }, { vis: anim(function (a) { return torno(a, 25); }, 0), txt: 'Lo que se gana en fuerza se paga con <b>camino</b>: la mano recorre un círculo más grande.' }];
    if (m === 'rueda') return [{ vis: arrastre(false), txt: 'Al <b>arrastrar</b>, la caja entera roza contra el piso.' }, { vis: arrastre(true), txt: 'Con <b>ruedas</b>, la carga <b>rueda</b> y el rozamiento es mucho menor: se empuja con menos fuerza.' }, { vis: fila([['<div class="tec-emo">🧳</div>', 'Valija con ruedas'], ['<div class="tec-emo">🛒</div>', 'Carrito'], ['<div class="tec-emo">🚲</div>', 'Bicicleta']]), txt: 'La rueda gira alrededor de un <b>eje</b>. En una subida o en un piso muy irregular, igual puede costar.' }];
    return [{ vis: fila([['<div class="tec-emo">🍴</div>', 'Tenedor: herramienta simple'], ['<div class="tec-emo">🌀</div>', 'Batidor a manivela: con mecanismo']]), txt: 'Una <b>herramienta simple</b> casi no tiene piezas que se muevan entre sí. Una <b>con mecanismo</b> transforma el movimiento de la mano.' }, { vis: tabla(['Batir claras', 'Tenedor', 'Batidor a manivela'], [['Movimiento', 'la muñeca va y viene', 'gira la manivela'], ['Vueltas de la punta', '1 por vuelta de la mano', 'varias por cada vuelta'], ['Cansancio y tiempo', 'más', 'menos']]), txt: 'Comparamos <b>esfuerzo y tiempo</b> en la misma tarea. Podés comprobarlo en casa con agua y detergente.' }, { vis: tabla(['', 'Tenedor', 'Batidor a manivela'], [['Piezas', 'una', 'varias'], ['Limpieza y arreglo', 'muy fácil', 'más difícil'], ['Cuidado', 'puntas', 'dedos lejos de los engranajes']]), txt: 'El mecanismo no es gratis: tiene más piezas y pide otros <b>cuidados de seguridad</b>.' }, { vis: carta('🦺 Usar cada herramienta para lo suyo · revisar que no esté rota · pedir ayuda a una persona adulta con las que cortan'), txt: 'La mejor herramienta depende de la tarea, y siempre se usa con cuidado.' }]; }); });
  pr('manivela_rueda', function (el, p, api) { var u = {}, Q = [
    ['El eje tiene 5 cm de radio. ¿Con qué manivela hacés MENOS fuerza?', '30 cm', ['10 cm', '15 cm']], ['El eje tiene 5 cm. La manivela mide 20 cm. ¿La fuerza es qué parte del peso (sin contar el roce)?', 'La cuarta parte', ['La mitad', 'El doble']],
    ['Con una manivela más larga, ¿qué pasa con el camino de la mano en cada vuelta?', 'Es más largo', ['Es más corto', 'No cambia']], ['¿Por qué cuesta menos llevar una caja con ruedas?', 'Porque rueda y el rozamiento es menor', ['Porque la caja pesa menos', 'Porque el piso desaparece']],
    ['¿Cuál es una herramienta CON mecanismo?', 'Batidor a manivela', ['Cuchara', 'Tenedor']], ['Una desventaja frecuente de una herramienta con mecanismo es…', 'Tiene más piezas para limpiar y arreglar', ['Siempre cansa más', 'No sirve para repetir tareas']]];
    elegir(el, api, function () { var q = Q[rot(Q.length, u)]; return { cons: q[0], html: '', ops: mezclar([q[1]].concat(q[2])), ok: q[1], bien: '¡Bien! ' + q[1] + '.' }; }); });

  // =====================================================================================
  // 3) ARTEFACTOS POR DENTRO: partes y función (accionamiento, transmisión, acción sobre el material, sostén)
  var FUN = { acc: ['Accionamiento', 'recibe la fuerza de quien lo usa', '#C2552E'], tra: ['Transmisión', 'lleva y cambia el movimiento', '#087E83'], act: ['Acción sobre el material', 'hace el trabajo: bate, ralla o corta', '#5E35B1'], sos: ['Sostén', 'sujeta las piezas y permite agarrarlo', '#6D4C41'] };
  var ART = { batidor: { n: 'Batidor a manivela', partes: [['acc', 'manivela', [268, 66]], ['tra', 'rueda grande y piñones', [196, 60]], ['act', 'varillas que baten', [150, 186]], ['sos', 'mango y armazón', [150, 22]]] },
    rallador: { n: 'Rallador a manivela', partes: [['acc', 'manivela', [300, 92]], ['tra', 'eje', [232, 92]], ['act', 'tambor con filos', [150, 108]], ['sos', 'carcasa y mango', [128, 182]]] },
    sacapuntas: { n: 'Sacapuntas a manivela', partes: [['acc', 'manivela', [296, 70]], ['tra', 'eje y engranaje', [218, 104]], ['act', 'fresa con filos', [146, 104]], ['sos', 'caja y base', [92, 176]]] } };
  function parteArt(k, id, c) { var on = function (x) { return id === x ? FUN[x][2] : null; }, col = function (x, base) { return on(x) || (id ? '#E0E4E6' : base); };
    var s = '';
    if (k === 'batidor') { s += rc(132, 8, 36, 54, col('sos', '#A1887F'), C.osc, 10) + rc(143, 58, 14, 76, col('sos', '#B0BEC5'), C.osc, 3);
      s += engranaje(196, 90, 34, 10, col('tra', '#FFE082')) + engranaje(132, 128, 13, 0, col('tra', '#FFD54F')) + engranaje(170, 128, 13, 12, col('tra', '#FFD54F'));
      [132, 170].forEach(function (x) { s += ln(x, 128, x, 160, col('act', '#78909C'), 6) + '<ellipse cx="' + x + '" cy="184" rx="16" ry="26" fill="none" stroke="' + col('act', '#78909C') + '" stroke-width="5"/><ellipse cx="' + x + '" cy="184" rx="6" ry="26" fill="none" stroke="' + col('act', '#78909C') + '" stroke-width="4"/>'; });
      s += ln(196, 90, 268, 66, col('acc', '#C2552E'), 9, ' stroke-linecap="round"') + rc(262, 46, 14, 34, col('acc', '#C2552E'), C.osc, 6); }
    if (k === 'rallador') { s += pa('M82,70 L196,70 L196,150 L82,150 Z', col('sos', '#B0BEC5'), C.osc, 2.5) + pa('M112,70 L104,34 L172,34 L164,70 Z', col('sos', '#CFD8DC'), C.osc, 2) + pa('M110,150 L96,206 L132,206 L146,150 Z', col('sos', '#A1887F'), C.osc, 2) + rc(98, 84, 92, 52, col('act', '#FFE0B2'), C.osc, 24);
      for (var i = 0; i < 12; i++) s += pa('M' + (112 + (i % 4) * 20) + ',' + (96 + Math.floor(i / 4) * 15) + ' l8,0 l-4,-7 Z', '#fff', C.osc, 1.5);
      s += rc(190, 103, 80, 14, col('tra', '#78909C'), C.osc, 3) + ln(268, 110, 300, 92, col('acc', '#C2552E'), 9, ' stroke-linecap="round"') + rc(294, 70, 14, 30, col('acc', '#C2552E'), C.osc, 6); }
    if (k === 'sacapuntas') { s += rc(70, 62, 190, 96, col('sos', '#90CAF9'), C.osc, 12) + rc(58, 158, 214, 28, col('sos', '#64B5F6'), C.osc, 5) + rc(82, 74, 128, 60, '#fff', C.gris, 6);
      s += rc(108, 84, 78, 40, col('act', '#B0BEC5'), C.osc, 8); for (var j = 0; j < 6; j++) s += ln(116 + j * 12, 85, 108 + j * 12, 123, C.osc, 2.5);
      s += rc(186, 98, 56, 12, col('tra', '#78909C'), C.osc, 3) + engranaje(228, 104, 18, 0, col('tra', '#FFE082')) + pa('M20,98 L92,98 L108,104 L92,110 L20,110 Z', '#FDD835', C.osc, 2) + tx(26, 90, 'lápiz', { s: 11, w: 700 }) + ln(246, 104, 296, 70, col('acc', '#C2552E'), 9, ' stroke-linecap="round"') + rc(290, 48, 14, 30, col('acc', '#C2552E'), C.osc, 6); }
    return s; }
  function artefacto(k, id, o) { o = o || {}; var A = ART[k], s = parteArt(k, id);
    if (o.puntos) o.puntos.forEach(function (q, i) { var w = A.partes.filter(function (x) { return x[0] === q; })[0][2]; s += '<g class="nat-tap" data-t="' + q + '"' + (o.letras ? ' data-l="' + o.letras[i] + '"' : '') + '><circle cx="' + w[0] + '" cy="' + w[1] + '" r="14" fill="#fff" stroke="' + C.osc + '" stroke-width="2"/>' + tx(w[0], w[1] + 5, o.letras ? o.letras[i] : '●', { a: 'middle', s: 14, w: 900 }) + '</g>'; });
    return hoja(s, 340, 218); }
  T.artefacto = artefacto; T.ART = ART; T.FUN = FUN;
  ej('artefacto_partes', function (el, p) { var a0 = (p && p.objeto) || 'batidor'; escena(el, sel('m', 'Artefacto', Object.keys(ART).map(function (k) { return [k, ART[k].n]; }), a0), function (o) { var k = ART[o.m] ? o.m : a0, A = ART[k];
    var P = [{ vis: artefacto(k), txt: 'Miramos un <b>' + A.n.toLowerCase() + '</b> como si fuera transparente. Cada parte tiene una <b>función</b>.' }];
    A.partes.forEach(function (q) { P.push({ vis: artefacto(k, q[0]) + '<p class="nat-et" style="color:' + FUN[q[0]][2] + '">' + FUN[q[0]][0].toUpperCase() + '</p>', txt: '<b>' + q[1].charAt(0).toUpperCase() + q[1].slice(1) + '</b>: ' + FUN[q[0]][1] + '.' }); });
    P.push({ vis: artefacto(k) + nota('mano → accionamiento → transmisión → acción sobre el material'), txt: k === 'batidor' ? 'La rueda grande mueve piñones chicos: las varillas giran <b>más rápido</b> que la manivela.' : k === 'rallador' ? 'La manivela hace girar el eje y, con él, el tambor: los filos pasan una y otra vez por el alimento. <b>No se acercan los dedos.</b>' : 'La manivela mueve el eje y la fresa gira alrededor de la punta del lápiz, sacando virutas. (Dibujo simplificado.)' });
    return P; }); });
  pr('artefacto_partes', function (el, p, api) { var u = {}, Q = []; Object.keys(ART).forEach(function (k) { Object.keys(FUN).forEach(function (f) { Q.push([k, f]); }); });
    tocar(el, api, function () { var q = Q[rot(Q.length, u)], F = FUN[q[1]]; return { cons: ART[q[0]].n + ': tocá la parte que <b>' + F[1] + '</b>.', svg: artefacto(q[0], null, { puntos: ['acc', 'tra', 'act', 'sos'], letras: mezclar(['A', 'B', 'C', 'D']) }), ok: q[1], ayuda: 'Pensá qué parte ' + F[1] + '.', bien: '¡Sí! Es el sistema de ' + F[0].toLowerCase() + '.' }; }); });

  Object.assign(T, { ej: ej, pr: pr, prDibujo: prDibujo, prCajas: prCajas, prOrden: prOrden, pa: pa, g: g, hoja: hoja, lab: lab, fila: fila, tabla: tabla, carta: carta, anim: anim, giro: giro, engranaje: engranaje, rad: rad, biela: biela, monigote: monigote });
  N.tec = T;

  var css = document.createElement('style');
  css.textContent = '.tec-fila{display:flex;flex-wrap:wrap;gap:10px;justify-content:center}.tec-fila>div{display:flex;flex-direction:column;align-items:center;text-align:center;max-width:150px;gap:4px}.tec-fila svg{max-width:150px}.tec-emo{font-size:3.4rem;line-height:1.1}.tec-tabla{width:100%;border-collapse:collapse;margin:8px 0;font-size:.95rem}.tec-tabla th,.tec-tabla td{border:2px solid #D7F0E9;padding:6px 8px;text-align:left;vertical-align:top;background:#fff}.tec-tabla th{background:#F3FBF7}.tec-anim>p{text-align:center;margin:2px 0}.tec-mover{border:2px solid #087E83;background:#fff;color:#066A6E;border-radius:999px;padding:6px 18px;font:inherit;font-weight:800;cursor:pointer}';
  document.head.appendChild(css);
})();
