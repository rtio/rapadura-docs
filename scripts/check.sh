#!/bin/sh
set -eu
uv sync --locked
uv run --no-sync mkdocs build --strict
# Exercise the exact search indexes that the validator and image will see.
PYTHONPATH=scripts RAPADURA_SEARCH_SITE=site uv run --no-sync python -m unittest test_artifact test_prompts test_search &
tests=$!
status=0
uv run --no-sync python scripts/validate.py || status=$?
wait "$tests" || status=$?
[ "$status" -eq 0 ] || exit "$status"
uv run --no-sync python scripts/artifact.py site "$1"
