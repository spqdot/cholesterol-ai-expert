"""
Configuration settings for the Cholesterol AI Agent
"""
import os
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "data"
EMBEDDINGS_DIR = PROJECT_ROOT / "embeddings"
SRC_DIR = PROJECT_ROOT / "src"

# Ensure directories exist
DATA_DIR.mkdir(exist_ok=True)
EMBEDDINGS_DIR.mkdir(exist_ok=True)

# Model settings
LLM_MODEL = "phi"  # Using Phi model
EMBEDDING_MODEL = "nomic-embed-text"  # Lightweight embedding model for Ollama

# Faiss settings
FAISS_INDEX_PATH = EMBEDDINGS_DIR / "cholesterol_faiss.index"
FAISS_METADATA_PATH = EMBEDDINGS_DIR / "metadata.pkl"

# RAG settings
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100
TOP_K_RESULTS = 3

# Streamlit settings
STREAMLIT_PAGE_TITLE = "🏥 Cholesterol AI Expert"
STREAMLIT_PAGE_ICON = "💊"

# PDF settings
PDF_DATA_DIR = DATA_DIR / "pdfs"
PDF_DATA_DIR.mkdir(exist_ok=True)
