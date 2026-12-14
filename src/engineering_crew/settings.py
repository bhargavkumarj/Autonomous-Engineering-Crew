"""Paths, sandbox settings and API keys. Models are set in config/agents.yaml."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(override=True)

PACKAGE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = PACKAGE_DIR.parent.parent

# wiped at the start of every run
SANDBOX_DIR = Path(os.getenv("CREW_SANDBOX", PROJECT_ROOT / "sandbox")).resolve()

DOCKER_IMAGE = os.getenv("CREW_DOCKER_IMAGE", "ghcr.io/astral-sh/uv:python3.13-bookworm-slim")
SANDBOX_PYTHON = os.getenv("CREW_SANDBOX_PYTHON", "3.13")

# generated code can loop forever
EXECUTION_TIMEOUT_S = int(os.getenv("CREW_EXECUTION_TIMEOUT_S", "300"))

# library docs, mainly for the Gradio 6 API
CONTEXT7_MCP_URL = os.getenv("CONTEXT7_MCP_URL", "https://mcp.context7.com/mcp")
USE_CONTEXT7 = os.getenv("USE_CONTEXT7", "true").strip().lower() == "true"

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
