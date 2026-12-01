#!/usr/bin/env python3
"""Genera los audios cortos del taller de lectura con la voz argentina de ElevenLabs."""
import os, json, urllib.request, urllib.error, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT.parents[3] / "practicas" / "lectura" / "audio"
KEY = os.environ.get("ELEVEN_KEY")
VOICE = os.environ.get("ELEVEN_VOZ_ARG", "0LdgqX7HWxqwl7GGMBS4")
MODEL = "eleven_v3"
if not KEY:
    raise SystemExit("Falta ELEVEN_KEY; no se generó ningún audio.")

VOCALES = {
 "a": ("Aaaaaaaa. Aaaaaaaa. Aaaaaaaa.", "A de avión. A de abeja. A de árbol."),
 "e": ("Eeeeeeee. Eeeeeeee. Eeeeeeee.", "E de elefante. E de estrella. E de espejo."),
 "i": ("Iiiiiiii. Iiiiiiii. Iiiiiiii.", "I de iguana. I de isla. I de imán."),
 "o": ("Oooooooo. Oooooooo. Oooooooo.", "O de oso. O de ojo. O de oveja."),
 "u": ("Uuuuuuuu. Uuuuuuuu. Uuuuuuuu.", "U de uvas. U de unicornio. U de uno.")
}

# Consonantes: un solo audio por sonido (B y V, S y Z, C, K y Q, Y y LL lo comparten). La H es muda.
# Los que se alargan van con la letra repetida; los cortos, dentro de la sílaba, como en las clases animadas.
CONSONANTES = {
 "m": "Mmmm. Mmmm. Mmmm.", "s": "Ssss. Ssss. Ssss.", "l": "Llll. Llll. Llll.", "n": "Nnnn. Nnnn. Nnnn.",
 "r": "Rrrr. Rrrr. Rrrr.", "f": "Ffff. Ffff. Ffff.", "j": "Jjjj. Jjjj. Jjjj.", "enie": "Ññññ. Ññññ. Ññññ.",
 "p": "Pa, pe, pi, po, pu.", "t": "Ta, te, ti, to, tu.", "d": "Da, de, di, do, du.", "b": "Ba, be, bi, bo, bu.",
 "k": "Ca, co, cu.", "g": "Ga, go, gu.", "y": "Ya, ye, yi, yo, yu.", "x": "Xa, xe, xi, xo, xu."
}

PEDIDOS = [(f"{l}{suf}.mp3", t) for l, textos in VOCALES.items() for suf, t in zip(("", "-ejemplos"), textos)]
PEDIDOS += [(f"{l}.mp3", t) for l, t in CONSONANTES.items()]
PEDIDOS_FIJOS = {p[0] for p in PEDIDOS}

# Palabras y sílabas del taller (la lista sale de los ejercicios; ver palabras_taller.json).
PEDIDOS += [(n, t) for n, t in json.loads((ROOT / "palabras_taller.json").read_text(encoding="utf-8")).items()
            if n not in PEDIDOS_FIJOS]

def pedir(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"xi-api-key": KEY}), timeout=120) as r:
        return r.read()

def ya_pagado(texto, modelo):
    """Busca en el historial de ElevenLabs un audio ya generado igual: bajarlo no vuelve a gastar créditos."""
    global HISTORIAL
    if HISTORIAL is None:
        try:
            HISTORIAL = json.loads(pedir("https://api.elevenlabs.io/v1/history?page_size=100")).get("history", [])
        except Exception as e:
            print("No se pudo leer el historial:", e); HISTORIAL = []
    for h in HISTORIAL:
        if h.get("text") == texto and h.get("voice_id") == VOICE and h.get("model_id") == modelo:
            try:
                return pedir(f"https://api.elevenlabs.io/v1/history/{h['history_item_id']}/audio")
            except Exception as e:
                print("No se pudo bajar del historial:", e)
    return None

# Palabras que con el modelo principal salían mal dichas.
CON_OTRO_MODELO = {f"pal-{p}.mp3" for p in "jugo nieniea queso sal plato pez lobo lee".split()}

HISTORIAL = None
OUT.mkdir(parents=True, exist_ok=True)
for nombre, texto in PEDIDOS:
    destino = OUT / nombre
    if destino.exists() and destino.stat().st_size > 1000:
        print("Ya existe, no se repite:", destino.name); continue
    # Las sílabas sueltas se piden a otro modelo: el principal decía "ya" en vez de "ja".
    modelo = "eleven_turbo_v2_5" if nombre.startswith("sil-") or nombre in CON_OTRO_MODELO else MODEL
    viejo = ya_pagado(texto, modelo)
    if viejo and len(viejo) > 1000:
        destino.write_bytes(viejo); print("Recuperado del historial (sin gastar):", destino.name); continue
    payload = json.dumps({
        "text": texto, "model_id": modelo, "language_code": "es",  # sin esto lee palabras sueltas en otro idioma
        "voice_settings": {"stability": 0.5, "similarity_boost": 0.75}
    }).encode()
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128",
        data=payload, headers={"xi-api-key": KEY, "content-type": "application/json"}
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as response:
            audio = response.read()
    except urllib.error.HTTPError as e:
        raise SystemExit(f"ElevenLabs respondió {e.code}: {e.read().decode(errors='replace')[:500]}")
    if len(audio) < 1000:
        raise SystemExit("ElevenLabs devolvió un audio demasiado pequeño: " + destino.name)
    destino.write_bytes(audio)
    print("Generado:", destino.name, len(audio), "bytes")
