<script setup lang="ts">
import { ref, onMounted, nextTick } from 'vue'

interface Message {
  id: number
  content: string
  sender_id: number
  timestamp: string
  is_mine?: boolean
}

interface Conversation {
  id: number
  user_name: string
  user_image?: string
  last_message?: string
  is_online?: boolean
}

const API = 'http://localhost:8000/messages'
const token = localStorage.getItem('token')
const currentUserId = ref(0)

const conversations = ref<Conversation[]>([])
const messages = ref<Message[]>([])
const selectedConversation = ref<Conversation | null>(null)
const messageInput = ref('')
const loading = ref(false)
const messagesContainer = ref<HTMLElement | null>(null)

/* --------- ЗАГРУЗИТЬ РАЗГОВОРЫ --------- */
async function loadConversations() {
  try {
    const res = await fetch(`${API}/conversations`, {
      headers: { Authorization: `Bearer ${token}` }
    })
    if (res.ok) {
      conversations.value = await res.json()
    }
  } catch (err) {
    console.error('Ошибка загрузки разговоров:', err)
  }
}

/* --------- ВЫБРАТЬ РАЗГОВОР --------- */
async function selectConversation(conversation: Conversation) {
  selectedConversation.value = conversation
  await loadMessages(conversation.id)
}

/* --------- ЗАГРУЗИТЬ СООБЩЕНИЯ --------- */
async function loadMessages(conversationId: number) {
  loading.value = true
  try {
    const res = await fetch(`${API}/conversation/${conversationId}`, {
      headers: { Authorization: `Bearer ${token}` }
    })
    if (res.ok) {
      const data = await res.json()
      messages.value = data.messages || []
      currentUserId.value = data.current_user_id
      
      // Отмечаем свои сообщения
      messages.value = messages.value.map(msg => ({
        ...msg,
        is_mine: msg.sender_id === currentUserId.value
      }))

      // Скроллим в конец
      await nextTick()
      if (messagesContainer.value) {
        messagesContainer.value.scrollTop = messagesContainer.value.scrollHeight
      }
    }
  } catch (err) {
    console.error('Ошибка загрузки сообщений:', err)
  } finally {
    loading.value = false
  }
}

