---
id: dev-url-slugify
title: A CLI that turns titles into URL slugs
stack: python
priority: 3
status: draft
acceptance:
  - 'Héllo Wörld!' becomes 'hello-world' and runs of punctuation collapse to one hyphen
  - empty results (all-punctuation input) print an empty line rather than crashing
  - `--max-length N` truncates the slug at a word boundary where possible
  - `python3 -m pytest` covers transliteration, collapsing, trimming and truncation
---

## What it is

A small CLI that reads lines (or a whole file) and prints URL slugs: lowercase, transliterate common accents, collapse non-alphanumeric runs to single hyphens, trim edge hyphens.

## Prove

Prove: `python3 -m pytest` passes; include a README section with usage examples.
