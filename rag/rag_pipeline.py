"""
RAG Pipeline - Retrieval-Augmented Generation

Combines vector similarity search with LLM to generate contextual answers.

Usage:
    rag = RAGPipeline(lm_studio_url='http://localhost:1234/v1')
    
    # Add documents
    rag.add_documents(books)
    
    # Query
    answer = rag.query("What books are about mysteries?")
    # Returns: {"answer": "...", "sources": [...], "context": "..."}
"""

import logging
from typing import Dict, List, Optional, Any, Tuple
import json
from datetime import datetime

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class RAGPipeline:
    """
    RAG (Retrieval-Augmented Generation) Pipeline.
    
    Combines:
    1. Vector DB search (retrieval)
    2. LLM inference (generation)
    3. Context construction
    4. Source citation
    """
    
    def __init__(
        self,
        lm_studio_url: str = 'http://localhost:1234/v1',
        model_name: str = 'local-model',
        api_key: str = 'not-needed',
        embedding_backend: str = 'chromadb',
        embedding_model: str = 'all-MiniLM-L6-v2',
        top_k: int = 5,
        temperature: float = 0.7,
        max_tokens: int = 512
    ):
        """
        Initialize RAG Pipeline.
        
        Args:
            lm_studio_url: LM Studio API endpoint
            model_name: Model identifier for LM Studio
            api_key: API key (can be dummy for local LM Studio)
            embedding_backend: 'chromadb' or 'faiss'
            embedding_model: SentenceTransformer model
            top_k: Number of documents to retrieve
            temperature: LLM temperature
            max_tokens: Max response length
        """
        self.lm_studio_url = lm_studio_url
        self.model_name = model_name
        self.top_k = top_k
        self.temperature = temperature
        self.max_tokens = max_tokens
        
        # Initialize OpenAI client for LM Studio
        try:
            from openai import OpenAI
            self.llm_client = OpenAI(
                base_url=lm_studio_url,
                api_key=api_key
            )
            logger.info(f"LLM client initialized: {lm_studio_url}")
        except ImportError:
            raise ImportError(
                "openai not installed. Run: pip install openai>=1.0.0"
            )
        
        # Initialize embedding manager
        from embeddings.embedding_manager import EmbeddingManager
        self.embedder = EmbeddingManager(
            model_name=embedding_model,
            vector_backend=embedding_backend
        )
        logger.info(f"Embedding manager initialized: {embedding_model}")
    
    def _validate_lm_connection(self) -> bool:
        """Test connection to LM Studio."""
        try:
            models = self.llm_client.models.list()
            logger.info("LM Studio connection successful")
            return True
        except Exception as e:
            logger.error(f"LM Studio connection failed: {e}")
            return False
    
    def add_documents(
        self,
        documents: List[Dict[str, Any]],
        collection_name: str = "books"
    ) -> Dict[str, Any]:
        """
        Add documents to RAG pipeline.
        
        Args:
            documents: List of document dicts with text/description
            collection_name: Collection name
            
        Returns:
            Result dict with count and status
        """
        logger.info(f"Adding {len(documents)} documents to RAG pipeline...")
        result = self.embedder.add_book_documents(
            documents,
            collection_name=collection_name
        )
        return result
    
    def _construct_context(
        self,
        retrieved_docs: List[Dict[str, Any]]
    ) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Construct context string from retrieved documents.
        
        Args:
            retrieved_docs: List of retrieved documents
            
        Returns:
            Tuple of (context_string, sources_list)
        """
        context_parts = []
        sources = []
        
        for i, doc in enumerate(retrieved_docs, 1):
            metadata = doc.get('metadata', {})
            text = doc.get('text', '')
            
            # Create context part
            context_part = f"""
Source {i}: {metadata.get('title', 'Unknown Title')}
Author: {metadata.get('author', 'Unknown')}
Genre: {metadata.get('genre', 'Unknown')}
Content: {text[:500]}...  (truncated)
"""
            context_parts.append(context_part)
            
            # Track source
            sources.append({
                'id': doc['id'],
                'title': metadata.get('title', 'Unknown'),
                'author': metadata.get('author', 'Unknown'),
                'genre': metadata.get('genre', 'Unknown'),
                'relevance': 1.0 - (doc.get('distance', 0) / 10.0)  # Convert distance to relevance
            })
        
        context = "\n".join(context_parts)
        return context, sources
    
    def _generate_answer(
        self,
        query: str,
        context: str
    ) -> Optional[str]:
        """
        Generate answer using LLM with context.
        
        Args:
            query: User query
            context: Retrieved context
            
        Returns:
            Generated answer or None on error
        """
        prompt = f"""You are a helpful assistant that answers questions about books using provided context.

CONTEXT:
{context}

QUESTION: {query}

