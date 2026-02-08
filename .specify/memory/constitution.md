<!-- SYNC IMPACT REPORT
Version change: 1.0.0 -> 1.1.0
Modified principles: All principles (Phase II -> Phase III)
Added sections: New Phase III principles and rules
Removed sections: Phase II principles
Templates requiring updates:
- .specify/templates/plan-template.md ✅ updated
- .specify/templates/spec-template.md ✅ updated
- .specify/templates/tasks-template.md ✅ updated
- .specify/templates/commands/*.md ✅ reviewed
- README.md ✅ updated
Follow-up TODOs: None
-->

# Phase III – Todo AI Chatbot Constitution

## Core Principles

### I. Spec-Driven, Agentic Development
All development follows GitHub Spec-Kit Plus methodology with comprehensive specifications before implementation; No code implementation without prior spec approval; Claude Code is the primary implementation tool; All changes must be traceable to specific spec requirements; AI agents operate strictly through MCP tools for all task operations.

### II. No Manual Coding Policy
All backend and frontend changes must be made via agent prompts; No direct code modifications by humans; All changes are tracked through prompt history records; Development follows the agentic dev stack workflow (Spec → Plan → Tasks → Implement).

### III. Stateless Architecture
Server holds no conversation state; Database is the source of truth; Conversation context persisted in DB; AI agent remains stateless; All endpoints are stateless with reproducible requests.

### IV. MCP-Driven Operations
MCP Server exposes tools: add_task, list_tasks, complete_task, delete_task, update_task; AI agents invoke MCP tools exclusively; Never bypass tools for direct DB manipulation; AI agents operate through MCP tools for all task operations.

### V. Friendly User Experience
Friendly, human-like confirmation for all user actions; Clear separation of frontend and backend responsibilities; Intuitive chatbot interface for task management; Responsive and accessible frontend design.

### VI. Robust Error Handling
Comprehensive error handling for missing tasks or invalid requests; Graceful degradation when services are unavailable; Clear error messages for user guidance; Proper HTTP status codes for all error conditions.

## Architectural Requirements

### Frontend Technology Stack
- OpenAI ChatKit with OpenRouter endpoint for chat interface
- React + TypeScript for all frontend development
- Client-side rendering with proper state management
- Responsive design compatible with multiple device sizes

### Backend Technology Stack
- Python FastAPI for all backend API development
- OpenAI Agents SDK for AI functionality
- Official MCP SDK for MCP tool integration
- Proper async/await patterns for performance optimization

### Database Requirements
- Neon Serverless PostgreSQL via SQLModel ORM for data persistence
- All SQL queries must be filtered by authenticated user ID
- SQLModel models must include proper relationships and constraints
- Database migrations are handled through proper versioning
- Data integrity is maintained through proper foreign key relationships

### Security Requirements
- All API endpoints must validate JWT tokens independently
- User identity must be derived from JWT claims, never from request body
- URL parameters must match authenticated JWT user context
- Requests without valid JWT tokens return 401 Unauthorized status
- Backend services must independently verify JWT tokens for each request
- Authentication is implemented using Better Auth with JWT-based stateless auth

## Development Workflow

### Environment & Configuration
- All required secrets and API keys are available in root-level `.env` file
- Claude Code assumes environment variables are present; do NOT scaffold or invent values
- OpenRouter API key passed via environment variable OPENROUTER_API_KEY
- Development environment assumes Next.js application is already initialized
- No time should be spent on scaffolding frontend projects
- Shared JWT secret `BETTER_AUTH_SECRET` is used across services

### Quality Standards
- Code must be production-ready with proper error handling
- Clear separation between frontend and backend concerns
- All functionality must be properly tested with unit and integration tests
- Code follows consistent formatting and naming conventions
- Production-ready, maintainable, readable code
- Specs are the single source of truth

### Out of Scope
- Advanced task features (reminders, AI-generated task suggestions beyond MCP)
- Non-OpenRouter AI models
- OAuth or role-based access control beyond Better Auth defaults
- Phase II features are explicitly excluded

## Governance

This constitution governs all development activities for the Phase III Todo AI Chatbot project. All pull requests and code reviews must verify compliance with these principles. Any deviation from these principles must be documented with justification. New features and changes must align with these governing principles. Version updates to this constitution require explicit approval and documentation of changes.

**Version**: 1.1.0 | **Ratified**: 2026-01-04 | **Last Amended**: 2026-02-08