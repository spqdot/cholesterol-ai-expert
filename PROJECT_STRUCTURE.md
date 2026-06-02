# 📁 Project Structure - Complete Overview

## Directory Tree

```
Local AI Agent on Cholesterol/
│
├── 📄 main.py                          # Streamlit application (entry point)
├── 📄 requirements.txt                 # Python dependencies (CORRECTED)
├── 📄 README.md                        # Comprehensive documentation
├── 📄 QUICKSTART.md                    # 5-minute quick start guide
├── 📄 PROJECT_STRUCTURE.md             # This file
├── 📄 .env.example                     # Environment variables template
├── 📄 .gitignore                       # Git ignore rules
├── 📄 setup.bat                        # Windows setup script
├── 📄 setup.sh                         # macOS/Linux setup script
│
├── 📁 config/
│   └── 📄 settings.py                  # Configuration & settings
│
├── 📁 src/
│   ├── 📄 __init__.py                  # Package initialization
│   │
│   ├── 📁 rag/                         # RAG (Retrieval Augmented Generation)
│   │   ├── 📄 __init__.py
│   │   ├── 📄 faiss_retriever.py       # Faiss vector database handler
│   │   └── 📄 rag_pipeline.py          # RAG pipeline orchestration
│   │
│   └── 📁 utils/                       # Utility modules
│       ├── 📄 __init__.py
│       ├── 📄 pdf_loader.py            # PDF document loading
│       ├── 📄 text_splitter.py         # Text chunking utilities
│       ├── 📄 setup.py                 # Environment setup utilities
│       └── 📄 logging_config.py        # Logging configuration
│
├── 📁 data/
│   └── 📁 pdfs/                        # 📌 Place your PDF files here
│       └── 📄 .gitkeep
│
├── 📁 embeddings/                      # 📌 Auto-generated (Faiss index)
│   └── 📄 .gitkeep
│
├── 📁 logs/                            # 📌 Auto-generated (Application logs)
│
├── 📄 THT-CholesterolFactSheet.508.FINAL.pdf  # Your cholesterol PDF
│
├── 📁 venv/                            # Python virtual environment
│
└── 📁 .vscode/                         # VS Code settings
```

## 🎯 Key Directories

### `config/`
- **Purpose**: Centralized configuration
- **Main File**: `settings.py` - All configuration variables (model names, paths, parameters)
- **Usage**: Import in any module that needs configuration

### `src/`
- **Purpose**: Main source code
- **Structure**: Modular organization by functionality

#### `src/rag/`
- **Purpose**: Retrieval Augmented Generation system
- **Components**:
  - `faiss_retriever.py`: Handles Faiss vector database operations
  - `rag_pipeline.py`: Orchestrates retrieval and generation

#### `src/utils/`
- **Purpose**: Utility functions and helpers
- **Components**:
  - `pdf_loader.py`: Load PDFs and extract text
  - `text_splitter.py`: Chunk documents for better retrieval
  - `setup.py`: Environment initialization
  - `logging_config.py`: Logging setup

### `data/`
- **Purpose**: Store input data
- **Subdirectories**:
  - `pdfs/`: Your PDF files (the cholesterol fact sheet goes here)

### `embeddings/`
- **Purpose**: Store generated Faiss index and metadata
- **Auto-generated**: Created by the application
- **Files**:
  - `cholesterol_faiss.index`: Vector index
  - `metadata.pkl`: Document metadata

### `logs/`
- **Purpose**: Application logs
- **Auto-generated**: Created when app runs
- **Files**:
  - `app.log`: Main application log

## 📊 File Purposes

### Configuration Files
| File | Purpose |
|------|---------|
| `config/settings.py` | All application settings and constants |
| `.env.example` | Template for environment variables |

### Application Files
| File | Purpose |
|------|---------|
| `main.py` | Streamlit web interface (entry point) |
| `src/rag/rag_pipeline.py` | RAG orchestration logic |
| `src/rag/faiss_retriever.py` | Vector database operations |

### Utility Files
| File | Purpose |
|------|---------|
| `src/utils/pdf_loader.py` | Load and process PDFs |
| `src/utils/text_splitter.py` | Chunk documents for embeddings |
| `src/utils/setup.py` | Setup and initialization checks |
| `src/utils/logging_config.py` | Logging configuration |

### Documentation
| File | Purpose |
|------|---------|
| `README.md` | Comprehensive guide (setup, usage, API) |
| `QUICKSTART.md` | 5-minute quick start guide |
| `PROJECT_STRUCTURE.md` | This file - directory organization |

