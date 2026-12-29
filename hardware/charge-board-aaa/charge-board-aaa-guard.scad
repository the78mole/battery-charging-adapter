// Cover between the rows of cell holders for charge-board-aaa (Keystone 1022).
// The numbers come from the layout charge-board-aaa.kicad_pcb.
use <../shell/contact_guard.scad>

contact_guard(
    x = [4.78, 74.11],
    gap = [63.75, 90.45],
    holder_h = 11.18,
    tabs = [10.49, 21.41, 33.99, 44.91, 57.5, 68.41],
    contact_w = 5.08,
    tab_l = 4.05,
    holes = [[15.95, 77.1], [62.95, 77.1]]
);
