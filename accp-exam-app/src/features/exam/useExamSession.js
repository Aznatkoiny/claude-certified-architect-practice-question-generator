import { startTransition, useMemo, useState } from "react";
import { calculateResults, buildExamQuestions } from "./exam-helpers";
import { loadQuestionBank } from "./loadQuestionBank";

export function useExamSession() {
  const [phase, setPhase] = useState("start");
  const [questions, setQuestions] = useState([]);
  const [currentIndex, setCurrentIndex] = useState(0);
  const [answers, setAnswers] = useState({});
  const [showFeedback, setShowFeedback] = useState(false);
  const [retryMode, setRetryMode] = useState(false);
  const [pendingMode, setPendingMode] = useState(null);

  const currentQuestion = questions[currentIndex];
  const totalQuestions = questions.length;
  const selectedAnswer = currentQuestion ? answers[currentQuestion.id] : undefined;
  const progress = totalQuestions === 0 ? 0 : ((currentIndex + (showFeedback ? 1 : 0)) / totalQuestions) * 100;

  const results = useMemo(() => {
    if (phase !== "results") {
      return null;
    }

    return calculateResults(questions, answers);
  }, [answers, phase, questions]);

  async function startExam(missedOnly = false) {
    setPendingMode(missedOnly ? "missed" : "full");

    try {
      const questionBank = await loadQuestionBank();
      const nextQuestions = buildExamQuestions({
        questionBank,
        previousQuestions: questions,
        previousAnswers: answers,
        missedOnly,
      });

      startTransition(() => {
        setQuestions(nextQuestions);
        setCurrentIndex(0);
        setAnswers({});
        setShowFeedback(false);
        setRetryMode(missedOnly);
        setPhase("quiz");
      });
    } finally {
      setPendingMode(null);
    }
  }

  function selectAnswer(optionIndex) {
    if (!currentQuestion || showFeedback) {
      return;
    }

    setAnswers((currentAnswers) => ({
      ...currentAnswers,
      [currentQuestion.id]: optionIndex,
    }));
    setShowFeedback(true);
  }

  function advanceToNextQuestion() {
    setShowFeedback(false);

    if (currentIndex + 1 < totalQuestions) {
      setCurrentIndex((index) => index + 1);
      return;
    }

    setPhase("results");
  }

  function returnToStart() {
    setPhase("start");
  }

  return {
    advanceToNextQuestion,
    currentIndex,
    currentQuestion,
    pendingMode,
    phase,
    progress,
    results,
    retryMode,
    returnToStart,
    selectedAnswer,
    selectAnswer,
    showFeedback,
    startExam,
    totalQuestions,
  };
}
