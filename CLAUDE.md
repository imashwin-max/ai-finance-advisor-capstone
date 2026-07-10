# CLAUDE.md

## Project
AI Finance Advisor — a full-stack app combining structured financial data 
with conversational AI for personal finance insights.

## Stack
- Backend: FastAPI + SQLAlchemy + JWT auth
- Data: Pandas for CSV parsing, ReportLab for PDF export
- AI: Google Gemini (chat-based financial Q&A)
- Frontend: React + TypeScript + Vite + Recharts + Framer Motion

## Conventions
- Conventional Commits for all commits (feat, fix, docs, chore, refactor)
- Backend routes grouped by resource (auth, transactions, reports, chat)
- Frontend components typed with TypeScript, no implicit any
- Environment secrets in .env, never committed

## Notes for AI assistant
- Prioritize grounding AI responses in actual user data over generic output
- Auth (JWT) and demo data seeding are already implemented
