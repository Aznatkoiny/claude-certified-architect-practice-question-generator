from __future__ import annotations

import json
import os
import re
from datetime import datetime
from pathlib import Path
from statistics import mean
from typing import Any

from anthropic import Anthropic
from dotenv import load_dotenv

from criteria import CRITERIA, format_criteria_for_prompt

THIS_DIR = Path(__file__).resolve().parent
PROMPT_PATH = THIS_DIR / "prompts" / "accp_exam_question_prompt.md"
DEFAULT_DATASET_PATH = THIS_DIR / "dataset.json"
DEFAULT_SMOKE_DATASET_PATH = THIS_DIR / "dataset_smoke.json"
DEFAULT_FULL_DATASET_PATH = THIS_DIR / "dataset_full.json"
DEFAULT_GENERATOR_MODEL = os.getenv("ACCP_GENERATOR_MODEL", "claude-sonnet-4-6")
DEFAULT_JUDGE_MODEL = os.getenv("ACCP_JUDGE_MODEL", "claude-opus-4-6")

REQUIRED_QUESTION_KEYS = {
    "id",
    "scenario",
    "bloom_level",
    "question",
    "choices",
    "correct_answer",
    "explanation",
    "source_reference",
}
VALID_BLOOM_LEVELS = {"recall", "application", "analysis"}
VALID_CHOICE_KEYS = {"A", "B", "C", "D"}
EXPECTED_BLOOM_COUNTS = {"recall": 1, "application": 2, "analysis": 2}
BANNED_CHOICE_SUBSTRINGS = ("all of the above", "none of the above")


def load_environment() -> None:
    """Load eval-pipeline-local environment variables once."""
    load_dotenv(THIS_DIR / ".env")


def get_client() -> Anthropic:
    load_environment()
    return Anthropic()


def read_prompt(prompt_path: Path | str = PROMPT_PATH) -> str:
    return Path(prompt_path).read_text()


def load_dataset(dataset_path: Path | str) -> list[dict[str, Any]]:
    return json.loads(Path(dataset_path).read_text())


def default_dataset_path(kind: str) -> Path:
    if kind == "smoke":
        return DEFAULT_SMOKE_DATASET_PATH
    if kind == "full":
        return DEFAULT_FULL_DATASET_PATH
    raise ValueError(f"Unknown dataset kind: {kind}")


def _chat(
    client: Anthropic,
    *,
    model: str,
    messages: list[dict[str, str]],
    system: str | None = None,
    temperature: float = 1.0,
    stop_sequences: list[str] | None = None,
) -> str:
    params: dict[str, Any] = {
        "model": model,
        "max_tokens": 4096,
        "messages": messages,
        "temperature": temperature,
        "stop_sequences": stop_sequences or [],
    }
    if system:
        params["system"] = system
    message = client.messages.create(**params)
    return message.content[0].text


def _normalize_json_output(text: str) -> str:
    stripped = text.strip()
    if stripped.startswith("```"):
        stripped = re.sub(r"^```(?:json)?\s*", "", stripped, count=1, flags=re.IGNORECASE)
        stripped = re.sub(r"\s*```$", "", stripped, count=1)
        return stripped.strip()

    start = stripped.find("{")
    end = stripped.rfind("}")
    if start != -1 and end != -1 and end > start:
        return stripped[start : end + 1].strip()
    return stripped


def build_generation_user_message(
    test_case: dict[str, Any],
    *,
    question_count: int = 5,
) -> str:
    source_files = "\n".join(
        f"- {path}" for path in test_case.get("source_files", [])
    ) or "- (not provided)"
    scenario_hint = test_case.get("scenario_hint")
    scenario_hint_text = scenario_hint if scenario_hint else "null"

    return f"""<exam_generation_request>
  <chunk_id>{test_case["chunk_id"]}</chunk_id>
  <domain>{test_case.get("domain", "unknown")}</domain>
  <scenario_hint>{scenario_hint_text}</scenario_hint>
  <focus>{test_case.get("focus", "Generate ACCP-style questions from the source content.")}</focus>
  <question_count>{question_count}</question_count>
  <source_files>
{source_files}
  </source_files>
</exam_generation_request>

<study_content>
{test_case["study_content"]}
</study_content>"""


def run_prompt(
    client: Anthropic,
    *,
    system_prompt: str,
    test_case: dict[str, Any],
    generator_model: str,
    question_count: int = 5,
    temperature: float = 0.4,
) -> str:
    messages = [
        {
            "role": "user",
            "content": build_generation_user_message(
                test_case,
                question_count=question_count,
            ),
        }
    ]
    output = _chat(
        client,
        model=generator_model,
        messages=messages,
        system=system_prompt,
        temperature=temperature,
    )
    return _normalize_json_output(output)


