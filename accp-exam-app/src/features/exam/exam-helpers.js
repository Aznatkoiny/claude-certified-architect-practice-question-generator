import { DOMAINS } from "../../data/questionBankMetadata";

export const PASS_THRESHOLD = 0.8;
export const ANSWER_LETTERS = ["A", "B", "C", "D"];

export function shuffle(items) {
  const nextItems = [...items];

  for (let index = nextItems.length - 1; index > 0; index -= 1) {
    const swapIndex = Math.floor(Math.random() * (index + 1));
    [nextItems[index], nextItems[swapIndex]] = [nextItems[swapIndex], nextItems[index]];
  }

  return nextItems;
}

export function shuffleOptions(question) {
  const optionOrder = shuffle(question.options.map((_, index) => index));

  return {
    ...question,
    options: optionOrder.map((index) => question.options[index]),
    correctAnswer: optionOrder.indexOf(question.correctAnswer),
  };
}

export function buildExamQuestions({
  questionBank,
  previousQuestions = [],
  previousAnswers = {},
  missedOnly = false,
}) {
  let questionPool = questionBank;

  if (missedOnly && previousQuestions.length > 0) {
    const missedQuestionIds = new Set(
      previousQuestions
        .filter((question) => previousAnswers[question.id] !== question.correctAnswer)
        .map((question) => question.id),
    );

    questionPool = questionBank.filter((question) => missedQuestionIds.has(question.id));
  }

  return shuffle(questionPool).map(shuffleOptions);
}

export function calculateResults(questions, answers) {
  const domainScores = Object.keys(DOMAINS).reduce((scores, domain) => {
    scores[domain] = { correct: 0, total: 0 };
    return scores;
  }, {});

  let totalCorrect = 0;
  const missedQuestions = [];

  questions.forEach((question) => {
    if (!domainScores[question.domain]) {
      domainScores[question.domain] = { correct: 0, total: 0 };
    }

    const submittedAnswer = answers[question.id];
    domainScores[question.domain].total += 1;

    if (submittedAnswer === question.correctAnswer) {
      totalCorrect += 1;
      domainScores[question.domain].correct += 1;
      return;
    }

    missedQuestions.push({
      ...question,
      userAnswer: submittedAnswer,
    });
  });

  const totalQuestions = questions.length;
  const percentage = totalQuestions === 0 ? 0 : Math.round((totalCorrect / totalQuestions) * 100);

  return {
    totalCorrect,
    totalQuestions,
    percentage,
    passed: totalQuestions > 0 && totalCorrect / totalQuestions >= PASS_THRESHOLD,
    domainScores,
    missed: missedQuestions,
  };
}

export function getAnswerStatus({
  optionIndex,
  selectedAnswer,
  correctAnswer,
  showFeedback,
}) {
  if (showFeedback) {
    if (optionIndex === correctAnswer) {
      return "correct";
    }

    if (optionIndex === selectedAnswer) {
      return "incorrect";
    }

    return "muted";
  }

  if (optionIndex === selectedAnswer) {
    return "selected";
  }

  return "idle";
}

export function formatAnswerLabel(index) {
  return ANSWER_LETTERS[index] ?? "";
}
