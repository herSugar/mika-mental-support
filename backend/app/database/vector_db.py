import chromadb
from chromadb.config import Settings as ChromaSettings
from langchain_community.document_loaders import PyPDFLoader
try:
    from langchain_text_splitters import RecursiveCharacterTextSplitter
except ImportError:
    from langchain.text_splitter import RecursiveCharacterTextSplitter
from app.config import settings
import logging
import os
from typing import List, Dict

logger = logging.getLogger(__name__)

class VectorDB:
    def __init__(self):
        self.client = None
        self.collection = None
        self.initialized = False

    async def initialize(self):
        """Initialize ChromaDB and load PDF documents"""
        if self.initialized:
            return
        
        try:
            # Initialize ChromaDB client
            self.client = chromadb.PersistentClient(
                path=str(settings.CHROMA_DIR),
                settings=ChromaSettings(
                    anonymized_telemetry=False,
                    allow_reset=True
                )
            )
            
            # Create or get collection
            self.collection = self.client.get_or_create_collection(
                name="mika_knowledge_base",
                metadata={"hnsw:space": "cosine"}
            )
            
            # Load PDFs if collection is empty
            if self.collection.count() == 0:
                await self.load_pdfs()
            
            self.initialized = True
            logger.info(f"Vector DB initialized with {self.collection.count()} documents")
            
        except Exception as e:
            logger.error(f"Failed to initialize Vector DB: {e}")
            raise

    async def load_pdfs(self):
        """Load and process PDF documents"""
        try:
            pdf_files = list(settings.PDF_DIR.glob("*.pdf"))
            
            if not pdf_files:
                logger.warning(f"No PDF files found in {settings.PDF_DIR}")
                return
            
            all_documents = []
            all_metadatas = []
            all_ids = []
            
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200,
                length_function=len,
            )
            
            for pdf_file in pdf_files:
                logger.info(f"Loading PDF: {pdf_file.name}")
                
                # Load PDF
                loader = PyPDFLoader(str(pdf_file))
                pages = loader.load()
                
                # Split into chunks
                chunks = text_splitter.split_documents(pages)
                
                for i, chunk in enumerate(chunks):
                    all_documents.append(chunk.page_content)
                    all_metadatas.append({
                        "source": pdf_file.name,
                        "page": chunk.metadata.get("page", 0),
                        "chunk_id": i
                    })
                    all_ids.append(f"{pdf_file.stem}_chunk_{i}")
            
            # Add to collection
            if all_documents:
                self.collection.add(
                    documents=all_documents,
                    metadatas=all_metadatas,
                    ids=all_ids
                )
                logger.info(f"Loaded {len(all_documents)} document chunks from {len(pdf_files)} PDFs")
            
        except Exception as e:
            logger.error(f"Failed to load PDFs: {e}")
            raise

    async def query(self, query_text: str, n_results: int = 3) -> List[Dict]:
        """Query the vector database"""
        if not self.initialized:
            await self.initialize()
        
        try:
            results = self.collection.query(
                query_texts=[query_text],
                n_results=n_results
            )
            
            # Format results
            formatted_results = []
            if results and results['documents']:
                for i, doc in enumerate(results['documents'][0]):
                    formatted_results.append({
                        "content": doc,
                        "metadata": results['metadatas'][0][i] if results['metadatas'] else {},
                        "distance": results['distances'][0][i] if results['distances'] else 0
                    })
            
            return formatted_results
            
        except Exception as e:
            logger.error(f"Failed to query Vector DB: {e}")
            return []

    async def close(self):
        """Close the vector database connection"""
        if self.client:
            self.client = None
            self.collection = None
            self.initialized = False
            logger.info("Vector DB connection closed")

# Global instance
vector_db = VectorDB()