import { FormEvent, useEffect, useState } from "react";
import { getBudgetLimits, updateBudgetLimits } from "../api/settings";
import type { BudgetLimit } from "../types/budget";
import { getErrorMessage } from "../utils/errors";

function formatCurrency(value: number): string {
  return new Intl.NumberFormat("en-US", {
    style: "currency",
    currency: "USD",
    maximumFractionDigits: 0,
  }).format(value);
}

export function BudgetLimitsForm() {
  const [limits, setLimits] = useState<BudgetLimit[]>([]);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState<string | null>(null);

  useEffect(() => {
    getBudgetLimits()
      .then(setLimits)
      .catch((err) => setError(getErrorMessage(err, "Failed to load budget limits.")))
      .finally(() => setLoading(false));
  }, []);

  const handleLimitChange = (category: string, value: string) => {
    const parsed = value === "" ? 0 : Number(value);
    setLimits((current) =>
      current.map((limit) =>
        limit.category === category ? { ...limit, monthly_limit: parsed } : limit,
      ),
    );
    setSuccess(null);
  };

  const handleSubmit = async (event: FormEvent) => {
    event.preventDefault();
    setSaving(true);
    setError(null);
    setSuccess(null);

    const invalid = limits.find((limit) => limit.monthly_limit <= 0);
    if (invalid) {
      setError(`"${invalid.category}" must be greater than $0.`);
      setSaving(false);
      return;
    }

    try {
      const updated = await updateBudgetLimits(limits);
      setLimits(updated);
      setSuccess("Budget limits saved successfully.");
    } catch (err) {
      setError(getErrorMessage(err, "Failed to save budget limits."));
    } finally {
      setSaving(false);
    }
  };

  if (loading) {
    return <p className="status-message">Loading budget limits...</p>;
  }

  const totalBudget = limits.reduce((sum, limit) => sum + limit.monthly_limit, 0);

  return (
    <form className="budget-form" onSubmit={handleSubmit}>
      <div className="form-header">
        <div>
          <h2>Monthly Budget Limits</h2>
          <p className="form-description">
            Set a spending cap for each category. These limits help track where you may be
            overspending.
          </p>
        </div>
        <div className="total-budget">
          <span className="total-label">Total monthly budget</span>
          <span className="total-value">{formatCurrency(totalBudget)}</span>
        </div>
      </div>

      {error && <p className="alert alert-error">{error}</p>}
      {success && <p className="alert alert-success">{success}</p>}

      <div className="budget-grid">
        {limits.map((limit) => (
          <label key={limit.category} className="budget-field">
            <span className="field-label">{limit.category}</span>
            <div className="input-wrapper">
              <span className="input-prefix">$</span>
              <input
                type="number"
                min="1"
                step="1"
                value={limit.monthly_limit || ""}
                onChange={(event) => handleLimitChange(limit.category, event.target.value)}
                aria-label={`${limit.category} monthly limit`}
              />
            </div>
          </label>
        ))}
      </div>

      <div className="form-actions">
        <button type="submit" className="btn-primary" disabled={saving}>
          {saving ? "Saving..." : "Save budget limits"}
        </button>
      </div>
    </form>
  );
}
