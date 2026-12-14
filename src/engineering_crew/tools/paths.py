"""Keeps the file tools inside the sandbox directory.

The read and write tools run on the host, not in Docker.
"""

from __future__ import annotations

from pathlib import Path


def resolve_in_sandbox(root: Path, filename: str) -> Path:
    """Return the real path, or raise ValueError if it is outside ``root``.

    Resolving first handles both ``..`` and symlinks.
    """
    root = root.resolve()
    path = (root / filename).resolve()
    if path == root or not path.is_relative_to(root):
        raise ValueError(f"Refused: {filename!r} is not a file inside the sandbox.")
    return path
