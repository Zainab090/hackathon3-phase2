# Data Model: Web Todo Application

## User Entity

**Fields:**
- `id` (UUID): Unique identifier for the user
- `email` (String, unique, not null): User's email address for login
- `password_hash` (String, not null): Hashed password using secure algorithm
- `created_at` (DateTime, not null): Timestamp of account creation
- `updated_at` (DateTime, not null): Timestamp of last update

**Relationships:**
- One-to-many with Task entity (user has many tasks)

**Validation Rules:**
- Email must be a valid email format
- Password must meet minimum security requirements (8+ characters)
- Email must be unique across all users

## Task Entity

**Fields:**
- `id` (UUID): Unique identifier for the task
- `title` (String, not null): Title of the task (max 255 chars)
- `description` (Text): Optional detailed description of the task
- `completed` (Boolean, default false): Completion status of the task
- `user_id` (UUID, not null): Foreign key linking to the owning user
- `created_at` (DateTime, not null): Timestamp of task creation
- `updated_at` (DateTime, not null): Timestamp of last update

**Relationships:**
- Many-to-one with User entity (task belongs to one user)

**Validation Rules:**
- Title must not be empty
- User ID must reference an existing user
- Only the owning user can modify the task

## State Transitions

**Task State Transitions:**
- `incomplete` → `completed`: When user marks task as done
- `completed` → `incomplete`: When user unmarks task as done

**User State Transitions:**
- `inactive` → `active`: Upon successful registration and verification
- `active` → `suspended`: If account violates terms (future feature)