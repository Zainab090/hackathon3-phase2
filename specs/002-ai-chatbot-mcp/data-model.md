# Data Model: AI Chatbot MCP Integration

## Entities

### ChatMessage
Represents a message in a conversation between user and AI assistant

- **id**: Integer (Primary Key)
- **user_id**: Integer (Foreign Key to User) - identifies the user who sent the message
- **conversation_id**: String - identifies the conversation thread
- **sender_type**: Enum ('user', 'assistant') - indicates who sent the message
- **content**: Text - the actual message content
- **timestamp**: DateTime - when the message was created
- **tool_calls**: JSON - any tool calls made as part of this message
- **tool_responses**: JSON - responses from tools called

### ConversationContext
Maintains metadata about a conversation thread

- **id**: String (Primary Key) - unique identifier for the conversation
- **user_id**: Integer (Foreign Key to User) - identifies the user who owns the conversation
- **created_at**: DateTime - when the conversation started
- **updated_at**: DateTime - when the conversation was last updated
- **active**: Boolean - whether the conversation is currently active

## Relationships
- One User has many ChatMessages
- One ConversationContext has many ChatMessages
- One User has many ConversationContexts

## Validation Rules
- ChatMessage.content must not be empty
- ChatMessage.sender_type must be either 'user' or 'assistant'
- ChatMessage.user_id must correspond to an existing User
- ConversationContext.user_id must correspond to an existing User
- ChatMessage.timestamp must be current or past (not future)

## State Transitions
- ChatMessage entities are immutable once created
- ConversationContext.active can transition from true to false when conversation ends