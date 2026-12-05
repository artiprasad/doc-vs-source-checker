# Sample report

Checked 5 commands. Findings: 1 stage mismatch, 1 flag name mismatch,
1 missing in source, 1 missing in docs, 1 description drift.

## 1. Stage mismatch: `acme widgets create`
- **Docs says:** beta (`sample-doc.md`, heading for this command)
- **Source says:** alpha (`commands.py`, `release_stage` field)
- **Confidence:** high
- **Question for engineering:** Is `acme widgets create` still alpha, or is a
  promotion to beta planned for this release?

## 2. Missing in source: `acme widgets purge`
- **Docs says:** command exists and permanently deletes a widget
- **Source says:** no command with this name
- **Confidence:** medium (it may have been renamed or removed)
- **Question for engineering:** Was `acme widgets purge` removed or renamed?
  Is `acme widgets archive` its replacement?

## 3. Flag name mismatch: `acme widgets resize`
- **Docs says:** flag `--size`
- **Source says:** flag `--dimensions`
- **Confidence:** high
- **Question for engineering:** Was `--size` renamed to `--dimensions`?

## 4. Missing in docs: `acme widgets archive`
- **Docs says:** not documented
- **Source says:** GA command that moves a widget to cold storage
- **Confidence:** high
- **Question for engineering:** Should this command be documented in this
  release?

## 5. Description drift: `acme widgets list`
- **Docs says:** "Lists all widgets in the project."
- **Source says:** "Lists widgets in a region."
- **Confidence:** high
- **Question for engineering:** Does the command list by project or by region?

## No findings
- None
