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

  // Cómo se escribe cada vocal: un camino por trazo, en el orden y sentido en que se hace.
  // Renglones: arriba en 12, medio en 46 y base en 80.
  var FORMAS = { mayuscula: 'mayúscula', minuscula: 'minúscula', cursiva: 'cursiva' };
  var LETRAS = {
    mayuscula: {
      a: ['M50 12 L24 80', 'M50 12 L76 80', 'M34 54 L66 54'],
      e: ['M32 12 L32 80', 'M32 12 L70 12', 'M32 46 L64 46', 'M32 80 L70 80'],
      i: ['M50 12 L50 80'],
      o: ['M50 12 C32 12 22 28 22 46 C22 64 32 80 50 80 C68 80 78 64 78 46 C78 28 68 12 50 12'],
      u: ['M28 12 L28 56 C28 72 37 80 50 80 C63 80 72 72 72 56 L72 12']
    },
    minuscula: {
      a: ['M66 53 C62 48 57 46 50 46 C40 46 34 54 34 63 C34 73 41 80 50 80 C59 80 66 73 66 63', 'M66 46 L66 80'],
      e: ['M34 63 L66 63 C66 53 59 46 50 46 C40 46 34 54 34 63 C34 74 41 80 51 80 C57 80 62 78 65 74'],
      i: ['M50 46 L50 80', 'M50 31 L50 33'],
      o: ['M50 46 C40 46 34 54 34 63 C34 73 40 80 50 80 C60 80 66 73 66 63 C66 54 60 46 50 46'],
      u: ['M36 46 L36 68 C36 76 41 80 49 80 C57 80 64 74 64 65', 'M64 46 L64 80']
    },
    cursiva: {
      a: ['M63 52 C58 44 46 45 39 54 C32 64 34 79 45 80 C55 80 62 66 63 52 L64 46 C62 58 58 79 66 80 C71 80 76 75 80 69'],
      e: ['M22 76 C36 74 62 64 62 53 C61 43 49 44 43 54 C36 66 39 80 52 80 C62 80 70 74 78 66'],
      i: ['M30 75 C39 68 46 57 50 46 C49 58 44 79 53 80 C60 80 66 74 71 68', 'M53 31 L52 33'],
      o: ['M52 46 C41 46 34 56 34 66 C34 74 40 80 48 80 C58 80 65 71 65 61 C65 52 59 46 52 46 C47 50 55 60 78 53'],
      u: ['M24 73 C31 67 37 56 40 46 C39 58 33 79 44 80 C54 80 62 62 64 46 C63 58 58 79 67 80 C72 80 77 75 81 69', '']
    }
  };
  LETRAS.cursiva.u.pop();
  function nombreLetra(l, forma) { return forma === 'mayuscula' ? l.toUpperCase() : l; }

  // Dibuja la letra: sombra completa y, encima, cada trazo con su número de inicio y sus flechas.
  function demostrar(caja, trazos) {
    var NS = 'http://www.w3.org/2000/svg', vivo = true, cuadro = null;
    var doc = caja.ownerDocument;
    function el(tag, attrs, padre) { var e = doc.createElementNS(NS, tag); Object.keys(attrs).forEach(function (k) { e.setAttribute(k, attrs[k]); }); padre.appendChild(e); return e; }
    var svg = el('svg', { viewBox: '0 0 100 96', 'class': 'ts-letra', role: 'img', 'aria-label': 'Cómo se escribe la letra' }, caja);
    [12, 46, 80].forEach(function (y) { el('line', { x1: 4, x2: 96, y1: y, y2: y, stroke: y === 46 ? '#bdbdbd' : '#7a7a7a', 'stroke-width': 0.6, 'stroke-dasharray': y === 46 ? '2 2' : '0' }, svg); });
    var base = { fill: 'none', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' };
    trazos.forEach(function (d) { el('path', Object.assign({ d: d, stroke: '#d9d9d9', 'stroke-width': 6 }, base), svg); });
    var capa = el('g', {}, svg), numeros = [];
    function animar(n) {
      if (!vivo || n >= trazos.length) return;
      var camino = el('path', Object.assign({ d: trazos[n], stroke: '#000', 'stroke-width': 4.2 }, base), capa);
      var largo = camino.getTotalLength(), ini = camino.getPointAtLength(0), sig = camino.getPointAtLength(Math.min(2, largo));
      var dx = sig.x - ini.x, dy = sig.y - ini.y, m = Math.hypot(dx, dy) || 1;
      var marca = el('g', {}, capa);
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

  // Elige el siguiente: nunca el mismo tipo dos veces seguidas, y cada tercero es de repaso si lo hay.
  function elegir(estado) {
    var foco = estado.lista.filter(function (x) { return !x.repaso; });
    var repaso = estado.lista.filter(function (x) { return x.repaso; });
    var base = repaso.length && estado.n % 3 === 2 ? repaso : (foco.length ? foco : repaso);
    var ult = estado.ultimo;
    function otroTipo(x) { return !ult || x.tipo !== ult.tipo; }
    var cand = base.filter(otroTipo);
    if (!cand.length) cand = estado.lista.filter(otroTipo);
    if (!cand.length) cand = base;
    function nota(x) {
      return (estado.porTipo[x.tipo] || 0) * 1000 + (estado.vistos[x.id] || 0) * 100 + (ult && x.letra === ult.letra ? 10 : 0) + Math.random();
    }
    var elegido = cand.map(function (x) { return [nota(x), x]; }).sort(function (a, b) { return a[0] - b[0]; })[0][1];
    estado.n++; estado.ultimo = elegido;
    estado.porTipo[elegido.tipo] = (estado.porTipo[elegido.tipo] || 0) + 1;
    estado.vistos[elegido.id] = (estado.vistos[elegido.id] || 0) + 1;
    return elegido;
  }

  // Convierte las filas de la base en ejercicios (cada una atada a su lección).
  function armarLista(filas, ultimaLeccion) {
    var vistos = {}, lista = [];
    filas.forEach(function (f) {
      var m = /actividad=([aeiou])-(sonido|imagen|voz|(escribir|ficha)-(mayuscula|minuscula|cursiva))$/.exec(f.activity_path || '');
      if (!m) return;
      var tipo = m[3] || m[2], id = m[1] + '-' + m[2];
      if (vistos[id]) return;
      vistos[id] = true;
      lista.push({ id: id, letra: m[1], tipo: tipo, forma: m[4] || null, repaso: f.lesson_id !== ultimaLeccion });
    });
    return lista;
  }

  function iniciar(vista, lista) {
    var estado = { lista: lista, n: 0, ultimo: null, porTipo: {}, vistos: {} };
    var inicio = Date.now(), limpiar = null, reloj = null;
    vista.innerHTML = '<div class="ts"><a class="taller-volver" href="#cursos">← Salir de la práctica</a>' +
      '<div class="ts-barra" aria-label="Tiempo de práctica"><b></b></div>' +
      '<section class="ts-tarjeta"><p class="ts-tipo"></p><h1></h1><p class="ts-ayuda"></p><div class="ts-escena"></div>' +
      '<p class="ts-aviso" role="status"></p><div class="ts-acciones"><button type="button" class="ts-seguir" hidden>Siguiente →</button></div></section></div>';
    var raiz = vista.querySelector('.ts');
    function q(s) { return raiz.querySelector(s); }
    var escena = q('.ts-escena'), seguir = q('.ts-seguir');

    function salir() {
      if (limpiar) { limpiar(); limpiar = null; }
      if (window.speechSynthesis) window.speechSynthesis.cancel();
    }
    function cerrar() { salir(); clearInterval(reloj); window.removeEventListener('hashchange', cerrar); }
    window.addEventListener('hashchange', cerrar);
    reloj = setInterval(function () {
      if (!document.body.contains(raiz)) { cerrar(); return; }
      q('.ts-barra b').style.width = Math.min(100, (Date.now() - inicio) / DURACION * 100) + '%';
    }, 1000);

    function decir(texto) {
      if (!window.speechSynthesis) return;
      window.speechSynthesis.cancel();
      var u = new SpeechSynthesisUtterance(texto); u.lang = 'es-AR'; u.rate = 0.78; window.speechSynthesis.speak(u);
    }
    function sonar(letra) {
      var s = VOCALES[letra].sonido;
      new Audio('/practicas/lectura/audio/' + letra + '.mp3').play().catch(function () { decir(s + '. ' + s + '. ' + s + '.'); });
    }
    function aviso(texto, bien) { var a = q('.ts-aviso'); a.textContent = texto; a.className = 'ts-aviso' + (bien === undefined ? '' : bien ? ' bien' : ' otra'); }
    function listo(texto) { if (texto) aviso(texto, true); seguir.hidden = false; }
    function titulos(tipo, titulo, ayuda) { q('.ts-tipo').textContent = tipo; q('h1').textContent = titulo; q('.ts-ayuda').textContent = ayuda; }

    function opciones(html, correcta) {
      var caja = escena.querySelector('.ts-opciones');
      caja.innerHTML = html;
      Array.prototype.forEach.call(caja.children, function (b) {
        b.addEventListener('click', function () {
          if (b.getAttribute('data-r') === correcta) {
            b.classList.add('bien');
            Array.prototype.forEach.call(caja.children, function (x) { x.disabled = true; });
            listo('¡Muy bien!');
          } else { b.classList.add('otra'); b.disabled = true; aviso('Probá otra vez.', false); }
        });
      });
    }

    var EJERCICIOS = {
      sonido: function (l) {
        titulos('Escuchar la letra', '¿Qué letra escuchaste?', 'Tocá el parlante y elegí la letra.');
        escena.innerHTML = '<div class="ts-grande">👂</div><button type="button" class="ts-boton ts-oir">🔊 Escuchar otra vez</button><div class="ts-opciones"></div>';
        var otras = mezclar('aeiou'.split('').filter(function (x) { return x !== l; })).slice(0, 2);
        opciones(mezclar([l].concat(otras)).map(function (x) { return '<button type="button" data-r="' + x + '">' + x.toUpperCase() + '</button>'; }).join(''), l);
        escena.querySelector('.ts-oir').addEventListener('click', function () { sonar(l); });
        sonar(l);
      },
      imagen: function (l) {
        var L = l.toUpperCase();
        titulos('Buscar la imagen', '¿Cuál empieza con ' + L + '?', 'Mirá los dibujos y tocá uno.');
        escena.innerHTML = '<div class="ts-grande">' + L + '</div><div class="ts-opciones"></div>';
        var bien = mezclar(VOCALES[l].palabras)[0];
        var otras = mezclar('aeiou'.split('').filter(function (x) { return x !== l; })).slice(0, 2).map(function (x) { return mezclar(VOCALES[x].palabras)[0]; });
        opciones(mezclar([bien].concat(otras)).map(function (p) {
          return '<button type="button" data-r="' + p[1] + '"><span class="ts-dibujo">' + p[0] + '</span><span class="ts-palabra">' + p[1] + '</span></button>';
        }).join(''), bien[1]);
        decir('¿Cuál empieza con ' + VOCALES[l].sonido + '?');
      },
      escribir: function (l, forma) {
        var nombre = nombreLetra(l, forma) + ' ' + FORMAS[forma];
        titulos('Escribir en papel', 'Así se escribe la ' + nombre, 'Mirá dónde empieza y hacia dónde van las flechas. Después escribila en tu hoja.');
        escena.innerHTML = '<div class="ts-demo"></div><button type="button" class="ts-boton ts-repetir">↻ Verlo otra vez</button>' +
          '<button type="button" class="ts-boton fuerte ts-hecho">✏️ Ya la escribí en mi hoja</button>';
        var caja = escena.querySelector('.ts-demo'), parar = null;
        function mostrar() { if (parar) parar(); caja.innerHTML = ''; parar = demostrar(caja, LETRAS[forma][l]); }
        limpiar = function () { if (parar) parar(); };
        escena.querySelector('.ts-repetir').addEventListener('click', mostrar);
        escena.querySelector('.ts-hecho').addEventListener('click', function () { this.disabled = true; listo('¡Muy bien!'); });
        mostrar();
        decir('Así se escribe la ' + VOCALES[l].sonido + ' ' + FORMAS[forma] + '. Mirá dónde empieza y después escribila en tu hoja.');
      },
      ficha: function (l, forma) {
        var nombre = nombreLetra(l, forma) + ' ' + FORMAS[forma], pdf = '/practicas/lectura/fichas/' + forma + '-' + l + '.pdf';
        titulos('Repasar el trazo en papel', 'Repasá la ' + nombre, 'Imprimí la hoja y repasá la letra 10 veces con tu lápiz.');
        escena.innerHTML = '<div class="ts-grande">🖨️</div><div class="ts-fila"><a class="ts-boton" href="' + pdf + '" download="repaso-' + forma + '-' + l + '.pdf">⬇ Descargar PDF</a>' +
          '<a class="ts-boton" href="' + pdf + '" target="_blank" rel="noopener">🖨️ Abrir para imprimir</a></div>' +
          '<button type="button" class="ts-boton fuerte ts-hecho">✏️ Ya hice mi hoja</button>';
        escena.querySelector('.ts-hecho').addEventListener('click', function () { this.disabled = true; listo('¡Muy bien!'); });
        decir('Imprimí la hoja y repasá la letra ' + VOCALES[l].sonido + ' diez veces.');
      },
      voz: function (l) {
        var L = l.toUpperCase();
        titulos('Pronunciar y escucharse', 'Ahora decí la ' + L, 'Escuchá el sonido largo. Después repetilo y grabate.');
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
        bOir.addEventListener('click', function () { if (url) new Audio(url).play(); });
        sonar(l);
      }
    };

    function siguiente() {
      salir();
      seguir.hidden = true; aviso('');
      if (estado.n && Date.now() - inicio >= DURACION) { terminar(); return; }
      var e = elegir(estado);
      EJERCICIOS[e.tipo](e.letra, e.forma);
    }
    function terminar() {
      cerrar();
      q('.ts-barra b').style.width = '100%';
      titulos('Práctica de hoy', '¡Terminaste la práctica de hoy!', 'Hiciste ' + estado.n + ' ejercicios.');
      escena.innerHTML = '<div class="ts-grande">🌟</div><a class="ts-boton fuerte" href="#cursos">Volver a mis cursos</a>';
    }
    seguir.addEventListener('click', siguiente);
    siguiente();
  }

  var api = { iniciar: iniciar, armarLista: armarLista, elegir: elegir, demostrar: demostrar, LETRAS: LETRAS };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else window.WaveTaller = api;
})();
