#!/bin/sh
set -eu
uv sync --locked
uv run --no-sync python scripts/test_artifact.py
uv run --no-sync python scripts/test_prompts.py
uv run --no-sync python scripts/test_search.py
uv run --no-sync mkdocs build --strict
uv run --no-sync python scripts/validate.py
uv run --no-sync python scripts/artifact.py site "$1"
