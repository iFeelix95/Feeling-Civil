"""Korrekturen je Clip: (Anfang des alten Satzes behalten) oder neu sprechen. n=neu: Text, Aussprache, Ziel am Satzende, Pause danach in s."""
def n(t,ziel="fall",pause=.35,say=None):return {"t":t,"ziel":ziel,"pause":pause,"say":say or t}
def o(a,b,pause=None):return {"alt":(a,b),"pause":pause} # alte Wörter a..b (b exklusiv, None = Ende)
E3="Drei Eh, Ih durch Hah hoch drei"
P={
"a1":[o(0,13,.35),n("Und jetzt kappen wir das Seil.")],
"a2":[o(0,2,.35),n("Und jetzt wird es spannend.",pause=.75),o(7,None)],
"a3":[n("Woher weiß der Turm das?","frage_weiß",.5),o(5,None)],
"b2":[n("Wo sitzt die Masse?","ruhig",.8),o(4,None)],
"b3":[o(0,16,.3),n("Sie hat die Steifigkeit k.",say="Sie hat die Steifigkeit Kah."),o(21,None)],
"c1":[o(0,18,.35),n("Eine Kraft F an der Spitze verschiebt ihn um F mal h hoch drei, geteilt durch drei E I.",say="Eine Kraft Eff an der Spitze verschiebt ihn um Eff mal Hah hoch drei, geteilt durch drei Eh, Ih.")],
"c2":[o(0,6,.3),n("Also ist k gleich drei E I durch h hoch drei.",say="Also ist Kah gleich drei Eh, Ih durch Hah hoch drei.")],
"c3":[o(0,21,.3),n("Er ist achtmal weicher.")],
"c4":[o(0,15,.3),n("Hier ist k gleich vierundzwanzig E I durch h hoch drei.",say="Hier ist Kah gleich vierundzwanzig Eh, Ih durch Hah hoch drei."),n("Das Modell bleibt also gleich, nur die Zahl für k ändert sich.",say="Das Modell bleibt also gleich, nur die Zahl für Kah ändert sich.")],
"d2":[o(0,8,.75),o(8,None)],
"d5":[o(0,11,.4),n("Und da ist sie.",pause=.55),n("Die Bewegungsgleichung.")],
"f1":[n("Moment mal?","frage",.4),n("Wo ist eigentlich das Eigengewicht geblieben?","frage",.35),o(8,None)],
"g2":[o(0,3,.35),n("m mal Beschleunigung plus k mal u ist gleich null.",say="Emm mal Beschleunigung plus Kah mal Uh ist gleich null."),n("Teilen wir durch m, dann sehen wir: Die Beschleunigung ist minus k durch m mal u.",say="Teilen wir durch Emm, dann sehen wir: Die Beschleunigung ist minus Kah durch Emm mal Uh.")],
"g4":[o(0,17,.35),n("Und der Vergleich zeigt: Omega Quadrat muss k durch m sein.",say="Und der Vergleich zeigt: Omega Quadrat muss Kah durch Emm sein.")],
"g5":[o(0,9,.4),n("Die Eigenkreisfrequenz ist die Wurzel aus k durch m.",say="Die Eigenkreisfrequenz ist die Wurzel aus Kah durch Emm.")],
"j1":[o(0,24,.35),n("E und I stehen im Bild.",say="Eh und Ih stehen im Bild.")],
"j2":[o(0,4,.35),n("Drei E I durch h hoch drei, das sind rund zwanzigtausend Kilonewton pro Meter.",say=E3+", das sind rund zwanzigtausend Kilo-Njuten pro Meter.")],
"j3":[n("Achtung, hier macht man leicht einen Fehler.",pause=.65),n("Die Einheiten.",pause=.45),o(9,None)],
"j5":[n("Jetzt der Start.",pause=.65),o(3,19,.35),n("Der zweite Anteil ist dann fünfzehn durch zehn, also eins Komma fünf Zentimeter.")],
"j7":[n("Klingt nach wenig?","frage",.65),n("Von wegen.",pause=.45),o(5,None)],
"m1":[o(0,20,.35),n("Und ihre Lösung verrät uns den Takt: die Wurzel aus k durch m.",say="Und ihre Lösung verrät uns den Takt: die Wurzel aus Kah durch Emm.")],
"m3":[n("Eine Sache stimmt aber noch nicht.",pause=.75),o(6,None)],
}
