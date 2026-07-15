# CLAUDE.md

## Project
AI Finance Advisor — a full-stack app combining structured financial data
with conversational AI for personal finance insights.

## Stack
- Backend: FastAPI + SQLAlchemy + JWT auth
- Data: Pandas for CSV parsing, ReportLab for PDF export
- AI: Google Gemini (chat-based financial Q&A)
- Frontend: React + TypeScript + Vite + Recharts + Framer Motion
- Forms: react-hook-form + zod + `@hookform/resolvers` (see rules below)

## Commands
- Frontend: `cd frontend && npm run dev` | `npm run build` | `npm test -- --run`
- Backend: `cd backend && uvicorn app.main:app --reload` (after deps + `.env`)
- **Do not stop a feature until `npm test -- --run` and `npm run build` are green** when the change touches UI logic.

## Conventions
- Conventional Commits for all commits (feat, fix, docs, chore, refactor, test)
- Backend routes grouped by resource (auth, transactions, reports, chat, settings)
- Frontend components typed with TypeScript, no implicit any
- Environment secrets in `.env`, never committed

## Project rules (from settings-form workflow drill)

1. **Settings and other multi-field forms use react-hook-form + zod via `@hookform/resolvers/zod`, never ad-hoc `useState` maps with manual `if (value <= 0)` checks.** Export the schema next to the component (e.g. `budgetLimitsFormSchema`) so tests and UI share one source of truth. Align client bounds with backend Pydantic (`monthly_limit > 0`; also enforce a documented client max).

2. **Every form control has a visible label tied with `htmlFor`/`id`. Validation errors use `role="alert"` and `aria-describedby` on the invalid field; success uses `role="status"` and `aria-live="polite"`.** Do not rely on unannounced `<p className="alert">` text alone. Prefer `noValidate` on forms so native browser bubbles do not hide schema messages.

3. **Injectable data dependencies for components that call APIs** (`loadLimits` / `saveLimits` props with defaults to the real client) so tests do not need a live backend. When you claim validation behavior, add a Testing Library test and run `npm test -- --run` before finishing.

4. **Prefer `z.number()` + RHF `valueAsNumber` over `z.coerce.number()` in this stack** when using zodResolver — coerce widens the input type to `unknown` and breaks `useForm<T>` typechecking under `tsc -b`. Always run `npm run build` after schema changes.

## Notes for AI assistant
- Prioritize grounding AI responses in actual user data over generic output
- Auth (JWT) and demo data seeding are already implemented
- Budget settings live under `/settings` (frontend) and `/settings/budget-limits` (API)
