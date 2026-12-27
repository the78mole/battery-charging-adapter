# Hardware

> 🇩🇪 Deutsche Fassung: [README_de.md](README_de.md)

There is no board yet. Planned are boards for AAA, AA and 18650 cells, see the
[requirements](../req/sdoc/01_user_requirements.sdoc).

## Adding a board

Every board is a KiCad project of its own. The directory, the project, the
schematic and the layout carry the same name:

```text
hardware/<board>/<board>.kicad_pro
hardware/<board>/<board>.kicad_sch
hardware/<board>/<board>.kicad_pcb
```

The workflow finds such a project by itself. It runs the electrical rules check
(ERC) and the design rules check (DRC) and packs Gerber files, drill files,
schematic and placement data into `<board>-<version>.zip`. Errors in a check fail
the workflow, warnings only appear in the reports inside the archive. Projects
with another name than their directory are ignored.

Symbols and footprints that KiCad does not bring along must be in the project,
so that the board opens on every computer.
