# Battery Charging Adapter

> 🇬🇧 English version: [README.md](README.md)

[![Build](https://github.com/the78mole/battery-charging-adapter/actions/workflows/build.yml/badge.svg?branch=main)](https://github.com/the78mole/battery-charging-adapter/actions/workflows/build.yml)
[![Release](https://img.shields.io/github/v/release/the78mole/battery-charging-adapter?label=release)](https://github.com/the78mole/battery-charging-adapter/releases/latest)
[![GitHub Pages](https://img.shields.io/github/deployments/the78mole/battery-charging-adapter/github-pages?label=pages)](https://the78mole.github.io/battery-charging-adapter/)
[![License: MIT](https://img.shields.io/github/license/the78mole/battery-charging-adapter)](LICENSE)
[![Renovate](https://img.shields.io/badge/renovate-enabled-brightgreen.svg)](https://renovatebot.com)

Einfache Platinen, um mehrere AAA-, AA- und 18650-Zellen mit einem RC-Ladegerät
zu laden und zu messen. Sie sind für den iCharger X12 gedacht und sollen auch am
X6 funktionieren. Geplant ist außerdem eine einfache Weboberfläche, die aktuelle
Werte und Diagramme des Ladegeräts zeigt und seine Bedienfunktionen über USB
anbietet.

**Stand:** Die ersten [Platinen](hardware/README_de.md) mit druckbarer
Unterschale sind entworfen, aber noch nicht aufgebaut und getestet. Software gibt
es noch nicht. Was geplant ist, beschreiben die
[Anforderungen](https://the78mole.github.io/battery-charging-adapter/requirements/).

## Aufbau

| Pfad | Inhalt |
| --- | --- |
| [`hardware`](hardware/README_de.md) | KiCad-Projekte, ein Verzeichnis je Platine |
| [`req`](req/README_de.md) | Anforderungen als StrictDoc-Dokumente |
| [`tools/export_hardware.py`](tools/export_hardware.py) | Prüft die Platinen und exportiert die Fertigungsdaten |
| [`tools/build_site.py`](tools/build_site.py) | Baut die Übersichtsseite für GitHub Pages |
| [`tests`](tests) | Python-Tests für die Werkzeuge |

Ein Dienst auf einem Raspberry Pi wird die Ladegeräte per USB abfragen, die Werte
speichern und die Weboberfläche ausliefern. Er bekommt hier ein eigenes
Verzeichnis. Der USB-Teil kommt aus
[the78mole/icharger](https://github.com/the78mole/icharger).

## Versionen und Releases

Jeder Push auf `main` ergibt eine neue Version. Der Workflow
[`Build`](.github/workflows/build.yml) berechnet sie mit
[`paulhatch/semantic-version`](https://github.com/PaulHatch/semantic-version)
aus den Commit-Nachrichten seit dem letzten Tag:

| Commit-Nachricht | Wirkung | Beispiel |
| --- | --- | --- |
| enthält `!:` oder `BREAKING CHANGE:` | erste Stelle | aus 1.4.2 wird 2.0.0 |
| enthält `feat:` oder `feat(scope):` | mittlere Stelle | aus 1.4.2 wird 1.5.0 |
| alles andere | letzte Stelle | aus 1.4.2 wird 1.4.3 |

Der Workflow setzt den Tag `v<version>`, legt ein Release an und veröffentlicht
GitHub Pages neu:

- **Release:** `<platine>-<version>.zip` mit den Fertigungsdaten jeder Platine
  und `Battery-Charging-Adapter-Requirements-v<version>.html` (Anforderungen in
  einer Datei).
- **GitHub Pages:** die
  [Übersichtsseite](https://the78mole.github.io/battery-charging-adapter/) mit
  Anforderungen, Testbericht und Testabdeckung.

Bei einem Pull Request baut der Workflow alles, veröffentlicht aber nichts. Die
Übersichtsseite hängt als Artefakt `site` am Lauf, die Fertigungsdaten als
`hardware`.

## Mitmachen

Fehlermeldungen, Wünsche und Pull Requests sind willkommen.
[CONTRIBUTING_de.md](CONTRIBUTING_de.md) beschreibt den Ablauf, die
Entwicklungsumgebung und die Checkliste für Pull Requests. Melde
Sicherheitslücken und gefährliche Fehler in einer Platine bitte wie in
[SECURITY_de.md](SECURITY_de.md) beschrieben.

## Lizenz

Battery Charging Adapter steht unter der [MIT-Lizenz](LICENSE).
