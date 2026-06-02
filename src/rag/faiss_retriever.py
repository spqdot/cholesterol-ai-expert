"""
Faiss-based document retriever
"""
import pickle
import logging
from pathlib import Path
from typing import List, Optional
import numpy as np
from langchain_core.documents import Document

logger = logging.getLogger(__name__)


class FaissRetriever:
    """
    Faiss-based retriever for efficient document search.
    """
    
    def __init__(self, index_path: Path, metadata_path: Path):
        """
        Initialize the Faiss retriever.
        
        Args:
            index_path: Path to Faiss index file
            metadata_path: Path to metadata pickle file
        """
        self.index_path = Path(index_path)
        self.metadata_path = Path(metadata_path)
        self.index = None
        self.metadata = None
        self.embeddings_list = None
        
        if self.index_path.exists() and self.metadata_path.exists():
            self._load_index()
    
    def _load_index(self):
        """Load Faiss index and metadata from disk."""
        try:
            import faiss
            self.index = faiss.read_index(str(self.index_path))
            
            with open(self.metadata_path, "rb") as f:
                data = pickle.load(f)
                self.metadata = data.get("metadata", [])
                self.embeddings_list = data.get("embeddings", None)
            
            logger.info("Faiss index loaded successfully")
        except Exception as e:
            logger.error(f"Error loading Faiss index: {e}")
            self.index = None
            self.metadata = None
    
    def save_index(self, embeddings_list: List, documents: List[Document]):
        """
        Save Faiss index and metadata to disk.
        
        Args:
            embeddings_list: List of embeddings
            documents: List of documents
        """
        try:
            import faiss
            
            # Create Faiss index
            embeddings_array = np.array(embeddings_list).astype('float32')
            
            # Use IndexFlatL2 for accurate search
            self.index = faiss.IndexFlatL2(embeddings_array.shape[1])
            self.index.add(embeddings_array)
            
            # Save index
            faiss.write_index(self.index, str(self.index_path))
            
            # Save metadata
            metadata = [
                {
                    "content": doc.page_content,
                    "source": doc.metadata.get("source", "unknown"),
                    "page": doc.metadata.get("page", 0)
                }
                for doc in documents
            ]
            
            with open(self.metadata_path, "wb") as f:
                pickle.dump({"metadata": metadata, "embeddings": embeddings_list}, f)
            
            self.metadata = metadata
            self.embeddings_list = embeddings_list
            logger.info(f"Faiss index saved with {len(metadata)} documents")
        except Exception as e:
            logger.error(f"Error saving Faiss index: {e}")
    
    def retrieve(self, embedding: List[float], k: int = 3) -> List[Document]:
        """
        Retrieve top-k similar documents.
        
        Args:
            embedding: Query embedding
            k: Number of results to return
            
        Returns:
            List of retrieved documents
        """
        if self.index is None or self.metadata is None:
            logger.warning("Index not loaded, returning empty results")
            return []
        
        try:
            query_array = np.array([embedding]).astype('float32')
            distances, indices = self.index.search(query_array, min(k, len(self.metadata)))
            
            results = []
            for idx in indices[0]:
                if idx < len(self.metadata):
                    meta = self.metadata[idx]
                    doc = Document(
                        page_content=meta["content"],
                        metadata={
                            "source": meta["source"],
                            "page": meta["page"]
                        }
                    )
                    results.append(doc)
            
            return results
        except Exception as e:
            logger.error(f"Error retrieving documents: {e}")
            return []
    
    def is_indexed(self) -> bool:
        """Check if index is loaded and ready."""
        return self.index is not None and self.metadata is not None
