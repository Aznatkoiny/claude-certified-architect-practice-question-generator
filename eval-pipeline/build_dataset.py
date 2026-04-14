from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
EVAL_DIR = ROOT / "eval-pipeline"
DEFAULT_STUDY_GUIDE_ROOT = ROOT / "accp-study-guide"


def clip_words(text: str, max_words: int | None) -> str:
    if max_words is None:
        return text.strip()
    words = text.split()
    if len(words) <= max_words:
        return text.strip()
    return " ".join(words[:max_words]).strip() + "\n\n[Excerpt truncated for eval efficiency.]"


def resolve_study_guide_root(study_guide_root: Path | str | None = None) -> Path:
    if study_guide_root is None:
        return DEFAULT_STUDY_GUIDE_ROOT
    return Path(study_guide_root).expanduser().resolve()


def resolve_source_path(study_guide_root: Path, path: str) -> Path:
    prefix = "accp-study-guide/"
    if path.startswith(prefix):
        relative_path = path.removeprefix(prefix)
        return study_guide_root / relative_path
    return study_guide_root.parent / path


def extract_heading_block(
    study_guide_root: Path,
    path: str,
    *,
    heading_level: str,
    heading_contains: str,
    next_heading_contains: str | None = None,
    max_words: int | None = None,
) -> str:
    file_path = resolve_source_path(study_guide_root, path)
    lines = file_path.read_text().splitlines()

    start_index = None
    for index, line in enumerate(lines):
        if line.startswith(heading_level) and heading_contains in line:
            start_index = index
            break
    if start_index is None:
        raise ValueError(f"Could not find heading containing {heading_contains!r} in {path}")

    end_index = len(lines)
    for index in range(start_index + 1, len(lines)):
        line = lines[index]
        if not line.startswith(heading_level):
            continue
        if next_heading_contains is None or next_heading_contains in line:
            end_index = index
            break

    excerpt = "\n".join(lines[start_index:end_index]).strip()
    return clip_words(excerpt, max_words)


def extract_full(
    study_guide_root: Path,
    path: str,
    *,
    max_words: int | None = None,
) -> str:
    return clip_words(resolve_source_path(study_guide_root, path).read_text(), max_words)


def render_source_block(path: str, content: str) -> str:
    return f"## Source excerpt: `{path}`\n\n{content.strip()}"


def render_chunk(
    spec: dict[str, Any],
    *,
    study_guide_root: Path,
) -> dict[str, Any]:
    blocks = []
    source_files = []
    for segment in spec["segments"]:
        path = segment["path"]
        source_files.append(path)
        if segment.get("mode") == "full":
            content = extract_full(
                study_guide_root,
                path,
                max_words=segment.get("max_words"),
            )
        else:
            content = extract_heading_block(
                study_guide_root,
                path,
                heading_level=segment["heading_level"],
                heading_contains=segment["heading_contains"],
                next_heading_contains=segment.get("next_heading_contains"),
                max_words=segment.get("max_words"),
            )
        blocks.append(render_source_block(path, content))

    study_content = "\n\n---\n\n".join(blocks)
    return {
        "chunk_id": spec["chunk_id"],
        "domain": spec["domain"],
        "scenario_hint": spec.get("scenario_hint"),
        "focus": spec["focus"],
        "source_files": source_files,
        "study_content": study_content,
    }


