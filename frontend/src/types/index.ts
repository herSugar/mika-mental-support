export interface User {
  id: string;
  email: string;
  name: string;
  auth_provider: string;
  created_at: string;
}

export interface Token {
  access_token: string;
  token_type: string;
  user: User;
}

export interface LoginCredentials {
  email: string;
  password: string;
}

export interface RegisterData {
  email: string;
  name: string;
  password: string;
  auth_provider?: string;
}

export interface Message {
  role: 'user' | 'assistant';
  content: string;
  timestamp: string;
  emotion?: string;
  intent?: string;
  is_crisis?: boolean;
}

export interface ChatRequest {
  message: string;
  session_id?: string;
}

export interface ChatResponse {
  response: string;
  audio_url?: string;
  emotion?: string;
  intent?: string;
  is_crisis: boolean;
  session_id: string;
}

export interface ConversationHistory {
  session_id: string;
  messages: Message[];
  created_at: string;
  updated_at: string;
}