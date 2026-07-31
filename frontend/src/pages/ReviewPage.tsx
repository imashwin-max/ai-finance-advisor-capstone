import { FormEvent, useState } from "react";

import {
  uploadWeeklyReview,
  type WeeklyReviewResponse,
} from "../api/review";

function formatRupees(value: number): string {
  return new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    maximumFractionDigits: 0,
  }).format(value);
}

export function ReviewPage() {
  const [file, setFile] = useState<File | null>(null);
  const [result, setResult] = useState<WeeklyReviewResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();

    if (!file) {
      setError("Choose a CSV file before creating a review.");
      return;
    }

    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const response = await uploadWeeklyReview(file);
      setResult(response);
    } catch (requestError) {
      setError(
        requestError instanceof Error
          ? requestError.message
          : "Unable to create the weekly review.",
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="page">
      <header className="page-header">
        <p className="eyebrow">Weekly review agent</p>
        <h1>Turn a transaction CSV into a grounded weekly review.</h1>
        <p className="page-intro">
          Upload a CSV with <code>date</code>, <code>amount</code>,
          <code> category</code>, and <code> type</code> columns. The file is
          analysed for this request and is not saved.
        </p>
      </header>

      <section className="card">
        <form className="upload-form" onSubmit={handleSubmit}>
          <label className="file-field">
            <span className="field-label">Transaction CSV</span>
            <input
              type="file"
              accept=".csv,text/csv"
              onChange={(event) => setFile(event.target.files?.[0] ?? null)}
            />
          </label>

          {file && <p className="selected-file">Selected: {file.name}</p>}
          {error && <p className="alert alert-error">{error}</p>}

          <button type="submit" className="btn-primary" disabled={loading}>
            {loading ? "Creating review..." : "Create weekly review"}
          </button>
        </form>
      </section>

      {result && (
        <>
          <section className="review-summary">
            <div className="summary-card">
              <span className="summary-label">Selected period</span>
              <strong>
                {result.summary.period.start_date} to{" "}
                {result.summary.period.end_date}
              </strong>
            </div>
            <div className="summary-card">
              <span className="summary-label">Recorded expense spending</span>
              <strong>{formatRupees(result.summary.total_expense_spending)}</strong>
            </div>
            <div className="summary-card">
              <span className="summary-label">Expense transactions</span>
              <strong>{result.summary.transaction_count}</strong>
            </div>
          </section>

          <section className="card review-card">
            <p className="eyebrow">Agent review</p>
            <div className="review-text">{result.review}</div>
            <p className="data-note">{result.data_note}</p>
          </section>

          <section className="review-grid">
            <section className="card">
              <h2>Top expense categories</h2>
              <ul className="result-list">
                {result.summary.category_totals.slice(0, 5).map((item) => (
                  <li key={item.category}>
                    <span>{item.category}</span>
                    <strong>{formatRupees(item.total)}</strong>
                  </li>
                ))}
              </ul>
            </section>

            <section className="card">
              <h2>Comparison flags</h2>
              {result.summary.comparison_available ? (
                result.summary.higher_than_previous_week_flags.length > 0 ? (
                  <ul className="result-list">
                    {result.summary.higher_than_previous_week_flags.map((flag) => (
                      <li key={flag.category}>
                        <span>
                          {flag.category} · {flag.percentage_increase}% higher
                        </span>
                        <strong>
                          {formatRupees(flag.previous_total)} →{" "}
                          {formatRupees(flag.current_total)}
                        </strong>
                      </li>
                    ))}
                  </ul>
                ) : (
                  <p className="status-message">
                    No category met the higher-than-prior-week review rule.
                  </p>
                )
              ) : (
                <p className="status-message">
                  No previous seven-day period is available for comparison.
                </p>
              )}
            </section>
          </section>
        </>
      )}
    </div>
  );
}
