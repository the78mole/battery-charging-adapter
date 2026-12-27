# Hardware

> 🇬🇧 English version: [README.md](README.md)

Drei Platinen nehmen bis zu 12 Zellen in Reihe auf und verbinden sie mit einem
iCharger X12. Sie sind noch nicht aufgebaut und getestet.

| Platine | Halter | Größe |
| --- | --- | --- |
| [`charge-board-18650`](charge-board-18650) | 12 x Keystone 1042 | 178 x 184 mm |
| [`charge-board-aa`](charge-board-aa) | 6 x Keystone 1012 | 141 x 155 mm |
| [`charge-board-aaa`](charge-board-aaa) | 6 x Keystone 1022 | 121 x 151 mm |

Höchstens mit 1C laden und entladen, und nie mit mehr als **3 A**. Das ist die
Grenze des Jumpers.

## Eine Platine benutzen

1. Zellen ab Zelle 1 lückenlos einsetzen. Die übrigen Plätze bleiben leer. Die
   Polung wechselt, die Markierungen beachten.
2. **Einen** Jumper auf `JP1` an der Position mit der Zellenzahl stecken, zum
   Beispiel `8S`. Er muss quer über beide Reihen liegen.
3. Balancer-Stecker (`J2`) anschließen, danach den XT60-Stecker (`J1`).

- **Immer nur ein Jumper.** Ein zweiter Jumper oder einer längs auf der linken
  Reihe schließt Zellen kurz. Die Platinen haben keine Sicherungen, weil diese
  die Messung verfälschen würden. Den Jumper nur bei leeren Haltern umstecken.
- **NiMH und NiCd: Balancer-Stecker nicht anschließen.** Der iCharger balanciert
  sie nicht und meldet Fehler 29xx, wenn am Balancer-Anschluss Spannung
  anliegt. Er sieht dann nur die Spannung der ganzen Reihe, deshalb gleiche
  Zellen mit gleichem Ladestand verwenden. NiZn- und Lithium-Zellen in AA- oder
  AAA-Größe nutzen den Stecker.
- **Balancer-Kabel:** Pin 1 ist der Minuspol von Zelle 1, Pin 13 der Pluspol von
  Zelle 12. Vor dem ersten Einsatz die Reihenfolge mit der Beschriftung am
  Ladegerät vergleichen und mit dem Multimeter prüfen. Die Anleitung nennt die
  Belegung nicht.
- **iCharger X6:** Positionen `1S` bis `6S`, mit einem Balancer-Kabel von Pin 1
  bis 7 an `J2` auf den 7-poligen Stecker.
- **Temperatur:** `J3` (`TEMP`) mit einem Servo-Verlängerungskabel an den
  Multifunktionsanschluss anschließen: Signal, Plus, Minus. Vor dem ersten
  Einsatz die Reihenfolge mit der Beschriftung am Ladegerät vergleichen. Die
  Abschalttemperatur (`Cut-Temp`) wird am Ladegerät eingestellt.
- Der XT60 auf der Platine ist die Buchse, wie an einem Akkupack.

## Temperatursensoren

Unter je zwei Zellen sitzt ein TMP35. Der iCharger hat nur einen Eingang, deshalb
geben sechs kleine OpAmps die höchste der sechs Spannungen weiter: Das Ladegerät
sieht immer die wärmste Stelle, mit 10 mV pro Grad wie bei einem LM35. Die
Schaltung arbeitet mit 2,7 V bis 5,5 V, misst von 10 bis 125 °C und wird vom
Ladegerät versorgt.

Die Sensoren messen durch die Platine. Der Wert folgt der Zelle also verzögert
und bleibt unter ihrer wirklichen Temperatur, die Abschaltgrenze deshalb
vorsichtig wählen. Jeder Sensor kann um 3 Grad abweichen (bei 25 °C).

`TGND` ist auf der Platine nicht mit dem Minuspol der Zellen verbunden.

## Unterschale

`<platine>-shell.stl` ist druckfertig und braucht keine Stützen. Sie nimmt sechs
M3-Einschmelzmuttern (5,7 mm lang, 4,6 mm Außendurchmesser) und Schrauben M3 x 6
auf. Die Schalen brauchen eine Druckfläche von 184 x 190 mm (18650),
147 x 161 mm (AA) und 127 x 157 mm (AAA).

Für Änderungen, zum Beispiel andere Muttern,
[`shell/bottom_shell.scad`](shell/bottom_shell.scad) anpassen und die Dateien
`<platine>-shell.scad` mit OpenSCAD neu exportieren. Für M4 müssen auch die
Löcher in der Platine größer werden.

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
