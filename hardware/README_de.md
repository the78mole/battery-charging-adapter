# Hardware

> 🇬🇧 English version: [README.md](README.md)

Drei Platinen nehmen bis zu 12 Zellen in Reihe auf und verbinden sie mit einem
iCharger X12. Sie sind noch nicht aufgebaut und getestet.

| Platine | Halter | Größe |
| --- | --- | --- |
| [`charge-board-18650`](charge-board-18650) | 6 x Keystone 1048 | 167 x 184 mm |
| [`charge-board-aa`](charge-board-aa) | 6 x Keystone 1012 | 141 x 155 mm |
| [`charge-board-aaa`](charge-board-aaa) | 6 x Keystone 1022 | 121 x 154 mm |

Höchstens mit 1C laden und entladen, und nie mit mehr als **3 A**. Das ist die
Grenze des Jumpers.

## Eine Platine benutzen

1. Zellen ab Zelle 1 lückenlos einsetzen. Die übrigen Plätze bleiben leer. Die
   Polung wechselt, die Markierungen beachten.
2. **Einen** Jumper auf `JP1` an der Position mit der Zellenzahl stecken, zum
   Beispiel `8S`. Er muss quer über beide Reihen liegen.
3. Balancer-Stecker (`J2`) anschließen, danach den XT60-Stecker (`J1`).

- **Immer nur ein Jumper.** Ein zweiter Jumper oder einer längs auf der linken
  Reihe schließt Zellen kurz. Der Strompfad über `JP1` und `J1` hat keine
  Sicherung. Den Jumper nur bei leeren Haltern umstecken.
- **Sicherungen in den Balancer-Leitungen:** `F1` bis `F12` sind Plätze der
  Bauform 0805 für PTC-Sicherungen mit 2,6 A Haltestrom, zum Beispiel
  Littelfuse 0805L260SL. Verfälschen sie die Zellenspannungen, stattdessen
  0-Ohm-Widerstände bestücken. Die PTC-Sicherungen sind für 6 V ausgelegt: Sie
  decken einen Kurzschluss benachbarter Leitungen ab, nicht einen über mehrere
  Zellen.
- **NiMH und NiCd: Balancer-Stecker nicht anschließen.** Der iCharger balanciert
  sie nicht und meldet Fehler 29xx, wenn am Balancer-Anschluss Spannung
  anliegt. Er sieht dann nur die Spannung der ganzen Reihe, deshalb gleiche
  Zellen mit gleichem Ladestand verwenden. NiZn- und Lithium-Zellen in AA- oder
  AAA-Größe nutzen den Stecker.
- **Balancer-Kabel:** Pin 1 ist der Minuspol von Zelle 1, Pin 13 der Pluspol von
  Zelle 12, in der Reihenfolge der Beschriftung am Ladegerät (`-`, `1`, `2` und
  so weiter). Ein selbst gebautes Kabel vor dem ersten Einsatz mit dem Multimeter
  prüfen.
- **iCharger X6:** Positionen `1S` bis `6S`, mit einem Balancer-Kabel von Pin 1
  bis 7 an `J2` auf den 7-poligen Stecker.
- **Temperatur:** `J3` (`TEMP`) mit einem einfachen Servo-Verlängerungskabel
  (Futaba J) an den Temperaturanschluss anschließen. Das Ende mit den Stiften
  kommt auf die Buchsenleiste der Platine, das andere ins Ladegerät, dort passt
  die Nase nur in einer Richtung. Die Buchsenleiste auf der Platine hat keine
  Nase: Die Adern nach den Zeichen `-`, `+` und `S` ausrichten, Minus ist schwarz
  oder braun. Die Abschalttemperatur (`Cut-Temp`) wird am Ladegerät eingestellt.
- **`J3` einlöten:** Zuerst das Verlängerungskabel aufstecken und den Stecker
  flach auf die Platine legen, dann die Buchsenleiste in dieser Höhe verlöten.
  Sie sitzt etwas über der Platine, weil die Hülle des Steckers um sie
  herumgreift.
- Der XT60 auf der Platine ist die Buchse, wie an einem Akkupack. Er sitzt
  25 mm von der Kante entfernt, damit der Stecker des Kabels auf der Platine
  liegt.

## Temperatursensoren

