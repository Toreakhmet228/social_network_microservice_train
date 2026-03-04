<script setup lang="ts">
import { onMounted, ref } from 'vue'

const API = 'http://localhost:8000/profile'
const token = localStorage.getItem('token')
const FRIENDS_API = "http://localhost:8000/friends"
/* --------- TYPES --------- */
interface UserShort {
  id: number
  name: string
  image?: string
}

interface ProfileData {
  id: number
  name: string
  email: string
  image?: string
  friends: UserShort[]
  followers: UserShort[]
  following: UserShort[]
}

interface FriendRequest {
  id: number
  from: UserShort
}

/* --------- STATE --------- */
const user = ref<ProfileData | null>(null)
const requests = ref<FriendRequest[]>([])
const loading = ref(true)
const error = ref('')
const edit = ref(false)

const newName = ref('')
const newImage = ref('')
const openMenu = ref<null | 'friends' | 'followers' | 'following'>(null)

function showMenu(type: 'friends' | 'followers' | 'following') {
  openMenu.value = type
}
function hideMenu() {
  openMenu.value = null
}


async function get_freinds(){
  try{
    const res = await fetch(`${API}/get-my-friends`,{
            headers: { Authorization: `Bearer ${token}` },
    })
    if (!res.ok) throw new Error('Unauthorized')
    

  }catch (e:any){
    console.log(e)
  }

}

/* --------- LOAD DATA --------- */
onMounted(async () => {
  try {
    const res = await fetch(`${API}/`, {
      headers: { Authorization: `Bearer ${token}` },
    })
    if (!res.ok) throw new Error('Unauthorized')

    user.value = await res.json()
    newName.value = user.value.name
    newImage.value = user.value.image || ''

    loadRequests()
  } catch (e: any) {
    error.value = e.message
  } finally {
    loading.value = false
  }
})

/* --------- PROFILE UPDATE --------- */
async function updateProfile() {
  await fetch(`${API}/update`, {
    method: 'PUT',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify({
      name: newName.value,
      image: newImage.value,
    }),
  })

  if (user.value) {
    user.value.name = newName.value
    user.value.image = newImage.value
  }
  edit.value = false
}

/* --------- FRIEND REQUESTS --------- */
async function loadRequests() {
  const res = await fetch(`${API}/friend-requests`, {
    headers: { Authorization: `Bearer ${token}` },
  })
  requests.value = await res.json()
}

async function accept(id: number) {
  await fetch(`${API}/friend-request/${id}/accept`, {
    method: 'POST',
    headers: { Authorization: `Bearer ${token}` },
  })
  loadRequests()
  window.location.reload()
}

async function reject(id: number) {
  await fetch(`${API}/friend-request/${id}/reject`, {
    method: 'POST',
    headers: { Authorization: `Bearer ${token}` },
  })
  loadRequests()
}
</script>

<template>
  <div class="profile" v-if="user">
    <!-- PROFILE CARD -->
    <div class="card">
      <img class="avatar" :src="user.image || '/avatar.png'" />

      <!-- VIEW -->
      <template v-if="!edit">
        <h1>{{ user.name }}</h1>
        <p class="email">{{ user.email }}</p>
      </template>

      <!-- EDIT -->
      <template v-else>
        <input v-model="newName" placeholder="New name" />
        <input v-model="newImage" placeholder="Avatar URL" />
        <button class="save" @click="updateProfile">Save</button>
      </template>

      <div class="stats">
  <!-- FRIENDS -->
  <div class="stat"
       @mouseenter="showMenu('friends')"
       @mouseleave="hideMenu()">
    <strong>{{ user.friends.length }}</strong>
    <span>Friends</span>

    <div v-if="openMenu === 'friends'" class="dropdown">
      <p v-if="user.friends.length === 0" class="dropdown-empty">No friends</p>

      <div v-for="f in user.friends" :key="f.id" class="dropdown-item">
        <img :src="f.image || '/avatar.png'" class="mini-avatar" />
        <span class="mini-name">{{ f.name }}</span>
      </div>
    </div>
  </div>

  <!-- FOLLOWERS -->
  <div class="stat"
       @mouseenter="showMenu('followers')"
       @mouseleave="hideMenu()">
    <strong>{{ user.followers.length }}</strong>
    <span>Followers</span>

    <div v-if="openMenu === 'followers'" class="dropdown">
      <p v-if="user.followers.length === 0" class="dropdown-empty">No followers</p>

      <div v-for="f in user.followers" :key="f.id" class="dropdown-item">
        <img :src="f.image || '/avatar.png'" class="mini-avatar" />
        <span class="mini-name">{{ f.name }}</span>
      </div>
    </div>
  </div>

  <!-- FOLLOWING -->
  <div class="stat"
       @mouseenter="showMenu('following')"
       @mouseleave="hideMenu()">
    <strong>{{ user.following.length }}</strong>
    <span>Following</span>

    <div v-if="openMenu === 'following'" class="dropdown">
      <p v-if="user.following.length === 0" class="dropdown-empty">No following</p>

      <div v-for="f in user.following" :key="f.id" class="dropdown-item">
        <img :src="f.image || '/avatar.png'" class="mini-avatar" />
        <span class="mini-name">{{ f.name }}</span>
      </div>
    </div>
  </div>
