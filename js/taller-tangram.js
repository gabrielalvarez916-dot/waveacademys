// Tangram del taller de Matemática: las 7 piezas en el cuadrado y las mismas piezas formando cada animal.
// Orden de las piezas: grande, grande, mediano, chico, chico, cuadrado, romboide.
(function () {
  'use strict';
  var api = {
    cuadrado: [
      [[0, 0], [4, 0], [2, 2]], [[0, 0], [2, 2], [0, 4]], [[4, 2], [4, 4], [2, 4]], [[4, 0], [4, 2], [3, 1]], [[2, 2], [3, 3], [1, 3]],
      [[3, 1], [4, 2], [3, 3], [2, 2]], [[0, 4], [1, 3], [3, 3], [2, 4]]],
    animales: {
      pez: { nombre: 'el pez', piezas: [
        [[2, -2], [2, 2], [0, 0]], [[2, -2], [4, 0], [2, 2]], [[4, 0], [6, -2], [6, 0]], [[4, 0], [6, 0], [5, 1]], [[6, 0], [6, 2], [5, 1]],
        [[3, 1], [4, 2], [3, 3], [2, 2]], [[2, -2], [4, -2], [5, -1], [3, -1]]] },
      mariposa: { nombre: 'la mariposa', piezas: [
        [[0, -2], [2, 0], [0, 2]], [[4, -2], [4, 2], [2, 0]], [[0, 2], [2, 0], [2, 2]], [[2, 0], [3, 1], [2, 2]], [[3, 1], [4, 2], [2, 2]],
        [[2, 0], [1, -1], [2, -2], [3, -1]], [[0, 3], [1, 2], [3, 2], [2, 3]]] },
      pajaro: { nombre: 'el pájaro', piezas: [
        [[0, 0], [4, 0], [2, 2]], [[4, 0], [8, 0], [6, 2]], [[3, 2], [5, 2], [3, 4]], [[2, 2], [3, 1], [4, 2]], [[4, 2], [5, 1], [6, 2]],
        [[4, 0], [5, 1], [4, 2], [3, 1]], [[4, 0], [4, -2], [5, -3], [5, -1]]] }
    }
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else window.WaveTangram = api;
})();
