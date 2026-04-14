import React, { useState, useMemo, useCallback } from 'react';
import { DOMAINS, QUESTIONS } from './data/questions';

// ═══════════════════════════════════════════════════════════════════
// ACCP Practice Exam — Claude Certified Architect – Foundations
// Generated from the validated Sonnet 4.6 study bank.
// ═══════════════════════════════════════════════════════════════════

const PASS_THRESHOLD = 0.8;

// ═══════════════════════════════════════════════════════════════════
// Utility: shuffle array
// ═══════════════════════════════════════════════════════════════════
function shuffle(arr) {
  const a = [...arr];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

// Return a new question with its options shuffled and correctAnswer remapped
// to the new index of the originally-correct option. The source question is
// not mutated, so QUESTIONS stays stable across sessions.
function shuffleOptions(q) {
  const order = shuffle(q.options.map((_, i) => i));
  return {
    ...q,
    options: order.map((i) => q.options[i]),
    correctAnswer: order.indexOf(q.correctAnswer),
  };
}

// ═══════════════════════════════════════════════════════════════════
// Main App Component
// ═══════════════════════════════════════════════════════════════════
export default function ACCPPracticeExam() {
  const [phase, setPhase] = useState("start"); // start | quiz | results
  const [questions, setQuestions] = useState([]);
  const [currentIdx, setCurrentIdx] = useState(0);
  const [answers, setAnswers] = useState({});
  const [showFeedback, setShowFeedback] = useState(false);
  const [retryMode, setRetryMode] = useState(false);

  // Start a new exam (all or missed-only)
  const startExam = useCallback((missedOnly = false) => {
    let pool = QUESTIONS;
    if (missedOnly && questions.length > 0) {
      // Compare against the just-played run's correctAnswer (which was remapped
      // by shuffleOptions), not the pristine QUESTIONS indices.
      const missedIds = new Set(
        questions
          .filter((q) => answers[q.id] !== q.correctAnswer)
          .map((q) => q.id)
      );
      pool = QUESTIONS.filter((q) => missedIds.has(q.id));
    }
    setQuestions(shuffle(pool).map(shuffleOptions));
    setCurrentIdx(0);
    setAnswers({});
    setShowFeedback(false);
    setRetryMode(missedOnly);
    setPhase("quiz");
  }, [answers, questions]);

  const currentQ = questions[currentIdx];
  const totalQ = questions.length;
  const progress = totalQ > 0 ? ((currentIdx + (showFeedback ? 1 : 0)) / totalQ) * 100 : 0;

  // Select an answer
  const selectAnswer = (optionIdx) => {
    if (showFeedback) return;
    setAnswers((prev) => ({ ...prev, [currentQ.id]: optionIdx }));
    setShowFeedback(true);
  };

  // Next question or finish
  const nextQuestion = () => {
    setShowFeedback(false);
    if (currentIdx + 1 < totalQ) {
      setCurrentIdx(currentIdx + 1);
    } else {
      setPhase("results");
    }
  };

  // Calculate results
  const results = useMemo(() => {
    if (phase !== "results") return null;
    const domainScores = {};
    Object.keys(DOMAINS).forEach((d) => {
      domainScores[d] = { correct: 0, total: 0 };
    });
    let totalCorrect = 0;
    const missed = [];

    questions.forEach((q) => {
      if (!domainScores[q.domain]) {
        domainScores[q.domain] = { correct: 0, total: 0 };
      }
      domainScores[q.domain].total++;
      const userAns = answers[q.id];
      if (userAns === q.correctAnswer) {
        totalCorrect++;
        domainScores[q.domain].correct++;
      } else {
        missed.push({ ...q, userAnswer: userAns });
      }
    });

    return {
      totalCorrect,
      totalQuestions: questions.length,
      percentage: Math.round((totalCorrect / questions.length) * 100),
      passed: totalCorrect / questions.length >= PASS_THRESHOLD,
      domainScores,
      missed,
    };
  }, [phase, questions, answers]);

  // ─────────────────── START SCREEN ───────────────────
  if (phase === "start") {
    return (
      <div style={styles.container}>
        <div style={styles.card}>
          <h1 style={styles.title}>Claude Certified Architect</h1>
          <h2 style={styles.subtitle}>Foundations Practice Exam</h2>
          <div style={styles.divider} />
          <div style={styles.infoGrid}>
            <div style={styles.infoItem}>
              <div style={styles.infoLabel}>Questions</div>
              <div style={styles.infoValue}>{QUESTIONS.length}</div>
            </div>
            <div style={styles.infoItem}>
              <div style={styles.infoLabel}>Pass Threshold</div>
              <div style={styles.infoValue}>80%</div>
            </div>
            <div style={styles.infoItem}>
              <div style={styles.infoLabel}>Format</div>
              <div style={styles.infoValue}>Scenario-Based MC</div>
            </div>
          </div>
          <h3 style={{ margin: "24px 0 12px", color: "#334155" }}>Domain Weights</h3>
          {Object.entries(DOMAINS).map(([name, { weight, color }]) => (
            <div key={name} style={{ marginBottom: 8 }}>
              <div style={{ display: "flex", justifyContent: "space-between", fontSize: 13, color: "#475569", marginBottom: 3 }}>
                <span>{name}</span>
                <span style={{ fontWeight: 600 }}>{weight}%</span>
              </div>
              <div style={{ height: 6, background: "#e2e8f0", borderRadius: 3 }}>
                <div style={{ height: 6, width: `${weight * 2.5}%`, background: color, borderRadius: 3 }} />
              </div>
            </div>
          ))}
          <button style={styles.primaryBtn} onClick={() => startExam(false)}>
            Start Practice Exam
          </button>
        </div>
      </div>
    );
  }

  // ─────────────────── QUIZ SCREEN ───────────────────
  if (phase === "quiz" && currentQ) {
    const isCorrect = answers[currentQ.id] === currentQ.correctAnswer;
    const domainMeta = DOMAINS[currentQ.domain] || {};

    return (
      <div style={styles.container}>
        <div style={styles.progressBarOuter}>
          <div style={{ ...styles.progressBarInner, width: `${progress}%` }} />
        </div>

        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 8, padding: "0 4px" }}>
          <span style={{ fontSize: 13, color: "#64748b" }}>
            Question {currentIdx + 1} of {totalQ}
            {retryMode && " (Retry Missed)"}
          </span>
          <span style={{ fontSize: 12, padding: "2px 10px", borderRadius: 12, background: domainMeta.color || "#6366f1", color: "#fff", fontWeight: 500 }}>
            {currentQ.domain}
          </span>
        </div>

        <div style={{ marginBottom: 12, padding: "0 4px" }}>
          <span style={{
            fontSize: 11,
            textTransform: "uppercase",
            letterSpacing: 1,
            fontWeight: 600,
            color: currentQ.difficulty === "easy" ? "#16a34a" : currentQ.difficulty === "medium" ? "#d97706" : "#dc2626",
          }}>
            {currentQ.difficulty}
          </span>
        </div>

        <div style={styles.questionCard}>
          <p style={styles.questionText}>{currentQ.question}</p>

          <div style={{ display: "flex", flexDirection: "column", gap: 10 }}>
            {currentQ.options.map((opt, idx) => {
              let bg = "#f8fafc";
              let border = "1px solid #e2e8f0";
              let textColor = "#1e293b";
              if (showFeedback) {
                if (idx === currentQ.correctAnswer) {
                  bg = "#dcfce7";
                  border = "2px solid #16a34a";
                  textColor = "#15803d";
                } else if (idx === answers[currentQ.id] && idx !== currentQ.correctAnswer) {
                  bg = "#fee2e2";
                  border = "2px solid #dc2626";
                  textColor = "#991b1b";
                } else {
                  bg = "#f1f5f9";
                  textColor = "#94a3b8";
                }
              } else if (answers[currentQ.id] === idx) {
                bg = "#eff6ff";
                border = "2px solid #3b82f6";
              }
              return (
                <button
                  key={idx}
                  onClick={() => selectAnswer(idx)}
                  style={{
                    ...styles.optionBtn,
                    background: bg,
                    border,
                    color: textColor,
                    cursor: showFeedback ? "default" : "pointer",
                    opacity: showFeedback && idx !== currentQ.correctAnswer && idx !== answers[currentQ.id] ? 0.5 : 1,
                  }}
                >
                  <span style={styles.optionLetter}>
                    {String.fromCharCode(65 + idx)}
                  </span>
                  <span style={{ flex: 1 }}>{opt}</span>
                  {showFeedback && idx === currentQ.correctAnswer && <span style={{ marginLeft: 8, fontSize: 18 }}>✓</span>}
                  {showFeedback && idx === answers[currentQ.id] && idx !== currentQ.correctAnswer && <span style={{ marginLeft: 8, fontSize: 18 }}>✗</span>}
                </button>
              );
            })}
          </div>

          {showFeedback && (
            <div style={{
              marginTop: 20,
              padding: 16,
              borderRadius: 8,
              background: isCorrect ? "#f0fdf4" : "#fff7ed",
              border: isCorrect ? "1px solid #bbf7d0" : "1px solid #fed7aa",
            }}>
              <div style={{ fontWeight: 700, marginBottom: 6, color: isCorrect ? "#166534" : "#9a3412" }}>
                {isCorrect ? "Correct!" : "Incorrect"}
              </div>
              <p style={{ fontSize: 14, lineHeight: 1.6, color: "#334155", margin: 0 }}>
                {currentQ.explanation}
              </p>
            </div>
          )}

          {showFeedback && (
            <button style={{ ...styles.primaryBtn, marginTop: 16 }} onClick={nextQuestion}>
              {currentIdx + 1 < totalQ ? "Next Question →" : "View Results"}
            </button>
          )}
        </div>
      </div>
    );
  }

  // ─────────────────── RESULTS SCREEN ───────────────────
  if (phase === "results" && results) {
    return (
      <div style={styles.container}>
        <div style={styles.card}>
          <div style={{ textAlign: "center", marginBottom: 24 }}>
            <h2 style={{ margin: "0 0 8px", color: "#1e293b" }}>Exam Complete</h2>
            <div style={{
              fontSize: 64,
              fontWeight: 800,
              lineHeight: 1,
              color: results.passed ? "#16a34a" : "#dc2626",
            }}>
              {results.percentage}%
            </div>
            <div style={{
              marginTop: 8,
              fontSize: 18,
              fontWeight: 600,
              color: results.passed ? "#16a34a" : "#dc2626",
            }}>
              {results.passed ? "PASS" : "NOT YET PASSING"}
            </div>
            <div style={{ fontSize: 14, color: "#64748b", marginTop: 4 }}>
              {results.totalCorrect} / {results.totalQuestions} correct
              {retryMode && " (Retry Missed)"}
            </div>
          </div>

          <div style={styles.divider} />

          <h3 style={{ margin: "0 0 16px", color: "#334155" }}>Domain Breakdown</h3>
          {Object.entries(results.domainScores).map(([domain, { correct, total }]) => {
            if (total === 0) return null;
            const pct = Math.round((correct / total) * 100);
            const color = pct >= 80 ? "#16a34a" : pct >= 60 ? "#d97706" : "#dc2626";
            return (
              <div key={domain} style={{ marginBottom: 14 }}>
                <div style={{ display: "flex", justifyContent: "space-between", fontSize: 13, marginBottom: 4 }}>
                  <span style={{ color: "#475569" }}>{domain}</span>
                  <span style={{ fontWeight: 700, color }}>{pct}% ({correct}/{total})</span>
                </div>
                <div style={{ height: 8, background: "#e2e8f0", borderRadius: 4 }}>
                  <div style={{ height: 8, width: `${pct}%`, background: color, borderRadius: 4, transition: "width 0.5s" }} />
                </div>
              </div>
            );
          })}

          <div style={styles.divider} />

          {results.missed.length > 0 && (
            <>
              <h3 style={{ margin: "0 0 12px", color: "#334155" }}>
                Missed Questions ({results.missed.length})
              </h3>
              <div style={{ maxHeight: 400, overflowY: "auto" }}>
                {results.missed.map((q) => (
                  <div key={q.id} style={{ padding: 12, marginBottom: 10, background: "#fef2f2", borderRadius: 8, border: "1px solid #fecaca" }}>
                    <div style={{ fontSize: 12, color: "#9a3412", fontWeight: 600, marginBottom: 4 }}>
                      Q{q.id} — {q.domain} ({q.difficulty})
                    </div>
                    <p style={{ fontSize: 13, color: "#1e293b", margin: "0 0 6px", lineHeight: 1.5 }}>{q.question}</p>
                    <div style={{ fontSize: 12, color: "#991b1b", marginBottom: 2 }}>
                      Your answer: <strong>{String.fromCharCode(65 + (q.userAnswer ?? -1))}. {q.options[q.userAnswer] || "No answer"}</strong>
                    </div>
                    <div style={{ fontSize: 12, color: "#166534", marginBottom: 6 }}>
                      Correct: <strong>{String.fromCharCode(65 + q.correctAnswer)}. {q.options[q.correctAnswer]}</strong>
                    </div>
                    <p style={{ fontSize: 12, color: "#475569", margin: 0, lineHeight: 1.5, fontStyle: "italic" }}>{q.explanation}</p>
                  </div>
                ))}
              </div>
              <div style={styles.divider} />
            </>
          )}

          <div style={{ display: "flex", gap: 12, flexWrap: "wrap" }}>
            <button style={styles.primaryBtn} onClick={() => startExam(false)}>
              Retake Full Exam
            </button>
            {results.missed.length > 0 && (
              <button style={{ ...styles.primaryBtn, background: "#d97706" }} onClick={() => startExam(true)}>
                Retry Missed Only ({results.missed.length})
              </button>
            )}
            <button style={{ ...styles.primaryBtn, background: "#64748b" }} onClick={() => setPhase("start")}>
              Back to Start
            </button>
          </div>
        </div>
      </div>
    );
  }

  return null;
}

