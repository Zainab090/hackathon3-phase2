# API Contract: Chat Endpoint

## Endpoint: POST /api/{user_id}/chat

### Description
Processes a user's natural language message and returns an AI response with any tool call results.

### Request Parameters
- **user_id** (path): Integer - The ID of the user making the request (must match JWT)

### Request Body
```json
{
  "message": "String - The user's natural language message",
  "conversation_id": "String (optional) - Identifier for the conversation thread"
}
```

### Headers
- **Authorization**: "Bearer {jwt_token}" - Valid JWT token for authentication

### Response
```json
{
  "conversation_id": "String - Identifier for the conversation thread",
  "response": "String - The AI's response text",
  "tool_calls": [
    {
      "tool_name": "String - Name of the tool called",
      "arguments": "Object - Arguments passed to the tool",
      "result": "Object - Result returned by the tool"
    }
  ]
}
```

### Success Response Codes
- **200 OK**: Request processed successfully

### Error Response Codes
- **400 Bad Request**: Invalid request format or missing required fields
- **401 Unauthorized**: Invalid or missing JWT token
- **403 Forbidden**: JWT token user_id doesn't match the path user_id
- **404 Not Found**: User doesn't exist
- **500 Internal Server Error**: Unexpected server error during processing

### Security Requirements
- All requests must include a valid JWT token in the Authorization header
- The user_id in the path must match the user_id in the JWT token
- All responses must be filtered to only include data belonging to the authenticated user