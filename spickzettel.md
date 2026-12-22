# Spickzettel — Python Grundlagen

Alles aus CS50P Woche 0 bis 2, in der Reihenfolge, in der es Sinn ergibt.
Nicht zum Auswendiglernen, sondern zum Nachschlagen.

Die Kästen **Stolperstein** sind Fehler, die mir selbst passiert sind.
Die lohnen sich am meisten.

---

## Inhalt

Das Ding ist über zweitausend Zeilen lang. **Nicht scrollen — suchen:**
`Strg + F`, Begriff eintippen, Enter. Oder hier klicken.

**Die Sprache**

| | |
|---|---|
| [Das Grundgerüst](#das-grundgerüst) | wie jedes kleine Programm aufgebaut ist |
| [Variablen](#variablen) | Namen vergeben, Namen überschreiben |
| [Datentypen](#datentypen) | `str`, `int`, `float`, `bool`, umwandeln |
| [Text bearbeiten](#text-bearbeiten) | `strip`, `split`, `title`, `in`, Zeichen zählen |
| [Ausgabe formatieren](#ausgabe-formatieren) | f-Strings, `:.2f`, `:,`, `end=`, `sep=` |
| [Bedingungen](#bedingungen) | `if`/`elif`/`else`, `and`/`or`/`not`, Ketten |
| [Rechnen](#rechnen) | `//`, `%`, `round`, `abs` |
| [Schleifen](#schleifen) | `while`, `for`, `range`, `break`, `continue` |
| [Listen](#listen) | anlegen, anhängen, durchlaufen, `sorted`, `len` |
| [Dictionaries](#dictionaries) | Schlüssel und Wert, `.get`, verschachteln |
| [Funktionen](#funktionen) | `def`, `return`, Parameter, Shadowing |

**Wenn etwas schiefgeht**

| | |
|---|---|
| [Fehler lesen](#fehler-lesen) | welche Meldung heißt was |
| [Fehler abfangen (Woche 3)](#fehler-abfangen-woche-3) | `try`/`except`, `raise`, `pass` |

**Was danach kam**

| | |
|---|---|
| [Bibliotheken benutzen (Woche 4)](#bibliotheken-benutzen-woche-4) | `import`, `pip`, `sys.argv`, `requests`, eigene Module |
| [Unit Tests (Woche 5)](#unit-tests-woche-5) | `assert`, `pytest`, `pytest.raises` |
| [Dateien lesen und schreiben (Woche 6)](#dateien-lesen-und-schreiben-woche-6) | `open`, `with`, `.rstrip`, CSV, `lambda`, PIL |
| [Reguläre Ausdrücke (Woche 7)](#reguläre-ausdrücke-woche-7) | `re.search`, Anker, Klassen, Flags, Gruppen, `:=`, `re.sub`, `fullmatch` |

**Werkzeuge**

| | |
|---|---|
| [Stil](#stil) | wie Code aussehen soll, damit man ihn morgen noch liest |
| [Terminal (PowerShell)](#terminal-powershell) | `cd`, `ls`, `mkdir`, `python` |
| [Git](#git) | `add`, `commit`, `push`, `status -uall` |
| [VS Code](#vs-code) | alle Tastenkürzel, Zeichen im Explorer |

**Für mich**

| | |
|---|---|
| [Nachschlagen statt auswendig lernen](#nachschlagen-statt-auswendig-lernen) | was man wissen muss und was man googelt |
| [Arbeitsweise, die sich bewährt hat](#arbeitsweise-die-sich-bewährt-hat) | was bei mir funktioniert, mit Beweis |
| [Noch offen](#noch-offen) | wo ich gerade stehe |

---

## Das Grundgerüst

Fast jedes kleine Programm hat dieselbe Form:

```python
text = input("Frage? ")        # 1. etwas hereinholen
ergebnis = text.upper()        # 2. damit etwas machen
print(ergebnis)                # 3. etwas ausgeben
```

Hereinholen, verarbeiten, ausgeben. Wenn du bei einer Aufgabe nicht
weiterkommst, frag dich zuerst: Was kommt rein? Was soll rauskommen?
Der Weg dazwischen ergibt sich meistens von selbst.

**Python macht nur, was dasteht.** Eine Rechnung wird nicht angezeigt,
nur weil sie gerechnet wurde — dafür braucht es `print`. Nur im
interaktiven Modus (`>>>`) wird jedes Ergebnis automatisch gezeigt.

### Von oben nach unten

Python liest die Datei Zeile für Zeile, von oben nach unten. Daraus folgt
eine Regel ohne Ausnahme:

> Eine Variable muss **angelegt** sein, bevor eine andere Zeile sie benutzt.

```python
fruits = {"apple": 130}        # erst anlegen
item = input("Item: ")
if item in fruits:             # dann benutzen
    print(fruits[item])
```

> **Stolperstein.** Steht die Prüfung über dem Dictionary, bricht Python
> mit `NameError` ab und kommt nie bis zur Zeile, in der das Dictionary
> entsteht. Die Reihenfolge im Editor **ist** die Reihenfolge der
> Ausführung.

Der interaktive Modus verhält sich anders: dort gilt alles, was man schon
getippt hat. Zeilen, die man zum Ausprobieren ins `>>>` eingibt, gehören
deshalb **nicht** in die Datei — ohne `print` passiert dort nichts
Sichtbares.

---

## Variablen

```python
x = 1
name = "Yusuf"
```

**Ein Variablenname ist ein Etikett, das du frei wählst.** Er hat nichts
damit zu tun, was der Benutzer eintippt. Bei `name = input()` landet die
Eingabe zur Laufzeit im Behälter mit dem Etikett `name` — im Code steht
sie nirgends.

> **Stolperstein.** `HELLO, WORLD = input()` — das legt zwei Behälter
> namens HELLO und WORLD an und scheitert. Was der Benutzer tippt, darf
> im Code nicht vorkommen.

Namen werden **klein** geschrieben, mit Unterstrichen:
`first_name`, `meal_time`. Großbuchstaben am Anfang sind für Klassen
reserviert (Woche 8).

---

## Datentypen

| Typ | Bedeutung | Beispiel |
|---|---|---|
| `int` | ganze Zahl | `42` |
| `float` | Kommazahl | `3.14` |
| `str` | Text (string) | `"hallo"` |
| `list` | Liste | `["a", "b"]` |
| `dict` | Zuordnung | `{"a": 1}` |

```python
int("1")        # Text -> ganze Zahl
float("1.5")    # Text -> Kommazahl
str(42)         # Zahl -> Text
type("1")       # zeigt den Typ an: str
```

**Warum das zählt:** `1 + 2` ergibt `3`, aber `"1" + "2"` ergibt `"12"`.
Bei Zahlen addiert `+`, bei Texten hängt es aneinander.

`input()` liefert **immer Text**, auch wenn Ziffern eingetippt werden.
Deshalb gleich beim Einlesen umwandeln:

```python
x = int(input("Was ist x? "))      # erst fragen, dann umwandeln
```

> **Stolperstein.** `int("7:30")` bricht ab — der Doppelpunkt ist keine
> Ziffer. Solche Eingaben muss man erst zerlegen (siehe `split`).

`int()` und `float()` brechen mit `ValueError` ab, wenn der Text keine
Zahl ist. Das Abfangen kommt in Woche 3.

### Kommazahlen sind ungenau

```
>>> 0.1 + 0.2
0.30000000000000004
```

Kein Python-Problem: der Computer rechnet binär, und viele Dezimalzahlen
sind dort nicht exakt darstellbar — wie 1/3 im Zehnersystem.

Zwei Konsequenzen für die Praxis:

- Kommazahlen **nie** mit `==` vergleichen. Stattdessen prüfen, ob die
  Differenz klein genug ist.
- Für Geld keine floats. `Decimal` nehmen oder in Cent als ganze Zahlen
  rechnen — sonst fehlt am Jahresende ein Cent.

---

## Text bearbeiten

```python
name.strip()                # Leerzeichen NUR am Anfang und Ende weg
name.strip("$")             # dieses Zeichen am Anfang und Ende weg
name.lower()                # alles klein
name.upper()                # alles groß
name.title()                # Erster Buchstabe jedes Wortes groß
name.replace(" ", "...")    # jedes Vorkommen ersetzen
name.split(" ")             # zerlegt an Leerzeichen -> Liste
name.split(":")             # zerlegt an einem anderen Trennzeichen
name.startswith("hello")    # fängt der Text damit an?
name.endswith(".pdf")       # hört er damit auf?
```

```
>>> "   hallo welt   ".strip()
'hallo welt'
>>> "Yusuf Ogul".split(" ")
['Yusuf', 'Ogul']
>>> "7:30".split(":")
['7', '30']
```

`.strip()` zerlegt nichts, es räumt nur außen auf. Zerlegen ist `.split()`.

### len() — wie viele?

`len()` gibt die **Anzahl** zurück. Es steht vorne, mit dem Wert in
Klammern — es ist kein `.befehl` hinten dran.

| Aufruf | zählt | Ergebnis |
|---|---|---|
| `len("CS50")` | Zeichen | `4` |
| `len(["a", "b", "c"])` | Einträge der Liste | `3` |
| `len(fruits)` | Schlüssel im Dictionary | `20` |

Typisch in einer Bedingung, als verketteter Vergleich:

```python
if 2 <= len(plate) <= 6:
```

### Welche Zeichen stecken drin?

Fragen, die ein Zeichen oder einen ganzen Text prüfen. Alle geben `True`
oder `False` zurück:

```python
"N".isupper()        # Großbuchstabe?
"n".islower()        # Kleinbuchstabe?
"5".isdigit()        # Ziffer?
"abc".isalpha()      # nur Buchstaben?
"ab12".isalnum()     # nur Buchstaben und Ziffern, kein . , - Leerzeichen?
```

Bei mehreren Zeichen gilt die Frage für **alle**: `"CS50".isdigit()` ist
`False`, weil nicht jedes Zeichen eine Ziffer ist.

> **Stolperstein.** `text.isalpha().isdigit()` — solche Fragen lassen sich
> **nicht aneinanderhängen**. Die erste liefert `True` oder `False`, und ein
> `True` kann man nicht nochmal fragen, ob es eine Ziffer ist:
> `AttributeError: 'bool' object has no attribute 'isdigit'`.
> Zwei Fragen heißt zwei getrennte Prüfungen, verbunden mit `and`.

`isdigit()` ist strenger als `int()`: `"-5".isdigit()` ist `False`, weil das
Minus keine Ziffer ist — `int("-5")` funktioniert aber. Bei negativen Zahlen
geben die beiden also verschiedene Antworten. Welche man will, hängt von der
Sache ab, nicht von Python.

> **Stolperstein.** Bei **leerem** Text ist jede dieser Fragen `False` —
> `"".isdigit()`, `"".isalpha()`, alle. Es ist ja nichts da, was eine
> Ziffer sein könnte. Gefährlich wird das zusammen mit Slicing: bei
> `"CS"[2:]` kommt ein leeres Stück heraus, und `"CS"[2:].isdigit()` ist
> `False`, obwohl nichts verkehrt ist.

**Es gibt kein `isvowel()`.** "Großbuchstabe" und "Ziffer" sind
Eigenschaften, die im Zeichensatz stehen und die Python kennt. "Vokal"
ist eine menschliche Kategorie und hängt von der Sprache ab — die Liste
schreibt man selbst hin. Je weiter man kommt, desto öfter ist es so: beim
FM-Tool weiß Python auch nicht, welche Lagerguthöhe welche Schutzklasse
auslöst.

Verketten ist üblich, und die **Reihenfolge zählt**:

```python
name = input("Name? ").strip().title()
text.strip().replace(" ", "...")   # erst außen aufräumen, dann ersetzen
```

Andersherum wären die äußeren Leerzeichen schon zu Punkten geworden,
bevor `strip` sie wegnehmen könnte.

Faustregel: zwei bis drei Aufrufe verketten, darüber hinaus aufteilen.
Sonst kommt man beim Fehlersuchen an die Zwischenergebnisse nicht heran.

### Mehrere Werte auf einmal

```python
first_name, last_name = name.split(" ")
x, o, y = "1 + 1".split(" ")
```

Die Anzahl links muss zur Anzahl rechts passen, sonst `ValueError`.

**Das ist der Unterschied, der leicht übersehen wird:**

```python
teile = zeile.split(" ")             # klappt IMMER, egal wie viele Teile
artikel, menge = zeile.split(" ")    # verlangt GENAU zwei
```

```
"Rohr 40"        →  ["Rohr", "40"]              beide Formen gehen
"Rohr"           →  ["Rohr"]                    ValueError: not enough values
"Rohr 3 Stueck"  →  ["Rohr", "3", "Stueck"]     ValueError: too many values
```

Wer links zwei Namen hinschreibt, stellt damit eine **Bedingung**. Das ist
nützlich: man kann sie mit `try` abfangen, statt die Anzahl selbst zu
prüfen.

### Slicing — Zeichen herausschneiden

```
>>> "hello, newman"[:5]
'hello'
>>> "hello"[0]
'h'
>>> "hello"[1:3]
'el'
```

Die Zählung beginnt bei **0**, und die Zahl hinter dem Doppelpunkt ist die
Stelle, **bis zu der** geschnitten wird (ohne sie selbst).

`startswith` / `endswith` sind robuster: bei leerer Eingabe geben sie
`False` zurück, während `text[0]` mit `IndexError` abbricht.

---

## Ausgabe formatieren

> **Stolperstein.** `print` steht **nie** rechts vom `=`. `text =
> print(...)` heißt: *gib etwas aus und merk dir das Nichts danach* — in
> `text` landet `None`. `print` legt etwas auf den Bildschirm und gibt
> nichts zurück. Fragen, rechnen und ausgeben sind getrennte Zeilen.

```python
print("hallo")
print("a", "b")              # a b  — Komma fügt ein Leerzeichen ein
print("meow" * 3)            # meowmeowmeow
print("meow", end="")        # ohne Zeilenumbruch am Ende
```

> **Stolperstein.** `print("E: ", wert)` ergibt `E:  180` mit Doppellücke —
> das Komma fügt zusätzlich zum Leerzeichen im Text noch eines ein.

### f-Strings

```python
print(f"hallo, {name}")
```

Das `f` vor dem Anführungszeichen nicht vergessen, sonst steht wörtlich
`{name}` da.

Der Doppelpunkt trennt: links **was**, rechts **wie**:

| Angabe | Wirkung | `1234.5678` wird zu |
|---|---|---|
| `.1f` | eine Nachkommastelle | `1234.6` |
| `.2f` | zwei Nachkommastellen | `1234.57` |
| `,` | Tausendertrennzeichen | `1,234.5678` |
| `,.2f` | beides kombiniert | `1,234.57` |

Achtung: Python nimmt das englische Format (Komma = Tausender,
Punkt = Dezimal). `1,234.57` heißt bei uns `1.234,57`.

### Sonderzeichen

```python
"\n"                            # Zeilenumbruch
"🙂"                            # Emoji sind normale Zeichen
"\N{SLIGHTLY SMILING FACE}"     # dasselbe, ohne das Zeichen zu tippen
```

Windows-Taste + Punkt öffnet die Emoji-Auswahl.

---

## Bedingungen

```python
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
else:
    print("F")
```

Was **eingerückt** unter `if` steht, läuft nur, wenn die Bedingung stimmt.
Einrücken mit der **Tab-Taste** (= 4 Leerzeichen, Python-Standard).

> **Stolperstein.** **Tabs und Leerzeichen nicht mischen.** Für dich sehen
> beide gleich aus, für Python nicht. Eine Datei, in der ein Teil der Zeilen
> mit Tab und ein Teil mit Leerzeichen eingerückt ist, bricht ab:
>
> `IndentationError: unindent does not match any outer indentation level`
>
> In VS Code für die ganze Datei reparieren: unten rechts in der Statusleiste
> auf `Spaces: 4` bzw. `Tab Size: 4` klicken, dann
> **„Convert Indentation to Spaces"**.

**Die Reihenfolge macht die Arbeit.** Kommt Python beim `elif` an, ist der
erste Zweig ja schon fehlgeschlagen — die Obergrenze braucht man dann nicht
mehr zu prüfen. Deshalb: das Speziellste zuerst, das Allgemeinste zuletzt.

```python
if greeting.startswith("hello"):   # muss zuerst stehen
    print("$0")
elif greeting.startswith("h"):     # sonst fängt dieser Zweig alles ab
    print("$20")
```

> **Stolperstein.** `else x == y:` ist ein Syntaxfehler. `else` nimmt
> **keine** Bedingung — das ist sein Sinn: "in allen anderen Fällen".
> Braucht man eine Bedingung, heißt es `elif`.

### Leer ist `False`

Ein leerer Text, eine leere Liste, ein leeres Dictionary und die Null
gelten in einer Bedingung als `False`. Alles andere als `True`.

```python
if text:            # statt  if text != ""
if not students:    # statt  if len(students) == 0
```

| gilt als `False` | gilt als `True` |
|---|---|
| `""` · `[]` · `{}` · `0` · `None` | jeder nicht-leere Text, jede gefüllte Liste, jede Zahl außer 0 |

Praktisch beim Prüfen von Zeilen: `line.strip()` wirft die Leerzeichen weg.
Bleibt nichts übrig, ist das Ergebnis `""` und damit `False`. **Eine**
Prüfung erschlägt damit beide Fälle — die ganz leere Zeile und die, in der
nur Leerzeichen stehen.

### Eine Weiche mit gemeinsamem Schluss

Wenn zwei verschiedene Eingabeformen zum selben Ergebnis führen sollen,
teilt man nur den Anfang auf:

```python
date = input("Date: ").strip()          # erst speichern

if "/" in date:                         # 9/8/1636
    month, day, year = date.split("/")
else:                                   # September 8, 1636
    monthday, year = date.split(", ")
    month, day = monthday.split(" ")
    month = months.index(month) + 1

month = int(month)                      # ab hier wieder gemeinsam
day = int(day)
year = int(year)
```

Beide Zweige füllen **dieselben Namen**. Alles danach — umwandeln, prüfen,
ausgeben — steht deshalb nur **einmal** da, nicht zweimal.

Damit das geht, muss die Eingabe vorher in eine Variable: man braucht sie
**zweimal**, einmal für die Frage `"/" in date` und einmal zum Zerlegen.

> **Stolperstein.** `input(date)` fragt **noch einmal**. Was in den
> Klammern von `input()` steht, ist nur die **Beschriftung**, die vor der
> Eingabe angezeigt wird — niemals die Quelle. Liegt der Text schon in
> `date`, arbeitet man direkt daran: `date.split("/")`.

### Vergleichen

```python
==   gleich          !=   ungleich
<    kleiner         <=   kleiner oder gleich
>    größer          >=   größer oder gleich
```

`=` legt einen Wert ab, `==` vergleicht. Zwei verschiedene Dinge.

### Verkettete Vergleiche

```python
if 7 <= time <= 8:         # richtig: Variable in der Mitte
```

Python liest `a <= b <= c` als `a <= b and b <= c`.

> **Stolperstein.** `score <= 90 <= 100` heißt `score <= 90 and 90 <= 100`.
> Der zweite Teil ist immer wahr, übrig bleibt `score <= 90` — und schon
> bekommt eine 88 die Note A. Die Variable gehört in die **Mitte**,
> Unter- und Obergrenze außen.

> **Stolperstein.** `1 < month > 12` sieht aus wie "zwischen 1 und 12",
> heißt aber `1 < month and month > 12` — *größer als 1 **und** größer als
> 12*. Wahr erst ab 13; die `0` kommt ungeprüft durch. Beim Verketten
> zeigen **beide** Zeichen in dieselbe Richtung: `1 <= month <= 12`.

Soll die Bedingung zuschlagen, wenn der Wert **nicht** im Bereich liegt,
schreibt man die gute Aussage hin und dreht sie mit `not` um:

```python
if not 1 <= month <= 12 or not 1 <= day <= 31:
    continue
```

Das liest sich wie der deutsche Satz: *wenn der Monat nicht zwischen 1 und
12 liegt, oder der Tag nicht zwischen 1 und 31.* Ausgeschrieben
(`month < 1 or month > 12 or day < 1 or day > 31`) ist es dasselbe, nur
doppelt so lang und doppelt so leicht falsch zu tippen.

### and, or, not

```python
if x > 0 and y > 0:
if name == "Harry" or name == "Ron":
if not done:
```

> **Stolperstein.** `x == "42" or "forty-two"` ist falsch. Jeder Vergleich
> braucht `x ==` davor — auch wenn man es im Kopf anders formuliert.

### match-case

```python
match name:
    case "Harry" | "Hermione" | "Ron":
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
    case _:
        print("Who?")
```

`case _:` ist das Gegenstück zu `else`. Das `|` heißt hier "oder", gilt
aber nur innerhalb von `case` — außerhalb schreibt man `or`.

---

## Rechnen

```python
+    -    *    /        # die üblichen
**   Potenz             # 2 ** 3 = 8
//   ganzzahlige Division
%    Rest (Modulo)
```

```
>>> 17 // 5     # wie oft passt 5 rein
3
>>> 17 % 5      # was bleibt übrig
2
```

`//` und `%` gehören zusammen: das eine gibt den ganzen Teil, das andere
den Rest.

**Wofür man Modulo braucht:**

```python
x % 2 == 0           # gerade (even), sonst ungerade (odd)
jahr % 4 == 0        # durch 4 teilbar (Schaltjahr, erster Schritt)
200 // 60, 200 % 60  # 3 Stunden und 20 Minuten
i % 3                # 0,1,2,0,1,2,... — reihum verteilen
```

Kurzformen beim Zuweisen:

```python
i += 1      # dasselbe wie i = i + 1
i -= 1      i *= 2      i /= 2
```

---

## Schleifen

### while — wiederholen, solange etwas gilt

```python
i = 0
while i < 3:
    print("meow")
    i += 1
```

Drei Teile, und alle drei braucht es:

1. **Startwert** vor der Schleife
2. **Bedingung** im `while`
3. etwas im Rumpf, das die Bedingung irgendwann falsch macht

> **Stolperstein.** Fehlt das `i += 1`, läuft die Schleife ewig.
> Abbrechen mit **Strg + C**.

### for — für jedes Element aus einer Sammlung

```python
for i in [0, 1, 2]:
    print("meow")
```

Kein Zähler nötig, kein Hochzählen, kein Endlosschleifen-Risiko.
Deshalb nimmt man `for`, wann immer die Anzahl vorher feststeht.

### range — Zahlen erzeugen

```python
for i in range(3):        # 0, 1, 2
    print("meow")
```

`range(3)` zählt **ab 0** und hört **vor** der 3 auf — also drei Durchläufe.
Dieselbe Logik wie beim Slicing.

```python
range(3)          # 0, 1, 2
range(1, 4)       # 1, 2, 3
range(0, 10, 2)   # 0, 2, 4, 6, 8
```

Wird die Zählvariable nicht gebraucht, schreibt man einen Unterstrich —
das Zeichen für "interessiert mich nicht":

```python
for _ in range(3):
    print("meow")
```

### Verschachtelte Schleifen

```python
for i in range(3):
    for j in range(3):
        print("#", end="")
    print()
```

Die innere Schleife läuft **komplett durch**, bevor die äußere einen
Schritt weitergeht. Ergebnis: drei Zeilen mit je drei `#`.

Das leere `print()` am Ende der äußeren Schleife macht den Zeilenumbruch,
den `end=""` innen unterdrückt hat.

### break und continue

```python
while True:
    n = int(input("n: "))
    if n > 0:
        break           # Schleife sofort verlassen
```

`break` bricht ab, `continue` springt zum nächsten Durchlauf.
`while True:` läuft endlos — nur sinnvoll **mit** einem `break` darin.

Das ist das Muster, um auf eine gültige Eingabe zu warten.

**`break` und `return` machen verschieden große Sprünge:**

| | verlässt |
|---|---|
| `break` | nur die Schleife — der Code darunter läuft weiter |
| `return` | die ganze Funktion — alles danach fällt weg |

> **Stolperstein.** `break` außerhalb einer Schleife ist ein `SyntaxError`.
> Es heißt "spring aus der Schleife" — ohne Schleife gibt es nichts, wo man
> herausspringen könnte.

### Sich etwas merken beim Durchlaufen

Manche Prüfungen lassen sich **nicht** an einem einzelnen Element
entscheiden. Beispiel: in `CS50P` ist am `P` nichts falsch — falsch ist,
dass **vorher schon Ziffern kamen**.

Dafür legt man eine Variable **vor** der Schleife an, die den Zustand
festhält:

```python
zahl_gekommen = False
for zeichen in plate:
    if zeichen.isdigit():
        zahl_gekommen = True
    elif zahl_gekommen:
        return False
```

Zwei Dinge sind entscheidend:

**Die Variable muss vor die Schleife.** Innerhalb würde sie bei jedem
Durchlauf neu angelegt — dann merkt sie sich nichts.

**`elif`, nicht `else`.** `else` nimmt keine Bedingung und würde bei jedem
Zeichen zuschlagen, das keine Ziffer ist — also auch bei den Buchstaben
*vor* der ersten Ziffer. Verboten sind Buchstaben aber nur **danach**, und
genau diese Einschränkung trägt das `elif`.

Dasselbe Muster braucht man für "war schon mal", "gab es bisher",
"alles bisher in Ordnung". Es ist der Schritt von *jedes Element einzeln
beurteilen* zu *den Verlauf beurteilen*.

---

## Listen

```python
students = ["Hermione", "Harry", "Ron"]

students[0]              # "Hermione" — Zählung beginnt bei 0
students[-1]             # "Ron" — von hinten
len(students)            # 3
students.append("Draco") # hinten anhängen
```

Durchlaufen geht direkt, ohne Index:

```python
for student in students:
    print(student)
```

Das ist der übliche Weg. Den Index braucht man nur, wenn man ihn
wirklich benutzt — dann:

```python
for i in range(len(students)):
    print(i + 1, students[i])
```

### in und not in

Prüfen, ob etwas drin ist:

```python
if "Harry" in students:
    print("gefunden")

if "Voldemort" not in students:
    print("nicht dabei")
```

`not in` ist das Gegenteil von `in`. Es spart oft ein `else`:

```python
for zeichen in wort:                      # so
    if zeichen not in "aeiouAEIOU":
        ergebnis += zeichen

for zeichen in wort:                      # nicht so
    if zeichen in "aeiouAEIOU":
        ergebnis += ""                    # tut nichts
    else:
        ergebnis += zeichen
```

**Achtung — `in` bedeutet bei Text etwas anderes als bei einer Liste:**

```python
zeichen in ["a", "e", "i"]     # Liste: ist es EINER DIESER Einträge?
zeichen in "aei"               # Text:  kommt es IRGENDWO darin vor?
```

Bei einzelnen Buchstaben läuft beides aufs Gleiche hinaus, und die
Textvariante ist kürzer. Das gilt aber nur, weil jedes "Element" genau
ein Zeichen lang ist.

> **Stolperstein.** `zeichen in "a,e,i,o,u"` — die Kommas sind Teil des
> Textes und zählen mit. Ein Komma in der Eingabe wird dann als Vokal
> behandelt und verschwindet: `Hello, World` wurde zu `Hll Wrld` statt
> `Hll, Wrld`. Entweder echte Liste mit eckigen Klammern, oder Text
> **ohne** Trennzeichen: `"aeiouAEIOU"`.

### .index() — an welcher Stelle steht es?

`in` fragt **ob** etwas drin ist, `.index()` fragt **wo**:

```python
months = ["January", "February", "March", ... , "December"]

months.index("January")      # 0
months.index("September")    # 8
```

Die Position zählt ab 0, Monate ab 1 — deshalb `+ 1`:

```python
month = months.index(month) + 1
```

Damit ist die Liste selbst die Umrechnungstabelle. Die **Reihenfolge** ist
die Information; ein Dictionary mit zwölf Einträgen wäre doppelte Arbeit.

**Nützlich:** `.index()` wirft einen `ValueError`, wenn der Wert nicht in
der Liste steht. Innerhalb eines `try` muss man unbekannte Werte dann
nicht selbst abfangen — `"Jan"` fliegt von allein raus.

> **Stolperstein.** `months.index("month")` sucht nach dem **Wort**
> `month`. Anführungszeichen machen aus einem Variablennamen Text.
> Gesucht werden soll der *Inhalt*, also ohne Anführungszeichen:
> `months.index(month)`.

---

### Liste oder Dictionary?

| | wofür |
|---|---|
| `[]` Liste | **sammeln** — Dinge in Reihenfolge, Dubletten erlaubt |
| `{}` Dictionary | **zählen oder nachschlagen** — ein Name zeigt auf einen Wert |

Die Frage ist nicht, was schöner ist, sondern: *brauche ich zu jedem Ding
noch einen zweiten Wert?*

```python
zaehler = {}        # grocery: Name -> Anzahl. Zählen.
persons = []        # adieu: nur die Namen, in Reihenfolge. Sammeln.
```

`.append()` gibt es **nur** bei Listen. Und Funktionen, die eine Aufzählung
erwarten — etwa `join` aus `inflect` — wollen eine Liste.

---

## Dictionaries

Eine Liste hat Positionen, ein Dictionary hat **Namen**:

```python
students = {
    "Hermione": "Gryffindor",
    "Harry": "Gryffindor",
    "Draco": "Slytherin",
}

students["Hermione"]     # "Gryffindor"
students["Luna"] = "Ravenclaw"     # neu dazu
```

Links der **Schlüssel** (key), rechts der **Wert** (value).
Nachschlagen geht über den Schlüssel, nicht über eine Nummer.

Durchlaufen:

```python
for name in students:                  # nur die Schlüssel
    print(name, students[name])

for name, house in students.items():   # beides auf einmal
    print(name, house)
```

Wann was: **Liste**, wenn die Reihenfolge zählt und alles gleichartig ist.
**Dictionary**, wenn du etwas unter einem Namen nachschlagen willst.

### Erst prüfen, dann nachschlagen

Ein Schlüssel, den es nicht gibt, bricht das Programm ab:

```python
students["Luna"]         # KeyError, wenn Luna nicht drin ist
```

Deshalb vorher fragen. `in` schaut bei einem Dictionary auf die
**Schlüssel**:

```python
if "Luna" in students:
    print(students["Luna"])
```

Alternative: `.get()` bricht nicht ab, sondern gibt `None` zurück.

```python
students.get("Luna")             # None statt KeyError
students.get("Luna", "unbekannt")   # oder ein Ersatzwert
```

Wann was: `if ... in`, wenn bei fehlendem Schlüssel **nichts** passieren
soll. `.get()` mit Ersatzwert, wenn du trotzdem etwas ausgeben willst.

### Groß- und Kleinschreibung

Wenn die Eingabe mit `.lower()` kleingemacht wird, müssen **alle
Schlüssel klein geschrieben sein**. Sonst können sie sich nie treffen.

```python
fruits = {"sweet cherries": 100}
item = input("Item: ").strip().lower()
```

> **Stolperstein.** `{"Sweet Cherries": 100}` mit `.lower()` auf der
> Eingabe wird **in keiner Schreibweise** gefunden — nicht als
> `Sweet Cherries`, nicht als `sweet cherries`. Der Eintrag steht im
> Dictionary, aber niemand kommt je an ihn heran. Totes Material.

### Daten gehören ins Dictionary, nicht in den Code

Zwanzig Früchte mit Kalorien — zwei Wege:

```python
if item == "apple":              # 20 Zweige, Zahlen im Code verstreut
    print("Calories: 130")
elif item == "banana":
    print("Calories: 110")
...
```

```python
fruits = {"apple": 130, "banana": 110, ...}    # 20 Datenzeilen
if item in fruits:                             # 2 Zeilen Logik, fertig
    print(f"Calories: {fruits[item]}")
```

Der Gewinn: ändert sich eine Zahl, änderst du eine Datenzeile. Beim
`elif`-Weg suchst du im Code. Und die Logik bleibt gleich lang, ob es
zwei Früchte sind oder zweihundert.

> **Stolperstein.** Nicht die Form aus dem Video übernehmen, ohne zu
> prüfen, ob sie passt. Eine **Liste von Dictionaries**
> (`[{"Item": "apple", "calories": 130}, ...]`) braucht man für mehrere
> Datensätze mit mehreren Feldern. Zum Nachschlagen eines einzelnen
> Werts reicht **ein** Dictionary — und spart die Schleife komplett.

> **Stolperstein.** Den Fehlerfall nicht in die Daten schreiben.
> `{"chocolate": ""}` für "ist keine Frucht" geht nicht auf: es gibt
> unendlich viele Dinge, die keine Frucht sind. Ins Dictionary kommt nur,
> was es wirklich gibt — alles andere erkennt man daran, dass es **nicht
> drin** ist.

---

## Funktionen

```python
def main():
    text = input()
    print(convert(text))


def convert(text):
    return text.replace(":)", "🙂")


main()
```

**Wie das läuft:** `main()` ganz unten startet das Programm — ohne
Einrückung, es gehört zu keiner Funktion. In `main` wird gefragt, das
Ergebnis landet in `text`. Dann wird `convert(text)` aufgerufen: der
Inhalt wandert in die Funktion. `convert` gibt mit `return` ein Ergebnis
zurück — dieses Ergebnis steht dann dort, wo `convert(text)` stand, und
`print` gibt es aus.

**`return` liefert zurück, `print` gibt aus.** Das ist der Kern: eine
Funktion rechnet und reicht das Ergebnis weiter; ausgegeben wird an einer
Stelle.

Regeln:

- `def name(...):` — Doppelpunkt am Ende nicht vergessen
- Unter jedem `def` muss mindestens eine eingerückte Zeile stehen.
  Eine leere Funktion ist ein Syntaxfehler.
- `def` legt die Funktion nur an. Ausgeführt wird sie erst beim Aufruf.
- `main()` muss **hinter** allen `def` stehen, die darin benutzt werden —
  sonst `NameError`, weil Python die Funktion noch nicht kennt. Deshalb ist
  der Aufruf die **letzte Zeile der Datei**.
- `return n * n`, nicht `return(n * n)` — `return` ist kein Befehl mit
  Klammern.

> **Stolperstein.** `def main():` definieren und `main()` am Ende
> vergessen — dann passiert gar nichts. Das Rezept steht im Buch,
> gekocht wird es nie.

> **Stolperstein.** Was **unter** einem `return` steht, läuft nie.
> `return` ist das Ende der Funktion, nicht nur eine Zeile darin.

### Funktionen, die eine Frage beantworten

Eine Funktion muss nicht rechnen — sie kann auch nur `True` oder `False`
zurückgeben. Das ist das Mittel, um viele Prüfungen übersichtlich zu
halten:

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

    return True
```

**Jede Regel bekommt ihren eigenen Block**, und bei Verstoß steigt
`return False` sofort aus — die restlichen Regeln werden gar nicht mehr
geprüft. Das `return True` ganz unten wird nur erreicht, wenn keine Regel
zugeschlagen hat.

Drei Gründe, warum das besser ist als eine lange Zeile mit `or`:

- Mit sechs Regeln ist eine `or`-Kette nicht mehr lesbar
- Eine siebte Regel kommt dazu, ohne dass man die anderen anfasst
- Die Ausgabe steht **einmal** im Code, in `main` — egal welche Regel
  verletzt ist

Weil die Funktion `True`/`False` liefert, passt sie direkt in ein `if`:
`if is_valid(plate):` — ohne `== True`. Namen mit `is_` davor sind die
übliche Form dafür.

### Scope — wo eine Variable existiert

Was in einer Funktion angelegt wird, lebt nur dort:

```python
def main():
    x = 5
    hello()

def hello():
    print(x)      # NameError: name 'x' is not defined
```

`x` gehört zu `main`, `hello` sieht es nicht. Wenn `hello` den Wert
braucht, muss er übergeben werden — `hello(x)`, und innen heißt er dann
so, wie es in `def hello(n):` steht. Der Name draußen und der Name drinnen
haben nichts miteinander zu tun.

### Shadowing — gleicher Name innen und außen

```python
n = 5

def square(n):
    return n * n

print(square(3))      # 9, nicht 25
```

Der Parameter gewinnt. Das äußere `n` bleibt unberührt.

Es bricht also nichts — aber der Leser muss erst prüfen, welches `n`
gemeint ist. Deshalb: Parameter bekommen neutrale Namen (`n`, `text`,
`wert`), die sprechenden Namen (`c`, `m`) stehen draußen.

**Bei eingebauten Namen bricht es sehr wohl etwas.** `input`, `print`,
`str`, `int`, `list`, `len`, `sum`, `max` gehören Python. Wer sie als
Variablennamen benutzt, zerstört das Werkzeug:

```python
input = input("Item: ")        # ab hier ist input kein Werkzeug mehr,
                               # sondern Text
zweite = input("Noch eine? ")  # TypeError: 'str' object is not callable
```

> **Stolperstein.** Beim ersten Aufruf fällt es nicht auf — die Zeile
> läuft noch. Erst der zweite Aufruf scheitert, und die Fehlermeldung
> zeigt auf die *zweite* Zeile, obwohl der Fehler in der ersten steht.
> `item`, `frucht`, `eingabe` — alles gut. `input` nicht.

Dasselbe gilt für **deine eigenen** Namen:

> **Stolperstein.** `for is_valid in plate:` — die Laufvariable heißt wie
> die Funktion, in der sie steht. Ab da ist `is_valid` ein einzelner
> Buchstabe. Laufvariablen heißen `zeichen`, `i`, `n` — nie wie etwas,
> das es schon gibt.

---

## Nachschlagen statt auswendig lernen

Niemand hat die Befehle im Kopf. Was man im Kopf hat, ist:
*"Ich brauche jetzt sowas wie Ersetzen — das muss es geben."*
Den Rest liest man nach.

**In VS Code:** Tipp `text.` — es klappt eine Liste aller Befehle auf,
die es für Text gibt, mit kurzer Erklärung.

**Im interaktiven Modus:**

```
python                  startet ihn, Eingabezeile wird zu >>>
dir("")                 listet alles auf, was man mit Text machen kann
dir([])                 dasselbe für Listen
help("".replace)        erklärt einen einzelnen Befehl (raus mit q)
exit()                  beendet ihn
```

**Ausprobieren statt raten:**

```
>>> "a b c".replace(" ", "...")
'a...b...c'
```

Das Denkmuster: *Was habe ich* (Text? Zahl? Liste?) und *was will ich
haben*. Der Typ bestimmt, welche Befehle überhaupt zur Verfügung stehen.

---

## Fehler lesen

Der **Traceback** ist das wichtigste Werkzeug. Von unten nach oben lesen:
unten steht, *was* falsch ist, darüber, *wo* (Datei und Zeilennummer),
und `^^^^^` markiert die Stelle.

| Meldung | Ursache |
|---|---|
| `SyntaxError: unterminated string literal` | Anführungszeichen nicht geschlossen |
| `SyntaxError: invalid syntax` | oft ein fehlender Doppelpunkt oder eine Klammer |
| `IndentationError` | Einrückung fehlt oder ist uneinheitlich |
| `NameError: name 'x' is not defined` | Variable existiert nicht, oder falscher Scope |
| `TypeError` | falscher Typ, z. B. Text mit Zahl addiert |
| `ValueError: invalid literal for int()` | `int("hallo")` — keine Zahl im Text |
| `ValueError: not enough values to unpack` | links mehr Variablen als rechts Werte |
| `IndexError: list index out of range` | Position gibt es nicht (zählt ab 0!) |
| `KeyError` | Schlüssel im Dictionary gibt es nicht |
| `AttributeError: 'bool' object has no attribute` | zwei Fragen aneinandergehängt, z. B. `.isalpha().isdigit()` |
| `can't open file ... No such file or directory` | falscher Ordner im Terminal, oder nicht gespeichert |

VS Code färbt zusammengehörige Klammern gleich ein. Wirkt eine Klammer
einsam, fehlt das Gegenstück.

---

## Fehler abfangen (Woche 3)

Fehler lesen ist das eine. Dafür sorgen, dass sie das Programm nicht
umwerfen, das andere.

**Die Denkweise:** nicht jeden Sonderfall vorher abfragen, sondern es
versuchen und den Absturz auffangen. *Lieber um Verzeihung bitten als
vorher um Erlaubnis fragen.*

Der Grund: Sonderfälle vorher aufzuzählen wird nie fertig. Bei `5 bar`
fehlt mal das Leerzeichen, mal steht ein Komma statt eines Punktes, mal
`BAR` groß. Es gibt immer einen Fall mehr.

```python
try:
    x = int(input("x: "))      # das hier kann schiefgehen
except ValueError:
    print("keine Zahl")        # falls genau dieser Fehler kommt
else:
    print(f"x ist {x}")        # nur wenn nichts schiefging
```

| Block | Bedeutung |
|---|---|
| `try:` | Versuch das. Es **kann** scheitern. |
| `except ValueError:` | Falls **dieser** Fehler kommt, mach stattdessen das. |
| `else:` | Es ist **nicht** gescheitert — mach weiter. |

**In `try` gehört so wenig wie möglich** — nur die Zeile, die wirklich
scheitern kann. Alles andere ins `else`. Sonst fängt das `except` später
Fehler mit, die aus ganz anderen Gründen entstehen, und man sucht an der
falschen Stelle.

> **Stolperstein.** Scheitert `int()`, wurde `x` nie angelegt. Wer danach
> trotzdem darauf zugreift, bekommt `NameError` — ein Fehler ersetzt den
> anderen. Genau dafür gibt es `else`.

### So lange fragen, bis es passt

Das ist der eigentliche Gewinn: `try` in eine Schleife packen.

```python
def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            pass
```

`pass` heißt "tu nichts" — hier sinnvoll, weil die Schleife von selbst
nochmal fragt. Der Benutzer sieht ja, dass die Frage wiederkommt.

`return` beendet die Funktion **und** die Schleife, sobald die Umwandlung
geklappt hat. Danach ist der Aufruf wieder eine Zeile — nur eine, die nicht
mehr abstürzen kann.

**Mit fachlicher Prüfung.** Oft genügt die Umwandlung nicht — die Zahl muss
auch in einen Bereich passen:

```python
def get_positive(prompt):
    while True:
        try:
            n = int(input(prompt))
            if n > 0:
                return n
        except ValueError:
            pass
```

Zwei Hürden hintereinander: `int()` wirft bei `cat` einen `ValueError`, und
`-1` kommt sauber durch die Umwandlung und scheitert erst am `if`.

Was bei einer schlechten Eingabe passieren soll, muss man **nicht**
hinschreiben: wird `return` nicht erreicht, dreht die Schleife von selbst
noch eine Runde. Kein `else`, kein `continue`.

Der Gewinn ist, dass dieselbe Funktion an mehreren Stellen taugt — die
Beschriftung kommt als Parameter herein:

```python
level = get_positive("Level: ")
guess = get_positive("Guess: ")
```

> **Prüfen, wo der Wert hereinkommt** — nicht dort, wo er später Schaden
> anrichtet. Bei `game.py` stürzte ein `Level: -1` **nicht** am `int()` ab,
> sondern zwei Zeilen später bei `random.randint(1, -1)`:
> `ValueError: empty range in randrange(1, 0)`. Die Fehlermeldung zeigte
> auf eine Zeile, die nichts dafür konnte. Mit der Prüfung an der Tür kommt
> der schlechte Wert gar nicht erst ins Programm.

### Ein `except` fängt mehrere Fälle

Verschiedene Stellen können denselben Fehler werfen:

```python
artikel, menge = zeile.split(" ")   # ValueError, wenn nicht genau zwei Teile
int(menge)                          # ValueError, wenn keine Zahl
```

Beides ist `ValueError`, also genügt ein `except ValueError`. Man muss die
Fälle nicht auseinanderhalten, wenn die Reaktion dieselbe ist.

### Selbst einen Fehler werfen — raise

Bisher hast du Fehler nur **gefangen**. Man kann auch selbst einen auslösen:

```python
def generate_integer(level):
    if level == 1:
        return random.randint(0, 9)
    elif level == 2:
        return random.randint(10, 99)
    else:
        raise ValueError
```

**Wann das sinnvoll ist:** wenn eine Funktion ein Argument bekommt, mit dem
sie nichts anfangen kann. Ohne `raise` fällt sie unten heraus und gibt
stillschweigend `None` zurück — und der Fehler schlägt dann woanders zu:

```
TypeError: unsupported operand type(s) for +: 'NoneType' and 'NoneType'
```

Die Zeile, die abstürzt, kann gar nichts dafür. Mit `raise` meldet sich die
Funktion sofort und an der richtigen Stelle.

**Zwei Seiten derselben Sache:**

| | |
|---|---|
| `raise` | *ich* kann damit nichts anfangen — ich melde das |
| `try`/`except` | *jemand anders* hat gemeldet — ich fange es auf |

Dieselbe Regel wie bei `game.py`: **prüfen, wo der Wert hereinkommt**, nicht
dort, wo er später Schaden anrichtet.

---

**Der Vorteil gegenüber selbst geschriebenen Prüfungen:** `try` prüft mit
**genau den Operationen**, die danach ohnehin ausgeführt werden. Eine
nachgebaute `if`-Prüfung kann auseinanderlaufen, wenn man den eigentlichen
Code später ändert. Die `try`-Fassung kann das nicht.

---

## Bibliotheken benutzen (Woche 4)

Bis Woche 3 war jedes Programm vollständig selbst geschrieben. Ab hier
benutzt du fremden Code — das ist der Übergang vom Selbermachen zum
Zusammensetzen.

```python
import random

random.choice(["heads", "tails"])   # ein Element zufällig herausziehen
random.randint(1, 10)               # ganze Zahl von 1 bis 10, beide dabei
random.shuffle(cards)               # mischt die Liste AN IHREM PLATZ
```

`import random` holt die Bibliothek, der Punkt verbindet sie mit dem
Werkzeug darin. Nach diesem Muster funktioniert jede Bibliothek.

> **Stolperstein.** `random.shuffle(cards)` gibt **nichts** zurück — es
> verändert die Liste direkt. `cards = random.shuffle(cards)` macht aus
> `cards` ein `None`.

> **Stolperstein.** `for card in cards: print(cards)` gibt dreimal die
> **ganze Liste** aus. Gemeint war `print(card)`, das einzelne Element.
> Einzahl und Mehrzahl unterscheiden sich um einen Buchstaben und sind
> genau deshalb leicht zu verwechseln.

### Zwei Schreibweisen für import

| | danach schreibt man |
|---|---|
| `import random` | `random.choice(...)` |
| `from random import choice` | `choice(...)` |

Beides ist richtig. `import random` ist die bessere Gewohnheit: man sieht an
jeder Stelle, woher etwas kommt. Bei `choice(...)` allein weiß man das nach
drei Wochen nicht mehr.

> **Stolperstein.** Eine eigene Datei **nie** wie eine Bibliothek benennen.
> Heißt deine Datei `random.py`, importiert Python ab dann *deine* Datei
> statt der Bibliothek. Dieselbe Falle wie `input = input(...)`, nur eine
> Etage höher.

### Fremde Bibliotheken nachladen — pip

```powershell
pip install cowsay
```

`pip` holt sie aus dem Internet. Die mitgelieferten — `random`,
`statistics`, `sys`, `json` — brauchen das nicht, die sind schon da.

### statistics

```python
import statistics

statistics.mean([100, 90])     # 95.0
```

Mittelwerte kommen als Kommazahl zurück, auch wenn es glatt aufgeht.

### sys.argv — Argumente beim Programmstart

```
python name.py Yusuf
       ^^^^^^^ ^^^^^
       argv[0] argv[1]
```

`sys.argv` ist eine **Liste** mit dem, was im Terminal stand. Position 0 ist
immer die Datei selbst.

| Befehl | `sys.argv` |
|---|---|
| `python name.py` | `["name.py"]` |
| `python name.py Yusuf` | `["name.py", "Yusuf"]` |
| `python name.py a b` | `["name.py", "a", "b"]` |

Der Sinn: das Programm **fragt nicht mehr nach**, es bekommt alles beim
Start mitgeliefert. `git commit -m "..."` ist genau dasselbe Prinzip.

> **Stolperstein.** `python name.py` ohne Argument und dann `sys.argv[1]`
> gibt `IndexError: list index out of range`. Die Liste hat nur Position 0.

```python
if len(sys.argv) < 2:
    sys.exit("Too few arguments")
```

`sys.exit("...")` gibt die Meldung aus **und** beendet. Ein `print` allein
läuft weiter — bei einem größeren Programm dann mit fehlenden Daten.

### Wie viele Argumente erwarte ich?

`sys.argv` enthält **immer** den Dateinamen als Position 0. Die erwartete
Länge ist also **Anzahl der Argumente + 1**:

| das Programm will | `len(sys.argv)` muss sein |
|---|---|
| ein Argument — `python lines.py datei.py` | `2` |
| zwei Argumente — `python scourgify.py rein.csv raus.csv` | `3` |

> **Stolperstein.** Baut man ein Programm von einem auf zwei Argumente um,
> ändert sich die Zahl an **zwei** Stellen — in beiden Prüfungen. Eine zu
> vergessen fällt erst auf, wenn man genau diesen Fall testet.

Der Block, der in Problem Set 6 viermal fast gleich vorkommt:

```python
if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")
elif not sys.argv[1].endswith(".py"):
    sys.exit("Not a Python file")
```

**Die Reihenfolge ist Pflicht: erst die Anzahl, dann der Name.** Prüft man
die Endung zuerst, greift `sys.argv[1]` auf etwas zu, das es noch gar nicht
geben muss — `IndexError` statt der eigenen Meldung.

**Und ob eine Datei existiert, gehört nicht in diese Kette.** Das weiß man
erst beim Öffnen: `try` / `except FileNotFoundError`.

Bei `argv` ist das `if` üblicher als `try`, weil man die Länge einer Liste
ohne Risiko abfragen kann. `try/except IndexError` wäre auch richtig.

**Alle Argumente durchlaufen**, nicht nur das erste:

```python
for arg in sys.argv[1:]:
    print(arg)
```

`[1:]` ist ein Ausschnitt ab Position 1 — alles außer dem Dateinamen.

### Dienste im Netz fragen — requests und JSON

```python
import json
import requests

response = requests.get("https://itunes.apple.com/search?term=weezer")
daten = response.json()
```

`requests.get(adresse)` tut genau das, was dein Browser tut: Adresse hin,
Antwort zurück. Es wird **nichts heruntergeladen** und es gibt keine Datei —
die Antwort ist einfach Text.

Zwei Richtungen, und das ist der verwirrende Teil:

```
Antwort-Text  --.json()-->  Python  --json.dumps()-->  lesbarer Text
```

| | |
|---|---|
| `response.json()` | Text → Python-Dictionaries und -Listen |
| `json.dumps(x, indent=2)` | Python → eingerückter Text zum Anschauen |

`indent=2` ist nur die Anzahl Leerzeichen pro Ebene, reine Lesbarkeit.

Der Umweg über Python lohnt sich, weil man dort **einzelne Werte**
herausholen kann statt der ganzen Antwort:

```python
o = response.json()
for result in o["results"]:      # ["results"] ist eine LISTE
    print(result["trackName"])   # darin stecken Dictionaries
```

Erst mit `json.dumps(..., indent=2)` anschauen, **dann** den Weg zum
gewünschten Wert heraussuchen. Blind raten geht schief.

**Verschachtelt nachschlagen.** Manche Antworten sind Dictionaries in
Dictionaries. Dann hängt man die eckigen Klammern aneinander, eines pro
Ebene:

```json
{ "data": { "id": "bitcoin", "priceUsd": "38761.0833" } }
```

```python
daten = response.json()
preis = float(daten["data"]["priceUsd"])
```

Zwei getrennte Klammerpaare — **nicht** `["data", "priceUsd"]`. Das wäre
eine Liste mit zwei Wörtern, und danach sucht niemand.

> **Stolperstein.** Zahlen kommen aus JSON oft als **Text**:
> `"38761.0833"`, mit Anführungszeichen. Ohne `float()` drum herum rechnest
> du mit Text.

**Fehlertypen aus Bibliotheken.** `requests` bringt eigene mit:

```python
try:
    response = requests.get(adresse)
except requests.RequestException:
    sys.exit("Request failed")
```

`requests.` davor, weil der Typ nicht zu Python gehört. `ValueError` und
`IndexError` gibt es immer, `RequestException` nur mit der Bibliothek.

> **Stolperstein.** Das `except` muss zu dem passen, was an **dieser**
> Stelle schiefgehen kann. `float("cat")` wirft `ValueError`,
> `requests.get(...)` wirft `RequestException`. Zwei Stellen, zwei
> Fehlertypen, **zwei getrennte `try`-Blöcke**. Ein falsch gewähltes
> `except` fängt nicht nur das Falsche — es kann beim Prüfen selbst
> abstürzen (`NameError: name 'requests' is not defined`).

### Eigene Module

Jede `.py`-Datei ist ein Modul und kann importiert werden:

```python
# say.py
from sayings import hello

hello("Yusuf")
```

### if \_\_name\_\_ == "\_\_main\_\_"

`import` heißt **nicht** "schau rein" — Python führt die ganze Datei aus,
von oben nach unten. Steht unten `main()`, läuft das Programm also auch beim
Importieren mit.

Python legt in jeder Datei automatisch `__name__` an:

| gestartet mit | `__name__` in `sayings.py` |
|---|---|
| `python sayings.py` | `"__main__"` |
| `import sayings` | `"sayings"` |

Deshalb:

```python
if __name__ == "__main__":
    main()
```

Wörtlich: *nur starten, wenn **diese** Datei gestartet wurde — nicht, wenn
jemand sie importiert.* Keine Zauberei, nur ein `if` auf eine Variable, die
Python für dich füllt.

Die zwei Unterstriche auf jeder Seite sind Absicht: so heißt bei Python
alles, was die Sprache selbst verwaltet und was man nicht aus Versehen
überschreiben soll.

**Die Regel:** sobald eine Datei auch nur *vielleicht* importiert wird,
gehört die Startzeile in dieses `if`.

### Ein Ding erzeugen und behalten

Manche Bibliotheken geben dir kein einzelnes Werkzeug, sondern ein **Ding**,
das sich etwas merkt:

```python
from pyfiglet import Figlet

figlet = Figlet()                   # Klammern: hier entsteht das Ding
figlet.setFont(font="slant")        # es merkt sich die Schriftart
print(figlet.renderText("CS50"))    # und benutzt sie
```

```python
import inflect

p = inflect.engine()                # dasselbe Muster
p.join(["Liesl", "Friedrich"])      # -> "Liesl and Friedrich"
```

Der Punkt bedeutet hier etwas anderes als bisher:

| | heißt |
|---|---|
| `random.choice(...)` | **Bibliothek**.Werkzeug |
| `figlet.renderText(...)` | **mein Ding**.seine Fähigkeit |

> **Stolperstein.** `Figlet().renderText("CS50")` erzeugt das Ding und
> benutzt es im selben Atemzug — dazwischen gab es keine Gelegenheit, die
> Schriftart einzustellen. Und das nächste `Figlet()` wäre ein neues Ding,
> das nichts davon weiß. Passieren mit einem Ding **zwei** Dinge
> nacheinander, muss es in eine Variable.

Mehr dazu in Woche 8 (Objekte). Fürs Erste reicht: erzeugen, in eine
Variable legen, dann einstellen und benutzen.

---

## Unit Tests (Woche 5)

Bisher hast du so getestet: Programm starten, Werte eintippen, hinschauen.
Nach jeder Änderung von vorn. Ab jetzt schreibst du die Prüfungen als **Code**
auf — einmal hingeschrieben laufen sie in einer Sekunde, beliebig oft.

### assert

```python
assert square(2) == 4
```

*„Behaupte, dass das stimmt."* Stimmt es, passiert **nichts** und das
Programm läuft weiter. Stimmt es nicht, gibt es einen `AssertionError`.

Kein `print`, keine Ausgabe im guten Fall. **Schweigen heißt: alles in
Ordnung.**

### pytest

```powershell
pip install pytest
pytest test_calculator.py
```

`pytest` sucht in der Datei alle Funktionen, deren Name mit **`test_`**
anfängt, ruft sie auf und sammelt die Ergebnisse. In der Testdatei brauchst
du weder `main()` noch `if __name__ == "__main__"` — `pytest` ruft selbst
auf.

```python
import pytest
from calculator import square


def test_positive():
    assert square(2) == 4
    assert square(3) == 9


def test_negative():
    assert square(-2) == 4


def test_zero():
    assert square(0) == 0
```

**Viele kleine Testfunktionen statt einer großen.** Zwei Gründe:

1. `pytest` meldet pro Funktion. Fällt `test_negative` durch, weißt du
   sofort **wo** — bei einer einzigen Riesenfunktion nur, dass irgendetwas
   kaputt ist.
2. Nach dem ersten fehlgeschlagenen `assert` **bricht die Funktion ab**. Die
   Zeilen darunter laufen nicht mehr und werden gar nicht erst geprüft.

### Prüfen, dass etwas schiefgeht

Manchmal ist der **Fehler** das richtige Verhalten:

```python
def test_str():
    with pytest.raises(TypeError):
        square("cat")
```

Wörtlich: *„hier drin muss ein `TypeError` entstehen."* Kommt keiner, fällt
der Test durch — denn `square("cat")` soll nicht stillschweigend irgendetwas
zurückgeben.

Das Gegenstück zu `raise` aus Woche 4: dort **wirfst** du Fehler, hier
prüfst du, dass sie geworfen werden.

`with` ist neu und kommt in Woche 6 richtig dran. Fürs Erste genügt: es
umschließt einen Block, für den eine besondere Regel gilt.

### Was man testet

Nicht nur den Normalfall. Die Ränder sind es, wo Programme brechen:

| | Beispiel |
|---|---|
| der Normalfall | `square(2)` |
| negative Zahlen | `square(-2)` |
| die Null | `square(0)` |
| der falsche Typ | `square("cat")` |

**Warum das nicht pedantisch ist:** in der Vorlesung stand versehentlich
`n + n` statt `n * n`. Bei `square(2)` kommt dabei trotzdem `4` heraus — der
Fehler fiel erst bei `square(3)` auf. Ein Test, der nur das Naheliegende
prüft, beweist nichts.

### Standardwerte für Parameter

```python
def hello(to="world"):
    return f"hello, {to}"
```

```python
hello()           # "hello, world"  — Standardwert greift
hello("Yusuf")    # "hello, Yusuf"  — Argument gewinnt
```

Ein Parameter mit `=` dahinter ist **optional**. Von der anderen Seite
kennst du das längst: bei `emoji.emojize(text, language="alias")` und
`json.dumps(o, indent=2)` hast du Standardwerte überschrieben.

### Tests in einen eigenen Ordner

Liegen mehrere gleichnamige Testdateien in verschiedenen Ordnern, verwirrt
das `pytest` (`import file mismatch`). Die Lösung heißt **Package**: eine
**leere** Datei namens `__init__.py` im Testordner.

```
woche5/
    test/
        __init__.py        ← leer, muss aber da sein
        test_hello.py
```

```powershell
pytest test
```

Dann behandelt Python den Ordner als zusammengehörige Einheit und die Namen
kollidieren nicht mehr.

> **Stolperstein.** Ohne `if __name__ == "__main__"` in der **getesteten**
> Datei läuft beim Importieren das ganze Programm an und fragt mitten im
> Test nach Eingaben. Ab Woche 5 ist die Zeile Pflicht, nicht Kür.

> **Stolperstein.** `pytest` legt beim Laufen `.pytest_cache/` und
> `__pycache__/` an. Beides gehört in `.gitignore`.

### Code testbar bauen

Die wichtigste Erkenntnis aus Problem Set 5: **testbarer Code und gut
gebauter Code sind dasselbe.**

Ein Programm, das alles in `main()` erledigt und direkt `print`t, kann man
nicht prüfen — nur starten und hingucken:

```python
greeting = input("Greeting: ").strip().lower()
if greeting.startswith("hello"):
    print("$0")
```

Testbar wird es durch zwei Trennungen:

| | |
|---|---|
| **Logik in eine Funktion, die `return`t** | `value(greeting)` gibt `0` zurück |
| **Darstellung bleibt in `main()`** | `print(f"${value(greeting)}")` |

Das `$` gehört nicht in `value`. Eine Zahl kann man vergleichen und damit
rechnen; `"$0"` ist Text und nur zum Angucken gut. **Die Darstellung gehört
an den Rand des Programms, nicht in die Logik.**

> **Die Funktion muss für sich allein richtig sein.** Ein Test ruft sie
> **direkt** auf, nicht über `main()`. Bleibt `.lower()` oben bei `input()`
> stehen, bekommt `value("Hello")` ein großes H herein und antwortet falsch —
> obwohl das Programm beim normalen Starten stimmt. Alles, was die Funktion
> zum Richtigsein braucht, muss **in** ihr passieren.

### Den erwarteten Wert selbst bestimmen

Nicht das Programm laufen lassen und die Ausgabe in den Test schreiben. Dann
prüfst du nur, dass das Programm tut was es tut — Fehler inklusive.

Sondern aus der Aufgabenstellung ableiten, was **richtig wäre**, und das
behaupten.

> **Stolperstein.** `assert value("hello") == "0"` schlägt fehl, obwohl alles
> stimmt. `value` liefert die **Zahl** `0`, nicht den Text `"0"` — und
> `0 == "0"` ist `False`. pytest zeigt den Unterschied an den
> Anführungszeichen: `assert 0 == '0'`.

> **Der Testname ist die Fehlermeldung.** pytest meldet
> `FAILED test_bank.py::test_uppercase`. Ein Name wie `test_argument`, aus
> der vorigen Aufgabe mitgeschleppt, sagt dir im Fehlerfall nichts.

> **In jede Testfunktion gehört ein Beispiel vom Rand.** Beide ersten
> Fassungen dieser Woche — `shorten("Yusuf")` und `value("hi")` — prüften nur
> Kleinschreibung und gingen gegen eine absichtlich kaputte Fassung glatt
> durch. Erst `TWITTER` und `How are you` haben den Fehler gefunden.

### Wer wirft, und wer fängt?

Vor dem Umbau machte `fuel.py` beides an einer Stelle: rechnen **und** die
eigenen Fehler abfangen und nochmal fragen. Testbar wird es erst, wenn man
das trennt:

```
convert    wirft den Fehler      weiß nur, dass "cat/50" Unsinn ist
main       fängt ihn auf         entscheidet, was dann passiert
```

Der Grund: **`convert` kann nicht wissen, was der Aufrufer tun will.**
Nochmal fragen? Abbrechen? Protokollieren? Das ist Sache des Aufrufers. Die
Funktion meldet nur: *damit kann ich nichts anfangen.*

Und genau deshalb ist sie testbar. Ein Test will **nicht**, dass `convert`
nochmal fragt — er will sehen, dass sie sich beschwert:

```python
with pytest.raises(ValueError):
    convert("5/4")
```

Eine Funktion mit eingebauter Schleife und eingebautem `except` kann das
nicht liefern. Sie würde im Test ewig auf eine Eingabe warten.

**Faustregel:** die Berechnung wirft, der Ablauf fängt. `convert` bekommt
kein `try` und keine Schleife — die stehen in `main`.

> **Die Reihenfolge der Prüfungen entscheidet, welchen Fehler der Aufrufer
> sieht.** Steht `if x > y: raise ValueError` vor der Division, liefert
> `convert("1/0")` einen `ValueError` — denn `1 > 0` ist wahr, und zur
> Division kommt es nie. Verlangt war `ZeroDivisionError`. Also die
> Null-Prüfung zuerst.

> **Zwei Fehler muss man gar nicht selbst werfen.** `int("cat")` wirft von
> allein `ValueError`, `x / 0` von allein `ZeroDivisionError`. Ein eigenes
> `raise` braucht nur die Regel, die **niemand außer dir** kennt — hier
> `x > y`.

### Woran man merkt, dass ein Testsatz taugt

Nicht daran, dass alles grün ist. Sondern daran, was passiert, wenn man das
Programm absichtlich kaputtmacht:

**Jede eingebaute Macke darf genau einen Test rot machen** — nie null, nie
alle.

| kaputtgemacht | Ergebnis |
|---|---|
| `convert` gibt Text statt Zahl | 1 failed, 3 passed |
| `gauge` lässt das `%` weg | 1 failed, 3 passed |
| `x > y`-Prüfung entfernt | 1 failed, 3 passed |
| Null-Prüfung entfernt | 1 failed, 3 passed |

**Null rot** heißt: diese Regel wird von keinem Test bewacht.
**Alle rot** heißt: die Tests sind nicht getrennt und der Name verrät nicht,
wo es klemmt.

> **Die eigenen `raise` und `return False` sind die Checkliste.** Jede
> Ablehnung, die im Code steht, braucht einen Test. Dreimal an einem
> Wochenende war genau das die Lücke: bei twttr die Großschreibung, bei
> plates die Länge, bei fuel der zu große Zähler. Die Regel, an die man beim
> Testen nicht denkt, ist die, die man beim Programmieren selbst eingebaut
> hat.

### Bools nicht vergleichen

Gibt eine Funktion schon `True` oder `False` zurück, vergleicht man mit
nichts:

```python
assert is_valid("CS50")          # statt == True
assert not is_valid("CS05")      # statt == False
```

Dasselbe wie `if not solved` bei `professor.py`.

---

## Dateien lesen und schreiben (Woche 6)

Bis Woche 5 hat **jedes** Programm alles vergessen, sobald es zu Ende war.
Die Stückliste, der Punktestand bei `professor`, die Namen bei `adieu` —
weg beim Schließen des Fensters.

| | |
|---|---|
| Liste | lebt, solange das Programm läuft |
| Datei | **überlebt** das Programm |

### Öffnen, schreiben, schließen

```python
file = open("names.txt", "a")
file.write(f"{name}\n")
file.close()
```

Die drei Betriebsarten:

| | |
|---|---|
| `"r"` | read — lesen (gilt auch, wenn nichts dasteht) |
| `"w"` | write — **neu** schreiben, der alte Inhalt ist weg |
| `"a"` | append — hinten anhängen, der alte Inhalt bleibt |

*append* heißt dasselbe wie bei `liste.append(x)`: hinten dran. Einmal für
Listen im Speicher, einmal für Dateien auf der Platte.

> **Stolperstein.** `"w"` überschreibt. Wer bei jedem Programmstart einen
> Namen anhängen will und `"w"` nimmt, hat am Ende genau **einen** Namen in
> der Datei.

> **Stolperstein.** `write` setzt **keinen** Zeilenumbruch. Den muss man
> selbst mitschicken: `f"{name}\n"`. Sonst klebt alles in einer Zeile.

### with — die Datei schließt sich von selbst

```python
with open("names.txt") as file:
    for line in file:
        names.append(line.rstrip())
```

Kein `close()` mehr. Am Ende des eingerückten Blocks wird die Datei
zugemacht — **auch dann, wenn dazwischen ein Fehler fliegt.** Genau das ist
der Grund für `with`: ein vergessenes oder durch eine Ausnahme
übersprungenes `close()` lässt die Datei offen.

`with` kennst du schon von `with pytest.raises(TypeError):`. Dasselbe
Bauprinzip: ein Block, für den eine besondere Regel gilt, und am Ende wird
aufgeräumt.

### Eine Datei durchlaufen

```python
for line in file:
```

Eine Datei verhält sich wie eine Liste ihrer Zeilen — man läuft direkt
darüber, ohne sie vorher irgendwohin zu kopieren.

> **Stolperstein.** Jede Zeile bringt ihren Zeilenumbruch mit:
> `"Hermione\n"`. Ohne `.rstrip()` steht der mitten in der Ausgabe, und
> jeder Vergleich schlägt fehl — `"Hermione\n" == "Hermione"` ist `False`.

### Rückwärts sortieren

```python
for name in sorted(names, reverse=True):
```

`reverse=True` dreht die Reihenfolge um. Wieder ein benannter Parameter mit
Standardwert, wie `language="alias"` und `indent=2`.

### Sortieren nach einem Kriterium — `key=`

`sorted(names)` ist klar: Text, alphabetisch. Aber wonach soll Python eine
Liste aus **Dictionaries** sortieren? Nach dem Namen? Nach dem Haus? Es kann
es nicht wissen — also muss man es sagen.

`key=` nimmt eine **Funktion**. `sorted` ruft sie für jedes Element einmal
auf und sortiert nach dem, was zurückkommt:

```python
def get_name(student):
    return student["name"]

for student in sorted(students, key=get_name):
```

Ohne Klammern hinter `get_name`. Nicht das *Ergebnis* wird übergeben,
sondern die Funktion selbst — `sorted` ruft sie schon noch auf, einmal pro
Element.

> **Stolperstein.** `key=get_name()` ist falsch. Die Klammern heißen
> "jetzt ausführen", und ausgeführt wird sie hier nicht — sie wird
> *abgegeben*.

### `lambda` — eine Funktion ohne Namen

```python
for student in sorted(students, key=lambda student: student["name"]):
```

Dasselbe wie oben, in einer Zeile. Links von `:` der Parameter, rechts das,
was zurückkommt. Kein `def`, kein `return`, kein Name.

| | |
|---|---|
| `def get_name(student): return student["name"]` | eine Funktion mit Namen, drei Zeilen weiter oben |
| `lambda student: student["name"]` | dieselbe Funktion, direkt an der Stelle, wo sie gebraucht wird |

Wofür das gut ist: `get_name` wird genau **einmal** benutzt, und zwar genau
hier. Eine Funktion, die nur an einer Stelle gebraucht wird, braucht keinen
Namen — der Name wäre nur eine zweite Stelle, an der man nachschauen muss.

Immer `return`-Charakter: ein `lambda` gibt zurück, es druckt nicht. Es
passt also in `key=`, `max()`, `min()`, `sorted()` — überall da, wo etwas
anderes die Funktion aufruft und auf das Ergebnis wartet.

---

### CSV — eine Tabelle als Textdatei

CSV heißt *comma-separated values*: eine Zeile pro Datensatz, Kommas
zwischen den Spalten. Erste Zeile oft die **Kopfzeile** mit den
Spaltennamen.

```
name,home
Harry,"Number Four, Privet Drive"
Ron,The Burrow
```

| | |
|---|---|
| `.xlsx` / `.xlsm` | Excels eigenes Format. Zip-Archiv voller XML. Enthält Formeln, Formate, Farben, Makros. Nur Excel versteht es ganz |
| `.csv` | reiner Text, mit Notepad lesbar. **Keine** Formeln, keine Formate, kein zweites Tabellenblatt. Nur Werte |

Deshalb ist CSV das Format, in dem Programme Daten austauschen: jede
Sprache kann Text lesen. Excel öffnet es auch — aber was man in Excel an
Formeln und Formaten baut, ist beim Speichern als CSV weg.

### Warum es ein `csv`-Modul gibt

Die erste Fassung im Video kommt noch ohne aus:

```python
name, home = line.rstrip().split(",")
```

Das funktioniert, solange kein Wert selbst ein Komma enthält. Genau daran
ist es dann gescheitert — Harrys Adresse *ist* "Number Four, Privet Drive".
Ein Komma mitten im Wert.

Die Lösung in CSV: Werte mit Komma kommen in Anführungszeichen. Nur
versteht `split(",")` das nicht — der zählt stumpf Kommas. Das Modul
versteht es.

```python
import csv

with open("students.csv") as file:
    reader = csv.reader(file)
    for name, home in reader:
        ...
```

Wieder dasselbe Muster wie in Woche 3 (`if`-Ketten → `try`/`except`) und
Woche 4 (selbst schreiben → `import`): **erst die Wand, dann die Tür.**
Malan lässt die Fassung schreiben, die das Problem *hat*, damit man sieht,
wofür das Werkzeug gut ist.

> **Stolperstein.** `ValueError: too many values to unpack (expected 2, got 3)`
> bei `for name, home in reader:` zeigte auf die Python-Zeile — der Fehler
> steckte aber in der **CSV-Datei**: ein Komma im Wert, ohne
> Anführungszeichen. Lehre: wenn eine Datei gelesen wird, kann der Fehler in
> der Datei liegen, nicht im Code. Erst nachzählen, was wirklich ankommt
> (`print(row)` in der Schleife), dann suchen.

### `csv.reader` und `csv.DictReader`

| | Ergebnis pro Zeile | Zugriff über |
|---|---|---|
| `csv.reader(file)` | eine **Liste**: `["Harry", "Number Four, Privet Drive"]` | Position — `row[0]`, `row[1]` |
| `csv.DictReader(file)` | ein **Dictionary**: `{"name": "Harry", "home": "..."}` | Spaltenname — `row["name"]` |

`DictReader` nimmt die erste Zeile der Datei als Kopfzeile und baut daraus
die Schlüssel. Deshalb muss `name,home` oben in der Datei stehen.

```python
with open("students.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        students.append({"name": row["name"], "home": row["home"]})
```

Warum `DictReader` besser ist: `row["home"]` hält, auch wenn jemand eine
Spalte dazwischenschiebt. `row[1]` zeigt dann plötzlich auf etwas anderes —
und das Programm stürzt nicht ab, es rechnet **falsch**. Das ist der
schlimmere Fehler.

> **Stolperstein.** Kopfzeile in der Datei **und** `csv.reader` im Code
> heißt: die Kopfzeile kommt als Datensatz mit durch, die Ausgabe enthält
> `name is from home`. Entweder `DictReader` nehmen oder die Kopfzeile
> überspringen.

### Anführungszeichen im f-String

```python
print(f"{student['name']} is from {student['home']}")
```

Außen `"`, also innen `'`. Dasselbe Zeichen zweimal würde den String in der
Mitte beenden. Keine Regel über innen und außen — nur: **zwei
verschiedene.**

### Deutsche CSV-Dateien aus Excel

Zwei Dinge, die in der Arbeit garantiert kommen:

```python
reader = csv.reader(file, delimiter=";")
with open("daten.csv", encoding="cp1252") as file:
```

| | |
|---|---|
| `delimiter=";"` | deutsches Excel trennt mit **Semikolon**, weil das Komma hier das Dezimalzeichen ist |
| `encoding="cp1252"` | Windows-Excel schreibt kein UTF-8. Ohne das werden Umlaute zu Kauderwelsch oder es fliegt ein `UnicodeDecodeError` |

Erst `encoding="utf-8"` versuchen, bei Fehler `cp1252`.

---

### CSV als Tabelle anzeigen — `tabulate`

```powershell
pip install tabulate
```

```python
from tabulate import tabulate

print(tabulate(daten, headers="keys", tablefmt="grid"))
```

Bibliothek und Funktion heißen **gleich** — daher das doppelte Wort in der
Importzeile. (Anders als `emoji`/`emojize` und `pyfiglet`/`figlet`.)

| | |
|---|---|
| `daten` | eine Liste von Dictionaries, genau wie `DictReader` sie liefert |
| `headers="keys"` | Spaltenüberschriften aus den **Schlüsseln** nehmen |
| `tablefmt="grid"` | das Format mit den `+---+`-Rahmen |

`tabulate` **gibt den Text zurück**, es druckt nicht — also `print` drum.
Das ist die Stelle, an der `text = print(...)` schon zweimal passiert ist.

Der eigentliche Gewinn: das Programm kennt die Spaltennamen **nicht** und
darf sie nicht kennen. `headers="keys"` nimmt, was in der Kopfzeile der
Datei steht. Dasselbe Programm läuft damit für `regular.csv` und
`sicilian.csv` mit völlig verschiedenen Überschriften, ohne eine Änderung.

---

### CSV schreiben

Zu jedem Leser gehört ein Schreiber. Vier Namen, zwei Paare:

| | lesen | schreiben | arbeitet mit |
|---|---|---|---|
| über Position | `csv.reader` | `csv.writer` | Listen |
| über Spaltenname | `csv.DictReader` | `csv.DictWriter` | Dictionaries |

```python
with open("students.csv", "a") as file:
    writer = csv.writer(file)
    writer.writerow([name, home])
```

```python
with open("students.csv", "a") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "home"])
    writer.writerow({"name": name, "home": home})
```

`writerow` setzt die Kommas und die Anführungszeichen selbst — genau die
Arbeit, die man von Hand falsch machen würde (siehe Harrys Adresse oben).

`fieldnames` muss man beim Schreiben mitgeben: es gibt noch keine
Kopfzeile, aus der sich die Reihenfolge der Spalten ablesen ließe. Danach
sortiert `DictWriter` die Werte selbst an die richtige Stelle, egal in
welcher Reihenfolge sie im Dictionary stehen.

> **Stolperstein.** `"a"` nicht vergessen. Mit `"w"` ist die ganze Tabelle
> weg und es steht nur noch der neue Datensatz drin.

**Eine ganze Datei neu schreiben** — Kopfzeile plus alle Zeilen:

```python
with open(sys.argv[2], "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["first", "last", "house"])
    writer.writeheader()
    for student in students:
        writer.writerow(student)
```

| | |
|---|---|
| `"w"` | **neu** schreiben. Mit `"a"` hängt jeder Programmstart dieselben Daten nochmal hinten dran |
| `newline=""` | **unter Windows Pflicht.** Ohne das steht zwischen jeder Zeile eine Leerzeile in der fertigen Datei |
| `writeheader()` | schreibt die `fieldnames` als erste Zeile: `first,last,house` |

> **Stolperstein.** `"a"` **legt die Datei an**, wenn es sie nicht gibt. Ein
> `except FileNotFoundError` darum herum kann deshalb nie auslösen — statt
> eines Fehlers entsteht still eine leere Datei. Zum Lesen gar keinen Modus
> angeben; dann ist Lesen gemeint und ein falscher Pfad fliegt auch auf.

---

### Bilder — PIL

```python
from PIL import Image

image = Image.open("bild.png")
```

Heißt beim Installieren **`pillow`**, beim Importieren **`PIL`**. Groß
geschrieben:

```powershell
pip install pillow
```

Ein animiertes GIF aus mehreren Bildern:

```python
images[0].save(
    "costume.gif", save_all=True, append_images=images[1:], duration=200, loop=0
)
```

Das **erste** Bild speichert sich selbst und bekommt die anderen als Anhang
mit. Ungewohnt, aber so ist PIL gebaut: ein GIF ist ein Bild mit weiteren
Bildern dran.

| | |
|---|---|
| `save_all=True` | auch die angehängten speichern. Ohne das: ein Standbild |
| `append_images=images[1:]` | alle außer dem ersten — das speichert ja schon |
| `duration=200` | 200 Millisekunden pro Bild |
| `loop=0` | **0 heißt endlos**, nicht null Durchläufe. Festlegung des GIF-Formats |

> **Stolperstein.** `FileNotFoundError` beim Öffnen heißt: die **Datei**
> fehlt, nicht eine Codezeile. Die Beispieldateien in den Vorlesungen
> (Malans Kostüm-GIFs, die Textdatei bei `itunes.py`) stammen aus dem
> CS50-Downloadpaket und sind im Video nie zu sehen. Eigene Dateien tun es
> genauso.

> **Stolperstein.** `IndexError: list index out of range` bei
> `images[0]`, wenn das Programm ohne Argumente gestartet wird:
> `sys.argv[1:]` ist dann leer, die Schleife läuft nie, die Liste bleibt
> leer. Nicht der Code ist falsch — die Eingabe fehlt.

**Zwei Bilder übereinanderlegen:**

```python
from PIL import Image, ImageOps

shirt = Image.open("shirt.png")
photo = Image.open(sys.argv[1])

photo = ImageOps.fit(photo, shirt.size)
photo.paste(shirt, shirt)
photo.save(sys.argv[2])
```

| | |
|---|---|
| `Image, ImageOps` | zwei Dinge aus derselben Bibliothek, mit Komma. `ImageOps` ist die Werkzeugkiste fürs Zuschneiden |
| `bild.size` | die Maße als Paar `(Breite, Höhe)` |
| `ImageOps.fit(bild, maße)` | **verkleinert und beschneidet** auf exakt diese Maße. Zwei Bilder lassen sich nur übereinanderlegen, wenn sie gleich groß sind |
| `a.paste(b, b)` | `b` auf `a` kleben — **zweimal dasselbe mit Absicht** |

Das doppelte Argument bei `paste`: das erste ist, **was** geklebt wird, das
zweite ist die **Schablone**. Nur wo das obere Bild undurchsichtig ist, wird
geklebt; der transparente Rand bleibt frei. Ohne Schablone bekommt man einen
rechteckigen Klotz.

> **Stolperstein.** Die Schablone funktioniert nur mit **PNG**. JPG kann gar
> keine Transparenz — ein Logo als `.jpg` hat immer einen weißen Kasten drum.

---

### Dateinamen zerlegen — `os.path.splitext`

```python
import os

os.path.splitext("Bild.JPG")           →  ("Bild", ".JPG")
os.path.splitext("Bild.JPG")[1]        →  ".JPG"
os.path.splitext("Bild.JPG")[1].lower()→  ".jpg"
```

Trennt einen Dateinamen in Stamm und Endung. **Die Endung kommt mit Punkt.**

Für eine einzelne Endung reicht `name.endswith(".py")`. `splitext` braucht
man, wenn man die Endung **selbst** braucht — um sie mit einer anderen zu
vergleichen oder gegen eine Liste zu prüfen:

```python
if output_ext not in [".jpg", ".jpeg", ".png"]:
    sys.exit("Invalid output")
elif input_ext != output_ext:
    sys.exit("Input and output have different extensions")
```

> **Stolperstein.** Den **Punkt** in der Liste nicht vergessen. `"jpeg"` ohne
> Punkt steht nie drin, weil `splitext` immer `".jpeg"` liefert. Fällt nur
> auf, wenn man genau mit dieser Endung testet.

`.lower()` dahinter macht Groß- und Kleinschreibung egal — `.JPG` vom Handy
gilt dann wie `.jpg`.

---

## Reguläre Ausdrücke (Woche 7)

*(Lektion komplett. `re.split` und `re.findall` kommen erst im Problem Set vor.)*

Ein **regulärer Ausdruck** beschreibt eine **Form**, nicht einen Inhalt.
Statt zu prüfen, ob ein Text dieses oder jenes enthält, sagt man: *so muss
er aussehen.*

Die Wand davor — eine E-Mail-Adresse von Hand prüfen:

```python
username, domain = email.split("@")

if username and domain.endswith(".edu"):
    print("Valid")
```

Das ist schon die zweite Fassung; die erste war `if "@" in email`. Und
beide lassen Unsinn durch. Mit jeder weiteren Regel wächst die Kette.

Die Tür:

```python
import re

if re.search(r".+@.+\.edu", email):
    print("Valid")
```

Eine Zeile für dieselbe Regel. **Viertes Mal dasselbe Muster** — Woche 3
`if`-Ketten → `try`/`except`, Woche 4 selbst schreiben → `import`, Woche 6
`split(",")` → `csv`, Woche 7 Handarbeit am String → `re`.

### `re.search`

```python
re.search(muster, text)
```

Sucht das Muster **irgendwo** im Text. Gibt einen Treffer zurück — oder
`None`, wenn nichts passt. Beides lässt sich direkt in ein `if` stecken,
weil `None` als `False` gilt (siehe *Leer ist `False`*).

`re` ist **mitgeliefert**. Kein `pip install`, nur `import re`.

### Die Zeichen, die bisher vorkamen

| | |
|---|---|
| `.` | **irgendein** Zeichen, genau eins |
| `+` | das Vorherige **ein- oder mehrmals** |
| `\.` | ein **echter Punkt**. Der Backslash nimmt dem `.` seine Sonderbedeutung |

Damit liest sich `.+@.+\.edu` als: *irgendwas, dann ein `@`, dann irgendwas,
dann ein Punkt, dann `edu`.*

Der Backslash ist der Grund, warum `malan@harvard?edu` als **Invalid**
durchfällt: `\.` verlangt einen Punkt, kein beliebiges Zeichen. Ohne den
Backslash hätte das Fragezeichen gereicht.

### Rohstrings — `r"..."`

> **Stolperstein.**
> `SyntaxWarning: "\." is an invalid escape sequence.`
>
> In einem normalen String leitet der Backslash eine Sonderbedeutung ein:
> `\n` ist ein Zeilenumbruch, `\t` ein Tabulator. `\.` kennt Python nicht —
> es warnt, und in künftigen Versionen wird es ein Fehler.

```python
re.search(".+@.+\.edu", email)     # Warnung
re.search(r".+@.+\.edu", email)    # richtig
```

Das `r` vor dem Anführungszeichen schaltet die Sonderbedeutung **ab**. Der
Backslash wird dann unverändert durchgereicht — und zwar an die
Regex-Maschine, die ihn selbst auswertet. Genau das will man: zwei Stellen,
die denselben Backslash auslegen wollen, wären eine zu viel.

**Die Regel, die alles Nachdenken spart: jedes Muster bekommt ein `r`
davor.** Immer, auch wenn gar kein Backslash drinsteht. Es schadet nie, und
man vergisst es dann auch nie.

### Anker — `^` und `$`

`re.search` sucht **irgendwo** im Text. Das reicht zum Prüfen nicht:

```python
re.search(r".+@.+\.edu", "blabla malan@harvard.edu blabla")   # Treffer!
```

Die Adresse steckt ja drin. Nur ist die Eingabe trotzdem Unsinn. Mit Ankern
wird daraus *„so sieht die **ganze** Eingabe aus"*:

| | |
|---|---|
| `^` | **Anfang** der Zeichenkette |
| `$` | **Ende** der Zeichenkette |

```python
re.search(r"^.+@.+\.edu$", email)
```

Jetzt muss das Muster von vorn bis hinten passen, sonst kein Treffer.

### Zeichenklassen — `[ ]`

In eckigen Klammern steht, **welche** Zeichen an dieser Stelle erlaubt sind.
Die Klammer steht für **genau ein** Zeichen daraus.

| | |
|---|---|
| `[abc]` | a, b oder c |
| `[a-z]` | ein Kleinbuchstabe |
| `[a-zA-Z0-9_]` | Buchstabe, Ziffer oder Unterstrich |
| `[^@]` | **alles außer** `@` |

Die Treppe aus der Vorlesung, Fassung für Fassung enger:

```python
r"^.+@.+\.edu$"                            # irgendwas@irgendwas.edu
r"^[^@]+@[^@]+\.edu$"                      # kein zweites @ erlaubt
r"^[a-zA-Z0-9_]+@[a-zA-Z0-9_]+\.edu$"      # nur Buchstaben, Ziffern, _
r"^\w+@\w+\.edu$"                          # dasselbe, kürzer
```

Jede Zeile wirft eine Sorte Unsinn mehr raus. Bei `.+@.+` käme
`malan@@@harvard.edu` noch durch — bei `[^@]+@[^@]+` nicht mehr.

> **Stolperstein.** Das `^` hat **zwei** Bedeutungen, je nachdem wo es steht:
>
> | | |
> |---|---|
> | `^abc` | am Anfang des Musters: **Zeilenanfang** |
> | `[^abc]` | als **erstes Zeichen in der Klammer**: **nicht** diese Zeichen |
>
> `[^@]` heißt „alles außer @", nicht „Anfang oder @".

### Kurzschreibweisen

| | |
|---|---|
| `\w` | ein *word*-Zeichen: Buchstabe, Ziffer, Unterstrich. Dasselbe wie `[a-zA-Z0-9_]` |
| `\d` | eine Ziffer, `[0-9]` |
| `\s` | ein Leerzeichen, Tabulator oder Zeilenumbruch |
| `\W` `\D` `\S` | **groß** = das Gegenteil. `\D` ist „keine Ziffer" |

Die Großschreibung kehrt also um — eine zweite Art zu verneinen, neben
`[^...]`.

> **Stolperstein.** `\w` enthält **keinen Punkt und keinen Bindestrich.**
> `^\w+@\w+\.edu$` lehnt deshalb `john.doe@harvard.edu` ab, obwohl die
> Adresse gültig ist. Ein Muster ist immer nur so gut wie die Fälle, an die
> man gedacht hat.

### Flags — Schalter hinter dem Muster

```python
re.search(r"^\w+@\w+\.edu$", email, re.IGNORECASE)
```

Ein dritter Parameter, der die Spielregeln ändert:

| | |
|---|---|
| `re.IGNORECASE` | Groß- und Kleinschreibung egal. `MALAN@HARVARD.EDU` gilt dann |
| `re.MULTILINE` | `^` und `$` gelten pro **Zeile**, nicht nur für den ganzen Text |
| `re.DOTALL` | `.` trifft auch den Zeilenumbruch, den es sonst auslässt |

`re.IGNORECASE` ist der, den man fast immer braucht — Mailadressen, Namen,
Dateiendungen sind selten in einer festen Schreibweise.

**Der Unterschied zu `[a-zA-Z]`:** die Zeichenklasse schreibt beides in
jedes einzelne Muster, der Flag gilt für das ganze. Kürzer und man vergisst
keine Stelle.

### Wie oft? — Quantifizierer

Bisher kannte ich `+` (ein- oder mehrmals). Dazu kommen:

| | |
|---|---|
| `*` | **0** oder mehr Mal |
| `+` | **1** oder mehr Mal |
| `?` | **0 oder 1** Mal — also: *darf da sein, muss aber nicht* |
| `{m}` | genau `m` Mal |
| `{m,n}` | zwischen `m` und `n` Mal |

```python
re.search(r"colou?r", "color")      # trifft, das u ist optional
re.search(r"a{2}", "baaad").group() # "aa"
```

`*` und `+` sind **gierig**: sie nehmen so viel Text mit wie möglich. Ein `?`
dahinter (`.+?`) macht sie genügsam. Gebraucht habe ich das noch nicht, aber
die Problem-Set-Hinweise erwähnen es.

### Gruppen `( )` — zusammenfassen und herausholen

Runde Klammern machen aus einem Stück Muster **eine Einheit**. Zwei Nutzen:

**1. Die Einheit wiederholen oder optional machen.** Die E-Mail-Prüfung
akzeptiert so `harvard.edu` *und* `cs50.harvard.edu`:

```python
re.search(r"^\w+@(\w+\.)?\w+\.edu$", email, re.IGNORECASE)
#                ^^^^^^^^ Subdomain-Teil, darf fehlen
```

> **Grenze.** Das `?` erlaubt **eine** Subdomain. `a.b.harvard.edu` fällt
> durch. Wer beliebig viele will, nimmt `*` statt `?`.

**2. Den Treffer in Stücke zerlegen.** Alles, was in `( )` steht, merkt sich
Python und gibt es nachher heraus:

```python
if matches := re.search(r"^(.+), *(.+)$", name):
    name = matches.group(2) + " " + matches.group(1)
```

| | |
|---|---|
| `matches.group(1)` | der Text der **ersten** Klammer. Gezählt wird ab **1** |
| `matches.group(2)` | der Text der zweiten Klammer |
| `matches.group(0)` | der ganze Treffer |
| `matches.groups()` | alle Klammern als Tupel — `last, first = matches.groups()` |

Aus `"Malan, David"` wird so `"David Malan"`. Das ist der eigentliche Sprung
dieser Woche: **prüfen** war `re.search` als Ja/Nein. **Herausholen** ist
dasselbe `re.search` — nur dass man das Ergebnis behält.

> **Stolperstein.** `re.search` gibt bei keinem Treffer `None` zurück, und
> `None.group(1)` stürzt ab. Deshalb **immer** erst prüfen, ob es einen
> Treffer gab, und `.group()` nur im `if`-Zweig benutzen.

Das ` *` nach dem Komma im Muster (`, *`) heißt „Komma, dann beliebig viele
Leerzeichen, auch keins". So funktionieren `Malan, David`, `Malan,David` und
`Malan,   David`.

### Der Walross-Operator `:=`

Zuweisen und prüfen in einem Zug:

```python
# zwei Zeilen
matches = re.search(r"^(.+), *(.+)$", name)
if matches:
    ...

# eine Zeile
if matches := re.search(r"^(.+), *(.+)$", name):
    ...
```

`:=` weist zu **und** liefert den Wert für das `if`. Danach lebt `matches`
ganz normal weiter. Reine Abkürzung, nichts Neues.

### Gruppen ohne Merken: `(?:...)`

Manchmal braucht man eine Klammer nur zum **Zusammenfassen**, will sie aber
nicht als Nummer haben. Mit `(?:...)` zählt sie nicht mit:

```python
re.search(r"^https?://(?:www\.)?twitter\.com/(.+)$", url, re.IGNORECASE)
#                      ^^^^^^^^^ gruppiert, wird nicht gemerkt
#                                              ^^^^ das ist group(1)
```

Ohne das `?:` wäre `www.` die Gruppe 1 und der Benutzername die Gruppe 2.
Mit `(?:...)` bleibt der Benutzername `group(1)`.

### Oder: `|`

```python
re.search(r"^\w+@\w+\.(com|edu|gov|net|org)$", email)
```

`|` heißt „oder", und die Klammer sagt, **wo** das Oder endet. Ohne Klammer
würde es das ganze Muster zerschneiden.

### Ersetzen: `re.sub`

```python
re.sub(r"^(https?://)?(www\.)?twitter\.com/", "", url)
#       Muster                                 ersetzen durch   Text
```

Findet das Muster und ersetzt es. Hier durch den **leeren** String, also: weg
damit. Übrig bleibt der Benutzername. Das ist der Ausweg aus dem Problem von
`replace()` und `removeprefix()`, die nur **eine** feste Schreibweise
kennen: das Muster erlaubt `http` oder `https`, mit oder ohne `www.`.

### Ganzer Text oder nur ein Stück: `search`, `match`, `fullmatch`

| | |
|---|---|
| `re.search` | irgendwo im Text |
| `re.match` | am **Anfang** des Textes (wie ein eingebautes `^`) |
| `re.fullmatch` | der **ganze** Text (wie `^` am Anfang und `$` am Ende) |

```python
re.fullmatch(r"\w+@\w+\.edu", email)   # dasselbe wie ^\w+@\w+\.edu$ mit search
```

Praktisch, weil man die Anker nicht mehr vergessen kann. Der Unterschied
zeigt sich an `x malan@harvard.edu`: `search` ohne Anker findet die Adresse
mitten im Text und sagt „Valid", `fullmatch` nicht.

**Die Funktionen auf einen Blick:**

| | gibt zurück |
|---|---|
| `re.search(muster, text)` | Treffer-Objekt oder `None` |
| `re.match(muster, text)` | dasselbe, aber nur am Anfang |
| `re.fullmatch(muster, text)` | dasselbe, aber der ganze Text |
| `re.sub(muster, ersatz, text)` | der **neue** Text |
| `re.split(muster, text)` | Liste der Stücke zwischen den Treffern *(Problem Set)* |
| `re.findall(muster, text)` | Liste **aller** Treffer *(Problem Set)* |

### Wie ein Muster wächst

Immer dasselbe Vorgehen, auch in der Vorlesung: **mit der dümmsten Fassung
anfangen**, ein Gegenbeispiel finden, die Fassung verschärfen.

```
.+@.+                       alles mit einem @ in der Mitte
.+@.+\.edu                  und dann .edu
^.+@.+\.edu$                am Anfang und am Ende festgenagelt
^[^@]+@[^@]+\.edu$          kein zweites @
^\w+@\w+\.edu$              nur Wortzeichen
^\w+@\w+\.(com|edu|…)$      mehrere Endungen
… , re.IGNORECASE           Groß/klein egal
^\w+@(\w+\.)?\w+\.edu$      optionale Subdomain
```

Man startet nie beim fertigen Muster. Jede Zeile ist die Antwort auf einen
konkreten Eingabefehler.

### Form mit Regex, Werte mit Python

Ein Muster sieht **Zeichen**, keine Zahlen. „Ein bis drei Ziffern" kann es
gut, „höchstens 255" nur mit einem Riesenmuster. Deshalb teilen (aus NUMB3RS):

```python
if re.fullmatch(r"^([0-9]{1,3}\.){3}[0-9]{1,3}$", ip) is None:   # Form
    return False

for teil in ip.split("."):                                       # Werte
    if int(teil) > 255:
        return False
    if teil.startswith("0") and len(teil) > 1:
        return False
return True
```

Die Reihenfolge zählt: Erst wenn die Form stimmt, ist `int(teil)` sicher.
Bei `cat` ohne Formprüfung gäbe es einen `ValueError`.

`return True` steht **hinter** der Schleife. In der Schleife wäre schon nach
dem ersten Teil Schluss.

> **Stolperstein: führende Nullen verschwinden.** `int("001")` ist `1`. Wer
> die Nullen prüfen will, muss den **Text** anschauen, nicht die Zahl.

> **Stolperstein: gleicher Name in der Testdatei.** Steht in `test_x.py` unter
> dem `import` noch ein eigenes `def validate`, überschreibt es das importierte.
> pytest testet dann die falsche Funktion.

> **Stolperstein: Datei ohne `.py`.** `from numb3rs import validate` findet nur
> `numb3rs.py`. Heißt die Datei bloß `numb3rs`, kommt `ModuleNotFoundError`.

**Rot ist nicht gleich rot.** pytest stoppt in einer Testfunktion beim ersten
falschen `assert`. Steht dort nach einer Änderung eine **spätere** Zeile als
vorher, ist das Fortschritt.

**Den Fehler an verschiedene Stellen legen.** `256.255.255.255` **und**
`255.255.255.256`: Nur mit beiden fällt auf, wenn bloß die erste Zahl geprüft
wird.

---

## Stil

**Variablen nach dem Inhalt benennen, Funktionen nach der Tätigkeit.**
`betrag` ist ein Ding, `dollars_to_float` tut etwas. `replace_dollar` als
Variablenname verwirrt, weil er nach einer Funktion klingt.

**Zwischenvariablen nur, wenn sie etwas bringen.** Bei einem einzigen
Schritt sind sie Ballast:

```python
return float(d.replace("$", ""))          # so
amount = d.replace("$", "")               # nicht so
return float(amount)
```

Sie lohnen sich, sobald mehrere Schritte nacheinander kommen oder der Name
erklärt, *warum* etwas passiert.

**Toter Code raus.** Berechnet-aber-nie-benutzt, auskommentierte Reste,
Variablen die sofort überschrieben werden — alles weg, solange es frisch
ist. Später fragt man sich: war das Absicht?

**Kurz ist kein Wert an sich.** Alles in eine Zeile zu packen funktioniert,
macht aber das Fehlersuchen schwer: der Traceback sagt nur "Zeile 12",
welcher der vier Schritte schuld war, musst du raten.

**Kommentare erklären das Warum, nicht das Was.** `# addiere 1` ist
überflüssig, `# Reihenfolge wichtig: erst strippen, dann ersetzen` nicht.

**"Tu nichts" nicht hinschreiben.** Wenn in einem Fall nichts passieren
soll, lässt man den Zweig weg — ohne `else` macht Python von sich aus
nichts.

```python
ergebnis += ""        # hängt nichts an
else: None            # tut nichts
```

Beides sind Zeilen, die aussehen wie Code, aber keiner sind. Tauchen sie
auf, steht meistens die Bedingung verkehrt herum: mit `not in` statt `in`
verschwindet der leere Zweig von selbst.

---

## Terminal (PowerShell)

```
pwd                      wo bin ich gerade?
cd ordnername            in einen Ordner wechseln
cd ..                    eine Ebene hoch (Leerzeichen, zwei Punkte!)
mkdir name               Ordner anlegen
python datei.py          Programm ausführen
code datei.py            Datei in VS Code öffnen
Move-Item a\b .          b hierher verschieben (Punkt = aktueller Ordner)
Remove-Item a.py         Datei löschen
Remove-Item ordner -Recurse    Ordner mit Inhalt löschen
```

**Pfade sind relativ.** Ein Pfad ohne Laufwerksbuchstabe wird immer vom
aktuellen Ordner aus gelesen. Wenn du verloren bist, hilft der volle Pfad:

```
cd "$HOME\Documents\Lernprojekte\cs50p\woche2"
```

`$HOME` = eigener Benutzerordner. Anführungszeichen, wenn Leerzeichen im
Pfad stecken.

**Den ganzen Ärger vermeiden:** Rechtsklick im Explorer auf den Ordner →
**"Open in Integrated Terminal"**. Öffnet ein Terminal direkt dort.

**Nicht viele Terminals offen lassen.** Steht eines in einem Ordner, lässt
Windows den Ordner nicht verschieben oder löschen ("wird von einem anderen
Prozess verwendet"). Überzählige mit dem Mülleimer-Symbol schließen.

**Dateien herunterladen:**

```powershell
curl.exe -L -O https://beispiel.de/datei.png
Expand-Archive archiv.zip -DestinationPath .
```

| | |
|---|---|
| `curl.exe` | **mit `.exe`**. Blankes `curl` ist in PowerShell ein Deckname für etwas anderes mit ganz anderer Schreibweise |
| `-O` | unter dem Originalnamen speichern |
| `-L` | **Weiterleitungen folgen.** Ohne das lädt man die Weiterleitungsseite statt der Datei |

In Anleitungen aus der Unix-Welt steht meist `wget` — das gibt es unter
Windows nicht, `curl.exe -L -O` tut dasselbe.

> **Stolperstein.** Eine heruntergeladene Datei mit ein paar hundert Bytes
> ist fast immer eine Fehler- oder Weiterleitungsseite, nicht die Datei. Nach
> dem Download `dir` und auf die Spalte **Length** schauen. Ein PNG hat
> zigtausend Bytes. Sonst sucht man den Fehler später im Code, wo er nicht
> ist — `Expand-Archive` meldet dann nur, es finde kein Archiv-Ende.

**Tab-Taste vervollständigt Dateinamen.** `regu` + Tab wird zu
`regular.csv`. Passiert nichts, gibt es die Datei nicht — und das sieht man
*bevor* man Enter drückt. Die meisten „File does not exist"-Fehler sind
Tippfehler im Dateinamen.

**Pfeil nach oben** holt den letzten Befehl zurück.
**Esc** bringt dich raus, wenn du versehentlich in `fwd-i-search` gelandet
bist. **Strg + C** bricht ein laufendes Programm ab.

Neue Terminals starten immer im Hauptordner — auch nach einem Neustart
von VS Code ("History restored").

---

## Git

Nach jeder Lerneinheit:

```
git add -A                           alle Änderungen vormerken
git commit -m "kurze Beschreibung"   Stand festhalten
git push                             zu GitHub hochladen
```

```
git status                           was ist geändert, was nicht gesichert?
git pull                             Änderungen von GitHub holen
```

`-A` statt `.` benutzen — nur so werden gelöschte und verschobene Dateien
miterfasst. `-A` wirkt vom ganzen Repo aus, egal in welchem Unterordner
du stehst.

### Geheimnisse gehören nicht ins Repo

API-Schlüssel, Passwörter, Zugangsdaten: wer sie in eine Datei schreibt und
committet, veröffentlicht sie. Bei einem öffentlichen Repo sofort — und sie
bleiben in der **Historie** stehen, auch wenn man sie später herausnimmt.

Der Weg: eine eigene Datei dafür, und die in `.gitignore`.

```python
# secret.py          <- wird NICHT committet
API_KEY = "..."
```

```python
# bitcoin.py         <- wird committet
from secret import API_KEY
```

```powershell
Add-Content .gitignore "secret.py"
```

Technisch ist das dasselbe wie `sayings.py` und `say.py`: eine eigene Datei,
aus der man etwas importiert. Nur dass diese das Repo nie verlässt.

Danach mit `git status` kontrollieren — die Datei darf **nicht** in der
Liste auftauchen.

> **Achtung.** `.gitignore` wirkt nur auf Dateien, die git noch nicht kennt.
> Was schon einmal committet wurde, muss erst mit `git rm --cached` wieder
> herausgenommen werden — und steht trotzdem noch in der Historie.

> **Stolperstein.** `git commit .m "..."` — Punkt statt Bindestrich.
> Git meldet `pathspec did not match` und committet nichts.

Die Meldung `LF will be replaced by CRLF` ist ein Hinweis, kein Fehler.
Windows und Linux beenden Zeilen unterschiedlich, Git gleicht das ab.

Einmalig eingerichtet, steht hier nur zum Nachschlagen:

```
git config --global user.name "Yusuf Ogul"
git config --global user.email "..."
git init
git remote add origin https://github.com/yusufpesci-del/lernprojekte.git
```

---

## VS Code

**Deutsche Tastatur.** Auf englischen Tastaturen heißen dieselben Kürzel
anders (`Strg + Ö` ist dort `Ctrl + ~`, `Strg + #` ist `Ctrl + /`) — in
Anleitungen im Netz steht meist die englische Fassung.

### Suchen und springen

| Kürzel | Wirkung |
|---|---|
| **Strg + F** | **in dieser Datei suchen** |
| Enter / Umschalt + Enter | nächster / voriger Treffer |
| Esc | Suchleiste zu |
| Strg + H | suchen **und ersetzen** |
| Strg + Umschalt + F | in **allen** Dateien des Ordners suchen |
| Strg + G | zu einer Zeilennummer springen |
| Strg + Pos1 / Strg + Ende | Anfang / Ende der Datei |

### Kommentieren

| Kürzel | Wirkung |
|---|---|
| **Strg + #** | **markierte Zeilen aus- und wieder einkommentieren** |
| Umschalt + Alt + A | Block-Kommentar `"""…"""` drumherum |

Zeilen vorher markieren — mit der Maus ziehen oder `Umschalt + ↓`. Das
Kürzel ist ein Schalter: einmal setzt die `#`, nochmal nimmt sie weg. Ohne
Markierung gilt es für die Zeile, in der die Schreibmarke steht.

### Bearbeiten

| Kürzel | Wirkung |
|---|---|
| Strg + S | speichern |
| Strg + Z / Strg + Y | zurück / wieder vor |
| Alt + ↑ / ↓ | Zeile nach oben / unten verschieben |
| Umschalt + Alt + ↑ / ↓ | Zeile verdoppeln |
| Strg + Umschalt + K | Zeile löschen |
| Tab / Umschalt + Tab | markierte Zeilen ein- / ausrücken |
| Strg + D | **nächstes** gleiches Wort dazu markieren |
| Strg + Umschalt + L | **alle** gleichen Wörter markieren |
| Alt + Klick | zweite Schreibmarke setzen |
| F2 | einen Namen überall umbenennen |

`Strg + D` ist das praktischste davon: Wort anklicken, dann so oft `Strg + D`
wie es Stellen gibt, dann einmal tippen — alle ändern sich gleichzeitig.
Für ein Umbenennen in der ganzen Datei ist `F2` sicherer, weil es nur
echte Variablennamen trifft und nicht denselben Text in einem String.

### Dateien und Fenster

| Kürzel | Wirkung |
|---|---|
| Strg + P | Datei per Namen öffnen |
| Strg + Umschalt + P | Befehlspalette |
| Strg + N | neue Datei |
| Strg + W | Reiter schließen |
| Strg + Ö | Terminal auf / zu |
| Strg + Umschalt + Ö | zweites Terminal daneben |
| Strg + B | Seitenleiste auf / zu |
| Strg + Umschalt + E | in die Dateiliste springen |

In der Dateiliste links: **F2** benennt eine Datei um, **Entf** löscht sie.

### Befehlspalette — `Strg + Umschalt + P`

Für alles, was kein Kürzel hat. Tippen genügt, der Rest wird gefunden.

| Eintrag | Wofür |
|---|---|
| `Convert Indentation to Spaces` | wenn Tabs und Leerzeichen gemischt sind und `IndentationError` kommt |
| `Format Document` | Einrückung und Abstände aufräumen |
| `Python: Select Interpreter` | wenn das falsche Python läuft |

### Die Zeichen am Rand

**Punkt im Reiter** = nicht gespeichert → Strg+S
**M im Explorer** = geändert, aber nicht committet → `git commit`
**U im Explorer** = neu, Git kennt die Datei noch gar nicht
**A im Explorer** = vorgemerkt mit `git add`, noch nicht committet

Rot eingefärbte Dateien und Ordner heißen: darin steckt ein Fehler.
Die Zahl bei "Problems" unten sagt, wie viele.

Unten in der Leiste steht die erkannte Einrückung ("Spaces: 4").
Steht da etwas anderes als 4, wurde von Hand mit Leerzeichen eingerückt
statt mit Tab.

---

## Arbeitsweise, die sich bewährt hat

**Beim Video:** anhalten, abtippen, laufen lassen. Nur zuschauen fühlt
sich produktiv an, bringt aber nichts — man versteht alles und kann
danach nichts.

**Varianten stehen lassen.** Alte Fassungen auskommentieren statt löschen,
mit einer Trennlinie und einer Notiz, was sich geändert hat. So sieht man
später die Entwicklung, nicht nur das Ergebnis.

**Selbst testen, nicht nur das Beispiel aus der Aufgabe.** Auch die Fälle
am Rand: leere Eingabe, Großschreibung, Leerzeichen vorne, Zahlen außerhalb
des erwarteten Bereichs.

**Brauche ich das hier, oder habe ich es nur zuletzt benutzt?** Der häufigste
Fehler zu Beginn einer neuen Aufgabe ist mitgeschlepptes Werkzeug: `import
sys`, weil es im Video vorkam. `Output: ` davor, weil die vorige Aufgabe es
wollte. `.title()`, weil es bei taqueria nötig war. `{}`, weil die letzten
drei Programme gezählt haben. Jede Zeile muss sich aus **dieser** Aufgabe
begründen lassen.

**Erst laufen lassen, dann fragen.** Das Terminal antwortet schneller als
jeder Mensch und sagt dir dasselbe. Bei camel und coke war beides schon
richtig, bevor ich nachgefragt habe.

**Klein anfangen, dann auffüllen.** Bei nutrition erst drei Früchte ins
Dictionary und das Programm zum Laufen bringen — die restlichen siebzehn
danach. Wer zwanzig Zeilen tippt und dann startet, sucht den Fehler in
zwanzig Zeilen.

**Dateien in VS Code schließen, wenn Claude sie ändert.** Sonst hält der
Editor die alte Fassung im Speicher und überschreibt die neue beim
nächsten Strg+S. So sind schon zweimal Änderungen verschwunden.

**KI-Vervollständigung aus.** In den ersten Monaten lernt man mehr, wenn
man die Sätze und den Code selbst formuliert.

**Lerntagebuch führen.** Nach jedem Lerntag drei Zeilen in `log.md`:
was gemacht, was unklar, was als Nächstes. Kostet zwei Minuten und ist
bei Motivationstiefs unbezahlbar.

---

## Noch offen

- Problem Set 7: NUMB3RS fertig, als Nächstes `watch.py` (`re.split`, `re.findall` fehlen noch)

**Woche 5 ist angeschaut** — `assert`, `pytest`, Testfunktionen,
`pytest.raises`, Standardwerte, Packages.

**Problem Set 5 ist komplett** — twttr, bank, plates, fuel. Damit sind
**Woche 0 bis 5 durch und die Problem Sets 0 bis 5 gelöst**.

Zeile für Zeile erklärt stehen alle Programme in `erklaert.md`: die vier
Wiederholungsaufgaben, Problem Set 3, der Mitschrieb aus Woche 4 und
Problem Set 4.
