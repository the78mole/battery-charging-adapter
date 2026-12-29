// Cover between the rows of cell holders for charge-board-18650 (Keystone 1048).
// The numbers come from the layout charge-board-18650.kicad_pcb.
use <../shell/contact_guard.scad>

contact_guard(
    x = [1.26, 121.94],
    gap = [84.84, 98.48],
    holder_h = 14.9,
    tabs = [11.65, 30.76, 52.05, 71.16, 92.44, 111.56],
    contact_w = 6.35,
    tab_l = 4.67,
    holes = [[21.2, 91.66], [102, 91.66]]
);
