import bank from './accp_bank_full_sonnet46.json';
import { DOMAIN_NAME_MAP, DOMAINS } from './questionBankMetadata';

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
  domainColor: DOMAINS[normalizeDomain(question.domain)]?.color,
}));
