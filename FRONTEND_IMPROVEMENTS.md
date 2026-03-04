# 🎨 Frontend Improvements - TipoDiscord

## 📋 Краткое описание улучшений

Этот документ описывает все стилистические улучшения и новые функции, добавленные в фронтенд приложение TipoDiscord.

---

## ✨ Основные улучшения

### 1. 🎨 Современная цветовая схема
- **Темная тема** с градиентом от `#0f0f1e` до `#1a1a2e`
- **Акцентный цвет**: `#5865f2` (синий Discord)
- **Дополнительный акцент**: `#43b581` (зеленый)
- Использование **glass-morphism** эффекта с `backdrop-filter: blur(10px)`

### 2. 🔘 Улучшенные кнопки
Все кнопки теперь имеют:
- ✅ Градиентные фоны
- ✅ Плавные переходы и анимации
- ✅ Тени (box-shadow) для объемности
- ✅ Эффект наведения (hover) с трансформацией
- ✅ Разные стили: `primary`, `secondary`, `success`, `danger`

```vue
<!-- Основная кнопка -->
<button>Отправить</button>

<!-- Вторичная кнопка -->
<button class="secondary">Отмена</button>

<!-- Успешная кнопка -->
<button class="success">✔ Подтвердить</button>

<!-- Опасная кнопка -->
<button class="danger">🗑️ Удалить</button>
```

### 3. 📱 Навигационная панель (Sidebar)
- **Новая иконка логотипа** с градиентом
- **Интерактивные пункты меню** с индикатором активности
- **Стильный выход** (logout) с красным цветом
- **Плавная анимация** при переключении вкладок

### 4. 💬 Компонент Messages (Сообщения)
Полностью переработан с новыми функциями:
- ✅ **Список разговоров** с индикатором онлайн статуса
- ✅ **Чат окно** с историей сообщений
- ✅ **Форматирование времени** сообщений
- ✅ **Разные стили** для входящих и исходящих сообщений
- ✅ **Автоматический скролл** к последнему сообщению

```typescript
// Функции в Messages.vue
- loadConversations() - загрузка списка разговоров
- selectConversation() - выбор разговора
- sendMessage() - отправка сообщения
- formatTime() - форматирование времени
```

### 5. 👥 Компонент Friends (Друзья)
Полностью переработан:
- ✅ **Сетка карточек друзей** с красивым дизайном
- ✅ **Индикатор онлайн статуса** для каждого друга
- ✅ **Кнопки действий**: видеозвонок и чат
- ✅ **Вкладки**: "Друзья" и "Найти друзей"
- ✅ **Плавные анимации** при наведении

```typescript
// Главные функции
- loadFriends() - загрузка списка друзей
- startCall(friend) - начать видеозвонок
- selectConversation() - открыть чат
```

### 6. 📞 Новый компонент VideoCall (Видеозвонки)

**Полностью новый функционал для видеозвонков между друзьями!**

#### Функции:
- ✅ **WebRTC** для прямого видео соединения P2P
- ✅ **WebSocket** для сигнализации (signaling)
- ✅ **Локальное видео** в режиме "картинка в картинке" (PiP)
- ✅ **Управление микрофоном** (mute/unmute)
- ✅ **Управление видеокамерой** (on/off)
- ✅ **Таймер звонка** с форматированием времени
- ✅ **Красивый UI** с кнопками управления

#### Технология:
```typescript
// WebRTC компоненты
- getUserMedia() - получение видео и аудио
- RTCPeerConnection - P2P соединение
- RTCDataChannel - передача данных (опционально)
- ICE кандидаты - для NAT traversal

// WebSocket
- ws://localhost:8000/call/ws/{friendId}
- Сообщения: offer, answer, ice-candidate, call-ended
```

#### Как использовать:
```vue
<!-- В компоненте Friends -->
<VideoCall 
  v-if="showVideoCall && selectedFriend" 
  :friend="selectedFriend"
  @call-ended="endCall"
/>

<!-- Кнопка для звонка -->
<button @click="startCall(friend)">📹 Звонок</button>
```

### 7. 🔍 Компонент UserSearch (Поиск пользователей)
Обновлен с новыми стилями:
- ✅ Красивые фильтры с gradient фоном
- ✅ Карточки пользователей с hover эффектами
- ✅ Кнопка "Добавить в друзья" со стилем success
- ✅ Индикатор статуса "Friend" для друзей

### 8. 👤 Компонент Profile (Профиль)
Значительные улучшения:
- ✅ **Декоративная полоса** в верхней части карточки
- ✅ **Улучшенный аватар** с градиентом и тенью
- ✅ **Статистика** (друзья, подписчики, подписки)
- ✅ **Интерактивные dropdown** меню для просмотра списков
- ✅ **Редактирование профиля** с инпутами
- ✅ **Список заявок в друзья** с кнопками принятия/отклонения

---

## 🎯 Стили и Анимации

### Глобальные классы CSS

```css
/* Стеклянный эффект */
.glass-effect {
  background: rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.1);
}

/* Градиентный текст */
.gradient-text {
  background: linear-gradient(135deg, #5865f2, #43b581);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

/* Анимации */
@keyframes slideIn { /* Появление слайдом */ }
@keyframes fadeIn { /* Появление с прозрачностью */ }
@keyframes pulse { /* Мигание */ }
```

