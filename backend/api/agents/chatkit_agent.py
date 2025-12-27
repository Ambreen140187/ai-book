import asyncio
import json
from typing import Dict, Any, List, Optional
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

class ChatKitMessage(BaseModel):
    id: str
    user_id: str
    text: str
    timestamp: float
    metadata: Optional[Dict[str, Any]] = None

class ChatKitConversation(BaseModel):
    id: str
    participants: List[str]
    created_at: float
    metadata: Optional[Dict[str, Any]] = None

class ChatKitAgent:
    def __init__(self):
        # In a real implementation, this would initialize with ChatKit credentials
        self.messages = []
        self.conversations = []

    async def create_conversation(self, participants: List[str], metadata: Optional[Dict[str, Any]] = None) -> ChatKitConversation:
        """
        Create a new conversation
        """
        import uuid
        conversation = ChatKitConversation(
            id=str(uuid.uuid4()),
            participants=participants,
            created_at=asyncio.get_event_loop().time(),
            metadata=metadata
        )
        self.conversations.append(conversation)
        return conversation

    async def send_message(self, conversation_id: str, user_id: str, text: str, metadata: Optional[Dict[str, Any]] = None) -> ChatKitMessage:
        """
        Send a message to a conversation
        """
        import uuid
        message = ChatKitMessage(
            id=str(uuid.uuid4()),
            user_id=user_id,
            text=text,
            timestamp=asyncio.get_event_loop().time(),
            metadata=metadata
        )
        self.messages.append(message)
        return message

    async def get_conversation_messages(self, conversation_id: str, limit: int = 50) -> List[ChatKitMessage]:
        """
        Get messages from a conversation
        """
        # Filter messages for the specific conversation
        # In a real implementation, conversations would be linked to messages
        return self.messages[-limit:]  # Return last 'limit' messages as a mock

    async def get_user_conversations(self, user_id: str) -> List[ChatKitConversation]:
        """
        Get all conversations for a user
        """
        user_conversations = []
        for conversation in self.conversations:
            if user_id in conversation.participants:
                user_conversations.append(conversation)
        return user_conversations

    async def process_message_with_context(self, conversation_id: str, user_id: str, message: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process a message with additional context (e.g., from RAG system)
        """
        # This would integrate with the RAG system to provide contextual responses
        response = {
            "conversation_id": conversation_id,
            "user_id": user_id,
            "original_message": message,
            "processed_at": asyncio.get_event_loop().time(),
            "context_used": context,
            "response": f"Processed message with context: {len(str(context))} characters"
        }

        # Send the response message
        response_message = await self.send_message(
            conversation_id=conversation_id,
            user_id="system",
            text=response["response"],
            metadata={"type": "system_response", "context_length": len(str(context))}
        )

        response["response_message_id"] = response_message.id

        return response