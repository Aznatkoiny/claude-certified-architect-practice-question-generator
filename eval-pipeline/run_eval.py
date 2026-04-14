from __future__ import annotations

import argparse
import json
from pathlib import Path

from build_dataset import build_dataset
from pipeline_lib import (
    DEFAULT_GENERATOR_MODEL,
    DEFAULT_JUDGE_MODEL,
    PROMPT_PATH,
    evaluate_dataset,
    format_cli_summary,
    get_client,
    load_dataset,
    read_prompt,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run ACCP prompt evaluation.")
    parser.add_argument(
        "--dataset",
        default=None,
        help="Optional path to a prebuilt dataset JSON file.",
    )
    parser.add_argument(
        "--dataset-kind",
        choices=("smoke", "full"),
        default="full",
        help="Chunk set to compile from the local study guide when --dataset is not supplied.",
    )
    parser.add_argument(
        "--study-guide-root",
        default="accp-study-guide",
        help="Path to the local accp-study-guide directory when building datasets on demand.",
    )
    parser.add_argument(
        "--prompt",
        default=str(PROMPT_PATH),
        help="Path to the prompt-under-test markdown file.",
    )
    parser.add_argument(
        "--generator-model",
        default=DEFAULT_GENERATOR_MODEL,
        help="Anthropic model used to generate question batches.",
    )
    parser.add_argument(
        "--judge-model",
        default=DEFAULT_JUDGE_MODEL,
        help="Anthropic model used for rubric grading.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Optionally evaluate only the first N chunks.",
    )
    parser.add_argument(
        "--chunk-id",
        default=None,
        help="Evaluate only the chunk with this id.",
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.4,
        help="Generation temperature.",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Optional path to save the full JSON report.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    prompt_text = read_prompt(args.prompt)
    if args.dataset:
        dataset = load_dataset(args.dataset)
    else:
        dataset = build_dataset(args.dataset_kind, study_guide_root=args.study_guide_root)

    if args.chunk_id:
        dataset = [chunk for chunk in dataset if chunk["chunk_id"] == args.chunk_id]
        if not dataset:
            raise SystemExit(f"No chunk found with chunk_id={args.chunk_id!r}")

    if args.limit is not None:
        dataset = dataset[: args.limit]

    client = get_client()
    report = evaluate_dataset(
        client,
        dataset=dataset,
        prompt_text=prompt_text,
        generator_model=args.generator_model,
        judge_model=args.judge_model,
        temperature=args.temperature,
    )

    print(format_cli_summary(report))

    if args.output:
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(json.dumps(report, indent=2))
        print(f"\nSaved report to {output_path}")


if __name__ == "__main__":
    main()
