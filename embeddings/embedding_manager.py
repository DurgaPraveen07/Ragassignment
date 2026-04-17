"""
Embedding Generation and Management

Generates embeddings using SentenceTransformers and manages storage in vector DB.

Usage:
    embedder = EmbeddingManager(vector_backend='chromadb')
    
    # Add documents with auto-generated embeddings
    results = embedder.add_book_documents([
        {'id': '1', 'title': 'Book 1', 'description': 'Text...'},
        {'id': '2', 'title': 'Book 2', 'description': 'Text...'}
    ])
    
    # Search for similar documents
    results = embedder.search(query="mystery thriller", top_k=5)
"""

import logging
from typing import List, Dict, Optional, Any, Tuple
import numpy as np
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class EmbeddingManager:
    """
    Manages embedding generation and vector DB storage.
    
    Features:
    - Auto-loads SentenceTransformers model
    - Generates embeddings for text
    - Stores in ChromaDB or FAISS
    - Semantic search
    """
    
    def __init__(
        self,
        model_name: str = 'all-MiniLM-L6-v2',
        vector_backend: str = 'chromadb',
        persist_dir: str = './chromadb_data',
        embedding_dim: int = 384,
        device: str = 'cpu'
    ):
        """
        Initialize EmbeddingManager.
        
        Args:
            model_name: HuggingFace model ID (default: all-MiniLM-L6-v2)
                - all-MiniLM-L6-v2: 384 dim, fast, good quality
                - all-mpnet-base-v2: 768 dim, slower, better quality
                - all-distilroberta-v1: 768 dim, balanced
            vector_backend: 'chromadb' or 'faiss'
            persist_dir: Directory for vector DB persistence
            embedding_dim: Expected embedding dimension
            device: 'cpu' or 'cuda'
        """
        self.model_name = model_name
        self.vector_backend = vector_backend
        self.device = device
        self.embedding_dim = embedding_dim
        
        # Initialize SentenceTransformer
        try:
            from sentence_transformers import SentenceTransformer
            self.model = SentenceTransformer(model_name, device=device)
            logger.info(f"Loaded model: {model_name}")
        except ImportError:
            raise ImportError(
                "sentence-transformers not installed. "
                "Run: pip install sentence-transformers"
            )
        
        # Initialize vector store
        from vector_db.vector_store import VectorStore
        self.vector_store = VectorStore(
            backend=vector_backend,
            embedding_dim=embedding_dim,
            persist_dir=persist_dir
        )
        logger.info(f"Initialized VectorStore with backend: {vector_backend}")
    
    def generate_embedding(self, text: str) -> List[float]:
        """
        Generate embedding for a single text.
        
        Args:
            text: Text to embed
            
        Returns:
            Embedding vector as list of floats
        """
        if not text or len(text.strip()) == 0:
            logger.warning("Empty text provided for embedding")
            return None
        
        try:
            embedding = self.model.encode(
                text,
                convert_to_numpy=False,
                show_progress_bar=False
            )
            
            # Convert to list for storage
            return embedding.tolist() if hasattr(embedding, 'tolist') else embedding
        
        except Exception as e:
            logger.error(f"Error generating embedding: {e}")
            return None
    
    def generate_embeddings_batch(
        self,
        texts: List[str],
        batch_size: int = 32,
        show_progress: bool = True
    ) -> List[List[float]]:
        """
        Generate embeddings for multiple texts efficiently.
        
        Args:
            texts: List of texts to embed
            batch_size: Batch size for encoding
            show_progress: Show progress bar
            
        Returns:
            List of embedding vectors
        """
        if not texts:
            logger.warning("Empty text list provided")
            return []
        
        try:
            embeddings = self.model.encode(
                texts,
                batch_size=batch_size,
                convert_to_numpy=False,
                show_progress_bar=show_progress
            )
            
            # Convert to list format
            if hasattr(embeddings, 'tolist'):
                return embeddings.tolist()
            else:
                return [e.tolist() if hasattr(e, 'tolist') else e for e in embeddings]
        
        except Exception as e:
            logger.error(f"Error generating batch embeddings: {e}")
            return []
    
    def add_book_documents(
        self,
        documents: List[Dict[str, Any]],
        use_description: bool = True,
        collection_name: str = "books"
    ) -> Dict[str, Any]:
        """
        Add book documents with auto-generated embeddings.
        
        Args:
            documents: List of book dicts with:
                - id: unique ID
                - title: book title
                - description: book description (text to embed)
                - author: author name (optional)
                - summary: summary (optional)
                - genre: genre (optional)
                - rating: rating (optional)
            use_description: Use description for embedding (True) or summary (False)
            collection_name: Vector DB collection name
            
        Returns:
            Result dict with success status and added count
        """
        if not documents:
            logger.warning("No documents to add")
            return {'success': False, 'error': 'No documents provided'}
        
        try:
            # Prepare texts for embedding
            texts_to_embed = []
            doc_ids = []
            doc_data = []
            
            for doc in documents:
                doc_id = doc.get('id', str(len(doc_ids)))
                
                # Choose text to embed
                if use_description:
                    text = doc.get('description', '')
                else:
                    text = doc.get('summary', doc.get('description', ''))
                
                if not text or len(text.strip()) < 10:
                    logger.warning(f"Document {doc_id} has no valid text for embedding")
                    continue
                
                texts_to_embed.append(text)
                doc_ids.append(doc_id)
                doc_data.append(doc)
            
            if not texts_to_embed:
                logger.error("No valid texts to embed")
                return {'success': False, 'error': 'No valid texts'}
            
            logger.info(f"Generating embeddings for {len(texts_to_embed)} documents...")
            
            # Generate embeddings
            embeddings = self.generate_embeddings_batch(texts_to_embed, show_progress=True)
            
            if not embeddings:
                logger.error("Failed to generate embeddings")
                return {'success': False, 'error': 'Embedding generation failed'}
            
            # Prepare documents for vector store
            vector_docs = []
            for i, (doc_id, embedding, doc) in enumerate(zip(doc_ids, embeddings, doc_data)):
                vector_doc = {
                    'id': doc_id,
                    'text': texts_to_embed[i],
                    'embedding': embedding,
                    'metadata': {
                        'title': doc.get('title', 'Unknown'),
                        'author': doc.get('author', 'Unknown'),
                        'genre': doc.get('genre', 'Unknown'),
                        'rating': str(doc.get('rating', 'N/A')),
                        'source_id': doc_id
                    }
                }
                vector_docs.append(vector_doc)
            
            # Add to vector store
            result = self.vector_store.add_documents(
                vector_docs,
                collection_name=collection_name
            )
            
            if result.get('success'):
                logger.info(f"Successfully added {result['count']} documents with embeddings")
            else:
                logger.error(f"Error adding documents: {result.get('error')}")
            
            return result
        
        except Exception as e:
            logger.error(f"Error in add_book_documents: {e}")
            return {'success': False, 'error': str(e)}
    
    def search(
        self,
        query: str,
        top_k: int = 5,
        collection_name: str = "books"
    ) -> List[Dict[str, Any]]:
        """
        Search for similar documents using semantic search.
        
        Args:
            query: Query text
            top_k: Number of results to return
            collection_name: Vector DB collection name
            
        Returns:
            List of similar documents with metadata and distances
        """
        if not query or len(query.strip()) < 2:
            logger.warning("Query too short")
            return []
        
        try:
            logger.info(f"Searching for: '{query}'")
            
            # For ChromaDB, pass query as text
            if self.vector_backend == 'chromadb':
                results = self.vector_store.search_similar(
                    query,
                    top_k=top_k,
                    collection_name=collection_name
                )
            else:
                # For FAISS, generate embedding first
                query_embedding = self.generate_embedding(query)
                if query_embedding is None:
                    logger.error("Failed to generate query embedding")
                    return []
                
                results = self.vector_store.search_similar(
                    query_embedding,
                    top_k=top_k
                )
            
            logger.info(f"Found {len(results)} results")
            return results
        
        except Exception as e:
            logger.error(f"Error searching: {e}")
            return []
    
    def search_with_scores(
        self,
        query: str,
        top_k: int = 5,
        collection_name: str = "books"
    ) -> List[Tuple[str, Dict, float]]:
        """
        Search and return results with similarity scores (0-1 scale).
        
        Args:
            query: Query text
            top_k: Number of results
            collection_name: Collection name
            
        Returns:
            List of (doc_id, metadata, similarity_score) tuples
        """
        results = self.search(query, top_k, collection_name)
        
        # Convert distances to similarity scores
        scored_results = []
        for result in results:
            # Distance to similarity: similarity = 1 / (1 + distance)
            distance = result.get('distance', 0)
            similarity = 1.0 / (1.0 + distance) if distance is not None else 0.0
            
            scored_results.append((
                result['id'],
                result.get('metadata', {}),
                similarity
            ))
        
        return scored_results
    
    def delete_collection(self, collection_name: str = "books"):
        """Delete a collection."""
        try:
            self.vector_store.store.delete_collection(collection_name)
            logger.info(f"Deleted collection: {collection_name}")
        except Exception as e:
            logger.warning(f"Error deleting collection: {e}")
    
    def close(self):
        """Close resources."""
        try:
            self.vector_store.close()
            logger.info("EmbeddingManager closed")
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
    print("EmbeddingManager Example")
    print("=" * 60)
    
    # Example documents
    books = [
        {
            'id': '1',
            'title': 'The Mystery of the Hidden Library',
            'author': 'Jane Doe',
            'description': 'A gripping mystery novel where a young librarian discovers an ancient library hidden beneath her workplace and uncovers secrets that could change history.',
            'genre': 'Mystery',
            'rating': 4.5
        },
        {
            'id': '2',
            'title': 'Space Odyssey',
            'author': 'John Smith',
            'description': 'An epic science fiction adventure across distant galaxies where humanity encounters alien civilizations and must decide the fate of the universe.',
            'genre': 'Science Fiction',
            'rating': 4.7
        },
        {
            'id': '3',
            'title': 'The Heart\'s Journey',
            'author': 'Sarah Johnson',
            'description': 'A touching romance story about two souls from different worlds who find love against all odds and learn what it truly means to belong.',
            'genre': 'Romance',
            'rating': 4.2
        }
    ]
    
    print("\n1. Initializing EmbeddingManager...")
    with EmbeddingManager(vector_backend='chromadb') as manager:
        print("✓ Manager initialized")
        
        print("\n2. Adding books with embeddings...")
        result = manager.add_book_documents(books)
        print(f"✓ Added {result['count']} books")
        
        print("\n3. Searching for mystery books...")
        results = manager.search("detective mystery novel", top_k=2)
        for doc in results:
            print(f"  - {doc['metadata'].get('title')}")
            print(f"    Distance: {doc['distance']:.4f}")
        
        print("\n4. Searching for science fiction...")
        results = manager.search("aliens and space exploration", top_k=2)
        for doc in results:
            print(f"  - {doc['metadata'].get('title')}")
            print(f"    Distance: {doc['distance']:.4f}")
    
    print("\n✓ Example complete!")
