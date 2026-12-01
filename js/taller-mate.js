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

  // ---------- dibujos para pintar (cada letra es un color) ----------
  var DIBUJOS = {
    corazon: ['bbbbbbbb', 'baabbaab', 'acaaaaaa', 'acaaaaaa', 'baaaaaab', 'bbaaaabb', 'bbbaabbb', 'dddddddd'],
    casa: ['bbbaabbb', 'bbaaaabb', 'baaaaaab', 'aaaaaaaa', 'bccccccb', 'bcddccdb', 'bcddcccb', 'eeeeeeee'],
    pez: ['bbbbbbbb', 'bbaaabbc', 'baaaaacc', 'adaaaaac', 'aaaaaaac', 'baaaaacc', 'bbaaabbc', 'bbbbbbbb'],
    flor: ['bbbaabbb', 'bbaccabb', 'baccccab', 'bbaccabb', 'bbbaabbb', 'bbbddbbb', 'bddddbbb', 'eeeddeee'],
    arbol: ['bbaaaabb', 'baaaaaab', 'aaadaaaa', 'aaaaaada', 'baaaaaab', 'bbbccbbb', 'bbbccbbb', 'eeecceee'],
    cohete: ['bbbaabbb', 'bbaaaabb', 'bbaccabb', 'bbaaaabb', 'bdaaaadb', 'ddaaaadd', 'bbeeeebb', 'bbbeebbb']
  };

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
    var l = limites(a[0]), dib = DIBUJOS[a[1]], letras = unicos(dib.join('').replace(/\./g, '').split(''));
    var nums = barajar(rango(l[0], l[1])).slice(0, letras.length), cols = barajar(COLORES.slice(0, 8)).slice(0, letras.length);
    pintar(ctx, dib, letras, cols, function (k) { return miles(nums[k]); }, function (k) { return miles(nums[k]); });
    consigna(ctx, 'Pintar', 'Pintá según el número', 'Elegí un color y tocá todos los casilleros que tienen su número.');
  };
  function pintar(ctx, dib, letras, cols, enClave, enCelda) {
    var total = 0, celdas = '';
    dib.forEach(function (fila) {
      fila.split('').forEach(function (c) {
        if (c === '.') { celdas += '<span></span>'; return; }
        total++; var k = letras.indexOf(c);
        celdas += '<button type="button" data-k="' + k + '">' + enCelda(k) + '</button>';
      });
    });
    ctx.escena.innerHTML = '<div class="tm-clave">' + letras.map(function (c, k) { return '<button type="button" data-c="' + k + '"><i style="background:' + cols[k][1] + '"></i>' + enClave(k) + '<small>' + cols[k][0] + '</small></button>'; }).join('') +
      '</div><div class="tm-pintura" style="grid-template-columns:repeat(' + dib[0].length + ',1fr)">' + celdas + '</div>';
    var color = null, hechas = 0;
    ctx.escena.querySelector('.tm-clave').addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      color = Number(b.getAttribute('data-c'));
      [].forEach.call(this.children, function (x) { x.classList.toggle('elegida', x === b); }); ctx.aviso('');
    });
    ctx.escena.querySelector('.tm-pintura').addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b || b.classList.contains('pintada')) return;
      if (color === null) { ctx.aviso('Primero elegí un color.', false); return; }
      if (Number(b.getAttribute('data-k')) !== color) { b.classList.add('otra'); setTimeout(function () { b.classList.remove('otra'); }, 600); ctx.aviso('Ese casillero va de otro color.', false); return; }
      b.classList.add('pintada'); b.style.background = cols[color][1]; ctx.aviso('');
      if (++hechas === total) ctx.listo('¡Apareció el dibujo!');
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
    var clase = a[0], dib = DIBUJOS[a[1]], letras = unicos(dib.join('').replace(/\./g, '').split(''));
    var cols = barajar(COLORES.slice(0, 8)).slice(0, letras.length), res = [], cuentas = [];
    // Un resultado distinto por color y varias cuentas que lo dan.
    var t = 0;
    while (res.length < letras.length && t++ < 500) {
      var c = CUENTAS[clase](), r = c[0] + c[1];
      if (res.indexOf(r) < 0) res.push(r);
    }
    function otra(r) {
      var paso = clase === 'decenas' ? 10 : 1, x, y;
      if (clase === 'llevar') { for (var k = 0; k < 400; k++) { var q = CUENTAS.llevar(); y = r - q[0]; if (y > 0 && q[0] % 10 + y % 10 >= 10) return q[0] + ' + ' + y; } x = r - 9; return x + ' + 9'; }
      x = paso * azar(1, Math.max(1, r / paso - 1)); y = r - x; return x + ' + ' + y;
    }
    var porColor = letras.map(function (c, k) { var l = [], n; for (n = 0; n < 6; n++) l.push(otra(res[k])); return l; });
    pintar(ctx, dib, letras, cols, function (k) { return res[k]; }, function (k) { var s = porColor[k].shift(); porColor[k].push(s); cuentas.push(s); return '<small>' + s.replace(' + ', '<br>+') + '</small>'; });
    consigna(ctx, 'Sumar y pintar', 'Pintá resolviendo las sumas', 'Resolvé la cuenta de cada casillero y pintalo con el color de su resultado.');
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

  // ---------- lista y orden ----------
  // De lo más fácil a lo más difícil: primero el tamaño de los números y, dentro de eso, el tipo de juego.
  var FACIL = ['figuras', 'trazo', 'contar', 'cantidad', 'masmenos', 'colorear', 'dados', 'tamanos', 'unir', 'ordenar', 'serie', 'serpiente', 'tachar', 'recta', 'tabla', 'romp', 'clasificar', 'payaso', 'dias', 'tangram', 'sumadib', 'diez', 'suma', 'globos', 'pintasuma'];
  var NOMBRE_TIPO = { trazo: 'Escribir cifras', serie: 'Escribir series', contar: '¿Cuántos hay?', cantidad: 'Número y cantidad', masmenos: 'Más y menos', colorear: 'Pintar según el número', unir: 'Unir', ordenar: 'Ordenar tarjetas', serpiente: 'La serpiente', tachar: 'Tachar los que sobran', recta: 'La recta', tabla: 'Completar la tabla', romp: 'Rompecabezas', dados: 'Dados', tamanos: 'Ordenar por tamaño', figuras: 'Conocer las figuras', clasificar: 'Clasificar formas', payaso: 'El payaso', tangram: 'Tangram', dias: 'Días de la semana', sumadib: 'Sumas con dibujos', diez: 'Todas suman 10', suma: 'Sumas', globos: 'Decenas con globos', pintasuma: 'Sumar y pintar' };
  var NIVEL_SUMA = { una: 10, una20: 18, decenas: 90, dos: 99, llevar: 100, centenas: 900, tres: 999 };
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

  var api = { RE: RE, leer: leer, ejercicio: ejercicio, partes: partes, CIFRAS: CIFRAS, huecos: huecos, rango: rango, miles: miles, paisaje: paisaje, PAISAJES: PAISAJES, DIBUJOS: DIBUJOS, FIGURAS: FIGURAS, CUENTAS: CUENTAS, explicar: explicar, TIPOS: Object.keys(E) };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else window.WaveMate = api;
})();
