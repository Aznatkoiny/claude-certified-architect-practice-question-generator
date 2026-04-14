# ACCP Study Bank

- Generated at: `2026-04-13T23:27:07`
- Study guide root: `accp-study-guide` (local corpus, not distributed)
- Dataset kind: `full`
- Variants per chunk: `2`
- Generator model: `claude-sonnet-4-6`
- Temperature: `0.6`
- Accepted questions: `100`
- Dropped duplicate questions: `4`

## Questions

### Domain 1: Agentic Architecture & Orchestration

#### customer_support_enforcement

ACCP-001. According to the escalation pattern guidelines, which of the following is explicitly identified as **not** a valid escalation trigger on its own?
A. A customer explicitly requesting to speak with a human agent
B. A policy gap where the customer's situation is adjacent to but not covered by existing policy
C. A complex case that the agent has the capability to resolve
D. Tools failing repeatedly such that no usable information can be produced

ACCP-002. A customer support agent is processing a refund request. When it calls `lookup_customer` with the customer's email, the tool returns three possible matching records. What is the **best approach** for the agent to take next?
A. Select the most recently active customer record to minimize resolution time
B. Escalate immediately to a human agent because the ambiguity constitutes a policy gap
C. Ask the customer for an additional identifier such as the last four digits of their card or their order number
D. Pick the record with the highest number of prior orders as the most statistically likely match

ACCP-003. An architect is designing a support agent that must block any `Write` tool call whose `file_path` targets a protected billing directory before the file is created. Which hook and decision control combination **most directly** enforces this requirement?
A. A `PostToolUse` hook that returns `decision: "block"` after inspecting `tool_response.filePath`
B. A `PreToolUse` hook that returns `decision: "block"` after inspecting `tool_input.file_path`
C. A `PostToolUse` hook that returns `additionalContext` instructing Claude not to write to that directory
D. A `PreToolUse` hook that returns `additionalContext` asking Claude to reconsider the file path

ACCP-004. A support agent is configured to escalate to a human whenever its internal confidence score drops below 0.6. During a post-deployment review, the team finds that the agent is frequently escalating calmly phrased policy-gap cases at high confidence scores, while routing some low-confidence cases it handles correctly to humans unnecessarily. What is the **most likely root cause** of both failure modes?
A. The `PostToolUse` hook is not returning `additionalContext` to update the agent's confidence after each tool call
B. The system prompt lacks few-shot examples demonstrating when escalation should and should not fire
C. Escalation is wired to a confidence threshold rather than explicit policy-based triggers, making it an unreliable proxy
D. The agent is not honoring explicit human-agent requests because it attempts resolution first

ACCP-005. A support agent receives a message from a frustrated customer who says: 'This is ridiculous — I want to talk to a real person right now.' The agent's current behavior is to acknowledge the frustration, explain it can resolve the issue, and attempt a resolution before offering escalation. A second customer sends a message that reads: 'I'm a bit annoyed, but can you just help me with my refund?' The agent escalates this second customer immediately. Which assessment of the agent's behavior is **most accurate**?
A. Both behaviors are correct: explicit frustration always triggers escalation, and calm requests for help should be resolved directly
B. The first behavior is incorrect and the second is correct: explicit human-agent requests must be honored immediately, and calm frustration without an explicit request should be resolved
C. Both behaviors are incorrect: all frustrated customers should be escalated to avoid further friction regardless of whether they explicitly request a human
D. The first behavior is correct and the second is incorrect: agents should always attempt resolution before escalating, even when a human is explicitly requested

ACCP-006. According to the ACCP study material, which of the following is identified as one of the three escalation triggers that 'actually matter' in a customer support agent?
A. The customer's sentiment score drops below a configured threshold
B. The case involves more than three tool calls without resolution
C. The agent encounters a policy gap or a case the policy covers only partially
D. The case is classified as high complexity by the routing model

ACCP-007. A customer support agent is processing a refund request. When it calls `lookup_customer` with the customer's email, the tool returns three possible account matches. What is the **best approach** for the agent to take next?
A. Select the most recently active account, since it is the most likely match
B. Escalate to a human agent because the ambiguity makes autonomous resolution impossible
C. Ask the customer to provide an additional identifier such as the last four digits of their card or their order number
D. Attempt the refund on all three accounts and reverse the incorrect ones afterward

ACCP-008. A customer support agent is configured with a `PreToolUse` hook that inspects every tool call before execution. The team wants the hook to prevent the agent from calling a sensitive internal `delete_account` MCP tool without a supervisor approval token present in the tool input. Which `PreToolUse` decision output **most effectively** enforces this requirement?
A. Return `decision: "block"` with a `reason` explaining that the approval token is missing
B. Return `additionalContext` instructing Claude to check for the token before proceeding
C. Allow the call to proceed and use a `PostToolUse` hook to reverse the deletion if the token was absent
D. Add a note to the system prompt asking Claude to verify the approval token before calling `delete_account`

ACCP-009. A customer contacts support and says, 'I'm really frustrated — just connect me with a real person.' The support agent instead responds, 'I understand your frustration. Let me pull up your account and see what I can do.' The customer repeats, 'No, I want a human.' What is the **root cause** of the agent's failure in this interaction?
A. The agent lacked access to the escalation tool required to transfer the call
B. The agent's escalation logic was wired to sentiment rather than explicit request triggers
C. The escalation criteria in the system prompt did not include a policy-gap trigger
D. The agent correctly attempted resolution first and should only escalate after the second request

ACCP-010. A support engineering team reviews incidents and finds that their agent frequently escalates cases where the customer's policy question is adjacent to but not explicitly covered by the documented policy — for example, the policy covers price matching on the company's own site but is silent on competitor price matching. The team proposes fixing this by raising the agent's confidence threshold so it only escalates when confidence is below 0.4. What is the **most likely consequence** of this change?
A. The agent will correctly resolve more policy-gap cases because higher confidence correlates with correct policy interpretation
B. The agent will begin extrapolating policy in gap cases, creating unofficial precedent the business may not want
C. The agent will escalate fewer cases overall, reducing human workload without increasing error rates
D. The change will have no effect because confidence scores are not used in escalation routing

#### multi_agent_orchestration

ACCP-011. In the Claude Agent SDK, what is the **primary purpose** of the `description` field in an `AgentDefinition`?
A. It defines the subagent's system prompt and behavioral constraints during execution.
B. It tells Claude when to invoke the subagent by explaining what tasks it handles.
C. It restricts which tools the subagent is allowed to call at runtime.
D. It specifies the model variant the subagent should use instead of the parent's default.

ACCP-012. A multi-agent research system uses a `literature-scanner` subagent to read dozens of academic papers and return findings to a coordinator. After several runs, the coordinator's context window is growing too large because it accumulates every file the subagent reads. Which architectural change would **most directly** fix this problem?
A. Add `Bash` to the `literature-scanner` subagent's `tools` array so it can compress files before returning them.
B. Rely on context isolation: the subagent's intermediate tool calls stay inside its own conversation and only its final message returns to the coordinator.
C. Include `Agent` in the subagent's `tools` array so it can spawn its own sub-subagents to handle individual papers.
D. Switch the subagent from a programmatic definition to a filesystem-based definition in `.claude/agents/` to reduce memory overhead.

ACCP-013. A research coordinator subagent needs to pass a specific file path and a prior error message to a `data-validator` subagent it is about to invoke. Where should the coordinator place this information so the subagent reliably receives it?
A. In the `AgentDefinition.prompt` field so the subagent's system prompt contains the file path and error context.
B. In the Agent tool's prompt string, since that is the only channel from parent to subagent.
C. In the parent's conversation history, because subagents inherit the parent's prior tool results.
D. In a shared `memory` field set to `'project'` scope so both agents can read the same state.

ACCP-014. A multi-agent research pipeline has three subagents each returning prose summaries of their findings. The coordinator then asks a synthesis agent to combine these summaries into a final report. Analysts later discover the report contains contradictory statistics with no indication of which source each came from. What is the **most likely root cause** of this failure?
A. The subagents were given `Grep` and `Read` tools instead of `Bash`, preventing them from fetching authoritative source metadata.
B. The coordinator's context window was too small to hold all three summaries simultaneously, causing truncation.
C. Summarization steps stripped claim-source mappings before synthesis, so the synthesis agent had no attribution data to preserve or flag as conflicting.
D. The synthesis agent was defined as a filesystem-based subagent rather than a programmatic one, which does not support structured output.

ACCP-015. A research coordinator receives structured findings from two subagents. One reports a market size of $4.2B and the other reports $3.8B for the same metric. A junior engineer proposes that the synthesis agent should silently pick the higher value since it comes from the more recent source. What is the **best architectural response** to this proposal?
A. Accept the proposal but add a `confidence` field set below 0.5 to signal uncertainty to downstream consumers.
B. Reject it: both source entries should remain in the claim-source mapping with `conflict_detected` set to `true`, letting the coordinator decide how to reconcile.
C. Accept the proposal only if the synthesis agent can verify the newer source's `publication_date` is within six months of the query date.
D. Reject it and instead instruct the synthesis agent to average the two values and annotate the result with both source URLs.

ACCP-016. In a programmatically defined multi-agent system using the Claude Agent SDK, what is the **primary purpose** of the `description` field in an `AgentDefinition`?
A. It defines the subagent's system prompt, including its role and behavioral constraints.
B. It tells Claude when to invoke the subagent by explaining what the subagent is used for.
C. It restricts which tools the subagent is allowed to call during execution.
D. It specifies which model variant the subagent should use for its completions.

ACCP-017. A research coordinator agent spawns a `literature-reviewer` subagent to scan hundreds of academic PDFs. After the subagent finishes, the coordinator's context window is unexpectedly small and clean. A junior engineer is confused — they expected all the file contents to appear in the parent conversation. What is the **correct explanation** for this behavior?
A. The subagent ran in a sandboxed process with no file-system access, so no content was read.
B. Each subagent runs in its own fresh conversation; intermediate tool calls and results stay inside the subagent, and only its final message returns to the parent.
C. The coordinator's `allowedTools` list did not include `Read`, so the subagent's file reads were silently dropped.
D. The subagent's `model` field was set to `haiku`, which automatically compresses output before returning it to the parent.

ACCP-018. A multi-agent research pipeline has a `doc-reviewer` subagent that is accidentally modifying source documents during analysis runs. The team wants to enforce read-only behavior for this subagent without relying on prompt instructions alone. What is the **most effective** architectural change?
A. Add an instruction to the subagent's `prompt` field stating it must never write to files.
B. Set the subagent's `model` field to `haiku` so it has fewer capabilities.
C. Populate the subagent's `tools` array with only `Read` and `Grep`, excluding any write-capable tools.
D. Remove `Agent` from the parent's `allowedTools` so the subagent cannot be invoked.

ACCP-019. A multi-agent research system has three subagents that each return a prose summary of their findings to the coordinator, which then writes a final synthesis report. Analysts complain that the report sometimes presents contradictory statistics as if they were a single agreed-upon number, with no indication of which source each figure came from. What is the **root cause** of this failure?
A. The coordinator is spawning subagents sequentially instead of in parallel, causing later subagents to overwrite earlier findings.
B. The subagents are compressing findings into prose summaries before returning them, stripping claim-source mappings that the coordinator needs to detect and annotate conflicts.
C. The coordinator's system prompt does not instruct it to cite sources, so it arbitrarily picks one value when it encounters disagreement.
D. The subagents are inheriting the parent's conversation history, causing their findings to be contaminated by earlier tool results.

ACCP-020. A research coordinator receives structured findings from two subagents. One reports a market size of $4.2B citing a 2023 industry report; the other reports $5.8B citing a 2025 analyst brief. The synthesis agent resolves the discrepancy by averaging the two values and presenting $5.0B without annotation. An architect reviews this output and flags it as a provenance failure. Which **two** specific problems does this synthesis approach introduce?
A. It violates context isolation by merging subagent outputs, and it causes the coordinator to exceed its context window.
B. It silently reconciles a conflict that should be annotated with both source attributions, and it discards temporal metadata that would explain the difference as a real-world change rather than a contradiction.
C. It prevents the coordinator from spawning additional subagents in parallel, and it removes the `conflict_detected` flag from the claim-source schema.
D. It causes the subagents to lose their specialized system prompts on the next invocation, and it forces the coordinator to re-run both subagents to recover the original values.

#### multi_agent_failure_recovery

ACCP-091. In a multi-agent research system built with the Agent SDK, what is the **only** communication channel through which a coordinator agent can pass context to a subagent at invocation time?
A. A shared memory store configured via the `memory` field in `AgentDefinition`
B. The Agent tool's prompt string supplied when invoking the subagent
C. The parent conversation history, which the subagent inherits automatically
D. A shared `mcpServers` configuration that both agents read at startup

ACCP-092. A multi-agent research coordinator dispatches a `market-data` subagent to retrieve quarterly revenue figures. The subagent's MCP tool call returns a response with `"isError": true` and a message indicating the upstream API is temporarily unavailable. What is the **best approach** for the coordinator to handle this result?
A. Treat the response as a successful result and include the error message text as a data point in the synthesis output
B. Immediately escalate to a human reviewer, since any `isError: true` response requires human intervention before the pipeline can continue
C. Recognize the error as a transient failure, attempt local recovery such as retrying the subagent invocation, and annotate the coverage gap in the synthesis output if the source remains unreachable
D. Discard the subagent's output entirely and proceed with synthesis using only the sources that returned successfully, without noting the missing coverage

ACCP-093. A research pipeline uses three parallel subagents to gather financial data. Each subagent returns a plain-text summary of its findings to the coordinator, which then passes all three summaries to a synthesis agent with the prompt: 'Summarize these findings into a final report.' After delivery, an analyst notices the report cannot be traced back to specific sources. What single change would **most directly** fix this problem?
A. Increase the synthesis agent's context window by reducing the length of each subagent's plain-text summary
B. Require each subagent to output structured claim-source mappings — including source URLs, document names, and relevant excerpts — and instruct the synthesis agent to preserve those mappings rather than collapsing them
C. Add a post-synthesis validation step that asks Claude to re-read the final report and infer which claims likely came from which sources
D. Switch from parallel subagent execution to sequential execution so the coordinator can track which subagent produced each finding

ACCP-094. A multi-agent research system produces a synthesis report on renewable energy adoption rates. Two credible subagents return conflicting figures: one cites 34% adoption (from a 2023 industry report) and the other cites 41% adoption (from a 2025 government dataset). The synthesis agent resolves the conflict by reporting '37.5% (averaged from sources).' What is the **most likely architectural failure** this represents?
A. The synthesis agent was given insufficient tool access to verify which source was more authoritative
B. The subagents were run in parallel rather than sequentially, preventing the coordinator from arbitrating the conflict before synthesis
C. The synthesis agent flattened a conflict that should have been annotated with source attribution and publication dates, hiding information that temporal difference — not real disagreement — likely explains
D. The coordinator failed to include the subagents' source URLs in the Agent tool's prompt string, so the synthesis agent had no provenance data to work with

ACCP-095. An architect is reviewing a multi-agent research system where a coordinator spawns a `legal-research` subagent. The subagent's `AgentDefinition` includes `"tools": ["Read", "Grep", "Agent"]` so it can further delegate to specialized sub-subagents for citation lookup. During testing, the subagent invocations silently fail to spawn any nested agents. What is the **root cause**?
A. The `legal-research` subagent was defined programmatically rather than as a markdown file in `.claude/agents/`, which prevents it from using the Agent tool
B. Subagents cannot spawn their own subagents; including `Agent` in a subagent's `tools` array is explicitly unsupported, so the delegation attempts are silently ignored
C. The coordinator's `allowedTools` list does not include `Agent`, so the parent cannot authorize the subagent to use it
D. The `model` field in the subagent's `AgentDefinition` was omitted, causing the subagent to default to a model that does not support the Agent tool

ACCP-096. In the MCP tool result schema, what is the purpose of the `isError` field returned in a `tools/call` response?
A. It signals to the client that the tool invocation should be retried automatically with exponential backoff.
B. It indicates whether the tool result content represents an error condition rather than a successful outcome.
C. It instructs the orchestrator to escalate the failure to a human reviewer immediately.
D. It marks the tool as unavailable so the server removes it from the next `tools/list` response.

ACCP-097. A multi-agent research system uses three parallel subagents to gather findings from different source categories. After each subagent returns its summary, the coordinator agent runs a single 'synthesize all findings' prompt that produces a final report. During review, analysts notice the report cannot be traced back to specific sources and conflicting statistics are silently resolved to single values. What is the **most effective** architectural change to address this failure?
A. Increase the model tier of the coordinator agent to `opus` so it retains more context during synthesis.
B. Require each subagent to return structured claim-source mappings, and instruct the coordinator to merge — not overwrite — those mappings when combining findings.
C. Add a post-synthesis validation subagent that re-reads the original sources and flags any claims missing citations.
D. Store all subagent outputs in a shared memory store so the coordinator can retrieve raw findings on demand.

ACCP-098. A research coordinator agent delegates a literature-review task to a `research-assistant` subagent. The subagent encounters a permission error when attempting to access a paywalled database and returns a tool result with `isError: true`. The coordinator needs to continue the workflow using available sources. What is the **best approach** for the coordinator to handle this situation locally without escalating?
A. Terminate the entire research workflow and surface the permission error to the user before proceeding.
B. Retry the same tool call up to three times, then mark the subagent as permanently failed for the session.
C. Treat the inaccessible source as a coverage gap, annotate it in the synthesis output as a planned-but-unreachable source, and continue with available sources.
D. Spawn an additional subagent with elevated tool permissions to bypass the access restriction.

ACCP-099. A multi-agent research system produces a synthesis report where two credible sources report different revenue figures for the same quarter — one citing $2.1B and the other $2.4B. The synthesis agent resolves this by averaging the two values and reporting $2.25B without annotation. An architect reviews the pipeline and flags this as a provenance failure. What is the **root cause** of this failure, and what change would most directly fix it?
A. The synthesis agent lacks sufficient context about the sources; fix by passing full source documents instead of excerpts.
B. The synthesis agent is resolving conflicts rather than annotating them; fix by requiring the agent to set `conflict_detected: true` and retain both source entries in the claim-source mapping.
C. The subagents are not running in parallel; fix by enabling concurrent execution so both values arrive before synthesis begins.
D. The coordinator is using the wrong model tier for synthesis; fix by upgrading to `opus` to improve reasoning about conflicting data.

ACCP-100. A research pipeline has a `research-assistant` subagent that reads dozens of files and returns findings to the coordinator. An architect notices that the coordinator's context window is growing rapidly across long research sessions, degrading performance. The architect also wants to ensure the subagent cannot accidentally modify any source files. Which combination of subagent design choices **most directly** addresses both concerns?
A. Set the subagent's `model` to `haiku` to reduce token usage, and include `Bash` in its `tools` array with a read-only shell flag.
B. Rely on context isolation — the subagent's intermediate tool calls stay inside its own conversation and only its final message returns to the parent — and restrict its `tools` array to `Read`, `Grep`, and `Glob`.
C. Store all subagent intermediate results in project memory so the coordinator can retrieve only what it needs, and omit the `tools` field so the subagent inherits all parent tools.
D. Run multiple subagents in parallel so each one processes fewer files, and add `Agent` to the subagent's `tools` array so it can further delegate file reads.

### Domain 2: Tool Design & MCP Integration

#### tool_design_and_mcp

ACCP-021. A developer registers a tool named `list_issues` on an MCP server named `"github"`. What is the fully qualified tool name Claude uses to call this tool via `allowedTools`?
A. `github__list_issues`
B. `mcp__github__list_issues`
C. `mcp__list_issues__github`
D. `github.list_issues`

ACCP-022. A developer is building a productivity assistant that connects to three MCP servers: `filesystem`, `github`, and `slack`. They want Claude to have access to every tool on all three servers without listing each tool individually. What is the **most effective** `allowedTools` configuration?
A. `["mcp__filesystem__*", "mcp__github__*", "mcp__slack__*"]`
B. `["mcp__*"]`
C. Set `permissionMode: "acceptEdits"` to auto-approve all MCP tools.
D. Set `permissionMode: "bypassPermissions"` to auto-approve all MCP tools.

ACCP-023. A team stores their MCP server configuration in a `.mcp.json` file at the project root. During a `query()` call, Claude does not pick up the servers defined in that file. What is the **most likely root cause**?
A. The `.mcp.json` file must be renamed to `mcp.config.json` for the SDK to recognize it.
B. `settingSources: ["project"]` was not set in the query options, so the SDK did not load the file.
C. MCP servers defined in a config file cannot use the `command` transport type.
D. The `allowedTools` array must be declared inside `.mcp.json` rather than in the query options.

