# Current distribution and EMC of the AAA board

[Deutsche Fassung](ANALYSIS_de.md)

All values are calculated from the layout. Nothing has been measured yet.

## Result

- **3 A over `JP1`:** the tracks stand it. The longest way (5S) has 51.8 mΩ, that is 0.16 V and 0.47 W.
- **Cell voltages:** at 3 A the charger reads a cell at most 11 mV wrong because of the board (cell 1).
- **2 A balance current:** the tracks stand it. The drop on a line is up to 0.22 V (cell 7), plus the PTC fuse.
- **Radiation:** not critical. With 100 mVpp ripple at 2 MHz the calculated field stays 24 dB below the limit of CISPR 32 class B.

## Current distribution

Direct current, 35 µm copper, 20 °C, 0.1 mm grid. Cell holders, jumper, plugs and cables are not included. At 60 °C the values are about 16 % higher.

![Current density with the jumper at 5S and 3 A](analysis/current-5s.png)

![Current density with the jumper at 12S and 3 A](analysis/current-12s.png)

The power way goes from `J1` over the jumper, the cell links and `-BATT` back to `J1`. The balance line goes from the cell contact to `J2`, without the fuse.

| Jumper / cell | Power way | Drop at 3 A | Balance line | Drop at 2 A |
|---|---|---|---|---|
| 1S | 34.2 mΩ | 0.10 V | 33 mΩ | 0.07 V |
| 2S | 28.2 mΩ | 0.08 V | 57 mΩ | 0.11 V |
| 3S | 44.0 mΩ | 0.13 V | 45 mΩ | 0.09 V |
| 4S | 37.8 mΩ | 0.11 V | 68 mΩ | 0.14 V |
| 5S | 51.8 mΩ | 0.16 V | 59 mΩ | 0.12 V |
| 6S | 43.1 mΩ | 0.13 V | 72 mΩ | 0.14 V |
| 7S | 39.1 mΩ | 0.12 V | 110 mΩ | 0.22 V |
| 8S | 39.7 mΩ | 0.12 V | 73 mΩ | 0.15 V |
| 9S | 33.2 mΩ | 0.10 V | 105 mΩ | 0.21 V |
| 10S | 36.4 mΩ | 0.11 V | 62 mΩ | 0.12 V |
| 11S | 27.0 mΩ | 0.08 V | 77 mΩ | 0.15 V |
| 12S | 36.0 mΩ | 0.11 V | 46 mΩ | 0.09 V |

The balance connection of `-BATT` has 8.7 mΩ.

**Vias:** every power track changes the layer over five vias, none carries more than 0.75 A at 3 A. Every balance line has three, the first one carries up to 0.94 A at 2 A.

**Heating** (rule of thumb from IPC-2221): about 5 K for 2 mm at 3 A, 7 K for 1 mm at 2 A and 12 K for the 0.7 mm between fuse and `J2`.

### Balance current of 2 A

![Current density in the balance lines at 2 A](analysis/balance.png)

