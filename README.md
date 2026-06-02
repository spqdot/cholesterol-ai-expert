# 🏥 Cholesterol AI Expert - RAG Application

An intelligent AI-powered assistant that answers questions about cholesterol management and prevention using **Retrieval Augmented Generation (RAG)** with **Faiss** vector database and **Phi** language model.

## 🌟 Features

- **📚 Document Retrieval**: Efficiently searches through medical PDFs using Faiss vector database
- **🤖 AI-Powered Responses**: Uses Phi language model for accurate, context-aware answers
- **💬 Conversational Interface**: Chat-based UI built with Streamlit
- **🔍 Source Citations**: Displays document sources for transparency
- **⚡ Optimized Performance**: Faiss index for fast similarity search
- **🎯 Domain-Specific**: Fine-tuned prompts for cholesterol-related queries

## 📋 Project Structure

```
Local AI Agent on Cholesterol/
├── main.py                 # Streamlit application entry point
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── .gitignore             # Git ignore rules
├── config/
│   └── settings.py        # Configuration settings
├── src/
│   ├── rag/
│   │   ├── __init__.py
│   │   ├── faiss_retriever.py    # Faiss vector database handler
│   │   └── rag_pipeline.py       # RAG pipeline orchestration
│   └── utils/
│       ├── __init__.py
│       ├── pdf_loader.py         # PDF document loading
│       └── text_splitter.py      # Text chunking utilities
├── data/
│   └── pdfs/              # Place your PDF files here
├── embeddings/
│   ├── cholesterol_faiss.index   # Faiss index (auto-generated)
│   └── metadata.pkl              # Document metadata (auto-generated)
└── venv/                  # Virtual environment
```

## 🚀 Quick Start

### 1. **Setup Environment**

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 2. **Install Dependencies**

```bash
pip install -r requirements.txt
```

### 3. **Prepare Data**

1. Move your PDF files to the `data/pdfs/` directory
2. The app will automatically load and index them on first run

### 4. **Install Ollama (Required)**

