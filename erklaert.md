# Mein Code, Zeile für Zeile

Mein eigener Code, kommentiert zum Nachlesen:

| Teil | Inhalt |
|---|---|
| **Teil 1** | die vier Wiederholungsaufgaben (Woche 0–2) |
| **Teil 2** | Problem Set 3 — fuel, taqueria, grocery, outdated (Woche 3) |
| **Teil 3** | Woche 4 — Mitschrieb aus der Vorlesung (Libraries) |
| **Teil 4** | Problem Set 4 — alle sechs Aufgaben (Woche 4) |
| **Teil 5** | Woche 5 — Mitschrieb aus der Vorlesung (Unit Tests) |
| **Teil 6** | Problem Set 5 — Tests für meine alten Programme |
| **Teil 7** | Woche 6 — Mitschrieb aus der Vorlesung (Dateien) |
| **Teil 8** | Problem Set 6 — lines, pizza, scourgify, shirt |
| **Teil 9** | Woche 7 — Mitschrieb aus der Vorlesung (Reguläre Ausdrücke) |
| **Teil 10** | Problem Set 7 — bisher numb3rs |

**Achtung:** So dicht kommentiert man echten Code **nicht**. Das hier ist
Lernmaterial. In den richtigen `.py`-Dateien erklären Kommentare nur das
*Warum*, nicht das *Was* — steht so im Spickzettel unter Stil.

---

## Erst die Schreibweisen

Die drei Klammerarten bedeuten verschiedene Dinge. Das ist die häufigste
Verwechslung am Anfang:

| Schreibweise | heißt | Beispiel |
|---|---|---|
| `name(...)` | **etwas tun** — eine Funktion aufrufen | `int("5")`, `len(teile)` |
| `name[...]` | **etwas herausholen** — Position oder Schlüssel | `teile[1]`, `zaehler["Rohr"]` |
| `{...}` | ein **Dictionary** anlegen | `zaehler = {}` ist ein leeres |
| `[...]` allein | eine **Liste** anlegen | `["a", "e", "i"]` |

Und die drei Gleichheitszeichen:

| | heißt |
|---|---|
| `=` | **festlegen**: links bekommt den Wert von rechts |
| `==` | **fragen**: sind die beiden gleich? Antwort True oder False |
| `+=` | **dazuaddieren**: `x += 3` ist dasselbe wie `x = x + 3` |

---

# Teil 1 — Die vier Wiederholungsaufgaben

## Aufgabe 1 — druck.py

```python
# Druck in psi umrechnen, 1 bar = 14.5038 psi

def main():                                    # legt die Funktion main an;
                                               # ausgeführt wird sie erst unten
    psi = convert(input("Geben Sie den Druck in bar ein: "))
    #     ^^^^^^^ ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    #     |       input() fragt den Benutzer und gibt dessen
    #     |       Eingabe als TEXT zurück, z.B. "5 bar"
    #     |
    #     convert() bekommt diesen Text, rechnet, und gibt
    #     eine Zahl zurück. Die landet links in psi.

    print(f"{psi:.2f} psi")
    #       ^^^^^^^^^^
    #       f-String: {psi} wird durch den Wert ersetzt.
    #       :.2f heißt "als Kommazahl mit 2 Nachkommastellen"
    #       Aus 72.519 wird so 72.52


def convert(druck):                # druck ist der PARAMETER:
                                   # das, was von außen hereinkommt.
                                   # Innerhalb dieser Funktion heißt
                                   # die Eingabe eben druck.

    bar = druck.split(" ")[0]
    #         ^^^^^^^^^^^^ ^^^
    #         |            [0] holt den ERSTEN Eintrag heraus.
    #         |            Gezählt wird ab 0, nicht ab 1.
    #         |
    #         .split(" ") zerschneidet den Text an jedem Leerzeichen
    #         und gibt eine LISTE zurück:
    #         "5 bar"  ->  ["5", "bar"]
    #         Zusammen also: bar = "5"   (noch Text!)

    return float(bar) * 14.5038
    #      ^^^^^^ ^^^^^^^^^^^^^^
    #      |      float() macht aus dem Text "5" die Zahl 5.0.
    #      |      Ohne das ginge die Multiplikation nicht.
    #      |
    #      return beendet die Funktion und reicht das Ergebnis
    #      dorthin zurück, wo convert() aufgerufen wurde.


main()                             # DAS startet das Programm.
                                   # Ohne diese Zeile passiert gar nichts -
                                   # def legt nur an, ruft nicht auf.
```

**Der Kern dieser Aufgabe:** Wie zwei Funktionen zusammenarbeiten. `main`
reicht etwas hinein, `convert` rechnet und reicht ein Ergebnis zurück.
Was in `convert` an Variablen entsteht, sieht `main` **nicht** — nur das,
was `return` herausgibt.

---

## Aufgabe 2 — klasse.py

```python
hoehe = float(input("Lagerguthoehe in m: "))
#       ^^^^^ ^^^^^
#       |     input() liefert IMMER Text, auch bei "2.5"
#       |
#       float() macht daraus die Kommazahl 2.5.
#       Mit Text könnte man nicht vergleichen.

if hoehe > 9:                      # Python prüft von OBEN nach UNTEN
    print("Sonderfall")            # und nimmt den ERSTEN Zweig, der zutrifft

elif hoehe >= 6:                   # hier ist schon klar: hoehe ist NICHT > 9,
    print("Klasse 3")              # sonst wäre Python gar nicht hier.
                                   # Die obere Grenze ist also geschenkt.

elif hoehe >= 3:                   # und hier: nicht > 9 und nicht >= 6,
    print("Klasse 2")              # also automatisch unter 6

else:                              # else nimmt KEINE Bedingung.
    print("Klasse 1")              # Alles, was übrig bleibt, landet hier
```

**Der Kern:** In einer `elif`-Kette weiß jeder Zweig schon, dass alle
vorherigen nicht zutrafen. Von groß nach klein geprüft braucht man deshalb
nur die **untere** Grenze je Zweig.

> **Mein Fehler dabei:** Ich hatte erst `hoehe == 6` statt `hoehe >= 6`
> geschrieben. `==` trifft nur bei **exakt** 6 zu — 7, 8 und 9 fielen
> durch bis zum `else` und landeten in Klasse 1.

---

## Aufgabe 3 — material.py

```python
zaehler = {}                       # leeres Dictionary. Die geschweiften
                                   # Klammern machen es zum Dictionary.
                                   # Es steht VOR der Schleife, damit es
                                   # alle Durchläufe überlebt.

while True:                        # läuft endlos - nur sinnvoll mit break
    material = input("Material: ").strip().lower()
    #                              ^^^^^^^ ^^^^^^^
    #                              |       .lower() macht alles klein,
    #                              |       damit "Rohr" und "rohr" als
    #                              |       dasselbe gezählt werden
    #                              |
    #                              .strip() entfernt Leerzeichen am Anfang
    #                              und Ende. "  Rohr  " wird zu "Rohr"

    if material == "":             # "" ist LEERER Text (zwei Anführungs-
        break                      # zeichen, nichts dazwischen).
                                   # break verlässt die Schleife sofort.

    if material in zaehler:        # in fragt bei einem Dictionary die
                                   # SCHLÜSSEL ab: "kommt dieses Material
                                   # schon als Schlüssel vor?"

        zaehler[material] += 1     # ja -> den vorhandenen Wert um 1 erhöhen
        #       ^^^^^^^^
        #       in den eckigen Klammern steht der SCHLÜSSEL

    else:
        zaehler[material] = 1      # nein -> neu anlegen, Startwert 1.
                                   # Ohne diesen Zweig bliebe das Dictionary
                                   # ewig leer: += 1 bräuchte ja einen Wert,
                                   # zu dem es addieren kann.

for name, anzahl in zaehler.items():
#   ^^^^  ^^^^^^          ^^^^^^^^
#   |     |               .items() liefert pro Durchlauf ZWEI Dinge
#   |     |
#   |     der zweite Name bekommt den WERT
#   |
#   der erste Name bekommt den SCHLÜSSEL - immer in dieser Reihenfolge,
#   egal wie man die beiden nennt

    print(f"{name}: {anzahl}")
```

So sieht das Dictionary nach drei Eingaben aus:

```
Eingaben: Sprinklerkopf, Rohr, Sprinklerkopf

zaehler = {"sprinklerkopf": 2, "rohr": 1}
            ^^^^^^^^^^^^^   ^   ^^^^   ^
            Schlüssel    Wert   Schlüssel  Wert
```

**Der Kern:** Das Zählmuster — prüfen ob bekannt, erhöhen oder neu anlegen.
Das steckt in jedem Programm, das etwas zusammenzählt.

---

## Aufgabe 4 — stueckliste.py

Die Kür. Alles aus Woche 0 bis 2 zusammen.

```python
def main():
    zaehler = {}                   # leeres Dictionary für Artikel -> Menge

    while True:
        position = input("Position: ").strip()
        #          Beispiel-Eingabe: "Sprinklerkopf 12"

        if position == "fertig":
            break                  # Abbruchwort -> raus aus der Schleife

        if not ist_brauchbar(position):
        #  ^^^ ^^^^^^^^^^^^^^^^^^^^^^^
        #  |   ruft die Prüffunktion auf. Die gibt True oder False zurück.
        #  |
        #  not dreht die Antwort um: "wenn sie NICHT brauchbar ist"
            continue
        #   continue überspringt den Rest dieses Durchlaufs und fragt
        #   gleich wieder. Der Gegenspieler von break:
        #   break = Schleife beenden, continue = diesen Durchlauf beenden

        artikel, menge = position.split(" ")
        #       ^^^^^^   ^^^^^^^^^^^^^^^^^^^
        #       |        split liefert eine Liste mit zwei Teilen
        #       |
        #       ZWEI Namen links: der erste Teil geht in artikel,
        #       der zweite in menge. Die Anzahl muss passen,
        #       sonst gibt es einen ValueError.
        #       -> "Sprinklerkopf 12" wird zu artikel="Sprinklerkopf"
        #          und menge="12"   (menge ist noch TEXT!)

        menge = int(menge)         # aus dem Text "12" die Zahl 12 machen.
                                   # Ohne das würde += Texte aneinander-
                                   # hängen statt zu addieren.

        if artikel in zaehler:     # schon bekannt? Gefragt wird nach
                                   # ARTIKEL - demselben, das auch als
                                   # Schlüssel hineingelegt wird
            zaehler[artikel] += menge      # ja  -> Menge dazuaddieren
        else:
            zaehler[artikel] = menge       # nein -> mit dieser Menge anfangen

    # ---- ab hier ist die Schleife vorbei, die Eingabe ist durch ----

    gesamt = 0                     # Zähler für die Summe, startet bei 0.
                                   # VOR der Schleife, damit er mitwächst.

    print()                        # print ohne Inhalt = nur eine Leerzeile

    for artikel, menge in zaehler.items():
        print(f"{artikel}: {menge}")       # eine Zeile je Artikel
        gesamt += menge                    # und die Menge zur Summe addieren

    print(f"Gesamt: {gesamt}")
    # Diese Zeile steht NICHT eingerückt - sie gehört nicht mehr zur
    # Schleife. Eingerückt käme sie nach jedem Artikel.


def ist_brauchbar(zeile):          # beantwortet eine Ja/Nein-Frage.
                                   # Namen mit is_/ist_ sind dafür üblich.

    teile = zeile.split(" ")       # "Rohr 40"      -> ["Rohr", "40"]
                                   # "Rohr"         -> ["Rohr"]
                                   # "Rohr 3 Stueck"-> ["Rohr", "3", "Stueck"]
                                   # Diese Zeile scheitert NIE.

    if len(teile) != 2:            # len() zählt hier die TEILE der Liste,
        return False               # nicht die Zeichen.
                                   # != heißt "ungleich".
                                   # return False beendet die Funktion sofort.

    if not teile[1].isdigit():     # teile[1] ist der ZWEITE Eintrag
        return False               # (ab 0 gezählt).
                                   # .isdigit() fragt: nur Ziffern drin?

    return True                    # wird nur erreicht, wenn KEINE der
                                   # beiden Prüfungen zugeschlagen hat


main()
```

**Der Kern:** Die Ausgabe steht nur an **einer** Stelle, in `main`. Die
Prüffunktion entscheidet nur und gibt True oder False zurück. Kommt eine
dritte Regel dazu, fasst man die anderen nicht an.

---

## Aufgabe 4, zweite Fassung — stueckliste2.py

`main` ist identisch, nur die Prüffunktion ist anders — mit den Mitteln
aus Woche 3:

```python
def ist_brauchbar2(zeile):
    try:                           # "versuch das hier, es kann schiefgehen"

        artikel, menge = zeile.split(" ")
        # genau die Zeile aus main. Sie wirft von selbst einen ValueError,
        # wenn NICHT genau zwei Teile herauskommen:
        #   "Rohr"          -> not enough values to unpack
        #   "Rohr 3 Stueck" -> too many values to unpack

        int(menge)
        # auch die aus main. Wirft ValueError bei "zwei" oder "40.5".
        # Kein "=" davor: das Ergebnis interessiert hier nicht,
        # nur OB es klappt.

    except ValueError:             # fängt BEIDE Fälle ab - beide sind
        return False               # ValueError, obwohl sie an verschiedenen
                                   # Zeilen entstehen

    return True                    # kein Fehler aufgetreten -> brauchbar
```

**Der Unterschied zur ersten Fassung:** Die `if`-Variante baut die
Bedingungen von Hand nach. Die `try`-Variante prüft mit **genau den
Operationen**, die `main` danach ausführt — sie kann also nicht
auseinanderlaufen, wenn `main` sich ändert.

**Und ein echter Unterschied im Ergebnis:**

| Eingabe | mit `if` | mit `try` |
|---|---|---|
| `Rohr -5` | False | True |

`"-5".isdigit()` ist `False` (das Minus ist keine Ziffer), `int("-5")`
funktioniert aber. Beide Fassungen sind richtig — sie beantworten nur
leicht verschiedene Fragen. Welche man will, ist eine fachliche
Entscheidung: darf eine Menge negativ sein?

---

## Was in allen vier aus Teil 1 vorkommt

| Baustein | wofür |
|---|---|
| `input()` | fragt den Benutzer, liefert **immer** Text |
| `int()` / `float()` | macht aus Text eine Zahl |
| `.strip()` | Leerzeichen außen weg |
| `.split(" ")` | zerlegt Text in eine **Liste** |
| `f"...{x}..."` | setzt Werte in Text ein |
| `while True` + `break` | wiederholen bis zum Abbruchwort |
| `in` | kommt das vor? (Liste: Einträge, Dictionary: Schlüssel) |
| `{}` + `[schlüssel]` | Dictionary anlegen und darauf zugreifen |
| `.items()` | Schlüssel **und** Wert durchlaufen |
| `def` + `return` | Arbeit auslagern und Ergebnis zurückgeben |

Wer diese zehn Zeilen versteht, kann die vier Programme lesen — und die
meisten kleinen Programme überhaupt.

---

# Teil 2 — Problem Set 3 (Woche 3)

Alle vier benutzen `try`/`except`. Das ist das Thema der Woche: **nicht
prüfen, ob etwas gutgehen wird, sondern es versuchen und den Fehler
auffangen.**

