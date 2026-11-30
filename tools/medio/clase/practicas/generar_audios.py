#!/usr/bin/env python3
"""Genera los audios cortos del taller de vocales con la voz argentina de ElevenLabs."""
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
OUT.mkdir(parents=True, exist_ok=True)
for letra, textos in VOCALES.items():
    for sufijo, texto in zip(("", "-ejemplos"), textos):
        destino = OUT / f"{letra}{sufijo}.mp3"
        if destino.exists() and destino.stat().st_size > 1000:
            print("Ya existe, no se repite:", destino.name); continue
        payload = json.dumps({
            "text": texto, "model_id": MODEL,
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
