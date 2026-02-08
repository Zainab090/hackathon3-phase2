---
description: "Task list for Web Todo Application feature implementation"
---

# Tasks: Web Todo Application

**Input**: Design documents from `/specs/001-web-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create backend directory structure per implementation plan
- [X] T002 Create frontend directory structure per implementation plan
- [X] T003 [P] Initialize backend requirements.txt with FastAPI, SQLModel, Neon DB driver
- [X] T004 [P] Initialize frontend package.json with Next.js, TypeScript, Tailwind CSS dependencies

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T005 Setup database schema and migrations framework using SQLModel ORM
- [X] T006 [P] Implement JWT-based authentication/authorization framework with Better Auth
- [X] T007 [P] Setup API routing and middleware structure with FastAPI
- [X] T008 Create base models/entities that all stories depend on using SQLModel
- [X] T009 Configure error handling and logging infrastructure
- [X] T010 Setup environment configuration management with .env file
- [X] T011 [P] Configure Next.js frontend with TypeScript and Tailwind CSS
- [X] T012 Implement backend as source of truth for authorization and data ownership
- [X] T013 [P] Create database connection utility in backend/src/database/database.py
- [X] T014 Create API client service in frontend/src/services/api.ts

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - User Registration and Authentication (Priority: P1) 🎯 MVP

**Goal**: Enable new users to create accounts and authenticate to access their personal todo list

**Independent Test**: A new user can register with email and password, receive confirmation, and log in successfully to access the application.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T015 [P] [US1] Contract test for auth endpoints in backend/tests/contract/test_auth.py
- [ ] T016 [P] [US1] Integration test for user registration flow in backend/tests/integration/test_auth.py

### Implementation for User Story 1

- [X] T017 [P] [US1] Create User model in backend/src/models/user.py
- [X] T018 [P] [US1] Create authentication service in backend/src/services/auth_service.py
- [X] T019 [US1] Implement authentication endpoints in backend/src/api/auth.py
- [X] T020 [US1] Add validation and error handling for auth endpoints
- [X] T021 [US1] Create authentication forms in frontend/src/components/AuthForms.tsx
- [X] T022 [US1] Create login page in frontend/src/pages/login.tsx
- [X] T023 [US1] Create register page in frontend/src/pages/register.tsx
- [X] T024 [US1] Implement auth service in frontend/src/services/auth.ts
- [X] T025 [US1] Add auth-aware routing to protect pages

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Create, Read, Update, Delete Tasks (Priority: P1)

**Goal**: Allow authenticated users to manage their personal tasks to organize their work and personal life

**Independent Test**: An authenticated user can create a new task, view all their tasks, update task details, and delete tasks, with all changes persisting across sessions.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T026 [P] [US2] Contract test for tasks endpoints in backend/tests/contract/test_tasks.py
- [ ] T027 [P] [US2] Integration test for task CRUD operations in backend/tests/integration/test_tasks.py

### Implementation for User Story 2

- [X] T028 [P] [US2] Create Task model in backend/src/models/task.py
- [X] T029 [US2] Create task service in backend/src/services/task_service.py
- [X] T030 [US2] Implement tasks endpoints in backend/src/api/tasks.py
- [X] T031 [US2] Add user ID filtering to all task queries in backend/src/api/tasks.py
- [X] T032 [US2] Create TaskList component in frontend/src/components/TaskList.tsx
- [X] T033 [US2] Create TaskItem component in frontend/src/components/TaskItem.tsx
- [X] T034 [US2] Create TaskForm component in frontend/src/components/TaskForm.tsx
- [X] T035 [US2] Create dashboard page in frontend/src/pages/index.tsx
- [X] T036 [US2] Integrate task API calls with frontend components
- [X] T037 [US2] Add loading and error states to task components

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Task Ownership and Security (Priority: P2)

**Goal**: Ensure that user tasks are private and secure so that other users cannot access or modify personal information

**Independent Test**: A user can only access, modify, and delete tasks they own, and cannot see or interact with tasks belonging to other users.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T038 [P] [US3] Integration test for task ownership enforcement in backend/tests/integration/test_security.py
- [ ] T039 [P] [US3] Test unauthorized access attempts in backend/tests/integration/test_security.py

### Implementation for User Story 3

- [X] T040 [P] [US3] Implement JWT token verification middleware in backend/src/api/auth.py
- [X] T041 [US3] Add user ID validation to all task endpoints in backend/src/api/tasks.py
- [X] T042 [US3] Ensure all database queries are filtered by authenticated user ID in backend/src/services/task_service.py
- [X] T043 [US3] Add proper error responses for unauthorized access in backend/src/api/tasks.py
- [X] T044 [US3] Add security checks to frontend API service in frontend/src/services/api.ts
- [X] T045 [US3] Implement proper error handling for 401 responses in frontend components

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T046 [P] Documentation updates in docs/
- [ ] T047 Code cleanup and refactoring
- [ ] T048 Performance optimization across all stories
- [ ] T049 [P] Additional unit tests (if requested) in backend/tests/unit/ and frontend/tests/unit/
- [ ] T050 Security hardening
- [ ] T051 Run quickstart.md validation
- [ ] T052 Add responsive design to frontend components with Tailwind CSS
- [ ] T053 Implement proper error boundaries in frontend
- [ ] T054 Add loading states and user feedback mechanisms
- [ ] T055 Add proper form validation to all user inputs

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Depends on User Story 1 for authentication
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Depends on User Stories 1 and 2

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for auth endpoints in backend/tests/contract/test_auth.py"
Task: "Integration test for user registration flow in backend/tests/integration/test_auth.py"

# Launch all models for User Story 1 together:
Task: "Create User model in backend/src/models/user.py"
Task: "Create authentication service in backend/src/services/auth_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup following spec-driven development methodology
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories) with security-first design
3. Complete Phase 3: User Story 1 with JWT-based authentication
4. **STOP and VALIDATE**: Test User Story 1 independently ensuring backend is source of truth
5. Deploy/demo if ready following RESTful conventions

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready with Next.js/TypeScript frontend and FastAPI/SQLModel backend
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!) with proper user isolation
3. Add User Story 2 → Test independently → Deploy/Demo with JWT authentication
4. Add User Story 3 → Test independently → Deploy/Demo with SQL queries filtered by authenticated user ID
5. Each story adds value without breaking previous stories while maintaining security-first design

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together ensuring monorepo architecture with shared context
2. Once Foundational is done:
   - Developer A: User Story 1 with Next.js frontend components
   - Developer B: User Story 2 with FastAPI backend endpoints
   - Developer C: User Story 3 with SQLModel database operations
3. Stories complete and integrate independently while following production-ready code standards

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- All implementation must follow the Phase II – Todo Full-Stack Web Application Constitution
- Backend must be the source of truth for authorization and data ownership
- All API access must be authenticated via JWT
- SQL queries must always be filtered by authenticated user ID
- Follow security-first design with strict user isolation
- Maintain clear separation of frontend and backend concerns
- Follow RESTful conventions strictly
- Code must be production-ready, readable, and maintainable
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence