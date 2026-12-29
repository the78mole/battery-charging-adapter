// Cover for the gap between the two rows of cell holders. It keeps small metal
// parts away from the contacts. Used by hardware/<board>/<board>-guard.scad.
// All sizes in mm. x and y are those of the board, seen from above, y runs down
// as in KiCad. The part is drawn upside down, ready to print without support.

play = 0.4;           // between the body of a holder and the cover, per side
lip = 3.3;            // the cover reaches this far over the end of a holder
lip_t = 1.6;          // thickness of this lip
lip_play = 0.5;       // between the top of a holder and the lip
tab_room = 1;         // around the solder tabs, per side
tab_h = 2;            // room above the board for solder tabs and solder
groove = 0.6;         // room for the contact on the end face of a holder
screw_d = 3.4;        // M3
head_d = 6.5;         // cylinder head M3 with play
clamp_t = 3;          // plastic below the head: M3 x 10 with the bottom shell
layer = 0.2;          // layer height, for the bridges above the screw head
corner_r = 1.5;

$fn = 48;

module bar(x, y, z0, z1) {
    translate([0, 0, z0]) linear_extrude(z1 - z0)
        offset(r = corner_r) offset(delta = -corner_r)
            translate([x[0], -y[1]]) square([x[1] - x[0], y[1] - y[0]]);
}

// x:         [left, right] end of the cover
// gap:       [y1, y2] end faces of the upper and the lower row of holders
// holder_h:  height of the holders above the board
// tabs:      x of the contacts, the same for both rows
// contact_w: width of a contact
// tab_l:     length of the solder pads in front of the end face
// holes:     [x, y] of the screws
module contact_guard(x, gap, holder_h, tabs, contact_w, tab_l, holes) {
    top = holder_h + lip_play + lip_t;
    translate([0, 0, top]) rotate([180, 0, 0]) difference() {
        union() {
            bar(x, [gap[0] + play, gap[1] - play], 0, top);
            bar(x, [gap[0] - lip, gap[1] + lip], top - lip_t, top);
        }
        for (t = tabs, side = [0, 1]) {
            w = contact_w + 2 * tab_room;
            l = tab_l + tab_room;
            translate([t - w / 2, -(side == 0 ? gap[0] + l : gap[1] + 1), -1])
                cube([w, l + 1, tab_h + 1]);
            translate([t - w / 2, -(side == 0 ? gap[0] + play + groove : gap[1] + 1), -1])
                cube([w, play + groove + 1, holder_h + lip_play + 1]);
        }
        for (h = holes) translate([h[0], -h[1], 0]) {
            translate([0, 0, -1]) cylinder(d = screw_d, h = top + 2);
            translate([0, 0, clamp_t]) cylinder(d = head_d, h = top);
            // Two bridges in different directions replace the overhanging ring.
            translate([0, 0, clamp_t - layer]) intersection() {
                cylinder(d = head_d, h = 2 * layer);
                translate([-head_d / 2, -screw_d / 2, 0]) cube([head_d, screw_d, 2 * layer]);
            }
            translate([-screw_d / 2, -screw_d / 2, clamp_t - 2 * layer]) cube([screw_d, screw_d, 2 * layer]);
        }
    }
}
