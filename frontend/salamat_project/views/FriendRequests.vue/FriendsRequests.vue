<script setup lang="ts">
import { onMounted, ref } from 'vue'

const API = 'http://localhost:8000/profile'
const token = localStorage.getItem('token')

interface Request {
  id: number
  from: {
    id: number
    name: string
    image?: string
  }
}

const requests = ref<Request[]>([])

async function loadRequests() {
  const res = await fetch(`${API}/friend-requests`, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })

  requests.value = await res.json()
}

async function accept(id: number) {
  await fetch(`${API}/friend-request/${id}/accept`, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })
  loadRequests()
}

async function reject(id: number) {
  await fetch(`${API}/friend-request/${id}/reject`, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })
  loadRequests()
}

onMounted(loadRequests)
</script>

<template>
  <div>
    <h2>Заявки в друзья</h2>

    <div v-if="requests.length === 0">
      Нет заявок
    </div>

    <div v-for="r in requests" :key="r.id" class="req">
      <img :src="r.from.image || '/avatar.png'" />
      <span>{{ r.from.name }}</span>

      <button @click="accept(r.id)">✔</button>
      <button @click="reject(r.id)">✖</button>
    </div>
  </div>
</template>

<style scoped>
h2 {
  margin-bottom: 12px;
}

.req {
  background: white;
  padding: 12px;
  border-radius: 14px;
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 10px;
  box-shadow: 0 6px 16px rgba(0,0,0,.07);
}

.req img {
  width: 42px;
  height: 42px;
  border-radius: 50%;
}

.req span {
  flex: 1;
  font-weight: 500;
}

.req button {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  font-size: 16px;
}

.req button:first-of-type {
  background: #10b981;
  color: white;
}

.req button:last-of-type {
  background: #ef4444;
  color: white;
}
</style>
