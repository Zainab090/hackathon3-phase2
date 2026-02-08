---
id: 1
title: Update Project Constitution
stage: constitution
date_iso: 2026-01-04
surface: agent
model: Qwen
feature: none
branch: main
user: DADAbhai.traders
command: /sp.constitution
labels:
  - constitution
  - governance
  - setup
spec: null
ticket: null
adr: null
pr: null
files_yaml:
  - .specify/memory/constitution.md
  - .specify/templates/plan-template.md
  - .specify/templates/spec-template.md
  - .specify/templates/tasks-template.md
tests_yaml: []
---

# Update Project Constitution

## Prompt Text

```
Project: Phase II – Todo Full-Stack Web Application (Web Upgrade)

Governing Principles:
- Spec-driven development using GitHub Spec-Kit Plus
- No manual coding; all implementation via Claude Code
- Monorepo architecture with shared context for frontend and backend
- Security-first design with strict user isolation
- Backend is the source of truth for authorization and data ownership

Architectural Rules:
- Frontend: Next.js 16+ (App Router), TypeScript, Tailwind CSS
- Backend: Python FastAPI with SQLModel ORM
- Database: Neon Serverless PostgreSQL
- Authentication: Better Auth issuing JWT tokens
- JWT-based stateless authentication across services
- All API access must be authenticated via JWT

Environment & Configuration:
- All required secrets, API keys, database URLs, and auth secrets
  are already defined in a root-level `.env` file
- Claude Code must assume environment variables are available
- Do NOT scaffold, request, or invent environment values
- Shared JWT secret: BETTER_AUTH_SECRET (used by frontend & backend)

Security Rules:
- Backend must independently verify JWT tokens
- User identity must be derived from JWT, not request body
- URL user_id must match authenticated JWT user
- Requests without valid JWT return 401 Unauthorized

Development Constraints:
- Next.js application initialization may be assumed complete
- No time should be spent scaffolding the frontend project
- REST API endpoints must strictly match the provided spec
- SQL queries must always be filtered by authenticated user ID

Quality Standards:
- Clear separation of frontend and backend concerns
- RESTful conventions followed strictly
- SQLModel used for all database operations
- Production-ready, readable, maintainable code
- Specs are the single source of truth

Out of Scope:
- Phase III chatbot features
- Advanced task features (AI, reminders, due dates)
- OAuth providers beyond Better Auth defaults
- Role-based access control
```

## Response Text

Updated the project constitution with specific principles for the Phase II Todo Full-Stack Web Application. The new constitution includes:

- Core principles for spec-driven development, monorepo architecture, security-first design, backend as source of truth, and JWT-based authentication
- Architectural requirements for frontend (Next.js, TypeScript, Tailwind CSS) and backend (Python FastAPI, SQLModel ORM)
- Security requirements with JWT token validation and user isolation
- Development workflow with environment configuration and quality standards
- Governance section with version 1.0.0

Updated dependent templates to align with the new constitution:
- Updated plan template with constitution check requirements
- Updated spec template with functional requirements aligned to constitution
- Updated tasks template with foundational tasks and implementation strategy

## Outcome

The project constitution has been successfully updated to version 1.0.0 with specific principles for the Phase II Todo Full-Stack Web Application. All dependent templates have been updated to align with the new constitution. The constitution includes governance principles, architectural requirements, security rules, and development constraints as specified.