## Aufgabe 1 — fuel.py

```python
while True:
    # "wiederhole für immer". Der Ausstieg ist das break weiter unten.
    try:
        # "versuch das". Geht dabei etwas schief, springt Python sofort
        # nach unten ins except, statt abzustürzen.

        x, y = input("Fraction: ").split("/")
        #  ^^^^                    ^^^^^^^^^^
        #  |                       zerlegt "3/4" in die Liste ["3", "4"]
        #  |
        #  zwei Namen links verlangen GENAU zwei Teile. Bei "3/4/5" oder
        #  bei "3" gibt es hier einen ValueError.

        x = int(x)
        y = int(y)
        # "3" wird zu 3. Vorher ist es Text, mit Text kann man nicht
        # rechnen. Bei "drei" gibt es hier den ValueError.

        if x > y:
            continue
        # continue = "Rest überspringen, nächster Durchlauf".
        # Ein Tank kann nicht voller als voll sein. Das ist KEIN Fehler,
        # den Python melden würde — 5/4 rechnet sich sauber aus. Dass es
        # fachlich unmöglich ist, weiß nur ich. Also ein if.

        fuel =  round(x / y *100)
        # x / y ergibt 0.75, mal 100 sind 75.0, round() macht 75 daraus.
        # Bei y = 0 entsteht hier der ZeroDivisionError.

        if fuel <= 1:
            print("E")
        elif fuel >= 99:
            print("F")
        else:
            print(f"{fuel}%")
        # Sonderfälle zuerst, der Normalfall ins else.

        break
        # raus aus der Schleife. Steht INNERHALB des try — wird also nur
        # erreicht, wenn vorher nichts schiefgegangen ist.

    except (ValueError, ZeroDivisionError):
        pass
    # Die runde Klammer fasst zwei Fehlerarten zusammen: beide sollen
    # dasselbe bewirken. pass = "tu nichts" — es gibt auch nichts zu tun.
    # Das break wurde nicht erreicht, also fragt die Schleife von selbst
    # noch einmal.
```

**Die Einsicht aus dieser Aufgabe:** es gibt zwei Arten von schlechten
Eingaben. Die eine wirft einen Fehler (`except`), die andere rechnet sich
sauber aus und ist trotzdem falsch (`if` + `continue`).

## Aufgabe 2 — taqueria.py

```python
menu = {"Baja Taco": 4.25, "Burrito": 7.50, "Bowl": 8.50, "Nachos": 11.00,
        "Tortilla Salad": 8.00, "Quesadilla": 8.50, "Super Burrito": 8.50,
        "Super Quesadilla": 9.50, "Taco": 3.00}
# Ein Dictionary: links der Name (Schlüssel), rechts der Preis (Wert).
# Die Daten stehen HIER, nicht in neun if-Zweigen. Deshalb reicht unten
# eine einzige Zeile für alle neun Gerichte.

gesamt = 0
# Der Sammelbehälter. Muss VOR der Schleife stehen — sonst wäre er bei
# jedem Durchlauf wieder 0 und die Summe würde nie wachsen.

while True:
    try:
        item = input("Item: ").strip().title()
        #                      ^^^^^^^ ^^^^^^^
        #                      |       "baja taco" wird zu "Baja Taco":
        #                      |       jedes Wort groß, Rest klein. Genau
        #                      |       die Schreibweise der Schlüssel oben.
        #                      Leerzeichen außen weg
        #
        # Hier entsteht der EOFError, wenn der Benutzer Strg+Z drückt.

        if item in menu:
            # in fragt bei einem Dictionary die SCHLÜSSEL ab, nie die Werte.
            gesamt += menu[item]
            # menu[item] holt den Preis, += legt ihn auf gesamt drauf.
            print(f"Total: ${gesamt:.2f}")
            # :.2f = immer zwei Stellen nach dem Komma. Ohne das stünde
            # da "Total: $11.5" statt "$11.50".

        # Kein else: unbekannte Eingaben werden still ignoriert. So will
        # es die Aufgabe.

    except EOFError:
        break
    # EOFError ist hier KEINE Panne. Strg+Z heißt "ich bin fertig".
    # Exceptions melden ungewöhnliche Situationen, nicht nur Fehler.
```

> **Stolperstein.** `.title` ohne Klammern tut nichts. Die Klammern sind
> das "wende es an". Ohne sie landet die *Methode selbst* in der Variablen,
> und `item in menu` findet dann nie etwas.

> **Auf Windows** ist es **Strg+Z und dann Enter**, nicht Strg+D wie in der
> englischen Aufgabe.

## Aufgabe 3 — grocery.py

```python
zaehler = {}
# Leeres Dictionary. Die Namen kennt das Programm vorher NICHT — anders
# als bei taqueria. Was eingetippt wird, kommt hinein.

while True:
    try:
        item = input().strip().upper()
        # input() ohne Beschriftung, weil die Aufgabe keine will.
        # .upper() macht "milk" und "MILK" zum gleichen Schlüssel.
    except EOFError:
        break
    # Wichtig: NUR das input() steht im try. Alles danach kann keinen
    # EOFError mehr werfen, also hat es dort nichts zu suchen.

    if item in zaehler:
        zaehler[item] += 1
        # schon gesehen: um eins hoch
    else:
        zaehler[item] = 1
        # zum ersten Mal: mit 1 anlegen
    # Dieses Muster — erst prüfen, dann hochzählen oder anlegen — IST der
    # Zähler. Ohne das else gäbe es beim ersten Mal einen KeyError, weil
    # man nichts hochzählen kann, was es noch nicht gibt.

for name in sorted(zaehler):
    # sorted() auf ein Dictionary liefert die SCHLÜSSEL alphabetisch,
    # als Liste. Die Werte sind darin nicht enthalten.
    print(f"{zaehler[name]} {name}")
    # Deshalb hier nachschlagen: zaehler[name] holt die Anzahl.
```

> **Stolperstein.** `sorted(zaehler).items()` geht nicht. `sorted()` gibt
> eine **Liste** zurück, und eine Liste hat kein `.items()` — das haben nur
> Dictionaries. Entweder durch die sortierten Schlüssel laufen und einzeln
> nachschlagen (so wie oben), oder `sorted(zaehler.items())`.

**Der Unterschied zu taqueria:** dort gibt es einen Katalog und nur was
darin steht zählt. Hier gibt es keinen — alles Eingetippte zählt. Die
Aufgabe entscheidet das, nicht die vorige Lösung.

## Aufgabe 4 — outdated.py

```python
months = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
# Die Reihenfolge ist die Information. Position 0 ist January, Position 8
# ist September — die Liste IST die Umrechnungstabelle.

while True:
    try:
        date = input("Date: ").strip()
        # Erst speichern. Der Text wird ZWEIMAL gebraucht: einmal für die
        # Frage nach dem Format, einmal zum Zerlegen.

        if "/" in date:
            # Kommt irgendwo ein Schrägstrich vor? Dann Zahlenformat.
            month, day, year = date.split("/")
            # date, nicht input(date) — der Text liegt schon da.
            # Monat zuerst: 8/9/1636 ist der 9. August, nicht der 8. September.

        else:
            # Kein Schrägstrich, also Wortformat: September 8, 1636
            monthday, year = date.split(", ")
            # Trennzeichen ", " MIT Leerzeichen, sonst klebt es am Jahr.
            # Ergebnis ["September 8", "1636"] — zwei Teile, zwei Namen.
            # "8 September 1636" hat kein Komma, gibt nur EIN Teil und
            # damit einen ValueError. Genau richtig: das Format ist falsch.

            month, day = monthday.split(" ")
            # "September 8" wird zu ["September", "8"]

            month = months.index(month) + 1
            # .index() liefert die Position: 8 für September. Gezählt wird
            # ab 0, Monate ab 1, also + 1.
            # Steht der Name nicht in der Liste ("Jan"), wirft .index()
            # einen ValueError — die Abkürzung wird dadurch von selbst
            # abgelehnt, ohne eine einzige zusätzliche Zeile.

        month = int(month)
        day = int(day)
        year = int(year)
        # Ab hier wieder GEMEINSAM. Beide Zweige haben dieselben drei
        # Namen gefüllt, deshalb steht der Rest nur einmal da.
        # int() auf eine Zahl ist harmlos: int(9) ist 9.

        if not 1 <= month <= 12 or not 1 <= day <= 31:
            continue
        # Wieder die Regel, die kein Fehler ist — wie x > y bei fuel.py.
        # 13/8/1636 rechnet sich sauber aus, es gibt den Monat nur nicht.
        # 1 <= month <= 12 ist die GUTE Aussage, not dreht sie um.

        print(f"{year}-{month:02}-{day:02}")
        # :02 = mindestens zwei Stellen, vorne mit Null auffüllen.
        # Aus 9 wird 09. Ohne das stünde da "1636-9-8".
        break

    except ValueError:
        pass
    # EIN except für fünf verschiedene Quellen:
    #   "neun/acht/1636"      int() auf keine Zahl
    #   "9/8"                 zwei Teile, drei Namen
    #   "8 September 1636"    fehlendes Komma, ein Teil statt zwei
    #   "Jan 1, 1970"         Monatsname nicht in der Liste
    #   "September 8 1636"    fehlendes Komma
    # Alle melden ValueError, alle sollen dasselbe bewirken: nochmal fragen.
```

---

## Was in Teil 2 neu dazukam

| Baustein | wofür |
|---|---|
| `try:` / `except:` | versuchen statt vorher prüfen |
| `except (A, B):` | zwei Fehlerarten, dieselbe Reaktion |
| `pass` | "tu nichts" — hier: einfach nochmal fragen |
| `EOFError` | Strg+Z: der Benutzer ist fertig, keine Panne |
| `continue` | Rest überspringen, nächster Durchlauf |
| `.index()` | an welcher Stelle steht der Wert in der Liste? |
| `sorted(...)` | Schlüssel alphabetisch, als **Liste** |
| `:.2f` / `:02` | Nachkommastellen / führende Null |
| `if … else` als Weiche | zwei Eingabeformen, ein gemeinsamer Schluss |

**Der Kerngedanke der Woche:** vorher jede Möglichkeit abzufragen wird bei
mehr als zwei Fällen unübersichtlich. Stattdessen macht man es einfach —
und fängt auf, wenn es schiefgeht. Auf Englisch heißt das *easier to ask
for forgiveness than permission*: lieber um Verzeihung bitten als um
Erlaubnis fragen.

**Und der Gegenpunkt, der genauso wichtig ist:** nicht jede falsche Eingabe
ist ein Fehler. `5/4` und `13/8/1636` rechnen sich sauber aus. Dass ein
Tank nicht überlaufen und ein Jahr nicht dreizehn Monate haben kann, ist
Fachwissen — das prüft man selbst, mit einem `if`.

---

# Teil 3 — Woche 4, Mitschrieb (Libraries)

Anders als Teil 1 und 2: das sind **keine** eigenen Lösungen, sondern die
Beispiele aus der Vorlesung, mitgetippt. Problem Set 4 kommt danach.

In den Dateien stehen die Zwischenstufen als Kommentar, mit `----` getrennt.
Unten steht jeweils die Endfassung — die ist hier erklärt.

## generate.py — random

```python
import random
# Holt die Bibliothek. Ab jetzt steht random.* zur Verfügung.
# random ist mitgeliefert, braucht also kein pip install.

cards = ["Jack", "Queen", "King"]

random.shuffle(cards)
# Mischt die Liste AN IHREM PLATZ und gibt NICHTS zurück.
# Deshalb kein "cards = random.shuffle(cards)" - daraus wuerde None.

for card in cards:
    print(cards)       # <-- HIER STECKT EIN FEHLER
```

> **Der Fehler.** `print(cards)` gibt die **ganze Liste** aus, und zwar
> dreimal, weil die Schleife dreimal läuft:
>
> ```
> ['Queen', 'Jack', 'King']
> ['Queen', 'Jack', 'King']
> ['Queen', 'Jack', 'King']
> ```
>
> Gemeint war `print(card)` — das einzelne Element dieses Durchlaufs:
>
> ```
> Queen
> Jack
> King
> ```
>
> `card` ist die Schleifenvariable, `cards` die Liste. Ein Buchstabe
> Unterschied. Das macht jeder einmal.

Die drei Werkzeuge aus `random`, die im Video vorkamen:

| | |
|---|---|
| `random.choice(liste)` | **ein** Element zufällig herausziehen |
| `random.randint(1, 10)` | ganze Zahl von 1 bis 10, beide Grenzen dabei |
| `random.shuffle(liste)` | Liste mischen, an ihrem Platz |

## average.py — statistics

```python
import statistics

print(statistics.mean([100, 90]))
# mean = Mittelwert. (100 + 90) / 2 = 95.0
# Kommt IMMER als Kommazahl zurueck, auch wenn es glatt aufgeht.
```

Dasselbe Muster wie bei `random`: Bibliothek, Punkt, Werkzeug, Klammern.
Wer das einmal sieht, kann jede Bibliothek benutzen.

## name.py — sys.argv

```python
import sys

if len(sys.argv) < 2:
    sys.exit("Too few arguments")
# sys.argv ist eine LISTE mit dem, was im Terminal stand.
# Position 0 ist IMMER die Datei selbst, ab 1 kommen die Argumente.
#
#   python name.py            -> ["name.py"]              Laenge 1
#   python name.py Yusuf      -> ["name.py", "Yusuf"]     Laenge 2
#
# Weniger als 2 heisst also: es wurde kein Name mitgegeben.
#
# sys.exit("...") gibt die Meldung aus UND beendet das Programm.
# Ein print allein wuerde weiterlaufen - und dann unten auf argv[1]
# zugreifen, das es nicht gibt. IndexError.

for arg in sys.argv[1:]:
    print("Hello, my name is", arg)
# [1:] ist ein AUSSCHNITT ab Position 1 - alles ausser dem Dateinamen.
# Damit funktioniert es fuer beliebig viele Namen:
#   python name.py Yusuf Frances   -> zwei Zeilen Ausgabe
```

**Warum `if` und nicht `try`?** Beides wäre richtig. Bei `argv` ist das `if`
üblicher, weil man die Länge einer Liste gefahrlos abfragen kann — dafür
braucht man kein `try`. Umgekehrt bei `int()`: da *muss* man es versuchen,
weil es keine Frage gibt, die vorher sicher antwortet.

**Und der Sinn der ganzen Sache:** das Programm fragt nicht mehr nach, es
bekommt alles beim Start mitgeliefert. `git commit -m "..."` ist genau
dasselbe Prinzip — `-m` und der Text sind `argv`.

## itunes.py — requests und JSON

```python
import json
import requests
import sys
# requests ist NICHT mitgeliefert: pip install requests war noetig.

if len(sys.argv) != 2:
    sys.exit()
# != 2 heisst: genau ein Suchbegriff, nicht null und nicht zwei.
# sys.exit() ohne Text beendet still.

response = requests.get("https://itunes.apple.com/search?entity=song&limit=50&term=" + sys.argv[1])
# Das + klebt den Suchbegriff hinten an die Adresse.
# requests.get(adresse) tut genau das, was der Browser tut:
# Adresse hin, Antwort zurueck. Es wird NICHTS runtergeladen,
# es gibt KEINE Datei - die Antwort ist Text.
# limit=50 heisst: bis zu 50 Treffer statt nur einem.

o = response.json()
# Macht aus dem Antwort-Text echte Python-Dictionaries und -Listen.
# Erst damit kann man einzelne Werte herausholen.

for result in o["results"]:
    print(result["trackName"])
```

