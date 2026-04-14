import bank from './accp_bank_full_sonnet46.json';

const DOMAIN_NAME_MAP = {
  "Domain 1: Agentic Architecture & Orchestration": "Agentic Architecture & Orchestration",
  "Domain 2: Tool Design & MCP Integration": "Tool Design & MCP Integration",
  "Domain 3: Claude Code Configuration & Workflows": "Claude Code Configuration & Workflows",
  "Domain 4: Prompt Engineering & Structured Output": "Prompt Engineering & Structured Output",
  "Domain 5: Context Management & Reliability": "Context Management & Reliability",
};

export const DOMAINS = {
  "Agentic Architecture & Orchestration": { weight: 27, color: "#6366f1" },
  "Tool Design & MCP Integration": { weight: 18, color: "#8b5cf6" },
  "Claude Code Configuration & Workflows": { weight: 20, color: "#0ea5e9" },
  "Prompt Engineering & Structured Output": { weight: 20, color: "#f59e0b" },
  "Context Management & Reliability": { weight: 15, color: "#10b981" },
};

const LETTERS = ["A", "B", "C", "D"];

function normalizeDomain(domain) {
  if (DOMAIN_NAME_MAP[domain]) {
    return DOMAIN_NAME_MAP[domain];
  }
  return domain.replace(/^Domain \d+:\s*/, "");
}

function bloomToDifficulty(bloomLevel) {
  switch (bloomLevel) {
    case "recall":
      return "easy";
    case "application":
      return "medium";
    case "analysis":
      return "hard";
    default:
      return "medium";
  }
}

function toOptionsArray(choices) {
  return LETTERS.map((letter) => choices?.[letter]).filter((choice) => typeof choice === "string");
}

function toCorrectAnswerIndex(correctAnswer) {
  return LETTERS.indexOf(correctAnswer);
}

export const QUESTIONS = bank.questions.map((question, index) => ({
  id: index + 1,
  bankId: question.bank_id,
  chunkId: question.chunk_id,
  domain: normalizeDomain(question.domain),
  type: "single",
  difficulty: bloomToDifficulty(question.bloom_level),
  question: question.question,
  options: toOptionsArray(question.choices),
  correctAnswer: toCorrectAnswerIndex(question.correct_answer),
  explanation: question.explanation,
  scenario: question.scenario,
  sourceReference: question.source_reference,
  sourceFiles: question.source_files,
}));

export const QUESTION_BANK_METADATA = {
  generatedAt: bank.generated_at,
  generatorModel: bank.generator_model,
  promptPath: bank.prompt_path,
  questionCount: bank.accepted_question_count,
};