ACCP-024. A developer's tool handler calls an external API that occasionally returns HTTP 429 (rate-limited) responses. The current implementation throws a JavaScript exception when this happens, causing the agent loop to terminate. What change would **most directly improve reliability** without stopping the loop?
A. Wrap the tool in a try/catch and return `{ content: [{ type: "text", text: "Rate limited" }], isError: true }` instead of throwing.
B. Add a `readOnlyHint: true` annotation to the tool so the SDK retries it automatically on failure.
C. Register the tool on a separate MCP server so errors are isolated to that server's process.
D. Remove the tool from `allowedTools` temporarily and re-add it after the rate limit window expires.

ACCP-025. A team notices that Claude frequently calls their `search_documents` and `fetch_document` tools sequentially even when the queries are independent and could be parallelized. The tools have no side effects. What architectural change would **most directly** enable Claude to call these tools in parallel?
A. List both tools individually in `allowedTools` instead of using a wildcard.
B. Set `readOnlyHint: true` on both tools to signal they have no side effects.
C. Move both tools onto the same MCP server so they share a single connection.
D. Add a `description` field to the server's `capabilities` object declaring parallel support.

ACCP-026. When a tool registered with the Claude Agent SDK is invoked and its handler encounters a recoverable failure, what is the **correct mechanism** for signaling that failure so Claude can react to it without stopping the agentic loop?
A. Throw a JavaScript/Python exception from the handler function
B. Return a result object with `isError: true` in the `content` array response
C. Return an empty `content` array and omit the `isError` field
D. Return a result object with `isError: true` alongside the `content` array

ACCP-027. A developer is building a productivity assistant that connects to a GitHub MCP server named `"github"` and a database MCP server named `"db"`. They want Claude to freely use all GitHub tools but restrict database access to only the `query` tool. Which `allowedTools` configuration **best achieves** this?
A. `["mcp__github__*", "mcp__db__*"]`
B. `["mcp__github__*", "mcp__db__query"]`
C. `["github__*", "db__query"]`
D. `["mcp__*"]`

ACCP-028. A team wants to load their MCP server configuration from a shared `.mcp.json` file at the project root rather than hardcoding server details in every `query()` call. After creating the file, they find Claude is not picking up the servers. What is the **most likely fix**?
A. Move the `.mcp.json` file to the user's home directory so the SDK can locate it automatically
B. Set `settingSources: ["project"]` in the `query()` options so the SDK loads the project-level config file
C. Add `"type": "stdio"` to each server entry in `.mcp.json` to enable file-based loading
D. Register the servers a second time inside `mcpServers` in code to override the file-based config

ACCP-029. A developer grants MCP tool access by setting `permissionMode: "acceptEdits"` instead of using `allowedTools`. During testing they notice Claude still prompts for permission before calling any MCP tools. What is the **root cause** of this behavior?
A. The MCP server must declare `listChanged: true` in its capabilities before `acceptEdits` can auto-approve its tools
B. `permissionMode: "acceptEdits"` only auto-approves file edits and filesystem Bash commands, not MCP tools
C. The `allowedTools` list must still be present alongside `permissionMode` for either mechanism to take effect
D. MCP tools require `permissionMode: "bypassPermissions"` to suppress prompts when `allowedTools` is empty

ACCP-030. A team's weather MCP server exposes two tools: `get_temperature` and `get_precipitation_chance`. Claude is calling them sequentially even when both are needed for the same location, adding unnecessary latency. A teammate suggests the tool descriptions are the **root cause**. Which change would **most directly** enable Claude to call both tools in parallel?
A. Add both tool names to `allowedTools` using the wildcard `mcp__weather__*` instead of listing them individually
B. Set `readOnlyHint: true` on both tools to signal they have no side effects, enabling parallel invocation
C. Merge both tools into a single `get_weather` tool that returns temperature and precipitation in one call
D. Register each tool on a separate MCP server so the SDK can dispatch them concurrently

#### developer_productivity_tools

ACCP-071. A developer asks Claude to find every file in a repository that has a `.test.tsx` extension. Which built-in tool is **best suited** for this task?
A. `Grep`, because it searches file contents for matching patterns
B. `Glob`, because it matches files by name or extension pattern
C. `Read`, because it loads complete file contents for inspection
D. `Edit`, because it can locate files using unique text anchors

ACCP-072. A team is onboarding Claude to help navigate a large, unfamiliar codebase. They want Claude to identify the entry points for a payment-processing feature before making any changes. What is the **most effective first step**?
A. Use `Read` to load every file in the `src/` directory top-down until the payment logic is found
B. Use `Glob` to list all files and then `Read` each one to find payment-related code
C. Use `Grep` to search file contents for payment-related function names or import statements, then use `Read` to follow the relevant imports
D. Enable Plan Mode and immediately accept the first plan Claude generates without refinement

ACCP-073. Claude is asked to update a logging helper function that appears dozens of times across a shared utility file. When Claude attempts to use `Edit` with a short `old_string`, the operation fails. What is the **best approach** to complete the modification reliably?
A. Retry `Edit` with the same `old_string` multiple times until it succeeds
B. Use `Grep` to search for the string across the codebase and then re-run `Edit`
C. Use `Read` to load the full file contents and then use `Write` to replace the file with the corrected version
D. Use `Glob` to find all files containing the helper and apply `Edit` to each one

ACCP-074. An architect wants Claude to produce a detailed migration plan for refactoring an authentication system before any files are touched. The architect also wants to iterate on the direction interactively and edit the plan in an external editor before Claude proceeds. Which combination of Plan Mode features **best supports** this workflow?
A. Start with `claude --permission-mode plan`, use follow-up prompts to refine the plan, then press `Ctrl+G` to open the plan in the default text editor
B. Start with `claude --permission-mode auto-accept` to let Claude apply changes immediately, then review the diff afterward
C. Set `defaultMode: plan` in `.claude/settings.json` and skip follow-up prompts because Plan Mode automatically resolves all ambiguities via `AskUserQuestion`
D. Run `claude -p` in headless mode so Claude applies the migration plan without user interaction

ACCP-075. A developer is using Claude to analyze a 30,000-token multi-document architecture review. Claude's responses are missing key details that appear only in the middle of the document set. Which prompt-structuring change would **most directly improve** response quality?
A. Move the long documents to the bottom of the prompt, after all instructions and examples, so Claude reads instructions first
B. Place the long documents near the top of the prompt above the query and instructions, wrap each document in `<document>` tags with metadata subtags, and ask Claude to quote relevant passages before answering
C. Reduce the total document set to under 5,000 tokens by summarizing each document before passing it to Claude
D. Switch to `Grep` to extract only the relevant lines from each document before constructing the prompt

ACCP-076. A developer wants to find every file in a repository whose name matches the pattern `**/*.test.tsx`. Which built-in tool is **best suited** for this task?
A. `Grep`, because it searches file contents for patterns
B. `Glob`, because it matches files by name or extension patterns
C. `Read`, because it loads complete file contents for inspection
D. `Edit`, because it can locate unique text anchors across files

ACCP-077. A team is onboarding to a large, unfamiliar codebase and asks Claude to help them understand how a core utility function is called throughout the project. Which approach **most effectively** uses the built-in tools while minimizing unnecessary token consumption?
A. Use `Glob` with a broad pattern to collect all source files, then pass them all to `Read` so Claude has full context before answering
B. Use `Grep` to find the function name across the codebase to identify call sites, then use `Read` to follow the relevant imports and trace the flow
C. Use `Write` to create a temporary index file listing all file paths, then use `Read` to load that index and select files manually
D. Use `Edit` with the function name as `old_string` to locate every occurrence and replace them with annotated versions for review

ACCP-078. Claude attempts to use `Edit` to update a repeated boilerplate comment block that appears dozens of times in a configuration file, but the operation fails. What is the **best approach** to complete the modification reliably?
A. Retry `Edit` with a shorter `old_string` to reduce the chance of a mismatch
B. Use `Grep` to count occurrences and then run multiple `Edit` calls, one per line number
C. Use `Read` to load the full file contents, make the necessary changes, and then use `Write` to replace the file
D. Switch to `Glob` to locate alternative copies of the file that may have unique text

ACCP-079. An architect is reviewing a Claude Code workflow designed to audit all API consumers in a large TypeScript monorepo. The current workflow calls `Read` on every file under `src/` before searching for import references. The team reports the workflow is slow and frequently hits context limits. What is the **most likely root cause**, and what change would **most directly improve reliability**?
A. The workflow uses the wrong permission mode; switching to `--permission-mode plan` would prevent unnecessary file reads
B. The workflow reads all files upfront instead of using `Grep` to locate relevant files first, consuming far more tokens than necessary
C. The `Glob` pattern is too broad, causing `Read` to load test files alongside production files and inflating context size
D. The workflow lacks XML document tags around each file's contents, reducing Claude's ability to process multi-file context efficiently

ACCP-080. A senior engineer wants Claude to analyze a 30,000-token authentication module and produce a structured security review. She notices that Claude's responses frequently miss details buried in the middle of the document. Which combination of prompting strategies would **most effectively** improve the quality and completeness of Claude's analysis?
A. Place the authentication module at the bottom of the prompt so Claude reads the instructions first, and ask Claude to summarize rather than quote
B. Place the authentication module at the top of the prompt above the query and instructions, and ask Claude to quote relevant sections before carrying out the analysis
C. Split the document into many small `Read` calls across multiple turns so Claude never holds more than 5,000 tokens of the file at once
D. Use `Glob` to break the module into per-function files, then use `Edit` to annotate each function before asking Claude to review the annotated versions

### Domain 3: Claude Code Configuration & Workflows

#### claude_code_workflows

ACCP-031. In a `SKILL.md` frontmatter, which field controls whether Claude can automatically load and invoke a skill without an explicit user command?
A. `user-invocable`
B. `disable-model-invocation`
C. `allowed-tools`
D. `context`

ACCP-032. A team wants to add a deployment skill that runs a multi-step release process in an isolated subagent so it does not pollute the main conversation context. The skill should only be triggered by an explicit `/deploy` command, never automatically. Which combination of frontmatter fields **best** satisfies both requirements?
A. `context: fork` and `user-invocable: false`
B. `context: fork` and `disable-model-invocation: true`
C. `allowed-tools: Bash` and `disable-model-invocation: true`
D. `effort: high` and `context: fork`

ACCP-033. A developer wants to explore a large legacy authentication module and produce a detailed refactoring plan before touching any files. They need Claude to ask clarifying questions and then output a plan they can edit before any code changes occur. What is the **most effective** way to start this session?
A. Run `claude --bare -p "Refactor the auth module"` to skip auto-discovery and speed up the query.
B. Run `claude --permission-mode plan` and then describe the refactoring goal interactively.
C. Run `claude --dangerously-skip-permissions` so Claude can read all files without prompts.
D. Set `disable-model-invocation: true` in `SKILL.md` and invoke the skill with `/refactor`.

ACCP-034. A CI pipeline runs `claude -p --max-turns 20 "Run all linting checks"` but the job occasionally fails because Claude prompts for tool permissions mid-run, blocking the non-interactive process. The team wants to allow only `Bash(eslint *)` and `Read` to execute without prompts while keeping all other tools restricted. Which CLI flag change **most directly** resolves the blocking issue without granting unnecessary permissions?
A. Add `--dangerously-skip-permissions` to bypass all permission checks for the session.
B. Add `--allowedTools "Bash(eslint *)" "Read"` to pre-approve only those specific tools.
C. Add `--tools "Bash" "Read"` to restrict the available tool set to just those two.
D. Add `--append-system-prompt "Never ask for tool permissions"` to instruct Claude in the prompt.

ACCP-035. A platform team ships a shared `SKILL.md` for generating API endpoints. They notice that every session loads the skill's large API specification document into context even when developers are editing unrelated frontend files, consuming significant context budget. Which frontmatter field should they configure to **most directly** prevent the skill from loading in those unrelated sessions?
A. `user-invocable: false` — hides the skill from the `/` menu so it is not accidentally triggered.
B. `paths` — specifies glob patterns so Claude auto-loads the skill only when working with matching files.
C. `effort: low` — reduces the compute budget consumed when the skill is active.
D. `disable-model-invocation: true` — prevents Claude from loading the skill automatically in any session.

ACCP-036. Which frontmatter field in a `SKILL.md` file prevents Claude from automatically loading a skill, reserving it for manual invocation via `/skill-name`?
A. `user-invocable: false`
B. `disable-model-invocation: true`
C. `context: fork`
D. `allowed-tools: []`

ACCP-037. A team maintains a `deploy` skill that runs tests, builds the application, and pushes to production. They want to ensure Claude never triggers this skill automatically during a conversation, and that it runs in an isolated subagent context rather than inline. Which combination of frontmatter fields **best achieves** both requirements?
A. `user-invocable: false` and `agent: deploy-agent`
B. `disable-model-invocation: true` and `context: fork`
C. `effort: high` and `context: fork`
D. `disable-model-invocation: true` and `allowed-tools: Bash`

ACCP-038. An architect wants to run a one-off analysis of the authentication module in a CI pipeline without allowing Claude to modify any files. The query should execute non-interactively and return output to stdout. Which command **most directly** satisfies all three constraints?
A. `claude --permission-mode plan --dangerously-skip-permissions -p "Analyze the auth module"`
B. `claude --permission-mode plan -p "Analyze the auth module"`
C. `claude --bare "Analyze the auth module"`
D. `claude --permission-mode plan --allow-dangerously-skip-permissions -p "Analyze the auth module"`

ACCP-039. A platform team ships a `SKILL.md` whose `description` field is 310 characters long. During testing they notice the skill rarely appears when Claude auto-selects skills, and when it does appear in the skill listing it is cut off. What is the **most likely root cause**, and what change would **most directly** resolve it?
A. The skill is missing a `name` field; adding an explicit `name` shorter than 64 characters will fix the listing display.
B. The description exceeds 250 characters and is truncated in the skill listing, reducing context quality; trimming the description to front-load the key use case within 250 characters will resolve both symptoms.
C. The `user-invocable` field defaults to `false` for long descriptions; explicitly setting `user-invocable: true` will restore visibility.
D. Claude cannot parse descriptions longer than 300 characters; splitting the description across two skills is the only fix.

ACCP-040. A developer is scripting a multi-user CI workflow where many agents run the same Claude Code query against different repositories. They observe that prompt-cache reuse is poor because per-machine sections (working directory, git status, environment info) differ across runners and land in the system prompt. Which CLI flag **most directly** addresses this cache fragmentation without requiring a custom system prompt file?
A. `--append-system-prompt` with a shared preamble to standardize the system prompt across runners
B. `--bare` to skip auto-discovery and reduce system prompt size
C. `--exclude-dynamic-system-prompt-sections` combined with `-p` to move per-machine sections into the first user message
D. `--system-prompt-file` pointing to a shared template that omits machine-specific fields

#### ci_cd_and_batching

ACCP-051. A team is migrating their Claude Code GitHub Actions workflow from the beta version to v1.0. Which input field replaces the beta `direct_prompt` field in the GA release?
A. `override_prompt`
B. `prompt`
C. `claude_args`
D. `custom_instructions`

ACCP-052. A platform team wants Claude to automatically review every pull request for code quality and security as soon as it is opened, without requiring a developer to tag `@claude` in a comment. Which workflow configuration **best** achieves this?
A. Trigger on `issue_comment` events and rely on Claude detecting the PR context automatically.
B. Trigger on `pull_request` events with `types: [opened, synchronize]` and supply a `prompt` field describing the review task.
C. Trigger on `pull_request` events and set `mode: agent` so Claude enters automation mode.
D. Trigger on `schedule` with a cron expression that polls for new PRs every five minutes.

ACCP-053. A developer is setting up the Claude Code GitHub Action manually because the `/install-github-app` quickstart command is unavailable in their environment. After installing the Claude GitHub app and adding the `ANTHROPIC_API_KEY` repository secret, what is the **next required step**?
A. Tag `@claude` in an open issue to verify the API key is recognized.
B. Copy the example workflow file into the repository's `.github/workflows/` directory.
C. Create a `CLAUDE.md` file in the repository root defining code style guidelines.
D. Grant the GitHub app admin-level permissions to the repository.

ACCP-054. A security audit finds that an engineer hardcoded an Anthropic API key directly inside a `.github/workflows/review.yml` file. The key is now visible in the repository's commit history. Which architectural change **most directly** addresses the root cause of this vulnerability?
A. Rotate the exposed API key and add a `CLAUDE.md` rule instructing Claude not to log sensitive values.
B. Replace the hardcoded key with `${{ secrets.ANTHROPIC_API_KEY }}` and store the key as a GitHub repository secret.
C. Switch from the manual setup method to the `/install-github-app` quickstart to prevent future misconfigurations.
D. Restrict the GitHub app's repository permissions to read-only so a leaked key cannot modify code.

ACCP-055. A data engineering team needs to run Claude-powered quality checks on 50,000 records overnight. Results are consumed by a morning batch report and do not need to be available in real time. A colleague suggests using the Message Batches API. Which factor from the study content **most strongly supports** this recommendation over synchronous per-record API calls?
A. The Message Batches API supports Zero Data Retention, making it the only compliant option for sensitive records.
B. The Message Batches API processes requests asynchronously, reduces costs by 50%, and increases throughput — well-suited when immediate responses are not required.
C. The Message Batches API guarantees all 50,000 records will complete within five minutes, meeting the morning report deadline.
D. Synchronous API calls cannot handle more than a few hundred records per workflow run, so batching is the only viable approach at this scale.

ACCP-056. A team is migrating their GitHub Actions workflow from the beta version of Claude Code Action to v1.0. Which input field replaces the beta `direct_prompt` field in the GA release?
A. `claude_args`
B. `prompt`
C. `override_prompt`
D. `custom_instructions`

ACCP-057. A platform team wants Claude to automatically review every pull request for code quality and security as soon as it is opened or updated, without waiting for a developer to tag `@claude`. Which workflow configuration **best** achieves this?
A. Trigger on `issue_comment` events and instruct developers to tag `@claude review` on each PR.
B. Trigger on `pull_request` events with types `[opened, synchronize]` and supply a `prompt` field describing the review task.
C. Trigger on a scheduled cron job that runs nightly and passes `--model opus` via `claude_args`.
D. Trigger on `pull_request_review_comment` events and set `mode: agent` in the workflow file.

ACCP-058. A developer is manually setting up Claude Code GitHub Actions without using `/install-github-app`. After installing the Claude GitHub app and adding `ANTHROPIC_API_KEY` to repository secrets, what is the **next required step** to complete the setup?
A. Run `/install-github-app` from the terminal to finalize the app registration.
B. Copy the example workflow file into the repository's `.github/workflows/` directory.
C. Set `mode: tag` in the workflow file to enable interactive comment responses.
D. Grant the GitHub app admin-level repository permissions for full access.

ACCP-059. A security audit finds that a team's CI workflow exposes the Anthropic API key as a plaintext string inside the workflow YAML file committed to the repository. What is the **root cause** of this vulnerability, and what change **most directly** remedies it?
A. The `CLAUDE.md` file lacks a security policy section; adding one will prevent key exposure in future commits.
B. The workflow triggers on `issue_comment` events, which log full environment variables; switching to `pull_request` triggers eliminates exposure.
C. The API key is hardcoded in the workflow file instead of being stored as a GitHub Secret and referenced via `${{ secrets.ANTHROPIC_API_KEY }}`.
D. The GitHub app has excessive permissions; revoking write access to Contents will prevent the key from being read by external actors.

ACCP-060. An engineering team is designing a pipeline to generate documentation summaries for 10,000 merged pull requests from the past year. They debate whether to use the Message Batches API or sequential synchronous API calls. Which factor **most strongly** favors the Message Batches API for this workload?
A. The pipeline requires each summary to be returned within two seconds so downstream tooling can display results in real time.
B. The workload involves a large volume of requests where immediate responses are not required, enabling asynchronous processing at reduced cost.
C. The team needs Zero Data Retention guarantees because the PR content contains proprietary source code.
D. Sequential API calls cannot handle more than a few hundred requests, making the Batches API the only technically viable option.

### Domain 4: Prompt Engineering & Structured Output

#### structured_output_reliability

ACCP-041. A developer is designing a document extraction pipeline and wants to guarantee that every API response contains valid, parseable JSON with no syntax errors. Which mechanism **most directly** achieves this guarantee?
A. Adding a system prompt instruction that says 'Always return valid JSON'
B. Using `tool_use` with an `input_schema` to enforce schema compliance at the API level
C. Wrapping the model output in a Pydantic validator and retrying on `ValidationError`
D. Setting `tool_choice` to `"auto"` so the model selects the appropriate output format

ACCP-042. A pipeline extracts invoice data and consistently fails semantic validation because the `total` field does not equal the sum of extracted line items. The engineering team has confirmed the invoices always contain all relevant line-item data. What is the **most effective** retry strategy?
A. Issue a generic retry with the instruction 'Please re-extract the invoice more carefully'
B. Skip retries entirely and route all invoices to human review
C. Append the specific validation error — e.g., 'the `total` field ($47.50) does not equal the sum of line items ($45.00); please re-extract' — to the prompt on retry
D. Switch from `tool_use` to a plain JSON prompt so the model has more flexibility in formatting the total