</div>


      <button class="edit" @click="edit = !edit">
        {{ edit ? 'Cancel' : 'Edit profile' }}
      </button>
    </div>

    <!-- FRIEND REQUESTS -->
    <div class="requests">
      <h2>Friend requests</h2>

      <p v-if="requests.length === 0" class="empty">
        No requests
      </p>

      <div v-for="r in requests" :key="r.id" class="req">
        <img :src="r.from.image || '/avatar.png'" />
        <span>{{ r.from.name }}</span>

        <button class="ok" @click="accept(r.id)">✔</button>
        <button class="no" @click="reject(r.id)">✖</button>
      </div>
    </div>
  </div>

  <p v-if="loading">Loading...</p>
  <p v-if="error" class="error">{{ error }}</p>
</template>
<style scoped>
/* Основной контейнер */
.profile {
  padding: 24px;
  max-width: 1000px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: 1fr 380px;
  gap: 24px;
  height: 100%;
  overflow-y: auto;
  background: linear-gradient(135deg, #1a1a2e 0%, #0f0f1e 100%);
}

/* Общий стиль карточек */
.card,
.requests {
  background: linear-gradient(135deg, rgba(88, 101, 242, 0.1), rgba(67, 181, 129, 0.05));
  border: 1px solid rgba(88, 101, 242, 0.3);
  border-radius: 16px;
  padding: 32px 24px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
  backdrop-filter: blur(10px);
}

/* --- СЕКЦИЯ ПРОФИЛЯ --- */
.card {
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  position: relative;
  overflow: hidden;
}

/* Декоративная полоса сверху */
.card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 120px;
  background: linear-gradient(135deg, #5865f2 0%, #43b581 50%, #4752c4 100%);
  z-index: 1;
  opacity: 0.9;
}

.avatar {
  width: 140px;
  height: 140px;
  border-radius: 50%;
  object-fit: cover;
  border: 6px solid rgba(88, 101, 242, 0.5);
  position: relative;
  z-index: 2;
  margin-top: 50px;
  background: linear-gradient(135deg, #5865f2, #43b581);
  box-shadow: 0 8px 24px rgba(88, 101, 242, 0.4);
  transition: transform 0.3s ease;
}

.avatar:hover {
  transform: scale(1.05) rotateZ(-5deg);
}

h1 {
  margin: 20px 0 4px;
  font-size: 28px;
  color: #ffffff;
  font-weight: 700;
}

.email {
  color: #949ba4;
  font-size: 14px;
  margin-bottom: 24px;
  font-weight: 500;
}

/* Статистика */
.stats {
  display: flex;
  gap: 24px;
  margin-bottom: 24px;
  width: 100%;
  justify-content: center;
  border-top: 1px solid rgba(88, 101, 242, 0.2);
  padding-top: 24px;
}

.stat {
  display: flex;
  flex-direction: column;
  align-items: center;
  position: relative;
  padding: 8px 12px;
  border-radius: 8px;
  transition: all 0.3s ease;
  cursor: pointer;
}

.stat:hover {
  background: rgba(88, 101, 242, 0.1);
  transform: translateY(-2px);
}

.stat strong {
  font-size: 22px;
  color: #5865f2;
  font-weight: 700;
}

.stat span {
  font-size: 11px;
  color: #949ba4;
  text-transform: uppercase;
  letter-spacing: 1px;
  margin-top: 4px;
}

/* Инпуты редактирования */
input {
  width: 100%;
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(88, 101, 242, 0.3);
  border-radius: 8px;
  padding: 12px;
  color: #e0e0e0;
  margin-bottom: 12px;
  outline: none;
  transition: all 0.3s ease;
}

input:focus {
  background: rgba(255, 255, 255, 0.12);
  border-color: #5865f2;
  box-shadow: 0 0 12px rgba(88, 101, 242, 0.2);
}

input::placeholder {
  color: rgba(224, 224, 224, 0.5);
}

/* Кнопки */
.edit,
.save {
  width: 100%;
  padding: 12px;
  border: none;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  margin-bottom: 8px;
}

.edit {
  background: linear-gradient(135deg, #5865f2, #4752c4);
  color: white;
  box-shadow: 0 4px 15px rgba(88, 101, 242, 0.3);
}

.edit:hover {
  background: linear-gradient(135deg, #6d77ff, #5860d8);
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(88, 101, 242, 0.5);
}

.save {
  background: linear-gradient(135deg, #43b581, #3aa55d);
  color: white;
  box-shadow: 0 4px 15px rgba(67, 181, 129, 0.3);
}

.save:hover {
  background: linear-gradient(135deg, #4fc26f, #43b581);
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(67, 181, 129, 0.5);
}

/* --- СЕКЦИЯ ЗАЯВОК --- */
.requests h2 {
  font-size: 14px;
  color: #ffffff;
  margin-bottom: 16px;
  text-transform: uppercase;
  letter-spacing: 1px;
  font-weight: 700;
}

.empty {
  color: #949ba4;
  text-align: center;
  font-size: 13px;
  padding: 20px 0;
}

.req {
  display: flex;
  align-items: center;
  background: rgba(255, 255, 255, 0.05);
  padding: 12px;
  border-radius: 8px;
  margin-bottom: 10px;
  border: 1px solid rgba(88, 101, 242, 0.2);
  transition: all 0.3s ease;
}

.req:hover {
  background: rgba(88, 101, 242, 0.1);
  border-color: #5865f2;
}

.req img {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  margin-right: 12px;
  border: 2px solid #5865f2;
  object-fit: cover;
}

.req span {
  flex: 1;
  font-size: 13px;
  font-weight: 500;
  color: #dbdee1;
}

.ok,
.no {
  width: 36px;
  height: 36px;
  margin-left: 6px;
  display: flex;
  align-items: center;
  justify-content: center;
  border: none;
  border-radius: 6px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  font-size: 16px;
}

.ok {
  background: linear-gradient(135deg, #43b581, #3aa55d);
  color: white;
  box-shadow: 0 4px 12px rgba(67, 181, 129, 0.3);
}

.ok:hover {
  background: linear-gradient(135deg, #4fc26f, #43b581);
  transform: translateY(-2px);
  box-shadow: 0 6px 18px rgba(67, 181, 129, 0.5);
}

.no {
  background: linear-gradient(135deg, #f04747, #c23c3c);
  color: white;
  box-shadow: 0 4px 12px rgba(240, 71, 71, 0.3);
}

.no:hover {
  background: linear-gradient(135deg, #ff5555, #d84242);
  transform: translateY(-2px);
  box-shadow: 0 6px 18px rgba(240, 71, 71, 0.5);
}

/* Сообщения об ошибках / загрузке */
.error {
  color: #f04747;
  text-align: center;
  margin-top: 20px;
  font-weight: 500;
}

/* Адаптивность */
@media (max-width: 900px) {
  .profile {
    grid-template-columns: 1fr;
  }
}

/* DROPDOWN МЕНЮ */
.dropdown {
  position: absolute;
  top: calc(100% + 12px);
  left: 50%;
  transform: translateX(-50%);
  width: 240px;
  max-height: 300px;
  overflow-y: auto;
  background: linear-gradient(135deg, rgba(43, 45, 49, 0.95), rgba(27, 27, 38, 0.95));
  border: 1px solid rgba(88, 101, 242, 0.3);
  border-radius: 12px;
  padding: 12px;
  z-index: 50;
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.5);
  backdrop-filter: blur(10px);
  animation: slideIn 0.2s ease;
}

.dropdown-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px;
  border-radius: 8px;
  transition: all 0.3s ease;
}

.dropdown-item:hover {
  background: rgba(88, 101, 242, 0.15);
}

.mini-avatar {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  object-fit: cover;
  border: 2px solid #5865f2;
}

.mini-name {
  color: #dbdee1;
  font-size: 13px;
  font-weight: 500;
}

.dropdown-empty {
  color: #949ba4;
  text-align: center;
  padding: 16px 0;
  font-size: 13px;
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

/* АНИМАЦИЯ */
@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateX(-50%) translateY(-10px);
  }
  to {
    opacity: 1;
    transform: translateX(-50%) translateY(0);
  }
}
</style>