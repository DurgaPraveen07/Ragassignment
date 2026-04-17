"""
Vector Database Management Module

Handles initialization and operations for ChromaDB or FAISS vector stores.
Supports both ChromaDB (recommended for development) and FAISS (production).

Usage:
    # ChromaDB
    vector_db = VectorStore(backend='chromadb')
    vector_db.add_documents([doc1, doc2, doc3])
    results = vector_db.search_similar(query, top_k=5)
    
    # FAISS
    vector_db = VectorStore(backend='faiss')
    vector_db.add_documents([doc1, doc2, doc3])
    results = vector_db.search_similar(query, top_k=5)
"""

import logging
from typing import List, Dict, Optional, Tuple, Any
import json
from pathlib import Path
import numpy as np

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ChromaDBStore:
    """
    ChromaDB vector store implementation.
    
    Recommended for development and small to medium datasets.
    Persists to disk, supports flexible queries.
    """
    
    def __init__(self, persist_dir: str = './chromadb_data'):
        """
        Initialize ChromaDB store.
        
        Args:
            persist_dir: Directory to persist ChromaDB data
        """
        try:
            import chromadb
            from chromadb.config import Settings
        except ImportError:
            raise ImportError("chromadb not installed. Run: pip install chromadb")
        
        self.persist_dir = persist_dir
        Path(persist_dir).mkdir(exist_ok=True)
        
        # Initialize ChromaDB with persistence
        settings = Settings(
            chroma_db_impl="duckdb+parquet",
            persist_directory=persist_dir,
            anonymized_telemetry=False,
        )
        
        self.client = chromadb.Client(settings)
        self.collection = None
        logger.info(f"ChromaDB initialized with persist_dir: {persist_dir}")
    
    def get_or_create_collection(self, name: str = "books") -> Any:
        """Get or create a collection."""
        if self.collection is None or self.collection.name != name:
            self.collection = self.client.get_or_create_collection(
                name=name,
                metadata={"hnsw:space": "cosine"}
            )
            logger.info(f"ChromaDB collection '{name}' ready")
        return self.collection
    
    def add_documents(
        self,
        documents: List[Dict[str, Any]],
        collection_name: str = "books"
    ) -> Dict[str, Any]:
        """
        Add documents to ChromaDB.
        
        Args:
            documents: List of document dicts with:
                - id: unique identifier
                - text: document text
                - embedding: vector embedding (optional)
                - metadata: dict of metadata
            collection_name: Collection name
            
        Returns:
            Result dict with count and IDs added
        """
        collection = self.get_or_create_collection(collection_name)
        
        ids = []
        texts = []
        embeddings = []
        metadatas = []
        
        for doc in documents:
            ids.append(doc.get('id', str(len(ids))))
            texts.append(doc.get('text', ''))
            if 'embedding' in doc:
                embeddings.append(doc['embedding'])
            metadatas.append(doc.get('metadata', {}))
        
        try:
            if embeddings and len(embeddings) > 0:
                # Add with pre-computed embeddings
                collection.add(
                    ids=ids,
                    documents=texts,
                    embeddings=embeddings,
                    metadatas=metadatas
                )
            else:
                # Add without embeddings (ChromaDB will generate them)
                collection.add(
                    ids=ids,
                    documents=texts,
                    metadatas=metadatas
                )
            
            logger.info(f"Added {len(ids)} documents to '{collection_name}'")
            return {
                'success': True,
                'count': len(ids),
                'ids': ids
            }
        
        except Exception as e:
            logger.error(f"Error adding documents: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def search_similar(
        self,
        query: str,
        top_k: int = 5,
        collection_name: str = "books"
    ) -> List[Dict[str, Any]]:
        """
        Search for similar documents.
        
        Args:
            query: Query text
            top_k: Number of results to return
            collection_name: Collection name
            
        Returns:
            List of documents with similarity scores
        """
        collection = self.get_or_create_collection(collection_name)
        
        try:
            results = collection.query(
                query_texts=[query],
                n_results=top_k
            )
            
            # Format results
            documents = []
            if results and len(results['ids']) > 0:
                for i, doc_id in enumerate(results['ids'][0]):
                    doc = {
                        'id': doc_id,
                        'text': results['documents'][0][i],
                        'metadata': results['metadatas'][0][i] if results['metadatas'] else {},
                        'distance': results['distances'][0][i] if results['distances'] else 0
                    }
                    documents.append(doc)
            
            logger.info(f"Found {len(documents)} similar documents for query")
            return documents
        
        except Exception as e:
            logger.error(f"Error searching: {e}")
            return []
    
    def delete_collection(self, name: str = "books"):
        """Delete a collection."""
        try:
            self.client.delete_collection(name)
            logger.info(f"Deleted collection '{name}'")
        except Exception as e:
            logger.warning(f"Could not delete collection '{name}': {e}")
    
    def close(self):
        """Close ChromaDB connection."""
        try:
            self.client.persist()
            logger.info("ChromaDB persisted and closed")
        except Exception as e:
            logger.warning(f"Error closing ChromaDB: {e}")


