import React from "react";
import { formatAnswerLabel } from "../exam-helpers";

function DomainScoreCard({ correct, domain, total }) {
  const percentage = total === 0 ? 0 : Math.round((correct / total) * 100);

  return (
    <li className="domain-score-card">
      <div className="domain-score-card__row">
        <span>{domain}</span>
        <strong>{percentage}%</strong>
      </div>
      <div className="domain-score-card__track" aria-hidden="true">
        <div
          className="domain-score-card__fill"
          style={{ width: `${percentage}%` }}
        />
      </div>
      <p className="domain-score-card__detail">
        {correct} of {total} correct
      </p>
    </li>
  );
}

export function ResultsScreen({
  onReset,
  onRetryMissed,
  onRetake,
  pendingMode,
  results,
  retryMode,
}) {
  return (
    <section className="results-layout" aria-labelledby="results-title">
      <header className="results-hero">
        <div className="results-hero__copy">
          <p className="eyebrow">Exam Complete</p>
          <h1 id="results-title">{results.passed ? "Passing Score" : "Keep Training"}</h1>
          <p className="results-hero__summary">
            {results.totalCorrect} of {results.totalQuestions} correct
            {retryMode ? " in retry mode" : ""}
          </p>
        </div>

        <div className={`score-orb ${results.passed ? "score-orb--pass" : "score-orb--retry"}`}>
          <span className="score-orb__value">{results.percentage}%</span>
          <span className="score-orb__label">{results.passed ? "PASS" : "REVIEW"}</span>
        </div>
      </header>

      <section className="results-card" aria-labelledby="domain-performance-heading">
        <div className="results-card__header">
          <p className="eyebrow">Score Detail</p>
          <h2 id="domain-performance-heading">Domain Performance</h2>
        </div>

        <ul className="domain-score-grid">
          {Object.entries(results.domainScores)
            .filter(([, score]) => score.total > 0)
            .map(([domain, score]) => (
              <DomainScoreCard
                key={domain}
                correct={score.correct}
                domain={domain}
                total={score.total}
              />
            ))}
        </ul>
      </section>

      {results.missed.length > 0 ? (
        <section className="results-card" aria-labelledby="missed-questions-heading">
          <div className="results-card__header">
            <p className="eyebrow">Targeted Review</p>
            <h2 id="missed-questions-heading">Missed Questions ({results.missed.length})</h2>
          </div>

          <ul className="missed-list">
            {results.missed.map((question) => (
              <li className="missed-list__item" key={question.id}>
                <div className="missed-list__meta">
                  <span>
                    Q{question.id} · {question.domain}
                  </span>
                  <span>{question.difficulty}</span>
                </div>
                <p className="missed-list__prompt">{question.question}</p>
                <p className="missed-list__answer missed-list__answer--incorrect">
                  Your answer: {formatAnswerLabel(question.userAnswer)}. {question.options[question.userAnswer] ?? "No answer"}
                </p>
                <p className="missed-list__answer missed-list__answer--correct">
                  Correct answer: {formatAnswerLabel(question.correctAnswer)}. {question.options[question.correctAnswer]}
                </p>
                <p className="missed-list__explanation">{question.explanation}</p>
              </li>
            ))}
          </ul>
        </section>
      ) : null}

      <div className="results-actions">
        <button className="button button--primary" type="button" onClick={onRetake} disabled={pendingMode === "full"}>
          {pendingMode === "full" ? "Building Full Exam…" : "Retake Full Exam"}
        </button>
        {results.missed.length > 0 ? (
          <button className="button button--secondary" type="button" onClick={onRetryMissed} disabled={pendingMode === "missed"}>
            {pendingMode === "missed" ? "Building Missed Set…" : `Retry Missed Only (${results.missed.length})`}
          </button>
        ) : null}
        <button className="button button--ghost" type="button" onClick={onReset} disabled={Boolean(pendingMode)}>
          Back to Start
        </button>
      </div>
    </section>
  );
}
