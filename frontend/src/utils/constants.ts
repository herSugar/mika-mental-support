export const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export const ROUTES = {
  HOME: '/',
  LOGIN: '/login',
  REGISTER: '/register',
  CHAT: '/chat',
} as const;

export const STORAGE_KEYS = {
  TOKEN: 'mika_token',
  USER: 'mika_user',
  SESSION_ID: 'mika_session_id',
} as const;

export const MAX_RECORDING_DURATION = 120;
export const SILENCE_THRESHOLD = 8;

export const CRISIS_HOTLINES = [
  {
    name: 'Layanan Kesehatan Mental 24 Jam',
    number: '119 ext 8',
  },
  {
    name: 'Jakarta Crisis Center',
    number: '021-500-454',
  },
  {
    name: 'LSM Jangan Bunuh Diri',
    number: '0811-1114-336',
  },
] as const;