ACCP-043. A research team builds an extraction pipeline that processes three document types — invoices, receipts, and contracts — but the document type is not known before the API call is made. They want to force the model to produce structured output while allowing it to choose the correct extraction schema. Which `tool_choice` setting **best** satisfies both requirements?
A. `"auto"` — the model may return text or call any tool
B. `{"type": "tool", "name": "extract_invoice"}`  — force the invoice schema for all documents
C. `"any"` — the model must call a tool but can choose which one from the available set
D. Omit `tool_choice` entirely and rely on the system prompt to select the schema

ACCP-044. An extraction system reports 97% overall accuracy on vendor-name and date fields, but product managers are seeing frequent errors on line-item totals for a specific invoice template introduced three months ago. The team is considering disabling human review for high-confidence extractions to reduce costs. What is the **most likely root cause** of the discrepancy, and what should the team do **first**?
A. The model's confidence scores are uncalibrated; the team should immediately lower the confidence threshold from 0.9 to 0.7 to route more documents to review
B. Aggregate accuracy metrics mask per-segment failures; the team should validate accuracy by document type and field segment before reducing human review
C. The line-item schema has syntax errors introduced by the new template; the team should switch to plain JSON prompts for that template
D. Few-shot examples are causing the model to overfit to old invoice formats; the team should remove all examples and rely on instructions alone

ACCP-045. A team extracts supplier categories from purchase orders using a fixed enum: `["raw_materials", "logistics", "IT", "facilities"]`. After deployment, reviewers notice that novel supplier types are being silently misclassified into the nearest enum value, and the model never signals uncertainty. Which schema design change **most directly** addresses both the misclassification and the lack of uncertainty signaling?
A. Make the `category` field optional and nullable so the model can omit it when uncertain
B. Add `"other"` and `"unclear"` as additional enum values, paired with a separate `detail` string field for novel or ambiguous cases
C. Switch from an enum to a free-text `category` field so the model can describe any supplier type
D. Add a few-shot example showing the correct category for each existing enum value to reduce misclassification

ACCP-046. In a structured data extraction pipeline, which `tool_choice` value should an architect use when multiple extraction schemas exist (invoice, receipt, contract) and the document type is not known in advance, but structured output is still required?
A. `"auto"` — the model selects a tool or returns plain text depending on confidence
B. `"any"` — the model must call a tool but selects the appropriate schema from the available set
C. `{"type": "tool", "name": "extract_metadata"}` — forces a single deterministic tool regardless of document type
D. `"strict"` — enforces schema compliance and allows the model to select among available tools

ACCP-047. A document extraction pipeline processes vendor invoices. After deploying tool-use with a strict JSON schema, engineers observe that the `category` field is frequently filled with incorrect but schema-valid enum values when invoices contain unfamiliar vendor types. Which schema design change **most directly** reduces silent misclassification for novel categories?
A. Mark the `category` field as optional so the model can omit it when uncertain
B. Add `"other"` as an enum value and include a companion `category_detail` string field for novel cases
C. Switch `tool_choice` from `"any"` to a forced named tool to ensure the category field is always populated
D. Add more enum values to cover every anticipated vendor type exhaustively

ACCP-048. A research team builds a pipeline that extracts structured findings from scientific papers. Instructions-only prompts produce inconsistent output: the model sometimes flags acceptable methodology patterns as issues and misses genuine problems in papers with non-standard section layouts. What is the **most effective first step** to improve consistency?
A. Add a `confidence` field to the output schema so the model can signal uncertainty on each finding
B. Switch to strict mode tool use to eliminate JSON syntax errors in the extraction output
C. Add 2–4 targeted few-shot examples covering ambiguous methodology patterns and varied document structures, each showing the reasoning behind the classification
D. Implement a retry loop that re-extracts any finding the model marks with low confidence

ACCP-049. An extraction pipeline processes purchase orders and validates that `line_items` sum to the `total` field. After deploying tool use with a strict JSON schema, the team finds that roughly 8% of extractions fail this check. The retry loop is configured to send a generic "please re-extract" message on failure. Engineers report that retries rarely fix the discrepancy. What is the **most likely root cause** of the low retry success rate?
A. Strict mode is rejecting structurally valid responses before the retry can be attempted
B. The retry prompt does not include the specific validation error, so the model cannot self-correct the discrepancy
C. The `total` and `line_items` fields should both be marked optional to prevent fabrication
D. The pipeline should use `tool_choice: "auto"` on retries to allow the model to return a plain-text explanation of the discrepancy

ACCP-050. A financial document extraction system reports 97% overall accuracy and routes extractions with model-reported confidence above 0.85 directly to downstream systems without human review. A post-deployment audit reveals that wire transfer documents have a 68% field-level error rate on `beneficiary_account` despite high reported confidence. Which architectural gap **most directly** explains why the routing threshold failed to catch these errors?
A. The pipeline uses tool use instead of free-text JSON, which prevents the model from expressing uncertainty in its output
B. The 0.85 confidence threshold was set on round-number intuition rather than being calibrated against labeled data by document type and field segment, and aggregate accuracy masked the per-segment failure
C. The retry loop was not configured to re-extract wire transfer documents when semantic validation fails
D. The model's confidence scores are field-level rather than document-level, causing the routing logic to incorrectly average across fields

#### structured_output_tool_choice

ACCP-061. In a structured data extraction pipeline, a developer sets `tool_choice` to `"auto"` when calling Claude. What is the **most accurate** description of this behavior?
A. The model is forced to call a tool and must choose from the available set.
B. The model may return plain text instead of calling a tool.
C. The model is forced to call the single named tool specified in the request.
D. The model will always call a tool but strict schema validation is disabled.

ACCP-062. A team is building a document-processing pipeline that receives an unknown mix of invoices, receipts, and contracts. Each document type has its own extraction tool with a distinct JSON schema. The pipeline must always produce structured output but cannot predict which schema applies before the model sees the document. Which `tool_choice` configuration **best** satisfies both constraints?
A. `"auto"`, so the model can decide whether to call a tool at all based on document content.
B. `{"type": "tool", "name": "extract_invoice"}`  to ensure a consistent output shape across all document types.
C. `"any"`, so the model must call a tool but can select the appropriate schema for the document type.
D. Omit `tool_choice` entirely and rely on the prompt to instruct the model to pick the right schema.

ACCP-063. An extraction pipeline uses strict tool use to pull line-item data from purchase orders. After deploying, QA reports that individual line-item amounts are correct but the extracted `order_total` field frequently does not match the sum of the line items. A developer proposes enabling strict mode to fix this. What is the **most accurate** assessment of this proposal?
A. Enabling strict mode will resolve the issue because it enforces that all numeric fields are internally consistent.
B. Enabling strict mode will not resolve the issue because strict mode enforces structural compliance but does not prevent semantic errors such as values that fail to sum correctly.
C. Enabling strict mode will not resolve the issue, but adding `order_total` as a required field will force the model to compute the correct sum.
D. Enabling strict mode will not resolve the issue; the correct fix is to remove `order_total` from the schema and compute it in application code.

ACCP-064. A legal-document extraction pipeline uses a fixed enum for `contract_type` with values `["nda", "sow", "msa"]`. After launch, the team notices that novel contract types are silently classified as `"nda"` — the closest match — causing downstream routing errors. What schema change would **most directly** reduce silent misclassification of novel contract types?
A. Add all anticipated future contract types to the enum so the model has more choices.
B. Make `contract_type` an optional field so the model can omit it when the type is unrecognized.
C. Add `"other"` to the enum and introduce a separate `contract_type_detail` string field for the model to describe novel cases.
D. Switch from a fixed enum to a plain `string` type so the model can freely describe any contract type.

ACCP-065. A financial document extraction team defines a schema where `tax_id`, `payment_terms`, and `discount_rate` are all marked as `required`. After several weeks in production, analysts find that approximately 30% of extracted documents contain fabricated values in these fields — plausible-looking data that was not present in the source document. What is the **most likely root cause**, and what schema change would **best** address it?
A. The model is hallucinating because strict mode is not enabled; enabling strict mode will prevent fabricated values.
B. The required fields are forcing the model to produce a value even when the source document does not contain the data; marking these fields as optional or nullable would reduce fabrication.
C. The schema lacks an `"unclear"` enum on these fields; adding `"unclear"` as a valid value will allow the model to signal missing data.
D. The prompt does not include format normalization rules; adding normalization instructions will prevent the model from inventing values for absent fields.

ACCP-066. Which `tool_choice` value should an architect use when a pipeline must guarantee that a **specific** tool named `extract_metadata` runs before any downstream enrichment step?
A. `"auto"`
B. `"any"`
C. `{"type": "tool", "name": "extract_metadata"}`
D. `{"type": "required", "name": "extract_metadata"}`

ACCP-067. A team is building an invoice processing pipeline that receives documents of unknown type — invoices, receipts, or contracts. Each document type has its own extraction tool registered with the API. The team wants to guarantee that the model always returns structured output while still allowing it to select the appropriate schema for each document. Which `tool_choice` setting **best** satisfies both requirements?
A. `"auto"`, because the model can decide whether to call a tool or return plain text based on document type
B. `"any"`, because it forces the model to call one of the registered tools while letting it choose which schema fits the document
C. `{"type": "tool", "name": "extract_invoice"}`, because pinning a single tool ensures consistent structured output
D. No `tool_choice` setting; rely on a prompt instruction to always return JSON

ACCP-068. An extraction pipeline uses strict-mode tool use to pull contract data. After deployment, QA discovers that the `total_value` field is consistently populated with a number that type-checks correctly but does not match the sum of the individual line items in the source document. Which action **most directly** addresses this problem?
A. Disable strict mode so the API no longer rejects responses that fail schema validation
B. Add a post-extraction validation step that programmatically checks whether line items sum to `total_value` and flags mismatches for review
C. Mark `total_value` as an optional field so the model is not forced to produce a value
D. Switch `tool_choice` from `{"type": "tool"}` to `"any"` to give the model more flexibility in how it fills numeric fields

ACCP-069. A document extraction service classifies each document into one of five known expense categories using an enum field. During a pilot, reviewers notice that novel vendor types are being silently forced into the closest-matching existing category, causing downstream reporting errors. The team wants the schema to handle both known and unknown categories without losing information about the novel cases. Which schema design **best** resolves this?
A. Expand the enum to include every vendor type observed in the pilot dataset
B. Make the category field a free-form string so the model can describe any category without constraint
C. Add `"other"` as an enum value and introduce a separate `category_detail` string field that the model populates when `"other"` is selected
D. Mark the category field as optional so the model can omit it when the vendor type is unfamiliar

ACCP-070. A financial document extraction pipeline uses tool use with a strict JSON schema. All required fields — including `vendor_name`, `invoice_date`, and `tax_id` — are marked as `required`. After go-live, the team finds that `tax_id` is frequently populated with plausible-looking but fabricated values on documents that do not include a tax identifier. What is the **root cause**, and what schema change would **most directly** prevent this behavior?
A. Root cause: strict mode is enforcing type checking too aggressively; fix by disabling strict mode for the `tax_id` field
B. Root cause: the model is hallucinating to satisfy a required field constraint; fix by making `tax_id` optional/nullable so the model can omit it when absent from the source
C. Root cause: the JSON schema lacks an enum for valid tax ID formats; fix by adding a regex pattern constraint to `tax_id`
D. Root cause: `tool_choice` is set to `"auto"`, allowing the model to bypass the schema; fix by switching to `{"type": "tool", "name": "extract_invoice"}`

### Domain 5: Context Management & Reliability

#### human_review_and_confidence

ACCP-081. In a confidence-based routing workflow for document extraction, what is the primary purpose of **stratified random sampling** of high-confidence extractions after deployment?
A. To reduce the total volume of documents sent to human reviewers by filtering out low-quality inputs
B. To measure ongoing error rates across strata and catch novel error patterns that emerge after deployment
C. To recalibrate the model's weights when production data shifts away from the training distribution
D. To generate labeled training examples for fine-tuning the extraction model on new document templates

ACCP-082. A team has built a receipt extraction pipeline that reports 97% overall accuracy and is preparing to enable confidence-based auto-accept routing. Before widening autonomous handling, what should the team do **first**?
A. Set the auto-accept confidence threshold to 0.90 as a safe round-number default and monitor aggregate accuracy weekly
B. Analyze accuracy by document type and by field segment to verify consistent performance across all segments before relying on confidence thresholds
C. Enable auto-accept routing immediately, since 97% overall accuracy exceeds typical production acceptance criteria
D. Replace the aggregate accuracy metric with a single field-level confidence score averaged across all fields

ACCP-083. An extraction pipeline for invoices outputs a single document-level confidence score. During a review audit, the team discovers that vendor names are extracted with high accuracy but line-item totals frequently contain errors — even on documents the model rated as high confidence. What architectural change would **most directly** address this failure mode?
A. Lower the document-level confidence threshold from 0.90 to 0.75 so more documents are routed to human review
B. Add a semantic validation step that checks whether the sum of line items equals the invoice total
C. Redesign the model output to produce field-level confidence scores and route documents based on the confidence of the weakest relevant field
D. Increase the stratified sampling rate for all high-confidence documents to compensate for the missing signal

ACCP-084. Six months after deploying a document extraction pipeline, the team notices that human reviewers are almost always agreeing with the model on the cases they review, yet downstream error reports from business users are increasing. What is the **most likely root cause** of this pattern?
A. The confidence threshold is too conservative, routing easy high-confidence cases to reviewers while harder cases pass through auto-accept unchecked
B. The model's calibration has improved over time, making reviewer disagreement less likely and reducing the need for ongoing sampling
C. Reviewers are spending too much time on each case, causing a backlog that delays error detection
D. The stratified sampling rate was set too high at rollout, consuming reviewer capacity that should be reserved for low-confidence cases

ACCP-085. A data engineering team is designing a four-tier routing workflow for a high-volume contract extraction system. They propose using model confidence as the sole routing signal, arguing that a well-calibrated confidence score already captures all relevant uncertainty. Which critique **best** identifies the architectural flaw in this proposal?
A. Confidence scores are only valid for structured document types; unstructured contracts require a separate classification model before confidence scoring can be applied
B. A single confidence gate ignores document novelty, source quality, and semantic validation signals — all of which can independently warrant human review even when model confidence is high
C. Calibrated confidence scores require labeled validation sets that are too expensive to maintain for contract documents, making the approach impractical at scale
D. Four routing tiers are unnecessary; a well-calibrated confidence score collapses the workflow to two tiers — auto-accept and human review — which is simpler and equally reliable

ACCP-086. In a confidence-based routing workflow for document extraction, what is the primary purpose of **stratified random sampling** of high-confidence extractions?
A. To reduce the total number of documents that require human review by filtering out low-quality sources
B. To measure error rates across all strata and detect novel error patterns that emerge after deployment
C. To recalibrate the model's output probabilities by retraining on production examples
D. To ensure that high-confidence extractions are routed to subject-matter experts rather than general reviewers

ACCP-087. A team is building a receipt extraction pipeline. The model outputs a single per-document confidence score, and documents above 0.90 are auto-accepted. Reviewers report that vendor names are almost always correct but line-item totals frequently contain errors even in the auto-accepted batch. What is the **most effective** change to the routing design?
A. Lower the auto-accept threshold from 0.90 to 0.80 to send more documents to human review
B. Switch to field-level confidence output and route documents based on the confidence of the weakest relevant field
C. Add a semantic validation step that checks whether the sum of line items matches the receipt total
D. Increase the stratified audit sample rate for receipts until reviewers confirm line-item accuracy improves

ACCP-088. An extraction pipeline achieves 97% overall accuracy across 50,000 monthly invoices. The team plans to expand autonomous handling by raising the auto-accept confidence threshold. Before doing so, what should be the **first step**?
A. Run a load test to confirm the pipeline can handle the increased volume of auto-accepted documents
B. Analyze accuracy broken down by document type and field segment to verify consistent performance across all strata
C. Calibrate the confidence threshold by computing the model's average confidence score on the existing auto-accepted batch
D. Consult subject-matter experts to confirm that 97% accuracy meets the business acceptance criterion

ACCP-089. Six months after deploying a document extraction pipeline, the team notices that human reviewers are approving nearly every case they see with minimal corrections. The pipeline's overall accuracy metric has remained stable at 96%. What is the **most likely root cause** of this pattern, and what change would most directly address it?
A. The model has improved on its own over time; the team should raise the auto-accept threshold to reduce reviewer load
B. The review threshold is too conservative, routing easy high-confidence cases to reviewers; recalibrate the threshold using current labeled validation data to route only genuinely uncertain cases
C. Reviewers have become too familiar with the documents and are rubber-stamping; replace the review team to restore independent judgment
D. The stratified audit sample is too large, inflating the apparent review queue; reduce sample size to free reviewer capacity

ACCP-090. A team calibrates their extraction pipeline's confidence thresholds against a labeled validation set at launch, confirming that confidence < 0.85 reliably predicts accuracy below their acceptance criterion. Three months later, a new upstream data provider begins submitting documents in a slightly different template format. The team has not changed the threshold. Which failure mode does this scenario **most directly** illustrate, and what is the **best approach** to detect it?
A. Uncalibrated confidence scores; re-run threshold calibration against the original validation set to restore accuracy
B. Confidence threshold drift caused by production data shift; use ongoing stratified random sampling to detect that the threshold no longer reflects empirical accuracy on the new template
C. Missing field-level confidence; add per-field confidence output so the new template's problem fields are visible in routing decisions
D. Insufficient escalation design; add a fourth review tier so subject-matter experts can handle documents from the new provider

## Answer Key

### ACCP-001

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `customer_support_enforcement`
- Variant: `1`
- Scenario: `Customer Support Resolution Agent`
- Bloom level: `recall`
- Correct answer: `C`
- Explanation: C is correct because the study content explicitly states that 'complex cases are not an escalation trigger on their own' — a complex case the agent can actually resolve should be resolved, since complexity and capability are orthogonal. A and D are both listed among the three legitimate escalation triggers: explicit human requests and inability to make meaningful progress, respectively. B is also a valid trigger, as policy gaps or silence require escalation rather than extrapolation to avoid creating unofficial precedent.
- Source reference: Complex cases are not an escalation trigger on their own; a complex case the agent can actually resolve should be resolved. Escalate on policy gaps, not on investigation depth.
- Source files: `accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md`, `accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md`, `accp-study-guide/domain-5-context-reliability/04-escalation-patterns.md`

### ACCP-002

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `customer_support_enforcement`
- Variant: `1`
- Scenario: `Customer Support Resolution Agent`
- Bloom level: `application`
- Correct answer: `C`
- Explanation: C is correct because the study content explicitly instructs that when a lookup tool returns multiple matches, the agent should ask the user for an additional identifier — such as last-four of card, order number, or ZIP code — rather than selecting heuristically. A and D both represent heuristic disambiguation anti-patterns explicitly called out in the content, where picking 'most recent' or 'most active' risks issuing a refund to the wrong customer, which is a worse failure than one extra clarification turn. B is incorrect because multi-match ambiguity is resolved by requesting more information, not by escalating to a human, since escalation is reserved for policy gaps and explicit human requests.
- Source reference: If lookup_customer returns two or three possible matches, the correct behavior is to ask the user for an additional identifier (last-four of card, order number, ZIP code), not to pick one based on a heuristic like 'most recent' or 'most active.'
- Source files: `accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md`, `accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md`, `accp-study-guide/domain-5-context-reliability/04-escalation-patterns.md`

### ACCP-003

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `customer_support_enforcement`
- Variant: `1`
- Scenario: `Customer Support Resolution Agent`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because `PreToolUse` runs after Claude creates tool parameters but **before** the tool call is processed, giving the hook the opportunity to inspect `tool_input.file_path` and return `decision: "block"` to prevent the write from ever executing. A is incorrect because `PostToolUse` fires after the tool has already completed successfully, meaning the file would already be written before the block decision is applied. C is also a `PostToolUse` approach and suffers the same timing problem, and returning `additionalContext` is advisory rather than deterministic enforcement. D uses the correct hook timing but `additionalContext` is not a blocking decision — it only provides guidance to Claude, which may or may not comply, making it prompt-only guidance rather than programmatic enforcement.
- Source reference: PreToolUse runs after Claude creates tool parameters and before processing the tool call; use PreToolUse decision control to allow, deny, ask, or defer the tool call. PostToolUse runs immediately after a tool completes successfully.
- Source files: `accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md`, `accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md`, `accp-study-guide/domain-5-context-reliability/04-escalation-patterns.md`

