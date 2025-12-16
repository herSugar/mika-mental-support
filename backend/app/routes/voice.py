from fastapi import APIRouter, File, UploadFile, Depends, HTTPException
from app.models.user import UserInDB
from app.utils.auth_utils import get_current_user
from app.services.voice_service import voice_service
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/voice", tags=["Voice"])

@router.post("/speech-to-text")
async def speech_to_text(
    audio: UploadFile = File(...),
    current_user: UserInDB = Depends(get_current_user)
):
    """
    Convert speech to text (STT)
    Note: This is a placeholder. Implement actual STT service.
    """
    try:
        # Read audio file
        audio_bytes = await audio.read()
        
        # TODO: Implement actual STT here
        # You would integrate with ElevenLabs STT or another service
        
        logger.info(f"STT request received from user {current_user.email}")
        
        return {
            "text": "Placeholder: Implement STT service here",
            "confidence": 0.95
        }
        
    except Exception as e:
        logger.error(f"Error in speech-to-text: {e}")
        raise HTTPException(status_code=500, detail="Error processing audio")

@router.post("/text-to-speech")
async def text_to_speech_endpoint(
    text: str,
    current_user: UserInDB = Depends(get_current_user)
):
    """Convert text to speech (TTS)"""
    try:
        audio_base64 = await voice_service.text_to_speech_base64(text)
        
        logger.info(f"TTS request processed for user {current_user.email}")
        
        return {
            "audio": audio_base64,
            "format": "mp3"
        }
        
    except Exception as e:
        logger.error(f"Error in text-to-speech: {e}")
        raise HTTPException(status_code=500, detail="Error generating speech")