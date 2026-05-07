export interface AIConversation {
  id: number;
  conversation_id: string;
  conversation_type: string;
  title: string;
  is_active: boolean;
  total_messages: number;
  total_tokens: number;
  actual_cost: number;
  created_at: string;
  last_activity: string;
}

export interface AIMessage {
  id: number;
  conversation: number;
  message_type: 'user' | 'assistant' | 'system' | 'error';
  content: string;
  formatted_content: string;
  model_used: string;
  prompt_tokens: number;
  completion_tokens: number;
  total_tokens: number;
  confidence_score: number;
  response_time_ms: number;
  citations: unknown[];
  suggested_actions: unknown[];
  created_at: string;
}

export interface AIConversationDetail extends AIConversation {
  messages: AIMessage[];
}
