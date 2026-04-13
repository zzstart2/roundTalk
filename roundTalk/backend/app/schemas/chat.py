from pydantic import BaseModel
from typing import List, Optional


class ChatMessageBase(BaseModel):
    content: str
    sender_id: str


class ChatMessageCreate(ChatMessageBase):
    timestamp: Optional[str] = None


class ChatMessage(ChatMessageBase):
    id: str
    room_id: str
    timestamp: str
    
    class Config:
        from_attributes = True


class ChatRoom(BaseModel):
    id: str
    name: str
    participants: List[str]
    
    class Config:
        from_attributes = True