Die letzten zwei Zeilen sind der schwierigste Teil der Woche, deshalb
ausführlich. Die Antwort von Apple ist **verschachtelt**:

```
o                      ein Dictionary
o["results"]           eine LISTE von Treffern
o["results"][0]        ein Dictionary - der erste Treffer
o["results"][0]["trackName"]   der Songtitel darin
```

Also: über die Liste laufen, und in jedem Durchlauf aus dem Dictionary den
einen Wert holen.

```python
for result in o["results"]:       # result ist jeweils EIN Treffer-Dictionary
    print(result["trackName"])    # daraus nur der Titel
```

**Das Vorgehen, wenn man eine fremde Antwort auswerten will:** erst mit
`json.dumps(o, indent=2)` ausgeben und **anschauen**, dann den Weg zum
gewünschten Wert heraussuchen. Blind raten geht schief, weil jeder Dienst
seine Antwort anders aufbaut.

## sayings.py und say.py — eigene Module

Zwei Dateien, die zusammenarbeiten. **sayings.py** ist die Werkzeugkiste:

```python
def main():
    hello("world")
    goodbye("world")
# Das ist, was passieren soll, wenn man DIESE Datei direkt startet.


def hello(name):
    print(f"hello, {name}")


def goodbye(name):
    print(f"goodbye, {name}")


if __name__ == "__main__":
    main()
# Hier steckt der ganze Trick, siehe unten.
```

**say.py** benutzt sie:

```python
import sys

from sayings import hello
# Holt NUR hello aus der Datei sayings.py.
# Jede .py-Datei ist ein Modul und kann importiert werden -
# da ist kein Unterschied zu random oder requests.

if len(sys.argv) == 2:
    hello(sys.argv[1])
# Ohne das "sayings." davor, weil wir mit "from ... import" geholt haben.
```

### Warum das `if __name__` nötig ist

`import` heißt **nicht** "schau rein". Python **führt die Datei aus**, von
oben nach unten. Ohne das `if` sähe es so aus:

```python
# sayings.py OHNE das if
def hello(name): ...
def goodbye(name): ...

main()          # laeuft auch beim Importieren mit
```

Dann würde `python say.py` ausgeben:

```
hello, world        <- wollte keiner, kam durchs Importieren
goodbye, world      <- auch nicht
hello, Yusuf        <- das war gewollt
```

Python legt in jeder Datei automatisch eine Variable `__name__` an, und ihr
Inhalt hängt davon ab, **wie** die Datei ins Spiel kam:

| gestartet mit | `__name__` in `sayings.py` |
|---|---|
| `python sayings.py` | `"__main__"` |
| `import sayings` (aus `say.py`) | `"sayings"` |

Also fragt man einfach nach. Keine Zauberei — ein `if` auf eine Variable,
die Python für dich füllt.

Die zwei Unterstriche auf jeder Seite sind Absicht: so heißt bei Python
alles, was die Sprache selbst verwaltet und was man nicht aus Versehen
überschreiben soll.

> **Der Zusammenhang zu meinem eigenen Code:** in `stueckliste.py` steht
> unten `main()`. Solange nur ich die Datei starte, ist das in Ordnung.
> Sobald jemand `import stueckliste` schreibt, würde das Stücklisten-
> Programm mitten in einem fremden Programm anlaufen. Deshalb gehört die
> Startzeile in dieses `if`, sobald eine Datei auch nur vielleicht
> importiert wird.

> **Stolperstein.** Eine eigene Datei nie wie eine Bibliothek benennen.
> Heißt deine Datei `random.py`, importiert Python ab dann *deine* Datei
> statt der Bibliothek — und `random.choice` gibt es darin nicht.

---

## Was in Teil 3 neu dazukam

| Baustein | wofür |
|---|---|
| `import x` | fremden Code mitbenutzen, danach `x.werkzeug(...)` |
| `from x import y` | nur ein Werkzeug holen, danach `y(...)` ohne Punkt |
| `pip install x` | Bibliothek aus dem Internet nachladen |
| `random.choice` / `randint` / `shuffle` | Zufall |
| `statistics.mean` | Mittelwert |
| `sys.argv` | Liste der Argumente beim Start, `[0]` ist die Datei |
| `sys.exit("...")` | Meldung ausgeben und beenden |
| `liste[1:]` | Ausschnitt ab Position 1 |
| `requests.get(adresse)` | einen Dienst im Netz fragen |
| `.json()` | Antwort-Text → Python |
| `json.dumps(x, indent=2)` | Python → eingerückter Text |
| `if __name__ == "__main__"` | nur starten, wenn direkt gestartet |

**Der Kerngedanke der Woche:** bis Woche 3 war jedes Programm vollständig
selbst geschrieben. Ab hier nicht mehr. `import random` heißt: jemand anders
hat Zufallszahlen schon gelöst, ich benutze das.

Das ist der Punkt, an dem Programmieren vom Selbermachen zum Zusammensetzen
wird — und der Grund, warum das FM-Werkzeug überhaupt baubar ist. Eine
Oberfläche, PDF-Ausgabe, Daten speichern: alles schon geschrieben, von
anderen. Meine Arbeit daran ist die Fachlogik, nicht die Technik darunter.

---

# Teil 4 — Problem Set 4 (Libraries)

Wieder eigene Lösungen, wie in Teil 1 und 2. Alle drei benutzen fremde
Bibliotheken — das ist das Thema der Woche.

## Aufgabe 1 — emojize.py

```python
import emoji
# Die BIBLIOTHEK heisst emoji. Nicht emojize - das ist die Funktion darin,
# und auch der Name meiner Datei. Drei aehnliche Namen:
#   emoji       die Bibliothek, die man importiert
#   emojize     die Funktion darin
#   emojize.py  meine Datei
# "import emojize" wuerde die eigene Datei importieren.

text = input("Input: ")
# Fragen und MERKEN. Der Text muss vom Benutzer kommen, nicht im Code stehen.

smiley = emoji.emojize(text, language="alias")
#                      ^^^^  ^^^^^^^^^^^^^^^
#                      |     benannter Parameter - wie indent=2 bei
#                      |     json.dumps. Ohne ihn funktionieren nur die
#                      |     offiziellen Codes, nicht die Spitznamen.
#                      text OHNE Anfuehrungszeichen: der Inhalt,
#                      nicht das Wort "text".

print(f"Output: {smiley}")
```

**Warum `language="alias"` nicht optional ist.** Es gibt zwei Schreibweisen
pro Emoji — den offiziellen Code (`:thumbs_up:`) und den Spitznamen
(`:thumbsup:`). Nachgemessen:

| Eingabe | ohne `language` | mit `language="alias"` |
|---|---|---|
| `:1st_place_medal:` | 🥇 | 🥇 |
| `:money_bag:` | 💰 | 💰 |
| `:smile_cat:` | **nichts** | 😸 |
| `:thumbsup:` | **nichts** | 👍 |

`:smile_cat:` ist eines der drei Beispiele der Aufgabenstellung — ohne den
Parameter fällt die Aufgabe durch.

> **Stolperstein, zweimal passiert.** `text = print(...)`. `print` legt etwas
> auf den Bildschirm und gibt **nichts** zurück — in `text` landet `None`.
> **`print` steht nie rechts vom `=`.** Fragen, umwandeln und ausgeben sind
> drei getrennte Zeilen.

## Aufgabe 2 — figlet.py

```python
from pyfiglet import Figlet
# Die Bibliothek heisst pyfiglet, meine Datei figlet.py. Waeren sie gleich
# benannt, koennte Python sie nicht auseinanderhalten.
import random
import sys

figlet = Figlet()
# Hier entsteht das DING. Es merkt sich, welche Schriftart eingestellt ist.
# Muss VOR die Weiche, weil getFonts() unten von ihm kommt.

fonts = figlet.getFonts()
# Die Liste aller verfuegbaren Schriftarten. Wird zweimal gebraucht:
# zum Zufallsziehen und zum Pruefen.

if len(sys.argv) == 1:
    font = random.choice(fonts)
    # Keine Argumente -> zufaellige Schrift. random.choice zieht EIN
    # Element aus einer Liste, genau wie bei ["heads", "tails"].

elif len(sys.argv) == 3 and sys.argv[1] in ("-f", "--font"):
    #   ^^^^^^^^^^^^^^^^^^^^^^  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    #   genau drei Argumente    erstes ist -f ODER --font
    #
    # python figlet.py -f slant
    #        ^^^^^^^^^ ^^ ^^^^^
    #        argv[0]   [1]  [2]     -> Laenge 3
    #
    # "in" mit einer Liste/Tupel statt zwei == mit or - kuerzer und
    # leichter zu erweitern.

    font = sys.argv[2]
    if font not in fonts:
        sys.exit("Invalid usage")
    # Die dritte Pruefung als eigenes if IM Zweig, nicht in der
    # elif-Bedingung. Meine eigene Entscheidung - die Bedingung bleibt
    # kurz, und die Pruefung steht direkt bei der Variablen um die es geht.

else:
    sys.exit("Invalid usage")
    # Alles andere. sys.exit gibt die Meldung aus UND beendet.
    # Der einzige Ausgang OHNE gemeinsamen Schluss.

figlet.setFont(font=font)
text = input("Input: ")
output = figlet.renderText(text=text)
print(output)
# Ab hier gemeinsam. Beide guten Zweige haben EINE Variable gefuellt -
# font. Deshalb steht der Rest nur einmal da. Genau wie bei outdated.py,
# wo beide Zweige month, day und year gefuellt haben.
```

**Die Weiche mit drei Ausgängen:**

```
         ┌─ keine Argumente ────→ font = eine zufällige
         │
Weiche ──┼─ -f slant (geprüft) ─→ font = sys.argv[2]
         │
         └─ alles andere ───────→ sys.exit("Invalid usage")
                                       ↑ Ende

dann gemeinsam:  einstellen → fragen → zeichnen → ausgeben
```

**Was ist die Schriftart, was ist der Text?** Das war die erste
Verwechslung:

| | kommt aus |
|---|---|
| Schriftart (`slant`) | `sys.argv[2]` — beim Start mitgegeben |
| der Text (`CS50`) | `input()` — tippt der Benutzer danach |

> **Stolperstein.** Hier **kein** `Output: ` davor, anders als bei emojize.
> Das verschiebt die erste Zeile der Buchstabengrafik um acht Zeichen, das
> `C` bricht ab, und check50 fällt durch. Die Aufgabe zeigt nur die Grafik
> allein.

> **Stolperstein.** Tabs und Leerzeichen gemischt → `IndentationError`.
> In VS Code: Statusleiste unten rechts, `Spaces: 4` anklicken,
> „Convert Indentation to Spaces".

## Aufgabe 3 — adieu.py

```python
import inflect

p = inflect.engine()
# Wieder ein Ding, dasselbe Muster wie Figlet(). Zweites Mal am selben Tag.

persons = []
# Eine LISTE, keine {}. Bei grocery habe ich gezaehlt (Name -> Anzahl),
# hier sammle ich nur, in Reihenfolge. .append() und join wollen Listen.
# Muss VOR die Schleife, sonst ist sie bei jedem Durchlauf wieder leer.

while True:
    try:
        item = input().strip()
        # Nur die riskante Zeile steht im try. Hier entsteht der EOFError,
        # wenn der Benutzer Strg+Z drueckt.
    except EOFError:
        break

    persons.append(item)
    # AUSSERHALB des try, aber INNERHALB der Schleife.
    # Durchgespielt: input klappt -> anhaengen -> naechste Runde.
    #                input wirft EOFError -> break -> append laeuft nicht.

print("Adieu, adieu, to", p.join(persons))
# NACH der Schleife, am linken Rand - sonst kaeme die Ausgabe bei jedem
# Namen. Erstes Wort gross, zweites klein: "Adieu, adieu".
```

**Was `join` allein erledigt.** Das ist der Punkt der ganzen Aufgabe:

| Namen | Ausgabe |
|---|---|
| 1 | `Adieu, adieu, to Liesl` |
| 2 | `Adieu, adieu, to Liesl and Friedrich` |
| 3 | `Adieu, adieu, to Liesl, Friedrich, and Louisa` |
| 4 | `Adieu, adieu, to Liesl, Friedrich, Louisa, and Kurt` |

Kein Komma bei einem Namen. Nur „and" bei zwei. Kommas **und** „and" bei
drei oder mehr. Ein Anfänger baut dafür eine `if`-Kette mit Sonderfällen —
`join` macht alle sieben Fälle der Aufgabenseite mit einem Argument und
ohne jede Zusatzeinstellung.

**Wie ich `join` gefunden habe** — zum ersten Mal selbst Doku gelesen. Erst
`plural` geraten, das ist aber ein Wort rein, ein Wort raus (`name` →
`names`). Dann durch Eingrenzen: *was geht rein, was kommt raus?* Eine
Liste rein, ein fertiger Satzteil raus. Das war die Methode, nicht das
Finden eines Beispiels.

> **Stolperstein.** `.title()` aus taqueria mitgeschleppt. Dort war es
> nötig, weil die Eingabe zu den Schlüsseln der Speisekarte passen musste.
> Hier gibt es nichts zu vergleichen — aus `von Trapp` würde `Von Trapp`.

## Aufgabe 4 — game.py

```python
import random


def main():
    level = get_positive("Level: ")
    # Statt int(input(...)) der Aufruf der eigenen Prueffunktion.
    # Danach steht in level garantiert eine positive ganze Zahl -
    # diese Zeile kann nicht mehr abstuerzen.

    number = random.randint(1, level)
    # randint nimmt BEIDE Grenzen mit: bei Level 10 also auch die 10.

    while True:
        guess = get_positive("Guess: ")
        # Dieselbe Funktion, andere Beschriftung. DAS ist der Grund,
        # warum es Funktionen gibt.

        if guess < number:
            print("Too small!")
        elif guess > number:
            print("Too large!")
        else:
            print("Just right!")
            break
        # Drei Faelle, und nur einer bricht ab. Die ersten zwei geben
        # etwas aus und lassen die Schleife weiterlaufen - ohne continue,
        # weil danach sowieso nichts mehr kommt.
        # else statt "elif guess == number": wenn weder kleiner noch
        # groesser, bleibt nur gleich.


def get_positive(prompt):
    # prompt ist die Beschriftung - "Level: " oder "Guess: ".
    # Dadurch taugt dieselbe Funktion fuer beide Stellen.
    while True:
        try:
            n = int(input(prompt))
            # Hier entsteht der ValueError bei "cat".
            if n > 0:
                return n
            # return verlaesst die GANZE Funktion und bringt n mit.
            # Nicht break - break wuerde nur die Schleife verlassen und
            # die Funktion wuerde ohne Wert weiterlaufen.
        except ValueError:
            pass
    # Was bei schlechter Eingabe passieren soll, steht NICHT da.
    # Wird return nicht erreicht, dreht die Schleife von selbst noch eine
    # Runde. Kein else, kein continue.


main()
# Muss HINTER beide def stehen. Python liest von oben nach unten -
# steht der Aufruf darueber, kennt es get_positive noch nicht: NameError.
```

