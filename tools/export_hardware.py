#!/usr/bin/env python3
"""Checks the boards and exports their production files with kicad-cli.

@relation(DEL-002, DEL-003, DEL-014, scope=file)

A board is a KiCad project ``hardware/<board>/<board>.kicad_pro``. For every
board the script runs the electrical rules check (ERC) and the design rules
check (DRC) and writes ``<board>-<version>.zip`` with:

- ``gerber/``: Gerber and drill files
- ``<board>-schematic.pdf``
- ``<board>-positions.csv``: placement data
- all ``.stl`` files of the board directory: printed parts such as the shell
- ``erc.rpt`` and ``drc.rpt``: reports of the checks

Errors in a check make the script fail. Warnings only appear in the reports.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LAYERS = "F.Cu,B.Cu,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,F.Mask,B.Mask,Edge.Cuts"


class BoardError(Exception):
    """A board has errors or cannot be exported."""


def find_boards(root: Path) -> list[Path]:
    """Project files of all boards. Other KiCad projects are not boards."""
    return sorted(p for p in root.glob("hardware/*/*.kicad_pro") if p.stem == p.parent.name)


def kicad(*args: str | Path) -> None:
    command = ["kicad-cli", *map(str, args)]
    if subprocess.run(command, check=False).returncode != 0:
        raise BoardError(" ".join(command[:4]) + " failed")


def check(name: str, report: Path, *command: str | Path) -> None:
    """Runs a rules check. On errors its report goes to the log."""
    try:
        kicad(*command[:2], "--severity-error", "--severity-warning", "--output", report, command[2])
        kicad(*command[:2], "--severity-error", "--exit-code-violations", "--output",
              report.with_suffix(".errors"), command[2])
    except BoardError as error:
        errors = report.with_suffix(".errors")
        if errors.is_file():
            print(errors.read_text(encoding="utf-8"))
        raise BoardError(f"{name} has errors") from error
    report.with_suffix(".errors").unlink(missing_ok=True)


def export_board(project: Path, version: str, out: Path) -> Path:
    """Checks one board and packs its production files."""
    board = project.stem
    schematic = project.with_suffix(".kicad_sch")
    layout = project.with_suffix(".kicad_pcb")
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        gerber = work / "gerber"
        gerber.mkdir()
        check("ERC", work / "erc.rpt", "sch", "erc", schematic)
        check("DRC", work / "drc.rpt", "pcb", "drc", layout)
        kicad("sch", "export", "pdf", "--output", work / f"{board}-schematic.pdf", schematic)
        # The trailing slash tells kicad-cli that the target is a directory.
        kicad("pcb", "export", "gerbers", "--layers", LAYERS, "--output", f"{gerber}/", layout)
        kicad("pcb", "export", "drill", "--output", f"{gerber}/", layout)
        kicad("pcb", "export", "pos", "--format", "csv", "--units", "mm",
              "--output", work / f"{board}-positions.csv", layout)
        archive = out / f"{board}-{version}.zip"
        with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as target:
            for file in sorted(p for p in work.rglob("*") if p.is_file()):
                target.write(file, file.relative_to(work))
            for part in sorted(project.parent.glob("*.stl")):
                target.write(part, part.name)
    return archive


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--root", type=Path, default=ROOT, help="Root of the repository")
    parser.add_argument("--version", default="dev")
    parser.add_argument("--out", type=Path, default=Path("dist"))
    args = parser.parse_args(argv)
    args.out.mkdir(parents=True, exist_ok=True)
    failed = False
    boards = find_boards(args.root)
    for project in boards:
        try:
            print(f"{project.stem}: {export_board(project, args.version, args.out)}")
        except BoardError as error:
            print(f"{project.stem}: {error}", file=sys.stderr)
            failed = True
    if not boards:
        print("No boards under hardware/ yet")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
