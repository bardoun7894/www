# VideoAvatar Database Documentation

This document describes the database schema for the VideoAvatar system, which uses Supabase as the database backend.

## Overview

The VideoAvatar database is designed to store all data related to user conversations, avatar interactions, system metrics, and knowledge base. The schema follows best practices for PostgreSQL with proper indexing and row-level security policies.

## Tables

### Users

Stores user profiles and preferences.

| Column | Type | Description |
|---------|------|-------------|
| id | UUID | Primary key |
| email | VARCHAR(255) | User email (unique) |
| name | VARCHAR(255) | User display name |
| preferences | JSONB | User preferences in JSON format |
| created_at | TIMESTAMP | Account creation time |
| updated_at | TIMESTAMP | Last update time |

### Conversations

Stores conversation sessions between users and avatars.

| Column | Type | Description |
|---------|------|-------------|
| id | UUID | Primary key |
| user_id | UUID | Foreign key to users.id |
| persona_id | VARCHAR(255) | Tavus persona ID |
| replica_id | VARCHAR(255) | Tavus replica ID |
| status | VARCHAR(50) | Conversation status (active, ended) |
| created_at | TIMESTAMP | Conversation creation time |
| updated_at | TIMESTAMP | Last update time |
| ended_at | TIMESTAMP | Conversation end time |

### Messages

Stores all messages exchanged in conversations.

| Column | Type | Description |
|---------|------|-------------|
| id | UUID | Primary key |
| conversation_id | UUID | Foreign key to conversations.id |
| sender | VARCHAR(50) | Message sender (user or avatar) |
| content | TEXT | Message content |
| audio_url | VARCHAR(500) | URL to audio file |
| video_url | VARCHAR(500) | URL to video file |
| timestamp | TIMESTAMP | Message timestamp |

### Avatar Generations

Tracks avatar video generation requests and results.

| Column | Type | Description |
|---------|------|-------------|
| id | UUID | Primary key |
| conversation_id | UUID | Foreign key to conversations.id |
| text | TEXT | Text used for avatar generation |
| audio_url | VARCHAR(500) | URL to generated audio |
| video_url | VARCHAR(500) | URL to generated video |
| status | VARCHAR(50) | Generation status (processing, completed, failed) |
| created_at | TIMESTAMP | Request creation time |
| updated_at | TIMESTAMP | Last update time |

### Token Usage

Tracks token consumption across all AI services.

| Column | Type | Description |
|---------|------|-------------|
| id | UUID | Primary key |
| agent | VARCHAR(100) | Service name (LLM, ElevenLabs, Tavus) |
| tokens_used | INTEGER | Number of tokens used |
| timestamp | TIMESTAMP | Usage timestamp |

### Errors

Tracks system errors for monitoring and debugging.

| Column | Type | Description |
|---------|------|-------------|
| id | UUID | Primary key |
| agent | VARCHAR(100) | Service where error occurred |
| error_type | VARCHAR(100) | Type of error |
| error_message | TEXT | Detailed error message |
| timestamp | TIMESTAMP | Error occurrence time |

### System Metrics

Stores performance metrics for system monitoring.

| Column | Type | Description |
|---------|------|-------------|
| id | UUID | Primary key |
| metric_name | VARCHAR(100) | Metric name |
| metric_value | FLOAT | Metric value |
| timestamp | TIMESTAMP | Metric timestamp |

### Knowledge Base

Stores content for contextual responses.

| Column | Type | Description |
|---------|------|-------------|
| id | UUID | Primary key |
| title | VARCHAR(255) | Knowledge entry title |
| content | TEXT | Knowledge content |
| category | VARCHAR(100) | Content category |
| created_at | TIMESTAMP | Creation time |
| updated_at | TIMESTAMP | Last update time |

### Feedback

Stores user feedback for quality improvement.

| Column | Type | Description |
|---------|------|-------------|
| id | UUID | Primary key |
| conversation_id | UUID | Foreign key to conversations.id |
| user_id | UUID | Foreign key to users.id |
| rating | INTEGER | User rating (1-5) |
| comment | TEXT | User comment |
| created_at | TIMESTAMP | Feedback time |

## Row Level Security (RLS)

The database implements Row Level Security (RLS) policies to ensure users can only access their own data. The following policies are defined:

1. **Users Policy**: Users can only view and modify their own data
2. **Authenticated Role**: Authenticated users can view all messages and system data
3. **Service Policies**: Specific policies for each service

## Indexes

The following indexes are created for optimal performance:

- `idx_conversations_user_id` on conversations(user_id)
- `idx_conversations_status` on conversations(status)
- `idx_messages_conversation_id` on messages(conversation_id)
- `idx_messages_timestamp` on messages(timestamp)
- `idx_token_usage_timestamp` on token_usage(timestamp)
- `idx_errors_timestamp` on errors(timestamp)
- `idx_system_metrics_timestamp` on system_metrics(timestamp)

## Setup Instructions

1. Create a new Supabase project
2. Run the SQL script in the Supabase SQL editor
3. Set up authentication in your Supabase project
4. Enable Row Level Security in your Supabase project settings

## Sample Data

Sample knowledge base entries are included in the schema file to help with initial setup.

