// Convierte las fichas (JSON: [{salida, cab, actos}]) en un PDF por lección y controla hojas, dibujos rotos y cosas fuera de la hoja.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const CSS = fs.readFileSync(path.join(__dirname, 'ficha.css'), 'utf8');
(async () => {
  const datos = JSON.parse(fs.readFileSync(process.argv[2])), informe = [];
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 794, height: 1123 } });
  const base = path.join(path.dirname(path.resolve(process.argv[2])), 'pagina.html');
  fs.writeFileSync(base, '<meta charset="utf-8"><style>' + CSS + '</style><body></body>');
  for (const d of datos) {
    await p.goto('file://' + base);
    const r = await p.evaluate(async d => {
      const cred = 'Dibujos: OpenMoji (openmoji.org), licencia CC BY-SA 4.0';
      const tmp = document.createElement('div'); tmp.innerHTML = d.actos; let n = 0, hoja; const malas = [];
      const nueva = () => { hoja = document.createElement('div'); hoja.className = 'hoja'; hoja.innerHTML = (n == 0 ? d.cab : '') + '<div class="cred">' + cred + '</div>'; document.body.appendChild(hoja); n++; };
      nueva();
      for (const s of [...tmp.children]) {
        hoja.appendChild(s); await Promise.all([...s.querySelectorAll('img')].map(i => i.decode().catch(() => {})));
        const lim = () => hoja.getBoundingClientRect().top + hoja.clientHeight - 30;
        if (s.getBoundingClientRect().bottom > lim()) { nueva(); hoja.appendChild(s); if (s.getBoundingClientRect().bottom > lim()) malas.push('una actividad no entra en la hoja: ' + s.dataset.r); }
      }
      const rotas = [...document.images].filter(i => !i.naturalWidth).length; if (rotas) malas.push(rotas + ' dibujos rotos');
      for (const e of document.querySelectorAll('.hoja section *')) {
        const h = e.closest('.hoja').getBoundingClientRect(), q = e.getBoundingClientRect();
        if (q.width && (q.right > h.right + 1 || q.left < h.left - 1)) { malas.push('algo se sale de la hoja: ' + e.closest('section').dataset.r); break; }
      }
      return { hojas: n, malas };
    }, d);
    if (!r.malas.length) await p.pdf({ path: d.salida, format: 'A4', printBackground: true });
    informe.push({ salida: d.salida, ...r });
  }
  await b.close(); console.log(JSON.stringify(informe));
})();
