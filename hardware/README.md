# Hardware

> 🇩🇪 Deutsche Fassung: [README_de.md](README_de.md)

Three boards hold up to 12 cells in series and connect them to an iCharger X12.
They have not been built and tested yet.

| Board | Holders | Limit | Fuse per tap | Board size |
| --- | --- | --- | --- | --- |
| [`charge-board-18650`](charge-board-18650) | 12 x Keystone 1042 | 3.5 A | 5 A (0451005.MRL) | 179 x 184 mm |
| [`charge-board-aa`](charge-board-aa) | 6 x Keystone 1012 | 3.5 A | 5 A (0451005.MRL) | 142 x 155 mm |
| [`charge-board-aaa`](charge-board-aaa) | 6 x Keystone 1022 | 1.4 A | 2 A (0451002.MRL) | 122 x 151 mm |

## Using a board

1. Put in the cells from cell 1 upwards without gaps. Leave the other places
   empty. The polarity alternates, follow the marks.
2. Fit **two** jumpers side by side at the position with the number of cells,
   for example `8S`. One jumper carries 3 A, both together carry the 1C.
3. Connect the balance plug (`J2`), then the XT60 plug (`J1`).

- **Only one jumper position at a time.** Two positions short the cells between
  them. Every tap has a fuse for this case. It limits the damage and does not
  replace care: with many strong cells the current can exceed what the fuse is
  rated to interrupt.
- **NiMH and NiCd: leave the balance plug off.** The iCharger does not balance
  them and reports error 29xx when it finds voltage at the balance port. It
  then only sees the voltage of the whole row, so use cells of the same type
  and state of charge. NiZn and lithium cells in AA or AAA size use the plug.
- **Balance cable:** pin 1 is the minus of cell 1, pin 13 the plus of cell 12.
  Before the first use, compare the order with the marking on the charger and
  check it with a multimeter. The manual does not give the pinout.
- **iCharger X6:** positions `1S` to `6S`, with a balance cable from pins 1 to
  7 of `J2` to the 7-pin plug.
- The XT60 connector on the board is the female one, like on a battery pack.

## Bottom shell

`<board>-shell.stl` is ready to print, without supports. It takes six M3
heat-set inserts (5.7 mm long, 4.6 mm outer diameter) and M3 x 6 screws. The
shells need a print area of 185 x 190 mm (18650), 148 x 161 mm (AA) and
128 x 157 mm (AAA).

To change it, for example for other inserts, edit
[`shell/bottom_shell.scad`](shell/bottom_shell.scad) and export the
`<board>-shell.scad` files again with OpenSCAD. M4 also needs larger holes in
the board.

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
schematic, placement data and STL files into `<board>-<version>.zip`. Errors in a check fail
the workflow, warnings only appear in the reports inside the archive. Projects
with another name than their directory are ignored.

Symbols and footprints that KiCad does not bring along must be in the project,
so that the board opens on every computer.
