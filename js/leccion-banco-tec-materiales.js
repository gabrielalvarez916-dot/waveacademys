/* BANCO DE LA LECCIÓN INTERACTIVA · TECNOLOGÍA (parte 3: dar forma a materiales, energía en los procesos, estructuras y procesos con seres vivos).
   Usa las ayudas de js/leccion-banco-tec-mecanismos.js (H.nat.tec). Cada ejemplo es PASO A PASO y tiene su práctica (_x). */
(function () {
  'use strict';
  var B = window.WaveLeccionBanco; if (!B || !B._h || !B._h.nat || !B._h.nat.tec) return;
  var M = B.motores, H = B._h, N = H.nat, T = N.tec, mezclar = H.mezclar;
  var escena = H.escena, ctrl = H.ctrl, C = N.C, S = N.S, tx = N.tx, ln = N.ln, fl = N.fl, ci = N.ci, rc = N.rc, em = N.em, sel = N.sel, elegir = N.elegir, tocar = N.tocar, rot = N.rot, nota = N.nota;
  var ej = T.ej, pr = T.pr, prCajas = T.prCajas, pa = T.pa, g = T.g, hoja = T.hoja, lab = T.lab, fila = T.fila, tabla = T.tabla, carta = T.carta, anim = T.anim, giro = T.giro, rad = T.rad;
  function ciclo(a) { return ((a % 360) + 360) % 360 / 360; }
  function banco() { return rc(10, 182, 340, 12, '#A1887F', C.osc, 3); }

  // ---------- 1) operaciones para dar forma ----------
  var OP = {
    cortar: ['Cortar', 'quitar', 'Una sierra o una tijera <b>separa</b> una parte del material.', function (a) { var x = Math.sin(rad(a * 2)) * 34; return hoja(banco() + rc(60, 128, 230, 54, '#D7A86E', C.osc, 3) + ln(176, 128, 176, 150, C.osc, 4) + g('translate(' + x + ' 0)', pa('M96,112 L240,112 L240,134 L230,146 L220,134 L210,146 L200,134 L190,146 L180,134 L170,146 L160,134 L150,146 L140,134 L130,146 L120,134 L110,146 L96,134 Z', '#CFD8DC', C.osc, 2) + rc(240, 92, 44, 54, '#C2552E', C.osc, 10)) + lab(70, 60, 'sierra', 'middle')); }],
    limar: ['Limar o lijar', 'quitar', 'Se <b>desgasta</b> de a poco para alisar o ajustar la forma.', function (a) { var x = Math.sin(rad(a * 2)) * 46; return hoja(banco() + pa('M60,182 L60,132 L286,132 L286,182 Z', '#D7A86E', C.osc, 2) + rc(130 + x, 108, 100, 24, '#8D6E63', C.osc, 5) + [0, 1, 2, 3, 4, 5].map(function (i) { return ci(140 + i * 18 + x, 127, 2.2, '#FFE0B2'); }).join('') + [0, 1, 2, 3].map(function (i) { return ci(100 + i * 50, 174 + (i % 2) * 5, 3, '#FFE0B2', C.osc); }).join('') + lab(180, 80, 'lija: se gasta la superficie')); }],
    perforar: ['Perforar', 'quitar', 'Una mecha que <b>gira y avanza</b> hace un agujero.', function (a) { var y = 20 * (1 - Math.cos(rad(a))) / 2; return hoja(banco() + rc(70, 146, 220, 36, '#D7A86E', C.osc, 3) + rc(162, 146, 36, Math.max(0, y * 1.5), '#5D4037', null, 2) + g('translate(0 ' + y + ')', rc(146, 28, 68, 56, '#087E83', C.osc, 10) + rc(172, 84, 16, 60, '#B0BEC5', C.osc, 2) + pa('M172,96 l16,10 M172,112 l16,10 M172,128 l16,10', null, C.osc, 2)) + giro(180, 120, 32, true) + lab(290, 60, 'taladro')); }],
    tornear: ['Tornear', 'quitar', 'La <b>pieza gira</b> y una herramienta le saca material: queda <b>redonda</b>. Así se hacen patas de silla o ejes.', function (a) { var p = ciclo(a / 4) * 1, c = 90 + Math.min(1, ciclo(a / 3)) * 170, s = rc(30, 70, 34, 80, '#78909C', C.osc, 5) + rc(296, 90, 30, 40, '#78909C', C.osc, 5) + rc(64, 82, c - 64, 56, '#E0B078', C.osc, 3) + rc(c, 68, 296 - c, 84, '#C98F55', C.osc, 3); for (var i = 0; i < 5; i++) s += ln(c + 10 + i * 22, 70, c + 4 + i * 22 + (a % 30) / 3, 150, 'rgba(0,0,0,.2)', 2); return hoja(banco() + s + pa('M' + c + ',150 l-14,32 l28,0 Z', '#455A64', C.osc, 2) + giro(150, 82, 30, true) + lab(120, 36, 'la pieza gira') + lab(c, 208, 'cuchilla')); }],
    doblar: ['Doblar o plegar', 'deformar', 'La chapa o el cartón <b>cambia de forma sin perder material</b>.', function (a) { var q = rad(80 * (1 - Math.cos(rad(a))) / 2); return hoja(banco() + rc(60, 158, 130, 24, '#78909C', C.osc, 3) + ln(80, 154, 190, 154, '#1E88E5', 8) + ln(190, 154, 190 + 110 * Math.cos(q), 154 - 110 * Math.sin(q), '#1E88E5', 8) + fl(304, 150, 286, 92, C.coral, 3) + lab(180, 40, 'chapa que se dobla')); }],
    modelar: ['Modelar o estirar', 'deformar', 'Un material <b>plástico</b>, como arcilla o masa, toma la forma que le dan las manos o un rodillo y <b>la conserva</b>.', function (a) { var p = (1 - Math.cos(rad(a))) / 2, w = 80 + p * 140, h = 70 - p * 48, x = 80 + Math.sin(rad(a * 2)) * 70; return hoja(banco() + rc(180 - w / 2, 182 - h, w, h, '#E8C39E', C.osc, Math.max(10, h / 2)) + rc(60 + x, 182 - h - 34, 100, 30, '#A1887F', C.osc, 15) + lab(180, 40, 'rodillo y masa')); }],
    extrusion: ['Extrusión', 'deformar', 'Un material blando se <b>empuja a presión por una abertura</b> (matriz) y sale como una pieza larga con esa forma: caños, fideos, perfiles.', function (a) { var p = ciclo(a / 2), x = 44 + p * 70; return hoja(rc(40, 70, 160, 86, '#ECEFF1', C.osc, 6) + rc(x, 76, 194 - x, 74, '#FFB74D', null, 2) + rc(x - 12, 74, 14, 78, '#546E7A', C.osc, 3) + rc(16, 108, x - 28, 12, '#546E7A', C.osc, 2) + rc(200, 62, 20, 102, '#455A64', C.osc, 3) + rc(220, 98, 20 + p * 110, 30, '#FFB74D', C.osc, 3) + fl(60, 48, 130, 48, C.coral, 3) + lab(210, 190, 'matriz') + lab(296, 82, 'perfil continuo')); }],
    termoformado: ['Termoformado', 'deformar', 'Una <b>lámina de plástico se calienta</b> hasta ablandarse y se la <b>aspira sobre un molde</b>: bandejas y vasos.', function (a) { var p = (1 - Math.cos(rad(a))) / 2; return hoja(rc(60, 20, 240, 14, '#FF7043', C.osc, 4) + lab(180, 52, 'calor') + [100, 140, 180, 220, 260].map(function (x) { return pa('M' + x + ',60 q8,8 0,16 q-8,8 0,16', null, '#FF7043', 2.5); }).join('') + pa('M116,136 L128,136 L138,176 L222,176 L232,136 L244,136 L244,188 L116,188 Z', '#90A4AE', C.osc, 2) + pa('M50,106 L128,' + (106 + p * 28) + ' L141,' + (106 + p * 66) + ' L219,' + (106 + p * 66) + ' L232,' + (106 + p * 28) + ' L310,106', null, '#1E88E5', 5) + fl(180, 186, 180, 214, C.coral, 3) + lab(274, 204, 'aspira el aire') + lab(70, 170, 'molde')); }],
    forja: ['Forja', 'deformar', 'Un metal <b>muy caliente</b> se golpea para darle forma. Es un trabajo para personas preparadas y con protección.', function (a) { var p = Math.abs(Math.sin(rad(a))); return hoja(banco() + pa('M96,182 L112,150 L96,138 L270,138 L250,150 L264,182 Z', '#546E7A', C.osc, 2) + rc(120, 122 + (p < .15 ? 4 : 0), 120, p < .15 ? 12 : 16, '#FF7043', C.osc, 4) + g('translate(0 ' + (-p * 56) + ')', rc(150, 86, 62, 34, '#37474F', C.osc, 5) + rc(212, 96, 92, 14, '#8D6E63', C.osc, 4)) + lab(70, 120, 'metal al rojo') + lab(290, 180, 'yunque')); }],
    tejer: ['Tejer o trenzar', 'entrecruzar', 'Tiras o hilos <b>flexibles</b> pasan <b>una vez por arriba y una por abajo</b>. Así se hacen telas y canastos.', function (a) { return tejido(Math.floor(ciclo(a / 3) * 7) + 1); }] };
  function tejido(n) { var s = '', i, j; for (i = 0; i < 7; i++) s += rc(80 + i * 30, 20, 18, 180, '#C98F55', C.osc, 3); for (j = 0; j < Math.min(n, 6); j++) { var y = 34 + j * 27; s += rc(62, y, 246, 17, '#4DB6AC', C.osc, 3); for (i = 0; i < 7; i++) if ((i + j) % 2) s += rc(80 + i * 30, y - 3, 18, 23, '#C98F55', C.osc, 2); } return hoja(s, 360, 220); }
  var FAM = { quitar: ['Quitar material', 'para materiales duros y rígidos: madera, metal, piedra'], deformar: ['Deformar', 'cambia la forma sin sacar casi nada: arcilla, masa, chapa, plástico caliente'], entrecruzar: ['Entrecruzar', 'para materiales flexibles: hilos, fibras, tiras'] };
  var GRUPOS = { quitar: ['cortar', 'limar', 'perforar', 'tornear'], deformar: ['doblar', 'modelar', 'extrusion', 'termoformado', 'forja'], entrecruzar: ['tejer'] };
  T.formar = function (k, a) { return OP[k] ? OP[k][3](a == null ? 90 : a) : ''; }; T.formarNombre = function (k) { return OP[k] ? OP[k][0] : ''; };
  M.dar_forma = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var m0 = (p && p.modo) || 'quitar'; escena(el, (p && (p.solo || p.filas || p.fijo)) ? '' : sel('m', 'Cómo se da forma', [['quitar', 'Quitar lo que sobra'], ['deformar', 'Deformar sin cortar'], ['entrecruzar', 'Entrecruzar y tejer'], ['elegir', 'Qué técnica para qué material']], m0), function (o) { var m = o.m || m0;
    if (p && p.solo) { var Q = []; p.solo.forEach(function (k) { var q = OP[k], tit = '<p class="nat-et">' + q[0].toUpperCase() + '</p>'; Q.push({ vis: q[3](0) + tit, txt: '<b>' + q[0] + '</b>. Así empieza el trabajo.' }); Q.push({ vis: q[3](180) + tit, txt: (p.desc && p.desc[k]) || q[2] }); Q.push({ vis: anim(q[3], 100) + tit, txt: 'Tocá <b>Mover</b> y mirá qué le pasa al material y qué se mueve.' }); }); return Q; }
    if (p && p.filas) return p.filas.map(function (f, i) { return { vis: tabla(['El material…', 'Operación'], p.filas.slice(0, i + 1).map(function (x) { return [x[0], x[1]]; })), txt: f[2] }; });
    if (m === 'elegir') return [{ vis: tabla(['El material es…', 'Probamos', 'Ejemplo'], [['duro y rígido', 'quitar material', 'madera → cortar y lijar'], ['plástico (guarda la forma)', 'deformar', 'arcilla → modelar'], ['flexible y en hilos o tiras', 'entrecruzar', 'lana → tejer']]), txt: 'La técnica se elige mirando las <b>propiedades</b> del material.' }, { vis: tabla(['Además preguntamos', ''], [['¿Qué pieza quiero?', 'forma y medida'], ['¿Cuántas iguales?', 'con molde o matriz se repiten rápido'], ['¿Cuánto material sobra?', 'al quitar quedan restos'], ['¿Es seguro?', 'filos, calor y polvo piden cuidado']]), txt: 'El mismo material puede admitir <b>más de una técnica</b>: el plástico, por ejemplo, se corta, y caliente se moldea.' }, { vis: carta('🦺 Herramientas con filo, calor o motor: solo con una persona adulta y protección.'), txt: 'Antes de trabajar, pensamos en la <b>seguridad</b>.' }];
    var P = GRUPOS[m].map(function (k, i) { var q = OP[k]; return { vis: anim(q[3], k === 'tejer' ? 700 : 100) + '<p class="nat-et">' + q[0].toUpperCase() + '</p>', txt: (i === 0 ? '<b>' + FAM[m][0] + '</b>: ' + FAM[m][1] + '. ' : '') + '<b>' + q[0] + ':</b> ' + q[2] }; });
    if (m === 'entrecruzar') P = [{ vis: tejido(1), txt: '<b>Entrecruzar</b> sirve para materiales <b>flexibles</b>. Los hilos verticales quedan tensos (<b>urdimbre</b>).' }, { vis: tejido(2), txt: 'Otro hilo pasa <b>por arriba y por abajo</b> (<b>trama</b>). La segunda pasada va al revés que la primera.' }, { vis: tejido(6), txt: 'Al repetir, las tiras se traban entre sí: juntas forman una superficie <b>más resistente</b> que cada tira suelta.' }].concat([{ vis: anim(OP.tejer[3], 700), txt: '<b>Trenzar y tejer</b> se usan en telas, canastos, redes y sogas.' }]);
    return P; }); } };
  pr('dar_forma', function (el, p, api) { var u = {}, K = ['cortar', 'limar', 'perforar', 'tornear', 'doblar', 'modelar', 'extrusion', 'termoformado', 'forja', 'tejer'], P2 = (p && p.solo) || K; elegir(el, api, function () { var k = P2[rot(P2.length, u)];
    return { cons: '¿Qué operación muestra el dibujo? Podés moverlo.', html: anim(OP[k][3], k === 'tejer' ? 700 : 110), ops: mezclar([OP[k][0]].concat(mezclar((P2.length > 2 ? P2 : K).filter(function (x) { return x !== k; })).slice(0, 2).map(function (x) { return OP[x][0]; }))), ok: OP[k][0], bien: '¡Sí! ' + OP[k][0] + '.' }; }); });

  // ---------- 2) energía en los procesos: calentar, enfriar, batir, mezclar, moler ----------
  function olla(estado, temp) { var s = rc(120, 70, 120, 90, '#CFD8DC', C.osc, 8) + rc(108, 80, 14, 10, C.osc, null, 3) + rc(238, 80, 14, 10, C.osc, null, 3);
    if (estado === 'solido') s += rc(140, 128, 34, 26, '#6D4C41', C.osc, 4) + rc(184, 122, 34, 32, '#6D4C41', C.osc, 4) + rc(160, 106, 34, 24, '#6D4C41', C.osc, 4);
    else s += rc(126, 120, 108, 36, '#8D6E63', null, 6);
    if (temp === 'calor') s += pa('M150,196 q10,-22 0,-28 q22,8 12,28 Z M196,196 q10,-22 0,-28 q22,8 12,28 Z', '#FF7043') + fl(96, 180, 130, 156, '#C2552E', 4) + lab(58, 196, 'entra calor', 'middle', '#A33F1D');
    if (temp === 'frio') s += [140, 180, 220].map(function (x) { return em(x, 184, '❄️', 26); }).join('') + fl(250, 140, 296, 118, '#1E88E5', 4) + lab(292, 100, 'sale calor', 'middle', '#1565C0');
    return hoja(s + lab(180, 40, estado === 'solido' ? 'chocolate sólido' : 'chocolate derretido'), 360, 214); }
  function bol(mez, a) { var s = pa('M90,90 L120,176 Q180,196 240,176 L270,90 Z', '#E3F2FD', C.osc, 3), col = ['#FFF59D', '#FFFFFF']; var i, q; for (i = 0; i < 42; i++) { var x = 128 + (i * 37) % 104, y = 112 + (i * 23) % 62, c = mez >= 2 ? '#FFF9C4' : mez === 1 ? col[(i * 7) % 2] : (x < 180 ? col[0] : col[1]); s += ci(x, y, mez >= 2 ? 11 : 7, c, mez >= 2 ? null : '#BDBDBD'); }
    q = rad(a || 0); s += ln(180 + 34 * Math.cos(q), 140 + 14 * Math.sin(q), 250, 40, '#78909C', 7, ' stroke-linecap="round"') + '<ellipse cx="' + (180 + 34 * Math.cos(q)) + '" cy="' + (140 + 14 * Math.sin(q)) + '" rx="13" ry="22" fill="none" stroke="#546E7A" stroke-width="3"/>' + giro(180, 96, 52, true);
    return hoja(s + lab(180, 30, ['dos ingredientes separados', 'mezclando…', 'mezcla pareja'][Math.min(2, mez)]), 360, 214); }
  function molino(a, mano, rt) { rt = rt || ['granos', 'harina']; var s = banco() + rc(104, 140, 152, 42, '#90A4AE', C.osc, 6) + g('rotate(' + (a % 360) + ' 180 112)', ci(180, 112, 36, '#B0BEC5', C.osc) + ln(180, 76, 180, 148, C.osc, 3) + ln(144, 112, 216, 112, C.osc, 3)) + [0, 1, 2, 3].map(function (i) { return '<ellipse cx="' + (54 + i * 12) + '" cy="' + (96 + (i % 2) * 14) + '" rx="6" ry="9" fill="#D7A86E" stroke="#253638"/>'; }).join('') + fl(72, 118, 138, 128, C.coral, 3) + pa('M262,182 q30,-34 62,0 Z', '#FFF3E0', C.osc, 2) + giro(180, 112, 48, true) + lab(54, 72, rt[0]) + lab(294, 132, rt[1]) + lab(180, 38, mano ? 'a mano' : 'con motor'); return hoja(s, 360, 214); }
  M.energia_procesos = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var m0 = (p && p.modo) || 'calor'; escena(el, (p && (p.fijo || p.prod || p.desde != null)) ? '' : sel('m', 'Qué vemos', [['calor', 'Calentar y enfriar'], ['mezclar', 'Batir y mezclar'], ['fuerza', 'Moler y golpear']], m0), function (o) { var m = o.m || m0; var corte = function (L) { return p && p.desde != null ? L.slice(p.desde, p.hasta) : L; };
    if (m === 'calor') return corte([{ vis: olla('solido'), txt: 'Para <b>transformar</b> materiales hace falta <b>energía</b>. Empezamos con chocolate sólido.' }, { vis: olla('liquido', 'calor'), txt: 'Al <b>calentar</b>, el material recibe calor: se ablanda y se <b>derrite</b>. Ahora puede tomar la forma de un molde.' }, { vis: olla('solido', 'frio'), txt: 'Al <b>enfriar</b>, entrega calor y vuelve a endurecerse con la forma nueva.' }, { vis: tabla(['Al calentar…', '¿Vuelve atrás al enfriar?'], [['derretir chocolate o cera', 'sí, vuelve a ser sólido'], ['cocinar un huevo', 'no: cambió de forma permanente'], ['cocer arcilla en un horno', 'no: queda cerámica']]), txt: 'Algunos cambios se pueden <b>revertir</b> y otros <b>no</b>.' }, { vis: carta('🔥 El calor quema: se usa con una persona adulta, con mangos y guantes adecuados.'), txt: 'Con calor, primero la <b>seguridad</b>.' }]);
    if (m === 'mezclar') return [{ vis: bol(0, 200), txt: '<b>Mezclar</b> es juntar materiales y repartirlos.' }, { vis: bol(1, 40), txt: 'Al <b>revolver o batir</b> damos energía de movimiento: las partes se van repartiendo.' }, { vis: bol(2, 300), txt: 'Con más tiempo o más energía la mezcla queda <b>pareja</b>. Al batir claras, además, queda <b>aire adentro</b> y crece la espuma.' }, { vis: tabla(['', 'Con cuchara', 'Con batidora'], [['Energía', 'del cuerpo', 'eléctrica'], ['Tiempo', 'más', 'menos'], ['Cuidado', 'poco riesgo', 'no meter dedos ni cubiertos']]), txt: 'Cambia <b>de dónde sale la energía</b> y cuánto tardamos.' }];
    if (p && p.prod) { var rt = p.prod.rot; return [{ vis: molino(20, true, rt), txt: '<b>Moler</b> es triturar un sólido duro hasta dejarlo en partículas chicas. Empezamos con <b>' + rt[0] + '</b>.' }, { vis: anim(function (a) { return molino(a, false, rt); }, 0), txt: 'Las <b>muelas o los rodillos giran</b> y aplastan el material una y otra vez.' }, { vis: molino(200, false, rt), txt: 'Sale <b>' + rt[1] + '</b>: cambió el <b>tamaño</b> de las partes.' }, { vis: tabla(['Antes', 'Después de moler'], p.prod.filas), txt: 'En todos los casos entra un sólido y salen <b>partículas más chicas</b>.' }]; }
    return corte([{ vis: molino(20, true), txt: '<b>Moler</b> es triturar un sólido hasta dejarlo en partes chicas. La energía puede venir de una <b>persona</b>.' }, { vis: anim(function (a) { return molino(a, false); }, 0), txt: 'En un molino industrial la da un <b>motor</b>; antes también el viento, el agua o animales.' }, { vis: tabla(['Materia prima', 'Producto molido'], [['trigo', 'harina'], ['café en granos', 'café molido'], ['piedra caliza (y otros materiales)', 'se usa para fabricar cemento']]), txt: 'La molienda <b>cambia el tamaño</b>.' }, { vis: anim(OP.forja[3], 60), txt: 'En la <b>forja</b> se juntan dos energías: <b>calor</b> para ablandar el metal y <b>golpes</b> para darle forma.' }]); }); } };
  pr('energia_procesos', function (el, p, api) { var u = {}, Q = [['¿Qué hace falta para derretir la cera?', 'Darle calor', ['Enfriarla', 'Molerla']], ['¿Cuál de estos cambios NO vuelve atrás al enfriar?', 'Cocinar un huevo', ['Derretir chocolate', 'Derretir hielo']], ['Al batir claras, ¿qué queda adentro y hace crecer la espuma?', 'Aire', ['Harina', 'Hielo']], ['Para hacer harina a partir de trigo hay que…', 'Moler', ['Tejer', 'Plegar']], ['¿Qué dos formas de energía usa la forja?', 'Calor y golpes', ['Frío y soplidos', 'Luz y sonido']], ['Con una batidora eléctrica, ¿de dónde sale la energía?', 'De la electricidad', ['Del brazo solamente', 'Del frío']]];
    elegir(el, api, function () { var q = Q[rot(Q.length, u)]; return { cons: q[0], html: '', ops: mezclar([q[1]].concat(q[2])), ok: q[1], bien: '¡Bien! ' + q[1] + '.' }; }); });

  // ---------- 3) estructuras ----------
  function nudo(x, y) { return ci(x, y, 5.5, '#fff', C.osc); }
  function barra(a, b, c) { return ln(a[0], a[1], b[0], b[1], c || '#C98F55', 10, ' stroke-linecap="round"'); }
  // marco: 'cuadrado' se deforma al empujar; 'diagonal' y 'triangulo' no (con uniones que giran)
  function marco(tipo, push, x0, w, flecha) { x0 = x0 == null ? 110 : x0; w = w || 130; var d = tipo === 'cuadrado' ? push * w * .36 : 0, y0 = 182, h = w * .85, A = [x0, y0], Bp = [x0 + w, y0], Cc = [x0 + w + d, y0 - h + Math.abs(d) * .18], D = [x0 + d, y0 - h + Math.abs(d) * .18], s = '';
    if (tipo === 'triangulo') { var P = [x0 + w / 2, y0 - h]; s = barra(A, Bp) + barra(Bp, P) + barra(P, A) + nudo(A[0], A[1]) + nudo(Bp[0], Bp[1]) + nudo(P[0], P[1]); if (flecha) s += fl(P[0] - 62, P[1], P[0] - 12, P[1], C.coral, 4); return s; }
    s = barra(A, Bp) + barra(Bp, Cc) + barra(Cc, D) + barra(D, A) + (tipo === 'diagonal' ? barra(A, Cc, '#087E83') : '') + nudo(A[0], A[1]) + nudo(Bp[0], Bp[1]) + nudo(Cc[0], Cc[1]) + nudo(D[0], D[1]); if (flecha) s += fl(D[0] - 54, D[1], D[0] - 10, D[1], C.coral, 4); return s; }
  function suelo() { return rc(10, 188, 340, 10, '#A1887F', null, 2); }
  // papel como puente entre dos libros: 0 plano, 1 plegado, 2 tubos
  function puente(f, monedas) { var s = suelo() + rc(30, 118, 66, 70, '#7986CB', C.osc, 4) + rc(264, 118, 66, 70, '#7986CB', C.osc, 4), hunde = [Math.min(66, monedas * 22), Math.min(60, monedas * 3), Math.min(60, monedas * 5)][f], y = 112;
    if (f === 0) s += pa('M66,' + y + ' Q180,' + (y + hunde * 1.7) + ' 294,' + y, null, '#FDD835', 6);
    else if (f === 1) { var d = 'M66,' + y; for (var i = 1; i <= 19; i++) d += ' L' + (66 + i * 12) + ',' + ((i % 2 ? y - 14 : y) + hunde * Math.sin(Math.PI * i / 19) * .5).toFixed(1); s += pa(d, null, '#FDD835', 5); }
    else for (var j = 0; j < 8; j++) s += ci(82 + j * 28, y - 6 + hunde * Math.sin(Math.PI * (j + .5) / 8) * .6, 12, '#FFF59D', '#F9A825');
    for (var k = 0; k < monedas; k++) s += '<ellipse cx="180" cy="' + (y - 20 - k * 8 + [Math.min(66, monedas * 22) * .75, hunde * .5, hunde * .6][f]) + '" rx="22" ry="5" fill="#FFB300" stroke="#253638"/>';
    return hoja(s, 360, 210); }
  function viga(canto) { var y = 96, s = suelo() + pa('M52,188 L70,140 L88,188 Z', '#546E7A', C.osc, 2) + pa('M272,188 L290,140 L308,188 Z', '#546E7A', C.osc, 2);
    s += canto ? rc(56, 92, 248, 48, '#D7A86E', C.osc, 3) : pa('M56,128 Q180,186 304,128 L304,140 Q180,200 56,140 Z', '#D7A86E', C.osc, 2);
    var yy = canto ? 56 : 110; return hoja(s + rc(152, yy - 4, 56, 36, '#546E7A', C.osc, 4) + lab(180, yy + 20, 'peso', 'middle', '#fff') + lab(180, 28, canto ? 'tabla de canto: casi no se dobla' : 'tabla acostada: se dobla'), 360, 214); }
  // caja que se inclina: ¿vuelve o se cae? según si el peso queda sobre la base
  function inclinada(base, alto, ang, mudo) { var px = 180 + base / 2, py = 182, s = suelo() + g('rotate(' + ang + ' ' + px + ' ' + py + ')', rc(px - base, py - alto, base, alto, '#90CAF9', C.osc, 4) + ci(px - base / 2, py - alto / 2, 8, '#C2552E', C.osc));
    var q = rad(ang), gx = px + (-base / 2) * Math.cos(q) - (-alto / 2) * Math.sin(q), gy = py + (-base / 2) * Math.sin(q) + (-alto / 2) * Math.cos(q), cae = gx > px + .5;
    s += ln(gx, gy, gx, 196, C.coral, 2.5, ' stroke-dasharray="5 4"') + ln(px, 170, px, 204, C.osc, 2.5); if (!mudo) s += lab(180, 30, cae ? 'el peso quedó fuera de la base: se cae' : 'el peso cae sobre la base: vuelve', 'middle', cae ? '#A33F1D' : '#066A6E');
    return hoja(s, 360, 214); }
  function reparto(k) { var s = suelo();
    if (k === 0) s += rc(80, 80, 200, 14, '#D7A86E', C.osc, 3) + rc(92, 94, 16, 94, '#C98F55', C.osc, 2) + rc(252, 94, 16, 94, '#C98F55', C.osc, 2) + rc(150, 46, 60, 34, '#7986CB', C.osc, 4) + fl(180, 96, 112, 108, C.coral, 3) + fl(180, 96, 248, 108, C.coral, 3) + fl(100, 118, 100, 180, C.coral, 3) + fl(260, 118, 260, 180, C.coral, 3) + lab(180, 24, 'mesa: tablero → patas → piso');
    if (k === 1) s += pa('M50,188 Q180,36 310,188', null, '#8D6E63', 16) + rc(40, 82, 280, 14, '#B0BEC5', C.osc, 3) + rc(152, 52, 56, 28, '#E57373', C.osc, 6) + ci(164, 82, 6, C.osc) + ci(196, 82, 6, C.osc) + fl(124, 118, 78, 168, C.coral, 3) + fl(236, 118, 282, 168, C.coral, 3) + lab(180, 24, 'puente en arco: el peso baja a los apoyos');
    if (k === 2) s += pa('M124,188 L180,46 L236,188 M142,142 L218,142 M142,142 L200,98 M218,142 L160,98 M160,98 L200,98 M142,188 L218,142 M218,188 L142,142', null, '#546E7A', 6) + lab(180, 24, 'torre: barras en triángulo');
    return hoja(s, 360, 214); }
  T.marco = marco; T.inclinada = inclinada; T.suelo = suelo; T.puente = puente;
  ej('estructuras', function (el, p) { var m0 = (p && p.modo) || 'sostienen'; escena(el, sel('m', 'Qué vemos', [['sostienen', 'Estructuras que sostienen'], ['forma', 'La forma cambia la resistencia'], ['triangulos', 'Triángulos y refuerzos'], ['estable', 'Que no se caiga'], ['construir', 'Construir y probar']], m0), function (o) { var m = o.m || m0;
    if (m === 'sostienen') return [{ vis: reparto(0), txt: 'Una <b>estructura</b> sostiene peso y mantiene su forma. En una mesa, el peso pasa del tablero a las <b>patas</b> y de ahí al <b>piso</b>.' }, { vis: reparto(1), txt: 'En un <b>puente en arco</b>, la curva lleva el peso hacia los costados.' }, { vis: reparto(2), txt: 'Muchas <b>torres</b> usan barras formando triángulos: resisten con poco material.' }, { vis: tabla(['Parte', 'Función'], [['columna o pata', 'sostiene desde abajo'], ['viga o tablero', 'cruza un espacio y recibe peso'], ['base o cimiento', 'reparte y apoya en el suelo'], ['refuerzo', 'evita que se deforme']]), txt: 'Cada parte tiene un <b>trabajo</b>.' }];
    if (m === 'forma') return [{ vis: puente(0, 1), txt: 'Una hoja <b>plana</b> entre dos libros se hunde con muy poco peso.' }, { vis: puente(1, 2), txt: 'La <b>misma hoja plegada</b> en zigzag aguanta más.' }, { vis: puente(2, 3), txt: 'En forma de <b>tubos</b> también resiste más. No cambiamos el material: cambiamos la <b>forma</b>.' }, { vis: viga(false), txt: 'Con una tabla pasa algo parecido: <b>acostada</b>, se dobla bastante.' }, { vis: viga(true), txt: '<b>De canto</b> se dobla mucho menos. Importa <b>cómo se colocan las piezas</b>.' }, { vis: nota('Probalo: una hoja, dos libros y monedas. Cambiá una sola cosa por vez.'), txt: 'Para comparar bien: <b>mismo material, misma distancia</b>, y contamos cuántas monedas aguanta.' }];
    if (m === 'triangulos') return [{ vis: hoja(suelo() + marco('cuadrado', 0, 110, 130, true)), txt: 'Cuatro palitos unidos en las puntas con broches que <b>permiten girar</b>. Empujamos arriba…' }, { vis: hoja(suelo() + marco('cuadrado', 1, 110, 130, true)), txt: 'El <b>cuadrado se aplasta</b>: los lados no cambian de largo, pero los ángulos sí.' }, { vis: anim(function (a) { return hoja(suelo() + marco('cuadrado', Math.sin(rad(a)), 114, 130)); }, 40), txt: 'Puede moverse para un lado y para el otro.' }, { vis: hoja(suelo() + marco('triangulo', 1, 110, 130, true)), txt: 'El <b>triángulo no se deforma</b> sin que se doble o se rompa un lado o una unión.' }, { vis: hoja(suelo() + marco('diagonal', 1, 110, 130, true)), txt: 'Una <b>diagonal</b> divide el cuadrado en <b>dos triángulos</b>: queda firme. Eso es un <b>refuerzo</b>.' }];
    if (m === 'estable') return [{ vis: inclinada(110, 80, 26), txt: 'Un cuerpo tiene un punto donde se puede pensar concentrado su peso: el <b>centro de gravedad</b> (punto rojo). Esta caja <b>baja y ancha</b> se inclina…' }, { vis: inclinada(44, 128, 26), txt: 'Una caja <b>alta y angosta</b>, con la misma inclinación, se cae.' }, { vis: inclinada(44, 128, 8), txt: 'Inclinada menos, todavía vuelve: la línea del peso queda <b>dentro de la base</b>.' }, { vis: tabla(['Para que sea más estable', ''], [['base más ancha', 'cuesta más sacar el peso de la base'], ['peso más abajo', 'el centro de gravedad baja'], ['apoyos separados y firmes', 'no se mueve ni resbala']]), txt: 'Así se mejora la <b>estabilidad</b>.' }];
    return [{ vis: carta('🎯 <b>Reto:</b> una torre de papel de 30 cm que sostenga un libro.'), txt: 'Antes de construir, decimos <b>qué tiene que lograr</b> y con qué materiales.' }, { vis: reparto(2), txt: '<b>Boceto:</b> base ancha, columnas en tubo y triángulos.' }, { vis: tabla(['Prueba', 'Qué pasó', 'Cambio'], [['1', 'se torció', 'agregar diagonales'], ['2', 'se volcó', 'ensanchar la base'], ['3', 'sostuvo el libro', '—']]), txt: 'Probamos de a poco y <b>anotamos</b>. (Registro de ejemplo.)' }, { vis: carta('✅ ¿Sostiene el peso? · ¿No se vuelca? · ¿Usa poco material? · ¿Se puede mejorar?'), txt: 'Al final <b>evaluamos</b> con las condiciones del principio.' }]; }); });
  pr('estructuras', function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = rot(7, u);
      if (k < 2) { var cae = k === 0; return { cons: '¿Qué pasa si soltamos esta caja?', html: inclinada(cae ? 50 : 120, cae ? 128 : 70, cae ? 28 : 18, true), ops: ['Vuelve a su lugar', 'Se cae'], ok: cae ? 'Se cae' : 'Vuelve a su lugar', ayuda: 'Mirá si la línea punteada queda dentro o fuera de la base.', bien: cae ? '¡Sí! La línea del peso quedó fuera de la base.' : '¡Sí! La línea del peso quedó dentro de la base.' }; }
      var Q = [['¿Qué marco se deforma al empujarlo de costado, si las uniones pueden girar?', 'El cuadrado sin diagonal', ['El triángulo', 'El cuadrado con diagonal']], ['¿Cómo hacés firme un cuadrado de palitos?', 'Agrego una diagonal', ['Le saco un lado', 'Aflojo las uniones']], ['¿Qué hoja aguanta más monedas como puente?', 'La plegada en zigzag', ['La plana']], ['¿Cómo conviene poner una tabla para que se doble menos?', 'De canto', ['Acostada']], ['Para que un estante alto no se vuelque conviene…', 'Poner lo pesado abajo', ['Poner lo pesado arriba', 'Achicar la base']]][k - 2];
      return { cons: Q[0], html: '', ops: mezclar([Q[1]].concat(Q[2])), ok: Q[1], bien: '¡Bien! ' + Q[1] + '.' }; }); });

  // ---------- 4) procesos con seres vivos ----------
  function masa(h) { var s = pa('M96,70 L106,186 L254,186 L264,70', '#E3F2FD', C.osc, 3), top = 160 - h * 74; s += pa('M104,' + (top + 8) + ' Q180,' + (top - 26 * h - 6) + ' 256,' + (top + 8) + ' L253,184 L107,184 Z', '#FFE0B2', '#BF8040', 2); for (var i = 0; i < Math.round(h * 16); i++) s += ci(126 + (i * 41) % 110, top + 14 + (i * 29) % Math.max(10, 160 - top), 4 + i % 3, '#fff', '#BF8040'); return s; }
  function ferm(t) { var h = t < 10 ? .08 : t < 20 ? .4 : t <= 40 ? 1 : t < 50 ? .35 : 0; return hoja(masa(h) + lab(52, 60, t + ' °C', 'middle', null, 18) + lab(310, 110, h >= 1 ? 'sube bien' : h > .3 ? 'sube poco' : h > 0 ? 'casi no sube' : 'no sube', 'middle', h >= 1 ? '#066A6E' : '#A33F1D', 12), 360, 214); }
  function ruta(L) { return '<div class="tec-ruta">' + L.map(function (x, i) { return (i ? '<em>➜</em>' : '') + '<span><i>' + x[0] + '</i><b>' + x[1] + '</b></span>'; }).join('') + '</div>'; }
  M.biotecnologia = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var m0 = (p && p.modo) || 'alimentos'; escena(el, (p && (p.fijo || p.desde != null)) ? '' : sel('m', 'Dónde se usan', [['alimentos', 'En los alimentos'], ['campo', 'En el campo'], ['residuos', 'Con los residuos']], m0), function (o) { var m = o.m || m0; var corte = function (L) { return p && p.desde != null ? L.slice(p.desde, p.hasta) : L; };
    if (m === 'alimentos') return corte([{ vis: fila([['<div class="tec-emo">🔬</div>', 'Levaduras'], ['<div class="tec-emo">🦠</div>', 'Bacterias']]), txt: 'Los <b>microorganismos</b> son seres vivos tan chicos que se ven con microscopio. Muchos son útiles: en la <b>fermentación</b> consumen azúcares y producen otras sustancias.' }, { vis: ruta([['🌾', 'masa'], ['🔬', 'levadura'], ['🫧', 'gas'], ['🍞', 'pan esponjoso']]), txt: 'En el <b>pan</b>, la levadura produce <b>dióxido de carbono</b>: ese gas hace subir la masa.' }, { vis: ruta([['🥛', 'leche'], ['🦠', 'bacterias lácticas'], ['🧪', 'ácido láctico'], ['🥣', 'yogur']]), txt: 'En el <b>yogur</b>, unas bacterias producen <b>ácido láctico</b>, que espesa la leche y le da sabor ácido.' }, { vis: ferm(5), txt: 'Necesitan condiciones. Con <b>mucho frío</b> trabajan muy lento.' }, { vis: ferm(30), txt: 'Con temperatura <b>templada</b>, alimento y tiempo, la masa sube bien.' }, { vis: ferm(65), txt: 'Con <b>mucho calor</b> las levaduras mueren. Y la <b>higiene</b> evita que crezcan microorganismos dañinos. (Temperaturas orientativas.)' }]);
    if (m === 'campo') return corte([{ vis: ruta([['🌬️', 'nitrógeno del aire'], ['🦠', 'rizobios en la raíz'], ['🌱', 'la planta lo aprovecha']]), txt: 'Los <b>rizobios</b> viven en las raíces de las legumbres, como la soja o la alfalfa, y le acercan <b>nitrógeno</b>: hace falta menos fertilizante químico.' }, { vis: ruta([['🐛', 'oruga plaga'], ['🦠', 'una bacteria'], ['🥬', 'cultivo protegido']]), txt: '<b>Control biológico</b>: usar seres vivos contra plagas. Por ejemplo, <i>Bacillus thuringiensis</i> enferma a ciertas orugas.' }, { vis: ruta([['🌽', 'forraje picado'], ['📦', 'depósito cerrado'], ['🦠', 'fermentación'], ['🐄', 'alimento guardado']]), txt: 'En el <b>ensilado</b>, bacterias lácticas conservan el forraje para cuando no hay pasto fresco.' }, { vis: tabla(['Uso', 'Qué hace'], [['biofertilizante', 'microorganismos que ayudan al suelo y a la planta'], ['probiótico animal', 'ayuda a la digestión del ganado']]), txt: 'Son <b>seres vivos puestos a trabajar</b> en un proceso: eso también es tecnología.' }]);
    return [{ vis: ruta([['🍌', 'restos y hojas'], ['💨', 'aire y humedad'], ['🦠', 'descomponen'], ['🌱', 'compost']]), txt: '<b>Compostaje</b>: con <b>oxígeno</b> y humedad, los microorganismos convierten restos orgánicos en <b>abono</b>.' }, { vis: ruta([['💩', 'estiércol y restos'], ['🛢️', 'tanque sin oxígeno'], ['🔥', 'biogás'], ['🌱', 'abono']]), txt: '<b>Biodigestor</b>: <b>sin oxígeno</b>, otras bacterias producen <b>biogás</b> y abono. El biogás tiene metano, que es inflamable: hay que evitar fugas.' }, { vis: ruta([['🚰', 'agua cloacal'], ['🦠', 'bacterias consumen la materia'], ['🏞️', 'agua más limpia']]), txt: 'En las <b>depuradoras</b>, las bacterias consumen materia orgánica. El tratamiento tiene además otras etapas.' }, { vis: tabla(['', 'Compost', 'Biodigestor'], [['Oxígeno', 'sí', 'no'], ['Se obtiene', 'abono', 'biogás y abono']]), txt: 'La diferencia clave es el <b>oxígeno</b>.' }]; }); } };
  prCajas('biotecnologia', '¿En qué proceso entra cada cosa?', ['Alimentos', 'Campo', 'Residuos'], [['Hacer yogur', 0], ['Hacer subir el pan', 0], ['Rizobios en la soja', 1], ['Ensilado de forraje', 1], ['Compost', 2], ['Biodigestor', 2], ['Depurar agua cloacal', 2]]);

  var css = document.createElement('style');
  css.textContent = '.tec-ruta{display:flex;flex-wrap:wrap;gap:6px;align-items:center;justify-content:center;margin:18px 0}.tec-ruta span{display:flex;flex-direction:column;align-items:center;text-align:center;max-width:110px;padding:8px;border:2px solid #D7F0E9;border-radius:14px;background:#fff}.tec-ruta i{font-style:normal;font-size:2.2rem}.tec-ruta b{font-size:.86rem;line-height:1.2}.tec-ruta em{font-style:normal;color:#087E83;font-size:1.3rem}';
  document.head.appendChild(css);
  // =====================================================================================
  // Tecnología I, misiones 3 y 4 (30/11/2026)
  function pv(t, v) { return '<p class="nat-et">' + t + '</p>' + (v || ''); }
  function quiz(nombre, Q, dib) { pr(nombre, function (el, p, api) { var u = {}; elegir(el, api, function () { var q = Q[rot(Q.length, u)]; return { cons: q[0], html: q[3] != null && dib ? dib(q[3]) : '', ops: mezclar([q[1]].concat(q[2])), ok: q[1], ayuda: q[4] || 'Volvé a mirar el ejemplo.', bien: '¡Bien! ' + q[1] + '.' }; }); }); }
  function paso(nombre, fn) { M[nombre] = { tipo: 'ejemplo', pasos: true, render: function (el, p) { escena(el, '', function () { return fn(p || {}); }); } }; }

  // ---------- dureza y fragilidad: rayar y golpear ----------
  function rayar(marca, quien) { return hoja(rc(70, 120, 220, 50, quien === 'madera' ? '#D7A86E' : '#B3E5FC', C.osc, 4) + (marca ? ln(110, 142, 232, 142, C.osc, 3, ' stroke-dasharray="14 3"') : '') + pa('M236,142 L262,70 L284,78 Z', '#78909C', C.osc, 2) + lab(280, 58, 'punta de metal') + lab(180, 196, quien === 'madera' ? 'madera: ' + (marca ? 'queda rayada' : 'antes') : 'cerámica esmaltada: ' + (marca ? 'casi no se marca' : 'antes')), 360, 214); }
  function golpe(que) { var s = rc(20, 178, 320, 10, '#A1887F', null, 2);
    if (que === 'antes') s += rc(140, 132, 80, 46, '#FFCC80', C.osc, 6);
    else if (que === 'tiza') s += pa('M112,178 L130,150 L158,178 Z M170,178 L182,138 L206,178 Z M220,178 L248,158 L260,178 Z', '#FFFFFF', C.osc, 2);
    else s += pa('M110,178 Q124,158 180,164 Q236,158 252,178 Z', '#FFCC80', C.osc, 2);
    s += rc(150, 40, 62, 34, '#37474F', C.osc, 5) + rc(212, 50, 94, 14, '#8D6E63', C.osc, 4) + fl(180, 80, 180, 122, C.coral, 3);
    return hoja(s + lab(180, 206, que === 'antes' ? 'mismo golpe suave para los dos' : que === 'tiza' ? 'tiza: se parte en pedazos' : 'arcilla húmeda: se aplasta, no se parte'), 360, 214); }
  M.ensayo_golpe = { tipo: 'ejemplo', pasos: true, render: null };
  paso('ensayo_golpe', function () { return [
    { vis: pv('PRUEBA 1: RAYAR', rayar(false, 'madera')), txt: 'Para conocer una <b>propiedad</b> hacemos una prueba y miramos qué pasa. Primero: pasar la misma punta con la misma fuerza.' },
    { vis: pv('PRUEBA 1: RAYAR', rayar(true, 'madera')), txt: 'La <b>madera</b> queda marcada: ofrece <b>poca resistencia a que la rayen</b>.' },
    { vis: pv('PRUEBA 1: RAYAR', rayar(true, 'vidrio')), txt: 'La <b>cerámica esmaltada</b> casi no se marca: tiene <b>más dureza</b> que la madera.' },
    { vis: pv('PRUEBA 2: GOLPEAR', golpe('antes')), txt: 'Segunda prueba: un golpe suave.' },
    { vis: pv('PRUEBA 2: GOLPEAR', golpe('tiza')), txt: 'La <b>tiza</b> se parte sin cambiar antes de forma: es <b>frágil</b>.' },
    { vis: pv('PRUEBA 2: GOLPEAR', golpe('plastilina')), txt: 'La <b>arcilla húmeda</b> se aplasta y queda entera: no es frágil.' }]; });
  quiz('ensayo_golpe', [['Se le pasa la misma punta a dos materiales: A queda muy rayado y B no se marca. ¿Cuál tiene más dureza?', 'B', ['A', 'Los dos igual']], ['Una galletita seca se parte de golpe sin doblarse. ¿Qué propiedad muestra?', 'Fragilidad', ['Elasticidad', 'Plasticidad']], ['¿Qué propiedad se compara cuando se intenta rayar dos materiales?', 'La dureza', ['La elasticidad', 'El color']], ['Un material duro, ¿puede ser también frágil?', 'Sí, como una taza de cerámica', ['No, nunca', 'Solo si está caliente']], ['Para comparar bien dos materiales rayándolos hay que usar…', 'La misma punta y la misma fuerza', ['Una punta distinta en cada uno', 'Más fuerza en el que se quiera probar']]]);

  // ---------- elasticidad y plasticidad: estirar y soltar ----------
  function tira(largo, fuerza, col, nombre) { var x = 70; return hoja(rc(x - 20, 70, 20, 70, '#78909C', C.osc, 3) + rc(x, 94, largo, 22, col, C.osc, 8) + ln(x + 100, 56, x + 100, 160, C.osc, 1.5, ' stroke-dasharray="5 4"') + lab(x + 100, 48, 'largo del principio', 'middle', null, 11) + (fuerza ? fl(x + largo + 6, 105, x + largo + 54, 105, C.coral, 5) + lab(x + largo + 30, 90, 'tiramos', 'middle', '#A33F1D', 11) : '') + lab(180, 190, nombre), 360, 214); }
  M.ensayo_estirar = { tipo: 'ejemplo', pasos: true, render: null };
  paso('ensayo_estirar', function () { return [
    { vis: tira(100, false, '#4DB6AC', 'colita para el pelo, sin fuerza'), txt: 'Esta prueba tiene dos momentos: <b>estirar</b> y <b>soltar</b>. Empezamos con una colita para el pelo.' },
    { vis: tira(180, true, '#4DB6AC', 'colita para el pelo, estirada'), txt: 'Mientras tiramos, se alarga. Todavía no sabemos cómo se comporta: falta soltar.' },
    { vis: tira(100, false, '#4DB6AC', 'colita para el pelo, al soltar'), txt: 'Al soltar <b>vuelve a su forma</b>: eso es <b>elasticidad</b>.' },
    { vis: tira(180, true, '#FFAB91', 'cera tibia, estirada'), txt: 'Ahora estiramos con cuidado una tira de cera tibia.' },
    { vis: tira(178, false, '#FFAB91', 'cera tibia, al soltar'), txt: 'Al soltar <b>queda con la forma nueva</b>: eso es <b>plasticidad</b>.' },
    { vis: tabla(['Al soltar…', 'Propiedad'], [['vuelve a su forma', 'elasticidad'], ['conserva la forma nueva', 'plasticidad']]), txt: 'La diferencia se ve <b>después</b> de dejar de hacer fuerza. Todo material elástico tiene un límite: si se estira de más, se rompe o queda deformado.' }]; });
  pr('ensayo_estirar', function (el, p, api) { var u = {}, C2 = [['un resorte de lapicera', 1], ['una pulsera de silicona', 1], ['una pelotita de goma apretada', 1], ['un trozo de miga de pan amasada', 0], ['un clip de papel que abrimos', 0], ['un alambre fino que doblamos en forma de gancho', 0]]; elegir(el, api, function () { var q = C2[rot(C2.length, u)]; return { cons: 'Pensá en <b>' + q[0] + '</b>: hacés una fuerza suave y soltás. ¿Qué propiedad se nota más?', html: '', ops: ['Elasticidad', 'Plasticidad'], ok: q[1] ? 'Elasticidad' : 'Plasticidad', ayuda: '¿Vuelve a como estaba o queda cambiado?', bien: '¡Bien!' }; }); });

  // ---------- controlar un hilo: resistencia, grosor y color ----------
  function hilo(g2, estado) { var s = rc(60, 20, 240, 12, '#78909C', C.osc, 3);
    if (estado === 'cortado') s += ln(180, 32, 180, 74, '#7E57C2', 5) + ln(180, 112, 180, 132, '#7E57C2', 5) + lab(240, 98, 'se cortó ❌', 'middle', '#A33F1D', 14);
    else s += ln(180, 32, 180, 132, '#7E57C2', 5);
    s += rc(148, estado === 'cortado' ? 152 : 132, 64, 40, '#FFB74D', C.osc, 6) + lab(180, (estado === 'cortado' ? 152 : 132) + 26, g2 + ' g');
    if (estado === 'ok') s += lab(266, 98, 'aguanta ✅', 'middle', '#066A6E', 14);
    return hoja(s, 360, 214); }
  function grosor(parejo) { var d = parejo ? 'M30,100 L330,100' : 'M30,100 L110,100'; var s = pa(d, null, '#7E57C2', 10); if (!parejo) s += pa('M110,100 L190,100', null, '#7E57C2', 3) + pa('M190,100 L240,100', null, '#7E57C2', 10) + pa('M240,100 L280,100', null, '#7E57C2', 18) + pa('M280,100 L330,100', null, '#7E57C2', 10) + lab(150, 130, 'parte fina') + lab(262, 74, 'nudo grueso'); return hoja(s + lab(180, 180, parejo ? 'grosor parejo ✅' : 'grosor desparejo ❌'), 360, 214); }
  M.control_hilo = { tipo: 'ejemplo', pasos: true, render: null };
  paso('control_hilo', function () { var c = carta('📏 Criterio de ejemplo: cada hilo de la muestra tiene que aguantar <b>250 g</b> sin cortarse, ser parejo y no desteñir.'); return [
    { vis: c, txt: 'Antes de probar se escribe el <b>criterio</b>: qué tiene que pasar para aprobar.' },
    { vis: c + hilo(100, 'ok'), txt: '<b>Resistencia:</b> se cuelgan pesas de a poco. Con 100 g aguanta.' },
    { vis: c + hilo(250, 'ok'), txt: 'Con 250 g sigue entero: <b>cumple</b> la resistencia pedida.' },
    { vis: c + hilo(250, 'cortado'), txt: 'Otro hilo se corta antes de sostener los 250 g: <b>no cumple</b>.' },
    { vis: c + grosor(false), txt: '<b>Regularidad:</b> se mira el grosor a lo largo. Este tiene una parte fina y un nudo grueso.' },
    { vis: c + hoja(rc(60, 60, 100, 80, '#FFFFFF', C.osc, 6) + rc(200, 60, 100, 80, '#EDE7F6', C.osc, 6) + lab(110, 164, 'agua antes') + lab(250, 164, 'agua después') + lab(180, 196, 'tiñó el agua: destiñe ❌'), 360, 214), txt: '<b>Color:</b> se lava una muestra. Si el agua queda teñida, el hilo destiñe.' }]; });
  pr('control_hilo', function (el, p, api) { var u = {}; elegir(el, api, function () { var pide = [150, 350, 450][rot(3, u)], dif = [-100, 100, -50, 50][H.R(0, 3)], se = pide + dif; return { cons: 'Criterio: el hilo debe sostener <b>' + pide + ' g</b> sin cortarse. En la prueba se cortó al llegar a <b>' + se + ' g</b>. ¿Cumple?', html: hilo(se, 'cortado'), ops: ['Cumple', 'No cumple'], ok: se > pide ? 'Cumple' : 'No cumple', ayuda: '¿Llegó a sostener el peso pedido antes de cortarse?', bien: '¡Bien!' }; }); });

  // ---------- controlar una tela: tejido, medidas y color ----------
  var DEF = { agujero: 'Agujero', mancha: 'Mancha', nudo: 'Nudo', hilo: 'Hilo corrido' };
  function pano(L) { var s = rc(40, 24, 280, 150, '#90CAF9', C.osc, 4), i; for (i = 1; i < 14; i++) s += ln(40 + i * 20, 24, 40 + i * 20, 174, 'rgba(255,255,255,.55)', 2); for (i = 1; i < 8; i++) s += ln(40, 24 + i * 19, 320, 24 + i * 19, 'rgba(255,255,255,.55)', 2);
    L.forEach(function (q) { var x = q[1], y = q[2]; if (q[0] === 'agujero') s += ci(x, y, 12, '#FFFDF7', C.osc); if (q[0] === 'mancha') s += pa('M' + (x - 18) + ',' + y + ' q6,-20 22,-10 q22,2 12,16 q-8,16 -24,8 q-16,0 -10,-14 Z', '#8D6E63'); if (q[0] === 'nudo') s += ci(x, y, 7, '#283593', C.osc) + ci(x + 5, y - 4, 5, '#283593'); if (q[0] === 'hilo') s += pa('M' + (x - 34) + ',' + y + ' q17,-14 34,0 t34,0', null, '#FDD835', 4); }); return s; }
  M.control_tela = { tipo: 'ejemplo', pasos: true, render: null };
  paso('control_tela', function () { var T4 = [['agujero', 100, 70], ['nudo', 232, 60], ['mancha', 150, 135], ['hilo', 265, 128]]; var P = [{ vis: hoja(pano([]), 360, 214), txt: 'Una tela se revisa <b>extendida y con buena luz</b>, recorriéndola en orden para no saltear partes.' }];
    T4.forEach(function (q, i) { P.push({ vis: hoja(pano(T4.slice(0, i + 1)) + lab(180, 200, DEF[q[0]].toLowerCase()), 360, 214), txt: 'Defecto ' + (i + 1) + ': <b>' + DEF[q[0]].toLowerCase() + '</b>. ' + (q[0] === 'mancha' ? 'Es un problema de color: no quedó parejo.' : 'Es un problema del tejido.') }); });
    P.push({ vis: hoja(pano([]) + fl(40, 190, 320, 190, C.coral, 2.5) + fl(320, 190, 40, 190, C.coral, 2.5) + lab(180, 208, 'se pidió: 140 cm de ancho'), 360, 214), txt: 'También se <b>mide</b>: si el pedido era de 140 cm y mide menos de lo permitido, está fuera de medida aunque se vea perfecta.' }); return P; });
  pr('control_tela', function (el, p, api) { var u = {}, K = Object.keys(DEF); tocar(el, api, function () { var k = rot(4, u), pos = mezclar([[100, 70], [250, 70], [100, 135], [250, 135]]), L = K.map(function (n, i) { return [n, pos[i][0], pos[i][1]]; });
    var s = pano(L) + L.map(function (q, i) { return '<g class="nat-tap" data-t="' + i + '"><rect x="' + (q[1] - 42) + '" y="' + (q[2] - 28) + '" width="84" height="56" fill="transparent"/></g>'; }).join('');
    return { cons: 'En esta tela hay cuatro defectos. Tocá <b>' + { agujero: 'el agujero', mancha: 'la mancha', nudo: 'el nudo', hilo: 'el hilo corrido' }[K[k]] + '</b>.', svg: S(360, 200, s), ok: String(k), ayuda: 'Mirá la forma de cada defecto.', bien: '¡Sí! ' + DEF[K[k]] + '.' }; }); });

  // ---------- muestra, registro y decisión sobre un lote ----------
  function lote(sel2, malos) { var s = ''; for (var i = 0; i < 40; i++) { var x = 26 + (i % 10) * 32, y = 30 + Math.floor(i / 10) * 36, en = sel2 && i % 5 === 2, k = en ? (i - 2) / 5 : -1; s += em(x + 12, y + 14, '🧢', 20); if (en) s += rc(x - 2, y - 6, 29, 32, 'none', '#C2552E', 5); if (en && k < malos) s += tx(x + 24, y + 2, '✘', { a: 'middle', s: 16, w: 900, c: '#B71C1C' }); } return hoja(s + lab(180, 196, !sel2 ? 'lote: 40 gorros tejidos' : 'muestra: 8 gorros marcados'), 360, 214); }
  function planilla(n) { return tabla(['Dato', 'Se anota'], [['criterio', 'aprueba con 1 defectuoso como máximo'], ['muestra', '8 gorros de 40'], ['defectuosos', '2'], ['decisión', 'no sale: se revisa el lote']].slice(0, n)); }
  M.muestra_lote = { tipo: 'ejemplo', pasos: true, render: null };
  paso('muestra_lote', function () { return [
    { vis: lote(false, 0), txt: 'Un <b>lote</b> es un grupo de productos hechos en las mismas condiciones. Revisar todos puede tardar mucho, y algunas pruebas rompen el producto.' },
    { vis: lote(true, 0), txt: 'Por eso se elige una <b>muestra</b>: una parte del lote, tomada de distintos lugares.' },
    { vis: planilla(1), txt: 'El <b>criterio</b> se escribe antes: cuántos defectuosos se aceptan en la muestra. (Valores de ejemplo.)' },
    { vis: lote(true, 2), txt: 'Revisamos los 8 gorros: <b>2 tienen defectos</b>.' },
    { vis: planilla(3), txt: 'Se <b>registra</b> lo que se encontró, sin cambiar nada.' },
    { vis: planilla(4), txt: 'Se compara: 2 es más que el máximo de 1. El lote <b>no aprueba</b> y se revisa.' }]; });
  pr('muestra_lote', function (el, p, api) { var u = {}; elegir(el, api, function () { var max = [1, 2, 3][rot(3, u)], hay = Math.max(0, max + H.R(-1, 2)); return { cons: 'Criterio: el lote sale si en la muestra hay <b>' + max + ' defectuoso(s) como máximo</b>. Se encontraron <b>' + hay + '</b>. ¿Qué se decide?', html: '', ops: ['El lote sale', 'El lote se revisa'], ok: hay <= max ? 'El lote sale' : 'El lote se revisa', ayuda: '«Como máximo» incluye ese número.', bien: '¡Bien!' }; }); });

  // ---------- control biológico: vaquitas y pulgones ----------
  function hojaPlanta(pul, vaq) { var s = pa('M60,110 Q180,10 300,110 Q180,200 60,110 Z', '#A5D6A7', C.osc, 2.5) + ln(60, 110, 300, 110, '#2E7D32', 3), i; for (i = 0; i < pul; i++) s += ci(100 + (i * 47) % 165, 76 + (i * 31) % 72, 4.5, '#33691E', '#1B2A0F'); for (i = 0; i < vaq; i++) s += em(130 + i * 48, 90 + (i % 2) * 40, '🐞', 24); return s; }
  function conteo(L) { return tabla(['Control', 'Pulgones en la hoja'], L); }
  M.control_biologico = { tipo: 'ejemplo', pasos: true, render: null };
  paso('control_biologico', function () { return [
    { vis: hoja(hojaPlanta(6, 0) + lab(180, 204, 'pocos pulgones'), 360, 214), txt: 'Una <b>plaga</b> es una población que crece tanto que daña un cultivo. Acá aparecen pulgones, que chupan la savia.' },
    { vis: hoja(hojaPlanta(30, 0) + lab(180, 204, 'la plaga creció'), 360, 214), txt: 'Sin nada que los frene, se multiplican y la planta se debilita.' },
    { vis: hoja(hojaPlanta(30, 3) + lab(180, 204, 'llegan las vaquitas'), 360, 214), txt: '<b>Control biológico:</b> usar un ser vivo contra la plaga. Las <b>vaquitas de San Antonio</b> comen pulgones.' },
    { vis: hoja(hojaPlanta(5, 3) + lab(180, 204, 'quedan pocos'), 360, 214), txt: 'La plaga baja. No hace falta que desaparezca: alcanza con que no haga daño.' },
    { vis: conteo([['antes', '30'], ['una semana después', '12'], ['dos semanas después', '5']]), txt: 'Se <b>cuenta y registra</b> para saber si funcionó. (Números de ejemplo.)' },
    { vis: tabla(['Hay que mirar', ''], [['¿Ataca solo a lo que queremos?', 'se estudia antes de usarlo'], ['¿Cuánto tarda?', 'suele ser más lento que un químico'], ['¿Quién asesora?', 'una persona especialista']]), txt: 'También tiene <b>cuidados y límites</b>: no se suelta cualquier ser vivo en cualquier lugar.' }]; });
  quiz('control_biologico', [['En un invernadero sueltan un insecto que come a la plaga. ¿Cómo se llama esta práctica?', 'Control biológico', ['Ensilado', 'Compostaje']], ['¿Qué usa el control biológico para frenar una plaga?', 'Un ser vivo', ['Un veneno de fábrica', 'Una máquina cosechadora']], ['¿Cómo se sabe si el control funcionó?', 'Contando la plaga antes y después', ['Mirando el color del envase', 'Esperando sin anotar']], ['¿Qué conviene hacer antes de introducir un ser vivo contra una plaga?', 'Consultar si es seguro para ese ambiente', ['Soltar el primero que se consiga', 'Soltar la mayor cantidad posible']]]);

  // ---------- ensilado ----------
  function silo(nivel, tapado, estado) { var s = rc(20, 188, 320, 8, '#A1887F', null, 2) + pa('M80,50 L92,188 L268,188 L280,50', '#ECEFF1', C.osc, 3); if (nivel) { var y = 188 - nivel * 40; s += rc(94, y, 172, 186 - y, estado === 'fermenta' ? '#C5B358' : '#9CCC65', null, 4); for (var i = 0; i < nivel * 14; i++) s += ln(104 + (i * 37) % 150, y + 8 + (i * 17) % Math.max(8, 170 - y), 116 + (i * 37) % 150, y + 4 + (i * 17) % Math.max(8, 170 - y), '#558B2F', 2.5); } if (tapado) s += rc(72, 40, 216, 16, '#37474F', C.osc, 6); return s; }
  M.silo_forraje = { tipo: 'ejemplo', pasos: true, render: null };
  paso('silo_forraje', function () { return [
    { vis: hoja(silo(0) + em(180, 120, '🌿', 44) + lab(180, 30, '1. cortar y picar el forraje'), 360, 214), txt: 'El <b>forraje</b> es el alimento vegetal del ganado. Para guardarlo, primero se <b>corta y se pica</b>.' },
    { vis: hoja(silo(2) + lab(180, 30, '2. cargar'), 360, 214), txt: 'Se carga en el depósito.' },
    { vis: hoja(silo(3) + fl(140, 40, 140, 72, C.coral, 4) + fl(220, 40, 220, 72, C.coral, 4) + lab(180, 30, '3. apretar'), 360, 214), txt: 'Se <b>compacta</b> para sacar el aire.' },
    { vis: hoja(silo(3, true) + lab(180, 28, '4. cerrar sin dejar entrar aire'), 360, 214), txt: 'Se <b>tapa bien</b>: la falta de aire es una condición del proceso.' },
    { vis: hoja(silo(3, true, 'fermenta') + em(180, 140, '🦠', 34) + lab(180, 28, '5. fermentación'), 360, 214), txt: '<b>Bacterias lácticas</b> producen ácido láctico. El ambiente ácido frena a muchos microorganismos que arruinan el alimento.' },
    { vis: hoja(silo(3, true, 'fermenta') + em(316, 170, '🐄', 38) + lab(180, 28, '6. alimento guardado'), 360, 214), txt: 'Así se obtiene <b>ensilado</b>, para cuando no hay pasto fresco suficiente. Antes de darlo se revisa que esté en buen estado.' }]; });

  // ---------- compostera ----------
  function compost(o) { var s = rc(20, 188, 320, 8, '#A1887F', null, 2) + rc(96, 56, 168, 132, '#FFF8E1', C.osc, 6), i; var cap = o.capas || 0; for (i = 0; i < cap; i++) s += rc(100, 160 - i * 26, 160, 24, i % 2 ? '#A1C181' : '#C9A26B', null, 3);
    if (o.aire) s += [76, 112, 148].map(function (y) { return ci(96, y, 6, '#fff', C.osc) + ci(264, y, 6, '#fff', C.osc); }).join('') + fl(46, 112, 88, 112, '#1565C0', 3) + fl(314, 112, 272, 112, '#1565C0', 3) + lab(46, 100, 'aire', 'middle', '#1565C0');
    if (o.agua) s += rc(100, 150, 160, 36, '#64B5F6', null, 3) + lab(180, 172, 'charco');
    if (o.mal) s += em(142, 44, '💨', 26) + lab(220, 44, 'mal olor', 'middle', '#A33F1D');
    return hoja(s + lab(180, 210, o.pie || ''), 360, 218); }
  var CST = [{ capas: 4, aire: true, pie: 'equilibrada' }, { capas: 4, agua: true, mal: true, pie: 'empapada y sin aire' }, { capas: 4, pie: 'cerrada, sin agujeros' }];
  M.compostera = { tipo: 'ejemplo', pasos: true, render: null };
  paso('compostera', function () { return [
    { vis: compost({ pie: 'recipiente' }), txt: 'Una <b>compostera</b> es el lugar donde se juntan restos orgánicos para que se descompongan de manera controlada.' },
    { vis: compost({ capas: 2, pie: 'húmedos + secos' }), txt: 'Se combinan restos <b>húmedos</b> (cáscaras de verdura y fruta) con <b>secos</b> (hojas secas).' },
    { vis: compost({ capas: 4, aire: true, pie: 'con entradas de aire' }), txt: 'Los microorganismos necesitan <b>oxígeno</b>: agujeros y mezclar cada tanto.' },
    { vis: compost(CST[1]), txt: 'Con <b>demasiada agua</b> falta aire y aparece mal olor. Se agrega material seco y se mezcla.' },
    { vis: compost({ capas: 4, aire: true, pie: 'humedad de esponja escurrida' }), txt: 'La humedad justa se parece a una <b>esponja escurrida</b>.' },
    { vis: compost({ capas: 3, aire: true, pie: 'compost: oscuro y con olor a tierra' }), txt: 'Con tiempo se obtiene <b>compost</b>, que mejora el suelo. Después de tocarlo, lavarse las manos.' }]; });
  quiz('compostera', [['Mirá la compostera. ¿Qué conviene hacer?', 'Agregar material seco y mezclar', ['Echar más agua', 'Taparla del todo'], 1], ['Mirá la compostera. ¿Qué le falta?', 'Entradas de aire', ['Un pegamento', 'Más tapa'], 2], ['¿Qué necesitan los microorganismos del compost además de alimento y humedad?', 'Oxígeno', ['Falta total de aire', 'Pintura']], ['¿Cuál de estos es un resto seco para la compostera?', 'Hojas secas', ['Cáscara fresca de zapallo', 'Restos de lechuga']]], function (k) { return compost(CST[k]); });

  // ---------- biodigestor ----------
  function bio(n) { var s = rc(20, 188, 320, 8, '#A1887F', null, 2) + pa('M100,80 Q100,40 180,40 Q260,40 260,80 L260,176 L100,176 Z', '#ECEFF1', C.osc, 3);
    if (n >= 1) s += rc(30, 66, 44, 26, '#8D6E63', C.osc, 4) + pa('M74,80 L100,120', null, '#6D4C41', 8) + lab(52, 56, 'entran restos', 'middle', null, 11) + rc(103, 112, 154, 61, '#A1887F', null, 4);
    if (n >= 2) s += em(140, 150, '🦠', 22) + em(214, 144, '🦠', 22) + lab(180, 106, 'sin oxígeno', 'middle', '#066A6E', 12);
    if (n >= 3) s += [140, 175, 210].map(function (x) { return ci(x, 88, 6, '#FFF59D', C.osc); }).join('') + pa('M180,40 L180,22 L296,22 L296,84', null, '#FBC02D', 6) + em(296, 110, '🔥', 30) + lab(300, 140, 'biogás', 'middle', null, 12);
    if (n >= 4) s += pa('M260,164 L296,164', null, '#6D4C41', 8) + rc(296, 156, 44, 28, '#7CB342', C.osc, 4) + lab(316, 204, 'abono líquido', 'middle', null, 11);
    return hoja(s, 360, 214); }
  M.biodigestor = { tipo: 'ejemplo', pasos: true, render: null };
  paso('biodigestor', function () { return [
    { vis: bio(0), txt: 'Un <b>biodigestor</b> es un tanque <b>cerrado</b>: adentro no entra aire.' },
    { vis: bio(1), txt: 'Entran <b>restos orgánicos</b> mezclados con agua, por ejemplo estiércol.' },
    { vis: bio(2), txt: 'Hay microorganismos que trabajan <b>sin oxígeno</b> y descomponen esos restos.' },
    { vis: bio(3), txt: 'Se junta <b>biogás</b> en la parte de arriba. Tiene <b>metano</b>, que se puede quemar como combustible.' },
    { vis: bio(4), txt: 'Queda además un material que, tratado de forma adecuada, puede usarse como <b>abono</b>.' },
    { vis: bio(4) + carta('⚠️ El metano es inflamable: se controlan <b>fugas</b>, no se acerca fuego fuera del quemador y lo instala personal preparado.'), txt: 'Un proceso útil también exige <b>cuidados</b>.' }]; });
  quiz('biodigestor', [['¿Qué condición tiene el interior de un biodigestor?', 'No entra oxígeno', ['Entra mucho aire', 'Está abierto'], 4], ['¿Qué se junta en la parte de arriba?', 'Biogás', ['Agua potable', 'Aserrín'], 4], ['¿Qué componente del biogás se puede quemar?', 'Metano', ['Arena', 'Sal'], 4], ['¿Por qué hay que controlar las fugas?', 'Porque el gas es inflamable', ['Porque el gas es un abono', 'Porque entran hojas secas'], 4]], function (k) { return bio(k); });

  // ---------- depuradora ----------
  var DEPU = [['Rejas', 'frenan lo grande: trapos, plásticos, ramas'], ['Reposo', 'parte de la suciedad baja al fondo'], ['Tanque con aire', 'microorganismos comen materia orgánica'], ['Segundo reposo', 'los microorganismos agrupados bajan al fondo']];
  function depu(n) { var s = '', col = ['#8D6E63', '#A1887F', '#90A4AE', '#81C7D4', '#B3E5FC']; for (var i = 0; i < 4; i++) { var x = 12 + i * 87; if (i < n) { s += rc(x, 70, 70, 84, col[i + 1], C.osc, 5) + N.txw(x + 35, 178, DEPU[i][0], { a: 'middle', s: 11.5, w: 800 }, 11); if (i === 0) s += [20, 34, 48].map(function (d) { return ln(x + d, 72, x + d, 152, C.osc, 3); }).join(''); if (i === 1 || i === 3) s += rc(x + 3, 136, 64, 15, '#6D4C41', null, 3); if (i === 2) s += em(x + 24, 104, '🦠', 18) + em(x + 48, 130, '🦠', 18) + [18, 34, 52].map(function (d) { return ci(x + d, 146, 4, '#fff'); }).join(''); } else s += rc(x, 70, 70, 84, '#F5F5F5', C.gris, 5); if (i < 3) s += fl(x + 71, 110, x + 86, 110, C.osc, 3); } return hoja(s + lab(180, 40, 'agua cloacal ➜ agua tratada'), 360, 214); }
  M.depuradora = { tipo: 'ejemplo', pasos: true, render: null };
  paso('depuradora', function () { var P = [{ vis: depu(0), txt: 'El agua de las cloacas lleva suciedad. Una <b>planta depuradora</b> la trata por <b>etapas</b> antes de devolverla al ambiente. (Esquema simplificado.)' }]; DEPU.forEach(function (q, i) { P.push({ vis: depu(i + 1), txt: '<b>' + q[0] + '</b>: ' + q[1] + '.' }); }); P.push({ vis: depu(4) + carta('🚱 El agua que sale está más limpia, pero <b>no es para tomar</b> sin otros tratamientos y controles.'), txt: 'Según el uso, pueden hacer falta más etapas, como la desinfección.' }); return P; });
  // ---------- recorrido propio de un proceso con seres vivos y balance de ventajas y riesgos ----------
  M.cadena_viva = { tipo: 'ejemplo', pasos: true, render: null };
  paso('cadena_viva', function (p) { return (p.p || []).map(function (q) { return { vis: pv(q.rot || '', ruta(q.r)), txt: q.t }; }); });
  M.ventajas_riesgos = { tipo: 'ejemplo', pasos: true, render: null };
  paso('ventajas_riesgos', function (p) { var V = [], R2 = []; var P = [{ vis: carta('🔎 ' + p.caso), txt: 'Antes de decidir miramos <b>los dos lados</b> del proceso.' }];
    p.items.forEach(function (q) { (q[0] === 'v' ? V : R2).push(q[1]); var n = Math.max(V.length, R2.length), F = []; for (var i = 0; i < n; i++) F.push([V[i] ? '✅ ' + V[i] : '', R2[i] ? '⚠️ ' + R2[i] : '']); P.push({ vis: pv(p.caso, tabla(['Ventajas', 'Riesgos o dificultades'], F)), txt: q[2] }); });
    P.push({ vis: P[P.length - 1].vis + carta(p.fin[0]), txt: p.fin[1] }); return P; });

  // =====================================================================================
  // ENERGÍA: formas, conversión, eficiencia, fuentes, central, red y almacenamiento (Tecnología I, misión 5)
  function caja(x, y, w, h, ico, txt, on, col) { return rc(x, y, w, h, on ? (col || '#FFF3C4') : '#fff', C.osc, 10) + em(x + w / 2, y + h / 2 - 14, ico, 26) + (txt ? N.txw(x + w / 2, y + h - (txt.length > 13 ? 24 : 10), txt, { a: 'middle', s: 11, w: 800 }, 13) : ''); }

  var FORMAS = [['ELÉCTRICA', '🔌', 'un televisor la toma del enchufe', 'La energía <b>eléctrica</b> llega por los cables o sale de una pila hacia el circuito.'],
    ['TÉRMICA', '🔥', 'el calor de una plancha', 'La energía <b>térmica</b> la notamos como <b>calor</b>.'],
    ['LUMINOSA', '💡', 'la luz de una pantalla', 'La energía <b>luminosa</b> es la <b>luz</b>.'],
    ['MECÁNICA', '🚲', 'una rueda de bici que gira', 'La energía <b>mecánica</b> es la que tienen las cosas que se <b>mueven</b> o que están en altura.'],
    ['QUÍMICA', '🍎', 'la comida y la nafta', 'La energía <b>química</b> está <b>guardada</b> en alimentos, combustibles y baterías.']];
  M.formas_energia = { tipo: 'ejemplo', pasos: true, render: null };
  paso('formas_energia', function () { var P = FORMAS.map(function (f, i) { return { vis: pv('FORMA ' + (i + 1) + ' DE 5', hoja(caja(110, 20, 140, 92, f[1], f[0], true) + lab(180, 146, f[2], 'middle', null, 13), 360, 168)), txt: f[3] }; });
    P.push({ vis: pv('LAS CINCO JUNTAS', fila(FORMAS.map(function (f) { return ['<div class="tec-emo">' + f[1] + '</div>', f[0].toLowerCase()]; }))), txt: 'Un mismo objeto puede tener <b>más de una forma</b> a la vez. Una pantalla encendida da luz y además se entibia.' }); return P; });

  var CONV = { secador: ['secador de manos', '🌬️', ['⚡', 'eléctrica'], ['💨', 'mecánica: aire'], ['🔥', 'térmica: aire caliente']],
    cocina: ['hornalla a gas', '🍳', ['🧪', 'química: gas'], ['🔥', 'térmica'], ['💡', 'luminosa: llama']],
    dinamo: ['cargador a manivela', '🔋', ['✊', 'mecánica: tu mano'], ['⚡', 'eléctrica'], ['🔥', 'térmica']],
    timbre: ['timbre', '🔔', ['⚡', 'eléctrica'], ['🔔', 'mecánica: sonido'], null],
    tele: ['televisor', '📺', ['⚡', 'eléctrica'], ['💡', 'luz y sonido'], ['🔥', 'térmica']],
    calefon: ['calefón solar', '🚿', ['☀️', 'luminosa'], ['♨️', 'térmica: agua caliente'], null] };
  function conv(k, n) { var q = CONV[k], s = caja(132, 54, 96, 100, q[1], q[0], true, '#E3F2FD');
    if (n >= 1) s += caja(10, 66, 90, 76, q[2][0], q[2][1], true) + fl(103, 104, 128, 104, C.coral, 4) + lab(55, 52, 'ENTRA', 'middle', '#A33F1D', 13);
    if (n >= 2) s += caja(258, q[4] && n >= 3 ? 24 : 66, 94, 76, q[3][0], q[3][1], true, '#C8E6C9') + fl(232, 96, 255, q[4] && n >= 3 ? 70 : 104, '#2E7D32', 4) + lab(305, 16, 'SALE', 'middle', '#2E7D32', 13);
    if (n >= 3 && q[4]) s += caja(258, 112, 94, 76, q[4][0], q[4][1], true, '#ECEFF1') + fl(232, 118, 255, 146, C.gris, 4);
    return hoja(s, 360, 196); }
  M.conversor = { tipo: 'ejemplo', pasos: true, render: null };
  paso('conversor', function (p) { var P = []; (p.items || ['secador', 'cocina']).forEach(function (k) { var q = CONV[k];
      P.push({ vis: conv(k, 1), txt: 'Miramos un <b>' + q[0] + '</b>. Primera pregunta: ¿qué forma <b>entra</b>? La ' + q[2][1].split(':')[0] + '.' });
      P.push({ vis: conv(k, 2), txt: 'Segunda: ¿qué <b>sale</b> que nos interesa? ' + q[3][1].charAt(0).toUpperCase() + q[3][1].slice(1) + '.' });
      if (q[4]) P.push({ vis: conv(k, 3), txt: 'Además sale energía <b>' + q[4][1].split(':')[0] + '</b>. Conviene anotar <b>todas</b> las salidas.' }); }); return P; });

  // energía útil y perdida: barra que se abre en dos
  var UTIL = { cargador: ['licuadora', 200, 130, 'mueve las cuchillas', 'calor y ruido'], foco: ['velador', 50, 35, 'da luz', 'calor'], bomba: ['bomba de agua', 800, 480, 'sube el agua', 'calor, ruido y roce'], estufa: ['taladro', 600, 420, 'hace girar la mecha', 'calor y ruido'], radio: ['radio', 80, 20, 'produce sonido', 'calor'] };
  function barra(k, n, cuenta) { var q = UTIL[k], u = q[2], t = q[1], per = t - u, wu = 300 * u / t, s = lab(180, 24, q[0].toUpperCase(), 'middle', null, 14);
    s += rc(30, 40, 300, 34, '#FFD54F', C.osc, 5) + lab(180, 62, 'entran ' + t + ' J', 'middle', null, 13);
    if (n >= 1) s += rc(30, 104, wu, 34, '#81C784', C.osc, 5) + lab(30 + wu / 2, 126, u + ' J', 'middle', null, 13) + lab(30 + wu / 2, 156, 'útil: ' + q[3], 'middle', '#2E7D32', 11.5);
    if (n >= 2) s += rc(30 + wu, 104, 300 - wu, 34, '#B0BEC5', C.osc, 5) + lab(30 + wu + (300 - wu) / 2, 126, per + ' J', 'middle', null, 13) + lab(342, 176, 'no aprovechada: ' + q[4], 'end', '#455A64', 11.5);
    return hoja(s, 360, 190) + (cuenta ? carta(cuenta) : ''); }
  M.energia_util = { tipo: 'ejemplo', pasos: true, render: null };
  paso('energia_util', function (p) { var P = []; (p.items || ['cargador', 'radio']).forEach(function (k) { var q = UTIL[k];
      P.push({ vis: barra(k, 0), txt: 'A una <b>' + q[0] + '</b> le entran <b>' + q[1] + ' J</b>. El joule (J) es una unidad de energía.' });
      P.push({ vis: barra(k, 1), txt: '<b>' + q[2] + ' J</b> hacen lo que buscamos: es la <b>energía útil</b>.' });
      P.push({ vis: barra(k, 2), txt: 'El resto, ' + q[1] + ' − ' + q[2] + ' = <b>' + (q[1] - q[2]) + ' J</b>, sale como ' + q[4] + '. Las dos partes suman lo que entró.' }); }); return P; });

  M.eficiencia = { tipo: 'ejemplo', pasos: true, render: null };
  paso('eficiencia', function (p) { var k = p.caso || 'bomba', q = UTIL[k], r = Math.round(q[2] / q[1] * 100); return [
    { vis: barra(k, 2), txt: 'Queremos saber <b>qué parte</b> de lo que entra se aprovecha. Primero ubicamos los dos datos.' },
    { vis: barra(k, 2, 'eficiencia = energía útil ÷ energía que entra × 100'), txt: 'Arriba va la <b>útil</b>. Dividimos por <b>todo lo que entró</b>.' },
    { vis: barra(k, 2, q[2] + ' ÷ ' + q[1] + ' = ' + String(q[2] / q[1]).replace('.', ',')), txt: 'Hacemos la división: ' + q[2] + ' dividido ' + q[1] + '.' },
    { vis: barra(k, 2, String(q[2] / q[1]).replace('.', ',') + ' × 100 = ' + r + ' %'), txt: 'La eficiencia es <b>' + r + ' %</b>: de cada 100 J que entran, ' + r + ' son útiles.' },
    { vis: barra(k, 2, 'control: el resultado tiene que quedar entre 0 % y 100 %'), txt: 'Si te da más de 100 %, diste vuelta los datos: <b>nada entrega más energía útil que la que recibe</b>.' }]; });
  pr('eficiencia', function (el, p, api) { var u = {}, Q = [[250, 200, 'una amoladora'], [500, 300, 'un motor chico'], [80, 60, 'un parlante de prueba'], [900, 720, 'una afeitadora de prueba'], [40, 10, 'un farol'], [300, 270, 'un motor grande'], [60, 45, 'una lamparita']];
    elegir(el, api, function () { var q = Q[rot(Q.length, u)], r = Math.round(q[1] / q[0] * 100), O = [r + ' %']; [100 - r, Math.round(q[0] / q[1] * 100), r + 10, r - 5, r + 5].forEach(function (x) { if (O.length < 3 && O.indexOf(x + ' %') < 0 && x > 0) O.push(x + ' %'); });
      return { cons: 'A ' + q[2] + ' le entran ' + q[0] + ' J y entrega ' + q[1] + ' J útiles. ¿Qué eficiencia tiene?', html: '', ops: O, ok: r + ' %', ayuda: 'Útil ÷ entra × 100.', bien: '¡Bien! ' + q[1] + ' ÷ ' + q[0] + ' × 100 = ' + r + ' %.' }; }); });

  // dos casas: con y sin aislación
  function casa(x, aislada, n) { var s = pa('M' + x + ',90 L' + (x + 65) + ',44 L' + (x + 130) + ',90 Z', '#BF6B4A', C.osc, 2) + rc(x + 12, 90, 106, 80, aislada ? '#FFE0B2' : '#FFF3E0', C.osc, 2) + em(x + 65, 138, '🔥', 28);
    if (aislada) s += rc(x + 17, 95, 96, 70, 'none', '#2E7D32', 4);
    for (var i = 0; i < n; i++) { var P = [[x + 14, 108, x - 6, 96], [x + 116, 108, x + 136, 96], [x + 65, 66, x + 65, 28], [x + 14, 150, x - 6, 162], [x + 116, 150, x + 136, 162]][i]; s += fl(P[0], P[1], P[2], P[3], '#E64A19', 3.5); }
    return s + lab(x + 65, 190, aislada ? 'con aislación' : 'sin aislación', 'middle', null, 12.5); }
  M.casa_aislada = { tipo: 'ejemplo', pasos: true, render: null };
  paso('casa_aislada', function () { return [
    { vis: hoja(casa(115, false, 0), 360, 204), txt: 'En invierno queremos que el <b>calor se quede adentro</b> de la casa.' },
    { vis: hoja(casa(115, false, 5), 360, 204), txt: 'Si no está aislada, el calor <b>se escapa</b> por el techo, las paredes, las ventanas y las rendijas.' },
    { vis: hoja(casa(22, false, 5) + casa(208, true, 2), 360, 204), txt: 'Con burletes, cortinas gruesas y material aislante se escapa <b>menos calor</b>. Nunca se llega a cero.' },
    { vis: hoja(casa(22, false, 5) + casa(208, true, 2), 360, 204) + carta('Para la misma temperatura, la casa aislada necesita <b>menos energía</b>.'), txt: 'Ahorrar no es solo cambiar de artefacto: también es <b>evitar pérdidas</b>.' }]; });

  // ¿la fuente se repone?
  var FTE = [['☀️', 'sol', 1, 'El sol sigue llegando día tras día.'], ['🌬️', 'viento', 1, 'El viento vuelve a soplar de forma natural.'], ['🌊', 'agua de río', 1, 'El ciclo del agua vuelve a llenar los ríos.'], ['🌽', 'biomasa', 1, 'La <b>biomasa</b> es materia de plantas y restos de seres vivos: se repone si se produce y se usa con cuidado.'],
    ['🛢️', 'petróleo', 0, 'El petróleo tardó millones de años en formarse: lo gastamos mucho más rápido de lo que se forma.'], ['🔥', 'gas natural', 0, 'El gas natural es otro <b>combustible fósil</b>.'], ['🪨', 'carbón mineral', 0, 'El carbón mineral también es fósil.'], ['⚛️', 'uranio', 0, 'El uranio se saca de minas y no se repone. Se usa en las centrales nucleares.']];
  function dosCajas(n) { var s = rc(8, 36, 168, 178, '#E8F5E9', '#2E7D32', 10) + rc(184, 36, 168, 178, '#ECEFF1', '#546E7A', 10) + lab(92, 26, 'RENOVABLES', 'middle', '#2E7D32', 13) + lab(268, 26, 'NO RENOVABLES', 'middle', '#455A64', 13), a = 0, b = 0;
    FTE.slice(0, n).forEach(function (f) { var y = 60 + (f[2] ? a++ : b++) * 40, x = f[2] ? 34 : 210; s += em(x, y, f[0], 24) + lab(x + 22, y + 5, f[1], 'start', null, 12); }); return hoja(s, 360, 222); }
  M.fuentes_energia = { tipo: 'ejemplo', pasos: true, render: null };
  paso('fuentes_energia', function () { return [{ vis: dosCajas(0), txt: 'Para clasificar una fuente hacemos una pregunta: ¿<b>se repone</b> de forma natural al ritmo en que la usamos?' }].concat(FTE.map(function (f, i) { return { vis: dosCajas(i + 1), txt: f[3] }; })); });

  var IMP = [['☀️', 'Parque solar', 'no quema combustible al generar', 'no genera de noche y ocupa terreno'], ['🌬️', 'Parque eólico', 'no quema combustible al generar', 'depende del viento; puede afectar aves y hay ruido cerca'], ['🌊', 'Represa', 'permite regular cuánto genera', 'inunda terrenos y cambia el río'], ['🔥', 'Central a gas', 'genera cuando se la necesita', 'emite dióxido de carbono, un gas de efecto invernadero'], ['⚛️', 'Central nuclear', 'no emite dióxido de carbono al generar', 'deja residuos radiactivos y exige mucha seguridad']];
  function ficha(q, n) { return hoja(em(180, 34, q[0], 34) + lab(180, 74, q[1], 'middle', null, 15), 360, 88) + (n >= 1 ? carta('✅ <b>Ventaja:</b> ' + q[2]) : '') + (n >= 2 ? carta('⚠️ <b>Impacto o límite:</b> ' + q[3]) : ''); }
  M.impacto_fuente = { tipo: 'ejemplo', pasos: true, render: null };
  paso('impacto_fuente', function () { var P = []; IMP.forEach(function (q, i) { P.push({ vis: ficha(q, 1), txt: (i === 0 ? 'Cada fuente se mira con <b>dos preguntas</b>. Primero, qué ofrece. ' : 'Una ventaja: ') + q[1] + ' ' + q[2] + '.' }); P.push({ vis: ficha(q, 2), txt: 'Después, qué cuesta o qué la limita: ' + q[3] + '.' }); });
    P.push({ vis: pv('PARA COMPARAR', tabla(['Fuente', 'Ventaja', 'Impacto o límite'], IMP.map(function (q) { return [q[0] + ' ' + q[1], q[2], q[3]]; }))), txt: 'Ninguna queda sin segunda columna: <b>toda fuente tiene algún impacto o límite</b>.' }); return P; });
  quiz('impacto_fuente', [['¿Qué límite tiene un parque solar?', 'No genera de noche', ['Deja residuos radiactivos', 'Quema carbón para funcionar']], ['¿Qué impacto tiene una represa?', 'Inunda terrenos', ['Deja de funcionar cada noche', 'Deja residuos radiactivos']], ['¿Qué emite una central a gas al funcionar?', 'Dióxido de carbono', ['Solo vapor de agua', 'Ningún gas']], ['¿Qué problema deja una central nuclear?', 'Residuos radiactivos', ['Terrenos inundados por un embalse', 'Humo de carbón']], ['¿De qué depende un parque eólico?', 'De que haya viento', ['De que sea de día', 'De la cantidad de gas']], ['¿Cuál de estas frases es correcta?', 'Toda fuente tiene algún impacto o límite', ['Las renovables no tienen ningún impacto', 'Las no renovables no tienen ninguna ventaja']]]);

  // central: algo hace girar la turbina, y la turbina al generador
  var CEN = { termica: ['CENTRAL TÉRMICA', '♨️', 'vapor', 'Se calienta agua, por ejemplo quemando gas, y el <b>vapor</b> sale con fuerza.'], agua: ['CENTRAL HIDROELÉCTRICA', '🌊', 'agua que cae', 'El agua guardada en un embalse <b>cae</b> con fuerza.'], viento: ['PARQUE EÓLICO', '🌬️', 'viento', 'El <b>viento</b> empuja las palas.'] };
  function turbina(a) { var s = ''; for (var i = 0; i < 4; i++) s += g('rotate(' + (a + i * 90) + ' 165 100)', pa('M165,100 Q196,76 190,52 Q168,66 165,100 Z', '#4DB6AC', C.osc, 2)); return s + ci(165, 100, 10, '#fff', C.osc); }
  function central(k, n, a) { var q = CEN[k], s = caja(8, 62, 88, 78, q[1], q[2], true, '#E3F2FD') + turbina(a) + lab(165, 168, 'turbina', 'middle', null, 12);
    if (n >= 1) s += fl(100, 100, 128, 100, C.coral, 5);
    s += rc(246, 68, 66, 64, n >= 2 ? '#FFE082' : '#ECEFF1', C.osc, 8) + em(279, 100, '⚙️', 28) + lab(279, 168, 'generador', 'middle', null, 12) + ln(176, 100, 246, 100, C.osc, 7);
    if (n >= 3) s += fl(314, 100, 350, 100, '#F9A825', 5) + em(334, 76, '⚡', 24);
    return hoja(s, 360, 184); }
  function solar() { return hoja(em(60, 70, '☀️', 46) + fl(96, 78, 142, 96, '#F9A825', 5) + g('rotate(-18 190 112)', rc(146, 90, 92, 48, '#1565C0', C.osc, 3) + ln(176, 90, 176, 138, '#fff', 1.5) + ln(208, 90, 208, 138, '#fff', 1.5) + ln(146, 114, 238, 114, '#fff', 1.5)) + fl(244, 108, 316, 108, '#F9A825', 5) + em(332, 108, '⚡', 28) + lab(190, 176, 'panel solar: sin turbina', 'middle', null, 12.5), 360, 190); }
  M.central_electrica = { tipo: 'ejemplo', pasos: true, render: null };
  paso('central_electrica', function () { var P = []; Object.keys(CEN).forEach(function (k, i) { var q = CEN[k];
      P.push({ vis: pv(q[0], central(k, 1, 0)), txt: q[3] + (i === 0 ? ' Ese empuje llega a una rueda con paletas: la <b>turbina</b>.' : ' El empuje llega a la <b>turbina</b>.') });
      P.push({ vis: pv(q[0], anim(function (a) { return central(k, 3, a); }, 20)), txt: 'La turbina gira y hace girar al <b>generador</b>, que convierte ese <b>movimiento en electricidad</b>. Probá el botón Mover.' }); });
    P.push({ vis: pv('LA EXCEPCIÓN', solar()), txt: 'El <b>panel solar</b> convierte la luz <b>directamente</b> en electricidad: no tiene turbina ni generador que gire.' }); return P; });
  pr('central_electrica', function (el, p, api) { var u = {}, K = ['termica', 'agua', 'viento'];
    elegir(el, api, function () { var i = rot(6, u); if (i < 3) { var k = K[i]; return { cons: '¿Qué central muestra el dibujo?', html: anim(function (a) { return central(k, 3, a); }, 20), ops: mezclar(K.map(function (x) { return CEN[x][0].toLowerCase(); })), ok: CEN[k][0].toLowerCase(), ayuda: 'Mirá qué empuja a la turbina.', bien: '¡Bien! La empuja ' + CEN[k][2] + '.' }; }
      var Q = [['¿Qué pieza convierte el movimiento en electricidad?', 'El generador', ['La turbina sola', 'El embalse']], ['¿Qué hace la turbina?', 'Gira por el empuje y mueve al generador', ['Guarda la electricidad', 'Baja la tensión']], ['¿Cuál genera sin ninguna pieza que gire?', 'El panel solar', ['El parque eólico', 'La central térmica']]][i - 3];
      return { cons: Q[0], html: '', ops: mezclar([Q[1]].concat(Q[2])), ok: Q[1], ayuda: 'Volvé a mirar el recorrido.', bien: '¡Bien! ' + Q[1] + '.' }; }); });

  // red eléctrica: central → sube → líneas → baja → casas
  var RED = [['🏭', 'central'], ['🔼', 'sube tensión'], ['🗼', 'alta tensión'], ['🔽', 'baja tensión'], ['🏠', 'casas']];
  function red(n) { var s = ''; RED.forEach(function (q, i) { if (i < n) { s += caja(4 + i * 72, 44, 62, 82, q[0], '', true); s += N.txw(35 + i * 72, 148, q[1], { a: 'middle', s: 11, w: 800 }, 9); if (i) s += fl(-8 + i * 72, 84, 4 + i * 72, 84, C.coral, 3); } }); return hoja(s, 360, 186); }
  M.red_electrica = { tipo: 'ejemplo', pasos: true, render: null };
  paso('red_electrica', function () { return [
    { vis: red(1), txt: 'La electricidad suele generarse <b>lejos</b> de donde se usa.' },
    { vis: red(2), txt: 'Al salir, un <b>transformador sube la tensión</b> a un valor muy alto.' },
    { vis: red(3), txt: 'Viaja por las líneas de <b>alta tensión</b>. Para la misma potencia, con más tensión circula menos corriente y los cables <b>pierden menos energía en calor</b>.' },
    { vis: red(4), txt: 'Cerca de la ciudad, otro <b>transformador baja la tensión</b>.' },
    { vis: red(5), txt: 'Después se distribuye hasta las <b>casas</b>.' },
    { vis: red(5) + carta('⛔ Las líneas, postes y transformadores no se tocan ni se trepan: la tensión puede matar.'), txt: 'En cada tramo hay <b>alguna pérdida</b>. Y toda esta instalación la trabaja solo personal preparado.' }]; });

  // almacenar: batería y bombeo
  function bateria(carga, noche, entra, sale) { var s = em(48, 54, noche ? '🌙' : '☀️', 38) + rc(140, 52, 80, 112, '#fff', C.osc, 8) + rc(164, 42, 32, 10, C.osc, null, 2) + rc(146, 158 - carga * 100, 68, carga * 100, '#81C784', null, 3) + em(312, 116, '🏠', 40) + lab(180, 190, 'batería: energía química', 'middle', null, 12);
    if (entra) s += fl(72, 76, 134, 96, '#F9A825', 5) + lab(82, 122, 'carga', 'middle', null, 12);
    if (sale) s += fl(226, 108, 280, 116, '#F9A825', 5) + lab(254, 94, 'entrega', 'middle', null, 12);
    return hoja(s, 360, 204); }
  function bombeo(arriba, sube, baja) { var s = rc(26, 36, 120, 54, '#ECEFF1', C.osc, 4) + rc(30, 86 - arriba * 46, 112, arriba * 46, '#4FC3F7', null, 2) + rc(214, 130, 120, 54, '#ECEFF1', C.osc, 4) + rc(218, 180 - (1 - arriba) * 46, 112, (1 - arriba) * 46, '#4FC3F7', null, 2) + lab(86, 26, 'embalse de arriba', 'middle', null, 12) + lab(274, 202, 'embalse de abajo', 'middle', null, 12) + pa('M146,80 L214,146', null, '#546E7A', 9) + em(180, 112, '⚙️', 30);
    if (sube) s += fl(236, 118, 172, 56, '#1565C0', 5) + lab(278, 84, 'sobra energía:', 'middle', null, 12) + lab(278, 100, 'se bombea', 'middle', null, 12);
    if (baja) s += fl(132, 112, 190, 170, '#1565C0', 5) + lab(80, 134, 'hace falta:', 'middle', null, 12) + lab(80, 150, 'cae y genera', 'middle', null, 12);
    return hoja(s, 360, 212); }
  M.almacenar_energia = { tipo: 'ejemplo', pasos: true, render: null };
  paso('almacenar_energia', function () { return [
    { vis: pv('BATERÍA · MEDIODÍA', bateria(.35, false, true, false)), txt: 'Al mediodía los paneles dan <b>más de lo que se usa</b>. Lo que sobra carga la batería.' },
    { vis: pv('BATERÍA · TARDE', bateria(.9, false, true, false)), txt: 'Adentro la energía queda guardada como <b>energía química</b>.' },
    { vis: pv('BATERÍA · NOCHE', bateria(.45, true, false, true)), txt: 'De noche la batería vuelve a entregar <b>electricidad</b>. La carga baja.' },
    { vis: pv('BOMBEO · SOBRA ENERGÍA', bombeo(.35, true, false)), txt: 'Otra forma: con la electricidad que sobra se <b>bombea agua hacia arriba</b>.' },
    { vis: pv('BOMBEO · HACE FALTA', bombeo(.75, false, true)), txt: 'Cuando se necesita, el agua <b>baja</b>, mueve la turbina y se vuelve a generar.' },
    { vis: carta('⚖️ En guardar y en recuperar siempre <b>se pierde una parte</b>, y la capacidad tiene un límite.'), txt: 'Almacenar permite usar la energía en un <b>momento distinto</b> del que se generó.' }]; });
})();
