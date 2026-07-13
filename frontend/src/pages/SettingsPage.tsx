import { BudgetLimitsForm } from "../components/BudgetLimitsForm";

export function SettingsPage() {
  return (
    <div className="page">
      <header className="page-header">
        <p className="eyebrow">Settings</p>
        <h1>Budget preferences</h1>
      </header>
      <section className="card">
        <BudgetLimitsForm />
      </section>
    </div>
  );
}
