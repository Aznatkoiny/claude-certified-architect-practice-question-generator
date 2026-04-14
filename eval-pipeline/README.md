# ACCP Question Eval Pipeline

This directory contains the public generation and evaluation workflow for the
ACCP companion project.

It does **not** include the local scraped source corpus used to build eval
datasets. To reproduce the full pipeline, build your own local
`accp-study-guide/` first with [`../scrape_accp.py`](../scrape_accp.py).

## What Lives Here

- `prompts/accp_exam_question_prompt.md` — generator prompt under test
- `criteria.py` — grading rubric
- `build_dataset.py` — compiles eval chunks from a local study-guide corpus
- `pipeline_lib.py` — shared Anthropic client and grading logic
- `run_eval.py` — smoke/full evaluation runner
- `generate_bank.py` — accepted-bank generator
- `banks/accp_bank_full_sonnet46.json` — canonical public bank
- `reports/smoke_report_sonnet46_opus46.json` — canonical smoke report
- `reports/full_report_sonnet46_opus46.json` — canonical full report

## Local Inputs

The pipeline expects a local source corpus under `./accp-study-guide/` or a
custom path passed with `--study-guide-root`.

That corpus is intentionally not shipped in the public repo.

## Rebuild a Local Corpus

From the repo root:

```bash
uv run python scrape_accp.py
```

## Run a Smoke Eval

Create `eval-pipeline/.env` first:

```bash
ANTHROPIC_API_KEY=your_api_key_here
ACCP_GENERATOR_MODEL=claude-sonnet-4-6
ACCP_JUDGE_MODEL=claude-opus-4-6
```

Then run:

```bash
uv run python eval-pipeline/run_eval.py \
  --dataset-kind smoke \
  --study-guide-root ./accp-study-guide \
  --output eval-pipeline/reports/smoke_report_local.json
```

## Run the Full Eval

```bash
uv run python eval-pipeline/run_eval.py \
  --dataset-kind full \
  --study-guide-root ./accp-study-guide \
  --output eval-pipeline/reports/full_report_local.json
```

Useful flags:

- `--chunk-id <id>` — evaluate one chunk
- `--limit N` — evaluate only the first N chunks
- `--generator-model ...` — override the generation model
- `--judge-model ...` — override the grading model
- `--temperature 0.2` — adjust generation randomness
- `--dataset <path>` — use a prebuilt dataset file if you have one locally

## Generate a Study Bank

```bash
uv run python eval-pipeline/generate_bank.py \
  --study-guide-root ./accp-study-guide \
  --dataset-kind full \
  --variants-per-chunk 2
```

Useful flags:

- `--chunk-id <id>` — generate only one chunk
- `--max-attempts-per-variant N` — retry schema or duplicate failures
- `--output-json <path>` — override the JSON bank path
- `--output-markdown <path>` — override the Markdown bank path

## Canonical Public Artifacts

The public repo keeps one deliberate artifact set:

- `banks/accp_bank_full_sonnet46.json`
- `banks/accp_bank_full_sonnet46.md`
- `reports/smoke_report_sonnet46_opus46.json`
- `reports/full_report_sonnet46_opus46.json`

Everything else should be treated as local working output.
