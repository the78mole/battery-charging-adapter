// Cover between the rows of cell holders for charge-board-aa (Keystone 1012).
// The numbers come from the layout charge-board-aa.kicad_pcb.
use <../shell/contact_guard.scad>

contact_guard(
    x = [3.47, 95.53],
    gap = [68.35, 86.65],
    holder_h = 14.86,
    tabs = [11.29, 25.71, 42.29, 56.71, 73.29, 87.71],
    contact_w = 6.35,
    tab_l = 5.25,
    holes = [[18.5, 77.5], [80.5, 77.5]]
);
