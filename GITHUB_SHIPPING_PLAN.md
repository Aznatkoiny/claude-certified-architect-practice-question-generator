# GitHub Shipping Plan

This document defines the public-release boundary for this repository.

## Goals

- make the repo portable across machines
- remove local/runtime junk
- avoid publishing secrets or machine-specific metadata
- avoid redistributing local corpora or course-derived collateral
- present one coherent public story

## Public Release Boundary

### Keep in the public repo

- root [`README.md`](./README.md)
- [`LICENSE`](./LICENSE)
- [`pyproject.toml`](./pyproject.toml)
- [`scrape_accp.py`](./scrape_accp.py)
- [`eval-pipeline/`](./eval-pipeline) source, prompt, rubric, canonical bank, and one smoke/full report pair
- [`accp-exam-app/`](./accp-exam-app) source and bank-backed app data

### Do not publish

- local scraped corpus under `accp-study-guide/`
- course-derived notes under `skilljar-notes/`
- notebook exports, PDFs, ZIPs, and bulky downloaded assets
- live `.env` files
- machine-specific paths in committed source or artifacts

### Local-only generated or runtime junk

- `node_modules/`
- `.venv/`
- `__pycache__/`
- `.DS_Store`
- `dist/`

## Artifact Policy

Keep exactly one deliberate public artifact set:

- one canonical JSON bank
- one canonical Markdown bank
- one smoke eval report
- one full eval report

Remove or archive:

- old bank variants
- single-chunk validation outputs
- stale eval reports
- checked-in dataset JSON compiled from the local scraped corpus

## Source Sanitization Rules

No committed file should contain:

- `<absolute-user-path>/...`
- other machine-specific absolute paths
- assumptions that local-only directories are present in a fresh clone

Use repo-relative examples instead.

## Documentation Rules

The public story must stay consistent:

- the generated bank is the canonical study artifact
- the React app is bank-backed
- the local source corpus and course-derived notes are intentionally omitted from the public repo
- the repo is a companion workflow, not an official Anthropic resource

## Release Checklist

1. Confirm there are no active generation runs that could overwrite kept artifacts.
2. Update docs so the public story matches the current architecture.
3. Sanitize source and kept artifacts to remove machine-specific paths.
4. Move local corpora and course-derived collateral into the ignored private archive.
5. Remove stale bank/report/dataset outputs, keeping only the canonical set.
6. Verify `.gitignore` covers local corpora and generated local junk.
7. Verify a fresh reader can understand:
   - what the repo does
   - what is intentionally omitted
   - how to reproduce the pipeline locally
