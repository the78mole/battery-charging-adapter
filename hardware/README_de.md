# Hardware

> 🇬🇧 English version: [README.md](README.md)

Drei Platinen nehmen bis zu 12 Zellen in Reihe auf und verbinden sie mit einem
iCharger X12. Sie sind noch nicht aufgebaut und getestet.

| Platine | Halter | Grenze | Sicherung je Abgriff | Größe |
| --- | --- | --- | --- | --- |
| [`charge-board-18650`](charge-board-18650) | 12 x Keystone 1042 | 3,5 A | 5 A (0451005.MRL) | 179 x 184 mm |
| [`charge-board-aa`](charge-board-aa) | 6 x Keystone 1012 | 3,5 A | 5 A (0451005.MRL) | 142 x 155 mm |
| [`charge-board-aaa`](charge-board-aaa) | 6 x Keystone 1022 | 1,4 A | 2 A (0451002.MRL) | 122 x 151 mm |

## Eine Platine benutzen

1. Zellen ab Zelle 1 lückenlos einsetzen. Die übrigen Plätze bleiben leer. Die
   Polung wechselt, die Markierungen beachten.
2. **Zwei** Jumper nebeneinander an der Position mit der Zellenzahl stecken,
   zum Beispiel `8S`. Ein Jumper trägt 3 A, beide zusammen tragen die 1C.
3. Balancer-Stecker (`J2`) anschließen, danach den XT60-Stecker (`J1`).

- **Immer nur eine Jumper-Position.** Zwei Positionen schließen die Zellen
  dazwischen kurz. Für diesen Fall hat jeder Abgriff eine Sicherung. Sie
  begrenzt den Schaden und ersetzt keine Sorgfalt: Bei vielen starken Zellen
  kann der Strom höher sein, als die Sicherung laut Datenblatt trennen kann.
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
- Der XT60 auf der Platine ist die Buchse, wie an einem Akkupack.

## Unterschale

`<platine>-shell.stl` ist druckfertig und braucht keine Stützen. Sie nimmt sechs
M3-Einschmelzmuttern (5,7 mm lang, 4,6 mm Außendurchmesser) und Schrauben M3 x 6
auf. Die Schalen brauchen eine Druckfläche von 185 x 190 mm (18650),
148 x 161 mm (AA) und 128 x 157 mm (AAA).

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
