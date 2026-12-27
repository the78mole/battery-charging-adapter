// Bottom shell for charge-board-aaa. The numbers come from the layout charge-board-aaa.kicad_pcb.
use <../shell/bottom_shell.scad>

bottom_shell(
    size = [122, 151.2],
    holes = [[4, 4], [118, 4], [4, 147.2], [118, 147.2], [15.95, 75.6], [62.95, 75.6]],
    posts = [[21.41, 35], [21.41, 116.2], [57.5, 35], [57.5, 116.2], [34, 9.15], [34, 142.05], [94.3, 33], [94.3, 118.2]],
    openings = [[118.46, 20], [75.6, 38]]  // XT60, balance connector
);
