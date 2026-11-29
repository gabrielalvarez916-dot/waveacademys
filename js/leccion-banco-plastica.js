/* BANCO DE LA LECCIÓN INTERACTIVA · ARTE (plástica y diseño, lecciones que no tenían recurso).
   Mismo banco que js/leccion-banco*.js (SOLO lección). Dibujos propios. Cada ejemplo es PASO A PASO y tiene su práctica (_x). */
(function () {
  'use strict';
  var B = window.WaveLeccionBanco; if (!B || !B._h || !B._h.nat) return;
  var H = B._h, M = B.motores, N = H.nat, mezclar = H.mezclar;
  var escena = H.escena, cajas = H.cajas, ctrl = H.ctrl, C = N.C, S = N.S, tx = N.tx, ln = N.ln, fl = N.fl, ci = N.ci, rc = N.rc, sel = N.sel, otro = N.otro, elegir = N.elegir, rot = N.rot, nota = N.nota;
  function ej(nombre, fn) { M[nombre] = { tipo: 'ejemplo', pasos: true, render: fn }; }
  function pr(nombre, fn) { M[nombre + '_x'] = { tipo: 'ejercicio', render: function (el, p, api) { fn(el, p, api); otro(el); } }; }
  function prDibujo(nombre, L) { pr(nombre, function (el, p, api) { var u = {}; elegir(el, api, function () { var q = L[rot(L.length, u)]; return { cons: q[0], html: q[3] ? q[3]() : '', ops: mezclar([q[1]].concat(q[2])), ok: q[1], bien: '¡Bien! ' + q[1] + '.' }; }); }); }
  function prCajas(nombre, tit, nombres, items) { pr(nombre, function (el, p, api) { cajas(el, api, function () { return { tit: tit, cajas: nombres, items: mezclar(items.slice()).slice(0, 6).map(function (q, i) { return { v: nombre + i, t: q[0], c: q[1] }; }) }; }); }); }
  function pa(d, f, s, w, x) { return '<path d="' + d + '" fill="' + (f || 'none') + '"' + (s ? ' stroke="' + s + '" stroke-width="' + (w || 2) + '" stroke-linecap="round" stroke-linejoin="round"' : '') + (x || '') + '/>'; }
  function g(t, s) { return '<g transform="' + t + '">' + s + '</g>'; }
  function hoja(s, w, h, f) { return S(w || 340, h || 210, rc(4, 4, (w || 340) - 8, (h || 210) - 8, f || '#FFFDF7', C.osc, 6) + s); }
  function fila(L) { return '<div class="art-tex">' + L.map(function (x) { return '<div>' + x[0] + '<b>' + x[1] + '</b></div>'; }).join('') + '</div>'; }

  // ---------- 1) elementos visuales: punto, línea, plano, forma, figura y fondo ----------
  function puntos() { var s = ''; for (var i = 0; i < 260; i++) { var x = (i * 73) % 300 + 20, y = (i * 41) % 180 + 15, d = Math.hypot(x - 170, y - 105); if (d < 70 || i % 5 === 0) s += ci(x, y, d < 70 ? 3.4 : 1.8, C.osc); } return s; }
  var LINEAS = pa('M20,45 L262,45', null, C.osc, 4) + tx(272, 49, 'recta', { s: 11 }) + pa('M20,100 q30,-35 60,0 t60,0 t60,0 t60,0', null, C.teal, 4) + tx(272, 104, 'curva', { s: 11 }) + pa('M20,165 L50,135 L80,165 L110,135 L140,165 L170,135 L200,165 L230,135 L260,160', null, C.coral, 4) + tx(270, 170, 'quebrada', { s: 11 });
  var PLANOS = pa('M30,160 L120,30 L190,160 Z', '#FFB74D', C.osc, 2) + rc(205, 60, 100, 100, '#4DB6AC', C.osc, 0);
  var FORMAS = rc(30, 35, 60, 60, '#90CAF9', C.osc, 0) + ci(65, 150, 32, '#90CAF9', C.osc) + pa('M195,40 C250,20 300,60 270,100 C320,140 250,190 215,150 C170,175 140,110 185,95 C150,60 170,40 195,40 Z', '#A5D6A7', C.osc, 2) + tx(65, 20, 'geométricas', { a: 'middle', s: 12, w: 800 }) + tx(230, 20, 'orgánica', { a: 'middle', s: 12, w: 800 });
  function copa(modo) { var cara = 'M0,0 L96,0 C112,30 96,50 118,76 C132,92 128,98 112,100 C128,112 112,118 122,126 C108,136 112,150 128,162 C120,178 98,172 92,184 L92,200 L0,200 Z';
    var fondo = modo === 2 ? '#C2552E' : '#FFF8E1', c = modo === 2 ? '#FFF8E1' : '#263238';
    return hoja(rc(20, 5, 300, 200, fondo, null, 0) + g('translate(20 5)', pa(cara, c)) + g('translate(320 5) scale(-1 1)', pa(cara, c))); }
  ej('elementos_visuales', function (el, p) { escena(el, '', function () { var T = [
    { vis: hoja(ci(170, 105, 9, C.osc)), txt: 'El <b>punto</b> es la marca más simple. Solo en la hoja, llama la mirada.' },
    { vis: hoja(puntos()), txt: 'Muchos puntos juntos forman zonas, volumen y figuras: donde se amontonan, aparece un círculo.' },
    { vis: hoja(LINEAS), txt: 'La <b>línea</b> es el recorrido de un punto. La recta se ve firme, la curva suave y la quebrada, inquieta.' },
    { vis: hoja(PLANOS), txt: 'Cuando la línea se cierra y encierra una superficie, aparece un <b>plano</b>: tiene ancho y alto.' },
    { vis: hoja(FORMAS), txt: 'La <b>forma</b> puede ser <b>geométrica</b> (regular, medible) u <b>orgánica</b> (irregular, como en la naturaleza).' },
    { vis: copa(1), txt: '<b>Figura y fondo</b>: la <b>figura</b> es lo que vemos adelante y el <b>fondo</b>, lo que queda atrás. ¿Ves una copa clara?' },
    { vis: copa(2), txt: 'Si mirás los costados, son <b>dos caras</b> frente a frente. La figura y el fondo pueden cambiar de lugar.' }];
    // p.parte muestra solo lo que explica esa pantalla
    var parte = p && p.parte; if (parte === 'punto_linea') return T.slice(0, 3);
    if (parte === 'forma') return [{ vis: hoja(pa('M60,150 L170,40 L280,150', null, C.osc, 4)), txt: 'Una línea que sigue su camino y todavía queda <b>abierta</b>.' }, { vis: hoja(pa('M60,150 L170,40 L280,150 Z', null, C.osc, 4)), txt: 'Al cerrarse aparece un contorno: ya vemos una <b>forma</b>.' }, T[4], { vis: hoja(rc(120, 100, 100, 80, '#90CAF9', C.osc, 0) + pa('M105,100 L170,45 L235,100 Z', '#EF9A9A', C.osc, 2) + rc(155, 135, 30, 45, '#8D6E63', C.osc, 0)), txt: 'Cuando en las formas reconocemos algo concreto, como esta casa, hablamos de <b>figura</b>.' }];
    if (parte === 'figura') return [T[5], T[6], { vis: copa(1), txt: 'Si la figura es la copa, su lugar es el <b>espacio positivo</b> y lo que la rodea es el <b>espacio negativo</b>.' }];
    return T; }); });
  M.elementos_visuales = { tipo: 'ejemplo', pasos: true, render: M.elementos_visuales.render };
  prDibujo('elementos_visuales', [
    ['¿Qué tipo de línea es?', 'Quebrada', ['Recta', 'Curva'], function () { return hoja(pa('M30,150 L85,60 L140,150 L195,60 L250,150 L305,60', null, C.coral, 5)); }],
    ['¿Qué tipo de línea es?', 'Curva', ['Recta', 'Quebrada'], function () { return hoja(pa('M30,105 q35,-70 70,0 t70,0 t70,0 t70,0', null, C.teal, 5)); }],
    ['¿La forma es geométrica u orgánica?', 'Orgánica', ['Geométrica'], function () { return hoja(pa('M110,50 C180,10 270,60 230,110 C290,170 180,200 150,160 C70,190 50,100 110,100 C70,80 80,55 110,50 Z', '#A5D6A7', C.osc, 2)); }],
    ['¿La forma es geométrica u orgánica?', 'Geométrica', ['Orgánica'], function () { return hoja(pa('M170,30 L250,90 L220,180 L120,180 L90,90 Z', '#90CAF9', C.osc, 2)); }],
    ['En esta imagen, ¿cuál es la figura?', 'El círculo', ['La superficie oscura'], function () { return hoja(rc(20, 20, 300, 170, '#37474F', null, 0) + ci(170, 105, 45, '#FFE082')); }],
    ['¿Qué elemento forma esta imagen?', 'Puntos', ['Planos', 'Líneas quebradas'], function () { return hoja(puntos()); }]]);

  // ---------- planos: de la línea cerrada a la profundidad ----------
  function montes(n) { var s = rc(4, 4, 332, 202, '#E3F2FD', C.osc, 6);
    if (n >= 1) s += pa('M5,120 L90,55 L175,115 L250,65 L335,125 L335,205 L5,205 Z', '#B0BEC5', C.osc, 1.5);
    if (n >= 2) s += pa('M5,155 L120,95 L230,160 L335,120 L335,205 L5,205 Z', '#66BB6A', C.osc, 1.5);
    if (n >= 3) s += pa('M5,190 L70,150 L190,195 L335,165 L335,205 L5,205 Z', '#2E7D32', C.osc, 1.5);
    return S(340, 210, s); }
  ej('planos_profundidad', function (el) { escena(el, '', function () { return [
    { vis: hoja(pa('M70,60 L260,50 L280,160 L90,170 Z', null, C.osc, 4)), txt: 'Una línea que se <b>cierra</b> deja adentro una superficie.' },
    { vis: hoja(pa('M70,60 L260,50 L280,160 L90,170 Z', '#FFB74D', C.osc, 2)), txt: 'Esa superficie es un <b>plano</b>: tiene ancho y alto. Puede llevar color, textura o luz.' },
    { vis: montes(1), txt: 'Armamos un paisaje con planos. El primero queda <b>al fondo</b>.' },
    { vis: montes(2), txt: 'Otro plano lo <b>tapa en parte</b>: ya parece estar más cerca.' },
    { vis: montes(3), txt: 'Con tres planos <b>superpuestos</b> la hoja, que es plana, da sensación de <b>profundidad</b>.' }]; }); });
  M.planos_profundidad = { tipo: 'ejemplo', pasos: true, render: M.planos_profundidad.render };

  // ---------- tonos: aclarar y oscurecer un mismo color ----------
  var TONOS = ['#E3F2FD', '#90CAF9', '#1E88E5', '#1565C0', '#0B2F66'], TNOM = ['muy claro', 'claro', 'de partida', 'oscuro', 'muy oscuro'];
  function tonos(on) { var s = ''; TONOS.forEach(function (c, i) { if (on.indexOf(i) < 0) return; s += rc(14 + i * 64, 60, 56, 80, c, C.osc, 8) + tx(42 + i * 64, 160, TNOM[i], { a: 'middle', s: 9.5, w: 800 }); }); return S(340, 180, s); }
  ej('escala_tonos', function (el) { escena(el, '', function () { return [
    { vis: tonos([2]), txt: 'Partimos de un solo color: este <b>azul</b>.' },
    { vis: tonos([1, 2]), txt: 'Si le agregamos un poco de <b>blanco</b>, se aclara. Sigue siendo azul.' },
    { vis: tonos([0, 1, 2]), txt: 'Con más blanco obtenemos un celeste muy suave.' },
    { vis: tonos([0, 1, 2, 3]), txt: 'Para <b>oscurecer</b> se suma, de a muy poco, un color más oscuro o el complementario.' },
    { vis: tonos([0, 1, 2, 3, 4]), txt: 'Cada versión es un <b>tono</b>: el mismo color, más claro o más oscuro.' }]; }); });
  M.escala_tonos = { tipo: 'ejemplo', pasos: true, render: M.escala_tonos.render };

  // ---------- paleta en una obra: dominante, apoyos y acento ----------
  function afiche(n) { var s = rc(4, 4, 332, 206, '#FFFFFF', C.osc, 6);
    if (n >= 1) s += rc(8, 8, 324, 198, '#1565C0', null, 4);
    if (n >= 2) s += pa('M8,206 L8,150 Q90,105 175,150 T332,140 L332,206 Z', '#26A69A') + pa('M8,206 L8,180 Q110,150 220,184 T332,176 L332,206 Z', '#B2DFDB');
    if (n >= 3) s += ci(246, 62, 24, '#FFB300');
    return S(340, 214, s); }
  function reparto(n) { var L = [['#1565C0', 'dominante', 58], ['#26A69A', 'apoyo', 20], ['#B2DFDB', 'apoyo', 14], ['#FFB300', 'acento', 8]], ver = n >= 3 ? 4 : n >= 2 ? 3 : n >= 1 ? 1 : 4;
    return '<div style="display:flex;width:100%;margin:8px auto;max-width:340px;border:1px solid #607D8B;border-radius:6px;overflow:hidden">' + L.slice(0, ver).map(function (q) { return '<span style="width:' + q[2] + '%;height:26px;background:' + q[0] + '"></span>'; }).join('') + '</div>' + '<p class="nat-card">' + (n === 0 ? 'Cuatro colores elegidos' : L.slice(0, ver).map(function (q) { return q[1]; }).filter(function (v, i, a) { return a.indexOf(v) === i; }).join(' · ')) + '</p>'; }
  ej('paleta_obra', function (el) { escena(el, '', function () { return [
    { vis: reparto(0), txt: 'Antes de pintar elegimos <b>pocos colores</b>: esa es la paleta de este paisaje.' },
    { vis: afiche(1) + reparto(1), txt: 'El <b>dominante</b> es el que ocupa más lugar: acá, el azul.' },
    { vis: afiche(2) + reparto(2), txt: 'Los <b>apoyos</b> acompañan al principal sin taparlo: dos verdes.' },
    { vis: afiche(3) + reparto(3), txt: 'El <b>acento</b> aparece muy poco y por eso resalta: el sol anaranjado.' }]; }); });
  M.paleta_obra = { tipo: 'ejemplo', pasos: true, render: M.paleta_obra.render };
  prDibujo('paleta_obra', [
    ['En este paisaje, ¿cuál es el color dominante?', 'El azul', ['El anaranjado', 'El verde claro'], function () { return afiche(3); }],
    ['En este paisaje, ¿cuál es el color de acento?', 'El anaranjado', ['El azul', 'El verde'], function () { return afiche(3); }],
    ['Querés que un detalle chico resalte. ¿Qué papel le das a su color?', 'Acento', ['Dominante']],
    ['Un color cubre más de la mitad de la obra. ¿Qué papel cumple?', 'Dominante', ['Acento', 'Apoyo']]]);

  // ---------- soportes: el mismo trazo sobre distintas superficies ----------
  function sop(k) { var f = ['#FFFFFF', '#FAF6EC', '#C8A27A', '#F1EBDD', '#B98652'][k], s = rc(40, 12, 260, 160, f, C.osc, k === 2 ? 2 : 6), i;
    if (k === 1) for (i = 0; i < 420; i++) s += ci(46 + (i * 37) % 248, 18 + (i * 61) % 148, 1.1, 'rgba(121,85,72,.28)');
    if (k === 2) { for (i = 0; i < 20; i++) s += ln(48 + i * 13, 172, 48 + i * 13, 186, '#8D6E63', 3); s += rc(40, 186, 260, 6, '#A9825C', C.osc, 1); }
    if (k === 3) { for (i = 1; i < 32; i++) s += ln(40 + i * 8, 13, 40 + i * 8, 171, 'rgba(121,85,72,.22)', 1); for (i = 1; i < 20; i++) s += ln(41, 12 + i * 8, 299, 12 + i * 8, 'rgba(121,85,72,.22)', 1); }
    if (k === 4) for (i = 0; i < 9; i++) s += pa('M42,' + (24 + i * 17) + ' q60,' + ((i % 3) * 8 - 8) + ' 128,0 t128,' + ((i % 2) * 6 - 3), null, 'rgba(78,52,46,.5)', 2);
    s += pa('M75,120 q45,-80 95,-30 t95,-10', null, '#1565C0', 11, k === 1 || k === 3 ? ' stroke-dasharray="9 2"' : '');
    return S(340, 200, s); }
  var SOP = [['Papel liso', 'el trazo sale parejo y limpio'], ['Papel con grano', 'sus pequeños relieves cortan un poco el trazo'], ['Cartón', 'es rígido y aguanta cosas pegadas encima'], ['Lienzo (tela)', 'la trama del tejido se nota en la pintura'], ['Madera', 'es firme y sus vetas quedan a la vista']];
  ej('soportes', function (el) { escena(el, '', function () { return SOP.map(function (q, k) { return { vis: sop(k) + '<p class="nat-card"><b>' + q[0] + '</b></p>', txt: (k === 0 ? 'La <b>pintura azul</b> es el material; la hoja es el <b>soporte</b>. En ' : 'Mismo material sobre otro soporte: en ') + q[0].toLowerCase() + ', ' + q[1] + '.' }; }); }); });
  M.soportes = { tipo: 'ejemplo', pasos: true, render: M.soportes.render };
  prDibujo('soportes', [
    ['¿Qué soporte es?', 'Madera', ['Papel liso', 'Lienzo (tela)'], function () { return sop(4); }],
    ['¿Qué soporte es?', 'Lienzo (tela)', ['Cartón', 'Madera'], function () { return sop(3); }],
    ['¿Qué soporte es?', 'Cartón', ['Papel liso', 'Madera'], function () { return sop(2); }],
    ['En una pintura con acrílico sobre madera, ¿cuál es el soporte?', 'La madera', ['El acrílico']],
    ['En un dibujo con tinta sobre tela, ¿cuál es el material?', 'La tinta', ['La tela']]]);

  // ---------- armonía de texturas ----------
  function trama(t, x, y, w, h) { var s = rc(x, y, w, h, '#FFF3E0', C.osc, 0), i, j;
    if (t === 0) for (j = y + 8; j < y + h - 4; j += 11) for (i = x + 8; i < x + w - 4; i += 11) s += ci(i, j, 2.2, '#6D4C41');
    if (t === 1) for (j = y + 7; j < y + h - 2; j += 8) s += ln(x + 3, j, x + w - 3, j, '#00695C', 2);
    if (t === 2) for (j = y + 12; j < y + h - 4; j += 14) for (i = x + 4; i < x + w - 16; i += 16) s += pa('M' + i + ',' + j + ' q4,-8 8,0 t8,0', null, '#1565C0', 2);
    if (t === 3) for (i = x + 8; i < x + w - 6; i += 9) s += ln(i - 5, y + h - 4, i + 5, y + 4, '#AD1457', 2);
    return s; }
  function mesa(m) { var s = '';
    if (m === 0) [0, 1, 2, 3, 2, 3, 0, 1, 3, 0, 1, 2].forEach(function (t, k) { s += trama(t, 20 + (k % 4) * 75, 12 + Math.floor(k / 4) * 60, 75, 60); });
    if (m >= 1) s += trama(0, 20, 12, 300, 180) + trama(1, 205, 120, 95, 55);
    if (m >= 2) s += rc(40, 30, 130, 80, '#FFF3E0', C.osc, 0);
    return S(340, 204, s); }
  ej('armonia_texturas', function (el) { escena(el, '', function () { return [
    { vis: mesa(0), txt: 'Cuatro texturas repartidas por igual: todas <b>compiten</b> y la mirada no sabe dónde parar.' },
    { vis: mesa(1), txt: 'Ahora una <b>domina</b> (los puntos) y otra acompaña en una zona chica (las rayas).' },
    { vis: mesa(2), txt: 'Sumamos una <b>zona lisa</b>: la mirada descansa y las texturas se notan más.' }]; }); });
  M.armonia_texturas = { tipo: 'ejemplo', pasos: true, render: M.armonia_texturas.render };

  // ---------- tres maneras de bocetar el mismo objeto (una taza) ----------
  function taza(k, x) { var s = rc(x, 8, 140, 170, '#FFFDF7', C.osc, 6);
    if (k === 0) s += g('translate(' + x + ' 0)', pa('M45,55 q-8,50 6,92 M96,52 q10,46 -4,96 M40,58 q30,-16 62,-4 M48,148 q24,14 46,0 M98,70 q36,4 2,48 M52,60 q20,10 48,-4', null, C.osc, 1.6));
    if (k === 1) s += g('translate(' + x + ' 0)', pa('M42,60 C60,44 88,52 104,58 C108,90 94,92 100,74 C140,70 128,120 96,112 C104,140 92,160 70,150 C40,166 52,120 44,104 C30,80 56,72 50,66 C62,72 80,68 90,52', null, C.osc, 2));
    if (k === 2) s += g('translate(' + x + ' 0)', '<ellipse cx="78" cy="154" rx="44" ry="8" fill="#B0BEC5"/>' + pa('M44,60 L50,142 Q72,160 94,142 L100,60 Z', '#CFD8DC', C.osc, 2) + pa('M80,66 L78,152 Q90,150 94,142 L99,62 Z', '#78909C') + '<ellipse cx="72" cy="60" rx="28" ry="9" fill="#ECEFF1" stroke="' + C.osc + '" stroke-width="2"/>' + pa('M99,74 q32,4 -3,44', null, C.osc, 6));
    return s; }
  var BOC = [['Gesto', '30 segundos', 'pocas líneas sueltas para captar la forma general y la postura'], ['Contorno ciego', '1 minuto', 'se sigue el borde con los ojos, sin mirar la hoja: queda torcido y está bien'], ['Boceto con valores', '5 minutos', 'se suman luces y sombras con distintos grises']];
  ej('bocetos', function (el) { escena(el, '', function () { return BOC.map(function (b, k) { return { vis: S(340, 210, taza(k, 100) + tx(170, 200, b[0] + ' · ' + b[1], { a: 'middle', s: 13, w: 900 })), txt: '<b>' + b[0] + '</b> (' + b[1] + '): ' + b[2] + '.' }; }).concat([{ vis: S(470, 210, [0, 1, 2].map(function (k) { return taza(k, 10 + k * 155) + tx(80 + k * 155, 198, BOC[k][1], { a: 'middle', s: 12, w: 900 }); }).join('')), txt: 'Es la <b>misma taza</b>. Según el tiempo y el objetivo, cada boceto registra cosas distintas.' }]); }); });
  M.bocetos = { tipo: 'ejemplo', pasos: true, render: M.bocetos.render };

  // ---------- 2) color y emociones ----------
  var PAL = [['Cálida e intensa', ['#FFCA28', '#FB8C00', '#E53935', '#6D1B1B', '#FFF176'], 'energía, calor, urgencia'], ['Fría y oscura', ['#37474F', '#283593', '#1A237E', '#0D1B2A', '#90A4AE'], 'misterio, soledad, frío'], ['Pastel y clara', ['#E1F5FE', '#C8E6C9', '#F8BBD0', '#B39DDB', '#FFF9C4'], 'calma, ternura, suavidad'], ['Apagada y gris', ['#CFD8DC', '#A1887F', '#8D8D83', '#5D5A52', '#BCAAA4'], 'nostalgia, cansancio, quietud']];
  function paisaje(k) { var c = PAL[k][1]; return S(320, 200, rc(0, 0, 320, 130, c[0], null, 0) + ci(238, 56, 28, c[4]) + pa('M0,130 L90,60 L170,130 Z', c[1]) + pa('M100,130 L210,76 L320,130 Z', c[2]) + rc(0, 130, 320, 70, c[3], null, 0) + rc(60, 118, 46, 36, c[2]) + pa('M54,118 L83,94 L112,118 Z', c[1]) + rc(76, 132, 14, 22, c[4], null, 0)); }
  function muestras(k) { return '<div style="display:flex;justify-content:center;gap:4px;margin:6px 0">' + PAL[k][1].map(function (x) { return '<span style="width:34px;height:24px;border-radius:5px;border:1px solid #607D8B;background:' + x + '"></span>'; }).join('') + '</div>'; }
  ej('color_emocion', function (el) { escena(el, sel('c', 'Paleta', PAL.map(function (x, i) { return [i, x[0]]; }), 0), function (o) { var k = +(o.c || 0), P = PAL[k];
    return [{ vis: paisaje(k), txt: 'Mirá este paisaje. Antes de leer: ¿qué te hace sentir?' }, { vis: paisaje(k) + muestras(k), txt: 'Está pintado con una paleta <b>' + P[0].toLowerCase() + '</b>. Suele asociarse con ' + P[2] + '.' },
      { vis: fila([0, 1, 2, 3].map(function (i) { return [paisaje(i), PAL[i][0]]; })), txt: 'El <b>dibujo es el mismo</b>; solo cambió el color, y cambia el clima de la imagen.' },
      { vis: fila([0, 1, 2, 3].map(function (i) { return [paisaje(i), PAL[i][2]]; })), txt: 'Estas asociaciones <b>no son iguales para todas las personas</b>: dependen de la cultura, el contexto y la experiencia.' }]; }); });
  prDibujo('color_emocion', [
    ['Querés transmitir calma y ternura. ¿Con qué paleta lo pintaron así?', 'Pastel y clara', ['Cálida e intensa', 'Fría y oscura'], function () { return paisaje(2); }],
    ['¿Qué paleta usa este paisaje?', 'Cálida e intensa', ['Fría y oscura', 'Apagada y gris'], function () { return paisaje(0); }],
    ['¿Qué paleta usa este paisaje?', 'Fría y oscura', ['Cálida e intensa', 'Pastel y clara'], function () { return paisaje(1); }],
    ['¿Qué paleta usa este paisaje?', 'Apagada y gris', ['Cálida e intensa', 'Pastel y clara'], function () { return paisaje(3); }],
    ['¿El rojo significa lo mismo para todas las personas?', 'No: depende del contexto y la cultura', ['Sí: siempre significa enojo']]]);

  // ---------- 3) frotage, collage y técnicas mixtas ----------
  var HOJA = 'M170,30 C240,60 250,130 170,175 C90,130 100,60 170,30 Z';
  function nervios(c, w) { var s = pa(HOJA, null, c, w) + pa('M170,35 L170,195', null, c, w); for (var i = 0; i < 4; i++) { var y = 70 + i * 28; s += pa('M170,' + (y + 14) + ' L' + (130 + i * 4) + ',' + (y - 4) + ' M170,' + (y + 14) + ' L' + (210 - i * 4) + ',' + (y - 4), null, c, w); } return s; }
  function lapiz() { var s = ''; for (var i = 0; i < 46; i++) s += ln(80 + i * 4, 25, 60 + i * 4, 190, 'rgba(55,71,79,.28)', 3); return s; }
  function frot(k) { if (k === 0) return hoja(pa(HOJA, '#7CB342', '#33691E', 2) + nervios('#33691E', 3)); if (k === 1) return hoja(rc(55, 18, 230, 180, 'rgba(255,255,255,.92)', C.gris, 0) + nervios('#E0E0E0', 2)); return hoja(rc(55, 18, 230, 180, '#fff', C.gris, 0) + lapiz() + nervios('#263238', 3)); }
  function mixta(k) { var s = '';
    if (k >= 1) s += pa('M40,150 q40,-50 80,-10 t90,-10 t90,20', null, '#FDD835', 7) + ci(255, 58, 22, 'none', '#FDD835') + pa('M255,26 L255,14 M255,90 L255,102 M223,58 L211,58 M287,58 L299,58', null, '#FDD835', 6);
    if (k >= 2) s += rc(14, 14, 312, 182, 'rgba(30,136,229,.45)', null, 0) + (k >= 1 ? pa('M40,150 q40,-50 80,-10 t90,-10 t90,20', null, '#FFF59D', 7) + ci(255, 58, 22, 'none', '#FFF59D') : '');
    if (k >= 3) s += pa('M30,196 L34,150 L120,112 L170,196 Z', '#8D6E63', '#fff', 3) + pa('M140,196 L220,120 L316,168 L318,196 Z', '#A1887F', '#fff', 3) + ln(160, 175, 290, 175, '#6D4C41', 2, ' stroke-dasharray="3 5"') + ln(60, 170, 130, 150, '#6D4C41', 2, ' stroke-dasharray="3 5"');
    if (k >= 4) s += pa('M95,128 L95,82 M95,100 L72,78 M95,94 L120,70 M95,82 L84,62 M95,82 L110,58', null, '#212121', 3) + pa('M180,48 q10,-10 20,0 q10,-10 20,0', null, '#212121', 2.5);
    return hoja(s); }
  function collage() { return hoja(pa('M40,60 L150,40 L160,150 L55,165 Z', '#EF9A9A') + g('rotate(8 200 100)', rc(140, 55, 130, 90, '#ECEFF1', C.gris, 0) + [0, 1, 2, 3, 4, 5].map(function (i) { return ln(150, 70 + i * 12, 258, 70 + i * 12, '#90A4AE', 3); }).join('')) + pa('M200,130 L300,110 L290,190 L215,185 Z', '#81C784') + ci(110, 130, 38, '#FFD54F', C.osc)); }
  ej('tecnicas_mixtas', function (el, p) { var md = (p && p.modo) || ''; escena(el, md ? '' : sel('t', 'Qué vemos', [['frotage', 'Frotage'], ['collage', 'Collage y ensamblaje'], ['mixta', 'Técnica mixta, por capas']], 'frotage'), function (o) { var t = md || o.t || 'frotage';
    if (t === 'frotage') return [{ vis: frot(0), txt: '<b>Frotage</b>: se parte de una superficie con relieve, como una hoja de árbol con las nervaduras hacia arriba.' }, { vis: frot(1), txt: 'Se apoya un <b>papel fino</b> encima y se sujeta para que no se mueva.' }, { vis: frot(2), txt: 'Se frota con el lápiz de costado: la <b>textura aparece</b> en el papel.' }];
    if (t === 'collage') return [{ vis: collage(), txt: '<b>Collage</b>: se arma una imagen <b>pegando</b> recortes de papeles, telas o fotos, que se superponen.' }, { vis: collage() + nota('Cuando se unen objetos con volumen (tapas, maderas, cajas), se llama <b>ensamblaje</b>.'), txt: 'El collage suele ser plano; el <b>ensamblaje</b> sale hacia el espacio.' }];
    var V = ['La hoja en blanco: el <b>soporte</b>. Para técnicas con agua conviene un papel grueso.', 'Capa 1: dibujamos con <b>crayón de cera</b>.', 'Capa 2: pasamos <b>acuarela</b>. La cera rechaza el agua y el dibujo sigue visible.', 'Capa 3: con la pintura <b>seca</b>, pegamos recortes.', 'Capa 4: los detalles finos van al final, con <b>tinta o marcador</b>. Mezclar varias técnicas es <b>técnica mixta</b>.'];
    return V.map(function (v, k) { return { vis: mixta(k), txt: v }; }); }); });
  M.tecnicas_mixtas = { tipo: 'ejemplo', pasos: true, render: M.tecnicas_mixtas.render };
  prDibujo('tecnicas_mixtas', [
    ['¿Con qué técnica se hizo?', 'Frotage', ['Collage', 'Ensamblaje'], function () { return frot(2); }],
    ['¿Con qué técnica se hizo?', 'Collage', ['Frotage', 'Acuarela sola'], collage],
    ['Dibujaste con crayón y después pasás acuarela. ¿Qué pasa donde hay cera?', 'La cera rechaza el agua y el dibujo se ve', ['La acuarela borra el crayón']],
    ['Unís tapas, una caja y un pedazo de madera. ¿Qué es?', 'Un ensamblaje', ['Un frotage', 'Una acuarela']],
    ['¿Cuándo conviene hacer las líneas finas de tinta?', 'Al final, sobre las capas secas', ['Primero, antes de la acuarela y el collage']]]);

  // ---------- 4) serigrafía con plantilla ----------
  var EST = 'M170,48 L186,88 L229,90 L195,117 L207,158 L170,134 L133,158 L145,117 L111,90 L154,88 Z';
  function malla(x) { var s = ''; for (var i = 0; i <= 20; i++) s += ln(x + i * 9, 30, x + i * 9, 180, 'rgba(96,125,139,.45)', .7); for (var j = 0; j <= 16; j++) s += ln(x, 30 + j * 9.4, x + 180, 30 + j * 9.4, 'rgba(96,125,139,.45)', .7); return rc(x - 8, 22, 196, 166, 'none', '#8D6E63', 3) + s; }
  function seri(k) { var s = '';
    if (k === 0) s = rc(90, 40, 160, 130, '#FFE0B2', C.osc, 2) + pa(EST, '#FFFDF7', C.osc, 2) + tx(170, 196, 'plantilla: la estrella está calada', { a: 'middle', s: 12, w: 800 });
    if (k === 1) s = rc(80, 30, 180, 150, '#FFE0B2', null, 0) + pa(EST, '#FFFDF7') + malla(80) + tx(170, 204, 'plantilla pegada bajo la malla', { a: 'middle', s: 12, w: 800 });
    if (k === 2) s = rc(80, 30, 180, 150, '#FFE0B2', null, 0) + pa(EST, '#FFFDF7') + rc(84, 34, 100, 142, 'rgba(30,136,229,.85)', null, 4) + malla(80) + rc(180, 26, 14, 158, '#6D4C41', C.osc, 3) + fl(205, 105, 245, 105, C.coral, 4) + tx(170, 204, 'la racleta arrastra la tinta', { a: 'middle', s: 12, w: 800 });
    if (k === 3) s = rc(80, 30, 180, 150, '#fff', C.gris, 0) + pa(EST, '#1E88E5') + tx(170, 204, 'copia: pasa tinta solo por lo calado', { a: 'middle', s: 12, w: 800 });
    if (k === 4) s = rc(80, 30, 180, 150, '#fff', C.gris, 0) + pa(EST, '#1E88E5') + ci(170, 108, 22, '#FDD835') + tx(170, 204, 'segundo color: otra plantilla', { a: 'middle', s: 12, w: 800 });
    return hoja(s, 340, 220); }
  ej('serigrafia', function (el) { escena(el, '', function () { return [{ vis: seri(0), txt: 'En la <b>serigrafía</b> con plantilla, primero se <b>cala</b> la forma: se recorta lo que queremos que quede impreso.' }, { vis: seri(1), txt: 'La plantilla se fija debajo de una <b>malla</b> tensada en un marco (en casa puede ser una tela fina en un bastidor).' }, { vis: seri(2), txt: 'Se pone tinta y se arrastra con una <b>racleta</b>: la tinta pasa por la malla <b>solo donde está calado</b>.' }, { vis: seri(3), txt: 'Se levanta el marco: queda la copia. A diferencia del grabado en relieve, <b>no sale en espejo</b>.' }, { vis: seri(4), txt: 'Para sumar colores se imprime <b>un color por vez</b>, cada uno con su plantilla, dejando secar entre pasadas.' }]; }); });
  prDibujo('serigrafia', [
    ['¿Por dónde pasa la tinta?', 'Por la parte calada de la plantilla', ['Por la parte tapada'], function () { return seri(1); }],
    ['¿Cómo se llama la herramienta que arrastra la tinta?', 'Racleta', ['Gubia', 'Espátula de modelar']],
    ['Si calás la letra R como se lee y la ponés del derecho, ¿cómo sale en la copia?', 'Igual: se lee bien', ['En espejo']],
    ['Querés imprimir un dibujo de dos colores. ¿Qué hacés?', 'Una plantilla por color y dejar secar', ['Poner los dos colores juntos en una sola pasada siempre']],
    ['¿Esta copia salió de una plantilla con la estrella calada?', 'Sí: la tinta quedó en la estrella', ['No: tendría que estar pintado todo menos la estrella'], function () { return seri(3); }]]);

  // ---------- 5) arte efímero y arte de acción ----------
  function playa(t) { var s = rc(8, 8, 324, 70, '#B3E5FC', null, 0) + rc(8, 78, 324, 124, '#FFE0A3', null, 0);
    for (var i = 0, a = 1.2; i < 40; i++) { var r = 5.4 * a; a += 13.5 / r; if (t === 2 && i % 3 === 0) continue; if (t === 3 && i % 4) continue;
      s += '<ellipse cx="' + N.r1(170 + r * Math.cos(a) * 1.45 + (t > 1 ? (i % 5 - 2) * 6 : 0)) + '" cy="' + N.r1(142 + r * Math.sin(a) * .68) + '" rx="' + N.r1(4 + i * .11) + '" ry="' + N.r1(3 + i * .08) + '" fill="#6D4C41"/>'; }
    if (t >= 2) s += pa('M8,' + (t === 2 ? 118 : 160) + ' q40,-14 81,0 t81,0 t81,0 t81,0 L332,78 L8,78 Z', 'rgba(41,182,246,.55)');
    return hoja(s); }
  function persona(x, y, pose, c) { var b = ci(0, -88, 15, '#FFCC80', C.osc);
    b += pose === 0 ? pa('M0,-72 L0,-30 M0,-62 L-34,-92 M0,-62 L34,-92 M0,-30 L-18,12 M0,-30 L18,12', null, c, 8) : pose === 1 ? pa('M0,-72 L0,-30 M0,-62 L-40,-62 M0,-62 L40,-62 M0,-30 L-18,12 M0,-30 L18,12', null, c, 8) : pa('M0,-72 L12,-34 M2,-60 L-26,-36 M2,-60 L32,-48 M12,-34 L-14,-8 L-10,12 M12,-34 L34,-10 L40,12', null, c, 8);
    return g('translate(' + x + ' ' + y + ')', b); }
  function accion(k) { var s = rc(8, 150, 324, 52, '#D7CCC8', null, 0) + persona(170, 150, k, '#5E35B1'); [40, 75, 265, 300].forEach(function (x, i) { s += ci(x, 168 + (i % 2) * 8, 11, '#78909C') + rc(x - 13, 178 + (i % 2) * 8, 26, 20, '#78909C', null, 8); }); return hoja(s + tx(170, 22, 'momento ' + (k + 1), { a: 'middle', s: 12, w: 800 })); }
  function pintado() { return hoja(persona(170, 175, 1, '#37474F') + pa('M150,92 l16,4 M150,100 l15,3 M190,92 l-16,4 M190,100 l-15,3', null, '#E53935', 3.5) + pa('M158,76 q12,-9 24,0', null, '#8E24AA', 4) + pa('M118,113 l8,0 M214,113 l8,0 M130,113 l6,0 M204,113 l6,0', null, '#FF7043', 8) + ci(170, 130, 7, '#FDD835') + ci(140, 112, 6, '#1E88E5') + ci(200, 112, 6, '#43A047')); }
  function cartel(k) { return playa(k); }
  ej('arte_accion', function (el) { escena(el, sel('t', 'Qué vemos', [['efimero', 'Arte efímero y land art'], ['accion', 'Performance y body art']], 'efimero'), function (o) {
    if ((o.t || 'efimero') === 'efimero') return [{ vis: cartel(1), txt: 'Una espiral de piedras armada en la playa. El <b>land art</b> usa el paisaje y sus materiales como parte de la obra.' }, { vis: cartel(2), txt: 'Sube el agua y la obra <b>cambia</b>. En el <b>arte efímero</b>, que dure poco es parte de la idea.' }, { vis: cartel(3), txt: 'Después casi no queda nada. Por eso se registra con <b>fotos, videos o dibujos</b>.' }, { vis: cartel(1) + nota('Una <b>instalación</b> es una obra armada para un espacio, que el público puede recorrer. Puede ser efímera o no.'), txt: 'Antes de intervenir un lugar: pedir permiso, no dañar seres vivos y no dejar basura.' }];
    return [{ vis: accion(0), txt: 'En la <b>performance</b>, la obra es una <b>acción</b> que se hace en vivo: usa el cuerpo, el tiempo y el espacio.' }, { vis: accion(1), txt: 'Importa <b>lo que pasa mientras ocurre</b>, y también cómo reacciona el público.' }, { vis: accion(2), txt: 'Al terminar, quedan los registros y el recuerdo.' }, { vis: pintado(), txt: 'En el <b>body art</b> el cuerpo es el <b>soporte</b>: por ejemplo, se pinta. Se hace con consentimiento y con productos aptos para la piel.' }]; }); });
  prDibujo('arte_accion', [
    ['Una figura armada con piedras que el agua va a deshacer. ¿Qué es?', 'Land art efímero', ['Body art', 'Un grabado'], function () { return playa(1); }],
    ['Aquí el cuerpo es el soporte de la pintura. ¿Qué es?', 'Body art', ['Land art', 'Instalación'], pintado],
    ['Una artista hace una acción en vivo frente al público. ¿Qué es?', 'Una performance', ['Un collage', 'Un afiche'], function () { return accion(1); }],
    ['La obra va a desaparecer. ¿Cómo se la puede conocer después?', 'Con fotos, videos o dibujos de registro', ['De ninguna manera']],
    ['Antes de intervenir una plaza con tu obra, ¿qué hacés?', 'Pedir permiso y pensar cómo no dañar el lugar', ['Pintar directamente sobre los árboles']]]);

  // ---------- 6) lettering ----------
  function guias(extra) { var s = ''; [[50, 'ascendente'], [90, 'altura x'], [160, 'línea base'], [196, 'descendente']].forEach(function (q, i) { s += ln(16, q[0], 262, q[0], i === 2 ? C.coral : '#90A4AE', i === 2 ? 2 : 1.2, i === 2 ? '' : ' stroke-dasharray="5 4"') + tx(268, q[0] + 4, q[1], { s: 10, w: 700 }); }); return s + (extra || ''); }
  var SKEL = 'M40,160 L40,52 M40,115 C55,82 90,82 90,115 L90,160 M115,125 C115,78 170,78 170,125 C170,172 115,172 115,125 M195,52 L195,150 C197,162 208,162 214,156';
  var GRUESO = 'M40,54 L40,158 M90,117 L90,158 M142.5,89.75 C128.75,89.75 115,101.5 115,125 C115,148.5 128.75,160.25 142.5,160.25 M195,54 L195,148';
  function adorno() { return pa('M214,156 C250,130 252,185 205,188 C150,192 90,186 34,190', null, C.teal, 2.5); }
  function lett(k) { var s = guias(); if (k >= 1) s += pa(SKEL, null, k >= 2 ? '#263238' : '#78909C', 2.5); if (k >= 2) s += pa(GRUESO, null, '#263238', 9); if (k >= 3) s += adorno(); return hoja(s, 340, 220); }
  function familias() { return '<div class="art-tex"><div>' + S(160, 70, '<text x="80" y="45" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="30" fill="#263238">holaaa</text>') + '<b>Tipografía</b><small>letras ya diseñadas: se repiten iguales</small></div><div>' + S(160, 70, '<text x="80" y="45" text-anchor="middle" style="font-family:WaveManuscrita,cursive" font-size="34" fill="#263238">hola</text>') + '<b>Caligrafía</b><small>escribir con trazo cuidado</small></div><div>' + S(160, 70, g('translate(18 -6) scale(.5)', pa(SKEL, null, '#C2552E', 4) + pa(GRUESO, null, '#C2552E', 14))) + '<b>Lettering</b><small>letras dibujadas para esa pieza</small></div></div>'; }
  ej('lettering', function (el) { escena(el, '', function () { return [{ vis: familias(), txt: '<b>Lettering</b> es <b>dibujar</b> letras: se construyen, se corrigen y se adornan. (La muestra de caligrafía es una letra de computadora que la imita.)' }, { vis: lett(0), txt: 'Primero se trazan <b>guías</b>: la línea base, la altura de las minúsculas y hasta dónde suben o bajan las letras.' }, { vis: lett(1), txt: 'Con lápiz suave dibujamos el <b>esqueleto</b> de la palabra «hol», cuidando que el espacio entre letras se vea parejo.' }, { vis: lett(2), txt: 'Engrosamos los <b>trazos que bajan</b> y dejamos finos los que suben: es un efecto que imita la pluma.' }, { vis: lett(3), txt: 'Al final, un <b>adorno</b>, sin tapar las letras: primero tiene que leerse.' }]; }); });
  prDibujo('lettering', [
    ['¿Qué línea es la que está marcada en color, donde se apoyan las letras?', 'La línea base', ['La altura x', 'La ascendente'], function () { return lett(1); }],
    ['En el efecto de pluma, ¿qué trazos se engrosan?', 'Los que bajan', ['Los que suben', 'Todos por igual']],
    ['¿Qué se hace primero?', 'Trazar las guías', ['Poner los adornos', 'Engrosar los trazos']],
    ['¿Qué distingue al lettering de una tipografía?', 'Las letras se dibujan para esa pieza', ['Las letras siempre salen idénticas']],
    ['El adorno tapa media palabra. ¿Qué hacés?', 'Lo achico o lo muevo: primero se tiene que leer', ['Lo dejo: el adorno es lo principal']]]);

  // ---------- 7) ilustración: estilos y técnicas ----------
  var CUERPO = 'M92,124 C92,82 140,66 178,86 C190,60 224,52 240,76 C252,96 238,112 222,116 C224,158 188,176 150,170 C116,168 92,150 92,124 Z', ALA = 'M118,118 C140,96 182,104 188,128 C166,150 132,146 118,118 Z', PICO = 'M243,78 L272,86 L240,98 Z', COLA = 'M96,118 L50,92 L58,128 L44,146 L100,142 Z', PATAS = 'M140,168 L136,192 M172,168 L176,192 M110,194 L230,194';
  function pajaro(k) { var s = '';
    if (k === 0) s = pa(COLA, 'none', C.osc, 2.5) + pa(CUERPO, '#FFFDF7', C.osc, 2.5) + pa(ALA, 'none', C.osc, 2.5) + pa(PICO, 'none', C.osc, 2.5) + ci(218, 80, 4, C.osc) + pa(PATAS, null, C.osc, 2.5);
    if (k === 1) s = pa(COLA, '#00796B') + pa(CUERPO, '#26A69A') + pa(ALA, '#00695C') + pa(PICO, '#FB8C00') + ci(218, 80, 5, '#212121') + pa(PATAS, null, '#6D4C41', 5);
    if (k === 2) { s = g('translate(6 -5)', pa(CUERPO, 'rgba(38,166,154,.35)')) + pa(CUERPO, 'rgba(66,165,245,.4)') + g('translate(-6 4)', pa(COLA, 'rgba(126,87,194,.4)')) + pa(ALA, 'rgba(30,136,229,.45)') + g('translate(3 3)', pa(ALA, 'rgba(0,137,123,.3)')) + pa(PICO, 'rgba(251,140,0,.65)') + ci(218, 80, 4, '#263238') + pa(PATAS, null, 'rgba(93,64,55,.6)', 3); for (var q = 0; q < 26; q++) s += ci(70 + (q * 61) % 200, 60 + (q * 37) % 130, 1.5 + q % 3, 'rgba(66,165,245,.28)'); }
    if (k === 3) { var P = ''; for (var y = 58; y < 178; y += 7) for (var x = 48; x < 272; x += 7) P += ci(x + (y % 14 ? 3 : 0), y, 2.7, ['#00897B', '#26A69A', '#1E88E5', '#7CB342'][(x * 7 + y * 3) % 4]); s = '<clipPath id="ilu-pt"><path d="' + CUERPO + ' ' + COLA + '"/></clipPath><g clip-path="url(#ilu-pt)">' + P + '</g>' + pa(PICO, '#FB8C00') + ci(218, 80, 5, '#212121') + pa(PATAS, null, '#6D4C41', 3, ' stroke-dasharray="1 6"'); }
    if (k === 4) s = pa(COLA, '#EF9A9A', '#fff', 4) + pa(CUERPO, '#FFD54F', '#fff', 4) + [96, 108, 120, 132, 144].map(function (y) { return ln(104, y, 160, y - 4, '#8D6E63', 1.5, ' stroke-dasharray="6 3"'); }).join('') + pa(ALA, '#81C784', '#fff', 4) + pa(PICO, '#90CAF9', '#fff', 3) + ci(218, 80, 7, '#263238', '#fff') + pa(PATAS, null, '#6D4C41', 4);
    return hoja(s); }
  var ILU = [['Línea', 'solo contornos: es clara y sirve para instructivos o para colorear'], ['Color plano', 'superficies de un solo color, sin sombras: se entiende rápido y funciona en chico'], ['Acuarela', 'manchas transparentes que se superponen: da una sensación suave'], ['Puntillismo', 'la imagen se arma con puntos'], ['Collage', 'recortes de papeles pegados: se notan los bordes y las texturas']];
  ej('ilustracion', function (el) { escena(el, '', function () { return ILU.map(function (x, k) { return { vis: pajaro(k), txt: '<b>' + x[0] + '</b>: ' + x[1] + '.' }; }).concat([{ vis: fila(ILU.map(function (x, k) { return [pajaro(k), x[0]]; })), txt: 'El mismo pájaro, cinco estilos. Se elige según <b>qué se quiere comunicar, a quién y dónde se va a ver</b>.' }]); }); });
  pr('ilustracion', function (el, p, api) { var u = {}; elegir(el, api, function () { var k = rot(ILU.length, u); return { cons: '¿Con qué estilo está hecha esta ilustración?', html: pajaro(k), ops: mezclar([ILU[k][0]].concat(mezclar(ILU.filter(function (x, i) { return i !== k; })).slice(0, 2).map(function (x) { return x[0]; }))), ok: ILU[k][0], bien: '¡Sí! ' + ILU[k][0] + '.' }; }); });

  // ---------- 8) recorte y tratamiento de imágenes ----------
  function foto(o) { o = o || {}; var s = (o.sinFondo ? '' : '<rect width="320" height="200" fill="#90CAF9"/><rect y="130" width="320" height="70" fill="#7CB342"/><circle cx="270" cy="40" r="22" fill="#FFEE58"/><rect x="22" y="70" width="14" height="70" fill="#6D4C41"/><circle cx="30" cy="62" r="32" fill="#2E7D32"/>') + '<path d="M112,178 C108,130 124,118 150,118 C176,118 192,130 188,178 Z" fill="#E53935"/><circle cx="150" cy="90" r="30" fill="#FFCC80"/><path d="M120,86 C122,52 178,52 180,86 C166,70 134,70 120,86 Z" fill="#4E342E"/><circle cx="140" cy="92" r="3.5" fill="#212121"/><circle cx="160" cy="92" r="3.5" fill="#212121"/><path d="M138,104 q12,10 24,0" stroke="#212121" stroke-width="2.5" fill="none"/>';
    if (o.pixel) { var P = ''; for (var y = 0; y < 200; y += 16) for (var x = 0; x < 320; x += 16) { var cx = x + 8, cy = y + 8, c = Math.hypot(cx - 150, cy - 90) < 32 ? (cy < 74 ? '#6D4C41' : '#FFCC80') : (cx > 110 && cx < 190 && cy > 118 && cy < 180) ? '#E53935' : Math.hypot(cx - 30, cy - 62) < 34 ? '#2E7D32' : Math.hypot(cx - 270, cy - 40) < 22 ? '#FFEE58' : cy > 130 ? '#7CB342' : '#90CAF9'; P += '<rect x="' + x + '" y="' + y + '" width="16.5" height="16.5" fill="' + c + '"/>'; } s = P; }
    var v = o.vb || '0 0 320 200', cuadros = ''; if (o.sinFondo) for (var j = 0; j < 10; j++) for (var i = 0; i < 16; i++) cuadros += '<rect x="' + i * 20 + '" y="' + j * 20 + '" width="20" height="20" fill="' + ((i + j) % 2 ? '#fff' : '#CFD8DC') + '"/>';
    return '<svg viewBox="' + v + '" width="100%" style="display:block;margin:0 auto;max-width:' + (o.w || 320) + 'px;aspect-ratio:' + (o.ar || '8/5') + ';border:2px solid #263238;filter:' + (o.f || 'none') + '">' + cuadros + s + '</svg>'; }
  ej('retoque_imagen', function (el) { escena(el, ctrl('b', 'Brillo', 40, 170, 10, 100) + ctrl('c', 'Contraste', 40, 180, 10, 100), function (o) { var b = o.b == null ? 100 : +o.b, c = o.c == null ? 100 : +o.c;
    return [{ vis: foto(), txt: 'La imagen original (un dibujo que hace de foto): una persona, un árbol y mucho cielo.' }, { vis: foto({ vb: '90 45 120 75', w: 320 }), txt: '<b>Recortar</b> es elegir qué queda dentro del cuadro. Acá la atención va a la cara.' }, { vis: foto({ f: 'brightness(' + b + '%) contrast(' + c + '%)' }), txt: 'Mové el <b>brillo</b> (más claro u oscuro) y el <b>contraste</b> (diferencia entre claros y oscuros). Si te pasás, se pierden detalles.' }, { vis: foto({ f: 'grayscale(100%) contrast(115%)' }), txt: 'En <b>blanco y negro</b> pesan más las formas, la luz y las sombras.' }, { vis: foto({ sinFondo: 1 }), txt: '<b>Quitar el fondo</b> deja la figura sola para usarla en otra pieza. Los cuadritos indican transparencia.' }, { vis: foto({ pixel: 1 }), txt: 'Si una imagen chica se agranda mucho, se ve <b>pixelada</b>: conviene partir de una con buena <b>resolución</b>.' }, { vis: foto({ vb: '90 45 120 75' }), txt: 'Antes de publicar: usar imágenes con <b>permiso</b> y no retocar de forma que <b>cambie lo que pasó</b>.' }]; }); });
  prDibujo('retoque_imagen', [
    ['¿Qué se le hizo a la imagen?', 'Se la recortó', ['Se la pasó a blanco y negro', 'Se le quitó el fondo'], function () { return foto({ vb: '90 45 120 75', w: 280 }); }],
    ['¿Qué se le hizo a la imagen?', 'Se le quitó el fondo', ['Se la recortó cerca de la cara', 'Se le subió el brillo'], function () { return foto({ sinFondo: 1, w: 280 }); }],
    ['¿Qué problema tiene?', 'Está pixelada', ['Está muy oscura', 'No tiene color'], function () { return foto({ pixel: 1, w: 280 }); }],
    ['¿Qué problema tiene?', 'Está muy oscura', ['Está pixelada', 'Le falta el fondo'], function () { return foto({ f: 'brightness(35%)', w: 280 }); }],
    ['¿Qué problema tiene?', 'Está demasiado clara y se pierden detalles', ['Está pixelada', 'Está recortada'], function () { return foto({ f: 'brightness(175%)', w: 280 }); }]]);
  // ---------- claroscuro sin lámpara: la escala de valores aplicada a una caja ----------
  function caja3(a, b, c) { return pa('M120,62 L210,32 L292,62 L202,96 Z', a, C.osc, 2) + pa('M120,62 L202,96 L202,172 L120,134 Z', b, C.osc, 2) + pa('M202,96 L292,62 L292,134 L202,172 Z', c, C.osc, 2); }
  function tiras(m) { return [['#F5F5F5', 'claro'], ['#BDBDBD', 'medio'], ['#616161', 'oscuro']].map(function (v, i) { return rc(18, 40 + i * 50, 56, 36, i <= m ? v[0] : '#fff', C.osc, 4) + tx(46, 90 + i * 50, v[1], { a: 'middle', s: 10, w: 800 }); }).join(''); }
  ej('claroscuro_caja', function (el) { escena(el, '', function () { var P = '#FFFDF7';
    return [{ vis: hoja(caja3(P, P, P)), txt: 'Esta caja está hecha solo con <b>líneas</b>. Se entiende la forma, pero las tres caras pesan lo mismo.' },
      { vis: hoja(tiras(2) + caja3(P, P, P)), txt: 'Antes de sombrear preparamos tres <b>valores</b> con el mismo lápiz: claro, medio y oscuro.' },
      { vis: hoja(tiras(2) + caja3('#BDBDBD', '#BDBDBD', '#BDBDBD')), txt: 'Con <b>un solo valor</b> en las tres caras, la caja se ve aplastada.' },
      { vis: hoja(tiras(2) + caja3('#F5F5F5', '#BDBDBD', '#616161')), txt: 'Con <b>un valor distinto en cada cara</b> aparece el volumen: eso es trabajar el <b>claroscuro</b>.' }]; }); });
  M.claroscuro_caja = { tipo: 'ejemplo', pasos: true, render: M.claroscuro_caja.render };
  // ---------- M3 y M4 de Arte I: cada concepto con su propio dibujo ----------
  function pasos(nombre, L) { ej(nombre, function (el) { escena(el, '', L); }); }
  // temperatura: dos cabañas (cálida adelante, fría al fondo)
  function cabana(x, y, k, pared, techo) { return g('translate(' + x + ' ' + y + ') scale(' + k + ')', rc(0, 40, 90, 66, pared, C.osc, 2) + pa('M-10,42 L45,0 L100,42 Z', techo, C.osc, 2) + rc(36, 68, 22, 38, techo, C.osc, 1)); }
  pasos('temperatura_color', function () { var F = '#E3F2FD'; return [
    { vis: hoja(cabana(40, 60, 1.1, '#FB8C00', '#C62828')), txt: 'Esta cabaña usa <b>rojo, naranja y amarillo</b>: son colores <b>cálidos</b>, que suelen sentirse enérgicos.' },
    { vis: hoja(cabana(40, 60, 1.1, '#FB8C00', '#C62828') + cabana(210, 60, 1.1, '#42A5F5', '#283593')), txt: 'La otra, con <b>azules</b>, usa colores <b>fríos</b>: suelen dar calma. Los verdes y violetas también entran en este grupo.' },
    { vis: hoja(rc(10, 10, 320, 110, F, null, 0) + cabana(200, 36, .65, '#90CAF9', '#5C6BC0') + cabana(44, 78, 1.15, '#FB8C00', '#C62828'), 340, 214), txt: 'Juntas en un paisaje, la cálida parece <b>acercarse</b> y la fría <b>alejarse</b>. Así el color ayuda a dar profundidad.' }]; });
  // complementarios: el mismo círculo sobre un vecino y sobre su opuesto
  function par(fondo, figura, x, pie) { return rc(x, 25, 140, 130, fondo, C.osc, 8) + ci(x + 70, 90, 38, figura) + tx(x + 70, 178, pie, { a: 'middle', s: 11, w: 800 }); }
  pasos('complementarios', function () { return [
    { vis: hoja(par('#FB8C00', '#E53935', 20, 'rojo sobre naranja')), txt: 'Un círculo <b>rojo</b> sobre naranja, un color parecido: se distingue poco.' },
    { vis: hoja(par('#FB8C00', '#E53935', 20, 'rojo sobre naranja') + par('#2E7D32', '#E53935', 180, 'rojo sobre verde')), txt: 'El mismo rojo sobre <b>verde</b>, su opuesto en el círculo cromático, se ve mucho más intenso.' },
    { vis: fila([[hoja(par('#1565C0', '#FB8C00', 100, ''), 340, 180), 'azul y naranja'], [hoja(par('#6A1B9A', '#FDD835', 100, ''), 340, 180), 'violeta y amarillo']]), txt: 'Hay otros pares <b>complementarios</b>: azul con naranja y violeta con amarillo.' }]; });
  // armonías: la misma flor pintada de tres maneras
  function flor(fondo, petalo, centro, hojaC) { var s = rc(8, 8, 100, 140, fondo, C.osc, 6), i; s += pa('M58,80 L58,142', null, hojaC, 5) + pa('M58,122 q22,-26 36,-8 q-14,20 -36,8', hojaC);
    for (i = 0; i < 6; i++) { var a = i * Math.PI / 3; s += ci(N.r1(58 + 21 * Math.cos(a)), N.r1(66 + 21 * Math.sin(a)), 15, petalo); } return S(116, 156, s + ci(58, 66, 13, centro)); }
  var ARM = [[function () { return flor('#FFF8E1', '#FB8C00', '#FDD835', '#E64A19'); }, 'análoga'], [function () { return flor('#6A1B9A', '#FDD835', '#7B1FA2', '#C0CA33'); }, 'complementaria'], [function () { return flor('#E3F2FD', '#1E88E5', '#0D47A1', '#64B5F6'); }, 'monocromática']];
  pasos('armonia_flor', function () { var F = function (n) { return fila(ARM.slice(0, n).map(function (a) { return [a[0](), a[1]]; })); }; return [
    { vis: F(1), txt: 'Armonía <b>análoga</b>: colores vecinos del círculo, como amarillo y naranjas. La flor se ve unida.' },
    { vis: F(2), txt: 'Armonía <b>complementaria</b>: colores opuestos, como violeta y amarillo. El contraste es fuerte.' },
    { vis: F(3), txt: 'Armonía <b>monocromática</b>: un solo color con tonos claros y oscuros.' }]; });
  // hoja de pruebas: probar, mirar y cambiar una sola cosa
  function prueba(cols, anchos, marca) { var x = 30, s = tx(170, 30, 'HOJA DE PRUEBAS', { a: 'middle', s: 12, w: 900 }); cols.forEach(function (c, i) { s += rc(x, 55, anchos[i], 90, c, C.osc, 3); x += anchos[i]; }); return hoja(s + (marca ? tx(170, 180, marca, { a: 'middle', s: 12, w: 800 }) : '')); }
  pasos('hoja_pruebas', function () { return [
    { vis: prueba(['#1565C0', '#26A69A', '#E53935'], [93, 93, 94], 'primera prueba: partes iguales'), txt: 'Antes de pintar la obra, se ponen los colores <b>juntos</b> en una hoja aparte.' },
    { vis: prueba(['#1565C0', '#26A69A', '#E53935'], [93, 93, 94], 'el rojo compite con todo'), txt: 'Se mira el conjunto: ¿hay algún color que <b>moleste</b> o tape a los demás?' },
    { vis: prueba(['#1565C0', '#26A69A', '#E53935'], [170, 90, 20], 'cambió solo la cantidad de rojo'), txt: 'Se <b>cambia una sola cosa</b>, en este caso la cantidad de rojo, y se vuelve a mirar.' },
    { vis: prueba(['#1565C0', '#26A69A', '#FFB300'], [170, 90, 20], 'ahora cambió solo ese color'), txt: 'Si todavía no funciona, se prueba <b>otro color</b>. Así se sabe qué cambio produjo la mejora.' }]; });
  // táctil y visual: un ladrillo con relieve y su dibujo plano
  function muro(relieve) { var s = '', r, c; for (r = 0; r < 4; r++) for (c = 0; c < 3; c++) { var x = c * 44 + (r % 2) * 22, y = r * 24; if (relieve) s += rc(x + 4, y + 5, 40, 20, '#5D4037', null, 2); s += rc(x, y, 40, 20, '#BF6B45', C.osc, 2); } return s; }
  function lado(corte) { return pa(corte ? 'M10,40 h30 v-12 h30 v12 h14 v-12 h30 v12 h30' : 'M10,40 L144,40', null, C.osc, 4) + tx(77, 66, corte ? 'de costado: sube y baja' : 'de costado: plano', { a: 'middle', s: 10, w: 800 }); }
  pasos('tactil_visual', function () { var A = g('translate(14 26)', muro(true)) + tx(86, 144, 'pared real', { a: 'middle', s: 12, w: 900 }), B2 = g('translate(186 26)', muro(false)) + tx(258, 144, 'dibujo en papel', { a: 'middle', s: 12, w: 900 }); return [
    { vis: hoja(A), txt: 'En una pared real, los ladrillos <b>sobresalen</b>: al pasar la mano se sienten. Es textura <b>táctil</b>.' },
    { vis: hoja(A + B2), txt: 'En el dibujo se ven ladrillos parecidos, pero la hoja es lisa. Es textura <b>visual</b>.' },
    { vis: hoja(A + B2 + g('translate(10 140)', lado(true)) + g('translate(180 140)', lado(false)), 340, 220), txt: 'Mirando <b>de costado</b> se nota la diferencia: una tiene relieve y la otra solo lo representa.' }]; });
  // textura dibujada sobre figuras
  function figs(n) { var s = '', i, j;
    s += pa('M20,100 C40,55 110,55 130,95 L160,70 L160,135 L130,108 C110,150 40,150 20,100 Z', '#E1F5FE', C.osc, 2) + ci(45, 92, 4, C.osc);
    s += rc(190, 40, 50, 140, '#EFE0D0', C.osc, 4) + pa('M262,170 L275,110 L305,92 L326,130 L318,170 Z', '#ECEFF1', C.osc, 2);
    if (n >= 1) for (j = 0; j < 3; j++) for (i = 0; i < 5; i++) s += pa('M' + (58 + i * 14 + (j % 2) * 7) + ',' + (84 + j * 14) + ' q12,7 0,14', null, '#01579B', 1.8);
    if (n >= 2) for (i = 0; i < 6; i++) s += pa('M' + (196 + i * 8) + ',46 q' + (i % 2 ? 6 : -6) + ',32 0,64 t0,64', null, '#5D4037', 1.8);
    if (n >= 3) for (i = 0; i < 55; i++) s += ci(274 + (i * 17) % 44, 114 + (i * 29) % 52, 1.7, '#455A64');
    return hoja(s); }
  pasos('textura_dibujada', function () { return [
    { vis: figs(0), txt: 'Tres figuras solo con contorno: un pez, un tronco y una piedra se ven igual de <b>lisos</b>.' },
    { vis: figs(1), txt: 'En el pez, repetimos <b>curvas cortas</b> una al lado de otra y aparecen escamas.' },
    { vis: figs(2), txt: 'En el tronco, <b>líneas largas e irregulares</b> sugieren la corteza.' },
    { vis: figs(3), txt: 'En la piedra, muchos <b>puntos</b> dan sensación de superficie granulada.' }]; });
  // reciclado: del descarte a la obra
  var TAP = ['#E53935', '#1E88E5', '#FDD835', '#43A047'];
  function sueltas() { var s = ''; for (var i = 0; i < 12; i++) s += ci(40 + (i * 53) % 120, 55 + (i * 37) % 110, 13, TAP[i % 4], C.osc); return s; }
  function pezTapas() { var s = '', P = [[0, 0], [1, -1], [1, 0], [1, 1], [2, -1], [2, 0], [2, 1], [3, 0], [4, -1], [4, 0], [4, 1]]; P.forEach(function (q, i) { s += ci(195 + q[0] * 27, 105 + q[1] * 29, 13, TAP[i === 0 ? 3 : q[0] % 3], C.osc); }); return s + ci(195, 101, 3, '#fff'); }
  pasos('reciclado', function () { return [
    { vis: hoja(sueltas()), txt: 'Juntamos <b>tapitas</b> usadas, limpias y secas. Antes de tirarlas pueden ser material.' },
    { vis: hoja(sueltas() + [0, 1, 2, 3].map(function (c) { return ci(205 + c * 34, 105, 15, TAP[c], C.osc); }).join('')), txt: 'Las <b>separamos por color</b> y tamaño para ver con qué contamos.' },
    { vis: hoja(pezTapas()), txt: 'Las <b>acomodamos sin pegar</b> hasta que la forma funcione, como este pez.' },
    { vis: hoja(rc(165, 40, 160, 130, '#C8A27A', C.osc, 6) + pezTapas()), txt: 'Recién entonces se <b>pegan</b> sobre un soporte firme, como un cartón.' }]; });
  M.color_emocion = { tipo: 'ejemplo', pasos: true, render: M.color_emocion.render };
  M.temperatura_color = { tipo: 'ejemplo', pasos: true, render: M.temperatura_color.render };
  M.complementarios = { tipo: 'ejemplo', pasos: true, render: M.complementarios.render };
  M.armonia_flor = { tipo: 'ejemplo', pasos: true, render: M.armonia_flor.render };
  M.hoja_pruebas = { tipo: 'ejemplo', pasos: true, render: M.hoja_pruebas.render };
  M.tactil_visual = { tipo: 'ejemplo', pasos: true, render: M.tactil_visual.render };
  M.textura_dibujada = { tipo: 'ejemplo', pasos: true, render: M.textura_dibujada.render };
  M.reciclado = { tipo: 'ejemplo', pasos: true, render: M.reciclado.render };
  // intención: el mismo cartel de biblioteca, de un color que contradice el mensaje a uno que lo acompaña
  function cartel(f, l, pie) { return hoja(rc(70, 18, 200, 140, f, C.osc, 10) + pa('M120,70 Q145,56 170,70 Q195,56 220,70 L220,112 Q195,98 170,112 Q145,98 120,112 Z', '#FFFFFF', C.osc, 2) + pa('M170,70 L170,112', null, C.osc, 2) + tx(170, 143, 'BIBLIOTECA', { a: 'middle', s: 17, w: 900, c: l }) + tx(170, 188, pie, { a: 'middle', s: 12, w: 800 })); }
  pasos('intencion_cartel', function () { return [
    { vis: cartel('#ECEFF1', '#263238', 'mensaje: «vení a leer tranquilo»'), txt: 'Primero se escribe el <b>mensaje</b>: este cartel tiene que invitar a leer con calma. Todavía no tiene color.' },
    { vis: cartel('#E53935', '#FFF176', 'prueba 1: rojo y amarillo'), txt: 'Probamos rojo y amarillo intensos. Llaman la atención, pero <b>contradicen</b> la calma que buscamos.' },
    { vis: cartel('#B2DFDB', '#0D47A1', 'prueba 2: verde suave y azul'), txt: 'Un verde suave con letras azules <b>acompaña</b> mejor el mensaje y se sigue leyendo.' },
    { vis: cartel('#B2DFDB', '#0D47A1', '¿qué le transmite a otra persona?'), txt: 'Por último se le muestra a otra persona para <b>comprobar</b> si entiende lo que quisimos decir.' }]; });
  M.intencion_cartel = { tipo: 'ejemplo', pasos: true, render: M.intencion_cartel.render };
  // ===== Arte I, misiones 5 y 6: un dibujo distinto por ejemplo =====
  function el_(cx, cy, rx, ry, f, s) { return '<ellipse cx="' + cx + '" cy="' + cy + '" rx="' + rx + '" ry="' + ry + '" fill="' + f + '"' + (s ? ' stroke="' + s + '" stroke-width="2"' : '') + '/>'; }
  function rot_(t, y) { return tx(170, y || 196, t, { a: 'middle', s: 12, w: 900 }); }
  function paso_(nombre, L) { pasos(nombre, function () { return L.map(function (q) { return { vis: q[0], txt: q[1] }; }); }); M[nombre] = { tipo: 'ejemplo', pasos: true, render: M[nombre].render }; }
  // ritmo: guirnalda de banderines
  function guirnalda(modo) { var s = pa('M20,55 Q170,105 320,55', null, C.osc, 2), i; var n = modo === 0 ? 1 : 7; for (i = 0; i < n; i++) { var u = (i + .6) / 7.2, x = 20 + 300 * u, y = 55 + 100 * u * (1 - u), k = modo === 2 ? [1.6, .8, 1.1, 1.8, .7, 1.4, .9][i] : 1; s += pa('M' + (x - 13 * k) + ',' + y + ' L' + (x + 13 * k) + ',' + y + ' L' + x + ',' + (y + 42 * k) + ' Z', modo === 2 ? ['#E53935', '#1E88E5', '#FDD835'][i % 3] : '#8E24AA', C.osc, 2); } return s; }
  paso_('ritmo_visual', [[hoja(guirnalda(0) + rot_('un banderín solo')), 'Un solo banderín es una figura quieta: todavía no hay nada que se <b>repita</b>.'], [hoja(guirnalda(1) + rot_('ritmo regular')), 'Si se repite igual y a la misma distancia aparece un <b>ritmo regular</b>: la mirada avanza a paso parejo.'], [hoja(guirnalda(2) + rot_('ritmo variado')), 'Cambiando tamaño y color se arma un <b>ritmo variado</b>: el recorrido tiene acentos y se siente más movido.']]);
  // punto de interés: cardumen
  function pez_(x, y, k, f) { return el_(x, y, 16 * k, 9 * k, f, C.osc) + pa('M' + (x + 15 * k) + ',' + y + ' l' + (12 * k) + ',' + (-8 * k) + ' v' + (16 * k) + ' Z', f, C.osc, 2) + ci(x - 8 * k, y - 2 * k, 2, C.osc); }
  function cardumen(m2) { var s = rc(10, 10, 320, 160, '#E3F2FD', null, 6), i, j; for (j = 0; j < 3; j++) for (i = 0; i < 5; i++) { if (j === 1 && i === 3) continue; s += pez_(48 + i * 60 + (j % 2) * 14, 40 + j * 50, 1, '#90A4AE'); } var f = m2 === 0 ? '#90A4AE' : '#FB8C00', k = m2 === 2 ? 1.8 : 1; return s + pez_(242, 90, k, f) + (m2 === 3 ? ci(242, 90, 38, null, '#D81B60', 3) : ''); }
  paso_('foco_interes', [[hoja(cardumen(0) + rot_('todos iguales')), 'Con quince peces iguales, la mirada va de uno a otro y <b>ninguno manda</b>.'], [hoja(cardumen(1) + rot_('contraste de color')), 'Al pintar uno de naranja, el <b>contraste de color</b> lo separa del resto.'], [hoja(cardumen(2) + rot_('color y tamaño')), 'Si además es más grande, el <b>tamaño</b> refuerza que ahí está lo importante.'], [hoja(cardumen(3) + rot_('punto de interés')), 'Esa zona que atrae primero la mirada es el <b>punto de interés</b>. Conviene que haya uno principal.']]);
  // encuadre: el mismo parque y un marco que elige
  function parque() { return rc(10, 10, 320, 170, '#E1F5FE', null, 4) + rc(10, 130, 320, 50, '#C5E1A5') + rc(48, 85, 10, 50, '#795548') + ci(53, 70, 28, '#66BB6A', C.osc) + ci(180, 90, 9, '#FFCC80', C.osc) + rc(170, 100, 20, 32, '#5C6BC0', C.osc, 4) + pa('M174,132 l-5,20 M186,132 l5,20', null, C.osc, 4) + ln_(198, 108, 232, 50) + pa('M232,26 l18,24 -18,24 -18,-24 Z', '#EF5350', C.osc, 2) + rc(264, 122, 50, 8, '#8D6E63', C.osc) + pa('M270,130 v16 M308,130 v16', null, C.osc, 3); }
  function ln_(a, b, c, d) { return pa('M' + a + ',' + b + ' L' + c + ',' + d, null, C.osc, 1.5); }
  function marco_(x, y, w, h) { return pa('M10,10 H330 V180 H10 Z M' + x + ',' + y + ' v' + h + ' h' + w + ' v' + (-h) + ' Z', 'rgba(35,25,60,.62)', null, 0, ' fill-rule="evenodd"') + rc(x, y, w, h, 'none', '#FFB300', 2); }
  paso_('encuadre_ventana', [[hoja(parque() + rot_('toda la escena')), 'Esta es la escena completa: un árbol, un chico con su barrilete y un banco.'], [hoja(parque() + marco_(140, 20, 130, 150) + rot_('entra el juego')), 'Con este <b>encuadre</b> entran el chico y el barrilete. La imagen habla de un juego.'], [hoja(parque() + marco_(18, 28, 110, 125) + rot_('entra el árbol')), 'Si movemos el recorte, aparece solo el árbol: del barrilete <b>no queda rastro</b>.'], [hoja(parque() + marco_(214, 10, 40, 80) + rot_('un detalle')), 'Un recorte muy chico deja un rombo rojo solo. Fuera de la escena, cuesta saber que es un barrilete.']]);
  // representar un lugar: una cocina paso a paso
  function cocina(n) { var s = pa('M70,40 H270 V130 H70 Z M70,40 L15,12 M270,40 L325,12 M70,130 L15,180 M270,130 L325,180', null, C.osc, 2); if (n >= 1) s += rc(180, 55, 62, 40, '#B3E5FC', C.osc) + ln_(211, 55, 211, 95) + rc(88, 92, 70, 38, '#D7CCC8', C.osc) + ln_(123, 92, 123, 130) + rc(96, 80, 22, 12, '#B0BEC5', C.osc, 3); if (n >= 2) s += pa('M120,142 h100 l20,18 h-140 Z', '#BCAAA4', C.osc, 2) + pa('M105,160 v20 M232,160 v18 M128,146 v22 M214,146 v22', null, C.osc, 4); if (n >= 3) s += ci(150, 148, 7, '#FFF', C.osc) + el_(185, 150, 13, 6, '#FFE082', C.osc) + rc(94, 50, 30, 26, '#FFF', C.osc) + tx(109, 66, 'lista', { a: 'middle', s: 8 }); return s; }
  paso_('lugar_representar', [[hoja(cocina(0), 340, 210), 'Para un <b>interior</b> empezamos por lo que lo encierra: pared del fondo, paredes de los costados y piso.'], [hoja(cocina(1)), 'Sumamos lo que dice <b>qué lugar es</b>: la mesada, la pava y la ventana.'], [hoja(cocina(2)), 'La mesa se dibuja más grande porque está más cerca: así se cuida la <b>escala</b> del lugar.'], [hoja(cocina(3)), 'Una taza, un pan y una lista en la pared cuentan que <b>alguien lo usa</b>. No hace falta dibujar todo.']]);
  // atmósfera: la misma parada de colectivo
  function parada(m2) { var noche = m2 === 1, fiesta = m2 === 2, s = rc(10, 10, 320, 170, noche ? '#1A237E' : fiesta ? '#FFF59D' : '#CFD8DC', null, 4) + rc(10, 145, 320, 35, noche ? '#263238' : '#B0BEC5') + pa('M95,145 V60 H245 V145', null, noche ? '#90A4AE' : C.osc, 4) + rc(88, 52, 164, 12, noche ? '#455A64' : '#78909C', C.osc) + rc(120, 118, 100, 8, '#8D6E63', C.osc); if (noche) s += pa('M285,145 V40 h-18', null, '#B0BEC5', 4) + pa('M267,44 L225,145 H310 Z', 'rgba(255,224,130,.4)') + ci(267, 44, 7, '#FFE082') + ci(50, 40, 12, '#ECEFF1'); if (fiesta) { var i; for (i = 0; i < 26; i++) s += rc(20 + (i * 67) % 295, 18 + (i * 31) % 115, 6, 10, ['#E53935', '#1E88E5', '#8E24AA', '#FB8C00'][i % 4]); [105, 150, 200, 235, 290].forEach(function (x, k) { s += ci(x, 100, 8, '#FFCC80', C.osc) + rc(x - 9, 109, 18, 36, ['#E53935', '#43A047', '#1E88E5', '#8E24AA', '#FB8C00'][k], C.osc, 4); }); } return s; }
  paso_('atmosfera', [[hoja(parada(0) + rot_('de día, vacía')), 'Una parada vacía, con grises parejos: el lugar se siente <b>quieto</b> y común.'], [hoja(parada(1) + rot_('de noche, un farol')), 'La misma parada de noche, con una sola luz: la <b>atmósfera</b> puede sentirse silenciosa o misteriosa.'], [hoja(parada(2) + rot_('muchos colores y gente')), 'Con gente, papelitos y colores fuertes, el mismo lugar transmite <b>movimiento</b>.']]);
  // dos y tres dimensiones: del rectángulo a la caja que gira
  function medida_(a, b, c, d, t, x, y) { return pa('M' + a + ',' + b + ' L' + c + ',' + d, null, '#D81B60', 3) + tx(x, y, t, { a: 'middle', s: 12, w: 900, c: '#D81B60' }); }
  var CAJ = { f: rc(110, 70, 100, 90, '#FFCC80', C.osc), t: pa('M110,70 L150,38 H250 L210,70 Z', '#FFE0B2', C.osc, 2), l: pa('M210,70 L250,38 V128 L210,160 Z', '#FFA726', C.osc, 2) };
  paso_('dos_tres_d', [[hoja(CAJ.f + medida_(110, 174, 210, 174, 'ancho', 160, 190) + medida_(94, 70, 94, 160, 'alto', 68, 118)), 'Un rectángulo en la hoja tiene <b>alto y ancho</b>. Es una figura <b>bidimensional</b>.'], [hoja(CAJ.f + CAJ.t + CAJ.l + medida_(222, 170, 262, 138, 'profundidad', 276, 178)), 'Con dos caras más <b>parece</b> una caja con profundidad, aunque el dibujo sigue siendo plano.'], [hoja(g('translate(-20 0)', CAJ.f + CAJ.t + CAJ.l) + pa('M262,150 q50,-20 14,-70', null, '#D81B60', 3) + pa('M270,86 l6,-8 6,10', null, '#D81B60', 3) + rot_('una caja real se puede rodear')), 'Una caja de verdad es <b>tridimensional</b>: tiene profundidad real y al rodearla se ven otras caras.']]);
  // planta y vista frontal de un mismo cuarto
  function planta_() { return rc(20, 45, 140, 120, '#FFF', C.osc) + rc(28, 55, 45, 80, '#90CAF9', C.osc, 4) + rc(108, 52, 44, 28, '#BCAAA4', C.osc, 3) + ci(130, 100, 11, '#A5D6A7', C.osc) + pa('M95,165 h34', null, '#FFFDF7', 5) + tx(90, 188, 'planta (desde arriba)', { a: 'middle', s: 11, w: 900 }); }
  function frente_() { return rc(185, 45, 140, 120, '#FFF8E1', C.osc) + rc(193, 135, 45, 22, '#90CAF9', C.osc, 3) + pa('M196,157 v8 M235,157 v8', null, C.osc, 3) + rc(272, 118, 44, 8, '#BCAAA4', C.osc) + pa('M276,126 v39 M312,126 v39', null, C.osc, 3) + rc(220, 66, 42, 34, '#B3E5FC', C.osc) + tx(255, 188, 'vista frontal (de frente)', { a: 'middle', s: 11, w: 900 }); }
  paso_('planta_vista', [[hoja(planta_()), 'En la <b>planta</b> miramos el cuarto desde arriba: se ve dónde están la cama, el escritorio, la silla y la puerta.'], [hoja(planta_() + frente_()), 'En la <b>vista frontal</b> miramos una pared de frente: ahora se ven las alturas y la ventana.'], [hoja(planta_() + frente_() + rc(26, 53, 49, 84, 'none', '#D81B60', 3) + rc(190, 132, 51, 36, 'none', '#D81B60', 3) + tx(170, 28, 'la misma cama en las dos', { a: 'middle', s: 12, w: 900, c: '#D81B60' })), 'La cama es la misma en los dos dibujos: uno informa <b>cuánto lugar ocupa</b> y el otro <b>qué altura tiene</b>.']]);
  // tres técnicas de modelado
  function vasija(k) { var s = '', i; if (k === 0) { s = pa('M115,80 Q120,165 170,165 Q220,165 225,80 Q205,70 195,84 Q170,110 145,84 Q135,70 115,80 Z', '#D98E63', C.osc, 2) + el_(170, 82, 30, 9, '#8D4F32') + el_(97, 82, 20, 11, '#FFCC80', C.osc) + el_(243, 82, 20, 11, '#FFCC80', C.osc); } else if (k === 1) { for (i = 0; i < 6; i++) s += rc(112 + (i % 2) * 4, 146 - i * 16, 112, 17, i % 2 ? '#D98E63' : '#C97B4F', C.osc, 8); s += pa('M232,70 q38,-14 52,10 t30,2', null, '#C97B4F', 13); } else { s = rc(30, 110, 88, 58, '#D98E63', C.osc, 3) + pa('M44,122 h60 M44,140 h60', null, '#8D4F32', 1.5, ' stroke-dasharray="5 4"') + pa('M150,168 V95 L195,76 V149 Z', '#C97B4F', C.osc, 2) + pa('M195,149 V76 L290,92 V165 Z', '#D98E63', C.osc, 2) + pa('M150,168 L195,149 L290,165 L246,182 Z', '#B36A40', C.osc, 2); } return s; }
  paso_('tecnicas_masa', [[hoja(vasija(0) + rot_('pellizcado', 28)), '<b>Pellizcado</b>: se hunde el pulgar en una bola y se aprietan las paredes entre los dedos.'], [hoja(vasija(1) + rot_('rollitos', 28)), '<b>Rollitos</b>: se hacen tiras largas, se apilan en vueltas y se unen bien entre sí.'], [hoja(vasija(2) + rot_('placas', 28)), '<b>Placas</b>: se estira la masa, se cortan piezas rectas y se juntan por los bordes.']]);
  // ensamblaje: un robot con envases
  var ROB = { caja: rc(130, 80, 80, 70, '#C8A27A', C.osc, 4), cab: rc(146, 42, 48, 38, '#B0BEC5', C.osc, 8), ojos: ci(160, 60, 8, '#E53935', C.osc) + ci(181, 60, 8, '#1E88E5', C.osc), br: rc(104, 88, 26, 12, '#90CAF9', C.osc, 6) + rc(210, 88, 26, 12, '#90CAF9', C.osc, 6), pie: rc(142, 150, 20, 28, '#A1887F', C.osc, 3) + rc(178, 150, 20, 28, '#A1887F', C.osc, 3), ant: pa('M170,42 q-4,-20 14,-24', null, '#455A64', 3) + ci(185, 18, 5, '#FDD835', C.osc) };
  function sueltos_() { return g('translate(-100 20)', ROB.caja) + g('translate(30 40)', ROB.cab) + g('translate(110 -10)', ROB.ojos) + g('translate(30 80)', ROB.br) + g('translate(-60 -10)', ROB.pie) + g('translate(-90 40)', ROB.ant); }
  paso_('ensamblar_objetos', [[hoja(sueltos_() + rot_('piezas sueltas')), 'Sobre la mesa hay una caja, una lata, dos tapas, tubos y un alambre. Cada uno trae su <b>forma y su color</b>.'], [hoja(ROB.caja + ROB.cab + ROB.pie + rot_('el cuerpo')), 'La caja se vuelve cuerpo, la lata cabeza y dos tubos cortos hacen de piernas.'], [hoja(ROB.caja + ROB.cab + ROB.pie + ROB.br + ROB.ojos + ROB.ant + rot_('un personaje')), 'Con las tapas como ojos y el alambre como antena aparece un personaje: eso es un <b>ensamblaje</b>.']]);
  // formas de unir
  function tabla_(x, y, w, h) { return rc(x, y, w, h, '#D7B98E', C.osc, 3); }
  paso_('unir_piezas', [[hoja(tabla_(70, 105, 200, 26) + tabla_(120, 65, 100, 26) + el_(170, 98, 46, 5, '#FFF59D', C.osc) + rot_('pegar')), '<b>Pegar</b>: una capa fina de adhesivo entre dos superficies. Sirve si apoyan bien una sobre otra.'], [hoja(rc(160, 30, 18, 145, '#A1887F', C.osc, 8) + rc(90, 78, 160, 16, '#C8A27A', C.osc, 8) + pa('M150,66 L190,106 M190,66 L150,106 M150,72 L184,106 M156,66 L190,100', null, '#1565C0', 3) + rot_('atar')), '<b>Atar</b>: hilo, alambre o cuerda dan varias vueltas y sujetan dos partes que se cruzan.'], [hoja(pa('M50,120 H150 V88 H180 V120 H200 V150 H50 Z', '#D7B98E', C.osc, 2) + pa('M190,40 H300 V70 H262 V102 H228 V70 H190 Z', '#C8A27A', C.osc, 2) + pa('M245,112 q-5,26 -50,24', null, '#D81B60', 3) + rot_('encastrar')), '<b>Encastrar</b>: se hacen cortes que calzan, como una ranura donde entra una lengüeta.'], [hoja(tabla_(70, 110, 200, 28) + tabla_(100, 82, 140, 28) + [125, 170, 215].map(function (x) { return rc(x - 3, 62, 6, 56, '#90A4AE', C.osc) + rc(x - 10, 56, 20, 8, '#607D8B', C.osc, 3); }).join('') + rot_('clavar o abrochar: con ayuda adulta')), '<b>Clavar o abrochar</b>: clavos o broches atraviesan las piezas. Se hace <b>con ayuda de una persona adulta</b>.']]);
  // objeto encontrado: una regadera cambia de lugar
  function regadera(x, y) { return g('translate(' + x + ' ' + y + ')', rc(0, 20, 62, 50, '#26A69A', C.osc, 6) + pa('M62,40 L104,12 l8,10 L62,64 Z', '#26A69A', C.osc, 2) + pa('M8,22 C10,-14 52,-14 54,22', null, C.osc, 5)); }
  paso_('objeto_obra', [[hoja(rc(10, 145, 320, 35, '#A5D6A7') + [40, 70, 250, 285].map(function (x) { return pa('M' + x + ',146 v-22', null, '#2E7D32', 3) + ci(x, 120, 8, '#EC407A', C.osc); }).join('') + regadera(115, 76) + rot_('en el jardín')), 'En el jardín, la regadera es una <b>herramienta</b>: la miramos pensando en regar.'], [hoja(rc(10, 10, 320, 170, '#F5F5F5') + regadera(115, 62) + rc(100, 134, 140, 46, '#FFF', C.osc) + rot_('sobre una base, en una sala')), 'En una sala vacía, sobre una base blanca, nos detenemos en su <b>forma</b>, su pico y su asa.'], [hoja(rc(10, 10, 320, 170, '#F5F5F5') + regadera(115, 62) + rc(100, 134, 140, 46, '#FFF', C.osc) + tx(170, 163, '«La que espera la lluvia»', { a: 'middle', s: 10, w: 900 })), 'Al elegirla y presentarla así, el artista la propone como obra: es un <b>objeto encontrado</b>.']]);
  // transformar: tres caminos con un paraguas viejo
  function paraguas_(f) { return pa('M105,92 Q170,20 235,92 q-16,-14 -32,0 q-16,-14 -33,0 q-17,-14 -33,0 q-16,-14 -32,0 Z', f, C.osc, 2) + pa('M170,88 V150 q0,20 -22,14', null, C.osc, 5); }
  paso_('transformar_objeto', [[hoja(paraguas_('#546E7A') + rot_('un paraguas viejo')), 'Partimos de un paraguas viejo. Sabemos para qué se usa y por eso casi no lo miramos.'], [hoja(rc(70, 14, 200, 166, '#FFF', '#8D6E63', 4) + paraguas_('#546E7A') + rot_('descontextualizar')), '<b>Descontextualizar</b>: lo colgamos enmarcado en una pared. Sigue igual, pero cambió su lugar.'], [hoja(paraguas_('#546E7A') + [120, 150, 185, 215].map(function (x, k) { return pa('M' + x + ',92 v' + (28 + k % 2 * 18), null, '#2E7D32', 3) + ci(x, 124 + k % 2 * 18, 9, ['#EC407A', '#FDD835'][k % 2], C.osc); }).join('') + rot_('combinar')), '<b>Combinar</b>: le colgamos flores. La unión de dos cosas produce una idea nueva.'], [hoja(paraguas_('#FFB300') + [[140, 62], [172, 48], [202, 66], [170, 74]].map(function (q) { return ci(q[0], q[1], 7, '#6A1B9A'); }).join('') + rot_('modificar')), '<b>Modificar</b>: lo pintamos. Ahora cambió su propio aspecto.']]);
  // mostrar la obra: una figura, base, luz y título
  function figura_() { return pa('M150,110 q-20,-34 12,-46 q-8,-26 18,-24 q26,2 14,28 q30,16 4,42 Z', '#7E57C2', C.osc, 2); }
  function sala_(n) { var s = rc(10, 10, 320, 170, n >= 2 ? '#37474F' : '#ECEFF1') + rc(10, 160, 320, 20, '#8D6E63'); if (n === 0) { var i; for (i = 0; i < 9; i++) s += rc(30 + i * 32, 118 + (i % 3) * 8, 22, 40 - (i % 3) * 8, ['#90A4AE', '#BCAAA4', '#A5D6A7'][i % 3], C.osc); return s + g('translate(0 50)', figura_()); } if (n >= 2) s += pa('M170,10 L112,112 H228 Z', 'rgba(255,236,150,.45)') + ci(170, 14, 7, '#FFE082'); if (n >= 1) s += rc(132, 112, 76, 50, '#FFF', C.osc) + figura_(); if (n >= 3) s += rc(226, 120, 92, 26, '#FFF', C.osc) + tx(272, 137, '«Descanso»', { a: 'middle', s: 11, w: 900 }); return s; }
  paso_('mostrar_obra', [[hoja(sala_(0)), 'En el piso y entre otras cosas, la figura <b>se pierde</b>: no se sabe qué hay que mirar.'], [hoja(sala_(1)), 'Una <b>base</b> la separa del resto y la acerca a la altura de la mirada.'], [hoja(sala_(2)), 'Una <b>luz</b> dirigida, con el entorno más oscuro, marca el volumen.'], [hoja(sala_(3)), 'El <b>título</b> suma una pista: «Descanso» invita a leer la forma como alguien que reposa.']]);
  // volúmenes básicos
  function volumen_(k) { if (k === 0) return CAJ.f.replace('width="100"', 'width="90"') + pa('M110,70 L140,45 H230 L200,70 Z M200,70 L230,45 V135 L200,160 Z', '#FFE0B2', C.osc, 2); if (k === 1) return pa('M170,35 L100,140 L180,170 Z', '#FFB74D', C.osc, 2) + pa('M170,35 L180,170 L245,132 Z', '#FB8C00', C.osc, 2); if (k === 2) return rc(125, 55, 90, 105, '#4FC3F7') + el_(170, 160, 45, 13, '#4FC3F7', C.osc) + pa('M125,55 V160 M215,55 V160', null, C.osc, 2) + el_(170, 55, 45, 13, '#B3E5FC', C.osc); return el_(170, 155, 52, 15, '#AB47BC', C.osc) + pa('M118,155 L170,35 L222,155 Q170,178 118,155 Z', '#CE93D8', C.osc, 2); }
  paso_('volumenes_basicos', [[hoja(volumen_(0) + rot_('cubo')), 'El <b>cubo</b> tiene seis caras cuadradas iguales. Sirve de base para un dado o una casa.'], [hoja(volumen_(1) + rot_('pirámide')), 'La <b>pirámide</b> tiene una base y caras triangulares que se juntan en una punta.'], [hoja(volumen_(2) + rot_('cilindro')), 'El <b>cilindro</b> tiene dos bases redondas y una superficie curva, como un tubo.'], [hoja(volumen_(3) + rot_('cono')), 'El <b>cono</b> tiene una sola base redonda y termina en punta. Combinando estos volúmenes se arman objetos.']]);
  M.ritmo_visual = { tipo: 'ejemplo', pasos: true, render: M.ritmo_visual.render };
  M.foco_interes = { tipo: 'ejemplo', pasos: true, render: M.foco_interes.render };
  M.encuadre_ventana = { tipo: 'ejemplo', pasos: true, render: M.encuadre_ventana.render };
  M.lugar_representar = { tipo: 'ejemplo', pasos: true, render: M.lugar_representar.render };
  M.atmosfera = { tipo: 'ejemplo', pasos: true, render: M.atmosfera.render };
  M.dos_tres_d = { tipo: 'ejemplo', pasos: true, render: M.dos_tres_d.render };
  M.planta_vista = { tipo: 'ejemplo', pasos: true, render: M.planta_vista.render };
  M.tecnicas_masa = { tipo: 'ejemplo', pasos: true, render: M.tecnicas_masa.render };
  M.ensamblar_objetos = { tipo: 'ejemplo', pasos: true, render: M.ensamblar_objetos.render };
  M.unir_piezas = { tipo: 'ejemplo', pasos: true, render: M.unir_piezas.render };
  M.objeto_obra = { tipo: 'ejemplo', pasos: true, render: M.objeto_obra.render };
  M.transformar_objeto = { tipo: 'ejemplo', pasos: true, render: M.transformar_objeto.render };
  M.mostrar_obra = { tipo: 'ejemplo', pasos: true, render: M.mostrar_obra.render };
  M.volumenes_basicos = { tipo: 'ejemplo', pasos: true, render: M.volumenes_basicos.render };
  // el pez del río: la idea se arma con envases que suelen tirarse
  function envases(P) { return P.map(function (q, i) { return g('translate(' + q[0] + ' ' + q[1] + ') rotate(' + q[2] + ')', i % 2 ? rc(-11, -20, 22, 42, '#81D4FA', C.osc, 7) + rc(-6, -29, 12, 9, '#1E88E5', C.osc, 2) : rc(-18, -13, 36, 26, '#EF9A9A', C.osc, 3) + pa('M-18,-4 h36', null, '#fff', 3)); }).join(''); }
  var RIO = pa('M10,150 q40,-16 80,0 t80,0 t80,0 t80,0 V180 H10 Z', '#B3E5FC');
  var PEZ = pa('M75,100 Q150,35 235,100 Q150,165 75,100 Z M235,100 L295,60 V140 Z', 'none', '#37474F', 4) + ci(105, 92, 7, '#37474F');
  paso_('mensaje_pez', [[hoja(RIO + envases([[60, 158, 70], [165, 166, 100], [280, 156, 40]]) + tx(170, 40, '¿qué quiero contar?', { a: 'middle', s: 14, w: 900 })), 'La idea es hablar de la <b>basura que llega al río</b>. Antes de juntar materiales, tenemos un tema.'], [hoja(envases([[60, 70, -15], [120, 110, 20], [180, 65, 5], [240, 115, -30], [290, 70, 15], [180, 140, 80]]) + rot_('envases limpios')), 'Juntamos <b>envases limpios</b> que suelen tirarse. Cada uno ya trae una historia de consumo.'], [hoja(PEZ + envases([[130, 95, -20], [160, 78, 70], [165, 120, 25], [198, 98, -5], [135, 122, 90], [200, 125, -45], [262, 100, 10]]) + rot_('un pez que los deja ver')), 'Armamos un pez que <b>deja ver los envases</b> adentro: la forma y el material dicen algo juntos.'], [hoja(g('translate(-55 12) scale(.9)', PEZ + envases([[130, 95, -20], [165, 120, 25], [198, 98, -5]])) + rc(205, 24, 112, 50, '#FFF', C.osc, 14) + pa('M232,74 l-8,20 28,-20', '#FFF', C.osc, 2) + tx(261, 46, '«¿Se comió', { a: 'middle', s: 11, w: 800 }) + tx(261, 62, 'la basura?»', { a: 'middle', s: 11, w: 800 })), 'Al mostrarlo <b>escuchamos qué entiende</b> otra persona. Así probamos si el mensaje llega.']]);
  // portalápices: del trazo al cuerpo armado
  function franja(n) { var s = rc(45, 60, 240, 90, '#E6C79C', n >= 1 ? C.osc : '#B0A08A', 2) + rc(285, 60, 22, 90, '#D7B38A', n >= 1 ? C.osc : '#B0A08A', 2); [105, 165, 225, 285].forEach(function (x) { s += pa('M' + x + ',60 V150', null, n >= 2 ? '#D81B60' : '#6D4C41', n >= 2 ? 3 : 1.5, ' stroke-dasharray="6 5"'); }); return s + tx(296, 109, 'S', { a: 'middle', s: 12, w: 900 }); }
  paso_('armar_portalapices', [[hoja(franja(0) + rot_('trazar con regla')), 'Primero se <b>traza</b> en el cartón plano: cuatro caras iguales y una solapa, marcada con una S.'], [hoja(franja(1) + tx(46, 52, '✂️', { s: 22 }) + pa('M80,46 H300', null, '#1565C0', 2, ' stroke-dasharray="3 4"') + rot_('cortar por fuera')), 'Se <b>corta solo el contorno</b> de afuera: queda una única pieza.'], [hoja(franja(2) + rot_('marcar los pliegues')), 'Se <b>marcan los pliegues</b> con una regla y algo sin punta, sin atravesar el cartón.'], [hoja(pa('M135,62 H185 V172 H135 Z', '#66BB6A', C.osc, 2) + pa('M185,62 L210,48 V158 L185,172 Z', '#43A047', C.osc, 2) + pa('M135,62 L160,48 H210 L185,62 Z', '#1B5E20', C.osc, 2) + [[148, 90], [170, 118], [152, 146]].map(function (q) { return ci(q[0], q[1], 7, '#FFF59D'); }).join('') + pa('M150,56 L132,14', null, '#E53935', 6) + pa('M166,56 L165,10', null, '#1E88E5', 6) + pa('M180,56 L196,18', null, '#FB8C00', 6) + pa('M194,52 L222,22', null, '#8E24AA', 6) + rot_('pegar la solapa')), 'Se pone poco adhesivo en la solapa, se <b>pega</b> y se sostiene un momento. Con una base, ya guarda lápices.']]);
  M.mensaje_pez = { tipo: 'ejemplo', pasos: true, render: M.mensaje_pez.render };
  M.armar_portalapices = { tipo: 'ejemplo', pasos: true, render: M.armar_portalapices.render };
})();
