import axios from "axios";

export const api = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000",
});

export interface ChatRequest {
  message: string;
  session_id?: string | null;
}

export interface ChatResponse {
  session_id: string;
  response: string;
}

export const sendMessage = async (payload: ChatRequest) => {
  const res = await api.post<ChatResponse>("/agent/chat", payload);
  return res.data;
};

export const resetSession = async (sessionId: string) => {
  return api.post(`/agent/reset?session_id=${sessionId}`);
};

export const checkHealth = async () => {
  return api.get("/agent/health");
};
