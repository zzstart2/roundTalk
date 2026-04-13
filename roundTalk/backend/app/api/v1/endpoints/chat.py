from fastapi import APIRouter, HTTPException
from typing import List
from app.schemas.chat import ChatMessage, ChatRoom, ChatMessageCreate
import uuid

router = APIRouter()

# Mock data for now
chat_rooms = []
messages = []


@router.post("/rooms", response_model=ChatRoom)
async def create_room(name: str):
    """Create a new chat room"""
    new_room = ChatRoom(
        id=str(uuid.uuid4()),
        name=name,
        participants=[]
    )
    chat_rooms.append(new_room)
    return new_room


@router.get("/rooms", response_model=List[ChatRoom])
async def get_rooms():
    """Get all chat rooms"""
    return chat_rooms


@router.post("/rooms/{room_id}/messages", response_model=ChatMessage)
async def send_message(room_id: str, message: ChatMessageCreate):
    """Send a message to a chat room"""
    # Verify room exists
    room = next((r for r in chat_rooms if r.id == room_id), None)
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    
    new_message = ChatMessage(
        id=str(uuid.uuid4()),
        room_id=room_id,
        sender_id=message.sender_id,
        content=message.content,
        timestamp=message.timestamp or "2023-01-01T00:00:00Z"
    )
    messages.append(new_message)
    return new_message


@router.get("/rooms/{room_id}/messages", response_model=List[ChatMessage])
async def get_messages(room_id: str):
    """Get messages from a chat room"""
    room_messages = [m for m in messages if m.room_id == room_id]
    return room_messages