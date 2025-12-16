// frontend/src/hooks/useAuth.ts
export { useAuth } from '@/contexts/AuthContext';

// frontend/src/hooks/useChat.ts
import { useState, useEffect } from 'react';
import { api } from '@/services/api';
import { STORAGE_KEYS } from '@/utils/constants';
import type { Message, ChatResponse } from '@/types';

export const useChat = () => {
  const [messages, setMessages] = useState<Message[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [sessionId, setSessionId] = useState<string | null>(null);
  const [currentAudio, setCurrentAudio] = useState<HTMLAudioElement | null>(null);

  useEffect(() => {
    // Load session ID from storage
    const storedSessionId = localStorage.getItem(STORAGE_KEYS.SESSION_ID);
    if (storedSessionId) {
      setSessionId(storedSessionId);
      loadConversationHistory();
    }
  }, []);

  const loadConversationHistory = async () => {
    try {
      const history = await api.getConversationHistory();
      if (history.messages) {
        setMessages(history.messages);
        setSessionId(history.session_id);
        localStorage.setItem(STORAGE_KEYS.SESSION_ID, history.session_id);
      }
    } catch (error) {
      console.error('Error loading conversation history:', error);
    }
  };

  const sendMessage = async (message: string): Promise<ChatResponse> => {
    setIsLoading(true);

    // Add user message immediately
    const userMessage: Message = {
      role: 'user',
      content: message,
      timestamp: new Date().toISOString(),
    };
    setMessages((prev) => [...prev, userMessage]);

    try {
      const response = await api.sendMessage({
        message,
        session_id: sessionId || undefined,
      });

      // Update session ID if new
      if (response.session_id && response.session_id !== sessionId) {
        setSessionId(response.session_id);
        localStorage.setItem(STORAGE_KEYS.SESSION_ID, response.session_id);
      }

      // Add assistant message
      const assistantMessage: Message = {
        role: 'assistant',
        content: response.response,
        timestamp: new Date().toISOString(),
        emotion: response.emotion,
        intent: response.intent,
        is_crisis: response.is_crisis,
      };
      setMessages((prev) => [...prev, assistantMessage]);

      // Play audio if available
      if (response.audio_url) {
        playAudio(response.audio_url);
      }

      return response;
    } catch (error: any) {
      console.error('Error sending message:', error);
      throw error;
    } finally {
      setIsLoading(false);
    }
  };

  const playAudio = (audioUrl: string) => {
    // Stop current audio if playing
    if (currentAudio) {
      currentAudio.pause();
      currentAudio.currentTime = 0;
    }

    const audio = new Audio(audioUrl);
    audio.play().catch((error) => {
      console.error('Error playing audio:', error);
    });

    setCurrentAudio(audio);

    audio.onended = () => {
      setCurrentAudio(null);
    };
  };

  const stopAudio = () => {
    if (currentAudio) {
      currentAudio.pause();
      currentAudio.currentTime = 0;
      setCurrentAudio(null);
    }
  };

  const clearHistory = async () => {
    try {
      await api.clearConversationHistory();
      setMessages([]);
      setSessionId(null);
      localStorage.removeItem(STORAGE_KEYS.SESSION_ID);
    } catch (error) {
      console.error('Error clearing history:', error);
    }
  };

  return {
    messages,
    isLoading,
    sendMessage,
    clearHistory,
    stopAudio,
    isAudioPlaying: !!currentAudio,
  };
};