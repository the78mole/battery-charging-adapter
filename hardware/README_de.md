# Hardware

> 🇬🇧 English version: [README.md](README.md)

Es gibt noch keine Platine. Geplant sind Platinen für AAA-, AA- und
18650-Zellen, siehe [Anforderungen](../req/sdoc/01_user_requirements.sdoc).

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
Gerber-Dateien, Bohrdaten, Schaltplan und Bestückungsdaten in
`<platine>-<version>.zip`. Fehler in einer Prüfung lassen den Workflow
fehlschlagen, Warnungen stehen nur in den Berichten im Archiv. Projekte, die
anders heißen als ihr Verzeichnis, werden ignoriert.

Symbole und Footprints, die KiCad nicht mitbringt, müssen im Projekt liegen,
damit sich die Platine auf jedem Rechner öffnen lässt.