def grade_by_model(
    client: Anthropic,
    *,
    test_case: dict[str, Any],
    output: str,
    judge_model: str,
) -> dict[str, Any]:
    grader_prompt = f"""You are grading an ACCP-style question batch against a rubric derived from the official exam guide.

The generated batch should feel like the Claude Certified Architect – Foundations exam:
- scenario-based
- single-best-answer
- grounded in the supplied source material
- focused on practical judgment and tradeoffs

Important distractor nuance:
- The official sample exam occasionally uses a plausible-looking but unsupported flag/feature as a distractor.
- Do NOT fail a batch simply because one distractor is a fake-looking flag/feature.
- DO fail the batch if the correct answer, explanation, or source_reference depends on unsupported facts, or if distractors require outside knowledge to eliminate.

<test_case_metadata>
chunk_id: {test_case["chunk_id"]}
domain: {test_case.get("domain", "unknown")}
scenario_hint: {test_case.get("scenario_hint", "null")}
focus: {test_case.get("focus", "")}
</test_case_metadata>

<study_content>
{test_case["study_content"]}
</study_content>

<generated_output>
{output}
</generated_output>

{format_criteria_for_prompt()}

Score each criterion on a 1-10 scale against the FULL 5-question batch. Be strict.

Respond with JSON only:
{{
  "per_criterion": [
    {{"name": "source_grounding", "score": 1, "reasoning": "...", "offending_question_ids": []}},
    {{"name": "distractor_plausibility", "score": 1, "reasoning": "...", "offending_question_ids": []}},
    {{"name": "distractor_anti_patterns", "score": 1, "reasoning": "...", "offending_question_ids": []}},
    {{"name": "blooms_mix_compliance", "score": 1, "reasoning": "...", "offending_question_ids": []}},
    {{"name": "scenario_realism", "score": 1, "reasoning": "...", "offending_question_ids": []}},
    {{"name": "explanation_quality", "score": 1, "reasoning": "...", "offending_question_ids": []}},
    {{"name": "domain_scope_fit", "score": 1, "reasoning": "...", "offending_question_ids": []}},
    {{"name": "format_and_style_compliance", "score": 1, "reasoning": "...", "offending_question_ids": []}}
  ],
  "strengths": "short prose",
  "weaknesses": "short prose",
  "overall_score": 1
}}"""

    messages = [{"role": "user", "content": grader_prompt}]
    grader_text = _chat(
        client,
        model=judge_model,
        messages=messages,
        temperature=0.0,
    )
    return json.loads(_normalize_json_output(grader_text))


def _mentions_letter(text: str, letter: str) -> bool:
    pattern = rf"(?:^|[^A-Za-z])(?:Option\s+)?\(?{letter}\)?(?:[^A-Za-z]|$)"
    return re.search(pattern, text) is not None


def _count_sentences(text: str) -> int:
    return len(re.findall(r"[.!?](?:\s|$)", text))


def grade_schema(output: str) -> dict[str, Any]:
    errors: list[str] = []
    try:
        parsed = json.loads(output)
    except json.JSONDecodeError as exc:
        return {"score": 0, "errors": [f"JSON parse failed: {exc}"]}

    if not isinstance(parsed, dict) or "questions" not in parsed:
        return {
            "score": 0,
            "errors": ["top-level payload must be an object with a `questions` key"],
        }

    questions = parsed["questions"]
    if not isinstance(questions, list) or len(questions) != 5:
        errors.append(
            f"`questions` length is {len(questions) if isinstance(questions, list) else 'N/A'}, expected 5"
        )

    bloom_counts = {"recall": 0, "application": 0, "analysis": 0}

    for index, question in enumerate(questions if isinstance(questions, list) else []):
        qid = f"q[{index}]"
        if not isinstance(question, dict):
            errors.append(f"{qid} is not an object")
            continue

        keys = set(question.keys())
        if keys != REQUIRED_QUESTION_KEYS:
            errors.append(
                f"{qid} key mismatch: missing={sorted(REQUIRED_QUESTION_KEYS - keys)}, "
                f"extra={sorted(keys - REQUIRED_QUESTION_KEYS)}"
            )
            continue

        if question["id"] != index + 1:
            errors.append(f"{qid} id is {question['id']}, expected {index + 1}")

        bloom_level = question["bloom_level"]
        if bloom_level not in VALID_BLOOM_LEVELS:
            errors.append(f"{qid} invalid bloom_level={bloom_level!r}")
        else:
            bloom_counts[bloom_level] += 1

        choices = question["choices"]
        if not isinstance(choices, dict) or set(choices.keys()) != VALID_CHOICE_KEYS:
            errors.append(f"{qid} choices keys must be exactly {sorted(VALID_CHOICE_KEYS)}")
        else:
            for letter, value in choices.items():
                if not isinstance(value, str) or not value.strip():
                    errors.append(f"{qid} choice {letter} is empty or not a string")
                lower_value = value.lower() if isinstance(value, str) else ""
                for banned in BANNED_CHOICE_SUBSTRINGS:
                    if banned in lower_value:
                        errors.append(f"{qid} choice {letter} contains banned phrase {banned!r}")

        correct_answer = question["correct_answer"]
        if correct_answer not in VALID_CHOICE_KEYS:
            errors.append(f"{qid} invalid correct_answer={correct_answer!r}")

        scenario = question["scenario"]
        if scenario is not None and not (isinstance(scenario, str) and scenario.strip()):
            errors.append(f"{qid} scenario must be null or a non-empty string")

        for field in ("question", "explanation", "source_reference"):
            value = question[field]
            if not isinstance(value, str) or not value.strip():
                errors.append(f"{qid} field {field!r} is empty or not a string")
            if isinstance(value, str) and "```" in value:
                errors.append(f"{qid} field {field!r} contains markdown fences")

        explanation = question["explanation"]
        sentence_count = _count_sentences(explanation)
        if sentence_count < 2 or sentence_count > 5:
            errors.append(
                f"{qid} explanation has {sentence_count} sentence terminators; expected 2-5"
            )

        if correct_answer in VALID_CHOICE_KEYS:
            distractors = VALID_CHOICE_KEYS - {correct_answer}
            missing_letters = [
                letter for letter in sorted(distractors) if not _mentions_letter(explanation, letter)
            ]
            if missing_letters:
                errors.append(
                    f"{qid} explanation does not mention distractor letters {missing_letters}"
                )

    if bloom_counts != EXPECTED_BLOOM_COUNTS:
        errors.append(f"bloom mix {bloom_counts} != expected {EXPECTED_BLOOM_COUNTS}")

    return {"score": 10 if not errors else 0, "errors": errors}