### ACCP-004

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `customer_support_enforcement`
- Variant: `1`
- Scenario: `Customer Support Resolution Agent`
- Bloom level: `analysis`
- Correct answer: `C`
- Explanation: C is correct because the study content explicitly states that self-reported confidence is an unreliable proxy for case complexity — models can be calmly confident and wrong, or report low confidence on cases they handle fine — and that escalation should be wired to explicit policy triggers, not a single confidence threshold. A is incorrect because `PostToolUse` `additionalContext` is about providing feedback after tool execution, not about recalibrating confidence scores for escalation routing. B identifies a real best practice (few-shot examples in the system prompt), but it addresses how escalation criteria are communicated, not the architectural root cause of using confidence as the trigger mechanism itself. D describes a different anti-pattern — ignoring explicit human requests — which is not what the scenario describes.
- Source reference: Sentiment and self-reported confidence are unreliable proxies for case complexity. Don't wire escalation directly to either signal — use explicit policy triggers. A single confidence threshold doesn't capture 'I'm confident, but the policy doesn't cover this.'
- Source files: `accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md`, `accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md`, `accp-study-guide/domain-5-context-reliability/04-escalation-patterns.md`

### ACCP-005

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `customer_support_enforcement`
- Variant: `1`
- Scenario: `Customer Support Resolution Agent`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the study content distinguishes two cases: when a customer explicitly demands a human, the agent must escalate immediately with no 'let me try to help first' preamble; when a customer is frustrated but has not explicitly requested a human and the issue is within capability, the agent should acknowledge the frustration and offer to resolve, escalating only if the customer reiterates the request. A is incorrect because the first customer's message is an explicit human-agent request that must be honored immediately, not an opportunity for the agent to attempt resolution first. C is an anti-pattern explicitly named in the content — sentiment-based escalation wastes human capacity on cases the agent can resolve. D directly contradicts the guideline that explicit human-agent requests must be honored immediately without a resolution attempt.
- Source reference: When a customer explicitly demands a human, escalate immediately — no 'let me try to help first' preamble. When a customer is upset but the issue is within the agent's capability, acknowledge the frustration and offer to resolve; escalate only if they reiterate the request.
- Source files: `accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md`, `accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md`, `accp-study-guide/domain-5-context-reliability/04-escalation-patterns.md`

### ACCP-006

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `customer_support_enforcement`
- Variant: `2`
- Scenario: `Customer Support Resolution Agent`
- Bloom level: `recall`
- Correct answer: `C`
- Explanation: C is correct because the study content explicitly names policy exceptions or gaps — cases the policy does not cover, or covers only partially — as one of the three escalation triggers that actually matter. A is wrong because sentiment is explicitly called out as an unreliable proxy for escalation, and B is wrong because tool-call count is not listed as a trigger; inability to make meaningful progress is, which is distinct from a simple count. D is wrong because the material states that complexity alone is not an escalation trigger — a complex case the agent can actually resolve should be resolved.
- Source reference: Escalation triggers: customer explicitly asks for a human, policy exceptions or gaps, inability to make meaningful progress; complex cases are not an escalation trigger on their own.
- Source files: `accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md`, `accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md`, `accp-study-guide/domain-5-context-reliability/04-escalation-patterns.md`

### ACCP-007

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `customer_support_enforcement`
- Variant: `2`
- Scenario: `Customer Support Resolution Agent`
- Bloom level: `application`
- Correct answer: `C`
- Explanation: C is correct because the study content explicitly states that when a lookup tool returns multiple matches, the correct behavior is to ask the user for an additional identifier — such as a last-four of card, order number, or ZIP code — rather than selecting heuristically. A is wrong because picking the 'most recent' match is named as an anti-pattern called heuristic disambiguation, which risks issuing a refund to the wrong customer. B is wrong because multi-match ambiguity is a clarification scenario, not one of the three escalation triggers; escalating here wastes a human on a resolvable situation. D is wrong because acting on all matches is not mentioned as a valid approach and would create erroneous transactions.
- Source reference: When lookup_customer returns multiple matches, instruct the agent to ask for additional identifying info rather than selecting heuristically; heuristic disambiguation is named as a common anti-pattern.
- Source files: `accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md`, `accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md`, `accp-study-guide/domain-5-context-reliability/04-escalation-patterns.md`

### ACCP-008

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `customer_support_enforcement`
- Variant: `2`
- Scenario: `Customer Support Resolution Agent`
- Bloom level: `application`
- Correct answer: `A`
- Explanation: A is correct because `PreToolUse` decision control supports returning `decision: "block"` with a `reason`, which stops the tool call before it executes — providing deterministic enforcement rather than relying on model behavior. B is wrong because returning `additionalContext` in a `PreToolUse` hook does not block execution; it merely adds context, leaving the decision to Claude rather than enforcing it programmatically. C is wrong because using `PostToolUse` to reverse a destructive action like account deletion is not a reliable safety mechanism — the deletion has already occurred, and reversal may not be possible. D is wrong because a system prompt instruction is prompt-only guidance that Claude may not consistently follow, whereas a hook provides deterministic enforcement.
- Source reference: PreToolUse decision control supports `decision: "block"` with a `reason` to deny the tool call before processing; PostToolUse fires after a tool has already executed successfully.
- Source files: `accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md`, `accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md`, `accp-study-guide/domain-5-context-reliability/04-escalation-patterns.md`

### ACCP-009

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `customer_support_enforcement`
- Variant: `2`
- Scenario: `Customer Support Resolution Agent`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the study content states that when a customer explicitly asks for a human, the agent must escalate immediately with no 'let me try to help first' preamble; the agent's failure to honor the first explicit request indicates its escalation logic was not treating explicit requests as an immediate trigger. A is wrong because there is no indication in the scenario that the escalation tool was unavailable — the issue is the decision logic, not tool access. C is wrong because the policy-gap trigger is a separate escalation criterion; the relevant failure here is ignoring the explicit-request trigger, not a missing policy-gap rule. D is wrong because the study content explicitly states that agents should honor explicit human-agent requests immediately, not after a second reiteration — the 'acknowledge and offer resolution' pattern applies only when the customer is frustrated but has not explicitly requested a human.
- Source reference: Honor explicit human-agent requests immediately — no 'let me try to help first' preamble; the acknowledge-and-offer-resolution pattern applies only when the customer is upset but has not explicitly requested a human.
- Source files: `accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md`, `accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md`, `accp-study-guide/domain-5-context-reliability/04-escalation-patterns.md`

### ACCP-010

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `customer_support_enforcement`
- Variant: `2`
- Scenario: `Customer Support Resolution Agent`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the study content explicitly warns that extrapolating policy in gap cases creates unofficial precedent the business may not want, and that confidence-based escalation alone cannot capture the scenario where the agent is confident but the policy does not cover the case — raising the threshold will suppress escalation on policy gaps, causing the agent to extrapolate. A is wrong because the material states that models can be calmly confident and wrong, and that confidence is an unreliable proxy for case complexity or correct policy interpretation. C is wrong because while escalation volume may decrease, the study content identifies this as an anti-pattern that produces worse outcomes, not a neutral efficiency gain. D is wrong because the proposed change directly modifies the escalation threshold, which would affect routing behavior — the issue is that the threshold is the wrong mechanism for policy-gap cases.
- Source reference: Confidence-based escalation alone does not capture 'I am confident but the policy does not cover this'; escalating on policy ambiguity or silence is correct — extrapolation creates unofficial precedent the business may not want.
- Source files: `accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md`, `accp-study-guide/domain-1-agentic-architecture/04-hooks-and-enforcement.md`, `accp-study-guide/domain-5-context-reliability/04-escalation-patterns.md`

### ACCP-011

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `multi_agent_orchestration`
- Variant: `1`
- Scenario: `Multi-Agent Research System`
- Bloom level: `recall`
- Correct answer: `B`
- Explanation: B is correct because the `description` field is explicitly described as the natural language signal Claude uses to decide whether to delegate a task to a given subagent — write clear descriptions explaining when the subagent should be used and Claude will automatically route appropriate tasks to it. A is wrong because behavioral constraints and role definition are the job of the `prompt` field, not `description`; C is wrong because tool restrictions are controlled by the `tools` array field. D is wrong because model selection is handled by the separate `model` field in `AgentDefinition`.
- Source reference: AgentDefinition configuration table: `description` — 'Natural language description of when to use this agent'; `prompt` — 'The agent's system prompt defining its role and behavior'
- Source files: `accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md`, `accp-study-guide/domain-5-context-reliability/05-information-provenance.md`

### ACCP-012

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `multi_agent_orchestration`
- Variant: `1`
- Scenario: `Multi-Agent Research System`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because context isolation is a core benefit of subagents: each subagent runs in its own fresh conversation, intermediate tool calls and results stay inside the subagent, and only its final message returns to the parent — exactly the behavior needed to prevent file contents from accumulating in the coordinator. A is wrong because adding `Bash` addresses compression after the fact rather than leveraging the built-in isolation architecture. C is wrong because subagents cannot spawn their own subagents and including `Agent` in a subagent's `tools` array is explicitly prohibited. D is wrong because the definition location (programmatic vs. filesystem) does not change context isolation behavior.
- Source reference: Context isolation benefit: 'Each subagent runs in its own fresh conversation. Intermediate tool calls and results stay inside the subagent; only its final message returns to the parent.'
- Source files: `accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md`, `accp-study-guide/domain-5-context-reliability/05-information-provenance.md`

### ACCP-013

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `multi_agent_orchestration`
- Variant: `1`
- Scenario: `Multi-Agent Research System`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because the study content explicitly states that the only channel from parent to subagent is the Agent tool's prompt string, and architects should include any file paths, error messages, or decisions the subagent needs directly in that prompt. A is wrong because `AgentDefinition.prompt` is the subagent's static system prompt defined at configuration time, not a runtime communication channel. C is wrong because subagents explicitly do not receive the parent's conversation history or tool results. D is wrong because while `memory` is a valid `AgentDefinition` field, the content does not describe it as a mechanism for passing runtime context like file paths or error messages between parent and subagent.
- Source reference: 'The only channel from parent to subagent is the Agent tool's prompt string, so include any file paths, error messages, or decisions the subagent needs directly in that prompt.'
- Source files: `accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md`, `accp-study-guide/domain-5-context-reliability/05-information-provenance.md`

### ACCP-014

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `multi_agent_orchestration`
- Variant: `1`
- Scenario: `Multi-Agent Research System`
- Bloom level: `analysis`
- Correct answer: `C`
- Explanation: C is correct because the study content identifies the central failure mode of multi-source synthesis as losing track of which claim came from which source during summarization steps — once that mapping is lost, conflicts cannot be detected and citations cannot be produced, which matches the analysts' findings exactly. A is wrong because tool selection (`Grep` vs `Bash`) is unrelated to whether claim-source mappings are preserved in structured outputs. B is wrong because context window size is not identified as the cause of attribution loss; the problem is architectural — prose summaries inherently strip attribution unless prompts explicitly preserve it. D is wrong because the study content does not describe filesystem-based vs. programmatic definition as affecting structured output capability.
- Source reference: Multi-source synthesis failure mode: 'losing track of which claim came from which source during summarization steps. Once that mapping is lost, you can't detect conflicts, can't cite correctly, and can't tell whether contradictions reflect real source disagreement or your own pipeline corrupting data.'
- Source files: `accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md`, `accp-study-guide/domain-5-context-reliability/05-information-provenance.md`

### ACCP-015

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `multi_agent_orchestration`
- Variant: `1`
- Scenario: `Multi-Agent Research System`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the study content explicitly states that conflicting values from credible sources should be annotated with source attribution rather than arbitrarily resolved, and that when two sources disagree both source entries stay in the mapping with `conflict_detected` set to `true` — the subagent's job is to surface conflicts, not hide them, and the coordinator decides reconciliation. A is wrong because silently picking one value is the anti-pattern labeled 'arbitrary reconciliation' in the content, regardless of what confidence score is attached. C is wrong because the content does not define a recency threshold for overriding conflict annotation; temporal differences are handled by requiring publication dates in structured outputs, not by silently resolving conflicts. D is wrong because averaging is another form of arbitrary reconciliation that destroys the original source values and misrepresents both sources.
- Source reference: Anti-pattern: 'Arbitrary reconciliation: silently picking one of two conflicting values'; correct approach: 'When two sources disagree, both source entries stay in the mapping and `conflict_detected` becomes `true`.'
- Source files: `accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md`, `accp-study-guide/domain-5-context-reliability/05-information-provenance.md`

### ACCP-016

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `multi_agent_orchestration`
- Variant: `2`
- Scenario: `Multi-Agent Research System`
- Bloom level: `recall`
- Correct answer: `B`
- Explanation: B is correct because the `description` field is the natural-language signal Claude uses to decide whether to delegate a task to a given subagent — the study content states 'Claude determines whether to invoke them based on each subagent's `description` field' and advises writing clear descriptions that explain when the subagent should be used. A is wrong because the system prompt is defined by the `prompt` field, not `description`, and C is wrong because tool restrictions are controlled by the `tools` array — both are separate `AgentDefinition` fields. D is wrong because the model variant is set via the `model` field, which is also distinct from `description`.
- Source reference: AgentDefinition configuration table: `description` is 'Natural language description of when to use this agent'; 'Claude determines whether to invoke them based on each subagent's description field.'
- Source files: `accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md`, `accp-study-guide/domain-5-context-reliability/05-information-provenance.md`

### ACCP-017

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `multi_agent_orchestration`
- Variant: `2`
- Scenario: `Multi-Agent Research System`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because the study content explicitly states that 'each subagent runs in its own fresh conversation' and that 'intermediate tool calls and results stay inside the subagent; only its final message returns to the parent' — this is the context isolation benefit by design. A is wrong because context isolation is a conversation-level property, not a file-system sandbox; the subagent does have tool access as configured. C is wrong because the parent's `allowedTools` governs what the parent can call directly, not what a subagent with its own `tools` array can access. D is wrong because the `model` field selects the model variant and has no documented output-compression behavior.
- Source reference: Context isolation section: 'Each subagent runs in its own fresh conversation. Intermediate tool calls and results stay inside the subagent; only its final message returns to the parent.'
- Source files: `accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md`, `accp-study-guide/domain-5-context-reliability/05-information-provenance.md`

### ACCP-018

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `multi_agent_orchestration`
- Variant: `2`
- Scenario: `Multi-Agent Research System`
- Bloom level: `application`
- Correct answer: `C`
- Explanation: C is correct because the study content explicitly identifies tool restrictions as a mechanism to 'reduce the risk of unintended actions,' giving the `doc-reviewer` example of limiting it to `Read` and `Grep` tools to ensure it 'can analyze but never accidentally modify' files — this is deterministic enforcement, not advisory guidance. A is wrong because a prompt instruction is advisory and can be overridden by the model's reasoning; deterministic enforcement via the `tools` array is the correct fix for preventing unintended actions. B is wrong because the `model` field selects a model variant and has no documented relationship to write-capability restrictions. D is wrong because removing `Agent` from the parent's `allowedTools` would disable all subagent invocation entirely, not just restrict the specific subagent's tool access.
- Source reference: Tool restrictions section: 'a `doc-reviewer` subagent might only have access to Read and Grep tools, ensuring it can analyze but never accidentally modify your documentation files.'
- Source files: `accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md`, `accp-study-guide/domain-5-context-reliability/05-information-provenance.md`

### ACCP-019

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `multi_agent_orchestration`
- Variant: `2`
- Scenario: `Multi-Agent Research System`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the study content identifies 'summarizing before synthesizing' as a key anti-pattern — 'losing attribution by compressing claims into prose before the final synthesis step' — and states that 'every naive summarize these findings step strips attribution unless the prompt explicitly preserves it,' which is precisely what allows conflicting values to be silently flattened. A is wrong because sequential vs. parallel execution affects speed but does not explain why attribution is lost; the problem is structural, not scheduling-related. C is wrong because while a missing citation instruction contributes to poor output, the root cause is upstream — the claim-source mappings were never preserved by the subagents, so the coordinator has no attribution data to work with regardless of its instructions. D is wrong because the study content states subagents do not receive the parent's conversation history; context isolation prevents this contamination.
- Source reference: Anti-patterns section: 'Summarizing before synthesizing: losing attribution by compressing claims into prose before the final synthesis step.' Also: 'Every naive summarize these findings step strips attribution unless the prompt explicitly preserves it.'
- Source files: `accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md`, `accp-study-guide/domain-5-context-reliability/05-information-provenance.md`

### ACCP-020

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `multi_agent_orchestration`
- Variant: `2`
- Scenario: `Multi-Agent Research System`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the study content identifies both failure modes explicitly: 'conflicting values from credible sources should be annotated with source attribution, not arbitrarily resolved' — averaging is a form of arbitrary reconciliation — and 'temporal data requires publication/collection dates in structured outputs' because 'the same dataset with different collection dates is not a contradiction,' meaning the 2023-vs-2025 gap is meaningful information that averaging destroys. A is wrong because merging subagent outputs is the coordinator's intended job and has no documented relationship to context window limits; context isolation governs what subagents inherit, not how the coordinator processes results. C is wrong because synthesis decisions do not affect the coordinator's ability to spawn parallel subagents, and the `conflict_detected` flag is a field the synthesis agent should set to `true`, not one that gets removed by averaging. D is wrong because subagent system prompts are defined in `AgentDefinition.prompt` and persist across invocations; averaging a value does not affect subagent configuration or require re-execution.
- Source reference: Provenance study content: 'Conflicting values from credible sources should be annotated with source attribution, not arbitrarily resolved.' And: 'Temporal data requires publication/collection dates... the same dataset with different collection dates is not a contradiction.'
- Source files: `accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md`, `accp-study-guide/domain-5-context-reliability/05-information-provenance.md`

### ACCP-021

- Domain: `Domain 2: Tool Design & MCP Integration`
- Chunk: `tool_design_and_mcp`
- Variant: `1`
- Scenario: `Developer Productivity with Claude`
- Bloom level: `recall`
- Correct answer: `B`
- Explanation: B is correct because MCP tools follow the naming pattern `mcp__<server-name>__<tool-name>`, so a server named `github` with a `list_issues` tool becomes `mcp__github__list_issues`. A omits the required `mcp__` prefix, and D uses dot notation, neither of which matches the documented convention. C reverses the server-name and tool-name segments, which also does not match the pattern.
- Source reference: MCP tools follow the naming pattern mcp__<server-name>__<tool-name>; a GitHub server named 'github' with a list_issues tool becomes mcp__github__list_issues.
- Source files: `accp-study-guide/domain-2-tool-design-mcp/01-tool-interface-design.md`, `accp-study-guide/domain-2-tool-design-mcp/03-mcp-server-config.md`, `accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md`

### ACCP-022

- Domain: `Domain 2: Tool Design & MCP Integration`
- Chunk: `tool_design_and_mcp`
- Variant: `1`
- Scenario: `Developer Productivity with Claude`
- Bloom level: `application`
- Correct answer: `A`
- Explanation: A is correct because using a per-server wildcard like `mcp__filesystem__*` grants access to all tools on each named server, which is the documented pattern for covering every tool a server exposes without listing each individually. B uses a single wildcard that is not documented as a supported pattern for spanning multiple servers, making it unsupported. C is wrong because `permissionMode: "acceptEdits"` does not auto-approve MCP tools—it only covers file edits and filesystem Bash commands. D is wrong because `permissionMode: "bypassPermissions"` does auto-approve MCP tools but also disables all other safety prompts, making it broader than necessary when targeted wildcards achieve the same goal safely.
- Source reference: Wildcards let you allow all tools from a server without listing each one; prefer allowedTools over permission modes—acceptEdits does not auto-approve MCP tools, and bypassPermissions is broader than necessary.
- Source files: `accp-study-guide/domain-2-tool-design-mcp/01-tool-interface-design.md`, `accp-study-guide/domain-2-tool-design-mcp/03-mcp-server-config.md`, `accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md`

### ACCP-023

- Domain: `Domain 2: Tool Design & MCP Integration`
- Chunk: `tool_design_and_mcp`
- Variant: `1`
- Scenario: `Developer Productivity with Claude`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because the SDK does not load filesystem settings by default; `settingSources: ["project"]` (Python: `setting_sources=["project"]`) must be explicitly set in the query options for the `.mcp.json` file to be picked up. A is wrong because the documented filename is `.mcp.json` and no renaming is required. C is wrong because the documented `.mcp.json` example uses the `command` transport type without restriction. D is wrong because `allowedTools` is a query option, not a field inside `.mcp.json`.
- Source reference: The SDK does not load filesystem settings by default; set settingSources: ['project'] in options for .mcp.json to be picked up.
- Source files: `accp-study-guide/domain-2-tool-design-mcp/01-tool-interface-design.md`, `accp-study-guide/domain-2-tool-design-mcp/03-mcp-server-config.md`, `accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md`

### ACCP-024

