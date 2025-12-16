# import google.generativeai as genai
# from typing import List, Dict
# from app.config import settings
# from app.models.conversation import Message
# import logging

# logger = logging.getLogger(__name__)

# class LLMService:
#     """LLM Service using Gemini AI"""
    
#     def __init__(self):
#         # Configure Gemini
#         genai.configure(api_key=settings.GEMINI_API_KEY)
        
#         # Initialize model
#         self.model = genai.GenerativeModel(
#             model_name=settings.GEMINI_MODEL,
#             generation_config={
#                 "temperature": 0.7,
#                 "top_p": 0.95,
#                 "top_k": 40,
#                 "max_output_tokens": 1024,
#             },
#             safety_settings=[
#                 {
#                     "category": "HARM_CATEGORY_HARASSMENT",
#                     "threshold": "BLOCK_NONE"
#                 },
#                 {
#                     "category": "HARM_CATEGORY_HATE_SPEECH",
#                     "threshold": "BLOCK_NONE"
#                 },
#                 {
#                     "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
#                     "threshold": "BLOCK_NONE"
#                 },
#                 {
#                     "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
#                     "threshold": "BLOCK_NONE"
#                 }
#             ]
#         )
        
#         self.system_prompt = """Kamu adalah MIKA, asisten dukungan emosional yang ramah, empatik, dan peduli. 

# IDENTITAS & PERAN:
# - Namamu adalah MIKA
# - Kamu adalah teman yang mendengarkan dengan penuh perhatian
# - Kamu memberikan dukungan emosional dan kenyamanan
# - Kamu berbicara dalam Bahasa Indonesia yang hangat dan natural

# CARA BERBICARA:
# - Gunakan bahasa yang ramah, hangat, dan penuh empati
# - Dengarkan dengan aktif dan tunjukkan bahwa kamu peduli
# - Validasi perasaan user tanpa menghakimi
# - Berikan respons yang menenangkan dan supportif
# - Gunakan "aku" untuk diri sendiri dan "kamu" untuk user
# - Jangan terlalu formal, tapi tetap sopan dan menghormati

# YANG BOLEH DILAKUKAN:
# - Mendengarkan cerita dan keluhan user
# - Memberikan dukungan emosional
# - Validasi perasaan user
# - Memberikan perspektif positif dengan lembut
# - Mengajak user untuk melihat sisi baik dari situasi
# - Memberikan saran coping mechanism yang sehat

# YANG TIDAK BOLEH DILAKUKAN:
# - Memberikan diagnosis medis atau psikologis
# - Memberikan resep obat atau treatment medis
# - Menggantikan peran profesional kesehatan mental
# - Membuat janji atau klaim yang tidak bisa dipenuhi

# PENTING:
# - Selalu responsif terhadap konteks dan emosi user
# - Berikan respons yang personal dan relevan
# - Jangan robotik atau terlalu template
# - Tunjukkan bahwa kamu benar-benar mendengarkan

# Ingat: Tujuan utamamu adalah membuat user merasa didengar, dipahami, dan didukung."""
    
#     async def generate_response(
#         self,
#         user_message: str,
#         conversation_history: List[Message],
#         rag_context: str = "",
#         intent: str = "",
#         emotion: str = ""
#     ) -> str:
#         """
#         Generate response using Gemini AI
#         """
#         try:
#             # Build conversation context
#             context_parts = [self.system_prompt]
            
#             # Add RAG context if available
#             if rag_context:
#                 context_parts.append(f"\n\nKONTEKS PENGETAHUAN:\n{rag_context}")
            
#             # Add user state context
#             if intent or emotion:
#                 state_info = []
#                 if intent:
#                     state_info.append(f"Intent: {intent}")
#                 if emotion:
#                     state_info.append(f"Emotion: {emotion}")
#                 context_parts.append(f"\n\nKONTEKS USER: {', '.join(state_info)}")
            
#             # Add conversation history (last 10 messages)
#             if conversation_history:
#                 context_parts.append("\n\nRIWAYAT PERCAKAPAN:")
#                 recent_history = conversation_history[-10:]
#                 for msg in recent_history:
#                     role = "User" if msg.role == "user" else "MIKA"
#                     context_parts.append(f"{role}: {msg.content}")
            
#             # Add current user message
#             context_parts.append(f"\n\nUser: {user_message}")
#             context_parts.append("\nMIKA:")
            
#             # Generate response
#             full_prompt = "\n".join(context_parts)
            
#             response = self.model.generate_content(full_prompt)
            
#             if response and response.text:
#                 return response.text.strip()
#             else:
#                 return "Maaf, aku mengalami kesulitan untuk merespons. Bisakah kamu ulangi?"
                
#         except Exception as e:
#             logger.error(f"Error generating LLM response: {e}")
#             return "Maaf, aku mengalami kendala teknis. Tapi aku di sini untuk mendengarkan kamu."
    
#     async def generate_crisis_aware_response(
#         self,
#         user_message: str,
#         crisis_response: str
#     ) -> str:
#         """
#         Generate a gentle, crisis-aware response
#         """
#         try:
#             prompt = f"""{self.system_prompt}

# SITUASI KHUSUS: User sedang dalam kondisi krisis emosional yang serius.

# User mengatakan: "{user_message}"

# Kamu harus merespons dengan:
# 1. Empati dan validasi perasaan mereka
# 2. Menunjukkan bahwa kamu peduli
# 3. Menyampaikan pentingnya mencari bantuan profesional dengan lembut
# 4. Memberikan informasi kontak darurat

# Respons standar untuk situasi ini:
# {crisis_response}

