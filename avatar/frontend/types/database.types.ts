/**
 * Database Type Definitions
 * Auto-generated from Supabase schema
 */

export interface Conversation {
  id: number;
  conversation_id: string;
  room_name: string;
  participant_identity: string;
  started_at: string;
  ended_at: string | null;
  duration_seconds: number | null;
  status: 'active' | 'completed' | 'abandoned';
  user_name: string | null;
  user_phone: string | null;
  user_email: string | null;
  summary: string | null;
  message_count: number;
  language: string;
  metadata: Record<string, any>;
  created_at: string;
  updated_at: string;
}

export interface Message {
  message_id: string;
  conversation_id: string;
  role: 'user' | 'assistant';
  content: string;
  user_phone: string | null;
  room_name: string | null;
  timestamp: string;
  metadata: Record<string, any>;
}

export interface User {
  id: number;
  name: string;
  phone: string;
  email: string | null;
  created_at: string;
  updated_at: string;
  last_interaction: string;
}

export interface FAQ {
  question: string;
  answer: string;
  category: string;
  is_active: boolean;
}

export interface Product {
  name: string;
  description: string;
  features: string[];
  is_active: boolean;
  display_order: number;
}

export interface TrainingProgram {
  name: string;
  duration_hours: number;
  objectives: string;
  outputs: string;
  is_active: boolean;
  display_order: number;
}

// Database tables type
export interface Database {
  public: {
    Tables: {
      conversations: {
        Row: Conversation;
        Insert: Omit<Conversation, 'id' | 'created_at' | 'updated_at'>;
        Update: Partial<Omit<Conversation, 'id' | 'created_at'>>;
      };
      messages: {
        Row: Message;
        Insert: Omit<Message, 'timestamp'>;
        Update: Partial<Omit<Message, 'message_id' | 'timestamp'>>;
      };
      users: {
        Row: User;
        Insert: Omit<User, 'id' | 'created_at' | 'updated_at' | 'last_interaction'>;
        Update: Partial<Omit<User, 'id' | 'created_at'>>;
      };
      faqs: {
        Row: FAQ;
        Insert: FAQ;
        Update: Partial<FAQ>;
      };
      products: {
        Row: Product;
        Insert: Product;
        Update: Partial<Product>;
      };
      training_programs: {
        Row: TrainingProgram;
        Insert: TrainingProgram;
        Update: Partial<TrainingProgram>;
      };
    };
  };
}

// Helper types for API responses
export interface ConversationWithMessages extends Conversation {
  messages: Message[];
}

export interface PaginatedResponse<T> {
  data: T[];
  count: number;
  page: number;
  pageSize: number;
  totalPages: number;
}
