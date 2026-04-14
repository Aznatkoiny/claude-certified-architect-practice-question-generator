"""ACCP exam study-guide scraper.

Fetches Anthropic docs / MCP docs / blog posts and routes the main content into
topic-organized markdown files under ./accp-study-guide/, grouped by the 5
domains of the Claude Certified Architect - Foundations exam.

Usage:  uv run python scrape_accp.py
"""

from __future__ import annotations

import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

import httpx
from bs4 import BeautifulSoup, Tag
from markdownify import markdownify as md_convert

OUTPUT = Path("accp-study-guide")
REQUEST_DELAY_SECONDS = 2.0
MIN_BODY_CHARS = 200
USER_AGENT = "ACCP-Study-Scraper/1.0 (personal study use)"

DOMAIN_TITLES = {
    "domain-1-agentic-architecture": "Domain 1: Agentic Architecture & Orchestration",
    "domain-2-tool-design-mcp": "Domain 2: Tool Design & MCP Integration",
    "domain-3-claude-code": "Domain 3: Claude Code Configuration & Workflows",
    "domain-4-prompt-engineering": "Domain 4: Prompt Engineering & Structured Output",
    "domain-5-context-reliability": "Domain 5: Context Management & Reliability",
    "appendix": "Appendix",
}

DOMAIN_WEIGHTS = {
    "domain-1-agentic-architecture": "27%",
    "domain-2-tool-design-mcp": "18%",
    "domain-3-claude-code": "20%",
    "domain-4-prompt-engineering": "20%",
    "domain-5-context-reliability": "15%",
}

TOPIC_TITLES: dict[str, str] = {
    # Domain 1
    "domain-1-agentic-architecture/01-agentic-loops.md": "Agentic Loops: stop_reason, tool_use lifecycle, loop control flow",
    "domain-1-agentic-architecture/02-multi-agent-orchestration.md": "Multi-Agent Orchestration: coordinator-subagent, hub-and-spoke, Task tool",
    "domain-1-agentic-architecture/03-subagent-context-passing.md": "Subagent Context Passing: explicit context, allowedTools, AgentDefinition",
    "domain-1-agentic-architecture/04-hooks-and-enforcement.md": "Hooks & Enforcement: PostToolUse, tool-call interception, programmatic prerequisites",
    "domain-1-agentic-architecture/05-task-decomposition.md": "Task Decomposition: prompt chaining vs dynamic decomposition",
    "domain-1-agentic-architecture/06-session-management.md": "Session Management: --resume, fork_session, named sessions",
    # Domain 2
    "domain-2-tool-design-mcp/01-tool-interface-design.md": "Tool Interface Design: descriptions, splitting vs consolidating, naming",
    "domain-2-tool-design-mcp/02-mcp-tools-vs-resources.md": "MCP Tools vs Resources: when to use which, description quality",
    "domain-2-tool-design-mcp/03-mcp-server-config.md": "MCP Server Configuration: .mcp.json, env var expansion, project vs user scope",
    "domain-2-tool-design-mcp/04-error-handling.md": "Error Handling: isError flag, transient vs business vs permission errors",
    "domain-2-tool-design-mcp/05-built-in-tools.md": "Built-in Tools: Read, Write, Edit, Bash, Grep, Glob",
    # Domain 3
    "domain-3-claude-code/01-claude-md-hierarchy.md": "CLAUDE.md Hierarchy: user / project / directory, @import",
    "domain-3-claude-code/02-rules-and-commands.md": "Rules & Slash Commands: .claude/rules/, .claude/commands/, frontmatter",
    "domain-3-claude-code/03-skills.md": "Agent Skills: SKILL.md frontmatter, context:fork, allowed-tools",
    "domain-3-claude-code/04-plan-mode.md": "Plan Mode: plan mode vs direct execution, complexity assessment",
    "domain-3-claude-code/05-cli-flags.md": "CLI Flags: -p/--print, --output-format json, --json-schema for CI",
    "domain-3-claude-code/06-ci-cd-integration.md": "CI/CD Integration: automated code review, test generation, PR feedback",
    # Domain 4
    "domain-4-prompt-engineering/01-tool-use-structured-output.md": "Tool Use for Structured Output: JSON schemas, tool_choice, nullable fields",
    "domain-4-prompt-engineering/02-json-schema-design.md": "JSON Schema Design: required vs optional, enums, 'other'+detail, strict mode",
    "domain-4-prompt-engineering/03-few-shot-prompting.md": "Few-Shot Prompting: ambiguous scenarios, format demonstration",
    "domain-4-prompt-engineering/04-prompt-chaining.md": "Prompt Chaining: sequential decomposition, multi-pass review",
    "domain-4-prompt-engineering/05-validation-retry-loops.md": "Validation & Retry Loops: Pydantic, semantic validation, retries",
    "domain-4-prompt-engineering/06-batch-processing.md": "Batch Processing: Message Batches API, custom_id, 24hr window",
    # Domain 5
    "domain-5-context-reliability/01-context-window-management.md": "Context Window Management: token budgets, lost-in-the-middle, progressive summarization",
    "domain-5-context-reliability/02-confidence-scoring.md": "Confidence Scoring: field-level confidence, calibration, stratified sampling",
    "domain-5-context-reliability/03-human-review-workflows.md": "Human Review Workflows: confidence-based routing, accuracy segmentation",
    "domain-5-context-reliability/04-escalation-patterns.md": "Escalation Patterns: when to escalate vs resolve, policy gaps",
    "domain-5-context-reliability/05-information-provenance.md": "Information Provenance: claim-source mappings, conflict annotation, coverage gaps",
}

