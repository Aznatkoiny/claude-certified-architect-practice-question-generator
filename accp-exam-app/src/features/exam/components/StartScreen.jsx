import React from "react";
import { QUESTION_BANK_METADATA } from "../../../data/questionBankMetadata";

function StatCard({ label, value }) {
  return (
    <div className="stat-card">
      <dt className="stat-card__label">{label}</dt>
      <dd className="stat-card__value">{value}</dd>
    </div>
  );
}

export function StartScreen({ domainEntries, heroSrc, isLoading, onStart }) {
  return (
    <section className="hero-panel" aria-labelledby="exam-title">
      <div className="hero-panel__copy">
        <p className="eyebrow">ACCP Foundations Practice Interface</p>
        <h1 className="hero-title" id="exam-title">
          Claude Certified Architect
        </h1>
        <p className="hero-subtitle">
          Train on weighted scenario-driven questions with immediate explanations, domain-level scoring, and a retry-missed loop built for deliberate practice.
        </p>

        <dl className="stat-grid">
          <StatCard label="Questions" value={QUESTION_BANK_METADATA.questionCount} />
          <StatCard label="Pass Mark" value="80%" />
          <StatCard label="Format" value="Single-Choice" />
        </dl>

        <button
          className="button button--primary"
          type="button"
          onClick={onStart}
          disabled={isLoading}
        >
          {isLoading ? "Building Exam…" : "Start Practice Exam"}
        </button>
      </div>

      <div className="hero-panel__rail">
        <div className="hero-art">
          <img
            className="hero-art__image"
            src={heroSrc}
            alt=""
            aria-hidden="true"
            width="343"
            height="361"
            fetchPriority="high"
          />
        </div>

        <section className="domain-card" aria-labelledby="domain-breakdown-heading">
          <div className="domain-card__header">
            <p className="eyebrow">Weighted Study Map</p>
            <h2 id="domain-breakdown-heading">Domain Breakdown</h2>
          </div>

          <ul className="domain-list">
            {domainEntries.map(([name, { weight, color }]) => (
              <li className="domain-list__item" key={name}>
                <div className="domain-list__row">
                  <span>{name}</span>
                  <strong>{weight}%</strong>
                </div>
                <div className="domain-list__track" aria-hidden="true">
                  <div
                    className="domain-list__fill"
                    style={{
                      width: `${weight}%`,
                      backgroundColor: color,
                    }}
                  />
                </div>
              </li>
            ))}
          </ul>
        </section>
      </div>
    </section>
  );
}
