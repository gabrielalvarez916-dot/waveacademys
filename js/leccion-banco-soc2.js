/* BANCO DE LA LECCIÓN INTERACTIVA · SOCIALES (parte 2): Geografía física, mapas históricos, comparación de períodos, Filosofía y Constitución.
   Mismo banco que js/leccion-banco*.js (SOLO lección). Cada ejemplo tiene un dibujo propio y es PASO A PASO; cada uno con su práctica (_x).
   Los datos de clima son valores aproximados de promedios, para aprender a leer el gráfico. */
(function () {
  'use strict';
  var B = window.WaveLeccionBanco; if (!B || !B._h || !B._h.nat) return;
  var H = B._h, M = B.motores, N = H.nat, R = H.R, pick = H.pick, mezclar = H.mezclar, fmt = H.fmt;
  var escena = H.escena, respuesta = H.respuesta, cajas = H.cajas, C = N.C, S = N.S, tx = N.tx, txw = N.txw, ln = N.ln, fl = N.fl, ci = N.ci, rc = N.rc, em = N.em, sel = N.sel, otro = N.otro, elegir = N.elegir, ordenar = N.ordenar, tocar = N.tocar, rot = N.rot, nota = N.nota;
  function card(t, cls) { return '<p class="nat-card ' + (cls || '') + '">' + t + '</p>'; }

  // =====================================================================================
  // 1) RELIEVE: curvas de nivel y perfil topográfico
  // =====================================================================================
  var FORMAS = { cerro: { nom: 'Un cerro', h: function (x) { return 520 * Math.exp(-Math.pow((x - 0.5) / 0.2, 2)); }, cs: [[0.5, 0.5, 1]] },
    dos: { nom: 'Dos cerros y un valle', h: function (x) { return 480 * Math.exp(-Math.pow((x - 0.28) / 0.13, 2)) + 360 * Math.exp(-Math.pow((x - 0.74) / 0.11, 2)); }, cs: [[0.28, 0.5, 1], [0.74, 0.5, 0.75]] },
    asim: { nom: 'Ladera suave y ladera abrupta', h: function (x) { return x < 0.66 ? 500 * Math.pow(x / 0.66, 1.6) : 500 * Math.exp(-Math.pow((x - 0.66) / 0.09, 2)); }, cs: [[0.66, 0.5, 1]] } };
  function curvas(f, conCorte, puntos) { var s = rc(10, 10, 300, 200, '#F1F8E9', C.gris, 8), cols = ['#DCEDC8', '#C5E1A5', '#AED581', '#9CCC65', '#8BC34A'];
    for (var lv = 1; lv <= 5; lv++) { var alt = lv * 100, xs = []; for (var i = 0; i <= 300; i++) { var x = i / 300; if (f.h(x) >= alt) xs.push(x); }
      if (!xs.length) continue; var tramos = [], ini = xs[0], prev = xs[0]; xs.forEach(function (x) { if (x - prev > 0.01) { tramos.push([ini, prev]); ini = x; } prev = x; }); tramos.push([ini, prev]);
      tramos.forEach(function (t) { var cx = 10 + (t[0] + t[1]) / 2 * 300, rx = Math.max(4, (t[1] - t[0]) / 2 * 300); s += '<ellipse cx="' + N.r1(cx) + '" cy="110" rx="' + N.r1(rx) + '" ry="' + N.r1(Math.min(88, rx * 0.75)) + '" fill="' + cols[lv - 1] + '" stroke="#5D4037" stroke-width="1.4"/>' + tx(cx + rx * 0.72, 110 + Math.min(88, rx * 0.75) * 0.72 + 3, alt, { a: 'middle', s: 8.5, w: 800, c: '#5D4037' }); }); }
    if (conCorte) s += ln(10, 110, 310, 110, C.coral, 2.5, ' stroke-dasharray="6 4"') + tx(16, 104, 'A', { s: 13, w: 900, c: C.coral }) + tx(302, 104, 'B', { s: 13, w: 900, c: C.coral });
    (puntos || []).forEach(function (p) { s += ci(10 + p[0] * 300, 110, 3.5, C.coral); });
    return s; }
  function cortes(f) { var P = [], ant = 0; for (var i = 1; i <= 300; i++) { var x = i / 300, h = f.h(x), lv = Math.floor(h / 100), lv0 = Math.floor(f.h((i - 1) / 300) / 100); if (lv !== lv0) P.push([x, Math.max(lv, lv0) * 100]); } return P; }
  function perfil(f, hasta) { var s = rc(330, 10, 140, 200, '#fff', C.gris, 8) + ln(345, 190, 460, 190, C.osc, 1.5) + ln(345, 190, 345, 25, C.osc, 1.5); for (var k = 1; k <= 5; k++) { var y = 190 - k * 30; s += ln(342, y, 460, y, '#E0E0E0', 1) + tx(340, y + 3, k * 100, { a: 'end', s: 7.5 }); }
    var d = ''; for (var i = 0; i <= 100 * hasta; i++) { var x = i / 100; d += (i ? 'L' : 'M') + N.r1(345 + x * 115) + ',' + N.r1(190 - f.h(x) * 0.3); } if (hasta > 0) s += '<path d="' + d + '" fill="none" stroke="#6D4C41" stroke-width="2.5"/>';
    return s + tx(400, 205, 'perfil A → B', { a: 'middle', s: 9, w: 800 }) + tx(334, 20, 'm', { s: 8 }); }
  M.relieve = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var ks = Object.keys(FORMAS);
    escena(el, sel('f', 'Relieve', ks.map(function (k) { return [k, FORMAS[k].nom]; }), p.forma && FORMAS[p.forma] ? p.forma : 'cerro'), function (o) { var f = FORMAS[o.f] || FORMAS.cerro, pc = cortes(f), max = Math.round(Math.max.apply(null, Array.apply(null, Array(301)).map(function (_, i) { return f.h(i / 300); })));
      return [{ vis: S(480, 220, curvas(f) + perfil(f, 0)), txt: 'Un mapa topográfico muestra el relieve con <b>curvas de nivel</b>: cada línea une puntos de la misma altura. Acá van cada 100 m (la <b>equidistancia</b>).' },
        { vis: S(480, 220, curvas(f, true) + perfil(f, 0)), txt: 'Para ver el relieve "de costado" trazamos una línea de corte de <b>A a B</b>.' },
        { vis: S(480, 220, curvas(f, true, pc) + perfil(f, 0)), txt: 'Marcamos cada lugar donde la línea corta una curva: ' + pc.length + ' cortes, cada uno con su altura.' },
        { vis: S(480, 220, curvas(f, true, pc) + perfil(f, 1)), txt: 'Pasamos esas alturas a un gráfico y las unimos: es el <b>perfil topográfico</b>. Llega a unos ' + (Math.floor(max / 100) * 100) + ' m.' },
        { vis: S(480, 220, curvas(f, true, pc) + perfil(f, 1)), txt: 'Regla de lectura: donde las curvas están <b>juntas</b> la pendiente es fuerte (ladera abrupta); donde están <b>separadas</b>, suave.' }]; });
  } };
  M.relieve_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, ks = Object.keys(FORMAS);
    respuesta(el, api, function () { var f = FORMAS[ks[rot(ks.length, u)]], top = 0; for (var i = 0; i <= 300; i++) top = Math.max(top, Math.floor(f.h(i / 300) / 100) * 100);
      return { cons: 'Las curvas van cada 100 m. ¿Cuál es la <b>curva más alta</b> que corta la línea A–B?', html: S(330, 220, curvas(f, true, cortes(f))), campos: [{ lab: 'Altura:', v: top, un: 'm' }], ayuda: 'Contá las curvas desde afuera hacia adentro: 100, 200, 300…', bien: '¡Bien! ' + top + ' m.' }; }); otro(el);
  } };

  // =====================================================================================
  // 2) CLIMOGRAMA (valores aproximados)
  // =====================================================================================
  var CLI = [['Buenos Aires', [24.5, 23.5, 21.5, 17.5, 14, 11, 10.5, 12, 14, 17, 20, 23], [120, 120, 140, 110, 90, 60, 60, 65, 70, 120, 110, 110], 'templado húmedo', 'S'],
    ['Ushuaia', [9.5, 9, 7.5, 5, 2.5, 0.5, 0, 1.5, 3.5, 6, 7.5, 9], [50, 45, 50, 50, 45, 45, 40, 40, 35, 35, 40, 45], 'frío húmedo', 'S'],
    ['Manaos (Brasil)', [27, 27, 27, 27, 27.5, 27.5, 27.5, 28, 28.5, 28.5, 28, 27.5], [260, 290, 310, 290, 220, 110, 80, 60, 80, 110, 160, 220], 'cálido ecuatorial (selva)', 'S'],
    ['Mendoza', [25, 24, 21, 16, 12, 8, 8, 10, 13, 18, 21, 24], [30, 30, 25, 10, 8, 5, 8, 7, 12, 15, 20, 25], 'árido (seco)', 'S']];
  var MES = ['E', 'F', 'M', 'A', 'M', 'J', 'J', 'A', 'S', 'O', 'N', 'D'];
  function climo(c, paso) { var s = rc(40, 15, 380, 180, '#fff', C.gris, 4), T = c[1], P = c[2];
    for (var k = 0; k <= 5; k++) { var y = 195 - k * 30; s += ln(40, y, 420, y, '#EEE', 1) + tx(36, y + 3, k * 60, { a: 'end', s: 8, c: C.azul }) + tx(424, y + 3, k * 6, { s: 8, c: C.coral }); }
    s += tx(14, 12, 'mm', { s: 8.5, c: C.azul, w: 800 }) + tx(424, 12, '°C', { s: 8.5, c: C.coral, w: 800 });
    MES.forEach(function (m, i) { var x = 50 + i * 30.5; s += tx(x + 10, 208, m, { a: 'middle', s: 9, w: 800 }); if (paso >= 1) s += rc(x + 2, 195 - P[i] / 2, 18, P[i] / 2, '#64B5F6'); });
    if (paso >= 2) { var d = T.map(function (t, i) { return (i ? 'L' : 'M') + (60 + i * 30.5) + ',' + N.r1(195 - t * 5); }).join(' '); s += '<path d="' + d + '" fill="none" stroke="' + C.coral + '" stroke-width="3"/>' + T.map(function (t, i) { return ci(60 + i * 30.5, 195 - t * 5, 3, C.coral); }).join(''); }
    if (paso >= 3) { var mx = T.indexOf(Math.max.apply(null, T)), mn = T.indexOf(Math.min.apply(null, T)); s += tx(60 + mx * 30.5, 188 - T[mx] * 5, 'máx ' + fmt(T[mx]), { a: 'middle', s: 9, w: 900, c: C.coral }) + tx(60 + mn * 30.5, 210 - T[mn] * 5, 'mín ' + fmt(T[mn]), { a: 'middle', s: 9, w: 900, c: C.coral }); }
    return S(460, 215, s); }
  M.climograma = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Lugar', CLI.map(function (c, i) { return [i, c[0]]; }), 0), function (o) { var c = CLI[+(o.c || 0)] || CLI[0], T = c[1], P = c[2], mx = Math.max.apply(null, T), mn = Math.min.apply(null, T), tot = P.reduce(function (a, b) { return a + b; }, 0);
      return [{ vis: climo(c, 0), txt: 'Un <b>climograma</b> resume el clima de un lugar en un año: los meses abajo, las lluvias (mm) a la izquierda y la temperatura (°C) a la derecha.' },
        { vis: climo(c, 1), txt: 'Las <b>barras azules</b> son las precipitaciones de cada mes. En ' + c[0] + ' suman unos <b>' + fmt(tot) + ' mm</b> al año.' },
        { vis: climo(c, 2), txt: 'La <b>línea roja</b> es la temperatura media de cada mes.' },
        { vis: climo(c, 3), txt: 'La <b>amplitud térmica</b> anual es la diferencia entre el mes más cálido y el más frío: ' + fmt(mx) + ' − ' + fmt(mn) + ' = <b>' + fmt(Math.round((mx - mn) * 10) / 10) + ' °C</b>.' },
        { vis: climo(c, 3) + nota('Valores aproximados de promedios.'), txt: 'Con la temperatura y las lluvias reconocemos el tipo de clima: <b>' + c[3] + '</b>. ' + (tot < 300 ? 'Llueve muy poco.' : mx - mn < 3 ? 'Hace calor todo el año y casi no cambia.' : mx < 12 ? 'Es frío todo el año.' : 'Tiene estaciones marcadas y lluvias repartidas.') }]; });
  } };
  M.climograma_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    if (p.modo === 'tipo') { elegir(el, api, function () { var c = CLI[rot(CLI.length, u)]; return { cons: '¿Qué tipo de clima muestra este climograma?', html: climo(c, 3), ops: CLI.map(function (x) { return x[3]; }), ok: c[3], ayuda: 'Mirá cuánto llueve (barras) y si la temperatura cambia mucho o poco.', bien: '¡Bien! Es ' + c[0] + '.' }; }); return; }
    respuesta(el, api, function () { var c = CLI[rot(CLI.length, u)], T = c[1], mx = Math.max.apply(null, T), mn = Math.min.apply(null, T); return { cons: 'Leé el climograma de <b>' + c[0] + '</b>: ¿cuál es la amplitud térmica anual?', html: climo(c, 3), campos: [{ lab: 'Amplitud:', v: Math.round((mx - mn) * 10) / 10, un: '°C', tol: 0.05 }], ayuda: 'Mes más cálido menos mes más frío: ' + fmt(mx) + ' − ' + fmt(mn) + '.', bien: '¡Bien!' }; }); otro(el);
  } };

  // =====================================================================================
  // 3) BIOMAS: paisaje, clima, vegetación y fauna
  // =====================================================================================
  var BIO = [['Selva', '#1B5E20', '#81C784', ['🌴', '🌳', '🌿'], ['🐒', '🦜', '🐆'], 'cálido y muy lluvioso todo el año', 'árboles altísimos en pisos, lianas y muchísimas especies', 'Selva misionera, Amazonia'],
    ['Desierto', '#F9A825', '#FFE082', ['🌵', '🪨'], ['🦎', '🐍', '🦂'], 'muy seco: llueve menos de 250 mm al año', 'cactus y arbustos con espinas que guardan agua', 'Atacama (Chile), Sahara'],
    ['Pastizal', '#7CB342', '#C5E1A5', ['🌾', '🌱'], ['🦌', '🐦', '🐄'], 'templado, con lluvias moderadas', 'pastos y casi sin árboles', 'Llanura pampeana'],
    ['Bosque templado', '#2E7D32', '#A5D6A7', ['🌲', '🌳', '🍄'], ['🦊', '🦉', '🦌'], 'templado o frío, con lluvias y nieve', 'árboles altos como lengas, coihues y pinos', 'Bosque andino patagónico'],
    ['Estepa', '#A1887F', '#D7CCC8', ['🌿', '🪨'], ['🐑', '🦙', '🦅'], 'frío, seco y ventoso', 'arbustos bajos y pastos duros, en matas', 'Meseta patagónica'],
    ['Tundra', '#90A4AE', '#ECEFF1', ['🌱', '🪨'], ['🦌', '🐻‍❄️', '🦊'], 'muy frío, con el suelo congelado gran parte del año', 'musgos, líquenes y plantas muy bajas', 'Norte de Canadá y Siberia']];
  function paisaje(b, n) { var s = rc(0, 0, 460, 200, b[2]) + rc(0, 150, 460, 50, b[1]); if (n >= 1) b[3].forEach(function (e, i) { for (var k = 0; k < 3; k++) s += em(30 + (i * 3 + k) * 47 % 400, 130 + (k % 2) * 16, e, 30); }); if (n >= 2) b[4].forEach(function (e, i) { s += em(90 + i * 130, 172, e, 30); }); return S(460, 200, s); }
  M.biomas = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('b', 'Bioma', BIO.map(function (b, i) { return [i, b[0]]; }), 0), function (o) { var b = BIO[+(o.b || 0)] || BIO[0];
      return [{ vis: paisaje(b, 0), txt: 'Un <b>bioma</b> es una gran región con un clima parecido, y por eso con plantas y animales parecidos. Empecemos por el clima de la <b>' + b[0].toLowerCase() + '</b>: ' + b[5] + '.' },
        { vis: paisaje(b, 1), txt: 'Ese clima decide la <b>vegetación</b>: ' + b[6] + '.' },
        { vis: paisaje(b, 2), txt: 'Y la vegetación decide la <b>fauna</b>: animales adaptados a ese lugar.' },
        { vis: paisaje(b, 2) + card('📍 Ejemplos: ' + b[7]), txt: 'Clima → vegetación → fauna: es una cadena. Si cambia el clima, cambia todo el bioma.' }]; });
  } };
  M.biomas_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var b = BIO[rot(BIO.length, u)]; return { cons: 'Clima: <b>' + b[5] + '</b>. Vegetación: <b>' + b[6] + '</b>. ¿Qué bioma es?', ops: mezclar([b[0]].concat(mezclar(BIO.filter(function (x) { return x !== b; })).slice(0, 2).map(function (x) { return x[0]; }))), ok: b[0], bien: '¡Sí! ' + b[0] + '. Por ejemplo: ' + b[7] + '.' }; });
  } };

  // =====================================================================================
  // 4) CUENCA HIDROGRÁFICA: partes del río y cursos
  // =====================================================================================
  var CUE = [['Naciente', 60, 40, 'donde nace el río, en lo alto (manantial, deshielo o lago)'], ['Afluente', 200, 70, 'un río más chico que desemboca en el principal'], ['Curso superior', 110, 70, 'mucha pendiente: el agua corre rápido y erosiona'], ['Curso medio', 240, 120, 'menos pendiente: el río transporta lo que arrastró'], ['Curso inferior', 360, 150, 'casi plano: el agua va lenta y deposita sedimentos'], ['Desembocadura', 430, 172, 'donde el río termina: en el mar, un lago u otro río'], ['Divisoria de aguas', 250, 22, 'las partes altas que separan una cuenca de otra']];
  function cuenca(marca, tap) { var s = rc(0, 0, 470, 210, '#F1F8E9') + '<path d="M20,30 Q140,5 250,18 T450,40 L460,200 L10,200 Z" fill="#E8F5E9" stroke="#8D6E63" stroke-width="2" stroke-dasharray="7 5"/>' + rc(400, 160, 70, 50, '#90CAF9') + tx(436, 205, 'mar', { a: 'middle', s: 9, w: 800, c: C.azul }) +
      '<path d="M60,40 C100,60 120,80 170,100 S300,140 360,150 S420,168 430,172" fill="none" stroke="#1E88E5" stroke-width="5"/>' + '<path d="M200,30 C210,50 205,60 200,70 S195,90 190,100" fill="none" stroke="#42A5F5" stroke-width="3"/>' + '<path d="M300,60 C310,90 320,120 330,145" fill="none" stroke="#42A5F5" stroke-width="3"/>' + em(60, 26, '⛰️', 22) + em(150, 22, '⛰️', 18);
    CUE.forEach(function (q, k) { if (tap) s += '<g data-t="' + q[0] + '" class="nat-tap">' + ci(q[1], q[2], 12, 'rgba(8,126,131,.15)', C.teal) + tx(q[1], q[2] + 4, k + 1, { a: 'middle', s: 10, w: 900 }) + '</g>'; else if (marca != null && k <= marca) s += ci(q[1], q[2], 5, k === marca ? C.coral : C.teal) + tx(q[1] + (q[1] > 380 ? -8 : 8), q[2] - 8, q[0], { a: q[1] > 380 ? 'end' : 'start', s: 10, w: 900, c: k === marca ? C.coral : C.osc }); });
    return S(470, 210, s); }
  M.cuenca = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [{ vis: cuenca(null), txt: 'Una <b>cuenca hidrográfica</b> es todo el territorio cuyas aguas (lluvia, arroyos, ríos) van a parar a un mismo río principal.' }].concat(CUE.map(function (q, k) { return { vis: cuenca(k), txt: '<b>' + q[0] + '</b>: ' + q[3] + '.' }; })); });
  } };
  M.cuenca_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    tocar(el, api, function () { var q = CUE[rot(CUE.length, u)]; return { cons: 'Tocá el número de: <b>' + q[0] + '</b> (' + q[3] + ').', svg: cuenca(null, true), ok: q[0], bien: '¡Sí! ' + q[0] + '.' }; });
  } };

  // =====================================================================================
  // 5) PLACAS TECTÓNICAS: bordes y lo que producen
  // =====================================================================================
  var PLA = { convergente: ['Convergente', 'las placas chocan: la más pesada (oceánica) se hunde debajo de la otra (subducción)', 'se forman cordilleras y volcanes, y hay sismos', 'La placa de Nazca se hunde bajo la Sudamericana: así se levantó la cordillera de los Andes'], divergente: ['Divergente', 'las placas se separan y sube magma desde abajo', 'se forma corteza nueva: dorsales en el fondo del océano y valles de rift', 'En el medio del océano Atlántico, América y África se separan unos centímetros por año'], transformante: ['Transformante', 'las placas se deslizan de costado, una al lado de la otra', 'no se crea ni se destruye corteza, pero hay sismos fuertes', 'La falla de San Andrés, en California (Estados Unidos)'] };
  function placas(t, paso) { var s = rc(0, 0, 460, 200, '#E3F2FD') + rc(0, 140, 460, 60, '#FF8A65');
    if (t === 'convergente') { s += '<path d="M0,95 L230,95 L300,175 L280,180 L215,110 L0,110 Z" fill="#78909C"/>' + '<path d="M230,90 L460,90 L460,120 L250,120 Z" fill="#A1887F"/>' + rc(0, 80, 230, 15, '#64B5F6'); if (paso >= 1) s += fl(60, 70, 140, 70, C.osc, 4) + fl(420, 70, 340, 70, C.osc, 4); if (paso >= 2) s += '<path d="M250,90 L290,30 L330,90 Z" fill="#8D6E63"/>' + em(290, 26, '🌋', 26) + em(200, 130, '💥', 18); }
    else if (t === 'divergente') { s += rc(0, 95, 210, 25, '#78909C') + rc(250, 95, 210, 25, '#78909C') + rc(0, 80, 460, 15, '#64B5F6'); if (paso >= 1) s += fl(190, 70, 100, 70, C.osc, 4) + fl(270, 70, 360, 70, C.osc, 4); if (paso >= 2) s += '<path d="M210,140 Q230,100 250,140" fill="#FF7043"/>' + '<path d="M215,95 L230,72 L245,95 Z" fill="#6D4C41"/>' + fl(230, 170, 230, 125, '#BF360C', 3); }
    else { s += rc(0, 90, 460, 30, '#A1887F') + ln(230, 70, 230, 140, C.osc, 2, ' stroke-dasharray="6 4"'); if (paso >= 1) s += fl(200, 80, 120, 80, C.osc, 4) + fl(260, 130, 340, 130, C.osc, 4); if (paso >= 2) s += em(230, 105, '💥', 22) + em(300, 70, '🏚️', 22); }
    return S(460, 200, s + tx(10, 194, 'manto (roca caliente)', { s: 9, w: 800, c: '#fff' })); }
  M.placas = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var ks = Object.keys(PLA);
    escena(el, sel('t', 'Borde', ks.map(function (k) { return [k, PLA[k][0]]; }), p.borde && PLA[p.borde] ? p.borde : 'convergente'), function (o) { var k = PLA[o.t] ? o.t : 'convergente', q = PLA[k];
      return [{ vis: placas(k, 0), txt: 'La capa de afuera de la Tierra está partida en <b>placas</b> que flotan sobre el manto y se mueven unos centímetros por año.' }, { vis: placas(k, 1), txt: 'Borde <b>' + q[0].toLowerCase() + '</b>: ' + q[1] + '.' }, { vis: placas(k, 2), txt: 'Resultado: ' + q[2] + '.' }, { vis: placas(k, 2) + card('📍 ' + q[3]), txt: 'Un caso real. Por eso los volcanes y los sismos se concentran en los bordes de las placas.' }]; });
  } };
  M.placas_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, ks = Object.keys(PLA);
    elegir(el, api, function () { var k = ks[rot(ks.length, u)]; return { cons: '¿Qué tipo de borde de placas es?', html: placas(k, 2), ops: ks.map(function (x) { return PLA[x][0]; }), ok: PLA[k][0], ayuda: 'Mirá las flechas: ¿se acercan, se separan o pasan de costado?', bien: '¡Sí! ' + PLA[k][2] + '.' }; });
  } };

  // =====================================================================================
  // 6) MAPA TEMÁTICO (coroplético): datos → rangos → colores → lectura
  // =====================================================================================
  var REG = [[20, 20, 110, 70], [130, 20, 120, 60], [250, 20, 90, 90], [20, 90, 80, 80], [100, 80, 110, 70], [210, 110, 130, 60], [20, 170, 140, 40], [160, 150, 90, 60], [250, 170, 90, 40]];
  var TEMAS = [['Habitantes por km² (densidad)', [45, 120, 380, 15, 90, 250, 8, 60, 30], 'hab/km²', [50, 150]], ['Hogares con agua de red (%)', [72, 88, 97, 40, 81, 93, 35, 66, 58], '%', [60, 85]]];
  var PAL = ['#FFF3E0', '#FFB74D', '#E65100'];
  function clase(v, cortes) { return v < cortes[0] ? 0 : v < cortes[1] ? 1 : 2; }
  function mapaT(t, paso, tap) { var s = ''; REG.forEach(function (r, i) { var v = t[1][i], c = paso >= 2 ? PAL[clase(v, t[3])] : '#ECEFF1';
      s += (tap ? '<g data-t="' + i + '" class="nat-tap">' : '<g>') + rc(r[0], r[1], r[2], r[3], c, '#fff', 4, ' stroke-width="3"') + tx(r[0] + r[2] / 2, r[1] + r[3] / 2 - 2, String.fromCharCode(65 + i), { a: 'middle', s: 11, w: 900 }) + (paso >= 1 || tap ? tx(r[0] + r[2] / 2, r[1] + r[3] / 2 + 12, v, { a: 'middle', s: 10, w: 800 }) : '') + '</g>'; });
    if (paso >= 2) ['menos de ' + t[3][0], t[3][0] + ' a ' + t[3][1], 'más de ' + t[3][1]].forEach(function (l, k) { s += rc(360, 40 + k * 28, 20, 18, PAL[k], C.gris) + tx(386, 53 + k * 28, l, { s: 9.5, w: 700 }); });
    return S(470, 215, s + (paso >= 2 ? tx(360, 30, t[2], { s: 10, w: 900 }) : '')); }
  M.tematico = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('t', 'Dato', TEMAS.map(function (t, i) { return [i, t[0]]; }), 0), function (o) { var t = TEMAS[+(o.t || 0)] || TEMAS[0], mx = t[1].indexOf(Math.max.apply(null, t[1]));
      return [{ vis: mapaT(t, 0), txt: 'Un <b>mapa temático</b> muestra un solo dato sobre un territorio. Acá, un país de ejemplo con 9 regiones (A a I).' }, { vis: mapaT(t, 1), txt: 'Primero, el dato de cada región: <b>' + t[0].toLowerCase() + '</b>.' }, { vis: mapaT(t, 1), txt: 'Armamos <b>3 rangos</b>: menos de ' + t[3][0] + ', de ' + t[3][0] + ' a ' + t[3][1] + ' y más de ' + t[3][1] + ' ' + t[2] + '.' }, { vis: mapaT(t, 2), txt: 'Pintamos cada región según su rango: <b>más oscuro = más</b>. La referencia explica los colores.' }, { vis: mapaT(t, 2), txt: 'Ahora se lee de un vistazo: el valor más alto está en la región <b>' + String.fromCharCode(65 + mx) + '</b> y se ve si los valores altos están juntos o dispersos.' }]; });
  } };
  M.tematico_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var t = TEMAS[rot(TEMAS.length, u)], i = R(0, 8), v = t[1][i], k = clase(v, t[3]), L = ['☐ claro (menos de ' + t[3][0] + ')', '▣ medio (' + t[3][0] + ' a ' + t[3][1] + ')', '■ oscuro (más de ' + t[3][1] + ')'];
      return { cons: 'La región <b>' + String.fromCharCode(65 + i) + '</b> tiene ' + v + ' ' + t[2] + '. ¿Con qué color se pinta?', html: mapaT(t, 1), ops: L, ok: L[k], ayuda: 'Fijate en qué rango cae ' + v + '.', bien: '¡Bien!' }; });
  } };

  // =====================================================================================
  // 7) MAPA HISTÓRICO: territorio que cambia con los años y rutas
  // =====================================================================================
  var INCA = [[1438, -15, -12, 'Pachacútec empieza la expansión desde el Cusco'], [1471, -18, -4, 'Tupac Yupanqui avanza hacia el norte y el sur'], [1493, -35, -1, 'Huayna Cápac llega hasta el actual Ecuador y el centro de Chile'], [1532, -35, 2, 'Máxima extensión: unos 4.000 km de norte a sur. Llegan los españoles']];
  var CRUCE = [['Mendoza', 300, 120, 'enero de 1817: el Ejército de los Andes sale del campamento de El Plumerillo'], ['Paso de Los Patos y Uspallata', 230, 110, 'el ejército cruza la cordillera dividido en columnas, a más de 3.000 m de altura'], ['Chacabuco', 165, 118, 'febrero de 1817: batalla de Chacabuco, triunfo patriota'], ['Santiago de Chile', 150, 140, 'los patriotas entran en Santiago']];
  function sudam(extra) { return '<path d="M200,10 C260,15 330,40 350,80 C360,110 320,140 300,170 C280,200 250,240 235,290 C225,320 210,330 205,300 C195,250 180,200 170,160 C160,120 150,70 165,40 Z" fill="#E8F5E9" stroke="#9dbdb9" stroke-width="2"/>' + '<path d="M178,30 C168,80 172,140 190,200 C200,250 205,285 208,300" fill="none" stroke="#8D6E63" stroke-width="7" stroke-linecap="round" opacity=".55"/>' + (extra || ''); }
  function latY(l) { return 40 - l * 7.4; }
  function andesX(y) { var P = [[20, 180], [80, 170], [140, 175], [200, 190], [250, 201], [310, 209]]; for (var i = 1; i < P.length; i++) if (y <= P[i][0]) { var a = P[i - 1], b2 = P[i], t = (y - a[0]) / (b2[0] - a[0]); return a[1] + (b2[1] - a[1]) * t; } return 209; }
  function franja(l1, l2) { var y1 = latY(l2), y2 = latY(l1), izq = [], der = []; for (var k = 0; k <= 8; k++) { var y = y1 + (y2 - y1) * k / 8, x = andesX(y); izq.push(N.r1(x - 14) + ',' + N.r1(y)); der.unshift(N.r1(x + 22) + ',' + N.r1(y)); } return '<path d="M' + izq.concat(der).join(' L') + ' Z" fill="rgba(194,85,46,.45)" stroke="' + C.coral + '" stroke-width="2"/>'; }
  M.mapa_historico = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    if (p.modo === 'ruta') { escena(el, '', function () { return CRUCE.map(function (q, k) { var s = sudam(); for (var j = 1; j <= k; j++) s += fl(CRUCE[j - 1][1], CRUCE[j - 1][2], CRUCE[j][1], CRUCE[j][2], C.coral, 3); CRUCE.slice(0, k + 1).forEach(function (c, j) { s += ci(c[1], c[2], 5, j === k ? C.coral : C.teal) + tx(c[1] + (c[1] > 200 ? 8 : -8), c[2] - 6, c[0], { a: c[1] > 200 ? 'start' : 'end', s: 10, w: 900 }); });
        return { vis: S(420, 320, s + tx(100, 300, '🗺️ Cruce de los Andes (esquema)', { s: 10, w: 800 })), txt: (k + 1) + '. <b>' + q[0] + '</b>: ' + q[3] + '.' }; }).concat([{ vis: S(420, 320, sudam() + CRUCE.map(function (c, j) { return (j ? fl(CRUCE[j - 1][1], CRUCE[j - 1][2], c[1], c[2], C.coral, 3) : '') + ci(c[1], c[2], 5, C.teal); }).join('')), txt: 'Un mapa histórico con <b>ruta</b> cuenta un proceso en el espacio: de dónde salen, por dónde pasan y a dónde llegan.' }]); }); return; }
    escena(el, '', function () { return INCA.map(function (q, k) { var s = sudam(franja(q[1], q[2])) + ci(andesX(latY(-13.5)) + 4, latY(-13.5), 5, C.osc) + tx(150, latY(-13.5) + 4, 'Cusco', { a: 'end', s: 10, w: 900 });
        INCA.forEach(function (x, j) { s += tx(300, 230 + j * 18, (j <= k ? '■ ' : '□ ') + x[0], { s: 11, w: j === k ? 900 : 600, c: j === k ? C.coral : C.osc }); });
        return { vis: S(420, 320, s + tx(300, 214, 'Imperio inca', { s: 11, w: 900 })), txt: '<b>' + q[0] + '</b>: ' + q[3] + '.' + (k === 0 ? ' Un mapa histórico muestra cómo cambia un territorio con el tiempo.' : '') }; }); });
  } };
  M.mapa_historico_x = { tipo: 'ejercicio', render: function (el, p, api) {
    if (p.modo === 'ruta') { ordenar(el, api, function () { return { cons: 'Ordená la ruta del Cruce de los Andes, desde la salida hasta la llegada.', html: S(420, 320, sudam() + CRUCE.map(function (c) { return ci(c[1], c[2], 5, C.teal); }).join('')), items: CRUCE.map(function (c) { return c[0]; }), bien: '¡Ruta completa!' }; }); return; }
    ordenar(el, api, function () { return { cons: 'Ordená la expansión del Imperio inca, del territorio más chico al más grande.', items: INCA.map(function (q) { return q[0] + ': ' + q[3].split(':')[0].split('.')[0]; }), ayuda: 'Fijate en los años.', bien: '¡Bien! Creció durante casi un siglo.' }; });
  } };

  // =====================================================================================
  // 8) PERÍODOS: comparar dos momentos (cambios y continuidades)
  // =====================================================================================
  var PER = [['Colonia (siglo XVIII)', 'Después de 1810', [['🏛️', 'Gobierno', 'el rey de España y sus funcionarios (virrey)', 'gobiernos elegidos en el territorio (juntas y triunviratos)', 'c'], ['💰', 'Comercio', 'monopolio: solo con España', 'libre comercio con otros países, sobre todo Gran Bretaña', 'c'], ['👥', 'Sociedad', 'grupos con distintos derechos según el origen', 'siguieron las grandes diferencias sociales', 'p'], ['🙏', 'Religión', 'religión católica oficial', 'la religión católica siguió siendo la oficial', 'p'], ['🐄', 'Economía', 'ganadería y producción para el mercado interno', 'la ganadería siguió siendo la actividad principal', 'p']]],
    ['Modelo agroexportador (1880-1930)', 'Industrialización por sustitución (1930-1976)', [['🌾', 'Qué se produce', 'carne y cereales para exportar', 'productos industriales para el mercado interno', 'c'], ['🏛️', 'Rol del Estado', 'interviene poco en la economía', 'el Estado interviene y protege a la industria', 'c'], ['👷', 'Trabajadores', 'peones rurales e inmigrantes', 'crece la clase obrera industrial', 'c'], ['🏙️', 'Dónde vive la gente', 'crecen las ciudades del puerto', 'siguen creciendo las ciudades, por las migraciones internas', 'p'], ['🌎', 'Exportaciones', 'productos agropecuarios', 'los productos agropecuarios siguen siendo lo que más se exporta', 'p']]]];
  function compara(q, n, conMarca) { return '<div class="soc2-per"><div class="soc2-per-h"><b>' + q[0] + '</b><b>' + q[1] + '</b></div>' + q[2].slice(0, n).map(function (a, k) { return '<div class="soc2-per-f' + (k === n - 1 ? ' on' : '') + '"><span>' + a[2] + '</span><i>' + a[0] + '<small>' + a[1] + '</small>' + (conMarca ? '<em class="' + a[4] + '">' + (a[4] === 'c' ? '≠ CAMBIO' : '= CONTINÚA') + '</em>' : '') + '</i><span>' + a[3] + '</span></div>'; }).join('') + '</div>'; }
  M.periodos = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, p.items ? '' : sel('c', 'Comparar', PER.map(function (q, i) { return [i, ['Colonia / después de 1810', 'Agroexportador / industrialización'][i]]; }), 0), function (o) { var q = p.items ? p.items[0] : PER[+(o.c || 0)] || PER[0], P = [{ vis: compara(q, 0), txt: 'Para comparar dos <b>períodos</b> miramos los mismos <b>aspectos</b> en uno y en otro.' }];
      q[2].forEach(function (a, k) { P.push({ vis: compara(q, k + 1, true), txt: '<b>' + a[1] + '</b>: ' + (a[4] === 'c' ? 'hay un <b>cambio</b>.' : 'hay una <b>continuidad</b>: sigue igual o parecido.') }); });
      P.push({ vis: compara(q, q[2].length, true), txt: 'La historia no cambia todo de golpe: siempre hay <b>cambios</b> y <b>continuidades</b> al mismo tiempo.' }); return P; });
  } };
  M.periodos_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    cajas(el, api, function () { var L = p && p.items ? p.items : PER, q = L[rot(L.length, u)]; return { tit: q[0] + ' → ' + q[1] + ': ¿cambio o continuidad?', cajas: ['≠ Cambio', '= Continuidad'], items: q[2].map(function (a, i) { return { v: 'p' + i, t: a[0] + ' ' + a[1] + ': ' + a[3], c: a[4] === 'c' ? 0 : 1 }; }) }; }); otro(el);
  } };

  // =====================================================================================
  // 9) ARGUMENTO: premisas, conclusión e indicadores
  // =====================================================================================
  var ARG = [[['Todos los mamíferos respiran con pulmones', 'La ballena es un mamífero'], 'la ballena respira con pulmones', 'por lo tanto', 'deductivo', 'si las premisas son verdaderas, la conclusión tiene que serlo'],
    [['Los últimos cinco veranos fueron muy calurosos', 'Las temperaturas vienen subiendo cada año'], 'el próximo verano probablemente será caluroso', 'en consecuencia', 'inductivo', 'la conclusión es probable, no segura: se apoya en casos observados'],
    [['La escuela debería tener más árboles', 'porque dan sombra en los recreos', 'y bajan la temperatura del patio'], null, 'porque', 'con conclusión al principio', 'la conclusión puede ir primero y las razones después del "porque"']];
  function argDib(a, paso) { var pr = a[1] ? a[0] : a[0].slice(1), con = a[1] || a[0][0], s = '';
    pr.forEach(function (t, i) { s += rc(10 + i * 230, 10, 215, 56, paso >= 1 ? '#E3F2FD' : '#F5F5F5', C.azul, 10) + txw(118 + i * 230, 40, (paso >= 1 ? 'P' + (i + 1) + ': ' : '') + t, { a: 'middle', s: 10.5, w: 700 }, 34); if (paso >= 3) s += fl(118 + i * 230, 68, 235, 112, C.osc, 2.5); });
    s += rc(60, 114, 350, 50, paso >= 2 ? '#FFE0B2' : '#F5F5F5', C.coral, 10) + txw(235, 143, (paso >= 2 ? 'C: ' : '') + con, { a: 'middle', s: 11, w: 900 }, 48);
    if (paso >= 3) s += tx(330, 96, '«' + a[2] + '»', { a: 'middle', s: 11, w: 900, c: C.lila });
    return S(470, 172, s); }
  M.argumento = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Argumento', ARG.map(function (a, i) { return [i, a[3]]; }), 0), function (o) { var a = ARG[+(o.a || 0)] || ARG[0];
      return [{ vis: argDib(a, 0), txt: 'Un <b>argumento</b> es un conjunto de oraciones donde unas dan razones para aceptar otra.' }, { vis: argDib(a, 1), txt: 'Las razones son las <b>premisas</b> (P). Son el punto de partida.' }, { vis: argDib(a, 2), txt: 'Lo que se quiere demostrar es la <b>conclusión</b> (C).' }, { vis: argDib(a, 3), txt: 'Palabras como «' + a[2] + '» son <b>indicadores</b>: avisan dónde está la conclusión o dónde están las razones.' }, { vis: argDib(a, 3), txt: 'Este argumento es <b>' + a[3] + '</b>: ' + a[4] + '.' }]; });
  } };
  M.argumento_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, L = [['Hoy no hay clases porque es feriado.', 'Hoy no hay clases', ['es feriado']], ['Leer mejora el vocabulario. Por lo tanto, conviene leer todos los días.', 'conviene leer todos los días', ['Leer mejora el vocabulario']], ['El hielo es agua sólida y el agua sólida se derrite por encima de 0 °C; entonces, a 5 °C el hielo se derrite.', 'a 5 °C el hielo se derrite', ['El hielo es agua sólida', 'el agua sólida se derrite por encima de 0 °C']], ['Como el museo es gratis los domingos, vamos el domingo.', 'vamos el domingo', ['el museo es gratis los domingos']]];
    elegir(el, api, function () { var q = L[rot(L.length, u)];
      return { cons: '«' + q[0] + '» ¿Cuál es la <b>conclusión</b>?', ops: mezclar([q[1]].concat(q[2])), ok: q[1], ayuda: 'Buscá lo que se quiere demostrar; los indicadores (porque, por lo tanto, entonces, como) ayudan.', bien: '¡Sí! Eso es lo que se quiere demostrar; lo otro son las premisas.' }; });
  } };

  // =====================================================================================
  // 10) FALACIAS: el truco, el nombre y cómo responder
  // =====================================================================================
  var FAL = [['Ad hominem (contra la persona)', '🎯', '—Hay que cuidar el agua. —¿Y vos qué sabés, si sos un chico?', 'ataca a la persona en vez de discutir lo que dice', '¿Y qué pensás de lo que dije, más allá de quién lo diga?'],
    ['Hombre de paja', '🧍', '—Quiero menos tarea los fines de semana. —O sea que no querés estudiar nunca más.', 'deforma lo que el otro dijo para que sea fácil atacarlo', 'Yo no dije eso: dije menos tarea, no ninguna.'],
    ['Generalización apresurada', '🔍', 'Dos turistas me trataron mal: los turistas son maleducados.', 'saca una regla general de muy pocos casos', '¿Dos casos alcanzan para hablar de todos?'],
    ['Falsa causa', '🔗', 'Usé mis zapatillas rojas y ganamos: las zapatillas traen suerte.', 'cree que una cosa causa otra solo porque pasaron juntas', 'Que pasen juntas no prueba que una cause la otra.'],
    ['Apelación a la mayoría', '👥', 'Todos mis compañeros lo creen, así que tiene que ser verdad.', 'da algo por verdadero porque mucha gente lo cree', 'Que mucha gente lo crea no lo hace verdadero: ¿qué pruebas hay?'],
    ['Falso dilema', '⚖️', 'O estás con nosotros o estás en contra.', 'presenta solo dos opciones cuando hay más', '¿No hay otras opciones posibles?']];
  M.falacias = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('f', 'Falacia', FAL.map(function (f, i) { return [i, f[0]]; }), 0), function (o) { var f = FAL[+(o.f || 0)] || FAL[0], burb = function (n) { return '<div class="soc2-chat">' + f[2].split(/ (?=—)/).map(function (t, i) { return '<p class="' + (i ? 'der' : 'izq') + '">' + t.replace(/^—/, '') + '</p>'; }).join('') + (n >= 1 ? '<span class="soc2-sello">' + f[1] + ' ' + f[0] + '</span>' : '') + '</div>'; };
      return [{ vis: burb(0), txt: 'Una <b>falacia</b> es un razonamiento que parece convincente pero tiene una trampa. Leé este diálogo: ¿convence?' }, { vis: burb(1), txt: 'Es una falacia de <b>' + f[0].toLowerCase() + '</b>.' }, { vis: burb(1) + card('🪤 La trampa: ' + f[3] + '.'), txt: 'La trampa: ' + f[3] + '.' }, { vis: burb(1) + card('💬 «' + f[4] + '»'), txt: 'Cómo responder sin pelear: señalar la trampa y volver a las razones.' }]; });
  } };
  M.falacias_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var f = FAL[rot(FAL.length, u)]; return { cons: '«' + f[2] + '» ¿Qué falacia es?', ops: mezclar([f[0]].concat(mezclar(FAL.filter(function (x) { return x !== f; })).slice(0, 2).map(function (x) { return x[0]; }))), ok: f[0], bien: '¡Sí! ' + f[3] + '.' }; });
  } };

  // =====================================================================================
  // 11) CORRIENTES FILOSÓFICAS: una pregunta, varias respuestas (mesa de debate)
  // =====================================================================================
  var MESA = [['¿Qué hace que una acción sea buena?', [['Aristóteles', 'siglo IV a. C.', 'La que haría una persona virtuosa: buscar el término medio entre dos extremos (ni cobarde ni temerario: valiente).', 'Ética de la virtud'], ['Kant', 'siglo XVIII', 'La que se hace por deber, siguiendo una regla que podría valer para todos.', 'Ética del deber'], ['Mill', 'siglo XIX', 'La que produce la mayor felicidad para la mayor cantidad de personas.', 'Utilitarismo']]],
    ['¿Cómo conocemos la verdad?', [['Platón', 'siglo IV a. C.', 'Con la razón: lo que vemos son sombras de las Ideas verdaderas.', 'Idealismo'], ['Descartes', 'siglo XVII', 'Dudando de todo hasta encontrar algo seguro: «pienso, luego existo».', 'Racionalismo'], ['Hume', 'siglo XVIII', 'Por la experiencia: todo lo que sabemos empieza por los sentidos.', 'Empirismo']]],
    ['¿Por qué las personas viven bajo un gobierno?', [['Hobbes', 'siglo XVII', 'Sin un poder fuerte habría una guerra de todos contra todos; por seguridad, se acepta obedecer.', 'Contractualismo'], ['Locke', 'siglo XVII', 'Para proteger derechos que ya tenemos: vida, libertad y propiedad. Si el gobierno no los cuida, puede ser reemplazado.', 'Liberalismo'], ['Rousseau', 'siglo XVIII', 'Para vivir según la voluntad general: las leyes las decide el pueblo.', 'Soberanía popular']]]];
  function mesa(q, n) { return '<div class="soc2-mesa"><p class="soc2-preg">❓ ' + q[0] + '</p><div class="soc2-sillas">' + q[1].map(function (f, k) { return '<div class="' + (k < n ? (k === n - 1 ? 'on' : 'ya') : '') + '"><i>🧑‍🏫</i><b>' + f[0] + '</b><small>' + f[1] + ' · ' + f[3] + '</small>' + (k < n ? '<p>«' + f[2] + '»</p>' : '') + '</div>'; }).join('') + '</div></div>'; }
  M.corrientes = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('q', 'Pregunta', MESA.map(function (q, i) { return [i, q[0]]; }), 0), function (o) { var q = MESA[+(o.q || 0)] || MESA[0];
      return [{ vis: mesa(q, 0), txt: 'La filosofía empieza con <b>preguntas</b>. Sentamos a tres pensadores de distintas épocas frente a la misma.' }].concat(q[1].map(function (f, k) { return { vis: mesa(q, k + 1), txt: '<b>' + f[0] + '</b> (' + f[1] + ', ' + f[3].toLowerCase() + ') responde: ' + f[2] }; })).concat([{ vis: mesa(q, 3), txt: 'Cada respuesta es una <b>corriente</b> distinta. Comparar respuestas nos ayuda a armar la nuestra, con razones.' }]); });
  } };
  M.corrientes_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, L = []; MESA.forEach(function (q) { q[1].forEach(function (f) { L.push([q, f]); }); });
    elegir(el, api, function () { var x = L[rot(L.length, u)], q = x[0], f = x[1]; return { cons: 'Ante «' + q[0] + '», ¿quién respondió: <b>«' + f[2] + '»</b>?', ops: q[1].map(function (y) { return y[0]; }), ok: f[0], bien: '¡Sí! ' + f[0] + ' (' + f[3].toLowerCase() + ').' }; });
  } };

  // =====================================================================================
  // 12) CONSTITUCIÓN NACIONAL: estructura, derechos y garantías
  // =====================================================================================
  var CN = [['Preámbulo', '📜', 'presenta quiénes la hacen y para qué: unión nacional, justicia, paz interior, defensa común, bienestar general y libertad'], ['Primera parte: declaraciones, derechos y garantías', '🧑‍🤝‍🧑', 'los derechos de todos los habitantes (art. 14: trabajar, peticionar a las autoridades, entrar y salir del país, publicar sus ideas, asociarse, enseñar y aprender) y la igualdad ante la ley (art. 16)'], ['Nuevos derechos y garantías (reforma de 1994)', '🌱', 'derecho a un ambiente sano (art. 41), derechos de consumidores (art. 42) y las acciones de amparo, hábeas corpus y hábeas data (art. 43)'], ['Segunda parte: autoridades de la Nación', '🏛️', 'cómo se organiza el gobierno federal: Poder Legislativo, Ejecutivo y Judicial, y los gobiernos de provincia']];
  var DG = [['Trabajar y ejercer una industria lícita', 0], ['Publicar las ideas por la prensa sin censura previa', 0], ['Enseñar y aprender', 0], ['Vivir en un ambiente sano', 0], ['Hábeas corpus: pedir a un juez que revise si una detención es legal', 1], ['Amparo: pedir a un juez que frene algo que viola un derecho', 1], ['Nadie puede ser penado sin juicio previo (art. 18)', 1], ['Hábeas data: conocer y corregir los datos que tienen sobre uno', 1]];
  function libro(n) { return '<div class="soc2-libro">' + CN.map(function (c, k) { return '<div class="' + (k < n ? (k === n - 1 ? 'on' : 'ya') : '') + '"><i>' + c[1] + '</i><b>' + c[0] + '</b>' + (k === n - 1 ? '<p>' + c[2] + '</p>' : '') + '</div>'; }).join('') + '</div>'; }
  M.constitucion = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    if (p.modo === 'garantias') { escena(el, '', function () { return [{ vis: card('🧑‍🤝‍🧑 <b>DERECHO</b>: lo que podemos hacer o recibir. Ej.: publicar nuestras ideas.') , txt: 'Un <b>derecho</b> es una facultad que la Constitución reconoce a todas las personas.' }, { vis: card('🧑‍🤝‍🧑 <b>DERECHO</b>: publicar nuestras ideas.') + card('🛡️ <b>GARANTÍA</b>: la herramienta para defenderlo si alguien lo viola. Ej.: el amparo.', 'on'), txt: 'Una <b>garantía</b> es la herramienta para proteger un derecho cuando no se respeta: se reclama ante un juez.' }, { vis: card('🛡️ <b>Hábeas corpus</b> → protege la libertad (detenciones ilegales)') + card('🛡️ <b>Amparo</b> → protege cualquier derecho constitucional') + card('🛡️ <b>Hábeas data</b> → protege los datos personales'), txt: 'Las tres garantías del artículo 43. Sin garantías, los derechos quedarían solo en el papel.' }]; }); return; }
    escena(el, '', function () { return [{ vis: libro(0), txt: 'La <b>Constitución Nacional</b> es la ley más importante del país: ninguna otra ley puede contradecirla. La de Argentina es de 1853 y su última reforma, de 1994.' }].concat(CN.map(function (c, k) { return { vis: libro(k + 1), txt: '<b>' + c[0] + '</b>: ' + c[2] + '.' }; })); });
  } };
  M.constitucion_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(DG.filter(function (d) { return !d[1]; })).slice(0, 3).concat(mezclar(DG.filter(function (d) { return d[1]; })).slice(0, 3)); return { tit: '¿Es un derecho o una garantía?', cajas: ['🧑‍🤝‍🧑 Derecho', '🛡️ Garantía'], items: mezclar(it).map(function (d, i) { return { v: 'd' + i, t: d[0], c: d[1] }; }) }; }); otro(el);
  } };

  N.soc2 = { climo: climo, CLI: CLI, placas: placas, PLA: PLA, cuenca: cuenca, CUE: CUE, BIO: BIO, paisaje: paisaje, FAL: FAL, CN: CN, argDib: argDib };
  // =====================================================================================
  // DIBUJOS CON PARTES: el ejemplo las muestra de a una y la práctica pide tocarlas
  // =====================================================================================
  function pol(pts, f, borde, w) { return '<polygon points="' + pts + '" fill="' + f + '" stroke="' + (borde || '#fff') + '" stroke-width="' + (w || 1.5) + '" stroke-linejoin="round"/>'; }
  function conPartes(dibujo, partes, intro, cierre) { // partes: [nombre, explicación, x, y, consigna de práctica]
    function marcas(k, tap) { var s = ''; partes.forEach(function (q, j) { if (q[5] && (tap || j <= k || k < 0)) s += ln(q[2], q[3], q[5], q[6], C.osc, 1.5); if (tap) s += '<g data-t="' + j + '" class="nat-tap">' + ci(q[2], q[3], 12, '#fff', C.osc) + tx(q[2], q[3] + 4, j + 1, { a: 'middle', s: 11, w: 900 }) + '</g>';
      else if (j <= k) { var an = q[0].length * 6.4 + 14, x = Math.max(an / 2 + 3, Math.min(467 - an / 2, q[2])); s += rc(x - an / 2, q[3] - 11, an, 21, j === k ? '#FFF3C4' : '#fff', j === k ? C.coral : C.teal, 8) + tx(x, q[3] + 4, q[0], { a: 'middle', s: 11, w: 900 }); } }); return s; }
    var ej = function (el) { escena(el, '', function () { var P = [{ vis: S(470, 250, dibujo(-1)), txt: intro }];
      partes.forEach(function (q, k) { P.push({ vis: S(470, 250, dibujo(k) + marcas(k)), txt: '<b>' + q[0] + '</b>: ' + q[1] + '.' }); });
      P.push({ vis: S(470, 250, dibujo(-1) + marcas(partes.length)), txt: cierre }); return P; }); };
    var ex = function (el, p, api) { var u = {}; tocar(el, api, function () { var k = rot(partes.length, u);
      return { cons: 'Tocá el número que corresponde: <b>' + partes[k][4] + '</b>.', svg: S(470, 250, dibujo(-1) + marcas(-1, true)), ok: k, ayuda: 'Mirá en qué parte del dibujo ocurre.', bien: '¡Bien! Es ' + partes[k][0] + '.' }; }); };
    return { ej: ej, ex: ex };
  }
  function res(d, k, j) { return '<g opacity="' + (k < 0 || k === j ? 1 : 0.35) + '">' + d + '</g>'; }

  var D_esferas = conPartes(function (k) {
    return res(rc(0, 0, 470, 160, '#D6ECFA') + em(150, 40, '☁️', 34) + em(300, 32, '☁️', 26), k, 2) +
      res(pol('0,250 0,150 70,150 130,70 190,150 260,170 290,250', '#A1887F') + pol('113,93 130,70 148,93 138,90 130,98 122,90', '#fff'), k, 0) +
      res(rc(272, 170, 198, 80, '#64B5F6') + em(430, 222, '🐟', 24), k, 1) +
      res(em(45, 178, '🌳', 34) + em(205, 185, '🌲', 32) + em(240, 215, '🦊', 26) + em(330, 195, '🐋', 30), k, 3); },
    [['Litósfera', 'la capa sólida: rocas, montañas y suelo', 125, 225, 'la capa sólida de rocas y suelo'], ['Hidrósfera', 'toda el agua: mares, ríos, lagos y hielos', 390, 188, 'el conjunto del agua del planeta'], ['Atmósfera', 'la capa de gases que rodea al planeta', 395, 60, 'la capa de gases'], ['Biósfera', 'los seres vivos y los lugares donde viven', 235, 148, 'el conjunto de los seres vivos']],
    'Miremos un paisaje: en él se ven las <b>cuatro esferas</b> de la Tierra.', 'Las cuatro están <b>conectadas</b>: el agua, el aire y el suelo sostienen la vida.');
  M.esferas = { tipo: 'ejemplo', pasos: true, render: D_esferas.ej };
  M.esferas_x = { tipo: 'ejercicio', render: D_esferas.ex };

  var D_territorio = conPartes(function (k) {
    return res(rc(0, 0, 470, 100, '#D6ECFA') + em(250, 38, '✈️', 32), k, 2) +
      res(rc(0, 100, 270, 150, '#BCAAA4') + rc(0, 100, 270, 16, '#8BC34A') + em(60, 90, '🏠', 28) + em(180, 88, '🌳', 30) + em(120, 205, '⛏️', 28), k, 0) +
      res(rc(270, 108, 200, 82, '#64B5F6') + em(380, 108, '🚢', 30), k, 1) + rc(270, 190, 200, 60, '#D7CCC8') + ln(444, 4, 444, 246, C.osc, 2, ' stroke-dasharray="7 5"') + tx(440, 238, 'límite', { a: 'end', s: 10, w: 800 }); },
    [['Terrestre', 'la superficie y también el subsuelo, con sus minerales', 100, 150, 'el suelo y el subsuelo'], ['Marítimo', 'una franja de mar junto a la costa; solo la tienen los Estados con costa', 350, 155, 'la franja de mar junto a la costa'], ['Aéreo', 'el aire que está sobre la tierra y sobre sus aguas', 150, 40, 'el aire por donde pasan los aviones']],
    'Un corte del <b>territorio de un Estado</b>: no es solo el suelo que pisamos.', 'En las tres partes el Estado ejerce su <b>soberanía</b>.');
  M.territorio = { tipo: 'ejemplo', pasos: true, render: D_territorio.ej };
  M.territorio_x = { tipo: 'ejercicio', render: D_territorio.ex };

  var D_zonas_mar = conPartes(function (k) {
    var s = rc(0, 0, 470, 250, '#EAF6FB') + pol('0,250 0,70 55,70 70,100 200,135 245,215 470,235 470,250', '#BCAAA4') + pol('55,100 470,100 470,232 245,212 200,132 70,100', '#90CAF9', '#90CAF9') + em(28, 52, '🏙️', 30) + em(150, 94, '🚢', 22) + em(330, 94, '🎣', 22);
    var T = [[70, 130, '12'], [130, 185, '24'], [70, 385, '200 millas']];
    T.forEach(function (t, j) { var y = [26, 26, 52][j]; s += res(ln(t[0], y, t[1], y, [C.coral, C.lila, C.teal][j], 5) + ln(t[1], y - 6, t[1], 232, [C.coral, C.lila, C.teal][j], 1.5, ' stroke-dasharray="5 4"') + tx(t[1] + 3, y - 8, t[2], { s: 10, w: 900 }), k, j); });
    return s + tx(70, 18, 'costa: 0', { s: 10, w: 800 }) + tx(430, 170, 'alta mar →', { a: 'end', s: 10, w: 800 }) + tx(135, 175, 'fondo del mar', { a: 'middle', s: 9 }); },
    [['Mar territorial', 'hasta 12 millas desde la costa; el Estado ejerce soberanía y los barcos extranjeros pueden pasar pacíficamente', 100, 118, 'la franja de hasta 12 millas'], ['Zona contigua', 'hasta 24 millas; el Estado puede hacer ciertos controles, como los de aduana', 158, 70, 'la franja de controles, de 12 a 24 millas'], ['Zona económica exclusiva', 'hasta 200 millas; el Estado aprovecha los recursos', 285, 148, 'donde se aprovechan recursos hasta las 200 millas'], ['Alta mar', 'más allá de las 200 millas; ningún Estado es su dueño', 428, 130, 'las aguas que no pertenecen a ningún Estado'], ['Plataforma continental', 'la prolongación del continente por debajo del mar, con recursos en su suelo y subsuelo', 120, 210, 'la prolongación del continente bajo el mar']],
    'Vemos el mar <b>de costado</b>, desde la costa hacia adentro. Una milla marina son unos 1852 metros.', 'Cuanto más lejos de la costa, <b>menos derechos</b> tiene el Estado.');
  M.zonas_mar = { tipo: 'ejemplo', pasos: true, render: D_zonas_mar.ej };
  M.zonas_mar_x = { tipo: 'ejercicio', render: D_zonas_mar.ex };

  // Planisferio esquemático
  var CONT = [['América del Norte', '20,40 70,22 140,30 150,55 118,75 108,100 90,108 70,85 45,75'], ['América del Sur', '112,118 140,112 168,135 155,165 135,205 125,215 118,175 105,140'], ['Europa', '215,45 235,28 275,32 272,62 245,70 220,68'], ['África', '212,82 250,78 280,95 290,125 265,150 250,190 235,155 228,125 205,108'], ['Asia', '280,30 350,18 440,35 430,70 395,88 385,115 362,100 345,125 328,92 292,92 275,62'], ['Oceanía', '385,158 425,150 445,172 420,192 388,182']];
  function planisferio(marcado, color) { var s = rc(0, 0, 470, 250, '#CFE8F6') + rc(10, 232, 450, 14, '#fff', C.gris, 6) + tx(235, 243, 'Antártida', { a: 'middle', s: 9, w: 800 });
    CONT.forEach(function (c, j) { s += pol(c[1], marcado && marcado.indexOf(j) >= 0 ? color : '#D9E4C3', '#7A8F6A'); }); return s + tx(466, 12, 'esquema', { a: 'end', s: 9 }); }
  var D_oceanos = conPartes(function () { return planisferio(); },
    [['Pacífico', 'el más extenso; está entre América, Asia y Oceanía', 45, 150, 'el océano de mayor superficie'], ['Atlántico', 'separa América de Europa y África', 185, 100, 'el océano entre América y África'], ['Índico', 'baña África, el sur de Asia y Oceanía', 335, 165, 'el océano que está al sur de Asia'], ['Glacial Ártico', 'rodea la zona del polo norte', 180, 14, 'el océano del polo norte'], ['Glacial Antártico', 'rodea la Antártida', 300, 218, 'el océano que rodea la Antártida']],
    'Un <b>planisferio</b>: lo celeste es agua. Vamos a nombrar los océanos.', 'Las aguas oceánicas están <b>conectadas</b> entre sí.');
  M.oceanos = { tipo: 'ejemplo', pasos: true, render: D_oceanos.ej };
  M.oceanos_x = { tipo: 'ejercicio', render: D_oceanos.ex };

  var BLOQ = [['Mercosur', [[112, 150], 'América del Sur; sus miembros fundadores son Argentina, Brasil, Paraguay y Uruguay', 'reúne a países de América del Sur', ['125,148 163,138 155,165 135,200 128,170']]], ['T-MEC', [[85, 55], 'un acuerdo entre Canadá, Estados Unidos y México', 'reúne a tres países de América del Norte', [CONT[0][1]]]], ['Unión Europea', [[245, 48], 'reúne a países de Europa; muchos usan el euro', 'reúne a países europeos', [CONT[2][1]]]], ['ASEAN', [[372, 126], 'reúne a países del sudeste de Asia', 'es el bloque del sudeste de Asia', ['345,98 362,100 385,115 372,126 345,125', '372,138 405,138 400,148 375,147']]]];
  var D_bloques_mapa = conPartes(function (k) { var s = planisferio(), col = ['#F2A541', '#B39DDB', '#64B5F6', '#EF8A80']; BLOQ.forEach(function (b, j) { s += res(b[1][3].map(function (z) { return pol(z, col[j], '#555'); }).join(''), k, j); }); return s; },
    BLOQ.map(function (b) { return [b[0], b[1][1], b[1][0][0], b[1][0][1], 'el bloque que ' + b[1][2]]; }),
    'Sobre el planisferio vamos a ubicar cuatro <b>bloques regionales</b>. Las zonas pintadas son aproximadas.', 'Cada bloque tiene sus <b>propias reglas</b>; no todos se integran igual.');
  M.bloques_mapa = { tipo: 'ejemplo', pasos: true, render: D_bloques_mapa.ej };
  M.bloques_mapa_x = { tipo: 'ejercicio', render: D_bloques_mapa.ex };

  // Cómo cambia un mapa: antes y después
  function pais(pts, col) { return pol(pts, col, C.osc, 2); }
  function lado(x, d, rot_) { return '<g transform="translate(' + x + ',40)">' + d + '</g>' + tx(x + 80, 28, rot_, { a: 'middle', s: 13, w: 900 }); }
  var CAMB = [['Independencia', pais('10,30 80,10 90,70 20,90', '#EF8A80') + pais('90,90 150,80 160,150 95,160', '#EF8A80') + fl(60, 80, 105, 105, C.osc, 2), pais('10,30 80,10 90,70 20,90', '#EF8A80') + pais('90,90 150,80 160,150 95,160', '#81C784') + em(125, 120, '🚩', 28), 'un territorio que dependía de otro Estado pasa a gobernarse solo', 'Ghana, en 1957'],
    ['Unión', pais('10,30 78,30 70,150 10,140', '#64B5F6') + pais('86,30 150,40 150,145 78,150', '#F2A541'), pais('10,30 82,30 150,40 150,145 74,150 10,140', '#81C784') + em(80, 95, '🤝', 30), 'dos Estados pasan a formar uno solo', 'Alemania, en 1990'],
    ['División', pais('10,30 82,30 150,40 150,145 74,150 10,140', '#B39DDB'), pais('8,30 72,30 64,150 8,140', '#64B5F6') + pais('94,32 156,40 156,145 86,150', '#F2A541') + em(80, 95, '✂️', 26), 'un Estado se separa en varios', 'Checoslovaquia, en 1993'],
    ['Votación', pais('10,30 150,30 150,150 10,150', '#B39DDB') + em(80, 90, '🗳️', 44), pais('10,30 150,30 150,86 10,86', '#B39DDB') + pais('10,96 150,96 150,150 10,150', '#81C784') + em(80, 125, '🚩', 28), 'la población vota y decide separarse', 'Sudán del Sur, en 2011']];
  function dibCamb(c, fase) { return rc(0, 0, 470, 220, '#F5F9F8', C.gris, 8) + lado(25, c[1], 'Antes') + fl(205, 120, 262, 120, C.coral, 5) + (fase ? lado(280, c[2], 'Después') : tx(360, 130, '?', { a: 'middle', s: 40, w: 900, c: C.coral })); }
  M.cambios_mapa = { tipo: 'ejemplo', pasos: true, render: function (el) { escena(el, '', function () { var P = [{ vis: S(470, 220, dibCamb(CAMB[0], 0)), txt: 'Comparamos el mapa <b>antes</b> y <b>después</b> para descubrir qué cambió.' }];
    CAMB.forEach(function (c) { P.push({ vis: S(470, 220, dibCamb(c, 1)), txt: '<b>' + c[0] + '</b>: ' + c[3] + '. Caso: ' + c[4] + '.' }); }); return P; }); } };
  M.cambios_mapa_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}; elegir(el, api, function () { var c = CAMB[rot(CAMB.length, u)]; return { cons: 'Mirá el antes y el después. ¿Qué cambio muestra?', html: S(470, 220, dibCamb(c, 1)), ops: mezclar(CAMB.map(function (x) { return x[0]; })), ok: c[0], bien: '¡Bien! ' + c[0] + '.' }; }); otro(el); } };

  // Subir una montaña: la temperatura baja con la altura
  function monte(base, k) { var s = rc(0, 0, 470, 230, '#D6ECFA') + pol('60,215 235,22 410,215', '#8D9E76') + pol('199,62 235,22 271,62 252,56 235,68 218,56', '#fff') + rc(0, 215, 470, 15, '#7CB342');
    for (var j = 0; j <= 4; j++) { var y = 205 - j * 42, on = k >= j; s += ln(55, y, 415, y, on ? C.coral : '#90A4AE', on && k === j ? 3 : 1, ' stroke-dasharray="5 4"') + tx(8, y + 4, j * 1000 + ' m', { s: 11, w: 800 }) + tx(462, y + 4, on ? (base - 6 * j) + ' °C' : '', { a: 'end', s: 13, w: 900, c: C.coral }); if (on && k === j) s += em(235, y - 4, '🥾', 24); }
    return s; }
  M.altura_temp = { tipo: 'ejemplo', pasos: true, render: function (el) { escena(el, '', function () { var P = [{ vis: S(470, 230, monte(24, -1)), txt: 'Subimos una montaña. Como regla aproximada, el aire se enfría unos <b>6 °C cada 1000 metros</b>.' }];
    [0, 1, 2, 3, 4].forEach(function (j) { P.push({ vis: S(470, 230, monte(24, j)), txt: 'A <b>' + j * 1000 + ' m</b>: ' + (24 - 6 * j) + ' °C' + (j ? ' (6 menos que 1000 m más abajo).' : ', en la base.') }); }); return P; }); } };
  M.altura_temp_x = { tipo: 'ejercicio', render: function (el, p, api) { respuesta(el, api, function () { var base = R(18, 32), j = R(1, 4); return { cons: 'En la base hay <b>' + base + ' °C</b> y la temperatura baja 6 °C cada 1000 m. ¿Cuántos grados habrá a <b>' + j * 1000 + ' m</b>?', html: S(470, 230, monte(base, 0)), campos: [{ lab: 'Temperatura:', v: base - 6 * j, un: '°C' }], ayuda: 'Restá 6 por cada 1000 m.', bien: '¡Bien! ' + (base - 6 * j) + ' °C.' }; }); } };

  // =====================================================================================
  // RECURSOS Y PROBLEMAS AMBIENTALES
  // =====================================================================================
  // Reserva: cuánto queda según lo que se extrae y lo que se repone
  var RES = [['No renovable', 0, 20, 'no se repone: cada extracción la achica y en algún momento se acaba', '🛢️'], ['Renovable usado con cuidado', 15, 15, 'se saca lo mismo que se repone: se mantiene', '🌳'], ['Renovable sobreexplotado', 10, 25, 'se saca más rápido de lo que se repone: también se puede agotar', '🐟']];
  function tanques(c, hasta) { var s = rc(0, 0, 470, 220, '#F5F9F8', C.gris, 8) + tx(14, 20, c[0] + ' ' + c[4], { s: 12, w: 900 }) + tx(456, 20, 'repone ' + c[1] + ' · saca ' + c[2] + ' por período', { a: 'end', s: 10, w: 800 }), v = 100;
    for (var k = 0; k <= 4; k++) { var x = 30 + k * 88; s += rc(x, 45, 60, 140, '#fff', C.osc, 6); if (k <= hasta) s += rc(x + 3, 182 - v * 1.34, 54, v * 1.34, v > 50 ? C.teal : C.coral, null, 3) + tx(x + 30, 202, v, { a: 'middle', s: 12, w: 900 }); s += tx(x + 30, 216, k ? 'período ' + k : 'inicio', { a: 'middle', s: 9 }); v = Math.max(0, Math.min(100, v + c[1] - c[2])); }
    return S(470, 222, s); }
  M.reserva = { tipo: 'ejemplo', pasos: true, render: function (el) { escena(el, sel('c', 'Caso', RES.map(function (c, i) { return [i, c[0]]; }), 0), function (o) { var c = RES[+(o.c || 0)], P = [{ vis: tanques(c, 0), txt: 'Empezamos con una reserva de <b>100 unidades</b>. En cada período se repone y se saca una cantidad.' }];
    for (var k = 1; k <= 4; k++) P.push({ vis: tanques(c, k), txt: 'Período ' + k + ': sumamos ' + c[1] + ' y restamos ' + c[2] + '.' }); P.push({ vis: tanques(c, 4), txt: '<b>' + c[0] + '</b>: ' + c[3] + '. Cambiá el caso para comparar.' }); return P; }); } };
  M.reserva_x = { tipo: 'ejercicio', render: function (el, p, api) { respuesta(el, api, function () { var rep = R(0, 8), saca = rep + R(3, 10), n = R(2, 5), ini = R(10, 20) * 10; return { cons: 'Una reserva tiene <b>' + ini + '</b> unidades. En cada período se reponen <b>' + rep + '</b> y se sacan <b>' + saca + '</b>. ¿Cuántas quedan después de <b>' + n + '</b> períodos?', campos: [{ lab: 'Quedan:', v: ini + n * (rep - saca), un: 'unidades' }], ayuda: 'En cada período cambia lo que se repone menos lo que se saca.', bien: '¡Bien!' }; }); } };

  // Formación de los combustibles fósiles, en capas
  var FOS = [['Vida en el mar', 'hace millones de años, muchísimos organismos pequeños vivían en mares y pantanos'], ['Se depositan', 'al morir, sus restos se acumulan en el fondo'], ['Quedan enterrados', 'capas de sedimentos los cubren cada vez más'], ['Presión y calor', 'durante millones de años, en las profundidades, los restos se transforman'], ['Yacimiento', 'petróleo y gas quedan atrapados en las rocas, y desde un pozo se pueden extraer']];
  function capasFos(k) { var s = rc(0, 0, 470, 230, '#D6ECFA') + rc(0, 50, 470, 70, '#64B5F6');
    if (k === 0) s += em(80, 90, '🦐', 26) + em(190, 78, '🐚', 24) + em(300, 100, '🦠', 22) + em(390, 82, '🐟', 26);
    s += rc(0, 120, 470, 110, '#BCAAA4'); if (k === 1) s += em(90, 132, '🐚', 20) + em(210, 134, '🦐', 20) + em(340, 132, '🐟', 20);
    if (k >= 2) s += rc(0, 120, 470, 30, '#D7CCC8') + rc(0, 150, 470, 28, '#A1887F') + rc(70, 178, 330, 22, k >= 3 ? '#5D4037' : '#8D6E63', null, 10);
    if (k === 3) s += em(120, 218, '🔥', 20) + em(360, 218, '🔥', 20) + fl(235, 110, 235, 170, C.coral, 5) + tx(245, 140, 'presión', { s: 11, w: 900 });
    if (k >= 4) s += rc(150, 166, 170, 12, '#FFE082', null, 6) + tx(235, 193, 'petróleo', { a: 'middle', s: 11, w: 900, c: '#fff' }) + tx(142, 176, 'gas', { a: 'end', s: 10, w: 900 }) + ln(235, 36, 235, 188, C.osc, 4) + em(235, 38, '🏗️', 28);
    return S(470, 230, s + rc(8, 8, 150, 22, '#fff', C.teal, 8) + tx(83, 23, (k + 1) + '. ' + FOS[k][0], { a: 'middle', s: 11, w: 900 })); }
  M.formacion_fosil = { tipo: 'ejemplo', pasos: true, render: function (el) { escena(el, '', function () { return FOS.map(function (f, k) { return { vis: capasFos(k), txt: '<b>' + f[0] + '</b>: ' + f[1] + '.' }; }); }); } };
  M.formacion_fosil_x = { tipo: 'ejercicio', render: function (el, p, api) { ordenar(el, api, function () { return { cons: 'Ordená cómo se formó un yacimiento.', items: FOS.map(function (f) { return f[0]; }), ayuda: 'Primero hubo vida; después quedó enterrada.', bien: '¡Bien ordenado!' }; }); otro(el); } };

  // El agua del planeta: de todo el total a lo que está a mano
  var AGUA = [['Toda el agua', [['Salada', 97.5, '#1565C0'], ['Dulce', 2.5, '#4FC3F7']], 'Si miramos <b>toda el agua</b> del planeta, casi toda es salada.'], ['El agua dulce', [['Hielos', 69, '#B3E5FC'], ['Subterránea', 30, '#8D6E63'], ['Superficie y otras', 1, '#26A69A']], 'Ahora miramos <b>solo la dulce</b>: la mayor parte está congelada o bajo tierra. En ríos y lagos hay muy poca.']];
  function barraAgua(g) { var s = rc(0, 0, 470, 190, '#F5F9F8', C.gris, 8) + tx(235, 26, g[0] + ' = 100 %', { a: 'middle', s: 13, w: 900 }), x = 20;
    g[1].forEach(function (q, j) { var w = Math.max(5, q[1] * 4.3); s += rc(x, 50, w, 60, q[2], C.osc, 2); x += w; s += rc(30, 128 + j * 20, 13, 13, q[2], C.osc, 2) + tx(50, 139 + j * 20, q[0] + ': cerca de ' + String(q[1]).replace('.', ',') + ' %', { s: 12, w: 800 }); }); return S(470, 190, s); }
  M.agua_planeta = { tipo: 'ejemplo', pasos: true, render: function (el) { escena(el, '', function () { return AGUA.map(function (g) { return { vis: barraAgua(g), txt: g[2] }; }).concat([{ vis: barraAgua(AGUA[1]), txt: 'Por eso el agua dulce disponible es <b>escasa</b> y conviene cuidarla. Los valores son aproximados.' }]); }); } };
  M.agua_planeta_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, Q = [[0, '¿Qué parte de <b>toda</b> el agua es la más grande?', 'Salada'], [1, 'Del agua <b>dulce</b>, ¿dónde está la mayor parte?', 'Hielos'], [1, 'Del agua <b>dulce</b>, ¿qué parte es la segunda en tamaño?', 'Subterránea'], [1, 'Del agua <b>dulce</b>, ¿cuál es la porción más chica?', 'Superficie y otras']];
    elegir(el, api, function () { var q = Q[rot(Q.length, u)], g = AGUA[q[0]]; return { cons: q[1], html: barraAgua(g), ops: mezclar(g[1].map(function (x) { return x[0]; })), ok: q[2], bien: '¡Bien! ' + q[2] + '.' }; }); otro(el); } };

  var D_minerales_mapa = conPartes(function () { return planisferio() + em(115, 145, '🟠', 14) + em(126, 172, '⚪', 14) + em(150, 135, '⚫', 14) + em(415, 172, '⚫', 14); },
    [['Cobre', 'se usa en cables; Chile y Perú son grandes productores', 45, 135, 'el mineral de los cables, que se produce mucho en Chile y Perú', 109, 145], ['Litio', 'se usa en baterías; hay grandes reservas en Argentina, Bolivia y Chile', 55, 195, 'el mineral de las baterías', 120, 173], ['Hierro de Brasil', 'con el hierro se fabrica acero', 215, 165, 'el hierro que se produce en América del Sur', 156, 136], ['Hierro de Australia', 'Australia es uno de los mayores productores', 330, 205, 'el hierro que se produce en Oceanía', 409, 175]],
    'Ubicamos algunos <b>minerales importantes</b> en el planisferio. Es un esquema: las marcas son aproximadas.', 'Los minerales <b>no están repartidos parejo</b>: por eso se comercian entre países.');
  M.minerales_mapa = { tipo: 'ejemplo', pasos: true, render: D_minerales_mapa.ej };
  M.minerales_mapa_x = { tipo: 'ejercicio', render: D_minerales_mapa.ex };

  var D_perfil_suelo = conPartes(function (k) { return rc(0, 0, 470, 60, '#D6ECFA') + res(rc(0, 60, 470, 18, '#4E342E') + em(60, 44, '🌱', 30) + em(210, 34, '🌳', 46) + em(400, 46, '🌾', 28), k, 0) + res(rc(0, 78, 470, 48, '#795548') + em(150, 112, '🪱', 22), k, 1) + res(rc(0, 126, 470, 56, '#BCAAA4'), k, 2) + res(rc(0, 182, 470, 68, '#8D8D8D') + em(90, 226, '🪨', 30) + em(390, 220, '🪨', 36), k, 3) + ln(215, 52, 190, 105, '#3E2723', 2) + ln(215, 52, 244, 115, '#3E2723', 2); },
    [['Capa orgánica', 'restos de hojas y seres vivos en descomposición', 355, 69, 'la capa con hojas y restos en descomposición'], ['Capa superior', 'es oscura y rica en nutrientes; allí crecen la mayoría de las raíces', 320, 101, 'la capa fértil donde están la mayoría de las raíces'], ['Subsuelo', 'tiene menos materia orgánica y acumula minerales', 300, 154, 'la capa con menos materia orgánica que acumula minerales'], ['Roca madre', 'la roca que, al romperse muy lentamente, da origen al suelo', 240, 214, 'la roca que da origen al suelo']],
    'Cortamos el terreno para ver el <b>suelo por dentro</b>, en capas.', 'Formar suelo lleva <b>cientos o miles de años</b>, y se puede perder en poco tiempo.');
  M.perfil_suelo = { tipo: 'ejemplo', pasos: true, render: D_perfil_suelo.ej };
  M.perfil_suelo_x = { tipo: 'ejercicio', render: D_perfil_suelo.ex };

  var D_escalas = conPartes(function (k) { return rc(0, 0, 470, 250, '#F5F9F8') + res(ci(235, 125, 118, '#BBDEFB', C.osc) + em(150, 62, '🌍', 28), k, 2) + res(ci(235, 135, 80, '#C5E1A5', C.osc) + em(190, 108, '🏞️', 26), k, 1) + res(ci(235, 150, 40, '#FFE082', C.osc) + em(235, 172, '🏘️', 24), k, 0); },
    [['Local', 'afecta un lugar acotado, como un arroyo contaminado de un barrio', 235, 142, 'un problema de un barrio'], ['Regional', 'afecta un área grande, como una cuenca que cruza provincias o países', 235, 84, 'un problema de una cuenca que comparten varios lugares'], ['Global', 'afecta a todo el planeta, como los gases que se acumulan en la atmósfera', 235, 30, 'un problema de todo el planeta']],
    'Un problema ambiental puede tener distintos <b>alcances</b>. Vamos de lo más chico a lo más grande.', 'Las escalas se <b>conectan</b>: muchas acciones locales influyen en problemas globales.');
  M.escalas = { tipo: 'ejemplo', pasos: true, render: D_escalas.ej };
  M.escalas_x = { tipo: 'ejercicio', render: D_escalas.ex };

  var D_invernadero = conPartes(function (k) { return rc(0, 0, 470, 250, '#102A43') + '<path d="M0,95 Q235,35 470,95 L470,215 L0,215 Z" fill="#B3E5FC" fill-opacity=".85"/>' + rc(0, 205, 470, 45, '#7CB342') + em(42, 36, '☀️', 44) +
      res(fl(70, 52, 150, 196, '#FBC02D', 5), k, 0) + res(fl(185, 200, 225, 130, '#E53935', 5), k, 1) + res(fl(300, 200, 330, 100, '#E53935', 4) + fl(330, 100, 365, 195, '#E53935', 4) + em(292, 92, '🫧', 20) + em(368, 92, '🫧', 20), k, 2) + res(fl(415, 196, 450, 30, '#FF8A65', 4), k, 3); },
    [['Llega la luz', 'la energía del Sol atraviesa la atmósfera y calienta la superficie', 105, 105, 'la energía que llega desde el Sol'], ['La Tierra emite calor', 'la superficie calentada devuelve energía hacia arriba', 175, 165, 'el calor que sale de la superficie'], ['Los gases retienen calor', 'dióxido de carbono, metano y vapor de agua retienen una parte y la devuelven hacia abajo', 335, 128, 'el calor que los gases devuelven hacia la superficie'], ['Una parte se escapa', 'el resto sale al espacio', 410, 40, 'el calor que sale al espacio']],
    'Sigamos el recorrido de la <b>energía</b> entre el Sol, la Tierra y la atmósfera.', 'El efecto es natural y necesario. Con <b>más gases</b>, se retiene más calor.');
  M.invernadero = { tipo: 'ejemplo', pasos: true, render: D_invernadero.ej };
  M.invernadero_x = { tipo: 'ejercicio', render: D_invernadero.ex };

  // Erosión: la misma lluvia sobre una ladera con y sin cubierta
  var ERO = [['Con árboles', 'las hojas frenan las gotas y las raíces sujetan el suelo: se pierde poco', 1], ['Sin cubierta', 'las gotas golpean el suelo desnudo y el agua lo arrastra pendiente abajo', 0]];
  function ladera(con, fase) { var s = rc(0, 0, 470, 220, '#D6ECFA') + em(120, 30, '🌧️', 34) + em(300, 36, '🌧️', 30) + pol('0,70 470,185 470,220 0,220', '#8D6E63');
    if (con) { for (var k = 0; k < 6; k++) s += em(45 + k * 74, 68 + k * 18, '🌳', 32); }
    if (fase >= 1) s += fl(110, 92, 330, 146, con ? '#64B5F6' : '#5D4037', con ? 3 : 8);
    if (fase >= 2) s += pol(con ? '400,176 470,193 470,206 400,188' : '300,152 470,150 470,194', '#5D4037') + tx(462, 214, con ? 'poco suelo arrastrado' : 'mucho suelo arrastrado', { a: 'end', s: 11, w: 900, c: '#fff' });
    return S(470, 220, s); }
  M.erosion = { tipo: 'ejemplo', pasos: true, render: function (el) { escena(el, '', function () { var P = []; ERO.forEach(function (e) { P.push({ vis: ladera(e[2], 0), txt: '<b>' + e[0] + '</b>: empieza a llover sobre la ladera.' }, { vis: ladera(e[2], 1), txt: 'El agua corre pendiente abajo.' }, { vis: ladera(e[2], 2), txt: '<b>' + e[0] + '</b>: ' + e[1] + '.' }); }); return P; }); } };
  M.erosion_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}; elegir(el, api, function () { var e = ERO[rot(2, u)]; return { cons: 'Mirá cuánto suelo se arrastró. ¿Cómo estaba la ladera? (los árboles están ocultos)', html: ladera(e[2], 2).replace(/<text[^>]*>🌳<\/text>/g, '').replace(/(mucho|poco) suelo arrastrado/, ''), ops: mezclar(['Con árboles', 'Sin cubierta']), ok: e[0], bien: '¡Bien! ' + e[0] + ': ' + e[1] + '.' }; }); otro(el); } };

  // =====================================================================================
  // 29/11/2026 · Recursos que muestran justo el concepto de la pantalla (continentes, Estado, cambios en el mapa, frontera, organismos, etc.)
  // =====================================================================================
  var D_continentes = conPartes(function (k) { var s = rc(0, 0, 470, 250, '#CFE8F6') + res(rc(10, 232, 450, 14, k === 6 ? '#F2A541' : '#fff', C.gris, 6), k, 6);
    CONT.forEach(function (c, j) { s += pol(c[1], k === j ? '#F2A541' : '#D9E4C3', '#7A8F6A'); });
    return s + ln(0, 135, 470, 135, C.coral, 1.2, ' stroke-dasharray="6 4"') + tx(6, 130, 'Ecuador', { s: 9, w: 800, c: C.coral }) + tx(466, 12, 'esquema', { a: 'end', s: 9 }); },
    [['América del Norte', 'está al norte del Ecuador, entre el océano Pacífico y el Atlántico', 90, 62, 'América del Norte'], ['América del Sur', 'la mayor parte está al sur del Ecuador', 138, 160, 'América del Sur'], ['Europa', 'está al norte del Ecuador y unida por tierra con Asia', 244, 50, 'Europa'], ['África', 'el Ecuador la atraviesa; está al sur de Europa', 247, 120, 'África'], ['Asia', 'es el continente más extenso', 365, 65, 'Asia'], ['Oceanía', 'reúne a Australia y muchas islas del Pacífico', 413, 172, 'Oceanía'], ['Antártida', 'rodea el polo sur y casi toda está cubierta de hielo', 235, 239, 'la Antártida']],
    'En un <b>planisferio</b> vemos la tierra emergida y el agua. La línea punteada es el <b>Ecuador</b>: separa el norte del sur.', 'Para ubicar un continente miramos si está al norte o al sur y qué tiene <b>alrededor</b>.');
  M.continentes = { tipo: 'ejemplo', pasos: true, render: D_continentes.ej };
  M.continentes_x = { tipo: 'ejercicio', render: D_continentes.ex };

  var D_estado = conPartes(function (k) { return rc(0, 0, 470, 250, '#F5F9F8') +
      pol('0,0 120,0 100,90 130,250 0,250', '#D7CCC8') + pol('360,0 470,0 470,250 340,250 372,130', '#CFD8DC') + tx(50, 24, 'Estado vecino', { a: 'middle', s: 10, w: 800 }) + tx(420, 24, 'Estado vecino', { a: 'middle', s: 10, w: 800 }) +
      res(pol('120,0 360,0 372,130 340,250 130,250 100,90', '#C5E1A5', C.osc, 3), k, 0) + res(em(165, 75, '👨‍👩‍👧', 26) + em(300, 190, '👥', 28) + em(170, 205, '🧑‍🤝‍🧑', 26), k, 1) +
      res(em(235, 112, '🏛️', 40) + tx(235, 132, 'capital', { a: 'middle', s: 10, w: 800 }), k, 2) + res(em(314, 72, '⚖️', 30) + fl(440, 100, 385, 100, C.coral, 4) + ln(378, 80, 378, 122, C.coral, 6), k, 3); },
    [['Territorio', 'el espacio delimitado donde existe el Estado', 235, 232, 'el espacio delimitado del Estado'], ['Población', 'las personas que viven en ese territorio', 168, 48, 'las personas que viven allí'], ['Gobierno propio', 'las autoridades que lo administran, con sede en la capital', 235, 160, 'donde están las autoridades propias'], ['Soberanía', 'decide sus leyes sin depender de otro: un Estado vecino no manda adentro', 318, 100, 'la capacidad de decidir sin que otro mande adentro']],
    'Este <b>mapa político</b> es inventado. Muestra un Estado y sus vecinos. Veamos qué elementos lo forman.', 'Hacen falta los <b>cuatro</b>. Si cambian las autoridades, cambia el gobierno, pero el Estado sigue.');
  M.estado_elementos = { tipo: 'ejemplo', pasos: true, render: D_estado.ej };
  M.estado_elementos_x = { tipo: 'ejercicio', render: D_estado.ex };

  // El mismo lugar en cuatro mapas de distintos años (región inventada)
  function mapaAnio(f) { var s = rc(0, 0, 470, 230, '#CFE8F6') + rc(8, 8, 118, 28, '#fff', C.osc, 8) + tx(67, 27, 'Mapa de ' + [1920, 1960, 1990, 2020][f], { a: 'middle', s: 13, w: 900 });
    function t(x, y, n) { return tx(x, y, n, { a: 'middle', s: 12, w: 900 }); }
    if (f === 0) s += pol('60,55 300,45 420,70 405,200 80,205', '#B39DDB', C.osc, 2) + t(235, 128, 'Imperio Aro') + em(235, 105, '👑', 24);
    else { s += pol('60,55 235,48 225,203 80,205', '#B39DDB', C.osc, 2) + t(145, 128, f === 3 ? 'República de Aro' : 'Imperio Aro') + em(145, 105, f === 3 ? '🗳️' : '👑', 24);
      if (f === 1) s += pol('235,48 300,45 420,70 405,200 225,203', '#81C784', C.osc, 2) + t(325, 128, 'Lumbre') + em(325, 105, '🚩', 24);
      else s += pol('235,48 300,45 420,70 405,200 300,201', '#81C784', C.osc, 2) + pol('235,48 300,201 225,203', '#B39DDB', C.osc, 2) + t(345, 128, 'Lumbre') + em(345, 105, '🚩', 24) + ln(235, 48, 225, 203, C.coral, 2, ' stroke-dasharray="5 4"'); }
    return S(470, 230, s); }
  var ANIOS = ['En <b>1920</b> toda la región es un solo Estado: el Imperio Aro.', 'En <b>1960</b> cambiaron los <b>Estados</b>: una parte se independizó y apareció Lumbre.', 'En <b>1990</b> cambió el <b>límite</b>: Aro se amplió. La línea punteada marca el límite anterior.', 'En <b>2020</b> los límites siguen igual, pero cambió el <b>gobierno</b> de Aro: ahora es una república.'];
  M.mapa_anios = { tipo: 'ejemplo', pasos: true, render: function (el) { escena(el, '', function () { return ANIOS.map(function (t, f) { return { vis: mapaAnio(f), txt: t }; }).concat([{ vis: mapaAnio(3), txt: 'Es la misma región y son cuatro mapas distintos. Por eso conviene mirar <b>de qué año</b> es el mapa. (Los lugares son inventados.)' }]); }); } };
  M.mapa_anios_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, Q = [[1, 'Aparece un Estado nuevo'], [2, 'Se mueve un límite'], [3, 'Cambia la forma de gobierno']]; elegir(el, api, function () { var q = Q[rot(3, u)]; return { cons: 'Compará los dos mapas. ¿Qué cambió?', html: mapaAnio(q[0] - 1) + mapaAnio(q[0]), ops: mezclar(Q.map(function (x) { return x[1]; })), ok: q[1], bien: '¡Bien! ' + q[1] + '.' }; }); otro(el); } };

  var D_limite = conPartes(function (k) { return rc(0, 0, 235, 250, '#E8F1D8') + rc(235, 0, 235, 250, '#FDF0D5') + tx(52, 22, 'Estado A', { a: 'middle', s: 13, w: 900 }) + tx(418, 22, 'Estado B', { a: 'middle', s: 13, w: 900 }) +
      res(rc(130, 34, 210, 210, '#FFD54F', null, 18).replace('<rect', '<rect fill-opacity=".38"'), k, 1) + res('<path d="M235,0 Q215,70 240,125 T232,250" fill="none" stroke="#1565C0" stroke-width="9"/>', k, 0) +
      em(168, 78, '🏘️', 30) + em(305, 78, '🏘️', 30) + res(rc(200, 133, 74, 14, '#8D6E63', C.osc, 3) + em(237, 128, '🛂', 20), k, 2) + res(fl(170, 190, 300, 190, C.coral, 4) + fl(300, 212, 170, 212, C.coral, 4) + em(158, 197, '🛒', 20) + em(318, 218, '💼', 20), k, 3); },
    [['Límite', 'la línea que separa los dos Estados; acá sigue un río', 235, 52, 'la línea que separa los dos Estados'], ['Frontera', 'la zona a los dos lados de esa línea', 164, 118, 'la zona a ambos lados de la línea'], ['Paso fronterizo', 'el punto habilitado para cruzar, con controles', 237, 164, 'el lugar habilitado para cruzar con controles'], ['Vida compartida', 'personas que cruzan para comprar, trabajar o ver a su familia', 235, 232, 'los intercambios cotidianos entre las poblaciones']],
    'Miramos desde arriba el lugar donde se encuentran <b>dos Estados</b>.', 'El <b>límite</b> es una línea; la <b>frontera</b> es una zona donde la gente se relaciona.');
  M.limite_frontera = { tipo: 'ejemplo', pasos: true, render: D_limite.ej };
  M.limite_frontera_x = { tipo: 'ejercicio', render: D_limite.ex };

  // Organismos: a cada asunto, quién actúa y qué hace
  var ORG = [['OMS', '🏥', 'salud', 'Una enfermedad se extiende por varios países.', 'reúne datos y recomienda medidas de salud'], ['UNESCO', '🏺', 'educación y cultura', 'Hay que proteger un sitio histórico muy valioso.', 'coordina la protección del patrimonio'], ['OEA', '🗣️', 'diálogo en América', 'Estados de América necesitan conversar sobre un conflicto.', 'ofrece un espacio para dialogar'], ['ONU', '🕊️', 'paz entre países', 'Una guerra preocupa a países de todo el mundo.', 'reúne a los Estados para buscar la paz']];
  function mesaOrg(c, marca, fin) { var s = rc(0, 0, 470, 230, '#F5F9F8', C.gris, 8) + rc(20, 12, 430, 52, '#FFF3C4', C.coral, 10) + txw(235, 40, c < 0 ? 'Distintos asuntos, distintas instituciones' : 'Situación: ' + ORG[c][3], { a: 'middle', s: 12, w: 900 }, 58);
    ORG.forEach(function (o, j) { var x = 16 + j * 114, on = marca && j === c; s += rc(x, 124, 96, 94, on ? '#D7F0E9' : '#fff', on ? C.teal : C.gris, 10) + em(x + 48, 158, o[1], 28) + tx(x + 48, 181, o[0], { a: 'middle', s: 14, w: 900 }) + txw(x + 48, 200, o[2], { a: 'middle', s: 9.5, w: 700 }, 16); if (on) s += fl(235, 68, x + 48, 118, C.teal, 4); });
    if (fin) s += rc(60, 78, 350, 28, '#fff', C.teal, 8) + tx(235, 97, 'Cada Estado conserva su propio gobierno', { a: 'middle', s: 12, w: 900 });
    return S(470, 230, s); }
  M.organismos = { tipo: 'ejemplo', pasos: true, render: function (el) { escena(el, '', function () { var P = [{ vis: mesaOrg(-1), txt: 'Los Estados crearon <b>instituciones</b> para tratar asuntos que comparten. Cada una tiene su tema.' }]; ORG.forEach(function (o, j) { P.push({ vis: mesaOrg(j, 0), txt: 'Situación: ' + o[3] + ' ¿Quién puede ayudar?' }, { vis: mesaOrg(j, 1), txt: '<b>' + o[0] + '</b> ' + o[4] + '.' }); }); P.push({ vis: mesaOrg(-1, 0, 1), txt: 'Recomiendan y coordinan, pero <b>no son un gobierno del mundo</b>.' }); return P; }); } };
  M.organismos_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}; elegir(el, api, function () { var j = rot(ORG.length, u); return { cons: ORG[j][3] + ' ¿Qué institución se ocupa especialmente?', ops: mezclar(ORG.map(function (o) { return o[0]; })), ok: ORG[j][0], bien: '¡Bien! ' + ORG[j][0] + ' ' + ORG[j][4] + '.' }; }); otro(el); } };

  // Una disputa: dos Estados reclaman el mismo lugar (inventado)
  function disputa(f) { var s = rc(0, 0, 470, 240, '#CFE8F6') + pol('0,20 105,40 120,150 0,180', '#EF9A9A', C.osc, 2) + pol('470,20 365,45 355,160 470,185', '#90CAF9', C.osc, 2) + tx(48, 100, 'Estado A', { a: 'middle', s: 12, w: 900 }) + tx(424, 100, 'Estado B', { a: 'middle', s: 12, w: 900 }) + pol('195,85 260,72 285,115 250,150 200,135', '#FFE082', C.osc, 2) + tx(238, 118, 'Isla', { a: 'middle', s: 13, w: 900 });
    if (f >= 1) s += fl(112, 80, 192, 100, '#C62828', 5) + tx(150, 68, '«Es nuestra»', { a: 'middle', s: 11, w: 900, c: '#C62828' });
    if (f >= 2) s += fl(362, 80, 280, 100, '#1565C0', 5) + tx(325, 68, '«Es nuestra»', { a: 'middle', s: 11, w: 900, c: '#1565C0' });
    if (f === 3) s += rc(110, 178, 250, 48, '#fff', C.teal, 10) + em(135, 210, '🤝', 24) + tx(252, 207, 'Negociación diplomática', { a: 'middle', s: 12, w: 900 });
    if (f === 4) s += rc(110, 178, 250, 48, '#fff', C.teal, 10) + em(135, 210, '⚖️', 24) + tx(252, 200, 'Corte internacional', { a: 'middle', s: 12, w: 900 }) + tx(252, 216, '(si los Estados aceptan acudir)', { a: 'middle', s: 10 });
    return S(470, 240, s); }
  var DIS = ['Hay un lugar entre dos Estados: una <b>isla</b>. (El caso es inventado.)', 'El <b>Estado A</b> sostiene que tiene derecho a ejercer soberanía allí.', 'El <b>Estado B</b> reclama el mismo lugar. Eso es una <b>disputa territorial</b>.', 'Un camino pacífico es <b>negociar</b> por vía diplomática.', 'Otro camino pacífico es la <b>justicia internacional</b>. Una disputa puede seguir abierta muchos años.'];
  M.disputa_territorial = { tipo: 'ejemplo', pasos: true, render: function (el) { escena(el, '', function () { return DIS.map(function (t, f) { return { vis: disputa(f), txt: t }; }); }); } };

  // Factores del clima: latitud, altura y distancia al mar
  function factor(j, k) { var s = rc(0, 0, 470, 220, '#F5F9F8', C.gris, 8) + tx(235, 22, ['Factor 1: latitud', 'Factor 2: altura', 'Factor 3: distancia al mar', 'Factor 4: vientos y corrientes'][j], { a: 'middle', s: 14, w: 900 });
    if (j === 0) { s += em(44, 124, '☀️', 44) + ci(325, 122, 78, '#90CAF9', C.osc) + ln(247, 122, 403, 122, C.coral, 2, ' stroke-dasharray="5 4"') + tx(412, 126, 'Ecuador', { s: 10, w: 800 }) + fl(80, 122, 242, 122, '#F9A825', 7) + fl(80, 62, 282, 58, '#F9A825', 3); if (k) s += rc(150, 134, 92, 24, '#FFE0B2', C.coral, 6) + tx(196, 150, 'más calor', { a: 'middle', s: 11, w: 900 }) + rc(364, 34, 92, 24, '#E3F2FD', C.azul, 6) + tx(410, 50, 'menos calor', { a: 'middle', s: 11, w: 900 }); }
    if (j === 1) { s += pol('90,200 235,45 380,200', '#8D9E76') + pol('207,75 235,45 263,75 235,68', '#fff') + em(120, 198, '🏘️', 24) + em(236, 112, '🏕️', 24); if (k) s += rc(20, 160, 80, 24, '#FFE0B2', C.coral, 6) + tx(60, 176, 'abajo: 20 °C', { a: 'middle', s: 10, w: 900 }) + rc(292, 90, 150, 24, '#E3F2FD', C.azul, 6) + tx(367, 106, '2000 m arriba: 8 °C', { a: 'middle', s: 10, w: 900 }); }
    if (j === 2) { s += rc(0, 150, 150, 70, '#64B5F6') + rc(150, 150, 320, 70, '#C5E1A5') + em(178, 146, '🏖️', 28) + em(420, 146, '🏜️', 28) + em(64, 142, '🌊', 28); if (k) s += rc(104, 70, 160, 40, '#fff', C.azul, 6) + tx(184, 87, 'costa: de 12 a 24 °C', { a: 'middle', s: 11, w: 900 }) + tx(184, 102, 'cambia 12 °C', { a: 'middle', s: 10 }) + rc(300, 70, 160, 40, '#fff', C.coral, 6) + tx(380, 87, 'interior: de 5 a 30 °C', { a: 'middle', s: 11, w: 900 }) + tx(380, 102, 'cambia 25 °C', { a: 'middle', s: 10 }); }
    if (j === 3) { s += rc(0, 150, 200, 70, '#1E88E5') + rc(200, 150, 270, 70, '#D7B98E') + em(300, 146, '🏙️', 30) + fl(185, 205, 185, 160, '#B3E5FC', 7) + tx(92, 188, 'corriente fría', { a: 'middle', s: 11, w: 900, c: '#fff' }) + fl(70, 100, 262, 118, '#546E7A', 5) + em(45, 96, '💨', 30); if (k) s += rc(270, 60, 185, 40, '#E3F2FD', C.azul, 6) + tx(362, 77, 'aire enfriado sobre el mar', { a: 'middle', s: 10.5, w: 900 }) + tx(362, 92, 'refresca la costa', { a: 'middle', s: 10.5 }); }
    return S(470, 220, s); }
  var FACT = ['Cerca del Ecuador los rayos llegan más <b>directos</b> y calientan más; lejos de él llegan inclinados.', 'A mayor <b>altura</b>, el aire está más frío: se pierden unos 6 °C cada 1000 metros.', 'El mar suaviza las temperaturas: <b>lejos del mar</b> la diferencia entre el frío y el calor suele ser mayor.', 'Los <b>vientos</b> llevan aire de un lugar a otro, y las <b>corrientes marinas</b> cálidas o frías cambian la temperatura y las lluvias de las costas.'];
  M.factores_clima = { tipo: 'ejemplo', pasos: true, render: function (el) { escena(el, '', function () { var P = []; FACT.forEach(function (t, j) { P.push({ vis: factor(j, 0), txt: 'Miramos qué cambia entre un lugar y otro.' }, { vis: factor(j, 1), txt: t + (j === 2 ? ' Los valores son un ejemplo.' : '') }); }); return P; }); } };

  var D_cordillera = conPartes(function (k) { return rc(0, 0, 470, 250, '#D6ECFA') + rc(0, 205, 55, 45, '#64B5F6') + tx(27, 232, 'Pacífico', { a: 'middle', s: 9, w: 800, c: '#fff' }) + rc(55, 205, 215, 45, '#D7B98E') + rc(270, 205, 200, 45, '#7CB342') +
      res(fl(458, 120, 346, 130, '#1565C0', 6) + em(445, 100, '💨', 26), k, 0) + res(em(318, 82, '🌧️', 40) + em(335, 198, '🌳', 30) + em(385, 202, '🌳', 30) + em(435, 200, '🌳', 30), k, 1) +
      res(pol('150,205 215,70 235,105 262,42 330,205', '#8D6E63') + pol('248,72 262,42 276,74 262,68', '#fff'), k, 2) + res(em(90, 202, '🌵', 28) + em(135, 207, '🪨', 22) + fl(210, 62, 105, 112, '#A1887F', 3), k, 3) + tx(466, 14, 'esquema del norte de Chile, visto de costado', { a: 'end', s: 9 }); },
    [['Viento húmedo', 'llega desde el este, cargado de humedad', 418, 148, 'el aire cargado de humedad que llega'], ['Lluvias en la ladera', 'al subir, el aire se enfría y descarga el agua de ese lado', 368, 52, 'dónde descarga el agua'], ['Cordillera de los Andes', 'una larga cadena de montañas que frena el paso de la humedad', 235, 188, 'la barrera de montañas'], ['Desierto de Atacama', 'del otro lado llega aire seco; además, una corriente fría del Pacífico reduce las lluvias', 108, 164, 'el lado muy seco']],
    'Cortamos América del Sur a la altura del <b>norte de Chile</b> y miramos de costado.', 'Una <b>cordillera</b> puede cambiar el clima: un lado húmedo y otro muy seco.');
  M.cordillera = { tipo: 'ejemplo', pasos: true, render: D_cordillera.ej };

  // De elemento natural a recurso
  var REC_ = [['Litio', '🧂', 'un salar con litio disuelto', 'guardar energía para equipos portátiles', 'baterías recargables', '🔋'], ['Viento', '🌬️', 'el viento que sopla en una meseta', 'generar electricidad', 'aerogeneradores', '⚡'], ['Petróleo', '🛢️', 'petróleo guardado bajo tierra', 'mover vehículos', 'pozos y refinerías', '🚗']];
  function pasaje(r, n) { var T = [['1. Elemento natural', r[1], r[2]], ['2. Necesidad', '🙋', r[3]], ['3. Tecnología', '🛠️', r[4]], ['4. Recurso natural', r[5], 'la sociedad lo aprovecha']], s = rc(0, 0, 470, 190, '#F5F9F8', C.gris, 8);
    T.forEach(function (t, j) { var x = 10 + j * 117, on = j < n; s += rc(x, 25, 100, 140, on ? (j === 3 ? '#D7F0E9' : '#fff') : '#ECEFF1', on ? C.teal : C.gris, 10); if (on) s += em(x + 50, 74, t[1], 32) + txw(x + 50, 108, t[2], { a: 'middle', s: 9, w: 700 }, 14); else s += tx(x + 50, 90, '?', { a: 'middle', s: 28, w: 900, c: C.gris }); s += tx(x + 50, 180, t[0], { a: 'middle', s: 9.5, w: 900 }); if (j < 3) s += fl(x + 101, 95, x + 116, 95, C.coral, 3); });
    return S(470, 190, s); }
  M.recurso_natural = { tipo: 'ejemplo', pasos: true, render: function (el) { escena(el, sel('r', 'Elemento', REC_.map(function (r, i) { return [i, r[0]]; }), 0), function (o) { var r = REC_[+(o.r || 0)]; return [{ vis: pasaje(r, 1), txt: 'Empezamos con un <b>elemento de la naturaleza</b>: ' + r[2] + '. Por estar ahí, todavía no decimos que se aprovecha.' }, { vis: pasaje(r, 2), txt: 'La sociedad tiene una <b>necesidad</b>: ' + r[3] + '.' }, { vis: pasaje(r, 3), txt: 'Desarrolla la <b>tecnología</b> para usarlo: ' + r[4] + '.' }, { vis: pasaje(r, 4), txt: 'Ahora es un <b>recurso natural</b>: se aprovecha para cubrir una necesidad. Probá con otro elemento.' }]; }); } };

  // Reparto del agua: cuánta hay y cuánta se necesita
  var REGAGUA = [['Región lluviosa', '🌧️', 90, 40, 'llueve mucho y la demanda es moderada'], ['Región seca', '🌵', 20, 45, 'llueve muy poco'], ['Gran ciudad con río', '🏙️', 60, 95, 'hay un río, pero la usa muchísima gente']];
  function regiones(n, ver, datos) { var D = datos || REGAGUA, s = rc(0, 0, 470, 230, '#F5F9F8', C.gris, 8) + rc(130, 7, 12, 12, '#1E88E5') + tx(147, 17, 'agua disponible', { s: 11, w: 800 }) + rc(258, 7, 12, 12, '#F2A541') + tx(275, 17, 'agua que se necesita', { s: 11, w: 800 });
    D.forEach(function (r, j) { var x = 20 + j * 152; if (j >= n) return; s += em(x + 66, 52, r[1], 28) + rc(x + 25, 180 - r[2], 36, r[2], '#1E88E5') + rc(x + 71, 180 - r[3], 36, r[3], '#F2A541') + ln(x + 10, 180, x + 122, 180, C.osc, 2) + tx(x + 66, 196, r[0], { a: 'middle', s: 11, w: 900 }); if (ver) { var ok = r[2] >= r[3]; s += rc(x + 18, 204, 96, 20, ok ? '#D7F0E9' : '#FFE0B2', ok ? C.teal : C.coral, 6) + tx(x + 66, 218, ok ? 'alcanza' : 'no alcanza', { a: 'middle', s: 11, w: 900 }); } });
    return S(470, 230, s); }
  M.reparto_agua = { tipo: 'ejemplo', pasos: true, render: function (el) { escena(el, '', function () { return [{ vis: regiones(0), txt: 'Comparamos en cada región el agua <b>disponible</b> con el agua que su población <b>necesita</b>. Son valores de ejemplo.' }].concat(REGAGUA.map(function (r, j) { return { vis: regiones(j + 1), txt: '<b>' + r[0] + '</b>: ' + r[4] + '.' }; })).concat([{ vis: regiones(3, 1), txt: 'Cuando no alcanza hay <b>estrés hídrico</b>. Puede pasar por poca lluvia o por mucha demanda, aun con un río cerca.' }]); }); } };
  M.reparto_agua_x = { tipo: 'ejercicio', render: function (el, p, api) { elegir(el, api, function () { var v = mezclar([[35, 80], [85, 30], [75, 40]]), v2 = mezclar([[v[0][0], v[0][1]], [v[1][0], v[1][1]], [v[2][0], v[2][1]]]), falta = R(0, 2), D = ['Zona A', 'Zona B', 'Zona C'].map(function (n, j) { var disp = j === falta ? R(25, 45) : R(70, 95), nec = j === falta ? R(70, 95) : R(25, 55); return [n, '🗺️', disp, nec]; });
    return { cons: '¿Qué zona tiene <b>estrés hídrico</b>?', html: regiones(3, 0, D), ops: ['Zona A', 'Zona B', 'Zona C'], ok: D[falta][0], bien: '¡Bien! Allí se necesita más agua de la que hay.' }; }); otro(el); } };

  var D_acuifero = conPartes(function (k) { return rc(0, 0, 470, 100, '#D6ECFA') + rc(0, 100, 470, 150, '#BCAAA4') + res('<path d="M20,160 Q235,130 450,165 L440,215 Q235,235 35,210 Z" fill="#4FC3F7"/>', k, 0) + ln(157, 40, 157, 100, C.osc, 2, ' stroke-dasharray="6 4"') + ln(313, 40, 313, 100, C.osc, 2, ' stroke-dasharray="6 4"') + res(tx(78, 30, 'País A', { a: 'middle', s: 12, w: 900 }) + tx(235, 30, 'País B', { a: 'middle', s: 12, w: 900 }) + tx(392, 30, 'País C', { a: 'middle', s: 12, w: 900 }), k, 1) +
      res(rc(232, 76, 7, 104, '#455A64') + em(236, 76, '🚰', 26), k, 2) + res(em(70, 92, '🏭', 28) + fl(70, 104, 92, 158, '#6D4C41', 5) + fl(120, 190, 340, 192, '#6D4C41', 3), k, 3); },
    [['Acuífero', 'rocas o sedimentos bajo la tierra que guardan agua', 372, 188, 'la capa que guarda agua'], ['Países que lo comparten', 'los límites de arriba no dividen el agua de abajo', 235, 54, 'quiénes comparten esa agua'], ['Pozo', 'permite extraer el agua; si se saca demasiado, queda menos para todos', 290, 118, 'por dónde se extrae el agua'], ['Contaminación', 'lo que se filtra en un lugar puede afectar el agua que usan otros', 82, 224, 'lo que se filtra y puede llegar a otros']],
    'Vemos el terreno <b>de costado</b>: tres países arriba y agua guardada abajo. Son países inventados.', 'Como el agua es <b>compartida</b>, hacen falta acuerdos para cuidarla.');
  M.acuifero = { tipo: 'ejemplo', pasos: true, render: D_acuifero.ej };
  M.acuifero_x = { tipo: 'ejercicio', render: D_acuifero.ex };

  // Consecuencias del cambio climático: antes y después
  function glaciar(d) { return pol('10,120 70,25 130,120', '#8D6E63') + pol(d ? '58,45 70,25 82,45' : '34,82 70,25 108,86 86,76 70,92 54,74', '#fff'); }
  function costa(d) { return rc(10, 95, 130, 30, '#D7B98E') + em(105, 90, '🏠', 28) + rc(10, d ? 82 : 108, d ? 130 : 70, d ? 43 : 17, '#1E88E5').replace('<rect', '<rect fill-opacity=".8"'); }
  function lluvias(d) { return d ? rc(10, 100, 60, 25, '#D7B98E') + em(40, 85, '☀️', 28) + em(40, 112, '🥀', 20) + rc(78, 100, 62, 25, '#1E88E5') + em(108, 55, '⛈️', 30) + em(108, 102, '🏠', 22) : rc(10, 100, 130, 25, '#7CB342') + em(75, 55, '🌦️', 30) + em(45, 100, '🌾', 24) + em(108, 100, '🏠', 22); }
  var CONS = [['Glaciares que retroceden', glaciar, 'con más calor el hielo se derrite más de lo que se repone'], ['Sube el nivel del mar', costa, 'se suma agua del hielo de tierra y el agua caliente ocupa más lugar'], ['Cambian las lluvias', lluvias, 'puede haber sequías en unos lugares e inundaciones en otros']];
  function par(c, d) { return S(470, 160, rc(0, 0, 470, 160, '#F5F9F8', C.gris, 8) + '<g transform="translate(40,20)">' + c[1](0) + '</g><g transform="translate(280,20)">' + (d ? c[1](1) : '') + '</g>' + tx(115, 154, 'antes', { a: 'middle', s: 11, w: 900 }) + tx(355, 154, 'con más calor', { a: 'middle', s: 11, w: 900 }) + (d ? '' : tx(355, 90, '?', { a: 'middle', s: 34, w: 900, c: C.coral })) + fl(205, 90, 262, 90, C.coral, 5)); }
  M.consecuencias_clima = { tipo: 'ejemplo', pasos: true, render: function (el) { escena(el, '', function () { var P = []; CONS.forEach(function (c) { P.push({ vis: par(c, 0), txt: 'Miramos un lugar <b>antes</b>. ¿Qué puede pasar si la temperatura media sube?' }, { vis: par(c, 1), txt: '<b>' + c[0] + '</b>: ' + c[2] + '.' }); }); return P; }); } };

  // Tres acuerdos mundiales: qué problema trataron y qué buscaron
  var ACU = [['Cumbre de la Tierra · Río', 1992, '🌎', 'el ambiente, el clima y la biodiversidad', 'inició acuerdos de clima y biodiversidad'], ['Protocolo de Kioto', 1997, '🏭', 'las emisiones de gases de efecto invernadero', 'fijó metas de reducción para países desarrollados'], ['Acuerdo de París', 2015, '🌡️', 'el calentamiento del planeta', 'que la suba quede muy por debajo de 2 grados']];
  function lineas(x, y, t, o, max) { var out = [], l = ''; t.split(' ').forEach(function (q) { if (l && (l + ' ' + q).length > max) { out.push(l); l = q; } else l = l ? l + ' ' + q : q; }); out.push(l); return out.map(function (r, j) { return tx(x, y + j * 12, r, o); }).join(''); }
  function cumbres(n) { var s = rc(0, 0, 470, 256, '#F5F9F8', C.gris, 8);
    ACU.forEach(function (a, j) { var x = 12 + j * 154; if (j >= n) { s += rc(x, 14, 138, 228, '#ECEFF1', C.gris, 10) + tx(x + 69, 125, '?', { a: 'middle', s: 34, w: 900, c: C.gris }); return; } s += rc(x, 14, 138, 228, '#fff', C.teal, 10) + em(x + 69, 55, a[2], 30) + tx(x + 69, 78, a[1], { a: 'middle', s: 15, w: 900, c: C.coral }) + lineas(x + 69, 96, a[0], { a: 'middle', s: 10.5, w: 900 }, 20) + tx(x + 69, 130, 'Trató:', { a: 'middle', s: 9.5, w: 900, c: C.teal }) + lineas(x + 69, 144, a[3], { a: 'middle', s: 9.5 }, 23) + tx(x + 69, 188, 'Resultado o meta:', { a: 'middle', s: 9.5, w: 900, c: C.teal }) + lineas(x + 69, 202, a[4], { a: 'middle', s: 9.5 }, 23); });
    return S(470, 256, s); }
  M.acuerdos_clima = { tipo: 'ejemplo', pasos: true, render: function (el) { escena(el, '', function () { return [{ vis: cumbres(0), txt: 'Los gases pasan de un país a otro por el aire: ninguno puede resolver esto solo. Veamos <b>tres acuerdos</b>.' }].concat(ACU.map(function (a, j) { return { vis: cumbres(j + 1), txt: '<b>' + a[0] + '</b> (' + a[1] + '): ' + a[4] + '.' }; })).concat([{ vis: cumbres(3), txt: 'En un <b>acuerdo internacional</b> varios países se comprometen a actuar frente a un problema común.' }]); }); } };

  // Práctica de amplitud térmica: dos datos que hay que encontrar y restar
  M.amplitud_x = { tipo: 'ejercicio', render: function (el, p, api) { respuesta(el, api, function () { var base = R(8, 18), am = R(8, 15), v = mezclar([0, 2, 3, 5, 6, am]).map(function (d) { return base + d; }), s = rc(0, 0, 470, 190, '#F5F9F8', C.gris, 8) + tx(235, 20, 'Temperatura media en seis meses de un lugar (°C)', { a: 'middle', s: 12, w: 900 });
    v.forEach(function (t, j) { var x = 40 + j * 70; s += rc(x, 160 - t * 4, 40, t * 4, C.teal) + tx(x + 20, 153 - t * 4, t, { a: 'middle', s: 12, w: 900 }) + tx(x + 20, 178, 'mes ' + (j + 1), { a: 'middle', s: 10 }); });
    return { cons: '¿Cuál es la <b>amplitud térmica</b> de estos meses?', html: S(470, 190, s), campos: [{ lab: 'Amplitud:', v: am, un: '°C' }], ayuda: 'Restá la temperatura más baja a la más alta.', bien: '¡Bien! La más alta menos la más baja da ' + am + ' °C.' }; }); otro(el); } };

  // 29/11/2026 · Población, campo y ciudad (no había nada que mostrara estas ideas)
  var D_tmig = conPartes(function (k) {
    return rc(0, 0, 470, 250, '#E3F2FD') + pol('10,40 250,25 275,215 20,225', '#C5E1A5', C.osc) + pol('250,25 460,40 450,220 275,215', '#FFE0B2', C.osc) + tx(30, 60, 'País Valmar', { s: 11, w: 900 }) + tx(440, 62, 'País Sierra Clara', { a: 'end', s: 11, w: 900 }) +
      em(65, 175, '🏡', 28) + em(165, 105, '🏙️', 32) + em(390, 130, '🏙️', 32) + res(fl(75, 150, 145, 115, C.coral, 5), k, 0) + res(fl(192, 105, 362, 122, '#1E88E5', 5), k, 1) + res(em(218, 135, '🧳', 24), k, 2) + res(em(325, 150, '🧳', 24), k, 3); }, [
    ['Migración interna', 'la persona se muda dentro de su mismo país', 90, 95, 'la mudanza dentro del mismo país'],
    ['Migración externa', 'la persona se muda de un país a otro', 280, 85, 'la mudanza de un país a otro'],
    ['Emigrante', 'para el país del que sale, esa persona emigra', 190, 175, 'cómo la llama el país del que sale'],
    ['Inmigrante', 'para el país al que llega, la misma persona inmigra', 360, 185, 'cómo la llama el país al que llega']], 'Seguimos mudanzas en dos países inventados.', 'Un mismo viaje se nombra distinto según desde dónde se mire.');
  M.tipos_migracion = { tipo: 'ejemplo', pasos: true, render: D_tmig.ej };
  M.tipos_migracion_x = { tipo: 'ejercicio', render: D_tmig.ex };

  var D_zonas = conPartes(function (k) {
    var b = rc(0, 0, 470, 250, '#EFEBE9') + ln(0, 125, 470, 125, '#B0BEC5', 8) + ln(235, 0, 235, 250, '#B0BEC5', 8);
    return b + res(rc(185, 80, 100, 90, '#B39DDB', null, 8) + em(210, 105, '🏢', 26) + em(258, 105, '🏦', 26) + em(235, 148, '🛍️', 22), k, 0) +
      res(rc(70, 60, 108, 130, '#FFCC80', null, 8) + em(98, 90, '🏠', 24) + em(145, 90, '🏠', 24) + em(98, 165, '🏠', 24) + em(145, 165, '🏘️', 24), k, 1) +
      res(rc(300, 140, 105, 90, '#CFD8DC', null, 8) + em(328, 170, '🏭', 28) + em(378, 205, '📦', 22), k, 2) +
      res(em(25, 30, '🏚️', 20) + em(440, 30, '🏠', 20) + em(28, 225, '🏠', 20) + em(445, 95, '🌾', 22) + rc(6, 6, 458, 238, 'none', '#8D6E63', 14, ' stroke-dasharray="7 5" stroke-width="3"'), k, 3) +
      res(rc(300, 25, 100, 80, '#AED581', null, 8) + em(325, 58, '🌳', 28) + em(375, 75, '🌳', 24), k, 4); }, [
    ['Centro', 'junta comercios, oficinas, bancos y edificios de gobierno', 235, 66, 'la zona de comercios, oficinas y trámites'],
    ['Zona residencial', 'se usa sobre todo para vivir', 124, 126, 'la zona que se usa sobre todo para vivir'],
    ['Zona industrial', 'reúne fábricas y depósitos, cerca de las vías de transporte', 352, 130, 'la zona de fábricas y depósitos'],
    ['Periferia', 'es el borde de la ciudad, por donde suele seguir creciendo', 90, 222, 'el borde por donde la ciudad sigue creciendo'],
    ['Espacio verde', 'plazas y parques para descansar y encontrarse', 350, 20, 'el lugar de plazas y parques']], 'Miramos desde arriba una ciudad inventada. En cada zona, ¿para qué se usa el suelo?', 'Cada zona se reconoce por el uso del suelo. En las ciudades reales los usos también se mezclan.');
  M.zonas_ciudad = { tipo: 'ejemplo', pasos: true, render: D_zonas.ej };
  M.zonas_ciudad_x = { tipo: 'ejercicio', render: D_zonas.ex };

  var D_redes = conPartes(function (k) {
    var b = rc(0, 0, 470, 250, '#E3F2FD') + rc(0, 150, 470, 100, '#BCAAA4') + ln(355, 20, 355, 245, C.osc, 2, ' stroke-dasharray="6 5"') + em(80, 125, '🏠', 34) + em(170, 125, '🏫', 34) + em(260, 125, '🏘️', 34) + em(415, 125, '🏚️', 34) + tx(415, 90, 'barrio nuevo', { a: 'middle', s: 10.5, w: 900 });
    return b + res(ln(20, 180, 340, 180, '#1E88E5', 7), k, 0) + res(ln(20, 210, 340, 210, '#6D4C41', 7), k, 1) + res(ln(30, 70, 340, 70, '#F9A825', 3) + em(30, 90, '💡', 20), k, 2) + res(em(120, 150, '🚌', 30), k, 3) + res(em(310, 42, '📡', 28), k, 4); }, [
    ['Agua potable', 'llega por cañerías hasta cada casa', 215, 180, 'la red que trae agua segura'],
    ['Cloacas', 'sacan el agua usada por otras cañerías', 215, 212, 'la red que se lleva el agua usada'],
    ['Electricidad', 'viaja por cables', 210, 62, 'la red que viaja por cables y da luz'],
    ['Transporte', 'conecta los barrios entre sí', 120, 100, 'lo que permite ir de un barrio a otro'],
    ['Comunicaciones', 'antenas y cables dan teléfono e internet', 222, 30, 'lo que da teléfono e internet']], 'Cortamos una ciudad inventada para ver sus redes.', 'En este ejemplo el barrio nuevo quedó fuera de las redes: la ciudad creció antes de que llegaran.');
  M.redes_ciudad = { tipo: 'ejemplo', pasos: true, render: D_redes.ej };
  M.redes_ciudad_x = { tipo: 'ejercicio', render: D_redes.ex };

  function idhDib(n) { var s = rc(0, 0, 470, 240, '#F5F9F8', C.gris, 8), D = [['❤️', 'Salud', 'esperanza de vida'], ['📚', 'Educación', 'años de estudio'], ['💵', 'Ingreso', 'por habitante']];
    D.forEach(function (d, j) { var x = 20 + j * 150; s += rc(x, 15, 130, 100, j < n ? '#fff' : '#ECEFF1', j < n ? C.teal : C.gris, 12) + (j < n ? em(x + 65, 48, d[0], 28) + tx(x + 65, 82, d[1], { a: 'middle', s: 13, w: 900 }) + tx(x + 65, 100, d[2], { a: 'middle', s: 10 }) : tx(x + 65, 76, '?', { a: 'middle', s: 30, w: 900, c: C.gris })); if (n > 3) s += fl(x + 65, 118, 235, 152, C.teal, 3); });
    if (n > 3) s += tx(235, 170, 'IDH', { a: 'middle', s: 15, w: 900, c: C.coral });
    if (n > 4) { s += rc(60, 188, 350, 14, '#CFD8DC', null, 7) + rc(60, 188, 280, 14, C.teal, null, 7) + tx(60, 222, '0', { a: 'middle', s: 12, w: 900 }) + tx(410, 222, '1', { a: 'middle', s: 12, w: 900 }) + tx(340, 222, 'ejemplo: 0,80', { a: 'middle', s: 11, w: 900, c: C.coral }); }
    return S(470, 240, s); }
  M.idh = { tipo: 'ejemplo', pasos: true, render: function (el) { escena(el, '', function () { var T = ['Una parte es la <b>salud</b>: se mide con la esperanza de vida al nacer.', 'Otra es la <b>educación</b>: se miran los años de estudio.', 'La tercera es el <b>ingreso</b> por habitante.', 'Las tres se combinan en un solo número: el <b>Índice de Desarrollo Humano</b>.', 'El resultado va de <b>0 a 1</b>: cuanto más cerca de 1, mayor es el desarrollo humano.'];
    return [{ vis: idhDib(0), txt: '¿Alcanza con saber cuánto dinero hay? El IDH mira <b>tres</b> cosas.' }].concat(T.map(function (t, j) { return { vis: idhDib(j + 1), txt: t }; })); }); } };

  // 29/11/2026 · Primeros humanos y Neolítico: dos recorridos sobre el mapa
  var D_poblamiento = conPartes(function () { return planisferio() + fl(262, 120, 330, 78, C.coral, 3) + fl(345, 80, 392, 160, C.coral, 3) + fl(300, 68, 250, 50, C.coral, 3) + fl(395, 45, 440, 32, C.coral, 3); },
    [['África', 'allí apareció el Homo sapiens; desde ahí salió en varias oleadas', 215, 150, 'el lugar donde apareció el Homo sapiens', 250, 122],
     ['Asia', 'llegaron hace más de 60.000 años', 355, 108, 'el primer continente de este mapa al que llegaron al salir de África', 335, 78],
     ['Oceanía', 'llegaron a Australia hace unos 50.000 años', 355, 200, 'el lugar al que llegaron hace unos 50.000 años', 410, 172],
     ['Europa', 'llegaron hace unos 45.000 años', 215, 22, 'el lugar al que llegaron hace unos 45.000 años', 245, 50],
     ['Hacia América', 'desde el extremo de Asia se pasó a América hace más de 15.000 años', 350, 24, 'el paso desde Asia hacia América', 424, 37]],
    'Seguimos en un planisferio las <b>flechas</b>: por dónde se fue extendiendo nuestra especie. Las fechas son aproximadas.', 'No fue un solo viaje: durante <b>miles de años</b>, grupo tras grupo avanzó un poco más.');
  M.poblamiento = { tipo: 'ejemplo', pasos: true, render: D_poblamiento.ej };
  M.poblamiento_x = { tipo: 'ejercicio', render: D_poblamiento.ex };

  var D_centros = conPartes(function () { return planisferio() + em(268, 82, '🌾', 18) + em(392, 80, '🍚', 18) + em(98, 100, '🌽', 18) + em(132, 158, '🥔', 18) + tx(466, 12, 'esquema', { a: 'end', s: 9 }); },
    [['Creciente Fértil', 'en Medio Oriente: trigo, cebada, lentejas, ovejas y cabras', 235, 18, 'el centro del trigo y la cebada', 268, 74],
     ['China', 'arroz, mijo y cerdos', 420, 125, 'el centro del arroz y el mijo', 395, 86],
     ['Mesoamérica', 'maíz, frijol, calabaza y pavos', 45, 120, 'el centro del maíz', 90, 104],
     ['Andes', 'papa, quinoa, llamas y alpacas', 60, 195, 'el centro de la papa y la llama', 126, 162]],
    'Marcamos en el planisferio <b>cuatro lugares</b> donde empezó la agricultura. Hubo otros más; las marcas son aproximadas.', 'Están <b>muy lejos entre sí</b> y en cada uno se domesticaron especies distintas.');
  M.centros_neoliticos = { tipo: 'ejemplo', pasos: true, render: D_centros.ej };
  M.centros_neoliticos_x = { tipo: 'ejercicio', render: D_centros.ex };

  var css = document.createElement('style');
  css.textContent = ['.soc2-per{display:flex;flex-direction:column;gap:6px}.soc2-per-h{display:grid;grid-template-columns:1fr 1fr;gap:90px;text-align:center}.soc2-per-h b{padding:6px;border-radius:10px;background:#087E83;color:#fff;font-size:.85rem}.soc2-per-f{display:grid;grid-template-columns:1fr 84px 1fr;gap:6px;align-items:center;opacity:.6}.soc2-per-f.on{opacity:1}.soc2-per-f span{padding:6px 8px;border-radius:10px;background:#F5F9F8;font-size:.85rem}.soc2-per-f i{font-style:normal;text-align:center;font-size:1.3rem;display:flex;flex-direction:column}.soc2-per-f small{font-size:.7rem;font-weight:800}.soc2-per-f em{font-style:normal;font-size:.65rem;font-weight:900;border-radius:6px;padding:1px 3px}.soc2-per-f em.c{background:#FFE0B2;color:#C2552E}.soc2-per-f em.p{background:#D7F0E9;color:#066A6E}',
    '.soc2-chat{position:relative;max-width:440px;margin:0 auto;padding:10px;border-radius:16px;background:#ECEFF1}.soc2-chat p{max-width:78%;margin:6px 0;padding:8px 12px;border-radius:14px;background:#fff}.soc2-chat p.der{margin-left:auto;background:#D7F0E9}.soc2-sello{display:inline-block;margin-top:6px;padding:4px 10px;border:3px solid #C2552E;border-radius:8px;color:#C2552E;font-weight:900;transform:rotate(-4deg);background:#fff}',
    '.soc2-preg{text-align:center;font-weight:900;font-size:1.05rem}.soc2-sillas{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}.soc2-sillas div{padding:8px;border-radius:14px;border:2px solid #E3ECEA;opacity:.5;display:flex;flex-direction:column;align-items:center;text-align:center}.soc2-sillas div.ya{opacity:1}.soc2-sillas div.on{opacity:1;border-color:#087E83;background:#F3FBF7}.soc2-sillas i{font-style:normal;font-size:1.8rem}.soc2-sillas small{font-size:.7rem;color:#4b6a6c}.soc2-sillas p{margin:6px 0 0;font-size:.82rem}',
    '.soc2-libro{display:flex;flex-direction:column;gap:6px;max-width:460px;margin:0 auto;padding:10px;border-left:10px solid #8D6E63;border-radius:6px 14px 14px 6px;background:#FFFDF5;box-shadow:0 2px 6px rgba(0,0,0,.1)}.soc2-libro div{padding:6px 10px;border-radius:10px;opacity:.45}.soc2-libro div.ya{opacity:1}.soc2-libro div.on{opacity:1;background:#FFF3C4}.soc2-libro i{font-style:normal;margin-right:6px}.soc2-libro p{margin:4px 0 0;font-size:.88rem}'].join('');
  document.head.appendChild(css);
})();
