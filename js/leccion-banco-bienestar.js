/* BANCO DE LA LECCIÓN INTERACTIVA · BIENESTAR (ambiente). Pantallas propias e ilustradas: paisaje por capas, telaraña de consecuencias,
   zoom de escalas, mesa de decisión, lupa sobre una escena, columnas, mapa que arma el alumno, estación de observación, entrevista y
   cortina del tiempo. Cada una recibe sus datos en p.caso y tiene su práctica (_x) sobre los mismos datos. Lugares y personas inventados. */
(function () {
  'use strict';
  var B = window.WaveLeccionBanco; if (!B || !B._h || !B._h.nat) return;
  var M = B.motores, H = B._h, N = H.nat, mezclar = H.mezclar;
  var S = N.S, rc = N.rc, ci = N.ci, ln = N.ln, fl = N.fl, em = N.em, elegir = N.elegir, tocar = N.tocar, rot = N.rot;
  function esc(t) { return String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;'); }
  function prac(n, fn) { M[n + '_x'] = { tipo: 'ejercicio', render: fn }; }
  // guía paso a paso y, en el último paso, la escena queda para tocar
  function guia(el, P, activar) {
    el.innerHTML = '<div class="lb-vista"></div>'; var v = el.querySelector('.lb-vista'); H.pasoAPaso(v, P);
    if (activar) el.addEventListener('click', function (e) { var z = v.querySelector('.lb-pp-vis'); if (z) activar(e, z); });
  }
  function lab(x, y, t, o) { o = o || {}; return '<text x="' + x + '" y="' + y + '" text-anchor="' + (o.a || 'middle') + '" font-size="' + (o.s || 12) + '" font-weight="' + (o.w || 700) + '" fill="' + (o.c || '#253638') + '"' + (o.halo ? ' style="paint-order:stroke;stroke:#fff;stroke-width:3.5px;stroke-linejoin:round"' : '') + '>' + esc(t) + '</text>'; }
  function parte(t, max) { var w = String(t).split(' '), L = [''], i; for (i = 0; i < w.length; i++) { if ((L[L.length - 1] + ' ' + w[i]).trim().length > max && L[L.length - 1]) L.push(''); L[L.length - 1] = (L[L.length - 1] + ' ' + w[i]).trim(); } return L; }
  function multi(x, y, t, max, o) { return parte(t, max).map(function (l, i) { return lab(x, y + i * ((o && o.s || 12) + 2), l, o); }).join(''); }
  function ficha(e, t, sub, cls) { return '<div class="bio-ficha ' + (cls || '') + '"><i>' + e + '</i><span><b>' + t + '</b>' + (sub ? '<small>' + sub + '</small>' : '') + '</span></div>'; }
  function btn(k, t, on) { return '<button type="button" class="lb-chip' + (on ? ' on' : '') + '" data-bio="' + k + '">' + t + '</button>'; }

  // ---------- ilustraciones propias (vectoriales) ----------
  function P_(d, f, ex) { return '<path d="' + d + '" fill="' + (f || 'none') + '"' + (ex || '') + '/>'; }
  function R_(x, y, w, h, f, r, ex) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' + (r || 0) + '" fill="' + f + '"' + (ex || '') + '/>'; }
  function C_(x, y, r, f, ex) { return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="' + f + '"' + (ex || '') + '/>'; }
  function E_(x, y, a, b, f, ex) { return '<ellipse cx="' + x + '" cy="' + y + '" rx="' + a + '" ry="' + b + '" fill="' + f + '"' + (ex || '') + '/>'; }
  function T_(d, c, w) { return '<path d="' + d + '" fill="none" stroke="' + c + '" stroke-width="' + (w || 2) + '" stroke-linecap="round" stroke-linejoin="round"/>'; }
  function persona(x, ropa, pelo, alto) { return R_(x - 3, 6, 2.6, 10, '#37474F') + R_(x + .6, 6, 2.6, 10, '#37474F') + R_(x - 5, -7 + (alto || 0), 10, 15 - (alto || 0), ropa, 4) + C_(x, -12 + (alto || 0), 5, '#F1C27D') + P_('M' + (x - 5.4) + ',' + (-13 + (alto || 0)) + ' a5.4,5.4 0 0 1 10.8,0 z', pelo); }
  // cada dibujo ocupa un cuadro de 40x40 centrado en (0,0); la base queda en y=18
  var DIB = {
    '🌊': function () { return T_('M-20,2 q7,-11 14,0 t14,0 t12,0 M-20,13 q7,-11 14,0 t14,0 t12,0', '#E1F5FE', 4); },
    '🕊️': function () { return E_(0, 4, 9, 5, '#ECEFF1') + C_(8, 0, 4, '#ECEFF1') + P_('M11,0 L18,2 L11,3 Z', '#FB8C00') + P_('M-2,3 Q-12,-14 -22,-4 Q-12,-6 -6,6 Z M2,3 Q10,-16 22,-9 Q11,-7 8,5 Z', '#B0BEC5') + C_(9, -1, 1, '#263238'); },
    '🏜️': function () { return E_(0, 10, 21, 10, '#C9A06A') + T_('M-14,8 l7,3 l5,-6 l6,7 l7,-4 l6,5 M-7,11 l-3,7 M4,12 l2,7 M-2,5 l1,-4', '#6D4C41', 1.6); },
    '🧂': function () { return E_(0, 10, 21, 9, '#A1887F') + E_(-7, 8, 8, 4, '#FAFAFA') + E_(6, 12, 9, 4, '#FAFAFA') + E_(9, 5, 5, 2.4, '#ECEFF1') + C_(-1, 14, 2, '#fff'); },
    '🪣': function () { return R_(-13, 2, 26, 15, '#A1887F', 3) + E_(0, 2, 13, 4.5, '#37474F') + T_('M-13,8 h26 M-4,3 v5 M6,9 v7', '#6D4C41', 1.4) + T_('M-11,2 v-17 M11,2 v-17', '#5D4037', 2.6) + P_('M-16,-13 L0,-21 L16,-13 Z', '#C2552E') + T_('M0,-14 v8', '#455A64', 1.2) + R_(-3.5, -7, 7, 7, '#90A4AE', 1); },
    '📍': function () { return P_('M0,18 C-6,6 -12,1 -12,-7 a12,12 0 0 1 24,0 C12,1 6,6 0,18 Z', '#E53935') + C_(0, -7, 5, '#fff'); },
    '🌳': function () { return R_(-2.5, 2, 5, 16, '#8D6E63', 2) + C_(-8, -1, 9.5, '#388E3C') + C_(8, -1, 9.5, '#388E3C') + C_(0, -9, 12, '#43A047') + C_(-4, -12, 5, '#66BB6A') + C_(7, -5, 4, '#66BB6A'); },
    '🏠': function () { return R_(-14, -3, 28, 21, '#FFE0B2', 1) + P_('M-18,-2 L0,-18 L18,-2 Z', '#C2552E') + R_(8, -15, 5, 8, '#8D4A32') + R_(-4, 6, 8, 12, '#6D4C41', 1) + R_(-11, 2, 6, 6, '#81D4FA', 1) + R_(6, 2, 6, 6, '#81D4FA', 1); },
    '🏘️': function () { return '<g transform="translate(-9,3) scale(.72)">' + DIB['🏠']() + '</g><g transform="translate(10,5) scale(.62)">' + P_('M-18,-2 L0,-18 L18,-2 Z', '#546E7A') + R_(-14, -3, 28, 21, '#FFF3E0') + R_(-4, 6, 8, 12, '#6D4C41') + R_(-11, 2, 6, 6, '#81D4FA') + '</g>'; },
    '🏙️': function () { return R_(-17, -6, 11, 24, '#78909C', 1) + R_(-5, -17, 12, 35, '#546E7A', 1) + R_(8, -1, 10, 19, '#90A4AE', 1) + T_('M-14,0 h5 M-14,6 h5 M-14,12 h5 M-2,-11 h6 M-2,-4 h6 M-2,3 h6 M-2,10 h6 M11,5 h4 M11,11 h4', '#FFE082', 2); },
    '🏭': function () { return R_(8, -17, 6, 22, '#8D6E63') + C_(14, -21, 4, '#CFD8DC') + C_(19, -25, 5, '#CFD8DC') + P_('M-18,18 L-18,0 L-8,6 L-8,0 L2,6 L2,0 L18,6 L18,18 Z', '#B0BEC5') + R_(-13, 9, 6, 5, '#FFD54F') + R_(-3, 9, 6, 5, '#FFD54F') + R_(7, 9, 6, 5, '#FFD54F'); },
    '🌉': function () { return P_('M-22,6 Q0,-12 22,6 L22,12 Q0,-4 -22,12 Z', '#A1887F') + T_('M-20,0 Q0,-18 20,0 M-12,-7 v9 M0,-9 v9 M12,-7 v9', '#6D4C41', 2) + R_(-22, 6, 4, 12, '#8D6E63') + R_(18, 6, 4, 12, '#8D6E63'); },
    '🥕': function () { return R_(-18, 6, 36, 12, '#8D6E63', 3) + T_('M-12,9 v-9 M0,9 v-11 M12,9 v-9', '#558B2F', 2) + P_('M-12,2 q-8,-4 -6,-10 q7,1 6,10 q2,-10 8,-9 q0,8 -8,9 M0,0 q-8,-4 -6,-10 q7,1 6,10 q2,-10 8,-9 q0,8 -8,9 M12,2 q-8,-4 -6,-10 q7,1 6,10 q2,-10 8,-9 q0,8 -8,9', '#7CB342'); },
    '🐟': function () { return E_(-2, 4, 12, 7, '#FF8F00') + P_('M9,4 L19,-3 L19,11 Z', '#EF6C00') + C_(-8, 2, 1.8, '#3E2723') + T_('M-1,0 q4,4 0,8', '#FFE0B2', 1.5); },
    '🦆': function () { return E_(1, 7, 13, 8, '#8D6E63') + C_(-9, -3, 6.5, '#2E7D32') + P_('M-15,-3 L-22,-1 L-15,1 Z', '#FBC02D') + C_(-10, -5, 1.3, '#fff') + P_('M0,5 q8,-5 12,2 q-6,6 -12,-2 Z', '#6D4C41'); },
    '🐢': function () { return E_(0, 6, 14, 9, '#558B2F') + T_('M-7,1 l7,5 l7,-5 M0,6 v8', '#9CCC65', 1.8) + C_(-17, 3, 5, '#9CCC65') + E_(-7, 15, 5, 2.6, '#9CCC65') + E_(10, 14, 5, 2.6, '#9CCC65') + C_(-19, 2, 1.1, '#1B5E20'); },
    '🐸': function () { return E_(0, 8, 13, 9, '#66BB6A') + C_(-7, -2, 5, '#66BB6A') + C_(7, -2, 5, '#66BB6A') + C_(-7, -3, 2.2, '#1B1B1B') + C_(7, -3, 2.2, '#1B1B1B') + T_('M-6,9 q6,5 12,0', '#1B5E20', 1.6); },
    '🐦': function () { return E_(1, 3, 10, 7, '#8D6E63') + C_(-8, -2, 5, '#6D4C41') + P_('M-12,-2 L-18,0 L-12,1 Z', '#FFB300') + P_('M10,2 L19,-3 L17,7 Z', '#5D4037') + C_(-9, -3, 1.1, '#fff') + P_('M-2,1 q7,-3 9,4 q-6,4 -9,-4 Z', '#4E342E') + T_('M-1,10 v5 M5,10 v5', '#4E342E', 1.4); },
    '⛰️': function () { return P_('M-22,18 L-6,-14 L6,6 L11,-2 L22,18 Z', '#6D8B74') + P_('M-12,-2 L-6,-14 L0,-4 L-4,-6 L-7,-2 L-9,-5 Z', '#fff'); },
    '🏔️': function () { return P_('M-22,18 L-4,-18 L14,18 Z', '#78909C') + P_('M0,18 L12,-6 L22,18 Z', '#90A4AE') + P_('M-11,-4 L-4,-18 L3,-4 L-1,-7 L-4,-2 L-7,-7 Z', '#fff'); },
    '🌾': function () { return R_(-20, 4, 40, 14, '#A1887F', 2) + T_('M-18,8 h36 M-18,13 h36', '#8D6E63', 1.5) + T_('M-13,8 v-15 M-4,8 v-18 M5,8 v-15 M14,8 v-17', '#C9A227', 2) + T_('M-13,-7 l-4,-3 M-13,-7 l4,-3 M-4,-10 l-4,-3 M-4,-10 l4,-3 M5,-7 l-4,-3 M5,-7 l4,-3 M14,-9 l-4,-3 M14,-9 l4,-3', '#E0B320', 2.4); },
    '⛲': function () { return E_(0, 14, 18, 5, '#90A4AE') + E_(0, 12, 15, 3.6, '#81D4FA') + R_(-2.5, -2, 5, 14, '#B0BEC5') + E_(0, -2, 9, 3, '#90A4AE') + T_('M0,-4 v-12 M0,-16 q-11,0 -12,13 M0,-16 q11,0 12,13', '#29B6F6', 2); },
    '🗑️': function () { return P_('M-10,-4 L10,-4 L8,18 L-8,18 Z', '#2E7D32') + R_(-13, -9, 26, 5, '#1B5E20', 2) + R_(-4, -13, 8, 4, '#1B5E20', 1) + T_('M-4,0 v13 M4,0 v13', '#A5D6A7', 1.8); },
    '🚌': function () { return R_(-19, -8, 38, 21, '#FBC02D', 5) + R_(-16, -4, 8, 8, '#B3E5FC', 1) + R_(-6, -4, 8, 8, '#B3E5FC', 1) + R_(4, -4, 8, 8, '#B3E5FC', 1) + R_(14, -4, 4, 14, '#B3E5FC', 1) + C_(-10, 14, 4.5, '#263238') + C_(10, 14, 4.5, '#263238'); },
    '🚶': function () { return persona(0, '#1565C0', '#4E342E'); },
    '👨‍👩‍👧': function () { return persona(-9, '#1565C0', '#4E342E') + persona(5, '#C2185B', '#3E2723') + '<g transform="translate(15,6) scale(.65)">' + persona(0, '#F9A825', '#4E342E') + '</g>'; },
    '🧴': function () { return R_(-5, -6, 10, 24, '#B3E5FC', 4, ' stroke="#0277BD" stroke-width="1.6"') + R_(-3, -11, 6, 5, '#0277BD', 1) + R_(-5, 2, 10, 7, '#fff'); },
    '🛍️': function () { return P_('M-11,0 L11,0 L13,18 L-13,18 Z', '#F5F5F5', ' stroke="#90A4AE" stroke-width="1.6"') + T_('M-6,3 q0,-12 6,-6 q6,-6 6,6', '#90A4AE', 2); },
    '⛵': function () { return P_('M-17,9 L17,9 L11,18 L-11,18 Z', '#8D6E63') + T_('M0,9 v-28', '#5D4037', 2) + P_('M2,-18 L16,4 L2,4 Z', '#fff') + P_('M-2,-12 L-13,4 L-2,4 Z', '#EF5350'); },
    '🌍': function () { return C_(0, 0, 19, '#4FC3F7') + P_('M-13,-9 q9,-6 13,0 q-1,7 -8,6 q-1,8 -6,5 q-4,-5 1,-11 Z M2,4 q9,-4 11,2 q-2,9 -8,9 q-5,-3 -3,-11 Z M9,-13 q6,2 7,7 q-6,1 -7,-7 Z', '#66BB6A') + C_(0, 0, 19, 'none', ' stroke="#0277BD" stroke-width="1.4"'); },
    '🔥': function () { return P_('M0,-18 C12,-4 16,4 9,13 C4,19 -8,19 -11,11 C-15,2 -7,-2 -6,-9 C-1,-6 1,-3 1,1 C5,-4 4,-11 0,-18 Z', '#F4511E') + P_('M0,-1 C7,5 6,14 0,16 C-6,15 -7,7 0,-1 Z', '#FFCA28'); },
    '💨': function () { return C_(-9, 5, 8, '#B0BEC5') + C_(2, -1, 11, '#B0BEC5') + C_(12, 6, 7, '#B0BEC5') + R_(-12, 4, 28, 9, '#B0BEC5', 4) + C_(0, -3, 6, '#CFD8DC'); },
    '🏥': function () { return R_(-16, -10, 32, 28, '#FAFAFA', 2, ' stroke="#90A4AE"') + R_(-3, -7, 6, 16, '#E53935') + R_(-8, -2, 16, 6, '#E53935') + R_(-4, 11, 8, 7, '#546E7A'); },
    '🏫': function () { return R_(-17, -3, 34, 21, '#FFCC80', 1) + P_('M-19,-2 L0,-15 L19,-2 Z', '#8D6E63') + T_('M0,-15 v-8', '#5D4037', 1.6) + P_('M0,-23 L9,-20 L0,-17 Z', '#29B6F6') + R_(-4, 7, 8, 11, '#6D4C41') + R_(-13, 2, 6, 6, '#81D4FA') + R_(7, 2, 6, 6, '#81D4FA'); },
    '🌧️': function () { return C_(-9, -6, 8, '#90A4AE') + C_(2, -11, 11, '#78909C') + C_(12, -5, 7, '#90A4AE') + R_(-12, -8, 28, 9, '#90A4AE', 4) + T_('M-10,6 l-3,9 M0,6 l-3,9 M10,6 l-3,9', '#1E88E5', 2.4); },
    '🛣️': function () { return P_('M-9,-14 L9,-14 L21,18 L-21,18 Z', '#546E7A') + T_('M0,-10 v5 M0,1 v6 M0,13 v4', '#FFEB3B', 2.4); },
    '🕳️': function () { return E_(0, 10, 16, 8, '#607D8B') + E_(0, 10, 12, 5.6, '#263238') + T_('M-8,8 h16 M-9,12 h18', '#90A4AE', 1.6) + P_('M-12,6 q4,-9 10,-2 q-4,6 -10,2 Z', '#A1887F') + P_('M2,7 q7,-7 11,1 q-5,5 -11,-1 Z', '#8D6E63') + C_(2, 3, 3, '#C2552E'); },
    '🏚️': function () { return R_(-14, -3, 28, 21, '#D7CCC8') + P_('M-18,-2 L-2,-16 L4,-8 L7,-12 L18,-2 Z', '#8D6E63') + R_(-4, 6, 8, 12, '#5D4037') + T_('M6,-1 l4,6 l-4,4 l3,5', '#6D4C41', 1.6) + R_(-16, 12, 32, 6, '#64B5F6', 0, ' opacity=".75"'); },
    '🚜': function () { return R_(-10, -4, 20, 13, '#FBC02D', 2) + R_(-6, -15, 13, 11, '#B3E5FC', 2, ' stroke="#F57F17" stroke-width="2"') + C_(-9, 11, 7, '#263238') + C_(9, 13, 5, '#263238') + C_(-9, 11, 2.6, '#FFD54F') + T_('M10,0 h8 v8 h4', '#5D4037', 2.4); },
    '🚗': function () { return P_('M-18,11 L-18,3 L-10,1 L-5,-7 L8,-7 L14,1 L19,3 L19,11 Z', '#E53935') + P_('M-7,1 L-3,-4 L1,-4 L1,1 Z M4,-4 L7,-4 L11,1 L4,1 Z', '#B3E5FC') + C_(-10, 12, 4.6, '#263238') + C_(11, 12, 4.6, '#263238'); }
  };
  function dibujo(e, x, y, s) { if (!DIB[e]) return em(x, y, e, s); return '<g transform="translate(' + x + ',' + y + ') scale(' + (s / 34).toFixed(3) + ')">' + DIB[e]() + '</g>'; }

  function sol() { return C_(322, 34, 27, '#FFE48A', ' opacity=".45"') + C_(322, 34, 17, '#FFD43B'); }
  function nube(x, y, k) { return '<g transform="translate(' + x + ',' + y + ') scale(' + k + ')" opacity=".95">' + C_(0, 0, 11, '#fff') + C_(14, -6, 14, '#fff') + C_(29, 0, 10, '#fff') + R_(0, -2, 29, 13, '#fff', 6) + '</g>'; }
  function pasto(y) { var s = '', i; for (i = 0; i < 26; i++) { var x = 8 + (i * 53) % 348, yy = y + (i * 17) % 52; s += 'M' + x + ',' + yy + 'l-2,-6 M' + x + ',' + yy + 'v-7 M' + x + ',' + yy + 'l3,-5 '; } return T_(s, '#6A9C4A', 1.2); }
  function cielo(id, a, b) { return '<defs><linearGradient id="' + id + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="' + a + '"/><stop offset="1" stop-color="' + b + '"/></linearGradient></defs>' + R_(0, 0, 360, 230, 'url(#' + id + ')'); }
  function fondo(t, seco) { var s;
    if (t === 'barrio') { var ed = [[0, 70, 44, '#B7C9D6'], [46, 46, 34, '#A5B8C8'], [83, 82, 40, '#C9D6DF'], [126, 58, 30, '#A5B8C8'], [236, 66, 34, '#C9D6DF'], [273, 44, 38, '#A5B8C8'], [314, 74, 46, '#B7C9D6']];
      s = cielo('bioC1', '#9FD4F2', '#E8F6FC') + sol() + nube(150, 34, .9);
      ed.forEach(function (e) { s += R_(e[0], e[1], e[2], 140 - e[1], e[3], 2); for (var y = e[1] + 8; y < 126; y += 14) for (var x = e[0] + 6; x < e[0] + e[2] - 6; x += 12) s += R_(x, y, 6, 7, '#EAF4FA', 1); });
      s += R_(0, 132, 360, 62, '#D9D3C7') + T_('M0,150 h360 M0,172 h360 M40,132 l-14,62 M110,132 l-8,62 M180,132 v62 M250,132 l8,62 M320,132 l14,62', '#C6BFB1', 1) + R_(0, 194, 360, 6, '#B0A89A') + R_(0, 200, 360, 30, '#5F6B73') + T_('M10,216 h34 M80,216 h34 M150,216 h34 M220,216 h34 M290,216 h34', '#FFE066', 3); return s; }
    if (t === 'oceano') { s = cielo('bioC2', '#8ECDF5', '#EAF7FF') + sol() + nube(60, 38, 1) + nube(190, 22, .7) + R_(0, 96, 360, 134, '#2F8FB5') + R_(0, 96, 360, 24, '#5FB4D2') + R_(0, 160, 360, 70, '#22749B');
      var o = ''; for (var i = 0; i < 22; i++) { var x = 6 + (i * 71) % 340, y = 108 + (i * 29) % 112; o += 'M' + x + ',' + y + 'q8,-5 16,0 '; } return s + T_(o, 'rgba(255,255,255,.55)', 1.8) + P_('M0,96 q34,-16 66,0 Z', '#7DA36B'); }
    if (t === 'costa') { s = cielo('bioC6', '#8ECDF5', '#EAF7FF') + sol() + nube(60, 34, 1) + nube(196, 22, .7) + R_(0, 82, 360, 80, '#2F8FB5') + R_(0, 82, 360, 22, '#5FB4D2') + P_('M0,82 q34,-16 66,0 Z', '#7DA36B');
      var ol = ''; for (var q = 0; q < 14; q++) ol += 'M' + (8 + (q * 71) % 336) + ',' + (94 + (q * 23) % 46) + 'q8,-5 16,0 ';
      return s + T_(ol, 'rgba(255,255,255,.55)', 1.8) + P_('M0,148 C60,132 110,160 180,148 S300,136 360,150 L360,230 L0,230 Z', '#EBD39B') + T_('M0,149 C60,133 110,161 180,149 S300,137 360,151', '#fff', 3.5) + P_('M0,206 C90,192 190,224 360,200 L360,230 L0,230 Z', '#DDC084'); }
    if (t === 'sierra') { s = cielo('bioC3', '#A9D8F6', '#EEF8FF') + sol() + nube(160, 30, .8) + P_('M-20,118 L40,34 L78,86 L104,58 L170,122 Z', '#7F97A8') + P_('M25,55 L40,34 L55,55 L46,51 L40,60 L33,51 Z M94,70 L104,58 L115,70 L106,68 Z', '#fff') +
        P_('M110,122 Q190,66 262,100 T360,84 L360,230 L0,230 L0,104 Q60,96 110,122 Z', '#93BE76') + P_('M0,150 Q110,126 200,162 T360,170 L360,230 L0,230 Z', '#7FAE63') + pasto(150);
      if (!seco) s += P_('M38,78 C60,112 46,126 92,142 S168,150 196,178 S276,196 360,190 L360,214 C276,222 214,212 178,194 S108,166 76,156 S40,118 36,80 Z', '#5FB2D6') + T_('M84,144 q14,2 24,8 M186,178 q12,10 26,12 M286,202 h22', '#fff', 1.6); return s; }
    if (t === 'campo') { s = cielo('bioC4', '#A5D8F5', '#F1FAFF') + sol() + nube(120, 30, .9) + P_('M0,104 Q80,72 170,100 T360,88 L360,230 L0,230 Z', '#B9CC6E') + P_('M0,130 L150,108 L190,230 L0,230 Z', '#D9C66A') + P_('M150,108 L360,122 L360,230 L190,230 Z', '#A8C466') + T_('M10,230 L150,110 M56,230 L156,112 M104,230 L162,114 M220,230 L180,112 M276,230 L220,114 M340,230 L280,118', 'rgba(120,100,30,.28)', 2);
      if (!seco) s += P_('M-10,192 C60,166 130,212 206,192 S320,164 372,180 L372,206 C310,194 262,224 196,220 S64,198 -10,220 Z', '#5FB2D6') + T_('M40,198 q14,-5 28,0 M220,206 q14,-5 28,0', '#fff', 1.6); return s; }
    if (t === 'espacio') { s = R_(0, 0, 360, 230, '#14233F'); var st = ''; for (var k = 0; k < 46; k++) st += C_(6 + (k * 83) % 350, 6 + (k * 47) % 218, .7 + (k % 3) * .5, '#fff', ' opacity=".8"'); return s + st + C_(180, 120, 66, '#7FD4F8', ' opacity=".18"') + C_(326, 36, 16, '#FFD43B'); }
    s = cielo('bioC5', '#9ED6F3', '#EBF8FF') + sol() + nube(54, 34, .9) + nube(196, 26, .65) + P_('M0,96 Q60,52 130,92 T262,84 T360,76 L360,230 L0,230 Z', '#A9CF86') + P_('M0,118 Q90,98 180,128 T360,120 L360,230 L0,230 Z', '#8FBF6C') + pasto(128);
    if (!seco) s += P_('M-10,182 C60,154 120,208 196,186 S318,156 372,174 L372,214 C300,198 262,230 190,224 S66,196 -10,222 Z', '#D9C89A') + P_('M-10,188 C60,160 120,214 196,192 S318,162 372,180 L372,208 C300,194 262,224 190,218 S66,192 -10,216 Z', '#55ADD4') + T_('M26,198 q14,-6 28,0 M150,208 q12,-4 24,0 M296,188 q12,-5 24,0', '#fff', 1.8); return s; }
  function escenaSVG(tipo, objs, opt) { opt = opt || {};
    var s = fondo(tipo, opt.seco);
    objs.forEach(function (o, i) { if (o.oculto) return;
      s += '<g' + (o.t != null ? ' data-t="' + o.t + '" style="cursor:pointer"' : '') + (o.i != null ? ' data-i="' + o.i + '" style="cursor:pointer"' : '') + ' class="bio-obj' + (o.on ? ' bio-on' : '') + (o.apag ? ' bio-apag' : '') + '">' +
        '<ellipse cx="' + o.x + '" cy="' + (o.y + (o.s || 28) * .46) + '" rx="' + (o.s || 28) * .55 + '" ry="4" fill="#000" opacity=".14"/>' + (o.on ? ci(o.x, o.y, (o.s || 28) * .72, '#fff', '#C2552E') : ci(o.x, o.y, (o.s || 28) * .62, 'rgba(255,255,255,.001)')) + dibujo(o.e, o.x, o.y, (o.s || 28) * 1.3) +
        (o.n ? lab(o.x, Math.min(224, o.y + (o.s || 28) * .5 + 17), o.n, { s: 11.5, w: 800, halo: true }) : '') + '</g>'; });
    return '<div class="bio-escena">' + S(360, 230, s + (opt.extra || '')) + '</div>'; }

  // ========== 1) PAISAJE POR CAPAS ==========
  // p.caso = {fondo, nombre, natural:[[e,n,x,y]], social:[[e,n,x,y]], lazos:[[iNat,iSoc,texto]]}
  function capasSVG(c, verN, verS, lazo) { var objs = [], ex = '';
    c.natural.forEach(function (q, i) { objs.push({ e: q[0], n: verN ? q[1] : '', x: q[2], y: q[3], t: 'n' + i, apag: !verN }); });
    c.social.forEach(function (q, i) { objs.push({ e: q[0], n: q[1], x: q[2], y: q[3], t: 's' + i, oculto: !verS }); });
    if (lazo != null) c.lazos.slice(0, lazo + 1).forEach(function (L, k) { var a = c.natural[L[0]], b = c.social[L[1]]; ex += '<path d="M' + a[2] + ',' + a[3] + ' Q' + (a[2] + b[2]) / 2 + ',' + (Math.min(a[3], b[3]) - 34) + ' ' + b[2] + ',' + b[3] + '" fill="none" stroke="' + (k === lazo ? '#C2552E' : '#7a3fa0') + '" stroke-width="' + (k === lazo ? 4.5 : 2.5) + '" stroke-dasharray="7 5" class="bio-flujo"/>'; });
    return escenaSVG(c.fondo, objs, { extra: ex }); }
  M.bio_capas = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var c = p.caso;
    var P = [{ vis: capasSVG(c, true, false) + ficha('🌿', 'Capa natural', c.natural.map(function (q) { return q[1]; }).join(' · '), 'nat'), txt: 'Empezamos por lo que existiría aunque nadie viviera en ' + c.nombre + '.' },
      { vis: capasSVG(c, true, true) + ficha('🏘️', 'Capa social', c.social.map(function (q) { return q[1]; }).join(' · '), 'soc'), txt: 'Ahora se suma lo que las personas construyeron, usan o decidieron.' }];
    c.lazos.forEach(function (L, k) { P.push({ vis: capasSVG(c, true, true, k) + ficha('🔗', c.natural[L[0]][1] + ' ⇄ ' + c.social[L[1]][1], '', 'lazo'), txt: L[2] }); });
    var st = { n: true, s: true };
    function libre() { return '<div class="bio-ctl">' + btn('n', '🌿 Natural', st.n) + btn('s', '🏘️ Social', st.s) + '</div>' + capasSVG(c, st.n, st.s, st.n && st.s ? c.lazos.length - 1 : null) + ficha(st.n && st.s ? '🧩' : '🔍', st.n && st.s ? 'Las dos capas juntas: el ambiente' : st.n ? 'Solo lo natural' : st.s ? 'Solo lo social, sin su base' : 'Prendé una capa', ''); }
    P.push({ vis: libre(), txt: 'Probá: prendé y apagá cada capa. ¿Qué relaciones desaparecen cuando falta una?' });
    guia(el, P, function (e, z) { var b = e.target.closest('[data-bio]'); if (!b) return; var k = b.getAttribute('data-bio'); st[k] = !st[k]; P[P.length - 1].vis = libre(); z.innerHTML = P[P.length - 1].vis; }); } };
  prac('bio_capas', function (el, p, api) { var c = p.caso, u = {};
    tocar(el, api, function () { var k = rot(c.natural.length + c.social.length, u), nat = k < c.natural.length, q = nat ? c.natural[k] : c.social[k - c.natural.length];
      return { cons: (nat ? 'Capa natural' : 'Capa social') + ': tocá <b>' + q[1] + '</b> en el paisaje.', svg: capasSVG({ fondo: c.fondo, natural: c.natural.map(function (x) { return [x[0], '', x[2], x[3]]; }), social: c.social.map(function (x) { return [x[0], '', x[2], x[3]]; }), lazos: [] }, true, true), ok: (nat ? 'n' + k : 's' + (k - c.natural.length)), bien: '¡Bien! ' + q[1] + ' es parte de la capa ' + (nat ? 'natural' : 'social') + '.', ayuda: 'Buscá el dibujo que representa ' + q[1].toLowerCase() + '.' }; }); });

  // ========== 2) TELARAÑA DE CONSECUENCIAS ==========
  // p.caso = {titulo, nodos:[[e,n]], lazos:[[desde,hasta,'sube'|'baja',texto]]}  (el primero es el cambio inicial: nodo 0 sube)
  function redSVG(c, hasta, sel) { var n = c.nodos.length, P = c.nodos.map(function (q, i) { var a = -Math.PI / 2 + i * 2 * Math.PI / n; return [180 + 124 * Math.cos(a), 135 + 92 * Math.sin(a)]; }), s = rc(0, 0, 360, 278, '#F4FAF8', null, 14), on = {}, est = { 0: 'sube' };
    for (var i = 0; i < n; i++) s += '<path d="M180,135 L' + P[i][0] + ',' + P[i][1] + '" stroke="#DCEDE8" stroke-width="1.5"/>';
    c.lazos.slice(0, hasta).forEach(function (L, k) { var a = P[L[0]], b = P[L[1]], dx = b[0] - a[0], dy = b[1] - a[1], d = Math.hypot(dx, dy), x1 = a[0] + dx / d * 27, y1 = a[1] + dy / d * 27, x2 = b[0] - dx / d * 30, y2 = b[1] - dy / d * 30, col = L[2] === 'sube' ? '#C2552E' : '#2a7ab8';
      s += '<path d="M' + x1 + ',' + y1 + ' Q' + ((x1 + x2) / 2 + dy / d * 22) + ',' + ((y1 + y2) / 2 - dx / d * 22) + ' ' + x2 + ',' + y2 + '" fill="none" stroke="' + col + '" stroke-width="' + (k === hasta - 1 ? 4.5 : 2.5) + '" marker-end="url(#natfl)" class="' + (k === hasta - 1 ? 'bio-flujo' : '') + '"' + (k === hasta - 1 ? ' stroke-dasharray="8 5"' : '') + '/>'; on[L[0]] = on[L[1]] = true; est[L[1]] = L[2]; });
    c.nodos.forEach(function (q, i) { var x = P[i][0], y = P[i][1], act = i === 0 || on[i], col = est[i] === 'sube' ? '#C2552E' : est[i] === 'baja' ? '#2a7ab8' : '#9dbdb9';
      s += '<g data-t="' + i + '" style="cursor:pointer">' + ci(x, y, 24, act ? '#fff' : '#E7F1EE', sel === i ? '#7a3fa0' : col) + em(x, y, q[0], 24) + (act && est[i] ? ci(x + 20, y - 18, 10, col) + lab(x + 20, y - 13.5, est[i] === 'sube' ? '▲' : '▼', { s: 11, c: '#fff' }) : '') + multi(x, y + 37, q[1], 15, { s: 11.5, w: 800, halo: true }) + '</g>'; });
    return '<div class="bio-escena">' + S(360, 278, s) + '</div>'; }
  M.bio_red = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var c = p.caso;
    var P = [{ vis: redSVG(c, 0) + ficha(c.nodos[0][0], c.titulo, 'Todo empieza con un cambio'), txt: 'Partimos de una sola modificación. ¿Qué arrastra con ella?' }];
    c.lazos.forEach(function (L, k) { P.push({ vis: redSVG(c, k + 1) + ficha(c.nodos[L[1]][0], c.nodos[L[1]][1] + ': ' + (L[2] === 'sube' ? 'aumenta ▲' : 'disminuye ▼'), 'por ' + c.nodos[L[0]][1].toLowerCase()), txt: L[3] }); });
    function libre(i) { var sal = c.lazos.filter(function (L) { return L[0] === i; }).map(function (L) { return c.nodos[L[1]][1]; }), ent = c.lazos.filter(function (L) { return L[1] === i; }).map(function (L) { return c.nodos[L[0]][1]; });
      return redSVG(c, c.lazos.length, i) + ficha(c.nodos[i][0], c.nodos[i][1], 'Le llega de: ' + (ent.join(', ') || 'es el punto de partida') + ' · Afecta a: ' + (sal.join(', ') || 'nada más en este dibujo')); }
    P.push({ vis: libre(0), txt: 'Tocá cualquier círculo para ver de dónde le llega el efecto y hacia dónde sigue.' });
    guia(el, P, function (e, z) { var g = e.target.closest('[data-t]'); if (!g || !g.closest('svg')) return; if (z.parentNode.querySelector('.lb-pp-nav span').textContent.indexOf('Paso ' + P.length) !== 0) return; P[P.length - 1].vis = libre(+g.getAttribute('data-t')); z.innerHTML = P[P.length - 1].vis; }); } };
  prac('bio_red', function (el, p, api) { var c = p.caso, u = {};
    tocar(el, api, function () { var k = rot(c.lazos.length, u), L = c.lazos[k];
      return { cons: 'En «' + c.titulo + '»: tocá lo que <b>' + (L[2] === 'sube' ? 'aumenta' : 'disminuye') + '</b> a causa de <b>' + c.nodos[L[0]][1].toLowerCase() + '</b>.', svg: redSVG(c, 0), ok: L[1], bien: '¡Bien! ' + L[3], ayuda: 'Pensá qué cambia de manera directa, sin saltar eslabones.' }; }); });

  // ========== 3) ZOOM DE ESCALAS ==========
  // p.caso = {objeto, escalas:[[nombre, fondo, [[e,x,y,s]], queSeVe, quienActua]]}
  function escSVG(c, i) { var q = c.escalas[i], objs = q[2].map(function (o) { return { e: o[0], x: o[1], y: o[2], s: o[3] || 30 }; });
    var mapa = '<g>' + c.escalas.map(function (x, k) { var cx = 24 + k * 30; return ci(cx, 22, 11, k === i ? '#C2552E' : '#fff', '#253638') + lab(cx, 26, String(k + 1), { s: 11, c: k === i ? '#fff' : '#253638' }) + (k < c.escalas.length - 1 ? ln(cx + 11, 22, cx + 19, 22, '#253638', 2) : ''); }).join('') + '</g>';
    return escenaSVG(q[1], objs, { extra: mapa + rc(8, 40, 150, 26, '#fff', '#253638', 13) + lab(83, 58, '🔎 ' + q[0], { s: 13, w: 900 }) }); }
  M.bio_escalas = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var c = p.caso;
    function v(i, completo) { var q = c.escalas[i]; return escSVG(c, i) + ficha('👁️', q[3], '', 'nat') + (completo ? ficha('🤝', q[4], 'puede actuar', 'soc') : ''); }
    var P = []; c.escalas.forEach(function (q, i) { P.push({ vis: v(i, false), txt: (i ? 'Nos alejamos: escala <b>' + q[0] + '</b>.' : 'Empezamos cerca: escala <b>' + q[0] + '</b>.') + ' Seguimos el recorrido: ' + c.objeto + '.' }); P.push({ vis: v(i, true), txt: 'A esta distancia cambian los responsables posibles.' }); });
    var act = c.escalas.length - 1;
    function libre() { return '<div class="bio-ctl">' + c.escalas.map(function (q, i) { return btn(i, q[0], i === act); }).join('') + '</div>' + v(act, true); }
    P.push({ vis: libre(), txt: 'Saltá de una escala a otra y compará qué se ve y quién decide en cada una.' });
    guia(el, P, function (e, z) { var b = e.target.closest('[data-bio]'); if (!b) return; act = +b.getAttribute('data-bio'); P[P.length - 1].vis = libre(); z.innerHTML = P[P.length - 1].vis; }); } };
  prac('bio_escalas', function (el, p, api) { var c = p.caso, u = {};
    elegir(el, api, function () { var k = rot(c.escalas.length * 2, u), i = k % c.escalas.length, q = c.escalas[i], quien = k >= c.escalas.length;
      return { cons: quien ? '¿En qué escala puede actuar <b>' + q[4] + '</b>?' : '¿En qué escala se observa esto? <b>' + q[3] + '</b>', ops: c.escalas.map(function (x) { return x[0]; }), ok: q[0], bien: '¡Bien! Escala ' + q[0] + '.', ayuda: 'Pensá a qué distancia hay que mirar para ver eso.' }; }); });

  // ========== 4) MESA DE DECISIÓN ==========
  // p.caso = {lugar, opciones:[[e,nombre,gana,pierde]], actores:[[e,nombre,iOpcion,poder,porque]]}
  function votos(c, pod) { var t = c.opciones.map(function () { return 0; }); c.actores.forEach(function (a, i) { t[a[2]] += pod[i]; }); return t; }
  function gana(t) { var m = Math.max.apply(null, t), L = []; t.forEach(function (x, i) { if (x === m) L.push(i); }); return L.length === 1 ? L[0] : -1; }
  function mesaHTML(c, pod, n, res, mover) { var t = votos(c, pod), g = gana(t), top = Math.max(1, Math.max.apply(null, t));
    var s = '<div class="bio-mesa">' + c.actores.slice(0, n).map(function (a, i) { return '<div class="bio-actor"><i>' + a[0] + '</i><span><b>' + a[1] + '</b><small>quiere ' + c.opciones[a[2]][0] + ' ' + c.opciones[a[2]][1] + '</small><em>' + [1, 2, 3, 4, 5].map(function (k) { return '<u' + (k <= pod[i] ? ' class="on"' : '') + '></u>'; }).join('') + ' poder ' + pod[i] + '</em></span>' + (mover ? '<span class="bio-mm">' + btn('-' + i, '−') + btn('+' + i, '+') + '</span>' : '') + '</div>'; }).join('') + '</div>';
    if (res) s += '<div class="bio-barras">' + c.opciones.map(function (o, i) { return '<p><span>' + o[0] + ' ' + o[1] + '</span><i><u style="width:' + (t[i] / top * 100) + '%"' + (i === g ? ' class="gana"' : '') + '></u></i><b>' + t[i] + '</b></p>'; }).join('') + '</div>' +
      (g < 0 ? ficha('⚖️', 'Empate: hay que negociar', 'nadie puede imponerse solo', 'lazo') : ficha(c.opciones[g][0], 'Se decide: ' + c.opciones[g][1], 'Gana: ' + c.opciones[g][2] + ' · Pierde: ' + c.opciones[g][3], 'lazo'));
    return s; }
  M.bio_mesa = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var c = p.caso, base = c.actores.map(function (a) { return a[3]; }), pod = base.slice();
    var P = [{ vis: ficha('📍', c.lugar, 'Hay que decidir qué hacer') + '<div class="bio-opc">' + c.opciones.map(function (o) { return '<span><i>' + o[0] + '</i>' + o[1] + '</span>'; }).join('') + '</div>', txt: 'No todas las opciones pueden hacerse a la vez.' }];
    c.actores.forEach(function (a, i) { P.push({ vis: mesaHTML(c, base, i + 1, false), txt: a[4] }); });
    P.push({ vis: mesaHTML(c, base, c.actores.length, true), txt: 'Sumamos el peso de quienes apoyan cada opción. La cantidad de personas no alcanza: pesa la capacidad de influir.' });
    function libre() { return mesaHTML(c, pod, c.actores.length, true, true); }
    P.push({ vis: libre(), txt: 'Cambiá el poder de cada actor con + y −. ¿Qué tendría que pasar para que la decisión fuera otra?' });
    guia(el, P, function (e, z) { var b = e.target.closest('[data-bio]'); if (!b) return; var k = b.getAttribute('data-bio'), i = +k.slice(1); pod[i] = Math.max(0, Math.min(5, pod[i] + (k[0] === '+' ? 1 : -1))); P[P.length - 1].vis = libre(); z.innerHTML = P[P.length - 1].vis; }); } };
  prac('bio_mesa', function (el, p, api) { var c = p.caso;
    elegir(el, api, function () { var pod, g, n = 0; do { pod = c.actores.map(function () { return H.R(1, 5); }); g = gana(votos(c, pod)); } while (g < 0 && n++ < 40);
      return { cons: 'Con este reparto de poder, ¿qué se decide?', html: mesaHTML(c, pod, c.actores.length, false), ops: c.opciones.map(function (o) { return o[0] + ' ' + o[1]; }), ok: c.opciones[Math.max(0, g)][0] + ' ' + c.opciones[Math.max(0, g)][1], bien: '¡Bien! Reúne más poder a favor.', ayuda: 'Sumá el poder de quienes quieren lo mismo y compará.' }; }); });

  // ========== 5) LUPA SOBRE UNA ESCENA ==========
  // p.caso = {titulo, fondo, seco, puntos:[[e,nombre,x,y,pista,explicacion]]}
  function lupaSVG(c, sel, hasta, nombres) { return escenaSVG(c.fondo, c.puntos.map(function (q, i) { return { e: q[0], n: nombres && (i <= hasta) ? q[1] : '', x: q[2], y: q[3], i: i, t: i, on: i === sel }; }), { seco: c.seco }); }
  M.bio_lupa = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var c = p.caso;
    var P = [{ vis: lupaSVG(c, -1, -1, true) + ficha('🔎', c.titulo, c.puntos.length + ' detalles para mirar'), txt: 'Antes de opinar, recorremos la escena parte por parte.' }];
    c.puntos.forEach(function (q, i) { P.push({ vis: lupaSVG(c, i, i, true) + ficha(q[0], q[1], q[4]), txt: q[5] }); });
    var act = 0; function libre() { return lupaSVG(c, act, c.puntos.length, true) + ficha(c.puntos[act][0], c.puntos[act][1], c.puntos[act][5]); }
    P.push({ vis: libre(), txt: 'Volvé a tocar cada detalle y pensá cómo se conecta con los otros.' });
    guia(el, P, function (e, z) { var g = e.target.closest('[data-i]'); if (!g) return; if (z.parentNode.querySelector('.lb-pp-nav span').textContent.indexOf('Paso ' + P.length) !== 0) return; act = +g.getAttribute('data-i'); P[P.length - 1].vis = libre(); z.innerHTML = P[P.length - 1].vis; }); } };
  prac('bio_lupa', function (el, p, api) { var c = p.caso, u = {};
    tocar(el, api, function () { var i = rot(c.puntos.length, u), q = c.puntos[i];
      return { cons: 'Tocá en la escena lo que corresponde: <b>' + q[4] + '</b>', svg: lupaSVG(c, -1, -1, false), ok: i, bien: '¡Bien! ' + q[1] + '.', ayuda: 'Releé la pista y mirá qué dibujo la cumple.' }; }); });

  // ========== 6) COLUMNAS ==========
  // p.caso = {titulo, cols:[[e,nombre]], cartas:[[e,texto,col,porque]]}
  function colsHTML(c, n, nueva) { return '<div class="bio-cols" style="grid-template-columns:repeat(' + c.cols.length + ',1fr)">' + c.cols.map(function (col, j) { return '<div class="bio-col c' + j + '"><h5>' + col[0] + ' ' + col[1] + '</h5>' + c.cartas.slice(0, n).map(function (q, i) { return q[2] === j ? '<p class="' + (i === nueva ? 'nueva' : '') + '"><i>' + q[0] + '</i>' + q[1] + '</p>' : ''; }).join('') + '</div>'; }).join('') + '</div>'; }
  M.bio_columnas = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var c = p.caso;
    var P = [{ vis: ficha('🗂️', c.titulo, 'Cada tarjeta va a un solo lugar') + colsHTML(c, 0), txt: 'Antes de ubicar, miramos qué distingue a cada columna.' }];
    c.cartas.forEach(function (q, i) { P.push({ vis: ficha(q[0], q[1], '¿Dónde va?') + colsHTML(c, i), txt: 'Pensalo antes de avanzar.' }); P.push({ vis: colsHTML(c, i + 1, i), txt: q[3] }); });
    guia(el, P); } };
  prac('bio_columnas', function (el, p, api) { var c = p.caso, u = {};
    elegir(el, api, function () { var q = c.cartas[rot(c.cartas.length, u)];
      return { cons: '¿En qué columna va esta tarjeta?', html: ficha(q[0], q[1], ''), ops: c.cols.map(function (x) { return x[0] + ' ' + x[1]; }), ok: c.cols[q[2]][0] + ' ' + c.cols[q[2]][1], bien: '¡Bien! ' + q[3], ayuda: 'Compará la tarjeta con lo que define a cada columna.' }; }); });

  // ========== 7) MAPA QUE ARMA EL ALUMNO ==========
  // p.caso = {nombre, fijos:[[col,fil,e,n]], marcas:[[col,fil,iSimbolo,texto]], simbolos:[[e,n,color]]}  (grilla 6 x 5)
  var LET = 'ABCDEF';
  function mapaSVG(c, marcas, opt) { opt = opt || {}; var s = rc(0, 0, 360, 300, '#EAF4E4', null, 14), i, j;
    s += '<path d="M0,232 C70,212 120,262 200,240 S310,214 360,236" stroke="#7FC0DC" stroke-width="18" fill="none"/>' + rc(0, 138, 360, 12, '#D5CDBB') + rc(172, 0, 12, 300, '#D5CDBB');
    for (i = 0; i < 6; i++) { s += lab(34 + i * 58, 13, LET[i], { s: 11, c: '#5d7a75' }); for (j = 0; j < 5; j++) { s += '<rect data-t="' + LET[i] + (j + 1) + '" x="' + (8 + i * 58) + '" y="' + (18 + j * 55) + '" width="55" height="52" rx="7" fill="rgba(255,255,255,.18)" stroke="#B9D2C6" style="cursor:pointer"/>'; if (!i) s += lab(5, 48 + j * 55, String(j + 1), { s: 10, c: '#5d7a75', a: 'start' }); } }
    c.fijos.forEach(function (f) { var x = 35.5 + f[0] * 58, y = 40 + f[1] * 55; s += '<g pointer-events="none">' + dibujo(f[2], x, y - 4, 27) + lab(x, y + 22, f[3], { s: 9.5, halo: true }) + '</g>'; });
    marcas.forEach(function (m, k) { var x = 35.5 + m[0] * 58, y = 40 + m[1] * 55, q = c.simbolos[m[2]]; s += '<g pointer-events="none" class="' + (k === opt.nueva ? 'bio-on' : '') + '">' + ci(x + 14, y - 12, 15, '#fff', q[2]) + em(x + 14, y - 12, q[0], 17) + '</g>'; });
    return '<div class="bio-escena">' + S(360, 300, s) + '</div>'; }
  function refe(c, marcas) { var u = {}; marcas.forEach(function (m) { u[m[2]] = (u[m[2]] || 0) + 1; }); return '<div class="bio-ref"><b>Referencias</b>' + Object.keys(u).map(function (i) { var q = c.simbolos[i]; return '<span style="border-color:' + q[2] + '">' + q[0] + ' ' + q[1] + ' × ' + u[i] + '</span>'; }).join('') + (Object.keys(u).length ? '' : '<span>todavía vacías</span>') + '</div>'; }
  M.bio_mapa = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var c = p.caso;
    var P = [{ vis: mapaSVG(c, []) + refe(c, []), txt: 'Este es el plano base de ' + c.nombre + ': calles, curso de agua y lugares conocidos. La grilla permite decir dónde está cada cosa.' }];
    c.marcas.forEach(function (m, k) { var L = c.marcas.slice(0, k + 1); P.push({ vis: mapaSVG(c, L, { nueva: k }) + refe(c, L), txt: '<b>' + LET[m[0]] + (m[1] + 1) + '</b>: ' + m[3] }); });
    var mias = c.marcas.slice(), sim = 0;
    function libre() { return '<div class="bio-ctl">' + c.simbolos.map(function (q, i) { return btn(i, q[0] + ' ' + q[1], i === sim); }).join('') + '</div>' + mapaSVG(c, mias) + refe(c, mias); }
    P.push({ vis: libre(), txt: 'Armá el tuyo: elegí un símbolo y tocá una casilla. Tocá otra vez para sacarlo. Mirá cómo cambian las referencias.' });
    guia(el, P, function (e, z) { if (z.parentNode.querySelector('.lb-pp-nav span').textContent.indexOf('Paso ' + P.length) !== 0) return; var b = e.target.closest('[data-bio]'), t = e.target.closest('[data-t]');
      if (b) sim = +b.getAttribute('data-bio'); else if (t) { var k = t.getAttribute('data-t'), co = LET.indexOf(k[0]), fi = +k.slice(1) - 1, ya = -1; mias.forEach(function (m, i) { if (m[0] === co && m[1] === fi) ya = i; }); if (ya >= 0) mias.splice(ya, 1); else mias.push([co, fi, sim, '']); } else return;
      P[P.length - 1].vis = libre(); z.innerHTML = P[P.length - 1].vis; }); } };
  prac('bio_mapa', function (el, p, api) { var c = p.caso, u = {};
    tocar(el, api, function () { var m = c.marcas[rot(c.marcas.length, u)], q = c.simbolos[m[2]], mismos = c.marcas.filter(function (x) { return x[2] === m[2]; }).length;
      return { cons: mismos > 1 ? 'Usá las referencias y la grilla: tocá la casilla <b>' + LET[m[0]] + (m[1] + 1) + '</b>, donde figura ' + q[1].toLowerCase() + '.' : 'Usá las referencias: tocá la casilla donde hay <b>' + q[1].toLowerCase() + '</b>.', svg: mapaSVG(c, c.marcas), pie: refe(c, c.marcas), ok: LET[m[0]] + (m[1] + 1), bien: '¡Bien! ' + m[3], ayuda: 'Buscá el símbolo ' + q[0] + ' y leé la columna y la fila.' }; }); });

  // ========== 8) ESTACIÓN DE OBSERVACIÓN ==========
  // p.caso = {que:'agua'|'suelo'|'aire', muestras:[[nombre,valor0a3]], registro:[texto por muestra], inferencia, comoConfirmar}
  function muestra(que, x, v, activo, nombre) { var s = '', i; if (que === 'agua') { s += rc(x - 34, 40, 68, 92, '#fff', '#253638', 10) + rc(x - 32, 56, 64, 74, ['#D5F0FA', '#C6E4D9', '#C9B98C', '#9C8458'][v], null, 8);
        s += '<g opacity="' + [1, .65, .35, .08][v] + '">' + lab(x, 100, 'ABC', { s: 19, w: 900 }) + '</g>'; for (i = 0; i < v * 8; i++) s += ci(x - 27 + ((i * 37 + v * 11) % 55), 62 + ((i * i * 13 + i * 29) % 64), 1.3 + (i % 3) * .7, '#6D5A33'); }
      if (que === 'suelo') { s += rc(x - 34, 40, 68, 92, '#fff', '#253638', 10) + rc(x - 32, 82, 64, 48, ['#7A5232', '#8D6B45', '#B79A70', '#A8A29A'][v], null, 6); var agua = [4, 14, 24, 34][v]; s += rc(x - 32, 82 - agua, 64, agua, '#8FD0EA') + em(x, 56 - (v > 2 ? 4 : 0), '💧', 20); for (i = 0; i < (3 - v) * 5; i++) s += ci(x - 24 + (i * 19) % 50, 90 + (i * 13) % 36, 2.4, '#3D2A17'); }
      if (que === 'aire') { s += rc(x - 34, 40, 68, 92, '#fff', '#253638', 6) + rc(x - 24, 56, 48, 60, '#FDFDF8', '#B0BEC5', 2); for (i = 0; i < v * v * 8 + v * 3; i++) s += ci(x - 20 + (i * 17) % 40, 60 + (i * 29) % 52, 1.6 + (i % 3) * .5, '#37474F'); s += rc(x - 14, 34, 28, 10, '#FFE082', null, 3); }
      return '<g>' + (activo ? rc(x - 42, 32, 84, 122, 'none', '#C2552E', 14) : '') + s + lab(x, 148, nombre, { s: 12, w: 900 }) + '</g>'; }
  function estSVG(c, act) { var n = c.muestras.length, s = rc(0, 0, 360, 170, '#F4FAF8', null, 14) + rc(12, 132, 336, 4, '#A1887F'); c.muestras.forEach(function (m, i) { s += muestra(c.que, 360 / n * (i + .5), m[1], i === act, m[0]); }); return '<div class="bio-escena">' + S(360, 170, s) + '</div>'; }
  function libreta(c, n) { return '<div class="bio-libreta"><b>📝 Registro: solo lo que se ve</b>' + c.registro.slice(0, n).map(function (r, i) { return '<p><em>' + c.muestras[i][0] + '</em>' + r + '</p>'; }).join('') + '</div>'; }
  M.bio_estacion = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var c = p.caso;
    var P = [{ vis: estSVG(c, -1) + libreta(c, 0), txt: c.metodo }];
    c.registro.forEach(function (r, i) { P.push({ vis: estSVG(c, i) + libreta(c, i), txt: 'Miramos la muestra <b>' + c.muestras[i][0] + '</b> antes de escribir.' }); P.push({ vis: estSVG(c, i) + libreta(c, i + 1), txt: 'Anotamos una descripción que otra persona podría comprobar.' }); });
    P.push({ vis: estSVG(c, -1) + libreta(c, c.registro.length) + ficha('🤔', c.inferencia, 'esto es una suposición', 'lazo'), txt: 'Una explicación posible todavía no es un dato.' });
    P.push({ vis: estSVG(c, -1) + ficha('🤔', c.inferencia, 'suposición', 'lazo') + ficha('✅', c.confirmar, 'cómo confirmarlo', 'nat'), txt: 'Para afirmarlo hace falta otra prueba o consultar a quien sepa.' });
    guia(el, P); } };
  prac('bio_estacion', function (el, p, api) { var c = p.caso, u = {};
    elegir(el, api, function () { var k = rot(c.registro.length + 2, u), obs = k < c.registro.length, t = obs ? c.muestras[k][0] + ': ' + c.registro[k] : k === c.registro.length ? c.inferencia : c.otraInferencia;
      return { cons: '¿Esta frase es algo que se ve o algo que se supone?', html: estSVG(c, obs ? k : -1) + ficha('💬', t, ''), ops: ['👁️ Se observa', '🤔 Se supone'], ok: obs ? '👁️ Se observa' : '🤔 Se supone', ayuda: 'Preguntate si alcanza con mirar la muestra para afirmarlo.' }; }); });

  // ========== 9) ENTREVISTA ==========
  // p.caso = {persona:[e,nombre], tema, preguntas:[[texto,tipo('abierta'|'cerrada'|'inducida'),respuesta,[datos obtenidos]]]}
  var TIPOQ = { abierta: ['🟢', 'abierta: invita a contar'], cerrada: ['🟡', 'cerrada: se contesta con poco'], inducida: ['🔴', 'inducida: empuja la respuesta'] };
  function chat(c, lista, tipo) { return '<div class="bio-chat"><header><i>' + c.persona[0] + '</i><b>' + c.persona[1] + '</b><small>' + c.tema + '</small></header>' + lista.map(function (i) { var q = c.preguntas[i]; return '<p class="yo">' + q[0] + '</p>' + (tipo ? '<p class="et">' + TIPOQ[q[1]][0] + ' ' + TIPOQ[q[1]][1] + '</p>' : '') + '<p class="el">' + q[2] + '</p>'; }).join('') + '</div>'; }
  function datosH(c, lista) { var d = []; lista.forEach(function (i) { (c.preguntas[i][3] || []).forEach(function (x) { if (d.indexOf(x) < 0) d.push(x); }); }); var tot = 0; c.preguntas.forEach(function (q) { tot += (q[3] || []).length; });
    return '<div class="bio-libreta"><b>📝 Datos conseguidos: ' + d.length + ' de ' + tot + '</b><i class="bio-medidor"><u style="width:' + (tot ? d.length / tot * 100 : 0) + '%"></u></i>' + d.map(function (x) { return '<p>• ' + x + '</p>'; }).join('') + '</div>'; }
  M.bio_entrevista = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var c = p.caso;
    var P = [{ vis: chat(c, []) + ficha('🎙️', c.consigna, 'antes de empezar: presentarse y pedir permiso'), txt: 'Una entrevista se prepara: se explica para qué es y se pregunta si se puede anotar.' }];
    c.preguntas.forEach(function (q, i) { P.push({ vis: chat(c, [i]), txt: 'Probamos esta pregunta. Fijate cuánto cuenta la respuesta.' }); P.push({ vis: chat(c, [i], true) + datosH(c, [i]), txt: c.comentarios[i] }); });
    var hechas = [];
    function libre() { return '<div class="bio-preg">' + c.preguntas.map(function (q, i) { return btn(i, q[0], hechas.indexOf(i) >= 0); }).join('') + '</div>' + chat(c, hechas, true) + datosH(c, hechas); }
    P.push({ vis: libre(), txt: 'Hacé tu entrevista: elegí preguntas y mirá cuántos datos juntás.' });
    guia(el, P, function (e, z) { var b = e.target.closest('[data-bio]'); if (!b) return; var i = +b.getAttribute('data-bio'), k = hechas.indexOf(i); if (k >= 0) hechas.splice(k, 1); else hechas.push(i); P[P.length - 1].vis = libre(); z.innerHTML = P[P.length - 1].vis; }); } };
  prac('bio_entrevista', function (el, p, api) { var c = p.caso, u = {};
    elegir(el, api, function () { var q = c.preguntas[rot(c.preguntas.length, u)];
      return { cons: '¿Qué tipo de pregunta es?', html: ficha('🎙️', '«' + q[0] + '»', ''), ops: ['🟢 abierta', '🟡 cerrada', '🔴 inducida'], ok: TIPOQ[q[1]][0] + ' ' + q[1], bien: '¡Bien! Es ' + TIPOQ[q[1]][1] + '.', ayuda: 'Mirá si deja contar, si se contesta con una palabra o si ya sugiere la respuesta.' }; }); });

  // ========== 10) CORTINA DEL TIEMPO ==========
  // p.caso = {fondo, lugar, epocas:[[año/rótulo,[[e,n,x,y,s]], recuerdo]], cambios:[[iEpoca, texto]]}
  function epoca(c, i, mudo, der) { return escenaSVG(c.fondo, c.epocas[i][1].map(function (o) { return { e: o[0], n: mudo ? '' : o[1], x: o[2], y: o[3], s: o[4] || 28, t: o[1] }; }), { extra: rc(der ? 234 : 8, 8, 118, 26, '#fff', '#253638', 13) + lab(der ? 293 : 67, 26, '🕰️ ' + c.epocas[i][0], { s: 13, w: 900 }) }); }
  function cortina(c, a, b, pct) { return '<div class="bio-cortina"><div class="abajo">' + epoca(c, b, false, true) + '</div><div class="arriba" style="clip-path:inset(0 ' + (100 - pct) + '% 0 0)">' + epoca(c, a) + '</div><i style="left:' + pct + '%"></i></div>'; }
  M.bio_cortina = { tipo: 'ejemplo', pasos: true, render: function (el, p) { var c = p.caso, n = c.epocas.length;
    var P = [{ vis: epoca(c, 0) + ficha('👵', '«' + c.epocas[0][2] + '»', 'un recuerdo', 'soc'), txt: 'Partimos de la imagen más antigua de ' + c.lugar + '.' }];
    for (var i = 1; i < n; i++) { P.push({ vis: cortina(c, i - 1, i, 50) + ficha('🔀', 'Izquierda: ' + c.epocas[i - 1][0] + ' · Derecha: ' + c.epocas[i][0], ''), txt: 'Miramos el mismo punto en dos momentos, mitad y mitad.' }); P.push({ vis: epoca(c, i) + ficha('👵', '«' + c.epocas[i][2] + '»', 'un recuerdo', 'soc'), txt: c.cambios[i - 1] }); }
    var pct = 50; function libre() { return cortina(c, 0, n - 1, pct) + '<input type="range" class="bio-range" min="0" max="100" value="' + pct + '" aria-label="Mover la cortina">'; }
    P.push({ vis: libre(), txt: 'Deslizá la cortina entre la imagen más vieja y la actual. Contá qué desapareció, qué apareció y qué sigue.' });
    guia(el, P); el.addEventListener('input', function (e) { if (!e.target.classList.contains('bio-range')) return; var box = e.target.parentNode, w = box.querySelector('.arriba'), bar = box.querySelector('.bio-cortina > i'); pct = +e.target.value; w.style.clipPath = 'inset(0 ' + (100 - pct) + '% 0 0)'; bar.style.left = pct + '%'; }); } };
  prac('bio_cortina', function (el, p, api) { var c = p.caso, u = {}, ult = c.epocas.length - 1;
    var A = c.epocas[0][1].map(function (o) { return o[1]; }), Z = c.epocas[ult][1].map(function (o) { return o[1]; });
    var Q = A.filter(function (x) { return Z.indexOf(x) < 0; }).map(function (x) { return [x, 'Desapareció']; }).concat(Z.filter(function (x) { return A.indexOf(x) < 0; }).map(function (x) { return [x, 'Apareció']; }), A.filter(function (x) { return Z.indexOf(x) >= 0; }).map(function (x) { return [x, 'Sigue estando']; }));
    elegir(el, api, function () { var q = Q[rot(Q.length, u)];
      return { cons: 'Entre ' + c.epocas[0][0] + ' y ' + c.epocas[ult][0] + ': ¿qué pasó con <b>' + q[0].toLowerCase() + '</b>?', html: '<div class="bio-par">' + epoca(c, 0) + epoca(c, ult) + '</div>', ops: ['Desapareció', 'Apareció', 'Sigue estando'], ok: q[1], ayuda: 'Buscalo en las dos imágenes.' }; }); });

  // ---------- estilos ----------
  var css = document.createElement('style');
  css.textContent = '.bio-escena{border-radius:16px;overflow:hidden;box-shadow:0 3px 14px rgba(20,60,60,.14);margin:6px 0}.bio-escena svg{display:block;width:100%;height:auto;max-height:340px}' +
    '.bio-obj{transition:opacity .35s}.bio-apag{opacity:.18}.bio-on{animation:bioPop .5s ease}@keyframes bioPop{0%{opacity:.2}100%{opacity:1}}.bio-flujo{animation:bioFl 1.1s linear infinite}@keyframes bioFl{to{stroke-dashoffset:-26}}' +
    '.bio-ficha{display:flex;gap:10px;align-items:center;background:#fff;border:2px solid #D7F0E9;border-left:7px solid #087E83;border-radius:12px;padding:8px 12px;margin:6px 0;text-align:left}.bio-ficha i{font-style:normal;font-size:26px}.bio-ficha b{display:block;font-size:14.5px}.bio-ficha small{display:block;font-size:12.5px;color:#546e6a}.bio-ficha.nat{border-left-color:#3c8d2f}.bio-ficha.soc{border-left-color:#C2552E}.bio-ficha.lazo{border-left-color:#7a3fa0}' +
    '.bio-ctl{display:flex;gap:6px;flex-wrap:wrap;justify-content:center;margin:4px 0}.bio-ctl .lb-chip.on,.bio-preg .lb-chip.on{background:#087E83;color:#fff}' +
    '.bio-mesa{display:flex;flex-direction:column;gap:6px}.bio-actor{display:flex;align-items:center;gap:10px;background:#FFF8EC;border-radius:12px;padding:7px 10px;text-align:left}.bio-actor>i{font-style:normal;font-size:28px}.bio-actor>span{flex:1}.bio-actor b{display:block;font-size:14px}.bio-actor small{display:block;font-size:12px;color:#6d5f4a}.bio-actor em{font-style:normal;font-size:11.5px;display:flex;gap:3px;align-items:center}.bio-actor u{display:inline-block;width:13px;height:8px;border-radius:2px;background:#E7DCC6;text-decoration:none}.bio-actor u.on{background:#C2552E}.bio-actor .bio-mm{flex:0;display:flex;gap:4px}' +
    '.bio-opc{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin:8px 0}.bio-opc span{background:#fff;border:2px dashed #087E83;border-radius:14px;padding:10px 12px;font-weight:700;font-size:13px}.bio-opc i{display:block;font-style:normal;font-size:30px}' +
    '.bio-barras p{display:flex;align-items:center;gap:8px;margin:5px 0;font-size:12.5px;text-align:left}.bio-barras span{width:42%}.bio-barras i{flex:1;background:#EDF4F2;border-radius:6px;height:12px;overflow:hidden}.bio-barras u{display:block;height:100%;background:#9dbdb9;text-decoration:none;transition:width .4s}.bio-barras u.gana{background:#7a3fa0}' +
    '.bio-cols{display:grid;gap:6px;margin:6px 0}.bio-col{border-radius:12px;background:#F4FAF8;padding:6px;min-height:90px}.bio-col h5{margin:0 0 6px;font-size:12.5px;text-align:center}.bio-col p{background:#fff;border-radius:9px;box-shadow:0 2px 6px rgba(20,60,60,.12);padding:6px;margin:5px 0;font-size:11.5px;line-height:1.25}.bio-col p i{display:block;font-style:normal;font-size:19px}.bio-col p.nueva{outline:3px solid #C2552E;animation:bioPop .5s ease}.bio-col.c0 h5{color:#3c8d2f}.bio-col.c1 h5{color:#C2552E}.bio-col.c2 h5{color:#7a3fa0}' +
    '.bio-ref{display:flex;flex-wrap:wrap;gap:5px;justify-content:center;font-size:12px;margin:4px 0}.bio-ref b{width:100%;text-align:center}.bio-ref span{border:2px solid #9dbdb9;border-radius:20px;padding:2px 9px;background:#fff}' +
    '.bio-libreta{background:#FFFDF2 repeating-linear-gradient(#FFFDF2,#FFFDF2 23px,#E9E2C4 24px);border-radius:10px;padding:8px 12px;text-align:left;font-size:13px;margin:6px 0;box-shadow:0 2px 8px rgba(20,60,60,.1)}.bio-libreta p{margin:4px 0;line-height:1.35}.bio-libreta em{font-style:normal;font-weight:800;margin-right:6px}.bio-medidor{display:block;height:9px;background:#E9E2C4;border-radius:6px;overflow:hidden;margin:4px 0}.bio-medidor u{display:block;height:100%;background:#3c8d2f;transition:width .4s}' +
    '.bio-chat{background:#EAF4F1;border-radius:14px;padding:8px;margin:6px 0;text-align:left}.bio-chat header{display:flex;gap:8px;align-items:center;font-size:13px}.bio-chat header i{font-style:normal;font-size:28px}.bio-chat header small{color:#546e6a}.bio-chat p{border-radius:12px;padding:7px 10px;margin:5px 0;font-size:13px;max-width:86%}.bio-chat p.yo{background:#087E83;color:#fff;margin-left:auto}.bio-chat p.el{background:#fff}.bio-chat p.et{margin:0 0 0 auto;padding:0 4px;font-size:11.5px;background:none}.bio-preg{display:flex;flex-direction:column;gap:5px}' +
    '.bio-cortina{position:relative}.bio-cortina .arriba{position:absolute;inset:0}.bio-cortina>i{position:absolute;top:6px;bottom:6px;width:4px;margin-left:-2px;background:#fff;box-shadow:0 0 6px rgba(0,0,0,.45);border-radius:3px}.bio-range{width:100%}.bio-par{display:grid;grid-template-columns:1fr 1fr;gap:6px}';
  document.head.appendChild(css);
})();
