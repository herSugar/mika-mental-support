from typing import List, Dict
from app.database.vector_db import vector_db
import logging

logger = logging.getLogger(__name__)

class RAGService:
    def __init__(self):
        self.vector_db = vector_db
    
    async def retrieve_context(self, query: str, n_results: int = 3) -> str:
        try:
            results = await self.vector_db.query(query, n_results=n_results)
            if not results:
                logger.info("No relevant context found in knowledge base")
                return ""
            
            context_parts = []
            for i, result in enumerate(results, 1):
                content = result.get('content', '')
                metadata = result.get('metadata', {})
                source = metadata.get('source', 'unknown')
                context_parts.append(f"[Context {i} from {source}]:\n{content}")
            
            context = "\n\n".join(context_parts)
            logger.info(f"Retrieved {len(results)} context chunks for query")
            return context
        except Exception as e:
            logger.error(f"Error retrieving context: {e}")
            return ""
    
    async def is_context_relevant(self, query: str) -> bool:
        question_indicators = [
            'apa', 'kenapa', 'mengapa', 'bagaimana', 'kapan',
            'dimana', 'siapa', 'berapa', 'apakah', 'bisakah', '?'
        ]
        query_lower = query.lower()
        for indicator in question_indicators:
            if indicator in query_lower:
                return True
        
        info_seeking = ['jelaskan', 'ceritakan', 'informasi', 'tahu', 'mengerti']
        for word in info_seeking:
            if word in query_lower:
                return True
        return False
    
    async def get_augmented_context(self, query: str, user_emotion: str = None) -> str:
        if not await self.is_context_relevant(query):
            return ""
        context = await self.retrieve_context(query, n_results=3)
        return context

rag_service = RAGService()