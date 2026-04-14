from __future__ import annotations

import argparse
import json
import re
from collections import OrderedDict
from datetime import datetime
from pathlib import Path
from typing import Any

from build_dataset import build_dataset, resolve_study_guide_root
from pipeline_lib import (
    DEFAULT_GENERATOR_MODEL,
    PROMPT_PATH,
    get_client,
    grade_schema,
    read_prompt,
    run_prompt,
)

DEFAULT_BANK_DIR = Path(__file__).resolve().parent / "banks"
QUESTIONS_PER_BATCH = 5


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate an ACCP study bank.")
    parser.add_argument(
        "--study-guide-root",
        default="accp-study-guide",
        help="Path to the local accp-study-guide directory.",
    )
    parser.add_argument(
        "--dataset-kind",
        choices=("smoke", "full"),
        default="full",
        help="Chunk set to compile from the study guide.",
    )
    parser.add_argument(
        "--variants-per-chunk",
        type=int,
        default=2,
        help="Number of accepted 5-question variants to generate per chunk.",
    )
    parser.add_argument(
        "--prompt",
        default=str(PROMPT_PATH),
        help="Path to the generator prompt markdown file.",
    )
    parser.add_argument(
        "--generator-model",
        default=DEFAULT_GENERATOR_MODEL,
        help="Anthropic model used to generate question batches.",
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.4,
        help="Generation temperature.",
    )
    parser.add_argument(
        "--max-attempts-per-variant",
        type=int,
        default=4,
        help="Maximum generation attempts for each chunk variant.",
    )
    parser.add_argument(
        "--chunk-id",
        default=None,
        help="Optionally generate only one chunk.",
    )
    parser.add_argument(
        "--output-json",
        default=None,
        help="Optional path to write the merged JSON bank.",
    )
    parser.add_argument(
        "--output-markdown",
        default=None,
        help="Optional path to write the Markdown study bank.",
    )
    return parser.parse_args()


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or "bank"


def build_output_paths(args: argparse.Namespace) -> tuple[Path, Path]:
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    chunk_suffix = f"_{slugify(args.chunk_id)}" if args.chunk_id else ""
    base_name = f"accp_bank_{args.dataset_kind}{chunk_suffix}_{timestamp}"
    json_path = Path(args.output_json) if args.output_json else DEFAULT_BANK_DIR / f"{base_name}.json"
    markdown_path = (
        Path(args.output_markdown)
        if args.output_markdown
        else DEFAULT_BANK_DIR / f"{base_name}.md"
    )
    return json_path, markdown_path


def display_path(path: Path | str) -> str:
    value = Path(path)
    try:
        repo_root = Path(__file__).resolve().parent.parent
        return value.resolve().relative_to(repo_root.resolve()).as_posix()
    except Exception:
        return str(path)


def normalize_stem(text: str) -> str:
    normalized = text.lower().replace("`", "")
    normalized = re.sub(r"[^\w\s]", " ", normalized)
    normalized = re.sub(r"\s+", " ", normalized).strip()
    return normalized


def parse_questions(output: str) -> list[dict[str, Any]]:
    parsed = json.loads(output)
    questions = parsed["questions"]
    if not isinstance(questions, list):
        raise ValueError("Generated payload did not contain a questions list.")
    return questions


def detect_duplicate_stems(
    questions: list[dict[str, Any]],
    seen_stems: set[str],
) -> tuple[set[str], list[str]]:
    local_stems: set[str] = set()
    duplicate_stems: list[str] = []
    for question in questions:
        stem = normalize_stem(question["question"])
        if stem in seen_stems or stem in local_stems:
            duplicate_stems.append(question["question"])
            continue
        local_stems.add(stem)
    return local_stems, duplicate_stems


def enrich_questions(
    *,
    questions: list[dict[str, Any]],
    chunk: dict[str, Any],
    variant: int,
) -> list[dict[str, Any]]:
    enriched = []
    for question in questions:
        enriched.append(
            {
                "bank_id": None,
                "chunk_id": chunk["chunk_id"],
                "domain": chunk["domain"],
                "variant": variant,
                "scenario": question["scenario"],
                "bloom_level": question["bloom_level"],
                "question": question["question"],
                "choices": question["choices"],
                "correct_answer": question["correct_answer"],
                "explanation": question["explanation"],
                "source_reference": question["source_reference"],
                "source_files": chunk["source_files"],
            }
        )
    return enriched


