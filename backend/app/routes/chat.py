from fastapi import APIRouter, Depends, HTTPException
from app.models.user import UserInDB
from app.models.conversation import ChatRequest, ChatResponse, Message
from app.utils.auth_utils import get_current_user
from app.database.mongodb import get_database
from app.services.nlp_service import nlp_service
from app.services.crisis_detection import crisis_detector
from app.services.rag_service import rag_service
from app.services.llm_service import llm_service
from app.services.voice_service import voice_service
from datetime import datetime
import uuid
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.post("/message", response_model=ChatResponse)
async def send_message(
    chat_request: ChatRequest,
    current_user: UserInDB = Depends(get_current_user)
):
    """Send a message and get response"""
    db = get_database()
    user_id = str(current_user.id)
    
    try:
        # Generate or use existing session ID
        session_id = chat_request.session_id or str(uuid.uuid4())
        
        # Get or create conversation
        conversation = await db.conversations.find_one({
            "user_id": user_id,
            "session_id": session_id
        })
        
        if not conversation:
            conversation = {
                "user_id": user_id,
                "session_id": session_id,
                "messages": [],
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            }
            await db.conversations.insert_one(conversation)
        
        # NLP Analysis
        nlp_result = nlp_service.process_message(chat_request.message)
        intent = nlp_result['intent']
        emotion = nlp_result['emotion']
        
        # Crisis Detection
        is_crisis, crisis_keyword = crisis_detector.detect(chat_request.message)
        
        # Prepare user message
        user_message = Message(
            role="user",
            content=chat_request.message,
            timestamp=datetime.utcnow(),
            emotion=emotion,
            intent=intent,
            is_crisis=is_crisis
        )
        
        # Generate response
        if is_crisis:
            # Crisis response
            crisis_response_text = crisis_detector.get_crisis_response()
            response_text = await llm_service.generate_crisis_aware_response(
                chat_request.message,
                crisis_response_text
            )
        else:
            # Normal response with RAG
            rag_context = await rag_service.get_augmented_context(
                chat_request.message,
                emotion
            )
            
            # Convert conversation messages to Message objects
            history_messages = [
                Message(**msg) for msg in conversation.get("messages", [])
            ]
            
            response_text = await llm_service.generate_response(
                user_message=chat_request.message,
                conversation_history=history_messages,
                rag_context=rag_context,
                intent=intent,
                emotion=emotion
            )
        
        # Generate audio
        try:
            audio_base64 = await voice_service.text_to_speech_base64(response_text)
        except Exception as e:
            logger.error(f"TTS error: {e}")
            audio_base64 = None
        
        # Prepare assistant message
        assistant_message = Message(
            role="assistant",
            content=response_text,
            timestamp=datetime.utcnow(),
            is_crisis=is_crisis
        )
        
        # Update conversation
        await db.conversations.update_one(
            {"user_id": user_id, "session_id": session_id},
            {
                "$push": {
                    "messages": {
                        "$each": [
                            user_message.model_dump(),
                            assistant_message.model_dump()
                        ]
                    }
                },
                "$set": {"updated_at": datetime.utcnow()}
            }
        )
        
        logger.info(f"Chat message processed for user {user_id}")
        
        return ChatResponse(
            response=response_text,
            audio_url=audio_base64,
            emotion=emotion,
            intent=intent,
            is_crisis=is_crisis,
            session_id=session_id
        )
        
    except Exception as e:
        logger.error(f"Error processing chat message: {e}")
        raise HTTPException(status_code=500, detail="Error processing message")

@router.get("/history")
async def get_conversation_history(
    current_user: UserInDB = Depends(get_current_user)
):
    """Get user's conversation history"""
    db = get_database()
    user_id = str(current_user.id)
    
    conversation = await db.conversations.find_one({"user_id": user_id})
    
    if not conversation:
        return {"messages": []}
    
    return {
        "session_id": conversation["session_id"],
        "messages": conversation.get("messages", []),
        "created_at": conversation["created_at"],
        "updated_at": conversation["updated_at"]
    }

@router.delete("/history")
async def clear_conversation_history(
    current_user: UserInDB = Depends(get_current_user)
):
    """Clear user's conversation history"""
    db = get_database()
    user_id = str(current_user.id)
    
    result = await db.conversations.delete_many({"user_id": user_id})
    
    logger.info(f"Cleared {result.deleted_count} conversations for user {user_id}")
    
    return {"message": "Conversation history cleared", "deleted_count": result.deleted_count}
