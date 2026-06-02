"""
PDF loading and document processing utilities
"""
from pathlib import Path
from typing import List
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document
import logging

logger = logging.getLogger(__name__)


def load_pdf_documents(pdf_dir: Path) -> List[Document]:
    """
    Load all PDF documents from a directory.
    
    Args:
        pdf_dir: Path to directory containing PDF files
        
    Returns:
        List of Document objects from all PDFs
    """
    documents = []
    pdf_files = list(pdf_dir.glob("*.pdf"))
    
    if not pdf_files:
        logger.warning(f"No PDF files found in {pdf_dir}")
        return documents
    
    for pdf_file in pdf_files:
        try:
            logger.info(f"Loading PDF: {pdf_file.name}")
            loader = PyPDFLoader(str(pdf_file))
            docs = loader.load()
            
            # Add metadata
            for doc in docs:
                doc.metadata["source"] = pdf_file.name
            
            documents.extend(docs)
            logger.info(f"Successfully loaded {len(docs)} pages from {pdf_file.name}")
        except Exception as e:
            logger.error(f"Error loading PDF {pdf_file.name}: {e}")
    
    return documents


def process_documents(documents: List[Document]) -> List[Document]:
    """
    Process and clean documents.
    
    Args:
        documents: List of raw documents
        
    Returns:
        List of processed documents
    """
    processed = []
    for doc in documents:
        # Clean up content
        content = doc.page_content.strip()
        
        if content:  # Only keep non-empty documents
            doc.page_content = content
            processed.append(doc)
    
    logger.info(f"Processed {len(processed)} documents from {len(documents)} raw documents")
    return processed
