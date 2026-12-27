// Bottom shell for charge-board-18650. The numbers come from the layout charge-board-18650.kicad_pcb.
use <../shell/bottom_shell.scad>

bottom_shell(
    size = [177.5, 183.68],
    holes = [[4, 4], [173.5, 4], [4, 179.68], [173.5, 179.68], [23, 91.84], [111, 91.84]],
    posts = [[34, 31.2], [34, 152.48], [100, 31.2], [100, 152.48], [56, 8.75], [56, 174.93], [151, 38.82], [151, 144.86]],
    openings = [[16, 20], [125.84, 12], [156.84, 38]]  // XT60, temperature, balance connector
);
