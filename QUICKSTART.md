# 🚀 Quick Start Guide

## 5-Minute Setup

### Step 1: Clone/Download Project
```bash
cd "Local AI Agent on Cholesterol"
```

### Step 2: Run Setup Script

**Windows:**
```bash
setup.bat
```

**macOS/Linux:**
```bash
bash setup.sh
```

This will:
- Create a Python virtual environment
- Install all dependencies
- Verify your setup

### Step 3: Install Ollama & Models

1. **Download Ollama**: https://ollama.ai/
2. **Start Ollama** (keep running in background):
   ```bash
   ollama serve
   ```
3. **In a new terminal, pull models**:
   ```bash
   ollama pull phi
   ollama pull nomic-embed-text
   ```

### Step 4: Add Your PDFs

```bash
# Copy your cholesterol PDF files to:
data/pdfs/
```

### Step 5: Run the App

Activate virtual environment (if not already):
```bash
# Windows:
venv\Scripts\activate

# macOS/Linux:
source venv/bin/activate
```

Run Streamlit:
```bash
streamlit run main.py
```

The app opens at: `http://localhost:8501`

## 📚 Loading Documents

1. Open the app
2. Go to the sidebar → "📁 Document Management"
3. Click "🔄 Load & Index PDFs"
4. Wait for indexing to complete
5. Start asking questions!

## ⚙️ Customization

### Change Models
Edit `config/settings.py`:
```python
LLM_MODEL = "phi"              # or "mistral", "neural-chat", etc.
EMBEDDING_MODEL = "nomic-embed-text"  # or your preferred model
```

### Adjust Chunk Size
```python
CHUNK_SIZE = 500       # Smaller = more granular retrieval
CHUNK_OVERLAP = 100    # More overlap = better context
TOP_K_RESULTS = 3      # More results = longer processing
```

## 🔍 Example Queries

- "What is cholesterol?"
- "How do I lower my cholesterol naturally?"
- "What are LDL and HDL?"
- "What foods should I avoid?"
- "What are the health risks of high cholesterol?"

## 🛠️ Troubleshooting

### Can't connect to Ollama
```
Error: Cannot connect to Ollama at http://localhost:11434
```
**Fix**: Make sure Ollama is running with `ollama serve`

### ModuleNotFoundError
```
Error: No module named 'langchain'
```
**Fix**: Reinstall dependencies: `pip install -r requirements.txt`

### No PDFs found
```
Warning: No PDF files found in data/pdfs/
```
**Fix**: Copy PDF files to `data/pdfs/` folder

### Slow responses
**Fix**: Reduce CHUNK_SIZE or TOP_K_RESULTS in config/settings.py

## 📖 Documentation

- See `README.md` for comprehensive documentation
- Check `config/settings.py` for all configuration options
- Review `src/rag/rag_pipeline.py` for RAG pipeline details

## 💡 Tips

1. **Start Simple**: Test with one PDF first
2. **Use Better PDFs**: Text-based PDFs work better than scanned images
3. **Monitor Ollama**: Keep Ollama terminal visible to see model loading
4. **Cache Everything**: Streamlit caches embeddings, so 2nd run is faster
5. **Incremental Indexing**: Index large document sets outside Streamlit for better UX

## 🚀 Advanced Features

### Use in Python Script
```python
from src.rag.rag_pipeline import RAGPipeline
from src.rag.faiss_retriever import FaissRetriever
from config.settings import FAISS_INDEX_PATH, FAISS_METADATA_PATH

retriever = FaissRetriever(FAISS_INDEX_PATH, FAISS_METADATA_PATH)
pipeline = RAGPipeline(retriever=retriever)

answer, sources = pipeline.query("Your question here")
print(answer)
```

### Deploy with Docker
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
EXPOSE 8501
CMD ["streamlit", "run", "main.py"]
```

## 📞 Support

For issues:
1. Check `README.md` Troubleshooting section
2. Verify Ollama is running
3. Check model installation: `ollama list`
4. Review logs in `logs/` directory

---

**Ready to start?** Run the setup script and enjoy! 🎉
