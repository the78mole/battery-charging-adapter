// Bottom shell for charge-board-18650. The numbers come from the layout charge-board-18650.kicad_pcb.
use <../shell/bottom_shell.scad>

bottom_shell(
    size = [178.7, 183.68],
    holes = [[4, 4], [174.7, 4], [4, 179.68], [174.7, 179.68], [23, 91.84], [111, 91.84]],
    posts = [[34, 46.44], [34, 137.24], [100, 46.44], [100, 137.24], [56, 8.75], [56, 174.93], [151, 46.49], [151, 137.19]],
    openings = [[137.45, 20], [91.84, 38]]  // XT60, balance connector
);