/* --------- ОТПРАВИТЬ СООБЩЕНИЕ --------- */
async function sendMessage() {
  if (!messageInput.value.trim() || !selectedConversation.value) return

  const messageText = messageInput.value
  messageInput.value = ''

  try {
    const res = await fetch(`${API}/send/${selectedConversation.value.id}`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${token}`
      },
      body: JSON.stringify({ content: messageText })
    })

    if (res.ok) {
      await loadMessages(selectedConversation.value.id)
    }
  } catch (err) {
    console.error('Ошибка отправки сообщения:', err)
  }
}

/* --------- ФОРМАТИРОВАТЬ ВРЕМЯ --------- */
function formatTime(timestamp: string) {
  const date = new Date(timestamp)
  const hours = String(date.getHours()).padStart(2, '0')
  const minutes = String(date.getMinutes()).padStart(2, '0')
  return `${hours}:${minutes}`
}

/* --------- ОБРАБОТЧИК ENTER --------- */
function handleKeydown(e: KeyboardEvent) {
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault()
    sendMessage()
  }
}

onMounted(() => {
  loadConversations()
})
</script>

<template>
  <div class="messages-container">
    <!-- ЛЕВАЯ ПАНЕЛЬ - РАЗГОВОРЫ -->
    <aside class="conversations-panel">
      <div class="panel-header">
        <h2>💬 Сообщения</h2>
      </div>

      <div class="conversations-list">
        <div v-if="conversations.length === 0" class="empty">
          <p>Нет разговоров</p>
        </div>

        <div
          v-for="conv in conversations"
          :key="conv.id"
          @click="selectConversation(conv)"
          :class="{ active: selectedConversation?.id === conv.id }"
          class="conversation-item"
        >
          <div class="conv-avatar">
            <img v-if="conv.user_image" :src="conv.user_image" :alt="conv.user_name" />
            <div v-else class="avatar-placeholder">
              {{ conv.user_name.charAt(0).toUpperCase() }}
            </div>
            <div v-if="conv.is_online" class="online-indicator"></div>
          </div>

          <div class="conv-info">
            <h3 class="conv-name">{{ conv.user_name }}</h3>
            <p class="conv-preview">{{ conv.last_message || 'Нет сообщений' }}</p>
          </div>
        </div>
      </div>
    </aside>

    <!-- ПРАВАЯ ПАНЕЛЬ - ЧАТА -->
    <main class="chat-panel" v-if="selectedConversation">
      <!-- ЗАГОЛОВОК ЧАТ -->
      <div class="chat-header">
        <div class="header-user">
          <img
            v-if="selectedConversation.user_image"
            :src="selectedConversation.user_image"
            :alt="selectedConversation.user_name"
            class="header-avatar"
          />
          <div v-else class="header-avatar avatar-placeholder">
            {{ selectedConversation.user_name.charAt(0).toUpperCase() }}
          </div>
          <div class="header-info">
            <h2>{{ selectedConversation.user_name }}</h2>
            <p class="status" :class="{ online: selectedConversation.is_online }">
              {{ selectedConversation.is_online ? '🟢 Online' : '⚪ Offline' }}
            </p>
          </div>
        </div>
      </div>

      <!-- СПИСОК СООБЩЕНИЙ -->
      <div class="messages-list" ref="messagesContainer">
        <div v-if="loading" class="loading-center">
          <p>Загрузка сообщений...</p>
        </div>

        <div v-for="msg in messages" :key="msg.id" :class="{ mine: msg.is_mine }" class="message">
          <div class="message-bubble">
            {{ msg.content }}
          </div>
          <div class="message-time">{{ formatTime(msg.timestamp) }}</div>
        </div>
      </div>

      <!-- ПОЛЕ ВВОДА -->
      <div class="input-area">
        <textarea
          v-model="messageInput"
          @keydown="handleKeydown"
          placeholder="Напишите сообщение..."
          class="message-input"
          rows="3"
        ></textarea>
        <button @click="sendMessage" class="send-btn">
          📤 Отправить
        </button>
      </div>
    </main>

    <!-- ПУСТОЕ СОСТОЯНИЕ -->
    <main v-else class="empty-state">
      <div class="empty-content">
        <p>👋 Выберите разговор чтобы начать чат</p>
      </div>
    </main>
  </div>
</template>

<style scoped>
.messages-container {
  display: flex;
  height: 100%;
  background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
  color: #dbdee1;
  gap: 0;
  border-radius: 12px;
  overflow: hidden;
}

/* ЛЕВАЯ ПАНЕЛЬ - РАЗГОВОРЫ */
.conversations-panel {
  width: 300px;
  background: linear-gradient(180deg, #2b2d31 0%, #1a1a2e 100%);
  display: flex;
  flex-direction: column;
  border-right: 1px solid rgba(88, 101, 242, 0.2);
  overflow: hidden;
}

.panel-header {
  padding: 16px 20px;
  border-bottom: 1px solid rgba(88, 101, 242, 0.2);
}

.panel-header h2 {
  margin: 0;
  font-size: 18px;
  font-weight: 700;
  color: #ffffff;
}

.conversations-list {
  flex: 1;
  overflow-y: auto;
  padding: 8px;
}

/* ЭЛЕМЕНТ РАЗГОВОРА */
.conversation-item {
  display: flex;
  align-items: center;
  padding: 12px;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s ease;
  gap: 12px;
  margin-bottom: 4px;
  border: 1px solid transparent;
}

.conversation-item:hover {
  background: rgba(88, 101, 242, 0.15);
  border-color: rgba(88, 101, 242, 0.3);
}

.conversation-item.active {
  background: linear-gradient(135deg, rgba(88, 101, 242, 0.25), rgba(67, 181, 129, 0.1));
  border-color: #5865f2;
}

/* АВАТАР РАЗГОВОРА */
.conv-avatar {
  position: relative;
  width: 45px;
  height: 45px;
  flex-shrink: 0;
}

.conv-avatar img,
.conv-avatar .avatar-placeholder {
  width: 100%;
  height: 100%;
  border-radius: 50%;
  object-fit: cover;
  border: 2px solid #5865f2;
}

.avatar-placeholder {
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #5865f2, #43b581);
  color: white;
  font-weight: bold;
  font-size: 18px;
}

.online-indicator {
  position: absolute;
  bottom: 0;
  right: 0;
  width: 12px;
  height: 12px;
  background: #43b581;
  border: 2px solid #2b2d31;
  border-radius: 50%;
}

/* ИНФОРМАЦИЯ РАЗГОВОРА */
.conv-info {
  flex: 1;
  min-width: 0;
}

.conv-name {
  margin: 0;
  font-size: 14px;
  font-weight: 600;
  color: #ffffff;
}

.conv-preview {
  margin: 4px 0 0 0;
  font-size: 12px;
  color: #949ba4;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

/* ПУСТОЕ СОСТОЯНИЕ В ЛЕВОЙ ПАНЕЛИ */
.empty {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 100%;
  color: #949ba4;
}

/* ПРАВАЯ ПАНЕЛЬ - ЧАТ */
.chat-panel {
  flex: 1;
  display: flex;
  flex-direction: column;
  background: linear-gradient(135deg, #1a1a2e 0%, #0f0f1e 100%);
}

/* ЗАГОЛОВОК ЧАТ */
.chat-header {
  padding: 16px 20px;
  border-bottom: 1px solid rgba(88, 101, 242, 0.2);
  background: rgba(88, 101, 242, 0.05);
  backdrop-filter: blur(10px);
}

.header-user {
  display: flex;
  align-items: center;
  gap: 12px;
}

.header-avatar {
  width: 45px;
  height: 45px;
  border-radius: 50%;
  object-fit: cover;
  border: 2px solid #5865f2;
}

.header-info h2 {
  margin: 0;
  font-size: 16px;
  color: #ffffff;
  font-weight: 600;
}

.header-info .status {
  margin: 4px 0 0 0;
  font-size: 12px;
  color: #949ba4;
}

.status.online {
  color: #43b581;
  font-weight: 500;
}

/* СПИСОК СООБЩЕНИЙ */
.messages-list {
  flex: 1;
  overflow-y: auto;
  padding: 20px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.message {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  animation: slideIn 0.3s ease;
}

.message.mine {
  align-items: flex-end;
}

.message-bubble {
  max-width: 70%;
  padding: 12px 16px;
  border-radius: 16px;
  background: linear-gradient(135deg, rgba(88, 101, 242, 0.2), rgba(67, 181, 129, 0.1));
  border: 1px solid rgba(88, 101, 242, 0.3);
  color: #dbdee1;
  word-wrap: break-word;
  line-height: 1.4;
}

.message.mine .message-bubble {
  background: linear-gradient(135deg, #5865f2, #4752c4);
  border: 1px solid rgba(88, 101, 242, 0.5);
  color: white;
}

.message-time {
  font-size: 12px;
  color: #949ba4;
  margin-top: 4px;
  margin-left: 8px;
}

.message.mine .message-time {
  margin-left: 0;
  margin-right: 8px;
}

/* ПОЛЕ ВВОДА */
.input-area {
  display: flex;
  gap: 12px;
  padding: 20px;
  background: rgba(88, 101, 242, 0.05);
  border-top: 1px solid rgba(88, 101, 242, 0.2);
}

.message-input {
  flex: 1;
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(88, 101, 242, 0.3);
  border-radius: 12px;
  padding: 12px;
  color: #e0e0e0;
  font-family: inherit;
  font-size: 14px;
  resize: none;
  transition: all 0.3s ease;
  outline: none;
}

.message-input:focus {
  border-color: #5865f2;
  background: rgba(255, 255, 255, 0.1);
  box-shadow: 0 0 10px rgba(88, 101, 242, 0.2);
}

.message-input::placeholder {
  color: rgba(224, 224, 224, 0.5);
}

.send-btn {
  padding: 12px 20px;
  border-radius: 8px;
  background: linear-gradient(135deg, #5865f2, #4752c4);
  color: white;
  border: none;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 4px 12px rgba(88, 101, 242, 0.3);
}

.send-btn:hover {
  background: linear-gradient(135deg, #6d77ff, #5860d8);
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(88, 101, 242, 0.5);
}

.send-btn:active {
  transform: scale(0.97);
}

/* ПУСТОЕ СОСТОЯНИЕ */
.empty-state {
  display: flex;
  align-items: center;
  justify-content: center;
  color: #949ba4;
}

.empty-content {
  text-align: center;
}

.empty-content p {
  font-size: 18px;
  margin: 0;
}

/* ЗАГРУЗКА */
.loading-center {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 100%;
  color: #949ba4;
}

/* АНИМАЦИЯ */
@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* СКРОЛБАР */
::-webkit-scrollbar {
  width: 8px;
}

::-webkit-scrollbar-track {
  background: transparent;
}

::-webkit-scrollbar-thumb {
  background: rgba(88, 101, 242, 0.5);
  border-radius: 4px;
}

::-webkit-scrollbar-thumb:hover {
  background: #5865f2;
}
</style>