class FAISSStore:
    """
    FAISS vector store implementation.
    
    Recommended for production with large datasets.
    Fast approximate nearest neighbor search.
    """
    
    def __init__(self, embedding_dim: int = 384, index_dir: str = './faiss_data'):
        """
        Initialize FAISS store.
        
        Args:
            embedding_dim: Embedding dimension (default 384 for sentence-transformers)
            index_dir: Directory to save FAISS index
        """
        try:
            import faiss
        except ImportError:
            raise ImportError("faiss not installed. Run: pip install faiss-cpu")
        
        self.faiss = faiss
        self.embedding_dim = embedding_dim
        self.index_dir = index_dir
        Path(index_dir).mkdir(exist_ok=True)
        
        # Create FAISS index
        self.index = faiss.IndexFlatL2(embedding_dim)
        self.id_map = {}  # Map FAISS index to document ID
        self.documents = {}  # Store document text by ID
        
        logger.info(f"FAISS initialized with embedding_dim: {embedding_dim}")
    
    def add_documents(
        self,
        documents: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Add documents to FAISS.
        
        Args:
            documents: List of document dicts with id, text, embedding, metadata
            
        Returns:
            Result dict with count and IDs added
        """
        ids = []
        embeddings = []
        
        for doc in documents:
            doc_id = doc.get('id', str(len(self.documents)))
            embedding = doc.get('embedding')
            
            if embedding is None:
                logger.warning(f"Document {doc_id} missing embedding, skipping")
                continue
            
            ids.append(doc_id)
            embeddings.append(embedding)
            
            # Store document info
            self.documents[doc_id] = {
                'text': doc.get('text', ''),
                'metadata': doc.get('metadata', {})
            }
        
        if not embeddings:
            logger.warning("No documents with embeddings to add")
            return {'success': False, 'error': 'No embeddings provided'}
        
        try:
            embeddings_array = np.array(embeddings, dtype=np.float32)
            
            # Add to FAISS
            self.index.add(embeddings_array)
            
            # Update ID map
            for i, doc_id in enumerate(ids):
                self.id_map[len(self.id_map)] = doc_id
            
            logger.info(f"Added {len(ids)} documents to FAISS")
            return {
                'success': True,
                'count': len(ids),
                'ids': ids
            }
        
        except Exception as e:
            logger.error(f"Error adding documents to FAISS: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def search_similar(
        self,
        query_embedding: List[float],
        top_k: int = 5
    ) -> List[Dict[str, Any]]:
        """
        Search for similar documents.
        
        Args:
            query_embedding: Query embedding vector
            top_k: Number of results to return
            
        Returns:
            List of documents with distances
        """
        try:
            query_array = np.array([query_embedding], dtype=np.float32)
            distances, indices = self.index.search(query_array, top_k)
            
            documents = []
            for dist, idx in zip(distances[0], indices[0]):
                if idx < 0:  # Invalid index
                    continue
                
                doc_id = self.id_map.get(int(idx))
                if doc_id and doc_id in self.documents:
                    doc = {
                        'id': doc_id,
                        'text': self.documents[doc_id]['text'],
                        'metadata': self.documents[doc_id]['metadata'],
                        'distance': float(dist)
                    }
                    documents.append(doc)
            
            logger.info(f"Found {len(documents)} similar documents")
            return documents
        
        except Exception as e:
            logger.error(f"Error searching FAISS: {e}")
            return []
    
    def save(self, filepath: str = None):
        """Save FAISS index to disk."""
        if filepath is None:
            filepath = f"{self.index_dir}/index.faiss"
        
        try:
            self.faiss.write_index(self.index, filepath)
            
            # Save metadata
            meta_path = f"{self.index_dir}/metadata.json"
            metadata = {
                'id_map': self.id_map,
                'documents': self.documents,
                'embedding_dim': self.embedding_dim
            }
            with open(meta_path, 'w') as f:
                json.dump(metadata, f)
            
            logger.info(f"FAISS index saved to {filepath}")
        
        except Exception as e:
            logger.error(f"Error saving FAISS index: {e}")
    
    def load(self, filepath: str = None):
        """Load FAISS index from disk."""
        if filepath is None:
            filepath = f"{self.index_dir}/index.faiss"
        
        try:
            self.index = self.faiss.read_index(filepath)
            
            # Load metadata
            meta_path = f"{self.index_dir}/metadata.json"
            with open(meta_path, 'r') as f:
                metadata = json.load(f)
            
            self.id_map = metadata.get('id_map', {})
            self.documents = metadata.get('documents', {})
            
            logger.info(f"FAISS index loaded from {filepath}")
        
        except Exception as e:
            logger.error(f"Error loading FAISS index: {e}")


class VectorStore:
    """
    Unified vector store interface supporting ChromaDB and FAISS.
    
    Usage:
        # ChromaDB
        vector_db = VectorStore(backend='chromadb')
        
        # FAISS
        vector_db = VectorStore(backend='faiss', embedding_dim=384)
    """
    
    def __init__(
        self,
        backend: str = 'chromadb',
        embedding_dim: int = 384,
        persist_dir: str = './chromadb_data'
    ):
        """
        Initialize VectorStore.
        
        Args:
            backend: 'chromadb' or 'faiss'
            embedding_dim: Embedding dimension for FAISS
            persist_dir: Persistence directory for ChromaDB
        """
        self.backend = backend.lower()
        
        if self.backend == 'chromadb':
            self.store = ChromaDBStore(persist_dir)
        elif self.backend == 'faiss':
            self.store = FAISSStore(embedding_dim, persist_dir)
        else:
            raise ValueError(f"Unknown backend: {backend}")
        
        logger.info(f"VectorStore initialized with backend: {backend}")
    
    def add_documents(
        self,
        documents: List[Dict[str, Any]],
        collection_name: str = "books"
    ) -> Dict[str, Any]:
        """Add documents to vector store."""
        if self.backend == 'chromadb':
            return self.store.add_documents(documents, collection_name)
        else:
            return self.store.add_documents(documents)
    
    def search_similar(
        self,
        query,
        top_k: int = 5,
        collection_name: str = "books"
    ) -> List[Dict[str, Any]]:
        """Search for similar documents."""
        if self.backend == 'chromadb':
            return self.store.search_similar(query, top_k, collection_name)
        else:
            # FAISS expects embedding vector
            if isinstance(query, str):
                raise ValueError("FAISS requires query_embedding vector, not text")
            return self.store.search_similar(query, top_k)
    
    def close(self):
        """Close vector store."""
        if hasattr(self.store, 'close'):
            self.store.close()


# Example usage
if __name__ == '__main__':
    print("Vector Database Module Loaded")
    print("\nUsage:")
    print("  from vector_db import VectorStore")
    print("  vector_db = VectorStore(backend='chromadb')")
    print("  vector_db.add_documents([...])")
    print("  results = vector_db.search_similar(query)")
