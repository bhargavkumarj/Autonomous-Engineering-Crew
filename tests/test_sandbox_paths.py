"""Tests for the boundary on the file tools.

These tools run on the host, not in Docker, so this check is the only thing
between an agent-supplied filename and the rest of the disk.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from engineering_crew.tools.paths import resolve_in_sandbox


@pytest.fixture
def root(tmp_path: Path) -> Path:
    """A sandbox with a secret file next to it, and a sibling sharing its name prefix."""
    sandbox = tmp_path / "sandbox"
    sandbox.mkdir()
    (tmp_path / "secret.txt").write_text("secret")
    (tmp_path / "sandbox-other").mkdir()
    return sandbox


@pytest.mark.parametrize("filename", ["backend.py", "./backend.py", "pkg/backend.py", "pkg/../backend.py"])
def test_paths_inside_the_sandbox_are_allowed(root: Path, filename: str) -> None:
    assert resolve_in_sandbox(root, filename).is_relative_to(root.resolve())


@pytest.mark.parametrize(
    "filename", ["../secret.txt", "pkg/../../secret.txt", "/etc/hosts", "../sandbox-other/x.py", "", "."]
)
def test_paths_outside_the_sandbox_are_refused(root: Path, filename: str) -> None:
    with pytest.raises(ValueError, match="Refused"):
        resolve_in_sandbox(root, filename)


def test_a_symlink_out_of_the_sandbox_is_refused(root: Path) -> None:
    (root / "link.txt").symlink_to(root.parent / "secret.txt")
    with pytest.raises(ValueError, match="Refused"):
        resolve_in_sandbox(root, "link.txt")


def test_the_tools_refuse_to_leave_the_sandbox(root: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The check only matters if every tool that takes a filename uses it."""
    pytest.importorskip("crewai")
    from engineering_crew.tools import sandbox

    def no_docker(*_args, **_kwargs):
        raise AssertionError("a refused path must never reach docker")

    monkeypatch.setattr(sandbox, "SANDBOX_DIR", root)
    monkeypatch.setattr(sandbox.subprocess, "run", no_docker)

    assert "Refused" in sandbox.read_sandbox_file.run(filename="../secret.txt")
    assert "Refused" in sandbox.write_sandbox_file.run(filename="../secret.txt", content="overwritten")
    assert "Refused" in sandbox.run_sandbox_python.run(filename="../secret.txt")
    assert (root.parent / "secret.txt").read_text() == "secret"

    assert "Wrote" in sandbox.write_sandbox_file.run(filename="ok.py", content="x = 1")
    assert sandbox.read_sandbox_file.run(filename="ok.py") == "x = 1"
