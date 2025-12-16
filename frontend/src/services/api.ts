import axios, { AxiosInstance } from 'axios';
import { API_URL, STORAGE_KEYS } from '@/utils/constants';
import type {
  Token,
  LoginCredentials,
  RegisterData,
  ChatRequest,
  ChatResponse,
  ConversationHistory,
} from '@/types';

class ApiService {
  private api: AxiosInstance;

  constructor() {
    this.api = axios.create({
      baseURL: API_URL,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Add token to requests
    this.api.interceptors.request.use((config) => {
      const token = localStorage.getItem(STORAGE_KEYS.TOKEN);
      if (token) {
        config.headers.Authorization = `Bearer ${token}`;
      }
      return config;
    });

    // Handle token expiration
    this.api.interceptors.response.use(
      (response) => response,
      (error) => {
        if (error.response?.status === 401) {
          localStorage.removeItem(STORAGE_KEYS.TOKEN);
          localStorage.removeItem(STORAGE_KEYS.USER);
          window.location.href = '/login';
        }
        return Promise.reject(error);
      }
    );
  }

  // Auth endpoints
  async register(data: RegisterData): Promise<Token> {
    const response = await this.api.post<Token>('/auth/register', data);
    return response.data;
  }

  async login(credentials: LoginCredentials): Promise<Token> {
    const response = await this.api.post<Token>('/auth/login', credentials);
    return response.data;
  }

  async logout(): Promise<void> {
    await this.api.post('/auth/logout');
  }

  async getCurrentUser(): Promise<any> {
    const response = await this.api.get('/auth/me');
    return response.data;
  }

  // Chat endpoints
  async sendMessage(request: ChatRequest): Promise<ChatResponse> {
    const response = await this.api.post<ChatResponse>('/chat/message', request);
    return response.data;
  }

  async getConversationHistory(): Promise<ConversationHistory> {
    const response = await this.api.get<ConversationHistory>('/chat/history');
    return response.data;
  }

  async clearConversationHistory(): Promise<void> {
    await this.api.delete('/chat/history');
  }

  // Voice endpoints
  async textToSpeech(text: string): Promise<{ audio: string; format: string }> {
    const response = await this.api.post('/voice/text-to-speech', null, {
      params: { text },
    });
    return response.data;
  }
}

export const api = new ApiService();