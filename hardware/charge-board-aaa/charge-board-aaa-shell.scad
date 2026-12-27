// Bottom shell for charge-board-aaa. The numbers come from the layout charge-board-aaa.kicad_pcb.
use <../shell/bottom_shell.scad>

bottom_shell(
    size = [120.8, 151.2],
    holes = [[4, 4], [116.8, 4], [4, 147.2], [116.8, 147.2], [15.95, 75.6], [62.95, 75.6]],
    posts = [[21.41, 17.71], [21.41, 133.49], [57.5, 17.71], [57.5, 133.49], [34, 9.15], [34, 142.05], [94.3, 25.33], [94.3, 125.87]],
    openings = [[16, 20], [101.75, 12], [124.9, 38]]  // XT60, temperature, balance connector
);
