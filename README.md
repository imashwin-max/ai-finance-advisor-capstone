# AI Finance Advisor

A full-stack personal finance platform that combines structured financial data with conversational AI. Users can track spending, generate reports, and ask natural-language questions—such as *"Where did I overspend this month?"*—and receive answers grounded in their actual transaction history.

## Overview

Most finance tools stop at dashboards. This project pairs traditional data management (transactions, budgets, reports) with an AI assistant powered by Google Gemini, so insights are accessible through conversation as well as charts.

**Planned capabilities:**

- Transaction import and categorization (CSV)
- Spending summaries and PDF report export
- JWT-authenticated, multi-user support with demo data seeding
- Chat-based financial Q&A grounded in user-specific data

## Tech Stack

| Layer | Technologies |
|-------|-------------|
| **Backend** | FastAPI, SQLAlchemy, JWT authentication |
| **Data** | Pandas (CSV parsing), ReportLab (PDF export) |
| **AI** | Google Gemini |
| **Frontend** | React, TypeScript, Vite, Recharts, Framer Motion |

## Project Status

**Capstone project — Week 1 (setup phase)**

The repository currently contains project scaffolding and documentation. Application code, setup instructions, and deployment configuration will be added as development progresses.

## Roadmap

- [ ] Multi-turn conversational financial Q&A
- [ ] Spending pattern and anomaly detection
- [ ] Improved multi-user data isolation
- [ ] Deployment hardening

## License

This project is licensed under the [MIT License](LICENSE).

## Workflow drill (Foundations)

Settings form built twice to practice directed AI use:

| Branch | Prompt style |
|--------|--------------|
| `feature/settings-form-v1-vague` | One-line / low-context prompt |
| `feature/settings-form-v2-precise` | Explore → plan → code + tests/build gate |

Comparison write-up: [`WORKFLOW.md`](./WORKFLOW.md). Prompts: [`PROMPTS.md`](./PROMPTS.md). Rules learned: [`CLAUDE.md`](./CLAUDE.md).

