/* PLANTILLAS DE ARTE para las clases animadas (dibujos propios de las clases, distintos de los de la lección).
   mezcla, circulo, perspectiva, luz, ritmo, teclado, onda_voz, curva_drama, niveles_cuerpo, zoom_planos, camara_angulo, tres_puntos, tipo_cambia, grilla_arma, contraste_texto, turnos_debate, refuta_pasos, ganar_ganar. Pasos = frases de voz (ver tools/clase/revisar_pasos.py y GUIA.md). */
(function () {
  var w = W, C = w.C;
  // sonido propio (notas del teclado y golpes del ritmo), bajito para no tapar la voz
  var AU = (function () { var ctx = null; function c() { try { if (!ctx) { var AC = window.AudioContext || window.webkitAudioContext; if (!AC) return null; ctx = new AC(); } if (ctx.state === 'suspended') ctx.resume(); return ctx; } catch (_) { return null; } }
    return { nota: function (m, d) { var x = c(); if (!x) return; var o = x.createOscillator(), g = x.createGain(), t = x.currentTime + .02; o.type = 'triangle'; o.frequency.value = 440 * Math.pow(2, (m - 69) / 12); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.18, t + .02); g.gain.linearRampToValueAtTime(0, t + (d || .6)); o.connect(g); g.connect(x.destination); o.start(t); o.stop(t + (d || .6) + .05); },
      golpe: function (fuerte) { var x = c(); if (!x) return; var n = x.createBufferSource(), b = x.createBuffer(1, x.sampleRate * .06, x.sampleRate), d = b.getChannelData(0); for (var i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / d.length); n.buffer = b; var g = x.createGain(); g.gain.value = fuerte ? .35 : .15; n.connect(g); g.connect(x.destination); n.start(); } }; })();
  function ahora(tl, f) { tl.call(f, null, '>'); }

  // mezcla: {titulo, a:{color, nombre}, b:{color, nombre}, resultado:{color, nombre}} — 3 pasos: aparece A, aparece B, se mezclan
  T.mezcla = { n: function () { return 3; }, armar: function (g, tl, B, d) {
    var ti = d.titulo ? w.titulo(g, d.titulo) : null, cy = 620;
    var a = w.pieza(g, 640, cy); w.el('circle', { r: 170, fill: d.a.color, opacity: .92 }, a); w.txt(a, 0, 230, d.a.nombre, 44, C.txt);
    var b = w.pieza(g, 1280, cy); w.el('circle', { r: 170, fill: d.b.color, opacity: .92 }, b); w.txt(b, 0, 230, d.b.nombre, 44, C.txt);
    var r = w.pieza(g, 960, cy); w.el('circle', { r: 210, fill: d.resultado.color, filter: 'url(#sombra)' }, r); w.txt(r, 0, 290, d.resultado.nombre, 60, C.sol, { 'font-weight': 900 });
    var mas = w.pieza(g, 960, cy); w.txt(mas, 0, 0, '+', 120, C.txt);
    B(0); if (ti) w.IN(tl, ti, 0); w.IN(tl, a, ti ? '<.1' : 0, { x: -200, y: 0 });
    B(1); w.IN(tl, b, 0, { x: 200, y: 0 }); w.IN(tl, mas, '<', { scale: 0 });
    B(2); tl.to(a.parentNode, { attr: { transform: 'translate(860 ' + cy + ')' }, duration: .9, ease: 'power2.inOut' }, '>'); tl.to(b.parentNode, { attr: { transform: 'translate(1060 ' + cy + ')' }, duration: .9, ease: 'power2.inOut' }, '<'); w.OUT(tl, mas, '<');
    tl.to([a, b], { opacity: 0, duration: .4 }, '>-.2'); w.IN(tl, r, '<', { scale: .3, y: 0, ease: 'back.out(2)' }); ahora(tl, function () { if (window.SFX) SFX.play('ding'); });
  } };

  // circulo: {titulo} — 3 pasos: primarios, secundarios, terciarios (y el círculo gira)
  var CIR = ['#FDD835', '#FFB300', '#FB8C00', '#F4511E', '#E53935', '#C2185B', '#8E24AA', '#5E35B1', '#1E88E5', '#00897B', '#43A047', '#9CCC65'], TIPO = [0, 2, 1, 2, 0, 2, 1, 2, 0, 2, 1, 2];
  T.circulo = { n: function () { return 3; }, armar: function (g, tl, B, d) {
    var ti = w.titulo(g, d.titulo || 'EL CÍRCULO CROMÁTICO'), cx = 960, cy = 640, R = 300, ri = 140, rueda = w.pieza(g, cx, cy), seg = [[], [], []];
    CIR.forEach(function (col, i) { var a0 = (i - .5) / 12 * 2 * Math.PI - Math.PI / 2, a1 = (i + .5) / 12 * 2 * Math.PI - Math.PI / 2, P = function (r, a) { return (r * Math.cos(a)).toFixed(1) + ' ' + (r * Math.sin(a)).toFixed(1); };
      var p = w.el('path', { d: 'M' + P(ri, a0) + ' L' + P(R, a0) + ' A' + R + ' ' + R + ' 0 0 1 ' + P(R, a1) + ' L' + P(ri, a1) + ' A' + ri + ' ' + ri + ' 0 0 0 ' + P(ri, a0) + ' Z', fill: col, stroke: '#0b1f21', 'stroke-width': 6, opacity: 0 }, rueda); seg[TIPO[i]].push(p); });
    var et = ['PRIMARIOS', 'SECUNDARIOS', 'TERCIARIOS'].map(function (s) { var p = w.pieza(g, cx, cy); w.txt(p, 0, 0, s, 34, C.sol, { 'font-weight': 900 }); return p; });
    B(0); w.IN(tl, ti, 0); tl.set(rueda, { opacity: 1 }, '<'); tl.to(seg[0], { opacity: 1, duration: .5, stagger: .25 }, '>'); w.IN(tl, et[0], '<');
    B(1); w.OUT(tl, et[0], 0); tl.to(seg[1], { opacity: 1, duration: .5, stagger: .25 }, '>'); w.IN(tl, et[1], '<');
    B(2); w.OUT(tl, et[1], 0); tl.to(seg[2], { opacity: 1, duration: .4, stagger: .12 }, '>'); w.IN(tl, et[2], '<'); tl.to(rueda, { rotation: 360, svgOrigin: '0 0', duration: 2.4, ease: 'power2.inOut' }, '>');
  } };

  // perspectiva: {titulo, fuga: 1 | 2} — 4 pasos: horizonte, punto(s) de fuga, líneas de fuga, volumen
  T.perspectiva = { n: function () { return 4; }, armar: function (g, tl, B, d) {
    var ti = d.titulo ? w.titulo(g, d.titulo) : null, hz = 470, dos = d.fuga === 2, PF = dos ? [[220, hz], [1700, hz]] : [[1250, hz]];
    var hor = w.el('line', { x1: 160, y1: hz, x2: 1760, y2: hz, stroke: C.aqua, 'stroke-width': 6, 'stroke-dasharray': 1600, 'stroke-dashoffset': 1600 }, g); var lh = w.pieza(g, dos ? 960 : 330, hz - 34); w.txt(lh, 0, 0, 'línea de horizonte', 30, C.aqua);
    var pf = PF.map(function (q, i) { var p = w.pieza(g, q[0], q[1]); w.el('circle', { r: 18, fill: C.coral }, p); w.txt(p, 0, -48, dos ? 'PF' + (i + 1) : 'PUNTO DE FUGA', 30, C.coral, { 'font-weight': 900 }); return p; });
    var V = dos ? [[960, 560], [960, 900]] : [[620, 640], [960, 640], [620, 900], [960, 900]], L = [];
    V.forEach(function (v) { PF.forEach(function (q) { L.push(w.el('line', { x1: v[0], y1: v[1], x2: q[0], y2: q[1], stroke: C.sol, 'stroke-width': 4, 'stroke-dasharray': 2000, 'stroke-dashoffset': 2000, opacity: .8 }, g)); }); });
    var vol = w.pieza(g, 0, 0), t = dos ? null : .38, cara;
    if (dos) { var a = function (v, q, k) { return [v[0] + (q[0] - v[0]) * k, v[1] + (q[1] - v[1]) * k]; }, a1 = a(V[0], PF[0], .3), a2 = a(V[1], PF[0], .3), b1 = a(V[0], PF[1], .3), b2 = a(V[1], PF[1], .3);
      w.el('path', { d: 'M' + V[0] + ' L' + a1 + ' L' + a2 + ' L' + V[1] + ' Z', fill: '#FFB74D', stroke: '#0b1f21', 'stroke-width': 5 }, vol); w.el('path', { d: 'M' + V[0] + ' L' + b1 + ' L' + b2 + ' L' + V[1] + ' Z', fill: '#FFCC80', stroke: '#0b1f21', 'stroke-width': 5 }, vol); cara = w.el('line', { x1: 960, y1: 560, x2: 960, y2: 900, stroke: '#fff', 'stroke-width': 8 }, g); }
    else { var P = function (v) { return [v[0] + (PF[0][0] - v[0]) * t, v[1] + (PF[0][1] - v[1]) * t]; }; w.el('path', { d: 'M620 640 L' + P([620, 640]) + ' L' + P([960, 640]) + ' L960 640 Z', fill: '#FFE0B2', stroke: '#0b1f21', 'stroke-width': 5 }, vol); w.el('path', { d: 'M960 640 L' + P([960, 640]) + ' L' + P([960, 900]) + ' L960 900 Z', fill: '#FFB74D', stroke: '#0b1f21', 'stroke-width': 5 }, vol);
      cara = w.el('rect', { x: 620, y: 640, width: 340, height: 260, fill: '#FFCC80', stroke: '#0b1f21', 'stroke-width': 5, opacity: 0 }, g); }
    B(0); if (ti) w.IN(tl, ti, 0); tl.to(hor, { attr: { 'stroke-dashoffset': 0 }, duration: 1, ease: 'power2.inOut' }, ti ? '<.2' : '>'); w.IN(tl, lh, '<.4');
    B(1); pf.forEach(function (p, i) { w.IN(tl, p, i ? '<.2' : 0, { scale: 0, y: 0, ease: 'back.out(3)' }); }); if (!dos) tl.to(cara, { opacity: 1, duration: .4 }, '<'); else tl.from(cara, { opacity: 0, duration: .4 }, '<');
    B(2); tl.to(L, { attr: { 'stroke-dashoffset': 0 }, duration: .8, stagger: .15, ease: 'power2.out' }, '>');
    B(3); w.IN(tl, vol, 0, { scale: 1, y: 0 }); tl.to(L, { opacity: .25, duration: .5 }, '<'); ahora(tl, function () { if (window.SFX) SFX.play('ding'); });
  } };

  // luz: {titulo} — 4 pasos: esfera plana, luz, brillo y sombra propia, sombra proyectada (la luz se mueve)
  T.luz = { n: function () { return 4; }, armar: function (g, tl, B, d) {
    var ti = d.titulo ? w.titulo(g, d.titulo) : null, defs = w.el('defs', {}, g), id = 'luzE' + Math.round(Math.random() * 1e6), gr = w.el('radialGradient', { id: id, cx: '35%', cy: '30%', r: '75%' }, defs);
    var s0 = w.el('stop', { offset: '0', 'stop-color': '#9E9E9E' }, gr), s1 = w.el('stop', { offset: '.3', 'stop-color': '#9E9E9E' }, gr), s2 = w.el('stop', { offset: '1', 'stop-color': '#9E9E9E' }, gr);
    var piso = w.el('ellipse', { cx: 1080, cy: 870, rx: 260, ry: 40, fill: 'rgba(0,0,0,.55)', opacity: 0 }, g), bola = w.pieza(g, 960, 620); w.el('circle', { r: 220, fill: 'url(#' + id + ')' }, bola);
    var lamp = w.pieza(g, 560, 300); w.emoji(lamp, 0, 0, '💡', 120); var rayo = w.flecha(g, 620, 340, 820, 470, C.sol, 8);
    B(0); if (ti) w.IN(tl, ti, 0); w.IN(tl, bola, ti ? '<.1' : 0, { scale: .6, y: 0 });
    B(1); w.IN(tl, lamp, 0, { scale: 0, y: 0 }); w.dibujarFlecha(tl, rayo, '>');
    B(2); tl.to(s0, { attr: { 'stop-color': '#FFFFFF' }, duration: .7 }, '>'); tl.to(s2, { attr: { 'stop-color': '#212121' }, duration: .9 }, '<');
    B(3); tl.to(piso, { opacity: 1, duration: .6 }, '>'); tl.to(lamp.parentNode, { attr: { transform: 'translate(1360 300)' }, duration: 1.6, ease: 'power1.inOut' }, '>'); tl.to(gr, { attr: { cx: '65%' }, duration: 1.6, ease: 'power1.inOut' }, '<'); tl.to(piso, { attr: { cx: 840 }, duration: 1.6, ease: 'power1.inOut' }, '<'); tl.to(rayo, { opacity: 0, duration: .3 }, '<');
  } };

  // ritmo: {titulo, compas: 4, figuras: [1, .5, .5, 2]} — 1 + figuras pasos: pentagrama y pulso, después cada figura (suena)
  function notaClase(p, x, y, v) { w.el('ellipse', { cx: x, cy: y, rx: 26, ry: 19, transform: 'rotate(-20 ' + x + ' ' + y + ')', fill: v >= 2 ? 'none' : C.txt, stroke: C.txt, 'stroke-width': 7 }, p); if (v < 4) w.el('line', { x1: x + 24, y1: y - 6, x2: x + 24, y2: y - 130, stroke: C.txt, 'stroke-width': 7 }, p); if (v === .5) w.el('path', { d: 'M' + (x + 24) + ' ' + (y - 130) + ' q34 26 26 76', fill: 'none', stroke: C.txt, 'stroke-width': 7 }, p); }
  T.ritmo = { n: function (d) { return 1 + d.figuras.length; }, armar: function (g, tl, B, d) {
    var ti = d.titulo ? w.titulo(g, d.titulo) : null, c = d.compas || 4, tot = Math.max(c, d.figuras.reduce(function (a, b) { return a + b; }, 0)), pen = w.pieza(g, 0, 0), y0 = 520;
    for (var i = 0; i < 5; i++) w.el('line', { x1: 220, y1: y0 + i * 40, x2: 1700, y2: y0 + i * 40, stroke: C.suave, 'stroke-width': 4 }, pen); w.el('line', { x1: 1700, y1: y0, x2: 1700, y2: y0 + 160, stroke: C.txt, 'stroke-width': 8 }, pen);
    w.txt(pen, 290, y0 + 45, String(c), 90, C.txt, { 'font-weight': 900 }); w.txt(pen, 290, y0 + 125, '4', 90, C.txt, { 'font-weight': 900 });
    var pul = w.pieza(g, 0, 0); for (var k = 0; k < c; k++) { w.el('circle', { cx: 420 + k * 1200 / c + 60, cy: 860, r: k ? 26 : 36, fill: k ? C.aqua : C.coral }, pul); }
    var x = 430, F = d.figuras.map(function (v) { var p = w.pieza(g, 0, 0); notaClase(p, x + 30, y0 + 100, v); var nom = { 4: 'redonda', 2: 'blanca', 1: 'negra', .5: 'corchea' }[v]; w.txt(p, x + 30, y0 + 230, nom, 30, C.sol); x += 1200 * v / tot; return p; });
    B(0); if (ti) w.IN(tl, ti, 0); w.IN(tl, pen, ti ? '<.1' : 0, { y: 30 }); w.IN(tl, pul, '>'); for (var j = 0; j < c; j++) (function (j) { tl.call(function () { AU.golpe(j === 0); }, null, '>' + (j ? .45 : .05)); })(j);
    F.forEach(function (p, k) { B(k + 1); w.IN(tl, p, 0, { scale: .4, y: 0, ease: 'back.out(2.5)' }); ahora(tl, function () { AU.nota(76, Math.min(.5, d.figuras[k] * .3)); }); });
  } };

  // teclado: {titulo, notas: [60, 64, 67], acorde: true?} — 1 + notas pasos: el teclado, cada tecla se ilumina y suena (con acorde: al final suenan juntas)
  T.teclado = { n: function (d) { return 1 + d.notas.length; }, armar: function (g, tl, B, d) {
    var ti = d.titulo ? w.titulo(g, d.titulo) : null, NOM = ['Do', 'Do#', 'Re', 'Re#', 'Mi', 'Fa', 'Fa#', 'Sol', 'Sol#', 'La', 'La#', 'Si'], neg = [1, 3, 6, 8, 10], tec = w.pieza(g, 0, 0), K = {}, x = 300, y = 450;
    for (var m = 60; m <= 76; m++) if (neg.indexOf(m % 12) < 0) { K[m] = w.el('rect', { x: x, y: y, width: 128, height: 420, rx: 14, fill: '#f4f7f6', stroke: '#0b1f21', 'stroke-width': 6 }, tec); K[m].lab = w.txt(tec, x + 64, y + 380, NOM[m % 12], 32, '#0b1f21', { 'font-weight': 800 }); K[m].px = x; x += 132; }
    for (var m2 = 60; m2 <= 76; m2++) if (neg.indexOf(m2 % 12) >= 0) K[m2] = w.el('rect', { x: K[m2 - 1].px + 92, y: y, width: 80, height: 260, rx: 10, fill: '#0b1f21' }, tec);
    var L = d.notas.map(function (n, k) { var p = w.pieza(g, (K[n].px != null ? K[n].px + 64 : K[n - 1].px + 132), y - 60); w.txt(p, 0, 0, NOM[n % 12], 46, C.sol, { 'font-weight': 900 }); return p; });
    B(0); if (ti) w.IN(tl, ti, 0); w.IN(tl, tec, ti ? '<.1' : 0, { y: 40 });
    d.notas.forEach(function (n, k) { B(k + 1); tl.to(K[n], { attr: { fill: neg.indexOf(n % 12) >= 0 ? C.coral : C.sol }, duration: .25 }, '>'); w.IN(tl, L[k], '<', { scale: 0, y: 0 }); ahora(tl, function () { AU.nota(n, .7); if (d.acorde && k === d.notas.length - 1) setTimeout(function () { d.notas.forEach(function (x2) { AU.nota(x2, 1.4); }); }, 700); }); });
  } };
  // =================== ARTE III y IV (voz, teatro y audiovisual) ===================
  function linea(g, d, color, largo) { return w.el('path', { d: d, fill: 'none', stroke: color, 'stroke-width': 10, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', 'stroke-dasharray': largo, 'stroke-dashoffset': largo }, g); }

  function camara(p) { w.el('rect', { x: -85, y: -45, width: 130, height: 90, rx: 14, fill: '#CFD8DC' }, p); w.el('path', { d: 'M45 -22 L100 -48 L100 48 L45 22 Z', fill: '#90A4AE' }, p); w.el('circle', { cx: -48, cy: -72, r: 30, fill: '#90A4AE' }, p); w.el('circle', { cx: 16, cy: -72, r: 30, fill: '#90A4AE' }, p); w.el('circle', { cx: -55, cy: -14, r: 9, fill: '#FF7966' }, p); }
  function actor(p) { w.el('path', { d: 'M-34 -80 L-60 0 M34 -80 L60 0', stroke: '#CFD8DC', 'stroke-width': 26, 'stroke-linecap': 'round', fill: 'none' }, p); w.el('path', { d: 'M-62 -220 Q0 -250 62 -220 L40 -75 L-40 -75 Z', fill: '#7E57C2' }, p); w.el('circle', { cx: 0, cy: -290, r: 62, fill: '#FFCCBC' }, p); w.el('path', { d: 'M-62 -296 Q-50 -372 12 -356 Q66 -346 62 -296 Q20 -330 -62 -296 Z', fill: '#5D4037' }, p); w.el('circle', { cx: -22, cy: -290, r: 7, fill: '#17292B' }, p); w.el('circle', { cx: 22, cy: -290, r: 7, fill: '#17292B' }, p); w.el('path', { d: 'M-20 -265 q20 15 40 0', stroke: '#17292B', 'stroke-width': 5, fill: 'none' }, p); }

  // onda_voz: {titulo} — 3 pasos: volumen, tono, velocidad (tres ondas que se dibujan)
  T.onda_voz = { n: function () { return 3; }, armar: function (g, tl, B, d) {
    var ti = w.titulo(g, d.titulo || 'LA VOZ SE MANEJA');
    var F = [['VOLUMEN', function (x) { return (12 + x / 14) * Math.sin(x / 22); }], ['TONO', function (x) { return 55 * Math.sin(x / (x < 550 ? 40 : 14)); }], ['VELOCIDAD', function (x) { return 55 * Math.sin(x / 26) * Math.abs(Math.sin(x / (x < 550 ? 150 : 55))); }]];
    B(0); w.IN(tl, ti, 0);
    F.forEach(function (f, i) { var y = 400 + i * 220, p = ''; for (var x = 0; x <= 1100; x += 4) p += (x ? 'L' : 'M') + (600 + x) + ' ' + (y - f[1](x)).toFixed(1); var lab = w.pieza(g, 360, y); w.txt(lab, 0, 0, f[0], 52, [C.sol, C.coral, C.aqua][i], { 'font-weight': 900 }); var on = linea(g, p, [C.sol, C.coral, C.aqua][i], 9000);
      if (i) B(i); w.IN(tl, lab, i ? 0 : '<.2', { x: -80, y: 0 }); tl.to(on, { attr: { 'stroke-dashoffset': 0 }, duration: 1.8, ease: 'none' }, '<'); });
  } };

  // curva_drama: {titulo, hitos: ['Inicio','Conflicto','Clímax','Desenlace']} — un paso por hito: la montaña de tensión
  T.curva_drama = { n: function (d) { return d.hitos.length; }, armar: function (g, tl, B, d) {
    var ti = w.titulo(g, d.titulo || 'LA CURVA DRAMÁTICA'), n = d.hitos.length, cima = Math.max(1, n - 2);
    var P = d.hitos.map(function (h, i) { return [300 + i * 1320 / (n - 1), i <= cima ? 880 - i * 420 / cima : 800]; });
    var T2 = P.map(function (q, i) { return i ? linea(g, 'M' + P[i - 1][0] + ' ' + P[i - 1][1] + ' L' + q[0] + ' ' + q[1], C.coral, 1800) : null; });
    var H2 = d.hitos.map(function (h, i) { var p = w.pieza(g, P[i][0], P[i][1]); w.el('circle', { r: i === cima ? 34 : 22, fill: i === cima ? C.sol : C.aqua }, p); w.txt(p, 0, -66, h, 42, C.txt, { 'font-weight': 900 }); return p; });
    H2.forEach(function (p, i) { B(i); if (!i) w.IN(tl, ti, 0); else tl.to(T2[i], { attr: { 'stroke-dashoffset': 0 }, duration: .7, ease: 'power1.inOut' }, '>'); w.IN(tl, p, i ? '>' : '<.2', { scale: .2, y: 0, ease: 'back.out(2.5)' }); if (i === cima) ahora(tl, function () { if (window.SFX) SFX.play('ding'); }); });
  } };

  // niveles_cuerpo: {titulo} — 3 pasos: nivel alto, medio y bajo (siluetas)
  T.niveles_cuerpo = { n: function () { return 3; }, armar: function (g, tl, B, d) {
    var ti = w.titulo(g, d.titulo || 'TRES NIVELES EN ESCENA'); w.el('rect', { x: 220, y: 860, width: 1480, height: 18, rx: 9, fill: C.suave }, g);
    var F = [['ALTO', 480, 'M0 -330 L0 -170 M0 -285 L-80 -380 M0 -285 L80 -380 M0 -170 L-60 0 M0 -170 L60 0', -390], ['MEDIO', 960, 'M0 -210 L0 -90 M0 -170 L-80 -110 M0 -170 L80 -110 M0 -90 L90 -90 L90 0', -270], ['BAJO', 1440, 'M-100 -40 L90 -30 M-50 -38 L-90 0 M90 -30 L180 -10', -50]];
    F.forEach(function (f, i) { var p = w.pieza(g, f[1], 855); w.el('path', { d: f[2], fill: 'none', stroke: [C.sol, C.aqua, C.coral][i], 'stroke-width': 34, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, p); w.el('circle', { cx: i === 2 ? -160 : 0, cy: f[3], r: 52, fill: [C.sol, C.aqua, C.coral][i] }, p); w.txt(p, 0, 80, f[0], 50, C.txt, { 'font-weight': 900 });
      B(i); if (!i) w.IN(tl, ti, 0); w.IN(tl, p, i ? 0 : '<.2', { y: -80 }); });
  } };

  // zoom_planos: {titulo} — 4 pasos: la cámara va de plano general a plano medio, primer plano y detalle
  T.zoom_planos = { n: function () { return 4; }, armar: function (g, tl, B, d) {
    var ti = w.titulo(g, d.titulo || 'DEL PLANO GENERAL AL DETALLE');
    var sv = w.el('svg', { x: 400, y: 345, width: 1120, height: 500, viewBox: '0 0 800 400', preserveAspectRatio: 'xMidYMid slice' }, g);
    var R = function (a) { return w.el('rect', a, sv); }, Ci = function (a) { return w.el('circle', a, sv); };
    R({ x: 0, y: 0, width: 800, height: 400, fill: '#1A237E' }); Ci({ cx: 690, cy: 70, r: 34, fill: '#FFF9C4' }); R({ x: 0, y: 320, width: 800, height: 80, fill: '#37474F' }); [60, 150, 560, 650].forEach(function (x, i) { R({ x: x, y: 150 + (i % 2) * 40, width: 80, height: 170 - (i % 2) * 40, fill: '#283593' }); R({ x: x + 22, y: 190 + (i % 2) * 40, width: 24, height: 30, fill: '#FFD54F' }); });
    w.el('path', { d: 'M400 190 L400 260 M400 205 L372 245 M400 205 L432 232 M400 260 L382 330 M400 260 L418 330', fill: 'none', stroke: '#FF8A65', 'stroke-width': 14, 'stroke-linecap': 'round' }, sv);
    Ci({ cx: 400, cy: 168, r: 24, fill: '#FFCCBC' }); Ci({ cx: 391, cy: 165, r: 3.4, fill: '#212121' }); Ci({ cx: 409, cy: 165, r: 3.4, fill: '#212121' }); w.el('path', { d: 'M391 178 q9 6 18 0', fill: 'none', stroke: '#212121', 'stroke-width': 2 }, sv); R({ x: 430, y: 224, width: 18, height: 12, rx: 2, fill: '#FFEE58' }); w.el('path', { d: 'M430 224 l9 7 l9 -7', fill: 'none', stroke: '#212121', 'stroke-width': 1 }, sv);
    w.el('rect', { x: 400, y: 345, width: 1120, height: 500, fill: 'none', stroke: C.txt, 'stroke-width': 12, rx: 8 }, g);
    var V = [['PLANO GENERAL', '0 0 800 400'], ['PLANO MEDIO', '280 130 240 120'], ['PRIMER PLANO', '350 137 100 50'], ['PLANO DETALLE', '418 218 42 21']];
    var L = V.map(function (v) { var p = w.pieza(g, 960, 905); w.txt(p, 0, 0, v[0], 56, C.sol, { 'font-weight': 900 }); return p; });
    V.forEach(function (v, i) { B(i); if (!i) { w.IN(tl, ti, 0); w.IN(tl, L[0], '<.2'); } else { w.OUT(tl, L[i - 1], 0); tl.to(sv, { attr: { viewBox: v[1] }, duration: 1.2, ease: 'power2.inOut' }, '<'); w.IN(tl, L[i], '<.4'); } });
  } };

  // camara_angulo: {titulo} — 3 pasos: la cámara se mueve: normal, picado, contrapicado
  T.camara_angulo = { n: function () { return 3; }, armar: function (g, tl, B, d) {
    var ti = w.titulo(g, d.titulo || 'DÓNDE SE PARA LA CÁMARA'); var esc = w.el('g', { transform: 'translate(0 -60)' }, g); w.el('rect', { x: 220, y: 900, width: 1480, height: 16, rx: 8, fill: C.suave }, esc);
    var act = w.pieza(esc, 1400, 900); actor(act);
    var ojo = [1400, 610], Y = [640, 320, 870], rayo = w.el('line', { x1: 600, y1: 640, x2: ojo[0] - 190, y2: ojo[1], stroke: C.coral, 'stroke-width': 8, 'stroke-dasharray': '24 18' }, esc);
    var cam = w.pieza(esc, 500, 640); camara(cam);
    var L = ['ÁNGULO NORMAL', 'PICADO · desde arriba', 'CONTRAPICADO · desde abajo'].map(function (s) { var p = w.pieza(g, 960, 915); w.txt(p, 0, 0, s, 52, C.sol, { 'font-weight': 900 }); return p; });
    L.forEach(function (p, i) { B(i); if (!i) { w.IN(tl, ti, 0); w.IN(tl, act, '<.1', { y: 20 }); w.IN(tl, cam, '<.2', { x: -100, y: 0 }); tl.from(rayo, { opacity: 0, duration: .3 }, '<'); } else { w.OUT(tl, L[i - 1], 0); tl.to(cam.parentNode, { attr: { transform: 'translate(500 ' + Y[i] + ')' }, duration: 1.1, ease: 'power2.inOut' }, '<'); tl.to(rayo, { attr: { y1: Y[i] }, duration: 1.1, ease: 'power2.inOut' }, '<'); } w.IN(tl, p, '<.3'); });
  } };

  // tres_puntos: {titulo} — 3 pasos: se encienden la luz principal, la de relleno y el contraluz (planta del set)
  T.tres_puntos = { n: function () { return 3; }, armar: function (g, tl, B, d) {
    var ti = w.titulo(g, d.titulo || 'TRES LUCES, VISTAS DESDE ARRIBA'), suj = w.pieza(g, 960, 640); w.el('ellipse', { rx: 105, ry: 52, fill: '#7E57C2' }, suj); w.el('circle', { r: 48, fill: '#5D4037' }, suj); w.el('ellipse', { cx: 0, cy: 46, rx: 14, ry: 10, fill: '#FFCCBC' }, suj); var cam = w.pieza(g, 960, 940); var gc = w.el('g', { transform: 'rotate(-90)' }, cam); camara(gc);
    var F = [['PRINCIPAL', 470, 790, '#FFD54F', .6], ['RELLENO', 1450, 790, '#90CAF9', .35], ['CONTRALUZ', 1380, 450, '#FFAB91', .55]];
    F.forEach(function (f, i) { var dx = 960 - f[1], dy = 640 - f[2], m = Math.sqrt(dx * dx + dy * dy), nx = -dy / m * 110, ny = dx / m * 110;
      var haz = w.el('polygon', { points: f[1] + ',' + f[2] + ' ' + (960 + nx) + ',' + (640 + ny) + ' ' + (960 - nx) + ',' + (640 - ny), fill: f[3], opacity: 0 }, g); g.insertBefore(haz, suj.parentNode); var p = w.pieza(g, f[1], f[2]); w.emoji(p, 0, 0, '💡', 110); w.txt(p, 0, 100, f[0], 40, f[3], { 'font-weight': 900 });
      B(i); if (!i) { w.IN(tl, ti, 0); w.IN(tl, suj, '<.1', { scale: .6, y: 0 }); w.IN(tl, cam, '<.1'); } w.IN(tl, p, '>', { scale: 0, y: 0 }); tl.to(haz, { opacity: f[4], duration: .7 }, '<.2'); });
  } };
  // =================== ARTE V y VI (diseño y debate) ===================
  function caja2(p, x, y, an, al, fill) { return w.el('rect', { x: x, y: y, width: an, height: al, rx: 18, fill: fill }, p); }
  function rotulos(g, L, y) { return L.map(function (s) { var p = w.pieza(g, 960, y); w.txt(p, 0, 0, s, 50, C.sol, { 'font-weight': 900 }); return p; }); }
  function turnar(tl, R, i) { if (i) w.OUT(tl, R[i - 1], 0); w.IN(tl, R[i], i ? '<.2' : '<.2'); }

  // tipo_cambia: {titulo, palabra} — 3 pasos: la misma palabra con serif, sin serif y decorativa
  (function () { if (document.getElementById('wave-fuentes-arte')) return; var st = document.createElement('style'); st.id = 'wave-fuentes-arte'; var u = 'https://cdn.jsdelivr.net/npm/@fontsource/'; st.textContent = '@font-face{font-family:WaveManuscrita;font-weight:700;src:url(' + u + 'dancing-script@5/files/dancing-script-latin-700-normal.woff2) format("woff2")}@font-face{font-family:WaveDecorativa;src:url(' + u + 'bungee@5/files/bungee-latin-400-normal.woff2) format("woff2")}'; document.head.appendChild(st); })();
  T.tipo_cambia = { n: function () { return 3; }, armar: function (g, tl, B, d) {
    var ti = w.titulo(g, d.titulo || 'LA LETRA TAMBIÉN HABLA'), F = [['Georgia, serif', 'CON SERIF'], ['Arial, sans-serif', 'SIN SERIF'], ['WaveDecorativa, fantasy', 'DECORATIVA']];
    var P = F.map(function (f) { var p = w.pieza(g, 960, 600); var t = w.txt(p, 0, 60, d.palabra || 'Abecedario', 200, C.txt); t.setAttribute('font-family', f[0]); t.style.fontFamily = f[0]; return p; }), R = rotulos(g, F.map(function (f) { return f[1]; }), 900);
    P.forEach(function (p, i) { B(i); if (!i) w.IN(tl, ti, 0); else w.OUT(tl, P[i - 1], 0); w.IN(tl, p, '<.2', { scale: .7, y: 0 }); turnar(tl, R, i); });
  } };

  // grilla_arma: {titulo} — 4 pasos: columnas, título, imagen y dato, texto
  T.grilla_arma = { n: function () { return 4; }, armar: function (g, tl, B, d) {
    var ti = w.titulo(g, d.titulo || 'LA GRILLA ORDENA'); var hoja = w.el('g', { transform: 'translate(0 75)' }, g); caja2(hoja, 460, 290, 1000, 640, '#f4f7f6');
    var col = w.pieza(hoja, 0, 0); for (var i = 0; i < 4; i++) w.el('rect', { x: 500 + i * 235, y: 310, width: 215, height: 600, fill: '#E91E63', opacity: .16 }, col);
    var a = w.pieza(hoja, 0, 0); caja2(a, 500, 340, 920, 120, '#C2552E'); var b = w.pieza(hoja, 0, 0); caja2(b, 500, 490, 685, 280, '#4DB6AC'); caja2(b, 1205, 490, 215, 130, '#FFD54F'); var c = w.pieza(hoja, 0, 0); [800, 840, 880].forEach(function (y) { caja2(c, 500, y, 920, 18, '#90A4AE'); });
    [col, a, b, c].forEach(function (p, i) { B(i); if (!i) w.IN(tl, ti, 0); w.IN(tl, p, i ? 0 : '<.2', { y: 40 }); }); tl.to(col, { opacity: .15, duration: .5 }, '>');
  } };

  // contraste_texto: {titulo, palabra} — 3 pasos: casi no se ve, mejora, se lee bien
  T.contraste_texto = { n: function () { return 3; }, armar: function (g, tl, B, d) {
    var ti = w.titulo(g, d.titulo || 'SIN CONTRASTE NO SE LEE'), fondo = w.pieza(g, 0, 0); caja2(fondo, 360, 380, 1200, 380, '#ECEFF1'); var letra = w.pieza(g, 960, 600), tt = w.txt(letra, 0, 40, d.palabra || 'INSCRIPCIÓN', 140, '#CFD8DC', { 'font-weight': 900 }); var R = rotulos(g, ['CASI NO SE VE', 'TODAVÍA CUESTA', 'SE LEE BIEN'], 880);
    ['#CFD8DC', '#90A4AE', '#17292B'].forEach(function (col, i) { B(i); if (!i) { w.IN(tl, ti, 0); w.IN(tl, fondo, '<.1'); w.IN(tl, letra, '<.2'); } else tl.to(tt, { attr: { fill: col }, duration: .8 }, '>'); turnar(tl, R, i); });
  } };

  // turnos_debate: {titulo, turnos: [{lado: 'favor'|'contra', txt}]} (2 a 6) — un paso por turno
  T.turnos_debate = { n: function (d) { return d.turnos.length; }, armar: function (g, tl, B, d) {
    var ti = w.titulo(g, d.titulo || 'EL ORDEN DE LOS TURNOS'), paso = 600 / d.turnos.length;
    w.el('line', { x1: 960, y1: 370, x2: 960, y2: 990, stroke: C.suave, 'stroke-width': 6 }, g);
    d.turnos.forEach(function (t, i) { var fav = t.lado === 'favor', p = w.pieza(g, fav ? 560 : 1360, 375 + i * paso + paso / 2); caja2(p, -340, -paso / 2 + 8, 680, paso - 16, fav ? C.aqua : C.coral); w.txt(p, 0, 14, (i + 1) + '. ' + t.txt, 38, '#0b1f21', { 'font-weight': 900 }); B(i); if (!i) w.IN(tl, ti, 0); w.IN(tl, p, i ? 0 : '<.2', { x: fav ? -200 : 200, y: 0 }); });
  } };

  // refuta_pasos: {titulo, afirmacion, prueba, razonamiento} — 3 pasos: tres bloques que se apilan
  T.refuta_pasos = { n: function () { return 3; }, armar: function (g, tl, B, d) {
    var ti = w.titulo(g, d.titulo || 'CÓMO REFUTAR'), F = [['AFIRMACIÓN', d.afirmacion || 'No estamos de acuerdo', C.coral], ['PRUEBA', d.prueba || 'Esto muestran los datos', C.sol], ['RAZONAMIENTO', d.razonamiento || 'Por eso se sigue que…', C.aqua]];
    F.forEach(function (f, i) { var p = w.pieza(g, 960, 870 - i * 205); caja2(p, -620, -90, 1240, 180, f[2]); w.txt(p, 0, -20, f[0], 40, '#0b1f21', { 'font-weight': 900 }); w.txt(p, 0, 48, f[1], 44, '#0b1f21'); B(i); if (!i) w.IN(tl, ti, 0); w.IN(tl, p, i ? 0 : '<.2', { y: -260, ease: 'bounce.out' }); });
  } };

  // ganar_ganar: {titulo, a, b, acuerdo} — 3 pasos: dos posiciones chocan, aparecen los intereses, se encuentra el acuerdo
  T.ganar_ganar = { n: function () { return 3; }, armar: function (g, tl, B, d) {
    var ti = w.titulo(g, d.titulo || 'DE LA POSICIÓN AL ACUERDO');
    var A1 = w.pieza(g, 640, 630); w.el('circle', { r: 200, fill: C.coral, opacity: .85 }, A1); w.txt(A1, -40, 14, d.a || 'Interés A', 42, '#0b1f21', { 'font-weight': 900 }); var B1 = w.pieza(g, 1280, 630); w.el('circle', { r: 200, fill: C.aqua, opacity: .85 }, B1); w.txt(B1, 40, 14, d.b || 'Interés B', 42, '#0b1f21', { 'font-weight': 900 });
    var R = rotulos(g, ['DOS POSICIONES', '¿PARA QUÉ LO QUIERE CADA UNA?', d.acuerdo || 'UN ACUERDO PARA LAS DOS'], 940);
    B(0); w.IN(tl, ti, 0); w.IN(tl, A1, '<.1', { x: -200, y: 0 }); w.IN(tl, B1, '<', { x: 200, y: 0 }); turnar(tl, R, 0);
    B(1); tl.to([A1, B1], { scale: 1.08, duration: .4, yoyo: true, repeat: 1, transformOrigin: '50% 50%' }, '>'); turnar(tl, R, 1);
    B(2); tl.to(A1.parentNode, { attr: { transform: 'translate(820 630)' }, duration: 1, ease: 'power2.inOut' }, '>'); tl.to(B1.parentNode, { attr: { transform: 'translate(1100 630)' }, duration: 1, ease: 'power2.inOut' }, '<'); turnar(tl, R, 2); ahora(tl, function () { if (window.SFX) SFX.play('ding'); });
  } };
  // =================== ARTE I (mirada, elementos visuales y dibujo de observación) ===================
  // Ayuda: cada paso es una capa dibujada; «reemplaza» saca la capa anterior (si no, se van sumando). Cada paso lleva su rótulo.
  function porCapas(g, tl, B, titulo, rot, capas, reemplaza) {
    var ti = w.titulo(g, titulo), R = rotulos(g, rot, 915);
    var P = capas.map(function (f) { var p = w.pieza(g, 0, 0), dentro = w.el('g', { transform: 'translate(0,-30)' }, p); f(dentro); return p; });
    P.forEach(function (p, i) { B(i); if (!i) w.IN(tl, ti, 0); else if (reemplaza) w.OUT(tl, P[i - 1], 0); w.IN(tl, p, i ? '>' : '<.2', { scale: 1, y: 0 }); turnar(tl, R, i); });
  }
  function rc(p, x, y, an, al, fill, extra) { return w.el('rect', Object.assign({ x: x, y: y, width: an, height: al, rx: 8, fill: fill }, extra || {}), p); }
  function ov(p, x, y, r, fill, extra) { return w.el('circle', Object.assign({ cx: x, cy: y, r: r, fill: fill }, extra || {}), p); }
  function tr(p, d, color, ancho, fill) { return w.el('path', { d: d, fill: fill || 'none', stroke: color || 'none', 'stroke-width': ancho || 0, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, p); }
  var HOJA = '#F7F3EA', TINTA = '#263238';
  function hojaC(p, x, an) { rc(p, x || 360, 360, an || 1200, 530, HOJA, { rx: 22 }); }

  // mirada: {titulo} — 3 pasos: el mismo cuadro visto de pasada, con lupa en los detalles y con una opinión fundamentada
  function mural(p) { rc(p, 360, 360, 1200, 530, '#B8860B'); rc(p, 392, 388, 1136, 474, '#5D4037'); rc(p, 420, 400, 1080, 450, '#FFE0B2'); ov(p, 1300, 500, 70, '#FF8A65'); tr(p, 'M420 760 Q640 610 860 740 T1500 700 L1500 850 L420 850 Z', null, 0, '#4DB6AC'); tr(p, 'M640 760 L640 560 M640 640 L570 580 M640 610 L705 545', '#5D4037', 22); [[570, 560], [650, 520], [720, 550]].forEach(function (q) { ov(p, q[0], q[1], 55, '#7CB342'); }); tr(p, 'M1000 560 q35 -35 70 0 q35 -35 70 0', TINTA, 8); }
  T.mirada = { n: function () { return 3; }, armar: function (g, tl, B, d) { porCapas(g, tl, B, d.titulo || 'EL MISMO CUADRO, TRES MIRADAS', ['VER: de pasada', 'OBSERVAR: buscar detalles', 'APRECIAR: explicar por qué'], [
    function (p) { mural(p); },
    function (p) { [[645, 545, 105], [1070, 548, 90], [1300, 500, 95]].forEach(function (q) { ov(p, q[0], q[1], q[2], 'none', { stroke: '#C2185B', 'stroke-width': 10, 'stroke-dasharray': '22 14' }); }); w.emoji(p, 1420, 760, '🔍', 120); },
    function (p) { rc(p, 560, 770, 800, 100, '#ffffff', { rx: 20, stroke: TINTA, 'stroke-width': 5 }); w.txt(p, 960, 822, '«Da calma por sus curvas suaves»', 40, TINTA, { 'font-weight': 800 }); }]); } };

  // elementos: {titulo} — 4 pasos: un punto, muchos puntos, el punto que se mueve (línea) y la línea cerrada (plano)
  T.elementos = { n: function () { return 4; }, armar: function (g, tl, B, d) { porCapas(g, tl, B, d.titulo || 'DEL PUNTO AL PLANO', ['UN PUNTO', 'MUCHOS PUNTOS', 'UNA LÍNEA', 'UN PLANO'], [
    function (p) { hojaC(p); ov(p, 960, 625, 26, TINTA); },
    function (p) { hojaC(p); for (var i = 0; i < 420; i++) { var x = 380 + (i * 137) % 1160, y = 380 + (i * 89) % 490, dd = Math.hypot(x - 960, y - 625); if (dd < 190 || i % 6 === 0) ov(p, x, y, dd < 190 ? 11 : 5, TINTA); } },
    function (p) { hojaC(p); for (var i = 0; i < 7; i++) ov(p, 470 + i * 70, 720 - Math.sin(i / 2) * 130, 6 + i * 1.5, '#78909C'); tr(p, 'M470 720 C660 480 860 520 1000 640 S1320 760 1450 500', TINTA, 14); ov(p, 1450, 500, 28, '#C2552E'); },
    function (p) { hojaC(p); tr(p, 'M600 480 L1260 430 L1360 790 L660 820 Z', TINTA, 10, '#FFB74D'); }], true); } };

  // lineas_sienten: {titulo} — 5 pasos: horizontal, vertical, diagonal, curva y quebrada, cada una dentro de una escena
  T.lineas_sienten = { n: function () { return 5; }, armar: function (g, tl, B, d) { porCapas(g, tl, B, d.titulo || 'CADA LÍNEA PROVOCA ALGO', ['HORIZONTAL · calma', 'VERTICAL · firmeza', 'DIAGONAL · movimiento', 'CURVA · fluidez', 'QUEBRADA · inquietud'], [
    function (p) { hojaC(p); [560, 650, 740].forEach(function (y) { tr(p, 'M470 ' + y + ' L1450 ' + y, '#1E88E5', 16); }); w.emoji(p, 960, 490, '🛌', 100); },
    function (p) { hojaC(p); [760, 900, 1040, 1180].forEach(function (x) { tr(p, 'M' + x + ' 840 L' + x + ' 420', '#00695C', 18); }); },
    function (p) { hojaC(p); [0, 1, 2, 3].forEach(function (k) { tr(p, 'M' + (520 + k * 190) + ' 840 L' + (840 + k * 190) + ' 420', '#C2552E', 18); }); w.emoji(p, 1330, 760, '🛝', 110); },
    function (p) { hojaC(p); [560, 680, 790].forEach(function (y) { tr(p, 'M440 ' + y + ' q130 -120 260 0 t260 0 t260 0 t260 0', '#7E57C2', 16); }); },
    function (p) { hojaC(p); [560, 700].forEach(function (y) { tr(p, 'M440 ' + (y + 80) + ' L560 ' + (y - 90) + ' L660 ' + (y + 40) + ' L790 ' + (y - 120) + ' L900 ' + (y + 70) + ' L1050 ' + (y - 80) + ' L1160 ' + (y + 40) + ' L1300 ' + (y - 100) + ' L1480 ' + (y + 70), '#D81B60', 16); }); }], true); } };

  // figura_fondo: {titulo} — 3 pasos: un pez casi igual al agua, con contraste, y la figura y el espacio que la rodea
  function pezC(p, col, borde) { tr(p, 'M700 625 C800 480 1060 480 1170 600 L1300 510 L1300 740 L1170 650 C1060 770 800 770 700 625 Z', borde, borde ? 8 : 0, col); ov(p, 810, 590, 20, borde || '#7FB8D8'); }
  T.figura_fondo = { n: function () { return 3; }, armar: function (g, tl, B, d) { porCapas(g, tl, B, d.titulo || 'FIGURA Y FONDO', ['SE CONFUNDEN', 'CON CONTRASTE SE DESTACA', 'FIGURA Y ESPACIO QUE LA RODEA'], [
    function (p) { rc(p, 360, 360, 1200, 530, '#81D4FA'); pezC(p, '#8ED8FA'); },
    function (p) { rc(p, 360, 360, 1200, 530, '#0D47A1'); pezC(p, '#FFCA28'); },
    function (p) { rc(p, 360, 360, 1200, 530, '#0D47A1'); pezC(p, '#FFCA28'); w.txt(p, 1000, 625, 'FIGURA (positivo)', 38, TINTA, { 'font-weight': 900 }); w.txt(p, 960, 420, 'FONDO (negativo)', 38, '#ffffff', { 'font-weight': 900 }); rc(p, 390, 390, 1140, 470, 'none', { stroke: '#ffffff', 'stroke-width': 6, 'stroke-dasharray': '20 16' }); }], true); } };

  // obra_lectura: {titulo} — 4 pasos sobre una obra propia: describir, analizar (tercios), interpretar y valorar
  function puente(p) { rc(p, 360, 360, 760, 530, '#B3E5FC'); rc(p, 360, 640, 760, 250, '#2E7D32'); tr(p, 'M360 760 C560 700 880 840 1120 740 L1120 890 L360 890 Z', null, 0, '#1E88E5'); tr(p, 'M470 760 Q740 540 1010 760', '#C62828', 34); [560, 650, 740, 830, 920].forEach(function (x, i) { tr(p, 'M' + x + ' ' + [690, 658, 648, 658, 690][i] + ' l0 60', '#C62828', 12); }); ov(p, 520, 470, 48, '#FFF59D'); }
  function ficha(p, cab, lineas) { rc(p, 1160, 430, 560, 390, '#ffffff', { rx: 24 }); w.txt(p, 1440, 490, cab, 46, '#C2552E', { 'font-weight': 900 }); lineas.forEach(function (l, i) { w.txt(p, 1440, 580 + i * 72, l, 36, TINTA); }); }
  T.obra_lectura = { n: function () { return 4; }, armar: function (g, tl, B, d) { var ti = w.titulo(g, d.titulo || 'LEEMOS UNA PINTURA'), base = w.pieza(g, 0, 0); puente(base);
    var F = [['DESCRIBIR', ['un puente rojo', 'un río azul', 'un sol claro']], ['ANALIZAR', ['curvas suaves', 'rojo sobre verde', 'puente al centro']], ['INTERPRETAR', ['un paso tranquilo', 'de una orilla', 'a la otra']], ['VALORAR', ['funciona: el rojo', 'guía la mirada', 'hacia el puente']]];
    var P = F.map(function (f) { var p = w.pieza(g, 0, 0); ficha(p, f[0], f[1]); return p; });
    P.forEach(function (p, i) { B(i); if (!i) { w.IN(tl, ti, 0); w.IN(tl, base, '<.1', { scale: 1, y: 0 }); } else w.OUT(tl, P[i - 1], 0); w.IN(tl, p, '<.3', { x: 60, y: 0, scale: 1 }); }); } };

  // encaje: {titulo} — 4 pasos: un mate dibujado de lo general a lo particular
  function guias(p, op) { var e = { stroke: '#78909C', 'stroke-width': 5, 'stroke-dasharray': '16 12', opacity: op }; rc(p, 760, 400, 420, 470, 'none', e); }
  var CUERPO = 'M810 590 C770 700 800 860 940 862 C1080 860 1110 700 1070 590 Z', BOMB = 'M960 590 L1120 430 L1165 430';
  T.encaje = { n: function () { return 4; }, armar: function (g, tl, B, d) { porCapas(g, tl, B, d.titulo || 'UN MATE EN CUATRO PASOS', ['ENCAJAR', 'ESTRUCTURA', 'CONTORNO', 'DETALLE'], [
    function (p) { hojaC(p); guias(p, 1); },
    function (p) { hojaC(p); guias(p, .35); ov(p, 940, 725, 135, 'none', { stroke: '#546E7A', 'stroke-width': 6 }); w.el('ellipse', { cx: 940, cy: 590, rx: 130, ry: 34, fill: 'none', stroke: '#546E7A', 'stroke-width': 6 }, p); tr(p, BOMB, '#546E7A', 6); },
    function (p) { hojaC(p); tr(p, CUERPO, TINTA, 12); w.el('ellipse', { cx: 940, cy: 590, rx: 130, ry: 34, fill: 'none', stroke: TINTA, 'stroke-width': 10 }, p); tr(p, BOMB, TINTA, 16); },
    function (p) { hojaC(p); tr(p, CUERPO, TINTA, 12, '#A1673F'); w.el('ellipse', { cx: 940, cy: 590, rx: 130, ry: 34, fill: '#6D8B3C', stroke: TINTA, 'stroke-width': 10 }, p); tr(p, BOMB, '#90A4AE', 18); tr(p, 'M822 660 Q940 700 1058 660', '#FFE0B2', 8); tr(p, 'M850 700 q-12 70 30 118', '#D7A77E', 18); }], true); } };

  // lapiz_mide: {titulo} — 3 pasos: elegir una unidad en un farol y ver cuántas veces entra
  T.lapiz_mide = { n: function () { return 3; }, armar: function (g, tl, B, d) { porCapas(g, tl, B, d.titulo || 'MEDIR CON EL LÁPIZ', ['ELEGÍS UNA UNIDAD', 'CONTÁS CUÁNTAS VECES ENTRA', 'PASÁS LA PROPORCIÓN A LA HOJA'], [
    function (p) { tr(p, 'M650 860 L650 400', '#CFD8DC', 22); tr(p, 'M590 400 L710 400 L690 515 L610 515 Z', TINTA, 6, '#FFD54F'); tr(p, 'M780 400 L780 515 M755 400 L805 400 M755 515 L805 515', C.coral, 10); tr(p, 'M815 520 L815 390', '#F9A825', 24); w.txt(p, 900, 458, '1 unidad', 40, C.txt, { 'font-weight': 900 }); },
    function (p) { [1, 2, 3].forEach(function (k) { var y = 400 + k * 115; tr(p, 'M780 ' + y + ' L780 ' + (y + 115) + ' M755 ' + (y + 115) + ' L805 ' + (y + 115), C.coral, 10); w.txt(p, 850, y + 58, String(k + 1), 40, C.sol, { 'font-weight': 900 }); }); },
    function (p) { rc(p, 1120, 390, 380, 490, HOJA); tr(p, 'M1310 840 L1310 440', TINTA, 10); tr(p, 'M1270 440 L1350 440 L1338 540 L1282 540 Z', TINTA, 6, '#FFD54F'); [0, 1, 2, 3, 4].forEach(function (k) { tr(p, 'M1410 ' + (440 + k * 100) + ' L1450 ' + (440 + k * 100), C.coral, 8); }); w.txt(p, 1310, 865, 'la misma cuenta: 4', 30, TINTA, { 'font-weight': 800 }); }]); } };

  // rostro_guias: {titulo} — 3 pasos: óvalo y ejes, ojos a la mitad, nariz y boca
  T.rostro_guias = { n: function () { return 3; }, armar: function (g, tl, B, d) { var gu = { stroke: C.coral, 'stroke-width': 5, 'stroke-dasharray': '18 12' };
    porCapas(g, tl, B, d.titulo || 'GUÍAS PARA UN ROSTRO', ['ÓVALO Y EJES', 'OJOS EN LA MITAD', 'NARIZ Y BOCA, MÁS ABAJO'], [
    function (p) { w.el('ellipse', { cx: 960, cy: 630, rx: 190, ry: 255, fill: '#D7A77E', stroke: TINTA, 'stroke-width': 8 }, p); w.el('line', Object.assign({ x1: 960, y1: 360, x2: 960, y2: 900 }, gu), p); w.el('line', Object.assign({ x1: 700, y1: 630, x2: 1220, y2: 630 }, gu), p); },
    function (p) { [885, 1035].forEach(function (x) { w.el('ellipse', { cx: x, cy: 630, rx: 38, ry: 20, fill: '#ffffff', stroke: TINTA, 'stroke-width': 5 }, p); ov(p, x, 630, 13, '#4E342E'); }); w.txt(p, 1380, 630, 'mitad de la cabeza', 36, C.txt, { 'font-weight': 900 }); w.txt(p, 560, 630, 'entre ellos, otro ojo', 34, C.sol, { 'font-weight': 900 }); },
    function (p) { tr(p, 'M960 640 L938 748 L976 748', TINTA, 7); tr(p, 'M902 804 Q960 836 1018 804', TINTA, 9); w.el('line', Object.assign({ x1: 760, y1: 757, x2: 1160, y2: 757 }, gu), p); w.txt(p, 1320, 757, 'punta de la nariz', 34, C.txt, { 'font-weight': 900 }); }]); } };

  // bocetos_tiempo: {titulo} — 3 pasos: un cactus como gesto, como contorno ciego y con valores
  function maceta(p, x, fill) { tr(p, 'M' + (x - 80) + ' 750 L' + (x + 80) + ' 750 L' + (x + 55) + ' 850 L' + (x - 55) + ' 850 Z', TINTA, 6, fill); }
  T.bocetos_tiempo = { n: function () { return 3; }, armar: function (g, tl, B, d) { var ti = w.titulo(g, d.titulo || 'UN CACTUS, TRES BOCETOS');
    var F = [['GESTO · 30 segundos', function (p, x) { tr(p, 'M' + x + ' 755 Q' + (x - 12) + ' 600 ' + (x + 6) + ' 470 M' + x + ' 650 Q' + (x - 90) + ' 650 ' + (x - 82) + ' 560 M' + x + ' 610 Q' + (x + 92) + ' 612 ' + (x + 84) + ' 520 M' + (x - 70) + ' 758 L' + (x + 72) + ' 752 M' + (x - 60) + ' 760 L' + (x - 40) + ' 845 L' + (x + 52) + ' 840', TINTA, 6); }],
      ['CONTORNO CIEGO · 1 minuto', function (p, x) { tr(p, 'M' + (x - 30) + ' 762 C' + (x - 62) + ' 700 ' + (x - 20) + ' 668 ' + (x - 44) + ' 648 C' + (x - 130) + ' 662 ' + (x - 100) + ' 540 ' + (x - 66) + ' 566 C' + (x - 80) + ' 640 ' + (x - 20) + ' 590 ' + (x - 28) + ' 556 C' + (x - 60) + ' 440 ' + (x + 70) + ' 430 ' + (x + 40) + ' 560 C' + (x + 52) + ' 610 ' + (x + 108) + ' 560 ' + (x + 96) + ' 500 C' + (x + 150) + ' 520 ' + (x + 120) + ' 650 ' + (x + 52) + ' 628 C' + (x + 20) + ' 690 ' + (x + 74) + ' 735 ' + (x + 20) + ' 770 L' + (x + 96) + ' 742 C' + (x + 40) + ' 800 ' + (x + 90) + ' 862 ' + (x - 10) + ' 836 C' + (x - 90) + ' 866 ' + (x - 40) + ' 790 ' + (x - 100) + ' 770 Z', TINTA, 6); }],
      ['CON VALORES · 5 minutos', function (p, x) { tr(p, 'M' + x + ' 750 L' + x + ' 500', '#43A047', 74); tr(p, 'M' + x + ' 655 L' + (x - 78) + ' 650 L' + (x - 78) + ' 570', '#43A047', 40); tr(p, 'M' + x + ' 612 L' + (x + 80) + ' 608 L' + (x + 80) + ' 530', '#43A047', 40); tr(p, 'M' + (x + 20) + ' 740 L' + (x + 20) + ' 505', '#1B5E20', 22); tr(p, 'M' + (x - 22) + ' 735 L' + (x - 22) + ' 515', '#A5D6A7', 8); maceta(p, x, '#BF6B45'); tr(p, 'M' + (x + 22) + ' 760 L' + (x + 62) + ' 760 L' + (x + 42) + ' 840 L' + (x + 18) + ' 840 Z', null, 0, '#8D4A30'); w.el('ellipse', { cx: x + 40, cy: 862, rx: 110, ry: 16, fill: 'rgba(0,0,0,.3)' }, p); }]];
    var P = F.map(function (f, i) { var p = w.pieza(g, 0, 0), x = 520 + i * 440; rc(p, x - 190, 380, 380, 520, HOJA, { rx: 20 }); f[1](w.el('g', { transform: 'translate(0,-32)' }, p), x); return p; }), R = rotulos(g, F.map(function (f) { return f[0]; }), 915);
    P.forEach(function (p, i) { B(i); if (!i) w.IN(tl, ti, 0); w.IN(tl, p, i ? 0 : '<.2', { y: 60, scale: 1 }); turnar(tl, R, i); }); } };
  // armonia_paraguas: {titulo} — 3 pasos: un paraguas con colores vecinos, con opuestos y con un solo color
  function paraguas(p, x, cols) { var R = 170, cy = 640; for (var i = 0; i < 4; i++) { var a0 = Math.PI + i * Math.PI / 4, a1 = a0 + Math.PI / 4; tr(p, 'M' + x + ' ' + cy + ' L' + (x + R * Math.cos(a0)).toFixed(0) + ' ' + (cy + R * Math.sin(a0)).toFixed(0) + ' A' + R + ' ' + R + ' 0 0 1 ' + (x + R * Math.cos(a1)).toFixed(0) + ' ' + (cy + R * Math.sin(a1)).toFixed(0) + ' Z', TINTA, 5, cols[i % cols.length]); } tr(p, 'M' + x + ' ' + cy + ' L' + x + ' 800 q0 40 -40 34', TINTA, 14); }
  T.armonia_paraguas = { n: function () { return 3; }, armar: function (g, tl, B, d) { porCapas(g, tl, B, d.titulo || 'TRES PARAGUAS, TRES ARMONÍAS', ['ANÁLOGA · vecinos', 'COMPLEMENTARIA · opuestos', 'MONOCROMÁTICA · un color'], [
    function (p) { rc(p, 360, 380, 380, 500, HOJA, { rx: 22 }); paraguas(p, 550, ['#1E88E5', '#00897B', '#43A047']); },
    function (p) { rc(p, 770, 380, 380, 500, HOJA, { rx: 22 }); paraguas(p, 960, ['#8E24AA', '#FDD835']); },
    function (p) { rc(p, 1180, 380, 380, 500, HOJA, { rx: 22 }); paraguas(p, 1370, ['#880E4F', '#C2185B', '#F06292', '#F8BBD0']); }]); } };

  // frotado_moneda: {titulo} — 3 pasos: una medalla con relieve, el papel encima y el lápiz que la revela
  T.frotado_moneda = { n: function () { return 3; }, armar: function (g, tl, B, d) { function estrella(r) { var q = []; for (var i = 0; i < 10; i++) { var a = -Math.PI / 2 + i * Math.PI / 5, k = i % 2 ? r * .45 : r; q.push((960 + k * Math.cos(a)).toFixed(0) + ' ' + (630 + k * Math.sin(a)).toFixed(0)); } return 'M' + q.join(' L') + ' Z'; }
    porCapas(g, tl, B, d.titulo || 'FROTAGE DE UNA MEDALLA', ['UNA SUPERFICIE CON RELIEVE', 'EL PAPEL FINO ENCIMA', 'FROTAR REVELA LA FORMA'], [
    function (p) { ov(p, 972, 642, 200, '#5D4037'); ov(p, 960, 630, 200, '#D4A93C', { stroke: TINTA, 'stroke-width': 6 }); ov(p, 960, 630, 160, 'none', { stroke: '#8D6E1F', 'stroke-width': 12 }); tr(p, estrella(105), '#8D6E1F', 8, '#F2CE62'); },
    function (p) { rc(p, 620, 390, 680, 480, 'rgba(247,243,234,.92)', { stroke: '#90A4AE', 'stroke-width': 5 }); w.emoji(p, 1380, 630, '📄', 110); },
    function (p) { for (var i = 0; i < 40; i++) tr(p, 'M' + (735 + i * 11) + ' ' + (435 + (i % 3) * 8) + ' l-34 375', 'rgba(55,71,79,.25)', 8); ov(p, 960, 630, 200, 'none', { stroke: '#37474F', 'stroke-width': 11 }); ov(p, 960, 630, 160, 'none', { stroke: '#37474F', 'stroke-width': 9 }); tr(p, estrella(105), '#263238', 14); }]); } };
  // bola_forma: {titulo} — 3 pasos: una bola de masa, se ahueca y le salen cuello y asa (modelar es sumar, quitar y correr)
  T.bola_forma = { n: function () { return 3; }, armar: function (g, tl, B, d) { porCapas(g, tl, B, d.titulo || 'DE LA BOLA A LA FORMA', ['UNA BOLA PAREJA', 'SE CORRE Y SE AHUECA', 'SE SUMAN PARTES'], [
    function (p) { rc(p, 360, 390, 380, 480, HOJA, { rx: 22 }); ov(p, 550, 670, 130, '#C97B4F', { stroke: TINTA, 'stroke-width': 6 }); },
    function (p) { rc(p, 770, 390, 380, 480, HOJA, { rx: 22 }); tr(p, 'M830 610 Q840 800 960 800 Q1080 800 1090 610 Z', TINTA, 6, '#C97B4F'); tr(p, 'M830 610 Q960 560 1090 610 Q960 660 830 610 Z', TINTA, 6, '#8D4F32'); },
    function (p) { rc(p, 1180, 390, 380, 480, HOJA, { rx: 22 }); tr(p, 'M1300 800 Q1210 720 1285 620 Q1335 570 1320 500 L1420 500 Q1405 570 1455 620 Q1530 720 1440 800 Z', TINTA, 6, '#C97B4F'); tr(p, 'M1458 640 Q1545 620 1505 700 Q1490 735 1470 735', '#A65D38', 26); tr(p, 'M1318 500 Q1370 478 1422 500', TINTA, 6); }]); } };

  // movil_arma: {titulo} — 3 pasos: una percha, hilos y piezas que cuelgan hasta equilibrarse
  T.movil_arma = { n: function () { return 3; }, armar: function (g, tl, B, d) { porCapas(g, tl, B, d.titulo || 'UN MÓVIL CON DESCARTES', ['UNA ESTRUCTURA', 'PIEZAS QUE SE ATAN', 'SE BUSCA EL EQUILIBRIO'], [
    function (p) { rc(p, 520, 370, 880, 520, HOJA, { rx: 22 }); tr(p, 'M960 390 V450', TINTA, 6); tr(p, 'M640 500 L960 450 L1280 500', '#8D6E63', 18); },
    function (p) { [[680, 495, 660], [860, 467, 750], [1100, 475, 620]].forEach(function (q) { tr(p, 'M' + q[0] + ' ' + q[1] + ' V' + q[2], TINTA, 4); }); ov(p, 680, 700, 46, '#E53935', { stroke: TINTA, 'stroke-width': 5 }); rc(p, 815, 750, 90, 90, '#1E88E5', { stroke: TINTA, 'stroke-width': 5, rx: 12 }); tr(p, 'M1100 620 l55 95 h-110 Z', TINTA, 5, '#FDD835'); },
    function (p) { tr(p, 'M1260 497 V700', TINTA, 4); ov(p, 1260, 745, 46, '#43A047', { stroke: TINTA, 'stroke-width': 5 }); tr(p, 'M560 850 H1360', '#00897B', 5); }]); } };

  // cuchara_marco: {titulo} — 3 pasos: un cucharón en la olla, solo sobre un fondo y enmarcado con título
  T.cuchara_marco = { n: function () { return 3; }, armar: function (g, tl, B, d) { function cuch(p, x, y) { tr(p, 'M' + x + ' ' + y + ' v230', '#90A4AE', 28); ov(p, x, y + 275, 62, '#B0BEC5', { stroke: TINTA, 'stroke-width': 6 }); ov(p, x, y - 8, 20, 'none', { stroke: '#90A4AE', 'stroke-width': 12 }); }
    porCapas(g, tl, B, d.titulo || 'EL MISMO CUCHARÓN', ['EN SU USO DE SIEMPRE', 'SOLO, SIN SU COCINA', 'PRESENTADO COMO OBRA'], [
    function (p) { rc(p, 360, 390, 380, 480, HOJA, { rx: 22 }); cuch(p, 550, 430); tr(p, 'M430 660 H670 L650 840 H450 Z', TINTA, 6, '#EF5350'); },
    function (p) { rc(p, 770, 390, 380, 480, HOJA, { rx: 22 }); cuch(p, 960, 450); },
    function (p) { rc(p, 1180, 390, 380, 480, HOJA, { rx: 22 }); rc(p, 1235, 415, 270, 375, '#1A237E', { stroke: '#C9A227', 'stroke-width': 18, rx: 6 }); cuch(p, 1370, 450); rc(p, 1270, 815, 200, 36, '#CFD8DC', { stroke: TINTA, 'stroke-width': 3, rx: 6 }); w.txt(p, 1370, 842, '«Luna»', 28, TINTA, { 'font-weight': 900 }); }]); } };

  // cubo_arma: {titulo} — 3 pasos: el desarrollo en cruz, se pliega y queda el cubo
  T.cubo_arma = { n: function () { return 3; }, armar: function (g, tl, B, d) { porCapas(g, tl, B, d.titulo || 'UN CUBO QUE SE PLIEGA', ['EL DESARROLLO PLANO', 'SE LEVANTAN LAS CARAS', 'EL CUERPO CERRADO'], [
    function (p) { rc(p, 360, 390, 380, 480, HOJA, { rx: 22 }); [[1, 0], [0, 1], [1, 1], [2, 1], [1, 2], [1, 3]].forEach(function (q) { rc(p, 415 + q[0] * 90, 440 + q[1] * 90, 90, 90, '#FFCC80', { stroke: TINTA, 'stroke-width': 4, rx: 2 }); }); },
    function (p) { rc(p, 770, 390, 380, 480, HOJA, { rx: 22 }); tr(p, 'M885 640 H1035 V790 H885 Z', TINTA, 5, '#FFB74D'); tr(p, 'M885 640 L815 570 V720 L885 790 Z', TINTA, 5, '#FFCC80'); tr(p, 'M1035 640 L1105 570 V720 L1035 790 Z', TINTA, 5, '#FFA726'); tr(p, 'M885 640 L925 520 H1075 L1035 640 Z', TINTA, 5, '#FFE0B2'); },
    function (p) { rc(p, 1180, 390, 380, 480, HOJA, { rx: 22 }); tr(p, 'M1260 580 H1430 V750 H1260 Z', TINTA, 6, '#FFB74D'); tr(p, 'M1260 580 L1320 520 H1490 L1430 580 Z', TINTA, 6, '#FFE0B2'); tr(p, 'M1430 580 L1490 520 V690 L1430 750 Z', TINTA, 6, '#FB8C00'); }]); } };
})();