def generate_variant(
    *,
    client: Any,
    chunk: dict[str, Any],
    prompt_text: str,
    generator_model: str,
    temperature: float,
    variant: int,
    max_attempts: int,
    seen_stems: set[str],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    attempts: list[dict[str, Any]] = []
    for attempt in range(1, max_attempts + 1):
        output = run_prompt(
            client,
            system_prompt=prompt_text,
            test_case=chunk,
            generator_model=generator_model,
            question_count=QUESTIONS_PER_BATCH,
            temperature=temperature,
        )
        schema_grade = grade_schema(output)
        if schema_grade["score"] != 10:
            attempts.append(
                {
                    "attempt": attempt,
                    "status": "schema_failed",
                    "detail": schema_grade["errors"],
                }
            )
            continue

        questions = parse_questions(output)
        local_stems, duplicate_stems = detect_duplicate_stems(questions, seen_stems)
        if duplicate_stems:
            attempts.append(
                {
                    "attempt": attempt,
                    "status": "duplicate_failed",
                    "detail": duplicate_stems,
                }
            )
            continue

        seen_stems.update(local_stems)
        accepted_questions = enrich_questions(
            questions=questions,
            chunk=chunk,
            variant=variant,
        )
        attempts.append({"attempt": attempt, "status": "accepted", "detail": []})
        return accepted_questions, {
            "variant": variant,
            "attempt_count": attempt,
            "attempts": attempts,
        }

    return [], {
        "variant": variant,
        "attempt_count": max_attempts,
        "attempts": attempts,
    }


def assign_bank_ids(questions: list[dict[str, Any]]) -> None:
    for index, question in enumerate(questions, start=1):
        question["bank_id"] = f"ACCP-{index:03d}"


def group_questions(
    questions: list[dict[str, Any]],
) -> OrderedDict[str, OrderedDict[str, list[dict[str, Any]]]]:
    grouped: OrderedDict[str, OrderedDict[str, list[dict[str, Any]]]] = OrderedDict()
    for question in questions:
        domain_group = grouped.setdefault(question["domain"], OrderedDict())
        chunk_group = domain_group.setdefault(question["chunk_id"], [])
        chunk_group.append(question)
    return grouped


def render_markdown(
    questions: list[dict[str, Any]],
    metadata: dict[str, Any],
) -> str:
    lines = [
        "# ACCP Study Bank",
        "",
        f"- Generated at: `{metadata['generated_at']}`",
        f"- Study guide root: `{metadata['study_guide_root']}`",
        f"- Dataset kind: `{metadata['dataset_kind']}`",
        f"- Variants per chunk: `{metadata['variants_per_chunk']}`",
        f"- Generator model: `{metadata['generator_model']}`",
        f"- Temperature: `{metadata['temperature']}`",
        f"- Accepted questions: `{metadata['accepted_question_count']}`",
        f"- Dropped duplicate questions: `{metadata['dropped_duplicates']}`",
        "",
        "## Questions",
        "",
    ]

    grouped = group_questions(questions)
    for domain, chunk_map in grouped.items():
        lines.extend([f"### {domain}", ""])
        for chunk_id, chunk_questions in chunk_map.items():
            lines.extend([f"#### {chunk_id}", ""])
            for question in chunk_questions:
                lines.append(f"{question['bank_id']}. {question['question']}")
                for choice_letter in ("A", "B", "C", "D"):
                    lines.append(f"{choice_letter}. {question['choices'][choice_letter]}")
                lines.append("")

    lines.extend(["## Answer Key", ""])
    for question in questions:
        lines.extend(
            [
                f"### {question['bank_id']}",
                "",
                f"- Domain: `{question['domain']}`",
                f"- Chunk: `{question['chunk_id']}`",
                f"- Variant: `{question['variant']}`",
                f"- Scenario: `{question['scenario']}`" if question["scenario"] else "- Scenario: `null`",
                f"- Bloom level: `{question['bloom_level']}`",
                f"- Correct answer: `{question['correct_answer']}`",
                f"- Explanation: {question['explanation']}",
                f"- Source reference: {question['source_reference']}",
                f"- Source files: {', '.join(f'`{path}`' for path in question['source_files'])}",
            ]
        )
        lines.append("")

    return "\n".join(lines).strip() + "\n"


def format_summary(metadata: dict[str, Any]) -> str:
    lines = [
        f"Accepted questions: {metadata['accepted_question_count']}",
        f"Target questions: {metadata['target_question_count']}",
        f"Dropped duplicate questions: {metadata['dropped_duplicates']}",
        "",
        "Per-chunk attempts:",
    ]
    for chunk_summary in metadata["retry_summary"]:
        lines.append(
            f"- {chunk_summary['chunk_id']}: "
            f"{chunk_summary['accepted_variants']}/{chunk_summary['target_variants']} variants"
        )
    return "\n".join(lines)


def main() -> None:
    args = parse_args()
    study_guide_root = resolve_study_guide_root(args.study_guide_root)
    prompt_text = read_prompt(args.prompt)
    dataset = build_dataset(args.dataset_kind, study_guide_root=study_guide_root)

    if args.chunk_id:
        dataset = [chunk for chunk in dataset if chunk["chunk_id"] == args.chunk_id]
        if not dataset:
            raise SystemExit(f"No chunk found with chunk_id={args.chunk_id!r}")

    client = get_client()
    seen_stems: set[str] = set()
    accepted_questions: list[dict[str, Any]] = []
    retry_summary: list[dict[str, Any]] = []
    dropped_duplicates = 0
    failed_variants: list[dict[str, Any]] = []

    for chunk in dataset:
        chunk_attempts: list[dict[str, Any]] = []
        accepted_variants = 0
        for variant in range(1, args.variants_per_chunk + 1):
            questions, summary = generate_variant(
                client=client,
                chunk=chunk,
                prompt_text=prompt_text,
                generator_model=args.generator_model,
                temperature=args.temperature,
                variant=variant,
                max_attempts=args.max_attempts_per_variant,
                seen_stems=seen_stems,
            )
            chunk_attempts.append(summary)
            for attempt in summary["attempts"]:
                if attempt["status"] == "duplicate_failed":
                    dropped_duplicates += len(attempt["detail"])
            if not questions:
                failed_variants.append(
                    {
                        "chunk_id": chunk["chunk_id"],
                        "variant": variant,
                        "attempts": summary["attempts"],
                    }
                )
                continue
            accepted_questions.extend(questions)
            accepted_variants += 1

        retry_summary.append(
            {
                "chunk_id": chunk["chunk_id"],
                "target_variants": args.variants_per_chunk,
                "accepted_variants": accepted_variants,
                "variants": chunk_attempts,
            }
        )

    if failed_variants:
        raise SystemExit(
            "Failed to generate the full bank without schema/duplicate issues:\n"
            + json.dumps(failed_variants, indent=2)
        )

    assign_bank_ids(accepted_questions)

    metadata = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "study_guide_root": display_path(args.study_guide_root),
        "dataset_kind": args.dataset_kind,
        "variants_per_chunk": args.variants_per_chunk,
        "generator_model": args.generator_model,
        "temperature": args.temperature,
        "prompt_path": display_path(args.prompt),
        "target_question_count": len(dataset) * args.variants_per_chunk * QUESTIONS_PER_BATCH,
        "accepted_question_count": len(accepted_questions),
        "dropped_duplicates": dropped_duplicates,
        "retry_summary": retry_summary,
    }
    bank = {
        **metadata,
        "questions": accepted_questions,
    }

    json_path, markdown_path = build_output_paths(args)
    json_path.parent.mkdir(parents=True, exist_ok=True)
    markdown_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(bank, indent=2))
    markdown_path.write_text(render_markdown(accepted_questions, metadata))

    print(format_summary(metadata))
    print(f"\nSaved JSON bank to {json_path}")
    print(f"Saved Markdown bank to {markdown_path}")


if __name__ == "__main__":
    main()
