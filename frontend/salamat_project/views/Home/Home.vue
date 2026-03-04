<template>
  <div class="app">
    <aside class="sidebar">
      <div class="logo">
        <div class="logo-icon">
        </div>
        <span class="logo-text">TipoDiscord</span>
      </div>
      
      <nav class="nav">
        <ul>
          <li @click="currentView = 'Profile'" :class="{active: currentView === 'Profile'}">
            <span>Profile</span>
          </li>
          <li @click="currentView = 'Messages'" :class="{active: currentView === 'Messages'}">
            <span>Messages</span>
          </li>
          <li @click="currentView = 'Friends'" :class="{active: currentView === 'Friends'}">
            <span>Friends</span>
          </li>
            <li @click="currentView = 'Post'" :class="{active: currentView === 'Post'}">
            <span>Post</span>
          </li>
          <li @click="currentView = 'Settings'" :class="{active: currentView === 'Settings'}">
            <span>Settings</span>
          </li>
          <li  @click="logout" :class="{active: currentView === 'Settings'}">
            <span>Logout</span>
          </li>
        </ul>
      </nav>
    </aside>
    
    <main class="main-content">
      <component :is="currentViewComponent" />
    </main>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'

// Импортируем view компоненты
import Profile from '../Profile/Profile.vue'
import Messages from '../Messages/Messages.vue'
import Friends from '../Friends/Friends.vue'
import Settings from '../Settings/Settings.vue'
import { useRouter } from 'vue-router'
import Post from '../Post/Post.vue'

const currentView = ref('Profile')

const router =useRouter()

const componentsMap = {
  Profile,
  Messages,
  Friends,
  Settings,
  Post
}


function logout(){
    localStorage.removeItem("token")
    router.push("/")
}

//@ts-ignore
const currentViewComponent = computed(() => componentsMap[currentView.value])
</script>
<style scoped>
/* Основной контейнер на весь экран */
.app {
  display: flex;
  height: 100vh;
  width: 100vw;
  background: linear-gradient(135deg, #0f0f1e 0%, #1a1a2e 100%);
  color: #dbdee1;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen', 'Ubuntu', sans-serif;
  overflow: hidden;
}

/* Боковая панель */
.sidebar {
  width: 280px;
  background: linear-gradient(180deg, rgba(43, 45, 49, 0.95) 0%, rgba(27, 27, 38, 0.95) 100%);
  display: flex;
  flex-direction: column;
  border-right: 1px solid rgba(88, 101, 242, 0.2);
  box-shadow: 4px 0 20px rgba(0, 0, 0, 0.3);
  backdrop-filter: blur(10px);
}

/* Логотип */
.logo {
  height: 70px;
  display: flex;
  align-items: center;
  padding: 0 16px;
  border-bottom: 1px solid rgba(88, 101, 242, 0.2);
  margin-bottom: 16px;
  transition: all 0.3s ease;
}

.logo:hover {
  background: rgba(88, 101, 242, 0.1);
}

.logo-icon {
  width: 40px;
  height: 40px;
  background: linear-gradient(135deg, #5865f2, #43b581);
  border-radius: 10px;
  margin-right: 12px;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 4px 15px rgba(88, 101, 242, 0.3);
  font-weight: bold;
  color: white;
  font-size: 18px;
}

.logo-icon::after {
  content: 'T';
}

.logo-text {
  font-weight: 700;
  font-size: 18px;
  background: linear-gradient(135deg, #5865f2, #43b581);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

/* Навигация */
.nav {
  flex: 1;
  padding: 8px;
}

.nav ul {
  list-style: none;
  padding: 0;
  margin: 0;
}

.nav li {
  padding: 12px 16px;
  margin: 4px 0;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  display: flex;
  align-items: center;
  color: #949ba4;
  font-weight: 600;
  font-size: 14px;
  border: 1px solid transparent;
  position: relative;
}

.nav li::before {
  content: '';
  position: absolute;
  left: 0;
  top: 0;
  bottom: 0;
  width: 3px;
  background: #5865f2;
  border-radius: 0 3px 3px 0;
  opacity: 0;
  transition: opacity 0.3s ease;
}

.nav li:hover {
  background: rgba(88, 101, 242, 0.15);
  border-color: rgba(88, 101, 242, 0.3);
  color: #dbdee1;
  transform: translateX(4px);
}

.nav li.active {
  background: linear-gradient(135deg, rgba(88, 101, 242, 0.25), rgba(67, 181, 129, 0.1));
  border-color: #5865f2;
  color: #ffffff;
}

.nav li.active::before {
  opacity: 1;
}

/* Особый стиль для кнопки Logout */
.nav li:last-child {
  margin-top: auto;
  color: #f04747;
  border-top: 1px solid rgba(88, 101, 242, 0.2);
  padding-top: 16px;
}

.nav li:last-child:hover {
  background: linear-gradient(135deg, rgba(240, 71, 71, 0.15), rgba(200, 60, 60, 0.1));
  border-color: #f04747;
  color: #ff5555;
}

.nav li:last-child.active::before {
  background: #f04747;
}

/* Основная область контента */
.main-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  background: linear-gradient(135deg, #1a1a2e 0%, #0f0f1e 100%);
  overflow-y: auto;
  overflow-x: hidden;
}

/* Кастомизация скроллбара */
.main-content::-webkit-scrollbar {
  width: 8px;
}

.main-content::-webkit-scrollbar-track {
  background: transparent;
}

.main-content::-webkit-scrollbar-thumb {
  background: rgba(88, 101, 242, 0.5);
  border-radius: 10px;
}

.main-content::-webkit-scrollbar-thumb:hover {
  background: #5865f2;
}

/* Анимация переключения компонентов */
.main-content > * {
  animation: fadeInSlide 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

@keyframes fadeInSlide {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>
