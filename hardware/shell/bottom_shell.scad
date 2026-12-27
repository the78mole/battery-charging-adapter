// Bottom shell for a charge board. Used by hardware/<board>/<board>-shell.scad.
// All sizes in mm. Origin: upper left corner of the board, seen from above,
// y runs down as in KiCad.

wall = 2.4;           // thickness of the rim
floor_t = 2;          // thickness of the floor
gap = 0.4;            // play between board and rim, per side
board_t = 1.6;        // thickness of the board
standoff = 6;         // room below the board for pins and pegs
rim_below_top = 0.3;  // the rim ends below the top side of the board
board_r = 3;          // corner radius of the board

// Heat-set insert M3 x 5.7, outer diameter 4.6. For other inserts, use the
// hole that their data sheet asks for.
insert_d = 4.0;
insert_depth = 7;     // the floor below stays closed
boss_d = 8.6;
post_d = 6;           // supports without a thread
chamfer = 0.6;        // guides the insert into the hole

$fn = 48;

module plate(size, extra, h) {
    linear_extrude(h) offset(r = board_r + extra)
        translate([board_r, -size[1] + board_r])
            square([size[0] - 2 * board_r, size[1] - 2 * board_r]);
}

// size:     [width, height] of the board
// holes:    screw holes of the board, each gets an insert
// posts:    supports below the battery holders
// openings: [y, width] of the connectors on the right edge
module bottom_shell(size, holes, posts, openings) {
    board_z = floor_t + standoff;
    rim_z = board_z + board_t - rim_below_top;
    difference() {
        union() {
            difference() {
                plate(size, gap + wall, rim_z);
                translate([0, 0, floor_t]) plate(size, gap, rim_z);
            }
            for (p = holes) translate([p[0], -p[1], 0]) cylinder(d = boss_d, h = board_z);
            for (p = posts) translate([p[0], -p[1], 0]) cylinder(d = post_d, h = board_z);
        }
        for (p = holes) translate([p[0], -p[1], board_z - insert_depth]) {
            cylinder(d = insert_d, h = insert_depth + 1);
            translate([0, 0, insert_depth - chamfer])
                cylinder(d1 = insert_d, d2 = insert_d + 2 * chamfer, h = chamfer + 0.01);
        }
        // The rim is lower at the connectors, so that the plugs do not touch it.
        for (o = openings)
            translate([size[0] - 0.1, -o[0] - o[1] / 2, board_z - 1])
                cube([gap + wall + 1, o[1], 10]);
    }
}