**Zwei Hürden hintereinander, auf zwei verschiedenen Wegen abgewiesen:**

| Eingabe | wo sie scheitert |
|---|---|
| `cat` | am `int()` → `ValueError` → `except` |
| `-1` | **nicht** am `int()` — `int("-1")` ist in Ordnung — sondern am `if n > 0` |
| `0` | ebenfalls am `if` |

### Die wichtigste Einsicht der Aufgabe

Vor der Prüfung sah der Absturz bei `Level: -1` so aus:

```
ValueError: empty range in randrange(1, 0)
```

Die Fehlermeldung zeigte auf `random.randint(1, level)` — eine Zeile, die
nichts dafür konnte. Der schlechte Wert war durch die Tür gekommen und erst
zwei Schritte weiter explodiert.

**Deshalb: prüfen, wo der Wert hereinkommt — nicht dort, wo er später
Schaden anrichtet.** Mit `get_positive` erreicht `-1` das `randint` gar
nicht mehr.

### Der Unterschied zu `ist_brauchbar` aus der Stückliste

Beides sind Funktionen mit `return`, aber sie tun Verschiedenes:

| | gibt zurück | wer fragt |
|---|---|---|
| `ist_brauchbar(zeile)` | `True` / `False` | der Aufrufer entscheidet dann selbst |
| `get_positive(prompt)` | **die Zahl** | die Funktion fragt selbst, so lange es dauert |

Die zweite Form ist mächtiger: der Aufrufer bekommt garantiert etwas
Brauchbares und muss sich um den Fehlerfall nicht mehr kümmern. Aus zwei
absturzgefährdeten Zeilen in `main()` sind zwei geworden, die nicht mehr
abstürzen können.

## Aufgabe 5 — professor.py

```python
import random


def main():
    level = get_level()
    score = 0
    # Der Punktezaehler steht VOR der aeusseren Schleife - er soll ueber
    # alle zehn Aufgaben mitwachsen.

    for _ in range(10):
        # Genau zehn Aufgaben. for statt while, weil die Anzahl feststeht.
        # Der Unterstrich heisst "diesen Wert brauche ich nicht".

        x = generate_integer(level)
        y = generate_integer(level)
        answer = x + y
        solved = False
        # Das Merker-bool steht IN der aeusseren Schleife - es muss bei
        # jeder Aufgabe wieder auf False stehen. Stuende es oben, waere es
        # nach der ersten richtigen Antwort fuer immer True und die Loesung
        # wuerde nie mehr gezeigt.

        for _ in range(3):
            # Hoechstens drei Versuche. Danach ist die Schleife von selbst
            # zu Ende - kein Abbruch noetig.
            try:
                guess = int(input(f"{x} + {y} = "))
            except ValueError:
                print("EEE")
                continue
                # Keine Zahl zaehlt wie eine falsche Antwort: EEE, und der
                # Versuch ist verbraucht.

            if guess == answer:
                solved = True      # merken, dass es geklappt hat
                score += 1         # und einen Punkt dazu
                break
            print("EEE")

        if not solved:
            print(f"{x} + {y} = {answer}")
        # NACH der inneren Schleife. Von aussen sieht man nicht, ob sie
        # durch einen Treffer oder durch Erschoepfung geendet hat -
        # deshalb der Merker. Dasselbe Muster wie bei plates.py.

    print(f"Score: {score}")


def get_level():
    # Kein Parameter: die Beschriftung ist immer "Level: " und wird nur an
    # einer Stelle gebraucht. Anders als get_positive in game.py, wo mal
    # "Level: " und mal "Guess: " noetig war.
    while True:
        try:
            level = int(input("Level: "))
            if level in (1, 2, 3):
                return level
        except ValueError:
            pass


def generate_integer(level):
    if level == 1:
        return random.randint(0, 9)      # einstellig
    elif level == 2:
        return random.randint(10, 99)    # zweistellig
    elif level == 3:
        return random.randint(100, 999)  # dreistellig
    else:
        raise ValueError
        # Selbst einen Fehler werfen. Ohne diese Zeile faellt die Funktion
        # bei level=7 unten heraus und gibt stillschweigend None zurueck -
        # und in main() knallt es dann bei x + y, an einer Zeile die nichts
        # dafuer kann.


if __name__ == "__main__":
    main()
```

### Die eigentliche Schwierigkeit: wer wird zurückgesetzt, wer wächst mit?

| | wo es steht | warum |
|---|---|---|
| `score = 0` | **vor** der äußeren Schleife | soll über alle zehn Aufgaben mitwachsen |
| `solved = False` | **in** der äußeren Schleife | muss bei jeder Aufgabe neu bei Null anfangen |

Das ist die ganze Buchhaltung. Ein Fehler an dieser Stelle fällt nicht
sofort auf — das Programm läuft, es verhält sich nur falsch.

### Zwei Schleifen, zwei verschiedene Gründe

| | |
|---|---|
| `for _ in range(10)` | die **Anzahl** steht fest: zehn Aufgaben |
| `for _ in range(3)` | die **Obergrenze** steht fest: höchstens drei Versuche, `break` bei Treffer |

Bei `while True` wäre beides unbegrenzt. `range` begrenzt von selbst.

## Aufgabe 6 — bitcoin.py

```python
import sys
import requests
from secret import API_KEY
# secret.py enthaelt nur eine Zeile: API_KEY = "...".
# Sie steht in .gitignore und wird NICHT committet - sonst waere der
# Schluessel im oeffentlichen Repo und bliebe auch in der Historie stehen.


if len(sys.argv) != 2:
    sys.exit("Missing command-line argument")
# Laengenpruefung wie in name.py. sys.exit gibt die Meldung aus UND beendet.

try:
    bitcoins = float(sys.argv[1])
except ValueError:
    sys.exit("Command-line argument is not a number")
# float, nicht int - "2.5" Bitcoin muss gehen.
# Hier kann NUR ein ValueError entstehen.

try:
    response = requests.get(f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={API_KEY}")
except requests.RequestException:
    sys.exit("Request failed")
# Zweites, GETRENNTES try - weil hier ein anderer Fehler moeglich ist.
# requests.RequestException gehoert zur Bibliothek, nicht zu Python.
# Der f-String setzt den Schluessel ein, ohne dass er im Code steht.

data = response.json()
price = float(data["data"]["priceUsd"])
# Die Antwort ist ein Dictionary im Dictionary:
#   { "data": { "id": "bitcoin", "priceUsd": "38761.0833" } }
# Also zwei eckige Klammerpaare hintereinander, eins pro Ebene.
# float() drum, weil der Preis als TEXT kommt - mit Anfuehrungszeichen.

print(f"${bitcoins * price:,.4f}")
# Das Komma ist das Tausendertrennzeichen: 38761.0833 wird zu 38,761.0833.
# .4f sind vier Nachkommastellen.
```

### Welches `except` gehört wohin?

Das war der Stolperstein: zuerst stand `except requests.RequestException`
beim `float()`. Die Frage ist immer, **was an dieser Stelle überhaupt
schiefgehen kann**:

| Stelle | möglicher Fehler |
|---|---|
| `float(sys.argv[1])` | `ValueError` |
| `requests.get(...)` | `requests.RequestException` |

Zwei Stellen, zwei Fehlertypen, zwei getrennte `try`-Blöcke. Ein falsch
gewähltes `except` fängt nicht nur das Falsche — es kann beim Prüfen selbst
abstürzen, hier mit `NameError: name 'requests' is not defined`.

### Der Schlüssel und das öffentliche Repo

Die Aufgabenstellung sagt schlicht „schreib den Schlüssel in die URL". Das
geht für Leute, deren Lösung nicht öffentlich im Netz steht. Bei einem
öffentlichen Repo ist ein committeter Schlüssel sofort für jeden lesbar —
und bleibt in der Git-Historie, auch wenn man ihn später herausnimmt.

Deshalb `secret.py` plus `.gitignore`: dieselbe Technik wie bei
`sayings.py` und `say.py`, eine eigene Datei zum Importieren. Nur dass
diese eine das Repo nie verlässt.

---

## Was in Teil 4 neu dazukam

| Baustein | wofür |
|---|---|
| benannter Parameter | `emojize(text, language="alias")`, wie `indent=2` |
| `Figlet()` / `inflect.engine()` | ein **Ding** erzeugen, das sich etwas merkt |
| `.setFont()` / `.renderText()` | Fähigkeiten dieses Dings — erst einstellen, dann benutzen |
| `getFonts()` | Liste der Möglichkeiten, zum Ziehen und zum Prüfen |
| `x in ("-f", "--font")` | eine von mehreren erlaubten Schreibweisen |
| `.append()` | an eine Liste hinten anhängen |
| `p.join(liste)` | Liste → lesbare Aufzählung mit Kommas und „and" |
| `random.randint(1, n)` | ganze Zahl von 1 bis n, **beide** Grenzen dabei |
| Funktion mit `return` in der Schleife | fragt, bis es passt, und **bringt den Wert mit** |
| `raise ValueError` | selbst einen Fehler werfen, statt `None` zurückzugeben |
| `daten["a"]["b"]` | verschachtelt nachschlagen, ein Klammerpaar pro Ebene |
| `requests.RequestException` | Fehlertyp **aus einer Bibliothek**, nicht aus Python |
| `:,.4f` | Tausenderkomma und vier Nachkommastellen |
| `from secret import API_KEY` | Geheimnisse in eine eigene, ignorierte Datei |

**Das Muster des Tages, dreimal passiert:** Werkzeug aus der vorigen Aufgabe
mitgeschleppt. `import sys` und `import json` bei emojize, weil sie im Video
vorkamen. `Output: ` bei figlet, weil emojize es wollte. `{}` und `.title()`
bei adieu, weil grocery und taqueria es brauchten.

Die Frage gehört an den Anfang jeder Aufgabe: **brauche ich das hier, oder
habe ich es nur zuletzt benutzt?**

**Und der Kerngedanke:** die schwierigste Logik in allen drei Aufgaben —
zwei Emoji-Schreibweisen, Buchstabengrafik aus ASCII, Kommaregeln für
Aufzählungen — habe ich nicht geschrieben. Das hat jemand anders schon
gelöst. Meine Arbeit war, das richtige Werkzeug zu finden und die Teile
richtig zusammenzustecken.

---

# Teil 5 — Woche 5, Mitschrieb (Unit Tests)

Wie Teil 3: die Beispiele aus der Vorlesung, mitgetippt. Problem Set 5
kommt danach.

## calculator.py — die geprüfte Datei

```python
def main():
     x = int(input("What's x? "))
     print("x squared is", square(x))

def square(n):
     return n * n

if __name__ == "__main__":
     main()
```

Unspektakulär — aber die letzten zwei Zeilen sind diese Woche **Pflicht**.
Die Testdatei **importiert** diese Datei. Ohne das `if` würde beim
Importieren `main()` anlaufen und mitten im Test nach `What's x?` fragen.

## test_calculator.py — drei Stufen

Die Vorlesung baut dieselbe Prüfung dreimal um. Die ersten beiden Fassungen
stehen in der Datei als Kommentar; unten steht die, die bleibt.

**Stufe 1 — von Hand mit `if`:**

```python
def test_square():
    if square(2) != 4:
        print("2 squared was not 4")
    if square(3) != 9:
        print("3 squared was not 9")
```

Funktioniert, ist aber umständlich: für jede Prüfung zwei Zeilen, und die
Meldung muss man jedesmal selbst formulieren.

**Stufe 2 — mit `assert`:**

```python
try:
    assert square(2) == 4
except AssertionError:
    print("2 squared was not 4")
```

`assert` dreht die Logik um: man schreibt hin, was **stimmen soll**, statt
zu prüfen was schiefgehen könnte. Stimmt es, passiert nichts. Stimmt es
nicht, kommt ein `AssertionError`.

Das `try`/`except` ist hier nur nötig, weil ohne pytest sonst beim ersten
Fehlschlag alles abbricht.

**Stufe 3 — mit pytest, die Endfassung:**

```python
import pytest
from calculator import square

def test_positive():
        assert square(2) == 4
        assert square(3) == 9

def test_negative():
        assert square(-2) == 4
        assert square(-3) == 9

def test_zero():
        assert square(0) == 0

def test_str():
        with pytest.raises(TypeError):
            square("cat")
```

Kein `main()`, kein `if __name__`, kein `try`/`except` mehr. **pytest ruft
selbst auf** — es sucht alle Funktionen, die mit `test_` anfangen.

```powershell
pytest test_calculator.py
```

### Warum vier kleine Funktionen statt einer großen

| | |
|---|---|
| **pytest meldet pro Funktion** | fällt `test_negative` durch, weißt du sofort wo |
| **assert bricht die Funktion ab** | nach dem ersten Fehlschlag laufen die Zeilen darunter nicht mehr |

Stünde alles in einer Funktion, würde ein Fehler bei `square(-2)` die
Prüfungen für `0` und `"cat"` verschlucken — du hieltest sie für in Ordnung,
obwohl sie nie gelaufen sind.

### `pytest.raises` — prüfen, dass es knallt

```python
def test_str():
    with pytest.raises(TypeError):
        square("cat")
```

Hier ist der **Fehler das gewünschte Verhalten**. `square("cat")` darf nicht
stillschweigend etwas zurückgeben; es soll scheitern. Kommt kein
`TypeError`, fällt der Test durch.

Das ist die Gegenseite zu `raise ValueError` aus `generate_integer` in
Problem Set 4: dort wirft man selbst, hier prüft man, dass geworfen wird.

## hello.py und test_hello.py — Standardwerte

```python
def main():
    name = input("What is your name? ")
    print(hello(name))

def hello(to="world"):
    return f"hello, {to}"

if __name__ == "__main__":
    main()
```

```python
from hello import hello

def test_default():
    assert hello() == "hello, world"

def test_argument():
    assert hello("Yusuf") == "hello, Yusuf"
```

`to="world"` ist ein **Standardwert**: der Parameter wird optional. Ruft man
`hello()` ohne Argument auf, greift `"world"`; mit Argument gewinnt das
Argument.

Von der anderen Seite kennst du das längst — bei
`emoji.emojize(text, language="alias")` und `json.dumps(o, indent=2)` hast
du Standardwerte überschrieben, die jemand anders gesetzt hatte. Jetzt
setzt du selbst welche.

Und beachte, was hier getestet wird: **beide Wege**. Ein Test für den
Standardfall, einer für den übergebenen Wert. Eine Funktion mit zwei
Verhaltensweisen braucht zwei Tests.

---

## Was in Teil 5 neu dazukam

| Baustein | wofür |
|---|---|
| `assert x == y` | behaupten, dass etwas stimmt — Schweigen heißt in Ordnung |
| `AssertionError` | der Fehler, wenn eine Behauptung nicht stimmt |
| `pytest datei.py` | findet und startet alle `test_`-Funktionen selbst |
| `test_...()` | Namenskonvention, an der pytest Tests erkennt |
| `with pytest.raises(X)` | prüfen, dass ein Fehler **entsteht** |
| `def f(to="world")` | Standardwert — der Parameter wird optional |
| `__init__.py` | leere Datei, die einen Ordner zum Package macht |

