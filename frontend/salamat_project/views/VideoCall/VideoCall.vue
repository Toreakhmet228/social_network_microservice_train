<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'

interface Friend {
  id: number
  name: string
  image?: string
}

const props = defineProps<{
  friend: Friend
}>()

const emit = defineEmits<{
  'call-ended': []
}>()

const localStream = ref<MediaStream | null>(null)
const remoteStream = ref<MediaStream | null>(null)
const peerConnection = ref<RTCPeerConnection | null>(null)
const isCallActive = ref(true)
const isMuted = ref(false)
const isVideoOn = ref(true)
const callDuration = ref(0)
let callTimer: number | null = null

// WebSocket для сигнализации
let signalingSocket: WebSocket | null = null

const token = localStorage.getItem('token')

/* --------- ИНИЦИАЛИЗАЦИЯ ВИДЕО --------- */
async function startLocalVideo() {
  try {
    localStream.value = await navigator.mediaDevices.getUserMedia({
      video: { width: 1280, height: 720 },
      audio: { echoCancellation: true, noiseSuppression: true }
    })
  } catch (err) {
    console.error('Ошибка доступа к камере:', err)
    alert('Разрешите доступ к камере и микрофону')
  }
}

/* --------- ИНИЦИАЛИЗАЦИЯ WEBRTC --------- */
function initPeerConnection() {
  const iceServers = {
    iceServers: [
      { urls: ['stun:stun.l.google.com:19302'] },
      { urls: ['stun:stun1.l.google.com:19302'] }
    ]
  }

  peerConnection.value = new RTCPeerConnection(iceServers)

  // Добавляем локальные потоки
  if (localStream.value) {
    localStream.value.getTracks().forEach(track => {
      peerConnection.value!.addTrack(track, localStream.value!)
    })
  }

  // Получаем удаленный поток
  peerConnection.value.ontrack = (event) => {
    remoteStream.value = event.streams[0]
  }

  // ICE кандидаты
  peerConnection.value.onicecandidate = (event) => {
    if (event.candidate && signalingSocket?.readyState === WebSocket.OPEN) {
      signalingSocket.send(JSON.stringify({
        type: 'ice-candidate',
        candidate: event.candidate
      }))
    }
  }
}

/* --------- СОЕДИНЕНИЕ WebSocket ДЛЯ СИГНАЛИЗАЦИИ --------- */
function initSignaling(friendId: number) {
  const wsUrl = `ws://localhost:8000/call/ws/${friendId}`
  signalingSocket = new WebSocket(wsUrl)

  signalingSocket.onopen = () => {
    console.log('WebSocket соединен')
    initPeerConnection()
  }

  signalingSocket.onmessage = async (event) => {
    const data = JSON.parse(event.data)
    
    if (data.type === 'offer') {
      await peerConnection.value!.setRemoteDescription(new RTCSessionDescription(data.offer))
      const answer = await peerConnection.value!.createAnswer()
      await peerConnection.value!.setLocalDescription(answer)
      signalingSocket!.send(JSON.stringify({ type: 'answer', answer }))
    } else if (data.type === 'answer') {
      await peerConnection.value!.setRemoteDescription(new RTCSessionDescription(data.answer))
    } else if (data.type === 'ice-candidate') {
      try {
        await peerConnection.value!.addIceCandidate(new RTCIceCandidate(data.candidate))
      } catch (err) {
        console.error('Ошибка добавления ICE кандидата:', err)
      }
    } else if (data.type === 'call-ended') {
      endCall()
    }
  }

  signalingSocket.onerror = (error) => {
    console.error('WebSocket ошибка:', error)
  }
}

/* --------- НАЧАТЬ ЗВОНОК --------- */
async function initCall() {
  await startLocalVideo()
  initSignaling(props.friend.id)

  // Создаем предложение
  if (peerConnection.value) {
    const offer = await peerConnection.value.createOffer()
    await peerConnection.value.setLocalDescription(offer)
    signalingSocket?.send(JSON.stringify({ type: 'offer', offer }))
  }

  // Таймер звонка
  callTimer = window.setInterval(() => {
    callDuration.value++
  }, 1000)
}

/* --------- ЗАВЕРШИТЬ ЗВОНОК --------- */
function endCall() {
  isCallActive.value = false
  
  if (callTimer) clearInterval(callTimer)
  callDuration.value = 0

  // Закрываем все медиа потоки
  if (localStream.value) {
    localStream.value.getTracks().forEach(track => track.stop())
  }

  if (peerConnection.value) {
    peerConnection.value.close()
  }

  if (signalingSocket?.readyState === WebSocket.OPEN) {
    signalingSocket.send(JSON.stringify({ type: 'call-ended' }))
    signalingSocket.close()
  }

  emit('call-ended')
}

/* --------- ПЕРЕКЛЮЧИТЬ МИКРОФОН --------- */
function toggleMute() {
  if (localStream.value) {
    localStream.value.getAudioTracks().forEach(track => {
      track.enabled = !track.enabled
    })
    isMuted.value = !isMuted.value
  }
}

/* --------- ПЕРЕКЛЮЧИТЬ ВИДЕО --------- */
function toggleVideo() {
  if (localStream.value) {
    localStream.value.getVideoTracks().forEach(track => {
      track.enabled = !track.enabled
    })
    isVideoOn.value = !isVideoOn.value
  }
}

