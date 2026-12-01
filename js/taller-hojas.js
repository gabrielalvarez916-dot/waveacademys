// Taller de lectura: practicar lo mismo de otras maneras (encontrar letras, pintar, leer y unir, sílabas, oraciones y dictado).
// Cada ejercicio sirve para distintas letras; la lección donde se abre decide cuándo aparece, en imprenta mayúscula o en cursiva.
(function () {
  'use strict';
  function S() { return typeof window !== 'undefined' && window.WaveSilabas ? window.WaveSilabas : require('./taller-silabas.js'); }
  function I() { return typeof window !== 'undefined' && window.WaveInicio ? window.WaveInicio : require('./taller-inicio.js'); }

  var VOCALES = 'a e i o u'.split(' ');
  var ORDEN = 'a e i o u m p s l t n d c f b r g j v ll y z q k'.split(' ');
  // Sílabas disponibles para "armar palabras": las del grupo que se acaba de aprender y las anteriores.
  var NUBES = { m: ['m', 'p'], s: ['m', 'p', 's', 'l'], t: ['p', 's', 'l', 't', 'n', 'd'], c: ['t', 'n', 'd', 'c', 'f', 'b'] };
  var NUBE_PASOS = { m: ['1'], s: ['1', '2'], t: ['2', '3'], c: ['3', '4'] };

  // Oraciones propias, solo con palabras que ya tienen grabación. f1: hasta la B (primero). f2: segundo grado.
  // [oración, dibujo]
  var COPIAS = {
    f1: [['EL OSO COME.', '🐻🍽️'], ['LA FOCA NADA.', '🦭🌊'], ['MAMÁ TOMA SOPA.', '👩🍲'], ['EL PATO NADA.', '🦆🌊'], ['ANA COME UN TOMATE.', '👧🍅'], ['LA LUNA SALE.', '🌙✨']],
    f2: [['El gato duerme en la silla.', '🐱🪑'], ['Mi perro corre mucho.', '🐶💨'], ['La luna brilla.', '🌙✨'], ['La niña lee un libro.', '👧📖'], ['La jirafa come hojas.', '🦒🍃'], ['El pato nada rápido.', '🦆💨']]
  };
  // En cursiva de segundo: solo vocales y M, P, S, L, T, N, D.
  COPIAS.cur = [['Mamá toma sopa.', '👩🍲'], ['El pato nada solo.', '🦆🌊'], ['La luna sale.', '🌙✨'], ['Ana toma la pelota.', '👧⚽']];
  var DICTADOS = {
    f1: ['EL OSO COME.', 'MAMÁ TOMA SOPA.', 'LA FOCA NADA.', 'ANA COME UN TOMATE.', 'EL PATO NADA.', 'LA LUNA SALE.'],
    cur: ['Mamá toma sopa.', 'El pato nada.', 'La luna sale.', 'Ana toma la pelota.'],
    // Dos oraciones seguidas, como un dictado corto.
    mp: [['El tambor está en el campo.', 'Ana toma la trompeta.']],
    rr: [['El perro corre mucho.', 'La rana salta en el charco.']]
  };
  // [oración, [pregunta, correcta, otra, otra]...]. Todo se responde con lo que dice la oración.
  var LECTURAS = {
    '1': [
      ['El gato duerme en la silla.', ['¿Quién duerme?', '🐱', '🐶', '🦆'], ['¿Dónde duerme?', '🪑', '🛏️', '🌳']],
      ['La jirafa come hojas.', ['¿Quién come?', '🦒', '🐘', '🐒'], ['¿Qué come?', '🍃', '🍌', '🍞']],
      ['La niña lee un libro.', ['¿Quién lee?', '👧', '👨', '👵'], ['¿Qué lee?', '📖', '🗺️', '✉️']],
      ['La rana salta en el charco.', ['¿Quién salta?', '🐸', '🐰', '🐱'], ['¿Dónde salta?', '💧', '🪑', '🛏️']],
      ['Mi perro corre mucho.', ['¿Quién corre?', '🐶', '🐱', '🦆'], ['¿Qué hace?', '🏃', '🛏️', '📖']]
    ],
    cur: [
      ['Mamá toma sopa.', ['¿Quién toma sopa?', '👩', '👨', '👶'], ['¿Qué toma?', '🍲', '🍦', '🍌']],
      ['El pato nada solo.', ['¿Quién nada?', '🦆', '🐱', '🦁'], ['¿Qué hace el pato?', '🌊', '🛏️', '🍽️']],
      ['Ana toma la pelota.', ['¿Qué toma Ana?', '⚽', '🍲', '📖'], ['¿Quién toma la pelota?', '👧', '👴', '🐶']]
    ]
  };
  // [dibujo, el/la/los/las, palabra]
  var ARTICULOS = {
    '1': [['🐘', 'el', 'elefante'], ['🐢', 'la', 'tortuga'], ['🦒', 'la', 'jirafa'], ['🐍', 'la', 'serpiente'], ['🐟', 'el', 'pez'], ['🐮', 'la', 'vaca']],
    '2': [['📄📄', 'los', 'papeles'], ['🏠🏠', 'las', 'casas'], ['🦆🦆', 'los', 'patos'], ['🌼🌼', 'las', 'flores'], ['🚆🚆', 'los', 'trenes'], ['🛏️🛏️', 'las', 'camas']],
    cur: [['🐒', 'el', 'mono'], ['🌙', 'la', 'luna'], ['🦆', 'el', 'pato'], ['🍲', 'la', 'sopa'], ['🦆🦆', 'los', 'patos'], ['📄📄', 'los', 'papeles']]
  };
  // Dibujos de casillas (1 = casilla con la letra buscada) que aparecen al pintar.
  var FIGURAS = [
    ['un corazón', ['0110110', '1111111', '1111111', '0111110', '0011100', '0001000']],
    ['una casa', ['0001000', '0011100', '0111110', '1111111', '0110110', '0110110']],
    ['un árbol', ['0011100', '0111110', '1111111', '0111110', '0001000', '0001000']],
    ['un barco', ['0001000', '0001100', '0001110', '1111111', '0111110', '0000000']],
    ['una flecha', ['0001000', '0000100', '1111110', '1111111', '0000100', '0001000']]
  ];

  var TIPOS = { ver: ['encontrar', 'derecha'], pinta: ['figura'], leo: ['unir'], nube: ['armar'], art: ['completar'], lee: ['responder'], copia: ['dibujar'], dict: ['escribir'] };
  var CODIGO = /^(ver|pinta|leo|nube|art|lee|copia|dict)\.([a-z0-9]+)\.([a-z]+)$/;

  function grande(l) { return l === 'enie' ? 'Ñ' : l.toUpperCase(); }
  // Cómo se puede mostrar mal una letra sin que quede igual a la bien escrita.
  var ESPEJO = 'b c d e f g j k l n p q r s z ll'.split(' '), VUELTA = 'a m t u v y'.split(' ');
  function giro(l, cursiva) {
    if (cursiva) return ['scaleX(-1)', 'rotate(180deg)'];
    if (ESPEJO.indexOf(l) >= 0) return ['scaleX(-1)', 'rotate(180deg) scaleX(-1)'];
    if (VUELTA.indexOf(l) >= 0) return ['scaleY(-1)', 'rotate(90deg)'];
    return null;
  }

  function palabras(grupo) { return I().palabrasDibujo(grupo); }
  function abrir(codigo) {
    var m = CODIGO.exec(codigo);
    if (!m || TIPOS[m[1]].indexOf(m[3]) < 0) return [];
    var clase = m[1], grupo = m[2], tipo = clase + '-' + m[3], datos = [], letra = clase + grupo, i;
    if (clase === 'ver' || clase === 'pinta') {
      if (ORDEN.indexOf(grupo) < 0 && grupo !== 'enie' && grupo !== 'h') return [];
      letra = grupo;
      if (m[3] === 'derecha' && !giro(grupo, false)) return [];
      datos = [grupo];
    } else if (clase === 'leo') {
      var p = palabras(grupo);
      for (i = 0; i < p.length; i += 4) if (p.length - i > 2) datos.push(p.slice(i, i + 4));
    } else if (clase === 'nube') datos = NUBES[grupo] ? [grupo] : [];
    else if (clase === 'art') datos = ARTICULOS[grupo] || [];
    else if (clase === 'lee') datos = LECTURAS[grupo] || [];
    else if (clase === 'copia') datos = COPIAS[grupo] || [];
    else datos = DICTADOS[grupo] || [];
    return datos.map(function (d, n) { return { id: codigo + '.' + n, letra: letra, tipo: tipo, grupo: grupo, dato: d, vez: n }; });
  }

  function ejercicio(item, ctx) {
    var escena = ctx.escena, mezclar = ctx.mezclar, tipo = item.tipo, dato = item.dato, cur = !!item.cursiva;
    // En cursiva la letra se muestra en minúscula, que es la que se enseña; en imprenta, en mayúscula.
    function L(l) { return cur ? (l === 'enie' ? 'ñ' : l) : grande(l); }
    function voz(p) { return S().sonidoPalabra(p.toLowerCase()); }
    function dichas(oracion) { return S().sueltas(oracion).map(voz); }
    function audio(l) { return { audio: { b: 'b', v: 'b', c: 'k', k: 'k', q: 'k', s: 's', z: 's', y: 'y', ll: 'y' }[l] || l, texto: l }; }
    function parlante(palabra) { return '<button type="button" class="ti-oir" data-oir="' + palabra + '" aria-label="Escuchar">🔊</button>'; }
    function T(texto) { return cur ? texto : texto.toUpperCase(); }
    function oirTodos() {
      Array.prototype.forEach.call(escena.querySelectorAll('[data-oir]'), function (b) {
        b.addEventListener('click', function () { ctx.reproducir(dichas(b.getAttribute('data-oir'))); });
      });
    }
    function cada(sel, fn) { Array.prototype.forEach.call(escena.querySelectorAll(sel), fn); }
    function mal(texto) { ctx.aviso(texto || 'Probá otra vez.', false); ctx.reproducir([{ decir: texto || 'Probá otra vez.' }]); }
    // Primero en la hoja; recién después se destapa para comparar.
    function enPapel(consigna, mostrar) {
      var caja = document.createElement('div'); caja.className = 'ts-papel';
      caja.innerHTML = '<p>✏️ ' + consigna + '</p><button type="button" class="ts-boton fuerte">Ya lo hice, quiero comparar</button>';
      escena.appendChild(caja);
      caja.querySelector('button').addEventListener('click', function () { this.remove(); mostrar(caja); ctx.listo('Compará con tu hoja.'); });
    }
    function solucion(caja, texto) { var r = document.createElement('p'); r.className = 'ts-solucion' + (texto.length > 8 ? ' ts-larga' : ''); r.textContent = texto; caja.appendChild(r); }
    function otrasLetras(l, n) {
      var sonidos = VOCALES.indexOf(l) >= 0 ? 'm p s l t n d'.split(' ') : I().distintas(l);
      if (cur) sonidos = sonidos.filter(function (x) { return 'a e i o u m p s l t n d'.split(' ').indexOf(x) >= 0; });
      return mezclar(sonidos.filter(function (x) { return x !== l; })).slice(0, n);
    }

    if (tipo === 'ver-encontrar') {
      var otras = otrasLetras(dato, 5), fichas = [], k;
      for (k = 0; k < 5; k++) fichas.push(dato);
      for (k = 0; k < 11; k++) fichas.push(otras[k % otras.length]);
      var faltan = 5;
      ctx.titulos('Encontrá la letra', 'Tocá todas las ' + L(dato), 'Hay cinco escondidas entre otras letras.', [{ decir: 'Tocá todas las letras que suenan así. Hay cinco.' }, audio(dato)]);
      escena.innerHTML = '<div class="th-revuelto">' + mezclar(fichas).map(function (x, i) { return '<button type="button" class="th-l r' + (i % 5) + '" data-l="' + x + '">' + L(x) + '</button>'; }).join('') + '</div>';
      cada('.th-l', function (b) {
        b.addEventListener('click', function () {
          if (b.getAttribute('data-l') !== dato) { mal('Esa es otra letra.'); return; }
          b.classList.add('bien'); b.disabled = true;
          if (!--faltan) ctx.listo('¡Encontraste las cinco!'); else ctx.aviso('¡Muy bien!', true);
        });
      });
      ctx.reproducir(ctx.consigna());
    } else if (tipo === 'ver-derecha') {
      var g = giro(dato, cur), lista = mezclar([null, null, null, g[0], g[1], g[0]]), quedan = 3;
      ctx.titulos('Bien o al revés', 'Tocá las que están bien escritas', 'Tres están bien. Las otras están dadas vuelta.', [{ decir: 'Tocá las letras que están bien escritas. Son tres.' }]);
      escena.innerHTML = '<div class="th-revuelto">' + lista.map(function (t) { return '<button type="button" class="th-l" data-bien="' + (t ? 0 : 1) + '"><span style="transform:' + (t || 'none') + '">' + L(dato) + '</span></button>'; }).join('') + '</div>';
      cada('.th-l', function (b) {
        b.addEventListener('click', function () {
          if (b.getAttribute('data-bien') !== '1') { b.classList.add('otra'); b.disabled = true; mal('Esa está al revés.'); return; }
          b.classList.add('bien'); b.disabled = true;
          if (!--quedan) enPapel('Escribí en tu hoja la letra bien escrita.', function (c) { solucion(c, L(dato)); }); else ctx.aviso('¡Muy bien!', true);
        });
      });
      ctx.reproducir(ctx.consigna());
    } else if (tipo === 'pinta-figura') {
      var figura = FIGURAS[Math.max(0, ORDEN.indexOf(dato)) % FIGURAS.length], resto = otrasLetras(dato, 4), pendientes = 0;
      var celdas = figura[1].join('').split('').map(function (v) { if (v === '1') pendientes++; return v === '1' ? dato : mezclar(resto)[0]; });
      ctx.titulos('Pintá y descubrí', 'Pintá los cuadros con la ' + L(dato), 'Cuando termines vas a ver un dibujo.', [{ decir: 'Pintá todos los cuadros que tienen la letra que suena así. Vas a descubrir un dibujo.' }, audio(dato)]);
      escena.innerHTML = '<div class="th-mosaico">' + celdas.map(function (x) { return '<button type="button" class="th-c" data-l="' + x + '">' + L(x) + '</button>'; }).join('') + '</div>';
      cada('.th-c', function (b) {
        b.addEventListener('click', function () {
          if (b.getAttribute('data-l') !== dato) { mal('Esa es otra letra.'); return; }
          b.classList.add('pintada'); b.disabled = true;
          if (!--pendientes) { escena.querySelector('.th-mosaico').classList.add('listo'); ctx.listo('¡Apareció ' + figura[0] + '!'); ctx.reproducir([{ decir: '¡Apareció ' + figura[0] + '!' }]); }
          else ctx.aviso('¡Muy bien!', true);
        });
      });
      ctx.reproducir(ctx.consigna());
    } else if (tipo === 'leo-unir') {
      var izq = mezclar(dato), der = mezclar(dato), hechos = 0, elegida = null;
      function mostrarP(w) { return cur ? w : w.toUpperCase(); }
      ctx.titulos('Leo y uno', 'Uní cada palabra con su dibujo', 'Leé la palabra, tocala y después tocá su dibujo.', [{ decir: 'Leé cada palabra, tocala y después tocá su dibujo.' }]);
      escena.innerHTML = '<div class="ti-pares"><div class="ti-col">' + izq.map(function (x) { return '<button type="button" class="ti-carta th-palabra" data-w="' + x[1] + '">' + mostrarP(x[1]) + '</button>'; }).join('') +
        '</div><div class="ti-col">' + der.map(function (x) { return '<button type="button" class="ti-carta th-dib" data-w="' + x[1] + '" aria-label="Dibujo">' + x[0] + '</button>'; }).join('') + '</div></div>';
      cada('.th-palabra', function (b) { b.addEventListener('click', function () { if (elegida) elegida.classList.remove('elegida'); elegida = b; b.classList.add('elegida'); }); });
      cada('.th-dib', function (b) {
        b.addEventListener('click', function () {
          if (!elegida) { mal('Primero tocá una palabra.'); return; }
          if (elegida.getAttribute('data-w') !== b.getAttribute('data-w')) { mal('Leé la palabra otra vez.'); return; }
          var w = b.getAttribute('data-w');
          [elegida, b].forEach(function (x) { x.classList.remove('elegida'); x.classList.add('par0'); x.disabled = true; });
          elegida = null; hechos++;
          ctx.reproducir([voz(w)]);
          if (hechos === dato.length) enPapel('Elegí dos palabras y escribilas en tu hoja.', function (c) { solucion(c, dato.map(function (x) { return mostrarP(x[1]); }).join(' · ')); });
          else ctx.aviso('¡Muy bien!', true);
        });
      });
      ctx.reproducir(ctx.consigna());
    } else if (tipo === 'nube-armar') {
      var silabas = [];
      NUBES[dato].forEach(function (g) { silabas = silabas.concat(mezclar(S().GRUPOS[g]).slice(0, 2)); });
      var ejemplos = [];
      NUBE_PASOS[dato].forEach(function (g) { ejemplos = ejemplos.concat(palabras(g)); });
      // Que cada ejemplo se pueda armar de verdad con las sílabas de la nube.
      var partidas = [];
      NUBE_PASOS[dato].forEach(function (g) { partidas = partidas.concat((S().PASOS[g] || []).filter(function (p) { return p[0]; })); });
      var elegidos = mezclar(partidas).slice(0, 3);
      elegidos.forEach(function (p) { p[1].split('-').forEach(function (s) { if (silabas.indexOf(s) < 0) silabas.push(s); }); });
      ctx.titulos('La nube de sílabas', 'Armá palabras y dibujalas', 'Juntá sílabas, escribí tres palabras en tu hoja y dibujá cada una.', [{ decir: 'Tocá las sílabas para escucharlas. Armá tres palabras, escribilas en tu hoja y hacé un dibujo de cada una.' }]);
      escena.innerHTML = '<div class="th-nube">' + mezclar(silabas).map(function (s) { return '<button type="button" data-oir-s="' + s + '">' + (cur ? s : s.toUpperCase()) + '</button>'; }).join('') + '</div>';
      cada('[data-oir-s]', function (b) {
        var s = b.getAttribute('data-oir-s');
        b.addEventListener('click', function () { ctx.reproducir([{ audio: 'sil-' + S().archivo(s), texto: s }]); });
      });
      enPapel('Escribí tres palabras y dibujalas.', function (c) {
        var p = document.createElement('p'); p.textContent = 'Por ejemplo:'; c.appendChild(p);
        solucion(c, elegidos.map(function (x) { var w = x[1].replace(/-/g, ''); return x[0] + ' ' + (cur ? w : w.toUpperCase()); }).join('   '));
      });
      ctx.reproducir(ctx.consigna());
    } else if (tipo === 'art-completar') {
      var ops = dato[1] === 'los' || dato[1] === 'las' ? ['los', 'las'] : ['el', 'la'];
      if (item.grupo === 'cur') ops = ['el', 'la', 'los'];
      ctx.titulos('El, la, los y las', '¿Qué palabra va adelante?', 'Mirá el dibujo, escuchá y elegí.', [{ decir: '¿Qué va adelante de esta palabra?' }, voz(dato[2])]);
      escena.innerHTML = '<div class="ts-grande">' + dato[0] + '</div><p class="ti-hueco th-art"><span>____</span> ' + T(dato[2]) + '</p>' + parlante(dato[2]) +
        '<div class="ts-opciones ti-letras">' + mezclar(ops).map(function (o) { return '<button type="button" data-r="' + o + '">' + T(o) + '</button>'; }).join('') + '</div>';
      oirTodos();
      cada('.ts-opciones [data-r]', function (b) {
        b.addEventListener('click', function () {
          if (b.getAttribute('data-r') !== dato[1]) { b.classList.add('otra'); b.disabled = true; mal(); return; }
          cada('.ts-opciones [data-r]', function (x) { x.disabled = true; });
          b.classList.add('bien'); escena.querySelector('.th-art span').textContent = T(dato[1]); ctx.aviso('¡Muy bien!', true);
          enPapel('Escribí las dos palabras juntas en tu hoja.', function (c) { solucion(c, T(dato[1] + ' ' + dato[2])); });
        });
      });
      ctx.reproducir(ctx.consigna());
    } else if (tipo === 'lee-responder') {
      var oracion = dato[0], n = 1;
      var pregunta = function () {
        var q = dato[n], correcta = q[1];
        ctx.titulos('Leo y respondo', q[0], 'Leé la oración y tocá la respuesta.', [{ decir: q[0] }]);
        escena.innerHTML = '<p class="ti-oracion"><span>' + T(oracion) + '</span></p>' + parlante(oracion).replace('🔊', '🔊 Ayuda') +
          '<div class="ts-opciones">' + mezclar(q.slice(1)).map(function (o) { return '<button type="button" data-r="' + o + '" aria-label="Respuesta"><span class="ts-dibujo">' + o + '</span></button>'; }).join('') + '</div>';
        oirTodos();
        cada('.ts-opciones [data-r]', function (b) {
          b.addEventListener('click', function () {
            if (b.getAttribute('data-r') !== correcta) { b.classList.add('otra'); b.disabled = true; mal('Leé la oración otra vez.'); return; }
            cada('.ts-opciones [data-r]', function (x) { x.disabled = true; });
            b.classList.add('bien');
            if (++n < dato.length) { ctx.aviso('¡Muy bien!', true); setTimeout(function () { if (document.body.contains(b)) pregunta(); }, 900); }
            else enPapel('Copiá la oración en tu hoja.', function (c) { solucion(c, T(oracion)); });
          });
        });
        ctx.reproducir(ctx.consigna());
      };
      pregunta();
    } else if (tipo === 'copia-dibujar') {
      ctx.titulos('Leo, copio y dibujo', 'Leé la oración', 'Copiala en tu hoja y hacé el dibujo.', [{ decir: 'Leé la oración. Copiala en tu hoja y después dibujá lo que dice.' }]);
      escena.innerHTML = '<p class="ti-oracion"><span>' + T(dato[0]) + '</span></p>' + parlante(dato[0]).replace('🔊', '🔊 Ayuda');
      oirTodos();
      enPapel('Copiá la oración y dibujala.', function (c) {
        var p = document.createElement('p'); p.textContent = 'Un dibujo posible:'; c.appendChild(p);
        var d = document.createElement('div'); d.className = 'ts-grande'; d.textContent = dato[1]; c.appendChild(d);
      });
      ctx.reproducir(ctx.consigna());
    } else if (tipo === 'dict-escribir') {
      var frases = [].concat(dato), todo = [];
      frases.forEach(function (f) { todo = todo.concat(dichas(f)); });
      ctx.titulos('Dictado', 'Escuchá y escribí', 'Podés escucharlo las veces que quieras.', [{ decir: 'Escuchá y escribí en tu hoja. Acordate de la mayúscula y el punto.' }].concat(todo));
      escena.innerHTML = '<div class="ts-grande">👂</div>' + frases.map(function (f, i) { return parlante(f).replace('🔊', '🔊 Oración ' + (i + 1)); }).join(' ');
      oirTodos();
      enPapel('Escribí lo que escuchaste.', function (c) { frases.forEach(function (f) { solucion(c, T(f)); }); });
      ctx.reproducir(ctx.consigna());
    }
  }

  // En cursiva solo entra lo que usa letras que ya tienen su lección de cursiva.
  var CURSIVAS = { '1': 'aeiou', '2': 'aeioumpsltnd' };
  function letrasDe(x) {
    if (x.tipo === 'ini-completar') return I().DIB[x.dato][(x.vez + 1) % I().DIB[x.dato].length][1];
    if (x.tipo === 'dib-escribir' || x.tipo === 'leo-unir') return x.dato.map(function (p) { return p[1]; }).join('');
    if (/^pal-/.test(x.tipo)) return x.dato[1];
    if (/^(sil-oir|sil-dictado|son-)/.test(x.tipo)) return String(x.dato);
    if (x.tipo === 'copia-dibujar') return x.dato[0];
    if (x.tipo === 'dict-escribir') return [].concat(x.dato).join('');
    if (x.tipo === 'art-completar') return x.dato[1] + x.dato[2];
    if (x.tipo === 'lee-responder') return x.dato[0];
    if (x.tipo === 'nube-armar') return x.dato === 'm' || x.dato === 's' ? 'mpsl' : 'x';
    if (/^(ini|ver|pinta)-/.test(x.tipo)) return String(x.grupo).replace(/-/g, '');
    return 'x';
  }
  // Las oraciones escritas todas en mayúscula, en cursiva llevan mayúscula solo al empezar y en los nombres.
  function comoOracion(d) {
    if (Array.isArray(d)) return d.map(comoOracion);
    if (typeof d !== 'string' || d.indexOf(' ') < 0 || d.replace(/\{[^|}]*\|/g, '') !== d.replace(/\{[^|}]*\|/g, '').toUpperCase()) return d;
    var t = d.toLowerCase().replace(/(^|[ {|])(ana)(?=[ .,}]|$)/g, function (x, antes) { return antes + 'Ana'; });
    return t.replace(/^([^a-zA-ZáéíóúñÁÉÍÓÚÑ]*(?:\{[^|]*\|)?)([a-záéíóúñ])/, function (x, antes, l) { return antes + l.toUpperCase(); });
  }
  function enCursiva(cosas, nivel) {
    var si = CURSIVAS[nivel];
    // Nivel 3: la lección donde se copia con cursiva todo el abecedario; entra todo.
    return cosas.filter(function (x) {
      if (nivel === '3') return true;
      return letrasDe(x).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z]/g, '').split('').every(function (c) { return si.indexOf(c) >= 0; });
    }).map(function (x) { x.id = 'cur.' + x.id; x.cursiva = true; if (/^(frase|jero|copia|dict)-/.test(x.tipo)) x.dato = comoOracion(x.dato); return x; });
  }

  var api = { abrir: abrir, ejercicio: ejercicio, enCursiva: enCursiva, CODIGO: CODIGO, COPIAS: COPIAS, DICTADOS: DICTADOS, LECTURAS: LECTURAS, ARTICULOS: ARTICULOS };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else window.WaveHojas = api;
})();
