# Rapadura documentation

This repository builds the member and staff guides at https://agents.rapadura.net/docs/.
Edit Markdown under `docs/`. The [maintenance guide](docs/documentation-maintenance.md)
describes reviewing a guide alongside the behavior change in rtio/rapadura.

Install uv, then run `scripts/check.sh "$(mktemp -d)/context"` to build with
the locked Python dependencies and check the generated files. MkDocs writes
the static site to `site/`.

To refresh CLI reference pages, run `rapadurad docs export-cli DIRECTORY`
and `rapadurad docs export-cli --staff STAFF_DIRECTORY` into new directories.
Replace `docs/cli/` and `docs/staff/cli/` with those outputs and review the diff.
