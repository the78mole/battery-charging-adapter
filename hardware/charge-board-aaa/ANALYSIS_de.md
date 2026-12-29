# Stromverteilung und EMV der AAA-Platine

[English version](ANALYSIS.md)

Alle Werte sind aus dem Layout gerechnet, gemessen wurde noch nichts.

## Ergebnis

- **3 A über `JP1`:** Die Leiterbahnen halten das aus. Der ungünstigste Weg (5S) hat 51,8 mΩ, das sind 0,16 V und 0,47 W.
- **Zellenspannungen:** Bei 3 A liest das Ladegerät eine Zelle wegen der Platine höchstens 11 mV falsch (Zelle 1).
- **2 A Balancerstrom:** Die Leiterbahnen halten das aus. Auf einer Leitung fallen bis 0,22 V ab (Zelle 7), dazu kommt die Polyfuse.
- **Abstrahlung:** unkritisch. Bei 100 mVpp Restwelligkeit und 2 MHz bleibt das gerechnete Feld 24 dB unter dem Grenzwert von CISPR 32 Klasse B.

## Stromverteilung

Gleichstrom, 35 µm Kupfer, 20 °C, Raster 0,1 mm. Zellhalter, Jumper, Stecker und Kabel sind nicht enthalten. Bei 60 °C liegen die Werte um etwa 16 % höher.

![Stromdichte mit Jumper auf 5S und 3 A](analysis/current-5s_de.png)

![Stromdichte mit Jumper auf 12S und 3 A](analysis/current-12s_de.png)

Der Strompfad geht von `J1` über Jumper, Zellenverbindungen und `-BATT` zurück zu `J1`. Die Balancer-Leitung geht vom Zellenkontakt bis `J2`, ohne Polyfuse.

| Jumper / Zelle | Strompfad | Abfall bei 3 A | Balancer-Leitung | Abfall bei 2 A |
|---|---|---|---|---|
| 1S | 34,2 mΩ | 0,10 V | 33 mΩ | 0,07 V |
| 2S | 28,2 mΩ | 0,08 V | 57 mΩ | 0,11 V |
| 3S | 44,0 mΩ | 0,13 V | 45 mΩ | 0,09 V |
| 4S | 37,8 mΩ | 0,11 V | 68 mΩ | 0,14 V |
| 5S | 51,8 mΩ | 0,16 V | 59 mΩ | 0,12 V |
| 6S | 43,1 mΩ | 0,13 V | 72 mΩ | 0,14 V |
| 7S | 39,1 mΩ | 0,12 V | 110 mΩ | 0,22 V |
| 8S | 39,7 mΩ | 0,12 V | 73 mΩ | 0,15 V |
| 9S | 33,2 mΩ | 0,10 V | 105 mΩ | 0,21 V |
| 10S | 36,4 mΩ | 0,11 V | 62 mΩ | 0,12 V |
| 11S | 27,0 mΩ | 0,08 V | 77 mΩ | 0,15 V |
| 12S | 36,0 mΩ | 0,11 V | 46 mΩ | 0,09 V |

Die Balancer-Verbindung von `-BATT` hat 8,7 mΩ.

**Dukos:** Jede Power-Leitung wechselt die Lage über fünf Dukos, keines trägt bei 3 A mehr als 0,75 A. Jede Balancer-Leitung hat drei, das erste trägt bei 2 A bis zu 0,94 A.

**Erwärmung** (Faustformel aus IPC-2221): etwa 5 K bei 2 mm und 3 A, 7 K bei 1 mm und 2 A, 12 K bei den 0,7 mm zwischen Polyfuse und `J2`.

### Balancerstrom von 2 A

![Stromdichte in den Balancer-Leitungen bei 2 A](analysis/balance_de.png)