The [manual of the iCharger X12](https://www.mttec.de/download/Junsi/X12/X12_User_Manual_en.pdf) names 2 A as the maximum balance current. The drop falsifies the cell voltage if the charger measures while it balances.

The weak point are the PTC fuses. According to the [Littelfuse catalog](https://www.ttieurope.com/content/dam/tti-europe/manufacturers/littelfuse/doc/littelfuse-poly-fuse-resettable-pptc-product-catalog-design-guide.pdf) the 0805L260SL holds 2.6 A at 20 °C, 2.21 A at 40 °C and 1.85 A at 60 °C. It has 3 to 35 mΩ, up to 0.07 V at 2 A. If the board gets warmer than about 50 °C, a fuse can trip at 2 A. 0 ohm resistors avoid that, but then nothing limits a short circuit in the balance cable.

### Error of the cell voltages

Power and balance tracks are separate from the cell contacts on. What remains is the drop in the contact areas themselves: at 3 A up to 11.3 mV at cell 1 and up to 9.7 mV at the other cells. While charging the value reads too high, while discharging too low.

## EMC

The board has no switching regulator and no clock. The only source of interference is the ripple of the charger. Its switching frequency and ripple are not known, so these are assumptions:

- Switching frequency 1 to 2 MHz
- Ripple at the XT60 100 mVpp, square wave with 20 ns edges
- Power cable 30 cm

### Layout review

![Analog lines and GND areas](analysis/layout-review.png)

No net on the board is fast. The analog lines were therefore checked as receivers. All findings have low priority: calculated, less than 0.15 mV reaches the sensor lines, that is 0.015 °C.

| Place (mm) | Finding |
|---|---|
| `TMAX`, B.Cu, around (72 / 97) | Runs 19 mm along the `VCC` track on the other side, without GND |
| GND area at (76 / 107), B.Cu | 30 mm² hang on one via |
| `TOUT` at `J3` | 7 mm without GND on the other side |

In order: decoupling at all sensors and op amps, `C18` at the output, irregular stitching vias. The script also reports missing GND below `B1` to `B12` and a missing row of vias at the board edge. Neither matters here: their return current flows through the cells and `-BATT`, and GND does not reach the edge.

### Estimate

With the jumper at 12S the current loop spans 59 cm² and has 0.32 µH. The ripple drives 30 mApp through it at 1 MHz and 15 mApp at 2 MHz. Smallest distance to the limit of CISPR 32 class B in 10 m, each at 30 MHz:

| Antenna | 1 MHz | 2 MHz |
|---|---|---|
| Loop on the board (±10 dB) | 57 dB | 51 dB |
| Cables (±20 dB) | 32 dB | 26 dB |

### Field simulation

Calculated with openEMS 0.37.0 for 30 to 920 MHz, jumper at 12S. The model contains both copper layers with all power and balance tracks and areas, the twelve cells as metal bars, 30 cm of power, sensor and balance cable, the charger as a metal box and 1 m of supply cable behind it. The ripple source sits at the charger end of the power cable, with 0.1 Ω and 10 nH.

![Calculated radiation and limit](analysis/radiation.png)

| Switching frequency | Smallest distance to the limit | At | Smallest distance above 90 MHz | At |
|---|---|---|---|---|
| 1 MHz | 30 dB | 70 MHz | 33 dB | 90 MHz |
| 2 MHz | 24 dB | 70 MHz | 27 dB | 90 MHz |

![Surface current of the ripple at 30 and 100 MHz](analysis/hf-current.png)

At 30 MHz the current follows the loop: from `J1` over the jumper, `B12` and the cells back to `-BATT`. The GND area below the cells carries a small part along with it. At 100 MHz more of it runs through the power tracks and the cell contacts. The picture shows no spot that would need a change. The simulation ran on the state before the three additional screw holes. They do not change the current path.

**Checks:** the far-field calculation was tested with a loss-free wire of known radiation: 0.97 to 1.05 of the power fed in from 90 to 600 MHz. In the board model far field and power through the evaluation surface agree to 0.99 to 1.07. Below 90 MHz this check is too inaccurate, so the values there are only an estimate. The run was stopped after the energy had fallen by about 30 dB. Shortened by another 10 % for comparison, the current at the source changes by about 1 dB at most.

### What the numbers do not say

The distance to the limit is an estimate and does not prove that the setup passes a test. Not included:

- Interference that the charger itself puts on the cables as common mode, or that leaves through its housing. This is probably the largest part.
- Reflection from the ground, up to 6 dB more.
- Losses in cells and cables. The simulation has none, so its resonances are too sharp.
- The twelve balance wires. Only the minus wire is modelled, the lines end open at `J2`.

**To keep interference low:** keep the power cable short and twisted, and lead the sensor cable about 5 cm away from it. If something is disturbed, put a clip-on ferrite around all cables at the charger.

**To measure first:** ripple and switching frequency at the XT60 with an oscilloscope, while charging with 3 A. All values above scale with the ripple.
