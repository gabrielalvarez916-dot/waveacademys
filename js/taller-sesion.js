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

  // Trazos de cada vocal en un cuadro de 100 × 100.
  function ovalo() {
    var p = [], i;
    for (i = 0; i <= 40; i++) { var a = -Math.PI / 2 - i / 40 * 2 * Math.PI; p.push([50 + 28 * Math.cos(a), 50 + 38 * Math.sin(a)]); }
    return p;
  }
  function copa() {
    var p = [[24, 12]], i;
    for (i = 0; i <= 20; i++) { var a = Math.PI - i / 20 * Math.PI; p.push([50 + 26 * Math.cos(a), 62 + 26 * Math.sin(a)]); }
    p.push([76, 12]);
    return p;
  }
  var TRAZOS = {
    a: [[[18, 90], [50, 10], [82, 90]], [[31, 60], [69, 60]]],
    e: [[[30, 10], [30, 90]], [[30, 10], [74, 10]], [[30, 50], [68, 50]], [[30, 90], [74, 90]]],
    i: [[[50, 10], [50, 90]]],
    o: [ovalo()],
    u: [copa()]
  };

  function puntosDe(linea) {
    var out = [], i, k;
    for (i = 1; i < linea.length; i++) {
      var a = linea[i - 1], b = linea[i], n = Math.max(1, Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) / 2));
      for (k = 0; k <= n; k++) out.push([a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n]);
    }
    return out;
  }
  function cerca(p, lista, d) { return lista.some(function (q) { return Math.hypot(p[0] - q[0], p[1] - q[1]) <= d; }); }
  // Bien trazada: cada trazo de la guía quedó recorrido y casi todo lo dibujado va sobre la guía.
  function evaluarTrazo(letra, dibujo) {
    var mios = [];
    dibujo.forEach(function (l) { mios = mios.concat(l.length > 1 ? puntosDe(l) : l); });
    if (!mios.length) return false;
    var guia = TRAZOS[letra].map(puntosDe), toda = [].concat.apply([], guia);
    var completa = guia.every(function (t) { return t.filter(function (p) { return cerca(p, mios, 9); }).length / t.length >= 0.75; });
    var prolija = mios.filter(function (p) { return cerca(p, toda, 12); }).length / mios.length >= 0.75;
    return completa && prolija;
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

  // Convierte las filas de la base en ejercicios. "oido" quedó reemplazado por trazar la letra.
  function armarLista(filas, ultimaLeccion) {
    var vistos = {}, lista = [];
    filas.forEach(function (f) {
      var m = /actividad=([aeiou])-(sonido|imagen|oido|trazo|voz)$/.exec(f.activity_path || '');
      if (!m) return;
      var tipo = m[2] === 'oido' ? 'trazo' : m[2], id = m[1] + '-' + tipo;
      if (vistos[id]) return;
      vistos[id] = true;
      lista.push({ id: id, letra: m[1], tipo: tipo, repaso: f.lesson_id !== ultimaLeccion });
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
      trazo: function (l) {
        var L = l.toUpperCase();
        titulos('Escribir la letra', 'Escribí la ' + L, 'Pasá el dedo o el mouse por arriba de las líneas de puntos.');
        escena.innerHTML = '<canvas class="ts-lienzo" width="600" height="600" aria-label="Lugar para escribir la ' + L + '"></canvas>' +
          '<div class="ts-fila"><button type="button" class="ts-boton ts-borrar">↻ Borrar</button><button type="button" class="ts-boton fuerte ts-revisar">✓ Ya está</button></div>';
        var c = escena.querySelector('canvas'), g = c.getContext('2d'), dibujo = [], actual = null, hecho = false;
        function linea(p, color, ancho, puntos) {
          g.beginPath(); g.strokeStyle = color; g.lineWidth = ancho; g.lineCap = 'round'; g.lineJoin = 'round'; g.setLineDash(puntos || []);
          p.forEach(function (x, i) { if (i) g.lineTo(x[0] * 6, x[1] * 6); else g.moveTo(x[0] * 6, x[1] * 6); });
          g.stroke();
        }
        function pintar() {
          g.clearRect(0, 0, 600, 600);
          TRAZOS[l].forEach(function (t) { linea(t, '#e9e2f8', 64); linea(t, '#7966c5', 8, [2, 20]); });
          dibujo.forEach(function (t) { linea(t.length > 1 ? t : [t[0], t[0]], '#287C70', 30); });
        }
        function punto(e) { var r = c.getBoundingClientRect(); return [(e.clientX - r.left) / r.width * 100, (e.clientY - r.top) / r.height * 100]; }
        c.addEventListener('pointerdown', function (e) { if (hecho) return; e.preventDefault(); if (c.setPointerCapture) c.setPointerCapture(e.pointerId); actual = [punto(e)]; dibujo.push(actual); pintar(); });
        c.addEventListener('pointermove', function (e) { if (!actual) return; e.preventDefault(); actual.push(punto(e)); pintar(); });
        ['pointerup', 'pointercancel'].forEach(function (n) { c.addEventListener(n, function () { actual = null; }); });
        escena.querySelector('.ts-borrar').addEventListener('click', function () { if (hecho) return; dibujo = []; aviso(''); pintar(); });
        escena.querySelector('.ts-revisar').addEventListener('click', function () {
          if (hecho) return;
          if (evaluarTrazo(l, dibujo)) { hecho = true; listo('¡Muy bien! Escribiste la ' + L + '.'); }
          else aviso('Repasá todas las líneas sin salirte. Tocá «Borrar» para empezar de nuevo.', false);
        });
        pintar();
        decir('Escribí la ' + VOCALES[l].sonido);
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
      EJERCICIOS[e.tipo](e.letra);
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

  var api = { iniciar: iniciar, armarLista: armarLista, elegir: elegir, evaluarTrazo: evaluarTrazo, TRAZOS: TRAZOS };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else window.WaveTaller = api;
})();
