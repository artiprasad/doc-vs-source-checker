# Doc vs. Source Checker

An AI agent skill, written in Markdown, that checks command documentation
against the source code and flags what is stale or wrong.

## The problem

Writers use artifacts such as user guides, design docs, and command docs to
document a feature or launch. These materials can be old or hold
stale information, because engineering keeps changing the source.
Commands are renamed, flags change, and a command moves from alpha to
beta. As a result, documentation can go to review with stale information.

## What this skill does

It reads the command definitions in the source and the documentation, then
reports:

- Release stage mismatches (docs say beta, source says alpha)
- Commands or flags in the docs that are not in the source
- Commands or flags in the source that are not documented
- Flag type, default, or required mismatches
- Command descriptions that no longer match

Each finding includes file and line references on both sides and a question the
writer can send to engineering.

## How to use it

1. Copy `SKILL.md` into the skills or instructions location your AI tool uses.
   For example a skills folder, or as a custom instruction file.
2. Point the tool at your source directory and your docs directory.
3. Enter a prompt, "Run the doc-vs-source-checker skill on these paths."
4. Review each finding. The skill reports only; you decide what to change.

## Try it on the example

The `examples/` folder holds a made-up CLI called `acme`, a doc with
deliberate mistakes, and the report the skill should produce.

1. Run the skill with source `examples/sample-cli/` and docs
   `examples/sample-doc.md`.
2. Compare your output with `examples/sample-report.md`.

Wording will differ between runs, but the five findings should match.

## Limitations

The skill compares text and structure and does not run commands. A person must
verify every finding. Dynamically generated commands may be missed.

## License

MIT. See `LICENSE`.