/* --------- ФОРМАТИРОВАНИЕ ВРЕМЕНИ --------- */
function formatDuration(seconds: number) {
  const h = Math.floor(seconds / 3600)
  const m = Math.floor((seconds % 3600) / 60)
  const s = seconds % 60
  
  if (h > 0) {
    return `${h.toString().padStart(2, '0')}:${m.toString().padStart(2, '0')}:${s.toString().padStart(2, '0')}`
  }
  return `${m.toString().padStart(2, '0')}:${s.toString().padStart(2, '0')}`
}

onMounted(() => {
  initCall()
})

onUnmounted(() => {
  if (isCallActive.value) {
    endCall()
  }
})
</script>

<template>
  <div v-if="isCallActive" class="video-call-container">
    <!-- УДАЛЕННЫЙ ВИДЕОПОТОК (ГЛАВНЫЙ) -->
    <div class="video-main">
      <video
        v-if="remoteStream"
        autoplay
        playsinline
        :srcObject="remoteStream"
        class="video-element"
      ></video>
      <div v-else class="video-placeholder">
        <div class="avatar-large">{{ props.friend.name.charAt(0).toUpperCase() }}</div>
        <p>Ожидание подключения...</p>
      </div>

      <!-- ИНФОРМАЦИЯ О ЗВОНКЕ -->
      <div class="call-info">
        <h3>{{ props.friend.name }}</h3>
        <p class="duration">{{ formatDuration(callDuration) }}</p>
      </div>
    </div>

    <!-- ЛОКАЛЬНОЕ ВИДЕО (ПИП) -->
    <div class="video-pip">
      <video
        v-if="localStream && isVideoOn"
        autoplay
        playsinline
        muted
        :srcObject="localStream"
        class="video-element"
      ></video>
      <div v-else class="video-off">
        <div class="avatar-pip">Я</div>
      </div>
    </div>

    <!-- КНОПКИ УПРАВЛЕНИЯ -->
    <div class="call-controls">
      <button
        @click="toggleMute"
        :class="{ active: !isMuted }"
        class="control-btn"
        title="Микрофон"
      >
        <span>🎤</span>
      </button>

      <button
        @click="toggleVideo"
        :class="{ active: isVideoOn }"
        class="control-btn"
        title="Видеокамера"
      >
        <span>📹</span>
      </button>

      <button
        @click="endCall"
        class="control-btn danger"
        title="Завершить звонок"
      >
        <span>☎️</span>
      </button>
    </div>
  </div>
</template>

<style scoped>
.video-call-container {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: #000;
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 9999;
}

/* ГЛАВНОЕ ВИДЕО */
.video-main {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #0f0f1e 0%, #1a1a2e 100%);
}

.video-element {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.video-placeholder {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 20px;
  color: #dbdee1;
}

.avatar-large {
  width: 120px;
  height: 120px;
  background: linear-gradient(135deg, #5865f2, #43b581);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 48px;
  font-weight: bold;
  color: white;
  animation: pulse 2s ease-in-out infinite;
}

/* ИНФОРМАЦИЯ О ЗВОНКЕ */
.call-info {
  position: absolute;
  top: 20px;
  left: 20px;
  background: rgba(0, 0, 0, 0.7);
  backdrop-filter: blur(10px);
  padding: 16px 24px;
  border-radius: 12px;
  color: white;
}

.call-info h3 {
  margin: 0;
  font-size: 18px;
  font-weight: 600;
}

.call-info .duration {
  margin: 8px 0 0 0;
  font-size: 14px;
  color: #dbdee1;
  font-weight: 500;
}

/* ЛОКАЛЬНОЕ ВИДЕО (PiP) */
.video-pip {
  position: absolute;
  bottom: 100px;
  right: 20px;
  width: 200px;
  height: 150px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 12px;
  overflow: hidden;
  border: 2px solid rgba(88, 101, 242, 0.5);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.5);
}

.video-off {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #2c2f33, #36393f);
}

.avatar-pip {
  width: 60px;
  height: 60px;
  background: linear-gradient(135deg, #5865f2, #43b581);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
  font-weight: bold;
  color: white;
}

/* КНОПКИ УПРАВЛЕНИЯ */
.call-controls {
  position: absolute;
  bottom: 30px;
  left: 50%;
  transform: translateX(-50%);
  display: flex;
  gap: 16px;
  z-index: 100;
}

.control-btn {
  width: 56px;
  height: 56px;
  border-radius: 50%;
  background: linear-gradient(135deg, #36393f, #2c2f33);
  border: 2px solid rgba(255, 255, 255, 0.1);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
  cursor: pointer;
  transition: all 0.3s ease;
  color: white;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.4);
}

.control-btn:hover:not(.danger) {
  background: linear-gradient(135deg, #40444b, #36393f);
  transform: scale(1.1);
  box-shadow: 0 8px 25px rgba(0, 0, 0, 0.6);
}

.control-btn.danger {
  background: linear-gradient(135deg, #f04747, #c23c3c);
  border-color: rgba(240, 71, 71, 0.5);
}

.control-btn.danger:hover {
  background: linear-gradient(135deg, #ff5555, #d84242);
  transform: scale(1.1);
  box-shadow: 0 8px 25px rgba(240, 71, 71, 0.6);
}

.control-btn.active {
  background: linear-gradient(135deg, #43b581, #3aa55d);
  border-color: rgba(67, 181, 129, 0.5);
  box-shadow: 0 4px 15px rgba(67, 181, 129, 0.4);
}

/* Анимация пульса */
@keyframes pulse {
  0%, 100% {
    opacity: 1;
  }
  50% {
    opacity: 0.7;
  }
}
</style>
