# from elevenlabs import VoiceSettings
# from elevenlabs.client import ElevenLabs
# from app.config import settings
# import logging
# import io
# import base64

# logger = logging.getLogger(__name__)

# class VoiceService:
#     """Voice service for TTS using ElevenLabs"""
    
#     def __init__(self):
#         self.client = ElevenLabs(api_key=settings.ELEVENLABS_API_KEY)
#         self.voice_id = settings.ELEVENLABS_VOICE_ID
    
#     async def text_to_speech(self, text: str) -> bytes:
#         """
#         Convert text to speech using ElevenLabs
#         Returns audio bytes
#         """
#         try:
#             # Generate audio
#             audio = self.client.generate(
#                 text=text,
#                 voice=self.voice_id,
#                 model="eleven_multilingual_v2",
#                 voice_settings=VoiceSettings(
#                     stability=0.5,
#                     similarity_boost=0.75,
#                     style=0.5,
#                     use_speaker_boost=True
#                 )
#             )
            
#             # Convert generator to bytes
#             audio_bytes = b''.join(audio)
            
#             logger.info(f"Generated TTS audio for text of length {len(text)}")
#             return audio_bytes
            
#         except Exception as e:
#             logger.error(f"Error in text-to-speech: {e}")
#             raise
    
#     async def text_to_speech_base64(self, text: str) -> str:
#         """
#         Convert text to speech and return as base64 encoded string
#         """
#         try:
#             audio_bytes = await self.text_to_speech(text)
#             audio_base64 = base64.b64encode(audio_bytes).decode('utf-8')
#             return f"data:audio/mpeg;base64,{audio_base64}"
#         except Exception as e:
#             logger.error(f"Error converting audio to base64: {e}")
#             raise

# # Global instance
# voice_service = VoiceService()

# ==============================================================================================
# New voice service                                                                            =
# ==============================================================================================

from elevenlabs.client import ElevenLabs
from app.config import settings
import logging
import base64

logger = logging.getLogger(__name__)

class VoiceService:
    """Voice service for TTS using ElevenLabs (Latest API)"""
    
    def __init__(self):
        self.client = ElevenLabs(api_key=settings.ELEVENLABS_API_KEY)
        self.voice_id = settings.ELEVENLABS_VOICE_ID
    
    async def text_to_speech(self, text: str) -> bytes:
        """
        Convert text to speech using ElevenLabs
        Returns audio bytes
        """
        try:
            # Generate audio using the CORRECT method from latest API
            audio_generator = self.client.text_to_speech.convert(
                text=text,
                voice_id=self.voice_id,
                model_id="eleven_multilingual_v2",
                output_format="mp3_44100_128"
            )
            
            # Convert generator to bytes
            audio_bytes = b''.join(chunk for chunk in audio_generator if isinstance(chunk, bytes))
            
            logger.info(f"Generated TTS audio for text of length {len(text)}")
            return audio_bytes
            
        except Exception as e:
            logger.error(f"Error in text-to-speech: {e}")
            # Return empty bytes if TTS fails
            return b''
    
    async def text_to_speech_base64(self, text: str) -> str:
        """
        Convert text to speech and return as base64 encoded string
        """
        try:
            audio_bytes = await self.text_to_speech(text)
            if not audio_bytes:
                logger.warning("No audio bytes generated, skipping base64 encoding")
                return None
            audio_base64 = base64.b64encode(audio_bytes).decode('utf-8')
            return f"data:audio/mpeg;base64,{audio_base64}"
        except Exception as e:
            logger.error(f"Error converting audio to base64: {e}")
            return None

# Global instance
voice_service = VoiceService()