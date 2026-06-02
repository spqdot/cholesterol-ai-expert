"""
RAG Pipeline - combines retrieval and generation
"""
import logging
from typing import List, Tuple
from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.documents import Document
from .faiss_retriever import FaissRetriever

logger = logging.getLogger(__name__)


class RAGPipeline:
    """
    Complete RAG pipeline combining retrieval and generation.
    """
    
    def __init__(self, llm_model: str = "phi", retriever: FaissRetriever = None):
        """
        Initialize RAG pipeline.
        
        Args:
            llm_model: Name of the LLM model to use
            retriever: Faiss retriever instance
        """
        self.llm = OllamaLLM(model=llm_model)
        self.retriever = retriever
        self.chat_history = []
        
        # Setup prompt template
        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", self._get_system_prompt()),
            ("human", "{query}")
        ])
        
        self.chain = self.prompt_template | self.llm
    
    def _get_system_prompt(self) -> str:
        """Get the system prompt for the model."""
        return """You are an expert healthcare assistant specializing in cholesterol management and prevention.

Your role is to provide accurate, evidence-based information about:
- Cholesterol types and their health implications
- Risk factors and prevention strategies
- Management and treatment options
- Dietary and lifestyle recommendations

When answering questions:
1. Use the provided context from reliable medical resources
2. Be clear and understandable for a general audience
3. Encourage consulting healthcare providers for personal medical advice
4. Acknowledge when you're uncertain about specific medical details

If relevant context is provided, prioritize it in your response. 
Always maintain a helpful, professional, and empathetic tone."""
    
    def query(self, question: str, use_retrieval: bool = True) -> Tuple[str, List[Document]]:
        """
        Process a query through the RAG pipeline.
        
        Args:
            question: User's question
            use_retrieval: Whether to use document retrieval
            
        Returns:
            Tuple of (answer, retrieved_documents)
        """
        retrieved_docs = []
        
        # Retrieve relevant documents
        if use_retrieval and self.retriever and self.retriever.is_indexed():
            try:
                # For now, we'll use a simple approach without embedding
                # In production, you'd embed the question and retrieve
                retrieved_docs = []
                logger.info("Retrieval would be performed here with embeddings")
            except Exception as e:
                logger.error(f"Error during retrieval: {e}")
        
        # Build context from retrieved documents
        context = ""
        if retrieved_docs:
            context = "Based on the following information:\n\n"
            for i, doc in enumerate(retrieved_docs, 1):
                source = doc.metadata.get("source", "Unknown source")
                context += f"{i}. {doc.page_content[:200]}... (Source: {source})\n\n"
        
        # Build the augmented prompt
        augmented_prompt = f"""{self.prompt_template.messages[1].prompt.template}

{context if context else ""}

Question: {question}"""
        
        try:
            # Generate response
            response = self.chain.invoke({"query": question})
            
            # Store in chat history
            self.chat_history.append({
                "question": question,
                "answer": response,
                "sources": [doc.metadata.get("source") for doc in retrieved_docs]
            })
            
            return response, retrieved_docs
        except Exception as e:
            logger.error(f"Error generating response: {e}")
            return f"Error processing query: {e}", []
    
    def get_chat_history(self) -> List[dict]:
        """Get the chat history."""
        return self.chat_history
    
    def clear_history(self):
        """Clear chat history."""
        self.chat_history = []
