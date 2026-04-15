import React from "react";
import heroImage from "./assets/hero.png";
import { DOMAINS } from "./data/questionBankMetadata";
import { QuizScreen } from "./features/exam/components/QuizScreen";
import { ResultsScreen } from "./features/exam/components/ResultsScreen";
import { StartScreen } from "./features/exam/components/StartScreen";
import "./features/exam/exam.css";
import { useExamSession } from "./features/exam/useExamSession";

const DOMAIN_ENTRIES = Object.entries(DOMAINS);

export default function ACCPPracticeExam() {
  const {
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
  } = useExamSession();

  return (
    <div className="app-shell">
      <a className="skip-link" href="#main-content">
        Skip to Exam
      </a>

      <header className="app-chrome">
        <p className="app-kicker">Claude Certified Architect</p>
        <p className="app-chrome__status">100 weighted scenario-based questions</p>
      </header>

      <main className="app-main" id="main-content">
        {phase === "start" ? (
          <StartScreen
            domainEntries={DOMAIN_ENTRIES}
            heroSrc={heroImage}
            isLoading={pendingMode === "full"}
            onStart={() => startExam(false)}
          />
        ) : null}

        {phase === "quiz" && currentQuestion ? (
          <QuizScreen
            currentIndex={currentIndex}
            currentQuestion={currentQuestion}
            onNextQuestion={advanceToNextQuestion}
            onSelectAnswer={selectAnswer}
            progress={progress}
            retryMode={retryMode}
            selectedAnswer={selectedAnswer}
            showFeedback={showFeedback}
            totalQuestions={totalQuestions}
          />
        ) : null}

        {phase === "results" && results ? (
          <ResultsScreen
            onReset={returnToStart}
            onRetryMissed={() => startExam(true)}
            onRetake={() => startExam(false)}
            pendingMode={pendingMode}
            results={results}
            retryMode={retryMode}
          />
        ) : null}
      </main>
    </div>
  );
}
