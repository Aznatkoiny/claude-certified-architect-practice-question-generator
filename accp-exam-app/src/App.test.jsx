import React from "react";
import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { beforeEach, afterEach, describe, expect, it, vi } from "vitest";
import App from "./App";

const MOCK_QUESTIONS = [
  {
    id: 1,
    domain: "Agentic Architecture & Orchestration",
    domainColor: "#2563eb",
    difficulty: "easy",
    question: "Which loop keeps a Claude coding agent productive?",
    options: [
      "Plan, execute, verify",
      "Guess, patch, hope",
      "Prompt once, never inspect",
      "Remove tests to move faster",
    ],
    correctAnswer: 0,
    explanation: "The steady loop is to plan, execute, and verify the result.",
  },
  {
    id: 2,
    domain: "Prompt Engineering & Structured Output",
    domainColor: "#ea580c",
    difficulty: "medium",
    question: "What improves structured output reliability the most?",
    options: [
      "Looser schemas",
      "Required fields everywhere",
      "A precise schema and validation",
      "Skipping examples",
    ],
    correctAnswer: 2,
    explanation: "A precise schema plus validation narrows ambiguity and catches drift.",
  },
];

vi.mock("./features/exam/loadQuestionBank.js", () => ({
  loadQuestionBank: vi.fn(async () => MOCK_QUESTIONS),
}));

describe("ACCPPracticeExam", () => {
  beforeEach(() => {
    vi.spyOn(Math, "random").mockReturnValue(0.999999);
  });

  afterEach(() => {
    vi.restoreAllMocks();
  });

  it("loads the exam from the start screen and shows question feedback", async () => {
    const user = userEvent.setup();

    render(<App />);

    expect(screen.getByRole("heading", { name: "Claude Certified Architect" })).toBeInTheDocument();

    await user.click(screen.getByRole("button", { name: "Start Practice Exam" }));

    expect(await screen.findByText("Which loop keeps a Claude coding agent productive?")).toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "Next Question" })).not.toBeInTheDocument();

    await user.click(screen.getByRole("button", { name: /Plan, execute, verify/i }));

    expect(screen.getByText("Correct")).toBeInTheDocument();
    expect(screen.getByText(/steady loop is to plan, execute, and verify/i)).toBeInTheDocument();
    expect(screen.getByRole("button", { name: "Next Question" })).toBeInTheDocument();
  });

  it("keeps missed-only retry behavior after the refactor", async () => {
    const user = userEvent.setup();

    render(<App />);

    await user.click(screen.getByRole("button", { name: "Start Practice Exam" }));

    await user.click(await screen.findByRole("button", { name: /Plan, execute, verify/i }));
    await user.click(screen.getByRole("button", { name: "Next Question" }));

    await user.click(screen.getByRole("button", { name: /Required fields everywhere/i }));
    await user.click(screen.getByRole("button", { name: "View Results" }));

    expect(await screen.findByRole("heading", { name: "Keep Training" })).toBeInTheDocument();
    expect(screen.getByText("50%")).toBeInTheDocument();
    expect(screen.getByText(/Missed Questions \(1\)/i)).toBeInTheDocument();

    await user.click(screen.getByRole("button", { name: "Retry Missed Only (1)" }));

    await waitFor(() => {
      expect(screen.getByText("What improves structured output reliability the most?")).toBeInTheDocument();
    });
    expect(screen.getByText(/1 \/ 1 · Retry Missed/i)).toBeInTheDocument();
  });
});
