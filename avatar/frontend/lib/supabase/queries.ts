/**
 * Supabase Database Query Helpers
 */

import { createClient } from './client';
import { Conversation, Message, ConversationWithMessages, PaginatedResponse } from '@/types/database.types';

/**
 * Fetch paginated conversations
 */
export async function getConversations(
  page: number = 1,
  pageSize: number = 20
): Promise<PaginatedResponse<Conversation>> {
  const supabase = createClient();
  const start = (page - 1) * pageSize;
  const end = start + pageSize - 1;

  const { data, error, count } = await supabase
    .from('conversations')
    .select('*', { count: 'exact' })
    .order('started_at', { ascending: false })
    .range(start, end);

  if (error) {
    throw new Error(`Failed to fetch conversations: ${error.message}`);
  }

  return {
    data: data || [],
    count: count || 0,
    page,
    pageSize,
    totalPages: Math.ceil((count || 0) / pageSize),
  };
}

/**
 * Fetch a single conversation with all messages
 */
export async function getConversationWithMessages(
  conversationId: string
): Promise<ConversationWithMessages | null> {
  const supabase = createClient();

  const { data: conversation, error: conversationError } = await supabase
    .from('conversations')
    .select('*')
    .eq('conversation_id', conversationId)
    .single();

  if (conversationError || !conversation) {
    throw new Error(`Failed to fetch conversation: ${conversationError?.message}`);
  }

  const { data: messages, error: messagesError } = await supabase
    .from('messages')
    .select('*')
    .eq('conversation_id', conversationId)
    .order('timestamp', { ascending: true });

  if (messagesError) {
    throw new Error(`Failed to fetch messages: ${messagesError.message}`);
  }

  return {
    ...conversation,
    messages: messages || [],
  };
}

/**
 * Fetch messages for a specific conversation
 */
export async function getMessages(conversationId: string, limit: number = 50): Promise<Message[]> {
  const supabase = createClient();

  const { data, error } = await supabase
    .from('messages')
    .select('*')
    .eq('conversation_id', conversationId)
    .order('timestamp', { ascending: true })
    .limit(limit);

  if (error) {
    throw new Error(`Failed to fetch messages: ${error.message}`);
  }

  return data || [];
}

/**
 * Subscribe to new messages in real-time
 */
export function subscribeToMessages(
  conversationId: string,
  onMessage: (message: Message) => void
) {
  const supabase = createClient();

  const subscription = supabase
    .channel(`messages:${conversationId}`)
    .on(
      'postgres_changes',
      {
        event: 'INSERT',
        schema: 'public',
        table: 'messages',
        filter: `conversation_id=eq.${conversationId}`,
      },
      (payload) => {
        onMessage(payload.new as Message);
      }
    )
    .subscribe();

  return subscription;
}

/**
 * Subscribe to conversation updates in real-time
 */
export function subscribeToConversation(
  conversationId: string,
  onUpdate: (conversation: Conversation) => void
) {
  const supabase = createClient();

  const subscription = supabase
    .channel(`conversation:${conversationId}`)
    .on(
      'postgres_changes',
      {
        event: 'UPDATE',
        schema: 'public',
        table: 'conversations',
        filter: `conversation_id=eq.${conversationId}`,
      },
      (payload) => {
        onUpdate(payload.new as Conversation);
      }
    )
    .subscribe();

  return subscription;
}
