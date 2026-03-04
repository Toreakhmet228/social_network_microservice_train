const API_BASE = 'http://localhost:8000'

interface FetchOptions {
  method?: 'GET' | 'POST' | 'PUT' | 'DELETE' | 'PATCH'
  body?: any
  headers?: Record<string, string>
}

export async function fetchAPI(endpoint: string, options: FetchOptions = {}) {
  const token = localStorage.getItem('token')
  
  const defaultHeaders: Record<string, string> = {
    'Content-Type': 'application/json'
  }

  if (token) {
    defaultHeaders['Authorization'] = `Bearer ${token}`
  }

  const fetchOptions: RequestInit = {
    method: options.method || 'GET',
    headers: { ...defaultHeaders, ...options.headers }
  }

  if (options.body && (options.method === 'POST' || options.method === 'PUT' || options.method === 'PATCH')) {
    fetchOptions.body = JSON.stringify(options.body)
  }

  const response = await fetch(`${API_BASE}${endpoint}`, fetchOptions)

  if (!response.ok) {
    if (response.status === 401) {
      localStorage.removeItem('token')
      window.location.href = '/'
    }
    throw new Error(`API Error: ${response.status} ${response.statusText}`)
  }

  if (response.status === 204) {
    return null
  }

  const contentType = response.headers.get('content-type')
  if (contentType && contentType.includes('application/json')) {
    return response.json()
  }

  return response.text()
}

// Auth API
export const authAPI = {
  register: (data: { name: string; email: string; password: string }) =>
    fetchAPI('/auth/register', { method: 'POST', body: data }),
  
  login: (email: string, password: string) => {
    const formData = new URLSearchParams()
    formData.append('username', email)
    formData.append('password', password)
    
    return fetch(`${API_BASE}/auth/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: formData.toString()
    }).then(res => {
      if (!res.ok) throw new Error('Login failed')
      return res.json()
    })
  },
  
  confirmCode: (email: string, code: string, password: string) =>
    fetchAPI('/auth/confirm-code', {
      method: 'POST',
      body: { email, code, password }
    })
}

// Profile API
export const profileAPI = {
  getProfile: () => fetchAPI('/profile/'),
  
  updateProfile: (data: any) =>
    fetchAPI('/profile/update', { method: 'PUT', body: data }),
  
  searchUsers: (query: string) =>
    fetchAPI(`/profile/search?q=${encodeURIComponent(query)}`),
  
  addFriend: (friendId: number) =>
    fetchAPI(`/profile/add-friend/${friendId}`, { method: 'POST' }),
  
  removeFriend: (friendId: number) =>
    fetchAPI(`/profile/remove-friend/${friendId}`, { method: 'DELETE' }),
  
  sendFriendRequest: (userId: number) =>
    fetchAPI(`/profile/friend-request/${userId}`, { method: 'POST' }),
  
  getFriendRequests: () =>
    fetchAPI('/profile/friend-requests'),
  
  respondFriendRequest: (requestId: number, status: 'accept' | 'reject') =>
    fetchAPI(`/profile/friend-request/${requestId}/${status}`, { method: 'POST' })
}

// Messages API
export const messagesAPI = {
  getConversations: () =>
    fetchAPI('/messages/conversations'),
  
  getConversation: (conversationId: number) =>
    fetchAPI(`/messages/conversation/${conversationId}`),
  
  sendMessage: (conversationId: number, content: string) =>
    fetchAPI(`/messages/send/${conversationId}`, {
      method: 'POST',
      body: { content }
    }),
  
  createConversation: (userId: number) =>
    fetchAPI('/messages/conversations', {
      method: 'POST',
      body: { user_id: userId }
    })
}

// Video Call API
export const videoAPI = {
  startCall: (userId: number) =>
    fetchAPI('/messages/start-call', {
      method: 'POST',
      body: { user_id: userId }
    }),
  
  endCall: (callId: number) =>
    fetchAPI(`/messages/end-call/${callId}`, { method: 'POST' })
}

export default {
  authAPI,
  profileAPI,
  messagesAPI,
  videoAPI
}
