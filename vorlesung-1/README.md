# Vorlesung 1: Bewegungsgleichung und Eigenfrequenz (Video, 1080p)

- `bau_skript.py` ist die Quelle des Textes und erzeugt `script.json` und `skript.md`
- `make_voice.py` nimmt fehlende Clips in `voice/` auf (Stimme A aus `pilot-ton/`)
- `make_audio.py` erzeugt Musik (Stil Pilot G1) und Effekte passend zur Dramaturgie
- `words.py i n` misst Wortzeiten, damit Bilder genau zum Wort erscheinen (`words.json`)
- `lecture.js` Szenen, `formel.js` Formelsatz, `art.js` Illustrationen, `lib.js` Grundformen
- `bash build.sh` baut `vorlesung-1.mp4` und `untertitel_de.srt`
- `korrektur/` enthält die Betonungskorrekturen: `plan.py` Sätze und Pausen, `wahl.py` gewählte Varianten, `hoerprobe.py` Hörprobe mit Satz davor und danach
