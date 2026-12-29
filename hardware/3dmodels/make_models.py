#!/usr/bin/env python3
"""Builds the 3D models that the KiCad library does not have.

    pip install cadquery
    python hardware/3dmodels/make_models.py

The models are simplified. Outer dimensions, pads and pins follow the drawings
of the manufacturers. Details without a dimension in the drawing are estimated.
The origin and the axes are those of the footprints (Y points up).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import cadquery as cq

HERE = Path(__file__).resolve().parent
NYLON = cq.Color(0.10, 0.10, 0.11)
STEEL = cq.Color(0.80, 0.78, 0.70)
MARK = cq.Color(0.90, 0.90, 0.90)
YELLOW = cq.Color(0.95, 0.68, 0.08)
GOLD = cq.Color(0.86, 0.68, 0.25)
SHEET = 0.3  # contact sheet, mm


def box(x0: float, x1: float, y0: float, y1: float, z0: float, z1: float) -> cq.Workplane:
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def pin(x: float, y: float, diameter: float, z0: float, z1: float) -> cq.Workplane:
    return cq.Workplane("XY").circle(diameter / 2).extrude(z1 - z0).translate((x, y, z0))


@dataclass
class Holder:
    """Holder for two cells side by side, cells along Y. Dimensions in mm."""

    length: float  # body without contacts
    width: float
    height: float
    opening: float  # between the end blocks
    wall: float  # height of the side walls between the end blocks
    pitch: float  # between the two cells
    cell: float  # diameter of the trough
    contacts: float  # length over the solder tabs
    contact_width: float
    plus: tuple[int, int]  # side (sign of Y) of the plus pole, left and right cell
    pins: list[tuple[float, float, float, float]] = field(default_factory=list)  # x, y, diameter, length
    clips: tuple[float, float, float] | None = None  # higher side walls: from, to (Y), height
    screws: list[tuple[float, float, float]] = field(default_factory=list)  # x, y, diameter

    def build(self) -> cq.Assembly:
        half_l, half_w, half_o = self.length / 2, self.width / 2, self.opening / 2
        floor = 1.2
        body = box(-half_w, half_w, -half_l, half_l, 0, self.height).edges("|Y and >Z").chamfer(
            self.height * 0.3, self.width * 0.06
        )
        body = body.cut(box(-half_w - 1, half_w + 1, -half_o, half_o, self.wall, self.height + 1))
        if self.clips:
            start, end, top = self.clips
            for side in (-1, 1):
                x0, x1 = sorted((side * half_w, side * (half_w - 2)))
                for y0, y1 in ((-end, -start), (start, end)):
                    body = body.union(box(x0, x1, y0, y1, 0, top))
        plates, marks = None, None
        for sign, plus in zip((-1, 1), self.plus):
            x = sign * self.pitch / 2
            axis = floor + self.cell / 2
            trough = cq.Workplane("XZ").circle(self.cell / 2).extrude(half_o, both=True).translate((x, 0, axis))
            body = body.cut(trough)
            w = self.contact_width / 2
            for end in (-1, 1):
                # Recess in the end block, so that the contact stays inside the body.
                def span(a: float, b: float) -> tuple[float, float]:
                    return tuple(sorted((end * a, end * b)))

                body = body.cut(box(x - w, x + w, *span(half_l - SHEET, half_l + 1), -1, self.height + 1))
                body = body.cut(box(x - w, x + w, *span(half_o - 1, half_l + 1), self.height - SHEET, self.height + 1))
                contact = (
                    box(x - w, x + w, *span(half_l - SHEET, self.contacts / 2), 0, SHEET)
                    .union(box(x - w, x + w, *span(half_l - SHEET, half_l), 0, self.height))
                    .union(box(x - w, x + w, *span(half_o - SHEET, half_l), self.height - SHEET, self.height))
                )
                spring = (
                    cq.Workplane("YZ")
                    .polyline(
                        [
                            (end * half_o, self.height),
                            (end * (half_o - SHEET), self.height),
                            (end * (half_o - 2.2), self.height * 0.55),
                            (end * (half_o - 2.2 + SHEET), self.height * 0.55),
                        ]
                    )
                    .close()
                    .extrude(w, both=True)
                    .translate((x, 0, 0))
                )
                contact = contact.union(spring)
                plates = contact if plates is None else plates.union(contact)
                # Polarity marks on the floor of the trough.
                y = end * half_o * 0.72
                mark = box(x - 1.6, x + 1.6, y - 0.35, y + 0.35, floor - 0.5, floor + 0.4)
                if end == plus:
                    mark = mark.union(box(x - 0.35, x + 0.35, y - 1.6, y + 1.6, floor - 0.5, floor + 0.4))
                marks = mark if marks is None else marks.union(mark)
        for x, y, diameter in self.screws:
            body = body.union(box(x - 3, x + 3, y - 3, y + 3, 0, self.wall * 0.6))
            body = body.cut(pin(x, y, diameter, -1, self.height))
        for x, y, diameter, depth in self.pins:
            body = body.union(pin(x, y, diameter, -depth, 0.5))
        marks = marks.cut(body)
        return (
            cq.Assembly()
            .add(body, name="body", color=NYLON)
            .add(plates, name="contacts", color=STEEL)
            .add(marks, name="marks", color=MARK)
        )


def xt60pw_f() -> cq.Assembly:
    """AMASS XT60PW-F. Pin 1 (minus) at the origin, pin 2 (plus) at X = -7.2."""
    height, axis = 8.4, 4.35
    body = box(-11.35, 4.15, -1.85, 7.65, 0, height).edges("<Y and >Z").fillet(3)
    # Insert for the mating plug: straight at the plus end, bevelled at the minus end.
    front = box(-10.5, 3.3, 7.0, 15.35, 0.5, height - 0.5)
    front = front.edges("|Y and >X").chamfer(2.4).edges("|Y and <X").fillet(0.6)
    body = body.union(front)
    metal = None
    for x in (0.0, -7.2):
        bore = cq.Workplane("XZ").circle(2.3).extrude(-20).translate((x, 5.0, axis))
        body = body.cut(bore)
        tube = cq.Workplane("XZ").circle(2.25).circle(1.75).extrude(-10).translate((x, 5.1, axis))
        back = cq.Workplane("XZ").circle(2.25).extrude(-1).translate((x, 5.05, axis))
        part = tube.union(back).union(pin(x, 0, 2.5, -2.0, 0.5))
        metal = part if metal is None else metal.union(part)
    for x in (3.15, -10.35):
        metal = metal.union(box(x - 0.15, x + 0.15, 5.3, 6.7, -2.0, 0.5))
    body = body.cut(metal)
    return cq.Assembly().add(body, name="housing", color=YELLOW).add(metal, name="contacts", color=GOLD)


MODELS = {
    "BatteryHolder_Keystone_1048_2x18650": Holder(
        length=77.06, width=39.78, height=14.90, opening=64.0, wall=7.2, pitch=19.11, cell=18.9,
        contacts=86.51, contact_width=6.35, plus=(-1, 1),
        pins=[(-17.505, 27.6, 3.2, 3.43), (17.505, -27.6, 3.2, 3.43), (-17.505, -35.82, 1.57, 1.57)],
        clips=(13.0, 26.5, 12.7), screws=[(0, 27.6, 3.18), (0, -27.6, 3.18)],
    ).build,
    "BatteryHolder_Keystone_1012_2xAA": Holder(
        length=59.93, width=29.97, height=14.86, opening=51.82, wall=6.25, pitch=14.42, cell=14.3,
        contacts=69.15, contact_width=6.35, plus=(1, -1), pins=[(13.94, 27.435, 1.27, 1.27)],
    ).build,
    "BatteryHolder_Keystone_1022_2xAAA": Holder(
        length=54.36, width=22.23, height=11.18, opening=45.97, wall=4.8, pitch=10.91, cell=10.7,
        contacts=61.49, contact_width=5.08, plus=(1, -1), pins=[(10.075, 24.395, 1.27, 1.27)],
    ).build,
    "AMASS_XT60PW-F_1x02_P7.20mm_Horizontal": xt60pw_f,
}


def main() -> None:
    for name, build in MODELS.items():
        path = HERE / f"{name}.step"
        build().export(str(path))
        print(path.name, path.stat().st_size)


if __name__ == "__main__":
    main()