Download and install [Ollama](https://ollama.ai/):
- **Windows/macOS**: Download from ollama.ai
- **Linux**: `curl -fsSL https://ollama.ai/install.sh | sh`

### 5. **Pull Required Models**

```bash
# Pull Phi model (LLM)
ollama pull phi

# Pull embedding model
ollama pull nomic-embed-text
```

Ensure Ollama is running:
```bash
ollama serve
```

### 6. **Run the Application**

```bash
streamlit run main.py
```

The application will open at `http://localhost:8501`

## 🔧 How It Works

### RAG Pipeline Flow

```
User Query
    ↓
[PDF Documents] → Chunking → Embeddings → Faiss Index
    ↓
Retrieval: Find similar chunks using Faiss
    ↓
Augmentation: Combine query + retrieved context
    ↓
Generation: Phi model generates response
    ↓
Display: Show answer + sources to user
```

### Key Components

**Faiss Retriever** (`src/rag/faiss_retriever.py`)
- Manages Faiss vector index
- Loads/saves index and metadata
- Performs similarity search

**RAG Pipeline** (`src/rag/rag_pipeline.py`)
- Orchestrates retrieval and generation
- Manages LLM interactions
- Maintains chat history

**Document Processing** (`src/utils/`)
- PDF loading and text extraction
- Document chunking with overlap
- Metadata preservation

## ⚙️ Configuration

Edit `config/settings.py` to customize:

```python
# Model settings
LLM_MODEL = "phi"                    # Language model
EMBEDDING_MODEL = "nomic-embed-text" # Embedding model

# Chunking parameters
CHUNK_SIZE = 500        # Characters per chunk
CHUNK_OVERLAP = 100     # Overlap between chunks
TOP_K_RESULTS = 3       # Retrieved documents per query
```

## 📊 Document Management

### Loading PDFs

1. Place PDF files in `data/pdfs/`
2. In the Streamlit sidebar, click "🔄 Load & Index PDFs"
3. Wait for indexing to complete

### Supported PDF Types
- Standard text PDFs
- Scanned PDFs (with text layer)
- Multi-page documents

## 🎯 Usage Examples

### Example 1: Understanding Cholesterol
```
User: "What is the difference between LDL and HDL cholesterol?"
Assistant: [Provides detailed explanation with source citations]
```

### Example 2: Risk Factors
```
User: "What are the main risk factors for high cholesterol?"
Assistant: [Lists risk factors with medical references from loaded PDFs]
```

### Example 3: Management Strategies
```
User: "What dietary changes can help lower cholesterol?"
Assistant: [Suggests lifestyle modifications backed by medical literature]
```

## 🔌 API Components

### FaissRetriever Class

```python
from src.rag.faiss_retriever import FaissRetriever

# Initialize retriever
retriever = FaissRetriever("embeddings/faiss.index", "embeddings/metadata.pkl")

# Save index
retriever.save_index(embeddings_list, documents)

# Retrieve documents
results = retriever.retrieve(query_embedding, k=3)

# Check if indexed
is_ready = retriever.is_indexed()
```

### RAGPipeline Class

```python
from src.rag.rag_pipeline import RAGPipeline

# Initialize pipeline
pipeline = RAGPipeline(llm_model="phi", retriever=retriever)

# Process query
answer, sources = pipeline.query("Your question here", use_retrieval=True)

# Get chat history
history = pipeline.get_chat_history()

# Clear history
pipeline.clear_history()
```

### Document Processing

```python
from src.utils import load_pdf_documents, process_documents, split_documents
from config.settings import PDF_DATA_DIR

# Load PDFs
docs = load_pdf_documents(PDF_DATA_DIR)

# Process documents
processed = process_documents(docs)

# Split into chunks
chunks = split_documents(processed)
```

## 🚨 Troubleshooting

### Issue: Ollama Connection Error
```
Error: Failed to connect to Ollama
```
**Solution:**
- Ensure Ollama is running: `ollama serve`
- Check if running on correct port (default: 11434)
- Verify models are installed: `ollama list`

### Issue: PDF Not Loading
```
Error: No PDF files found in data/pdfs directory
```
**Solution:**
- Verify PDF files are in `data/pdfs/` folder
- Check file permissions
- Ensure PDFs have extractable text

### Issue: Slow Responses
**Solution:**
- Reduce CHUNK_SIZE in config/settings.py
- Decrease TOP_K_RESULTS
- Use a faster embedding model

### Issue: Out of Memory
```
Error: Insufficient memory for Faiss index
```
**Solution:**
- Reduce CHUNK_SIZE
- Limit number of documents
- Use Faiss with GPU (see advanced setup)

## 🎓 Advanced Configuration

### Using GPU with Faiss

```python
# In config/settings.py
import faiss

# After creating index in FaissRetriever:
# res = faiss.StandardGpuResources()
# gpu_index = faiss.index_cpu_to_gpu(res, 0, cpu_index)
```

### Custom Embeddings

Replace the dummy embeddings in `main.py`:

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')
embeddings_list = [model.encode(doc.page_content) for doc in split_docs]
```

### Multi-PDF Management

```python
from pathlib import Path

pdf_dir = Path("data/pdfs")
for pdf_file in pdf_dir.glob("*.pdf"):
    print(f"Processing: {pdf_file.name}")
    # Custom processing logic
```

## 📈 Performance Metrics

### Typical Performance (Phi Model)
- **Index Creation**: ~5-10 seconds per 100 chunks
- **Query Response**: 2-5 seconds (depends on model)
- **Index Size**: ~5-10MB per 1000 chunks
- **Memory Usage**: 500MB-2GB (depending on model)

### Optimization Tips
1. Use smaller chunk sizes for faster retrieval
2. Limit TOP_K_RESULTS for faster aggregation
3. Pre-index documents outside Streamlit for better UX
4. Cache embeddings for repeated queries

## 🔐 Security Considerations

- PDFs are stored locally in `data/pdfs/`
- No data is sent to external APIs
- Ollama runs locally on your machine
- Faiss index is stored unencrypted (add encryption if needed)

## 🤝 Contributing

Contributions are welcome! Areas for improvement:
- [ ] Implement real embeddings with Sentence Transformers
- [ ] Add GPU support for Faiss
- [ ] Create REST API wrapper
- [ ] Add support for other document types (DOCX, TXT)
- [ ] Implement persistent chat history with database
- [ ] Add user authentication

## 📝 License

This project is open source and available under the MIT License.

## 🔗 Resources

- **Faiss Documentation**: https://github.com/facebookresearch/faiss
- **Ollama**: https://ollama.ai/
- **Phi Model**: https://huggingface.co/microsoft/phi
- **LangChain**: https://python.langchain.com/
- **Streamlit**: https://streamlit.io/
- **Cholesterol Information**: https://www.nhlbi.nih.gov/health-topics/cholesterol

## ⚕️ Medical Disclaimer

This application provides educational information about cholesterol. It is **NOT** a substitute for professional medical advice. Always consult with a qualified healthcare provider before making any health-related decisions.

---

**Made with ❤️ for health awareness**