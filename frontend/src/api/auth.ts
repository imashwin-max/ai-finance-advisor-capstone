import { apiClient, setToken } from "./client";

interface TokenResponse {
  access_token: string;
  token_type: string;
}

export async function login(email: string, password: string): Promise<void> {
  const data = await apiClient.post<TokenResponse>("/auth/login", { email, password });
  setToken(data.access_token);
}