def evaluate_test_case(
    client: Anthropic,
    *,
    test_case: dict[str, Any],
    prompt_text: str,
    generator_model: str,
    judge_model: str,
    question_count: int = 5,
    temperature: float = 0.4,
) -> dict[str, Any]:
    output = run_prompt(
        client,
        system_prompt=prompt_text,
        test_case=test_case,
        generator_model=generator_model,
        question_count=question_count,
        temperature=temperature,
    )
    model_grade = grade_by_model(
        client,
        test_case=test_case,
        output=output,
        judge_model=judge_model,
    )
    schema_grade = grade_schema(output)
    model_score = mean(
        criterion["score"] for criterion in model_grade["per_criterion"]
    )
    return {
        "chunk_id": test_case["chunk_id"],
        "domain": test_case.get("domain"),
        "scenario_hint": test_case.get("scenario_hint"),
        "focus": test_case.get("focus"),
        "output": output,
        "model_grade": model_grade,
        "model_score": model_score,
        "schema_pass": schema_grade["score"] == 10,
        "schema_errors": schema_grade["errors"],
    }


def evaluate_dataset(
    client: Anthropic,
    *,
    dataset: list[dict[str, Any]],
    prompt_text: str,
    generator_model: str,
    judge_model: str,
    question_count: int = 5,
    temperature: float = 0.4,
) -> dict[str, Any]:
    results = [
        evaluate_test_case(
            client,
            test_case=test_case,
            prompt_text=prompt_text,
            generator_model=generator_model,
            judge_model=judge_model,
            question_count=question_count,
            temperature=temperature,
        )
        for test_case in dataset
    ]

    criterion_names = [criterion["name"] for criterion in CRITERIA]
    criterion_averages = {}
    for name in criterion_names:
        criterion_averages[name] = mean(
            next(item["score"] for item in result["model_grade"]["per_criterion"] if item["name"] == name)
            for result in results
        )

    schema_pass_count = sum(1 for result in results if result["schema_pass"])

    return {
        "evaluated_at": datetime.now().isoformat(timespec="seconds"),
        "generator_model": generator_model,
        "judge_model": judge_model,
        "question_count": question_count,
        "dataset_size": len(results),
        "overall_model_score": mean(result["model_score"] for result in results),
        "schema_pass_rate": schema_pass_count / len(results) if results else 0.0,
        "schema_pass_count": schema_pass_count,
        "criterion_averages": criterion_averages,
        "results": results,
    }


def format_cli_summary(report: dict[str, Any]) -> str:
    lines = [
        f"Overall model score: {report['overall_model_score']:.2f} / 10",
        f"Schema pass rate: {report['schema_pass_count']}/{report['dataset_size']}",
        "",
        "Per-chunk:",
    ]
    for result in report["results"]:
        schema_tag = "PASS" if result["schema_pass"] else "FAIL"
        lines.append(
            f"- {result['chunk_id']}: model={result['model_score']:.2f} schema={schema_tag}"
        )
    lines.append("")
    lines.append("Criterion averages:")
    for name, score in report["criterion_averages"].items():
        lines.append(f"- {name}: {score:.2f}")
    return "\n".join(lines)
