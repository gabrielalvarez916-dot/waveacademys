/* CARPETA DE INGLÉS: al pasar el mouse (o tocar) una palabra en inglés aparece qué significa en castellano.
   Reemplaza el renglón «Ayuda: …». No cambia las consignas guardadas. Para sumar misiones: agregar palabras a D. */
(function () {
  'use strict';
  var D = {}, F = {};
  function sumar(s) { s.split('|').forEach(function (x) { var i = x.indexOf('='), k = x.slice(0, i), v = x.slice(i + 1); (k.indexOf(' ') > 0 ? F : D)[k] = v; }); }
  sumar('i=yo|you=vos, usted / ustedes|he=él|she=ella|we=nosotros|they=ellos / ellas|my=mi, mis|your=tu, tus|his=su (de él)|her=su (de ella) / a ella|me=a mí, me|everyone=todos');
  sumar('am=soy / estoy|is=es / está|are=sos, son / estás, están|was=era, fue / estaba|were=eran / estaban|have=tener (tengo, tienen)|has=tiene|had=tuvo / tenía|do=hacer (también ayuda a preguntar)|does=hace (ayuda a preguntar)|did=hizo (ayuda a preguntar en pasado)|didn\'t=no (en pasado)|don\'t=no (en presente)|can=puedo, podés|can\'t=no puedo|cannot=no puedo');
  sumar('the=el, la, los, las|a=un, una|an=un, una|and=y|but=pero|because=porque|so=así que|not=no|no=no|yes=sí|to=a / para (también «ir a hacer algo»)|in=en|on=en / el (con días)|at=en / a las|of=de|for=para / por|from=de (de un lugar)|with=con|about=sobre|by=por');
  sumar('doing=haciendo|it=lo / eso|this=este, esta|what=qué|where=dónde|how=cómo|who=quién|when=cuándo|old=viejo (en «how old»: cuántos años)|look=¡mirá!|shh=shh, silencio|now=ahora|today=hoy|tomorrow=mañana|yesterday=ayer|usually=normalmente|often=muchas veces|always=siempre|every=cada, todos|day=día|week=semana|weekend=fin de semana|next=próximo, que viene|time=tiempo / hora|right=justo (right now: ahora mismo)|free=libre');
  sumar('monday=lunes|wednesday=miércoles|friday=viernes|saturday=sábado|saturdays=los sábados|sunday=domingo|sundays=los domingos|mondays=los lunes|fridays=los viernes|a.m.=de la mañana|p.m.=de la tarde o noche');
  sumar('five=cinco|four=cuatro|six=seis|ten=diez|twelve=doce|thirteen=trece');
  sumar('run=correr|running=corriendo|rest=descansar|resting=descansando|leg=pierna|hurts=duele|play=jugar / tocar (música)|playing=jugando / tocando|played=jugué, jugó|video=video|videos=videos|game=juego|games=juegos|dad=papá|sister=hermana|parents=padres|grandma=abuela|uncle=tío|friend=amigo, amiga|friends=amigos|classmates=compañeros de curso');
  sumar('read=leer / leo|reads=lee|reading=leyendo|comic=historieta|comics=historietas|cook=cocinar|cooking=cocinando|dance=bailar|dancing=bailando|sleep=dormir|sleeping=durmiendo|kitchen=cocina|watch=mirar|watching=mirando|watched=miramos, miró|tv=tele|film=película|study=estudiar|studying=estudiando|ride=andar (en bici)|rides=anda (en bici)|bike=bici|bikes=bicis');
  sumar('visit=visitar|visited=visité, visitó|visiting=visitando|eat=comer|ate=comió|went=fui, fue|go=ir|took=saqué, sacó|take=sacar / tomar|many=muchos, muchas|photos=fotos|match=partido|park=parque|home=casa|football=fútbol|tennis=tenis|swim=nadar|pool=pileta|cinema=cine|door=puerta|square=plaza|party=fiesta');
  sumar('draw=dibujar|learn=aprender|learning=aprendiendo|new=nuevo, nueva|song=canción|songs=canciones|guitar=guitarra|music=música|name=nombre|drinking=tomando, bebiendo|water=agua|plan=plan|list=lista|words=palabras|silence=silencio|listen=escuchar|short=corto|audio=audio|repeat=repetir|aloud=en voz alta|record=grabar|your voice=tu voz|voice=voz|english=inglés|subtitles=subtítulos|app=aplicación|use=usar');
  sumar('funny=gracioso, graciosa|shy=tímido, tímida|kind=amable|loyal=leal|tells=cuenta|jokes=chistes|forgets=se olvida|homework=tarea|helps=ayuda|work=trabajo / tarea|makes=hace|laugh=reír|keeps=guarda|secrets=secretos|dog=perro|cat=gato|class=clase|test=prueba|need=necesito|sorry=perdón|thank=gracias|thanks=gracias|thank you=gracias|hello=hola|hey=ey, hola (informal)|miss=señorita (profe)|mr.=señor|mr=señor|great=genial|come=ir / venir|let\'s=vamos a|meet=encontrarnos|want=querer (querés, quiero)|know=saber (sé)|open=abrir|file=archivo|back=de vuelta|be=ser / estar|way=camino (by the way: por cierto)|going=yendo (going to: voy a)|gonna=voy a (informal)|brb=ya vuelvo|idk=no sé|btw=por cierto|2day=hoy (informal)|thx=gracias (informal)');
  sumar('how about=¿qué tal si…?|do you want to=¿querés…?|right now=ahora mismo|every day=todos los días|free time=tiempo libre|video games=videojuegos|how old=cuántos años|by the way=por cierto|be right back=ya vuelvo|going to=voy a / vas a|thank you=gracias|next weekend=el próximo fin de semana|leg hurts=me duele la pierna');
  var NOMBRES = /^(ben|eva|nico|ana|leo|sara|tom|mara|ivo|juli|max|salta|jujuy|chile|peru|nina|omar|lucas|sofi|dani|mia|theo|lara|rocío|ruiz|díaz)$/i;
  var PAL = /(a\.m\.|p\.m\.|mr\.|2day|[A-Za-z]+(?:['’][A-Za-z]+)?)/gi;
  var frasesRe = Object.keys(F).sort(function (a, b) { return b.length - a.length; }).map(function (k) { return k.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }).join('|');
  var TODO = new RegExp('\\b(?:' + frasesRe + ')\\b|' + PAL.source, 'gi');
  function clave(s) { return s.toLowerCase().replace(/’/g, "'"); }
  function significado(w) { var k = clave(w); return F[k] || D[k] || ''; }
  function esIngles(t) { if (/[áéíóúñ¿¡]/i.test(t.replace(/Ruiz|Díaz|Rocío/g, ''))) return false;
    var w = (t.match(PAL) || []).filter(function (x) { return !NOMBRES.test(x) && !(x.length === 1 && !/^[ai]$/i.test(x)); });
    return w.length > 0 && w.filter(significado).length / w.length >= 0.6; }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  function marcar(t) { var out = '', ult = 0;
    t.replace(TODO, function (m) { var i = arguments[arguments.length - 2], es = significado(m);
      out += esc(t.slice(ult, i)); ult = i + m.length;
      out += es && !NOMBRES.test(m) ? '<span class="gl" tabindex="0" role="button" data-es="' + esc(es) + '">' + esc(m) + '</span>' : esc(m); return m; });
    return out + esc(t.slice(ult)); }
  function limpiar(t) { return String(t).split('\n').filter(function (l) { return !/^Ayuda:.*=/.test(l); }).join('\n').replace(/^Ayuda:/gm, 'Podés usar:'); }
  function trozo(c) { if (!esIngles(c)) return esc(c);
    var m = c.match(/^(\s*(?:[a-dA-D]\.|\d\.)\s+)([\s\S]*)$/); // la letra o el número de la opción no se traduce
    return m ? esc(m[1]) + marcar(m[2]) : marcar(c); }
  function html(t) { return limpiar(t).split('\n').map(function (l) { return l.split(/([«»:])/).map(trozo).join(''); }).join('\n'); }
  var css = '.gl{position:relative;border-bottom:2px dotted currentColor;cursor:help;outline:none}.gl:hover,.gl:focus{background:rgba(255,209,102,.35)}' +
    '.gl:hover::after,.gl:focus::after{content:attr(data-es);position:absolute;left:50%;bottom:calc(100% + 6px);transform:translateX(-50%);background:#1d2433;color:#fff;font:700 14px/1.3 system-ui,sans-serif;padding:6px 10px;border-radius:8px;white-space:normal;width:max-content;max-width:210px;text-align:center;z-index:60;pointer-events:none;text-transform:none;letter-spacing:0}';
  if (typeof document !== 'undefined') { var s = document.createElement('style'); s.textContent = css; document.head.appendChild(s); }
  var api = { html: html, limpiar: limpiar };
  if (typeof window !== 'undefined') window.WaveGlosario = api;
  if (typeof module !== 'undefined') module.exports = api;
})();
