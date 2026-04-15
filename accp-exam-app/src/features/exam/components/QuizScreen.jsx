import React from "react";
import {
  formatAnswerLabel,
  getAnswerStatus,
} from "../exam-helpers";

function AnswerOption({
  correctAnswer,
  onSelect,
  option,
  optionIndex,
  selectedAnswer,
  showFeedback,
}) {
  const status = getAnswerStatus({
    optionIndex,
    selectedAnswer,
    correctAnswer,
    showFeedback,
  });

  return (
    <button
      className={`answer-option answer-option--${status}`}
      type="button"
      onClick={() => onSelect(optionIndex)}
      disabled={showFeedback}
    >
      <span className="answer-option__badge" aria-hidden="true">
        {formatAnswerLabel(optionIndex)}
      </span>
      <span className="answer-option__copy">{option}</span>
      {showFeedback && optionIndex === correctAnswer ? (
        <span className="answer-option__icon" aria-hidden="true">
          ✓
        </span>
      ) : null}
      {showFeedback && optionIndex === selectedAnswer && optionIndex !== correctAnswer ? (
        <span className="answer-option__icon" aria-hidden="true">
          ✕
        </span>
      ) : null}
    </button>
  );
}

export function QuizScreen({
  currentIndex,
  currentQuestion,
  onNextQuestion,
  onSelectAnswer,
  progress,
  retryMode,
  selectedAnswer,
  showFeedback,
  totalQuestions,
}) {
  const domainAccent = currentQuestion.domainColor ?? "#2563eb";
  const isCorrect = selectedAnswer === currentQuestion.correctAnswer;

  return (
    <section className="quiz-layout" aria-labelledby="question-title">
      <header className="quiz-toolbar">
        <div className="quiz-toolbar__copy">
          <p className="eyebrow">Question Flow</p>
          <h1 id="question-title">Question {currentIndex + 1}</h1>
        </div>

        <div className="quiz-toolbar__meta">
          <span className="meta-pill">
            {currentIndex + 1} / {totalQuestions}
            {retryMode ? " · Retry Missed" : ""}
          </span>
          <span
            className="meta-pill meta-pill--accent"
            style={{ backgroundColor: domainAccent }}
          >
            {currentQuestion.domain}
          </span>
        </div>
      </header>

      <div
        className="progress-card"
        role="progressbar"
        aria-label="Exam Progress"
        aria-valuemin="0"
        aria-valuemax="100"
        aria-valuenow={Math.round(progress)}
      >
        <div className="progress-card__track">
          <div className="progress-card__fill" style={{ width: `${progress}%` }} />
        </div>
      </div>

      <article className="question-card">
        <div className="question-card__meta">
          <span className={`difficulty difficulty--${currentQuestion.difficulty}`}>
            {currentQuestion.difficulty}
          </span>
        </div>

        <p className="question-card__prompt">{currentQuestion.question}</p>

        <div className="answer-stack">
          {currentQuestion.options.map((option, optionIndex) => (
            <AnswerOption
              key={`${currentQuestion.id}-${optionIndex}`}
              correctAnswer={currentQuestion.correctAnswer}
              onSelect={onSelectAnswer}
              option={option}
              optionIndex={optionIndex}
              selectedAnswer={selectedAnswer}
              showFeedback={showFeedback}
            />
          ))}
        </div>

        {showFeedback ? (
          <div
            className={`feedback-panel ${isCorrect ? "feedback-panel--correct" : "feedback-panel--incorrect"}`}
            aria-live="polite"
          >
            <h2>{isCorrect ? "Correct" : "Incorrect"}</h2>
            <p>{currentQuestion.explanation}</p>
          </div>
        ) : null}

        {showFeedback ? (
          <button
            className="button button--primary"
            type="button"
            onClick={onNextQuestion}
          >
            {currentIndex + 1 < totalQuestions ? "Next Question" : "View Results"}
          </button>
        ) : null}
      </article>
    </section>
  );
}
