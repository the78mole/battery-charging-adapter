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
charger. The MCP9700 fits instead of the TMP35, see
[Sensor options](#sensor-options).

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
| `U8` A, `R9`, `R14`, `C16` | 100 k 0.1 %, 1 n | output stage, a buffer as long as `R10` to `R13` are empty |
| `R8`, `C18` | 100 R, 100 n | keep radio-frequency noise on the cable away from `U8` A. Do not use a smaller value for `C18`: with 1 n to 10 n the output stage may ring |
| `R10` to `R13` | not fitted | move the output up or down, see below |
| `U15`, `R15` to `R17`, `U8` D | TLV431AFTA, 2.2 k, 14.7 k, 10 k | reference of 0.5 V with its buffer, only needed with `R10` or `R12` |
| `R1` to `R6`, `C7` to `C12` | 10 k, 100 n | filter at each input, 160 Hz |
| `C1` to `C6`, `C13`, `C14`, `C15` | 100 n, 1 u at `C15` | supply of the sensors, op amps and connector |

The forward voltage of the diodes does not show at the output. The offset
voltages of the op amps remain: 4.5 mV each for the selector and the buffer, so
up to 0.9 degrees together.

For changes to the circuit:

- **No capacitor at `TMAX`.** It sits inside all feedback loops and can make them
  oscillate, above all while two sensors are equally warm. Filter at the inputs.
- Keep `TMAX` short, and take the feedback of the output stage before `R8`.
- With equal temperatures, two op amps share the current through `R7`. The
  output stays at the higher voltage, there is no switch that could chatter.

### Sensor options

The board has places for two types of sensors. Fit only one of them:

| Sensor | Voltage | `R10` | `R11` | `R12` | `R13` |
| --- | --- | --- | --- | --- | --- |
| `U1` to `U6`: TMP35 (default) | 10 mV per degree | empty | empty | empty | empty |
| `U9` to `U14`: MCP9700A (SC-70) | 500 mV + 10 mV per degree | empty | 100 k | 100 k | empty |

The MCP9700 gives 500 mV at 0 degrees Celsius. `R11` and `R12` subtract this
offset, so the charger again sees 10 mV per degree. Below 0 degrees Celsius the
output stays at 0 V.

The same stage can shift the reading, for example to correct a constant error:

- **Down:** fit `R11` and `R12`.
- **Up:** fit `R10` and `R13`.

Both resistors of a pair have the same value R (0.1 %). The shift is
50 degrees x 100 k / R, for example 5 degrees with 1 M. Never fit both pairs.

With `R10` to `R13` the offset voltage of `U8` A counts twice, and the reference
adds its own error. In the worst case this is about 2.5 degrees in addition to
the error of the sensor.

## Current path

The tracks from the cells to the jumper are 2 mm wide. Calculated for 35 um
copper, they have at most 70 mOhm, which is about 0.2 V at 3 A. The balance lines
have their own tracks, which start at the contacts of the cell holders. This drop
therefore does not reach the measurement of the single cells: the calculated
error is at most 12 mV at 3 A.

The balance lines are 1 mm wide and laid out for 2 A, the maximum balance current
of the iCharger X12. Power tracks change the layer through five vias, balance
lines through three.

Details with pictures, also for EMC: [18650](charge-board-18650/ANALYSIS.md),
[AA](charge-board-aa/ANALYSIS.md), [AAA](charge-board-aaa/ANALYSIS.md).

## Bottom shell

`<board>-shell.stl` is ready to print and needs no support material. It takes nine M3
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

## Contact cover

`<board>-guard.stl` fills the gap between the two rows of cell holders. It covers
the solder tabs, the contacts on the end faces and most of the contacts on top of
the holders, so that a small metal part cannot short them. The contacts at the
upper and lower edge of the board stay open.

The file is ready to print and needs no support material. PETG suits better than
PLA, because the cells get warm. The two screws in the middle of the board hold
the cover. They need to be M3 x 10 with a cylinder head instead of M3 x 6, and
their heads sit deep in the plastic. All sizes are in
[`shell/contact_guard.scad`](shell/contact_guard.scad).

## Version on the board

The front shows the version of the release (vX.Y.Z) and a date. Both come from the
title block of the board. `tools/export_hardware.py` puts the version of the
release there before the export. If you export from KiCad by hand, set the revision
yourself.
