"""Eine Quelle für beides: script.json (Vertonung) und skript.md (zum Lesen)."""
import json
K=[("Einstieg","Wasserturm in der Abenddämmerung, ein Seil zieht ihn zur Seite und wird gekappt",[
"Machen wir ein Experiment! Wir ziehen diesen Wasserturm mit einem Seil zur Seite. Und jetzt kappen wir das Seil.",
"Er schwingt! Und jetzt wird es spannend. Ziehen wir stärker, schwingt er weiter aus. Aber der Takt? Der bleibt exakt gleich!",
"Woher weiß der Turm das? Genau das rechnest du heute selbst aus. Und du brauchst dafür nur zwei Zahlen!"]),
("Das Modell","Der Turm wird Schritt für Schritt zum Modell: Masse orange, Steifigkeit blau, Dämpfung rot",[
"Der echte Turm besteht aus Beton, Stahl und Wasser. Müssen wir das alles berechnen? Nein! Wir suchen das einfachste Modell, das sein Verhalten noch richtig beschreibt.",
"Wo sitzt die Masse? Fast komplett oben im Behälter! Also fassen wir sie in einem einzigen Punkt zusammen: der Masse m.",
"Und was passiert, wenn sich der Behälter verschiebt? Der Schaft hält dagegen, genau wie eine Feder! Sie hat die Steifigkeit k. Und die sagt uns, wie viel Kraft wir für einen Meter Verschiebung bräuchten.",
"Jetzt fehlt noch etwas, denn jede Schwingung klingt irgendwann ab. Dafür kommt ein Dämpfer dazu, mit der Konstante c.",
"Und das Schöne ist: Um die Lage der Masse zu beschreiben, genügt eine einzige Größe, die horizontale Verschiebung u! Das nennen wir einen Freiheitsgrad. Und das ganze Modell heißt Einmassenschwinger."]),
("Die Steifigkeit","Kragarm mit Kraft an der Spitze, daneben ein Rahmen. Formeln: k = 3EI/h³ und k = 24EI/h³",[
"Die Steifigkeit kennst du schon, und zwar aus der Baustatik! Der Schaft ist nichts anderes als ein Kragarm. Eine Kraft F an der Spitze verschiebt ihn um F mal h hoch drei, geteilt durch drei E I.",
"Und Steifigkeit heißt: Kraft durch Verschiebung. Also ist k gleich drei E I durch h hoch drei.",
"Achte auf das hoch drei, das hat es in sich! Ein doppelt so hoher Schaft ist nicht etwa halb so steif. Er ist achtmal weicher.",
"Auch die Lagerung zählt. Nehmen wir einen Rahmen mit starrem Riegel und zwei eingespannten Stützen. Hier ist k gleich vierundzwanzig E I durch h hoch drei. Das Modell bleibt also gleich, nur die Zahl für k ändert sich."]),
("Die Bewegungsgleichung","Freigeschnittene Masse mit Kraftpfeilen, rechts wächst die Herleitung Zeile für Zeile (wie im Sample)",[
"Jetzt wird es ernst! Wir suchen eine Gleichung, die uns für jeden Zeitpunkt verrät, wie sich die Masse bewegt.",
"Der Trick dabei: Wir schneiden die Masse frei. Was zieht und drückt an ihr? Von außen die zeitabhängige Last p von t. Und dagegen halten die Federkraft und die Dämpfungskraft.",
"Nach rechts zählen wir die Verschiebung positiv. Und jetzt kommt das zweite Gesetz von Newton: Last minus Federkraft minus Dämpfungskraft ist gleich Masse mal Beschleunigung!",
"Und wie groß sind diese Kräfte? Bei linear-elastischem Verhalten ist die Federkraft proportional zur Verschiebung. Und bei viskoser Dämpfung ist die Dämpfungskraft proportional zur Geschwindigkeit.",
"Einsetzen, umstellen, fertig! Trägheit plus Dämpfung plus Steifigkeit ist gleich Last. Und da ist sie. Die Bewegungsgleichung.",
"Mathematisch ist das eine lineare Differentialgleichung zweiter Ordnung. Und für uns? Ein Kräftegleichgewicht, und zwar in jedem einzelnen Augenblick!"]),
("Kurz mitdenken","Turm schwingt in Zeitlupe, Feder- und Dämpferpfeil laufen mit, 5 Sekunden Denkpause mit Countdown",[
"Jetzt bist du dran! Halte kurz an und überlege: Wo im Schwingungszyklus ist die Federkraft null? Und wo ist es die Dämpfungskraft?",
"Und, hattest du es? Die Federkraft verschwindet in der Ruhelage, denn dort ist u gleich null. Die Dämpfungskraft verschwindet an den Umkehrpunkten, denn dort steht der Turm für einen Moment still!"]),
("Und das Eigengewicht?","Masse hängt an einer senkrechten Feder, sinkt um die statische Verschiebung ab und schwingt um diese neue Lage",[
"Moment mal? Wo ist eigentlich das Eigengewicht geblieben? Gute Frage! Schauen wir auf eine Masse, die senkrecht an einer Feder hängt.",
"Ihr Gewicht dehnt die Feder um die statische Verschiebung. Und genau in dieser Lage heben sich Gewicht und Federkraft auf.",
"Und jetzt pass auf: Zählen wir u ab dieser Gleichgewichtslage, kürzt sich das Gewicht aus der Gleichung heraus! Es verschiebt also die Mittellage, aber nicht den Takt."]),
("Die Lösung","Gleichung vereinfacht sich zu mü + ku = 0. Cosinus und Sinus werden als Kurven gezeichnet und addiert",[
"Zurück zu unserem Turm. Das Seil ist gekappt, die Last ist also null. Und die Dämpfung? Die lassen wir heute weg, sie bekommt ihre eigene Vorlesung.",
"Was bleibt übrig? m mal Beschleunigung plus k mal u ist gleich null. Teilen wir durch m, dann sehen wir: Die Beschleunigung ist minus k durch m mal u.",
"Jetzt kommt ein kleines Rätsel! Welche Funktion ergibt beim zweimaligen Ableiten wieder sich selbst, nur mit einem negativen Faktor? Genau: Cosinus und Sinus!",
"Probieren wir es aus! Leiten wir Cosinus omega t zweimal ab, entsteht der Faktor minus omega Quadrat. Und der Vergleich zeigt: Omega Quadrat muss k durch m sein.",
"Und das ist es, das wichtigste Ergebnis dieser Vorlesung! Die Eigenkreisfrequenz ist die Wurzel aus k durch m.",
"Was sagt uns das? Steifer heißt schneller. Schwerer heißt langsamer. Und wie stark wir am Anfang ziehen? Das kommt in der Formel gar nicht vor!"]),
("Anfangsbedingungen","Zwei Startarten nebeneinander: loslassen und anstoßen. Danach Zeiger im Kreis, der die Kurve abrollt",[
"Aber wie groß wird der Ausschlag? Das hängt davon ab, wie die Schwingung beginnt. Wir brauchen dafür zwei Angaben: die Anfangsverschiebung u null und die Anfangsgeschwindigkeit v null.",
"Loslassen aus der Ruhe? Das ergibt einen reinen Cosinus. Ein Stoß aus der Ruhelage? Das ergibt einen reinen Sinus, mit der Amplitude v null durch omega.",
"Und wenn beides zugleich passiert? Dann addieren sich die zwei Anteile wieder zu einer einzigen Schwingung! Ihre Amplitude liefert ein alter Bekannter, der Satz des Pythagoras: die Wurzel aus u null Quadrat plus v null durch omega im Quadrat."]),
("Omega, f und T","Zeiger dreht sich, daneben die Schwingung des Turms. ω, f und T werden an der Kurve abgemessen",[
"Drei Größen, ein Takt! Die Kreisfrequenz omega misst den Winkel pro Sekunde, in Radiant pro Sekunde.",
"Die Frequenz f zählt die vollen Schwingungen pro Sekunde, in Hertz. Eine volle Schwingung sind zwei Pi. Also ist f gleich omega durch zwei Pi.",
"Und wie lange dauert eine volle Schwingung? Das sagt uns die Periode T, und sie ist einfach eins durch f!"]),
("Beispiel: unser Wasserturm","Datenblatt am Turm: m = 200 t, h = 20 m, E = 30 000 MN/m², I = 1,78 m⁴. Rechnung entsteht Zeile für Zeile",[
"So, genug Theorie, jetzt rechnen wir unseren Turm durch! Der gefüllte Behälter wiegt zweihundert Tonnen. Der Schaft ist zwanzig Meter hoch und aus Stahlbeton. E und I stehen im Bild.",
"Schritt eins: die Steifigkeit. Drei E I durch h hoch drei, das sind rund zwanzigtausend Kilonewton pro Meter.",
"Achtung, hier macht man leicht einen Fehler. Die Einheiten. Wir nehmen Newton und Kilogramm. Zwanzig Millionen durch zweihunderttausend, das ist hundert. Jetzt noch die Wurzel, und da ist sie: zehn Radiant pro Sekunde!",
"Und was heißt das? Zehn durch zwei Pi, das sind rund eins Komma sechs Hertz. Eine Schwingung dauert also nur etwa null Komma sechs Sekunden. Schau hin: Genau so schnell schwingt unser Turm!",
"Jetzt der Start. Der Turm ist zwei Zentimeter ausgelenkt und schwingt gerade mit fünfzehn Zentimetern pro Sekunde nach außen. Der zweite Anteil ist dann fünfzehn durch zehn, also eins Komma fünf Zentimeter.",
"Und Pythagoras liefert die Amplitude: zwei Komma fünf Zentimeter!",
"Klingt nach wenig? Von wegen. Mal Steifigkeit sind das fünfhundert Kilonewton an der Spitze. Mal zwanzig Meter Höhe ergibt das zehntausend Kilonewtonmeter am Fuß. Aus einer Schwingung ist eine Bemessungsgröße geworden!"]),
("Stimmt das Modell?","Behälter leert sich, der Turm schwingt schneller. Danach leuchtet der Schaft auf: auch er hat Masse",[
"Kleine Wette: Was passiert, wenn der Behälter leer ist und nur noch achtzig Tonnen wiegt? Schätze zuerst! Wird der Turm schneller oder langsamer?",
"Er wird schneller! Zweieinhalb statt eins Komma sechs Hertz. Ein und dasselbe Bauwerk kann also verschiedene Eigenfrequenzen haben.",
"Und wo schummelt unser Modell? Wir haben die Masse des Schafts weggelassen! Rechnet man sie näherungsweise mit, sinkt die Frequenz hier um rund fünf Prozent. Für eine erste Abschätzung ist das in Ordnung. Aber man muss es wissen!"]),
("Typische Fehler","Drei Karten mit durchgestrichener und richtiger Variante",[
"Drei Fehler kosten in der Prüfung richtig Punkte! Erstens: Kilonewton und Kilogramm mischen. Nimm Newton mit Kilogramm, oder Kilonewton mit Tonnen.",
"Zweitens: omega und f verwechseln. Dazwischen liegt der Faktor zwei Pi. Dein Ergebnis wäre also um mehr als das Sechsfache falsch!",
"Drittens: glauben, doppelte Steifigkeit bedeute doppelte Frequenz. Falsch! Wegen der Wurzel brauchst du dafür die vierfache Steifigkeit."]),
("Zusammenfassung","Der Weg als Landkarte: Tragwerk, Modell, Bewegungsgleichung, Lösung. Aufgabe bleibt am Ende stehen",[
"Was haben wir heute geschafft? Aus dem Tragwerk wurde ein Modell mit Masse, Dämpfung und Steifigkeit. Newton lieferte die Bewegungsgleichung. Und ihre Lösung verrät uns den Takt: die Wurzel aus k durch m.",
"Und jetzt du! Ein Rahmen trägt vierzig Tonnen und hat eine Steifigkeit von sechzehntausend Kilonewton pro Meter. Wie lange dauert eine Schwingung? Rechne es aus, die Lösung steht in der Beschreibung!",
"Eine Sache stimmt aber noch nicht. Unser Turm würde nach dieser Rechnung ewig weiterschwingen! In Wirklichkeit kommt er zur Ruhe. Warum, und wie schnell? Das klären wir in Vorlesung zwei."])]
S=[];M=["# Vorlesung 1: Bewegungsgleichung und Eigenfrequenz","","Sprechertext mit Bildidee. Lösung der Schlussaufgabe steht ganz unten.",""]
for i,(k,b,ts) in enumerate(K):
    M+=[f"## {i+1}. {k}","",f"*Bild: {b}*",""]
    for j,t in enumerate(ts):
        S.append({"id":f"{chr(97+i)}{j+1}","kap":k,"t":t});M+=[t,""]
M+=["---","","**Lösung der Schlussaufgabe:** ω = √(16 000 / 40) = 20 rad/s, f = 3,18 Hz, T = 0,31 s",""]
# Aussprachehilfen für die Sprachsynthese
SAY={"c1":[("Baustatik","Bau-Statik")]}
for i in("j2","j7","l1","m2"):SAY[i]=[("Kilonewtonmeter","Kilo-Njuten-Meter"),("Kilonewton","Kilo-Njuten")]
SAY["m2"]=[("Kilonewton","Kilo-Newton")]
SAY["j2"]+=[("E I durch h hoch drei","E I, durch Ha hoch drei")]
SEED={"b3":2,"h1":2}
for x in S:
    if x["id"] in SAY:
        x["say"]=x["t"]
        for p,q in SAY[x["id"]]:x["say"]=x["say"].replace(p,q)
    if x["id"] in SEED:x["seed"]=SEED[x["id"]]
json.dump(S,open("script.json","w"),ensure_ascii=False,indent=0);open("skript.md","w").write("\n".join(M))
n=sum(len(s["t"]) for s in S);print(len(S),"Abschnitte",n,"Zeichen, ca.",round((n/15.3+len(S)*.7+10)/60,1),"min")
