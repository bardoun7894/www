-- Add VideoAvatar tables to existing database
-- This script adds the missing tables needed for VideoAvatar system

-- Users table
CREATE TABLE IF NOT EXISTS public.users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    preferences JSONB DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Messages table
CREATE TABLE IF NOT EXISTS public.messages (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    conversation_id UUID NOT NULL REFERENCES public.conversations(id) ON DELETE CASCADE,
    sender VARCHAR(50) NOT NULL, -- 'user' or 'avatar'
    content TEXT NOT NULL,
    audio_url VARCHAR(500),
    video_url VARCHAR(500),
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Avatar generations table
CREATE TABLE IF NOT EXISTS public.avatar_generations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    conversation_id UUID NOT NULL REFERENCES public.conversations(id) ON DELETE CASCADE,
    text TEXT NOT NULL,
    audio_url VARCHAR(500),
    video_url VARCHAR(500),
    status VARCHAR(50) NOT NULL DEFAULT 'processing', -- 'processing', 'completed', 'failed'
    error_message TEXT,
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Token usage table
CREATE TABLE IF NOT EXISTS public.token_usage (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    agent VARCHAR(100) NOT NULL, -- 'LLM', 'ElevenLabs', 'Tavus'
    tokens_used INTEGER NOT NULL,
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Errors table
CREATE TABLE IF NOT EXISTS public.errors (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    agent VARCHAR(100) NOT NULL, -- 'LLM', 'ElevenLabs', 'Tavus', 'Supabase', 'Orchestrator'
    error_type VARCHAR(100) NOT NULL,
    error_message TEXT NOT NULL,
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- System metrics table
CREATE TABLE IF NOT EXISTS public.system_metrics (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    metric_name VARCHAR(100) NOT NULL, -- e.g., 'llm_response_time', 'elevenlabs_response_time'
    metric_value FLOAT NOT NULL,
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Knowledge base table
CREATE TABLE IF NOT EXISTS public.knowledge_base (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    category VARCHAR(100),
    tags TEXT[],
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Feedback table
CREATE TABLE IF NOT EXISTS public.feedback (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    conversation_id UUID NOT NULL REFERENCES public.conversations(id) ON DELETE CASCADE,
    rating INTEGER NOT NULL CHECK (rating >= 1 AND rating <= 5),
    comment TEXT,
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create indexes for better performance
CREATE INDEX IF NOT EXISTS idx_messages_conversation_id ON public.messages(conversation_id);
CREATE INDEX IF NOT EXISTS idx_messages_timestamp ON public.messages(timestamp);
CREATE INDEX IF NOT EXISTS idx_token_usage_timestamp ON public.token_usage(timestamp);
CREATE INDEX IF NOT EXISTS idx_errors_timestamp ON public.errors(timestamp);
CREATE INDEX IF NOT EXISTS idx_system_metrics_timestamp ON public.system_metrics(timestamp);

-- Create RLS (Row Level Security) policies for new tables
ALTER TABLE public.users ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.messages ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.avatar_generations ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.token_usage ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.errors ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.system_metrics ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.knowledge_base ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.feedback ENABLE ROW LEVEL SECURITY;

-- Users can only see their own data
CREATE POLICY IF NOT EXISTS "Users can view own data" ON public.users FOR SELECT USING (auth.uid() = id);
CREATE POLICY IF NOT EXISTS "Users can update own data" ON public.users FOR UPDATE USING (auth.uid() = id);

-- Users can only see messages from their own conversations
CREATE POLICY IF NOT EXISTS "Users can view own messages" ON public.messages FOR SELECT USING (
    EXISTS (
        SELECT 1 FROM public.conversations 
        WHERE public.conversations.id = public.messages.conversation_id 
        AND public.conversations.user_id = auth.uid()
    )
);

-- Users can only provide feedback for their own conversations
CREATE POLICY IF NOT EXISTS "Users can create own feedback" ON public.feedback FOR INSERT WITH CHECK (
    EXISTS (
        SELECT 1 FROM public.conversations 
        WHERE public.conversations.id = public.feedback.conversation_id 
        AND public.conversations.user_id = auth.uid()
    )
);

-- Insert sample knowledge base data for VideoAvatar
INSERT INTO public.knowledge_base (title, content, category, tags) 
SELECT 
    title, 
    content, 
    category, 
    tags
FROM (
    VALUES 
    ('مرحباً', 'مرحباً! أنا مساعد افتراضي عربي. كيف يمكنني مساعدتك اليوم؟', 'greetings', ARRAY['greeting', 'welcome']),
    ('الخدمات', 'أقدم خدمات متعددة تشمل الإجابة على الأسئلة وتقديم المعلومات والمساعدة في المهام المختلفة.', 'services', ARRAY['services', 'help']),
    ('الوداع', 'شكراً لك على التحدث معي. أتمنى لك يوماً سعيداً!', 'farewell', ARRAY['goodbye', 'farewell'])
) AS t
WHERE NOT EXISTS (
    SELECT 1 FROM public.knowledge_base 
    WHERE title = t.title
);

-- Create a function to update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Create triggers to automatically update updated_at
CREATE TRIGGER update_users_updated_at BEFORE UPDATE ON public.users
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_knowledge_base_updated_at BEFORE UPDATE ON public.knowledge_base
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();