**Der Kerngedanke der Woche:** bisher war Testen eine Tätigkeit — starten,
tippen, hinschauen, und nach jeder Änderung von vorn. Ab jetzt ist es ein
**Artefakt**: eine Datei, die bleibt, in einer Sekunde läuft und sich meldet,
wenn eine spätere Änderung etwas kaputtmacht, das vorher ging.

Für ein Werkzeug wie das FM-Auslegungstool ist das der Unterschied zwischen
„läuft bei mir" und „ich kann belegen, dass es rechnet".

---

# Teil 6 — Problem Set 5 (Unit Tests)

Keine neuen Programme: **Tests für meine alten.** Und damit die eigentliche
Arbeit — die alten Programme so umbauen, dass man sie überhaupt prüfen kann.

*(Alle vier Aufgaben.)*

## Aufgabe 1 — twttr.py und test_twttr.py

```python
def main():
    twitter = input("Input: ")
    print("Output:", shorten(twitter))

def shorten(word):
    ergebnis = ""
    for zeichen in word:
        if zeichen not in ["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]:
            ergebnis += zeichen
    return ergebnis

if __name__ == "__main__":
    main()
```

Gegenüber Problem Set 2 nur drei Änderungen: die Datei hiess `twttr` **ohne
`.py`** und war damit nicht importierbar, `convert` wurde zu `shorten` (die
Aufgabe schreibt den Namen vor), und aus `main()` unten wurde das `if
__name__`.

Dass sonst nichts zu tun war, liegt daran, dass ich die Aufgabe im Oktober
schon mit einer **zurückgebenden** Funktion gebaut hatte. Eine Fassung, die
in der Schleife direkt `print`t, hätte man komplett umbauen müssen.

```python
from twttr import shorten


def test_lowercase():
    assert shorten("hello") == "hll"


def test_uppercase():
    assert shorten("TWITTER") == "TWTTR"

def test_numbers():
    assert shorten("CS50") == "CS50"
```

### Warum `TWITTER` und nicht `Yusuf`

Meine erste Fassung prüfte `shorten("hello")` und `shorten("Yusuf")`. Beide
Behauptungen stimmten — und beide gingen trotzdem durch, als die Funktion
absichtlich kaputtgemacht wurde (nur kleine Vokale entfernen):

```
2 passed in 0.00s
```

Der Grund: in keinem der beiden Wörter steckt ein **großer Vokal**. `hello`
ist komplett klein, und bei `Yusuf` ist das `Y` zwar groß — aber `Y` ist
kein Vokal.

Mit `TWITTER` statt `Yusuf`:

```
E       AssertionError: assert 'TWITTER' == 'TWTTR'
FAILED test_twttr.py::test_uppercase
1 failed, 2 passed
```

Ein Wort Unterschied zwischen einem Test, der nichts beweist, und einem, der
den Fehler findet.

## Aufgabe 2 — bank.py und test_bank.py

Hier war echte Umbauarbeit nötig. Die Fassung aus Problem Set 1 hatte **gar
keine Funktionen**:

```python
greeting = input("Greeting: ").strip().lower()

if greeting.startswith("hello"):
    print("$0")
elif greeting.startswith("h"):
    print("$20")
else:
    print("$100")
```

Daraus wurde:

```python
def main():
    greeting = input("Greeting: ").strip()
    print(f"${value(greeting)}")

def value(greeting):
    greeting = greeting.lower()
    if greeting.startswith("hello"):
        return 0
    elif greeting.startswith("h"):
        return 20
    else:
        return 100

if __name__ == "__main__":
    main()
```

Zwei Verschiebungen, und beide haben einen Grund.

**Das `$` wanderte von der Logik in die Ausgabe.** Vorher stand `print("$0")`
— ein Text mit Dollarzeichen. Jetzt gibt `value` die reine Zahl `0` zurück
und `main()` setzt das `$` davor. Eine Zahl kann man vergleichen und damit
rechnen; `"$0"` ist nur zum Angucken gut.

**Das `.lower()` wanderte von `main()` nach `value()`.** Das ist die
wichtigere Verschiebung. Der Test ruft `value` **direkt** auf:

```python
value("Hello")
```

Stünde `.lower()` noch oben bei `input()`, bekäme `value` ein großes
`"Hello"` herein. `"Hello".startswith("hello")` ist **False** — die Funktion
gäbe 20 zurück statt 0, obwohl das Programm beim normalen Starten stimmt.

**Eine Funktion muss für sich allein richtig sein.** Ein Test ist genau der
Aufrufer, der sich nicht an die Gewohnheiten des Programms hält.

```python
from bank import value


def test_lowercase():
    assert value("hello") == 0


def test_uppercase():
    assert value("Hello") == 0

def test_uppercase_2():
    assert value("HELLO") == 0

def test_startswith_h():
    assert value("hi") == 20
    assert value("How are you") == 20
    assert value("hey") == 20

def test_any():
    assert value("What's up") == 100
    assert value("good morning") == 100
```

### Der Stolperstein: 0 ist nicht "0"

Die erste Fassung hatte überall Anführungszeichen — `== "0"`, `== "20"`,
`== "100"`. Alle fünf Tests fielen durch:

```
E       assert 0 == '0'
5 failed in 0.02s
```

`value` liefert eine **Zahl**. `0` und `"0"` sind verschiedene Dinge: eine
Zahl und ein Text, der aussieht wie eine Zahl. pytest zeigt es an den
Anführungszeichen — links keine, rechts welche.

Dasselbe von der anderen Seite kenne ich seit Woche 1: `input()` liefert
immer Text, deshalb muss überall `int(...)` drum. Hier läuft es umgekehrt.

### Die Gegenprobe

`greeting = greeting.lower()` aus `bank.py` gelöscht:

```
FAILED test_bank.py::test_uppercase     - assert 100 == 0
FAILED test_bank.py::test_uppercase_2   - assert 100 == 0
FAILED test_bank.py::test_startswith_h  - assert 100 == 20
3 failed, 2 passed
```

Drei statt der erwarteten zwei. `value("How are you")` fiel mit durch, weil
das grosse `H` ohne `.lower()` weder `startswith("hello")` noch
`startswith("h")` erfüllt — also 100 statt 20.

Und `test_lowercase` und `test_any` blieben **grün**. Richtig so: die prüfen
Eingaben, bei denen Groß- und Kleinschreibung keine Rolle spielt. Ein gutes
Testset meldet nicht alles, sondern genau das, was kaputt ist.

## Aufgabe 3 — plates.py und test_plates.py

Hier war fast nichts zu tun: `plates.py` aus Problem Set 2 hatte bereits
`main()` und ein `is_valid(plate)`, das `True` oder `False` **zurückgibt**.
Die einzige Änderung war die Wächterzeile unten.

```python
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(plate):
    if len(plate) < 2 or len(plate) > 6:
        return False
    if not plate[:2].isalpha():
        return False
    if not plate.isalnum():
        return False

    for zeichen in plate:              # erste Ziffer darf keine 0 sein
        if zeichen.isdigit():
            if zeichen == "0":
                return False
            break                      # nur die ERSTE Ziffer interessiert

    zahl_gekommen = False              # Merker, wie bei plates in Woche 2
    for zeichen in plate:
        if zeichen.isdigit():
            zahl_gekommen = True
        elif zahl_gekommen:            # Buchstabe NACH einer Ziffer
            return False
    return True


if __name__ == "__main__":
    main()
```

```python
from plates import is_valid


def test_length():
    assert is_valid("AA")
    assert is_valid("AAAAAA")
    assert not is_valid("H")
    assert not is_valid("OUTATIME")


def test_two_letters():
    assert is_valid("CS50")
    assert not is_valid("50")
    assert not is_valid("1A")


def test_digits_at_end():
    assert is_valid("AAA22")
    assert is_valid("NRVOUS")
    assert not is_valid("CS50P")
    assert not is_valid("H3LLO")


def test_no_leading_zero():
    assert is_valid("CS50")
    assert not is_valid("CS05")


def test_nopunctuation():
    assert is_valid("CS50")
    assert not is_valid("PI3-14")
    assert not is_valid("PI3.14")
    assert not is_valid("CS 50")
    assert not is_valid("CS50!")
```

### Eine Regel pro Funktion — die Probe

Mein erster Entwurf von `test_length` enthielt `assert not is_valid("CS05")`.
Das ist zwar ungültig, aber **nicht wegen der Länge** — `CS05` hat vier
Zeichen. Der Test wäre grün geblieben, auch wenn die Längenprüfung komplett
aus `plates.py` verschwindet.

**Die Probe für jeden Test:** *wenn ich genau diese eine Regel aus dem
Programm entferne — fällt dann genau dieser Test durch?* Wenn nicht, prüft
er etwas anderes als sein Name behauptet.

Gegenprobe mit auskommentierter Längenprüfung:

```
test_plates.py F....
FAILED test_plates.py::test_length - AssertionError: assert not True
1 failed, 4 passed
```

Einer rot, vier grün. Genau richtig.

### `assert is_valid(...)` statt `== True`

`is_valid` gibt schon `True` oder `False` zurück — da vergleicht man mit
nichts mehr. Dasselbe wie `if not solved` bei `professor.py`.

## Aufgabe 4 — fuel.py und test_fuel.py

Der grösste Umbau der vier. Die Fassung aus Problem Set 3 hatte **gar keine
Funktionen** — alles steckte in einer Schleife, die obendrein ihre eigenen
Fehler abfing:

```python
while True:
    try:
        x, y = input("Fraction: ").split("/")
        x = int(x)
        y = int(y)
        if x > y:
            continue
        fuel = round(x / y * 100)
        if fuel <= 1:
            print("E")
        ...
    except (ValueError, ZeroDivisionError):
        pass
```

Daraus wurden drei Teile:

```python
def main():
    while True:
        try:
            fraction = input("Fraction: ")
            percentage = convert(fraction)
            break
        except (ValueError, ZeroDivisionError):
            pass
    print(gauge(percentage))


def convert(fraction):
    x, y = fraction.split("/")
    x = int(x)
    y = int(y)
    if y == 0:
        raise ZeroDivisionError
    if x > y:
        raise ValueError
    return round(x / y * 100)


def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()
```

| | rein | raus |
|---|---|---|
| `convert` | `"3/4"` — ein Text | `75` — eine Zahl |
| `gauge` | `75` — eine Zahl | `"75%"` — ein Text |
| `main` | — | druckt, sonst nichts |

### Der Kerngedanke: wer wirft, und wer fängt?

Vorher machte eine Stelle beides. Jetzt:

```
convert    wirft den Fehler      weiß nur, dass "cat/50" Unsinn ist
main       fängt ihn auf         entscheidet, was dann passiert
```

`convert` **kann nicht wissen**, was der Aufrufer tun will — nochmal fragen,
abbrechen, protokollieren? Das ist Sache des Aufrufers.

Und genau deshalb ist sie testbar. Ein Test will nicht, dass `convert`
nochmal fragt; er will sehen, dass sie sich beschwert. Eine Funktion mit
eingebauter Schleife würde im Test ewig auf eine Eingabe warten.

Aus `continue` wurde deshalb `raise ValueError`. Und zwei Fehler musste ich
gar nicht selbst werfen: `int("cat")` wirft von allein, `x / 0` auch.

### Die Reihenfolge der Prüfungen

Mein erster Entwurf hatte `if x > y` vor der Null-Prüfung. Ergebnis:

```
'1/0'  ->  ValueError          die Aufgabe will ZeroDivisionError
'0/0'  ->  ZeroDivisionError   nur hier stimmte es
```

Bei `1/0` ist `1 > 0` wahr — der `ValueError` fliegt raus, bevor überhaupt
geteilt wird. **Die Reihenfolge der Prüfungen entscheidet, welchen Fehler
der Aufrufer sieht.** Also die Null-Prüfung zuerst.

### Das `print` aus der Schleife heraus

```python
    while True:
        try:
            ...
            break
        except ...:
            pass
    print(gauge(percentage))        # NACH der Schleife
```

Eigene Entscheidung, und eine gute: die Schleife hat genau eine Aufgabe —
eine brauchbare Eingabe beschaffen. Die Ausgabe passiert danach, einmal.

### Die Tests

```python
import pytest
from fuel import convert, gauge

def test_convert():
    assert convert("1/2") == 50
    assert convert("3/4") == 75


def test_convert_errors():
    with pytest.raises(ValueError):
        convert("cat/4")
    with pytest.raises(ZeroDivisionError):
        convert("1/0")


def test_gauge():
    assert gauge(1) == "E"
    assert gauge(99) == "F"
    assert gauge(50) == "50%"
    assert gauge(0) == "E"


def test_too_big():
    with pytest.raises(ValueError):
        convert("5/4")
```

Hier ist `pytest.raises` **richtig** eingesetzt — anders als beim ersten
Versuch an twttr, wo ich danach gegriffen hatte, obwohl nichts schiefgehen
sollte. `convert("5/4")` *muss* sich beschweren; der Fehler ist das
gewünschte Verhalten.

`test_too_big` kam erst im zweiten Anlauf dazu. Der erste Entwurf hatte
stattdessen ein `test_str`, das dasselbe prüfte wie `test_convert_errors` —
und die `x > y`-Regel blieb ungetestet.

### Vier Gegenproben

| in `fuel.py` kaputtgemacht | Ergebnis |
|---|---|
| `convert` gibt Text statt Zahl | 1 failed, 3 passed |
| `gauge` lässt das `%` weg | 1 failed, 3 passed |
| `x > y`-Prüfung entfernt | 1 failed, 3 passed |
| Null-Prüfung entfernt | 1 failed, 3 passed |

**Jede Macke macht genau einen Test rot.** Das ist das Gütezeichen: null rot
heißt, die Regel wird von keinem Test bewacht; alle rot heißt, die Tests
sind nicht getrennt und der Name verrät nicht, wo es klemmt.

---

## Was Problem Set 5 im Ganzen war

Vier alte Programme, auseinandergenommen und so wieder zusammengesetzt, dass
man sie prüfen kann. Die Techniken dabei waren immer dieselben:

| | |
|---|---|
| **Rechnen und Ausgeben trennen** | die Funktion `return`t, nur `main` druckt |
| **Werfen und Fangen trennen** | die Funktion `raise`t, der Aufrufer fängt |
| **Alles Nötige in die Funktion** | `.lower()` gehört zu `value`, nicht zu `main` |
| **Darstellung an den Rand** | das `$` setzt `main` davor, nicht `value` |

Alle vier laufen auf dasselbe hinaus: **eine Funktion muss für sich allein
richtig und für sich allein benutzbar sein.** Ein Test ist genau der
Aufrufer, der sich nicht an die Gewohnheiten des Programms hält — und
deshalb deckt er auf, wo eine Funktion heimlich von ihrer Umgebung abhängt.

Dass testbarer Code und gut gebauter Code dasselbe sind, ist nicht
Python-Wissen. Das gilt in jeder Sprache.

