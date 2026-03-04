<script setup lang="ts">
import { ref, nextTick, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'

const API = 'http://localhost:8000'

type Step = 'login' | 'register' | 'confirm'

const step = ref<Step>('login')
const router = useRouter()
const route = useRoute()

const loginForm = ref({
  email: '',
  password: ''
})

const registerForm = ref({
  name: '',
  email: '',
  password: ''
})

// 🔹 4 отдельных поля для кода
const codeDigits = ref(['', '', '', ''])
const codeInputs = ref<HTMLInputElement[]>([])

const message = ref('')
const loading = ref(false)

/* ---------------- OAUTH CALLBACK HANDLER ---------------- */
onMounted(() => {
  // Проверяем, есть ли токен в URL после OAuth редиректа
  const token = route.query.token as string
  
  if (token) {
    localStorage.setItem('token', token)
    message.value = 'Login successful'
    
    // Редирект на /home через секунду
    setTimeout(() => {
      router.push('/home')
    }, 1000)
  }
})

/* ---------------- REGISTER ---------------- */
const register = async () => {
  loading.value = true
  message.value = ''

  try {
    const res = await fetch(`${API}/auth/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(registerForm.value)
    })

    const data = await res.json()
    loading.value = false

    if (!res.ok) {
      message.value = data.detail || 'Register error'
      return
    }

    message.value = data.message
    step.value = 'confirm'
  } catch (err) {
    loading.value = false
    message.value = 'Network error'
  }
}

/* ---------------- CODE INPUT LOGIC ---------------- */
const handleCodeInput = (index: number, event: Event) => {
  const input = event.target as HTMLInputElement
  const value = input.value

  // Разрешаем только цифры
  if (value && !/^\d$/.test(value)) {
    input.value = ''
    return
  }

  codeDigits.value[index] = value

  // Автоматический переход к следующему полю
  if (value && index < 3) {
    nextTick(() => {
      codeInputs.value[index + 1]?.focus()
    })
  }
}

const handleCodeKeydown = (index: number, event: KeyboardEvent) => {
  // Backspace - переход к предыдущему полю
  if (event.key === 'Backspace' && !codeDigits.value[index] && index > 0) {
    nextTick(() => {
      codeInputs.value[index - 1]?.focus()
    })
  }

  // Arrow keys navigation
  if (event.key === 'ArrowLeft' && index > 0) {
    event.preventDefault()
    codeInputs.value[index - 1]?.focus()
  }
  if (event.key === 'ArrowRight' && index < 3) {
    event.preventDefault()
    codeInputs.value[index + 1]?.focus()
  }
}

const handleCodePaste = (event: ClipboardEvent) => {
  event.preventDefault()
  const pastedData = event.clipboardData?.getData('text') || ''
  const digits = pastedData.replace(/\D/g, '').slice(0, 4).split('')

  digits.forEach((digit, index) => {
    if (index < 4) {
      codeDigits.value[index] = digit
    }
  })

  // Фокус на последнее заполненное поле
  const lastFilledIndex = Math.min(digits.length - 1, 3)
  nextTick(() => {
    codeInputs.value[lastFilledIndex]?.focus()
  })
}

/* ---------------- CONFIRM CODE ---------------- */
const confirmCode = async () => {
  const code = codeDigits.value.join('')
  
  if (code.length !== 4) {
    message.value = 'Please enter all 4 digits'
    return
  }

  loading.value = true
  message.value = ''

  try {
    const res = await fetch(`${API}/auth/confirm-code`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: registerForm.value.email,
        password: registerForm.value.password,
        code: code
      })
    })

    const data = await res.json()
    loading.value = false

    if (!res.ok) {
      message.value = data.detail || 'Confirmation error'
      return
    }

    message.value = data.message
    codeDigits.value = ['', '', '', '']
    step.value = 'login'
  } catch (err) {
    loading.value = false
    message.value = 'Network error'
  }
}

/* ---------------- LOGIN ---------------- */
const login = async () => {
  loading.value = true
  message.value = ''

  const form = new URLSearchParams()
  form.append('username', loginForm.value.email)
  form.append('password', loginForm.value.password)

  try {
    const res = await fetch(`${API}/auth/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: form
    })

    const data = await res.json()
    loading.value = false

    if (!res.ok) {
      message.value = data.detail || 'Login error'
      return
    }

    localStorage.setItem('token', data.access_token)
    message.value = 'Login successful'

    router.push('/home')
  } catch (err) {
    loading.value = false
    message.value = 'Network error'
  }
}

