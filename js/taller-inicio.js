// Taller de lectura: sonido inicial, escribir mirando dibujos, oraciones con dibujos y caza de letras.
// Cada ejercicio existe para distintas letras y se abre recién en la lección donde esa letra se enseña.
(function () {
  'use strict';
  function S() { return typeof window !== 'undefined' && window.WaveSilabas ? window.WaveSilabas : require('./taller-silabas.js'); }

  // Dibujos según con qué empiezan. La H (muda), la Ñ, la X y la W no entran en los juegos de sonido.
  function lista(t) { return t.split(' ').map(function (x) { var p = x.split(':'); return [p[0], p[1]]; }); }
  var DIB = {
    a: lista('🕷️:araña ✈️:avión 🌳:árbol 💍:anillo 🐝:abeja'),
    e: lista('🐘:elefante ⭐:estrella 🪜:escalera 🥟:empanada 🔌:enchufe'),
    i: lista('🧲:imán 🏝️:isla 🦎:iguana'),
    o: lista('🐻:oso 👁️:ojo 🐑:oveja 8️⃣:ocho 🌊:ola'),
    u: lista('🍇:uvas 💅:uña 1️⃣:uno 🦄:unicornio'),
    m: lista('🍎:manzana ✋:mano 🐒:mono 🦋:mariposa 🍈:melón'),
    p: lista('🦆:pato ⚽:pelota 🍞:pan 🐶:perro 🐟:pez'),
    s: lista('☀️:sol 🐍:serpiente 🪑:silla 🍉:sandía'),
    l: lista('🌙:luna 🦁:león 🍋:limón 🔍:lupa 🦜:loro'),
    t: lista('🍅:tomate ☕:taza 🐢:tortuga 🐯:tigre 🚆:tren'),
    n: lista('☁️:nube 👃:nariz 🍊:naranja 🪺:nido'),
    d: lista('🎲:dado 🦷:diente 🐬:delfín 👆:dedo 🍩:dona'),
    c: lista('🏠:casa 🛏️:cama 🐰:conejo 🐌:caracol 🥥:coco'),
    f: lista('🌸:flor 🔥:fuego 🦭:foca 🍓:frutilla 🦩:flamenco'),
    b: lista('👄:boca 🍌:banana 🐳:ballena 🚲:bicicleta 👢:bota'),
    r: lista('🌹:rosa 🐭:ratón 🐸:rana ⌚:reloj 🤖:robot'),
    g: lista('🐱:gato 🎈:globo 🦍:gorila 🧤:guante'),
    j: lista('🦒:jirafa 🧃:jugo 🧼:jabón 🏺:jarra'),
    v: lista('🐮:vaca 🕯️:vela 🌋:volcán 🎻:violín'),
    ll: lista('🔑:llave 🌧️:lluvia 🦙:llama'),
    y: lista('🪀:yoyo ⛵:yate'),
    z: lista('👞:zapato 🥕:zanahoria 🦊:zorro'),
    q: lista('🧀:queso'),
    k: lista('🐨:koala 🥝:kiwi')
  };
  // Para "el camino de los animales": letras con dos animales o más.
  var ANIMALES = {
    a: lista('🐝:abeja 🕷️:araña'), e: lista('🐘:elefante 🦂:escorpión'), o: lista('🐑:oveja 🐻:oso'),
    m: lista('🐒:mono 🦋:mariposa'), p: lista('🦆:pato 🐶:perro 🐟:pez 🐧:pingüino'), l: lista('🦁:león 🦜:loro 🐺:lobo'),
    t: lista('🐢:tortuga 🐯:tigre 🐂:toro'), d: lista('🐬:delfín 🦕:dinosaurio'), c: lista('🐰:conejo 🐌:caracol 🐊:cocodrilo'),
    f: lista('🦭:foca 🦩:flamenco'), b: lista('🐳:ballena 🦉:búho 🫏:burro'), r: lista('🐭:ratón 🐸:rana'), g: lista('🐱:gato 🦍:gorila')
  };
  // Mismo número = suenan igual: nunca van juntas como opciones.
  var IGUAL = { b: 'b', v: 'b', c: 'k', k: 'k', q: 'k', s: 's', z: 's', y: 'y', ll: 'y' };
  function sonidoDe(l) { return IGUAL[l] || l; }
  var AUDIO = { a: 'a', e: 'e', i: 'i', o: 'o', u: 'u', b: 'b', v: 'b', c: 'k', k: 'k', q: 'k', s: 's', z: 's', y: 'y', ll: 'y' };
  function audioLetra(l) { return { audio: AUDIO[l] || l, texto: l }; }
  var ORDEN = 'a e i o u m p s l t n d c f b r g j v ll y z q k'.split(' ');
  // Letras con las que se puede comparar: las enseñadas hasta ese momento (al menos las vocales) y que suenen distinto.
  function distintas(l) {
    var tope = Math.max(ORDEN.indexOf(l), 4);
    return ORDEN.slice(0, tope + 1).filter(function (x) { return sonidoDe(x) !== sonidoDe(l); });
  }

  var ORACIONES = {
    f1: ['EL {🐸|SAPO} TOMA {🍲|SOPA}.', 'EL {🦆|PATO} COME {🍞|PAN}.', 'ANA COME UN {🍅|TOMATE}.', 'LA {🦭|FOCA} TIENE UNA {⚽|PELOTA}.',
      'EL {🐻|OSO} ESTÁ EN LA {🛏️|CAMA}.', 'MAMÁ COME UNA {🍌|BANANA}.', 'LA {🌙|LUNA} SALE.'],
    f2: ['La {🧙‍♀️|bruja} entra al {🏰|castillo} con su {🧹|escoba}.', 'Un {🐒|mono} se escapa del {🎪|circo}.', 'La {👧|niña} lee un {📖|libro}.',
      'El {🐶|perro} busca su {🦴|hueso}.', 'El {👨‍🍳|cocinero} hace una {🎂|torta}.', 'Mi {🐱|gato} duerme en la {🪑|silla}.']
  };

  var TIPOS = { ini: ['buscar', 'completar', 'igual', 'camino', 'primera', 'pareja', 'letra'], dib: ['escribir'], jero: ['escribir'], caza: ['letras'] };
  var CODIGO = /^(ini|dib|jero|caza)\.([a-z0-9-]+)\.([a-z]+)$/;

  function palabrasDibujo(grupo) {
    return (S().PASOS[grupo] || []).map(function (p) { return p[1] === 'pu-ma' ? ['🐆', p[1]] : p; })
      .filter(function (p) { return p[0]; }).map(function (p) { return [p[0], p[1].replace(/-/g, '')]; });
  }

  function abrir(codigo) {
    var m = CODIGO.exec(codigo);
    if (!m || TIPOS[m[1]].indexOf(m[3]) < 0) return [];
    var clase = m[1], grupo = m[2], tipo = clase + '-' + m[3], letra = clase + grupo, datos = [], i;
    if (clase === 'ini') {
      var par = grupo.split('-');
      if (par.some(function (l) { return !DIB[l]; })) return [];
      letra = par[par.length - 1];
      if (m[3] === 'pareja' || m[3] === 'letra') { if (par.length !== 2) return []; datos = [par, par]; }
      else if (m[3] === 'camino') datos = ANIMALES[grupo] ? ANIMALES[grupo].map(function () { return grupo; }).slice(0, 2) : [];
      else if (m[3] === 'igual') datos = DIB[grupo].length > 1 ? [grupo, grupo] : [];
      else datos = DIB[grupo].slice(0, 3).map(function () { return grupo; });
    } else if (clase === 'dib') {
      var p = palabrasDibujo(grupo);
      for (i = 0; i < p.length; i += 4) if (p.length - i > 1) datos.push(p.slice(i, i + 4));
    } else if (clase === 'jero') datos = ORACIONES[grupo] || [];
    else if (DIB[grupo] || grupo === 'h' || grupo === 'enie') { letra = grupo; datos = [grupo]; }
    return datos.map(function (d, n) { return { id: codigo + '.' + n, letra: letra, tipo: tipo, grupo: grupo, dato: d, vez: n }; });
  }

  function trozos(oracion) {
    var r = [], re = /\{([^|]+)\|([^}]+)\}|([^{}]+)/g, m;
    while ((m = re.exec(oracion))) r.push(m[3] ? { texto: m[3] } : { dibujo: m[1], palabra: m[2] });
    return r;
  }
  function plana(oracion) { return trozos(oracion).map(function (t) { return t.texto || t.palabra; }).join(''); }

  function ejercicio(item, ctx) {
    var escena = ctx.escena, mezclar = ctx.mezclar, tipo = item.tipo, dato = item.dato;
    function voz(p) { return S().sonidoPalabra(p.toLowerCase()); }
    function M(l) { return l === 'enie' ? 'Ñ' : l.toUpperCase(); }
    function uno(l, vez) { return DIB[l][vez % DIB[l].length]; }
    function botonDibujo(p, extra) { return '<button type="button" data-r="' + p[1] + '"' + (extra || '') + ' aria-label="Dibujo"><span class="ts-dibujo">' + p[0] + '</span></button>'; }
    function oirTodos(caja) {
      Array.prototype.forEach.call(caja.querySelectorAll('[data-oir]'), function (b) {
        b.addEventListener('click', function () { ctx.reproducir([voz(b.getAttribute('data-oir'))]); });
      });
    }
    function parlante(palabra) { return '<button type="button" class="ti-oir" data-oir="' + palabra + '" aria-label="Escuchar la palabra">🔊</button>'; }
    // En la hoja primero y recién después se destapa para comparar.
    function enPapel(consigna, mostrar) {
      var caja = document.createElement('div'); caja.className = 'ts-papel';
      caja.innerHTML = '<p>✏️ ' + consigna + '</p><button type="button" class="ts-boton fuerte">Ya lo escribí, quiero comparar</button>';
      escena.appendChild(caja);
      ctx.reproducir([{ decir: consigna }]);
      caja.querySelector('button').addEventListener('click', function () { this.remove(); mostrar(caja); ctx.listo('Compará con tu hoja.'); });
    }
    function solucion(caja, texto) { var r = document.createElement('p'); r.className = 'ts-solucion' + (texto.length > 8 ? ' ts-larga' : ''); r.textContent = texto; caja.appendChild(r); }
    function elegir(correcta, alAcertar) {
      var botones = escena.querySelectorAll('.ts-opciones [data-r]');
      Array.prototype.forEach.call(botones, function (b) {
        b.addEventListener('click', function () {
          if (b.getAttribute('data-r') !== correcta) { b.classList.add('otra'); b.disabled = true; ctx.aviso('Probá otra vez.', false); ctx.reproducir([{ decir: 'Probá otra vez.' }]); return; }
          b.classList.add('bien');
          Array.prototype.forEach.call(botones, function (x) { x.disabled = true; });
          ctx.aviso('¡Muy bien!', true); alAcertar();
        });
      });
    }
    function otras(l, n) { var u = {}; return mezclar(distintas(l)).filter(function (x) { if (u[sonidoDe(x)]) return false; u[sonidoDe(x)] = true; return true; }).slice(0, n); }
    function soloLetra(l) { enPapel('Escribí en tu hoja la letra con la que empieza.', function (c) { solucion(c, M(l)); }); }

    if (tipo === 'ini-buscar') {
      var correcta = uno(dato, item.vez);
      var opciones = [correcta].concat(otras(dato, 4).map(function (l) { return mezclar(DIB[l])[0]; }));
      ctx.titulos('Sonido inicial', 'Escuchá el sonido y buscá el dibujo', 'Tocá el que empieza con ese sonido.', [{ decir: 'Escuchá el sonido y tocá el dibujo que empieza así.' }, audioLetra(dato)]);
      escena.innerHTML = '<div class="ts-opciones">' + mezclar(opciones).map(function (p) { return botonDibujo(p); }).join('') + '</div>';
      elegir(correcta[1], function () { soloLetra(dato); });
      ctx.escuchables(voz);
    } else if (tipo === 'ini-completar') {
      var p = uno(dato, item.vez + 1), resto = p[1].slice(dato.length).toUpperCase();
      var dos = mezclar([dato].concat(otras(dato, 1)));
      ctx.titulos('Completá la palabra', '¿Con qué letra empieza?', 'Escuchá la palabra y elegí la letra que falta.', [{ decir: '¿Con qué letra empieza esta palabra?' }, voz(p[1])]);
      escena.innerHTML = '<div class="ts-grande">' + p[0] + '</div>' + parlante(p[1]) + '<p class="ti-hueco"><span>__</span>' + resto + '</p><div class="ts-opciones ti-letras">' +
        dos.map(function (l) { return '<button type="button" data-r="' + l + '">' + M(l) + '</button>'; }).join('') + '</div>';
      oirTodos(escena);
      elegir(dato, function () { escena.querySelector('.ti-hueco span').textContent = M(dato); soloLetra(dato); });
      ctx.reproducir(ctx.consigna());
    } else if (tipo === 'ini-primera') {
      var q = uno(dato, item.vez + 2);
      ctx.titulos('El primer sonido', '¿Con qué sonido empieza?', 'Mirá el dibujo, decí la palabra despacio y escribí su primera letra.', [{ decir: 'Escribí el primer sonido de esta palabra.' }, voz(q[1])]);
      escena.innerHTML = '<div class="ts-grande">' + q[0] + '</div>' + parlante(q[1]);
      oirTodos(escena); ctx.reproducir(ctx.consigna());
      var caja = document.createElement('div'); caja.className = 'ts-papel';
      caja.innerHTML = '<p>✏️ Escribí en tu hoja la primera letra.</p><button type="button" class="ts-boton fuerte">Ya lo escribí, quiero comparar</button>';
      escena.appendChild(caja);
      caja.querySelector('button').addEventListener('click', function () { this.remove(); solucion(caja, M(dato)); ctx.listo('Compará con tu hoja.'); });
    } else if (tipo === 'ini-igual' || tipo === 'ini-camino') {
      var banco = tipo === 'ini-camino' ? ANIMALES[dato] : DIB[dato];
      var guia = banco[item.vez % banco.length], pareja = banco[(item.vez + 1) % banco.length];
      var distractores = otras(dato, tipo === 'ini-camino' ? 6 : 2);
      if (tipo === 'ini-camino') distractores = distractores.filter(function (l) { return ANIMALES[l]; }).concat(mezclar(Object.keys(ANIMALES).filter(function (l) { return sonidoDe(l) !== sonidoDe(dato) && distractores.indexOf(l) < 0; }))).slice(0, 2);
      var tres = [pareja].concat(distractores.map(function (l) { return mezclar((tipo === 'ini-camino' ? ANIMALES : DIB)[l])[0]; }));
      if (tipo === 'ini-camino') ctx.titulos('El camino de los animales', '¿Quién empieza igual?', 'Por el camino apareció un animal que empieza con el mismo sonido. Tocalo.', [{ decir: 'Por este camino apareció un animal que empieza igual que este. Tocalo.' }, voz(guia[1])]);
      else ctx.titulos('Empiezan igual', '¿Cuál empieza igual?', 'Buscá la palabra que empieza con el mismo sonido.', [{ decir: '¿Cuál empieza con el mismo sonido que esta?' }, voz(guia[1])]);
      var adorno = tipo === 'ini-camino' ? '<svg class="ti-camino" viewBox="0 0 320 70" aria-hidden="true"><path d="M6 40 C60 -6 100 80 170 38 S280 20 314 44" fill="none" stroke="#d6d1c8" stroke-width="16" stroke-linecap="round"/><text x="40" y="66" font-size="22">🌳</text><text x="120" y="24" font-size="22">🌳</text><text x="215" y="68" font-size="22">🌳</text><text x="276" y="20" font-size="22">🌳</text></svg>' : '';
      escena.innerHTML = '<div class="ts-grande">' + guia[0] + '</div>' + parlante(guia[1]) + adorno + '<div class="ts-opciones">' + mezclar(tres).map(function (x) { return botonDibujo(x); }).join('') + '</div>';
      oirTodos(escena);
      elegir(pareja[1], function () { soloLetra(dato); });
      ctx.escuchables(voz);
    } else if (tipo === 'ini-pareja') {
      var A = mezclar(DIB[dato[0]]).slice(0, 2), B = mezclar(DIB[dato[1]]).slice(0, 2);
      var izq = mezclar([{ l: dato[0], p: A[0] }, { l: dato[1], p: B[0] }]), der = mezclar([{ l: dato[0], p: A[1] || A[0] }, { l: dato[1], p: B[1] || B[0] }]);
      function columna(lado, cosas) { return '<div class="ti-col">' + cosas.map(function (c) { return '<div class="ti-celda"><button type="button" class="ti-carta" data-lado="' + lado + '" data-l="' + c.l + '" aria-label="Dibujo">' + c.p[0] + '</button>' + parlante(c.p[1]) + '</div>'; }).join('') + '</div>'; }
      ctx.titulos('Uní', 'Uní las que empiezan igual', 'Tocá un dibujo de un lado y después el que empieza igual del otro.', [{ decir: 'Uní las palabras que empiezan con el mismo sonido.' }]);
      escena.innerHTML = '<div class="ti-pares">' + columna('a', izq) + columna('b', der) + '</div>';
      oirTodos(escena);
      ctx.reproducir(ctx.consigna().concat(izq.concat(der).map(function (c) { return voz(c.p[1]); })));
      var elegida = null, listas = 0;
      Array.prototype.forEach.call(escena.querySelectorAll('.ti-carta'), function (b) {
        b.addEventListener('click', function () {
          if (!elegida || elegida.getAttribute('data-lado') === b.getAttribute('data-lado')) {
            if (elegida) elegida.classList.remove('elegida');
            elegida = b; b.classList.add('elegida'); return;
          }
          if (elegida.getAttribute('data-l') === b.getAttribute('data-l')) {
            [elegida, b].forEach(function (x) { x.classList.remove('elegida'); x.classList.add('par' + listas); x.disabled = true; });
            elegida = null; listas++;
            if (listas === 2) ctx.listo('¡Muy bien!'); else ctx.aviso('¡Muy bien!', true);
          } else { elegida.classList.remove('elegida'); elegida = null; ctx.aviso('Probá otra vez.', false); ctx.reproducir([{ decir: 'Probá otra vez.' }]); }
        });
      });
    } else if (tipo === 'ini-letra') {
      var seis = mezclar(mezclar(DIB[dato[0]]).slice(0, 3).map(function (x) { return { l: dato[0], p: x }; }).concat(mezclar(DIB[dato[1]]).slice(0, 3).map(function (x) { return { l: dato[1], p: x }; })));
      ctx.titulos('Cada dibujo con su letra', '¿Con ' + M(dato[0]) + ' o con ' + M(dato[1]) + '?', 'Tocá un dibujo y después la letra con la que empieza.', [{ decir: 'Tocá un dibujo y después la letra con la que empieza.' }]);
      function bote(l) { return '<button type="button" class="ti-bote" data-l="' + l + '">' + M(l) + '</button>'; }
      escena.innerHTML = '<div class="ti-letraunir">' + bote(dato[0]) + '<div class="ti-seis">' + seis.map(function (c) { return '<div class="ti-celda"><button type="button" class="ti-carta" data-l="' + c.l + '" aria-label="Dibujo">' + c.p[0] + '</button>' + parlante(c.p[1]) + '</div>'; }).join('') + '</div>' + bote(dato[1]) + '</div>';
      oirTodos(escena); ctx.reproducir(ctx.consigna());
      var sel = null, bien = 0;
      Array.prototype.forEach.call(escena.querySelectorAll('.ti-carta'), function (b) {
        b.addEventListener('click', function () { if (sel) sel.classList.remove('elegida'); sel = b; b.classList.add('elegida'); });
      });
      Array.prototype.forEach.call(escena.querySelectorAll('.ti-bote'), function (b) {
        b.addEventListener('click', function () {
          var l = b.getAttribute('data-l');
          if (!sel) { ctx.reproducir([audioLetra(l)]); return; }
          if (sel.getAttribute('data-l') !== l) { ctx.aviso('Probá con la otra letra.', false); ctx.reproducir([{ decir: 'Probá con la otra letra.' }]); return; }
          sel.classList.remove('elegida'); sel.classList.add(l === dato[0] ? 'par0' : 'par1'); sel.setAttribute('data-marca', M(l)); sel.disabled = true; sel = null;
          if (++bien === seis.length) ctx.listo('¡Muy bien!'); else ctx.aviso('¡Muy bien!', true);
        });
      });
    } else if (tipo === 'dib-escribir') {
      ctx.titulos('Escribo mirando el dibujo', '¿Cómo se escribe?', 'Escribí en tu hoja el nombre de cada dibujo, en orden.', [{ decir: 'Escribí en tu hoja el nombre de cada dibujo.' }]);
      escena.innerHTML = '<div class="ti-cuatro">' + dato.map(function (x, i) { return '<div class="ti-ficha"><b>' + (i + 1) + '</b><span>' + x[0] + '</span>' + parlante(x[1]) + '<em></em></div>'; }).join('') + '</div>';
      oirTodos(escena); ctx.reproducir(ctx.consigna().concat(dato.map(function (x) { return voz(x[1]); })));
      var c = document.createElement('div'); c.className = 'ts-papel';
      c.innerHTML = '<button type="button" class="ts-boton fuerte">Ya las escribí, quiero comparar</button>';
      escena.appendChild(c);
      c.querySelector('button').addEventListener('click', function () {
        this.remove();
        Array.prototype.forEach.call(escena.querySelectorAll('.ti-ficha em'), function (e, i) { e.textContent = dato[i][1].toUpperCase(); });
        ctx.listo('Compará con tu hoja.');
      });
    } else if (tipo === 'jero-escribir') {
      var partes = trozos(dato);
      ctx.titulos('Oraciones con dibujos', 'Leé la oración y escribila entera', 'Donde hay un dibujo, escribí su nombre.', [{ decir: 'Leé la oración. Después escribila completa en tu hoja, con las palabras en lugar de los dibujos.' }]);
      escena.innerHTML = '<p class="ti-oracion">' + partes.map(function (t) {
        return t.texto ? '<span>' + t.texto + '</span>' : '<button type="button" data-oir="' + t.palabra + '" aria-label="Escuchar el dibujo">' + t.dibujo + '</button>';
      }).join('') + '</p>';
      oirTodos(escena); ctx.reproducir(ctx.consigna());
      var j = document.createElement('div'); j.className = 'ts-papel';
      j.innerHTML = '<p>✏️ Escribí la oración completa en tu hoja.</p><button type="button" class="ts-boton fuerte">Ya la escribí, quiero comparar</button>';
      escena.appendChild(j);
      j.querySelector('button').addEventListener('click', function () {
        this.remove(); solucion(j, plana(dato));
        ctx.reproducir(S().sueltas(plana(dato)).map(voz)); ctx.listo('Compará con tu hoja.');
      });
    } else if (tipo === 'caza-letras') caza(dato, ctx, M);
  }

  // Un camino de la ardilla a la bellota, hecho con la letra grande y la chica, entre otras letras.
  function tablero(letra, mezclar) {
    var F = 4, C = 6, grande = letra === 'enie' ? 'Ñ' : letra.toUpperCase(), chica = grande.toLowerCase();
    var pasos = mezclar('d d d d d a a a'.split(' ')), f = 0, c = 0, camino = { '0,0': true };
    pasos.forEach(function (p) { if (p === 'a') f++; else c++; camino[f + ',' + c] = true; });
    var otras = 'ABCDEFGHIJLMNOPRSTUVZ'.split('').filter(function (x) { return x !== grande && !(grande === 'I' && (x === 'J' || x === 'L')); });
    var enCamino = Object.keys(camino).filter(function (k) { return k !== '0,0' && k !== (F - 1) + ',' + (C - 1); });
    var tipos = mezclar(enCamino.map(function (k, i) { return i % 2 ? chica : grande; })), celdas = [];
    for (var y = 0; y < F; y++) for (var x = 0; x < C; x++) {
      var k = y + ',' + x;
      if (k === '0,0') celdas.push({ dibujo: '🐿️' });
      else if (k === (F - 1) + ',' + (C - 1)) celdas.push({ dibujo: '🌰' });
      else if (camino[k]) celdas.push({ t: tipos.pop(), busca: true });
      else { var o = mezclar(otras)[0]; celdas.push({ t: Math.random() < 0.5 ? o : o.toLowerCase(), busca: false }); }
    }
    return { grande: grande, chica: chica, celdas: celdas };
  }
  function caza(letra, ctx, M) {
    var t = tablero(letra, ctx.mezclar), escena = ctx.escena;
    var consigna = 'Pintá de azul la letra grande y de amarillo la letra chica. Así la ardilla llega a la bellota.';
    ctx.titulos('Letra grande y chica', 'Buscá ' + t.grande + ' y ' + t.chica, 'Elegí un color y tocá las letras.', [{ decir: consigna }, audioLetra(letra)]);
    escena.innerHTML = '<div class="ti-colores"><button type="button" class="azul elegido" data-c="azul">Azul: ' + t.grande + '</button><button type="button" class="amarillo" data-c="amarillo">Amarillo: ' + t.chica + '</button></div>' +
      '<div class="ti-tablero">' + t.celdas.map(function (c, i) { return c.dibujo ? '<span class="ti-meta">' + c.dibujo + '</span>' : '<button type="button" class="f' + (i % 5) + '" data-i="' + i + '">' + c.t + '</button>'; }).join('') + '</div>';
    ctx.reproducir(ctx.consigna());
    var color = 'azul', faltan = t.celdas.filter(function (c) { return c.busca; }).length;
    Array.prototype.forEach.call(escena.querySelectorAll('.ti-colores button'), function (b) {
      b.addEventListener('click', function () {
        color = b.getAttribute('data-c');
        Array.prototype.forEach.call(escena.querySelectorAll('.ti-colores button'), function (x) { x.classList.toggle('elegido', x === b); });
      });
    });
    Array.prototype.forEach.call(escena.querySelectorAll('.ti-tablero button'), function (b) {
      b.addEventListener('click', function () {
        var c = t.celdas[Number(b.getAttribute('data-i'))];
        if (!c.busca || c.t !== (color === 'azul' ? t.grande : t.chica)) { ctx.aviso(c.busca ? 'Esa va con el otro color.' : 'Esa es otra letra.', false); ctx.reproducir([{ decir: c.busca ? 'Esa va con el otro color.' : 'Esa es otra letra.' }]); return; }
        b.classList.add('pintada', color); b.disabled = true;
        if (!--faltan) ctx.listo('¡La ardilla llegó a la bellota!'); else ctx.aviso('¡Muy bien!', true);
      });
    });
  }

  var api = { abrir: abrir, ejercicio: ejercicio, CODIGO: CODIGO, DIB: DIB, ANIMALES: ANIMALES, ORACIONES: ORACIONES, plana: plana, tablero: tablero, distintas: distintas, palabrasDibujo: palabrasDibujo };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else window.WaveInicio = api;
})();