- Domain: `Domain 2: Tool Design & MCP Integration`
- Chunk: `tool_design_and_mcp`
- Variant: `1`
- Scenario: `Developer Productivity with Claude`
- Bloom level: `analysis`
- Correct answer: `A`
- Explanation: A is correct because the documented pattern for handling tool failures without stopping the loop is to return `isError: true` in the result object rather than throwing an exception, which allows Claude to react to the failure and continue the agent loop. B is wrong because `readOnlyHint: true` signals that a tool has no side effects and enables parallel calls; it does not trigger automatic retries on failure. C is wrong because isolating the tool to a separate server does not change how exceptions propagate—throwing still terminates the loop regardless of server topology. D is wrong because removing the tool from `allowedTools` prevents Claude from calling it at all, which does not improve reliability.
- Source reference: Set isError: true instead of throwing to signal a tool failure so Claude can react to it without stopping the loop.
- Source files: `accp-study-guide/domain-2-tool-design-mcp/01-tool-interface-design.md`, `accp-study-guide/domain-2-tool-design-mcp/03-mcp-server-config.md`, `accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md`

### ACCP-025

- Domain: `Domain 2: Tool Design & MCP Integration`
- Chunk: `tool_design_and_mcp`
- Variant: `1`
- Scenario: `Developer Productivity with Claude`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the documented purpose of `readOnlyHint: true` is to signal that a tool has no side effects, which lets Claude call such tools in parallel rather than sequentially. A is wrong because how tools are listed in `allowedTools`—individually or via wildcard—controls permission, not execution parallelism. C is wrong because co-locating tools on the same server affects transport topology, not whether Claude chooses to parallelize calls. D is wrong because there is no documented `capabilities` field for declaring parallel support; this is an unsupported mechanism.
- Source reference: Set readOnlyHint: true on tools with no side effects to let Claude call tools in parallel.
- Source files: `accp-study-guide/domain-2-tool-design-mcp/01-tool-interface-design.md`, `accp-study-guide/domain-2-tool-design-mcp/03-mcp-server-config.md`, `accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md`

### ACCP-026

- Domain: `Domain 2: Tool Design & MCP Integration`
- Chunk: `tool_design_and_mcp`
- Variant: `2`
- Scenario: `Developer Productivity with Claude`
- Bloom level: `recall`
- Correct answer: `D`
- Explanation: D is correct because the SDK tool handler must return an object containing both a `content` array (required) and `isError: true` (optional flag) to signal a tool failure so Claude can react to it without halting the loop. B is incorrect because it describes returning `isError: true` inside the `content` array rather than as a sibling field, which does not match the documented return structure. A is incorrect because throwing an exception is explicitly contrasted with the preferred pattern of returning `isError: true`; C is incorrect because omitting `isError` and returning an empty `content` array does not communicate failure to Claude.
- Source reference: Handler must return an object with `content` (required array of result blocks) and optionally `isError: true` to signal a tool failure so Claude can react to it; return `isError: true` instead of throwing.
- Source files: `accp-study-guide/domain-2-tool-design-mcp/01-tool-interface-design.md`, `accp-study-guide/domain-2-tool-design-mcp/03-mcp-server-config.md`, `accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md`

### ACCP-027

- Domain: `Domain 2: Tool Design & MCP Integration`
- Chunk: `tool_design_and_mcp`
- Variant: `2`
- Scenario: `Developer Productivity with Claude`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because MCP tools follow the naming pattern `mcp__<server-name>__<tool-name>`, so the wildcard `mcp__github__*` grants all GitHub tools while `mcp__db__query` grants only the specific database tool needed. A is incorrect because `mcp__db__*` would grant access to all database tools, not just `query`, violating the least-privilege requirement. C is incorrect because the documented naming convention requires the `mcp__` prefix; entries like `github__*` would not match any tool names. D is incorrect because `mcp__*` would grant access to every tool across all connected servers, which is far broader than intended.
- Source reference: MCP tools follow the naming pattern `mcp__<server-name>__<tool-name>`; wildcards allow all tools from a server, e.g. `mcp__github__*` for all GitHub tools and `mcp__db__query` for only the query tool.
- Source files: `accp-study-guide/domain-2-tool-design-mcp/01-tool-interface-design.md`, `accp-study-guide/domain-2-tool-design-mcp/03-mcp-server-config.md`, `accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md`

### ACCP-028

- Domain: `Domain 2: Tool Design & MCP Integration`
- Chunk: `tool_design_and_mcp`
- Variant: `2`
- Scenario: `Developer Productivity with Claude`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because the SDK does not load filesystem settings by default; setting `settingSources: ["project"]` (Python: `setting_sources=["project"]`) is explicitly required for the `.mcp.json` file at the project root to be picked up. A is incorrect because the documented location for the config file is the project root, and moving it to the home directory is not described as a supported resolution. C is incorrect because adding a `type` field to server entries is unrelated to whether the SDK discovers the config file at all. D is incorrect because re-registering servers in code defeats the purpose of file-based configuration and does not resolve the root cause of the SDK not loading the file.
- Source reference: The SDK does not load filesystem settings by default; set `settingSources: ["project"]` in options for the `.mcp.json` file at the project root to be picked up.
- Source files: `accp-study-guide/domain-2-tool-design-mcp/01-tool-interface-design.md`, `accp-study-guide/domain-2-tool-design-mcp/03-mcp-server-config.md`, `accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md`

### ACCP-029

- Domain: `Domain 2: Tool Design & MCP Integration`
- Chunk: `tool_design_and_mcp`
- Variant: `2`
- Scenario: `Developer Productivity with Claude`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the documentation explicitly states that `permissionMode: "acceptEdits"` auto-approves only file edits and filesystem Bash commands, not MCP tools, which is why permission prompts still appear. A is incorrect because the `listChanged` capability controls tool-list-change notifications and has no documented effect on permission approval behavior. C is incorrect because `allowedTools` and `permissionMode` are independent mechanisms; `allowedTools` alone is sufficient to grant MCP access without requiring `permissionMode`. D is partially true in that `bypassPermissions` would suppress the prompts, but the documentation warns it disables all other safety prompts and is broader than necessary, making a wildcard in `allowedTools` the preferred solution rather than escalating to `bypassPermissions`.
- Source reference: `permissionMode: "acceptEdits"` does not auto-approve MCP tools (only file edits and filesystem Bash commands); a wildcard in `allowedTools` grants exactly the MCP server you want and nothing more.
- Source files: `accp-study-guide/domain-2-tool-design-mcp/01-tool-interface-design.md`, `accp-study-guide/domain-2-tool-design-mcp/03-mcp-server-config.md`, `accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md`

### ACCP-030

- Domain: `Domain 2: Tool Design & MCP Integration`
- Chunk: `tool_design_and_mcp`
- Variant: `2`
- Scenario: `Developer Productivity with Claude`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the documentation states that setting `readOnlyHint: true` on tools with no side effects is the mechanism that lets Claude call tools in parallel, directly addressing the sequential execution root cause. A is incorrect because using a wildcard in `allowedTools` controls permission scope but has no documented effect on whether Claude invokes tools sequentially or in parallel. C is incorrect because merging tools into one changes the API surface and removes composability; it solves the symptom rather than enabling the parallel execution pattern the SDK already supports. D is incorrect because splitting tools across separate servers is not documented as a mechanism for enabling parallel dispatch and introduces unnecessary architectural complexity.
- Source reference: Set `readOnlyHint: true` on tools with no side effects to let Claude call tools in parallel.
- Source files: `accp-study-guide/domain-2-tool-design-mcp/01-tool-interface-design.md`, `accp-study-guide/domain-2-tool-design-mcp/03-mcp-server-config.md`, `accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md`

### ACCP-031

- Domain: `Domain 3: Claude Code Configuration & Workflows`
- Chunk: `claude_code_workflows`
- Variant: `1`
- Scenario: `Code Generation with Claude Code`
- Bloom level: `recall`
- Correct answer: `B`
- Explanation: B is correct because `disable-model-invocation: true` prevents Claude from automatically loading the skill, reserving it for manual invocation via `/skill-name`. A is wrong because `user-invocable: false` hides the skill from the `/` menu but does not prevent Claude from triggering it automatically. C and D are incorrect because `allowed-tools` governs which tools run without permission prompts and `context: fork` controls whether the skill runs in a subagent context, neither of which affects automatic model invocation.
- Source reference: Frontmatter reference table: `disable-model-invocation` — Set to `true` to prevent Claude from automatically loading this skill. Use for workflows you want to trigger manually with `/name`.
- Source files: `accp-study-guide/domain-3-claude-code/03-skills.md`, `accp-study-guide/domain-3-claude-code/04-plan-mode.md`, `accp-study-guide/domain-3-claude-code/05-cli-flags.md`

### ACCP-032

- Domain: `Domain 3: Claude Code Configuration & Workflows`
- Chunk: `claude_code_workflows`
- Variant: `1`
- Scenario: `Code Generation with Claude Code`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because `context: fork` runs the skill in a forked subagent context (keeping the main session clean) and `disable-model-invocation: true` ensures Claude never triggers it automatically, requiring an explicit `/deploy` command. A is wrong because `user-invocable: false` would hide the skill from the `/` menu, making manual invocation impossible. C is wrong because `allowed-tools` only controls tool permissions and does not isolate execution in a subagent. D is wrong because `effort: high` sets the compute effort level and does not prevent automatic invocation.
- Source reference: Skills frontmatter: `context: fork` runs in a forked subagent context; `disable-model-invocation: true` prevents Claude from automatically loading the skill, reserving it for manual `/name` invocation.
- Source files: `accp-study-guide/domain-3-claude-code/03-skills.md`, `accp-study-guide/domain-3-claude-code/04-plan-mode.md`, `accp-study-guide/domain-3-claude-code/05-cli-flags.md`

### ACCP-033

- Domain: `Domain 3: Claude Code Configuration & Workflows`
- Chunk: `claude_code_workflows`
- Variant: `1`
- Scenario: `Code Generation with Claude Code`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because `--permission-mode plan` starts Claude in Plan Mode, which restricts it to read-only operations, uses `AskUserQuestion` to gather requirements, and produces an editable plan before any changes are made — exactly matching the stated need. A is wrong because `--bare` with `-p` runs a headless one-shot query that skips hooks, skills, and CLAUDE.md discovery, and does not support interactive plan refinement. C is wrong because `--dangerously-skip-permissions` bypasses permission prompts and allows writes, which is the opposite of a safe read-only exploration. D is wrong because `disable-model-invocation` is a skill frontmatter field unrelated to session-level plan mode behavior.
- Source reference: Plan Mode: `claude --permission-mode plan` instructs Claude to create a plan using read-only operations; Claude uses `AskUserQuestion` to gather requirements before proposing a plan.
- Source files: `accp-study-guide/domain-3-claude-code/03-skills.md`, `accp-study-guide/domain-3-claude-code/04-plan-mode.md`, `accp-study-guide/domain-3-claude-code/05-cli-flags.md`

### ACCP-034

- Domain: `Domain 3: Claude Code Configuration & Workflows`
- Chunk: `claude_code_workflows`
- Variant: `1`
- Scenario: `Code Generation with Claude Code`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because `--allowedTools` specifies the tools that execute without prompting for permission using the permission rule syntax, directly preventing mid-run blocks for only `Bash(eslint *)` and `Read` while leaving other tools subject to normal checks. A is wrong because `--dangerously-skip-permissions` bypasses all permission prompts across all tools, granting far broader access than required. C is wrong because `--tools` restricts which tools are available to the model entirely, rather than pre-approving specific tools to run without prompts — the table notes that `--allowedTools` is for permission-free execution while `--tools` restricts availability. D is wrong because appending a system prompt is a prompt-only guidance approach that does not deterministically suppress permission prompts in the runtime permission system.
- Source reference: CLI flags table: `--allowedTools` — Tools that execute without prompting for permission; to restrict which tools are available, use `--tools` instead.
- Source files: `accp-study-guide/domain-3-claude-code/03-skills.md`, `accp-study-guide/domain-3-claude-code/04-plan-mode.md`, `accp-study-guide/domain-3-claude-code/05-cli-flags.md`

### ACCP-035

- Domain: `Domain 3: Claude Code Configuration & Workflows`
- Chunk: `claude_code_workflows`
- Variant: `1`
- Scenario: `Code Generation with Claude Code`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the `paths` frontmatter field accepts glob patterns that limit when the skill is activated, causing Claude to auto-load it only when working with files that match those patterns, directly preventing context bloat in unrelated frontend sessions. A is wrong because `user-invocable: false` only hides the skill from the `/` menu and does not restrict automatic loading based on file context. D is wrong because `disable-model-invocation: true` prevents all automatic loading regardless of file context, which would also break the intended API-file sessions where automatic loading is desired. C is wrong because `effort: low` adjusts the compute effort level and has no effect on whether or when the skill is loaded into context.
- Source reference: Frontmatter reference: `paths` — Glob patterns that limit when this skill is activated; when set, Claude loads the skill automatically only when working with files matching the patterns.
- Source files: `accp-study-guide/domain-3-claude-code/03-skills.md`, `accp-study-guide/domain-3-claude-code/04-plan-mode.md`, `accp-study-guide/domain-3-claude-code/05-cli-flags.md`

### ACCP-036

- Domain: `Domain 3: Claude Code Configuration & Workflows`
- Chunk: `claude_code_workflows`
- Variant: `2`
- Scenario: `Code Generation with Claude Code`
- Bloom level: `recall`
- Correct answer: `B`
- Explanation: B is correct because the `disable-model-invocation: true` frontmatter field explicitly prevents Claude from automatically loading a skill, making it available only when the user manually invokes it with `/skill-name`. A (`user-invocable: false`) hides the skill from the `/` menu entirely rather than simply blocking automatic invocation, and C (`context: fork`) controls whether the skill runs in a forked subagent context, not whether Claude auto-triggers it. D is incorrect because `allowed-tools` governs which tools Claude may use without prompting when the skill is active, and an empty list would not block automatic loading.
- Source reference: Skills frontmatter reference: `disable-model-invocation` — set to `true` to prevent Claude from automatically loading this skill; use for workflows you want to trigger manually with `/name`.
- Source files: `accp-study-guide/domain-3-claude-code/03-skills.md`, `accp-study-guide/domain-3-claude-code/04-plan-mode.md`, `accp-study-guide/domain-3-claude-code/05-cli-flags.md`

### ACCP-037

- Domain: `Domain 3: Claude Code Configuration & Workflows`
- Chunk: `claude_code_workflows`
- Variant: `2`
- Scenario: `Code Generation with Claude Code`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because `disable-model-invocation: true` prevents Claude from auto-triggering the skill while `context: fork` runs it in a forked subagent context rather than inline, directly satisfying both requirements. A uses `user-invocable: false`, which hides the skill from the `/` menu rather than blocking automatic invocation, and `agent` alone does not prevent auto-loading. C sets an effort level and a fork context but does nothing to prevent automatic invocation, leaving the first requirement unmet. D prevents automatic invocation but `allowed-tools: Bash` only controls tool permissions within the skill and does not isolate execution into a subagent context.
- Source reference: Skills frontmatter: `disable-model-invocation: true` prevents automatic loading; `context: fork` runs the skill in a forked subagent context — both illustrated in the deploy skill example.
- Source files: `accp-study-guide/domain-3-claude-code/03-skills.md`, `accp-study-guide/domain-3-claude-code/04-plan-mode.md`, `accp-study-guide/domain-3-claude-code/05-cli-flags.md`

### ACCP-038

- Domain: `Domain 3: Claude Code Configuration & Workflows`
- Chunk: `claude_code_workflows`
- Variant: `2`
- Scenario: `Code Generation with Claude Code`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because `--permission-mode plan` restricts Claude to read-only operations (no file modifications), and `-p` runs the query non-interactively in headless/print mode that writes output to stdout, satisfying all three constraints with no unnecessary additions. A contradicts itself by pairing `plan` mode with `--dangerously-skip-permissions`, which bypasses permission checks and would allow writes, violating the read-only requirement. C uses `--bare`, which skips auto-discovery of skills and plugins and starts faster but does not enforce read-only plan mode, so file edits remain possible. D adds `--allow-dangerously-skip-permissions`, which inserts `bypassPermissions` into the `Shift+Tab` cycle — unnecessary overhead for a non-interactive CI call and a potential safety risk if the mode is inadvertently cycled.
- Source reference: Plan Mode docs: `claude --permission-mode plan -p "query"` runs a headless query in Plan Mode using read-only operations, suitable for CI analysis.
- Source files: `accp-study-guide/domain-3-claude-code/03-skills.md`, `accp-study-guide/domain-3-claude-code/04-plan-mode.md`, `accp-study-guide/domain-3-claude-code/05-cli-flags.md`

### ACCP-039

- Domain: `Domain 3: Claude Code Configuration & Workflows`
- Chunk: `claude_code_workflows`
- Variant: `2`
- Scenario: `Code Generation with Claude Code`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the frontmatter reference explicitly states that descriptions longer than 250 characters are truncated in the skill listing to reduce context usage, and Claude relies on the description to decide when to apply a skill — a truncated description degrades that signal, explaining both the display cutoff and the low auto-selection rate. A is incorrect because the `name` field affects the display label, not the description truncation or auto-selection logic; omitting `name` simply falls back to the directory name. C is incorrect because `user-invocable` defaults to `true`, not `false`, and has no relationship to description length. D invents a 300-character parse limit not documented in the source material; the documented threshold is 250 characters and the fix is trimming, not splitting.
- Source reference: Skills frontmatter reference: `description` — front-load the key use case; descriptions longer than 250 characters are truncated in the skill listing to reduce context usage.
- Source files: `accp-study-guide/domain-3-claude-code/03-skills.md`, `accp-study-guide/domain-3-claude-code/04-plan-mode.md`, `accp-study-guide/domain-3-claude-code/05-cli-flags.md`

### ACCP-040

- Domain: `Domain 3: Claude Code Configuration & Workflows`
- Chunk: `claude_code_workflows`
- Variant: `2`
- Scenario: `Code Generation with Claude Code`
- Bloom level: `analysis`
- Correct answer: `C`
- Explanation: C is correct because `--exclude-dynamic-system-prompt-sections` is specifically designed to move per-machine sections (working directory, environment info, memory paths, git status) out of the system prompt and into the first user message, making the system prompt identical across runners and maximizing prompt-cache reuse; the docs note it is intended for scripted, multi-user workloads used with `-p`. A uses `--append-system-prompt` to add shared text but does not remove the varying per-machine sections already in the default system prompt, so cache fragmentation persists. B (`--bare`) skips auto-discovery and reduces prompt size but does not relocate the dynamic per-machine sections that cause the fragmentation, and it strips useful tooling. D (`--system-prompt-file`) would replace the default system prompt entirely, which the question explicitly rules out as a requirement, and it requires maintaining a separate file rather than using a targeted flag.
- Source reference: `--exclude-dynamic-system-prompt-sections`: moves per-machine sections from the system prompt into the first user message, improving prompt-cache reuse across different users and machines running the same task; use with `-p` for scripted, multi-user workloads.
- Source files: `accp-study-guide/domain-3-claude-code/03-skills.md`, `accp-study-guide/domain-3-claude-code/04-plan-mode.md`, `accp-study-guide/domain-3-claude-code/05-cli-flags.md`

### ACCP-041

- Domain: `Domain 4: Prompt Engineering & Structured Output`
- Chunk: `structured_output_reliability`
- Variant: `1`
- Scenario: `Structured Data Extraction`
- Bloom level: `recall`
- Correct answer: `B`
- Explanation: B is correct because `tool_use` with an `input_schema` enforces schema compliance at the API level, eliminating JSON syntax errors such as missing commas, unbalanced braces, and invalid escapes entirely — the API will not return malformed JSON from a `tool_use` block. A relies on a plain prompt instruction, which the study content explicitly identifies as brittle and not a reliable enforcement mechanism. C addresses validation after the fact and catches errors the API already prevents when tool use is in place, and D using `tool_choice: 'auto'` allows the model to return plain text instead of a tool call, providing no syntax guarantee.
- Source reference: Tool use with JSON schemas is the most reliable mechanism for guaranteed-format structured output; plain prompts asking for JSON are brittle; the API will not return malformed JSON from a tool_use block.
- Source files: `accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md`, `accp-study-guide/domain-4-prompt-engineering/03-few-shot-prompting.md`, `accp-study-guide/domain-4-prompt-engineering/05-validation-retry-loops.md`, `accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md`

### ACCP-042

- Domain: `Domain 4: Prompt Engineering & Structured Output`
- Chunk: `structured_output_reliability`
- Variant: `1`
- Scenario: `Structured Data Extraction`
- Bloom level: `application`
- Correct answer: `C`
- Explanation: C is correct because the study content specifies that retry-with-error-feedback is most effective when the specific validation error is appended to the prompt, giving the model precise guidance to self-correct a semantic inconsistency it can fix when pointed out. A is explicitly identified as far less effective than targeted error feedback — generic retries do not guide the model toward the specific correction needed. B is unwarranted because the data is present in the document and the model can self-correct from feedback, making human review an unnecessary escalation, while D abandons the syntax-error guarantee that tool use provides without addressing the semantic root cause.
- Source reference: On retry, append the specific validation error to the prompt; generic 'please try again' retries are far less effective than targeted error messages like 'the total field does not equal the sum of line items.'
- Source files: `accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md`, `accp-study-guide/domain-4-prompt-engineering/03-few-shot-prompting.md`, `accp-study-guide/domain-4-prompt-engineering/05-validation-retry-loops.md`, `accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md`

