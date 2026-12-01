// Taller de Matemática: práctica con las manos de lo visto en las lecciones. Casi todo en pantalla; en papel, solo escribir números (y recortar).
// Cada fila de taller_lecciones es un ejercicio: practicas/matematica/taller.html?actividad=mat.<tipo>.<datos>
(function () {
  'use strict';
  var FICHAS = '/practicas/matematica/fichas/';

  var CIFRAS = {
    0: ['M50 12 C34 12 28 28 28 46 C28 64 34 80 50 80 C66 80 72 64 72 46 C72 28 66 12 50 12'],
    1: ['M36 28 L54 12 L54 80'],
    2: ['M30 28 C32 16 42 12 51 12 C62 12 70 19 70 30 C70 42 54 56 30 80 L72 80'],
    3: ['M32 21 C37 14 43 12 50 12 C61 12 68 18 68 28 C68 39 58 45 45 45 C60 45 71 51 71 62 C71 74 61 80 49 80 C40 80 34 76 30 70'],
    4: ['M56 12 L28 58 L74 58', 'M60 36 L60 80'],
    5: ['M36 12 L34 45 C40 40 45 39 51 39 C63 39 71 47 71 59 C71 72 62 80 49 80 C41 80 35 77 30 72', 'M36 12 L68 12'],
    6: ['M64 15 C46 20 30 40 30 60 C30 72 39 80 50 80 C62 80 70 72 70 61 C70 50 62 44 52 44 C42 44 33 50 31 59'],
    7: ['M28 12 L72 12 L42 80'],
    8: ['M50 45 C40 43 32 38 32 28 C32 18 40 12 50 12 C60 12 68 18 68 28 C68 38 60 43 50 45 C39 48 29 53 29 64 C29 74 39 80 50 80 C61 80 71 74 71 64 C71 53 61 48 50 45'],
    9: ['M69 30 C68 42 59 48 49 48 C38 48 30 41 30 30 C30 19 39 12 50 12 C61 12 70 20 69 30 C69 52 63 70 48 80']
  };
  var NOMBRES = ['cero', 'uno', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve', 'diez', 'once', 'doce', 'trece', 'catorce', 'quince', 'dieciséis', 'diecisiete', 'dieciocho', 'diecinueve', 'veinte'];
  var COSAS = ['🐟', '🍎', '⭐', '🎈', '🌸', '⚽', '🍓', '🐤', '🦋', '🍪', '🚗', '🐞'];
  var COLORES = [['rojo', '#e53935'], ['azul', '#1e73d8'], ['amarillo', '#fdd835'], ['verde', '#43a047'], ['naranja', '#fb8c00'], ['violeta', '#8e44ad'], ['celeste', '#6ec6f0'], ['rosa', '#f06292'], ['marrón', '#8d5a3b'], ['gris', '#9e9e9e']];

  // ---------- utilidades ----------
  function azar(a, b) { return a + Math.floor(Math.random() * (b - a + 1)); }
  function rango(a, b, paso) { var r = [], n; for (n = a; n <= b; n += paso || 1) r.push(n); return r; }
  function barajar(l) { var a = l.slice(), i, j, t; for (i = a.length - 1; i > 0; i--) { j = Math.floor(Math.random() * (i + 1)); t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  // Mezcla sin que quede igual que el original.
  function desordenar(a) { if (a.length < 2) return a.slice(); var o, t = 0; do { o = barajar(a); t++; } while (t < 100 && o.join('|') === a.join('|')); return o; }
  function unicos(l) { return l.filter(function (x, i) { return l.indexOf(x) === i; }); }
  function miles(n) { return n >= 1000 ? '1.000' : String(n); }
  function limites(s) { var p = String(s).split('-'); return [Number(p[0]), Number(p[1] === undefined ? p[0] : p[1])]; }
  // Opciones cercanas a la respuesta, mezcladas.
  function cercanas(r, cuantas, min) {
    var o = [r], pasos = r > 100 ? [1, -1, 10, -10, 100, -100] : r > 20 ? [1, -1, 10, -10, 2, -2] : [1, -1, 2, -2, 3, -3];
    barajar(pasos).forEach(function (p) { var v = r + p; if (o.length < cuantas && v >= (min || 0) && o.indexOf(v) < 0) o.push(v); });
    for (var k = 4; o.length < cuantas; k++) if (o.indexOf(r + k) < 0) o.push(r + k);
    return barajar(o);
  }
  function emojis(cosa, n) { var h = '', i; for (i = 0; i < n; i++) h += '<span>' + cosa + '</span>'; return '<div class="tm-cosas">' + h + '</div>'; }
  // Cantidades grandes: bolsas de 10 (y cajas de 100) más sueltos, para contar por grupos.
  function bloques(n) {
    var h = '', c = Math.floor(n / 100), d = Math.floor(n % 100 / 10), u = n % 10, i, j, puntos;
    for (i = 0; i < c; i++) h += '<span class="tm-caja">100</span>';
    for (i = 0; i < d; i++) { puntos = ''; for (j = 0; j < 10; j++) puntos += '<i></i>'; h += '<span class="tm-bolsa">' + puntos + '</span>'; }
    for (i = 0; i < u; i++) h += '<span class="tm-suelto"><i></i></span>';
    return '<div class="tm-bloques">' + h + '</div>';
  }
  function dado(n) {
    var pos = { 1: [4], 2: [0, 8], 3: [0, 4, 8], 4: [0, 2, 6, 8], 5: [0, 2, 4, 6, 8], 6: [0, 2, 3, 5, 6, 8] }[n], h = '', i;
    for (i = 0; i < 9; i++) h += '<i' + (pos.indexOf(i) >= 0 ? ' class="on"' : '') + '></i>';
    return '<span class="tm-dado" role="img" aria-label="Dado">' + h + '</span>';
  }

  // ---------- piezas comunes ----------
  // Varias vueltas del mismo juego; al terminar la última aparece "Siguiente".
  function rondas(ctx, total, armar) {
    var n = 0;
    function una() {
      ctx.escena.innerHTML = '<p class="tm-ronda">' + (n + 1) + ' de ' + total + '</p><div class="tm-juego"></div>';
      var caja = ctx.escena.querySelector('.tm-juego');
      armar(caja, n, function (texto) {
        n++;
        if (n >= total) { ctx.listo(texto || '¡Muy bien!'); return; }
        ctx.aviso(texto || '¡Muy bien!', true);
        var b = document.createElement('button'); b.type = 'button'; b.className = 'ts-boton fuerte tm-otra'; b.textContent = 'Seguir ▶';
        b.addEventListener('click', function () { ctx.aviso(''); una(); });
        ctx.escena.appendChild(b);
      });
    }
    una();
  }
  function opciones(ctx, caja, ops, correcta, listo, pinta) {
    var d = document.createElement('div'); d.className = 'tm-opciones';
    d.innerHTML = ops.map(function (o, i) { return '<button type="button" data-i="' + i + '"' + (String(o) === String(correcta) ? ' data-ok="1"' : '') + '>' + (pinta ? pinta(o) : o) + '</button>'; }).join('');
    caja.appendChild(d);
    d.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b || b.disabled) return;
      if (b.hasAttribute('data-ok')) { b.classList.add('bien'); [].forEach.call(d.children, function (x) { x.disabled = true; }); listo(); }
      else { b.classList.add('otra'); b.disabled = true; ctx.aviso('Probá otra vez.', false); }
    });
  }
  // Tocar en orden: cada toque correcto va ocupando su lugar.
  function enOrden(ctx, caja, orden, pinta, listo, op) {
    op = op || {};
    var sig = 0;
    caja.insertAdjacentHTML('beforeend', '<div class="tm-destino ' + (op.clase || '') + '">' + orden.map(function () { return '<span></span>'; }).join('') + '</div><div class="tm-banco ' + (op.clase || '') + '">' +
      desordenar(orden.map(function (x, i) { return i; })).map(function (i) { return '<button type="button" data-k="' + i + '">' + pinta(orden[i], i) + '</button>'; }).join('') + '</div>');
    var destino = caja.querySelector('.tm-destino'), banco = caja.querySelector('.tm-banco');
    banco.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      var i = Number(b.getAttribute('data-k'));
      if (op.alTocar) op.alTocar(orden[i]);
      if (String(orden[i]) !== String(orden[sig])) { b.classList.add('otra'); setTimeout(function () { b.classList.remove('otra'); }, 700); ctx.aviso('Esa todavía no. Probá otra.', false); return; }
      var hueco = destino.children[sig]; hueco.innerHTML = b.innerHTML; hueco.className = 'puesto'; b.parentNode.removeChild(b); ctx.aviso(''); sig++;
      if (sig === orden.length) listo();
    });
  }
  // Unir con su pareja: se toca uno de la izquierda y después el de la derecha (igual que en las actividades).
  function unirParejas(ctx, caja, pares, listo) {
    var izq = barajar(pares.map(function (p, i) { return i; })), der = izq.slice();
    do { der = barajar(der); } while (pares.length > 2 && der.some(function (x, k) { return x === izq[k]; }));
    caja.insertAdjacentHTML('beforeend', '<div class="tm-unir"><div>' + izq.map(function (i) { return '<button type="button" data-a="' + i + '">' + pares[i][0] + '</button>'; }).join('') + '</div><div>' +
      der.map(function (i) { return '<button type="button" data-b="' + i + '">' + pares[i][1] + '</button>'; }).join('') + '</div></div>');
    var raiz = caja.querySelector('.tm-unir'), sel = null, hechas = 0;
    raiz.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b || b.disabled) return;
      if (b.hasAttribute('data-a')) { if (sel) sel.classList.remove('elegida'); sel = b; b.classList.add('elegida'); ctx.aviso(''); return; }
      if (!sel) { ctx.aviso('Primero tocá uno de la izquierda.', false); return; }
      if (sel.getAttribute('data-a') !== b.getAttribute('data-b')) { b.classList.add('otra'); setTimeout(function () { b.classList.remove('otra'); }, 700); ctx.aviso('Esa no es su pareja. Probá otra.', false); return; }
      var color = COLORES[hechas % COLORES.length][1];
      [sel, b].forEach(function (x) { x.classList.remove('elegida'); x.classList.add('unida'); x.style.borderColor = color; x.style.boxShadow = '0 0 0 3px ' + color; x.disabled = true; });
      sel = null; ctx.aviso(''); if (++hechas === pares.length) listo();
    });
  }
  function consigna(ctx, tipo, titulo, ayuda, hablado) {
    ctx.titulos(tipo, titulo, ayuda, [{ decir: hablado || titulo + '. ' + ayuda }]);
    ctx.reproducir(ctx.consigna());
  }
  function hoja(ctx, archivo, texto) {
    return '<a class="ts-descargar" href="' + FICHAS + archivo + '" download="' + archivo + '"><span>⬇</span> ' + (texto || 'DESCARGAR LA HOJA') + '</a>' +
      '<div class="ts-fila"><a class="ts-boton" href="' + FICHAS + archivo + '" target="_blank" rel="noopener">🖨️ Imprimir</a></div>';
  }

  // ---------- figuras ----------
  var FIGURAS = {
    circulo: { nombre: 'círculo', d: 'M50 14 C70 14 86 30 86 50 C86 70 70 86 50 86 C30 86 14 70 14 50 C14 30 30 14 50 14', dato: 'Es redondo. No tiene lados rectos ni puntas.' },
    cuadrado: { nombre: 'cuadrado', d: 'M18 18 L82 18 L82 82 L18 82 L18 18', dato: 'Tiene 4 lados iguales y 4 puntas.' },
    triangulo: { nombre: 'triángulo', d: 'M50 14 L88 82 L12 82 L50 14', dato: 'Tiene 3 lados y 3 puntas.' },
    rectangulo: { nombre: 'rectángulo', d: 'M8 28 L92 28 L92 72 L8 72 L8 28', dato: 'Tiene 4 lados y 4 puntas: dos lados largos y dos cortos.' }
  };
  function figuraSvg(f, relleno, extra) { return '<svg viewBox="0 0 100 100" class="tm-figura ' + (extra || '') + '" aria-hidden="true"><path d="' + FIGURAS[f].d + ' Z" fill="' + (relleno || '#fff') + '" stroke="#000" stroke-width="4" stroke-linejoin="round"/></svg>'; }
  // Objetos dibujados con una forma clara.
  function obj(cuerpo) { return '<svg viewBox="0 0 100 100" class="tm-figura" aria-hidden="true">' + cuerpo + '</svg>'; }
  var B = ' stroke="#000" stroke-width="3" stroke-linejoin="round"';
  var OBJETOS = {
    circulo: [
      ['reloj', obj('<circle cx="50" cy="50" r="40" fill="#fff"' + B + '/><path d="M50 50 L50 22 M50 50 L70 60" fill="none"' + B + '/>')],
      ['pelota', obj('<circle cx="50" cy="50" r="40" fill="#e53935"' + B + '/><path d="M12 44 C35 60 65 60 88 44" fill="none" stroke="#fff" stroke-width="7"/>')],
      ['rueda', obj('<circle cx="50" cy="50" r="40" fill="#444"' + B + '/><circle cx="50" cy="50" r="17" fill="#ddd"' + B + '/>')]],
    cuadrado: [
      ['ventana', obj('<rect x="14" y="14" width="72" height="72" fill="#9fd3f2"' + B + '/><path d="M50 14 L50 86 M14 50 L86 50" fill="none"' + B + '/>')],
      ['dado', obj('<rect x="16" y="16" width="68" height="68" fill="#fff"' + B + '/><circle cx="33" cy="33" r="6"/><circle cx="50" cy="50" r="6"/><circle cx="67" cy="67" r="6"/>')],
      ['regalo', obj('<rect x="16" y="16" width="68" height="68" fill="#8e44ad"' + B + '/><path d="M44 16 H56 V84 H44 Z M16 44 H84 V56 H16 Z" fill="#fdd835"/>')]],
    triangulo: [
      ['porción de pizza', obj('<path d="M12 20 L88 20 L50 90 Z" fill="#fdd835"' + B + '/><circle cx="38" cy="36" r="7" fill="#e53935"/><circle cx="62" cy="36" r="7" fill="#e53935"/><circle cx="50" cy="56" r="7" fill="#e53935"/>')],
      ['techo', obj('<path d="M8 76 L50 20 L92 76 Z" fill="#c0563a"' + B + '/>')],
      ['banderín', obj('<path d="M14 18 L90 50 L14 82 Z" fill="#43a047"' + B + '/>')]],
    rectangulo: [
      ['puerta', obj('<rect x="28" y="8" width="44" height="84" fill="#8d5a3b"' + B + '/><circle cx="62" cy="52" r="5" fill="#fdd835"' + B + '/>')],
      ['libro', obj('<rect x="22" y="10" width="56" height="80" fill="#1e73d8"' + B + '/><rect x="32" y="22" width="36" height="12" fill="#fff"/>')],
      ['sobre', obj('<rect x="6" y="26" width="88" height="50" fill="#fff"' + B + '/><path d="M6 26 L50 56 L94 26" fill="none"' + B + '/>')]]
  };

  // El payaso: cada pieza es una figura.
  var PAYASO = [
    ['triangulo', 'M100 6 L138 72 L62 72 Z'], ['circulo', 'c100 8 9'], ['rectangulo', 'M52 72 H148 V86 H52 Z'],
    ['circulo', 'c100 128 42'], ['circulo', 'c84 116 8'], ['circulo', 'c116 116 8'], ['triangulo', 'M100 120 L112 141 L88 141 Z'], ['rectangulo', 'M82 148 H118 V158 H82 Z'],
    ['circulo', 'c48 118 15'], ['circulo', 'c152 118 15'],
    ['triangulo', 'M96 182 L62 168 L62 196 Z'], ['triangulo', 'M104 182 L138 168 L138 196 Z'], ['circulo', 'c100 182 9'],
    ['cuadrado', 'M68 196 H132 V260 H68 Z'], ['cuadrado', 'M91 206 H109 V224 H91 Z'], ['cuadrado', 'M91 234 H109 V252 H91 Z'],
    ['rectangulo', 'M20 202 H66 V220 H20 Z'], ['rectangulo', 'M134 202 H180 V220 H134 Z'],
    ['rectangulo', 'M72 262 H92 V312 H72 Z'], ['rectangulo', 'M108 262 H128 V312 H108 Z'],
    ['circulo', 'c76 322 13'], ['circulo', 'c124 322 13']
  ];
  var COLOR_FIG = { circulo: '#1e73d8', cuadrado: '#fdd835', triangulo: '#e53935', rectangulo: '#43a047' };

  // Tangram: las 7 piezas en un cuadrado de 8 × 8 y cada animal con las mismas piezas movidas. Vértices en el plano.
  var TANGRAM_PIEZAS = ['#e53935', '#1e73d8', '#43a047', '#fdd835', '#8e44ad', '#fb8c00', '#f06292'];

  // ---------- dibujos para pintar: cada parte es [color, forma, x del cartel, y del cartel] ----------
  function R(x, y, w, h) { return 'M' + x + ' ' + y + ' h' + w + ' v' + h + ' h' + (-w) + ' Z'; }
  function O(x, y, r) { return 'M' + (x - r) + ' ' + y + ' a' + r + ' ' + r + ' 0 1 0 ' + 2 * r + ' 0 a' + r + ' ' + r + ' 0 1 0 ' + (-2 * r) + ' 0 Z'; }
  function estrella(x, y, r) { var p = [], k, g, d; for (k = 0; k < 10; k++) { g = -Math.PI / 2 + k * Math.PI / 5; d = k % 2 ? r * 0.6 : r; p.push((x + d * Math.cos(g)).toFixed(1) + ' ' + (y + d * Math.sin(g)).toFixed(1)); } return 'M' + p.join(' L') + ' Z'; }
  var LAMINAS = {
    casa: { nombre: 'una casa', partes: [
      ['celeste', R(2, 2, 356, 326), 180, 38], ['verde', R(2, 328, 356, 90), 55, 375], ['amarillo', O(58, 70, 40), 58, 70],
      ['rojo', R(248, 78, 40, 100), 268, 108], ['rojo', 'M36 200 L180 76 L324 200 Z', 180, 160], ['amarillo', R(68, 200, 224, 164), 180, 230],
      ['azul', R(150, 262, 60, 102), 180, 312], ['azul', R(84, 240, 54, 54), 111, 267], ['azul', R(222, 240, 54, 54), 249, 267], ['verde', 'M150 364 L210 364 L262 418 L98 418 Z', 180, 392]] },
    pez: { nombre: 'un pez', partes: [
      ['celeste', R(2, 2, 356, 346), 150, 45], ['amarillo', R(2, 348, 356, 70), 180, 386],
      ['verde', 'M30 348 Q2 290 40 232 Q82 290 58 348 Z', 42, 305], ['verde', 'M302 348 Q278 292 318 240 Q358 292 334 348 Z', 319, 307],
      ['rojo', 'M255 200 L346 122 L330 200 L346 278 Z', 308, 200], ['rojo', 'M110 138 Q175 38 245 145 Z', 176, 108], ['rojo', 'M118 260 Q172 358 240 255 Z', 180, 298],
      ['naranja', 'M40 200 C75 100 225 100 275 200 C225 300 75 300 40 200 Z', 118, 238], ['verde', 'M172 126 Q212 200 172 274 L224 258 Q260 200 224 143 Z', 213, 200],
      ['amarillo', O(103, 180, 25), 103, 180], ['amarillo', O(55, 80, 26), 55, 80], ['amarillo', O(300, 62, 30), 300, 62]] },
    flor: { nombre: 'una flor', partes: [
      ['celeste', R(2, 2, 356, 330), 40, 36], ['verde', R(2, 332, 356, 86), 62, 382], ['verde', R(164, 205, 32, 165), 180, 310],
      ['verde', 'M164 300 Q104 225 52 270 Q108 345 164 300 Z', 108, 286], ['verde', 'M196 320 Q256 245 308 290 Q252 365 196 320 Z', 252, 306],
      ['rosa', O(180, 80, 40), 180, 68], ['violeta', O(241, 115, 40), 253, 108], ['rosa', O(241, 185, 40), 253, 192], ['violeta', O(180, 220, 40), 180, 232], ['rosa', O(119, 185, 40), 107, 192], ['violeta', O(119, 115, 40), 107, 108],
      ['amarillo', O(180, 150, 46), 180, 150], ['amarillo', 'M312 78 C268 20 262 90 292 90 C262 100 280 150 312 98 Z', 286, 70], ['amarillo', 'M312 78 C356 20 362 90 332 90 C362 100 344 150 312 98 Z', 338, 70]] },
    arbol: { nombre: 'un árbol con manzanas', partes: [
      ['celeste', R(2, 2, 356, 328), 318, 44], ['verde', R(2, 330, 356, 88), 62, 380], ['amarillo', O(48, 52, 38), 48, 52],
      ['marrón', 'M146 372 L158 232 L202 232 L214 372 Z', 180, 320],
      ['verde', O(110, 185, 72), 76, 205], ['verde', O(250, 185, 72), 284, 205], ['verde', O(180, 108, 86), 180, 58], ['verde', O(180, 192, 70), 180, 168],
      ['rojo', O(118, 135, 28), 118, 135], ['rojo', O(242, 135, 28), 242, 135], ['rojo', O(180, 233, 28), 180, 233], ['rojo', O(180, 114, 26), 180, 114]] },
    cohete: { nombre: 'un cohete', partes: [
      ['violeta', R(2, 2, 356, 416), 42, 192], ['amarillo', O(58, 70, 40), 58, 70], ['naranja', O(300, 90, 44), 300, 90], ['amarillo', estrella(62, 380, 34), 62, 382], ['amarillo', estrella(304, 262, 34), 304, 264],
      ['naranja', 'M134 322 Q142 390 180 418 Q218 390 226 322 Z', 180, 358],
      ['rojo', 'M130 218 L60 342 L132 316 Z', 108, 295], ['rojo', 'M230 218 L300 342 L228 316 Z', 252, 295],
      ['celeste', R(128, 138, 104, 184), 180, 285], ['rojo', 'M128 138 Q134 52 180 16 Q226 52 232 138 Z', 180, 98], ['amarillo', O(180, 200, 40), 180, 200]] },
    corazon: { nombre: 'un corazón con alas y corona', partes: [
      ['celeste', R(2, 2, 356, 416), 180, 380],
      ['violeta', 'M105 168 C60 80 2 120 20 175 C2 195 12 230 42 232 C32 262 70 285 118 248 Z', 54, 190], ['violeta', 'M255 168 C300 80 358 120 340 175 C358 195 348 230 318 232 C328 262 290 285 242 248 Z', 306, 190],
      ['rojo', 'M180 162 C150 100 70 112 76 186 C82 252 140 288 180 332 Z', 130, 208], ['rosa', 'M180 162 C210 100 290 112 284 186 C278 252 220 288 180 332 Z', 230, 208],
      ['amarillo', 'M118 112 L112 32 L148 66 L180 18 L212 66 L248 32 L242 112 Z', 180, 88]] }
  };
  function coloresDe(lam) { return unicos(lam.partes.map(function (p) { return p[0]; })); }

  // ---------- los ejercicios ----------
  var E = {};

  E.trazo = function (ctx, a) {
    var n = Number(a[0]), cifras = String(n).split('');
    consigna(ctx, 'Escribir en papel', 'Así se escribe el ' + n, 'Mirá dónde empieza y hacia dónde van las flechas. Después escribilo en tu hoja.',
      'Así se escribe el número ' + NOMBRES[n] + '. Mirá dónde empieza y hacia dónde van las flechas. Después descargá la hoja y escribilo.');
    ctx.escena.innerHTML = '<div class="ts-trazos tm-cifras">' + cifras.map(function () { return '<div class="ts-demo"></div>'; }).join('') + '</div>' + emojis(barajar(COSAS)[0], n) +
      hoja(ctx, 'trazo-' + n + '.pdf') + '<button type="button" class="ts-boton fuerte ts-hecho">✏️ Ya lo escribí en mi hoja</button>';
    var parar = cifras.map(function (c, i) {
      var caja = ctx.escena.querySelectorAll('.ts-demo')[i], f = ctx.demostrar(caja, CIFRAS[c], true);
      caja.querySelector('svg').setAttribute('aria-label', 'Cómo se escribe el ' + c);
      return f;
    });
    ctx.alSalir(function () { parar.forEach(function (f) { f(); }); });
    ctx.escena.querySelector('.ts-hecho').addEventListener('click', function () { this.disabled = true; ctx.listo(); });
  };

  // Qué casilleros quedan vacíos en la hoja y en la pantalla (siempre los mismos para el mismo tramo).
  function huecos(numeros, modo) {
    if (modo === 'copiar') return [];
    if (modo === 'solo') return numeros.slice(1);
    return numeros.filter(function (n, i) { return i > 0 && [1, 3, 4, 7, 8].indexOf(i % 10) >= 0; });
  }
  E.serie = function (ctx, a) {
    var l = limites(a[0]), modo = a[1], nums = rango(l[0], l[1]), vacios = huecos(nums, modo);
    var T = {
      copiar: ['Copiá los números', 'Mirá el modelo y copiá cada número en su casillero.'],
      faltan: ['Escribí los que faltan', 'Decí la serie en voz alta y escribí en la hoja los números que faltan.'],
      solo: ['Ahora vos solo', 'Empezá en el ' + miles(l[0]) + ' y escribí todos los números hasta el ' + miles(l[1]) + '.']
    }[modo];
    consigna(ctx, 'Escribir en papel', T[0] + ': del ' + miles(l[0]) + ' al ' + miles(l[1]), T[1] + ' La hoja es para imprimir.');
    ctx.escena.innerHTML = '<div class="tm-grilla">' + nums.map(function (n) { return '<span' + (vacios.indexOf(n) >= 0 ? ' class="tm-hueco"' : '') + '>' + (vacios.indexOf(n) >= 0 ? '' : miles(n)) + '</span>'; }).join('') + '</div>' +
      hoja(ctx, 'serie-' + a[0] + '-' + modo + '.pdf') +
      '<div class="ts-fila"><button type="button" class="ts-boton fuerte ts-hecho">✏️ Ya los escribí</button></div>';
    ctx.escena.querySelector('.ts-hecho').addEventListener('click', function () {
      this.disabled = true;
      [].forEach.call(ctx.escena.querySelectorAll('.tm-grilla span'), function (s, i) { s.textContent = miles(nums[i]); s.classList.toggle('revisar', vacios.indexOf(nums[i]) >= 0); s.classList.remove('tm-hueco'); });
      ctx.listo('Compará tu hoja con la pantalla.');
    });
  };

  E.contar = function (ctx, a) {
    var l = limites(a[0]), grupos = l[1] > 20, usados = [];
    consigna(ctx, 'Contar', '¿Cuántos hay?', grupos ? 'Contá primero los grupos grandes y después los sueltos.' : 'Contá uno por uno. Podés tocar cada dibujo para no contarlo dos veces.');
    rondas(ctx, 3, function (caja, i, fin) {
      var n, t = 0; do { n = azar(l[0], l[1]); t++; } while (usados.indexOf(n) >= 0 && t < 40); usados.push(n);
      caja.innerHTML = grupos ? bloques(n) : emojis(barajar(COSAS)[0], n);
      caja.addEventListener('click', function (e) { var s = e.target.closest('.tm-cosas span'); if (s) s.classList.toggle('contado'); });
      opciones(ctx, caja, cercanas(n, 4, 1), n, function () { fin('¡Muy bien! Hay ' + miles(n) + '.'); }, miles);
    });
  };

  E.colorear = function (ctx, a) {
    var l = limites(a[0]), lam = LAMINAS[a[1]], cols = coloresDe(lam), nums = barajar(rango(l[0], l[1])).slice(0, cols.length);
    pintar(ctx, lam, cols, function (k) { return miles(nums[k]); }, function (k) { return [miles(nums[k])]; });
    consigna(ctx, 'Pintar', 'Pintá según el número', 'Elegí un color y tocá todas las partes que tienen su número. Va a aparecer un dibujo.');
  };
  function pintar(ctx, lam, colores, enClave, enParte) {
    var barajados = barajar(colores);
    function hex(n) { return COLORES.filter(function (c) { return c[0] === n; })[0][1]; }
    var formas = '', carteles = '';
    lam.partes.forEach(function (p, i) {
      var k = colores.indexOf(p[0]);
      formas += '<path data-i="' + i + '" data-k="' + k + '" d="' + p[1] + '"/>';
    });
    lam.partes.forEach(function (p, i) {
      var k = colores.indexOf(p[0]), lineas = enParte(k);
      carteles += '<text data-i="' + i + '" x="' + p[2] + '" y="' + p[3] + '" class="' + (lineas.length > 1 ? 'doble' : '') + '">' + lineas.map(function (t, j) { return '<tspan x="' + p[2] + '" dy="' + (j ? '1em' : (lineas.length > 1 ? '-0.15em' : '0.35em')) + '">' + t + '</tspan>'; }).join('') + '</text>';
    });
    ctx.escena.innerHTML = '<div class="tm-clave">' + barajados.map(function (n) { var k = colores.indexOf(n); return '<button type="button" data-c="' + k + '"><i style="background:' + hex(n) + '"></i>' + enClave(k) + '<small>' + n + '</small></button>'; }).join('') +
      '</div><svg viewBox="0 0 360 420" class="tm-lamina">' + formas + carteles + '</svg>';
    var color = null, hechas = 0, svg = ctx.escena.querySelector('.tm-lamina');
    ctx.escena.querySelector('.tm-clave').addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      color = Number(b.getAttribute('data-c'));
      [].forEach.call(this.children, function (x) { x.classList.toggle('elegida', x === b); }); ctx.aviso('');
    });
    svg.addEventListener('click', function (e) {
      var b = e.target.closest('path[data-k]'); if (!b || b.hasAttribute('data-pintada')) return;
      if (color === null) { ctx.aviso('Primero elegí un color.', false); return; }
      if (Number(b.getAttribute('data-k')) !== color) { b.classList.add('otra'); setTimeout(function () { b.classList.remove('otra'); }, 600); ctx.aviso('Esa parte va de otro color.', false); return; }
      b.setAttribute('data-pintada', '1'); b.style.fill = hex(colores[color]); ctx.aviso('');
      svg.querySelector('text[data-i="' + b.getAttribute('data-i') + '"]').style.display = 'none';
      if (++hechas === lam.partes.length) ctx.listo('¡Apareció ' + lam.nombre + '!');
    });
  }

  // Unir: igual (mismo número), nombre (cifra y palabra), desarmar (45 = 40 + 5), valor (centenas, decenas y unidades), cuenta.
  E.unir = function (ctx, a) {
    var clase = a[0], l = limites(a[1]);
    var T = {
      igual: ['Uní los números iguales', 'Tocá un número de un lado y después el mismo número del otro.'],
      nombre: ['Uní cada número con su nombre', 'Tocá un número y después la palabra que le corresponde.'],
      desarmar: ['Uní cada número con su suma', 'Tocá un número y después la suma que lo arma.'],
      valor: ['Uní cada número con sus partes', 'Tocá un número y después sus centenas, decenas y unidades.']
    }[clase];
    consigna(ctx, 'Unir', T[0], T[1]);
    rondas(ctx, 2, function (caja, i, fin) {
      var cand = rango(l[0], l[1]);
      if (clase === 'desarmar') cand = cand.filter(function (n) { return n % 10 && n > 10; });
      var nums = barajar(cand).slice(0, 4);
      // Con números grandes se mezclan parecidos (mismas cifras en otro orden) para tener que mirar bien.
      if (clase === 'igual' && l[1] > 20) nums = unicos(nums.concat(nums.map(function (n) { var s = String(n); return Number(s.split('').reverse().join('')); }).filter(function (n) { return n >= l[0] && n <= l[1]; }))).slice(0, 4);
      unirParejas(ctx, caja, nums.map(function (n) {
        var c = Math.floor(n / 100), d = Math.floor(n % 100 / 10), u = n % 10, d2;
        if (clase === 'nombre') d2 = NOMBRES[n];
        else if (clase === 'desarmar') d2 = (n - u) + ' + ' + u;
        else if (clase === 'valor') d2 = '<small>' + c + ' centena' + (c === 1 ? '' : 's') + ', ' + d + ' decena' + (d === 1 ? '' : 's') + ' y ' + u + ' unidad' + (u === 1 ? '' : 'es') + '</small>';
        else d2 = miles(n);
        return [miles(n), d2];
      }), fin);
    });
  };

  E.ordenar = function (ctx, a) {
    var l = limites(a[0]), baja = a[1] === 'baja', salteados = l[1] - l[0] > 9;
    consigna(ctx, 'Ordenar', 'Ordená las tarjetas', 'Tocá las tarjetas ' + (baja ? 'del número más grande al más chico.' : 'del número más chico al más grande.'));
    rondas(ctx, 2, function (caja, i, fin) {
      var cuantas = l[1] <= 5 ? 5 : 6, nums;
      if (salteados) nums = barajar(rango(l[0], l[1])).slice(0, cuantas);
      else if (l[1] - l[0] + 1 <= 10 && i === 1) nums = rango(l[0], l[1]);
      else { var ini = azar(l[0], Math.max(l[0], l[1] - cuantas + 1)); nums = rango(ini, Math.min(l[1], ini + cuantas - 1)); }
      nums.sort(function (x, y) { return baja ? y - x : x - y; });
      enOrden(ctx, caja, nums, miles, fin);
    });
  };

  E.cantidad = function (ctx, a) {
    var l = limites(a[0]);
    consigna(ctx, 'Número y cantidad', 'Cada número con su cantidad', 'Contá cada grupo. Tocá el número y después el grupo que tiene esa cantidad.');
    rondas(ctx, 2, function (caja, i, fin) {
      var nums = barajar(rango(l[0], l[1])).slice(0, l[1] > 20 ? 4 : 3), cosa = barajar(COSAS)[0];
      unirParejas(ctx, caja, nums.map(function (n) { return [miles(n), l[1] > 12 ? bloques(n) : emojis(cosa, n)]; }), fin);
    });
  };

  E.masmenos = function (ctx, a) {
    var l = limites(a[0]);
    consigna(ctx, 'Comparar', '¿Dónde hay más? ¿Dónde hay menos?', 'Leé o escuchá la pregunta, mirá los grupos y tocá uno.', 'Mirá los grupos y tocá el que te pido.');
    rondas(ctx, 4, function (caja, i, fin) {
      var mas = i % 2 === 0, cuantos = i < 2 ? 2 : 3, nums = barajar(rango(l[0], l[1])).slice(0, cuantos), cosa = barajar(COSAS)[0];
      var r = (mas ? Math.max : Math.min).apply(null, nums), pregunta = '¿Dónde hay ' + (mas ? 'más' : 'menos') + '?';
      caja.innerHTML = '<p class="tm-pregunta">' + pregunta + '</p>';
      ctx.decir(pregunta);
      opciones(ctx, caja, nums, r, function () { fin('¡Muy bien! Ahí hay ' + miles(r) + ', es la cantidad ' + (mas ? 'más grande' : 'más chica') + '.'); }, function (n) { return l[1] > 20 ? bloques(n) : emojis(cosa, n); });
      caja.querySelector('.tm-opciones').classList.add('tm-grupos');
    });
  };

  E.tachar = function (ctx, a) {
    var meta = Number(a[0]);
    consigna(ctx, 'Contar y tachar', 'Dejá ' + meta + ': tachá los que sobran', 'Contá hasta ' + meta + '. Tocá los que sobran para tacharlos y después tocá Listo.');
    rondas(ctx, 2, function (caja, i, fin) {
      var total = meta + azar(2, meta > 10 ? 6 : 5);
      caja.innerHTML = emojis(barajar(COSAS)[0], total) + '<button type="button" class="ts-boton fuerte tm-listo">✓ Listo</button>';
      caja.querySelector('.tm-cosas').classList.add('tm-de-diez');
      caja.querySelector('.tm-cosas').addEventListener('click', function (e) { var s = e.target.closest('span'); if (s) { s.classList.toggle('tachado'); ctx.aviso(''); } });
      caja.querySelector('.tm-listo').addEventListener('click', function () {
        var quedan = total - caja.querySelectorAll('.tachado').length;
        if (quedan !== meta) { ctx.aviso(quedan > meta ? 'Todavía quedan más de ' + meta + '. Contá otra vez.' : 'Tachaste de más. Tocá uno tachado para recuperarlo.', false); return; }
        this.disabled = true; caja.querySelector('.tm-cosas').style.pointerEvents = 'none';
        fin('¡Muy bien! Quedaron ' + meta + ' y sobraban ' + (total - meta) + '.');
      });
    });
  };

  E.serpiente = function (ctx, a) {
    var l = limites(a[0]), paso = Number(a[1] || 1), nums = rango(l[0], l[1], paso);
    consigna(ctx, 'Contar', 'La serpiente de los números', 'Contá desde la cola' + (paso > 1 ? ' de ' + paso + ' en ' + paso : '') + '. Tocá abajo los números que faltan, en orden.');
    rondas(ctx, 2, function (caja, i, fin) {
      var tramo = nums.length > 20 ? nums.slice(azar(0, nums.length - 20)).slice(0, 20) : nums;
      var faltan = barajar(tramo.slice(1)).slice(0, Math.min(tramo.length - 1, i === 0 ? 4 : 7)).sort(function (x, y) { return x - y; });
      var COL = 5, filas = [], k;
      for (k = 0; k < tramo.length; k += COL) filas.push(tramo.slice(k, k + COL));
      caja.innerHTML = '<div class="tm-serpiente">' + filas.map(function (f, j) {
        return '<div class="tm-lomo' + (j % 2 ? ' vuelta' : '') + (j < filas.length - 1 ? ' dobla' : '') + '">' + f.map(function (n) {
          var hueco = faltan.indexOf(n) >= 0;
          return '<span data-n="' + n + '"' + (hueco ? ' class="tm-hueco"' : '') + '>' + (hueco ? '?' : miles(n)) + '</span>';
        }).join('') + (j === filas.length - 1 ? '<b aria-hidden="true">🐍</b>' : '') + '</div>';
      }).join('') + '</div><div class="tm-banco">' + desordenar(faltan).map(function (n) { return '<button type="button" data-v="' + n + '">' + miles(n) + '</button>'; }).join('') + '</div>';
      var sig = 0;
      function marcar() { var s = caja.querySelector('[data-n="' + faltan[sig] + '"]'); if (s) s.classList.add('ahora'); }
      marcar();
      caja.querySelector('.tm-banco').addEventListener('click', function (e) {
        var b = e.target.closest('button'); if (!b) return;
        if (Number(b.getAttribute('data-v')) !== faltan[sig]) { b.classList.add('otra'); setTimeout(function () { b.classList.remove('otra'); }, 700); ctx.aviso('Mirá el número de antes del casillero marcado.', false); return; }
        var s = caja.querySelector('[data-n="' + faltan[sig] + '"]'); s.textContent = miles(faltan[sig]); s.className = 'puesto'; b.parentNode.removeChild(b); ctx.aviso(''); sig++;
        if (sig === faltan.length) fin('¡Completaste la serpiente!'); else marcar();
      });
    });
  };

  E.tabla = function (ctx, a) {
    var l = limites(a[0]);
    consigna(ctx, 'Tabla numérica', 'Completá la tabla', 'Tocá un casillero vacío y después el número que va ahí.');
    rondas(ctx, 2, function (caja, i, fin) {
      var largo = Math.min(l[1] - l[0] + 1, 30), ini = l[0] + 10 * azar(0, Math.max(0, Math.floor((l[1] - l[0] + 1 - largo) / 10))), nums = rango(ini, ini + largo - 1);
      var faltan = barajar(nums.slice(1)).slice(0, Math.min(nums.length - 1, i === 0 ? 5 : 8));
      caja.innerHTML = '<div class="tm-tabla">' + nums.map(function (n) { var h = faltan.indexOf(n) >= 0; return h ? '<button type="button" class="tm-hueco" data-n="' + n + '"></button>' : '<span>' + miles(n) + '</span>'; }).join('') +
        '</div><div class="tm-banco">' + desordenar(faltan).map(function (n) { return '<button type="button" data-v="' + n + '">' + miles(n) + '</button>'; }).join('') + '</div>';
      var sel = null, hechas = 0, tabla = caja.querySelector('.tm-tabla');
      function elegir(b) { if (sel) sel.classList.remove('ahora'); sel = b; if (b) b.classList.add('ahora'); }
      elegir(tabla.querySelector('.tm-hueco'));
      tabla.addEventListener('click', function (e) { var b = e.target.closest('button.tm-hueco'); if (b) elegir(b); });
      caja.querySelector('.tm-banco').addEventListener('click', function (e) {
        var b = e.target.closest('button'); if (!b || !sel) return;
        if (b.getAttribute('data-v') !== sel.getAttribute('data-n')) { b.classList.add('otra'); setTimeout(function () { b.classList.remove('otra'); }, 700); ctx.aviso('Mirá el número de al lado.', false); return; }
        sel.textContent = miles(Number(b.getAttribute('data-v'))); sel.className = 'puesto'; sel.disabled = true; b.parentNode.removeChild(b); sel = null; ctx.aviso('');
        if (++hechas === faltan.length) fin('¡Tabla completa!'); else elegir(tabla.querySelector('.tm-hueco'));
      });
    });
  };

  E.recta = function (ctx, a) {
    var l = limites(a[0]), paso = Number(a[1] || 1), usados = [];
    consigna(ctx, 'Recta numérica', 'Ubicá en la recta', 'Mirá los números que ya están y tocá la rayita donde va el número que te pido.');
    rondas(ctx, 4, function (caja, i, fin) {
      var todos = rango(l[0], l[1], paso), ventana = todos.length > 11 ? todos.slice(azar(0, todos.length - 11)).slice(0, 11) : todos;
      var libres = ventana.slice(1, -1).filter(function (n) { return usados.indexOf(n) < 0; });
      var n = barajar(libres.length ? libres : ventana.slice(1, -1))[0]; usados.push(n);
      var medio = ventana[Math.floor(ventana.length / 2)];
      caja.innerHTML = '<p class="tm-pregunta">¿Dónde va el <b>' + miles(n) + '</b>?</p><div class="tm-recta">' + ventana.map(function (v, k) {
        var visto = k === 0 || k === ventana.length - 1 || (i < 2 && v === medio && v !== n);
        return '<button type="button" data-n="' + v + '"><i></i><span>' + (visto ? miles(v) : '') + '</span></button>';
      }).join('') + '</div>';
      ctx.decir('¿Dónde va el ' + n + '?');
      var r = caja.querySelector('.tm-recta');
      r.addEventListener('click', function (e) {
        var b = e.target.closest('button'); if (!b || r.classList.contains('lista')) return;
        if (Number(b.getAttribute('data-n')) !== n) { b.classList.add('otra'); setTimeout(function () { b.classList.remove('otra'); }, 700); ctx.aviso('Contá las rayitas desde el ' + miles(ventana[0]) + (paso > 1 ? ', de ' + paso + ' en ' + paso : '') + '.', false); return; }
        r.classList.add('lista'); b.classList.add('puesto'); b.querySelector('span').textContent = miles(n); fin('¡Muy bien! Ahí va el ' + miles(n) + '.');
      });
    });
  };

  E.dados = function (ctx, a) {
    var clase = a[0];
    if (clase === 'numero') {
      consigna(ctx, 'Contar con dados', 'El dado con número', 'Mirá el número y tocá el dado que tiene esa cantidad de puntos.');
      rondas(ctx, 4, function (caja, i, fin) {
        var r = azar(1, 6);
        caja.innerHTML = '<div class="tm-dados"><span class="tm-dado num">' + r + '</span></div>';
        opciones(ctx, caja, barajar([r].concat(barajar(rango(1, 6).filter(function (n) { return n !== r; })).slice(0, 2))), r, function () { fin('¡Muy bien! Ese dado tiene ' + r + '.'); }, dado);
      });
      return;
    }
    consigna(ctx, 'Contar con dados', clase === 'uno' ? '¿Cuánto salió en el dado?' : '¿Cuánto suman los dados?', clase === 'uno' ? 'Contá los puntos.' : clase === 'cifras' ? 'Contá los puntos de un dado, o empezá desde el número, y seguí con el otro.' : 'Contá los puntos de los dos dados.');
    rondas(ctx, 4, function (caja, i, fin) {
      var x = azar(1, 6), y = azar(1, 6), r = clase === 'uno' ? x : x + y;
      caja.innerHTML = '<div class="tm-dados">' + (clase === 'uno' ? dado(x) : (clase === 'cifras' ? '<span class="tm-dado num">' + x + '</span>' : dado(x)) + '<b>+</b>' + dado(y)) + '</div>';
      opciones(ctx, caja, cercanas(r, 4, 1), r, function () { fin(clase === 'uno' ? '¡Muy bien! Salió ' + r + '.' : '¡Muy bien! ' + x + ' + ' + y + ' = ' + r + '.'); });
    });
  };

  E.sumadib = function (ctx, a) {
    var max = Number(a[0]);
    consigna(ctx, 'Sumar', 'Sumá con los dibujos', 'Contá un grupo, seguí contando con el otro y elegí cuántos son en total.');
    rondas(ctx, 4, function (caja, i, fin) {
      var x = azar(1, Math.min(9, max - 1)), y = azar(1, Math.min(9, max - x)), cosa = barajar(COSAS)[0];
      caja.innerHTML = '<div class="tm-cuenta"><div>' + emojis(cosa, x) + '<strong>' + x + '</strong></div><b>+</b><div>' + emojis(cosa, y) + '<strong>' + y + '</strong></div></div>';
      opciones(ctx, caja, cercanas(x + y, 4, 1), x + y, function () { fin('¡Muy bien! ' + x + ' + ' + y + ' = ' + (x + y) + '.'); });
    });
  };

  // Cuentas por nivel. Devuelve [a, b, ayuda que explica el paso a paso].
  var CUENTAS = {
    una: function () { var x = azar(1, 8), y = azar(1, 9 - x); return [x, y]; },
    una20: function () { var x = azar(2, 9), y = azar(2, 9); return [x, y]; },
    decenas: function () { var x = azar(1, 8), y = azar(1, 9 - x); return [x * 10, y * 10]; },
    centenas: function () { if (Math.random() < 0.5) { var x = azar(1, 8), y = azar(1, 9 - x); return [x * 100, y * 100]; } var d = azar(1, 8), e = azar(1, 9 - d), c = azar(1, 8) * 100; return [c + d * 10, e * 10]; },
    dos: function () { var d = azar(1, 7), e = azar(1, 8 - d + 1), u = azar(0, 8), v = azar(1, 9 - u); return [d * 10 + u, e * 10 + v]; },
    tres: function () { var c = azar(1, 4), f = azar(1, 4), d = azar(0, 8), e = azar(0, 9 - d), u = azar(0, 8), v = azar(1, 9 - u); return [c * 100 + d * 10 + u, f * 100 + e * 10 + v]; },
    llevar: function () { var d = azar(1, 7), e = azar(1, 8 - d), u = azar(2, 9), v = azar(10 - u, 9); return [d * 10 + u, e * 10 + v]; }
  };
  function explicar(x, y) {
    var r = x + y;
    if (x < 10 && y < 10) return 'Empezá en ' + x + ' y contá ' + y + ' más: llegás a ' + r + '.';
    var partes = [[100, 'centenas'], [10, 'decenas'], [1, 'unidades']], txt = [];
    var ux = x % 10, uy = y % 10;
    if (ux + uy >= 10) {
      var dx = Math.floor(x / 10) % 10, dy = Math.floor(y / 10) % 10;
      return 'Primero las unidades: ' + ux + ' + ' + uy + ' = ' + (ux + uy) + '. Son 1 decena y ' + (ux + uy - 10) + ' unidades: escribís ' + (ux + uy - 10) + ' y te llevás 1 decena. Después las decenas: ' + dx + ' + ' + dy + ' + 1 que te llevaste = ' + (dx + dy + 1) + '. Da ' + r + '.';
    }
    partes.slice().reverse().forEach(function (p) {
      var a = Math.floor(x / p[0]) % 10, b = Math.floor(y / p[0]) % 10;
      if (x >= p[0] || y >= p[0]) txt.push(p[1] + ': ' + a + ' + ' + b + ' = ' + (a + b));
    });
    return 'Sumá cada parte con la suya. ' + txt.join('; ') + '. Juntas forman ' + miles(r) + '.';
  }
  E.suma = function (ctx, a) {
    var clase = a[0], columnas = a[1] === 'columnas';
    var ayuda = { una: 'Si querés, usá los dedos.', una20: 'Empezá en el primer número y seguí contando.', decenas: 'Contá las decenas.', centenas: 'Sumá centenas con centenas y decenas con decenas.', dos: 'Sumá unidades con unidades y decenas con decenas.', tres: 'Sumá cada cifra con la de su mismo lugar.', llevar: 'Empezá por las unidades. Si llegan a 10 o más, te llevás una decena.' }[clase];
    consigna(ctx, 'Sumar', 'Resolvé la suma', ayuda);
    rondas(ctx, 4, function (caja, i, fin) {
      var c = CUENTAS[clase](), x = c[0], y = c[1], r = x + y;
      caja.innerHTML = columnas ? '<div class="tm-columnas"><span>' + x + '</span><span>+ ' + y + '</span><span class="raya">?</span></div>' : '<p class="tm-suma">' + miles(x) + ' + ' + miles(y) + ' = ?</p>';
      var ops = cercanas(r, 4, 1);
      opciones(ctx, caja, ops, r, function () {
        caja.insertAdjacentHTML('beforeend', '<p class="tm-explica">' + explicar(x, y) + '</p>'); fin('¡Muy bien! Da ' + miles(r) + '.');
      }, miles);
    });
  };

  E.pintasuma = function (ctx, a) {
    var clase = a[0], lam = LAMINAS[a[1]], cols = coloresDe(lam), res = [];
    var t = 0;
    while (res.length < cols.length && t++ < 500) { var c = CUENTAS[clase](), r = c[0] + c[1]; if (res.indexOf(r) < 0) res.push(r); }
    function otra(r) {
      var paso = clase === 'decenas' ? 10 : 1, x, y;
      if (clase === 'llevar') { for (var k = 0; k < 400; k++) { var q = CUENTAS.llevar(); y = r - q[0]; if (y > 0 && q[0] % 10 + y % 10 >= 10) return [String(q[0]), '+' + y]; } x = r - 9; return [String(x), '+9']; }
      x = paso * azar(1, Math.max(1, r / paso - 1)); y = r - x; return [String(x), '+' + y];
    }
    pintar(ctx, lam, cols, function (k) { return res[k]; }, function (k) { return otra(res[k]); });
    consigna(ctx, 'Sumar y pintar', 'Pintá resolviendo las sumas', 'Resolvé la cuenta de cada parte y pintala con el color de su resultado.');
  };

  E.diez = function (ctx) {
    consigna(ctx, 'Sumar', 'Todas suman 10', 'Las piezas están desordenadas. Uní cada una con la que le falta para sumar 10.');
    rondas(ctx, 2, function (caja, i, fin) {
      var base = barajar(rango(1, 9)).slice(0, 5);
      unirParejas(ctx, caja, base.map(function (n) { return i === 0 ? [dedos(n), String(10 - n)] : [String(n), String(10 - n)]; }), function () { fin('¡Muy bien! Cada par suma 10.'); });
      caja.querySelector('.tm-unir').classList.add('tm-piezas');
    });
  };
  function dedos(n) { var h = '', i; for (i = 0; i < 10; i++) h += '<i' + (i < n ? ' class="on"' : '') + '></i>'; return '<span class="tm-marco">' + h + '</span><small>' + n + '</small>'; }

  E.globos = function (ctx, a) {
    var l = limites(a[0]);
    consigna(ctx, 'Decenas', 'Armá decenas de globos', 'Tocá 10 globos y atalos. Repetí hasta que no se pueda armar otro grupo. Después contá.',
      'Tocá diez globos y atalos con el botón. Repetí hasta que no se pueda armar otro grupo de diez. Después contá cuántos globos hay.');
    rondas(ctx, 2, function (caja, i, fin) {
      var n = azar(l[0], l[1]); if (n % 10 === 0) n += azar(1, 9); if (n > l[1]) n -= 10;
      var ataduras = 0, dec = Math.floor(n / 10);
      caja.innerHTML = '<div class="tm-globos">' + rango(1, n).map(function () { return '<button type="button" aria-label="globo"></button>'; }).join('') + '</div><button type="button" class="ts-boton fuerte tm-atar">🎀 Atar 10</button><div class="tm-despues"></div>';
      var g = caja.querySelector('.tm-globos'), atar = caja.querySelector('.tm-atar');
      g.addEventListener('click', function (e) {
        var b = e.target.closest('button'); if (!b || b.hasAttribute('data-atado')) return;
        if (!b.classList.contains('elegida') && g.querySelectorAll('.elegida').length >= 10) { ctx.aviso('Ya tenés 10. Tocá Atar 10.', false); return; }
        b.classList.toggle('elegida'); var m = g.querySelectorAll('.elegida').length; atar.textContent = '🎀 Atar 10 (tenés ' + m + ')'; ctx.aviso('');
      });
      atar.addEventListener('click', function () {
        var m = g.querySelectorAll('.elegida');
        if (m.length !== 10) { ctx.aviso('Para atar necesitás justo 10. Tenés ' + m.length + '.', false); return; }
        var color = COLORES[[0, 1, 3, 4, 5, 7, 2, 6, 8][ataduras % 9]][1];
        [].forEach.call(m, function (b) { b.classList.remove('elegida'); b.setAttribute('data-atado', ataduras); b.style.background = color; });
        // Los atados quedan juntos, al principio.
        [].slice.call(m).reverse().forEach(function (b) { g.insertBefore(b, g.querySelector('button:not([data-atado])')); });
        ataduras++; atar.textContent = '🎀 Atar 10'; ctx.aviso('¡Una decena! Llevás ' + ataduras + '.', true);
        if (ataduras < dec) return;
        atar.hidden = true;
        var despues = caja.querySelector('.tm-despues');
        despues.innerHTML = '<p class="tm-pregunta">Armaste ' + dec + (dec === 1 ? ' decena' : ' decenas') + ' y sobran ' + (n % 10) + '. ¿Cuántos globos hay en total?</p>';
        ctx.decir('¿Cuántos globos hay en total?');
        opciones(ctx, despues, cercanas(n, 4, 1), n, function () { fin('¡Muy bien! ' + dec + (dec === 1 ? ' decena es ' : ' decenas son ') + dec * 10 + ', y ' + (n % 10) + ' más: ' + n + '.'); });
      });
    });
  };

  // Rompecabezas: un dibujo cortado en tiras; se arma poniendo los números en orden.
  var PAISAJES = ['paisaje', 'globo', 'mar'];
  function paisaje(cual) {
    var base = '<rect width="300" height="150" fill="#bfe6fb"/>';
    if (cual === 'mar') return base + '<rect y="62" width="300" height="88" fill="#1e73d8"/><path d="M60 100 C95 70 160 70 190 100 C160 130 95 130 60 100 Z" fill="#fb8c00" stroke="#000" stroke-width="3"/><path d="M188 100 L232 74 L232 126 Z" fill="#fb8c00" stroke="#000" stroke-width="3"/><circle cx="92" cy="92" r="6"/><circle cx="255" cy="30" r="18" fill="#fdd835"/><path d="M250 120 q10 -14 20 0 t20 0" fill="none" stroke="#fff" stroke-width="4"/>';
    if (cual === 'globo') return base + '<circle cx="150" cy="58" r="50" fill="#e53935" stroke="#000" stroke-width="3"/><path d="M150 8 C120 30 120 85 150 108 C180 85 180 30 150 8" fill="#fdd835"/><path d="M122 98 L138 124 M178 98 L162 124" stroke="#000" stroke-width="3"/><rect x="134" y="124" width="32" height="22" fill="#8d5a3b"/><ellipse cx="48" cy="40" rx="32" ry="14" fill="#fff"/><ellipse cx="252" cy="82" rx="36" ry="15" fill="#fff"/>';
    return base + '<circle cx="252" cy="32" r="20" fill="#fdd835"/><path d="M0 110 C60 70 120 90 170 112 C220 80 265 85 300 105 L300 150 L0 150 Z" fill="#43a047"/><rect x="56" y="82" width="58" height="46" fill="#fff" stroke="#000" stroke-width="3"/><path d="M48 84 L85 52 L122 84 Z" fill="#c0563a" stroke="#000" stroke-width="3"/><rect x="76" y="100" width="18" height="28" fill="#8d5a3b"/><rect x="198" y="84" width="12" height="46" fill="#8d5a3b"/><circle cx="204" cy="72" r="28" fill="#2e7d32"/>';
  }
  E.romp = function (ctx, a) {
    var l = limites(a[0]), paso = Number(a[1] || 1), cuantas = 10;
    var todos = rango(l[0], l[1], paso);
    consigna(ctx, 'Rompecabezas', paso > 1 ? 'Rompecabezas de ' + paso + ' en ' + paso : 'Armá el rompecabezas', 'Tocá las piezas ' + (paso > 1 ? 'contando de ' + paso + ' en ' + paso + '.' : 'con los números en orden.') + ' También podés imprimirlo, recortarlo y armarlo en la mesa.');
    var archivo = 'romp-' + a[0] + (paso > 1 ? '-de' + paso : '') + '.pdf';
    var cual = PAISAJES[(l[0] + paso) % 3];
    rondas(ctx, 1, function (caja, i, fin) {
      var nums = todos.slice(0, cuantas);
      enOrden(ctx, caja, nums, function (n, k) {
        return '<svg viewBox="' + (k * 300 / nums.length) + ' 0 ' + (300 / nums.length) + ' 150" preserveAspectRatio="none" aria-hidden="true">' + paisaje(cual) + '</svg><b>' + miles(n) + '</b>';
      }, function () { caja.querySelector('.tm-destino').classList.add('armado'); fin('¡Armaste el dibujo!'); }, { clase: 'tm-tiras' });
    });
    var extra = document.createElement('div'); extra.innerHTML = hoja(ctx, archivo, 'DESCARGAR PARA RECORTAR'); ctx.escena.appendChild(extra);
  };

  E.tamanos = function (ctx, a) {
    var largo = a[0] === 'largo';
    consigna(ctx, 'Ordenar', largo ? 'Ordená por largo' : 'Ordená por tamaño', largo ? 'Tocá las cintas de la más corta a la más larga.' : 'Tocá los dibujos del más chico al más grande.');
    rondas(ctx, 3, function (caja, i, fin) {
      var cuantos = i === 0 ? 3 : i === 1 ? 4 : 5, tam = rango(1, cuantos), cosa = barajar(['🐘', '🐻', '🌳', '🏠', '🎈', '🐟', '🚗', '🐢'])[0], color = barajar(COLORES.slice(0, 6))[0][1];
      var alReves = i === 2;
      var orden = alReves ? tam.slice().reverse() : tam;
      if (alReves) caja.innerHTML = '<p class="tm-pregunta">Ahora al revés: ' + (largo ? 'de la más larga a la más corta.' : 'del más grande al más chico.') + '</p>';
      if (alReves) ctx.decir('Ahora al revés.');
      enOrden(ctx, caja, orden, function (t) {
        return largo ? '<i class="tm-cinta" style="width:' + (t * 18 + 6) + '%;background:' + color + '"></i>' : '<span style="font-size:' + (1 + (t - 1) * 0.65) + 'rem">' + cosa + '</span>';
      }, fin, { clase: largo ? 'tm-largos' : 'tm-tamanos' });
    });
  };

  var DIAS = ['lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado', 'domingo'];
  E.dias = function (ctx) {
    consigna(ctx, 'La semana', 'Ordená los días de la semana', 'Empezá por el lunes. Al tocar un día, lo escuchás.');
    rondas(ctx, 2, function (caja, i, fin) {
      if (i === 0) { enOrden(ctx, caja, DIAS, function (d) { return d; }, function () { fin('¡La semana completa!'); }, { clase: 'tm-dias', alTocar: ctx.decir }); return; }
      var k = azar(0, 6), despues = Math.random() < 0.5, r = DIAS[(k + (despues ? 1 : 6)) % 7], p = '¿Qué día viene ' + (despues ? 'después' : 'antes') + ' del ' + DIAS[k] + '?';
      caja.innerHTML = '<p class="tm-pregunta">' + p + '</p>'; ctx.decir(p);
      opciones(ctx, caja, barajar([r].concat(barajar(DIAS.filter(function (d) { return d !== r && d !== DIAS[k]; })).slice(0, 2))), r, function () { fin('¡Muy bien! Es el ' + r + '.'); });
    });
  };

  E.figuras = function (ctx, a) {
    var cuales = a[0].split('-');
    consigna(ctx, 'Figuras', 'Mirá cómo se dibuja cada figura', 'Tocá una figura para ver cómo se dibuja y escuchar su nombre. Dibujala en el aire con el dedo.');
    ctx.escena.innerHTML = '<div class="tm-elegir-fig">' + cuales.map(function (f) { return '<button type="button" data-f="' + f + '">' + figuraSvg(f, COLOR_FIG[f]) + '<b>' + FIGURAS[f].nombre + '</b></button>'; }).join('') + '</div><div class="tm-dibuja"></div>';
    var vistas = {}, lienzo = ctx.escena.querySelector('.tm-dibuja'), pregunto = false;
    ctx.escena.querySelector('.tm-elegir-fig').addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b || pregunto) return;
      var f = b.getAttribute('data-f');
      lienzo.innerHTML = '<svg viewBox="0 0 100 100" class="tm-lienzo"><path d="' + FIGURAS[f].d + '" fill="none" stroke="#e0e0e0" stroke-width="5"/><path class="tm-trazo" d="' + FIGURAS[f].d + '" fill="none" stroke="#000" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" pathLength="100"/><circle r="4" fill="#e53935" cx="' + FIGURAS[f].d.split(' ')[0].slice(1) + '" cy="' + FIGURAS[f].d.split(' ')[1] + '"/></svg>' +
        '<p class="tm-nombre">' + FIGURAS[f].nombre + '</p><p class="tm-explica">' + FIGURAS[f].dato + '</p>';
      ctx.decir(FIGURAS[f].nombre + '. ' + FIGURAS[f].dato);
      vistas[f] = true;
      if (Object.keys(vistas).length === cuales.length && !ctx.escena.querySelector('.tm-probar')) {
        var p = document.createElement('button'); p.type = 'button'; p.className = 'ts-boton fuerte tm-probar'; p.textContent = '¿Me acuerdo los nombres? ▶';
        p.addEventListener('click', function () {
          pregunto = true;
          rondas(ctx, cuales.length, (function () { var orden = barajar(cuales); return function (caja, i, fin) {
            var f2 = orden[i];
            caja.innerHTML = '<p class="tm-pregunta">¿Cómo se llama?</p>' + figuraSvg(f2, '#fff', 'grande');
            opciones(ctx, caja, barajar(cuales), f2, function () { fin('¡Muy bien! Es el ' + FIGURAS[f2].nombre + '.'); }, function (x) { return FIGURAS[x].nombre; });
          }; })());
        });
        ctx.escena.appendChild(p);
      }
    });
  };

  E.clasificar = function (ctx, a) {
    var cuales = a[0].split('-');
    consigna(ctx, 'Figuras', '¿Qué forma tiene?', 'Mirá cada objeto y tocá la caja que tiene su misma forma.');
    var cosas = barajar([].concat.apply([], cuales.map(function (f) { return barajar(OBJETOS[f]).slice(0, cuales.length > 3 ? 2 : 3).map(function (o) { return [f, o[0], o[1]]; }); })));
    ctx.escena.innerHTML = '<p class="tm-ronda"></p><div class="tm-objeto"></div><div class="tm-cajas">' + cuales.map(function (f) { return '<button type="button" data-f="' + f + '">' + figuraSvg(f) + '<b>' + FIGURAS[f].nombre + '</b><small></small></button>'; }).join('') + '</div>';
    var k = 0;
    function poner() { ctx.escena.querySelector('.tm-ronda').textContent = (k + 1) + ' de ' + cosas.length; ctx.escena.querySelector('.tm-objeto').innerHTML = cosas[k][2] + '<b>' + cosas[k][1] + '</b>'; }
    poner();
    ctx.escena.querySelector('.tm-cajas').addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b || k >= cosas.length) return;
      var f = b.getAttribute('data-f');
      if (f !== cosas[k][0]) { b.classList.add('otra'); setTimeout(function () { b.classList.remove('otra'); }, 700); ctx.aviso('Mirá los lados y las puntas. ' + FIGURAS[f].dato, false); return; }
      b.querySelector('small').insertAdjacentHTML('beforeend', cosas[k][2]); ctx.aviso('¡Sí! Tiene forma de ' + FIGURAS[f].nombre + '.', true); k++;
      if (k < cosas.length) poner(); else { ctx.escena.querySelector('.tm-objeto').innerHTML = ''; ctx.listo('¡Guardaste todo!'); }
    });
  };

  function pieza(p, k) {
    if (p[1].charAt(0) === 'c') { var n = p[1].slice(1).split(' '); return '<circle data-i="' + k + '" data-f="' + p[0] + '" cx="' + n[0] + '" cy="' + n[1] + '" r="' + n[2] + '"/>'; }
    return '<path data-i="' + k + '" data-f="' + p[0] + '" d="' + p[1] + '"/>';
  }
  E.payaso = function (ctx) {
    var cuales = ['circulo', 'cuadrado', 'triangulo', 'rectangulo'];
    consigna(ctx, 'Figuras', 'Pintá el payaso de figuras', 'Cada figura va de un color. Elegí el color y pintá todas las figuras iguales.');
    ctx.escena.innerHTML = '<div class="tm-clave">' + cuales.map(function (f) { return '<button type="button" data-c="' + f + '">' + figuraSvg(f, COLOR_FIG[f]) + '<small>' + FIGURAS[f].nombre + '</small></button>'; }).join('') +
      '</div><svg viewBox="0 -4 200 344" class="tm-payaso">' + PAYASO.map(pieza).join('') + '</svg>';
    var color = null, hechas = 0;
    ctx.escena.querySelector('.tm-clave').addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      color = b.getAttribute('data-c'); ctx.decir(FIGURAS[color].nombre);
      [].forEach.call(this.children, function (x) { x.classList.toggle('elegida', x === b); }); ctx.aviso('');
    });
    ctx.escena.querySelector('.tm-payaso').addEventListener('click', function (e) {
      var p = e.target.closest('[data-f]'); if (!p || p.hasAttribute('data-pintada')) return;
      if (!color) { ctx.aviso('Primero elegí un color.', false); return; }
      if (p.getAttribute('data-f') !== color) { ctx.aviso('Esa figura no es un ' + FIGURAS[color].nombre + '.', false); return; }
      p.setAttribute('data-pintada', '1'); p.style.fill = COLOR_FIG[color]; ctx.aviso('');
      if (++hechas === PAYASO.length) ctx.listo('¡Qué lindo quedó el payaso!');
    });
  };

  function poligono(pts, color, i) { return '<polygon data-p="' + i + '" points="' + pts.map(function (p) { return p.join(','); }).join(' ') + '" fill="' + color + '" stroke="#000" stroke-width="0.12" stroke-linejoin="round"/>'; }
  function lienzoTangram(piezas, cuantas, clase) {
    var xs = [], ys = [];
    piezas.forEach(function (pz) { pz.forEach(function (p) { xs.push(p[0]); ys.push(p[1]); }); });
    var x0 = Math.min.apply(null, xs) - 0.4, y0 = Math.min.apply(null, ys) - 0.4, w = Math.max.apply(null, xs) - x0 + 0.4, h = Math.max.apply(null, ys) - y0 + 0.4;
    return '<svg viewBox="' + [x0, y0, w, h].join(' ') + '" class="tm-tangram ' + (clase || '') + '">' + piezas.map(function (pz, i) { return i < cuantas ? poligono(pz, TANGRAM_PIEZAS[i], i) : '<polygon points="' + pz.map(function (p) { return p.join(','); }).join(' ') + '" fill="#e4e4e4" stroke="#e4e4e4" stroke-width="0.12"/>'; }).join('') + '</svg>';
  }
  var NOMBRE_PIEZA = ['el primer triángulo grande', 'el otro triángulo grande', 'el triángulo mediano', 'un triángulo chico', 'el otro triángulo chico', 'el cuadrado', 'el romboide'];
  E.tangram = function (ctx, a) {
    var cual = a[0], T = tangram(), fig = T.animales[cual];
    consigna(ctx, 'Tangram', 'Armá ' + fig.nombre + ' con el tangram', 'Descargá las piezas, recortalas y seguí en la pantalla cómo se arma, pieza por pieza.');
    var n = 0;
    ctx.escena.innerHTML = hoja(ctx, 'tangram.pdf', 'DESCARGAR LAS PIEZAS') + '<div class="tm-doble"><div><small>Las 7 piezas</small>' + lienzoTangram(T.cuadrado, 7, 'chico') + '</div><div><small>Así queda</small>' + lienzoTangram(fig.piezas, 7, 'chico') + '</div></div>' +
      '<div class="tm-armado"></div><button type="button" class="ts-boton fuerte tm-pieza">Poner la primera pieza ▶</button>';
    var boton = ctx.escena.querySelector('.tm-pieza'), armado = ctx.escena.querySelector('.tm-armado');
    armado.innerHTML = lienzoTangram(fig.piezas, 0);
    boton.addEventListener('click', function () {
      n++; armado.innerHTML = lienzoTangram(fig.piezas, n);
      var nueva = armado.querySelector('[data-p="' + (n - 1) + '"]'); nueva.classList.add('nueva'); nueva.parentNode.appendChild(nueva);
      ctx.aviso('Pieza ' + n + ' de 7: poné ' + NOMBRE_PIEZA[n - 1] + '.', true); ctx.decir('Poné ' + NOMBRE_PIEZA[n - 1] + '.');
      boton.textContent = 'Siguiente pieza ▶';
      if (n === 7) { boton.hidden = true; ctx.listo('¡Armaste ' + fig.nombre + '!'); }
    });
  };
  function tangram() { return typeof window !== 'undefined' && window.WaveTangram ? window.WaveTangram : require('./taller-tangram.js'); }

  // ---------- varios pasos seguidos: cada uno es una pregunta con opciones ----------
  function pasos(ctx, caja, lista, fin) {
    var k = 0, zona = document.createElement('div'); zona.className = 'tm-despues'; caja.appendChild(zona);
    function uno() {
      var p = lista[k], d = document.createElement('div'); d.className = 'tm-despues';
      if (p.pregunta) d.innerHTML = '<p class="tm-pregunta chica">' + p.pregunta + '</p>';
      zona.appendChild(d);
      opciones(ctx, d, p.ops, p.ok, function () {
        ctx.aviso(''); if (p.al) p.al();
        d.querySelector('.tm-opciones').remove();
        if (p.pregunta) d.insertAdjacentHTML('beforeend', '<p class="tm-respondido">✔ ' + (p.pinta ? p.pinta(p.ok) : p.ok) + '</p>'); else d.remove();
        k++; if (k < lista.length) uno(); else fin();
      }, p.pinta);
      if (p.clase) d.querySelector('.tm-opciones').classList.add(p.clase);
    }
    uno();
  }
  function contar_(desde, cuantos, paso) { var l = [], i; for (i = 1; i <= cuantos; i++) l.push(miles(desde + i * paso)); return l.join(', '); }
  // Explica una resta paso a paso (con canje en las unidades si hace falta).
  function explicarResta(x, y) {
    var r = x - y;
    if (x <= 20) return 'Había ' + x + ' y se van ' + y + '. Contá para atrás ' + y + (y === 1 ? ' vez: ' : ' veces: ') + contar_(x, y, -1) + '. Quedan ' + r + '.';
    if (x % 10 === 0 && y % 10 === 0 && x < 100) return x / 10 + ' decenas menos ' + y / 10 + ' decenas son ' + r / 10 + ' decenas: ' + r + '.';
    var cx = Math.floor(x / 100), cy = Math.floor(y / 100), dx = Math.floor(x / 10) % 10, dy = Math.floor(y / 10) % 10, ux = x % 10, uy = y % 10, t = '';
    if (ux < uy) { t = 'Unidades: ' + ux + ' − ' + uy + ' no alcanza. Abrís una decena: las ' + dx + ' decenas quedan en ' + (dx - 1) + ' y tenés ' + (ux + 10) + ' unidades. ' + (ux + 10) + ' − ' + uy + ' = ' + (ux + 10 - uy) + '. '; dx -= 1; }
    else t = 'Unidades: ' + ux + ' − ' + uy + ' = ' + (ux - uy) + '. ';
    t += 'Decenas: ' + dx + ' − ' + dy + ' = ' + (dx - dy) + '. ';
    if (x >= 100) t += 'Centenas: ' + cx + ' − ' + cy + ' = ' + (cx - cy) + '. ';
    return t + 'Quedan ' + miles(r) + '.';
  }
  var RESTAS = {
    una: function () { var x = azar(3, 10); return [x, azar(1, x - 1)]; },
    decenas: function () { var x = azar(3, 9); return [x * 10, azar(1, x - 1) * 10]; },
    memoria: function () { var d = azar(3, 9), u = azar(2, 9), e = azar(1, d - 1); return [d * 10 + u, Math.random() < 0.5 ? e * 10 : azar(1, u)]; },
    columnas: function () { var c = azar(3, 9), d = azar(2, 9), u = azar(2, 9); return [c * 100 + d * 10 + u, azar(1, c - 1) * 100 + azar(1, d) * 10 + azar(1, u)]; },
    canje: function () { var c = azar(3, 9), d = azar(3, 9), u = azar(0, 7); return [c * 100 + d * 10 + u, azar(1, c - 1) * 100 + azar(0, d - 2) * 10 + azar(u + 1, 9)]; }
  };

  // ---------- anterior y siguiente ----------
  E.vecinos = function (ctx, a) {
    var l = limites(a[0]), usados = [];
    consigna(ctx, 'Anterior y siguiente', '¿Qué número va antes y cuál va después?', 'El anterior va antes. El siguiente va después. Completá los vagones.');
    rondas(ctx, 4, function (caja, i, fin) {
      var n, t = 0; do { n = azar(l[0] + 1, l[1] - 1); if (i === 3 && l[1] > 20) { n = 10 * azar(Math.ceil((l[0] + 1) / 10), Math.floor((l[1] - 1) / 10)); } t++; } while (usados.indexOf(n) >= 0 && t < 40); usados.push(n);
      var faltan = i === 0 ? [2] : i === 1 ? [0] : [0, 2];
      caja.innerHTML = '<div class="tm-tren">' + [n - 1, n, n + 1].map(function (v, k) { var h = faltan.indexOf(k) >= 0; return '<span data-k="' + k + '"' + (h ? ' class="tm-hueco"' : '') + '>' + (h ? '?' : miles(v)) + '</span>'; }).join('') + '</div>';
      pasos(ctx, caja, faltan.map(function (k) {
        var r = n + k - 1;
        return { pregunta: k === 0 ? '¿Cuál es el anterior del ' + miles(n) + '?' : '¿Cuál es el siguiente del ' + miles(n) + '?', ops: cercanas(r, 4, 0), ok: r, pinta: miles, al: function () { var s = caja.querySelector('.tm-tren [data-k="' + k + '"]'); s.textContent = miles(r); s.className = 'puesto'; } };
      }), function () {
        fin('¡Muy bien! ' + faltan.map(function (k) { return k === 0 ? 'El anterior del ' + miles(n) + ' es ' + miles(n - 1) + ': va antes, es uno menos.' : 'El siguiente del ' + miles(n) + ' es ' + miles(n + 1) + ': va después, es uno más.'; }).join(' '));
      });
    });
  };

  // ---------- sucesiones: sucesion.<desde-hasta>.<salto>[.baja] ----------
  E.sucesion = function (ctx, a) {
    var l = limites(a[0]), salto = Number(a[1]), baja = a[2] === 'baja', s = baja ? -salto : salto;
    consigna(ctx, 'Sucesiones', baja ? 'La serie baja' : 'Seguí la serie', 'Mirá cuánto cambia de un número al otro. El salto es siempre igual.');
    rondas(ctx, 4, function (caja, i, fin) {
      var largo = 6, tope = Math.max(0, Math.floor((l[1] - l[0]) / salto) - (largo - 1)), ini = l[0] + salto * azar(0, tope);
      var nums = rango(0, largo - 1).map(function (k) { return ini + k * salto; }); if (baja) nums.reverse();
      var faltan = i < 2 ? [4, 5] : i === 2 ? [2, 4] : [];
      caja.innerHTML = '<div class="tm-tren largo">' + nums.map(function (v, k) { var h = faltan.indexOf(k) >= 0; return '<span data-k="' + k + '"' + (h ? ' class="tm-hueco"' : '') + '>' + (h ? '?' : miles(v)) + '</span>'; }).join('') + '</div>';
      var regla = 'De un número al otro ' + (baja ? 'restás ' : 'sumás ') + salto + ': ' + miles(nums[0]) + (baja ? ' − ' : ' + ') + salto + ' = ' + miles(nums[1]) + '.';
      if (!faltan.length) {
        var otros = [1, 2, 5, 10, 100].filter(function (v) { return v !== salto; });
        pasos(ctx, caja, [{ pregunta: '¿De cuánto en cuánto ' + (baja ? 'baja' : 'sube') + '?', ops: barajar([salto].concat(barajar(otros).slice(0, 2))), ok: salto, pinta: function (v) { return 'De ' + v + ' en ' + v; } }], function () { fin('¡Muy bien! ' + regla); });
        return;
      }
      pasos(ctx, caja, faltan.map(function (k) {
        return { pregunta: 'Tocá el número del vagón ' + (k + 1) + '.', ops: unicos(cercanas(nums[k], 3, 0).concat([nums[k] + s, nums[k] - s].filter(function (v) { return v >= 0; }))).slice(0, 4).sort(function () { return Math.random() - 0.5; }), ok: nums[k], pinta: miles, al: function () { var v = caja.querySelector('.tm-tren [data-k="' + k + '"]'); v.textContent = miles(nums[k]); v.className = 'puesto'; } };
      }), function () { fin('¡Muy bien! ' + regla); });
    });
  };

  // ---------- series con figuras y colores ----------
  function giro(p) { var c = [[26, 26], [74, 26], [74, 74], [26, 74]][p % 4]; return '<svg viewBox="0 0 100 100" class="tm-figura" aria-hidden="true"><path d="M4 4 H96 V96 H4 Z M50 4 V96 M4 50 H96" fill="#fff" stroke="#000" stroke-width="4"/><circle cx="' + c[0] + '" cy="' + c[1] + '" r="14"/></svg>'; }
  E.patron = function (ctx, a) {
    var clase = a[0];
    consigna(ctx, 'Series', '¿Qué sigue?', 'Mirá la serie, descubrí qué se repite y tocá lo que sigue.');
    rondas(ctx, 4, function (caja, i, fin) {
      var molde = [[0, 1], [0, 0, 1], [0, 1, 1], [0, 1, 2]][i], cosas, pinta, ops, ok, serie, largo = molde.length * 2 + 1, que;
      if (clase === 'giro') {
        var ini = azar(0, 3), s = i % 2 ? 3 : 1; serie = rango(0, 4).map(function (k) { return (ini + k * s) % 4; }); ok = (ini + 5 * s) % 4; ops = barajar([0, 1, 2, 3]); pinta = giro; que = 'El punto avanza un cuadradito cada vez, siempre para el mismo lado.';
      } else {
        if (clase === 'colores') { cosas = barajar(COLORES.slice(0, 6)).slice(0, 3); pinta = function (k) { return '<i class="tm-bola" style="background:' + cosas[k][1] + '"></i><small>' + cosas[k][0] + '</small>'; }; }
        else { cosas = barajar(['circulo', 'cuadrado', 'triangulo', 'rectangulo']).slice(0, 3); pinta = function (k) { return figuraSvg(cosas[k], COLOR_FIG[cosas[k]]); }; }
        serie = rango(0, largo - 1).map(function (k) { return molde[k % molde.length]; }); ok = molde[largo % molde.length]; ops = barajar(i === 3 ? [0, 1, 2] : [0, 1, 2]);
        que = 'Se repite siempre el mismo grupo de ' + molde.length + ': ' + molde.map(function (k) { return clase === 'colores' ? cosas[k][0] : FIGURAS[cosas[k]].nombre; }).join(', ') + '.';
      }
      caja.innerHTML = '<div class="tm-patron">' + serie.map(function (k) { return '<span>' + pinta(k) + '</span>'; }).join('') + '<span class="tm-hueco">?</span></div>';
      pasos(ctx, caja, [{ pregunta: '¿Cuál va en el lugar del ?', ops: ops, ok: ok, pinta: pinta, clase: 'tm-chicas' }], function () { fin('¡Muy bien! ' + que); });
    });
  };

  // ---------- situaciones problemáticas: problema.<tipo>.<nivel> ----------
  var QUIEN = ['Sofi', 'Tomi', 'Ana', 'Lucas', 'Mora', 'Bruno', 'Lola', 'Nico'];
  var QUE = [['🍎', 'manzanas', 'a'], ['🎈', 'globos', 'o'], ['⭐', 'estrellas', 'a'], ['⚽', 'pelotas', 'a'], ['🍪', 'galletitas', 'a'], ['🚗', 'autitos', 'o'], ['🌸', 'flores', 'a'], ['🐟', 'peces', 'o']];
  function numeros(nivel, resta) {
    if (nivel === '10') { if (resta) { var x = azar(4, 10); return [x, azar(1, x - 1)]; } var p = azar(2, 7); return [p, azar(2, 10 - p)]; }
    if (nivel === '20') { if (resta) { var y = azar(11, 18); return [y, azar(2, 8)]; } return [azar(5, 11), azar(3, 8)]; }
    // Con números grandes: de 10 en 10, hasta 990.
    var c = azar(3, 8), d = azar(1, 8);
    if (resta) return [c * 100 + d * 10, azar(1, c - 1) * 100 + azar(0, d) * 10];
    c = azar(1, 4); d = azar(1, 5);
    return [c * 100 + d * 10, azar(1, 4) * 100 + azar(1, 9 - d) * 10];
  }
  function cuenta(x, op, y) { return miles(x) + ' ' + op + ' ' + miles(y); }
  function expl(x, op, y) {
    if (op !== '+') return explicarResta(x, y);
    if (x < 100 && y < 100) return explicar(x, y);
    return 'Decenas: ' + Math.floor(x / 10) % 10 + ' + ' + Math.floor(y / 10) % 10 + ' = ' + (Math.floor(x / 10) % 10 + Math.floor(y / 10) % 10) + '. Centenas: ' + Math.floor(x / 100) + ' + ' + Math.floor(y / 100) + ' = ' + (Math.floor(x / 100) + Math.floor(y / 100)) + '. Las unidades son 0. Da ' + miles(x + y) + '.';
  }
  var PROBLEMAS = {
    juntar: function (q, o, cosa, n) { var v = numeros(n, false); return { t: q + ' tiene ' + miles(v[0]) + ' ' + cosa[1] + ' y ' + o + ' tiene ' + miles(v[1]) + '.', p: '¿Cuánt' + cosa[2] + 's ' + cosa[1] + ' tienen entre los dos?', x: v[0], y: v[1], op: '+', porque: 'Como juntamos lo de los dos, sumamos.', r: 'Entre los dos tienen {r} ' + cosa[1] + '.', dib: 'dos' }; },
    agregar: function (q, o, cosa, n) { var v = numeros(n, false); return { t: q + ' tiene ' + miles(v[0]) + ' ' + cosa[1] + '. ' + o + ' le regala ' + miles(v[1]) + ' más.', p: '¿Cuánt' + cosa[2] + 's tiene ahora ' + q + '?', x: v[0], y: v[1], op: '+', porque: 'Como llegan más, sumamos.', r: q + ' ahora tiene {r} ' + cosa[1] + '.', dib: 'dos' }; },
    quitar: function (q, o, cosa, n) { var v = numeros(n, true), como = barajar(['Regala', 'Pierde', 'Le da a ' + o])[0]; return { t: q + ' tiene ' + miles(v[0]) + ' ' + cosa[1] + '. ' + como + ' ' + miles(v[1]) + '.', p: '¿Cuánt' + cosa[2] + 's le quedan?', x: v[0], y: v[1], op: '−', porque: 'Como se van, restamos.', r: 'A ' + q + ' le quedan {r} ' + cosa[1] + '.', dib: 'tachar' }; },
    comparar: function (q, o, cosa, n) { var v = numeros(n, true); return { t: q + ' tiene ' + miles(v[0]) + ' ' + cosa[1] + ' y ' + o + ' tiene ' + miles(v[1]) + '.', p: '¿Cuánt' + cosa[2] + 's más tiene ' + q + '?', x: v[0], y: v[1], op: '−', porque: 'Para saber cuántos más, al número grande le restamos el chico.', r: q + ' tiene {r} ' + cosa[1] + ' más que ' + o + '.', dib: 'comparar' }; },
    completar: function (q, o, cosa, n) { var v = numeros(n, true); return { t: q + ' quiere juntar ' + miles(v[0]) + ' ' + cosa[1] + '. Ya tiene ' + miles(v[1]) + '.', p: '¿Cuánt' + cosa[2] + 's le faltan?', x: v[0], y: v[1], op: '−', porque: 'Lo que falta es lo que quiere menos lo que ya tiene.', r: 'A ' + q + ' le faltan {r} ' + cosa[1] + '.', comprobar: true }; },
    dospasos: function (q, o, cosa) {
      // Ninguna de las dos cuentas necesita llevarse ni canjear.
      function n(c, d) { return c * 100 + d * 10; }
      if (Math.random() < 0.5) {
        var c = azar(4, 7), d = azar(2, 6), e = azar(1, c - 1), f = azar(0, d), g = azar(1, 9 - (c - e)), h = azar(0, 9 - (d - f));
        var x = n(c, d), z = n(e, f), y = n(g, h);
        return { t: q + ' tenía ' + x + ' ' + cosa[1] + '. Vendió ' + z + '. Después hizo ' + y + ' más.', p: '¿Cuánt' + cosa[2] + 's tiene ahora?', x: x, y: z, op: '−', porque: 'Primero se van: restamos.', segundo: { y: y, op: '+', porque: 'Después hace más: sumamos.' }, r: q + ' ahora tiene {r} ' + cosa[1] + '.' };
      }
      var a = azar(2, 4), b = azar(1, 4), i = azar(1, 4), j = azar(1, 4), k = azar(1, a + i - 1), l = azar(0, b + j);
      return { t: q + ' tenía ' + n(a, b) + ' ' + cosa[1] + '. Hizo ' + n(i, j) + ' más. Después vendió ' + n(k, l) + '.', p: '¿Cuánt' + cosa[2] + 's le quedan?', x: n(a, b), y: n(i, j), op: '+', porque: 'Primero hace más: sumamos.', segundo: { y: n(k, l), op: '−', porque: 'Después se van: restamos.' }, r: 'Le quedan {r} ' + cosa[1] + '.' };
    },
    datos: function (q, o, cosa, n) {
      var tipo = barajar(['juntar', 'quitar', 'agregar'])[0], b = PROBLEMAS[tipo](q, o, cosa, n), edad = azar(6, 9), v = azar(2, 5);
      var sobra = barajar([[q + ' tiene ' + edad + ' años.', 'Los años de ' + q], ['En la casa de ' + q + ' hay ' + v + ' ventanas.', 'Las ventanas de la casa'], ['Hoy es el día ' + azar(11, 28) + '.', 'El día que es hoy']])[0];
      var cuantos = 'Cuánt' + cosa[2] + 's ' + cosa[1];
      b.sobra = sobra[1]; b.utiles = [cuantos + ' tiene ' + q, tipo === 'juntar' ? cuantos + ' tiene ' + o : tipo === 'quitar' ? cuantos + ' se van' : cuantos + ' le regalan'];
      var corte = b.t.indexOf('. ') + 2; b.t = corte > 1 ? b.t.slice(0, corte) + sobra[0] + ' ' + b.t.slice(corte) : b.t + ' ' + sobra[0]; return b;
    }
  };
  function dibujoProblema(P, cosa) {
    if (!P.dib || P.x + (P.op === '+' ? P.y : 0) > 20) return '';
    if (P.dib === 'dos') return '<div class="tm-cuenta"><div>' + emojis(cosa[0], P.x) + '</div><div>' + emojis(cosa[0], P.y) + '</div></div>';
    if (P.dib === 'comparar') return '<div class="tm-filas">' + [P.x, P.y].map(function (m, k) { return '<div><b>' + P.quienes[k] + '</b>' + emojis(cosa[0], m) + '</div>'; }).join('') + '</div>';
    var h = emojis(cosa[0], P.x), k = 0; return '<div class="tm-de-diez">' + h.replace(/<span>/g, function () { k++; return k > P.x - P.y ? '<span class="tachado">' : '<span>'; }) + '</div>';
  }
  E.problema = function (ctx, a) {
    var tipo = a[0], nivel = a[1];
    consigna(ctx, 'Problemas', 'Resolvé la situación', 'Escuchá o leé la historia. Primero pensá qué cuenta hay que hacer y después resolvela.');
    var turnos = barajar(['juntar', 'agregar', 'quitar', 'comparar', 'completar']);
    if (tipo === 'mezcla') turnos = barajar(['juntar', 'quitar', 'comparar', 'completar']);
    rondas(ctx, tipo === 'dospasos' ? 3 : 4, function (caja, i, fin) {
      var t = tipo === 'mezcla' ? turnos[i % turnos.length] : tipo, dos = barajar(QUIEN).slice(0, 2), cosa = barajar(QUE)[0], P = PROBLEMAS[t](dos[0], dos[1], cosa, nivel);
      P.quienes = dos;
      var conDibujo = nivel !== 'grande' && i < 2;
      caja.innerHTML = '<div class="tm-historia"><p>' + P.t + '</p><p><b>' + P.p + '</b></p></div><button type="button" class="ts-boton tm-oir">🔊 Escuchar la historia</button>' + (conDibujo ? dibujoProblema(P, cosa) : '');
      var voz = P.t + ' ' + P.p; ctx.decir(voz); caja.querySelector('.tm-oir').addEventListener('click', function () { ctx.decir(voz); });
      var r1 = P.op === '+' ? P.x + P.y : P.x - P.y, lista = [], final = r1;
      if (P.sobra) lista.push({ pregunta: '¿Qué dato NO sirve para contestar?', ops: barajar([P.sobra].concat(P.utiles)), ok: P.sobra, clase: 'tm-textos' });
      function elegir(x, op, y, titulo) {
        var otra = op === '+' ? '−' : '+';
        // Antes de aprender a restar no se pregunta qué cuenta es.
        if (a[2] === 'solosuma') return;
        lista.push({ pregunta: titulo, ops: barajar([cuenta(x, op, y), cuenta(x, otra, y)].filter(function (c, k) { return !(k === 1 && otra === '−' && y > x); }).concat(otra === '−' && y > x ? [cuenta(y, '−', x)] : [])), ok: cuenta(x, op, y) });
      }
      function resolver(x, op, y) { var r = op === '+' ? x + y : x - y; lista.push({ pregunta: '¿Cuánto es ' + cuenta(x, op, y) + '?', ops: cercanas(r, 4, 0), ok: r, pinta: miles }); }
      elegir(P.x, P.op, P.y, P.segundo ? 'Paso 1: ¿qué cuenta hacemos primero?' : '¿Qué cuenta hacemos?'); resolver(P.x, P.op, P.y);
      if (P.segundo) { var s = P.segundo; final = s.op === '+' ? r1 + s.y : r1 - s.y; elegir(r1, s.op, s.y, 'Paso 2: con ese resultado, ¿qué cuenta hacemos?'); resolver(r1, s.op, s.y); }
      pasos(ctx, caja, lista, function () {
        var texto = (P.sobra ? 'Ese dato no hacía falta. ' : '') + P.porque + ' ' + cuenta(P.x, P.op, P.y) + ' = ' + miles(r1) + '. ' + expl(P.x, P.op, P.y);
        if (P.comprobar) texto += ' Para comprobar: ' + miles(P.y) + ' + ' + miles(r1) + ' = ' + miles(P.x) + '.';
        if (P.segundo) texto += ' ' + P.segundo.porque + ' ' + cuenta(r1, P.segundo.op, P.segundo.y) + ' = ' + miles(final) + '. ' + expl(r1, P.segundo.op, P.segundo.y);
        caja.insertAdjacentHTML('beforeend', '<p class="tm-explica">' + texto + '</p><p class="tm-contesta">Respuesta: ' + P.r.replace('{r}', miles(final)) + '</p>');
        fin('¡Resolviste el problema!');
      });
    });
  };
  // Problemas con varias soluciones: encontrar todas las formas de repartir en dos grupos.
  E.soluciones = function (ctx) {
    consigna(ctx, 'Problemas', 'Hay más de una respuesta', 'Buscá distintas maneras de armar el número con dos platos.');
    rondas(ctx, 2, function (caja, i, fin) {
      var n = azar(7, 10), halladas = [];
      var t = barajar(QUIEN)[0] + ' pone ' + n + ' galletitas en dos platos. En cada plato hay al menos una.';
      caja.innerHTML = '<div class="tm-historia"><p>' + t + '</p><p><b>¿Cómo puede repartirlas? Encontrá 3 maneras distintas.</b></p></div><div class="tm-halladas"></div><p class="tm-pregunta chica">Tocá cuántas van en el primer plato.</p>';
      ctx.decir(t + ' Encontrá tres maneras distintas.');
      var d = document.createElement('div'); d.className = 'tm-opciones tm-chicas tm-varias'; d.innerHTML = rango(1, n - 1).map(function (k) { return '<button type="button" data-v="' + k + '">' + k + '</button>'; }).join(''); caja.appendChild(d);
      d.addEventListener('click', function (e) {
        var b = e.target.closest('button'); if (!b || b.disabled) return;
        var k = Number(b.getAttribute('data-v')); halladas.push(k); b.disabled = true; b.classList.add('bien');
        caja.querySelector('.tm-halladas').insertAdjacentHTML('beforeend', '<p>' + k + ' en un plato y ' + (n - k) + ' en el otro: ' + k + ' + ' + (n - k) + ' = ' + n + '</p>');
        if (halladas.length === 3) { [].forEach.call(d.children, function (x) { x.disabled = true; }); fin('¡Muy bien! Las tres dan ' + n + ': el problema tiene varias soluciones.'); }
      });
    });
  };

  // ---------- parejas que suman un número, y dominó ----------
  E.parejas = function (ctx, a) {
    var meta = Number(a[0]);
    consigna(ctx, 'Sumar', 'Parejas que suman ' + meta, 'Uní cada número con el que le falta para sumar ' + meta + '.');
    rondas(ctx, 2, function (caja, i, fin) {
      var base = barajar(rango(1, meta - 1)).slice(0, 4);
      unirParejas(ctx, caja, base.map(function (n) { return [String(n), String(meta - n)]; }), function () { fin('¡Muy bien! ' + base.map(function (n) { return n + ' + ' + (meta - n) + ' = ' + meta; }).join('; ') + '.'); });
    });
  };
  function puntos(n) {
    var P = { 0: [], 1: [4], 2: [0, 8], 3: [0, 4, 8], 4: [0, 2, 6, 8], 5: [0, 2, 4, 6, 8], 6: [0, 2, 3, 5, 6, 8], 7: [0, 2, 3, 4, 5, 6, 8], 8: [0, 1, 2, 3, 5, 6, 7, 8], 9: [0, 1, 2, 3, 4, 5, 6, 7, 8] }[n], h = '', i;
    for (i = 0; i < 9; i++) h += '<i' + (P.indexOf(i) >= 0 ? ' class="on"' : '') + '></i>';
    return '<span class="tm-mitad" role="img" aria-label="puntos">' + h + '</span>';
  }
  E.domino = function (ctx, a) {
    var meta = Number(a[0]), usados = [];
    consigna(ctx, 'Dominó', 'Completá la ficha: ' + meta + ' puntos', 'Cada ficha tiene que tener ' + meta + ' puntos en total. Elegí la mitad que falta.');
    rondas(ctx, 4, function (caja, i, fin) {
      var x, t = 0; do { x = azar(Math.max(1, meta - 9), Math.min(9, meta - 1)); t++; } while (usados.indexOf(x) >= 0 && t < 30); usados.push(x);
      var y = meta - x, alReves = i % 2 === 1, vacia = '<span class="tm-mitad vacia">?</span>';
      caja.innerHTML = '<div class="tm-ficha-domino">' + (alReves ? vacia + puntos(x) : puntos(x) + vacia) + '</div>';
      pasos(ctx, caja, [{ ops: cercanas(y, 3, 1).map(function (v) { return Math.min(v, 9); }).filter(function (v, k, l) { return l.indexOf(v) === k; }), ok: y, pinta: puntos, al: function () { var v = caja.querySelector('.tm-ficha-domino .vacia'); v.outerHTML = puntos(y); } }], function () { fin('¡Muy bien! ' + x + ' + ' + y + ' = ' + meta + '.'); });
    });
  };

  // ---------- la cuenta de un dibujo ----------
  E.sumafig = function (ctx, a) {
    var max = Number(a[0]);
    consigna(ctx, 'Escribir la suma', '¿Qué suma muestra el dibujo?', 'Contá el grupo de cada lado y después todo junto.');
    rondas(ctx, 3, function (caja, i, fin) {
      var x = azar(2, Math.min(7, max - 2)), y = azar(1, Math.min(7, max - x)), cosa = barajar(COSAS)[0];
      caja.innerHTML = '<div class="tm-ovalo">' + emojis(cosa, x) + emojis(cosa, y) + '</div><p class="tm-suma"><span class="tm-casilla">?</span> + <span class="tm-casilla">?</span> = <span class="tm-casilla">?</span></p>';
      var v = [x, y, x + y];
      pasos(ctx, caja, ['¿Cuántos hay en el grupo de la izquierda?', '¿Cuántos hay en el grupo de la derecha?', '¿Cuántos hay en total?'].map(function (p, k) {
        return { pregunta: p, ops: cercanas(v[k], 4, 1), ok: v[k], al: function () { var s = caja.querySelectorAll('.tm-casilla')[k]; s.textContent = v[k]; s.classList.add('puesto'); } };
      }), function () { fin('¡Muy bien! ' + x + ' + ' + y + ' = ' + (x + y) + '.'); });
    });
  };

  // ---------- unir cada cuenta con su resultado ----------
  E.unircuenta = function (ctx, a) {
    var op = a[0] === 'resta' ? '−' : '+', clase = a[1];
    consigna(ctx, 'Unir', 'Uní cada cuenta con su resultado', 'Resolvé la cuenta, tocala y después tocá su resultado.');
    rondas(ctx, 2, function (caja, i, fin) {
      var res = [], lista = [], t = 0;
      while (lista.length < 4 && t++ < 400) { var c = (op === '+' ? CUENTAS : RESTAS)[clase](), r = op === '+' ? c[0] + c[1] : c[0] - c[1]; if (res.indexOf(r) < 0) { res.push(r); lista.push([cuenta(c[0], op, c[1]), miles(r)]); } }
      unirParejas(ctx, caja, lista, function () { fin('¡Muy bien! ' + lista.map(function (p) { return p[0] + ' = ' + p[1]; }).join('; ') + '.'); });
    });
  };

  // ---------- restas ----------
  E.restadib = function (ctx, a) {
    var max = Number(a[0]);
    consigna(ctx, 'Restar', 'Tachá y contá cuántos quedan', 'Escuchá la historia. Tocá los dibujos que se van para tacharlos. Después contá los que quedan.');
    rondas(ctx, 3, function (caja, i, fin) {
      var x = azar(4, max), y = azar(1, x - 2), cosa = barajar([['🍎', 'manzanas', 'Se comen'], ['🎈', 'globos', 'Se pinchan'], ['🥚', 'huevos', 'Se rompen'], ['🍪', 'galletitas', 'Se comen'], ['🐤', 'pollitos', 'Se van'], ['🚲', 'bicicletas', 'Se llevan']])[0];
      var t = 'Hay ' + x + ' ' + cosa[1] + '. ' + cosa[2] + ' ' + y + '.';
      caja.innerHTML = '<div class="tm-historia"><p>' + t + '</p></div>' + emojis(cosa[0], x) + '<button type="button" class="ts-boton fuerte tm-quitar" data-n="' + y + '">✓ Ya taché</button>';
      ctx.decir(t);
      var cosas = caja.querySelector('.tm-cosas'); cosas.classList.add('tm-de-diez');
      cosas.addEventListener('click', function (e) { var s = e.target.closest('span'); if (s) { s.classList.toggle('tachado'); ctx.aviso(''); } });
      caja.querySelector('.tm-quitar').addEventListener('click', function () {
        var m = cosas.querySelectorAll('.tachado').length;
        if (m !== y) { ctx.aviso('Hay que tachar ' + y + '. Tachaste ' + m + '.', false); return; }
        this.remove(); cosas.style.pointerEvents = 'none';
        caja.insertAdjacentHTML('beforeend', '<p class="tm-suma">' + x + ' − ' + y + ' = <span class="tm-casilla">?</span></p>');
        pasos(ctx, caja, [{ pregunta: '¿Cuántos quedan?', ops: cercanas(x - y, 4, 0), ok: x - y, al: function () { caja.querySelector('.tm-casilla').textContent = x - y; } }], function () { fin('¡Muy bien! ' + explicarResta(x, y)); });
      });
    });
  };
  E.resta = function (ctx, a) {
    var clase = a[0], columnas = clase === 'columnas' || clase === 'canje';
    var ayuda = { una: 'Si querés, usá los dedos.', decenas: 'Restá las decenas.', memoria: 'Restá cada parte con la suya.', columnas: 'Empezá por las unidades.', canje: 'Empezá por las unidades. Si no alcanza, abrí una decena.' }[clase];
    consigna(ctx, 'Restar', 'Resolvé la resta', ayuda);
    rondas(ctx, 4, function (caja, i, fin) {
      var c = RESTAS[clase](), x = c[0], y = c[1], r = x - y;
      caja.innerHTML = columnas ? '<div class="tm-columnas"><span>' + x + '</span><span>− ' + y + '</span><span class="raya">?</span></div>' : '<p class="tm-suma">' + x + ' − ' + y + ' = ?</p>';
      opciones(ctx, caja, cercanas(r, 4, 0), r, function () { caja.insertAdjacentHTML('beforeend', '<p class="tm-explica">' + explicarResta(x, y) + '</p>'); fin('¡Muy bien! Da ' + miles(r) + '.'); }, miles);
    });
  };

  // ---------- poner + o −, y armar la cuenta ----------
  E.signo = function (ctx) {
    consigna(ctx, 'Signos', '¿Va más o menos?', 'Mirá los números. Si el resultado es más grande que el primero, se sumó. Si es más chico, se restó.');
    var turnos = barajar([true, true, true, false, false, false]);
    rondas(ctx, 6, function (caja, i, fin) {
      var mas = turnos[i], c = mas ? CUENTAS.una() : RESTAS.una(), x = c[0], y = c[1], r = mas ? x + y : x - y;
      caja.innerHTML = '<p class="tm-suma">' + x + ' <span class="tm-casilla">?</span> ' + y + ' = ' + r + '</p>';
      pasos(ctx, caja, [{ ops: barajar(['+', '−']), ok: mas ? '+' : '−', al: function () { caja.querySelector('.tm-casilla').textContent = mas ? '+' : '−'; } }], function () {
        fin('¡Muy bien! ' + r + ' es ' + (mas ? 'más grande que ' + x + ': se sumó ' : 'más chico que ' + x + ': se restó ') + y + '.');
      });
    });
  };
  E.armar = function (ctx, a) {
    var op = a[0] === 'resta' ? '−' : '+';
    consigna(ctx, 'Armar la cuenta', 'Armá la cuenta con las tarjetas', 'Usá todas las tarjetas. Tocalas en orden para que la cuenta esté bien.');
    rondas(ctx, 3, function (caja, i, fin) {
      var c = (op === '+' ? CUENTAS : RESTAS).una(), x = c[0], y = c[1], r = op === '+' ? x + y : x - y, piezas = barajar([String(x), String(y), String(r), op, '=']);
      caja.innerHTML = '<div class="tm-destino tm-armada" data-sol="' + [x, op, y, '=', r].join(' ') + '">' + '<span></span><span></span><span></span><span></span><span></span></div><div class="tm-banco tm-fichas-cuenta">' + piezas.map(function (p) { return '<button type="button" data-t="' + p + '">' + p + '</button>'; }).join('') + '</div><button type="button" class="ts-boton tm-borrar">↺ Empezar de nuevo</button>';
      var puestas = [], destino = caja.querySelector('.tm-destino'), banco = caja.querySelector('.tm-banco');
      function limpiar() { puestas = []; [].forEach.call(destino.children, function (s) { s.textContent = ''; s.className = ''; }); [].forEach.call(banco.children, function (b) { b.hidden = false; }); }
      caja.querySelector('.tm-borrar').addEventListener('click', function () { limpiar(); ctx.aviso(''); });
      banco.addEventListener('click', function (e) {
        var b = e.target.closest('button'); if (!b || puestas.length >= 5) return;
        destino.children[puestas.length].textContent = b.getAttribute('data-t'); puestas.push(b.getAttribute('data-t')); b.hidden = true; ctx.aviso('');
        if (puestas.length < 5) return;
        var p = Number(puestas[0]), s = Number(puestas[2]), q = Number(puestas[4]);
        if (puestas[1] === op && puestas[3] === '=' && (op === '+' ? p + s : p - s) === q) { [].forEach.call(destino.children, function (z) { z.className = 'puesto'; }); caja.querySelector('.tm-borrar').remove(); fin('¡Muy bien! ' + puestas.join(' ') + '.'); }
        else { ctx.aviso('Esa cuenta no está bien. Probá otra vez.', false); setTimeout(limpiar, 900); }
      });
    });
  };

  // ---------- "el tercero" no es lo mismo que "tres" ----------
  var ORDINALES = ['primero', 'segundo', 'tercero', 'cuarto', 'quinto'];
  E.ordinal = function (ctx) {
    consigna(ctx, 'Posiciones', '¿El tercero o tres?', 'El primero está donde dice PRIMERO. Leé o escuchá bien el pedido.');
    var posiciones = barajar([1, 2, 3, 4]);
    rondas(ctx, 4, function (caja, i, fin) {
      var f = barajar(['cuadrado', 'triangulo', 'circulo'])[0], alReves = i > 1, uno = i % 2 === 0, k = posiciones[i], cant = k + 1;
      var CANT = ['uno', 'dos', 'tres', 'cuatro', 'cinco'];
      var pedido = uno ? 'Pintá el ' + ORDINALES[k] + ' ' + FIGURAS[f].nombre + '.' : 'Pintá ' + CANT[cant - 1] + ' ' + FIGURAS[f].nombre + 's.';
      caja.innerHTML = '<p class="tm-pregunta">' + pedido + '</p><div class="tm-fila-fig' + (alReves ? ' alreves' : '') + '" data-pos="' + (uno ? k : '') + '" data-cant="' + (uno ? '' : cant) + '">' + rango(0, 4).map(function (j) { return '<button type="button" data-j="' + j + '">' + figuraSvg(f, '#fff') + '<small>' + (j === 0 ? 'PRIMERO' : '&nbsp;') + '</small></button>'; }).join('') + '</div>' + (uno ? '' : '<button type="button" class="ts-boton fuerte tm-listo-fila">✓ Listo</button>');
      ctx.decir(pedido);
      var fila = caja.querySelector('.tm-fila-fig'), hecho = false;
      function pintarUno(b, si) { b.classList.toggle('pintada', si); b.querySelector('path').setAttribute('fill', si ? COLOR_FIG[f] : '#fff'); }
      fila.addEventListener('click', function (e) {
        var b = e.target.closest('button'); if (!b || hecho) return;
        if (!uno) { pintarUno(b, !b.classList.contains('pintada')); ctx.aviso(''); return; }
        if (Number(b.getAttribute('data-j')) !== k) { b.classList.add('otra'); setTimeout(function () { b.classList.remove('otra'); }, 700); ctx.aviso('Contá desde el que dice PRIMERO: primero, segundo, tercero…', false); return; }
        hecho = true; pintarUno(b, true); fin('¡Muy bien! Ese es el ' + ORDINALES[k] + ': pintaste uno solo.');
      });
      if (!uno) caja.querySelector('.tm-listo-fila').addEventListener('click', function () {
        var m = fila.querySelectorAll('.pintada').length;
        if (m !== cant) { ctx.aviso('Tenés que pintar ' + cant + '. Pintaste ' + m + '.', false); return; }
        hecho = true; this.remove(); fin('¡Muy bien! Pintaste ' + CANT[cant - 1] + ' figuras.');
      });
    });
  };

  // ---------- contar grupos: grupos.<desde-hasta> ----------
  E.grupos = function (ctx, a) {
    var l = limites(a[0]), cien = l[1] > 100;
    consigna(ctx, 'Decenas', cien ? 'Contá centenas, decenas y sueltos' : 'Contá grupos de diez y sueltos', cien ? 'Cada caja tiene 100. Cada bolsa tiene 10.' : 'Cada bolsa tiene 10. Contá las bolsas y después los sueltos.');
    rondas(ctx, 3, function (caja, i, fin) {
      var n = azar(l[0], l[1]), c = Math.floor(n / 100), d = Math.floor(n % 100 / 10), u = n % 10, lista = [];
      caja.innerHTML = bloques(n);
      function cuantos(p, v) { lista.push({ pregunta: p, ops: cercanas(v, 4, 0), ok: v }); }
      if (cien) cuantos('¿Cuántas cajas de 100 hay?', c);
      cuantos('¿Cuántas bolsas de 10 hay?', d); cuantos('¿Cuántos sueltos hay?', u);
      lista.push({ pregunta: '¿Qué número es?', ops: cercanas(n, 4, 1), ok: n, pinta: miles });
      pasos(ctx, caja, lista, function () { fin('¡Muy bien! ' + (cien ? c + (c === 1 ? ' centena es ' : ' centenas son ') + c * 100 + ', ' : '') + d + (d === 1 ? ' decena es ' : ' decenas son ') + d * 10 + ' y ' + u + (u === 1 ? ' suelto es ' : ' sueltos son ') + u + '. Juntos: ' + miles(n) + '.'); });
    });
  };

  // ---------- lista y orden ----------
  // De lo más fácil a lo más difícil: primero el tamaño de los números y, dentro de eso, el tipo de juego.
  var FACIL = ['figuras', 'trazo', 'contar', 'cantidad', 'masmenos', 'colorear', 'dados', 'tamanos', 'unir', 'ordenar', 'serie', 'serpiente', 'tachar', 'recta', 'tabla', 'romp', 'clasificar', 'payaso', 'dias', 'tangram', 'sumadib', 'diez', 'suma', 'globos', 'pintasuma', 'vecinos', 'sucesion', 'patron', 'grupos', 'ordinal', 'sumafig', 'parejas', 'domino', 'unircuenta', 'armar', 'restadib', 'resta', 'signo', 'problema', 'soluciones'];
  var NOMBRE_TIPO = { trazo: 'Escribir cifras', serie: 'Escribir series', contar: '¿Cuántos hay?', cantidad: 'Número y cantidad', masmenos: 'Más y menos', colorear: 'Pintar según el número', unir: 'Unir', ordenar: 'Ordenar tarjetas', serpiente: 'La serpiente', tachar: 'Tachar los que sobran', recta: 'La recta', tabla: 'Completar la tabla', romp: 'Rompecabezas', dados: 'Dados', tamanos: 'Ordenar por tamaño', figuras: 'Conocer las figuras', clasificar: 'Clasificar formas', payaso: 'El payaso', tangram: 'Tangram', dias: 'Días de la semana', sumadib: 'Sumas con dibujos', diez: 'Todas suman 10', suma: 'Sumas', globos: 'Decenas con globos', pintasuma: 'Sumar y pintar', vecinos: 'Anterior y siguiente', sucesion: 'Sucesiones', patron: 'Series de figuras y colores', grupos: 'Grupos de diez y sueltos', ordinal: '¿El tercero o tres?', sumafig: 'La suma del dibujo', parejas: 'Parejas que suman', domino: 'Dominó', unircuenta: 'Unir cuentas', armar: 'Armar la cuenta', restadib: 'Restas tachando', resta: 'Restas', signo: 'Más o menos', problema: 'Problemas', soluciones: 'Problemas con varias respuestas' };
  var NIVEL_SUMA = { una: 10, una20: 18, decenas: 90, dos: 99, llevar: 100, centenas: 900, tres: 999 };
  var NIVEL_RESTA = { una: 10, decenas: 90, memoria: 99, columnas: 999, canje: 999 };
  var RE = /actividad=(mat\.[a-z]+(?:\.[a-z0-9-]+)*)$/;
  function leer(codigo) {
    var p = codigo.split('.'), tipo = p[1], datos = p.slice(2);
    if (!E[tipo]) return null;
    var max = 0;
    if (/^(contar|ordenar|cantidad|masmenos|serpiente|tabla|recta|romp|serie|globos|colorear)$/.test(tipo)) max = limites(datos[0])[1];
    else if (tipo === 'unir') max = limites(datos[1])[1];
    else if (tipo === 'trazo' || tipo === 'tachar' || tipo === 'sumadib') max = Number(datos[0]);
    else if (tipo === 'suma' || tipo === 'pintasuma') max = NIVEL_SUMA[datos[0]];
    else if (tipo === 'dados' || tipo === 'diez') max = 10;
    else if (/^(vecinos|sucesion|grupos)$/.test(tipo)) max = limites(datos[0])[1];
    else if (/^(parejas|domino|sumafig|restadib)$/.test(tipo)) max = Number(datos[0]);
    else if (tipo === 'ordinal' || tipo === 'signo' || tipo === 'armar') max = 10;
    else if (tipo === 'unircuenta') max = NIVEL_SUMA[datos[1]] || NIVEL_RESTA[datos[1]];
    else if (tipo === 'resta') max = NIVEL_RESTA[datos[0]];
    else if (tipo === 'problema') max = { 10: 10, 20: 20, grande: 990 }[datos[1]] + ['juntar', 'agregar', 'quitar', 'comparar', 'completar', 'mezcla', 'datos', 'dospasos'].indexOf(datos[0]) / 100;
    else if (tipo === 'soluciones') max = 990;
    var MODO = { copiar: 0, faltan: 1, solo: 2 };
    return { id: codigo, mate: true, tipo: 'mat-' + tipo, grupo: tipo, letra: null, datos: datos,
      orden: max * 1000 + FACIL.indexOf(tipo) * 10 + (MODO[datos[1]] || 0) };
  }
  function ejercicio(item, ctx) {
    var tipo = item.tipo.slice(4);
    ctx.escena.className = 'ts-escena tm';
    E[tipo](ctx, item.datos);
  }
  function partes(lista) {
    var g = {};
    lista.forEach(function (x) { (g[x.grupo] = g[x.grupo] || []).push(x); });
    return FACIL.filter(function (t) { return g[t]; }).map(function (t) { return { nombre: NOMBRE_TIPO[t], cosas: g[t].sort(function (a, b) { return a.orden - b.orden; }) }; });
  }

  var api = { RE: RE, leer: leer, ejercicio: ejercicio, partes: partes, CIFRAS: CIFRAS, huecos: huecos, rango: rango, miles: miles, paisaje: paisaje, PAISAJES: PAISAJES, LAMINAS: LAMINAS, FIGURAS: FIGURAS, CUENTAS: CUENTAS, RESTAS: RESTAS, explicar: explicar, explicarResta: explicarResta, TIPOS: Object.keys(E) };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else window.WaveMate = api;
})();
