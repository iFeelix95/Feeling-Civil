# Folge 1: Warum Gebäude tanzen

Text, Zeichnungen, Zahlenbeispiel und Musik sind eigens für dieses Video entstanden.

- `script.json` – Sprechertext (hier Texte ändern)
- `make_voice.py` – KI-Erzählerstimme (Qwen3-TTS, Apache-2.0; `pip install qwen-tts soundfile`). Neu gesprochen wird nur, was in `voice/` fehlt. Achtung: Ohne `voice-ref/ref.wav` entsteht eine neue Stimme.
- `film.js` – Animation, `render.js` – Export mit Playwright
- `make_audio.py` – Musik, Effekte, Mischung (numpy, scipy, soundfile)
- `build.sh` – baut alles zu `warum-gebaeude-tanzen.mp4`
- `untertitel_de.srt` – Untertitel für YouTube
- Schriften: Baloo 2 und Nunito (OFL, siehe `fonts/`)
