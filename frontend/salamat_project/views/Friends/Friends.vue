<script setup lang="ts">
import { ref, onMounted } from 'vue'
import UserSearch from '../UserSearch/UserSearch.vue'
import VideoCall from '../VideoCall/VideoCall.vue'

interface Friend {
  id: number
  name: string
  image?: string
  is_online?: boolean
}

const API = 'http://localhost:8000/profile'
const token = localStorage.getItem('token')

const friends = ref<Friend[]>([])
const loading = ref(false)
const showVideoCall = ref(false)
const selectedFriend = ref<Friend | null>(null)
const activeTab = ref<'friends' | 'search'>('friends')

/* --------- ЗАГРУЗИТЬ ДРУЗЕЙ --------- */
async function loadFriends() {
  loading.value = true
  try {
    const res = await fetch(`${API}/get-my-friends`, {
      headers: { Authorization: `Bearer ${token}` }
    })
    if (res.ok) {
      friends.value = await res.json()
    }
  } catch (err) {
    console.error('Ошибка загрузки друзей:', err)
  } finally {
    loading.value = false
  }
}

/* --------- НАЧАТЬ ВИДЕОЗВОНОК --------- */
function startCall(friend: Friend) {
  selectedFriend.value = friend
  showVideoCall.value = true
}

/* --------- ЗАКОНЧИТЬ ВИДЕОЗВОНОК --------- */
function endCall() {
  showVideoCall.value = false
  selectedFriend.value = null
}

onMounted(() => {
  loadFriends()
})
</script>

<template>
  <div class="friends-container">
    <!-- ВИДЕОЗВОНОК -->
    <VideoCall 
      v-if="showVideoCall && selectedFriend" 
      :friend="selectedFriend"
      @call-ended="endCall"
    />

    <!-- НАВИГАЦИОННЫЕ ВКЛАДКИ -->
    <div class="tabs">
      <button
        :class="{ active: activeTab === 'friends' }"
        @click="activeTab = 'friends'"
        class="tab-btn"
      >
        👥 Друзья ({{ friends.length }})
      </button>
      <button
        :class="{ active: activeTab === 'search' }"
        @click="activeTab = 'search'"
        class="tab-btn"
      >
        🔍 Найти друзей
      </button>
    </div>

    <!-- СПИСОК ДРУЗЕЙ -->
    <div v-if="activeTab === 'friends'" class="friends-view">
      <div v-if="loading" class="loading">
        <p>Загрузка друзей...</p>
      </div>

      <div v-else-if="friends.length === 0" class="empty-state">
        <p>📭 У вас пока нет друзей</p>
        <p class="hint">Нажмите на вкладку "Найти друзей" чтобы добавить их</p>
      </div>

      <div v-else class="friends-grid">
        <div v-for="friend in friends" :key="friend.id" class="friend-card">
          <div class="friend-header">
            <img v-if="friend.image" :src="friend.image" :alt="friend.name" class="avatar" />
            <div v-else class="avatar avatar-placeholder">
              {{ friend.name.charAt(0).toUpperCase() }}
            </div>
            <div v-if="friend.is_online" class="online-badge"></div>
          </div>

          <div class="friend-info">
            <h3 class="friend-name">{{ friend.name }}</h3>
            <p class="status" :class="{ online: friend.is_online }">
              {{ friend.is_online ? '🟢 Online' : '⚪ Offline' }}
            </p>
          </div>

          <div class="friend-actions">
            <button @click="startCall(friend)" class="call-btn" title="Видеозвонок">
              📹 Звонок
            </button>
            <button class="message-btn" title="Написать сообщение">
              💬 Чат
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- ПОИСК ДРУЗЕЙ -->
    <div v-if="activeTab === 'search'" class="search-view">
      <UserSearch />
    </div>
  </div>
</template>

<style scoped>
.friends-container {
  display: flex;
  flex-direction: column;
  height: 100%;
  background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
  color: #dbdee1;
  padding: 20px;
  gap: 20px;
}

/* НАВИГАЦИОННЫЕ ВКЛАДКИ */
.tabs {
  display: flex;
  gap: 12px;
  border-bottom: 2px solid rgba(255, 255, 255, 0.1);
  padding-bottom: 16px;
}