### ACCP-043

- Domain: `Domain 4: Prompt Engineering & Structured Output`
- Chunk: `structured_output_reliability`
- Variant: `1`
- Scenario: `Structured Data Extraction`
- Bloom level: `application`
- Correct answer: `C`
- Explanation: C is correct because `tool_choice: 'any'` forces the model to call one of the available tools — guaranteeing structured output — while still allowing it to select the appropriate schema (invoice, receipt, or contract) based on the document content. A with `'auto'` allows the model to return plain text instead of a tool call, breaking the structured-output guarantee. B forces a single specific tool regardless of document type, which would apply the wrong schema to receipts and contracts, and D omitting `tool_choice` is equivalent to `'auto'` behavior and provides no enforcement that a tool will be called.
- Source reference: `tool_choice: 'any'` — the model must call a tool but can choose which one; use when you have multiple extraction schemas and don't know the document type in advance.
- Source files: `accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md`, `accp-study-guide/domain-4-prompt-engineering/03-few-shot-prompting.md`, `accp-study-guide/domain-4-prompt-engineering/05-validation-retry-loops.md`, `accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md`

### ACCP-044

- Domain: `Domain 4: Prompt Engineering & Structured Output`
- Chunk: `structured_output_reliability`
- Variant: `1`
- Scenario: `Structured Data Extraction`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the study content explicitly warns that aggregate metrics like '97% overall accuracy' can mask poor performance on specific document types or fields, and that teams must validate accuracy by document type and field segment before relying on confidence-based routing to reduce human review. A addresses confidence threshold tuning but skips the required per-segment analysis that would reveal whether the threshold is even the problem, and arbitrarily lowering the threshold without calibration data is not a principled fix. C misdiagnoses the issue as a syntax error when tool use already eliminates syntax errors, and D contradicts the study content's guidance that few-shot examples are a high-leverage technique for handling varied document structures — removing them would likely worsen performance.
- Source reference: Validate accuracy by document type AND by field segment before relying on confidence-based routing to reduce human review; aggregate metrics can mask severe per-segment problems.
- Source files: `accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md`, `accp-study-guide/domain-4-prompt-engineering/03-few-shot-prompting.md`, `accp-study-guide/domain-4-prompt-engineering/05-validation-retry-loops.md`, `accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md`

### ACCP-045

- Domain: `Domain 4: Prompt Engineering & Structured Output`
- Chunk: `structured_output_reliability`
- Variant: `1`
- Scenario: `Structured Data Extraction`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the study content prescribes exactly this pattern: adding `"other"` lets the model describe novel categories without silently misclassifying them, while adding `"unclear"` gives the model a correct answer for ambiguous cases instead of forcing a wrong choice among valid values — and the paired `detail` string field captures the descriptive information. A making the field nullable allows omission but does not give the model a way to signal novelty or ambiguity while still producing a structured value, and it does not address the misclassification problem. C replacing the enum with free text sacrifices the structural enforcement that makes downstream processing reliable and introduces inconsistency across documents. D adding few-shot examples for existing enum values improves accuracy on known categories but does nothing to handle genuinely novel supplier types not in the enum.
- Source reference: Extensible enums benefit from an 'other' enum value plus a separate detail string field for novel cases; adding 'unclear' as an enum gives the model a correct answer for ambiguous cases instead of forcing it to pick wrongly among valid categories.
- Source files: `accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md`, `accp-study-guide/domain-4-prompt-engineering/03-few-shot-prompting.md`, `accp-study-guide/domain-4-prompt-engineering/05-validation-retry-loops.md`, `accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md`

### ACCP-046

- Domain: `Domain 4: Prompt Engineering & Structured Output`
- Chunk: `structured_output_reliability`
- Variant: `2`
- Scenario: `Structured Data Extraction`
- Bloom level: `recall`
- Correct answer: `B`
- Explanation: B is correct because `tool_choice: "any"` forces the model to call one of the available tools while still allowing it to select the appropriate schema for the document type — exactly the behavior needed when document type is unknown but structured output is mandatory. A is wrong because `"auto"` permits the model to return plain text instead of calling a tool, which breaks the structured output guarantee; C is wrong because forcing a specific named tool is only appropriate when you need a deterministic single extraction, not multi-schema routing. D describes `"strict"` as a `tool_choice` value, which is not a documented `tool_choice` option — strict mode is a separate opt-in setting for schema enforcement, not a selection mechanism.
- Source reference: tool_choice 'any' forces the model to call a tool but lets it choose which one; use when you have multiple extraction schemas and don't know the document type in advance
- Source files: `accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md`, `accp-study-guide/domain-4-prompt-engineering/03-few-shot-prompting.md`, `accp-study-guide/domain-4-prompt-engineering/05-validation-retry-loops.md`, `accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md`

### ACCP-047

- Domain: `Domain 4: Prompt Engineering & Structured Output`
- Chunk: `structured_output_reliability`
- Variant: `2`
- Scenario: `Structured Data Extraction`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because the `"other"` plus detail pattern lets the model describe novel categories without being forced to silently misclassify them into an existing enum value — it is the documented approach for extensible categories. A would allow omission but would not give the model a correct path for novel values that are clearly present in the document, losing information rather than capturing it accurately. C changes tool selection behavior, which has no effect on enum misclassification within the schema. D attempts exhaustive enumeration but cannot anticipate all future vendor types and still leaves the model with no correct option when a genuinely novel type appears.
- Source reference: Extensible categories benefit from an 'other' enum value plus a separate detail string field, letting the model describe novel cases without silently misclassifying them
- Source files: `accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md`, `accp-study-guide/domain-4-prompt-engineering/03-few-shot-prompting.md`, `accp-study-guide/domain-4-prompt-engineering/05-validation-retry-loops.md`, `accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md`

### ACCP-048

- Domain: `Domain 4: Prompt Engineering & Structured Output`
- Chunk: `structured_output_reliability`
- Variant: `2`
- Scenario: `Structured Data Extraction`
- Bloom level: `application`
- Correct answer: `C`
- Explanation: C is correct because few-shot prompting with targeted examples for ambiguous cases and varied document structures is the documented highest-leverage technique when instructions alone produce inconsistent results — and including reasoning in each example teaches the model to generalize judgment, not just pattern-match. A adds a confidence field but does not address the root cause of inconsistent classification logic. B addresses JSON syntax errors, which are not the problem described — the issue is semantic inconsistency in which findings are flagged, not malformed output. D implements retries, but retries are only effective for self-correctable errors, not for systematic judgment inconsistency caused by insufficient example coverage.
- Source reference: Few-shot is the most effective technique for consistent output when detailed instructions alone produce inconsistent results; target examples at hard cases and include reasoning, not just input-output pairs
- Source files: `accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md`, `accp-study-guide/domain-4-prompt-engineering/03-few-shot-prompting.md`, `accp-study-guide/domain-4-prompt-engineering/05-validation-retry-loops.md`, `accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md`

### ACCP-049

- Domain: `Domain 4: Prompt Engineering & Structured Output`
- Chunk: `structured_output_reliability`
- Variant: `2`
- Scenario: `Structured Data Extraction`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the study content explicitly states that generic retry messages are far less effective than retries that include the specific validation error — the model needs to see the exact discrepancy (e.g., 'total $47.50 does not equal line item sum $45.00') to self-correct in a single additional round-trip. A is incorrect because strict mode enforces structural compliance and would reject output before validation runs, not after — it does not interfere with a retry that is already past schema validation. C would reduce fabrication pressure on required fields but would not fix the retry feedback problem and would also cause the pipeline to lose data when both fields are present. D switching to `"auto"` on retries would allow the model to bypass structured output entirely, which undermines the pipeline's schema compliance guarantee.
- Source reference: Retry-with-error-feedback: on retry, append the specific validation error to the prompt; generic 'please try again' retries are far less effective than targeted error messages
- Source files: `accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md`, `accp-study-guide/domain-4-prompt-engineering/03-few-shot-prompting.md`, `accp-study-guide/domain-4-prompt-engineering/05-validation-retry-loops.md`, `accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md`

### ACCP-050

- Domain: `Domain 4: Prompt Engineering & Structured Output`
- Chunk: `structured_output_reliability`
- Variant: `2`
- Scenario: `Structured Data Extraction`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the study content explicitly warns that aggregate accuracy metrics can mask severe per-segment failures, and that confidence thresholds must be calibrated against labeled validation sets by document type and field — not set to round numbers — otherwise high-confidence routing silently pushes errors into production. A is incorrect because tool use does not prevent confidence expression; it enforces schema compliance, which is unrelated to the calibration failure described. C identifies a retry gap, but the root cause is that errors were never detected in the first place due to uncalibrated confidence routing, not that retries were absent after detection. D mischaracterizes the problem — the study content recommends routing on worst-field confidence as the right default, so field-level scoring is the correct design, not a flaw.
- Source reference: Aggregate accuracy can mask poor performance on specific document types or fields; confidence thresholds must be calibrated against labeled validation sets by document type and field segment before relying on confidence-based routing
- Source files: `accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md`, `accp-study-guide/domain-4-prompt-engineering/03-few-shot-prompting.md`, `accp-study-guide/domain-4-prompt-engineering/05-validation-retry-loops.md`, `accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md`

### ACCP-051

- Domain: `Domain 3: Claude Code Configuration & Workflows`
- Chunk: `ci_cd_and_batching`
- Variant: `1`
- Scenario: `Claude Code for Continuous Integration`
- Bloom level: `recall`
- Correct answer: `B`
- Explanation: B is correct because the v1.0 breaking changes reference explicitly maps `direct_prompt` to `prompt` as its direct replacement in the GA release. A (`override_prompt`) was a separate beta input that is also replaced by `prompt` combined with GitHub variables, not the replacement for `direct_prompt` specifically. C (`claude_args`) is the consolidated field for CLI options such as `--max-turns` and `--model`, not for the primary prompt content, and D (`custom_instructions`) was a beta field that maps to `claude_args: --append-system-prompt` in v1.0.
- Source reference: Breaking Changes Reference table: `direct_prompt` maps to `prompt` in v1.0; `custom_instructions` maps to `claude_args: --append-system-prompt`
- Source files: `accp-study-guide/domain-3-claude-code/06-ci-cd-integration.md`, `accp-study-guide/domain-4-prompt-engineering/06-batch-processing.md`

### ACCP-052

- Domain: `Domain 3: Claude Code Configuration & Workflows`
- Chunk: `ci_cd_and_batching`
- Variant: `1`
- Scenario: `Claude Code for Continuous Integration`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because the Code Review example in the study content triggers on `pull_request` with `types: [opened, synchronize]` and provides a `prompt` field — the action then auto-detects automation mode and runs immediately without requiring a mention. A uses `issue_comment` triggers, which are designed for responding to `@claude` mentions rather than automatic PR-open events. C references `mode: agent`, which was a beta-only field that has been removed in v1.0 (mode is now auto-detected). D uses a scheduled cron trigger, which is suited for periodic reports rather than event-driven PR reviews.
- Source reference: Code Review example workflow: trigger on `pull_request` types opened/synchronize with a `prompt` field; mode is auto-detected based on configuration
- Source files: `accp-study-guide/domain-3-claude-code/06-ci-cd-integration.md`, `accp-study-guide/domain-4-prompt-engineering/06-batch-processing.md`

### ACCP-053

- Domain: `Domain 3: Claude Code Configuration & Workflows`
- Chunk: `ci_cd_and_batching`
- Variant: `1`
- Scenario: `Claude Code for Continuous Integration`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because the manual setup instructions list three sequential steps — install the app, add the API key secret, then copy the workflow file into `.github/workflows/` — making the workflow file the third and final required configuration step. A (tagging `@claude`) is described as a post-setup verification action, not a setup step itself. C (creating `CLAUDE.md`) is a best-practice recommendation for guiding Claude's behavior but is not listed as a required setup step. D is incorrect because the required permissions are Contents, Issues, and Pull requests read/write — not admin-level access.
- Source reference: Manual setup steps: (1) install Claude GitHub app, (2) add ANTHROPIC_API_KEY secret, (3) copy workflow file into `.github/workflows/`
- Source files: `accp-study-guide/domain-3-claude-code/06-ci-cd-integration.md`, `accp-study-guide/domain-4-prompt-engineering/06-batch-processing.md`

### ACCP-054

- Domain: `Domain 3: Claude Code Configuration & Workflows`
- Chunk: `ci_cd_and_batching`
- Variant: `1`
- Scenario: `Claude Code for Continuous Integration`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the study content explicitly states that API keys must never be committed to the repository and must instead be stored as GitHub Secrets referenced via `${{ secrets.ANTHROPIC_API_KEY }}` — this directly eliminates the root cause by removing the secret from source code. A rotates the key but does not fix the underlying practice of hardcoding credentials, and a `CLAUDE.md` rule has no enforcement power over workflow file authoring. C switching setup methods does not prevent a developer from later hardcoding a key, so it addresses process convenience rather than the root cause. D restricting permissions reduces blast radius but does not prevent the key from being exposed in version history, leaving the core vulnerability unresolved.
- Source reference: Security considerations: never commit API keys directly; always use GitHub Secrets referenced as `${{ secrets.ANTHROPIC_API_KEY }}` in workflow files
- Source files: `accp-study-guide/domain-3-claude-code/06-ci-cd-integration.md`, `accp-study-guide/domain-4-prompt-engineering/06-batch-processing.md`

### ACCP-055

- Domain: `Domain 3: Claude Code Configuration & Workflows`
- Chunk: `ci_cd_and_batching`
- Variant: `1`
- Scenario: `null`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the study content explicitly describes the Message Batches API as designed for large volumes of requests that do not require immediate responses, with a 50% cost reduction and higher throughput — all of which directly match the overnight, non-real-time scenario described. A is incorrect because the content states the Message Batches API is explicitly *not* eligible for Zero Data Retention, making compliance the wrong justification. C overstates the guarantee; the content states most batches finish in less than 1 hour, not within five minutes, and makes no absolute completion guarantee. D invents a per-run record limit for synchronous calls that is not stated anywhere in the study content.
- Source reference: Message Batches API: asynchronous processing, most batches finish in under 1 hour, 50% cost reduction, suited for tasks that do not require immediate responses; explicitly not eligible for Zero Data Retention
- Source files: `accp-study-guide/domain-3-claude-code/06-ci-cd-integration.md`, `accp-study-guide/domain-4-prompt-engineering/06-batch-processing.md`

### ACCP-056

- Domain: `Domain 3: Claude Code Configuration & Workflows`
- Chunk: `ci_cd_and_batching`
- Variant: `2`
- Scenario: `Claude Code for Continuous Integration`
- Bloom level: `recall`
- Correct answer: `B`
- Explanation: B is correct because the v1.0 breaking changes reference explicitly maps `direct_prompt` to `prompt` as its replacement in the GA release. A is incorrect because `claude_args` is the replacement for options like `max_turns`, `model`, and `allowed_tools`, not for the prompt text itself; C is incorrect because `override_prompt` was also a beta input that is replaced by `prompt` combined with GitHub variables, not a new v1.0 field. D is incorrect because `custom_instructions` was a beta field replaced by `claude_args: --append-system-prompt`, not by a standalone field.
- Source reference: Breaking Changes Reference table: `direct_prompt` maps to `prompt` in v1.0; `custom_instructions` maps to `claude_args: --append-system-prompt`
- Source files: `accp-study-guide/domain-3-claude-code/06-ci-cd-integration.md`, `accp-study-guide/domain-4-prompt-engineering/06-batch-processing.md`

### ACCP-057

- Domain: `Domain 3: Claude Code Configuration & Workflows`
- Chunk: `ci_cd_and_batching`
- Variant: `2`
- Scenario: `Claude Code for Continuous Integration`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because the Code Review example in the study content triggers on `pull_request` with types `[opened, synchronize]` and uses the `prompt` field to instruct Claude to review the diff automatically, matching the requirement for immediate, tag-free review. A is incorrect because relying on `issue_comment` events still requires a human to manually tag `@claude`, which does not satisfy the automatic requirement; C is incorrect because a nightly cron schedule does not provide per-PR review at open or update time. D is incorrect because `mode: agent` was a beta field that has been removed in v1.0 and is no longer a valid configuration option.
- Source reference: Code Review example: trigger on `pull_request` types `[opened, synchronize]` with `prompt` field for automated review without manual tagging
- Source files: `accp-study-guide/domain-3-claude-code/06-ci-cd-integration.md`, `accp-study-guide/domain-4-prompt-engineering/06-batch-processing.md`

### ACCP-058

- Domain: `Domain 3: Claude Code Configuration & Workflows`
- Chunk: `ci_cd_and_batching`
- Variant: `2`
- Scenario: `Claude Code for Continuous Integration`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because the manual setup instructions list three steps in order — install the GitHub app, add `ANTHROPIC_API_KEY` to secrets, and then copy the workflow file from `examples/claude.yml` into `.github/workflows/` — making the workflow file the final required step. A is incorrect because `/install-github-app` is the quickstart method and is explicitly an alternative to manual setup, not a step within it; C is incorrect because `mode: tag` was a beta configuration field that has been removed in v1.0, where mode is now auto-detected. D is incorrect because the required permissions are specifically Contents, Issues, and Pull requests at read and write level, not admin-level access.
- Source reference: Manual setup steps: (1) install Claude GitHub app, (2) add ANTHROPIC_API_KEY secret, (3) copy workflow file from examples/claude.yml into .github/workflows/
- Source files: `accp-study-guide/domain-3-claude-code/06-ci-cd-integration.md`, `accp-study-guide/domain-4-prompt-engineering/06-batch-processing.md`

### ACCP-059

- Domain: `Domain 3: Claude Code Configuration & Workflows`
- Chunk: `ci_cd_and_batching`
- Variant: `2`
- Scenario: `Claude Code for Continuous Integration`
- Bloom level: `analysis`
- Correct answer: `C`
- Explanation: C is correct because the study content explicitly states never to commit API keys directly to the repository and instructs teams to store the key as a repository secret named `ANTHROPIC_API_KEY` and reference it with `${{ secrets.ANTHROPIC_API_KEY }}`, which is the direct remedy for the described vulnerability. A is incorrect because `CLAUDE.md` governs code style and project standards, not secrets management, and adding a policy section there does not remove an already-exposed key; B is incorrect because the trigger event type does not determine whether a hardcoded key in the YAML is exposed — the key is visible in the file regardless of trigger. D is incorrect because revoking app permissions addresses what the app can do with repository contents but does not remove the exposed plaintext key from the committed workflow file.
- Source reference: Security considerations: never commit API keys directly; always use GitHub Secrets and reference with `${{ secrets.ANTHROPIC_API_KEY }}`
- Source files: `accp-study-guide/domain-3-claude-code/06-ci-cd-integration.md`, `accp-study-guide/domain-4-prompt-engineering/06-batch-processing.md`

### ACCP-060

- Domain: `Domain 3: Claude Code Configuration & Workflows`
- Chunk: `ci_cd_and_batching`
- Variant: `2`
- Scenario: `null`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the study content states the Message Batches API is well-suited to tasks that do not require immediate responses, processes large volumes efficiently, and reduces costs by 50% — all of which apply directly to a 10,000-request historical documentation workload. A is incorrect because requiring two-second real-time responses is precisely the scenario where the Batches API is a poor fit, since it is designed for asynchronous processing where immediate responses are not needed; C is incorrect because the study content explicitly states the Message Batches API is not eligible for Zero Data Retention, making it unsuitable if ZDR is a requirement. D is incorrect because the study content does not state any hard request-count ceiling for synchronous API calls; the Batches API advantage is cost and throughput efficiency, not a technical impossibility of sequential calls.
- Source reference: Message Batches API is well-suited to tasks that do not require immediate responses, reduces costs by 50%, and is not eligible for Zero Data Retention
- Source files: `accp-study-guide/domain-3-claude-code/06-ci-cd-integration.md`, `accp-study-guide/domain-4-prompt-engineering/06-batch-processing.md`

### ACCP-061

- Domain: `Domain 4: Prompt Engineering & Structured Output`
- Chunk: `structured_output_tool_choice`
- Variant: `1`
- Scenario: `Structured Data Extraction`
- Bloom level: `recall`
- Correct answer: `B`
- Explanation: B is correct because `tool_choice: "auto"` means the model MAY return text instead of calling a tool, making tool calls optional rather than guaranteed. A describes `tool_choice: "any"`, which forces the model to call a tool but lets it choose which one; C describes the named-tool form `{"type": "tool", "name": "..."}`, which forces a specific tool. D conflates `tool_choice` semantics with strict mode, which is a separate opt-in setting unrelated to whether a tool call is required.
- Source reference: tool_choice semantics: 'auto' — the model MAY return text instead of calling a tool; use when tool calls are optional
- Source files: `accp-study-guide/domain-4-prompt-engineering/01-tool-use-structured-output.md`, `accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md`

