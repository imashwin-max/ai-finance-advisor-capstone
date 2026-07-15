# Prompts used in the settings-form workflow drill

Feature under comparison: **monthly budget limits settings form** (`BudgetLimitsForm`), capstone-relevant for AI Finance Advisor.

Sessions were independent (separate branches). Round 2 did not reuse Round 1 conversation context.

## Round 1 — vague (`feature/settings-form-v1-vague`)

Honestly lazy / low-context prompts used while scaffolding the form (combined effect of the branch history):

```
make a settings form
```

and a slightly longer but still underspecified follow-up along the lines of:

```
add settings form for monthly budget limits
```

No file references, no a11y checklist, no zod/RHF constraint, no test/build verification step. Output accepted once it loaded and saved against the API.

## Round 2 — precise (`feature/settings-form-v2-precise`)

```
Explore first (do not edit yet):
- Read frontend/src/components/BudgetLimitsForm.tsx, SettingsPage.tsx,
  frontend/src/api/settings.ts, backend/app/schemas.py, backend/app/routes/settings.py
- Note backend already validates monthly_limit > 0 via Pydantic Field(gt=0)
- Note frontend currently uses ad-hoc useState + a single form-level error string

Then plan and implement a precise rewrite of BudgetLimitsForm with:

Constraints:
- Use react-hook-form + zod + @hookform/resolvers/zod (install if missing)
- Export budgetLimitSchema / budgetLimitsFormSchema for tests
- monthly_limit: number, finite, > 0, <= 1_000_000
- Per-field errors (not one global string for validation)
- Every amount input has visible <label htmlFor>
- Field errors: role="alert" + aria-describedby / aria-invalid
- Success: role="status" aria-live="polite"
- form noValidate so native bubbles don't hide schema messages
- Inject loadLimits/saveLimits props for tests; default to real API
- Do not change backend contract

Verification before stop:
1. Write BudgetLimitsForm.test.tsx covering load, zero amount, max cap, happy save, load failure
2. Run npm test -- --run in frontend until green
3. Run npm run build until green
4. Summarize residual risks
```
