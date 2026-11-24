# Python TP4: software development with an LLM agent

OpenCode driving the university's LLM on a remote eCloud VM: a code review of the
TP3 CLI, then a web UI for it built by spec-driven development, every step on its
own branch and merged through a GitLab merge request.

The handout calls itself TP 4, like the logging TP in `../TP4-logger/`; the two
are separate sessions. The code lives on the VM and in its GitLab repository;
this folder keeps the subject and the record of the session.

## State

Started 2026-11-16.

- **Section 0, setup: done.** OpenCode 2.3.0 and uv 0.13.8 on the VM, the
  course's `opencode.jsonc` in `~/.config/opencode/`, Qwen at the default
  thinking level; a GitLab project with an ed25519 deploy key made on the VM.
- **Section 1.1, baseline: merged.** The lecturer's TP3 `main.py`,
  `AGENTS.md`, a uv project (click, pillow, tqdm) and an agent-written
  `.gitignore`. The smoke test matches the handout: 639 found, 191 duplicates,
  448 processed, one corrupted file skipped.
- **Section 1.2, review: merged.** The agent's
  PLAN-mode review listed 16 points. Seven were kept: the swapped
  `(height, width)` given to `ImageOps.pad`, a prompt that went ahead on "no",
  `OSError` caught instead of only `UnidentifiedImageError`, `os.makedirs` and
  `click.Path` for both folders (a missing source now fails at parsing, not in a
  traceback), `click.IntRange(min=1)` for the sizes, a sorted file list, and the
  typos. Nine were refused as beyond the TP3 tool: atomic saves, rerun guards,
  symlink loops, races, piped stdin, EXIF rotation, the log's name and place,
  logging skips. The diff held the seven and nothing else; each was tested
  (`-H 128 -W 256` gives 256×128, "no" writes nothing).
- **Section 2, specs and phases: not started.**

Worth remembering from the baseline: the agent's `.gitignore` left out
`output/`, which the handout asks for. Its output is a draft to check, as the
handout warns.

## Layout

- `handout/` holds the subject (`TP4-ai-coding.pdf`, with a `.txt` extract for
  searching) and `assets/`, the files the course ships to copy onto the VM.

## Where the explanation lives

This folder holds the record. The concept note is in the Notes vault, under
`S7/Programming/TP - Python/TP4 - Coding with an AI Agent/`.

## Source material

The handout is by the Programming course team (UGA) and is **not redistributed
here**: see [NOTICE](../../../../../../NOTICE). Kept on the private side; see the
[course README](../../README.md#source-material).