/* ---------------- GOOGLE ---------------- */
const googleAuth = () => {
  window.location.href = `${API}/auth/google/login`
}
</script>

<template>
  <div class="main_auth">
    <div class="auth_card">

      <h2 v-if="step === 'login'">TipoDiscord</h2>
      <h2 v-if="step === 'register'">Create account</h2>
      <h2 v-if="step === 'confirm'">Confirm email</h2>

      <p class="subtitle" v-if="step === 'confirm'">
        Enter the 4-digit code sent to {{ registerForm.email }}
      </p>

      <p class="msg" v-if="message" :class="{ error: message.includes('error'), success: message.includes('successful') }">
        {{ message }}
      </p>

      <!-- LOGIN -->
      <form v-if="step === 'login'" @submit.prevent="login">
        <input v-model="loginForm.email" type="email" placeholder="Email" required />
        <input v-model="loginForm.password" type="password" placeholder="Password" required />
        <button class="primary" :disabled="loading">
          {{ loading ? 'Loading...' : 'Login' }}
        </button>
      </form>

      <!-- REGISTER -->
      <form v-if="step === 'register'" @submit.prevent="register">
        <input v-model="registerForm.name" placeholder="Name" required />
        <input v-model="registerForm.email" type="email" placeholder="Email" required />
        <input v-model="registerForm.password" type="password" placeholder="Password" required />
        <button class="primary" :disabled="loading">
          {{ loading ? 'Loading...' : 'Register' }}
        </button>
      </form>

      <!-- CONFIRM CODE - 4 отдельных поля -->
      <form v-if="step === 'confirm'" @submit.prevent="confirmCode">
        <div class="code-inputs">
          <input
            v-for="(digit, index) in codeDigits"
            :key="index"
            :ref="el => codeInputs[index] = el as HTMLInputElement"
            v-model="codeDigits[index]"
            type="text"
            inputmode="numeric"
            maxlength="1"
            class="code-input"
            @input="handleCodeInput(index, $event)"
            @keydown="handleCodeKeydown(index, $event)"
            @paste="index === 0 ? handleCodePaste($event) : null"
            :autofocus="index === 0"
          />
        </div>
        <button class="primary" :disabled="loading">
          {{ loading ? 'Verifying...' : 'Confirm' }}
        </button>
        <button type="button" class="resend" @click="register">
          Resend code
        </button>
      </form>

      <div class="divider" v-if="step !== 'confirm'"><span>OR</span></div>

      <button v-if="step !== 'confirm'" class="google" @click="googleAuth">
        <span class="google-icon"></span>
        Continue with Google
      </button>

      <p class="switch">
        <span v-if="step !== 'login'" @click="step = 'login'">Login</span>
        <span v-if="step !== 'register' && step !== 'confirm'" @click="step = 'register'">Register</span>
      </p>
    </div>
  </div>
</template>

<style scoped>
.main_auth {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  padding: 20px;
}

.auth_card {
  width: 100%;
  max-width: 440px;
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(10px);
  padding: 48px 40px;
  border-radius: 20px;
  box-shadow: 0 30px 80px rgba(0, 0, 0, 0.3);
  color: #1a1a1a;
  display: flex;
  flex-direction: column;
}

h2 {
  margin-bottom: 8px;
  font-size: 28px;
  font-weight: 700;
  text-align: center;
}

.subtitle {
  color: #6b7280;
  font-size: 14px;
  margin-bottom: 32px;
  text-align: center;
  line-height: 1.5;
}

.msg {
  padding: 12px 16px;
  border-radius: 10px;
  margin-bottom: 20px;
  font-size: 14px;
  text-align: center;
  background: #f3f4f6;
  color: #374151;
  animation: slideDown 0.3s ease;
}

