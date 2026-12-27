// Bottom shell for charge-board-aa. The numbers come from the layout charge-board-aa.kicad_pcb.
use <../shell/bottom_shell.scad>

bottom_shell(
    size = [140.5, 155],
    holes = [[4, 4], [136.5, 4], [4, 151], [136.5, 151], [18.5, 77.5], [80.5, 77.5]],
    posts = [[25.71, 19.61], [25.71, 135.39], [73.29, 19.61], [73.29, 135.39], [42.29, 8.95], [42.29, 146.05], [114, 27.23], [114, 127.77]],
    openings = [[16, 20], [104.6, 12], [128.7, 38]]  // XT60, temperature, balance connector
);