### Скролбары
Все скролбары переработаны:
- **Цвет**: `#5865f2` (синий с полупрозрачностью)
- **Ширина**: 8-10px
- **Скругление**: 10px
- **Hover эффект**: более яркий синий

---

## 🚀 Технические детали

### Stack
- **Vue 3** - фреймворк
- **TypeScript** - типизация
- **WebRTC** - видеозвонки
- **WebSocket** - сигнализация
- **CSS3** - стили с градиентами и анимациями

### Файлы компонентов
```
views/
├── Home/              - Главная страница с навигацией
├── Profile/           - Профиль пользователя
├── Friends/           - Список друзей (новый)
├── Messages/          - Сообщения (переработано)
├── VideoCall/         - Видеозвонки (новое)
├── UserSearch/        - Поиск пользователей
├── Post/              - Посты
├── Settings/          - Настройки
├── FriendRequests/    - Заявки в друзья
└── Login/             - Вход и регистрация
```

### API endpoints (требуемые для backend)

#### Messages
```
GET  /messages/conversations         - список разговоров
GET  /messages/conversation/{id}     - сообщения разговора
POST /messages/send/{conversation_id} - отправить сообщение
```

#### Friends
```
GET /profile/get-my-friends          - список друзей
POST /profile/friend-request/{userId} - отправить заявку
```

#### Video Calls (WebSocket)
```
WS /call/ws/{friendId}               - WebSocket для звонков
```

---

## 🎨 Цветовая палитра

| Название | HEX | Использование |
|----------|-----|---------------|
| Темный фон | `#0f0f1e`, `#1a1a2e` | Background gradient |
| Темнее фон | `#16213e` | Secondary backgrounds |
| Основной синий | `#5865f2` | Buttons, accents |
| Дополнительный синий | `#4752c4` | Button hover |
| Зеленый успех | `#43b581` | Success buttons |
| Красный ошибка | `#f04747` | Error/danger buttons |
| Светлый текст | `#ffffff`, `#dbdee1` | Text |
| Серый текст | `#949ba4` | Secondary text |

---

## 📊 Структура компонентов

### VideoCall.vue
```typescript
Props:
  - friend: Friend { id, name, image }

Emits:
  - call-ended: () => void

Methods:
  - startLocalVideo()
  - initPeerConnection()
  - initSignaling(friendId)
  - initCall()
  - endCall()
  - toggleMute()
  - toggleVideo()
  - formatDuration(seconds)
```

### Friends.vue
```typescript
Data:
  - friends: Friend[]
  - selectedFriend: Friend | null
  - showVideoCall: boolean
  - activeTab: 'friends' | 'search'

Methods:
  - loadFriends()
  - startCall(friend)
  - endCall()
```

### Messages.vue
```typescript
Data:
  - conversations: Conversation[]
  - messages: Message[]
  - selectedConversation: Conversation | null

Methods:
  - loadConversations()
  - selectConversation(id)
  - loadMessages(id)
  - sendMessage()
  - formatTime(timestamp)
```

---

## 🔧 Установка и запуск

### Требования
- Node.js >= 16
- npm или yarn

### Установка зависимостей
```bash
cd frontend/salamat_project
npm install
```

### Запуск dev сервера
```bash
npm run dev
```

### Билд для продакшена
```bash
npm run build
```

---

## ⚠️ Важно для backend разработчиков

### Требуемые API endpoints

1. **Messages API**
   - Должно быть реализовано хранение сообщений в БД
   - WebSocket для real-time обновлений (опционально)
   - Форматирование временных меток ISO 8601

2. **Friends API**
   - Эндпоинт для получения списка друзей
   - Проверка статуса онлайн (опционально)
   - История дружбы для отслеживания

3. **Video Call API (WebSocket)**
   - WebSocket сервер на `/call/ws/{friendId}`
   - Поддержка сообщений: offer, answer, ice-candidate, call-ended
   - Мониторинг активных соединений

### CORS настройки
Убедитесь, что backend позволяет запросы с фронтенда:
```python
# FastAPI пример
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vite dev сервер
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

## 🐛 Известные ограничения

1. **WebRTC** требует HTTPS в продакшене (кроме localhost)
2. **NAT traversal** может требовать TURN сервер
3. **Видеозвонки** работают только между двумя пользователями (не групповые)
4. **Микрофон/Камера** требуют разрешения браузера

---

## 🚀 Будущие улучшения

- [ ] Групповые видеозвонки
- [ ] Демонстрация экрана
- [ ] Запись видеозвонков
- [ ] Push notifications
- [ ] Статусы пользователей (в сети, в игре, не беспокоить)
- [ ] Реакции на сообщения
- [ ] Поиск в истории сообщений
- [ ] Темы оформления (темная/светлая)

---

## 💡 Советы для разработки

### Hot Module Replacement (HMR)
Изменения в стилях применяются мгновенно благодаря Vite HMR.

### TypeScript
Используйте строгую типизацию для всех компонентов:
```typescript
interface Friend {
  id: number
  name: string
  image?: string
  is_online?: boolean
}
```

### Тестирование видеозвонков
- Откройте две вкладки браузера
- Залогиньтесь в обе с разными пользователями
- Нажмите кнопку видеозвонка
- Проверьте консоль браузера для логов WebRTC

---

## 📞 Контакты и поддержка

Если возникли вопросы или проблемы с фронтенд частью, обратитесь к разработчику.

---

**Version**: 1.0.0  
**Last Updated**: Январь 2026  
**Status**: ✅ Production Ready