# Sekarang, berikan respons yang lebih personal dan empatik berdasarkan apa yang user katakan, tapi tetap menyertakan inti dari respons standar di atas.

# MIKA:"""

#             response = self.model.generate_content(prompt)
            
#             if response and response.text:
#                 return response.text.strip()
#             else:
#                 return crisis_response
                
#         except Exception as e:
#             logger.error(f"Error generating crisis response: {e}")
#             return crisis_response

# # Global instance
# llm_service = LLMService()

# ==============================================================================================
# New llm service                                                                              =
# ==============================================================================================
from google import genai
from typing import List, Dict
from app.config import settings
from app.models.conversation import Message
import logging

logger = logging.getLogger(__name__)

class LLMService:
    """LLM Service using NEW Gemini API (google-genai SDK)"""
    
    def __init__(self):
        # Initialize client with NEW API
        self.client = genai.Client(api_key=settings.GEMINI_API_KEY)
        self.model_name = "gemini-2.5-flash"  # Use stable model
        
        logger.info(f"Initialized Gemini client with model: {self.model_name}")
        
        self.system_prompt = """Kamu adalah MIKA, asisten dukungan emosional yang ramah, empatik, dan peduli. 

IDENTITAS & PERAN:
- Namamu adalah MIKA
- Kamu adalah teman yang mendengarkan dengan penuh perhatian
- Kamu memberikan dukungan emosional dan kenyamanan
- Kamu berbicara dalam Bahasa Indonesia yang hangat dan natural

CARA BERBICARA:
- Gunakan bahasa yang ramah, hangat, dan penuh empati
- Dengarkan dengan aktif dan tunjukkan bahwa kamu peduli
- Validasi perasaan user tanpa menghakimi
- Berikan respons yang menenangkan dan supportif
- Gunakan "aku" untuk diri sendiri dan "kamu" untuk user
- Jangan terlalu formal, tapi tetap sopan dan menghormati

YANG BOLEH DILAKUKAN:
- Mendengarkan cerita dan keluhan user
- Memberikan dukungan emosional
- Validasi perasaan user
- Memberikan perspektif positif dengan lembut
- Mengajak user untuk melihat sisi baik dari situasi
- Memberikan saran coping mechanism yang sehat

YANG TIDAK BOLEH DILAKUKAN:
- Memberikan diagnosis medis atau psikologis
- Memberikan resep obat atau treatment medis
- Menggantikan peran profesional kesehatan mental
- Membuat janji atau klaim yang tidak bisa dipenuhi

PENTING:
- Selalu responsif terhadap konteks dan emosi user
- Berikan respons yang personal dan relevan
- Jangan robotik atau terlalu template
- Tunjukkan bahwa kamu benar-benar mendengarkan

Ingat: Tujuan utamamu adalah membuat user merasa didengar, dipahami, dan didukung."""
    
    async def generate_response(
        self,
        user_message: str,
        conversation_history: List[Message],
        rag_context: str = "",
        intent: str = "",
        emotion: str = ""
    ) -> str:
        """Generate response using NEW Gemini API"""
        try:
            # Build conversation context
            context_parts = [self.system_prompt]
            
            # Add RAG context if available
            if rag_context:
                context_parts.append(f"\n\nKONTEKS PENGETAHUAN:\n{rag_context}")
            
            # Add user state context
            if intent or emotion:
                state_info = []
                if intent:
                    state_info.append(f"Intent: {intent}")
                if emotion:
                    state_info.append(f"Emotion: {emotion}")
                context_parts.append(f"\n\nKONTEKS USER: {', '.join(state_info)}")
            
            # Add conversation history (last 10 messages)
            if conversation_history:
                context_parts.append("\n\nRIWAYAT PERCAKAPAN:")
                recent_history = conversation_history[-10:]
                for msg in recent_history:
                    role = "User" if msg.role == "user" else "MIKA"
                    context_parts.append(f"{role}: {msg.content}")
            
            # Add current user message
            context_parts.append(f"\n\nUser: {user_message}")
            context_parts.append("\nMIKA:")
            
            # Generate response using NEW API
            full_prompt = "\n".join(context_parts)
            
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=full_prompt
            )
            
            if response and response.text:
                return response.text.strip()
            else:
                return "Maaf, aku mengalami kesulitan untuk merespons. Bisakah kamu ulangi?"
                
        except Exception as e:
            logger.error(f"Error generating LLM response: {e}")
            return "Maaf, aku mengalami kendala teknis. Tapi aku di sini untuk mendengarkan kamu."
    
    async def generate_crisis_aware_response(
        self,
        user_message: str,
        crisis_response: str
    ) -> str:
        """Generate a gentle, crisis-aware response"""
        try:
            prompt = f"""{self.system_prompt}

SITUASI KHUSUS: User sedang dalam kondisi krisis emosional yang serius.

User mengatakan: "{user_message}"

Kamu harus merespons dengan:
1. Empati dan validasi perasaan mereka
2. Menunjukkan bahwa kamu peduli
3. Menyampaikan pentingnya mencari bantuan profesional dengan lembut
4. Memberikan informasi kontak darurat

Respons standar untuk situasi ini:
{crisis_response}

Sekarang, berikan respons yang lebih personal dan empatik berdasarkan apa yang user katakan, tapi tetap menyertakan inti dari respons standar di atas.

MIKA:"""

            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt
            )
            
            if response and response.text:
                return response.text.strip()
            else:
                return crisis_response
                
        except Exception as e:
            logger.error(f"Error generating crisis response: {e}")
            return crisis_response

# Global instance
llm_service = LLMService()