### ACCP-062

- Domain: `Domain 4: Prompt Engineering & Structured Output`
- Chunk: `structured_output_tool_choice`
- Variant: `1`
- Scenario: `Structured Data Extraction`
- Bloom level: `application`
- Correct answer: `C`
- Explanation: C is correct because `tool_choice: "any"` forces the model to produce structured output while still allowing it to select the extraction tool that matches the document type, which is exactly the use case described. A uses `"auto"`, which allows the model to return plain text and therefore does not guarantee structured output. B forces a single named tool, which would apply the invoice schema to receipts and contracts and produce incorrect or ill-formed extractions. D leaves tool invocation optional and relies on prompt guidance alone, which is the brittle approach the study content explicitly warns against.
- Source reference: tool_choice 'any' — the model MUST call a tool but can choose which one; use when you have multiple extraction schemas and don't know the document type in advance
- Source files: `accp-study-guide/domain-4-prompt-engineering/01-tool-use-structured-output.md`, `accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md`

### ACCP-063

- Domain: `Domain 4: Prompt Engineering & Structured Output`
- Chunk: `structured_output_tool_choice`
- Variant: `1`
- Scenario: `Structured Data Extraction`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because the study content explicitly states that strict mode enforces structural compliance — required fields present, correct types, valid enum values — but does not enforce semantic correctness, and line items not summing to the total is a semantic error that type-checking cannot catch. A is wrong because strict mode has no mechanism to validate cross-field arithmetic relationships. C is wrong because making `order_total` required only ensures a value is present, not that it is arithmetically correct; required fields can still contain fabricated or misread values. D may be a reasonable engineering workaround but is not the explanation for why strict mode fails to address the root cause, and the question asks for the most accurate assessment of the proposal.
- Source reference: Strict mode enforces structural compliance but does not enforce semantic correctness — values can still be wrong; e.g., line items that don't sum to the total field
- Source files: `accp-study-guide/domain-4-prompt-engineering/01-tool-use-structured-output.md`, `accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md`

### ACCP-064

- Domain: `Domain 4: Prompt Engineering & Structured Output`
- Chunk: `structured_output_tool_choice`
- Variant: `1`
- Scenario: `Structured Data Extraction`
- Bloom level: `analysis`
- Correct answer: `C`
- Explanation: C is correct because the study content prescribes the `"other"` enum value plus a separate `detail` string field as the solution for extensible categories, allowing the model to signal an unrecognized type without silently misclassifying it into the nearest valid enum value. A does not solve the core problem because the set of future contract types is unknown and the model will still misclassify anything outside the enumerated list. B makes the field optional, which prevents fabrication but also loses the contract-type signal entirely for novel documents, breaking routing for all unrecognized types rather than surfacing them. D removes the schema constraint entirely, which sacrifices the consistency and comparability benefits of a controlled vocabulary and introduces the same free-text parsing problems that structured output is meant to eliminate.
- Source reference: Extensible categories benefit from an 'other' enum value plus a separate detail string field, letting the model describe novel cases without silently misclassifying them
- Source files: `accp-study-guide/domain-4-prompt-engineering/01-tool-use-structured-output.md`, `accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md`

### ACCP-065

- Domain: `Domain 4: Prompt Engineering & Structured Output`
- Chunk: `structured_output_tool_choice`
- Variant: `1`
- Scenario: `Structured Data Extraction`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the study content directly states that required fields force the model to produce a value, which encourages fabrication when the source document doesn't contain the data, and that optional or nullable fields let the model omit data that isn't present — exactly matching the described failure mode. A is wrong because strict mode enforces structural compliance and cannot prevent the model from fabricating a syntactically valid value; the problem is semantic, not structural. C is partially relevant for ambiguous categorical fields but `"unclear"` as an enum value is not applicable to free-form fields like `tax_id` or `payment_terms`, and would not address the root cause across all three field types. D addresses format consistency for data that is present, not the fabrication of data that is entirely absent from the source document.
- Source reference: Required fields force the model to produce a value, which encourages fabrication when the source document doesn't contain the data; optional/nullable fields let the model omit data that isn't present
- Source files: `accp-study-guide/domain-4-prompt-engineering/01-tool-use-structured-output.md`, `accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md`

### ACCP-066

- Domain: `Domain 4: Prompt Engineering & Structured Output`
- Chunk: `structured_output_tool_choice`
- Variant: `2`
- Scenario: `Structured Data Extraction`
- Bloom level: `recall`
- Correct answer: `C`
- Explanation: C is correct because the study content explicitly states that `{"type": "tool", "name": "extract_metadata"}` forces a specific tool to run deterministically, which is the required behavior when downstream enrichment steps depend on its output. A (`"auto"`) is wrong because it allows the model to return plain text instead of calling any tool, and B (`"any"`) is wrong because it forces a tool call but lets the model choose which tool from the available set rather than guaranteeing the specific one. D (`{"type": "required", "name": "..."}`), while superficially plausible, is not a documented `tool_choice` form in the supplied content and is therefore unsupported.
- Source reference: tool_choice semantics: {"type": "tool", "name": "extract_metadata"} forces a specific tool; use when a specific extraction must run deterministically before enrichment steps that depend on its output.
- Source files: `accp-study-guide/domain-4-prompt-engineering/01-tool-use-structured-output.md`, `accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md`

### ACCP-067

- Domain: `Domain 4: Prompt Engineering & Structured Output`
- Chunk: `structured_output_tool_choice`
- Variant: `2`
- Scenario: `Structured Data Extraction`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because the study content defines `"any"` as the setting to use when you have multiple extraction schemas and don't know the document type in advance — it forces a tool call (guaranteeing structured output) while letting the model pick the right schema. A (`"auto"`) is wrong because it permits the model to return plain text instead of calling a tool, violating the structured-output guarantee; C is wrong because pinning a single tool name forces every document through the invoice schema regardless of type, which defeats the multi-schema design. D is wrong because plain prompt instructions for JSON are described in the source as brittle and do not provide API-level enforcement.
- Source reference: tool_choice 'any': model MUST call a tool but can choose which one; use when you have multiple extraction schemas and don't know the document type in advance.
- Source files: `accp-study-guide/domain-4-prompt-engineering/01-tool-use-structured-output.md`, `accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md`

### ACCP-068

- Domain: `Domain 4: Prompt Engineering & Structured Output`
- Chunk: `structured_output_tool_choice`
- Variant: `2`
- Scenario: `Structured Data Extraction`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because the study content explicitly states that strict mode eliminates syntax errors but does not prevent semantic errors such as values that type-check but are numerically inconsistent with related fields; a downstream validation step is the appropriate remedy for semantic correctness. A is wrong because disabling strict mode reduces structural guarantees and does nothing to catch the semantic mismatch; C is wrong because making `total_value` optional would allow the model to omit the field entirely rather than correcting the calculation error. D is wrong because changing `tool_choice` to `"any"` affects which tool is selected, not how numeric values are computed or validated within a tool's output.
- Source reference: Strict mode enforces structural compliance but does not enforce semantic correctness — values can still be wrong, e.g., line items that don't sum to the total field.
- Source files: `accp-study-guide/domain-4-prompt-engineering/01-tool-use-structured-output.md`, `accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md`

### ACCP-069

- Domain: `Domain 4: Prompt Engineering & Structured Output`
- Chunk: `structured_output_tool_choice`
- Variant: `2`
- Scenario: `Structured Data Extraction`
- Bloom level: `analysis`
- Correct answer: `C`
- Explanation: C is correct because the study content describes the 'other + detail' pattern specifically for extensible categories: adding an `"other"` enum value plus a separate detail string field lets the model describe novel cases without silently misclassifying them into an incorrect known category. A is wrong because expanding the enum to observed pilot data still leaves the schema brittle against future novel types that weren't in the pilot; B is wrong because a free-form string removes all categorical constraint and breaks downstream reporting that depends on a controlled vocabulary. D is wrong because omitting the field entirely discards the category information rather than preserving it in a structured, queryable form.
- Source reference: Extensible enums with 'other' + detail: add 'other' plus a detail string for categories where new values may appear, letting the model describe novel cases without silently misclassifying them.
- Source files: `accp-study-guide/domain-4-prompt-engineering/01-tool-use-structured-output.md`, `accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md`

### ACCP-070

- Domain: `Domain 4: Prompt Engineering & Structured Output`
- Chunk: `structured_output_tool_choice`
- Variant: `2`
- Scenario: `Structured Data Extraction`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the study content directly states that required fields force the model to produce a value, which encourages fabrication when the source document doesn't contain the data; making the field optional/nullable lets the model omit data that isn't present instead of hallucinating it. A is wrong because strict mode enforces structural compliance and does not cause fabrication — it has no mechanism to make the model invent values; C is wrong because adding a regex pattern constraint still requires the model to produce a value for a required field, which does not eliminate the incentive to fabricate. D is wrong because `tool_choice` governs which tool is called, not whether required fields cause the model to hallucinate values within the tool's input schema.
- Source reference: Required vs optional fields: required fields force the model to produce a value, which encourages fabrication when the source document doesn't contain the data; optional/nullable fields let the model omit data that isn't present.
- Source files: `accp-study-guide/domain-4-prompt-engineering/01-tool-use-structured-output.md`, `accp-study-guide/domain-4-prompt-engineering/02-json-schema-design.md`

### ACCP-071