// ═══════════════════════════════════════════════════════════════════
// Styles
// ═══════════════════════════════════════════════════════════════════
const styles = {
  container: {
    maxWidth: 720,
    margin: "0 auto",
    padding: "24px 16px",
    fontFamily: '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
  },
  card: {
    background: "#fff",
    borderRadius: 12,
    padding: 28,
    boxShadow: "0 1px 3px rgba(0,0,0,0.1), 0 1px 2px rgba(0,0,0,0.06)",
    border: "1px solid #e2e8f0",
  },
  title: {
    margin: "0 0 4px",
    fontSize: 28,
    fontWeight: 800,
    color: "#0f172a",
    textAlign: "center",
  },
  subtitle: {
    margin: 0,
    fontSize: 18,
    fontWeight: 400,
    color: "#64748b",
    textAlign: "center",
  },
  divider: {
    height: 1,
    background: "#e2e8f0",
    margin: "20px 0",
  },
  infoGrid: {
    display: "flex",
    justifyContent: "space-around",
    margin: "20px 0",
  },
  infoItem: { textAlign: "center" },
  infoLabel: { fontSize: 12, color: "#94a3b8", textTransform: "uppercase", letterSpacing: 1 },
  infoValue: { fontSize: 22, fontWeight: 700, color: "#1e293b", marginTop: 4 },
  primaryBtn: {
    flex: 1,
    padding: "12px 24px",
    background: "#6366f1",
    color: "#fff",
    border: "none",
    borderRadius: 8,
    fontSize: 15,
    fontWeight: 600,
    cursor: "pointer",
    textAlign: "center",
    minWidth: 140,
  },
  progressBarOuter: {
    height: 4,
    background: "#e2e8f0",
    borderRadius: 2,
    marginBottom: 16,
    overflow: "hidden",
  },
  progressBarInner: {
    height: 4,
    background: "#6366f1",
    borderRadius: 2,
    transition: "width 0.3s ease",
  },
  questionCard: {
    background: "#fff",
    borderRadius: 12,
    padding: 24,
    boxShadow: "0 1px 3px rgba(0,0,0,0.1)",
    border: "1px solid #e2e8f0",
  },
  questionText: {
    fontSize: 15,
    lineHeight: 1.7,
    color: "#1e293b",
    marginBottom: 20,
    marginTop: 0,
  },
  optionBtn: {
    display: "flex",
    alignItems: "flex-start",
    padding: "12px 14px",
    borderRadius: 8,
    fontSize: 14,
    lineHeight: 1.5,
    textAlign: "left",
    transition: "all 0.15s ease",
    gap: 10,
    width: "100%",
  },
  optionLetter: {
    display: "flex",
    alignItems: "center",
    justifyContent: "center",
    width: 24,
    height: 24,
    borderRadius: 12,
    background: "#e2e8f0",
    fontSize: 12,
    fontWeight: 700,
    flexShrink: 0,
    marginTop: 1,
  },
};