---

# Teil 7 — Woche 6, Mitschrieb (Dateien)

Drei Dateien, und in zweien davon stehen alle Zwischenfassungen
auskommentiert untereinander. Das sieht nach Unordnung aus, ist aber die
eigentliche Lektion: Malan baut jedes Mal erst die Fassung, die ein
**Problem** hat, und erst danach das Werkzeug, das es löst. Wer nur die
letzte Fassung sieht, weiß nicht, wofür sie gut ist.

Bis Woche 5 hat **jedes** Programm alles vergessen, sobald es zu Ende war.
Das ist die Wand, gegen die Woche 6 läuft.

---

## names.py — von der Liste zur Datei

**Fassung 1: die Liste.** Das ist die Wand.

```python
names = []

for _ in range(3):
    names.append(input("What's your name? "))

for name in sorted(names):
    print(f"hello, {name}")
```

```python
# for _ in range(3):
#     ^
#     Der Unterstrich ist ein Variablenname wie jeder andere. Man nimmt
#     ihn, wenn man den Wert NICHT braucht - hier interessiert nur, dass
#     dreimal durchlaufen wird, nicht die Nummer des Durchlaufs.
#     "_" sagt dem Leser: ich weiss, dass hier etwas ankommt, und ich
#     benutze es absichtlich nicht.
```

Zwei Probleme, die man erst sieht, wenn man das Programm zweimal startet:

| | |
|---|---|
| `range(3)` | genau drei Namen, vorher festgelegt |
| die Liste | beim Beenden weg. Dreimal starten = dreimal von vorn |

**Fassung 2: die Datei.** Das ist die Tür.

```python
name = input("What's your name? ")

file = open("names.txt", "a")
file.write(f"{name}\n")
file.close()
```

```python
# open("names.txt", "a")
#                    ^
#   "r"  read   - lesen
#   "w"  write  - NEU schreiben, der alte Inhalt ist weg
#   "a"  append - hinten anhaengen, der alte Inhalt bleibt
#
#   Mit "w" haette jeder Start die Datei ueberschrieben und am Ende
#   stuende genau EIN Name darin - der letzte.
#
#   append heisst dasselbe wie bei liste.append(x): hinten dran.
#   Einmal fuer Listen im Speicher, einmal fuer Dateien auf der Platte.

# file.write(f"{name}\n")
#                     ^^
#   write setzt KEINEN Zeilenumbruch. Ohne das \n klebt alles in einer
#   Zeile aneinander: HermioneHarryRon

# file.close()
#   Muss sein. Vergisst man es, kann es passieren, dass das Geschriebene
#   gar nicht auf der Platte ankommt.
```

**Fassung 3: `with`.** Dasselbe, ohne `close()`.

```python
name = input("What's your name? ")

with open("names.txt", "a") as file:
    file.write(f"{name}\n")
```

```python
# with open(...) as file:
#   Am Ende des eingerueckten Blocks wird die Datei zugemacht - AUCH
#   dann, wenn dazwischen ein Fehler fliegt. Genau dafuer ist with da:
#   ein vergessenes oder durch eine Ausnahme uebersprungenes close()
#   laesst die Datei offen.
#
#   with kannte ich schon aus Woche 5:
#       with pytest.raises(TypeError):
#   Dasselbe Bauprinzip - ein Block, fuer den eine besondere Regel gilt,
#   und am Ende wird aufgeraeumt.
```

**Fassung 4 und 5: zwei Arten zu lesen.**

```python
# Fassung 4
with open("names.txt", "r") as file:
    lines = file.readlines()

for line in lines:
    print("hello,", line.rstrip())
```

```python
# Fassung 5
with open("names.txt", "r") as file:
    for line in file:
        print("hello,", line.rstrip())
```

```python
# readlines() holt ALLE Zeilen auf einmal in eine Liste.
# for line in file: nimmt eine Zeile nach der anderen.
#
# Bei acht Namen egal. Bei einer Datei mit einer Million Zeilen nicht:
# readlines() legt alles gleichzeitig in den Speicher, die Schleife
# nicht. Deshalb ist Fassung 5 die, die man nimmt.

# .rstrip()
#   Jede Zeile bringt ihren Zeilenumbruch MIT: "Hermione\n".
#   Ohne rstrip steht der in der Ausgabe - und jeder Vergleich geht
#   schief: "Hermione\n" == "Hermione" ist False.
```

**Fassung 6: beides zusammen, sortiert.**

```python
names = []

with open("names.txt") as file:
    for line in file:
        names.append(line.rstrip())

for name in sorted(names, reverse=True):
    print(f"hello, {name}")
```

```python
# Warum erst sammeln und dann sortieren?
# Sortieren geht nur, wenn ALLES da ist. Beim zeilenweisen Lesen weiss
# man bei Zeile 1 noch nicht, was in Zeile 8 steht. Also: erst die
# ganze Datei in eine Liste, dann sorted.
#
# "r" fehlt hier absichtlich - Lesen ist die Grundeinstellung.

# reverse=True
#   dreht die Reihenfolge um. Wieder ein benannter Parameter mit
#   Standardwert, wie language="alias" bei emojize und indent=2 bei
#   json.dumps. Drittes Mal dasselbe Muster.
```

**Die kompakte Fassung**, die Malan noch zeigt:

```python
with open("names.txt") as file:
    for line in sorted(file):
        print("hello,", line.rstrip())
```

`sorted(file)` sortiert die Zeilen direkt — ohne Zwischenliste. Kürzer,
aber nicht besser: die Zeilenumbrüche sind beim Sortieren noch dran, und
`line.rstrip()` muss trotzdem sein.

---

## students.py — von `split` zu `DictReader`

Dieselbe Treppe nochmal, diesmal mit Tabellen statt einzelnen Namen.

**Fassung 1: nach Position.**

```python
with open("students.csv") as file:
    for line in file:
        row = line.rstrip().split(",")
        print(f"{row[0]} is in {row[1]}")
```

**Fassung 2: entpacken.**

```python
name, house = line.rstrip().split(",")
```

```python
# Zwei Namen links, eine Liste mit zwei Teilen rechts: Python verteilt.
# Kenne ich aus Woche 3, outdated.py:
#       month, day, year = date.split("/")
#
# row[0] und row[1] sind Positionen, bei denen man nachzaehlen muss.
# name und house sagen, was drinsteht.
```

**Fassung 3 bis 5: Dictionaries statt Text.**

```python
students = []

with open("students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        student = {"name": name, "house": house}
        students.append(student)

for student in students:
    print(f"{student['name']} is in {student['house']}")
```

```python
# Warum nicht einfach Text sammeln?
#   students.append(f"{name} is in {house}")
# Dann steht in der Liste ein fertiger SATZ - und nach dem Namen
# sortieren geht nicht mehr, weil "Harry is in Gryffindor" ein einziger
# Brocken ist. Als Dictionary bleiben Name und Haus getrennt.

# Eine Liste von Dictionaries ist die normale Form fuer Tabellendaten:
#   aussen die Liste = die Zeilen
#   innen das Dict    = die Spalten einer Zeile

# print(f"{student['name']} is in {student['house']}")
#                        ^^            ^^
#   Aussen ", also innen '. Dasselbe Zeichen zweimal wuerde den String
#   in der Mitte beenden. Keine Regel ueber innen und aussen - nur:
#   zwei VERSCHIEDENE.
```

**Fassung 6: sortieren mit eigener Funktion.**

```python
def get_name(student):
    return student["name"]

for student in sorted(students, key=get_name):
    print(f"{student['name']} is in {student['house']}")
```

```python
# sorted(names) ist klar: Text, alphabetisch. Aber wonach soll Python
# eine Liste aus DICTIONARIES sortieren? Nach Name? Nach Haus? Es kann
# es nicht wissen - also muss man es sagen.

# key= nimmt eine FUNKTION, keinen Wert.
# sorted ruft sie fuer jedes Element einmal auf und sortiert nach dem,
# was zurueckkommt.

# key=get_name   OHNE Klammern.
#   Nicht das Ergebnis wird uebergeben, sondern die Funktion SELBST -
#   sorted ruft sie schon noch auf, einmal pro Element.
#   key=get_name() waere falsch: die Klammern heissen "jetzt ausfuehren".
```

**Fassung 7: dasselbe als `lambda`.**

```python
for student in sorted(students, key=lambda student: student["name"]):
```

```python
# lambda ist dieselbe Funktion ohne Namen, direkt an der Stelle, wo sie
# gebraucht wird.
#     links vom Doppelpunkt    der Parameter
#     rechts davon             das, was zurueckkommt
# Kein def, kein return, kein Name.

# Wofuer das gut ist: get_name wird genau EINMAL benutzt, und zwar genau
# hier. Eine Funktion, die nur an einer Stelle gebraucht wird, braucht
# keinen Namen - der Name waere nur eine zweite Stelle, an der man
# nachschauen muss.

# Ein lambda GIBT ZURUECK, es druckt nicht. Deshalb passt es in key=,
# max(), min(), sorted() - ueberall da, wo etwas anderes die Funktion
# aufruft und auf das Ergebnis wartet.
```

**Fassung 8: das `csv`-Modul.**

```python
import csv

students = []

with open("students.csv") as file:
    reader = csv.reader(file)
    for name, home in reader:
        students.append({"name": name, "home": home})

for student in sorted(students, key=lambda student: student["name"]):
    print(f"{student['name']} is from {student['home']}")
```

```python
# WARUM es das Modul gibt - das war der Fehler des Abends:
#
#   ValueError: too many values to unpack (expected 2, got 3)
#
# Harrys Adresse IST "Number Four, Privet Drive" - ein Komma MITTEN im
# Wert. split(",") zaehlt stumpf Kommas und sieht drei Felder.
#
# In CSV kommen Werte mit Komma in Anfuehrungszeichen:
#       Harry,"Number Four, Privet Drive"
# split versteht das nicht. csv.reader versteht es.
#
# Die Fehlermeldung zeigte auf die Python-Zeile, der Fehler steckte in
# der CSV-DATEI. Wenn ein Programm eine Datei liest, kann der Fehler in
# der Datei liegen. Die Zeilennummer sagt, wo es AUFFIEL, nicht, wo es
# herkommt.
```

**Fassung 9: `DictReader`.**

```python
with open("students.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        students.append({"name": row["name"], "home": row["home"]})
```

```python
# csv.reader      gibt pro Zeile eine LISTE:       ["Harry", "..."]
#                 Zugriff ueber die Position:      row[0], row[1]
#
# csv.DictReader  gibt pro Zeile ein DICTIONARY:   {"name": "Harry", ...}
#                 Zugriff ueber den Spaltennamen:  row["name"]
#
# DictReader nimmt die erste Zeile der Datei als KOPFZEILE und baut
# daraus die Schluessel. Deshalb muss "name,home" oben in der Datei
# stehen - und deshalb darf man dann nicht mehr csv.reader nehmen,
# sonst kommt die Kopfzeile als Datensatz mit durch.

# Warum DictReader besser ist:
#   row["home"] haelt auch, wenn jemand eine Spalte dazwischenschiebt.
#   row[1] zeigt dann ploetzlich auf etwas anderes - und das Programm
#   stuerzt nicht ab, es rechnet FALSCH. Das ist der schlimmere Fehler.
```

---

## students.py, zweite Hälfte — schreiben statt lesen

```python
import csv

name = input("What's your name? ")
home = input("Where's your home? ")

with open("students.csv", "a") as file:
    writer = csv.writer(file)
    writer.writerow([name, home])
```

```python
# Das Gegenstueck zu csv.reader. writerow nimmt eine LISTE und macht
# daraus eine Zeile - mit Kommas dazwischen und Anfuehrungszeichen
# drumherum, wo es noetig ist. Genau die Arbeit, die man von Hand
# falsch machen wuerde.
#
# "a" nicht vergessen. Mit "w" waere die ganze Tabelle weg und es
# stuende nur der neue Datensatz drin.
```

Und dasselbe mit Spaltennamen:

```python
with open("students.csv", "a") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "home"])
    writer.writerow({"name": name, "home": home})
```

```python
# fieldnames=["name", "home"]
#   Muss man mitgeben - beim Schreiben gibt es keine Kopfzeile, aus der
#   sich die Reihenfolge ablesen liesse. Die Liste legt fest, welche
#   Spalte zuerst kommt.
#
# Dann nimmt writerow ein DICTIONARY statt einer Liste, und DictWriter
# sortiert die Werte selbst in die richtige Spalte. Egal, in welcher
# Reihenfolge sie im Dictionary stehen.
#
# Vier Namen, zwei Paare - das ist die ganze Logik von Woche 6:
#       reader  <-> writer        ueber Positionen, mit Listen
#       DictReader <-> DictWriter ueber Spaltennamen, mit Dictionaries
```

---

## costumes.py — Bilder mit PIL

```python
import sys

from PIL import Image

images = []

for arg in sys.argv[1:]:
    image = Image.open(arg)
    images.append(image)

images[0].save(
    "costume.gif", save_all=True, append_images=images[1:], duration=200, loop=0
)
```

```python
# from PIL import Image
#      ^^^         ^^^^^
#      |           Image ist eine KLASSE in dieser Bibliothek
#      |
#      Die Bibliothek heisst beim Installieren pillow
#      (pip install pillow), beim Importieren aber PIL.
#      Gross geschrieben. Einer der wenigen Faelle, wo der Name beim
#      Installieren ein anderer ist als beim Importieren.

# for arg in sys.argv[1:]:
#   Drittes Mal sys.argv - nach name.py und bitcoin.py aus Woche 4.
#   [1:] laesst den Dateinamen weg und nimmt alles, was dahinter stand.
#   Damit funktioniert es fuer zwei Bilder genauso wie fuer zwanzig.

# images[0].save(...)
#        ^^^
#   Das ERSTE Bild speichert sich selbst - und bekommt die anderen als
#   Anhang mit. Ungewohnt, aber so ist PIL gebaut: ein GIF ist ein Bild
#   mit weiteren Bildern dran.

#   save_all=True             auch die angehaengten speichern, nicht nur
#                             das erste. Ohne das: ein Standbild.
#   append_images=images[1:]  alle AUSSER dem ersten - das speichert ja
#                             schon. Wieder ein Ausschnitt ab Position 1,
#                             dasselbe wie bei sys.argv[1:] drueber.
#   duration=200              200 Millisekunden pro Bild
#   loop=0                    0 heisst NICHT null Durchlaeufe, sondern
#                             endlos. Eine Festlegung des GIF-Formats,
#                             nichts, was man sich herleiten kann.
```

**Die zwei Fehler an diesem Abend** — beide nicht im Code:

```
python costumes.py
IndexError: list index out of range
```

Ohne Dateinamen dahinter ist `sys.argv[1:]` leer, die Schleife läuft kein
einziges Mal, `images` bleibt `[]` — und `images[0]` greift ins Leere. Das
Programm verhält sich richtig; die Eingabe fehlte.

```
python costumes.py costume1.gif costume2.gif
FileNotFoundError: [Errno 2] No such file or directory: 'costume1.gif'
```

