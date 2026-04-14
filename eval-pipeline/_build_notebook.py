"""Generate a lightweight notebook wrapper for the ACCP eval pipeline."""

from __future__ import annotations

import json
from pathlib import Path

CELLS: list[dict] = []


def add_code_cell(source: str) -> None:
    lines = source.split("\n")
    payload = [line + "\n" for line in lines[:-1]] + ([lines[-1]] if lines[-1] else [])
    CELLS.append(
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": payload,
        }
    )


add_code_cell(
    """from pathlib import Path

from pipeline_lib import (
    DEFAULT_FULL_DATASET_PATH,
    DEFAULT_SMOKE_DATASET_PATH,
    DEFAULT_GENERATOR_MODEL,
    DEFAULT_JUDGE_MODEL,
    PROMPT_PATH,
    evaluate_dataset,
    evaluate_test_case,
    format_cli_summary,
    get_client,
    load_dataset,
    read_prompt,
)

client = get_client()
prompt_text = read_prompt(PROMPT_PATH)
smoke_dataset = load_dataset(DEFAULT_SMOKE_DATASET_PATH)
full_dataset = load_dataset(DEFAULT_FULL_DATASET_PATH)

GENERATOR_MODEL = DEFAULT_GENERATOR_MODEL
JUDGE_MODEL = DEFAULT_JUDGE_MODEL

print(f"Prompt: {PROMPT_PATH}")
print(f"Smoke chunks: {len(smoke_dataset)}")
print(f"Full chunks: {len(full_dataset)}")
print(f"Generator model: {GENERATOR_MODEL}")
print(f"Judge model: {JUDGE_MODEL}")"""
)

add_code_cell(
    """# Single-chunk sanity check on the first smoke case
single_result = evaluate_test_case(
    client,
    test_case=smoke_dataset[0],
    prompt_text=prompt_text,
    generator_model=GENERATOR_MODEL,
    judge_model=JUDGE_MODEL,
)

print("=" * 80)
print(single_result["chunk_id"])
print("=" * 80)
print()
print(single_result["output"])
print()
print("=" * 80)
print("Model grade:")
print(json.dumps(single_result["model_grade"], indent=2))
print()
print("=" * 80)
print("Schema:", "PASS" if single_result["schema_pass"] else "FAIL")
for error in single_result["schema_errors"]:
    print("-", error)"""
)

add_code_cell(
    """# Full smoke-set run
smoke_report = evaluate_dataset(
    client,
    dataset=smoke_dataset,
    prompt_text=prompt_text,
    generator_model=GENERATOR_MODEL,
    judge_model=JUDGE_MODEL,
)

print(format_cli_summary(smoke_report))"""
)

add_code_cell(
    """# Scaled full-set run
full_report = evaluate_dataset(
    client,
    dataset=full_dataset,
    prompt_text=prompt_text,
    generator_model=GENERATOR_MODEL,
    judge_model=JUDGE_MODEL,
)

print(format_cli_summary(full_report))"""
)

add_code_cell(
    """# Optional: save the latest full report
report_dir = Path("reports")
report_dir.mkdir(exist_ok=True)
output_path = report_dir / "latest_full_report.json"
output_path.write_text(json.dumps(full_report, indent=2))
print(f"Saved {output_path}")"""
)

notebook = {
    "cells": CELLS,
    "metadata": {
        "kernelspec": {
            "display_name": ".venv",
            "language": "python",
            "name": "python3",
        },
        "language_info": {
            "name": "python",
            "version": "3.11",
        },
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}

output_path = Path("pipeline.ipynb")
output_path.write_text(json.dumps(notebook, indent=1))
print(f"Wrote {output_path} ({len(CELLS)} cells)")
