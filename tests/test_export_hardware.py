"""Tests for ``tools/export_hardware.py``. A small script stands in for kicad-cli."""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import export_hardware  # noqa: E402

# Writes the file or directory named after --output. A rules check fails if
# the input file contains "ERROR" and the exit code is asked for.
FAKE_KICAD = f"""#!{sys.executable}
import sys
from pathlib import Path
args = sys.argv[1:]
out, source = args[args.index("--output") + 1], Path(args[-1])
target = Path(out) / ("board.drl" if "drill" in args else "board.gbr") if out.endswith("/") else Path(out)
target.write_text("report of " + source.name)
sys.exit(5 if "--exit-code-violations" in args and "ERROR" in source.read_text() else 0)
"""


@pytest.fixture
def repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A repository with the board ``aa`` and a fake kicad-cli."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    fake = bin_dir / "kicad-cli"
    fake.write_text(FAKE_KICAD, encoding="utf-8")
    fake.chmod(0o755)
    monkeypatch.setenv("PATH", str(bin_dir))
    add_board(tmp_path, "aa")
    return tmp_path


def add_board(root: Path, name: str, layout: str = "") -> None:
    board = root / "hardware" / name
    board.mkdir(parents=True)
    for suffix, text in (("pro", ""), ("sch", ""), ("pcb", layout)):
        (board / f"{name}.kicad_{suffix}").write_text(text, encoding="utf-8")


def run(repo: Path) -> int:
    return export_hardware.main(["--root", str(repo), "--version", "1.2.3", "--out", str(repo / "dist")])


def test_archive_contains_the_production_files(repo: Path) -> None:
    """@relation(DEL-002, scope=function)"""
    assert run(repo) == 0
    with zipfile.ZipFile(repo / "dist" / "aa-1.2.3.zip") as archive:
        assert sorted(archive.namelist()) == [
            "aa-positions.csv", "aa-schematic.pdf", "drc.rpt", "erc.rpt", "gerber/board.drl", "gerber/board.gbr",
        ]


def test_board_with_errors_fails_but_the_others_are_exported(
    repo: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """@relation(DEL-003, scope=function)"""
    add_board(repo, "bad", layout="ERROR")
    assert run(repo) == 1
    assert [p.name for p in (repo / "dist").iterdir()] == ["aa-1.2.3.zip"]
    captured = capsys.readouterr()
    assert "bad: DRC has errors" in captured.err
    assert "report of bad.kicad_pcb" in captured.out


def test_printed_parts_are_in_the_archive(repo: Path) -> None:
    """@relation(DEL-014, scope=function)"""
    (repo / "hardware" / "aa" / "aa-shell.stl").write_text("solid shell", encoding="utf-8")
    assert run(repo) == 0
    with zipfile.ZipFile(repo / "dist" / "aa-1.2.3.zip") as archive:
        assert archive.read("aa-shell.stl") == b"solid shell"


def test_version_is_on_the_board(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """@relation(DEL-015, scope=function)"""
    board = repo / "hardware" / "aa"
    for suffix in ("sch", "pcb"):
        (board / f"aa.kicad_{suffix}").write_text('(title_block (rev "1")) (property (rev "x"))', encoding="utf-8")
    seen = {}

    def fake_kicad(*args: str | Path) -> None:
        source = Path(args[-1])
        seen[source.suffix] = source.read_text(encoding="utf-8")
        if "--exit-code-violations" not in args and "gerbers" not in args and "drill" not in args:
            Path(args[args.index("--output") + 1]).write_text("", encoding="utf-8")

    monkeypatch.setattr(export_hardware, "kicad", fake_kicad)
    assert run(repo) == 0
    expected = '(title_block (rev "v1.2.3")) (property (rev "x"))'
    assert seen == {".kicad_sch": expected, ".kicad_pcb": expected}
    # The files of the repository stay unchanged.
    assert '(rev "1")' in (board / "aa.kicad_pcb").read_text(encoding="utf-8")


def test_only_projects_named_like_their_directory_are_boards(repo: Path) -> None:
    """@relation(DEL-002, scope=function)"""
    (repo / "hardware" / "aa" / "test.kicad_pro").write_text("", encoding="utf-8")
    assert [p.stem for p in export_hardware.find_boards(repo)] == ["aa"]


def test_repository_without_boards_is_fine(tmp_path: Path) -> None:
    """@relation(DEL-002, scope=function)"""
    assert run(tmp_path) == 0
