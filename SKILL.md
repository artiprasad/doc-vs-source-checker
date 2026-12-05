---
name: doc-vs-source-checker
description: Compares command-line documentation against the source code that defines the commands, and flags stale or incorrect content (wrong release stage, missing or renamed flags, removed commands, description drift). Use before publishing or updating docs for a CLI, or when engineering has changed the source since the docs were last written.
---

# Doc vs. Source Checker

## Purpose

Documentation goes stale when engineering changes the source code after the docs
are written. This skill reads the command definitions in the source, reads the
documentation, and reports every place where they disagree. The writer then
reviews each finding and asks engineering to clarify.

This skill only reports. It never edits the documentation or the source.

## Inputs

Ask the user for anything that is missing:

1. **Source path**: the directory or files that define the commands.
2. **Docs path**: the documentation files to check (Markdown, HTML, or text).
3. **Release stage convention** (optional): how this project marks a command's
   stage. If not given, detect it (see "Detecting release stage").

## Detecting release stage

Commands are usually marked alpha, beta, or GA (general availability). Look for
the stage in these places, in this order, and note which one you used:

1. An explicit field, decorator, or annotation on the command
   (for example `release_stage`, `@beta`, `stability: alpha`).
2. The directory or module name (for example `alpha/`, `beta/`, `v1beta1/`).
3. A command group or registry that lists commands by stage.
4. Comments or help text that state the stage.

Treat these as equivalent spellings of one stage: `beta`, `Beta`, `b1`, `beta1`,
`v1beta1`, `v1beta`. Do the same for `alpha`, `a1`, `v1alpha1`. Treat `GA`,
`stable`, `v1`, and no label as GA only if the project's convention says so;
otherwise report the stage as "unknown" and ask.

## Steps

1. **Build the source inventory.** For every command in the source, record:
   full command name, flags (name, type, required or optional, default),
   one-line description, release stage, and file and line.
2. **Build the doc inventory.** For every command mentioned in the docs, record:
   command name, flags, description, any stage claim, and file and line.
3. **Match commands** by full command name. Call a pair a possible rename only
   when the flags AND the meaning of the description both match. If the
   descriptions differ in meaning, report one "Missing in source" finding and
   one "Missing in docs" finding, and mention the possible link in the notes.
4. **Compare** each matched command and flag the findings listed below.
5. **Report** using the output format below.

## What to flag

| Type | Meaning |
|------|---------|
| Stage mismatch | Docs say beta, source says alpha (or any other difference) |
| Missing in docs | A command or flag exists in the source but is not documented |
| Missing in source | Docs describe a command or flag that is not in the source |
| Possible rename | A doc entry and a source entry look like the same command under different names |
| Flag name mismatch | The docs and source name a flag differently, or one side has a flag the other lacks |
| Flag mismatch | Different type, default, or required status between docs and source |
| Description drift | The doc description and the source description disagree in meaning |
| Unknown | The skill could not determine the answer; a human must check |

Ignore wording differences that do not change meaning.

## Output format

Start with a one-paragraph summary: how many commands were checked and how many
findings of each type were found.

Then list findings, highest risk first (stage mismatches and removed commands
before description drift). For each finding, give:

- **Type** and the command name
- **Docs says:** the claim, with file and line
- **Source says:** the fact, with file and line
- **Confidence:** high, medium, or low, with a reason if not high
- **Question for engineering:** one specific question the writer can send

End with a list of commands that matched with no findings.

## Rules

- Do not guess. If the source is unclear, mark the finding "Unknown" and say why.
- Quote file paths and line numbers for every claim so the writer can verify it.
- Never change the docs or the source.
- Do not report a mismatch unless you can point to both sides, except for
  "Missing in docs" and "Missing in source".
- Keep questions for engineering neutral. Do not assume which side is wrong,
  because sometimes the docs are right and the source is behind.

## Limitations

- It compares text and structure. It does not run the commands.
- Dynamically generated commands may not be visible in the source.
- Results depend on the AI model reading the files correctly, so a writer must
  review every finding before acting on it.
