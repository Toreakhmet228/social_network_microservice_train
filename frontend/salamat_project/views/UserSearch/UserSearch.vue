<script setup lang="ts">
import { ref, watch, computed } from 'vue'

const API = 'http://localhost:8000/profile'
const token = localStorage.getItem('token')

interface User {
  id: number
  name: string
  image?: string
  is_friend: boolean
  age?: number
  gender?: 'male' | 'female'
}

const query = ref('')
const users = ref<User[]>([])
const loading = ref(false)

/* --------- Фильтры --------- */
const filterGender = ref<'all' | 'male' | 'female'>('all')
const filterAgeFrom = ref<number | null>(null)
const filterAgeTo = ref<number | null>(null)

/* --------- Инициализация инициалов --------- */
function getInitials(name: string) {
  return name
    .split(' ')
    .map(n => n[0])
    .join('')
    .toUpperCase()
}

/* --------- Поиск пользователей --------- */
watch(query, async (val) => {
  if (val.length < 1) {
    users.value = []
    return
  }

  loading.value = true

  const res = await fetch(`${API}/search?q=${val}`, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })

  users.value = await res.json()
  loading.value = false
})

/* --------- Фильтрация на фронте --------- */
const filteredUsers = computed(() => {
  return users.value.filter(u => {
    let ok = true
    if (filterGender.value !== 'all' && u.gender) {
      ok = ok && u.gender === filterGender.value
    }
    if (filterAgeFrom.value !== null && u.age !== undefined) {
      ok = ok && u.age >= filterAgeFrom.value
    }
    if (filterAgeTo.value !== null && u.age !== undefined) {
      ok = ok && u.age <= filterAgeTo.value
    }
    return ok
  })
})

/* --------- Отправка заявки --------- */
async function sendRequest(userId: number) {
  await fetch(`${API}/friend-request/${userId}`, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })
  alert('Заявка отправлена')
}
</script>

<template>
  <div class="container">
    <!-- FILTERS -->
    <aside class="filters">
      <h3>Фильтры</h3>

      <div class="filter">
        <label>Пол</label>
        <select v-model="filterGender">
          <option value="all">Все</option>
          <option value="male">Мужской</option>
          <option value="female">Женский</option>
        </select>
      </div>

      <div class="filter">
        <label>Возраст</label>
        <div class="age-inputs">
          <input type="number" v-model.number="filterAgeFrom" placeholder="От" />
          <input type="number" v-model.number="filterAgeTo" placeholder="До" />
        </div>
      </div>
    </aside>

    <!-- SEARCH & USERS -->
    <main class="search-container">
      <input v-model="query" placeholder="Поиск пользователей..." class="search-input" />

      <div v-if="loading" class="loading">Loading...</div>

      <div v-for="u in filteredUsers" :key="u.id" class="user">
        <div class="avatar">
          <img v-if="u.image" :src="u.image" />
          <div v-else class="avatar-placeholder">{{ getInitials(u.name) }}</div>
        </div>

        <span>{{ u.name }}</span>

        <button v-if="!u.is_friend" class="add-btn" @click="sendRequest(u.id)">
          Add friend
        </button>
        <span v-else class="friend">✔ Friend</span>
      </div>
    </main>
  </div>
</template>

