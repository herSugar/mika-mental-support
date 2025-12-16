from typing import Dict, Tuple
from app.utils.text_processing import preprocess_text, detect_question
import logging

logger = logging.getLogger(__name__)

class NLPService:
    def __init__(self):
        self.intent_patterns = {
            'greeting': ['hai', 'halo', 'hi', 'hello', 'selamat pagi', 'selamat siang', 
                        'selamat sore', 'selamat malam', 'apa kabar', 'hei'],
            'goodbye': ['bye', 'dadah', 'sampai jumpa', 'selamat tinggal', 'permisi'],
            'gratitude': ['terima kasih', 'makasih', 'thanks', 'thank you', 'terimakasih'],
            'complaint': ['lelah', 'capek', 'bosan', 'kesal', 'marah', 'jengkel', 
                         'menyebalkan', 'mengesalkan', 'susah', 'sulit'],
            'seeking_support': ['tolong', 'bantu', 'bingung', 'tidak tahu', 'gimana', 
                               'bagaimana', 'advice', 'saran'],
            'sharing_story': ['aku', 'saya', 'tadi', 'kemarin', 'hari ini', 'terjadi', 
                            'cerita', 'kejadian'],
            'question': []
        }
        
        self.emotion_patterns = {
            'happy': ['senang', 'bahagia', 'gembira', 'suka', 'excited', 'happy', 
                     'bagus', 'mantap', 'keren'],
            'sad': ['sedih', 'down', 'bad mood', 'murung', 'galau', 'kecewa', 
                   'disappointed'],
            'angry': ['marah', 'kesal', 'jengkel', 'benci', 'hate', 'angry', 
                     'annoyed', 'menyebalkan'],
            'anxious': ['cemas', 'khawatir', 'takut', 'was was', 'nervous', 'worried', 
                       'anxiety', 'stress', 'stres'],
            'tired': ['lelah', 'capek', 'exhausted', 'tired', 'burnout', 'kelelahan'],
            'confused': ['bingung', 'confused', 'tidak tahu', 'gak tau', 'tidak mengerti'],
            'lonely': ['kesepian', 'sendiri', 'sepi', 'lonely', 'alone', 'terisolasi'],
            'hopeful': ['harap', 'hope', 'optimis', 'yakin', 'percaya', 'semangat']
        }
    
    def classify_intent(self, text: str) -> str:
        text_lower = preprocess_text(text).lower()
        if detect_question(text):
            return 'question'
        
        intent_scores = {}
        for intent, keywords in self.intent_patterns.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            if score > 0:
                intent_scores[intent] = score
        
        if intent_scores:
            return max(intent_scores.items(), key=lambda x: x[1])[0]
        return 'general'
    
    def analyze_emotion(self, text: str) -> Tuple[str, float]:
        text_lower = preprocess_text(text).lower()
        emotion_scores = {}
        
        for emotion, keywords in self.emotion_patterns.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            if score > 0:
                emotion_scores[emotion] = score
        
        if not emotion_scores:
            return 'neutral', 0.5
        
        max_emotion = max(emotion_scores.items(), key=lambda x: x[1])
        emotion = max_emotion[0]
        total_keywords = sum(emotion_scores.values())
        confidence = min(max_emotion[1] / max(total_keywords, 1), 1.0)
        
        return emotion, confidence
    
    def process_message(self, text: str) -> Dict:
        intent = self.classify_intent(text)
        emotion, confidence = self.analyze_emotion(text)
        
        result = {
            'intent': intent,
            'emotion': emotion,
            'emotion_confidence': confidence,
            'is_question': detect_question(text)
        }
        
        logger.info(f"NLP Analysis: {result}")
        return result

nlp_service = NLPService()