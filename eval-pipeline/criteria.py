"""
Scoring rubric for ACCP-style exam question generation.

The rubric is grounded in the reference exam guide and sample-question format
used during rubric authoring. That guide is treated as a local reference input
and is not redistributed in the public repo.

Specifically:
- The 12 sample questions in the "Sample Questions" section
- The 6 canonical exam scenarios in the "Exam Scenarios" section
- The "In-Scope Topics" and "Out-of-Scope Topics" appendix lists
- The target-candidate emphasis on practical architectural judgment

The important nuance from the sample questions:
- Correct answers, scenario premises, explanations, and source references
  must be grounded in the provided study content.
- Distractors should usually also stay source-compatible, but the exam
  occasionally uses a plausible-looking non-existent flag/feature as a
  distractor pattern. That is acceptable only when it is clearly a wrong
  option, the explanation calls out that it is unsupported/not documented,
  and the candidate does not need outside knowledge to reject it.
"""

CRITERIA = [
    {
        "name": "source_grounding",
        "description": (
            "The stem premise, the correct answer, the explanation, and the "
            "`source_reference` must be directly supported by the provided "
            "`study_content`. Questions should test what the content actually "
            "teaches, not what the model knows from elsewhere. Distractors "
            "should usually remain source-compatible; a plausible-looking "
            "non-existent flag/feature is acceptable only as a limited exam "
            "style distractor when the explanation explicitly identifies it as "
            "unsupported or not documented."
        ),
        "anti_patterns": [
            "correct answer depends on facts not present in study_content",
            "explanation asserts behavior, thresholds, or APIs absent from study_content",
            "source_reference is generic hand-waving instead of a traceable quote or tight paraphrase",
            "distractors require outside product knowledge to eliminate",
            "multiple unsupported invented details appear across the batch",
        ],
    },
    {
        "name": "distractor_plausibility",
        "description": (
            "Distractors should look like choices a partially prepared ACCP "
            "candidate might reasonably select. They should mirror the sample "
            "exam's recurring patterns: prompt-only fix vs deterministic "
            "enforcement, over-engineered infrastructure vs proportionate fix, "
            "symptom treatment vs root cause, blaming the wrong stage in a "
            "pipeline, or a plausible but unsupported flag/feature."
        ),
        "anti_patterns": [
            "distractors are obviously absurd or joke answers",
            "distractors are mere paraphrases of the correct answer",
            "all distractors are weak in the same way",
            "the batch never uses exam-like tradeoff distractors",
        ],
    },
    {
        "name": "distractor_anti_patterns",
        "description": (
            "Every question must remain a clean single-best-answer multiple "
            "choice item. The reference exam is not tricky for its own sake; "
            "it differentiates based on architectural judgment."
        ),
        "anti_patterns": [
            "'all of the above' or 'none of the above'",
            "two answer choices are functionally equivalent",
            "more than one option could reasonably be marked correct",
            "double negatives or trick wording",
            "the correct answer is conspicuously longer or more specific than every distractor",
        ],
    },
    {
        "name": "blooms_mix_compliance",
        "description": (
            "Across each 5-question batch, the declared `bloom_level` values "
            "must be exactly 1 recall, 2 application, and 2 analysis. The "
            "labels must also match the actual cognitive demand. Recall asks "
            "for a factual identifier or configuration detail. Application "
            "asks what to do in a concrete situation. Analysis asks for root "
            "cause, tradeoff judgment, or best architecture under competing "
            "constraints."
        ),
        "anti_patterns": [
            "bloom counts differ from 1 recall / 2 application / 2 analysis",
            "a question is labeled recall but is really scenario analysis",
            "a question is labeled analysis but is just direct fact lookup",
            "all five questions sit at roughly the same cognitive level",
        ],
    },
    {
        "name": "scenario_realism",
        "description": (
            "Question framing should feel like the guide's sample exam: "
            "production incidents, rollout decisions, CI behavior, ambiguous "
            "tooling choices, extraction quality problems, or multi-agent "
            "coverage gaps. When a `scenario_hint` is provided in the test "
            "case, the batch should generally lean into it if the content fits. "
            "Numbers, file paths, tool names, and failure symptoms should make "
            "the scenario concrete without inventing unsupported facts."
        ),
        "anti_patterns": [
            "questions read like glossary flashcards rather than exam scenarios",
            "scenario label is present but the stem is purely abstract",
            "production detail is invented instead of anchored in the content",
            "the batch ignores an obvious canonical scenario fit",
        ],
    },
    {
        "name": "explanation_quality",
        "description": (
            "Explanations should teach. Each explanation should be 2-4 "
            "sentences, explain why the correct answer is right, and explicitly "
            "name the incorrect options by letter while stating why each is "
            "wrong or suboptimal. The best explanations sound like the sample "
            "exam guide: brief, specific, and diagnostic."
        ),
        "anti_patterns": [
            "explanation only praises the correct answer",
            "explanation does not mention each distractor by letter",
            "explanation merely restates the stem",
            "explanation contradicts the declared correct answer",
            "explanation is so short that it does not actually teach anything",
        ],
    },
    {
        "name": "domain_scope_fit",
        "description": (
            "Question topics must stay inside the ACCP scope: Agent SDK loops "
            "and subagents, Claude Code configuration and workflows, MCP tool "
            "design, structured output, few-shot prompting, evaluation loops, "
            "context management, escalation, provenance, and human review. "
            "Out-of-scope areas such as fine-tuning, embeddings, OAuth, cloud "
            "infrastructure, vision, streaming internals, pricing math, and "
            "model training should be rejected."
        ),
        "anti_patterns": [
            "question tests fine-tuning, RLHF, or model internals",
            "question tests embeddings or vector database plumbing",
            "question tests OAuth, API key rotation, quotas, or billing",
            "question leans on AWS/GCP/Azure configuration details",
            "question wanders into vision, computer use, or streaming implementation",
        ],
    },
    {
        "name": "format_and_style_compliance",
        "description": (
            "The output must be a single JSON object matching the requested "
            "schema. Keys and types must be correct. Within strings, the style "
            "should feel exam-ready: backticks around flags, tool names, and "
            "paths; bold used sparingly for decision phrases like **first step** "
            "or **most likely root cause**; scenario labels short and canonical."
        ),
        "anti_patterns": [
            "outer JSON wrapped in markdown fences",
            "missing required keys or wrong value types",
            "scenario uses the literal string 'null' instead of JSON null",
            "code identifiers are left as bare prose everywhere",
            "question or explanation strings contain markdown headers or noisy formatting",
        ],
    },
]


def format_criteria_for_prompt() -> str:
    """Render CRITERIA as XML-tagged text for the grader prompt."""
    lines = ["<criteria>"]
    for criterion in CRITERIA:
        lines.append(f'  <criterion name="{criterion["name"]}">')
        lines.append(f"    <description>{criterion['description']}</description>")
        lines.append("    <anti_patterns>")
        for anti_pattern in criterion["anti_patterns"]:
            lines.append(f"      - {anti_pattern}")
        lines.append("    </anti_patterns>")
        lines.append("  </criterion>")
    lines.append("</criteria>")
    return "\n".join(lines)


if __name__ == "__main__":
    print(f"CRITERIA has {len(CRITERIA)} dimensions:")
    for criterion in CRITERIA:
        print(f"  - {criterion['name']}")
    print()
    print(format_criteria_for_prompt())
