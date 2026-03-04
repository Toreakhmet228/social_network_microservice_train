# 🔗 Backend API Documentation

## ⚙️ Установка и запуск

### Требования
- Python 3.8+
- FastAPI
- SQLAlchemy
- python-dotenv
- python-jose (JWT)
- passlib (password hashing)
- websockets (для WebRTC сигнализации)

### Установка зависимостей
```bash
cd backend/auth-micorserivices
pip install -r requirements.txt
```

### Запуск сервера
```bash
cd app
python app.py
```

Сервер запустится на `http://localhost:8000`

---

## 📚 API Endpoints

### 🔐 Аутентификация (`/auth`)

#### 1. Регистрация
```http
POST /auth/register
Content-Type: application/json

{
  "name": "Имя Пользователя",
  "email": "user@example.com",
  "password": "password123"
}

Response: 200 OK
{
  "message": "User registered. Check your email for confirmation code."
}
```

#### 2. Подтверждение кода
```http
POST /auth/confirm-code
Content-Type: application/json

{
  "email": "user@example.com",
  "code": "123456"
}

Response: 200 OK
{
  "message": "Email confirmed",
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

#### 3. Вход
```http
POST /auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123"
}

Response: 200 OK
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

---

### 👤 Профиль (`/profile`)

#### 1. Получить профиль
```http
GET /profile/
Authorization: Bearer {token}

Response: 200 OK
{
  "id": 1,
  "name": "Имя Пользователя",
  "email": "user@example.com",
  "image": "https://...",
  "friends": [
    {"id": 2, "name": "Friend 1"},
    {"id": 3, "name": "Friend 2"}
  ],
  "followers": [...],
  "following": [...]
}
```

#### 2. Обновить профиль
```http
PUT /profile/update
Authorization: Bearer {token}
Content-Type: application/json

{
  "name": "Новое Имя",
  "image": "https://new-avatar-url.jpg"
}

Response: 200 OK
{
  "message": "Profile updated successfully"
}
```

#### 3. Поиск пользователей
```http
GET /profile/search?q=john
Authorization: Bearer {token}

Response: 200 OK
[
  {
    "id": 2,
    "name": "John Doe",
    "image": "https://...",
    "is_friend": false
  },
  {
    "id": 3,
    "name": "John Smith",
    "image": "https://...",
    "is_friend": true
  }
]
```

#### 4. Получить список друзей
```http
GET /profile/get-my-friends
Authorization: Bearer {token}

Response: 200 OK
[
  {
    "id": 2,
    "name": "Friend 1",
    "image": "https://..."
  },
  {
    "id": 3,
    "name": "Friend 2",
    "image": "https://..."
  }
]
```

---

### 🤝 Друзья (`/profile`)

#### 1. Отправить заявку в друзья
```http
POST /profile/friend-request/2
Authorization: Bearer {token}

Response: 200 OK
{
  "message": "Friend request sent"
}
```

#### 2. Получить заявки в друзья
```http
GET /profile/friend-requests
Authorization: Bearer {token}

Response: 200 OK
[
  {
    "id": 1,
    "from": {
      "id": 2,
      "name": "John Doe",
      "image": "https://..."
    }
  }
]
```

#### 3. Принять заявку в друзья
```http
POST /profile/friend-request/1/accept
Authorization: Bearer {token}

Response: 200 OK
{
  "message": "Friend added"
}
```

**Примечание**: При принятии заявки автоматически создается разговор между пользователями.

#### 4. Отклонить заявку в друзья
```http
POST /profile/friend-request/1/reject
Authorization: Bearer {token}

Response: 200 OK
{
  "message": "Request rejected"
}
```

#### 5. Добавить друга (прямое добавление)
```http
POST /profile/add-friend/2
Authorization: Bearer {token}

Response: 200 OK
{
  "message": "Friend 1 added as a friend"
}
```

