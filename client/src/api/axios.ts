import axios, { type AxiosInstance } from 'axios'

const api: AxiosInstance = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000',
})

const savedToken =
  typeof window !== 'undefined' ? window.localStorage.getItem('token') : null

if (savedToken) {
  api.defaults.headers.common.Authorization = `Bearer ${savedToken}`
}

export default api
