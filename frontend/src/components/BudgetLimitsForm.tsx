import { useEffect, useState } from "react";
import { useFieldArray, useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import { getBudgetLimits, updateBudgetLimits } from "../api/settings";
import type { BudgetLimit } from "../types/budget";

/** Shared schema — source of truth for client validation and tests. */
export const budgetLimitSchema = z.object({
  id: z.number().optional(),
  category: z.string().min(1, "Category is required").max(100),
  // valueAsNumber on the input keeps this a number in RHF; refine rejects NaN from empty fields.
  monthly_limit: z
    .number({ error: "Enter a valid amount" })
    .refine((value) => Number.isFinite(value), "Enter a valid amount")
    .gt(0, "Must be greater than $0")
    .max(1_000_000, "Must be $1,000,000 or less"),
});

export const budgetLimitsFormSchema = z.object({
  limits: z.array(budgetLimitSchema).min(1, "At least one budget category is required"),
});

export type BudgetLimitsFormValues = z.infer<typeof budgetLimitsFormSchema>;

function formatCurrency(value: number): string {
  return new Intl.NumberFormat("en-US", {
    style: "currency",
    currency: "USD",
    maximumFractionDigits: 0,
  }).format(Number.isFinite(value) ? value : 0);
}

function toFormValues(limits: BudgetLimit[]): BudgetLimitsFormValues {
  return {
    limits: limits.map((limit) => ({
      id: limit.id,
      category: limit.category,
      monthly_limit: limit.monthly_limit,
    })),
  };
}

export type BudgetLimitsFormProps = {
  /** Optional injectors for tests — default to real API client. */
  loadLimits?: () => Promise<BudgetLimit[]>;
  saveLimits?: (limits: BudgetLimit[]) => Promise<BudgetLimit[]>;
};

export function BudgetLimitsForm({
  loadLimits = getBudgetLimits,
  saveLimits = updateBudgetLimits,
}: BudgetLimitsFormProps = {}) {
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState<string | null>(null);
  const [success, setSuccess] = useState<string | null>(null);

  const {
    control,
    register,
    handleSubmit,
    reset,
    watch,
    formState: { errors, isSubmitting },
  } = useForm<BudgetLimitsFormValues>({
    resolver: zodResolver(budgetLimitsFormSchema),
    defaultValues: { limits: [] },
    mode: "onSubmit",
  });

  const { fields } = useFieldArray({ control, name: "limits" });
  const watchedLimits = watch("limits");

  useEffect(() => {
    let cancelled = false;

    loadLimits()
      .then((limits) => {
        if (cancelled) return;
        reset(toFormValues(limits));
        setLoadError(null);
      })
      .catch((err: unknown) => {
        if (cancelled) return;
        setLoadError(err instanceof Error ? err.message : "Failed to load budget limits.");
      })
      .finally(() => {
        if (!cancelled) setLoading(false);
      });

    return () => {
      cancelled = true;
    };
  }, [loadLimits, reset]);

  const onSubmit = async (values: BudgetLimitsFormValues) => {
    setSuccess(null);
    try {
      const updated = await saveLimits(values.limits);
      reset(toFormValues(updated));
      setSuccess("Budget limits saved successfully.");
    } catch (err) {
      // Surface API failures as a form-level alert; field errors stay on fields.
      setLoadError(err instanceof Error ? err.message : "Failed to save budget limits.");
    }
  };

  if (loading) {
    return (
      <p className="status-message" role="status" aria-live="polite">
        Loading budget limits...
      </p>
    );
  }

  if (loadError && fields.length === 0) {
    return (
      <p className="alert alert-error" role="alert">
        {loadError}
      </p>
    );
  }

  const totalBudget = (watchedLimits ?? []).reduce(
    (sum, limit) => sum + (Number(limit?.monthly_limit) || 0),
    0,
  );

  return (
    <form
      className="budget-form"
      onSubmit={handleSubmit(onSubmit)}
      noValidate
      aria-labelledby="budget-form-title"
    >
      <div className="form-header">
        <div>
          <h2 id="budget-form-title">Monthly Budget Limits</h2>
          <p className="form-description">
            Set a spending cap for each category. These limits help track where you may be
            overspending.
          </p>
        </div>
        <div className="total-budget" aria-live="polite">
          <span className="total-label">Total monthly budget</span>
          <span className="total-value">{formatCurrency(totalBudget)}</span>
        </div>
      </div>

      {loadError ? (
        <p className="alert alert-error" role="alert">
          {loadError}
        </p>
      ) : null}
      {success ? (
        <p className="alert alert-success" role="status" aria-live="polite">
          {success}
        </p>
      ) : null}
      {errors.limits?.root?.message || errors.limits?.message ? (
        <p className="alert alert-error" role="alert">
          {errors.limits?.root?.message ?? errors.limits?.message}
        </p>
      ) : null}

      <div className="budget-grid">
        {fields.map((field, index) => {
          const fieldError = errors.limits?.[index]?.monthly_limit;
          const inputId = `budget-limit-${field.id}`;
          const errorId = `${inputId}-error`;

          return (
            <div key={field.id} className="budget-field">
              <label htmlFor={inputId} className="field-label">
                {field.category}
              </label>
              <input type="hidden" {...register(`limits.${index}.category`)} />
              <input type="hidden" {...register(`limits.${index}.id`, { valueAsNumber: true })} />
              <div className="input-wrapper">
                <span className="input-prefix" aria-hidden="true">
                  $
                </span>
                <input
                  id={inputId}
                  type="number"
                  inputMode="decimal"
                  step="1"
                  min="1"
                  max="1000000"
                  aria-invalid={fieldError ? true : undefined}
                  aria-describedby={fieldError ? errorId : undefined}
                  {...register(`limits.${index}.monthly_limit`, { valueAsNumber: true })}
                />
              </div>
              {fieldError?.message ? (
                <p id={errorId} className="field-error" role="alert">
                  {fieldError.message}
                </p>
              ) : null}
            </div>
          );
        })}
      </div>

      <div className="form-actions">
        <button type="submit" className="btn-primary" disabled={isSubmitting}>
          {isSubmitting ? "Saving..." : "Save budget limits"}
        </button>
      </div>
    </form>
  );
}
