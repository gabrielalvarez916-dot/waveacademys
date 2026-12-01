// Práctica continua de los talleres: un ejercicio por vez, alternando tipos, durante 10 minutos.
// La lista de ejercicios llega ya filtrada: solo los de lecciones que el alumno completó.
(function () {
  'use strict';
  var DURACION = 10 * 60 * 1000;

  // Palabras muy simples para primer grado.
  var VOCALES = {
    a: { sonido: 'aaaaa', palabras: [['🌳', 'árbol'], ['✈️', 'avión'], ['🕷️', 'araña']] },
    e: { sonido: 'eeeee', palabras: [['🐘', 'elefante'], ['⭐', 'estrella']] },
    i: { sonido: 'iiiii', palabras: [['🏝️', 'isla'], ['🧲', 'imán']] },
    o: { sonido: 'ooooo', palabras: [['🐻', 'oso'], ['👁️', 'ojo']] },
    u: { sonido: 'uuuuu', palabras: [['🍇', 'uva'], ['1️⃣', 'uno'], ['💅', 'uña']] }
  };

  // Consonantes. Las que suenan igual comparten audio (B y V; S y Z; C, K y Q; Y y LL).
  var CONSONANTES = {
    m: { audio: 'm', palabras: [['🍎', 'manzana'], ['✋', 'mano']] },
    p: { audio: 'p', palabras: [['🦆', 'pato'], ['⚽', 'pelota'], ['🍞', 'pan']] },
    s: { audio: 's', palabras: [['☀️', 'sol'], ['🐸', 'sapo']] },
    l: { audio: 'l', palabras: [['🌙', 'luna'], ['🦁', 'león']] },
    t: { audio: 't', palabras: [['🍅', 'tomate'], ['☕', 'taza']] },
    n: { audio: 'n', palabras: [['☁️', 'nube'], ['👃', 'nariz']] },
    d: { audio: 'd', palabras: [['🎲', 'dado'], ['🦷', 'diente']] },
    c: { audio: 'k', palabras: [['🏠', 'casa'], ['🛏️', 'cama']] },
    f: { audio: 'f', palabras: [['🌸', 'flor'], ['🔥', 'fuego']] },
    b: { audio: 'b', palabras: [['👄', 'boca'], ['🍌', 'banana']] },
    r: { audio: 'r', palabras: [['🌹', 'rosa'], ['🐭', 'ratón']] },
    g: { audio: 'g', palabras: [['🐱', 'gato'], ['🎈', 'globo']] },
    j: { audio: 'j', palabras: [['🦒', 'jirafa'], ['🧃', 'jugo']] },
    v: { audio: 'b', palabras: [['🐮', 'vaca'], ['🕯️', 'vela']] },
    enie: { audio: 'enie', palabras: [] },
    ll: { audio: 'y', palabras: [['🔑', 'llave'], ['🌧️', 'lluvia']] },
    y: { audio: 'y', palabras: [['🪀', 'yoyo']] },
    z: { audio: 's', palabras: [['👞', 'zapato'], ['🥕', 'zanahoria']] },
    h: { audio: null, palabras: [] },
    q: { audio: 'k', palabras: [['🧀', 'queso']] },
    k: { audio: 'k', palabras: [['🐨', 'koala'], ['🥝', 'kiwi']] },
    x: { audio: 'x', palabras: [] },
    w: { audio: null, palabras: [] }
  };
  var INFO = {};
  Object.keys(VOCALES).forEach(function (l) { INFO[l] = { audio: l, palabras: VOCALES[l].palabras }; });
  Object.keys(CONSONANTES).forEach(function (l) { INFO[l] = CONSONANTES[l]; });
  function escrita(l) { return l === 'enie' ? 'ñ' : l; }
  function mayus(l) { return escrita(l).toUpperCase(); }
  // Tres opciones: la correcta y dos letras ya aprendidas que no suenen igual (ni entre sí).
  function opcionesLetra(l, aprendidas, conPalabras) {
    var usados = {}, otras = [];
    usados[INFO[l].audio] = true;
    mezclar(aprendidas).forEach(function (x) {
      var i = INFO[x];
      if (x === l || !i.audio || usados[i.audio] || otras.length === 2 || (conPalabras && !i.palabras.length)) return;
      usados[i.audio] = true; otras.push(x);
    });
    return mezclar([l].concat(otras));
  }

  // Cómo se escribe cada letra: un camino por trazo, en el orden y sentido en que se hace.
  // Renglones: arriba en 12, medio en 46 y base en 80 (las que bajan llegan hasta 112).
  var FORMAS = { mayuscula: 'mayúscula', minuscula: 'minúscula', cursiva: 'cursiva' };
  var LETRAS = {
    mayuscula: {
      b: ['M32 12 L32 80', 'M32 12 C70 10 70 46 32 46', 'M32 46 C78 44 78 82 32 80'],
      c: ['M72 24 C66 16 59 12 50 12 C34 12 24 28 24 46 C24 64 34 80 50 80 C60 80 67 76 72 68'],
      d: ['M30 12 L30 80', 'M30 12 C62 12 76 26 76 46 C76 66 62 80 30 80'],
      f: ['M32 12 L32 80', 'M32 12 L70 12', 'M32 46 L62 46'],
      g: ['M72 24 C66 16 59 12 50 12 C34 12 24 28 24 46 C24 64 34 80 50 80 C64 80 74 72 74 52 L54 52'],
      h: ['M30 12 L30 80', 'M70 12 L70 80', 'M30 46 L70 46'],
      j: ['M62 12 L62 62 C62 74 55 80 46 80 C38 80 32 75 31 66'],
      k: ['M32 12 L32 80', 'M70 12 L32 50', 'M45 39 L72 80'],
      l: ['M34 12 L34 80 L72 80'],
      m: ['M22 12 L22 80', 'M22 12 L50 52 L78 12 L78 80'],
      n: ['M28 12 L28 80', 'M28 12 L72 80', 'M72 12 L72 80'],
      enie: ['M28 14 L28 80', 'M28 14 L72 80', 'M72 14 L72 80', 'M34 6 C40 0 46 1 50 4 C54 7 60 8 66 2'],
      p: ['M32 12 L32 80', 'M32 12 C74 10 74 50 32 48'],
      q: ['M50 12 C32 12 22 28 22 46 C22 64 32 80 50 80 C68 80 78 64 78 46 C78 28 68 12 50 12', 'M60 64 L80 84'],
      r: ['M32 12 L32 80', 'M32 12 C72 10 72 48 32 46', 'M46 46 L72 80'],
      s: ['M68 22 C63 15 57 12 49 12 C38 12 31 18 31 28 C31 38 40 42 50 45 C62 49 70 54 70 63 C70 74 61 80 49 80 C40 80 34 76 30 69'],
      t: ['M50 12 L50 80', 'M26 12 L74 12'],
      v: ['M24 12 L50 80 L76 12'],
      w: ['M14 12 L31 80 L50 28 L69 80 L86 12'],
      x: ['M28 12 L72 80', 'M72 12 L28 80'],
      y: ['M26 12 L50 46', 'M74 12 L50 46', 'M50 46 L50 80'],
      z: ['M28 12 L72 12 L28 80 L72 80'],
      ll: ['M16 12 L16 80 L42 80', 'M58 12 L58 80 L84 80'],
      a: ['M50 12 L24 80', 'M50 12 L76 80', 'M34 54 L66 54'],
      e: ['M32 12 L32 80', 'M32 12 L70 12', 'M32 46 L64 46', 'M32 80 L70 80'],
      i: ['M50 12 L50 80'],
      o: ['M50 12 C32 12 22 28 22 46 C22 64 32 80 50 80 C68 80 78 64 78 46 C78 28 68 12 50 12'],
      u: ['M28 12 L28 56 C28 72 37 80 50 80 C63 80 72 72 72 56 L72 12']
    },
    minuscula: {
      b: ['M36 12 L36 80', 'M36 56 C40 49 45 46 51 46 C61 46 68 54 68 63 C68 73 61 80 51 80 C45 80 40 77 36 70'],
      c: ['M64 52 C60 48 56 46 50 46 C40 46 34 54 34 63 C34 73 41 80 50 80 C57 80 61 78 65 74'],
      d: ['M66 56 C62 49 57 46 50 46 C40 46 34 54 34 63 C34 73 41 80 50 80 C58 80 63 76 66 69', 'M66 12 L66 80'],
      f: ['M66 17 C63 13 60 12 56 12 C49 12 46 18 46 26 L46 80', 'M34 46 L62 46'],
      g: ['M66 53 C62 48 57 46 50 46 C40 46 34 54 34 63 C34 73 41 80 50 80 C59 80 66 73 66 63', 'M66 46 L66 94 C66 104 59 109 50 109 C43 109 38 106 36 101'],
      h: ['M36 12 L36 80', 'M36 58 C40 50 45 46 52 46 C60 46 65 51 65 60 L65 80'],
      j: ['M58 46 L58 94 C58 104 52 109 45 109 C41 109 38 107 36 104', 'M58 31 L58 33'],
      k: ['M36 12 L36 80', 'M62 46 L36 66', 'M45 59 L65 80'],
      l: ['M50 12 L50 80'],
      m: ['M26 46 L26 80', 'M26 57 C29 49 33 46 39 46 C47 46 50 51 50 60 L50 80', 'M50 57 C53 49 57 46 63 46 C71 46 74 51 74 60 L74 80'],
      n: ['M36 46 L36 80', 'M36 58 C40 50 45 46 52 46 C60 46 65 51 65 60 L65 80'],
      enie: ['M36 46 L36 80', 'M36 58 C40 50 45 46 52 46 C60 46 65 51 65 60 L65 80', 'M38 34 C42 28 47 29 51 32 C55 35 60 36 64 30'],
      p: ['M36 46 L36 110', 'M36 56 C40 49 45 46 51 46 C61 46 68 54 68 63 C68 73 61 80 51 80 C45 80 40 77 36 70'],
      q: ['M66 53 C62 48 57 46 50 46 C40 46 34 54 34 63 C34 73 41 80 50 80 C59 80 66 73 66 63', 'M66 46 L66 110'],
      r: ['M40 46 L40 80', 'M40 59 C45 49 54 44 64 49'],
      s: ['M63 51 C59 47 55 46 50 46 C42 46 37 49 37 55 C37 61 44 62 50 63 C58 65 64 67 64 72 C64 78 57 80 50 80 C43 80 39 78 36 74'],
      t: ['M48 24 L48 70 C48 77 52 80 57 80 C60 80 63 79 65 77', 'M35 46 L63 46'],
      v: ['M34 46 L50 80 L66 46'],
      w: ['M24 46 L37 80 L50 54 L63 80 L76 46'],
      x: ['M35 46 L65 80', 'M65 46 L35 80'],
      y: ['M35 46 L50 80', 'M66 46 L41 110'],
      z: ['M36 46 L64 46 L36 80 L64 80'],
      ll: ['M40 12 L40 80', 'M60 12 L60 80'],
      a: ['M66 53 C62 48 57 46 50 46 C40 46 34 54 34 63 C34 73 41 80 50 80 C59 80 66 73 66 63', 'M66 46 L66 80'],
      e: ['M34 63 L66 63 C66 53 59 46 50 46 C40 46 34 54 34 63 C34 74 41 80 51 80 C57 80 62 78 65 74'],
      i: ['M50 46 L50 80', 'M50 31 L50 33'],
      o: ['M50 46 C40 46 34 54 34 63 C34 73 40 80 50 80 C60 80 66 73 66 63 C66 54 60 46 50 46'],
      u: ['M36 46 L36 68 C36 76 41 80 49 80 C57 80 64 74 64 65', 'M64 46 L64 80']
    },
    cursiva: {
      b: ['M22 74 C36 62 56 34 54 20 C53 10 44 10 42 22 C39 40 36 64 39 73 C41 80 47 81 52 79 C60 75 63 66 59 59 C57 58 53 60 55 63 C62 67 70 64 78 58'],
      c: ['M64 53 C62 46 52 45 45 50 C36 58 35 72 43 78 C51 83 63 78 74 69'],
      d: ['M62 53 C57 44 45 45 39 54 C32 64 34 79 45 80 C55 80 62 66 63 52 L68 12 C66 32 56 79 66 80 C71 80 76 75 80 69'],
      f: ['M22 74 C38 62 58 32 56 19 C55 9 46 11 44 22 C41 42 42 80 42 98 C42 112 54 112 55 100 C56 90 48 82 42 80 C52 82 66 76 76 68'],
      g: ['M63 52 C58 44 46 45 39 54 C32 64 34 79 45 80 C55 80 62 66 64 46 L60 90 C58 104 52 111 45 109 C38 106 42 94 52 88 C62 82 72 76 80 69'],
      h: ['M22 74 C36 62 54 32 52 19 C51 9 42 11 40 22 C38 40 35 66 34 80 C38 62 48 46 56 48 C64 50 54 72 58 78 C62 83 72 76 78 69'],
      j: ['M30 75 C39 68 46 57 50 46 C49 62 48 90 44 101 C40 113 30 110 32 101 C35 90 56 82 72 68', 'M53 31 L52 33'],
      k: ['M22 74 C36 62 54 32 52 19 C51 9 42 11 40 22 C38 40 35 66 34 80 C37 64 46 47 56 48 C66 50 56 63 40 64 C54 63 50 80 62 80 C68 80 74 74 78 69'],
      l: ['M24 74 C38 62 60 32 58 19 C57 9 48 11 46 22 C43 40 39 66 44 76 C49 84 62 78 76 66'],
      m: ['M16 62 C20 52 28 44 31 48 C33 52 28 70 26 80 C29 66 38 46 45 47 C51 48 45 70 43 80 C46 66 55 46 62 47 C69 48 59 72 63 78 C67 83 76 76 82 69'],
      n: ['M22 62 C26 52 34 44 37 48 C39 52 34 70 32 80 C36 64 47 46 56 47 C64 48 52 72 56 78 C60 83 70 76 78 69'],
      enie: ['M22 62 C26 52 34 44 37 48 C39 52 34 70 32 80 C36 64 47 46 56 47 C64 48 52 72 56 78 C60 83 70 76 78 69', 'M38 34 C42 28 47 29 51 32 C55 35 60 36 64 30'],
      p: ['M22 72 C30 64 38 54 42 46 L28 112 L40 64 C46 50 58 43 64 50 C70 62 58 80 46 79 C42 79 39 77 37 74'],
      q: ['M63 52 C58 44 46 45 39 54 C32 64 34 79 45 80 C55 80 62 66 64 46 L53 112 C57 98 68 82 80 69'],
      r: ['M24 74 C32 66 40 54 43 42 C44 50 52 50 61 48 C59 58 52 72 56 78 C60 83 70 76 78 69'],
      s: ['M22 76 C34 68 44 56 50 44 C52 56 66 62 62 72 C58 83 44 82 38 75 C50 83 66 78 78 68'],
      t: ['M28 75 C38 66 48 42 54 20 C52 40 40 78 52 80 C59 81 68 75 76 68', 'M38 40 L66 40'],
      v: ['M22 60 C26 50 34 44 37 48 C40 54 30 78 44 80 C56 81 64 64 62 48 C62 58 70 58 80 52'],
      w: ['M20 73 C27 67 33 56 36 46 C35 58 26 79 36 80 C44 80 50 62 52 48 C50 60 44 79 54 80 C64 80 70 64 68 48 C68 58 76 58 86 52'],
      x: ['M26 62 C30 50 40 44 46 50 C52 58 50 74 58 79 C64 83 72 76 78 69', 'M68 46 L34 80'],
      y: ['M22 62 C26 52 34 44 37 48 C40 54 30 78 42 80 C52 80 60 64 64 46 L58 90 C56 104 50 111 43 109 C36 106 40 94 50 88 C60 82 72 76 80 69'],
      z: ['M30 52 C34 44 44 44 52 49 C58 52 63 49 66 46 C62 54 52 62 44 66 C60 62 62 76 56 90 C50 108 38 114 38 102 C38 92 58 82 78 69'],
      ll: ['M6 74 C20 62 42 32 40 19 C39 9 30 11 28 22 C25 40 21 66 26 76 C31 84 44 78 58 66', 'M38 74 C52 62 74 32 72 19 C71 9 62 11 60 22 C57 40 53 66 58 76 C63 84 76 78 90 66'],
      a: ['M63 52 C58 44 46 45 39 54 C32 64 34 79 45 80 C55 80 62 66 63 52 L64 46 C62 58 58 79 66 80 C71 80 76 75 80 69'],
      e: ['M22 76 C36 74 62 64 62 53 C61 43 49 44 43 54 C36 66 39 80 52 80 C62 80 70 74 78 66'],
      i: ['M30 75 C39 68 46 57 50 46 C49 58 44 79 53 80 C60 80 66 74 71 68', 'M53 31 L52 33'],
      o: ['M52 46 C41 46 34 56 34 66 C34 74 40 80 48 80 C58 80 65 71 65 61 C65 52 59 46 52 46 C47 50 55 60 78 53'],
      u: ['M24 73 C31 67 37 56 40 46 C39 58 33 79 44 80 C54 80 62 62 64 46 C63 58 58 79 67 80 C72 80 77 75 81 69', '']
    }
  };
  LETRAS.cursiva.u.pop();
  function nombreLetra(l, forma) { return forma === 'mayuscula' ? mayus(l) : escrita(l); }

  // Dibuja la letra: sombra completa y, encima, cada trazo con su número de inicio y sus flechas.
  function demostrar(caja, trazos, bucle) {
    var NS = 'http://www.w3.org/2000/svg', vivo = true, cuadro = null;
    var doc = caja.ownerDocument;
    function el(tag, attrs, padre) { var e = doc.createElementNS(NS, tag); Object.keys(attrs).forEach(function (k) { e.setAttribute(k, attrs[k]); }); padre.appendChild(e); return e; }
    var svg = el('svg', { viewBox: '0 -6 100 124', 'class': 'ts-letra', role: 'img', 'aria-label': 'Cómo se escribe la letra' }, caja);
    [12, 46, 80].forEach(function (y) { el('line', { x1: 4, x2: 96, y1: y, y2: y, stroke: y === 46 ? '#bdbdbd' : '#7a7a7a', 'stroke-width': 0.6, 'stroke-dasharray': y === 46 ? '2 2' : '0' }, svg); });
    var base = { fill: 'none', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' };
    trazos.forEach(function (d) { el('path', Object.assign({ d: d, stroke: '#d9d9d9', 'stroke-width': 6 }, base), svg); });
    var capa = el('g', {}, svg), marcas = el('g', {}, svg), numeros = [];
    function animar(n) {
      if (!vivo) return;
      if (n >= trazos.length) {
        // En la pantalla de la práctica la letra se vuelve a dibujar una y otra vez.
        if (bucle) cuadro = setTimeout(function () { if (!vivo) return; capa.textContent = ''; marcas.textContent = ''; numeros.length = 0; animar(0); }, 1600);
        return;
      }
      var camino = el('path', Object.assign({ d: trazos[n], stroke: '#000', 'stroke-width': 4.2 }, base), capa);
      var largo = camino.getTotalLength(), ini = camino.getPointAtLength(0), sig = camino.getPointAtLength(Math.min(2, largo));
      var dx = sig.x - ini.x, dy = sig.y - ini.y, m = Math.hypot(dx, dy) || 1;
      var marca = el('g', {}, marcas);
      el('circle', { cx: ini.x, cy: ini.y, r: 2.8, fill: '#000', stroke: '#fff', 'stroke-width': 0.8 }, marca);
      var nx = ini.x - dx / m * 6.5, ny = ini.y - dy / m * 6.5;
      // Si dos números caen juntos (trazos que salen del mismo punto), se separan.
      numeros.forEach(function (o) { var hueco = 9.5 - Math.abs(nx - o[0]); if (Math.hypot(nx - o[0], ny - o[1]) < 9.5) nx += (nx < o[0] ? -1 : 1) * hueco; });
      numeros.push([nx, ny]);
      el('circle', { cx: nx, cy: ny, r: 4, fill: '#fff', stroke: '#000', 'stroke-width': 1 }, marca);
      el('text', { x: nx, y: ny + 2, 'text-anchor': 'middle', 'font-size': 5.6, 'font-weight': 800, fill: '#000' }, marca).textContent = String(n + 1);
      var donde = largo < 12 ? [] : largo < 70 ? [0.65] : largo < 130 ? [0.3, 0.72] : [0.16, 0.4, 0.64, 0.9];
      var flechas = donde.map(function (f) {
        var p = camino.getPointAtLength(largo * f), q = camino.getPointAtLength(Math.min(largo, largo * f + 1));
        var a = Math.atan2(q.y - p.y, q.x - p.x) * 180 / Math.PI;
        return { en: f, nodo: el('path', { d: 'M-2.8 -3.2 L3.2 0 L-2.8 3.2 Z', fill: '#fff', stroke: '#000', 'stroke-width': 0.8, transform: 'translate(' + p.x + ' ' + p.y + ') rotate(' + a + ')', opacity: 0 }, capa) };
      });
      camino.setAttribute('stroke-dasharray', largo + ' ' + largo);
      camino.setAttribute('stroke-dashoffset', largo);
      var t0 = null, dura = Math.max(500, largo * 22);
      function paso(t) {
        if (!vivo) return;
        if (t0 === null) t0 = t;
        var f = Math.min(1, (t - t0) / dura);
        camino.setAttribute('stroke-dashoffset', largo * (1 - f));
        flechas.forEach(function (x) { if (f >= x.en) x.nodo.setAttribute('opacity', 1); });
        if (f < 1) cuadro = requestAnimationFrame(paso);
        else cuadro = setTimeout(function () { animar(n + 1); }, 450);
      }
      cuadro = requestAnimationFrame(paso);
    }
    animar(0);
    return function () { vivo = false; cancelAnimationFrame(cuadro); clearTimeout(cuadro); };
  }

  function mezclar(l) {
    var a = l.slice(), i;
    for (i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }

  // Orden de enseñanza de Lengua 1, de lo más fácil a lo más difícil, según sus lecciones.
  var ORDEN = ('a e i o u fin.a fin.e fin.i fin.o intr.a intr.e intr.i intr.o intr.u ' +
    'm p sil.m son.m sil.p intr.m intr.p pal.1 s l sil.s sil.l son.s son.l intr.s intr.l pal.2 sil.invs sil.invl sil.invm ' +
    't n d sil.t sil.n son.n sil.d pal.3 sil.invn sil.cvc pal.cer1 c f b sil.c sil.f son.f sil.b pal.4 pal.cer2 frase.f1 ' +
    'r g j sil.r sil.g sil.j pal.5 sil.invr pal.cer3 rima.todas ' +
    'v enie ll sil.enie pal.6 sil.v sil.ll pal.lv pal.lll y z h q k x w pal.7 sil.y sil.z sil.h sil.k pal.ly pal.lz pal.lh pal.lk sil.ch pal.ch frase.f2 MINUSCULA CURSIVA ' +
    'sil.br sil.bl pal.br pal.bl sil.pr sil.pl pal.pr pal.pl sil.tr sil.dr pal.tr pal.dr ' +
    'sil.cr sil.cl sil.gr sil.gl pal.cr pal.cl pal.gr pal.gl sil.fr sil.fl pal.fr pal.fl pal.larg ' +
    // Segundo grado
    'frase.f3 pal.mp orto.mp pal.mb orto.mb orto.rsuave pal.rsuave orto.rini pal.rini orto.rr pal.rr orto.plural ' +
    'orto.que pal.que orto.gue pal.gue orto.guedie pal.guedie orto.ce pal.ce orto.ge pal.ge sil.dip pal.dip rima.humor').split(' ');
  // Dentro de una misma letra o sílaba: primero escuchar, al final lo que pide producir.
  var PASO = ['ini-buscar', 'ini-igual', 'ini-camino', 'ini-pareja', 'ini-letra', 'ini-completar', 'ini-primera', 'dib-escribir', 'jero-escribir', 'caza-letras', 'ver-encontrar', 'ver-derecha', 'pinta-figura', 'leo-unir', 'nube-armar', 'copia-dibujar', 'dict-escribir', 'lee-responder', 'art-completar', 'son-unir', 'son-separar', 'frase-contar', 'frase-punto', 'frase-dibujo', 'frase-completar', 'frase-ordenar', 'frase-pegadas', 'frase-copiar', 'pal-mirar', 'orto-suena', 'orto-completa', 'orto-plural', 'sonido', 'imagen', 'escribir', 'voz', 'sil-oir', 'sil-palabra', 'sil-hoja', 'sil-dictado', 'pal-palmas', 'pal-ventana', 'pal-mezcla'];
  function etapa(x) {
    if (x.mate) return x.orden;
    // Los de sonido inicial van con su letra; escribir desde el dibujo, con sus palabras; la caza de letras, con las minúsculas.
    // Lo que está en cursiva va junto, en la parte de cursiva.
    if (x.cursiva) { var c = ORDEN.indexOf(x.letra); return ORDEN.indexOf('CURSIVA') + (c < 0 ? 0.999 : c / 1000); }
    var hoja = /^(ver|pinta|leo|nube|art|lee|copia|dict)-/.exec(x.tipo);
    if (hoja) {
      var h = hoja[1], en = ORDEN.indexOf(h === 'leo' ? 'pal.' + x.grupo : h === 'nube' ? 'sil.' + x.grupo : h === 'copia' ? 'frase.' + x.grupo : h === 'dict' ? (x.grupo === 'f1' ? 'frase.f1' : 'orto.' + x.grupo) : h === 'art' || h === 'lee' ? 'frase.f3' : x.letra);
      return en < 0 ? ORDEN.length : en + 0.5;
    }
    var nuevo = /^(ini|dib|jero|caza)-/.exec(x.tipo);
    if (nuevo) {
      var base = ORDEN.indexOf(nuevo[1] === 'dib' ? 'pal.' + x.grupo : nuevo[1] === 'jero' ? 'frase.' + x.grupo : nuevo[1] === 'caza' ? 'MINUSCULA' : x.letra);
      return base < 0 ? ORDEN.length : base + 0.5;
    }
    var clase = /^(sil|pal|fin|intr|rima|orto|son|frase)-/.exec(x.tipo);
    if (!clase && (x.forma === 'minuscula' || x.forma === 'cursiva')) {
      var puesto = ORDEN.indexOf(x.letra);
      return ORDEN.indexOf(x.forma.toUpperCase()) + (puesto < 0 ? 0.999 : puesto / 1000);
    }
    var i = ORDEN.indexOf(clase ? clase[1] + '.' + x.grupo : x.letra);
    return i < 0 ? ORDEN.length : i;
  }

  // Escribir: cada letra una sola vez por práctica (en cualquiera de sus formas). Escuchar: hasta dos veces y nunca seguidas.
  var DE_ESCRIBIR = ['mat-trazo', 'mat-serie', 'escribir', 'sil-hoja', 'sil-dictado', 'ini-primera', 'dib-escribir', 'jero-escribir', 'nube-armar', 'copia-dibujar', 'dict-escribir'];
  var DE_ESCUCHAR = ['sonido', 'imagen', 'voz', 'sil-oir', 'sil-palabra', 'son-unir', 'son-separar', 'fin-final', 'intr-intruso',
    'ini-buscar', 'ini-completar', 'ini-igual', 'ini-camino', 'ini-pareja', 'ini-letra', 'caza-letras', 'ver-encontrar', 'ver-derecha', 'pinta-figura'];
  function letraDe(x) { return x.letra || x.grupo || null; }
  function claseDe(x) { return DE_ESCRIBIR.indexOf(x.tipo) >= 0 ? 'escribir' : DE_ESCUCHAR.indexOf(x.tipo) >= 0 ? 'escuchar' : null; }

  // Primero lo de la última lección completada (de lo más fácil a lo más difícil); cada tercero repasa algo anterior.
  function elegir(estado) {
    var hoy = estado.hoy || (estado.hoy = { ids: {}, escribir: {}, escuchar: {} });
    var ult = estado.ultimo;
    function veces(x) { return estado.vistos[x.id] || 0; }
    function edad(x) { return x.edad || 0; }
    function seguida(x) { return !!ult && !!letraDe(x) && letraDe(x) === letraDe(ult); }
    function dentro(x) {
      var c = claseDe(x), l = letraDe(x);
      return !c || (hoy[c][l] || 0) < (c === 'escribir' ? 1 : 2);
    }
    // Si lo permitido se acaba, se afloja de a poco; la letra ya escrita es lo último que se repite.
    var filtros = [
      function (x) { return !hoy.ids[x.id] && dentro(x) && !seguida(x); },
      function (x) { return dentro(x) && !seguida(x) && x !== ult; },
      function (x) { return claseDe(x) !== 'escribir' && !seguida(x) && x !== ult; },
      function (x) { return x !== ult; },
      function () { return true; }
    ];
    var cand = [], i;
    for (i = 0; !cand.length && i < filtros.length; i++) cand = estado.lista.filter(filtros[i]);
    var masNueva = Math.min.apply(null, estado.lista.map(edad));
    var repasa = estado.n % 3 === 2;
    if (repasa) {
      var viejos = cand.filter(function (x) { return edad(x) > masNueva; });
      if (viejos.length) cand = viejos; else repasa = false;
    }
    function paso(x) { var p = PASO.indexOf(x.tipo); return p < 0 ? PASO.length : p; }
    function nota(x) {
      var distinto = ult && x.tipo === ult.tipo ? 1 : 0;
      // En el repaso rota lo que menos hizo; en lo nuevo manda la lección más reciente.
      return repasa ? [veces(x), distinto, Math.random()]
        : [veces(x) ? 1 : 0, edad(x), veces(x), estado.porTipo[x.tipo] || 0, distinto, etapa(x), paso(x), Math.random()];
    }
    var elegido = cand.map(function (x) { return [nota(x), x]; }).sort(function (a, b) {
      for (var k = 0; k < a[0].length; k++) if (a[0][k] !== b[0][k]) return a[0][k] - b[0][k];
      return 0;
    })[0][1];
    estado.n++; estado.ultimo = elegido; hoy.ids[elegido.id] = true;
    var c = claseDe(elegido);
    if (c) hoy[c][letraDe(elegido)] = (hoy[c][letraDe(elegido)] || 0) + 1;
    estado.porTipo[elegido.tipo] = (estado.porTipo[elegido.tipo] || 0) + 1;
    estado.vistos[elegido.id] = veces(elegido) + 1;
    return elegido;
  }
  function S() { return typeof window !== 'undefined' && window.WaveSilabas ? window.WaveSilabas : require('./taller-silabas.js'); }
  function M() { return typeof window !== 'undefined' && window.WaveMate ? window.WaveMate : require('./taller-mate.js'); }
  function armarLista(filas, hechas) {
    var recientes = [].concat(hechas || []), ultimaLeccion = recientes[0];
    function edadDe(f) { var i = recientes.indexOf(f.lesson_id); return i < 0 ? recientes.length : i; }
    var vistos = {}, lista = [];
    // Primero las lecciones más recientes: si un ejercicio está en dos, vale la más nueva.
    filas.slice().sort(function (a, b) { return edadDe(a) - edadDe(b); }).forEach(function (f) {
      if ((f.activity_path || '').indexOf('practicas/matematica/') === 0) {
        var mate = M().RE.exec(f.activity_path), item = mate && M().leer(mate[1]);
        if (!item || vistos[item.id]) return;
        vistos[item.id] = true; item.repaso = f.lesson_id !== ultimaLeccion; item.edad = edadDe(f); lista.push(item);
        return;
      }
      var otro = /actividad=((?:cur[123]\.)?(?:sil|pal|fin|intr|rima|orto|son|frase|ini|dib|jero|caza|ver|pinta|leo|nube|art|lee|copia|dict)\.[a-z0-9-]+\.[a-z]+)$/.exec(f.activity_path || '');
      if (otro) {
        S().abrir(otro[1]).forEach(function (x) {
          if (vistos[x.id]) return;
          vistos[x.id] = true; x.repaso = f.lesson_id !== ultimaLeccion; x.edad = edadDe(f); lista.push(x);
        });
        return;
      }
      var m = /actividad=(enie|ll|[a-z])-((?:sonido|imagen|voz)(?:-cur)?|(escribir|ficha)-(mayuscula|minuscula|cursiva))$/.exec(f.activity_path || '');
      if (!m || !INFO[m[1]]) return;
      var enCur = /-cur$/.test(m[2]);
      // La hoja para imprimir va junto con "así se escribe": es un solo ejercicio.
      var tipo = m[3] || m[2].replace('-cur', ''), id = m[1] + '-' + m[2];
      if (tipo === 'ficha') { tipo = 'escribir'; id = m[1] + '-escribir-' + m[4]; }
      if (vistos[id]) return;
      vistos[id] = true;
      lista.push({ id: id, letra: m[1], tipo: tipo, forma: m[4] || null, cursiva: enCur, repaso: f.lesson_id !== ultimaLeccion, edad: edadDe(f) });
    });
    return lista;
  }

  // La cuenta de prueba puede saltar a cualquier parte del taller sin hacer todo en orden.
  var ALUMNO_PRUEBA = '2b236b9d-d577-41fd-abbf-382b902e274e';
  function nombreParte(clave, cosas) {
    var p = clave.split('.'), clase = p[0], g = p[1];
    if (clase === 'MINUSCULA') return 'Letras en minúscula';
    if (clase === 'CURSIVA') return 'Letras en cursiva';
    if (!g) return 'Letra ' + mayus(clase);
    if (clase === 'fin') return 'Sonido final ' + g.toUpperCase();
    if (clase === 'intr') return 'El intruso: ' + mayus(g);
    if (clase === 'son') return 'Unir y separar sonidos: ' + g.toUpperCase();
    if (clase === 'sil') return 'Sílabas ' + S().rotulo(g);
    if (clase === 'pal') {
      var muestra = cosas.filter(function (x) { return x.dato && typeof x.dato[1] === 'string'; }).slice(0, 3).map(function (x) { return x.dato[1].replace(/-/g, ''); });
      return 'Palabras: ' + (muestra.length ? muestra.join(', ') : g);
    }
    if (clase === 'frase') return 'Oraciones ' + g.replace('f', '');
    if (clase === 'orto') return 'Reglas para escribir: ' + g;
    return 'Rimas: ' + g;
  }
  function partes(lista) {
    if (lista.length && lista[0].mate) return M().partes(lista);
    var grupos = {};
    lista.forEach(function (x) { var n = Math.floor(etapa(x)); (grupos[n] = grupos[n] || []).push(x); });
    function paso(x) { var p = PASO.indexOf(x.tipo); return p < 0 ? PASO.length : p; }
    return Object.keys(grupos).map(Number).sort(function (a, b) { return a - b; }).map(function (n) {
      var cosas = grupos[n].slice().sort(function (a, b) { return etapa(a) - etapa(b) || paso(a) - paso(b); });
      return { nombre: nombreParte(ORDEN[n] || 'rima.otras', cosas), cosas: cosas };
    });
  }

  function iniciar(vista, lista, alumnoId) {
    // Se recuerda lo ya hecho para que la próxima práctica siga desde donde quedó.
    var esMate = !!(lista[0] && lista[0].mate);
    var clave = 'wa-taller-' + (esMate ? 'mate-' : 'lectura-') + (alumnoId || ''), hechos = {};
    try { hechos = JSON.parse(localStorage.getItem(clave)) || {}; } catch (e) { hechos = {}; }
    var estado = { lista: lista, n: 0, ultimo: null, porTipo: {}, vistos: hechos };
    var usado = 0, desde = Date.now(), pausado = false, limpiar = null, reloj = null;
    var turno = 0, sonando = null;
    function transcurrido() { return usado + (pausado ? 0 : Date.now() - desde); }
    var aprendidas = Object.keys(lista.reduce(function (o, x) { if (INFO[x.letra]) o[x.letra] = 1; return o; }, {}));
    // Con las vocales siempre alcanza para armar tres opciones.
    'aeiou'.split('').forEach(function (v) { if (aprendidas.indexOf(v) < 0) aprendidas.push(v); });
    var todasAprendidas = aprendidas;
    vista.innerHTML = '<div class="ts"><a class="taller-volver" href="#cursos">← Salir de la práctica</a>' +
      '<div class="ts-reloj"><span class="ts-tiempo" role="timer">⏱ 10:00</span><button type="button" class="ts-pausa">⏸ Pausar</button></div>' +
      '<div class="ts-barra" aria-label="Tiempo de práctica"><b></b></div>' +
      '<div class="ts-enpausa" hidden><div>⏸</div><p>La práctica está en pausa.</p><button type="button" class="ts-boton fuerte ts-volver">▶ Seguir</button></div>' +
      '<section class="ts-tarjeta"><p class="ts-tipo"></p><h1></h1><p class="ts-ayuda"></p><button type="button" class="ts-boton ts-consigna">🔊 Escuchar la consigna</button><div class="ts-escena"></div>' +
      '<p class="ts-aviso" role="status"></p><div class="ts-acciones"><button type="button" class="ts-seguir" hidden>Siguiente →</button></div></section></div>';
    var raiz = vista.querySelector('.ts');
    function q(s) { return raiz.querySelector(s); }
    var escena = q('.ts-escena'), seguir = q('.ts-seguir');

    function salir() {
      if (limpiar) { limpiar(); limpiar = null; }
      callar();
    }
    function cerrar() { salir(); clearInterval(reloj); window.removeEventListener('hashchange', cerrar); }
    function pintarReloj() {
      var queda = Math.max(0, DURACION - transcurrido()), seg = Math.ceil(queda / 1000);
      q('.ts-tiempo').textContent = queda ? '⏱ ' + Math.floor(seg / 60) + ':' + ('0' + seg % 60).slice(-2) : '⏱ 0:00 · Terminá este ejercicio';
      q('.ts-barra b').style.width = Math.min(100, transcurrido() / DURACION * 100) + '%';
    }
    function pausar(si) {
      if (si === pausado) return;
      if (si) { usado += Date.now() - desde; pausado = true; callar(); var p = raiz.querySelector('.ts-parar'); if (p && !p.disabled) p.click(); }
      else { desde = Date.now(); pausado = false; }
      q('.ts-enpausa').hidden = !si; q('.ts-tarjeta').hidden = si; q('.ts-pausa').hidden = si;
    }
    q('.ts-pausa').addEventListener('click', function () { pausar(true); });
    q('.ts-volver').addEventListener('click', function () { pausar(false); });
    window.addEventListener('hashchange', cerrar);
    reloj = setInterval(function () {
      if (!document.body.contains(raiz)) { cerrar(); return; }
      pintarReloj();
    }, 500);

    // Reproductor: una cosa por vez y en orden. { audio: archivo, texto: respaldo } o { decir: texto }; "al" marca lo que está sonando.
    function callar() {
      turno++;
      if (sonando) { sonando.pause(); sonando = null; }
      if (window.speechSynthesis) window.speechSynthesis.cancel();
      Array.prototype.forEach.call(raiz.querySelectorAll('.suena'), function (x) { x.classList.remove('suena'); });
    }
    function voz(texto, despues, lento) {
      if (!window.speechSynthesis) { despues(); return; }
      var u = new SpeechSynthesisUtterance(texto); u.lang = 'es-AR'; u.rate = lento ? 0.45 : 0.8;
      var hecho = false, fin = function () { if (!hecho) { hecho = true; clearTimeout(guarda); despues(); } };
      var guarda = setTimeout(fin, 3500 + texto.length * (lento ? 220 : 110));
      u.onend = fin; u.onerror = fin; window.speechSynthesis.speak(u);
    }
    function reproducir(pasos) {
      callar();
      if (pausado) return;
      var mio = turno, i = 0;
      function sigue() {
        if (mio !== turno) return;
        Array.prototype.forEach.call(raiz.querySelectorAll('.suena'), function (x) { x.classList.remove('suena'); });
        var p = pasos[i++];
        if (!p) return;
        if (p.antes) p.antes();
        if (p.al) p.al.classList.add('suena');
        var luego = function () { setTimeout(sigue, 350); };
        if (!p.audio) { voz(p.decir, luego); return; }
        var a = new Audio('/practicas/lectura/audio/' + p.audio + '.mp3?v=3'), fallo = false;
        var respaldo = function () {
          if (fallo || mio !== turno) return; fallo = true;
          if (p.texto) voz(p.texto, luego, true); else { aviso('No se pudo reproducir el sonido. Tocá el parlante otra vez.', false); luego(); }
        };
        if (/^(pal|sil)-/.test(p.audio)) { a.preservesPitch = true; a.playbackRate = 0.85; }
        sonando = a; a.onended = luego; a.onerror = respaldo; a.play().catch(respaldo);
      }
      sigue();
    }
    function decir(texto) { reproducir([{ decir: texto }]); }
    function sonar(letra) { reproducir([{ audio: INFO[letra].audio }]); }
    function aviso(texto, bien) { var a = q('.ts-aviso'); a.textContent = texto; a.className = 'ts-aviso' + (bien === undefined ? '' : bien ? ' bien' : ' otra'); }
    function listo(texto) { if (texto) aviso(texto, true); seguir.hidden = false; }
    // Los chicos todavía no leen: toda consigna se escucha sola y se puede repetir.
    var consigna = [];
    function titulos(tipo, titulo, ayuda, pasos) {
      q('.ts-tipo').textContent = tipo; q('h1').textContent = titulo; q('.ts-ayuda').textContent = ayuda;
      consigna = pasos || [{ decir: titulo + '. ' + ayuda }];
      q('.ts-consigna').hidden = false;
    }
    q('.ts-consigna').addEventListener('click', function () { reproducir(consigna); });
    // Pone un parlante debajo de cada dibujo y reproduce la consigna y después cada opción.
    function escuchables(sonidos) {
      var caja = escena.querySelector('.ts-opciones'), pasos = [];
      Array.prototype.slice.call(caja.children).forEach(function (b) {
        var paso = sonidos(b.getAttribute('data-r'));
        var celda = document.createElement('div'); celda.className = 'ts-celda';
        caja.insertBefore(celda, b); celda.appendChild(b);
        var oir = document.createElement('button'); oir.type = 'button'; oir.className = 'ts-sonar'; oir.textContent = '🔊'; oir.setAttribute('aria-label', 'Escuchar ' + (paso.texto || ''));
        celda.appendChild(oir);
        var conMarca = { audio: paso.audio, texto: paso.texto, decir: paso.decir, al: celda };
        oir.addEventListener('click', function () { reproducir([conMarca]); });
        pasos.push(conMarca);
      });
      consigna = consigna.concat(pasos);
      reproducir(consigna);
    }

    function opciones(html, correcta) {
      var caja = escena.querySelector('.ts-opciones');
      caja.innerHTML = html;
      Array.prototype.forEach.call(caja.children, function (b) {
        b.addEventListener('click', function () {
          if (b.getAttribute('data-r') === correcta) {
            b.classList.add('bien');
            Array.prototype.forEach.call(caja.querySelectorAll('[data-r]'), function (x) { x.disabled = true; });
            listo('¡Muy bien!');
          } else { b.classList.add('otra'); b.disabled = true; aviso('Probá otra vez.', false); }
        });
      });
    }

    var EJERCICIOS = {
      sonido: function (l) {
        titulos('Escuchar la letra', '¿Qué letra escuchaste?', 'Tocá el parlante y elegí la letra.', [{ decir: '¿Qué letra escuchaste?' }, { audio: INFO[l].audio }]);
        escena.innerHTML = '<div class="ts-grande">👂</div><button type="button" class="ts-boton ts-oir">🔊 Escuchar otra vez</button><div class="ts-opciones"></div>';
        opciones(opcionesLetra(l, aprendidas, false).map(function (x) { return '<button type="button" data-r="' + x + '">' + mayus(x) + '</button>'; }).join(''), l);
        escena.querySelector('.ts-oir').addEventListener('click', function () { sonar(l); });
        reproducir(consigna);
      },
      imagen: function (l) {
        var L = mayus(l);
        titulos('Buscar la imagen', '¿Cuál empieza con ' + L + '?', 'Escuchá cada dibujo y tocá uno.', [{ decir: '¿Cuál empieza con este sonido?' }, { audio: INFO[l].audio }]);
        escena.innerHTML = '<div class="ts-grande">' + L + '</div><div class="ts-opciones"></div>';
        var correcta = null;
        var elegidas = opcionesLetra(l, aprendidas, true).map(function (x) { var p = mezclar(INFO[x].palabras)[0]; if (x === l) correcta = p[1]; return p; });
        opciones(elegidas.map(function (p) {
          return '<button type="button" data-r="' + p[1] + '"><span class="ts-dibujo">' + p[0] + '</span><span class="ts-palabra">' + p[1] + '</span></button>';
        }).join(''), correcta);
        escuchables(function (palabra) { return S().sonidoPalabra(palabra); });
      },
      escribir: function (l, forma) {
        var nombre = nombreLetra(l, forma) + ' ' + FORMAS[forma], pdf = '/practicas/lectura/fichas/' + forma + '-' + l + '.pdf';
        titulos('Escribir en papel', 'Así se escribe la ' + nombre, 'Mirá dónde empieza y hacia dónde van las flechas. Hoy repasá solo 5; las otras, otro día.',
          [{ decir: 'Así se escribe esta letra. Mirá dónde empieza y hacia dónde van las flechas. Después escribila en tu hoja. Hoy repasá solo cinco. Las otras podés hacerlas otro día.' }, { decir: 'Es importante que descargues la hoja. Tocá el botón verde grande.' }].concat(INFO[l].audio ? [{ audio: INFO[l].audio }] : []));
        escena.innerHTML = '<div class="ts-demo"></div>' +
          (INFO[l].audio ? '<button type="button" class="ts-boton ts-oir">🔊 Escuchar el sonido</button>' : '') +
          '<a class="ts-descargar" href="' + pdf + '" download="repaso-' + forma + '-' + l + '.pdf"><span>⬇</span> DESCARGAR LA HOJA</a>' +
          '<div class="ts-fila">' +
          '<a class="ts-boton" href="' + pdf + '" target="_blank" rel="noopener">🖨️ Imprimir</a></div>' +
          '<button type="button" class="ts-boton fuerte ts-hecho">✏️ Ya la escribí en mi hoja</button>';
        var parar = demostrar(escena.querySelector('.ts-demo'), LETRAS[forma][l], true);
        limpiar = parar;
        var oir = escena.querySelector('.ts-oir');
        if (oir) oir.addEventListener('click', function () { sonar(l); });
        escena.querySelector('.ts-hecho').addEventListener('click', function () { this.disabled = true; listo('¡Muy bien!'); });
      },
      voz: function (l) {
        var L = mayus(l);
        titulos('Pronunciar y escucharse', 'Ahora decí la ' + L, 'Escuchá el sonido. Después repetilo y grabate.', [{ decir: 'Escuchá el sonido. Después repetilo y grabate.' }, { audio: INFO[l].audio }]);
        escena.innerHTML = '<div class="ts-grande">' + L + '</div><button type="button" class="ts-boton ts-oir">🔊 Escuchar el sonido</button>' +
          '<div class="ts-fila"><button type="button" class="ts-boton ts-grabar">● Grabar mi voz</button><button type="button" class="ts-boton fuerte ts-parar" disabled>■ Terminar</button><button type="button" class="ts-boton ts-escuchar" disabled>▶ Escucharme</button></div>';
        var grabador = null, flujo = null, url = null, vivo = true;
        var bGrabar = escena.querySelector('.ts-grabar'), bParar = escena.querySelector('.ts-parar'), bOir = escena.querySelector('.ts-escuchar');
        function soltar() { if (flujo) { flujo.getTracks().forEach(function (t) { t.stop(); }); flujo = null; } }
        limpiar = function () { vivo = false; if (grabador && grabador.state !== 'inactive') grabador.stop(); soltar(); if (url) URL.revokeObjectURL(url); };
        function sinMicrofono(texto) { aviso(texto, false); seguir.hidden = false; bGrabar.disabled = false; }
        escena.querySelector('.ts-oir').addEventListener('click', function () { sonar(l); });
        bGrabar.addEventListener('click', async function () {
          if (!navigator.mediaDevices || !window.MediaRecorder) { sinMicrofono('Este navegador no permite grabar.'); return; }
          callar();
          bGrabar.disabled = true;
          try {
            var s = await navigator.mediaDevices.getUserMedia({ audio: true });
            if (!vivo) { s.getTracks().forEach(function (t) { t.stop(); }); return; }
            flujo = s;
            var trozos = [];
            grabador = new MediaRecorder(flujo);
            grabador.ondataavailable = function (e) { if (e.data.size) trozos.push(e.data); };
            grabador.onstop = function () {
              soltar(); if (!vivo) return;
              if (url) URL.revokeObjectURL(url);
              url = URL.createObjectURL(new Blob(trozos, { type: grabador.mimeType }));
              bOir.disabled = false; bGrabar.disabled = false; bGrabar.textContent = '↻ Volver a grabar';
              listo('¡Listo! Escuchá cómo sonó tu voz.');
            };
            grabador.start(); bParar.disabled = false; aviso('Te estamos escuchando…');
          } catch (e) { soltar(); sinMicrofono('No pudimos usar el micrófono. Revisá el permiso.'); }
        });
        bParar.addEventListener('click', function () { bParar.disabled = true; if (grabador && grabador.state !== 'inactive') grabador.stop(); });
        bOir.addEventListener('click', function () { if (url) { callar(); sonando = new Audio(url); sonando.play(); } });
        reproducir(consigna);
      }
    };

    function de(tipo, campo) { return lista.filter(function (x) { return x.tipo === tipo; }).map(campo); }
    var contexto = {
      titulos: titulos, escena: escena, opciones: opciones, listo: listo, aviso: aviso, decir: decir, mezclar: mezclar,
      demostrar: demostrar, LETRAS: LETRAS,
      silabas: de('sil-oir', function (x) { return x.dato; }),
      palabras: lista.filter(function (x) { return x.tipo.indexOf('pal-') === 0; }).map(function (x) { return x.dato[1]; }),
      iniciales: de('intr-intruso', function (x) { return x.grupo; }),
      reproducir: reproducir, escuchables: escuchables, consigna: function () { return consigna; },
      audio: function (nombre, texto) { reproducir([{ audio: nombre, texto: texto }]); },
      alSalir: function (f) { limpiar = f; }
    };

    var cola = null, secciones = [], parte = 0;
    function siguiente() {
      salir();
      seguir.hidden = true; aviso('');
      if (!cola && estado.n && transcurrido() >= DURACION) { terminar(); return; }
      var e;
      if (cola) {
        // Prueba: recorre la parte elegida y sigue con la que viene.
        if (!cola.length) { parte = (parte + 1) % secciones.length; cola = secciones[parte].cosas.slice(); raiz.querySelector('.ts-prueba select').value = String(parte); }
        e = cola.shift(); estado.n++;
      } else e = elegir(estado);
      try { localStorage.setItem(clave, JSON.stringify(estado.vistos)); } catch (x) { /* sin memoria local: arranca desde el principio */ }
      var conCursiva = !!e.cursiva;
      escena.className = 'ts-escena';
      escena.classList.toggle('ts-cursiva', conCursiva);
      raiz.classList.toggle('ts-mate', esMate);
      // En cursiva, las opciones salen solo de las letras que tienen lección de cursiva.
      aprendidas = conCursiva ? 'aeioumpsltnd'.split('') : todasAprendidas;
      if (e.mate) M().ejercicio(e, contexto);
      else if (EJERCICIOS[e.tipo]) EJERCICIOS[e.tipo](e.letra, e.forma);
      else window.WaveSilabas.ejercicio(e, contexto);
    }
    function terminar() {
      cerrar();
      q('.ts-barra b').style.width = '100%';
      q('.ts-reloj').hidden = true;
      titulos('Práctica de hoy', '¡Terminaste la práctica de hoy!', 'Hiciste ' + estado.n + ' ejercicios.');
      q('.ts-consigna').hidden = true;
      escena.innerHTML = '<div class="ts-grande">🌟</div><a class="ts-boton fuerte" href="#cursos">Volver a mis cursos</a>';
    }
    seguir.addEventListener('click', siguiente);
    if (alumnoId === ALUMNO_PRUEBA) {
      secciones = partes(lista);
      var panel = document.createElement('label'); panel.className = 'ts-prueba';
      panel.innerHTML = '<span>Solo para Alumno Prueba: ir a</span><select><option value="">Elegí una parte (' + secciones.length + ')</option>' +
        secciones.map(function (s, i) { return '<option value="' + i + '">' + (i + 1) + '. ' + s.nombre + ' (' + s.cosas.length + ')</option>'; }).join('') + '</select>';
      raiz.insertBefore(panel, raiz.querySelector('.ts-reloj'));
      panel.querySelector('select').addEventListener('change', function () {
        if (this.value === '') return;
        parte = Number(this.value); cola = secciones[parte].cosas.slice();
        usado = 0; desde = Date.now(); pausar(false);
        siguiente();
      });
    }
    siguiente();
  }

  var api = { iniciar: iniciar, armarLista: armarLista, elegir: elegir, demostrar: demostrar, LETRAS: LETRAS, INFO: INFO, opcionesLetra: opcionesLetra };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else window.WaveTaller = api;
})();