DATASET_SPECS: list[dict[str, Any]] = [
    {
        "chunk_id": "customer_support_enforcement",
        "datasets": ["smoke", "full"],
        "domain": "Domain 1: Agentic Architecture & Orchestration",
        "scenario_hint": "Customer Support Resolution Agent",
        "focus": (
            "Programmatic enforcement, `PreToolUse` / `PostToolUse`, and "
            "escalation triggers for support-style agent workflows."
        ),
        "segments": [
            {
                "path": "accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md",
                "heading_level": "###",
                "heading_contains": "PreToolUse",
                "next_heading_contains": "PermissionRequest",
                "max_words": 700,
            },
            {
                "path": "accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md",
                "heading_level": "###",
                "heading_contains": "PostToolUse",
                "next_heading_contains": "PostToolUseFailure",
                "max_words": 260,
            },
            {
                "path": "accp-study-guide/domain-5-context-reliability/04-escalation-patterns.md",
                "mode": "full",
                "max_words": 600,
            },
        ],
    },
    {
        "chunk_id": "multi_agent_orchestration",
        "datasets": ["smoke", "full"],
        "domain": "Domain 1: Agentic Architecture & Orchestration",
        "scenario_hint": "Multi-Agent Research System",
        "focus": (
            "Coordinator-subagent orchestration, context isolation, tool "
            "restrictions, and source provenance in multi-agent systems."
        ),
        "segments": [
            {
                "path": "accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md",
                "heading_level": "##",
                "heading_contains": "Overview",
                "next_heading_contains": "Detecting subagent invocation",
                "max_words": 950,
            },
            {
                "path": "accp-study-guide/domain-5-context-reliability/05-information-provenance.md",
                "mode": "full",
                "max_words": 560,
            },
        ],
    },
    {
        "chunk_id": "tool_design_and_mcp",
        "datasets": ["smoke", "full"],
        "domain": "Domain 2: Tool Design & MCP Integration",
        "scenario_hint": "Developer Productivity with Claude",
        "focus": (
            "Tool descriptions, `allowedTools`, MCP server configuration, "
            "and structured tool error behavior."
        ),
        "segments": [
            {
                "path": "accp-study-guide/domain-2-tool-design-mcp/01-tool-interface-design.md",
                "heading_level": "##",
                "heading_contains": "Quick reference",
                "next_heading_contains": "Return images and resources",
                "max_words": 850,
            },
            {
                "path": "accp-study-guide/domain-2-tool-design-mcp/03-mcp-server-config.md",
                "heading_level": "##",
                "heading_contains": "Quickstart",
                "next_heading_contains": "Transport types",
                "max_words": 820,
            },
            {
                "path": "accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md",
                "mode": "full",
                "max_words": 760,
            },
        ],
    },
    {
        "chunk_id": "claude_code_workflows",
        "datasets": ["smoke", "full"],
        "domain": "Domain 3: Claude Code Configuration & Workflows",
        "scenario_hint": "Code Generation with Claude Code",
        "focus": (
            "Skills frontmatter, `context: fork`, `allowed-tools`, plan mode, "
            "and CLI usage patterns."
        ),
        "segments": [
            {
                "path": "accp-study-guide/domain-3-claude-code/03-skills.md",
                "heading_level": "##",
                "heading_contains": "Configure skills",
                "next_heading_contains": "Additional resources",
                "max_words": 980,
            },
            {
                "path": "accp-study-guide/domain-3-claude-code/04-plan-mode.md",
                "heading_level": "##",
                "heading_contains": "Use Plan Mode for safe code analysis",
                "next_heading_contains": "Work with tests",
                "max_words": 520,
            },
            {
                "path": "accp-study-guide/domain-3-claude-code/05-cli-flags.md",
                "heading_level": "##",
                "heading_contains": "CLI flags",
                "next_heading_contains": "See also",
                "max_words": 900,
            },
        ],
    },
    {
        "chunk_id": "structured_output_reliability",
        "datasets": ["smoke", "full"],
        "domain": "Domain 4: Prompt Engineering & Structured Output",
        "scenario_hint": "Structured Data Extraction",
        "focus": (
            "Few-shot prompting, JSON schema design, semantic validation, and "
            "confidence-aware extraction quality."
        ),
        "segments": [
            {
                "path": "accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md",
                "mode": "full",
                "max_words": 650,
            },
            {
                "path": "accp-study-guide/domain-4-prompt-engineering/03-few-shot-prompting.md",
                "mode": "full",
                "max_words": 720,
            },
            {
                "path": "accp-study-guide/domain-4-prompt-engineering/05-validation-retry-loops.md",
                "mode": "full",
                "max_words": 520,
            },
            {
                "path": "accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md",
                "mode": "full",
                "max_words": 720,
            },
        ],
    },
    {
        "chunk_id": "ci_cd_and_batching",
        "datasets": ["full"],
        "domain": "Domain 3: Claude Code Configuration & Workflows",
        "scenario_hint": "Claude Code for Continuous Integration",
        "focus": (
            "CI review workflows, GitHub Actions integration, prompt inputs, "
            "and when Message Batches are or are not appropriate."
        ),
        "segments": [
            {
                "path": "accp-study-guide/domain-3-claude-code/06-ci-cd-integration.md",
                "heading_level": "##",
                "heading_contains": "Why use Claude Code GitHub Actions?",
                "next_heading_contains": "CI costs",
                "max_words": 1200,
            },
            {
                "path": "accp-study-guide/domain-4-prompt-engineering/06-batch-processing.md",
                "mode": "full",
                "max_words": 380,
            },
        ],
    },
    {
        "chunk_id": "structured_output_tool_choice",
        "datasets": ["full"],
        "domain": "Domain 4: Prompt Engineering & Structured Output",
        "scenario_hint": "Structured Data Extraction",
        "focus": (
            "Tool-use structured outputs, strict schemas, `tool_choice`, and "
            "the difference between syntax guarantees and semantic accuracy."
        ),
        "segments": [
            {
                "path": "accp-study-guide/domain-4-prompt-engineering/01-tool-use-structured-output.md",
                "heading_level": "##",
                "heading_contains": "Why structured outputs?",
                "next_heading_contains": "Error handling",
                "max_words": 1150,
            },
            {
                "path": "accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md",
                "mode": "full",
                "max_words": 700,
            },
        ],
    },
    {
        "chunk_id": "developer_productivity_tools",
        "datasets": ["full"],
        "domain": "Domain 2: Tool Design & MCP Integration",
        "scenario_hint": "Developer Productivity with Claude",
        "focus": (
            "Using `Grep`, `Glob`, `Read`, `Write`, and `Edit` effectively, "
            "plus plan-mode exploration and context discipline."
        ),
        "segments": [
            {
                "path": "accp-study-guide/domain-2-tool-design-mcp/05-built-in-tools.md",
                "mode": "full",
                "max_words": 720,
            },
            {
                "path": "accp-study-guide/domain-3-claude-code/04-plan-mode.md",
                "heading_level": "##",
                "heading_contains": "Use Plan Mode for safe code analysis",
                "next_heading_contains": "Work with tests",
                "max_words": 520,
            },
            {
                "path": "accp-study-guide/domain-5-context-reliability/01-context-window-management.md",
                "heading_level": "###",
                "heading_contains": "Long context prompting",
                "next_heading_contains": "Model self-knowledge",
                "max_words": 430,
            },
        ],
    },
    {
        "chunk_id": "human_review_and_confidence",
        "datasets": ["full"],
        "domain": "Domain 5: Context Management & Reliability",
        "scenario_hint": "Structured Data Extraction",
        "focus": (
            "Field-level confidence, calibrated routing, segment-aware "
            "measurement, audit sampling, and review-tier design."
        ),
        "segments": [
            {
                "path": "accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md",
                "mode": "full",
                "max_words": 700,
            },
            {
                "path": "accp-study-guide/domain-5-context-reliability/03-human-review-workflows.md",
                "mode": "full",
                "max_words": 760,
            },
        ],
    },
    {
        "chunk_id": "multi_agent_failure_recovery",
        "datasets": ["full"],
        "domain": "Domain 1: Agentic Architecture & Orchestration",
        "scenario_hint": "Multi-Agent Research System",
        "focus": (
            "Coordinator responsibility for failures, structured tool errors, "
            "local recovery, and preserving attribution through synthesis."
        ),
        "segments": [
            {
                "path": "accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md",
                "heading_level": "##",
                "heading_contains": "Overview",
                "next_heading_contains": "Detecting subagent invocation",
                "max_words": 900,
            },
            {
                "path": "accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md",
                "mode": "full",
                "max_words": 760,
            },
            {
                "path": "accp-study-guide/domain-5-context-reliability/05-information-provenance.md",
                "mode": "full",
                "max_words": 520,
            },
        ],
    },
]


def build_dataset(
    kind: str,
    *,
    study_guide_root: Path | str | None = None,
) -> list[dict[str, Any]]:
    root = resolve_study_guide_root(study_guide_root)
    return [
        render_chunk(spec, study_guide_root=root)
        for spec in DATASET_SPECS
        if kind in spec["datasets"]
    ]


def main() -> None:
    smoke = build_dataset("smoke")
    full = build_dataset("full")

    (EVAL_DIR / "dataset_smoke.json").write_text(json.dumps(smoke, indent=2))
    (EVAL_DIR / "dataset_full.json").write_text(json.dumps(full, indent=2))
    (EVAL_DIR / "dataset.json").write_text(json.dumps(full, indent=2))

    print(f"Wrote dataset_smoke.json ({len(smoke)} chunks)")
    print(f"Wrote dataset_full.json ({len(full)} chunks)")
    print(f"Wrote dataset.json ({len(full)} chunks, compatibility alias)")


if __name__ == "__main__":
    main()
