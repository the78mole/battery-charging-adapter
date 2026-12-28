# Hardware

> 🇩🇪 Deutsche Fassung: [README_de.md](README_de.md)

Three boards hold up to 12 cells in series and connect them to an iCharger X12.
They have not been built and tested yet.

| Board | Holders | Board size |
| --- | --- | --- |
| [`charge-board-18650`](charge-board-18650) | 6 x Keystone 1048 | 167 x 184 mm |
| [`charge-board-aa`](charge-board-aa) | 6 x Keystone 1012 | 141 x 155 mm |
| [`charge-board-aaa`](charge-board-aaa) | 6 x Keystone 1022 | 121 x 154 mm |

Charge and discharge with 1C at most, and never with more than **3 A**. That is
the limit of the jumper.

## Using a board

1. Put in the cells from cell 1 upwards without gaps. Leave the other places
   empty. The polarity alternates, follow the marks.
2. Fit **one** jumper on `JP1` at the position with the number of cells, for
   example `8S`. It must lie across the two rows.
3. Connect the balance plug (`J2`), then the XT60 plug (`J1`).

- **Only one jumper at a time.** A second jumper, or one placed along the left
  row, shorts cells. The current path over `JP1` and `J1` has no fuse. Change the
  jumper only while the holders are empty.
- **Fuses in the balance lines:** `F1` to `F12` are places in size 0805 for PTC
  fuses with 2.6 A hold current, for example Littelfuse 0805L260SL. Fit 0 ohm
  resistors instead if the fuses distort the cell voltages. The PTC fuses are
  rated for 6 V: they cover a short between neighbouring lines, not one across
  several cells.
- **NiMH and NiCd: leave the balance plug off.** The iCharger does not balance
  them and reports error 29xx when it finds voltage at the balance port. It
  then only sees the voltage of the whole row, so use cells of the same type
  and state of charge. NiZn and lithium cells in AA or AAA size use the plug.
- **Balance cable:** pin 1 is the minus of cell 1, pin 13 the plus of cell 12, in
  the order of the marking on the charger (`-`, `1`, `2` and so on). Check a
  home-made cable with a multimeter before the first use.
- **iCharger X6:** positions `1S` to `6S`, with a balance cable from pins 1 to
  7 of `J2` to the 7-pin plug.
- **Temperature:** connect `J3` (`TEMP`) to the temperature port with a plain
  servo extension cable (Futaba J). The end with the pins goes onto the socket
  on the board, the other end into the charger, where the nose fits only one
  way. The socket on the board has no nose: align the wires with the marks `-`,
  `+` and `S`, minus is black or brown. Set the cut-off temperature (`Cut-Temp`)
  in the charger.
- **Soldering `J3`:** plug in the extension cable first and lay its plug flat on
  the board, then solder the socket at this height. It sits slightly above the
  board, because the shell of the plug reaches around it.
- The XT60 connector on the board is the female one, like on a battery pack. It
  sits 25 mm from the edge, so that the plug of the cable lies on the board.

## Temperature sensors

A TMP35 sits below every two cells. The iCharger has one input, so a
maximum selector passes on the highest of the six voltages: the charger always
sees the warmest place, 10 mV per degree as with an LM35. The circuit works from 2.7 V to
5.5 V, measures from 10 to 125 degrees Celsius and takes its supply from the
charger.

The sensors measure through the board. The reading therefore follows the cell
with a delay and stays below its real temperature, so choose a cautious cut-off.
Each sensor may be off by 3 degrees (at 25 degrees Celsius).

`GND` is not connected to the minus of the cells on the board.

### Maximum selector

| Part | Value | Task |
| --- | --- | --- |
| `U7`, `U8` B and C | MCP6004-I/SL | six followers, each with its diode inside the feedback loop |
| `D1` to `D4` | BAV70 | two diodes each, common cathode at `TMAX`; `D1` and `D2` use one of them |
| `R7` | 10 k | pulls `TMAX` down |
| `U8` A, `R8` | 100 R | output buffer, the resistor separates it from the cable |
| `U8` D | - | not used, follows the buffer |
| `R1` to `R6`, `C7` to `C12` | 10 k, 100 n | filter at each input, 160 Hz |
| `C1` to `C6`, `C13`, `C14`, `C15` | 100 n, 1 u at `C15` | supply of the sensors, op amps and connector |

The forward voltage of the diodes does not show at the output. The offset
voltages of the op amps remain: 4.5 mV each for the selector and the buffer, so
up to 0.9 degrees together.

For changes to the circuit:

- **No capacitor at `TMAX`.** It sits inside all feedback loops and can make them
  oscillate, above all while two sensors are equally warm. Filter at the inputs.
- Keep `TMAX` short, and take the feedback of the buffer before `R8`.
- With equal temperatures, two op amps share the current through `R7`. The
  output stays at the higher voltage, there is no switch that could chatter.

## Bottom shell

`<board>-shell.stl` is ready to print and needs no support material. It takes six M3
heat-set inserts (5.7 mm long, 4.6 mm outer diameter) and M3 x 6 screws. The
shells need a print area of 173 x 190 mm (18650), 147 x 161 mm (AA) and
127 x 160 mm (AAA).

To change it, for example for other inserts, edit
[`shell/bottom_shell.scad`](shell/bottom_shell.scad) and export the
`<board>-shell.scad` files again with OpenSCAD. M4 also needs larger holes in
the board.

## 3D models

KiCad does not have models of the battery holders and the XT60PW-F. They are in
[`3dmodels/`](3dmodels), built from the drawings of the manufacturers with
[`make_models.py`](3dmodels/make_models.py). They are simplified: outer
dimensions, contacts and pins match the drawings, the rest is estimated. All
other models come from the KiCad library (`kicad-packages3d`).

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