Unter je zwei Zellen sitzt ein TMP35. Der iCharger hat nur einen Eingang, deshalb
gibt ein Maximum-Selektor die höchste der sechs Spannungen weiter: Das Ladegerät
sieht immer die wärmste Stelle, mit 10 mV pro Grad wie bei einem LM35. Die
Schaltung arbeitet mit 2,7 V bis 5,5 V, misst von 10 bis 125 °C und wird vom
Ladegerät versorgt. Statt des TMP35 passt auch der MCP9700, siehe
[Sensorvarianten](#sensorvarianten).

Die Sensoren messen durch die Platine. Der Wert folgt der Zelle also verzögert
und bleibt unter ihrer wirklichen Temperatur, die Abschaltgrenze deshalb
vorsichtig wählen. Jeder Sensor kann um 3 Grad abweichen (bei 25 °C).

`GND` ist auf der Platine nicht mit dem Minuspol der Zellen verbunden.

### Maximum-Selektor

| Bauteil | Wert | Aufgabe |
| --- | --- | --- |
| `U7`, `U8` B und C | MCP6004-I/SL | sechs Spannungsfolger, jeder mit seiner Diode in der Gegenkopplung |
| `D1` bis `D4` | BAV70 | je zwei Dioden, gemeinsame Kathode an `TMAX`; bei `D1` und `D2` ist nur eine genutzt |
| `R7` | 10 k | zieht `TMAX` nach unten |
| `U8` A, `R9`, `R14`, `C16` | 100 k 0,1 %, 1 n | Ausgangsstufe, ein Puffer, solange `R10` bis `R13` leer sind |
| `R8`, `C18` | 100 R, 100 n | halten HF-Störungen auf dem Kabel von `U8` A fern. Für `C18` keinen kleineren Wert nehmen: Mit 1 n bis 10 n kann die Ausgangsstufe schwingen |
| `R10` bis `R13` | nicht bestückt | verschieben den Ausgang nach oben oder unten, siehe unten |
| `U15`, `R15` bis `R17`, `U8` D | TLV431AFTA, 2,2 k, 14,7 k, 10 k | Referenz mit 0,5 V und ihr Puffer, nur mit `R10` oder `R12` nötig |
| `R1` bis `R6`, `C7` bis `C12` | 10 k, 100 n | Filter an jedem Eingang, 160 Hz |
| `C1` bis `C6`, `C13`, `C14`, `C15` | 100 n, `C15` 1 u | Versorgung der Sensoren, der OpAmps und des Steckers |

Die Flussspannung der Dioden erscheint nicht am Ausgang. Es bleiben die
Offsetspannungen der OpAmps: je 4,5 mV für Selektor und Puffer, zusammen also
bis zu 0,9 Grad.

Für Änderungen an der Schaltung:

- **Kein Kondensator an `TMAX`.** Er liegt in allen Gegenkopplungen und kann sie
  zum Schwingen bringen, vor allem bei zwei gleich warmen Sensoren. Gefiltert
  wird an den Eingängen.
- `TMAX` kurz halten und die Gegenkopplung der Ausgangsstufe vor `R8` abgreifen.
- Bei gleichen Temperaturen teilen sich zwei OpAmps den Strom durch `R7`. Der
  Ausgang bleibt auf der höheren Spannung, es gibt keinen Schalter, der flattern
  könnte.

### Sensorvarianten

Die Platine hat Plätze für zwei Sensortypen. Nur einen davon bestücken:

| Sensor | Spannung | `R10` | `R11` | `R12` | `R13` |
| --- | --- | --- | --- | --- | --- |
| `U1` bis `U6`: TMP35 (Standard) | 10 mV pro Grad | leer | leer | leer | leer |
| `U9` bis `U14`: MCP9700A (SC-70) | 500 mV + 10 mV pro Grad | leer | 100 k | 100 k | leer |

Der MCP9700 liefert 500 mV bei 0 °C. `R11` und `R12` ziehen diesen Versatz ab,
das Ladegerät sieht also wieder 10 mV pro Grad. Unter 0 °C bleibt der Ausgang
bei 0 V.

Dieselbe Stufe kann den Messwert verschieben, zum Beispiel um einen konstanten
Fehler auszugleichen:

- **Nach unten:** `R11` und `R12` bestücken.
- **Nach oben:** `R10` und `R13` bestücken.

Beide Widerstände eines Paars haben denselben Wert R (0,1 %). Die Verschiebung
beträgt 50 Grad x 100 k / R, zum Beispiel 5 Grad mit 1 M. Nie beide Paare
bestücken.

Mit `R10` bis `R13` zählt die Offsetspannung von `U8` A doppelt, und die Referenz
bringt ihren eigenen Fehler mit. Im ungünstigsten Fall sind das etwa 2,5 Grad
zusätzlich zum Fehler des Sensors.

## Strompfad

Die Leiterbahnen von den Zellen zum Jumper sind 2 mm breit. Für 35 µm Kupfer
gerechnet haben sie höchstens 70 mOhm, das sind etwa 0,2 V bei 3 A. Die
Balancer-Leitungen haben eigene Bahnen, die an den Kontakten der Zellhalter
beginnen. Dieser Spannungsabfall geht deshalb nicht in die Messung der einzelnen
Zellen ein: Der gerechnete Fehler beträgt höchstens 12 mV bei 3 A.

Die Balancer-Leitungen sind 1 mm breit und für 2 A ausgelegt, den größten
Balancerstrom des iCharger X12. Power-Leitungen wechseln die Lage über fünf
Dukos, Balancer-Leitungen über drei.

Einzelheiten mit Bildern, auch zur EMV: [18650](charge-board-18650/ANALYSIS_de.md),
[AA](charge-board-aa/ANALYSIS_de.md), [AAA](charge-board-aaa/ANALYSIS_de.md).

## Unterschale

`<platine>-shell.stl` ist druckfertig und braucht keine Stützen. Sie nimmt neun
M3-Einschmelzmuttern (5,7 mm lang, 4,6 mm Außendurchmesser) und Schrauben M3 x 6
auf. Die Schalen brauchen eine Druckfläche von 173 x 190 mm (18650),
147 x 161 mm (AA) und 127 x 160 mm (AAA).

Für Änderungen, zum Beispiel andere Muttern,
[`shell/bottom_shell.scad`](shell/bottom_shell.scad) anpassen und die Dateien
`<platine>-shell.scad` mit OpenSCAD neu exportieren. Für M4 müssen auch die
Löcher in der Platine größer werden.

## 3D-Modelle

Für die Batteriehalter und die XT60PW-F hat KiCad keine Modelle. Sie liegen in
[`3dmodels/`](3dmodels) und sind mit [`make_models.py`](3dmodels/make_models.py)
nach den Zeichnungen der Hersteller gebaut. Sie sind vereinfacht: Außenmaße,
Kontakte und Stifte entsprechen den Zeichnungen, der Rest ist geschätzt. Alle
anderen Modelle kommen aus der KiCad-Bibliothek (`kicad-packages3d`).

## Eine Platine hinzufügen

Jede Platine ist ein eigenes KiCad-Projekt. Verzeichnis, Projekt, Schaltplan und
Layout tragen denselben Namen:

```text
hardware/<platine>/<platine>.kicad_pro
hardware/<platine>/<platine>.kicad_sch
hardware/<platine>/<platine>.kicad_pcb
```

Der Workflow findet ein solches Projekt von selbst. Er führt die elektrische
Regelprüfung (ERC) und die Designregelprüfung (DRC) aus und packt
Gerber-Dateien, Bohrdaten, Schaltplan, Bestückungsdaten und STL-Dateien in
`<platine>-<version>.zip`. Fehler in einer Prüfung lassen den Workflow
fehlschlagen, Warnungen stehen nur in den Berichten im Archiv. Projekte, die
anders heißen als ihr Verzeichnis, werden ignoriert.

Symbole und Footprints, die KiCad nicht mitbringt, müssen im Projekt liegen,
damit sich die Platine auf jedem Rechner öffnen lässt.

## Kontaktabdeckung

`<platine>-guard.stl` füllt die Lücke zwischen den beiden Reihen der Zellhalter.
Das Teil deckt die Lötfahnen, die Kontakte an den Stirnseiten und den größten Teil
der Kontakte oben auf den Haltern ab, damit kein kleines Metallteil sie
kurzschließt. Die Kontakte am oberen und unteren Platinenrand bleiben offen.

Die Datei ist druckfertig und braucht keine Stützen. PETG passt besser als PLA,
weil die Zellen warm werden. Gehalten wird das Teil von den beiden Schrauben in der
Platinenmitte. Dort braucht es M3 x 10 mit Zylinderkopf statt M3 x 6, die Köpfe
sitzen tief im Kunststoff. Alle Maße stehen in
[`shell/contact_guard.scad`](shell/contact_guard.scad).

## Version auf der Platine

Auf der Vorderseite stehen die Version des Releases (vX.Y.Z) und ein Datum. Beides
kommt aus dem Titelblock der Platine. `tools/export_hardware.py` trägt dort vor dem
Export die Version des Releases ein. Wer von Hand aus KiCad exportiert, setzt die
Revision selbst.
