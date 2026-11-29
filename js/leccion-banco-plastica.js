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
  ej('tecnicas_mixtas', function (el) { escena(el, sel('t', 'Qué vemos', [['frotage', 'Frotage'], ['collage', 'Collage y ensamblaje'], ['mixta', 'Técnica mixta, por capas']], 'frotage'), function (o) { var t = o.t || 'frotage';
    if (t === 'frotage') return [{ vis: frot(0), txt: '<b>Frotage</b>: se parte de una superficie con relieve, como una hoja de árbol con las nervaduras hacia arriba.' }, { vis: frot(1), txt: 'Se apoya un <b>papel fino</b> encima y se sujeta para que no se mueva.' }, { vis: frot(2), txt: 'Se frota con el lápiz de costado: la <b>textura aparece</b> en el papel.' }];
    if (t === 'collage') return [{ vis: collage(), txt: '<b>Collage</b>: se arma una imagen <b>pegando</b> recortes de papeles, telas o fotos, que se superponen.' }, { vis: collage() + nota('Cuando se unen objetos con volumen (tapas, maderas, cajas), se llama <b>ensamblaje</b>.'), txt: 'El collage suele ser plano; el <b>ensamblaje</b> sale hacia el espacio.' }];
    var V = ['La hoja en blanco: el <b>soporte</b>. Para técnicas con agua conviene un papel grueso.', 'Capa 1: dibujamos con <b>crayón de cera</b>.', 'Capa 2: pasamos <b>acuarela</b>. La cera rechaza el agua y el dibujo sigue visible.', 'Capa 3: con la pintura <b>seca</b>, pegamos recortes.', 'Capa 4: los detalles finos van al final, con <b>tinta o marcador</b>. Mezclar varias técnicas es <b>técnica mixta</b>.'];
    return V.map(function (v, k) { return { vis: mixta(k), txt: v }; }); }); });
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
})();
