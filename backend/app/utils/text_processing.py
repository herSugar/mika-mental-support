import re
import string
from typing import List
import logging

logger = logging.getLogger(__name__)

# Download NLTK data if needed
try:
    import nltk
    try:
        nltk.data.find('tokenizers/punkt')
    except LookupError:
        nltk.download('punkt', quiet=True)
        nltk.download('stopwords', quiet=True)
except Exception as e:
    logger.warning(f"NLTK setup warning: {e}")

def preprocess_text(text: str) -> str:
    """Preprocess text for NLP tasks"""
    # Convert to lowercase
    text = text.lower()
    
    # Remove extra whitespace
    text = ' '.join(text.split())
    
    # Remove URLs
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
    
    # Remove mentions and hashtags (social media style)
    text = re.sub(r'@\w+|#\w+', '', text)
    
    # Remove punctuation (but keep meaningful ones for emotion detection)
    # Keep: . ! ?
    text = re.sub(r'[^\w\s.!?]', '', text)
    
    return text.strip()

def clean_text_for_analysis(text: str) -> str:
    """Clean text more aggressively for analysis"""
    text = preprocess_text(text)
    
    # Remove all punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    return text.strip()

def extract_keywords(text: str, top_n: int = 5) -> List[str]:
    """Extract keywords from text"""
    text = clean_text_for_analysis(text)
    words = text.split()
    
    # Simple frequency-based keyword extraction
    word_freq = {}
    for word in words:
        if len(word) > 3:  # Filter short words
            word_freq[word] = word_freq.get(word, 0) + 1
    
    # Sort by frequency
    sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
    
    return [word for word, freq in sorted_words[:top_n]]

def detect_question(text: str) -> bool:
    """Detect if text is a question"""
    question_words = ['apa', 'kenapa', 'mengapa', 'bagaimana', 'kapan', 
                     'dimana', 'siapa', 'berapa', 'apakah', 'bisakah']
    
    text_lower = text.lower()
    
    # Check for question mark
    if '?' in text:
        return True
    
    # Check for question words at the beginning
    for word in question_words:
        if text_lower.startswith(word):
            return True
    
    return False

def split_into_sentences(text: str) -> List[str]:
    """Split text into sentences"""
    try:
        from nltk.tokenize import sent_tokenize
        return sent_tokenize(text)
    except:
        # Fallback to simple split
        return re.split(r'[.!?]+', text)