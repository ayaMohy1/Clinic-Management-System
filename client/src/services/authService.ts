import api from '@/api/axios.ts'

import type {
  AuthResponse,
  LoginPayload,
  RegisterPayload,
  RegisterResponse,
} from '@/types/auth.ts'

export const loginUser = async (payload: LoginPayload): Promise<AuthResponse> => {
  const response = await api.post<AuthResponse>('/auth/login', payload)
  console.log("res",response)
  return response.data
}

export const registerUser = async (payload: RegisterPayload): Promise<RegisterResponse> => {
   return await api.post('/auth/register', payload)
}


export const getCurrentUser = async ()=>{
   const res=await api.get('/auth/me')
  return res.data
}