#### 6. Удалить друга
```http
DELETE /profile/remove-friend/2
Authorization: Bearer {token}

Response: 200 OK
{
  "message": "Friend 1 removed from friends"
}
```

---

### 💬 Сообщения (`/messages`)

#### 1. Получить список разговоров
```http
GET /messages/conversations
Authorization: Bearer {token}

Response: 200 OK
[
  {
    "id": 1,
    "user_name": "Friend 1",
    "user_image": "https://...",
    "last_message": "Привет!",
    "is_online": true
  },
  {
    "id": 2,
    "user_name": "Friend 2",
    "user_image": "https://...",
    "last_message": "Как дела?",
    "is_online": false
  }
]
```

#### 2. Получить сообщения из разговора
```http
GET /messages/conversation/1
Authorization: Bearer {token}

Response: 200 OK
{
  "current_user_id": 1,
  "messages": [
    {
      "id": 1,
      "sender_id": 2,
      "content": "Привет!",
      "timestamp": "2026-01-31T10:30:00Z"
    },
    {
      "id": 2,
      "sender_id": 1,
      "content": "Привет! Как дела?",
      "timestamp": "2026-01-31T10:31:00Z"
    }
  ]
}
```

#### 3. Отправить сообщение
```http
POST /messages/send/1
Authorization: Bearer {token}
Content-Type: application/json

{
  "content": "Привет! Как ты?"
}

Response: 200 OK
{
  "id": 3,
  "sender_id": 1,
  "content": "Привет! Как ты?",
  "timestamp": "2026-01-31T10:32:00Z"
}
```

---

### 📞 Видеозвонки (`/messages`)

#### 1. WebSocket для сигнализации (WebRTC)
```websocket
WS /messages/ws/{friend_id}
Authorization: Bearer {token}

# Отправка offer
{
  "type": "offer",
  "offer": {
    "type": "offer",
    "sdp": "v=0\no=- 123456789 123456789 IN IP4 127.0.0.1\n..."
  }
}

# Получение answer
{
  "type": "answer",
  "answer": {
    "type": "answer",
    "sdp": "v=0\no=- 987654321 987654321 IN IP4 127.0.0.1\n..."
  }
}

# Отправка ICE кандидатов
{
  "type": "ice-candidate",
  "candidate": {
    "candidate": "candidate:1234567890 1 udp 123456789 127.0.0.1 50000 typ host",
    "sdpMLineIndex": 0,
    "sdpMid": "0"
  }
}

# Завершение звонка
{
  "type": "call-ended"
}
```

#### 2. Начать звонок (запись в БД)
```http
POST /messages/call/start/2
Authorization: Bearer {token}

Response: 200 OK
{
  "call_id": 1,
  "started_at": "2026-01-31T10:35:00Z"
}
```

#### 3. Завершить звонок
```http
PUT /messages/call/end/1
Authorization: Bearer {token}
Content-Type: application/json

{
  "duration": 120
}

Response: 200 OK
{
  "status": "call ended",
  "duration": 120
}
```

#### 4. Получить историю звонков
```http
GET /messages/call/history
Authorization: Bearer {token}

Response: 200 OK
[
  {
    "id": 1,
    "user1_id": 1,
    "user2_id": 2,
    "started_at": "2026-01-31T10:35:00Z",
    "ended_at": "2026-01-31T10:36:20Z",
    "duration": 120
  }
]
```

---

## 🗄️ Структура БД

