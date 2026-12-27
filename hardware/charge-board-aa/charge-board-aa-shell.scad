// Bottom shell for charge-board-aa. The numbers come from the layout charge-board-aa.kicad_pcb.
use <../shell/bottom_shell.scad>

bottom_shell(
    size = [141.7, 155],
    holes = [[4, 4], [137.7, 4], [4, 151], [137.7, 151], [18.5, 77.5], [80.5, 77.5]],
    posts = [[25.71, 38.3], [25.71, 116.7], [73.29, 38.3], [73.29, 116.7], [42.29, 8.95], [42.29, 146.05], [114, 34.9], [114, 120.1]],
    openings = [[120.36, 20], [77.5, 38]]  // XT60, balance connector
);
