---
id: "001"
title: "Update Phase III Constitution"
stage: "constitution"
date_iso: "2026-02-08"
surface: "agent"
model: "Qwen Code"
feature: "none"
branch: "main"
user: "DADAbhai.traders"
command: "/sp.constitution"
labels:
  - "constitution"
  - "phase-iii"
  - "todo-ai-chatbot"
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - ".specify/memory/constitution.md"
  - ".specify/templates/plan-template.md"
  - ".specify/templates/spec-template.md"
  - ".specify/templates/tasks-template.md"
  - "README.md"
tests_yaml: []
prompt_text: |
  Project: Phase III – Todo AI Chatbot

  Governing Principles:

  Spec-driven, agentic development using Claude Code + Spec-Kit Plus

  No manual coding; all backend and frontend changes via agent prompts

  Stateless architecture: server holds no conversation state; database is source of truth

  AI agents operate strictly through MCP tools for all task operations

  Friendly, human-like confirmation for all user actions

  Robust error handling for missing tasks or invalid requests

  Architectural Rules:

  Frontend: OpenAI ChatKit with OpenRouter endpoint, React + TypeScript

  Backend: Python FastAPI + OpenAI Agents SDK + Official MCP SDK

  Database: Neon Serverless PostgreSQL via SQLModel ORM

  Authentication: Better Auth with JWT-based stateless auth

  MCP Server exposes tools: add_task, list_tasks, complete_task, delete_task, update_task

  AI agents invoke MCP tools; never bypass tools for direct DB manipulation

  Environment & Configuration:

  All secrets (DB URL, JWT secret, OpenRouter API key) defined in root .env

  Claude Code assumes environment variables are present; do NOT scaffold or invent values

  OpenRouter API key passed via environment variable OPENROUTER_API_KEY

  Conversation context persisted in DB; AI agent remains stateless

  Security Rules:

  Backend independently validates JWT tokens for all requests

  User identity derived from JWT; user_id path parameter must match JWT

  Requests with invalid or missing JWT must return 401 Unauthorized

  Development Constraints:

  Chatbot frontend scaffolding may be assumed complete

  REST API endpoints must match spec exactly

  Agent logic strictly uses MCP tools for tasks

  No local memory storage for conversations or tasks

  Quality Standards:

  Clear separation of frontend and backend responsibilities

  Statelss endpoints, reproducible requests

  Agentic Dev Stack workflow strictly followed (Spec → Plan → Tasks → Implement)

  Production-ready, maintainable, readable code

  Specs are the single source of truth

  Out of Scope:

  Advanced task features (reminders, AI-generated task suggestions beyond MCP)

  Non-OpenRouter AI models

  OAuth or role-based access control beyond Better Auth defaults
response_text: |
  Successfully updated the project constitution to reflect Phase III principles for the Todo AI Chatbot. The constitution file was updated from version 1.0.0 to 1.1.0, and all dependent templates were updated to align with the new principles. This includes changes to the plan template, spec template, tasks template, and README file. The new constitution emphasizes spec-driven, agentic development, no manual coding, stateless architecture, MCP-driven operations, and the new tech stack requirements.
outcome: |
  The constitution has been successfully updated to govern the development of the Phase III Todo AI Chatbot project. All related templates have been updated to ensure consistency across the development workflow.
evaluation: |
  The constitution update was completed successfully with all dependent files updated. The new principles are clearly articulated and aligned with the project requirements.
---

# Constitution Update for Phase III – Todo AI Chatbot

The project constitution has been successfully updated to govern the development of the Phase III Todo AI Chatbot project. This update reflects the transition from the Phase II Todo Full-Stack Web Application to the new AI-powered chatbot application.

## Changes Made

- Updated constitution version from 1.0.0 to 1.1.0
- Revised core principles to emphasize:
  - Spec-driven, agentic development using Claude Code + Spec-Kit Plus
  - No manual coding policy
  - Stateless architecture with database as source of truth
  - MCP-driven operations
  - AI chatbot interface requirements
- Updated architectural requirements to reflect new tech stack
- Modified development workflow to align with agentic development practices
- Updated out-of-scope items to exclude Phase II features

## Templates Updated

- `.specify/templates/plan-template.md` - Updated constitution check section
- `.specify/templates/spec-template.md` - Updated functional requirements
- `.specify/templates/tasks-template.md` - Updated implementation notes
- `README.md` - Updated to reflect new project direction and tech stack

## Impact Assessment

This constitution update ensures that all future development activities for the Phase III Todo AI Chatbot project will follow the specified principles and guidelines. The changes promote consistency across the development workflow and establish clear expectations for implementation.