ANSWER (be concise, cite sources where relevant):"""
        
        try:
            logger.info("Generating answer with LLM...")
            response = self.llm_client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {
                        'role': 'user',
                        'content': prompt
                    }
                ],
                temperature=self.temperature,
                max_tokens=self.max_tokens,
                stream=False
            )
            
            answer = response.choices[0].message.content.strip()
            logger.info("Answer generated successfully")
            return answer
        
        except Exception as e:
            logger.error(f"Error generating answer: {e}")
            return None
    
    def query(
        self,
        query: str,
        collection_name: str = "books",
        include_context: bool = True
    ) -> Dict[str, Any]:
        """
        Query the RAG pipeline.
        
        Args:
            query: User question
            collection_name: Vector DB collection
            include_context: Include retrieved context in response
            
        Returns:
            Dict with answer, sources, context, and metadata
        """
        if not query or len(query.strip()) < 2:
            return {
                'success': False,
                'error': 'Query too short',
                'answer': None,
                'sources': []
            }
        
        try:
            logger.info(f"RAG Query: {query}")
            
            # Step 1: Retrieve similar documents
            logger.debug("Step 1: Retrieving similar documents...")
            retrieved_docs = self.embedder.search(
                query,
                top_k=self.top_k,
                collection_name=collection_name
            )
            
            if not retrieved_docs:
                logger.warning("No documents retrieved")
                return {
                    'success': False,
                    'error': 'No relevant documents found',
                    'answer': None,
                    'sources': []
                }
            
            # Step 2: Construct context
            logger.debug("Step 2: Constructing context...")
            context, sources = self._construct_context(retrieved_docs)
            
            # Step 3: Generate answer
            logger.debug("Step 3: Generating answer...")
            answer = self._generate_answer(query, context)
            
            if answer is None:
                return {
                    'success': False,
                    'error': 'Failed to generate answer',
                    'answer': None,
                    'sources': sources
                }
            
            # Step 4: Construct response
            response = {
                'success': True,
                'query': query,
                'answer': answer,
                'sources': sources,
                'context': context if include_context else None,
                'retrieved_count': len(retrieved_docs),
                'timestamp': datetime.now().isoformat()
            }
            
            logger.info(f"RAG response generated - {len(sources)} sources")
            return response
        
        except Exception as e:
            logger.error(f"Error in query: {e}")
            return {
                'success': False,
                'error': str(e),
                'answer': None,
                'sources': []
            }
    
    def query_batch(
        self,
        queries: List[str],
        collection_name: str = "books"
    ) -> List[Dict[str, Any]]:
        """
        Process multiple queries.
        
        Args:
            queries: List of queries
            collection_name: Collection name
            
        Returns:
            List of response dicts
        """
        responses = []
        for i, query in enumerate(queries, 1):
            logger.info(f"Processing query {i}/{len(queries)}")
            response = self.query(query, collection_name)
            responses.append(response)
        
        return responses
    
    def close(self):
        """Close resources."""
        try:
            self.embedder.close()
            logger.info("RAG Pipeline closed")
        except Exception as e:
            logger.warning(f"Error closing: {e}")
    
    def __enter__(self):
        """Context manager entry."""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()


# Example usage
if __name__ == '__main__':
    print("RAG Pipeline Example")
    print("=" * 60)
    
    # Example books
    books = [
        {
            'id': '1',
            'title': 'The Mystery of the Hidden Library',
            'author': 'Jane Doe',
            'description': 'A gripping mystery about a librarian discovering ancient secrets.',
            'genre': 'Mystery',
            'rating': 4.5
        },
        {
            'id': '2',
            'title': 'Space Odyssey',
            'author': 'John Smith',
            'description': 'Epic science fiction adventure across galaxies with alien encounters.',
            'genre': 'Science Fiction',
            'rating': 4.7
        },
        {
            'id': '3',
            'title': 'The Heart\'s Journey',
            'author': 'Sarah Johnson',
            'description': 'A touching romance between two souls from different worlds.',
            'genre': 'Romance',
            'rating': 4.2
        }
    ]
    
    print("\n1. Initializing RAG Pipeline...")
    pipeline = RAGPipeline()
    
    if not pipeline._validate_lm_connection():
        print("ERROR: Cannot connect to LM Studio")
        print("Make sure LM Studio is running at http://localhost:1234")
        exit(1)
    
    print("✓ LM Studio connected")
    
    print("\n2. Adding documents...")
    result = pipeline.add_documents(books)
    print(f"✓ Added {result['count']} documents")
    
    print("\n3. Querying RAG Pipeline...")
    
    # Query 1
    response = pipeline.query("What mystery books are available?")
    print(f"\nQuery: {response['query']}")
    print(f"Answer: {response['answer']}")
    print(f"Sources: {len(response['sources'])} documents")
    
    # Query 2
    response = pipeline.query("Tell me about science fiction books")
    print(f"\nQuery: {response['query']}")
    print(f"Answer: {response['answer']}")
    
    pipeline.close()
    print("\n✓ Example complete!")