### Setup Files
| File | Purpose |
|------|---------|
| `requirements.txt` | Python package dependencies |
| `setup.bat` | Automated setup for Windows |
| `setup.sh` | Automated setup for macOS/Linux |
| `.gitignore` | Git ignore rules |

## 🔄 Data Flow

```
User Input (Streamlit UI)
    ↓
main.py (Chat interface)
    ↓
src/rag/rag_pipeline.py (RAG Logic)
    ↓
├─→ PDF Loading (src/utils/pdf_loader.py)
├─→ Text Chunking (src/utils/text_splitter.py)
├─→ Faiss Retrieval (src/rag/faiss_retriever.py)
└─→ LLM Generation (OllamaLLM via Phi)
    ↓
Response to User
    ↓
Chat History Storage
```

## 📦 Dependencies Structure

```
requirements.txt
├── langchain              # Core LLM framework
├── langchain-ollama       # Ollama integration
├── langchain-community    # Community components
├── streamlit              # Web UI framework
├── ollama                 # Ollama client
├── pypdf                  # PDF reading
├── faiss-cpu              # Vector database
├── numpy                  # Numerical computing
├── python-dotenv          # Environment variables
└── (other dependencies)
```

## 🚀 Initialization Flow

```
Start Application (streamlit run main.py)
    ↓
Load config/settings.py
    ↓
Initialize Faiss Retriever (embeddings/cholesterol_faiss.index)
    ↓
Initialize RAG Pipeline (with Phi model)
    ↓
Streamlit UI Ready
    ↓
User loads PDFs → Index created in embeddings/
    ↓
User queries → RAG pipeline processes
```

## 💾 Data Storage

### Persistent Data
- **PDFs**: `data/pdfs/*.pdf`
- **Faiss Index**: `embeddings/cholesterol_faiss.index`
- **Metadata**: `embeddings/metadata.pkl`

### Session Data
- **Chat History**: Stored in Streamlit session state (cleared on refresh)
- **Logs**: `logs/app.log` (persisted across sessions)

## 🔒 File Access Patterns

### Reading Files
```
config/settings.py (imported everywhere)
src/rag/rag_pipeline.py (used by main.py)
src/rag/faiss_retriever.py (used by rag_pipeline.py)
src/utils/* (imported as needed)
```

### Writing Files
```
embeddings/*.index (created by FaissRetriever)
embeddings/*.pkl (created by FaissRetriever)
logs/*.log (created by logging config)
```

## 🛠️ Extension Points

Want to add features? Here's where to modify:

| Feature | File to Modify |
|---------|-----------------|
| Add new settings | `config/settings.py` |
| Change RAG logic | `src/rag/rag_pipeline.py` |
| Support new file types | `src/utils/pdf_loader.py` |
| Improve chunking | `src/utils/text_splitter.py` |
| Customize UI | `main.py` |
| Add authentication | Create `src/auth/` module |
| Store history in DB | Create `src/database/` module |

## ✅ File Checklist

- [x] `main.py` - Streamlit application
- [x] `requirements.txt` - Dependencies (FIXED from typo)
- [x] `README.md` - Full documentation
- [x] `QUICKSTART.md` - Quick start guide
- [x] `PROJECT_STRUCTURE.md` - This file
- [x] `config/settings.py` - Configuration
- [x] `src/__init__.py` - Package init
- [x] `src/rag/__init__.py` - RAG package
- [x] `src/rag/faiss_retriever.py` - Vector DB
- [x] `src/rag/rag_pipeline.py` - RAG logic
- [x] `src/utils/__init__.py` - Utils package
- [x] `src/utils/pdf_loader.py` - PDF loading
- [x] `src/utils/text_splitter.py` - Chunking
- [x] `src/utils/setup.py` - Setup utilities
- [x] `src/utils/logging_config.py` - Logging
- [x] `data/pdfs/` - PDF directory
- [x] `embeddings/` - Index directory
- [x] `.env.example` - Environment template
- [x] `.gitignore` - Git rules
- [x] `setup.bat` - Windows setup
- [x] `setup.sh` - Unix setup

## 🔄 Common Workflows

### Adding a New PDF
```
1. Copy PDF to data/pdfs/
2. Click "Load & Index PDFs" in Streamlit
3. Ask questions about the new content
```

### Changing Model
```
1. Edit config/settings.py
2. Restart Streamlit (Ctrl+C, run again)
3. New model will be loaded
```

### Debugging Issue
```
1. Check logs/app.log for errors
2. Verify Ollama is running
3. Check model installation: ollama list
4. Review config/settings.py for typos
```

---

**Status**: ✨ Complete and ready to use!