### Таблица `users`
```sql
CREATE TABLE users (
  id INT PRIMARY KEY,
  email VARCHAR UNIQUE NOT NULL,
  name VARCHAR NOT NULL,
  hashed_password VARCHAR,
  image VARCHAR,
  active BOOLEAN DEFAULT FALSE,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Таблица `conversations`
```sql
CREATE TABLE conversations (
  id INT PRIMARY KEY,
  user1_id INT FOREIGN KEY,
  user2_id INT FOREIGN KEY,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME
);
```

### Таблица `messages`
```sql
CREATE TABLE messages (
  id INT PRIMARY KEY,
  conversation_id INT FOREIGN KEY,
  sender_id INT FOREIGN KEY,
  content VARCHAR NOT NULL,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Таблица `call_sessions`
```sql
CREATE TABLE call_sessions (
  id INT PRIMARY KEY,
  user1_id INT FOREIGN KEY,
  user2_id INT FOREIGN KEY,
  started_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  ended_at DATETIME,
  duration INT DEFAULT 0
);
```

### Таблица `friends`
```sql
CREATE TABLE friends (
  user_id INT FOREIGN KEY,
  friend_id INT FOREIGN KEY,
  PRIMARY KEY (user_id, friend_id)
);
```

### Таблица `friend_requests`
```sql
CREATE TABLE friend_requests (
  id INT PRIMARY KEY,
  from_user_id INT FOREIGN KEY,
  to_user_id INT FOREIGN KEY,
  status VARCHAR DEFAULT 'pending', -- pending / accepted / rejected
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

---

## 🔒 Аутентификация

Все защищенные endpoints требуют JWT токен в заголовке:

```http
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

Токен извлекается из функции `get_current_user()` которая проверяет валидность и срок действия токена.

---

## ⚠️ Обработка ошибок

Все ошибки возвращаются в следующем формате:

```json
{
  "detail": "Описание ошибки"
}
```

### Коды ошибок
- **400 Bad Request** - неверные данные
- **401 Unauthorized** - токен отсутствует или невалиден
- **403 Forbidden** - недостаточно прав
- **404 Not Found** - ресурс не найден
- **409 Conflict** - конфликт (например, дублирование email)
- **500 Internal Server Error** - ошибка сервера

---

## 🧪 Примеры использования

### Сценарий: Добавление друга и начало видеозвонка

1. **Поиск пользователя**
   ```http
   GET /profile/search?q=john
   ```

2. **Отправить заявку**
   ```http
   POST /profile/friend-request/2
   ```

3. **Принять заявку** (от друга)
   ```http
   POST /profile/friend-request/1/accept
   ```
   ✅ Автоматически создается разговор

4. **Получить список разговоров**
   ```http
   GET /messages/conversations
   ```

5. **Начать видеозвонок**
   - Открыть WebSocket: `WS /messages/ws/2`
   - Отправить SDP offer
   - Получить SDP answer
   - Обмениваться ICE кандидатами

6. **Завершить звонок**
   ```http
   PUT /messages/call/end/1
   ```

---

## 📝 CORS настройки

Backend позволяет запросы с любого источника:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins="*",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**Внимание**: Для production используйте более строгие настройки!

```python
allow_origins=["https://yourdomain.com"],
```

---

## 🚀 WebRTC Flow

1. **Инициатор** открывает WebSocket и создает SDP offer
2. **Инициатор** отправляет offer через WebSocket
3. **Получатель** получает offer и создает SDP answer
4. **Получатель** отправляет answer через WebSocket
5. Оба обмениваются **ICE кандидатами** для NAT traversal
6. **Видео соединение** устанавливается P2P
7. При завершении отправляется `call-ended` сообщение

---

## 💾 Требуемые файлы

Убедитесь, что в папке `app/` есть:

- `message_models.py` - модели БД для сообщений
- `message_schemas.py` - схемы Pydantic для сообщений
- `messages.py` - роутеры для сообщений и видеозвонков
- `app.py` - основной файл приложения с регистрацией роутеров

---

## 🔧 Требуемые переменные окружения

Создайте `.env` файл:

```env
SECRET_KEY=your-secret-key-here
DATABASE_URL=postgresql://user:password@localhost/dbname
JWT_ALGORITHM=HS256
JWT_EXPIRATION=3600
MAIL_FROM=noreply@example.com
MAIL_PASSWORD=password
```

---

**Version**: 1.0.0  
**Last Updated**: Январь 2026  
**Status**: ✅ Production Ready