Die beiden Bilder liegen nicht im Ordner. Malan hat sie aus dem
CS50-Downloadpaket, im Video sieht man das nie. **Zweites Mal dieselbe
Sache** — bei `itunes.py` in Woche 4 war es die Textdatei.

> **Die Regel daraus:** Wenn ein Programm eine Datei liest, die man nie
> angelegt hat, fehlt eine **Datei**, keine Codezeile. `FileNotFoundError`
> nennt sogar den Namen, nach dem gesucht wurde. Mit zwei beliebigen
> eigenen Bildern gleicher Größe läuft das Programm.

---

## Was in Teil 7 neu dazukam

| | |
|---|---|
| `open(name, modus)` | `"r"` lesen, `"w"` neu schreiben, `"a"` anhängen |
| `with open(...) as f:` | schließt von selbst, auch bei einem Fehler |
| `file.write()` | setzt **keinen** Zeilenumbruch — `\n` selbst mitschicken |
| `for line in file:` | zeilenweise, ohne alles in den Speicher zu holen |
| `.rstrip()` | der Zeilenumbruch muss weg, sonst schlägt jeder Vergleich fehl |
| `sorted(..., reverse=True)` | Reihenfolge umdrehen |
| `key=` | sortieren nach einem Kriterium — nimmt eine **Funktion** |
| `lambda` | dieselbe Funktion ohne Namen, an Ort und Stelle |
| `csv.reader` / `writer` | über Positionen, mit Listen |
| `csv.DictReader` / `DictWriter` | über Spaltennamen, mit Dictionaries |
| `from PIL import Image` | Bilder öffnen und als GIF zusammenspeichern |
| `_` | Variablenname für etwas, das man absichtlich nicht benutzt |

**Das Muster, das sich zum dritten Mal wiederholt.** Erst die Fassung, die
das Problem hat, dann das Werkzeug:

| Woche | die Wand | die Tür |
|---|---|---|
| 3 | `if`-Ketten für jede falsche Eingabe | `try`/`except` |
| 4 | alles selbst schreiben | `import` |
| 6 | `line.split(",")` | das `csv`-Modul |

Dass man das Werkzeug erst zu schätzen weiß, wenn man ohne es gearbeitet
hat, ist kein Python-Thema. Deshalb lohnt es sich, die Zwischenfassungen
stehen zu lassen statt sie zu löschen.

**Und die eigentliche Neuerung der Woche:** bis Woche 5 hat jedes Programm
alles vergessen, sobald es zu Ende war. Ab jetzt nicht mehr. Ein Programm,
das etwas behält, ist der Unterschied zwischen einer Übung und einem
Werkzeug — und genau das braucht das FM-Auslegungstool später, wenn es ein
Projekt speichern soll.

---

# Teil 8 — Problem Set 6 (Dateien)

Vier Programme, die alle dieselbe Form haben: **etwas kommt von außen rein,
etwas wird daraus gemacht, etwas kommt heraus.** Keine einzige `input()`-Zeile
im ganzen Problem Set. Das ist der Unterschied zwischen einer Übung und
einem Werkzeug.

Der Rahmen, der viermal wiederkommt:

```python
# 1. stimmt die Anzahl der Argumente?
# 2. stimmt der NAME (Endung)?
# 3. try: öffnen  /  except: Datei gibt es nicht
# 4. die eigentliche Arbeit
```

**Die Reihenfolge ist Pflicht, nicht Geschmack.** Die Begründung steht bei
Aufgabe 1.

---

## Aufgabe 1 — lines.py

Zählt die Codezeilen einer Python-Datei. Leerzeilen und Kommentare zählen
nicht, Docstrings schon.

```python
import sys

if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")
elif not sys.argv[1].endswith(".py"):
    sys.exit("Not a Python file")
```

```python
# DIE REIHENFOLGE: erst die Anzahl, dann der Name.
#
# Stuende die Endungspruefung zuerst, wuerde sys.argv[1] auf etwas
# zugreifen, das es bei "python lines.py" ohne Argument gar nicht gibt:
#       IndexError: list index out of range
# statt der eigenen Meldung. Erst pruefen, DASS etwas da ist, dann
# pruefen, WAS es ist.
#
# Genau der Fehler aus Problem Set 5, fuel.py: dort stand "if x > y"
# vor der Division, und "1/0" lieferte ValueError statt
# ZeroDivisionError. Diesmal von allein richtig.

# "File does not exist" steht ABSICHTLICH nicht in dieser Kette.
# Ob eine Datei existiert, weiss man erst beim Oeffnen.
```

```python
line_count = 0
try:
    with open(sys.argv[1]) as file:
        for line in file:
            stripped_line = line.lstrip()
            if stripped_line.strip() and not stripped_line.startswith("#"):
                line_count += 1
except FileNotFoundError:
    sys.exit("File does not exist")

print(line_count)
```

```python
# ZAEHLER statt readlines().
# Der erste Entwurf war:
#       lines = file.readlines()
#       print(len(lines))
# Das zaehlt aber ALLES. Um Kommentare rauszuwerfen, muesste man jede
# Zeile doch einzeln ansehen - also gleich die Schleife nehmen.
#
# Die Faustregel: readlines() gibt eine fertige Liste, gut wenn man die
# GANZE Liste braucht (zum Sortieren etwa, wie bei names.py). Hier will
# man die Zeilen gar nicht haben, sondern nur zaehlen, wie viele eine
# Bedingung erfuellen. Dafuer ist Zaehler + Schleife gebaut.

# if stripped_line.strip() and not ...
#    ^^^^^^^^^^^^^^^^^^^^^
#    Kein Vergleich! Ein leerer String gilt als False, ein nicht-leerer
#    als True. "if text:" statt "if text != ''". Gilt auch fuer leere
#    Listen, leere Dictionaries und die Null.
#
#    Damit erschlaegt EINE Pruefung beide Faelle: die ganz leere Zeile
#    und die, in der nur Leerzeichen stehen - denn strip() macht aus
#    "   \n" den leeren String.

# .lstrip() VOR dem startswith:
#    "    # Kommentar" faengt nicht mit # an, sondern mit Leerzeichen.
#    Ohne das Abschneiden wuerde jeder eingerueckte Kommentar mitgezaehlt.
#
#    Kuerzer ginge es mit EINEM .strip() - das schneidet beide Seiten ab
#    und erledigt Leerzeilenpruefung und #-Suche in einem.

# Ein DOCSTRING faengt mit """ an, nicht mit #, und wird deshalb
# mitgezaehlt. Steht so ausdruecklich in der Aufgabe: ein Docstring ist
# ein String, kein Kommentar.
```

---

## Aufgabe 2 — pizza.py

Gibt eine CSV-Datei als Rahmentabelle aus.

```python
import sys
import csv
from tabulate import tabulate

if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")
elif not sys.argv[1].endswith(".csv"):
    sys.exit("Not a CSV file")
```

```python
# Derselbe Block wie in lines.py, mit genau ZWEI Aenderungen:
#       .py  ->  .csv
#       "Not a Python file"  ->  "Not a CSV file"
#
# Der RAHMEN war richtig mituebernommen. Der Zaehlblock darunter
# anfangs auch - und der war falsch, weil eine Pizzatabelle keine
# Kommentarzeilen hat. Das ist die Kunst beim Wiederverwenden:
# unterscheiden, welcher Teil zur FORM gehoert und welcher zur alten
# AUFGABE.
```

```python
pizza = []

try:
    with open(sys.argv[1]) as file:
        reader = csv.DictReader(file)
        for row in reader:
            pizza.append(row)
except FileNotFoundError:
    sys.exit("File does not exist")

print(tabulate(pizza, headers="keys", tablefmt="grid"))
```

```python
# pizza.append(row)   -   row GANZ anhaengen, nichts herauspicken.
#
# Der erste Entwurf war:
#       pizza.append({"small": row["small"], "large": row["large"]})
# Drei Fehler auf einmal:
#   1. row IST schon ein Dictionary. DictReader hat die Arbeit gemacht.
#      Auseinandernehmen und wieder zusammensetzen bringt nichts.
#   2. Die Spalten heissen gar nicht so - sie heissen so, wie es in der
#      KOPFZEILE der Datei steht.
#   3. regular.csv und sicilian.csv haben VERSCHIEDENE Kopfzeilen. Das
#      Programm darf die Spaltennamen also gar nicht kennen.
#
# Beweis: beide Dateien laufen durch dasselbe Programm und bringen je
# ihre eigene Ueberschrift mit. Ohne eine einzige Aenderung im Code.

# open("pizza.csv", "a")  war der zweite Entwurf - gleich doppelt falsch:
#   - Fest eingetragener Name macht die vier Pruefungen darueber zur
#     Deko. Man prueft sorgfaeltig das Argument und oeffnet dann eine
#     andere Datei.
#   - "a" LEGT DIE DATEI AN, wenn es sie nicht gibt. Dann kann
#     except FileNotFoundError nie ausloesen - statt eines Fehlers
#     entsteht still eine leere Datei. Zum Lesen gar keinen Modus
#     angeben.

# tabulate(...)
#    headers="keys"    Ueberschriften aus den Schluesseln der
#                      Dictionaries. Deshalb war DictReader die richtige
#                      Wahl und nicht reader.
#    tablefmt="grid"   das Format mit den +---+-Rahmen.
#
#    Bibliothek und Funktion heissen GLEICH, daher "from tabulate
#    import tabulate". Anders als emoji/emojize und pyfiglet/figlet.
#
#    tabulate GIBT ZURUECK, es druckt nicht. Deshalb print drum.
```

---

## Aufgabe 3 — scourgify.py

Liest eine CSV mit `name,house`, trennt den Namen auf, schreibt eine neue
mit `first,last,house`.

```python
import csv
import sys

if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")
```

```python
# ZWEI Argumente, also len(sys.argv) == 3.
#
#       python scourgify.py before.csv after.csv
#       ["scourgify.py",     "before.csv", "after.csv"]
#         Position 0          Position 1    Position 2
#
# Position 0 ist IMMER die Datei selbst. Die erwartete Laenge ist
# Anzahl der Argumente + 1.
#
# Beim Umbauen von einem auf zwei Argumente aendert sich die Zahl an
# ZWEI Stellen. Eine zu vergessen faellt erst auf, wenn man genau
# diesen Fall testet.

# Keine Endungspruefung - verlangt die Aufgabe hier nicht.
```

```python
students = []

try:
    with open(sys.argv[1]) as file:
        reader = csv.DictReader(file)
        for row in reader:
            last, first = row["name"].split(", ")
            students.append({"first": first, "last": last, "house": row["house"]})
except FileNotFoundError:
    sys.exit(f"Could not read {sys.argv[1]}")
```

```python
# DER KNOTEN DES ABENDS war diese Zeile. Erster Versuch:
#       name, house = row["name"].split(", ")
#
# Falsch, weil zwei Dinge vermischt wurden. Was in row steht:
#
#   row = {"name": "Potter, Harry",   "house": "Gryffindor"}
#                   \___________/              \_________/
#             split(", ") macht daraus zwei    bleibt wie es ist,
#                "Potter"   "Harry"            kommt NICHT aus dem split
#                  last      first
#
# Aus dem Aufteilen fallen nur die ZWEI NAMENSTEILE heraus. Das Haus
# steht in einer eigenen Spalte und wird einfach durchgereicht.

# last, first - nicht first, last.
#   Links vom Komma steht der Nachname: "Potter, Harry".
#   Also ist Position 0 der Nachname.
#
# Dass die Zeile "last, first" sagt und die naechste Zeile mit "first"
# anfaengt, ist kein Fehler - das IST die Aufgabe. Die Eingabe hat eine
# andere Reihenfolge als die Ausgabe.

# split(", ") mit Komma UND Leerzeichen - genau wie in outdated.py
# (Woche 3), wo "September 8, 1636" an derselben Stelle getrennt wurde.

# f"Could not read {sys.argv[1]}" - erste Fehlermeldung im Problem Set,
# die den Dateinamen EINSETZT. Deshalb f-String.
```

```python
with open(sys.argv[2], "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["first", "last", "house"])
    writer.writeheader()
    for student in students:
        writer.writerow(student)
```

```python
# "w"           NEU schreiben. Mit "a" haengt jeder Programmstart
#               dieselben Leute nochmal hinten dran.
#
# newline=""    Unter Windows PFLICHT. Ohne das steht zwischen jeder
#               Zeile eine Leerzeile in der fertigen Datei.
#
# writeheader() schreibt die fieldnames als erste Zeile: first,last,house
#               Verlangt die Aufgabe ausdruecklich.
#
# fieldnames    muss man beim SCHREIBEN mitgeben - es gibt ja noch keine
#               Kopfzeile, aus der sich die Reihenfolge ablesen liesse.
#               Danach sortiert DictWriter die Werte selbst an die
#               richtige Stelle, egal wie sie im Dictionary stehen.

# Das append stand im ersten Entwurf AUSSERHALB der Schleife. Dann
# laeuft es einmal am Ende statt einmal pro Zeile - und last/first sind
# dann vom letzten Durchlauf oder gar nicht vorhanden.
# Einrueckung ist keine Optik, sie ist die Aussage.

# Dieses Programm gibt NICHTS auf dem Bildschirm aus. Sein Ergebnis ist
# die Datei. Das ist in Ordnung so.
```

---

## Aufgabe 4 — shirt.py

Legt `shirt.png` auf ein Foto und speichert das Ergebnis.

```python
import os
import sys
from PIL import Image, ImageOps

if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")

input_ext = os.path.splitext(sys.argv[1])[1].lower()
output_ext = os.path.splitext(sys.argv[2])[1].lower()

if output_ext not in [".jpg", ".jpeg", ".png"]:
    sys.exit("Invalid output")
elif input_ext != output_ext:
    sys.exit("Input and output have different extensions")
```

```python
# FUENF Fehlermeldungen, die meisten im Problem Set. Und die schaerfsten
# Regeln: drei erlaubte Endungen statt einer, Gross/Klein egal, und
# beide muessen UEBEREINSTIMMEN.

# os.path.splitext("Bild.JPG")  ->  ("Bild", ".JPG")
#                            [1] ist die Endung, MIT Punkt.
#                       .lower() macht Gross/Klein egal.
#
# Der Punkt gehoert dazu! In der Liste stand zuerst "jpeg" ohne Punkt -
# damit haette foto.jpeg faelschlich "Invalid output" bekommen. Eine
# Sorte Fehler, die nur auffaellt, wenn man MIT .jpeg testet. Genau wie
# bei test_twttr.py, wo die ersten zwei Tests gegen ein kaputtes
# shorten gruen waren, weil in "hello" kein grosser Vokal vorkam.

# Die Anzahl MUSS wieder zuerst geprueft werden: splitext(sys.argv[2])
# wuerde sonst bei fehlenden Argumenten einen IndexError werfen.

# Zwei getrennte Meldungen fuer zwei getrennte Probleme:
#       before1.jpg -> after1.gif   "Invalid output"
#           .gif ist ueberhaupt nicht erlaubt
#       before1.jpg -> after1.png   "Input and output have different..."
#           .png waere erlaubt, passt nur nicht zur Eingabe
```