- Domain: `Domain 2: Tool Design & MCP Integration`
- Chunk: `developer_productivity_tools`
- Variant: `1`
- Scenario: `Developer Productivity with Claude`
- Bloom level: `recall`
- Correct answer: `B`
- Explanation: B is correct because `Glob` is designed for file path pattern matching — finding files by name or extension (e.g., `**/*.test.tsx`) — which is exactly the task described. A is wrong because `Grep` searches file *contents* for patterns, not filenames, and C is wrong because `Read` loads the full content of a file whose path is already known rather than discovering files by pattern. D is wrong because `Edit` performs targeted in-file modifications using unique text matching and has no file-discovery capability.
- Source reference: Glob: file path pattern matching — find files by name or extension patterns (e.g., **/*.test.tsx). Grep: content search — search file contents for patterns.
- Source files: `accp-study-guide/domain-2-tool-design-mcp/05-built-in-tools.md`, `accp-study-guide/domain-3-claude-code/04-plan-mode.md`, `accp-study-guide/domain-5-context-reliability/01-context-window-management.md`

### ACCP-072

- Domain: `Domain 2: Tool Design & MCP Integration`
- Chunk: `developer_productivity_tools`
- Variant: `1`
- Scenario: `Developer Productivity with Claude`
- Bloom level: `application`
- Correct answer: `C`
- Explanation: C is correct because the recommended pattern for incremental codebase understanding is to start with `Grep` to find entry points and then use `Read` to follow imports and trace flows — rather than reading all files upfront. A and B both represent the anti-pattern of blind top-down reading: using `Read` on many files when `Grep` would answer the same question in far fewer calls. D misapplies Plan Mode; while Plan Mode supports code exploration, accepting a plan without refinement bypasses the iterative clarification (`AskUserQuestion`) that makes it valuable.
- Source reference: Incremental codebase understanding: start with Grep to find entry points, then use Read to follow imports and trace flows — rather than reading all files upfront. Blind top-down reading is the anti-pattern.
- Source files: `accp-study-guide/domain-2-tool-design-mcp/05-built-in-tools.md`, `accp-study-guide/domain-3-claude-code/04-plan-mode.md`, `accp-study-guide/domain-5-context-reliability/01-context-window-management.md`

### ACCP-073

- Domain: `Domain 2: Tool Design & MCP Integration`
- Chunk: `developer_productivity_tools`
- Variant: `1`
- Scenario: `Developer Productivity with Claude`
- Bloom level: `application`
- Correct answer: `C`
- Explanation: C is correct because when `Edit` fails due to non-unique text matches, the documented fallback pattern is to use `Read` to load the full file contents followed by `Write` to replace the file — this bypasses the uniqueness constraint entirely. A is wrong because retrying `Edit` with the same non-unique `old_string` will continue to fail for the same reason. B is wrong because `Grep` is a content-search tool and does not resolve the uniqueness problem that caused `Edit` to fail. D is wrong because `Glob` matches files by name pattern and cannot search or modify file contents.
- Source reference: Fallback pattern: when Edit fails due to non-unique text matches, use Read + Write as a reliable fallback for file modifications. The old_string must be unique in the file, otherwise the edit fails.
- Source files: `accp-study-guide/domain-2-tool-design-mcp/05-built-in-tools.md`, `accp-study-guide/domain-3-claude-code/04-plan-mode.md`, `accp-study-guide/domain-5-context-reliability/01-context-window-management.md`

### ACCP-074

- Domain: `Domain 2: Tool Design & MCP Integration`
- Chunk: `developer_productivity_tools`
- Variant: `1`
- Scenario: `Developer Productivity with Claude`
- Bloom level: `analysis`
- Correct answer: `A`
- Explanation: A is correct because Plan Mode (`--permission-mode plan`) restricts Claude to read-only analysis while allowing interactive refinement through follow-up prompts, and `Ctrl+G` explicitly opens the plan in the default text editor for direct editing before Claude proceeds. B is wrong because `auto-accept` mode applies changes immediately, which contradicts the requirement to plan before touching any files. C is wrong because while `defaultMode: plan` is a valid configuration, Plan Mode uses `AskUserQuestion` to *gather* requirements — it does not automatically resolve all ambiguities without user input, so skipping follow-ups undermines the interactive iteration goal. D is wrong because headless mode (`-p`) is designed for non-interactive queries and would not support the iterative, editor-based refinement workflow described.
- Source reference: Plan Mode instructs Claude to analyze the codebase with read-only operations. Press Ctrl+G to open the plan in your default text editor, where you can edit it directly before Claude proceeds. Claude uses AskUserQuestion to gather requirements and clarify goals before proposing a plan.
- Source files: `accp-study-guide/domain-2-tool-design-mcp/05-built-in-tools.md`, `accp-study-guide/domain-3-claude-code/04-plan-mode.md`, `accp-study-guide/domain-5-context-reliability/01-context-window-management.md`

### ACCP-075

- Domain: `Domain 2: Tool Design & MCP Integration`
- Chunk: `developer_productivity_tools`
- Variant: `1`
- Scenario: `Developer Productivity with Claude`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the long-context prompting guidance specifies placing longform data at the top of the prompt above the query and instructions (which can improve response quality by up to 30%), structuring multiple documents with `<document>` XML tags and metadata subtags, and asking Claude to quote relevant parts first to cut through noise. A is the direct anti-pattern — placing documents at the bottom after instructions is explicitly what the guidance warns against. C is not supported by the study content as a recommended technique and risks discarding the very details that Claude is missing. D misapplies `Grep`, which is a file-content search tool for codebases, not a mechanism for restructuring prompt inputs.
- Source reference: Put longform data at the top: place long documents above your query and instructions — queries at the end can improve response quality by up to 30%. Structure document content with XML tags. Ask Claude to quote relevant parts of documents first before carrying out its task.
- Source files: `accp-study-guide/domain-2-tool-design-mcp/05-built-in-tools.md`, `accp-study-guide/domain-3-claude-code/04-plan-mode.md`, `accp-study-guide/domain-5-context-reliability/01-context-window-management.md`

### ACCP-076

- Domain: `Domain 2: Tool Design & MCP Integration`
- Chunk: `developer_productivity_tools`
- Variant: `2`
- Scenario: `Developer Productivity with Claude`
- Bloom level: `recall`
- Correct answer: `B`
- Explanation: B is correct because `Glob` is designed for file path pattern matching — finding files by name or extension patterns such as `**/*.test.tsx` — which is exactly the task described. A is wrong because `Grep` searches file *contents* for patterns, not file names, and C is wrong because `Read` loads the full contents of a specific file rather than discovering files by naming pattern. D is wrong because `Edit` performs targeted in-file modifications using unique text matching and has no file-discovery capability.
- Source reference: Glob — file path pattern matching. Find files by name or extension patterns (e.g., **/*.test.tsx). Grep — content search. Search file contents for patterns.
- Source files: `accp-study-guide/domain-2-tool-design-mcp/05-built-in-tools.md`, `accp-study-guide/domain-3-claude-code/04-plan-mode.md`, `accp-study-guide/domain-5-context-reliability/01-context-window-management.md`

### ACCP-077

- Domain: `Domain 2: Tool Design & MCP Integration`
- Chunk: `developer_productivity_tools`
- Variant: `2`
- Scenario: `Developer Productivity with Claude`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because the recommended pattern for incremental codebase understanding is to start with `Grep` to find entry points and call sites, then use `Read` to follow imports and trace flows — rather than reading all files upfront, which is the documented anti-pattern. A is wrong because using `Read` on many files when `Grep` would answer the same question wastes tokens and is explicitly called out as an anti-pattern, and C is wrong because creating a temporary index via `Write` adds unnecessary steps that `Grep` handles directly. D is wrong because `Edit` is a modification tool, not a search tool, and using it for discovery risks unintended changes to the codebase.
- Source reference: Incremental codebase understanding: start with Grep to find entry points, then use Read to follow imports and trace flows — rather than reading all files upfront. Blind top-down reading is the anti-pattern.
- Source files: `accp-study-guide/domain-2-tool-design-mcp/05-built-in-tools.md`, `accp-study-guide/domain-3-claude-code/04-plan-mode.md`, `accp-study-guide/domain-5-context-reliability/01-context-window-management.md`

### ACCP-078

- Domain: `Domain 2: Tool Design & MCP Integration`
- Chunk: `developer_productivity_tools`
- Variant: `2`
- Scenario: `Developer Productivity with Claude`
- Bloom level: `application`
- Correct answer: `C`
- Explanation: C is correct because when `Edit` fails due to non-unique text matches, the documented fallback pattern is to use `Read` to load the full file contents followed by `Write` to replace the file with the corrected version. A is wrong because shortening `old_string` makes the match *less* unique, not more, and does not resolve the root cause; B is wrong because `Grep` does not return line-addressable edit targets and chaining multiple `Edit` calls on non-unique text will continue to fail. D is wrong because `Glob` matches files by name pattern and cannot resolve the uniqueness problem within a single file.
- Source reference: Fallback pattern: when Edit fails due to non-unique text matches, use Read + Write as a reliable fallback for file modifications.
- Source files: `accp-study-guide/domain-2-tool-design-mcp/05-built-in-tools.md`, `accp-study-guide/domain-3-claude-code/04-plan-mode.md`, `accp-study-guide/domain-5-context-reliability/01-context-window-management.md`

### ACCP-079

- Domain: `Domain 2: Tool Design & MCP Integration`
- Chunk: `developer_productivity_tools`
- Variant: `2`
- Scenario: `Developer Productivity with Claude`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because reading all files under `src/` before searching is the documented anti-pattern — using `Read` on many files when `Grep` would answer the same question in one call wastes tokens and is the direct root cause of both the slowness and context limit pressure. A is wrong because plan mode restricts writes but does not change which files are read or reduce token usage from bulk `Read` calls; C is wrong because while a broad `Glob` pattern could include extra files, the described root cause is the upfront bulk-read strategy, not the file-discovery step. D is wrong because XML document tagging is a long-context prompting best practice for inputs already in context and does not address the upstream problem of reading unnecessary files in the first place.
- Source reference: Anti-pattern: using Read on many files when Grep would answer the same question in one call. Incremental codebase understanding: start with Grep to find entry points, then use Read to follow imports.
- Source files: `accp-study-guide/domain-2-tool-design-mcp/05-built-in-tools.md`, `accp-study-guide/domain-3-claude-code/04-plan-mode.md`, `accp-study-guide/domain-5-context-reliability/01-context-window-management.md`

### ACCP-080

- Domain: `Domain 2: Tool Design & MCP Integration`
- Chunk: `developer_productivity_tools`
- Variant: `2`
- Scenario: `Developer Productivity with Claude`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the long-context prompting guidance explicitly states that placing longform data near the top of the prompt — above the query and instructions — can improve performance significantly, and that asking Claude to quote relevant parts first helps it cut through noise in large documents. A is wrong because placing the document at the *bottom* is the opposite of the recommended structure, and asking for summaries rather than quotes removes the grounding mechanism that improves accuracy; C is wrong because artificially fragmenting a single document into many small reads across turns does not reflect the documented strategy and adds coordination overhead. D is wrong because `Glob` and `Edit` are file-system tools, not prompting strategies, and pre-annotating with `Edit` is an unsupported workaround that does not address the underlying context-ordering problem.
- Source reference: Put longform data at the top: place long documents near the top of your prompt, above your query and instructions. Ground responses in quotes: ask Claude to quote relevant parts of the documents first before carrying out its task.
- Source files: `accp-study-guide/domain-2-tool-design-mcp/05-built-in-tools.md`, `accp-study-guide/domain-3-claude-code/04-plan-mode.md`, `accp-study-guide/domain-5-context-reliability/01-context-window-management.md`

### ACCP-081

- Domain: `Domain 5: Context Management & Reliability`
- Chunk: `human_review_and_confidence`
- Variant: `1`
- Scenario: `Structured Data Extraction`
- Bloom level: `recall`
- Correct answer: `B`
- Explanation: B is correct because stratified random sampling is specifically designed to measure error rates in high-confidence extractions and detect novel error patterns — such as a new document template the model handles poorly — that were not present in the original validation set. A is wrong because stratified sampling is a measurement tool for ongoing accuracy monitoring, not a filter to reduce review volume, and D is out of scope since fine-tuning and training are not covered by this material. C is wrong because the content describes recalibrating confidence thresholds using labeled validation sets, not adjusting model weights, which is a training-time concern outside ACCP scope.
- Source reference: Stratified random sampling catches novel error patterns that were not in the original validation set and serves as the ongoing error-rate measurement mechanism after deployment.
- Source files: `accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md`, `accp-study-guide/domain-5-context-reliability/03-human-review-workflows.md`

### ACCP-082

- Domain: `Domain 5: Context Management & Reliability`
- Chunk: `human_review_and_confidence`
- Variant: `1`
- Scenario: `Structured Data Extraction`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because the content explicitly states that teams must validate accuracy by document type AND by field segment before using confidence-based routing to reduce human review — a 97% aggregate figure can mask a segment with only 70% accuracy, and skipping this validation will silently push errors into production. A is wrong because thresholds should be derived empirically from labeled validation data, not set to a round number, and C is wrong because high aggregate accuracy is explicitly identified as a misleading signal that can hide per-segment failures. D is wrong because averaging field-level confidence into a single score recreates the same masking problem as aggregate accuracy metrics.
- Source reference: Validate accuracy by document type AND by field segment before relying on confidence-based routing to reduce human review; a 97% overall figure is compatible with 70% accuracy on a minority segment.
- Source files: `accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md`, `accp-study-guide/domain-5-context-reliability/03-human-review-workflows.md`

### ACCP-083

- Domain: `Domain 5: Context Management & Reliability`
- Chunk: `human_review_and_confidence`
- Variant: `1`
- Scenario: `Structured Data Extraction`
- Bloom level: `application`
- Correct answer: `C`
- Explanation: C is correct because the content explicitly recommends having the model output confidence per field and routing based on the weakest relevant field rather than an overall score, which directly catches 'mostly correct but one critical field is a guess' cases like the line-item problem described. A is wrong because globally lowering the threshold wastes reviewer capacity on easy high-confidence cases without targeting the specific failing field, and B addresses a symptom (detecting the arithmetic error after the fact) rather than the root cause (the routing signal not reflecting field-level uncertainty). D is wrong because increasing the sampling rate is a measurement mechanism for detecting drift, not a fix for a routing architecture that lacks field-level granularity.
- Source reference: Route the document based on the weakest relevant field rather than an overall score — this catches 'mostly correct but one critical field is a guess' cases.
- Source files: `accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md`, `accp-study-guide/domain-5-context-reliability/03-human-review-workflows.md`

### ACCP-084

- Domain: `Domain 5: Context Management & Reliability`
- Chunk: `human_review_and_confidence`
- Variant: `1`
- Scenario: `Structured Data Extraction`
- Bloom level: `analysis`
- Correct answer: `A`
- Explanation: A is correct because the content explicitly identifies 'rubber-stamping' — reviewers always agreeing with the model — as a signal that the review threshold is too conservative, meaning reviewers are seeing easy cases while genuinely uncertain or erroneous extractions are passing through auto-accept and reaching downstream users. B is wrong because the content warns that confidence calibration drifts over time rather than improving passively, and increasing downstream errors directly contradicts the premise of improved calibration. C and D are wrong because neither reviewer backlog nor an initially high sampling rate explains why reviewers consistently agree with the model while errors simultaneously increase in production — the pattern is diagnostic of misrouted review traffic, not throughput or sampling-rate issues.
- Source reference: If reviewers always agree with the model on the cases they see, the review threshold is too conservative and reviewer capacity is being wasted on easy cases.
- Source files: `accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md`, `accp-study-guide/domain-5-context-reliability/03-human-review-workflows.md`

### ACCP-085

- Domain: `Domain 5: Context Management & Reliability`
- Chunk: `human_review_and_confidence`
- Variant: `1`
- Scenario: `Structured Data Extraction`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the content explicitly identifies 'treating confidence as a single gate' as a common failure mode, noting that a lone threshold over a single confidence number ignores document novelty, source quality, and semantic validation signals — and that ambiguous or contradictory source documents warrant human review even when the model reports high confidence. A is wrong because the content does not restrict confidence scoring to structured document types and makes no such claim about contracts requiring a prior classification step. C is wrong because the content recommends labeled validation sets as the correct approach to calibration rather than characterizing them as impractical, and D is wrong because the content explicitly advocates for three or four routing tiers precisely because a two-tier design cannot distinguish audit sampling from full human review or escalation.
- Source reference: Treating confidence as a single gate is a common failure mode: a lone threshold over a single confidence number ignores document novelty, source quality, and semantic validation signals.
- Source files: `accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md`, `accp-study-guide/domain-5-context-reliability/03-human-review-workflows.md`

### ACCP-086

- Domain: `Domain 5: Context Management & Reliability`
- Chunk: `human_review_and_confidence`
- Variant: `2`
- Scenario: `Structured Data Extraction`
- Bloom level: `recall`
- Correct answer: `B`
- Explanation: B is correct because stratified random sampling is explicitly described as the technique for measuring error rates in high-confidence extractions and catching novel error patterns that emerge after deployment, with proportional sampling across strata so rare document types still get reviewed. A is incorrect because stratified sampling is a measurement mechanism, not a filter that reduces review volume, and D is incorrect because the sampling feeds ongoing accuracy measurement, not expert escalation routing. C is incorrect because the study content does not support using stratified samples for model retraining; recalibration refers to adjusting routing thresholds against labeled validation sets, not retraining the model.
- Source reference: Stratified random sampling is the technique for measuring error rates in high-confidence extractions and detecting novel error patterns that may emerge after deployment — sampling proportionally across strata so rare strata still get reviewed.
- Source files: `accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md`, `accp-study-guide/domain-5-context-reliability/03-human-review-workflows.md`

### ACCP-087

- Domain: `Domain 5: Context Management & Reliability`
- Chunk: `human_review_and_confidence`
- Variant: `2`
- Scenario: `Structured Data Extraction`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because the study content specifically recommends outputting confidence per field rather than per document, and routing based on the weakest relevant field to catch 'mostly correct but one critical field is a guess' cases — exactly the pattern described here where vendor names are fine but line items fail. A is incorrect because lowering a single aggregate threshold does not address the root cause: the per-document score obscures field-level variation, so a lower threshold would still not reliably catch line-item errors. C addresses a complementary validation signal but does not fix the structural routing problem of using a single aggregate confidence score, making it a weaker architectural fix than B. D increases measurement but does not change the routing logic that is allowing line-item errors to reach auto-accept in the first place.
- Source reference: A receipt extraction might have high confidence on the vendor name but low confidence on the line items — routing the whole document on the worst-field confidence is usually the right default.
- Source files: `accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md`, `accp-study-guide/domain-5-context-reliability/03-human-review-workflows.md`

### ACCP-088

- Domain: `Domain 5: Context Management & Reliability`
- Chunk: `human_review_and_confidence`
- Variant: `2`
- Scenario: `Structured Data Extraction`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because the study content explicitly states that you must validate accuracy by document type and field segment before using confidence thresholds to reduce human review — a 97% aggregate figure is compatible with 99% accuracy on 90% of documents and 70% accuracy on the remaining 10%, and skipping segmentation means confidence-based routing will silently push errors into production. A and D address operational and business concerns but neither uncovers the per-segment failures that the aggregate metric can mask, making them weaker first steps. C misapplies calibration: calibration requires comparing model confidence against empirical accuracy on labeled validation data, not averaging confidence on already auto-accepted outputs.
- Source reference: Validate accuracy by document type AND by field segment before relying on confidence-based routing to reduce human review. If you skip validation and one document type has 70% accuracy, confidence-based routing will silently push errors into production.
- Source files: `accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md`, `accp-study-guide/domain-5-context-reliability/03-human-review-workflows.md`

### ACCP-089

- Domain: `Domain 5: Context Management & Reliability`
- Chunk: `human_review_and_confidence`
- Variant: `2`
- Scenario: `Structured Data Extraction`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the study content explicitly identifies 'rubber-stamping' — reviewers always agreeing with the model — as a sign that the review threshold is too conservative and reviewer capacity is being wasted on easy cases; the fix is to recalibrate the threshold using labeled validation data so only genuinely uncertain cases reach reviewers. A incorrectly assumes the model self-improved and would compound the problem by raising the threshold without evidence-based recalibration. C misattributes the problem to reviewer behavior rather than the routing design, which is the architectural root cause. D conflates the audit sample with the review queue and would eliminate the ongoing measurement mechanism that detects drift, making it actively harmful.
- Source reference: Rubber-stamping: if reviewers always agree with the model on the cases they see, the review threshold is too conservative and you're wasting reviewer capacity on easy cases.
- Source files: `accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md`, `accp-study-guide/domain-5-context-reliability/03-human-review-workflows.md`

### ACCP-090

- Domain: `Domain 5: Context Management & Reliability`
- Chunk: `human_review_and_confidence`
- Variant: `2`
- Scenario: `Structured Data Extraction`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the study content explicitly warns that confidence thresholds drift as production data shifts, and that ongoing stratified sampling is the mechanism for detecting when a previously well-calibrated threshold no longer reflects reality — exactly the scenario where a new document template enters the pipeline after the original calibration. A prescribes recalibrating against the original validation set, but the study content indicates thresholds must be recalibrated against current labeled data reflecting actual production conditions, not the original set that predates the new template. C addresses a different architectural gap (field-level granularity) and would not by itself detect that the existing threshold has drifted on the new format. D adds escalation capacity but does not address the detection problem — without ongoing sampling, the team would not know which documents need escalation in the first place.
- Source reference: Confidence thresholds drift: as production data shifts, a threshold that was well-calibrated six months ago may no longer reflect reality. Ongoing stratified sampling is what detects this drift.
- Source files: `accp-study-guide/domain-5-context-reliability/02-confidence-scoring.md`, `accp-study-guide/domain-5-context-reliability/03-human-review-workflows.md`

### ACCP-091

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `multi_agent_failure_recovery`
- Variant: `1`
- Scenario: `Multi-Agent Research System`
- Bloom level: `recall`
- Correct answer: `B`
- Explanation: B is correct because the study content explicitly states that 'the only channel from parent to subagent is the Agent tool's prompt string,' and that file paths, error messages, or decisions the subagent needs must be included directly in that prompt. A is wrong because the `memory` field configures a memory source for the subagent itself, not a channel for passing coordinator context at invocation time; C is wrong because the content states a subagent's context window 'starts fresh (no parent conversation)' — the parent's conversation history is explicitly listed as something the subagent does not receive. D is wrong because `mcpServers` controls which MCP servers are available to the subagent, not a mechanism for passing runtime context from the coordinator.
- Source reference: The only channel from parent to subagent is the Agent tool's prompt string; include file paths, error messages, or decisions directly in that prompt. Subagent context starts fresh with no parent conversation.
- Source files: `accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md`, `accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md`, `accp-study-guide/domain-5-context-reliability/05-information-provenance.md`

### ACCP-092

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `multi_agent_failure_recovery`
- Variant: `1`
- Scenario: `Multi-Agent Research System`
- Bloom level: `application`
- Correct answer: `C`
- Explanation: C is correct because the study content distinguishes transient errors (like a temporarily unavailable API) as candidates for local recovery, and separately requires that synthesis outputs annotate coverage gaps — including sources that were 'planned but unreachable' — so downstream consumers understand what was not covered. A is wrong because treating an error response as a data point corrupts the synthesis with non-data content, and B is wrong because not every transient tool error rises to the level requiring human escalation — local retry is the appropriate first response for a recoverable failure. D is wrong because silently omitting the gap 'looks confident but is misleading,' per the study content's explicit warning against synthesis outputs that hide missing coverage.
- Source reference: Synthesis outputs should annotate what was NOT covered, including sources that were planned but unreachable (e.g., rate-limited). A synthesis that silently omits gaps looks confident but is misleading.
- Source files: `accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md`, `accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md`, `accp-study-guide/domain-5-context-reliability/05-information-provenance.md`

### ACCP-093

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `multi_agent_failure_recovery`
- Variant: `1`
- Scenario: `Multi-Agent Research System`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because the study content identifies the root cause as attribution being lost during summarization steps when findings are compressed without preserving claim-source mappings, and prescribes the fix as having subagents output structured claim-source mappings that downstream agents preserve through synthesis. A is wrong because the problem is structural loss of attribution, not context length — shorter summaries would make the attribution problem worse, not better. C is wrong because asking Claude to infer source attribution after the fact is unreliable and addresses the symptom rather than the architectural root cause, and D is wrong because execution order (parallel vs. sequential) does not determine whether claim-source mappings are preserved; the issue is output format, not concurrency.
- Source reference: Source attribution is lost during summarization steps when findings are compressed without preserving claim-source mappings. Subagents should output structured claim-source mappings; downstream agents preserve these through synthesis rather than collapsing them.
- Source files: `accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md`, `accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md`, `accp-study-guide/domain-5-context-reliability/05-information-provenance.md`

### ACCP-094

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `multi_agent_failure_recovery`
- Variant: `1`
- Scenario: `Multi-Agent Research System`
- Bloom level: `analysis`
- Correct answer: `C`
- Explanation: C is correct because the study content explicitly states that conflicting values from credible sources should be 'annotated with source attribution, not arbitrarily resolved,' and that 'temporal data requires publication/collection dates' because 'the same dataset with different collection dates is not a contradiction' — averaging the two figures hides the temporal explanation and destroys information. A is wrong because the problem is not tool access but the synthesis agent's instruction to resolve rather than annotate conflicts; B is wrong because parallel vs. sequential execution does not determine how conflicts are handled in the synthesis step — that is a prompt and output-schema design issue. D is wrong because the scenario states both subagents returned figures with source context, so the failure is in how the synthesis agent processed that context, not in whether provenance data was available.
- Source reference: Conflicting values from credible sources should be annotated with source attribution, not arbitrarily resolved. Temporal data requires publication/collection dates; the same dataset with different collection dates is not a contradiction.
- Source files: `accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md`, `accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md`, `accp-study-guide/domain-5-context-reliability/05-information-provenance.md`

### ACCP-095

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `multi_agent_failure_recovery`
- Variant: `1`
- Scenario: `Multi-Agent Research System`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the study content explicitly states 'Subagents cannot spawn their own subagents. Don't include `Agent` in a subagent's `tools` array,' making this a documented architectural constraint that directly explains the silent failure. A is wrong because the content states programmatic definition is the recommended approach and does not restrict Agent tool usage based on definition method; C is wrong because the coordinator's `allowedTools` governs what the coordinator can do, and the content specifies that `Agent` must be in the coordinator's `allowedTools` for it to invoke subagents — but the failure here is that the subagent itself cannot recurse, which is a separate constraint. D is wrong because the `model` field is optional and defaults to the main model if omitted; no model restriction on Agent tool usage is documented in the source content.
- Source reference: Subagents cannot spawn their own subagents. Don't include `Agent` in a subagent's `tools` array.
- Source files: `accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md`, `accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md`, `accp-study-guide/domain-5-context-reliability/05-information-provenance.md`

### ACCP-096

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `multi_agent_failure_recovery`
- Variant: `2`
- Scenario: `Multi-Agent Research System`
- Bloom level: `recall`
- Correct answer: `B`
- Explanation: B is correct because the MCP specification defines `isError` as a boolean field in the tool result that indicates whether the returned content represents an error condition, as shown in the sample `tools/call` response where `isError: false` accompanies a successful weather lookup. A is incorrect because the spec does not define automatic retry behavior tied to `isError`, and D is incorrect because tool availability in `tools/list` is governed by the `listChanged` notification mechanism, not by individual call results. C is incorrect because `isError` is a protocol-level signal in the tool result schema, not a directive for human escalation workflows.
- Source reference: MCP tools/call response schema: result contains content array and `isError` boolean indicating whether the result represents an error condition.
- Source files: `accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md`, `accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md`, `accp-study-guide/domain-5-context-reliability/05-information-provenance.md`

### ACCP-097

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `multi_agent_failure_recovery`
- Variant: `2`
- Scenario: `Multi-Agent Research System`
- Bloom level: `application`
- Correct answer: `B`
- Explanation: B is correct because the study content identifies the root cause as attribution being lost during summarization steps when findings are compressed without preserving claim-source mappings, and prescribes structured claim-source mappings that are merged (not overwritten) across synthesis steps. A is incorrect because upgrading the model tier does not change the architectural pattern that strips attribution; the problem is structural, not a capacity limitation. C addresses a symptom after the fact rather than preserving provenance throughout the pipeline, and D introduces a shared memory store that is not documented as a provenance mechanism and does not ensure the coordinator actually uses claim-source mappings during synthesis.
- Source reference: Source attribution is lost during summarization steps when findings are compressed without preserving claim-source mappings; structured claim-source mappings must be merged when combining findings, not overwritten or concatenated opaquely.
- Source files: `accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md`, `accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md`, `accp-study-guide/domain-5-context-reliability/05-information-provenance.md`

### ACCP-098

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `multi_agent_failure_recovery`
- Variant: `2`
- Scenario: `Multi-Agent Research System`
- Bloom level: `application`
- Correct answer: `C`
- Explanation: C is correct because the study content specifies that synthesis outputs should annotate coverage gaps including sources that were planned but unreachable (e.g., rate-limited or auth-walled), allowing the workflow to continue while keeping analysts informed rather than silently omitting the gap. A is incorrect because terminating the entire workflow for a single permission error is disproportionate when local recovery through gap annotation is available. B describes a retry-then-fail pattern that is not supported by the source material and does not address the architectural need to document coverage gaps. D is incorrect because subagents cannot spawn their own subagents, and the study content does not support elevating permissions as a recovery mechanism.
- Source reference: Coverage gap reporting: synthesis outputs should annotate sources that were planned but unreachable (e.g., rate-limited, auth-walled); a synthesis that silently omits gaps looks confident but is misleading.
- Source files: `accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md`, `accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md`, `accp-study-guide/domain-5-context-reliability/05-information-provenance.md`

### ACCP-099

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `multi_agent_failure_recovery`
- Variant: `2`
- Scenario: `Multi-Agent Research System`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the study content explicitly states that conflicting values from credible sources should be annotated with source attribution rather than arbitrarily resolved, and the minimum claim-source schema shows that when two sources disagree, both source entries remain in the mapping and `conflict_detected` becomes `true`. A is incorrect because the problem is not insufficient context but rather the synthesis agent's behavior of flattening conflicts, and passing full documents would not prevent averaging without the correct annotation requirement. C is incorrect because parallelism affects speed, not whether conflicts are preserved in the output schema. D is incorrect because model tier does not govern whether the agent follows the provenance-preserving schema; the fix is architectural, not a capacity upgrade.
- Source reference: Conflicting values from credible sources should be annotated with source attribution, not arbitrarily resolved; when two sources disagree, both source entries stay in the mapping and `conflict_detected` becomes true.
- Source files: `accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md`, `accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md`, `accp-study-guide/domain-5-context-reliability/05-information-provenance.md`

### ACCP-100

- Domain: `Domain 1: Agentic Architecture & Orchestration`
- Chunk: `multi_agent_failure_recovery`
- Variant: `2`
- Scenario: `Multi-Agent Research System`
- Bloom level: `analysis`
- Correct answer: `B`
- Explanation: B is correct because the study content explicitly states that context isolation means intermediate tool calls and results stay inside the subagent and only its final message returns to the parent — directly preventing context window bloat in the coordinator — and the `doc-reviewer` example shows that restricting a subagent's `tools` to `Read` and `Grep` ensures it can analyze but never accidentally modify files. A is incorrect because switching to `haiku` reduces cost but does not address context accumulation in the coordinator, and a read-only shell flag is not a documented tool restriction mechanism. C is incorrect because omitting `tools` causes the subagent to inherit all parent tools, removing the modification safeguard, and project memory is not described as a coordinator context management solution. D is incorrect because adding `Agent` to a subagent's `tools` array is explicitly prohibited by the study content, which states subagents cannot spawn their own subagents.
- Source reference: Context isolation: intermediate tool calls and results stay inside the subagent; only its final message returns to the parent. Tool restrictions example: a `doc-reviewer` subagent with only Read and Grep tools can analyze but never accidentally modify files. Subagents cannot spawn their own subagents — do not include `Agent` in a subagent's tools array.
- Source files: `accp-study-guide/domain-1-agentic-architecture/02-multi-agent-orchestration.md`, `accp-study-guide/domain-2-tool-design-mcp/04-error-handling.md`, `accp-study-guide/domain-5-context-reliability/05-information-provenance.md`