# URL -> list of target relative paths under OUTPUT.
URL_MAP: list[tuple[str, list[str]]] = [
    # --- Tier 1: docs.anthropic.com ---
    (
        "https://docs.anthropic.com/en/docs/build-with-claude/tool-use/overview",
        [
            "domain-2-tool-design-mcp/01-tool-interface-design.md",
            "domain-4-prompt-engineering/01-tool-use-structured-output.md",
        ],
    ),
    (
        "https://docs.anthropic.com/en/docs/build-with-claude/tool-use/define-tools",
        ["domain-2-tool-design-mcp/01-tool-interface-design.md"],
    ),
    (
        "https://docs.anthropic.com/en/docs/build-with-claude/tool-use/handle-tool-calls",
        ["domain-1-agentic-architecture/01-agentic-loops.md"],
    ),
    (
        "https://docs.anthropic.com/en/docs/build-with-claude/tool-use/strict-tool-use",
        ["domain-4-prompt-engineering/02-json-schema-design.md"],
    ),
    (
        "https://docs.anthropic.com/en/docs/build-with-claude/batch-processing",
        ["domain-4-prompt-engineering/06-batch-processing.md"],
    ),
    (
        "https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview",
        ["domain-4-prompt-engineering/01-tool-use-structured-output.md"],
    ),
    (
        "https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/chain-prompts",
        ["domain-4-prompt-engineering/04-prompt-chaining.md"],
    ),
    (
        "https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/use-examples",
        ["domain-4-prompt-engineering/03-few-shot-prompting.md"],
    ),
    (
        "https://docs.anthropic.com/en/docs/build-with-claude/reduce-hallucinations",
        [
            "domain-5-context-reliability/02-confidence-scoring.md",
            "domain-5-context-reliability/05-information-provenance.md",
        ],
    ),
    # --- Tier 1: platform.claude.com (Agent SDK) ---
    (
        "https://platform.claude.com/docs/en/agent-sdk/overview",
        ["domain-1-agentic-architecture/01-agentic-loops.md"],
    ),
    (
        "https://platform.claude.com/docs/en/agent-sdk/mcp",
        ["domain-2-tool-design-mcp/03-mcp-server-config.md"],
    ),
    (
        "https://platform.claude.com/docs/en/agent-sdk/hooks",
        ["domain-1-agentic-architecture/04-hooks-and-enforcement.md"],
    ),
    (
        "https://platform.claude.com/docs/en/agent-sdk/subagents",
        [
            "domain-1-agentic-architecture/02-multi-agent-orchestration.md",
            "domain-1-agentic-architecture/03-subagent-context-passing.md",
        ],
    ),
    (
        "https://platform.claude.com/docs/en/agent-sdk/custom-tools",
        ["domain-2-tool-design-mcp/01-tool-interface-design.md"],
    ),
    (
        "https://platform.claude.com/docs/en/agent-sdk/structured-outputs",
        ["domain-4-prompt-engineering/01-tool-use-structured-output.md"],
    ),
    # --- Tier 1: code.claude.com (Claude Code) ---
    (
        "https://code.claude.com/docs/en/overview",
        ["domain-3-claude-code/01-claude-md-hierarchy.md"],
    ),
    (
        "https://code.claude.com/docs/en/settings",
        ["domain-3-claude-code/01-claude-md-hierarchy.md"],
    ),
    (
        "https://code.claude.com/docs/en/memory",
        ["domain-3-claude-code/01-claude-md-hierarchy.md"],
    ),
    (
        "https://code.claude.com/docs/en/github-actions",
        ["domain-3-claude-code/06-ci-cd-integration.md"],
    ),
    (
        "https://code.claude.com/docs/en/gitlab-ci-cd",
        ["domain-3-claude-code/06-ci-cd-integration.md"],
    ),
    (
        "https://code.claude.com/docs/en/common-workflows",
        [
            "domain-3-claude-code/04-plan-mode.md",
            "domain-3-claude-code/02-rules-and-commands.md",
            "domain-1-agentic-architecture/06-session-management.md",
        ],
    ),
    (
        "https://code.claude.com/docs/en/skills",
        ["domain-3-claude-code/03-skills.md"],
    ),
    (
        "https://code.claude.com/docs/en/sub-agents",
        ["domain-1-agentic-architecture/02-multi-agent-orchestration.md"],
    ),
    (
        "https://code.claude.com/docs/en/hooks",
        ["domain-1-agentic-architecture/04-hooks-and-enforcement.md"],
    ),
    (
        "https://code.claude.com/docs/en/cli-reference",
        ["domain-3-claude-code/05-cli-flags.md"],
    ),
    # --- Tier 1: MCP spec ---
    (
        "https://modelcontextprotocol.io/docs/concepts/tools",
        [
            "domain-2-tool-design-mcp/01-tool-interface-design.md",
            "domain-2-tool-design-mcp/04-error-handling.md",
        ],
    ),
    (
        "https://modelcontextprotocol.io/docs/concepts/resources",
        ["domain-2-tool-design-mcp/02-mcp-tools-vs-resources.md"],
    ),
    # --- Tier 2: blog posts ---
    (
        "https://www.anthropic.com/engineering/building-agents-with-the-claude-agent-sdk",
        [
            "domain-1-agentic-architecture/01-agentic-loops.md",
            "domain-1-agentic-architecture/05-task-decomposition.md",
        ],
    ),
    (
        "https://www.anthropic.com/research/building-effective-agents",
        ["domain-1-agentic-architecture/05-task-decomposition.md"],
    ),
    (
        "https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/be-clear-and-direct",
        ["domain-4-prompt-engineering/01-tool-use-structured-output.md"],
    ),
    (
        "https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/long-context-tips",
        ["domain-5-context-reliability/01-context-window-management.md"],
    ),
]


