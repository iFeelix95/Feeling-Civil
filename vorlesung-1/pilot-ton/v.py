import json
o={s["id"]:s["t"] for s in json.load(open("../script.json"))}
I=["a1","a2","a3","j3","j4"]
R="Schau mal genau hin, denn hier passiert etwas Spannendes. Der Turm wiegt zweihundert Tonnen, und trotzdem schwingt er immer im selben Takt. Warum ist das so? Genau das rechnen wir jetzt zusammen aus."
V={
"A":{"name":"Der begeisterte Dozent","wahl":2,"ref":R,"stimme":"Native German male narrator, about 40 years old, warm, deep, low-pitched voice. Engaged, lively and motivating like a favourite professor on a good day: brisk pace, clear emphasis on key words, curious smile. Natural conversational volume, never shouting. Accent-free standard High German, close-mic studio recording.","text":{i:o[i] for i in I}},
"B":{"name":"Auf Augenhöhe","wahl":1,"ref":R,"stimme":"Native German man, about 28 years old, natural medium-low male voice, popular science YouTuber. Fast, witty, playful and confident, talks directly to a friend at the table, varied rhythm, audible grin. Relaxed chest voice, normal volume, never shouting or squeaky. Accent-free High German, close-mic studio recording.","text":{
"a1":"Okay, kleines Experiment! Wir ziehen diesen Wasserturm mit einem Seil zur Seite. Und jetzt? Kappen wir das Seil!",
"a2":"Er schwingt! Und jetzt wird es spannend: Ziehen wir stärker, schwingt er weiter aus. Aber der Takt? Der bleibt exakt gleich!",
"a3":"Woher weiß der Turm das? Genau das rechnest du heute selbst aus. Und du brauchst dafür nur zwei Zahlen!",
"j3":"Achtung, hier stolpert man leicht: die Einheiten! Wir nehmen Newton und Kilogramm. Zwanzig Millionen durch zweihunderttausend, das ist hundert. Wurzel ziehen, und zack: zehn Radiant pro Sekunde!",
"j4":"Und was heißt das? Zehn durch zwei Pi, das sind rund eins Komma sechs Hertz. Eine Schwingung dauert also nur etwa null Komma sechs Sekunden. Schau hin: Genau so schnell schwingt unser Turm!"}},
"C":{"name":"Die Spannung","wahl":6,"ref":R,"stimme":"Native German woman, about 33 years old, warm natural female voice in a medium register, confident host of a gripping science documentary. Dynamic and captivating, brisk pace, crisp articulation, builds curiosity with purposeful emphasis. Natural volume, chest voice, never shouting or shrill. Accent-free High German, close-mic studio recording.","text":{
"a1":"Ein Wasserturm. Zweihundert Tonnen schwer. Wir ziehen ihn mit einem Seil zur Seite. Und dann? Kappen wir das Seil.",
"a2":"Er schwingt. Immer im selben Takt. Ziehen wir stärker, wird der Ausschlag größer. Doch der Takt bleibt gleich!",
"a3":"Als hätte der Turm eine innere Uhr. Und um sie zu berechnen, brauchst du nur zwei Zahlen!",
"j3":"Jetzt wird gerechnet. In Newton und Kilogramm, sonst geht es schief. Zwanzig Millionen durch zweihunderttausend ist hundert. Und die Wurzel daraus: zehn Radiant pro Sekunde!",
"j4":"Zehn durch zwei Pi, das sind rund eins Komma sechs Hertz. Eine volle Schwingung in nur null Komma sechs Sekunden. Das ist sie: die innere Uhr unseres Turms!"}}}
V["D1"]={**V["A"],"name":"Cyberpunk, bisheriger Text","stimme_von":"A"}
V["D2"]={**V["A"],"name":"Cyberpunk, lebendiger Text","stimme_von":"A","text":{
"a1":"Machen wir ein Experiment! Wir ziehen diesen Wasserturm mit einem Seil zur Seite. Und jetzt? Kappen wir das Seil!",
"a2":"Er schwingt! Und jetzt wird es spannend: Ziehen wir stärker, schwingt er weiter aus. Aber der Takt? Der bleibt exakt gleich!",
"a3":"Woher weiß der Turm das? Genau das rechnest du heute selbst aus. Und du brauchst dafür nur zwei Zahlen!",
"j3":"Achtung, hier macht man leicht einen Fehler: die Einheiten! Wir nehmen Newton und Kilogramm. Zwanzig Millionen durch zweihunderttausend, das ist hundert. Jetzt noch die Wurzel, und da ist sie: zehn Radiant pro Sekunde!",
"j4":"Und was heißt das? Zehn durch zwei Pi, das sind rund eins Komma sechs Hertz. Eine Schwingung dauert also nur etwa null Komma sechs Sekunden. Schau hin: Genau so schnell schwingt unser Turm!"}}
json.dump(V,open("varianten.json","w"),ensure_ascii=False,indent=1)