<style scoped>
/* Основной контейнер */
.container {
  display: flex;
  height: 100%;
  padding: 24px;
  gap: 24px;
  background: linear-gradient(135deg, #1a1a2e 0%, #0f0f1e 100%);
  color: #dbdee1;
}

/* --- САЙДБАР С ФИЛЬТРАМИ --- */
.filters {
  width: 300px;
  background: linear-gradient(135deg, rgba(88, 101, 242, 0.1), rgba(67, 181, 129, 0.05));
  border: 1px solid rgba(88, 101, 242, 0.3);
  border-radius: 16px;
  padding: 24px;
  height: fit-content;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
  backdrop-filter: blur(10px);
  position: sticky;
  top: 24px;
}

.filters h3 {
  color: #ffffff;
  font-size: 12px;
  text-transform: uppercase;
  letter-spacing: 1.5px;
  margin-bottom: 24px;
  font-weight: 700;
}

.filter {
  margin-bottom: 24px;
}

.filter label {
  display: block;
  font-size: 11px;
  font-weight: 700;
  color: #949ba4;
  margin-bottom: 10px;
  text-transform: uppercase;
  letter-spacing: 1px;
}

/* Стилизация select и input */
select,
.age-inputs input {
  width: 100%;
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(88, 101, 242, 0.3);
  border-radius: 8px;
  padding: 12px;
  color: #dbdee1;
  outline: none;
  transition: all 0.3s ease;
  font-family: inherit;
  font-size: 13px;
}

select:focus,
.age-inputs input:focus {
  background: rgba(255, 255, 255, 0.12);
  border-color: #5865f2;
  box-shadow: 0 0 12px rgba(88, 101, 242, 0.2);
}

select::placeholder,
.age-inputs input::placeholder {
  color: rgba(224, 224, 224, 0.5);
}

.age-inputs {
  display: flex;
  gap: 10px;
}

/* --- ПОИСК И СПИСОК --- */
.search-container {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.search-input {
  width: 100%;
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(88, 101, 242, 0.3);
  border-radius: 12px;
  padding: 16px 20px;
  color: #ffffff;
  font-size: 15px;
  outline: none;
  transition: all 0.3s ease;
}

.search-input:focus {
  background: rgba(255, 255, 255, 0.12);
  border-color: #5865f2;
  box-shadow: 0 0 12px rgba(88, 101, 242, 0.2);
}

.search-input::placeholder {
  color: rgba(224, 224, 224, 0.5);
}

/* Карточка пользователя */
.user {
  display: flex;
  align-items: center;
  background: linear-gradient(135deg, rgba(88, 101, 242, 0.08), rgba(67, 181, 129, 0.05));
  border: 1px solid rgba(88, 101, 242, 0.2);
  padding: 16px 20px;
  border-radius: 12px;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  gap: 12px;
  animation: slideIn 0.3s ease;
}

.user:hover {
  background: linear-gradient(135deg, rgba(88, 101, 242, 0.15), rgba(67, 181, 129, 0.1));
  border-color: #5865f2;
  transform: translateX(4px);
  box-shadow: 0 8px 20px rgba(88, 101, 242, 0.2);
}

/* Аватар */
.avatar {
  width: 52px;
  height: 52px;
  flex-shrink: 0;
  border-radius: 50%;
  overflow: hidden;
  border: 2px solid #5865f2;
  box-shadow: 0 4px 12px rgba(88, 101, 242, 0.3);
}

.avatar img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.avatar-placeholder {
  width: 100%;
  height: 100%;
  background: linear-gradient(135deg, #5865f2, #43b581);
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-weight: 700;
  font-size: 20px;
}

/* Текст и Кнопки */
.user span {
  flex: 1;
  font-weight: 600;
  color: #ffffff;
  font-size: 14px;
}

.add-btn {
  background: linear-gradient(135deg, #43b581, #3aa55d);
  color: white;
  border: none;
  padding: 10px 18px;
  border-radius: 8px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 4px 12px rgba(67, 181, 129, 0.3);
}

.add-btn:hover {
  background: linear-gradient(135deg, #4fc26f, #43b581);
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(67, 181, 129, 0.5);
}

.add-btn:active {
  transform: scale(0.97);
}

.friend {
  color: #949ba4;
  font-size: 12px;
  font-weight: 500;
  padding: 8px 12px;
  background: rgba(67, 181, 129, 0.1);
  border-radius: 6px;
  border: 1px solid rgba(67, 181, 129, 0.3);
}

.loading {
  text-align: center;
  color: #949ba4;
  padding: 40px 20px;
  font-size: 15px;
}

/* Анимация */
@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateX(-10px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

/* Адаптивность */
@media (max-width: 768px) {
  .container {
    flex-direction: column;
    padding: 16px;
  }
  .filters {
    width: 100%;
    position: static;
  }
}
</style>