UNWANTED_TAGS = ("nav", "footer", "header", "script", "style", "aside", "noscript", "form")
UNWANTED_PATTERN = re.compile(
    r"\b(toc|table-of-contents|sidebar|cookie|consent|breadcrumb|skip-link|pagination|edit-page|feedback-widget|banner|announcement)\b",
    re.IGNORECASE,
)


def fetch(url: str, client: httpx.Client) -> str:
    response = client.get(url, timeout=30, follow_redirects=True)
    response.raise_for_status()
    return response.text


def _drop_unwanted(soup: BeautifulSoup) -> None:
    for tag_name in UNWANTED_TAGS:
        for el in soup.find_all(tag_name):
            el.decompose()
    for el in list(soup.find_all(True)):
        attrs = el.attrs or {}
        blob_parts: list[str] = []
        cls = attrs.get("class")
        if cls:
            blob_parts.append(" ".join(cls) if isinstance(cls, list) else str(cls))
        for key in ("id", "role", "aria-label"):
            val = attrs.get(key)
            if val:
                blob_parts.append(str(val))
        blob = " ".join(blob_parts)
        if blob and UNWANTED_PATTERN.search(blob):
            el.decompose()


def _pick_largest_div(soup: BeautifulSoup) -> Tag | None:
    candidates = soup.find_all("div")
    best: Tag | None = None
    best_score = 0
    for div in candidates:
        paragraphs = div.find_all("p", recursive=True)
        score = sum(len(p.get_text(" ", strip=True)) for p in paragraphs)
        if score > best_score:
            best_score = score
            best = div
    return best if best_score > 400 else None


