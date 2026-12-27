// Bottom shell for charge-board-aaa. The numbers come from the layout charge-board-aaa.kicad_pcb.
use <../shell/bottom_shell.scad>

bottom_shell(
    size = [120.8, 151.2],
    holes = [[4, 4], [116.8, 4], [4, 147.2], [116.8, 147.2], [15.95, 75.6], [62.95, 75.6]],
    posts = [[21.41, 35], [21.41, 116.2], [57.5, 35], [57.5, 116.2], [34, 9.15], [34, 142.05], [94.3, 33], [94.3, 118.2]],
    openings = [[16, 20], [124.9, 38]]  // XT60, balance connector
);
