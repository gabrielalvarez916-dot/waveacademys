/* BANCO DE LA LECCIÓN INTERACTIVA · ARTE VI (debate y comunicación pública). Argumento y falacias ya están en js/leccion-banco-soc*.js.
   Mismo banco que js/leccion-banco*.js (SOLO lección). Dibujos propios. Cada ejemplo es PASO A PASO y tiene su práctica (_x). */
(function () {
  'use strict';
  var B = window.WaveLeccionBanco; if (!B || !B._h || !B._h.nat) return;
  var H = B._h, M = B.motores, N = H.nat, pick = H.pick, mezclar = H.mezclar;
  var escena = H.escena, cajas = H.cajas, ctrl = H.ctrl, C = N.C, S = N.S, tx = N.tx, ln = N.ln, fl = N.fl, ci = N.ci, rc = N.rc, em = N.em, sel = N.sel, otro = N.otro, elegir = N.elegir, ordenar = N.ordenar, tocar = N.tocar, rot = N.rot;
  function card(t) { return '<p class="nat-card">' + t + '</p>'; }
  function ej(nombre, fn) { M[nombre] = { tipo: 'ejemplo', pasos: true, render: fn }; }
  function pr(nombre, fn) { M[nombre + '_x'] = { tipo: 'ejercicio', render: function (el, p, api) { fn(el, p, api); otro(el); } }; }
  function prElegir(nombre, L) { pr(nombre, function (el, p, api) { var u = {}; elegir(el, api, function () { var q = L[rot(L.length, u)]; return { cons: q[0], ops: mezclar([q[1]].concat(q[2])), ok: q[1], bien: '¡Bien! ' + q[1] + '.' }; }); }); }
  function prCajas(nombre, tit, nombres, items) { pr(nombre, function (el, p, api) { cajas(el, api, function () { return { tit: tit, cajas: nombres, items: mezclar(items.slice()).slice(0, 6).map(function (q, i) { return { v: nombre + i, t: q[0], c: q[1] }; }) }; }); }); }
  function prOrden(nombre, cons, items, bien) { pr(nombre, function (el, p, api) { ordenar(el, api, function () { return { cons: cons, items: items, bien: bien }; }); }); }
  function lista(L, k) { return '<div class="art-lin">' + L.map(function (x, j) { return '<span class="' + (j === k ? 'on' : '') + '">' + x[0] + ' ' + x[1] + '</span>'; }).join('') + '</div>'; }
  function pasosLista(L) { return L.map(function (m, k) { return { vis: '<div class="av-ico">' + m[0] + '</div>' + lista(L, k), txt: '<b>' + m[1] + '</b>: ' + m[2] + '.' }; }); }
  function prQue(nombre, L, cons) { pr(nombre, function (el, p, api) { var u = {}; elegir(el, api, function () { var f = L[rot(L.length, u)]; return { cons: cons + ' <b>' + f[2] + '</b>.', ops: mezclar([f[1]].concat(mezclar(L.filter(function (x) { return x !== f; })).slice(0, 2).map(function (x) { return x[1]; }))), ok: f[1], bien: '¡Sí! ' + f[1] + '.' }; }); }); }


  // ---------- 1) estructura de un debate ----------
  var TUR = [['A favor', 'apertura', 3, 'presenta la postura y los argumentos'], ['En contra', 'apertura', 3, 'presenta la postura contraria'], ['A favor', 'refutación', 2, 'responde a lo que dijo el otro equipo'], ['En contra', 'refutación', 2, 'responde y defiende su caso'], ['En contra', 'cierre', 1, 'resume por qué su postura convence más'], ['A favor', 'cierre', 1, 'resume y compara las posiciones']];
  function reloj(k) { return '<div class="deb-turnos">' + TUR.map(function (t, i) { return '<div class="' + (t[0] === 'A favor' ? 'si' : 'no') + (i === k ? ' on' : '') + '"><b>' + (i + 1) + '. ' + t[0] + '</b><span>' + t[1] + ' · ' + t[2] + ' min</span></div>'; }).join('') + '</div>'; }
  ej('estructura_debate', function (el) { escena(el, '', function () { return [{ vis: reloj(-1), txt: 'La <b>moción</b> es la afirmación que se debate. Este es un <b>formato de ejemplo</b>: cada torneo fija sus turnos y tiempos.' }].concat(TUR.map(function (t, i) { return { vis: reloj(i), txt: '<b>' + t[0] + ', ' + t[1] + '</b> (' + t[2] + ' min): ' + t[3] + '.' }; })); }); });
  prOrden('estructura_debate', 'Ordená los turnos del formato de ejemplo.', TUR.map(function (t) { return t[0] + ': ' + t[1]; }), '¡Turnos en orden!');

  // ---------- 2) refutar ----------
  var REF = [['👂', 'Retomo', '«Dijeron que la tarea no sirve para nada»'], ['📌', 'Afirmación', '«No estamos de acuerdo: una tarea corta puede ayudar»'], ['🔎', 'Prueba', '«En nuestra clase, repasar en casa fue útil para varios, según la encuesta que hicimos»'], ['🧠', 'Razonamiento', '«Repasar después de un tiempo ayuda a recordar; por eso importa cómo es la tarea»'], ['⚖️', 'Cierre', '«Entonces el problema no es toda tarea, sino la que no tiene sentido»']];
  ej('refutacion', function (el) { escena(el, '', function () { return REF.map(function (r, k) { return { vis: lista(REF, k) + card(r[2]), txt: '<b>' + r[1] + '</b>.' + (k === 0 ? ' Se resume el argumento ajeno con honestidad.' : k === 4 ? ' Se refutan las ideas, nunca a la persona.' : '') }; }); }); });
  prCajas('refutacion', '¿Qué parte de la refutación es?', ['📌 Afirmación', '🔎 Prueba', '🧠 Razonamiento'], [['«No creemos que cerrar la biblioteca sea la solución»', 0], ['«Sostenemos que el recreo no es tiempo perdido»', 0], ['«El registro muestra 40 préstamos este mes»', 1], ['«En la encuesta del curso, 18 de 25 la usan»', 1], ['«Si tantos la usan, cerrarla afecta a muchos»', 2], ['«Como descansar ayuda a concentrarse, el recreo aporta»', 2]]);

  // ---------- 3) moderar ----------
  var MOD = [['📣', 'Abrir', 'presentar el tema, a quienes participan y las reglas'], ['✋', 'Dar la palabra', 'anotar los pedidos y respetar el orden'], ['⏱️', 'Cuidar el tiempo', 'avisar antes de que se termine, igual para todos'], ['⚖️', 'Ser imparcial', 'no tomar partido ni favorecer a nadie'], ['🧯', 'Encauzar', 'frenar agravios e interrupciones y volver al tema'], ['🧾', 'Cerrar', 'resumir acuerdos y diferencias y agradecer']];
  ej('moderar', function (el) { escena(el, '', function () { return pasosLista(MOD); }); });
  prElegir('moderar', [['Dos personas hablan a la vez. ¿Qué hace quien modera?', 'Recuerda el orden y da la palabra a una', ['Deja que gane quien habla más fuerte', 'Opina sobre quién tiene razón']], ['A alguien le quedan 15 segundos.', 'Le avisa que está por terminar', ['Le corta sin aviso', 'Le regala dos minutos más']], ['Alguien insulta a otra persona.', 'Frena y vuelve al tema y a las reglas', ['Se suma a la discusión', 'Hace como que no escuchó']], ['Una pregunta del público toma partido.', 'La reformula de manera neutral', ['La responde dando su opinión', 'La usa para atacar a un equipo']]]);

  // ---------- 4) negociar ----------
  function naranja(n) { var s = rc(0, 0, 400, 170, '#FFF8E1', null, 10) + em(60, 70, '🙋', 50) + em(340, 70, '🙋‍♂️', 50) + em(200, 70, '🍊', 52);
    if (n >= 1) s += tx(60, 125, '«La quiero»', { a: 'middle', s: 12, w: 800 }) + tx(340, 125, '«La quiero»', { a: 'middle', s: 12, w: 800 }); if (n >= 2) s += tx(60, 145, 'para hacer jugo', { a: 'middle', s: 11, c: C.coral, w: 800 }) + tx(340, 145, 'usa la cáscara en una torta', { a: 'middle', s: 11, c: C.coral, w: 800 }); if (n >= 3) s += fl(175, 72, 100, 72, C.osc, 3) + fl(225, 72, 300, 72, C.osc, 3) + tx(176, 40, 'jugo', { a: 'middle', s: 12, w: 900 }) + tx(228, 40, 'cáscara', { a: 'middle', s: 12, w: 900 }); return S(400, 170, s); }
  ej('negociacion', function (el) { escena(el, '', function () { return [{ vis: naranja(0), txt: 'Dos personas y una sola naranja.' }, { vis: naranja(1), txt: 'La <b>posición</b> es lo que cada una pide.' }, { vis: naranja(2), txt: 'El <b>interés</b> es para qué lo quiere. Se descubre preguntando.' }, { vis: naranja(3), txt: 'Al mirar intereses aparece un acuerdo <b>ganar-ganar</b>.' }, { vis: card('🤝 No siempre se puede cumplir todo: se buscan opciones y criterios justos'), txt: 'Si los intereses chocan, se proponen varias opciones y se acuerda cómo elegir.' }]; }); });
  prOrden('negociacion', 'Ordená las etapas de una negociación.', ['📝 Me preparo: qué necesito', '👂 Escucho y pregunto', '🔎 Identifico los intereses', '💡 Proponemos opciones', '🤝 Acordamos y dejamos claro quién hace qué'], '¡Acuerdo logrado!');

  // ---------- 5) comunicación institucional y de crisis ----------
  var CRI = [['✅', 'Verificar', 'confirmar qué pasó antes de hablar'], ['⚡', 'Responder pronto', 'decir lo que se sabe, lo que no y cuándo habrá novedades'], ['🔑', 'Mensaje clave', 'una idea central, corta y clara, que se sostiene'], ['🙏', 'Hacerse cargo', 'si hubo un error: reconocerlo, disculparse y decir qué se hará'], ['🔄', 'Actualizar', 'cumplir lo prometido y corregir si algo cambia']];
  ej('comunicacion_crisis', function (el) { escena(el, '', function () { return [{ vis: card('🏫 Caso inventado: se suspende una feria por una pérdida de agua'), txt: 'Una <b>crisis</b> pide comunicar con rapidez y con verdad.' }].concat(pasosLista(CRI)).concat([{ vis: card('📄 «La feria del sábado se suspende por una pérdida de agua. Estamos revisando el salón. El lunes informamos la nueva fecha.»'), txt: 'Así suena un <b>comunicado</b>: qué pasó, qué se está haciendo y cuándo hay novedades.' }]); }); });
  prElegir('comunicacion_crisis', [['Todavía no se sabe la causa. ¿Qué conviene decir?', '«Aún no sabemos la causa; mañana informamos»', ['«Seguro fue culpa de otra persona»', '«No pasó nada»']], ['¿Cuál es el mensaje clave más claro?', '«La feria se suspende y se reprograma»', ['«Debido a diversas circunstancias se evalúan escenarios»', '«Ya veremos qué onda»']], ['El comunicado tenía un dato mal.', 'Publico la corrección y la señalo', ['Lo borro sin avisar', 'Insisto con el dato equivocado']], ['Preguntan algo que no sabés.', 'Digo que no lo sé y que lo voy a averiguar', ['Invento una respuesta', 'Me burlo de la pregunta']]]);

  // ---------- 6) comunicar ciencia ----------
  var CIE = [['🎯', 'Público', 'pensar quién escucha y qué ya sabe'], ['💡', 'Una idea principal', 'elegir qué tiene que quedar'], ['🗣️', 'Palabras claras', 'explicar cada término técnico que haga falta'], ['🧩', 'Ejemplo o comparación', 'acercar lo abstracto, aclarando dónde la comparación no alcanza'], ['🔎', 'Rigor y fuentes', 'no exagerar y decir lo que todavía no se sabe']];
  ej('comunicar_ciencia', function (el) { escena(el, '', function () { return [{ vis: card('🔬 «La evaporación es el pasaje de líquido a gas desde la superficie»'), txt: '<b>Divulgar</b> es explicar algo técnico sin volverlo falso.' }].concat(pasosLista(CIE)).concat([{ vis: card('👕 «La ropa se seca porque el agua pasa de a poco al aire»'), txt: 'Más cercano y sigue siendo correcto.' }]); }); });
  prCajas('comunicar_ciencia', '¿Divulga bien o desinforma?', ['✅ Divulga bien', '⚠️ Puede desinformar'], [['Explica el término antes de usarlo', 0], ['Dice de dónde salió el dato', 0], ['Aclara que un estudio solo no alcanza para asegurarlo', 0], ['Pone «cura todo» en el título', 1], ['Convierte «podría» en «está comprobado»', 1], ['Muestra un gráfico sin decir qué mide', 1]]);

  N.debate = { TUR: TUR, REF: REF };
  var css = document.createElement('style');
  css.textContent = '.deb-turnos{display:grid;grid-template-columns:1fr 1fr;gap:6px}.deb-turnos>div{display:flex;flex-direction:column;padding:8px;border-radius:10px;border:3px solid transparent}.deb-turnos .si{background:#E0F2F1}.deb-turnos .no{background:#FBE9E7}.deb-turnos .on{border-color:#C2552E;background:#FFF3C4}.deb-turnos span{font-size:.8rem}';
  document.head.appendChild(css);
})();
