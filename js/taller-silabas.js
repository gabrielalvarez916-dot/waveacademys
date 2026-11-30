// Taller de lectura: sílabas, palabras, sonidos, rimas y consonantes juntas.
// Todo se escucha en pantalla y se escribe en papel. Cada palabra aparece recién cuando se enseñaron todas sus letras.
(function () {
  'use strict';

  // Sílabas para escuchar y dictar. No se dictan las que suenan igual que otras (B/V, C/K/Q, S/Z, Y/LL) ni la H muda:
  // solo con el oído no se puede saber con qué letra van.
  var GRUPOS = {
    m: ['ma', 'me', 'mi', 'mo', 'mu'], p: ['pa', 'pe', 'pi', 'po', 'pu'], s: ['sa', 'se', 'si', 'so', 'su'], l: ['la', 'le', 'li', 'lo', 'lu'],
    t: ['ta', 'te', 'ti', 'to', 'tu'], n: ['na', 'ne', 'ni', 'no', 'nu'], d: ['da', 'de', 'di', 'do', 'du'], c: ['ca', 'co', 'cu'],
    f: ['fa', 'fe', 'fi', 'fo', 'fu'], b: ['ba', 'be', 'bi', 'bo', 'bu'], r: ['ra', 're', 'ri', 'ro', 'ru'], g: ['ga', 'go', 'gu'],
    j: ['ja', 'je', 'ji', 'jo', 'ju'], enie: ['ña', 'ñe', 'ñi', 'ño', 'ñu'],
    br: ['bra', 'bre', 'bri', 'bro', 'bru'], bl: ['bla', 'ble', 'bli', 'blo', 'blu'], pr: ['pra', 'pre', 'pri', 'pro', 'pru'], pl: ['pla', 'ple', 'pli', 'plo', 'plu'],
    tr: ['tra', 'tre', 'tri', 'tro', 'tru'], dr: ['dra', 'dre', 'dri', 'dro', 'dru'], cr: ['cra', 'cre', 'cri', 'cro', 'cru'], cl: ['cla', 'cle', 'cli', 'clo', 'clu'],
    gr: ['gra', 'gre', 'gri', 'gro', 'gru'], gl: ['gla', 'gle', 'gli', 'glo', 'glu'],
    fr: ['fra', 'fre', 'fri', 'fro', 'fru'], fl: ['fla', 'fle', 'fli', 'flo', 'flu']
  };

  // [dibujo, palabra en sílabas]. Sin dibujo ('') la palabra se usa solo para escuchar y escribir.
  var PASOS = {
    '1': [['🗺️', 'ma-pa'], ['👩', 'ma-má'], ['👨', 'pa-pá'], ['', 'pu-ma']],
    '2': [['🐸', 'sa-po'], ['🍲', 'so-pa'], ['🔍', 'lu-pa'], ['🐻', 'o-so'], ['', 'me-sa'], ['', 'pa-la']],
    '3': [['🦆', 'pa-to'], ['🏍️', 'mo-to'], ['🌙', 'lu-na'], ['🎲', 'da-do'], ['🍅', 'to-ma-te'], ['🍋', 'li-món'], ['🧳', 'ma-le-ta']],
    '4': [['🏠', 'ca-sa'], ['🛏️', 'ca-ma'], ['👄', 'bo-ca'], ['🍌', 'ba-na-na'], ['👢', 'bo-ta'], ['🦭', 'fo-ca'], ['👕', 'ca-mi-sa']],
    '5': [['🌹', 'ro-sa'], ['🐱', 'ga-to'], ['🍐', 'pe-ra'], ['🧃', 'ju-go'], ['🦜', 'lo-ro'], ['🦒', 'ji-ra-fa']],
    '6': [['🐮', 'va-ca'], ['👧', 'ni-ña'], ['🍍', 'pi-ña'], ['🔑', 'lla-ve'], ['🐔', 'po-llo'], ['🕷️', 'a-ra-ña'], ['🐴', 'ca-ba-llo']],
    '7': [['🪀', 'yo-yo'], ['👞', 'za-pa-to'], ['🧀', 'que-so'], ['🐨', 'ko-a-la'], ['🥝', 'ki-wi'], ['🍦', 'he-la-do']],
    br: [['🐍', 'co-bra'], ['📕', 'li-bro'], ['💪', 'bra-zo']], bl: [['👚', 'blu-sa'], ['', 'ta-bla'], ['', 'ca-ble']],
    pr: [['🏆', 'pre-mio'], ['', 'pri-mo']], pl: [['🍽️', 'pla-to'], ['🪶', 'plu-ma']],
    tr: [['🚆', 'tren'], ['3️⃣', 'tres'], ['🚜', 'trac-tor']], dr: [['🐉', 'dra-gón'], ['🪨', 'pie-dra']],
    cr: [['', 'cre-ma'], ['✝️', 'cruz']], cl: [['🔑', 'cla-ve'], ['', 'cla-se']], gr: [['🐯', 'ti-gre'], ['', 'gri-to']], gl: [['🎈', 'glo-bo'], ['', 're-gla']],
    fr: [['🍓', 'fru-ti-lla'], ['🍳', 'fri-to'], ['🧊', 'frí-o']], fl: [['🌼', 'flor'], ['🍮', 'flan'], ['🪈', 'flau-ta'], ['🏹', 'fle-cha']],
    // Segundo grado: reglas de escritura.
    mp: [['🏕️', 'cam-po'], ['💡', 'lám-pa-ra'], ['🎺', 'trom-pe-ta'], ['🥟', 'em-pa-na-da'], ['', 'lim-pio']],
    mb: [['🥁', 'tam-bor'], ['🎩', 'som-bre-ro'], ['👨‍🚒', 'bom-be-ro'], ['🔔', 'tim-bre'], ['🍬', 'bom-bón']],
    rsuave: [['🍐', 'pe-ra'], ['🦜', 'lo-ro'], ['🐂', 'to-ro'], ['🙂', 'ca-ra'], ['🦋', 'ma-ri-po-sa']],
    rini: [['🐸', 'ra-na'], ['🌹', 'ro-sa'], ['🐭', 'ra-tón'], ['🛞', 'rue-da'], ['🛶', 're-mo']],
    rr: [['🐶', 'pe-rro'], ['🏺', 'ja-rra'], ['🌍', 'tie-rra'], ['🧢', 'go-rra'], ['🗼', 'to-rre']],
    que: [['🧀', 'que-so'], ['📦', 'pa-que-te'], ['🦟', 'mos-qui-to'], ['🏞️', 'par-que'], ['🎾', 'ra-que-ta'], ['⚙️', 'má-qui-na']],
    gue: [['🎸', 'gui-ta-rra'], ['🧸', 'ju-gue-te'], ['🦅', 'á-gui-la'], ['🍲', 'gui-so'], ['', 'man-gue-ra']],
    guedie: [['🐧', 'pin-güi-no'], ['👅', 'len-güe-ta'], ['', 'ci-güe-ña'], ['☂️', 'pa-ra-güe-ro']]
  };

  // Palabras con dibujo para los juegos de sonido final e intruso (solo se escuchan y se miran).
  var DIBUJOS = {
    a: [['🏠', 'casa'], ['🌙', 'luna'], ['🕷️', 'araña']], e: [['🍅', 'tomate'], ['🚆', 'tren']], i: [['🥝', 'kiwi']],
    o: [['🦆', 'pato'], ['🐱', 'gato'], ['🎲', 'dado']], u: [['', 'tutú']]
  };
  var FINALES = [['🏠', 'casa', 'a'], ['🌙', 'luna', 'a'], ['🌹', 'rosa', 'a'], ['🦆', 'pato', 'o'], ['🐱', 'gato', 'o'], ['🎲', 'dado', 'o'],
    ['🍅', 'tomate', 'e'], ['🔑', 'llave', 'e'], ['🐘', 'elefante', 'e'], ['🥝', 'kiwi', 'i']];
  var INTRUSO = {
    a: [['🌳', 'árbol'], ['✈️', 'avión'], ['🕷️', 'araña']], e: [['🐘', 'elefante'], ['⭐', 'estrella']], o: [['🐻', 'oso'], ['👁️', 'ojo']], u: [['🍇', 'uva'], ['💅', 'uña']],
    m: [['🍎', 'manzana'], ['✋', 'mano']], p: [['🦆', 'pato'], ['⚽', 'pelota']], s: [['☀️', 'sol'], ['🐸', 'sapo']], l: [['🌙', 'luna'], ['🦁', 'león']]
  };
  // Pares que riman: [clave de la rima, [dibujo, palabra], [dibujo, palabra]]
  var RIMAS = [
    ['ato', ['🐱', 'gato'], ['🦆', 'pato']], ['ana', ['🐸', 'rana'], ['🍌', 'banana']], ['oca', ['🦭', 'foca'], ['👄', 'boca']],
    ['on', ['🐭', 'ratón'], ['🍋', 'limón']], ['ota', ['👢', 'bota'], ['💧', 'gota']]
  ];

  // [dibujo, una sola, varias]
  var PLURALES = [['🌼', 'flor', 'flo-res'], ['🌳', 'ár-bol', 'ár-bo-les'], ['🦆', 'pa-to', 'pa-tos'], ['🏠', 'ca-sa', 'ca-sas'],
    ['⌚', 're-loj', 're-lo-jes'], ['📄', 'pa-pel', 'pa-pe-les'], ['🚆', 'tren', 'tre-nes'], ['🛏️', 'ca-ma', 'ca-mas']];
  // Qué se elige para completar la palabra en cada regla.
  var REGLAS = { mp: ['mp', 'mb'], mb: ['mp', 'mb'], rsuave: ['r', 'rr'], rini: ['r', 'rr'], rr: ['r', 'rr'],
    que: ['que', 'qui'], gue: ['gue', 'gui'], guedie: ['güe', 'güi'] };
  function correctaDe(grupo, palabra) {
    if (grupo === 'mp' || grupo === 'mb') return grupo;
    if (grupo === 'rr') return 'rr';
    if (grupo === 'rsuave' || grupo === 'rini') return 'r';
    return REGLAS[grupo].filter(function (x) { return palabra.indexOf(x) >= 0; })[0];
  }

  // Sonido de una palabra: el audio grabado si existe; si no, la voz del navegador.
  function sonidoPalabra(p) { var t = p.replace(/-/g, ''); return { audio: 'pal-' + archivo(t), texto: t }; }

  var TIPOS = {
    sil: ['oir', 'dictado', 'hoja', 'palabra'], pal: ['ventana', 'palmas', 'mezcla'], fin: ['final'], intr: ['intruso'], rima: ['rima'],
    orto: ['completa', 'suena', 'plural']
  };

  function archivo(texto) {
    return texto.replace(/-/g, '').replace(/ñ/g, 'enie').replace(/á/g, 'a1').replace(/é/g, 'e1').replace(/í/g, 'i1').replace(/ó/g, 'o1').replace(/ú/g, 'u1');
  }
  function entera(p) { return p.replace(/-/g, ''); }
  // Una fila de la base ("sil.m.oir", "pal.3.ventana", "fin.a.final"…) se abre en sus ejercicios.
  function abrir(codigo) {
    var m = /^(sil|pal|fin|intr|rima|orto)\.([a-z0-9]+)\.([a-z]+)$/.exec(codigo);
    if (!m || TIPOS[m[1]].indexOf(m[3]) < 0) return [];
    var clase = m[1], grupo = m[2], tipo = clase + '-' + m[3], cosas = [];
    if (clase === 'sil') {
      if (!GRUPOS[grupo]) return [];
      // La hoja y el dibujo son uno por grupo; escuchar y dictar, uno por sílaba.
      cosas = (m[3] === 'hoja' || m[3] === 'palabra') ? [grupo] : GRUPOS[grupo];
      if (m[3] === 'palabra' && !palabrasCon(grupo).length) return [];
    } else if (clase === 'pal') {
      cosas = (PASOS[grupo] || []).filter(function (p) {
        if (m[3] === 'palmas') return true;
        return p[1].indexOf('-') > 0;
      });
    } else if (clase === 'orto') {
      if (m[3] === 'plural') cosas = PLURALES;
      else if (m[3] === 'suena') cosas = /^r/.test(grupo) ? PASOS.rsuave.concat(PASOS.rini, PASOS.rr) : [];
      else cosas = REGLAS[grupo] ? PASOS[grupo] : [];
    } else if (clase === 'fin') {
      cosas = FINALES.filter(function (f) { return f[2] === grupo; });
    } else if (clase === 'intr') {
      cosas = INTRUSO[grupo] ? [grupo] : [];
    } else cosas = RIMAS;
    return cosas.map(function (c, i) {
      return { id: codigo + '.' + i, letra: clase + grupo, tipo: tipo, dato: c, grupo: grupo };
    });
  }

  // Palabras con dibujo que tienen alguna sílaba del grupo y usan solo letras ya enseñadas a esa altura.
  var PASO_DE_GRUPO = { m: 1, p: 1, s: 2, l: 2, t: 3, n: 3, d: 3, c: 4, f: 4, b: 4, r: 5, g: 5, j: 5, enie: 6 };
  function palabrasCon(grupo) {
    var tope = PASO_DE_GRUPO[grupo], listas = [];
    if (tope) { for (var i = 1; i <= tope; i++) listas = listas.concat(PASOS[String(i)]); }
    else listas = PASOS[grupo] || [];
    return listas.filter(function (p) { return p[0] && p[1].split('-').some(function (s) { return GRUPOS[grupo].indexOf(s) >= 0; }); });
  }

  function todasLasPalabras() {
    var l = [];
    Object.keys(PASOS).forEach(function (k) { PASOS[k].forEach(function (p) { l.push(p); }); });
    return l;
  }

  // ctx: herramientas de la sesión (titulos, escena, opciones, listo, aviso, decir, mezclar, audio, alSalir, demostrar, LETRAS).
  function ejercicio(item, ctx) {
    var escena = ctx.escena, mezclar = ctx.mezclar, tipo = item.tipo, dato = item.dato;
    function paso(texto) { return { audio: (texto.indexOf('-') >= 0 || texto.length > 3 ? 'pal-' : 'sil-') + archivo(texto), texto: entera(texto) }; }
    function sonar(texto) { ctx.reproducir([paso(texto)]); }
    // Consigna hablada seguida de lo que haya que escuchar.
    function titulos(rotulo, titulo, ayuda, pasos) { ctx.titulos(rotulo, titulo, ayuda, pasos); }
    function arrancar() { ctx.reproducir(ctx.consigna()); }
    function botonOir(texto, rotulo) { return '<button type="button" class="ts-boton ts-oir" data-t="' + texto + '">' + (rotulo || '🔊 Escuchar') + '</button>'; }
    function activarOir() {
      Array.prototype.forEach.call(escena.querySelectorAll('.ts-oir'), function (b) { b.addEventListener('click', function () { sonar(b.getAttribute('data-t')); }); });
    }
    function tarjetas(lista) {
      return lista.map(function (p) {
        return '<button type="button" data-r="' + p[1] + '">' + (p[0] ? '<span class="ts-dibujo">' + p[0] + '</span>' : '') + '<span class="ts-palabra">' + entera(p[1]) + '</span></button>';
      }).join('');
    }
    // Paso de escritura: primero escribe en su hoja y recién después se destapa para comparar.
    function escribirYComparar(consigna, respuesta, despues) {
      var caja = document.createElement('div');
      caja.className = 'ts-papel';
      caja.innerHTML = '<p>✏️ ' + consigna + '</p><button type="button" class="ts-boton fuerte">Ya lo escribí, quiero comparar</button>';
      escena.appendChild(caja);
      caja.querySelector('button').addEventListener('click', function () {
        this.remove();
        var r = document.createElement('p'); r.className = 'ts-solucion'; r.textContent = respuesta.toUpperCase(); caja.appendChild(r);
        if (despues) despues();
        ctx.listo('Compará con tu hoja.');
      });
    }
    // Elegir una tarjeta y, al acertar, escribir en papel.
    function elegirYEscribir(html, correcta, consigna, respuesta) {
      var caja = escena.querySelector('.ts-opciones');
      caja.innerHTML = html;
      Array.prototype.forEach.call(caja.querySelectorAll('[data-r]'), function (b) {
        b.addEventListener('click', function () {
          if (b.getAttribute('data-r') !== correcta) { b.classList.add('otra'); b.disabled = true; ctx.aviso('Probá otra vez.', false); return; }
          b.classList.add('bien');
          Array.prototype.forEach.call(caja.querySelectorAll('[data-r]'), function (x) { x.disabled = true; });
          ctx.aviso('¡Muy bien!', true);
          escribirYComparar(consigna, respuesta);
        });
      });
    }

    if (tipo === 'sil-oir') {
      titulos('Escuchar la sílaba', '¿Qué sílaba escuchaste?', 'Tocá el parlante y elegí.', [{ decir: '¿Qué sílaba escuchaste?' }, paso(dato)]);
      var vocal = dato.slice(-1), base = GRUPOS[item.grupo];
      // Una opción cambia la vocal y otra cambia la consonante (con las ya aprendidas).
      var otraVocal = mezclar(base.filter(function (s) { return s !== dato; }))[0];
      var otraCons = mezclar(ctx.silabas.filter(function (s) { return s !== dato && s !== otraVocal && s.slice(-1) === vocal; }))[0] ||
        mezclar(base.filter(function (s) { return s !== dato && s !== otraVocal; }))[0];
      escena.innerHTML = '<div class="ts-grande">👂</div>' + botonOir(dato, '🔊 Escuchar otra vez') + '<div class="ts-opciones"></div>';
      ctx.opciones(mezclar([dato, otraVocal, otraCons]).map(function (s) { return '<button type="button" data-r="' + s + '">' + s.toUpperCase() + '</button>'; }).join(''), dato);
      activarOir(); arrancar();
    } else if (tipo === 'sil-dictado') {
      titulos('Dictado de sílabas', 'Escuchá y escribí', 'Escribí en tu hoja la sílaba que escuches.', [{ decir: 'Escribí en tu hoja lo que escuches.' }, paso(dato)]);
      escena.innerHTML = '<div class="ts-grande">✏️</div>' + botonOir(dato, '🔊 Escuchar otra vez');
      escribirYComparar('Escribila en tu hoja.', dato);
      activarOir(); arrancar();
    } else if (tipo === 'sil-hoja') {
      var g = item.grupo, pdf = '/practicas/lectura/fichas/silabas-' + g + '.pdf';
      titulos('Escribir sílabas en papel', 'Así se escriben las sílabas con ' + (g === 'enie' ? 'Ñ' : g.toUpperCase()), 'Tocá una sílaba, mirá cómo se hace y escribila. Hoy repasá solo 5; las otras, otro día.',
        [{ decir: 'Tocá una sílaba, escuchala, mirá cómo se hace y escribila en tu hoja. Hoy repasá solo cinco. Las otras podés hacerlas otro día.' }, { decir: 'Es importante que descargues la hoja. Tocá el botón verde grande.' }]);
      escena.innerHTML = '<div class="ts-fila">' + GRUPOS[g].map(function (s) { return '<button type="button" class="ts-boton ts-silaba" data-s="' + s + '">🔊 ' + s.toUpperCase() + '</button>'; }).join('') + '</div>' +
        '<div class="ts-trazos"></div><a class="ts-descargar" href="' + pdf + '" download="silabas-' + g + '.pdf"><span>⬇</span> DESCARGAR LA HOJA</a><div class="ts-fila">' +
        '<a class="ts-boton" href="' + pdf + '" target="_blank" rel="noopener">🖨️ Imprimir</a></div>' +
        '<button type="button" class="ts-boton fuerte ts-hecho">✏️ Ya hice mi hoja</button>';
      var paradas = [], caja = escena.querySelector('.ts-trazos');
      var frenar = function () { paradas.forEach(function (p) { p(); }); paradas = []; };
      ctx.alSalir(frenar);
      // Cada letra de la sílaba se dibuja en bucle.
      var mostrar = function (s) {
        frenar(); caja.innerHTML = '';
        s.split('').forEach(function (ch) {
          var d = document.createElement('div'); d.className = 'ts-demo'; caja.appendChild(d);
          paradas.push(ctx.demostrar(d, ctx.LETRAS.mayuscula[ch === 'ñ' ? 'enie' : ch], true));
        });
      };
      Array.prototype.forEach.call(escena.querySelectorAll('.ts-silaba'), function (b) {
        b.addEventListener('click', function () { var s = b.getAttribute('data-s'); mostrar(s); sonar(s); });
      });
      escena.querySelector('.ts-hecho').addEventListener('click', function () { this.disabled = true; ctx.listo('¡Muy bien!'); });
      mostrar(GRUPOS[g][0]); arrancar();
    } else if (tipo === 'sil-palabra') {
      var sirven = palabrasCon(item.grupo), buena = mezclar(sirven)[0];
      var sil = buena[1].split('-').filter(function (s) { return GRUPOS[item.grupo].indexOf(s) >= 0; })[0];
      var malas = mezclar(todasLasPalabras().filter(function (p) {
        return p[0] && p[0] !== buena[0] && p[1].split('-').indexOf(sil) < 0 && (ctx.palabras.indexOf(p[1]) >= 0);
      })).slice(0, 2);
      if (malas.length < 2) malas = mezclar(PASOS['1'].concat(PASOS['2']).filter(function (p) { return p[0] && p[1].split('-').indexOf(sil) < 0 && p[1] !== buena[1]; })).slice(0, 2);
      titulos('Palabras con sílabas', '¿Cuál tiene ' + sil.toUpperCase() + '?', 'Escuchá la sílaba, escuchá cada dibujo y tocá uno.', [{ decir: '¿Cuál tiene este sonido?' }, paso(sil)]);
      escena.innerHTML = botonOir(sil, '🔊 ' + sil.toUpperCase()) + '<div class="ts-opciones"></div>';
      elegirYEscribir(tarjetas(mezclar([buena].concat(malas))), buena[1], 'Escribí la palabra en tu hoja.', entera(buena[1]));
      activarOir(); ctx.escuchables(sonidoPalabra);
    } else if (tipo === 'orto-completa') {
      var entero = entera(dato[1]), buenaR = correctaDe(item.grupo, entero);
      var hueco = entero.replace(buenaR, '___');
      titulos('Completar la palabra', '¿Qué va en el hueco?', 'Escuchá la palabra y elegí. Después escribila entera en tu hoja.', [{ decir: 'Escuchá la palabra y elegí qué va en el hueco.' }, paso(dato[1])]);
      escena.innerHTML = (dato[0] ? '<div class="ts-grande">' + dato[0] + '</div>' : '') + botonOir(dato[1], '🔊 Escuchar la palabra') +
        '<p class="ts-hueco">' + hueco.toUpperCase() + '</p><div class="ts-opciones"></div>';
      elegirYEscribir(mezclar(REGLAS[item.grupo]).map(function (x) { return '<button type="button" data-r="' + x + '">' + x.toUpperCase() + '</button>'; }).join(''),
        buenaR, 'Escribí la palabra entera en tu hoja.', entero);
      var NOMBRES = { mp: 'eme, pe', mb: 'eme, be', r: 'una erre', rr: 'dos erres', que: 'cu, u, e', qui: 'cu, u, i', gue: 'ge, u, e', gui: 'ge, u, i', 'güe': 'ge, u con puntitos, e', 'güi': 'ge, u con puntitos, i' };
      activarOir(); ctx.escuchables(function (x) { return { decir: NOMBRES[x] }; });
    } else if (tipo === 'orto-suena') {
      var palabra = entera(dato[1]), esFuerte = /^r|rr/.test(palabra);
      titulos('La erre suave y la fuerte', '¿La erre suena suave o fuerte?', 'Suave como en PERA. Fuerte como en PERRO.',
        [{ decir: 'Suave, como en' }, paso('pe-ra'), { decir: 'Fuerte, como en' }, paso('pe-rro'), { decir: '¿Cómo suena la erre en esta palabra?' }, paso(dato[1])]);
      escena.innerHTML = (dato[0] ? '<div class="ts-grande">' + dato[0] + '</div>' : '') + botonOir(dato[1], '🔊 Escuchar la palabra') + '<div class="ts-opciones"></div>';
      elegirYEscribir('<button type="button" data-r="suave"><span class="ts-dibujo">🪶</span><span class="ts-palabra">Suave</span></button>' +
        '<button type="button" data-r="fuerte"><span class="ts-dibujo">🥁</span><span class="ts-palabra">Fuerte</span></button>',
        esFuerte ? 'fuerte' : 'suave', 'Escribí la palabra en tu hoja.', palabra);
      activarOir(); ctx.escuchables(function (x) { return { decir: x }; });
    } else if (tipo === 'orto-plural') {
      titulos('Uno y varios', '¿Cómo se dice cuando son varios?', 'Escuchá la palabra. Escribí en tu hoja cómo es cuando son varios.',
        [{ decir: 'Escuchá. Esto es una sola cosa.' }, paso(dato[1]), { decir: 'Escribí en tu hoja cómo se dice cuando son varios.' }]);
      escena.innerHTML = '<div class="ts-grande">' + dato[0] + '</div>' + botonOir(dato[1], '🔊 Escuchar');
      escribirYComparar('Escribilo para cuando son varios.', entera(dato[2]), function () { ctx.reproducir([paso(dato[2])]); });
      activarOir(); arrancar();
    } else if (tipo === 'pal-ventana') {
      var partes = dato[1].split('-');
      titulos('La ventanita', 'Escuchá, escribí y descubrí', 'Escribí la palabra en tu hoja. Después se destapa para que compares.', [{ decir: 'Escuchá la palabra y escribila en tu hoja. Después se destapa para que compares.' }, paso(dato[1])]);
      escena.innerHTML = botonOir(dato[1], '🔊 Escuchar la palabra') + '<div class="ts-ventanita">' +
        partes.map(function () { return '<span class="tapada">?</span>'; }).join('') + '</div>';
      escribirYComparar('Escribila en tu hoja.', entera(dato[1]), function () {
        var huecos = escena.querySelectorAll('.ts-ventanita span');
        // Cada ventanita se abre cuando le toca sonar a su sílaba; al final suena la palabra entera.
        ctx.reproducir(partes.map(function (s, i) {
          var p = paso(s); p.antes = function () { huecos[i].textContent = s.toUpperCase(); huecos[i].className = ''; }; return p;
        }).concat([paso(dato[1])]));
        var fin = escena.querySelector('.ts-solucion'); if (fin) fin.remove();
      });
      activarOir(); arrancar();
    } else if (tipo === 'pal-palmas') {
      // Primero se muestra cómo se hace con otra palabra; después el chico lo hace solo.
      var otras = PASOS[item.grupo].filter(function (p) { return p[1] !== dato[1] && p[1].indexOf('-') > 0; });
      if (!otras.length) otras = PASOS['1'].filter(function (p) { return p[1] !== dato[1]; });
      var ejemplo = mezclar(otras)[0];
      var manito = function (fila) { var m = document.createElement('span'); m.textContent = '👏'; fila.appendChild(m); return m; };
      // La palabra en partes: en cada una se ejecuta "marcar" justo cuando suena.
      var separada = function (palabra, marcar) {
        return palabra.split('-').map(function (s, k) { var p = paso(s); p.antes = function () { marcar(k, s); }; return p; });
      };
      var mirar = function () {
        titulos('Separar con aplausos · Mirá cómo se hace', 'Un aplauso por cada parte', 'Escuchá la palabra y mirá las manitos. Después decila y aplaudí.', [{ decir: 'Mirá y escuchá cómo se aplaude.' }]);
        escena.innerHTML = (ejemplo[0] ? '<div class="ts-grande">' + ejemplo[0] + '</div>' : '') + '<div class="ts-manos ts-modelo" aria-live="polite"></div>' +
          '<div class="ts-fila"><button type="button" class="ts-boton ts-ver">🔁 Ver el ejemplo otra vez</button><button type="button" class="ts-boton fuerte ts-yo">👉 Ahora yo</button></div>';
        var fila = escena.querySelector('.ts-modelo');
        var verEjemplo = function () {
          fila.textContent = '';
          var entero = paso(ejemplo[1]); entero.antes = function () { fila.textContent = ''; };
          ctx.reproducir(ctx.consigna().concat([entero], separada(ejemplo[1], function () { manito(fila); }),
            [{ decir: 'Ahora decila vos y aplaudí. Cuando termines, tocá la mano que señala.' }]));
        };
        escena.querySelector('.ts-ver').addEventListener('click', verEjemplo);
        escena.querySelector('.ts-yo').addEventListener('click', yo);
        verEjemplo();
      };
      var yo = function () {
        var partes = dato[1].split('-');
        titulos('Separar con aplausos · Ahora vos', 'Aplaudí esta palabra', 'Decila y aplaudí. Tocá la manito grande una vez por cada parte. Después tocá Listo.',
          [{ decir: 'Escuchá otra palabra. Decila y aplaudí. Tocá la manito grande una vez por cada parte. Después tocá el botón con la tilde.' }, paso(dato[1])]);
        escena.innerHTML = (dato[0] ? '<div class="ts-grande">' + dato[0] + '</div>' : '') + botonOir(dato[1], '🔊 Escuchar la palabra') +
          '<button type="button" class="ts-palmada" aria-label="Un aplauso">👏</button><div class="ts-manos ts-mias" aria-live="polite"></div><div class="ts-manos ts-compara" hidden></div>' +
          '<div class="ts-fila"><button type="button" class="ts-boton ts-borrar">↺ Borrar</button><button type="button" class="ts-boton fuerte ts-comprobar">✔ Listo</button></div>';
        var mias = escena.querySelector('.ts-mias'), compara = escena.querySelector('.ts-compara'), palmada = escena.querySelector('.ts-palmada');
        var borrar = escena.querySelector('.ts-borrar'), comprobar = escena.querySelector('.ts-comprobar'), resuelto = false, repetir = false;
        var limpiarManos = function () { mias.textContent = ''; compara.textContent = ''; compara.hidden = true; repetir = false; ctx.aviso(''); };
        palmada.addEventListener('click', function () {
          if (resuelto) return;
          if (repetir) limpiarManos();
          if (mias.children.length < 6) manito(mias);
        });
        borrar.addEventListener('click', function () { if (!resuelto) limpiarManos(); });
        comprobar.addEventListener('click', function () {
          if (resuelto) return;
          var cuantas = mias.children.length;
          if (!cuantas) { ctx.reproducir([{ decir: 'Primero tocá la manito grande una vez por cada parte.' }]); return; }
          compara.textContent = ''; compara.hidden = false;
          var final = { antes: function () {
            if (cuantas === partes.length) {
              resuelto = true; palmada.disabled = borrar.disabled = comprobar.disabled = true;
              ctx.listo('¡Muy bien! Son iguales.');
            } else { repetir = true; ctx.aviso('No son iguales. Probá otra vez.', false); }
          }, decir: cuantas === partes.length ? '¡Muy bien!' : 'No son iguales. Probá otra vez.' };
          ctx.reproducir(separada(dato[1], function () { manito(compara); }).concat([final]));
        });
        activarOir(); arrancar();
      };
      mirar();
    } else if (tipo === 'pal-mezcla') {
      var orden = dato[1].split('-'), mezcladas = mezclar(orden);
      for (var k = 0; k < 8 && mezcladas.join('-') === dato[1]; k++) mezcladas = mezclar(orden);
      if (mezcladas.join('-') === dato[1]) mezcladas.reverse();
      titulos('Sílabas mezcladas', 'Ordená y escribí', 'Escuchá la palabra. Las sílabas están desordenadas: escribilas en orden en tu hoja.', [{ decir: 'Las partes están desordenadas. Escuchá la palabra y escribilas en orden en tu hoja.' }, paso(dato[1])]);
      escena.innerHTML = (dato[0] ? '<div class="ts-grande">' + dato[0] + '</div>' : '') + botonOir(dato[1], '🔊 Escuchar la palabra') +
        '<div class="ts-ventanita">' + mezcladas.map(function (s) { return '<button type="button" class="ts-ficha ts-oir" data-t="' + s + '">' + s.toUpperCase() + ' 🔊</button>'; }).join('') + '</div>';
      escribirYComparar('Escribí la palabra en tu hoja.', entera(dato[1]));
      activarOir(); arrancar();
    } else if (tipo === 'fin-final') {
      var distintas = mezclar(FINALES.filter(function (f) { return f[2] !== dato[2]; })), usadas = {}, dos = [];
      distintas.forEach(function (f) { if (dos.length < 2 && !usadas[f[2]]) { usadas[f[2]] = true; dos.push(f); } });
      titulos('Sonido del final', '¿Cuál termina con ' + dato[2].toUpperCase() + '?', 'Escuchá cómo termina cada dibujo.', [{ decir: '¿Cuál termina con este sonido?' }, { audio: dato[2], texto: dato[2] }]);
      escena.innerHTML = '<div class="ts-opciones"></div>';
      elegirYEscribir(tarjetas(mezclar([dato].concat(dos))), dato[1], 'Escribí en tu hoja la letra con la que termina.', dato[2]);
      ctx.escuchables(sonidoPalabra);
    } else if (tipo === 'intr-intruso') {
      var propia = item.grupo, par = mezclar(INTRUSO[propia]).slice(0, 2);
      var ajena = mezclar(ctx.iniciales.filter(function (x) { return x !== propia && INTRUSO[x]; }))[0] || (propia === 'o' ? 'u' : 'o');
      var distinta = mezclar(INTRUSO[ajena])[0];
      titulos('El intruso', '¿Cuál empieza distinto?', 'Dos empiezan con el mismo sonido. Tocá el que no.');
      escena.innerHTML = '<div class="ts-opciones"></div>';
      var todas = mezclar(par.concat([distinta]));
      elegirYEscribir(tarjetas(todas), distinta[1], 'Escribí en tu hoja la letra con la que empieza el intruso.', ajena);
      ctx.escuchables(sonidoPalabra);
    } else if (tipo === 'rima-rima') {
      var base1 = dato[1], pareja = dato[2];
      var otras = mezclar(RIMAS.filter(function (r) { return r[0] !== dato[0]; })).slice(0, 2).map(function (r) { return r[1]; });
      titulos('Rimas', '¿Cuál rima con ' + base1[1].toUpperCase() + '?', 'Riman las palabras que terminan sonando igual.', [{ decir: '¿Cuál rima con esta palabra?' }, sonidoPalabra(base1[1])]);
      escena.innerHTML = '<div class="ts-grande">' + base1[0] + '</div>' + botonOir(base1[1], '🔊 Escuchar') + '<div class="ts-opciones"></div>';
      elegirYEscribir(tarjetas(mezclar([pareja].concat(otras))), pareja[1], 'Escribí en tu hoja las dos palabras que riman.', base1[1] + ' – ' + pareja[1]);
      activarOir(); ctx.escuchables(sonidoPalabra);
    }
  }

  var api = { sonidoPalabra: sonidoPalabra, abrir: abrir, ejercicio: ejercicio, palabrasCon: palabrasCon, GRUPOS: GRUPOS, PASOS: PASOS, RIMAS: RIMAS, PLURALES: PLURALES, REGLAS: REGLAS, correctaDe: correctaDe, FINALES: FINALES, INTRUSO: INTRUSO, archivo: archivo };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else window.WaveSilabas = api;
})();