MIN_CONTAINER_CHARS = 800


def extract_main(html: str, url: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    _drop_unwanted(soup)

    candidates: list[Tag | None] = [
        soup.find("main"),
        soup.find("article"),
        soup.find(attrs={"role": "main"}),
        soup.find("div", class_=re.compile(r"\bprose\b")),
        soup.find("div", class_=re.compile(r"\b(content|docs-content|markdown|mdx)\b", re.I)),
    ]
    main = next((c for c in candidates if c is not None), None)
    if main is not None and len(main.get_text(" ", strip=True)) < MIN_CONTAINER_CHARS:
        fallback = _pick_largest_div(soup)
        if fallback is not None and len(fallback.get_text(" ", strip=True)) > len(
            main.get_text(" ", strip=True)
        ):
            main = fallback
    if main is None:
        main = _pick_largest_div(soup)
    if main is None:
        main = soup.body or soup
    return str(main)


def to_markdown(html_fragment: str) -> str:
    text = md_convert(
        html_fragment,
        heading_style="ATX",
        bullets="-",
        strip=["script", "style"],
    )
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def plain_text_len(html_fragment: str) -> int:
    return len(BeautifulSoup(html_fragment, "html.parser").get_text(" ", strip=True))


def _target_domain_key(target_rel: str) -> str:
    return target_rel.split("/", 1)[0]


def _domain_title(target_rel: str) -> str:
    return DOMAIN_TITLES.get(_target_domain_key(target_rel), "ACCP Study Guide")


def _topic_title(target_rel: str) -> str:
    return TOPIC_TITLES.get(target_rel, Path(target_rel).stem.replace("-", " ").title())


def write_topic_file(path: Path, entries: list[tuple[str, str]], timestamp: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    rel = path.relative_to(OUTPUT).as_posix()
    title = _topic_title(rel)
    domain = _domain_title(rel)
    sources_block = "\n".join(f"> - {u}" for u, _ in entries)
    header = (
        f"# {title}\n"
        f"> ACCP Exam Domain: {domain}\n"
        f"> Sources:\n"
        f"{sources_block}\n"
        f"> Scraped: {timestamp}\n\n"
        f"---\n"
    )
    sections = []
    for url, content in entries:
        sections.append(f"\n## Source: {url}\n\n{content}\n")
    path.write_text(header + "\n".join(sections), encoding="utf-8")


def build_stubs_for_missing(log: list[dict], timestamp: str) -> list[str]:
    """Create placeholder files for any topic in TOPIC_TITLES that has no content
    (either because all mapped URLs failed, or no URL was ever mapped to it).
    Returns the list of stub paths created."""
    url_by_target: dict[str, list[str]] = {}
    failures_by_url: dict[str, str] = {}
    successes: set[str] = set()
    for url, targets in URL_MAP:
        for t in targets:
            url_by_target.setdefault(t, []).append(url)
    for entry in log:
        if entry["status"] == "ok":
            successes.add(entry["url"])
        else:
            failures_by_url[entry["url"]] = entry.get("error", "unknown")

    stubs_created: list[str] = []
    for topic_rel in TOPIC_TITLES:
        path = OUTPUT / topic_rel
        if path.exists():
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        intended = url_by_target.get(topic_rel, [])
        title = _topic_title(topic_rel)
        domain = _domain_title(topic_rel)
        lines = [
            f"# {title}",
            f"> ACCP Exam Domain: {domain}",
            f"> Status: **STUB - NO SCRAPED CONTENT**",
            f"> Generated: {timestamp}",
            "",
            "---",
            "",
            "This file has no scraped content. Possible reasons:",
            "",
        ]
        if intended:
            lines.append("### Intended sources (scrape failed or page is SPA-rendered)")
            lines.append("")
            for u in intended:
                err = failures_by_url.get(u, "n/a")
                status = "FAILED" if u in failures_by_url else "unknown"
                lines.append(f"- `{u}` - {status}")
                if u in failures_by_url:
                    lines.append(f"  - error: `{err}`")
        else:
            lines.append("### No source URLs were mapped to this topic")
            lines.append("")
            lines.append(
                "This is an exam concept without a single canonical public doc page. "
                "Fill in from your own notes, Anthropic Academy modules, or by combining "
                "content from related topic files in this domain."
            )
        lines.append("")
        lines.append("### How to fill this in")
        lines.append("")
        lines.append(
            "- Use the Claude Code `WebFetch` tool on the URLs above (it handles SPA rendering)"
        )
        lines.append("- Or copy relevant sections from sibling files in this domain")
        lines.append("- Or reference your own local exam-guide task statements")
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        stubs_created.append(topic_rel)
    return stubs_created


def build_domain_summary(domain_dir: Path) -> None:
    md_files = sorted(p for p in domain_dir.glob("*.md") if p.name != "_summary.md")
    if not md_files:
        return
    lines: list[str] = [
        f"# {DOMAIN_TITLES.get(domain_dir.name, domain_dir.name)} - Quick Reference",
        "",
        "> Mechanical outline of headings and key terms extracted from the files in this folder.",
        "> This is NOT an LLM-generated summary; it is a heading index for fast lookup.",
        "",
    ]
    for md_file in md_files:
        text = md_file.read_text(encoding="utf-8")
        lines.append(f"## {md_file.name}")
        lines.append("")
        headings = re.findall(r"^(#{2,4})\s+(.+)$", text, flags=re.MULTILINE)
        seen: set[str] = set()
        for hashes, heading_text in headings:
            heading_text = heading_text.strip()
            if heading_text.lower().startswith("source:"):
                continue
            if heading_text in seen:
                continue
            seen.add(heading_text)
            indent = "  " * (len(hashes) - 2)
            lines.append(f"{indent}- {heading_text}")
        bold_terms = set(re.findall(r"\*\*([^*\n]{2,60})\*\*", text))
        if bold_terms:
            lines.append("")
            lines.append("  **Key terms:** " + ", ".join(sorted(bold_terms)[:25]))
        lines.append("")
    (domain_dir / "_summary.md").write_text("\n".join(lines), encoding="utf-8")


def build_readme(log: list[dict], timestamp: str) -> None:
    lines: list[str] = [
        "# ACCP Study Guide",
        "",
        f"Generated by `scrape_accp.py` on {timestamp}.",
        "",
        "Local reference material for the **Claude Certified Architect - Foundations** exam, "
        "scraped from Anthropic's public documentation, Agent SDK / Claude Code docs, "
        "Model Context Protocol spec, and engineering blog posts.",
        "",
        "## Domain Weights",
        "",
        "| Domain | Weight |",
        "| --- | --- |",
    ]
    for key, title in DOMAIN_TITLES.items():
        if key == "appendix":
            continue
        lines.append(f"| {title} | {DOMAIN_WEIGHTS.get(key, '-')} |")
    lines.append("")
    lines.append("## Files")
    lines.append("")
    for domain_key, domain_title in DOMAIN_TITLES.items():
        domain_dir = OUTPUT / domain_key
        if not domain_dir.exists():
            continue
        lines.append(f"### {domain_title}")
        lines.append("")
        for md_file in sorted(domain_dir.glob("*.md")):
            rel = md_file.relative_to(OUTPUT).as_posix()
            label = TOPIC_TITLES.get(rel, md_file.stem.replace("-", " ").title())
            lines.append(f"- [{label}]({rel})")
        lines.append("")
    lines.append("## Scrape Status")
    lines.append("")
    ok_count = sum(1 for e in log if e["status"] == "ok")
    lines.append(f"**{ok_count}/{len(log)} URLs scraped successfully.**")
    lines.append("")
    lines.append("| Status | URL | Notes |")
    lines.append("| --- | --- | --- |")
    for entry in log:
        icon = "✓" if entry["status"] == "ok" else "✗"
        note = ""
        if entry["status"] == "ok":
            targets = entry.get("targets", [])
            note = f"→ {len(targets)} file(s)"
        else:
            note = entry.get("error", "")[:120]
        lines.append(f"| {icon} | {entry['url']} | {note} |")
    lines.append("")
    (OUTPUT / "README.md").write_text("\n".join(lines), encoding="utf-8")


def build_appendix(log: list[dict], timestamp: str) -> None:
    appendix_dir = OUTPUT / "appendix"
    appendix_dir.mkdir(parents=True, exist_ok=True)
    sample_q_text = (
        "# Sample Questions\n\n"
        "Official exam-guide sample questions are treated as local reference "
        "material and are not redistributed by this repo.\n"
    )
    (appendix_dir / "sample-questions.md").write_text(sample_q_text, encoding="utf-8")

    glossary = (
        "# Key Terms Glossary\n\n"
        f"> Placeholder generated {timestamp}.\n\n"
        "Scraped documentation alone does not produce clean term-definition pairs. "
        "Populate this file manually or with an LLM pass over the domain files.\n\n"
        "Candidate terms (auto-collected from bolded text in scraped content):\n\n"
    )
    terms: set[str] = set()
    for domain_key in DOMAIN_TITLES:
        if domain_key == "appendix":
            continue
        domain_dir = OUTPUT / domain_key
        if not domain_dir.exists():
            continue
        for md_file in domain_dir.glob("*.md"):
            if md_file.name == "_summary.md":
                continue
            text = md_file.read_text(encoding="utf-8")
            for match in re.findall(r"\*\*([^*\n]{2,60})\*\*", text):
                if re.search(r"[a-zA-Z]", match):
                    terms.add(match.strip())
    for term in sorted(terms)[:200]:
        glossary += f"- **{term}**\n"
    (appendix_dir / "key-terms-glossary.md").write_text(glossary, encoding="utf-8")


def main() -> None:
    OUTPUT.mkdir(exist_ok=True)
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    log: list[dict] = []
    content_by_target: dict[Path, list[tuple[str, str]]] = {}

    headers = {"User-Agent": USER_AGENT, "Accept": "text/html,application/xhtml+xml"}
    with httpx.Client(headers=headers) as client:
        for index, (url, targets) in enumerate(URL_MAP):
            print(f"[{index + 1}/{len(URL_MAP)}] {url}")
            try:
                html = fetch(url, client)
                body_html = extract_main(html, url)
                if plain_text_len(body_html) < MIN_BODY_CHARS:
                    raise ValueError(
                        f"extracted body too short ({plain_text_len(body_html)} chars) "
                        "- likely SPA/JS-rendered"
                    )
                markdown = to_markdown(body_html)
                for target in targets:
                    content_by_target.setdefault(OUTPUT / target, []).append((url, markdown))
                log.append({"url": url, "status": "ok", "targets": targets})
                print(f"    ok - {len(markdown)} chars -> {len(targets)} file(s)")
            except Exception as exc:
                log.append({"url": url, "status": "fail", "error": repr(exc)})
                print(f"    FAIL: {exc}")
            if index < len(URL_MAP) - 1:
                time.sleep(REQUEST_DELAY_SECONDS)

    for target_path, entries in content_by_target.items():
        write_topic_file(target_path, entries, timestamp)

    stubs = build_stubs_for_missing(log, timestamp)
    if stubs:
        print(f"\nCreated {len(stubs)} stub file(s) for missing topics:")
        for s_ in stubs:
            print(f"  - {s_}")

    for domain_dir in sorted(OUTPUT.glob("domain-*")):
        if domain_dir.is_dir():
            build_domain_summary(domain_dir)

    build_appendix(log, timestamp)
    build_readme(log, timestamp)
    (OUTPUT / "_scrape_log.json").write_text(json.dumps(log, indent=2), encoding="utf-8")

    ok = sum(1 for e in log if e["status"] == "ok")
    print(f"\nDone. {ok}/{len(log)} URLs scraped. Output -> {OUTPUT}/")


if __name__ == "__main__":
    main()
