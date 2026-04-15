let questionBankPromise;

export function loadQuestionBank() {
  if (!questionBankPromise) {
    questionBankPromise = import("../../data/questions").then((module) => module.QUESTIONS);
  }

  return questionBankPromise;
}