@keyframes slideDown {
  from {
    opacity: 0;
    transform: translateY(-10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.msg.error {
  background: #fee2e2;
  color: #dc2626;
}

.msg.success {
  background: #d1fae5;
  color: #059669;
}

form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

input {
  background: #f9fafb;
  border: 2px solid #e5e7eb;
  padding: 14px 16px;
  border-radius: 12px;
  font-size: 15px;
  transition: all 0.2s ease;
}

input:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.15);
}

/* 🔹 CODE INPUTS STYLING */
.code-inputs {
  display: flex;
  gap: 12px;
  justify-content: center;
  margin: 8px 0 24px;
}

.code-input {
  width: 64px;
  height: 72px;
  text-align: center;
  font-size: 32px;
  font-weight: 700;
  border: 2px solid #e5e7eb;
  border-radius: 16px;
  background: #ffffff;
  transition: all 0.2s ease;
  caret-color: #667eea;
}

.code-input:focus {
  border-color: #667eea;
  background: #f9fafb;
  box-shadow: 0 0 0 4px rgba(102, 126, 234, 0.1);
  transform: translateY(-2px);
}

.code-input:not(:placeholder-shown) {
  border-color: #667eea;
  background: linear-gradient(135deg, rgba(102, 126, 234, 0.05), rgba(118, 75, 162, 0.05));
}

.primary {
  margin-top: 8px;
  background: linear-gradient(135deg, #667eea, #764ba2);
  border: none;
  padding: 14px;
  border-radius: 12px;
  color: #fff;
  font-weight: 600;
  font-size: 15px;
  cursor: pointer;
  transition: all 0.2s ease;
}

.primary:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
}

.primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.resend {
  background: transparent;
  border: none;
  color: #667eea;
  font-weight: 600;
  font-size: 14px;
  cursor: pointer;
  padding: 8px;
  transition: all 0.2s ease;
}

.resend:hover {
  color: #764ba2;
  text-decoration: underline;
}

.divider {
  margin: 28px 0;
  text-align: center;
  position: relative;
}

.divider span {
  background: rgba(255, 255, 255, 0.95);
  padding: 0 14px;
  font-size: 13px;
  color: #9ca3af;
  font-weight: 500;
}

.divider::before {
  content: '';
  height: 1px;
  background: #e5e7eb;
  position: absolute;
  left: 0;
  right: 0;
  top: 50%;
  z-index: -1;
}

.google {
  height: 48px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  background: #fff;
  border: 2px solid #e5e7eb;
  border-radius: 12px;
  font-weight: 600;
  font-size: 15px;
  cursor: pointer;
  transition: all 0.2s ease;
}

.google:hover {
  background: #f9fafb;
  border-color: #d1d5db;
  transform: translateY(-1px);
}

.google-icon {
  width: 20px;
  height: 20px;
  background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 48 48'><path fill='%23EA4335' d='M24 9.5c3.5 0 6.7 1.3 9.2 3.6l6.9-6.9C35.9 2.3 30.3 0 24 0 14.6 0 6.5 5.4 2.6 13.2l8.1 6.3C12.6 13.4 17.9 9.5 24 9.5z'/><path fill='%234285F4' d='M46.1 24.5c0-1.6-.1-2.8-.4-4.1H24v7.8h12.7c-.6 3-2.4 5.6-5.1 7.3l7.8 6c4.5-4.2 7.1-10.3 7.1-17z'/><path fill='%23FBBC05' d='M10.7 28.6c-1-3-1-6.2 0-9.2l-8.1-6.3c-3.5 7-3.5 15.3 0 22.3l8.1-6.8z'/><path fill='%2334A853' d='M24 48c6.3 0 11.6-2.1 15.5-5.7l-7.8-6c-2.2 1.5-5 2.4-7.7 2.4-6.1 0-11.4-3.9-13.3-9.3l-8.1 6.8C6.5 42.6 14.6 48 24 48z'/></svg>");
  background-size: cover;
}

.switch {
  margin-top: 24px;
  font-size: 14px;
  text-align: center;
  color: #6b7280;
  display: flex;
  gap: 8px;
  justify-content: center;
}

.switch span {
  color: #667eea;
  cursor: pointer;
  font-weight: 600;
  transition: all 0.2s ease;
}

.switch span:hover {
  color: #764ba2;
  text-decoration: underline;
}

/* Адаптивность */
@media (max-width: 480px) {
  .auth_card {
    padding: 32px 24px;
  }

  .code-inputs {
    gap: 8px;
  }

  .code-input {
    width: 56px;
    height: 64px;
    font-size: 28px;
  }

  h2 {
    font-size: 24px;
  }
}
</style>