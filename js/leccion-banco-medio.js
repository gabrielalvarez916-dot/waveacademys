/* BANCO DE LA LECCIÓN INTERACTIVA · NIVEL MEDIO (primaria, sobre todo 1.º a 3.º): Lengua, Naturales, Sociales, Inglés, Tecnología y Formación Ciudadana.
   Mismo banco que js/leccion-banco*.js (SOLO lección, separado del de actividades). Todo con dibujos grandes y poco texto;
   con p.may: true (por defecto en 1.º y 2.º) se escribe en IMPRENTA MAYÚSCULA. Cada ejemplo es PASO A PASO y cada uno tiene su práctica (_x).
   Para 4.º a 6.º se usan además los motores de secundaria que encajan (ver docs/banco-leccion.md, "Nivel Medio"). */
(function () {
  'use strict';
  var B = window.WaveLeccionBanco; if (!B || !B._h || !B._h.nat) return;
  var H = B._h, M = B.motores, N = H.nat, R = H.R, pick = H.pick, mezclar = H.mezclar;
  var escena = H.escena, respuesta = H.respuesta, cajas = H.cajas, C = N.C, S = N.S, tx = N.tx, ln = N.ln, fl = N.fl, ci = N.ci, rc = N.rc, em = N.em, sel = N.sel, otro = N.otro, elegir = N.elegir, ordenar = N.ordenar, tocar = N.tocar;
  function U(p, t) { return p && p.may ? String(t).toUpperCase() : t; }
  function UP(p, P) { if (p && p.may) P.forEach(function (x) { x.txt = String(x.txt).toUpperCase(); }); return P; }
  function card(t, cls) { return '<div class="md-card ' + (cls || '') + '">' + t + '</div>'; }
  function fila(h) { return '<div class="md-fila">' + h + '</div>'; }
  function ficha(e, t, cls) { return '<span class="md-f ' + (cls || '') + '"><i>' + e + '</i><b>' + t + '</b></span>'; }
  function hablar(t, en) { try { var u = new SpeechSynthesisUtterance(t); u.lang = en ? 'en-US' : 'es-AR'; u.rate = 0.85; speechSynthesis.cancel(); speechSynthesis.speak(u); } catch (_) {} }
  var NOMBRES = ['Sofía', 'Juan', 'Tomás', 'Lucía'];
  function frase(t) { var cap = true; return String(t).split(/(<[^>]+>)/).map(function (seg) { if (seg.charAt(0) === '<') return seg; var o = ''; seg = seg.toLowerCase(); for (var i = 0; i < seg.length; i++) { var ch = seg[i]; if (cap && /[a-záéíóúñ]/.test(ch)) { o += ch.toUpperCase(); cap = false; } else o += ch; if (/[.!?]/.test(ch)) cap = true; } return o; }).join('').replace(/°c\b/g, '°C').replace(/\b(sofía|juan|tomás|lucía)\b/g, function (m) { return m.charAt(0).toUpperCase() + m.slice(1); }); }
  function SC(P) { P.forEach(function (x) { x.txt = frase(x.txt); }); return P; }
  H.medio = { U: U, card: card, fila: fila, ficha: ficha, hablar: hablar };
  function quitarTildes(s) { return s.normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/Ñ/g, 'Ñ'); }

  // ================================================== LENGUA ==================================================
  var PAL = [['ABEJA', '🐝'], ['ÁRBOL', '🌳'], ['AVIÓN', '✈️'], ['ELEFANTE', '🐘'], ['ESTRELLA', '⭐'], ['ESCOBA', '🧹'], ['ISLA', '🏝️'], ['IMÁN', '🧲'], ['IGLESIA', '⛪'], ['OSO', '🐻'], ['OJO', '👁️'], ['OVEJA', '🐑'], ['UVA', '🍇'], ['UNICORNIO', '🦄'], ['UÑA', '💅'],
    ['MANO', '✋'], ['MONO', '🐒'], ['MOTO', '🏍️'], ['MANZANA', '🍎'], ['PATO', '🦆'], ['PERRO', '🐶'], ['PELOTA', '⚽'], ['PEZ', '🐟'], ['SOL', '☀️'], ['SAPO', '🐸'], ['SILLA', '🪑'], ['LUNA', '🌙'], ['LEÓN', '🦁'], ['LIBRO', '📖'], ['TORTUGA', '🐢'], ['TOMATE', '🍅'], ['TAZA', '☕'],
    ['NUBE', '☁️'], ['NARIZ', '👃'], ['NIDO', '🪺'], ['DADO', '🎲'], ['DEDO', '☝️'], ['DELFÍN', '🐬'], ['CASA', '🏠'], ['CAMA', '🛏️'], ['COCO', '🥥'], ['FOCA', '🦭'], ['FLOR', '🌸'], ['FUEGO', '🔥'], ['BARCO', '⛵'], ['BOTA', '👢'], ['BALLENA', '🐳'],
    ['RATÓN', '🐭'], ['ROSA', '🌹'], ['RELOJ', '⌚'], ['GATO', '🐱'], ['GALLINA', '🐔'], ['GLOBO', '🎈'], ['JIRAFA', '🦒'], ['JABÓN', '🧼'], ['JUGUETE', '🧸'], ['VACA', '🐄'], ['VELA', '🕯️'], ['VASO', '🥤'], ['PIÑA', '🍍'], ['ARAÑA', '🕷️'], ['MOÑO', '🎀'],
    ['LLAVE', '🔑'], ['LLUVIA', '🌧️'], ['LLAMA', '🦙'], ['HELADO', '🍦'], ['HUEVO', '🥚'], ['HOJA', '🍃'], ['KIWI', '🥝'], ['KOALA', '🐨'], ['QUESO', '🧀'], ['YOYÓ', '🪀'], ['ZAPATO', '👞'], ['ZORRO', '🦊'], ['ZANAHORIA', '🥕'], ['CHOCOLATE', '🍫'], ['CHALECO', '🦺'], ['WAFLE', '🧇']];
  var LETRAS = ['A', 'E', 'I', 'O', 'U', 'M', 'P', 'S', 'L', 'T', 'N', 'D', 'C', 'F', 'B', 'R', 'G', 'J', 'V', 'Ñ', 'LL', 'H', 'K', 'Q', 'Y', 'Z', 'CH'];
  function base(w) { return quitarTildes(w); }
  function empieza(w, l) { var b = base(w); if (l === 'C' && /^CH/.test(b)) return false; if (l === 'L' && /^LL/.test(b)) return false; return b.indexOf(l) === 0 && !(l === 'Ñ'); }
  function tiene(w, l) { var b = base(w); return l === 'Ñ' ? b.indexOf('Ñ') > 0 : b.slice(1).indexOf(l) >= 0 && !(l === 'C' && b.slice(1).indexOf('CH') >= 0 && b.slice(1).replace(/CH/g, '').indexOf('C') < 0) && !(l === 'L' && b.slice(1).replace(/LL/g, '').indexOf('L') < 0); }
  function marcar(w, l) { var b = base(w), out = '', i = 0; while (i < w.length) { if (b.substr(i, l.length) === l && !(l === 'C' && b[i + 1] === 'H') && !(l === 'L' && (b[i + 1] === 'L' || b[i - 1] === 'L') && l.length === 1)) { out += '<u>' + w.substr(i, l.length) + '</u>'; i += l.length; } else { out += w[i]; i++; } } return out; }
  // Hay otro «letras» en el banco de Avanzado: si el contenido es de ese, se usa ese.
  var LETRAS_NUMEROS = M.letras;
  M.letras = { tipo: 'ejemplo', pasos: true, render: function (el, p, api) {
    if (p && p.modo && LETRAS_NUMEROS) return LETRAS_NUMEROS.render(el, p, api);
    var L = p.letras && p.letras.length ? p.letras : LETRAS;
    escena(el, sel('l', 'Letra', L.map(function (l) { return [l, l]; }), L[0]), function (o) { var l = o.l || L[0], ini = PAL.filter(function (q) { return empieza(q[0], l); }), med = PAL.filter(function (q) { return tiene(q[0], l); }).slice(0, 3), P = [], lw = l.length > 1 ? l[0] + l.slice(1).toLowerCase() : l;
      P.push({ vis: '<div class="md-letra"><b>' + l + '</b><b>' + l.toLowerCase() + '</b><b class="md-cur">' + lw + ' ' + l.toLowerCase() + '</b></div>', txt: 'ESTA ES LA <b>' + l + '</b>. LA ESCRIBIMOS GRANDE (MAYÚSCULA) Y CHICA (MINÚSCULA).' });
      if (ini.length) P.push({ vis: fila(ini.slice(0, 3).map(function (q) { return ficha(q[1], marcar(q[0], l)); }).join('')), txt: 'ESTAS PALABRAS <b>EMPIEZAN</b> CON ' + l + '. DECILAS EN VOZ ALTA Y ESCUCHÁ EL SONIDO DEL PRINCIPIO.' });
      if (med.length) P.push({ vis: fila(med.map(function (q) { return ficha(q[1], marcar(q[0], l)); }).join('')), txt: 'LA ' + l + ' TAMBIÉN APARECE <b>ADENTRO</b> DE OTRAS PALABRAS.' });
      var w = (ini[0] || med[0] || PAL[0]); P.push({ vis: '<div class="md-tren">' + w[0].split('').map(function (c) { return '<span class="' + (base(c) === l[0] ? 'on' : '') + '">' + c + '</span>'; }).join('') + '</div><div class="md-emo">' + w[1] + '</div>', txt: 'BUSCÁ LA ' + l + ' EN ' + w[0] + ': ESTÁ PINTADA.' });
      return P; });
  } };
  M.letras_x = { tipo: 'ejercicio', render: function (el, p, api) { var L = p.letras && p.letras.length ? p.letras : LETRAS, u = {};
    elegir(el, api, function () { var cand = L.filter(function (l) { return PAL.some(function (q) { return empieza(q[0], l); }); }), l = cand[N.rot(cand.length, u)], ok = pick(PAL.filter(function (q) { return empieza(q[0], l); }));
      if ((p.modo || pick(['inicial', 'dibujo'])) === 'inicial') { var otras = mezclar(cand.filter(function (x) { return x !== l; })).slice(0, 2); return { cons: '¿CON QUÉ LETRA EMPIEZA?', html: '<div class="md-emo">' + ok[1] + '</div>', ops: mezclar([l].concat(otras)), ok: l, ayuda: 'DECÍ ' + ok[0] + ' DESPACIO: EMPIEZA CON ' + l + '.', bien: '¡SÍ! ' + ok[0] + ' EMPIEZA CON ' + l + '.' }; }
      var malas = mezclar(PAL.filter(function (q) { return !empieza(q[0], l) && base(q[0])[0] !== l[0]; })).slice(0, 2), fx = function (q) { return q[1] + ' ' + q[0]; };
      return { cons: 'TOCÁ EL DIBUJO QUE EMPIEZA CON <b>' + l + '</b>.', ops: mezclar([fx(ok)].concat(malas.map(fx))), ok: fx(ok), ayuda: 'DECÍ CADA PALABRA Y ESCUCHÁ CÓMO EMPIEZA.', bien: '¡SÍ! ' + ok[0] + '.' }; });
  } };

  var SIL = [['MA-NO', '✋'], ['PE-LO-TA', '⚽'], ['SOL', '☀️'], ['CA-SA', '🏠'], ['MA-RI-PO-SA', '🦋'], ['TO-MA-TE', '🍅'], ['GA-TO', '🐱'], ['ZA-PA-TO', '👞'], ['LU-NA', '🌙'], ['E-LE-FAN-TE', '🐘'], ['PA-TO', '🦆'], ['TOR-TU-GA', '🐢'], ['FLOR', '🌸'], ['ES-TRE-LLA', '⭐'],
    ['BAR-CO', '⛵'], ['CO-CO-DRI-LO', '🐊'], ['PE-RRO', '🐶'], ['MAN-ZA-NA', '🍎'], ['NU-BE', '☁️'], ['JI-RA-FA', '🦒'], ['PEZ', '🐟'], ['PI-ÑA', '🍍'], ['HE-LA-DO', '🍦'], ['CA-MIÓN', '🚚'], ['TREN', '🚂'], ['BI-CI-CLE-TA', '🚲'], ['RA-TÓN', '🐭'], ['GLO-BO', '🎈']];
  M.silabas = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.palabras && p.palabras.length ? SIL.filter(function (s) { return p.palabras.indexOf(s[0].replace(/-/g, '')) >= 0; }) : SIL; if (!L.length) L = SIL;
    escena(el, sel('w', 'Palabra', L.map(function (s, i) { return [i, s[0].replace(/-/g, '')]; }), 0), function (o) { var s = L[+(o.w || 0)] || L[0], sl = s[0].split('-'), P = [];
      P.push({ vis: '<div class="md-emo">' + s[1] + '</div><p class="md-big">' + sl.join('') + '</p>', txt: 'VAMOS A DECIR <b>' + sl.join('') + '</b> DESPACIO, DANDO UN APLAUSO EN CADA GOLPE DE VOZ.' });
      sl.forEach(function (_, k) { P.push({ vis: '<div class="md-sil">' + sl.map(function (x, j) { return '<span class="' + (j <= k ? 'on' : '') + '">' + (j <= k ? x : '?') + '<i>' + (j <= k ? '👏' : '') + '</i></span>'; }).join('') + '</div>', txt: 'GOLPE ' + (k + 1) + ': <b>' + sl[k] + '</b>. 👏' }); });
      P.push({ vis: '<div class="md-sil">' + sl.map(function (x) { return '<span class="on">' + x + '</span>'; }).join('') + '</div><p class="md-big">' + sl.length + ' 👏</p>', txt: sl.join('') + ' TIENE <b>' + sl.length + (sl.length === 1 ? ' SÍLABA' : ' SÍLABAS') + '</b>: CADA GOLPE DE VOZ ES UNA SÍLABA.' });
      return P; });
  } };
  // Hay otro «silabas_x» en el banco de Avanzado: si el contenido es de ese, se usa ese.
  var SILABAS_PROPIA = M.silabas_x;
  M.silabas_x = { tipo: 'ejercicio', render: function (el, p, api) {
    if (p && p.items && SILABAS_PROPIA) return SILABAS_PROPIA.render(el, p, api);
    var u = {}, modo = p.modo || 'contar';
    if (modo === 'armar') { ordenar(el, api, function () { var s = SIL.filter(function (x) { return x[0].indexOf('-') > 0; }), w = s[N.rot(s.length, u)]; return { cons: 'ARMÁ LA PALABRA: TOCÁ LAS SÍLABAS EN ORDEN.', html: '<div class="md-emo">' + w[1] + '</div>', items: w[0].split('-'), bien: '¡MUY BIEN! ' + w[0].replace(/-/g, '') + '.' }; }); return; }
    elegir(el, api, function () { var w = SIL[N.rot(SIL.length, u)], n = w[0].split('-').length; return { cons: '¿CUÁNTAS SÍLABAS TIENE? APLAUDÍ AL DECIRLA.', html: '<div class="md-emo">' + w[1] + '</div><p class="md-big">' + w[0].replace(/-/g, '') + '</p>', ops: ['1', '2', '3', '4'], ok: String(n), ayuda: 'DECILA DESPACIO: ' + w[0].replace(/-/g, ' - ') + '.', bien: '¡SÍ! ' + w[0] + ': ' + n + ' 👏' }; });
  } };

  M.armar_palabra = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = PAL.filter(function (q) { return q[0].length <= 6 && !/[ÁÉÍÓÚ]/.test(q[0]); });
    escena(el, sel('w', 'Palabra', L.map(function (q, i) { return [i, q[0]]; }), 0), function (o) { var w = L[+(o.w || 0)] || L[0], ls = w[0].split(''), P = [];
      P.push({ vis: '<div class="md-emo">' + w[1] + '</div><div class="md-tren">' + ls.map(function () { return '<span class="vac">_</span>'; }).join('') + '</div>', txt: 'QUEREMOS ESCRIBIR ' + w[0] + '. TIENE ' + ls.length + ' LETRAS: ' + ls.length + ' LUGARES.' });
      ls.forEach(function (c, k) { P.push({ vis: '<div class="md-emo">' + w[1] + '</div><div class="md-tren">' + ls.map(function (x, j) { return j <= k ? '<span class="' + (j === k ? 'on' : '') + '">' + x + '</span>' : '<span class="vac">_</span>'; }).join('') + '</div>', txt: k === 0 ? 'EMPIEZA CON <b>' + c + '</b>.' : k === ls.length - 1 ? 'Y TERMINA CON <b>' + c + '</b>. ¡LISTO: ' + w[0] + '!' : 'DESPUÉS VA LA <b>' + c + '</b>.' }); });
      return P; });
  } };
  M.armar_palabra_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, L = PAL.filter(function (q) { return q[0].length >= 3 && q[0].length <= 6; });
    ordenar(el, api, function () { var w = L[N.rot(L.length, u)]; return { cons: 'ARMÁ LA PALABRA: TOCÁ LAS LETRAS EN ORDEN.', html: '<div class="md-emo">' + w[1] + '</div>', items: w[0].split(''), bien: '¡MUY BIEN! ' + w[0] + '.' }; });
  } };

  var ORA = [['EL GATO', 'DUERME', 'EN LA CAMA', '😺'], ['MI MAMÁ', 'COCINA', 'UNA SOPA', '🍲'], ['LOS CHICOS', 'JUEGAN', 'EN EL PATIO', '⚽'], ['LA ABEJA', 'VUELA', 'SOBRE LA FLOR', '🐝'], ['MI PERRO', 'COME', 'SU COMIDA', '🐶'], ['EL SOL', 'BRILLA', 'EN EL CIELO', '☀️'], ['LA NENA', 'LEE', 'UN CUENTO', '📖'], ['EL PEZ', 'NADA', 'EN EL AGUA', '🐟']];
  var SIGNOS = [['¿', 'DÓNDE ESTÁ MI LÁPIZ', '?', 'PREGUNTA', '❓'], ['¡', 'QUÉ LINDO DÍA', '!', 'EXCLAMACIÓN', '😃'], ['¿', 'QUIERES JUGAR', '?', 'PREGUNTA', '❓'], ['¡', 'CUIDADO CON EL ESCALÓN', '!', 'EXCLAMACIÓN', '⚠️'], ['¿', 'CÓMO TE LLAMAS', '?', 'PREGUNTA', '❓'], ['¡', 'GANAMOS EL PARTIDO', '!', 'EXCLAMACIÓN', '🏆']];
  function cap(t) { return t.charAt(0) + t.slice(1).toLowerCase(); }
  // El banco de secundaria (leccion-banco2.js) tiene otro «oracion» que recibe p.items: si viene contenido propio, se usa ese.
  var ORACION_PROPIA = M.oracion;
  M.oracion = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    if (p && p.items && ORACION_PROPIA) return ORACION_PROPIA.render(el, p);
    if (p.modo === 'signos') { escena(el, sel('s', 'Oración', SIGNOS.map(function (s, i) { return [i, s[1]]; }), 0), function (o) { var s = SIGNOS[+(o.s || 0)] || SIGNOS[0];
        return [{ vis: '<p class="md-big">' + s[1] + '</p>', txt: 'ESTA ORACIÓN, ¿CUENTA ALGO, PREGUNTA O EXPRESA UNA EMOCIÓN FUERTE?' }, { vis: '<p class="md-big">' + s[4] + ' ' + s[1] + '</p>', txt: 'ES UNA <b>' + s[3] + '</b>.' }, { vis: '<p class="md-big"><u>' + s[0] + '</u>' + s[1] + '<u>' + s[2] + '</u></p>', txt: s[3] === 'PREGUNTA' ? 'LAS PREGUNTAS LLEVAN SIGNOS DE PREGUNTA: UNO <b>AL PRINCIPIO</b> (¿) Y OTRO <b>AL FINAL</b> (?).' : 'LAS EXCLAMACIONES LLEVAN SIGNOS DE EXCLAMACIÓN: UNO <b>AL PRINCIPIO</b> (¡) Y OTRO <b>AL FINAL</b> (!).' }]; }); return; }
    escena(el, sel('s', 'Oración', ORA.map(function (s, i) { return [i, s.slice(0, 3).join(' ')]; }), 0), function (o) { var s = ORA[+(o.s || 0)] || ORA[0], pal = s.slice(0, 3).join(' ').split(' '), mz = mezclar(pal.slice()), P = [];
      P.push({ vis: '<div class="md-emo">' + s[3] + '</div><div class="md-pals">' + mz.map(function (w) { return '<span>' + w.toLowerCase() + '</span>'; }).join('') + '</div>', txt: 'TENEMOS PALABRAS SUELTAS Y MEZCLADAS: ASÍ NO SE ENTIENDE.' });
      P.push({ vis: '<div class="md-pals">' + pal.map(function (w) { return '<span class="on">' + w.toLowerCase() + '</span>'; }).join('') + '</div>', txt: 'LAS ORDENAMOS PARA QUE DIGAN ALGO: <b>¿QUIÉN?</b> ' + s[0] + ', <b>¿QUÉ HACE?</b> ' + s[1] + '.' });
      P.push({ vis: '<p class="md-big"><u>' + pal[0].charAt(0) + '</u>' + (pal[0].slice(1) + ' ' + pal.slice(1).join(' ')).toLowerCase() + '</p>', txt: 'LA ORACIÓN EMPIEZA CON <b>MAYÚSCULA</b>.' });
      P.push({ vis: '<p class="md-big">' + cap(pal.join(' ')).replace(/ /g, ' <i class="md-esp">␣</i> ') + '<u>.</u></p>', txt: 'TERMINA CON <b>PUNTO</b>, Y ENTRE PALABRA Y PALABRA DEJAMOS UN <b>ESPACIO</b>. TIENE ' + pal.length + ' PALABRAS.' });
      return P; });
  } };
  M.oracion_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    if (p.modo === 'signos') { elegir(el, api, function () { var s = SIGNOS[N.rot(SIGNOS.length, u)]; return { cons: '¿QUÉ SIGNOS LLEVA?', html: '<p class="md-big">__ ' + s[1] + ' __</p>', ops: ['¿ ?', '¡ !', '.'], ok: s[0] + ' ' + s[2], ayuda: '¿ESTÁ PREGUNTANDO ALGO O EXPRESA UNA EMOCIÓN FUERTE?', bien: '¡BIEN! ' + s[0] + s[1] + s[2] }; }); return; }
    ordenar(el, api, function () { var s = ORA[N.rot(ORA.length, u)], pal = s.slice(0, 3).join(' ').split(' '); pal[0] = cap(pal[0]); for (var i = 1; i < pal.length; i++) pal[i] = pal[i].toLowerCase(); pal[pal.length - 1] += '.'; return { cons: 'ORDENÁ LAS PALABRAS PARA ARMAR LA ORACIÓN.', html: '<div class="md-emo">' + s[3] + '</div>', items: pal, ayuda: 'LA MAYÚSCULA VA AL PRINCIPIO Y EL PUNTO AL FINAL.', bien: '¡MUY BIEN! ' + pal.join(' ') }; });
  } };

  var RIMA = [['ATO', [['GATO', '🐱'], ['PATO', '🦆'], ['ZAPATO', '👞'], ['PLATO', '🍽️']]], ['ÓN', [['RATÓN', '🐭'], ['CAMIÓN', '🚚'], ['CORAZÓN', '❤️'], ['BOTÓN', '🔘']]], ['ANA', [['RANA', '🐸'], ['MANZANA', '🍎'], ['VENTANA', '🪟'], ['BANANA', '🍌']]],
    ['ILLA', [['SILLA', '🪑'], ['ARDILLA', '🐿️'], ['SEMILLA', '🌱'], ['ROSQUILLA', '🍩']]], ['OL', [['SOL', '☀️'], ['CARACOL', '🐌'], ['GIRASOL', '🌻'], ['FÚTBOL', '⚽']]], ['ESA', [['MESA', '🪑'], ['FRESA', '🍓'], ['PRINCESA', '👸'], ['SORPRESA', '🎁']]], ['ELA', [['VELA', '🕯️'], ['ABUELA', '👵'], ['ESCUELA', '🏫'], ['CANELA', '🍂']]]];
  M.rimas = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('r', 'Terminación', RIMA.map(function (r, i) { return [i, '-' + r[0]]; }), 0), function (o) { var r = RIMA[+(o.r || 0)] || RIMA[0], P = [], f = function (w, n) { var b = base(w[0]), k = b.lastIndexOf(base(r[0])); return ficha(w[1], w[0].slice(0, k) + '<u>' + w[0].slice(k) + '</u>'); };
      P.push({ vis: fila(f(r[1][0]) + f(r[1][1])), txt: '<b>' + r[1][0][0] + '</b> Y <b>' + r[1][1][0] + '</b> TERMINAN IGUAL: -' + r[0] + '. ¡RIMAN!' });
      P.push({ vis: fila(r[1].map(f).join('')), txt: 'MÁS PALABRAS QUE RIMAN CON -' + r[0] + '.' });
      P.push({ vis: card('🎵 ' + r[1][0][0] + ', ' + r[1][1][0] + ', ' + r[1][2][0] + ',<br>¡TODAS TERMINAN CON -' + r[0] + '!', 'md-poema'), txt: 'CON PALABRAS QUE RIMAN ARMAMOS VERSOS PARA JUGAR, COMO EN LOS POEMAS.' });
      return UP(p, P); });
  } };
  M.rimas_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(RIMA.length, u), r = RIMA[k], par = mezclar(r[1].slice()), otras = mezclar(RIMA.filter(function (_, j) { return j !== k; })).slice(0, 2).map(function (x) { return pick(x[1]); }), fx = function (w) { return w[1] + ' ' + w[0]; };
      return { cons: '¿CUÁL RIMA CON <b>' + par[0][0] + '</b> ' + par[0][1] + '?', ops: mezclar([fx(par[1])].concat(otras.map(fx))), ok: fx(par[1]), ayuda: 'FIJATE CÓMO TERMINA ' + par[0][0] + ': -' + r[0] + '.', bien: '¡SÍ! ' + par[0][0] + ' Y ' + par[1][0] + ' RIMAN.' }; });
  } };

  var ABC = 'ABCDEFGHIJKLMNÑOPQRSTUVWXYZ'.split('');
  function alfa(a, b) { return base(a[0]).localeCompare(base(b[0]), 'es'); }
  M.abecedario = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var u = {};
    escena(el, '<button type="button" class="lb-btn" data-k="n" value="0" onclick="this.value=+this.value+1;this.dispatchEvent(new Event(\'input\',{bubbles:true}))">🔄 Otras palabras</button>', function () { var ws = [], usadas = {}; mezclar(PAL.slice()).forEach(function (q) { var l = base(q[0])[0]; if (!usadas[l] && ws.length < 4 && q[0].indexOf('LL') !== 0 && q[0].indexOf('CH') !== 0) { usadas[l] = 1; ws.push(q); } }); var ord = ws.slice().sort(alfa), P = [];
      var tira = function (n) { return '<div class="md-abc">' + ABC.map(function (l) { var w = ord.slice(0, n).filter(function (q) { return base(q[0])[0] === l; })[0]; return '<span class="' + (w ? 'on' : '') + '"><b>' + l + '</b>' + (w ? '<i>' + w[1] + '</i>' : '') + '</span>'; }).join('') + '</div>'; };
      P.push({ vis: fila(ws.map(function (q) { return ficha(q[1], q[0]); }).join('')) + tira(0), txt: 'EL <b>ABECEDARIO</b> TIENE UN ORDEN. VAMOS A ORDENAR ESTAS PALABRAS MIRANDO SU PRIMERA LETRA.' });
      ord.forEach(function (q, k) { P.push({ vis: tira(k + 1), txt: (k + 1) + '. <b>' + q[0] + '</b> EMPIEZA CON ' + base(q[0])[0] + (k ? ', QUE VIENE DESPUÉS DE ' + base(ord[k - 1][0])[0] : ', LA PRIMERA QUE APARECE EN EL ABECEDARIO') + '.' }); });
      P.push({ vis: fila(ord.map(function (q, k) { return ficha(q[1], (k + 1) + '. ' + q[0]); }).join('')), txt: 'ASÍ QUEDAN EN <b>ORDEN ALFABÉTICO</b>, COMO EN UN DICCIONARIO.' });
      return P; });
  } };
  M.abecedario_x = { tipo: 'ejercicio', render: function (el, p, api) {
    ordenar(el, api, function () { var ws = [], usadas = {}; mezclar(PAL.slice()).forEach(function (q) { var l = base(q[0])[0]; if (!usadas[l] && ws.length < 4) { usadas[l] = 1; ws.push(q); } }); var ord = ws.sort(alfa);
      return { cons: 'ORDENÁ LAS PALABRAS COMO EN EL ABECEDARIO.', html: '<div class="md-abc chico">' + ABC.map(function (l) { return '<span><b>' + l + '</b></span>'; }).join('') + '</div>', items: ord.map(function (q) { return q[1] + ' ' + q[0]; }), ayuda: 'MIRÁ LA PRIMERA LETRA DE CADA UNA Y BUSCALA EN EL ABECEDARIO.', bien: '¡ORDEN ALFABÉTICO PERFECTO!' }; });
  } };

  var NUM = [['EL', 'GATO', 'LOS', 'GATOS', '🐱', 'S'], ['LA', 'FLOR', 'LAS', 'FLORES', '🌸', 'ES'], ['EL', 'PEZ', 'LOS', 'PECES', '🐟', 'Z → CES'], ['LA', 'PELOTA', 'LAS', 'PELOTAS', '⚽', 'S'], ['EL', 'RATÓN', 'LOS', 'RATONES', '🐭', 'ES'], ['LA', 'CASA', 'LAS', 'CASAS', '🏠', 'S'], ['EL', 'LÁPIZ', 'LOS', 'LÁPICES', '✏️', 'Z → CES']];
  var GEN = [['EL', 'NIÑO', 'LA', 'NIÑA', '👦', '👧'], ['EL', 'GATO', 'LA', 'GATA', '🐈', '🐈'], ['EL', 'LEÓN', 'LA', 'LEONA', '🦁', '🦁'], ['EL', 'MAESTRO', 'LA', 'MAESTRA', '👨‍🏫', '👩‍🏫'], ['EL', 'ABUELO', 'LA', 'ABUELA', '👴', '👵'], ['EL', 'REY', 'LA', 'REINA', '🤴', '👸'], ['EL', 'DOCTOR', 'LA', 'DOCTORA', '👨‍⚕️', '👩‍⚕️']];
  M.numero_genero = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var gen = p.modo === 'genero', L = gen ? GEN : NUM;
    escena(el, sel('i', 'Palabra', L.map(function (q, i) { return [i, q[1]]; }), 0), function (o) { var q = L[+(o.i || 0)] || L[0];
      if (gen) return [{ vis: fila(ficha(q[4], q[0] + ' ' + q[1])), txt: '<b>' + q[1] + '</b> ES MASCULINO: VA CON <b>EL</b>.' }, { vis: fila(ficha(q[4], q[0] + ' ' + q[1]) + ficha(q[5], q[2] + ' ' + q[3], 'on')), txt: 'EL FEMENINO ES <b>' + q[3] + '</b>: VA CON <b>LA</b>.' }, { vis: card('EL ' + q[1] + ' → LA ' + q[3]), txt: 'EL ARTÍCULO (EL, LA) Y LA PALABRA CAMBIAN JUNTOS.' }];
      var muchos = Array(4).join(q[4] + ' ') + q[4];
      return [{ vis: fila(ficha(q[4], q[0] + ' ' + q[1])), txt: 'UN SOLO ' + q[4] + ': <b>' + q[0] + ' ' + q[1] + '</b>. ES <b>SINGULAR</b>.' }, { vis: fila(ficha(muchos, q[2] + ' ' + q[3], 'on')), txt: 'MUCHOS: <b>' + q[2] + ' ' + q[3] + '</b>. ES <b>PLURAL</b>.' }, { vis: card(q[1] + ' → ' + q[3].replace(new RegExp('(' + (q[5] === 'S' ? 'S' : q[5] === 'ES' ? 'ES' : 'CES') + ')$'), '<u>$1</u>')), txt: 'PARA EL PLURAL AGREGAMOS <b>' + q[5] + '</b> Y CAMBIAMOS ' + q[0] + ' POR ' + q[2] + '.' }]; });
  } };
  M.numero_genero_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, gen = p.modo === 'genero', L = gen ? GEN : NUM;
    elegir(el, api, function () { var q = L[N.rot(L.length, u)];
      if (gen) return { cons: '¿CÓMO ES EN FEMENINO?', html: fila(ficha(q[4], q[0] + ' ' + q[1])), ops: mezclar([q[2] + ' ' + q[3], 'LA ' + q[1], 'LOS ' + q[1] + 'S']), ok: q[2] + ' ' + q[3], bien: '¡BIEN! ' + q[2] + ' ' + q[3] + '.' };
      var mal = q[5] === 'S' ? q[1] + 'ES' : q[5] === 'ES' ? q[1] + 'S' : q[1] + 'S'; return { cons: '¿CÓMO SE DICE SI SON MUCHOS?', html: fila(ficha(q[4], q[0] + ' ' + q[1])), ops: mezclar([q[2] + ' ' + q[3], q[2] + ' ' + mal, q[0] + ' ' + q[3]]), ok: q[2] + ' ' + q[3], ayuda: 'EL ARTÍCULO TAMBIÉN CAMBIA: ' + q[0] + ' → ' + q[2] + '.', bien: '¡BIEN! ' + q[2] + ' ' + q[3] + '.' }; });
  } };

  // ortografía: regla, palabras (con el hueco marcado entre [ ]) y opciones
  var ORT = { mp_mb: ['ANTES DE <b>P</b> Y DE <b>B</b> SE ESCRIBE <b>M</b>, NUNCA N.', [['CA[M]PO', '🌾'], ['BO[M]BERO', '🧑‍🚒'], ['TA[M]BOR', '🥁'], ['TRO[M]PETA', '🎺'], ['SO[M]BRERO', '👒'], ['LÁ[M]PARA', '💡']], ['M', 'N'], ['CA[N]TO', '🎵', 'ANTES DE T VA N: CANTO.']],
    r_rr: ['ENTRE DOS VOCALES, EL SONIDO FUERTE SE ESCRIBE <b>RR</b>. AL PRINCIPIO DE LA PALABRA ALCANZA UNA <b>R</b>.', [['PE[RR]O', '🐶'], ['TO[RR]E', '🗼'], ['GO[RR]A', '🧢'], ['ZO[RR]O', '🦊'], ['[R]ATÓN', '🐭'], ['[R]OSA', '🌹']], ['R', 'RR'], ['PE[R]A', '🍐', 'PERA SUENA SUAVE: UNA SOLA R.']],
    gue_gui: ['PARA QUE LA G SUENE SUAVE CON E O I, SE ESCRIBE <b>GUE, GUI</b>. EL SONIDO K CON E O I SE ESCRIBE <b>QUE, QUI</b>.', [['[GUI]TARRA', '🎸'], ['MAN[GUE]RA', '🧯'], ['JU[GUE]TE', '🧸'], ['[QUE]SO', '🧀'], ['MOS[QUI]TO', '🦟'], ['PA[QUE]TE', '📦']], ['GUE', 'GUI', 'QUE', 'QUI', 'GE', 'GI'], ['[GI]RASOL', '🌻', 'GIRASOL SUENA COMO J: GI, SIN U.']],
    b_v: ['SE ESCRIBE <b>B</b> ANTES DE OTRA CONSONANTE (BR, BL) Y DESPUÉS DE M. SE ESCRIBE <b>V</b> DESPUÉS DE N.', [['[B]RAZO', '💪'], ['[B]LANCO', '⬜'], ['NU[B]E', '☁️'], ['IN[V]IERNO', '❄️'], ['EN[V]ASE', '🫙'], ['TAM[B]IÉN', '✔️']], ['B', 'V'], ['[V]ACA', '🐄', 'VACA SE ESCRIBE CON V: HAY PALABRAS QUE HAY QUE APRENDER.']],
    c_s_z: ['CON A, O, U EL SONIDO S SUAVE PUEDE SER <b>Z</b> (ZA, ZO, ZU); CON E, I SE USA <b>C</b> (CE, CI). LAS PALABRAS QUE TERMINAN EN Z HACEN EL PLURAL CON <b>CES</b>.', [['[Z]APATO', '👞'], ['[Z]ORRO', '🦊'], ['[C]EBRA', '🦓'], ['[C]IRUELA', '🫐'], ['LÁPI[C]ES', '✏️'], ['PE[C]ES', '🐟']], ['C', 'S', 'Z'], ['[S]OL', '☀️', 'SOL SE ESCRIBE CON S.']],
    h: ['LAS PALABRAS QUE EMPIEZAN CON <b>HUE</b> O <b>HIE</b> LLEVAN H. LA H NO SUENA.', [['[H]UEVO', '🥚'], ['[H]IELO', '🧊'], ['[H]UESO', '🦴'], ['[H]UERTA', '🥬'], ['[H]IERBA', '🌿'], ['[H]ELADO', '🍦']], ['H', '—'], ['[—]OSO', '🐻', 'OSO NO LLEVA H.']] };
  function hueco(w, rel) { return w.replace(/\[(.*?)\]/, rel ? '<u>$1</u>' : '<i class="md-hueco">_</i>').replace('—', ''); }
  M.ortografia = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var ks = Object.keys(ORT);
    escena(el, sel('m', 'Regla', ks.map(function (k) { return [k, k.replace(/_/g, ' / ').toUpperCase()]; }), p.modo && ORT[p.modo] ? p.modo : ks[0]), function (o) { var d = ORT[o.m] || ORT[ks[0]], P = [];
      P.push({ vis: card('📏 ' + d[0], 'md-regla'), txt: 'LA REGLA.' });
      P.push({ vis: fila(d[1].slice(0, 3).map(function (w) { return ficha(w[1], hueco(w[0], true)); }).join('')), txt: 'MIRÁ LA PARTE PINTADA: SIGUE LA REGLA.' });
      P.push({ vis: fila(d[1].slice(3).map(function (w) { return ficha(w[1], hueco(w[0], true)); }).join('')), txt: 'MÁS EJEMPLOS.' });
      P.push({ vis: fila(ficha(d[3][1], hueco(d[3][0], true), 'md-ojo')), txt: '¡OJO! ' + d[3][2] });
      return P; });
  } };
  M.ortografia_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, ks = p.modo && ORT[p.modo] ? [p.modo] : Object.keys(ORT);
    elegir(el, api, function () { var d = ORT[pick(ks)], L = d[1].concat([d[3]]), w = L[N.rot(L.length, u)], ok = /\[(.*?)\]/.exec(w[0])[1], ops = d[2].indexOf(ok) >= 0 ? d[2] : d[2].concat([ok]);
      if (ops.length > 4) ops = mezclar(ops.filter(function (x) { return x !== ok; })).slice(0, 2).concat([ok]);
      return { cons: '¿QUÉ VA EN EL HUECO?', html: fila(ficha(w[1], hueco(w[0]))), ops: mezclar(ops.slice()), ok: ok, ayuda: d[0].replace(/<[^>]+>/g, ''), bien: '¡BIEN! ' + w[0].replace(/\[|\]/g, '').replace('—', '') + '.' }; });
  } };

  var CUENTOS = [['LA SEMILLA', [['🌱', 'LUCÍA PLANTA UNA SEMILLA EN UNA MACETA.'], ['🥀', 'PASAN LOS DÍAS Y NO CRECE NADA. ¡SE OLVIDÓ DE REGARLA!'], ['💧', 'LUCÍA LA RIEGA TODAS LAS MAÑANAS.'], ['🌻', 'UN DÍA APARECE UN GIRASOL ALTÍSIMO.']]],
    ['LA PELOTA PERDIDA', [['🐶', 'TOBI JUEGA CON SU PELOTA EN EL PATIO.'], ['❓', 'LA PELOTA DESAPARECE Y TOBI NO LA ENCUENTRA.'], ['👃', 'TOBI OLFATEA POR TODA LA CASA.'], ['⚽', 'LA ENCUENTRA DEBAJO DE LA CAMA Y MUEVE LA COLA.']]],
    ['EL DÍA DE LLUVIA', [['☀️', 'ANA Y LEO SALEN A PASEAR AL PARQUE.'], ['🌧️', 'DE PRONTO EMPIEZA A LLOVER MUY FUERTE.'], ['☂️', 'SE REFUGIAN JUNTOS BAJO UN PARAGUAS.'], ['🌈', 'PARA LA LLUVIA Y SALE UN ARCOÍRIS.']]],
    ['EL CUMPLEAÑOS', [['🎂', 'LA ABUELA PREPARA UNA TORTA PARA SOFI.'], ['🐕', 'EL PERRO SALTA Y LA TORTA SE CAE.'], ['🧁', 'TODOS AYUDAN A HACER MUFFINS.'], ['🎉', 'SOFI SOPLA LAS VELITAS Y FESTEJAN.']]]];
  var PARTES = ['INICIO', 'PROBLEMA', 'PROBLEMA', 'FINAL'];
  M.cuento = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Cuento', CUENTOS.map(function (c, i) { return [i, c[0]]; }), 0), function (o) { var c = CUENTOS[+(o.c || 0)] || CUENTOS[0], V = c[1];
      var tira = function (n, et) { return '<div class="md-vin">' + V.map(function (v, k) { return '<div class="' + (k < n ? 'on' : 'vac') + '">' + (k < n ? '<i>' + v[0] + '</i><small>' + v[1] + '</small>' + (et ? '<b>' + ['INICIO', 'PROBLEMA', 'SOLUCIÓN', 'FINAL'][k] + '</b>' : '') : '<i>' + (k + 1) + '</i>') + '</div>'; }).join('') + '</div>'; };
      return [{ vis: tira(1), txt: '<b>INICIO</b>: CONOCEMOS A LOS PERSONAJES Y DÓNDE ESTÁN.' }, { vis: tira(2), txt: 'DESPUÉS PASA ALGO: APARECE UN <b>PROBLEMA</b>.' }, { vis: tira(3), txt: 'LOS PERSONAJES HACEN ALGO PARA RESOLVERLO.' }, { vis: tira(4, true), txt: '<b>FINAL</b>: EL PROBLEMA SE RESUELVE. LOS HECHOS VAN EN ORDEN: PRIMERO, DESPUÉS Y AL FINAL.' }]; });
  } };
  M.cuento_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    ordenar(el, api, function () { var c = CUENTOS[N.rot(CUENTOS.length, u)]; return { cons: 'ORDENÁ EL CUENTO «' + c[0] + '»: ¿QUÉ PASÓ PRIMERO?', items: c[1].map(function (v) { return v[0] + ' ' + v[1]; }), ayuda: 'BUSCÁ EL INICIO: DÓNDE ESTÁN LOS PERSONAJES ANTES DEL PROBLEMA.', bien: '¡MUY BIEN! EL CUENTO QUEDÓ EN ORDEN.' }; });
  } };

  // ================================================== NATURALES ==================================================
  var CUERPO = [['CABEZA', 130, 34], ['CUELLO', 130, 66], ['TRONCO', 130, 110], ['BRAZO', 78, 104], ['MANO', 64, 160], ['PIERNA', 112, 196], ['PIE', 104, 248]];
  function figura(marca, conTexto) { var s = ci(130, 36, 26, '#FFE0B2', C.osc) + rc(122, 60, 16, 14, '#FFE0B2', C.osc, 3) + rc(100, 72, 60, 86, '#90CAF9', C.osc, 12) + '<path d="M100,80 L72,150" stroke="#FFE0B2" stroke-width="16" stroke-linecap="round"/><path d="M160,80 L188,150" stroke="#FFE0B2" stroke-width="16" stroke-linecap="round"/>' + ci(68, 160, 10, '#FFE0B2', C.osc) + ci(192, 160, 10, '#FFE0B2', C.osc) + '<path d="M115,156 L112,240 M145,156 L148,240" stroke="#5C6BC0" stroke-width="20" stroke-linecap="round"/>' + '<ellipse cx="104" cy="250" rx="16" ry="7" fill="#6D4C41"/><ellipse cx="156" cy="250" rx="16" ry="7" fill="#6D4C41"/>' + ci(121, 32, 3, C.osc) + ci(139, 32, 3, C.osc) + '<path d="M120,46 q10,8 20,0" stroke="' + C.osc + '" stroke-width="2" fill="none"/>';
    CUERPO.forEach(function (q, k) { var on = marca === k || (marca === 'todo') || (Array.isArray(marca) && marca.indexOf(k) >= 0); if (conTexto) s += '<g data-t="' + q[0] + '" class="nat-tap">' + ci(q[1], q[2], 14, 'rgba(8,126,131,.12)', C.teal) + '</g>'; if (on) s += ln(q[1] + 12, q[2], 240, 20 + k * 34, C.teal, 1.5) + ci(q[1], q[2], 5, C.coral) + tx(246, 24 + k * 34, q[0], { s: 13, w: 900, c: marca === k ? C.coral : C.osc }); });
    return S(360, 262, s); }
  var SENT = [['👁️', 'OJOS', 'VISTA', 'VEMOS COLORES Y FORMAS', '🌈', 'LOS COLORES DEL ARCOÍRIS'], ['👂', 'OÍDOS', 'OÍDO', 'ESCUCHAMOS LOS SONIDOS', '🎵', 'LA MÚSICA'], ['👃', 'NARIZ', 'OLFATO', 'SENTIMOS LOS OLORES', '🌹', 'EL PERFUME DE UNA ROSA'], ['👅', 'LENGUA', 'GUSTO', 'SENTIMOS LOS SABORES', '🍋', 'LO ÁCIDO DEL LIMÓN'], ['✋', 'PIEL', 'TACTO', 'SENTIMOS SI ALGO ES SUAVE, ÁSPERO, FRÍO O CALIENTE', '🧊', 'LO FRÍO DEL HIELO']];
  M.cuerpo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    if (p.modo === 'sentidos') { escena(el, '', function () { return SENT.map(function (s, k) { return { vis: '<div class="md-sent">' + SENT.slice(0, k + 1).map(function (x, j) { return '<div class="' + (j === k ? 'on' : '') + '"><i>' + x[0] + '</i><b>' + x[2] + '</b><small>' + x[1] + '</small><i>' + x[4] + '</i></div>'; }).join('') + '</div>', txt: 'CON ' + (s[1] === 'NARIZ' || s[1] === 'LENGUA' || s[1] === 'PIEL' ? 'LA ' : 'LOS ') + s[1] + ' (' + s[2] + ') ' + s[3] + '.' }; }).concat([{ vis: '<p class="md-big">5 SENTIDOS</p>', txt: 'LOS CINCO SENTIDOS NOS AYUDAN A CONOCER LO QUE NOS RODEA Y A CUIDARNOS.' }]); }); return; }
    escena(el, '', function () { var P = [{ vis: figura(null), txt: 'NUESTRO CUERPO TIENE PARTES. VAMOS A NOMBRARLAS DE ARRIBA HACIA ABAJO.' }]; CUERPO.forEach(function (q, k) { P.push({ vis: figura(Array.apply(null, Array(k + 1)).map(function (_, j) { return j; }).concat([k])), txt: 'ESTA ES LA PARTE: <b>' + q[0] + '</b>.' }); }); return P; });
  } };
  M.cuerpo_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    if (p.modo === 'sentidos') { elegir(el, api, function () { var s = SENT[N.rot(SENT.length, u)]; return { cons: '¿CON QUÉ SENTIDO LO DESCUBRIMOS?', html: '<div class="md-emo">' + s[4] + '</div><p class="md-big">' + s[5] + '</p>', ops: SENT.map(function (x) { return x[0] + ' ' + x[2]; }), ok: s[0] + ' ' + s[2], bien: '¡SÍ! ' + s[2] + ': ' + s[1] + '.' }; }); return; }
    tocar(el, api, function () { var q = CUERPO[N.rot(CUERPO.length, u)]; return { cons: 'TOCÁ DONDE ESTÁ: <b>' + q[0] + '</b>.', svg: figura(null, true), ok: q[0], bien: '¡SÍ! ESA ES LA ' + q[0] + '.' }; });
  } };

  // animales: nombre, emoji, cubierta, se mueve, come, vive, nace
  var ANI = [['PERRO', '🐶', 'PELOS', 'CAMINA', 'DE TODO', 'TIERRA', 'DE LA PANZA'], ['GALLINA', '🐔', 'PLUMAS', 'CAMINA Y VUELA POCO', 'SEMILLAS E INSECTOS', 'TIERRA', 'DE UN HUEVO'], ['PEZ', '🐟', 'ESCAMAS', 'NADA', 'ALGAS Y ANIMALES CHICOS', 'AGUA', 'DE UN HUEVO'], ['RANA', '🐸', 'PIEL DESNUDA', 'SALTA Y NADA', 'INSECTOS', 'AGUA Y TIERRA', 'DE UN HUEVO'],
    ['VACA', '🐄', 'PELOS', 'CAMINA', 'PASTO', 'TIERRA', 'DE LA PANZA'], ['TORTUGA', '🐢', 'CAPARAZÓN', 'CAMINA Y NADA', 'PLANTAS', 'AGUA Y TIERRA', 'DE UN HUEVO'], ['ÁGUILA', '🦅', 'PLUMAS', 'VUELA', 'OTROS ANIMALES', 'AIRE Y TIERRA', 'DE UN HUEVO'], ['SERPIENTE', '🐍', 'ESCAMAS', 'SE ARRASTRA', 'OTROS ANIMALES', 'TIERRA', 'DE UN HUEVO'], ['DELFÍN', '🐬', 'PIEL LISA', 'NADA', 'PECES', 'AGUA', 'DE LA PANZA'], ['MARIPOSA', '🦋', 'ALAS CON ESCAMITAS', 'VUELA', 'NÉCTAR DE LAS FLORES', 'AIRE Y TIERRA', 'DE UN HUEVO']];
  var RASGO = [['🧥', 'CUBIERTA', 2], ['🦶', 'SE MUEVE', 3], ['🍽️', 'COME', 4], ['🏡', 'VIVE EN', 5], ['🥚', 'NACE', 6]];
  M.animales = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    // p.rasgos: índices de RASGO que se muestran (solo lo de esa pantalla); p.solo: nombres de los animales del selector
    var RS = Array.isArray(p.rasgos) && p.rasgos.length ? p.rasgos.map(function (k) { return RASGO[k]; }).filter(Boolean) : RASGO, LA = Array.isArray(p.solo) && p.solo.length ? p.solo.map(function (n) { return ANI.filter(function (a) { return a[0] === n; })[0]; }).filter(Boolean) : ANI; if (!LA.length) LA = ANI;
    escena(el, sel('a', 'Animal', LA.map(function (a, i) { return [i, a[0]]; }), 0), function (o) { var a = LA[+(o.a || 0)] || LA[0], P = [], art = ['GALLINA', 'RANA', 'VACA', 'TORTUGA', 'SERPIENTE', 'MARIPOSA'].indexOf(a[0]) >= 0 ? 'LA ' : 'EL ', fic = function (n) { return '<div class="md-ficha"><div class="md-emo">' + a[1] + '</div><h4>' + a[0] + '</h4>' + RS.slice(0, n).map(function (r, k) { return '<p class="' + (k === n - 1 ? 'on' : '') + '"><i>' + r[0] + '</i><span>' + r[1] + ':</span><b>' + a[r[2]] + '</b></p>'; }).join('') + '</div>'; };
      P.push({ vis: fic(0), txt: 'VAMOS A ARMAR LA FICHA DE ' + art + a[0] + ' MIRÁNDOLO POR FUERA.' }); RS.forEach(function (r, k) { P.push({ vis: fic(k + 1), txt: r[1] + ': <b>' + a[r[2]] + '</b>.' }); });
      if (RS.length < RASGO.length) P.push({ vis: fic(RS.length), txt: 'CADA COSA QUE VEMOS DEL ANIMAL ES UN <b>RASGO</b>. CAMBIÁ EL ANIMAL Y ARMÁ OTRA FICHA.' });
      return P; });
  } };
  function rasgoDe(a, k) { return k === 3 ? (a[3].indexOf('SE ') === 0 ? a[3] : a[3].split(' ')[0]) : a[k]; }
  M.animales_x = { tipo: 'ejercicio', render: function (el, p, api) {
    // p.valores: solo esas categorías (las que ya se explicaron)
    cajas(el, api, function () { var r = p.criterio != null ? RASGO[p.criterio] : pick(RASGO), vals = []; ANI.forEach(function (a) { var v = rasgoDe(a, r[2]); if (vals.indexOf(v) < 0 && (!Array.isArray(p.valores) || p.valores.indexOf(v) >= 0)) vals.push(v); }); var cs = mezclar(vals).slice(0, r[2] === 6 ? 2 : 3);
      var it = mezclar(ANI.filter(function (a) { return cs.indexOf(rasgoDe(a, r[2])) >= 0; })).slice(0, 6);
      return { tit: 'UBICÁ CADA ANIMAL SEGÚN: ' + r[1] + '.', cajas: cs, items: it.map(function (a, i) { return { v: 'a' + i, t: a[1] + ' ' + a[0], c: cs.indexOf(rasgoDe(a, r[2])) }; }) }; }); otro(el);
  } };

  var PLANTA = [['RAÍZ', 130, 228, 'TOMA AGUA DEL SUELO Y LA SOSTIENE'], ['TALLO', 130, 160, 'LLEVA EL AGUA Y LA SOSTIENE EN PIE'], ['HOJA', 88, 140, 'FABRICA EL ALIMENTO CON LA LUZ DEL SOL'], ['FLOR', 130, 50, 'DE ELLA NACE EL FRUTO'], ['FRUTO', 182, 108, 'GUARDA LAS SEMILLAS'], ['SEMILLA', 196, 120, 'DE ELLA NACE UNA PLANTA NUEVA']];
  function planta(marca, tap) { var s = rc(0, 200, 300, 70, '#D7B899') + '<path d="M130,200 q-14,20 -30,40 M130,200 q4,24 -2,52 M130,200 q16,22 30,34" stroke="#8D6E63" stroke-width="4" fill="none"/>' + '<path d="M130,200 L130,70" stroke="#558B2F" stroke-width="8"/>' + '<ellipse cx="96" cy="140" rx="30" ry="12" fill="#7CB342" transform="rotate(-25 96 140)"/><ellipse cx="164" cy="120" rx="30" ry="12" fill="#7CB342" transform="rotate(25 164 120)"/>' + '<path d="M130,90 Q160,100 182,96" stroke="#558B2F" stroke-width="3" fill="none"/>' + ci(184, 108, 16, '#E53935') + ci(194, 118, 3, '#FFF8E1') + ci(186, 116, 3, '#FFF8E1') + [0, 60, 120, 180, 240, 300].map(function (a) { return '<ellipse cx="' + (130 + 18 * Math.cos(a * Math.PI / 180)) + '" cy="' + (50 + 18 * Math.sin(a * Math.PI / 180)) + '" rx="13" ry="8" fill="#F48FB1" transform="rotate(' + a + ' ' + (130 + 18 * Math.cos(a * Math.PI / 180)) + ' ' + (50 + 18 * Math.sin(a * Math.PI / 180)) + ')"/>'; }).join('') + ci(130, 50, 9, '#FDD835');
    PLANTA.forEach(function (q, k) { if (tap) s += '<g data-t="' + q[0] + '" class="nat-tap">' + ci(q[1], q[2], 14, 'rgba(8,126,131,.12)', C.teal) + '</g>'; if (marca != null && (marca === 'todo' || k <= marca)) s += ln(q[1] + 10, q[2], 232, 22 + k * 40, C.teal, 1.5) + tx(238, 26 + k * 40, q[0], { s: 13, w: 900, c: k === marca ? C.coral : C.osc }); });
    return S(330, 270, s); }
  var CICLO = [['🌰', 'SEMILLA'], ['🌱', 'BROTE'], ['🪴', 'PLANTA'], ['🌸', 'FLOR'], ['🍎', 'FRUTO']];
  M.planta = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    if (p.modo === 'ciclo') { escena(el, '', function () { return CICLO.map(function (c, k) { return { vis: '<div class="md-ciclo">' + CICLO.map(function (x, j) { return '<span class="' + (j <= k ? 'on' : '') + '"><i>' + (j <= k ? x[0] : '?') + '</i><b>' + (j <= k ? x[1] : '') + '</b></span>'; }).join('<em>➜</em>') + '</div>', txt: ['TODO EMPIEZA CON UNA <b>SEMILLA</b> EN LA TIERRA, CON AGUA.', 'LA SEMILLA <b>GERMINA</b>: SALE UN BROTE.', 'CRECE Y SE HACE UNA <b>PLANTA</b> CON RAÍZ, TALLO Y HOJAS.', 'LA PLANTA DA <b>FLORES</b>. LAS ABEJAS LLEVAN EL POLEN DE FLOR EN FLOR.', 'LA FLOR SE TRANSFORMA EN <b>FRUTO</b>, Y ADENTRO DEL FRUTO HAY SEMILLAS NUEVAS... ¡Y EL CICLO VUELVE A EMPEZAR!'][k] }; }); }); return; }
    escena(el, '', function () { return PLANTA.map(function (q, k) { return { vis: planta(k), txt: '<b>' + q[0] + '</b>: ' + q[3] + '.' }; }); });
  } };
  M.planta_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    if (p.modo === 'ciclo') { ordenar(el, api, function () { return { cons: 'ORDENÁ LA VIDA DE LA PLANTA DESDE LA SEMILLA.', items: CICLO.map(function (c) { return c[0] + ' ' + c[1]; }), bien: '¡BIEN! Y DEL FRUTO SALEN SEMILLAS NUEVAS.' }; }); return; }
    tocar(el, api, function () { var q = PLANTA[N.rot(PLANTA.length, u)]; return { cons: 'TOCÁ: <b>' + q[0] + '</b> (' + q[3].toLowerCase() + ').', svg: planta(null, true), ok: q[0], bien: '¡SÍ! ' + q[0] + '.' }; });
  } };

  // materiales: objeto, emoji, material, [transparente, flexible, absorbe, lo atrae el imán], para qué sirve
  var MAT = [['VASO', '🥛', 'VIDRIO', [1, 0, 0, 0], 'DEJA VER LO QUE HAY ADENTRO'], ['CUCHARA', '🥄', 'METAL', [0, 0, 0, 1], 'ES DURA Y NO SE ROMPE'], ['REMERA', '👕', 'TELA', [0, 1, 1, 0], 'ES SUAVE Y SE DOBLA'], ['MESA', '🪑', 'MADERA', [0, 0, 1, 0], 'ES FIRME Y RESISTENTE'], ['BOTELLA', '🧴', 'PLÁSTICO', [0, 1, 0, 0], 'ES LIVIANA Y NO DEJA PASAR EL AGUA'], ['GLOBO', '🎈', 'GOMA', [0, 1, 0, 0], 'SE ESTIRA Y VUELVE A SU FORMA'], ['CLAVO', '🔩', 'METAL', [0, 0, 0, 1], 'ES DURO Y FINO'], ['SERVILLETA', '🧻', 'PAPEL', [0, 1, 1, 0], 'ABSORBE EL AGUA']];
  var PROP = [['☀️', '¿DEJA PASAR LA LUZ?', 'TRANSPARENTE', 'OPACO'], ['🤸', '¿SE DOBLA?', 'FLEXIBLE', 'RÍGIDO'], ['💧', '¿ABSORBE EL AGUA?', 'ABSORBE', 'NO ABSORBE'], ['🧲', '¿LO ATRAE EL IMÁN?', 'LO ATRAE', 'NO LO ATRAE']];
  // p.props: índices de PROP que se prueban (solo lo explicado); p.solo: objetos del selector
  M.materiales = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var KS = Array.isArray(p.props) && p.props.length ? p.props : [0, 1, 2, 3], LM = Array.isArray(p.solo) && p.solo.length ? MAT.filter(function (m) { return p.solo.indexOf(m[0]) >= 0; }) : MAT; if (!LM.length) LM = MAT;
    escena(el, sel('o', 'Objeto', LM.map(function (m, i) { return [i, m[0]]; }), 0), function (o) { var m = LM[+(o.o || 0)] || LM[0], P = [], fem = ['CUCHARA', 'REMERA', 'MESA', 'BOTELLA', 'SERVILLETA'].indexOf(m[0]) >= 0, este = fem ? 'ESTA ' : 'ESTE ', el_ = fem ? 'LA ' : 'EL ';
      P.push({ vis: '<div class="md-emo">' + m[1] + '</div><p class="md-big">' + m[0] + ' DE ' + m[2] + '</p>', txt: este + m[0] + ' ESTÁ HECH' + (fem ? 'A' : 'O') + ' DE <b>' + m[2] + '</b>. VAMOS A PROBAR CÓMO ES ESE MATERIAL.' });
      KS.forEach(function (k, i) { var q = PROP[k]; P.push({ vis: '<div class="md-pruebas">' + KS.slice(0, i + 1).map(function (j) { var x = PROP[j]; return '<p class="' + (j === k ? 'on' : '') + '"><i>' + x[0] + '</i>' + x[1] + ' <b>' + (m[3][j] ? '✅ ' + x[2] : '❌ ' + x[3]) + '</b></p>'; }).join('') + '</div>', txt: 'PRUEBA ' + (i + 1) + ': ' + q[1] + ' → <b>' + (m[3][k] ? q[2] : q[3]) + '</b>.' }); });
      P.push({ vis: card(m[1] + ' ' + m[0] + ' DE ' + m[2] + ': ' + m[4]), txt: 'POR ESO SE USA ' + m[2] + ' PARA HACER ' + el_ + m[0] + ': ' + m[4] + '.' });
      return P; });
  } };
  M.materiales_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var k = p.prop != null ? p.prop : R(0, 3), q = PROP[k], si = mezclar(MAT.filter(function (m) { return m[3][k]; })).slice(0, 3), no = mezclar(MAT.filter(function (m) { return !m[3][k]; })).slice(0, 3);
      return { tit: q[0] + ' ' + q[1] + ' UBICÁ CADA OBJETO.', cajas: [q[2], q[3]], items: mezclar(si.map(function (m, i) { return { v: 's' + i, t: m[1] + ' ' + m[0] + ' (' + m[2].toLowerCase() + ')', c: 0 }; }).concat(no.map(function (m, i) { return { v: 'n' + i, t: m[1] + ' ' + m[0] + ' (' + m[2].toLowerCase() + ')', c: 1 }; }))) }; }); otro(el);
  } };

  function termo(t) { var h = Math.max(4, Math.min(150, (t + 20) * 1.15)); return S(120, 210, rc(48, 18, 24, 160, '#fff', C.osc, 12) + rc(53, 172 - h, 14, h + 6, t >= 100 ? '#E53935' : t <= 0 ? C.azul : '#FB8C00', null, 6) + ci(60, 186, 16, t >= 100 ? '#E53935' : t <= 0 ? C.azul : '#FB8C00', C.osc) + [-20, 0, 50, 100].map(function (v) { var y = 172 - (v + 20) * 1.15; return ln(72, y, 82, y, C.osc, 1.5) + tx(86, y + 4, v + '°', { s: 10, w: 800 }); }).join('')); }
  function estadoAgua(t) { return t <= 0 ? ['🧊', 'SÓLIDO', 'HIELO'] : t < 100 ? ['💧', 'LÍQUIDO', 'AGUA'] : ['♨️', 'GASEOSO', 'VAPOR']; }
  M.calor_frio = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, H.ctrl('t', 'Temperatura (°C)', -20, 120, 5, p.t != null ? p.t : 20), function (o) { var t = +o.t, e = estadoAgua(t), P = [];
      P.push({ vis: '<div class="md-dos">' + termo(t) + '<div class="md-emo">' + e[0] + '</div></div>', txt: 'EL TERMÓMETRO MARCA <b>' + t + ' °C</b>. EL AGUA ESTÁ <b>' + e[1] + '</b>: ES ' + e[2] + '.' });
      P.push({ vis: '<div class="md-tira3"><span class="' + (t <= 0 ? 'on' : '') + '">🧊<b>HIELO</b><small>0 °C O MENOS</small></span><em>🔥➜<br>➜❄️</em><span class="' + (t > 0 && t < 100 ? 'on' : '') + '">💧<b>AGUA</b><small>ENTRE 0 Y 100 °C</small></span><em>🔥➜<br>➜❄️</em><span class="' + (t >= 100 ? 'on' : '') + '">♨️<b>VAPOR</b><small>100 °C O MÁS</small></span></div>', txt: 'SI LA <b>CALENTAMOS</b> 🔥 VA HACIA LA DERECHA; SI LA <b>ENFRIAMOS</b> ❄️, HACIA LA IZQUIERDA.' });
      P.push({ vis: card(t <= 0 ? '🧊 + 🔥 = 💧 EL HIELO SE DERRITE (FUSIÓN)' : t < 100 ? '💧 + 🔥 = ♨️ HIERVE (EVAPORACIÓN) · 💧 + ❄️ = 🧊 SE CONGELA' : '♨️ + ❄️ = 💧 EL VAPOR SE HACE GOTITAS (CONDENSACIÓN)'), txt: 'MOVÉ LA TEMPERATURA PARA VER LOS CAMBIOS. EL AGUA ES LA MISMA: SOLO CAMBIA SU ESTADO.' });
      return P; });
  } };
  M.calor_frio_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, L = [[-10, '🧊 SÓLIDO'], [25, '💧 LÍQUIDO'], [110, '♨️ GASEOSO'], [-5, '🧊 SÓLIDO'], [60, '💧 LÍQUIDO'], [100, '♨️ GASEOSO']];
    elegir(el, api, function () { var q = L[N.rot(L.length, u)]; return { cons: '¿CÓMO ESTÁ EL AGUA A ' + q[0] + ' °C?', html: '<div class="md-dos">' + termo(q[0]) + '</div>', ops: ['🧊 SÓLIDO', '💧 LÍQUIDO', '♨️ GASEOSO'], ok: q[1], ayuda: 'A 0 °C O MENOS ES HIELO; A 100 °C O MÁS, VAPOR.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };

  function solSombra(h) { var de = h >= 7 && h <= 19, a = (h - 7) / 12 * Math.PI, sx = 200 - 170 * Math.cos(a), sy = 170 - 140 * Math.sin(a), largo = de ? Math.min(150, 26 / Math.max(0.17, Math.sin(a))) : 0, dir = sx < 200 ? 1 : -1, s = rc(0, 0, 400, 200, de ? '#E3F2FD' : '#1A237E') + rc(0, 170, 400, 40, de ? '#A5D6A7' : '#33691E');
    s += de ? em(sx, sy, '☀️', 34) : em(330, 40, '🌙', 30) + em(80, 30, '⭐', 14) + em(240, 50, '⭐', 12); s += '<ellipse cx="' + (200 + dir * largo / 2) + '" cy="172" rx="' + (largo / 2) + '" ry="5" fill="rgba(0,0,0,.35)"/>' + rc(194, 120, 12, 52, '#6D4C41') + ci(200, 108, 26, '#43A047'); return S(400, 210, s); }
  M.sombras = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, H.ctrl('h', 'Hora del día', 6, 22, 1, p.h || 9), function (o) { var h = +o.h, de = h >= 7 && h <= 19, a = (h - 7) / 12 * Math.PI, P = [];
      P.push({ vis: solSombra(h), txt: 'SON LAS <b>' + h + ' H</b>. ' + (de ? 'ES DE <b>DÍA</b>: EL SOL ESTÁ ' + (h < 12 ? 'DEL LADO DEL ESTE, SUBIENDO' : h > 14 ? 'DEL LADO DEL OESTE, BAJANDO' : 'ALTO EN EL CIELO') + '.' : 'ES DE <b>NOCHE</b>: NO VEMOS EL SOL, PERO SÍ LA LUNA Y LAS ESTRELLAS.') });
      if (de) { P.push({ vis: solSombra(h), txt: 'EL ÁRBOL NO DEJA PASAR LA LUZ Y FORMA UNA <b>SOMBRA</b> DEL LADO CONTRARIO AL SOL.' }); P.push({ vis: solSombra(h), txt: Math.sin(a) > 0.85 ? 'AL MEDIODÍA EL SOL ESTÁ ALTO Y LA SOMBRA ES <b>CORTA</b>.' : 'CON EL SOL BAJO, LA SOMBRA ES <b>LARGA</b>. MOVÉ LA HORA Y MIRÁ CÓMO CAMBIA.' }); }
      return P; });
  } };
  M.sombras_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, L = [[8, '➡️ LARGA, HACIA LA DERECHA'], [12, '⏺️ CORTA, DEBAJO DEL ÁRBOL'], [17, '⬅️ LARGA, HACIA LA IZQUIERDA']];
    elegir(el, api, function () { var q = L[N.rot(L.length, u)], a = (q[0] - 7) / 12 * Math.PI, sx = 200 - 170 * Math.cos(a), sy = 170 - 140 * Math.sin(a);
      return { cons: 'SON LAS ' + q[0] + ' H. ¿CÓMO ES LA SOMBRA DEL ÁRBOL?', html: S(400, 210, rc(0, 0, 400, 200, '#E3F2FD') + rc(0, 170, 400, 40, '#A5D6A7') + em(sx, sy, '☀️', 34) + rc(194, 120, 12, 52, '#6D4C41') + ci(200, 108, 26, '#43A047')), ops: L.map(function (x) { return x[1]; }), ok: q[1], ayuda: 'LA SOMBRA VA DEL LADO CONTRARIO AL SOL; CON EL SOL ALTO ES CORTA.', bien: '¡SÍ!' }; });
  } };

  var CLIMA = [['SOLEADO', '☀️', 28, 'POCO', 'NO', '🧢 GORRA Y REMERA'], ['NUBLADO', '☁️', 16, 'POCO', 'NO', '🧥 CAMPERA LIVIANA'], ['LLUVIOSO', '🌧️', 14, 'MEDIO', 'SÍ', '☂️ PARAGUAS Y BOTAS'], ['VENTOSO', '🌬️', 12, 'MUCHO', 'NO', '🧣 BUFANDA Y CAMPERA'], ['NEVADO', '🌨️', -2, 'POCO', 'NIEVE', '🧤 GUANTES Y GORRO']];
  M.clima = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Día', CLIMA.map(function (c, i) { return [i, c[0]]; }), 0), function (o) { var c = CLIMA[+(o.c || 0)] || CLIMA[0], P = [];
      P.push({ vis: '<div class="md-emo">' + c[1] + '</div><p class="md-big">' + c[0] + '</p>', txt: 'MIRAMOS EL <b>CIELO</b>: HOY ESTÁ ' + c[0] + '.' });
      P.push({ vis: '<div class="md-dos">' + termo(c[2]) + '<p class="md-big">' + c[2] + ' °C</p></div>', txt: 'EL <b>TERMÓMETRO</b> MIDE LA TEMPERATURA: ' + c[2] + ' °C. ' + (c[2] >= 25 ? 'HACE CALOR.' : c[2] >= 10 ? 'ESTÁ FRESCO.' : 'HACE FRÍO.') });
      P.push({ vis: '<div class="md-tira3"><span class="on">🎏<b>VIENTO</b><small>' + c[3] + '</small></span><span class="on">🌧️<b>LLUVIA</b><small>' + c[4] + '</small></span></div>', txt: 'LA <b>MANGA DE VIENTO</b> MUESTRA SI SOPLA EL VIENTO, Y EL <b>PLUVIÓMETRO</b> JUNTA LA LLUVIA.' });
      P.push({ vis: card(c[1] + ' → ' + c[5]), txt: 'CON EL ESTADO DEL TIEMPO DECIDIMOS QUÉ PONERNOS: ' + c[5].slice(2) + '.' });
      return P; });
  } };
  M.clima_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var c = CLIMA[N.rot(CLIMA.length, u)]; return { cons: '¿QUÉ TE PONÉS SI EL DÍA ESTÁ ASÍ?', html: '<div class="md-emo">' + c[1] + '</div><p class="md-big">' + c[0] + ' · ' + c[2] + ' °C</p>', ops: mezclar([c[5]].concat(mezclar(CLIMA.map(function (x) { return x[5]; }).filter(function (x) { return x !== c[5]; })).slice(0, 2))), ok: c[5], bien: '¡BIEN ABRIGADO!' }; });
  } };

  var VIDA = { personas: [['👶', 'BEBÉ', 'TOMA LECHE, DUERME MUCHO Y EMPIEZA A GATEAR'], ['🧒', 'NIÑEZ', 'CAMINA, HABLA, JUEGA Y VA A LA ESCUELA'], ['🧑', 'ADOLESCENCIA', 'EL CUERPO CAMBIA Y CRECE MUY RÁPIDO'], ['🧔', 'ADULTEZ', 'TERMINA DE CRECER; TRABAJA Y CUIDA A OTROS'], ['🧓', 'VEJEZ', 'EL PELO SE PONE BLANCO; TIENE MUCHA EXPERIENCIA']],
    gallina: [['🥚', 'HUEVO', 'LA GALLINA LO CUIDA CALENTITO'], ['🐣', 'POLLITO', 'ROMPE LA CÁSCARA Y SALE'], ['🐥', 'POLLO', 'CRECE Y LE SALEN PLUMAS'], ['🐔', 'GALLINA', 'YA ADULTA, PONE HUEVOS']], rana: [['🫧', 'HUEVOS', 'EN EL AGUA, EN UNA GELATINA'], ['🐟', 'RENACUAJO', 'TIENE COLA Y RESPIRA EN EL AGUA'], ['🦎', 'CON PATAS', 'LE SALEN PATAS Y SE ACHICA LA COLA'], ['🐸', 'RANA', 'SALTA Y VIVE EN EL AGUA Y EN LA TIERRA']],
    mariposa: [['🥚', 'HUEVO', 'PEGADO A UNA HOJA'], ['🐛', 'ORUGA', 'COME HOJAS SIN PARAR'], ['🫘', 'CRISÁLIDA', 'SE ENVUELVE Y SE TRANSFORMA'], ['🦋', 'MARIPOSA', 'SALE CON ALAS Y VUELA']], vaca: [['🐄', 'VACA', 'EL TERNERO CRECE EN SU PANZA'], ['🐮', 'TERNERO', 'NACE Y TOMA LECHE DE SU MAMÁ'], ['🐂', 'TORO O VACA', 'CRECE Y COME PASTO']] };
  M.crecer = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var ks = Object.keys(VIDA);
    escena(el, sel('s', 'Ser vivo', ks.map(function (k) { return [k, k.toUpperCase()]; }), p.ser && VIDA[p.ser] ? p.ser : 'personas'), function (o) { var L = VIDA[o.s] || VIDA.personas;
      return L.map(function (q, k) { return { vis: '<div class="md-ciclo linea">' + L.map(function (x, j) { return '<span class="' + (j <= k ? 'on' : '') + '"><i>' + (j <= k ? x[0] : '?') + '</i><b>' + (j <= k ? x[1] : '') + '</b></span>'; }).join('<em>➜</em>') + '</div>', txt: '<b>' + q[1] + '</b>: ' + q[2] + '.' + (k === L.length - 1 ? (o.s === 'personas' ? ' TODOS LOS SERES VIVOS NACEN, CRECEN Y CAMBIAN.' : o.s === 'vaca' ? ' NACE DE LA PANZA DE SU MAMÁ: ES VIVÍPARO.' : ' NACE DE UN HUEVO: ES OVÍPARO.') : '') }; }); });
  } };
  M.crecer_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, ks = p.ser && VIDA[p.ser] ? [p.ser] : Object.keys(VIDA);
    ordenar(el, api, function () { var k = ks[N.rot(ks.length, u)]; return { cons: 'ORDENÁ CÓMO CRECE Y CAMBIA (' + k.toUpperCase() + ').', items: VIDA[k].map(function (q) { return q[0] + ' ' + q[1]; }), bien: '¡ASÍ CRECE!' }; });
  } };

  // Lavarse las manos (Naturales 1, misión 1): los cinco pasos y cuándo hacerlo.
  var LAVA = [['💧', 'MOJAR', 'MOJAMOS LAS MANOS CON AGUA'], ['🧼', 'JABÓN', 'PONEMOS JABÓN'], ['👐', 'FROTAR', 'FROTAMOS PALMAS, DORSO, ENTRE LOS DEDOS Y LAS UÑAS, CONTANDO HASTA 20'], ['🚿', 'ENJUAGAR', 'SACAMOS TODO EL JABÓN CON AGUA'], ['🧻', 'SECAR', 'SECAMOS CON UNA TOALLA LIMPIA']];
  var MOMENTO = [['🍽️', 'ANTES DE COMER'], ['🚽', 'DESPUÉS DE IR AL BAÑO'], ['⚽', 'AL VOLVER DE JUGAR AFUERA'], ['🐶', 'DESPUÉS DE TOCAR A UNA MASCOTA']];
  function tiraLava(k, hueco) { return '<div class="md-ciclo linea">' + LAVA.map(function (x, j) { var ver = hueco === undefined ? j <= k : j !== hueco; return '<span class="' + (ver && j <= k ? 'on' : '') + '"><i>' + (ver ? x[0] : '❓') + '</i><b>' + (ver ? x[1] : '') + '</b></span>'; }).join('<em>➜</em>') + '</div>'; }
  M.lavado = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('m', 'Momento', MOMENTO.map(function (m, i) { return [i, m[1]]; }), 0), function (o) { var m = MOMENTO[+(o.m || 0)] || MOMENTO[0];
      var P = [{ vis: '<div class="md-emo">' + m[0] + '</div><p class="md-big">' + m[1] + '</p>', txt: m[1] + ' NOS LAVAMOS LAS MANOS: ASÍ SACAMOS LOS MICROBIOS QUE NO SE VEN.' }];
      LAVA.forEach(function (x, k) { P.push({ vis: tiraLava(k) + (k === 2 ? '<p class="md-big">1, 2, 3… 20</p>' : ''), txt: 'PASO ' + (k + 1) + ': ' + x[2] + '.' }); });
      P.push({ vis: tiraLava(4) + '<p class="md-big">✨ ¡MANOS LIMPIAS!</p>', txt: 'CINCO PASOS, SIEMPRE EN EL MISMO ORDEN. SOLO CON AGUA NO ALCANZA: EL JABÓN ES EL QUE SACA LOS MICROBIOS.' });
      return P; });
  } };
  M.lavado_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(LAVA.length, u); return { cons: 'EN LOS PASOS PARA LAVARSE LAS MANOS FALTA UNO. ¿CUÁL ES?', html: tiraLava(4, k), ops: LAVA.map(function (x) { return x[0] + ' ' + x[1]; }).filter(function (x, j) { return j === k || j === (k + 2) % 5 || j === (k + 3) % 5; }), ok: LAVA[k][0] + ' ' + LAVA[k][1], ayuda: 'MIRÁ QUÉ VA ANTES Y QUÉ VA DESPUÉS DEL ❓.', bien: '¡SÍ! ' + LAVA[k][2] + '.' }; });
  } };

  // Observar y registrar (Naturales 1, misión 1): miro con atención, cuento y anoto en una tabla.
  var OBS = [['✋', 'MI MANO', 'CUENTO LOS DEDOS', 'DEDOS', 5, '☝️'], ['👁️', 'MI CARA', 'ME MIRO EN EL ESPEJO Y CUENTO LOS OJOS', 'OJOS', 2, '👁️'], ['🦷', 'MI SONRISA', 'ME MIRO EN EL ESPEJO Y CUENTO LOS DIENTES DE ARRIBA', 'DIENTES DE ARRIBA', 10, '🦷'], ['🦶', 'MI PIE', 'CUENTO LOS DEDOS', 'DEDOS DEL PIE', 5, '🟤']];
  function tablaReg(L, hasta, marca) { return '<table class="md-reg"><tr><th>QUÉ OBSERVÉ</th><th>LO QUE ANOTÉ</th></tr>' + L.map(function (x, j) { return '<tr class="' + (j === marca ? 'on' : '') + '"><td>' + x[0] + ' ' + x[1] + '</td><td>' + (j < hasta ? x[4] + ' ' + x[3] : '…') + '</td></tr>'; }).join('') + '</table>'; }
  M.registro = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('o', 'Observo', OBS.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var k = +(o.o || 0), x = OBS[k] || OBS[0];
      return [{ vis: '<div class="md-emo">👀 ' + x[0] + '</div><p class="md-big">' + x[1] + '</p>', txt: '<b>OBSERVAR</b> ES MIRAR CON MUCHA ATENCIÓN. HOY OBSERVAMOS ' + x[1] + '.' },
        { vis: '<div class="md-emo">' + x[0] + '</div><p class="md-big">' + Array.apply(null, Array(x[4])).map(function (_, j) { return j + 1; }).join(' · ') + '</p>', txt: x[2] + ': SON <b>' + x[4] + '</b>.' },
        { vis: tablaReg([x], 1, 0), txt: '<b>REGISTRAR</b> ES ANOTAR LO QUE OBSERVAMOS. LO ESCRIBIMOS EN UNA TABLA: ' + x[1] + ', ' + x[4] + ' ' + x[3] + '.' },
        { vis: tablaReg(OBS, OBS.length), txt: 'EL REGISTRO GUARDA LO QUE VIMOS, NO LO QUE IMAGINAMOS. ASÍ NO NOS OLVIDAMOS Y PODEMOS COMPARAR.' }]; });
  } };
  M.registro_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(OBS.length, u), x = OBS[k], L = OBS.map(function (y, j) { return j === k ? [y[0], y[1], y[2], y[3], '…', y[5]] : y; });
      var tab = tablaReg(L, OBS.length, k).replace(/<td>… [^<]*<\/td>/, '<td>❓</td>').replace(/MI (MANO|CARA|SONRISA|PIE)/g, 'SU $1');
      return { cons: 'TOMI OBSERVÓ ' + x[1].replace('MI ', 'SU ') + '. CONTÁ Y ELEGÍ QUÉ TIENE QUE ANOTAR EN EL REGISTRO.', html: '<p class="md-big">' + Array.apply(null, Array(x[4])).map(function () { return x[5]; }).join(' ') + '</p>' + tab, ops: [x[4], x[4] + 1, x[4] + 2].map(function (v) { return v + ' ' + x[3]; }), ok: x[4] + ' ' + x[3], ayuda: 'CONTÁ LOS DIBUJOS DE A UNO, SIN SALTEARTE NINGUNO.', bien: '¡SÍ! ANOTA ' + x[4] + ' ' + x[3] + '.' }; });
  } };

  // Medir y comparar con cuadraditos (Naturales 1, misión 1): una tira por parte del cuerpo.
  var MIDE = { TOMI: [['✋', 'MANO', 4], ['🦶', 'PIE', 7], ['💪', 'BRAZO', 15]], SOFI: [['✋', 'MANO', 3], ['🦶', 'PIE', 6], ['💪', 'BRAZO', 13]] };
  function tiras(L, hasta, gana) { return '<div class="md-cuad">' + L.slice(0, hasta).map(function (x, j) { return '<p class="' + (j === gana ? 'on' : '') + '"><b>' + x[0] + ' ' + x[1] + '</b><span>' + Array.apply(null, Array(x[2])).map(function () { return '<i></i>'; }).join('') + '</span><em>' + x[2] + '</em></p>'; }).join('') + '</div>'; }
  M.medir = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('q', 'Quién mide', Object.keys(MIDE).map(function (k) { return [k, k]; }), 'TOMI'), function (o) { var L = MIDE[o.q] || MIDE.TOMI, q = o.q || 'TOMI', mx = 0;
      L.forEach(function (x, j) { if (x[2] > L[mx][2]) mx = j; });
      var P = [{ vis: '<div class="md-emo">📏 ⬜⬜⬜</div>', txt: q + ' VA A <b>MEDIR</b> PARTES DE SU CUERPO CON CUADRADITOS DEL MISMO TAMAÑO.' }];
      L.forEach(function (x, k) { P.push({ vis: tiras(L, k + 1), txt: 'APOYA ' + (x[1] === 'MANO' ? 'LA ' : 'EL ') + x[1] + ' Y CUENTA: OCUPA <b>' + x[2] + ' CUADRADITOS</b>. LO ANOTA.' }); });
      P.push({ vis: tiras(L, L.length, mx), txt: '<b>COMPARAMOS</b>: LA TIRA MÁS LARGA ES ' + (L[mx][1] === 'MANO' ? 'LA ' : 'EL ') + L[mx][1] + ', CON ' + L[mx][2] + ' CUADRADITOS. ¡ES LA PARTE MÁS LARGA!' });
      return P; });
  } };
  M.medir_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var nom = ['SOFI', 'TOMI', 'ANA', 'LUCAS'], par = N.rot(2, u), a = 2 + Math.floor(Math.random() * 9), b = a + 1 + Math.floor(Math.random() * 4), ia = Math.floor(Math.random() * 4), ib = (ia + 1 + Math.floor(Math.random() * 3)) % 4, L = mezclar([['✋', 'MANO DE ' + nom[ia], a], ['✋', 'MANO DE ' + nom[ib], b]]);
      if (par) return { cons: '¿CUÁNTOS CUADRADITOS MIDE LA ' + L[0][1] + '?', html: tiras([L[0]], 1).replace(/<em>\d+<\/em>/, '<em>?</em>'), ops: [L[0][2], L[0][2] + 1, L[0][2] - 1].map(String), ok: String(L[0][2]), ayuda: 'CONTÁ LOS CUADRADITOS DE A UNO.', bien: '¡SÍ! MIDE ' + L[0][2] + ' CUADRADITOS.' };
      return { cons: '¿QUIÉN TIENE LA MANO MÁS LARGA?', html: tiras(L, 2), ops: [nom[ia], nom[ib]], ok: nom[ib], ayuda: 'MIRÁ CUÁL TIRA TIENE MÁS CUADRADITOS.', bien: '¡SÍ! LA MANO DE ' + nom[ib] + ': ' + b + ' CUADRADITOS.' }; });
  } };


  // ============ ANIMALES POR FUERA (Naturales 1, misión 2): cubierta con lupa, cómo se desplazan, qué comen, la boca y agrupar ============
  function artA(n) { return ['GALLINA', 'RANA', 'VACA', 'TORTUGA', 'SERPIENTE', 'MARIPOSA', 'VÍBORA', 'LAGARTIJA', 'PALOMA', 'LOMBRIZ', 'JIRAFA', 'OVEJA', 'MEDUSA', 'HORMIGA', 'BALLENA', 'GARZA', 'PLANTA', 'PIEDRA', 'OLA'].indexOf(n) >= 0 ? 'LA ' : 'EL '; }
  // --- cubierta: lo que se ve con la lupa ---
  var CUB = { PELOS: ['#C68B59', 'MUCHOS PELITOS FINOS, UNO AL LADO DEL OTRO', 'SUAVES: ABRIGAN Y GUARDAN EL CALOR DEL CUERPO', ['🐶', '🐄', '🐻', '🐴']],
    PLUMAS: ['#E1F5FE', 'PLUMAS QUE SE ENCIMAN COMO LAS TEJAS DE UN TECHO', 'LIVIANAS: ABRIGAN Y AYUDAN A VOLAR', ['🦜', '🐔', '🦆', '🕊️']],
    ESCAMAS: ['#80CBC4', 'PLAQUITAS DURAS EN FILAS, UNA ENCIMA DE OTRA', 'DURAS Y LISAS: PROTEGEN LA PIEL', ['🐟', '🐍', '🦎', '🦈']],
    'CAPARAZÓN': ['#8D6E63', 'UNA CAJA DURA HECHA DE PLACAS', 'MUY DURO: ES COMO UNA CASITA QUE LLEVA PUESTA', ['🐢']],
    'PIEL DESNUDA': ['#81C784', 'PIEL SIN PELOS, SIN PLUMAS Y SIN ESCAMAS', 'HÚMEDA Y RESBALOSA: TIENE QUE ESTAR SIEMPRE MOJADA', ['🐸']] };
  var CUBA = [['PERRO', '🐶', 'PELOS'], ['VACA', '🐄', 'PELOS'], ['OSO', '🐻', 'PELOS'], ['LORO', '🦜', 'PLUMAS'], ['GALLINA', '🐔', 'PLUMAS'], ['PATO', '🦆', 'PLUMAS'], ['PEZ', '🐟', 'ESCAMAS'], ['VÍBORA', '🐍', 'ESCAMAS'], ['LAGARTIJA', '🦎', 'ESCAMAS'], ['TORTUGA', '🐢', 'CAPARAZÓN'], ['RANA', '🐸', 'PIEL DESNUDA']];
  var nLupa = 0;
  function textura(t) { var s = '', x, y, f;
    if (t === 'PELOS') { for (y = 18, f = 0; y < 210; y += 11, f++) for (x = 40 + (f % 2) * 5; x < 240; x += 10) s += '<path d="M' + x + ',' + y + ' q3,-8 8,-12" stroke="#7B4A22" stroke-width="2.4" fill="none" stroke-linecap="round"/>'; }
    else if (t === 'PLUMAS') { for (y = 20, f = 0; y < 220; y += 30, f++) for (x = 30 + (f % 2) * 22; x < 260; x += 44) s += '<g transform="rotate(-20 ' + x + ' ' + y + ')"><ellipse cx="' + x + '" cy="' + y + '" rx="26" ry="13" fill="' + (f % 2 ? '#4FC3F7' : '#29B6F6') + '" stroke="#0277BD" stroke-width="2"/><line x1="' + (x - 24) + '" y1="' + y + '" x2="' + (x + 24) + '" y2="' + y + '" stroke="#01579B" stroke-width="2"/></g>'; }
    else if (t === 'ESCAMAS') { for (y = 14, f = 0; y < 224; y += 15, f++) for (x = 28 + (f % 2) * 13; x < 262; x += 26) s += '<path d="M' + (x - 13) + ',' + y + ' a13,13 0 0,0 26,0" fill="#4DB6AC" stroke="#00695C" stroke-width="2"/>'; }
    else if (t === 'CAPARAZÓN') { for (y = 10, f = 0; y < 230; y += 40, f++) for (x = 30 + (f % 2) * 34; x < 270; x += 68) s += '<polygon points="' + [0, 60, 120, 180, 240, 300].map(function (a) { return (x + 30 * Math.cos(a * Math.PI / 180)).toFixed(1) + ',' + (y + 30 * Math.sin(a * Math.PI / 180)).toFixed(1); }).join(' ') + '" fill="#A1887F" stroke="#4E342E" stroke-width="5"/>'; }
    else { s += '<ellipse cx="100" cy="70" rx="22" ry="12" fill="#388E3C"/><ellipse cx="180" cy="150" rx="18" ry="10" fill="#388E3C"/><ellipse cx="90" cy="160" rx="14" ry="8" fill="#388E3C"/><ellipse cx="170" cy="60" rx="30" ry="9" fill="#fff" opacity=".5"/><ellipse cx="120" cy="120" rx="16" ry="6" fill="#fff" opacity=".45"/>'; }
    return s; }
  function lupa(t, pie) { var id = 'mdlupa' + (++nLupa);
    return S(300, 250, '<defs><clipPath id="' + id + '"><circle cx="140" cy="115" r="92"/></clipPath></defs><g clip-path="url(#' + id + ')">' + rc(40, 15, 200, 200, CUB[t][0]) + textura(t) + '</g>' + ci(140, 115, 92, 'none') + '<circle cx="140" cy="115" r="96" fill="none" stroke="#37474F" stroke-width="10"/>' + '<line x1="208" y1="183" x2="268" y2="243" stroke="#5D4037" stroke-width="20" stroke-linecap="round"/>' + (pie ? tx(140, 236, pie, { a: 'middle', s: 16, w: 900 }) : '')); }
  M.cubierta = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    var L = Array.isArray(p.solo) && p.solo.length ? CUBA.filter(function (a) { return p.solo.indexOf(a[2]) >= 0; }) : CUBA;
    escena(el, sel('a', 'Animal', L.map(function (a, i) { return [i, a[0]]; }), 0), function (o) { var a = L[+(o.a || 0)] || L[0], c = CUB[a[2]];
      return [{ vis: '<div class="md-emo">' + a[1] + '</div><p class="md-big">' + a[0] + '</p>', txt: 'VAMOS A MIRAR EL CUERPO DE ' + artA(a[0]) + a[0] + ' DE CERCA, CON UNA LUPA 🔍.' },
        { vis: lupa(a[2]), txt: 'CON LA LUPA VEMOS ' + c[1] + '.' },
        { vis: lupa(a[2], a[2]), txt: 'SU CUERPO ESTÁ CUBIERTO DE <b>' + a[2] + '</b>.' },
        { vis: '<div class="md-lupa2">' + lupa(a[2], a[2]) + '<div class="md-emo">' + a[1] + '</div></div>', txt: 'SI LO TOCÁRAMOS: ' + c[2] + '.' },
        { vis: card(a[1] + ' ' + a[0] + ' → ' + a[2]) + '<div class="md-emo md-chico">' + c[3].join(' ') + '</div>', txt: c[3].length > 1 ? 'OTROS ANIMALES TAMBIÉN TIENEN ' + a[2] + '. CAMBIÁ EL ANIMAL Y MIRÁ CON LA LUPA.' : 'POCOS ANIMALES TIENEN ' + a[2] + '. CAMBIÁ EL ANIMAL Y MIRÁ CON LA LUPA.' }]; });
  } };
  M.cubierta_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, T = p.todas ? Object.keys(CUB) : ['PELOS', 'PLUMAS', 'ESCAMAS'], L = CUBA.filter(function (a) { return T.indexOf(a[2]) >= 0; });
    elegir(el, api, function () { var a = L[N.rot(L.length, u)];
      if (Math.random() < 0.5) return { cons: 'ESTO SE VE CON LA LUPA. ¿DE QUÉ ESTÁ CUBIERTO ESTE ANIMAL?', html: lupa(a[2]), ops: mezclar([a[2]].concat(mezclar(T.filter(function (x) { return x !== a[2]; })).slice(0, 2))), ok: a[2], ayuda: 'PELOS: FINITOS. PLUMAS: COMO TEJAS. ESCAMAS: PLAQUITAS EN FILA.', bien: '¡SÍ! ' + a[2] + '.' };
      var otros = mezclar(T.filter(function (x) { return x !== a[2]; })).slice(0, 2).map(function (t) { return pick(L.filter(function (b) { return b[2] === t; })); });
      return { cons: 'LA LUPA MIRÓ A UNO DE ESTOS ANIMALES. ¿A CUÁL?', html: lupa(a[2]), ops: [a].concat(otros).map(function (b) { return b[1] + ' ' + b[0]; }), ok: a[1] + ' ' + a[0], ayuda: 'PRIMERO PENSÁ QUÉ CUBIERTA ES. DESPUÉS, QUÉ ANIMAL LA TIENE.', bien: '¡SÍ! ' + artA(a[0]) + a[0] + ' TIENE ' + a[2] + '.' }; });
  } };

  // --- desplazamiento: la pista con aire, tierra y agua ---
  var DMOV = { CAMINA: ['CAMINA', 'POR LA TIERRA'], VUELA: ['VUELA', 'POR EL AIRE'], NADA: ['NADA', 'EN EL AGUA'], SALTA: ['SALTA', 'POR LA TIERRA'], REPTA: ['REPTA', 'ARRASTRANDO EL CUERPO POR EL SUELO'] };
  var DES = [['PERRO', '🐶', [['CAMINA', 'CUATRO PATAS']]], ['CABALLO', '🐴', [['CAMINA', 'CUATRO PATAS LARGAS']]], ['LORO', '🦜', [['VUELA', 'DOS ALAS']]], ['PEZ', '🐟', [['NADA', 'ALETAS Y COLA']]],
    ['PATO', '🦆', [['CAMINA', 'DOS PATAS'], ['NADA', 'PATAS CON PIEL ENTRE LOS DEDOS'], ['VUELA', 'DOS ALAS']]], ['RANA', '🐸', [['SALTA', 'PATAS DE ATRÁS LARGAS Y FUERTES'], ['NADA', 'PATAS DE ATRÁS QUE EMPUJAN EL AGUA']]], ['CANGURO', '🦘', [['SALTA', 'PATAS DE ATRÁS LARGAS Y FUERTES']]],
    ['VÍBORA', '🐍', [['REPTA', '']]], ['LOMBRIZ', '🪱', [['REPTA', '']]], ['TORTUGA', '🐢', [['CAMINA', 'CUATRO PATAS CORTAS'], ['NADA', 'PATAS QUE USA COMO REMOS']]]];
  var CAMINO = { CAMINA: ['M30,190 L196,190', 226, 184], SALTA: ['M30,195 q25,-55 50,0 q25,-55 50,0 q25,-55 50,0', 206, 186], REPTA: ['M30,200 q15,-14 30,0 t30,0 t30,0 t30,0 t30,0', 208, 192], VUELA: ['M40,100 C110,20 190,110 250,44', 280, 36], NADA: ['M272,195 q15,-12 30,0 t30,0 t30,0', 382, 190] };
  function pista(e, modos, quien) { var s = '<defs><marker id="mdflc" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="3.2" markerHeight="3.2" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="' + C.coral + '"/></marker></defs>' + rc(0, 0, 400, 130, '#E3F2FD') + rc(0, 130, 262, 100, '#C5E1A5') + rc(262, 130, 138, 100, '#81D4FA') + '<path d="M270,150 q10,-6 20,0 t20,0 t20,0 t20,0 t20,0 t20,0" stroke="#fff" stroke-width="2" fill="none"/>' +
      tx(10, 22, '☁️ AIRE', { s: 13, w: 900, c: C.azul }) + tx(10, 150, '🌱 TIERRA', { s: 13, w: 900, c: C.verde }) + tx(390, 150, 'AGUA 💧', { a: 'end', s: 13, w: 900, c: '#01579B' });
    (modos || []).forEach(function (m) { var k = CAMINO[m]; s += '<path d="' + k[0] + '" stroke="' + C.coral + '" stroke-width="4" fill="none" stroke-dasharray="9 6" marker-end="url(#mdflc)"/>' + (m === 'CAMINA' ? em(80, 206, '🐾', 14) + em(140, 206, '🐾', 14) : '') + (quien !== false ? em(k[1], k[2], e, 30) : ''); });
    if (!modos || !modos.length) s += em(40, 180, e, 34);
    return S(400, 230, s); }
  M.desplazamiento = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    var L = Array.isArray(p.solo) && p.solo.length ? DES.filter(function (a) { return a[2].every(function (m) { return p.solo.indexOf(m[0]) >= 0; }); }) : DES;
    escena(el, sel('a', 'Animal', L.map(function (a, i) { return [i, a[0]]; }), 0), function (o) { var a = L[+(o.a || 0)] || L[0], art = artA(a[0]), P = [], ya = [];
      P.push({ vis: pista(a[1], []), txt: '¿CÓMO SE DESPLAZA ' + art + a[0] + '? PARA SABERLO, MIRAMOS SU CUERPO.' });
      a[2].forEach(function (m) { var sin = !m[1]; P.push({ vis: pista(a[1], ya.slice()) + card('👀 ' + (sin ? 'NO TIENE PATAS' : 'TIENE ' + m[1])), txt: sin ? 'MIRAMOS SU CUERPO: NO TIENE PATAS, NI ALAS, NI ALETAS.' : 'MIRAMOS SU CUERPO: TIENE ' + m[1] + '.' }); ya.push(m[0]); P.push({ vis: pista(a[1], ya.slice()), txt: (sin ? 'SIN PATAS, ' : 'CON SUS ' + m[1] + ', ') + '<b>' + DMOV[m[0]][0] + '</b> ' + DMOV[m[0]][1] + '.' }); });
      P.push({ vis: pista(a[1], ya) + card(a[1] + ' ' + a[0] + ': ' + ya.join(', ')), txt: a[2].length > 1 ? 'SE DESPLAZA DE ' + a[2].length + ' FORMAS DISTINTAS. ¡HAY ANIMALES QUE SE MUEVEN DE VARIAS MANERAS!' : 'LAS PARTES DE SU CUERPO NOS DAN LA PISTA. CAMBIÁ EL ANIMAL.' });
      return P; });
  } };
  M.desplazamiento_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, T = Array.isArray(p.solo) && p.solo.length ? p.solo : Object.keys(DMOV), L = [];
    DES.forEach(function (a) { if (a[2].length === 1 && T.indexOf(a[2][0][0]) >= 0) L.push(a); });
    elegir(el, api, function () { var a = L[N.rot(L.length, u)], m = a[2][0];
      if (Math.random() < 0.5) return { cons: (m[1] ? 'UN ANIMAL TIENE ' + m[1] : 'UN ANIMAL NO TIENE PATAS, NI ALAS, NI ALETAS') + '. ¿CÓMO SE DESPLAZA?', html: '<div class="md-emo">❓</div>', ops: mezclar([m[0]].concat(mezclar(T.filter(function (x) { return x !== m[0]; })).slice(0, 2))), ok: m[0], ayuda: 'MIRÁ LA PARTE DEL CUERPO QUE USA PARA MOVERSE.', bien: '¡SÍ! COMO ' + artA(a[0]) + a[0] + ' ' + a[1] + '.' };
      var otros = mezclar(L.filter(function (b) { return b[2][0][0] !== m[0]; })), ops = [a], vistos = [m[0]]; otros.forEach(function (b) { if (ops.length < 3 && vistos.indexOf(b[2][0][0]) < 0) { ops.push(b); vistos.push(b[2][0][0]); } });
      return { cons: 'UN ANIMAL DEJÓ ESTE CAMINO. ¿QUIÉN FUE?', html: pista('', [m[0]], false), ops: ops.map(function (b) { return b[1] + ' ' + b[0]; }), ok: a[1] + ' ' + a[0], ayuda: 'MIRÁ POR DÓNDE VA EL CAMINO: AIRE, TIERRA O AGUA.', bien: '¡SÍ! ' + artA(a[0]) + a[0] + ' ' + DMOV[m[0]][0] + '.' }; });
  } };

  // --- dieta: el plato de cada animal ---
  var COMI = { '🥕': ['ZANAHORIA', 0], '🥬': ['LECHUGA', 0], '🌿': ['PASTO', 0], '🍃': ['HOJAS', 0], '🌽': ['MAÍZ', 0], '🫐': ['FRUTITAS', 0], '🌻': ['SEMILLAS', 0], '🦓': ['CEBRA', 1], '🐃': ['BÚFALO', 1], '🐭': ['RATÓN', 1], '🐟': ['PEZ', 1], '🪰': ['MOSCA', 1], '🦗': ['GRILLO', 1], '🐛': ['GUSANO', 1] };
  var DIETA = [['CONEJO', '🐰', ['🥕', '🥬', '🌿']], ['VACA', '🐄', ['🌿', '🍃']], ['JIRAFA', '🦒', ['🍃', '🌿']], ['PALOMA', '🕊️', ['🌻', '🌽']], ['LEÓN', '🦁', ['🦓', '🐃']], ['ÁGUILA', '🦅', ['🐭', '🐟']], ['RANA', '🐸', ['🪰', '🦗']], ['GALLINA', '🐔', ['🌽', '🐛', '🦗']], ['OSO', '🐻', ['🫐', '🐟', '🍃']], ['CERDO', '🐷', ['🌽', '🥕', '🐛']]];
  var GRUPO_D = ['🌱 COME PLANTAS', '🐾 COME OTROS ANIMALES', '🍽️ COME DE TODO'];
  function grupoD(a) { var t = a[2].map(function (f) { return COMI[f][1]; }); return t.indexOf(0) >= 0 && t.indexOf(1) >= 0 ? 2 : t[0]; }
  function plato(F, et) { return '<div class="md-plato">' + (F.length ? F.map(function (f) { return '<span><i>' + f + '</i><b>' + COMI[f][0] + '</b>' + (et ? '<small class="' + (COMI[f][1] ? 'ani' : 'pla') + '">' + (COMI[f][1] ? '🐾 ANIMAL' : '🌱 PLANTA') + '</small>' : '') + '</span>'; }).join('') : '<em>🍽️</em>') + '</div>'; }
  function tresD(k) { return '<div class="md-tira3">' + GRUPO_D.map(function (g, j) { return '<span class="' + (j === k ? 'on' : '') + '" style="font-size:1rem;font-weight:900">' + g + '</span>'; }).join('') + '</div>'; }
  M.dieta = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Animal', DIETA.map(function (a, i) { return [i, a[0]]; }), 0), function (o) { var a = DIETA[+(o.a || 0)] || DIETA[0], art = artA(a[0]), g = grupoD(a), P = [];
      P.push({ vis: '<div class="md-emo">' + a[1] + '</div>' + plato([]), txt: '¿QUÉ COME ' + art + a[0] + '? VAMOS A LLENAR SU PLATO.' });
      a[2].forEach(function (f, k) { P.push({ vis: '<div class="md-emo">' + a[1] + '</div>' + plato(a[2].slice(0, k + 1)), txt: 'COME ' + COMI[f][0] + ' ' + f + '.' }); });
      P.push({ vis: '<div class="md-emo">' + a[1] + '</div>' + plato(a[2], true), txt: 'AHORA MIRAMOS CADA ALIMENTO: ¿ES UNA PLANTA 🌱 O UN ANIMAL 🐾?' });
      P.push({ vis: plato(a[2], true) + tresD(g), txt: g === 2 ? 'EN SU PLATO HAY PLANTAS Y ANIMALES: <b>COME DE TODO</b>.' : g === 0 ? 'EN SU PLATO HAY SOLO PLANTAS: <b>COME PLANTAS</b>.' : 'EN SU PLATO HAY SOLO ANIMALES: <b>COME OTROS ANIMALES</b>.' });
      return P; });
  } };
  M.dieta_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var a = DIETA[N.rot(DIETA.length, u)], g = grupoD(a);
      if (Math.random() < 0.5) return { cons: 'ESTE ES EL PLATO ' + (a[0] === 'ÁGUILA' ? 'DEL ' : artA(a[0]) === 'LA ' ? 'DE LA ' : 'DEL ') + a[1] + ' ' + a[0] + '. ¿CÓMO SE ALIMENTA?', html: plato(a[2]), ops: GRUPO_D.slice(), ok: GRUPO_D[g], ayuda: 'MIRÁ CADA ALIMENTO: ¿ES PLANTA O ANIMAL? ¿HAY DE LOS DOS?', bien: '¡SÍ! ' + GRUPO_D[g].slice(3) + '.' };
      var otros = mezclar(DIETA.filter(function (b) { return grupoD(b) !== g; })), ops = [a], gs = [g]; otros.forEach(function (b) { if (ops.length < 3 && gs.indexOf(grupoD(b)) < 0) { ops.push(b); gs.push(grupoD(b)); } });
      return { cons: '¿DE QUIÉN ES ESTE PLATO?', html: plato(a[2]), ops: ops.map(function (b) { return b[1] + ' ' + b[0]; }), ok: a[1] + ' ' + a[0], ayuda: 'PENSÁ: ¿ES UN PLATO DE PLANTAS, DE ANIMALES O DE LAS DOS COSAS? ¿QUIÉN COME ASÍ?', bien: '¡SÍ! ES EL PLATO ' + (artA(a[0]) === 'LA ' ? 'DE LA ' : 'DEL ') + a[0] + '.' }; });
  } };

  // --- la boca da pistas: dientes filosos, chatos o de los dos; picos ---
  var BOCA = { filosos: ['DIENTES FILOSOS Y PUNTIAGUDOS', 'CORTAN Y DESGARRAN LA CARNE, COMO UN CUCHILLO', 1], chatos: ['DIENTES CHATOS Y ANCHOS', 'MUELEN EL PASTO Y LAS HOJAS, COMO DOS PIEDRAS', 0],
    mixtos: ['DIENTES FILOSOS ADELANTE Y CHATOS ATRÁS', 'CORTAN Y TAMBIÉN MUELEN: SIRVEN PARA TODO', 2], gancho: ['UN PICO CON LA PUNTA EN FORMA DE GANCHO', 'DESGARRA LA CARNE DE SUS PRESAS', 1], fuerte: ['UN PICO CORTO, CURVO Y MUY FUERTE', 'ROMPE SEMILLAS DURAS Y ABRE FRUTAS', 0] };
  var BOCAS = [['LEÓN', '🦁', 'filosos'], ['GATO', '🐱', 'filosos'], ['VACA', '🐄', 'chatos'], ['CABALLO', '🐴', 'chatos'], ['OSO', '🐻', 'mixtos'], ['CERDO', '🐷', 'mixtos'], ['ÁGUILA', '🦅', 'gancho'], ['LORO', '🦜', 'fuerte']];
  function dibBoca(t) { var s = '', i, x;
    if (t === 'gancho' || t === 'fuerte') { s = rc(0, 0, 300, 190, '#FFF8E1') + (t === 'gancho' ? '<path d="M40,70 Q170,40 250,90 Q262,118 238,132 Q236,108 214,104 L40,104 Z" fill="#FBC02D" stroke="#5D4037" stroke-width="3"/><path d="M40,110 L200,110 Q160,140 40,132 Z" fill="#F9A825" stroke="#5D4037" stroke-width="3"/>'
        : '<path d="M60,60 Q150,20 210,80 Q232,120 200,150 Q196,112 168,104 L60,104 Z" fill="#424242" stroke="#212121" stroke-width="3"/><path d="M60,110 L160,110 Q170,150 120,156 Q80,150 60,134 Z" fill="#616161" stroke="#212121" stroke-width="3"/>') + ci(28, 70, 9, '#fff', C.osc) + ci(28, 70, 4, C.osc); return S(300, 190, s); }
    s = rc(20, 20, 260, 40, '#F48FB1', '#AD1457', 18) + rc(20, 130, 260, 40, '#F48FB1', '#AD1457', 18) + rc(20, 60, 260, 70, '#4A1C2A');
    for (i = 0; i < 8; i++) { x = 30 + i * 30; var fil = t === 'filosos' || (t === 'mixtos' && i < 4);
      s += fil ? '<polygon points="' + x + ',60 ' + (x + 26) + ',60 ' + (x + 13) + ',' + (i % 3 === 1 ? 104 : 92) + '" fill="#fff" stroke="' + C.osc + '" stroke-width="2"/><polygon points="' + (x + 2) + ',130 ' + (x + 28) + ',130 ' + (x + 15) + ',' + (i % 3 === 1 ? 88 : 100) + '" fill="#fff" stroke="' + C.osc + '" stroke-width="2"/>'
        : rc(x + 1, 60, 27, 26, '#fff', C.osc, 4) + rc(x + 1, 104, 27, 26, '#fff', C.osc, 4); }
    if (t === 'mixtos') s += tx(80, 186, 'ADELANTE', { a: 'middle', s: 12, w: 900, c: C.coral }) + tx(210, 186, 'ATRÁS', { a: 'middle', s: 12, w: 900, c: C.coral });
    return S(300, 192, s); }
  M.dientes = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Animal', BOCAS.map(function (a, i) { return [i, a[0]]; }), 0), function (o) { var a = BOCAS[+(o.a || 0)] || BOCAS[0], b = BOCA[a[2]], art = artA(a[0]);
      return [{ vis: '<div class="md-emo">' + a[1] + '</div><p class="md-big">' + a[0] + '</p>', txt: 'LA BOCA DA PISTAS DE LO QUE COME UN ANIMAL. MIRAMOS LA BOCA DE ' + art + a[0] + '.' },
        { vis: dibBoca(a[2]), txt: 'TIENE ' + b[0] + '.' },
        { vis: dibBoca(a[2]) + card('🔧 ' + b[1]), txt: 'PARA QUÉ LE SIRVE: ' + b[1] + '.' },
        { vis: dibBoca(a[2]) + tresD(b[2]), txt: 'POR ESO PENSAMOS QUE ' + art + a[0] + ' <b>' + GRUPO_D[b[2]].slice(3) + '</b>. CAMBIÁ EL ANIMAL Y COMPARÁ LAS BOCAS.' }]; });
  } };
  M.dientes_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var a = BOCAS[N.rot(BOCAS.length, u)], b = BOCA[a[2]];
      return { cons: 'ESTA ES LA BOCA DE UN ANIMAL: TIENE ' + b[0] + '. ¿QUÉ COME?', html: dibBoca(a[2]), ops: GRUPO_D.slice(), ok: GRUPO_D[b[2]], ayuda: 'FILOSOS CORTAN CARNE; CHATOS MUELEN PLANTAS; LOS DOS, DE TODO.', bien: '¡SÍ! ES LA BOCA ' + (artA(a[0]) === 'LA ' ? 'DE LA ' : 'DEL ') + a[1] + ' ' + a[0] + '.' }; });
  } };

  // --- agrupar: los mismos animales, en aros distintos según el rasgo que elegimos ---
  var AGR = [['VACA', '🐄', 'PELOS', 'CAMINA', 'PLANTAS'], ['LEÓN', '🦁', 'PELOS', 'CAMINA', 'OTROS ANIMALES'], ['LORO', '🦜', 'PLUMAS', 'VUELA', 'PLANTAS'], ['GALLINA', '🐔', 'PLUMAS', 'CAMINA', 'DE TODO'], ['TIBURÓN', '🦈', 'ESCAMAS', 'NADA', 'OTROS ANIMALES'], ['VÍBORA', '🐍', 'ESCAMAS', 'REPTA', 'OTROS ANIMALES'],
    ['CONEJO', '🐰', 'PELOS', 'SALTA', 'PLANTAS'], ['ÁGUILA', '🦅', 'PLUMAS', 'VUELA', 'OTROS ANIMALES'], ['OSO', '🐻', 'PELOS', 'CAMINA', 'DE TODO'], ['PALOMA', '🕊️', 'PLUMAS', 'VUELA', 'PLANTAS'], ['CABALLO', '🐴', 'PELOS', 'CAMINA', 'PLANTAS'], ['LAGARTIJA', '🦎', 'ESCAMAS', 'CAMINA', 'OTROS ANIMALES']];
  var CRIT = [['CUBIERTA', 2, 'DE QUÉ ESTÁ CUBIERTO'], ['SE MUEVE', 3, 'CÓMO SE DESPLAZA'], ['COME', 4, 'QUÉ COME']];
  function aros(L, k, hasta) { var vals = []; L.forEach(function (a) { if (vals.indexOf(a[k]) < 0) vals.push(a[k]); });
    var dentro = vals.slice(0, hasta), fuera = L.filter(function (a) { return dentro.indexOf(a[k]) < 0; });
    return '<div class="md-aros">' + vals.map(function (v, j) { return '<div class="' + (j < hasta ? 'on' : '') + '"><h4>' + v + '</h4>' + (j < hasta ? L.filter(function (a) { return a[k] === v; }).map(function (a) { return ficha(a[1], a[0]); }).join('') : '') + '</div>'; }).join('') + '</div>' + (fuera.length ? fila(fuera.map(function (a) { return ficha(a[1], a[0]); }).join('')) : ''); }
  M.agrupar = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = AGR.slice(0, 6);
    escena(el, sel('c', 'Rasgo', CRIT.map(function (c, i) { return [i, c[0]]; }), p.criterio || 0), function (o) { var c = CRIT[+(o.c || 0)] || CRIT[0], vals = [], P = [];
      L.forEach(function (a) { if (vals.indexOf(a[c[1]]) < 0) vals.push(a[c[1]]); });
      P.push({ vis: fila(L.map(function (a) { return ficha(a[1], a[0]); }).join('')), txt: 'TENEMOS SEIS ANIMALES MEZCLADOS. ¿CÓMO LOS PODEMOS AGRUPAR?' });
      P.push({ vis: card('🔎 RASGO ELEGIDO: ' + c[2]) + aros(L, c[1], 0), txt: 'PRIMERO ELEGIMOS <b>UN RASGO</b> PARA MIRAR: ' + c[2] + '. HACEMOS UN ARO PARA CADA RESPUESTA.' });
      vals.forEach(function (v, j) { var g = L.filter(function (a) { return a[c[1]] === v; }); P.push({ vis: aros(L, c[1], j + 1), txt: g.map(function (a) { return a[0]; }).join(g.length > 2 ? ', ' : ' Y ').replace(/, ([^,]*)$/, ' Y $1') + (g.length > 1 ? ' VAN' : ' VA') + ' AL ARO <b>' + v + '</b>.' }); });
      P.push({ vis: aros(L, c[1], vals.length), txt: 'CADA GRUPO JUNTA A LOS QUE SE PARECEN EN ESE RASGO. ELEGÍ OTRO RASGO ARRIBA: ¡LOS MISMOS ANIMALES QUEDAN EN OTROS GRUPOS!' });
      return P; });
  } };
  function particion(L, k) { var g = {}; L.forEach(function (a, i) { (g[a[k]] = g[a[k]] || []).push(i); }); return Object.keys(g).map(function (v) { return g[v].join(','); }).sort().join('|'); }
  M.agrupar_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var modo = N.rot(2, u);
      if (modo === 0) { var c, v, dentro, intruso, n = 0; do { c = pick(CRIT); v = pick(AGR)[c[1]]; dentro = mezclar(AGR.filter(function (a) { return a[c[1]] === v; })).slice(0, 3); intruso = pick(AGR.filter(function (a) { return a[c[1]] !== v; })); n++; } while (dentro.length < 3 && n < 50);
        var g = mezclar(dentro.concat([intruso]));
        return { cons: 'SOFI ARMÓ EL GRUPO <b>«' + c[0] + ': ' + v + '»</b>. ¿QUIÉN NO VA EN ESTE GRUPO?', html: '<div class="md-aros"><div class="on"><h4>' + c[0] + ': ' + v + '</h4>' + g.map(function (a) { return ficha(a[1], a[0]); }).join('') + '</div></div>', ops: g.map(function (a) { return a[1] + ' ' + a[0]; }), ok: intruso[1] + ' ' + intruso[0], ayuda: 'MIRÁ EL RASGO DEL GRUPO Y PENSÁ CADA ANIMAL.', bien: '¡SÍ! ' + artA(intruso[0]) + intruso[0] + ' NO VA: ' + (c[1] === 2 ? 'TIENE ' : c[1] === 3 ? '' : 'COME ') + intruso[c[1]] + '.' }; }
      var L, cr, m = 0; do { L = mezclar(AGR.slice()).slice(0, 5); cr = pick(CRIT); m++; } while (m < 80 && (particion(L, cr[1]).split('|').length < 2 || CRIT.some(function (o) { return o !== cr && particion(L, o[1]) === particion(L, cr[1]); })));
      var vals = []; L.forEach(function (a) { if (vals.indexOf(a[cr[1]]) < 0) vals.push(a[cr[1]]); });
      return { cons: 'TOMI ARMÓ ESTOS GRUPOS. ¿QUÉ RASGO ELIGIÓ?', html: '<div class="md-aros">' + vals.map(function (v) { return '<div class="on"><h4>?</h4>' + L.filter(function (a) { return a[cr[1]] === v; }).map(function (a) { return ficha(a[1], a[0]); }).join('') + '</div>'; }).join('') + '</div>', ops: CRIT.map(function (c) { return c[2]; }), ok: cr[2], ayuda: 'BUSCÁ QUÉ TIENEN IGUAL LOS QUE ESTÁN EN EL MISMO ARO.', bien: '¡SÍ! LOS AGRUPÓ POR ' + cr[2] + '.' }; });
  } };


  // ============ PLANTAS POR FUERA (Naturales 1, misión 3): hojas, árbol-arbusto-hierba, lo que necesitan, experimento y cuaderno de campo ============
  // hojas: [planta, forma, borde]
  var HOJAS = [['LIMONERO', 'ALARGADA', 'LISO'], ['ROSAL', 'ALARGADA', 'CON DIENTES'], ['CAPUCHINA', 'REDONDA', 'LISO'], ['MALVA', 'REDONDA', 'CON DIENTES'], ['PLÁTANO', 'COMO UNA MANO', 'CON DIENTES'], ['PINO', 'COMO UNA AGUJA', 'LISO']];
  function delP(n) { return (['MALVA', 'CAPUCHINA'].indexOf(n) >= 0 ? 'DE LA ' : 'DEL ') + n; }
  var FORMAS = ['ALARGADA', 'REDONDA', 'COMO UNA MANO', 'COMO UNA AGUJA'];
  function puntoHoja(f, t) { var th = 2 * Math.PI * t, r;
    if (f === 'REDONDA') return [0.82 * Math.sin(th), -0.82 * Math.cos(th)];
    if (f === 'COMO UNA MANO') { var ph = th > Math.PI ? th - 2 * Math.PI : th; r = 0.42 + 0.55 * Math.pow(Math.abs(Math.cos(2.5 * ph)), 1.6); return [r * Math.sin(th), -r * Math.cos(th)]; }
    return [0.4 * Math.sin(th) * (0.7 + 0.3 * Math.abs(Math.sin(th))), -Math.cos(th)]; }
  function baseHoja(f) { return f === 'REDONDA' ? 0.82 : f === 'COMO UNA MANO' ? 0.42 : 1; }
  // dibuja una hoja: o = {borde: resalta el borde, nerv: nervaduras, pec: pecíolo, tap: zonas para tocar, marca: parte resaltada}
  function hojaSVG(f, dientes, cx, cy, s, o) { o = o || {}; var g = '', i, n = 132, pts = [], tap = function (k, x) { return o.tap ? '<g data-t="' + k + '" class="nat-tap">' + x + '</g>' : x; };
    if (f === 'COMO UNA AGUJA') { for (i = -1; i <= 1; i++) g += '<line x1="' + cx + '" y1="' + (cy + s * 0.9) + '" x2="' + (cx + i * s * 0.45) + '" y2="' + (cy - s) + '" stroke="#2E7D32" stroke-width="' + (o.borde ? 6 : 5) + '" stroke-linecap="round"/>';
      return g + rc(cx - 7, cy + s * 0.85, 14, 12, '#8D6E63', null, 3); }
    for (i = 0; i < n; i++) { var q = puntoHoja(f, i / n), k = dientes ? (i % 2 ? 0.97 : 1.07) : 1; pts.push((cx + q[0] * s * k).toFixed(1) + ',' + (cy + q[1] * s * k).toFixed(1)); }
    var b = baseHoja(f), y0 = cy + s * b;
    g += tap('LÁMINA', '<polygon points="' + pts.join(' ') + '" fill="' + (o.marca === 'LÁMINA' ? '#AED581' : '#7CB342') + '" stroke="' + (o.borde ? C.coral : '#33691E') + '" stroke-width="' + (o.borde ? 4 : 2) + '" stroke-linejoin="round"/>');
    if (o.nerv !== false) { var nv = '', col = o.marca === 'NERVADURAS' ? C.coral : '#DCEDC8', w = o.marca === 'NERVADURAS' ? 4 : 2.5;
      if (f === 'COMO UNA MANO') [-2, -1, 0, 1, 2].forEach(function (j) { var a = j * 0.4 * Math.PI, rr = 0.85 * s; nv += '<line x1="' + cx + '" y1="' + y0 + '" x2="' + (cx + rr * Math.sin(a)).toFixed(1) + '" y2="' + (y0 - rr * Math.cos(a) * (Math.abs(j) === 2 ? -0.1 : 1) - (Math.abs(j) === 2 ? s * 0.3 : 0)).toFixed(1) + '" stroke="' + col + '" stroke-width="' + w + '"/>'; });
      else { var top = cy - s * (f === 'REDONDA' ? 0.78 : 0.95); nv += '<line x1="' + cx + '" y1="' + y0 + '" x2="' + cx + '" y2="' + top + '" stroke="' + col + '" stroke-width="' + w + '"/>';
        for (i = 1; i <= 4; i++) { var yy = y0 - (y0 - top) * i / 5, ww = s * (f === 'REDONDA' ? 0.55 : 0.28) * Math.sin(Math.PI * i / 5); nv += '<path d="M' + cx + ',' + yy.toFixed(1) + ' L' + (cx - ww).toFixed(1) + ',' + (yy - 16).toFixed(1) + ' M' + cx + ',' + yy.toFixed(1) + ' L' + (cx + ww).toFixed(1) + ',' + (yy - 16).toFixed(1) + '" stroke="' + col + '" stroke-width="' + (w - 0.5) + '" fill="none"/>'; } }
      g += tap('NERVADURAS', nv + (o.tap ? '<line x1="' + cx + '" y1="' + y0 + '" x2="' + cx + '" y2="' + (cy - s * 0.6) + '" stroke="transparent" stroke-width="22"/>' : '')); }
    if (o.pec !== false) g += tap('PECÍOLO', '<line x1="' + cx + '" y1="' + y0 + '" x2="' + cx + '" y2="' + (y0 + s * 0.45) + '" stroke="' + (o.marca === 'PECÍOLO' ? C.coral : '#558B2F') + '" stroke-width="' + (o.tap ? 9 : 6) + '" stroke-linecap="round"/>');
    return g; }
  function hojaBox(h, o, w) { w = w || 260; return S(w, 250, hojaSVG(h[1], h[2] === 'CON DIENTES', w / 2, 112, 92, o)); }
  M.hojas = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    if (p.modo === 'partes') { var PH = [['LÁMINA', 'LA PARTE ANCHA Y VERDE DE LA HOJA'], ['NERVADURAS', 'LAS RAYITAS: LLEVAN EL AGUA POR TODA LA HOJA'], ['PECÍOLO', 'EL PALITO QUE UNE LA HOJA CON EL TALLO']];
      escena(el, sel('h', 'Hoja', HOJAS.slice(0, 5).map(function (h, i) { return [i, 'HOJA ' + delP(h[0])]; }), 0), function (o) { var h = HOJAS[+(o.h || 0)] || HOJAS[0], P = [{ vis: hojaBox(h), txt: 'MIRAMOS DE CERCA UNA HOJA ' + delP(h[0]) + '. TIENE TRES PARTES.' }];
        PH.forEach(function (q, k) { P.push({ vis: hojaBox(h, { marca: q[0] }) + card('<b>' + q[0] + '</b>: ' + q[1]), txt: (k + 1) + '. <b>' + q[0] + '</b>: ' + q[1] + '.' }); });
        P.push({ vis: hojaBox(h) + fila(PH.map(function (q) { return ficha('🍃', q[0]); }).join('')), txt: 'CUANDO DIBUJAMOS UNA HOJA, DIBUJAMOS SUS TRES PARTES: LÁMINA, NERVADURAS Y PECÍOLO.' });
        return P; }); return; }
    escena(el, sel('h', 'Hoja', HOJAS.map(function (h, i) { return [i, 'HOJA ' + delP(h[0])]; }), 0), function (o) { var h = HOJAS[+(o.h || 0)] || HOJAS[0], aguja = h[1] === 'COMO UNA AGUJA';
      return [{ vis: hojaBox(h), txt: 'JUNTAMOS DEL SUELO UNA HOJA ' + delP(h[0]) + '. LA MIRAMOS CON ATENCIÓN.' },
        { vis: hojaBox(h) + card('📐 FORMA: ' + h[1]), txt: 'PRIMERO MIRAMOS SU <b>FORMA</b>: ES ' + h[1] + '.' },
        { vis: hojaBox(h, { borde: true }) + card('✂️ BORDE: ' + h[2]), txt: 'DESPUÉS RECORREMOS SU <b>BORDE</b>, LA ORILLA DE LA HOJA: ' + (h[2] === 'LISO' ? 'ES LISO, SIN PUNTITAS.' : 'TIENE DIENTES, COMO UNA SIERRA.') + (aguja ? ' ES TAN FINITA QUE PARECE UNA AGUJA.' : '') },
        { vis: hojaBox(h) + card('🍃 ' + h[0] + ': ' + h[1] + ', BORDE ' + h[2]), txt: 'ASÍ ES LA HOJA ' + delP(h[0]) + '. CAMBIÁ LA HOJA Y MIRÁ SU FORMA Y SU BORDE.' }]; });
  } };
  M.hojas_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    if (p.modo === 'partes') { tocar(el, api, function () { var q = ['LÁMINA', 'NERVADURAS', 'PECÍOLO'][N.rot(3, u)], h = pick(HOJAS.slice(0, 4)); return { cons: 'TOCÁ EN LA HOJA: <b>' + q + '</b>.', svg: hojaBox(h, { tap: true }), ok: q, ayuda: 'LÁMINA: LA PARTE ANCHA. NERVADURAS: LAS RAYITAS. PECÍOLO: EL PALITO.', bien: '¡SÍ! ESE ES EL ' + (q === 'NERVADURAS' ? 'LUGAR DE LAS NERVADURAS' : q) + '.' }; }); return; }
    elegir(el, api, function () { var h = HOJAS[N.rot(HOJAS.length, u)], q = p.que || (h[1] === 'COMO UNA AGUJA' || Math.random() < 0.5 ? 'forma' : 'borde');
      if (q === 'borde' && h[1] !== 'COMO UNA AGUJA') return { cons: '¿CÓMO ES EL BORDE DE ESTA HOJA?', html: hojaBox(h), ops: ['LISO', 'CON DIENTES'], ok: h[2], ayuda: 'RECORRÉ LA ORILLA CON EL DEDO: ¿TIENE PUNTITAS?', bien: '¡SÍ! BORDE ' + h[2] + '.' };
      return { cons: '¿QUÉ FORMA TIENE ESTA HOJA?', html: hojaBox(h), ops: FORMAS.slice(), ok: h[1], ayuda: 'MIRÁ EL CONTORNO DE LA HOJA.', bien: '¡SÍ! ES ' + h[1] + '.' }; });
  } };
  // comparar dos hojas: en qué se parecen y en qué son distintas
  var PARES = [[0, 1, 1, 1], [2, 3, 1, 0.8], [0, 0, 1, 0.6], [4, 3, 1, 1]];
  M.comparar_hojas = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Comparo', PARES.map(function (q, i) { return [i, HOJAS[q[0]][0] + ' Y ' + HOJAS[q[1]][0]]; }), 0), function (o) { var q = PARES[+(o.c || 0)] || PARES[0], a = HOJAS[q[0]], b = HOJAS[q[1]], misma = q[0] === q[1];
      var dos = function (op) { return S(400, 260, hojaSVG(a[1], a[2] === 'CON DIENTES', 105, 115, 88 * q[2], op) + hojaSVG(b[1], b[2] === 'CON DIENTES', 295, 115, 88 * q[3], op) + tx(105, 252, 'A: ' + a[0], { a: 'middle', s: 14, w: 900 }) + tx(295, 252, 'B: ' + b[0], { a: 'middle', s: 14, w: 900 })); };
      var cmp = function (t, x, y) { return '<p>' + (x === y ? '✅ ' : '❌ ') + t + ': ' + (x === y ? 'IGUAL (' + x + ')' : 'DISTINTO (' + x + ' / ' + y + ')') + '</p>'; };
      var ta = q[2] === q[3] ? 'IGUAL' : q[2] > q[3] ? 'A ES MÁS GRANDE' : 'B ES MÁS GRANDE';
      return [{ vis: dos(), txt: 'PONEMOS LAS DOS HOJAS UNA AL LADO DE LA OTRA' + (misma ? ': LAS DOS SON DEL MISMO LIMONERO.' : '.') },
        { vis: dos() + '<div class="md-pruebas">' + cmp('FORMA', a[1], b[1]) + '</div>', txt: 'COMPARAMOS LA <b>FORMA</b>: ' + (a[1] === b[1] ? 'LAS DOS SON ' + a[1] + '.' : 'A ES ' + a[1] + ' Y B ES ' + b[1] + '.') },
        { vis: dos({ borde: true }) + '<div class="md-pruebas">' + cmp('FORMA', a[1], b[1]) + cmp('BORDE', a[2], b[2]) + '</div>', txt: 'COMPARAMOS EL <b>BORDE</b>: ' + (a[2] === b[2] ? 'LOS DOS SON ' + a[2] + '.' : 'A ES ' + a[2] + ' Y B ES ' + b[2] + '.') },
        { vis: dos() + '<div class="md-pruebas">' + cmp('FORMA', a[1], b[1]) + cmp('BORDE', a[2], b[2]) + '<p>' + (q[2] === q[3] ? '✅ ' : '❌ ') + 'TAMAÑO: ' + ta + '</p></div>', txt: 'COMPARAMOS EL <b>TAMAÑO</b>: ' + (q[2] === q[3] ? 'SON PARECIDAS.' : ta + '.') },
        { vis: dos() + card(misma ? 'MISMA PLANTA: MISMA FORMA Y MISMO BORDE' : a[1] === b[1] ? 'SE PARECEN EN LA FORMA' : 'SON DE PLANTAS DISTINTAS'), txt: misma ? 'DOS HOJAS DE LA MISMA PLANTA SE PARECEN MUCHO, AUNQUE UNA SEA MÁS CHICA.' : 'COMPARAR ES BUSCAR EN QUÉ SE PARECEN Y EN QUÉ SON DISTINTAS. CAMBIÁ EL PAR Y PROBÁ.' }]; });
  } };

  // árbol, arbusto o hierba: tamaño al lado de un chico y cómo es el tallo
  var PORTE = [['PINO', 'ÁRBOL', 'UN SOLO TALLO GRUESO Y DURO: EL TRONCO', 'ES MUCHO MÁS ALTO QUE UN CHICO'], ['LIMONERO', 'ÁRBOL', 'UN SOLO TALLO GRUESO Y DURO: EL TRONCO', 'ES MÁS ALTO QUE UN CHICO'], ['ROSAL', 'ARBUSTO', 'MUCHOS TALLOS DUROS QUE SALEN DESDE ABAJO', 'ES MEDIANO, MÁS O MENOS COMO UN CHICO'], ['JAZMÍN', 'ARBUSTO', 'MUCHOS TALLOS DUROS QUE SALEN DESDE ABAJO', 'ES MEDIANO, MÁS O MENOS COMO UN CHICO'], ['PASTO', 'HIERBA', 'TALLOS FINITOS, BLANDOS Y VERDES', 'ES BAJITO: LLEGA AL TOBILLO'], ['TRÉBOL', 'HIERBA', 'TALLOS FINITOS, BLANDOS Y VERDES', 'ES BAJITO: LLEGA AL TOBILLO']];
  var TIPOS_P = ['ÁRBOL', 'ARBUSTO', 'HIERBA'];
  function dibPorte(q, marca) { var t = q[1], s = rc(0, 230, 420, 30, '#A1887F') + rc(0, 0, 420, 230, '#E3F2FD') + em(330, 196, '🧒', 64) + tx(330, 250, 'UN CHICO', { a: 'middle', s: 11, w: 900, c: '#fff' }), x = 140, col = marca ? C.coral : '#6D4C41';
    if (t === 'ÁRBOL') s += rc(x - 14, 90, 28, 140, col, null, 4) + (q[0] === 'PINO' ? '<polygon points="' + x + ',8 ' + (x - 70) + ',120 ' + (x + 70) + ',120" fill="#2E7D32"/>' : ci(x, 70, 62, '#43A047') + ci(x - 30, 60, 6, '#FDD835') + ci(x + 24, 84, 6, '#FDD835'));
    else if (t === 'ARBUSTO') { s += [-36, -18, 0, 18, 36].map(function (d) { return '<line x1="' + x + '" y1="230" x2="' + (x + d) + '" y2="160" stroke="' + col + '" stroke-width="' + (marca ? 6 : 5) + '"/>'; }).join('') + ci(x - 30, 150, 30, '#558B2F') + ci(x + 30, 150, 30, '#558B2F') + ci(x, 134, 34, '#689F38') + (q[0] === 'ROSAL' ? em(x - 20, 140, '🌹', 18) + em(x + 26, 150, '🌹', 18) : em(x - 18, 140, '🤍', 14) + em(x + 22, 150, '🤍', 14)); }
    else s += [-24, -12, 0, 12, 24].map(function (d) { return '<path d="M' + (x + d) + ',230 q' + (d / 3) + ',-14 ' + (d / 2) + ',-26" stroke="' + (marca ? C.coral : '#7CB342') + '" stroke-width="' + (marca ? 4 : 3) + '" fill="none"/>'; }).join('') + (q[0] === 'TRÉBOL' ? em(x, 200, '☘️', 20) : '');
    return S(420, 260, s); }
  M.porte = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('q', 'Planta', PORTE.map(function (q, i) { return [i, q[0]]; }), 0), function (o) { var q = PORTE[+(o.q || 0)] || PORTE[0];
      return [{ vis: dibPorte(q), txt: 'MIRAMOS EL ' + q[0] + ' AL LADO DE UN CHICO, PARA COMPARAR EL TAMAÑO.' },
        { vis: dibPorte(q), txt: '¿QUÉ TAN GRANDE ES? ' + q[3] + '.' },
        { vis: dibPorte(q, true) + card('🔍 ' + q[2]), txt: 'AHORA MIRAMOS EL <b>TALLO</b>: TIENE ' + q[2] + '.' },
        { vis: dibPorte(q) + '<div class="md-tira3">' + TIPOS_P.map(function (t) { return '<span class="' + (t === q[1] ? 'on' : '') + '" style="font-size:1rem;font-weight:900">' + (t === 'ÁRBOL' ? '🌳 ' : t === 'ARBUSTO' ? '🌿 ' : '🌱 ') + t + '</span>'; }).join('') + '</div>', txt: 'POR SU TALLO, EL ' + q[0] + ' ES ' + (q[1] === 'HIERBA' ? 'UNA' : 'UN') + ' <b>' + q[1] + '</b>. CAMBIÁ LA PLANTA Y COMPARÁ.' }]; });
  } };
  M.porte_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = PORTE[N.rot(PORTE.length, u)], dib = Math.random() < 0.5;
      return { cons: dib ? 'MIRÁ ESTA PLANTA AL LADO DEL CHICO. ¿QUÉ ES?' : 'UNA PLANTA TIENE ' + q[2] + '. ¿QUÉ ES?', html: dib ? dibPorte(q) : '<div class="md-emo">🌿❓</div>', ops: TIPOS_P.slice(), ok: q[1], ayuda: 'MIRÁ EL TALLO: UNO GRUESO Y DURO, MUCHOS DUROS O BLANDOS Y VERDES.', bien: '¡SÍ! ' + (dib ? 'ES ' + (q[1] === 'HIERBA' ? 'UNA ' : 'UN ') + q[1] + ', COMO EL ' + q[0] : q[1]) + '.' }; });
  } };

  // lo que necesita una planta del ambiente: luz, agua, suelo y aire
  function plantaM(h, est, x, y) { x = x || 0; y = y || 0; var verde = est === 'bien' ? '#43A047' : est === 'luz' ? '#E6EE9C' : est === 'mucha' ? '#C0CA33' : '#9E9D24', cae = est === 'agua', s = '';
    s += '<path d="M' + (x + 60) + ',' + (y + 150) + ' L' + (x + 60) + ',' + (y + 150 - h) + '" stroke="' + verde + '" stroke-width="5"/>';
    for (var i = 1; i <= Math.max(1, Math.round(h / 28)); i++) { var yy = y + 150 - i * 26; s += '<ellipse cx="' + (x + 44) + '" cy="' + (yy + (cae ? 12 : 0)) + '" rx="16" ry="7" fill="' + verde + '" transform="rotate(' + (cae ? 50 : -25) + ' ' + (x + 44) + ' ' + yy + ')"/><ellipse cx="' + (x + 76) + '" cy="' + (yy + (cae ? 12 : 0)) + '" rx="16" ry="7" fill="' + verde + '" transform="rotate(' + (cae ? -50 : 25) + ' ' + (x + 76) + ' ' + yy + ')"/>'; }
    return s + '<polygon points="' + (x + 30) + ',' + (y + 150) + ' ' + (x + 90) + ',' + (y + 150) + ' ' + (x + 82) + ',' + (y + 195) + ' ' + (x + 38) + ',' + (y + 195) + '" fill="#D84315"/>' + rc(x + 32, y + 146, 56, 8, est === 'agua' ? '#BCAAA4' : est === 'mucha' ? '#4FC3F7' : '#5D4037'); }
  var NEC = [['☀️', 'LUZ', 'LA LUZ DEL SOL LA AYUDA A FABRICAR SU ALIMENTO Y A ESTAR VERDE'], ['💧', 'AGUA', 'TOMA EL AGUA DEL SUELO POR LAS RAÍCES'], ['🟫', 'SUELO', 'EN EL SUELO SE AGARRAN LAS RAÍCES Y BUSCAN AGUA'], ['💨', 'AIRE', 'LAS HOJAS TOMAN AIRE, COMO NOSOTROS RESPIRAMOS']];
  M.necesita = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var dib = function (k) { var s = rc(0, 0, 360, 240, '#F1F8E9') + plantaM(110, 'bien', 120, 20); if (k >= 1) s += em(60, 50, '☀️', 44); if (k >= 2) s += em(300, 60, '🚿', 40) + '<path d="M280,90 l-30,50 M296,94 l-26,46" stroke="#29B6F6" stroke-width="3" stroke-dasharray="5 5"/>'; if (k >= 3) s += rc(0, 216, 360, 24, '#8D6E63') + tx(20, 232, 'SUELO', { s: 12, w: 900, c: '#fff' }); if (k >= 4) s += em(300, 170, '💨', 34); return S(360, 240, s); };
      var P = [{ vis: dib(0), txt: 'LA PLANTA ES UN <b>SER VIVO</b>: NACE, CRECE Y NECESITA COSAS DEL LUGAR DONDE VIVE.' }];
      NEC.forEach(function (n, k) { P.push({ vis: dib(k + 1) + card(n[0] + ' ' + n[1]), txt: 'NECESITA <b>' + n[1] + '</b>: ' + n[2] + '.' }); });
      P.push({ vis: dib(4) + fila(NEC.map(function (n) { return ficha(n[0], n[1]); }).join('')), txt: 'EL AGUA, EL SUELO Y EL AIRE SON <b>SERES INERTES</b>: SON PARTE DEL AMBIENTE Y NO ESTÁN VIVOS. LA PLANTA LOS NECESITA, Y TAMBIÉN LA LUZ DEL SOL, PARA VIVIR Y CRECER.' });
      return P; });
  } };
  var CASOS_N = [['luz', 'ESTÁ GUARDADA EN UN PLACARD OSCURO', '#37474F', '☀️ LE FALTA LUZ'], ['agua', 'NADIE LA RIEGA HACE MUCHOS DÍAS', '#FFF8E1', '💧 LE FALTA AGUA'], ['mucha', 'LA RIEGAN CON UN BALDE ENTERO TODOS LOS DÍAS', '#E1F5FE', '🌊 LE SOBRA AGUA'], ['bien', 'ESTÁ EN LA VENTANA CON SOL Y LA RIEGAN UN POCO', '#FFFDE7', '✅ TIENE LO QUE NECESITA']];
  M.necesita_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var c = CASOS_N[N.rot(CASOS_N.length, u)];
      return { cons: 'ESTA PLANTA ' + c[1] + '. ¿QUÉ LE PASA?', html: S(240, 220, rc(0, 0, 240, 220, c[2]) + plantaM(c[0] === 'bien' ? 110 : 70, c[0], 60, 10)), ops: CASOS_N.map(function (x) { return x[3]; }), ok: c[3], ayuda: 'PENSÁ: ¿TIENE LUZ? ¿TIENE AGUA? ¿TIENE DEMASIADA AGUA?', bien: '¡SÍ! ' + c[3].slice(2) + '.' }; });
  } };
  // experimento con dos macetas iguales: se cambia UNA sola cosa
  var EXPM = [['LA LUZ', 'A: AL SOL, EN LA VENTANA', 'B: EN EL PLACARD, A OSCURAS', 'luz', 'SIN LUZ, LA PLANTA SE PUSO AMARILLA Y DÉBIL: NECESITA LUZ.'], ['EL AGUA', 'A: LA REGAMOS UN POCO CADA DÍA', 'B: NO LA REGAMOS NUNCA', 'agua', 'SIN AGUA, LA PLANTA SE MARCHITÓ: NECESITA AGUA.'], ['CUÁNTA AGUA', 'A: LA REGAMOS UN POCO CADA DÍA', 'B: LA REGAMOS CON UN BALDE ENTERO', 'mucha', 'CON DEMASIADA AGUA, LA PLANTA SE PUSO AMARILLA: MUCHA AGUA TAMBIÉN LE HACE MAL.']];
  function macetas(E, dia) { var hb = dia === 1 ? 40 : dia === 5 ? 75 : 110, hm = dia === 1 ? 40 : dia === 5 ? 50 : 55, est = dia === 1 ? 'bien' : E[3];
    return S(380, 250, rc(0, 0, 190, 250, '#FFFDE7') + rc(190, 0, 190, 250, E[3] === 'luz' && dia > 0 ? '#455A64' : '#E3F2FD') + plantaM(hb, 'bien', 35, 20) + plantaM(hm, est, 225, 20) + tx(95, 240, 'MACETA A', { a: 'middle', s: 13, w: 900 }) + tx(285, 240, 'MACETA B', { a: 'middle', s: 13, w: 900, c: E[3] === 'luz' ? '#fff' : C.osc }) + (dia ? tx(190, 18, 'DÍA ' + dia, { a: 'middle', s: 14, w: 900, c: C.coral }) : '')); }
  M.maceta = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('e', 'Probamos', EXPM.map(function (e, i) { return [i, e[0]]; }), 0), function (o) { var E = EXPM[+(o.e || 0)] || EXPM[0];
      return [{ vis: macetas(E, 0), txt: 'HACEMOS UN <b>EXPERIMENTO</b>, UNA PRUEBA PARA VER QUÉ PASA. ARMAMOS DOS MACETAS IGUALES: MISMA PLANTA, MISMO SUELO, MISMA MACETA.' },
        { vis: macetas(E, 0) + card('A ➜ ' + E[1].slice(3) + '<br>B ➜ ' + E[2].slice(3)), txt: 'CAMBIAMOS <b>UNA SOLA COSA</b>: ' + E[0] + '. ASÍ SABEMOS QUÉ HIZO LA DIFERENCIA.' },
        { vis: macetas(E, 5), txt: 'DÍA 5: MIRAMOS LAS DOS MACETAS Y ANOTAMOS LO QUE VEMOS.' },
        { vis: macetas(E, 10), txt: 'DÍA 10: LA MACETA A CRECIÓ VERDE Y FUERTE. LA MACETA B NO.' },
        { vis: macetas(E, 10) + card('💡 ' + E[4]), txt: 'CONCLUSIÓN: ' + E[4] }]; });
  } };
  M.maceta_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(EXPM.length * 2, u), E = EXPM[k % EXPM.length];
      if (k < EXPM.length) return { cons: 'SOFI ARMÓ DOS MACETAS IGUALES. ' + E[1] + '. ' + E[2] + '. ¿QUÉ CAMBIÓ ENTRE LAS DOS?', html: macetas(E, 0), ops: ['LA LUZ', 'EL AGUA', 'LA MACETA'], ok: E[3] === 'luz' ? 'LA LUZ' : 'EL AGUA', ayuda: 'BUSCÁ LO ÚNICO QUE NO ES IGUAL EN LAS DOS MACETAS.', bien: '¡SÍ! CAMBIÓ UNA SOLA COSA.' };
      return { cons: E[1] + '. ' + E[2] + '. ¿CÓMO VA A ESTAR LA MACETA B EN 10 DÍAS?', html: macetas(E, 0), ops: ['AMARILLA O MARCHITA', 'VERDE Y MÁS ALTA QUE A', 'IGUALITA A LA A'], ok: 'AMARILLA O MARCHITA', ayuda: 'PENSÁ QUÉ NECESITA UNA PLANTA Y QUÉ LE PASA A LA B.', bien: '¡SÍ! ' + E[4] }; });
  } };

  // cuaderno de campo: salgo, observo, dibujo y anoto
  var CAMPO = [['EN EL PATIO', 0, 'HOJA DEL LIMONERO', ['FORMA: ALARGADA', 'BORDE: LISO', 'COLOR: VERDE OSCURO', 'TAMAÑO: COMO MI DEDO']], ['EN LA PLAZA', 1, 'HOJA DEL ROSAL', ['FORMA: ALARGADA', 'BORDE: CON DIENTES', 'COLOR: VERDE', 'TAMAÑO: MÁS CHICA QUE MI DEDO']], ['EN LA VEREDA', 4, 'HOJA DEL PLÁTANO', ['FORMA: COMO UNA MANO', 'BORDE: CON DIENTES', 'COLOR: VERDE CLARO', 'TAMAÑO: MÁS GRANDE QUE MI MANO']]];
  function pagina(c, k, falta) { var h = HOJAS[c[1]];
    return '<div class="md-cuaderno"><p class="' + (k === 1 ? 'on' : '') + '">' + (falta === 'lugar' ? '📍 LUGAR: …' : k >= 1 ? '📍 LUGAR: ' + c[0] : '📍 LUGAR:') + '</p><div class="dib ' + (k === 3 ? 'on' : '') + '">' + (falta === 'dibujo' ? '<em>✏️ …</em>' : k >= 3 ? S(160, 160, hojaSVG(h[1], h[2] === 'CON DIENTES', 80, 70, 56)) + '<small>' + c[2] + '</small>' : '<em>✏️</em>') + '</div><ul class="' + (k === 4 ? 'on' : '') + '">' + (falta === 'notas' ? '<li>…</li>' : k >= 4 ? c[3].map(function (x) { return '<li>' + x + '</li>'; }).join('') : '<li>…</li>') + '</ul></div>'; }
  M.cuaderno = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Salida', CAMPO.map(function (c, i) { return [i, c[0]]; }), 0), function (o) { var c = CAMPO[+(o.c || 0)] || CAMPO[0];
      return [{ vis: pagina(c, 0), txt: 'EL <b>CUADERNO DE CAMPO</b> ES DONDE LOS CIENTÍFICOS DIBUJAN Y ANOTAN LO QUE OBSERVAN AFUERA.' },
        { vis: pagina(c, 1), txt: 'SALIMOS A OBSERVAR Y ANOTAMOS DÓNDE ESTAMOS: ' + c[0] + '.' },
        { vis: pagina(c, 1) + '<div class="md-emo">🔍</div>', txt: 'OBSERVAMOS CON ATENCIÓN: MIRAMOS DE CERCA, CON LUPA, Y TOCAMOS SIN ARRANCAR NADA.' },
        { vis: pagina(c, 3), txt: 'DIBUJAMOS LO QUE VEMOS: LA ' + c[2] + ', CON SU FORMA Y SU BORDE.' },
        { vis: pagina(c, 4), txt: 'ANOTAMOS ENSEGUIDA, ASÍ NO NOS OLVIDAMOS: FORMA, BORDE, COLOR Y TAMAÑO.' },
        { vis: pagina(c, 5) + card('👀 LO QUE VEO, NO LO QUE IMAGINO'), txt: 'EN EL CUADERNO VA LO QUE OBSERVAMOS DE VERDAD. ¡LA PÁGINA ESTÁ COMPLETA!' }]; });
  } };
  var IMAG = ['LA HOJA ME SALUDÓ', 'LA HOJA ES MÁGICA', 'EL ÁRBOL ESTABA TRISTE', 'LA HOJA SABE CANTAR'];
  M.cuaderno_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(4, u), c = pick(CAMPO);
      if (k < 3) { var f = ['lugar', 'dibujo', 'notas'][k], ok = ['📍 EL LUGAR', '✏️ EL DIBUJO', '📝 LO QUE ANOTÓ'][k]; return { cons: 'A LA PÁGINA DEL CUADERNO DE TOMI LE FALTA ALGO. ¿QUÉ LE FALTA?', html: pagina(c, 5, f), ops: ['📍 EL LUGAR', '✏️ EL DIBUJO', '📝 LO QUE ANOTÓ'], ok: ok, ayuda: 'BUSCÁ LA PARTE DE LA PÁGINA QUE TIENE PUNTITOS (…).', bien: '¡SÍ! LE FALTA ' + ok.slice(3) + '.' }; }
      var bien = c[3][Math.floor(Math.random() * 2)], mal = mezclar(IMAG.slice()).slice(0, 2);
      return { cons: 'SOFI ANOTA EN SU CUADERNO LO QUE OBSERVÓ DE LA ' + c[2] + '. ¿QUÉ PUEDE ANOTAR?', html: '<div class="md-emo">📓🍃</div>', ops: [bien].concat(mal), ok: bien, ayuda: 'EN EL CUADERNO VA LO QUE SE VE, NO LO QUE SE IMAGINA.', bien: '¡SÍ! ESO SE OBSERVA.' }; });
  } };


  // ============ QUIÉN VIVE DÓNDE (Naturales 1, misión 4): ambientes, lo que necesitan, la laguna, habitantes y seres vivos o inertes ============
  var AMB = { TIERRA: [['VACA', '🐄', 'CAMINA Y COME PASTO EN EL CAMPO'], ['CABALLO', '🐴', 'CORRE POR EL CAMPO'], ['LEÓN', '🦁', 'VIVE EN LA SABANA, ENTRE PASTOS ALTOS'], ['HORMIGA', '🐜', 'HACE SU HORMIGUERO BAJO EL SUELO']],
    AGUA: [['PEZ', '🐟', 'NADA Y RESPIRA ADENTRO DEL AGUA'], ['PULPO', '🐙', 'VIVE EN EL FONDO DEL MAR'], ['BALLENA', '🐳', 'NADA EN EL MAR'], ['MEDUSA', '🪼', 'FLOTA EN EL MAR']],
    'AGUA Y TIERRA': [['RANA', '🐸', 'NACE EN EL AGUA Y DESPUÉS SALTA EN LA TIERRA'], ['YACARÉ', '🐊', 'NADA EN EL RÍO Y DESCANSA AL SOL EN LA ORILLA'], ['TORTUGA DE AGUA', '🐢', 'NADA Y SALE A TOMAR SOL'], ['CARPINCHO', '🦫', 'COME PASTO EN LA ORILLA Y SE METE AL AGUA']] };
  var POS = { TIERRA: [[50, 200], [110, 170], [170, 205], [70, 150]], AGUA: [[320, 175], [360, 215], [300, 215], [370, 160]], 'AGUA Y TIERRA': [[244, 170], [252, 215], [228, 140], [236, 195]] };
  function escenaAmb(on, L) { var hl = function (z) { return on === z || (on === 'AGUA Y TIERRA' && z !== 'AIRE') ? ' stroke="' + C.coral + '" stroke-width="5"' : ''; };
    var s = '<rect x="0" y="0" width="420" height="110" fill="#E3F2FD"' + hl('AIRE') + '/>' + '<rect x="0" y="110" width="250" height="140" fill="#C5E1A5"' + hl('TIERRA') + '/>' + '<rect x="250" y="110" width="170" height="140" fill="#81D4FA"' + hl('AGUA') + '/>' +
      '<path d="M260,135 q10,-6 20,0 t20,0 t20,0 t20,0 t20,0 t20,0 t20,0" stroke="#fff" stroke-width="2" fill="none"/>' + em(380, 40, '☀️', 32) + em(70, 55, '🌳', 40) + tx(10, 22, 'AIRE', { s: 13, w: 900, c: C.azul }) + tx(10, 128, 'TIERRA', { s: 13, w: 900, c: C.verde }) + tx(410, 128, 'AGUA', { a: 'end', s: 13, w: 900, c: '#01579B' });
    (L || []).forEach(function (q) { s += em(q[0], q[1], q[2], 30); }); return S(420, 250, s); }
  M.ambientes = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var ks = Object.keys(AMB);
    escena(el, sel('z', 'Ambiente', ks.map(function (k) { return [k, k === 'AGUA Y TIERRA' ? 'AGUA Y TIERRA (LOS DOS)' : k]; }), p.zona || 'TIERRA'), function (o) { var z = AMB[o.z] ? o.z : 'TIERRA', L = AMB[z], ya = [], P = [];
      P.push({ vis: escenaAmb(null, []), txt: 'EL <b>AMBIENTE</b> ES EL LUGAR DONDE VIVE UN SER VIVO. HAY AMBIENTES DE <b>TIERRA</b> Y DE <b>AGUA</b>.' });
      P.push({ vis: escenaAmb(z, []), txt: z === 'AGUA Y TIERRA' ? 'ALGUNOS VIVEN EN LOS DOS: EN EL AGUA Y EN LA TIERRA, CERCA DE LA ORILLA.' : 'MIRAMOS EL AMBIENTE DE <b>' + z + '</b>.' });
      L.forEach(function (a, k) { ya.push([POS[z][k][0], POS[z][k][1], a[1]]); P.push({ vis: escenaAmb(z, ya.slice()), txt: artA(a[0].split(' ')[0]) + a[0] + ' ' + a[1] + ': ' + a[2] + '.' }); });
      P.push({ vis: escenaAmb(z, ya) + card(L.map(function (a) { return a[1]; }).join(' ') + ' → ' + z), txt: 'CADA ANIMAL VIVE EN EL AMBIENTE QUE LE DA LO QUE NECESITA. CAMBIÁ EL AMBIENTE ARRIBA.' });
      return P; });
  } };
  M.ambientes_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, L = []; Object.keys(AMB).forEach(function (z) { if (!p.solo || p.solo.indexOf(z) >= 0) AMB[z].forEach(function (a) { L.push([a, z]); }); });
    var OPS = { TIERRA: '🌱 EN LA TIERRA', AGUA: '💧 EN EL AGUA', 'AGUA Y TIERRA': '🌱💧 EN LOS DOS' };
    elegir(el, api, function () { var q = L[N.rot(L.length, u)], a = q[0];
      return { cons: artA(a[0].split(' ')[0]) + a[0] + ' ' + a[1] + ' ' + a[2] + '. ¿DÓNDE VIVE?', html: escenaAmb(null, [[210, 60, '❓']]), ops: Object.keys(OPS).filter(function (z) { return !p.solo || p.solo.indexOf(z) >= 0; }).map(function (z) { return OPS[z]; }), ok: OPS[q[1]], ayuda: 'PENSÁ: ¿NADA, CAMINA O HACE LAS DOS COSAS?', bien: '¡SÍ! ' + OPS[q[1]].replace(/^\S+ /, '') + '.' }; });
  } };

  // lo que necesitan todos los seres vivos: agua, alimento, aire y un lugar
  var NECE = [['💧', 'AGUA'], ['🍽️', 'ALIMENTO'], ['💨', 'AIRE'], ['🏠', 'UN LUGAR']];
  var SERVIV = [['PERRO', '🐶', ['TOMA AGUA DE SU BEBEDERO', 'COME SU COMIDA TODOS LOS DÍAS', 'RESPIRA AIRE POR LA NARIZ', 'TIENE SU CUCHA PARA DORMIR Y RESGUARDARSE']],
    ['PEZ', '🐟', ['VIVE ADENTRO DEL AGUA Y LA NECESITA SIEMPRE', 'COME ALGAS Y BICHITOS', 'RESPIRA EL AIRE QUE HAY ADENTRO DEL AGUA', 'SU LUGAR ES EL RÍO, LA LAGUNA O LA PECERA']],
    ['PLANTA', '🪴', ['TOMA AGUA DEL SUELO POR LAS RAÍCES', 'FABRICA SU ALIMENTO CON LA LUZ DEL SOL', 'TOMA AIRE POR LAS HOJAS', 'NECESITA UN LUGAR CON SUELO Y LUZ']],
    ['CHICO', '🧒', ['TOMA AGUA VARIAS VECES POR DÍA', 'COME FRUTAS, VERDURAS, CARNE Y MÁS', 'RESPIRA AIRE TODO EL TIEMPO', 'TIENE UNA CASA DONDE VIVIR']]];
  function gridNec(s, k) { return '<div class="md-emo">' + s[1] + '</div><div class="md-nec">' + NECE.map(function (n, j) { return '<p class="' + (j === k ? 'on' : '') + (j <= k ? ' ya' : '') + '"><i>' + n[0] + '</i><b>' + n[1] + '</b>' + (j <= k ? '<small>' + s[2][j] + '</small>' : '') + '</p>'; }).join('') + '</div>'; }
  M.necesidades = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('s', 'Ser vivo', SERVIV.map(function (s, i) { return [i, s[0]]; }), 0), function (o) { var s = SERVIV[+(o.s || 0)] || SERVIV[0], P = [{ vis: gridNec(s, -1), txt: 'EL ' + s[0] + ' ES UN <b>SER VIVO</b>. ¿QUÉ NECESITA PARA VIVIR?' }];
      NECE.forEach(function (n, k) { P.push({ vis: gridNec(s, k), txt: n[0] + ' <b>' + n[1] + '</b>: ' + s[2][k] + '.' }); });
      P.push({ vis: gridNec(s, 4), txt: 'TODOS LOS SERES VIVOS NECESITAN AGUA, ALIMENTO, AIRE Y UN LUGAR, AUNQUE CADA UNO LOS CONSIGUE A SU MANERA. CAMBIÁ EL SER VIVO.' });
      return P; });
  } };
  var FALTA = [['EL HÁMSTER 🐹 TIENE AGUA Y CASITA, PERO SU PLATO ESTÁ VACÍO HACE DÍAS', 1], ['A LA PECERA 🐟 SE LE SALIÓ CASI TODA EL AGUA', 0], ['UNA PLANTA 🪴 ESTÁ EN UNA MACETA CON EL SUELO SECO HACE UNA SEMANA', 0], ['EL PERRO 🐶 NO TIENE DÓNDE RESGUARDARSE CUANDO LLUEVE', 3], ['UN BICHO BOLITA 🐞 ESTÁ EN UN FRASCO CERRADO, SIN AGUJERITOS', 2], ['EL PÁJARO 🐦 TIENE SU NIDO Y AGUA, PERO NO ENCUENTRA SEMILLAS NI BICHITOS', 1]];
  M.necesidades_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var f = FALTA[N.rot(FALTA.length, u)], ok = NECE[f[1]][0] + ' ' + NECE[f[1]][1];
      return { cons: f[0] + '. ¿QUÉ LE FALTA?', html: '<div class="md-emo">❓</div>', ops: NECE.map(function (n) { return n[0] + ' ' + n[1]; }), ok: ok, ayuda: 'PENSÁ EN LAS CUATRO COSAS QUE NECESITA UN SER VIVO.', bien: '¡SÍ! LE FALTA ' + NECE[f[1]][1] + '.' }; });
  } };

  // la laguna: zonas (agua, orilla con barro, aire) y quién vive en cada una
  var HAB = [['PEZ', '🐟', 'AGUA', 320, 212], ['CISNE', '🦢', 'AGUA', 262, 170], ['PATO', '🦆', 'AGUA', 362, 168], ['RANA', '🐸', 'ORILLA', 168, 178], ['CARACOL', '🐌', 'ORILLA', 120, 196], ['JUNCOS', '🌾', 'ORILLA', 205, 150], ['MARIPOSA', '🦋', 'AIRE', 230, 60], ['GARZA', '🐦', 'ORILLA', 80, 150]];
  var ZONAS_L = [['AGUA', 'EL AGUA DE LA LAGUNA'], ['ORILLA', 'LA ORILLA, CON BARRO Y PLANTAS'], ['AIRE', 'EL AIRE, ARRIBA']];
  function laguna(o) { o = o || {}; var z = function (k, d) { return o.tap ? '<g data-t="' + k + '" class="nat-tap">' + d + '</g>' : d; }, hl = function (k) { return o.on === k ? ' stroke="' + C.coral + '" stroke-width="5"' : ''; };
    var s = z('AIRE', '<rect x="0" y="0" width="420" height="110" fill="#E3F2FD"' + hl('AIRE') + '/>') + z('ORILLA', '<rect x="0" y="110" width="420" height="140" fill="#8D6E63"' + hl('ORILLA') + '/>') + z('AGUA', '<ellipse cx="305" cy="188" rx="112" ry="60" fill="#4FC3F7"' + hl('AGUA') + '/>') +
      '<path d="M220,170 q10,-6 20,0 t20,0 t20,0 t20,0 t20,0" stroke="#fff" stroke-width="2" fill="none"/>' + em(385, 35, '☀️', 30) + [190, 200, 212, 222].map(function (x) { return '<line x1="' + x + '" y1="170" x2="' + (x + 4) + '" y2="128" stroke="#558B2F" stroke-width="4"/>'; }).join('');
    if (o.rot) s += tx(330, 240, 'AGUA', { a: 'middle', s: 13, w: 900, c: '#01579B' }) + tx(12, 240, 'ORILLA (BARRO)', { s: 13, w: 900, c: '#fff' }) + tx(12, 22, 'AIRE', { s: 13, w: 900, c: C.azul });
    (o.hab || []).forEach(function (h) { s += em(h[3], h[4], h[1], h[0] === 'JUNCOS' ? 1 : 26) + (o.etq ? tx(h[3], h[4] + 24, h[0], { a: 'middle', s: 10, w: 900, c: o.marca && o.marca.indexOf(h[0]) >= 0 ? C.coral : C.osc }) : ''); });
    return S(420, 250, s); }
  M.laguna = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: laguna(), txt: 'ESTA ES UNA <b>LAGUNA</b>: UN AMBIENTE DE AGUA QUIETA. VAMOS A RECORRER SUS PARTES.' }];
      ZONAS_L.forEach(function (zz) { var hs = HAB.filter(function (h) { return h[2] === zz[0]; }); P.push({ vis: laguna({ on: zz[0], rot: true, hab: hs, etq: true }), txt: '<b>' + zz[1] + '</b>: ACÁ ' + (hs.length > 1 ? 'VIVEN ' : 'VIVE ') + hs.map(function (h) { return artA(h[0]) === 'LA ' || h[0] === 'JUNCOS' ? (h[0] === 'JUNCOS' ? 'LOS JUNCOS' : 'LA ' + h[0]) : 'EL ' + h[0]; }).join(', ').replace(/, ([^,]*)$/, ' Y $1') + '.' }); });
      P.push({ vis: laguna({ rot: true, hab: HAB, etq: true }), txt: 'CADA UNO VIVE EN LA PARTE DE LA LAGUNA QUE LE DA LO QUE NECESITA. EL PATO Y LA RANA USAN DOS PARTES.' });
      return P; });
  } };
  M.laguna_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    tocar(el, api, function () { var h = HAB.filter(function (x) { return x[0] !== 'PATO'; })[N.rot(7, u)];
      return { cons: 'TOCÁ LA PARTE DE LA LAGUNA DONDE VIVE: <b>' + h[1] + ' ' + h[0] + '</b>.', svg: laguna({ tap: true, rot: true }), ok: h[2], ayuda: '¿NADA, CAMINA POR EL BARRO O VUELA?', bien: '¡SÍ! ' + (h[0] === 'JUNCOS' ? 'LOS JUNCOS CRECEN' : artA(h[0]) + h[0] + ' VIVE') + ' EN ' + (h[2] === 'AGUA' ? 'EL AGUA' : h[2] === 'AIRE' ? 'EL AIRE' : 'LA ORILLA') + '.' }; });
  } };
  // habitantes: los seres vivos de un lugar (también las plantas); el agua y el barro no
  var COSAS_L = [['💧', 'AGUA', 0], ['🟤', 'BARRO', 0], ['🪨', 'PIEDRAS', 0], ['💨', 'AIRE', 0]];
  M.habitantes = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var lista = function (n, conInertes) { return fila(HAB.slice(0, n).map(function (h) { return ficha(h[1], h[0] + ' ✅', 'on'); }).join('') + (conInertes ? COSAS_L.map(function (c) { return ficha(c[0], c[1] + ' ❌'); }).join('') : '')); };
      return [{ vis: laguna({ rot: true }), txt: 'EN LA LAGUNA HAY MUCHAS COSAS. ¿QUIÉNES SON SUS <b>HABITANTES</b>?' },
        { vis: laguna({ rot: true, hab: HAB.slice(0, 3), etq: true }) + lista(3), txt: 'UN HABITANTE ES UN SER VIVO QUE VIVE EN UN LUGAR: EL PEZ, EL CISNE Y EL PATO SON HABITANTES.' },
        { vis: laguna({ rot: true, hab: HAB.slice(0, 6), etq: true, marca: ['JUNCOS'] }) + lista(6), txt: 'LOS <b>JUNCOS</b> SON PLANTAS: TAMBIÉN SON HABITANTES. LA RANA Y EL CARACOL, TAMBIÉN.' },
        { vis: laguna({ rot: true, hab: HAB, etq: true }) + lista(8, true), txt: 'EL AGUA, EL BARRO, LAS PIEDRAS Y EL AIRE <b>NO SON HABITANTES</b>: SON SERES INERTES DEL AMBIENTE.' },
        { vis: laguna({ rot: true, hab: HAB, etq: true }) + card('HABITANTES = SERES VIVOS DE LA LAGUNA 🐟🦢🐸🌾'), txt: 'LOS HABITANTES NECESITAN LO INERTE: EL PEZ NECESITA EL AGUA Y LOS JUNCOS NECESITAN EL BARRO.' }]; });
  } };

  // ¿ser vivo o ser inerte? pruebas: nace, crece, se alimenta, tiene crías o semillas
  var VI = [['POLLITO', '🐣', [1, 1, 1, 1]], ['PLANTA DE POROTO', '🌱', [1, 1, 1, 1]], ['PEZ', '🐟', [1, 1, 1, 1]], ['PIEDRA', '🪨', [0, 0, 0, 0]], ['AGUA DEL RÍO', '🌊', [0, 0, 0, 0]], ['VIENTO', '💨', [0, 0, 0, 0]]];
  var PRU = [['🥚', '¿NACE?'], ['📏', '¿CRECE?'], ['🍽️', '¿SE ALIMENTA?'], ['🌱', '¿TIENE CRÍAS O SEMILLAS?']];
  function tablaVI(v, k) { return '<div class="md-pruebas">' + PRU.map(function (q, j) { return j > k ? '' : '<p class="' + (j === k ? 'on' : '') + '"><i>' + q[0] + '</i>' + q[1] + ' <b>' + (v[2][j] ? '✅ SÍ' : '❌ NO') + '</b></p>'; }).join('') + '</div>'; }
  M.vivo_inerte = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('v', 'Probamos con', VI.map(function (v, i) { return [i, v[0]]; }), 0), function (o) { var v = VI[+(o.v || 0)] || VI[0], vivo = v[2][0], P = [{ vis: '<div class="md-emo">' + v[1] + '</div><p class="md-big">' + v[0] + '</p>', txt: '¿' + (artA(v[0].split(' ')[0]) === 'LA ' ? 'LA ' : 'EL ') + v[0] + ' ES UN SER VIVO O UN SER INERTE? HACEMOS CUATRO PREGUNTAS.' }];
      PRU.forEach(function (q, k) { P.push({ vis: '<div class="md-emo">' + v[1] + '</div>' + tablaVI(v, k), txt: q[1] + ' → <b>' + (v[2][k] ? 'SÍ' : 'NO') + '</b>.' }); });
      P.push({ vis: '<div class="md-emo">' + v[1] + '</div>' + tablaVI(v, 3) + card(vivo ? '🌱 ES UN SER VIVO' : '🪨 ES UN SER INERTE'), txt: vivo ? 'NACE, CRECE, SE ALIMENTA Y TIENE CRÍAS O SEMILLAS: ES UN <b>SER VIVO</b>.' : 'NO NACE NI CRECE: ES UN <b>SER INERTE</b> DEL AMBIENTE.' + (v[0] === 'AGUA DEL RÍO' || v[0] === 'VIENTO' ? ' SE MUEVE, PERO MOVERSE NO ALCANZA PARA ESTAR VIVO.' : '') });
      return P; });
  } };
  var VIX = [['🐣 POLLITO', 0], ['🌻 GIRASOL', 0], ['🐛 GUSANO', 0], ['🌳 ÁRBOL', 0], ['🐟 PEZ', 0], ['🍄 HONGO', 0], ['🪨 PIEDRA', 1], ['💧 AGUA', 1], ['💨 AIRE', 1], ['🟫 SUELO', 1], ['🌊 OLA DEL MAR', 1], ['☀️ LUZ DEL SOL', 1]];
  M.vivo_inerte_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(VIX.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(VIX.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿ES UN SER VIVO O UN SER INERTE?', cajas: ['🌱 SER VIVO', '🪨 SER INERTE'], items: mezclar(it).map(function (x, i) { return { v: 'v' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };


  // ============ OBJETOS Y MATERIALES (Naturales 1, misión 5): de qué está hecho, varios materiales, luz, doblar y elegir material ============
  var MCOL = { MADERA: '#A1887F', VIDRIO: '#B3E5FC', METAL: '#B0BEC5', 'PLÁSTICO': '#F48FB1', LANA: '#FFE0B2', PAPEL: '#FFFDE7', ARCILLA: '#D84315', GRAFITO: '#616161', GOMA: '#F06292', TELA: '#90CAF9' };
  function muestra(m) { return '<span class="md-mat" style="background:' + (MCOL[m] || '#eee') + '">' + m + '</span>'; }
  function artO(n) { return ['SILLA', 'CUCHARA', 'BUFANDA', 'LLAVE', 'ZAPATILLA', 'MOCHILA', 'VENTANA', 'PELOTA', 'CAMPERA', 'MESA', 'BOTELLA'].indexOf(n.split(' ')[0]) >= 0 ? 'LA ' : 'EL '; }
  var MDE = [['SILLA', '🪑', 'MADERA', '🌳', 'SALE DEL TRONCO DE LOS ÁRBOLES'], ['VASO', '🥛', 'VIDRIO', '🏖️', 'SE HACE CON ARENA CALENTADA EN UN HORNO MUY CALIENTE'], ['CUCHARA', '🥄', 'METAL', '⛰️', 'SE SACA DE ALGUNAS ROCAS'], ['BALDE', '🪣', 'PLÁSTICO', '🏭', 'SE FABRICA EN UNA FÁBRICA, CON PETRÓLEO'],
    ['BUFANDA', '🧣', 'LANA', '🐑', 'SALE DEL PELO DE LA OVEJA'], ['CUADERNO', '📓', 'PAPEL', '🌳', 'SE HACE CON MADERA DE LOS ÁRBOLES'], ['LLAVE', '🔑', 'METAL', '⛰️', 'SE SACA DE ALGUNAS ROCAS'], ['LADRILLO', '🧱', 'ARCILLA', '🔥', 'ES BARRO QUE SE COCINA EN UN HORNO']];
  M.material_de = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('o', 'Objeto', MDE.map(function (q, i) { return [i, q[0]]; }), 0), function (o) { var q = MDE[+(o.o || 0)] || MDE[0], art = artO(q[0]), otros = MDE.filter(function (x) { return x[2] === q[2] && x !== q; });
      return [{ vis: '<div class="md-emo">' + q[1] + '</div><p class="md-big">' + q[0] + '</p>', txt: 'ESTE ES UN <b>OBJETO</b>: ' + art + q[0] + '. LO FABRICARON LAS PERSONAS.' },
        { vis: '<div class="md-emo">' + q[1] + '</div>' + fila(muestra(q[2])), txt: '¿DE QUÉ ESTÁ HECHO? DE <b>' + q[2] + '</b>. ESE ES SU <b>MATERIAL</b>.' },
        { vis: '<div class="md-cadena"><span>' + q[3] + '</span><em>➜</em>' + muestra(q[2]) + '<em>➜</em><span>' + q[1] + '</span></div>', txt: 'DE DÓNDE VIENE: ' + q[4] + '.' },
        { vis: card(q[1] + ' ' + art + q[0] + ' = EL OBJETO<br>' + q[2] + ' = EL MATERIAL') + (otros.length ? '<div class="md-emo md-chico">' + otros.map(function (x) { return x[1]; }).join(' ') + '</div>' : ''), txt: 'NO HAY QUE CONFUNDIRLOS: ' + art + q[0] + ' ES EL OBJETO Y ' + (q[2] === 'MADERA' || q[2] === 'LANA' || q[2] === 'ARCILLA' || q[2] === 'GOMA' || q[2] === 'TELA' ? 'LA ' : 'EL ') + q[2] + ' ES EL MATERIAL.' + (otros.length ? ' CON ' + q[2] + ' TAMBIÉN SE HACE ' + artO(otros[0][0]) + otros[0][0] + '.' : '') }]; });
  } };
  M.material_de_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, MS = []; MDE.forEach(function (q) { if (MS.indexOf(q[2]) < 0) MS.push(q[2]); });
    elegir(el, api, function () { var q = MDE[N.rot(MDE.length, u)];
      if (Math.random() < 0.5) return { cons: '¿DE QUÉ MATERIAL ESTÁ HECHO ' + artO(q[0]) + q[0] + '?', html: '<div class="md-emo">' + q[1] + '</div>', ops: mezclar([q[2]].concat(mezclar(MS.filter(function (x) { return x !== q[2]; })).slice(0, 2))), ok: q[2], ayuda: 'PENSÁ: ¿ES DURO, TRANSPARENTE, SUAVE? ¿DE DÓNDE VIENE?', bien: '¡SÍ! ES DE ' + q[2] + '.' };
      return { cons: 'ESTE MATERIAL ' + q[4] + '. ¿CUÁL ES?', html: '<div class="md-emo">' + q[3] + '</div>', ops: mezclar([q[2]].concat(mezclar(MS.filter(function (x) { return x !== q[2] && !(q[2] === 'PAPEL' && x === 'MADERA') && !(q[2] === 'MADERA' && x === 'PAPEL'); })).slice(0, 2))), ok: q[2], ayuda: 'PENSÁ DE DÓNDE SALE CADA MATERIAL.', bien: '¡SÍ! ES ' + q[2] + '.' }; });
  } };
  // un objeto, varios materiales
  var VARIOS = [['LÁPIZ', '✏️', [['MADERA', 'EL PALITO DE AFUERA'], ['GRAFITO', 'LA PUNTA QUE ESCRIBE'], ['METAL', 'EL ANILLO QUE SOSTIENE LA GOMA'], ['GOMA', 'LA PUNTA PARA BORRAR']]],
    ['ZAPATILLA', '👟', [['TELA', 'LA PARTE DE ARRIBA'], ['GOMA', 'LA SUELA, QUE PISA EL SUELO'], ['PLÁSTICO', 'LAS PUNTITAS DE LOS CORDONES']]],
    ['MOCHILA', '🎒', [['TELA', 'LA BOLSA DONDE VAN LAS COSAS'], ['PLÁSTICO', 'EL CIERRE'], ['METAL', 'LAS HEBILLAS DE LAS TIRAS']]],
    ['SILLA', '🪑', [['MADERA', 'EL ASIENTO Y EL RESPALDO'], ['METAL', 'LOS TORNILLOS QUE LA UNEN']]]];
  M.partes_objeto = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('o', 'Objeto', VARIOS.map(function (q, i) { return [i, q[0]]; }), 0), function (o) { var q = VARIOS[+(o.o || 0)] || VARIOS[0], art = artO(q[0]), lis = function (n) { return '<div class="md-pruebas">' + q[2].slice(0, n).map(function (x, j) { return '<p class="' + (j === n - 1 ? 'on' : '') + '">' + muestra(x[0]) + ' ' + x[1] + '</p>'; }).join('') + '</div>'; };
      var P = [{ vis: '<div class="md-emo">' + q[1] + '</div><p class="md-big">' + q[0] + '</p>', txt: 'MIRAMOS ' + art + q[0] + ' PARTE POR PARTE. ¿ESTÁ HECH' + (art === 'LA ' ? 'A' : 'O') + ' DE UN SOLO MATERIAL?' }];
      q[2].forEach(function (x, k) { P.push({ vis: '<div class="md-emo">' + q[1] + '</div>' + lis(k + 1), txt: x[1] + ': ES DE <b>' + x[0] + '</b>.' }); });
      P.push({ vis: '<div class="md-emo">' + q[1] + '</div>' + lis(q[2].length) + card(q[2].length + ' MATERIALES EN UN SOLO OBJETO'), txt: art + q[0] + ' TIENE <b>' + q[2].length + ' MATERIALES</b>. CADA PARTE TIENE EL MATERIAL QUE LE SIRVE. CAMBIÁ EL OBJETO.' });
      return P; });
  } };

  // la linterna: ¿pasa la luz? transparente, translúcido u opaco
  var LUZM = [['VIDRIO', 'TRANSPARENTE'], ['BOLSA DE PLÁSTICO TRANSPARENTE', 'TRANSPARENTE'], ['PAPEL DE CALCAR', 'TRANSLÚCIDO'], ['CORTINA FINA', 'TRANSLÚCIDO'], ['CARTÓN', 'OPACO'], ['MADERA', 'OPACO'], ['TELA GRUESA', 'OPACO']];
  var TIPOL = { TRANSPARENTE: ['PASA TODA LA LUZ', '#FFF59D', 1], 'TRANSLÚCIDO': ['PASA UN POCO DE LUZ', '#FFF9C4', 0.45], OPACO: ['NO PASA LA LUZ: SE FORMA UNA SOMBRA', '#455A64', 0] };
  function linterna(m, k) { var t = TIPOL[m[1]], s = rc(0, 0, 420, 200, '#263238') + rc(330, 20, 70, 160, k >= 3 ? (t[2] ? t[1] : '#37474F') : '#37474F', '#90A4AE', 6) + tx(365, 196, 'PARED', { a: 'middle', s: 11, w: 900, c: '#CFD8DC' }) + em(40, 100, '🔦', 40);
    if (k >= 1) s += '<polygon points="62,90 62,110 200,150 200,50" fill="#FFF59D" opacity=".85"/>';
    if (k >= 2 && t[2]) s += '<polygon points="214,50 214,150 330,170 330,30" fill="#FFF59D" opacity="' + (0.85 * t[2]) + '"/>';
    s += rc(200, 40, 14, 120, m[1] === 'OPACO' ? '#8D6E63' : m[1] === 'TRANSLÚCIDO' ? 'rgba(255,255,255,.6)' : 'rgba(179,229,252,.5)', '#ECEFF1', 3) + tx(207, 30, m[0].length > 16 ? m[0].split(' ').slice(0, 2).join(' ') : m[0], { a: 'middle', s: 11, w: 900, c: '#fff' });
    return S(420, 200, s); }
  M.linterna = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = Array.isArray(p.solo) && p.solo.length ? LUZM.filter(function (m) { return p.solo.indexOf(m[1]) >= 0; }) : LUZM;
    escena(el, sel('m', 'Material', L.map(function (m, i) { return [i, m[0]]; }), 0), function (o) { var m = L[+(o.m || 0)] || L[0], t = TIPOL[m[1]];
      return [{ vis: linterna(m, 0), txt: 'EN UN LUGAR OSCURO PONEMOS ' + m[0] + ' ENTRE LA LINTERNA Y LA PARED.' },
        { vis: linterna(m, 1), txt: 'PRENDEMOS LA LINTERNA: LA LUZ LLEGA HASTA EL MATERIAL.' },
        { vis: linterna(m, 2), txt: '¿LA LUZ PASA AL OTRO LADO? ' + t[0] + '.' },
        { vis: linterna(m, 3) + card('🔦 ' + m[0] + ': ' + m[1]), txt: 'POR ESO ' + m[0] + ' ES <b>' + m[1] + '</b>. CAMBIÁ EL MATERIAL Y PROBÁ.' }]; });
  } };
  M.linterna_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, T = Array.isArray(p.solo) && p.solo.length ? p.solo : Object.keys(TIPOL), L = LUZM.filter(function (m) { return T.indexOf(m[1]) >= 0; });
    elegir(el, api, function () { var m = L[N.rot(L.length, u)];
      return { cons: 'PROBAMOS ' + m[0] + ' CON LA LINTERNA. MIRÁ LA PARED: ¿CÓMO ES ESTE MATERIAL?', html: linterna(m, 3), ops: T.slice(), ok: m[1], ayuda: '¿LLEGA LUZ A LA PARED? ¿TODA O UN POCO?', bien: '¡SÍ! ES ' + m[1] + '.' }; });
  } };
  // mirar a través: ¿se ve el gato que está detrás?
  var ATR = [['VIDRIO', 'TRANSPARENTE', 'SE VE CLARITO'], ['PAPEL MANTECA', 'TRANSLÚCIDO', 'SE VE BORROSO: SOLO LA SOMBRA'], ['CORTINA FINA', 'TRANSLÚCIDO', 'SE VE BORROSO: SOLO LA SOMBRA'], ['CARTÓN', 'OPACO', 'NO SE VE NADA'], ['TELA GRUESA', 'OPACO', 'NO SE VE NADA']];
  var nBlur = 0;
  function atraves(m, k) { var id = 'mdblur' + (++nBlur), s = '<defs><filter id="' + id + '"><feGaussianBlur stdDeviation="5"/></filter></defs>' + rc(0, 0, 360, 220, '#FFF8E1') + rc(0, 190, 360, 30, '#BCAAA4');
    s += k === 0 || m[1] === 'TRANSPARENTE' ? em(180, 140, '🐱', 70) : m[1] === 'TRANSLÚCIDO' ? '<g filter="url(#' + id + ')" opacity=".6">' + em(180, 140, '🐱', 70) + '</g>' : '';
    if (k >= 1) s += rc(80, 40, 200, 150, m[1] === 'OPACO' ? '#A1887F' : m[1] === 'TRANSLÚCIDO' ? 'rgba(255,255,255,.55)' : 'rgba(179,229,252,.25)', '#78909C', 6) + tx(180, 32, m[0], { a: 'middle', s: 13, w: 900 });
    if (k >= 1 && m[1] === 'TRANSLÚCIDO') s += '<g filter="url(#' + id + ')" opacity=".55">' + em(180, 140, '🐱', 70) + '</g>';
    return S(360, 220, s); }
  M.a_traves = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('m', 'Material', ATR.map(function (m, i) { return [i, m[0]]; }), 0), function (o) { var m = ATR[+(o.m || 0)] || ATR[0];
      return [{ vis: atraves(m, 0), txt: 'EL GATO ESTÁ SENTADO EN LA MESA. LO VEMOS BIEN.' },
        { vis: atraves(m, 1), txt: 'PONEMOS ' + m[0] + ' DELANTE DEL GATO.' },
        { vis: atraves(m, 2), txt: 'MIRAMOS A TRAVÉS: <b>' + m[2] + '</b>.' },
        { vis: atraves(m, 2) + card(m[0] + ' → ' + m[1]), txt: m[1] === 'TRANSPARENTE' ? 'SI SE VE CLARITO, EL MATERIAL ES <b>TRANSPARENTE</b>.' : m[1] === 'OPACO' ? 'SI NO SE VE NADA, EL MATERIAL ES <b>OPACO</b>.' : 'SI DEJA PASAR UN POCO DE LUZ PERO SE VE BORROSO, ES <b>TRANSLÚCIDO</b>.' }]; });
  } };
  M.a_traves_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var m = ATR[N.rot(ATR.length, u)];
      return { cons: 'TAPAMOS AL GATO CON ' + m[0] + '. MIRÁ CÓMO SE VE. ¿CÓMO ES ESTE MATERIAL?', html: atraves(m, 2), ops: ['TRANSPARENTE', 'TRANSLÚCIDO', 'OPACO'], ok: m[1], ayuda: 'CLARITO: TRANSPARENTE. BORROSO: TRANSLÚCIDO. NADA: OPACO.', bien: '¡SÍ! ES ' + m[1] + '.' }; });
  } };

  // doblar: flexible o rígido
  var DOB = [['GOMA', 1, ''], ['PAPEL', 1, ''], ['TELA', 1, ''], ['ALAMBRE FINO', 1, ''], ['MADERA GRUESA', 0, 'NO SE DOBLA'], ['PIEDRA', 0, 'NO SE DOBLA'], ['VIDRIO', 0, 'NO SE DOBLA: SI LA FORZAMOS, SE ROMPE']];
  var DCOL = { GOMA: '#F06292', PAPEL: '#FFFDE7', TELA: '#90CAF9', 'ALAMBRE FINO': '#B0BEC5', 'MADERA GRUESA': '#A1887F', PIEDRA: '#9E9E9E', VIDRIO: '#B3E5FC' };
  function tira(d, k) { var c = DCOL[d[0]], s = rc(0, 0, 360, 190, '#F5F5F5');
    if (k >= 2 && d[1]) s += '<path d="M60,140 Q180,30 300,140" stroke="' + c + '" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M60,140 Q180,30 300,140" stroke="' + C.osc + '" stroke-width="2" fill="none"/>';
    else s += rc(60, 95, 240, 22, c, C.osc, 4) + (k >= 2 && d[0] === 'VIDRIO' ? '<path d="M175,95 l8,10 l-6,6 l8,6" stroke="' + C.coral + '" stroke-width="3" fill="none"/>' : '');
    if (k === 1 || (k >= 2 && !d[1])) s += '<path d="M30,150 L58,126" stroke="' + C.coral + '" stroke-width="4" marker-end="url(#natfl)"/><path d="M330,150 L302,126" stroke="' + C.coral + '" stroke-width="4" marker-end="url(#natfl)"/>' + em(20, 162, '✋', 24) + em(340, 162, '✋', 24);
    return S(360, 190, s + tx(180, 180, d[0], { a: 'middle', s: 14, w: 900 })); }
  M.doblar = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('d', 'Material', DOB.map(function (d, i) { return [i, d[0]]; }), 0), function (o) { var d = DOB[+(o.d || 0)] || DOB[0];
      return [{ vis: tira(d, 0), txt: 'TENEMOS UNA TIRA DE ' + d[0] + '. VAMOS A PROBAR SI SE DOBLA.' },
        { vis: tira(d, 1), txt: 'EMPUJAMOS LAS DOS PUNTAS HACIA ARRIBA, DESPACITO.' },
        { vis: tira(d, 2), txt: d[1] ? '¡SE DOBLA Y NO SE ROMPE!' : d[2] + '.' },
        { vis: tira(d, 2) + card(d[0] + ': ' + (d[1] ? '🤸 FLEXIBLE' : '🧱 RÍGIDO')), txt: d[1] ? 'SE DOBLA SIN ROMPERSE: ES <b>FLEXIBLE</b>.' : 'NO SE DOBLA: ES <b>RÍGIDO</b>.' + (d[0] === 'VIDRIO' ? ' CUIDADO: EL VIDRIO SE ROMPE SI LO FORZAMOS.' : '') }]; });
  } };
  var DOBX = [['🧦 MEDIA', 1], ['🧱 LADRILLO', 0], ['🥤 SORBETE DE PLÁSTICO', 1], ['🪨 PIEDRA', 0], ['📄 HOJA DE PAPEL', 1], ['🪟 VIDRIO DE LA VENTANA', 0], ['🧣 BUFANDA', 1], ['🪵 TRONCO GRUESO', 0]];
  M.doblar_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(DOB.length + DOBX.length, u);
      if (k < DOB.length) { var d = DOB[k]; return { cons: 'PROBAMOS LA TIRA DE ' + d[0] + '. MIRÁ QUÉ PASÓ: ¿ES FLEXIBLE O RÍGIDA?', html: tira(d, 2), ops: ['FLEXIBLE', 'RÍGIDA'], ok: d[1] ? 'FLEXIBLE' : 'RÍGIDA', ayuda: '¿SE DOBLÓ SIN ROMPERSE?', bien: '¡SÍ!' }; }
      var x = DOBX[k - DOB.length]; return { cons: 'SI QUERÉS DOBLAR ESTE OBJETO: ' + x[0] + '. ¿ES FLEXIBLE O RÍGIDO?', html: '<div class="md-emo">' + x[0].split(' ')[0] + '</div>', ops: ['FLEXIBLE', 'RÍGIDO'], ok: x[1] ? 'FLEXIBLE' : 'RÍGIDO', ayuda: 'IMAGINÁ QUE LO DOBLÁS: ¿SE DOBLA SIN ROMPERSE?', bien: '¡SÍ!' }; });
  } };

  // elegir el material adecuado: para qué sirve el objeto y qué material lo cumple
  var ELM = [['PARAGUAS', '☂️', 'NO DEJAR PASAR EL AGUA DE LA LLUVIA', [['PAPEL', 0, 'SE MOJA Y SE ROMPE'], ['TELA FINA', 0, 'EL AGUA PASA'], ['PLÁSTICO', 1, 'EL AGUA RESBALA Y NO PASA']]],
    ['VENTANA', '🪟', 'DEJAR VER LO DE AFUERA', [['MADERA', 0, 'ES OPACA: NO SE VE NADA'], ['CARTÓN', 0, 'ES OPACO Y SE MOJA'], ['VIDRIO', 1, 'ES TRANSPARENTE: SE VE TODO']]],
    ['VASO PARA VER EL JUGO', '🥤', 'VER EL JUGO DE ADENTRO', [['METAL', 0, 'ES OPACO'], ['CARTÓN', 0, 'ES OPACO Y SE ABLANDA'], ['VIDRIO', 1, 'ES TRANSPARENTE']]],
    ['PELOTA', '⚽', 'REBOTAR Y NO LASTIMAR', [['PIEDRA', 0, 'ES DURA Y RÍGIDA: LASTIMA'], ['MADERA', 0, 'ES RÍGIDA Y NO REBOTA'], ['GOMA', 1, 'ES FLEXIBLE Y REBOTA']]],
    ['CAMPERA DE LLUVIA', '🧥', 'NO MOJARTE Y PODER MOVERTE', [['VIDRIO', 0, 'ES RÍGIDO: NO TE PODRÍAS MOVER'], ['LANA', 0, 'SE EMPAPA CON LA LLUVIA'], ['PLÁSTICO FLEXIBLE', 1, 'NO DEJA PASAR EL AGUA Y SE DOBLA']]]];
  M.elegir_material = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('o', 'Objeto', ELM.map(function (q, i) { return [i, q[0]]; }), 0), function (o) { var q = ELM[+(o.o || 0)] || ELM[0], art = artO(q[0]), lis = function (n) { return '<div class="md-pruebas">' + q[3].slice(0, n).map(function (c) { return '<p>' + muestra(c[0].split(' ')[0]) + ' ' + c[2] + ' <b>' + (c[1] ? '✅' : '❌') + '</b></p>'; }).join('') + '</div>'; };
      var P = [{ vis: '<div class="md-emo">' + q[1] + '</div><p class="md-big">' + q[0] + '</p>', txt: 'QUEREMOS HACER ' + (art === 'LA ' ? 'UNA ' : 'UN ') + q[0] + '. PRIMERO PENSAMOS <b>PARA QUÉ SIRVE</b>: PARA ' + q[2] + '.' }];
      q[3].forEach(function (c, k) { P.push({ vis: '<div class="md-emo">' + q[1] + '</div>' + lis(k + 1), txt: '¿Y SI LO HACEMOS DE ' + c[0] + '? ' + c[2] + '. ' + (c[1] ? '¡SIRVE!' : 'NO SIRVE.') }); });
      var ok = q[3].filter(function (c) { return c[1]; })[0];
      P.push({ vis: '<div class="md-emo">' + q[1] + '</div>' + card('EL MATERIAL ADECUADO: ' + ok[0]), txt: 'EL MATERIAL <b>ADECUADO</b> ES EL QUE SIRVE MEJOR: ' + ok[0] + ', PORQUE ' + ok[2] + '.' });
      return P; });
  } };
  M.elegir_material_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = ELM[N.rot(ELM.length, u)], ok = q[3].filter(function (c) { return c[1]; })[0];
      return { cons: 'QUEREMOS HACER ' + (artO(q[0]) === 'LA ' ? 'UNA ' : 'UN ') + q[0] + ' ' + q[1] + '. TIENE QUE SERVIR PARA ' + q[2] + '. ¿QUÉ MATERIAL CONVIENE?', ops: q[3].map(function (c) { return c[0]; }), ok: ok[0], ayuda: 'PROBÁ CADA MATERIAL EN TU CABEZA: ¿CUMPLE CON LO QUE TIENE QUE HACER?', bien: '¡SÍ! ' + ok[0] + ': ' + ok[2] + '.' }; });
  } };


  // ============ MEZCLAR Y SEPARAR (Naturales 1, misión 6): mezclas de sólidos, con agua, colador, filtro y disolver ============
  var MSOL = [['ARROZ Y POROTOS', ['🍚', 'ARROZ'], ['🫘', 'POROTOS']], ['FIDEOS Y LENTEJAS', ['🍝', 'FIDEOS'], ['🟤', 'LENTEJAS']], ['BOTONES ROJOS Y AZULES', ['🔴', 'BOTONES ROJOS'], ['🔵', 'BOTONES AZULES']], ['PIEDRITAS Y HOJAS SECAS', ['🪨', 'PIEDRITAS'], ['🍂', 'HOJAS SECAS']]];
  function mezclaArr(m, n, seed) { var L = [], i; for (i = 0; i < n; i++) L.push(i % 2 ? m[2][0] : m[1][0]); var s = seed || 7; return L.map(function (x, j) { return [x, ((j * 37 + s) % 97)]; }).sort(function (a, b) { return a[1] - b[1]; }).map(function (x) { return x[0]; }); }
  function bol(cont, tit) { return '<div class="md-bol">' + (tit ? '<small>' + tit + '</small>' : '') + '<div>' + cont + '</div></div>'; }
  M.mezcla_solidos = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('m', 'Mezcla', MSOL.map(function (m, i) { return [i, m[0]]; }), 0), function (o) { var m = MSOL[+(o.m || 0)] || MSOL[0], a = m[1], b = m[2];
      return [{ vis: '<div class="md-fila">' + bol(Array(7).join(a[0] + ' '), a[1]) + bol(Array(7).join(b[0] + ' '), b[1]) + '</div>', txt: 'TENEMOS DOS COSAS SEPARADAS: ' + a[1] + ' Y ' + b[1] + '.' },
        { vis: bol(mezclaArr(m, 12).join(' '), 'TODO JUNTO'), txt: 'LAS JUNTAMOS EN UN BOL Y REVOLVEMOS: ARMAMOS UNA <b>MEZCLA</b>.' },
        { vis: bol(mezclaArr(m, 12).join(' '), 'TODO JUNTO') + card('👀 SE VEN LAS DOS COSAS'), txt: 'EN ESTA MEZCLA SE VE CADA PARTE: VEMOS ' + a[1] + ' Y ' + b[1] + ', CADA UNA CON SU FORMA Y SU COLOR.' },
        { vis: '<div class="md-fila">' + bol(Array(9).join(a[0] + ' '), 'SOLO ' + a[1]) + '</div>' + card('❌ UNA SOLA COSA NO ES MEZCLA'), txt: 'SI HAY UNA SOLA COSA, NO ES UNA MEZCLA. PARA QUE HAYA MEZCLA HACEN FALTA DOS O MÁS COSAS JUNTAS.' }]; });
  } };
  M.mezcla_solidos_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(MSOL.length * 2, u), m = MSOL[k % MSOL.length];
      if (k < MSOL.length) return { cons: '¿ESTO ES UNA MEZCLA?', html: bol(mezclaArr(m, 10).join(' ')), ops: ['SÍ: HAY DOS COSAS JUNTAS', 'NO: HAY UNA SOLA COSA'], ok: 'SÍ: HAY DOS COSAS JUNTAS', ayuda: 'CONTÁ CUÁNTAS COSAS DISTINTAS VES.', bien: '¡SÍ! ES UNA MEZCLA DE ' + m[0] + '.' };
      var a = k % 2 ? m[1] : m[2]; return { cons: '¿ESTO ES UNA MEZCLA?', html: bol(Array(11).join(a[0] + ' ')), ops: ['SÍ: HAY DOS COSAS JUNTAS', 'NO: HAY UNA SOLA COSA'], ok: 'NO: HAY UNA SOLA COSA', ayuda: 'CONTÁ CUÁNTAS COSAS DISTINTAS VES.', bien: '¡SÍ! SOLO HAY ' + a[1] + '.' }; });
  } };
  M.separar_mano = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('m', 'Mezcla', MSOL.map(function (m, i) { return [i, m[0]]; }), 0), function (o) { var m = MSOL[+(o.m || 0)] || MSOL[0], a = m[1], b = m[2], mez = mezclaArr(m, 12), paso = function (n) { var quedan = [], sac = 0; mez.forEach(function (x) { if (x === b[0] && sac < n) sac++; else quedan.push(x); }); return '<div class="md-fila">' + bol(quedan.join(' '), 'BOL') + bol(Array(sac + 1).join(b[0] + ' ') || '…', b[1]) + '</div>'; };
      return [{ vis: paso(0), txt: 'TENEMOS LA MEZCLA DE ' + m[0] + '. LAS PARTES SE VEN Y SON GRANDES.' },
        { vis: paso(2) + '<div class="md-emo md-chico">🤏</div>', txt: 'CON LOS DEDOS SACAMOS ' + b[1] + ', DE A UNO.' },
        { vis: paso(4), txt: 'SEGUIMOS: CADA UNO VA A SU LUGAR.' },
        { vis: paso(6), txt: 'YA NO QUEDA NINGUNO MEZCLADO: EN EL BOL QUEDARON SOLO ' + a[1] + '.' },
        { vis: paso(6) + card('🤏 SE SEPARÓ CON LA MANO'), txt: 'COMO LAS PARTES SE VEN Y SON GRANDES, ESTA MEZCLA SE PUEDE <b>SEPARAR CON LA MANO</b>. ¡SIN LLEVARSE NADA A LA BOCA!' }]; });
  } };
  // práctica: tocar uno por uno los granos de un tipo para sacarlos
  M.separar_mano_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    H.ejercicio(el, api, '', function (c) { var m = MSOL[N.rot(MSOL.length, u)], b = Math.random() < 0.5 ? m[1] : m[2], mez = mezclaArr(m, 12, Math.floor(Math.random() * 50));
      el.querySelector('.lb-cons').innerHTML = 'SEPARÁ CON LA MANO: TOCÁ TODOS LOS <b>' + b[1] + '</b> ' + b[0] + ' PARA SACARLOS DEL BOL.';
      c.innerHTML = '<div class="md-bol grande"><div>' + mez.map(function (x, i) { return '<button type="button" class="md-grano" data-i="' + i + '" data-ok="' + (x === b[0] ? 1 : 0) + '">' + x + '</button>'; }).join('') + '</div></div><p class="lb-ayuda">TOCÁ UN GRANO PARA SACARLO; TOCALO OTRA VEZ PARA DEVOLVERLO.</p>';
      c.onclick = function (e) { var g = e.target.closest('.md-grano'); if (g) g.classList.toggle('fuera'); };
      return { comprobar: function () { var G = [].slice.call(c.querySelectorAll('.md-grano')), mal = G.filter(function (g) { return g.classList.contains('fuera') && g.getAttribute('data-ok') === '0'; }).length, faltan = G.filter(function (g) { return !g.classList.contains('fuera') && g.getAttribute('data-ok') === '1'; }).length;
          return mal ? { ok: false, msg: 'SACASTE ' + mal + ' QUE NO ERA' + (mal > 1 ? 'N ' : ' ') + b[1] + '.' } : faltan ? { ok: false, msg: 'TODAVÍA QUEDA' + (faltan > 1 ? 'N ' : ' ') + faltan + ' EN EL BOL.' } : { ok: true, msg: '¡LISTO! SEPARASTE LA MEZCLA CON LA MANO.' }; },
        resolver: function () { [].forEach.call(c.querySelectorAll('.md-grano'), function (g) { g.classList.toggle('fuera', g.getAttribute('data-ok') === '1'); }); } };
    }); otro(el);
  } };

  // mezclas con agua: ¿se va al fondo, flota o se asienta?
  var VAG = [['ARENA', 'fondo', 'LA ARENA SE VA AL FONDO DEL VASO'], ['PIEDRA', 'fondo', 'LA PIEDRA SE HUNDE: QUEDA EN EL FONDO'], ['ACEITE', 'flota', 'EL ACEITE NO SE MEZCLA: QUEDA ARRIBA, FLOTANDO'], ['CORCHO', 'flota', 'EL CORCHO FLOTA: SE QUEDA ARRIBA DEL AGUA'], ['TIERRA', 'asienta', 'AL PRINCIPIO EL AGUA SE PONE MARRÓN; SI ESPERAMOS, LA TIERRA BAJA AL FONDO'], ['HOJITA SECA', 'flota', 'LA HOJITA FLOTA ARRIBA DEL AGUA']];
  function vaso(m, k) { var s = rc(0, 0, 240, 230, '#FAFAFA') + '<path d="M60,30 L70,210 L170,210 L180,30" fill="none" stroke="#78909C" stroke-width="4"/>', turb = m && m[1] === 'asienta' && k === 2;
    s += '<path d="M64,80 L70,208 L170,208 L176,80 Z" fill="' + (turb ? '#A1887F' : '#B3E5FC') + '" opacity=".8"/>';
    if (m && k >= 1) { var t = m[1], nm = m[0];
      if (k === 1) s += em(120, 40, nm === 'ACEITE' ? '🫗' : nm === 'ARENA' ? '🥄' : nm === 'TIERRA' ? '🥄' : nm === 'PIEDRA' ? '🪨' : nm === 'CORCHO' ? '🍾' : '🍂', 30);
      else if (t === 'fondo' || (t === 'asienta' && k >= 3)) s += nm === 'PIEDRA' ? '<ellipse cx="120" cy="196" rx="26" ry="12" fill="#9E9E9E" stroke="#616161" stroke-width="2"/>' : rc(72, 190, 96, 17, nm === 'TIERRA' ? '#6D4C41' : '#E6C07B', null, 4);
      else if (t === 'flota') s += nm === 'ACEITE' ? rc(65, 68, 110, 14, '#FDD835', null, 3) : nm === 'CORCHO' ? rc(105, 68, 30, 16, '#A1887F', '#6D4C41', 4) : em(120, 76, '🍂', 22); }
    return S(240, 230, s); }
  M.vaso_agua = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('m', 'Echamos', VAG.map(function (m, i) { return [i, m[0]]; }), 0), function (o) { var m = VAG[+(o.m || 0)] || VAG[0], P = [{ vis: vaso(null, 0), txt: 'TENEMOS UN VASO CON AGUA. LO HACEMOS CON UN ADULTO.' }, { vis: vaso(m, 1), txt: 'ECHAMOS ' + m[0] + ' AL AGUA Y REVOLVEMOS.' }];
      if (m[1] === 'asienta') { P.push({ vis: vaso(m, 2), txt: 'AL REVOLVER, EL AGUA SE PONE MARRÓN.' }); P.push({ vis: vaso(m, 3), txt: 'ESPERAMOS UN RATO, SIN MOVER EL VASO: LA TIERRA BAJA DESPACITO AL FONDO.' }); }
      else P.push({ vis: vaso(m, 3), txt: 'MIRAMOS CON ATENCIÓN: ' + m[2] + '.' });
      P.push({ vis: vaso(m, 3) + card(m[1] === 'flota' ? '⬆️ FLOTA: QUEDA ARRIBA' : '⬇️ SE VA AL FONDO'), txt: m[1] === 'flota' ? '<b>FLOTAR</b> ES QUEDARSE ARRIBA DEL AGUA.' : 'LO QUE ES MÁS PESADO QUE EL AGUA SE VA AL <b>FONDO</b>.' + (m[1] === 'asienta' ? ' CON PACIENCIA, LA MEZCLA SE SEPARA SOLA.' : '') });
      return P; });
  } };
  M.vaso_agua_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var m = VAG[N.rot(VAG.length, u)], ok = m[1] === 'flota' ? '⬆️ QUEDA ARRIBA: FLOTA' : '⬇️ SE VA AL FONDO';
      return { cons: 'ECHAMOS ' + m[0] + ' EN UN VASO CON AGUA Y ESPERAMOS. ¿QUÉ PASA?', html: vaso(m, 1), ops: ['⬆️ QUEDA ARRIBA: FLOTA', '⬇️ SE VA AL FONDO'], ok: ok, ayuda: 'PENSÁ: ¿ES PESADO COMO UNA PIEDRA O LIVIANO COMO UN CORCHO?', bien: '¡SÍ! ' + m[2] + '.' }; });
  } };

  // separar con colador y con filtro
  var COL = [['AGUA CON FIDEOS', '🍝', 'FIDEOS', 1, 'LOS FIDEOS SON MÁS GRANDES QUE LOS AGUJEROS: QUEDAN ARRIBA'], ['AGUA CON ARVEJAS', '🟢', 'ARVEJAS', 1, 'LAS ARVEJAS SON MÁS GRANDES QUE LOS AGUJEROS: QUEDAN ARRIBA'], ['ARENA CON PIEDRITAS', '🪨', 'PIEDRITAS', 1, 'LA ARENA PASA; LAS PIEDRITAS QUEDAN ARRIBA'], ['AGUA CON TIERRA', '🟤', 'TIERRA', 0, 'LA TIERRA ES TAN CHIQUITA QUE PASA POR LOS AGUJEROS']];
  function colador(m, k) { var s = rc(0, 0, 300, 240, '#FAFAFA') + '<path d="M70,60 Q150,150 230,60 Z" fill="#CFD8DC" stroke="#607D8B" stroke-width="3"/>' + rc(230, 56, 50, 8, '#607D8B', null, 3);
    for (var i = 0; i < 6; i++) for (var j = 0; j < 2; j++) s += ci(105 + i * 18, 75 + j * 14, 3.5, '#FAFAFA');
    s += '<path d="M90,180 L100,232 L200,232 L210,180" fill="none" stroke="#78909C" stroke-width="3"/>';
    if (k >= 1) s += m[3] || k === 1 ? em(150, k === 1 ? 30 : 78, m[1], 26) + (k === 1 ? '' : em(130, 82, m[1], 20) + em(170, 82, m[1], 20)) : '';
    if (k >= 2) s += '<path d="M140,120 l0,40 M160,120 l0,40" stroke="#4FC3F7" stroke-width="3" stroke-dasharray="4 4"/>' + rc(102, 205, 96, 25, m[3] ? '#B3E5FC' : '#A1887F', null, 3) + (m[0] === 'ARENA CON PIEDRITAS' ? rc(102, 205, 96, 25, '#E6C07B', null, 3) : '');
    return S(300, 240, s); }
  M.colador = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('m', 'Mezcla', COL.map(function (m, i) { return [i, m[0]]; }), 0), function (o) { var m = COL[+(o.m || 0)] || COL[0];
      return [{ vis: colador(m, 0), txt: 'EL <b>COLADOR</b> TIENE AGUJEROS. ABAJO PONEMOS UN RECIPIENTE.' },
        { vis: colador(m, 1), txt: 'UN ADULTO ECHA LA MEZCLA: ' + m[0] + '.' },
        { vis: colador(m, 2), txt: m[3] ? 'LO CHIQUITO PASA POR LOS AGUJEROS Y CAE ABAJO.' : 'TODO PASA POR LOS AGUJEROS: EL AGUA SALE MARRÓN.' },
        { vis: colador(m, 2) + card(m[3] ? '✅ ' + m[2] + ' ATRAPADOS' : '❌ EL COLADOR NO SIRVE ACÁ'), txt: m[4] + '.' + (m[3] ? '' : ' PARA ESTO HACE FALTA ALGO CON AGUJERITOS MÁS CHIQUITOS.') }]; });
  } };
  M.colador_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var m = COL[N.rot(3, u)];
      return { cons: 'UN ADULTO PASA ' + m[0] + ' POR EL COLADOR. ¿QUÉ QUEDA ARRIBA, EN EL COLADOR?', html: colador(m, 1), ops: mezclar([m[2], m[0] === 'ARENA CON PIEDRITAS' ? 'ARENA' : 'AGUA', 'NADA']), ok: m[2], ayuda: 'LO MÁS GRANDE QUE LOS AGUJEROS NO PASA.', bien: '¡SÍ! ' + m[4] + '.' }; });
  } };
  var FIL = [['AGUA CON TIERRA', 'LA TIERRA', 'AGUA LIMPITA'], ['CAFÉ CON AGUA CALIENTE', 'EL POLVO DE CAFÉ', 'EL CAFÉ LÍQUIDO'], ['AGUA CON ARENA FINA', 'LA ARENA', 'AGUA LIMPITA']];
  function filtroD(m, k) { var s = rc(0, 0, 300, 240, '#FAFAFA') + '<path d="M80,40 L220,40 L150,150 Z" fill="#FFFDE7" stroke="#BCAAA4" stroke-width="3"/>' + '<path d="M95,190 L105,232 L195,232 L205,190" fill="none" stroke="#78909C" stroke-width="3"/>';
    for (var i = 0; i < 14; i++) s += ci(105 + (i % 7) * 15, 60 + Math.floor(i / 7) * 16, 1.2, '#BCAAA4');
    if (k >= 1) s += '<path d="M100,52 L200,52 L170,100 L130,100 Z" fill="#8D6E63" opacity="' + (k >= 2 ? 1 : 0.7) + '"/>';
    if (k >= 2) s += '<path d="M150,150 l0,40" stroke="#4FC3F7" stroke-width="3" stroke-dasharray="4 4"/>' + rc(108, 205, 84, 25, m[2] === 'EL CAFÉ LÍQUIDO' ? '#6D4C41' : '#B3E5FC', null, 3);
    return S(300, 240, s + tx(240, 90, 'FILTRO', { s: 12, w: 900 })); }
  M.filtro = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('m', 'Mezcla', FIL.map(function (m, i) { return [i, m[0]]; }), 0), function (o) { var m = FIL[+(o.m || 0)] || FIL[0];
      return [{ vis: filtroD(m, 0), txt: 'EL <b>FILTRO</b> ES DE PAPEL O DE TELA, CON AGUJERITOS TAN CHIQUITOS QUE CASI NO SE VEN.' },
        { vis: filtroD(m, 1), txt: 'UN ADULTO ECHA ' + m[0] + ' EN EL FILTRO.' },
        { vis: filtroD(m, 2), txt: 'POR LOS AGUJERITOS PASA SOLO EL LÍQUIDO: ABAJO CAE ' + m[2] + '.' },
        { vis: filtroD(m, 2) + card('🧻 EL FILTRO ATRAPA ' + m[1]), txt: m[1] + ' QUEDA EN EL FILTRO. EL FILTRO SEPARA COSAS MÁS CHIQUITAS QUE EL COLADOR. ¡OJO: ESA AGUA NO SE TOMA!' }]; });
  } };
  var QUE_USO = [['AGUA CON FIDEOS 🍝', 'COLADOR'], ['AGUA CON TIERRA 🟤', 'FILTRO'], ['CAFÉ CON AGUA ☕', 'FILTRO'], ['AGUA CON ARVEJAS 🟢', 'COLADOR'], ['ARENA CON PIEDRITAS 🪨', 'COLADOR'], ['AGUA CON ARENA FINA', 'FILTRO']];
  M.filtro_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = QUE_USO[N.rot(QUE_USO.length, u)];
      return { cons: 'QUEREMOS SEPARAR: <b>' + q[0] + '</b>. ¿QUÉ CONVIENE USAR?', html: '<div class="md-emo">🥣 🧻</div>', ops: ['COLADOR', 'FILTRO'], ok: q[1], ayuda: 'SI LO QUE QUERÉS ATRAPAR ES GRANDE, ALCANZA EL COLADOR; SI ES MUY CHIQUITO, HACE FALTA EL FILTRO.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };

  // disolver: se mezcla tanto con el agua que ya no se ve
  var DIS = [['AZÚCAR', 1, 'EL AGUA QUEDA DULCE'], ['SAL', 1, 'EL AGUA QUEDA SALADA'], ['JUGO EN POLVO', 1, 'EL AGUA QUEDA CON GUSTO Y COLOR'], ['ARENA', 0, 'LOS GRANITOS SE VEN EN EL FONDO'], ['ACEITE', 0, 'SE VE UNA CAPA AMARILLA ARRIBA'], ['BOTÓN', 0, 'EL BOTÓN SIGUE ENTERO EN EL FONDO']];
  function vasoD(d, k) { var s = rc(0, 0, 240, 230, '#FAFAFA') + '<path d="M60,30 L70,210 L170,210 L180,30" fill="none" stroke="#78909C" stroke-width="4"/><path d="M64,80 L70,208 L170,208 L176,80 Z" fill="' + (d && d[0] === 'JUGO EN POLVO' && k >= 3 ? '#FFCC80' : '#B3E5FC') + '" opacity=".8"/>';
    if (d && k >= 1) { var n = d[1] ? (k === 1 ? 14 : k === 2 ? 6 : 0) : 14;
      if (d[0] === 'ACEITE') s += rc(65, 68, 110, 14, '#FDD835', null, 3); else if (d[0] === 'BOTÓN') s += ci(120, 196, 12, '#E57373', '#B71C1C') + ci(116, 196, 2, '#fff') + ci(124, 196, 2, '#fff');
      else for (var i = 0; i < n; i++) s += ci(80 + (i * 37) % 80, (d[1] && k === 1 ? 90 + (i * 23) % 100 : 192 + (i * 7) % 12), 2.6, d[0] === 'ARENA' ? '#C8A165' : d[0] === 'JUGO EN POLVO' ? '#FB8C00' : '#fff', '#90A4AE'); }
    if (k === 2) s += '<path d="M150,20 L110,190" stroke="#B0BEC5" stroke-width="5"/>';
    return S(240, 230, s); }
  M.disolver = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('d', 'Echamos', DIS.map(function (d, i) { return [i, d[0]]; }), 0), function (o) { var d = DIS[+(o.d || 0)] || DIS[0];
      return [{ vis: vasoD(null, 0), txt: 'VASO CON AGUA, CUCHARITA Y UN ADULTO CERCA.' },
        { vis: vasoD(d, 1), txt: 'ECHAMOS ' + d[0] + ' EN EL AGUA.' },
        { vis: vasoD(d, 2), txt: 'REVOLVEMOS CON LA CUCHARITA' + (d[1] ? ': LOS GRANITOS SE VAN ACHICANDO.' : '.') },
        { vis: vasoD(d, 3), txt: d[1] ? 'YA NO SE VE: ' + (d[0] === 'SAL' ? 'LA ' : 'EL ') + d[0] + ' <b>SE DISOLVIÓ</b>. NO DESAPARECIÓ: ' + d[2] + '.' : 'SEGUIMOS VIÉNDOLO: ' + d[2] + '. <b>NO SE DISOLVIÓ</b>.' },
        { vis: vasoD(d, 3) + card(d[1] ? '💧 ' + d[0] + ': SE DISUELVE' : '👀 ' + d[0] + ': NO SE DISUELVE'), txt: d[1] ? 'SE DISOLVIÓ: SE REPARTIÓ EN EL AGUA Y YA NO LO VEMOS, PERO SIGUE AHÍ.' : 'LO QUE NO SE DISUELVE SE SIGUE VIENDO EN EL AGUA.' }]; });
  } };
  M.disolver_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var d = DIS[N.rot(DIS.length, u)];
      return { cons: 'ECHAMOS ' + d[0] + ' EN AGUA Y REVOLVIMOS. MIRÁ EL VASO: ¿SE DISOLVIÓ?', html: vasoD(d, 3), ops: ['SÍ: YA NO SE VE', 'NO: SE SIGUE VIENDO'], ok: d[1] ? 'SÍ: YA NO SE VE' : 'NO: SE SIGUE VIENDO', ayuda: 'MIRÁ SI QUEDÓ ALGO EN EL FONDO O ARRIBA.', bien: '¡SÍ! ' + d[2] + '.' }; });
  } };
  // tabla de pruebas: ¿se disuelve?
  M.prueba_disolver = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = [DIS[0], DIS[3], DIS[1], DIS[5]];
    escena(el, '', function () { var tab = function (n, on) { return '<table class="md-reg"><tr><th>LO QUE ECHAMOS</th><th>¿SE VE DESPUÉS?</th><th>¿SE DISOLVIÓ?</th></tr>' + L.map(function (d, j) { return '<tr class="' + (j === on ? 'on' : '') + '"><td>' + d[0] + '</td><td>' + (j < n ? (d[1] ? 'NO' : 'SÍ') : '…') + '</td><td>' + (j < n ? (d[1] ? '✅ SÍ' : '❌ NO') : '…') + '</td></tr>'; }).join('') + '</table>'; };
      var P = [{ vis: tab(0), txt: 'VAMOS A PROBAR CUATRO COSAS, UNA EN CADA VASO, Y ANOTAMOS LO QUE PASA.' }];
      L.forEach(function (d, k) { P.push({ vis: vasoD(d, 3) + tab(k + 1, k), txt: d[0] + ': DESPUÉS DE REVOLVER, ' + (d[1] ? 'YA NO SE VE. SE DISOLVIÓ.' : 'SE SIGUE VIENDO. NO SE DISOLVIÓ.') }); });
      P.push({ vis: tab(4) + card('PARA SABER, HAY QUE PROBAR Y ANOTAR'), txt: 'LA TABLA NOS AYUDA A COMPARAR: EL AZÚCAR Y LA SAL SE DISUELVEN; LA ARENA Y EL BOTÓN, NO.' });
      return P; });
  } };


  // ============ EL CIELO (Naturales 1, misión 7): camino del sol, la Tierra gira, la luna y sus fases, el cielo y su registro ============
  var MOMS = [['AMANECER', 40, 172, '#FFCCBC', 'EL SOL SALE POR UN LADO DEL CIELO', '🌅'], ['MAÑANA', 115, 95, '#B3E5FC', 'EL SOL VA SUBIENDO. ES LA HORA DEL DESAYUNO', '🥣'], ['MEDIODÍA', 210, 42, '#81D4FA', 'EL SOL ESTÁ BIEN ALTO. ES LA HORA DEL ALMUERZO', '🍝'], ['TARDE', 305, 95, '#B3E5FC', 'EL SOL VA BAJANDO. ES LA HORA DE LA MERIENDA', '🧉'], ['ATARDECER', 380, 172, '#FFAB91', 'EL SOL SE PONE, SE ESCONDE POR EL OTRO LADO', '🌇'], ['NOCHE', -1, -1, '#1A237E', 'NO VEMOS EL SOL: SE ESCONDIÓ, NO SE APAGÓ', '🌙']];
  function cieloSol(k, camino) { var m = MOMS[k], s = rc(0, 0, 420, 230, m[3]) + rc(0, 180, 420, 50, k === 5 ? '#33691E' : '#9CCC65') + em(90, 168, '🏠', 34) + em(330, 162, '🌳', 40);
    if (camino) s += '<path d="M40,178 Q210,-80 380,178" stroke="' + (k === 5 ? '#FFF59D' : '#FFF') + '" stroke-width="3" fill="none" stroke-dasharray="6 6" opacity=".8"/>';
    s += k === 5 ? em(330, 50, '🌙', 30) + em(90, 40, '⭐', 14) + em(200, 70, '⭐', 12) : ci(m[1], m[2], 22, '#FDD835', '#F9A825');
    return S(420, 230, s + tx(12, 222, 'UN LADO', { s: 11, w: 900, c: '#fff' }) + tx(408, 222, 'EL OTRO LADO', { a: 'end', s: 11, w: 900, c: '#fff' })); }
  M.camino_sol = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return MOMS.map(function (m, k) { return { vis: cieloSol(k, true) + '<p class="md-big">' + m[5] + ' ' + m[0] + '</p>', txt: '<b>' + m[0] + '</b>: ' + m[4] + '.' + (k === 5 ? ' AL OTRO DÍA VUELVE A SALIR POR EL MISMO LADO. ¡NUNCA MIRES EL SOL DIRECTO!' : '') }; }); });
  } };
  M.camino_sol_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = [0, 2, 4, 1, 3][N.rot(5, u)], m = MOMS[k];
      if (k === 0 || k === 2 || k === 4) return { cons: 'MIRÁ DÓNDE ESTÁ EL SOL. ¿QUÉ MOMENTO DEL DÍA ES?', html: cieloSol(k), ops: ['AMANECER', 'MEDIODÍA', 'ATARDECER'], ok: m[0], ayuda: 'SALE POR UN LADO, AL MEDIODÍA ESTÁ ALTO Y SE PONE POR EL OTRO LADO.', bien: '¡SÍ! ' + m[0] + '.' };
      return { cons: k === 1 ? '¿DÓNDE ESTÁ EL SOL A LA HORA DEL DESAYUNO?' : '¿DÓNDE ESTÁ EL SOL A LA HORA DE LA MERIENDA?', html: '<div class="md-emo">' + m[5] + '</div>', ops: ['SUBIENDO, CERCA DEL LADO DONDE SALE', 'BAJANDO, CERCA DEL LADO DONDE SE PONE', 'ESCONDIDO: NO SE VE'], ok: k === 1 ? 'SUBIENDO, CERCA DEL LADO DONDE SALE' : 'BAJANDO, CERCA DEL LADO DONDE SE PONE', ayuda: 'A LA MAÑANA EL SOL SUBE; A LA TARDE, BAJA.', bien: '¡SÍ! ' + m[4] + '.' }; });
  } };

  // la Tierra gira: un lado mira al sol (día) y el otro no (noche)
  function tierraGira(a, quien) { var cx = 260, cy = 125, r = 78, rad = a * Math.PI / 180, x = cx - (r + 14) * Math.cos(rad), y = cy - (r + 14) * Math.sin(rad), dia = Math.cos(rad) > 0;
    var s = rc(0, 0, 420, 250, '#0D1B2A') + ci(52, 125, 40, '#FDD835', '#F9A825') + tx(52, 186, 'SOL', { a: 'middle', s: 13, w: 900, c: '#FDD835' }) + '<path d="M98,95 L170,95 M98,125 L170,125 M98,155 L170,155" stroke="#FFF59D" stroke-width="3" opacity=".6"/>' +
      ci(cx, cy, r, '#4FC3F7') + '<path d="M' + (cx - 30) + ',' + (cy - 40) + ' q20,-10 35,5 q10,20 -5,30 q-20,5 -30,-15 z M' + (cx + 10) + ',' + (cy + 20) + ' q25,-5 30,15 q-10,20 -30,10 z" fill="#66BB6A"/>' + '<path d="M' + cx + ',' + (cy - r) + ' A' + r + ',' + r + ' 0 0,1 ' + cx + ',' + (cy + r) + ' Z" fill="rgba(0,0,0,.6)"/>' +
      '<path d="M' + (cx - 40) + ',' + (cy - r - 16) + ' A' + (r + 20) + ',' + (r + 20) + ' 0 0,1 ' + (cx + 40) + ',' + (cy - r - 16) + '" stroke="#fff" stroke-width="3" fill="none" marker-end="url(#natfl)"/>' + tx(cx - 70, cy + r + 22, 'DÍA ☀️', { s: 13, w: 900, c: '#FFF59D' }) + tx(cx + 30, cy + r + 22, 'NOCHE 🌙', { s: 13, w: 900, c: '#B0BEC5' });
    if (quien !== false) s += ci(x, y, 15, dia ? '#FFF59D' : '#37474F') + em(x, y, '🧒', 20);
    return S(420, 250, s); }
  var GIRO = [[0, 'TOMI ESTÁ DEL LADO QUE MIRA AL SOL: PARA ÉL ES DE <b>DÍA</b>.'], [80, 'LA TIERRA SIGUE GIRANDO Y TOMI SE ACERCA AL BORDE: ES EL <b>ATARDECER</b>.'], [180, 'AHORA TOMI ESTÁ DEL LADO QUE NO MIRA AL SOL: PARA ÉL ES DE <b>NOCHE</b>. EL SOL SIGUE ALUMBRANDO EL OTRO LADO.'], [280, 'SIGUE GIRANDO Y TOMI VUELVE A ASOMARSE AL SOL: ES EL <b>AMANECER</b>.'], [360, 'DIO UNA VUELTA ENTERA: PASÓ UN DÍA COMPLETO, CON SU DÍA Y SU NOCHE.']];
  M.gira_tierra = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [{ vis: tierraGira(0, false), txt: 'LA TIERRA ES REDONDA Y <b>GIRA</b> COMO UN TROMPO. EL SOL ESTÁ QUIETO Y ALUMBRA UN LADO.' }].concat(GIRO.map(function (g) { return { vis: tierraGira(g[0]), txt: g[1] }; })); });
  } };
  M.gira_tierra_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, A = [0, 30, 330, 150, 180, 210];
    elegir(el, api, function () { var a = A[N.rot(A.length, u)], dia = Math.cos(a * Math.PI / 180) > 0;
      return { cons: 'MIRÁ DÓNDE ESTÁ TOMI 🧒 EN LA TIERRA. ¿PARA ÉL ES DE DÍA O DE NOCHE?', html: tierraGira(a), ops: ['☀️ DE DÍA', '🌙 DE NOCHE'], ok: dia ? '☀️ DE DÍA' : '🌙 DE NOCHE', ayuda: 'EL LADO QUE MIRA AL SOL TIENE DÍA; EL OTRO, NOCHE.', bien: dia ? '¡SÍ! SU LADO MIRA AL SOL.' : '¡SÍ! SU LADO NO MIRA AL SOL.' }; });
  } };

  // la luna no tiene luz propia: la ilumina el sol
  function lunaLuz(k) { var dia = k === 4, s = rc(0, 0, 400, 220, dia ? '#81D4FA' : '#111827');
    if (dia) return S(400, 220, s + ci(70, 60, 26, '#FDD835') + ci(300, 70, 26, 'rgba(255,255,255,.75)') + rc(0, 180, 400, 40, '#9CCC65') + tx(300, 116, 'LA LUNA, DE DÍA', { a: 'middle', s: 12, w: 900 }));
    s += ci(300, 110, 46, k >= 2 ? '#37474F' : '#1F2937', '#374151');
    if (k >= 2) s += '<path d="M300,64 A46,46 0 0,0 300,156 Z" fill="#F5F5F5"/>' + '<polygon points="70,90 70,130 254,150 254,70" fill="#FFF59D" opacity=".35"/>';
    s += k >= 1 ? ci(55, 110, 30, k >= 2 ? '#FDD835' : '#6B7280') + tx(55, 160, k >= 2 ? 'SOL' : 'SOL (APAGADO)', { a: 'middle', s: 11, w: 900, c: '#fff' }) : '';
    return S(400, 220, s + tx(300, 180, 'LUNA', { a: 'middle', s: 12, w: 900, c: '#fff' })); }
  M.luna_luz = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [{ vis: lunaLuz(0), txt: 'LA <b>LUNA</b> ES COMO UNA PELOTA ENORME DE PIEDRA QUE GIRA ALREDEDOR DE LA TIERRA.' },
      { vis: lunaLuz(1), txt: 'SI NADIE LA ILUMINA, NO LA VEMOS: LA LUNA <b>NO TIENE LUZ PROPIA</b>.' },
      { vis: lunaLuz(2), txt: 'EL <b>SOL</b> LA ILUMINA. LA LUZ REBOTA EN LA LUNA Y POR ESO LA VEMOS BRILLAR DE NOCHE.' },
      { vis: lunaLuz(3) + card('🔦 COMO UNA PELOTA ILUMINADA CON UNA LINTERNA'), txt: 'ES COMO UNA PELOTA EN UN CUARTO OSCURO: SOLO BRILLA LA PARTE QUE ALUMBRA LA LINTERNA.' },
      { vis: lunaLuz(4), txt: 'A VECES TAMBIÉN SE VE <b>DE DÍA</b>, MÁS PÁLIDA, PORQUE EL CIELO ESTÁ MUY CLARO.' }]; });
  } };

  // las fases de la luna (vista desde el sur: la creciente se ilumina del lado izquierdo)
  var FASES = [['LUNA NUEVA', 'nueva', 'NO SE VE: EL LADO ILUMINADO MIRA PARA OTRO LADO'], ['CUARTO CRECIENTE', 'crec', 'SE VE LA MITAD, Y CADA NOCHE SE VE UN POCO MÁS'], ['LUNA LLENA', 'llena', 'SE VE REDONDA Y ENTERA'], ['CUARTO MENGUANTE', 'meng', 'SE VE LA OTRA MITAD, Y CADA NOCHE SE VE UN POCO MENOS']];
  function lunaFase(t, x, y, r) { x = x || 60; y = y || 60; r = r || 40; var s = ci(x, y, r, '#374151', '#6B7280');
    if (t === 'llena') s = ci(x, y, r, '#F5F5F5', '#9CA3AF'); else if (t === 'crec') s += '<path d="M' + x + ',' + (y - r) + ' A' + r + ',' + r + ' 0 0,0 ' + x + ',' + (y + r) + ' Z" fill="#F5F5F5"/>'; else if (t === 'meng') s += '<path d="M' + x + ',' + (y - r) + ' A' + r + ',' + r + ' 0 0,1 ' + x + ',' + (y + r) + ' Z" fill="#F5F5F5"/>';
    return s; }
  function tiraFases(k, sin) { return S(420, 150, rc(0, 0, 420, 150, '#111827') + FASES.map(function (f, j) { var x = 55 + j * 103; return (j <= k ? lunaFase(f[1], x, 62, 36) + tx(x, 128, f[0].replace('CUARTO ', ''), { a: 'middle', s: 10.5, w: 900, c: j === k ? '#FDD835' : '#fff' }) : tx(x, 70, '?', { a: 'middle', s: 30, w: 900, c: '#6B7280' })) + (j < 3 ? tx(x + 52, 66, '➜', { a: 'middle', s: 16, c: '#9CA3AF' }) : ''); }).join('') + (sin ? '' : '')); }
  M.fases = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: tiraFases(-1), txt: 'LA LUNA PARECE CAMBIAR DE FORMA. ESAS FORMAS SE LLAMAN <b>FASES</b>. LA LUNA NO SE ROMPE: CAMBIA LA PARTE ILUMINADA QUE VEMOS.' }];
      FASES.forEach(function (f, k) { P.push({ vis: tiraFases(k), txt: '<b>' + f[0] + '</b>: ' + f[2] + '.' }); });
      P.push({ vis: tiraFases(3) + card('🔁 NUEVA ➜ CRECIENTE ➜ LLENA ➜ MENGUANTE ➜ NUEVA'), txt: 'DESPUÉS DE LA MENGUANTE VUELVE LA NUEVA, Y EMPIEZA OTRA VEZ. CADA FASE DURA MÁS O MENOS UNA SEMANA.' });
      return P; });
  } };
  M.fases_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(8, u), f = FASES[k % 4], nom = FASES.map(function (x) { return x[0]; });
      if (k < 4) return { cons: 'MIRÁ LA LUNA. ¿EN QUÉ FASE ESTÁ?', html: S(140, 130, rc(0, 0, 140, 130, '#111827') + lunaFase(f[1], 70, 65, 46)), ops: nom, ok: f[0], ayuda: 'NADA: NUEVA. ENTERA: LLENA. MITAD QUE CRECE: CRECIENTE. MITAD QUE ACHICA: MENGUANTE.', bien: '¡SÍ! ' + f[0] + '.' };
      var sig = FASES[(k % 4 + 1) % 4][0]; return { cons: 'HOY LA LUNA ESTÁ EN <b>' + f[0] + '</b>. ¿QUÉ FASE VIENE DESPUÉS?', html: S(140, 130, rc(0, 0, 140, 130, '#111827') + lunaFase(f[1], 70, 65, 46)), ops: nom.filter(function (x) { return x !== f[0]; }), ok: sig, ayuda: 'EL ORDEN ES: NUEVA, CRECIENTE, LLENA, MENGUANTE, Y VUELVE A EMPEZAR.', bien: '¡SÍ! DESPUÉS VIENE ' + sig + '.' }; });
  } };

  // el cielo de día y de noche
  var CIE = { 'DE DÍA': [['☀️', 'EL SOL', 'ILUMINA Y DA CALOR. ¡NUNCA LO MIRES DIRECTO!'], ['☁️', 'LAS NUBES', 'BLANCAS O GRISES, CAMBIAN DE FORMA'], ['🐦', 'LOS PÁJAROS', 'VUELAN DE ÁRBOL EN ÁRBOL'], ['🌙', 'A VECES, LA LUNA', 'PÁLIDA, CON EL CIELO MUY CLARO']], 'DE NOCHE': [['🌕', 'LA LUNA', 'BRILLA PORQUE LA ILUMINA EL SOL'], ['⭐', 'LAS ESTRELLAS', 'PUNTITOS DE LUZ MUY, MUY LEJANOS'], ['☁️', 'LAS NUBES', 'TAMBIÉN ESTÁN, AUNQUE SE VEN MENOS']] };
  function cieloDN(t, n) { var d = t === 'DE DÍA', L = CIE[t], pos = d ? [[80, 60], [230, 55], [330, 110], [350, 40]] : [[320, 60], [120, 50], [220, 100]], s = rc(0, 0, 420, 210, d ? '#81D4FA' : '#0D1B2A') + rc(0, 180, 420, 30, d ? '#9CCC65' : '#33691E');
    if (!d && n >= 2) [[60, 90], [180, 30], [260, 140], [380, 120], [40, 30], [300, 20]].forEach(function (q) { s += em(q[0], q[1], '✨', 12); });
    L.slice(0, n).forEach(function (q, j) { s += em(pos[j][0], pos[j][1], q[0], j === 3 && d ? 26 : 38); });
    return S(420, 210, s); }
  M.cielo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('t', 'Miramos', [['DE DÍA', 'EL CIELO DE DÍA'], ['DE NOCHE', 'EL CIELO DE NOCHE']], 'DE DÍA'), function (o) { var t = CIE[o.t] ? o.t : 'DE DÍA', L = CIE[t], P = [{ vis: cieloDN(t, 0), txt: 'MIRAMOS EL CIELO ' + t + '. ¿QUÉ VEMOS?' }];
      L.forEach(function (q, k) { P.push({ vis: cieloDN(t, k + 1), txt: q[0] + ' <b>' + q[1] + '</b>: ' + q[2] + '.' }); });
      P.push({ vis: cieloDN(t, L.length) + card(t === 'DE DÍA' ? '☀️ DE DÍA: SOL, NUBES Y A VECES LA LUNA' : '🌙 DE NOCHE: LUNA, ESTRELLAS Y NUBES'), txt: 'EL CIELO CAMBIA ENTRE EL DÍA Y LA NOCHE. ELEGÍ EL OTRO CIELO ARRIBA Y COMPARÁ.' });
      return P; });
  } };

  // registro del cielo: dibujo + hora + lo que vi, de día y de noche
  var REGC = [['SOFI', [['9 H', '🌤️', 'SOL Y NUBES'], ['21 H', '🌕⭐', 'LUNA LLENA Y ESTRELLAS']]], ['TOMI', [['10 H', '☁️🌧️', 'NUBES GRISES Y LLUVIA'], ['20 H', '🌓⭐', 'MEDIA LUNA Y ESTRELLAS']]]];
  function paginaCielo(r, n, mal) { return '<div class="md-regc">' + r[1].map(function (c, j) { var noche = j === 1, dib = mal === 'sol' && noche ? '☀️' : c[1], hora = mal === 'hora' && j === 0 ? '…' : c[0]; return '<div class="' + (noche ? 'noche' : 'dia') + (j < n ? ' ya' : '') + '"><small>🕘 ' + (j < n ? hora : '…') + '</small><i>' + (j < n ? dib : '✏️') + '</i><b>' + (j < n ? (mal === 'sol' && noche ? 'VI EL SOL' : c[2]) : '') + '</b></div>'; }).join('') + '</div>'; }
  M.registro_cielo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('r', 'Registro de', REGC.map(function (r, i) { return [i, r[0]]; }), 0), function (o) { var r = REGC[+(o.r || 0)] || REGC[0], a = r[1][0], b = r[1][1];
      return [{ vis: paginaCielo(r, 0), txt: r[0] + ' VA A HACER UN <b>REGISTRO DEL CIELO</b>: UNA HOJA CON DOS CUADROS, UNO DE DÍA Y UNO DE NOCHE.' },
        { vis: paginaCielo(r, 1), txt: 'DE DÍA MIRA EL CIELO (SIN MIRAR EL SOL DIRECTO), DIBUJA LO QUE VE Y ANOTA LA HORA: ' + a[0] + '. VIO ' + a[2] + '.' },
        { vis: paginaCielo(r, 2), txt: 'DE NOCHE HACE LO MISMO: A LAS ' + b[0] + ' VIO ' + b[2] + '.' },
        { vis: paginaCielo(r, 2) + card('🔍 COMPARO: DE DÍA ' + a[2] + ' · DE NOCHE ' + b[2]), txt: 'POR ÚLTIMO <b>COMPARA</b> LOS DOS DIBUJOS. DIBUJA LO QUE VE DE VERDAD, NO LO QUE SE IMAGINA.' }]; });
  } };
  M.registro_cielo_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(4, u), r = REGC[k % 2], sol = k < 2;
      return { cons: sol ? 'MIRÁ EL REGISTRO DE ' + r[0] + '. ¿QUÉ ESTÁ MAL?' : 'MIRÁ EL REGISTRO DE ' + r[0] + '. ¿QUÉ LE FALTA AL CUADRO DE DÍA?', html: paginaCielo(r, 2, sol ? 'sol' : 'hora'), ops: sol ? ['DE NOCHE NO SE VE EL SOL', 'DE DÍA NO HAY NUBES', 'FALTA ESCRIBIR LA HORA'] : ['LA HORA', 'EL DIBUJO', 'LO QUE VIO'], ok: sol ? 'DE NOCHE NO SE VE EL SOL' : 'LA HORA', ayuda: sol ? 'PENSÁ QUÉ SE VE EN EL CIELO DE NOCHE.' : 'BUSCÁ LOS PUNTITOS (…).', bien: sol ? '¡SÍ! DE NOCHE EL SOL ESTÁ ESCONDIDO.' : '¡SÍ! FALTA LA HORA.' }; });
  } };


  // ============ EL TIEMPO ATMOSFÉRICO (Naturales 1, misión 8): nubes, lluvia, viento, termómetro y calendario del tiempo ============
  function nube(x, y, s, col) { return '<g fill="' + col + '">' + ci(x, y, 26 * s, col) + ci(x + 28 * s, y - 14 * s, 30 * s, col) + ci(x + 58 * s, y, 26 * s, col) + rc(x - 10 * s, y, 80 * s, 24 * s, col, null, 12 * s) + '</g>'; }
  var NUB = [['BLANCA', '#FFFFFF', 'TIENE POCAS GOTITAS Y DEJA PASAR LA LUZ', 'NO TRAE LLUVIA: EL DÍA SIGUE LINDO'], ['GRIS', '#78909C', 'TIENE MUCHÍSIMAS GOTITAS, TAN JUNTAS QUE TAPAN LA LUZ', 'PUEDE TRAER LLUVIA: ¡LLEVÁ PARAGUAS!']];
  function cieloNube(t, zoom) { var n = NUB[t], s = rc(0, 0, 400, 220, t ? '#B0BEC5' : '#81D4FA') + rc(0, 190, 400, 30, '#9CCC65') + (t ? '' : ci(350, 40, 22, '#FDD835')) + nube(90, 90, 1.3, n[1]) + nube(240, 70, 1, n[1]);
    if (zoom) { s += '<circle cx="150" cy="95" r="60" fill="#E3F2FD" stroke="#37474F" stroke-width="6"/>'; for (var i = 0; i < (t ? 40 : 12); i++) s += '<circle cx="' + (115 + (i * 37) % 70) + '" cy="' + (60 + (i * 23) % 70) + '" r="4" fill="#29B6F6"/>'; s += '<line x1="195" y1="140" x2="235" y2="180" stroke="#5D4037" stroke-width="12" stroke-linecap="round"/>'; }
    return S(400, 220, s); }
  M.nubes = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('n', 'Nubes', NUB.map(function (n, i) { return [i, 'NUBES ' + n[0] + 'S']; }), 0), function (o) { var t = +(o.n || 0), n = NUB[t] || NUB[0];
      return [{ vis: cieloNube(t), txt: 'MIRAMOS EL CIELO: HAY NUBES <b>' + n[0] + 'S</b>.' },
        { vis: cieloNube(t, true), txt: 'SI PUDIÉRAMOS MIRAR UNA NUBE DE CERCA, VERÍAMOS QUE ES UN MONTÓN DE <b>GOTITAS DE AGUA</b> MUY CHIQUITAS.' },
        { vis: cieloNube(t, true), txt: 'LA NUBE ' + n[0] + ' ' + n[2] + '.' },
        { vis: cieloNube(t) + card((t ? '🌧️ ' : '🌤️ ') + n[3]), txt: n[3] + '. CAMBIÁ LAS NUBES Y COMPARÁ.' }]; });
  } };
  M.nubes_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(4, u), t = k % 2;
      if (k < 2) return { cons: 'MIRÁ LAS NUBES. ¿PUEDE LLOVER PRONTO?', html: cieloNube(t), ops: ['SÍ: SON NUBES GRISES', 'NO: SON NUBES BLANCAS'], ok: t ? 'SÍ: SON NUBES GRISES' : 'NO: SON NUBES BLANCAS', ayuda: 'LAS NUBES GRISES TIENEN MUCHÍSIMAS GOTITAS.', bien: '¡SÍ! ' + NUB[t][3] + '.' };
      return { cons: '¿DE QUÉ ESTÁN HECHAS LAS NUBES?', html: cieloNube(t, true), ops: ['DE GOTITAS DE AGUA', 'DE ALGODÓN', 'DE HUMO DE LOS AUTOS'], ok: 'DE GOTITAS DE AGUA', ayuda: 'MIRÁ ADENTRO DE LA LUPA.', bien: '¡SÍ! SON GOTITAS DE AGUA.' }; });
  } };
  var LLU = [['☁️', 'EN LA NUBE HAY MUCHAS GOTITAS CHIQUITAS'], ['💧', 'LAS GOTITAS SE JUNTAN Y SE HACEN MÁS GRANDES'], ['🌧️', 'SE PONEN PESADAS Y CAEN: ¡LLUEVE!'], ['🟦', 'EL AGUA FORMA CHARCOS Y CORRE POR LA CALLE'], ['☀️', 'DESPUÉS SALE EL SOL Y LOS CHARCOS SE SECAN']];
  function dibLluvia(k) { var s = rc(0, 0, 400, 230, k >= 4 ? '#81D4FA' : '#B0BEC5') + rc(0, 195, 400, 35, '#9E9E9E') + nube(80, 60, 1.4, k >= 4 ? '#FFFFFF' : '#78909C') + nube(230, 50, 1.1, k >= 4 ? '#FFFFFF' : '#78909C'), i;
    if (k === 0) for (i = 0; i < 14; i++) s += ci(100 + (i * 31) % 180, 55 + (i * 17) % 30, 2, '#E3F2FD');
    if (k === 1) for (i = 0; i < 7; i++) s += ci(105 + (i * 41) % 170, 60 + (i * 13) % 25, 5, '#29B6F6');
    if (k === 2 || k === 3) for (i = 0; i < 18; i++) { var x = 90 + (i * 29) % 230, y = 110 + (i * 37) % 80; s += '<path d="M' + x + ',' + y + ' l-4,12" stroke="#29B6F6" stroke-width="3" stroke-linecap="round"/>'; }
    if (k >= 3) s += '<ellipse cx="140" cy="205" rx="' + (k >= 4 ? 20 : 50) + '" ry="7" fill="#4FC3F7"/><ellipse cx="290" cy="210" rx="' + (k >= 4 ? 12 : 40) + '" ry="6" fill="#4FC3F7"/>';
    if (k >= 4) s += ci(350, 40, 24, '#FDD835');
    return S(400, 230, s); }
  M.lluvia = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return LLU.map(function (q, k) { return { vis: dibLluvia(k), txt: (k + 1) + '. ' + q[0] + ' ' + q[1] + (/!$/.test(q[1]) ? '' : '.') + (k === 2 ? ' SI HAY TORMENTA CON RAYOS, NOS QUEDAMOS ADENTRO.' : '') }; }); });
  } };
  M.lluvia_x = { tipo: 'ejercicio', render: function (el, p, api) {
    ordenar(el, api, function () { return { cons: 'ORDENÁ CÓMO SE FORMA LA LLUVIA.', items: ['☁️ GOTITAS CHIQUITAS EN LA NUBE', '💧 LAS GOTITAS SE JUNTAN', '🌧️ SE PONEN PESADAS Y CAEN', '🟦 SE FORMAN CHARCOS'], ayuda: 'PRIMERO LAS GOTITAS ESTÁN EN LA NUBE; LOS CHARCOS VIENEN AL FINAL.', bien: '¡ASÍ LLUEVE!' }; });
  } };

  // el viento: no se ve, pero vemos lo que mueve
  var VIE = [['SIN VIENTO', 'LA BANDERA CUELGA QUIETA, LAS HOJAS NO SE MUEVEN Y EL BARRILETE NO SUBE'], ['BRISA', 'ES UN VIENTO SUAVE: LA BANDERA SE MUEVE UN POCO Y LAS HOJAS SE BALANCEAN'], ['VIENTO', 'LA BANDERA FLAMEA, LAS RAMAS SE MUEVEN Y EL BARRILETE VUELA ALTO'], ['VENTARRÓN', 'ES UN VIENTO MUY FUERTE: LAS RAMAS SE DOBLAN Y PUEDE VOLAR COSAS. ¡CUIDADO!']];
  function dibViento(f) { var s = rc(0, 0, 400, 230, f === 3 ? '#B0BEC5' : '#81D4FA') + rc(0, 195, 400, 35, '#9CCC65') + rc(60, 70, 5, 130, '#5D4037');
    s += f === 0 ? '<path d="M65,72 L72,72 L70,120 L65,120 Z" fill="' + C.coral + '"/>' : '<path d="M65,72 q' + (25 + f * 12) + ',' + (6 - f * 2) + ' ' + (45 + f * 15) + ',' + (f * 3) + ' l0,' + (35 - f * 4) + ' q-' + (20 + f * 12) + ',-' + (f * 3) + ' -' + (45 + f * 15) + ',' + (2) + ' Z" fill="' + C.coral + '"/>';
    var dob = f * 8; s += '<path d="M250,195 q' + dob + ',-40 ' + (dob * 1.6) + ',-80" stroke="#6D4C41" stroke-width="12" fill="none"/>' + ci(250 + dob * 1.6, 105, 40, '#43A047');
    if (f >= 1) for (var i = 0; i < f * 2; i++) s += em(150 + i * 45, 150 - i * 20, '🍃', 18);
    if (f >= 2) s += '<line x1="330" y1="190" x2="' + (360 - f * 6) + '" y2="' + (110 - f * 20) + '" stroke="#37474F" stroke-width="1.5"/>' + em(360 - f * 6, 100 - f * 20, '🪁', 32);
    else s += em(335, 185, '🪁', 26);
    if (f >= 1) for (var j = 0; j < f; j++) s += '<path d="M' + (100 + j * 20) + ',' + (30 + j * 18) + ' q30,-10 60,0 t60,0" stroke="#fff" stroke-width="3" fill="none" opacity=".8"/>';
    return S(400, 230, s); }
  M.viento = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, H.ctrl('f', 'Fuerza del viento', 0, 3, 1, p.f != null ? p.f : 2), function (o) { var f = +o.f, v = VIE[f];
      return [{ vis: dibViento(0), txt: 'EL <b>VIENTO</b> ES AIRE QUE SE MUEVE. NO LO PODEMOS VER, PERO SÍ SENTIRLO EN LA CARA.' },
        { vis: dibViento(f), txt: 'MIRAMOS LO QUE EL VIENTO MUEVE: LA BANDERA, LAS HOJAS, EL BARRILETE.' },
        { vis: dibViento(f) + card('🌬️ ' + v[0]), txt: '<b>' + v[0] + '</b>: ' + v[1] + '.' },
        { vis: dibViento(f), txt: 'MOVÉ LA FUERZA DEL VIENTO Y MIRÁ CÓMO CAMBIA TODO. CUANTO MÁS FUERTE, MÁS SE MUEVEN LAS COSAS.' }]; });
  } };
  M.viento_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var f = N.rot(4, u);
      return { cons: 'MIRÁ LA BANDERA, EL ÁRBOL Y EL BARRILETE. ¿CÓMO ESTÁ EL VIENTO?', html: dibViento(f), ops: VIE.map(function (v) { return v[0]; }), ok: VIE[f][0], ayuda: 'MIRÁ CUÁNTO SE MUEVEN LAS COSAS.', bien: '¡SÍ! ' + VIE[f][0] + '.' }; });
  } };

  // el termómetro: la rayita sube con el calor y baja con el frío
  function termoG(t, marca) { var h = (t + 5) * 3.4, s = rc(0, 0, 200, 260, '#FAFAFA') + rc(80, 20, 30, 200, '#fff', C.osc, 14) + rc(88, 212 - h, 14, h + 8, t >= 25 ? '#E53935' : t <= 10 ? '#1E88E5' : '#FB8C00', null, 6) + ci(95, 228, 20, t >= 25 ? '#E53935' : t <= 10 ? '#1E88E5' : '#FB8C00', C.osc);
    for (var v = 0; v <= 50; v += 5) { var y = 212 - (v + 5) * 3.4; s += ln(110, y, v % 10 ? 118 : 124, y, C.osc, v % 10 ? 1 : 2) + (v % 10 ? '' : tx(130, y + 5, v + '°', { s: 13, w: 900 })); }
    if (marca) s += '<path d="M60,' + (212 - h) + ' L84,' + (212 - h) + '" stroke="' + C.coral + '" stroke-width="3" marker-end="url(#natfl)"/>' + tx(8, 216 - h, t + ' °C', { s: 14, w: 900, c: C.coral });
    return S(200, 260, s); }
  M.termometro = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, H.ctrl('t', 'Temperatura (°C)', 0, 40, 5, p.t != null ? p.t : 25), function (o) { var t = +o.t;
      return [{ vis: '<div class="md-lupa2">' + termoG(t) + '<div class="md-emo">🌡️</div></div>', txt: 'EL <b>TERMÓMETRO</b> ES UN INSTRUMENTO QUE MIDE LA TEMPERATURA: SI HACE CALOR O FRÍO.' },
        { vis: '<div class="md-lupa2">' + termoG(t) + '</div>', txt: 'TIENE UN LÍQUIDO DE COLOR ADENTRO: CON CALOR <b>SUBE</b>, CON FRÍO <b>BAJA</b>.' },
        { vis: '<div class="md-lupa2">' + termoG(t, true) + '</div>', txt: 'MIRAMOS HASTA DÓNDE LLEGA LA RAYITA Y LEEMOS EL NÚMERO DE AL LADO: <b>' + t + ' °C</b> (GRADOS).' },
        { vis: '<div class="md-lupa2">' + termoG(t, true) + '<div class="md-emo">' + (t >= 25 ? '🥵' : t <= 10 ? '🥶' : '🙂') + '</div></div>', txt: (t >= 25 ? 'HACE <b>CALOR</b>: ROPA LIVIANA Y GORRA.' : t <= 10 ? 'HACE <b>FRÍO</b>: CAMPERA Y BUFANDA.' : 'ESTÁ <b>FRESCO</b>: UN BUZO ALCANZA.') + ' MOVÉ LA TEMPERATURA Y MIRÁ CÓMO SUBE Y BAJA.' }]; });
  } };
  M.termometro_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(2, u);
      if (k === 0) { var t = 5 * (1 + Math.floor(Math.random() * 8)); return { cons: '¿QUÉ TEMPERATURA MARCA EL TERMÓMETRO?', html: '<div class="md-lupa2">' + termoG(t) + '</div>', ops: mezclar([t, t + 5, t - 5 < 0 ? t + 10 : t - 5].map(function (x) { return x + ' °C'; })), ok: t + ' °C', ayuda: 'SEGUÍ LA RAYITA HASTA EL NÚMERO DE AL LADO. CADA RAYITA CHICA SON 5 GRADOS.', bien: '¡SÍ! ' + t + ' °C.' }; }
      var D = mezclar([['LUNES', 10], ['MARTES', 25], ['MIÉRCOLES', 18]]), calor = Math.random() < 0.5, ord = D.slice().sort(function (a, b) { return a[1] - b[1]; }), ok = (calor ? ord[2] : ord[0])[0];
      return { cons: 'TERMÓMETRO: ' + D.map(function (d) { return d[0] + ' ' + d[1] + ' °C'; }).join(' · ') + '. ¿QUÉ DÍA HIZO MÁS ' + (calor ? 'CALOR' : 'FRÍO') + '?', html: '<div class="md-dos">' + D.map(function (d) { return '<div style="text-align:center">' + termoG(d[1]).replace('<svg', '<svg style="max-width:90px"') + '<b>' + d[0] + '</b></div>'; }).join('') + '</div>', ops: D.map(function (d) { return d[0]; }), ok: ok, ayuda: calor ? 'MÁS CALOR: EL NÚMERO MÁS GRANDE.' : 'MÁS FRÍO: EL NÚMERO MÁS CHICO.', bien: '¡SÍ! EL ' + ok + '.' }; });
  } };

  // calendario del tiempo y contar los días de cada tipo
  var TIPOT = [['☀️', 'SOL'], ['☁️', 'NUBLADO'], ['🌧️', 'LLUVIA']];
  var SEMANAS = [['SOFI', [0, 2, 0, 1, 0]], ['TOMI', [1, 1, 2, 1, 0]], ['ANA', [2, 0, 0, 0, 1]]];
  var DIAS5 = ['LUNES', 'MARTES', 'MIÉRCOLES', 'JUEVES', 'VIERNES'];
  function calend(L, n, on) { return '<div class="md-cal">' + DIAS5.map(function (d, j) { return '<div class="' + (j === on ? 'on' : '') + '"><small>' + d + '</small><i>' + (j < n ? TIPOT[L[j]][0] : '…') + '</i></div>'; }).join('') + '</div>'; }
  M.calendario_tiempo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('s', 'Calendario de', SEMANAS.map(function (s, i) { return [i, s[0]]; }), 0), function (o) { var s = SEMANAS[+(o.s || 0)] || SEMANAS[0], P = [{ vis: calend(s[1], 0) + fila(TIPOT.map(function (t) { return ficha(t[0], t[1]); }).join('')), txt: 'EL <b>CALENDARIO DEL TIEMPO</b> ES UN CUADRO CON LOS DÍAS. CADA DÍA MIRAMOS EL CIELO Y DIBUJAMOS CÓMO ESTÁ.' }];
      DIAS5.forEach(function (d, j) { P.push({ vis: calend(s[1], j + 1, j), txt: d + ': ' + s[0] + ' MIRA EL CIELO Y DIBUJA ' + TIPOT[s[1][j]][0] + ' (' + TIPOT[s[1][j]][1] + ').' }); });
      P.push({ vis: calend(s[1], 5), txt: 'ANOTAMOS LO QUE VEMOS EN ESE MOMENTO, NO LO QUE NOS GUSTARÍA. ¡LA SEMANA QUEDÓ COMPLETA!' });
      return P; });
  } };
  M.calendario_tiempo_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var s = SEMANAS[N.rot(SEMANAS.length, u)], t = s[1].indexOf(2) >= 0 ? 2 : 1, j = s[1].indexOf(t);
      return { cons: 'MIRÁ EL CALENDARIO DE ' + s[0] + '. ¿QUÉ DÍA HUBO ' + (t === 2 ? 'LLUVIA 🌧️' : 'NUBES ☁️') + ' POR PRIMERA VEZ?', html: calend(s[1], 5), ops: DIAS5.slice(), ok: DIAS5[j], ayuda: 'BUSCÁ EL DIBUJO EN EL CALENDARIO Y LEÉ EL DÍA DE ARRIBA.', bien: '¡SÍ! EL ' + DIAS5[j] + '.' }; });
  } };
  function barrasT(L, n) { var c = [0, 0, 0]; L.forEach(function (x) { c[x]++; }); return '<div class="md-pruebas">' + TIPOT.map(function (t, k) { return k < n ? '<p class="' + (k === n - 1 ? 'on' : '') + '"><i>' + t[0] + '</i>' + t[1] + ' <span style="letter-spacing:4px">' + Array(c[k] + 1).join('⬛') + '</span> <b>' + c[k] + '</b></p>' : ''; }).join('') + '</div>'; }
  M.barras_tiempo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('s', 'Semana de', SEMANAS.map(function (s, i) { return [i, s[0]]; }), 0), function (o) { var s = SEMANAS[+(o.s || 0)] || SEMANAS[0], c = [0, 0, 0]; s[1].forEach(function (x) { c[x]++; }); var mx = c.indexOf(Math.max.apply(null, c));
      var P = [{ vis: calend(s[1], 5), txt: 'AL FINAL DE LA SEMANA MIRAMOS EL CALENDARIO DE ' + s[0] + ' Y <b>CONTAMOS</b>.' }];
      TIPOT.forEach(function (t, k) { P.push({ vis: calend(s[1], 5) + barrasT(s[1], k + 1), txt: 'DÍAS CON ' + t[0] + ' ' + t[1] + ': CONTAMOS ' + c[k] + '. PINTAMOS UN CUADRADITO POR CADA DÍA.' }); });
      P.push({ vis: barrasT(s[1], 3) + card('LO QUE MÁS HUBO: ' + TIPOT[mx][0] + ' ' + TIPOT[mx][1]), txt: 'COMPARAMOS: LA FILA MÁS LARGA ES LA DE ' + TIPOT[mx][1] + ', CON ' + c[mx] + ' DÍAS. ¡ESO FUE LO QUE MÁS HUBO!' });
      return P; });
  } };
  M.barras_tiempo_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var s = SEMANAS[N.rot(SEMANAS.length, u)], c = [0, 0, 0]; s[1].forEach(function (x) { c[x]++; }); var k = Math.floor(Math.random() * 3), mx = c.indexOf(Math.max.apply(null, c));
      if (Math.random() < 0.5) return { cons: 'EN EL CALENDARIO DE ' + s[0] + ', ¿CUÁNTOS DÍAS HUBO ' + TIPOT[k][0] + ' ' + TIPOT[k][1] + '?', html: calend(s[1], 5), ops: mezclar([c[k], c[k] + 1, c[k] === 0 ? 2 : c[k] - 1].map(String)), ok: String(c[k]), ayuda: 'CONTÁ LOS DIBUJOS IGUALES DE A UNO.', bien: '¡SÍ! ' + c[k] + '.' };
      return { cons: 'EN LA SEMANA DE ' + s[0] + ', ¿QUÉ TIEMPO HUBO MÁS VECES?', html: calend(s[1], 5), ops: TIPOT.map(function (t) { return t[0] + ' ' + t[1]; }), ok: TIPOT[mx][0] + ' ' + TIPOT[mx][1], ayuda: 'CONTÁ CUÁNTOS HAY DE CADA DIBUJO Y COMPARÁ.', bien: '¡SÍ! ' + TIPOT[mx][1] + ', ' + c[mx] + ' DÍAS.' }; });
  } };


  // ============ LUZ, SOMBRAS Y SONIDOS (Naturales 1, misión 9): fuentes de luz, la sombra, vibrar, el sonido viaja e instrumentos ============
  var FLUZ = [['☀️', 'EL SOL', 1, 'DA LUZ DE DÍA'], ['💡', 'LA LÁMPARA', 1, 'DA LUZ CUANDO LA PRENDEMOS'], ['🔦', 'LA LINTERNA', 1, 'DA LUZ CON SUS PILAS'], ['🕯️', 'LA VELA', 1, 'DA LUZ CON SU FUEGO (SOLO CON UN ADULTO)']];
  var NOLUZ = [['🪞', 'EL ESPEJO', 'NO DA LUZ: REFLEJA LA QUE LE LLEGA'], ['🌙', 'LA LUNA', 'NO DA LUZ PROPIA: LA ILUMINA EL SOL'], ['🧸', 'EL OSITO', 'NO DA LUZ: LO VEMOS SI ALGO LO ILUMINA']];
  function cuarto(n) { var on = n > 0, s = rc(0, 0, 400, 200, on ? '#FFF8E1' : '#1F2937') + rc(0, 170, 400, 30, on ? '#D7CCC8' : '#374151') + em(300, 140, '🧸', on ? 40 : 1) + (on ? '' : tx(200, 100, 'NO VEMOS NADA', { a: 'middle', s: 18, w: 900, c: '#9CA3AF' }));
    FLUZ.slice(0, n).forEach(function (f, j) { s += em(50 + j * 70, 50, f[0], 34); }); return S(400, 200, s); }
  M.fuentes_luz = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: cuarto(0), txt: 'EN UN CUARTO SIN NADA DE LUZ NO VEMOS NADA: LA <b>LUZ</b> ES LO QUE NOS DEJA VER LAS COSAS.' }];
      FLUZ.forEach(function (f, k) { P.push({ vis: cuarto(k + 1), txt: f[0] + ' <b>' + f[1] + '</b> ' + f[3] + '. ES UNA <b>FUENTE DE LUZ</b>.' }); });
      P.push({ vis: cuarto(4) + fila(NOLUZ.map(function (q) { return ficha(q[0], q[1] + ' ❌'); }).join('')), txt: 'OTRAS COSAS NO DAN LUZ: LAS VEMOS PORQUE LAS ILUMINA UNA FUENTE DE LUZ. EL ESPEJO Y LA LUNA NO TIENEN LUZ PROPIA.' });
      return P; });
  } };
  M.fuentes_luz_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(FLUZ.slice()).slice(0, 3).map(function (f) { return [f[0] + ' ' + f[1], 0]; }).concat(NOLUZ.map(function (q) { return [q[0] + ' ' + q[1], 1]; })); return { tit: '¿DA LUZ O NO DA LUZ?', cajas: ['💡 DA LUZ', '🌑 NO DA LUZ'], items: mezclar(it).map(function (x, i) { return { v: 'f' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // la sombra: algo tapa la luz y detrás queda oscuro
  var OBJS = [['🧸', 'OSITO', 'EL'], ['🍎', 'MANZANA', 'LA'], ['🦖', 'DINOSAURIO', 'EL'], ['✋', 'MANO', 'LA']];
  function delO(q) { return q[2] === 'EL' ? 'DEL ' + q[1] : 'DE LA ' + q[1]; }
  function sombraD(o, k, lado) { var izq = lado === 'izq', lx = izq ? 360 : 40, s = rc(0, 0, 400, 220, '#1F2937') + rc(izq ? 0 : 340, 20, 60, 180, '#ECEFF1') + tx(izq ? 30 : 370, 214, 'PARED', { a: 'middle', s: 11, w: 900, c: '#fff' }) + em(lx, 110, '🔦', 34);
    if (k >= 1) s += '<polygon points="' + (izq ? 340 : 60) + ',100 ' + (izq ? 340 : 60) + ',120 ' + (izq ? 60 : 340) + ',30 ' + (izq ? 60 : 340) + ',190" fill="#FFF59D" opacity=".35"/>';
    if (k >= 2) s += '<ellipse cx="' + (izq ? 30 : 370) + '" cy="110" rx="24" ry="44" fill="#111827"/>' + tx(izq ? 30 : 370, 60, 'SOMBRA', { a: 'middle', s: 10, w: 900, c: C.coral });
    return S(400, 220, s + em(200, 110, o[0], 56)); }
  M.sombra_tapa = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('o', 'Objeto', OBJS.map(function (q, i) { return [i, q[1]]; }), 0), function (o) { var q = OBJS[+(o.o || 0)] || OBJS[0];
      return [{ vis: sombraD(q, 0), txt: 'CON LA LINTERNA APAGADA NO HAY LUZ... Y TAMPOCO HAY SOMBRA.' },
        { vis: sombraD(q, 1), txt: 'PRENDEMOS LA LINTERNA: LA LUZ VIAJA DERECHITO HACIA LA PARED.' },
        { vis: sombraD(q, 2), txt: q[2] + ' ' + q[1] + ' ES OPAC' + (q[2] === 'EL' ? 'O' : 'A') + ' Y <b>TAPA LA LUZ</b>: DETRÁS QUEDA UN LUGAR OSCURO CON SU FORMA. ¡ES SU <b>SOMBRA</b>!' },
        { vis: sombraD(q, 2) + card('🔦 ➜ ' + q[0] + ' ➜ 🌑 LA SOMBRA VA DEL LADO CONTRARIO A LA LUZ'), txt: 'LA SOMBRA SIEMPRE QUEDA DEL LADO CONTRARIO A LA LUZ. SIN LUZ, NO HAY SOMBRA.' }]; });
  } };
  M.sombra_tapa_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(3, u), q = pick(OBJS);
      if (k === 2) return { cons: 'LA LINTERNA ESTÁ APAGADA Y EL CUARTO ESTÁ OSCURO. ¿' + q[2] + ' ' + q[1] + ' TIENE SOMBRA?', html: sombraD(q, 0), ops: ['NO: SIN LUZ NO HAY SOMBRA', 'SÍ: SIEMPRE HAY SOMBRA'], ok: 'NO: SIN LUZ NO HAY SOMBRA', ayuda: 'LA SOMBRA APARECE CUANDO ALGO TAPA LA LUZ.', bien: '¡SÍ! SIN LUZ NO HAY SOMBRA.' };
      var izq = k === 1; return { cons: 'LA LINTERNA ESTÁ A LA ' + (izq ? 'DERECHA' : 'IZQUIERDA') + ' ' + delO(q) + '. ¿DE QUÉ LADO SE FORMA SU SOMBRA?', html: sombraD(q, 1, izq ? 'izq' : ''), ops: ['DEL LADO IZQUIERDO', 'DEL LADO DERECHO'], ok: izq ? 'DEL LADO IZQUIERDO' : 'DEL LADO DERECHO', ayuda: 'LA SOMBRA VA DEL LADO CONTRARIO A LA LUZ.', bien: '¡SÍ! DEL LADO CONTRARIO A LA LINTERNA.' }; });
  } };

  // vibrar: el sonido viene de algo que se mueve muy rápido
  var VIB = [['REGLA', '📏', 'APOYAMOS LA REGLA EN LA MESA Y EMPUJAMOS LA PUNTA'], ['ELÁSTICO', '➰', 'ESTIRAMOS UN ELÁSTICO Y LO PUNTEAMOS CON EL DEDO'], ['TAMBOR', '🥁', 'GOLPEAMOS EL PARCHE DEL TAMBOR'], ['GARGANTA', '🗣️', 'TOCAMOS LA GARGANTA MIENTRAS HABLAMOS']];
  function vibD(v, k) { var s = rc(0, 0, 380, 200, '#FAFAFA'), mov = k === 1 || k === 2;
    if (v[0] === 'REGLA') { s += rc(30, 120, 150, 50, '#A1887F') + rc(60, 110, 260, 12, '#FDD835', C.osc, 2); if (mov) s += '<path d="M180,116 L320,90 M180,116 L320,142" stroke="#FDD835" stroke-width="10" opacity=".55"/>'; }
    else if (v[0] === 'ELÁSTICO') { s += rc(40, 90, 14, 40, '#795548') + rc(326, 90, 14, 40, '#795548') + (mov ? '<path d="M54,110 Q190,70 326,110 M54,110 Q190,150 326,110" stroke="#E57373" stroke-width="4" fill="none"/>' : '<line x1="54" y1="110" x2="326" y2="110" stroke="#E57373" stroke-width="4"/>'); }
    else if (v[0] === 'TAMBOR') { s += '<ellipse cx="190" cy="80" rx="100" ry="26" fill="#FFF8E1" stroke="' + C.osc + '" stroke-width="3"/>' + rc(90, 80, 200, 80, '#E53935', C.osc, 6) + '<ellipse cx="190" cy="160" rx="100" ry="20" fill="#C62828"/>' + (mov ? '<ellipse cx="190" cy="80" rx="70" ry="14" fill="none" stroke="' + C.coral + '" stroke-width="2"/><ellipse cx="190" cy="80" rx="40" ry="8" fill="none" stroke="' + C.coral + '" stroke-width="2"/>' : ''); }
    else s += em(190, 100, '🧒', 110) + (mov ? '<path d="M150,140 q10,-6 20,0 t20,0 t20,0" stroke="' + C.coral + '" stroke-width="3" fill="none"/>' : '');
    if (mov) s += [0, 1, 2].map(function (i) { return '<path d="M' + (300 + i * 18) + ',50 q10,15 0,30" stroke="' + C.teal + '" stroke-width="3" fill="none"/>'; }).join('') + em(345, 30, '🔊', 22);
    else if (k === 3) s += em(345, 30, '🔇', 22);
    return S(380, 200, s); }
  M.vibrar = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('v', 'Probamos con', VIB.map(function (v, i) { return [i, v[0]]; }), 0), function (o) { var v = VIB[+(o.v || 0)] || VIB[0];
      return [{ vis: vibD(v, 0), txt: 'TENEMOS ' + (v[0] === 'GARGANTA' ? 'NUESTRA GARGANTA' : (v[0] === 'REGLA' ? 'UNA ' : 'UN ') + v[0]) + ' QUIET' + (v[0] === 'REGLA' || v[0] === 'GARGANTA' ? 'A' : 'O') + ': NO SE OYE NADA.' },
        { vis: vibD(v, 1), txt: v[2] + '.' },
        { vis: vibD(v, 2), txt: 'SE MUEVE MUY RÁPIDO PARA UN LADO Y PARA EL OTRO: <b>VIBRA</b>. ¡Y SUENA!' },
        { vis: vibD(v, 3), txt: 'CUANDO DEJA DE VIBRAR, <b>DEJA DE SONAR</b>. TODOS LOS SONIDOS VIENEN DE ALGO QUE VIBRA.' }]; });
  } };
  M.vibrar_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(VIB.length * 2, u), v = VIB[k % VIB.length], mov = k < VIB.length;
      return { cons: 'MIRÁ: ' + (v[0] === 'GARGANTA' ? 'LA GARGANTA' : (v[0] === 'REGLA' ? 'LA REGLA' : 'EL ' + v[0])) + '. ¿ESTÁ SONANDO?', html: vibD(v, mov ? 2 : 0), ops: ['SÍ: ESTÁ VIBRANDO', 'NO: NO VIBRA'], ok: mov ? 'SÍ: ESTÁ VIBRANDO' : 'NO: NO VIBRA', ayuda: 'SI SE MUEVE RÁPIDO PARA LOS DOS LADOS, VIBRA Y SUENA.', bien: mov ? '¡SÍ! VIBRA, ENTONCES SUENA.' : '¡SÍ! SI NO VIBRA, NO SUENA.' }; });
  } };

  // el sonido viaja por el aire hasta las orejas; fuerte o suave
  var SON = [['🚗', 'BOCINA', 3], ['🐶', 'LADRIDO', 2], ['🗣️', 'VOZ', 2], ['🤫', 'SUSURRO', 1], ['🐱', 'RONRONEO', 1]];
  function ondas(s0, f, lejos) { var x0 = 60, x1 = lejos ? 360 : 230, s = rc(0, 0, 400, 180, '#FAFAFA') + em(x0, 90, s0, 44) + em(x1, 90, '👂', 40), n = 4;
    for (var i = 1; i <= n; i++) { var x = x0 + (x1 - x0 - 30) * i / (n + 1); s += '<path d="M' + x + ',' + (90 - 10 - f * 8) + ' q' + (10 + f * 3) + ',' + (10 + f * 8) + ' 0,' + (20 + f * 16) + '" stroke="' + C.teal + '" stroke-width="' + (f + 1) + '" fill="none" opacity="' + (lejos ? 1 - i * 0.18 : 1) + '"/>'; }
    return S(400, 180, s + tx(x1, 150, 'OREJA', { a: 'middle', s: 11, w: 900 })); }
  M.viaja_sonido = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('s', 'Sonido', SON.map(function (q, i) { return [i, q[1]]; }), 0), function (o) { var q = SON[+(o.s || 0)] || SON[0], fuerte = q[2] === 3 ? 'MUY FUERTE' : q[2] === 2 ? 'FUERTE' : 'SUAVE';
      return [{ vis: ondas(q[0], 0), txt: 'ALGO VIBRA Y HACE UN SONIDO: ' + q[0] + ' ' + q[1] + '.' },
        { vis: ondas(q[0], q[2]), txt: 'EL SONIDO <b>VIAJA POR EL AIRE</b>, COMO ONDITAS, HASTA LLEGAR A NUESTRAS OREJAS.' },
        { vis: ondas(q[0], q[2]) + card(q[0] + ' ' + q[1] + ': ' + fuerte), txt: 'ESTE SONIDO ES <b>' + fuerte + '</b>.' + (q[2] === 3 ? ' LOS SONIDOS MUY FUERTES PUEDEN LASTIMAR LAS OREJAS.' : '') },
        { vis: ondas(q[0], q[2], true), txt: 'SI NOS ALEJAMOS, EL SONIDO LLEGA <b>MÁS SUAVE</b>: LAS ONDITAS SE VAN APAGANDO EN EL CAMINO.' }]; });
  } };
  M.viaja_sonido_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(SON.length + 1, u);
      if (k === SON.length) return { cons: 'TOMI ESTÁ LEJOS DEL PERRO 🐶 QUE LADRA. ¿CÓMO LE LLEGA EL LADRIDO?', html: ondas('🐶', 2, true), ops: ['MÁS SUAVE QUE DE CERCA', 'MÁS FUERTE QUE DE CERCA', 'NO LE LLEGA POR EL AIRE'], ok: 'MÁS SUAVE QUE DE CERCA', ayuda: 'LAS ONDITAS SE VAN APAGANDO EN EL CAMINO.', bien: '¡SÍ! DE LEJOS SE OYE MÁS SUAVE.' };
      var q = SON[k]; return { cons: '¿CÓMO SUENA ' + (q[1] === 'VOZ' ? 'UNA VOZ QUE GRITA' : (q[1] === 'BOCINA' || q[1] === 'LADRIDO' || q[1] === 'SUSURRO' || q[1] === 'RONRONEO' ? 'EL ' : 'LA ') + q[1]) + '?', html: '<div class="md-emo">' + q[0] + '</div>', ops: ['FUERTE', 'SUAVE'], ok: q[2] >= 2 ? 'FUERTE' : 'SUAVE', ayuda: 'IMAGINÁ ESE SONIDO: ¿HAY QUE TAPARSE LAS OREJAS O CASI NO SE OYE?', bien: '¡SÍ!' }; });
  } };

  // instrumentos: cómo se tocan y qué vibra
  var INSTR = [['TAMBOR', '🥁', 'GOLPEAR', 'SE GOLPEA CON LA MANO O UN PALILLO', 'VIBRA EL PARCHE'], ['FLAUTA', '🎵', 'SOPLAR', 'SE SOPLA POR UN AGUJERITO', 'VIBRA EL AIRE DE ADENTRO'], ['GUITARRA', '🎸', 'PUNTEAR', 'SE PUNTEAN LAS CUERDAS CON LOS DEDOS', 'VIBRAN LAS CUERDAS'], ['CASCABELES', '🔔', 'SACUDIR', 'SE SACUDEN DE UN LADO AL OTRO', 'VIBRAN LAS BOLITAS Y EL METAL'], ['TROMPETA', '🎺', 'SOPLAR', 'SE SOPLA APRETANDO LOS LABIOS', 'VIBRAN LOS LABIOS Y EL AIRE'], ['VIOLÍN', '🎻', 'FROTAR', 'SE FROTAN LAS CUERDAS CON UN ARCO', 'VIBRAN LAS CUERDAS']];
  M.instrumentos_nat = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('i', 'Instrumento', INSTR.map(function (q, i) { return [i, q[0]]; }), 0), function (o) { var q = INSTR[+(o.i || 0)] || INSTR[0], art = q[0] === 'FLAUTA' || q[0] === 'GUITARRA' || q[0] === 'TROMPETA' ? 'LA ' : q[0] === 'CASCABELES' ? 'LOS ' : 'EL ';
      return [{ vis: '<div class="md-emo">' + q[1] + '</div><p class="md-big">' + q[0] + '</p>', txt: 'UN <b>INSTRUMENTO</b> ES UN OBJETO QUE USAMOS PARA HACER MÚSICA. MIRAMOS ' + art + q[0] + '.' },
        { vis: '<div class="md-emo">' + q[1] + '</div>' + card('👐 ' + q[2]), txt: '¿CÓMO SE TOCA? ' + q[3] + '.' },
        { vis: '<div class="md-emo md-vibra">' + q[1] + '</div>' + card('〰️ ' + q[4]), txt: 'AL TOCARL' + (art === 'LA ' ? 'A' : art === 'LOS ' ? 'OS' : 'O') + ', ' + q[4] + ': POR ESO SUENA.' },
        { vis: fila(['GOLPEAR', 'SOPLAR', 'PUNTEAR', 'SACUDIR', 'FROTAR'].map(function (f) { return ficha(f === q[2] ? '✅' : '·', f, f === q[2] ? 'on' : ''); }).join('')), txt: 'HAY INSTRUMENTOS QUE SE GOLPEAN, SE SOPLAN, SE PUNTEAN, SE SACUDEN O SE FROTAN. EN TODOS, ALGO VIBRA. CAMBIÁ EL INSTRUMENTO.' }]; });
  } };
  M.instrumentos_nat_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = INSTR[N.rot(INSTR.length, u)], F = ['GOLPEAR', 'SOPLAR', 'PUNTEAR', 'SACUDIR', 'FROTAR'];
      return { cons: '¿CÓMO SE TOCA ' + (q[0] === 'FLAUTA' || q[0] === 'GUITARRA' || q[0] === 'TROMPETA' ? 'LA ' : q[0] === 'CASCABELES' ? 'LOS ' : 'EL ') + q[0] + '?', html: '<div class="md-emo">' + q[1] + '</div>', ops: mezclar([q[2]].concat(mezclar(F.filter(function (f) { return f !== q[2]; })).slice(0, 2))), ok: q[2], ayuda: 'PENSÁ QUÉ HACEN LAS MANOS O LA BOCA CON ESE INSTRUMENTO.', bien: '¡SÍ! ' + q[3] + ': ' + q[4] + '.' }; });
  } };


  // ============ CUIDAMOS NUESTRO ENTORNO (Naturales 1, misión 10): el patio, cuida o daña, el cartel, el mensaje, repaso del año y las tres ideas ============
  var PAT = [['ÁRBOLES', '🌳', 'VIVO'], ['PLANTAS', '🌷', 'VIVO'], ['BICHITOS', '🐞', 'VIVO'], ['PÁJAROS', '🐦', 'VIVO'], ['BANCOS', '🪑', 'COSA'], ['TACHOS', '🗑️', 'COSA']];
  var PATPOS = { 'ÁRBOLES': [[50, 90], [120, 80], [330, 85]], 'PLANTAS': [[180, 175], [215, 180], [250, 175]], 'BICHITOS': [[90, 190], [300, 195], [160, 200]], 'PÁJAROS': [[60, 35], [250, 30], [350, 40]], 'BANCOS': [[200, 125], [280, 130]], 'TACHOS': [[30, 160], [370, 165]] };
  function patioD(cnt, ver, marca) { var s = rc(0, 0, 400, 110, '#E3F2FD') + rc(0, 110, 400, 110, '#C5E1A5') + rc(0, 140, 400, 12, '#BCAAA4');
    PAT.forEach(function (q, k) { if (ver != null && ver < k) return; (PATPOS[q[0]] || []).slice(0, cnt[k]).forEach(function (pp) { s += em(pp[0], pp[1], q[1], q[0] === 'ÁRBOLES' ? 44 : 24); if (marca === k) s += ci(pp[0], pp[1], 20, 'none', C.coral); }); });
    return S(400, 220, s); }
  function regPatio(cnt, hasta) { return fila(PAT.slice(0, hasta + 1).map(function (q, k) { return ficha(q[1], q[0] + ': ' + cnt[k]); }).join('')); }
  M.patio = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Patio', [[0, 'DE LA ESCUELA'], [1, 'DE LA PLAZA']], 0), function (o) { var cnt = +(o.c || 0) ? [3, 2, 3, 3, 1, 2] : [2, 3, 2, 1, 2, 1];
      return [{ vis: patioD(cnt, -1), txt: 'SALIMOS AL PATIO A <b>OBSERVAR</b>: MIRAMOS CON ATENCIÓN TODO LO QUE HAY ALREDEDOR.' },
        { vis: patioD(cnt, 1), txt: 'PRIMERO MIRAMOS LO QUE ESTÁ PLANTADO: ' + cnt[0] + ' ÁRBOLES Y ' + cnt[1] + ' PLANTAS.' },
        { vis: patioD(cnt, 3), txt: 'DESPUÉS BUSCAMOS ANIMALES: BICHITOS EN EL SUELO Y PÁJAROS EN EL AIRE.' },
        { vis: patioD(cnt, 5), txt: 'TAMBIÉN HAY COSAS QUE HICIERON LAS PERSONAS: BANCOS Y TACHOS.' },
        { vis: patioD(cnt, 5) + regPatio(cnt, 5), txt: 'ANOTAMOS CUÁNTOS HAY DE CADA UNO: ESO ES UN <b>REGISTRO</b> DE LO QUE OBSERVAMOS.' }]; });
  } };
  M.patio_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var cnt = PAT.map(function (q) { return 1 + Math.floor(Math.random() * (PATPOS[q[0]].length)); }), k = N.rot(PAT.length, u), q = PAT[k], n = cnt[k];
      var ops = mezclar([n].concat(mezclar([1, 2, 3, 4].filter(function (x) { return x !== n; })).slice(0, 2))).map(String);
      return { cons: 'OBSERVÁ EL PATIO. ¿CUÁNTOS ' + q[0] + ' ' + q[1] + ' HAY?', html: patioD(cnt), ops: ops, ok: String(n), ayuda: 'CONTÁ DESPACITO, TOCANDO CON EL DEDO CADA UNO.', bien: '¡SÍ! HAY ' + n + '. ¡LO ANOTAMOS EN EL REGISTRO!' }; });
  } };

  // cuida o daña: la acción y lo que le pasa al ambiente
  var ACCAMB = [['TIRAR PAPELES AL PISO', '🧻⬇️', 0, 'EL PATIO QUEDA SUCIO Y LOS BICHITOS Y PÁJAROS PUEDEN COMERLOS'], ['USAR EL TACHO', '🗑️', 1, 'EL PATIO QUEDA LIMPIO PARA TODOS'], ['DEJAR LA CANILLA ABIERTA', '🚰', 0, 'SE PIERDE AGUA LIMPIA QUE NECESITAMOS'], ['CERRAR LA CANILLA', '🚰✋', 1, 'AHORRAMOS EL AGUA LIMPIA'], ['ROMPER UNA RAMA', '🌳💥', 0, 'EL ÁRBOL SE LASTIMA Y LOS PÁJAROS PIERDEN SU LUGAR'], ['REGAR LAS PLANTAS', '🌷💧', 1, 'LAS PLANTAS CRECEN SANAS'], ['PISAR EL CANTERO', '👟🌱', 0, 'LAS PLANTITAS SE APLASTAN Y NO CRECEN'], ['APAGAR LA LUZ AL SALIR', '💡✋', 1, 'NO GASTAMOS ENERGÍA QUE NO USAMOS']];
  M.cuida_dana = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Acción', ACCAMB.map(function (q, i) { return [i, q[0]]; }), 0), function (o) { var q = ACCAMB[+(o.a || 0)] || ACCAMB[0], ok = q[2];
      return [{ vis: '<div class="md-emo">' + q[1] + '</div><p class="md-big">' + q[0] + '</p>', txt: 'MIRAMOS UNA ACCIÓN: ' + q[0] + '.' },
        { vis: '<div class="md-emo">' + q[1] + '</div>' + card('➜ ' + q[3]), txt: '¿QUÉ LE PASA AL AMBIENTE? ' + q[3] + '.' },
        { vis: '<div class="md-emo">' + q[1] + '</div>' + card(ok ? '💚 CUIDA EL AMBIENTE' : '💔 DAÑA EL AMBIENTE', ok ? '' : 'mal'), txt: ok ? 'ESTA ACCIÓN <b>CUIDA</b> EL AMBIENTE.' : 'ESTA ACCIÓN <b>DAÑA</b> EL AMBIENTE. MEJOR NO LA HACEMOS.' },
        { vis: fila(ACCAMB.filter(function (x) { return x[2] === ok; }).map(function (x) { return ficha(x[1], x[0]); }).join('')), txt: (ok ? 'OTRAS ACCIONES QUE TAMBIÉN CUIDAN.' : 'OTRAS ACCIONES QUE TAMBIÉN DAÑAN.') + ' CAMBIÁ LA ACCIÓN.' }]; });
  } };
  M.cuida_dana_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(ACCAMB.filter(function (x) { return x[2]; })).slice(0, 3).concat(mezclar(ACCAMB.filter(function (x) { return !x[2]; })).slice(0, 3)); return { tit: '¿CUIDA O DAÑA EL AMBIENTE?', cajas: ['💚 CUIDA', '💔 DAÑA'], items: mezclar(it).map(function (x, i) { return { v: 'c' + i, t: x[1] + ' ' + x[0], c: x[2] ? 0 : 1 }; }) }; }); otro(el);
  } };

  // el cartel: título, dibujo y mensaje
  var CART = [['¡CUIDEMOS EL PATIO!', '🗑️', 'USÁ EL TACHO'], ['¡EL AGUA VALE!', '🚰', 'CERRÁ LA CANILLA'], ['¡PLANTAS SANAS!', '🌱', 'NO PISES EL CANTERO'], ['¡LUZ QUE NO SE USA!', '💡', 'APAGÁ LA LUZ']];
  function cartelD(c, k, tap) { var g = function (t, x) { return tap ? '<g data-t="' + t + '" class="nat-tap">' + x + '</g>' : x; },
    s = rc(70, 10, 260, 220, '#FFFDE7', C.osc, 3);
    if (k >= 1) s += g('TÍTULO', rc(85, 20, 230, 40, '#FFF59D') + tx(200, 47, c[0], { a: 'middle', s: 17, w: 900, c: C.coral }));
    if (k >= 2) s += g('DIBUJO', rc(140, 70, 120, 90, '#E0F2F1') + em(200, 115, c[1], 60));
    if (k >= 3) s += g('MENSAJE', rc(85, 172, 230, 44, '#B2DFDB') + tx(200, 201, c[2], { a: 'middle', s: 18, w: 900, c: C.osc }));
    return S(400, 240, s); }
  M.cartel = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Cartel', CART.map(function (q, i) { return [i, q[2]]; }), 0), function (o) { var c = CART[+(o.c || 0)] || CART[0];
      return [{ vis: cartelD(c, 0), txt: 'UN <b>CARTEL</b> ES UNA HOJA GRANDE QUE SE PEGA EN LA PARED PARA QUE TODOS LEAN LO MISMO.' },
        { vis: cartelD(c, 1), txt: 'ARRIBA VA EL <b>TÍTULO</b>, CON LETRAS GRANDES: ' + c[0] },
        { vis: cartelD(c, 2), txt: 'EN EL MEDIO, UN <b>DIBUJO</b> QUE AYUDA A ENTENDER: ' + c[1] },
        { vis: cartelD(c, 3), txt: 'ABAJO, EL <b>MENSAJE</b>: DICE QUÉ HACER. «' + c[2] + '».' }]; });
  } };
  M.cartel_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    tocar(el, api, function () { var q = ['TÍTULO', 'DIBUJO', 'MENSAJE'][N.rot(3, u)], c = pick(CART); return { cons: 'TOCÁ EN EL CARTEL: <b>' + q + '</b>.', svg: cartelD(c, 3, true), ok: q, ayuda: 'TÍTULO: ARRIBA. DIBUJO: EN EL MEDIO. MENSAJE: ABAJO, DICE QUÉ HACER.', bien: '¡SÍ! ESE ES EL ' + q + '.' }; });
  } };

  // el mensaje: corto, claro y bien escrito
  var MSJ = [['USÁ EL TACHO', 'CUANDO TERMINES DE COMER, SI TENÉS UN PAPEL, ACORDATE DE QUE HAY UN LUGAR', '🗑️'], ['CERRÁ LA CANILLA', 'EL AGUA ES ALGO QUE SALE DE LAS CANILLAS DE LA ESCUELA', '🚰'], ['NO PISES EL CANTERO', 'EN EL CANTERO HAY UNAS PLANTAS QUE PLANTARON LOS CHICOS DE SEGUNDO', '🌱'], ['REGÁ LAS PLANTAS', 'LAS PLANTAS SON SERES VIVOS Y A VECES TIENEN SED EN VERANO', '🌷']];
  M.mensaje = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('m', 'Mensaje', MSJ.map(function (q, i) { return [i, q[0]]; }), 0), function (o) { var q = MSJ[+(o.m || 0)] || MSJ[0], pal = q[0].split(' ');
      return [{ vis: '<div class="md-emo">' + q[2] + '</div>' + card('❌ ' + q[1], 'mal'), txt: 'ESTE MENSAJE ES MUY LARGO Y NO DICE QUÉ HAY QUE HACER. DESDE LEJOS NADIE LO LEE.' },
        { vis: '<div class="md-emo">' + q[2] + '</div>' + card('✅ ' + q[0]), txt: 'ESTE SÍ: ES <b>CORTO</b> Y DICE <b>QUÉ HACER</b>. EMPIEZA CON LA ACCIÓN.' },
        { vis: fila(pal.map(function (w) { return ficha('✏️', w); }).join('')), txt: 'LO ESCRIBIMOS EN IMPRENTA MAYÚSCULA, PALABRA POR PALABRA, CON ESPACIO ENTRE LAS PALABRAS.' },
        { vis: card('✅ ' + q[0]) + card('🔎 LO LEEMOS OTRA VEZ: ¿FALTA O SOBRA ALGUNA LETRA?'), txt: 'AL TERMINAR, <b>RELEEMOS</b> PARA REVISAR QUE CADA PALABRA ESTÉ BIEN ESCRITA.' }]; });
  } };
  M.mensaje_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    ordenar(el, api, function () { var q = MSJ[N.rot(MSJ.length, u)]; return { cons: 'ARMÁ EL MENSAJE DEL CARTEL: TOCÁ LAS PALABRAS EN ORDEN.', html: '<div class="md-emo">' + q[2] + '</div>', items: q[0].split(' '), bien: '¡MUY BIEN! «' + q[0] + '».' }; });
  } };

  // repaso del año: los cuatro temas
  var TEMAS = [['MI CUERPO', '🧒', ['👀 LOS OJOS', '🦷 LOS DIENTES', '🖐️ LA MANO']], ['LOS ANIMALES', '🐾', ['🪶 LAS PLUMAS', '🐟 LAS ALETAS', '🐄 COME PASTO']], ['LAS PLANTAS', '🌱', ['🍃 LA HOJA', '🌸 LA FLOR', '🌰 LA SEMILLA']], ['EL CIELO', '🌙', ['☀️ EL SOL', '🌗 LAS FASES DE LA LUNA', '☁️ LAS NUBES']]];
  M.repaso_anio = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">📒</div>', txt: 'ESTE AÑO EXPLORAMOS MUCHAS COSAS. ¡LAS REPASAMOS UNA POR UNA!' }];
      TEMAS.forEach(function (t, k) { P.push({ vis: fila(TEMAS.slice(0, k + 1).map(function (x, j) { return ficha(x[1], x[0], j === k ? 'on' : ''); }).join('')) + card(t[2].join(' · ')), txt: t[1] + ' <b>' + t[0] + '</b>: POR EJEMPLO, ' + t[2].map(function (x) { return x.replace(/^\S+ /, ''); }).join(', ') + '.' }); });
      return P; });
  } };
  M.repaso_anio_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var ts = mezclar(TEMAS.slice()).slice(0, 2), it = []; ts.forEach(function (t, c) { mezclar(t[2].slice()).slice(0, 3).forEach(function (x) { it.push([x, c]); }); });
      return { tit: '¿DE QUÉ TEMA ES?', cajas: ts.map(function (t) { return t[1] + ' ' + t[0]; }), items: mezclar(it).map(function (x, i) { return { v: 'r' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // tres ideas para cuidar: usar menos, reutilizar y separar
  var TRES = [['USAR MENOS', '🧃➡️🥤', 'LLEVAMOS NUESTRA BOTELLA EN VEZ DE COMPRAR UNA NUEVA CADA DÍA'], ['REUTILIZAR', '🍾➡️🪴', 'LA BOTELLA VACÍA SE CONVIERTE EN MACETA O EN LAPICERO'], ['SEPARAR', '🗑️🟢🟡', 'LO QUE SE PUEDE RECICLAR VA EN UN TACHO Y LA COMIDA EN OTRO']];
  var TRESX = [['HACEMOS UN PORTALÁPICES CON UNA LATA VACÍA', 1], ['PONEMOS LOS PAPELES EN UN TACHO Y LAS CÁSCARAS EN OTRO', 2], ['USAMOS LAS DOS CARAS DE LA HOJA', 0], ['LA CAJA DE ZAPATOS SE VUELVE UNA CASITA PARA LOS JUGUETES', 1], ['LLEVAMOS UNA BOLSA DE TELA AL ALMACÉN', 0], ['LAS BOTELLAS DE PLÁSTICO VAN AL TACHO DE RECICLAR', 2]];
  M.tres_r = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🍾</div><p class="md-big">UNA BOTELLA VACÍA</p>', txt: 'CON UNA BOTELLA VACÍA PODEMOS PENSAR TRES IDEAS PARA CUIDAR EL AMBIENTE.' }];
      TRES.forEach(function (t, k) { P.push({ vis: fila(TRES.slice(0, k + 1).map(function (x, j) { return ficha(x[1], x[0], j === k ? 'on' : ''); }).join('')), txt: '<b>' + t[0] + '</b>: ' + t[2] + '.' }); });
      P.push({ vis: fila(TRES.map(function (x) { return ficha(x[1], x[0]); }).join('')) + card('💚 ASÍ HAY MENOS BASURA'), txt: 'CON LAS TRES IDEAS TIRAMOS MENOS COSAS Y EL AMBIENTE ESTÁ MÁS LIMPIO.' });
      return P; });
  } };
  M.tres_r_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = TRESX[N.rot(TRESX.length, u)]; return { cons: q[0] + '. ¿QUÉ IDEA USAMOS?', html: '<div class="md-emo">♻️</div>', ops: TRES.map(function (t) { return t[0]; }), ok: TRES[q[1]][0], ayuda: 'USAR MENOS: GASTAR MENOS. REUTILIZAR: USAR OTRA VEZ. SEPARAR: CADA COSA EN SU TACHO.', bien: '¡SÍ! ES ' + TRES[q[1]][0] + '.' }; });
  } };

  // ============ LA ESCALERA DE NÚMEROS (Matemática 2, misión 1): series que suben o bajan, de 1 o de 10, hasta el 200 ============
  // vals en el orden en que se camina (de izquierda a derecha); sube: cada escalón más alto; baja: cada escalón más bajo
  function escalD(vals, k, falta, baja) { var n = vals.length, w = 400, h = 230, sw = 64, sh = 34, s = rc(0, 0, w, h, '#F1F8E9'), top = function (i) { return h - 20 - (baja ? n - i : i + 1) * sh; };
    for (var i = 0; i < n; i++) { var x = 40 + i * sw, y = top(i), vis = k == null || i <= k;
      s += rc(x, y, sw, h - 20 - y, '#FFE0B2', C.osc, 2);
      if (vis) s += falta === i ? rc(x + 8, y + 5, sw - 16, sh - 10, '#fff', C.coral, 3) + tx(x + sw / 2, y + 23, '?', { a: 'middle', s: 18, w: 900, c: C.coral }) : tx(x + sw / 2, y + 23, String(vals[i]), { a: 'middle', s: 17, w: 900, c: k === i ? C.coral : C.osc }); }
    var kk = k == null ? n - 1 : k;
    return S(w, h, s + em(40 + kk * sw + sw / 2, top(kk) - 16, '🧒', 26)); }
  function escalSer(a, de, baja) { var L = []; for (var i = 0; i < 5; i++) L.push(baja ? a - de * i : a + de * i); return L; }
  M.escalera = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var de = p.de || 10, baja = p.dir === 'baja', ops = p.desde || (baja ? [200, 195, 160] : [100, 103, 150]);
    escena(el, sel('a', 'Empieza en', ops.map(function (x) { return [x, String(x)]; }), ops[0]), function (o) { var a = +(o.a || ops[0]), L = escalSer(a, de, baja), P = [];
      for (var i = 0; i < 5; i++) P.push({ vis: escalD(L, i, null, baja), txt: i === 0 ? 'TOMI SE PARA EN EL ESCALÓN <b>' + L[0] + '</b>.' : (baja ? 'BAJA UN ESCALÓN: RESTA ' : 'SUBE UN ESCALÓN: SUMA ') + de + ' Y LLEGA AL <b>' + L[i] + '</b>.' });
      P.push({ vis: escalD(L, null, null, baja) + card(L.join(' → ')), txt: 'LA SERIE <b>' + (baja ? 'BAJA' : 'SUBE') + '</b> DE ' + de + ' EN ' + de + (de === 10 ? ': SOLO CAMBIA LA CIFRA DE LAS DECENAS; LAS UNIDADES QUEDAN IGUAL.' : de === 100 ? ': SOLO CAMBIA LA CIFRA DE LAS CENTENAS; LAS OTRAS QUEDAN IGUAL.' : ': CADA NÚMERO ES ' + (baja ? 'UNO MENOS' : 'UNO MÁS') + ' QUE EL ANTERIOR.') });
      return P; });
  } };
  M.escalera_x = { tipo: 'ejercicio', render: function (el, p, api) {
    respuesta(el, api, function () { var de = p.de || pick([1, 10]), baja = p.dir === 'baja' || (p.dir === 'mezcla' && Math.random() < .5), lo = (p.min || 100) + (baja ? de * 4 : 0), hi = (p.max || 200) - (baja ? 0 : de * 4), a = lo + Math.floor(Math.random() * (hi - lo + 1)), L = escalSer(a, de, baja), f = 1 + Math.floor(Math.random() * 3);
      return { cons: 'LA ESCALERA ' + (baja ? 'BAJA' : 'SUBE') + ' DE ' + de + ' EN ' + de + '. ¿QUÉ NÚMERO VA EN EL ESCALÓN DEL <b>?</b>', html: escalD(L, null, f, baja), campos: [{ v: L[f] }], ayuda: (baja ? 'RESTÁ ' : 'SUMÁ ') + de + ' AL NÚMERO DEL ESCALÓN ANTERIOR.', bien: '¡MUY BIEN! ' + L[f - 1] + (baja ? ' − ' : ' + ') + de + ' = ' + L[f] + '.' }; });
  } };

  // ============ COMPARAR CIFRA POR CIFRA (Matemática 2, misión 4): centenas, después decenas, después unidades ============
  var CPARES = [[367, 381], [527, 572], [830, 803], [619, 591], [748, 745]];
  function tabCmp(a, b, k, gana) { var sa = String(a), sb = String(b), col = ['CENTENAS', 'DECENAS', 'UNIDADES'], h = '<table class="md-cmp"><tr><th></th>' + col.map(function (c, i) { return '<th class="' + (i === k ? 'on' : '') + '">' + c + '</th>'; }).join('') + '</tr>';
    [[sa, 'A'], [sb, 'B']].forEach(function (r) { h += '<tr><td><b>' + r[0] + '</b></td>' + r[0].split('').map(function (d, i) { var cls = i === k ? (gana === r[1] ? 'gana' : gana === '=' ? 'emp' : 'on') : i < k ? 'emp' : ''; return '<td class="' + cls + '">' + d + '</td>'; }).join('') + '</tr>'; });
    return h + '</table>'; }
  function decide(a, b) { var sa = String(a), sb = String(b), P = []; for (var i = 0; i < 3; i++) { if (sa[i] === sb[i]) { P.push([i, '=']); continue; } P.push([i, sa[i] > sb[i] ? 'A' : 'B']); break; } return P; }
  M.comparar_cifras = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.pares || CPARES;
    escena(el, sel('q', 'Comparamos', L.map(function (x, i) { return [i, x[0] + ' Y ' + x[1]]; }), 0), function (o) { var pr = L[+(o.q || 0)] || L[0], a = pr[0], b = pr[1], D = decide(a, b), col = ['CENTENAS', 'DECENAS', 'UNIDADES'], P = [{ vis: tabCmp(a, b, -1), txt: 'PARA COMPARAR ' + a + ' Y ' + b + ' LOS PONEMOS UNO ABAJO DEL OTRO, CADA CIFRA EN SU COLUMNA.' }];
      D.forEach(function (d) { var x = String(a)[d[0]], y = String(b)[d[0]]; P.push({ vis: tabCmp(a, b, d[0], d[1]), txt: 'MIRAMOS LAS <b>' + col[d[0]] + '</b>: ' + x + ' Y ' + y + '. ' + (d[1] === '=' ? 'EMPATAN: SEGUIMOS CON LA COLUMNA DE AL LADO.' : (d[1] === 'A' ? x : y) + ' ES MÁS: YA SABEMOS CUÁL ES MAYOR.') }); });
      var may = a > b ? a : b, men = a > b ? b : a; P.push({ vis: tabCmp(a, b, D[D.length - 1][0], D[D.length - 1][1]) + card('<b>' + may + ' > ' + men + '</b> · ' + men + ' < ' + may), txt: '<b>' + may + '</b> ES MAYOR QUE ' + men + '. EL SIGNO > SE ABRE HACIA EL NÚMERO MAYOR.' });
      return P; });
  } };
  M.comparar_cifras_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var a = R(100, 999), b = Math.random() < 0.6 ? Math.floor(a / 100) * 100 + R(0, 99) : R(100, 999); while (b === a) b = R(100, 999); var s = a > b ? '>' : '<';
      return { cons: '¿QUÉ SIGNO VA? <b>' + a + ' ___ ' + b + '</b>', html: tabCmp(a, b, -1), ops: [a + ' > ' + b, a + ' < ' + b], ok: a + ' ' + s + ' ' + b, ayuda: 'COMPARÁ COLUMNA POR COLUMNA: PRIMERO CENTENAS, SI EMPATAN DECENAS Y SI EMPATAN UNIDADES. EL SIGNO SE ABRE HACIA EL MAYOR.', bien: '¡MUY BIEN! ' + Math.max(a, b) + ' ES MAYOR.' }; });
  } };

  // ============ DESARMAR Y ARMAR NÚMEROS (Matemática 2, misión 5): cada cifra vale según su lugar ============
  var LUGC = ['CENTENAS', 'DECENAS', 'UNIDADES'], VLUG = [100, 10, 1];
  function cduCajas(n, k) { var s = String(n); return '<div class="md-cdu">' + s.split('').map(function (d, i) { return '<span class="' + (i === k ? 'on' : k != null && i < k ? 'ya' : '') + '"><small>' + LUGC[i] + '</small><b>' + d + '</b>' + (k != null && i <= k ? '<i>= ' + (+d * VLUG[i]) + '</i>' : '') + '</span>'; }).join('') + '</div>'; }
  function partes(n) { return String(n).split('').map(function (d, i) { return +d * VLUG[i]; }).filter(function (v) { return v > 0; }); }
  M.desarmar = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.nums || [583, 247, 916, 604, 370];
    escena(el, sel('n', 'Número', L.map(function (x) { return [x, String(x)]; }), L[0]), function (o) { var n = +(o.n || L[0]), s = String(n), P = [{ vis: cduCajas(n), txt: 'VAMOS A <b>DESARMAR</b> EL ' + n + ': ESCRIBIRLO COMO SUMA DE LO QUE VALE CADA CIFRA.' }];
      s.split('').forEach(function (d, i) { P.push({ vis: cduCajas(n, i), txt: 'EL ' + d + ' ESTÁ EN LAS <b>' + LUGC[i] + '</b>: VALE <b>' + (+d * VLUG[i]) + '</b>.' + (d === '0' ? ' ESA PARTE NO SE SUMA.' : '') }); });
      P.push({ vis: cduCajas(n, 2) + card('<b>' + n + ' = ' + partes(n).join(' + ') + '</b>'), txt: 'ASÍ QUEDA: ' + n + ' = ' + partes(n).join(' + ') + '.' });
      return P; });
  } };
  M.desarmar_x = { tipo: 'ejercicio', render: function (el, p, api) {
    respuesta(el, api, function () { var c = R(1, 9), d = p.cero && Math.random() < .4 ? 0 : R(0, 9), u = R(0, 9), n = c * 100 + d * 10 + u;
      return { cons: 'DESARMÁ EL <b>' + n + '</b>: ¿CUÁNTO VALE CADA PARTE?', html: cduCajas(n), campos: [{ lab: 'CENTENAS:', v: c * 100 }, { lab: 'DECENAS:', v: d * 10 }, { lab: 'UNIDADES:', v: u }], ayuda: 'MULTIPLICÁ CADA CIFRA POR LO QUE VALE SU LUGAR: CENTENAS ×100, DECENAS ×10.', bien: '¡MUY BIEN! ' + n + ' = ' + (c * 100) + ' + ' + (d * 10) + ' + ' + u + '.' }; });
  } };

  function armarD(pz, k, n) { return '<div class="md-armar">' + pz.map(function (v, i) { return '<span class="' + (k != null && i <= k ? 'ya' : '') + '">' + v + '</span>'; }).join('<em>+</em>') + '</div>' + (n != null ? cduCajas(n) : ''); }
  M.armar_num = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.sumas || [[500, 20, 7], [8, 300, 40], [600, 9], [70, 400]];
    escena(el, sel('s', 'Suma', L.map(function (x, i) { return [i, x.join(' + ')]; }), 0), function (o) { var pz = L[+(o.s || 0)] || L[0], n = pz.reduce(function (a, b) { return a + b; }, 0), P = [{ vis: armarD(pz), txt: 'TENEMOS LAS PARTES ' + pz.join(' + ') + '. VAMOS A <b>ARMAR</b> EL NÚMERO.' }];
      var ord = pz.slice().sort(function (a, b) { return b - a; });
      ord.forEach(function (v, i) { var lug = v >= 100 ? 0 : v >= 10 ? 1 : 2; P.push({ vis: armarD(ord, i), txt: 'EL ' + v + ' VA EN LAS <b>' + LUGC[lug] + '</b>: ESCRIBIMOS UN ' + String(v)[0] + ' EN ESE LUGAR.' }); });
      var s = String(n); P.push({ vis: armarD(ord, ord.length - 1, n) + card('<b>' + pz.join(' + ') + ' = ' + n + '</b>'), txt: (s.indexOf('0') > 0 ? 'EN EL LUGAR VACÍO PONEMOS UN <b>0</b>. ' : '') + 'EL NÚMERO ES <b>' + n + '</b>.' });
      return P; });
  } };
  M.armar_num_x = { tipo: 'ejercicio', render: function (el, p, api) {
    respuesta(el, api, function () { var c = R(1, 9), d = Math.random() < .35 ? 0 : R(1, 9), u = Math.random() < .2 ? 0 : R(1, 9), pz = mezclar([c * 100, d * 10, u].filter(function (v) { return v > 0; })), n = c * 100 + d * 10 + u;
      return { cons: '¿QUÉ NÚMERO SE ARMA CON <b>' + pz.join(' + ') + '</b>?', html: armarD(pz), campos: [{ v: n }], ayuda: 'UBICÁ CADA PARTE EN SU LUGAR: LOS CIENES EN LAS CENTENAS, LOS DIECES EN LAS DECENAS. SI FALTA UNA PARTE, VA UN 0.', bien: '¡MUY BIEN! ES ' + n + '.' }; });
  } };

  // ============ DINERO HASTA 1.000 (Matemática 2, misión 6): formar montos, vuelto con saltos, vidriera y ticket ============
  var BILLV = [500, 200, 100, 50, 20, 10];
  function billD(v, on) { return '<span class="md-bill' + (v < 50 ? ' mon' : '') + (on ? ' on' : '') + '">$' + v + '</span>'; }
  function billes(L, k) { return '<div class="md-bills">' + L.map(function (v, i) { return billD(v, k != null && i < k); }).join('') + '</div>'; }
  function partirMonto(n) { var L = []; BILLV.forEach(function (b) { while (n >= b) { L.push(b); n -= b; } }); return L; }
  M.formar_monto = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.montos || [640, 380, 970, 450];
    escena(el, sel('m', 'Monto', L.map(function (x) { return [x, '$' + x]; }), L[0]), function (o) { var n = +(o.m || L[0]), B = partirMonto(n), P = [{ vis: card('<b>FORMAR $' + n + '</b>'), txt: 'QUEREMOS JUNTAR <b>$' + n + '</b> CON BILLETES.' }], t = 0;
      B.forEach(function (b, i) { t += b; P.push({ vis: billes(B.slice(0, i + 1), i + 1) + card('LLEVAMOS <b>$' + t + '</b>'), txt: (i === 0 ? 'EMPEZAMOS POR EL BILLETE <b>MÁS GRANDE</b> QUE ENTRA: $' + b + '.' : 'SUMAMOS $' + b + ': LLEVAMOS <b>' + t + '</b>.') }); });
      P.push({ vis: billes(B, B.length) + card('<b>' + B.map(function (b) { return '$' + b; }).join(' + ') + ' = $' + n + '</b>'), txt: '¡LLEGAMOS A <b>$' + n + '</b>!' });
      return P; });
  } };
  M.formar_monto_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var n = 10 * R(12, 98), ok = partirMonto(n), mal1 = partirMonto(n + pick([100, 50, -50].filter(function (d) { return n + d > 50; }))), mal2 = partirMonto(n + pick([10, 20, 200, -10]));
      var ops = [ok, mal1, mal2].map(function (x) { return x.map(function (b) { return '$' + b; }).join(' + '); });
      if (ops[1] === ops[2] || ops[0] === ops[1] || ops[0] === ops[2]) ops = [ops[0], partirMonto(n + 100).map(function (b) { return '$' + b; }).join(' + '), partirMonto(Math.max(60, n - 100)).map(function (b) { return '$' + b; }).join(' + ')];
      return { cons: '¿CON QUÉ BILLETES FORMÁS <b>$' + n + '</b>?', html: card('<b>$' + n + '</b>'), ops: mezclar(ops), ok: ops[0], ayuda: 'SUMÁ CADA GRUPO EMPEZANDO POR EL BILLETE MÁS GRANDE.', bien: '¡MUY BIEN! ' + ops[0] + ' = $' + n + '.' }; });
  } };

  function saltosD(a, b, hechos) { var pts = [a], x = a; while (x < b) { var st = x % 100 ? (x % 50 === 0 ? 50 : 10) : 100; if (x + st > b) st = 10; x += st; pts.push(x); }
    var W = 560, sx = function (v) { return 30 + (v - a) / (b - a) * (W - 60); }, h = hechos == null ? 0 : Math.min(hechos, pts.length - 1), s = '<svg viewBox="0 0 ' + W + ' 120" class="md-svg"><line x1="20" y1="90" x2="' + (W - 20) + '" y2="90" stroke="#37474F" stroke-width="3"/>';
    pts.forEach(function (v, i) { s += '<line x1="' + sx(v) + '" y1="82" x2="' + sx(v) + '" y2="98" stroke="#37474F" stroke-width="3"/><text x="' + sx(v) + '" y="116" text-anchor="middle" font-size="15" font-weight="900" fill="' + (i === 0 ? '#C62828' : i === pts.length - 1 ? '#087E83' : '#37474F') + '">' + v + '</text>'; if (i > 0 && i <= h) { var m = (sx(pts[i - 1]) + sx(v)) / 2; s += '<path d="M' + sx(pts[i - 1]) + ' 82 Q' + m + ' 30 ' + sx(v) + ' 82" fill="none" stroke="#FB8C00" stroke-width="3"/><text x="' + m + '" y="44" text-anchor="middle" font-size="14" font-weight="900" fill="#E65100">+' + (v - pts[i - 1]) + '</text>'; } });
    return { svg: s + '</svg>', pts: pts }; }
  M.vuelto_saltos = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.casos || [[70, 100], [140, 200], [350, 500], [260, 500]];
    escena(el, sel('c', 'Compra', L.map(function (x, i) { return [i, 'CUESTA $' + x[0] + ', PAGO $' + x[1]]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], a = c[0], b = c[1], D = saltosD(a, b), P = [{ vis: D.svg.replace(/<path[^>]*>|<text[^>]*>\+\d+<\/text>/g, '') + card('CUESTA <b>$' + a + '</b> · PAGO CON <b>$' + b + '</b>'), txt: 'PAGAMOS CON MÁS DE LO QUE CUESTA: NOS TIENEN QUE <b>DEVOLVER</b>.' }];
      for (var i = 1; i < D.pts.length; i++) P.push({ vis: saltosD(a, b, i).svg, txt: 'SALTAMOS <b>+' + (D.pts[i] - D.pts[i - 1]) + '</b> Y LLEGAMOS A ' + D.pts[i] + '.' });
      var tot = D.pts.slice(1).map(function (v, i) { return v - D.pts[i]; });
      P.push({ vis: saltosD(a, b, D.pts.length).svg + card((tot.length > 1 ? tot.join(' + ') + ' = ' + (b - a) + ' · ' : '') + '<b>NOS DEVUELVEN $' + (b - a) + '</b>'), txt: 'JUNTAMOS LOS SALTOS: <b>$' + (b - a) + '</b>.' });
      return P; });
  } };

  var VIDR = [['🎈', 'GLOBO'], ['⚽', 'PELOTA'], ['🧃', 'JUGO'], ['🧸', 'OSITO'], ['📒', 'CUADERNO'], ['🖍️', 'CRAYONES']];
  function vidD(it, k) { return '<div class="md-vidr">' + it.map(function (x, i) { return '<span class="' + (k != null && i < k ? 'ya' : '') + '"><em>' + x[0] + '</em><small>' + x[1] + '</small><b>$' + x[2] + '</b></span>'; }).join('') + '</div>'; }
  M.vidriera = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var SETS = p.precios || [[480, 840, 450, 805], [630, 360, 603, 290], [915, 195, 519, 591]];
    escena(el, sel('s', 'Vidriera', SETS.map(function (x, i) { return [i, 'VIDRIERA ' + (i + 1)]; }), 0), function (o) { var pr = SETS[+(o.s || 0)] || SETS[0], it = pr.map(function (v, i) { return [VIDR[i][0], VIDR[i][1], v]; }), ord = it.slice().sort(function (a, b) { return a[2] - b[2]; }), P = [{ vis: vidD(it), txt: 'VAMOS A ORDENAR LOS PRECIOS DEL <b>MÁS BARATO</b> AL <b>MÁS CARO</b>.' }];
      ord.forEach(function (x, i) { P.push({ vis: vidD(ord.slice(0, i + 1), i + 1), txt: i === 0 ? 'EL MÁS BARATO TIENE MENOS CENTENAS: <b>' + x[1] + ', $' + x[2] + '</b>.' : (String(x[2])[0] === String(ord[i - 1][2])[0] ? 'MISMAS CENTENAS: MIRAMOS LAS DECENAS. ' : '') + 'SIGUE <b>' + x[1] + ', $' + x[2] + '</b>.' }); });
      P.push({ vis: vidD(ord, ord.length) + card('MÁS CARO: <b>' + ord[3][1] + '</b>'), txt: 'EL ÚLTIMO ES EL <b>MÁS CARO</b>.' });
      return P; });
  } };

  function ticketD(a, b, l) { return '<div class="md-ticket"><p>🧾 TICKET</p><div><span>🧃 JUGO</span><b>$' + a + '</b></div><div><span>📒 CUADERNO</span><b>$' + b + '</b></div>' + (l || []).map(function (x) { return '<div class="tl"><span>' + x[0] + '</span><b>' + x[1] + '</b></div>'; }).join('') + '</div>'; }
  M.ticket = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.casos || [[230, 340, 600], [150, 420, 500], [380, 510, 1000]];
    escena(el, sel('c', 'Compra', L.map(function (x, i) { return [i, '$' + x[0] + ' Y $' + x[1] + ', TENGO $' + x[2]]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], a = c[0], b = c[1], t = c[2], ca = a - a % 100 + (b - b % 100), r = a + b, l1 = ['CENTENAS: ' + (a - a % 100) + ' + ' + (b - b % 100), ca], l2 = ['LO QUE QUEDA: ' + (a % 100) + ' + ' + (b % 100), a % 100 + b % 100], l3 = ['TOTAL', '$' + r];
      return [{ vis: ticketD(a, b), txt: 'COMPRAMOS DOS COSAS. TENEMOS <b>$' + t + '</b>.' },
        { vis: ticketD(a, b, [l1]), txt: 'PRIMERO SUMAMOS LAS <b>CENTENAS</b>: ' + ca + '.' },
        { vis: ticketD(a, b, [l1, l2]), txt: 'DESPUÉS LO QUE QUEDA: ' + (a % 100) + ' + ' + (b % 100) + ' = ' + (a % 100 + b % 100) + '.' },
        { vis: ticketD(a, b, [l1, l2, l3]), txt: 'JUNTAMOS: CUESTA <b>$' + r + '</b> EN TOTAL.' },
        { vis: ticketD(a, b, [l3]) + card(r <= t ? '✅ ALCANZA · SOBRAN <b>$' + (t - r) + '</b>' : '❌ NO ALCANZA · FALTAN <b>$' + (r - t) + '</b>'), txt: r <= t ? 'TENEMOS $' + t + ': ¡<b>ALCANZA</b>!' : 'TENEMOS $' + t + ': <b>NO ALCANZA</b>.' }]; });
  } };
  M.ticket_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var a = 10 * R(11, 45), b = 10 * R(11, 45), t = pick([500, 600, 700, 800]), r = a + b;
      return { cons: 'TENÉS <b>$' + t + '</b>. ¿TE ALCANZA PARA LAS DOS COSAS?', html: ticketD(a, b), ops: ['SÍ, ALCANZA', 'NO ALCANZA'], ok: r <= t ? 'SÍ, ALCANZA' : 'NO ALCANZA', ayuda: 'SUMÁ LOS DOS PRECIOS: PRIMERO LAS CENTENAS Y DESPUÉS LO QUE QUEDA.', bien: '¡MUY BIEN! CUESTAN $' + r + (r <= t ? ' Y TENÉS $' + t + '.' : ': ES MÁS QUE $' + t + '.') }; });
  } };

  // ============ CÁLCULO MENTAL DE SUMAS (Matemática 2, misión 7): cajas, parejas del 100, saltos, columnas y dobles ============
  function piezas(n, esc, cls) { var h = ''; for (var i = 0; i < n; i++) h += '<span class="md-pz ' + (esc === 100 ? 'c' : 'd') + ' ' + (cls || '') + '">' + esc + '</span>'; return h; }
  M.cajas_suma = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var esc = p.esc || 100, L = p.cuentas || (esc === 100 ? [[2, 5], [6, 3], [1, 7], [4, 2]] : [[5, 2], [3, 6], [2, 4]]), nom = esc === 100 ? 'CAJAS' : 'PAQUETES';
    escena(el, sel('c', 'Cuenta', L.map(function (x, i) { return [i, x[0] * esc + ' + ' + x[1] * esc]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], a = c[0], b = c[1];
      return [{ vis: card('<b>' + a * esc + ' + ' + b * esc + ' = ?</b>'), txt: 'VAMOS A SUMAR <b>' + a * esc + ' + ' + b * esc + '</b> SIN CUENTA ESCRITA.' },
        { vis: '<div class="md-pzs">' + piezas(a, esc) + '</div>', txt: a * esc + ' SON <b>' + a + ' ' + nom + '</b> DE ' + esc + '.' },
        { vis: '<div class="md-pzs">' + piezas(a, esc) + '<em>+</em>' + piezas(b, esc, 'n') + '</div>', txt: 'LLEGAN <b>' + b + ' ' + nom + '</b> MÁS: ' + b * esc + '.' },
        { vis: '<div class="md-pzs">' + piezas(a, esc) + '<em>+</em>' + piezas(b, esc, 'n') + '</div>' + card(a + ' + ' + b + ' = ' + (a + b)), txt: 'PENSAMOS LA CUENTA CHICA: <b>' + a + ' + ' + b + ' = ' + (a + b) + '</b> ' + nom + '.' },
        { vis: '<div class="md-pzs">' + piezas(a + b, esc) + '</div>' + card('<b>' + a * esc + ' + ' + b * esc + ' = ' + (a + b) * esc + '</b>'), txt: 'SON ' + (a + b) + ' ' + nom + ' DE ' + esc + ': <b>' + (a + b) * esc + '</b>.' }]; });
  } };
  M.cajas_suma_x = { tipo: 'ejercicio', render: function (el, p, api) {
    respuesta(el, api, function () { var esc = p.esc || pick([10, 100]), a = R(1, 6), b = R(1, 9 - a);
      return { cons: '¿CUÁNTO ES <b>' + a * esc + ' + ' + b * esc + '</b>?', html: '<div class="md-pzs">' + piezas(a, esc) + '<em>+</em>' + piezas(b, esc, 'n') + '</div>', campos: [{ v: (a + b) * esc }], ayuda: 'CONTÁ ' + (esc === 100 ? 'CAJAS' : 'PAQUETES') + ': ' + a + ' + ' + b + ' = ' + (a + b) + '.', bien: '¡MUY BIEN! ' + (a + b) + ' ' + (esc === 100 ? 'CAJAS' : 'PAQUETES') + ': ' + (a + b) * esc + '.' }; });
  } };

  function tira100(a, falta) { var h = '<div class="md-tira">'; for (var i = 0; i < 10; i++) h += '<span class="' + (i < a / 10 ? 'a' : falta ? 'f' : '') + '">' + (i < a / 10 ? '' : falta ? '10' : '') + '</span>'; return h + '</div>'; }
  M.pareja100 = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.nums || [20, 50, 10];
    escena(el, sel('n', 'Número', L.map(function (x) { return [x, String(x)]; }), L[0]), function (o) { var a = +(o.n || L[0]), f = 100 - a;
      if (p.resta) return [{ vis: tira100(a) + card('<b>100 − ' + a + ' = ?</b>'), txt: 'LA TIRA ES 100. LE SACAMOS <b>' + a + '</b> (LOS AZULES).' }, { vis: tira100(a) + card(a + ' + ? = 100'), txt: 'USAMOS LA PAREJA DEL 100: ¿QUÉ LE FALTA AL ' + a + '?' }, { vis: tira100(a, true), txt: 'QUEDAN <b>' + f / 10 + ' PAQUETES</b> DE 10.' }, { vis: tira100(a, true) + card(a + ' + ' + f + ' = 100 → <b>100 − ' + a + ' = ' + f + '</b>'), txt: 'COMO ' + a + ' + ' + f + ' = 100, ENTONCES <b>100 − ' + a + ' = ' + f + '</b>.' }];
      return [{ vis: tira100(a) + card('<b>' + a + ' + ? = 100</b>'), txt: 'LA TIRA TIENE 10 PAQUETES DE 10. PINTAMOS <b>' + a + '</b>.' },
        { vis: tira100(a) + card(a / 10 + ' + ? = 10'), txt: 'PENSAMOS LA PAREJA DEL 10: <b>' + a / 10 + ' + ' + f / 10 + ' = 10</b>.' },
        { vis: tira100(a, true), txt: 'FALTAN <b>' + f / 10 + ' PAQUETES</b> DE 10.' },
        { vis: tira100(a, true) + card('<b>' + a + ' + ' + f + ' = 100</b>'), txt: 'A ' + a + ' LE FALTAN <b>' + f + '</b> PARA LLEGAR A 100.' }]; });
  } };
  M.pareja100_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var a = 10 * R(1, 9), f = 100 - a, ops = [f, a, f === 10 ? 20 : f - 10, f + 10 > 90 ? 5 : f + 10].map(String).filter(function (x, i, A) { return A.indexOf(x) === i; }).slice(0, 3);
      return { cons: p.resta ? '¿CUÁNTO ES <b>100 − ' + a + '</b>?' : '¿QUÉ NÚMERO FORMA PAREJA CON <b>' + a + '</b> PARA LLEGAR A 100?', html: tira100(a), ops: mezclar(ops), ok: String(f), ayuda: p.resta ? 'PENSÁ: ' + a + ' + ? = 100.' : 'PENSÁ LA PAREJA DEL 10: ' + a / 10 + ' + ? = 10.', bien: '¡MUY BIEN! ' + (p.resta ? '100 − ' + a + ' = ' + f + '.' : a + ' + ' + f + ' = 100.') }; });
  } };

  function faltaD(a, h) { var nx = Math.ceil(a / 10) * 10, pts = nx === a ? [a, 100] : [a, nx, 100], W = 560, sx = function (v) { return 40 + (v - a) / (100 - a) * (W - 80); }, s = '<svg viewBox="0 0 ' + W + ' 120" class="md-svg"><line x1="25" y1="90" x2="' + (W - 25) + '" y2="90" stroke="#37474F" stroke-width="3"/>';
    pts.forEach(function (v, i) { s += '<line x1="' + sx(v) + '" y1="82" x2="' + sx(v) + '" y2="98" stroke="#37474F" stroke-width="3"/><text x="' + sx(v) + '" y="116" text-anchor="middle" font-size="16" font-weight="900" fill="' + (i === 0 ? '#C62828' : v === 100 ? '#087E83' : '#37474F') + '">' + v + '</text>'; if (i > 0 && i <= h) { var m = (sx(pts[i - 1]) + sx(v)) / 2; s += '<path d="M' + sx(pts[i - 1]) + ' 82 Q' + m + ' 26 ' + sx(v) + ' 82" fill="none" stroke="#FB8C00" stroke-width="3"/><text x="' + m + '" y="42" text-anchor="middle" font-size="15" font-weight="900" fill="#E65100">+' + (v - pts[i - 1]) + '</text>'; } });
    return { svg: s + '</svg>', pts: pts }; }
  M.falta_recta = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.nums || [35, 62, 48, 74];
    escena(el, sel('n', 'Desde', L.map(function (x) { return [x, String(x)]; }), L[0]), function (o) { var a = +(o.n || L[0]), D = faltaD(a, 0), P = [{ vis: D.svg + (p.resta ? card('<b>100 − ' + a + ' = ?</b>') : ''), txt: p.resta ? 'PARA RESTAR <b>100 − ' + a + '</b> CONTAMOS PARA ADELANTE DESDE EL ' + a + ' HASTA EL 100.' : '¿CUÁNTO LE FALTA AL <b>' + a + '</b> PARA LLEGAR A 100?' }];
      for (var i = 1; i < D.pts.length; i++) P.push({ vis: faltaD(a, i).svg, txt: (D.pts[i] === 100 ? 'DESDE ' + D.pts[i - 1] + ' SALTAMOS HASTA EL 100: <b>+' : 'PRIMERO SALTAMOS AL REDONDO: <b>+') + (D.pts[i] - D.pts[i - 1]) + '</b>.' });
      var J = D.pts.slice(1).map(function (v, i) { return v - D.pts[i]; });
      P.push({ vis: faltaD(a, 9).svg + card((J.length > 1 ? J.join(' + ') + ' = ' + (100 - a) + (p.resta ? ' · ' : ' → ') : '') + (p.resta ? '<b>100 − ' + a + ' = ' + (100 - a) + '</b>' : '<b>LE FALTAN ' + (100 - a) + '</b>')), txt: 'JUNTAMOS LOS SALTOS: ' + a + ' + ' + (100 - a) + ' = 100' + (p.resta ? ', ENTONCES 100 − ' + a + ' = <b>' + (100 - a) + '</b>.' : '.') });
      return P; });
  } };

  function cduSuma(a, b, k, res, du) { var A = String(a).padStart(3, ' '), B = String(b).padStart(3, ' '), r = res ? a - b : a + b, Rr = String(r).padStart(3, ' '), col = ['C', 'D', 'U'];
    var h = '<table class="md-cdus"><tr>' + col.map(function (c, i) { return '<th class="' + (k === i ? 'on' : '') + '">' + c + '</th>'; }).join('') + '<th></th></tr>';
    h += '<tr>' + A.split('').map(function (d, i) { return '<td class="' + (k === i ? 'on' : '') + '">' + d + '</td>'; }).join('') + '<td></td></tr>';
    h += '<tr>' + B.split('').map(function (d, i) { return '<td class="' + (k === i ? 'on' : '') + '">' + d + '</td>'; }).join('') + '<td>' + (res ? '−' : '+') + '</td></tr>';
    h += '<tr class="t">' + Rr.split('').map(function (d, i) { return '<td class="' + (k === i ? 'on' : '') + '">' + (k != null && (du ? i >= k : i <= k) ? d : '') + '</td>'; }).join('') + '<td></td></tr></table>'; return h; }
  M.suma_cdu = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.cuentas || (p.op === 'resta' ? [[387, 54], [469, 26], [758, 43], [295, 81]] : [[216, 43], [325, 64], [421, 35], [506, 72]]);
    escena(el, sel('c', 'Cuenta', L.map(function (x, i) { return [i, x[0] + (p.op === 'resta' ? ' − ' : ' + ') + x[1]]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], a = c[0], b = c[1], rs = p.op === 'resta', sg = rs ? ' − ' : ' + ', N = ['CENTENAS', 'DECENAS', 'UNIDADES'], V = [100, 10, 1], P = [{ vis: cduSuma(a, b, null, rs), txt: 'PONEMOS CADA CIFRA EN SU COLUMNA: <b>C</b>ENTENAS, <b>D</b>ECENAS Y <b>U</b>NIDADES.' }];
      (p.u ? [2, 1, 0] : [0, 1, 2]).forEach(function (i) { var x = Math.floor(a / V[i]) % 10 * V[i], y = Math.floor(b / V[i]) % 10 * V[i]; P.push({ vis: cduSuma(a, b, i, rs, p.u), txt: 'LAS <b>' + N[i] + '</b>: ' + (y ? x + sg + y + ' = ' + (rs ? x - y : x + y) : 'QUEDA ' + x) + '.' }); });
      P.push({ vis: cduSuma(a, b, p.u ? 0 : 2, rs, p.u) + card('<b>' + a + sg + b + ' = ' + (rs ? a - b : a + b) + '</b>'), txt: 'JUNTAMOS LAS PARTES: <b>' + (rs ? a - b : a + b) + '</b>.' });
      return P; });
  } };
  M.suma_cdu_x = { tipo: 'ejercicio', render: function (el, p, api) {
    respuesta(el, api, function () { var rs = p.op === 'resta', c = R(1, 7), d = rs ? R(3, 9) : R(0, 6), u = rs ? R(2, 9) : R(0, 6), b = rs ? R(1, d) * 10 + R(0, u) : R(1, 9 - d) * 10 + R(0, 9 - u), a = c * 100 + d * 10 + u, r = rs ? a - b : a + b;
      return { cons: (rs ? 'RESTÁ' : 'SUMÁ') + ' DESARMANDO: <b>' + a + (rs ? ' − ' : ' + ') + b + '</b>', html: cduSuma(a, b, null, rs), campos: [{ lab: 'CENTENAS:', v: c * 100 }, { lab: 'DECENAS:', v: Math.floor(r / 10) % 10 * 10 }, { lab: 'UNIDADES:', v: r % 10 }, { lab: 'TOTAL:', v: r }], ayuda: (rs ? 'RESTÁ' : 'SUMÁ') + ' CADA COLUMNA POR SEPARADO Y DESPUÉS JUNTÁ LAS PARTES.', bien: '¡MUY BIEN! ' + a + (rs ? ' − ' : ' + ') + b + ' = ' + r + '.' }; });
  } };

  M.dobles = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.nums || [4, 40, 400, 35, 150];
    escena(el, sel('n', 'Número', L.map(function (x) { return [x, String(x)]; }), L[0]), function (o) { var n = +(o.n || L[0]), ch = n % 100 === 0 ? n / 100 : n % 10 === 0 ? n / 10 : n, esc = n / ch;
      var P = [{ vis: card('<b>EL DOBLE DE ' + n + '</b>'), txt: 'EL <b>DOBLE</b> ES SUMAR UN NÚMERO CON ÉL MISMO.' },
        { vis: '<div class="md-dob"><span>' + n + '</span><i>🪞</i><span>' + n + '</span></div>', txt: 'COMO EN UN ESPEJO: <b>' + n + ' + ' + n + '</b>.' }];
      if (esc > 1) P.push({ vis: '<div class="md-dob"><span>' + n + '</span><i>🪞</i><span>' + n + '</span></div>' + card(ch + ' + ' + ch + ' = ' + 2 * ch), txt: 'PENSAMOS LA CUENTA CHICA: ' + ch + ' + ' + ch + ' = ' + 2 * ch + '.' });
      P.push({ vis: '<div class="md-dob"><span>' + n + '</span><i>🪞</i><span>' + n + '</span></div>' + card('<b>' + n + ' + ' + n + ' = ' + 2 * n + '</b>'), txt: 'EL DOBLE DE ' + n + ' ES <b>' + 2 * n + '</b>.' });
      return P; });
  } };
  M.dobles_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var n = pick([R(1, 5), 10 * R(1, 5), 100 * R(1, 4), pick([15, 25, 35, 45, 150, 250])]), r = 2 * n, ops = [r, r + (n >= 100 ? 100 : 10), n + 2, r - (n >= 100 ? 100 : n >= 10 ? 10 : 1)].map(String).filter(function (x, i, A) { return A.indexOf(x) === i && +x > 0; }).slice(0, 3);
      return { cons: '¿CUÁNTO ES EL DOBLE DE <b>' + n + '</b>?', html: '<div class="md-dob"><span>' + n + '</span><i>🪞</i><span>?</span></div>', ops: mezclar(ops), ok: String(r), ayuda: 'SUMÁ ' + n + ' + ' + n + '.', bien: '¡MUY BIEN! ' + n + ' + ' + n + ' = ' + r + '.' }; });
  } };

  // ============ CÁLCULO MENTAL DE RESTAS (Matemática 2, misión 8): sacar cajas y contar para adelante ============
  function piezasR(n, k, esc) { var h = ''; for (var i = 0; i < n; i++) h += '<span class="md-pz ' + (esc === 100 ? 'c' : 'd') + (i >= n - k ? ' x' : '') + '">' + esc + '</span>'; return h; }
  M.cajas_resta = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var esc = p.esc || 100, L = p.cuentas || (esc === 100 ? [[7, 3], [9, 5], [4, 1], [8, 6]] : [[8, 2], [6, 5], [9, 3]]), nom = esc === 100 ? 'CAJAS' : 'PAQUETES';
    escena(el, sel('c', 'Cuenta', L.map(function (x, i) { return [i, x[0] * esc + ' − ' + x[1] * esc]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], a = c[0], b = c[1];
      return [{ vis: card('<b>' + a * esc + ' − ' + b * esc + ' = ?</b>'), txt: 'VAMOS A RESTAR <b>' + a * esc + ' − ' + b * esc + '</b> EN LA CABEZA.' },
        { vis: '<div class="md-pzs">' + piezasR(a, 0, esc) + '</div>', txt: 'TENEMOS <b>' + a + ' ' + nom + '</b> DE ' + esc + '.' },
        { vis: '<div class="md-pzs">' + piezasR(a, b, esc) + '</div>', txt: 'SACAMOS <b>' + b + ' ' + nom + '</b>: ' + b * esc + '.' },
        { vis: '<div class="md-pzs">' + piezasR(a, b, esc) + '</div>' + card(a + ' − ' + b + ' = ' + (a - b)), txt: 'LA CUENTA CHICA: <b>' + a + ' − ' + b + ' = ' + (a - b) + '</b> ' + nom + '.' },
        { vis: '<div class="md-pzs">' + piezasR(a - b, 0, esc) + '</div>' + card('<b>' + a * esc + ' − ' + b * esc + ' = ' + (a - b) * esc + '</b>'), txt: 'QUEDAN ' + (a - b) + ' ' + nom + ' DE ' + esc + ': <b>' + (a - b) * esc + '</b>.' }]; });
  } };
  M.cajas_resta_x = { tipo: 'ejercicio', render: function (el, p, api) {
    respuesta(el, api, function () { var esc = p.esc || pick([10, 100]), a = R(3, 9), b = R(1, a - 1);
      return { cons: '¿CUÁNTO ES <b>' + a * esc + ' − ' + b * esc + '</b>?', html: '<div class="md-pzs">' + piezasR(a, b, esc) + '</div>', campos: [{ v: (a - b) * esc }], ayuda: 'CONTÁ LAS ' + (esc === 100 ? 'CAJAS' : 'PAQUETES') + ' QUE QUEDAN: ' + a + ' − ' + b + '.', bien: '¡MUY BIEN! QUEDAN ' + (a - b) * esc + '.' }; });
  } };
  M.contar_adelante_x = { tipo: 'ejercicio', render: function (el, p, api) {
    respuesta(el, api, function () { var esc = p.esc || pick([10, 100]), b = R(1, 7), a = R(b + 1, Math.min(9, b + 4)), L = []; for (var i = b; i <= a; i++) L.push(i * esc);
      return { cons: 'CONTÁ PARA ADELANTE: <b>' + a * esc + ' − ' + b * esc + '</b>', html: '<div class="md-adel">' + L.map(function (x, k) { return '<span class="' + (k ? '' : 'on') + '">' + x + '</span>'; }).join('<i>→</i>') + '</div>', campos: [{ v: (a - b) * esc }], ayuda: 'CONTÁ LOS SALTOS DE ' + esc + ' DESDE ' + b * esc + ' HASTA ' + a * esc + '.', bien: '¡MUY BIEN! SON ' + (a - b) + ' SALTOS DE ' + esc + ': ' + (a - b) * esc + '.' }; });
  } };

  // ============ SUMAS EN COLUMNAS (Matemática 2, misión 9): encolumnar, canje de 10 sueltos y estimar ============
  function colT(a, b, mal, k, res, sg0) { var w = 3, A = String(a), B = String(b), r = res != null ? String(res) : '', pad = function (s) { return mal ? (s + '   ').slice(0, w) : ('   ' + s).slice(-w); };
    var fila = function (s, sg) { return '<tr>' + pad(s).split('').map(function (d, i) { return '<td class="' + (k === i ? 'on' : '') + '">' + d.replace(' ', '&nbsp;') + '</td>'; }).join('') + '<td>' + (sg || '') + '</td></tr>'; };
    return '<table class="md-cdus"><tr><th>C</th><th>D</th><th>U</th><th></th></tr>' + fila(A) + fila(B, sg0 || '+') + '<tr class="t">' + ('   ' + r).slice(-w).split('').map(function (d, i) { return '<td class="' + (k === i ? 'on' : '') + '">' + d.replace(' ', '&nbsp;') + '</td>'; }).join('') + '<td></td></tr></table>'; }
  M.encolumnar = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var rs = p.op === 'resta', S = rs ? ' − ' : ' + ', sgn = rs ? '−' : '+', L = p.cuentas || (rs ? [[487, 35], [659, 42], [748, 6], [396, 71]] : [[263, 24], [418, 61], [705, 92], [531, 7]]);
    escena(el, sel('c', 'Cuenta', L.map(function (x, i) { return [i, x[0] + S + x[1]]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], a = c[0], b = c[1], nb = String(b).length, r = rs ? a - b : a + b;
      return [{ vis: card('<b>' + a + S + b + '</b>'), txt: rs ? 'VAMOS A ARMAR LA RESTA <b>EN COLUMNAS</b>: EL NÚMERO MÁS GRANDE, ' + a + ', VA ARRIBA.' : 'VAMOS A ARMAR LA CUENTA <b>EN COLUMNAS</b>.' },
        { vis: colT(a, b, true, null, null, sgn) + card('❌ ASÍ NO', 'mal'), txt: 'SI PONEMOS EL ' + b + ' A LA IZQUIERDA, SUS CIFRAS QUEDAN EN COLUMNAS QUE NO SON LAS SUYAS.' },
        { vis: colT(a, b, false, 2, null, sgn), txt: 'LAS <b>UNIDADES</b> VAN DEBAJO DE LAS UNIDADES: ' + String(a).slice(-1) + ' Y ' + String(b).slice(-1) + '.' },
        { vis: colT(a, b, false, 3 - nb, null, sgn), txt: nb > 1 ? 'LAS <b>DECENAS</b> DEBAJO DE LAS DECENAS. EL ' + b + ' NO TIENE CENTENAS: QUEDA CORRIDO A LA DERECHA.' : 'EL ' + b + ' SOLO TIENE UNIDADES: VA EN LA ÚLTIMA COLUMNA.' },
        { vis: colT(a, b, false, null, r, sgn) + card('✅ ' + a + S + b + ' = ' + r), txt: 'BIEN ARMADA, ' + (rs ? 'RESTAMOS' : 'SUMAMOS') + ' COLUMNA POR COLUMNA: <b>' + r + '</b>.' }]; });
  } };
  M.encolumnar_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var rs = p.op === 'resta', S = rs ? ' − ' : ' + ', a = R(120, 899), b = R(11, 99), ok = Math.random() < .5;
      return { cons: '¿ESTÁ BIEN ARMADA LA CUENTA <b>' + a + S + b + '</b>?', html: colT(a, b, !ok, null, null, rs ? '−' : '+'), ops: ['SÍ, BIEN ARMADA', 'NO, ESTÁ CORRIDA'], ok: ok ? 'SÍ, BIEN ARMADA' : 'NO, ESTÁ CORRIDA', ayuda: 'MIRÁ SI LAS UNIDADES DEL ' + b + ' ESTÁN DEBAJO DE LAS UNIDADES DEL ' + a + '.', bien: ok ? '¡MUY BIEN! CADA CIFRA ESTÁ EN SU COLUMNA.' : '¡MUY BIEN! EL ' + b + ' TIENE QUE IR A LA DERECHA.' }; });
  } };

  function canjeD(n, k) { var h = '<div class="md-canje">'; if (k >= 2) h += '<span class="paq">10</span>'; for (var i = (k >= 2 ? 10 : 0); i < n; i++) h += '<i class="' + (k === 1 && i < 10 ? 'g' : '') + '"></i>'; return h + '</div>'; }
  M.canje10 = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.cuentas || [[6, 8], [9, 4], [7, 7], [5, 9]];
    escena(el, sel('c', 'Unidades', L.map(function (x, i) { return [i, x[0] + ' + ' + x[1]]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], n = c[0] + c[1];
      return [{ vis: canjeD(n, 0) + card(c[0] + ' + ' + c[1] + ' = <b>' + n + '</b>'), txt: 'EN LAS UNIDADES, ' + c[0] + ' + ' + c[1] + ' = <b>' + n + '</b> SUELTOS. ¡PASAMOS DE 9!' },
        { vis: canjeD(n, 1), txt: 'JUNTAMOS <b>10 SUELTOS</b>.' },
        { vis: canjeD(n, 2), txt: 'CON 10 SUELTOS ARMAMOS <b>1 PAQUETE</b> DE 10. QUEDAN ' + (n - 10) + ' SUELTOS.' },
        { vis: canjeD(n, 2) + card('ESCRIBO <b>' + (n - 10) + '</b> · ME LLEVO <b>1</b>'), txt: 'EN LAS UNIDADES ESCRIBIMOS EL <b>' + (n - 10) + '</b> Y EL PAQUETE PASA A LAS DECENAS: <b>ME LLEVO 1</b>.' }]; });
  } };
  M.canje10_x = { tipo: 'ejercicio', render: function (el, p, api) {
    respuesta(el, api, function () { var a = R(3, 9), b = R(10 - a, 9), n = a + b;
      return { cons: 'EN LAS UNIDADES: <b>' + a + ' + ' + b + ' = ' + n + '</b>. ¿QUÉ ESCRIBÍS Y CUÁNTO TE LLEVÁS?', html: canjeD(n, 0), campos: [{ lab: 'ESCRIBO:', v: n - 10 }, { lab: 'ME LLEVO:', v: 1 }], ayuda: 'ARMÁ UN PAQUETE CON 10 SUELTOS: ¿CUÁNTOS QUEDAN SUELTOS?', bien: '¡MUY BIEN! ' + n + ' = 1 PAQUETE Y ' + (n - 10) + ' SUELTOS.' }; });
  } };

  function redC(n) { return Math.round(n / 100) * 100; }
  function rectaE(n, h) { var lo = Math.floor(n / 100) * 100, hi = lo + 100, W = 520, x = function (v) { return 40 + (v - lo) / 100 * (W - 80); }, c = redC(n);
    return '<svg viewBox="0 0 ' + W + ' 90" class="md-svg"><line x1="30" y1="50" x2="' + (W - 30) + '" y2="50" stroke="#37474F" stroke-width="3"/>' + [lo, hi].map(function (v) { return '<line x1="' + x(v) + '" y1="42" x2="' + x(v) + '" y2="58" stroke="#37474F" stroke-width="3"/><text x="' + x(v) + '" y="80" text-anchor="middle" font-size="16" font-weight="900" fill="' + (h && v === c ? '#087E83' : '#37474F') + '">' + v + '</text>'; }).join('') + '<circle cx="' + x(n) + '" cy="50" r="8" fill="#E65100"/><text x="' + x(n) + '" y="30" text-anchor="middle" font-size="16" font-weight="900" fill="#E65100">' + n + '</text>' + (h ? '<path d="M' + x(n) + ' 62 L' + x(c) + ' 62" stroke="#087E83" stroke-width="4" marker-end="none"/>' : '') + '</svg>'; }
  M.estimar_suma = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.cuentas || [[192, 507], [389, 210], [604, 295], [498, 197]];
    escena(el, sel('c', 'Cuenta', L.map(function (x, i) { return [i, x[0] + ' + ' + x[1]]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], a = c[0], b = c[1], ra = redC(a), rb = redC(b);
      return [{ vis: card('<b>' + a + ' + ' + b + '</b> ¿DA MÁS O MENOS…?'), txt: '<b>ESTIMAR</b> ES CALCULAR MÁS O MENOS CON NÚMEROS REDONDOS.' },
        { vis: rectaE(a, true), txt: 'EL ' + a + ' ESTÁ CERCA DEL <b>' + ra + '</b>.' },
        { vis: rectaE(b, true), txt: 'EL ' + b + ' ESTÁ CERCA DEL <b>' + rb + '</b>.' },
        { vis: card(ra + ' + ' + rb + ' = <b>' + (ra + rb) + '</b>'), txt: 'SUMAMOS LOS REDONDOS: DA MÁS O MENOS <b>' + (ra + rb) + '</b>.' },
        { vis: card(a + ' + ' + b + ' = <b>' + (a + b) + '</b> · CERCA DE ' + (ra + rb)), txt: 'LA CUENTA DE VERDAD DA ' + (a + b) + ': ¡ESTÁ CERCA! TIENE SENTIDO.' }]; });
  } };
  M.estimar_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var ra = 100 * R(1, 5), rb = 100 * R(1, 4), a = ra + pick([-3, -2, -1, 1, 2, 4, -8, 6]), b = rb + pick([-4, -1, 2, 3, 5, -6]), e = ra + rb, ops = [e, e + 200, Math.max(100, e - 300)].map(String).filter(function (x, i, A) { return A.indexOf(x) === i; });
      return { cons: '<b>' + a + ' + ' + b + '</b> DA MÁS O MENOS…', html: '', ops: mezclar(ops), ok: String(e), ayuda: a + ' ESTÁ CERCA DE ' + ra + ' Y ' + b + ' CERCA DE ' + rb + '.', bien: '¡MUY BIEN! ' + ra + ' + ' + rb + ' = ' + e + '. DE VERDAD DA ' + (a + b) + '.' }; });
  } };

  M.control_suma = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.casos || [[512, 287, 1099], [204, 395, 599], [496, 301, 897]];
    escena(el, sel('c', 'Cuenta', L.map(function (x, i) { return [i, x[0] + ' + ' + x[1] + ' = ' + x[2]]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], a = c[0], b = c[1], d = c[2], e = redC(a) + redC(b), ok = d === a + b;
      return [{ vis: card(a + ' + ' + b + ' = <b>' + d + '</b> ¿TIENE SENTIDO?'), txt: 'ALGUIEN HIZO ESTA CUENTA. ¿PODEMOS CONFIAR?' },
        { vis: card(redC(a) + ' + ' + redC(b) + ' = <b>' + e + '</b>'), txt: 'ESTIMAMOS CON REDONDOS: DA MÁS O MENOS <b>' + e + '</b>.' },
        { vis: card(d + ' ' + (Math.abs(d - e) <= 50 ? 'ESTÁ CERCA DE ' : 'ESTÁ LEJOS DE ') + e), txt: Math.abs(d - e) <= 50 ? 'EL RESULTADO ESTÁ <b>CERCA</b> DE LO ESTIMADO.' : 'EL RESULTADO ESTÁ <b>MUY LEJOS</b> DE LO ESTIMADO: ¡HAY UN ERROR!' },
        { vis: card(ok ? '✅ TIENE SENTIDO' : '❌ ESTÁ MAL · DA <b>' + (a + b) + '</b>', ok ? '' : 'mal'), txt: ok ? 'LA CUENTA TIENE SENTIDO. ¡BIEN!' : 'HACEMOS LA CUENTA DE NUEVO: <b>' + a + ' + ' + b + ' = ' + (a + b) + '</b>.' }]; });
  } };
  M.control_suma_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var a = 100 * R(1, 5) + pick([-2, -1, 1, 3, 4]), b = 100 * R(1, 4) + pick([-3, -1, 2, 5]), ok = Math.random() < .5, d = ok ? a + b : a + b + pick([300, -200, 400]);
      return { cons: '¿TIENE SENTIDO <b>' + a + ' + ' + b + ' = ' + d + '</b>?', html: '', ops: ['SÍ, TIENE SENTIDO', 'NO, ESTÁ MUY LEJOS'], ok: ok ? 'SÍ, TIENE SENTIDO' : 'NO, ESTÁ MUY LEJOS', ayuda: 'ESTIMÁ: ' + redC(a) + ' + ' + redC(b) + ' = ' + (redC(a) + redC(b)) + '.', bien: '¡MUY BIEN! DA ' + (a + b) + ', CERCA DE ' + (redC(a) + redC(b)) + '.' }; });
  } };

  // ============ RESTAS EN COLUMNAS (Matemática 2, misión 10): abrir un paquete y controlar con una suma ============
  function canjeR(d, u, k) { var h = '<div class="md-canje">'; for (var i = 0; i < d - (k >= 1 ? 1 : 0); i++) h += '<span class="paq">10</span>'; var su = u + (k >= 1 ? 10 : 0); for (i = 0; i < su; i++) h += '<i class="' + (k >= 1 && i >= u ? 'g' : '') + '"></i>'; return h + '</div>'; }
  M.canje_resta = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.cuentas || [[473, 258], [281, 154], [570, 326], [642, 418]];
    escena(el, sel('c', 'Resta', L.map(function (x, i) { return [i, x[0] + ' − ' + x[1]]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], a = c[0], b = c[1], d = Math.floor(a / 10) % 10, u = a % 10, bu = b % 10;
      return [{ vis: colT(a, b, false, 2, null, '−'), txt: 'UNIDADES: <b>' + u + ' − ' + bu + '</b>. ¡NO ALCANZA! HAY ' + u + ' SUELTOS Y NECESITAMOS ' + bu + '.' },
        { vis: canjeR(d, u, 0), txt: 'EN LAS DECENAS DE ARRIBA HAY <b>' + d + ' PAQUETES</b> Y ' + u + ' SUELTOS.' },
        { vis: canjeR(d, u, 1), txt: '<b>ABRIMOS UN PAQUETE</b>: QUEDAN ' + (d - 1) + ' PAQUETES Y ' + (u + 10) + ' SUELTOS.' },
        { vis: canjeR(d, u, 1) + card((u + 10) + ' − ' + bu + ' = <b>' + (u + 10 - bu) + '</b>'), txt: 'AHORA SÍ ALCANZA: <b>' + (u + 10) + ' − ' + bu + ' = ' + (u + 10 - bu) + '</b>.' },
        { vis: colT(a, b, false, null, a - b, '−') + card('<b>' + a + ' − ' + b + ' = ' + (a - b) + '</b>'), txt: 'EN LAS DECENAS RESTAMOS CON ' + (d - 1) + ', NO CON ' + d + '. RESULTADO: <b>' + (a - b) + '</b>.' }]; });
  } };
  M.canje_resta_x = { tipo: 'ejercicio', render: function (el, p, api) {
    respuesta(el, api, function () { var d = R(2, 9), u = R(0, 7), bu = R(u + 1, 9), a = R(1, 8) * 100 + d * 10 + u, b = R(1, d - 1) * 10 + bu;
      return { cons: 'EN <b>' + a + ' − ' + b + '</b>, ' + u + ' − ' + bu + ' NO ALCANZA. ABRÍ UN PAQUETE.', html: colT(a, b, false, 2, null, '−'), campos: [{ lab: 'PAQUETES QUE QUEDAN:', v: d - 1 }, { lab: 'SUELTOS:', v: u + 10 }, { lab: 'UNIDADES DEL RESULTADO:', v: u + 10 - bu }], ayuda: 'UN PAQUETE SON 10 SUELTOS: ' + u + ' + 10 = ' + (u + 10) + '.', bien: '¡MUY BIEN! ' + (u + 10) + ' − ' + bu + ' = ' + (u + 10 - bu) + '.' }; });
  } };
  M.control_resta = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.cuentas || [[783, 251], [740, 315], [925, 408], [531, 207]];
    escena(el, sel('c', 'Resta', L.map(function (x, i) { return [i, x[0] + ' − ' + x[1]]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], a = c[0], b = c[1], r = a - b;
      return [{ vis: card('<b>' + a + ' − ' + b + ' = ' + r + '</b>'), txt: 'TENÍAMOS ' + a + ', SACAMOS ' + b + ' Y QUEDARON <b>' + r + '</b>.' },
        { vis: card(r + ' + ' + b + ' = ?'), txt: 'PARA <b>CONTROLAR</b>, SUMAMOS LO QUE QUEDÓ Y LO QUE SACAMOS.' },
        { vis: colT(r, b, false, null, r + b), txt: 'HACEMOS LA SUMA: ' + r + ' + ' + b + ' = <b>' + (r + b) + '</b>.' },
        { vis: card('✅ VOLVIMOS AL <b>' + a + '</b>'), txt: '¡ES EL NÚMERO DE ARRIBA! LA SUMA <b>DESHACE</b> LA RESTA: ESTÁ BIEN.' }]; });
  } };
  M.deshace_x = { tipo: 'ejercicio', render: function (el, p, api) {
    respuesta(el, api, function () { var a = R(320, 980), b = R(110, a - 100), r = a - b;
      return { cons: 'LA RESTA <b>' + a + ' − ' + b + ' = ' + r + '</b>. CONTROLÁ: ¿CUÁNTO ES <b>' + r + ' + ' + b + '</b>?', html: '', campos: [{ v: a }], ayuda: 'SUMÁ LO QUE QUEDÓ Y LO QUE SE SACÓ.', bien: '¡MUY BIEN! VOLVISTE AL ' + a + ': LA RESTA ESTÁ BIEN.' }; });
  } };
  M.error_resta = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.casos || [[572, 348, 236], [461, 129, 342], [850, 415, 445]];
    escena(el, sel('c', 'Resta de Tomi', L.map(function (x, i) { return [i, x[0] + ' − ' + x[1] + ' = ' + x[2]]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], a = c[0], b = c[1], d = c[2], s = d + b, ok = s === a;
      return [{ vis: card('TOMI: <b>' + a + ' − ' + b + ' = ' + d + '</b>'), txt: '¿ESTÁ BIEN LA RESTA DE TOMI? LA CONTROLAMOS CON UNA SUMA.' },
        { vis: colT(d, b, false, null, s), txt: 'SUMAMOS ' + d + ' + ' + b + ' = <b>' + s + '</b>.' },
        { vis: card(ok ? '✅ ' + s + ' = ' + a : '❌ ' + s + ' NO ES ' + a, ok ? '' : 'mal'), txt: ok ? 'DA ' + a + ': ¡ESTÁ BIEN!' : 'NO VOLVIMOS AL ' + a + ': <b>HAY UN ERROR</b>.' },
        { vis: colT(a, b, false, null, a - b, '−') + card('<b>' + a + ' − ' + b + ' = ' + (a - b) + '</b>'), txt: ok ? 'LA RESTA ES CORRECTA.' : 'LA HACEMOS DE NUEVO CON CUIDADO' + ((a % 10) < (b % 10) ? ', ABRIENDO UN PAQUETE' : '') + ': <b>' + (a - b) + '</b>.' }]; });
  } };
  M.control_resta_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var a = R(320, 980), b = R(110, a - 100), ok = Math.random() < .5, d = ok ? a - b : a - b + pick([10, -10, 100]);
      return { cons: '¿ESTÁ BIEN <b>' + a + ' − ' + b + ' = ' + d + '</b>? CONTROLÁ CON UNA SUMA.', html: '', ops: ['SÍ, ESTÁ BIEN', 'NO, HAY UN ERROR'], ok: ok ? 'SÍ, ESTÁ BIEN' : 'NO, HAY UN ERROR', ayuda: 'SUMÁ ' + d + ' + ' + b + ': TIENE QUE DAR ' + a + '.', bien: '¡MUY BIEN! ' + d + ' + ' + b + ' = ' + (d + b) + (ok ? '.' : ', NO ' + a + '. DA ' + (a - b) + '.') }; });
  } };

  // ============ PROBLEMAS DE SUMA Y RESTA (Matemática 2, misión 11): historias, barras, saltos y dos pasos ============
  var HIST1 = [{ ini: ['LA ESCUELA', 'SILLAS', 260], pz: [['SE ROMPEN', '−', 40]] }, { ini: ['TOMI', 'FIGURITAS', 145], pz: [['LE REGALAN', '+', 30]] }, { ini: ['SOFI', 'BOLITAS', 72], pz: [['GANA', '+', 15]] }, { ini: ['EL KIOSCO', 'CARAMELOS', 380], pz: [['VENDE', '−', 150]] }];
  var HIST2 = [{ ini: ['EL TREN', 'PASAJEROS', 240], pz: [['SUBEN', '+', 110], ['BAJAN', '−', 80]] }, { ini: ['LUCAS', 'FIGURITAS', 90], pz: [['PIERDE', '−', 20], ['LE REGALAN', '+', 45]] }, { ini: ['LA PANADERÍA', 'PANES', 300], pz: [['HACE', '+', 250], ['VENDE', '−', 420]] }];
  function histT(h, k) { var s = '<div class="md-hist"><span class="ini">' + h.ini[0] + ' TIENE <b>' + h.ini[2] + '</b> ' + h.ini[1] + '.</span>'; h.pz.forEach(function (z, i) { s += '<span class="' + (k != null && i < k ? 'on ' : '') + (z[1] === '+' ? 'mas' : 'menos') + '"><u>' + z[0] + '</u> ' + z[2] + '.</span>'; }); return s + '<span>¿CUÁNTOS TIENE AHORA?</span></div>'; }
  M.historia_cuenta = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.dos ? HIST2 : HIST1;
    escena(el, sel('h', 'Historia', L.map(function (h, i) { return [i, h.ini[0]]; }), 0), function (o) { var h = L[+(o.h || 0)] || L[0], v = h.ini[2], P = [{ vis: histT(h), txt: p.dos ? 'LEEMOS <b>TODO</b> EL PROBLEMA ANTES DE EMPEZAR.' : 'LEEMOS EL PROBLEMA Y BUSCAMOS QUÉ PASA.' }];
      h.pz.forEach(function (z, i) { var nv = z[1] === '+' ? v + z[2] : v - z[2]; P.push({ vis: histT(h, i + 1) + card(v + ' ' + z[1] + ' ' + z[2] + ' = <b>' + nv + '</b>'), txt: '«' + z[0] + '»: ' + (z[1] === '+' ? 'LLEGAN MÁS, <b>SUMAMOS</b>' : 'SE VAN, <b>RESTAMOS</b>') + '. ' + v + ' ' + z[1] + ' ' + z[2] + ' = ' + nv + '.' }); v = nv; });
      P.push({ vis: histT(h, h.pz.length) + card('TIENE <b>' + v + '</b> ' + h.ini[1]), txt: 'RESPONDEMOS LA PREGUNTA: <b>' + v + ' ' + h.ini[1] + '</b>.' });
      return P; });
  } };
  var VERB = [['LE REGALAN', '+'], ['GANA', '+'], ['COMPRA', '+'], ['LLEGAN', '+'], ['PIERDE', '−'], ['REGALA', '−'], ['VENDE', '−'], ['SE VAN', '−'], ['GASTA', '−']];
  M.suma_o_resta_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var a = 10 * R(12, 60), v = pick(VERB), b = 10 * R(2, 10), q = pick(['FIGURITAS', 'LIBROS', 'BOLITAS', 'GALLETITAS']), ok = v[1] === '+' ? 'SUMAR: ' + a + ' + ' + b : 'RESTAR: ' + a + ' − ' + b, ot = v[1] === '+' ? 'RESTAR: ' + a + ' − ' + b : 'SUMAR: ' + a + ' + ' + b;
      return { cons: 'ANA TIENE <b>' + a + '</b> ' + q + '. <u>' + v[0] + '</u> <b>' + b + '</b>. ¿CUÁNTOS TIENE AHORA? ¿QUÉ CUENTA HACÉS?', html: '', ops: mezclar([ok, ot]), ok: ok, ayuda: '¿LLEGAN MÁS O SE VAN? SI LLEGAN, SUMÁS; SI SE VAN, RESTÁS.', bien: '¡MUY BIEN! «' + v[0] + '»: ' + (v[1] === '+' ? 'LLEGAN MÁS' : 'SE VAN') + '. DA ' + (v[1] === '+' ? a + b : a - b) + '.' }; });
  } };

  function barrasD(n1, a, n2, b, k) { var mx = Math.max(a, b), s = '<div class="md-barras">';
    [[n1, a], [n2, b]].forEach(function (x, i) { var mn = Math.min(a, b); s += '<div><small>' + x[0] + '</small><p><span style="width:' + Math.round(x[1] / mx * 100) + '%">' + (k >= 1 ? '<em style="width:' + Math.round(mn / x[1] * 100) + '%;' + (x[1] === mn ? 'border-radius:6px' : '') + '"></em>' : '') + '<b>' + x[1] + '</b></span></p></div>'; });
    return s + '</div>'; }
  M.barras_comparar = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.casos || [['ROSA', 470, 'ANA', 320], ['TOMI', 95, 'SOFI', 60], ['CAMIÓN A', 680, 'CAMIÓN B', 830]];
    escena(el, sel('c', 'Comparar', L.map(function (x, i) { return [i, x[0] + ' Y ' + x[2]]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], gA = c[1] >= c[3], G = gA ? c[0] : c[2], Ch = gA ? c[2] : c[0], g = Math.max(c[1], c[3]), ch = Math.min(c[1], c[3]);
      return [{ vis: barrasD(c[0], c[1], c[2], c[3], 0), txt: c[0] + ' TIENE ' + c[1] + ' Y ' + c[2] + ' TIENE ' + c[3] + '. ¿QUIÉN TIENE MÁS?' },
        { vis: barrasD(c[0], c[1], c[2], c[3], 0) + card('<b>' + G + '</b> TIENE MÁS'), txt: 'LA BARRA MÁS LARGA ES LA DE <b>' + G + '</b>: ' + g + ' ES MÁS QUE ' + ch + '.' },
        { vis: barrasD(c[0], c[1], c[2], c[3], 1), txt: 'LA PARTE <b>NARANJA</b> ES LO QUE ' + G + ' TIENE DE MÁS.' },
        { vis: barrasD(c[0], c[1], c[2], c[3], 1) + card(g + ' − ' + ch + ' = <b>' + (g - ch) + '</b>'), txt: 'PARA SABER CUÁNTOS MÁS, RESTAMOS EL CHICO AL GRANDE: <b>' + (g - ch) + '</b>. ' + Ch + ' TIENE ' + (g - ch) + ' MENOS.' }]; });
  } };
  M.barras_comparar_x = { tipo: 'ejercicio', render: function (el, p, api) {
    respuesta(el, api, function () { var a = 10 * R(20, 90), b = 10 * R(10, 80); while (b === a) b = 10 * R(10, 80); var n = pick([['LEO', 'MÍA'], ['EL ROJO', 'EL AZUL'], ['LA ESCUELA A', 'LA ESCUELA B']]), G = a > b ? n[0] : n[1];
      return { cons: n[0] + ' TIENE <b>' + a + '</b> Y ' + n[1] + ' TIENE <b>' + b + '</b>. ¿CUÁNTOS MÁS TIENE ' + G + '?', html: barrasD(n[0], a, n[1], b, 1), campos: [{ v: Math.abs(a - b) }], ayuda: 'RESTÁ EL CHICO AL GRANDE: ' + Math.max(a, b) + ' − ' + Math.min(a, b) + '.', bien: '¡MUY BIEN! ' + G + ' TIENE ' + Math.abs(a - b) + ' MÁS.' }; });
  } };

  function hastaD(a, m, h) { var pts = [a], x = a; while (x < m) { var st = x % 100 ? 100 - x % 100 : 100; if (x + st > m) st = m - x; x += st; pts.push(x); }
    var W = 560, sx = function (v) { return 30 + (v - a) / (m - a) * (W - 60); }, s = '<svg viewBox="0 0 ' + W + ' 120" class="md-svg"><line x1="15" y1="90" x2="' + (W - 15) + '" y2="90" stroke="#37474F" stroke-width="3"/>';
    pts.forEach(function (v, i) { s += '<line x1="' + sx(v) + '" y1="82" x2="' + sx(v) + '" y2="98" stroke="#37474F" stroke-width="3"/><text x="' + sx(v) + '" y="116" text-anchor="middle" font-size="15" font-weight="900" fill="' + (i === 0 ? '#C62828' : v === m ? '#087E83' : '#37474F') + '">' + v + '</text>'; if (i > 0 && i <= h) { var md = (sx(pts[i - 1]) + sx(v)) / 2; s += '<path d="M' + sx(pts[i - 1]) + ' 82 Q' + md + ' 30 ' + sx(v) + ' 82" fill="none" stroke="#FB8C00" stroke-width="3"/><text x="' + md + '" y="44" text-anchor="middle" font-size="14" font-weight="900" fill="#E65100">+' + (v - pts[i - 1]) + '</text>'; } });
    return { svg: s + '</svg>', pts: pts }; }
  M.falta_hasta = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.casos || [[450, 800], [380, 700], [620, 1000], [250, 600]];
    escena(el, sel('c', 'Tengo y quiero', L.map(function (x, i) { return [i, 'TENGO ' + x[0] + ', QUIERO ' + x[1]]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], a = c[0], m = c[1], D = hastaD(a, m, 0), P = [{ vis: D.svg, txt: 'TENEMOS <b>' + a + '</b> Y QUEREMOS LLEGAR A <b>' + m + '</b>. ¿CUÁNTO FALTA?' }];
      for (var i = 1; i < D.pts.length; i++) P.push({ vis: hastaD(a, m, i).svg, txt: 'SALTAMOS <b>+' + (D.pts[i] - D.pts[i - 1]) + '</b> Y LLEGAMOS A ' + D.pts[i] + '.' });
      var J = D.pts.slice(1).map(function (v, i) { return v - D.pts[i]; });
      P.push({ vis: hastaD(a, m, 99).svg + card((J.length > 1 ? J.join(' + ') + ' = ' : '') + '<b>FALTAN ' + (m - a) + '</b>'), txt: 'JUNTAMOS LOS SALTOS: FALTAN <b>' + (m - a) + '</b>. ES LO MISMO QUE ' + m + ' − ' + a + '.' });
      return P; });
  } };

  function pasosD(v0, pz, k) { var s = '<div class="md-dosp"><span class="b">' + v0 + '</span>', v = v0; pz.forEach(function (z, i) { var nv = z[1] === '+' ? v + z[2] : v - z[2]; s += '<i class="' + (z[1] === '+' ? 'mas' : 'menos') + '">' + z[1] + ' ' + z[2] + '<br>→</i><span class="b">' + (i < k ? nv : '?') + '</span>'; v = nv; }); return s + '</div>'; }
  M.dos_pasos = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.casos || [[320, ['HACE', '+', 180], ['VENDE', '−', 260]], [75, ['SUBEN', '+', 25], ['BAJAN', '−', 40]], [600, ['GASTA', '−', 250], ['GANA', '+', 100]]];
    escena(el, sel('c', 'Problema', L.map(function (x, i) { return [i, x[0] + ' ' + x[1][1] + ' ' + x[1][2] + ' ' + x[2][1] + ' ' + x[2][2]]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], pz = [c[1], c[2]], r1 = pz[0][1] === '+' ? c[0] + pz[0][2] : c[0] - pz[0][2], r2 = pz[1][1] === '+' ? r1 + pz[1][2] : r1 - pz[1][2];
      return [{ vis: pasosD(c[0], pz, 0), txt: 'HAY <b>' + c[0] + '</b>. DESPUÉS PASAN <b>DOS COSAS</b>, UNA DETRÁS DE LA OTRA.' },
        { vis: pasosD(c[0], pz, 1) + card(c[0] + ' ' + pz[0][1] + ' ' + pz[0][2] + ' = <b>' + r1 + '</b>'), txt: 'PRIMERO «' + pz[0][0] + '»: ' + c[0] + ' ' + pz[0][1] + ' ' + pz[0][2] + ' = ' + r1 + '.' },
        { vis: pasosD(c[0], pz, 2) + card(r1 + ' ' + pz[1][1] + ' ' + pz[1][2] + ' = <b>' + r2 + '</b>'), txt: 'CON ESE RESULTADO, «' + pz[1][0] + '»: ' + r1 + ' ' + pz[1][1] + ' ' + pz[1][2] + ' = ' + r2 + '.' },
        { vis: pasosD(c[0], pz, 2) + card('RESPUESTA: <b>' + r2 + '</b>'), txt: 'LA SEGUNDA CUENTA USA EL RESULTADO DE LA PRIMERA. RESPUESTA: <b>' + r2 + '</b>.' }]; });
  } };
  M.dos_pasos_x = { tipo: 'ejercicio', render: function (el, p, api) {
    respuesta(el, api, function () { var a = 10 * R(15, 50), b = 10 * R(5, 30), c = 10 * R(5, Math.min(40, (a + b) / 10 - 1)), q = pick(['LIBROS', 'FIGURITAS', 'GALLETITAS']);
      return { cons: 'HABÍA <b>' + a + '</b> ' + q + '. LLEGAN <b>' + b + '</b> Y DESPUÉS SE VAN <b>' + c + '</b>. ¿CUÁNTOS HAY?', html: pasosD(a, [['', '+', b], ['', '−', c]], 0), campos: [{ lab: 'PRIMERA CUENTA:', v: a + b }, { lab: 'RESPUESTA:', v: a + b - c }], ayuda: 'PRIMERO ' + a + ' + ' + b + '. DESPUÉS, A ESE RESULTADO LE RESTÁS ' + c + '.', bien: '¡MUY BIEN! ' + a + ' + ' + b + ' = ' + (a + b) + ' Y ' + (a + b) + ' − ' + c + ' = ' + (a + b - c) + '.' }; });
  } };

  // ============ PROPIEDADES DE LA SUMA (Matemática 2, misión 12): contar desde el grande, agrupar, casi dobles y familias ============
  function pasitos(g, c, k) { var s = '<div class="md-adel"><span class="on">' + g + '</span>'; for (var i = 1; i <= c; i++) s += '<i>→</i><span class="' + (i <= k ? '' : 'nada') + '">' + (i <= k ? g + i : '?') + '</span>'; return s + '</div>'; }
  M.contar_grande = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.cuentas || [[3, 147], [5, 290], [2, 398], [4, 516]];
    escena(el, sel('c', 'Suma', L.map(function (x, i) { return [i, x[0] + ' + ' + x[1]]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], ch = c[0], g = c[1], P = [{ vis: card('<b>' + ch + ' + ' + g + '</b>'), txt: 'CONTAR ' + g + ' DESDE EL ' + ch + ' ES MUY LARGO.' },
        { vis: card(ch + ' + ' + g + ' = <b>' + g + ' + ' + ch + '</b>'), txt: '<b>DAMOS VUELTA</b> LA SUMA: EL RESULTADO ES EL MISMO.' }];
      for (var i = 1; i <= ch; i++) P.push({ vis: pasitos(g, ch, i), txt: i === 1 ? 'EMPEZAMOS EN EL <b>GRANDE</b>, ' + g + ', Y CONTAMOS ' + ch + ' MÁS: ' + (g + 1) + '…' : (g + i) + (i === ch ? '.' : '…') });
      P.push({ vis: pasitos(g, ch, ch) + card('<b>' + ch + ' + ' + g + ' = ' + (g + ch) + '</b>'), txt: '¡LISTO! SOLO CONTAMOS ' + ch + ' PASITOS: <b>' + (g + ch) + '</b>.' });
      return P; });
  } };
  M.contar_grande_x = { tipo: 'ejercicio', render: function (el, p, api) {
    respuesta(el, api, function () { var ch = R(2, 6), g = R(105, 895);
      return { cons: '¿CUÁNTO ES <b>' + ch + ' + ' + g + '</b>? EMPEZÁ POR EL GRANDE.', html: pasitos(g, ch, 0), campos: [{ v: g + ch }], ayuda: 'DALE VUELTA: ' + g + ' + ' + ch + '. CONTÁ ' + ch + ' DESDE ' + g + '.', bien: '¡MUY BIEN! ' + g + ' + ' + ch + ' = ' + (g + ch) + '.' }; });
  } };

  function agrD(ns, par, k) { return '<div class="md-agr">' + ns.map(function (n, i) { var en = par.indexOf(i) >= 0; return '<span class="' + (k >= 1 && en ? 'par' : '') + (k >= 2 && en ? ' hecho' : '') + '">' + n + '</span>'; }).join('<em>+</em>') + '</div>'; }
  function parRedondo(ns) { for (var i = 0; i < ns.length; i++) for (var j = i + 1; j < ns.length; j++) { var s = ns[i] + ns[j]; if (s % 10 === 0 && (ns[i] % 10 || s % 100 === 0)) return [i, j]; } return [0, 1]; }
  M.agrupar_suma = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.cuentas || [[26, 18, 4], [80, 135, 20], [9, 47, 1], [250, 60, 50]];
    escena(el, sel('c', 'Suma', L.map(function (x, i) { return [i, x.join(' + ')]; }), 0), function (o) { var ns = L[+(o.c || 0)] || L[0], pr = parRedondo(ns), a = ns[pr[0]], b = ns[pr[1]], ot = ns.filter(function (x, i) { return pr.indexOf(i) < 0; })[0], s = a + b;
      return [{ vis: agrD(ns, pr, 0), txt: 'TENEMOS QUE SUMAR <b>TRES</b> NÚMEROS. ¿CUÁLES JUNTAMOS PRIMERO?' },
        { vis: agrD(ns, pr, 1), txt: 'BUSCAMOS UNA <b>PAREJA AMIGA</b> QUE DÉ REDONDO: ' + a + ' Y ' + b + '.' },
        { vis: agrD(ns, pr, 2) + card(a + ' + ' + b + ' = <b>' + s + '</b>'), txt: 'LOS JUNTAMOS PRIMERO: ' + a + ' + ' + b + ' = <b>' + s + '</b>.' },
        { vis: card(s + ' + ' + ot + ' = <b>' + (s + ot) + '</b>'), txt: 'AHORA ES FÁCIL: ' + s + ' + ' + ot + ' = <b>' + (s + ot) + '</b>. EL ORDEN NO CAMBIA EL RESULTADO.' }]; });
  } };
  M.agrupar_suma_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var a, b, big, ns, rd = function (x) { return x % 10 === 0; }; do { a = R(1, 9); b = 10 - a; big = 10 * R(1, 8) + R(1, 9); ns = mezclar([a + 10 * R(1, 5), b, big]); } while (ns[0] === ns[1] || ns[0] === ns[2] || ns[1] === ns[2] || [rd(ns[0] + ns[1]), rd(ns[0] + ns[2]), rd(ns[1] + ns[2])].filter(Boolean).length !== 1); var pr = parRedondo(ns), ok = ns[pr[0]] + ' + ' + ns[pr[1]], ops = [ok];
      [[0, 1], [0, 2], [1, 2]].forEach(function (q) { var t = ns[q[0]] + ' + ' + ns[q[1]]; if (ops.indexOf(t) < 0) ops.push(t); });
      return { cons: 'PARA SUMAR <b>' + ns.join(' + ') + '</b>, ¿QUÉ PAREJA CONVIENE JUNTAR PRIMERO?', html: agrD(ns, [], 0), ops: mezclar(ops.slice(0, 3)), ok: ok, ayuda: 'BUSCÁ DOS NÚMEROS QUE JUNTOS DEN UN NÚMERO REDONDO.', bien: '¡MUY BIEN! ' + ok + ' = ' + (ns[pr[0]] + ns[pr[1]]) + '. EN TOTAL: ' + (ns[0] + ns[1] + ns[2]) + '.' }; });
  } };

  function cubos(n, k, cls) { var h = ''; for (var i = 0; i < n; i++) h += '<i class="' + (cls && i >= n - k ? cls : '') + '"></i>'; return h; }
  M.casi_doble = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.cuentas || [[35, 36], [45, 44], [20, 21], [150, 151]];
    escena(el, sel('c', 'Suma', L.map(function (x, i) { return [i, x[0] + ' + ' + x[1]]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], a = c[0], b = c[1], d = b - a, vis = function (k) { return '<div class="md-casi"><div><b>' + a + '</b>' + cubos(5, 0) + '</div><div><b>' + b + '</b>' + cubos(5, d < 0 && k >= 2 ? 1 : 0, 'menos') + (k >= 2 && d > 0 ? '<i class="mas"></i>' : '') + '</div></div>'; };
      return [{ vis: card('<b>' + a + ' + ' + b + '</b>'), txt: 'LOS DOS NÚMEROS SON <b>CASI IGUALES</b>: ' + a + ' Y ' + b + '.' },
        { vis: vis(1) + card(a + ' + ' + a + ' = <b>' + 2 * a + '</b>'), txt: 'USAMOS UN DOBLE QUE YA SABEMOS: <b>' + a + ' + ' + a + ' = ' + 2 * a + '</b>.' },
        { vis: vis(2), txt: b + ' ES <b>UNO ' + (d > 0 ? 'MÁS' : 'MENOS') + '</b> QUE ' + a + '.' },
        { vis: vis(2) + card('<b>' + a + ' + ' + b + ' = ' + (a + b) + '</b>'), txt: 'ENTONCES EL RESULTADO ES UNO ' + (d > 0 ? 'MÁS' : 'MENOS') + ': <b>' + (a + b) + '</b>.' }]; });
  } };
  M.casi_doble_x = { tipo: 'ejercicio', render: function (el, p, api) {
    respuesta(el, api, function () { var a = pick([R(11, 49), 10 * R(2, 9), 100 * R(1, 4), pick([25, 35, 45, 150, 250])]), d = pick([1, -1]), b = a + d;
      return { cons: 'SI <b>' + a + ' + ' + a + ' = ' + 2 * a + '</b>, ¿CUÁNTO ES <b>' + a + ' + ' + b + '</b>?', html: '', campos: [{ v: a + b }], ayuda: b + ' ES UNO ' + (d > 0 ? 'MÁS' : 'MENOS') + ' QUE ' + a + '.', bien: '¡MUY BIEN! ' + 2 * a + (d > 0 ? ' + 1' : ' − 1') + ' = ' + (a + b) + '.' }; });
  } };

  function famD(a, b, c, k) { var L = [a + ' + ' + b + ' = ' + c, b + ' + ' + a + ' = ' + c, c + ' − ' + b + ' = ' + a, c + ' − ' + a + ' = ' + b];
    return '<div class="md-fam"><div class="tri"><span class="c">' + c + '</span><span>' + a + '</span><span>' + b + '</span></div><div class="cs">' + L.map(function (x, i) { return '<p class="' + (i < k ? 'on' : '') + '">' + (i < k ? x : '…') + '</p>'; }).join('') + '</div></div>'; }
  M.familia = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.familias || [[7, 6, 13], [35, 65, 100], [400, 250, 650], [24, 16, 40]];
    escena(el, sel('f', 'Familia', L.map(function (x, i) { return [i, x.join(', ')]; }), 0), function (o) { var f = L[+(o.f || 0)] || L[0], a = f[0], b = f[1], c = f[2];
      return [{ vis: famD(a, b, c, 0), txt: 'TRES NÚMEROS FORMAN UNA <b>FAMILIA</b>: ' + a + ' Y ' + b + ' JUNTOS DAN ' + c + '.' },
        { vis: famD(a, b, c, 1), txt: 'PRIMERA CUENTA: <b>' + a + ' + ' + b + ' = ' + c + '</b>.' },
        { vis: famD(a, b, c, 2), txt: 'DAMOS VUELTA LA SUMA: <b>' + b + ' + ' + a + ' = ' + c + '</b>.' },
        { vis: famD(a, b, c, 3), txt: 'SI AL ' + c + ' LE SACAMOS ' + b + ', QUEDA ' + a + ': <b>' + c + ' − ' + b + ' = ' + a + '</b>.' },
        { vis: famD(a, b, c, 4), txt: 'Y SI LE SACAMOS ' + a + ', QUEDA ' + b + '. ¡CUATRO CUENTAS! EN LA RESTA, EL GRANDE VA PRIMERO.' }]; });
  } };
  M.familia_x = { tipo: 'ejercicio', render: function (el, p, api) {
    respuesta(el, api, function () { var esc = pick([1, 10, 100]), a = esc * R(2, esc === 100 ? 5 : 9), b = esc * R(2, esc === 100 ? 4 : 9), c = a + b, q = pick([[c + ' − ' + b, a], [c + ' − ' + a, b]]);
      return { cons: 'SI <b>' + a + ' + ' + b + ' = ' + c + '</b>, ¿CUÁNTO ES <b>' + q[0] + '</b>?', html: famD(a, b, c, 1), campos: [{ v: q[1] }], ayuda: 'SON DE LA MISMA FAMILIA: SI AL ' + c + ' LE SACÁS UNA PARTE, QUEDA LA OTRA.', bien: '¡MUY BIEN! ' + q[0] + ' = ' + q[1] + '.' }; });
  } };

  // ============ LA MULTIPLICACIÓN COMO SUMA REPETIDA (Matemática 2, misión 13): bandejas, signo × y problemas ============
  var EMOS = ['🍪', '🍎', '⚽', '🖍️', '🐟', '🌸'];
  function bandD(g, c, em, k, kk) { var s = '<div class="md-band">'; for (var i = 0; i < g; i++) { var it = ''; for (var j = 0; j < c; j++) it += '<i>' + em + '</i>'; s += '<span class="' + (k != null && i < k ? 'on' : '') + '">' + it + (kk && i < kk ? '<b>' + c * (i + 1) + '</b>' : '') + '</span>'; } return s + '</div>'; }
  function sumaRep(g, c) { var a = []; for (var i = 0; i < g; i++) a.push(c); return a.join(' + '); }
  M.bandejas = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.casos || [[2, 6], [4, 4], [3, 2], [5, 3]];
    escena(el, sel('c', 'Bandejas', L.map(function (x, i) { return [i, x[0] + ' DE ' + x[1]]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], g = c[0], n = c[1], em = EMOS[(+(o.c || 0)) % EMOS.length], P = [{ vis: bandD(g, n, em), txt: 'MIRAMOS LAS BANDEJAS. ¿CUÁNTAS COSAS HAY EN TOTAL?' },
        { vis: bandD(g, n, em, g), txt: 'PRIMERO CONTAMOS LOS <b>GRUPOS</b>: HAY <b>' + g + ' BANDEJAS</b>.' },
        { vis: bandD(g, n, em, g) + card('<b>' + n + '</b> EN CADA UNA'), txt: 'DESPUÉS, <b>CUÁNTOS EN CADA UNA</b>: TODAS TIENEN <b>' + n + '</b>. ¡SON GRUPOS IGUALES!' },
        { vis: bandD(g, n, em, g, g) + card(sumaRep(g, n) + ' = <b>' + g * n + '</b>'), txt: 'SUMAMOS ' + g + ' VECES EL ' + n + ': <b>' + g * n + '</b>.' }];
      return P; });
  } };
  M.bandejas_x = { tipo: 'ejercicio', render: function (el, p, api) {
    respuesta(el, api, function () { var g = R(2, 5), n = R(2, 5), em = pick(EMOS);
      return { cons: 'MIRÁ LAS BANDEJAS. ¿CUÁNTOS GRUPOS HAY, CUÁNTOS EN CADA UNO Y CUÁNTOS EN TOTAL?', html: bandD(g, n, em), campos: [{ lab: 'GRUPOS:', v: g }, { lab: 'EN CADA UNO:', v: n }, { lab: 'TOTAL:', v: g * n }], ayuda: 'CONTÁ LAS BANDEJAS, DESPUÉS LO QUE HAY EN UNA, Y SUMÁ ' + g + ' VECES ESE NÚMERO.', bien: '¡MUY BIEN! ' + sumaRep(g, n) + ' = ' + g * n + '.' }; });
  } };
  M.suma_a_por_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var g = R(2, 5), n = pick([2, 3, 4, 5, 10]); while (g === n) g = R(2, 5); var ok = g + ' × ' + n;
      return { cons: '¿CÓMO SE ESCRIBE <b>' + sumaRep(g, n) + '</b> CON EL SIGNO ×?', html: '', ops: mezclar([ok, n + ' + ' + g, g * n + ' × ' + n]), ok: ok, ayuda: 'CONTÁ CUÁNTAS VECES SE SUMA EL ' + n + '.', bien: '¡MUY BIEN! ' + g + ' VECES ' + n + ': ' + ok + ' = ' + g * n + '.' }; });
  } };
  M.por_a_suma = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.cuentas || [[4, 6], [3, 7], [2, 8], [5, 10]];
    escena(el, sel('c', 'Multiplicación', L.map(function (x, i) { return [i, x[0] + ' × ' + x[1]]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], g = c[0], n = c[1], em = EMOS[(+(o.c || 0) + 2) % EMOS.length];
      return [{ vis: card('<b>' + g + ' × ' + n + '</b>'), txt: 'SE LEE «<b>' + g + ' POR ' + n + '</b>».' },
        { vis: card(g + ' × ' + n) + card('<b>' + g + '</b> VECES <b>' + n + '</b>'), txt: 'QUIERE DECIR <b>' + g + ' VECES EL ' + n + '</b>: ' + g + ' GRUPOS DE ' + n + '.' },
        { vis: bandD(g, n, em, g), txt: 'LO DIBUJAMOS: ' + g + ' BANDEJAS CON ' + n + ' EN CADA UNA.' },
        { vis: bandD(g, n, em, g, g) + card(sumaRep(g, n) + ' = <b>' + g * n + '</b>'), txt: 'SUMAMOS: <b>' + g + ' × ' + n + ' = ' + g * n + '</b>.' }]; });
  } };
  var PROBG = [['HAY 4 MESAS CON 6 SILLAS CADA UNA.', 4, 6, 'SILLAS', '🪑'], ['TOMI TIENE 3 BOLSAS CON 10 FIGURITAS.', 3, 10, 'FIGURITAS', '🃏'], ['HAY 5 PERROS. CADA UNO TIENE 4 PATAS.', 5, 4, 'PATAS', '🐾'], ['ANA ARMA 6 RAMOS DE 2 FLORES.', 6, 2, 'FLORES', '🌸']];
  M.problema_grupos = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Problema', PROBG.map(function (x, i) { return [i, x[3]]; }), 0), function (o) { var c = PROBG[+(o.c || 0)] || PROBG[0], g = c[1], n = c[2];
      return [{ vis: card(c[0] + ' ¿CUÁNTAS ' + c[3] + ' HAY?'), txt: 'LEEMOS EL PROBLEMA Y BUSCAMOS LOS <b>GRUPOS IGUALES</b>.' },
        { vis: card(c[0]) + card('GRUPOS: <b>' + g + '</b> · EN CADA UNO: <b>' + n + '</b>'), txt: 'HAY <b>' + g + ' GRUPOS</b> CON <b>' + n + '</b> EN CADA UNO.' },
        { vis: bandD(g, Math.min(n, 10), c[4], g), txt: 'LO PODEMOS DIBUJAR PARA VERLO MEJOR.' },
        { vis: card('<b>' + g + ' × ' + n + ' = ' + g * n + '</b>'), txt: 'ESCRIBIMOS LA MULTIPLICACIÓN: ' + g + ' × ' + n + ' = ' + g * n + '.' },
        { vis: card('HAY <b>' + g * n + ' ' + c[3] + '</b>'), txt: 'RESPONDEMOS LA PREGUNTA: HAY <b>' + g * n + ' ' + c[3] + '</b>.' }]; });
  } };
  M.sumar_o_por = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.casos || [[4, 5], [3, 6], [2, 9]];
    escena(el, sel('c', 'Bandejas', L.map(function (x, i) { return [i, x[0] + ' BANDEJAS DE ' + x[1]]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], g = c[0], n = c[1], em = '🍪';
      return [{ vis: bandD(g, n, em) + card(g + ' BANDEJAS CON ' + n + ' CADA UNA'), txt: 'ALGUIEN HIZO <b>' + g + ' + ' + n + ' = ' + (g + n) + '</b>. ¿ESTÁ BIEN?' },
        { vis: bandD(g, n, em) + card('❌ ' + g + ' + ' + n + ' = ' + (g + n), 'mal'), txt: 'NO: ' + g + ' + ' + n + ' JUNTA LAS BANDEJAS CON LO QUE HAY EN UNA. ¡NO TIENE SENTIDO!' },
        { vis: bandD(g, n, em, g, g), txt: 'HAY QUE SUMAR <b>' + g + ' VECES</b> EL ' + n + ': ' + sumaRep(g, n) + '.' },
        { vis: bandD(g, n, em, g, g) + card('✅ <b>' + g + ' × ' + n + ' = ' + g * n + '</b>'), txt: 'CON GRUPOS IGUALES <b>MULTIPLICAMOS</b>: ' + g + ' × ' + n + ' = ' + g * n + '.' }]; });
  } };

  // ============ ORGANIZACIONES RECTANGULARES (Matemática 2, misión 14): filas, columnas y arreglos ============
  function grillaR(f, c, em, o) { o = o || {}; var s = '<div class="md-grid" style="grid-template-columns:repeat(' + c + ',auto)">';
    for (var i = 0; i < f; i++) for (var j = 0; j < c; j++) { var cl = (o.fila === i || (o.filas != null && i < o.filas) ? ' fi' : '') + (o.col === j ? ' co' : '') + (o.falta && i === f - 1 && j >= c - o.falta ? ' no' : ''); s += '<i class="' + cl + '">' + (o.falta && i === f - 1 && j >= c - o.falta ? '' : em) + '</i>'; }
    s += '</div>'; if (o.nums) { s = '<div class="md-gridw">' + s + '<div class="md-gnum">'; for (i = 0; i < f; i++) s += '<b class="' + (i < o.nums ? '' : 'nada') + '">' + (i < o.nums ? c * (i + 1) : '') + '</b>'; s += '</div></div>'; } return s; }
  var EMG = ['🍪', '🌷', '⭐', '🪑', '🥚', '🟫'];
  M.fila_columna = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.casos || [[3, 5], [2, 7], [4, 6], [5, 2]];
    escena(el, sel('c', 'Arreglo', L.map(function (x, i) { return [i, x[0] + ' FILAS DE ' + x[1]]; }), 0), function (o) { var k = +(o.c || 0), c = L[k] || L[0], f = c[0], co = c[1], em = EMG[k % EMG.length];
      return [{ vis: grillaR(f, co, em), txt: 'LAS COSAS ESTÁN <b>ORDENADAS</b> EN FILAS Y COLUMNAS.' },
        { vis: grillaR(f, co, em, { fila: 0 }), txt: 'UNA <b>FILA</b> VA <b>ACOSTADA</b>, DE LADO A LADO ↔.' },
        { vis: grillaR(f, co, em, { filas: f }), txt: 'CONTAMOS LAS FILAS: HAY <b>' + f + ' FILAS</b>.' },
        { vis: grillaR(f, co, em, { col: 0 }), txt: 'UNA <b>COLUMNA</b> VA <b>PARADA</b>, DE ARRIBA ABAJO ↕.' },
        { vis: grillaR(f, co, em) + card('<b>' + f + '</b> FILAS · <b>' + co + '</b> COLUMNAS'), txt: 'CONTAMOS LAS COLUMNAS: HAY <b>' + co + '</b>. CADA FILA TIENE ' + co + '.' }]; });
  } };
  M.fila_columna_x = { tipo: 'ejercicio', render: function (el, p, api) {
    respuesta(el, api, function () { var f = R(2, 5), c = R(2, 6); while (c === f) c = R(2, 6);
      return { cons: '¿CUÁNTAS FILAS Y CUÁNTAS COLUMNAS TIENE?', html: grillaR(f, c, pick(EMG)), campos: [{ lab: 'FILAS:', v: f }, { lab: 'COLUMNAS:', v: c }], ayuda: 'LAS FILAS VAN ACOSTADAS ↔ Y LAS COLUMNAS PARADAS ↕.', bien: '¡MUY BIEN! ' + f + ' FILAS Y ' + c + ' COLUMNAS.' }; });
  } };
  M.es_arreglo = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.casos || [[3, 6, 1], [2, 7, 2], [4, 4, 1]];
    escena(el, sel('c', 'Caso', L.map(function (x, i) { return [i, x[0] + ' FILAS DE ' + x[1]]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], f = c[0], co = c[1], fa = c[2];
      return [{ vis: grillaR(f, co, '🟢'), txt: 'UN <b>ARREGLO RECTANGULAR</b> TIENE FILAS IGUALES: TODAS CON LA MISMA CANTIDAD.' },
        { vis: grillaR(f, co, '🟢') + card('✅ FORMA UN RECTÁNGULO'), txt: 'ESTE SÍ: ' + f + ' FILAS DE ' + co + '. EL CONTORNO ES UN RECTÁNGULO.' },
        { vis: grillaR(f, co, '🟢', { falta: fa }), txt: 'AHORA A LA ÚLTIMA FILA LE FALTA' + (fa > 1 ? 'N ' + fa : ' UNO') + '.' },
        { vis: grillaR(f, co, '🟢', { falta: fa }) + card('❌ NO ES UN ARREGLO', 'mal'), txt: 'LAS FILAS YA NO SON IGUALES: <b>NO ES UN ARREGLO</b> RECTANGULAR.' }]; });
  } };
  M.es_arreglo_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var f = R(2, 4), c = R(3, 6), ok = Math.random() < .5;
      return { cons: '¿ES UN ARREGLO RECTANGULAR?', html: grillaR(f, c, pick(EMG), ok ? {} : { falta: R(1, 2) }), ops: ['SÍ, FILAS IGUALES', 'NO, UNA FILA TIENE MENOS'], ok: ok ? 'SÍ, FILAS IGUALES' : 'NO, UNA FILA TIENE MENOS', ayuda: 'CONTÁ CUÁNTOS HAY EN CADA FILA.', bien: ok ? '¡MUY BIEN! ' + f + ' FILAS DE ' + c + '.' : '¡MUY BIEN! LA ÚLTIMA FILA TIENE MENOS.' }; });
  } };
  M.armar_arreglo = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.nums || [18, 16, 15, 14];
    escena(el, sel('n', 'Cantidad', L.map(function (x) { return [x, String(x)]; }), L[0]), function (o) { var n = +(o.n || L[0]), D = []; for (var f = 2; f < n; f++) if (n % f === 0) D.push(f);
      var P = [{ vis: card('<b>' + n + '</b> 🧁'), txt: 'QUEREMOS ORDENAR <b>' + n + '</b> EN FILAS IGUALES. ¿DE QUÉ FORMAS SE PUEDE?' }];
      D.forEach(function (f) { P.push({ vis: grillaR(f, n / f, '🧁') + card(f + ' FILAS DE ' + n / f), txt: '<b>' + f + ' FILAS DE ' + n / f + '</b>: ' + f + ' × ' + n / f + ' = ' + n + '.' }); });
      P.push({ vis: card('<b>' + D.map(function (f) { return f + ' × ' + n / f; }).join(' · ') + '</b>'), txt: 'HAY ' + D.length + ' FORMAS DE ARMAR UN ARREGLO CON ' + n + '. TODAS DAN ' + n + '.' });
      return P; });
  } };
  M.armar_arreglo_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var n = pick([6, 8, 10, 12, 15, 16, 20]), D = []; for (var f = 2; f < n; f++) if (n % f === 0) D.push(f); var f0 = pick(D), ok = f0 + ' FILAS DE ' + n / f0, bad = []; for (f = 2; f <= 5; f++) if (n % f) bad.push(f + ' FILAS DE ' + Math.floor(n / f));
      return { cons: '¿CON CUÁL ARMÁS UN ARREGLO DE <b>' + n + '</b>?', html: card('<b>' + n + '</b> 🧁'), ops: mezclar([ok].concat(mezclar(bad).slice(0, 2))), ok: ok, ayuda: 'MULTIPLICÁ FILAS × CADA FILA: TIENE QUE DAR ' + n + '.', bien: '¡MUY BIEN! ' + f0 + ' × ' + n / f0 + ' = ' + n + '.' }; });
  } };
  M.contar_arreglo = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = p.casos || [[4, 6], [3, 7], [2, 9], [5, 3]];
    escena(el, sel('c', 'Arreglo', L.map(function (x, i) { return [i, x[0] + ' FILAS DE ' + x[1]]; }), 0), function (o) { var k = +(o.c || 0), c = L[k] || L[0], f = c[0], co = c[1], em = EMG[(k + 2) % EMG.length], P = [{ vis: grillaR(f, co, em), txt: '¿CUÁNTOS HAY? NO HACE FALTA CONTAR DE A UNO.' }];
      for (var i = 1; i <= f; i++) P.push({ vis: grillaR(f, co, em, { filas: i, nums: i }), txt: i === 1 ? 'CADA FILA TIENE <b>' + co + '</b>.' : 'SUMAMOS OTRA FILA: <b>' + co * i + '</b>.' });
      P.push({ vis: grillaR(f, co, em, { nums: f }) + card('<b>' + f + ' × ' + co + ' = ' + f * co + '</b>'), txt: 'ES MÁS CORTO MULTIPLICAR <b>FILAS × COLUMNAS</b>: ' + f + ' × ' + co + ' = ' + f * co + '.' });
      return P; });
  } };
  M.contar_arreglo_x = { tipo: 'ejercicio', render: function (el, p, api) {
    respuesta(el, api, function () { var f = R(2, 5), c = R(2, 6), em = pick(EMG);
      return { cons: 'ESCRIBÍ LA MULTIPLICACIÓN Y CUÁNTOS HAY.', html: grillaR(f, c, em), campos: [{ lab: 'FILAS:', v: f }, { lab: '× COLUMNAS:', v: c }, { lab: 'TOTAL:', v: f * c }], ayuda: 'CONTÁ LAS FILAS Y LO QUE HAY EN UNA FILA. DESPUÉS MULTIPLICÁ.', bien: '¡MUY BIEN! ' + f + ' × ' + c + ' = ' + f * c + '.' }; });
  } };
  M.girar_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var f = R(2, 5), c = R(2, 6); while (c === f) c = R(2, 6); var ok = c + ' × ' + f;
      return { cons: 'SI GIRAMOS ESTE ARREGLO DE <b>' + f + ' × ' + c + '</b>, ¿QUÉ CUENTA QUEDA? ¿CAMBIA EL TOTAL?', html: grillaR(f, c, '🔷'), ops: mezclar([ok + ': DA LO MISMO', c + ' × ' + f + ': DA MÁS', f + ' + ' + c + ': DA LO MISMO']), ok: ok + ': DA LO MISMO', ayuda: 'AL GIRAR, LAS FILAS PASAN A SER COLUMNAS. LOS OBJETOS SON LOS MISMOS.', bien: '¡MUY BIEN! ' + f + ' × ' + c + ' = ' + c + ' × ' + f + ' = ' + f * c + '.' }; });
  } };
  var PROBA = [['EN EL ACTO HAY 3 FILAS DE 8 SILLAS.', 3, 8, 'SILLAS', '🪑'], ['UNA CAJA TIENE 2 FILAS DE 3 HUEVOS.', 2, 3, 'HUEVOS', '🥚'], ['UN PATIO TIENE 4 FILAS DE 6 BALDOSAS.', 4, 6, 'BALDOSAS', '🟫'], ['UNA BARRA TIENE 2 FILAS DE 8 CUADRADITOS.', 2, 8, 'CUADRADITOS', '🍫']];
  M.arreglo_problema = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Problema', PROBA.map(function (x, i) { return [i, x[3]]; }), 0), function (o) { var c = PROBA[+(o.c || 0)] || PROBA[0], f = c[1], co = c[2];
      return [{ vis: card(c[0] + ' ¿CUÁNTOS ' + c[3] + ' HAY?'), txt: 'LEEMOS Y BUSCAMOS EL <b>ARREGLO</b>: FILAS Y CUÁNTOS EN CADA FILA.' },
        { vis: card('FILAS: <b>' + f + '</b> · EN CADA FILA: <b>' + co + '</b>'), txt: 'HAY <b>' + f + ' FILAS</b> CON <b>' + co + '</b> EN CADA UNA.' },
        { vis: grillaR(f, co, c[4]), txt: 'LO DIBUJAMOS COMO UN RECTÁNGULO.' },
        { vis: grillaR(f, co, c[4]) + card('<b>' + f + ' × ' + co + ' = ' + f * co + '</b>'), txt: 'MULTIPLICAMOS FILAS × COLUMNAS: ' + f + ' × ' + co + ' = ' + f * co + '.' },
        { vis: card('HAY <b>' + f * co + ' ' + c[3] + '</b>'), txt: 'RESPONDEMOS: HAY <b>' + f * co + ' ' + c[3] + '</b>.' }]; });
  } };

  // ============ MULTIPLICAR POR 10 Y POR 100 (Matemática 2, misión 15): agregar ceros y correr las cifras ============
  function cerosD(n, z, k) { var s = '<div class="md-ceros"><b>' + n + '</b>'; for (var i = 0; i < z; i++) s += '<em class="' + (i < k ? 'on' : '') + '">' + (i < k ? '0' : '') + '</em>'; return s + '</div>'; }
  M.agrega_cero = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var de = p.de || 10, z = de === 100 ? 2 : 1, L = p.nums || (de === 100 ? [4, 9, 2] : [6, 4, 9, 12]), nom = de === 100 ? 'CAJAS DE 100' : 'PAQUETES DE 10';
    escena(el, sel('n', 'Número', L.map(function (x) { return [x, x + ' × ' + de]; }), L[0]), function (o) { var n = +(o.n || L[0]), P = [{ vis: card('<b>' + n + ' × ' + de + '</b>'), txt: n + ' × ' + de + ' SON <b>' + n + ' ' + nom + '</b>.' },
        { vis: '<div class="md-pzs">' + piezas(Math.min(n, 12), de) + '</div>', txt: 'CONTAMOS DE ' + de + ' EN ' + de + ': ' + [1, 2, 3].filter(function (x) { return x <= n; }).map(function (x) { return x * de; }).join(', ') + '… HASTA <b>' + n * de + '</b>.' },
        { vis: cerosD(n, z, 0), txt: 'HAY UN ATAJO: MIRAMOS EL <b>' + n + '</b>.' }];
      for (var i = 1; i <= z; i++) P.push({ vis: cerosD(n, z, i), txt: (z === 2 ? (i === 1 ? 'LE AGREGAMOS UN CERO…' : '…Y OTRO CERO MÁS: <b>DOS CEROS</b> POR 100.') : 'LE AGREGAMOS <b>UN CERO</b> AL FINAL.') });
      P.push({ vis: cerosD(n, z, z) + card('<b>' + n + ' × ' + de + ' = ' + n * de + '</b>'), txt: '¡DA LO MISMO QUE CONTANDO! ' + n + ' × ' + de + ' = <b>' + n * de + '</b>.' });
      return P; });
  } };
  M.agrega_cero_x = { tipo: 'ejercicio', render: function (el, p, api) {
    respuesta(el, api, function () { var de = p.de || pick([10, 100]), n = de === 100 ? R(2, 9) : pick([R(2, 9), R(11, 45)]);
      return { cons: '¿CUÁNTO ES <b>' + n + ' × ' + de + '</b>?', html: cerosD(n, de === 100 ? 2 : 1, 0), campos: [{ v: n * de }], ayuda: 'AGREGÁ ' + (de === 100 ? 'DOS CEROS' : 'UN CERO') + ' AL FINAL DEL ' + n + '.', bien: '¡MUY BIEN! ' + n + ' × ' + de + ' = ' + n * de + '.' }; });
  } };

  function tabCorre(n, de, k) { var r = n * de, A = ('   ' + n).slice(-3), B = ('   ' + r).slice(-3), col = ['C', 'D', 'U'];
    var fila = function (s, mk) { return '<tr>' + s.split('').map(function (d, i) { return '<td class="' + (mk && d !== ' ' ? 'on' : '') + '">' + d.replace(' ', '&nbsp;') + '</td>'; }).join('') + '</tr>'; };
    return '<table class="md-cdus"><tr>' + col.map(function (c) { return '<th>' + c + '</th>'; }).join('') + '</tr>' + fila(A, k === 0) + (k >= 1 ? '<tr><td colspan="3" class="flecha">× ' + de + ' ← ' + (de === 100 ? 'DOS LUGARES' : 'UN LUGAR') + '</td></tr>' + fila(B, true) : '') + '</table>'; }
  M.corre_cifras = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var de = p.de || 100, L = p.nums || (de === 100 ? [7, 3, 8] : [26, 57, 43]);
    escena(el, sel('n', 'Número', L.map(function (x) { return [x, x + ' × ' + de]; }), L[0]), function (o) { var n = +(o.n || L[0]), s = String(n), z = de === 100 ? 2 : 1, U = ['UNIDADES', 'DECENAS', 'CENTENAS'];
      return [{ vis: tabCorre(n, de, 0), txt: 'EL ' + n + ' EN EL TABLERO: EL ' + s[s.length - 1] + ' ESTÁ EN LAS <b>UNIDADES</b>.' },
        { vis: tabCorre(n, de, 1), txt: 'AL MULTIPLICAR POR ' + de + ', CADA CIFRA SE CORRE <b>' + (z === 2 ? 'DOS LUGARES' : 'UN LUGAR') + '</b> A LA IZQUIERDA.' },
        { vis: tabCorre(n, de, 1), txt: 'EL ' + s[s.length - 1] + ' PASA A LAS <b>' + U[z] + '</b>. LOS LUGARES VACÍOS SE LLENAN CON <b>' + (z === 2 ? 'DOS CEROS' : 'UN CERO') + '</b>.' },
        { vis: tabCorre(n, de, 1) + card('<b>' + n + ' × ' + de + ' = ' + n * de + '</b>'), txt: n + ' × ' + de + ' = <b>' + n * de + '</b>.' }]; });
  } };
  M.corre_cifras_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var de = p.de || pick([10, 100]), n = de === 100 ? R(2, 9) : R(11, 89), r = n * de, ops = [String(r), String(n) + '0' + (de === 100 ? '' : '0'), String(n * (de === 100 ? 10 : 100))].filter(function (x, i, A) { return A.indexOf(x) === i; });
      if (ops.length < 3) ops.push(String(n + de));
      return { cons: '¿CUÁNTO ES <b>' + n + ' × ' + de + '</b>? LAS CIFRAS SE CORREN ' + (de === 100 ? 'DOS LUGARES' : 'UN LUGAR') + '.', html: tabCorre(n, de, 0), ops: mezclar(ops.slice(0, 3)), ok: String(r), ayuda: 'POR ' + de + ' VA' + (de === 100 ? 'N DOS CEROS' : ' UN CERO') + ' AL FINAL.', bien: '¡MUY BIEN! ' + n + ' × ' + de + ' = ' + r + '.' }; });
  } };

  var PROB10 = [['UNA CAJA DE LÁPICES TRAE 10. COMPRO 6 CAJAS.', 6, 10, 'LÁPICES'], ['CADA BOLSA TIENE 100 FIGURITAS. TENGO 3 BOLSAS.', 3, 100, 'FIGURITAS'], ['EN CADA PAQUETE VAN 10 GALLETITAS. HAY 9 PAQUETES.', 9, 10, 'GALLETITAS'], ['UN ROLLO TIENE 100 STICKERS. HAY 7 ROLLOS.', 7, 100, 'STICKERS']];
  M.por10_o_100 = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Problema', PROB10.map(function (x, i) { return [i, x[3]]; }), 0), function (o) { var c = PROB10[+(o.c || 0)] || PROB10[0], n = c[1], de = c[2];
      return [{ vis: card(c[0] + ' ¿CUÁNTOS ' + c[3] + ' HAY?'), txt: 'LEEMOS: ¿CUÁNTO TRAE CADA UNO? ¿10 O 100?' },
        { vis: card('CADA UNO TRAE <b>' + de + '</b> · HAY <b>' + n + '</b>'), txt: 'CADA UNO TRAE <b>' + de + '</b>: MULTIPLICAMOS POR ' + de + '.' },
        { vis: cerosD(n, de === 100 ? 2 : 1, de === 100 ? 2 : 1) + card('<b>' + n + ' × ' + de + ' = ' + n * de + '</b>'), txt: (de === 100 ? 'DOS CEROS' : 'UN CERO') + ' AL FINAL: <b>' + n * de + '</b>.' },
        { vis: card('HAY <b>' + n * de + ' ' + c[3] + '</b>'), txt: 'RESPONDEMOS CON LA PALABRA DEL PROBLEMA: <b>' + n * de + ' ' + c[3] + '</b>.' }]; });
  } };
  M.por10_o_100_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var de = pick([10, 100]), n = R(2, 9), q = pick([['PAQUETES', 'GALLETITAS'], ['CAJAS', 'LÁPICES'], ['BOLSAS', 'BOLITAS']]), ok = n + ' × ' + de;
      return { cons: 'HAY <b>' + n + ' ' + q[0] + '</b> Y CADA UNA TRAE <b>' + de + '</b> ' + q[1] + '. ¿QUÉ CUENTA HACÉS?', html: '', ops: mezclar([ok, n + ' + ' + de, n + ' × ' + (de === 10 ? 100 : 10)]), ok: ok, ayuda: 'CADA UNO TRAE ' + de + ': MULTIPLICÁS POR ' + de + '.', bien: '¡MUY BIEN! ' + ok + ' = ' + n * de + ' ' + q[1] + '.' }; });
  } };

  // ============ CRECEMOS Y NOS CUIDAMOS (Naturales 2, misión 1): antes y ahora, ritmos, necesidades, alimentos, vacunas y hábitos ============
  var BEBEAHORA = [['🍼', 'TOMABA LA MAMADERA', '🍽️', 'COME SOLO CON CUBIERTOS'], ['🧸', 'GATEABA', '🏃', 'CORRE Y SALTA'], ['👶', 'USABA PAÑALES', '🚽', 'VA SOLO AL BAÑO'], ['😭', 'LLORABA PARA PEDIR', '🗣️', 'HABLA Y PIDE CON PALABRAS'], ['🛏️', 'DORMÍA EN LA CUNA', '📖', 'LEE CUENTOS']];
  function baD(k) { return '<div class="md-ba"><div class="t"><b>BEBÉ</b><b>AHORA</b></div>' + BEBEAHORA.slice(0, k).map(function (x) { return '<div><span>' + x[0] + ' ' + x[1] + '</span><em>➜</em><span class="ya">' + x[2] + ' ' + x[3] + '</span></div>'; }).join('') + '</div>'; }
  M.bebe_ahora = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">👶 ➜ 🧒</div>', txt: 'TOMI MIRA UNA FOTO DE CUANDO ERA BEBÉ. ¿QUÉ CAMBIÓ DESDE ENTONCES?' }];
      [1, 2, 3, 4].forEach(function (k) { var x = BEBEAHORA[k - 1]; P.push({ vis: baD(k), txt: 'ANTES <b>' + x[1] + '</b>. AHORA <b>' + x[3] + '</b>.' }); });
      P.push({ vis: baD(4) + card('<b>CRECER ES CAMBIAR</b>'), txt: 'EL CUERPO SE HIZO MÁS GRANDE Y TOMI APRENDIÓ COSAS NUEVAS: <b>CRECIÓ</b>.' });
      return P; });
  } };
  M.bebe_ahora_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var x = BEBEAHORA[N.rot(BEBEAHORA.length, u)], ant = Math.random() < .5;
      return { cons: '¿CUÁNDO LO HACÍA TOMI: DE <b>BEBÉ</b> O <b>AHORA</b>?', html: '<div class="md-emo">' + (ant ? x[0] : x[2]) + '</div><p class="md-big">' + (ant ? x[1].replace('ABA', 'AR').replace('ÍA', 'IR') : x[3]) + '</p>', ops: ['DE BEBÉ', 'AHORA'], ok: ant ? 'DE BEBÉ' : 'AHORA', ayuda: 'PENSÁ: ¿LO PUEDE HACER UN BEBÉ QUE RECIÉN NACIÓ?', bien: ant ? '¡SÍ! DE BEBÉ ' + x[1] + '.' : '¡SÍ! AHORA ' + x[3] + '.' }; });
  } };
  M.ritmo_crecer = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var CH = [['SOFI', 8], ['TOMI', 11], ['ANA', 9], ['LUCAS', 12]];
    var barras = function (k) { return '<div class="md-alturas">' + CH.map(function (c, i) { return '<div><span style="height:' + c[1] * 11 + 'px" class="' + (i < k ? 'on' : '') + '">🧒</span><b>' + c[0] + '</b></div>'; }).join('') + '</div>'; };
    escena(el, '', function () { return [{ vis: barras(0), txt: 'SOFI, TOMI, ANA Y LUCAS TIENEN LA <b>MISMA EDAD</b>: 7 AÑOS.' },
      { vis: barras(4), txt: 'PERO NO MIDEN LO MISMO: UNOS SON MÁS ALTOS Y OTROS MÁS BAJOS.' },
      { vis: barras(4) + card('CADA UNO CRECE <b>A SU RITMO</b>'), txt: 'TODOS CRECEN, PERO <b>CADA UNO A SU RITMO</b>. NO ESTÁ BIEN NI MAL.' }]; });
  } };
  var EDADES = [['👶', 'BEBÉ', ['QUE LO ALIMENTEN', 'QUE LO BAÑEN Y CAMBIEN', 'MUCHOS ABRAZOS']], ['🧒', 'NIÑO O NIÑA', ['IR A LA ESCUELA', 'JUGAR Y APRENDER', 'COMER BIEN Y DORMIR']], ['🧑', 'ADOLESCENTE', ['ESTUDIAR', 'HACER DEPORTE', 'ESTAR CON AMIGOS']], ['👩', 'ADULTO', ['TRABAJAR', 'CUIDAR A LA FAMILIA', 'DESCANSAR']], ['👵', 'ABUELA O ABUELO', ['CONTROLES DEL MÉDICO', 'CAMINAR TRANQUILO', 'COMPAÑÍA']]];
  M.necesita_edad = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('e', 'Edad', EDADES.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var e = EDADES[+(o.e || 0)] || EDADES[0];
      var P = [{ vis: '<div class="md-emo">' + e[0] + '</div><p class="md-big">' + e[1] + '</p>', txt: '¿QUÉ NECESITA UN <b>' + e[1] + '</b>?' }];
      e[2].forEach(function (n, k) { P.push({ vis: '<div class="md-emo">' + e[0] + '</div>' + card(e[2].slice(0, k + 1).join(' · ')), txt: 'NECESITA <b>' + n + '</b>.' }); });
      P.push({ vis: card('🍎 COMER · 😴 DORMIR · ⚽ JUGAR · ❤️ CARIÑO'), txt: 'EN TODAS LAS EDADES NECESITAMOS <b>COMER BIEN, DORMIR, MOVERNOS Y QUE NOS QUIERAN</b>.' });
      return P; });
  } };
  M.necesita_edad_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var i = N.rot(EDADES.length, u), e = EDADES[i], n = pick(e[2]), ops = mezclar([e[1]].concat(mezclar(EDADES.filter(function (x, j) { return j !== i; }).map(function (x) { return x[1]; })).slice(0, 2)));
      return { cons: '¿QUIÉN NECESITA <b>' + n + '</b> MÁS QUE NADIE?', html: '', ops: ops, ok: e[1], ayuda: 'PENSÁ QUÉ PUEDE HACER SOLO Y QUÉ NO EN CADA EDAD.', bien: '¡SÍ! UN ' + e[1] + ' NECESITA ' + n + '.' }; });
  } };
  var GRUPOS = [['🥕', 'FRUTAS Y VERDURAS', ['🍎 MANZANA', '🥕 ZANAHORIA', '🍌 BANANA', '🥬 LECHUGA', '🍅 TOMATE']], ['🥛', 'LECHE Y QUESOS', ['🥛 LECHE', '🧀 QUESO', '🥣 YOGUR']], ['🍗', 'CARNES Y HUEVOS', ['🍗 POLLO', '🥩 CARNE', '🥚 HUEVO', '🐟 PESCADO']], ['🍞', 'CEREALES Y LEGUMBRES', ['🍞 PAN', '🍚 ARROZ', '🍝 FIDEOS', '🫘 LENTEJAS']]];
  M.grupos_alim = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var tab = function (k) { return '<div class="md-grupos">' + GRUPOS.map(function (g, i) { return '<div class="' + (i < k ? 'on' : '') + '"><b>' + g[0] + ' ' + g[1] + '</b><span>' + (i < k ? g[2].join(' · ') : '…') + '</span></div>'; }).join('') + '</div>'; };
      var P = [{ vis: tab(0), txt: 'LOS ALIMENTOS SE JUNTAN EN <b>GRUPOS</b>. CADA GRUPO AYUDA AL CUERPO DE UNA MANERA.' }];
      GRUPOS.forEach(function (g, i) { P.push({ vis: tab(i + 1), txt: '<b>' + g[1] + '</b>: ' + g[2].slice(0, 3).map(function (x) { return x.split(' ').slice(1).join(' '); }).join(', ') + '…' }); });
      P.push({ vis: tab(4) + card('🍬 GOLOSINAS: DE VEZ EN CUANDO · 💧 AGUA: SIEMPRE'), txt: 'PARA CRECER SANOS COMEMOS <b>DE TODOS LOS GRUPOS</b> Y TOMAMOS AGUA.' });
      return P; });
  } };
  M.grupos_alim_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var g = pick(GRUPOS), a = pick(g[2]), ops = mezclar(GRUPOS.map(function (x) { return x[1]; }));
      return { cons: '¿DE QUÉ GRUPO ES?', html: '<div class="md-emo">' + a.split(' ')[0] + '</div><p class="md-big">' + a.split(' ').slice(1).join(' ') + '</p>', ops: ops, ok: g[1], ayuda: 'PENSÁ DE DÓNDE VIENE: DE UNA PLANTA, DE LA VACA, DE UN ANIMAL O DE UN GRANO.', bien: '¡SÍ! ES DEL GRUPO ' + g[1] + '.' }; });
  } };
  var PLATOS = [[['🍚', '🍗', '🥗', '💧'], true, 'ARROZ, POLLO, ENSALADA Y AGUA'], [['🍬', '🍭', '🍫', '🥤'], false, 'SOLO GOLOSINAS Y GASEOSA'], [['🍝', '🥚', '🍅', '🍎'], true, 'FIDEOS, HUEVO, TOMATE Y FRUTA'], [['🍟', '🍟', '🍔', '🥤'], false, 'SIEMPRE LO MISMO, SIN VERDURAS NI FRUTAS']];
  function platoD(pl, k) { return '<div class="md-plato">' + pl[0].map(function (x, i) { return '<span class="' + (i < k ? 'on' : '') + '">' + (i < k ? x : '') + '</span>'; }).join('') + '</div>'; }
  M.plato_variado = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Plato', PLATOS.map(function (x, i) { return [i, 'PLATO ' + (i + 1)]; }), 0), function (o) { var pl = PLATOS[+(o.c || 0)] || PLATOS[0];
      return [{ vis: platoD(pl, 0), txt: '¿QUÉ HAY EN ESTE PLATO?' },
        { vis: platoD(pl, 4), txt: 'HAY <b>' + pl[2] + '</b>.' },
        { vis: platoD(pl, 4) + card(pl[1] ? '✅ PLATO VARIADO' : '❌ NO ES VARIADO', pl[1] ? '' : 'mal'), txt: pl[1] ? 'TIENE ALIMENTOS DE <b>VARIOS GRUPOS</b>: ES UN PLATO VARIADO.' : 'LE FALTAN GRUPOS: ASÍ EL CUERPO NO RECIBE TODO LO QUE NECESITA.' }]; });
  } };
  M.plato_variado_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var pl = PLATOS[N.rot(PLATOS.length, u)];
      return { cons: '¿ES UN PLATO VARIADO?', html: platoD(pl, 4), ops: ['SÍ, TIENE DE VARIOS GRUPOS', 'NO, LE FALTAN GRUPOS'], ok: pl[1] ? 'SÍ, TIENE DE VARIOS GRUPOS' : 'NO, LE FALTAN GRUPOS', ayuda: 'MIRÁ SI HAY FRUTAS O VERDURAS, CEREALES, CARNES O LECHE.', bien: pl[1] ? '¡SÍ! ' + pl[2] + '.' : '¡SÍ! ' + pl[2] + ': NO ES VARIADO.' }; });
  } };
  M.vacunas = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [{ vis: '<div class="md-emo">🏥</div><p class="md-big">CENTRO DE SALUD</p>', txt: 'TOMI VA CON SU MAMÁ AL <b>CENTRO DE SALUD</b>.' },
      { vis: '<div class="md-emo">💉</div>', txt: 'LA ENFERMERA LE PONE UNA <b>VACUNA</b>. PICA UN POQUITO, ¡Y LISTO!' },
      { vis: '<div class="md-emo">🛡️🧒</div>', txt: 'LA VACUNA AYUDA AL CUERPO A <b>DEFENDERSE</b> DE ALGUNAS ENFERMEDADES.' },
      { vis: '<div class="md-emo">📒✅</div><p class="md-big">LIBRETA DE VACUNAS</p>', txt: 'LA VACUNA SE ANOTA EN LA <b>LIBRETA</b>. HAY VACUNAS PARA DISTINTAS EDADES.' }]; });
  } };
  var VACQ = [['¿DÓNDE NOS VACUNAMOS?', 'EN EL CENTRO DE SALUD', ['EN EL KIOSCO', 'EN LA PLAZA']], ['¿PARA QUÉ SIRVE UNA VACUNA?', 'PARA QUE EL CUERPO SE DEFIENDA', ['PARA CRECER MÁS ALTO', 'PARA DORMIR MEJOR']], ['¿DÓNDE SE ANOTAN LAS VACUNAS?', 'EN LA LIBRETA DE VACUNAS', ['EN EL CUADERNO DE CLASE', 'EN NINGÚN LADO']], ['¿QUIÉN PONE LAS VACUNAS?', 'LA ENFERMERA O EL ENFERMERO', ['UN AMIGO', 'LA MAESTRA']]];
  M.vacunas_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = VACQ[N.rot(VACQ.length, u)];
      return { cons: q[0], html: '<div class="md-emo">💉</div>', ops: mezclar([q[1]].concat(q[2])), ok: q[1], ayuda: 'ACORDATE DE LO QUE LE PASÓ A TOMI EN EL CENTRO DE SALUD.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };
  var HABITOS = [['🧼', 'LAVARSE LAS MANOS ANTES DE COMER', true], ['😴', 'DORMIR TEMPRANO', true], ['🪥', 'CEPILLARSE LOS DIENTES', true], ['💉', 'VACUNARSE', true], ['🍬', 'COMER SOLO GOLOSINAS', false], ['📱', 'MIRAR PANTALLAS HASTA TARDE', false], ['🚫', 'NO TOMAR AGUA EN TODO EL DÍA', false]];
  M.habitos_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var h = HABITOS[N.rot(HABITOS.length, u)];
      return { cons: '¿ESTE HÁBITO CUIDA LA SALUD?', html: '<div class="md-emo">' + h[0] + '</div><p class="md-big">' + h[1] + '</p>', ops: ['SÍ, CUIDA LA SALUD', 'NO CUIDA LA SALUD'], ok: h[2] ? 'SÍ, CUIDA LA SALUD' : 'NO CUIDA LA SALUD', ayuda: 'PENSÁ SI AYUDA AL CUERPO A ESTAR FUERTE Y SANO.', bien: h[2] ? '¡SÍ! ' + h[1] + ' NOS CUIDA.' : '¡SÍ! ' + h[1] + ' NO NOS CUIDA.' }; });
  } };

  // ============ LAS CRÍAS DE LOS ANIMALES (Naturales 2, misión 2): cómo nacen, si se parecen, quién las cuida y vivir en grupo ============
  // Motor genérico de fichas: cada caso tiene un nombre y pasos [emoji, texto]; los emojis se acumulan en una tira.
  function fichasP(el, L, rot, cierre) {
    escena(el, sel('c', rot, L.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var c = L[+(o.c || 0)] || L[0], P = [];
      c[2].forEach(function (s, k) { P.push({ vis: '<div class="md-ciclo linea">' + c[2].slice(0, k + 1).map(function (q, j) { return '<span class="' + (j === k ? 'on' : '') + '"><i>' + q[0] + '</i></span>'; }).join('<em>➜</em>') + '</div>', txt: s[1] }); });
      if (cierre) P.push({ vis: '<div class="md-emo">' + c[0] + '</div>' + card(cierre(c)), txt: c[3] || '' });
      return P; });
  }
  var NACE = [['🐔', 'GALLINA', 'HUEVO', [['🥚', 'LA GALLINA PONE UN <b>HUEVO</b> Y LO CALIENTA.'], ['🐣', 'EL POLLITO CRECE <b>ADENTRO DEL HUEVO</b>.'], ['🐥', 'ROMPE LA CÁSCARA Y <b>SALE</b>.']]], ['🐢', 'TORTUGA', 'HUEVO', [['🥚', 'LA TORTUGA PONE <b>HUEVOS</b> EN LA ARENA.'], ['🏖️', 'LAS CRÍAS CRECEN <b>ADENTRO DE LOS HUEVOS</b>.'], ['🐢', 'ROMPEN LA CÁSCARA Y <b>SALEN</b>.']]], ['🦆', 'PATO', 'HUEVO', [['🪺', 'LA PATA PONE <b>HUEVOS</b> EN EL NIDO.'], ['🥚', 'LOS PATITOS CRECEN <b>ADENTRO</b>.'], ['🐤', 'ROMPEN EL HUEVO Y <b>SALEN</b>.']]], ['🐶', 'PERRA', 'PANZA', [['🐕', 'LOS CACHORROS CRECEN <b>ADENTRO DE LA PANZA</b> DE LA MAMÁ.'], ['🐶', 'CUANDO ESTÁN LISTOS, <b>NACEN</b>.'], ['🍼', 'TOMAN <b>LECHE</b> DE SU MAMÁ.']]], ['🐄', 'VACA', 'PANZA', [['🐄', 'EL TERNERO CRECE <b>EN LA PANZA</b> DE LA VACA.'], ['🐮', '<b>NACE</b> Y ENSEGUIDA SE PARA.'], ['🍼', 'TOMA <b>LECHE</b> DE SU MAMÁ.']]], ['🐱', 'GATA', 'PANZA', [['🐈', 'LOS GATITOS CRECEN <b>EN LA PANZA</b>.'], ['🐱', '<b>NACEN</b> CON LOS OJOS CERRADOS.'], ['🍼', 'TOMAN <b>LECHE</b> DE SU MAMÁ.']]]];
  var NHUEVO = NACE.filter(function (x) { return x[2] === 'HUEVO'; }), NPANZA = NACE.filter(function (x) { return x[2] === 'PANZA'; });
  M.nace_huevo = { tipo: 'ejemplo', pasos: true, render: function (el, p) { fichasP(el, NHUEVO.map(function (x) { return [x[0], x[1], x[3], 'LA CRÍA CRECE ADENTRO DE UN HUEVO.']; }), 'Animal', function (c) { return '<b>' + c[1] + '</b>: NACE DE <b>HUEVO</b>'; }); } };
  M.nace_panza = { tipo: 'ejemplo', pasos: true, render: function (el, p) { fichasP(el, NPANZA.map(function (x) { return [x[0], x[1], x[3], 'LA CRÍA CRECE ADENTRO DE LA MAMÁ.']; }), 'Animal', function (c) { return '<b>' + c[1] + '</b>: NACE DE LA <b>PANZA</b>'; }); } };
  var NACEX = [['🐔', 'EL POLLITO', 'HUEVO'], ['🐢', 'LA TORTUGA', 'HUEVO'], ['🐍', 'LA VÍBORA', 'HUEVO'], ['🐟', 'EL PEZ', 'HUEVO'], ['🐸', 'LA RANA', 'HUEVO'], ['🐶', 'EL PERRO', 'PANZA'], ['🐄', 'LA VACA', 'PANZA'], ['🐴', 'EL CABALLO', 'PANZA'], ['🐑', 'LA OVEJA', 'PANZA'], ['🧒', 'LAS PERSONAS', 'PANZA']];
  M.como_nace_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var a = NACEX[N.rot(NACEX.length, u)];
      return { cons: '¿CÓMO NACE ' + a[1] + '?', html: '<div class="md-emo">' + a[0] + '</div>', ops: ['DE HUEVO 🥚', 'DE LA PANZA DE LA MAMÁ'], ok: a[2] === 'HUEVO' ? 'DE HUEVO 🥚' : 'DE LA PANZA DE LA MAMÁ', ayuda: 'PENSÁ: ¿LA MAMÁ PONE HUEVOS O LA CRÍA CRECE ADENTRO DE ELLA?', bien: '¡SÍ! ' + a[1] + ' NACE ' + (a[2] === 'HUEVO' ? 'DE HUEVO.' : 'DE LA PANZA DE LA MAMÁ.') }; });
  } };
  M.cual_nace_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var h = Math.random() < .5, ok = pick(NACEX.filter(function (x) { return (x[2] === 'HUEVO') === h; })), ot = mezclar(NACEX.filter(function (x) { return (x[2] === 'HUEVO') !== h; })).slice(0, 2), ops = mezclar([ok].concat(ot)).map(function (x) { return x[0] + ' ' + x[1]; });
      return { cons: '¿CUÁL NACE ' + (h ? 'DE <b>HUEVO</b>' : 'DE LA <b>PANZA</b> DE SU MAMÁ') + '?', html: '', ops: ops, ok: ok[0] + ' ' + ok[1], ayuda: h ? 'BUSCÁ UN ANIMAL CUYA MAMÁ PONE HUEVOS.' : 'BUSCÁ UN ANIMAL QUE TOMA LECHE DE SU MAMÁ AL NACER.', bien: '¡SÍ! ' + ok[1] + ' NACE ' + (h ? 'DE HUEVO.' : 'DE LA PANZA.') }; });
  } };

  var CRIAS = [['🐶', 'CACHORRO', '🐕', 'PERRA'], ['🐴', 'POTRILLO', '🐎', 'YEGUA'], ['🐮', 'TERNERO', '🐄', 'VACA'], ['🐥', 'POLLITO', '🐔', 'GALLINA'], ['🐱', 'GATITO', '🐈', 'GATA'], ['🐑', 'CORDERO', '🐑', 'OVEJA']];
  M.cria_padre = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Cría', CRIAS.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var c = CRIAS[+(o.c || 0)] || CRIAS[0], par = function (k) { return '<div class="md-par"><span><i>' + c[2] + '</i><b>' + c[3] + '</b></span>' + (k ? '<span class="ch"><i>' + c[0] + '</i><b>' + c[1] + '</b></span>' : '') + '</div>'; };
      return [{ vis: par(0), txt: 'ESTA ES LA <b>' + c[3] + '</b>, LA MAMÁ.' }, { vis: par(1), txt: 'SU CRÍA SE LLAMA <b>' + c[1] + '</b>.' }, { vis: par(1) + card('<b>SE PARECEN</b>: MISMA FORMA, MÁS CHIQUITO'), txt: 'EL ' + c[1] + ' <b>SE PARECE</b> A SU MAMÁ: TIENE LA MISMA FORMA, PERO ES MÁS CHICO. VA A CRECER.' }]; });
  } };
  M.cria_padre_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var i = N.rot(CRIAS.length, u), c = CRIAS[i], ops = mezclar([c].concat(mezclar(CRIAS.filter(function (x, j) { return j !== i; })).slice(0, 2))).map(function (x) { return x[2] + ' ' + x[3]; });
      return { cons: '¿QUIÉN ES LA MAMÁ DEL <b>' + c[1] + '</b>?', html: '<div class="md-emo">' + c[0] + '</div>', ops: ops, ok: c[2] + ' ' + c[3], ayuda: 'BUSCÁ EL ANIMAL QUE SE PARECE, PERO MÁS GRANDE.', bien: '¡SÍ! EL ' + c[1] + ' ES CRÍA DE LA ' + c[3] + '.' }; });
  } };

  var CUIDAN = [['🐄', 'LA VACA', [['🍼', 'LE DA <b>LECHE</b> AL TERNERO.'], ['👅', 'LO <b>LAME</b> PARA LIMPIARLO.'], ['🚶', 'LO <b>ACOMPAÑA</b> A TODOS LADOS.']], 'LA VACA CUIDA A SU CRÍA.'], ['🐔', 'LA GALLINA', [['🪶', '<b>ABRIGA</b> A LOS POLLITOS CON SUS ALAS.'], ['🌾', 'LES <b>ENSEÑA</b> A BUSCAR COMIDA.'], ['🛡️', 'LOS <b>DEFIENDE</b> SI HAY PELIGRO.']], 'LA GALLINA CUIDA A SUS POLLITOS.'], ['🐦', 'EL HORNERO', [['🏠', 'PAPÁ Y MAMÁ <b>ARMAN EL NIDO</b> CON BARRO.'], ['🐛', 'LES <b>LLEVAN COMIDA</b> A LOS PICHONES.'], ['🪺', 'LOS CUIDAN HASTA QUE <b>APRENDEN A VOLAR</b>.']], 'PAPÁ Y MAMÁ HORNERO CUIDAN A LOS PICHONES.'], ['🐕', 'LA PERRA', [['🍼', 'LES DA <b>LECHE</b> A LOS CACHORROS.'], ['🛏️', 'LOS <b>ABRIGA</b> CON SU CUERPO.'], ['👅', 'LOS <b>LIMPIA</b> LAMIÉNDOLOS.']], 'LA PERRA CUIDA A SUS CACHORROS.']];
  M.cuidan_crias = { tipo: 'ejemplo', pasos: true, render: function (el, p) { fichasP(el, CUIDAN.map(function (x) { return [x[0], x[1], x[2], x[3]]; }), 'Animal', function (c) { return '<b>' + c[1] + '</b> CUIDA A SU CRÍA'; }); } };
  var CUIDAX = [['🐄', '¿CÓMO ALIMENTA LA VACA AL TERNERO?', 'LE DA LECHE', ['LE TRAE GUSANOS', 'NO LO ALIMENTA']], ['🐔', '¿CÓMO ABRIGA LA GALLINA A LOS POLLITOS?', 'CON SUS ALAS', ['CON UNA MANTA', 'NO LOS ABRIGA']], ['🐦', '¿QUÉ HACEN PAPÁ Y MAMÁ HORNERO?', 'LLEVAN COMIDA AL NIDO', ['DEJAN SOLOS A LOS PICHONES', 'LES DAN LECHE']], ['🐕', '¿CÓMO LIMPIA LA PERRA A SUS CACHORROS?', 'LOS LAME', ['LOS BAÑA EN EL RÍO', 'NO LOS LIMPIA']]];
  M.cuidan_crias_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = CUIDAX[N.rot(CUIDAX.length, u)];
      return { cons: q[1], html: '<div class="md-emo">' + q[0] + '</div>', ops: mezclar([q[2]].concat(q[3])), ok: q[2], ayuda: 'PENSÁ CÓMO CUIDA ESA MAMÁ O ESE PAPÁ A SU CRÍA.', bien: '¡SÍ! ' + q[2] + '.' }; });
  } };
  var SOLAS = [['🐢', 'TORTUGA MARINA', [['🏖️', 'LA MAMÁ PONE LOS HUEVOS EN LA <b>ARENA</b>.'], ['👋', 'LOS TAPA Y <b>SE VA</b> AL MAR.'], ['🐢', 'LAS TORTUGUITAS NACEN Y VAN AL MAR <b>SOLAS</b>.']], 'SE ARREGLAN SOLAS DESDE QUE NACEN.'], ['🐟', 'PEZ', [['🫧', 'LA MAMÁ PONE MUCHÍSIMOS <b>HUEVOS</b> EN EL AGUA.'], ['👋', '<b>SE VA</b> NADANDO.'], ['🐠', 'LOS PECECITOS NACEN Y <b>BUSCAN COMIDA SOLOS</b>.']], 'NADIE LOS CUIDA.'], ['🐸', 'RANA', [['🫧', 'LA RANA PONE LOS HUEVOS EN EL <b>AGUA</b>.'], ['👋', '<b>SE VA</b>.'], ['🐟', 'LOS RENACUAJOS CRECEN <b>SOLOS</b> EN LA LAGUNA.']], 'SE ARREGLAN SOLOS.']];
  M.crias_solas = { tipo: 'ejemplo', pasos: true, render: function (el, p) { fichasP(el, SOLAS, 'Animal', function (c) { return '<b>' + c[1] + '</b>: LAS CRÍAS <b>SE ARREGLAN SOLAS</b>'; }); } };
  var CUIDAS = [['🐄', 'EL TERNERO', true], ['🐥', 'EL POLLITO', true], ['🐶', 'EL CACHORRO', true], ['🐦', 'EL PICHÓN DE HORNERO', true], ['🐢', 'LA TORTUGUITA', false], ['🐟', 'EL PECECITO', false], ['🐸', 'EL RENACUAJO', false]];
  M.crias_solas_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var c = CUIDAS[N.rot(CUIDAS.length, u)];
      return { cons: '¿QUIÉN CUIDA A ' + c[1] + '?', html: '<div class="md-emo">' + c[0] + '</div>', ops: ['LO CUIDAN SUS PADRES', 'SE ARREGLA SOLO'], ok: c[2] ? 'LO CUIDAN SUS PADRES' : 'SE ARREGLA SOLO', ayuda: '¿LA MAMÁ SE QUEDA CON SU CRÍA O SE VA DESPUÉS DE PONER LOS HUEVOS?', bien: c[2] ? '¡SÍ! A ' + c[1] + ' LO CUIDAN.' : '¡SÍ! ' + c[1] + ' SE ARREGLA SOLO DESDE QUE NACE.' }; });
  } };

  var GRUPOA = [['🐝', 'ABEJAS', 'COLMENA', 'VIVEN EN UNA <b>COLMENA</b> Y HACEN MIEL ENTRE TODAS.'], ['🐜', 'HORMIGAS', 'HORMIGUERO', 'VIVEN EN UN <b>HORMIGUERO</b> Y LLEVAN COMIDA ENTRE TODAS.'], ['🐟', 'PECES', 'CARDUMEN', 'NADAN JUNTOS EN UN <b>CARDUMEN</b>.'], ['🐑', 'OVEJAS', 'REBAÑO', 'ANDAN JUNTAS EN UN <b>REBAÑO</b>.'], ['🐦', 'PÁJAROS', 'BANDADA', 'VUELAN JUNTOS EN UNA <b>BANDADA</b>.']];
  M.grupos_anim = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('g', 'Animales', GRUPOA.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var g = GRUPOA[+(o.g || 0)] || GRUPOA[0], muchos = function (n) { return '<div class="md-emo md-muchos">' + new Array(n + 1).join(g[0]) + '</div>'; };
      return [{ vis: '<div class="md-emo">' + g[0] + '</div>', txt: 'ESTE ES UN SOLO ANIMAL. PERO ' + (g[1] === 'PECES' || g[1] === 'PÁJAROS' ? 'LOS ' : 'LAS ') + g[1] + ' CASI NUNCA ANDAN SOLOS…' },
        { vis: muchos(9), txt: (g[1] === 'PECES' || g[1] === 'PÁJAROS' ? 'LOS' : 'LAS') + ' <b>' + g[1] + '</b> ' + g[3] },
        { vis: muchos(9) + card('ESE GRUPO SE LLAMA <b>' + g[2] + '</b>'), txt: 'VIVIR <b>EN GRUPO</b> LES SIRVE PARA AYUDARSE.' }]; });
  } };
  M.grupos_anim_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var i = N.rot(GRUPOA.length, u), g = GRUPOA[i], ops = mezclar([g[2]].concat(mezclar(GRUPOA.filter(function (x, j) { return j !== i; }).map(function (x) { return x[2]; })).slice(0, 2)));
      return { cons: '¿CÓMO SE LLAMA EL GRUPO DE ' + g[1] + '?', html: '<div class="md-emo md-muchos">' + new Array(7).join(g[0]) + '</div>', ops: ops, ok: g[2], ayuda: 'PENSÁ DÓNDE VIVEN O CÓMO ANDAN JUNTAS.', bien: '¡SÍ! ' + (g[1] === 'PECES' || g[1] === 'PÁJAROS' ? 'LOS ' : 'LAS ') + g[1] + ' FORMAN ' + (g[2] === 'COLMENA' || g[2] === 'BANDADA' ? 'UNA ' : 'UN ') + g[2] + '.' }; });
  } };
  var PARAQUE = [['🛡️', 'PARA <b>DEFENDERSE</b>', 'LOS PECES EN CARDUMEN PARECEN UN ANIMAL GRANDE Y ASUSTAN A LOS QUE LOS QUIEREN CAZAR.'], ['🍞', 'PARA <b>BUSCAR COMIDA</b>', 'LAS HORMIGAS LLEVAN ENTRE TODAS UNA HOJA QUE SOLA NO PODRÍAN.'], ['🍼', 'PARA <b>CUIDAR A LAS CRÍAS</b>', 'EN LA COLMENA, ALGUNAS ABEJAS CUIDAN A LAS LARVAS.'], ['🧊', 'PARA <b>ABRIGARSE</b>', 'LOS PINGÜINOS SE JUNTAN BIEN APRETADITOS CUANDO HACE FRÍO.']];
  M.para_que_grupo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return PARAQUE.map(function (x, k) { return { vis: '<div class="md-grupos">' + PARAQUE.slice(0, k + 1).map(function (q, j) { return '<div class="' + (j === k ? 'on' : '') + '"><b>' + q[0] + ' ' + q[1] + '</b></div>'; }).join('') + '</div>', txt: x[1] + ': ' + x[2] }; }).concat([{ vis: '<div class="md-grupos">' + PARAQUE.map(function (q) { return '<div class="on"><b>' + q[0] + ' ' + q[1] + '</b></div>'; }).join('') + '</div>' + card('EN GRUPO SE <b>AYUDAN Y SE CUIDAN</b>'), txt: 'VIVIR EN GRUPO LES SIRVE PARA MUCHAS COSAS.' }]); });
  } };
  var VENTX = [['🐜', 'LAS HORMIGAS LLEVAN ENTRE TODAS UNA HOJA GRANDE.', 'PARA BUSCAR COMIDA'], ['🐟', 'LOS PECES NADAN JUNTOS Y PARECEN UN ANIMAL GRANDE.', 'PARA DEFENDERSE'], ['🐧', 'LOS PINGÜINOS SE APRIETAN CUANDO HACE FRÍO.', 'PARA ABRIGARSE'], ['🐝', 'ALGUNAS ABEJAS SE QUEDAN CON LAS LARVAS.', 'PARA CUIDAR A LAS CRÍAS']];
  M.ventaja_grupo_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var v = VENTX[N.rot(VENTX.length, u)], ops = mezclar(VENTX.map(function (x) { return x[2]; })).slice(0, 3); if (ops.indexOf(v[2]) < 0) ops[0] = v[2];
      return { cons: v[1] + ' ¿PARA QUÉ LES SIRVE ESTAR EN GRUPO?', html: '<div class="md-emo">' + v[0] + '</div>', ops: mezclar(ops), ok: v[2], ayuda: 'PENSÁ QUÉ CONSIGUEN JUNTOS QUE SOLOS NO PODRÍAN.', bien: '¡SÍ! ' + v[2] + '.' }; });
  } };

  // ============ DE LA FLOR AL FRUTO (Naturales 2, misión 3): frutos, semillas que viajan, gajos, brotes y semillero ============
  var FLORF = [['tomate', [['🌼', 'LA PLANTA DE TOMATE DA <b>FLORES</b> AMARILLAS.'], ['🥀', 'A LA FLOR SE LE CAEN LOS <b>PÉTALOS</b>.'], ['🟢', 'EN SU LUGAR APARECE UN <b>FRUTO</b> CHIQUITO Y VERDE.'], ['🍅', 'EL FRUTO CRECE Y MADURA: ¡ES UN <b>TOMATE</b>!']]], ['manzana', [['🌸', 'EL MANZANO SE LLENA DE <b>FLORES</b> BLANCAS.'], ['🥀', 'SE CAEN LOS <b>PÉTALOS</b>.'], ['🟢', 'CRECE UN <b>FRUTO</b> CHIQUITO.'], ['🍎', 'MADURA Y ES UNA <b>MANZANA</b>.']]], ['zapallo', [['🌼', 'LA PLANTA DE ZAPALLO DA <b>FLORES</b> GRANDES.'], ['🥀', 'LA FLOR SE <b>MARCHITA</b>.'], ['🟢', 'APARECE UN <b>FRUTO</b> CHIQUITO.'], ['🎃', 'CRECE MUCHO: ¡ES UN <b>ZAPALLO</b>!']]]];
  M.flor_fruto = { tipo: 'ejemplo', pasos: true, render: function (el, p) { fichasP(el, FLORF.map(function (x) { return [x[1][3][0], x[0].toUpperCase(), x[1], 'EL FRUTO SE FORMA DE LA FLOR.']; }), 'Planta', function (c) { return 'DE LA <b>FLOR</b> SALE EL <b>FRUTO</b>'; }); } };
  var ESFRU = [['🍅', 'TOMATE', true], ['🍎', 'MANZANA', true], ['🍊', 'NARANJA', true], ['🎃', 'ZAPALLO', true], ['🫑', 'MORRÓN', true], ['🥕', 'ZANAHORIA', false, 'ES UNA RAÍZ'], ['🥬', 'LECHUGA', false, 'SON HOJAS'], ['🥔', 'PAPA', false, 'ES UN TALLO']];
  M.es_fruto_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var f = ESFRU[N.rot(ESFRU.length, u)];
      return { cons: '¿EL ' + f[1] + ' ES UN FRUTO?', html: '<div class="md-emo">' + f[0] + '</div>', ops: ['SÍ, ES UN FRUTO', 'NO, NO ES UN FRUTO'], ok: f[2] ? 'SÍ, ES UN FRUTO' : 'NO, NO ES UN FRUTO', ayuda: 'UN FRUTO SALE DE LA FLOR Y GUARDA SEMILLAS ADENTRO.', bien: f[2] ? '¡SÍ! SALE DE LA FLOR Y TIENE SEMILLAS.' : '¡SÍ! NO ES FRUTO: ' + f[3] + '.' }; });
  } };
  var ABRIR = [['🍎', 'MANZANA', 'POCAS SEMILLAS NEGRAS EN EL CENTRO'], ['🍅', 'TOMATE', 'MUCHAS SEMILLAS CHIQUITAS'], ['🍊', 'NARANJA', 'ALGUNAS SEMILLAS BLANCAS (PEPITAS)'], ['🎃', 'ZAPALLO', 'MUCHAS SEMILLAS GRANDES Y CHATAS'], ['🍑', 'DURAZNO', 'UNA SOLA SEMILLA GRANDE: EL CAROZO']];
  M.abrir_fruto = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('f', 'Fruto', ABRIR.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var f = ABRIR[+(o.f || 0)] || ABRIR[0];
      return [{ vis: '<div class="md-emo">' + f[0] + '</div><p class="md-big">' + f[1] + '</p>', txt: 'CON UN ADULTO ABRIMOS UNA <b>' + f[1] + '</b>.' },
        { vis: '<div class="md-emo">🔪 ' + f[0] + '</div>', txt: 'LA CORTAMOS AL MEDIO CON CUIDADO.' },
        { vis: '<div class="md-emo">' + f[0] + ' 🌰</div>' + card(f[2]), txt: 'ADENTRO HAY <b>' + f[2] + '</b>.' },
        { vis: card('EL FRUTO <b>GUARDA LAS SEMILLAS</b>'), txt: 'TODOS LOS FRUTOS GUARDAN <b>SEMILLAS</b>. DE CADA SEMILLA PUEDE NACER UNA PLANTA NUEVA.' }]; });
  } };

  var VIAJE = [['🌬️', 'EL VIENTO', 'EL PANADERO', 'ES MUY LIVIANO Y TIENE PELITOS: <b>EL VIENTO</b> LO LLEVA LEJOS.'], ['🐕', 'PEGADAS A LOS ANIMALES', 'EL ABROJO', 'TIENE <b>PINCHES</b> Y SE PEGA AL PELO DE LOS PERROS.'], ['🐦', 'LOS ANIMALES QUE COMEN FRUTOS', 'LA SEMILLA DE MORA', 'LOS <b>PÁJAROS</b> COMEN EL FRUTO Y DEJAN LA SEMILLA EN OTRO LUGAR.'], ['🌊', 'EL AGUA', 'EL COCO', 'FLOTA Y EL <b>AGUA</b> LO LLEVA A OTRA PLAYA.']];
  M.viaje_semilla = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('v', 'Semilla', VIAJE.map(function (x, i) { return [i, x[2]]; }), 0), function (o) { var v = VIAJE[+(o.v || 0)] || VIAJE[0];
      return [{ vis: card('LAS SEMILLAS <b>VIAJAN</b> LEJOS DE LA PLANTA'), txt: 'SI TODAS LAS SEMILLAS CAEN AL LADO DE LA PLANTA, NO TIENEN LUGAR PARA CRECER. POR ESO <b>VIAJAN</b>.' },
        { vis: '<div class="md-emo">🌱</div><p class="md-big">' + v[2] + '</p>', txt: 'MIRAMOS ' + v[2] + '.' },
        { vis: '<div class="md-emo">' + v[0] + ' ➜ 🌱</div>', txt: v[3] },
        { vis: '<div class="md-emo">' + v[0] + ' ➜ 🌱</div>' + card('VIAJA CON <b>' + v[1] + '</b>'), txt: 'LLEGA A OTRO LUGAR Y ALLÍ PUEDE NACER UNA PLANTA NUEVA.' }]; });
  } };
  M.viaje_semilla_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var v = VIAJE[N.rot(VIAJE.length, u)];
      return { cons: '¿CÓMO VIAJA ' + v[2] + '?', html: '<div class="md-emo">🌱</div>', ops: mezclar(VIAJE.map(function (x) { return x[0] + ' ' + x[1]; })).slice(0, 4), ok: v[0] + ' ' + v[1], ayuda: '¿ES LIVIANA? ¿TIENE PINCHES? ¿ESTÁ ADENTRO DE UN FRUTO? ¿FLOTA?', bien: '¡SÍ! ' + v[3].replace(/<\/?b>/g, '') }; });
  } };

  var GAJO = [['✂️', 'CON UN ADULTO <b>CORTAMOS UN GAJO</b>: UN PEDACITO DE TALLO.'], ['🥛', 'LO PONEMOS EN UN VASO CON <b>AGUA</b>.'], ['〰️', 'DESPUÉS DE UNOS DÍAS <b>ECHA RAÍCES</b>.'], ['🪴', 'LO <b>PLANTAMOS</b> EN UNA MACETA CON TIERRA.'], ['🌿', 'CRECE UNA <b>PLANTA NUEVA</b>, ¡SIN SEMILLAS!']];
  M.gajo = { tipo: 'ejemplo', pasos: true, render: function (el, p) { fichasP(el, [['🌿', 'POTUS', GAJO, 'DE UN GAJO NACE UNA PLANTA NUEVA.']], 'Planta', function () { return 'PLANTA NUEVA <b>DE UN GAJO</b>'; }); } };
  M.gajo_x = { tipo: 'ejercicio', render: function (el, p, api) {
    ordenar(el, api, function () { return { cons: 'ORDENÁ LOS PASOS PARA HACER UNA PLANTA DE UN GAJO.', items: ['✂️ CORTO UN GAJO', '🥛 LO PONGO EN AGUA', '〰️ ECHA RAÍCES', '🪴 LO PLANTO'], bien: '¡MUY BIEN! ASÍ NACE UNA PLANTA SIN SEMILLAS.' }; });
  } };
  var PAPA = [['🥔', 'UNA <b>PAPA</b> VIEJA QUEDÓ GUARDADA MUCHOS DÍAS.'], ['🌱', 'LE SALEN <b>BROTES</b>: PUNTITAS QUE CRECEN.'], ['🕳️', 'LA <b>PLANTAMOS</b> EN LA TIERRA.'], ['🌿', 'CRECE UNA <b>PLANTA DE PAPA</b> NUEVA.'], ['🥔', 'ABAJO DE LA TIERRA SE FORMAN <b>PAPAS NUEVAS</b>.']];
  M.brote_papa = { tipo: 'ejemplo', pasos: true, render: function (el, p) { fichasP(el, [['🥔', 'PAPA', PAPA, 'LA PAPA NO NECESITA SEMILLAS PARA DAR UNA PLANTA NUEVA.']], 'Planta', function () { return 'PLANTA NUEVA <b>DE UN BROTE</b>'; }); } };
  var NACEPL = [['🌻', 'EL GIRASOL', 'DE UNA SEMILLA'], ['🫘', 'EL POROTO', 'DE UNA SEMILLA'], ['🍅', 'EL TOMATE', 'DE UNA SEMILLA'], ['🌿', 'EL POTUS', 'DE UN GAJO'], ['🥔', 'LA PAPA', 'DE UN BROTE'], ['🌹', 'EL ROSAL', 'DE UN GAJO']];
  M.sin_semilla_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var n = NACEPL[N.rot(NACEPL.length, u)];
      return { cons: 'EN ESTE EJEMPLO, ¿DE DÓNDE NACE LA PLANTA NUEVA DE ' + n[1] + '?', html: '<div class="md-emo">' + n[0] + '</div>', ops: ['DE UNA SEMILLA', 'DE UN GAJO', 'DE UN BROTE'], ok: n[2], ayuda: 'ACORDATE: EL POTUS Y EL ROSAL DE GAJOS, LA PAPA DE BROTES.', bien: '¡SÍ! ' + n[1] + ': ' + n[2] + '.' }; });
  } };

  var SEMI = [['🥤', 'BUSCAMOS UN <b>VASO</b> Y LE PONEMOS ALGODÓN O TIERRA.'], ['🫘', 'PONEMOS UN <b>POROTO</b> CONTRA EL BORDE DEL VASO.'], ['💧', 'LE ECHAMOS <b>UN POQUITO DE AGUA</b>: QUE QUEDE HÚMEDO, NO INUNDADO.'], ['☀️', 'LO DEJAMOS EN UN LUGAR CON <b>LUZ</b>.'], ['📝', 'CADA DÍA LO <b>MIRAMOS</b> Y <b>ANOTAMOS</b> LO QUE PASA.']];
  M.semillero = { tipo: 'ejemplo', pasos: true, render: function (el, p) { fichasP(el, [['🌱', 'SEMILLERO', SEMI, 'LA SEMILLA NECESITA AGUA, AIRE Y LUZ PARA CRECER.']], 'Semillero', function () { return '¡NUESTRO <b>SEMILLERO</b>!'; }); } };
  var SEMQ = [['¿CUÁNTA AGUA LE PONEMOS?', 'UN POQUITO, QUE QUEDE HÚMEDO', ['MUCHA, HASTA INUNDARLO', 'NADA DE AGUA']], ['¿DÓNDE DEJAMOS EL SEMILLERO?', 'EN UN LUGAR CON LUZ', ['ADENTRO DE UN CAJÓN', 'EN LA HELADERA']], ['¿QUÉ HACEMOS CADA DÍA?', 'LO MIRAMOS Y ANOTAMOS', ['LO DAMOS VUELTA', 'LO TAPAMOS']], ['¿QUÉ SEMILLA PODEMOS USAR?', 'UN POROTO', ['UNA PIEDRITA', 'UN BOTÓN']]];
  M.semillero_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = SEMQ[N.rot(SEMQ.length, u)];
      return { cons: q[0], html: '<div class="md-emo">🥤🌱</div>', ops: mezclar([q[1]].concat(q[2])), ok: q[1], ayuda: 'LA SEMILLA NECESITA AGUA (POCA), AIRE Y LUZ.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };
  var REGSEM = [[1, '🫘', 'PUSE EL POROTO'], [3, '🫘💧', 'EL POROTO SE HINCHÓ'], [5, '〰️', 'LE SALIÓ UNA RAÍZ'], [7, '🌱', 'SALIÓ UN TALLITO'], [10, '🌿', 'TIENE DOS HOJAS']];
  function regT(k) { return '<table class="md-reg"><tr><th>DÍA</th><th>DIBUJO</th><th>QUÉ PASÓ</th></tr>' + REGSEM.map(function (r, i) { return '<tr class="' + (i === k - 1 ? 'on' : '') + '"><td>' + r[0] + '</td><td>' + (i < k ? r[1] : '') + '</td><td>' + (i < k ? r[2] : '') + '</td></tr>'; }).join('') + '</table>'; }
  M.registro_semillero = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: regT(0), txt: 'TOMI ANOTA EN UNA <b>TABLA</b> LO QUE VE EN SU SEMILLERO.' }];
      REGSEM.forEach(function (r, i) { P.push({ vis: regT(i + 1), txt: 'DÍA ' + r[0] + ': <b>' + r[2] + '</b>.' }); });
      P.push({ vis: regT(5) + card('ANOTANDO VEMOS <b>CÓMO CRECE</b>'), txt: 'CON LA TABLA VEMOS QUE PRIMERO SALE LA RAÍZ Y DESPUÉS EL TALLO Y LAS HOJAS.' });
      return P; });
  } };
  M.registro_semillero_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var r = REGSEM[N.rot(REGSEM.length, u)];
      return { cons: 'MIRÁ LA TABLA DE TOMI. ¿QUÉ PASÓ EL <b>DÍA ' + r[0] + '</b>?', html: regT(5).replace(/<td>[^<]*<\/td><\/tr>/g, '<td>?</td></tr>'), ops: mezclar([r[2]].concat(mezclar(REGSEM.filter(function (x) { return x !== r; }).map(function (x) { return x[2]; })).slice(0, 2))), ok: r[2], ayuda: 'MIRÁ EL DIBUJO DE ESE DÍA.', bien: '¡SÍ! EL DÍA ' + r[0] + ' ' + r[2] + '.' }; });
  } };

  // ============ EL CUERPO Y EL AMBIENTE (Naturales 2, misión 4): partes que ayudan, plantas de lugares secos y húmedos, ambientes ============
  var ADAPT = [['🦆', 'PATO', '🦶', 'PATAS CON PIEL ENTRE LOS DEDOS', 'NADAR: LAS USA COMO REMOS'], ['🐦', 'HORNERO', '🥢', 'PICO FINO', 'COMER BICHITOS'], ['🐦', 'PICAFLOR', '📏', 'PICO LARGO Y FINITO', 'TOMAR EL NÉCTAR DE LAS FLORES'], ['🦅', 'CÓNDOR', '🪝', 'PICO EN GANCHO', 'DESGARRAR LA CARNE'], ['🐆', 'YAGUARETÉ', '🐾', 'GARRAS FILOSAS', 'ATRAPAR A SUS PRESAS'], ['🦙', 'GUANACO', '🧶', 'LANA GRUESA', 'ABRIGARSE DEL FRÍO']];
  M.adaptacion = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Animal', ADAPT.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var a = ADAPT[+(o.a || 0)] || ADAPT[0];
      return [{ vis: '<div class="md-emo">' + a[0] + '</div><p class="md-big">' + a[1] + '</p>', txt: 'MIRAMOS EL CUERPO DEL <b>' + a[1] + '</b>.' },
        { vis: '<div class="md-emo">' + a[0] + ' 🔍 ' + a[2] + '</div>', txt: 'TIENE <b>' + a[3] + '</b>.' },
        { vis: '<div class="md-emo">' + a[0] + ' ' + a[2] + '</div>' + card('SIRVE PARA <b>' + a[4] + '</b>'), txt: 'LE SIRVE PARA <b>' + a[4] + '</b>. ¡SU CUERPO LO AYUDA A VIVIR DONDE VIVE!' }]; });
  } };
  M.adaptacion_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var i = N.rot(ADAPT.length, u), a = ADAPT[i], ops = mezclar([a[4]].concat(mezclar(ADAPT.filter(function (x, j) { return j !== i; }).map(function (x) { return x[4]; })).slice(0, 2)));
      return { cons: 'EL ' + a[1] + ' TIENE <b>' + a[3] + '</b>. ¿PARA QUÉ LE SIRVE?', html: '<div class="md-emo">' + a[0] + ' ' + a[2] + '</div>', ops: ops, ok: a[4], ayuda: 'PENSÁ QUÉ HACE ESE ANIMAL Y DÓNDE VIVE.', bien: '¡SÍ! LE SIRVE PARA ' + a[4] + '.' }; });
  } };
  var PLSECA = [['🌵', 'TALLO GRUESO', 'GUARDA EL <b>AGUA</b> COMO UNA BOTELLA.'], ['📍', 'ESPINAS', 'EN VEZ DE HOJAS TIENE <b>ESPINAS</b>: ASÍ PIERDE MENOS AGUA Y NADIE LO COME.'], ['〰️', 'RAÍCES LARGAS', 'SUS <b>RAÍCES</b> BUSCAN EL AGUA EN LA TIERRA.']];
  M.planta_seca = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🏜️</div><p class="md-big">DESIERTO</p>', txt: 'EN EL <b>DESIERTO</b> CASI NO LLUEVE. ¿CÓMO VIVE UNA PLANTA AHÍ?' }];
      PLSECA.forEach(function (x, k) { P.push({ vis: '<div class="md-emo">🌵</div>' + card(PLSECA.slice(0, k + 1).map(function (q) { return q[0] + ' ' + q[1]; }).join(' · ')), txt: x[2] }); });
      P.push({ vis: '<div class="md-emo">🌵</div>' + card('EL <b>CACTUS</b> AGUANTA MUCHO SIN LLUVIA'), txt: 'POR ESO EL CACTUS NECESITA <b>POCA AGUA</b>.' });
      return P; });
  } };
  var AGUAPL = [['🌵', 'EL CACTUS', 'POCA AGUA'], ['🌱', 'LA SUCULENTA', 'POCA AGUA'], ['🌿', 'EL HELECHO', 'MUCHA AGUA'], ['🍃', 'EL CAMALOTE', 'MUCHA AGUA'], ['🌴', 'LA PALMERA DE LA SELVA', 'MUCHA AGUA']];
  M.agua_planta_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var a = AGUAPL[N.rot(AGUAPL.length, u)];
      return { cons: '¿' + a[1] + ' NECESITA MUCHA AGUA O POCA?', html: '<div class="md-emo">' + a[0] + '</div>', ops: ['MUCHA AGUA', 'POCA AGUA'], ok: a[2], ayuda: 'PENSÁ DÓNDE VIVE: ¿LLUEVE MUCHO O CASI NADA?', bien: '¡SÍ! ' + a[1] + ' NECESITA ' + a[2] + '.' }; });
  } };
  var PLHUM = [['🌴', 'SELVA', 'EN LA <b>SELVA</b> LLUEVE MUCHO Y HACE CALOR.', 'LAS PLANTAS TIENEN <b>HOJAS GRANDES</b> Y CRECEN MUY ALTAS PARA BUSCAR LA LUZ.'], ['🍃', 'RÍO', 'EN EL <b>RÍO</b> HAY AGUA TODO EL TIEMPO.', 'EL <b>CAMALOTE</b> TIENE HOJAS CON GLOBITOS DE AIRE Y <b>FLOTA</b>.'], ['🌿', 'BOSQUE HÚMEDO', 'EN EL <b>BOSQUE HÚMEDO</b> HAY SOMBRA Y MUCHA HUMEDAD.', 'LOS <b>HELECHOS</b> VIVEN A LA SOMBRA, EN LA TIERRA MOJADA.']];
  M.planta_humeda = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('l', 'Lugar', PLHUM.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var l = PLHUM[+(o.l || 0)] || PLHUM[0];
      return [{ vis: '<div class="md-emo">💧🌧️</div><p class="md-big">' + l[1] + '</p>', txt: l[2] }, { vis: '<div class="md-emo">' + l[0] + '</div>', txt: l[3] }, { vis: '<div class="md-emo">' + l[0] + '</div>' + card('PLANTA DE LUGAR <b>HÚMEDO</b>: NECESITA MUCHA AGUA'), txt: 'LAS PLANTAS DE LUGARES HÚMEDOS NECESITAN <b>MUCHA AGUA</b>.' }]; });
  } };
  var QPL = [['TIENE ESPINAS Y GUARDA AGUA EN SU TALLO.', 'CACTUS'], ['FLOTA EN EL RÍO CON HOJAS INFLADAS.', 'CAMALOTE'], ['VIVE A LA SOMBRA EN LA TIERRA MOJADA.', 'HELECHO'], ['VIVE EN EL DESIERTO Y CASI NO NECESITA AGUA.', 'CACTUS']];
  M.planta_lugar_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = QPL[N.rot(QPL.length, u)];
      return { cons: 'ESTA PLANTA ' + q[0] + ' ¿QUÉ PLANTA ES?', html: '', ops: ['🌵 CACTUS', '🍃 CAMALOTE', '🌿 HELECHO'], ok: { CACTUS: '🌵 CACTUS', CAMALOTE: '🍃 CAMALOTE', HELECHO: '🌿 HELECHO' }[q[1]], ayuda: 'PENSÁ SI VIVE EN UN LUGAR SECO O HÚMEDO.', bien: '¡SÍ! ES EL ' + q[1] + '.' }; });
  } };
  var CMUEVE = [['🐸', 'RANA', 'PATAS DE ATRÁS LARGAS Y FUERTES', 'SALTA'], ['🐟', 'PEZ', 'ALETAS Y COLA', 'NADA'], ['🐦', 'GOLONDRINA', 'ALAS Y PLUMAS', 'VUELA'], ['🦤', 'ÑANDÚ', 'PATAS LARGAS (SUS ALAS SON CORTITAS)', 'CORRE'], ['🐍', 'VÍBORA', 'CUERPO LARGO SIN PATAS', 'REPTA'], ['🐒', 'MONO', 'BRAZOS LARGOS Y COLA', 'TREPA']];
  M.cuerpo_mueve = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Animal', CMUEVE.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var a = CMUEVE[+(o.a || 0)] || CMUEVE[0];
      return [{ vis: '<div class="md-emo">' + a[0] + '</div><p class="md-big">' + a[1] + '</p>', txt: '¿CÓMO SE MUEVE ' + (a[1] === 'RANA' || a[1] === 'GOLONDRINA' || a[1] === 'VÍBORA' ? 'LA ' : 'EL ') + a[1] + '?' },
        { vis: '<div class="md-emo">' + a[0] + ' 🔍</div>' + card(a[2]), txt: 'MIRAMOS SU CUERPO: TIENE <b>' + a[2] + '</b>.' },
        { vis: '<div class="md-emo">' + a[0] + ' 💨</div>' + card('<b>' + a[3] + '</b>'), txt: 'CON ESE CUERPO <b>' + a[3] + '</b>. CADA CUERPO SIRVE PARA MOVERSE DE UNA FORMA.' }]; });
  } };
  M.cuerpo_mueve_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var a = CMUEVE[N.rot(CMUEVE.length, u)], ops = mezclar([a[3]].concat(mezclar(['SALTA', 'NADA', 'VUELA', 'CORRE', 'REPTA', 'TREPA'].filter(function (x) { return x !== a[3]; })).slice(0, 2)));
      return { cons: 'UN ANIMAL TIENE <b>' + a[2] + '</b>. ¿CÓMO SE MUEVE?', html: '', ops: ops, ok: a[3], ayuda: 'PENSÁ PARA QUÉ SIRVE ESA PARTE DEL CUERPO.', bien: '¡SÍ! ES ' + (a[1] === 'RANA' || a[1] === 'GOLONDRINA' || a[1] === 'VÍBORA' ? 'LA ' : 'EL ') + a[1] + ': ' + a[3] + '.' }; });
  } };
  var AMBA = [['🌴', 'SELVA', 'HACE <b>CALOR</b> Y LLUEVE MUCHO.', ['🦜 TUCÁN', '🐆 YAGUARETÉ', '🐒 MONO']], ['🏔️', 'MONTAÑA', 'HACE <b>FRÍO</b> Y HAY VIENTO.', ['🦅 CÓNDOR', '🦙 GUANACO', '🐁 CHINCHILLA']], ['🌊', 'MAR', 'HAY <b>AGUA SALADA</b> Y FRÍA EN EL SUR.', ['🐧 PINGÜINO', '🐋 BALLENA', '🦭 LOBO MARINO']], ['🌾', 'LLANURA', 'ES <b>PLANA</b>, CON PASTOS.', ['🦤 ÑANDÚ', '🦫 VIZCACHA', '🦉 LECHUCITA']]];
  M.ambientes_arg = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Ambiente', AMBA.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var a = AMBA[+(o.a || 0)] || AMBA[0];
      return [{ vis: '<div class="md-emo">' + a[0] + '</div><p class="md-big">' + a[1] + '</p>', txt: 'UN <b>AMBIENTE</b> ES EL LUGAR DONDE VIVEN PLANTAS Y ANIMALES. ESTE ES LA <b>' + a[1] + '</b>.' },
        { vis: '<div class="md-emo">' + a[0] + '</div>' + card(a[2]), txt: 'EN LA ' + a[1] + ' ' + a[2] },
        { vis: '<div class="md-emo">' + a[0] + '</div>' + card(a[3].join(' · ')), txt: 'ALLÍ VIVEN ' + a[3].map(function (x) { return x.split(' ').slice(1).join(' '); }).join(', ') + '.' },
        { vis: card('LA ARGENTINA TIENE <b>MUCHOS AMBIENTES</b>'), txt: 'CADA ANIMAL VIVE EN EL AMBIENTE QUE LE SIRVE.' }]; });
  } };
  M.ambientes_arg_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var a = pick(AMBA), an = pick(a[3]);
      return { cons: '¿DÓNDE VIVE ' + an.split(' ').slice(1).join(' ') + '?', html: '<div class="md-emo">' + an.split(' ')[0] + '</div>', ops: mezclar(AMBA.map(function (x) { return x[1]; })), ok: a[1], ayuda: 'PENSÁ SI NECESITA CALOR, FRÍO, AGUA O PASTOS.', bien: '¡SÍ! VIVE EN LA ' + a[1] + '.' }; });
  } };
  M.comparar_amb = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var PARES = [[0, 1], [2, 3], [0, 2]];
    escena(el, sel('c', 'Comparar', PARES.map(function (x, i) { return [i, AMBA[x[0]][1] + ' Y ' + AMBA[x[1]][1]]; }), 0), function (o) { var pr = PARES[+(o.c || 0)] || PARES[0], A = AMBA[pr[0]], B = AMBA[pr[1]], tab = function (k) { return '<table class="md-reg"><tr><th></th><th>' + A[0] + ' ' + A[1] + '</th><th>' + B[0] + ' ' + B[1] + '</th></tr>' + (k >= 1 ? '<tr><td>¿CÓMO ES?</td><td>' + A[2].replace(/<\/?b>/g, '') + '</td><td>' + B[2].replace(/<\/?b>/g, '') + '</td></tr>' : '') + (k >= 2 ? '<tr><td>ANIMALES</td><td>' + A[3].join('<br>') + '</td><td>' + B[3].join('<br>') + '</td></tr>' : '') + '</table>'; };
      return [{ vis: tab(0), txt: 'VAMOS A <b>COMPARAR</b> DOS AMBIENTES.' }, { vis: tab(1), txt: 'PRIMERO, ¿CÓMO ES CADA LUGAR?' }, { vis: tab(2), txt: 'DESPUÉS, ¿QUÉ ANIMALES VIVEN?' }, { vis: tab(2) + card('<b>SON DISTINTOS</b> Y TIENEN ANIMALES DISTINTOS'), txt: 'CADA AMBIENTE ES DISTINTO, Y SUS ANIMALES TAMBIÉN.' }]; });
  } };
  M.comparar_amb_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var a = AMBA[N.rot(AMBA.length, u)];
      return { cons: '¿EN QUÉ AMBIENTE ' + a[2].replace(/<\/?b>/g, '').replace('.', '?'), html: '<div class="md-emo">❓</div>', ops: mezclar(AMBA.map(function (x) { return x[0] + ' ' + x[1]; })), ok: a[0] + ' ' + a[1], ayuda: 'SELVA: CALOR Y LLUVIA. MONTAÑA: FRÍO. MAR: AGUA SALADA. LLANURA: PLANA.', bien: '¡SÍ! EN LA ' + a[1] + '.' }; });
  } };

  // ============ EL CALOR CAMBIA LAS COSAS (Naturales 2, misión 5): calentar, derretir, congelar, evaporar, condensar y cocinar ============
  var CALEN = [['🍫', 'CHOCOLATE', '☀️', 'AL SOL', 'SE PONE <b>BLANDITO</b> Y SE DERRITE'], ['🧈', 'MANTECA', '🍳', 'EN LA SARTÉN CALIENTE', 'SE <b>DERRITE</b> Y QUEDA LÍQUIDA'], ['🕯️', 'VELA', '🔥', 'CERCA DE LA LLAMA', 'LA CERA SE <b>DERRITE</b> Y CAE EN GOTAS'], ['🍦', 'HELADO', '🌞', 'UN DÍA DE CALOR', 'SE <b>DERRITE</b> Y CHORREA']];
  M.calentar = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Cosa', CALEN.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var c = CALEN[+(o.c || 0)] || CALEN[0];
      return [{ vis: '<div class="md-emo">' + c[0] + '</div><p class="md-big">' + c[1] + '</p>', txt: 'TENEMOS ' + (c[1] === 'VELA' || c[1] === 'MANTECA' ? 'UNA ' : 'UN ') + '<b>' + c[1] + '</b> DURA.' },
        { vis: '<div class="md-emo">' + c[0] + ' ' + c[2] + '</div>', txt: 'LO PONEMOS <b>' + c[3] + '</b>: RECIBE <b>CALOR</b>.' },
        { vis: '<div class="md-emo">' + c[0] + ' ' + c[2] + ' ➜ 🫠</div>' + card(c[4].replace(/<\/?b>/g, '')), txt: c[4] + '. ¡EL CALOR LO CAMBIÓ!' }]; });
  } };
  M.calentar_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var c = CALEN[N.rot(CALEN.length, u)];
      return { cons: '¿QUÉ LE PASA ' + (c[1] === 'VELA' || c[1] === 'MANTECA' ? 'A LA ' : 'AL ') + c[1] + ' ' + c[3] + '?', html: '<div class="md-emo">' + c[0] + ' ' + c[2] + '</div>', ops: ['SE DERRITE', 'SE PONE MÁS DURO', 'NO LE PASA NADA'], ok: 'SE DERRITE', ayuda: 'EL CALOR ABLANDA Y DERRITE ALGUNAS COSAS.', bien: '¡SÍ! ' + c[4].replace(/<\/?b>/g, '') + '.' }; });
  } };
  var DERCON = { derretir: [['🧊', 'UN CUBITO DE HIELO ES <b>SÓLIDO</b>: TIENE FORMA PROPIA.'], ['☀️', 'LO DEJAMOS AL SOL: RECIBE <b>CALOR</b>.'], ['💧', 'SE HACE <b>AGUA LÍQUIDA</b>: SE <b>DERRITIÓ</b>.']], congelar: [['💧', 'EN LA CUBETERA PONEMOS <b>AGUA LÍQUIDA</b>.'], ['❄️', 'LA PONEMOS EN EL FREEZER: HACE MUCHO <b>FRÍO</b>.'], ['🧊', 'AL OTRO DÍA ES <b>HIELO</b>: SE <b>SOLIDIFICÓ</b>.']] };
  M.derretir_congelar = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    fichasP(el, [['💧', 'DERRETIR', DERCON.derretir, 'CON CALOR, LO SÓLIDO SE HACE LÍQUIDO.'], ['🧊', 'SOLIDIFICAR', DERCON.congelar, 'CON FRÍO, LO LÍQUIDO SE HACE SÓLIDO.']], 'Cambio', function (c) { return c[1] === 'DERRETIR' ? '🧊 + 🔥 = 💧' : '💧 + ❄️ = 🧊'; });
  } };
  var DERCX = [['🧊 ➜ 💧', 'UN CUBITO AL SOL SE HIZO AGUA.', 'CALOR'], ['💧 ➜ 🧊', 'EL AGUA EN EL FREEZER SE HIZO HIELO.', 'FRÍO'], ['🍦 ➜ 💧', 'EL HELADO SE DERRITIÓ.', 'CALOR'], ['🧃 ➜ 🧊', 'EL JUGO EN EL CONGELADOR SE HIZO HELADO DE PALITO.', 'FRÍO'], ['🧈 ➜ 💧', 'LA MANTECA SE DERRITIÓ EN LA SARTÉN.', 'CALOR']];
  M.derretir_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var d = DERCX[N.rot(DERCX.length, u)];
      return { cons: d[1] + ' ¿HUBO CALOR O FRÍO?', html: '<div class="md-emo">' + d[0] + '</div>', ops: ['🔥 CALOR', '❄️ FRÍO'], ok: d[2] === 'CALOR' ? '🔥 CALOR' : '❄️ FRÍO', ayuda: 'PARA DERRETIR HACE FALTA CALOR; PARA CONGELAR, FRÍO.', bien: '¡SÍ! HUBO ' + d[2] + '.' }; });
  } };
  var EVAP = [['🌧️', 'DESPUÉS DE LA LLUVIA QUEDA UN <b>CHARCO</b> EN EL PATIO.'], ['☀️', 'SALE EL SOL Y LO <b>CALIENTA</b>.'], ['〰️', 'EL AGUA SE HACE <b>VAPOR</b>, QUE NO SE VE, Y SUBE AL AIRE.'], ['🫥', 'A LA TARDE EL CHARCO <b>YA NO ESTÁ</b>: SE <b>EVAPORÓ</b>.']];
  var OLLA = [['🍲', 'PONEMOS UNA OLLA CON AGUA AL FUEGO.'], ['🔥', 'EL AGUA SE CALIENTA MUCHO Y <b>HIERVE</b>.'], ['♨️', 'SALE <b>VAPOR</b> PARA ARRIBA.'], ['📉', 'SI LA DEJAMOS MUCHO, QUEDA <b>MENOS AGUA</b>: SE EVAPORÓ.']];
  M.evaporar = { tipo: 'ejemplo', pasos: true, render: function (el, p) { fichasP(el, [['♨️', 'EL CHARCO', EVAP, 'EL AGUA NO DESAPARECE: SE HACE VAPOR Y VA AL AIRE.'], ['♨️', 'LA OLLA', OLLA, 'CON MUCHO CALOR EL AGUA SE HACE VAPOR.']], 'Ejemplo', function () { return '<b>EVAPORAR</b>: 💧 + 🔥 = ♨️ VAPOR'; }); } };
  var COND = [['🍲', 'LA OLLA CON TAPA', [['♨️', 'EL AGUA HIERVE Y SALE <b>VAPOR</b>.'], ['🫕', 'EL VAPOR TOCA LA <b>TAPA</b>, QUE ESTÁ MÁS FRÍA.'], ['💦', 'EN LA TAPA APARECEN <b>GOTITAS</b>.']], 'EL VAPOR SE HIZO AGUA OTRA VEZ.'], ['🪞', 'EL ESPEJO DEL BAÑO', [['🚿', 'NOS DUCHAMOS CON AGUA CALIENTE Y SE LLENA DE <b>VAPOR</b>.'], ['🪞', 'EL VAPOR TOCA EL <b>ESPEJO FRÍO</b>.'], ['💦', 'EL ESPEJO SE EMPAÑA: TIENE <b>GOTITAS</b>.']], 'EL VAPOR SE CONDENSÓ EN EL ESPEJO.'], ['🥤', 'EL VASO CON HIELO', [['🧊', 'SERVIMOS AGUA CON HIELO EN UN VASO.'], ['🌬️', 'EL VAPOR DEL AIRE TOCA EL VASO <b>FRÍO</b>.'], ['💦', 'POR AFUERA DEL VASO APARECEN <b>GOTITAS</b>.']], 'NO SE SALIÓ: ES VAPOR DEL AIRE QUE SE CONDENSÓ.']];
  M.condensar = { tipo: 'ejemplo', pasos: true, render: function (el, p) { fichasP(el, COND, 'Ejemplo', function () { return '<b>CONDENSAR</b>: ♨️ + ❄️ = 💦 GOTITAS'; }); } };
  var ECX = [['💦', 'EL VIDRIO DEL BAÑO SE LLENÓ DE GOTITAS DESPUÉS DE LA DUCHA.', 'CONDENSAR'], ['🫥', 'EL CHARCO DESAPARECIÓ EN UN DÍA DE SOL.', 'EVAPORAR'], ['♨️', 'DE LA PAVA QUE HIERVE SALE VAPOR.', 'EVAPORAR'], ['🫕', 'LA TAPA DE LA OLLA TIENE GOTITAS.', 'CONDENSAR'], ['👕', 'LA ROPA MOJADA SE SECÓ AL SOL.', 'EVAPORAR'], ['🥤', 'EL VASO CON HIELO TIENE GOTITAS AFUERA.', 'CONDENSAR']];
  M.evap_cond_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = ECX[N.rot(ECX.length, u)];
      return { cons: q[1] + ' ¿ES EVAPORAR O CONDENSAR?', html: '<div class="md-emo">' + q[0] + '</div>', ops: ['EVAPORAR ♨️', 'CONDENSAR 💦'], ok: q[2] === 'EVAPORAR' ? 'EVAPORAR ♨️' : 'CONDENSAR 💦', ayuda: 'SI EL AGUA SE VA AL AIRE, SE EVAPORA. SI APARECEN GOTITAS EN ALGO FRÍO, SE CONDENSA.', bien: '¡SÍ! ES ' + q[2] + '.' }; });
  } };
  M.gotitas_x = { tipo: 'ejercicio', render: function (el, p, api) {
    ordenar(el, api, function () { return { cons: 'ORDENÁ CÓMO SE FORMAN LAS GOTITAS EN LA TAPA.', items: ['🔥 EL AGUA HIERVE', '♨️ SALE VAPOR', '🫕 EL VAPOR TOCA LA TAPA FRÍA', '💦 APARECEN GOTITAS'], bien: '¡MUY BIEN! EL VAPOR SE CONDENSÓ.' }; });
  } };
  var COCI = [['🥚', 'HUEVO', 'CRUDO ES <b>LÍQUIDO</b> Y TRANSPARENTE', '🍳', 'COCIDO ES <b>DURO</b> Y BLANCO'], ['🍞', 'PAN', 'ES <b>BLANDO</b>', '🍞🔥', 'TOSTADO ES <b>DURO Y CROCANTE</b>: UNA TOSTADA'], ['🥔', 'PAPA', 'CRUDA ES <b>DURA</b>', '🍲', 'HERVIDA ES <b>BLANDA</b>'], ['🍝', 'FIDEOS', 'SECOS SON <b>DUROS</b> Y SE QUIEBRAN', '♨️', 'HERVIDOS SON <b>BLANDOS</b> Y SE DOBLAN']];
  M.cocinar = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Alimento', COCI.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var c = COCI[+(o.c || 0)] || COCI[0];
      return [{ vis: '<div class="md-emo">' + c[0] + '</div>' + card('ANTES: ' + c[2].replace(/<\/?b>/g, '')), txt: 'EL <b>' + c[1] + '</b> ' + c[2] + '.' }, { vis: '<div class="md-emo">' + c[0] + ' 🔥</div>', txt: 'LO <b>COCINAMOS</b>: RECIBE CALOR.' }, { vis: '<div class="md-emo">' + c[3] + '</div>' + card('DESPUÉS: ' + c[4].replace(/<\/?b>/g, '')), txt: 'AHORA ' + c[4] + '. ¡COCINAR CAMBIA LA COMIDA!' }]; });
  } };
  M.cocinar_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var c = pick(COCI), ok = c[4].replace(/<\/?b>/g, ''), ops = mezclar([ok].concat(mezclar(COCI.filter(function (x) { return x !== c; }).map(function (x) { return x[4].replace(/<\/?b>/g, ''); })).slice(0, 2)));
      return { cons: '¿CÓMO QUEDA ' + (c[1] === 'PAPA' ? 'LA ' : c[1] === 'FIDEOS' ? 'LOS ' : 'EL ') + c[1] + ' AL COCINARLO?', html: '<div class="md-emo">' + c[0] + ' 🔥</div>', ops: ops, ok: ok, ayuda: 'PENSÁ CÓMO ES ANTES Y CÓMO LO COMEMOS.', bien: '¡SÍ! ' + ok + '.' }; });
  } };
  var VUELVE = [['🧊', 'HIELO QUE SE DERRITE', true, 'SI LO PONEMOS EN EL FREEZER, <b>VUELVE</b> A SER HIELO.'], ['💧', 'AGUA QUE SE CONGELA', true, 'SI LA SACAMOS AL SOL, <b>VUELVE</b> A SER AGUA.'], ['🍳', 'HUEVO FRITO', false, 'AUNQUE SE ENFRÍE, <b>NO VUELVE</b> A SER CRUDO.'], ['🍞', 'PAN TOSTADO', false, 'LA TOSTADA <b>NO VUELVE</b> A SER PAN.'], ['📄', 'PAPEL QUEMADO', false, 'LA CENIZA <b>NO VUELVE</b> A SER PAPEL.']];
  M.vuelve_atras = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Cambio', VUELVE.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var v = VUELVE[+(o.c || 0)] || VUELVE[0];
      return [{ vis: '<div class="md-emo">' + v[0] + '</div><p class="md-big">' + v[1] + '</p>', txt: '¿ESTE CAMBIO PUEDE <b>VOLVER ATRÁS</b>?' }, { vis: '<div class="md-emo">' + v[0] + ' ' + (v[2] ? '🔄' : '🚫') + '</div>', txt: v[3] }, { vis: card(v[2] ? '🔄 <b>SÍ VUELVE</b> ATRÁS' : '🚫 <b>NO VUELVE</b> ATRÁS', v[2] ? '' : 'mal'), txt: v[2] ? 'DERRETIR Y CONGELAR SON CAMBIOS QUE <b>VUELVEN</b>.' : 'COCINAR Y QUEMAR SON CAMBIOS QUE <b>NO VUELVEN</b>.' }]; });
  } };
  M.vuelve_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var v = VUELVE[N.rot(VUELVE.length, u)];
      return { cons: '<b>' + v[1] + '</b>: ¿PUEDE VOLVER ATRÁS?', html: '<div class="md-emo">' + v[0] + '</div>', ops: ['🔄 SÍ VUELVE', '🚫 NO VUELVE'], ok: v[2] ? '🔄 SÍ VUELVE' : '🚫 NO VUELVE', ayuda: 'DERRETIR Y CONGELAR VUELVEN. COCINAR Y QUEMAR NO.', bien: '¡SÍ! ' + v[3].replace(/<\/?b>/g, '') }; });
  } };

  // ============ LAS FUERZAS Y LOS IMANES (Naturales 2, misión 6): empujar, tirar, fuerte y suave, rozamiento e imanes ============
  function pistaF(obj, x, flecha, quien, piso) { var W = 520, s = '<svg viewBox="0 0 ' + W + ' 140" class="md-svg">' + '<rect x="0" y="100" width="' + W + '" height="40" fill="' + (piso || '#D7CCC8') + '"/>';
    if (quien) s += '<text x="' + quien[0] + '" y="96" font-size="54" text-anchor="middle">' + quien[1] + '</text>';
    s += '<text x="' + x + '" y="98" font-size="46" text-anchor="middle">' + obj + '</text>';
    if (flecha) s += '<line x1="' + flecha[0] + '" y1="40" x2="' + flecha[1] + '" y2="40" stroke="#E65100" stroke-width="6" marker-end="url(#fl)"/><defs><marker id="fl" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#E65100"/></marker></defs>';
    return s + '</svg>'; }
  var ET = [['EMPUJAR', '🛒', 'EL CHANGUITO', [[200, 200, null, [130, '🧒'], 'TOMI ESTÁ ATRÁS DEL CHANGUITO.'], [200, 200, [200, 300], [130, '🧒'], 'LO <b>EMPUJA</b>: HACE FUERZA HACIA ADELANTE.'], [400, 400, null, [330, '🧒'], 'EL CHANGUITO <b>SE ALEJA</b> DE TOMI.']]], ['TIRAR', '📦', 'LA CAJA CON SOGA', [[380, 380, null, [130, '🧒'], 'TOMI TIENE UNA SOGA ATADA A UNA CAJA.'], [380, 380, [300, 200], [130, '🧒'], 'TIRA DE LA SOGA: HACE FUERZA HACIA ÉL.'], [220, 220, null, [130, '🧒'], 'LA CAJA <b>SE ACERCA</b> A TOMI.']]]];
  M.empujar_tirar = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Fuerza', ET.map(function (x, i) { return [i, x[0]]; }), 0), function (o) { var c = ET[+(o.c || 0)] || ET[0];
      return c[3].map(function (s) { return { vis: pistaF(c[1], s[0], s[2], s[3]), txt: s[4] }; }).concat([{ vis: card(c[0] === 'EMPUJAR' ? '<b>EMPUJAR</b>: LO ALEJO DE MÍ' : '<b>TIRAR</b>: LO ACERCO A MÍ'), txt: 'EMPUJAR Y TIRAR SON <b>FUERZAS</b>: CON ELLAS MOVEMOS LAS COSAS.' }]); });
  } };
  var ETX = [['🚪', 'CERRÁS UNA PUERTA ALEJÁNDOLA CON LA MANO.', 'EMPUJAR'], ['🗄️', 'ABRÍS UN CAJÓN LLEVÁNDOLO HACIA VOS.', 'TIRAR'], ['🎠', 'MOVÉS LA HAMACA DESDE ATRÁS.', 'EMPUJAR'], ['🐕', 'LLEVÁS AL PERRO CON LA CORREA HACIA VOS.', 'TIRAR'], ['🛒', 'LLEVÁS EL CHANGUITO DEL SÚPER HACIA ADELANTE.', 'EMPUJAR'], ['🪢', 'JUGÁS A LA CINCHADA CON UNA SOGA.', 'TIRAR']];
  M.empujar_tirar_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = ETX[N.rot(ETX.length, u)];
      return { cons: q[1] + ' ¿EMPUJÁS O TIRÁS?', html: '<div class="md-emo">' + q[0] + '</div>', ops: ['👐 EMPUJO', '🤲 TIRO'], ok: q[2] === 'EMPUJAR' ? '👐 EMPUJO' : '🤲 TIRO', ayuda: 'SI LO ALEJÁS DE VOS, EMPUJÁS. SI LO ACERCÁS A VOS, TIRÁS.', bien: '¡SÍ! ' + (q[2] === 'EMPUJAR' ? 'LO ALEJÁS: EMPUJÁS.' : 'LO ACERCÁS: TIRÁS.') }; });
  } };
  M.fuerza_mueve = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [{ vis: pistaF('⚽', 220, null, null, '#A5D6A7'), txt: 'UNA PELOTA ESTÁ <b>QUIETA</b> EN EL PASTO.' },
      { vis: pistaF('⚽', 220, null, null, '#A5D6A7') + card('⏳ PASA EL TIEMPO… SIGUE QUIETA'), txt: 'SI NADIE LA TOCA, <b>NO SE MUEVE</b> SOLA.' },
      { vis: pistaF('⚽', 220, [150, 260], [150, '🦵'], '#A5D6A7'), txt: 'TOMI LE DA UNA <b>PATADA</b>: LE HACE FUERZA.' },
      { vis: pistaF('⚽', 440, null, [150, '🧒'], '#A5D6A7'), txt: '¡AHORA SE MUEVE! PARA MOVER ALGO HACE FALTA UNA <b>FUERZA</b>.' },
      { vis: card('🌬️ EL VIENTO TAMBIÉN EMPUJA'), txt: 'NO SOLO LAS PERSONAS: EL <b>VIENTO</b> Y EL <b>AGUA</b> TAMBIÉN HACEN FUERZA Y MUEVEN COSAS.' }]; });
  } };
  M.patada = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var NV = [['SUAVE', 170, 'DESPACIO', 'CERCA'], ['MEDIANA', 300, 'MÁS RÁPIDO', 'MÁS LEJOS'], ['FUERTE', 460, 'MUY RÁPIDO', 'MUY LEJOS']];
    escena(el, sel('f', 'Patada', NV.map(function (x, i) { return [i, x[0]]; }), 0), function (o) { var n = NV[+(o.f || 0)] || NV[0];
      return [{ vis: pistaF('⚽', 110, null, [60, '🧒'], '#A5D6A7'), txt: 'TOMI VA A PATEAR LA PELOTA CON FUERZA <b>' + n[0] + '</b>.' },
        { vis: pistaF('⚽', 110, [110, 110 + (n[1] - 110) / 2], [60, '🦵'], '#A5D6A7'), txt: 'PATEA <b>' + n[0] + '</b>.' },
        { vis: pistaF('⚽', n[1], null, [60, '🧒'], '#A5D6A7') + card('VA <b>' + n[2] + '</b> Y LLEGA <b>' + n[3] + '</b>'), txt: 'LA PELOTA VA <b>' + n[2] + '</b> Y LLEGA <b>' + n[3] + '</b>. CUANTA MÁS FUERZA, MÁS LEJOS.' }]; });
  } };
  var PATX = [['¿CON QUÉ PATADA LA PELOTA LLEGA MÁS LEJOS?', '💪 FUERTE', ['🪶 SUAVE', '😐 MEDIANA']], ['¿CON QUÉ EMPUJÓN LA HAMACA VA MÁS ALTO?', '💪 FUERTE', ['🪶 SUAVE', '😐 MEDIANO']], ['¿CON QUÉ EMPUJÓN LA HAMACA VA MÁS BAJITO?', '🪶 SUAVE', ['💪 FUERTE', '😐 MEDIANO']], ['¿CON QUÉ PATADA LA PELOTA VA MÁS DESPACIO?', '🪶 SUAVE', ['💪 FUERTE', '😐 MEDIANA']]];
  M.patada_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = PATX[N.rot(PATX.length, u)];
      return { cons: q[0], html: '<div class="md-emo">⚽🎠</div>', ops: mezclar([q[1]].concat(q[2])), ok: q[1], ayuda: 'CON MÁS FUERZA, MÁS RÁPIDO Y MÁS LEJOS. CON MENOS, MÁS DESPACIO.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };
  var FRENO = [['🧤', 'EL ARQUERO', 'LA PELOTA VIENE RÁPIDO HACIA EL ARCO.', 'EL ARQUERO LA <b>FRENA</b> CON LAS MANOS: HACE FUERZA PARA ATRÁS.'], ['🚲', 'LA BICI', 'TOMI VA EN BICI POR LA VEREDA.', 'APRIETA LOS <b>FRENOS</b> Y LA BICI SE DETIENE.'], ['🛝', 'EL TOBOGÁN', 'SOFI BAJA POR EL TOBOGÁN.', 'APOYA LOS PIES EN EL SUELO Y <b>FRENA</b>.']];
  M.frenar = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Caso', FRENO.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var c = FRENO[+(o.c || 0)] || FRENO[0];
      return [{ vis: '<div class="md-emo">' + c[0] + ' 💨</div>', txt: c[2] }, { vis: '<div class="md-emo">' + c[0] + ' ✋</div>', txt: c[3] }, { vis: card('PARA <b>FRENAR</b> TAMBIÉN HACE FALTA <b>FUERZA</b>'), txt: 'UNA FUERZA PUEDE MOVER ALGO, PERO TAMBIÉN <b>FRENARLO</b>.' }]; });
  } };
  var FRX = [['🧤', 'EL ARQUERO ATAJA LA PELOTA. ¿QUÉ HACE SU FUERZA?', 'LA FRENA'], ['🦵', 'TOMI PATEA LA PELOTA QUIETA. ¿QUÉ HACE SU FUERZA?', 'LA MUEVE'], ['🚲', 'SOFI APRIETA LOS FRENOS DE LA BICI. ¿QUÉ HACE SU FUERZA?', 'LA FRENA'], ['🎠', 'LUCAS EMPUJA LA HAMACA QUIETA. ¿QUÉ HACE SU FUERZA?', 'LA MUEVE']];
  M.frenar_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = FRX[N.rot(FRX.length, u)];
      return { cons: q[1], html: '<div class="md-emo">' + q[0] + '</div>', ops: ['LA MUEVE', 'LA FRENA'], ok: q[2], ayuda: '¿ESTABA QUIETA Y EMPIEZA A MOVERSE, O SE MOVÍA Y SE DETIENE?', bien: '¡SÍ! ' + q[2] + '.' }; });
  } };
  var SUP = [['🧊', 'HIELO', 470, '#E1F5FE', 'POCO ROZAMIENTO: CASI NO LO FRENA'], ['⬜', 'CERÁMICA LISA', 340, '#ECEFF1', 'UN POCO DE ROZAMIENTO'], ['🟫', 'ALFOMBRA', 190, '#A1887F', 'MUCHO ROZAMIENTO: LO FRENA RÁPIDO']];
  M.rozamiento = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: card('EMPUJAMOS EL AUTITO 🚗 CON LA MISMA FUERZA'), txt: 'VAMOS A HACER RODAR UN AUTITO EN TRES PISOS, SIEMPRE CON LA <b>MISMA FUERZA</b>.' }];
      SUP.forEach(function (s) { P.push({ vis: pistaF('🚗', s[2], null, [50, '👉'], s[3]), txt: 'EN ' + (s[1] === 'ALFOMBRA' ? 'LA ' : 'EL ') + '<b>' + s[1] + '</b>: ' + s[4] + '.' }); });
      P.push({ vis: card('<b>ROZAMIENTO</b>: EL PISO FRENA LO QUE SE ARRASTRA'), txt: 'ESO QUE FRENA SE LLAMA <b>ROZAMIENTO</b>. EN LA ALFOMBRA HAY MUCHO; EN EL HIELO, POQUITO.' });
      return P; });
  } };
  var ROZX = [['¿DÓNDE LLEGA MÁS LEJOS EL AUTITO?', '🧊 HIELO'], ['¿DÓNDE FRENA MÁS RÁPIDO EL AUTITO?', '🟫 ALFOMBRA'], ['¿DÓNDE HAY MENOS ROZAMIENTO?', '🧊 HIELO'], ['¿DÓNDE HAY MÁS ROZAMIENTO?', '🟫 ALFOMBRA']];
  M.rozamiento_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = ROZX[N.rot(ROZX.length, u)];
      return { cons: q[0], html: '<div class="md-emo">🚗</div>', ops: mezclar(['🧊 HIELO', '⬜ CERÁMICA', '🟫 ALFOMBRA']), ok: q[1], ayuda: 'EN LA ALFOMBRA HAY MUCHO ROZAMIENTO; EN EL HIELO, MUY POCO.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };
  var NORES = [['👟', 'ZAPATILLAS', 'ABAJO TIENEN <b>DIBUJITOS</b> DE GOMA QUE SE AGARRAN AL PISO.'], ['🚗', 'RUEDAS DEL AUTO', 'LAS CUBIERTAS TIENEN <b>DIBUJO</b> PARA NO PATINAR CON LLUVIA.'], ['🧂', 'ARENA EN EL HIELO', 'EN LUGARES CON NIEVE TIRAN <b>ARENA</b> PARA QUE HAYA MÁS ROZAMIENTO.'], ['🧦', 'MEDIAS ANTIDESLIZANTES', 'TIENEN <b>PUNTITOS DE GOMA</b> PARA NO RESBALAR EN EL PISO.']];
  M.no_resbalar = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Ejemplo', NORES.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var c = NORES[+(o.c || 0)] || NORES[0];
      return [{ vis: '<div class="md-emo">💦⬜</div>', txt: 'EN UN PISO MOJADO O CON HIELO HAY <b>POCO ROZAMIENTO</b>: ¡PODEMOS RESBALAR!' }, { vis: '<div class="md-emo">' + c[0] + '</div><p class="md-big">' + c[1] + '</p>', txt: c[2] }, { vis: card('MÁS ROZAMIENTO = <b>NO RESBALAMOS</b>'), txt: 'EL ROZAMIENTO NOS AYUDA A <b>NO RESBALAR</b>.' }]; });
  } };
  var RESX = [['🧊', 'CAMINAR SOBRE HIELO', 'RESBALA MUCHO'], ['💦', 'CORRER EN EL PISO MOJADO', 'RESBALA MUCHO'], ['🌱', 'CAMINAR EN EL PASTO CON ZAPATILLAS', 'RESBALA POCO'], ['🧦', 'CORRER EN MEDIAS LISAS SOBRE EL PISO ENCERADO', 'RESBALA MUCHO'], ['🟫', 'CAMINAR SOBRE UNA ALFOMBRA', 'RESBALA POCO']];
  M.resbala_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = RESX[N.rot(RESX.length, u)];
      return { cons: '<b>' + q[1] + '</b>: ¿SE RESBALA MUCHO O POCO?', html: '<div class="md-emo">' + q[0] + '</div>', ops: ['RESBALA MUCHO', 'RESBALA POCO'], ok: q[2], ayuda: 'DONDE HAY POCO ROZAMIENTO, SE RESBALA MUCHO.', bien: '¡SÍ! ' + q[2] + '.' }; });
  } };
  var OBJI = [['📎', 'CLIP', true], ['🔩', 'TORNILLO', true], ['🪙', 'TAPITA DE METAL', true], ['🔑', 'LLAVE', true], ['📄', 'PAPEL', false], ['✏️', 'LÁPIZ DE MADERA', false], ['🧽', 'GOMA', false], ['🥄', 'CUCHARA DE MADERA', false], ['🥛', 'VASO DE VIDRIO', false]];
  M.iman_atrae = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('o', 'Objeto', OBJI.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var ob = OBJI[+(o.o || 0)] || OBJI[0];
      return [{ vis: '<div class="md-iman"><span>🧲</span><i></i><span>' + ob[0] + '</span></div>', txt: 'TOMI TIENE UN <b>IMÁN</b> Y UN' + (ob[1].indexOf('TAPITA') === 0 || ob[1].indexOf('GOMA') === 0 || ob[1].indexOf('CUCHARA') === 0 || ob[1] === 'LLAVE' ? 'A ' : ' ') + '<b>' + ob[1] + '</b>.' },
        { vis: '<div class="md-iman"><span>🧲</span><i class="cerca"></i><span>' + ob[0] + '</span></div>', txt: 'LO ACERCA DESPACIO…' },
        { vis: '<div class="md-iman ' + (ob[2] ? 'pega' : '') + '"><span>🧲</span><i class="cerca"></i><span>' + ob[0] + '</span></div>' + card(ob[2] ? '✅ <b>LO ATRAE</b>: ¡SE PEGA!' : '❌ <b>NO LO ATRAE</b>', ob[2] ? '' : 'mal'), txt: ob[2] ? 'ES DE <b>METAL</b> Y EL IMÁN LO ATRAE.' : 'NO ES DE METAL: EL IMÁN <b>NO LO ATRAE</b>.' }]; });
  } };
  M.iman_atrae_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var ob = OBJI[N.rot(OBJI.length, u)];
      return { cons: '¿EL IMÁN ATRAE ' + ob[1] + '?', html: '<div class="md-iman"><span>🧲</span><i></i><span>' + ob[0] + '</span></div>', ops: ['SÍ, LO ATRAE', 'NO LO ATRAE'], ok: ob[2] ? 'SÍ, LO ATRAE' : 'NO LO ATRAE', ayuda: 'EL IMÁN ATRAE ALGUNOS OBJETOS DE METAL. PAPEL, MADERA, PLÁSTICO Y VIDRIO, NO.', bien: ob[2] ? '¡SÍ! ES DE METAL.' : '¡SÍ! NO ES DE METAL.' }; });
  } };
  M.iman_distancia = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [{ vis: '<div class="md-iman"><span>🧲</span><i></i><span>📎</span></div>', txt: 'PONEMOS UN CLIP SOBRE LA MESA, UN POCO LEJOS DEL IMÁN.' },
      { vis: '<div class="md-iman"><span>🧲</span><i class="cerca"></i><span>📎</span></div>', txt: 'ACERCAMOS EL IMÁN, <b>SIN TOCAR</b> EL CLIP…' },
      { vis: '<div class="md-iman pega"><span>🧲</span><i class="cerca"></i><span>📎</span></div>', txt: '¡EL CLIP <b>SALTA</b> HACIA EL IMÁN! LO ATRAE <b>SIN TOCARLO</b>.' },
      { vis: '<div class="md-emo">🧲 | 📄 | 📎</div>', txt: 'TAMBIÉN LO ATRAE <b>A TRAVÉS</b> DE UNA HOJA DE PAPEL.' },
      { vis: card('🧲 USAMOS IMANES EN LA HELADERA, EN CARTUCHERAS Y EN JUGUETES'), txt: 'LOS IMANES SIRVEN PARA <b>SOSTENER Y CERRAR</b> COSAS.' }]; });
  } };
  var IMUX = [['¿EL IMÁN NECESITA TOCAR EL CLIP PARA ATRAERLO?', 'NO, LO ATRAE DE CERCA', ['SÍ, SIEMPRE LO TOCA', 'NO LO PUEDE ATRAER']], ['¿EL IMÁN ATRAE UN CLIP A TRAVÉS DE UNA HOJA DE PAPEL?', 'SÍ, A TRAVÉS DEL PAPEL', ['NO, EL PAPEL LO IMPIDE', 'SOLO SI LO MOJO']], ['¿DÓNDE USAMOS IMANES EN CASA?', 'EN LA PUERTA DE LA HELADERA', ['EN EL VASO DE VIDRIO', 'EN LA ALMOHADA']], ['¿QUÉ COSAS ATRAE UN IMÁN?', 'ALGUNOS OBJETOS DE METAL', ['TODO LO QUE TOCA', 'EL PAPEL Y LA MADERA']]];
  M.iman_usos_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = IMUX[N.rot(IMUX.length, u)];
      return { cons: q[0], html: '<div class="md-emo">🧲</div>', ops: mezclar([q[1]].concat(q[2])), ok: q[1], ayuda: 'EL IMÁN ATRAE ALGUNOS METALES, DE CERCA Y SIN TOCAR.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };

  // ============ EL AGUA Y LA LLUVIA (Naturales 2, misión 7): lluvia, granizo y nieve, ríos y mar, ciclo del agua y pluviómetro ============
  var PRECX = [['🌧️', 'CAEN GOTAS DE AGUA DE LAS NUBES.', 'LLUVIA'], ['🧊', 'CAEN PIEDRITAS DE HIELO QUE GOLPEAN LOS TECHOS.', 'GRANIZO'], ['❄️', 'CAEN COPITOS BLANCOS Y TODO QUEDA BLANCO.', 'NIEVE'], ['☔', 'NECESITAMOS PARAGUAS Y SE FORMAN CHARCOS.', 'LLUVIA'], ['⛄', 'HACE MUCHO FRÍO Y PODEMOS ARMAR UN MUÑECO.', 'NIEVE']];
  M.precip_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = PRECX[N.rot(PRECX.length, u)];
      return { cons: q[1] + ' ¿QUÉ ES?', html: '<div class="md-emo">' + q[0] + '</div>', ops: ['🌧️ LLUVIA', '🧊 GRANIZO', '❄️ NIEVE'], ok: { LLUVIA: '🌧️ LLUVIA', GRANIZO: '🧊 GRANIZO', NIEVE: '❄️ NIEVE' }[q[2]], ayuda: 'LLUVIA: GOTAS. GRANIZO: PIEDRITAS DE HIELO. NIEVE: COPITOS BLANCOS.', bien: '¡SÍ! ES ' + q[2] + '.' }; });
  } };
  var AGUAS = [['🏞️', 'RÍO', 'DULCE', 'EL AGUA <b>CORRE</b> ENTRE DOS ORILLAS Y VA HACIA EL MAR.', 'EL RÍO PARANÁ'], ['🛶', 'LAGO', 'DULCE', 'EL AGUA ESTÁ <b>QUIETA</b>, RODEADA DE TIERRA. ES GRANDE Y PROFUNDO.', 'EL LAGO NAHUEL HUAPI'], ['🦆', 'LAGUNA', 'DULCE', 'COMO UN LAGO, PERO <b>MÁS CHICA</b> Y POCO PROFUNDA.', 'LAS LAGUNAS DE LA LLANURA'], ['🌊', 'MAR', 'SALADA', 'ES <b>ENORME</b> Y TIENE <b>OLAS</b>.', 'EL MAR ARGENTINO']];
  M.aguas = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Lugar', AGUAS.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var a = AGUAS[+(o.a || 0)] || AGUAS[0];
      return [{ vis: '<div class="md-emo">' + a[0] + '</div><p class="md-big">' + a[1] + '</p>', txt: 'ESTO ES ' + (a[1] === 'RÍO' || a[1] === 'LAGO' || a[1] === 'MAR' ? 'UN ' : 'UNA ') + '<b>' + a[1] + '</b>.' },
        { vis: '<div class="md-emo">' + a[0] + '</div>' + card(a[3].replace(/<\/?b>/g, '')), txt: a[3] },
        { vis: '<div class="md-emo">' + a[0] + ' ' + (a[2] === 'DULCE' ? '🚰' : '🧂') + '</div>' + card('AGUA <b>' + a[2] + '</b>'), txt: 'SU AGUA ES <b>' + a[2] + '</b>. EN LA ARGENTINA TENEMOS ' + a[4] + '.' }]; });
  } };
  var AGX = [['SU AGUA ES DULCE Y CORRE ENTRE DOS ORILLAS.', 'RÍO'], ['SU AGUA ES SALADA Y TIENE OLAS GRANDES.', 'MAR'], ['SU AGUA DULCE ESTÁ QUIETA Y ES MUY GRANDE Y PROFUNDA.', 'LAGO'], ['ES ENORME, SALADA Y LLEGA HASTA LA PLAYA.', 'MAR'], ['LLEVA AGUA DULCE QUE VA HACIA EL MAR.', 'RÍO']];
  M.aguas_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = AGX[N.rot(AGX.length, u)];
      return { cons: 'PISTA: «' + q[0] + '» ¿QUÉ ES?', html: '<div class="md-emo">🔎</div>', ops: ['🏞️ RÍO', '🛶 LAGO', '🌊 MAR'], ok: { 'RÍO': '🏞️ RÍO', LAGO: '🛶 LAGO', MAR: '🌊 MAR' }[q[1]], ayuda: 'EL RÍO CORRE, EL LAGO ESTÁ QUIETO Y EL MAR ES SALADO CON OLAS.', bien: '¡SÍ! ES ' + (q[1] === 'MAR' ? 'EL MAR' : q[1] === 'LAGO' ? 'UN LAGO' : 'UN RÍO') + '.' }; });
  } };
  M.dulce_salada = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [{ vis: '<div class="md-emo">🏞️ 🌊</div>', txt: 'EL AGUA DEL RÍO Y LA DEL MAR <b>NO SON IGUALES</b>.' },
      { vis: '<div class="md-emo">🏞️ 🚰</div>' + card('RÍO, LAGO Y LAGUNA: AGUA <b>DULCE</b>'), txt: 'EL AGUA DE RÍOS, LAGOS Y LAGUNAS ES <b>DULCE</b>: NO TIENE SAL. LIMPIA EN UNA PLANTA, ES LA QUE TOMAMOS.' },
      { vis: '<div class="md-emo">🌊 🧂</div>' + card('MAR: AGUA <b>SALADA</b>'), txt: 'EL AGUA DEL MAR ES <b>SALADA</b>: TIENE MUCHA SAL. <b>NO</b> SE PUEDE TOMAR.' },
      { vis: '<div class="md-emo">🐟 🐬</div>', txt: 'POR ESO HAY PECES DE RÍO, COMO EL DORADO, Y ANIMALES DE MAR, COMO LA BALLENA Y EL DELFÍN.' }]; });
  } };
  var DSX = [['🏞️', 'EL RÍO PARANÁ', 'DULCE'], ['🌊', 'EL MAR ARGENTINO', 'SALADA'], ['🛶', 'UN LAGO DEL SUR', 'DULCE'], ['🦆', 'UNA LAGUNA', 'DULCE'], ['🏖️', 'EL AGUA DE LA PLAYA DE MAR', 'SALADA']];
  M.dulce_salada_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = DSX[N.rot(DSX.length, u)];
      return { cons: '¿EL AGUA DE ' + q[1] + ' ES DULCE O SALADA?', html: '<div class="md-emo">' + q[0] + '</div>', ops: ['🚰 DULCE', '🧂 SALADA'], ok: q[2] === 'DULCE' ? '🚰 DULCE' : '🧂 SALADA', ayuda: 'SOLO EL MAR TIENE AGUA SALADA.', bien: '¡SÍ! ES ' + q[2] + '.' }; });
  } };
  var CICLOAG = [['☀️', 'EL <b>SOL</b> CALIENTA EL AGUA DEL MAR, LOS RÍOS Y LOS CHARCOS.'], ['♨️', 'EL AGUA SE <b>EVAPORA</b>: SE HACE VAPOR Y SUBE.'], ['☁️', 'ARRIBA HACE FRÍO: EL VAPOR SE <b>CONDENSA</b> Y FORMA <b>NUBES</b>.'], ['🌧️', 'LAS GOTITAS SE JUNTAN, PESAN Y <b>LLUEVE</b>.'], ['🏞️', 'EL AGUA CORRE POR LOS RÍOS Y LLEGA AL <b>MAR</b>.']];
  function cicloD(k) { var pos = [[260, 40], [420, 120], [340, 230], [180, 230], [100, 120]], s = '<svg viewBox="0 0 520 280" class="md-svg">';
    CICLOAG.forEach(function (c, i) { var q = pos[i], on = i < k; s += '<circle cx="' + q[0] + '" cy="' + q[1] + '" r="38" fill="' + (on ? (i === k - 1 ? '#FFE0B2' : '#E0F2F1') : '#ECEFF1') + '" stroke="' + (on ? '#087E83' : '#CFD8DC') + '" stroke-width="3"/><text x="' + q[0] + '" y="' + (q[1] + 14) + '" font-size="38" text-anchor="middle" opacity="' + (on ? 1 : .25) + '">' + c[0] + '</text>'; if (i < k - 1 || (k === 6 && i === 4)) { var n = pos[(i + 1) % 5], dx = n[0] - q[0], dy = n[1] - q[1], d = Math.sqrt(dx * dx + dy * dy), x1 = q[0] + dx / d * 44, y1 = q[1] + dy / d * 44, x2 = n[0] - dx / d * 46, y2 = n[1] - dy / d * 46; s += '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '" stroke="#FB8C00" stroke-width="5"/><circle cx="' + x2 + '" cy="' + y2 + '" r="6" fill="#FB8C00"/>'; } });
    return s + '</svg>'; }
  M.ciclo_agua = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = CICLOAG.map(function (c, i) { return { vis: cicloD(i + 1), txt: c[1] }; }); P.push({ vis: cicloD(6) + card('<b>CICLO DEL AGUA</b>: ¡Y VUELVE A EMPEZAR!'), txt: 'DESDE EL MAR, EL SOL LA VUELVE A CALENTAR. ESE VIAJE SIN FIN SE LLAMA <b>CICLO DEL AGUA</b>.' }); return P; });
  } };
  M.ciclo_agua_x = { tipo: 'ejercicio', render: function (el, p, api) {
    ordenar(el, api, function () { return { cons: 'ORDENÁ EL VIAJE DEL AGUA.', items: ['☀️ EL SOL CALIENTA EL AGUA', '♨️ EL VAPOR SUBE', '☁️ SE FORMAN NUBES', '🌧️ LLUEVE'], bien: '¡MUY BIEN! Y DESPUÉS VUELVE A EMPEZAR.' }; });
  } };
  function pluvio(cm, k) { var s = '<svg viewBox="0 0 260 260" class="md-svg"><path d="M70 40 L190 40 L170 70 L90 70 Z" fill="#B3E5FC" stroke="#0277BD" stroke-width="3"/><rect x="90" y="70" width="80" height="170" fill="#E1F5FE" stroke="#0277BD" stroke-width="3" rx="6"/>';
    if (k >= 1) s += '<rect x="92" y="' + (238 - cm * 14) + '" width="76" height="' + cm * 14 + '" fill="#4FC3F7"/>';
    s += '<rect x="176" y="70" width="30" height="170" fill="#FFF59D" stroke="#F9A825" stroke-width="2"/>'; for (var i = 0; i <= 10; i++) s += '<line x1="176" y1="' + (238 - i * 14) + '" x2="' + (i % 5 ? 186 : 192) + '" y2="' + (238 - i * 14) + '" stroke="#5D4037" stroke-width="2"/>' + (i % 2 === 0 ? '<text x="200" y="' + (242 - i * 14) + '" font-size="12" font-weight="900">' + i + '</text>' : '');
    if (k >= 2) s += '<line x1="80" y1="' + (238 - cm * 14) + '" x2="210" y2="' + (238 - cm * 14) + '" stroke="#E65100" stroke-width="3" stroke-dasharray="6 4"/>';
    return s + '</svg>'; }
  M.pluviometro = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = [4, 7, 2, 9];
    escena(el, sel('c', 'Lluvia', L.map(function (x) { return [x, 'LLOVIÓ ' + x + ' CM']; }), L[0]), function (o) { var c = +(o.c || L[0]);
      return [{ vis: pluvio(c, 0), txt: 'EL <b>PLUVIÓMETRO</b> ES UN FRASCO QUE <b>JUNTA LA LLUVIA</b>. TOMI LO ARMÓ CON UNA BOTELLA Y UNA REGLA.' },
        { vis: pluvio(c, 1), txt: 'LLOVIÓ Y LA BOTELLA SE LLENÓ UN POCO DE AGUA.' },
        { vis: pluvio(c, 2), txt: 'MIRAMOS HASTA DÓNDE LLEGA EL AGUA EN LA REGLA: AL <b>' + c + '</b>.' },
        { vis: pluvio(c, 2) + card('LLOVIÓ <b>' + c + ' CM</b> · ¡LO ANOTAMOS!'), txt: 'LLOVIÓ <b>' + c + ' CENTÍMETROS</b>. TOMI LO ANOTA Y VACÍA LA BOTELLA.' }]; });
  } };
  M.pluviometro_x = { tipo: 'ejercicio', render: function (el, p, api) {
    respuesta(el, api, function () { var c = R(1, 10); return { cons: '¿CUÁNTOS CENTÍMETROS LLOVIÓ? MIRÁ LA REGLA.', html: pluvio(c, 2), campos: [{ v: c }], ayuda: 'SEGUÍ LA LÍNEA NARANJA HASTA LA REGLA Y CONTÁ LAS RAYITAS.', bien: '¡MUY BIEN! LLOVIÓ ' + c + ' CM.' }; });
  } };
  var DIASLL = ['LUNES', 'MARTES', 'MIÉRCOLES', 'JUEVES', 'VIERNES'], TLL = [[3, 0, 8, 5, 1], [6, 2, 0, 9, 4], [0, 7, 3, 0, 10]];
  function tablaLl(v, k, hi) { return '<div class="md-tll">' + v.map(function (x, i) { return '<div class="' + (hi === i ? 'on' : '') + '"><span style="height:' + (i < k ? x * 12 : 0) + 'px"></span><b>' + (i < k ? x : '') + '</b><small>' + DIASLL[i].slice(0, 3) + '</small></div>'; }).join('') + '</div>'; }
  M.tabla_lluvia = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('s', 'Semana', TLL.map(function (x, i) { return [i, 'SEMANA ' + (i + 1)]; }), 0), function (o) { var v = TLL[+(o.s || 0)] || TLL[0], mx = v.indexOf(Math.max.apply(null, v)), cero = v.indexOf(0), P = [{ vis: tablaLl(v, 0), txt: 'TOMI ANOTA CADA DÍA CUÁNTO LLOVIÓ, EN CENTÍMETROS.' }];
      [1, 3, 5].forEach(function (k) { P.push({ vis: tablaLl(v, k), txt: 'VA COMPLETANDO LA TABLA: ' + DIASLL.slice(0, k).map(function (d, i) { return d + ' ' + v[i]; }).join(', ') + '.' }); });
      P.push({ vis: tablaLl(v, 5, mx), txt: 'LA BARRA MÁS ALTA ES LA DEL <b>' + DIASLL[mx] + '</b>: ESE DÍA LLOVIÓ MÁS.' });
      P.push({ vis: tablaLl(v, 5, cero) + card('0 = <b>NO LLOVIÓ</b>'), txt: 'EL <b>' + DIASLL[cero] + '</b> MARCÓ 0: <b>NO LLOVIÓ</b>.' });
      return P; });
  } };
  M.tabla_lluvia_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var v = mezclar([0, R(1, 3), R(4, 6), R(7, 8), 10]), q = pick(['MAS', 'CERO', 'MENOS']), idx = q === 'MAS' ? v.indexOf(10) : q === 'CERO' ? v.indexOf(0) : v.indexOf(Math.min.apply(null, v.filter(function (x) { return x > 0; })));
      return { cons: q === 'MAS' ? '¿QUÉ DÍA LLOVIÓ MÁS?' : q === 'CERO' ? '¿QUÉ DÍA NO LLOVIÓ?' : '¿QUÉ DÍA LLOVIÓ MENOS, SIN CONTAR EL QUE NO LLOVIÓ?', html: tablaLl(v, 5), ops: DIASLL, ok: DIASLL[idx], ayuda: 'MIRÁ LA ALTURA DE LAS BARRAS Y LOS NÚMEROS.', bien: '¡SÍ! EL ' + DIASLL[idx] + ' (' + v[idx] + ' CM).' }; });
  } };

  // ================= SOCIALES 2.º · misión 1: de la materia prima al producto =================
  function lineaP(L, k) { return '<div class="md-ciclo linea">' + L.map(function (x, j) { return '<span class="' + (j <= k ? 'on' : '') + '"><i>' + (j <= k ? x[0] : '?') + '</i><b>' + (j <= k ? x[1] : '') + '</b></span>'; }).join('<em>➜</em>') + '</div>'; }
  var MPP = [['🍅', 'TOMATE', '🥫', 'SALSA'], ['🥛', 'LECHE', '🧀', 'QUESO'], ['🌾', 'TRIGO', '🍞', 'PAN'], ['🌳', 'MADERA', '🪑', 'SILLA'], ['🐑', 'LANA', '🧣', 'BUFANDA'], ['🍊', 'NARANJA', '🧃', 'JUGO']];
  M.mp_producto = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('m', 'Materia prima', MPP.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var m = MPP[+(o.m || 0)] || MPP[0];
      return [{ vis: '<div class="md-emo">' + m[0] + '</div>' + card('🌱 ' + m[1] + ': SALE DE LA NATURALEZA'), txt: 'EL <b>' + m[1] + '</b> SALE DE LA NATURALEZA. ES <b>MATERIA PRIMA</b>.'.replace('EL <b>LECHE', 'LA <b>LECHE').replace('EL <b>MADERA', 'LA <b>MADERA').replace('EL <b>LANA', 'LA <b>LANA').replace('EL <b>NARANJA', 'LA <b>NARANJA') },
        { vis: '<div class="md-emo">' + m[0] + ' ➜ 🏭</div>', txt: 'LAS PERSONAS LA <b>TRANSFORMAN</b>: LA LLEVAN A UN TALLER O UNA FÁBRICA.' },
        { vis: '<div class="md-emo">' + m[0] + ' ➜ 🏭 ➜ ' + m[2] + '</div>' + card(m[2] + ' ' + m[3] + ': PRODUCTO'), txt: 'ASÍ SE HACE EL <b>PRODUCTO</b>: ' + m[3] + '.' },
        { vis: '<div class="md-emo">' + m[0] + ' ➜ ' + m[2] + '</div>' + card('MATERIA PRIMA ➜ PRODUCTO'), txt: 'PRIMERO ESTÁ LA MATERIA PRIMA Y DESPUÉS, EL PRODUCTO.' }]; });
  } };
  M.mp_producto_x = { tipo: 'ejercicio', render: function (el, p, api) { var L = [], u = {}; MPP.forEach(function (m) { L.push([m[0], m[1], 0]); L.push([m[2], m[3], 1]); });
    elegir(el, api, function () { var q = L[N.rot(L.length, u)];
      return { cons: '¿' + q[1] + ' ES MATERIA PRIMA O PRODUCTO?', html: '<div class="md-emo">' + q[0] + '</div>', ops: ['🌱 MATERIA PRIMA', '🏭 PRODUCTO'], ok: q[2] ? '🏭 PRODUCTO' : '🌱 MATERIA PRIMA', ayuda: 'SI SALE DE LA NATURALEZA ES MATERIA PRIMA; SI LO HICIERON LAS PERSONAS ES PRODUCTO.', bien: '¡SÍ! ES ' + (q[2] ? 'UN PRODUCTO' : 'MATERIA PRIMA') + '.' }; });
  } };
  var SALSAP = [['🧺', 'LLEGAN', 'LOS TOMATES LLEGAN EN CAJONES DESDE LA HUERTA'], ['🚿', 'LAVAN', 'UNA MÁQUINA LOS LAVA CON AGUA'], ['🍲', 'COCINAN', 'SE COCINAN EN OLLAS GIGANTES'], ['🫙', 'ENVASAN', 'LA SALSA SE PONE EN FRASCOS'], ['🛒', 'VENDEN', 'LOS FRASCOS VIAJAN AL SUPERMERCADO']];
  M.salsa_fabrica = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = SALSAP.map(function (q, k) { return { vis: lineaP(SALSAP, k), txt: (k + 1) + '. ' + q[2] + '.' }; });
      P.push({ vis: lineaP(SALSAP, 4) + card('🍅 ➜ 🥫 ¡DEL TOMATE A LA SALSA!'), txt: 'EN LA FÁBRICA, EL TOMATE SE TRANSFORMA EN <b>SALSA</b>, PASO A PASO.' }); return P; });
  } };
  M.salsa_fabrica_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, V = [[0, 4], [1, 5], [0, 5]];
    ordenar(el, api, function () { var r = V[N.rot(V.length, u)]; return { cons: 'ORDENÁ LOS PASOS DE LA FÁBRICA DE SALSA.', items: SALSAP.slice(r[0], r[1]).map(function (q) { return q[0] + ' ' + q[2]; }), bien: '¡LA SALSA ESTÁ LISTA!' }; });
  } };
  var TAMBOP = [['🐄', 'TAMBO', 'EN EL <b>TAMBO</b>, UN LUGAR DEL CAMPO, ORDEÑAN LAS VACAS.'], ['❄️', 'TANQUE FRÍO', 'LA LECHE SE GUARDA EN UN TANQUE <b>BIEN FRÍO</b> PARA QUE NO SE ECHE A PERDER.'], ['🚚', 'CAMIÓN', 'UN <b>CAMIÓN</b> CON TANQUE LA LLEVA, SIEMPRE FRÍA.'], ['🏭', 'FÁBRICA', 'LLEGA A LA <b>FÁBRICA</b>, DONDE LA TRANSFORMAN.']];
  M.tambo_leche = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = TAMBOP.map(function (q, k) { return { vis: lineaP(TAMBOP, k), txt: q[2] }; });
      P.push({ vis: lineaP(TAMBOP, 3) + card('🐄 ➜ 🏭 EL VIAJE DE LA LECHE'), txt: 'ASÍ VIAJA LA LECHE: DEL TAMBO A LA FÁBRICA.' }); return P; });
  } };
  var TAMBX = [['¿DÓNDE ORDEÑAN LAS VACAS?', ['🐄 EN EL TAMBO', '🏭 EN LA FÁBRICA', '🏪 EN EL ALMACÉN'], 0, '🐄'], ['¿CÓMO VIAJA LA LECHE?', ['❄️ BIEN FRÍA', '🔥 CALIENTE', '☀️ AL SOL'], 0, '🚚'], ['¿ADÓNDE LLEVA EL CAMIÓN LA LECHE DEL TAMBO?', ['🏭 A LA FÁBRICA', '🌳 A LA PLAZA', '🏫 A LA ESCUELA'], 0, '🚚'], ['¿QUÉ SE HACE EN EL TAMBO?', ['🥛 ORDEÑAR VACAS', '🍦 HACER HELADO', '🛒 VENDER QUESO'], 0, '🐄']];
  M.tambo_leche_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = TAMBX[N.rot(TAMBX.length, u)]; return { cons: q[0], html: '<div class="md-emo">' + q[3] + '</div>', ops: mezclar(q[1].slice()), ok: q[1][q[2]], ayuda: 'TAMBO ➜ TANQUE FRÍO ➜ CAMIÓN ➜ FÁBRICA.', bien: '¡SÍ! ' + q[1][q[2]].replace(/^\S+ /, '') + '.' }; });
  } };
  var PLECHE = [['🧀', 'QUESO', 'LA LECHE SE <b>CUAJA</b> (SE PONE ESPESA) Y SE <b>APRIETA</b>.'], ['🍦', 'HELADO', 'SE MEZCLA CON <b>AZÚCAR</b> Y SE <b>CONGELA</b>.'], ['🥣', 'YOGUR', 'SE DEJA <b>ESPESAR</b> TIBIA Y SE LE PUEDE PONER FRUTA.'], ['🧈', 'MANTECA', 'SE <b>BATE</b> LA CREMA DE LA LECHE MUCHO RATO.'], ['🍯', 'DULCE DE LECHE', 'SE <b>COCINA</b> CON AZÚCAR MUCHAS HORAS.']];
  M.prod_leche = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('q', 'Producto', PLECHE.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var q = PLECHE[+(o.q || 0)] || PLECHE[0];
      return [{ vis: '<div class="md-emo">🥛</div>', txt: 'TODO EMPIEZA CON LA <b>LECHE</b>, LA MATERIA PRIMA.' },
        { vis: '<div class="md-emo">🥛 ➜ 🏭</div>' + card(q[2].replace(/<\/?b>/g, '')), txt: 'PARA HACER ' + q[1] + ': ' + q[2] },
        { vis: '<div class="md-emo">🥛 ➜ ' + q[0] + '</div>' + card(q[0] + ' ' + q[1]), txt: '¡LISTO EL <b>' + q[1] + '</b>!' },
        { vis: '<div class="md-emo">' + PLECHE.map(function (x) { return x[0]; }).join(' ') + '</div>' + card('🥛 UNA MATERIA PRIMA, MUCHOS PRODUCTOS'), txt: 'CON <b>UNA SOLA</b> MATERIA PRIMA, LA LECHE, SE HACEN <b>MUCHOS</b> PRODUCTOS.' }]; });
  } };
  var PLX = [['🧀 QUESO', 0], ['🍦 HELADO', 0], ['🥣 YOGUR', 0], ['🧈 MANTECA', 0], ['🍯 DULCE DE LECHE', 0], ['🍓 MERMELADA', 1], ['🥫 SALSA DE TOMATE', 1], ['🧃 JUGO DE NARANJA', 1], ['🍞 PAN', 1]];
  M.prod_leche_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(PLX.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(PLX.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿VIENE DE LA LECHE?', cajas: ['🥛 SÍ', '❌ NO'], items: mezclar(it).map(function (x, i) { return { v: 'l' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  var ETAPP = [['SALSA', '🍅', 'LOS TOMATES SE COSECHAN EN LA HUERTA', '🏭', 'SE HACE LA SALSA EN LA FÁBRICA', '🛒', 'SE VENDE EN EL SUPERMERCADO'], ['QUESO', '🐄', 'SE ORDEÑAN LAS VACAS EN EL TAMBO', '🏭', 'SE HACE EL QUESO EN LA FÁBRICA', '🏪', 'SE VENDE EN EL ALMACÉN'], ['JUGO', '🍊', 'SE COSECHAN LAS NARANJAS EN EL CAMPO', '🏭', 'SE EXPRIME Y ENVASA EN LA FÁBRICA', '🛒', 'SE VENDE EN EL SUPERMERCADO']];
  M.etapas_prod = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('e', 'Producto', ETAPP.map(function (x, i) { return [i, x[0]]; }), 0), function (o) { var e = ETAPP[+(o.e || 0)] || ETAPP[0], L = [[e[1], 'CAMPO'], [e[3], 'FÁBRICA'], [e[5], 'NEGOCIO']];
      return [{ vis: lineaP(L, -1), txt: 'PARA HACER UN PRODUCTO HAY <b>ETAPAS</b>, UNA DESPUÉS DE LA OTRA.' },
        { vis: lineaP(L, 0), txt: '1. <b>SE OBTIENE</b>: ' + e[2] + '.' },
        { vis: lineaP(L, 1), txt: '2. <b>SE ELABORA</b>: ' + e[4] + '.' },
        { vis: lineaP(L, 2), txt: '3. <b>SE VENDE</b>: ' + e[6] + '.' },
        { vis: lineaP(L, 2) + card('🌾 CAMPO ➜ 🏭 FÁBRICA ➜ 🏪 NEGOCIO'), txt: 'LAS ETAPAS VAN <b>SIEMPRE EN ORDEN</b>: NO SE PUEDE VENDER ALGO QUE TODAVÍA NO SE HIZO.' }]; });
  } };
  M.etapas_prod_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    ordenar(el, api, function () { var e = ETAPP[N.rot(ETAPP.length, u)]; return { cons: 'ORDENÁ LAS ETAPAS DEL ' + e[0] + '.', items: [e[1] + ' ' + e[2], e[3] + ' ' + e[4], e[5] + ' ' + e[6]], bien: '¡CAMPO, FÁBRICA Y NEGOCIO!' }; });
  } };
  var TPAN = [['🌾', 'CAMPO', 'EL <b>TRIGO</b> CRECE EN EL CAMPO Y SE COSECHA.'], ['🚚', 'CAMIÓN', 'UN CAMIÓN LO LLEVA AL MOLINO.'], ['⚙️', 'MOLINO', 'EN EL <b>MOLINO</b> MUELEN EL TRIGO Y SE HACE <b>HARINA</b>.'], ['🥖', 'PANADERÍA', 'EN LA <b>PANADERÍA</b> AMASAN Y HORNEAN EL PAN.'], ['🧒', 'COMPRAMOS', 'Y NOSOTROS LO <b>COMPRAMOS</b>.']];
  M.trigo_pan = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = TPAN.map(function (q, k) { return { vis: lineaP(TPAN, k), txt: q[2] }; });
      P.push({ vis: lineaP(TPAN, 4) + card('⚠️ SI FALTA UNA ETAPA, EL PAN NO LLEGA'), txt: 'CADA ETAPA NECESITA PERSONAS QUE TRABAJEN. SI FALTA UNA, EL PAN NO LLEGA.' }); return P; });
  } };
  var TPX = [['¿DÓNDE SE HACE LA HARINA?', '⚙️ EN EL MOLINO'], ['¿DÓNDE CRECE EL TRIGO?', '🌾 EN EL CAMPO'], ['¿DÓNDE SE HORNEA EL PAN?', '🥖 EN LA PANADERÍA'], ['¿QUÉ LLEVA EL TRIGO HASTA EL MOLINO?', '🚚 UN CAMIÓN']];
  M.trigo_pan_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, OPS = TPX.map(function (x) { return x[1]; });
    elegir(el, api, function () { var q = TPX[N.rot(TPX.length, u)]; return { cons: q[0], html: '<div class="md-emo">🍞</div>', ops: mezclar([q[1]].concat(mezclar(OPS.filter(function (x) { return x !== q[1]; })).slice(0, 2))), ok: q[1], ayuda: 'CAMPO ➜ CAMIÓN ➜ MOLINO ➜ PANADERÍA.', bien: '¡SÍ! ' + q[1].replace(/^\S+ /, '') + '.' }; });
  } };
  var TPROD = [['🧑‍🌾', 'AGRICULTOR', 'SIEMBRA Y COSECHA EN EL CAMPO'], ['🤠', 'TAMBERA', 'ORDEÑA LAS VACAS EN EL TAMBO'], ['🧑‍✈️', 'CHOFER', 'MANEJA EL CAMIÓN QUE LLEVA LA LECHE'], ['👷', 'OPERARIA', 'MANEJA LAS MÁQUINAS DE LA FÁBRICA'], ['🧑‍💼', 'VENDEDOR', 'VENDE EL PRODUCTO EN EL NEGOCIO']];
  M.trabajos_prod = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = TPROD.map(function (q, k) { return { vis: fila(TPROD.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: 'LA PERSONA <b>' + q[1] + '</b> ' + q[2] + '.' }; });
      P.push({ vis: fila(TPROD.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('🤝 ' + TPROD.length + ' TRABAJOS PARA UN SOLO PRODUCTO'), txt: 'UN PRODUCTO LO HACEN <b>MUCHAS PERSONAS</b>: CADA UNA HACE UNA PARTE.' }); return P; });
  } };
  M.trabajos_prod_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = TPROD[N.rot(TPROD.length, u)]; return { cons: 'PISTA: «' + q[2] + '». ¿QUIÉN ES?', html: '<div class="md-emo">🔎</div>', ops: mezclar([q].concat(mezclar(TPROD.filter(function (x) { return x !== q; })).slice(0, 2))).map(function (x) { return x[0] + ' ' + x[1]; }), ok: q[0] + ' ' + q[1], ayuda: 'PENSÁ DÓNDE TRABAJA: CAMPO, TAMBO, CAMIÓN, FÁBRICA O NEGOCIO.', bien: '¡SÍ! ES ' + q[1] + '.' }; });
  } };
  var CUIDT = [['🧢', 'GORRO', 'EL <b>GORRO</b>: ASÍ EL PELO NO CAE EN LA COMIDA.'], ['😷', 'BARBIJO', 'EL <b>BARBIJO</b>: CUBRE LA BOCA Y LA NARIZ.'], ['🧤', 'GUANTES', 'LOS <b>GUANTES</b>: LAS MANOS NO TOCAN LOS ALIMENTOS.'], ['⏰', 'HORARIOS', 'TRABAJAN CON <b>HORARIOS</b> Y DESCANSAN PARA COMER.']];
  M.cuidarse_trab = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">👷</div>', txt: 'EN LA FÁBRICA DE ALIMENTOS, LAS PERSONAS SE PREPARAN ANTES DE TRABAJAR.' }];
      CUIDT.forEach(function (q, k) { P.push({ vis: '<div class="md-emo">👷</div>' + fila(CUIDT.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: q[2] }); });
      P.push({ vis: '<div class="md-emo">👷</div>' + fila(CUIDT.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('🛡️ SE CUIDAN ELLAS Y LOS ALIMENTOS QUEDAN LIMPIOS'), txt: 'ASÍ <b>SE CUIDAN</b> Y LOS ALIMENTOS QUEDAN <b>LIMPIOS</b>.' }); return P; });
  } };
  var CTX = [['🧤 USA GUANTES', 0], ['🧢 SE PONE EL GORRO', 0], ['😷 USA BARBIJO', 0], ['🍽️ DESCANSA PARA COMER', 0], ['✋ TOCA LA COMIDA CON LAS MANOS SUCIAS', 1], ['💇 TRABAJA CON EL PELO SUELTO SOBRE LA OLLA', 1], ['😫 NO DESCANSA NUNCA', 1], ['🤧 ESTORNUDA SOBRE LOS ALIMENTOS', 1]];
  M.cuidarse_trab_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(CTX.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(CTX.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿SE CUIDA AL TRABAJAR?', cajas: ['✅ SE CUIDA', '❌ NO SE CUIDA'], items: mezclar(it).map(function (x, i) { return { v: 't' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // ================= SOCIALES 2.º · misión 2: artesanía e industria =================
  function dosCol(ta, tb, A, B) { return '<div class="md-2esc"><div class="campo"><h4>' + ta + '</h4>' + A.map(function (c) { return ficha(c[0], c[1]); }).join('') + '</div><div class="ciudad"><h4>' + tb + '</h4>' + B.map(function (c) { return ficha(c[0], c[1]); }).join('') + '</div></div>'; }
  var ALFM = [['🥚', 'JUNTA', 'JUNTA HARINA, MANTECA, AZÚCAR Y HUEVOS, Y MIDE TODO CON UNA <b>TAZA</b>'], ['🥣', 'MASA', 'MEZCLA CON LAS MANOS Y HACE LA <b>MASA</b>'], ['🪵', 'TAPITAS', 'ESTIRA CON EL PALOTE Y CORTA LAS <b>TAPITAS</b>'], ['🔥', 'HORNEA', '<b>HORNEA</b> LAS TAPITAS'], ['🍯', 'RELLENA', 'PONE <b>DULCE DE LECHE</b> Y JUNTA DOS TAPITAS']];
  M.alfajor_mano = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">👵🏻 🏠</div>', txt: 'DOÑA ELSA HACE ALFAJORES EN SU COCINA, CON LA RECETA DE SU ABUELA.' }];
      ALFM.forEach(function (q, k) { P.push({ vis: lineaP(ALFM, k), txt: (k + 1) + '. ' + q[2] + '.' }); });
      P.push({ vis: lineaP(ALFM, 4) + card('✋ TODO A MANO: ES <b>ARTESANAL</b>'), txt: 'LO HACE <b>A MANO</b>, DE A POCO, SOLA O CON SU HIJA. ESO ES <b>ARTESANAL</b>.' }); return P; });
  } };
  var ALFX = [['DEL ALFAJOR', ['🥣 HACE LA MASA', '🔥 HORNEA LAS TAPITAS', '🍯 PONE DULCE DE LECHE']], ['DEL PAN', ['🥣 HACE LA MASA', '🔥 LO HORNEA', '🛍️ VENDE EL PAN']], ['DEL ALFAJOR', ['🪵 CORTA LAS TAPITAS', '🔥 LAS HORNEA', '🍯 LAS RELLENA']]];
  M.alfajor_mano_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    ordenar(el, api, function () { var q = ALFX[N.rot(ALFX.length, u)]; return { cons: 'ORDENÁ LOS PASOS ' + q[0] + ' HECHO A MANO.', items: q[1], bien: '¡HECHO A MANO, PASO A PASO!' }; });
  } };
  M.artesanal_pocos = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    var alf = function (n) { var s = '<svg viewBox="0 0 380 120" class="md-svg">', T = [20, 27, 17, 24, 22, 29]; for (var i = 0; i < n; i++) { var r = T[i], x = 32 + i * 63; s += '<ellipse cx="' + x + '" cy="70" rx="' + r + '" ry="' + (r * 0.45) + '" fill="#D7A86E" stroke="#8D6E63" stroke-width="3"/><rect x="' + (x - r) + '" y="' + (62 - r * 0.1) + '" width="' + (2 * r) + '" height="8" fill="#8D4F2B"/>'; } return s + '</svg>'; };
    escena(el, '', function () { return [{ vis: alf(3), txt: 'DOÑA ELSA HACE <b>POCOS</b> ALFAJORES POR DÍA.' },
      { vis: alf(6), txt: '¡MIRÁ! <b>NINGUNO ES IGUAL</b>: ALGUNOS SALEN MÁS GRANDES Y OTROS MÁS CHICOS.' },
      { vis: alf(6) + fila(ficha('☕', 'TAZA') + ficha('🪵', 'PALOTE') + ficha('🥄', 'CUCHARA')), txt: 'USA HERRAMIENTAS <b>SIMPLES</b>, DE COCINA.' },
      { vis: alf(6) + fila(ficha('🏘️', 'VECINOS') + ficha('🎪', 'FERIA')), txt: 'LOS VENDE A SUS <b>VECINOS</b> Y EN LA <b>FERIA</b> DEL BARRIO.' },
      { vis: alf(6) + card('✋ ARTESANAL: A MANO, POCOS Y DISTINTOS'), txt: 'ASÍ ES LO <b>ARTESANAL</b>: A MANO, POCOS Y CADA UNO DISTINTO.' }]; });
  } };
  var ARTX = [['¿CUÁNTOS ALFAJORES HACE DOÑA ELSA POR DÍA?', ['🤏 POCOS', '🏭 MILES'], 0], ['¿LOS ALFAJORES DE DOÑA ELSA SON TODOS IGUALES?', ['🔀 NO, SON DISTINTOS', '🟰 SÍ, IGUALITOS'], 0], ['¿DÓNDE VENDE SUS ALFAJORES?', ['🎪 EN LA FERIA DEL BARRIO', '🌎 EN TODO EL PAÍS'], 0], ['¿CON QUÉ MIDE LOS INGREDIENTES?', ['☕ CON UNA TAZA', '⚙️ CON UNA MÁQUINA'], 0]];
  M.artesanal_pocos_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = ARTX[N.rot(ARTX.length, u)]; return { cons: q[0], html: '<div class="md-emo">👵🏻</div>', ops: mezclar(q[1].slice()), ok: q[1][q[2]], ayuda: 'LO ARTESANAL SE HACE A MANO, DE A POCO Y CON COSAS SIMPLES.', bien: '¡SÍ! ' + q[1][q[2]].replace(/^\S+ /, '') + '.' }; });
  } };
  var FALF = [['⚙️', 'TAPITAS', 'UNA MÁQUINA HACE Y CORTA MILES DE <b>TAPITAS</b>'], ['🍯', 'RELLENO', 'OTRA MÁQUINA PONE EL <b>DULCE DE LECHE</b>'], ['🧑‍🔧', 'CONTROLA', 'UNA PERSONA <b>CONTROLA</b> QUE LAS MÁQUINAS ANDEN BIEN'], ['🔍', 'REVISA', 'OTRA PERSONA <b>REVISA</b> QUE LOS ALFAJORES SALGAN BIEN'], ['📦', 'CAJAS', 'SE ENVUELVEN Y SE CARGAN EN <b>CAJAS</b> PARA LOS CAMIONES']];
  M.fabrica_alf = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🏭</div>', txt: 'EN LA <b>FÁBRICA</b> DE ALFAJORES TRABAJAN MUCHAS PERSONAS Y MUCHAS MÁQUINAS, SOBRE UNA <b>CINTA</b>.' }];
      FALF.forEach(function (q, k) { P.push({ vis: lineaP(FALF, k), txt: (k + 1) + '. ' + q[2] + '.' }); });
      P.push({ vis: lineaP(FALF, 4) + card('🏭 INDUSTRIA: MÁQUINAS Y PERSONAS'), txt: 'ESO ES LA <b>INDUSTRIA</b>: MUCHOS PRODUCTOS IGUALES, HECHOS CON MÁQUINAS.' }); return P; });
  } };
  var FAX = [['⚙️ CORTA MILES DE TAPITAS', 1], ['🍯 PONE EL DULCE DE LECHE', 1], ['🎁 ENVUELVE LOS ALFAJORES', 1], ['🧑‍🔧 CONTROLA LAS MÁQUINAS', 0], ['🔍 REVISA QUE SALGAN BIEN', 0], ['📦 CARGA LAS CAJAS EN EL CAMIÓN', 0]];
  M.fabrica_alf_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { return { tit: 'EN LA FÁBRICA, ¿QUIÉN LO HACE?', cajas: ['🧑 UNA PERSONA', '⚙️ UNA MÁQUINA'], items: mezclar(FAX.slice()).map(function (x, i) { return { v: 'f' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  var ARTI = [['DÓNDE', ['🏠', 'EN UNA COCINA'], ['🏭', 'EN UNA FÁBRICA']], ['CÓMO', ['✋', 'A MANO'], ['⚙️', 'CON MÁQUINAS']], ['CUÁNTOS', ['🤏', 'POCOS'], ['🔢', 'MILES']], ['FORMA', ['🔀', 'TODOS DISTINTOS'], ['🟰', 'TODOS IGUALES']], ['ADÓNDE', ['🎪', 'AL BARRIO'], ['🌎', 'A TODO EL PAÍS']]];
  M.art_ind = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: dosCol('✋ ARTESANAL', '🏭 INDUSTRIAL', [], []), txt: 'COMPAREMOS LOS ALFAJORES <b>ARTESANALES</b> Y LOS <b>INDUSTRIALES</b>.' }];
      ARTI.forEach(function (q, k) { var S = ARTI.slice(0, k + 1); P.push({ vis: dosCol('✋ ARTESANAL', '🏭 INDUSTRIAL', S.map(function (x) { return x[1]; }), S.map(function (x) { return x[2]; })), txt: q[0] + ': ARTESANAL, <b>' + q[1][1] + '</b>; INDUSTRIAL, <b>' + q[2][1] + '</b>.' }); });
      return P; });
  } };
  var AIX = [['UNA MÁQUINA HACE 1.000 ALFAJORES POR HORA.', 1], ['DOÑA MARTA HACE 20 ALFAJORES A MANO.', 0], ['TODOS TIENEN EL MISMO ENVOLTORIO Y VIAJAN A TODO EL PAÍS.', 1], ['CADA ALFAJOR SALE DE UN TAMAÑO DISTINTO.', 0], ['LOS VENDE EN LA FERIA DEL BARRIO.', 0], ['UNA CINTA LLEVA LOS ALFAJORES DE MÁQUINA EN MÁQUINA.', 1]];
  M.art_ind_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = AIX[N.rot(AIX.length, u)]; return { cons: 'TARJETA: «' + q[0] + '» ¿ES ARTESANAL O INDUSTRIAL?', html: '<div class="md-emo">🍪</div>', ops: ['✋ ARTESANAL', '🏭 INDUSTRIAL'], ok: q[1] ? '🏭 INDUSTRIAL' : '✋ ARTESANAL', ayuda: 'A MANO Y POCOS: ARTESANAL. MÁQUINAS Y MILES IGUALES: INDUSTRIAL.', bien: '¡SÍ! ES ' + (q[1] ? 'INDUSTRIAL' : 'ARTESANAL') + '.' }; });
  } };
  var HERRM = [['🪵', 'PALOTE', '👩‍🍳', 'LA PANADERA', 'ESTIRA LA MASA'], ['🔨', 'MARTILLO', '🧑‍🔧', 'EL CARPINTERO', 'CLAVA LOS CLAVOS'], ['🪡', 'AGUJA', '🧵', 'LA COSTURERA', 'COSE LA ROPA'], ['✂️', 'TIJERA', '💇', 'LA PELUQUERA', 'CORTA EL PELO'], ['🥄', 'CUCHARA', '👵🏻', 'DOÑA ELSA', 'PONE EL DULCE DE LECHE']];
  M.herramienta_mano = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('h', 'Herramienta', HERRM.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var h = HERRM[+(o.h || 0)] || HERRM[0];
      return [{ vis: '<div class="md-emo">' + h[0] + '</div><p class="md-big">' + h[1] + '</p>', txt: 'ESTO ES ' + (/A$/.test(h[1]) ? 'UNA' : 'UN') + ' <b>' + h[1] + '</b>: UNA <b>HERRAMIENTA</b>.' },
        { vis: '<div class="md-emo">' + h[2] + ' ' + h[0] + '</div>', txt: h[3] + ' LO USA CON LA MANO: ' + h[4] + '.' },
        { vis: '<div class="md-emo">' + h[2] + ' ' + h[0] + '</div>' + card('💪 LA FUERZA LA PONE LA PERSONA'), txt: 'LA HERRAMIENTA AYUDA, PERO <b>LA FUERZA LA PONE LA PERSONA</b>. NO TIENE MOTOR.' }]; });
  } };
  M.herramienta_mano_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = HERRM[N.rot(HERRM.length, u)]; return { cons: '¿QUÉ HERRAMIENTA USA ' + q[3] + ' PARA ESTO: ' + q[4] + '?', html: '<div class="md-emo">' + q[2] + '</div>', ops: mezclar([q].concat(mezclar(HERRM.filter(function (x) { return x !== q; })).slice(0, 2))).map(function (x) { return x[0] + ' ' + x[1]; }), ok: q[0] + ' ' + q[1], ayuda: 'PENSÁ QUÉ OBJETO SE USA CON LA MANO PARA ESE TRABAJO.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };
  M.maquina_motor = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    var reloj = function (a, b) { return dosCol('✋ A MANO', '⚙️ CON MÁQUINA', a, b); };
    escena(el, '', function () { return [{ vis: reloj([['🥄', 'BATIR'], ['⏰', 'MUCHO TIEMPO']], []), txt: 'BATIR A MANO LLEVA <b>MUCHO TIEMPO</b> Y CANSA LOS BRAZOS.' },
      { vis: reloj([['🥄', 'BATIR'], ['⏰', 'MUCHO TIEMPO']], [['🌀', 'BATIDORA'], ['⚡', 'ENSEGUIDA']]), txt: 'CON UNA <b>BATIDORA</b> SE TERMINA <b>ENSEGUIDA</b>.' },
      { vis: '<div class="md-emo">🌀 🔌</div>' + card('⚙️ LA MÁQUINA TIENE MOTOR O USA ELECTRICIDAD'), txt: 'LA BATIDORA ES UNA <b>MÁQUINA</b>: TIENE <b>MOTOR</b> Y FUNCIONA ENCHUFADA.' },
      { vis: '<div class="md-emo">🏭 🧑‍🔧</div>', txt: 'EN LA FÁBRICA HAY MÁQUINAS ENORMES. LAS MANEJAN PERSONAS QUE <b>APRENDIERON</b> A USARLAS.' }]; });
  } };
  var MQX = [['🪵 PALOTE', 0], ['🔨 MARTILLO', 0], ['🪡 AGUJA', 0], ['✂️ TIJERA', 0], ['🌀 BATIDORA ELÉCTRICA', 1], ['🧺 LAVARROPAS', 1], ['🚜 TRACTOR', 1], ['⚙️ AMASADORA ENCHUFADA', 1]];
  M.maquina_motor_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(MQX.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(MQX.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿HERRAMIENTA O MÁQUINA? PENSÁ: ¿TIENE MOTOR?', cajas: ['✋ HERRAMIENTA', '⚙️ MÁQUINA'], items: mezclar(it).map(function (x, i) { return { v: 'q' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  var ALFP = [['MAICENA', '#FFF3E0', '#FFFFFF', 'DE <b>MAICENA</b>: TAPITAS SUAVES, DULCE DE LECHE Y <b>COCO</b> EN EL BORDE.', 'TIENE COCO RALLADO EN EL BORDE.'], ['CHOCOLATE', '#5D4037', '#3E2723', 'DE <b>CHOCOLATE</b>: TODO CUBIERTO DE CHOCOLATE.', 'ESTÁ CUBIERTO DE CHOCOLATE.'], ['MERENGUE', '#FAFAFA', '#E0E0E0', 'CON <b>MERENGUE</b>: UNA CAPA BLANCA, DULCE Y CROCANTE.', 'TIENE UNA CAPA BLANCA Y CROCANTE.'], ['FRUTA', '#D7A86E', '#C62828', 'CON <b>DULCE DE FRUTA</b> EN EL MEDIO, EN VEZ DE DULCE DE LECHE.', 'TIENE DULCE DE FRUTA ROJO EN EL MEDIO.']];
  function alfD(q) { var borde = q[0] === 'MAICENA' ? '#FFFDE7' : q[1]; return '<svg viewBox="0 0 220 120" class="md-svg"><ellipse cx="110" cy="88" rx="80" ry="20" fill="' + q[1] + '" stroke="#8D6E63" stroke-width="3"/><rect x="30" y="56" width="160" height="30" fill="' + (q[0] === 'FRUTA' ? '#C62828' : q[0] === 'CHOCOLATE' ? '#3E2723' : '#8D4F2B') + '"/><ellipse cx="110" cy="50" rx="80" ry="20" fill="' + (q[0] === 'MERENGUE' ? '#FFFFFF' : q[1]) + '" stroke="#8D6E63" stroke-width="3"/>' + (q[0] === 'MAICENA' ? '<g fill="' + borde + '" stroke="#BCAAA4">' + [40, 70, 100, 130, 160, 185].map(function (x) { return '<circle cx="' + x + '" cy="' + (x < 60 || x > 170 ? 72 : 80) + '" r="6"/>'; }).join('') + '</g>' : '') + '</svg>'; }
  M.alfajores_pais = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Alfajor', ALFP.map(function (x, i) { return [i, x[0]]; }), 0), function (o) { var q = ALFP[+(o.a || 0)] || ALFP[0];
      return [{ vis: '<div class="md-emo">🇦🇷</div>', txt: 'EN LA ARGENTINA SE HACEN ALFAJORES EN <b>MUCHOS LUGARES</b>.' },
        { vis: alfD(q), txt: 'ESTE ES ' + q[3] },
        { vis: '<div class="md-fila">' + ALFP.map(function (x) { return '<div style="width:24%">' + alfD(x) + '</div>'; }).join('') + '</div>' + card('🍪 EL MISMO PRODUCTO, DISTINTO EN CADA LUGAR'), txt: 'ES EL <b>MISMO PRODUCTO</b>, PERO CADA LUGAR LO HACE <b>DISTINTO</b>.' }]; });
  } };
  M.alfajores_pais_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = ALFP[N.rot(ALFP.length, u)]; return { cons: 'PISTA: «' + q[4] + '» ¿QUÉ ALFAJOR ES?', html: alfD(q), ops: ALFP.map(function (x) { return x[0]; }), ok: q[0], ayuda: 'COCO: MAICENA. CAPA BLANCA: MERENGUE. CAPA MARRÓN: CHOCOLATE.', bien: '¡SÍ! DE ' + q[0] + '.' }; });
  } };
  var PUEF = [['👨‍👩‍👧', 'UNA FAMILIA', '🏭', 'UNA FÁBRICA'], ['✋', 'A MANO', '⚙️', 'CON MÁQUINAS'], ['🔥', 'HORNO DE BARRO', '♨️', 'HORNOS ENORMES'], ['🤏', 'POCOS', '🔢', 'MILES']];
  M.pueblo_fabrica = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: dosCol('🏘️ PUEBLO', '🌆 CIUDAD', [], []), txt: 'MIREMOS DÓNDE SE HACEN LOS ALFAJORES: EN UN <b>PUEBLO</b> Y EN UNA <b>CIUDAD GRANDE</b>.' }];
      PUEF.forEach(function (q, k) { var S = PUEF.slice(0, k + 1); P.push({ vis: dosCol('🏘️ PUEBLO', '🌆 CIUDAD', S.map(function (x) { return [x[0], x[1]]; }), S.map(function (x) { return [x[2], x[3]]; })), txt: 'EN EL PUEBLO: <b>' + q[1] + '</b>. EN LA CIUDAD: <b>' + q[3] + '</b>.' }); });
      P.push({ vis: dosCol('🏘️ PUEBLO', '🌆 CIUDAD', PUEF.map(function (x) { return [x[0], x[1]]; }), PUEF.map(function (x) { return [x[2], x[3]]; })) + card('😋 LOS DOS SON RICOS: CAMBIA LA FORMA DE HACERLOS'), txt: 'LOS DOS SON ALFAJORES RICOS. CAMBIA <b>CÓMO</b> SE HACEN Y <b>CUÁNTOS</b> SE HACEN.' }); return P; });
  } };
  var PFX = [['🔥 EL PANADERO HACE PAN EN SU HORNO DE BARRO', 0], ['👨‍👩‍👧 UNA FAMILIA AMASA A MANO', 0], ['🤏 HACEN POCOS PANES POR DÍA', 0], ['⚙️ CINTAS Y MÁQUINAS EMBOLSAN LOS PANES', 1], ['🔢 SALEN MILES DE PANES IGUALES', 1], ['🚚 LOS CAMIONES LOS LLEVAN A TODO EL PAÍS', 1]];
  M.pueblo_fabrica_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { return { tit: '¿ES DEL PUEBLO O DE LA FÁBRICA?', cajas: ['🏘️ PUEBLO', '🏭 FÁBRICA'], items: mezclar(PFX.slice()).map(function (x, i) { return { v: 'p' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // ================= SOCIALES 2.º · misión 3: normas que nos protegen =================
  var PROTT = [['🧱', 'ALBAÑIL', 'TRABAJA EN UNA OBRA', [['⛑️', 'CASCO', 'LA CABEZA, SI CAE ALGO'], ['🥾', 'BOTAS FUERTES', 'LOS PIES']]], ['🍳', 'COCINERA', 'COCINA PARA MUCHAS PERSONAS', [['🧢', 'GORRO', 'LA COMIDA: EL PELO NO CAE'], ['🧤', 'GUANTES', 'LAS MANOS Y LA COMIDA']]], ['💡', 'ELECTRICISTA', 'ARREGLA CABLES', [['🧤', 'GUANTES ESPECIALES', 'LAS MANOS DE LA ELECTRICIDAD'], ['🥾', 'BOTAS DE GOMA', 'LOS PIES']]], ['🚒', 'BOMBERA', 'APAGA INCENDIOS', [['⛑️', 'CASCO', 'LA CABEZA'], ['🧥', 'TRAJE ESPECIAL', 'EL CUERPO DEL FUEGO']]]];
  M.proteger_trab = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('t', 'Trabajo', PROTT.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var t = PROTT[+(o.t || 0)] || PROTT[0], P = [{ vis: '<div class="md-emo">📋</div>' + card('NORMA: UNA REGLA QUE TODOS CUMPLEN'), txt: 'UNA <b>NORMA</b> ES UNA REGLA. EN EL TRABAJO, LAS <b>NORMAS DE SEGURIDAD</b> CUIDAN A LAS PERSONAS.' },
        { vis: '<div class="md-emo">' + t[0] + '</div><p class="md-big">' + t[1] + '</p>', txt: 'ESTA PERSONA ES ' + t[1] + ': ' + t[2] + '.' }];
      t[3].forEach(function (q, k) { P.push({ vis: '<div class="md-emo">' + t[0] + '</div>' + fila(t[3].slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: 'SE PONE <b>' + q[1] + '</b>: CUIDA ' + q[2] + '.' }); });
      P.push({ vis: '<div class="md-emo">' + t[0] + '</div>' + fila(t[3].map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('🛡️ CADA TRABAJO SE PROTEGE'), txt: 'CADA TRABAJO TIENE SU FORMA DE <b>PROTEGERSE</b>.' }); return P; });
  } };
  var PTX = [['EL ALBAÑIL QUIERE CUIDARSE LA CABEZA EN LA OBRA.', '⛑️ CASCO'], ['LA COCINERA SE TAPA EL PELO PARA QUE NO CAIGA EN LA COMIDA.', '🧢 GORRO'], ['EL ALBAÑIL QUIERE CUIDARSE LOS PIES.', '🥾 BOTAS'], ['EL ELECTRICISTA SE CUIDA LAS MANOS DE LA ELECTRICIDAD.', '🧤 GUANTES'], ['LA BOMBERA CUIDA SU CUERPO DEL FUEGO.', '🧥 TRAJE ESPECIAL']];
  M.proteger_trab_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, OPS = ['⛑️ CASCO', '🧢 GORRO', '🥾 BOTAS', '🧤 GUANTES', '🧥 TRAJE ESPECIAL'];
    elegir(el, api, function () { var q = PTX[N.rot(PTX.length, u)]; return { cons: 'PISTA: «' + q[0] + '» ¿QUÉ SE PONE?', html: '<div class="md-emo">🛡️</div>', ops: mezclar([q[1]].concat(mezclar(OPS.filter(function (x) { return x !== q[1]; })).slice(0, 2))), ok: q[1], ayuda: 'PENSÁ QUÉ PARTE DEL CUERPO QUIERE CUIDAR.', bien: '¡SÍ! ' + q[1].replace(/^\S+ /, '') + '.' }; });
  } };
  var CARTT = [['peligro', '⚡', 'PELIGRO', 'AVISA QUE HAY UN <b>PELIGRO</b>, COMO ELECTRICIDAD.', 'triangulo', '#FDD835'], ['salida', '🚪', 'SALIDA', 'MUESTRA POR DÓNDE <b>SALIR</b> SI HAY UNA EMERGENCIA.', 'rect', '#43A047'], ['matafuego', '🧯', 'MATAFUEGO', 'MUESTRA DÓNDE ESTÁ EL <b>MATAFUEGO</b> PARA APAGAR UN FUEGO.', 'rect', '#E53935'], ['casco', '⛑️', 'USAR CASCO', 'DICE QUE ES <b>OBLIGATORIO</b> PONERSE CASCO.', 'circulo', '#1E88E5'], ['prohibido', '🚶', 'NO PASAR', 'DICE QUE ESTÁ <b>PROHIBIDO</b> PASAR.', 'prohibido', '#E53935']];
  function cartelT(c, w) { w = w || 120; var s = '<svg viewBox="0 0 120 120" width="' + w + '" height="' + w + '">';
    if (c[4] === 'triangulo') s += '<polygon points="60,8 114,108 6,108" fill="' + c[5] + '" stroke="#212121" stroke-width="5"/><text x="60" y="92" font-size="44" text-anchor="middle">' + c[1] + '</text>';
    else if (c[4] === 'rect') s += '<rect x="8" y="20" width="104" height="80" rx="8" fill="' + c[5] + '"/><text x="60" y="76" font-size="44" text-anchor="middle">' + c[1] + '</text>';
    else if (c[4] === 'circulo') s += '<circle cx="60" cy="60" r="52" fill="' + c[5] + '"/><text x="60" y="76" font-size="46" text-anchor="middle">' + c[1] + '</text>';
    else s += '<circle cx="60" cy="60" r="50" fill="#fff" stroke="' + c[5] + '" stroke-width="10"/><text x="60" y="76" font-size="44" text-anchor="middle">' + c[1] + '</text><line x1="25" y1="25" x2="95" y2="95" stroke="' + c[5] + '" stroke-width="10"/>';
    return s + '</svg>'; }
  M.carteles_trab = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🏭</div>', txt: 'EN LOS LUGARES DE TRABAJO HAY <b>CARTELES</b> QUE AVISAN Y CUIDAN.' }];
      CARTT.forEach(function (c) { P.push({ vis: '<div style="text-align:center">' + cartelT(c, 130) + '</div><p class="md-big">' + c[2] + '</p>', txt: 'ESTE CARTEL ' + c[3] }); });
      P.push({ vis: '<div style="text-align:center">' + CARTT.map(function (c) { return cartelT(c, 64); }).join(' ') + '</div>' + card('👀 LEEMOS LOS CARTELES Y LOS RESPETAMOS'), txt: 'LOS CARTELES TAMBIÉN SON <b>NORMAS</b>: LOS LEEMOS Y LOS <b>RESPETAMOS</b>.' }); return P; });
  } };
  M.carteles_trab_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var c = CARTT[N.rot(CARTT.length, u)]; return { cons: '¿QUÉ AVISA ESTE CARTEL?', html: '<div style="text-align:center">' + cartelT(c, 110) + '</div>', ops: mezclar([c].concat(mezclar(CARTT.filter(function (x) { return x !== c; })).slice(0, 2))).map(function (x) { return x[2]; }), ok: c[2], ayuda: 'MIRÁ EL DIBUJO DEL MEDIO Y EL COLOR DEL CARTEL.', bien: '¡SÍ! ' + c[2] + '.' }; });
  } };
  var ETQ = [{ nom: 'YOGUR DE FRUTILLA', ing: 'LECHE, FRUTILLA Y AZÚCAR', peso: '190 G', vence: 20, fab: 'LÁCTEOS DEL SUR', e: '🥣' }, { nom: 'GALLETITAS DE AVENA', ing: 'HARINA, AVENA Y MIEL', peso: '150 G', vence: 28, fab: 'DULCE HORNO', e: '🍪' }, { nom: 'MERMELADA DE DURAZNO', ing: 'DURAZNO Y AZÚCAR', peso: '400 G', vence: 15, fab: 'LA CHACRA', e: '🍑' }];
  var ETR = [['nom', '🏷️ NOMBRE', 'EL <b>NOMBRE</b> DEL PRODUCTO.'], ['ing', '📝 INGREDIENTES', 'LOS <b>INGREDIENTES</b>: DE QUÉ ESTÁ HECHO.'], ['peso', '⚖️ PESO', 'CUÁNTO <b>PESA</b>.'], ['vence', '📅 VENCE', 'LA <b>FECHA DE VENCIMIENTO</b>: HASTA CUÁNDO SE PUEDE COMER.'], ['fab', '🏭 LO HIZO', 'QUIÉN LO <b>FABRICÓ</b>.']];
  function etqD(q, on) { return '<div class="md-etq"><h4>' + q.e + ' ' + q.nom + '</h4>' + ETR.slice(1).map(function (r) { return '<p class="' + (on === r[0] ? 'on' : '') + '"><b>' + r[1].replace(/^\S+ /, '') + ':</b> ' + (r[0] === 'vence' ? 'DÍA ' + q.vence : q[r[0]]) + '</p>'; }).join('') + '</div>'; }
  M.etiqueta_prod = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('q', 'Producto', ETQ.map(function (x, i) { return [i, x.nom]; }), 0), function (o) { var q = ETQ[+(o.q || 0)] || ETQ[0];
      var P = [{ vis: etqD(q, ''), txt: 'LOS PRODUCTOS TIENEN UNA <b>ETIQUETA</b> CON INFORMACIÓN. LEAMOS CADA RENGLÓN.' }];
      ETR.forEach(function (r) { P.push({ vis: etqD(q, r[0]).replace('<h4>', r[0] === 'nom' ? '<h4 class="on">' : '<h4>'), txt: r[1] + ': ' + r[2] }); }); return P; });
  } };
  M.etiqueta_prod_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, PR = [];
    ETQ.forEach(function (q) { PR.push([q, '¿CÓMO SE LLAMA EL PRODUCTO?', q.nom, ETQ.map(function (x) { return x.nom; })]); PR.push([q, '¿QUIÉN LO FABRICÓ?', q.fab, ETQ.map(function (x) { return x.fab; })]); PR.push([q, '¿CUÁNTO PESA?', q.peso, ETQ.map(function (x) { return x.peso; })]); });
    elegir(el, api, function () { var r = PR[N.rot(PR.length, u)]; return { cons: 'LEÉ LA ETIQUETA. ' + r[1], html: etqD(r[0], ''), ops: mezclar(r[3].slice()), ok: r[2], ayuda: 'BUSCÁ EL RENGLÓN QUE CORRESPONDE.', bien: '¡SÍ! ' + r[2] + '.' }; });
  } };
  var VENC = [[10, 20], [25, 20], [5, 12], [18, 9], [14, 14]];
  M.vencimiento_prod = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('v', 'Caso', VENC.map(function (x, i) { return [i, 'HOY ' + x[0] + ' · VENCE ' + x[1]]; }), 0), function (o) { var v = VENC[+(o.v || 0)] || VENC[0], ok = v[0] <= v[1];
      return [{ vis: '<div class="md-emo">🥣</div>' + card('📅 VENCE: DÍA ' + v[1]), txt: 'EL YOGUR DICE: <b>VENCE EL DÍA ' + v[1] + '</b>. HASTA ESE DÍA SE PUEDE COMER SIN PELIGRO.' },
        { vis: '<div class="md-emo">📆</div>' + card('HOY ES EL DÍA ' + v[0]), txt: 'HOY ES EL DÍA <b>' + v[0] + '</b>. ¿YA PASÓ LA FECHA?' },
        { vis: '<div class="md-emo">' + (ok ? '✅' : '🚫') + '</div>' + card(ok ? 'TODAVÍA NO PASÓ: SE PUEDE COMER' : 'YA PASÓ: ESTÁ VENCIDO'), txt: ok ? v[0] + ' NO PASÓ A ' + v[1] + ': <b>SE PUEDE COMER</b>.' : v[0] + ' YA PASÓ A ' + v[1] + ': ESTÁ <b>VENCIDO</b>. ¡NO SE COME!' },
        { vis: '<div class="md-emo">🛒 👀</div>' + card('MIRÁ LA FECHA ANTES DE COMPRAR'), txt: 'EN EL SÚPER MIRAMOS LA FECHA. SI ESTÁ VENCIDO, LE AVISAMOS A UN ADULTO.' }]; });
  } };
  M.vencimiento_prod_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var v = R(8, 28), h = R(3, 30); if (h === v) h++; return { cons: 'LA ETIQUETA DICE «VENCE: DÍA ' + v + '». HOY ES EL DÍA ' + h + '. ¿SE PUEDE COMER?', html: '<div class="md-emo">🥛</div>', ops: ['✅ SÍ, SE PUEDE', '🚫 NO, ESTÁ VENCIDO'], ok: h <= v ? '✅ SÍ, SE PUEDE' : '🚫 NO, ESTÁ VENCIDO', ayuda: 'SI HOY ES UN NÚMERO MÁS GRANDE QUE EL DE VENCIMIENTO, YA PASÓ.', bien: h <= v ? '¡SÍ! TODAVÍA NO VENCIÓ.' : '¡BIEN! YA ESTÁ VENCIDO.' }; });
  } };
  var CONSU = [['💲', 'SABER EL PRECIO', 'LOS PRECIOS TIENEN QUE ESTAR <b>A LA VISTA</b> ANTES DE COMPRAR.'], ['📦', 'PRODUCTO SANO', 'EL PRODUCTO TIENE QUE ESTAR <b>SANO</b>: NO ROTO NI VENCIDO.'], ['🏷️', 'INFORMACIÓN', 'TENER LA <b>ETIQUETA</b> PARA SABER QUÉ COMPRAMOS.'], ['🤝', 'BUEN TRATO', 'QUE NOS ATIENDAN CON <b>RESPETO</b>.']];
  M.consumidor_der = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🧑‍🦱🛒</div>' + card('CONSUMIDOR: QUIEN COMPRA Y USA'), txt: 'UN <b>CONSUMIDOR</b> ES LA PERSONA QUE COMPRA Y USA UN PRODUCTO. ¡VOS TAMBIÉN!' }];
      CONSU.forEach(function (c, k) { P.push({ vis: fila(CONSU.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: 'DERECHO ' + (k + 1) + ': ' + c[2] }); });
      P.push({ vis: fila(CONSU.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('⚖️ LOS DERECHOS SE TIENEN QUE RESPETAR'), txt: 'LOS <b>DERECHOS</b> DEL CONSUMIDOR SON COSAS QUE SE TIENEN QUE RESPETAR.' }); return P; });
  } };
  var CNX = [['💲 LAS GALLETITAS TIENEN EL PRECIO A LA VISTA', 0], ['🤝 EL VENDEDOR ATIENDE CON RESPETO', 0], ['🏷️ LA LECHE TIENE SU ETIQUETA', 0], ['❓ NO HAY NINGÚN PRECIO EN EL NEGOCIO', 1], ['💔 TE VENDEN UN JUGUETE ROTO', 1], ['📅 VENDEN UN YOGUR VENCIDO', 1]];
  M.consumidor_der_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { return { tit: '¿SE RESPETAN LOS DERECHOS DEL CONSUMIDOR?', cajas: ['✅ SE RESPETAN', '❌ NO SE RESPETAN'], items: mezclar(CNX.slice()).map(function (x, i) { return { v: 'c' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  var RECL = [['💔', 'UN JUGUETE VINO ROTO', 'QUE LO CAMBIEN', 'JUGUETE ROTO'], ['📅', 'EL YOGUR ESTABA VENCIDO', 'QUE LO CAMBIEN', 'YOGUR VENCIDO'], ['💰', 'A UN TRABAJADOR NO LE PAGARON EL SUELDO', 'QUE LE PAGUEN', 'SUELDO SIN PAGAR']];
  M.reclamar = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('r', 'Problema', RECL.map(function (x, i) { return [i, x[3]]; }), 0), function (o) { var r = RECL[+(o.r || 0)] || RECL[0];
      return [{ vis: '<div class="md-emo">' + r[0] + '</div>' + card(r[1]), txt: 'PROBLEMA: ' + r[1] + '. ¿QUÉ HACEMOS?' },
        { vis: '<div class="md-emo">🗣️</div>' + card('📢 PODEMOS RECLAMAR'), txt: 'TENEMOS DERECHO A <b>RECLAMAR</b>: PEDIR QUE SE ARREGLE.' },
        { vis: '<div class="md-emo">🙂🗣️</div>' + card('🤝 CON RESPETO, SIN GRITAR'), txt: 'LO DECIMOS <b>CON RESPETO</b>: EXPLICAMOS QUÉ PASÓ, SIN GRITAR.' },
        { vis: '<div class="md-emo">✅</div>' + card(r[2]), txt: 'Y LO TIENEN QUE SOLUCIONAR: <b>' + r[2] + '</b>.' }]; });
  } };
  var RCX = [['UN JUGUETE VINO ROTO DE LA FÁBRICA.', 1], ['UN TRABAJADOR NO COBRÓ SU SUELDO DEL MES.', 1], ['EL ARROZ ESTÁ VENCIDO EN EL ESTANTE.', 1], ['A UN TRABAJADOR LE PAGARON TODO A TIEMPO.', 0], ['COMPRÉ UN YOGUR SANO Y CON SU PRECIO A LA VISTA.', 0], ['EL VENDEDOR ME ATENDIÓ CON RESPETO.', 0]];
  M.reclamar_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = RCX[N.rot(RCX.length, u)]; return { cons: 'TARJETA: «' + q[0] + '» ¿SE PUEDE RECLAMAR?', html: '<div class="md-emo">📢</div>', ops: ['✅ SÍ', '❌ NO'], ok: q[1] ? '✅ SÍ' : '❌ NO', ayuda: 'SE RECLAMA CUANDO ALGO ESTÁ MAL: ROTO, VENCIDO O SIN PAGAR.', bien: q[1] ? '¡SÍ! SE RECLAMA CON RESPETO.' : '¡BIEN! ESTÁ TODO EN ORDEN.' }; });
  } };
  var TANT = [['⏰', 'TODO EL DÍA', '🕘', 'CON HORARIO'], ['😩', 'SIN DESCANSO', '☕', 'CON DESCANSO'], ['🚫', 'SIN VACACIONES', '🏖️', 'CON VACACIONES'], ['🧺', 'LAVAR EN EL RÍO', '🌀', 'LAVARROPAS']];
  M.trabajo_antes = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: dosCol('⏳ ANTES', '📅 AHORA', [], []), txt: 'MIREMOS CÓMO <b>CAMBIÓ</b> EL TRABAJO.' }];
      TANT.forEach(function (q, k) { var S = TANT.slice(0, k + 1); P.push({ vis: dosCol('⏳ ANTES', '📅 AHORA', S.map(function (x) { return [x[0], x[1]]; }), S.map(function (x) { return [x[2], x[3]]; })), txt: 'ANTES: <b>' + q[1] + '</b>. AHORA: <b>' + q[3] + '</b>.' }); });
      P.push({ vis: '<div class="md-emo">🧑‍🤝‍🧑📜</div>' + card('📜 LOS TRABAJADORES PIDIERON Y SE HICIERON LEYES'), txt: 'LOS TRABAJADORES SE JUNTARON A PEDIR ESTOS DERECHOS. CON EL TIEMPO SE HICIERON <b>LEYES</b> QUE HOY SE RESPETAN.' }); return P; });
  } };
  var TAX = [['🧺 SE LAVABA LA ROPA A MANO EN EL RÍO', 0], ['😩 SE TRABAJABA TODO EL DÍA SIN DESCANSO', 0], ['🚫 NO HABÍA VACACIONES', 0], ['🌀 SE LAVA LA ROPA CON LAVARROPAS', 1], ['🕘 SE TRABAJA CON HORARIO', 1], ['🏖️ LOS TRABAJADORES TIENEN VACACIONES', 1]];
  M.trabajo_antes_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { return { tit: '¿ES DE ANTES O DE AHORA?', cajas: ['⏳ ANTES', '📅 AHORA'], items: mezclar(TAX.slice()).map(function (x, i) { return { v: 'a' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  var CHIE = [['📚', 'ESTUDIAR', 'IR A LA ESCUELA Y APRENDER'], ['⚽', 'JUGAR', 'JUGAR CON AMIGOS'], ['😴', 'DESCANSAR', 'DORMIR Y DESCANSAR BIEN']];
  M.chicos_estudian = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🧒👧</div>' + card('🚫🏭 LOS CHICOS NO TRABAJAN'), txt: 'HOY HAY UNA LEY: <b>LOS CHICOS NO TRABAJAN</b>.' }];
      CHIE.forEach(function (c, k) { P.push({ vis: '<div class="md-emo">🧒👧</div>' + fila(CHIE.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: 'TIENEN DERECHO A <b>' + c[1] + '</b>: ' + c[2] + '.' }); });
      P.push({ vis: fila(CHIE.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('👨‍👩‍👧 TRABAJAR ES COSA DE ADULTOS'), txt: 'EL TRABAJO ES COSA DE <b>ADULTOS</b>. LOS CHICOS ESTUDIAN, JUEGAN Y DESCANSAN.' }); return P; });
  } };
  var CHX = [['TOMI VA A LA ESCUELA A APRENDER.', 1], ['SOFI JUEGA EN LA PLAZA CON SUS AMIGAS.', 1], ['UN NENE TRABAJA TODO EL DÍA EN UNA FÁBRICA.', 0], ['UNA NENA NO VA A LA ESCUELA PORQUE TIENE QUE TRABAJAR.', 0], ['LOLA DUERME Y DESCANSA BIEN.', 1]];
  M.chicos_estudian_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = CHX[N.rot(CHX.length, u)]; return { cons: '«' + q[0] + '» ¿SE RESPETAN SUS DERECHOS?', html: '<div class="md-emo">🧒</div>', ops: ['✅ SÍ', '❌ NO'], ok: q[1] ? '✅ SÍ' : '❌ NO', ayuda: 'LOS CHICOS TIENEN DERECHO A ESTUDIAR, JUGAR Y DESCANSAR. NO TRABAJAN.', bien: q[1] ? '¡SÍ! SE RESPETAN.' : '¡BIEN! LOS CHICOS NO TIENEN QUE TRABAJAR.' }; });
  } };

  // ================= SOCIALES 2.º · misión 4: los servicios de la ciudad =================
  var SERVT = [['🚌', 'COLECTIVO', 'LLEVA A MUCHAS PERSONAS POR LA CIUDAD'], ['🏥', 'HOSPITAL', 'NOS CURA Y NOS CUIDA LA SALUD'], ['🏫', 'ESCUELA', 'ES DONDE APRENDEMOS'], ['💡', 'LUCES DE LA CALLE', 'ILUMINAN DE NOCHE PARA QUE VEAMOS'], ['🚛', 'RECOLECCIÓN', 'SE LLEVA LA BASURA DE LAS VEREDAS']];
  M.serv_todos = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🏙️</div>', txt: 'HAY SERVICIOS QUE NO SON DE UNA CASA: SON <b>PARA TODOS</b> LOS QUE VIVEN EN LA CIUDAD.' }];
      SERVT.forEach(function (q, k) { P.push({ vis: fila(SERVT.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: q[0] + ' EL SERVICIO DE <b>' + q[1] + '</b>: ' + q[2] + '.' }); });
      P.push({ vis: fila(SERVT.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('🤝 LOS USAMOS Y LOS CUIDAMOS ENTRE TODOS'), txt: 'ESTOS SERVICIOS LOS <b>USAMOS TODOS</b>, POR ESO LOS CUIDAMOS ENTRE TODOS.' }); return P; });
  } };
  var SVX = [['SALE POR LA CANILLA Y LLEGA A LAS CASAS POR CAÑOS.', '🚰 AGUA'], ['PASA POR LA PARADA Y LLEVA A MUCHAS PERSONAS.', '🚌 COLECTIVO'], ['LLEGA POR CABLES Y PRENDE LAS LÁMPARAS.', '💡 LUZ'], ['AHÍ VAMOS CUANDO ESTAMOS ENFERMOS.', '🏥 HOSPITAL'], ['AHÍ APRENDEMOS A LEER Y A ESCRIBIR.', '🏫 ESCUELA'], ['PASA CON UN CAMIÓN Y SE LLEVA LA BASURA.', '🚛 RECOLECCIÓN']];
  M.serv_todos_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, OPS = SVX.map(function (x) { return x[1]; });
    elegir(el, api, function () { var q = SVX[N.rot(SVX.length, u)]; return { cons: 'PISTA: «' + q[0] + '» ¿QUÉ SERVICIO ES?', html: '<div class="md-emo">🔎</div>', ops: mezclar([q[1]].concat(mezclar(OPS.filter(function (x) { return x !== q[1]; })).slice(0, 2))), ok: q[1], ayuda: 'PENSÁ PARA QUÉ SIRVE CADA SERVICIO.', bien: '¡SÍ! ' + q[1].replace(/^\S+ /, '') + '.' }; });
  } };
  var TRHE = [['🧑‍🔧', 'ELECTRICISTA', '🪜 ⛑️', 'ESCALERA Y CASCO', 'SUBE A LOS POSTES Y ARREGLA LOS CABLES CUANDO SE CORTA LA LUZ'], ['👩‍⚕️', 'ENFERMERA', '🌡️', 'TERMÓMETRO', 'MIDE LA FIEBRE Y CUIDA A LOS PACIENTES'], ['🧑‍✈️', 'CHOFER', '🚌', 'COLECTIVO', 'MANEJA SIEMPRE POR EL MISMO RECORRIDO'], ['🧹', 'RECOLECTOR', '🚛', 'CAMIÓN', 'PASA CON EL CAMIÓN Y SE LLEVA LA BASURA'], ['🔧', 'PLOMERO', '🔧', 'LLAVE', 'ARREGLA LOS CAÑOS DEL AGUA']];
  M.trab_herram = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('t', 'Trabajador', TRHE.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var t = TRHE[+(o.t || 0)] || TRHE[0];
      return [{ vis: '<div class="md-emo">' + t[0] + '</div><p class="md-big">' + t[1] + '</p>', txt: 'CADA SERVICIO TIENE SUS <b>TRABAJADORES</b>. ESTE ES ' + (/A$/.test(t[1]) ? 'LA ' : 'EL ') + '<b>' + t[1] + '</b>.' },
        { vis: '<div class="md-emo">' + t[0] + ' ' + t[2] + '</div>' + card('🧰 USA: ' + t[3]), txt: 'SU HERRAMIENTA: <b>' + t[3] + '</b>.' },
        { vis: '<div class="md-emo">' + t[0] + ' ' + t[2] + '</div>' + card(t[4]), txt: 'SU TRABAJO: ' + t[4] + '.' }]; });
  } };
  M.trab_herram_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = TRHE[N.rot(TRHE.length, u)]; return { cons: 'PISTA: «' + q[4] + '». ¿QUIÉN ES?', html: '<div class="md-emo">' + q[2] + '</div>', ops: mezclar([q].concat(mezclar(TRHE.filter(function (x) { return x !== q; })).slice(0, 2))).map(function (x) { return x[0] + ' ' + x[1]; }), ok: q[0] + ' ' + q[1], ayuda: 'MIRÁ LA HERRAMIENTA Y PENSÁ QUIÉN LA USA.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };
  var NSERV = [['🗑️', 'SACAMOS LA BASURA A CUALQUIER HORA', 'LA CALLE SE ENSUCIA', 'SACARLA EN EL HORARIO DEL CAMIÓN'], ['🚏', 'NO ESPERAMOS EN LA PARADA', 'EL COLECTIVO NO PARA', 'ESPERAR EN LA PARADA'], ['🚰', 'DEJAMOS LA CANILLA ABIERTA', 'SE GASTA EL AGUA', 'CERRAR LA CANILLA'], ['💡', 'DEJAMOS LA LUZ PRENDIDA SIN NADIE', 'SE GASTA LA LUZ', 'APAGAR LA LUZ AL SALIR']];
  M.normas_serv = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('n', 'Servicio', NSERV.map(function (x, i) { return [i, x[0] + ' ' + ['BASURA', 'COLECTIVO', 'AGUA', 'LUZ'][i]]; }), 0), function (o) { var n = NSERV[+(o.n || 0)] || NSERV[0];
      return [{ vis: '<div class="md-emo">' + n[0] + '</div>', txt: 'LOS SERVICIOS FUNCIONAN MEJOR SI RESPETAMOS <b>NORMAS</b>.' },
        { vis: '<div class="md-emo">' + n[0] + ' ❌</div>' + card(n[1], 'mal'), txt: 'SI ' + n[1] + '…' },
        { vis: '<div class="md-emo">😟</div>' + card(n[2], 'mal'), txt: '…' + n[2] + '.' },
        { vis: '<div class="md-emo">' + n[0] + ' ✅</div>' + card('NORMA: ' + n[3]), txt: 'LA NORMA ES <b>' + n[3] + '</b>. ASÍ EL SERVICIO FUNCIONA BIEN PARA TODOS.' }]; });
  } };
  var NSX = [['🚰 CIERRO LA CANILLA MIENTRAS ME LAVO LOS DIENTES', 0], ['🗑️ SACO LA BASURA EN EL HORARIO DEL CAMIÓN', 0], ['🚏 ESPERO EL COLECTIVO EN LA PARADA', 0], ['💡 APAGO LA LUZ AL SALIR', 0], ['🚿 DEJO LA CANILLA ABIERTA MIENTRAS ME LAVO LOS DIENTES', 1], ['🗑️ TIRO LA BASURA EN LA VEREDA A CUALQUIER HORA', 1], ['🚌 ESPERO EL COLECTIVO EN LA MITAD DE LA CUADRA', 1], ['🔦 DEJO TODAS LAS LUCES PRENDIDAS', 1]];
  M.normas_serv_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(NSX.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(NSX.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿ESTÁ BIEN O ESTÁ MAL?', cajas: ['✅ BIEN', '❌ MAL'], items: mezclar(it).map(function (x, i) { return { v: 'n' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  var SEMC = [['VERDE', '#43A047', 'CRUZAMOS', '🚶', 2], ['AMARILLO', '#FDD835', 'ATENCIÓN: VA A CAMBIAR', '⚠️', 1], ['ROJO', '#E53935', 'ESPERAMOS EN LA VEREDA', '✋', 0]];
  function semD(on) { var s = '<svg viewBox="0 0 100 220" width="90" height="198"><rect x="18" y="6" width="64" height="200" rx="14" fill="#37474F"/>';
    [['#E53935', 0], ['#FDD835', 1], ['#43A047', 2]].forEach(function (c) { s += '<circle cx="50" cy="' + (42 + c[1] * 64) + '" r="24" fill="' + (on === c[1] ? c[0] : '#607D8B') + '"/>'; }); return s + '</svg>'; }
  M.semaforo_cruce = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Color', SEMC.map(function (x, i) { return [i, x[0]]; }), 0), function (o) { var c = SEMC[+(o.c || 0)] || SEMC[0];
      return [{ vis: '<div style="text-align:center">' + semD(-1) + '</div>', txt: 'EL <b>SEMÁFORO</b> ES UNA NORMA CON COLORES PARA CRUZAR LA CALLE SEGUROS.' },
        { vis: '<div style="text-align:center">' + semD(c[4]) + '</div>' + card('LUZ ' + c[0]), txt: 'SE PRENDE LA LUZ <b>' + c[0] + '</b>.' },
        { vis: '<div style="text-align:center">' + semD(c[4]) + '<span style="font-size:60px">' + c[3] + '</span></div>' + card(c[2]), txt: c[0] + ': <b>' + c[2] + '</b>.' },
        { vis: '<div class="md-emo">🚗 🚦 🚶</div>' + card('🚗 LOS AUTOS TAMBIÉN MIRAN EL SEMÁFORO'), txt: 'LOS AUTOS TAMBIÉN LO RESPETAN. ASÍ <b>NADIE SE CHOCA</b>.' }]; });
  } };
  M.semaforo_cruce_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var c = SEMC[N.rot(SEMC.length, u)]; return { cons: 'EL SEMÁFORO ESTÁ ASÍ. ¿QUÉ HACEMOS?', html: '<div style="text-align:center">' + semD(c[4]) + '</div>', ops: mezclar(SEMC.map(function (x) { return x[3] + ' ' + x[2]; })), ok: c[3] + ' ' + c[2], ayuda: 'VERDE CRUZAMOS, AMARILLO ATENCIÓN, ROJO ESPERAMOS.', bien: '¡SÍ! ' + c[2] + '.' }; });
  } };
  var CCS = [['🚰', 'AGUA DE LA CANILLA', '🪣', 'AGUA DE POZO'], ['🔌', 'LUZ POR CABLES', '☀️', 'PANEL SOLAR'], ['🚌', 'MUCHOS COLECTIVOS', '🚶', 'EL COLECTIVO NO PASA'], ['🏥', 'HOSPITAL CERCA', '🛣️', 'HOSPITAL LEJOS'], ['🏫', 'ESCUELA A UNA CUADRA', '🚐', 'ESCUELA LEJOS']];
  M.ciudad_campo_serv = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: dosCol('🏙️ CIUDAD', '🌾 CAMPO', [], []), txt: 'COMPAREMOS LOS SERVICIOS DE LA <b>CIUDAD</b> Y DEL <b>CAMPO</b>.' }];
      CCS.forEach(function (q, k) { var S = CCS.slice(0, k + 1); P.push({ vis: dosCol('🏙️ CIUDAD', '🌾 CAMPO', S.map(function (x) { return [x[0], x[1]]; }), S.map(function (x) { return [x[2], x[3]]; })), txt: 'CIUDAD: <b>' + q[1] + '</b>. CAMPO: <b>' + q[3] + '</b>.' }); });
      P.push({ vis: '<div class="md-emo">🏙️ 🏠🏠🏠 · 🌾 🏡 ··· 🏡</div>' + card('🏡 EN EL CAMPO LAS CASAS ESTÁN LEJOS'), txt: 'EN LA CIUDAD HAY MUCHOS SERVICIOS CERCA. EN EL CAMPO, LAS CASAS ESTÁN LEJOS Y ALGUNOS SERVICIOS <b>NO LLEGAN</b>.' }); return P; });
  } };
  var CCX = [['🚇 HAY SUBTE', 0], ['🚦 HAY MUCHOS SEMÁFOROS', 0], ['🚌 PASAN MUCHOS COLECTIVOS', 0], ['🪣 SACAN EL AGUA DE UN POZO', 1], ['☀️ LA LUZ SALE DE UN PANEL SOLAR', 1], ['🚐 VIAJAN LEJOS PARA IR A LA ESCUELA', 1]];
  M.ciudad_campo_serv_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { return { tit: '¿ES DE LA CIUDAD O DEL CAMPO?', cajas: ['🏙️ CIUDAD', '🌾 CAMPO'], items: mezclar(CCX.slice()).map(function (x, i) { return { v: 'c' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  var CSOL = [['🚰', 'AGUA', 'NO HAY CAÑOS', '🪣', 'UN POZO CON BOMBA SACA EL AGUA DE ABAJO DE LA TIERRA'], ['💡', 'LUZ', 'NO LLEGAN LOS CABLES', '☀️', 'UN PANEL SOLAR HACE LUZ CON EL SOL'], ['🏫', 'ESCUELA', 'LA ESCUELA ESTÁ LEJOS', '🚐', 'LOS CHICOS VIAJAN LEJOS EN UNA CAMIONETA O A CABALLO']];
  M.campo_soluciones = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('s', 'Servicio', CSOL.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var s = CSOL[+(o.s || 0)] || CSOL[0];
      return [{ vis: '<div class="md-emo">🌾 🏡</div>', txt: 'EN EL CAMPO HAY <b>OTRAS FORMAS</b> DE TENER LOS SERVICIOS.' },
        { vis: '<div class="md-emo">' + s[0] + ' ❓</div>' + card('PROBLEMA: ' + s[2], 'mal'), txt: s[1] + ': EN EL CAMPO ' + s[2] + '.' },
        { vis: '<div class="md-emo">' + s[3] + '</div>' + card('SOLUCIÓN: ' + s[4]), txt: 'LA SOLUCIÓN: ' + s[4] + '.' }]; });
  } };
  var CSX = [['¿DE DÓNDE SACAN EL AGUA EN EL CAMPO?', '🪣 DE UN POZO CON BOMBA'], ['¿CÓMO TIENEN LUZ SI NO LLEGAN LOS CABLES?', '☀️ CON UN PANEL SOLAR'], ['¿CÓMO VAN A LA ESCUELA LOS CHICOS DEL CAMPO?', '🚐 VIAJAN LEJOS']];
  M.campo_soluciones_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, OPS = CSX.map(function (x) { return x[1]; });
    elegir(el, api, function () { var q = CSX[N.rot(CSX.length, u)]; return { cons: q[0], html: '<div class="md-emo">🌾</div>', ops: mezclar(OPS.slice()), ok: q[1], ayuda: 'AGUA: POZO. LUZ: SOL. ESCUELA: VIAJAR.', bien: '¡SÍ! ' + q[1].replace(/^\S+ /, '') + '.' }; });
  } };

  // ================= SOCIALES 2.º · misión 5: caminos y transportes =================
  var CAMT = [['RUTA', '🚗', 'ES UN CAMINO DE <b>ASFALTO</b>, CON LÍNEAS PINTADAS Y BANQUINA A LOS COSTADOS.', 'TIENE ASFALTO Y LÍNEAS PINTADAS EN EL MEDIO.'], ['CAMINO DE TIERRA', '🚜', 'NO TIENE ASFALTO: ES DE <b>TIERRA</b>. SE USA EN EL CAMPO.', 'NO TIENE ASFALTO Y SE LLENA DE BARRO CON LA LLUVIA.'], ['VÍAS', '🚆', 'SON DOS <b>RIELES DE HIERRO</b> SOBRE DURMIENTES. POR AHÍ PASA EL TREN.', 'SON DOS RIELES DE HIERRO POR DONDE PASA EL TREN.']];
  function caminoD(k, barro) { var s = '<svg viewBox="0 0 360 150" class="md-svg"><rect width="360" height="150" fill="#C5E1A5"/>';
    if (k === 0) s += '<rect x="0" y="45" width="360" height="60" fill="#546E7A"/><rect x="0" y="38" width="360" height="7" fill="#BCAAA4"/><rect x="0" y="105" width="360" height="7" fill="#BCAAA4"/>' + [0, 1, 2, 3, 4, 5].map(function (i) { return '<rect x="' + (10 + i * 62) + '" y="72" width="36" height="6" fill="#FFF"/>'; }).join('') + '<text x="300" y="88" font-size="30">🚗</text>';
    else if (k === 1) s += '<path d="M0,80 C90,50 180,110 360,70 L360,110 C180,150 90,90 0,120 Z" fill="' + (barro ? '#6D4C41' : '#D7B98E') + '"/>' + (barro ? '<text x="150" y="112" font-size="26">💧💧</text>' : '') + '<text x="40" y="108" font-size="30">🚜</text>';
    else { for (var i = 0; i < 12; i++) s += '<rect x="' + (6 + i * 30) + '" y="52" width="14" height="52" fill="#8D6E63"/>'; s += '<rect x="0" y="60" width="360" height="6" fill="#455A64"/><rect x="0" y="90" width="360" height="6" fill="#455A64"/><text x="280" y="86" font-size="30">🚆</text>'; }
    return s + '</svg>'; }
  M.caminos_tipo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Camino', CAMT.map(function (x, i) { return [i, x[0]]; }), 0), function (o) { var k = +(o.c || 0), c = CAMT[k] || CAMT[0];
      return [{ vis: '<div class="md-emo">🌾 ↔️ 🏙️</div>', txt: 'EL CAMPO Y LA CIUDAD ESTÁN UNIDOS POR <b>CAMINOS</b>. POR AHÍ VIAJAN PERSONAS, ANIMALES Y MERCADERÍAS.' },
        { vis: caminoD(k), txt: 'ESTE CAMINO ES ' + (k === 2 ? 'LA <b>VÍA</b> DEL TREN' : k === 0 ? 'UNA <b>RUTA</b>' : 'UN <b>CAMINO DE TIERRA</b>') + '.' },
        { vis: caminoD(k) + card(c[1] + ' ' + c[0]), txt: c[2] },
        { vis: caminoD(k) + card('🥬 SIN CAMINOS, LA COMIDA NO LLEGA A LA CIUDAD'), txt: 'SIN CAMINOS, LA COMIDA DEL CAMPO <b>NO LLEGARÍA</b> A LA CIUDAD.' }]; });
  } };
  M.caminos_tipo_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(CAMT.length, u), c = CAMT[k]; return { cons: 'PISTA: «' + c[3] + '» ¿QUÉ CAMINO ES?', html: caminoD(k), ops: mezclar(CAMT.map(function (x) { return x[0]; })), ok: c[0], ayuda: 'RUTA: ASFALTO. TIERRA: BARRO. VÍAS: RIELES.', bien: '¡SÍ! ' + c[0] + '.' }; });
  } };
  M.lluvia_camino = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [{ vis: caminoD(0) + caminoD(1), txt: 'UN DÍA DE SOL: SE PUEDE ANDAR POR LA RUTA Y POR EL CAMINO DE TIERRA.' },
      { vis: '<div class="md-emo">🌧️🌧️🌧️</div>', txt: 'PERO UN DÍA <b>LLUEVE MUCHO</b>…' },
      { vis: caminoD(1, true) + card('🟫 EL CAMINO DE TIERRA SE LLENA DE BARRO', 'mal'), txt: 'EL CAMINO DE TIERRA SE LLENA DE <b>BARRO</b> Y LOS AUTOS SE ENTIERRAN.' },
      { vis: caminoD(0) + card('✅ LA RUTA ASFALTADA SE USA IGUAL'), txt: 'LA <b>RUTA ASFALTADA</b> SE PUEDE USAR IGUAL.' },
      { vis: '<div class="md-emo">🏡 🟫 🏫</div>' + card('🎒 ALGUNOS CHICOS DEL CAMPO NO LLEGAN A LA ESCUELA'), txt: 'CON MUCHA LLUVIA, ALGUNOS CHICOS DEL CAMPO <b>NO PUEDEN LLEGAR</b> A LA ESCUELA.' }]; });
  } };
  var LLC = [['LLOVIÓ MUCHO. ¿QUÉ CAMINO SE LLENA DE BARRO?', ['🟫 EL DE TIERRA', '🛣️ LA RUTA ASFALTADA'], 0], ['LLOVIÓ MUCHO. ¿POR DÓNDE PUEDE PASAR EL AUTO SIN ENTERRARSE?', ['🛣️ POR LA RUTA ASFALTADA', '🟫 POR EL DE TIERRA'], 0], ['JUAN VIVE EN EL CAMPO Y LLOVIÓ TODA LA NOCHE. ¿QUÉ PUEDE PASAR?', ['🏡 NO LLEGA A LA ESCUELA', '🏊 VA NADANDO'], 0], ['HAY SOL Y EL CAMINO DE TIERRA ESTÁ SECO. ¿SE PUEDE USAR?', ['✅ SÍ, SE PUEDE', '❌ NO, NUNCA'], 0]];
  M.lluvia_camino_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = LLC[N.rot(LLC.length, u)]; return { cons: q[0], html: '<div class="md-emo">🌧️</div>', ops: mezclar(q[1].slice()), ok: q[1][q[2]], ayuda: 'LA LLUVIA HACE BARRO EN LA TIERRA, PERO NO EN EL ASFALTO.', bien: '¡SÍ! ' + q[1][q[2]].replace(/^\S+ /, '') + '.' }; });
  } };
  var CTR = [['🚚', 'CAMIÓN', 'POR LA <b>RUTA</b>', 'GRANOS, FRUTAS Y VACAS', 'LLEVA MERCADERÍA POR LA RUTA Y TIENE RUEDAS GRANDES.'], ['🚆', 'TREN DE CARGA', 'POR LAS <b>VÍAS</b>', 'MUCHOS VAGONES DE GRANOS', 'TIENE MUCHOS VAGONES Y VA POR LAS VÍAS.'], ['🚢', 'BARCO', 'POR EL <b>RÍO</b> O EL <b>MAR</b>', 'CONTENEDORES ENORMES', 'LLEVA MERCADERÍA POR EL RÍO O EL MAR.']];
  M.carga_transp = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('t', 'Transporte', CTR.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var t = CTR[+(o.t || 0)] || CTR[0];
      return [{ vis: '<div class="md-emo">📦🌽🍎</div>' + card('CARGA: LAS COSAS QUE LLEVA UN TRANSPORTE'), txt: 'LA <b>CARGA</b> SON LAS COSAS QUE LLEVA UN TRANSPORTE, COMO GRANOS O FRUTAS.' },
        { vis: '<div class="md-emo">' + t[0] + '</div><p class="md-big">' + t[1] + '</p>', txt: 'ESTE TRANSPORTE DE CARGA ES ' + (t[1] === 'BARCO' ? 'UN <b>BARCO</b>' : t[1] === 'CAMIÓN' ? 'UN <b>CAMIÓN</b>' : 'UN <b>TREN DE CARGA</b>') + '.' },
        { vis: '<div class="md-emo">' + t[0] + '</div>' + card('VA ' + t[2].replace(/<\/?b>/g, '')), txt: 'VA ' + t[2] + '.' },
        { vis: '<div class="md-emo">' + t[0] + ' 📦</div>' + card('LLEVA: ' + t[3]), txt: 'PUEDE LLEVAR ' + t[3] + '.' }]; });
  } };
  M.carga_transp_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var t = CTR[N.rot(CTR.length, u)]; return { cons: 'PISTA: «' + t[4] + '» ¿QUÉ TRANSPORTE ES?', html: '<div class="md-emo">📦</div>', ops: mezclar(CTR.map(function (x) { return x[0] + ' ' + x[1]; })), ok: t[0] + ' ' + t[1], ayuda: 'CAMIÓN: RUTA. TREN: VÍAS. BARCO: AGUA.', bien: '¡SÍ! ' + t[1] + '.' }; });
  } };
  var CUC = [['🚚', 'CAMIÓN', 1, 'SACA LA CARGA DEL CAMPO'], ['🚆', 'TREN', 3, 'LA LLEVA LEJOS, HASTA EL PUERTO'], ['🚢', 'BARCO', 6, 'LA LLEVA A OTROS PAÍSES']];
  function cajasCarga(n) { return '<div class="md-fila">' + CUC.slice(0, n).map(function (q) { return '<div style="text-align:center;margin:0 10px"><div style="font-size:42px">' + q[0] + '</div><div style="font-size:20px;line-height:1.1">' + new Array(q[2] + 1).join('📦') + '</div><b>' + q[1] + '</b></div>'; }).join('') + '</div>'; }
  M.cuanta_carga = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: cajasCarga(1), txt: 'EL <b>CAMIÓN</b> LLEVA POCA CARGA, PERO LLEGA A MUCHOS LUGARES.' }, { vis: cajasCarga(2), txt: 'EL <b>TREN</b> LLEVA MÁS CARGA QUE EL CAMIÓN.' }, { vis: cajasCarga(3), txt: 'EL <b>BARCO</b> LLEVA MUCHÍSIMA, ¡Y CRUZA EL MAR!' }];
      CUC.forEach(function (q, k) { P.push({ vis: lineaP(CUC, k), txt: 'MUCHAS VECES SE USAN LOS TRES. ' + (k + 1) + '. EL ' + q[1] + ' ' + q[3] + '.' }); }); return P; });
  } };
  M.cuanta_carga_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, V = [['ORDENÁ DEL QUE LLEVA MENOS CARGA AL QUE LLEVA MÁS.', CUC.map(function (q) { return q[0] + ' ' + q[1]; }), '¡CAMIÓN, TREN Y BARCO!'], ['ORDENÁ EL VIAJE DE LA CARGA DEL CAMPO A OTRO PAÍS.', CUC.map(function (q) { return q[0] + ' ' + q[3]; }), '¡LLEGÓ A OTRO PAÍS!']];
    ordenar(el, api, function () { var v = V[N.rot(V.length, u)]; return { cons: v[0], items: v[1], bien: v[2] }; });
  } };
  var VLEC = [['🥬', 'QUINTA', 'LA <b>LECHUGA</b> CRECE EN UNA <b>QUINTA</b>, CERCA DE LA CIUDAD'], ['🌙', 'COSECHA', 'EL <b>QUINTERO</b> LA COSECHA DE <b>MADRUGADA</b>'], ['📦', 'CAJONES', 'LA PONE EN <b>CAJONES</b>'], ['🚚', 'CAMIÓN', 'UN <b>CAMIÓN</b> LA LLEVA ENSEGUIDA, PARA QUE LLEGUE FRESCA'], ['🏪', 'VERDULERÍA', 'LA VENDEN EN LA <b>VERDULERÍA</b>'], ['🍽️', 'MESA', '¡Y LLEGA A TU <b>MESA</b>!']];
  M.viaje_lechuga = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return VLEC.map(function (q, k) { return { vis: lineaP(VLEC, k), txt: (k + 1) + '. ' + q[2] + '.' }; }); });
  } };
  var VLX = [['DE LA LECHUGA', [0, 1, 3, 4]], ['DE LA LECHUGA', [1, 2, 3, 5]], ['DE LA LECHUGA', [0, 3, 4, 5]]];
  M.viaje_lechuga_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    ordenar(el, api, function () { var v = VLX[N.rot(VLX.length, u)]; return { cons: 'ORDENÁ EL VIAJE ' + v[0] + '.', items: v[1].map(function (i) { return VLEC[i][0] + ' ' + VLEC[i][2].replace(/<\/?b>/g, ''); }), bien: '¡LLEGÓ FRESQUITA!' }; });
  } };
  var MERC = [['🧑‍🌾', 'QUINTERO', 'COSECHA LA LECHUGA DE MADRUGADA'], ['🧑‍✈️', 'CHOFER', 'MANEJA EL CAMIÓN HASTA EL MERCADO'], ['💪', 'CARGADOR', 'BAJA LOS CAJONES EN EL MERCADO'], ['🧑‍💼', 'VERDULERO', 'COMPRA EN EL MERCADO Y VENDE EN SU NEGOCIO']];
  M.mercado_central = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🏬🚚🚚🚚</div>' + card('MERCADO CENTRAL'), txt: 'EL <b>MERCADO CENTRAL</b> ES UN LUGAR GRANDE: AHÍ LLEGAN LAS FRUTAS Y VERDURAS PARA VENDER.' },
      { vis: '<div class="md-emo">🌅 🧑‍💼 🏬</div>', txt: 'LOS <b>VERDULEROS</b> COMPRAN AHÍ, <b>MUY TEMPRANO</b>.' },
      { vis: '<div class="md-emo">🏬 ➜ 🏪</div>', txt: 'DESPUÉS LO LLEVAN A SU <b>NEGOCIO DEL BARRIO</b>.' }];
      MERC.forEach(function (q, k) { P.push({ vis: fila(MERC.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: 'TRABAJA EL <b>' + q[1] + '</b>: ' + q[2] + '.' }); }); return P; });
  } };
  M.mercado_central_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = MERC[N.rot(MERC.length, u)]; return { cons: 'PISTA: «' + q[2] + '». ¿QUIÉN ES?', html: '<div class="md-emo">🥬</div>', ops: mezclar([q].concat(mezclar(MERC.filter(function (x) { return x !== q; })).slice(0, 2))).map(function (x) { return x[0] + ' ' + x[1]; }), ok: q[0] + ' ' + q[1], ayuda: 'PENSÁ EN EL VIAJE: QUINTA, CAMIÓN, MERCADO Y VERDULERÍA.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };
  var MAPL = { casa: ['🏠', 'CASA', 40, 40], plaza: ['🌳', 'PLAZA', 160, 40], kiosco: ['🍬', 'KIOSCO', 280, 40], escuela: ['🏫', 'ESCUELA', 280, 160], quinta: ['🥬', 'QUINTA', 40, 160], mercado: ['🏬', 'MERCADO', 160, 160], verduleria: ['🏪', 'VERDULERÍA', 160, 250], hospital: ['🏥', 'HOSPITAL', 40, 250] };
  var RECM = [['LOLA', ['casa', 'plaza', 'kiosco', 'escuela']], ['EL CAMIÓN', ['quinta', 'mercado', 'verduleria']], ['TOMI', ['hospital', 'quinta', 'casa', 'plaza']]];
  function mapaR(ruta, hasta, ley, on) { var s = '<svg viewBox="0 0 330 300" class="md-svg"><rect width="330" height="300" rx="12" fill="#E8F5E9"/>';
    [100, 220].forEach(function (x) { s += '<rect x="' + x + '" y="0" width="16" height="300" fill="#CFD8DC"/>'; }); [100, 205].forEach(function (y) { s += '<rect x="0" y="' + y + '" width="330" height="16" fill="#CFD8DC"/>'; });
    if (ruta && hasta > 0) { var pts = ruta.slice(0, hasta + 1).map(function (k) { return MAPL[k][2] + ',' + MAPL[k][3]; }).join(' '); s += '<polyline points="' + pts + '" fill="none" stroke="#FB8C00" stroke-width="6" stroke-dasharray="12 7"/>'; var b = MAPL[ruta[hasta]]; s += '<circle cx="' + b[2] + '" cy="' + b[3] + '" r="34" fill="none" stroke="#FB8C00" stroke-width="4"/>'; }
    Object.keys(MAPL).forEach(function (k) { var q = MAPL[k]; s += '<rect x="' + (q[2] - 26) + '" y="' + (q[3] - 26) + '" width="52" height="52" rx="10" fill="' + (on === k ? '#FFE082' : '#fff') + '" stroke="#90A4AE" stroke-width="2"/><text x="' + q[2] + '" y="' + (q[3] + 12) + '" font-size="32" text-anchor="middle">' + q[0] + '</text>' + (ley ? '<text x="' + q[2] + '" y="' + (q[3] + 40) + '" font-size="11" font-weight="800" text-anchor="middle">' + q[1] + '</text>' : ''); });
    return s + '</svg>'; }
  M.mapa_recorrido = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('r', 'Recorrido de', RECM.map(function (x, i) { return [i, x[0]]; }), 0), function (o) { var r = RECM[+(o.r || 0)] || RECM[0], P = [{ vis: mapaR(null, 0, true), txt: 'UN <b>MAPA</b> MUESTRA LOS LUGARES VISTOS <b>DESDE ARRIBA</b>, COMO SI VOLARAS.' }];
      r[1].forEach(function (k, i) { P.push({ vis: mapaR(r[1], i, true, i === 0 ? k : ''), txt: i === 0 ? r[0] + ' SALE DE ' + MAPL[k][0] + ' ' + MAPL[k][1] + '.' : (i === r[1].length - 1 ? 'Y TERMINA EN ' : 'PASA POR ') + MAPL[k][0] + ' ' + MAPL[k][1] + '.' }); });
      P.push({ vis: mapaR(r[1], r[1].length - 1, true), txt: 'ESA LÍNEA ES EL <b>RECORRIDO</b>: EL CAMINO QUE HACE ' + r[0] + ' DE UN LUGAR A OTRO.' }); return P; });
  } };
  M.mapa_recorrido_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, Q = [];
    RECM.forEach(function (r) { for (var i = 0; i < r[1].length - 1; i++) Q.push([r, i]); Q.push([r, -1]); });
    elegir(el, api, function () { var q = Q[N.rot(Q.length, u)], r = q[0], fin = q[1] < 0, ok = fin ? r[1][r[1].length - 1] : r[1][q[1] + 1], otros = Object.keys(MAPL).filter(function (k) { return k !== ok; });
      return { cons: fin ? 'MIRÁ EL RECORRIDO DE ' + r[0] + '. ¿DÓNDE TERMINA?' : 'MIRÁ EL RECORRIDO DE ' + r[0] + '. DESPUÉS DE ' + MAPL[r[1][q[1]]][1] + ', ¿POR DÓNDE PASA?', html: mapaR(r[1], r[1].length - 1, true), ops: mezclar([ok].concat(mezclar(otros).slice(0, 2))).map(function (k) { return MAPL[k][0] + ' ' + MAPL[k][1]; }), ok: MAPL[ok][0] + ' ' + MAPL[ok][1], ayuda: 'SEGUÍ LA LÍNEA NARANJA DESDE EL PRINCIPIO.', bien: '¡SÍ! ' + MAPL[ok][1] + '.' }; });
  } };
  function refBox(n) { var K = Object.keys(MAPL).slice(0, n); return '<div class="md-fila" style="flex-wrap:wrap;justify-content:center">' + K.map(function (k) { return '<span style="margin:2px 6px;font-size:15px;font-weight:800">' + MAPL[k][0] + ' = ' + MAPL[k][1] + '</span>'; }).join('') + '</div>'; }
  M.referencias_mapa = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var K = Object.keys(MAPL), P = [{ vis: mapaR(null, 0, false), txt: 'EN ESTE MAPA HAY DIBUJITOS. ¿QUÉ ES CADA UNO?' }];
      [2, 4, 6, K.length].forEach(function (n) { P.push({ vis: mapaR(null, 0, false, K[n - 1]) + refBox(n), txt: 'LAS <b>REFERENCIAS</b> EXPLICAN QUÉ ES CADA DIBUJITO: ' + K.slice(n - 2, n).map(function (k) { return MAPL[k][0] + ' ES ' + MAPL[k][1]; }).join(', ') + '.' }); });
      P.push({ vis: refBox(K.length) + card('🗺️ SIN REFERENCIAS NO ENTENDEMOS EL MAPA'), txt: 'SIN REFERENCIAS, <b>NO SABRÍAMOS</b> QUÉ ES CADA COSA DEL MAPA.' }); return P; });
  } };
  M.referencias_mapa_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, K = Object.keys(MAPL);
    elegir(el, api, function () { var k = K[N.rot(K.length, u)], otros = mezclar(K.filter(function (x) { return x !== k; })).slice(0, 2); return { cons: 'MIRÁ LAS REFERENCIAS. ¿QUÉ LUGAR ES ' + MAPL[k][0] + ' EN EL MAPA?', html: mapaR(null, 0, false, k) + refBox(K.length), ops: mezclar([k].concat(otros)).map(function (x) { return MAPL[x][1]; }), ok: MAPL[k][1], ayuda: 'BUSCÁ EL DIBUJITO EN LAS REFERENCIAS.', bien: '¡SÍ! ES ' + MAPL[k][1] + '.' }; });
  } };

  // ================= SOCIALES 2.º · misión 6: la época colonial =================
  var CASAC = [['zaguan', 'ZAGUÁN', 'EL <b>ZAGUÁN</b>: EL PASILLO DE ENTRADA, ENTRE LA PUERTA DE CALLE Y EL PATIO.', 'ES EL PASILLO DE ENTRADA, ENTRE LA PUERTA DE CALLE Y EL PATIO.'], ['patio', 'PATIO', 'EL <b>PATIO</b>: EN EL MEDIO DE LA CASA. AHÍ SE JUNTABA LA FAMILIA.', 'ESTÁ EN EL MEDIO DE LA CASA Y AHÍ SE JUNTABA LA FAMILIA.'], ['hab', 'HABITACIONES', 'LAS <b>HABITACIONES</b>: ALREDEDOR DEL PATIO.', 'SON LOS CUARTOS QUE ESTÁN ALREDEDOR DEL PATIO.'], ['aljibe', 'ALJIBE', 'EL <b>ALJIBE</b>: EL POZO DONDE SE JUNTABA EL AGUA DE LLUVIA.', 'ES EL POZO DEL PATIO DONDE SE JUNTABA EL AGUA DE LLUVIA.'], ['techo', 'TECHO DE TEJAS', 'LOS <b>TECHOS DE TEJAS</b> Y LAS <b>PAREDES GRUESAS</b> DE ADOBE O LADRILLO.', 'ES LA PARTE DE ARRIBA, HECHA CON TEJAS DE BARRO.']];
  function casaColD(n, on) { var s = '<svg viewBox="0 0 340 260" class="md-svg"><rect width="340" height="260" fill="#F1F8E9"/>', st = function (k) { return on === k ? ' stroke="#FB8C00" stroke-width="5"' : ' stroke="#6D4C41" stroke-width="3"'; };
    s += '<rect x="40" y="20" width="260" height="210" fill="#EFEBE9" stroke="#6D4C41" stroke-width="10"/>';
    if (n >= 3) { [[50, 30, 80, 60], [210, 30, 80, 60], [50, 160, 80, 60], [210, 160, 80, 60]].forEach(function (r) { s += '<rect x="' + r[0] + '" y="' + r[1] + '" width="' + r[2] + '" height="' + r[3] + '" fill="#FFE0B2"' + st('hab') + '/>'; }); s += '<text x="90" y="66" font-size="22" text-anchor="middle">🛏️</text><text x="250" y="66" font-size="22" text-anchor="middle">🍲</text><text x="90" y="196" font-size="22" text-anchor="middle">🛏️</text><text x="250" y="196" font-size="22" text-anchor="middle">🪑</text>'; }
    if (n >= 2) s += '<rect x="138" y="70" width="64" height="120" fill="#C5E1A5"' + st('patio') + '/>' + '<rect x="130" y="80" width="80" height="100" fill="#C5E1A5"/>' + '<text x="170" y="100" font-size="18" text-anchor="middle">🌿</text>';
    if (n >= 4) s += '<circle cx="170" cy="140" r="18" fill="#90A4AE"' + st('aljibe') + '/><circle cx="170" cy="140" r="9" fill="#4FC3F7"/>';
    if (n >= 1) s += '<rect x="150" y="190" width="40" height="40" fill="#D7CCC8"' + st('zaguan') + '/><rect x="155" y="226" width="30" height="10" fill="#5D4037"/>';
    if (n >= 5) s += '<rect x="40" y="20" width="260" height="10" fill="#C62828"/><rect x="40" y="220" width="260" height="10" fill="#C62828"/>' + (on === 'techo' ? '<rect x="36" y="16" width="268" height="218" fill="none" stroke="#FB8C00" stroke-width="5"/>' : '');
    return s + '</svg>'; }
  M.casa_colonial = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🏛️👑</div>' + card('ÉPOCA COLONIAL: HACE MÁS DE 200 AÑOS'), txt: 'LA <b>ÉPOCA COLONIAL</b> FUE HACE MÁS DE DOSCIENTOS AÑOS, CUANDO ESTAS TIERRAS DEPENDÍAN DEL REY DE ESPAÑA.' }];
      CASAC.forEach(function (c, k) { P.push({ vis: casaColD(k + 1, c[0]), txt: c[2] }); }); return P; });
  } };
  M.casa_colonial_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var c = CASAC[N.rot(CASAC.length, u)]; return { cons: 'PISTA: «' + c[3] + '» ¿QUÉ PARTE DE LA CASA ES?', html: casaColD(5, ''), ops: mezclar([c].concat(mezclar(CASAC.filter(function (x) { return x !== c; })).slice(0, 2))).map(function (x) { return x[1]; }), ok: c[1], ayuda: 'MIRÁ EL PLANO: ZAGUÁN ABAJO, PATIO EN EL MEDIO Y ALJIBE EN EL PATIO.', bien: '¡SÍ! ' + c[1] + '.' }; });
  } };
  M.aljibe_patio = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [{ vis: '<div class="md-emo">🚰❌</div>', txt: 'EN LA ÉPOCA COLONIAL <b>NO HABÍA CANILLAS</b>.' },
      { vis: '<div class="md-emo">🌧️ 🏠</div>', txt: 'CUANDO LLOVÍA, EL AGUA CORRÍA POR EL TECHO…' },
      { vis: '<div class="md-emo">🌧️ ➜ 🕳️</div>' + card('ALJIBE: EL POZO DEL PATIO'), txt: '…Y SE JUNTABA EN EL <b>ALJIBE</b>, UN POZO DEL PATIO.' },
      { vis: '<div class="md-emo">🪣 💧</div>', txt: 'PARA USARLA, SACABAN EL AGUA CON UN <b>BALDE</b> Y UNA SOGA.' },
      { vis: dosCol('💰 FAMILIAS RICAS', '🪵 FAMILIAS POBRES', [['🏛️', 'CASA GRANDE'], ['🌿', 'VARIOS PATIOS']], [['🛖', 'RANCHO CHICO'], ['🧱', 'DE BARRO']]), txt: 'LAS FAMILIAS <b>RICAS</b> TENÍAN CASAS GRANDES. LAS FAMILIAS <b>POBRES</b> VIVÍAN EN RANCHOS CHICOS.' }]; });
  } };
  var ALJ = [['¿DE DÓNDE SACABAN EL AGUA EN LA CASA COLONIAL?', ['🕳️ DEL ALJIBE', '🚰 DE LA CANILLA'], 0], ['¿QUÉ AGUA SE JUNTABA EN EL ALJIBE?', ['🌧️ LA DE LLUVIA', '🚿 LA DE LA DUCHA'], 0], ['¿CON QUÉ SACABAN EL AGUA DEL ALJIBE?', ['🪣 CON UN BALDE', '⚙️ CON UNA BOMBA ELÉCTRICA'], 0], ['¿DÓNDE VIVÍAN LAS FAMILIAS POBRES?', ['🛖 EN RANCHOS CHICOS', '🏛️ EN CASAS CON PATIOS'], 0]];
  M.aljibe_patio_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = ALJ[N.rot(ALJ.length, u)]; return { cons: q[0], html: '<div class="md-emo">🏛️</div>', ops: mezclar(q[1].slice()), ok: q[1][q[2]], ayuda: 'EN LA COLONIA NO HABÍA CANILLAS NI ELECTRICIDAD.', bien: '¡SÍ! ' + q[1][q[2]].replace(/^\S+ /, '') + '.' }; });
  } };
  M.velas_sebo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [{ vis: '<div class="md-emo">💡❌</div>', txt: 'EN LA ÉPOCA COLONIAL <b>NO HABÍA LUZ ELÉCTRICA</b>.' },
      { vis: '<div class="md-emo" style="background:#263238;border-radius:12px">🌙🏠</div>', txt: 'CUANDO SE HACÍA DE NOCHE, TODO QUEDABA <b>OSCURO</b>.' },
      { vis: '<div class="md-emo">🕯️</div>' + card('VELAS PARA VER'), txt: 'PARA VER, PRENDÍAN <b>VELAS</b>.' },
      { vis: '<div class="md-emo">🐄 ➜ 🕯️</div>' + card('SEBO: GRASA DE LAS VACAS'), txt: 'MUCHAS VELAS SE HACÍAN CON <b>SEBO</b>, LA GRASA DE LAS VACAS.' },
      { vis: '<div class="md-emo">🕯️ 💨 👃</div>' + card('OLOR FUERTE Y HUMO', 'mal'), txt: 'LAS VELAS DE SEBO TENÍAN <b>OLOR FUERTE</b> Y HACÍAN <b>HUMO</b>.' }]; });
  } };
  var VSX = [['🕯️ VELA DE SEBO', 0], ['🏮 FAROL CON VELA', 0], ['🪜 EL FAROLERO PRENDE LOS FAROLES', 0], ['💡 LAMPARITA ELÉCTRICA', 1], ['🔦 LINTERNA CON PILAS', 1], ['🔌 LUZ QUE SE PRENDE CON UNA LLAVE', 1]];
  M.velas_sebo_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { return { tit: '¿ES DE ANTES O DE HOY?', cajas: ['🕯️ ANTES', '💡 HOY'], items: mezclar(VSX.slice()).map(function (x, i) { return { v: 'v' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  var FAROL = [['🌇', 'ATARDECER', 'AL <b>ATARDECER</b> SALÍA EL FAROLERO'], ['🪜', 'ESCALERA', 'CAMINABA CON UNA <b>ESCALERA</b>'], ['⬆️', 'SUBE', '<b>SUBÍA</b> A CADA FAROL'], ['🔥', 'ENCIENDE', '<b>ENCENDÍA</b> EL FAROL'], ['🌙', 'NOCHE', 'LA CALLE QUEDABA <b>ILUMINADA</b> DE NOCHE'], ['🌅', 'APAGA', 'A LA MAÑANA VOLVÍA PARA <b>APAGARLOS</b>']];
  M.farolero = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🏮</div>' + card('FAROLERO: PRENDÍA LOS FAROLES DE LA CALLE'), txt: 'EL <b>FAROLERO</b> ERA EL TRABAJADOR QUE PRENDÍA LOS FAROLES DE LA CALLE.' }];
      FAROL.forEach(function (q, k) { P.push({ vis: lineaP(FAROL, k), txt: (k + 1) + '. ' + q[2] + '.' + (k === FAROL.length - 1 ? ' ¡TODOS LOS DÍAS!' : '') }); }); return P; });
  } };
  var FAROX = [[0, 1, 3, 5], [0, 2, 3, 4], [1, 3, 4, 5]];
  M.farolero_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    ordenar(el, api, function () { var v = FAROX[N.rot(FAROX.length, u)]; return { cons: 'ORDENÁ EL TRABAJO DEL FAROLERO.', items: v.map(function (i) { return FAROL[i][0] + ' ' + FAROL[i][2].replace(/<\/?b>/g, ''); }), bien: '¡ASÍ TRABAJABA EL FAROLERO!' }; });
  } };
  var VENDC = [['🛢️', 'AGUATERO', 'AGUA DEL RÍO', 'EN UNA CARRETA CON UN BARRIL', 'VENDÍA AGUA DEL RÍO POR LAS CALLES CON UNA CARRETA Y UN BARRIL.'], ['🐴', 'LECHERO', 'LECHE', 'A CABALLO, CON TARROS', 'LLEGABA A CABALLO CON TARROS DE LECHE.'], ['🥣', 'MAZAMORRERA', 'MAZAMORRA, UN POSTRE DE MAÍZ Y LECHE', 'CAMINANDO, CON UNA OLLA', 'VENDÍA MAZAMORRA CALIENTE POR LAS CALLES.'], ['🕯️', 'VELERO', 'VELAS', 'CAMINANDO, CON UNA CANASTA', 'VENDÍA VELAS PARA ALUMBRAR LAS CASAS.']];
  M.vendedores_col = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('v', 'Vendedor', VENDC.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var v = VENDC[+(o.v || 0)] || VENDC[0];
      return [{ vis: '<div class="md-emo">🏘️ 📢</div>', txt: 'POR LAS CALLES PASABAN VENDEDORES QUE <b>ANUNCIABAN A LOS GRITOS</b> LO QUE VENDÍAN.' },
        { vis: '<div class="md-emo">' + v[0] + '</div><p class="md-big">' + v[1] + '</p>', txt: 'ESTE ERA ' + (/A$/.test(v[1]) ? 'LA' : 'EL') + ' <b>' + v[1] + '</b>.' },
        { vis: '<div class="md-emo">' + v[0] + '</div>' + card('VENDÍA: ' + v[2]), txt: 'VENDÍA <b>' + v[2] + '</b>.' },
        { vis: '<div class="md-emo">' + v[0] + ' 🏠</div>' + card('PASABA ' + v[3]), txt: 'PASABA POR LAS CASAS ' + v[3] + '.' }]; });
  } };
  M.vendedores_col_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var v = VENDC[N.rot(VENDC.length, u)]; return { cons: 'PISTA: «' + v[4] + '» ¿QUÉ TRABAJO ES?', html: '<div class="md-emo">📢</div>', ops: mezclar([v].concat(mezclar(VENDC.filter(function (x) { return x !== v; })).slice(0, 2))).map(function (x) { return x[0] + ' ' + x[1]; }), ok: v[0] + ' ' + v[1], ayuda: 'PENSÁ QUÉ VENDÍA CADA UNO.', bien: '¡SÍ! ' + v[1] + '.' }; });
  } };
  M.desiguales_col = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [{ vis: '<div class="md-emo">⚖️❌</div>', txt: 'EN LA ÉPOCA COLONIAL, LAS PERSONAS <b>NO TENÍAN LOS MISMOS DERECHOS</b>.' },
      { vis: dosCol('💰 RICOS', '🪵 POBRES', [['👑', 'MANDABAN']], [['🧺', 'TRABAJABAN MUCHO']]), txt: 'ALGUNAS FAMILIAS ERAN <b>RICAS</b> Y MANDABAN. OTRAS ERAN <b>POBRES</b>.' },
      { vis: '<div class="md-emo">⛓️</div>' + card('PERSONA ESCLAVIZADA: SIN PAGO Y SIN LIBERTAD', 'mal'), txt: 'HABÍA <b>PERSONAS ESCLAVIZADAS</b>: LAS OBLIGABAN A TRABAJAR SIN PAGO Y SIN LIBERTAD. ERA MUY <b>INJUSTO</b>.' },
      { vis: '<div class="md-emo">📜🤝</div>' + card('HOY: TODAS LAS PERSONAS SON LIBRES E IGUALES'), txt: 'HOY LA <b>LEY</b> DICE QUE TODAS LAS PERSONAS SON <b>LIBRES E IGUALES</b>.' }]; });
  } };
  var DSX2 = [['TODAS LAS PERSONAS SON LIBRES E IGUALES.', 1], ['HABÍA PERSONAS OBLIGADAS A TRABAJAR SIN PAGO.', 0], ['ALGUNAS FAMILIAS MANDABAN Y OTRAS NO TENÍAN DERECHOS.', 0], ['LA LEY DICE QUE TODOS TENEMOS LOS MISMOS DERECHOS.', 1], ['LAS PERSONAS ESCLAVIZADAS NO PODÍAN ELEGIR DÓNDE VIVIR.', 0]];
  M.desiguales_col_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = DSX2[N.rot(DSX2.length, u)]; return { cons: '«' + q[0] + '» ¿ES DE LA ÉPOCA COLONIAL O DE HOY?', html: '<div class="md-emo">⚖️</div>', ops: ['🏛️ ÉPOCA COLONIAL', '📅 HOY'], ok: q[1] ? '📅 HOY' : '🏛️ ÉPOCA COLONIAL', ayuda: 'HOY TODOS SOMOS LIBRES E IGUALES. EN LA COLONIA NO.', bien: '¡SÍ! ES DE ' + (q[1] ? 'HOY' : 'LA ÉPOCA COLONIAL') + '.' }; });
  } };
  var CAMC = [['🕳️', 'AGUA DEL ALJIBE', '🚰', 'AGUA DE LA CANILLA'], ['🕯️', 'LUZ DE VELAS', '💡', 'ELECTRICIDAD'], ['🐴', 'CABALLO Y CARRETA', '🚗', 'AUTOS Y TRENES']];
  M.cambio_col = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: dosCol('🏛️ ANTES', '📅 HOY', [], []), txt: 'LOLA COMPARA LA VIDA DE LA ÉPOCA COLONIAL CON LA DE <b>HOY</b>.' }];
      CAMC.forEach(function (q, k) { var S = CAMC.slice(0, k + 1); P.push({ vis: dosCol('🏛️ ANTES', '📅 HOY', S.map(function (x) { return [x[0], x[1]]; }), S.map(function (x) { return [x[2], x[3]]; })), txt: 'ANTES: <b>' + q[1] + '</b>. HOY: <b>' + q[3] + '</b>. ¡ESO <b>CAMBIÓ</b>!' }); }); return P; });
  } };
  M.cambio_col_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = CAMC[N.rot(CAMC.length, u)]; return { cons: 'ANTES SE USABA ' + q[0] + ' ' + q[1] + '. ¿QUÉ USAMOS HOY?', html: '<div class="md-emo">' + q[0] + ' ➜ ❓</div>', ops: mezclar(CAMC.map(function (x) { return x[2] + ' ' + x[3]; })), ok: q[2] + ' ' + q[3], ayuda: 'PENSÁ QUÉ USÁS VOS EN TU CASA.', bien: '¡SÍ! ' + q[3] + '.' }; });
  } };
  var SIGI = [['👨‍👩‍👧', 'COMER EN FAMILIA', 'LAS FAMILIAS SE <b>JUNTAN A COMER</b>'], ['🔢', 'RAYUELA', 'LOS CHICOS JUEGAN A LA <b>RAYUELA</b>'], ['🏃', 'MANCHA', 'Y A LA <b>MANCHA</b>'], ['🥟', 'EMPANADAS', 'SEGUIMOS COMIENDO <b>EMPANADAS</b>'], ['🥣', 'MAZAMORRA', 'Y <b>MAZAMORRA</b>']];
  M.sigue_igual = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🏛️ = 📅</div>', txt: 'PERO NO TODO CAMBIÓ: ALGUNAS COSAS <b>SIGUEN IGUAL</b> DESDE HACE MUCHO.' }];
      SIGI.forEach(function (q, k) { P.push({ vis: fila(SIGI.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: 'ANTES Y HOY, ' + q[2] + '.' }); });
      P.push({ vis: fila(SIGI.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('🔁 ALGUNAS COSAS CAMBIAN Y OTRAS SIGUEN IGUAL'), txt: 'CON EL TIEMPO, <b>ALGUNAS COSAS CAMBIAN</b> Y <b>OTRAS SIGUEN IGUAL</b>.' }); return P; });
  } };
  var SGX = [['🐴 ANTES CARRETA; HOY AUTO', 0], ['🕯️ ANTES VELAS; HOY LAMPARITAS', 0], ['🕳️ ANTES ALJIBE; HOY CANILLA', 0], ['🎂 ANTES Y HOY FESTEJAMOS EN FAMILIA', 1], ['🔢 ANTES Y HOY JUGAMOS A LA RAYUELA', 1], ['🥟 ANTES Y HOY COMEMOS EMPANADAS', 1]];
  M.sigue_igual_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { return { tit: '¿CAMBIÓ O SIGUE IGUAL?', cajas: ['🔄 CAMBIÓ', '🔁 SIGUE IGUAL'], items: mezclar(SGX.slice()).map(function (x, i) { return { v: 's' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // ================= SOCIALES 2.º · misión 7: conflictos del pasado =================
  var CONFQ = [['ESCUELA', '⚽', 'TOMI', 'JUGAR A LA PELOTA', 'SOFI', 'JUGAR CON LA MISMA PELOTA A OTRA COSA'], ['FAMILIA', '📺', 'JUAN', 'VER DIBUJITOS', 'SU HERMANA', 'VER UNA PELÍCULA EN LA MISMA TELE'], ['BARRIO', '🌳', 'UN VECINO', 'HACER UN PARTIDO EN LA PLAZA', 'OTRA VECINA', 'ARMAR UNA FERIA EN LA PLAZA A LA MISMA HORA']];
  M.conflicto_que = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Dónde', CONFQ.map(function (x, i) { return [i, x[0]]; }), 0), function (o) { var c = CONFQ[+(o.c || 0)] || CONFQ[0];
      return [{ vis: '<div class="md-emo">' + c[1] + '</div><p class="md-big">EN ' + (c[0] === 'BARRIO' ? 'EL ' : 'LA ') + c[0] + '</p>', txt: 'MIREMOS QUÉ PASA EN ' + (c[0] === 'BARRIO' ? 'EL ' : 'LA ') + c[0] + '.' },
        { vis: '<div class="md-emo">🙋 ' + c[1] + '</div>' + card(c[2] + ' QUIERE ' + c[3]), txt: c[2] + ' QUIERE <b>' + c[3] + '</b>.' },
        { vis: '<div class="md-emo">🙋 ' + c[1] + ' 🙋</div>' + card(c[4] + ' QUIERE ' + c[5]), txt: c[4] + ' QUIERE <b>' + c[5] + '</b>.' },
        { vis: '<div class="md-emo">😠 ' + c[1] + ' 😠</div>' + card('⚡ CONFLICTO: NO ESTÁN DE ACUERDO'), txt: 'NO ESTÁN DE ACUERDO: ESO ES UN <b>CONFLICTO</b>. HAY CONFLICTOS EN LA ESCUELA, EN LA FAMILIA Y ENTRE PUEBLOS.' }]; });
  } };
  var CQX = [['DOS VECINOS QUIEREN USAR LA PLAZA A LA MISMA HORA PARA COSAS DISTINTAS.', 1], ['LOS VECINOS PLANTAN ÁRBOLES Y TODOS ESTÁN DE ACUERDO.', 0], ['DOS HERMANOS QUIEREN EL MISMO JUGUETE AL MISMO TIEMPO.', 1], ['LA FAMILIA ELIGE JUNTA LA COMIDA Y A TODOS LES GUSTA.', 0], ['DOS GRUPOS QUIEREN USAR LA MISMA TIERRA PARA COSAS DISTINTAS.', 1]];
  M.conflicto_que_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = CQX[N.rot(CQX.length, u)]; return { cons: 'TARJETA: «' + q[0] + '» ¿HAY CONFLICTO?', html: '<div class="md-emo">🤔</div>', ops: ['⚡ SÍ', '🤝 NO'], ok: q[1] ? '⚡ SÍ' : '🤝 NO', ayuda: 'HAY CONFLICTO CUANDO NO ESTÁN DE ACUERDO.', bien: q[1] ? '¡SÍ! NO ESTÁN DE ACUERDO.' : '¡BIEN! TODOS ESTÁN DE ACUERDO.' }; });
  } };
  var TERR = [['🏕️', 'PUEBLOS ORIGINARIOS', 'HACE MUCHO TIEMPO, AQUÍ VIVÍAN LOS <b>PUEBLOS ORIGINARIOS</b>'], ['🏹', 'CAZABAN', 'CAZABAN, SEMBRABAN Y TENÍAN SUS CASAS'], ['⛵', 'ESPAÑOLES', 'UN DÍA LLEGARON LOS <b>ESPAÑOLES</b>'], ['🗺️', 'MISMA TIERRA', 'Y QUISIERON <b>ESAS MISMAS TIERRAS</b>'], ['⚔️', 'LUCHAS', 'HUBO <b>LUCHAS</b> Y MUCHOS PUEBLOS PERDIERON SU LUGAR']];
  M.territorio_orig = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🌾🏠🌳</div>' + card('TERRITORIO: LA TIERRA PARA VIVIR Y SEMBRAR'), txt: 'UN <b>TERRITORIO</b> ES LA TIERRA QUE UN GRUPO USA PARA VIVIR Y SEMBRAR.' }];
      TERR.forEach(function (q, k) { P.push({ vis: lineaP(TERR, k), txt: (k + 1) + '. ' + q[2] + '.' }); });
      P.push({ vis: lineaP(TERR, 4) + card('⚡ UN CONFLICTO POR LA TIERRA'), txt: 'DOS GRUPOS QUERÍAN LO MISMO: FUE UN <b>CONFLICTO POR LA TIERRA</b>.' }); return P; });
  } };
  M.territorio_orig_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, V = [[0, 2, 3, 4], [0, 1, 2, 4], [1, 2, 3, 4]];
    ordenar(el, api, function () { var v = V[N.rot(V.length, u)]; return { cons: 'ORDENÁ LO QUE PASÓ CON LAS TIERRAS.', items: v.map(function (i) { return TERR[i][0] + ' ' + TERR[i][2].replace(/<\/?b>/g, ''); }), bien: '¡ASÍ FUE EL CONFLICTO POR LA TIERRA!' }; });
  } };
  var RECLT = [['⏰', 'MUCHAS HORAS', 'TRABAJABAN <b>MUCHAS HORAS</b>'], ['🪙', 'POCO DINERO', 'COBRABAN <b>POCO DINERO</b>'], ['😩', 'SIN DESCANSO', 'NO TENÍAN <b>DESCANSO</b>'], ['🚫', 'SIN VACACIONES', 'NO TENÍAN <b>VACACIONES</b>']];
  M.reclamo_trab = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🏭👷</div>', txt: 'HACE MUCHO TIEMPO, MUCHOS TRABAJADORES LA PASABAN MAL EN SU TRABAJO.' }];
      RECLT.forEach(function (q, k) { P.push({ vis: fila(RECLT.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: q[2] + '.' }); });
      P.push({ vis: '<div class="md-emo">📢✊</div>' + card('RECLAMO: PEDIR ALGO JUSTO QUE NO SE CUMPLE'), txt: 'POR ESO EMPEZARON A <b>RECLAMAR</b>: PEDIR ALGO QUE ES JUSTO Y NO SE ESTABA CUMPLIENDO.' }); return P; });
  } };
  var RTX = [['¿POR QUÉ RECLAMABAN LOS TRABAJADORES?', ['⏰ TRABAJABAN DEMASIADO', '🎉 TENÍAN MUCHAS FIESTAS'], 0], ['¿QUÉ PEDÍAN LOS TRABAJADORES?', ['😌 DESCANSO Y VACACIONES', '🍭 CARAMELOS GRATIS'], 0], ['¿CÓMO ERA EL SUELDO DE ANTES?', ['🪙 POCO DINERO', '💰 MUCHÍSIMO DINERO'], 0], ['¿QUÉ ES UN RECLAMO?', ['📢 PEDIR ALGO JUSTO', '😤 GRITARLE A ALGUIEN'], 0]];
  M.reclamo_trab_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = RTX[N.rot(RTX.length, u)]; return { cons: q[0], html: '<div class="md-emo">👷</div>', ops: mezclar(q[1].slice()), ok: q[1][q[2]], ayuda: 'ANTES TRABAJABAN MUCHAS HORAS, POR POCO DINERO Y SIN DESCANSO.', bien: '¡SÍ! ' + q[1][q[2]].replace(/^\S+ /, '') + '.' }; });
  } };
  var HUES = [['🤝', 'SINDICATO', 'SE JUNTABAN EN UN <b>SINDICATO</b>: LA ORGANIZACIÓN QUE REÚNE A LOS TRABAJADORES Y LOS REPRESENTA'], ['🪧', 'CARTELES', 'HACÍAN <b>CARTELES</b> CON LO QUE PEDÍAN'], ['🚶‍♀️', 'MARCHA', '<b>MARCHABAN</b> POR LA CALLE'], ['✋', 'HUELGA', 'HACÍAN <b>HUELGA</b>: DEJABAN DE TRABAJAR TODOS JUNTOS PARA RECLAMAR'], ['📜', 'LEYES', 'ASÍ, DE A POCO, CONSIGUIERON <b>LEYES</b> QUE LOS CUIDAN']];
  M.huelga_sind = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = HUES.map(function (q, k) { return { vis: lineaP(HUES, k), txt: q[2] + '.' }; });
      P.push({ vis: lineaP(HUES, 4) + card('✊ JUNTOS SE ESCUCHA MÁS'), txt: 'RECLAMANDO <b>JUNTOS</b>, SE ESCUCHA MÁS.' }); return P; });
  } };
  var HSX = [['LOS TRABAJADORES DEJAN DE TRABAJAR UN DÍA PARA RECLAMAR UN SUELDO MEJOR.', '✋ HUELGA'], ['ES LA ORGANIZACIÓN QUE REÚNE A LOS TRABAJADORES Y LOS REPRESENTA.', '🤝 SINDICATO'], ['CAMINAN TODOS JUNTOS POR LA CALLE CON CARTELES.', '🚶‍♀️ MARCHA'], ['SON NORMAS QUE HOY CUIDAN A LOS TRABAJADORES.', '📜 LEYES']];
  M.huelga_sind_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, OPS = HSX.map(function (x) { return x[1]; });
    elegir(el, api, function () { var q = HSX[N.rot(HSX.length, u)]; return { cons: 'PISTA: «' + q[0] + '» ¿QUÉ ES?', html: '<div class="md-emo">🔎</div>', ops: mezclar([q[1]].concat(mezclar(OPS.filter(function (x) { return x !== q[1]; })).slice(0, 2))), ok: q[1], ayuda: 'HUELGA: DEJAR DE TRABAJAR. SINDICATO: LA ORGANIZACIÓN.', bien: '¡SÍ! ' + q[1].replace(/^\S+ /, '') + '.' }; });
  } };
  var RESA = [['⚔️', 'PELEAS Y GUERRAS', 'MUCHOS CONFLICTOS SE RESOLVÍAN CON <b>PELEAS O GUERRAS</b>'], ['💪', 'EL MÁS FUERTE', 'MUCHAS VECES GANABA <b>EL MÁS FUERTE</b>, AUNQUE NO TUVIERA RAZÓN'], ['👑', 'EL REY DECIDÍA', 'OTRAS VECES DECIDÍA <b>EL REY O UN JEFE</b>, SIN PREGUNTAR A NADIE']];
  M.resolver_antes = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">⏳</div>', txt: '¿CÓMO SE RESOLVÍAN LOS CONFLICTOS HACE MUCHO TIEMPO?' }];
      RESA.forEach(function (q, k) { P.push({ vis: fila(RESA.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: q[2] + '.' }); });
      P.push({ vis: fila(RESA.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('⚖️ NO SIEMPRE ERA JUSTO', 'mal'), txt: 'ESAS FORMAS <b>NO SIEMPRE ERAN JUSTAS</b>.' }); return P; });
  } };
  var RAX = [['DOS PUEBLOS QUERÍAN LA MISMA TIERRA. ¿CÓMO LO RESOLVÍAN MUCHAS VECES?', ['⚔️ CON UNA GUERRA', '🗳️ VOTANDO'], 0], ['GANABA EL MÁS FUERTE, AUNQUE NO TUVIERA RAZÓN. ¿ERA JUSTO?', ['❌ NO, NO ERA JUSTO', '✅ SÍ, ERA JUSTO'], 0], ['¿QUIÉN DECIDÍA MUCHAS VECES, SIN PREGUNTAR A NADIE?', ['👑 EL REY O UN JEFE', '🧒 LOS CHICOS'], 0]];
  M.resolver_antes_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = RAX[N.rot(RAX.length, u)]; return { cons: q[0], html: '<div class="md-emo">⏳</div>', ops: mezclar(q[1].slice()), ok: q[1][q[2]], ayuda: 'ANTES GANABA EL MÁS FUERTE O DECIDÍA EL REY.', bien: '¡SÍ! ' + q[1][q[2]].replace(/^\S+ /, '') + '.' }; });
  } };
  var NOOP = [['👩', 'LAS MUJERES'], ['🧑‍🌾', 'LOS POBRES'], ['🏕️', 'LOS PUEBLOS ORIGINARIOS']];
  M.no_opinaban = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🗣️❌</div>', txt: 'HACE MUCHO TIEMPO, NO TODOS PODÍAN <b>OPINAR</b>.' }];
      NOOP.forEach(function (q, k) { P.push({ vis: fila(NOOP.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: q[1] + ' CASI <b>NO PODÍAN OPINAR</b>.' }); });
      P.push({ vis: fila(NOOP.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('🙉 SUS IDEAS NO SE ESCUCHABAN: SOLUCIONES INJUSTAS', 'mal'), txt: 'SUS IDEAS NO SE ESCUCHABAN. POR ESO MUCHAS SOLUCIONES ERAN <b>INJUSTAS</b>.' });
      P.push({ vis: '<div class="md-emo">🙋‍♀️🙋🙋‍♂️</div>' + card('✅ HOY TODOS OPINAMOS'), txt: 'HOY <b>TODOS</b> PODEMOS OPINAR.' }); return P; });
  } };
  var NOX = [['💸 A LAS MUJERES LES PAGAN MENOS POR EL MISMO TRABAJO', 1], ['🙉 SOLO EL JEFE OPINA Y A LOS DEMÁS NO LOS ESCUCHAN', 1], ['💪 GANA EL MÁS FUERTE AUNQUE NO TENGA RAZÓN', 1], ['🟰 TODOS COBRAN LO MISMO POR EL MISMO TRABAJO', 0], ['🗣️ TODOS PUEDEN DAR SU OPINIÓN', 0], ['👂 SE ESCUCHA A TODOS ANTES DE DECIDIR', 0]];
  M.no_opinaban_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { return { tit: '¿ES JUSTO O INJUSTO?', cajas: ['✅ JUSTO', '❌ INJUSTO'], items: mezclar(NOX.slice()).map(function (x, i) { return { v: 'j' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  var RESH = [['🗣️', 'DECIMOS', 'CADA UNO <b>DICE LO QUE QUIERE</b> O LO QUE LE PASA'], ['👂', 'ESCUCHAMOS', '<b>ESCUCHAMOS AL OTRO</b>, SIN INTERRUMPIR'], ['💡', 'PROPONEMOS', '<b>PENSAMOS SOLUCIONES</b> ENTRE TODOS'], ['🤝', 'ACUERDO', 'HACEMOS UN <b>ACUERDO</b>: TODOS ACEPTAN LA SOLUCIÓN']];
  M.resolver_hoy = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Conflicto', CONFQ.map(function (x, i) { return [i, x[1] + ' ' + x[0]]; }), 0), function (o) { var c = CONFQ[+(o.c || 0)] || CONFQ[0], sol = ['UN RATO CADA UNO CON LA PELOTA', 'HOY DIBUJITOS Y MAÑANA PELÍCULA', 'EL PARTIDO A LA MAÑANA Y LA FERIA A LA TARDE'][+(o.c || 0)] || '';
      var P = [{ vis: '<div class="md-emo">😠 ' + c[1] + ' 😠</div>', txt: 'HOY RESOLVEMOS LOS CONFLICTOS <b>HABLANDO</b>. ¿CÓMO?' }];
      RESH.forEach(function (q, k) { P.push({ vis: lineaP(RESH, k), txt: (k + 1) + '. ' + q[2] + '.' }); });
      P.push({ vis: '<div class="md-emo">😊 ' + c[1] + ' 😊</div>' + card('🤝 ACUERDO: ' + sol), txt: 'POR EJEMPLO: <b>' + sol + '</b>. ¡SIN PELEAR!' }); return P; });
  } };
  var RHX = [[0, 1, 3], [0, 1, 2, 3], [1, 2, 3], [0, 2, 3]];
  M.resolver_hoy_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    ordenar(el, api, function () { var v = RHX[N.rot(RHX.length, u)]; return { cons: 'ORDENÁ LOS PASOS PARA RESOLVER UN CONFLICTO.', items: v.map(function (i) { return RESH[i][0] + ' ' + RESH[i][2].replace(/<\/?b>/g, ''); }), bien: '¡ASÍ SE RESUELVE SIN PELEAR!' }; });
  } };
  var VOTI = [['⚽ FÚTBOL', '🏀 BÁSQUET', '🏐 VÓLEY'], ['🍕 PIZZA', '🍔 HAMBURGUESAS', '🥟 EMPANADAS'], ['🌳 PLAZA', '🏊 PILETA', '📚 BIBLIOTECA']];
  function votosD(I, V, hasta) { return '<div class="md-fila" style="align-items:flex-end;justify-content:center">' + I.map(function (t, i) { var on = hasta > i; return '<div style="text-align:center;margin:0 10px"><div style="font-size:17px;line-height:1.1;min-height:20px">' + (on ? new Array(V[i] + 1).join('✋') : '') + '</div><div style="font-size:28px;font-weight:900">' + (on ? V[i] : '?') + '</div><b>' + t + '</b></div>'; }).join('') + '</div>'; }
  M.votar_idea = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('v', 'Votamos', VOTI.map(function (x, i) { return [i, x.map(function (y) { return y.split(' ')[1]; }).join(', ')]; }), 0), function (o) { var I = VOTI[+(o.v || 0)] || VOTI[0], V = [[7, 4, 3], [5, 3, 8], [4, 9, 2]][+(o.v || 0)] || [7, 4, 3], mx = Math.max.apply(null, V), g = I[V.indexOf(mx)];
      var P = [{ vis: votosD(I, V, 0), txt: 'SI SOMOS MUCHOS Y NO NOS PONEMOS DE ACUERDO, PODEMOS <b>VOTAR</b>.' }];
      I.forEach(function (t, k) { P.push({ vis: votosD(I, V, k + 1), txt: t + ': <b>' + V[k] + '</b> VOTOS.' }); });
      P.push({ vis: votosD(I, V, 3) + card('🏆 GANA: ' + g), txt: 'GANA LA IDEA QUE ELIGEN <b>MÁS PERSONAS</b>: ' + g + ', CON ' + mx + ' VOTOS.' });
      P.push({ vis: '<div class="md-emo">📜⚖️</div>' + card('PARA CONFLICTOS GRANDES: LEYES Y JUECES'), txt: 'PARA LOS CONFLICTOS GRANDES TAMBIÉN HAY <b>LEYES Y JUECES</b> QUE AYUDAN A RESOLVERLOS.' }); return P; });
  } };
  M.votar_idea_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var I = VOTI[N.rot(VOTI.length, u)], V = mezclar([R(2, 4), R(5, 7), R(8, 10)]), g = I[V.indexOf(Math.max.apply(null, V))]; return { cons: 'EN EL GRADO VOTARON. ¿QUÉ IDEA GANA?', html: votosD(I, V, 3), ops: mezclar(I.slice()), ok: g, ayuda: 'GANA LA QUE TIENE MÁS VOTOS: EL NÚMERO MÁS GRANDE.', bien: '¡SÍ! GANA ' + g.replace(/^\S+ /, '') + '.' }; });
  } };

  // ================= SOCIALES 2.º · misión 8: distintas costumbres, mismos derechos =================
  var CULQ = [['LUCÍA', 'VINO DEL NORTE', ['🥟', 'EMPANADAS'], ['🧣', 'PONCHO'], ['👶', 'LLEVAN AL BEBÉ EN UN AGUAYO EN LA ESPALDA'], ['🗣️', 'HABLAN CASTELLANO Y QUECHUA']], ['MATEO', 'VINO DE VENEZUELA', ['🫓', 'AREPAS'], ['👕', 'CAMISA BLANCA'], ['👶', 'LLEVAN AL BEBÉ EN BRAZOS'], ['🗣️', 'HABLAN CASTELLANO']], ['LI', 'VINO DE CHINA', ['🍚', 'ARROZ'], ['🧧', 'ROPA ROJA EN LAS FIESTAS'], ['👶', 'LLEVAN AL BEBÉ EN UN COCHECITO'], ['🗣️', 'HABLAN CHINO Y CASTELLANO']], ['ANA', 'VINO DE MÉXICO', ['🌮', 'TORTILLAS'], ['👗', 'VESTIDO BORDADO'], ['👶', 'LLEVAN AL BEBÉ EN UN REBOZO'], ['🗣️', 'HABLAN CASTELLANO']]];
  M.cultura_que = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('f', 'Familia de', CULQ.map(function (x, i) { return [i, x[0]]; }), 0), function (o) { var f = CULQ[+(o.f || 0)] || CULQ[0], L = [f[2], f[3], f[4], f[5]];
      var P = [{ vis: '<div class="md-emo">🏘️👨‍👩‍👧👨‍👩‍👦</div>' + card('CULTURA: LA FORMA DE VIVIR DE UN GRUPO'), txt: 'EN EL BARRIO DE LOLA VIVEN FAMILIAS DE DISTINTOS LUGARES. CADA UNA TIENE SU <b>CULTURA</b>: SU FORMA DE VIVIR.' },
        { vis: '<div class="md-emo">👨‍👩‍👧</div><p class="md-big">FAMILIA DE ' + f[0] + '</p>', txt: 'LA FAMILIA DE <b>' + f[0] + '</b> ' + f[1] + '.' }];
      ['COMEN', 'SE PONEN', '', ''].forEach(function (v, k) { P.push({ vis: fila(L.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1].split(' ').slice(0, 3).join(' '), j === k ? 'on' : ''); }).join('')), txt: (v ? v + ' <b>' + L[k][1] + '</b>' : '<b>' + L[k][1] + '</b>') + '.' }); });
      P.push({ vis: '<div class="md-emo">' + CULQ.map(function (x) { return x[2][0]; }).join(' ') + '</div>' + card('🤝 CADA FAMILIA TIENE SUS COSTUMBRES Y TODAS TIENEN LOS MISMOS DERECHOS'), txt: 'CADA FAMILIA TIENE SUS <b>COSTUMBRES</b>. ¡Y TODAS TIENEN LOS <b>MISMOS DERECHOS</b>!' }); return P; });
  } };
  var CULX = [['ES UNA TELA DE COLORES QUE EN EL NORTE SE USA PARA CARGAR COSAS O AL BEBÉ EN LA ESPALDA.', '🎒 AGUAYO'], ['ES UNA PRENDA DE LANA CON UN AGUJERO PARA LA CABEZA QUE ABRIGA EN EL CAMPO.', '🧣 PONCHO'], ['ES UNA COMIDA REDONDA DE MAÍZ QUE SE COME MUCHO EN VENEZUELA.', '🫓 AREPA'], ['ES UNA MASA RELLENA Y CERRADA, AL HORNO O FRITA.', '🥟 EMPANADA'], ['ES UNA MASA FINA Y REDONDA DE MAÍZ QUE SE COME MUCHO EN MÉXICO.', '🌮 TORTILLA']];
  M.cultura_que_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, OPS = CULX.map(function (x) { return x[1]; });
    elegir(el, api, function () { var q = CULX[N.rot(CULX.length, u)]; return { cons: 'PISTA: «' + q[0] + '» ¿QUÉ ES?', html: '<div class="md-emo">🔎</div>', ops: mezclar([q[1]].concat(mezclar(OPS.filter(function (x) { return x !== q[1]; })).slice(0, 2))), ok: q[1], ayuda: 'LEÉ LA PISTA CON ATENCIÓN: ¿ES ROPA O COMIDA?', bien: '¡SÍ! ' + q[1].replace(/^\S+ /, '') + '.' }; });
  } };
  var COMR = [['🥟', 'EMPANADAS'], ['🫓', 'AREPAS'], ['🌮', 'TORTILLAS'], ['🍚', 'ARROZ'], ['🍲', 'LOCRO']];
  M.comidas_respeto = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🍽️</div>', txt: 'EN CADA CASA SE COMEN COSAS DISTINTAS.' }];
      COMR.forEach(function (q, k) { P.push({ vis: fila(COMR.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: 'EN UNA CASA COMEN <b>' + q[1] + '</b>.' }); });
      P.push({ vis: fila(COMR.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('🟰 NINGUNA ES MEJOR QUE OTRA: SON DISTINTAS'), txt: '¿CUÁL ES LA MEJOR? <b>NINGUNA</b>: SON DISTINTAS, Y TODAS SON RICAS PARA ALGUIEN.' });
      P.push({ vis: '<div class="md-emo">😋🤝</div>' + card('RESPETAR: TRATAR BIEN LO QUE ES DISTINTO'), txt: 'LO MISMO PASA CON LA ROPA Y LAS FIESTAS: LAS <b>RESPETAMOS</b>.' }); return P; });
  } };
  var CRX = [['😋 PRUEBO UNA COMIDA NUEVA DE MI COMPAÑERA', 0], ['❓ PREGUNTO CÓMO SE HACE LA AREPA', 0], ['👏 ME GUSTA EL PONCHO DE MI AMIGO', 0], ['🤢 DIGO QUE LA COMIDA DE OTRO ES FEA', 1], ['😂 ME RÍO DE LA ROPA DE UN COMPAÑERO', 1], ['🙅 DIGO QUE MI COMIDA ES LA ÚNICA BUENA', 1]];
  M.comidas_respeto_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { return { tit: '¿RESPETA O NO RESPETA?', cajas: ['🤝 RESPETA', '❌ NO RESPETA'], items: mezclar(CRX.slice()).map(function (x, i) { return { v: 'r' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  var HVID = [['🌾', 'NACIÓ', 'DOÑA ROSA <b>NACIÓ EN EL CAMPO</b>'], ['🚆', 'TREN', 'DE JOVEN <b>LLEGÓ EN TREN</b> A LA CIUDAD, DESDE OTRA PROVINCIA'], ['🧵', 'COSTURERA', '<b>TRABAJÓ DE COSTURERA</b>'], ['🏪', 'FERIA', 'TUVO SU <b>PUESTO EN LA FERIA</b>'], ['👨‍👩‍👧', 'HIJOS', '<b>CRIÓ A SUS HIJOS</b> EN EL BARRIO'], ['👵', 'ABUELA', 'HOY <b>ES ABUELA</b> Y LE CUENTA SU VIDA A LOLA']];
  M.historia_vida = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">👧🎤👵</div>' + card('HISTORIA DE VIDA: LO QUE LE PASÓ A ALGUIEN CON LOS AÑOS'), txt: 'LOLA <b>ENTREVISTA</b> A DOÑA ROSA: LE HACE PREGUNTAS Y ESCUCHA SU <b>HISTORIA DE VIDA</b>.' }];
      HVID.forEach(function (q, k) { P.push({ vis: lineaP(HVID, k), txt: (k + 1) + '. ' + q[2] + '.' }); }); return P; });
  } };
  var HVX = [[0, 1, 3, 5], [0, 2, 4, 5], [1, 2, 3, 5], [0, 1, 2, 4]];
  M.historia_vida_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    ordenar(el, api, function () { var v = HVX[N.rot(HVX.length, u)]; return { cons: 'ORDENÁ LA VIDA DE DOÑA ROSA.', items: v.map(function (i) { return HVID[i][0] + ' ' + HVID[i][2].replace(/<\/?b>/g, '').replace('DOÑA ROSA ', ''); }), bien: '¡ESA ES SU HISTORIA DE VIDA!' }; });
  } };
  var CHER = [['👵', 'ABUELA', 'LA ABUELA LE CONTÓ UN CUENTO A LA MAMÁ'], ['👩', 'MAMÁ', 'LA MAMÁ SE LO CUENTA A LOLA'], ['👧', 'LOLA', 'Y UN DÍA LOLA SE LO VA A CONTAR A SUS HIJOS']];
  M.cuento_heredado = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">📖</div>' + card('HEREDAR: RECIBIR ALGO DE LOS MAYORES'), txt: '<b>HEREDAR</b> ES RECIBIR ALGO DE LOS MAYORES, COMO UN CUENTO, UNA CANCIÓN O UNA RECETA.' }];
      CHER.forEach(function (q, k) { P.push({ vis: lineaP(CHER, k), txt: q[2] + '.' }); });
      P.push({ vis: '<div class="md-emo">📖 🎵 🍲</div>' + card('PASAN DE ABUELOS A NIETOS'), txt: 'ASÍ, CUENTOS, CANCIONES Y RECETAS <b>PASAN DE ABUELOS A NIETOS</b>. ¡SON UN TESORO DE LA FAMILIA!' }); return P; });
  } };
  var HERX = [['¿QUÉ ES HEREDAR UN CUENTO?', ['📖 RECIBIRLO DE LOS MAYORES', '🛒 COMPRARLO EN UN NEGOCIO'], 0], ['EN UNA ENTREVISTA, ¿QUÉ HACEMOS?', ['🎤 PREGUNTAMOS Y ESCUCHAMOS', '🙉 HABLAMOS SIN ESCUCHAR'], 0], ['¿QUIÉN LE CONTÓ EL CUENTO A LA MAMÁ DE LOLA?', ['👵 LA ABUELA', '📺 LA TELE'], 0], ['¿QUÉ SE PUEDE HEREDAR DE LOS ABUELOS?', ['🍲 UNA RECETA', '🚗 UN SEMÁFORO'], 0]];
  M.cuento_heredado_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = HERX[N.rot(HERX.length, u)]; return { cons: q[0], html: '<div class="md-emo">👵➜👩➜👧</div>', ops: mezclar(q[1].slice()), ok: q[1][q[2]], ayuda: 'LOS CUENTOS PASAN DE ABUELOS A NIETOS.', bien: '¡SÍ! ' + q[1][q[2]].replace(/^\S+ /, '') + '.' }; });
  } };
  var PREJ = [['UN CHICO NUEVO HABLA OTRO IDIOMA', '«NO VA A SABER JUGAR»', 'JUEGA MUY BIEN AL FÚTBOL'], ['UNA NENA LLEGÓ DE OTRA PROVINCIA', '«VA A SER ABURRIDA»', 'SABE CUENTOS DIVERTIDÍSIMOS'], ['UN ABUELO VIVE AL LADO', '«NO SABE USAR LA COMPU»', 'LE ENSEÑA A LOLA A ARMAR UN BARRILETE']];
  M.prejuicio_conocer = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Caso', PREJ.map(function (x, i) { return [i, 'CASO ' + (i + 1)]; }), 0), function (o) { var c = PREJ[+(o.c || 0)] || PREJ[0];
      return [{ vis: '<div class="md-emo">🧒❓</div>' + card(c[0]), txt: c[0] + '.' },
        { vis: '<div class="md-emo">🗯️</div>' + card('ALGUIEN DICE: ' + c[1], 'mal'), txt: 'ALGUIEN DICE: ' + c[1] + '. ¡PERO TODAVÍA NO LO CONOCE!' },
        { vis: '<div class="md-emo">🚫🧠</div>' + card('PREJUICIO: PENSAR ALGO SIN CONOCER'), txt: 'ESO ES UN <b>PREJUICIO</b>: PENSAR ALGO DE UNA PERSONA SIN CONOCERLA.' },
        { vis: '<div class="md-emo">🤝😊</div>' + card('AL CONOCERLO: ' + c[2]), txt: 'CUANDO LO CONOCEMOS, DESCUBRIMOS QUE ' + c[2] + '. <b>PRIMERO CONOCEMOS</b>, DESPUÉS OPINAMOS.' }]; });
  } };
  var PJX = [['«ESA NENA ES DE OTRO PAÍS, SEGURO NO ES BUENA ALUMNA», DICE ALGUIEN QUE NO LA CONOCE.', 1], ['«JUGUÉ CON TOMI Y ES MUY BUEN COMPAÑERO», DICE SOFI DESPUÉS DE CONOCERLO.', 0], ['«EL CHICO NUEVO NO VA A SABER JUGAR», DICE ALGUIEN SIN VERLO JUGAR.', 1], ['«LE PREGUNTÉ A LI Y ME CONTÓ CÓMO FESTEJAN», DICE LOLA.', 0]];
  M.prejuicio_conocer_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = PJX[N.rot(PJX.length, u)]; return { cons: 'TARJETA: ' + q[0] + ' ¿ES UN PREJUICIO?', html: '<div class="md-emo">🤔</div>', ops: ['🚫 SÍ, ES PREJUICIO', '🤝 NO, LO CONOCE'], ok: q[1] ? '🚫 SÍ, ES PREJUICIO' : '🤝 NO, LO CONOCE', ayuda: 'ES PREJUICIO SI OPINA SIN CONOCER A LA PERSONA.', bien: q[1] ? '¡SÍ! OPINA SIN CONOCER.' : '¡BIEN! PRIMERO LO CONOCIÓ.' }; });
  } };
  var DISC = [['🎨', 'SU COLOR'], ['🗣️', 'SU IDIOMA O SU TONADA'], ['🙏', 'SU RELIGIÓN'], ['🌎', 'EL LUGAR DE DONDE VIENE']];
  var DISI = [['🙋', 'LO INVITAMOS A JUGAR'], ['❓', 'LE PREGUNTAMOS POR SUS COSTUMBRES'], ['🧑‍🏫', 'SI LO TRATAN MAL, AVISAMOS A UN ADULTO']];
  M.discriminar_no = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🚪🚫🧒</div>' + card('DISCRIMINAR: TRATAR MAL O DEJAR AFUERA A ALGUIEN POR SER DISTINTO', 'mal'), txt: '<b>DISCRIMINAR</b> ES TRATAR MAL O DEJAR AFUERA A ALGUIEN POR SER DISTINTO.' },
      { vis: fila(DISC.map(function (x) { return ficha(x[0], x[1]); }).join('')), txt: '<b>NADIE</b> PUEDE SER DISCRIMINADO POR SU COLOR, SU IDIOMA, SU RELIGIÓN O DE DÓNDE VIENE.' }];
      DISI.forEach(function (q, k) { P.push({ vis: fila(DISI.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: 'LO QUE SÍ HACEMOS: <b>' + q[1] + '</b>.' }); }); return P; });
  } };
  var DISX = [['🙋 INVITO A JUGAR AL CHICO NUEVO', 0], ['❓ LE PREGUNTO A MI COMPAÑERA CÓMO FESTEJAN EN SU PROVINCIA', 0], ['🧑‍🏫 AVISO A LA MAESTRA SI TRATAN MAL A ALGUIEN', 0], ['😂 ME BURLO DE UN COMPAÑERO POR SU TONADA', 1], ['🚪 DEJO AFUERA AL QUE HABLA OTRO IDIOMA', 1], ['🙊 NO JUEGO CON ALGUIEN POR SU COLOR', 1]];
  M.discriminar_no_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { return { tit: '¿ESTÁ BIEN O ESTÁ MAL?', cajas: ['✅ BIEN', '❌ MAL'], items: mezclar(DISX.slice()).map(function (x, i) { return { v: 'd' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  var CARN = [['🎵', 'MÚSICA', 'HAY <b>MÚSICA</b> Y <b>BAILE</b>'], ['🎭', 'DISFRACES', 'LA GENTE SE PONE <b>DISFRACES</b> Y MÁSCARAS'], ['🥁', 'MURGA', 'LA <b>MURGA</b> CANTA Y BAILA POR LA CALLE, CON BOMBOS'], ['💃', 'COMPARSA', 'LA <b>COMPARSA</b> DESFILA BAILANDO, CON TRAJES IGUALES'], ['🫧', 'ESPUMA', 'Y HAY MUCHA <b>ESPUMA</b> Y PAPELITOS']];
  M.carnaval_fiesta = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🎉</div>' + card('CARNAVAL: UNA FIESTA CON MÚSICA, BAILE Y DISFRACES'), txt: 'EL <b>CARNAVAL</b> ES UNA FIESTA QUE SE FESTEJA EN MUCHOS LUGARES DE AMÉRICA.' }];
      CARN.forEach(function (q, k) { P.push({ vis: fila(CARN.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: q[2] + '.' }); });
      P.push({ vis: fila(CARN.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('🌎 CADA LUGAR LO FESTEJA A SU MANERA'), txt: 'CADA LUGAR LO FESTEJA <b>A SU MANERA</b>.' }); return P; });
  } };
  var CARX = [['GRUPO QUE CANTA Y BAILA POR LA CALLE, TOCANDO BOMBOS.', '🥁 MURGA'], ['GRUPO QUE DESFILA BAILANDO, TODOS CON TRAJES IGUALES.', '💃 COMPARSA'], ['ROPA Y MÁSCARA PARA PARECER OTRA PERSONA O UN ANIMAL.', '🎭 DISFRAZ'], ['FIESTA CON MÚSICA, BAILE, DISFRACES Y ESPUMA.', '🎉 CARNAVAL']];
  M.carnaval_fiesta_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, OPS = CARX.map(function (x) { return x[1]; });
    elegir(el, api, function () { var q = CARX[N.rot(CARX.length, u)]; return { cons: 'PISTA: «' + q[0] + '» ¿QUÉ ES?', html: '<div class="md-emo">🎉</div>', ops: mezclar([q[1]].concat(mezclar(OPS.filter(function (x) { return x !== q[1]; })).slice(0, 2))), ok: q[1], ayuda: 'MURGA: BOMBOS. COMPARSA: TRAJES IGUALES.', bien: '¡SÍ! ' + q[1].replace(/^\S+ /, '') + '.' }; });
  } };
  var FIEC = [['🎉', 'CARNAVAL', 'CON MÚSICA, MURGAS, COMPARSAS Y DISFRACES', 'TIENE COMPARSAS, DISFRACES, MÚSICA Y ESPUMA.'], ['🐉', 'AÑO NUEVO CHINO', 'CON DRAGONES DE TELA QUE BAILAN POR LA CALLE', 'BAILAN DRAGONES DE TELA POR LA CALLE.'], ['🌄', 'PACHAMAMA', 'SE AGRADECE A LA MADRE TIERRA CON COMIDA Y MÚSICA', 'SE AGRADECE A LA MADRE TIERRA CON COMIDA Y BEBIDA.']];
  M.fiestas_culturas = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('f', 'Fiesta', FIEC.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var f = FIEC[+(o.f || 0)] || FIEC[0];
      return [{ vis: '<div class="md-emo">🎊</div>', txt: 'CADA CULTURA TIENE SUS <b>FIESTAS</b>.' },
        { vis: '<div class="md-emo">' + f[0] + '</div><p class="md-big">' + f[1] + '</p>', txt: 'ESTA FIESTA ES ' + (f[1] === 'PACHAMAMA' ? 'LA FIESTA DE LA <b>PACHAMAMA</b>' : 'EL <b>' + f[1] + '</b>') + '.' },
        { vis: '<div class="md-emo">' + f[0] + '</div>' + card(f[2]), txt: 'SE FESTEJA ' + f[2] + '.' },
        { vis: fila(FIEC.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('🤝 COMPARTIR LAS FIESTAS NOS AYUDA A CONOCERNOS'), txt: 'TODAS LAS FIESTAS VALEN. <b>COMPARTIRLAS</b> NOS AYUDA A CONOCERNOS.' }]; });
  } };
  M.fiestas_culturas_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var f = FIEC[N.rot(FIEC.length, u)]; return { cons: 'PISTA: «' + f[3] + '» ¿QUÉ FIESTA ES?', html: '<div class="md-emo">🎊</div>', ops: mezclar(FIEC.map(function (x) { return x[0] + ' ' + x[1]; })), ok: f[0] + ' ' + f[1], ayuda: 'DRAGONES: AÑO NUEVO CHINO. MADRE TIERRA: PACHAMAMA.', bien: '¡SÍ! ' + f[1] + '.' }; });
  } };

  // ================= SOCIALES 2.º · misión 9: acceso desigual a bienes y servicios =================
  var BSV = [['👕', 'ROPA', 0], ['🍞', 'PAN', 0], ['🧸', 'JUGUETE', 0], ['👟', 'ZAPATILLAS', 0], ['🚰', 'AGUA DE LA CANILLA', 1], ['💡', 'LUZ', 1], ['🚌', 'COLECTIVO', 1], ['🏥', 'HOSPITAL', 1]];
  M.bien_servicio = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var B = BSV.filter(function (x) { return !x[2]; }), S2 = BSV.filter(function (x) { return x[2]; });
      return [{ vis: '<div class="md-emo">👧🎤</div>', txt: 'LOLA MIRA LO QUE USAN LAS FAMILIAS TODOS LOS DÍAS.' },
        { vis: fila(B.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('🛍️ BIENES: COSAS QUE SE COMPRAN'), txt: 'LA ROPA, EL PAN Y LOS JUGUETES SON <b>BIENES</b>: COSAS QUE SE COMPRAN Y SE USAN.' },
        { vis: fila(S2.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('🚰 SERVICIOS: NOS LOS DAN PARA VIVIR MEJOR'), txt: 'EL AGUA, LA LUZ Y EL COLECTIVO SON <b>SERVICIOS</b>: NOS LOS DAN PARA VIVIR MEJOR.' },
        { vis: card('🛍️ BIEN = SE COMPRA') + card('🚰 SERVICIO = NOS LO DAN'), txt: 'LOS DOS SON NECESARIOS PARA VIVIR BIEN.' }]; });
  } };
  M.bien_servicio_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = BSV[N.rot(BSV.length, u)]; return { cons: '¿' + q[1] + ' ES UN BIEN O UN SERVICIO?', html: '<div class="md-emo">' + q[0] + '</div>', ops: ['🛍️ BIEN', '🚰 SERVICIO'], ok: q[2] ? '🚰 SERVICIO' : '🛍️ BIEN', ayuda: 'SI SE COMPRA Y SE GUARDA, ES UN BIEN. SI NOS LO DAN PARA VIVIR MEJOR, ES UN SERVICIO.', bien: '¡SÍ! ES ' + (q[2] ? 'UN SERVICIO' : 'UN BIEN') + '.' }; });
  } };
  var DBAR = [['🚰', 'AGUA DE LA CANILLA', '🪣', 'AGUA CON BALDES'], ['💡', 'CALLES CON LUZ', '🌑', 'CALLES OSCURAS'], ['🛣️', 'CALLES DE ASFALTO', '🟫', 'CALLES DE TIERRA'], ['🚌', 'PASA EL COLECTIVO', '🚶', 'NO PASA EL COLECTIVO']];
  M.dos_barrios = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: dosCol('🏘️ LAS FLORES', '🏚️ EL MONTE', [], []), txt: 'LOLA COMPARA DOS BARRIOS: <b>LAS FLORES</b> Y <b>EL MONTE</b>.' }];
      DBAR.forEach(function (q, k) { var S2 = DBAR.slice(0, k + 1); P.push({ vis: dosCol('🏘️ LAS FLORES', '🏚️ EL MONTE', S2.map(function (x) { return [x[0], x[1]]; }), S2.map(function (x) { return [x[2], x[3]]; })), txt: 'LAS FLORES: <b>' + q[1] + '</b>. EL MONTE: <b>' + q[3] + '</b>.' }); });
      P.push({ vis: '<div class="md-emo">🏘️ ≠ 🏚️</div>' + card('⚖️ DESIGUAL: NO TODOS TIENEN LO MISMO', 'mal'), txt: 'NO TIENEN LO MISMO: ES <b>DESIGUAL</b>. ¡LOS DOS BARRIOS MERECEN LOS SERVICIOS!' }); return P; });
  } };
  var DBX = [['🚰 SALE AGUA DE LA CANILLA', 0], ['💡 LAS CALLES TIENEN LUZ', 0], ['🚌 PASA EL COLECTIVO', 0], ['🪣 BUSCAN EL AGUA CON BALDES', 1], ['🌑 LAS CALLES ESTÁN OSCURAS', 1], ['🚶 NO PASA EL COLECTIVO', 1]];
  M.dos_barrios_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { return { tit: '¿TIENEN EL SERVICIO O NO?', cajas: ['✅ LO TIENEN', '❌ NO LO TIENEN'], items: mezclar(DBX.slice()).map(function (x, i) { return { v: 'b' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  var VIVD = [['🧱', 'PAREDES FIRMES', 'TIENE <b>PAREDES FIRMES</b> QUE NO SE CAEN'], ['🏠', 'TECHO SIN GOTERAS', 'TIENE UN <b>TECHO</b> QUE NO DEJA PASAR LA LLUVIA'], ['🚰', 'AGUA', 'TIENE <b>AGUA</b> PARA TOMAR Y LAVARSE'], ['🚽', 'BAÑO', 'TIENE <b>BAÑO</b>'], ['💡', 'LUZ', 'Y TIENE <b>LUZ</b>']];
  M.vivienda_digna = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🏠❓</div>' + card('VIVIENDA DIGNA: UNA CASA SEGURA'), txt: '¿QUÉ TIENE UNA <b>VIVIENDA DIGNA</b>? VAMOS A ARMARLA.' }];
      VIVD.forEach(function (q, k) { P.push({ vis: fila(VIVD.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: q[2] + '.' }); });
      P.push({ vis: fila(VIVD.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('🤝 TODAS LAS FAMILIAS TIENEN DERECHO A UNA'), txt: 'TODAS LAS FAMILIAS TIENEN <b>DERECHO</b> A UNA VIVIENDA DIGNA.' }); return P; });
  } };
  var VDX = [['TIENE TECHO, PAREDES FIRMES, AGUA, BAÑO Y LUZ.', 1], ['SE LLUEVE EL TECHO CADA VEZ QUE LLUEVE.', 0], ['NO TIENE BAÑO NI AGUA.', 0], ['TIENE PAREDES FIRMES, AGUA Y LUZ, Y EL TECHO NO SE LLUEVE.', 1], ['LAS PAREDES SE ESTÁN CAYENDO.', 0]];
  M.vivienda_digna_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = VDX[N.rot(VDX.length, u)]; return { cons: 'TARJETA: «' + q[0] + '» ¿ES UNA VIVIENDA DIGNA?', html: '<div class="md-emo">🏠</div>', ops: ['✅ SÍ', '❌ NO'], ok: q[1] ? '✅ SÍ' : '❌ NO', ayuda: 'UNA VIVIENDA DIGNA TIENE TECHO, PAREDES FIRMES, AGUA, BAÑO Y LUZ.', bien: q[1] ? '¡SÍ! ES UNA CASA SEGURA.' : '¡BIEN! LE FALTA ALGO PARA SER DIGNA.' }; });
  } };
  var SALD = [['🏥', 'SALITA Y HOSPITAL', 'EN LA <b>SALITA</b> Y EN EL <b>HOSPITAL PÚBLICO</b> NOS ATIENDEN SIN PAGAR'], ['💉', 'VACUNAS', 'NOS DAN LAS <b>VACUNAS</b> QUE NOS CUIDAN DE ENFERMEDADES'], ['🩺', 'CONTROLES', 'NOS HACEN <b>CONTROLES</b> PARA VER QUE CRECEMOS BIEN']];
  M.salud_derecho = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🤒➜😊</div>' + card('DERECHO A LA SALUD: QUE NOS CUREN Y NOS CUIDEN'), txt: 'TODAS LAS PERSONAS TIENEN <b>DERECHO A LA SALUD</b>.' }];
      SALD.forEach(function (q, k) { P.push({ vis: fila(SALD.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: q[2] + '.' }); });
      P.push({ vis: fila(SALD.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('💛 ES PARA TODOS, SIN PAGAR'), txt: 'ES PARA <b>TODOS</b>, TENGAN O NO TENGAN DINERO.' }); return P; });
  } };
  var SDX = [['¿HAY QUE PAGAR EN EL HOSPITAL PÚBLICO?', ['🆓 NO, ES GRATIS', '💰 SÍ, ES CARO'], 0], ['¿PARA QUÉ SIRVEN LAS VACUNAS?', ['💉 PARA CUIDARNOS DE ENFERMEDADES', '🍭 PARA QUE NOS DEN CARAMELOS'], 0], ['¿QUIÉN TIENE DERECHO A LA SALUD?', ['👨‍👩‍👧 TODAS LAS PERSONAS', '💰 SOLO LOS QUE TIENEN DINERO'], 0], ['¿ADÓNDE VAMOS SI ESTAMOS ENFERMOS?', ['🏥 A LA SALITA O AL HOSPITAL', '🛒 AL SUPERMERCADO'], 0]];
  M.salud_derecho_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = SDX[N.rot(SDX.length, u)]; return { cons: q[0], html: '<div class="md-emo">🩺</div>', ops: mezclar(q[1].slice()), ok: q[1][q[2]], ayuda: 'LA SALUD ES UN DERECHO DE TODAS LAS PERSONAS.', bien: '¡SÍ! ' + q[1][q[2]].replace(/^\S+ /, '') + '.' }; });
  } };
  var SOLQ = [['🍲', 'COMEDOR COMUNITARIO', 'FALTA COMIDA EN ALGUNAS CASAS', 'LOS VECINOS COCINAN JUNTOS Y COMPARTEN LA COMIDA'], ['🧥', 'ROPERO SOLIDARIO', 'LLEGA EL FRÍO Y FALTAN ABRIGOS', 'LOS VECINOS JUNTAN ROPA Y LA REGALAN'], ['✏️', 'JUNTAR ÚTILES', 'A ALGUNOS CHICOS LES FALTAN ÚTILES', 'EN LA ESCUELA JUNTAN LÁPICES Y CUADERNOS'], ['🔨', 'ARREGLAR UNA CASA', 'SE ROMPIÓ EL TECHO DE UNA VECINA', 'LOS VECINOS VAN A AYUDAR A ARREGLARLO']];
  M.solidaridad_que = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('s', 'Ayuda', SOLQ.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var s = SOLQ[+(o.s || 0)] || SOLQ[0];
      return [{ vis: '<div class="md-emo">😟</div>' + card('PROBLEMA: ' + s[2], 'mal'), txt: 'EN EL BARRIO HAY UN PROBLEMA: ' + s[2] + '.' },
        { vis: '<div class="md-emo">👩‍👦 👨‍👧 👵</div>', txt: 'LOS VECINOS SE JUNTAN.' },
        { vis: '<div class="md-emo">' + s[0] + '</div>' + card(s[1] + ': ' + s[3]), txt: 'ARMAN ' + (s[1].indexOf('JUNTAR') === 0 || s[1].indexOf('ARREGLAR') === 0 ? 'UNA AYUDA: <b>' + s[1] + '</b>' : 'UN <b>' + s[1] + '</b>') + ': ' + s[3] + '.' },
        { vis: '<div class="md-emo">' + s[0] + ' 💛</div>' + card('🤝 SOLIDARIDAD: AYUDAR SIN ESPERAR NADA A CAMBIO'), txt: 'ESO ES LA <b>SOLIDARIDAD</b>: AYUDAR SIN ESPERAR NADA A CAMBIO.' }]; });
  } };
  M.solidaridad_que_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var s = SOLQ[N.rot(SOLQ.length, u)]; return { cons: 'PISTA: «' + s[3] + '». ¿QUÉ ES?', html: '<div class="md-emo">🤝</div>', ops: mezclar([s].concat(mezclar(SOLQ.filter(function (x) { return x !== s; })).slice(0, 2))).map(function (x) { return x[0] + ' ' + x[1]; }), ok: s[0] + ' ' + s[1], ayuda: 'COMIDA: COMEDOR. ROPA: ROPERO.', bien: '¡SÍ! ' + s[1] + '.' }; });
  } };
  function bolsas(n) { return '<div style="text-align:center;font-size:30px;line-height:1.2">' + new Array(n + 1).join('🛍️') + '</div>'; }
  M.juntos_ayudar = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [{ vis: '<div class="md-emo">🧑</div>' + bolsas(1), txt: 'SI UN VECINO TRAE UNA BOLSA DE COMIDA, AYUDA UN POCO.' },
      { vis: '<div class="md-emo">🧑👩</div>' + bolsas(2), txt: 'SI SON DOS, YA HAY <b>2</b> BOLSAS.' },
      { vis: '<div class="md-emo">🧑👩👵👦👨</div>' + bolsas(5), txt: 'SI SON CINCO, ¡HAY <b>5</b> BOLSAS!' },
      { vis: '<div class="md-emo">👨‍👩‍👧‍👦👨‍👩‍👧‍👦</div>' + bolsas(10), txt: 'Y SI AYUDA TODO EL BARRIO, ¡HAY <b>10</b> O MÁS!' },
      { vis: bolsas(10) + card('🤝 SOLOS SE PUEDE POCO, JUNTOS SE PUEDE MUCHO'), txt: 'SOLOS SE PUEDE POCO. <b>JUNTOS</b>, SE PUEDE MUCHO MÁS.' }]; });
  } };
  var JAX = [['🍲 COCINO PARA EL COMEDOR DEL BARRIO', 0], ['🧥 DONO UN ABRIGO QUE ME QUEDA CHICO', 0], ['✏️ COMPARTO MIS LÁPICES', 0], ['🙈 NO AYUDO AUNQUE PUEDO HACERLO', 1], ['😂 ME RÍO DEL QUE NO TIENE ABRIGO', 1], ['💰 SOLO AYUDO SI ME PAGAN', 1]];
  M.juntos_ayudar_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { return { tit: '¿ES SOLIDARIO O NO?', cajas: ['🤝 SOLIDARIO', '❌ NO SOLIDARIO'], items: mezclar(JAX.slice()).map(function (x, i) { return { v: 'j' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  var PRPA = [['👀', 'VEMOS', 'VEMOS EL <b>PROBLEMA</b>'], ['💡', 'PROPONEMOS', 'PENSAMOS UNA <b>PROPUESTA</b>'], ['🗳️', 'VOTAMOS', 'LA CHARLAMOS CON LOS VECINOS Y LA <b>VOTAMOS</b>'], ['✉️', 'CARTA', 'ESCRIBIMOS UNA <b>CARTA</b> AL MUNICIPIO PARA PEDIRLA']];
  var PRPB = [['🌑', 'LA PLAZA ESTÁ A OSCURAS', '💡', 'PONER LUCES'], ['🕳️', 'LA CALLE TIENE POZOS', '🚧', 'ARREGLAR LA CALLE'], ['⚠️', 'LA ESQUINA ES PELIGROSA', '🚦', 'PONER UN SEMÁFORO'], ['🗑️', 'HAY BASURA EN LA VEREDA', '🗑️', 'PONER CESTOS DE BASURA']];
  M.propuesta_pasos = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('q', 'Problema', PRPB.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var q = PRPB[+(o.q || 0)] || PRPB[0], ex = [q[0] + ' ' + q[1], q[2] + ' ' + q[3], '✋ GANA LA PROPUESTA', '✉️ «PEDIMOS ' + q[3] + '»'];
      return PRPA.map(function (s, k) { return { vis: lineaP(PRPA, k) + card(ex[k]), txt: (k + 1) + '. ' + s[2] + '.' }; }).concat([{ vis: lineaP(PRPA, 3) + card('🏘️ ¡ASÍ MEJORAMOS EL BARRIO!'), txt: 'ASÍ, ENTRE TODOS, <b>MEJORAMOS EL BARRIO</b>.' }]); });
  } };
  var PPX = [[0, 1, 2, 3], [0, 1, 3], [0, 2, 3], [1, 2, 3]];
  M.propuesta_pasos_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    ordenar(el, api, function () { var v = PPX[N.rot(PPX.length, u)]; return { cons: 'ORDENÁ LOS PASOS PARA MEJORAR EL BARRIO.', items: v.map(function (i) { return PRPA[i][0] + ' ' + PRPA[i][2].replace(/<\/?b>/g, ''); }), bien: '¡ASÍ SE HACE UNA PROPUESTA!' }; });
  } };
  M.problema_propuesta = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: dosCol('😟 PROBLEMA', '💡 PROPUESTA', [], []), txt: 'UNA <b>PROPUESTA</b> TIENE QUE SERVIR PARA ARREGLAR EL PROBLEMA.' }];
      PRPB.forEach(function (q, k) { var S2 = PRPB.slice(0, k + 1); P.push({ vis: dosCol('😟 PROBLEMA', '💡 PROPUESTA', S2.map(function (x) { return [x[0], x[1]]; }), S2.map(function (x) { return [x[2], x[3]]; })), txt: q[1] + ': <b>' + q[3] + '</b>.' }); });
      P.push({ vis: '<div class="md-emo">🧒💡</div>' + card('🙋 LOS CHICOS TAMBIÉN PUEDEN PROPONER'), txt: '¡LOS CHICOS TAMBIÉN PUEDEN <b>PROPONER</b> IDEAS!' }); return P; });
  } };
  M.problema_propuesta_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = PRPB[N.rot(PRPB.length, u)], malas = { 0: '🎢 SACAR LOS JUEGOS', 1: '🎨 PINTAR LAS CASAS', 2: '🎵 PONER MÚSICA', 3: '🌳 PLANTAR UN ÁRBOL' }; return { cons: 'PROBLEMA: «' + q[1] + '». ¿QUÉ PROPUESTA SIRVE?', html: '<div class="md-emo">' + q[0] + '</div>', ops: mezclar([q[2] + ' ' + q[3], malas[PRPB.indexOf(q)]]), ok: q[2] + ' ' + q[3], ayuda: 'LA PROPUESTA TIENE QUE ARREGLAR ESE PROBLEMA.', bien: '¡SÍ! ' + q[3] + '.' }; });
  } };

  // ================= SOCIALES 2.º · misión 10: cómo conocemos el pasado =================
  var PREGT = [['📍', '¿DÓNDE?', 'UN LUGAR', '¿DÓNDE VIVÍAS DE CHICO?', 'EN UNA CASA CON PATIO, CERCA DE LA ESTACIÓN.'], ['⏰', '¿CUÁNDO?', 'UN MOMENTO', '¿CUÁNDO EMPEZASTE LA ESCUELA?', 'CUANDO TENÍA SEIS AÑOS.'], ['🧑', '¿QUIÉN?', 'UNA PERSONA', '¿QUIÉN ERA TU MEJOR AMIGO?', 'MI VECINO PEDRO.'], ['🛠️', '¿CÓMO?', 'LA MANERA', '¿CÓMO IBAS A LA ESCUELA?', 'CAMINANDO, POR UNA CALLE DE TIERRA.'], ['🎁', '¿QUÉ?', 'UNA COSA', '¿QUÉ JUGUETE TENÍAS?', 'UN TROMPO DE MADERA.']];
  M.preguntas_test = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('q', 'Palabra', PREGT.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var q = PREGT[+(o.q || 0)] || PREGT[0];
      return [{ vis: '<div class="md-emo">' + q[0] + '</div><p class="md-big">' + q[1] + '</p>', txt: 'LA PALABRA <b>' + q[1] + '</b> SIRVE PARA EMPEZAR UNA PREGUNTA.' },
        { vis: '<div class="md-emo">' + q[0] + '</div>' + card(q[1] + ' PREGUNTA POR ' + q[2]), txt: 'PREGUNTA POR <b>' + q[2] + '</b>.' },
        { vis: '<div class="md-emo">👧🎤</div>' + card('LOLA: ' + q[3]), txt: 'LOLA LE PREGUNTA AL ABUELO: <b>' + q[3] + '</b>' },
        { vis: '<div class="md-emo">👴💬</div>' + card('ABUELO: ' + q[4]), txt: 'EL ABUELO RESPONDE: ' + q[4] + ' ¡ESO ES SU <b>TESTIMONIO</b>!' }]; });
  } };
  M.preguntas_test_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = PREGT[N.rot(PREGT.length, u)]; return { cons: 'LOLA QUIERE SABER ' + q[2] + '. ¿CON QUÉ PALABRA EMPIEZA SU PREGUNTA?', html: '<div class="md-emo">👧🎤</div>', ops: mezclar([q].concat(mezclar(PREGT.filter(function (x) { return x !== q; })).slice(0, 2))).map(function (x) { return x[1]; }), ok: q[1], ayuda: 'DÓNDE: LUGAR. CUÁNDO: MOMENTO. QUIÉN: PERSONA. CÓMO: MANERA. QUÉ: COSA.', bien: '¡SÍ! POR EJEMPLO: ' + q[3] }; });
  } };
  var ENTA = [['📝', 'PREPARA', 'LOLA <b>PREPARA</b> SUS PREGUNTAS'], ['🎤', 'PREGUNTA', 'LE <b>PREGUNTA</b> AL ABUELO'], ['👂', 'ESCUCHA', '<b>ESCUCHA</b> CON ATENCIÓN, SIN INTERRUMPIR'], ['✍️', 'ANOTA', '<b>ANOTA</b> LO QUE LE CUENTA'], ['📰', 'CUENTA', 'Y DESPUÉS LO <b>CUENTA</b> EN EL GRADO']];
  M.entrevista_abuelo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">👧🎤👴</div>' + card('ENTREVISTA: PREGUNTAR Y ESCUCHAR'), txt: 'LOLA VA A HACER UNA <b>ENTREVISTA</b> PARA CONOCER EL PASADO.' }];
      ENTA.forEach(function (q, k) { P.push({ vis: lineaP(ENTA, k), txt: (k + 1) + '. ' + q[2] + '.' }); }); return P; });
  } };
  var EAX = [[0, 1, 2, 3], [1, 2, 3, 4], [0, 1, 3, 4], [0, 2, 3, 4]];
  M.entrevista_abuelo_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    ordenar(el, api, function () { var v = EAX[N.rot(EAX.length, u)]; return { cons: 'ORDENÁ LOS PASOS DE LA ENTREVISTA.', items: v.map(function (i) { return ENTA[i][0] + ' ' + ENTA[i][2].replace(/<\/?b>/g, ''); }), bien: '¡ASÍ SE HACE UNA ENTREVISTA!' }; });
  } };
  function fotoD(vieja, hasta) { var c = vieja ? ['#9E9E9E', '#BDBDBD', '#757575', '#E0E0E0'] : ['#64B5F6', '#81C784', '#546E7A', '#FFFFFF']; hasta = hasta === undefined ? 9 : hasta;
    var s = '<svg viewBox="0 0 300 200" class="md-svg" style="max-width:300px"><rect x="4" y="4" width="292" height="192" rx="6" fill="' + (vieja ? '#EFEBE9' : '#fff') + '" stroke="#8D6E63" stroke-width="6"/><rect x="14" y="14" width="272" height="110" fill="' + c[0] + '"/>';
    s += '<rect x="14" y="124" width="272" height="62" fill="' + (vieja ? '#A1887F' : '#78909C') + '"/>';
    if (vieja) { if (hasta >= 1) s += '<text x="30" y="170" font-size="12" fill="#5D4037">TIERRA</text>'; if (hasta >= 2) s += '<g style="filter:grayscale(1)"><text x="150" y="160" font-size="44">🐴</text><text x="200" y="160" font-size="40">🛞</text></g>'; if (hasta >= 3) s += '<g style="filter:grayscale(1)"><text x="60" y="140" font-size="44">🧍</text><text x="66" y="96" font-size="24">🎩</text></g>'; }
    else { s += '<rect x="14" y="150" width="272" height="6" fill="#fff"/><text x="40" y="150" font-size="40">🚗</text><text x="200" y="140" font-size="42">🧍</text><text x="236" y="120" font-size="22">📱</text>'; }
    return s + '</svg>'; }
  M.fuente_foto = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [{ vis: '<div style="text-align:center">' + fotoD(true, 0) + '</div>', txt: 'EL ABUELO LE MUESTRA A LOLA UNA <b>FOTO ANTIGUA</b>. ES EN <b>BLANCO Y NEGRO</b>.' },
      { vis: '<div style="text-align:center">' + fotoD(true, 1) + '</div>', txt: 'PISTA 1: LA CALLE ES DE <b>TIERRA</b>.' },
      { vis: '<div style="text-align:center">' + fotoD(true, 2) + '</div>', txt: 'PISTA 2: PASA UN <b>CARRO CON CABALLO</b>.' },
      { vis: '<div style="text-align:center">' + fotoD(true, 3) + '</div>', txt: 'PISTA 3: UN SEÑOR USA <b>SOMBRERO</b>.' },
      { vis: '<div style="text-align:center">' + fotoD(true, 3) + '</div>' + card('🔎 FUENTE: ALGO QUE NOS DA PISTAS DEL PASADO'), txt: 'LA FOTO ES UNA <b>FUENTE</b>: NOS DA PISTAS DE CÓMO ERA EL BARRIO ANTES.' }]; });
  } };
  M.fuente_foto_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var v = N.rot(2, u) === 0; return { cons: 'MIRÁ LA FOTO. ¿ES VIEJA O NUEVA?', html: '<div style="text-align:center">' + fotoD(v) + '</div>', ops: ['📜 VIEJA', '✨ NUEVA'], ok: v ? '📜 VIEJA' : '✨ NUEVA', ayuda: 'BLANCO Y NEGRO, CARRO Y TIERRA: VIEJA. COLORES, AUTOS Y CELULARES: NUEVA.', bien: v ? '¡SÍ! ES VIEJA: TIENE PISTAS DE ANTES.' : '¡SÍ! ES NUEVA: HAY AUTOS Y CELULARES.' }; });
  } };
  var FOTP = [['🛤️', 'LA CALLE ES DE TIERRA', 'TODAVÍA NO HABÍA ASFALTO'], ['🐴', 'HAY UN CARRO CON CABALLO', 'ASÍ SE VIAJABA Y SE LLEVABAN COSAS'], ['🎩', 'LOS SEÑORES USAN SOMBRERO', 'ESA ERA LA ROPA DE LA ÉPOCA'], ['⚫', 'ES EN BLANCO Y NEGRO', 'ES UNA FOTO DE HACE MUCHO']];
  M.foto_pistas = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: dosCol('🔎 LO QUE VEO', '💭 LO QUE NOS DICE', [], []), txt: 'CADA PISTA DE LA FOTO NOS <b>DICE ALGO</b> DEL PASADO.' }];
      FOTP.forEach(function (q, k) { var S2 = FOTP.slice(0, k + 1); P.push({ vis: dosCol('🔎 LO QUE VEO', '💭 LO QUE NOS DICE', S2.map(function (x) { return [x[0], x[1]]; }), S2.map(function (x) { return ['💡', x[2]]; })), txt: 'VEO QUE ' + q[1] + ': ' + q[2] + '.' }); }); return P; });
  } };
  M.foto_pistas_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = FOTP[N.rot(FOTP.length, u)]; return { cons: 'EN LA FOTO VIEJA: «' + q[1] + '». ¿QUÉ NOS DICE?', html: '<div class="md-emo">' + q[0] + '</div>', ops: mezclar([q].concat(mezclar(FOTP.filter(function (x) { return x !== q; })).slice(0, 2))).map(function (x) { return x[2]; }), ok: q[2], ayuda: 'PENSÁ QUÉ CAMBIÓ DESDE ESA ÉPOCA.', bien: '¡SÍ! ' + q[2] + '.' }; });
  } };
  var OBJA = [['🔥', 'PLANCHA DE HIERRO', 'SE CALENTABA CON BRASAS', 'PLANCHA ELÉCTRICA', 'SE CALENTABA CON BRASAS PARA PLANCHAR LA ROPA.'], ['☎️', 'TELÉFONO DE DISCO', 'SE GIRABA UN DISCO CON EL DEDO PARA LLAMAR', 'CELULAR', 'SE GIRABA UN DISCO CON EL DEDO PARA LLAMAR.'], ['⌨️', 'MÁQUINA DE ESCRIBIR', 'SE APRETABAN TECLAS Y LAS LETRAS SALÍAN EN EL PAPEL', 'COMPUTADORA', 'SE APRETABAN TECLAS Y LAS LETRAS SALÍAN DIRECTO EN EL PAPEL.'], ['📻', 'RADIO', 'LA FAMILIA SE JUNTABA A ESCUCHAR NOTICIAS Y CUENTOS', 'TELE Y CELULAR', 'LA FAMILIA SE JUNTABA A ESCUCHAR NOTICIAS, PORQUE NO HABÍA TELE.']];
  M.objeto_antiguo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('o', 'Objeto', OBJA.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var q = OBJA[+(o.o || 0)] || OBJA[0];
      return [{ vis: '<div class="md-emo">🧳</div>', txt: 'LA ABUELA SACA UN OBJETO DEL BAÚL.' },
        { vis: '<div class="md-emo" style="filter:sepia(.6)">' + q[0] + '</div><p class="md-big">' + q[1] + '</p>', txt: 'ES ' + (/A$/.test(q[1].split(' ')[0]) ? 'UNA' : 'UN') + ' <b>' + q[1] + '</b>.' },
        { vis: '<div class="md-emo" style="filter:sepia(.6)">' + q[0] + '</div>' + card('¿CÓMO SE USABA? ' + q[2]), txt: '¿CÓMO SE USABA? ' + q[2] + '.' },
        { vis: '<div class="md-emo">' + q[0] + ' ➜ ' + ['🔌', '📱', '💻', '📺'][OBJA.indexOf(q)] + '</div>' + card('HOY USAMOS: ' + q[3]), txt: 'HOY USAMOS <b>' + q[3] + '</b>. ¡EL OBJETO NOS CUENTA CÓMO SE VIVÍA ANTES!' }]; });
  } };
  M.objeto_antiguo_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = OBJA[N.rot(OBJA.length, u)]; return { cons: 'PISTA: «' + q[4] + '» ¿QUÉ OBJETO ES?', html: '<div class="md-emo">🧳</div>', ops: mezclar([q].concat(mezclar(OBJA.filter(function (x) { return x !== q; })).slice(0, 2))).map(function (x) { return x[0] + ' ' + x[1]; }), ok: q[0] + ' ' + q[1], ayuda: 'PENSÁ PARA QUÉ SERVÍA CADA OBJETO.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };
  var MUSC = [['🚪', 'ENTRAMOS', 'ENTRAMOS AL <b>MUSEO</b> EN SILENCIO'], ['👀', 'MIRAMOS', '<b>MIRAMOS</b> LOS OBJETOS CON ATENCIÓN'], ['🏷️', 'LEEMOS', '<b>LEEMOS</b> EL CARTELITO QUE DICE QUÉ ES'], ['❓', 'PREGUNTAMOS', '<b>PREGUNTAMOS</b> A LA GUÍA LO QUE NO SABEMOS'], ['🚫✋', 'NO TOCAMOS', '<b>NO TOCAMOS</b>: ASÍ LOS OBJETOS DURAN MUCHO']];
  M.museo_cuidar = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🏛️</div>' + card('MUSEO: DONDE SE GUARDAN Y SE MUESTRAN OBJETOS'), txt: 'EL GRADO DE LOLA VISITA EL <b>MUSEO</b> DEL BARRIO.' }];
      MUSC.forEach(function (q, k) { P.push({ vis: fila(MUSC.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: q[2] + '.' }); }); return P; });
  } };
  var MCX = [['👀 MIRO CON ATENCIÓN', 0], ['🏷️ LEO EL CARTELITO', 0], ['❓ LE PREGUNTO A LA GUÍA', 0], ['✋ TOCO TODOS LOS OBJETOS', 1], ['🏃 CORRO ENTRE LAS VITRINAS', 1], ['📢 GRITO FUERTE', 1]];
  M.museo_cuidar_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { return { tit: 'EN EL MUSEO, ¿SE HACE O NO SE HACE?', cajas: ['✅ SE HACE', '❌ NO SE HACE'], items: mezclar(MCX.slice()).map(function (x, i) { return { v: 'm' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  var LEPO = [['ESCRIBIR', [['✒️', 'PLUMA Y TINTA'], ['🖊️', 'LAPICERA'], ['💻', 'COMPUTADORA']]], ['COMUNICARSE', [['✉️', 'CARTA'], ['☎️', 'TELÉFONO FIJO'], ['📱', 'CELULAR']]], ['ESCUCHAR MÚSICA', [['📻', 'RADIO'], ['💿', 'DISCO'], ['🎧', 'CELULAR CON AURICULARES']]]];
  var EPOC = ['ABUELOS', 'PAPÁS', 'HOY'];
  M.linea_epocas = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('t', 'Para', LEPO.map(function (x, i) { return [i, x[0]]; }), 0), function (o) { var t = LEPO[+(o.t || 0)] || LEPO[0], L = t[1].map(function (x, i) { return [x[0], EPOC[i]]; });
      var P = t[1].map(function (x, k) { return { vis: lineaP(L, k) + card(EPOC[k] + ': ' + x[1]), txt: (k === 2 ? '¡' : '') + (k === 0 ? 'CUANDO LOS ABUELOS ERAN CHICOS' : k === 1 ? 'CUANDO LOS PAPÁS ERAN CHICOS' : 'HOY') + ', PARA ' + t[0] + ' SE USABA' + (k === 2 ? '' : '') + ': <b>' + x[1] + '</b>' + (k === 2 ? '!' : '.') }; });
      P[2].txt = '¡HOY, PARA ' + t[0] + ', USAMOS: <b>' + t[1][2][1] + '</b>!';
      P.push({ vis: lineaP(L, 2) + card('⏳ ASÍ CAMBIARON LAS COSAS CON EL TIEMPO'), txt: 'UNA <b>LÍNEA DE TIEMPO</b> MUESTRA CÓMO CAMBIARON LAS COSAS.' }); return P; });
  } };
  M.linea_epocas_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    ordenar(el, api, function () { var t = LEPO[N.rot(LEPO.length, u)]; return { cons: 'ORDENÁ DEL MÁS VIEJO AL MÁS NUEVO: PARA ' + t[0] + '.', items: t[1].map(function (x) { return x[0] + ' ' + x[1]; }), bien: '¡DE LOS ABUELOS A HOY!' }; });
  } };
  var AHES = [['✒️', 'PLUMA Y TINTA', '💻', 'COMPUTADORA'], ['✉️', 'CARTAS', '📱', 'MENSAJES'], ['⚫', 'PIZARRÓN CON TIZA', '⬜', 'PIZARRÓN BLANCO']];
  var IGES = [['🥼', 'GUARDAPOLVO'], ['⚽', 'RECREO'], ['📚', 'APRENDER']];
  M.antes_hoy_esc = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: dosCol('⏳ ESCUELA DE ANTES', '📅 ESCUELA DE HOY', [], []), txt: '<b>COMPARAMOS</b> LA ESCUELA DEL ABUELO CON LA DE HOY.' }];
      AHES.forEach(function (q, k) { var S2 = AHES.slice(0, k + 1); P.push({ vis: dosCol('⏳ ESCUELA DE ANTES', '📅 ESCUELA DE HOY', S2.map(function (x) { return [x[0], x[1]]; }), S2.map(function (x) { return [x[2], x[3]]; })), txt: 'ANTES: <b>' + q[1] + '</b>. HOY: <b>' + q[3] + '</b>. ¡CAMBIÓ!' }); });
      P.push({ vis: fila(IGES.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('🔁 EN LAS DOS: SIGUE IGUAL'), txt: 'PERO EL <b>GUARDAPOLVO</b>, EL <b>RECREO</b> Y LAS GANAS DE APRENDER <b>SIGUEN IGUAL</b>.' }); return P; });
  } };
  var AHX = [['✒️ ESCRIBIR CON PLUMA Y TINTA', '⏳ ANTES'], ['✉️ MANDAR CARTAS EN PAPEL', '⏳ ANTES'], ['💻 USAR LA COMPUTADORA', '📅 HOY'], ['📱 MANDAR UN MENSAJE', '📅 HOY'], ['⚽ JUGAR EN EL RECREO', '🔁 EN LAS DOS'], ['🥼 USAR GUARDAPOLVO', '🔁 EN LAS DOS']];
  M.antes_hoy_esc_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = AHX[N.rot(AHX.length, u)]; return { cons: 'EN LA ESCUELA: «' + q[0] + '». ¿ES DE ANTES, DE HOY O DE LAS DOS?', html: '<div class="md-emo">🏫</div>', ops: ['⏳ ANTES', '📅 HOY', '🔁 EN LAS DOS'], ok: q[1], ayuda: 'ALGUNAS COSAS CAMBIARON Y OTRAS SIGUEN IGUAL.', bien: '¡SÍ! ' + q[1].replace(/^\S+ /, '') + '.' }; });
  } };

  // ================= NATURALES 2.º · misión 8: estaciones y orientación =================
  var LUPX = [['LA LUNA TIENE LUZ PROPIA, COMO UNA LAMPARITA.', 0], ['EL SOL ILUMINA A LA LUNA Y POR ESO LA VEMOS.', 1], ['LA LUNA BRILLA SOLA, SIN AYUDA DEL SOL.', 0], ['LA LUNA ES COMO UNA PELOTA QUE ILUMINA UNA LINTERNA.', 1], ['A VECES LA LUNA TAMBIÉN SE VE DE DÍA.', 1]];
  M.luna_propia_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = LUPX[N.rot(LUPX.length, u)]; return { cons: 'TOMI DICE: «' + q[0] + '» ¿TIENE RAZÓN?', html: '<div class="md-emo">☀️ ➜ 🌕</div>', ops: ['✅ SÍ', '❌ NO'], ok: q[1] ? '✅ SÍ' : '❌ NO', ayuda: 'LA LUNA NO TIENE LUZ PROPIA: LA ILUMINA EL SOL.', bien: q[1] ? '¡SÍ! TIENE RAZÓN.' : '¡BIEN! LA LUNA NO TIENE LUZ PROPIA.' }; });
  } };
  var ESTC = [['☀️', 'VERANO', 'HACE MUCHO CALOR Y LOS DÍAS SON LARGOS', '🌳', 'LOS ÁRBOLES ESTÁN VERDES Y LLENOS DE HOJAS', '🩳', 'ROPA LIVIANA: SHORT Y REMERA', 'HACE MUCHO CALOR Y VAMOS A LA PILETA.'], ['🍂', 'OTOÑO', 'EMPIEZA A HACER FRESCO', '🍁', 'LAS HOJAS SE PONEN AMARILLAS Y SE CAEN', '🧥', 'UN BUZO O UNA CAMPERA LIVIANA', 'LAS HOJAS AMARILLAS SE CAEN DE LOS ÁRBOLES.'], ['❄️', 'INVIERNO', 'HACE MUCHO FRÍO Y LOS DÍAS SON CORTOS', '🪵', 'MUCHOS ÁRBOLES QUEDAN SIN HOJAS', '🧣', 'CAMPERA, GORRO Y BUFANDA', 'HACE MUCHO FRÍO Y USAMOS BUFANDA.'], ['🌸', 'PRIMAVERA', 'EMPIEZA EL CALORCITO', '🌷', 'FLORECEN LAS PLANTAS', '👕', 'REMERA Y, A LA NOCHE, UN BUZO', 'FLORECEN LOS ÁRBOLES Y EMPIEZA EL CALORCITO.']];
  M.estaciones_4 = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('e', 'Estación', ESTC.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var e = ESTC[+(o.e || 0)] || ESTC[0];
      return [{ vis: '<div class="md-emo">' + e[0] + '</div><p class="md-big">' + e[1] + '</p>', txt: 'EL AÑO TIENE CUATRO <b>ESTACIONES</b>. ESTA ES ' + (e[1] === 'PRIMAVERA' ? 'LA' : 'EL') + ' <b>' + e[1] + '</b>.' },
        { vis: '<div class="md-emo">' + e[0] + '🌡️</div>' + card(e[2]), txt: 'EL TIEMPO: ' + e[2] + '.' },
        { vis: '<div class="md-emo">' + e[3] + '</div>' + card(e[4]), txt: 'LAS PLANTAS: ' + e[4] + '.' },
        { vis: '<div class="md-emo">' + e[5] + '</div>' + card('NOS PONEMOS: ' + e[6]), txt: 'NOS VESTIMOS CON <b>' + e[6] + '</b>.' }]; });
  } };
  M.estaciones_4_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var e = ESTC[N.rot(ESTC.length, u)]; return { cons: 'PISTA: «' + e[7] + '» ¿QUÉ ESTACIÓN ES?', html: '<div class="md-emo">🗓️</div>', ops: ESTC.map(function (x) { return x[0] + ' ' + x[1]; }), ok: e[0] + ' ' + e[1], ayuda: 'CALOR: VERANO. HOJAS QUE CAEN: OTOÑO. FRÍO: INVIERNO. FLORES: PRIMAVERA.', bien: '¡SÍ! ' + e[1] + '.' }; });
  } };
  function ruedaEst(k) { var P = [[150, 40], [260, 120], [150, 200], [40, 120]], s = '<svg viewBox="0 0 300 240" class="md-svg" style="max-width:320px"><circle cx="150" cy="120" r="80" fill="none" stroke="#B0BEC5" stroke-width="4" stroke-dasharray="8 6"/>';
    ESTC.forEach(function (e, j) { var on = j <= k; s += '<circle cx="' + P[j][0] + '" cy="' + P[j][1] + '" r="34" fill="' + (j === k ? '#FFE082' : on ? '#fff' : '#ECEFF1') + '" stroke="#90A4AE" stroke-width="3"/>' + (on ? '<text x="' + P[j][0] + '" y="' + (P[j][1] + 6) + '" font-size="26" text-anchor="middle">' + e[0] + '</text><text x="' + P[j][0] + '" y="' + (P[j][1] + 50) + '" font-size="12" font-weight="900" text-anchor="middle">' + e[1] + '</text>' : '<text x="' + P[j][0] + '" y="' + (P[j][1] + 8) + '" font-size="22" text-anchor="middle">?</text>'); });
    return s + '<text x="150" y="128" font-size="26" text-anchor="middle">🔁</text></svg>'; }
  M.ciclo_estaciones = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = ESTC.map(function (e, k) { return { vis: '<div style="text-align:center">' + ruedaEst(k) + '</div>', txt: (k === 0 ? 'PRIMERO, EL ' : k === 3 ? 'Y DESPUÉS, LA ' : 'DESPUÉS, EL ') + '<b>' + e[1] + '</b>.' }; });
      P.push({ vis: '<div style="text-align:center">' + ruedaEst(3) + '</div>' + card('🔁 DESPUÉS DE LA PRIMAVERA VUELVE EL VERANO'), txt: 'DESPUÉS DE LA PRIMAVERA <b>VUELVE EL VERANO</b>: LAS ESTACIONES SE REPITEN TODOS LOS AÑOS.' }); return P; });
  } };
  M.ciclo_estaciones_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(4, u), sig = ESTC[(k + 1) % 4]; return { cons: 'AHORA ES ' + (ESTC[k][1] === 'PRIMAVERA' ? 'PRIMAVERA' : ESTC[k][1]) + '. ¿QUÉ ESTACIÓN VIENE DESPUÉS?', html: '<div style="text-align:center">' + ruedaEst(3) + '</div>', ops: ESTC.filter(function (x, j) { return j !== k; }).map(function (x) { return x[0] + ' ' + x[1]; }), ok: sig[0] + ' ' + sig[1], ayuda: 'SEGUÍ LA RUEDA: VERANO, OTOÑO, INVIERNO, PRIMAVERA.', bien: '¡SÍ! ' + sig[1] + '.' }; });
  } };
  function rosaD(k, flecha) { var L = [['N', 150, 30], ['E', 270, 128], ['S', 150, 228], ['O', 30, 128]], s = '<svg viewBox="0 0 300 250" class="md-svg" style="max-width:300px"><circle cx="150" cy="125" r="70" fill="#E3F2FD" stroke="#90A4AE" stroke-width="3"/><polygon points="150,60 162,125 150,190 138,125" fill="#B0BEC5"/><polygon points="85,125 150,113 215,125 150,137" fill="#CFD8DC"/>';
    L.forEach(function (q, j) { if (j < k) s += '<text x="' + q[1] + '" y="' + q[2] + '" font-size="28" font-weight="900" text-anchor="middle" fill="' + (flecha === j ? '#E65100' : '#1E3A5F') + '">' + q[0] + '</text>'; });
    if (k >= 5) s += '<text x="268" y="96" font-size="24" text-anchor="middle">🌅</text>'; if (k >= 6) s += '<text x="32" y="96" font-size="24" text-anchor="middle">🌇</text>';
    if (flecha !== undefined && flecha >= 0) { var a = [[150, 120, 150, 70], [155, 125, 205, 125], [150, 130, 150, 180], [145, 125, 95, 125]][flecha]; s += '<line x1="' + a[0] + '" y1="' + a[1] + '" x2="' + a[2] + '" y2="' + a[3] + '" stroke="#E65100" stroke-width="8" stroke-linecap="round"/><circle cx="' + a[2] + '" cy="' + a[3] + '" r="9" fill="#E65100"/>'; }
    return s + '</svg>'; }
  var CARD4 = [['NORTE', 'N'], ['ESTE', 'E'], ['SUR', 'S'], ['OESTE', 'O']];
  M.puntos_card = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div style="text-align:center">' + rosaD(0) + '</div>' + card('PUNTOS CARDINALES: SIRVEN PARA UBICARNOS'), txt: 'LOS <b>PUNTOS CARDINALES</b> SON CUATRO Y SIRVEN PARA UBICARNOS.' }];
      CARD4.forEach(function (q, k) { P.push({ vis: '<div style="text-align:center">' + rosaD(k + 1, k) + '</div>', txt: (k + 1) + '. <b>' + q[0] + '</b> (' + q[1] + ').' }); });
      P.push({ vis: '<div style="text-align:center">' + rosaD(5) + '</div>', txt: 'POR EL <b>ESTE</b> SALE EL SOL A LA MAÑANA 🌅.' });
      P.push({ vis: '<div style="text-align:center">' + rosaD(6) + '</div>', txt: 'Y POR EL <b>OESTE</b> SE ESCONDE A LA TARDE 🌇.' }); return P; });
  } };
  M.puntos_card_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(6, u); if (k < 4) return { cons: '¿QUÉ PUNTO CARDINAL MARCA LA FLECHA?', html: '<div style="text-align:center">' + rosaD(0, k) + '</div>', ops: CARD4.map(function (x) { return x[0]; }), ok: CARD4[k][0], ayuda: 'ARRIBA NORTE, ABAJO SUR, A LA DERECHA ESTE Y A LA IZQUIERDA OESTE.', bien: '¡SÍ! ' + CARD4[k][0] + '.' };
      var sale = k === 4; return { cons: sale ? '¿POR QUÉ PUNTO CARDINAL SALE EL SOL?' : '¿POR QUÉ PUNTO CARDINAL SE ESCONDE EL SOL?', html: '<div class="md-emo">' + (sale ? '🌅' : '🌇') + '</div>', ops: CARD4.map(function (x) { return x[0]; }), ok: sale ? 'ESTE' : 'OESTE', ayuda: 'EL SOL SALE POR EL ESTE Y SE ESCONDE POR EL OESTE.', bien: '¡SÍ! ' + (sale ? 'ESTE' : 'OESTE') + '.' }; });
  } };
  function brujD(giro) { var s = '<svg viewBox="0 0 220 220" class="md-svg" style="max-width:220px"><circle cx="110" cy="110" r="96" fill="#5D4037"/><circle cx="110" cy="110" r="84" fill="#FFF8E1"/>';
    s += '<g transform="rotate(' + giro + ' 110 110)">' + [['N', 110, 44], ['E', 178, 118], ['S', 110, 190], ['O', 42, 118]].map(function (q) { return '<text x="' + q[1] + '" y="' + q[2] + '" font-size="22" font-weight="900" text-anchor="middle" fill="#1E3A5F">' + q[0] + '</text>'; }).join('') + '</g>';
    return s + '<polygon points="110,50 120,110 100,110" fill="#E53935"/><polygon points="110,170 120,110 100,110" fill="#90A4AE"/><circle cx="110" cy="110" r="8" fill="#37474F"/></svg>'; }
  M.brujula_n = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [{ vis: '<div style="text-align:center">' + brujD(0) + '</div>', txt: 'ESTA ES UNA <b>BRÚJULA</b>: SIRVE PARA UBICARNOS.' },
      { vis: '<div style="text-align:center">' + brujD(0) + '</div>' + card('🔴 LA AGUJA ROJA APUNTA AL NORTE'), txt: 'TIENE UNA <b>AGUJA</b>. LA PUNTA ROJA <b>SIEMPRE</b> APUNTA AL NORTE.' },
      { vis: '<div style="text-align:center">' + brujD(0) + '</div>' + card('🔄 SI DOY VUELTA LA BRÚJULA…'), txt: 'SI DOY VUELTA LA BRÚJULA…' },
      { vis: '<div style="text-align:center">' + brujD(0) + '</div>' + card('🔴 ¡LA AGUJA SIGUE APUNTANDO AL NORTE!'), txt: '…¡LA AGUJA SIGUE APUNTANDO AL <b>NORTE</b>! ASÍ SABEMOS DÓNDE ESTÁ CADA PUNTO.' },
      { vis: '<div class="md-emo">🧭🥾⛺</div>' + card('LA USAN LOS EXPLORADORES Y LOS MARINEROS'), txt: 'LA USAN LOS <b>EXPLORADORES</b> Y LOS MARINEROS PARA NO PERDERSE.' }]; });
  } };
  var BRX = [['LA AGUJA ROJA APUNTA AL NORTE. ¿QUÉ PUNTO ESTÁ DEL LADO CONTRARIO?', 'SUR'], ['¿ADÓNDE APUNTA SIEMPRE LA AGUJA ROJA DE LA BRÚJULA?', 'NORTE'], ['MIRÁS AL NORTE. EL SOL SALE A TU DERECHA. ¿QUÉ PUNTO ES?', 'ESTE'], ['MIRÁS AL NORTE. A TU IZQUIERDA SE ESCONDE EL SOL. ¿QUÉ PUNTO ES?', 'OESTE']];
  M.brujula_n_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = BRX[N.rot(BRX.length, u)]; return { cons: q[0], html: '<div style="text-align:center">' + brujD(0) + '</div>', ops: CARD4.map(function (x) { return x[0]; }), ok: q[1], ayuda: 'LA AGUJA ROJA MARCA EL NORTE. ENFRENTE ESTÁ EL SUR.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };
  var SOLC = [['MAÑANA', 50, 150, 'BAJO, DEL LADO DEL <b>ESTE</b>', '🌅'], ['MEDIODÍA', 170, 45, '<b>ALTO</b> EN EL CIELO', '☀️'], ['TARDE', 290, 150, 'BAJO, DEL LADO DEL <b>OESTE</b>', '🌇']];
  function cieloD(k) { var s = '<svg viewBox="0 0 340 210" class="md-svg" style="max-width:340px"><rect width="340" height="175" fill="#BBDEFB"/><rect y="175" width="340" height="35" fill="#A5D6A7"/><path d="M50,150 Q170,-40 290,150" fill="none" stroke="#FFB300" stroke-width="3" stroke-dasharray="8 6"/><text x="20" y="200" font-size="15" font-weight="900" fill="#1E3A5F">ESTE</text><text x="270" y="200" font-size="15" font-weight="900" fill="#1E3A5F">OESTE</text>';
    SOLC.forEach(function (q, j) { if (j <= k) s += '<circle cx="' + q[1] + '" cy="' + q[2] + '" r="' + (j === k ? 22 : 14) + '" fill="#FDD835" opacity="' + (j === k ? 1 : .45) + '"/><text x="' + q[1] + '" y="' + (q[2] + (j === 1 ? 40 : -28)) + '" font-size="12" font-weight="900" text-anchor="middle">' + q[0] + '</text>'; });
    return s + '</svg>'; }
  M.sol_camino = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = SOLC.map(function (q, k) { return { vis: '<div style="text-align:center">' + cieloD(k) + '</div>', txt: 'A LA ' + (k === 1 ? '' : '') + '<b>' + q[0] + '</b>, EL SOL ESTÁ ' + q[3] + '.' }; });
      P[1].txt = 'AL <b>MEDIODÍA</b>, EL SOL ESTÁ ' + SOLC[1][3] + '.';
      P.push({ vis: '<div style="text-align:center">' + cieloD(2) + '</div>' + card('🌍 EL SOL PARECE MOVERSE DEL ESTE AL OESTE'), txt: 'DURANTE EL DÍA, EL SOL <b>PARECE MOVERSE</b> DEL ESTE AL OESTE.' }); return P; });
  } };
  var SCX = [['SON LAS 8 DE LA MAÑANA. ¿DÓNDE ESTÁ EL SOL?', 0], ['ES EL MEDIODÍA. ¿DÓNDE ESTÁ EL SOL?', 1], ['SON LAS 7 DE LA TARDE. ¿DÓNDE ESTÁ EL SOL?', 2]];
  M.sol_camino_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, OPS = ['🌅 BAJO, AL ESTE', '☀️ ALTO EN EL CIELO', '🌇 BAJO, AL OESTE'];
    elegir(el, api, function () { var q = SCX[N.rot(SCX.length, u)]; return { cons: q[0], html: '<div class="md-emo">🕗</div>', ops: OPS.slice(), ok: OPS[q[1]], ayuda: 'MAÑANA: ESTE. MEDIODÍA: ARRIBA. TARDE: OESTE.', bien: '¡SÍ! ' + OPS[q[1]].replace(/^\S+ /, '') + '.' }; });
  } };
  var BRAZ = [['👉', 'DERECHA', 'ESTE', 'BRAZO DERECHO HACIA DONDE <b>SALE EL SOL</b>: ESE ES EL <b>ESTE</b>'], ['👈', 'IZQUIERDA', 'OESTE', 'A TU <b>IZQUIERDA</b> QUEDA EL <b>OESTE</b>'], ['⬆️', 'ADELANTE', 'NORTE', '<b>ADELANTE</b> TENÉS EL <b>NORTE</b>'], ['⬇️', 'ATRÁS', 'SUR', '<b>ATRÁS</b> TENÉS EL <b>SUR</b>']];
  function brazoD(k) { var s = '<svg viewBox="0 0 300 250" class="md-svg" style="max-width:300px"><text x="150" y="150" font-size="80" text-anchor="middle">🧍</text>';
    var pos = [[250, 125], [50, 125], [150, 40], [150, 235]];
    BRAZ.forEach(function (q, j) { if (j < k) s += '<text x="' + pos[j][0] + '" y="' + pos[j][1] + '" font-size="18" font-weight="900" text-anchor="middle" fill="' + (j === k - 1 ? '#E65100' : '#1E3A5F') + '">' + q[0] + ' ' + q[2] + '</text>'; });
    if (k >= 1) s += '<text x="262" y="95" font-size="24" text-anchor="middle">🌅</text>';
    return s + '</svg>'; }
  M.truco_brazo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div style="text-align:center">' + brazoD(0) + '</div>', txt: 'TU CUERPO PUEDE SER UNA <b>BRÚJULA</b>. ¡PROBEMOS EL TRUCO DEL BRAZO!' }];
      BRAZ.forEach(function (q, k) { P.push({ vis: '<div style="text-align:center">' + brazoD(k + 1) + '</div>', txt: (k + 1) + '. ' + q[3] + '.' }); });
      P.push({ vis: '<div style="text-align:center">' + brazoD(4) + '</div>' + card('🧭 MI CUERPO, MI BRÚJULA'), txt: '¡LISTO! YA SABÉS DÓNDE ESTÁ CADA PUNTO CARDINAL.' }); return P; });
  } };
  M.truco_brazo_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = BRAZ[1 + N.rot(3, u)]; return { cons: 'SEÑALÁS CON EL BRAZO DERECHO DONDE SALE EL SOL (ESTE). ¿QUÉ PUNTO TENÉS ' + (q[1] === 'IZQUIERDA' ? 'A TU IZQUIERDA' : q[1]) + '?', html: '<div style="text-align:center">' + brazoD(1) + '</div>', ops: ['NORTE', 'SUR', 'OESTE'], ok: q[2], ayuda: 'DERECHA ESTE, IZQUIERDA OESTE, ADELANTE NORTE, ATRÁS SUR.', bien: '¡SÍ! ' + q[2] + '.' }; });
  } };

  // ================= NATURALES 2.º · misión 9: el suelo y las rocas =================
  var SUEL = [['🪨', 'PIEDRITAS'], ['⏳', 'ARENA'], ['🍂', 'RESTOS DE HOJAS'], ['💧', 'AGUA'], ['🫧', 'AIRE'], ['🐛', 'BICHITOS']];
  M.suelo_lupa = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🟫🔍</div>' + card('SUELO: LA CAPA DE TIERRA QUE PISAMOS'), txt: 'TOMI JUNTA UN POCO DE <b>SUELO</b> Y LO MIRA CON LA LUPA. ¿QUÉ TIENE?' }];
      SUEL.forEach(function (q, k) { P.push({ vis: '<div class="md-emo">🔍</div>' + fila(SUEL.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: 'EL SUELO TIENE <b>' + q[1] + '</b>.' }); });
      P.push({ vis: fila(SUEL.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('🟫 EL SUELO NO ES SOLO TIERRA: TIENE MUCHAS COSAS'), txt: 'EL SUELO <b>NO ES SOLO TIERRA</b>: TIENE MUCHAS COSAS MEZCLADAS.' }); return P; });
  } };
  var SLX = [['🪨 PIEDRITAS', 0], ['⏳ ARENA', 0], ['🍂 RESTOS DE HOJAS', 0], ['💧 AGUA', 0], ['🧸 JUGUETES', 1], ['🍬 CARAMELOS', 1], ['📱 CELULARES', 1], ['🧦 MEDIAS', 1]];
  M.suelo_lupa_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(SLX.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(SLX.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿FORMA PARTE DEL SUELO?', cajas: ['🟫 SÍ', '❌ NO'], items: mezclar(it).map(function (x, i) { return { v: 's' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  function frascoD(k) { var s = '<svg viewBox="0 0 200 240" class="md-svg" style="max-width:200px"><rect x="45" y="20" width="110" height="14" rx="4" fill="#90A4AE"/><path d="M50,34 L50,220 Q50,230 60,230 L140,230 Q150,230 150,220 L150,34 Z" fill="#E3F2FD" stroke="#78909C" stroke-width="4"/>';
    if (k === 1) s += '<rect x="54" y="150" width="92" height="76" fill="#8D6E63"/>';
    if (k === 2) s += '<rect x="54" y="60" width="92" height="166" fill="#A1887F"/>' + [70, 100, 130, 85, 115].map(function (x, i) { return '<circle cx="' + x + '" cy="' + (90 + i * 25) + '" r="4" fill="#5D4037"/>'; }).join('');
    if (k >= 3) { s += '<rect x="54" y="60" width="92" height="96" fill="#BBDEFB"/><rect x="54" y="156" width="92" height="20" fill="#A1887F"/><rect x="54" y="176" width="92" height="22" fill="#FFE082"/><rect x="54" y="198" width="92" height="28" fill="#90A4AE"/>' + [62, 82, 104, 126].map(function (x) { return '<ellipse cx="' + (x + 6) + '" cy="210" rx="9" ry="7" fill="#607D8B"/>'; }).join('');
      if (k >= 4) s += '<text x="70" y="72" font-size="16">🍂</text><text x="110" y="70" font-size="14">🍃</text>';
      if (k >= 5) s += '<text x="160" y="72" font-size="11" font-weight="900">HOJITAS</text><text x="160" y="170" font-size="11" font-weight="900">TIERRA</text><text x="160" y="190" font-size="11" font-weight="900">ARENA</text><text x="160" y="214" font-size="11" font-weight="900">PIEDRAS</text>'; }
    return s.replace('viewBox="0 0 200 240"', k >= 5 ? 'viewBox="0 0 230 240"' : 'viewBox="0 0 200 240"') + '</svg>'; }
  M.frasco_capas = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var T = ['TOMI BUSCA UN <b>FRASCO</b> VACÍO.', 'PONE UN POCO DE <b>TIERRA</b> ADENTRO.', 'LE AGREGA <b>AGUA</b>, LO TAPA Y LO SACUDE. ¡QUEDA TODO MEZCLADO!', 'LO DEJA <b>QUIETO</b> UN RATO. ABAJO SE JUNTAN LAS <b>PIEDRITAS</b>, QUE SON LAS MÁS PESADAS.', 'ARRIBA <b>FLOTAN</b> LAS HOJITAS, QUE SON LIVIANAS.', 'EL SUELO SE SEPARÓ EN <b>CAPAS</b>: PIEDRAS, ARENA, TIERRA Y HOJITAS.'];
      return T.map(function (t, k) { return { vis: '<div style="text-align:center">' + frascoD(k) + '</div>', txt: t }; }); });
  } };
  var FRX2 = [['LAS PIEDRITAS', 'ABAJO', 'SON LAS MÁS PESADAS'], ['LAS HOJITAS', 'ARRIBA', 'SON LIVIANAS Y FLOTAN'], ['LA ARENA', 'ABAJO', 'ES PESADA, CERCA DE LAS PIEDRITAS'], ['LOS PALITOS SECOS', 'ARRIBA', 'SON LIVIANOS Y FLOTAN']];
  M.frasco_capas_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = FRX2[N.rot(FRX2.length, u)]; return { cons: 'EN EL FRASCO DE TOMI, ¿DÓNDE QUEDARON ' + q[0] + '?', html: '<div style="text-align:center">' + frascoD(4) + '</div>', ops: ['⬆️ ARRIBA', '⬇️ ABAJO'], ok: q[1] === 'ARRIBA' ? '⬆️ ARRIBA' : '⬇️ ABAJO', ayuda: 'LO PESADO SE VA ABAJO. LO LIVIANO FLOTA ARRIBA.', bien: '¡SÍ! ' + q[1] + ': ' + q[2] + '.' }; });
  } };
  var ROCD = [['🪨', 'GRANITO', 'MUY DURA', 'EL CLAVO NO LA RAYA', 'SE USA EN ESCALERAS Y MESADAS', 0], ['🖍️', 'TIZA', 'BLANDA', 'SE RAYA HASTA CON LA UÑA', 'SE USA PARA ESCRIBIR EN EL PIZARRÓN', 1], ['⬜', 'MÁRMOL', 'DURA', 'EL CLAVO CASI NO LA RAYA', 'SE USA EN PISOS Y ESTATUAS', 0], ['🧽', 'PIEDRA PÓMEZ', 'BLANDA Y LIVIANA', 'SE RAYA FÁCIL Y ¡FLOTA EN EL AGUA!', 'SE USA PARA LIMPIAR LOS PIES', 1]];
  M.rocas_dureza = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('r', 'Roca', ROCD.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var r = ROCD[+(o.r || 0)] || ROCD[0];
      return [{ vis: '<div class="md-emo">' + r[0] + '</div><p class="md-big">' + r[1] + '</p>', txt: 'LAS <b>ROCAS</b> SON PEDAZOS DUROS DE LA TIERRA. ESTA ES ' + (r[1] === 'GRANITO' || r[1] === 'MÁRMOL' ? 'EL' : 'LA') + ' <b>' + r[1] + '</b>.' },
        { vis: '<div class="md-emo">' + r[0] + ' 🔩</div>' + card('PRUEBA: ' + r[3]), txt: 'HACEMOS LA PRUEBA DE <b>RAYARLA</b>: ' + r[3] + '.' },
        { vis: '<div class="md-emo">' + r[0] + '</div>' + card(r[5] ? '🧈 ES ' + r[2] : '💪 ES ' + r[2], r[5] ? '' : ''), txt: 'ENTONCES ES <b>' + r[2] + '</b>.' },
        { vis: '<div class="md-emo">' + r[0] + '</div>' + card(r[4]), txt: 'PARA QUÉ SE USA: ' + r[4] + '.' }]; });
  } };
  M.rocas_dureza_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { return { tit: '¿ROCA DURA O BLANDA?', cajas: ['💪 DURA', '🧈 BLANDA'], items: mezclar(ROCD.slice()).map(function (x, i) { return { v: 'r' + i, t: x[0] + ' ' + x[1] + ': ' + x[3], c: x[5] }; }) }; }); otro(el);
  } };
  function cantoD(k) { var pts = ['20,60 50,10 95,25 110,70 70,105 25,95', '25,55 48,18 92,30 105,68 70,98 30,90', '30,55 55,25 90,35 100,65 70,92 35,85'], s = '<svg viewBox="0 0 130 120" width="130" height="120">';
    s += k < 3 ? '<polygon points="' + pts[k] + '" fill="#90A4AE" stroke="#546E7A" stroke-width="3"' + (k === 2 ? ' stroke-linejoin="round"' : '') + '/>' : '<ellipse cx="65" cy="60" rx="42" ry="32" fill="#90A4AE" stroke="#546E7A" stroke-width="3"/><ellipse cx="55" cy="48" rx="12" ry="6" fill="#CFD8DC"/>';
    return s + '</svg>'; }
  var CANT = [['UNA ROCA CON <b>PUNTAS</b> SE CAE AL RÍO', '🪨'], ['EL <b>AGUA</b> LA EMPUJA Y LA HACE RODAR', '🌊'], ['CHOCA CONTRA OTRAS PIEDRAS Y SE VAN <b>GASTANDO</b> LAS PUNTAS', '💥'], ['¡QUEDA <b>REDONDA Y LISA</b>! ES UN <b>CANTO RODADO</b>', '✨']];
  M.canto_rodado = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return CANT.map(function (q, k) { return { vis: '<div style="text-align:center;background:#E1F5FE;border-radius:14px;padding:6px">' + cantoD(k) + '<div style="font-size:30px">' + q[1] + '</div></div>', txt: (k + 1) + '. ' + q[0] + '.' }; }).concat([{ vis: '<div style="text-align:center">' + [0, 1, 2, 3].map(cantoD).join(' ➜ ') + '</div>' + card('⏳ EL AGUA TARDA MUCHÍSIMOS AÑOS'), txt: 'ESTO TARDA <b>MUCHÍSIMO TIEMPO</b>: EL AGUA GASTA LA ROCA DE A POQUITO.' }]); });
  } };
  M.canto_rodado_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, V = [[0, 1, 2, 3], [0, 2, 3], [1, 2, 3], [0, 1, 3]];
    ordenar(el, api, function () { var v = V[N.rot(V.length, u)]; return { cons: 'ORDENÁ CÓMO SE FORMA UN CANTO RODADO.', items: v.map(function (i) { return CANT[i][1] + ' ' + CANT[i][0].replace(/<\/?b>/g, ''); }), bien: '¡ASÍ SE FORMA UN CANTO RODADO!' }; });
  } };
  var BICS = [['🪱', 'LOMBRIZ', 'ES LARGA Y NO TIENE PATAS', 'HACE TÚNELES EN LA TIERRA HÚMEDA', 'ES LARGA, SIN PATAS, Y HACE TÚNELES EN LA TIERRA HÚMEDA.'], ['🐜', 'HORMIGA', 'TIENE 6 PATAS Y VIVE CON MUCHAS OTRAS', 'ARMA HORMIGUEROS Y LLEVA PEDACITOS DE HOJAS', 'VIVE EN UN HORMIGUERO Y LLEVA PEDACITOS DE HOJAS.'], ['🪲', 'BICHO BOLITA', 'ES GRIS Y TIENE MUCHAS PATITAS', 'SE HACE UNA BOLITA CUANDO LO TOCÁS', 'ES UN BICHITO GRIS QUE SE HACE UNA BOLITA CUANDO LO TOCÁS.'], ['🐌', 'CARACOL', 'TIENE UNA CASITA EN LA ESPALDA', 'SALE CUANDO HAY HUMEDAD Y DEJA UN CAMINITO BRILLANTE', 'LLEVA SU CASITA EN LA ESPALDA Y SALE CUANDO HAY HUMEDAD.']];
  M.bichos_suelo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('b', 'Bichito', BICS.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var b = BICS[+(o.b || 0)] || BICS[0];
      return [{ vis: '<div class="md-emo">🟫🔍</div>', txt: 'EN EL SUELO VIVEN MUCHOS <b>SERES VIVOS</b>. ¡VAMOS A CONOCER UNO!' },
        { vis: '<div class="md-emo">' + b[0] + '</div><p class="md-big">' + b[1] + '</p>', txt: 'ES ' + (b[1] === 'HORMIGA' || b[1] === 'LOMBRIZ' ? 'LA' : 'EL') + ' <b>' + b[1] + '</b>.' },
        { vis: '<div class="md-emo">' + b[0] + '</div>' + card('CÓMO ES: ' + b[2]), txt: 'CÓMO ES: ' + b[2] + '.' },
        { vis: '<div class="md-emo">' + b[0] + '🟫</div>' + card('QUÉ HACE: ' + b[3]), txt: 'QUÉ HACE: ' + b[3] + '.' }]; });
  } };
  M.bichos_suelo_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var b = BICS[N.rot(BICS.length, u)]; return { cons: 'PISTA: «' + b[4] + '» ¿QUIÉN ES?', html: '<div class="md-emo">🔍</div>', ops: mezclar([b].concat(mezclar(BICS.filter(function (x) { return x !== b; })).slice(0, 2))).map(function (x) { return x[0] + ' ' + x[1]; }), ok: b[0] + ' ' + b[1], ayuda: 'PENSÁ CÓMO ES Y QUÉ HACE CADA BICHITO.', bien: '¡SÍ! ' + b[1] + '.' }; });
  } };
  var LOMB = [['🪱', 'TÚNELES', 'LAS LOMBRICES HACEN <b>TÚNELES</b> EN LA TIERRA'], ['💧', 'AIRE Y AGUA', 'POR LOS TÚNELES ENTRAN EL <b>AIRE</b> Y EL <b>AGUA</b>'], ['🍂', 'COMEN HOJAS', '<b>COMEN</b> HOJAS SECAS'], ['🟫', 'TIERRA RICA', 'Y DEJAN LA TIERRA MÁS <b>RICA</b> Y BUENA'], ['🌱', 'PLANTAS', 'ASÍ LAS <b>PLANTAS</b> CRECEN MEJOR']];
  M.lombriz_ayuda = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = LOMB.map(function (q, k) { return { vis: lineaP(LOMB, k), txt: (k + 1) + '. ' + q[2] + '.' }; });
      P.push({ vis: lineaP(LOMB, 4) + card('🪱💚 LAS LOMBRICES AYUDAN AL SUELO'), txt: '¡LAS LOMBRICES SON <b>AMIGAS</b> DEL SUELO Y DE LAS PLANTAS!' }); return P; });
  } };
  var LBX = [['¿LAS LOMBRICES LE HACEN BIEN O MAL AL SUELO?', ['💚 BIEN', '💔 MAL'], 0], ['¿QUÉ ENTRA POR LOS TÚNELES DE LAS LOMBRICES?', ['💧 AIRE Y AGUA', '🔥 FUEGO'], 0], ['¿QUÉ COMEN LAS LOMBRICES?', ['🍂 HOJAS SECAS', '🍫 CHOCOLATE'], 0], ['¿CÓMO CRECEN LAS PLANTAS DONDE HAY LOMBRICES?', ['🌱 MEJOR', '🥀 PEOR'], 0]];
  M.lombriz_ayuda_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = LBX[N.rot(LBX.length, u)]; return { cons: q[0], html: '<div class="md-emo">🪱</div>', ops: mezclar(q[1].slice()), ok: q[1][q[2]], ayuda: 'LAS LOMBRICES HACEN TÚNELES Y DEJAN LA TIERRA MÁS RICA.', bien: '¡SÍ! ' + q[1][q[2]].replace(/^\S+ /, '') + '.' }; });
  } };
  var TSUE = [['ARENA', '#FFE082', 'EL AGUA <b>PASA MUY RÁPIDO</b> Y SE VA', 'TIENE GRANITOS SUELTOS Y EL AGUA PASA MUY RÁPIDO.', 0], ['ARCILLA', '#BCAAA4', 'EL AGUA <b>QUEDA ARRIBA</b>, COMO UN CHARCO', 'SE PONE DURA Y CASI NO DEJA PASAR EL AGUA.', 2], ['TIERRA NEGRA', '#5D4037', 'GUARDA EL AGUA <b>JUSTA</b>: QUEDA HÚMEDA', 'ES OSCURA, HÚMEDA Y TIENE RESTOS DE HOJAS.', 1]];
  function macetaD(k, agua) { var s = '<svg viewBox="0 0 330 170" class="md-svg" style="max-width:330px">';
    TSUE.forEach(function (t, j) { var x = 15 + j * 108; if (j > k) return; s += '<path d="M' + x + ',40 L' + (x + 90) + ',40 L' + (x + 80) + ',120 L' + (x + 10) + ',120 Z" fill="#D7CCC8" stroke="#8D6E63" stroke-width="3"/><rect x="' + (x + 6) + '" y="48" width="78" height="40" fill="' + t[1] + '"/>' + (agua ? (t[4] === 2 ? '<rect x="' + (x + 6) + '" y="40" width="78" height="10" fill="#64B5F6"/>' : t[4] === 0 ? '<text x="' + (x + 45) + '" y="145" font-size="18" text-anchor="middle">💧💧💧</text>' : '<text x="' + (x + 45) + '" y="145" font-size="14" text-anchor="middle">💧</text>') : '') + '<text x="' + (x + 45) + '" y="166" font-size="12" font-weight="900" text-anchor="middle">' + t[0] + '</text>'; });
    return s + '</svg>'; }
  M.tres_suelos = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div style="text-align:center">' + macetaD(2, false) + '</div>', txt: 'TOMI PONE TRES SUELOS EN TRES MACETAS Y LES ECHA LA <b>MISMA AGUA</b>.' }];
      TSUE.forEach(function (t, k) { P.push({ vis: '<div style="text-align:center">' + macetaD(2, false).replace('</svg>', '') + '</svg><div style="text-align:center">' + macetaD(k, true) + '</div>', txt: '<b>' + t[0] + '</b>: ' + t[2] + '.' }); });
      P[1].vis = '<div style="text-align:center">' + macetaD(0, true) + '</div>'; P[2].vis = '<div style="text-align:center">' + macetaD(1, true) + '</div>'; P[3].vis = '<div style="text-align:center">' + macetaD(2, true) + '</div>';
      P.push({ vis: '<div style="text-align:center">' + macetaD(2, true) + '</div>' + card('🟫 CADA SUELO GUARDA EL AGUA DISTINTO'), txt: 'CADA SUELO GUARDA EL AGUA <b>DISTINTO</b>.' }); return P; });
  } };
  M.tres_suelos_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var t = TSUE[N.rot(TSUE.length, u)]; return { cons: 'PISTA: «' + t[3] + '» ¿QUÉ SUELO ES?', html: '<div style="text-align:center">' + macetaD(2, true) + '</div>', ops: TSUE.map(function (x) { return x[0]; }), ok: t[0], ayuda: 'ARENA: EL AGUA PASA. ARCILLA: QUEDA ARRIBA. TIERRA NEGRA: HÚMEDA JUSTA.', bien: '¡SÍ! ' + t[0] + '.' }; });
  } };
  var PORO = [['ARENA', 2, 'SE SECA ENSEGUIDA'], ['ARCILLA', 3, 'QUEDA DEMASIADO MOJADA Y DURA'], ['TIERRA NEGRA', 9, 'TIENE AGUA JUSTA Y RESTOS DE HOJAS']];
  function poroD(k) { var s = '<svg viewBox="0 0 330 205" class="md-svg" style="max-width:330px"><line x1="10" y1="170" x2="320" y2="170" stroke="#8D6E63" stroke-width="4"/>';
    PORO.forEach(function (q, j) { var x = 60 + j * 105, h = j <= k ? q[1] * 14 : 0; s += '<rect x="' + (x - 42) + '" y="172" width="84" height="30" rx="4" fill="' + TSUE[j][1] + '"/>'; if (h) s += '<line x1="' + x + '" y1="170" x2="' + x + '" y2="' + (170 - h) + '" stroke="#43A047" stroke-width="6"/><text x="' + x + '" y="' + (176 - h) + '" font-size="' + (q[1] > 5 ? 30 : 18) + '" text-anchor="middle">🌱</text>'; s += '<text x="' + x + '" y="192" font-size="10" font-weight="900" text-anchor="middle" fill="' + (j === 2 ? '#fff' : '#3E2723') + '">' + q[0] + '</text>'; });
    return s + '</svg>'; }
  M.sembrar_porotos = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div style="text-align:center">' + poroD(-1) + '</div>', txt: 'TOMI <b>SIEMBRA</b> UN POROTO EN CADA SUELO Y LOS RIEGA IGUAL.' }];
      PORO.forEach(function (q, k) { P.push({ vis: '<div style="text-align:center">' + poroD(k) + '</div>', txt: 'EN LA <b>' + q[0] + '</b> CRECE ' + (q[1] > 5 ? '<b>MUCHO</b>' : 'POCO') + ': ' + q[2] + '.' }); });
      P.push({ vis: '<div style="text-align:center">' + poroD(2) + '</div>' + card('🏆 LA TIERRA NEGRA ES LA MEJOR PARA SEMBRAR'), txt: '¡GANA LA <b>TIERRA NEGRA</b>! ES LA MEJOR PARA LA HUERTA.' }); return P; });
  } };
  var PRX = [['¿EN QUÉ SUELO CRECIÓ MÁS EL POROTO?', ['🟫 TIERRA NEGRA', '🏖️ ARENA', '🧱 ARCILLA'], 0], ['¿POR QUÉ EL POROTO CRECE POCO EN LA ARENA?', ['💨 SE SECA ENSEGUIDA', '🍫 TIENE CHOCOLATE', '❄️ ESTÁ CONGELADA'], 0], ['¿QUÉ SUELO USARÍAS PARA LA HUERTA?', ['🟫 TIERRA NEGRA', '🏖️ ARENA DE LA PLAYA', '🪨 PIEDRAS'], 0]];
  M.sembrar_porotos_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = PRX[N.rot(PRX.length, u)]; return { cons: q[0], html: '<div style="text-align:center">' + poroD(2) + '</div>', ops: mezclar(q[1].slice()), ok: q[1][q[2]], ayuda: 'MIRÁ CUÁL CRECIÓ MÁS ALTO.', bien: '¡SÍ! ' + q[1][q[2]].replace(/^\S+ /, '') + '.' }; });
  } };

  // ================= NATURALES 2.º · misión 10: museo de ciencias =================
  var TEMU = [['🧒', 'CÓMO CRECEMOS', 'NUESTRO CUERPO CAMBIA Y CRECE', 'PRIMERO SOMOS BEBÉS, DESPUÉS NIÑOS'], ['🐣', 'LAS CRÍAS', 'ALGUNAS NACEN DE HUEVOS', 'OTRAS TOMAN LA LECHE DE SU MAMÁ'], ['🌸', 'DE LA FLOR AL FRUTO', 'LA FLOR SE CONVIERTE EN FRUTO', 'ADENTRO DEL FRUTO HAY SEMILLAS'], ['🌧️', 'EL CICLO DEL AGUA', 'SUBE EL VAPOR Y SE FORMAN NUBES', 'DE LAS NUBES CAE LA LLUVIA'], ['🧲', 'LOS IMANES', 'ATRAEN CLIPS Y CLAVOS', 'NO ATRAEN EL PAPEL NI LA MADERA'], ['🪨', 'EL SUELO', 'TIENE PIEDRITAS, ARENA Y HOJAS', 'EN ÉL VIVEN LAS LOMBRICES']];
  M.museo_aula = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🏛️</div>' + card('MUSEO: UN LUGAR PARA MIRAR Y APRENDER'), txt: 'EN UN <b>MUSEO</b> SE MUESTRAN COSAS PARA QUE TODOS APRENDAN.' },
      { vis: '<div class="md-emo">🏫🔬</div>', txt: 'TOMI Y SUS COMPAÑEROS ARMAN UN <b>MUSEO DE CIENCIAS</b> EN EL AULA.' }];
      [0, 2, 4].forEach(function (k) { P.push({ vis: fila(TEMU.slice(0, k + 2).map(function (x, j) { return ficha(x[0], x[1], j >= k ? 'on' : ''); }).join('')), txt: 'CADA UNO ARMA UN <b>PUESTO</b> CON UN TEMA: ' + TEMU[k][1] + ', ' + TEMU[k + 1][1] + '.' }); });
      P.push({ vis: fila(TEMU.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('🏛️ CADA PUESTO MUESTRA UN TEMA DEL AÑO'), txt: '¡ASÍ LAS FAMILIAS Y LOS COMPAÑEROS <b>APRENDEN</b> LO QUE VIMOS!' }); return P; });
  } };
  var MUSX = [['👀 MIRAR CON CUIDADO', 0], ['📚 APRENDER ALGO NUEVO', 0], ['🔬 MOSTRAR LO QUE SABEMOS', 0], ['👂 ESCUCHAR AL QUE EXPLICA', 0], ['😴 DORMIR LA SIESTA', 1], ['⚽ JUGAR A LA PELOTA', 1], ['🍕 COMER UNA PIZZA', 1], ['🛁 BAÑARSE', 1]];
  M.museo_aula_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(MUSX.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(MUSX.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿ESTO SE HACE EN UN MUSEO?', cajas: ['🏛️ SÍ', '❌ NO'], items: mezclar(it).map(function (x, i) { return { v: 'm' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  M.temas_pista = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('t', 'Tema', TEMU.map(function (x, i) { return [i, x[1]]; }), 4), function (o) { var t = TEMU[+(o.t === undefined ? 4 : o.t)] || TEMU[4];
      return [{ vis: fila(TEMU.map(function (x) { return ficha(x[0], x[1], x === t ? 'on' : ''); }).join('')), txt: 'PARA EL MUSEO, CADA UNO ELIGE <b>UN TEMA</b> DEL AÑO.' },
        { vis: '<div class="md-emo">' + t[0] + '</div><p class="md-big">' + t[1] + '</p>', txt: 'MIRAMOS EL TEMA: <b>' + t[1] + '</b>.' },
        { vis: '<div class="md-emo">' + t[0] + '</div>' + card('🔎 PISTA 1: ' + t[2]), txt: 'UNA PISTA DEL TEMA: ' + t[2] + '.' },
        { vis: '<div class="md-emo">' + t[0] + '</div>' + card('🔎 PISTA 2: ' + t[3]), txt: 'OTRA PISTA: ' + t[3] + '.' },
        { vis: '<div class="md-emo">' + t[0] + '💛</div>' + card('ELEGÍ EL TEMA QUE MÁS TE GUSTE EXPLICAR'), txt: 'SI ES EL QUE MÁS TE GUSTA, <b>¡ELEGILO!</b>' }]; });
  } };
  M.temas_pista_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var t = TEMU[N.rot(TEMU.length, u)], q = t[2 + R(0, 1)]; return { cons: 'PISTA: «' + q + '». ¿QUÉ TEMA ES?', html: '<div class="md-emo">🔎</div>', ops: mezclar([t].concat(mezclar(TEMU.filter(function (x) { return x !== t; })).slice(0, 2))).map(function (x) { return x[0] + ' ' + x[1]; }), ok: t[0] + ' ' + t[1], ayuda: 'ACORDATE DE LOS TEMAS QUE VIMOS ESTE AÑO.', bien: '¡SÍ! ' + t[1] + '.' }; });
  } };
  var PUEM = [['🏷️', 'TÍTULO', 'LOS IMANES', 'DICE EL NOMBRE DEL TEMA, ARRIBA Y GRANDE'], ['🖼️', 'DIBUJO', 'UN IMÁN CON CLIPS', 'MUESTRA EL TEMA CON COLORES Y FLECHAS'], ['📎', 'OBJETOS', 'CLIPS Y CLAVOS', 'SON COSAS DE VERDAD PARA MIRAR DE CERCA'], ['🧪', 'PARA PROBAR', '¿QUÉ ATRAE EL IMÁN?', 'ES UNA PRUEBA QUE EL VISITANTE HACE CON SUS MANOS']];
  function puestoMD(k) { var h = '<div style="max-width:300px;margin:0 auto;border:4px solid #8D6E63;border-radius:14px;background:#FFF8E1;padding:8px;text-align:center">';
    if (k >= 0) h += '<div style="font-weight:900;font-size:22px;color:#BF360C">LOS IMANES</div>';
    if (k >= 1) h += '<div style="font-size:40px;line-height:1.1">🧲📎📎</div>';
    if (k >= 2) h += '<div style="font-size:28px;background:#ECEFF1;border-radius:10px;margin-top:4px">📎 🔩 📎</div>';
    if (k >= 3) h += '<div style="font-weight:900;font-size:14px;background:#C8E6C9;border-radius:10px;margin-top:4px;padding:4px">🧪 ¡PROBÁ! ¿QUÉ ATRAE?</div>';
    return h + '<div style="height:10px;background:#8D6E63;border-radius:4px;margin-top:6px"></div></div>'; }
  M.puesto_partes = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = PUEM.map(function (q, k) { return { vis: puestoMD(k), txt: (k + 1) + '. <b>' + q[1] + '</b>: ' + q[2] + '.' }; });
      P.push({ vis: puestoMD(3) + card('🏷️🖼️📎🧪 UN PUESTO COMPLETO'), txt: 'EL PUESTO DE TOMI TIENE <b>TÍTULO, DIBUJO, OBJETOS</b> Y ALGO <b>PARA PROBAR</b>.' }); return P; });
  } };
  M.puesto_partes_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = PUEM[N.rot(PUEM.length, u)]; return { cons: 'PISTA: «' + q[3] + '». ¿QUÉ PARTE DEL PUESTO ES?', html: puestoMD(3), ops: PUEM.map(function (x) { return x[0] + ' ' + x[1]; }), ok: q[0] + ' ' + q[1], ayuda: 'TÍTULO, DIBUJO, OBJETOS Y ALGO PARA PROBAR.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };
  function cartelMD(f, et) { var tit = '<div style="font-weight:900;font-size:' + (f === 2 ? '10px' : '22px') + ';color:#1565C0">EL CICLO DEL AGUA</div>', dib = '<div style="font-size:34px">☁️🌧️💧</div>', txt = f === 1 ? '<div style="font-size:7px;line-height:1.2;color:#555">EL AGUA DEL MAR Y DE LOS RÍOS SE CALIENTA CON EL SOL Y SE VUELVE VAPOR, EL VAPOR SUBE Y SUBE MUCHO, ARRIBA HACE FRÍO Y SE JUNTA EN GOTITAS QUE FORMAN LAS NUBES, Y CUANDO LAS GOTITAS SON PESADAS CAEN COMO LLUVIA Y VUELVEN AL MAR…</div>' : '<div style="font-size:13px;font-weight:700">EL AGUA SUBE Y BAJA</div>';
    return '<div style="display:inline-block;width:150px;vertical-align:top;border:3px solid #90A4AE;border-radius:10px;background:#fff;padding:6px;margin:3px;text-align:center">' + (et ? '<div style="font-weight:900;font-size:12px;color:#455A64">' + et + '</div>' : '') + (f === 3 ? dib + txt + tit : tit + dib + txt) + '</div>'; }
  var CMAL = [[1, 'TIENE <b>MUCHAS PALABRAS</b> CHIQUITAS: NADIE LAS LEE'], [2, 'EL TÍTULO ES <b>CHIQUITO</b>: NO SE LEE DE LEJOS'], [3, 'EL TÍTULO ESTÁ <b>ABAJO</b>: HAY QUE BUSCARLO']];
  M.cartel_bueno = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Cartel de Ana', CMAL.map(function (x, i) { return [i, ['MUCHAS PALABRAS', 'TÍTULO CHIQUITO', 'TÍTULO ABAJO'][i]]; }), 0), function (o) { var m = CMAL[+(o.c || 0)] || CMAL[0];
      return [{ vis: '<div style="text-align:center">' + cartelMD(0, 'TOMI') + '</div>', txt: 'EL CARTEL DE TOMI: EL <b>TÍTULO</b> VA ARRIBA, GRANDE Y CLARO.' },
        { vis: '<div style="text-align:center">' + cartelMD(0, 'TOMI') + '</div>' + card('🖼️ UN DIBUJO Y POCAS PALABRAS'), txt: 'ABAJO, UN <b>DIBUJO</b> Y <b>POCAS PALABRAS</b>.' },
        { vis: '<div style="text-align:center">' + cartelMD(0, 'TOMI') + cartelMD(m[0], 'ANA') + '</div>', txt: 'MIRÁ EL CARTEL DE ANA: ' + m[1] + '.' },
        { vis: '<div style="text-align:center">' + cartelMD(0, 'TOMI ✅') + cartelMD(m[0], 'ANA ❌') + '</div>' + card('👀 SI SE LEE DE LEJOS, EL CARTEL ESTÁ BIEN'), txt: 'EL DE TOMI <b>SE LEE DE LEJOS</b>. ¡ESE ESTÁ BIEN!' }]; });
  } };
  M.cartel_bueno_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var m = CMAL[N.rot(CMAL.length, u)], a = R(0, 1); return { cons: '¿QUÉ CARTEL SE LEE MEJOR DE LEJOS?', html: '<div style="text-align:center">' + (a ? cartelMD(m[0], 'A') + cartelMD(0, 'B') : cartelMD(0, 'A') + cartelMD(m[0], 'B')) + '</div>', ops: ['CARTEL A', 'CARTEL B'], ok: a ? 'CARTEL B' : 'CARTEL A', ayuda: 'TÍTULO ARRIBA Y GRANDE, UN DIBUJO Y POCAS PALABRAS.', bien: '¡SÍ! EL OTRO ' + m[1].replace(/<\/?b>/g, '').replace('TIENE', 'TENÍA').replace(' ES ', ' ERA ').replace(' ESTÁ ', ' ESTABA ') + '.' }; });
  } };
  var EXPLI = [['👋', 'SALUDO', '«¡HOLA! BIENVENIDOS A MI PUESTO»'], ['👉', 'SEÑALO EL DIBUJO', '«MIREN ESTE DIBUJO»'], ['💬', 'DIGO UN DATO', '«EL IMÁN ATRAE CLIPS SIN TOCARLOS»']];
  M.explicar_pasos = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🧒🧲</div>', txt: 'LLEGA UN VISITANTE AL PUESTO DE TOMI. ¿CÓMO LE <b>EXPLICA</b>?' }];
      EXPLI.forEach(function (q, k) { P.push({ vis: lineaP(EXPLI, k) + card(q[0] + ' ' + q[2]), txt: (k + 1) + '. <b>' + q[1] + '</b>: ' + q[2] + '.' }); });
      P.push({ vis: lineaP(EXPLI, 2) + card('👋 👉 💬 PRIMERO SALUDO, AL FINAL EL DATO'), txt: 'PRIMERO <b>SALUDA</b>, DESPUÉS <b>SEÑALA</b> Y AL FINAL DICE UN <b>DATO</b>.' }); return P; });
  } };
  var EXDT = ['«EL IMÁN ATRAE CLIPS»', '«EL VAPOR SUBE Y FORMA NUBES»', '«LA FLOR SE VUELVE FRUTO»', '«LAS LOMBRICES AYUDAN AL SUELO»'];
  M.explicar_pasos_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    ordenar(el, api, function () { var d = EXDT[N.rot(EXDT.length, u)]; return { cons: 'ORDENÁ CÓMO EXPLICA TOMI SU PUESTO.', items: ['👋 SALUDO: «¡HOLA!»', '👉 SEÑALO EL DIBUJO', '💬 DIGO UN DATO: ' + d], bien: '¡MUY BIEN! PRIMERO SALUDO Y AL FINAL EL DATO.' }; });
  } };
  var HABM = [['🐢', 'DESPACIO', 'HABLO <b>DESPACIO</b>, SIN APURARME'], ['📢', 'FUERTE', 'HABLO <b>FUERTE</b>, PARA QUE ME ESCUCHEN'], ['👀', 'MIRANDO', 'MIRO A QUIEN ME ESCUCHA'], ['✅', 'DATOS VERDADEROS', 'DIGO SOLO <b>DATOS VERDADEROS</b>, NO INVENTO']];
  M.hablar_claro = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🧒🗣️</div>', txt: '¿CÓMO SE HABLA PARA QUE TODOS <b>ENTIENDAN</b>?' }];
      HABM.forEach(function (q, k) { P.push({ vis: fila(HABM.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: q[2] + '.' }); });
      P.push({ vis: fila(HABM.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('🤔 SI NO SÉ ALGO, DIGO «NO SÉ»'), txt: 'Y SI NO SÉ ALGO, DIGO <b>«NO SÉ»</b>. ¡NO SE INVENTA!' }); return P; });
  } };
  var HBX = [['🐢 HABLAR DESPACIO', 0], ['👀 MIRAR A QUIEN ESCUCHA', 0], ['✅ DECIR UN DATO VERDADERO', 0], ['🤔 DECIR «NO SÉ» SI NO SÉ', 0], ['🐇 HABLAR RAPIDÍSIMO', 1], ['🙈 HABLAR MIRANDO EL PISO', 1], ['🤥 INVENTAR UN DATO', 1], ['🤫 HABLAR MUY BAJITO', 1]];
  M.hablar_claro_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(HBX.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(HBX.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: 'PARA EXPLICAR, ¿ESTÁ BIEN O MAL?', cajas: ['👍 BIEN', '👎 MAL'], items: mezclar(it).map(function (x, i) { return { v: 'h' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  var VISM = [['👀', 'MIRO', 'MIRO CON <b>CUIDADO</b> CADA PUESTO'], ['👂', 'ESCUCHO', '<b>ESCUCHO</b> AL QUE EXPLICA'], ['✋', 'ESPERO MI TURNO', 'PARA HABLAR, <b>ESPERO MI TURNO</b>'], ['🙋', 'PREGUNTO ANTES', 'ANTES DE TOCAR, <b>PREGUNTO</b> SI PUEDO']];
  M.buen_visitante = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🚶🏛️</div>', txt: 'AHORA TOMI ES <b>VISITANTE</b>: RECORRE LOS PUESTOS DE SUS COMPAÑEROS.' }];
      VISM.forEach(function (q, k) { P.push({ vis: fila(VISM.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: (k + 1) + '. ' + q[2] + '.' }); });
      P.push({ vis: fila(VISM.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('🤫 EN EL MUSEO SE HABLA BAJITO'), txt: 'Y EN EL MUSEO SE HABLA <b>BAJITO</b>, ASÍ TODOS ESCUCHAN.' }); return P; });
  } };
  var VISX = [['✋ ESPERAR MI TURNO', 0], ['👂 ESCUCHAR AL QUE EXPLICA', 0], ['🙋 PREGUNTAR ANTES DE TOCAR', 0], ['🤫 HABLAR BAJITO', 0], ['🖐️ TOCAR TODO SIN PREGUNTAR', 1], ['📣 GRITAR EN EL MUSEO', 1], ['🗣️ INTERRUMPIR AL QUE HABLA', 1], ['🏃 CORRER ENTRE LOS PUESTOS', 1]];
  M.buen_visitante_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(VISX.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(VISX.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: 'EN EL MUSEO, ¿ESTÁ BIEN O MAL?', cajas: ['👍 BIEN', '👎 MAL'], items: mezclar(it).map(function (x, i) { return { v: 'v' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  var PAMM = [['🙋', 'PREGUNTO', '«¿CÓMO LO DESCUBRISTE?»', 'PARA <b>APRENDER MÁS</b>, HAGO UNA PREGUNTA'], ['🙏', 'AGRADEZCO', '«¡GRACIAS POR EXPLICARME!»', 'CUANDO ME EXPLICAN, <b>AGRADEZCO</b>'], ['👏', 'FELICITO', '«¡QUÉ BUEN PUESTO!»', 'AL IRME, <b>FELICITO</b> A MI COMPAÑERO']];
  M.palabras_amables = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🧒💬🧒</div>', txt: 'EN CADA PUESTO, TOMI USA <b>PALABRAS AMABLES</b>.' }];
      PAMM.forEach(function (q, k) { P.push({ vis: '<div class="md-emo">' + q[0] + '</div>' + card(q[2]), txt: (k + 1) + '. ' + q[3] + ': ' + q[2] + '.' }); });
      P.push({ vis: fila(PAMM.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('💛 DECIR ALGO LINDO ALEGRA A TUS COMPAÑEROS'), txt: 'DECIR ALGO <b>LINDO</b> ALEGRA A TUS COMPAÑEROS.' }); return P; });
  } };
  var PMX = [['TE VAS DE UN PUESTO QUE TE GUSTÓ.', '👏 «¡QUÉ BUEN PUESTO!»', ['😒 «¡QUÉ ABURRIDO!»', '🙄 «YA ME LO SABÍA»']], ['QUERÉS SABER MÁS SOBRE UN TEMA.', '🙋 «¿CÓMO LO DESCUBRISTE?»', ['😴 «¿YA TERMINASTE?»', '🙄 «NO ME INTERESA»']], ['TU COMPAÑERO TE EXPLICÓ SU EXPERIMENTO.', '🙏 «¡GRACIAS POR EXPLICARME!»', ['😒 «QUÉ LARGO QUE FUE»', '🏃 «ME VOY CORRIENDO»']]];
  M.palabras_amables_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = PMX[N.rot(PMX.length, u)]; return { cons: q[0] + ' ¿QUÉ DECÍS?', html: '<div class="md-emo">🏛️</div>', ops: mezclar([q[1]].concat(q[2])), ok: q[1], ayuda: 'ELEGÍ LAS PALABRAS AMABLES.', bien: '¡SÍ! ESO ALEGRA A TU COMPAÑERO.' }; });
  } };

  // ================= NATURALES 3.º · misión 1: volver a investigar =================
  var PRIN = [['¿LA PLANTA BUSCA LA LUZ?', 0, 'PONEMOS LA MACETA JUNTO A LA VENTANA Y MIRAMOS'], ['¿CUÁL ES LA FLOR MÁS LINDA?', 1, 'CADA UNO PIENSA DISTINTO: NO SE PRUEBA'], ['¿EL HIELO SE DERRITE MÁS RÁPIDO AL SOL?', 0, 'PONEMOS UN HIELO AL SOL Y OTRO A LA SOMBRA'], ['¿CUÁL ES EL MEJOR ANIMAL?', 1, 'ES UNA OPINIÓN: NO SE PRUEBA'], ['¿LA PLANTA SE SECA SIN AGUA?', 0, 'DEJAMOS UNA PLANTA SIN REGAR Y MIRAMOS'], ['¿QUÉ FRUTA ES MÁS RICA?', 1, 'DEPENDE DEL GUSTO DE CADA UNO'], ['¿EL AZÚCAR SE DISUELVE EN AGUA?', 0, 'PONEMOS AZÚCAR EN UN VASO CON AGUA'], ['¿CUÁL ES EL COLOR MÁS LINDO?', 1, 'ES UN GUSTO: NO SE PRUEBA']];
  M.pregunta_inv = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">👩‍🔬📓</div>', txt: 'NINA ANOTA SUS PREGUNTAS. ¿CUÁLES SE PUEDEN <b>INVESTIGAR</b>?' }];
      PRIN.slice(0, 4).forEach(function (q, k) { P.push({ vis: card(q[0]) + fila(PRIN.slice(0, k + 1).map(function (x, j) { return ficha(x[1] ? '💛' : '🧪', x[1] ? 'ES UN GUSTO' : 'SE PUEDE PROBAR', j === k ? 'on' : ''); }).join('')), txt: q[0] + ' ' + (q[1] ? '<b>ES UN GUSTO</b>' : '<b>SE PUEDE PROBAR</b>') + ': ' + q[2] + '.' }); });
      P.push({ vis: fila(ficha('🧪', 'SE PUEDE PROBAR', 'on') + ficha('💛', 'ES UN GUSTO')) + card('🧪 SOLO SE INVESTIGA LO QUE SE PUEDE PROBAR U OBSERVAR'), txt: 'NINA INVESTIGA LAS PREGUNTAS QUE <b>SE PUEDEN PROBAR</b>.' }); return P; });
  } };
  M.pregunta_inv_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(PRIN.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(PRIN.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿SE PUEDE INVESTIGAR?', cajas: ['🧪 SE PUEDE PROBAR', '💛 ES UN GUSTO'], items: mezclar(it).map(function (x, i) { return { v: 'q' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  var INVN = [['🪴', '¿LA PLANTA BUSCA LA LUZ?', 'CREO QUE SÍ, PORQUE ESTÁ TORCIDA', 'GIRO LA MACETA Y ESPERO UNOS DÍAS', '¡SE VUELVE A TORCER HACIA LA LUZ!'], ['🧊', '¿EL HIELO SE DERRITE MÁS RÁPIDO AL SOL?', 'CREO QUE SÍ, PORQUE EL SOL CALIENTA', 'PONGO UN HIELO AL SOL Y OTRO A LA SOMBRA', '¡EL DEL SOL SE DERRITE PRIMERO!'], ['🌱', '¿LA PLANTA SE SECA SIN AGUA?', 'CREO QUE SÍ, PORQUE ES UN SER VIVO', 'DEJO UNA PLANTA SIN REGAR', '¡LA PLANTA SIN AGUA SE SECA!'], ['🍬', '¿EL AZÚCAR SE DISUELVE EN AGUA?', 'CREO QUE SÍ, COMO EN EL MATE COCIDO', 'PONGO AZÚCAR EN AGUA Y REVUELVO', '¡EL AZÚCAR YA NO SE VE!']];
  M.anticipa_maceta = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('i', 'Investigación', [[0, '🪴 LA PLANTA'], [1, '🧊 EL HIELO'], [2, '🌱 SIN AGUA'], [3, '🍬 EL AZÚCAR']], 0), function (o) { var q = INVN[+(o.i || 0)] || INVN[0], L = [['❓', 'PREGUNTA'], ['💭', 'CREO QUE…'], ['🧪', 'PRUEBO'], ['👀', 'PASÓ']];
      return [{ vis: lineaP(L, 0) + '<div class="md-emo">' + q[0] + '</div>' + card('❓ ' + q[1]), txt: '1. LA <b>PREGUNTA</b>: ' + q[1] },
        { vis: lineaP(L, 1) + card('💭 ' + q[2]), txt: '2. ANTES DE PROBAR, NINA ANOTA SU <b>ANTICIPACIÓN</b>: ' + q[2] + '.' },
        { vis: lineaP(L, 2) + card('🧪 ' + q[3]), txt: '3. LO <b>PRUEBA</b>: ' + q[3] + '.' },
        { vis: lineaP(L, 3) + card('👀 ' + q[4]), txt: '4. MIRA QUÉ <b>PASÓ</b>: ' + q[4] },
        { vis: fila(ficha('💭', 'CREÍA') + '<b style="font-size:34px">=</b>' + ficha('👀', 'PASÓ', 'on')) + card('✅ ¡SU ANTICIPACIÓN ERA CORRECTA!'), txt: 'NINA COMPARA LO QUE <b>CREÍA</b> CON LO QUE <b>PASÓ</b>.' }]; });
  } };
  M.anticipa_maceta_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, PT = [['LA PREGUNTA', 1], ['LA ANTICIPACIÓN', 2], ['LO QUE PASÓ', 4]];
    elegir(el, api, function () { var q = INVN[N.rot(INVN.length, u)], t = pick(PT); return { cons: 'NINA INVESTIGA. ¿CUÁL ES <b>' + t[0] + '</b>?', html: '<div class="md-emo">' + q[0] + '</div>', ops: mezclar([q[1], q[2], q[4]]), ok: q[t[1]], ayuda: 'LA PREGUNTA LLEVA ¿?; LA ANTICIPACIÓN DICE «CREO QUE…»; LO QUE PASÓ SE VE DESPUÉS DE PROBAR.', bien: '¡SÍ! ESA ES ' + t[0] + '.' }; });
  } };
  var LUPN = [['🐜', 'UNA HORMIGA', [['🦵', '6 PATAS'], ['📡', '2 ANTENAS'], ['🔵', 'CUERPO EN 3 PARTES']]], ['🍃', 'UNA HOJA', [['〰️', 'NERVIOS COMO CAMINITOS'], ['🪚', 'BORDE CON DIENTITOS'], ['🟩', 'VERDE CLARO Y OSCURO']]], ['🐞', 'UNA VAQUITA DE SAN ANTONIO', [['⚫', 'PUNTOS NEGROS'], ['🦵', '6 PATAS'], ['📡', '2 ANTENAS']]]];
  function lupaD(e, k) { return '<svg viewBox="0 0 300 170" class="md-svg" style="max-width:300px"><text x="40" y="120" font-size="22">' + e + '</text>' + (k ? '<line x1="58" y1="112" x2="118" y2="95" stroke="#90A4AE" stroke-width="3" stroke-dasharray="5 4"/><circle cx="190" cy="80" r="70" fill="#E3F2FD" stroke="#5D4037" stroke-width="9"/><line x1="240" y1="130" x2="285" y2="165" stroke="#5D4037" stroke-width="14" stroke-linecap="round"/><text x="190" y="112" font-size="88" text-anchor="middle">' + e + '</text>' : '') + '</svg>'; }
  M.lupa_agranda = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('o', 'Qué mira', LUPN.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var q = LUPN[+(o.o || 0)] || LUPN[0];
      var P = [{ vis: lupaD(q[0], 0), txt: 'NINA ENCUENTRA ' + q[1] + '. ¡ES MUY CHIQUITA! CASI NO SE VEN LOS DETALLES.' },
        { vis: lupaD(q[0], 1), txt: 'ACERCA LA <b>LUPA</b>: AHORA SE VE MUCHO MÁS GRANDE.' }];
      q[2].forEach(function (d, k) { P.push({ vis: lupaD(q[0], 1) + fila(q[2].slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: 'MIRA CON ATENCIÓN Y DESCUBRE: <b>' + d[1] + '</b>.' }); });
      P.push({ vis: lupaD(q[0], 1) + card('🔍 LA LUPA AGRANDA LO PEQUEÑO'), txt: 'NINA ANOTA CADA <b>DETALLE</b> EN SU CUADERNO.' }); return P; });
  } };
  var SENX = [['VER LAS PATAS DE UNA HORMIGA', '🔍 LA LUPA'], ['SABER SI UNA HOJA ES ÁSPERA', '✋ EL TACTO'], ['SENTIR EL OLOR DE UNA FLOR', '👃 EL OLFATO'], ['ESCUCHAR EL CANTO DE UN PÁJARO', '👂 EL OÍDO'], ['VER DE QUÉ COLOR ES UNA PIEDRA', '👀 LA VISTA'], ['VER LOS NERVIOS DE UNA HOJA CHIQUITA', '🔍 LA LUPA']];
  M.lupa_agranda_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = SENX[N.rot(SENX.length, u)], otros = mezclar(SENX.map(function (x) { return x[1]; }).filter(function (x, i, a) { return x !== q[1] && a.indexOf(x) === i; })).slice(0, 2); return { cons: 'NINA QUIERE <b>' + q[0] + '</b>. ¿QUÉ USA?', html: '<div class="md-emo">👩‍🔬</div>', ops: mezclar([q[1]].concat(otros)), ok: q[1], ayuda: 'PENSÁ: ¿CON QUÉ PARTE DEL CUERPO SE DESCUBRE ESO? SI ES MUY CHIQUITO, LA LUPA.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };
  function hormD(k, f, et) { var s = '<svg viewBox="0 0 220 170" class="md-svg" style="max-width:220px;background:#fff;border:3px solid #B0BEC5;border-radius:10px;margin:3px">';
    if (et) s += '<text x="12" y="22" font-size="15" font-weight="900" fill="#455A64">' + et + '</text>';
    if (k >= 1 && f !== 3) s += '<text x="110" y="24" font-size="15" font-weight="900" text-anchor="middle" fill="#1565C0">HORMIGA</text>';
    if (k >= 2) s += '<ellipse cx="60" cy="95" rx="18" ry="15" fill="#5D4037"/><ellipse cx="100" cy="95" rx="14" ry="12" fill="#5D4037"/><ellipse cx="145" cy="95" rx="26" ry="18" fill="#5D4037"/>';
    if (k >= 3 && f !== 2) s += '<path d="M90 102 L72 135 M100 104 L100 140 M110 102 L128 135 M90 88 L72 60 M110 88 L130 62 M100 86 L100 58" stroke="#5D4037" stroke-width="3" fill="none"/><path d="M52 84 L36 52 M60 82 L62 48" stroke="#5D4037" stroke-width="3" fill="none"/>';
    if (k >= 4 && f !== 1) s += '<text x="20" y="46" font-size="11" font-weight="900" fill="#C62828">ANTENAS</text><text x="132" y="150" font-size="11" font-weight="900" fill="#C62828">PATAS</text><text x="128" y="66" font-size="11" font-weight="900" fill="#C62828">CUERPO</text>';
    if (f === 3) s += '<text x="185" y="40" font-size="30">☀️</text><text x="22" y="150" font-size="22">💖</text><text x="180" y="150" font-size="22">⭐</text>';
    return s + '</svg>'; }
  var DMAL = [[1, 'NO TIENE LOS <b>NOMBRES</b> DE LAS PARTES'], [2, 'LE FALTAN <b>DETALLES</b>: NO TIENE PATAS NI ANTENAS'], [3, 'TIENE <b>ADORNOS</b> Y NO TIENE TÍTULO']];
  M.dibujo_cient = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var T = [[1, 'PRIMERO, EL <b>TÍTULO</b>: QUÉ ESTOY DIBUJANDO.'], [2, 'DESPUÉS, LA <b>FORMA</b>: EL CUERPO EN TRES PARTES.'], [3, 'LOS <b>DETALLES</b> QUE VI CON LA LUPA: PATAS Y ANTENAS.'], [4, 'AL FINAL, LOS <b>NOMBRES</b> DE LAS PARTES, CON LETRA CLARA.']];
      var P = T.map(function (t) { return { vis: '<div style="text-align:center">' + hormD(t[0], 0) + '</div>', txt: t[0] + '. ' + t[1] }; });
      P.push({ vis: '<div style="text-align:center">' + hormD(4, 0, '✅') + hormD(4, 3, '❌') + '</div>' + card('🔬 DETALLES Y NOMBRES, SIN ADORNOS'), txt: 'UN DIBUJO CIENTÍFICO NO LLEVA <b>ADORNOS</b>: LLEVA LO QUE OBSERVAMOS.' }); return P; });
  } };
  M.dibujo_cient_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var m = DMAL[N.rot(DMAL.length, u)], a = R(0, 1); return { cons: '¿CUÁL ES EL <b>DIBUJO CIENTÍFICO</b> BIEN HECHO?', html: '<div style="text-align:center">' + (a ? hormD(4, m[0], 'A') + hormD(4, 0, 'B') : hormD(4, 0, 'A') + hormD(4, m[0], 'B')) + '</div>', ops: ['DIBUJO A', 'DIBUJO B'], ok: a ? 'DIBUJO B' : 'DIBUJO A', ayuda: 'TÍTULO, DETALLES Y NOMBRES DE LAS PARTES, SIN ADORNOS.', bien: '¡SÍ! AL OTRO ' + m[1].replace(/<\/?b>/g, '').replace('TIENE ADORNOS Y NO TIENE', 'LE SOBRAN ADORNOS Y LE FALTA EL') + '.' }; });
  } };
  function reglaD(h, k, mal) { var y0 = 190, u = 16, s = '<svg viewBox="0 0 260 245" class="md-svg" style="max-width:260px"><rect x="40" y="220" width="150" height="20" fill="#8D6E63"/><path d="M60 190 L118 190 L106 220 L72 220 Z" fill="#E64A19"/><rect x="60" y="186" width="58" height="8" rx="3" fill="#5D4037"/>';
    s += '<line x1="95" y1="190" x2="95" y2="' + (y0 - h * u) + '" stroke="#2E7D32" stroke-width="5"/><ellipse cx="82" cy="' + (y0 - h * u + 16) + '" rx="12" ry="6" fill="#43A047"/><ellipse cx="108" cy="' + (y0 - h * u + 26) + '" rx="12" ry="6" fill="#43A047"/><circle cx="95" cy="' + (y0 - h * u) + '" r="5" fill="#66BB6A"/>';
    if (k >= 1) { var b = mal ? -2 : 0; s += '<rect x="150" y="' + (y0 - 10 * u - 8 + b * u) + '" width="44" height="' + (10 * u + 16) + '" fill="#FFF59D" stroke="#F9A825" stroke-width="2"/>';
      for (var i = 0; i <= 10; i++) { var yy = y0 - i * u + b * u; s += '<line x1="150" y1="' + yy + '" x2="' + (i % 5 ? 162 : 168) + '" y2="' + yy + '" stroke="#333" stroke-width="2"/><text x="172" y="' + (yy + 5) + '" font-size="13" font-weight="700">' + i + '</text>'; }
      if (!mal) s += '<circle cx="152" cy="' + y0 + '" r="7" fill="none" stroke="#C62828" stroke-width="3"/>'; }
    if (k >= 2) s += '<line x1="100" y1="' + (y0 - h * u) + '" x2="150" y2="' + (y0 - h * u) + '" stroke="#C62828" stroke-width="2" stroke-dasharray="5 4"/>';
    if (k >= 3) s += '<circle cx="178" cy="' + (y0 - h * u) + '" r="11" fill="none" stroke="#C62828" stroke-width="3"/>';
    return s + '</svg>'; }
  M.medir_regla = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('h', 'Alto de la planta', [[3, '3 CM'], [5, '5 CM'], [7, '7 CM'], [9, '9 CM']], 5), function (o) { var h = +(o.h || 5);
      return [{ vis: reglaD(h, 0), txt: 'NINA QUIERE SABER CUÁNTO MIDE SU PLANTA. USA UNA <b>REGLA</b>.' },
        { vis: reglaD(h, 1), txt: '1. APOYA EL <b>CERO</b> DE LA REGLA JUSTO EN LA TIERRA.' },
        { vis: reglaD(h, 2), txt: '2. MIRA HASTA DÓNDE LLEGA LA <b>PUNTA</b> DE LA PLANTA.' },
        { vis: reglaD(h, 3), txt: '3. LEE EL NÚMERO DE LA REGLA: <b>' + h + '</b>.' },
        { vis: reglaD(h, 3) + card('📏 LA PLANTA MIDE ' + h + ' CM'), txt: '4. ANOTA EL NÚMERO CON LA UNIDAD: <b>' + h + ' CM</b> (CENTÍMETROS).' }]; });
  } };
  M.medir_regla_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, HS = [2, 3, 4, 5, 6, 7, 8, 9];
    elegir(el, api, function () { var h = HS[N.rot(HS.length, u)], ot = mezclar([h - 1, h + 1, h + 2, h - 2].filter(function (x) { return x >= 1 && x <= 10; })).slice(0, 2); return { cons: '¿CUÁNTO MIDE LA PLANTA?', html: reglaD(h, 2), ops: mezclar([h].concat(ot)).map(function (x) { return x + ' CM'; }), ok: h + ' CM', ayuda: 'LA REGLA EMPIEZA EN 0, EN LA TIERRA. SEGUÍ LA LÍNEA ROJA HASTA EL NÚMERO.', bien: '¡SÍ! MIDE ' + h + ' CM.' }; });
  } };
  var DIASN3 = ['LUNES', 'MARTES', 'MIÉRCOLES', 'JUEVES', 'VIERNES'];
  function tablaD(D, k, on) { return '<table style="margin:0 auto;border-collapse:collapse;font-size:18px;font-weight:800;background:#fff"><tr><th style="border:3px solid #455A64;padding:6px 14px;background:#C8E6C9">DÍA</th><th style="border:3px solid #455A64;padding:6px 14px;background:#C8E6C9">MIDE</th></tr>' + D.map(function (d, j) { return '<tr' + (j === on ? ' style="background:#FFF59D"' : '') + '><td style="border:3px solid #455A64;padding:6px 14px">' + d[0] + '</td><td style="border:3px solid #455A64;padding:6px 14px">' + (j < k ? d[1] + ' CM' : '') + '</td></tr>'; }).join('') + '</table>'; }
  var TDAT = [[['LUNES', 2], ['MIÉRCOLES', 4], ['VIERNES', 5]], [['LUNES', 1], ['MIÉRCOLES', 3], ['VIERNES', 6]], [['LUNES', 3], ['MIÉRCOLES', 4], ['VIERNES', 7]]];
  M.tabla_datos = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('t', 'Semana', TDAT.map(function (x, i) { return [i, 'SEMANA ' + (i + 1)]; }), 0), function (o) { var D = TDAT[+(o.t || 0)] || TDAT[0];
      var P = [{ vis: tablaD(D, 0), txt: 'NINA ARMA UNA <b>TABLA</b>: UNA COLUMNA PARA EL DÍA Y OTRA PARA LO QUE MIDE.' }];
      D.forEach(function (d, k) { P.push({ vis: tablaD(D, k + 1, k), txt: 'EL <b>' + d[0] + '</b> MIDE LA PLANTA Y ANOTA EL DATO: ' + d[1] + ' CM.' }); });
      P.push({ vis: tablaD(D, 3, 2) + card('📝 CRECIÓ DE ' + D[0][1] + ' CM A ' + D[2][1] + ' CM'), txt: 'CON LOS DATOS ANOTADOS, NINA VE QUE LA PLANTA <b>CRECIÓ</b>. ¡NO SE OLVIDA DE NADA!' }); return P; });
  } };
  M.tabla_datos_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var v = mezclar([1, 2, 3, 4, 5, 6, 7, 8]).slice(0, 3), dd = mezclar(DIASN3.slice()).slice(0, 3).sort(function (a, b) { return DIASN3.indexOf(a) - DIASN3.indexOf(b); }), D = dd.map(function (d, j) { return [d, v[j]]; }), m = R(0, 2);
      if (R(0, 1)) return { cons: '¿CUÁNTO MEDÍA LA PLANTA EL <b>' + D[m][0] + '</b>?', html: tablaD(D, 3), ops: mezclar(D.map(function (d) { return d[1] + ' CM'; })), ok: D[m][1] + ' CM', ayuda: 'BUSCÁ LA FILA DE ESE DÍA Y MIRÁ AL LADO.', bien: '¡SÍ! ' + D[m][1] + ' CM.' };
      var mx = D.slice().sort(function (a, b) { return b[1] - a[1]; })[0]; return { cons: '¿QUÉ DÍA LA PLANTA MEDÍA <b>MÁS</b>?', html: tablaD(D, 3), ops: D.map(function (d) { return d[0]; }), ok: mx[0], ayuda: 'BUSCÁ EL NÚMERO MÁS GRANDE DE LA COLUMNA «MIDE».', bien: '¡SÍ! EL ' + mx[0] + ': ' + mx[1] + ' CM.' }; });
  } };
  function barD(D, k, on) { var s = '<svg viewBox="0 0 300 220" class="md-svg" style="max-width:300px"><line x1="40" y1="180" x2="290" y2="180" stroke="#333" stroke-width="3"/><line x1="40" y1="180" x2="40" y2="20" stroke="#333" stroke-width="3"/>';
    for (var i = 0; i <= 8; i += 2) s += '<line x1="34" y1="' + (180 - i * 19) + '" x2="40" y2="' + (180 - i * 19) + '" stroke="#333" stroke-width="2"/><text x="28" y="' + (185 - i * 19) + '" font-size="13" text-anchor="end">' + i + '</text>';
    s += '<text x="10" y="14" font-size="12" font-weight="700">CM</text>';
    var w = 250 / D.length; D.forEach(function (d, j) { var x = 40 + j * w + w * 0.2; s += '<text x="' + (x + w * 0.3) + '" y="200" font-size="' + (D.length > 3 ? 11 : 13) + '" font-weight="800" text-anchor="middle">' + d[0] + '</text>'; if (j < k) s += '<rect x="' + x + '" y="' + (180 - d[1] * 19) + '" width="' + (w * 0.6) + '" height="' + (d[1] * 19) + '" fill="' + (j === on ? '#FFB300' : '#42A5F5') + '" stroke="#1565C0" stroke-width="2"/>'; });
    return s + '</svg>'; }
  M.barras_planta = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('t', 'Semana', TDAT.map(function (x, i) { return [i, 'SEMANA ' + (i + 1)]; }), 0), function (o) { var D = TDAT[+(o.t || 0)] || TDAT[0];
      var P = [{ vis: tablaD(D, 3), txt: 'NINA TIENE SU TABLA CON LOS DATOS DE LA PLANTA.' }, { vis: barD(D, 0), txt: 'DIBUJA DOS LÍNEAS: ABAJO, LOS <b>DÍAS</b>; AL COSTADO, LOS <b>CENTÍMETROS</b>.' }];
      D.forEach(function (d, k) { P.push({ vis: barD(D, k + 1, k), txt: 'EL ' + d[0] + ' MEDÍA ' + d[1] + ' CM: LA <b>BARRA</b> SUBE HASTA EL ' + d[1] + '.' }); });
      P.push({ vis: barD(D, 3, 2) + card('📊 LA BARRA MÁS ALTA ES LA QUE MÁS MIDE'), txt: 'DE UN VISTAZO SE VE: LA BARRA <b>MÁS ALTA</b> ES EL ' + D[2][0] + '.' }); return P; });
  } };
  M.barras_planta_x = { tipo: 'ejercicio', render: function (el, p, api) {
    elegir(el, api, function () { var v = mezclar([1, 2, 3, 4, 5, 6, 7, 8]).slice(0, 4), D = ['LUNES', 'MARTES', 'MIÉRC.', 'JUEVES'].map(function (d, j) { return [d, v[j]]; }), alta = R(0, 1), srt = D.slice().sort(function (a, b) { return b[1] - a[1]; }), ok = alta ? srt[0] : srt[3];
      return { cons: '¿QUÉ DÍA LA BARRA ES <b>' + (alta ? 'MÁS ALTA' : 'MÁS CORTA') + '</b>?', html: barD(D, 4), ops: D.map(function (d) { return d[0]; }), ok: ok[0], ayuda: 'COMPARÁ LA ALTURA DE LAS BARRAS.', bien: '¡SÍ! EL ' + ok[0] + ' MEDÍA ' + ok[1] + ' CM.' }; });
  } };
  var AFIN = [['❓', 'PREGUNTA', '¿LA PLANTA BUSCA LA LUZ?'], ['💭', 'LO QUE CREÍA', 'CREO QUE SÍ, PORQUE ESTÁ TORCIDA'], ['📊', 'DATOS', 'GIRÉ LA MACETA 3 VECES: LAS 3 VECES VOLVIÓ HACIA LA VENTANA'], ['💡', 'CONCLUSIÓN', 'LAS PLANTAS CRECEN HACIA LA LUZ']];
  function afD(k) { return '<div style="max-width:300px;margin:0 auto;border:4px solid #7E57C2;border-radius:12px;background:#F3E5F5;padding:6px">' + AFIN.slice(0, k + 1).map(function (q, j) { return '<div style="background:#fff;border-radius:8px;margin:4px 0;padding:5px;text-align:left;font-size:13px;font-weight:700' + (j === k ? ';outline:3px solid #FFB300' : '') + '"><b style="color:#6A1B9A">' + q[0] + ' ' + q[1] + ':</b> ' + q[2] + '</div>'; }).join('') + '</div>'; }
  M.afiche_partes = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = AFIN.map(function (q, k) { return { vis: afD(k), txt: (k + 1) + '. <b>' + q[1] + '</b>: ' + q[2] + '.' }; });
      P.push({ vis: afD(3) + card('📣 CON EL AFICHE, NINA LES CUENTA A TODOS'), txt: 'LA <b>CONCLUSIÓN</b> VA AL FINAL: ES LO QUE NINA APRENDIÓ.' }); return P; });
  } };
  var AFX = [['«¿EL HIELO SE DERRITE MÁS RÁPIDO AL SOL?»', '❓ PREGUNTA'], ['«CREO QUE SÍ, PORQUE EL SOL CALIENTA»', '💭 LO QUE CREÍA'], ['«EL DEL SOL TARDÓ 10 MINUTOS; EL DE LA SOMBRA, 30»', '📊 DATOS'], ['«EL SOL HACE QUE EL HIELO SE DERRITA MÁS RÁPIDO»', '💡 CONCLUSIÓN'], ['«¿LA PLANTA SE SECA SIN AGUA?»', '❓ PREGUNTA'], ['«LA PLANTA SIN AGUA SE SECÓ EN 5 DÍAS»', '📊 DATOS'], ['«LAS PLANTAS NECESITAN AGUA PARA VIVIR»', '💡 CONCLUSIÓN']];
  M.afiche_partes_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = AFX[N.rot(AFX.length, u)]; return { cons: 'ESTO ESTÁ EN UN AFICHE: ' + q[0] + '. ¿QUÉ PARTE ES?', html: '<div class="md-emo">📋</div>', ops: ['❓ PREGUNTA', '💭 LO QUE CREÍA', '📊 DATOS', '💡 CONCLUSIÓN'], ok: q[1], ayuda: 'LA PREGUNTA LLEVA ¿?; LO QUE CREÍA DICE «CREO QUE»; LOS DATOS TIENEN NÚMEROS; LA CONCLUSIÓN ES LO QUE APRENDIMOS.', bien: '¡SÍ! ES ' + q[1].slice(q[1].indexOf(' ') + 1) + '.' }; });
  } };

  // ================= NATURALES 3.º · misión 2: clasificar seres vivos =================
  var ANI3 = { PALOMA: ['🕊️', 'VUELA', 'TIERRA', 1, 'SÍ'], MARIPOSA: ['🦋', 'VUELA', 'TIERRA', 0, 'SÍ'], PERRO: ['🐕', 'CAMINA', 'TIERRA', 1, 'NO'], HORMIGA: ['🐜', 'CAMINA', 'TIERRA', 0, 'NO'], PEZ: ['🐟', 'NADA', 'AGUA', 1, 'NO'], PULPO: ['🐙', 'NADA', 'AGUA', 0, 'NO'], VACA: ['🐄', 'CAMINA', 'TIERRA', 1, 'NO'], ARAÑA: ['🕷️', 'CAMINA', 'TIERRA', 0, 'NO'], BALLENA: ['🐋', 'NADA', 'AGUA', 1, 'NO'], CARACOL: ['🐌', 'SE ARRASTRA', 'TIERRA', 0, 'NO'], GALLINA: ['🐔', 'CAMINA', 'TIERRA', 1, 'SÍ'], ABEJA: ['🐝', 'VUELA', 'TIERRA', 0, 'SÍ'], LOMBRIZ: ['🪱', 'SE ARRASTRA', 'TIERRA', 0, 'NO'], CANGREJO: ['🦀', 'CAMINA', 'AGUA', 0, 'NO'], SERPIENTE: ['🐍', 'SE ARRASTRA', 'TIERRA', 1, 'NO'], MURCIÉLAGO: ['🦇', 'VUELA', 'TIERRA', 1, 'SÍ'] };
  var CRI3 = [['CÓMO SE MUEVE', 1, ['VUELA', 'CAMINA', 'NADA']], ['DÓNDE VIVE', 2, ['AGUA', 'TIERRA']], ['¿TIENE ALAS?', 4, ['SÍ', 'NO']]];
  var SEIS3 = ['PALOMA', 'PERRO', 'PEZ', 'MARIPOSA', 'HORMIGA', 'PULPO'];
  function grupos3(nn, c, k) { return '<div style="display:flex;gap:6px;justify-content:center;flex-wrap:wrap">' + c[2].map(function (g) { return '<div style="min-width:86px;border:3px solid #26A69A;border-radius:10px;background:#E0F2F1;padding:4px;text-align:center"><div style="font-weight:900;font-size:13px">' + g + '</div><div style="font-size:30px;min-height:38px">' + nn.slice(0, k).filter(function (n) { return ANI3[n][c[1]] === g; }).map(function (n) { return ANI3[n][0]; }).join('') + '</div></div>'; }).join('') + '</div>'; }
  M.criterio_cambia = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Criterio', CRI3.map(function (x, i) { return [i, x[0]]; }), 0), function (o) { var c = CRI3[+(o.c || 0)] || CRI3[0];
      var P = [{ vis: fila(SEIS3.map(function (n) { return ficha(ANI3[n][0], n); }).join('')), txt: 'NINA TIENE SEIS SERES VIVOS Y LOS QUIERE <b>CLASIFICAR</b>.' }, { vis: grupos3(SEIS3, c, 0) + card('🔎 CRITERIO: ' + c[0]), txt: 'ELIGE UN <b>CRITERIO</b>: ' + c[0] + '. ARMA UN GRUPO POR CADA RESPUESTA.' }];
      [2, 4, 6].forEach(function (k) { P.push({ vis: grupos3(SEIS3, c, k), txt: SEIS3.slice(k - 2, k).map(function (n) { return n + ': <b>' + ANI3[n][c[1]] + '</b>'; }).join(' · ') + '.' }); });
      P.push({ vis: grupos3(SEIS3, c, 6) + card('🔄 CON OTRO CRITERIO, LOS GRUPOS CAMBIAN'), txt: 'PROBÁ OTRO CRITERIO ARRIBA: ¡LOS MISMOS SERES VIVOS FORMAN <b>OTROS GRUPOS</b>!' }); return P; });
  } };
  M.criterio_cambia_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    cajas(el, api, function () { var c = CRI3[N.rot(CRI3.length, u)], nn = mezclar(Object.keys(ANI3)).slice(0, 6); return { tit: 'CRITERIO: ' + c[0], cajas: c[2], items: nn.map(function (n, i) { return { v: 'a' + i, t: ANI3[n][0] + ' ' + n, c: c[2].indexOf(ANI3[n][c[1]]) }; }).filter(function (x) { return x.c >= 0; }) }; }); otro(el);
  } };
  var GRU3 = [[['PALOMA', 'MARIPOSA', 'MURCIÉLAGO'], 'TODOS VUELAN'], [['PEZ', 'PULPO', 'BALLENA'], 'TODOS VIVEN EN EL AGUA'], [['LOMBRIZ', 'CARACOL', 'SERPIENTE'], 'TODOS SE ARRASTRAN'], [['ABEJA', 'MARIPOSA', 'PALOMA'], 'TODOS TIENEN ALAS'], [['PERRO', 'VACA', 'GALLINA'], 'TODOS CAMINAN']];
  M.agrupar_comun = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('g', 'Grupo', GRU3.map(function (x, i) { return [i, 'GRUPO ' + (i + 1)]; }), 0), function (o) { var g = GRU3[+(o.g || 0)] || GRU3[0];
      var P = [{ vis: fila(g[0].map(function (n) { return ficha(ANI3[n][0], n); }).join('')), txt: 'LEO ARMÓ ESTE GRUPO. ¿QUÉ <b>CRITERIO</b> USÓ? NINA LOS MIRA UNO POR UNO.' }];
      g[0].forEach(function (n, k) { P.push({ vis: fila(g[0].map(function (m, j) { return ficha(ANI3[m][0], m, j <= k ? 'on' : ''); }).join('')), txt: n + ': ' + ({ 'TODOS VUELAN': 'VUELA', 'TODOS VIVEN EN EL AGUA': 'VIVE EN EL AGUA', 'TODOS SE ARRASTRAN': 'SE ARRASTRA', 'TODOS TIENEN ALAS': 'TIENE ALAS', 'TODOS CAMINAN': 'CAMINA' })[g[1]] + '. ✅' }); });
      P.push({ vis: fila(g[0].map(function (m) { return ficha(ANI3[m][0], m, 'on'); }).join('')) + card('🔎 ' + g[1]), txt: 'LO QUE TIENEN <b>TODOS</b> EN COMÚN ES EL CRITERIO: ' + g[1] + '.' }); return P; });
  } };
  M.agrupar_comun_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var g = GRU3[N.rot(GRU3.length, u)], ot = mezclar(GRU3.filter(function (x) { return x !== g && !g[0].every(function (n) { return x[0].indexOf(n) >= 0 || ({ 'TODOS VUELAN': ANI3[n][1] === 'VUELA', 'TODOS VIVEN EN EL AGUA': ANI3[n][2] === 'AGUA', 'TODOS SE ARRASTRAN': ANI3[n][1] === 'SE ARRASTRA', 'TODOS TIENEN ALAS': ANI3[n][4] === 'SÍ', 'TODOS CAMINAN': ANI3[n][1] === 'CAMINA' })[x[1]]; }); })).slice(0, 2).map(function (x) { return x[1]; });
      return { cons: '¿QUÉ CRITERIO USÓ LEO PARA ARMAR ESTE GRUPO?', html: fila(g[0].map(function (n) { return ficha(ANI3[n][0], n); }).join('')), ops: mezclar([g[1]].concat(ot)), ok: g[1], ayuda: 'BUSCÁ LO QUE TIENEN LOS TRES, SIN QUE FALTE NINGUNO.', bien: '¡SÍ! ' + g[1] + '.' }; });
  } };
  var CLAV3 = { q1: ['¿TIENE PATAS?', 'q3', 'q2'], q2: ['¿VIVE EN EL AGUA?', 'PEZ', 'LOMBRIZ'], q3: ['¿TIENE 6 PATAS?', 'HORMIGA', 'q4'], q4: ['¿TIENE PLUMAS?', 'GALLINA', 'PERRO'] };
  function camino3(a) { var r = [], q = 'q1'; while (CLAV3[q]) { var c = CLAV3[q], si = (function (n) { return n === a || (CLAV3[n] && camino3.sub(n, a)); })(c[1]); r.push([c[0], si ? 'SÍ' : 'NO']); q = si ? c[1] : c[2]; } return r; }
  camino3.sub = function (q, a) { var c = CLAV3[q]; return c[1] === a || c[2] === a || (CLAV3[c[1]] && camino3.sub(c[1], a)) || (CLAV3[c[2]] && camino3.sub(c[2], a)); };
  var HOJ3 = ['PEZ', 'LOMBRIZ', 'HORMIGA', 'GALLINA', 'PERRO'];
  function claveD3(a, k) { var c = camino3(a); return '<div style="max-width:320px;margin:0 auto">' + c.slice(0, k).map(function (x, j) { return '<div style="background:#fff;border:3px solid ' + (j === k - 1 ? '#FFB300' : '#90A4AE') + ';border-radius:10px;padding:5px 8px;margin:4px 0;font-weight:800;font-size:15px;display:flex;justify-content:space-between"><span>' + (j + 1) + '. ' + x[0] + '</span><span style="color:' + (x[1] === 'SÍ' ? '#2E7D32' : '#C62828') + '">' + x[1] + '</span></div>'; }).join('') + '</div>'; }
  M.clave_dico = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Ser vivo', HOJ3.map(function (x) { return [x, ANI3[x][0] + ' ' + x]; }), 'HORMIGA'), function (o) { var a = HOJ3.indexOf(o.a) >= 0 ? o.a : 'HORMIGA', c = camino3(a);
      var P = [{ vis: '<div class="md-emo">❔</div>' + card('NINA ENCONTRÓ UN SER VIVO. ¿QUÉ ES?'), txt: 'NINA USA UNA <b>CLAVE</b>: PREGUNTAS DE SÍ O NO, UNA DETRÁS DE OTRA.' }];
      c.forEach(function (x, k) { P.push({ vis: claveD3(a, k + 1), txt: 'PREGUNTA ' + (k + 1) + ': ' + x[0] + ' <b>' + x[1] + '</b>. ' + (k < c.length - 1 ? 'SIGUE A LA PRÓXIMA PREGUNTA.' : 'ESA RESPUESTA LLEVA AL NOMBRE.') }); });
      P.push({ vis: claveD3(a, c.length) + '<div class="md-emo">' + ANI3[a][0] + '</div>' + card('🔑 ¡ES ' + (a === 'PEZ' || a === 'PERRO' ? 'UN ' : 'UNA ') + a + '!'), txt: 'SIGUIENDO LA CLAVE, NINA LLEGA AL NOMBRE: <b>' + a + '</b>.' }); return P; });
  } };
  M.clave_dico_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var a = HOJ3[N.rot(HOJ3.length, u)]; return { cons: 'NINA RESPONDIÓ ASÍ LA CLAVE. ¿A QUÉ SER VIVO LLEGÓ?', html: claveD3(a, 9), ops: mezclar([a].concat(mezclar(HOJ3.filter(function (x) { return x !== a; })).slice(0, 2))).map(function (x) { return ANI3[x][0] + ' ' + x; }), ok: ANI3[a][0] + ' ' + a, ayuda: 'LEÉ CADA RESPUESTA Y PENSÁ QUÉ SER VIVO RESPONDE IGUAL.', bien: '¡SÍ! ' + a + '.' }; });
  } };
  var PAR3 = [['PALOMA', 'PERRO', '¿TIENE PLUMAS?'], ['HORMIGA', 'ARAÑA', '¿TIENE 6 PATAS?'], ['PEZ', 'LOMBRIZ', '¿VIVE EN EL AGUA?'], ['ABEJA', 'HORMIGA', '¿TIENE ALAS?'], ['CARACOL', 'LOMBRIZ', '¿TIENE CARACOL?']];
  var MAL3 = ['¿ES UN SER VIVO?', '¿RESPIRA?', '¿SE ALIMENTA?'];
  M.clave_pregunta = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('p', 'Pareja', PAR3.map(function (x, i) { return [i, x[0] + ' Y ' + x[1]]; }), 0), function (o) { var q = PAR3[+(o.p || 0)] || PAR3[0], fa = function (x, y) { return fila(ficha(ANI3[q[0]][0], q[0] + (x ? ': ' + x : '')) + ficha(ANI3[q[1]][0], q[1] + (y ? ': ' + y : ''))); };
      return [{ vis: fa(), txt: 'PARA ARMAR UNA CLAVE, NINA BUSCA UNA PREGUNTA QUE <b>SEPARE</b> A ESTOS DOS.' },
        { vis: fa('SÍ', 'SÍ') + card('❌ ' + MAL3[0]), txt: 'PRUEBA: ' + MAL3[0] + ' LOS DOS DICEN <b>SÍ</b>. ESA PREGUNTA NO LOS SEPARA.' },
        { vis: fa('SÍ', 'NO') + card('✅ ' + q[2]), txt: 'PRUEBA: ' + q[2] + ' ' + q[0] + ' DICE <b>SÍ</b> Y ' + q[1] + ' DICE <b>NO</b>.' },
        { vis: fa('SÍ', 'NO') + card('🔑 UNA BUENA PREGUNTA: UNO DICE SÍ Y EL OTRO NO'), txt: '¡ESA SIRVE! UNA BUENA PREGUNTA DE CLAVE TIENE <b>RESPUESTAS DISTINTAS</b>.' }]; });
  } };
  M.clave_pregunta_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = PAR3[N.rot(PAR3.length, u)]; return { cons: '¿QUÉ PREGUNTA SEPARA A ' + q[0] + ' DE ' + q[1] + '?', html: fila(ficha(ANI3[q[0]][0], q[0]) + ficha(ANI3[q[1]][0], q[1])), ops: mezclar([q[2]].concat(mezclar(MAL3).slice(0, 2))), ok: q[2], ayuda: 'BUSCÁ LA PREGUNTA QUE UNO RESPONDE SÍ Y EL OTRO NO.', bien: '¡SÍ! ' + q[0] + ' DICE SÍ Y ' + q[1] + ' DICE NO.' }; });
  } };
  function espinaD(k) { var s = '<svg viewBox="0 0 300 90" class="md-svg" style="max-width:300px"><circle cx="34" cy="45" r="22" fill="#ECEFF1" stroke="#78909C" stroke-width="3"/>';
    for (var i = 0; i < 9; i++) s += '<rect x="' + (62 + i * 25) + '" y="36" width="20" height="18" rx="5" fill="' + (k ? '#FFE082' : '#ECEFF1') + '" stroke="#78909C" stroke-width="3"/>';
    return s + (k ? '<text x="170" y="84" font-size="14" font-weight="900" text-anchor="middle" fill="#E65100">COLUMNA VERTEBRAL</text>' : '') + '</svg>'; }
  var VERT3 = ['PERRO', 'PEZ', 'GALLINA', 'SERPIENTE', 'BALLENA'];
  M.esqueleto_vert = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Animal', VERT3.map(function (x) { return [x, ANI3[x][0] + ' ' + x]; }), 'PERRO'), function (o) { var a = VERT3.indexOf(o.a) >= 0 ? o.a : 'PERRO';
      return [{ vis: '<div class="md-emo">' + ANI3[a][0] + '</div>', txt: 'POR FUERA VEMOS ' + (a === 'PERRO' || a === 'PEZ' ? 'AL ' : 'A LA ') + a + '. ¿QUÉ TIENE <b>POR DENTRO</b>?' },
        { vis: '<div class="md-emo">' + ANI3[a][0] + '🦴</div>' + espinaD(0), txt: 'POR DENTRO TIENE <b>HUESOS</b>: SU ESQUELETO SOSTIENE EL CUERPO.' },
        { vis: '<div class="md-emo">' + ANI3[a][0] + '🦴</div>' + espinaD(1), txt: 'A LO LARGO DE LA ESPALDA TIENE UNA FILA DE HUESITOS: LA <b>COLUMNA VERTEBRAL</b>.' },
        { vis: espinaD(1) + card('🦴 ' + a + ': VERTEBRADO'), txt: 'LOS ANIMALES CON COLUMNA VERTEBRAL SON <b>VERTEBRADOS</b>.' },
        { vis: fila(['LOMBRIZ', 'MARIPOSA', 'CARACOL'].map(function (n) { return ficha(ANI3[n][0], n); }).join('')) + card('🚫🦴 SIN HUESOS: INVERTEBRADOS'), txt: 'LOS QUE NO TIENEN HUESOS NI COLUMNA SON <b>INVERTEBRADOS</b>.' }]; });
  } };
  M.esqueleto_vert_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var K = Object.keys(ANI3), it = mezclar(K.filter(function (n) { return ANI3[n][3]; })).slice(0, 3).concat(mezclar(K.filter(function (n) { return !ANI3[n][3]; })).slice(0, 3)); return { tit: '¿VERTEBRADO O INVERTEBRADO?', cajas: ['🦴 VERTEBRADO', '🚫 INVERTEBRADO'], items: mezclar(it).map(function (n, i) { return { v: 'v' + i, t: ANI3[n][0] + ' ' + n, c: ANI3[n][3] ? 0 : 1 }; }) }; }); otro(el);
  } };
  var SOS3 = [['LOMBRIZ', '🫧 CUERPO BLANDO', 'SU CUERPO ES <b>BLANDO</b>: NO TIENE NADA DURO'], ['PULPO', '🫧 CUERPO BLANDO', 'ES <b>BLANDO</b>: POR ESO PASA POR LUGARES CHIQUITOS'], ['CARACOL', '🐚 CAPARAZÓN', 'SE PROTEGE CON UN <b>CAPARAZÓN</b> QUE LLEVA ENCIMA'], ['HORMIGA', '🛡️ CUBIERTA DURA', 'TIENE UNA <b>CUBIERTA DURA</b> POR FUERA, COMO UNA ARMADURA'], ['ARAÑA', '🛡️ CUBIERTA DURA', 'TIENE UNA <b>CUBIERTA DURA</b> POR FUERA Y 8 PATAS']];
  M.invert_sosten = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var E = [SOS3[0], SOS3[2], SOS3[3]], P = [{ vis: fila(E.map(function (x) { return ficha(ANI3[x[0]][0], x[0]); }).join('')), txt: 'LOS <b>INVERTEBRADOS</b> NO TIENEN HUESOS. ¿CÓMO SE SOSTIENEN Y SE PROTEGEN?' }];
      E.forEach(function (x, k) { P.push({ vis: fila(E.map(function (y, j) { return ficha(ANI3[y[0]][0], j <= k ? y[1] : y[0], j === k ? 'on' : ''); }).join('')), txt: x[0] + ': ' + x[2] + '.' }); });
      P.push({ vis: fila(E.map(function (y) { return ficha(ANI3[y[0]][0], y[1]); }).join('')) + card('🚫🦴 NINGUNO TIENE COLUMNA VERTEBRAL'), txt: 'SON DISTINTOS, PERO <b>NINGUNO</b> TIENE HUESOS POR DENTRO.' }); return P; });
  } };
  M.invert_sosten_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = SOS3[N.rot(SOS3.length, u)]; return { cons: '¿CÓMO SE PROTEGE ' + (q[0] === 'PULPO' || q[0] === 'CARACOL' ? 'EL ' : 'LA ') + q[0] + '?', html: '<div class="md-emo">' + ANI3[q[0]][0] + '</div>', ops: ['🫧 CUERPO BLANDO', '🐚 CAPARAZÓN', '🛡️ CUBIERTA DURA'], ok: q[1], ayuda: 'NINGUNO TIENE HUESOS: PENSÁ SI ES BLANDO, SI LLEVA UNA CASITA O SI TIENE UNA ARMADURA POR FUERA.', bien: '¡SÍ! ' + q[1].slice(q[1].indexOf(' ') + 1) + '.' }; });
  } };
  function cuadroN3(c, nn, k, mal) { return '<table style="margin:0 auto;border-collapse:collapse;background:#fff;font-weight:800"><tr>' + c[2].map(function (g) { return '<th style="border:3px solid #455A64;padding:5px 10px;background:#B2DFDB;font-size:14px">' + g + '</th>'; }).join('') + '</tr><tr>' + c[2].map(function (g) { return '<td style="border:3px solid #455A64;padding:5px;vertical-align:top;min-width:80px;text-align:center;font-size:13px">' + nn.slice(0, k).filter(function (n) { var v = ANI3[n][c[1]]; if (n === mal) v = c[2].filter(function (x) { return x !== v; })[0]; return v === g; }).map(function (n) { return '<div>' + ANI3[n][0] + ' ' + n + '</div>'; }).join('') + '</td>'; }).join('') + '</tr></table>'; }
  var CUA3 = [['DÓNDE VIVE', 2, ['AGUA', 'TIERRA']], ['¿TIENE HUESOS?', 5, ['VERTEBRADO', 'INVERTEBRADO']]];
  function cri3(i) { return CUA3[i]; }
  Object.keys(ANI3).forEach(function (n) { ANI3[n][5] = ANI3[n][3] ? 'VERTEBRADO' : 'INVERTEBRADO'; });
  var MIS3 = ['BALLENA', 'ARAÑA', 'PALOMA', 'CANGREJO', 'VACA', 'PULPO'];
  M.mi_cuadro = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Criterio', [[0, 'DÓNDE VIVE'], [1, 'VERTEBRADO O NO']], 0), function (o) { var c = cri3(+(o.c || 0));
      var P = [{ vis: fila(MIS3.map(function (n) { return ficha(ANI3[n][0], n); }).join('')), txt: '1. NINA ELIGE LOS SERES VIVOS QUE VA A CLASIFICAR.' }, { vis: card('🔎 CRITERIO: ' + (c[2][0] === 'AGUA' ? 'DÓNDE VIVE' : 'VERTEBRADO O INVERTEBRADO')), txt: '2. ELIGE <b>UN SOLO CRITERIO</b>.' }, { vis: cuadroN3(c, MIS3, 0), txt: '3. ARMA UN <b>CUADRO</b> CON UNA COLUMNA POR GRUPO, CADA UNA CON SU NOMBRE.' }];
      [2, 4, 6].forEach(function (k) { P.push({ vis: cuadroN3(c, MIS3, k), txt: '4. UBICA A ' + MIS3.slice(k - 2, k).join(' Y A ') + ' EN SU COLUMNA.' }); });
      P.push({ vis: cuadroN3(c, MIS3, 6) + card('✅ CADA SER VIVO, EN UN SOLO GRUPO'), txt: '¡LISTO! CADA SER VIVO QUEDÓ EN <b>UN SOLO GRUPO</b>.' }); return P; });
  } };
  M.mi_cuadro_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var c = cri3(N.rot(2, u)), n = pick(Object.keys(ANI3).filter(function (x) { return MIS3.indexOf(x) < 0; })); return { cons: '¿EN QUÉ COLUMNA VA ' + (/^(PERRO|PEZ|PULPO|CARACOL|CANGREJO|MURCIÉLAGO)$/.test(n) ? 'EL ' : 'LA ') + n + '?', html: '<div class="md-emo">' + ANI3[n][0] + '</div>' + cuadroN3(c, MIS3, 6), ops: c[2], ok: ANI3[n][c[1]], ayuda: 'MIRÁ EL NOMBRE DE CADA COLUMNA Y PENSÁ CÓMO ES ESE SER VIVO.', bien: '¡SÍ! VA EN ' + ANI3[n][c[1]] + '.' }; });
  } };
  M.revisar_cuadro = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var c = cri3(0), nn = ['PEZ', 'VACA', 'PULPO', 'HORMIGA'], mal = 'PULPO';
      var P = [{ vis: cuadroN3(c, nn, 4, mal), txt: 'LEO ARMÓ ESTE CUADRO. NINA LO <b>REVISA</b> UNO POR UNO.' }];
      nn.forEach(function (n) { P.push({ vis: cuadroN3(c, nn, 4, mal) + card((n === mal ? '❌ ' : '✅ ') + ANI3[n][0] + ' ' + n + (n === mal ? ': ¡VIVE EN EL AGUA!' : ': BIEN UBICADO')), txt: n + ' VIVE EN ' + (ANI3[n][2] === 'AGUA' ? 'EL AGUA' : 'LA TIERRA') + (n === mal ? ', PERO ESTÁ EN «TIERRA». <b>¡ERROR!</b>' : ': ESTÁ BIEN.') }); });
      P.push({ vis: cuadroN3(c, nn, 4) + card('🔧 NINA LO PASA A SU COLUMNA'), txt: 'NINA MUEVE AL PULPO A <b>AGUA</b>. AHORA TODOS CUMPLEN EL CRITERIO.' }); return P; });
  } };
  M.revisar_cuadro_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var c = cri3(N.rot(2, u)), K = Object.keys(ANI3), nn = mezclar(K.filter(function (x) { return ANI3[x][c[1]] === c[2][0]; })).slice(0, 2).concat(mezclar(K.filter(function (x) { return ANI3[x][c[1]] === c[2][1]; })).slice(0, 2)), mal = pick(nn);
      return { cons: 'UN SER VIVO ESTÁ EN EL <b>GRUPO EQUIVOCADO</b>. ¿CUÁL ES?', html: cuadroN3(c, nn, 4, mal), ops: mezclar(nn.slice()).map(function (n) { return ANI3[n][0] + ' ' + n; }), ok: ANI3[mal][0] + ' ' + mal, ayuda: 'REVISÁ UNO POR UNO: ¿CUMPLE EL NOMBRE DE SU COLUMNA?', bien: '¡SÍ! ' + mal + ' VA EN ' + ANI3[mal][c[1]] + '.' }; });
  } };

  // ================= NATURALES 3.º · misión 3: peces, anfibios y reptiles =================
  function pezD3(k, on) { var c = function (i) { return on === i ? '#FF7043' : '#4FC3F7'; }, s = '<svg viewBox="0 0 300 170" class="md-svg" style="max-width:300px"><rect x="0" y="0" width="300" height="170" rx="14" fill="#E1F5FE"/>';
    s += '<ellipse cx="140" cy="85" rx="85" ry="45" fill="' + c(0) + '" stroke="#0277BD" stroke-width="3"/><circle cx="90" cy="75" r="7" fill="#fff"/><circle cx="90" cy="75" r="3.5" fill="#000"/>';
    if (k >= 1) for (var i = 0; i < 4; i++) for (var j = 0; j < 2; j++) s += '<path d="M' + (130 + i * 20) + ' ' + (70 + j * 22) + ' q10 10 0 20" fill="none" stroke="' + (on === 1 ? '#BF360C' : '#0277BD') + '" stroke-width="2.5"/>';
    if (k >= 2) s += '<path d="M150 42 L175 15 L190 45 Z" fill="' + c(2) + '" stroke="#0277BD" stroke-width="3"/><path d="M140 125 L160 152 L175 122 Z" fill="' + c(2) + '" stroke="#0277BD" stroke-width="3"/><path d="M222 85 L270 50 L270 120 Z" fill="' + c(2) + '" stroke="#0277BD" stroke-width="3"/>';
    if (k >= 3) s += '<path d="M108 62 q14 23 0 46" fill="none" stroke="' + (on === 3 ? '#C62828' : '#01579B') + '" stroke-width="' + (on === 3 ? 6 : 4) + '"/>';
    return s + '</svg>'; }
  var PPZ3 = [['🐟', 'CUERPO', 'ALARGADO Y LISO, PARA MOVERSE FÁCIL EN EL AGUA', 'TIENE FORMA ALARGADA PARA CORTAR EL AGUA'], ['🔷', 'ESCAMAS', 'PLAQUITAS QUE CUBREN Y PROTEGEN SU PIEL', 'SON PLAQUITAS QUE CUBREN LA PIEL'], ['🪭', 'ALETAS', 'LAS MUEVE PARA NADAR Y DOBLAR', 'LAS MUEVE PARA NADAR'], ['🫧', 'BRANQUIAS', 'ESTÁN A LOS COSTADOS DE LA CABEZA: SIRVEN PARA RESPIRAR', 'SIRVEN PARA RESPIRAR DENTRO DEL AGUA']];
  M.pez_partes = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = PPZ3.map(function (q, k) { return { vis: pezD3(k, k), txt: (k + 1) + '. <b>' + q[1] + '</b>: ' + q[2] + '.' }; });
      P.push({ vis: pezD3(3) + card('🐟 LOS PECES SON VERTEBRADOS QUE VIVEN EN EL AGUA'), txt: 'EL PEZ TIENE ESPINAS POR DENTRO: SON SUS <b>HUESOS</b>. ES UN VERTEBRADO.' }); return P; });
  } };
  M.pez_partes_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(PPZ3.length, u), q = PPZ3[k]; return { cons: 'PISTA: «' + q[3] + '». ¿QUÉ PARTE DEL PEZ ES?', html: pezD3(3), ops: PPZ3.map(function (x) { return x[0] + ' ' + x[1]; }), ok: q[0] + ' ' + q[1], ayuda: 'CUERPO, ESCAMAS, ALETAS Y BRANQUIAS: PENSÁ PARA QUÉ SIRVE CADA UNA.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };
  function branqD3(k) { var s = '<svg viewBox="0 0 300 170" class="md-svg" style="max-width:300px"><rect x="0" y="0" width="300" height="170" rx="14" fill="#E1F5FE"/><ellipse cx="160" cy="85" rx="85" ry="45" fill="#4FC3F7" stroke="#0277BD" stroke-width="3"/><path d="M242 85 L285 55 L285 115 Z" fill="#4FC3F7" stroke="#0277BD" stroke-width="3"/><circle cx="105" cy="72" r="6" fill="#fff"/><circle cx="105" cy="72" r="3" fill="#000"/><path d="M128 62 q14 23 0 46" fill="none" stroke="#01579B" stroke-width="5"/>';
    if (k >= 1) s += '<path d="M10 95 L72 95" stroke="#1565C0" stroke-width="5" marker-end="url(#fb3)"/><text x="14" y="85" font-size="12" font-weight="900" fill="#1565C0">AGUA</text>';
    if (k >= 2) s += '<path d="M80 95 Q105 100 124 90" stroke="#1565C0" stroke-width="5" fill="none"/><circle cx="128" cy="85" r="16" fill="none" stroke="#FFB300" stroke-width="4"/>';
    if (k >= 3) s += '<text x="132" y="45" font-size="22">🫧</text><text x="150" y="38" font-size="11" font-weight="900" fill="#E65100">TOMA EL OXÍGENO</text>';
    if (k >= 4) s += '<path d="M138 108 Q150 140 180 152" stroke="#1565C0" stroke-width="5" fill="none" marker-end="url(#fb3)"/><text x="186" y="160" font-size="12" font-weight="900" fill="#1565C0">SALE</text>';
    return s + '<defs><marker id="fb3" markerWidth="8" markerHeight="8" refX="5" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#1565C0"/></marker></defs></svg>'; }
  var BRQ3 = ['💧 EL AGUA ENTRA POR LA BOCA', '🫧 PASA POR LAS BRANQUIAS', '🟠 LAS BRANQUIAS TOMAN EL OXÍGENO', '↘️ EL AGUA SALE POR LOS COSTADOS'];
  M.branquias_agua = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: branqD3(0), txt: 'LOS PECES NO SALEN A RESPIRAR AIRE. ¿CÓMO <b>RESPIRAN</b> DEBAJO DEL AGUA?' }];
      BRQ3.forEach(function (q, k) { P.push({ vis: branqD3(k + 1), txt: (k + 1) + '. ' + q.slice(q.indexOf(' ') + 1) + '.' }); });
      P.push({ vis: branqD3(4) + card('🫧 LAS BRANQUIAS SACAN EL OXÍGENO DEL AGUA'), txt: 'POR ESO, SI UN PEZ SALE DEL AGUA, <b>NO PUEDE RESPIRAR</b>.' }); return P; });
  } };
  M.branquias_agua_x = { tipo: 'ejercicio', render: function (el, p, api) {
    ordenar(el, api, function () { return { cons: 'ORDENÁ CÓMO RESPIRA EL PEZ.', items: BRQ3.slice(), bien: '¡MUY BIEN! ASÍ RESPIRA CON SUS BRANQUIAS.' }; });
  } };
  var MET3 = [['🥚', 'HUEVOS', 'LA RANA PONE MUCHOS HUEVOS EN EL AGUA, PEGADITOS COMO GELATINA'], ['〰️', 'RENACUAJO', 'NACE EL <b>RENACUAJO</b>: TIENE COLA, NO TIENE PATAS Y RESPIRA CON BRANQUIAS'], ['🦵', 'LE SALEN PATAS', 'LE CRECEN LAS <b>PATAS</b> DE ATRÁS Y DESPUÉS LAS DE ADELANTE'], ['🐸', 'RANITA', 'SE ACHICA LA COLA Y EMPIEZA A RESPIRAR CON <b>PULMONES</b>'], ['🐸', 'RANA ADULTA', 'YA NO TIENE COLA: SALTA EN LA TIERRA Y NADA EN EL AGUA']];
  function metD3(k) { return '<div style="display:flex;gap:4px;justify-content:center;flex-wrap:wrap">' + MET3.slice(0, k + 1).map(function (q, j) { return '<div style="text-align:center;border:3px solid ' + (j === k ? '#FFB300' : '#81C784') + ';border-radius:10px;background:#F1F8E9;padding:3px 5px;min-width:60px"><div style="font-size:' + (j === 1 ? 22 : 18 + j * 4) + 'px">' + (j === 1 ? '⚫〰' : j === 2 ? '⚫〰🦵' : q[0]) + '</div><div style="font-size:11px;font-weight:900">' + q[1] + '</div></div>' + (j < k ? '<b style="align-self:center">→</b>' : ''); }).join('') + '</div>'; }
  M.metamorfosis_rana = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = MET3.map(function (q, k) { return { vis: metD3(k), txt: (k + 1) + '. ' + q[2] + '.' }; });
      P.push({ vis: metD3(4) + card('🔄 LA RANA CAMBIA MUCHO MIENTRAS CRECE'), txt: 'ESTE GRAN CAMBIO SE LLAMA <b>METAMORFOSIS</b>.' }); return P; });
  } };
  M.metamorfosis_rana_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(4, u); return { cons: '¿QUÉ VIENE DESPUÉS DE <b>' + MET3[k][1] + '</b>?', html: metD3(k), ops: mezclar([MET3[k + 1]].concat(mezclar(MET3.filter(function (x, j) { return j !== k && j !== k + 1; })).slice(0, 2))).map(function (x) { return x[0] + ' ' + x[1]; }), ok: MET3[k + 1][0] + ' ' + MET3[k + 1][1], ayuda: 'HUEVOS → RENACUAJO → LE SALEN PATAS → RANITA → RANA ADULTA.', bien: '¡SÍ! ' + MET3[k + 1][1] + '.' }; });
  } };
  var DV3 = [['RENACUAJO', '〰️', 'EN EL AGUA', 'CON BRANQUIAS', 'CON COLA Y SIN PATAS'], ['RANA ADULTA', '🐸', 'EN EL AGUA Y EN LA TIERRA', 'CON PULMONES Y CON LA PIEL', 'CON 4 PATAS Y SIN COLA']];
  M.doble_vida = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var col = function (k, n) { return '<div style="display:flex;gap:8px;justify-content:center">' + DV3.map(function (d) { return '<div style="flex:1;max-width:150px;border:3px solid #43A047;border-radius:12px;background:#E8F5E9;padding:5px;text-align:center"><div style="font-size:30px">' + d[1] + '</div><div style="font-weight:900;font-size:13px">' + d[0] + '</div>' + [['🏠', 2], ['🫁', 3], ['🦵', 4]].slice(0, n).map(function (x) { return '<div style="font-size:12px;font-weight:700;background:#fff;border-radius:6px;margin-top:3px;padding:2px">' + x[0] + ' ' + d[x[1]] + '</div>'; }).join('') + '</div>'; }).join('') + '</div>'; };
      return [{ vis: col(0, 0), txt: 'LA RANA ES UN <b>ANFIBIO</b>. LA PALABRA QUIERE DECIR «DOBLE VIDA».' },
        { vis: col(0, 1), txt: 'DÓNDE VIVE: EL RENACUAJO, <b>EN EL AGUA</b>; LA ADULTA, EN EL AGUA Y EN LA TIERRA.' },
        { vis: col(0, 2), txt: 'CÓMO RESPIRA: EL RENACUAJO, CON <b>BRANQUIAS</b>; LA ADULTA, CON <b>PULMONES</b> Y CON SU PIEL.' },
        { vis: col(0, 3), txt: 'CÓMO ES: EL RENACUAJO TIENE COLA; LA ADULTA TIENE CUATRO PATAS.' },
        { vis: col(0, 3) + card('💧 SU PIEL ES HÚMEDA Y NO TIENE ESCAMAS'), txt: 'LOS ANFIBIOS TIENEN LA PIEL <b>HÚMEDA</b>: POR ESO VIVEN CERCA DEL AGUA.' }]; });
  } };
  M.doble_vida_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, Q = [[0, 2, '¿DÓNDE VIVE'], [0, 3, '¿CON QUÉ RESPIRA'], [1, 2, '¿DÓNDE VIVE'], [1, 3, '¿CON QUÉ RESPIRA'], [0, 4, '¿CÓMO ES'], [1, 4, '¿CÓMO ES']];
    elegir(el, api, function () { var q = Q[N.rot(Q.length, u)], d = DV3[q[0]], o = DV3[1 - q[0]]; return { cons: q[2] + (q[0] ? ' LA RANA ADULTA' : ' EL RENACUAJO') + '?', html: '<div class="md-emo">' + d[1] + '</div>', ops: mezclar([d[q[1]], o[q[1]]]), ok: d[q[1]], ayuda: 'EL RENACUAJO VIVE COMO UN PEZ; LA ADULTA, EN EL AGUA Y EN LA TIERRA.', bien: '¡SÍ! ' + d[q[1]] + '.' }; });
  } };
  var REP3 = [['LAGARTO', '🦎', 'CAMINA CON SUS <b>PATAS CORTAS</b>, CASI ARRASTRANDO LA PANZA'], ['SERPIENTE', '🐍', 'NO TIENE PATAS: SE MUEVE <b>ARRASTRÁNDOSE</b>'], ['TORTUGA', '🐢', 'SU CUERPO ESTÁ PROTEGIDO POR UN <b>CAPARAZÓN</b> DURO'], ['YACARÉ', '🐊', 'NADA EN LOS RÍOS Y TAMBIÉN SALE A LA ORILLA']];
  M.reptil_piel = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('r', 'Reptil', REP3.map(function (x, i) { return [i, x[1] + ' ' + x[0]]; }), 0), function (o) { var r = REP3[+(o.r || 0)] || REP3[0];
      return [{ vis: '<div class="md-emo">' + r[1] + '</div>', txt: (r[0] === 'SERPIENTE' || r[0] === 'TORTUGA' ? 'LA ' : 'EL ') + r[0] + ' ES UN <b>REPTIL</b>. MIREMOS CÓMO ES.' },
        { vis: '<div class="md-emo">' + r[1] + '</div>' + fila(ficha('🛡️', 'PIEL SECA CON ESCAMAS', 'on')), txt: 'SU PIEL ES <b>SECA</b> Y ESTÁ CUBIERTA DE <b>ESCAMAS</b> DURAS.' },
        { vis: '<div class="md-emo">' + r[1] + '</div>' + fila(ficha('🛡️', 'PIEL SECA CON ESCAMAS') + ficha('🫁', 'PULMONES', 'on')), txt: 'RESPIRA AIRE CON <b>PULMONES</b>, AUNQUE ESTÉ EN EL AGUA.' },
        { vis: '<div class="md-emo">' + r[1] + '</div>' + fila(ficha('🛡️', 'PIEL SECA CON ESCAMAS') + ficha('🫁', 'PULMONES') + ficha('🐾', 'CÓMO SE MUEVE', 'on')), txt: r[2] + '.' },
        { vis: fila(REP3.map(function (x) { return ficha(x[1], x[0]); }).join('')) + card('🛡️ REPTILES: PIEL SECA CON ESCAMAS'), txt: 'LAGARTOS, SERPIENTES, TORTUGAS Y YACARÉS SON <b>REPTILES</b>: TODOS VERTEBRADOS.' }]; });
  } };
  var RX3 = [['🦎 LAGARTO', 0], ['🐍 SERPIENTE', 0], ['🐢 TORTUGA', 0], ['🐊 YACARÉ', 0], ['🦎 IGUANA', 0], ['🐸 RANA', 1], ['🐟 PEZ', 1], ['🐸 SAPO', 1], ['🐔 GALLINA', 1], ['🐠 MOJARRA', 1]];
  M.reptil_piel_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(RX3.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(RX3.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿ES UN REPTIL? PENSÁ EN SU PIEL.', cajas: ['🛡️ REPTIL', '❌ NO ES REPTIL'], items: mezclar(it).map(function (x, i) { return { v: 'r' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  var SOL3 = [['🌅', 'A LA MAÑANA HACE FRÍO', 'EL LAGARTO ESTÁ FRÍO Y SE MUEVE <b>LENTO</b>', '🐢 SE MUEVE LENTO'], ['☀️', 'SALE EL SOL', 'SE PONE AL <b>SOL</b> PARA CALENTAR SU CUERPO', '☀️ SE PONE AL SOL'], ['🏃', 'YA ESTÁ CALENTITO', 'AHORA SE MUEVE <b>RÁPIDO</b> Y SALE A BUSCAR COMIDA', '🏃 SE MUEVE RÁPIDO'], ['🌳', 'AL MEDIODÍA HACE MUCHO CALOR', 'BUSCA LA <b>SOMBRA</b> PARA NO CALENTARSE DEMASIADO', '🌳 BUSCA LA SOMBRA']];
  M.reptil_sol = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🦎</div>', txt: 'LOS REPTILES NO PRODUCEN SU PROPIO CALOR: SU CUERPO ESTÁ <b>FRÍO O CALIENTE</b> SEGÚN EL LUGAR.' }];
      SOL3.forEach(function (q, k) { P.push({ vis: fila(SOL3.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')) + card('🦎 ' + q[2].replace(/<\/?b>/g, '')), txt: q[1] + ': ' + q[2] + '.' }); });
      P.push({ vis: '<div class="md-emo">🐢🥚</div>' + card('🥚 PONEN HUEVOS CON CÁSCARA, EN LA TIERRA'), txt: 'Y PARA TENER CRÍAS, PONEN <b>HUEVOS CON CÁSCARA</b> ENTERRADOS EN LA TIERRA O LA ARENA.' }); return P; });
  } };
  M.reptil_sol_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = SOL3[N.rot(SOL3.length, u)]; return { cons: q[0] + ' ' + q[1] + '. ¿QUÉ HACE EL LAGARTO?', html: '<div class="md-emo">🦎</div>', ops: mezclar(SOL3.map(function (x) { return x[3]; })), ok: q[3], ayuda: 'SU CUERPO ESTÁ COMO EL LUGAR: CON FRÍO VA LENTO; PARA CALENTARSE, SOL; CON MUCHO CALOR, SOMBRA.', bien: '¡SÍ! ' + q[3].slice(q[3].indexOf(' ') + 1) + '.' }; });
  } };
  var CT3 = [['🐟', 'PECES', 'EN EL AGUA', 'BRANQUIAS', 'CON ESCAMAS'], ['🐸', 'ANFIBIOS', 'AGUA Y TIERRA', 'PULMONES Y PIEL', 'HÚMEDA, SIN ESCAMAS'], ['🦎', 'REPTILES', 'MÁS EN LA TIERRA', 'PULMONES', 'SECA, CON ESCAMAS']];
  function ctD3(k, on) { var cab = ['', '🏠 VIVE', '🫁 RESPIRA', '🧴 PIEL']; return '<table style="margin:0 auto;border-collapse:collapse;background:#fff;font-weight:800;font-size:12px"><tr>' + cab.map(function (c) { return '<th style="border:3px solid #455A64;padding:4px 6px;background:#C8E6C9">' + c + '</th>'; }).join('') + '</tr>' + CT3.map(function (r, i) { return '<tr><td style="border:3px solid #455A64;padding:4px 6px;font-size:13px">' + r[0] + ' ' + r[1] + '</td>' + [2, 3, 4].map(function (c, j) { var n = j * 3 + i; return '<td style="border:3px solid #455A64;padding:4px 6px' + (n === on ? ';background:#FFF59D' : '') + '">' + (n < k ? r[c] : '') + '</td>'; }).join('') + '</tr>'; }).join('') + '</table>'; }
  M.cuadro_tres = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: ctD3(0), txt: 'NINA ARMA UN <b>CUADRO</b> PARA COMPARAR LOS TRES GRUPOS.' }], C = ['DÓNDE VIVEN', 'CÓMO RESPIRAN', 'CÓMO ES SU PIEL'];
      C.forEach(function (c, j) { P.push({ vis: ctD3(3 * j + 3, 3 * j + 1), txt: 'COLUMNA «' + c + '»: ' + CT3.map(function (r) { return r[1] + ', ' + r[2 + j]; }).join('; ') + '.' }); });
      P.push({ vis: ctD3(9) + card('🔎 LA PIEL ES LA MEJOR PISTA PARA DIFERENCIARLOS'), txt: 'MIRANDO EL CUADRO SE VEN LAS <b>DIFERENCIAS</b> DE UN VISTAZO.' }); return P; });
  } };
  var CTX3 = [['RESPIRA CON BRANQUIAS TODA SU VIDA', 0], ['TIENE LA PIEL HÚMEDA Y SIN ESCAMAS', 1], ['TIENE LA PIEL SECA CON ESCAMAS DURAS', 2], ['DE CRÍA VIVE EN EL AGUA Y DE ADULTO SALTA EN LA TIERRA', 1], ['RESPIRA CON PULMONES Y TOMA SOL PARA CALENTARSE', 2], ['VIVE SIEMPRE EN EL AGUA Y TIENE ALETAS', 0]];
  M.cuadro_tres_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = CTX3[N.rot(CTX3.length, u)]; return { cons: 'PISTA: «' + q[0] + '». ¿DE QUÉ GRUPO ES?', html: ctD3(9), ops: CT3.map(function (r) { return r[0] + ' ' + r[1]; }), ok: CT3[q[1]][0] + ' ' + CT3[q[1]][1], ayuda: 'BUSCÁ LA PISTA EN EL CUADRO.', bien: '¡SÍ! ' + CT3[q[1]][1] + '.' }; });
  } };
  var QG3 = [['TIBURÓN', '🦈', 0], ['SAPO', '🐸', 1], ['IGUANA', '🦎', 2], ['MOJARRA', '🐠', 0], ['TORTUGA', '🐢', 2]];
  var QGP3 = ['¿RESPIRA CON BRANQUIAS?', '¿TIENE LA PIEL HÚMEDA?', '¿TIENE PIEL SECA CON ESCAMAS?'];
  M.que_grupo3 = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Animal', QG3.map(function (x, i) { return [i, x[1] + ' ' + x[0]]; }), 0), function (o) { var a = QG3[+(o.a || 0)] || QG3[0], g = a[2];
      var P = [{ vis: '<div class="md-emo">' + a[1] + '</div>', txt: 'NINA ENCUENTRA ' + (a[0] === 'TIBURÓN' || a[0] === 'SAPO' ? 'UN ' : 'UNA ') + a[0] + '. ¿ES PEZ, ANFIBIO O REPTIL? USA UNA <b>CLAVE</b>.' }];
      for (var i = 0; i <= g; i++) P.push({ vis: '<div class="md-emo">' + a[1] + '</div>' + card((i === g ? '✅ ' : '❌ ') + QGP3[i] + ' ' + (i === g ? 'SÍ' : 'NO')), txt: 'PREGUNTA ' + (i + 1) + ': ' + QGP3[i] + ' <b>' + (i === g ? 'SÍ' : 'NO') + '</b>.' });
      P.push({ vis: '<div class="md-emo">' + a[1] + '</div>' + card('🔑 ES ' + ['UN PEZ', 'UN ANFIBIO', 'UN REPTIL'][g]), txt: '¡LISTO! ' + (a[0] === 'TIBURÓN' || a[0] === 'SAPO' ? 'EL ' : 'LA ') + a[0] + ' ES <b>' + ['UN PEZ', 'UN ANFIBIO', 'UN REPTIL'][g] + '</b>.' });
      P.push({ vis: fila(CT3.map(function (r) { return ficha(r[0], r[1]); }).join('')) + card('🦴🥚 LOS TRES: VERTEBRADOS QUE PONEN HUEVOS'), txt: 'AUNQUE SON DISTINTOS, LOS TRES GRUPOS TIENEN <b>COLUMNA VERTEBRAL</b> Y PONEN <b>HUEVOS</b>.' }); return P; });
  } };
  M.que_grupo3_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var a = QG3[N.rot(QG3.length, u)], g = a[2]; return { cons: 'NINA RESPONDIÓ LA CLAVE DE ' + (a[0] === 'TIBURÓN' || a[0] === 'SAPO' ? 'EL ' : 'LA ') + a[0] + '. ¿QUÉ ES?', html: '<div class="md-emo">' + a[1] + '</div>' + QGP3.slice(0, g + 1).map(function (q, i) { return card(q + ' ' + (i === g ? 'SÍ' : 'NO')); }).join(''), ops: ['🐟 UN PEZ', '🐸 UN ANFIBIO', '🦎 UN REPTIL'], ok: ['🐟 UN PEZ', '🐸 UN ANFIBIO', '🦎 UN REPTIL'][g], ayuda: 'BRANQUIAS: PEZ. PIEL HÚMEDA: ANFIBIO. PIEL SECA CON ESCAMAS: REPTIL.', bien: '¡SÍ! ' + ['UN PEZ', 'UN ANFIBIO', 'UN REPTIL'][g] + '.' }; });
  } };

  // ================= NATURALES 3.º · misión 4: aves y mamíferos (VARIANTE: p.r === 'n' = alumnos de otros países) =================
  function aveD4(k, on) { var col = function (i) { return on === i ? '#FF7043' : '#90CAF9'; }, s = '<svg viewBox="0 0 300 180" class="md-svg" style="max-width:300px"><rect width="300" height="180" rx="14" fill="#F1F8E9"/>';
    s += '<ellipse cx="150" cy="95" rx="62" ry="40" fill="' + col(0) + '" stroke="#1565C0" stroke-width="3"/><circle cx="212" cy="62" r="24" fill="' + col(0) + '" stroke="#1565C0" stroke-width="3"/><circle cx="220" cy="56" r="4" fill="#000"/>';
    if (k >= 1) for (var i = 0; i < 3; i++) s += '<path d="M' + (112 + i * 22) + ' 85 q10 12 20 0" fill="none" stroke="' + (on === 1 ? '#BF360C' : '#1565C0') + '" stroke-width="2.5"/>';
    if (k >= 2) s += '<path d="M120 80 Q90 20 160 30 Q150 60 175 82 Z" fill="' + col(2) + '" stroke="#1565C0" stroke-width="3"/>';
    if (k >= 3) s += '<path d="M234 58 L268 66 L234 72 Z" fill="' + (on === 3 ? '#FF7043' : '#FFB300') + '" stroke="#E65100" stroke-width="2"/>';
    if (k >= 4) s += '<path d="M135 132 L130 165 M130 165 L120 170 M130 165 L140 170 M165 132 L170 165 M170 165 L160 170 M170 165 L180 170" stroke="' + (on === 4 ? '#FF7043' : '#E65100') + '" stroke-width="4" fill="none"/>';
    return s + '</svg>'; }
  var AVE4 = [['PLUMAS', 'TODO SU CUERPO ESTÁ CUBIERTO DE <b>PLUMAS</b>: LAS ABRIGAN', 'ABRIGAN SU CUERPO'], ['ALAS', 'EN LUGAR DE BRAZOS TIENEN DOS <b>ALAS</b>', 'EN LUGAR DE BRAZOS'], ['PICO', 'NO TIENEN DIENTES: COMEN CON SU <b>PICO</b>', 'COMEN CON ÉL, SIN DIENTES'], ['DOS PATAS', 'CAMINAN Y SE PARAN SOBRE <b>DOS PATAS</b>', 'SE PARAN SOBRE ELLAS']];
  M.ave_partes = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: aveD4(0), txt: 'LAS <b>AVES</b> SON VERTEBRADOS. MIREMOS QUÉ TIENEN TODAS.' }];
      AVE4.forEach(function (q, k) { P.push({ vis: aveD4(k + 1, k + 1), txt: (k + 1) + '. ' + q[1] + '.' }); });
      P.push({ vis: aveD4(4) + card('🪶 SUS HUESOS SON HUECOS Y LIVIANOS'), txt: 'SUS HUESOS SON <b>LIVIANOS</b>: ESO LAS AYUDA A VOLAR.' });
      P.push({ vis: '<div class="md-emo">🐧🐔</div>' + card('🐧 ALGUNAS AVES NO VUELAN'), txt: 'OJO: EL PINGÜINO NO VUELA Y LA GALLINA VUELA MUY POCO, PERO <b>SON AVES</b>.' }); return P; });
  } };
  M.ave_partes_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = AVE4[N.rot(AVE4.length, u)]; return { cons: 'PISTA: «' + q[2] + '». ¿QUÉ PARTE DEL AVE ES?', html: aveD4(4), ops: AVE4.map(function (x) { return x[0]; }), ok: q[0], ayuda: 'PLUMAS, ALAS, PICO Y DOS PATAS: PENSÁ PARA QUÉ SIRVE CADA UNA.', bien: '¡SÍ! ' + q[0] + '.' }; });
  } };
  var PIC4 = [['GORRIÓN', '🐦', 'CORTO Y FUERTE', 'SEMILLAS', 'PARA ROMPER SEMILLAS DURAS'], ['COLIBRÍ', '🐦', 'LARGO Y FINITO', 'NÉCTAR DE LAS FLORES', 'PARA METERLO ADENTRO DE LAS FLORES'], ['ÁGUILA', '🦅', 'CURVO CON GANCHO', 'CARNE', 'PARA CORTAR LA CARNE'], ['PATO', '🦆', 'ANCHO Y CHATO', 'PLANTITAS DEL AGUA', 'PARA COLAR EL AGUA']];
  M.pico_comida = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Ave', PIC4.map(function (x, i) { return [i, x[0]]; }), 0), function (o) { var a = PIC4[+(o.a || 0)] || PIC4[0];
      return [{ vis: '<div class="md-emo">' + a[1] + '</div><p class="md-big">' + a[0] + '</p>', txt: 'LAS AVES NO TIENEN DIENTES. MIRÁ EL <b>PICO</b> DEL ' + a[0] + '.' },
        { vis: '<div class="md-emo">' + a[1] + '</div>' + card('👄 PICO ' + a[2]), txt: 'SU PICO ES <b>' + a[2] + '</b>.' },
        { vis: '<div class="md-emo">' + a[1] + '</div>' + card('👄 PICO ' + a[2]) + card('🍽️ COME ' + a[3]), txt: 'COME <b>' + a[3] + '</b>: ' + a[4] + '.' },
        { vis: fila(PIC4.map(function (x) { return ficha(x[1], x[0] + ': ' + x[3], x === a ? 'on' : ''); }).join('')) + card('🔎 EL PICO DEPENDE DE LO QUE COME'), txt: 'CADA PICO SIRVE PARA <b>SU COMIDA</b>.' }]; });
  } };
  M.pico_comida_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var a = PIC4[N.rot(PIC4.length, u)]; return { cons: 'UN AVE TIENE EL PICO <b>' + a[2] + '</b>. ¿QUÉ COME?', html: '<div class="md-emo">🐦❔</div>', ops: mezclar(PIC4.map(function (x) { return x[3]; })), ok: a[3], ayuda: 'CORTO: SEMILLAS. LARGO: NÉCTAR. GANCHO: CARNE. CHATO: AGUA.', bien: '¡SÍ! ' + a[4] + '.' }; });
  } };
  var MAM4 = [['PERRO', '🐕', 'TIENE PELO EN TODO EL CUERPO'], ['VACA', '🐄', 'TIENE PELO CORTITO'], ['BALLENA', '🐋', 'VIVE EN EL MAR, PERO SALE A RESPIRAR AIRE'], ['MURCIÉLAGO', '🦇', 'VUELA, PERO TIENE PELO Y NO PLUMAS']];
  var MRA4 = [['🦁', 'PELOS', 'SU CUERPO TIENE <b>PELOS</b>'], ['🍼', 'LECHE', 'SUS CRÍAS TOMAN <b>LECHE</b> DE LA MAMÁ'], ['🤰', 'NACEN DE LA PANZA', 'LAS CRÍAS SE FORMAN EN LA <b>PANZA</b> DE LA MAMÁ'], ['🫁', 'PULMONES', 'RESPIRAN AIRE CON <b>PULMONES</b>']];
  M.mamifero_rasgos = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Animal', MAM4.map(function (x, i) { return [i, x[1] + ' ' + x[0]]; }), 0), function (o) { var a = MAM4[+(o.a || 0)] || MAM4[0];
      var P = [{ vis: '<div class="md-emo">' + a[1] + '</div>', txt: (a[0] === 'PERRO' || a[0] === 'MURCIÉLAGO' ? 'EL ' : 'LA ') + a[0] + ' ES UN <b>MAMÍFERO</b>. ' + a[2] + '.' }];
      MRA4.forEach(function (q, k) { P.push({ vis: '<div class="md-emo">' + a[1] + '</div>' + fila(MRA4.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: (k + 1) + '. ' + q[2] + '.' }); });
      P.push({ vis: fila(MAM4.map(function (x) { return ficha(x[1], x[0]); }).join('')) + card('🍼 MAMÍFERO: SUS CRÍAS TOMAN LECHE'), txt: 'SE LLAMAN MAMÍFEROS PORQUE LAS CRÍAS <b>MAMAN</b> LECHE.' }); return P; });
  } };
  var MX4 = [['🐋 BALLENA', 0], ['🦇 MURCIÉLAGO', 0], ['🐬 DELFÍN', 0], ['🐄 VACA', 0], ['🐈 GATO', 0], ['🐒 MONO', 0], ['🦈 TIBURÓN', 1], ['🐧 PINGÜINO', 1], ['🐔 GALLINA', 1], ['🐸 RANA', 1], ['🦎 LAGARTO', 1], ['🦅 ÁGUILA', 1]];
  M.mamifero_rasgos_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(MX4.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(MX4.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿ES UN MAMÍFERO? PENSÁ: ¿SUS CRÍAS TOMAN LECHE?', cajas: ['🍼 MAMÍFERO', '❌ NO ES MAMÍFERO'], items: mezclar(it).map(function (x, i) { return { v: 'm' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  var CRI4 = [['VACA', '🐄', 'TERNERO', '🐮'], ['PERRO', '🐕', 'CACHORRO', '🐶'], ['CABALLO', '🐎', 'POTRILLO', '🐴'], ['OVEJA', '🐑', 'CORDERO', '🐑'], ['GATO', '🐈', 'GATITO', '🐱']];
  M.cria_leche = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Mamá', CRI4.map(function (x, i) { return [i, x[0]]; }), 0), function (o) { var a = CRI4[+(o.a || 0)] || CRI4[0];
      return [{ vis: '<div class="md-emo">' + a[1] + '</div>', txt: 'LA CRÍA SE FORMA DENTRO DE LA PANZA DE LA MAMÁ.' },
        { vis: '<div class="md-emo">' + a[1] + a[3] + '</div>' + card('👶 NACE ' + (a[2] === 'GATITO' ? 'EL ' : 'EL ') + a[2]), txt: 'NACE LA CRÍA: SE LLAMA <b>' + a[2] + '</b>.' },
        { vis: '<div class="md-emo">' + a[1] + a[3] + '🍼</div>' + card('🍼 TOMA LECHE DE SU MAMÁ'), txt: 'AL PRINCIPIO SOLO TOMA <b>LECHE</b> DE SU MAMÁ: ASÍ CRECE.' },
        { vis: '<div class="md-emo">' + a[1] + '🛡️' + a[3] + '</div>' + card('💛 SU MAMÁ LA CUIDA'), txt: 'LA MAMÁ LA <b>CUIDA</b> Y LA PROTEGE HASTA QUE PUEDE ARREGLARSE SOLA.' },
        { vis: fila(CRI4.map(function (x) { return ficha(x[3], x[2], x === a ? 'on' : ''); }).join('')) + card('🍼 TODAS LAS CRÍAS DE MAMÍFERO TOMAN LECHE'), txt: 'CADA CRÍA TIENE SU NOMBRE, Y <b>TODAS</b> TOMAN LECHE.' }]; });
  } };
  M.cria_leche_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var a = CRI4[N.rot(CRI4.length, u)]; return { cons: '¿CÓMO SE LLAMA LA CRÍA DE ' + (a[0] === 'PERRO' || a[0] === 'GATO' || a[0] === 'CABALLO' ? 'EL ' : 'LA ') + a[0] + '?', html: '<div class="md-emo">' + a[1] + '🍼</div>', ops: mezclar([a[2]].concat(mezclar(CRI4.filter(function (x) { return x !== a; })).slice(0, 2).map(function (x) { return x[2]; }))), ok: a[2], ayuda: 'VACA: TERNERO. PERRO: CACHORRO. CABALLO: POTRILLO. OVEJA: CORDERO. GATO: GATITO.', bien: '¡SÍ! EL ' + a[2] + ' TOMA LECHE DE SU MAMÁ.' }; });
  } };
  var PEL4 = { a: [['YAGUARETÉ', '🐆', 'LA SELVA', 'TALAN LOS ÁRBOLES DE LA SELVA DONDE VIVE'], ['OSO HORMIGUERO', '🐾', 'LOS PASTIZALES Y LOS BOSQUES', 'QUEMAN LOS CAMPOS Y LO ATROPELLAN EN LAS RUTAS'], ['HUEMUL', '🦌', 'LAS MONTAÑAS DEL SUR', 'LO CAZAN Y LE QUITAN SU LUGAR'], ['CARDENAL AMARILLO', '🐦', 'LOS MONTES', 'LO ATRAPAN PARA VENDERLO EN JAULAS']],
    n: [['JAGUAR', '🐆', 'LA SELVA', 'TALAN LOS ÁRBOLES DE LA SELVA DONDE VIVE'], ['OSO HORMIGUERO', '🐾', 'LOS PASTIZALES Y LOS BOSQUES', 'QUEMAN LOS CAMPOS Y LO ATROPELLAN EN LAS RUTAS'], ['CÓNDOR', '🦅', 'LAS MONTAÑAS', 'LO ENVENENAN Y LE QUITAN SU LUGAR'], ['GUACAMAYO', '🦜', 'LA SELVA', 'LO ATRAPAN PARA VENDERLO EN JAULAS']] };
  var CAU4 = ['🪓 TALAN SU SELVA', '🔥 QUEMAN SU LUGAR', '🎯 LO CAZAN', '🪤 LO ATRAPAN PARA VENDERLO'];
  M.peligro_causas = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var L = PEL4[p && p.r === 'n' ? 'n' : 'a'];
    escena(el, sel('a', 'Animal', L.map(function (x, i) { return [i, x[0]]; }), 0), function (o) { var a = L[+(o.a || 0)] || L[0];
      return [{ vis: '<div class="md-emo">' + a[1] + '</div><p class="md-big">' + a[0] + '</p>', txt: 'EL ' + a[0] + ' ES UN ANIMAL <b>EN PELIGRO</b>: QUEDAN MUY POCOS.' },
        { vis: '<div class="md-emo">' + a[1] + '</div>' + card('🏞️ VIVE EN ' + a[2]), txt: 'VIVE EN <b>' + a[2] + '</b>.' },
        { vis: '<div class="md-emo">' + a[1] + '⚠️</div>' + card('⚠️ ' + a[3]), txt: '¿POR QUÉ HAY POCOS? ' + a[3] + '.' },
        { vis: fila(L.map(function (x) { return ficha(x[1], x[0], x === a ? 'on' : ''); }).join('')) + card('⚠️ LAS PERSONAS LOS PONEN EN PELIGRO… Y PUEDEN AYUDARLOS'), txt: 'CASI SIEMPRE, EL PELIGRO VIENE DE LO QUE HACEMOS <b>LAS PERSONAS</b>.' }]; });
  } };
  M.peligro_causas_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, Q = [['TALAN LOS ÁRBOLES DE LA SELVA', '🪓 TALAN SU SELVA'], ['HAY INCENDIOS EN EL CAMPO', '🔥 QUEMAN SU LUGAR'], ['SALEN CON ESCOPETAS A BUSCARLO', '🎯 LO CAZAN'], ['LO ENCIERRAN EN UNA JAULA PARA VENDERLO', '🪤 LO ATRAPAN PARA VENDERLO']];
    elegir(el, api, function () { var q = Q[N.rot(Q.length, u)]; return { cons: '«' + q[0] + '». ¿QUÉ PELIGRO ES?', html: '<div class="md-emo">⚠️</div>', ops: CAU4, ok: q[1], ayuda: 'PENSÁ QUÉ LE HACEN AL ANIMAL O AL LUGAR DONDE VIVE.', bien: '¡SÍ! ' + q[1].slice(q[1].indexOf(' ') + 1) + '.' }; });
  } };
  var CUI4 = [['🏞️', 'PARQUES NACIONALES', 'LUGARES CUIDADOS DONDE NO SE PUEDE CAZAR NI TALAR'], ['🚫🎯', 'NO CAZAR', 'HAY LEYES QUE PROHÍBEN CAZAR ANIMALES EN PELIGRO'], ['🚫🪤', 'NO COMPRAR ANIMALES SILVESTRES', 'LOS ANIMALES DEL MONTE NO SON MASCOTAS'], ['🗑️', 'NO TIRAR BASURA', 'LA BASURA ENSUCIA SU LUGAR Y LOS LASTIMA']];
  M.cuidar_fauna = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🐆💛</div>', txt: '¿CÓMO PODEMOS <b>AYUDAR</b> A LOS ANIMALES EN PELIGRO?' }];
      CUI4.forEach(function (q, k) { P.push({ vis: fila(CUI4.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: (k + 1) + '. <b>' + q[1] + '</b>: ' + q[2] + '.' }); });
      P.push({ vis: fila(CUI4.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('🤝 TODOS PODEMOS CUIDAR A LOS ANIMALES'), txt: 'SI CUIDAMOS SU LUGAR, LOS ANIMALES <b>PUEDEN VOLVER A SER MÁS</b>.' }); return P; });
  } };
  var CX4 = [['🏞️ CREAR UN PARQUE NACIONAL', 0], ['🗑️ JUNTAR LA BASURA DEL CAMPO', 0], ['🌳 PLANTAR ÁRBOLES', 0], ['📢 CONTAR LO QUE APRENDISTE', 0], ['🪓 TALAR LA SELVA', 1], ['🔥 PRENDER FUEGO EN EL CAMPO', 1], ['🪤 COMPRAR UN PÁJARO SILVESTRE', 1], ['🎯 CAZAR ANIMALES', 1]];
  M.cuidar_fauna_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(CX4.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(CX4.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿AYUDA O PERJUDICA A LOS ANIMALES?', cajas: ['💚 AYUDA', '⚠️ PERJUDICA'], items: mezclar(it).map(function (x, i) { return { v: 'c' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  var CAM4 = [['🧥 CUBIERTA', 'PLUMAS', 'PELOS'], ['👄 BOCA', 'PICO', 'DIENTES'], ['👶 CRÍAS', 'NACEN DE UN HUEVO', 'NACEN DE LA PANZA Y TOMAN LECHE'], ['🫁 RESPIRAN', 'CON PULMONES', 'CON PULMONES']];
  function camD4(k, on) { return '<table style="margin:0 auto;border-collapse:collapse;background:#fff;font-weight:800;font-size:13px"><tr><th style="border:3px solid #455A64;padding:5px;background:#C8E6C9"></th><th style="border:3px solid #455A64;padding:5px;background:#C8E6C9">🐦 AVES</th><th style="border:3px solid #455A64;padding:5px;background:#C8E6C9">🐕 MAMÍFEROS</th></tr>' + CAM4.map(function (r, i) { return '<tr' + (i === on ? ' style="background:#FFF59D"' : '') + '><td style="border:3px solid #455A64;padding:5px">' + r[0] + '</td><td style="border:3px solid #455A64;padding:5px">' + (i < k ? r[1] : '') + '</td><td style="border:3px solid #455A64;padding:5px">' + (i < k ? r[2] : '') + '</td></tr>'; }).join('') + '</table>'; }
  M.comparo_am = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: camD4(0), txt: 'NINA COMPARA <b>AVES</b> Y <b>MAMÍFEROS</b> EN UN CUADRO.' }];
      CAM4.forEach(function (r, k) { P.push({ vis: camD4(k + 1, k), txt: r[0].slice(r[0].indexOf(' ') + 1) + ': AVES, ' + r[1] + '; MAMÍFEROS, ' + r[2] + '.' + (r[1] === r[2] ? ' <b>¡IGUALES!</b>' : '') }); });
      P.push({ vis: camD4(4) + card('🦴🌡️ LOS DOS: VERTEBRADOS Y DE CUERPO SIEMPRE CALENTITO'), txt: 'LOS DOS SON VERTEBRADOS Y MANTIENEN SU CUERPO <b>CALENTITO</b>, AUNQUE HAGA FRÍO.' }); return P; });
  } };
  var CMX4 = [['TIENE PLUMAS', 0], ['SUS CRÍAS TOMAN LECHE', 1], ['TIENE PICO Y NO TIENE DIENTES', 0], ['TIENE PELOS', 1], ['SUS CRÍAS NACEN DE UN HUEVO CON CÁSCARA', 0], ['SUS CRÍAS NACEN DE LA PANZA DE LA MAMÁ', 1]];
  M.comparo_am_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = CMX4[N.rot(CMX4.length, u)]; return { cons: 'PISTA: «' + q[0] + '». ¿ES AVE O MAMÍFERO?', html: camD4(4), ops: ['🐦 AVE', '🐕 MAMÍFERO'], ok: q[1] ? '🐕 MAMÍFERO' : '🐦 AVE', ayuda: 'BUSCÁ LA PISTA EN EL CUADRO.', bien: '¡SÍ! ' + (q[1] ? 'MAMÍFERO' : 'AVE') + '.' }; });
  } };
  var RAR4 = [['MURCIÉLAGO', '🦇', 'VUELA COMO UN PÁJARO', 'TIENE PELOS Y SUS CRÍAS TOMAN LECHE', 1], ['PINGÜINO', '🐧', 'NADA Y NO VUELA', 'TIENE PLUMAS Y PONE HUEVOS', 0], ['BALLENA', '🐋', 'VIVE EN EL MAR COMO UN PEZ', 'RESPIRA AIRE Y SUS CRÍAS TOMAN LECHE', 1], ['DELFÍN', '🐬', 'NADA COMO UN PEZ', 'RESPIRA AIRE Y SUS CRÍAS TOMAN LECHE', 1], ['GALLINA', '🐔', 'CASI NO VUELA', 'TIENE PLUMAS Y PONE HUEVOS', 0]];
  M.casos_raros = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Animal', RAR4.map(function (x, i) { return [i, x[1] + ' ' + x[0]]; }), 0), function (o) { var a = RAR4[+(o.a || 0)] || RAR4[0];
      return [{ vis: '<div class="md-emo">' + a[1] + '❔</div>', txt: '¡CUIDADO CON LAS TRAMPAS! ' + (/^(BALLENA|GALLINA)$/.test(a[0]) ? 'LA ' : 'EL ') + a[0] + ' ' + a[2] + '.' },
        { vis: '<div class="md-emo">' + a[1] + '</div>' + card('🤔 ' + a[2] + '… ¿ENGAÑA?'), txt: 'LO QUE HACE PUEDE <b>ENGAÑARNOS</b>. NO ALCANZA CON MIRAR CÓMO SE MUEVE.' },
        { vis: '<div class="md-emo">' + a[1] + '</div>' + card('🔎 ' + a[3]), txt: 'MIRAMOS CÓMO ES SU CUERPO Y SUS CRÍAS: ' + a[3] + '.' },
        { vis: '<div class="md-emo">' + a[1] + '</div>' + card(a[4] ? '🍼 ES UN MAMÍFERO' : '🪶 ES UN AVE'), txt: '¡ES ' + (a[4] ? 'UN <b>MAMÍFERO</b>' : 'UN <b>AVE</b>') + '!' }]; });
  } };
  M.casos_raros_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var a = RAR4[N.rot(RAR4.length, u)]; return { cons: (/^(BALLENA|GALLINA)$/.test(a[0]) ? 'LA ' : 'EL ') + a[0] + ' ' + a[2] + ', PERO ' + a[3] + '. ¿QUÉ ES?', html: '<div class="md-emo">' + a[1] + '</div>', ops: ['🐦 AVE', '🐕 MAMÍFERO', '🐟 PEZ'], ok: a[4] ? '🐕 MAMÍFERO' : '🐦 AVE', ayuda: 'NO TE FIJES CÓMO SE MUEVE: MIRÁ SI TIENE PLUMAS O PELOS, Y SI SUS CRÍAS TOMAN LECHE.', bien: '¡SÍ! ES ' + (a[4] ? 'MAMÍFERO' : 'AVE') + '.' }; });
  } };

  // ================= NATURALES 3.º · misión 5: invertebrados =================
  function insD5(k, on) { var c = function (i) { return on === i ? '#FF7043' : '#6D4C41'; }, s = '<svg viewBox="0 0 300 170" class="md-svg" style="max-width:300px"><rect width="300" height="170" rx="14" fill="#FFF8E1"/>';
    if (k >= 1) s += '<circle cx="70" cy="85" r="22" fill="' + c(1) + '"/><circle cx="62" cy="78" r="4" fill="#fff"/>';
    if (k >= 2) s += '<ellipse cx="125" cy="85" rx="28" ry="20" fill="' + c(2) + '"/>';
    if (k >= 3) s += '<ellipse cx="205" cy="85" rx="50" ry="32" fill="' + c(3) + '"/>';
    if (k >= 4) s += '<path d="M110 100 L88 140 M125 104 L125 148 M140 100 L162 140 M110 70 L88 30 M125 66 L125 22 M140 70 L162 30" stroke="' + (on === 4 ? '#FF7043' : '#4E342E') + '" stroke-width="4" fill="none"/>';
    if (k >= 5) s += '<path d="M58 66 Q40 30 20 28 M70 64 Q70 28 52 14" stroke="' + (on === 5 ? '#FF7043' : '#4E342E') + '" stroke-width="3.5" fill="none"/>';
    return s + '</svg>'; }
  var INS5 = [['CABEZA', 'ADELANTE: AHÍ ESTÁN LOS OJOS, LA BOCA Y LAS ANTENAS', 'ES LA PARTE DE ADELANTE, CON LOS OJOS'], ['TÓRAX', 'EN EL MEDIO: DE AHÍ SALEN LAS PATAS Y LAS ALAS', 'ES LA PARTE DEL MEDIO, DE DONDE SALEN LAS PATAS'], ['ABDOMEN', 'ATRÁS: ES LA PARTE MÁS GRANDE', 'ES LA PARTE DE ATRÁS, LA MÁS GRANDE'], ['6 PATAS', 'SEIS PATAS: TRES DE CADA LADO', 'SON SEIS, TRES DE CADA LADO'], ['2 ANTENAS', 'DOS ANTENAS PARA TOCAR Y OLER', 'SON DOS Y SIRVEN PARA TOCAR Y OLER']];
  M.insecto_partes = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: insD5(0), txt: 'LOS <b>INSECTOS</b> SON INVERTEBRADOS. ARMEMOS UNA HORMIGA, PARTE POR PARTE.' }];
      INS5.forEach(function (q, k) { P.push({ vis: insD5(k + 1, k + 1), txt: (k + 1) + '. <b>' + q[0] + '</b>: ' + q[1] + '.' }); });
      P.push({ vis: insD5(5) + card('🐜 INSECTO: 3 PARTES, 6 PATAS Y 2 ANTENAS'), txt: 'NO TIENE HUESOS: SU CUERPO TIENE UNA <b>CUBIERTA DURA</b> POR FUERA.' }); return P; });
  } };
  M.insecto_partes_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = INS5[N.rot(INS5.length, u)]; return { cons: 'PISTA: «' + q[2] + '». ¿QUÉ PARTE DEL INSECTO ES?', html: insD5(5), ops: INS5.map(function (x) { return x[0]; }), ok: q[0], ayuda: 'CABEZA ADELANTE, TÓRAX EN EL MEDIO, ABDOMEN ATRÁS.', bien: '¡SÍ! ' + q[0] + '.' }; });
  } };
  var CNT5 = [['HORMIGA', '🐜', 6], ['ABEJA', '🐝', 6], ['MARIPOSA', '🦋', 6], ['ESCARABAJO', '🪲', 6], ['MOSCA', '🪰', 6], ['ARAÑA', '🕷️', 8], ['ESCORPIÓN', '🦂', 8], ['CIEMPIÉS', '🐛', 30]];
  M.insecto_cuenta = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Bicho', CNT5.map(function (x, i) { return [i, x[1] + ' ' + x[0]]; }), 0), function (o) { var a = CNT5[+(o.a || 0)] || CNT5[0], n = Math.min(a[2], 8), ins = a[2] === 6;
      return [{ vis: '<div class="md-emo">' + a[1] + '</div>', txt: '¿' + (/^(ESCARABAJO|ESCORPIÓN|CIEMPIÉS)$/.test(a[0]) ? 'EL ' : 'LA ') + a[0] + ' ES UN INSECTO? NINA <b>CUENTA LAS PATAS</b>.' },
        { vis: '<div class="md-emo">' + a[1] + '</div><div style="font-size:26px;text-align:center">' + new Array(n + 1).join('🦵') + (a[2] > 8 ? '…' : '') + '</div>', txt: 'CUENTA: TIENE <b>' + (a[2] > 8 ? 'MUCHÍSIMAS' : a[2]) + '</b> PATAS.' },
        { vis: '<div class="md-emo">' + a[1] + '</div>' + card(ins ? '✅ 6 PATAS: ES INSECTO' : '❌ NO TIENE 6 PATAS: NO ES INSECTO'), txt: ins ? 'TIENE <b>SEIS</b>: ¡ES UN INSECTO!' : 'NO TIENE SEIS: <b>NO ES UN INSECTO</b>, AUNQUE SEA UN BICHITO.' },
        { vis: fila(CNT5.map(function (x) { return ficha(x[1], x[2] === 6 ? 'INSECTO' : 'NO', x === a ? 'on' : ''); }).join('')) + card('🦵 INSECTO = 6 PATAS'), txt: 'LA PISTA MÁS FÁCIL: LOS INSECTOS TIENEN <b>6 PATAS</b>.' }]; });
  } };
  M.insecto_cuenta_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(CNT5.filter(function (x) { return x[2] === 6; })).slice(0, 3).concat(mezclar(CNT5.filter(function (x) { return x[2] !== 6; }))); return { tit: '¿ES UN INSECTO? CONTÁ LAS PATAS.', cajas: ['✅ INSECTO (6 PATAS)', '❌ NO ES INSECTO'], items: mezclar(it).map(function (x, i) { return { v: 'i' + i, t: x[1] + ' ' + x[0] + ': ' + (x[2] > 8 ? 'MUCHAS' : x[2]) + ' PATAS', c: x[2] === 6 ? 0 : 1 }; }) }; }); otro(el);
  } };
  var ARA5 = [['ARAÑA', '🕷️', [['🔵', 'CUERPO EN 2 PARTES'], ['🦵', '8 PATAS'], ['🚫', 'SIN ANTENAS NI ALAS'], ['🕸️', 'TEJE UNA TELA PARA ATRAPAR INSECTOS']]], ['ESCORPIÓN', '🦂', [['🔵', 'CUERPO EN 2 PARTES'], ['🦵', '8 PATAS'], ['🦀', 'DOS PINZAS ADELANTE'], ['⚠️', 'UN AGUIJÓN CON VENENO EN LA COLA']]]];
  M.aracnido_partes = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Arácnido', ARA5.map(function (x, i) { return [i, x[1] + ' ' + x[0]]; }), 0), function (o) { var a = ARA5[+(o.a || 0)] || ARA5[0];
      var P = [{ vis: '<div class="md-emo">' + a[1] + '</div>', txt: (a[0] === 'ARAÑA' ? 'LA ' : 'EL ') + a[0] + ' ES UN <b>ARÁCNIDO</b>: UN INVERTEBRADO QUE NO ES INSECTO.' }];
      a[2].forEach(function (q, k) { P.push({ vis: '<div class="md-emo">' + a[1] + '</div>' + fila(a[2].slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: (k + 1) + '. ' + q[1] + '.' }); });
      P.push({ vis: '<div class="md-emo">' + a[1] + '🙅</div>' + card('⚠️ NO LOS TOQUES: AVISÁ A UN ADULTO'), txt: 'ALGUNOS SON <b>VENENOSOS</b>. SI VES UNO, NO LO TOQUES Y AVISÁ A UN ADULTO.' }); return P; });
  } };
  var ARX5 = [['TEJE UNA TELA PARA ATRAPAR INSECTOS', 'ARAÑA'], ['TIENE PINZAS ADELANTE', 'ESCORPIÓN'], ['TIENE UN AGUIJÓN EN LA COLA', 'ESCORPIÓN'], ['TIENE 6 PATAS Y 2 ANTENAS', 'HORMIGA'], ['TIENE 8 PATAS Y TEJE', 'ARAÑA'], ['TIENE 6 PATAS Y ALAS', 'HORMIGA']];
  M.aracnido_partes_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = ARX5[N.rot(ARX5.length, u)]; return { cons: 'PISTA: «' + q[0] + '». ¿QUIÉN ES?', html: '<div class="md-emo">❔</div>', ops: ['🕷️ ARAÑA', '🦂 ESCORPIÓN', '🐜 HORMIGA'], ok: { 'ARAÑA': '🕷️ ARAÑA', 'ESCORPIÓN': '🦂 ESCORPIÓN', 'HORMIGA': '🐜 HORMIGA' }[q[1]], ayuda: 'TELA: ARAÑA. PINZAS Y AGUIJÓN: ESCORPIÓN. 6 PATAS: INSECTO.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };
  var IVA5 = [['🦵 PATAS', '6', '8'], ['🔵 PARTES DEL CUERPO', '3', '2'], ['📡 ANTENAS', 'SÍ, 2', 'NO'], ['🪽 ALAS', 'MUCHOS SÍ', 'NO']];
  function ivaD5(k, on) { return '<table style="margin:0 auto;border-collapse:collapse;background:#fff;font-weight:800;font-size:14px"><tr><th style="border:3px solid #455A64;padding:5px;background:#FFE0B2"></th><th style="border:3px solid #455A64;padding:5px;background:#FFE0B2">🐜 INSECTOS</th><th style="border:3px solid #455A64;padding:5px;background:#FFE0B2">🕷️ ARÁCNIDOS</th></tr>' + IVA5.map(function (r, i) { return '<tr' + (i === on ? ' style="background:#FFF59D"' : '') + '><td style="border:3px solid #455A64;padding:5px">' + r[0] + '</td><td style="border:3px solid #455A64;padding:5px;text-align:center">' + (i < k ? r[1] : '') + '</td><td style="border:3px solid #455A64;padding:5px;text-align:center">' + (i < k ? r[2] : '') + '</td></tr>'; }).join('') + '</table>'; }
  M.insecto_vs_aracnido = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: ivaD5(0), txt: 'PARECEN PARIENTES, PERO SON DISTINTOS. NINA LOS <b>COMPARA</b>.' }];
      IVA5.forEach(function (r, k) { P.push({ vis: ivaD5(k + 1, k), txt: r[0].slice(r[0].indexOf(' ') + 1) + ': INSECTOS, <b>' + r[1] + '</b>; ARÁCNIDOS, <b>' + r[2] + '</b>.' }); });
      P.push({ vis: ivaD5(4) + card('🔎 CONTÁ LAS PATAS: 6 O 8'), txt: 'LA PISTA MÁS RÁPIDA: <b>6 PATAS</b>, INSECTO; <b>8 PATAS</b>, ARÁCNIDO.' }); return P; });
  } };
  var IVX5 = [['TIENE 8 PATAS', 1], ['TIENE 2 ANTENAS', 0], ['SU CUERPO TIENE 3 PARTES', 0], ['NO TIENE ANTENAS', 1], ['TIENE 6 PATAS', 0], ['SU CUERPO TIENE 2 PARTES', 1]];
  M.insecto_vs_aracnido_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = IVX5[N.rot(IVX5.length, u)]; return { cons: 'PISTA: «' + q[0] + '». ¿INSECTO O ARÁCNIDO?', html: ivaD5(4), ops: ['🐜 INSECTO', '🕷️ ARÁCNIDO'], ok: q[1] ? '🕷️ ARÁCNIDO' : '🐜 INSECTO', ayuda: 'BUSCÁ LA PISTA EN EL CUADRO.', bien: '¡SÍ! ' + (q[1] ? 'ARÁCNIDO' : 'INSECTO') + '.' }; });
  } };
  var BLA5 = [['CARACOL', '🐌', 'EN LA TIERRA HÚMEDA Y EN EL AGUA', 'BLANDO, CON UN CAPARAZÓN EN LA ESPALDA', 'SE ARRASTRA SOBRE SU PIE Y DEJA BABA'], ['BABOSA', '🐌', 'EN LA TIERRA HÚMEDA', 'BLANDO Y SIN CAPARAZÓN', 'SE ARRASTRA Y DEJA UN CAMINITO DE BABA'], ['LOMBRIZ', '🪱', 'DEBAJO DE LA TIERRA', 'LARGO, BLANDO Y HECHO DE ANILLOS', 'SE ESTIRA Y SE ACHICA PARA AVANZAR'], ['MEDUSA', '🪼', 'EN EL MAR', 'COMO GELATINA, CON TENTÁCULOS QUE PICAN', 'FLOTA Y SE DEJA LLEVAR POR EL AGUA']];
  M.blandos_tres = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Animal', BLA5.map(function (x, i) { return [i, x[0]]; }), 0), function (o) { var a = BLA5[+(o.a || 0)] || BLA5[0];
      return [{ vis: '<div class="md-emo">' + a[1] + '</div><p class="md-big">' + a[0] + '</p>', txt: 'OTROS INVERTEBRADOS NO TIENEN PATAS: TIENEN EL <b>CUERPO BLANDO</b>.' },
        { vis: '<div class="md-emo">' + a[1] + '</div>' + card('🏠 VIVE ' + a[2]), txt: '¿DÓNDE VIVE? <b>' + a[2] + '</b>.' },
        { vis: '<div class="md-emo">' + a[1] + '</div>' + card('🏠 VIVE ' + a[2]) + card('🫧 ' + a[3]), txt: '¿CÓMO ES SU CUERPO? ' + a[3] + '.' },
        { vis: '<div class="md-emo">' + a[1] + '</div>' + card('🏠 VIVE ' + a[2]) + card('🫧 ' + a[3]) + card('➡️ ' + a[4]), txt: '¿CÓMO SE MUEVE? ' + a[4] + '.' },
        { vis: fila(BLA5.map(function (x) { return ficha(x[1], x[0], x === a ? 'on' : ''); }).join('')) + card('🫧 SIN HUESOS Y SIN PATAS'), txt: 'NINGUNO TIENE HUESOS NI PATAS: SON <b>INVERTEBRADOS DE CUERPO BLANDO</b>.' }]; });
  } };
  var BLX5 = [['LLEVA UN CAPARAZÓN EN LA ESPALDA', 'CARACOL'], ['ES BLANDA Y NO TIENE CAPARAZÓN', 'BABOSA'], ['VIVE DEBAJO DE LA TIERRA Y TIENE ANILLOS', 'LOMBRIZ'], ['VIVE EN EL MAR Y TIENE TENTÁCULOS QUE PICAN', 'MEDUSA'], ['PARECE GELATINA Y FLOTA', 'MEDUSA'], ['SE ESTIRA Y SE ACHICA PARA AVANZAR', 'LOMBRIZ']];
  M.blandos_tres_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = BLX5[N.rot(BLX5.length, u)]; return { cons: 'PISTA: «' + q[0] + '». ¿QUIÉN ES?', html: '<div class="md-emo">❔</div>', ops: BLA5.map(function (x) { return x[0]; }), ok: q[1], ayuda: 'CARACOL: CAPARAZÓN. BABOSA: SIN CAPARAZÓN. LOMBRIZ: ANILLOS. MEDUSA: MAR Y TENTÁCULOS.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };
  var DV5 = [['🪼 MEDUSA', 0], ['🐙 PULPO', 0], ['🦀 CANGREJO', 0], ['⭐ ESTRELLA DE MAR', 0], ['🦐 CAMARÓN', 0], ['🪱 LOMBRIZ', 1], ['🐌 BABOSA', 1], ['🐜 HORMIGA', 1], ['🦋 MARIPOSA', 1], ['🕷️ ARAÑA', 1]];
  function dvD5(it) { var z = function (k, t, bg) { return '<div style="flex:1;min-width:120px;border-radius:12px;background:' + bg + ';padding:5px;text-align:center"><div style="font-weight:900">' + t + '</div><div style="font-size:26px;min-height:34px">' + it.filter(function (x) { return x[1] === k; }).map(function (x) { return x[0].split(' ')[0]; }).join('') + '</div></div>'; }; return '<div style="display:flex;gap:6px">' + z(0, '🌊 AGUA', '#B3E5FC') + z(1, '🟫 TIERRA', '#D7CCC8') + '</div>'; }
  M.donde_viven5 = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var L = [DV5[0], DV5[5], DV5[1], DV5[6], DV5[3], DV5[7]], P = [{ vis: dvD5([]), txt: 'LOS INVERTEBRADOS VIVEN EN TODOS LADOS. NINA LOS ORDENA POR <b>DÓNDE VIVEN</b>.' }];
      [2, 4, 6].forEach(function (k) { P.push({ vis: dvD5(L.slice(0, k)), txt: L.slice(k - 2, k).map(function (x) { return x[0].slice(x[0].indexOf(' ') + 1) + ': <b>' + (x[1] ? 'TIERRA' : 'AGUA') + '</b>'; }).join(' · ') + '.' }); });
      P.push({ vis: dvD5(L) + card('🌍 HAY INVERTEBRADOS EN EL AGUA Y EN LA TIERRA'), txt: 'SON LOS ANIMALES <b>MÁS NUMEROSOS</b> DEL PLANETA.' }); return P; });
  } };
  M.donde_viven5_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(DV5.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(DV5.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿DÓNDE VIVE?', cajas: ['🌊 AGUA', '🟫 TIERRA'], items: mezclar(it).map(function (x, i) { return { v: 'd' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  var PAP5 = [['ABEJA', '🐝', 'LLEVA EL <b>POLEN</b> DE FLOR EN FLOR', 'ASÍ LAS FLORES SE CONVIERTEN EN FRUTOS', '🌸 LLEVA POLEN ENTRE LAS FLORES'], ['LOMBRIZ', '🪱', 'HACE TÚNELES Y DEJA LA TIERRA <b>RICA</b>', 'LAS PLANTAS CRECEN MEJOR', '🟫 MEJORA EL SUELO'], ['ARAÑA', '🕷️', 'ATRAPA <b>MOSQUITOS</b> Y MOSCAS EN SU TELA', 'HAY MENOS BICHOS MOLESTOS EN LA CASA', '🦟 COME MOSQUITOS'], ['ESCARABAJO', '🪲', 'COME <b>RESTOS</b> DE PLANTAS Y ANIMALES', 'EL SUELO QUEDA LIMPIO Y CON ABONO', '🍂 LIMPIA LOS RESTOS']];
  M.papel_ambiente = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Bicho', PAP5.map(function (x, i) { return [i, x[1] + ' ' + x[0]]; }), 0), function (o) { var a = PAP5[+(o.a || 0)] || PAP5[0];
      return [{ vis: '<div class="md-emo">' + a[1] + '</div>', txt: 'PEQUEÑO, PERO MUY IMPORTANTE. ¿QUÉ <b>TRABAJO</b> HACE ' + (a[0] === 'ESCARABAJO' ? 'EL ' : 'LA ') + a[0] + '?' },
        { vis: '<div class="md-emo">' + a[1] + '</div>' + card('🔧 ' + a[2].replace(/<\/?b>/g, '')), txt: a[2] + '.' },
        { vis: '<div class="md-emo">' + a[1] + '➡️💚</div>' + card('💚 ' + a[3]), txt: '¿Y PARA QUÉ SIRVE? ' + a[3] + '.' },
        { vis: fila(PAP5.map(function (x) { return ficha(x[1], x[4].slice(x[4].indexOf(' ') + 1), x === a ? 'on' : ''); }).join('')) + card('🌎 SIN INVERTEBRADOS, EL AMBIENTE NO FUNCIONA'), txt: 'CADA UNO CUMPLE UN <b>PAPEL</b> EN EL AMBIENTE.' }]; });
  } };
  M.papel_ambiente_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var a = PAP5[N.rot(PAP5.length, u)]; return { cons: '¿QUÉ TRABAJO HACE ' + (a[0] === 'ESCARABAJO' ? 'EL ' : 'LA ') + a[0] + ' EN EL AMBIENTE?', html: '<div class="md-emo">' + a[1] + '</div>', ops: mezclar(PAP5.map(function (x) { return x[4]; })), ok: a[4], ayuda: 'ABEJA: POLEN. LOMBRIZ: SUELO. ARAÑA: MOSQUITOS. ESCARABAJO: RESTOS.', bien: '¡SÍ! ' + a[3] + '.' }; });
  } };
  var SAB5 = [['🐝', 'LAS ABEJAS LLEVAN EL POLEN'], ['🌸', 'LAS FLORES SE CONVIERTEN EN FRUTOS'], ['🍎', 'HAY FRUTAS Y SEMILLAS'], ['🐦', 'ANIMALES Y PERSONAS TIENEN COMIDA']];
  M.sin_abejas = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = SAB5.map(function (q, k) { return { vis: lineaP(SAB5, k), txt: (k + 1) + '. ' + q[1] + '.' }; });
      P.push({ vis: lineaP(SAB5, 3) + card('❌🐝 SIN ABEJAS, LA CADENA SE CORTA'), txt: 'SI NO HUBIERA ABEJAS, HABRÍA <b>MENOS FRUTAS</b> Y MENOS COMIDA PARA TODOS.' }); return P; });
  } };
  M.sin_abejas_x = { tipo: 'ejercicio', render: function (el, p, api) {
    ordenar(el, api, function () { return { cons: 'ORDENÁ QUÉ PASA GRACIAS A LAS ABEJAS.', items: SAB5.map(function (x) { return x[0] + ' ' + x[1]; }), bien: '¡MUY BIEN! LAS ABEJAS AYUDAN A QUE HAYA COMIDA.' }; });
  } };

  // ================= NATURALES 3.º · misión 6: plantas de mi región (VARIANTE: p.r === 'n' = alumnos de otros países) =================
  var MON6 = [['🌵', 'CACTUS', [['🫙', 'TALLO GORDO', 'GUARDA <b>AGUA</b> ADENTRO, COMO UNA BOTELLA'], ['📍', 'ESPINAS', 'EN LUGAR DE HOJAS: PIERDE MENOS AGUA'], ['〰️', 'RAÍCES ANCHAS', 'JUNTAN ENSEGUIDA EL AGUA DE LA LLUVIA']]], ['🌳', 'ALGARROBO', [['⬇️', 'RAÍCES MUY LARGAS', 'BAJAN HONDO A BUSCAR <b>AGUA</b>'], ['🍃', 'HOJAS CHIQUITAS', 'PIERDEN POCA AGUA CON EL SOL'], ['🫘', 'CHAUCHAS', 'SUS FRUTOS ALIMENTAN A ANIMALES Y PERSONAS']]], ['🌿', 'JARILLA', [['🍃', 'HOJAS CHIQUITAS', 'PIERDEN POCA AGUA'], ['✨', 'HOJAS PEGAJOSAS', 'UNA CAPITA LAS CUBRE Y GUARDA LA HUMEDAD'], ['🌼', 'FLORES AMARILLAS', 'FLORECE CUANDO LLUEVE']]]];
  M.monte_seco = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var lug = p && p.r === 'n' ? 'LAS ZONAS SECAS' : 'EL MONTE';
    escena(el, sel('a', 'Planta', MON6.map(function (x, i) { return [i, x[0] + ' ' + x[1]]; }), 0), function (o) { var a = MON6[+(o.a || 0)] || MON6[0];
      var P = [{ vis: '<div class="md-emo">🏜️' + a[0] + '</div>', txt: 'EN ' + lug + ' LLUEVE POCO. ¿CÓMO HACE ' + (a[1] === 'JARILLA' ? 'LA ' : 'EL ') + a[1] + ' PARA VIVIR CON TAN POCA <b>AGUA</b>?' }];
      a[2].forEach(function (q, k) { P.push({ vis: '<div class="md-emo">' + a[0] + '</div>' + fila(a[2].slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: (k + 1) + '. <b>' + q[1] + '</b>: ' + q[2] + '.' }); });
      P.push({ vis: fila(MON6.map(function (x) { return ficha(x[0], x[1], x === a ? 'on' : ''); }).join('')) + card('💧 SU CUERPO ESTÁ PREPARADO PARA LA SEQUÍA'), txt: 'CADA PLANTA TIENE SU <b>TRUCO</b> PARA AHORRAR AGUA.' }); return P; });
  } };
  var MOX6 = [['TIENE EL TALLO GORDO', '🫙 GUARDAR AGUA'], ['TIENE ESPINAS EN LUGAR DE HOJAS', '🌞 PERDER MENOS AGUA'], ['SUS RAÍCES BAJAN MUY HONDO', '⬇️ BUSCAR AGUA'], ['TIENE HOJAS CHIQUITAS', '🌞 PERDER MENOS AGUA'], ['SUS RAÍCES SON ANCHAS', '⬇️ BUSCAR AGUA']];
  M.monte_seco_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = MOX6[N.rot(MOX6.length, u)]; return { cons: 'UNA PLANTA DE UN LUGAR SECO <b>' + q[0] + '</b>. ¿PARA QUÉ LE SIRVE?', html: '<div class="md-emo">🌵</div>', ops: ['🫙 GUARDAR AGUA', '🌞 PERDER MENOS AGUA', '⬇️ BUSCAR AGUA'], ok: q[1], ayuda: 'TODO SIRVE PARA EL AGUA: GUARDARLA, NO PERDERLA O IR A BUSCARLA.', bien: '¡SÍ! PARA ' + q[1].slice(q[1].indexOf(' ') + 1) + '.' }; });
  } };
  function pastD6(k) { var s = '<svg viewBox="0 0 300 160" class="md-svg" style="max-width:300px"><rect width="300" height="160" rx="14" fill="#E3F2FD"/><rect y="100" width="300" height="60" fill="#AED581"/>';
    if (k >= 1) s += '<text x="40" y="40" font-size="30">🌧️</text>';
    if (k >= 2) for (var i = 0; i < 14; i++) s += '<path d="M' + (12 + i * 21) + ' 102 l4 -22 l3 22 l5 -18 l2 18" stroke="#33691E" stroke-width="2.5" fill="none"/>';
    if (k >= 3) for (var j = 0; j < 14; j++) s += '<path d="M' + (17 + j * 21) + ' 104 l-3 20 M' + (17 + j * 21) + ' 104 l3 22 M' + (17 + j * 21) + ' 104 l0 26" stroke="#795548" stroke-width="1.5"/>';
    if (k >= 4) s += '<text x="200" y="98" font-size="34">🐄</text><text x="245" y="98" font-size="26">🐑</text>';
    return s + '</svg>'; }
  M.pastizal = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var lug = p && p.r === 'n' ? 'UNA LLANURA DE PASTOS' : 'LA PAMPA';
    escena(el, '', function () { return [{ vis: pastD6(0), txt: lug + ' ES UNA <b>LLANURA</b>: CASI TODO ES PLANO.' },
      { vis: pastD6(1), txt: 'LLUEVE BASTANTE Y LA TIERRA ES <b>MUY BUENA</b>.' },
      { vis: pastD6(2), txt: 'CRECEN SOBRE TODO <b>PASTOS</b>: PLANTAS FINITAS Y BAJAS.' },
      { vis: pastD6(3), txt: 'SUS RAÍCES FINITAS FORMAN UNA <b>RED</b> QUE SOSTIENE LA TIERRA.' },
      { vis: pastD6(4) + card('🌾 LOS PASTOS ALIMENTAN A VACAS Y OVEJAS'), txt: 'HAY POCOS ÁRBOLES. LOS PASTOS SON <b>ALIMENTO</b> DE MUCHOS ANIMALES.' }]; });
  } };
  var PSX6 = [['🌵 CACTUS CON ESPINAS', 0], ['🌳 ALGARROBO DE RAÍCES LARGAS', 0], ['🏜️ LLUEVE POCO', 0], ['🌿 HOJAS CHIQUITAS', 0], ['🌾 PASTOS FINITOS', 1], ['🌧️ LLUEVE BASTANTE', 1], ['🐄 VACAS COMIENDO PASTO', 1], ['🟫 TIERRA MUY BUENA', 1]];
  M.pastizal_x = { tipo: 'ejercicio', render: function (el, p, api) { var n = p && p.r === 'n';
    cajas(el, api, function () { var it = mezclar(PSX6.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(PSX6.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿ES DE ' + (n ? 'UNA ZONA SECA O DE UNA LLANURA DE PASTOS' : 'EL MONTE O DE LA PAMPA') + '?', cajas: n ? ['🏜️ ZONA SECA', '🌾 LLANURA DE PASTOS'] : ['🏜️ MONTE', '🌾 PAMPA'], items: mezclar(it).map(function (x, i) { return { v: 'p' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  function selD6(k, on) { var b = function (i) { return on === i ? 'stroke="#FF6F00" stroke-width="4"' : ''; }, s = '<svg viewBox="0 0 300 190" class="md-svg" style="max-width:300px"><rect width="300" height="190" rx="14" fill="#E8F5E9"/><rect y="170" width="300" height="20" fill="#6D4C41"/>';
    if (k >= 1) s += '<rect x="45" y="40" width="14" height="130" fill="#5D4037"/><ellipse cx="52" cy="38" rx="45" ry="22" fill="#2E7D32" ' + b(1) + '/><rect x="225" y="30" width="14" height="140" fill="#5D4037"/><ellipse cx="232" cy="28" rx="48" ry="22" fill="#2E7D32" ' + b(1) + '/>';
    if (k >= 2) s += '<path d="M120 170 Q100 130 125 100 Q150 70 130 40" stroke="#558B2F" stroke-width="5" fill="none" ' + (on === 2 ? 'style="stroke:#FF6F00"' : '') + '/><text x="122" y="44" font-size="16">🍃</text><text x="104" y="110" font-size="16">🍃</text>';
    if (k >= 3) s += '<text x="160" y="168" font-size="34" ' + (on === 3 ? 'style="filter:drop-shadow(0 0 4px #FF6F00)"' : '') + '>🌿</text><text x="190" y="168" font-size="28">🌿</text>';
    if (k >= 4) s += '<text x="40" y="100" font-size="22">🌸</text>';
    return s + '</svg>'; }
  var SEL6 = [['🌳', 'ÁRBOLES ALTÍSIMOS', 'ARRIBA DE TODO, BUSCANDO LA <b>LUZ</b> DEL SOL'], ['〰️', 'ENREDADERAS', 'SE ENROSCAN EN LOS TRONCOS PARA <b>TREPAR</b> HACIA LA LUZ'], ['🌿', 'HELECHOS', 'ABAJO, EN LA <b>SOMBRA</b> HÚMEDA, CON HOJAS GRANDES'], ['🌸', 'ORQUÍDEAS', 'CRECEN <b>SOBRE</b> LAS RAMAS DE OTROS ÁRBOLES']];
  M.selva_pisos = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var lug = p && p.r === 'n' ? 'LA SELVA' : 'LA SELVA DE MISIONES';
    escena(el, '', function () { var P = [{ vis: selD6(0), txt: 'EN ' + lug + ' LLUEVE MUCHÍSIMO Y HACE CALOR: HAY <b>PLANTAS POR TODOS LADOS</b>.' }];
      SEL6.forEach(function (q, k) { P.push({ vis: selD6(k + 1, k + 1), txt: (k + 1) + '. <b>' + q[1] + '</b>: ' + q[2] + '.' }); });
      P.push({ vis: selD6(4) + card('☀️ TODAS COMPITEN POR LA LUZ'), txt: 'LA SELVA TIENE <b>PISOS</b>: CADA PLANTA SE ACOMODA SEGÚN CUÁNTA LUZ NECESITA.' }); return P; });
  } };
  var SLX6 = [['VIVE ABAJO, EN LA SOMBRA HÚMEDA', '🌿 HELECHO'], ['SE ENROSCA EN LOS TRONCOS PARA SUBIR', '〰️ ENREDADERA'], ['ES ALTÍSIMO Y LLEGA HASTA EL SOL', '🌳 ÁRBOL GIGANTE'], ['CRECE SOBRE LAS RAMAS DE OTRO ÁRBOL', '🌸 ORQUÍDEA']];
  M.selva_pisos_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = SLX6[N.rot(SLX6.length, u)]; return { cons: 'EN LA SELVA, ¿QUÉ PLANTA <b>' + q[0] + '</b>?', html: selD6(4), ops: SLX6.map(function (x) { return x[1]; }), ok: q[1], ayuda: 'ARRIBA, LOS ÁRBOLES; TREPANDO, LAS ENREDADERAS; ABAJO, LOS HELECHOS.', bien: '¡SÍ! ' + q[1].slice(q[1].indexOf(' ') + 1) + '.' }; });
  } };
  var PUN6 = [['🥶', 'MUCHO FRÍO', 'CRECEN <b>BAJITAS</b>, PEGADAS AL SUELO TIBIO'], ['🌬️', 'MUCHO VIENTO', 'FORMAN <b>MATAS</b> REDONDAS QUE EL VIENTO NO ARRANCA'], ['💧', 'POCA AGUA', 'TIENEN HOJAS <b>CHIQUITAS</b> QUE PIERDEN POCA AGUA'], ['☀️', 'SOL MUY FUERTE', 'ALGUNAS TIENEN <b>PELITOS</b> QUE LAS PROTEGEN']];
  M.puna_frio = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var lug = p && p.r === 'n' ? 'LAS MONTAÑAS MUY ALTAS' : 'LA PUNA, EN LO ALTO DE LAS MONTAÑAS';
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🏔️🌱</div>', txt: 'EN ' + lug + ', LA VIDA ES DIFÍCIL PARA LAS PLANTAS.' }];
      PUN6.forEach(function (q, k) { P.push({ vis: fila(PUN6.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')) + card('🌱 ' + q[2].replace(/<\/?b>/g, '')), txt: 'PROBLEMA: ' + q[1] + '. SOLUCIÓN: ' + q[2] + '.' }); });
      P.push({ vis: '<div class="md-emo">🏔️🟢🟢</div>' + card('🌱 PLANTAS BAJITAS, EN MATAS Y CON HOJAS CHIQUITAS'), txt: 'POR ESO EN LO ALTO SE VEN <b>MATAS BAJITAS</b> Y CASI NO HAY ÁRBOLES.' }); return P; });
  } };
  M.puna_frio_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = PUN6[N.rot(PUN6.length, u)]; return { cons: 'EN LO ALTO DE LA MONTAÑA HAY <b>' + q[1] + '</b>. ¿QUÉ HACEN LAS PLANTAS?', html: '<div class="md-emo">🏔️' + q[0] + '</div>', ops: PUN6.map(function (x) { return x[2].replace(/<\/?b>/g, ''); }), ok: q[2].replace(/<\/?b>/g, ''), ayuda: 'FRÍO: BAJITAS. VIENTO: MATAS. POCA AGUA: HOJAS CHIQUITAS. SOL: PELITOS.', bien: '¡SÍ! ' + q[2].replace(/<\/?b>/g, '') + '.' }; });
  } };
  var USO6 = [['🌾', 'TRIGO', ['🌾 GRANOS', '🥣 HARINA', '🍞 PAN']], ['🌸', 'ALGODÓN', ['☁️ MOTITAS', '🧵 HILO', '👕 REMERA']], ['🌳', 'ÁRBOL', ['🪵 TRONCO', '🪚 TABLAS', '🪑 SILLA']], ['🌼', 'MANZANILLA', ['🌼 FLORES', '☀️ SECADAS', '🍵 TÉ']], ['🌽', 'MAÍZ', ['🌽 CHOCLOS', '🫘 GRANOS', '🍿 POCHOCLOS']]];
  M.planta_uso = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Planta', USO6.map(function (x, i) { return [i, x[0] + ' ' + x[1]]; }), 0), function (o) { var a = USO6[+(o.a || 0)] || USO6[0];
      var P = [{ vis: '<div class="md-emo">' + a[0] + '</div><p class="md-big">' + a[1] + '</p>', txt: 'MUCHAS COSAS QUE USAMOS VIENEN DE LAS <b>PLANTAS</b>. MIRÁ ' + (a[1] === 'MANZANILLA' ? 'LA ' : 'EL ') + a[1] + '.' }];
      a[2].forEach(function (s, k) { P.push({ vis: lineaP(a[2].map(function (x) { return [x.split(' ')[0], x.slice(x.indexOf(' ') + 1)]; }), k), txt: (k + 1) + '. ' + s.slice(s.indexOf(' ') + 1) + '.' }); });
      P.push({ vis: lineaP(a[2].map(function (x) { return [x.split(' ')[0], x.slice(x.indexOf(' ') + 1)]; }), 2) + card(a[0] + ' → ' + a[2][2]), txt: (a[1] === 'MANZANILLA' ? 'DE LA ' : 'DEL ') + a[1] + ' SALE ' + a[2][2].slice(a[2][2].indexOf(' ') + 1) + '. ¡GRACIAS, <b>PLANTAS</b>!' }); return P; });
  } };
  M.planta_uso_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var a = USO6[N.rot(USO6.length, u)], f = a[2][2]; return { cons: '¿DE QUÉ PLANTA VIENE ' + f.slice(f.indexOf(' ') + 1) + '?', html: '<div class="md-emo">' + f.split(' ')[0] + '</div>', ops: mezclar([a].concat(mezclar(USO6.filter(function (x) { return x !== a; })).slice(0, 2))).map(function (x) { return x[0] + ' ' + x[1]; }), ok: a[0] + ' ' + a[1], ayuda: 'PAN: TRIGO. REMERA: ALGODÓN. SILLA: ÁRBOL. TÉ: MANZANILLA. POCHOCLOS: MAÍZ.', bien: '¡SÍ! ' + a[1] + '.' }; });
  } };
  var UC6 = [['🍎 MANZANA', 0], ['🍞 PAN', 0], ['🥗 LECHUGA', 0], ['👕 REMERA DE ALGODÓN', 1], ['🧶 HILO', 1], ['🪑 SILLA', 2], ['📄 PAPEL', 2], ['🚪 PUERTA', 2], ['🍵 TÉ DE MANZANILLA', 3], ['🌿 MENTA PARA LA PANZA', 3]];
  M.usos_cajas = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var C = [['🍽️', 'COMIDA'], ['👕', 'ROPA'], ['🪵', 'MADERA Y PAPEL'], ['🍵', 'REMEDIOS CASEROS']], P = [{ vis: fila(C.map(function (c) { return ficha(c[0], c[1]); }).join('')), txt: 'NINA ORDENA LO QUE NOS DAN LAS PLANTAS EN <b>CUATRO GRUPOS</b>.' }];
      C.forEach(function (c, k) { var e = UC6.filter(function (x) { return x[1] === k; }).map(function (x) { return x[0]; }); P.push({ vis: fila(C.map(function (d, j) { return ficha(d[0], d[1], j === k ? 'on' : ''); }).join('')) + card(e.join(' · ')), txt: '<b>' + c[1] + '</b>: ' + e.map(function (x) { return x.slice(x.indexOf(' ') + 1); }).join(', ') + '.' }); });
      P.push({ vis: fila(C.map(function (c) { return ficha(c[0], c[1]); }).join('')) + card('🌱 SIN PLANTAS NO TENDRÍAMOS NADA DE ESTO'), txt: 'POR ESO LAS PLANTAS SON TAN <b>IMPORTANTES</b>.' }); return P; });
  } };
  M.usos_cajas_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = [0, 1, 2, 3].map(function (k) { return pick(UC6.filter(function (x) { return x[1] === k; })); }).concat(mezclar(UC6).slice(0, 2)).filter(function (x, i, a) { return a.indexOf(x) === i; }); return { tit: '¿PARA QUÉ USAMOS ESTA PLANTA?', cajas: ['🍽️ COMIDA', '👕 ROPA', '🪵 MADERA Y PAPEL', '🍵 REMEDIO'], items: mezclar(it).map(function (x, i) { return { v: 'u' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };
  function arbD6(k, on) { var c = function (i, a, b) { return on === i ? '#FF7043' : (a || b); }, s = '<svg viewBox="0 0 300 200" class="md-svg" style="max-width:300px"><rect width="300" height="200" rx="14" fill="#E3F2FD"/><rect y="150" width="300" height="50" fill="#A1887F"/>';
    if (k >= 1) s += '<path d="M150 150 L120 190 M150 150 L150 196 M150 150 L182 188 M150 150 L105 168 M150 150 L198 170" stroke="' + c(1, '#4E342E') + '" stroke-width="5"/>';
    if (k >= 2) s += '<rect x="138" y="80" width="24" height="72" fill="' + c(2, '#6D4C41') + '"/>';
    if (k >= 3) s += '<path d="M150 90 L110 60 M150 86 L190 56 M150 80 L150 46" stroke="' + c(3, '#5D4037') + '" stroke-width="6"/>';
    if (k >= 4) s += '<ellipse cx="150" cy="52" rx="82" ry="42" fill="' + c(4, '#43A047') + '" opacity=".9"/><text x="120" y="45" font-size="16">🍃</text><text x="165" y="60" font-size="16">🍃</text>';
    return s + '</svg>'; }
  var ARB6 = [['RAÍCES', 'BAJO LA TIERRA: LO SOSTIENEN Y TOMAN EL AGUA', 'ESTÁN BAJO LA TIERRA Y TOMAN EL AGUA'], ['TRONCO', 'ES DURO Y DE MADERA: SOSTIENE TODO EL ÁRBOL', 'ES DURO, DE MADERA, Y SOSTIENE EL ÁRBOL'], ['RAMAS', 'SALEN DEL TRONCO Y SE ABREN PARA ARRIBA', 'SALEN DEL TRONCO HACIA LOS COSTADOS'], ['COPA', 'ES LA PARTE DE ARRIBA, LLENA DE HOJAS', 'ES LA PARTE DE ARRIBA, LLENA DE HOJAS']];
  M.arbol_partes = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var ej = p && p.r === 'n' ? 'UN JACARANDÁ O UN PINO' : 'UN JACARANDÁ, UN PALO BORRACHO O UNA TIPA';
    escena(el, '', function () { var P = [{ vis: arbD6(0), txt: 'EN LAS VEREDAS Y LAS PLAZAS DEL BARRIO HAY ÁRBOLES, COMO ' + ej + '.' }];
      ARB6.forEach(function (q, k) { P.push({ vis: arbD6(k + 1, k + 1), txt: (k + 1) + '. <b>' + q[0] + '</b>: ' + q[1] + '.' }); });
      P.push({ vis: arbD6(4) + card('🌳 RAÍZ, TRONCO, RAMAS Y COPA'), txt: 'EL ÁRBOL ES UNA PLANTA <b>GRANDE</b> CON TRONCO DE MADERA.' }); return P; });
  } };
  M.arbol_partes_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = ARB6[N.rot(ARB6.length, u)]; return { cons: 'PISTA: «' + q[2] + '». ¿QUÉ PARTE DEL ÁRBOL ES?', html: arbD6(4), ops: ARB6.map(function (x) { return x[0]; }), ok: q[0], ayuda: 'DE ABAJO HACIA ARRIBA: RAÍCES, TRONCO, RAMAS Y COPA.', bien: '¡SÍ! ' + q[0] + '.' }; });
  } };
  var REG6 = [['😎', 'SOMBRA', 'NOS DAN <b>SOMBRA</b> FRESQUITA EN VERANO'], ['🫁', 'AIRE LIMPIO', 'LIMPIAN EL AIRE Y DAN <b>OXÍGENO</b>'], ['🐦', 'CASA', 'SON <b>CASA</b> DE PÁJAROS E INSECTOS'], ['🍊', 'FRUTOS', 'ALGUNOS NOS DAN <b>FRUTOS</b>']];
  M.arbol_regala = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: arbD6(4), txt: '¿QUÉ NOS <b>REGALAN</b> LOS ÁRBOLES DEL BARRIO?' }];
      REG6.forEach(function (q, k) { P.push({ vis: arbD6(4) + fila(REG6.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: (k + 1) + '. ' + q[2] + '.' }); });
      P.push({ vis: fila(REG6.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('💚 POR ESO LOS CUIDAMOS'), txt: 'LOS CUIDAMOS: LOS <b>REGAMOS</b>, NO LES CLAVAMOS NADA Y NO ARRANCAMOS SUS RAMAS.' }); return P; });
  } };
  var RGX6 = [['💧 REGARLO EN VERANO', 0], ['🌱 PLANTAR UN ARBOLITO', 0], ['🗑️ NO TIRAR BASURA AL PIE', 0], ['🛡️ PONERLE UN TUTOR AL ARBOLITO', 0], ['🔨 CLAVARLE CLAVOS', 1], ['🌿 ARRANCARLE LAS RAMAS', 1], ['✏️ RAYAR EL TRONCO', 1], ['🔥 PRENDER FUEGO CERCA', 1]];
  M.arbol_regala_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(RGX6.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(RGX6.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿CUIDA O LASTIMA AL ÁRBOL?', cajas: ['💚 LO CUIDA', '⚠️ LO LASTIMA'], items: mezclar(it).map(function (x, i) { return { v: 'r' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // ================= NATURALES 3.º · misión 7: cadenas alimentarias =================
  var PC7 = [['🌾', 'PASTO', 0], ['🌳', 'ÁRBOL', 0], ['🥬', 'LECHUGA', 0], ['🌻', 'GIRASOL', 0], ['🐄', 'VACA', 1], ['🐇', 'CONEJO', 1], ['🦊', 'ZORRO', 1], ['🐦', 'PÁJARO', 1], ['🐛', 'ORUGA', 1], ['🧒', 'PERSONA', 1]];
  M.productor_consumidor = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Ser vivo', PC7.map(function (x, i) { return [i, x[0] + ' ' + x[1]]; }), 0), function (o) { var a = PC7[+(o.a || 0)] || PC7[0], pr = !a[2];
      return [{ vis: '<div class="md-emo">' + a[0] + '</div><p class="md-big">' + a[1] + '</p>', txt: 'TODOS LOS SERES VIVOS NECESITAN <b>ALIMENTO</b>. ¿CÓMO LO CONSIGUE ' + (/^(PASTO|ÁRBOL|GIRASOL|CONEJO|ZORRO|PÁJARO)$/.test(a[1]) ? 'EL ' : 'LA ') + a[1] + '?' },
        { vis: '<div class="md-emo">' + a[0] + '</div>' + card('☀️ ¿FABRICA SU COMIDA CON LA LUZ DEL SOL? ' + (pr ? 'SÍ' : 'NO')), txt: pr ? 'SÍ: LAS PLANTAS <b>FABRICAN</b> SU PROPIO ALIMENTO CON LA LUZ.' : 'NO: NO PUEDE FABRICAR SU ALIMENTO.' },
        { vis: '<div class="md-emo">' + a[0] + '</div>' + card(pr ? '🌱 NO NECESITA COMER A OTROS' : '🍽️ COME A OTROS SERES VIVOS'), txt: pr ? 'NO NECESITA COMER A NADIE.' : 'TIENE QUE <b>COMER</b> PLANTAS U OTROS ANIMALES.' },
        { vis: '<div class="md-emo">' + a[0] + '</div>' + card(pr ? '🌱 ES PRODUCTOR' : '🍽️ ES CONSUMIDOR'), txt: pr ? 'POR ESO ES UN <b>PRODUCTOR</b>.' : 'POR ESO ES UN <b>CONSUMIDOR</b>.' },
        { vis: fila(PC7.slice(0, 2).concat(PC7.slice(4, 7)).map(function (x) { return ficha(x[0], x[2] ? 'CONSUMIDOR' : 'PRODUCTOR', x === a ? 'on' : ''); }).join('')) + card('🌱 PLANTAS: PRODUCTORES · 🍽️ ANIMALES: CONSUMIDORES'), txt: 'LAS <b>PLANTAS</b> PRODUCEN; LOS <b>ANIMALES</b> CONSUMEN.' }]; });
  } };
  M.productor_consumidor_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(PC7.filter(function (x) { return !x[2]; })).slice(0, 3).concat(mezclar(PC7.filter(function (x) { return x[2]; })).slice(0, 3)); return { tit: '¿PRODUCTOR O CONSUMIDOR?', cajas: ['🌱 PRODUCTOR', '🍽️ CONSUMIDOR'], items: mezclar(it).map(function (x, i) { return { v: 'c' + i, t: x[0] + ' ' + x[1], c: x[2] }; }) }; }); otro(el);
  } };
  var LA7 = [['☀️', 'LUZ DEL SOL', 'LA <b>LUZ</b> LLEGA A LAS HOJAS'], ['💧', 'AGUA', 'LAS RAÍCES TOMAN <b>AGUA</b> DE LA TIERRA'], ['💨', 'AIRE', 'LAS HOJAS TOMAN <b>AIRE</b>'], ['🍃', 'ALIMENTO', 'CON TODO ESO, LA HOJA FABRICA SU <b>ALIMENTO</b>']];
  M.luz_alimento = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🌱</div>', txt: 'LA PLANTA NO COME COMO NOSOTROS. ¿CÓMO <b>FABRICA</b> SU ALIMENTO?' }];
      LA7.forEach(function (q, k) { P.push({ vis: lineaP(LA7.map(function (x) { return [x[0], x[1]]; }), k), txt: (k + 1) + '. ' + q[2] + '.' }); });
      P.push({ vis: '<div class="md-emo">☀️💧💨➡️🍃</div>' + card('🌱 LUZ + AGUA + AIRE = ALIMENTO'), txt: 'POR ESO UNA PLANTA SIN <b>LUZ</b> NO PUEDE VIVIR.' }); return P; });
  } };
  M.luz_alimento_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, Q = [0, 1, 2];
    elegir(el, api, function () { var k = Q[N.rot(Q.length, u)], ya = LA7.slice(0, 3).filter(function (x, i) { return i !== k; }); return { cons: 'LA PLANTA YA TIENE ' + ya.map(function (x) { return x[1]; }).join(' Y ') + '. ¿QUÉ LE FALTA PARA FABRICAR SU ALIMENTO?', html: '<div class="md-emo">' + ya.map(function (x) { return x[0]; }).join('') + '❔</div>', ops: mezclar([LA7[k][0] + ' ' + LA7[k][1], '🍕 PIZZA', '🪨 PIEDRAS']), ok: LA7[k][0] + ' ' + LA7[k][1], ayuda: 'NECESITA LUZ, AGUA Y AIRE.', bien: '¡SÍ! ' + LA7[k][1] + '.' }; });
  } };
  var DT7 = [['🐄', 'VACA', 'PASTO', 0], ['🐇', 'CONEJO', 'ZANAHORIAS Y HOJAS', 0], ['🐑', 'OVEJA', 'PASTO', 0], ['🦁', 'LEÓN', 'OTROS ANIMALES', 1], ['🦊', 'ZORRO', 'CONEJOS Y RATONES', 1], ['🦅', 'ÁGUILA', 'PECES Y RATONES', 1], ['🐻', 'OSO', 'FRUTAS Y PECES', 2], ['🐷', 'CERDO', 'DE TODO', 2], ['🧒', 'PERSONA', 'VERDURAS Y CARNE', 2]];
  var TIP7 = ['🌿 HERBÍVORO', '🥩 CARNÍVORO', '🍽️ OMNÍVORO'];
  M.dieta_tipo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Animal', DT7.map(function (x, i) { return [i, x[0] + ' ' + x[1]]; }), 0), function (o) { var a = DT7[+(o.a || 0)] || DT7[0], d = ['SOLO COME <b>PLANTAS</b>', 'COME <b>OTROS ANIMALES</b>', 'COME <b>PLANTAS Y ANIMALES</b>'][a[3]];
      return [{ vis: '<div class="md-emo">' + a[0] + '</div>', txt: 'LOS CONSUMIDORES NO COMEN TODOS LO MISMO. ¿QUÉ COME ' + (/^(LEÓN|ZORRO|ÁGUILA|OSO|CERDO|CONEJO)$/.test(a[1]) ? 'EL ' : 'LA ') + a[1] + '?' },
        { vis: '<div class="md-emo">' + a[0] + '</div>' + card('🍽️ COME ' + a[2]), txt: 'COME ' + a[2] + '.' },
        { vis: '<div class="md-emo">' + a[0] + '</div>' + card('🍽️ COME ' + a[2]), txt: 'O SEA: ' + d + '.' },
        { vis: '<div class="md-emo">' + a[0] + '</div>' + card(TIP7[a[3]]), txt: 'ES UN <b>' + TIP7[a[3]].slice(TIP7[a[3]].indexOf(' ') + 1) + '</b>.' },
        { vis: fila(TIP7.map(function (t, i) { return ficha(t.split(' ')[0], t.slice(t.indexOf(' ') + 1), i === a[3] ? 'on' : ''); }).join('')) + card('🌿 PLANTAS · 🥩 ANIMALES · 🍽️ DE TODO'), txt: 'HERBÍVORO: PLANTAS. CARNÍVORO: ANIMALES. <b>OMNÍVORO</b>: DE TODO.' }]; });
  } };
  M.dieta_tipo_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = [0, 1, 2].map(function (k) { return mezclar(DT7.filter(function (x) { return x[3] === k; })).slice(0, 2); }).reduce(function (a, b) { return a.concat(b); }, []); return { tit: '¿QUÉ COME? ELEGÍ SU GRUPO.', cajas: TIP7, items: mezclar(it).map(function (x, i) { return { v: 'd' + i, t: x[0] + ' ' + x[1] + ': ' + x[2], c: x[3] }; }) }; }); otro(el);
  } };
  var DD7 = [['🦷', 'DIENTES PLANOS', 'PARA <b>MOLER</b> PASTO Y HOJAS', 0, '🐄'], ['🔪', 'COLMILLOS FILOSOS', 'PARA <b>DESGARRAR</b> CARNE', 1, '🦁'], ['🦷🔪', 'DE LOS DOS TIPOS', 'PARA COMER <b>DE TODO</b>', 2, '🧒']];
  M.dientes_dieta = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">😁</div>', txt: 'LOS <b>DIENTES</b> DE UN ANIMAL DAN UNA PISTA DE LO QUE COME.' }];
      DD7.forEach(function (q, k) { P.push({ vis: '<div class="md-emo">' + q[4] + '</div>' + fila(DD7.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: q[4] + ' ' + q[1] + ': ' + q[2] + '. ES ' + TIP7[q[3]].slice(TIP7[q[3]].indexOf(' ') + 1) + '.' }); });
      P.push({ vis: fila(DD7.map(function (x) { return ficha(x[4], TIP7[x[3]].slice(TIP7[x[3]].indexOf(' ') + 1)); }).join('')) + card('😁 MIRÁ TUS DIENTES: ¡TENÉS DE LOS DOS!'), txt: 'LAS PERSONAS TENEMOS DIENTES PLANOS Y COLMILLOS: SOMOS <b>OMNÍVOROS</b>.' }); return P; });
  } };
  M.dientes_dieta_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = DD7[N.rot(DD7.length, u)]; return { cons: 'UN ANIMAL TIENE <b>' + q[1] + '</b>. ¿QUÉ ES?', html: '<div class="md-emo">' + q[0] + '</div>', ops: TIP7, ok: TIP7[q[3]], ayuda: 'PLANOS: MUELE PLANTAS. FILOSOS: CARNE. LOS DOS: DE TODO.', bien: '¡SÍ! ' + TIP7[q[3]].slice(TIP7[q[3]].indexOf(' ') + 1) + '.' }; });
  } };
  var CAD7 = [['EL CAMPO', [['🌾', 'PASTO'], ['🐇', 'CONEJO'], ['🦊', 'ZORRO']]], ['LA LAGUNA', [['🌿', 'ALGAS'], ['🐟', 'PEZ CHICO'], ['🐊', 'YACARÉ']]], ['EL JARDÍN', [['🍃', 'HOJA'], ['🐛', 'ORUGA'], ['🐦', 'PÁJARO']]], ['EL MAR', [['🦐', 'KRILL'], ['🐟', 'PEZ'], ['🦭', 'FOCA']]]];
  CAD7[3][1].unshift(['🌿', 'ALGAS']);
  M.cadena_armar = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Lugar', CAD7.map(function (x, i) { return [i, x[0]]; }), 0), function (o) { var c = CAD7[+(o.c || 0)] || CAD7[0], L = c[1];
      var P = [{ vis: '<div class="md-emo">' + L.map(function (x) { return x[0]; }).join(' ') + '</div>', txt: 'EN ' + c[0] + ', NINA ARMA UNA <b>CADENA ALIMENTARIA</b>: QUIÉN COME A QUIÉN.' }];
      L.forEach(function (x, k) { P.push({ vis: lineaP(L, k), txt: k === 0 ? '1. EMPIEZA CON UN <b>PRODUCTOR</b>: ' + x[1] + '.' : (k + 1) + '. ' + L[k - 1][1] + ' ES COMIDO POR <b>' + x[1] + '</b>.' }); });
      P.push({ vis: lineaP(L, L.length - 1) + card('➡️ LA FLECHA VA DEL QUE ES COMIDO AL QUE COME'), txt: 'CADA SER VIVO ES UN <b>ESLABÓN</b> DE LA CADENA.' }); return P; });
  } };
  M.cadena_armar_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    ordenar(el, api, function () { var c = CAD7[N.rot(CAD7.length, u)]; return { cons: 'ORDENÁ LA CADENA DE ' + c[0] + ', EMPEZANDO POR EL PRODUCTOR.', items: c[1].map(function (x) { return x[0] + ' ' + x[1]; }), bien: '¡MUY BIEN! PRIMERO EL PRODUCTOR, DESPUÉS QUIEN LO COME.' }; });
  } };
  var FS7 = [['🌾', 'PASTO', '🐇', 'CONEJO'], ['🐇', 'CONEJO', '🦊', 'ZORRO'], ['🍃', 'HOJA', '🐛', 'ORUGA'], ['🐛', 'ORUGA', '🐦', 'PÁJARO'], ['🌿', 'ALGAS', '🐟', 'PEZ']];
  M.flecha_sentido = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Pareja', FS7.map(function (x, i) { return [i, x[1] + ' Y ' + x[3]]; }), 0), function (o) { var a = FS7[+(o.a || 0)] || FS7[0], fl = function (ok) { return '<div class="md-emo">' + (ok ? a[0] + ' ➡️ ' + a[2] : a[2] + ' ➡️ ' + a[0]) + '</div>'; };
      return [{ vis: '<div class="md-emo">' + a[0] + '  ' + a[2] + '</div>', txt: '¿HACIA DÓNDE VA LA <b>FLECHA</b> ENTRE ' + a[1] + ' Y ' + a[3] + '?' },
        { vis: '<div class="md-emo">' + a[2] + '🍽️' + a[0] + '</div>', txt: 'PRIMERO PENSAMOS: ¿QUIÉN COME A QUIÉN? ' + a[3] + ' COME ' + a[1] + '.' },
        { vis: fl(1) + card('✅ ' + a[1] + ' ➡️ ' + a[3]), txt: 'LA FLECHA VA DEL QUE <b>ES COMIDO</b> AL QUE <b>COME</b>: ' + a[1] + ' ➡️ ' + a[3] + '.' },
        { vis: fl(0) + card('❌ ESTA FLECHA ESTÁ AL REVÉS'), txt: 'SI LA DIBUJAMOS AL REVÉS, DIRÍA QUE ' + a[1] + ' COME ' + a[3] + '. ¡NO!' },
        { vis: fl(1) + card('➡️ LA FLECHA MUESTRA HACIA DÓNDE VA EL ALIMENTO'), txt: 'LA FLECHA MUESTRA HACIA DÓNDE <b>PASA EL ALIMENTO</b>.' }]; });
  } };
  M.flecha_sentido_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var a = FS7[N.rot(FS7.length, u)], b = a[1] + ' ➡️ ' + a[3], m = a[3] + ' ➡️ ' + a[1]; return { cons: a[3] + ' COME ' + a[1] + '. ¿CÓMO VA LA FLECHA?', html: '<div class="md-emo">' + a[0] + ' ' + a[2] + '</div>', ops: mezclar([a[0] + ' ' + b, a[2] + ' ' + m]), ok: a[0] + ' ' + b, ayuda: 'LA FLECHA VA DEL QUE ES COMIDO AL QUE COME.', bien: '¡SÍ! ' + b + '.' }; });
  } };
  var FE7 = [['🌾', 'PASTO', [['🐇', 'LOS CONEJOS NO TIENEN QUÉ COMER'], ['🐇📉', 'HAY CADA VEZ MENOS CONEJOS'], ['🦊📉', 'LOS ZORROS TAMBIÉN PASAN HAMBRE']]], ['🐇', 'CONEJO', [['🌾📈', 'EL PASTO CRECE MUCHO'], ['🦊', 'LOS ZORROS NO TIENEN QUÉ COMER'], ['🦊📉', 'HAY CADA VEZ MENOS ZORROS']]], ['🦊', 'ZORRO', [['🐇📈', 'NADIE COME A LOS CONEJOS: HAY MUCHÍSIMOS'], ['🌾📉', 'LOS CONEJOS SE COMEN TODO EL PASTO'], ['🐇📉', 'SIN PASTO, LOS CONEJOS PASAN HAMBRE']]]];
  M.falta_eslabon = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('f', 'Falta', FE7.map(function (x, i) { return [i, x[0] + ' ' + x[1]]; }), 0), function (o) { var f = FE7[+(o.f || 0)] || FE7[0], C = [['🌾', 'PASTO'], ['🐇', 'CONEJO'], ['🦊', 'ZORRO']].map(function (x) { return x[1] === f[1] ? ['❌', 'SIN ' + x[1]] : x; });
      var P = [{ vis: lineaP([['🌾', 'PASTO'], ['🐇', 'CONEJO'], ['🦊', 'ZORRO']], 2), txt: 'ESTA ES LA CADENA DEL CAMPO. ¿QUÉ PASA SI FALTA UN <b>ESLABÓN</b>?' }, { vis: lineaP(C, 2) + card('❌ DESAPARECE ' + (f[1] === 'PASTO' ? 'EL PASTO' : 'EL ' + f[1])), txt: 'SUPONGAMOS QUE DESAPARECE ' + (f[1] === 'PASTO' ? 'EL PASTO' : 'EL ' + f[1]) + '…' }];
      f[2].forEach(function (q, k) { P.push({ vis: lineaP(C, 2) + card(q[0] + ' ' + q[1]), txt: (k + 1) + '. ' + q[1] + '.' }); });
      P.push({ vis: lineaP(C, 2) + card('🔗 SI FALTA UNO, CAMBIAN TODOS'), txt: 'EN UNA CADENA, TODOS <b>DEPENDEN</b> DE TODOS.' }); return P; });
  } };
  M.falta_eslabon_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, Q = [['EL PASTO', 'LOS CONEJOS NO TIENEN QUÉ COMER', ['HAY MÁS CONEJOS QUE NUNCA', 'NO CAMBIA NADA']], ['LOS ZORROS', 'HAY MUCHÍSIMOS CONEJOS', ['NO QUEDA NINGÚN CONEJO', 'NO CAMBIA NADA']], ['LOS CONEJOS', 'LOS ZORROS NO TIENEN QUÉ COMER', ['LOS ZORROS COMEN MÁS QUE NUNCA', 'NO CAMBIA NADA']]];
    elegir(el, api, function () { var q = Q[N.rot(Q.length, u)]; return { cons: 'EN LA CADENA 🌾 ➡️ 🐇 ➡️ 🦊 DESAPARECEN <b>' + q[0] + '</b>. ¿QUÉ PASA?', html: '<div class="md-emo">❌</div>', ops: mezclar([q[1]].concat(q[2])), ok: q[1], ayuda: 'PENSÁ QUIÉN SE COMÍA AL QUE FALTA, Y A QUIÉN SE COMÍA ÉL.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };
  var EC7 = [['🔥', 'QUEMAR LOS PASTIZALES', 'SE QUEDAN SIN COMIDA LOS QUE COMEN PASTO'], ['🎯', 'CAZAR A LOS ZORROS', 'HAY DEMASIADOS CONEJOS Y SE ACABA EL PASTO'], ['🧪', 'TIRAR BASURA AL RÍO', 'MUEREN LAS ALGAS Y LOS PECES SE QUEDAN SIN COMIDA'], ['🪓', 'TALAR EL BOSQUE', 'LOS PÁJAROS Y LOS INSECTOS PIERDEN SU ALIMENTO']];
  M.eslabon_cuidar = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🧑‍🌾🔗</div>', txt: 'A VECES, LAS <b>PERSONAS</b> ROMPEMOS UNA CADENA SIN DARNOS CUENTA.' }];
      EC7.forEach(function (q, k) { P.push({ vis: '<div class="md-emo">' + q[0] + '</div>' + card(q[1] + ' ➡️ ' + q[2]), txt: 'SI ALGUIEN SALE A <b>' + q[1] + '</b>: ' + q[2] + '.' }); });
      P.push({ vis: fila(EC7.map(function (x) { return ficha(x[0], '🚫'); }).join('')) + card('💚 CUIDANDO CADA ESLABÓN, CUIDAMOS TODA LA CADENA'), txt: 'POR ESO HAY QUE <b>CUIDAR</b> A TODOS LOS SERES VIVOS.' }); return P; });
  } };
  M.eslabon_cuidar_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = EC7[N.rot(EC7.length, u)]; return { cons: 'ALGUIEN DECIDE <b>' + q[1] + '</b>. ¿QUÉ PUEDE PASAR?', html: '<div class="md-emo">' + q[0] + '</div>', ops: mezclar([q[2]].concat(mezclar(EC7.filter(function (x) { return x !== q; })).slice(0, 2).map(function (x) { return x[2]; }))), ok: q[2], ayuda: 'PENSÁ QUÉ ESLABÓN SE ROMPE Y QUIÉN SE QUEDA SIN COMIDA.', bien: '¡SÍ! LA CADENA SE ROMPE.' }; });
  } };

  // ================= NATURALES 3.º · misión 8: alimentos y salud =================
  var ORI8 = ['🌱 VEGETAL', '🐄 ANIMAL', '🧂 MINERAL'], ORX8 = ['VIENE DE UNA <b>PLANTA</b>', 'VIENE DE UN <b>ANIMAL</b>', 'NO VIENE DE UN SER VIVO: SALE DE LA <b>NATURALEZA</b>'];
  var OA8 = [['🍎', 'LA', 'MANZANA', 0, 'DE UN ÁRBOL'], ['🥕', 'LA', 'ZANAHORIA', 0, 'DE UNA PLANTA DE LA HUERTA'], ['🍞', 'EL', 'PAN', 0, 'DEL TRIGO, QUE ES UNA PLANTA'], ['🥛', 'LA', 'LECHE', 1, 'DE LA VACA'], ['🥚', 'EL', 'HUEVO', 1, 'DE LA GALLINA'], ['🍯', 'LA', 'MIEL', 1, 'DE LAS ABEJAS'], ['💧', 'EL', 'AGUA', 2, 'DE RÍOS, LLUVIA Y NAPAS'], ['🧂', 'LA', 'SAL', 2, 'DEL MAR O DE LAS SALINAS']];
  M.origen_alimento = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Alimento', OA8.map(function (x, i) { return [i, x[0] + ' ' + x[2]]; }), 0), function (o) { var a = OA8[+(o.a || 0)] || OA8[0], t = ORI8[a[3]];
      return [{ vis: '<div class="md-emo">' + a[0] + '</div><p class="md-big">' + a[2] + '</p>', txt: 'TODO LO QUE COMEMOS VIENE DE ALGÚN LUGAR. ¿DE DÓNDE VIENE ' + a[1] + ' ' + a[2] + '?' },
        { vis: '<div class="md-emo">' + a[0] + '</div>' + card('📍 VIENE ' + a[4]), txt: 'VIENE <b>' + a[4] + '</b>.' },
        { vis: '<div class="md-emo">' + a[0] + '</div>' + card(t), txt: ORX8[a[3]] + ': ES DE ORIGEN <b>' + t.slice(t.indexOf(' ') + 1) + '</b>.' },
        { vis: fila(ORI8.map(function (x, i) { return ficha(x.split(' ')[0], x.slice(x.indexOf(' ') + 1), i === a[3] ? 'on' : ''); }).join('')) + card('🌱 PLANTAS · 🐄 ANIMALES · 🧂 NATURALEZA'), txt: 'LOS ALIMENTOS PUEDEN SER DE ORIGEN VEGETAL, ANIMAL O <b>MINERAL</b>.' }]; });
  } };
  M.origen_alimento_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = [0, 1, 2].map(function (k) { return mezclar(OA8.filter(function (x) { return x[3] === k; })).slice(0, 2); }).reduce(function (a, b) { return a.concat(b); }, []); return { tit: '¿DE DÓNDE VIENE CADA ALIMENTO?', cajas: ORI8, items: mezclar(it).map(function (x, i) { return { v: 'o' + i, t: x[0] + ' ' + x[2], c: x[3] }; }) }; }); otro(el);
  } };
  var CM8 = [['EL PAN', [['🌾', 'TRIGO', 'EN EL CAMPO SE COSECHA EL <b>TRIGO</b>'], ['⚙️', 'HARINA', 'EN EL MOLINO SE MUELE Y SE HACE <b>HARINA</b>'], ['🍞', 'PAN', 'EN LA PANADERÍA SE AMASA Y SE HORNEA EL <b>PAN</b>']]],
    ['EL QUESO', [['🐄', 'VACA', 'EN EL TAMBO SE ORDEÑA A LA <b>VACA</b>'], ['🥛', 'LECHE', 'LA <b>LECHE</b> VIAJA A LA FÁBRICA'], ['🧀', 'QUESO', 'EN LA FÁBRICA SE HACE EL <b>QUESO</b>']]],
    ['LA SALSA', [['🍅', 'TOMATES', 'EN LA HUERTA SE COSECHAN LOS <b>TOMATES</b>'], ['🔥', 'COCCIÓN', 'EN LA FÁBRICA SE <b>COCINAN</b>'], ['🥫', 'SALSA', 'SE GUARDA LA <b>SALSA</b> EN LATAS']]]];
  M.del_campo_mesa = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Alimento', CM8.map(function (x, i) { return [i, x[0]]; }), 0), function (o) { var c = CM8[+(o.c || 0)] || CM8[0], L = c[1];
      var P = [{ vis: '<div class="md-emo">🚜 ➜ 🏭 ➜ 🛒</div>', txt: 'ANTES DE LLEGAR A LA MESA, ' + c[0] + ' HACE UN LARGO <b>VIAJE</b>.' }];
      L.forEach(function (x, k) { P.push({ vis: lineaP(L, k), txt: (k + 1) + '. ' + x[2] + '.' }); });
      P.push({ vis: lineaP(L, L.length - 1) + card('🚜 ➜ 🏭 ➜ 🛒 DEL CAMPO A LA MESA'), txt: 'DESPUÉS LO LLEVAN AL NEGOCIO Y LLEGA A NUESTRA <b>MESA</b>.' }); return P; });
  } };
  M.del_campo_mesa_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    ordenar(el, api, function () { var c = CM8[N.rot(CM8.length, u)]; return { cons: 'ORDENÁ EL VIAJE DE ' + c[0] + ', DESDE EL CAMPO.', items: c[1].map(function (x) { return x[0] + ' ' + x[1]; }), bien: '¡MUY BIEN! DEL CAMPO A LA MESA.' }; });
  } };
  var GR8 = ['🥦 FRUTAS Y VERDURAS', '🍞 CEREALES Y LEGUMBRES', '🥛 LÁCTEOS', '🍗 CARNES Y HUEVOS', '🍬 DULCES Y GRASAS'];
  var GA8 = [['🍎', 'MANZANA', 0], ['🥕', 'ZANAHORIA', 0], ['🍌', 'BANANA', 0], ['🍚', 'ARROZ', 1], ['🍝', 'FIDEOS', 1], ['🍞', 'PAN', 1], ['🥛', 'LECHE', 2], ['🧀', 'QUESO', 2], ['🍗', 'POLLO', 3], ['🐟', 'PESCADO', 3], ['🥚', 'HUEVO', 3], ['🍬', 'CARAMELOS', 4], ['🍫', 'CHOCOLATE', 4], ['🧈', 'MANTECA', 4]];
  function gnom8(k) { return GR8[k].slice(GR8[k].indexOf(' ') + 1); }
  M.grupo_alimento = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Alimento', GA8.map(function (x, i) { return [i, x[0] + ' ' + x[1]]; }), 0), function (o) { var a = GA8[+(o.a || 0)] || GA8[0];
      return [{ vis: '<div class="md-emo">' + a[0] + '</div><p class="md-big">' + a[1] + '</p>', txt: 'LOS ALIMENTOS QUE SE PARECEN SE JUNTAN EN <b>GRUPOS</b>. ¿EN CUÁL VA ' + a[1] + '?' },
        { vis: '<div class="md-emo">' + a[0] + ' ➜ ' + GR8[a[2]].split(' ')[0] + '</div>', txt: 'PENSAMOS QUÉ TIPO DE ALIMENTO ES Y BUSCAMOS SU GRUPO.' },
        { vis: '<div class="md-emo">' + a[0] + '</div>' + card(GR8[a[2]]), txt: a[1] + ' VA EN EL GRUPO DE <b>' + gnom8(a[2]) + '</b>.' },
        { vis: fila(GR8.map(function (x, i) { return ficha(x.split(' ')[0], gnom8(i), i === a[2] ? 'on' : ''); }).join('')) + card('🍽️ CINCO GRUPOS DE ALIMENTOS'), txt: 'HAY <b>CINCO</b> GRUPOS. CADA ALIMENTO VA EN UNO.' }]; });
  } };
  M.grupo_alimento_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var a = GA8[N.rot(GA8.length, u)], ot = mezclar([0, 1, 2, 3, 4].filter(function (k) { return k !== a[2]; })).slice(0, 2); return { cons: '¿EN QUÉ GRUPO VA <b>' + a[1] + '</b>?', html: '<div class="md-emo">' + a[0] + '</div>', ops: mezclar([GR8[a[2]], GR8[ot[0]], GR8[ot[1]]]), ok: GR8[a[2]], ayuda: 'PENSÁ: ¿ES FRUTA, CEREAL, LÁCTEO, CARNE O GOLOSINA?', bien: '¡SÍ! ' + gnom8(a[2]) + '.' }; });
  } };
  var PS8 = ['NOS AYUDAN A <b>NO ENFERMARNOS</b>', 'NOS DAN <b>ENERGÍA</b> PARA JUGAR', 'HACEN FUERTES LOS <b>HUESOS</b> Y LOS DIENTES', 'NOS AYUDAN A <b>CRECER</b>', 'SOLO <b>DE VEZ EN CUANDO</b>: TIENEN MUCHA AZÚCAR O GRASA'];
  M.para_que_sirve = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🍽️❓</div>', txt: 'CADA GRUPO DE ALIMENTOS LE DA ALGO DISTINTO A NUESTRO <b>CUERPO</b>.' }];
      GR8.forEach(function (g, k) { P.push({ vis: fila(GR8.slice(0, k + 1).map(function (x, j) { return ficha(x.split(' ')[0], gnom8(j), j === k ? 'on' : ''); }).join('')) + card(g + ': ' + PS8[k].replace(/<\/?b>/g, '')), txt: gnom8(k) + ': ' + PS8[k] + '.' }); });
      P.push({ vis: fila(GR8.slice(0, 4).map(function (x) { return ficha(x.split(' ')[0], '✅'); }).join('')) + card('💪 COMEMOS UN POCO DE CADA GRUPO'), txt: 'POR ESO CONVIENE COMER <b>VARIADO</b>.' }); return P; });
  } };
  M.para_que_sirve_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(4, u), ot = mezclar([0, 1, 2, 3].filter(function (j) { return j !== k; })).slice(0, 2); return { cons: '¿QUÉ GRUPO ' + PS8[k].replace(/<\/?b>/g, '').replace(/^NOS AYUDAN|^NOS DAN|^HACEN/, function (m) { return { 'NOS AYUDAN': 'NOS AYUDA', 'NOS DAN': 'NOS DA', 'HACEN': 'HACE' }[m]; }) + '?', html: '<div class="md-emo">💪</div>', ops: mezclar([GR8[k], GR8[ot[0]], GR8[ot[1]]]), ok: GR8[k], ayuda: 'FRUTAS: SALUD. CEREALES: ENERGÍA. LÁCTEOS: HUESOS. CARNES: CRECER.', bien: '¡SÍ! ' + gnom8(k) + '.' }; });
  } };
  var PL8 = [['🥗', 'VERDURAS Y FRUTAS', '#7cc04b', 'LA <b>MITAD</b> DEL PLATO: VERDURAS Y FRUTAS', 50], ['🍚', 'CEREALES O LEGUMBRES', '#f4c542', 'UN <b>CUARTO</b>: CEREALES O LEGUMBRES', 25], ['🍗', 'CARNE O HUEVO', '#e8735a', 'EL OTRO <b>CUARTO</b>: CARNE, PESCADO O HUEVO', 25]];
  var MEN8 = [['ALMUERZO', ['🥗 ENSALADA', '🍚 ARROZ', '🍗 POLLO']], ['CENA', ['🎃 ZAPALLO', '🍝 FIDEOS', '🥚 HUEVO']], ['OTRO DÍA', ['🥦 BRÓCOLI', '🥔 PURÉ', '🐟 PESCADO']]];
  function plato8(n) { var g = [], a = 0; PL8.forEach(function (x, k) { var c = k < n ? x[2] : '#e6e6e6'; g.push(c + ' ' + a + '% ' + (a + x[4]) + '%'); a += x[4]; });
    return '<div style="width:150px;height:150px;border-radius:50%;margin:6px auto;border:8px solid #fff;box-shadow:0 0 0 3px #ccc;background:conic-gradient(' + g.join(',') + ')"></div>'; }
  M.plato_armar = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('m', 'Comida', MEN8.map(function (x, i) { return [i, x[0]]; }), 0), function (o) { var m = MEN8[+(o.m || 0)] || MEN8[0];
      var P = [{ vis: plato8(0), txt: 'NINA ARMA UN <b>PLATO SALUDABLE</b> PARA ' + (m[0] === 'OTRO DÍA' ? 'OTRO DÍA' : 'LA ' + m[0]).replace('LA ALMUERZO', 'EL ALMUERZO') + '.' }];
      PL8.forEach(function (x, k) { P.push({ vis: plato8(k + 1) + card(m[1][k]), txt: (k + 1) + '. ' + x[3] + ': ' + m[1][k].slice(m[1][k].indexOf(' ') + 1) + '.' }); });
      P.push({ vis: plato8(3) + card('💧 Y PARA TOMAR, AGUA'), txt: 'PARA TOMAR, LO MEJOR ES EL <b>AGUA</b>.' }); return P; });
  } };
  M.plato_armar_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(3, u), m = MEN8[Math.floor(Math.random() * MEN8.length)], ya = m[1].filter(function (x, j) { return j !== k; }); return { cons: 'EL PLATO TIENE ' + ya.map(function (x) { return x.slice(x.indexOf(' ') + 1); }).join(' Y ') + '. ¿QUÉ LE FALTA PARA SER SALUDABLE?', html: '<div class="md-emo">' + ya.map(function (x) { return x.split(' ')[0]; }).join('') + '❔</div>', ops: PL8.map(function (x) { return x[0] + ' ' + x[1]; }), ok: PL8[k][0] + ' ' + PL8[k][1], ayuda: 'MITAD VERDURAS, UN CUARTO CEREALES, UN CUARTO CARNE O HUEVO.', bien: '¡SÍ! ' + PL8[k][1] + '.' }; });
  } };
  var CV8 = [['🍎', 'FRUTA', 0], ['🥦', 'VERDURAS', 0], ['💧', 'AGUA', 0], ['🥛', 'LECHE', 0], ['🍞', 'PAN', 0], ['🍬', 'GOLOSINAS', 1], ['🥤', 'GASEOSA', 1], ['🍟', 'PAPAS FRITAS', 1], ['🍰', 'TORTA', 1], ['🍭', 'CHUPETÍN', 1]];
  var CVC8 = ['📅 TODOS LOS DÍAS', '🎉 DE VEZ EN CUANDO'];
  M.cada_dia = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var d = CV8.filter(function (x) { return !x[2]; }), v = CV8.filter(function (x) { return x[2]; });
      return [{ vis: '<div class="md-emo">📅🎉</div>', txt: 'HAY ALIMENTOS PARA <b>TODOS LOS DÍAS</b> Y OTROS PARA DE VEZ EN CUANDO.' },
        { vis: fila(d.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card(CVC8[0]), txt: 'FRUTAS, VERDURAS, LECHE, PAN Y AGUA: <b>TODOS LOS DÍAS</b>.' },
        { vis: fila(v.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card(CVC8[1]), txt: 'GOLOSINAS, GASEOSA, TORTA Y PAPAS FRITAS: <b>DE VEZ EN CUANDO</b>.' },
        { vis: '<div class="md-emo">🍬🍟 ➜ 🧂🍯🧈</div>' + card('TIENEN MUCHA AZÚCAR, GRASA O SAL'), txt: '¿POR QUÉ? TIENEN MUCHA <b>AZÚCAR</b>, GRASA O SAL.' },
        { vis: '<div class="md-emo">🎂</div>' + card('🎉 UN CUMPLEAÑOS, SÍ. TODOS LOS DÍAS, NO'), txt: 'UNA TORTA EN UN CUMPLEAÑOS ESTÁ BIEN; TODOS LOS DÍAS, <b>NO</b>.' }]; });
  } };
  M.cada_dia_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(CV8.filter(function (x) { return !x[2]; })).slice(0, 3).concat(mezclar(CV8.filter(function (x) { return x[2]; })).slice(0, 3)); return { tit: '¿CUÁNDO CONVIENE COMERLO?', cajas: CVC8, items: mezclar(it).map(function (x, i) { return { v: 'v' + i, t: x[0] + ' ' + x[1], c: x[2] }; }) }; }); otro(el);
  } };
  function oct8(t) { return '<span style="display:inline-flex;align-items:center;justify-content:center;width:86px;height:86px;background:#111;color:#fff;font-size:11px;font-weight:800;text-align:center;line-height:1.15;padding:8px;box-sizing:border-box;margin:3px;clip-path:polygon(30% 0,70% 0,100% 30%,100% 70%,70% 100%,30% 100%,0 70%,0 30%)">' + t + '</span>'; }
  var SE8 = [['🍪', 'LAS', 'GALLETITAS', ['AZÚCARES', 'GRASAS', 'CALORÍAS']], ['🥤', 'LA', 'GASEOSA', ['AZÚCARES', 'CALORÍAS']], ['🥔', 'LAS', 'PAPAS DE PAQUETE', ['SODIO', 'GRASAS', 'CALORÍAS']], ['🧃', 'EL', 'JUGO EN CAJA', ['AZÚCARES']], ['🥛', 'LA', 'LECHE', []], ['💧', 'EL', 'AGUA', []]];
  var SEX8 = { 'AZÚCARES': 'TIENE MUCHA <b>AZÚCAR</b>', 'GRASAS': 'TIENE MUCHA <b>GRASA</b>', 'SODIO': 'TIENE MUCHA <b>SAL</b> (EL SODIO ES SAL)', 'CALORÍAS': 'TIENE MUCHAS <b>CALORÍAS</b>: ENERGÍA DE MÁS' };
  function sellos8(s) { return s.length ? '<div class="md-fila">' + s.map(function (x) { return oct8('EXCESO EN ' + x); }).join('') + '</div>' : card('✅ SIN SELLOS'); }
  M.etiqueta_sellos = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Producto', SE8.map(function (x, i) { return [i, x[0] + ' ' + x[2]]; }), 0), function (o) { var a = SE8[+(o.a || 0)] || SE8[0], s = a[3];
      var P = [{ vis: '<div class="md-emo">' + a[0] + '</div><p class="md-big">' + a[2] + '</p>', txt: 'EN EL SUPER, NINA MIRA EL PAQUETE DE ' + a[1] + ' ' + a[2] + '.' },
        { vis: '<div class="md-emo">' + a[0] + '🔍</div>' + sellos8(s), txt: s.length ? 'BUSCA LOS <b>SELLOS NEGROS</b>: TIENE ' + s.length + '.' : 'BUSCA LOS <b>SELLOS NEGROS</b>: ¡NO TIENE NINGUNO!' }];
      s.forEach(function (x) { P.push({ vis: oct8('EXCESO EN ' + x), txt: 'EXCESO EN ' + x + ': ' + SEX8[x] + '.' }); });
      P.push({ vis: sellos8(s) + card(s.length ? '⚫ MÁS SELLOS: COMERLO DE VEZ EN CUANDO' : '✅ SIN SELLOS: PUEDE SER DE TODOS LOS DÍAS'), txt: 'CUANTOS MÁS SELLOS, MENOS SEGUIDO CONVIENE <b>COMERLO</b>.' }); return P; });
  } };
  M.etiqueta_sellos_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, Q = [[0, 4], [1, 5], [2, 3], [0, 3], [2, 4], [1, 3]];
    elegir(el, api, function () { var q = Q[N.rot(Q.length, u)], a = SE8[q[0]], b = SE8[q[1]]; return { cons: '¿CUÁL TIENE <b>MENOS SELLOS</b> Y CONVIENE MÁS SEGUIDO?', html: '<div style="text-align:center"><b>' + a[0] + ' ' + a[2] + '</b>' + sellos8(a[3]) + '<b>' + b[0] + ' ' + b[2] + '</b>' + sellos8(b[3]) + '</div>', ops: mezclar([a[0] + ' ' + a[2], b[0] + ' ' + b[2]]), ok: b[0] + ' ' + b[2], ayuda: 'CONTÁ LOS SELLOS NEGROS DE CADA UNO.', bien: '¡SÍ! ' + b[2] + ' TIENE MENOS SELLOS.' }; });
  } };
  var IN8 = [['🧃', 'EL JUGO EN CAJA', ['💧', 'AGUA'], ['🍚', 'AZÚCAR'], ['🍊', 'JUGO DE NARANJA']], ['🥣', 'EL CEREAL DEL DESAYUNO', ['🍚', 'AZÚCAR'], ['🌽', 'MAÍZ'], ['🧂', 'SAL']], ['🍞', 'EL PAN', ['🌾', 'HARINA'], ['💧', 'AGUA'], ['🧂', 'SAL']], ['🥛', 'EL YOGUR', ['🥛', 'LECHE'], ['🍚', 'AZÚCAR'], ['🍓', 'FRUTILLA']]];
  M.ingredientes_orden = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Producto', IN8.map(function (x, i) { return [i, x[0] + ' ' + x[1].replace(/^(EL|LA) /, '')]; }), 0), function (o) { var a = IN8[+(o.a || 0)] || IN8[0], L = a.slice(2);
      var P = [{ vis: '<div class="md-emo">' + a[0] + '📝</div>', txt: 'ATRÁS DEL PAQUETE HAY UNA LISTA: LOS <b>INGREDIENTES</b>. DICE QUÉ TIENE ' + a[1] + '.' }];
      L.forEach(function (x, k) { P.push({ vis: lineaP(L, k), txt: (k + 1) + '. ' + x[1] + '.' }); });
      P.push({ vis: lineaP(L, 2) + card('🥇 EL PRIMERO ES EL QUE MÁS HAY'), txt: 'EL PRIMERO DE LA LISTA ES EL QUE <b>MÁS</b> HAY.' });
      P.push({ vis: '<div class="md-emo">' + a[0] + ' = ' + L[0][0] + '</div>' + card('🥇 ' + L[0][1]), txt: 'ENTONCES ' + a[1] + ' TIENE MÁS <b>' + L[0][1] + '</b> QUE OTRA COSA.' }); return P; });
  } };
  M.ingredientes_orden_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var a = IN8[N.rot(IN8.length, u)], L = a.slice(2); return { cons: 'INGREDIENTES DE ' + a[1] + ': ' + L.map(function (x) { return x[1]; }).join(', ') + '. ¿QUÉ TIENE MÁS?', html: '<div class="md-emo">' + a[0] + '📝</div>', ops: mezclar(L.map(function (x) { return x[0] + ' ' + x[1]; })), ok: L[0][0] + ' ' + L[0][1], ayuda: 'EL PRIMERO DE LA LISTA ES EL QUE MÁS HAY.', bien: '¡SÍ! ' + L[0][1] + '.' }; });
  } };

  // ================= NATURALES 3.º · misión 9: huesos y músculos =================
  var HU9 = [['💀', 'EL CRÁNEO', 'EN LA CABEZA', 'PROTEGE EL <b>CEREBRO</b>', 'PROTEGE'], ['🦴', 'LAS COSTILLAS', 'EN EL PECHO', 'PROTEGEN EL <b>CORAZÓN</b> Y LOS PULMONES', 'PROTEGE'], ['🧍', 'LA COLUMNA', 'EN LA ESPALDA', 'NOS <b>SOSTIENE</b> DERECHOS', 'SOSTIENE'], ['🦵', 'EL FÉMUR', 'EN EL MUSLO', 'SOSTIENE EL CUERPO Y AYUDA A <b>CAMINAR</b>', 'SOSTIENE'], ['✋', 'LOS HUESOS DE LA MANO', 'EN LA MANO', 'NOS AYUDAN A <b>AGARRAR</b> COSAS', 'MUEVE']];
  M.esqueleto_partes = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('h', 'Hueso', HU9.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var h = HU9[+(o.h || 0)] || HU9[0];
      return [{ vis: '<div class="md-emo">🩻</div>', txt: 'ADENTRO DEL CUERPO TENEMOS MUCHOS <b>HUESOS</b>. JUNTOS FORMAN EL <b>ESQUELETO</b>.' },
        { vis: '<div class="md-emo">' + h[0] + '</div><p class="md-big">' + h[1] + '</p>', txt: 'MIREMOS ' + h[1] + '.' },
        { vis: '<div class="md-emo">' + h[0] + '</div>' + card('📍 ' + h[2]), txt: 'ESTÁ <b>' + h[2] + '</b>.' },
        { vis: '<div class="md-emo">' + h[0] + '</div>' + card('💪 ' + h[3].replace(/<\/?b>/g, '')), txt: h[3] + '.' },
        { vis: fila(HU9.map(function (x) { return ficha(x[0], x[1].replace(/^(EL|LA|LOS|LAS) /, ''), x === h ? 'on' : ''); }).join('')) + card('🦴 CADA HUESO TIENE SU TRABAJO'), txt: 'CADA HUESO TIENE UN <b>TRABAJO</b> DISTINTO.' }]; });
  } };
  M.esqueleto_partes_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var h = HU9[N.rot(HU9.length, u)]; return { cons: '¿QUÉ HUESO ' + h[3].replace(/<\/?b>/g, '').replace(/^PROTEGEN/, 'PROTEGE').replace(/^NOS AYUDAN/, 'NOS AYUDA') + '?', html: '<div class="md-emo">🩻❓</div>', ops: mezclar([h].concat(mezclar(HU9.filter(function (x) { return x !== h; })).slice(0, 2))).map(function (x) { return x[0] + ' ' + x[1]; }), ok: h[0] + ' ' + h[1], ayuda: 'PENSÁ DÓNDE ESTÁ CADA HUESO.', bien: '¡SÍ! ' + h[1] + '.' }; });
  } };
  var FU9 = [['🧍', 'SOSTENER', 'NOS <b>SOSTIENE</b>: SIN HUESOS NO PODRÍAMOS ESTAR PARADOS', 'ESTAR PARADOS SIN CAERNOS'], ['🛡️', 'PROTEGER', '<b>PROTEGE</b> LO DE ADENTRO: EL CEREBRO, EL CORAZÓN', 'CUIDAR EL CEREBRO DE LOS GOLPES'], ['🏃', 'MOVERNOS', 'NOS AYUDA A <b>MOVERNOS</b>, JUNTO CON LOS MÚSCULOS', 'CORRER Y SALTAR']];
  M.esqueleto_funcion = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🩻</div>', txt: 'EL ESQUELETO HACE TRES <b>TRABAJOS</b> IMPORTANTES.' }];
      FU9.forEach(function (f, k) { P.push({ vis: fila(FU9.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: (k + 1) + '. ' + f[2] + '.' }); });
      P.push({ vis: fila(FU9.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('🦴 SOSTENER · PROTEGER · MOVERNOS'), txt: 'SOSTENER, PROTEGER Y <b>MOVERNOS</b>.' }); return P; });
  } };
  M.esqueleto_funcion_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(3, u); return { cons: 'EL ESQUELETO NOS AYUDA A <b>' + FU9[k][3] + '</b>. ¿QUÉ TRABAJO ES?', html: '<div class="md-emo">' + FU9[k][0] + '</div>', ops: FU9.map(function (x) { return x[0] + ' ' + x[1]; }), ok: FU9[k][0] + ' ' + FU9[k][1], ayuda: 'SOSTENER, PROTEGER O MOVERNOS.', bien: '¡SÍ! ' + FU9[k][1] + '.' }; });
  } };
  var AR9 = [['💪', 'EL CODO', 'EL BRAZO', 1], ['🦵', 'LA RODILLA', 'LA PIERNA', 1], ['🙆', 'EL HOMBRO', 'EL BRAZO', 0], ['🤚', 'LA MUÑECA', 'LA MANO', 0], ['🦶', 'EL TOBILLO', 'EL PIE', 0], ['☝️', 'LOS DEDOS', 'LOS DEDOS', 1], ['💀', 'EL CRÁNEO', 'LA CABEZA', 2]];
  var ART9 = ['🔄 GIRA PARA TODOS LADOS', '🚪 SE DOBLA COMO UNA PUERTA', '🔒 NO SE MUEVE'];
  M.articulacion_donde = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    var A = AR9.slice(0, 6);
    escena(el, sel('a', 'Articulación', A.map(function (x, i) { return [i, x[1]]; }), 0), function (o) { var a = A[+(o.a || 0)] || A[0];
      return [{ vis: '<div class="md-emo">🦴➕🦴</div>', txt: 'DONDE SE JUNTAN DOS HUESOS HAY UNA <b>ARTICULACIÓN</b>.' },
        { vis: '<div class="md-emo">' + a[0] + '</div><p class="md-big">' + a[1] + '</p>', txt: 'POR EJEMPLO: <b>' + a[1] + '</b>.' },
        { vis: '<div class="md-emo">🦴🔗🦴</div>' + card('🔗 ACÁ SE UNEN DOS HUESOS'), txt: 'EN ' + a[1] + ' SE UNEN DOS <b>HUESOS</b>.' },
        { vis: '<div class="md-emo">' + a[0] + '</div>' + card('↪️ GRACIAS A ESTO SE MUEVE ' + a[2]), txt: 'GRACIAS A ' + a[1] + ' PODEMOS MOVER <b>' + a[2] + '</b>.' },
        { vis: fila(A.map(function (x) { return ficha(x[0], x[1].replace(/^(EL|LA|LOS) /, ''), x === a ? 'on' : ''); }).join('')) + card('🔗 SIN ARTICULACIONES SERÍAMOS DUROS COMO UN PALO'), txt: 'SIN ARTICULACIONES NO PODRÍAMOS <b>DOBLARNOS</b>.' }]; });
  } };
  M.articulacion_donde_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, Q = [['DOBLAR EL BRAZO PARA COMER', 0], ['PATEAR UNA PELOTA', 1], ['SALUDAR MOVIENDO LA MANO', 3], ['LEVANTAR EL BRAZO BIEN ALTO', 2], ['PARARTE EN PUNTA DE PIE', 4]];
    elegir(el, api, function () { var q = Q[N.rot(Q.length, u)], a = AR9[q[1]]; return { cons: 'PARA <b>' + q[0] + '</b>, ¿QUÉ ARTICULACIÓN USÁS?', html: '<div class="md-emo">' + a[0] + '</div>', ops: mezclar([a].concat(mezclar(AR9.slice(0, 5).filter(function (x) { return x !== a; })).slice(0, 2))).map(function (x) { return x[1]; }), ok: a[1], ayuda: 'PROBÁ HACER EL MOVIMIENTO Y MIRÁ QUÉ SE DOBLA.', bien: '¡SÍ! ' + a[1] + '.' }; });
  } };
  M.articulacion_tipo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🔗</div>', txt: 'NO TODAS LAS ARTICULACIONES SE MUEVEN <b>IGUAL</b>.' }];
      ART9.forEach(function (t, k) { var ej = AR9.filter(function (x) { return x[3] === k; }); P.push({ vis: card(t) + fila(ej.map(function (x) { return ficha(x[0], x[1].replace(/^(EL|LA|LOS) /, '')); }).join('')), txt: [ 'EL HOMBRO <b>GIRA</b> PARA TODOS LADOS.', 'EL CODO Y LA RODILLA SE <b>DOBLAN</b> COMO UNA PUERTA.', 'LOS HUESOS DEL CRÁNEO ESTÁN UNIDOS Y <b>NO SE MUEVEN</b>.'][k] }); });
      P.push({ vis: fila(ART9.map(function (t) { return ficha(t.split(' ')[0], t.slice(t.indexOf(' ') + 1)); }).join('')), txt: 'GIRAN, SE DOBLAN O <b>NO SE MUEVEN</b>.' }); return P; });
  } };
  M.articulacion_tipo_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = [mezclar(AR9.filter(function (x) { return x[3] === 0; })).slice(0, 2), mezclar(AR9.filter(function (x) { return x[3] === 1; })).slice(0, 2), AR9.filter(function (x) { return x[3] === 2; })].reduce(function (a, b) { return a.concat(b); }, []); return { tit: '¿CÓMO SE MUEVE?', cajas: ART9, items: mezclar(it).map(function (x, i) { return { v: 'a' + i, t: x[0] + ' ' + x[1], c: x[3] }; }) }; }); otro(el);
  } };
  var MU9 = [['💪', 'DOBLAR EL BRAZO', 'EL MÚSCULO DE ADELANTE DEL BRAZO', 'SE ACORTA Y <b>TIRA</b> DEL HUESO HACIA ARRIBA'], ['🙆', 'ESTIRAR EL BRAZO', 'EL MÚSCULO DE ATRÁS DEL BRAZO', 'SE ACORTA Y <b>TIRA</b> DEL HUESO HACIA ABAJO'], ['⚽', 'PATEAR', 'LOS MÚSCULOS DEL MUSLO', 'TIRAN DE LA PIERNA HACIA <b>ADELANTE</b>'], ['😁', 'SONREÍR', 'LOS MÚSCULOS DE LA CARA', 'TIRAN DE LA <b>BOCA</b> HACIA LOS COSTADOS'], ['😋', 'MASTICAR', 'LOS MÚSCULOS DE LA MANDÍBULA', 'SUBEN Y BAJAN LA <b>BOCA</b>']];
  M.musculo_mover = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('m', 'Movimiento', MU9.map(function (x, i) { return [i, x[0] + ' ' + x[1]]; }), 0), function (o) { var m = MU9[+(o.m || 0)] || MU9[0];
      return [{ vis: '<div class="md-emo">🦴❓</div>', txt: 'LOS HUESOS NO SE MUEVEN SOLOS. ¿QUIÉN LOS <b>MUEVE</b>?' },
        { vis: '<div class="md-emo">' + m[0] + '</div><p class="md-big">' + m[1] + '</p>', txt: 'PENSEMOS EN ' + m[1] + '.' },
        { vis: '<div class="md-emo">' + m[0] + '</div>' + card('💪 ' + m[2]), txt: 'TRABAJA <b>' + m[2] + '</b>.' },
        { vis: '<div class="md-emo">💪 ➜ 🦴</div>' + card(m[3].replace(/<\/?b>/g, '')), txt: m[3] + '.' },
        { vis: '<div class="md-emo">💪🤝🦴</div>' + card('💪 LOS MÚSCULOS TIRAN DE LOS HUESOS'), txt: 'LOS <b>MÚSCULOS</b> MUEVEN EL CUERPO TIRANDO DE LOS HUESOS.' }]; });
  } };
  M.musculo_mover_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var m = MU9[N.rot(MU9.length, u)]; return { cons: 'PARA <b>' + m[1] + '</b>, ¿QUÉ MÚSCULOS TRABAJAN?', html: '<div class="md-emo">' + m[0] + '</div>', ops: mezclar([m].concat(mezclar(MU9.filter(function (x) { return x !== m && x[2] !== m[2]; })).slice(0, 2))).map(function (x) { return x[2]; }), ok: m[2], ayuda: 'PROBÁ HACERLO Y TOCÁ QUÉ PARTE SE PONE DURA.', bien: '¡SÍ! ' + m[2] + '.' }; });
  } };
  var MV9 = [['🏃', 'LOS DE LAS PIERNAS', 0, 'CORRÉS CUANDO VOS QUERÉS'], ['✍️', 'LOS DE LA MANO', 0, 'ESCRIBÍS CUANDO VOS QUERÉS'], ['😁', 'LOS DE LA CARA', 0, 'SONREÍS CUANDO VOS QUERÉS'], ['❤️', 'EL CORAZÓN', 1, 'LATE SOLO, DE DÍA Y DE NOCHE'], ['🫁', 'LOS DE LA RESPIRACIÓN', 1, 'TRABAJAN SOLOS, AUNQUE DUERMAS'], ['🍽️', 'LOS DE LA PANZA', 1, 'MUEVEN LA COMIDA SIN QUE LO PIENSES']];
  var MVC9 = ['🧠 LOS MANDO YO', '⚙️ TRABAJAN SOLOS'];
  M.musculo_solo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('m', 'Músculo', MV9.map(function (x, i) { return [i, x[0] + ' ' + x[1].replace(/^(EL|LOS) (DE )?(LA |LAS |LOS )?/, '')]; }), 0), function (o) { var m = MV9[+(o.m || 0)] || MV9[0];
      return [{ vis: '<div class="md-emo">🧠💪</div>', txt: 'ALGUNOS MÚSCULOS LOS MANDAMOS NOSOTROS. OTROS TRABAJAN <b>SOLOS</b>.' },
        { vis: '<div class="md-emo">' + m[0] + '</div><p class="md-big">' + m[1] + '</p>', txt: 'MIREMOS ' + m[1] + '.' },
        { vis: '<div class="md-emo">' + m[0] + '</div>' + card(m[3]), txt: m[3] + '.' },
        { vis: '<div class="md-emo">' + m[0] + '</div>' + card(MVC9[m[2]]), txt: m[2] ? 'POR ESO <b>TRABAJA SOLO</b>: NO HACE FALTA PENSARLO.' : 'POR ESO <b>LO MANDÁS VOS</b>: VOS DECIDÍS CUÁNDO.' },
        { vis: fila(MVC9.map(function (t, i) { return ficha(t.split(' ')[0], t.slice(t.indexOf(' ') + 1), i === m[2] ? 'on' : ''); }).join('')) + card('❤️ EL CORAZÓN ES UN MÚSCULO QUE NUNCA PARA'), txt: 'EL <b>CORAZÓN</b> ES UN MÚSCULO QUE TRABAJA SOLO.' }]; });
  } };
  M.musculo_solo_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(MV9.filter(function (x) { return !x[2]; })).slice(0, 3).concat(mezclar(MV9.filter(function (x) { return x[2]; })).slice(0, 3)); return { tit: '¿LOS MANDÁS VOS O TRABAJAN SOLOS?', cajas: MVC9, items: mezclar(it).map(function (x, i) { return { v: 'm' + i, t: x[0] + ' ' + x[1], c: x[2] }; }) }; }); otro(el);
  } };
  var PO9 = [['🪑', 'SENTADO EN LA SILLA', '🙇 ENCORVADO, CON LA ESPALDA DOBLADA', '🧍 ESPALDA DERECHA Y PIES EN EL PISO'], ['🎒', 'LA MOCHILA', '🎒 COLGADA DE UN SOLO HOMBRO', '🎒 CON LAS DOS TIRAS PUESTAS'], ['📦', 'LEVANTAR UNA CAJA', '🙇 DOBLANDO LA ESPALDA', '🏋️ DOBLANDO LAS RODILLAS'], ['📱', 'MIRAR LA TABLET', '🙇 CON LA CABEZA MUY AGACHADA', '🧍 CON LA PANTALLA A LA ALTURA DE LOS OJOS']];
  M.postura_buena = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('s', 'Situación', PO9.map(function (x, i) { return [i, x[0] + ' ' + x[1]]; }), 0), function (o) { var s = PO9[+(o.s || 0)] || PO9[0];
      return [{ vis: '<div class="md-emo">🧍</div>', txt: 'LA <b>POSTURA</b> ES LA FORMA EN QUE PONEMOS EL CUERPO.' },
        { vis: '<div class="md-emo">' + s[0] + '</div><p class="md-big">' + s[1] + '</p>', txt: 'PENSEMOS EN ' + s[1] + '.' },
        { vis: card('❌ ' + s[2]), txt: '❌ ASÍ NO: ' + s[2].slice(s[2].indexOf(' ') + 1) + '. LE HACE MAL A LA <b>ESPALDA</b>.' },
        { vis: card('✅ ' + s[3]), txt: '✅ ASÍ SÍ: <b>' + s[3].slice(s[3].indexOf(' ') + 1) + '</b>.' },
        { vis: card('❌ ' + s[2]) + card('✅ ' + s[3], 'on'), txt: 'UNA BUENA POSTURA CUIDA LOS <b>HUESOS</b> Y LOS MÚSCULOS.' }]; });
  } };
  M.postura_buena_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var s = PO9[N.rot(PO9.length, u)]; return { cons: s[1] + ': ¿CUÁL ES LA <b>BUENA POSTURA</b>?', html: '<div class="md-emo">' + s[0] + '</div>', ops: mezclar([s[2], s[3]]), ok: s[3], ayuda: 'LA BUENA POSTURA CUIDA LA ESPALDA.', bien: '¡SÍ! ASÍ SE CUIDA LA ESPALDA.' }; });
  } };
  var CH9 = [['🥛', 'TOMAR LECHE Y COMER QUESO', 0], ['⚽', 'JUGAR Y MOVERSE', 0], ['😴', 'DORMIR BIEN', 0], ['🪖', 'USAR CASCO EN LA BICI', 0], ['🛋️', 'ESTAR TODO EL DÍA QUIETO', 1], ['🎒', 'LLEVAR UNA MOCHILA MUY PESADA', 1], ['🙇', 'SENTARSE ENCORVADO', 1], ['🥤', 'TOMAR GASEOSA EN VEZ DE LECHE', 1]];
  var CHC9 = ['💚 LOS CUIDA', '⚠️ LOS DAÑA'];
  M.cuidar_huesos = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var B = CH9.filter(function (x) { return !x[2]; });
      var P = [{ vis: '<div class="md-emo">🦴💪</div>', txt: 'LOS HUESOS Y LOS MÚSCULOS NOS ACOMPAÑAN TODA LA VIDA. HAY QUE <b>CUIDARLOS</b>.' }];
      B.forEach(function (x, k) { P.push({ vis: fila(B.slice(0, k + 1).map(function (y, j) { return ficha(y[0], y[1], j === k ? 'on' : ''); }).join('')), txt: (k + 1) + '. <b>' + x[1] + '</b>.' }); });
      P.push({ vis: fila(B.map(function (y) { return ficha(y[0], '✅'); }).join('')) + card('💪 MOVERSE, COMER BIEN Y DESCANSAR'), txt: 'MOVERSE, COMER BIEN Y <b>DESCANSAR</b>.' }); return P; });
  } };
  M.cuidar_huesos_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(CH9.filter(function (x) { return !x[2]; })).slice(0, 3).concat(mezclar(CH9.filter(function (x) { return x[2]; })).slice(0, 3)); return { tit: '¿CUIDA O DAÑA LOS HUESOS Y MÚSCULOS?', cajas: CHC9, items: mezclar(it).map(function (x, i) { return { v: 'h' + i, t: x[0] + ' ' + x[1], c: x[2] }; }) }; }); otro(el);
  } };

  // ================= NATURALES 3.º · misión 10: calor y materiales =================
  var CU10 = [['🥄', 'DE METAL', 1], ['🪵', 'DE MADERA', 0], ['🍴', 'DE PLÁSTICO', 0]];
  M.conduce_cuchara = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Cuchara', CU10.map(function (x, i) { return [i, x[0] + ' ' + x[1]]; }), 0), function (o) { var c = CU10[+(o.c || 0)] || CU10[0], si = c[2];
      return [{ vis: '<div class="md-emo">🍲♨️</div>', txt: 'NINA PONE UNA CUCHARA ' + c[1] + ' EN LA SOPA CALIENTE.' },
        { vis: '<div class="md-emo">🍲' + c[0] + '</div>' + card('⏳ ESPERA UN RATO'), txt: 'LA PUNTA QUEDA EN LA SOPA. NINA <b>ESPERA</b> UN RATO.' },
        { vis: '<div class="md-emo">✋' + c[0] + '</div>' + card(si ? '🔥 ¡EL MANGO QUEMA!' : '🙂 EL MANGO SIGUE FRESCO'), txt: si ? 'TOCA EL MANGO: ¡ESTÁ <b>CALIENTE</b>!' : 'TOCA EL MANGO: SIGUE <b>FRESCO</b>.' },
        { vis: '<div class="md-emo">🍲 ➜ ' + c[0] + (si ? ' ➜ 🔥' : ' ✋') + '</div>' + card(si ? '♨️ EL CALOR VIAJÓ POR LA CUCHARA' : '🛑 EL CALOR NO PASÓ'), txt: si ? 'EL CALOR <b>VIAJÓ</b> DE LA SOPA HASTA EL MANGO.' : 'EL CALOR CASI <b>NO PASA</b> POR ESTE MATERIAL.' },
        { vis: fila(CU10.map(function (x) { return ficha(x[0], x[2] ? 'CONDUCE' : 'NO CONDUCE', x === c ? 'on' : ''); }).join('')) + card('🥄 EL METAL ES BUEN CONDUCTOR DEL CALOR'), txt: 'EL <b>METAL</b> CONDUCE EL CALOR; LA MADERA Y EL PLÁSTICO, NO.' }]; });
  } };
  M.conduce_cuchara_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, Q = [[0, 1], [0, 2], [1, 0], [2, 0]];
    elegir(el, api, function () { var q = Q[N.rot(Q.length, u)], a = CU10[q[0]], b = CU10[q[1]], m = a[2] ? a : b; return { cons: 'NINA PONE UNA CUCHARA ' + a[1] + ' Y OTRA ' + b[1] + ' EN LA SOPA. ¿CUÁL SE CALIENTA HASTA EL MANGO?', html: '<div class="md-emo">🍲' + a[0] + b[0] + '</div>', ops: mezclar(['LA ' + a[1], 'LA ' + b[1]]), ok: 'LA ' + m[1], ayuda: 'EL METAL CONDUCE EL CALOR.', bien: '¡SÍ! LA ' + m[1] + '.' }; });
  } };
  var CO10 = [['🍳', 'SARTÉN DE HIERRO', 1], ['🥄', 'CUCHARA DE ACERO', 1], ['🫖', 'PAVA DE ALUMINIO', 1], ['🪙', 'MONEDA', 1], ['🪵', 'TABLA DE MADERA', 0], ['🧸', 'MUÑECO DE TELA', 0], ['🧶', 'OVILLO DE LANA', 0], ['🍴', 'TENEDOR DE PLÁSTICO', 0]];
  var COC10 = ['🔥 BUEN CONDUCTOR', '🛑 MAL CONDUCTOR'];
  M.conductor_lista = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var A = CO10.filter(function (x) { return x[2]; }), B = CO10.filter(function (x) { return !x[2]; });
      return [{ vis: '<div class="md-emo">♨️➡️</div>', txt: 'EL CALOR PUEDE <b>VIAJAR</b> POR ADENTRO DE LOS MATERIALES.' },
        { vis: card(COC10[0]), txt: 'SI EL CALOR PASA RÁPIDO, ES UN <b>BUEN CONDUCTOR</b>.' },
        { vis: fila(A.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('🔩 LOS METALES'), txt: 'LOS <b>METALES</b> SON BUENOS CONDUCTORES: HIERRO, ACERO, ALUMINIO.' },
        { vis: card(COC10[1]), txt: 'SI EL CALOR CASI NO PASA, ES UN <b>MAL CONDUCTOR</b>.' },
        { vis: fila(B.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card('🪵 MADERA, TELA, LANA Y PLÁSTICO'), txt: 'LA <b>MADERA</b>, LA TELA, LA LANA Y EL PLÁSTICO CONDUCEN MAL.' }]; });
  } };
  M.conductor_lista_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(CO10.filter(function (x) { return x[2]; })).slice(0, 3).concat(mezclar(CO10.filter(function (x) { return !x[2]; })).slice(0, 3)); return { tit: '¿EL CALOR PASA RÁPIDO?', cajas: COC10, items: mezclar(it).map(function (x, i) { return { v: 'c' + i, t: x[0] + ' ' + x[1], c: x[2] ? 0 : 1 }; }) }; }); otro(el);
  } };
  var MA10 = [['🍲', 'LA OLLA', 'METAL', 'PLÁSTICO'], ['🍳', 'LA SARTÉN', 'HIERRO', 'MADERA'], ['🫖', 'LA PAVA', 'ALUMINIO', 'PLÁSTICO'], ['🧤', 'LA AGARRADERA', 'TELA GRUESA', 'TELA GRUESA']];
  M.aislante_mango = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    var A = MA10.slice(0, 3);
    escena(el, sel('a', 'Objeto', A.map(function (x, i) { return [i, x[0] + ' ' + x[1].replace(/^LA /, '')]; }), 0), function (o) { var a = A[+(o.a || 0)] || A[0];
      return [{ vis: '<div class="md-emo">' + a[0] + '🔥</div>', txt: a[1] + ' VA SOBRE EL FUEGO. ¿DE QUÉ ESTÁ HECHA?' },
        { vis: '<div class="md-emo">' + a[0] + '</div>' + card('🔩 ' + a[2]), txt: 'ESTÁ HECHA DE <b>' + a[2] + '</b>: CONDUCE EL CALOR Y COCINA RÁPIDO.' },
        { vis: '<div class="md-emo">✋' + a[0] + '</div>' + card('🛡️ MANGO DE ' + a[3]), txt: 'PERO SU <b>MANGO</b> ES DE ' + a[3] + '.' },
        { vis: '<div class="md-emo">🔥 ➜ 🛑 ✋</div>' + card('🛡️ ' + a[3] + ': AISLANTE'), txt: 'EL ' + a[3] + ' NO DEJA PASAR EL CALOR: ES UN <b>AISLANTE</b>.' },
        { vis: fila(['🪵 MADERA', '🍴 PLÁSTICO', '🧶 LANA', '📦 TELGOPOR'].map(function (x) { return ficha(x.split(' ')[0], x.split(' ')[1]); }).join('')) + card('🛡️ LOS AISLANTES NOS PROTEGEN DEL CALOR'), txt: 'GRACIAS AL AISLANTE NO NOS <b>QUEMAMOS</b> LA MANO.' }]; });
  } };
  M.aislante_mango_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, Q = [['EL MANGO DE UNA OLLA', '🪵 MADERA', ['🥄 ACERO', '🪙 COBRE']], ['UNA AGARRADERA PARA EL HORNO', '🧶 TELA GRUESA', ['🔩 HIERRO', '🫖 ALUMINIO']], ['UNA CAJA PARA LLEVAR HELADO', '📦 TELGOPOR', ['🔩 HIERRO', '🪙 COBRE']], ['EL MANGO DE UNA PAVA', '🍴 PLÁSTICO DURO', ['🥄 ACERO', '🫖 ALUMINIO']]];
    elegir(el, api, function () { var q = Q[N.rot(Q.length, u)]; return { cons: '¿QUÉ MATERIAL CONVIENE PARA <b>' + q[0] + '</b>?', html: '<div class="md-emo">🛡️</div>', ops: mezclar([q[1]].concat(q[2])), ok: q[1], ayuda: 'BUSCÁ UN AISLANTE: NO DEJA PASAR EL CALOR.', bien: '¡SÍ! ' + q[1].slice(q[1].indexOf(' ') + 1) + ' ES AISLANTE.' }; });
  } };
  var HI10 = [['🧊', 'SIN ENVOLVER', 20], ['🧻', 'EN PAPEL DE ALUMINIO', 25], ['🧶', 'EN UNA BUFANDA DE LANA', 60]];
  function barras10(n) { return '<div style="display:flex;align-items:flex-end;justify-content:center;gap:16px;height:150px;margin:6px 0">' + HI10.map(function (x, k) { return '<div style="text-align:center;width:74px"><div style="font-size:13px;font-weight:800">' + (k < n ? x[2] + ' MIN' : '') + '</div><div style="height:' + (k < n ? x[2] * 1.8 : 4) + 'px;background:' + (k < n ? '#5fa8d3' : '#ddd') + ';border-radius:6px 6px 0 0"></div><div style="font-size:26px">' + x[0] + '</div></div>'; }).join('') + '</div>'; }
  M.hielo_envuelto = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🧊🧊🧊</div>', txt: 'NINA PRUEBA: TRES CUBITOS DE HIELO IGUALES. ¿CUÁL SE DERRITE <b>ÚLTIMO</b>?' }];
      HI10.forEach(function (x, k) { P.push({ vis: barras10(k + 1), txt: (k + 1) + '. EL CUBITO ' + x[1] + ' TARDA <b>' + x[2] + ' MINUTOS</b>.' }); });
      P.push({ vis: barras10(3) + card('🧶 LA LANA ES UN BUEN AISLANTE'), txt: 'LA <b>LANA</b> NO DEJA ENTRAR EL CALOR: EL HIELO DURA MÁS.' }); return P; });
  } };
  M.hielo_envuelto_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, Q = [['UN HELADO', '📦 EN UNA CAJA DE TELGOPOR', '🥄 EN UNA OLLA DE METAL'], ['UN CUBITO', '🧶 ENVUELTO EN LANA', '🧊 SIN ENVOLVER'], ['UNA BOTELLA FRÍA', '🧶 EN UNA FUNDA DE TELA GRUESA', '🫖 EN UNA LATA DE ALUMINIO']];
    elegir(el, api, function () { var q = Q[N.rot(Q.length, u)]; return { cons: '¿DÓNDE SE MANTIENE FRÍO MÁS TIEMPO <b>' + q[0] + '</b>?', html: '<div class="md-emo">❄️⏳</div>', ops: mezclar([q[1], q[2]]), ok: q[1], ayuda: 'EL AISLANTE NO DEJA ENTRAR EL CALOR.', bien: '¡SÍ! EL AISLANTE LO CUIDA.' }; });
  } };
  var AB10 = [['🧥', 'LA CAMPERA'], ['🧣', 'LA BUFANDA'], ['🧤', 'LOS GUANTES'], ['🛏️', 'LA FRAZADA']];
  M.abrigo_guarda = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Abrigo', AB10.map(function (x, i) { return [i, x[0] + ' ' + x[1].replace(/^(LA|LOS) /, '')]; }), 0), function (o) { var a = AB10[+(o.a || 0)] || AB10[0], pl = /^LOS/.test(a[1]);
      return [{ vis: '<div class="md-emo">' + a[0] + '❓🔥</div>', txt: '¿' + a[1] + ' NOS ' + (pl ? 'DAN' : 'DA') + ' CALOR? ¡PENSEMOS!' },
        { vis: '<div class="md-emo">🧍♨️</div>' + card('♨️ EL CUERPO HACE SU CALOR'), txt: 'NUESTRO <b>CUERPO</b> FABRICA SU PROPIO CALOR.' },
        { vis: '<div class="md-emo">🧍♨️ ➜ ❄️</div>' + card('💨 CON FRÍO, EL CALOR SE ESCAPA'), txt: 'CUANDO HACE FRÍO, ESE CALOR SE <b>ESCAPA</b> AL AIRE.' },
        { vis: '<div class="md-emo">' + a[0] + '🧍♨️</div>' + card('🛡️ ' + a[1] + ' NO LO DEJA SALIR'), txt: a[1] + ' ES DE UN MATERIAL <b>AISLANTE</b>: NO DEJA ESCAPAR EL CALOR.' },
        { vis: '<div class="md-emo">' + a[0] + '</div>' + card('🧶 EL ABRIGO NO DA CALOR: LO GUARDA'), txt: 'EL ABRIGO NO DA CALOR: <b>GUARDA</b> EL DEL CUERPO.' }]; });
  } };
  M.abrigo_guarda_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, Q = [['🧥', 'UNA CAMPERA ACOLCHADA', 'UNA REMERA FINITA'], ['🧣', 'UNA BUFANDA DE LANA', 'UN PAÑUELO DE SEDA FINA'], ['🧤', 'UNOS GUANTES DE LANA', 'LAS MANOS AL AIRE'], ['🛏️', 'UNA FRAZADA GRUESA', 'UNA SÁBANA FINITA']];
    elegir(el, api, function () { var q = Q[N.rot(Q.length, u)]; return { cons: 'HACE MUCHO FRÍO. ¿QUÉ GUARDA MEJOR EL CALOR DEL CUERPO?', html: '<div class="md-emo">❄️' + q[0] + '</div>', ops: mezclar([q[1], q[2]]), ok: q[1], ayuda: 'LO GRUESO Y LA LANA NO DEJAN ESCAPAR EL CALOR.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };
  var EN10 = [['🧥', 'PONERSE UNA CAMPERA', 0], ['🧣', 'USAR BUFANDA', 0], ['🛏️', 'TAPARSE CON FRAZADA', 0], ['☕', 'TOMAR ALGO CALIENTE', 0], ['👕', 'USAR ROPA LIVIANA', 1], ['🌳', 'QUEDARSE A LA SOMBRA', 1], ['💧', 'TOMAR AGUA FRESCA', 1], ['🌬️', 'SOPLAR LA SOPA', 1]];
  var ENC10 = ['🧥 PARA ABRIGARNOS', '🌬️ PARA REFRESCARNOS'];
  M.enfriar_formas = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var A = EN10.filter(function (x) { return !x[2]; }), B = EN10.filter(function (x) { return x[2]; });
      return [{ vis: '<div class="md-emo">❄️ 🧍 ☀️</div>', txt: 'A VECES QUEREMOS GUARDAR EL CALOR. OTRAS VECES, <b>SACARLO</b>.' },
        { vis: fila(A.map(function (x) { return ficha(x[0], x[1]); }).join('')) + card(ENC10[0]), txt: 'CON FRÍO: ROPA GRUESA Y DE LANA PARA <b>GUARDAR</b> EL CALOR.' },
        { vis: fila(B.slice(0, 3).map(function (x) { return ficha(x[0], x[1]); }).join('')) + card(ENC10[1]), txt: 'CON CALOR: ROPA LIVIANA, SOMBRA Y AGUA PARA <b>REFRESCARNOS</b>.' },
        { vis: '<div class="md-emo">🍲🌬️</div>' + card('🌬️ AL SOPLAR, EL CALOR SE VA MÁS RÁPIDO'), txt: 'Y SI LA SOPA QUEMA, LA <b>SOPLAMOS</b> PARA QUE SE ENFRÍE.' },
        { vis: fila(ENC10.map(function (t) { return ficha(t.split(' ')[0], t.slice(t.indexOf(' ') + 1)); }).join('')), txt: 'ELEGIMOS QUÉ HACER SEGÚN SI HACE <b>FRÍO</b> O CALOR.' }]; });
  } };
  M.enfriar_formas_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(EN10.filter(function (x) { return !x[2]; })).slice(0, 3).concat(mezclar(EN10.filter(function (x) { return x[2]; })).slice(0, 3)); return { tit: '¿PARA QUÉ SIRVE?', cajas: ENC10, items: mezclar(it).map(function (x, i) { return { v: 'e' + i, t: x[0] + ' ' + x[1], c: x[2] }; }) }; }); otro(el);
  } };
  var TZ10 = [['🍵', 'CERÁMICA', 'NO', 'SÍ', 'NO', 1], ['🥫', 'METAL', 'SÍ', 'SÍ', 'NO', 0], ['🥛', 'VIDRIO FINO', 'UN POCO', 'SÍ', 'SÍ', 0], ['🥤', 'PAPEL', 'NO', 'SE ABLANDA', 'NO', 0]];
  M.taza_material = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('m', 'Material', TZ10.map(function (x, i) { return [i, x[0] + ' ' + x[1]]; }), 0), function (o) { var m = TZ10[+(o.m || 0)] || TZ10[0];
      return [{ vis: '<div class="md-emo">☕❓</div>', txt: 'NINA QUIERE UNA TAZA PARA <b>CHOCOLATE CALIENTE</b>. ¿DE ' + m[1] + '?' },
        { vis: '<div class="md-emo">' + m[0] + '♨️</div>' + card('🔥 ¿CONDUCE EL CALOR? ' + m[2]), txt: '1. ¿CONDUCE EL CALOR? <b>' + m[2] + '</b>.' + (m[2] === 'SÍ' ? ' ¡TE QUEMARÍAS LA MANO!' : '') },
        { vis: '<div class="md-emo">' + m[0] + '💧</div>' + card('💧 ¿AGUANTA LO CALIENTE? ' + m[3]), txt: '2. ¿AGUANTA EL LÍQUIDO CALIENTE? <b>' + m[3] + '</b>.' },
        { vis: '<div class="md-emo">' + m[0] + '💥</div>' + card('💥 ¿SE ROMPE FÁCIL? ' + m[4]), txt: '3. ¿SE ROMPE FÁCIL? <b>' + m[4] + '</b>.' },
        { vis: '<div class="md-emo">' + m[0] + '</div>' + card(m[5] ? '✅ ¡SIRVE PARA LA TAZA!' : '❌ NO ES LA MEJOR PARA LA TAZA'), txt: m[5] ? 'LA <b>CERÁMICA</b> ES AISLANTE Y AGUANTA: ¡SIRVE!' : 'ESTE MATERIAL <b>NO</b> ES EL MEJOR PARA UNA TAZA CALIENTE.' }]; });
  } };
  M.taza_material_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, Q = [['UNA TAZA PARA TÉ CALIENTE', '🍵 CERÁMICA', ['🥫 METAL FINO', '🥤 PAPEL']], ['UNA OLLA PARA HERVIR AGUA', '🔩 METAL', ['🍵 CERÁMICA FINA', '🥤 PAPEL']], ['UN MANGO PARA LA SARTÉN', '🪵 MADERA', ['🔩 METAL', '🥛 VIDRIO']], ['UNA CONSERVADORA DE PLAYA', '📦 TELGOPOR', ['🔩 METAL', '🥤 PAPEL']]];
    elegir(el, api, function () { var q = Q[N.rot(Q.length, u)]; return { cons: '¿QUÉ MATERIAL ELEGÍS PARA <b>' + q[0] + '</b>?', html: '<div class="md-emo">🤔</div>', ops: mezclar([q[1]].concat(q[2])), ok: q[1], ayuda: 'PENSÁ: ¿NECESITA CONDUCIR EL CALOR O FRENARLO?', bien: '¡SÍ! ' + q[1].slice(q[1].indexOf(' ') + 1) + '.' }; });
  } };
  var DI10 = [['❓', 'PIENSO QUÉ NECESITA', 'QUE NO ME QUEME LA MANO Y AGUANTE LO CALIENTE'], ['🧱', 'ELIJO EL MATERIAL', 'CERÁMICA: ES AISLANTE Y AGUANTA'], ['✋', 'LE PONGO MANIJA', 'ASÍ LA AGARRO LEJOS DEL LÍQUIDO'], ['🧪', 'LA PRUEBO', 'LE PONGO AGUA TIBIA Y TOCO EL COSTADO']];
  M.taza_diseno = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">👩‍🔬☕</div>', txt: 'NINA <b>DISEÑA</b> SU PROPIA TAZA, PASO A PASO.' }];
      DI10.forEach(function (x, k) { P.push({ vis: lineaP(DI10.map(function (y) { return [y[0], y[1]]; }), k), txt: (k + 1) + '. ' + x[1] + ': ' + x[2] + '.' }); });
      P.push({ vis: '<div class="md-emo">☕✅</div>' + card('🧱 EL MATERIAL SE ELIGE SEGÚN PARA QUÉ SIRVE'), txt: 'CADA OBJETO SE HACE CON EL <b>MATERIAL</b> QUE MEJOR SIRVE.' }); return P; });
  } };
  M.taza_diseno_x = { tipo: 'ejercicio', render: function (el, p, api) {
    ordenar(el, api, function () { return { cons: 'ORDENÁ LOS PASOS PARA DISEÑAR LA TAZA.', items: DI10.map(function (x) { return x[0] + ' ' + x[1]; }), bien: '¡MUY BIEN! PENSAR, ELEGIR, ARMAR Y PROBAR.' }; });
  } };

  // ================================================== SOCIALES ==================================================
  var LUG = [['CASA', '🏠', 1, 3], ['ESCUELA', '🏫', 3, 1], ['PLAZA', '🌳', 1, 1], ['HOSPITAL', '🏥', 4, 3], ['SUPERMERCADO', '🛒', 3, 3], ['BOMBEROS', '🚒', 3, 4], ['MUNICIPALIDAD', '🏛️', 1, 0], ['BIBLIOTECA', '📚', 0, 3]];
  function plano(o) { o = o || {}; var s = rc(0, 0, 330, 330, '#ECEFF1'); for (var i = 0; i < 5; i++) for (var j = 0; j < 5; j++) s += rc(14 + i * 62, 14 + j * 62, 50, 50, '#C8E6C9', null, 6);
    LUG.forEach(function (l) { var x = 39 + l[2] * 62, y = 39 + l[3] * 62; s += (o.tap ? '<g data-t="' + l[0] + '" class="nat-tap">' : '<g>') + rc(x - 24, y - 24, 48, 48, o.on === l[0] ? '#FFE082' : '#fff', o.on === l[0] ? C.coral : C.gris, 8) + em(x, y - 4, l[1], 22) + (o.ley ? tx(x, y + 19, l[0].slice(0, 9), { a: 'middle', s: 7, w: 800 }) : '') + '</g>'; });
    if (o.ruta) { var d = 'M' + o.ruta.map(function (q) { return (39 + q[0] * 62) + ',' + (39 + q[1] * 62); }).join(' L'); s += '<path d="' + d + '" stroke="' + C.coral + '" stroke-width="5" fill="none" stroke-dasharray="10 6" marker-end="url(#natfl)"/>'; }
    var r = o.rosa ? em(360, 70, '🧭', 30) + tx(360, 30, 'N', { a: 'middle', s: 14, w: 900, c: C.coral }) + tx(360, 116, 'S', { a: 'middle', s: 14, w: 900 }) + tx(332, 75, 'O', { a: 'middle', s: 14, w: 900 }) + tx(388, 75, 'E', { a: 'middle', s: 14, w: 900 }) : '';
    return S(400, 330, s + r); }
  var DIRS = [['NORTE', 0, -1], ['SUR', 0, 1], ['ESTE', 1, 0], ['OESTE', -1, 0]];
  M.plano = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var dest = LUG.slice(1);
    escena(el, sel('d', 'De casa a…', dest.map(function (l, i) { return [i, l[0]]; }), 0), function (o) { var d = dest[+(o.d || 0)] || dest[0], c = LUG[0], P = [], dy = d[3] - c[3], dx = d[2] - c[2], esq = [c[2], d[3]];
      P.push({ vis: plano({ ley: true }), txt: 'UN <b>PLANO</b> MUESTRA EL BARRIO VISTO <b>DESDE ARRIBA</b>, COMO LO VE UN PÁJARO. CADA DIBUJO ES UN LUGAR (LA <b>REFERENCIA</b>).' });
      P.push({ vis: plano({ ley: true, rosa: true }), txt: 'LA <b>ROSA DE LOS VIENTOS</b> MARCA LOS PUNTOS CARDINALES: <b>NORTE</b> ARRIBA, SUR ABAJO, <b>ESTE</b> A LA DERECHA Y OESTE A LA IZQUIERDA.' });
      if (dy) P.push({ vis: plano({ ley: true, rosa: true, on: 'CASA', ruta: [[c[2], c[3]], esq] }), txt: 'SALIMOS DE CASA 🏠 Y CAMINAMOS ' + Math.abs(dy) + (Math.abs(dy) === 1 ? ' CUADRA' : ' CUADRAS') + ' HACIA EL <b>' + (dy < 0 ? 'NORTE' : 'SUR') + '</b>.' });
      if (dx) P.push({ vis: plano({ ley: true, rosa: true, on: d[0], ruta: dy ? [[c[2], c[3]], esq, [d[2], d[3]]] : [[c[2], c[3]], [d[2], d[3]]] }), txt: 'DOBLAMOS Y SEGUIMOS ' + Math.abs(dx) + (Math.abs(dx) === 1 ? ' CUADRA' : ' CUADRAS') + ' HACIA EL <b>' + (dx > 0 ? 'ESTE' : 'OESTE') + '</b>.' });
      P.push({ vis: plano({ ley: true, rosa: true, on: d[0], ruta: dy && dx ? [[c[2], c[3]], esq, [d[2], d[3]]] : [[c[2], c[3]], [d[2], d[3]]] }), txt: '¡LLEGAMOS A ' + (/^(ESCUELA|PLAZA|MUNICIPALIDAD|BIBLIOTECA)$/.test(d[0]) ? 'LA ' : 'EL ') + d[0] + ' ' + d[1] + '! CON EL PLANO Y LOS PUNTOS CARDINALES PODEMOS EXPLICAR CÓMO LLEGAR.' });
      return P; });
  } };
  function vecino(a, dr) { var L = LUG.filter(function (l) { return dr[1] ? l[3] === a[3] && (l[2] - a[2]) * dr[1] > 0 : l[2] === a[2] && (l[3] - a[3]) * dr[2] > 0; }).sort(function (x, y) { return Math.abs(x[2] - a[2]) + Math.abs(x[3] - a[3]) - Math.abs(y[2] - a[2]) - Math.abs(y[3] - a[3]); }); return L[0]; }
  M.plano_x = { tipo: "ejercicio", render: function (el, p, api) { var OP = [], u = {}; LUG.forEach(function (a) { DIRS.forEach(function (d) { var v = vecino(a, d); if (v) OP.push([a, d, v]); }); });
    tocar(el, api, function () { var q = OP[N.rot(OP.length, u)]; return { cons: '¿QUÉ LUGAR ESTÁ MÁS CERCA HACIA EL <b>' + q[1][0] + '</b> DE ' + q[0][1] + ' ' + q[0][0] + '? TOCALO.', svg: plano({ tap: true, rosa: true, ley: true, on: q[0][0] }), ok: q[2][0], ayuda: 'NORTE ES ARRIBA, SUR ABAJO, ESTE A LA DERECHA Y OESTE A LA IZQUIERDA. MOVETE EN LÍNEA RECTA.', bien: '¡SÍ! ' + q[2][0] + '.' }; });
  } };

  var CC = [['🚜', 'TRACTOR', 0], ['🐄', 'VACAS PASTANDO', 0], ['🌾', 'CAMPOS SEMBRADOS', 0], ['🏡', 'CASAS LEJOS UNA DE OTRA', 0], ['🐓', 'GALLINERO', 0], ['🏢', 'EDIFICIOS ALTOS', 1], ['🚦', 'SEMÁFOROS', 1], ['🏬', 'MUCHOS NEGOCIOS', 1], ['🚕', 'MUCHO TRÁNSITO', 1], ['🏥', 'HOSPITALES GRANDES', 1]];
  M.campo_ciudad = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var A = CC.filter(function (c) { return !c[2]; }), Bc = CC.filter(function (c) { return c[2]; }), P = [];
      var dos = function (na, nb) { return '<div class="md-2esc"><div class="campo"><h4>🌄 CAMPO</h4>' + A.slice(0, na).map(function (c) { return ficha(c[0], c[1]); }).join('') + '</div><div class="ciudad"><h4>🌆 CIUDAD</h4>' + Bc.slice(0, nb).map(function (c) { return ficha(c[0], c[1]); }).join('') + '</div></div>'; };
      P.push({ vis: dos(0, 0), txt: 'HAY LUGARES DONDE LAS PERSONAS VIVEN Y TRABAJAN DE FORMAS DISTINTAS: EL <b>CAMPO</b> Y LA <b>CIUDAD</b>.' });
      P.push({ vis: dos(3, 0), txt: 'EN EL CAMPO HAY MUCHO ESPACIO: SE <b>CULTIVA</b> Y SE <b>CRÍAN ANIMALES</b>.' });
      P.push({ vis: dos(5, 0), txt: 'LAS CASAS ESTÁN LEJOS ENTRE SÍ Y VIVE POCA GENTE.' });
      P.push({ vis: dos(5, 3), txt: 'EN LA CIUDAD VIVE MUCHA GENTE JUNTA: HAY <b>EDIFICIOS</b>, CALLES Y SEMÁFOROS.' });
      P.push({ vis: dos(5, 5), txt: 'MUCHOS TRABAJAN EN <b>NEGOCIOS Y SERVICIOS</b>. EL CAMPO Y LA CIUDAD SE NECESITAN: UNO PRODUCE ALIMENTOS Y LA OTRA FABRICA Y VENDE.' });
      return P; });
  } };
  M.campo_ciudad_x = { tipo: 'ejercicio', render: function (el, p, api) { cajas(el, api, function () { var it = mezclar(CC.slice()).slice(0, 6); return { tit: '¿ES DEL CAMPO O DE LA CIUDAD?', cajas: ['🌄 CAMPO', '🌆 CIUDAD'], items: it.map(function (c, i) { return { v: 'c' + i, t: c[0] + ' ' + c[1], c: c[2] }; }) }; }); otro(el); } };

  var CADENA = { leche: [['🐄', 'TAMBO', 'ORDEÑAN LAS VACAS', '🧑‍🌾'], ['🚚', 'TRANSPORTE', 'LLEVAN LA LECHE FRÍA EN CAMIONES', '🧑‍✈️'], ['🏭', 'FÁBRICA', 'LA PASTEURIZAN Y LA ENVASAN', '👷'], ['🏪', 'ALMACÉN', 'LA VENDEN', '🧑‍💼'], ['🥛', 'MI MESA', 'LA TOMAMOS EN EL DESAYUNO', '🧒']],
    pan: [['🌾', 'CAMPO', 'SIEMBRAN Y COSECHAN EL TRIGO', '🧑‍🌾'], ['🏭', 'MOLINO', 'MUELEN EL TRIGO Y HACEN HARINA', '👷'], ['🚚', 'TRANSPORTE', 'LLEVAN LA HARINA', '🧑‍✈️'], ['🥖', 'PANADERÍA', 'AMASAN Y HORNEAN EL PAN', '🧑‍🍳'], ['🍞', 'MI MESA', 'LO COMEMOS', '🧒']],
    dulce: [['🍑', 'CHACRA', 'COSECHAN LOS DURAZNOS', '🧑‍🌾'], ['🚚', 'TRANSPORTE', 'LOS LLEVAN A LA FÁBRICA', '🧑‍✈️'], ['🏭', 'FÁBRICA', 'LOS COCINAN CON AZÚCAR Y ENVASAN EL DULCE', '👷'], ['🏪', 'ALMACÉN', 'LO VENDEN', '🧑‍💼'], ['🍯', 'MI MESA', 'LO UNTAMOS EN EL PAN', '🧒']] };
  M.campo_mesa = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var ks = Object.keys(CADENA);
    escena(el, sel('c', 'Producto', ks.map(function (k) { return [k, k.toUpperCase()]; }), p.producto && CADENA[p.producto] ? p.producto : 'leche'), function (o) { var L = CADENA[o.c] || CADENA.leche;
      return L.map(function (q, k) { return { vis: '<div class="md-ciclo linea">' + L.map(function (x, j) { return '<span class="' + (j <= k ? 'on' : '') + '"><i>' + (j <= k ? x[0] : '?') + '</i><b>' + (j <= k ? x[1] : '') + '</b>' + (j === k ? '<small>' + x[3] + '</small>' : '') + '</span>'; }).join('<em>➜</em>') + '</div>', txt: (k + 1) + '. <b>' + q[1] + '</b>: ' + q[2] + '.' + (k === L.length - 1 ? ' ¡CUÁNTAS PERSONAS TRABAJAN PARA QUE LLEGUE A LA MESA!' : '') }; }); });
  } };
  M.campo_mesa_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, ks = Object.keys(CADENA); ordenar(el, api, function () { var k = ks[N.rot(ks.length, u)]; return { cons: 'ORDENÁ EL CAMINO DE ' + (k === 'pan' ? 'EL PAN' : k === 'leche' ? 'LA LECHE' : 'EL DULCE') + ' DEL CAMPO A LA MESA.', items: CADENA[k].map(function (q) { return q[0] + ' ' + q[1]; }), bien: '¡LLEGÓ A LA MESA!' }; }); } };

  var SERV = [['🚰', 'AGUA POTABLE', 'POR CAÑOS DEBAJO DE LA CALLE', 'PARA TOMAR, COCINAR Y BAÑARNOS', 60, 150], ['💡', 'ELECTRICIDAD', 'POR CABLES', 'PARA LA LUZ Y LOS APARATOS', 150, 40], ['🔥', 'GAS', 'POR CAÑOS O EN GARRAFA', 'PARA COCINAR Y CALENTAR AGUA', 250, 150], ['🚽', 'CLOACAS', 'POR CAÑOS QUE SE LLEVAN EL AGUA SUCIA', 'PARA QUE EL AGUA SUCIA NO NOS ENFERME', 120, 200], ['📶', 'INTERNET', 'POR CABLE O ANTENA', 'PARA COMUNICARNOS Y BUSCAR INFORMACIÓN', 300, 60], ['🗑️', 'RECOLECCIÓN DE RESIDUOS', 'EN EL CAMIÓN QUE PASA POR LA CALLE', 'PARA LLEVARSE LA BASURA', 330, 200]];
  var USO = [['BAÑARNOS', 0], ['PRENDER LA LUZ', 1], ['COCINAR FIDEOS EN LA HORNALLA', 2], ['TIRAR LA CADENA DEL BAÑO', 3], ['MANDAR UN MENSAJE', 4], ['SACAR LA BOLSA DE BASURA', 5], ['MIRAR LA TELE', 1], ['LAVAR LOS PLATOS', 0]];
  function casaServ(n) { var s = rc(0, 0, 380, 240, '#E3F2FD') + rc(0, 180, 380, 60, '#BDBDBD') + '<path d="M90,90 L190,30 L290,90 Z" fill="#E57373"/>' + rc(105, 90, 170, 100, '#FFF3E0', C.osc) + rc(170, 140, 36, 50, '#8D6E63') + rc(120, 110, 30, 26, '#90CAF9', C.osc) + rc(230, 110, 30, 26, '#90CAF9', C.osc);
    SERV.slice(0, n).forEach(function (q, k) { s += ci(q[4], q[5], 22, k === n - 1 ? '#FFE082' : '#fff', k === n - 1 ? C.coral : C.teal) + em(q[4], q[5], q[0], 22); }); return S(380, 240, s); }
  M.servicios = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [{ vis: casaServ(0), txt: 'A NUESTRA CASA LLEGAN <b>SERVICIOS</b> QUE NECESITAMOS TODOS LOS DÍAS. ¿POR DÓNDE LLEGA CADA UNO?' }].concat(SERV.map(function (q, k) { return { vis: casaServ(k + 1), txt: q[0] + ' <b>' + q[1] + '</b>: LLEGA ' + q[2] + '. ' + q[3] + '.' }; })); });
  } };
  M.servicios_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}; elegir(el, api, function () { var q = USO[N.rot(USO.length, u)], ok = SERV[q[1]]; return { cons: '¿QUÉ SERVICIO USAMOS PARA <b>' + q[0] + '</b>?', ops: mezclar([ok].concat(mezclar(SERV.filter(function (x) { return x !== ok; })).slice(0, 2))).map(function (x) { return x[0] + ' ' + x[1]; }), ok: ok[0] + ' ' + ok[1], bien: '¡SÍ! ' + ok[1] + '.' }; }); } };

  var AA = [['ILUMINAR', '🕯️', 'VELAS Y FAROLES', '💡', 'LAMPARITAS ELÉCTRICAS'], ['COMUNICARSE', '✉️', 'CARTAS QUE TARDABAN SEMANAS', '📱', 'MENSAJES EN EL CELULAR'], ['VIAJAR', '🐎', 'CARRETAS Y CABALLOS', '🚗', 'AUTOS, TRENES Y AVIONES'], ['ESCRIBIR', '🪶', 'PLUMA Y TINTERO', '💻', 'COMPUTADORA'], ['COCINAR', '🪵', 'FOGÓN A LEÑA', '🍳', 'COCINA A GAS'], ['GUARDAR LA COMIDA', '🧂', 'SAL Y AIRE FRESCO', '🧊', 'REFRIGERADOR']];
  M.antes_ahora = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Para…', AA.map(function (a, i) { return [i, a[0]]; }), 0), function (o) { var a = AA[+(o.a || 0)] || AA[0], dos = function (b) { return '<div class="md-2esc sepia"><div class="campo"><h4>⏳ HACE MUCHOS AÑOS</h4>' + ficha(a[1], a[2]) + '</div><div class="ciudad"><h4>📅 AHORA</h4>' + (b ? ficha(a[3], a[4]) : '<span class="md-f">?</span>') + '</div></div>'; };
      return [{ vis: dos(false), txt: '¿CÓMO HACÍAN LAS PERSONAS PARA <b>' + a[0] + '</b> HACE MUCHOS AÑOS? USABAN ' + a[2] + '.' }, { vis: dos(true), txt: 'AHORA USAMOS ' + a[4] + '.' }, { vis: dos(true), txt: 'LA NECESIDAD ES LA MISMA (' + a[0] + '), PERO LOS <b>OBJETOS CAMBIARON</b> CON EL TIEMPO. PREGUNTALES A TUS ABUELOS CÓMO LO HACÍAN ELLOS.' }]; });
  } };
  M.antes_ahora_x = { tipo: 'ejercicio', render: function (el, p, api) { cajas(el, api, function () { var it = mezclar(AA.slice()).slice(0, 3), L = []; it.forEach(function (a, i) { L.push({ v: 'a' + i, t: a[1] + ' ' + a[2], c: 0 }, { v: 'b' + i, t: a[3] + ' ' + a[4], c: 1 }); }); return { tit: '¿ES DE ANTES O DE AHORA?', cajas: ['⏳ ANTES', '📅 AHORA'], items: mezclar(L) }; }); otro(el); } };

  // ============ MI FAMILIA Y LAS FAMILIAS DE HOY (Sociales 1, misión 1): familias, grande o chica, tareas de la casa, reparto, viviendas, materiales, mi historia y el álbum ============
  var FAMS = [['SOFI', [['👩', 'MAMÁ'], ['👨', 'PAPÁ'], ['👧', 'SOFI']], 'LA MAMÁ LE LEE UN CUENTO A LA NOCHE'], ['LUCAS', [['👵', 'ABUELA'], ['👦', 'LUCAS']], 'LA ABUELA LO LLEVA A LA ESCUELA'], ['TOMI', [['👩', 'MAMÁ'], ['👦', 'TOMI'], ['👶', 'HERMANITO']], 'TOMI LE CANTA AL HERMANITO PARA QUE SE DUERMA'], ['ANA', [['👩', 'MAMÁ'], ['👨', 'PAPÁ'], ['👧', 'ANA'], ['👦', 'HERMANO'], ['👧', 'HERMANA'], ['👴', 'ABUELO']], 'EL ABUELO LES ENSEÑA A PLANTAR'], ['EMA', [['👩', 'MAMÁ'], ['👩', 'MAMÁ'], ['👧', 'EMA']], 'LAS DOS MAMÁS LA AYUDAN CON LA TAREA'], ['JUAN', [['👨', 'PAPÁ'], ['👦', 'JUAN'], ['🐶', 'PERRO']], 'JUAN Y SU PAPÁ SACAN A PASEAR AL PERRO']];
  function casaFam(f, conNom, n) { var mm = f[1].slice(0, n == null ? f[1].length : n), w = Math.max(300, 70 * f[1].length + 60), x0 = (w - 70 * f[1].length) / 2 + 35, s = '<polygon points="20,80 ' + (w / 2) + ',14 ' + (w - 20) + ',80" fill="#FFAB91" stroke="' + C.osc + '" stroke-width="3"/>' + rc(30, 80, w - 60, 120, '#FFF8E1', C.osc, 3);
    mm.forEach(function (m, i) { s += em(x0 + i * 70, 135, m[0], 44) + (conNom ? tx(x0 + i * 70, 185, m[1], { a: 'middle', s: 11, w: 900 }) : ''); });
    return S(w, 210, s); }
  function famTxt(f) { return f[1].map(function (m) { return m[0]; }).join(''); }
  M.familias = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('f', 'Familia de', FAMS.map(function (f, i) { return [i, f[0]]; }), 0), function (o) { var f = FAMS[+(o.f || 0)] || FAMS[0];
      return [{ vis: casaFam(f, false, 0), txt: 'ESTA ES LA CASA DE ' + f[0] + '. ¿QUIÉNES FORMAN SU FAMILIA?' },
        { vis: casaFam(f, true), txt: 'EN SU FAMILIA ESTÁN: ' + f[1].map(function (m) { return m[1]; }).join(', ') + '.' },
        { vis: casaFam(f, true) + card('💛 ' + f[2]), txt: 'EN UNA <b>FAMILIA</b> LAS PERSONAS SE QUIEREN Y SE CUIDAN: ' + f[2] + '.' },
        { vis: fila(FAMS.map(function (x) { return ficha(famTxt(x), x[0], x === f ? 'on' : ''); }).join('')), txt: 'CADA FAMILIA ES <b>DISTINTA</b>: NO HAY UNA SOLA FORMA DE SER FAMILIA. CAMBIÁ LA FAMILIA.' }]; });
  } };
  M.familias_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var f = FAMS[N.rot(FAMS.length, u)], quien = f[1].filter(function (m) { return m[1] !== f[0]; }).map(function (m) { return m[1]; }), otras = mezclar(FAMS.filter(function (x) { return x !== f && famTxt(x) !== famTxt(f); })).slice(0, 2);
      return { cons: f[0] + ' CUENTA: «EN MI CASA VIVO CON ' + quien.join(', ').replace(/, ([^,]*)$/, ' Y $1') + '». ¿CUÁL ES SU FAMILIA?', html: '<div class="md-emo">🏠</div>', ops: mezclar([famTxt(f)].concat(otras.map(famTxt))), ok: famTxt(f), ayuda: 'BUSCÁ LA FAMILIA QUE TIENE JUSTO ESAS PERSONAS.', bien: '¡SÍ! ESA ES LA FAMILIA DE ' + f[0] + '.' }; });
  } };

  // familia grande o chica: contamos sus integrantes
  function cuentaFam(f, k) { return fila(f[1].map(function (m, i) { return ficha(m[0], i < k ? String(i + 1) : '·', i < k ? 'on' : ''); }).join('')); }
  M.familia_tam = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('f', 'Familia de', FAMS.map(function (f, i) { return [i, f[0]]; }), 3), function (o) { var f = FAMS[+(o.f || 0)] || FAMS[3], n = f[1].length, gr = n >= 5;
      return [{ vis: cuentaFam(f, 0), txt: 'VAMOS A CONTAR CUÁNTOS SON EN LA FAMILIA DE ' + f[0] + '.' },
        { vis: cuentaFam(f, Math.ceil(n / 2)), txt: 'CONTAMOS DE A UNO, SEÑALANDO A CADA UNO: 1, 2' + (n > 3 ? ', 3' : '') + '...' },
        { vis: cuentaFam(f, n), txt: 'SON <b>' + n + '</b>.' },
        { vis: cuentaFam(f, n) + card(gr ? '👨‍👩‍👧‍👦 FAMILIA GRANDE: SON MUCHOS' : '🏠 FAMILIA CHICA: SON POCOS'), txt: gr ? 'ES UNA <b>FAMILIA GRANDE</b>. HAY FAMILIAS GRANDES Y CHICAS, Y TODAS SON FAMILIAS.' : 'ES UNA <b>FAMILIA CHICA</b>. HAY FAMILIAS GRANDES Y CHICAS, Y TODAS SON FAMILIAS.' }]; });
  } };
  M.familia_tam_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var f = FAMS[N.rot(FAMS.length, u)], n = f[1].length; return { cons: 'CONTÁ: ¿CUÁNTOS SON EN LA FAMILIA DE ' + f[0] + '?', html: casaFam(f, true), ops: mezclar([n].concat(mezclar([2, 3, 4, 5, 6].filter(function (x) { return x !== n; })).slice(0, 2))).map(String), ok: String(n), ayuda: 'TOCÁ CON EL DEDO A CADA UNO MIENTRAS CONTÁS.', bien: '¡SÍ! SON ' + n + (n >= 5 ? ': UNA FAMILIA GRANDE.' : ': UNA FAMILIA CHICA.') }; });
  } };

  // las tareas de la casa y cómo ayudamos
  var TARC = [['COCINAR', '🍳', 'PREPARAR LA COMIDA DE TODOS', 'LAVAR LAS VERDURAS'], ['LAVAR LA ROPA', '🧺', 'DEJAR LA ROPA LIMPIA', 'DOBLAR LAS MEDIAS'], ['ORDENAR', '🧹', 'QUE CADA COSA ESTÉ EN SU LUGAR', 'GUARDAR LOS JUGUETES'], ['HACER LAS COMPRAS', '🛒', 'TRAER LO QUE HACE FALTA EN CASA', 'LLEVAR UNA BOLSA LIVIANA'], ['PONER LA MESA', '🍽️', 'PREPARAR LA MESA PARA COMER', 'PONER LAS SERVILLETAS'], ['CUIDAR LAS PLANTAS', '🪴', 'QUE LAS PLANTAS ESTÉN SANAS', 'REGARLAS CON LA REGADERA']];
  M.tareas_casa = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('t', 'Tarea', TARC.map(function (t, i) { return [i, t[0]]; }), 0), function (o) { var t = TARC[+(o.t || 0)] || TARC[0];
      return [{ vis: '<div class="md-emo">' + t[1] + '</div><p class="md-big">' + t[0] + '</p>', txt: 'EN CASA HAY MUCHAS <b>TAREAS</b>. UNA ES ' + t[0] + '.' },
        { vis: '<div class="md-emo">' + t[1] + '</div>' + card('¿PARA QUÉ? ' + t[2]), txt: 'SIRVE PARA ' + t[2] + '.' },
        { vis: fila(ficha('🧑', 'UN GRANDE') + ficha('🧒', 'UN CHICO')) + card('🧒 ' + t[3]), txt: 'LOS GRANDES Y LOS CHICOS PUEDEN AYUDAR. UN CHICO PUEDE ' + t[3] + '.' },
        { vis: fila(TARC.map(function (x) { return ficha(x[1], x[0], x === t ? 'on' : ''); }).join('')), txt: 'CUANDO TODOS AYUDAN, LAS TAREAS SE TERMINAN ANTES Y NADIE SE CANSA DE MÁS.' }]; });
  } };
  M.tareas_casa_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var t = TARC[N.rot(TARC.length, u)], otr = mezclar(TARC.filter(function (x) { return x !== t; })).slice(0, 2).map(function (x) { return x[3]; });
      return { cons: 'HAY QUE ' + t[0] + ' ' + t[1] + '. ¿CÓMO PUEDE AYUDAR UN CHICO?', html: '<div class="md-emo">' + t[1] + '</div>', ops: mezclar([t[3]].concat(otr)), ok: t[3], ayuda: 'BUSCÁ LA AYUDA QUE TIENE QUE VER CON ' + t[0] + '.', bien: '¡SÍ! PUEDE ' + t[3] + '.' }; });
  } };

  // el reparto de tareas: una tabla de quién hace qué
  var QUIEN = [['👩', 'MAMÁ'], ['👨', 'PAPÁ'], ['👦', 'TOMI'], ['👵', 'ABUELA']];
  function tablaRep(rep, hasta) { return '<table class="md-rep"><tr><th>TAREA</th><th>¿QUIÉN?</th></tr>' + rep.slice(0, hasta).map(function (r) { return '<tr><td>' + r[0][1] + ' ' + r[0][0] + '</td><td>' + r[1][0] + ' ' + r[1][1] + '</td></tr>'; }).join('') + '</table>'; }
  function armaRep(semilla) { var ts = TARC.slice(0, 5), qs = QUIEN.slice(); return ts.map(function (t, i) { return [t, qs[(i + semilla) % qs.length]]; }); }
  M.reparto = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('s', 'Familia', [[0, 'DE TOMI'], [1, 'DE OTRA SEMANA']], 0), function (o) { var rep = armaRep(+(o.s || 0) ? 2 : 0);
      return [{ vis: tablaRep(rep, 0), txt: 'EN LA FAMILIA DE TOMI SE <b>REPARTEN</b> LAS TAREAS: CADA UNO HACE UNA PARTE.' },
        { vis: tablaRep(rep, 2), txt: 'LO ANOTAN EN UNA TABLA: DE UN LADO LA TAREA Y DEL OTRO QUIÉN LA HACE.' },
        { vis: tablaRep(rep, 5), txt: rep[2][1][1] + ' SE OCUPA DE ' + rep[2][0][0] + ', Y ' + rep[4][1][1] + ' DE ' + rep[4][0][0] + '.' },
        { vis: tablaRep(rep, 5) + card('🤝 TODOS AYUDAN, GRANDES Y CHICOS'), txt: 'ASÍ NADIE HACE TODO SOLO: LAS TAREAS SON DE TODOS LOS QUE VIVEN EN LA CASA.' }]; });
  } };
  M.reparto_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var rep = armaRep(Math.floor(Math.random() * 4)), r = rep[N.rot(rep.length, u)];
      return { cons: 'MIRÁ LA TABLA. ¿QUIÉN SE OCUPA DE <b>' + r[0][0] + '</b>?', html: tablaRep(rep, 5), ops: QUIEN.map(function (q) { return q[1]; }), ok: r[1][1], ayuda: 'BUSCÁ LA FILA DE ' + r[0][0] + ' Y MIRÁ AL LADO.', bien: '¡SÍ! ' + r[1][1] + '.' }; });
  } };

  // las viviendas: casa, departamento, casa de campo y cabaña
  function vivD(k) { var s = rc(0, 0, 360, 200, '#E3F2FD') + rc(0, 170, 360, 30, k === 2 ? '#C5E1A5' : '#CFD8DC');
    if (k === 0) s += '<polygon points="110,90 180,40 250,90" fill="#E57373" stroke="' + C.osc + '" stroke-width="3"/>' + rc(120, 90, 120, 80, '#FFE0B2', C.osc, 3) + rc(165, 125, 30, 45, '#8D6E63') + rc(132, 102, 24, 20, '#B3E5FC', C.osc, 2) + rc(204, 102, 24, 20, '#B3E5FC', C.osc, 2);
    else if (k === 1) { s += rc(120, 20, 120, 150, '#B0BEC5', C.osc, 3); for (var f = 0; f < 5; f++) for (var c = 0; c < 3; c++) s += rc(132 + c * 36, 30 + f * 26, 22, 16, '#FFF59D', C.osc, 1); s += rc(165, 150, 30, 20, '#5D4037'); }
    else if (k === 2) s += '<polygon points="60,100 120,55 180,100" fill="#A1887F" stroke="' + C.osc + '" stroke-width="3"/>' + rc(70, 100, 100, 70, '#FFF8E1', C.osc, 3) + rc(108, 130, 24, 40, '#8D6E63') + em(240, 140, '🐄', 36) + em(300, 120, '🌳', 48) + em(220, 80, '🌳', 40);
    else { s += '<polygon points="110,95 180,45 250,95" fill="#5D4037" stroke="' + C.osc + '" stroke-width="3"/>'; for (var t = 0; t < 5; t++) s += rc(120, 95 + t * 15, 120, 15, t % 2 ? '#A1887F' : '#8D6E63', C.osc, 1); s += rc(165, 130, 30, 40, '#4E342E') + em(60, 70, '⛰️', 50) + em(310, 140, '🌲', 46); }
    return S(360, 200, s); }
  var VIVS = [['CASA', 'EN LA CIUDAD O EN EL PUEBLO, CON SU PROPIA PUERTA A LA CALLE'], ['DEPARTAMENTO', 'EN UN EDIFICIO: MUCHAS VIVIENDAS UNA ARRIBA DE OTRA'], ['CASA DE CAMPO', 'LEJOS DE LA CIUDAD, CON MUCHO ESPACIO, PLANTAS Y ANIMALES'], ['CABAÑA', 'DE TRONCOS DE MADERA, CERCA DE LAS MONTAÑAS O EL BOSQUE']];
  M.viviendas = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('v', 'Vivienda', VIVS.map(function (v, i) { return [i, v[0]]; }), 0), function (o) { var k = +(o.v || 0), v = VIVS[k] || VIVS[0];
      return [{ vis: '<div class="md-emo">👨‍👩‍👧</div>', txt: 'TODAS LAS FAMILIAS NECESITAN UN LUGAR DONDE VIVIR: UNA <b>VIVIENDA</b>.' },
        { vis: vivD(k), txt: 'MIRAMOS ' + (k === 0 || k === 2 ? 'UNA ' : k === 1 ? 'UN ' : 'UNA ') + '<b>' + v[0] + '</b>.' },
        { vis: vivD(k) + card('📍 ' + v[1]), txt: 'ESTÁ ' + v[1] + '.' },
        { vis: vivD(k) + card('🛏️ PROTEGE DE LA LLUVIA, EL FRÍO Y EL CALOR'), txt: 'TODAS LAS VIVIENDAS NOS PROTEGEN Y NOS DAN UN LUGAR PARA DORMIR, COMER Y ESTAR EN FAMILIA. CAMBIÁ LA VIVIENDA.' }]; });
  } };
  M.viviendas_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(VIVS.length, u); return { cons: '¿QUÉ VIVIENDA ES?', html: vivD(k), ops: VIVS.map(function (v) { return v[0]; }), ok: VIVS[k][0], ayuda: 'MIRÁ DÓNDE ESTÁ Y CÓMO ES: ¿TIENE MUCHAS VENTANAS UNA ARRIBA DE OTRA? ¿HAY ANIMALES? ¿ES DE TRONCOS?', bien: '¡SÍ! ES ' + (k === 1 ? 'UN ' : 'UNA ') + VIVS[k][0] + '.' }; });
  } };

  // de qué está hecha la casa
  var MATV = { 'LADRILLO': '#D84315', 'MADERA': '#8D6E63', 'ADOBE': '#D7B98E', 'CHAPA': '#90A4AE', 'TEJAS': '#E64A19', 'VIDRIO': '#B3E5FC' };
  var CASAS = [['PARED DE LADRILLO', { PARED: 'LADRILLO', TECHO: 'CHAPA', PUERTA: 'MADERA', VENTANA: 'VIDRIO' }], ['PARED DE MADERA', { PARED: 'MADERA', TECHO: 'CHAPA', PUERTA: 'MADERA', VENTANA: 'VIDRIO' }], ['PARED DE ADOBE', { PARED: 'ADOBE', TECHO: 'TEJAS', PUERTA: 'MADERA', VENTANA: 'VIDRIO' }]];
  function texMat(x, y, w, h, m) { var s = rc(x, y, w, h, MATV[m], C.osc, 3), i, j;
    if (m === 'LADRILLO') for (j = 0; j < h; j += 14) for (i = (j / 14) % 2 ? -15 : 0; i < w; i += 30) s += rc(Math.max(x, x + i), y + j, Math.min(30, w - Math.max(0, i)), 14, 'none', '#FFCCBC', 1);
    if (m === 'MADERA') for (j = 12; j < h; j += 12) s += ln(x, y + j, x + w, y + j, '#5D4037', 1.5);
    if (m === 'ADOBE') for (j = 0; j < h; j += 22) for (i = (j / 22) % 2 ? -20 : 0; i < w; i += 40) s += rc(Math.max(x, x + i), y + j, Math.min(40, w - Math.max(0, i)), 22, 'none', '#A1887F', 1);
    return s; }
  function casaMat(c, k, conRot) { var m = c[1], s = rc(0, 0, 380, 230, '#E3F2FD');
    if (k >= 1) s += texMat(110, 90, 160, 120, m.PARED);
    if (k >= 2) { s += '<polygon points="90,92 190,30 290,92" fill="' + MATV[m.TECHO] + '" stroke="' + C.osc + '" stroke-width="3"/>'; if (m.TECHO === 'CHAPA') for (var i = 0; i < 9; i++) s += ln(110 + i * 20, 80, 150 + i * 10, 50, '#607D8B', 1.5); }
    if (k >= 3) s += texMat(170, 150, 40, 60, m.PUERTA);
    if (k >= 4) s += rc(124, 110, 34, 28, MATV.VIDRIO, C.osc, 2) + rc(222, 110, 34, 28, MATV.VIDRIO, C.osc, 2);
    if (conRot) [['PARED', 290, 190], ['TECHO', 300, 60], ['PUERTA', 60, 190], ['VENTANA', 60, 125]].forEach(function (r, i) { if (k > i) s += tx(r[1], r[2], r[0] + ': ' + m[r[0]], { a: 'middle', s: 11, w: 900, c: C.coral }); });
    return S(380, 230, s); }
  M.casa_materiales = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Casa con', CASAS.map(function (c, i) { return [i, c[0]]; }), 0), function (o) { var c = CASAS[+(o.c || 0)] || CASAS[0], m = c[1];
      return [{ vis: casaMat(c, 1, true), txt: 'PRIMERO LEVANTAMOS LAS <b>PAREDES</b>: ESTAS SON DE <b>' + m.PARED + '</b>.' },
        { vis: casaMat(c, 2, true), txt: 'ARRIBA VA EL <b>TECHO</b>, DE <b>' + m.TECHO + '</b>, PARA QUE NO ENTRE LA LLUVIA.' },
        { vis: casaMat(c, 3, true), txt: 'LA <b>PUERTA</b> ES DE <b>MADERA</b>.' },
        { vis: casaMat(c, 4, true), txt: 'LAS <b>VENTANAS</b> TIENEN <b>VIDRIO</b>, PARA QUE ENTRE LA LUZ. CADA PARTE ESTÁ HECHA CON UN <b>MATERIAL</b>.' }]; });
  } };
  M.casa_materiales_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var c = pick(CASAS), parte = ['PARED', 'TECHO', 'PUERTA', 'VENTANA'][N.rot(4, u)], ok = c[1][parte], ops = mezclar([ok].concat(mezclar(Object.keys(MATV).filter(function (x) { return x !== ok; })).slice(0, 2)));
      return { cons: 'MIRÁ LA CASA. ¿DE QUÉ ' + { PARED: 'SON LAS PAREDES', TECHO: 'ES EL TECHO', PUERTA: 'ES LA PUERTA', VENTANA: 'SON LAS VENTANAS' }[parte] + '?', html: casaMat(c, 4, false), ops: ops, ok: ok, ayuda: 'LADRILLO: ROJO CON RAYITAS. MADERA: MARRÓN CON TABLAS. ADOBE: BARRO CLARO. CHAPA: GRIS CON ONDAS. VIDRIO: CELESTE, DEJA VER.', bien: '¡SÍ! ES DE ' + ok + '.' }; });
  } };

  // mi historia: una línea de vida
  var VIDAF = [['👶', 'NACÍ', 'AL NACER'], ['🚼', 'EMPECÉ A CAMINAR', 'CON 1 AÑO'], ['🎨', 'FUI AL JARDÍN', 'CON 4 AÑOS'], ['✏️', 'EMPECÉ PRIMER GRADO', 'CON 6 AÑOS']];
  function lineaVida(k) { var s = ln(30, 110, 370, 110, C.osc, 4) + '<polygon points="370,102 386,110 370,118" fill="' + C.osc + '"/>' + tx(30, 190, 'ANTES', { s: 11, w: 900 }) + tx(350, 190, 'HOY', { s: 11, w: 900 });
    VIDAF.forEach(function (v, i) { if (i > k) return; var x = 60 + i * 95; s += ci(x, 110, 7, i === k ? C.coral : C.teal) + em(x, 60, v[0], 40) + tx(x, 140, v[1].split(' ').slice(0, 2).join(' '), { a: 'middle', s: 10, w: 900 }) + tx(x, 156, v[1].split(' ').slice(2).join(' '), { a: 'middle', s: 10, w: 900 }) + tx(x, 172, v[2], { a: 'middle', s: 9, c: C.teal }); });
    return S(400, 200, s); }
  M.mi_historia = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = VIDAF.map(function (v, k) { return { vis: lineaVida(k), txt: (k === 0 ? 'MI <b>HISTORIA</b> EMPIEZA EL DÍA QUE ' : v[2] + ', ') + v[1] + '.' }; });
      P.push({ vis: lineaVida(3), txt: 'LO ORDENAMOS EN UNA LÍNEA: A LA IZQUIERDA LO QUE PASÓ <b>ANTES</b> Y A LA DERECHA LO MÁS CERCANO A <b>HOY</b>.' }); return P; });
  } };
  M.mi_historia_x = { tipo: 'ejercicio', render: function (el, p, api) {
    ordenar(el, api, function () { var v = VIDAF.slice(); if (Math.random() < .5) v = [VIDAF[0], VIDAF[2], VIDAF[3]]; return { cons: 'ORDENÁ LA HISTORIA DE SOFI: TOCÁ DESDE LO QUE PASÓ PRIMERO.', html: '<div class="md-emo">👧</div>', items: v.map(function (x) { return x[0] + ' ' + x[1]; }), bien: '¡MUY BIEN! DE LO MÁS VIEJO A LO MÁS NUEVO.' }; });
  } };

  // el álbum: buscar, preguntar, ordenar y pegar
  var PASOSA = [['📷', 'BUSCAMOS FOTOS O HACEMOS DIBUJOS'], ['🗣️', 'PREGUNTAMOS EN CASA: «¿CUÁNDO FUE ESTO?»'], ['↔️', 'LAS ORDENAMOS DE LA MÁS VIEJA A LA MÁS NUEVA'], ['📒', 'LAS PEGAMOS Y ESCRIBIMOS ABAJO QUÉ PASÓ']];
  function albumD(ord, mal) { return '<div class="md-album">' + ord.map(function (k, i) { return '<span class="' + (mal === i ? 'mal' : '') + '">' + VIDAF[k][0] + '<b>' + VIDAF[k][1] + '</b></span>'; }).join('') + '</div>'; }
  M.album = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = PASOSA.map(function (q, k) { return { vis: fila(PASOSA.slice(0, k + 1).map(function (x, j) { return ficha(x[0], String(j + 1), j === k ? 'on' : ''); }).join('')) + card(q[0] + ' ' + q[1]), txt: (k + 1) + '. ' + q[1] + '.' }; });
      P.push({ vis: albumD([0, 1, 2, 3]), txt: 'ASÍ QUEDA EL <b>ÁLBUM</b>: UN LIBRO CON FOTOS O DIBUJOS EN ORDEN QUE CUENTA MI HISTORIA.' }); return P; });
  } };
  M.album_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var sw = N.rot(3, u), ord = [0, 1, 2, 3], t = ord[sw]; ord[sw] = ord[sw + 1]; ord[sw + 1] = t; var malk = ord[sw];
      return { cons: 'EL ÁLBUM DE TOMI ESTÁ DESORDENADO. ¿QUÉ FOTO ESTÁ MAL UBICADA (VA DESPUÉS)?', html: albumD(ord), ops: [0, 1, 2, 3].map(function (k) { return VIDAF[k][1]; }), ok: VIDAF[malk][1], ayuda: 'PENSÁ QUÉ PASÓ PRIMERO: NACER, CAMINAR, EL JARDÍN Y PRIMER GRADO.', bien: '¡SÍ! ' + VIDAF[malk][1] + ' VA DESPUÉS.' }; });
  } };

  // ============ MI ESCUELA ES UNA INSTITUCIÓN (Sociales 1, misión 2): para qué vamos, los trabajos, sin ese trabajo, las normas del aula, sin normas, el plano y los espacios ============
  var PARA = [['APRENDER', '📖', 'APRENDEMOS A LEER, A ESCRIBIR Y A CONTAR', ['SOFI APRENDE A SUMAR', 'TOMI LEE SU PRIMER CUENTO', 'ANA ESCRIBE SU NOMBRE']], ['JUGAR', '⚽', 'EN EL RECREO JUGAMOS Y NOS DIVERTIMOS', ['LUCAS SALTA LA SOGA EN EL RECREO', 'EMA JUEGA A LA MANCHA']], ['HACER AMIGOS', '🤝', 'CONOCEMOS COMPAÑEROS Y COMPARTIMOS', ['JUAN CONOCE A UN COMPAÑERO NUEVO', 'SOFI COMPARTE SUS LÁPICES CON ANA']], ['CUIDARNOS', '🍎', 'NOS DAN DE COMER Y NOS CUIDAN', ['TOMI ALMUERZA EN EL COMEDOR', 'LA MAESTRA CURA LA RODILLA DE LUCAS']]];
  M.escuela_para = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🏫</div><p class="md-big">MI ESCUELA</p>', txt: 'TODOS LOS CHICOS TIENEN DERECHO A IR A LA ESCUELA. ¿PARA QUÉ VAMOS?' }];
      PARA.forEach(function (q, k) { P.push({ vis: fila(PARA.slice(0, k + 1).map(function (x, j) { return ficha(x[1], x[0], j === k ? 'on' : ''); }).join('')) + card(q[1] + ' ' + q[2]), txt: 'VAMOS PARA <b>' + q[0] + '</b>: ' + q[2] + '.' }); });
      return P; });
  } };
  M.escuela_para_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, L = []; PARA.forEach(function (q) { q[3].forEach(function (s) { L.push([s, q]); }); });
    elegir(el, api, function () { var s = L[N.rot(L.length, u)]; return { cons: s[0] + '. ¿PARA QUÉ VINO A LA ESCUELA EN ESE MOMENTO?', html: '<div class="md-emo">' + s[1][1] + '</div>', ops: PARA.map(function (q) { return q[0]; }), ok: s[1][0], ayuda: 'PENSÁ: ¿ESTÁ APRENDIENDO, JUGANDO, HACIENDO AMIGOS O LO ESTÁN CUIDANDO?', bien: '¡SÍ! PARA ' + s[1][0] + '.' }; });
  } };

  // quién trabaja en la escuela y qué hace
  var TRAB = [['LA MAESTRA', '👩‍🏫', 'ENSEÑA A LEER, ESCRIBIR Y CONTAR', '📚', 'NO APRENDERÍAMOS COSAS NUEVAS'], ['LA DIRECTORA', '👩‍💼', 'ORGANIZA LA ESCUELA Y HABLA CON LAS FAMILIAS', '🗂️', 'NADIE ORGANIZARÍA LOS HORARIOS NI LOS ACTOS'], ['EL PORTERO', '🧹', 'LIMPIA Y ABRE LA PUERTA DE LA ESCUELA', '🔑', 'LA ESCUELA ESTARÍA SUCIA Y CERRADA'], ['LA COCINERA', '👩‍🍳', 'PREPARA EL ALMUERZO Y LA MERIENDA', '🍲', 'NO TENDRÍAMOS LA COMIDA'], ['LA BIBLIOTECARIA', '📖', 'CUIDA LOS LIBROS Y LOS PRESTA', '📕', 'LOS LIBROS SE PERDERÍAN Y NADIE LOS PRESTARÍA'], ['EL PROFE DE EDUCACIÓN FÍSICA', '🏃', 'ENSEÑA JUEGOS Y DEPORTES', '⚽', 'NO APRENDERÍAMOS A MOVERNOS Y JUGAR EN EQUIPO']];
  M.trabajos_escuela = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('t', 'Trabaja', TRAB.map(function (t, i) { return [i, t[0].replace(/^(LA|EL) /, '')]; }), 0), function (o) { var t = TRAB[+(o.t || 0)] || TRAB[0];
      return [{ vis: '<div class="md-emo">' + t[1] + '</div><p class="md-big">' + t[0] + '</p>', txt: 'EN LA ESCUELA TRABAJAN MUCHAS PERSONAS. MIRAMOS A ' + t[0] + '.' },
        { vis: '<div class="md-emo">' + t[1] + ' ' + t[3] + '</div>' + card('🛠️ ' + t[2]), txt: '¿QUÉ HACE? ' + t[2] + '.' },
        { vis: '<div class="md-emo">' + t[1] + '</div>' + card('💰 RECIBE UN SUELDO POR SU TRABAJO'), txt: 'ESE ES SU <b>TRABAJO</b>: LO HACE PARA AYUDAR A TODOS Y COBRA UN SUELDO POR ESO.' },
        { vis: fila(TRAB.map(function (x) { return ficha(x[1], x[0].replace(/^(LA|EL) /, ''), x === t ? 'on' : ''); }).join('')), txt: 'CADA PERSONA HACE UN TRABAJO DISTINTO Y JUNTOS HACEN QUE LA ESCUELA FUNCIONE.' }]; });
  } };
  M.trabajos_escuela_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var t = TRAB[N.rot(TRAB.length, u)]; return { cons: '¿QUIÉN ' + t[2] + '?', html: '<div class="md-emo">' + t[3] + '</div>', ops: mezclar([t].concat(mezclar(TRAB.filter(function (x) { return x !== t; })).slice(0, 2))).map(function (x) { return x[1] + ' ' + x[0]; }), ok: t[1] + ' ' + t[0], ayuda: 'PENSÁ EN QUÉ HACE CADA PERSONA DE LA ESCUELA.', bien: '¡SÍ! ' + t[0] + '.' }; });
  } };

  // si faltara ese trabajo: todos son importantes
  M.sin_trabajo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('t', 'Si falta', TRAB.map(function (t, i) { return [i, t[0].replace(/^(LA|EL) /, '')]; }), 3), function (o) { var t = TRAB[+(o.t || 0)] || TRAB[3];
      return [{ vis: '<div class="md-emo">' + t[1] + ' ' + t[3] + '</div>' + card('✅ ' + t[2]), txt: 'TODOS LOS DÍAS ' + t[0] + ' ' + t[2] + '.' },
        { vis: '<div class="md-emo md-gris">' + t[1] + ' ' + t[3] + '</div>' + card('❓ ¿Y SI UN DÍA NADIE HICIERA ESE TRABAJO?'), txt: 'IMAGINAMOS: ¿QUÉ PASARÍA SI NADIE HICIERA ESE TRABAJO?' },
        { vis: card('😟 ' + t[4], 'mal'), txt: t[4] + '.' },
        { vis: fila(TRAB.map(function (x) { return ficha(x[1], '💚'); }).join('')), txt: 'POR ESO <b>TODOS LOS TRABAJOS SON IMPORTANTES</b>: LA ESCUELA NECESITA A CADA UNO.' }]; });
  } };
  M.sin_trabajo_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var t = TRAB[N.rot(TRAB.length, u)]; return { cons: 'SI UN DÍA NADIE HICIERA EL TRABAJO DE ' + t[0] + ' ' + t[1] + ', ¿QUÉ PASARÍA?', html: '<div class="md-emo">' + t[1] + '</div>', ops: mezclar([t].concat(mezclar(TRAB.filter(function (x) { return x !== t; })).slice(0, 2))).map(function (x) { return x[4]; }), ok: t[4], ayuda: 'PRIMERO PENSÁ QUÉ HACE ' + t[0] + '.', bien: '¡SÍ! POR ESO SU TRABAJO ES IMPORTANTE.' }; });
  } };

  // las normas del aula: problema, norma y para qué sirve
  var NAULA = [['TODOS HABLAN A LA VEZ', '🗣️', 'LEVANTAMOS LA MANO PARA HABLAR', '✋', 'ASÍ NOS ESCUCHAMOS TODOS'], ['CHICOS CORREN EN EL AULA', '🏃', 'EN EL AULA CAMINAMOS', '🚶', 'ASÍ NADIE SE GOLPEA NI SE CAE'], ['UNO SE QUEDA CON TODOS LOS LÁPICES', '🖍️', 'COMPARTIMOS LOS MATERIALES', '🤝', 'ASÍ TODOS PUEDEN DIBUJAR'], ['EL PISO ESTÁ LLENO DE PAPELES', '🧻', 'CADA UNO ORDENA SU LUGAR', '🗑️', 'ASÍ EL AULA QUEDA LIMPIA']];
  M.normas_aula = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('n', 'Problema', NAULA.map(function (q, i) { return [i, q[0]]; }), 0), function (o) { var q = NAULA[+(o.n || 0)] || NAULA[0];
      return [{ vis: '<div class="md-emo">' + q[1] + '</div>' + card('😟 ' + q[0], 'mal'), txt: 'EN EL AULA HAY UN PROBLEMA: ' + q[0] + '.' },
        { vis: '<div class="md-emo">' + q[3] + '</div>' + card('📋 NORMA: ' + q[2]), txt: 'PARA RESOLVERLO TENEMOS UNA <b>NORMA</b>: ' + q[2] + '.' },
        { vis: '<div class="md-emo">' + q[3] + '</div>' + card('💚 ' + q[4]), txt: '¿PARA QUÉ SIRVE? ' + q[4] + '. LAS NORMAS NOS <b>CUIDAN</b> A TODOS.' },
        { vis: '<div class="md-cartel-n">' + NAULA.map(function (x) { return '<p>' + x[3] + ' ' + x[2] + '</p>'; }).join('') + '</div>', txt: 'LAS NORMAS DEL AULA LAS ESCRIBIMOS EN UN CARTEL PARA RECORDARLAS Y CUMPLIRLAS.' }]; });
  } };
  M.normas_aula_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = NAULA[N.rot(NAULA.length, u)]; return { cons: 'EN EL AULA: ' + q[0] + ' ' + q[1] + '. ¿QUÉ NORMA NOS AYUDA?', ops: mezclar(NAULA.map(function (x) { return x[2]; })).slice(0, 4), ok: q[2], ayuda: 'BUSCÁ LA NORMA QUE ARREGLA ESE PROBLEMA.', bien: '¡SÍ! ' + q[4] + '.' }; });
  } };

  // sin normas, ¿qué pasa? cumple o no cumple
  var CUMP = [['LEVANTA LA MANO PARA HABLAR', 0], ['ESPERA SU TURNO EN LA FILA', 0], ['CAMINA DESPACIO EN EL AULA', 0], ['GUARDA LOS MATERIALES', 0], ['GRITA PARA QUE LO ESCUCHEN', 1], ['CORRE ENTRE LOS BANCOS', 1], ['TIRA PAPELES AL PISO', 1], ['SE LLEVA LOS LÁPICES DE TODOS', 1]];
  function aulaD(con) { var s = rc(0, 0, 380, 190, '#FFF8E1') + rc(20, 20, 140, 60, '#2E7D32', C.osc, 3) + tx(90, 56, con ? 'HOY: CUENTOS' : '¿?', { a: 'middle', s: 13, w: 900, c: '#fff' });
    if (con) s += em(70, 140, '🙋', 40) + em(150, 140, '🧒', 40) + em(230, 140, '👧', 40) + em(310, 140, '👦', 40) + em(300, 50, '👩‍🏫', 44) + em(250, 50, '💬', 26);
    else s += em(70, 140, '🗣️', 40) + em(150, 120, '🏃', 40) + em(230, 150, '😣', 40) + em(310, 130, '🗣️', 40) + em(300, 50, '👩‍🏫', 44) + em(250, 50, '❓', 26) + em(190, 175, '🧻', 22) + em(100, 178, '🧻', 22);
    return S(380, 190, s); }
  M.sin_normas = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [
      { vis: aulaD(false), txt: 'IMAGINAMOS UN AULA <b>SIN NORMAS</b>: TODOS GRITAN, CORREN Y TIRAN PAPELES.' },
      { vis: aulaD(false) + card('😣 NADIE ESCUCHA, ALGUIEN SE GOLPEA Y EL AULA ESTÁ SUCIA', 'mal'), txt: '¿QUÉ PASA? LA MAESTRA NO PUEDE ENSEÑAR Y ALGUIEN SE LASTIMA.' },
      { vis: aulaD(true), txt: 'AHORA EL AULA <b>CON NORMAS</b>: LEVANTAN LA MANO, ESCUCHAN Y CAMINAN.' },
      { vis: aulaD(true) + card('😊 TODOS APRENDEN Y ESTÁN BIEN'), txt: 'CUANDO <b>CUMPLIMOS</b> LAS NORMAS, TODOS ESTAMOS BIEN Y PODEMOS APRENDER.' }]; });
  } };
  M.sin_normas_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(CUMP.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(CUMP.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿CUMPLE LA NORMA O NO?', cajas: ['✅ CUMPLE', '❌ NO CUMPLE'], items: mezclar(it).map(function (x, i) { return { v: 'k' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // el plano de la escuela y sus espacios
  var ESPS = [['AULA', '✏️', 20, 20, 130, 80, 'APRENDEMOS', 'ESCRIBIR EN EL CUADERNO'], ['BIBLIOTECA', '📚', 160, 20, 110, 80, 'LEEMOS Y PEDIMOS LIBROS', 'BUSCAR UN CUENTO'], ['DIRECCIÓN', '🗂️', 280, 20, 100, 80, 'TRABAJA LA DIRECTORA', 'LLEVAR UNA NOTA A LA DIRECTORA'], ['PATIO', '⚽', 20, 110, 220, 100, 'JUGAMOS EN EL RECREO', 'SALTAR LA SOGA'], ['COMEDOR', '🍲', 250, 110, 130, 50, 'ALMORZAMOS', 'ALMORZAR'], ['BAÑOS', '🚻', 250, 165, 130, 45, 'NOS LAVAMOS LAS MANOS', 'LAVARSE LAS MANOS']];
  function planoEsc(k, tap, todo) { var s = rc(0, 0, 400, 230, '#ECEFF1') + rc(10, 10, 380, 210, '#fff', C.osc, 3);
    ESPS.forEach(function (e, i) { if (!tap && !todo && k != null && i > k) return; var on = k === i, g = rc(e[2], e[3], e[4], e[5], on ? '#FFE082' : (e[0] === 'PATIO' ? '#C8E6C9' : '#E0F2F1'), C.osc, 2) + em(e[2] + e[4] / 2, e[3] + e[5] / 2 - 6, e[1], e[5] < 60 ? 18 : 26) + tx(e[2] + e[4] / 2, e[3] + e[5] - 6, e[0], { a: 'middle', s: 11, w: 900 });
      s += tap ? '<g data-t="' + e[0] + '" class="nat-tap">' + g + '</g>' : g; });
    return S(400, 230, s); }
  M.plano_escuela = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: planoEsc(-1), txt: 'ESTE ES EL <b>PLANO</b> DE UNA ESCUELA: LA DIBUJAMOS VISTA DESDE ARRIBA, COMO LA VE UN PÁJARO.' }];
      ESPS.forEach(function (e, k) { P.push({ vis: planoEsc(k), txt: e[1] + (e[0] === 'BAÑOS' ? ' LOS' : ' EL') + ' <b>' + e[0] + '</b>' + (e[0] === 'BAÑOS' ? ': SON LOS ESPACIOS DONDE ' : ': ES EL ESPACIO DONDE ') + e[6] + '.' }); });
      return P; });
  } };
  M.plano_escuela_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    tocar(el, api, function () { var e = ESPS[N.rot(ESPS.length, u)]; return { cons: 'TOCÁ EN EL PLANO: <b>' + e[0] + '</b>.', svg: planoEsc(null, true), ok: e[0], ayuda: 'LEÉ LOS NOMBRES DE CADA ESPACIO Y MIRÁ LOS DIBUJITOS.', bien: '¡SÍ! AHÍ ESTÁ ' + (e[0] === 'BAÑOS' ? 'LOS BAÑOS' : 'EL ' + e[0]) + '.' }; });
  } };

  // para qué sirve cada espacio: ¿a dónde vamos?
  M.espacio_uso = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('e', 'Quiero', ESPS.map(function (e, i) { return [i, e[7]]; }), 3), function (o) { var k = +(o.e || 0), e = ESPS[k] || ESPS[3];
      return [{ vis: '<div class="md-emo">🧒💭</div>' + card('QUIERO ' + e[7]), txt: 'TOMI QUIERE ' + e[7] + '. ¿A QUÉ ESPACIO TIENE QUE IR?' },
        { vis: planoEsc(k, false, true), txt: 'BUSCAMOS EN EL PLANO EL LUGAR QUE SIRVE PARA ESO.' },
        { vis: planoEsc(k, false, true) + card(e[1] + ' ' + e[0] + ': ' + e[6]), txt: 'VA ' + (e[0] === 'BAÑOS' ? 'A LOS BAÑOS' : 'AL ' + e[0]) + ', PORQUE AHÍ ' + e[6] + '. CADA ESPACIO TIENE UN <b>USO</b>.' }]; });
  } };
  M.espacio_uso_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var e = ESPS[N.rot(ESPS.length, u)]; return { cons: 'QUERÉS ' + e[7] + '. ¿A DÓNDE VAS?', ops: mezclar([e].concat(mezclar(ESPS.filter(function (x) { return x !== e; })).slice(0, 2))).map(function (x) { return x[1] + ' ' + x[0]; }), ok: e[1] + ' ' + e[0], ayuda: 'PENSÁ PARA QUÉ SIRVE CADA ESPACIO.', bien: '¡SÍ! ' + e[0] + ': ' + e[6] + '.' }; });
  } };

  // ============ MI BARRIO Y SUS LUGARES (Sociales 1, misión 3): el barrio, el recorrido, la manzana, el croquis, la plaza, lugares de encuentro, el monumento y la placa ============
  var BLUG = [['CASAS', '🏠', 'DONDE VIVEN LAS FAMILIAS', 'PARA QUE VIVAN LAS FAMILIAS'], ['NEGOCIOS', '🏪', 'DONDE COMPRAMOS LO QUE NECESITAMOS', 'PARA COMPRAR LO QUE NECESITAMOS'], ['PLAZA', '🌳', 'DONDE JUGAMOS Y NOS ENCONTRAMOS', 'PARA JUGAR Y ENCONTRARNOS'], ['ESCUELA', '🏫', 'DONDE APRENDEMOS', 'PARA APRENDER'], ['ÁRBOLES', '🌲', 'QUE DAN SOMBRA EN LA VEREDA', 'PARA DAR SOMBRA EN LA VEREDA']];
  function calleB(k) { var s = rc(0, 0, 400, 200, '#E3F2FD') + rc(0, 140, 400, 16, '#BDBDBD') + rc(0, 156, 400, 44, '#616161'); for (var i = 0; i < 8; i++) s += rc(10 + i * 52, 176, 26, 4, '#fff');
    var pos = [[['🏠', 40], ['🏠', 300]], [['🏪', 100], ['🏪', 360]], [['🌳', 160], ['🌳', 200]], [['🏫', 250]], [['🌲', 70], ['🌲', 330]]];
    pos.forEach(function (ps, j) { if (k != null && j > k) return; ps.forEach(function (q) { s += em(q[1], j === 4 ? 128 : 105, q[0], j === 4 ? 26 : 50); }); });
    return S(400, 200, s); }
  M.barrio = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: calleB(-1), txt: 'UN <b>BARRIO</b> ES UNA PARTE DE LA CIUDAD O DEL PUEBLO. MIRAMOS UNA CALLE DE UN BARRIO.' }];
      BLUG.forEach(function (b, k) { P.push({ vis: calleB(k), txt: b[1] + ' HAY <b>' + b[0] + '</b>, ' + b[2] + '.' }); });
      return P; });
  } };
  M.barrio_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var b = BLUG[N.rot(BLUG.length, u)]; return { cons: '¿QUÉ LUGAR DEL BARRIO SIRVE ' + b[3] + '?', html: '<div class="md-emo">🏘️</div>', ops: mezclar([b].concat(mezclar(BLUG.filter(function (x) { return x !== b; })).slice(0, 2))).map(function (x) { return x[1] + ' ' + x[0]; }), ok: b[1] + ' ' + b[0], ayuda: 'PENSÁ PARA QUÉ SIRVE CADA LUGAR DEL BARRIO.', bien: '¡SÍ! ' + b[0] + ': ' + b[2] + '.' }; });
  } };

  // el recorrido: miramos, escuchamos y anotamos
  var SENTB = [['👀', 'MIRAMOS', 'CASAS, NEGOCIOS, ÁRBOLES Y CARTELES'], ['👂', 'ESCUCHAMOS', 'AUTOS, PÁJAROS Y GENTE QUE CHARLA'], ['📝', 'ANOTAMOS', 'CUÁNTOS HAY DE CADA COSA']];
  function regB(c) { return '<table class="md-rep"><tr><th>LUGAR</th><th>¿CUÁNTOS?</th></tr>' + [['🏠 CASAS', c[0]], ['🏪 NEGOCIOS', c[1]], ['🌲 ÁRBOLES', c[2]]].map(function (r) { return '<tr><td>' + r[0] + '</td><td>' + r[1] + '</td></tr>'; }).join('') + '</table>'; }
  M.recorrido_barrio = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Cuadra de', [[0, 'SOFI'], [1, 'TOMI']], 0), function (o) { var c = +(o.c || 0) ? [4, 3, 6] : [6, 2, 3];
      return [{ vis: '<div class="md-emo">👩‍🏫🧒🧒</div>' + card('🤝 SALIMOS SIEMPRE CON UN ADULTO'), txt: 'VAMOS A <b>RECORRER</b> LA CUADRA. SALIMOS SIEMPRE ACOMPAÑADOS POR UN ADULTO.' }].concat(SENTB.map(function (q, k) { return { vis: fila(SENTB.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')) + card(q[0] + ' ' + q[2]), txt: 'MIENTRAS CAMINAMOS, <b>' + q[1] + '</b>: ' + q[2] + '.' }; })).concat([{ vis: regB(c), txt: 'AL VOLVER, EL REGISTRO NOS MUESTRA LO QUE HAY: ' + c[0] + ' CASAS, ' + c[1] + ' NEGOCIOS Y ' + c[2] + ' ÁRBOLES.' }]); });
  } };
  M.recorrido_barrio_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var c; do { c = [2 + Math.floor(Math.random() * 6), 1 + Math.floor(Math.random() * 6), 1 + Math.floor(Math.random() * 6)]; } while (c[1] === c[2] || c[0] === c[1]); var k = N.rot(2, u), a = k ? ['NEGOCIOS', 1] : ['CASAS', 0], b = ['ÁRBOLES', 2], mas = c[a[1]] > c[b[1]] ? a[0] : b[0];
      return { cons: 'MIRÁ EL REGISTRO DE LA CUADRA. ¿QUÉ HABÍA MÁS: ' + a[0] + ' O ' + b[0] + '?', html: regB(c), ops: [a[0], b[0]], ok: mas, ayuda: 'COMPARÁ LOS DOS NÚMEROS: ¿CUÁL ES MÁS GRANDE?', bien: '¡SÍ! HABÍA MÁS ' + mas + '.' }; });
  } };

  // la manzana: cuatro calles y cuatro esquinas
  function manzanaD(k, tap) { var g = function (t, x) { return tap ? '<g data-t="' + t + '" class="nat-tap">' + x + '</g>' : x; }, s = rc(0, 0, 400, 280, '#9E9E9E');
    s += g('MANZANA', rc(80, 60, 240, 160, '#C8E6C9', C.osc, 3) + (k >= 1 ? em(130, 100, '🏠', 32) + em(200, 100, '🏫', 34) + em(270, 100, '🏠', 32) + em(130, 180, '🏪', 30) + em(200, 180, '🏠', 32) + em(270, 180, '🏠', 32) : ''));
    if (k >= 2) [['CALLE', 200, 30], ['CALLE', 200, 252], ['CALLE', 40, 140], ['CALLE', 360, 140]].forEach(function (c, i) { s += g('CALLE', rc(c[1] - (i < 2 ? 60 : 22), c[2] - (i < 2 ? 14 : 50), i < 2 ? 120 : 44, i < 2 ? 28 : 100, 'rgba(255,255,255,.01)') + tx(c[1], c[2] + 5, 'CALLE ' + (i + 1), { a: 'middle', s: 12, w: 900, c: '#fff' })); });
    if (k >= 3) [[80, 60], [320, 60], [80, 220], [320, 220]].forEach(function (q, i) { s += g('ESQUINA', ci(q[0], q[1], 16, C.coral, C.osc) + tx(q[0], q[1] + 5, String(i + 1), { a: 'middle', s: 13, w: 900, c: '#fff' })); });
    return S(400, 280, s); }
  M.manzana = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [{ vis: manzanaD(0), txt: 'MIRAMOS DESDE ARRIBA UN PEDAZO DEL BARRIO: EL CUADRADO VERDE ES UNA <b>MANZANA</b>.' },
      { vis: manzanaD(1), txt: 'EN LA MANZANA HAY CASAS, NEGOCIOS Y, A VECES, UNA ESCUELA.' },
      { vis: manzanaD(2), txt: 'ALREDEDOR HAY <b>CUATRO CALLES</b>: UNA DE CADA LADO.' },
      { vis: manzanaD(3), txt: 'DONDE SE CRUZAN DOS CALLES HAY UNA <b>ESQUINA</b>. LA MANZANA TIENE <b>CUATRO ESQUINAS</b>.' }]; });
  } };
  M.manzana_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    tocar(el, api, function () { var q = ['ESQUINA', 'CALLE', 'MANZANA'][N.rot(3, u)]; return { cons: 'TOCÁ ' + (q === 'ESQUINA' ? 'UNA <b>ESQUINA</b>' : q === 'CALLE' ? 'UNA <b>CALLE</b>' : 'LA <b>MANZANA</b>') + '.', svg: manzanaD(3, true), ok: q, ayuda: 'MANZANA: EL CUADRADO CON CASAS. CALLE: LO GRIS DE ALREDEDOR. ESQUINA: DONDE SE CRUZAN DOS CALLES.', bien: '¡SÍ! ' + (q === 'MANZANA' ? 'ESA ES LA MANZANA.' : 'ESA ES UNA ' + q + '.') }; });
  } };

  // el croquis de la cuadra de la escuela: qué hay al lado
  var VEC = [['🥖', 'PANADERÍA'], ['🏠', 'CASA'], ['💊', 'FARMACIA'], ['🏪', 'KIOSCO'], ['🌳', 'PLAZA'], ['⛪', 'IGLESIA']];
  function croq(iz, de, k) { var s = rc(0, 0, 400, 200, '#fff') + rc(0, 150, 400, 40, '#9E9E9E') + tx(200, 175, 'CALLE', { a: 'middle', s: 12, w: 900, c: '#fff' }) + rc(10, 20, 380, 120, 'none', C.osc, 2);
    s += rc(150, 40, 100, 90, '#FFE082', C.osc, 3) + em(200, 75, '🏫', 34) + tx(200, 122, 'ESCUELA', { a: 'middle', s: 11, w: 900 });
    if (k >= 1) s += rc(30, 50, 100, 80, '#E0F2F1', C.osc, 2) + em(80, 80, iz[0], 30) + tx(80, 122, iz[1], { a: 'middle', s: 10, w: 900 });
    if (k >= 2) s += rc(270, 50, 100, 80, '#E0F2F1', C.osc, 2) + em(320, 80, de[0], 30) + tx(320, 122, de[1], { a: 'middle', s: 10, w: 900 });
    return S(400, 200, s); }
  M.croquis = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Croquis', [[0, 'PANADERÍA Y CASA'], [1, 'FARMACIA Y KIOSCO'], [2, 'PLAZA E IGLESIA']], 0), function (o) { var i = +(o.c || 0) * 2, iz = VEC[i], de = VEC[i + 1];
      return [{ vis: croq(iz, de, 0), txt: 'UN <b>CROQUIS</b> ES UN DIBUJO SENCILLO DE UN LUGAR VISTO DESDE ARRIBA. EMPEZAMOS POR LA ESCUELA.' },
        { vis: croq(iz, de, 1), txt: 'MIRAMOS QUÉ HAY <b>AL LADO</b>: DE UN LADO HAY ' + iz[1] + ' ' + iz[0] + '.' },
        { vis: croq(iz, de, 2), txt: 'DEL OTRO LADO HAY ' + de[1] + ' ' + de[0] + '.' },
        { vis: croq(iz, de, 2) + card('✏️ SIN DETALLES: SOLO LO NECESARIO PARA UBICARNOS'), txt: 'EL CROQUIS NO NECESITA SER LINDO: TIENE QUE MOSTRAR BIEN DÓNDE ESTÁ CADA COSA.' }]; });
  } };
  M.croquis_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var pr = mezclar(VEC.slice()).slice(0, 2), lado = N.rot(2, u), q = pr[lado]; return { cons: 'MIRÁ EL CROQUIS. ¿QUÉ HAY AL LADO DE LA ESCUELA, A LA ' + (lado ? 'DERECHA' : 'IZQUIERDA') + '?', html: croq(pr[0], pr[1], 2), ops: mezclar(VEC.map(function (x) { return x[1]; })).filter(function (x) { return x !== q[1]; }).slice(0, 2).concat([q[1]]).sort(), ok: q[1], ayuda: 'BUSCÁ LA ESCUELA Y MIRÁ EL DIBUJO QUE ESTÁ PEGADO, DE ESE LADO.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };

  // la plaza: un espacio público
  var PLZ = [['HAMACAS', 'NOS HAMACAMOS', 90, 70, '🛝'], ['TOBOGÁN', 'NOS TIRAMOS', 200, 70, '🛝'], ['CANCHITA', 'JUGAMOS A LA PELOTA', 310, 80, '⚽'], ['BANCOS', 'NOS SENTAMOS A CHARLAR', 90, 170, '🪑'], ['ARENERO', 'HACEMOS CASTILLOS DE ARENA', 210, 170, '🏖️'], ['BEBEDERO', 'TOMAMOS AGUA', 320, 175, '🚰']];
  function plazaD(k, tap) { var s = rc(0, 0, 400, 230, '#A5D6A7') + rc(0, 115, 400, 14, '#D7CCC8') + rc(185, 0, 14, 230, '#D7CCC8');
    PLZ.forEach(function (q, i) { if (!tap && k != null && i > k) return; var g = rc(q[2] - 48, q[3] - 34, 96, 74, k === i ? '#FFE082' : '#F1F8E9', C.osc, 2) + (q[0] === 'HAMACAS' ? '<path d="M' + (q[2] - 30) + ',' + (q[3] + 22) + ' L' + (q[2] - 22) + ',' + (q[3] - 26) + ' L' + (q[2] + 22) + ',' + (q[3] - 26) + ' L' + (q[2] + 30) + ',' + (q[3] + 22) + '" stroke="#6D4C41" stroke-width="4" fill="none"/>' + ln(q[2] - 10, q[3] - 26, q[2] - 10, q[3] + 6, C.osc, 1.5) + ln(q[2] + 10, q[3] - 26, q[2] + 10, q[3] + 6, C.osc, 1.5) + rc(q[2] - 14, q[3] + 6, 28, 6, C.coral) : em(q[2], q[3] - 4, q[4], 28)) + tx(q[2], q[3] + 32, q[0], { a: 'middle', s: 10, w: 900 }); s += tap ? '<g data-t="' + q[0] + '" class="nat-tap">' + g + '</g>' : g; });
    return S(400, 230, s); }
  M.plaza_publica = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: plazaD(-1), txt: 'LA <b>PLAZA</b> ES UN <b>ESPACIO PÚBLICO</b>: ES DE TODOS Y CUALQUIERA PUEDE USARLA.' }];
      PLZ.forEach(function (q, k) { P.push({ vis: plazaD(k), txt: 'EN ' + (/^(HAMACAS|BANCOS)$/.test(q[0]) ? 'LAS ' : /^(CANCHITA)$/.test(q[0]) ? 'LA ' : 'EL ') + '<b>' + q[0] + '</b> ' + q[1] + '.' }); });
      P.push({ vis: plazaD(null, false) + card('⚠️ EN LA CALLE PASAN AUTOS: A LA PELOTA JUGAMOS EN LA PLAZA'), txt: 'COMO ES DE TODOS, LA CUIDAMOS. Y PARA JUGAR VAMOS A LA PLAZA, NO A LA CALLE.' });
      return P; });
  } };
  M.plaza_publica_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    tocar(el, api, function () { var q = PLZ[N.rot(PLZ.length, u)]; return { cons: '¿DÓNDE ' + q[1] + '? TOCALO EN LA PLAZA.', svg: plazaD(null, true), ok: q[0], ayuda: 'LEÉ LOS NOMBRES Y PENSÁ PARA QUÉ SIRVE CADA LUGAR.', bien: '¡SÍ! EN ' + q[0] + '.' }; });
  } };

  // otros lugares para encontrarnos
  var ENC = [['PLAZA', '🌳', 'JUGAMOS AL AIRE LIBRE Y NOS ENCONTRAMOS CON AMIGOS', ['HAMACARSE', 'JUGAR A LA MANCHA']], ['CLUB', '🏀', 'HACEMOS DEPORTES Y JUGAMOS EN EQUIPO', ['JUGAR AL BÁSQUET', 'IR A NATACIÓN']], ['BIBLIOTECA', '📚', 'LEEMOS Y ESCUCHAMOS CUENTOS', ['PEDIR UN LIBRO', 'ESCUCHAR UN CUENTO']], ['CENTRO CULTURAL', '🎭', 'VEMOS OBRAS DE TEATRO, BAILAMOS Y PINTAMOS', ['IR A UN TALLER DE PINTURA', 'VER UNA OBRA DE TÍTERES']]];
  M.lugares_encuentro = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🧒👧🧑</div>', txt: 'EN EL BARRIO HAY LUGARES DONDE LOS VECINOS <b>NOS ENCONTRAMOS</b>.' }];
      ENC.forEach(function (q, k) { P.push({ vis: fila(ENC.slice(0, k + 1).map(function (x, j) { return ficha(x[1], x[0], j === k ? 'on' : ''); }).join('')) + card(q[1] + ' ' + q[2]), txt: 'EN ' + (q[0] === 'CLUB' || q[0] === 'CENTRO CULTURAL' ? 'EL ' : 'LA ') + '<b>' + q[0] + '</b> ' + q[2] + '.' }); });
      return P; });
  } };
  M.lugares_encuentro_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, L = []; ENC.forEach(function (q) { q[3].forEach(function (a) { L.push([a, q]); }); });
    elegir(el, api, function () { var a = L[N.rot(L.length, u)]; return { cons: 'QUERÉS ' + a[0] + '. ¿A QUÉ LUGAR DEL BARRIO VAS?', ops: ENC.map(function (q) { return q[1] + ' ' + q[0]; }), ok: a[1][1] + ' ' + a[1][0], ayuda: 'PENSÁ QUÉ SE HACE EN CADA LUGAR.', bien: '¡SÍ! ' + a[1][0] + ': ' + a[1][2] + '.' }; });
  } };

  // el monumento: estatua, pedestal y placa
  function monuD(k, tap) { var g = function (t, x) { return tap ? '<g data-t="' + t + '" class="nat-tap">' + x + '</g>' : x; }, s = rc(0, 0, 400, 260, '#E3F2FD') + rc(0, 230, 400, 30, '#A5D6A7');
    if (k >= 1) s += g('PEDESTAL', rc(140, 150, 120, 80, '#BDBDBD', C.osc, 3) + rc(130, 222, 140, 10, '#9E9E9E', C.osc, 2));
    if (k >= 2) s += g('ESTATUA', '<circle cx="200" cy="62" r="16" fill="#8D6E63" stroke="' + C.osc + '" stroke-width="2"/><path d="M178,150 L182,84 Q200,74 218,84 L222,150 Z" fill="#8D6E63" stroke="' + C.osc + '" stroke-width="2"/><path d="M218,92 L246,70" stroke="#8D6E63" stroke-width="10" stroke-linecap="round"/>');
    if (k >= 3) s += g('PLACA', rc(165, 170, 70, 40, '#FFD54F', C.osc, 2) + tx(200, 186, 'PLACA', { a: 'middle', s: 9, w: 900 }) + ln(175, 196, 225, 196, C.osc, 1) + ln(175, 203, 215, 203, C.osc, 1));
    if (k >= 4) s += em(320, 200, '🧒', 40) + em(80, 200, '💐', 32);
    return S(400, 260, s); }
  M.monumento = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [{ vis: monuD(0), txt: 'EN MUCHAS PLAZAS HAY UN <b>MONUMENTO</b>: UNA OBRA QUE NOS HACE RECORDAR A UNA PERSONA O A ALGO QUE PASÓ.' },
      { vis: monuD(1), txt: 'ABAJO ESTÁ EL <b>PEDESTAL</b>: LA BASE ALTA QUE SOSTIENE TODO.' },
      { vis: monuD(2), txt: 'ARRIBA, LA <b>ESTATUA</b> DE LA PERSONA QUE RECORDAMOS.' },
      { vis: monuD(3), txt: 'EN EL PEDESTAL HAY UNA <b>PLACA</b> QUE CUENTA QUIÉN ES.' },
      { vis: monuD(4), txt: 'EL MONUMENTO ES DE TODOS: LO <b>CUIDAMOS</b>, NO LO RAYAMOS Y LO VISITAMOS EN LOS ACTOS.' }]; });
  } };
  M.monumento_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    tocar(el, api, function () { var q = ['ESTATUA', 'PEDESTAL', 'PLACA'][N.rot(3, u)]; return { cons: 'TOCÁ EN EL MONUMENTO: <b>' + q + '</b>.', svg: monuD(3, true), ok: q, ayuda: 'ESTATUA: LA FIGURA DE ARRIBA. PEDESTAL: LA BASE. PLACA: EL CARTELITO CON LETRAS.', bien: '¡SÍ! ESA ES LA ' + (q === 'PEDESTAL' ? 'BASE: EL PEDESTAL.' : q + '.') }; });
  } };

  // la placa: qué nos cuenta
  var PLACAS = [['MANUEL BELGRANO', 'CREÓ LA BANDERA ARGENTINA', '1812', 'LOS VECINOS DEL BARRIO'], ['JOSÉ DE SAN MARTÍN', 'LUCHÓ POR LA LIBERTAD DE AMÉRICA', '1817', 'LA ESCUELA N.º 5'], ['DOMINGO F. SARMIENTO', 'CREÓ MUCHAS ESCUELAS', '1868', 'LOS MAESTROS DEL PUEBLO'], ['JUANA AZURDUY', 'LUCHÓ POR LA LIBERTAD', '1816', 'EL CLUB DEL BARRIO']];
  function placaD(q, k) { return '<div class="md-placa"><b>' + q[0] + '</b>' + (k >= 1 ? '<span>' + q[1] + '</span>' : '') + (k >= 2 ? '<span>AÑO ' + q[2] + '</span>' : '') + (k >= 3 ? '<small>HOMENAJE DE ' + q[3] + '</small>' : '') + '</div>'; }
  M.placa = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('q', 'Placa de', PLACAS.map(function (q, i) { return [i, q[0]]; }), 0), function (o) { var q = PLACAS[+(o.q || 0)] || PLACAS[0];
      return [{ vis: placaD(q, 0), txt: 'UNA <b>PLACA</b> ES UN CARTEL DE METAL O DE PIEDRA. PRIMERO DICE <b>QUIÉN</b>: ' + q[0] + '.' },
        { vis: placaD(q, 1), txt: 'DESPUÉS CUENTA <b>QUÉ HIZO</b>: ' + q[1] + '.' },
        { vis: placaD(q, 2), txt: 'TAMBIÉN DICE <b>CUÁNDO</b>: EN EL AÑO ' + q[2] + ', HACE MUCHÍSIMO TIEMPO.' },
        { vis: placaD(q, 3), txt: 'ABAJO DICE QUIÉN PUSO LA PLACA: ' + q[3] + '. LEYENDO PLACAS CONOCEMOS LA HISTORIA DEL BARRIO.' }]; });
  } };
  M.placa_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = pick(PLACAS), k = N.rot(3, u), pr = [['¿A QUIÉN RECUERDA LA PLACA?', 0], ['¿QUÉ HIZO ESA PERSONA?', 1], ['¿EN QUÉ AÑO PASÓ?', 2]][k], otros = mezclar(PLACAS.filter(function (x) { return x !== q && x[pr[1]] !== q[pr[1]]; })).slice(0, 2).map(function (x) { return x[pr[1]]; });
      return { cons: 'LEÉ LA PLACA. ' + pr[0], html: placaD(q, 3), ops: mezclar([q[pr[1]]].concat(otros)), ok: q[pr[1]], ayuda: 'ARRIBA ESTÁ EL NOMBRE, DESPUÉS QUÉ HIZO Y DESPUÉS EL AÑO.', bien: '¡SÍ! LA PLACA LO DICE.' }; });
  } };

  // ============ INSTITUCIONES QUE CUIDAN A LAS PERSONAS (Sociales 1, misión 4): centro de salud, quién nos atiende, biblioteca, club, objetos de cada institución, respeto y cooperar ============
  var MOTS = [['VACUNARNOS', '💉', 'NOS PONEN UNA VACUNA QUE NOS PROTEGE DE ALGUNAS ENFERMEDADES'], ['HACERNOS UN CONTROL', '📏', 'NOS PESAN, NOS MIDEN Y VEN QUE ESTEMOS CRECIENDO BIEN'], ['CURARNOS', '🤒', 'CUANDO ESTAMOS ENFERMOS O NOS LASTIMAMOS, NOS REVISAN Y NOS CURAN']];
  function salitaD(k) { var s = rc(0, 0, 380, 200, '#E3F2FD') + rc(0, 170, 380, 30, '#BDBDBD') + rc(90, 50, 200, 120, '#fff', C.osc, 3) + rc(90, 30, 200, 26, '#E53935', C.osc, 3) + tx(190, 49, 'CENTRO DE SALUD', { a: 'middle', s: 13, w: 900, c: '#fff' }) + rc(170, 115, 40, 55, '#90CAF9', C.osc, 2) + '<path d="M180,80 h20 M190,70 v20" stroke="#E53935" stroke-width="6"/>';
    if (k != null && k >= 0) s += em(60, 140, '👩', 40) + em(320, 120, MOTS[k][1], 40);
    return S(380, 200, s); }
  M.centro_salud = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('m', 'Vamos para', MOTS.map(function (m, i) { return [i, m[0]]; }), 0), function (o) { var k = +(o.m || 0), m = MOTS[k] || MOTS[0];
      return [{ vis: salitaD(-1), txt: 'EL <b>CENTRO DE SALUD</b> Y EL <b>HOSPITAL</b> SON INSTITUCIONES QUE CUIDAN NUESTRA SALUD.' },
        { vis: salitaD(k), txt: 'HOY VAMOS PARA <b>' + m[0] + '</b>.' },
        { vis: salitaD(k) + card(m[1] + ' ' + m[2]), txt: m[2] + '.' },
        { vis: fila(MOTS.map(function (x, j) { return ficha(x[1], x[0], j === k ? 'on' : ''); }).join('')), txt: 'VAMOS AL CENTRO DE SALUD AUNQUE NO ESTEMOS ENFERMOS: TAMBIÉN PARA VACUNARNOS Y HACERNOS CONTROLES.' }]; });
  } };
  var CASOSM = [['TE TOCA LA VACUNA DE PRIMER GRADO', 0], ['VAS A VER SI CRECISTE BIEN', 1], ['TENÉS FIEBRE Y TOS', 2], ['TE CAÍSTE Y TE LASTIMASTE LA RODILLA', 2], ['TE VAN A PESAR Y MEDIR', 1]];
  M.centro_salud_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var c = CASOSM[N.rot(CASOSM.length, u)]; return { cons: c[0] + '. ¿PARA QUÉ VAS AL CENTRO DE SALUD?', html: '<div class="md-emo">🏥</div>', ops: MOTS.map(function (m) { return m[1] + ' ' + m[0]; }), ok: MOTS[c[1]][1] + ' ' + MOTS[c[1]][0], ayuda: 'VACUNA, CONTROL O CURARTE: ¿CUÁL DE LOS TRES ES?', bien: '¡SÍ! PARA ' + MOTS[c[1]][0] + '.' }; });
  } };

  // quiénes nos atienden
  var SALT = [['LA MÉDICA', '👩‍⚕️', 'NOS REVISA, ESCUCHA EL PECHO Y DICE QUÉ REMEDIO TOMAR', '🩺', ['TENÉS FIEBRE Y TOS', 'TE DUELE LA PANZA']], ['EL ENFERMERO', '👨‍⚕️', 'NOS PONE LAS VACUNAS Y NOS CURA LAS HERIDAS', '💉', ['TE TOCA UNA VACUNA', 'TE TIENEN QUE CURAR UNA HERIDA']], ['LA DENTISTA', '🦷', 'CUIDA LOS DIENTES Y ARREGLA LAS MUELAS', '🪥', ['TE DUELE UNA MUELA', 'TENÉS UN DIENTE PICADO']]];
  M.salud_trab = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('t', 'Trabaja', SALT.map(function (t, i) { return [i, t[0].replace(/^(LA|EL) /, '')]; }), 0), function (o) { var t = SALT[+(o.t || 0)] || SALT[0];
      return [{ vis: '<div class="md-emo">' + t[1] + '</div><p class="md-big">' + t[0] + '</p>', txt: 'EN EL CENTRO DE SALUD TRABAJA ' + t[0] + '.' },
        { vis: '<div class="md-emo">' + t[1] + ' ' + t[3] + '</div>' + card(t[2]), txt: '¿QUÉ HACE? ' + t[2] + '.' },
        { vis: '<div class="md-emo">' + t[1] + '</div>' + card('🙋 ' + t[4].join(' · ')), txt: 'VAMOS A VERL' + (t[0].indexOf('LA') === 0 ? 'A' : 'O') + ' SI ' + t[4][0] + '.' },
        { vis: fila(SALT.map(function (x) { return ficha(x[1], x[0].replace(/^(LA|EL) /, ''), x === t ? 'on' : ''); }).join('')), txt: 'CADA UNO NOS CUIDA DE UNA MANERA DISTINTA. TODOS TRABAJAN PARA QUE ESTEMOS SANOS.' }]; });
  } };
  M.salud_trab_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, L = []; SALT.forEach(function (t) { t[4].forEach(function (c) { L.push([c, t]); }); });
    elegir(el, api, function () { var c = L[N.rot(L.length, u)]; return { cons: c[0].replace(/^TE /, 'A SOFI LE ').replace(/^TENÉS /, 'SOFI TIENE ').replace('LE TOCA', 'LE TOCA') + '. ¿QUIÉN LA AYUDA?', html: '<div class="md-emo">👧</div>', ops: SALT.map(function (t) { return t[1] + ' ' + t[0]; }), ok: c[1][1] + ' ' + c[1][0], ayuda: 'PENSÁ QUÉ HACE CADA UNO: REVISAR, VACUNAR O CUIDAR LOS DIENTES.', bien: '¡SÍ! ' + c[1][0] + '.' }; });
  } };

  // la biblioteca: el préstamo de un libro
  var PREST = [['📚', 'ELIJO UN LIBRO DE LOS ESTANTES'], ['📝', 'LA BIBLIOTECARIA ANOTA MI NOMBRE Y EL LIBRO'], ['🏠', 'ME LO LLEVO A CASA Y LO LEO'], ['🤲', 'LO CUIDO: NO LO RAYO NI LO MOJO'], ['🔙', 'LO DEVUELVO EL DÍA QUE QUEDAMOS'], ['👧', 'AHORA OTRO CHICO LO PUEDE LEER']];
  M.biblioteca_presta = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🏛️📚</div>', txt: 'LA <b>BIBLIOTECA</b> GUARDA MUCHOS LIBROS Y LOS <b>PRESTA</b>. ASÍ FUNCIONA UN PRÉSTAMO:' }];
      PREST.forEach(function (q, k) { P.push({ vis: fila(PREST.slice(0, k + 1).map(function (x, j) { return ficha(x[0], String(j + 1), j === k ? 'on' : ''); }).join('')) + card(q[0] + ' ' + q[1]), txt: (k + 1) + '. ' + q[1] + '.' }); });
      return P; });
  } };
  M.biblioteca_presta_x = { tipo: 'ejercicio', render: function (el, p, api) {
    ordenar(el, api, function () { var i = Math.floor(Math.random() * 3); return { cons: 'ORDENÁ CÓMO SE PIDE UN LIBRO PRESTADO: TOCÁ LOS PASOS EN ORDEN.', html: '<div class="md-emo">📚</div>', items: PREST.slice(i, i + 4).map(function (x) { return x[0] + ' ' + x[1]; }), bien: '¡MUY BIEN! ASÍ LOS LIBROS SON DE TODOS.' }; });
  } };

  // el club del barrio
  var CLUBA = [['NATACIÓN', '🏊', 'EN LA PILETA'], ['FÚTBOL', '⚽', 'EN LA CANCHA'], ['BÁSQUET', '🏀', 'EN EL GIMNASIO'], ['PATÍN', '⛸️', 'EN LA PISTA'], ['GIMNASIA', '🤸', 'EN EL SALÓN']];
  var BIBC = [['LEER UN CUENTO', 0], ['PEDIR UN LIBRO PRESTADO', 0], ['ESCUCHAR UNA LECTURA EN VOZ ALTA', 0], ['BUSCAR UN LIBRO DE ANIMALES', 0], ['NADAR EN LA PILETA', 1], ['JUGAR UN PARTIDO DE FÚTBOL', 1], ['IR A PATÍN', 1], ['ENTRENAR CON EL EQUIPO', 1]];
  M.club_barrio = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Deporte', CLUBA.map(function (a, i) { return [i, a[0]]; }), 0), function (o) { var a = CLUBA[+(o.a || 0)] || CLUBA[0];
      return [{ vis: '<div class="md-emo">🏟️</div><p class="md-big">EL CLUB DEL BARRIO</p>', txt: 'EL <b>CLUB</b> ES UNA INSTITUCIÓN DEL BARRIO DONDE HACEMOS DEPORTE.' },
        { vis: '<div class="md-emo">' + a[1] + '</div>' + card(a[0] + ' · ' + a[2]), txt: 'EN EL CLUB HACEMOS <b>' + a[0] + '</b> ' + a[2] + '.' },
        { vis: '<div class="md-emo">' + a[1] + '🧒👧🧑</div>' + card('🤝 NOS ENCONTRAMOS Y HACEMOS AMIGOS'), txt: 'ADEMÁS, EN EL CLUB NOS <b>ENCONTRAMOS</b> CON OTROS CHICOS Y VECINOS.' },
        { vis: fila(CLUBA.map(function (x) { return ficha(x[1], x[0], x === a ? 'on' : ''); }).join('')), txt: 'HAY MUCHOS DEPORTES PARA ELEGIR. EN EL CLUB TAMBIÉN HAY PROFES QUE NOS ENSEÑAN.' }]; });
  } };
  M.club_barrio_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(BIBC.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(BIBC.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿LO HACEMOS EN LA BIBLIOTECA O EN EL CLUB?', cajas: ['📚 BIBLIOTECA', '🏟️ CLUB'], items: mezclar(it).map(function (x, i) { return { v: 'b' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // cada institución y sus objetos de trabajo
  var IOBJ = [['🏫 ESCUELA', 'ENSEÑAR', ['🧑‍🏫 PIZARRÓN', '✏️ LÁPICES', '📒 CUADERNOS']], ['🏥 HOSPITAL', 'CURAR', ['🩺 ESTETOSCOPIO', '💉 JERINGA', '🩹 CURITAS']], ['🚒 BOMBEROS', 'APAGAR INCENDIOS', ['🧯 MATAFUEGO', '🪖 CASCO', '🚿 MANGUERA']], ['📚 BIBLIOTECA', 'PRESTAR LIBROS', ['📖 LIBROS', '🗂️ FICHAS DE PRÉSTAMO', '🪜 ESTANTES']]];
  M.inst_trabajo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('i', 'Institución', IOBJ.map(function (q, i) { return [i, q[0].replace(/^\S+ /, '')]; }), 2), function (o) { var q = IOBJ[+(o.i || 0)] || IOBJ[2];
      return [{ vis: '<div class="md-emo">' + q[0].split(' ')[0] + '</div><p class="md-big">' + q[0].replace(/^\S+ /, '') + '</p>', txt: 'CADA INSTITUCIÓN TIENE SU <b>TRABAJO</b>. MIRAMOS ' + (q[0].indexOf('BOMBEROS') > 0 ? 'EL CUARTEL DE BOMBEROS' : (q[0].indexOf('HOSPITAL') > 0 ? 'EL ' : 'LA ') + q[0].replace(/^\S+ /, '')) + '.' },
        { vis: '<div class="md-emo">' + q[0].split(' ')[0] + '</div>' + card('🛠️ SU TRABAJO: ' + q[1]), txt: 'SU TRABAJO ES <b>' + q[1] + '</b>.' },
        { vis: fila(q[2].map(function (x) { var e = x.split(' '); return ficha(e[0], e.slice(1).join(' ')); }).join('')), txt: 'PARA HACERLO USAN OBJETOS: ' + q[2].map(function (x) { return x.replace(/^\S+ /, ''); }).join(', ') + '.' },
        { vis: fila(IOBJ.map(function (x) { return ficha(x[0].split(' ')[0], x[1], x === q ? 'on' : ''); }).join('')), txt: 'ENSEÑAR, CURAR, APAGAR INCENDIOS, PRESTAR LIBROS: CADA UNA AYUDA A TODOS DE UNA FORMA DISTINTA.' }]; });
  } };
  M.inst_trabajo_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var ts = mezclar(IOBJ.slice()).slice(0, 2), it = []; ts.forEach(function (t, c) { t[2].forEach(function (x) { it.push([x, c]); }); });
      return { tit: '¿EN QUÉ INSTITUCIÓN SE USA?', cajas: ts.map(function (t) { return t[0]; }), items: mezclar(it).map(function (x, i) { return { v: 'o' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // respeto
  var RESP = [['ESCUCHA CUANDO OTRO HABLA', 0], ['ESPERA SU TURNO PARA JUGAR', 0], ['DICE «POR FAVOR» Y «GRACIAS»', 0], ['ACEPTA QUE SU AMIGA PIENSE DISTINTO', 0], ['SE BURLA DE UN COMPAÑERO', 1], ['INTERRUMPE A LA MAESTRA TODO EL TIEMPO', 1], ['EMPUJA PARA PASAR PRIMERO EN LA FILA', 1], ['SE RÍE CUANDO ALGUIEN SE EQUIVOCA', 1]];
  var RCASO = [['SOFI Y TOMI QUIEREN JUGAR CON LA MISMA PELOTA', 'TOMI SE LA SACA DE LAS MANOS', 'TOMI ESPERA SU TURNO'], ['ANA CUENTA QUE LE GUSTA OTRO EQUIPO DE FÚTBOL', 'LUCAS SE BURLA DE ELLA', 'LUCAS LA ESCUCHA AUNQUE PIENSE DISTINTO'], ['EMA LEE EN VOZ ALTA Y SE EQUIVOCA', 'JUAN SE RÍE DE ELLA', 'JUAN ESPERA Y LA AYUDA']];
  M.respeto = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Situación', [[0, 'LA PELOTA'], [1, 'EL EQUIPO'], [2, 'LA LECTURA']], 0), function (o) { var c = RCASO[+(o.c || 0)] || RCASO[0];
      return [{ vis: '<div class="md-emo">🧒👧</div>' + card(c[0]), txt: 'PASA ALGO: ' + c[0] + '.' },
        { vis: '<div class="md-emo">😢</div>' + card('❌ ' + c[1], 'mal'), txt: 'SI ' + c[1] + ', EL OTRO SE SIENTE MAL: ESO <b>NO ES RESPETAR</b>.' },
        { vis: '<div class="md-emo">😊</div>' + card('✅ ' + c[2]), txt: 'EN CAMBIO, SI ' + c[2] + ', LO TRATA BIEN: ESO ES <b>RESPETAR</b>.' },
        { vis: card('💚 RESPETAR ES TRATAR BIEN A LOS DEMÁS, AUNQUE PIENSEN DISTINTO'), txt: 'RESPETAMOS CUANDO ESCUCHAMOS, ESPERAMOS EL TURNO Y NO NOS BURLAMOS.' }]; });
  } };
  M.respeto_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(RESP.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(RESP.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿RESPETA O NO RESPETA?', cajas: ['✅ RESPETA', '❌ NO RESPETA'], items: mezclar(it).map(function (x, i) { return { v: 'r' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // cooperar: entre todos sale mejor y más rápido
  var COOP = [['ORDENAR EL AULA', '🧹', 'LOS LIBROS, LOS LÁPICES Y LAS SILLAS'], ['ARMAR UN MURAL', '🎨', 'EL FONDO, LOS DIBUJOS Y LAS LETRAS'], ['PREPARAR LA MERIENDA', '🥪', 'LOS VASOS, EL PAN Y LAS SERVILLETAS']];
  function relojes(n, tot) { return '<div class="md-emo">' + new Array(n + 1).join('🧒') + '</div>' + card('⏱️ ' + Math.round(tot / n) + ' MINUTOS'); }
  M.cooperar = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Tarea', COOP.map(function (c, i) { return [i, c[0]]; }), 0), function (o) { var c = COOP[+(o.c || 0)] || COOP[0];
      return [{ vis: '<div class="md-emo">' + c[1] + '</div><p class="md-big">' + c[0] + '</p>', txt: 'HAY QUE ' + c[0] + ': ' + c[2] + '.' },
        { vis: relojes(1, 30), txt: 'SI LO HACE UNA SOLA PERSONA, TARDA MUCHO Y TERMINA CANSADA.' },
        { vis: relojes(3, 30), txt: 'SI NOS AYUDAMOS ENTRE TRES, CADA UNO HACE UNA PARTE Y TERMINAMOS MÁS RÁPIDO.' },
        { vis: relojes(3, 30) + card('🤝 COOPERAR: AYUDARNOS ENTRE TODOS PARA LOGRAR ALGO'), txt: 'ESO ES <b>COOPERAR</b>: CUANDO COOPERAMOS, LAS COSAS SALEN MEJOR Y MÁS RÁPIDO.' }]; });
  } };
  var COOPX = [['SOFI LE PRESTA SU LÁPIZ A UN COMPAÑERO', 1], ['TOMI AYUDA A LEVANTAR LAS SILLAS', 1], ['ENTRE TODOS JUNTAN LOS PAPELES DEL PATIO', 1], ['ANA NO QUIERE AYUDAR A ARMAR EL MURAL', 0], ['LUCAS SE QUEDA CON TODOS LOS COLORES', 0], ['JUAN DEJA QUE LOS DEMÁS ORDENEN SOLOS', 0]];
  M.cooperar_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var c = COOPX[N.rot(COOPX.length, u)]; return { cons: c[0] + '. ¿COOPERA?', html: '<div class="md-emo">🤝</div>', ops: ['SÍ, COOPERA', 'NO COOPERA'], ok: c[1] ? 'SÍ, COOPERA' : 'NO COOPERA', ayuda: 'COOPERAR ES AYUDAR A LOS DEMÁS PARA LOGRAR ALGO JUNTOS.', bien: c[1] ? '¡SÍ! AYUDA A LOS DEMÁS.' : '¡SÍ! NO ESTÁ AYUDANDO.' }; });
  } };

  // ============ EL CAMPO Y LA CIUDAD (Sociales 1, misión 5): paisaje del campo, vivir en el campo, paisaje de la ciudad, contar autos, comparar (los dos), pueblo y pueblo que crece ============
  var PCAMPO = [['SEMBRADOS', '🌾', 'CAMPOS SEMBRADOS DE TRIGO Y MAÍZ'], ['VACAS', '🐄', 'VACAS QUE COMEN PASTO'], ['TRACTOR', '🚜', 'UN TRACTOR QUE TRABAJA LA TIERRA'], ['CASA', '🏡', 'UNA CASA LEJOS DE LAS DEMÁS'], ['MOLINO', '💨', 'UN MOLINO QUE SACA AGUA DEL SUELO']];
  function campoD(k, tap) { var g = function (t, x) { return tap ? '<g data-t="' + t + '" class="nat-tap">' + x + '</g>' : x; }, s = rc(0, 0, 400, 230, '#E3F2FD') + '<path d="M0,120 Q200,95 400,120 L400,230 L0,230 Z" fill="#AED581"/>' + em(350, 40, '☀️', 34);
    var on = function (i) { return tap || k == null || i <= k; };
    if (on(0)) s += g('SEMBRADOS', '<path d="M0,160 L170,135 L170,230 L0,230 Z" fill="#FFD54F" stroke="#F9A825"/>' + [0, 1, 2, 3].map(function (i) { return ln(10 + i * 40, 165 - i * 6, 10 + i * 40, 225, '#F9A825', 2); }).join('') + tx(80, 222, 'SEMBRADOS', { a: 'middle', s: 10, w: 900 }));
    if (on(1)) s += g('VACAS', em(240, 175, '🐄', 34) + em(290, 195, '🐄', 30) + tx(265, 222, 'VACAS', { a: 'middle', s: 10, w: 900 }));
    if (on(2)) s += g('TRACTOR', em(110, 128, '🚜', 32) + tx(110, 150, 'TRACTOR', { a: 'middle', s: 9, w: 900 }));
    if (on(3)) s += g('CASA', em(330, 112, '🏡', 38) + tx(330, 140, 'CASA', { a: 'middle', s: 10, w: 900 }));
    if (on(4)) s += g('MOLINO', ln(225, 70, 215, 118, C.osc, 3) + ln(225, 70, 235, 118, C.osc, 3) + '<path d="M225,70 l-18,-14 M225,70 l18,-14 M225,70 l-18,14 M225,70 l18,14" stroke="' + C.coral + '" stroke-width="4"/>' + tx(225, 132, 'MOLINO', { a: 'middle', s: 9, w: 900 }));
    return S(400, 230, s); }
  M.paisaje_campo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: campoD(-1), txt: 'UN <b>PAISAJE</b> ES TODO LO QUE VEMOS EN UN LUGAR. MIRAMOS UN PAISAJE DEL <b>CAMPO</b>: HAY MUCHO ESPACIO.' }];
      PCAMPO.forEach(function (q, k) { P.push({ vis: campoD(k), txt: q[1] + ' VEMOS ' + q[2] + '.' }); });
      return P; });
  } };
  M.paisaje_campo_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    tocar(el, api, function () { var q = PCAMPO[N.rot(PCAMPO.length, u)]; return { cons: 'TOCÁ EN EL PAISAJE: <b>' + q[0] + '</b>.', svg: campoD(null, true), ok: q[0], ayuda: 'LEÉ LOS NOMBRES QUE ESTÁN DEBAJO DE CADA DIBUJO.', bien: '¡SÍ! ' + q[2] + '.' }; });
  } };

  // un día en el campo
  var DCAMPO = [['🐓', 'JUAN SE LEVANTA TEMPRANO Y AYUDA A DAR DE COMER A LAS GALLINAS'], ['🐴', 'VA A LA ESCUELA A CABALLO O EN UNA CAMIONETA, PORQUE QUEDA LEJOS'], ['🏫', 'EN LA ESCUELA RURAL HAY POCOS CHICOS'], ['🤫', 'A LA TARDE HAY MUCHO SILENCIO: SE ESCUCHAN LOS PÁJAROS'], ['🌌', 'DE NOCHE SE VEN MUCHAS ESTRELLAS EN EL CIELO']];
  M.vivir_campo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">👦🏡</div>' + card('🏡 · · · · · · · 🏡  LAS CASAS ESTÁN LEJOS UNAS DE OTRAS'), txt: 'JUAN VIVE EN EL CAMPO. SU CASA ESTÁ <b>LEJOS</b> DE LA DE SUS VECINOS.' }];
      DCAMPO.forEach(function (q, k) { P.push({ vis: fila(DCAMPO.slice(0, k + 1).map(function (x, j) { return ficha(x[0], String(j + 1), j === k ? 'on' : ''); }).join('')) + card(q[0] + ' ' + q[1]), txt: q[1] + '.' }); });
      return P; });
  } };
  var VCX = [['¿CÓMO ESTÁN LAS CASAS EN EL CAMPO?', 'LEJOS UNAS DE OTRAS', ['PEGADAS UNAS A OTRAS', 'UNA ARRIBA DE OTRA']], ['¿CÓMO VA JUAN A LA ESCUELA RURAL?', 'A CABALLO O EN CAMIONETA', ['EN SUBTE', 'CAMINANDO UNA CUADRA']], ['¿QUÉ SE ESCUCHA A LA TARDE EN EL CAMPO?', 'LOS PÁJAROS Y EL VIENTO', ['MUCHAS BOCINAS', 'EL SUBTE Y LOS COLECTIVOS']], ['¿QUÉ HACE JUAN A LA MAÑANA ANTES DE IR A LA ESCUELA?', 'DA DE COMER A LAS GALLINAS', ['TOMA EL SUBTE', 'ESPERA EL SEMÁFORO']]];
  M.vivir_campo_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = VCX[N.rot(VCX.length, u)]; return { cons: q[0], html: '<div class="md-emo">👦🏡</div>', ops: mezclar([q[1]].concat(q[2])), ok: q[1], ayuda: 'PENSÁ CÓMO ES LA VIDA EN EL CAMPO: MUCHO ESPACIO Y SILENCIO.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };

  // el paisaje de la ciudad
  var PCIU = [['EDIFICIOS', 'EDIFICIOS ALTOS, CON MUCHOS DEPARTAMENTOS'], ['CALLE', 'CALLES ASFALTADAS CON SENDAS PEATONALES'], ['SEMÁFORO', 'SEMÁFOROS QUE ORDENAN EL TRÁNSITO'], ['NEGOCIOS', 'NEGOCIOS, UNO AL LADO DEL OTRO'], ['COLECTIVO', 'AUTOS Y COLECTIVOS QUE PASAN TODO EL TIEMPO']];
  function ciudadD(k, tap) { var g = function (t, x) { return tap ? '<g data-t="' + t + '" class="nat-tap">' + x + '</g>' : x; }, on = function (i) { return tap || k == null || i <= k; }, s = rc(0, 0, 400, 230, '#E3F2FD');
    if (on(0)) { var e = ''; [[10, 30, 60, 130], [80, 10, 50, 150], [300, 25, 90, 135]].forEach(function (b) { e += rc(b[0], b[1], b[2], b[3], '#90A4AE', C.osc, 2); for (var y = b[1] + 10; y < b[1] + b[3] - 12; y += 18) for (var x = b[0] + 8; x < b[0] + b[2] - 10; x += 16) e += rc(x, y, 9, 10, '#FFF59D'); }); s += g('EDIFICIOS', e + tx(105, 172, 'EDIFICIOS', { a: 'middle', s: 9, w: 900 })); }
    if (on(1)) { var c = rc(0, 178, 400, 52, '#616161'); for (var i = 0; i < 6; i++) c += rc(150 + i * 14, 182, 8, 44, '#fff'); s += g('CALLE', c + tx(60, 210, 'CALLE', { a: 'middle', s: 10, w: 900, c: '#fff' })); }
    if (on(2)) s += g('SEMÁFORO', ln(260, 178, 260, 110, C.osc, 4) + rc(250, 82, 20, 44, '#263238', C.osc, 1) + ci(260, 92, 5, '#E53935') + ci(260, 104, 5, '#FDD835') + ci(260, 116, 5, '#43A047') + tx(260, 76, 'SEMÁFORO', { a: 'middle', s: 9, w: 900 }));
    if (on(3)) s += g('NEGOCIOS', rc(140, 120, 100, 58, '#FFCCBC', C.osc, 2) + em(165, 150, '🏪', 24) + em(215, 150, '🥖', 22) + tx(190, 115, 'NEGOCIOS', { a: 'middle', s: 9, w: 900 }));
    if (on(4)) s += g('COLECTIVO', em(330, 200, '🚌', 34) + em(60, 200, '🚗', 26) + em(110, 200, '🚕', 26));
    return S(400, 230, s); }
  M.paisaje_ciudad = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: ciudadD(-1), txt: 'AHORA MIRAMOS UN PAISAJE DE LA <b>CIUDAD</b>: HAY MUCHAS CONSTRUCCIONES Y MUCHA GENTE.' }];
      PCIU.forEach(function (q, k) { P.push({ vis: ciudadD(k), txt: 'VEMOS ' + q[1] + '.' }); });
      return P; });
  } };
  M.paisaje_ciudad_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    tocar(el, api, function () { var q = PCIU[N.rot(PCIU.length, u)]; return { cons: 'TOCÁ EN EL PAISAJE DE LA CIUDAD: <b>' + { EDIFICIOS: 'LOS EDIFICIOS', CALLE: 'LA CALLE', 'SEMÁFORO': 'EL SEMÁFORO', NEGOCIOS: 'LOS NEGOCIOS', COLECTIVO: 'EL COLECTIVO' }[q[0]] + '</b>.', svg: ciudadD(null, true), ok: q[0], ayuda: 'MIRÁ BIEN EL DIBUJO: ¿DÓNDE ESTÁ?', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };

  // contamos autos: ciudad y campo
  function marcas(n) { var s = ''; for (var i = 0; i < n; i++) s += '🚗'; return '<div class="md-autos">' + s + '</div>'; }
  M.contar_autos = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Esquina', [[0, 'CIUDAD: 12 · CAMPO: 2'], [1, 'CIUDAD: 15 · CAMPO: 1']], 0), function (o) { var ci2 = +(o.c || 0) ? 15 : 12, ca = +(o.c || 0) ? 1 : 2;
      return [{ vis: '<div class="md-emo">⏱️👀</div>', txt: 'SOFI MIRA UNA CALLE DURANTE CINCO MINUTOS Y <b>CUENTA</b> LOS AUTOS QUE PASAN.' },
        { vis: card('🌆 EN LA CIUDAD') + marcas(ci2), txt: 'EN LA CIUDAD PASARON <b>' + ci2 + '</b> AUTOS: ¡NO PARABAN DE PASAR!' },
        { vis: card('🌄 EN EL CAMPO') + marcas(ca), txt: 'EN EL CAMPO PASARON SOLO <b>' + ca + '</b>.' },
        { vis: card('🌆 ' + ci2 + ' · 🌄 ' + ca) + card('➜ EN LA CIUDAD HAY MÁS <b>MOVIMIENTO</b> Y MÁS RUIDO'), txt: ci2 + ' ES MUCHO MÁS QUE ' + ca + ': EN LA CIUDAD HAY MUCHO MÁS TRÁNSITO QUE EN EL CAMPO.' }]; });
  } };
  M.contar_autos_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(2, u), n = k ? 1 + Math.floor(Math.random() * 3) : 6 + Math.floor(Math.random() * 5), lugar = k ? 'EN EL CAMPO' : 'EN UNA ESQUINA DE LA CIUDAD';
      return { cons: lugar.charAt(0) + lugar.slice(1) + ', SOFI VIO PASAR ESTOS AUTOS. ¿CUÁNTOS PASARON?', html: marcas(n), ops: mezclar([n, n + 1, Math.max(1, n - 1) === n ? n + 2 : n - 1]).map(String), ok: String(n), ayuda: 'CONTÁ LOS AUTOS UNO POR UNO.', bien: '¡SÍ! PASARON ' + n + '.' + (k ? ' EN EL CAMPO HAY POCO TRÁNSITO.' : ' EN LA CIUDAD HAY MUCHO TRÁNSITO.') }; });
  } };

  // comparar: qué tiene cada uno y qué tienen los dos
  var C3 = [['🚜 TRACTOR', 0], ['🐄 VACAS', 0], ['🌾 SEMBRADOS', 0], ['🏢 EDIFICIOS', 2], ['🚦 SEMÁFOROS', 2], ['🚇 SUBTE', 2], ['🏫 ESCUELAS', 1], ['🏠 CASAS', 1], ['👨‍👩‍👧 FAMILIAS', 1], ['🌳 ÁRBOLES', 1]];
  function venn(k) { var g = function (c) { return C3.filter(function (x) { return x[1] === c; }).slice(0, c === 1 ? (k >= 3 ? 4 : 0) : (k >= (c === 0 ? 1 : 2) ? 3 : 0)).map(function (x) { return '<span>' + x[0] + '</span>'; }).join(''); };
    return '<div class="md-venn"><div class="a"><h4>🌄 CAMPO</h4>' + g(0) + '</div><div class="m"><h4>🤝 LOS DOS</h4>' + g(1) + '</div><div class="b"><h4>🌆 CIUDAD</h4>' + g(2) + '</div></div>'; }
  M.comparar_dos = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [{ vis: venn(0), txt: '<b>COMPARAR</b> ES MIRAR EN QUÉ SE PARECEN Y EN QUÉ SON DISTINTAS DOS COSAS. COMPARAMOS EL CAMPO Y LA CIUDAD.' },
      { vis: venn(1), txt: 'HAY COSAS QUE VEMOS SOBRE TODO EN EL CAMPO: TRACTORES, VACAS Y SEMBRADOS.' },
      { vis: venn(2), txt: 'OTRAS LAS VEMOS SOBRE TODO EN LA CIUDAD: EDIFICIOS, SEMÁFOROS Y SUBTE.' },
      { vis: venn(3), txt: 'Y HAY COSAS QUE ESTÁN EN <b>LOS DOS</b>: ESCUELAS, CASAS, FAMILIAS Y ÁRBOLES. ¡EN ESO SE PARECEN!' }]; });
  } };
  M.comparar_dos_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = [0, 1, 2].map(function (c) { return mezclar(C3.filter(function (x) { return x[1] === c; })).slice(0, 2); }).reduce(function (a, b) { return a.concat(b); }, []);
      return { tit: '¿CAMPO, CIUDAD O LOS DOS?', cajas: ['🌄 CAMPO', '🤝 LOS DOS', '🌆 CIUDAD'], items: mezclar(it).map(function (x, i) { return { v: 'v' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // el pueblo
  var PUE = [['🛣️', 'TIENE POCAS CALLES', 'TIENE MUCHÍSIMAS CALLES'], ['🙋', 'CASI TODOS SE CONOCEN', 'NO NOS CONOCEMOS CON TODOS'], ['🌳', 'HAY UNA PLAZA EN EL CENTRO', 'HAY MUCHAS PLAZAS'], ['🏪', 'HAY POCOS NEGOCIOS', 'HAY MUCHOS NEGOCIOS Y SHOPPINGS'], ['🚲', 'SE VA CAMINANDO O EN BICI', 'HAY COLECTIVOS, SUBTE Y MUCHO TRÁNSITO']];
  function puebloD(k) { var s = rc(0, 0, 400, 180, '#E3F2FD') + rc(0, 150, 400, 30, '#C5E1A5') + rc(0, 140, 400, 10, '#BDBDBD');
    s += em(200, 115, '⛪', 44) + em(130, 118, '🏠', 34) + em(270, 118, '🏠', 34) + em(60, 122, '🏫', 34) + em(340, 122, '🏪', 30) + em(200, 165, '🌳', 24);
    if (k >= 1) s += em(110, 162, '👋', 20) + em(290, 162, '👋', 20);
    return S(400, 180, s); }
  M.pueblo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: puebloD(0), txt: 'UN <b>PUEBLO</b> ES UN LUGAR CON POCAS CASAS Y POCAS CALLES, MÁS CHICO QUE UNA CIUDAD.' }];
      PUE.forEach(function (q, k) { P.push({ vis: puebloD(1) + '<div class="md-2esc"><div class="campo"><h4>🏘️ PUEBLO</h4>' + ficha(q[0], q[1]) + '</div><div class="ciudad"><h4>🌆 CIUDAD</h4>' + ficha('🏙️', q[2]) + '</div></div>', txt: 'EN EL PUEBLO ' + q[1] + '; EN LA CIUDAD ' + q[2] + '.' }); });
      return P; });
  } };
  M.pueblo_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var s = mezclar(PUE.slice()).slice(0, 3), it = []; s.forEach(function (q, i) { it.push([q[1], 0]); }); mezclar(PUE.filter(function (q) { return s.indexOf(q) < 0; }).concat(s)).slice(0, 3).forEach(function (q) { it.push([q[2], 1]); });
      return { tit: '¿PUEBLO O CIUDAD?', cajas: ['🏘️ PUEBLO', '🌆 CIUDAD'], items: mezclar(it).map(function (x, i) { return { v: 'p' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // un pueblo que crece
  var CREC = [['🏠', 'AL PRINCIPIO HABÍA POCAS CASAS ALREDEDOR DE LA ESTACIÓN DEL TREN', 'POCAS CASAS'], ['🏫', 'LLEGARON MÁS FAMILIAS Y SE CONSTRUYÓ UNA ESCUELA', 'MÁS FAMILIAS'], ['🏪', 'SE ABRIERON NEGOCIOS Y SE HICIERON MÁS CALLES', 'NEGOCIOS Y CALLES'], ['🏢', 'CRECIÓ TANTO QUE APARECIERON EDIFICIOS Y SEMÁFOROS: SE HIZO CIUDAD', 'UNA CIUDAD']];
  M.pueblo_crece = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = CREC.map(function (q, k) { return { vis: '<div class="md-crece">' + CREC.slice(0, k + 1).map(function (x, j) { return '<span class="' + (j === k ? 'on' : '') + '">' + new Array(j + 2).join(x[0]) + '<b>' + x[2] + '</b></span>'; }).join('<i>➜</i>') + '</div>', txt: (k === 0 ? 'HACE MUCHO TIEMPO, ' : 'CON LOS AÑOS, ') + q[1] + '.' }; });
      P.push({ vis: card('⏳ CON EL TIEMPO, UN PUEBLO PUEDE <b>CRECER</b> Y HACERSE CIUDAD'), txt: 'LOS LUGARES <b>CAMBIAN</b> CON EL TIEMPO: UN PUEBLO PUEDE CRECER Y TRANSFORMARSE EN CIUDAD.' });
      return P; });
  } };
  M.pueblo_crece_x = { tipo: 'ejercicio', render: function (el, p, api) {
    ordenar(el, api, function () { return { cons: 'ORDENÁ CÓMO CRECIÓ EL PUEBLO: TOCÁ DESDE LO QUE PASÓ PRIMERO.', html: '<div class="md-emo">🏘️➜🏙️</div>', items: CREC.map(function (x) { return x[0] + ' ' + x[2]; }), bien: '¡MUY BIEN! DE POCAS CASAS A UNA CIUDAD.' }; });
  } };

  // ============ DEL CAMPO A MI MESA (Sociales 1, misión 6): de dónde vienen, la yerba, etapas del cultivo, herramientas, antes y ahora, quiénes trabajan e igualdad ============
  var ALIM = [['MANZANA', '🍎', 'EN UN ÁRBOL ALTO', 'ÁRBOL', 'EL FRUTO'], ['TOMATE', '🍅', 'EN UNA PLANTA BAJA', 'PLANTA BAJA', 'EL FRUTO'], ['ZANAHORIA', '🥕', 'DEBAJO DE LA TIERRA', 'BAJO LA TIERRA', 'LA RAÍZ'], ['LECHUGA', '🥬', 'EN UNA PLANTA BAJA', 'PLANTA BAJA', 'LAS HOJAS'], ['NARANJA', '🍊', 'EN UN ÁRBOL ALTO', 'ÁRBOL', 'EL FRUTO'], ['PAPA', '🥔', 'DEBAJO DE LA TIERRA', 'BAJO LA TIERRA', 'UNA PARTE QUE CRECE BAJO TIERRA']];
  function crece(a) { var s = rc(0, 0, 360, 200, '#E3F2FD') + rc(0, 130, 360, 70, '#A1887F') + ln(0, 130, 360, 130, '#6D4C41', 3);
    if (a[3] === 'ÁRBOL') s += rc(170, 60, 20, 70, '#795548') + ci(180, 55, 50, '#66BB6A') + em(160, 45, a[1], 22) + em(200, 65, a[1], 22) + em(175, 80, a[1], 22);
    else if (a[3] === 'PLANTA BAJA') s += '<path d="M180,130 L180,95 M180,110 L160,100 M180,105 L200,92" stroke="#388E3C" stroke-width="4"/>' + ci(170, 100, 14, '#81C784') + ci(192, 92, 14, '#81C784') + em(180, 112, a[1], 26);
    else s += '<path d="M180,130 L172,105 M180,130 L180,100 M180,130 L190,106" stroke="#388E3C" stroke-width="4"/>' + em(180, 160, a[1], 32);
    return S(360, 200, s); }
  M.de_donde = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('a', 'Alimento', ALIM.map(function (a, i) { return [i, a[0]]; }), 0), function (o) { var a = ALIM[+(o.a || 0)] || ALIM[0];
      return [{ vis: '<div class="md-emo">' + a[1] + '</div><p class="md-big">' + a[0] + '</p>', txt: 'UN <b>ALIMENTO</b> ES LO QUE COMEMOS O TOMAMOS PARA CRECER Y TENER ENERGÍA. ¿DE DÓNDE VIENE ' + (a[0] === 'TOMATE' ? 'EL ' : 'LA ') + a[0] + '?' },
        { vis: crece(a), txt: 'CRECE <b>' + a[2] + '</b>.' },
        { vis: crece(a) + card('🍽️ COMEMOS ' + a[4]), txt: 'DE ESA PLANTA COMEMOS <b>' + a[4] + '</b>.' },
        { vis: fila(ALIM.map(function (x) { return ficha(x[1], x[3], x === a ? 'on' : ''); }).join('')), txt: 'MUCHOS ALIMENTOS VIENEN DEL CAMPO: ALGUNOS DE ÁRBOLES, OTROS DE PLANTAS BAJAS Y OTROS CRECEN BAJO LA TIERRA.' }]; });
  } };
  M.de_donde_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var a = ALIM[N.rot(ALIM.length, u)]; return { cons: '¿DÓNDE CRECE ' + (a[0] === 'TOMATE' ? 'EL ' : 'LA ') + a[0] + ' ' + a[1] + '?', ops: ['EN UN ÁRBOL ALTO', 'EN UNA PLANTA BAJA', 'DEBAJO DE LA TIERRA'], ok: a[2], ayuda: 'PENSÁ SI LA JUNTAMOS DE UNA RAMA, DE UNA PLANTA CHIQUITA O SI HAY QUE SACARLA DE LA TIERRA.', bien: '¡SÍ! CRECE ' + a[2] + '.' }; });
  } };

  // la yerba mate: de la hoja al paquete
  var YERBA = [['🌿', 'LA YERBA MATE ES UN ARBUSTO QUE CRECE EN MISIONES Y CORRIENTES', 'EL ARBUSTO'], ['✂️', 'SE CORTAN LAS HOJAS Y LAS RAMITAS', 'SE COSECHAN LAS HOJAS'], ['🔥', 'LAS HOJAS SE SECAN CON CALOR', 'SE SECAN'], ['⚙️', 'DESPUÉS SE MUELEN HASTA QUEDAR EN PEDACITOS', 'SE MUELEN'], ['📦', 'SE ENVASAN EN PAQUETES', 'SE ENVASAN'], ['🧉', 'Y LLEGA A LA CASA PARA PREPARAR EL MATE', 'EL MATE']];
  M.yerba = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return YERBA.map(function (q, k) { return { vis: '<div class="md-ciclo linea">' + YERBA.map(function (x, j) { return '<span class="' + (j <= k ? 'on' : '') + '"><i>' + (j <= k ? x[0] : '?') + '</i><b>' + (j <= k ? x[2] : '') + '</b></span>'; }).join('<em>➜</em>') + '</div>', txt: (k + 1) + '. ' + q[1] + '.' + (k === 1 ? ' DE LA YERBA USAMOS <b>LAS HOJAS</b>.' : '') }; }); });
  } };
  M.yerba_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(5, u); if (k === 4) return { cons: '¿QUÉ PARTE DE LA PLANTA USAMOS PARA HACER LA YERBA?', html: '<div class="md-emo">🌿</div>', ops: ['LAS HOJAS', 'LAS RAÍCES', 'LAS FLORES'], ok: 'LAS HOJAS', ayuda: 'PENSÁ QUÉ SE CORTA DEL ARBUSTO.', bien: '¡SÍ! LAS HOJAS.' };
      var q = YERBA[k + 1]; return { cons: '¿QUÉ PASA DESPUÉS DE «' + YERBA[k][2] + '»?', html: '<div class="md-emo">' + YERBA[k][0] + ' ➜ ❓</div>', ops: mezclar([q[2]].concat(mezclar(YERBA.filter(function (x, j) { return j !== k + 1 && j !== k; })).slice(0, 2).map(function (x) { return x[2]; }))), ok: q[2], ayuda: 'PENSÁ EN EL ORDEN: COSECHAR, SECAR, MOLER Y ENVASAR.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };

  // las etapas del cultivo: sembrar, cuidar y cosechar
  var ETC = [['SIEMBRO', '🌰', 'PONEMOS LAS SEMILLAS EN LA TIERRA'], ['RIEGO Y CUIDO', '💧', 'LE DAMOS AGUA Y SACAMOS LOS YUYOS PARA QUE CREZCA'], ['CRECE', '🌱', 'LA PLANTA CRECE CON AGUA, SOL Y TIERRA'], ['COSECHO', '🧺', 'JUNTAMOS LO QUE DIO LA PLANTA CUANDO ESTÁ MADURO']];
  function cultivoD(k) { var s = rc(0, 0, 360, 190, '#E3F2FD') + rc(0, 120, 360, 70, '#8D6E63') + em(320, 30, '☀️', 30);
    [70, 150, 230, 310].forEach(function (x) { if (k === 0) s += ci(x, 140, 6, '#5D4037'); if (k === 1) s += ci(x, 140, 6, '#5D4037') + em(x, 95, '💧', 20); if (k === 2) s += '<path d="M' + x + ',120 L' + x + ',90" stroke="#388E3C" stroke-width="4"/>' + ci(x - 8, 92, 8, '#81C784') + ci(x + 8, 88, 8, '#81C784'); if (k === 3) s += '<path d="M' + x + ',120 L' + x + ',70" stroke="#388E3C" stroke-width="4"/>' + ci(x, 66, 16, '#66BB6A') + em(x, 72, '🌽', 20); });
    if (k === 3) s += em(40, 170, '🧺', 28);
    return S(360, 190, s); }
  M.etapas_cultivo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = ETC.map(function (q, k) { return { vis: cultivoD(k) + fila(ETC.map(function (x, j) { return ficha(x[1], x[0], j === k ? 'on' : ''); }).join('')), txt: (k === 0 ? 'UNA <b>ETAPA</b> ES CADA PASO DE UN TRABAJO. PRIMERO: ' : k === ETC.length - 1 ? 'AL FINAL: ' : 'DESPUÉS: ') + '<b>' + q[0] + '</b>. ' + q[2] + '.' }; });
      P.push({ vis: card('🌰 ➜ 💧 ➜ 🌱 ➜ 🧺'), txt: 'LAS ETAPAS VAN SIEMPRE EN ESTE ORDEN: NO SE PUEDE COSECHAR ANTES DE SEMBRAR.' }); return P; });
  } };
  M.etapas_cultivo_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var k = N.rot(ETC.length, u); return { cons: 'MIRÁ EL DIBUJO. ¿QUÉ ETAPA ES?', html: cultivoD(k), ops: ETC.map(function (x) { return x[1] + ' ' + x[0]; }), ok: ETC[k][1] + ' ' + ETC[k][0], ayuda: 'SEMILLAS EN LA TIERRA: SIEMBRO. GOTITAS: RIEGO. PLANTITAS: CRECE. PLANTA CON FRUTOS Y CANASTA: COSECHO.', bien: '¡SÍ! ' + ETC[k][2] + '.' }; });
  } };

  // herramientas del campo
  var HERR = [['PALA', '🪏', 'HACER POZOS Y MOVER LA TIERRA'], ['AZADA', '⛏️', 'AFLOJAR LA TIERRA Y SACAR LOS YUYOS'], ['REGADERA', '🚿', 'REGAR LAS PLANTAS DE LA HUERTA'], ['TRACTOR', '🚜', 'ARAR UN CAMPO GRANDE'], ['CARRETILLA', '🛒', 'LLEVAR TIERRA O LO QUE COSECHAMOS']];
  M.herramientas_campo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('h', 'Herramienta', HERR.map(function (h, i) { return [i, h[0]]; }), 0), function (o) { var h = HERR[+(o.h || 0)] || HERR[0];
      return [{ vis: '<div class="md-emo">' + h[1] + '</div><p class="md-big">' + h[0] + '</p>', txt: 'UNA <b>HERRAMIENTA</b> ES UN OBJETO QUE NOS AYUDA A HACER UN TRABAJO. MIRAMOS ' + (h[0] === 'TRACTOR' ? 'EL ' : 'LA ') + h[0] + '.' },
        { vis: '<div class="md-emo">' + h[1] + '</div>' + card('🛠️ SIRVE PARA ' + h[2]), txt: 'SIRVE PARA <b>' + h[2] + '</b>.' },
        { vis: fila(HERR.map(function (x) { return ficha(x[1], x[0], x === h ? 'on' : ''); }).join('')), txt: 'CADA HERRAMIENTA SIRVE PARA UNA TAREA. ELEGIMOS LA QUE NOS AYUDA CON LO QUE QUEREMOS HACER.' }]; });
  } };
  M.herramientas_campo_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var h = HERR[N.rot(HERR.length, u)]; return { cons: 'QUERÉS ' + h[2] + '. ¿QUÉ USÁS?', ops: mezclar([h].concat(mezclar(HERR.filter(function (x) { return x !== h; })).slice(0, 2))).map(function (x) { return x[1] + ' ' + x[0]; }), ok: h[1] + ' ' + h[0], ayuda: 'PENSÁ PARA QUÉ SIRVE CADA HERRAMIENTA.', bien: '¡SÍ! ' + (h[0] === 'TRACTOR' ? 'EL ' : 'LA ') + h[0] + '.' }; });
  } };

  // antes y ahora en el campo
  var AAH = [['ARAR LA TIERRA', '🐴', 'CON UN ARADO TIRADO POR CABALLOS', '🚜', 'CON UN TRACTOR'], ['COSECHAR EL TRIGO', '🧑‍🌾', 'A MANO, CON UNA HOZ', '🚜', 'CON UNA COSECHADORA'], ['REGAR', '🪣', 'CON BALDES DE AGUA', '💦', 'CON MÁQUINAS QUE RIEGAN SOLAS'], ['LLEVAR LA COSECHA', '🐂', 'EN CARRETAS TIRADAS POR BUEYES', '🚚', 'EN CAMIONES']];
  M.antes_ahora_campo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('t', 'Tarea', AAH.map(function (a, i) { return [i, a[0]]; }), 0), function (o) { var a = AAH[+(o.t || 0)] || AAH[0], dos = function (k) { return '<div class="md-2esc"><div class="campo"><h4>⏳ ANTES</h4>' + ficha(a[1], a[2]) + '</div><div class="ciudad"><h4>⚙️ AHORA</h4>' + (k ? ficha(a[3], a[4]) : '') + '</div></div>'; };
      return [{ vis: '<div class="md-emo">🌾</div><p class="md-big">' + a[0] + '</p>', txt: 'EL TRABAJO EN EL CAMPO <b>CAMBIÓ</b> CON EL TIEMPO. PENSEMOS EN ' + a[0] + '.' },
        { vis: dos(0), txt: '<b>ANTES</b> SE HACÍA ' + a[2] + ': COSTABA MUCHO ESFUERZO Y LLEVABA MUCHO TIEMPO.' },
        { vis: dos(1), txt: '<b>AHORA</b> SE HACE ' + a[4] + ': LAS <b>MÁQUINAS</b> AYUDAN Y SE TERMINA MÁS RÁPIDO.' },
        { vis: dos(1) + card('🤝 LAS PERSONAS SIGUEN TRABAJANDO: MANEJAN Y CUIDAN LAS MÁQUINAS'), txt: 'LAS MÁQUINAS NO TRABAJAN SOLAS: SIEMPRE HAY PERSONAS QUE LAS MANEJAN.' }]; });
  } };
  M.antes_ahora_campo_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var s = mezclar(AAH.slice()).slice(0, 3), it = []; s.forEach(function (a) { it.push([a[1] + ' ' + a[2], 0]); }); mezclar(AAH.slice()).slice(0, 3).forEach(function (a) { it.push([a[3] + ' ' + a[4], 1]); });
      return { tit: '¿ANTES O AHORA?', cajas: ['⏳ ANTES', '⚙️ AHORA'], items: mezclar(it).map(function (x, i) { return { v: 'a' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // quiénes trabajan para que la manzana llegue a la mesa
  var TMZ = [['🧑‍🌾', 'LA AGRICULTORA', 'PLANTA Y CUIDA LOS MANZANOS'], ['🧺', 'LOS COSECHADORES', 'JUNTAN LAS MANZANAS DE LOS ÁRBOLES'], ['📦', 'EL EMPACADOR', 'LIMPIA Y PONE LAS MANZANAS EN CAJONES'], ['🚚', 'LA CAMIONERA', 'LAS LLEVA HASTA LA CIUDAD'], ['🏪', 'EL VERDULERO', 'LAS VENDE EN LA VERDULERÍA'], ['🧒', 'YO', 'ME COMO LA MANZANA']];
  M.trabajan_mesa = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = TMZ.map(function (q, k) { return { vis: fila(TMZ.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1].replace(/^(LA|EL|LOS) /, ''), j === k ? 'on' : ''); }).join('')), txt: k < TMZ.length - 1 ? q[1] + ' ' + q[2] + '.' : 'Y AL FINAL, ¡' + q[2] + '! 🍎' }; });
      P.push({ vis: card('🍎 ' + (TMZ.length - 1) + ' TRABAJOS DISTINTOS PARA UNA SOLA MANZANA'), txt: 'PARA QUE UNA MANZANA LLEGUE A TU MESA TRABAJAN <b>MUCHAS PERSONAS</b>, CADA UNA EN UNA ETAPA.' }); return P; });
  } };
  M.trabajan_mesa_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = TMZ[N.rot(TMZ.length - 1, u)]; return { cons: '¿QUIÉN ' + q[2] + '?', html: '<div class="md-emo">🍎</div>', ops: mezclar([q].concat(mezclar(TMZ.slice(0, -1).filter(function (x) { return x !== q; })).slice(0, 2))).map(function (x) { return x[0] + ' ' + x[1]; }), ok: q[0] + ' ' + q[1], ayuda: 'PENSÁ EN EL CAMINO DE LA MANZANA: ÁRBOL, COSECHA, CAJÓN, CAMIÓN Y VERDULERÍA.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };

  // todos los trabajos son para todas las personas
  var IGT = [['MANEJAR UN TRACTOR', '🚜', '👩‍🌾', '👨‍🌾'], ['COSECHAR', '🧺', '👩', '👨'], ['MANEJAR UN CAMIÓN', '🚚', '👩', '👨'], ['VENDER EN LA VERDULERÍA', '🏪', '👩', '👨'], ['COCINAR', '🍳', '👩‍🍳', '👨‍🍳']];
  var IGF = [['MUJERES Y VARONES PUEDEN MANEJAR UN TRACTOR', 0], ['TODAS LAS PERSONAS PUEDEN COSECHAR', 0], ['UNA MUJER PUEDE SER CAMIONERA', 0], ['UN VARÓN PUEDE COCINAR', 0], ['SOLO LOS VARONES PUEDEN MANEJAR', 1], ['LAS MUJERES NO PUEDEN TRABAJAR EN EL CAMPO', 1], ['SOLO LAS MUJERES PUEDEN COCINAR', 1], ['VENDER ES TRABAJO SOLO DE VARONES', 1]];
  M.igualdad_trabajo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('t', 'Trabajo', IGT.map(function (t, i) { return [i, t[0]]; }), 0), function (o) { var t = IGT[+(o.t || 0)] || IGT[0];
      return [{ vis: '<div class="md-emo">' + t[1] + '</div><p class="md-big">' + t[0] + '</p>', txt: 'PENSEMOS EN UN TRABAJO: ' + t[0] + '. ¿QUIÉN LO PUEDE HACER?' },
        { vis: '<div class="md-emo">' + t[2] + t[1] + '</div>', txt: 'LO PUEDE HACER UNA <b>MUJER</b>.' },
        { vis: '<div class="md-emo">' + t[2] + t[1] + t[3] + '</div>', txt: 'Y TAMBIÉN UN <b>VARÓN</b>.' },
        { vis: '<div class="md-emo">' + t[2] + t[1] + t[3] + '</div>' + card('⚖️ IGUALDAD: TODAS LAS PERSONAS PUEDEN HACER CUALQUIER TRABAJO'), txt: 'ESO ES LA <b>IGUALDAD</b>: LOS TRABAJOS NO SON DE MUJERES NI DE VARONES, SON DE TODAS LAS PERSONAS.' }]; });
  } };
  M.igualdad_trabajo_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(IGF.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(IGF.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿ESTÁ BIEN O ESTÁ MAL?', cajas: ['✅ ESTÁ BIEN', '❌ ESTÁ MAL'], items: mezclar(it).map(function (x, i) { return { v: 'g' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // ============ SERVICIOS QUE LLEGAN A CASA (Sociales 1, misión 7): luz o gas, recorrido de la basura, reciclar, servicios públicos, emergencia, trabajadores de los servicios y turnos ============
  var LG = [['💡 LÁMPARA', 0], ['📺 TELE', 0], ['🧊 HELADERA', 0], ['🌀 VENTILADOR', 0], ['🔌 CARGADOR DEL CELULAR', 0], ['🍳 HORNALLA DE LA COCINA', 1], ['🔥 CALEFÓN', 1], ['♨️ ESTUFA A GAS', 1], ['🥘 HORNO DE LA COCINA', 1]];
  M.luz_gas = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var dos = function (nl, ng) { return '<div class="md-2esc"><div class="campo"><h4>⚡ LUZ</h4>' + LG.filter(function (x) { return !x[1]; }).slice(0, nl).map(function (x) { var e = x[0].split(' '); return ficha(e[0], e.slice(1).join(' ')); }).join('') + '</div><div class="ciudad"><h4>🔥 GAS</h4>' + LG.filter(function (x) { return x[1]; }).slice(0, ng).map(function (x) { var e = x[0].split(' '); return ficha(e[0], e.slice(1).join(' ')); }).join('') + '</div></div>'; };
      return [{ vis: dos(0, 0), txt: 'EN CASA USAMOS DOS SERVICIOS PARA QUE FUNCIONEN LAS COSAS: LA <b>LUZ</b> (ELECTRICIDAD) Y EL <b>GAS</b>.' },
        { vis: dos(3, 0), txt: 'CON LA LUZ FUNCIONAN LA LÁMPARA, LA TELE Y LA HELADERA: SE ENCHUFAN O SE PRENDEN CON UNA LLAVE.' },
        { vis: dos(3, 3), txt: 'CON EL GAS FUNCIONAN LA COCINA, EL CALEFÓN Y LA ESTUFA: DAN FUEGO Y CALOR.' },
        { vis: card('👃 SI HAY OLOR A GAS: AVISO A UN ADULTO, ABRIMOS LAS VENTANAS Y NO PRENDEMOS NADA', 'mal'), txt: '¡CUIDADO! SI HAY <b>OLOR A GAS</b>, AVISAMOS ENSEGUIDA A UN ADULTO, ABRIMOS LAS VENTANAS Y NO PRENDEMOS LUCES NI FÓSFOROS.' }]; });
  } };
  M.luz_gas_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(LG.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(LG.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿FUNCIONA CON LUZ O CON GAS?', cajas: ['⚡ LUZ', '🔥 GAS'], items: mezclar(it).map(function (x, i) { return { v: 'l' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // el recorrido de la basura
  var RBAS = [['🗑️', 'EN CASA', 'TIRAMOS LA BASURA EN EL TACHO'], ['🛍️', 'LA BOLSA', 'CERRAMOS BIEN LA BOLSA'], ['🏠', 'LA VEREDA', 'LA SACAMOS A LA VEREDA EN EL HORARIO QUE PASA EL CAMIÓN'], ['🚛', 'EL CAMIÓN', 'LOS RECOLECTORES LA SUBEN AL CAMIÓN'], ['🏭', 'EL LUGAR DE TRATAMIENTO', 'LA LLEVAN LEJOS, A UN LUGAR PREPARADO PARA LA BASURA']];
  M.recorrido_basura = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return RBAS.map(function (q, k) { return { vis: '<div class="md-ciclo linea">' + RBAS.map(function (x, j) { return '<span class="' + (j <= k ? 'on' : '') + '"><i>' + (j <= k ? x[0] : '?') + '</i><b>' + (j <= k ? x[1] : '') + '</b></span>'; }).join('<em>➜</em>') + '</div>', txt: (k + 1) + '. ' + q[2] + '.' + (k === RBAS.length - 1 ? ' ASÍ LA BASURA NO SE QUEDA EN LA CALLE.' : '') }; }); });
  } };
  M.recorrido_basura_x = { tipo: 'ejercicio', render: function (el, p, api) {
    ordenar(el, api, function () { var i = Math.random() < .5 ? 0 : 1; return { cons: 'ORDENÁ EL RECORRIDO DE LA BASURA: TOCÁ DESDE EL PRIMER PASO.', html: '<div class="md-emo">🗑️➜🚛</div>', items: RBAS.slice(i, i + 4).map(function (x) { return x[0] + ' ' + x[1]; }), bien: '¡MUY BIEN! LA BASURA LLEGÓ A SU LUGAR.' }; });
  } };

  // reciclar: separamos papel, plástico y vidrio
  var RECI = [['📰 DIARIO', 0], ['📦 CAJA DE CARTÓN', 0], ['📄 HOJA USADA', 0], ['🧴 BOTELLA DE PLÁSTICO', 1], ['🥤 VASO DE PLÁSTICO', 1], ['🧃 ENVASE PLÁSTICO', 1], ['🍾 BOTELLA DE VIDRIO', 2], ['🫙 FRASCO DE VIDRIO', 2]];
  var RECN = [['📄', 'PAPEL Y CARTÓN', 'SE HACEN CUADERNOS Y CAJAS NUEVAS'], ['🧴', 'PLÁSTICO', 'SE HACEN BALDES, SILLAS Y JUGUETES'], ['🍾', 'VIDRIO', 'SE HACEN BOTELLAS Y FRASCOS NUEVOS']];
  M.reciclar = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">♻️</div><p class="md-big">RECICLAR</p>', txt: '<b>RECICLAR</b> ES USAR LO QUE TIRAMOS PARA FABRICAR COSAS NUEVAS. PARA ESO, PRIMERO <b>SEPARAMOS</b>.' }];
      RECN.forEach(function (q, k) { P.push({ vis: fila(RECN.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')) + card('♻️ ' + q[2]), txt: 'EL <b>' + q[1] + '</b> VA JUNTO. CON ' + (k === 0 ? 'EL PAPEL' : k === 1 ? 'EL PLÁSTICO' : 'EL VIDRIO') + ' RECICLADO ' + q[2] + '.' }); });
      P.push({ vis: card('🌍 RECICLANDO HAY MENOS BASURA Y CUIDAMOS EL AMBIENTE'), txt: 'CUANDO SEPARAMOS Y RECICLAMOS, VA MENOS BASURA AL CAMIÓN Y CUIDAMOS EL AMBIENTE.' });
      return P; });
  } };
  M.reciclar_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = [0, 1, 2].map(function (c) { return mezclar(RECI.filter(function (x) { return x[1] === c; })).slice(0, 2); }).reduce(function (a, b) { return a.concat(b); }, []);
      return { tit: '¿EN QUÉ GRUPO LO SEPARÁS?', cajas: RECN.map(function (q) { return q[0] + ' ' + q[1]; }), items: mezclar(it).map(function (x, i) { return { v: 'r' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // servicios públicos: cartero, bomberos y policía
  var SPUB = [['EL CARTERO', '📮', 'TRAE CARTAS Y PAQUETES A LAS CASAS', ['LLEGA UN PAQUETE A TU CASA', 'LA ABUELA TE MANDA UNA CARTA']], ['LOS BOMBEROS', '🚒', 'APAGAN INCENDIOS Y RESCATAN PERSONAS', ['SE QUEMA UN PASTIZAL', 'HAY HUMO EN UNA CASA']], ['LA POLICÍA', '👮', 'CUIDA A LAS PERSONAS Y AYUDA SI ALGUIEN SE PIERDE', ['UN CHICO SE PERDIÓ EN LA PLAZA', 'HAY QUE ORDENAR EL TRÁNSITO EN UNA ESQUINA']]];
  M.servicios_publicos = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('s', 'Servicio', SPUB.map(function (s, i) { return [i, s[0].replace(/^(LA|EL|LOS) /, '')]; }), 0), function (o) { var s = SPUB[+(o.s || 0)] || SPUB[0];
      return [{ vis: '<div class="md-emo">' + s[1] + '</div><p class="md-big">' + s[0] + '</p>', txt: 'UN <b>SERVICIO PÚBLICO</b> ES UN TRABAJO QUE AYUDA A TODAS LAS PERSONAS. MIRAMOS A ' + s[0] + '.' },
        { vis: '<div class="md-emo">' + s[1] + '</div>' + card(s[2]), txt: s[0] + ' ' + s[2] + '.' },
        { vis: '<div class="md-emo">' + s[1] + '</div>' + card('🙋 ' + s[3].join(' · ')), txt: 'NOS AYUDA, POR EJEMPLO, SI ' + s[3][0] + '.' },
        { vis: fila(SPUB.map(function (x) { return ficha(x[1], x[0].replace(/^(LA|EL|LOS) /, ''), x === s ? 'on' : ''); }).join('')), txt: 'ESTOS SERVICIOS SON PARA TODOS LOS VECINOS, SIN IMPORTAR QUIÉNES SEAN.' }]; });
  } };
  M.servicios_publicos_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, L = []; SPUB.forEach(function (s) { s[3].forEach(function (c) { L.push([c, s]); }); });
    elegir(el, api, function () { var c = L[N.rot(L.length, u)]; return { cons: c[0] + '. ¿QUIÉN AYUDA?', ops: SPUB.map(function (s) { return s[1] + ' ' + s[0]; }), ok: c[1][1] + ' ' + c[1][0], ayuda: 'CARTERO: CARTAS Y PAQUETES. BOMBEROS: FUEGO. POLICÍA: CUIDAR Y AYUDAR SI TE PERDÉS.', bien: '¡SÍ! ' + c[1][0] + '.' }; });
  } };

  // en una emergencia
  var EMER = [['💨', 'VEO HUMO O FUEGO'], ['🗣️', 'AVISO ENSEGUIDA A UN ADULTO'], ['📞', 'EL ADULTO LLAMA A LOS BOMBEROS AL 100'], ['🚪', 'SALIMOS CON CALMA Y ESPERAMOS AFUERA']];
  var NUMS = [['🚒', 'BOMBEROS', '100'], ['🚑', 'AMBULANCIA', '107'], ['👮', 'POLICÍA', '911']];
  M.emergencia = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🚨</div>', txt: 'UNA <b>EMERGENCIA</b> ES ALGO PELIGROSO QUE NECESITA AYUDA RÁPIDO, COMO UN INCENDIO.' }];
      EMER.forEach(function (q, k) { P.push({ vis: fila(EMER.slice(0, k + 1).map(function (x, j) { return ficha(x[0], String(j + 1), j === k ? 'on' : ''); }).join('')) + card(q[0] + ' ' + q[1]), txt: (k + 1) + '. ' + q[1] + '.' }); });
      P.push({ vis: fila(NUMS.map(function (n) { return ficha(n[0], n[1] + ': ' + n[2]); }).join('')), txt: 'ESTOS SON LOS NÚMEROS DE EMERGENCIA. LOS CHICOS SIEMPRE AVISAN PRIMERO A UN ADULTO.' });
      return P; });
  } };
  M.emergencia_x = { tipo: 'ejercicio', render: function (el, p, api) {
    ordenar(el, api, function () { return { cons: 'ORDENÁ QUÉ HACEMOS SI HAY HUMO EN CASA: TOCÁ DESDE EL PRIMER PASO.', html: '<div class="md-emo">🚨</div>', items: EMER.map(function (x) { return x[0] + ' ' + x[1]; }), bien: '¡MUY BIEN! SIEMPRE AVISAMOS PRIMERO A UN ADULTO.' }; });
  } };

  // quiénes trabajan en los servicios
  var TSERV = [['EL ELECTRICISTA', '👷', 'ARREGLA LOS CABLES Y LA LUZ', 'NO HAY LUZ EN CASA'], ['LA GASISTA', '🧑‍🔧', 'ARREGLA LOS CAÑOS Y LAS COCINAS A GAS', 'LA COCINA PIERDE GAS'], ['EL PLOMERO', '🔧', 'ARREGLA LAS CANILLAS Y LOS CAÑOS DE AGUA', 'LA CANILLA GOTEA SIN PARAR'], ['LA RECOLECTORA', '🚛', 'JUNTA LA BASURA DE LAS VEREDAS', 'HAY QUE LLEVARSE LAS BOLSAS DE BASURA'], ['EL CARTERO', '📮', 'REPARTE CARTAS Y PAQUETES', 'HAY QUE ENTREGAR UNA CARTA']];
  M.trab_servicios = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('t', 'Trabaja', TSERV.map(function (t, i) { return [i, t[0].replace(/^(LA|EL) /, '')]; }), 0), function (o) { var t = TSERV[+(o.t || 0)] || TSERV[0];
      return [{ vis: '<div class="md-emo">😟</div>' + card('PROBLEMA: ' + t[3], 'mal'), txt: 'EN CASA HAY UN PROBLEMA: ' + t[3] + '.' },
        { vis: '<div class="md-emo">' + t[1] + '</div><p class="md-big">' + t[0] + '</p>', txt: 'LLAMAMOS ' + (t[0].indexOf('EL ') === 0 ? 'AL ' + t[0].slice(3) : 'A ' + t[0]) + ': ' + t[2] + '.' },
        { vis: '<div class="md-emo">' + t[1] + '✅</div>' + card('😊 PROBLEMA RESUELTO'), txt: 'GRACIAS A SU TRABAJO, EL SERVICIO VUELVE A FUNCIONAR.' },
        { vis: fila(TSERV.map(function (x) { return ficha(x[1], x[0].replace(/^(LA|EL) /, ''), x === t ? 'on' : ''); }).join('')), txt: 'MUCHAS PERSONAS TRABAJAN PARA QUE LOS SERVICIOS LLEGUEN A CADA CASA.' }]; });
  } };
  M.trab_servicios_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var t = TSERV[N.rot(TSERV.length, u)]; return { cons: t[3] + '. ¿A QUIÉN LLAMAMOS?', ops: mezclar([t].concat(mezclar(TSERV.filter(function (x) { return x !== t; })).slice(0, 2))).map(function (x) { return x[1] + ' ' + x[0]; }), ok: t[1] + ' ' + t[0], ayuda: 'PENSÁ QUÉ ARREGLA CADA UNO.', bien: '¡SÍ! ' + t[0] + ' ' + t[2] + '.' }; });
  } };

  // los turnos: de día y de noche
  var TURN = [['LA RECOLECTORA', '🚛', 'NOCHE', 'JUNTA LA BASURA MIENTRAS DORMIMOS'], ['LA ENFERMERA DEL HOSPITAL', '👩‍⚕️', 'NOCHE', 'CUIDA A LOS ENFERMOS TODA LA NOCHE'], ['EL PANADERO', '🥖', 'NOCHE', 'HACE EL PAN DE MADRUGADA PARA EL DESAYUNO'], ['EL CARTERO', '📮', 'DÍA', 'REPARTE LAS CARTAS DE DÍA'], ['LA MAESTRA', '👩‍🏫', 'DÍA', 'ENSEÑA EN LA ESCUELA DE DÍA'], ['EL VERDULERO', '🏪', 'DÍA', 'ATIENDE LA VERDULERÍA DE DÍA']];
  function cielo2(noche) { return S(360, 100, rc(0, 0, 360, 100, noche ? '#1A237E' : '#81D4FA') + em(60, 50, noche ? '🌙' : '☀️', 40) + (noche ? em(150, 30, '⭐', 16) + em(240, 50, '⭐', 14) + em(320, 25, '⭐', 16) : em(250, 45, '☁️', 34))); }
  M.turnos = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('t', 'Trabaja', TURN.map(function (t, i) { return [i, t[0].replace(/^(LA|EL) /, '')]; }), 0), function (o) { var t = TURN[+(o.t || 0)] || TURN[0], n = t[2] === 'NOCHE';
      return [{ vis: '<div class="md-emo">⏰</div>', txt: 'UN <b>TURNO</b> ES EL HORARIO EN QUE TRABAJA UNA PERSONA.' },
        { vis: '<div class="md-emo">' + t[1] + '</div><p class="md-big">' + t[0] + '</p>', txt: 'MIRAMOS EL TRABAJO DE ' + t[0] + ': ' + t[3] + '.' },
        { vis: cielo2(n) + card(t[1] + ' TURNO DE ' + t[2]), txt: 'TRABAJA EN EL TURNO DE <b>' + t[2] + '</b>.' + (n ? ' ¡MIENTRAS NOSOTROS DORMIMOS!' : '') },
        { vis: '<div class="md-2esc"><div class="campo"><h4>☀️ DÍA</h4>' + TURN.filter(function (x) { return x[2] === 'DÍA'; }).map(function (x) { return ficha(x[1], x[0].replace(/^(LA|EL) /, '')); }).join('') + '</div><div class="ciudad"><h4>🌙 NOCHE</h4>' + TURN.filter(function (x) { return x[2] === 'NOCHE'; }).map(function (x) { return ficha(x[1], x[0].replace(/^(LA|EL) /, '').replace(' DEL HOSPITAL', '')); }).join('') + '</div></div>', txt: 'ALGUNAS PERSONAS TRABAJAN DE DÍA Y OTRAS DE NOCHE, PARA QUE LOS SERVICIOS NO SE CORTEN.' }]; });
  } };
  M.turnos_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var t = TURN[N.rot(TURN.length, u)]; return { cons: t[0] + ' ' + t[3].replace(/ (DE DÍA|TODA LA NOCHE|MIENTRAS DORMIMOS|DE MADRUGADA PARA EL DESAYUNO)$/, '') + '. ¿EN QUÉ TURNO TRABAJA?', html: '<div class="md-emo">' + t[1] + '</div>', ops: ['☀️ DE DÍA', '🌙 DE NOCHE'], ok: t[2] === 'DÍA' ? '☀️ DE DÍA' : '🌙 DE NOCHE', ayuda: 'PENSÁ: ¿LO VEMOS TRABAJAR CUANDO ESTAMOS DESPIERTOS O MIENTRAS DORMIMOS?', bien: '¡SÍ! ' + t[3] + '.' }; });
  } };

  // ============ CÓMO VIVÍAN ANTES (Sociales 1, misión 8): la entrevista, lo que contó la abuela, el teléfono, el antiguo Egipto, Egipto y hoy, cambio y permanencia, cómo viajamos ============
  var ENTR = [['📝', 'PREPARO LAS PREGUNTAS', '«¿A QUÉ JUGABAS?» · «¿CÓMO IBAS A LA ESCUELA?»'], ['🗣️', 'PREGUNTO CON RESPETO', '«ABUELA, ¿TE PUEDO HACER UNAS PREGUNTAS?»'], ['👂', 'ESCUCHO CON ATENCIÓN', 'NO LA INTERRUMPO MIENTRAS CUENTA'], ['✏️', 'ANOTO LAS RESPUESTAS', '«JUGABA A LA RAYUELA EN LA VEREDA»'], ['🙏', 'LE DOY LAS GRACIAS', '«¡GRACIAS POR CONTARME!»']];
  M.entrevista = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">👧👵</div>', txt: 'UNA <b>ENTREVISTA</b> ES UNA CHARLA EN LA QUE LE HACEMOS PREGUNTAS A ALGUIEN PARA APRENDER DE LO QUE SABE. SOFI VA A ENTREVISTAR A SU ABUELA.' }];
      ENTR.forEach(function (q, k) { P.push({ vis: fila(ENTR.slice(0, k + 1).map(function (x, j) { return ficha(x[0], String(j + 1), j === k ? 'on' : ''); }).join('')) + card(q[0] + ' ' + q[2]), txt: (k + 1) + '. <b>' + q[1] + '</b>.' }); });
      return P; });
  } };
  M.entrevista_x = { tipo: 'ejercicio', render: function (el, p, api) {
    ordenar(el, api, function () { var i = Math.random() < .5 ? 0 : 1; return { cons: 'ORDENÁ LOS PASOS DE LA ENTREVISTA: TOCÁ DESDE EL PRIMERO.', html: '<div class="md-emo">👧🎤👵</div>', items: ENTR.slice(i, i + 4).map(function (x) { return x[0] + ' ' + x[1]; }), bien: '¡MUY BIEN! ASÍ SE HACE UNA ENTREVISTA.' }; });
  } };

  // lo que contó la abuela
  var ABU = [['¿A QUÉ JUGABAS?', 'JUGABA A LA RAYUELA Y A LA PAYANA EN LA VEREDA', 'A LA RAYUELA Y A LA PAYANA', ['A LOS VIDEOJUEGOS', 'CON LA TABLET']], ['¿CÓMO IBAS A LA ESCUELA?', 'IBA CAMINANDO CON MIS HERMANOS, CON GUARDAPOLVO BLANCO', 'CAMINANDO CON SUS HERMANOS', ['EN AVIÓN', 'EN SUBTE']], ['¿HABÍA TELE?', 'NO HABÍA TELE: ESCUCHÁBAMOS LA RADIO TODOS JUNTOS', 'NO, ESCUCHABAN LA RADIO', ['SÍ, MIRABA DIBUJITOS EN EL CELULAR', 'SÍ, TENÍA UNA COMPUTADORA']], ['¿CÓMO HABLABAS CON TU FAMILIA LEJANA?', 'LES ESCRIBÍA CARTAS EN PAPEL Y TARDABAN MUCHOS DÍAS', 'CON CARTAS EN PAPEL', ['POR VIDEOLLAMADA', 'CON MENSAJES DE CELULAR']]];
  M.abuela_cuenta = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">👵📖</div>', txt: 'ESTO ES LO QUE ANOTÓ SOFI EN LA ENTREVISTA. LO LEEMOS JUNTOS.' }];
      ABU.forEach(function (q, k) { P.push({ vis: card('👧 ' + q[0]) + card('👵 «' + q[1] + '»'), txt: 'SOFI PREGUNTÓ: ' + q[0] + ' Y LA ABUELA CONTÓ: ' + q[1] + '.' }); });
      P.push({ vis: card('⏳ ASÍ CONOCEMOS CÓMO SE VIVÍA ANTES'), txt: 'GRACIAS A LA ENTREVISTA SABEMOS CÓMO VIVÍAN LOS CHICOS CUANDO LA ABUELA ERA CHICA.' });
      return P; });
  } };
  M.abuela_cuenta_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = ABU[N.rot(ABU.length, u)]; return { cons: 'LA ABUELA CONTÓ: «' + q[1] + '». ' + q[0].replace('JUGABAS', 'JUGABA').replace('IBAS', 'IBA').replace('HABLABAS', 'HABLABA').replace('TU FAMILIA', 'SU FAMILIA').replace('¿HABÍA TELE?', '¿TENÍA TELE?'), html: '<div class="md-emo">👵</div>', ops: mezclar([q[2]].concat(q[3])), ok: q[2], ayuda: 'VOLVÉ A LEER LO QUE CONTÓ LA ABUELA.', bien: '¡SÍ! LO DIJO LA ABUELA.' }; });
  } };

  // el teléfono a lo largo del tiempo
  var TEL = [['☎️', 'TELÉFONO DE DISCO', 'TENÍA CABLE Y SE QUEDABA EN UN LUGAR DE LA CASA', 'HACE MUCHOS AÑOS'], ['📞', 'TELÉFONO INALÁMBRICO', 'SE PODÍA LLEVAR A OTRA PIEZA, PERO NO FUERA DE CASA', 'DESPUÉS'], ['📟', 'CELULAR CON TECLAS', 'SE LLEVABA EN EL BOLSILLO Y MANDABA MENSAJES', 'MÁS TARDE'], ['📱', 'CELULAR CON PANTALLA', 'LLAMA, MANDA MENSAJES, SACA FOTOS Y HACE VIDEOLLAMADAS', 'AHORA']];
  M.telefono = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = TEL.map(function (q, k) { return { vis: '<div class="md-crece">' + TEL.slice(0, k + 1).map(function (x, j) { return '<span class="' + (j === k ? 'on' : '') + '">' + x[0] + '<b>' + x[3] + '</b></span>'; }).join('<i>➜</i>') + '</div>' + card(q[0] + ' ' + q[1]), txt: q[3] + ': EL <b>' + q[1] + '</b>. ' + q[2] + '.' }; });
      P.push({ vis: card('🔄 EL TELÉFONO CAMBIÓ, PERO SIGUE SIRVIENDO PARA HABLAR CON OTROS'), txt: 'UN <b>CAMBIO</b> ES ALGO QUE ANTES ERA DE UNA FORMA Y AHORA ES DE OTRA. EL TELÉFONO CAMBIÓ MUCHO.' }); return P; });
  } };
  M.telefono_x = { tipo: 'ejercicio', render: function (el, p, api) {
    ordenar(el, api, function () { return { cons: 'ORDENÁ LOS TELÉFONOS: DESDE EL MÁS ANTIGUO HASTA EL DE AHORA.', items: TEL.map(function (x) { return x[0] + ' ' + x[1]; }), bien: '¡MUY BIEN! DEL TELÉFONO DE DISCO AL CELULAR.' }; });
  } };

  // el antiguo Egipto
  var EGI = [['🏞️', 'EL RÍO NILO', 'VIVÍAN JUNTO AL RÍO NILO: SU AGUA LES SERVÍA PARA TOMAR Y PARA SEMBRAR'], ['🧱', 'CASAS DE ADOBE', 'SUS CASAS ERAN DE ADOBE: BARRO Y PAJA SECADOS AL SOL'], ['🍞', 'PAN Y PESCADO', 'COMÍAN PAN, PESCADO DEL RÍO, FRUTAS Y VERDURAS'], ['🧸', 'MUÑECAS Y PELOTAS', 'LOS CHICOS JUGABAN CON MUÑECAS, PELOTAS Y TROMPOS'], ['📜', 'PAPIRO', 'ESCRIBÍAN CON DIBUJITOS LLAMADOS JEROGLÍFICOS EN UN PAPEL HECHO CON UNA PLANTA: EL PAPIRO']];
  function nilo(k) { var s = rc(0, 0, 400, 200, '#FFE0B2') + '<path d="M0,150 Q120,120 200,150 T400,140 L400,175 Q300,180 200,175 T0,180 Z" fill="#4FC3F7"/>' + tx(300, 168, 'RÍO NILO', { s: 11, w: 900, c: '#01579B' }) + em(350, 40, '☀️', 32) + '<polygon points="40,110 90,40 140,110" fill="#FFCC80" stroke="#E65100" stroke-width="2"/>';
    if (k >= 1) s += rc(180, 80, 70, 45, '#D7B98E', C.osc, 2) + rc(205, 100, 18, 25, '#6D4C41');
    if (k >= 2) s += em(290, 105, '🍞', 24) + em(150, 160, '🐟', 20);
    if (k >= 3) s += em(270, 70, '🧸', 22);
    if (k >= 4) s += em(330, 100, '📜', 26);
    return S(400, 200, s); }
  M.egipto = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: nilo(-1), txt: 'HACE MILES Y MILES DE AÑOS, EN EGIPTO, VIVÍA UN PUEBLO MUY ANTIGUO: <b>EL ANTIGUO EGIPTO</b>.' }];
      EGI.forEach(function (q, k) { P.push({ vis: nilo(k) + card(q[0] + ' ' + q[1]), txt: q[2] + '.' }); });
      return P; });
  } };
  var EGQ = [['¿JUNTO A QUÉ RÍO VIVÍAN?', 'EL NILO', ['EL PARANÁ', 'EL MAR']], ['¿DE QUÉ ERAN SUS CASAS?', 'DE ADOBE', ['DE LADRILLOS Y CEMENTO', 'DE VIDRIO']], ['¿QUÉ COMÍAN?', 'PAN Y PESCADO', ['HAMBURGUESAS', 'PIZZA CONGELADA']], ['¿CON QUÉ JUGABAN LOS CHICOS?', 'CON MUÑECAS Y PELOTAS', ['CON VIDEOJUEGOS', 'CON LA TABLET']], ['¿EN QUÉ ESCRIBÍAN?', 'EN PAPIRO', ['EN LA COMPUTADORA', 'EN EL CELULAR']]];
  M.egipto_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = EGQ[N.rot(EGQ.length, u)]; return { cons: 'EN EL ANTIGUO EGIPTO, ' + q[0], html: nilo(4), ops: mezclar([q[1]].concat(q[2])), ok: q[1], ayuda: 'ACORDATE: HACE MILES DE AÑOS NO HABÍA APARATOS NI COMPUTADORAS.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };

  // Egipto y hoy: comparar
  var EGH = [['ESCRIBIR', '📜 EN PAPIRO', '📒 EN CUADERNO O COMPUTADORA'], ['VIVIR', '🧱 CASAS DE ADOBE', '🏠 CASAS DE LADRILLO Y EDIFICIOS'], ['JUGAR', '🧸 MUÑECAS Y PELOTAS', '⚽ PELOTAS, MUÑECAS Y VIDEOJUEGOS'], ['COMER', '🍞 PAN Y PESCADO', '🍞 PAN, PESCADO Y MUCHO MÁS'], ['ILUMINAR', '🪔 LÁMPARAS DE ACEITE', '💡 LUZ ELÉCTRICA']];
  var EGC = [['📜 ESCRIBÍAN EN PAPIRO', 0], ['🪔 LÁMPARAS DE ACEITE', 0], ['🐫 VIAJABAN EN CAMELLO', 0], ['💻 COMPUTADORA', 2], ['💡 LUZ ELÉCTRICA', 2], ['🚗 AUTOS', 2], ['⚽ LOS CHICOS JUEGAN A LA PELOTA', 1], ['👨‍👩‍👧 VIVEN EN FAMILIA', 1], ['🍞 COMEN PAN', 1]];
  M.egipto_hoy = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var tab = function (n) { return '<table class="md-rep"><tr><th></th><th>🏺 EGIPTO</th><th>📅 HOY</th></tr>' + EGH.slice(0, n).map(function (r) { return '<tr><td>' + r[0] + '</td><td>' + r[1] + '</td><td>' + r[2] + '</td></tr>'; }).join('') + '</table>'; };
      var P = [{ vis: tab(0), txt: 'VAMOS A <b>COMPARAR</b> CÓMO VIVÍAN EN EL ANTIGUO EGIPTO Y CÓMO VIVIMOS HOY.' }];
      EGH.forEach(function (r, k) { P.push({ vis: tab(k + 1), txt: 'PARA ' + r[0] + ': EN EGIPTO ' + r[1].replace(/^\S+ /, '') + '; HOY ' + r[2].replace(/^\S+ /, '') + '.' }); });
      P.push({ vis: tab(EGH.length) + card('🤝 SE PARECEN: LOS CHICOS JUGABAN Y LAS FAMILIAS COMÍAN JUNTAS'), txt: 'MUCHAS COSAS CAMBIARON, PERO OTRAS SE PARECEN: LOS CHICOS DE EGIPTO TAMBIÉN JUGABAN A LA PELOTA.' });
      return P; });
  } };
  M.egipto_hoy_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = [0, 1, 2].map(function (c) { return mezclar(EGC.filter(function (x) { return x[1] === c; })).slice(0, 2); }).reduce(function (a, b) { return a.concat(b); }, []);
      return { tit: '¿EGIPTO, HOY O EN LOS DOS?', cajas: ['📜 EGIPTO', '🤝 EN LOS DOS', '📅 HOY'], items: mezclar(it).map(function (x, i) { return { v: 'e' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // cambio y permanencia
  var CPER = [['📞 EL TELÉFONO', 0, 'ANTES TENÍA CABLE; AHORA ES UN CELULAR'], ['💡 LA LUZ', 0, 'ANTES VELAS; AHORA LUZ ELÉCTRICA'], ['🚗 LA FORMA DE VIAJAR', 0, 'ANTES CARRETAS; AHORA AUTOS Y AVIONES'], ['✉️ LAS CARTAS', 0, 'ANTES EN PAPEL; AHORA MENSAJES'], ['👨‍👩‍👧 LAS FAMILIAS', 1, 'SIEMPRE HUBO FAMILIAS QUE SE CUIDAN'], ['⚽ JUGAR CON AMIGOS', 1, 'LOS CHICOS SIEMPRE JUGARON'], ['🍞 COMER PAN', 1, 'EL PAN SE COME DESDE HACE MILES DE AÑOS'], ['🎂 FESTEJAR CUMPLEAÑOS', 1, 'SIEMPRE NOS JUNTAMOS A FESTEJAR']];
  M.cambio_perm = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var dos = function (a, b) { return '<div class="md-2esc"><div class="campo"><h4>🔄 CAMBIÓ</h4>' + CPER.filter(function (x) { return !x[1]; }).slice(0, a).map(function (x) { var e = x[0].split(' '); return ficha(e[0], e.slice(1).join(' ')); }).join('') + '</div><div class="ciudad"><h4>🟰 SIGUE IGUAL</h4>' + CPER.filter(function (x) { return x[1]; }).slice(0, b).map(function (x) { var e = x[0].split(' '); return ficha(e[0], e.slice(1).join(' ')); }).join('') + '</div></div>'; };
      return [{ vis: dos(0, 0), txt: 'CON EL TIEMPO, ALGUNAS COSAS <b>CAMBIAN</b> Y OTRAS <b>SIGUEN IGUAL</b>: ESO ES CAMBIO Y PERMANENCIA.' },
        { vis: dos(2, 0), txt: 'CAMBIARON EL TELÉFONO (' + CPER[0][2] + ') Y LA LUZ (' + CPER[1][2] + ').' },
        { vis: dos(4, 0), txt: 'TAMBIÉN CAMBIÓ LA FORMA DE VIAJAR Y DE ESCRIBIRNOS.' },
        { vis: dos(4, 2), txt: 'PERO HAY COSAS QUE <b>SIGUEN IGUAL</b>: SIEMPRE HUBO FAMILIAS Y LOS CHICOS SIEMPRE JUGARON CON AMIGOS.' },
        { vis: dos(4, 4), txt: 'TAMBIÉN SIGUE IGUAL QUE COMEMOS PAN Y FESTEJAMOS LOS CUMPLEAÑOS.' }]; });
  } };
  M.cambio_perm_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(CPER.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(CPER.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿CAMBIÓ O SIGUE IGUAL?', cajas: ['🔄 CAMBIÓ', '🟰 SIGUE IGUAL'], items: mezclar(it).map(function (x, i) { return { v: 'c' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // cómo viajamos a lo largo del tiempo
  var VIAJ = [['🐎', 'A CABALLO Y EN CARRETA', 'HACE MUCHÍSIMOS AÑOS', 'UN VIAJE LARGO DURABA SEMANAS'], ['🚂', 'EN TREN A VAPOR', 'DESPUÉS', 'EL TREN HIZO LOS VIAJES MÁS CORTOS'], ['🚗', 'EN AUTO Y COLECTIVO', 'MÁS TARDE', 'CADA FAMILIA PUDO VIAJAR CON MÁS LIBERTAD'], ['✈️', 'EN AVIÓN', 'AHORA', 'EN POCAS HORAS CRUZAMOS EL PAÍS']];
  M.viajar_tiempo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = VIAJ.map(function (q, k) { return { vis: '<div class="md-crece">' + VIAJ.slice(0, k + 1).map(function (x, j) { return '<span class="' + (j === k ? 'on' : '') + '">' + x[0] + '<b>' + x[2] + '</b></span>'; }).join('<i>➜</i>') + '</div>' + card(q[0] + ' ' + q[1]), txt: q[2] + ' SE VIAJABA <b>' + q[1] + '</b>: ' + q[3] + '.' }; });
      P[P.length - 1].txt = 'AHORA TAMBIÉN VIAJAMOS <b>EN AVIÓN</b>: EN POCAS HORAS CRUZAMOS EL PAÍS.';
      P.push({ vis: card('🔄 CAMBIÓ CÓMO VIAJAMOS · 🟰 SIGUE IGUAL QUE QUEREMOS VISITAR A LA FAMILIA'), txt: 'LA FORMA DE VIAJAR <b>CAMBIÓ</b>, PERO LAS GANAS DE VISITAR A LA FAMILIA <b>SIGUEN IGUAL</b>.' }); return P; });
  } };
  M.viajar_tiempo_x = { tipo: 'ejercicio', render: function (el, p, api) {
    ordenar(el, api, function () { return { cons: 'ORDENÁ CÓMO SE VIAJABA: DESDE HACE MUCHÍSIMOS AÑOS HASTA AHORA.', items: VIAJ.map(function (x) { return x[0] + ' ' + x[1]; }), bien: '¡MUY BIEN! DE LA CARRETA AL AVIÓN.' }; });
  } };

  // ============ ORDENAR EL TIEMPO (Sociales 1, misión 9): ayer, hoy y mañana; momentos del día; calendario escolar; momentos importantes; huellas del pasado; la foto vieja ============
  var AHM = [['AYER', '⬅️', 'YA PASÓ', [['FUI A LA PLAZA', '🌳'], ['JUGUÉ CON MI PRIMO', '⚽'], ['COMÍ FIDEOS', '🍝'], ['VISITÉ A LA ABUELA', '👵']]], ['HOY', '📍', 'ES AHORA', [['ESTOY EN LA ESCUELA', '🏫'], ['ESTOY LEYENDO UN CUENTO', '📖'], ['HOY HACE CALOR', '☀️'], ['ESTOY DIBUJANDO', '🖍️']]], ['MAÑANA', '➡️', 'TODAVÍA NO LLEGÓ', [['VOY A IR A UN CUMPLE', '🎂'], ['VOY A NADAR', '🏊'], ['VAMOS A VIAJAR', '🚌'], ['VOY A VER A MI TÍA', '👩']]]];
  function tres(k) { return '<div class="md-tira3">' + AHM.map(function (x, j) { return '<span class="' + (j === k ? 'on' : '') + '">' + x[1] + '<b>' + x[0] + '</b>' + (j <= k ? '<small>' + x[3][0][1] + ' ' + x[3][0][0] + '</small>' : '') + '</span>'; }).join('') + '</div>'; }
  M.ayer_hoy_man = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: tres(-1), txt: 'EL <b>TIEMPO</b> PASA: LAS COSAS OCURREN UNA DESPUÉS DE OTRA. SOFI NOS CUENTA SU SEMANA.' }];
      AHM.forEach(function (x, k) { P.push({ vis: tres(k), txt: '<b>' + x[0] + '</b> ' + x[2] + ': «' + x[3][0][0] + '».' }); });
      P.push({ vis: tres(2) + card('🔎 FUI → AYER · ESTOY → HOY · VOY A → MAÑANA'), txt: 'LAS PALABRAS NOS AYUDAN: «FUI» CUENTA LO QUE PASÓ, «ESTOY» LO DE AHORA Y «VOY A» LO QUE VENDRÁ.' });
      return P; });
  } };
  M.ayer_hoy_man_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = []; AHM.forEach(function (x, c) { mezclar(x[3].slice()).slice(0, 2).forEach(function (q) { it.push([q[1] + ' ' + q[0], c]); }); });
      return { tit: 'SOFI CUENTA. ¿AYER, HOY O MAÑANA?', cajas: AHM.map(function (x) { return x[1] + ' ' + x[0]; }), items: mezclar(it).map(function (x, i) { return { v: 'h' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // los momentos del día
  var MDIA = [['MAÑANA', '🌅', [['ME DESPIERTO Y DESAYUNO', '🥛'], ['VOY A LA ESCUELA', '🎒'], ['ME LAVO LA CARA', '🧼']]], ['TARDE', '☀️', [['ALMUERZO', '🍽️'], ['JUEGO EN LA PLAZA', '🛝'], ['TOMO LA MERIENDA', '🧃']]], ['NOCHE', '🌙', [['CENO CON MI FAMILIA', '🍲'], ['ME PONGO EL PIJAMA', '🛏️'], ['ESCUCHO UN CUENTO Y ME DUERMO', '😴']]]];
  M.mi_dia = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = MDIA.map(function (m, k) { return { vis: '<div class="md-tira3">' + MDIA.map(function (x, j) { return '<span class="' + (j === k ? 'on' : '') + '">' + x[1] + '<b>' + x[0] + '</b>' + (j <= k ? '<small>' + x[2].map(function (a) { return a[1]; }).join(' ') + '</small>' : '') + '</span>'; }).join('') + '</div>', txt: 'A LA <b>' + m[0] + '</b>: ' + m[2].map(function (a) { return a[0]; }).join(', ') + '.' }; });
      P.push({ vis: card('🌅 MAÑANA → ☀️ TARDE → 🌙 NOCHE'), txt: 'EL DÍA SE ORDENA EN TRES MOMENTOS Y SIEMPRE EN EL MISMO ORDEN: MAÑANA, TARDE Y NOCHE.' }); return P; });
  } };
  M.mi_dia_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = []; MDIA.forEach(function (x, c) { mezclar(x[2].slice()).slice(0, 2).forEach(function (q) { it.push([q[1] + ' ' + q[0], c]); }); });
      return { tit: '¿EN QUÉ MOMENTO DEL DÍA LO HACÉS?', cajas: MDIA.map(function (x) { return x[1] + ' ' + x[0]; }), items: mezclar(it).map(function (x, i) { return { v: 'd' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // el calendario escolar
  var DSEM = ['LUN', 'MAR', 'MIÉ', 'JUE', 'VIE', 'SÁB', 'DOM'];
  function calE(k, marca) { var h = '<div class="md-calE"><div class="cab">' + DSEM.map(function (d, i) { return '<b class="' + (i > 4 ? 'fin' : '') + '">' + d + '</b>'; }).join('') + '</div><div class="grid">';
    for (var d = 1; d <= 28; d++) { var c = (d - 1) % 7, cls = '', ic = '';
      if (k >= 1 && c <= 4) cls = 'esc'; if (k >= 1 && c > 4) cls = 'fin';
      if (k >= 2 && d === 10) { cls = 'fer'; ic = '🇦🇷'; } if (k >= 3 && d === 17) ic = '🎂'; if (k >= 4 && d >= 22) { cls = 'vac'; ic = d === 22 ? '🏖️' : ''; }
      if (marca === d) cls += ' marca';
      h += '<span class="' + cls + '">' + d + (ic ? '<i>' + ic + '</i>' : '') + '</span>'; }
    return h + '</div></div>'; }
  M.calendario_escolar = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [{ vis: calE(0), txt: 'UN <b>CALENDARIO</b> MUESTRA LOS DÍAS ORDENADOS EN SEMANAS. ESTA HOJA ES UN MES. EL AÑO TIENE <b>12 MESES</b>.' },
      { vis: calE(1), txt: 'DE <b>LUNES A VIERNES</b> (EN VERDE) HAY ESCUELA. EL <b>SÁBADO Y EL DOMINGO</b> (EN GRIS) DESCANSAMOS.' },
      { vis: calE(2), txt: 'EL DÍA 10 ES <b>FERIADO</b> 🇦🇷: RECORDAMOS UNA FECHA PATRIA Y NO HAY CLASES.' },
      { vis: calE(3), txt: 'EL DÍA 17 ANOTAMOS EL <b>CUMPLEAÑOS</b> DE UN COMPAÑERO 🎂.' },
      { vis: calE(4), txt: 'DESDE EL 22 EMPIEZAN LAS <b>VACACIONES</b> 🏖️. EL CALENDARIO ESCOLAR NOS AYUDA A ORGANIZARNOS.' }]; });
  } };
  M.calendario_escolar_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var opts = [3, 6, 10, 14, 21, 23, 15], d = opts[N.rot(opts.length, u)], c = (d - 1) % 7, hay = c <= 4 && d !== 10 && d < 22, por = d === 10 ? 'ES FERIADO' : d >= 22 ? 'SON VACACIONES' : c > 4 ? 'ES FIN DE SEMANA' : 'ES UN DÍA DE SEMANA';
      return { cons: 'MIRÁ EL CALENDARIO. EL DÍA <b>' + d + '</b> (' + DSEM[c] + '), ¿HAY ESCUELA?', html: calE(4, d), ops: ['SÍ, HAY ESCUELA', 'NO HAY ESCUELA'], ok: hay ? 'SÍ, HAY ESCUELA' : 'NO HAY ESCUELA', ayuda: 'VERDE: HAY CLASES. GRIS: FIN DE SEMANA. BANDERA: FERIADO. SOMBRILLA: VACACIONES.', bien: '¡SÍ! ' + por + '.' }; });
  } };

  // momentos importantes para la línea de tiempo
  var MIMP = [['👶 NACÍ', 1], ['🚶 DI MIS PRIMEROS PASOS', 1], ['👶 NACIÓ MI HERMANITO', 1], ['🎨 EMPECÉ EL JARDÍN', 1], ['🚲 APRENDÍ A ANDAR EN BICI', 1], ['✏️ EMPECÉ PRIMER GRADO', 1], ['🍝 UN MARTES COMÍ FIDEOS', 0], ['📺 MIRÉ DIBUJITOS', 0], ['🧦 ME PUSE MEDIAS AZULES', 0], ['🪥 ME LAVÉ LOS DIENTES', 0]];
  M.momentos_imp = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var imp = MIMP.filter(function (x) { return x[1]; }), lin = function (n) { return '<div class="md-crece">' + imp.slice(0, n).map(function (x) { var e = x[0].split(' '); return '<span>' + e[0] + '<b>' + e.slice(1).join(' ') + '</b></span>'; }).join('<i>➜</i>') + '</div>'; };
      return [{ vis: card('🍝 UN MARTES COMÍ FIDEOS', 'mal') + card('🚲 APRENDÍ A ANDAR EN BICI'), txt: 'PARA LA LÍNEA DE TIEMPO NO ANOTAMOS TODO: ELEGIMOS LOS <b>MOMENTOS IMPORTANTES</b>, LOS QUE CAMBIARON ALGO EN NUESTRA VIDA.' },
        { vis: lin(2), txt: 'TOMI ELIGE: CUANDO NACIÓ Y SUS PRIMEROS PASOS.' },
        { vis: lin(4), txt: 'DESPUÉS: CUANDO NACIÓ SU HERMANITO Y CUANDO EMPEZÓ EL JARDÍN.' },
        { vis: lin(6), txt: 'Y AL FINAL: LA BICI Y PRIMER GRADO. LOS PUSO <b>EN ORDEN</b>: A LA IZQUIERDA LO DE ANTES, A LA DERECHA LO DE AHORA.' }]; });
  } };
  M.momentos_imp_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(MIMP.filter(function (x) { return x[1]; })).slice(0, 3).concat(mezclar(MIMP.filter(function (x) { return !x[1]; })).slice(0, 3)); return { tit: '¿VA EN LA LÍNEA DE TIEMPO?', cajas: ['⭐ MOMENTO IMPORTANTE', '🔁 PASA TODOS LOS DÍAS'], items: mezclar(it).map(function (x, i) { return { v: 'm' + i, t: x[0], c: x[1] ? 0 : 1 }; }) }; }); otro(el);
  } };

  // huellas del pasado
  var HUE = [['📷', 'UNA FOTO VIEJA', 'QUIÉNES ESTABAN Y CÓMO SE VESTÍAN'], ['✉️', 'UNA CARTA', 'QUÉ LE CONTABA UNA PERSONA A OTRA'], ['🧸', 'UN JUGUETE ANTIGUO', 'CON QUÉ JUGABAN LOS CHICOS'], ['📻', 'UNA RADIO VIEJA', 'CÓMO SE ESCUCHABAN LAS NOTICIAS'], ['🏛️', 'UN EDIFICIO ANTIGUO', 'CÓMO SE CONSTRUÍA HACE AÑOS']];
  var HUEX = [['📷 FOTO DE LA ABUELA DE CHICA', 1], ['✉️ CARTA DEL BISABUELO', 1], ['🧸 MUÑECA DE TRAPO DE LA ABUELA', 1], ['📻 RADIO DE HACE MUCHOS AÑOS', 1], ['📱 MI CELULAR NUEVO', 0], ['🎒 MI MOCHILA DE ESTE AÑO', 0], ['🖍️ CRAYONES QUE COMPRÉ AYER', 0], ['👟 MIS ZAPATILLAS NUEVAS', 0]];
  M.huellas = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('h', 'Huella', HUE.map(function (h, i) { return [i, h[1]]; }), 0), function (o) { var h = HUE[+(o.h || 0)] || HUE[0];
      return [{ vis: '<div class="md-emo">🔍</div>', txt: 'UNA <b>HUELLA DEL PASADO</b> ES ALGO QUE QUEDÓ DE OTRA ÉPOCA Y NOS CUENTA CÓMO SE VIVÍA ANTES.' },
        { vis: '<div class="md-emo md-sepia">' + h[0] + '</div><p class="md-big">' + h[1] + '</p>', txt: 'MIRAMOS ' + h[1] + '.' },
        { vis: '<div class="md-emo md-sepia">' + h[0] + '</div>' + card('🔎 NOS CUENTA ' + h[2]), txt: 'NOS CUENTA <b>' + h[2] + '</b>.' },
        { vis: fila(HUE.map(function (x) { return ficha(x[0], x[1].replace(/^UN[A]? /, ''), x === h ? 'on' : ''); }).join('')), txt: 'FOTOS, CARTAS, JUGUETES Y OBJETOS VIEJOS SON HUELLAS. LAS GUARDAMOS Y LAS CUIDAMOS.' }]; });
  } };
  M.huellas_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(HUEX.filter(function (x) { return x[1]; })).slice(0, 3).concat(mezclar(HUEX.filter(function (x) { return !x[1]; })).slice(0, 3)); return { tit: '¿ES UNA HUELLA DEL PASADO?', cajas: ['🔍 SÍ, ES DE ANTES', '🆕 NO, ES DE AHORA'], items: mezclar(it).map(function (x, i) { return { v: 'u' + i, t: x[0], c: x[1] ? 0 : 1 }; }) }; }); otro(el);
  } };

  // leer una foto vieja
  function fotoVieja(k) { var s = rc(0, 0, 380, 240, '#F5F5F5') + rc(20, 15, 340, 210, '#D7CCC8', '#5D4037', 8) + '<g filter="url(#mdgris)">' + rc(30, 25, 320, 190, '#BCAAA4');
    s += rc(30, 160, 320, 55, '#8D6E63') + em(110, 140, '👧', 56) + '<g transform="translate(200,95)"><rect x="0" y="20" width="110" height="45" fill="#6D4C41" stroke="#3E2723" stroke-width="3"/><circle cx="25" cy="72" r="18" fill="none" stroke="#3E2723" stroke-width="5"/><circle cx="85" cy="72" r="18" fill="none" stroke="#3E2723" stroke-width="5"/></g>' + em(330, 60, '🌳', 40) + '</g>';
    s = '<defs><filter id="mdgris"><feColorMatrix type="saturate" values="0"/></filter></defs>' + s;
    var R = [[110, 220, 'QUIÉN: LA ABUELA DE CHICA'], [255, 92, 'DÓNDE: JUNTO A UNA CARRETA'], [190, 32, 'BLANCO Y NEGRO: ES VIEJA']];
    R.forEach(function (r, i) { if (k > i) s += rc(r[0] - 95, r[1] - 14, 190, 20, 'rgba(255,255,255,.9)', C.coral, 2) + tx(r[0], r[1], r[2], { a: 'middle', s: 10, w: 900, c: C.coral }); });
    return S(380, 240, s); }
  M.foto_vieja = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [{ vis: fotoVieja(0), txt: 'LA ABUELA NOS MUESTRA UNA <b>FOTO VIEJA</b>. LA MIRAMOS CON ATENCIÓN Y LE HACEMOS PREGUNTAS.' },
      { vis: fotoVieja(1), txt: '¿<b>QUIÉN</b> ESTÁ? LA ABUELA, CUANDO ERA UNA NENA.' },
      { vis: fotoVieja(2), txt: '¿<b>DÓNDE</b> ESTÁ? EN EL CAMPO, JUNTO A UNA CARRETA: ASÍ SE VIAJABA ANTES.' },
      { vis: fotoVieja(3), txt: '¿<b>CÓMO SABEMOS QUE ES VIEJA</b>? PORQUE ES EN BLANCO Y NEGRO Y APARECE UNA CARRETA.' }]; });
  } };
  var FVQ = [['¿QUIÉN ESTÁ EN LA FOTO?', 'LA ABUELA DE CHICA', ['EL PAPÁ DE GRANDE', 'UN BOMBERO']], ['¿JUNTO A QUÉ ESTÁ?', 'UNA CARRETA', ['UN AUTO', 'UN COLECTIVO']], ['¿DE QUÉ COLOR ES LA FOTO?', 'BLANCO Y NEGRO', ['MUY COLORIDA', 'TODA ROJA']], ['¿CÓMO SABEMOS QUE ES VIEJA?', 'ES EN BLANCO Y NEGRO Y HAY UNA CARRETA', ['TIENE UN CELULAR AL COSTADO', 'LA SACARON AYER CON EL CELULAR']]];
  M.foto_vieja_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = FVQ[N.rot(FVQ.length, u)]; return { cons: 'MIRÁ LA FOTO DE LA ABUELA. ' + q[0], html: fotoVieja(0), ops: mezclar([q[1]].concat(q[2])), ok: q[1], ayuda: 'MIRÁ BIEN: ¿QUIÉN APARECE, QUÉ HAY AL LADO Y DE QUÉ COLOR ES?', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };

  // ============ FIESTAS Y DERECHOS (Sociales 1, misión 10): fechas patrias, el acto, costumbres familiares, respetar costumbres, derechos, ser escuchados, repaso del año y el álbum final ============
  var FPAT = [['EL DÍA DE LA PATRIA', '🏛️', 'EL DÍA EN QUE SE FORMÓ EL PRIMER GOBIERNO PATRIO', 'LOS VECINOS SE JUNTARON EN LA PLAZA BAJO LA LLUVIA'], ['EL DÍA DE LA BANDERA', '🇦🇷', 'A MANUEL BELGRANO, QUE CREÓ NUESTRA BANDERA', 'BELGRANO LA HIZO CELESTE Y BLANCA'], ['EL DÍA DE LA INDEPENDENCIA', '📜', 'EL DÍA EN QUE EL PAÍS DECIDIÓ SER LIBRE', 'LOS REPRESENTANTES SE REUNIERON EN UNA CASA DE TUCUMÁN']];
  var FPATN = [['EL DÍA DE LA PATRIA', '🏛️', 'EL DÍA EN QUE NACIÓ NUESTRO PAÍS', 'LAS PERSONAS DECIDIERON GOBERNARSE SOLAS'], ['EL DÍA DE LA BANDERA', '🚩', 'A NUESTRA BANDERA Y A QUIEN LA CREÓ', 'LA BANDERA NOS REPRESENTA A TODOS'], ['EL DÍA DE LA INDEPENDENCIA', '📜', 'EL DÍA EN QUE EL PAÍS DECIDIÓ SER LIBRE', 'DESDE ESE DÍA NINGÚN OTRO PAÍS NOS GOBIERNA']];
  function fpat(p) { return p && p.neutro ? FPATN : FPAT; }
  M.fechas_patrias = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var FPAT = fpat(p);
    escena(el, sel('f', 'Fecha', FPAT.map(function (f, i) { return [i, f[0].replace(/^EL /, '')]; }), 0), function (o) { var f = FPAT[+(o.f || 0)] || FPAT[0];
      return [{ vis: '<div class="md-emo">' + (p && p.neutro ? '🎉' : '🇦🇷') + '</div>', txt: 'UNA <b>FECHA PATRIA</b> ES UN DÍA EN QUE RECORDAMOS ALGO IMPORTANTE QUE PASÓ EN NUESTRO PAÍS.' },
        { vis: '<div class="md-emo">' + f[1] + '</div><p class="md-big">' + f[0] + '</p>', txt: 'UNA DE ELLAS ES <b>' + f[0] + '</b>.' },
        { vis: '<div class="md-emo">' + f[1] + '</div>' + card('📖 RECORDAMOS ' + f[2]), txt: 'RECORDAMOS ' + f[2] + '. ' + f[3] + '.' },
        { vis: fila(FPAT.map(function (x) { return ficha(x[1], x[0].replace(/^EL DÍA DE LA /, ''), x === f ? 'on' : ''); }).join('')), txt: 'EN CADA FECHA PATRIA LA ESCUELA HACE UN <b>ACTO</b> PARA RECORDARLA TODOS JUNTOS.' }]; });
  } };
  M.fechas_patrias_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, FPAT = fpat(p);
    elegir(el, api, function () { var f = FPAT[N.rot(FPAT.length, u)]; return { cons: '¿QUÉ RECORDAMOS EN ' + f[0] + '?', html: '<div class="md-emo">' + f[1] + '</div>', ops: mezclar(FPAT.map(function (x) { return x[2]; })), ok: f[2], ayuda: p && p.neutro ? 'PATRIA: CUANDO NACIÓ EL PAÍS. BANDERA: NUESTRA BANDERA. INDEPENDENCIA: SER LIBRES.' : 'PATRIA: EL PRIMER GOBIERNO. BANDERA: BELGRANO. INDEPENDENCIA: SER LIBRES.', bien: '¡SÍ! ' + f[2] + '.' }; });
  } };

  // el acto escolar
  var ACTO = [['🧍', 'NOS FORMAMOS EN EL PATIO, EN SILENCIO'], ['🚩', 'ENTRAN LOS ABANDERADOS CON LA BANDERA'], ['🎶', 'CANTAMOS EL HIMNO DE PIE Y QUIETOS'], ['🎭', 'LOS CHICOS PRESENTAN BAILES, POESÍAS O TEATRO'], ['👏', 'AL TERMINAR, APLAUDIMOS CON RESPETO']];
  M.acto_escolar = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">🏫🚩</div>', txt: 'UN <b>ACTO</b> ES UNA REUNIÓN DE TODA LA ESCUELA PARA RECORDAR UNA FECHA PATRIA. ASÍ ES:' }];
      ACTO.forEach(function (q, k) { P.push({ vis: fila(ACTO.slice(0, k + 1).map(function (x, j) { return ficha(x[0], String(j + 1), j === k ? 'on' : ''); }).join('')) + card(q[0] + ' ' + q[1]), txt: (k + 1) + '. ' + q[1] + '.' }); });
      P.push({ vis: card('💙 EN EL ACTO HONRAMOS A LA PATRIA CON RESPETO'), txt: 'EL HIMNO Y LA BANDERA SON <b>SÍMBOLOS PATRIOS</b>: LOS RESPETAMOS PORQUE NOS REPRESENTAN A TODOS.' });
      return P; });
  } };
  var ACTQ = [['¿CÓMO ESTAMOS DURANTE EL HIMNO?', 'DE PIE Y QUIETOS', ['SENTADOS Y CHARLANDO', 'CORRIENDO POR EL PATIO']], ['¿QUIÉNES LLEVAN LA BANDERA?', 'LOS ABANDERADOS', ['LOS BOMBEROS', 'LOS CARTEROS']], ['¿QUÉ CANTAMOS EN EL ACTO?', 'EL HIMNO NACIONAL', ['EL FELIZ CUMPLEAÑOS', 'UNA CANCIÓN DE CUNA']], ['¿QUÉ HACEMOS CUANDO TERMINA UN BAILE?', 'APLAUDIMOS CON RESPETO', ['NOS VAMOS A CASA', 'GRITAMOS FUERTE']]];
  M.acto_escolar_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = ACTQ[N.rot(ACTQ.length, u)]; return { cons: 'EN EL ACTO: ' + q[0], html: '<div class="md-emo">🚩🎶</div>', ops: mezclar([q[1]].concat(q[2])), ok: q[1], ayuda: 'PENSÁ CÓMO NOS PORTAMOS EN UN ACTO: CON SILENCIO Y RESPETO.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };

  // costumbres de cada familia
  var COST = [['TOMI', 'SU CUMPLE', '🎂', 'COMEN TORTA Y LA ABUELA HACE EMPANADAS', 'CANTAN EL FELIZ CUMPLEAÑOS'], ['SOFI', 'EL FIN DE AÑO', '🎆', 'COMEN ASADO CON TODA LA FAMILIA', 'A LA MEDIANOCHE BRINDAN Y SE ABRAZAN'], ['ANA', 'LA FIESTA DE SU PUEBLO', '🎉', 'COMEN LOCRO Y CHIPÁ', 'BAILAN CHAMAMÉ EN LA PLAZA'], ['LUCAS', 'LOS DOMINGOS', '🍝', 'LA FAMILIA COME FIDEOS AMASADOS POR EL ABUELO', 'DESPUÉS JUEGAN A LAS CARTAS']];
  M.costumbres = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Familia de', COST.map(function (c, i) { return [i, c[0]]; }), 0), function (o) { var c = COST[+(o.c || 0)] || COST[0];
      return [{ vis: '<div class="md-emo">👨‍👩‍👧‍👦</div>', txt: 'UNA <b>COSTUMBRE</b> ES ALGO QUE UNA FAMILIA HACE SIEMPRE DE LA MISMA MANERA, AÑO TRAS AÑO.' },
        { vis: '<div class="md-emo">' + c[2] + '</div><p class="md-big">' + c[1] + '</p>', txt: 'LA FAMILIA DE ' + c[0] + ' FESTEJA <b>' + c[1] + '</b>.' },
        { vis: '<div class="md-emo">' + c[2] + '</div>' + card('🍽️ ' + c[3]), txt: c[3] + '.' },
        { vis: '<div class="md-emo">' + c[2] + '</div>' + card('🎶 ' + c[4]), txt: 'Y SIEMPRE ' + c[4] + '. ESA ES SU COSTUMBRE.' }]; });
  } };
  var COSTQ = [['TOMI CUENTA: «EN MI CUMPLE COMEMOS TORTA Y LA ABUELA HACE EMPANADAS». ¿QUÉ HACE LA ABUELA?', 'EMPANADAS', ['FIDEOS', 'UN ASADO']], ['SOFI CUENTA: «EN FIN DE AÑO COMEMOS ASADO Y A LA MEDIANOCHE NOS ABRAZAMOS». ¿QUÉ COMEN?', 'ASADO', ['EMPANADAS', 'LOCRO']], ['ANA CUENTA: «EN LA FIESTA DE MI PUEBLO BAILAMOS CHAMAMÉ». ¿QUÉ BAILAN?', 'CHAMAMÉ', ['TANGO', 'NADA']], ['LUCAS CUENTA: «LOS DOMINGOS EL ABUELO AMASA FIDEOS». ¿QUIÉN AMASA?', 'EL ABUELO', ['LA MAESTRA', 'EL CARTERO']]];
  M.costumbres_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = COSTQ[N.rot(COSTQ.length, u)]; return { cons: q[0], html: '<div class="md-emo">🎉</div>', ops: mezclar([q[1]].concat(q[2])), ok: q[1], ayuda: 'VOLVÉ A LEER LO QUE CONTÓ.', bien: '¡SÍ! ' + q[1] + '.' }; });
  } };

  // cada familia es distinta: respetamos las costumbres
  var RCOS = [['«¡QUÉ RICO DEBE SER EL LOCRO DE TU FAMILIA!»', 0], ['«CONTAME CÓMO FESTEJAN EN TU CASA»', 0], ['«EN MI CASA LO HACEMOS DISTINTO, ¡QUÉ LINDO CONOCER EL TUYO!»', 0], ['«PROBEMOS EL CHIPÁ QUE TRAJO ANA»', 0], ['«TU FIESTA ES FEA PORQUE NO ES COMO LA MÍA»', 1], ['«ESA COMIDA ES RARA, NO LA QUIERO NI VER»', 1], ['«SOLO MI FAMILIA FESTEJA BIEN»', 1], ['«NO BAILES ESO, ES DE OTRO LUGAR»', 1]];
  M.cada_familia = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { return [
      { vis: fila(COST.map(function (c) { return ficha(c[2], c[0]); }).join('')), txt: 'CADA FAMILIA TIENE SUS PROPIAS <b>COMIDAS, CANCIONES Y JUEGOS</b>.' },
      { vis: card('🍰 TOMI: TORTA Y EMPANADAS') + card('🍖 SOFI: ASADO'), txt: 'NO TODAS FESTEJAN IGUAL: ALGUNAS COMEN TORTA, OTRAS ASADO, OTRAS LOCRO.' },
      { vis: card('❌ «TU FIESTA ES FEA»', 'mal') + card('✅ «CONTAME CÓMO FESTEJAN EN TU CASA»'), txt: 'CUANDO ALGUIEN CUENTA SU COSTUMBRE, LA <b>RESPETAMOS</b> Y NOS INTERESAMOS POR CONOCERLA.' },
      { vis: card('🌈 TODAS LAS COSTUMBRES VALEN'), txt: 'QUE CADA FAMILIA SEA DISTINTA ES UNA RIQUEZA: APRENDEMOS DE TODAS.' }]; });
  } };
  M.cada_familia_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(RCOS.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(RCOS.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿RESPETA LAS COSTUMBRES DE OTRA FAMILIA?', cajas: ['✅ RESPETA', '❌ NO RESPETA'], items: mezclar(it).map(function (x, i) { return { v: 'k' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // los derechos de niñas y niños
  var DERC = [['🏫', 'IR A LA ESCUELA', 'APRENDER A LEER, ESCRIBIR Y MUCHO MÁS'], ['🏥', 'CUIDAR LA SALUD', 'QUE NOS VACUNEN Y NOS ATIENDAN SI ESTAMOS ENFERMOS'], ['⚽', 'JUGAR Y DESCANSAR', 'TENER TIEMPO PARA JUGAR CON AMIGOS'], ['🪪', 'TENER UN NOMBRE', 'TENER NOMBRE, APELLIDO Y DOCUMENTO'], ['🏠', 'VIVIR EN FAMILIA', 'QUE NOS QUIERAN Y NOS CUIDEN'], ['🗣️', 'OPINAR', 'DECIR LO QUE PENSAMOS Y QUE NOS ESCUCHEN']];
  var DERX = [['🏫 IR A LA ESCUELA', 0], ['⚽ JUGAR', 0], ['🏥 QUE ME ATIENDAN SI ESTOY ENFERMO', 0], ['🪪 TENER UN NOMBRE', 0], ['🗣️ OPINAR', 0], ['📱 TENER UN CELULAR', 1], ['🚲 TENER UNA BICI NUEVA', 1], ['🍭 COMER CARAMELOS TODOS LOS DÍAS', 1], ['🎮 TENER UN VIDEOJUEGO', 1]];
  M.derechos_chicos = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('d', 'Derecho a', DERC.map(function (d, i) { return [i, d[1]]; }), 0), function (o) { var d = DERC[+(o.d || 0)] || DERC[0];
      return [{ vis: '<div class="md-emo">🧒👧</div>', txt: 'UN <b>DERECHO</b> ES ALGO QUE TODOS LOS CHICOS NECESITAN PARA CRECER BIEN Y QUE NADIE LES PUEDE QUITAR.' },
        { vis: '<div class="md-emo">' + d[0] + '</div><p class="md-big">DERECHO A ' + d[1] + '</p>', txt: 'POR EJEMPLO, EL DERECHO A <b>' + d[1] + '</b>: ' + d[2] + '.' },
        { vis: fila(DERC.map(function (x) { return ficha(x[0], x[1], x === d ? 'on' : ''); }).join('')), txt: 'TODOS LOS CHICOS TIENEN <b>LOS MISMOS DERECHOS</b>, VIVAN DONDE VIVAN.' },
        { vis: card('✅ DERECHO: LO NECESITO PARA CRECER') + card('💭 DESEO: ME GUSTARÍA TENERLO (UN CELULAR, UNA BICI NUEVA)', 'mal'), txt: 'NO ES LO MISMO UN DERECHO QUE UN <b>DESEO</b>: TENER UN CELULAR ES ALGO QUE QUEREMOS, NO UN DERECHO.' }]; });
  } };
  M.derechos_chicos_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var it = mezclar(DERX.filter(function (x) { return !x[1]; })).slice(0, 3).concat(mezclar(DERX.filter(function (x) { return x[1]; })).slice(0, 3)); return { tit: '¿ES UN DERECHO O UN DESEO?', cajas: ['✅ DERECHO', '💭 DESEO'], items: mezclar(it).map(function (x, i) { return { v: 'd' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // derecho a opinar y ser escuchados: la ronda del aula
  var RONDA = [['🙋', 'EN LA RONDA, LA MAESTRA PREGUNTA: «¿A QUÉ JUGAMOS EN EL RECREO?»'], ['✋', 'SOFI LEVANTA LA MANO Y DICE SU IDEA: «A LA MANCHA»'], ['👂', 'TODOS LA ESCUCHAN SIN INTERRUMPIR'], ['💬', 'TOMI OPINA DISTINTO: «A LA SOGA». TAMBIÉN LO ESCUCHAN'], ['🤝', 'ENTRE TODOS DECIDEN: HOY MANCHA Y MAÑANA SOGA']];
  M.ser_escuchados = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = RONDA.map(function (q, k) { return { vis: fila(RONDA.slice(0, k + 1).map(function (x, j) { return ficha(x[0], String(j + 1), j === k ? 'on' : ''); }).join('')) + card(q[0] + ' ' + q[1]), txt: q[1] + '.' }; });
      P.push({ vis: card('🗣️ OPINAR + 👂 ESCUCHAR = 🤝 DECIDIR JUNTOS'), txt: 'TODOS TENEMOS DERECHO A <b>OPINAR</b> Y A <b>SER ESCUCHADOS</b>. Y TAMBIÉN TENEMOS QUE ESCUCHAR A LOS DEMÁS.' }); return P; });
  } };
  var SEX = [['EN LA RONDA, TODOS ESCUCHAN LA IDEA DE EMA', 1], ['LA MAESTRA LE PREGUNTA A JUAN QUÉ PIENSA', 1], ['LUCAS ESPERA SU TURNO Y DICE SU OPINIÓN', 1], ['CUANDO ANA HABLA, TODOS GRITAN Y NO LA DEJAN TERMINAR', 0], ['A TOMI LE DICEN: «VOS NO OPINES, SOS CHICO»', 0], ['NADIE ESCUCHA LO QUE PROPONE SOFI', 0]];
  M.ser_escuchados_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var q = SEX[N.rot(SEX.length, u)]; return { cons: q[0] + '. ¿SE RESPETA EL DERECHO A OPINAR Y SER ESCUCHADO?', html: '<div class="md-emo">🗣️👂</div>', ops: ['SÍ, SE RESPETA', 'NO SE RESPETA'], ok: q[1] ? 'SÍ, SE RESPETA' : 'NO SE RESPETA', ayuda: '¿LO DEJAN HABLAR Y LO ESCUCHAN?', bien: q[1] ? '¡SÍ! LO ESCUCHAN.' : '¡SÍ! NO LO ESTÁN ESCUCHANDO.' }; });
  } };

  // repaso del año de Sociales
  var RSOC = [['👨‍👩‍👧 MI FAMILIA', ['👵 LA ABUELA', '🏠 MI CASA', '🧹 LAS TAREAS DE LA CASA']], ['🏫 MI ESCUELA', ['👩‍🏫 LA MAESTRA', '📋 LAS NORMAS DEL AULA', '⚽ EL PATIO']], ['🏘️ MI BARRIO', ['🌳 LA PLAZA', '🗿 EL MONUMENTO', '🏥 EL CENTRO DE SALUD']], ['⏳ EL PASADO', ['📷 LA FOTO VIEJA', '☎️ EL TELÉFONO DE DISCO', '🏺 EL ANTIGUO EGIPTO']]];
  M.repaso_soc = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">📒</div>', txt: 'ESTE AÑO EN SOCIALES CONOCIMOS MUCHOS LUGARES Y PERSONAS. ¡LOS REPASAMOS!' }];
      RSOC.forEach(function (t, k) { var e = t[0].split(' '); P.push({ vis: fila(RSOC.slice(0, k + 1).map(function (x, j) { var f = x[0].split(' '); return ficha(f[0], f.slice(1).join(' '), j === k ? 'on' : ''); }).join('')) + card(t[1].join(' · ')), txt: 'EN <b>' + e.slice(1).join(' ') + '</b> VIMOS: ' + t[1].map(function (x) { return x.replace(/^\S+ /, ''); }).join(', ') + '.' }); });
      return P; });
  } };
  M.repaso_soc_x = { tipo: 'ejercicio', render: function (el, p, api) {
    cajas(el, api, function () { var ts = mezclar(RSOC.slice()).slice(0, 2), it = []; ts.forEach(function (t, c) { t[1].forEach(function (x) { it.push([x, c]); }); });
      return { tit: '¿DE QUÉ TEMA DEL AÑO ES?', cajas: ts.map(function (t) { return t[0]; }), items: mezclar(it).map(function (x, i) { return { v: 'q' + i, t: x[0], c: x[1] }; }) }; }); otro(el);
  } };

  // armamos el álbum del año
  var ALBF = [['🤔', 'ELIJO', 'ELIJO LOS TEMAS QUE MÁS ME GUSTARON'], ['🖍️', 'DIBUJO', 'HAGO UN DIBUJO PARA CADA PÁGINA'], ['✏️', 'ESCRIBO', 'ESCRIBO EL TÍTULO DE CADA PÁGINA'], ['📒', 'ORDENO', 'PONGO LAS PÁGINAS EN ORDEN Y ARMO LA TAPA'], ['🗣️', 'MUESTRO', 'LO MUESTRO A MIS COMPAÑEROS Y A MI FAMILIA']];
  M.album_final = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var P = [{ vis: '<div class="md-emo">📒✨</div>', txt: 'PARA CERRAR EL AÑO ARMAMOS UN <b>ÁLBUM</b>: UN LIBRO CON DIBUJOS DE TODO LO QUE APRENDIMOS.' }];
      ALBF.forEach(function (q, k) { P.push({ vis: fila(ALBF.slice(0, k + 1).map(function (x, j) { return ficha(x[0], x[1], j === k ? 'on' : ''); }).join('')), txt: (k + 1) + '. ' + q[2] + '.' }); });
      P.push({ vis: '<div class="md-album"><span>👨‍👩‍👧<b>1 · MI FAMILIA</b></span><span>🏘️<b>2 · MI BARRIO</b></span><span>🧒<b>3 · MIS DERECHOS</b></span></div>', txt: 'ASÍ QUEDÓ EL ÁLBUM DE SOFI: TRES PÁGINAS, UNA DESPUÉS DE OTRA.' });
      return P; });
  } };
  M.album_final_x = { tipo: 'ejercicio', render: function (el, p, api) {
    ordenar(el, api, function () { var i = Math.random() < .5 ? 0 : 1; return { cons: 'ORDENÁ LOS PASOS PARA ARMAR EL ÁLBUM: TOCÁ DESDE EL PRIMERO.', html: '<div class="md-emo">📒</div>', items: ALBF.slice(i, i + 4).map(function (x) { return x[0] + ' ' + x[1]; }), bien: '¡MUY BIEN! ¡A ARMAR TU ÁLBUM!' }; });
  } };

  var DIAS = ['LUNES', 'MARTES', 'MIÉRCOLES', 'JUEVES', 'VIERNES', 'SÁBADO', 'DOMINGO'];
  var MOM = [['🌅', 'MAÑANA', 'ME LEVANTO, DESAYUNO Y VOY A LA ESCUELA'], ['☀️', 'TARDE', 'ALMUERZO, JUEGO Y HAGO LA TAREA'], ['🌙', 'NOCHE', 'CENO, ME BAÑO Y ME VOY A DORMIR']];
  M.tiempo = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    if (p.modo === 'dia') { escena(el, '', function () { return MOM.map(function (m, k) { return { vis: '<div class="md-tira3">' + MOM.map(function (x, j) { return '<span class="' + (j === k ? 'on' : '') + '">' + x[0] + '<b>' + x[1] + '</b>' + (j <= k ? '<small>' + x[2] + '</small>' : '') + '</span>'; }).join('') + '</div>', txt: 'A LA <b>' + m[1] + '</b> ' + (p.may ? m[2] : m[2].toLowerCase()) + '.' + (k === 2 ? ' EL DÍA SE ORDENA EN MAÑANA, TARDE Y NOCHE.' : '') }; }); }); return; }
    escena(el, sel('h', 'Hoy es', DIAS.map(function (d, i) { return [i, d]; }), 2), function (o) { var h = +(o.h || 0), ay = (h + 6) % 7, ma = (h + 1) % 7, sem = function (m) { return '<div class="md-semana">' + DIAS.map(function (d, i) { var c = m[i] || ''; return '<span class="' + c + '"><b>' + d.slice(0, 3) + '</b>' + (c ? '<small>' + { hoy: 'HOY', ayer: 'AYER', man: 'MAÑANA' }[c] + '</small>' : '') + '</span>'; }).join('') + '</div>'; }, m = {};
      var P = [{ vis: sem({}), txt: 'LA <b>SEMANA</b> TIENE 7 DÍAS, SIEMPRE EN EL MISMO ORDEN. DESPUÉS DEL DOMINGO VUELVE EL LUNES.' }];
      m[h] = 'hoy'; P.push({ vis: sem(m), txt: '<b>HOY</b> ES ' + DIAS[h] + '.' }); m[ay] = 'ayer'; P.push({ vis: sem(m), txt: 'EL DÍA ANTERIOR FUE <b>AYER</b>: ' + DIAS[ay] + '.' }); m[ma] = 'man'; P.push({ vis: sem(m), txt: 'EL DÍA SIGUIENTE SERÁ <b>MAÑANA</b>: ' + DIAS[ma] + '.' }); return P; });
  } };
  M.tiempo_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var h = N.rot(7, u), q = pick([['AYER', 6], ['MAÑANA', 1]]), ok = DIAS[(h + q[1]) % 7]; return { cons: 'SI HOY ES <b>' + DIAS[h] + '</b>, ¿QUÉ DÍA ' + (q[0] === 'AYER' ? 'FUE AYER' : 'SERÁ MAÑANA') + '?', ops: mezclar([ok, DIAS[(h + 7 - q[1]) % 7], DIAS[(h + 2 * q[1] + 7) % 7]].filter(function (x, i, a) { return a.indexOf(x) === i; })), ok: ok, ayuda: 'RECORRÉ LA SEMANA: LUNES, MARTES, MIÉRCOLES, JUEVES, VIERNES, SÁBADO, DOMINGO.', bien: '¡SÍ! ' + ok + '.' }; });
  } };

  var INST = [['🏫', 'ESCUELA', 'ENSEÑA Y CUIDA A LOS CHICOS', 'MAESTRAS Y MAESTROS'], ['🏥', 'HOSPITAL', 'CUIDA LA SALUD Y CURA A LOS ENFERMOS', 'MÉDICOS Y ENFERMEROS'], ['🚒', 'CUARTEL DE BOMBEROS', 'APAGA INCENDIOS Y RESCATA PERSONAS', 'BOMBEROS'], ['👮', 'COMISARÍA', 'CUIDA LA SEGURIDAD', 'POLICÍAS'], ['🏛️', 'MUNICIPALIDAD', 'CUIDA LAS CALLES, PLAZAS Y LA LIMPIEZA', 'EL INTENDENTE Y LOS EMPLEADOS'], ['📚', 'BIBLIOTECA', 'PRESTA LIBROS Y GUARDA LA INFORMACIÓN', 'BIBLIOTECARIOS']];
  var SIT = [['TE DUELE MUCHO LA PANZA', 1], ['SE PRENDIÓ FUEGO UN PASTIZAL', 2], ['QUERÉS APRENDER A LEER', 0], ['HAY UN POZO ENORME EN LA CALLE', 4], ['NECESITÁS UN LIBRO DE DINOSAURIOS', 5], ['TE ROBARON LA BICICLETA', 3], ['UN GATO QUEDÓ ATRAPADO EN UN TECHO', 2]];
  M.instituciones = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var cal = function (n) { return '<div class="md-calle">' + INST.map(function (q, k) { return '<div class="' + (k < n ? (k === n - 1 ? 'on' : 'ya') : '') + '"><i>' + q[0] + '</i><b>' + q[1] + '</b></div>'; }).join('') + '</div>'; };
      return [{ vis: cal(0), txt: 'LAS <b>INSTITUCIONES</b> SON LUGARES ORGANIZADOS DONDE TRABAJAN PERSONAS PARA RESOLVER NECESIDADES DE TODOS.' }].concat(INST.map(function (q, k) { return { vis: cal(k + 1), txt: '<b>' + q[1] + '</b>: ' + q[2] + '. TRABAJAN ' + q[3] + '.' }; })); });
  } };
  M.instituciones_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}; elegir(el, api, function () { var s = SIT[N.rot(SIT.length, u)], ok = INST[s[1]]; return { cons: '<b>' + s[0] + '</b>. ¿A QUÉ INSTITUCIÓN RECURRIMOS?', ops: mezclar([ok].concat(mezclar(INST.filter(function (x) { return x !== ok; })).slice(0, 2))).map(function (x) { return x[0] + ' ' + x[1]; }), ok: ok[0] + ' ' + ok[1], bien: '¡SÍ! ' + ok[1] + ': ' + (p.may ? ok[2] : ok[2].toLowerCase()) + '.' }; }); } };

  // ================================================== INGLÉS ==================================================
  var VOC = { numbers: [['1', 'one', 'uno'], ['2', 'two', 'dos'], ['3', 'three', 'tres'], ['4', 'four', 'cuatro'], ['5', 'five', 'cinco'], ['6', 'six', 'seis'], ['7', 'seven', 'siete'], ['8', 'eight', 'ocho'], ['9', 'nine', 'nueve'], ['10', 'ten', 'diez']],
    colours: [['🔴', 'red', 'rojo'], ['🔵', 'blue', 'azul'], ['🟡', 'yellow', 'amarillo'], ['🟢', 'green', 'verde'], ['🟠', 'orange', 'naranja'], ['🟣', 'purple', 'violeta'], ['⚫', 'black', 'negro'], ['⚪', 'white', 'blanco']],
    family: [['👩', 'mum', 'mamá'], ['👨', 'dad', 'papá'], ['👧', 'sister', 'hermana'], ['👦', 'brother', 'hermano'], ['👵', 'grandma', 'abuela'], ['👴', 'grandpa', 'abuelo'], ['👶', 'baby', 'bebé']],
    body: [['🗣️', 'head', 'cabeza'], ['👀', 'eyes', 'ojos'], ['👃', 'nose', 'nariz'], ['👄', 'mouth', 'boca'], ['👂', 'ears', 'orejas'], ['✋', 'hands', 'manos'], ['🦶', 'feet', 'pies']],
    animals: [['🐶', 'dog', 'perro'], ['🐱', 'cat', 'gato'], ['🐦', 'bird', 'pájaro'], ['🐟', 'fish', 'pez'], ['🐴', 'horse', 'caballo'], ['🐮', 'cow', 'vaca'], ['🦆', 'duck', 'pato'], ['🐸', 'frog', 'rana']],
    food: [['🍎', 'apple', 'manzana'], ['🍌', 'banana', 'banana'], ['🍞', 'bread', 'pan'], ['🥛', 'milk', 'leche'], ['🧀', 'cheese', 'queso'], ['🥚', 'egg', 'huevo'], ['🍕', 'pizza', 'pizza'], ['🥕', 'carrot', 'zanahoria']],
    clothes: [['👕', 'T-shirt', 'remera'], ['👖', 'trousers', 'pantalón'], ['👗', 'dress', 'vestido'], ['👟', 'trainers', 'zapatillas'], ['🧢', 'cap', 'gorra'], ['🧦', 'socks', 'medias'], ['🧥', 'coat', 'abrigo']],
    house: [['🛏️', 'bedroom', 'dormitorio'], ['🛁', 'bathroom', 'baño'], ['🍳', 'kitchen', 'cocina'], ['🛋️', 'living room', 'living'], ['🌷', 'garden', 'jardín']],
    weather: [['☀️', 'sunny', 'soleado'], ['🌧️', 'rainy', 'lluvioso'], ['☁️', 'cloudy', 'nublado'], ['🌬️', 'windy', 'ventoso'], ['❄️', 'snowy', 'nevado']],
    feelings: [['😃', 'happy', 'contento'], ['😢', 'sad', 'triste'], ['😠', 'angry', 'enojado'], ['😨', 'scared', 'asustado'], ['😴', 'tired', 'cansado'], ['😋', 'hungry', 'con hambre']],
    places: [['🏫', 'school', 'escuela'], ['🌳', 'park', 'parque'], ['🏥', 'hospital', 'hospital'], ['🛒', 'supermarket', 'supermercado'], ['🎬', 'cinema', 'cine'], ['📚', 'library', 'biblioteca']],
    jobs: [['🧑‍⚕️', 'doctor', 'médico'], ['🧑‍🏫', 'teacher', 'docente'], ['🧑‍🚒', 'firefighter', 'bombero'], ['🧑‍🍳', 'chef', 'cocinero'], ['🧑‍🌾', 'farmer', 'granjero'], ['👮', 'police officer', 'policía']] };
  function oir(t) { return '<button type="button" class="md-oir" data-say="' + t + '">🔊</button>'; }
  function conOir(el) { if (el._oir) return; el._oir = 1; el.addEventListener('click', function (e) { var b = e.target.closest('[data-say]'); if (b) hablar(b.getAttribute('data-say'), true); }); }
  function fcard(q, on) { return '<div class="md-fc' + (on ? ' on' : '') + '"><i>' + q[0] + '</i><b>' + q[1] + '</b>' + oir(q[1]) + '<small>' + q[2] + '</small></div>'; }
  M.vocab = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var ks = Object.keys(VOC); conOir(el);
    escena(el, sel('s', 'Topic', ks.map(function (k) { return [k, k]; }), p.tema && VOC[p.tema] ? p.tema : ks[0]), function (o) { var L = VOC[o.s] || VOC.numbers, P = [], n = Math.ceil(L.length / 3);
      for (var k = 0; k < n; k++) { var g = L.slice(k * 3, k * 3 + 3); P.push({ vis: '<div class="md-fcs">' + g.map(function (q, j) { return fcard(q, true); }).join('') + '</div>', txt: g.map(function (q) { return '<b>' + q[1] + '</b> = ' + q[2]; }).join(' · ') + '. Tocá 🔊 y repetí.' }); }
      P.push({ vis: '<div class="md-fcs chico">' + L.map(function (q) { return fcard(q); }).join('') + '</div>', txt: 'Todas juntas. ¡Decilas en voz alta!' });
      return P; });
  } };
  M.vocab_x = { tipo: 'ejercicio', render: function (el, p, api) { var ks = p.tema && VOC[p.tema] ? [p.tema] : Object.keys(VOC), u = {}; conOir(el);
    elegir(el, api, function () { var L = VOC[pick(ks)], q = L[N.rot(L.length, u)], ops = mezclar([q].concat(mezclar(L.filter(function (x) { return x !== q; })).slice(0, 2)));
      if ((p.modo || pick(['escuchar', 'leer'])) === 'escuchar') { setTimeout(function () { hablar(q[1], true); }, 300); return { cons: 'Listen and tap. Escuchá y tocá el dibujo.', html: '<p class="md-big">' + oir(q[1]) + '</p>', ops: ops.map(function (x) { return x[0]; }), ok: q[0], ayuda: 'Volvé a tocar 🔊 y escuchá.', bien: 'Yes! ' + q[1] + ' = ' + q[2] + '.' }; }
      return { cons: 'Read and tap. Leé y tocá el dibujo.', html: '<p class="md-big">' + q[1] + '</p>', ops: ops.map(function (x) { return x[0]; }), ok: q[0], bien: 'Yes! ' + q[1] + ' = ' + q[2] + '.' }; });
  } };

  var NUMEN = ['twelve', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve'];
  var RUT = [['⏰', 'I get up', 7, 'me levanto'], ['🥣', 'I have breakfast', 8, 'desayuno'], ['🏫', 'I go to school', 9, 'voy a la escuela'], ['🍝', 'I have lunch', 12, 'almuerzo'], ['📝', 'I do my homework', 5, 'hago la tarea'], ['🍽️', 'I have dinner', 8, 'ceno'], ['🛏️', 'I go to bed', 9, 'me voy a dormir']];
  function reloj(h) { var a = (h % 12) / 12 * 2 * Math.PI, s = ci(60, 60, 52, '#fff', C.osc); for (var i = 1; i <= 12; i++) { var b = i / 12 * 2 * Math.PI; s += tx(60 + 40 * Math.sin(b), 64 - 40 * Math.cos(b), i, { a: 'middle', s: 11, w: 800 }); } return S(120, 120, s + ln(60, 60, 60 + 24 * Math.sin(a), 60 - 24 * Math.cos(a), C.osc, 5) + ln(60, 60, 60, 20, C.coral, 3) + ci(60, 60, 4, C.osc)); }
  M.rutina = { tipo: 'ejemplo', pasos: true, render: function (el, p) { conOir(el);
    escena(el, '', function () { return RUT.map(function (r) { var f = r[1] + ' at ' + NUMEN[r[2]] + " o'clock."; return { vis: '<div class="md-dos">' + reloj(r[2]) + '<div><div class="md-emo">' + r[0] + '</div><p class="md-big">' + f + ' ' + oir(f) + '</p></div></div>', txt: '<b>' + f + '</b> = ' + r[3] + ' a las ' + r[2] + '. La aguja corta marca la hora; la larga, en el 12: <b>o\'clock</b> (en punto).' }; }); });
  } };
  M.rutina_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    elegir(el, api, function () { var r = RUT[N.rot(RUT.length, u)], ok = 'at ' + NUMEN[r[2]] + " o'clock", otras = mezclar([1, 2, 3, 4, 6, 10, 11].filter(function (h) { return h !== r[2]; })).slice(0, 2); return { cons: 'What time? ¿A qué hora? <b>' + r[1] + '…</b> ' + r[0], html: '<div class="md-dos">' + reloj(r[2]) + '</div>', ops: mezclar([ok].concat(otras.map(function (h) { return 'at ' + NUMEN[h] + " o'clock"; }))), ok: ok, ayuda: 'Mirá la aguja corta.', bien: 'Yes! ' + r[1] + ' ' + ok + '.' }; });
  } };

  var FRASE = [['I', 'can', 'swim', '🏊', 'Yo sé nadar.'], ['I', 'like', 'apples', '🍎', 'Me gustan las manzanas.'], ['She', 'is', 'happy', '😃', 'Ella está contenta.'], ['He', 'has got', 'a dog', '🐶', 'Él tiene un perro.'], ['They', 'are playing', 'football', '⚽', 'Ellos están jugando al fútbol.'], ['I', "don't like", 'broccoli', '🥦', 'No me gusta el brócoli.'], ['We', 'went', 'to the beach', '🏖️', 'Fuimos a la playa.']];
  M.frase_en = { tipo: 'ejemplo', pasos: true, render: function (el, p) { conOir(el);
    escena(el, sel('f', 'Sentence', FRASE.map(function (f, i) { return [i, f.slice(0, 3).join(' ')]; }), 0), function (o) { var f = FRASE[+(o.f || 0)] || FRASE[0], ch = function (n) { return '<div class="md-pals en">' + ['quien', 'verbo', 'resto'].slice(0, n).map(function (c, k) { return '<span class="' + c + '">' + f[k] + '</span>'; }).join('') + '</div>'; }, all = f.slice(0, 3).join(' ') + '.';
      return [{ vis: '<div class="md-emo">' + f[3] + '</div>' + ch(1), txt: 'Primero, <b>quién</b>: ' + f[0] + '.' }, { vis: '<div class="md-emo">' + f[3] + '</div>' + ch(2), txt: 'Después, <b>qué hace o cómo está</b>: ' + f[1] + '.' }, { vis: '<div class="md-emo">' + f[3] + '</div>' + ch(3), txt: 'Y al final, el resto: ' + f[2] + '.' }, { vis: '<p class="md-big">' + all + ' ' + oir(all) + '</p>', txt: '<b>' + all + '</b> = ' + f[4] + ' En inglés el orden es casi siempre: quién + qué hace + el resto.' }]; });
  } };
  M.frase_en_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}; ordenar(el, api, function () { var f = FRASE[N.rot(FRASE.length, u)]; return { cons: 'Order the sentence. Ordená la oración: «' + f[4] + '»', html: '<div class="md-emo">' + f[3] + '</div>', items: f.slice(0, 3).join(' ').split(' '), ayuda: 'Quién + qué hace + el resto.', bien: 'Great! ' + f.slice(0, 3).join(' ') + '.' }; }); } };

  // ================================================== TECNOLOGÍA ==================================================
  var HER = [['🔨', 'MARTILLO', 'UNIR', 'CLAVAR CLAVOS EN LA MADERA', 'CUIDÁ LOS DEDOS: SOSTENÉ EL CLAVO CON UNA PINZA'], ['🪚', 'SERRUCHO', 'CORTAR', 'CORTAR MADERA', 'SUJETÁ LA MADERA Y CORTÁ CON CALMA'], ['✂️', 'TIJERA', 'CORTAR', 'CORTAR PAPEL, CARTÓN O TELA', 'PASALA CERRADA Y CON LAS PUNTAS HACIA ABAJO'], ['🪛', 'DESTORNILLADOR', 'UNIR', 'AJUSTAR O AFLOJAR TORNILLOS', 'ELEGÍ LA PUNTA DEL TAMAÑO DEL TORNILLO'], ['📏', 'REGLA', 'MEDIR', 'MEDIR Y MARCAR LÍNEAS RECTAS', 'APOYALA BIEN PLANA'], ['🪡', 'AGUJA', 'UNIR', 'COSER TELA', 'GUARDALA EN UN ALFILETERO'], ['🧽', 'LIJA', 'DAR TERMINACIÓN', 'ALISAR LA MADERA', 'LIJÁ A FAVOR DE LA VETA Y USÁ BARBIJO']];
  M.herramientas = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('h', 'Herramienta', HER.map(function (h, i) { return [i, h[1]]; }), 0), function (o) { var h = HER[+(o.h || 0)] || HER[0];
      return SC([{ vis: '<div class="md-emo">' + h[0] + '</div><p class="md-big">' + h[1] + '</p>', txt: 'LAS <b>HERRAMIENTAS</b> AYUDAN A NUESTRAS MANOS A HACER UN TRABAJO. ESTA ES EL/LA ' + h[1] + '.' }, { vis: '<div class="md-tira3"><span class="on">' + h[0] + '<b>' + h[1] + '</b></span><em>➜</em><span class="on">⚙️<b>' + h[2] + '</b><small>OPERACIÓN</small></span></div>', txt: 'SIRVE PARA LA OPERACIÓN DE <b>' + h[2] + '</b>: ' + h[3].toLowerCase() + '.' }, { vis: card('🦺 ' + h[4]), txt: 'CADA HERRAMIENTA TIENE SU FORMA SEGURA DE USARSE.' }]); });
  } };
  var TAREA = [['CLAVAR UNA TABLA', 0], ['CORTAR UN TABLÓN DE MADERA', 1], ['RECORTAR UNA FIGURA DE PAPEL', 2], ['AJUSTAR EL TORNILLO DE UNA SILLA', 3], ['MARCAR UNA LÍNEA DE 20 CM', 4], ['COSER UN BOTÓN', 5], ['ALISAR UNA MADERA ÁSPERA', 6]];
  M.herramientas_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}; elegir(el, api, function () { var t = TAREA[N.rot(TAREA.length, u)], ok = HER[t[1]]; return { cons: '¿QUÉ HERRAMIENTA USÁS PARA <b>' + t[0] + '</b>?', ops: mezclar([ok].concat(mezclar(HER.filter(function (x) { return x !== ok; })).slice(0, 2))).map(function (x) { return x[0] + ' ' + x[1]; }), ok: ok[0] + ' ' + ok[1], bien: '¡SÍ! ' + ok[1] + '.' }; }); } };

  var FAB = { mesa: ['MADERA', '🪑', [['📏', 'MEDIR Y MARCAR'], ['🪚', 'CORTAR LAS PIEZAS'], ['🧽', 'LIJAR'], ['🔨', 'UNIR LAS PIEZAS'], ['🖌️', 'PINTAR']]], remera: ['TELA', '👕', [['✏️', 'DIBUJAR EL MOLDE'], ['✂️', 'CORTAR LA TELA'], ['🪡', 'COSER LAS PARTES'], ['🎨', 'ESTAMPAR EL DIBUJO'], ['📦', 'DOBLAR Y EMBOLSAR']]], maceta: ['ARCILLA', '🪴', [['🤲', 'AMASAR LA ARCILLA'], ['🏺', 'DAR FORMA'], ['🌬️', 'DEJAR SECAR'], ['🔥', 'HORNEAR'], ['🖌️', 'PINTAR']]] };
  M.fabricar = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var ks = Object.keys(FAB);
    escena(el, sel('f', 'Objeto', ks.map(function (k) { return [k, k.toUpperCase()]; }), p.objeto && FAB[p.objeto] ? p.objeto : 'mesa'), function (o) { var f = FAB[o.f] || FAB.mesa, L = f[2], P = [];
      P.push({ vis: '<div class="md-tira3"><span class="on">📦<b>' + f[0] + '</b><small>INSUMO</small></span><em>➜ ? ➜</em><span>' + f[1] + '<b>' + o.f.toUpperCase() + '</b><small>PRODUCTO</small></span></div>', txt: 'PARTIMOS DEL <b>INSUMO</b> (' + f[0] + ') Y QUEREMOS LLEGAR AL <b>PRODUCTO</b>. EN EL MEDIO HAY UNA SECUENCIA DE OPERACIONES.' });
      L.forEach(function (q, k) { P.push({ vis: '<div class="md-ciclo linea">' + L.map(function (x, j) { return '<span class="' + (j <= k ? 'on' : '') + '"><i>' + (j <= k ? x[0] : '?') + '</i><b>' + (j <= k ? x[1] : '') + '</b></span>'; }).join('<em>➜</em>') + '</div>', txt: 'OPERACIÓN ' + (k + 1) + ': <b>' + q[1] + '</b>.' }); });
      P.push({ vis: '<div class="md-serie">' + L.map(function (x) { return '<span><i>🧑‍🔧</i><b>' + x[0] + '</b></span>'; }).join('') + '<em>' + f[1] + f[1] + f[1] + '</em></div>', txt: 'SI HAY QUE HACER MUCHOS, SE PRODUCE <b>EN SERIE</b>: CADA PERSONA HACE SIEMPRE LA MISMA OPERACIÓN Y LOS OBJETOS PASAN DE PUESTO EN PUESTO. EL ORDEN NO SE PUEDE CAMBIAR.' });
      return SC(P); });
  } };
  M.fabricar_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}, ks = Object.keys(FAB); ordenar(el, api, function () { var k = ks[N.rot(ks.length, u)], f = FAB[k]; return { cons: 'ORDENÁ LAS OPERACIONES PARA FABRICAR: ' + f[1] + ' ' + k.toUpperCase() + ' DE ' + f[0] + '.', items: f[2].map(function (q) { return q[0] + ' ' + q[1]; }), ayuda: '¿QUÉ HAY QUE HACER ANTES PARA PODER HACER LO SIGUIENTE?', bien: '¡PRODUCTO TERMINADO!' }; }); } };

  function rueda(cx, cy, r, n, rot, col) { var s = '', d = ''; for (var i = 0; i < n * 2; i++) { var a = rot + i * Math.PI / n, rr = i % 2 ? r : r + 8; d += (i ? 'L' : 'M') + N.r1(cx + rr * Math.cos(a)) + ',' + N.r1(cy + rr * Math.sin(a)) + ' L' + N.r1(cx + rr * Math.cos(a + Math.PI / n)) + ',' + N.r1(cy + rr * Math.sin(a + Math.PI / n)) + ' '; } return '<path d="' + d + 'Z" fill="' + col + '" stroke="' + C.osc + '" stroke-width="1.5"/>' + ci(cx, cy, 6, '#fff', C.osc); }
  function giro(cx, cy, r, hor) { return '<path d="M' + (cx - r) + ',' + (cy - r - 10) + ' A' + (r + 10) + ',' + (r + 10) + ' 0 0 ' + (hor ? 1 : 0) + ' ' + (cx + r) + ',' + (cy - r - 10) + '" fill="none" stroke="' + C.coral + '" stroke-width="3" ' + (hor ? 'marker-end' : 'marker-start') + '="url(#natfl)"/>'; }
  function engr(a, b, paso, polea) { var ra = a * 2.2, rb = b * 2.2, ax = 40 + ra + 10, bx = ax + ra + rb + (polea ? 60 : 8), cy = 120, s = '';
    if (polea) s += ln(ax, cy - ra, bx, cy - rb, C.osc, 4) + ln(ax, cy + ra, bx, cy + rb, C.osc, 4) + ci(ax, cy, ra, '#FFE082', C.osc) + ci(bx, cy, rb, '#90CAF9', C.osc) + ci(ax, cy, 5, '#fff', C.osc) + ci(bx, cy, 5, '#fff', C.osc);
    else s += rueda(ax, cy, ra, a, 0, '#FFE082') + rueda(bx, cy, rb, b, Math.PI / b, '#90CAF9');
    s += tx(ax, cy + ra + 26, 'A: ' + a + (polea ? ' cm' : ' dientes'), { a: 'middle', s: 11, w: 800 }) + tx(bx, cy + rb + 26, 'B: ' + b + (polea ? ' cm' : ' dientes'), { a: 'middle', s: 11, w: 800 });
    if (paso >= 1) s += giro(ax, cy, ra, true); if (paso >= 2) s += giro(bx, cy, rb, !!polea);
    return S(Math.max(470, bx + rb + 30), 280, s); }
  M.engranajes = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var po = p.modo === 'polea';
    escena(el, H.ctrl('a', po ? 'Polea A (cm)' : 'Dientes de A', po ? 8 : 10, po ? 20 : 24, 2, po ? 16 : 20) + H.ctrl('b', po ? 'Polea B (cm)' : 'Dientes de B', po ? 4 : 6, po ? 16 : 20, 2, po ? 8 : 10), function (o) { var a = +o.a, b = +o.b, v = Math.round(a / b * 100) / 100;
      return [{ vis: engr(a, b, 0, po), txt: po ? 'Dos <b>poleas</b> unidas por una <b>correa</b>. Movemos la A con una manivela.' : 'Dos <b>engranajes</b>: ruedas con dientes que encajan. Movemos el A con una manivela.' }, { vis: engr(a, b, 1, po), txt: 'El A gira en el sentido de las agujas del reloj.' }, { vis: engr(a, b, 2, po), txt: po ? 'Con correa, el B gira <b>en el mismo sentido</b>.' : 'Los dientes empujan al B, que gira <b>al revés</b>.' }, { vis: engr(a, b, 2, po), txt: 'Por cada vuelta del A, el B da ' + a + ' ÷ ' + b + ' = <b>' + String(v).replace('.', ',') + ' vueltas</b>. ' + (a > b ? 'La rueda chica gira más rápido.' : a < b ? 'La rueda grande gira más lento.' : 'Si son iguales, giran igual.') }]; });
  } };
  M.engranajes_x = { tipo: 'ejercicio', render: function (el, p, api) { var po = p.modo === 'polea';
    respuesta(el, api, function () { var b = pick([6, 8, 10, 12]), k = pick([2, 3]), a = b * k; return { cons: (po ? 'La polea A mide ' + a + ' cm y la B ' + b + ' cm.' : 'El engranaje A tiene ' + a + ' dientes y el B tiene ' + b + '.') + ' Si A da <b>1 vuelta</b>, ¿cuántas da B?', html: engr(a, b, 1, po), campos: [{ lab: 'Vueltas de B:', v: k }], ayuda: 'Dividí: ' + a + ' ÷ ' + b + '.', bien: '¡Bien! ' + a + ' ÷ ' + b + ' = ' + k + ' vueltas.' }; }); otro(el);
  } };

  var COMPU = [['⌨️', 'TECLADO', 0], ['🖱️', 'MOUSE', 0], ['🎙️', 'MICRÓFONO', 0], ['📷', 'CÁMARA', 0], ['🧠', 'PROCESADOR', 1], ['🖥️', 'PANTALLA', 2], ['🔊', 'PARLANTES', 2], ['🖨️', 'IMPRESORA', 2], ['💾', 'PENDRIVE', 3], ['🗄️', 'DISCO', 3]];
  var CAT = ['ENTRADA', 'PROCESO', 'SALIDA', 'ALMACENAMIENTO'];
  M.compu = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, '', function () { var box = function (n) { return '<div class="md-ipo">' + CAT.map(function (c, k) { return '<div class="' + (k < n ? 'on' : '') + '"><h4>' + c + '</h4>' + (k < n ? COMPU.filter(function (x) { return x[2] === k; }).map(function (x) { return ficha(x[0], x[1]); }).join('') : '') + '</div>' + (k < 2 ? '<em>➜</em>' : ''); }).join('') + '</div>'; };
      return SC([{ vis: box(0), txt: 'UNA COMPUTADORA HACE TRES COSAS: <b>RECIBE</b> DATOS, LOS <b>PROCESA</b> Y <b>MUESTRA</b> UN RESULTADO. ADEMÁS, LOS PUEDE <b>GUARDAR</b>.' }, { vis: box(1), txt: 'POR LOS <b>DISPOSITIVOS DE ENTRADA</b> LE DAMOS DATOS: ESCRIBIMOS, HACEMOS CLIC, HABLAMOS.' }, { vis: box(2), txt: 'EL <b>PROCESADOR</b> ES EL "CEREBRO": SIGUE LAS INSTRUCCIONES DE LOS PROGRAMAS.' }, { vis: box(3), txt: 'POR LOS <b>DISPOSITIVOS DE SALIDA</b> VEMOS, ESCUCHAMOS O IMPRIMIMOS EL RESULTADO.' }, { vis: box(4), txt: 'EN EL <b>ALMACENAMIENTO</b> SE GUARDAN LOS ARCHIVOS PARA USARLOS DESPUÉS.' }]); });
  } };
  M.compu_x = { tipo: 'ejercicio', render: function (el, p, api) { cajas(el, api, function () { var it = mezclar(COMPU.filter(function (x) { return x[2] !== 1; })).slice(0, 6); return { tit: '¿ES DE ENTRADA, DE SALIDA O DE ALMACENAMIENTO?', cajas: ['ENTRADA', 'SALIDA', 'ALMACENAMIENTO'], items: it.map(function (x, i) { return { v: 'c' + i, t: x[0] + ' ' + x[1], c: [0, null, 1, 2][x[2]] }; }) }; }); otro(el); } };

  // robot en grilla: niveles con inicio, meta, piedras y un programa que llega
  var MOV = { '⬆️': [0, -1], '⬇️': [0, 1], '➡️': [1, 0], '⬅️': [-1, 0] };
  var NIV = [{ r: [0, 4], m: [3, 4], pi: [], prog: ['➡️', '➡️', '➡️'] }, { r: [0, 4], m: [2, 1], pi: [[1, 4]], prog: ['⬆️', '⬆️', '⬆️', '➡️', '➡️'] }, { r: [0, 0], m: [4, 4], pi: [[2, 0], [2, 1], [2, 2]], prog: ['⬇️', '⬇️', '⬇️', '➡️', '➡️', '➡️', '➡️', '⬇️'] }, { r: [4, 4], m: [0, 2], pi: [[2, 2], [2, 3], [2, 4]], prog: ['⬆️', '⬆️', '⬆️', '⬅️', '⬅️', '⬅️', '⬅️', '⬇️'] }];
  function grilla(nv, pos, camino) { var s = ''; for (var i = 0; i < 5; i++) for (var j = 0; j < 5; j++) s += rc(10 + i * 52, 10 + j * 52, 48, 48, (camino || []).some(function (q) { return q[0] === i && q[1] === j; }) ? '#FFE082' : '#E3F2FD', C.gris, 6);
    nv.pi.forEach(function (q) { s += em(34 + q[0] * 52, 34 + q[1] * 52, '🪨', 26); }); s += em(34 + nv.m[0] * 52, 34 + nv.m[1] * 52, '⭐', 26) + em(34 + pos[0] * 52, 34 + pos[1] * 52, '🤖', 28); return S(272, 272, s); }
  function correr(nv, prog) { var p0 = nv.r.slice(), cam = [p0.slice()], ok = true; prog.forEach(function (f) { if (!ok) return; var d = MOV[f], q = [p0[0] + d[0], p0[1] + d[1]]; if (q[0] < 0 || q[0] > 4 || q[1] < 0 || q[1] > 4 || nv.pi.some(function (x) { return x[0] === q[0] && x[1] === q[1]; })) { ok = false; return; } p0 = q; cam.push(q.slice()); }); return { pos: p0, cam: cam, choca: !ok, llega: ok && p0[0] === nv.m[0] && p0[1] === nv.m[1] }; }
  M.robot = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('n', 'Nivel', NIV.map(function (_, i) { return [i, 'Nivel ' + (i + 1)]; }), 1), function (o) { var nv = NIV[+(o.n || 0)] || NIV[0], P = [{ vis: grilla(nv, nv.r) + '<div class="md-prog">' + nv.prog.map(function (f) { return '<span>' + f + '</span>'; }).join('') + '</div>', txt: 'El robot 🤖 tiene que llegar a la estrella ⭐ sin chocar las piedras 🪨. Le damos un <b>programa</b>: una lista de órdenes que sigue <b>una por una, en orden</b>.' }];
      nv.prog.forEach(function (f, k) { var r = correr(nv, nv.prog.slice(0, k + 1)); P.push({ vis: grilla(nv, r.pos, r.cam) + '<div class="md-prog">' + nv.prog.map(function (g, j) { return '<span class="' + (j === k ? 'on' : j < k ? 'ya' : '') + '">' + g + '</span>'; }).join('') + '</div>', txt: 'Orden ' + (k + 1) + ': ' + f + (k === nv.prog.length - 1 ? '. ¡Llegó! Si una orden estuviera mal o en otro lugar, el robot chocaría o se perdería: por eso el orden importa.' : '.') }); });
      return P; });
  } };
  M.robot_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {};
    H.ejercicio(el, api, '', function (c) { var nv = NIV[1 + N.rot(NIV.length - 1, u)], prog = []; el.querySelector('.lb-cons').innerHTML = 'Programá al robot 🤖 para que llegue a la estrella ⭐ sin chocar las piedras 🪨.';
      function pintar(r) { c.innerHTML = grilla(nv, r ? r.pos : nv.r, r ? r.cam : null) + '<div class="md-prog">' + (prog.map(function (f) { return '<span>' + f + '</span>'; }).join('') || '<em>Tocá las flechas para armar el programa.</em>') + '</div><div class="lb-banco">' + Object.keys(MOV).map(function (f) { return '<button type="button" class="lb-chip" data-f="' + f + '">' + f + '</button>'; }).join('') + '<button type="button" class="lb-chip" data-f="x">⌫ Borrar</button></div>'; }
      c.onclick = function (e) { var b = e.target.closest('[data-f]'); if (!b) return; var f = b.getAttribute('data-f'); if (f === 'x') prog.pop(); else if (prog.length < 14) prog.push(f); pintar(); }; pintar();
      return { comprobar: function () { if (!prog.length) return { ok: false, msg: 'Armá el programa con las flechas.' }; var r = correr(nv, prog); pintar(r); return r.llega ? { ok: true, msg: '¡Llegó! Tu programa tiene ' + prog.length + ' órdenes.' } : { ok: false, msg: r.choca ? '¡Chocó! Revisá la orden donde se frenó.' : 'No llegó a la estrella. Seguí el camino casilla por casilla.' }; },
        resolver: function () { prog = nv.prog.slice(); pintar(correr(nv, prog)); } }; }); otro(el);
  } };

  var CTRL = [['PUERTA AUTOMÁTICA', '🚪', ['👁️', 'SENSOR DE MOVIMIENTO', 'DETECTA SI SE ACERCA ALGUIEN'], ['🧠', 'CONTROLADOR', 'SI HAY ALGUIEN, ENTONCES ABRIR'], ['⚙️', 'MOTOR', 'ABRE LA PUERTA']], ['LUZ DE LA CALLE', '🏮', ['🌗', 'SENSOR DE LUZ', 'MIDE SI OSCURECIÓ'], ['🧠', 'CONTROLADOR', 'SI ES DE NOCHE, ENTONCES PRENDER'], ['💡', 'LÁMPARA', 'SE ENCIENDE']], ['RIEGO AUTOMÁTICO', '🌱', ['💧', 'SENSOR DE HUMEDAD', 'MIDE SI LA TIERRA ESTÁ SECA'], ['🧠', 'CONTROLADOR', 'SI ESTÁ SECA, ENTONCES REGAR'], ['🚿', 'BOMBA DE AGUA', 'RIEGA LAS PLANTAS']], ['AIRE ACONDICIONADO', '❄️', ['🌡️', 'TERMOSTATO', 'MIDE LA TEMPERATURA'], ['🧠', 'CONTROLADOR', 'SI HACE MÁS DE 24 °C, ENTONCES ENFRIAR'], ['🌀', 'VENTILADOR Y COMPRESOR', 'ENFRÍAN EL AIRE']]];
  M.control = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('s', 'Sistema', CTRL.map(function (c, i) { return [i, c[0]]; }), 0), function (o) { var c = CTRL[+(o.s || 0)] || CTRL[0], et = ['SENSOR', 'CONTROLADOR', 'ACTUADOR'], lazo = function (n, vuelve) { return '<div class="md-ipo lazo">' + [c[2], c[3], c[4]].map(function (q, k) { return '<div class="' + (k < n ? 'on' : '') + '"><h4>' + et[k] + '</h4>' + (k < n ? ficha(q[0], q[1]) + '<small>' + q[2] + '</small>' : '') + '</div>' + (k < 2 ? '<em>➜</em>' : ''); }).join('') + '</div>' + (vuelve ? '<p class="md-vuelve">↩️ VUELVE A MEDIR TODO EL TIEMPO</p>' : ''); };
      return [{ vis: '<div class="md-emo">' + c[1] + '</div><p class="md-big">' + c[0] + '</p>', txt: 'Un <b>artefacto que se controla solo</b>: nadie tiene que apretar un botón. ¿Cómo sabe qué hacer?' }, { vis: lazo(1), txt: 'El <b>sensor</b> mide algo del ambiente: ' + c[2][2].toLowerCase() + '.' }, { vis: lazo(2), txt: 'El <b>controlador</b> decide con una regla: <b>' + c[3][2].toLowerCase() + '</b>.' }, { vis: lazo(3), txt: 'El <b>actuador</b> hace la acción: ' + c[4][2].toLowerCase() + '.' }, { vis: lazo(3, true), txt: 'Y el sensor sigue midiendo: cuando la situación cambia, el controlador corrige. Eso es un <b>control automático</b>.' }]; });
  } };
  M.control_x = { tipo: 'ejercicio', render: function (el, p, api) { cajas(el, api, function () { var it = mezclar(CTRL.slice()).slice(0, 2), L = []; it.forEach(function (c, i) { [2, 4].forEach(function (k) { L.push({ v: 'c' + i + k, t: c[k][0] + ' ' + c[k][1] + ' (' + c[0].toLowerCase() + ')', c: k === 2 ? 0 : 1 }); }); }); L.push({ v: 'cc', t: '🧠 Regla: "si…, entonces…"', c: 2 }); return { tit: '¿Es sensor, actuador o controlador?', cajas: ['SENSOR (mide)', 'ACTUADOR (hace)', 'CONTROLADOR (decide)'], items: mezclar(L) }; }); otro(el); } };

  // ================================================== FORMACIÓN CIUDADANA ==================================================
  var EMO = [['😃', 'ALEGRÍA', 'TE INVITAN A JUGAR', 'GANAS DE SALTAR Y REÍR', 'COMPARTIRLA'], ['😢', 'TRISTEZA', 'SE PERDIÓ TU MASCOTA', 'GANAS DE LLORAR, EL PECHO PESADO', 'PEDIR UN ABRAZO Y CONTARLO'], ['😠', 'ENOJO', 'TE QUITAN UN JUGUETE SIN PEDIRLO', 'CALOR EN LA CARA Y LOS PUÑOS APRETADOS', 'RESPIRAR HONDO Y DECIR LO QUE TE PASA SIN LASTIMAR'], ['😨', 'MIEDO', 'HAY UNA TORMENTA FUERTE DE NOCHE', 'EL CORAZÓN LATE RÁPIDO', 'BUSCAR A UN ADULTO DE CONFIANZA'], ['😲', 'SORPRESA', 'TE ESPERAN CON UNA FIESTA', 'LOS OJOS MUY ABIERTOS', 'DISFRUTARLA'], ['😳', 'VERGÜENZA', 'TE EQUIVOCÁS AL LEER EN VOZ ALTA', 'LA CARA SE PONE COLORADA', 'RECORDAR QUE TODOS NOS EQUIVOCAMOS']];
  M.emociones = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('e', 'Emoción', EMO.map(function (e, i) { return [i, e[1]]; }), 0) + H.ctrl('i', 'Cuánta', 1, 3, 1, 2), function (o) { var e = EMO[+(o.e || 0)] || EMO[0], i = +o.i || 2, term = '<div class="md-term">' + [1, 2, 3].map(function (k) { return '<span class="' + (k <= i ? 'on' : '') + '"></span>'; }).join('') + '<b>' + ['UN POCO', 'BASTANTE', 'MUCHÍSIMA'][i - 1] + '</b></div>';
      return SC([{ vis: '<div class="md-emo">' + e[0] + '</div><p class="md-big">' + e[1] + '</p>', txt: 'LAS <b>EMOCIONES</b> SON LO QUE SENTIMOS POR DENTRO. TODAS SON VÁLIDAS. ESTA ES LA <b>' + e[1] + '</b>.' }, { vis: card('💭 ' + e[2]), txt: 'APARECE CUANDO PASA ALGO, POR EJEMPLO: ' + e[2].toLowerCase() + '.' }, { vis: card('🫀 ' + e[3]), txt: 'EL <b>CUERPO</b> TAMBIÉN LA SIENTE: ' + e[3].toLowerCase() + '.' }, { vis: '<div class="md-emo">' + e[0] + '</div>' + term, txt: 'EN EL <b>TERMÓMETRO</b> MEDIMOS CUÁNTA SENTIMOS. MOVÉ LA BARRA: NO ES LO MISMO UN POCO QUE MUCHÍSIMA.' }, { vis: card('🤝 ' + e[4]), txt: 'QUÉ PODEMOS HACER CON ELLA: <b>' + e[4].toLowerCase() + '</b>.' }]); });
  } };
  M.emociones_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}; elegir(el, api, function () { var e = EMO[N.rot(EMO.length, u)]; return { cons: '<b>' + e[2] + '</b>. ¿QUÉ EMOCIÓN PUEDE APARECER?', ops: mezclar([e].concat(mezclar(EMO.filter(function (x) { return x !== e; })).slice(0, 2))).map(function (x) { return x[0] + ' ' + x[1]; }), ok: e[0] + ' ' + e[1], bien: '¡SÍ! Y ESTÁ BIEN SENTIRLA. ¿QUÉ PODÉS HACER? ' + e[4] + '.' }; }); } };

  var NOR = [['🗣️', 'TODOS HABLAN A LA VEZ Y NADIE SE ENTIENDE', 'LEVANTAMOS LA MANO PARA HABLAR', 'ASÍ TODOS PUEDEN OPINAR Y ESCUCHARSE'], ['⚽', 'SIEMPRE JUEGAN LOS MISMOS CON LA PELOTA', 'TURNAMOS LA PELOTA EN LOS RECREOS', 'ASÍ TODOS PUEDEN JUGAR'], ['🗑️', 'EL AULA QUEDA LLENA DE PAPELES', 'CADA UNO JUNTA LO QUE USÓ', 'ASÍ EL AULA ESTÁ LIMPIA PARA TODOS'], ['🖍️', 'SE PIERDEN LOS MATERIALES COMPARTIDOS', 'DEVOLVEMOS LO QUE PEDIMOS PRESTADO', 'ASÍ LOS MATERIALES DURAN']];
  var ACC = [['ESPERA SU TURNO PARA HABLAR', 0], ['DEVUELVE LA TIJERA QUE PIDIÓ', 0], ['JUNTA SUS PAPELES DEL PISO', 0], ['INVITA A JUGAR A UN COMPAÑERO NUEVO', 0], ['GRITA ENCIMA DE LOS DEMÁS', 1], ['SE QUEDA CON LA PELOTA TODO EL RECREO', 1], ['RAYA LOS LIBROS DE LA BIBLIOTECA', 1], ['SE BURLA DE UN COMPAÑERO', 1]];
  M.normas = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('n', 'Situación', NOR.map(function (n, i) { return [i, n[1]]; }), 0), function (o) { var n = NOR[+(o.n || 0)] || NOR[0];
      return SC([{ vis: '<div class="md-emo">' + n[0] + '</div>' + card('😟 ' + n[1]), txt: 'EN EL GRUPO HAY UN <b>PROBLEMA</b>: ' + n[1].toLowerCase() + '.' }, { vis: card('🤝 ACUERDO: ' + n[2], 'md-regla'), txt: 'ENTRE TODOS ARMAMOS UN <b>ACUERDO</b> (UNA NORMA): ' + n[2].toLowerCase() + '.' }, { vis: card('✅ ' + n[3]), txt: '¿PARA QUÉ SIRVE? ' + n[3].toLowerCase() + '. LAS NORMAS NOS CUIDAN A TODOS.' }, { vis: card('🔁 SI UN ACUERDO NO FUNCIONA, LO CONVERSAMOS Y LO CAMBIAMOS ENTRE TODOS.'), txt: 'LAS NORMAS DEL GRUPO SE PUEDEN <b>REVISAR</b>: LAS DECIDIMOS JUNTOS.' }]); });
  } };
  M.normas_x = { tipo: 'ejercicio', render: function (el, p, api) { cajas(el, api, function () { var it = mezclar(ACC.filter(function (a) { return !a[1]; })).slice(0, 3).concat(mezclar(ACC.filter(function (a) { return a[1]; })).slice(0, 3)); return { tit: '¿RESPETA LOS ACUERDOS DE CONVIVENCIA?', cajas: ['✅ RESPETA', '❌ NO RESPETA'], items: mezclar(it).map(function (a, i) { return { v: 'n' + i, t: a[0], c: a[1] }; }) }; }); otro(el); } };

  var CONF = [['DOS COMPAÑEROS QUIEREN LA MISMA HAMACA', 'ESTOY ENOJADO PORQUE YO LLEGUÉ PRIMERO', 'ÉL TAMBIÉN TIENE GANAS DE HAMACARSE', 'NOS TURNAMOS: 5 MINUTOS CADA UNO', ['LO EMPUJO PARA SACARLO', 'ME VOY Y NO LE HABLO MÁS']], ['TE DEJARON AFUERA DE UN JUEGO', 'ME SIENTO TRISTE Y SOLO', 'TAL VEZ NO SE DIERON CUENTA', 'LES PREGUNTO SI PUEDO JUGAR O PROPONGO OTRO JUEGO', ['LES ARRUINO EL JUEGO', 'ME QUEDO CALLADO TODO EL RECREO']], ['TU AMIGA ROMPIÓ TU LÁPIZ SIN QUERER', 'ME ENOJÉ PORQUE ERA MI PREFERIDO', 'ELLA ESTÁ PREOCUPADA Y FUE SIN QUERER', 'LE DIGO CÓMO ME SIENTO Y BUSCAMOS UNA SOLUCIÓN JUNTAS', ['LE ROMPO ALGO SUYO', 'LE GRITO DELANTE DE TODOS']]];
  M.conflictos = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('c', 'Situación', CONF.map(function (c, i) { return [i, c[0]]; }), 0), function (o) { var c = CONF[+(o.c || 0)] || CONF[0], sem = function (k) { return '<div class="md-sem">' + [['🔴', 'PARO'], ['🟡', 'PIENSO'], ['🟢', 'ACTÚO']].map(function (x, j) { return '<span class="' + (j === k ? 'on' : '') + '"><i>' + x[0] + '</i><b>' + x[1] + '</b></span>'; }).join('') + '</div>'; };
      return SC([{ vis: card('⚡ ' + c[0]), txt: 'UN <b>CONFLICTO</b> ES CUANDO DOS PERSONAS QUIEREN O PIENSAN COSAS DISTINTAS. ES NORMAL: LO IMPORTANTE ES CÓMO LO RESOLVEMOS.' }, { vis: sem(0) + card('😤 ' + c[1]), txt: '🔴 <b>PARO</b>: ME CALMO Y RESPIRO. RECONOZCO LO QUE SIENTO.' }, { vis: sem(1) + card('🤔 ' + c[2]), txt: '🟡 <b>PIENSO</b>: ¿QUÉ PASÓ? ¿QUÉ SIENTE EL OTRO? ¿QUÉ PODEMOS HACER?' }, { vis: sem(2) + card('🤝 ' + c[3], 'md-regla'), txt: '🟢 <b>ACTÚO</b>: ELIJO UNA SOLUCIÓN QUE SEA BUENA PARA LOS DOS. SI NO PODEMOS SOLOS, PEDIMOS AYUDA A UN ADULTO.' }]); });
  } };
  M.conflictos_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}; elegir(el, api, function () { var c = CONF[N.rot(CONF.length, u)]; return { cons: '<b>' + c[0] + '</b>. ¿CUÁL ES LA MEJOR SOLUCIÓN?', ops: mezclar([c[3]].concat(c[4])), ok: c[3], ayuda: 'PENSÁ EN EL SEMÁFORO: ¿QUÉ SOLUCIÓN ES BUENA PARA LOS DOS?', bien: '¡SÍ! ES UNA SOLUCIÓN QUE CUIDA A LOS DOS.' }; }); } };

  var DER = [['🏫', 'EDUCACIÓN', 'IR A LA ESCUELA Y APRENDER', 'SOFÍA VA TODOS LOS DÍAS A LA ESCUELA', 'LA FAMILIA Y EL ESTADO'], ['🏥', 'SALUD', 'SER ATENDIDO SI ESTÁ ENFERMO Y RECIBIR VACUNAS', 'A JUAN LO VACUNAN EN EL CENTRO DE SALUD', 'LA FAMILIA Y EL ESTADO'], ['⚽', 'JUEGO', 'JUGAR Y DESCANSAR', 'LOS CHICOS JUEGAN EN LA PLAZA DEL BARRIO', 'LA FAMILIA Y LA COMUNIDAD'], ['🪪', 'IDENTIDAD', 'TENER UN NOMBRE, UN DOCUMENTO Y UNA NACIONALIDAD', 'AL NACER, A TOMÁS LO ANOTAN CON SU NOMBRE', 'LA FAMILIA Y EL ESTADO'], ['👨‍👩‍👧', 'FAMILIA', 'VIVIR CON UNA FAMILIA QUE LO CUIDE Y LO QUIERA', 'LUCÍA VIVE CON SU ABUELA, QUE LA CUIDA', 'LA FAMILIA Y EL ESTADO'], ['🗣️', 'OPINAR', 'EXPRESAR LO QUE PIENSA Y SER ESCUCHADO', 'EN LA ESCUELA VOTAN QUÉ JUEGO HACER EN EL ACTO', 'LOS ADULTOS QUE LO RODEAN'], ['🛡️', 'PROTECCIÓN', 'SER CUIDADO DE LA VIOLENCIA Y LOS MALTRATOS', 'UNA MAESTRA AYUDA A UN ALUMNO QUE LO MOLESTAN', 'TODOS LOS ADULTOS Y EL ESTADO']];
  M.derechos = { tipo: 'ejemplo', pasos: true, render: function (el, p) {
    escena(el, sel('d', 'Derecho', DER.map(function (d, i) { return [i, d[1]]; }), 0), function (o) { var d = DER[+(o.d || 0)] || DER[0];
      return SC([{ vis: '<div class="md-emo">' + d[0] + '</div><p class="md-big">DERECHO A ' + (d[1] === 'JUEGO' ? 'EL JUEGO' : d[1] === 'OPINAR' ? 'OPINAR' : 'LA ' + d[1]) + '</p>', txt: 'TODOS LOS CHICOS Y CHICAS TIENEN <b>DERECHOS</b>: COSAS QUE NECESITAN PARA CRECER BIEN Y QUE NADIE LES PUEDE QUITAR.' }, { vis: card('📜 ' + d[2]), txt: 'ESTE DERECHO DICE QUE PUEDEN <b>' + d[2].toLowerCase() + '</b>.' }, { vis: card('✅ ' + d[3], 'md-regla'), txt: 'UN EJEMPLO DE ESTE DERECHO CUMPLIDO: ' + d[3].toLowerCase() + '.' }, { vis: card('🛡️ ¿QUIÉN LO CUIDA? ' + d[4]), txt: 'LOS ADULTOS TIENEN LA <b>RESPONSABILIDAD</b> DE QUE SE CUMPLA: ' + d[4].toLowerCase() + '.' }]); });
  } };
  M.derechos_x = { tipo: 'ejercicio', render: function (el, p, api) { var u = {}; elegir(el, api, function () { var d = DER[N.rot(DER.length, u)]; return { cons: '<b>' + d[3] + '</b>. ¿QUÉ DERECHO SE CUMPLE?', ops: mezclar([d].concat(mezclar(DER.filter(function (x) { return x !== d; })).slice(0, 2))).map(function (x) { return x[0] + ' ' + x[1]; }), ok: d[0] + ' ' + d[1], bien: '¡SÍ! DERECHO A ' + d[1] + '.' }; }); } };


  // ============ MODO MEDIO para los motores de secundaria que sirven en 4.º a 6.º (p.medio: true) ============
  // Letra y dibujo más grandes, y cada palabra técnica lleva al lado, la primera vez, su explicación en palabras simples.
  var GLOSA = { 'membrana plasmática': 'la "piel" que rodea la célula', 'célula': 'la parte más chiquita de un ser vivo', 'membrana': 'la "piel" que rodea la célula', 'núcleo': 'el centro que guarda la información', 'citoplasma': 'el líquido de adentro de la célula', 'cloroplastos': 'donde la planta usa la luz para fabricar su alimento', 'mitocondrias': 'donde la célula saca energía de los alimentos',
    'fotosíntesis': 'cómo la planta fabrica su alimento con luz, agua y aire', 'clorofila': 'lo que hace verdes a las hojas', 'savia': 'el líquido que circula por la planta', 'estomas': 'agujeritos de las hojas', 'polinización': 'cuando el polen pasa de una flor a otra', 'germinación': 'cuando la semilla empieza a crecer',
    'productores': 'los que fabrican su alimento, como las plantas', 'consumidores': 'los que comen a otros seres vivos', 'descomponedores': 'hongos y bacterias que deshacen los restos', 'herbívoro': 'come plantas', 'carnívoro': 'come otros animales', 'omnívoro': 'come de todo', 'ecosistema': 'un lugar con sus seres vivos y todo lo que los rodea', 'hábitat': 'el lugar donde vive un ser vivo',
    'digestión': 'cómo el cuerpo deshace la comida', 'nutrientes': 'lo que el cuerpo aprovecha de los alimentos', 'esófago': 'el tubo que lleva la comida al estómago', 'intestino': 'el tubo largo donde se absorben los nutrientes', 'absorción': 'cuando los nutrientes pasan a la sangre', 'alvéolos': 'bolsitas de los pulmones donde entra el oxígeno', 'oxígeno': 'el gas del aire que necesitamos para vivir', 'arterias': 'los caños que llevan la sangre desde el corazón', 'venas': 'los caños que traen la sangre al corazón',
    'partículas': 'pedacitos muy chiquitos que forman todo', 'sólido': 'tiene forma propia', 'líquido': 'toma la forma del recipiente', 'gaseoso': 'se expande y ocupa todo el lugar', 'fusión': 'pasar de sólido a líquido', 'evaporación': 'pasar de líquido a gas', 'condensación': 'pasar de gas a líquido', 'solidificación': 'pasar de líquido a sólido',
    'mezcla': 'dos o más materiales juntos', 'heterogénea': 'se ven las partes distintas', 'homogénea': 'no se ven las partes', 'filtración': 'separar con un filtro, como un colador fino', 'decantación': 'dejar quieto para que lo pesado baje', 'tamización': 'separar con un colador', 'solución': 'una mezcla donde algo se disolvió', 'densidad': 'cuánta materia hay en un lugar: si algo flota o se hunde',
    'circuito': 'un camino cerrado por donde pasa la electricidad', 'conductor': 'deja pasar la electricidad', 'aislante': 'no deja pasar la electricidad', 'pila': 'da la energía eléctrica', 'magnetismo': 'la fuerza de los imanes', 'polos': 'las puntas del imán, norte y sur', 'fuerza': 'un empujón o un tirón', 'rozamiento': 'la fuerza que frena cuando algo roza', 'gravedad': 'la fuerza que nos atrae hacia la Tierra', 'energía': 'lo que permite que las cosas se muevan, calienten o funcionen',
    'temperatura': 'qué tan caliente o frío está algo', 'reflexión': 'cuando la luz rebota', 'refracción': 'cuando la luz se dobla al pasar de un material a otro', 'opaco': 'no deja pasar la luz', 'translúcido': 'deja pasar un poco de luz', 'órbita': 'el camino que recorre alrededor de otro astro', 'rotación': 'el giro sobre sí misma: el día y la noche', 'traslación': 'la vuelta alrededor del Sol: el año', 'fases': 'las formas en que vemos iluminada la Luna',
    'latitud': 'qué tan al norte o al sur está un lugar', 'longitud': 'qué tan al este o al oeste está un lugar', 'meridiano': 'línea imaginaria de polo a polo', 'paralelo': 'línea imaginaria que da la vuelta a la Tierra', 'ecuador': 'la línea del medio de la Tierra', 'escala': 'cuántas veces más chico es el mapa que la realidad', 'materia prima': 'lo que se saca de la naturaleza para fabricar', 'insumo': 'lo que se usa para fabricar algo', 'década': '10 años', 'siglo': '100 años', 'cronología': 'el orden en el tiempo',
    'sustantivo': 'palabra que nombra', 'adjetivo': 'palabra que dice cómo es', 'verbo': 'palabra que dice qué se hace', 'sujeto': 'de quién se habla', 'predicado': 'lo que se dice del sujeto', 'núcleo del sujeto': 'la palabra más importante del sujeto', 'sílaba tónica': 'la que suena más fuerte', 'aguda': 'suena fuerte la última sílaba', 'grave': 'suena fuerte la anteúltima sílaba', 'esdrújula': 'suena fuerte la antepenúltima sílaba', 'conector': 'palabra que une ideas, como "pero" o "porque"', 'diptongo': 'dos vocales juntas en la misma sílaba', 'hiato': 'dos vocales juntas en sílabas distintas' };
  var CLAVES = Object.keys(GLOSA).sort(function (a, b) { return b.length - a.length; });
  var REG = new RegExp('(^|[^a-záéíóúñü])(' + CLAVES.map(function (k) { return k.replace(/ /g, '\\s'); }).join('|') + ')(?![a-záéíóúñü])', 'i');
  function glosar(root, vistas) { var tw = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), nn, L = []; while ((nn = tw.nextNode())) if (!nn.parentNode.closest('.md-glo,select,option,button,svg')) L.push(nn);
    L.forEach(function (t) { var m = REG.exec(t.nodeValue); if (!m) return; var k = m[2].toLowerCase().replace(/\s+/g, ' '); if (vistas[k]) return; vistas[k] = 1; var i = m.index + m[1].length, a = t.splitText(i), b = a.splitText(m[2].length), sp = document.createElement('span'); sp.className = 'md-glo'; sp.textContent = a.nodeValue; sp.setAttribute('data-glo', GLOSA[k]); var sm = document.createElement('small'); sm.textContent = ' (' + GLOSA[k] + ')'; sp.appendChild(sm); a.parentNode.replaceChild(sp, a); }); }
  function modoMedio(nombre) { var m = M[nombre]; if (!m || m._medio) return; var r = m.render; m._medio = true;
    m.render = function (el, p, api) { var out = r.apply(this, arguments); if (p && p.medio) { el.classList.add('lb-medio'); var f = function () { [].forEach.call(el.querySelectorAll('.lb-pp-txt,.lb-cons'), function (x) { glosar(x, x._v || (x._v = {})); }); };
        f(); if (window.MutationObserver) { var obs = new MutationObserver(function () { obs.disconnect(); f(); obs.observe(el, { childList: true, subtree: true }); }); obs.observe(el, { childList: true, subtree: true }); } } return out; }; }
  var PARA_MEDIO = ['partes', 'partes_x', 'ciclo', 'ciclo_x', 'red_trofica', 'red_trofica_x', 'recorrido', 'recorrido_x', 'clave', 'clave_x', 'plato', 'plato_x', 'particulas', 'particulas_x', 'mezclas', 'mezclas_x', 'densidad', 'densidad_x', 'instrumento', 'instrumento_x', 'grafico', 'grafico_x', 'experimento', 'experimento_x',
    'circuito', 'circuito_x', 'fuerzas', 'fuerzas_x', 'palanca', 'palanca_x', 'energia', 'energia_x', 'luz', 'luz_x', 'calor', 'calor_x', 'iman', 'iman_x', 'tierra_luna', 'tierra_luna_x', 'sistema_solar', 'sistema_solar_x', 'linea_historica', 'linea_historica_x', 'coordenadas', 'coordenadas_x', 'escala_mapa', 'escala_mapa_x', 'circuito_productivo', 'circuito_productivo_x', 'causas', 'causas_x', 'fuente', 'fuente_x'];
  PARA_MEDIO.forEach(modoMedio);
  var css = document.createElement('style');
  css.textContent = [
    '.lb-medio .lb-pp-txt,.lb-medio .lb-cons{font-size:1.12em;line-height:1.55}.lb-medio .lb-pp-vis svg,.lb-medio .nat-svg{min-height:240px}.md-glo{font-weight:800;color:#066A6E}.md-glo small{font-weight:600;color:#4b6a6c;font-size:.88em}',
    '.md-2esc{display:grid;grid-template-columns:1fr 1fr;gap:8px}.md-2esc>div{min-height:140px;padding:8px;border-radius:14px;display:flex;flex-wrap:wrap;gap:6px;justify-content:center;align-content:flex-start}.md-2esc h4{width:100%;margin:0;text-align:center}.md-2esc .campo{background:#E8F5E9}.md-2esc .ciudad{background:#ECEFF1}.md-2esc.sepia .campo{background:#EFEBE9}.md-2esc .md-f{min-width:0;max-width:140px}.md-2esc .md-f b{font-size:.8rem;text-align:center}',
    '.md-semana{display:grid;grid-template-columns:repeat(7,1fr);gap:4px}.md-semana span{padding:8px 2px;border-radius:10px;background:#ECEFF1;text-align:center;display:flex;flex-direction:column}.md-semana span.hoy{background:#087E83;color:#fff}.md-semana span.ayer{background:#FFE082}.md-semana span.man{background:#B3E5FC}.md-semana small{font-size:.65rem;font-weight:800}',
    '.md-calle{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}.md-calle div{padding:8px;border-radius:12px;background:#ECEFF1;display:flex;flex-direction:column;align-items:center;opacity:.45}.md-calle div.ya{opacity:1}.md-calle div.on{opacity:1;background:#FFE082;outline:2px solid #C2552E}.md-calle i{font-style:normal;font-size:2rem}.md-calle b{font-size:.75rem;text-align:center}',
    '.md-fcs{display:grid;grid-template-columns:repeat(auto-fit,minmax(110px,1fr));gap:8px}.md-fc{position:relative;padding:10px;border:2px solid #E3ECEA;border-radius:16px;display:flex;flex-direction:column;align-items:center;background:#fff}.md-fc.on{border-color:#087E83}.md-fc i{font-style:normal;font-size:2.6rem}.md-fc b{font-size:1.2rem}.md-fc small{color:#4b6a6c}.md-fcs.chico{grid-template-columns:repeat(auto-fit,minmax(90px,1fr))}.md-fcs.chico .md-fc i{font-size:1.6rem}.md-fcs.chico .md-fc b{font-size:.9rem}.md-oir{border:0;background:#D7F0E9;border-radius:50%;width:34px;height:34px;cursor:pointer;font-size:1rem;vertical-align:middle}',
    '.md-pals.en span.quien{background:#B3E5FC}.md-pals.en span.verbo{background:#FFCCBC}.md-pals.en span.resto{background:#DCEDC8}',
    '.md-serie{display:flex;flex-wrap:wrap;gap:4px;align-items:center;justify-content:center;padding:10px;border-bottom:6px solid #9dbdb9}.md-serie span{display:flex;flex-direction:column;align-items:center;padding:6px;border-radius:10px;background:#ECEFF1}.md-serie i{font-style:normal;font-size:1.6rem}.md-serie em{font-style:normal;font-size:1.6rem;margin-left:8px}',
    '.md-ipo{display:flex;flex-wrap:wrap;gap:6px;align-items:stretch;justify-content:center}.md-ipo>div{flex:1 1 110px;min-height:90px;padding:8px;border:2px dashed #9dbdb9;border-radius:14px;display:flex;flex-wrap:wrap;gap:4px;justify-content:center;align-content:flex-start;text-align:center}.md-ipo>div.on{border-style:solid;border-color:#087E83;background:#F3FBF7}.md-ipo h4{width:100%;margin:0;font-size:.8rem}.md-ipo em{font-style:normal;align-self:center;font-weight:900;color:#C2552E}.md-ipo .md-f{min-width:0;padding:4px 6px}.md-ipo .md-f i{font-size:1.4rem}.md-ipo .md-f b{font-size:.75rem}.md-ipo small{width:100%;font-size:.75rem}.md-vuelve{text-align:center;font-weight:800;color:#C2552E}',
    '.md-prog{display:flex;flex-wrap:wrap;gap:4px;justify-content:center;margin:6px 0;min-height:36px}.md-prog span{padding:4px 6px;border-radius:8px;background:#ECEFF1;font-size:1.2rem}.md-prog span.on{background:#FFE082;outline:2px solid #C2552E}.md-prog span.ya{opacity:.5}',
    '.md-term{display:flex;gap:4px;align-items:flex-end;justify-content:center;height:90px}.md-term span{width:34px;border-radius:8px;background:#ECEFF1}.md-term span:nth-child(1){height:30px}.md-term span:nth-child(2){height:58px}.md-term span:nth-child(3){height:86px}.md-term span.on{background:linear-gradient(#ef5350,#FFB74D)}.md-term b{margin-left:8px;align-self:center}',
    '.md-sem{display:flex;gap:8px;justify-content:center;margin-bottom:6px}.md-sem span{display:flex;flex-direction:column;align-items:center;padding:6px 10px;border-radius:12px;opacity:.35}.md-sem span.on{opacity:1;background:#ECEFF1}.md-sem i{font-style:normal;font-size:2rem}',
    '.md-card{margin:8px auto;max-width:420px;padding:14px 16px;border-radius:16px;background:#FFF8E1;border:2px solid #FFE082;font-weight:800;font-size:1.05rem;line-height:1.5}.md-regla{background:#E8F5E9;border-color:#A5D6A7}.md-poema{background:#F3E5F5;border-color:#CE93D8}',
    '.md-fila{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin:8px 0}.md-f{display:flex;flex-direction:column;align-items:center;min-width:92px;padding:10px;border:2px solid #E3ECEA;border-radius:16px;background:#fff}.md-f i{font-style:normal;font-size:2.4rem;line-height:1.1}.md-f b{font-size:1.05rem;letter-spacing:.04em}.md-f u,.md-big u,.md-card u{color:#C2552E;text-decoration-thickness:3px}.md-f.on{border-color:#087E83;background:#D7F0E9}.md-f.md-ojo{border-color:#C29A1E;background:#FFF8E1}',
    '.md-emo{font-size:4rem;text-align:center;line-height:1.2}.md-big{font-size:1.7rem;font-weight:900;text-align:center;letter-spacing:.05em;margin:6px 0}.md-esp{font-style:normal;color:#9dbdb9;font-size:1rem}',
    '.md-letra{display:flex;gap:18px;justify-content:center;align-items:baseline}.md-letra b{font-size:4.6rem;color:#087E83}.md-letra .md-cur{font-family:"Comic Sans MS","Segoe Script",cursive;font-size:3rem;color:#C2552E}',
    '.md-tren,.md-sil,.md-pals{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin:8px 0}.md-tren span{width:46px;height:54px;display:flex;align-items:center;justify-content:center;border:2px solid #9dbdb9;border-radius:10px;font-size:1.7rem;font-weight:900;background:#fff}.md-tren span.on{background:#C2552E;color:#fff;border-color:#C2552E}.md-tren span.vac{color:#9dbdb9;border-style:dashed}',
    '.md-sil span{position:relative;padding:12px 16px;border-radius:14px;background:#ECEFF1;font-size:1.6rem;font-weight:900;color:#9dbdb9}.md-sil span.on{background:#FFE082;color:#253638}.md-sil span i{position:absolute;top:-16px;right:-6px;font-style:normal;font-size:1.2rem}',
    '.md-pals span{padding:8px 12px;border-radius:12px;background:#ECEFF1;font-size:1.2rem;font-weight:800}.md-pals span.on{background:#D7F0E9}',
    '.md-abc{display:grid;grid-template-columns:repeat(9,1fr);gap:4px;margin:8px 0}.md-abc span{display:flex;flex-direction:column;align-items:center;padding:4px 0;border-radius:8px;background:#F5F5F5;min-height:46px}.md-abc span.on{background:#D7F0E9;outline:2px solid #087E83}.md-abc b{font-size:1rem}.md-abc i{font-style:normal;font-size:1.2rem}.md-abc.chico span{min-height:0}',
    '.md-hueco{font-style:normal;display:inline-block;min-width:24px;border-bottom:3px solid #C2552E;color:transparent}',
    '.md-vin{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:8px}.md-vin div{padding:10px;border:3px solid #253638;border-radius:10px;background:#fff;min-height:120px;display:flex;flex-direction:column;align-items:center;gap:4px;text-align:center}.md-vin div.vac{border-style:dashed;border-color:#9dbdb9;color:#9dbdb9}.md-vin i{font-style:normal;font-size:2.4rem}.md-vin small{font-weight:700}.md-vin b{margin-top:auto;padding:2px 8px;border-radius:8px;background:#087E83;color:#fff;font-size:.8rem}',
    '.md-sent{display:grid;grid-template-columns:repeat(auto-fit,minmax(110px,1fr));gap:8px}.md-sent div{padding:10px;border:2px solid #E3ECEA;border-radius:14px;text-align:center;display:flex;flex-direction:column}.md-sent div.on{border-color:#087E83;background:#D7F0E9}.md-sent i{font-style:normal;font-size:2rem}',
    '.md-ficha{max-width:340px;margin:0 auto;padding:12px;border:3px solid #087E83;border-radius:18px;background:#fff}.md-ficha h4{margin:0 0 6px;text-align:center;font-size:1.3rem}.md-ficha p{display:flex;gap:8px;align-items:center;margin:4px 0;padding:6px 8px;border-radius:10px;background:#F5F9F8}.md-ficha p.on{background:#FFE082}.md-ficha p i{font-style:normal;font-size:1.3rem}.md-ficha p span{color:#4b6a6c;font-weight:700}',
    '.md-ciclo{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:6px}.md-ciclo span{display:flex;flex-direction:column;align-items:center;min-width:76px;padding:8px;border:2px dashed #9dbdb9;border-radius:14px}.md-ciclo span.on{border-style:solid;border-color:#087E83;background:#D7F0E9}.md-ciclo i{font-style:normal;font-size:2.2rem}.md-ciclo b{font-size:.85rem}.md-ciclo em{font-style:normal;font-weight:900;color:#C2552E}',
    '.md-cuaderno{max-width:340px;margin:0 auto;padding:12px 14px;border-radius:8px;background:repeating-linear-gradient(#FFFDF5,#FFFDF5 26px,#CFE3F7 27px);border-left:6px solid #E57373;font-weight:800}.md-cuaderno p,.md-cuaderno ul{margin:4px 0;padding:4px 6px;border-radius:8px}.md-cuaderno ul{padding-left:22px}.md-cuaderno .on{background:#FFE082}.md-cuaderno .dib{min-height:120px;display:flex;flex-direction:column;align-items:center;justify-content:center;border:2px dashed #9dbdb9;border-radius:10px;margin:6px 0}.md-cuaderno .dib svg{max-width:150px}.md-cuaderno .dib em{font-style:normal;font-size:2rem;color:#9dbdb9}.md-cuaderno small{font-size:.75rem}',
    '.md-nec{display:grid;grid-template-columns:1fr 1fr;gap:8px;max-width:420px;margin:6px auto}.md-nec p{margin:0;padding:8px;border:2px dashed #9dbdb9;border-radius:14px;display:flex;flex-direction:column;align-items:center;text-align:center;opacity:.55}.md-nec p.ya{opacity:1;border-style:solid;border-color:#087E83;background:#F3FBF7}.md-nec p.on{background:#FFE082}.md-nec i{font-style:normal;font-size:1.8rem}.md-nec small{font-size:.75rem;font-weight:700}',
    '.md-cadena{display:flex;align-items:center;justify-content:center;gap:8px;flex-wrap:nowrap;margin:10px 0}.md-cadena span{font-size:2.6rem}.md-cadena em{font-style:normal;font-size:1.6rem;color:#087E83}.md-cadena .md-mat{font-size:.9rem}',
    '.md-bol{flex:1 1 140px;max-width:320px;margin:6px auto;padding:10px;border:3px solid #9dbdb9;border-radius:0 0 80px 80px;background:#F3FBF7;text-align:center}.md-bol small{display:block;font-weight:900;font-size:.75rem}.md-bol div{font-size:1.6rem;line-height:1.5;word-break:break-word}.md-bol.grande{max-width:420px}.md-grano{font-size:1.9rem;background:none;border:0;cursor:pointer;padding:2px;transition:opacity .2s,transform .2s}.md-grano.fuera{opacity:.15;transform:scale(.7)}',
    '.md-regc{display:grid;grid-template-columns:1fr 1fr;gap:8px;max-width:420px;margin:6px auto}.md-regc>div{min-height:150px;padding:8px;border:3px dashed #9dbdb9;border-radius:12px;display:flex;flex-direction:column;align-items:center;justify-content:space-between;text-align:center}.md-regc>div.ya{border-style:solid}.md-regc .dia{background:#E1F5FE}.md-regc .noche{background:#1A237E;color:#fff}.md-regc i{font-style:normal;font-size:2.6rem}.md-regc small{font-weight:900}.md-regc b{font-size:.8rem}',
    '.md-cal{display:grid;grid-template-columns:repeat(5,1fr);gap:4px;max-width:440px;margin:6px auto}.md-cal div{padding:6px 2px;border:2px solid #9dbdb9;border-radius:10px;display:flex;flex-direction:column;align-items:center;background:#fff}.md-cal div.on{background:#FFE082;border-color:#C2552E}.md-cal small{font-size:.6rem;font-weight:900}.md-cal i{font-style:normal;font-size:1.8rem}',
    '@keyframes mdvib{0%,100%{transform:translateX(0)}25%{transform:translateX(-4px)}75%{transform:translateX(4px)}}.md-vibra{animation:mdvib .12s linear infinite}@media (prefers-reduced-motion: reduce){.md-vibra{animation:none}}',
    '.md-card.mal{border-color:#E57373;background:#FFEBEE}',
    '.md-rep{border-collapse:collapse;margin:6px auto;font-weight:800;font-size:15px}.md-rep th,.md-rep td{border:2px solid #0B3B3C;padding:6px 10px;text-align:left}.md-rep th{background:#E0F2F1}',
    '.md-album{display:flex;flex-wrap:wrap;gap:8px;justify-content:center}.md-album span{display:flex;flex-direction:column;align-items:center;width:84px;padding:8px 4px;background:#fff;border:3px solid #0B3B3C;border-radius:6px;font-size:34px;box-shadow:2px 2px 0 #0B3B3C}.md-album b{font-size:11px;text-align:center;margin-top:4px}',
    '.md-gris{filter:grayscale(1);opacity:.45}.md-cartel-n{background:#FFFDE7;border:3px solid #0B3B3C;border-radius:8px;padding:8px 14px;max-width:340px;margin:6px auto;font-weight:900;font-size:15px}.md-cartel-n p{margin:6px 0}',
    '.md-placa{max-width:300px;margin:8px auto;padding:14px 16px;background:linear-gradient(#FFE082,#FFCA28);border:4px solid #8D6E63;border-radius:6px;text-align:center;font-weight:900;color:#3E2723;display:flex;flex-direction:column;gap:6px}.md-placa b{font-size:18px}.md-placa span{font-size:14px}.md-placa small{font-size:11px}',
    '.md-autos{font-size:26px;line-height:1.3;max-width:330px;margin:6px auto;text-align:center;letter-spacing:2px}.md-venn{display:grid;grid-template-columns:1fr 1fr 1fr;gap:6px;max-width:420px;margin:6px auto}.md-venn>div{border:3px solid #0B3B3C;border-radius:14px;padding:6px;min-height:150px;display:flex;flex-direction:column;gap:4px;align-items:center}.md-venn .a{background:#F1F8E9}.md-venn .m{background:#FFF8E1}.md-venn .b{background:#E3F2FD}.md-venn h4{margin:0 0 4px;font-size:12px}.md-venn span{font-weight:900;font-size:11px;background:#fff;border-radius:6px;padding:3px 5px}.md-crece{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:4px}.md-crece span{display:flex;flex-direction:column;align-items:center;font-size:22px;padding:6px;border:2px solid #B0BEC5;border-radius:8px;background:#fff}.md-crece span.on{border-color:#087E83;background:#E0F2F1}.md-crece b{font-size:10px}.md-crece i{font-style:normal;font-weight:900}',
    '.md-calE{max-width:360px;margin:6px auto;font-weight:900}.md-calE .cab,.md-calE .grid{display:grid;grid-template-columns:repeat(7,1fr);gap:3px}.md-calE .cab b{font-size:10px;text-align:center;color:#087E83}.md-calE .cab b.fin{color:#78909C}.md-calE .grid span{position:relative;height:40px;border:2px solid #CFD8DC;border-radius:6px;background:#fff;font-size:13px;padding:2px 4px}.md-calE .grid span i{position:absolute;right:2px;bottom:1px;font-style:normal;font-size:16px}.md-calE span.esc{background:#C8E6C9}.md-calE span.fin{background:#ECEFF1;color:#90A4AE}.md-calE span.fer{background:#BBDEFB}.md-calE span.vac{background:#FFF9C4}.md-calE span.marca{border:3px solid #E65100;box-shadow:0 0 0 2px #FFCC80}.md-sepia{filter:grayscale(1) sepia(.6)}',
    '.md-cmp{border-collapse:separate;border-spacing:6px;margin:6px auto;font-weight:900}.md-cmp th{font-size:11px;color:#546E7A;padding:2px 6px}.md-cmp th.on{color:#087E83}.md-cmp td{min-width:46px;height:44px;text-align:center;font-size:24px;border:3px solid #CFD8DC;border-radius:8px;background:#fff}.md-cmp td:first-child{border:none;background:none;font-size:16px;color:#90A4AE}.md-cmp td.on{border-color:#087E83}.md-cmp td.emp{background:#ECEFF1;color:#78909C}.md-cmp td.gana{background:#C8E6C9;border-color:#2E7D32}',
    '.md-cdu{display:flex;gap:8px;justify-content:center;margin:6px 0}.md-cdu span{display:flex;flex-direction:column;align-items:center;min-width:86px;padding:6px;border:3px solid #CFD8DC;border-radius:10px;background:#fff;font-weight:900}.md-cdu small{font-size:10px;color:#546E7A}.md-cdu b{font-size:34px}.md-cdu i{font-style:normal;font-size:15px;color:#087E83}.md-cdu span.on{border-color:#087E83;background:#E0F2F1}.md-cdu span.ya{background:#F1F8E9}.md-armar{display:flex;gap:6px;align-items:center;justify-content:center;font-weight:900;margin:6px 0}.md-armar span{font-size:24px;padding:6px 12px;border:3px dashed #FFB74D;border-radius:10px;background:#FFF8E1}.md-armar span.ya{border-style:solid;border-color:#087E83;background:#E0F2F1}.md-armar em{font-style:normal;font-size:22px}',
    '.md-bills{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin:6px 0}.md-bill{display:inline-flex;align-items:center;justify-content:center;min-width:74px;height:40px;padding:0 8px;border:3px solid #43A047;border-radius:6px;background:#E8F5E9;font-weight:900;font-size:18px;color:#1B5E20}.md-bill.mon{min-width:46px;height:46px;border-radius:50%;border-color:#F9A825;background:#FFF8E1;color:#795548;font-size:14px}.md-bill.on{box-shadow:0 0 0 3px #087E83}.md-vidr{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin:6px 0}.md-vidr span{display:flex;flex-direction:column;align-items:center;width:96px;padding:6px;border:3px solid #CFD8DC;border-radius:10px;background:#fff}.md-vidr span.ya{border-color:#087E83;background:#E0F2F1}.md-vidr em{font-style:normal;font-size:30px}.md-vidr small{font-weight:900;font-size:11px;color:#546E7A}.md-vidr b{font-size:19px}.md-ticket{max-width:300px;margin:6px auto;padding:8px 12px;background:#FFFDE7;border:2px dashed #90A4AE;border-radius:6px;font-weight:900}.md-ticket p{margin:0 0 4px;text-align:center}.md-ticket div{display:flex;justify-content:space-between;gap:8px;padding:3px 0;font-size:15px}.md-ticket div.tl{border-top:2px solid #CFD8DC;color:#087E83}',
    '.md-pzs{display:flex;flex-wrap:wrap;gap:5px;justify-content:center;align-items:center;margin:6px 0;max-width:520px;margin-left:auto;margin-right:auto}.md-pzs em{font-style:normal;font-weight:900;font-size:24px;margin:0 4px}.md-pz{display:inline-flex;align-items:center;justify-content:center;font-weight:900;color:#fff;border-radius:5px}.md-pz.c{width:48px;height:48px;background:#1E88E5;font-size:15px}.md-pz.d{width:16px;height:58px;background:#43A047;font-size:9px;writing-mode:vertical-rl}.md-pz.n{background:#FB8C00}.md-tira{display:flex;width:100%;max-width:520px;box-sizing:border-box;margin:8px auto;border:3px solid #37474F;border-radius:6px;overflow:hidden}.md-tira span{flex:1;height:44px;border-right:2px solid #90A4AE;background:#fff;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:13px;color:#E65100}.md-tira span:last-child{border-right:0}.md-tira span.a{background:#1E88E5}.md-tira span.f{background:#FFE0B2}.md-cdus{margin:6px auto;border-collapse:collapse;font-weight:900;font-size:28px}.md-cdus th{font-size:15px;color:#546E7A;padding:2px 14px}.md-cdus td{text-align:center;padding:2px 14px;min-width:30px}.md-cdus .on{background:#E0F2F1;color:#087E83}.md-cdus tr.t td{border-top:3px solid #37474F}.md-dob{display:flex;gap:14px;justify-content:center;align-items:center;margin:8px 0}.md-dob span{font-size:34px;font-weight:900;padding:6px 16px;border:3px solid #1E88E5;border-radius:10px;background:#E3F2FD}.md-dob i{font-style:normal;font-size:30px}',
    '.md-pz.x{opacity:.35;text-decoration:line-through;position:relative}.md-pz.x::after{content:"✕";position:absolute;color:#C62828;font-size:26px}.md-adel{display:flex;flex-wrap:wrap;gap:4px;justify-content:center;align-items:center;margin:8px 0;font-weight:900}.md-adel span{padding:6px 10px;border:3px solid #CFD8DC;border-radius:8px;font-size:20px;background:#fff}.md-adel span.on{border-color:#C62828}.md-adel i{font-style:normal;color:#FB8C00}',
    '.md-canje{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;align-items:center;max-width:420px;margin:8px auto}.md-canje i{width:26px;height:26px;border-radius:50%;background:#FFB74D;border:2px solid #E65100}.md-canje i.g{background:#81D4FA;border-color:#0277BD}.md-canje .paq{width:22px;height:90px;background:#0277BD;color:#fff;font-weight:900;font-size:11px;writing-mode:vertical-rl;display:flex;align-items:center;justify-content:center;border-radius:5px;margin-right:10px}.md-card.mal{border-color:#E57373;background:#FFEBEE}',
    '.md-hist{display:flex;flex-direction:column;gap:5px;max-width:460px;margin:6px auto;font-weight:800;font-size:17px}.md-hist span{padding:6px 10px;border-radius:8px;background:#ECEFF1}.md-hist span.ini{background:#E3F2FD}.md-hist span.on.mas{background:#C8E6C9}.md-hist span.on.menos{background:#FFCDD2}.md-barras{display:flex;flex-direction:column;gap:10px;width:100%;max-width:520px;margin:8px auto;box-sizing:border-box}.md-barras div{display:flex;align-items:center;gap:8px}.md-barras small{width:86px;font-weight:900;font-size:12px;text-align:right}.md-barras p{flex:1;margin:0}.md-barras span{position:relative;height:38px;background:#FFB74D;border-radius:6px;display:flex;align-items:center;justify-content:flex-end;padding-right:6px;box-sizing:border-box;min-width:60px}.md-barras em{position:absolute;left:0;top:0;bottom:0;background:#64B5F6;border-radius:6px 0 0 6px}.md-barras b{position:relative;font-size:18px}.md-dosp{display:flex;align-items:center;justify-content:center;gap:6px;flex-wrap:wrap;margin:8px 0;font-weight:900}.md-dosp .b{font-size:26px;padding:8px 14px;border:3px solid #37474F;border-radius:10px;background:#fff;min-width:50px;text-align:center}.md-dosp i{font-style:normal;text-align:center;font-size:17px;line-height:1.1}.md-dosp i.mas{color:#2E7D32}.md-dosp i.menos{color:#C62828}',
    '.md-adel span.nada{color:#B0BEC5;border-style:dashed}.md-agr{display:flex;gap:6px;justify-content:center;align-items:center;margin:8px 0;font-weight:900}.md-agr span{font-size:28px;padding:8px 14px;border:3px solid #CFD8DC;border-radius:10px;background:#fff}.md-agr span.par{border-color:#FB8C00;background:#FFF3E0}.md-agr span.hecho{border-color:#087E83;background:#E0F2F1}.md-agr em{font-style:normal;font-size:24px}.md-casi{display:flex;flex-direction:column;gap:8px;align-items:center;margin:8px 0}.md-casi div{display:flex;gap:4px;align-items:center}.md-casi b{width:56px;text-align:right;font-size:22px;margin-right:6px}.md-casi i{width:26px;height:26px;background:#64B5F6;border:2px solid #1E88E5;border-radius:4px}.md-casi i.mas{background:#FFB74D;border-color:#E65100}.md-casi i.menos{opacity:.2}.md-fam{display:flex;gap:16px;justify-content:center;align-items:center;flex-wrap:wrap;margin:8px 0}.md-fam .tri{display:grid;grid-template-columns:auto auto;gap:6px;justify-items:center}.md-fam .tri span{font-weight:900;font-size:22px;padding:6px 12px;border:3px solid #7E57C2;border-radius:50%;background:#EDE7F6;min-width:30px;text-align:center}.md-fam .tri span.c{grid-column:1/3;background:#7E57C2;color:#fff}.md-fam .cs p{margin:3px 0;font-weight:900;font-size:19px;color:#B0BEC5}.md-fam .cs p.on{color:#263238}',
    '.md-band{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:8px 0}.md-band span{position:relative;display:flex;flex-wrap:wrap;gap:2px;justify-content:center;align-content:center;max-width:120px;min-height:44px;padding:8px 8px 14px;border:3px solid #BCAAA4;border-radius:40% 40% 12px 12px / 20% 20% 12px 12px;background:#EFEBE9}.md-band span.on{border-color:#087E83;background:#E0F2F1}.md-band i{font-style:normal;font-size:20px}.md-band b{position:absolute;bottom:-12px;left:50%;transform:translateX(-50%);background:#FB8C00;color:#fff;border-radius:10px;padding:0 7px;font-size:13px}',
    '.md-grid{display:inline-grid;gap:4px;padding:8px;border:3px dashed #B0BEC5;border-radius:10px;background:#fff}.md-grid i{font-style:normal;font-size:22px;width:32px;height:32px;display:flex;align-items:center;justify-content:center;border-radius:6px}.md-grid i.fi{background:#FFCC80}.md-grid i.co{background:#81D4FA}.md-grid i.no{border:2px dashed #E57373}.md-gridw{display:flex;gap:8px;align-items:stretch;justify-content:center}.md-gnum{display:flex;flex-direction:column;justify-content:space-around;padding:8px 0}.md-gnum b{font-size:16px;color:#E65100;min-height:32px;display:flex;align-items:center}.md-gnum b.nada{color:transparent}div.md-grid,.md-gridw{margin:8px auto}',
    '.md-ceros{display:flex;justify-content:center;align-items:center;gap:2px;margin:10px 0;font-weight:900;font-size:44px}.md-ceros em{font-style:normal;width:34px;height:50px;border:3px dashed #B0BEC5;border-radius:8px;display:flex;align-items:center;justify-content:center}.md-ceros em.on{border:3px solid #FB8C00;background:#FFF3E0;color:#E65100}.md-cdus td.flecha{font-size:15px;color:#E65100;text-align:center}',
    '.md-ba{max-width:520px;margin:6px auto;font-weight:800;font-size:15px}.md-ba .t{display:flex;justify-content:space-around;color:#546E7A}.md-ba div{display:flex;align-items:center;gap:6px;margin:4px 0}.md-ba span{flex:1;padding:6px 8px;border-radius:8px;background:#FFF3E0}.md-ba span.ya{background:#E0F2F1}.md-ba em{font-style:normal;color:#FB8C00}.md-alturas{display:flex;gap:18px;justify-content:center;align-items:flex-end;height:160px;margin:8px 0}.md-alturas div{display:flex;flex-direction:column;align-items:center;gap:4px}.md-alturas span{width:46px;background:#CFD8DC;border-radius:8px 8px 0 0;display:flex;justify-content:center;font-size:26px}.md-alturas span.on{background:#80CBC4}.md-alturas b{font-size:13px}.md-grupos{display:grid;grid-template-columns:1fr 1fr;gap:8px;max-width:540px;margin:6px auto}.md-grupos div{padding:8px;border:3px solid #CFD8DC;border-radius:10px;background:#fff;font-size:13px}.md-grupos div.on{border-color:#087E83;background:#E0F2F1}.md-grupos b{display:block;font-size:14px;margin-bottom:4px}.md-plato{display:grid;grid-template-columns:1fr 1fr;gap:6px;width:180px;height:180px;margin:8px auto;padding:22px;border-radius:50%;background:#fff;border:8px solid #ECEFF1;box-shadow:0 2px 6px #0002}.md-plato span{display:flex;align-items:center;justify-content:center;font-size:38px;border-radius:50%}.md-plato span.on{background:#FAFAFA}',
    '.md-par{display:flex;gap:20px;justify-content:center;align-items:flex-end;margin:8px 0}.md-par span{display:flex;flex-direction:column;align-items:center;font-weight:900}.md-par i{font-style:normal;font-size:84px;line-height:1}.md-par span.ch i{font-size:46px}.md-muchos{font-size:2.2rem;letter-spacing:.1em;max-width:380px;margin:0 auto;word-break:break-all}',
    '.md-reg{margin:6px auto;border-collapse:collapse;font-weight:800;font-size:15px}.md-reg th{background:#E0F2F1;padding:4px 10px;border:2px solid #B2DFDB}.md-reg td{border:2px solid #CFD8DC;padding:4px 10px;text-align:center;min-width:40px;height:30px}.md-reg tr.on td{background:#FFF3E0}',
    '.md-iman{display:flex;align-items:center;justify-content:center;gap:0;margin:10px 0;font-size:54px}.md-iman i{display:block;width:180px;transition:width .5s}.md-iman i.cerca{width:70px}.md-iman.pega i{width:0}',
    '.md-tll{display:flex;gap:10px;justify-content:center;align-items:flex-end;height:170px;margin:8px auto;padding:6px;border-bottom:3px solid #37474F}.md-tll div{display:flex;flex-direction:column;align-items:center;justify-content:flex-end;width:56px;border-radius:8px}.md-tll div.on{background:#FFF3E0}.md-tll span{width:34px;background:#4FC3F7;border-radius:6px 6px 0 0}.md-tll b{font-size:16px}.md-tll small{font-weight:900;font-size:12px}',
    '.md-etq{max-width:320px;margin:6px auto;background:#fff;border:3px solid #087E83;border-radius:12px;padding:8px 12px;text-align:left}.md-etq h4{margin:0 0 6px;font-size:17px;border-radius:6px;padding:2px 4px}.md-etq p{margin:3px 0;font-size:14px;border-radius:6px;padding:2px 4px}.md-etq .on{background:#FFE082;outline:2px solid #FB8C00}' +
    '.md-mat{display:inline-block;padding:6px 12px;border-radius:10px;border:2px solid #9dbdb9;font-weight:900;font-size:.9rem;color:#253638}',
    '.md-lupa2{display:flex;align-items:center;justify-content:center;gap:6px}.md-lupa2 svg{width:62%;max-width:260px}.md-chico{font-size:2rem}.md-plato{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;align-items:center;margin:8px auto;width:min(300px,100%);min-height:150px;padding:18px;border-radius:50%;background:radial-gradient(circle,#fff 55%,#E0F2F1 56%,#fff 70%);border:4px solid #9dbdb9}.md-plato span{display:flex;flex-direction:column;align-items:center}.md-plato i{font-style:normal;font-size:2.2rem}.md-plato b{font-size:.8rem}.md-plato small{font-size:.65rem;font-weight:900;padding:1px 5px;border-radius:8px}.md-plato small.pla{background:#C8E6C9}.md-plato small.ani{background:#FFCCBC}.md-plato em{font-style:normal;font-size:2.4rem;opacity:.35}',
    '.md-aros{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:6px 0}.md-aros>div{flex:1 1 120px;max-width:200px;min-height:110px;padding:8px;border:3px dashed #9dbdb9;border-radius:50px;display:flex;flex-wrap:wrap;gap:4px;justify-content:center;align-content:flex-start}.md-aros>div.on{border-style:solid;border-color:#087E83;background:#F3FBF7}.md-aros h4{width:100%;margin:0 0 4px;text-align:center;font-size:.85rem}.md-aros .md-f{min-width:0;padding:4px 6px}.md-aros .md-f i{font-size:1.6rem}.md-aros .md-f b{font-size:.7rem}',
    '.md-reg{margin:6px auto;border-collapse:collapse;font-size:1.05rem;font-weight:800}.md-reg th,.md-reg td{border:2px solid #087E83;padding:8px 12px;text-align:center}.md-reg th{background:#D7F0E9}.md-reg tr.on td{background:#FFE082}',
    '.md-cuad p{display:flex;align-items:center;gap:8px;margin:8px 0;padding:6px;border-radius:12px}.md-cuad p.on{background:#FFE082}.md-cuad b{min-width:120px;font-size:.95rem}.md-cuad span{display:flex;flex-wrap:wrap;gap:2px}.md-cuad i{width:18px;height:18px;border:2px solid #087E83;background:#D7F0E9;border-radius:3px}.md-cuad em{font-style:normal;font-weight:900;font-size:1.3rem;color:#C2552E;margin-left:6px}',
    '.md-pruebas p{display:flex;gap:8px;align-items:center;margin:6px auto;max-width:420px;padding:8px 10px;border-radius:12px;background:#F5F9F8;font-weight:700}.md-pruebas p.on{background:#FFE082}.md-pruebas i{font-style:normal;font-size:1.4rem}.md-pruebas b{margin-left:auto}',
    '.md-dos{display:flex;gap:16px;align-items:center;justify-content:center}.md-dos svg{max-width:120px}.md-tira3{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;align-items:center}.md-tira3 span{display:flex;flex-direction:column;align-items:center;min-width:96px;padding:10px;border:2px solid #E3ECEA;border-radius:14px;font-size:2rem}.md-tira3 span.on{border-color:#087E83;background:#D7F0E9}.md-tira3 b{font-size:.95rem}.md-tira3 small{font-size:.75rem}.md-tira3 em{font-style:normal;font-size:.9rem;text-align:center}'].join('');
  document.head.appendChild(css);
})();
