from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List


# ===================== MESSAGES =====================

class MessageCreate(BaseModel):
    content: str


class MessageResponse(BaseModel):
    id: int
    sender_id: int
    content: str
    timestamp: datetime

    class Config:
        from_attributes = True


class ConversationCreate(BaseModel):
    user_id: int


class ConversationResponse(BaseModel):
    id: int
    user_name: str
    user_image: Optional[str]
    last_message: Optional[str]
    is_online: bool = False

    class Config:
        from_attributes = True


class ConversationMessagesResponse(BaseModel):
    current_user_id: int
    messages: List[MessageResponse]

    class Config:
        from_attributes = True


# ===================== VIDEO CALLS =====================

class CallSessionResponse(BaseModel):
    id: int
    user1_id: int
    user2_id: int
    started_at: datetime
    ended_at: Optional[datetime]
    duration: int

    class Config:
        from_attributes = True


# ===================== WEBRTC SIGNALING =====================

class IceCandidate(BaseModel):
    candidate: str
    sdpMLineIndex: int
    sdpMid: str


class RTCSessionDescription(BaseModel):
    type: str  # "offer" или "answer"
    sdp: str


class SignalingMessage(BaseModel):
    type: str  # "offer", "answer", "ice-candidate", "call-ended"
    offer: Optional[RTCSessionDescription] = None
    answer: Optional[RTCSessionDescription] = None
    candidate: Optional[IceCandidate] = None
