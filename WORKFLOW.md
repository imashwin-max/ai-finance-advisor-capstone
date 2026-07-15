# WORKFLOW.md — vague vs directed AI (budget settings form)

**Repo:** [ai-finance-advisor-capstone](https://github.com/imashwin-max/ai-finance-advisor-capstone)  
**Feature:** monthly budget limits settings form (`BudgetLimitsForm`)  
**Branches:** `feature/settings-form-v1-vague` · `feature/settings-form-v2-precise`  
**Prompts:** see `PROMPTS.md`

## Time (including review)

| Round | Generation | Review / fix until shippable | End-to-end |
| --- | --- | --- | --- |
| 1 — vague | ~15–25 min | ~30+ min of human QA for edge cases, a11y, empty/NaN inputs | **Looks done early, still leaky** |
| 2 — precise | ~35–45 min (explore + plan + implement + tests) | ~10 min fixing a zod/RHF type mismatch after first `tsc` fail | **~45–55 min with green tests + build** |

Round 2 felt slower while generating. Counting review and confidence-to-merge, it was faster end-to-end — verification moved cost left.

## Specific diffs (not vibes)

From `git diff feature/settings-form-v1-vague..feature/settings-form-v2-precise`:

1. **Correctness / validation**  
   Round 1 (`BudgetLimitsForm.tsx`): ad-hoc `useState` per list, `const parsed = value === "" ? 0 : Number(value)`, one form-level `invalid = limits.find(l => l.monthly_limit <= 0)`. Empty fields coerce to `0`; non-numeric input can become `NaN` and still render oddly; no upper bound (backend has `gt=0` but no max).  
   Round 2: exported `budgetLimitsFormSchema` (zod) + `zodResolver`; each `monthly_limit` must be finite, `> 0`, `<= 1_000_000`. Empty/NaN fails with “Enter a valid amount.” Save is not called until the schema passes (asserted in tests).

2. **Accessibility**  
   Round 1: wrapping `<label>` helps, but errors/success are plain `<p className="alert">` with **no** `role="alert"` / `role="status"` / `aria-live`. Invalid fields have no `aria-invalid` or `aria-describedby`.  
   Round 2: stable `htmlFor` ids, per-field `role="alert"`, success `role="status" aria-live="polite"`, load failures in an alert region, `noValidate` on the form.

3. **Review effort / testability**  
   Round 1: no component tests; reviewer must click every category. API is hard-wired inside the component.  
   Round 2: `loadLimits` / `saveLimits` injectors; 5 Vitest cases (load+labels, zero amount, max cap, happy save, load failure). Reviewer reads `npm test -- --run` output.

4. **AI mistake caught in Round 2**  
   First `npm run build` failed: `z.coerce.number()` made zod’s *input* type `unknown`, which broke `zodResolver` typing against `useForm<BudgetLimitsFormValues>`. The model’s first schema choice looked fine at runtime in tests but failed the typecheck gate. Fix: drop coerce, keep `valueAsNumber: true` on `register`, use `z.number().refine(Number.isFinite, ...)`. Without the build verification step, that latent typing debt would have shipped.

Also noted from Round 1 review (human-caught, not machine-gated): success and error messages competed in the same visual slot without live-region semantics — screen-reader users got no reliable announcement.

## What this changes for the capstone

Vague prompting optimized for “settings page that saves.” Directed prompting optimized for “budget limits fail closed, match backend `gt=0`, and prove it.” Rules promoted into `CLAUDE.md` are the ones that would have blocked Round 1’s defects at session start — use them for FE-06 onward (transactions, chat, reports forms).
