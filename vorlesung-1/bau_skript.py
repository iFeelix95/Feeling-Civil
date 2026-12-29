"""Eine Quelle für beides: script.json (Vertonung) und skript.md (zum Lesen)."""
import json
K=[("Einstieg","Wasserturm in der Abenddämmerung, ein Seil zieht ihn zur Seite und wird gekappt",[
"Wir ziehen diesen Wasserturm mit einem Seil ein kleines Stück zur Seite. Und dann kappen wir das Seil.",
"Der Turm schwingt. Und zwar in einem ganz bestimmten Takt. Ziehen wir stärker, wird der Ausschlag größer. Der Takt bleibt gleich.",
"Woher kennt der Turm seinen Takt? Am Ende dieser Vorlesung kannst du ihn ausrechnen. Du brauchst dafür nur zwei Zahlen."]),
("Das Modell","Der Turm wird Schritt für Schritt zum Modell: Masse orange, Steifigkeit blau, Dämpfung rot",[
"Der echte Turm besteht aus Beton, Stahl und Wasser. So genau brauchen wir ihn nicht. Wir suchen das einfachste Modell, das sein Verhalten noch richtig beschreibt.",
"Fast die ganze Masse sitzt oben im Behälter. Also fassen wir sie in einem Punkt zusammen: der Masse m.",
"Der Schaft hält dagegen, wenn sich der Behälter verschiebt. Er wirkt wie eine Feder mit der Steifigkeit k. Sie sagt uns, wie viel Kraft wir für einen Meter Verschiebung bräuchten.",
"Und weil jede Schwingung irgendwann abklingt, kommt ein Dämpfer mit der Konstante c dazu.",
"Um die Lage der Masse zu beschreiben, genügt jetzt eine einzige Größe: die horizontale Verschiebung u. Das nennen wir einen Freiheitsgrad. Und das ganze Modell heißt Einmassenschwinger."]),
("Die Steifigkeit","Kragarm mit Kraft an der Spitze, daneben ein Rahmen. Formeln: k = 3EI/h³ und k = 24EI/h³",[
"Die Steifigkeit kennst du aus der Baustatik. Der Schaft ist ein Kragarm. Eine Kraft F an der Spitze verschiebt ihn um F mal h hoch drei, geteilt durch drei E I.",
"Steifigkeit ist Kraft durch Verschiebung. Also ist k gleich drei E I durch h hoch drei.",
"Achte auf das hoch drei. Ein doppelt so hoher Schaft ist nicht halb so steif, sondern achtmal weicher.",
"Auch die Lagerung zählt. Bei einem Rahmen mit starrem Riegel und zwei eingespannten Stützen ist k gleich vierundzwanzig E I durch h hoch drei. Das Modell bleibt gleich, nur die Zahl für k ändert sich."]),
("Die Bewegungsgleichung","Freigeschnittene Masse mit Kraftpfeilen, rechts wächst die Herleitung Zeile für Zeile (wie im Sample)",[
"Jetzt suchen wir eine Gleichung, die beschreibt, wie sich die Masse zu jedem Zeitpunkt bewegt.",
"Dafür schneiden wir die Masse frei. Von außen wirkt die zeitabhängige Last p von t. Dagegen halten die Federkraft und die Dämpfungskraft.",
"Nach rechts zählen wir die Verschiebung positiv. Dann liefert das zweite Newtonsche Gesetz: Last minus Federkraft minus Dämpfungskraft ist gleich Masse mal Beschleunigung.",
"Bei linear-elastischem Verhalten ist die Federkraft proportional zur Verschiebung. Bei viskoser Dämpfung ist die Dämpfungskraft proportional zur Geschwindigkeit.",
"Einsetzen, umstellen, fertig: Trägheit plus Dämpfung plus Steifigkeit ist gleich Last. Das ist die Bewegungsgleichung.",
"Mathematisch ist das eine lineare Differentialgleichung zweiter Ordnung. Anschaulich ist es ein Kräftegleichgewicht, das in jedem Augenblick gilt."]),
("Kurz mitdenken","Turm schwingt in Zeitlupe, Feder- und Dämpferpfeil laufen mit, 5 Sekunden Denkpause mit Countdown",[
"Halte kurz an und überlege: Wo im Schwingungszyklus ist die Federkraft null? Und wo die Dämpfungskraft?",
"Die Federkraft verschwindet in der Ruhelage, denn dort ist u gleich null. Die Dämpfungskraft verschwindet an den Umkehrpunkten. Dort steht der Turm für einen Moment still."]),
("Und das Eigengewicht?","Masse hängt an einer senkrechten Feder, sinkt um die statische Verschiebung ab und schwingt um diese neue Lage",[
"Vielleicht fragst du dich, wo das Eigengewicht bleibt. Schauen wir auf eine Masse, die senkrecht an einer Feder hängt.",
"Das Gewicht dehnt die Feder um die statische Verschiebung. In dieser Lage heben sich Gewicht und Federkraft genau auf.",
"Zählen wir u ab dieser Gleichgewichtslage, kürzt sich das Gewicht aus der Gleichung heraus. Es verschiebt die Mittellage, aber nicht den Takt."]),
("Die Lösung","Gleichung vereinfacht sich zu mü + ku = 0. Cosinus und Sinus werden als Kurven gezeichnet und addiert",[
"Zurück zu unserem Turm. Das Seil ist gekappt, die Last ist also null. Und die Dämpfung lassen wir heute weg, sie bekommt eine eigene Vorlesung.",
"Übrig bleibt: m mal Beschleunigung plus k mal u ist gleich null. Teilen wir durch m, dann sehen wir: Die Beschleunigung ist minus k durch m mal u.",
"Wir suchen also eine Funktion, die beim zweimaligen Ableiten wieder sich selbst ergibt, nur mit einem negativen Faktor. Genau das können Cosinus und Sinus.",
"Leiten wir Cosinus omega t zweimal ab, entsteht der Faktor minus omega Quadrat. Der Vergleich zeigt: Omega Quadrat muss k durch m sein.",
"Das ist das wichtigste Ergebnis dieser Vorlesung. Die Eigenkreisfrequenz ist die Wurzel aus k durch m.",
"Steifer heißt schneller. Schwerer heißt langsamer. Und wie stark wir am Anfang ziehen, kommt in der Formel gar nicht vor."]),
("Anfangsbedingungen","Zwei Startarten nebeneinander: loslassen und anstoßen. Danach Zeiger im Kreis, der die Kurve abrollt",[
"Offen ist noch, wie groß der Ausschlag wird. Das legt der Start fest, und zwar mit zwei Angaben: der Anfangsverschiebung u null und der Anfangsgeschwindigkeit v null.",
"Loslassen aus der Ruhe ergibt einen reinen Cosinus. Ein Stoß aus der Ruhelage ergibt einen reinen Sinus mit der Amplitude v null durch omega.",
"Passiert beides zugleich, addieren sich die zwei Anteile wieder zu einer einzigen Schwingung. Ihre Amplitude folgt aus dem Satz des Pythagoras: die Wurzel aus u null Quadrat plus v null durch omega im Quadrat."]),
("Omega, f und T","Zeiger dreht sich, daneben die Schwingung des Turms. ω, f und T werden an der Kurve abgemessen",[
"Drei Größen beschreiben denselben Takt. Die Kreisfrequenz omega misst den Winkel pro Sekunde, in Radiant pro Sekunde.",
"Die Frequenz f zählt die vollen Schwingungen pro Sekunde, in Hertz. Eine volle Schwingung sind zwei Pi. Also ist f gleich omega durch zwei Pi.",
"Und die Periode T ist die Dauer einer vollen Schwingung. Sie ist eins durch f."]),
("Beispiel: unser Wasserturm","Datenblatt am Turm: m = 200 t, h = 20 m, E = 30 000 MN/m², I = 1,78 m⁴. Rechnung entsteht Zeile für Zeile",[
"Rechnen wir unseren Turm durch. Der gefüllte Behälter wiegt zweihundert Tonnen. Der Schaft ist zwanzig Meter hoch und aus Stahlbeton. E und I stehen im Bild.",
"Schritt eins, die Steifigkeit. Drei E I durch h hoch drei ergibt rund zwanzigtausend Kilonewton pro Meter.",
"Schritt zwei, die Eigenkreisfrequenz. Hier passieren die meisten Fehler, deshalb rechnen wir in Newton und Kilogramm. Zwanzig Millionen durch zweihunderttausend ist hundert. Die Wurzel daraus: zehn Radiant pro Sekunde.",
"Schritt drei, Frequenz und Periode. Zehn durch zwei Pi sind rund eins Komma sechs Hertz. Eine Schwingung dauert also etwa null Komma sechs Sekunden.",
"Jetzt der Start: Der Turm ist zwei Zentimeter ausgelenkt und bewegt sich mit fünfzehn Zentimetern pro Sekunde nach außen. Der zweite Anteil ist dann fünfzehn durch zehn, also eins Komma fünf Zentimeter.",
"Pythagoras liefert die Amplitude: zwei Komma fünf Zentimeter.",
"Und was bringt uns das? Mal Steifigkeit sind das fünfhundert Kilonewton an der Spitze. Mal zwanzig Meter Höhe ergibt das zehntausend Kilonewtonmeter am Fuß. Aus einer Schwingung ist eine Bemessungsgröße geworden."]),
("Stimmt das Modell?","Behälter leert sich, der Turm schwingt schneller. Danach leuchtet der Schaft auf: auch er hat Masse",[
"Was passiert, wenn der Behälter leer ist und nur noch achtzig Tonnen wiegt? Schätze zuerst: Wird der Turm schneller oder langsamer?",
"Er wird schneller, zweieinhalb statt eins Komma sechs Hertz. Ein und dasselbe Bauwerk kann also verschiedene Eigenfrequenzen haben.",
"Und wo ist unser Modell ungenau? Wir haben die Masse des Schafts vernachlässigt. Rechnet man sie näherungsweise mit, sinkt die Frequenz hier um rund fünf Prozent. Für eine erste Abschätzung ist das in Ordnung. Aber man muss es wissen."]),
("Typische Fehler","Drei Karten mit durchgestrichener und richtiger Variante",[
"Drei Fehler solltest du vermeiden. Erstens: Kilonewton und Kilogramm mischen. Nimm Newton mit Kilogramm, oder Kilonewton mit Tonnen.",
"Zweitens: omega und f verwechseln. Dazwischen liegt der Faktor zwei Pi, also mehr als sechs.",
"Drittens: glauben, doppelte Steifigkeit bedeute doppelte Frequenz. Wegen der Wurzel brauchst du dafür die vierfache Steifigkeit."]),
("Zusammenfassung","Der Weg als Landkarte: Tragwerk, Modell, Bewegungsgleichung, Lösung. Aufgabe bleibt am Ende stehen",[
"Fassen wir zusammen. Aus dem Tragwerk wurde ein Modell mit Masse, Dämpfung und Steifigkeit. Newton lieferte die Bewegungsgleichung. Und ihre Lösung zeigte uns den Takt: die Wurzel aus k durch m.",
"Jetzt du: Ein Rahmen trägt vierzig Tonnen und hat eine Steifigkeit von sechzehntausend Kilonewton pro Meter. Wie lange dauert eine Schwingung? Die Lösung steht in der Beschreibung.",
"Unser Turm würde nach dieser Rechnung ewig weiterschwingen. In Wirklichkeit kommt er zur Ruhe. Warum, und wie schnell, klären wir in Vorlesung zwei."])]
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
SEED={"j2":5,"j7":5,"l1":5,"m2":3}
for x in S:
    if x["id"] in SAY:
        x["say"]=x["t"]
        for p,q in SAY[x["id"]]:x["say"]=x["say"].replace(p,q)
    if x["id"] in SEED:x["seed"]=SEED[x["id"]]
json.dump(S,open("script.json","w"),ensure_ascii=False,indent=0);open("skript.md","w").write("\n".join(M))
n=sum(len(s["t"]) for s in S);print(len(S),"Abschnitte",n,"Zeichen, ca.",round((n/15.3+len(S)*.7+10)/60,1),"min")
