# Feeling Civil: animierte Vorlesungen im Bauingenieurwesen

YouTube-Reihe auf Deutsch. Start mit dem Modul Dynamik, es ist die Vorlage für alle weiteren Module.

## Zielgruppe und Aufbau
- Menschen ohne Bauingenieurstudium, die tiefer einsteigen wollen, und Studierende, die an einem Thema hängen.
- Vorlesungsniveau, aber leicht verständlich und schön animiert. Nicht kindlich, nicht nur Zahlen, Daten, Fakten.
- Jedes Video: 1. Phänomen und Idee ohne Formel (ca. 2 min), 2. Herleitung und Rechnung, 3. Bedeutung am echten Bauwerk. Dazu YouTube-Kapitel.

## Ablauf pro Modul
1. Unterlagen lesen, Modulplan nach `MODULPLAN_VORLAGE.md` schreiben und freigeben lassen.
2. Skripte schreiben und freigeben lassen. Einführungsvideo erst, wenn der Modulplan steht.
3. Stimme aufnehmen, Hörprobe schicken (jede Stelle mit Satz davor und danach), Korrekturen einarbeiten.
4. Erst dann rendern, in Paketen von zwei bis drei Videos.
Bei neuem Stil zuerst einen kurzen Piloten zeigen.

## Urheberrecht
Das Repository ist öffentlich. Vorlesungsskripte, Lehrbücher und Folien nie hochladen. Sie geben nur Themen und Reihenfolge vor: eigene Worte, Zahlen und Zeichnungen verwenden. Musik ist selbst synthetisiert.

## Fester Stil
- Links illustrierte Welt mit durchgehendem Beispielbauwerk, rechts dunkle Tafel mit Formeln. Pro Modul wechselt das Setting, der Rest bleibt gleich. Dynamik: Wasserturm.
- Farben: Masse orange, Steifigkeit blau, Dämpfung rot, Last grün, Hervorhebung gelb.
- Bilder und Formeln erscheinen genau zum gesprochenen Wort.
- Stimme A: `vorlesung-1/pilot-ton/ref/A2.wav`, Tempo 1,08.
- Musik: Pilot G1 (Flächen, Marimba, Glockenspiel, Klavier, Streicher), kein Schlagzeug, kein treibender Bass. Zurückhaltend bei Herleitungen, sie geht bei Aha-Momenten auf.

## Sprechertext: was die Stimme gut kann
- Normale Aussagesätze. Mini-Fragen und kurze Ausrufe („Und jetzt?“) werden oft falsch betont.
- Pausen nicht der Stimme überlassen, sondern beim Zusammensetzen einfügen (`korrektur/plan.py`).
- Buchstaben deutsch ausschreiben: k = Kah, E I = Eh, Ih, h = Hah, m = Emm, F = Eff. Kilonewton = Kilo-Njuten.
- Sehr kurze Sätze („Da ist sie“) werden geflüstert, etwas mehr Anlauf geben.
- Mehrere Varianten aufnehmen, Tonhöhe am Satzende messen, nach Gehör auswählen lassen. Claude kann nicht hören und sagt das auch.

## Technik
- Vorlage für neue Videos: `vorlesung-1/` (siehe dortige README). `bash build.sh` baut das Video, ca. 10 min für 9 min Film.
- Stimme: Python-Umgebung mit `qwen-tts` und `faster-whisper`, Modelle von Hugging Face, `HF_HUB_DISABLE_XET=1`. Nur CPU: ca. 1 min je Satz. Höchstens vier Sätze gleichzeitig, sonst reicht der Speicher nicht.
- Sprachprüfung und Wortzeiten: `words.py`. Vor dem Rendern Auslösewörter in `lecture.js` gegen den neuen Text prüfen.
- MP4-Dateien sind nicht im Repository, sie werden im Chat geschickt. Am iPad mit mobilen Daten: Dateigröße nennen, große Videos als Anhang.
