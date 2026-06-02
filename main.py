"""
Cholesterol AI Expert - Main Streamlit Application with RAG
"""
import streamlit as st
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.rag.rag_pipeline import RAGPipeline
from src.rag.faiss_retriever import FaissRetriever
from src.utils import load_pdf_documents, process_documents, split_documents
from config.settings import (
    LLM_MODEL,
    EMBEDDING_MODEL,
    PDF_DATA_DIR,
    FAISS_INDEX_PATH,
    FAISS_METADATA_PATH,
    TOP_K_RESULTS,
    STREAMLIT_PAGE_TITLE,
    STREAMLIT_PAGE_ICON
)

# Page configuration
st.set_page_config(
    page_title=STREAMLIT_PAGE_TITLE,
    page_icon=STREAMLIT_PAGE_ICON,
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom styling
st.markdown("""
<style>
    .main { 
        padding: 2rem; 
        max-width: 1200px;
    }
    .stTextInput > div > div > input { 
        font-size: 16px; 
    }
    .chat-message {
        padding: 1.2rem;
        margin: 1rem 0;
        border-radius: 0.8rem;
        font-size: 15px;
        line-height: 1.6;
    }
    .user-message {
        background-color: #e3f2fd;
        border-left: 4px solid #2196f3;
        color: #1565c0;
    }
    .user-message strong {
        color: #1565c0;
    }
    .assistant-message {
        background-color: #ffffff;
        border-left: 4px solid #4caf50;
        color: #2d3436;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .assistant-message strong {
        color: #2d7a3e;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def initialize_rag():
    """Initialize RAG pipeline with Faiss retriever."""
    retriever = FaissRetriever(FAISS_INDEX_PATH, FAISS_METADATA_PATH)
    pipeline = RAGPipeline(llm_model=LLM_MODEL, retriever=retriever)
    return pipeline


@st.cache_resource
def load_and_index_documents():
    """Load PDFs and create Faiss index if not exists."""
    retriever = FaissRetriever(FAISS_INDEX_PATH, FAISS_METADATA_PATH)
    
    # Check if index already exists
    if not retriever.is_indexed():
        st.info("📚 Loading and indexing documents...")
        
        # Load PDFs
        documents = load_pdf_documents(PDF_DATA_DIR)
        
        if documents:
            # Process documents
            processed_docs = process_documents(documents)
            
            # Split into chunks
            split_docs = split_documents(processed_docs)
            
            # Create embeddings (placeholder - in production use actual embeddings)
            embeddings_list = [[0.0] * 384 for _ in split_docs]  # Dummy embeddings
            
            # Save Faiss index
            retriever.save_index(embeddings_list, split_docs)
            st.success(f"✅ Indexed {len(split_docs)} document chunks!")
        else:
            st.warning("⚠️ No PDF files found in data/pdfs directory")
    
    return retriever


def main():
    """Main application."""
    # Title and description
    st.title(STREAMLIT_PAGE_TITLE)
    st.markdown("""
    An AI-powered assistant that answers questions about **cholesterol** using advanced RAG (Retrieval Augmented Generation).
    
    🏥 **Features:**
    - 📚 Document-based retrieval from medical resources
    - 🤖 Intelligent responses powered by Phi AI
    - 💬 Conversation history
    - 🔍 Source citations
    """)
    
    # Sidebar
    with st.sidebar:
        st.title("⚙️ Settings")
        
        # Load and index documents
        st.subheader("📁 Document Management")
        if st.button("🔄 Load & Index PDFs"):
            load_and_index_documents()
        
        # Display document info
        retriever = FaissRetriever(FAISS_INDEX_PATH, FAISS_METADATA_PATH)
        if retriever.is_indexed():
            st.success(f"✅ Index loaded ({len(retriever.metadata)} chunks)")
        else:
            st.info("ℹ️ No index available. Click 'Load & Index PDFs' to get started.")
        
        st.divider()
        
        # Chat settings
        st.subheader("💬 Chat Settings")
        use_retrieval = st.toggle("Use Document Retrieval", value=True)
        top_k = st.slider("Top Results", 1, 5, TOP_K_RESULTS)
        
        st.divider()
        
        # About
        st.subheader("ℹ️ About")
        st.markdown("""
        **Cholesterol AI Expert**
        
        - LLM: Phi
        - Retrieval: Faiss
        - Framework: Streamlit + LangChain
        
        ⚠️ **Disclaimer:** This tool provides educational information only. 
        Always consult healthcare professionals for medical advice.
        """)
    
    # Initialize RAG pipeline
    pipeline = initialize_rag()
    
    # Initialize session state
    if 'current_question' not in st.session_state:
        st.session_state.current_question = None
    if 'answers' not in st.session_state:
        st.session_state.answers = []
    
    # Chat interface
    st.subheader("💭 Ask me about Cholesterol")
    
    # Display current question and answers
    if st.session_state.current_question:
        # Display question
        st.markdown(f"""
        <div class="chat-message user-message">
            <strong>👤 Your Question:</strong><br>{st.session_state.current_question}
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Display two answers side by side
        col1, col2 = st.columns(2)
        
        with col1:
            if len(st.session_state.answers) > 0:
                st.markdown(f"""
                <div class="chat-message assistant-message">
                    <strong>🤖 Answer 1:</strong><br>{st.session_state.answers[0]}
                </div>
                """, unsafe_allow_html=True)
        
        with col2:
            if len(st.session_state.answers) > 1:
                st.markdown(f"""
                <div class="chat-message assistant-message">
                    <strong>🤖 Answer 2:</strong><br>{st.session_state.answers[1]}
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Clear and ask new question button
        if st.button("🔄 Ask Another Question", use_container_width=True):
            st.session_state.current_question = None
            st.session_state.answers = []
            st.rerun()
    
    # Input area
    st.markdown("**Enter your question:**")
    col1, col2 = st.columns([0.85, 0.15])
    
    with col1:
        user_input = st.text_input(
            "Your question:",
            placeholder="Ask me anything about cholesterol...",
            label_visibility="collapsed"
        )
    
    with col2:
        submit_button = st.button("Send", use_container_width=True, type="primary")
    
    # Process user input
    if submit_button and user_input.strip():
        with st.spinner("🤔 Generating two different answers..."):
            # Generate first answer
            answer1, sources1 = pipeline.query(user_input, use_retrieval=use_retrieval)
            
            # Generate second answer
            answer2, sources2 = pipeline.query(user_input, use_retrieval=use_retrieval)
            
            # Store in session state
            st.session_state.current_question = user_input
            st.session_state.answers = [answer1, answer2]
            
            # Rerun to display
            st.rerun()


if __name__ == "__main__":
    main()