.tab-btn {
  background: transparent;
  border: none;
  padding: 8px 16px;
  border-radius: 8px 8px 0 0;
  color: #949ba4;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  border-bottom: 3px solid transparent;
  box-shadow: none;
  font-size: 15px;
}

.tab-btn:hover {
  color: #dbdee1;
  background: rgba(88, 101, 242, 0.1);
  transform: translateY(0);
}

.tab-btn.active {
  color: #5865f2;
  background: rgba(88, 101, 242, 0.15);
  border-bottom-color: #5865f2;
}

/* ПРЕДСТАВЛЕНИЯ */
.friends-view,
.search-view {
  flex: 1;
  overflow-y: auto;
  padding-right: 8px;
}

/* ПУСТОЕ СОСТОЯНИЕ */
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 100%;
  gap: 16px;
  color: #949ba4;
}

.empty-state p {
  margin: 0;
  font-size: 16px;
}

.empty-state .hint {
  font-size: 14px;
  opacity: 0.7;
}

/* СЕТКА ДРУЗЕЙ */
.friends-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 16px;
  animation: slideIn 0.4s ease;
}

/* КАРТОЧКА ДРУГА */
.friend-card {
  background: linear-gradient(135deg, rgba(88, 101, 242, 0.1), rgba(67, 181, 129, 0.05));
  border: 1px solid rgba(88, 101, 242, 0.3);
  border-radius: 12px;
  padding: 16px;
  display: flex;
  flex-direction: column;
  gap: 12px;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  backdrop-filter: blur(10px);
}

.friend-card:hover {
  background: linear-gradient(135deg, rgba(88, 101, 242, 0.15), rgba(67, 181, 129, 0.1));
  border-color: #5865f2;
  transform: translateY(-4px);
  box-shadow: 0 12px 32px rgba(88, 101, 242, 0.2);
}

/* ЗАГОЛОВОК КАРТОЧКИ */
.friend-header {
  position: relative;
  display: flex;
  justify-content: center;
  padding-bottom: 8px;
}

.avatar {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  object-fit: cover;
  border: 3px solid #5865f2;
  box-shadow: 0 4px 15px rgba(88, 101, 242, 0.3);
}

.avatar-placeholder {
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #5865f2, #43b581);
  color: white;
  font-size: 32px;
  font-weight: bold;
}

.online-badge {
  position: absolute;
  bottom: 8px;
  right: 8px;
  width: 16px;
  height: 16px;
  background: #43b581;
  border: 3px solid #1a1a2e;
  border-radius: 50%;
  box-shadow: 0 0 10px rgba(67, 181, 129, 0.6);
}

/* ИНФОРМАЦИЯ О ДРУГЕ */
.friend-info {
  text-align: center;
}

.friend-name {
  margin: 0;
  font-size: 16px;
  font-weight: 600;
  color: #ffffff;
}

.status {
  margin: 4px 0 0 0;
  font-size: 13px;
  color: #949ba4;
}

.status.online {
  color: #43b581;
  font-weight: 500;
}

/* ДЕЙСТВИЯ */
.friend-actions {
  display: flex;
  gap: 8px;
}

.call-btn,
.message-btn {
  flex: 1;
  padding: 10px 12px;
  border-radius: 8px;
  border: none;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  font-size: 13px;
}

.call-btn {
  background: linear-gradient(135deg, #5865f2, #4752c4);
  color: white;
  box-shadow: 0 4px 12px rgba(88, 101, 242, 0.3);
}

.call-btn:hover {
  background: linear-gradient(135deg, #6d77ff, #5860d8);
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(88, 101, 242, 0.5);
}

.call-btn:active {
  transform: scale(0.97);
}

.message-btn {
  background: linear-gradient(135deg, #43b581, #3aa55d);
  color: white;
  box-shadow: 0 4px 12px rgba(67, 181, 129, 0.3);
}

.message-btn:hover {
  background: linear-gradient(135deg, #4fc26f, #43b581);
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(67, 181, 129, 0.5);
}

.message-btn:active {
  transform: scale(0.97);
}

/* ЗАГРУЗКА */
.loading {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 100%;
  font-size: 16px;
  color: #949ba4;
}

/* АНИМАЦИЯ */
@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateY(20px);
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
