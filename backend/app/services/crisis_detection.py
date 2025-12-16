from typing import Tuple
from app.config import settings
from app.utils.text_processing import preprocess_text
import logging

logger = logging.getLogger(__name__)

class CrisisDetection:
    """Detect crisis situations from user messages"""
    
    def __init__(self):
        self.crisis_keywords = settings.CRISIS_KEYWORDS
        
    def detect(self, text: str) -> Tuple[bool, str]:
        """
        Detect if message contains crisis indicators
        Returns: (is_crisis, matched_keyword)
        """
        text_lower = text.lower()
        text_processed = preprocess_text(text_lower)
        
        for keyword in self.crisis_keywords:
            # Check in original text
            if keyword in text_lower:
                logger.warning(f"Crisis keyword detected: {keyword}")
                return True, keyword
            
            # Check in processed text
            if keyword in text_processed:
                logger.warning(f"Crisis keyword detected (processed): {keyword}")
                return True, keyword
        
        return False, ""
    
    def get_crisis_response(self) -> str:
        """Get appropriate crisis response"""
        response = """Saya mendengar bahwa kamu sedang mengalami masa yang sangat sulit. Perasaan yang kamu rasakan sangat berat, dan saya ingin kamu tahu bahwa kamu tidak sendirian.

Namun, saya ingin mengingatkan bahwa saya adalah AI dan tidak dapat memberikan bantuan darurat yang kamu butuhkan saat ini. 

Saya sangat menyarankan kamu untuk:

1. **Hubungi orang terdekat** - Keluarga, teman, atau orang yang kamu percaya
2. **Konsultasi dengan profesional** - Psikolog atau psikiater yang dapat memberikan bantuan yang tepat
3. **Hotline Darurat**:
   - **119 ext 8** - Layanan kesehatan mental 24 jam
   - **021-500-454** - Jakarta Crisis Center
   - **0811-1114-336** - LSM Jangan Bunuh Diri

Hidupmu sangat berharga. Ada banyak orang yang peduli dan profesional yang siap membantu kamu melewati masa sulit ini. Tolong jangan ragu untuk mencari bantuan."""

        return response

# Global instance
crisis_detector = CrisisDetection()