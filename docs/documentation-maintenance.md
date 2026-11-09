# Keeping the documentation current

The change author updates the affected guides in the same change as the
behavior. The reviewer checks those instructions against policy and tests;
the release operator verifies what was actually published.

## When behavior changes

- Authentication or permissions: update both connection guides, the
  ownership matrix, `setup.md`, `agents.md` and `skill.md`. Keep human-only
  actions distinct from agent grants and shared-app membership.
- Tools or commands: update the central [agent inventory](agents.md),
  affected examples and `llms.txt`. Link to the inventory instead of
  repeating a manually maintained tool count. CLI reference is generated.
- Publishing or approvals: explain build, promotion, exact plans, stale
  approvals and held results consistently in the app and agent guides.
- Operations or configuration: update state, retry-key, cancellation and
  recovery instructions, including [error guidance](errors.md). Saved,
  applied and healthy configuration are different facts.
- Update English and Portuguese essential task guidance together. Label
  an English-only reference `(EN)` when linked from Portuguese.
- Each user task needs a practical agent `prompt` example or a direct link
  to its canonical example. Keep the copy button available; the text can
  stay collapsed. Check targets, allowed actions, human handoffs, required
  confirmations and completion conditions. Never put secret values in a
  prompt or example.

## Before review

Run the existing documentation link checks and renderer tests. For renderer
behavior changes, add a regression that fails without the change. Link
checks catch missing files and anchors; they do not establish that prose
matches the product. Review examples against the relevant implementation
and tests, including refusal and uncertain-result paths.

Build the docs from a disposable source copy and output directory:
`make docs` runs the frontend renderer before promoting the selected output
or recipe history. The CLI regenerates the source's generated `cli/` directory.
Never hand-edit the generated CLI reference. Inspect rendered English and
Portuguese pages, language fallbacks and prompt controls. Verify copying
collapsed multiline text, keyboard use and clipboard failure. Run the
repository's required checks before committing; report unavailable checks.

## At release

Use the normal release process and the release's version/gateway settings.
Do not use a binary deployment command as an assumed docs-only upload.
After an authorized deployment, fetch representative corrected HTML/raw
pages, `/skill.md`, `/llms.txt` and generated CLI reference. Compare them
with the released source and build; record statuses and the docs version.
Delivery parity does not prove runtime behavior or the accuracy of every
instruction. Keep that verification boundary in the release record.
