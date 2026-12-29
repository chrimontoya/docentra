export interface UserResponse {
  id: string;
  createdAt: string;
  lastLoginAt: string | null;
  displayName: string;
  email: string;
  status: boolean;
}

export interface LoginResponse {
  accessToken: string;
  tokenType: 'Bearer';
  user: UserResponse;
  expiresAt: string;
}
