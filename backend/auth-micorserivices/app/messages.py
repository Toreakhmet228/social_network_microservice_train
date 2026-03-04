import json
from fastapi import APIRouter, Depends, HTTPException, WebSocket, WebSocketDisconnect
from sqlalchemy.orm import Session
from datetime import datetime
from db import get_db
from models import User
from message_models import Message, Conversation, CallSession
from message_schemas import MessageCreate, MessageResponse, ConversationResponse, ConversationMessagesResponse
from utils import get_current_user

router = APIRouter(prefix="/messages", tags=["messages"])

# ===================== CONVERSATIONS =====================

@router.get("/conversations", response_model=list[ConversationResponse])
def get_conversations(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Получить список разговоров пользователя"""
    conversations = db.query(Conversation).filter(
        (Conversation.user1_id == current_user.id) | 
        (Conversation.user2_id == current_user.id)
    ).all()

    result = []
    for conv in conversations:
        # Определяем другого пользователя
        other_user = conv.user2 if conv.user1_id == current_user.id else conv.user1
        
        # Получаем последнее сообщение
        last_msg = db.query(Message).filter(
            Message.conversation_id == conv.id
        ).order_by(Message.created_at.desc()).first()

        result.append(ConversationResponse(
            id=conv.id,
            user_name=other_user.name,
            user_image=other_user.image,
            last_message=last_msg.content if last_msg else None,
            is_online=getattr(other_user, 'is_online', False)
        ))

    return result


@router.get("/conversation/{conversation_id}", response_model=ConversationMessagesResponse)
def get_conversation(
    conversation_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Получить сообщения из разговора"""
    conversation = db.query(Conversation).filter(
        Conversation.id == conversation_id,
        ((Conversation.user1_id == current_user.id) | (Conversation.user2_id == current_user.id))
    ).first()

    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")

    messages = db.query(Message).filter(
        Message.conversation_id == conversation_id
    ).order_by(Message.created_at.asc()).all()

    return ConversationMessagesResponse(
        current_user_id=current_user.id,
        messages=[
            MessageResponse(
                id=msg.id,
                sender_id=msg.sender_id,
                content=msg.content,
                timestamp=msg.created_at
            )
            for msg in messages
        ]
    )


@router.post("/send/{conversation_id}")
def send_message(
    conversation_id: int,
    message_data: MessageCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Отправить сообщение в разговор"""
    conversation = db.query(Conversation).filter(
        Conversation.id == conversation_id,
        ((Conversation.user1_id == current_user.id) | (Conversation.user2_id == current_user.id))
    ).first()

    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")

    message = Message(
        conversation_id=conversation_id,
        sender_id=current_user.id,
        content=message_data.content
    )
    db.add(message)
    db.commit()
    db.refresh(message)

    return MessageResponse(
        id=message.id,
        sender_id=message.sender_id,
        content=message.content,
        timestamp=message.created_at
    )


# ===================== VIDEO CALL SIGNALING (WebSocket) =====================

# Хранилище активных соединений
active_calls: dict = {}


@router.websocket("/ws/{friend_id}")
async def websocket_endpoint(
    websocket: WebSocket,
    friend_id: int,
    db: Session = Depends(get_db)
):
    """WebSocket для WebRTC сигнализации"""
    await websocket.accept()
    
    try:
        # Получаем текущего пользователя из токена
        # Примечание: в production нужно правильно извлечь user_id из токена
        call_key = f"call_{min(friend_id, 999)}_{max(friend_id, 999)}"  # упрощенный ключ
        
        if call_key not in active_calls:
            active_calls[call_key] = {}
        
        active_calls[call_key][friend_id] = websocket
        
        while True:
            data = await websocket.receive_text()
            message = json.loads(data)
            
            # Передаем сообщение другому пользователю
            for uid, ws in active_calls[call_key].items():
                if uid != friend_id:
                    try:
                        await ws.send_text(json.dumps(message))
                    except:
                        pass
                        
    except WebSocketDisconnect:
        if call_key in active_calls:
            active_calls[call_key].pop(friend_id, None)
            if not active_calls[call_key]:
                del active_calls[call_key]
    except Exception as e:
        print(f"WebSocket error: {e}")


# ===================== CALL HISTORY =====================

@router.post("/call/start/{friend_id}")
def start_call(
    friend_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Начать видеозвонок (запись в БД)"""
    call_session = CallSession(
        user1_id=current_user.id,
        user2_id=friend_id,
        started_at=datetime.utcnow()
    )
    db.add(call_session)
    db.commit()
    db.refresh(call_session)
    
    return {"call_id": call_session.id, "started_at": call_session.started_at}


@router.put("/call/end/{call_id}")
def end_call(
    call_id: int,
    duration: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Завершить видеозвонок"""
    call_session = db.query(CallSession).filter(CallSession.id == call_id).first()
    
    if not call_session:
        raise HTTPException(status_code=404, detail="Call session not found")
    
    call_session.ended_at = datetime.utcnow()
    call_session.duration = duration
    db.commit()
    
    return {"status": "call ended", "duration": duration}


@router.get("/call/history")
def get_call_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Получить историю звонков пользователя"""
    calls = db.query(CallSession).filter(
        (CallSession.user1_id == current_user.id) | 
        (CallSession.user2_id == current_user.id)
    ).order_by(CallSession.started_at.desc()).all()

    return calls