Die [Anleitung des iCharger X12](https://www.mttec.de/download/Junsi/X12/X12_User_Manual_en.pdf) nennt 2 A als größten Balancerstrom. Der Spannungsabfall verfälscht die Zellenspannung, wenn das Ladegerät während des Balancens misst.

Die Schwachstelle sind die Polyfuses. Laut [Littelfuse-Katalog](https://www.ttieurope.com/content/dam/tti-europe/manufacturers/littelfuse/doc/littelfuse-poly-fuse-resettable-pptc-product-catalog-design-guide.pdf) hält die 0805L260SL 2,6 A bei 20 °C, 2,21 A bei 40 °C und 1,85 A bei 60 °C. Sie hat 3 bis 35 mΩ, bei 2 A also bis 0,07 V. Wird die Platine wärmer als etwa 50 °C, kann eine Polyfuse bei 2 A auslösen. Mit 0-Ohm-Widerständen passiert das nicht, dann begrenzt aber nichts mehr einen Kurzschluss im Balancer-Kabel.

### Fehler der Zellenspannungen

Power- und Balancer-Leitungen sind ab den Zellenkontakten getrennt. Es bleibt der Abfall in den Kontaktflächen selbst: bei 3 A bis 11,3 mV an Zelle 1 und bis 9,7 mV an den übrigen Zellen. Beim Laden ist der Wert zu hoch, beim Entladen zu niedrig.

## EMV

Auf der Platine gibt es keinen Schaltregler und keinen Takt. Einzige Störquelle ist die Restwelligkeit des Ladegeräts. Dessen Schaltfrequenz und Welligkeit sind nicht bekannt, deshalb sind das Annahmen:

- Schaltfrequenz 1 bis 2 MHz
- Restwelligkeit am XT60 100 mVpp, Rechteck mit Flanken von 20 ns
- Leistungskabel 30 cm

### Layout-Prüfung

![Analoge Leitungen und GND-Flächen](analysis/layout-review_de.png)

Kein Netz auf der Platine ist schnell. Geprüft wurden deshalb die analogen Leitungen als Empfänger. Alle Befunde haben niedrige Priorität: Rechnerisch koppeln weniger als 0,15 mV in die Sensorleitungen ein, das sind 0,015 °C.

| Ort (mm) | Befund |
|---|---|
| `TMAX`, B.Cu, um (72 / 97) | Läuft 19 mm ohne GND auf der Gegenseite, dort liegt die `VCC`-Leitung |
| GND-Fläche bei (76 / 107), B.Cu | 30 mm² hängen an nur einem Duko |
| `TOUT` an `J3` | 7 mm ohne GND auf der Gegenseite |

In Ordnung sind die Abblockung an allen Sensoren und OpAmps, `C18` am Ausgang und die unregelmäßig verteilten Dukos. Das Skript meldet außerdem fehlendes GND unter `B1` bis `B12` und einen fehlenden Duko-Zaun am Rand. Beides ist hier ohne Bedeutung: Der Rückstrom fließt über die Zellen und `-BATT`, und GND reicht nicht bis zum Rand.

### Überschlag

Mit Jumper auf 12S umfasst die Stromschleife 59 cm² und hat 0,32 µH. Die Welligkeit treibt bei 1 MHz 30 mApp hindurch, bei 2 MHz 15 mApp. Kleinster Abstand zum Grenzwert von CISPR 32 Klasse B in 10 m, jeweils bei 30 MHz:

| Antenne | 1 MHz | 2 MHz |
|---|---|---|
| Schleife auf der Platine (±10 dB) | 57 dB | 51 dB |
| Kabel (±20 dB) | 32 dB | 26 dB |

### Feldsimulation

Gerechnet mit openEMS 0.37.0 für 30 bis 920 MHz, Jumper auf 12S. Das Modell enthält beide Kupferlagen mit allen Power- und Balancer-Leitungen und Flächen, die zwölf Zellen als Metallstäbe, je 30 cm Leistungs-, Sensor- und Balancer-Kabel, das Ladegerät als Metallkasten und dahinter 1 m Versorgungskabel. Die Welligkeit wird am Ladegerät in das Leistungskabel eingespeist, mit 0,1 Ω und 10 nH.

![Gerechnete Abstrahlung und Grenzwert](analysis/radiation_de.png)

| Schaltfrequenz | Kleinster Abstand zum Grenzwert | Bei | Kleinster Abstand ab 90 MHz | Bei |
|---|---|---|---|---|
| 1 MHz | 30 dB | 70 MHz | 33 dB | 90 MHz |
| 2 MHz | 24 dB | 70 MHz | 27 dB | 90 MHz |

![Flächenstrom der Welligkeit bei 30 und 100 MHz](analysis/hf-current_de.png)

Bei 30 MHz folgt der Strom der Schleife: von `J1` über den Jumper, `B12` und die Zellen zurück zu `-BATT`. Die GND-Fläche unter den Zellen nimmt einen kleinen Teil davon mit. Bei 100 MHz fließt mehr davon über die Power-Leitungen und die Zellenkontakte. Eine Stelle, die geändert werden müsste, zeigt das Bild nicht. Gerechnet wurde der Stand vor den drei zusätzlichen Bohrungen, sie ändern den Stromweg nicht.

**Kontrollen:** Die Fernfeldrechnung wurde an einem verlustfreien Draht mit bekannter Abstrahlung geprüft: 0,97 bis 1,05 der eingespeisten Leistung von 90 bis 600 MHz. Im Platinenmodell stimmen Fernfeld und Leistung durch die Auswertefläche auf 0,99 bis 1,07 überein. Unter 90 MHz ist diese Kontrolle zu ungenau, die Werte dort sind deshalb nur eine Schätzung. Der Lauf endete, als die Energie um etwa 30 dB gefallen war. Zum Vergleich um weitere 10 % gekürzt, ändert sich der Strom an der Quelle um höchstens etwa 1 dB.

### Was die Zahlen nicht sagen

Der Abstand zum Grenzwert ist eine Schätzung und belegt nicht, dass der Aufbau eine Prüfung besteht. Nicht enthalten sind:

- Störungen, die das Ladegerät selbst als Gleichtakt auf die Kabel gibt oder über sein Gehäuse abstrahlt. Das ist vermutlich der größte Anteil.
- Reflexion am Boden, bis zu 6 dB mehr.
- Verluste in Zellen und Kabeln. Die Simulation rechnet ohne, ihre Resonanzen sind deshalb zu spitz.
- Die zwölf Balancer-Adern. Nur die Minus-Ader ist im Modell, die Leitungen enden offen an `J2`.

**Gegen Störungen hilft:** das Leistungskabel kurz halten und verdrillen, das Sensorkabel mit etwa 5 cm Abstand führen. Stört trotzdem etwas, einen Klappferrit gemeinsam um alle Kabel am Ladegerät legen.

**Zuerst messen:** Welligkeit und Schaltfrequenz am XT60 mit dem Oszilloskop, beim Laden mit 3 A. Alle EMV-Werte oben wachsen im selben Verhältnis wie die Welligkeit.