```python
shirt = Image.open("shirt.png")

try:
    photo = Image.open(sys.argv[1])
except FileNotFoundError:
    sys.exit("Input does not exist")

photo = ImageOps.fit(photo, shirt.size)
photo.paste(shirt, shirt)
photo.save(sys.argv[2])
```

```python
# from PIL import Image, ImageOps
#   Zwei Dinge aus derselben Bibliothek, mit Komma. ImageOps ist die
#   Werkzeugkiste fuers Zuschneiden.
#   Heisst beim Installieren pillow, beim Importieren PIL.

# "shirt.png" steht FEST im Code - und das ist richtig. Das T-Shirt ist
# immer dasselbe. Nur das Foto kommt von aussen. Nicht alles, was ein
# Dateiname ist, gehoert in sys.argv.

# shirt.size                 die Masse des T-Shirts als Paar (Breite, Hoehe)
# ImageOps.fit(photo, ...)   verkleinert UND beschneidet das Foto auf
#                            exakt diese Masse. Muss sein: zwei Bilder
#                            lassen sich nur uebereinanderlegen, wenn
#                            sie gleich gross sind.

# photo.paste(shirt, shirt)
#                    ^^^^^
#   Zweimal dasselbe, mit Absicht:
#       das erste shirt = WAS aufgeklebt wird
#       das zweite      = die SCHABLONE
#
#   Nur wo das T-Shirt-Bild undurchsichtig ist, wird geklebt. Der
#   transparente Rand bleibt frei und man sieht den Muppet darunter.
#   Ohne Schablone kaeme ein rechteckiger Klotz ueber das halbe Foto.
#
#   Deshalb MUSS shirt.png ein PNG sein - JPG kann keine Transparenz.
```

---

## Was Problem Set 6 im Ganzen war

Technisch war nichts Neues dabei. `sys.argv` und `sys.exit` sind aus
Woche 4, `open`, `with` und `csv` aus Woche 6. Die Aufgabe war die
**Montage** — und genau die ist der Engpass, der im Lernplan seit Oktober
als solcher benannt ist.

Was viermal gleich war:

| | |
|---|---|
| **Erst zählen, dann lesen** | `len(sys.argv)` prüfen, **bevor** man `sys.argv[1]` anfasst |
| **Erst der Name, dann die Datei** | die Endung prüft man am String. Ob die Datei existiert, weiß man erst beim Öffnen |
| **`try` nur um das Öffnen** | `FileNotFoundError` ist der einzige Fehler, der dort zu erwarten ist |
| **Ein Fehler, eine Meldung** | `"Invalid output"` und `"Input and output have different extensions"` sind zwei verschiedene Probleme |

Und die zwei Lehren, die über Python hinausgehen:

**Ein Programm, dem man von außen sagt, womit es arbeiten soll, ist ein
Werkzeug.** Eins mit fest eingebautem Dateinamen ist eine Einbahnstraße.
Deshalb lief dasselbe `pizza.py` über `regular.csv` und `sicilian.csv`,
und deshalb stand `"pizza.csv"` im Code falsch, obwohl das Programm damit
sogar lief.

**Wiederverwenden heißt auswählen.** Der Fehlerblock aus `lines.py` passte
in `pizza.py` mit zwei Änderungen — der Zählblock darunter gehörte zur
alten Aufgabe. Siebtes Mal dieses Muster, aber zum ersten Mal mit einer
richtigen und einer falschen Entscheidung im selben Schritt. Die Frage
bleibt dieselbe: **brauche ich das hier, oder habe ich es nur zuletzt
benutzt?**


---

# Teil 9 — Woche 7, Mitschrieb (Reguläre Ausdrücke)

Drei Dateien. Wie in Woche 6 steht in zweien die ganze Entwicklung
untereinander, vom Dümmsten zum Brauchbaren. Und wieder gilt: Malan baut
erst die Fassung mit dem Problem, dann das Werkzeug.

Die Wand dieser Woche: **Text mit `if`, `split` und `endswith` zu prüfen
ist umständlich und bricht bei jeder neuen Schreibweise.**

---

## validate.py — eine E-Mail-Adresse prüfen

```python
import re

email = input("What's your email? ").strip()

# if re.search(r"^.+@.+\.edu$", email):
# if re.search(r"^[^@]+@[^@]+\.edu$", email):
# if re.search(r"^[a-zA-Z0-9_]+@[a-zA-Z0-9_]+\.edu$", email):
# if re.search(r"^\w+@\w+\.edu$", email):
#if re.search(r"^\w+@\w+\.edu$", email, re.IGNORECASE):

if re.search(r"^\w+@(\w+\.)?\w+\.edu$", email, re.IGNORECASE):
    print("Valid")
else:
    print("Invalid")
```

Jede auskommentierte Zeile ist eine Stufe, und jede Stufe ist die Antwort
auf **eine** Sorte falscher Eingabe:

| Muster | wirft raus |
|---|---|
| `^.+@.+\.edu$` | Adressen ohne `@` oder ohne `.edu` am Ende |
| `^[^@]+@[^@]+\.edu$` | `malan@@@harvard.edu` — kein zweites `@` |
| `^[a-zA-Z0-9_]+@…` | Leerzeichen, Sonderzeichen |
| `^\w+@\w+\.edu$` | dasselbe, nur kürzer geschrieben |
| `, re.IGNORECASE` | gar nichts. Es lässt **mehr** durch: `MALAN@HARVARD.EDU` |
| `(\w+\.)?` | gar nichts. Es lässt **mehr** durch: `cs50.harvard.edu` |

Die letzten beiden gehen in die andere Richtung. Ein Muster kann zu streng
sein, nicht nur zu locker. `^\w+@\w+\.edu$` lehnte `cs50.harvard.edu` ab,
obwohl die Adresse echt ist.

**Das `(\w+\.)?` zerlegt:**

| Teil | heißt |
|---|---|
| `\w+` | ein oder mehr Wortzeichen (`cs50`) |
| `\.` | ein echter Punkt |
| `( … )` | das beides zusammen als **eine Einheit** |
| `?` | die ganze Einheit darf fehlen |

Das `?` bezieht sich auf das, was **direkt davor** steht. Ohne Klammer wäre
es nur das `\.`. Dafür sind die Klammern da.

> **Grenze.** `a.b.harvard.edu` fällt durch,
> weil `?` nur **eine** Subdomain erlaubt. Mit `*` statt `?` gingen
> beliebig viele.

Die Eingabe ist übrigens wieder der häufigste Fehler gewesen: `MALAN@HARVARD:EDU`
mit Doppelpunkt statt Punkt gibt zu Recht `Invalid`. Das Programm hatte recht.

---

## format.py — aus „Malan, David" wird „David Malan"

```python
import re

name = input("What's your name? ").strip()
# if "," in name:
#     last, first = name.split(", ")
#     name = f"{first} {last}"
# print(f"hello, {name}")
if matches := re.search(r"^(.+), *(.+)$", name):
    # last, first = matches.groups()
    #name = f"{first} {last}"
    name = matches.group(2) + " " + matches.group(1)
print(f"hello, {name}")
```

**Die Wand (auskommentiert).** `split(", ")` ist festgenagelt auf genau
**Komma plus ein Leerzeichen**. `Malan,David` stürzt ab, weil `split` dann
nur ein Stück liefert und das Entpacken in zwei Variablen scheitert.

**Die Tür:**

```python
r"^(.+), *(.+)$"
```

| Teil | heißt |
|---|---|
| `^` … `$` | der ganze Text |
| `(.+)` | Gruppe 1: beliebig viele Zeichen — der Nachname |
| `, *` | ein Komma, dann **null oder mehr** Leerzeichen |
| `(.+)` | Gruppe 2: der Rest — der Vorname |

Das `*` nach dem Leerzeichen ist der Unterschied zu `split(", ")`. Damit
gehen `Malan, David`, `Malan,David` und `Malan,   David`.

**Warum `group(2) + " " + group(1)`?** Die Klammern werden **von links
nach rechts ab 1** durchgezählt. Gruppe 1 ist der Nachname, Gruppe 2 der
Vorname. Und weil wir sie vertauscht ausgeben, steht die 2 vorn.

Die auskommentierte Variante `last, first = matches.groups()` tut dasselbe:
`groups()` liefert **alle** Gruppen als Tupel, und man entpackt sie in zwei
Namen. Lesbarer, weil `first` und `last` etwas sagen und `group(2)` nicht.

**Das `:=`.** `if matches := re.search(…):` weist `matches` zu **und** prüft
es im selben Schritt. Ohne den Walross-Operator wären es zwei Zeilen:

```python
matches = re.search(r"^(.+), *(.+)$", name)
if matches:
```

**Warum das `if` nötig ist.** Bei `David Malan` (kein Komma) gibt `re.search`
`None` zurück, und `None.group(1)` würde abstürzen. Im `if` kommt man nur
hinein, wenn es einen Treffer gab. Ohne Treffer bleibt `name` unverändert,
und es gibt `hello, David Malan` aus.

---

## twitter.py — den Benutzernamen aus einer URL holen

```python
# url = input("URL: ").strip()
#
# # username = url.replace("https://twitter.com/", "")
#
# username = url.removeprefix("https://twitter.com/")
# print(f"Username: {username}")
#-------------------------------------------------------
import re

url = input("URL: ").strip()

# username = re.sub(r"^(https?://)?(www\.)?twitter\.com/", "", url)
# print(f"Username: {username}")

if matches := re.search(r"^https?://(?:www\.)?twitter\.com/(.+)$", url, re.IGNORECASE):
    print(f"Username:", matches.group(1))
```

Vier Wege, derselbe Name, und jeder löst das Problem des vorigen:

| | Problem |
|---|---|
| `replace("https://twitter.com/", "")` | ersetzt überall im Text, nicht nur am Anfang |
| `removeprefix("https://twitter.com/")` | nur **eine** feste Schreibweise. `http://`, `www.` oder ohne `https://` bleiben einfach stehen |
| `re.sub(r"^(https?://)?(www\.)?twitter\.com/", "", url)` | erlaubt Varianten, **ersetzt** aber nur. Bei einer URL, die gar nicht von Twitter kommt, bleibt sie unverändert und wird trotzdem als „Username" ausgegeben |
| `re.search(… (.+)$ …)` | prüft **und** holt. Ohne Treffer gibt es keine Ausgabe |

**Das `?:` in `(?:www\.)?`.** Die Klammer wird gebraucht, damit das `?`
auf das ganze `www.` wirkt. Gemerkt werden soll sie nicht. Ohne `?:` wäre
`www.` die Gruppe 1 und der Name die Gruppe 2, und `group(1)` gäbe
„www." aus. Mit `?:` bleibt der Name `group(1)`.

**Das `https?`.** Das `?` bezieht sich auf das `s`: `http` und `https`
gehen beide.

> **Lücke in meiner Fassung.** `(.+)$` nimmt **alles** bis zum Ende mit.
> `https://twitter.com/davidjmalan/status/123` ergäbe als „Username"
> `davidjmalan/status/123`. Besser wäre `([a-z0-9_]+)`: nur Buchstaben, Ziffern
> und Unterstrich, und dann hört der Treffer an einem `/` auf.

---

## Was Woche 7 im Ganzen war

| | |
|---|---|
| **Prüfen** | `re.search` als Ja/Nein: passt der Text auf die Form? |
| **Herausholen** | dasselbe `re.search`, aber mit `( )` und `.group()` |
| **Ersetzen** | `re.sub(muster, ersatz, text)` |
| **Wie oft** | `+` eins oder mehr, `*` null oder mehr, `?` null oder eins |
| **Gruppieren** | `( )` fasst zusammen **und** merkt sich. `(?: )` fasst nur zusammen |

Und der Gedanke, der über Python hinausgeht:

**Ein Muster wächst an seinen Fehlern.** Niemand schreibt
`^\w+@(\w+\.)?\w+\.edu$` auf einmal hin. Man fängt mit `.+@.+` an, findet
eine Eingabe, die durchkommt und nicht durchkommen sollte (oder umgekehrt),
und verschärft oder lockert eine Stelle. Jede Zeile im Mitschrieb oben ist
die Antwort auf **eine** konkrete Eingabe.

---

# Teil 10 — Problem Set 7 (Reguläre Ausdrücke)

## numb3rs.py — ist das eine gültige IPv4-Adresse?

Die Regel als Satz: *Vier Zahlen mit Punkten dazwischen, jede von 0 bis 255,
keine mit einer Null vorne, außer sie ist selbst die 0.*

```python
def validate(ip):
    if not isinstance(ip, str):
        return False

    pattern = r"^([0-9]{1,3}\.){3}[0-9]{1,3}$"
    if re.fullmatch(pattern, ip) is None:
        return False

    for teil in ip.split("."):
        if int(teil) > 255:
            return False
        if teil.startswith("0") and len(teil) > 1:
            return False
    return True
```

**Der Aufbau: drei Hürden, dann erst `True`.** Jede Hürde kann nur `False`
sagen. Wer an allen vorbeikommt, ist gültig.

**`isinstance(ip, str)`** fragt: Ist das überhaupt Text? Von `input` kommt
immer Text, nötig wäre es hier also nicht.

**Das Muster, Stück für Stück:**

| Stück | heißt |
|---|---|
| `[0-9]{1,3}` | eine bis drei Ziffern |
| `\.` | ein echter Punkt |
| `( … ){3}` | das Ganze dreimal: `192.` `168.` `0.` |
| `[0-9]{1,3}` | die vierte Zahl, ohne Punkt dahinter |

`^` und `$` sind bei `fullmatch` überflüssig, schaden aber nicht.

**Was das Muster nicht sieht:** `999.999.999.999` und `192.168.001.1` haben die
richtige Form. Darum kommt danach die Schleife.

**Die Schleife mit `"192.168.001.1"`:** `ip.split(".")` ergibt
`["192", "168", "001", "1"]`.

| `teil` | `int(teil) > 255` | Null vorne und länger als 1 | |
|---|---|---|---|
| `"192"` | nein | nein | weiter |
| `"168"` | nein | nein | weiter |
| `"001"` | nein, das ist `1` | **ja** | `return False` |

Die `"1"` am Ende wird gar nicht mehr angeschaut: `return` beendet die ganze
Funktion, nicht nur die Schleife.

**Warum `and`:** `"0"` fängt mit Null an, ist aber nur ein Zeichen lang, also
erlaubt. `"10"` ist länger als eins, fängt aber nicht mit Null an, also auch
erlaubt. Erst beides zusammen ist verboten.

## test_numb3rs.py

```python
def test_invalid_ipv4_addresses():
    assert validate("256.255.255.255") == False
    assert validate("192.168.001.1") == False
    assert validate("192.168.1.1.1") == False
    assert validate("192.168") == False
    assert validate("192.168.1") == False
    assert validate("255.255.255.256") == False
```

| Adresse | prüft |
|---|---|
| `256.255.255.255` | erste Zahl zu groß |
| `192.168.001.1` | führende Nullen |
| `192.168.1.1.1` | zu viele Teile |
| `192.168` und `192.168.1` | zu wenige Teile |
| `255.255.255.256` | **letzte** Zahl zu groß |

Die letzte Zeile habe ich nachträglich ergänzt. Ohne sie blieben alle Tests
grün, auch wenn `validate` nur die erste Zahl auf 255 prüfen würde.
