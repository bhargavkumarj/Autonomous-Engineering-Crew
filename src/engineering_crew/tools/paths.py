"""Keeps the file tools inside the sandbox directory.

Agent-written code runs in Docker, but the read and write tools run on the host.
An agent-supplied name like ``../crew.py`` or ``/etc/hosts`` would otherwise reach
real files, because joining a path does not confine it. This module does not
import CrewAI, so the check can be tested on its own.
"""

from __future__ import annotations

from pathlib import Path


def resolve_in_sandbox(root: Path, filename: str) -> Path:
    """The real path of ``filename`` under ``root``. Raises ValueError if it is outside.

    Resolving first is what makes the check hold: it collapses ``..`` and follows
    symlinks, including one that agent code created from inside the container.
    """
    root = root.resolve()
    path = (root / filename).resolve()
    if path == root or not path.is_relative_to(root):
        raise ValueError(f"Refused: {filename!r} is not a file inside the sandbox.")
    return path
