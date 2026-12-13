/* PLANTILLAS · BIENESTAR (ambiente): escenas ilustradas propias. Los dibujos son los mismos del banco de la lección
   (js/leccion-banco-bienestar.js, sección de ilustraciones). */
(function () {
  var w = W, C = w.C;
  function em(x, y, e, s) { return '<text x="' + x + '" y="' + y + '" text-anchor="middle" dominant-baseline="central" font-size="' + s + '">' + e + '</text>'; }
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

  var K = 2.55, PW = 360 * K, PH = 230 * K, PX = 170, PY = 352;
  // lienzo recortado y redondeado con el paisaje
  function lienzo(g, fondoTipo, x, y, k) {
    var marco = w.pieza(g, x + 360 * k / 2, y + 230 * k / 2);
    w.caja(marco, 0, 0, 360 * k + 16, 230 * k + 16, '#0c292b', C.aqua, 30, 6);
    var s = w.el('svg', { x: -360 * k / 2, y: -230 * k / 2, width: 360 * k, height: 230 * k, viewBox: '0 0 360 230' }, marco);
    var f = w.el('g', {}, s); if (fondoTipo) f.innerHTML = fondo(fondoTipo); return { marco: marco, svg: s, fondo: f };
  }
  function objeto(svg, o) { // o = [emoji, nombre, x, y, tamaño]  (o [emoji, x, y, tamaño] sin nombre)
    if (typeof o[1] === 'number') o = [o[0], '', o[1], o[2], o[3]];
    var t = w.el('g', { transform: 'translate(' + o[2] + ' ' + o[3] + ')' }, svg), i = w.el('g', { 'data-c': 1, opacity: 0 }, t), s = o[4] || 36;
    i.innerHTML = '<ellipse cx="0" cy="' + (s * .52) + '" rx="' + (s * .5) + '" ry="3.5" fill="#000" opacity=".16"/>' + dibujo(o[0], 0, 0, s);
    if (o[1]) { var n = w.el('text', { x: 0, y: Math.min(s * .52 + 13, 224 - o[3]), 'text-anchor': 'middle', 'font-size': 12, 'font-weight': 800, fill: '#13292b', style: 'paint-order:stroke;stroke:#fff;stroke-width:4px;stroke-linejoin:round' }, i); n.textContent = o[1]; }
    return i;
  }
  function ficha(g, x, y, ancho, alto, emoji, titulo, texto, color) {
    var p = w.pieza(g, x, y); w.tarjeta(p, 0, 0, ancho, alto, color || C.aqua);
    var tx = emoji ? 40 : 0, tw = ancho - (emoji ? 150 : 60);
    if (emoji) w.emoji(p, -ancho / 2 + 62, 0, emoji, 60);
    if (texto) { w.multi(p, tx, -alto / 2 + 32, titulo, 32, C.sol, tw); w.multi(p, tx, Math.min(24, alto * .17), texto, 29, C.txt, tw + 30); } else w.multi(p, tx, 0, titulo, 33, C.txt, tw);
    return p;
  }

  // paisaje: un escenario ilustrado que se puebla de a un elemento, con su explicación al costado.
  // {titulo, fondo, items:[{o:[emoji,nombre,x,y,s], cab, txt}]} · frases: 1 + items
  T.paisaje = { n: function (d) { return 1 + d.items.length; }, armar: function (g, tl, B, d) {
    var ti = w.titulo(g, d.titulo), L = lienzo(g, d.fondo, PX, PY, K), n = d.items.length, gap = Math.min(158, 590 / n);
    B(0); w.IN(tl, ti, 0); w.IN(tl, L.marco, '<.1', { scale: .94 });
    d.items.forEach(function (it, i) { var o = objeto(L.svg, it.o), f = ficha(g, 1435, PY + PH / 2 + (i - (n - 1) / 2) * gap, 620, gap - 16, null, it.cab, it.txt, w.PAL[i % w.PAL.length]);
      B(i + 1); w.IN(tl, o, 0, { y: -18, scale: .6 }); w.IN(tl, f, '<', { x: 80, y: 0 }); });
  } };

  // capasvivas: el mismo lugar, primero su capa natural, después la social, después las relaciones.
  // {titulo, fondo, natural:[[e,n,x,y]], social:[[e,n,x,y]], lazos:[[iNat,iSoc]], juntas} · 4 frases
  T.capasvivas = { n: function () { return 4; }, armar: function (g, tl, B, d) {
    var ti = w.titulo(g, d.titulo), L = lienzo(g, d.fondo, PX, PY, K);
    var lz = w.el('g', {}, L.svg), N = d.natural.map(function (o) { return objeto(L.svg, o); }), S = d.social.map(function (o) { return objeto(L.svg, o); });
    var cn = ficha(g, 1435, 440, 620, 150, '🌿', 'Capa natural', d.natural.map(function (o) { return o[1]; }).join(', '), C.verde);
    var cs = ficha(g, 1435, 640, 620, 150, '🏘️', 'Capa social', d.social.map(function (o) { return o[1]; }).join(', '), C.coral);
    var ca = ficha(g, 1435, 840, 620, 150, '🔗', 'Ambiente', d.juntas, C.lila);
    var flechas = d.lazos.map(function (l) { var a = d.natural[l[0]], b = d.social[l[1]]; var t = w.el('g', {}, lz), i = w.el('g', { 'data-c': 1, opacity: 0 }, t);
      w.el('path', { d: 'M' + a[2] + ',' + a[3] + ' Q' + (a[2] + b[2]) / 2 + ',' + (Math.min(a[3], b[3]) - 40) + ' ' + b[2] + ',' + b[3], fill: 'none', stroke: '#c0392b', 'stroke-width': 3.5, 'stroke-dasharray': '8 5', 'stroke-linecap': 'round' }, i); return i; });
    B(0); w.IN(tl, ti, 0); w.IN(tl, L.marco, '<.1', { scale: .94 });
    B(1); N.forEach(function (o, i) { w.IN(tl, o, i ? '<.18' : 0, { y: -18, scale: .6 }); }); w.IN(tl, cn, '<', { x: 80, y: 0 });
    B(2); S.forEach(function (o, i) { w.IN(tl, o, i ? '<.18' : 0, { y: -18, scale: .6 }); }); w.IN(tl, cs, '<', { x: 80, y: 0 });
    B(3); flechas.forEach(function (f, i) { w.IN(tl, f, i ? '<.3' : 0, { y: 0, scale: 1 }); }); w.IN(tl, ca, '<', { x: 80, y: 0 });
  } };

  // telarana: un cambio y las consecuencias que arrastra, con flechas que suben o bajan.
  // {titulo, nodos:[[emoji,nombre]], lazos:[[desde,hasta,'sube'|'baja']]} · frases: 1 + lazos
  T.telarana = { n: function (d) { return 1 + d.lazos.length; }, armar: function (g, tl, B, d) {
    var ti = w.titulo(g, d.titulo), n = d.nodos.length, P = d.nodos.map(function (q, i) { var a = -Math.PI / 2 + i * 2 * Math.PI / n; return [960 + 560 * Math.cos(a), 650 + 215 * Math.sin(a)]; });
    var capa = w.el('g', {}, g);
    var nodos = d.nodos.map(function (q, i) { var p = w.pieza(g, P[i][0], P[i][1]); w.tarjeta(p, 0, 0, 330, 126, i ? C.linea : C.sol); var h = w.el('g', { transform: 'translate(-112 0) scale(2)' }, p); h.innerHTML = C_(0, 0, 25, '#fff') + dibujo(q[0], 0, 0, 30); w.multi(p, 46, 0, q[1], 31, C.txt, 205);
      var s = w.pieza(g, P[i][0] + 150, P[i][1] - 58); return { p: p, s: s }; });
    B(0); w.IN(tl, ti, 0); w.IN(tl, nodos[0].p, '<.2', { scale: .7 });
    var visto = { 0: 1 };
    d.lazos.forEach(function (l, k) { var a = P[l[0]], b = P[l[1]], dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L, sube = l[2] === 'sube', col = sube ? C.coral : C.azul;
      var cortar = function (ux_, uy_) { return Math.min(175 / Math.max(.001, Math.abs(ux_)), 75 / Math.max(.001, Math.abs(uy_))); };
      var r = cortar(ux, uy), f = w.flecha(capa, a[0] + ux * r, a[1] + uy * r, b[0] - ux * r, b[1] - uy * r, col, 9);
      var et = w.chip(g, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 74, 56, sube ? '▲' : '▼', { fill: col, stroke: '#fff', color: '#06282a', size: 30 });
      B(k + 1); w.dibujarFlecha(tl, f, 0); w.IN(tl, et, '<.2', { scale: .4 }); if (!visto[l[1]]) { visto[l[1]] = 1; w.IN(tl, nodos[l[1]].p, '>-.1', { scale: .7 }); } else w.pop(tl, nodos[l[1]].p, '>'); });
  } };

  // escalazoom: el mismo problema visto cada vez desde más lejos (entra un paisaje nuevo con zoom).
  // {titulo, escalas:[{nombre, fondo, objetos:[[e,n,x,y,s]], ve, actua}]} · frases: una por escala
  T.escalazoom = { n: function (d) { return d.escalas.length; }, armar: function (g, tl, B, d) {
    var ti = w.titulo(g, d.titulo), n = d.escalas.length, prev = null;
    var pasos = d.escalas.map(function (e, i) { var p = w.pieza(g, 320 + i * 1280 / (n - 1), 910); w.tarjeta(p, 0, 0, 300, 66, C.linea, false); w.txt(p, 0, 2, (i + 1) + ' · ' + e.nombre, 30, C.txt); return p; });
    var capas = w.el('g', {}, g);
    d.escalas.forEach(function (e, i) { var L = lienzo(capas, e.fondo, PX, 345, 2.25); var objs = e.objetos.map(function (o) { return objeto(L.svg, o); });
      var v = ficha(g, 1415, 500, 660, 200, '👁️', 'Qué se ve', e.ve, C.verde), a = ficha(g, 1415, 740, 660, 200, '🤝', 'Quién puede actuar', e.actua, C.coral);
      B(i); if (!i) w.IN(tl, ti, 0); if (prev) { w.OUT(tl, prev.v, 0); w.OUT(tl, prev.a, '<'); w.OUT(tl, prev.m, '<', { scale: .6 }); }
      w.IN(tl, L.marco, prev ? '<.1' : '<', { scale: 1.3, y: 0, ease: 'power3.out' }); objs.forEach(function (o, k) { w.IN(tl, o, k ? '<.1' : '>-.2', { y: -14, scale: .6 }); });
      w.IN(tl, v, '<', { x: 80, y: 0 }); w.IN(tl, a, '<.15', { x: 80, y: 0 }); w.IN(tl, pasos[i], '<'); prev = { m: L.marco, v: v, a: a }; });
  } };

  // mesa: actores con distinto poder alrededor de una decisión.
  // {titulo, opciones:[[emoji,nombre]], actores:[[emoji,nombre,iOpcion,poder]], fallo} · frases: actores + 1
  T.mesa = { n: function (d) { return d.actores.length + 1; }, armar: function (g, tl, B, d) {
    var ti = w.titulo(g, d.titulo), n = d.actores.length, gap = Math.min(150, 580 / n), tot = d.opciones.map(function () { return 0; });
    var A = d.actores.map(function (a, i) { tot[a[2]] += a[3]; var p = w.pieza(g, 600, 655 + (i - (n - 1) / 2) * gap); w.tarjeta(p, 0, 0, 860, gap - 14, w.PAL[i % w.PAL.length]);
      var h = w.el('g', { transform: 'translate(-365 0) scale(1.9)' }, p); h.innerHTML = C_(0, 0, 27, '#fff') + dibujo(a[0], 0, 0, 30);
      w.txt(p, -300, -22, a[1], 34, C.txt, { 'text-anchor': 'start' }); w.txt(p, -300, 24, 'quiere: ' + d.opciones[a[2]][1], 27, C.suave, { 'text-anchor': 'start' });
      for (var k = 0; k < 5; k++) w.el('rect', { x: 130 + k * 52, y: -18, width: 42, height: 36, rx: 8, fill: k < a[3] ? C.sol : '#1d474a' }, p);
      w.txt(p, 260, 42, 'poder ' + a[3], 22, C.suave); return p; });
    var top = Math.max.apply(null, tot), ganador = tot.indexOf(top), no = d.opciones.length;
    var R = d.opciones.map(function (o, i) { var p = w.pieza(g, 1430, 520 + i * 190); w.tarjeta(p, 0, 0, 620, 170, i === ganador ? C.sol : C.linea);
      w.emoji(p, -250, -30, o[0], 54); w.multi(p, 30, -34, o[1], 34, C.txt, 440); w.el('rect', { x: -260, y: 28, width: 450, height: 26, rx: 13, fill: '#1d474a' }, p);
      var b = w.el('rect', { x: -260, y: 28, width: Math.max(8, 450 * tot[i] / top), height: 26, rx: 13, fill: i === ganador ? C.sol : C.suave }, p); w.txt(p, 250, 40, String(tot[i]), 44, C.txt); return p; });
    B(0); w.IN(tl, ti, 0); w.IN(tl, A[0], '<.2', { x: -80, y: 0 });
    for (var i = 1; i < n; i++) { B(i); w.IN(tl, A[i], 0, { x: -80, y: 0 }); }
    B(n); R.forEach(function (r, i) { w.IN(tl, r, i ? '<.25' : 0, { x: 80, y: 0 }); }); w.pop(tl, R[ganador], '>');
  } };

  // plano: un mapa con grilla donde aparecen marcas y se arman las referencias.
  // {titulo, fijos:[[col,fila,emoji,nombre]], marcas:[[col,fila,emoji,referencia,color]]} (grilla 6 x 4) · frases: 1 + marcas
  T.plano = { n: function (d) { return 1 + d.marcas.length; }, armar: function (g, tl, B, d) {
    var ti = w.titulo(g, d.titulo), L = lienzo(g, null, PX, PY, K), let_ = 'ABCDEF', s = R_(0, 0, 360, 230, '#EAF4E4') + T_('M0,190 C70,172 120,214 200,196 S310,170 360,192', '#7FC0DC', 15) + R_(0, 104, 360, 11, '#D5CDBB') + R_(174, 0, 11, 230, '#D5CDBB'), i, j;
    for (i = 0; i < 6; i++) for (j = 0; j < 4; j++) s += R_(8 + i * 58, 16 + j * 53, 55, 50, 'rgba(255,255,255,.16)', 7, ' stroke="#A9C6B9"');
    for (i = 0; i < 6; i++) s += '<text x="' + (35 + i * 58) + '" y="12" text-anchor="middle" font-size="11" font-weight="800" fill="#4d6b66">' + let_[i] + '</text>';
    for (j = 0; j < 4; j++) s += '<text x="2" y="' + (45 + j * 53) + '" font-size="10" font-weight="800" fill="#4d6b66">' + (j + 1) + '</text>';
    L.fondo.innerHTML = s;
    d.fijos.forEach(function (f) { var x = 35.5 + f[0] * 58, y = 36 + f[1] * 53, q = w.el('g', {}, L.svg); q.innerHTML = dibujo(f[2], x, y - 3, 27) + '<text x="' + x + '" y="' + (y + 23) + '" text-anchor="middle" font-size="10" font-weight="800" fill="#13292b" style="paint-order:stroke;stroke:#fff;stroke-width:3px">' + f[3] + '</text>'; });
    var h = w.pieza(g, 1435, 390); w.txt(h, 0, 0, 'REFERENCIAS', 34, C.sol, { 'letter-spacing': 4 });
    var n = d.marcas.length, gap = Math.min(120, 480 / n);
    B(0); w.IN(tl, ti, 0); w.IN(tl, L.marco, '<.1', { scale: .94 }); w.IN(tl, h, '<');
    d.marcas.forEach(function (m, k) { var t = w.el('g', { transform: 'translate(' + (49 + m[0] * 58) + ' ' + (28 + m[1] * 53) + ')' }, L.svg), p = w.el('g', { 'data-c': 1, opacity: 0 }, t);
      p.innerHTML = C_(0, 0, 14, '#fff', ' stroke="' + m[4] + '" stroke-width="3"') + '<text x="0" y="1" text-anchor="middle" dominant-baseline="central" font-size="15">' + m[2] + '</text>';
      var f = ficha(g, 1435, 500 + k * gap, 620, gap - 12, m[2], let_[m[0]] + (m[1] + 1) + ' · ' + m[3], null, m[4]);
      B(k + 1); w.IN(tl, p, 0, { y: -30, scale: 2 }); w.IN(tl, f, '<', { x: 80, y: 0 }); });
  } };

  // frascos: muestras de agua comparadas; debajo de cada una, lo que se anota.
  // {titulo, muestras:[{nombre, turbia:0..3, anota}], aviso} · frases: muestras + 1
  T.frascos = { n: function (d) { return d.muestras.length + 1; }, armar: function (g, tl, B, d) {
    var ti = w.titulo(g, d.titulo), n = d.muestras.length;
    var F = d.muestras.map(function (m, i) { var x = 960 + (i - (n - 1) / 2) * 480, p = w.pieza(g, x, 530), v = m.turbia, k;
      var h = w.el('g', { transform: 'scale(2.6)' }, p), s = R_(-36, -62, 72, 100, '#fff', 12, ' stroke="#9dbdb9" stroke-width="3"') + R_(-33, -44, 66, 79, ['#D5F0FA', '#C6E4D9', '#C9B98C', '#9C8458'][v], 9) + '<text x="0" y="6" text-anchor="middle" font-size="21" font-weight="900" fill="#253638" opacity="' + [1, .65, .35, .08][v] + '">ABC</text>';
      for (k = 0; k < v * 8; k++) s += C_(-28 + ((k * 37 + v * 11) % 56), -38 + ((k * k * 13 + k * 29) % 68), 1.3 + (k % 3) * .7, '#6D5A33');
      h.innerHTML = s + R_(-22, -72, 44, 10, '#546E7A', 3);
      var nm = w.chip(g, x, 678, 330, 66, m.nombre, { size: 34 }), a = ficha(g, x, 790, 440, 130, null, m.anota, null, w.PAL[i]); return { p: p, nm: nm, a: a }; });
    var av = w.chip(g, 960, 915, 1200, 72, d.aviso, { fill: 'url(#gSol)', stroke: '#ffe7a8', color: '#3a2a00', size: 32 });
    B(0); w.IN(tl, ti, 0); F.forEach(function (f, i) { w.IN(tl, f.p, i ? '<.15' : '<.2'); w.IN(tl, f.nm, '<'); });
    F.forEach(function (f, i) { B(i + 1); w.pop(tl, f.p, 0); w.IN(tl, f.a, '<'); if (i === n - 1) w.IN(tl, av, '>.2', { scale: .7 }); });
  } };

  // cortina: el mismo punto en distintas épocas; la imagen nueva barre a la anterior.
  // {titulo, fondo, epocas:[{nombre, objetos:[[e,n,x,y,s]], cab, txt}]} · frases: una por época
  T.cortina = { n: function (d) { return d.epocas.length; }, armar: function (g, tl, B, d) {
    var ti = w.titulo(g, d.titulo), L = lienzo(g, d.fondo, PX, PY, K), fondoTxt = L.fondo.innerHTML, prevF = null;
    var clipN = 'bioclip' + Math.floor(Math.random() * 1e6);
    var vistas = d.epocas.map(function (e, i) { var cp = w.el('clipPath', { id: clipN + i }, L.svg), r = w.el('rect', { x: 0, y: 0, width: i ? 0 : 360, height: 230 }, cp);
      var capa = w.el('g', { 'clip-path': 'url(#' + clipN + i + ')' }, L.svg); capa.innerHTML = fondoTxt; e.objetos.forEach(function (o) { var q = objeto(capa, o); q.setAttribute('opacity', 1); });
      var tag = w.el('g', {}, capa); tag.innerHTML = R_(8, 8, 120, 26, '#fff', 13, ' stroke="#253638" stroke-width="2"') + '<text x="68" y="26" text-anchor="middle" font-size="13" font-weight="900" fill="#13292b">' + e.nombre + '</text>';
      var barra = w.el('rect', { x: -6, y: 0, width: 5, height: 230, fill: '#fff' }, L.svg); return { r: r, barra: barra, capa: capa }; });
    var F = d.epocas.map(function (e, i) { return ficha(g, 1435, 650, 620, 210, null, e.cab, e.txt, w.PAL[i % w.PAL.length]); });
    B(0); w.IN(tl, ti, 0); w.IN(tl, L.marco, '<.1', { scale: .94 }); w.IN(tl, F[0], '<', { x: 80, y: 0 });
    d.epocas.slice(1).forEach(function (e, k) { var i = k + 1; B(i); w.OUT(tl, F[i - 1], 0);
      tl.fromTo(vistas[i].r, { attr: { width: 0 } }, { attr: { width: 360 }, duration: 1.4, ease: 'power1.inOut' }, '<');
      tl.fromTo(vistas[i].barra, { attr: { x: -6 } }, { attr: { x: 366 }, duration: 1.4, ease: 'power1.inOut' }, '<'); tl.to(vistas[i - 1].capa, { opacity: 0, duration: .01 }, '>'); w.IN(tl, F[i], '>-.3', { x: 80, y: 0 }); });
  } };
})();
