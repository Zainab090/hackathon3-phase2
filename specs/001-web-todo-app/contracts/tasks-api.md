# Tasks API Contract

## Get All Tasks
**Endpoint**: `GET /api/tasks`
**Description**: Retrieves all tasks for the authenticated user
**Authentication**: JWT Bearer token required

### Request
**Headers**:
```
Authorization: Bearer <access_token>
```

### Response (200 OK)
```json
[
  {
    "id": "a1b2c3d4-e5f6-7890-1234-567890abcdef",
    "title": "Complete project proposal",
    "description": "Finish the project proposal document and send to stakeholders",
    "completed": false,
    "user_id": "z9y8x7w6-v5u4-3210-fedc-ba9876543210",
    "created_at": "2026-01-04T09:00:00Z",
    "updated_at": "2026-01-04T09:00:00Z"
  },
  {
    "id": "b2c3d4e5-f6g7-8901-2345-67890abcdef1",
    "title": "Schedule team meeting",
    "description": "Schedule the weekly team sync for Friday",
    "completed": true,
    "user_id": "z9y8x7w6-v5u4-3210-fedc-ba9876543210",
    "created_at": "2026-01-04T08:30:00Z",
    "updated_at": "2026-01-04T09:15:00Z"
  }
]
```

### Error Responses
- `401 Unauthorized`: Invalid or expired token

## Create Task
**Endpoint**: `POST /api/tasks`
**Description**: Creates a new task for the authenticated user
**Authentication**: JWT Bearer token required

### Request
**Headers**:
```
Authorization: Bearer <access_token>
```

**Body**:
```json
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread, fruits",
  "completed": false
}
```

### Response (201 Created)
```json
{
  "id": "c3d4e5f6-g7h8-9012-3456-7890abcdef12",
  "title": "Buy groceries",
  "description": "Milk, eggs, bread, fruits",
  "completed": false,
  "user_id": "z9y8x7w6-v5u4-3210-fedc-ba9876543210",
  "created_at": "2026-01-04T10:30:00Z",
  "updated_at": "2026-01-04T10:30:00Z"
}
```

### Error Responses
- `400 Bad Request`: Invalid input (missing required fields)
- `401 Unauthorized`: Invalid or expired token

## Get Task by ID
**Endpoint**: `GET /api/tasks/{task_id}`
**Description**: Retrieves a specific task for the authenticated user
**Authentication**: JWT Bearer token required

### Request
**Headers**:
```
Authorization: Bearer <access_token>
```

**Path Parameters**:
- `task_id`: UUID of the task to retrieve

### Response (200 OK)
```json
{
  "id": "a1b2c3d4-e5f6-7890-1234-567890abcdef",
  "title": "Complete project proposal",
  "description": "Finish the project proposal document and send to stakeholders",
  "completed": false,
  "user_id": "z9y8x7w6-v5u4-3210-fedc-ba9876543210",
  "created_at": "2026-01-04T09:00:00Z",
  "updated_at": "2026-01-04T09:00:00Z"
}
```

### Error Responses
- `401 Unauthorized`: Invalid or expired token
- `404 Not Found`: Task does not exist or does not belong to user

## Update Task
**Endpoint**: `PUT /api/tasks/{task_id}`
**Description**: Updates a specific task for the authenticated user
**Authentication**: JWT Bearer token required

### Request
**Headers**:
```
Authorization: Bearer <access_token>
```

**Path Parameters**:
- `task_id`: UUID of the task to update

**Body**:
```json
{
  "title": "Updated task title",
  "description": "Updated task description",
  "completed": true
}
```

### Response (200 OK)
```json
{
  "id": "a1b2c3d4-e5f6-7890-1234-567890abcdef",
  "title": "Updated task title",
  "description": "Updated task description",
  "completed": true,
  "user_id": "z9y8x7w6-v5u4-3210-fedc-ba9876543210",
  "created_at": "2026-01-04T09:00:00Z",
  "updated_at": "2026-01-04T11:00:00Z"
}
```

### Error Responses
- `400 Bad Request`: Invalid input
- `401 Unauthorized`: Invalid or expired token
- `404 Not Found`: Task does not exist or does not belong to user

## Delete Task
**Endpoint**: `DELETE /api/tasks/{task_id}`
**Description**: Deletes a specific task for the authenticated user
**Authentication**: JWT Bearer token required

### Request
**Headers**:
```
Authorization: Bearer <access_token>
```

**Path Parameters**:
- `task_id`: UUID of the task to delete

### Response (204 No Content)
No response body

### Error Responses
- `401 Unauthorized`: Invalid or expired token
- `404 Not Found`: Task does not exist or does not belong to user