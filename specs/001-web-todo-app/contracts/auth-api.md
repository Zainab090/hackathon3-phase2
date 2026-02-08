# Authentication API Contract

## User Registration
**Endpoint**: `POST /api/auth/register`
**Description**: Creates a new user account
**Authentication**: None required

### Request
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

### Response (201 Created)
```json
{
  "id": "a1b2c3d4-e5f6-7890-1234-567890abcdef",
  "email": "user@example.com",
  "created_at": "2026-01-04T10:00:00Z"
}
```

### Error Responses
- `400 Bad Request`: Invalid input (email format, password strength)
- `409 Conflict`: Email already exists

## User Login
**Endpoint**: `POST /api/auth/login`
**Description**: Authenticates user and returns JWT token
**Authentication**: None required

### Request
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

### Response (200 OK)
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Error Responses
- `400 Bad Request`: Invalid input format
- `401 Unauthorized`: Invalid credentials

## User Logout
**Endpoint**: `POST /api/auth/logout`
**Description**: Logs out the current user
**Authentication**: JWT Bearer token required

### Request
**Headers**:
```
Authorization: Bearer <access_token>
```

### Response (200 OK)
```json
{
  "message": "Successfully logged out"
}
```

### Error Responses
- `401 Unauthorized`: Invalid or expired token