"""
Environment setup and initialization utilities
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def setup_environment():
    """
    Setup environment and create necessary directories.
    """
    # Load environment variables from .env if it exists
    env_path = Path(".env")
    if env_path.exists():
        load_dotenv(env_path)
    
    # Set default environment variables
    os.environ.setdefault("OLLAMA_HOST", "http://localhost:11434")
    os.environ.setdefault("LANGCHAIN_VERBOSE", "false")
    
    # Create necessary directories
    from config.settings import DATA_DIR, EMBEDDINGS_DIR, PDF_DATA_DIR
    
    DATA_DIR.mkdir(exist_ok=True)
    EMBEDDINGS_DIR.mkdir(exist_ok=True)
    PDF_DATA_DIR.mkdir(exist_ok=True)
    
    print("✅ Environment setup complete!")


def check_ollama():
    """
    Check if Ollama is running and accessible.
    """
    import subprocess
    try:
        result = subprocess.run(["ollama", "list"], capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Ollama is running!")
            return True
        else:
            print("⚠️ Ollama not found. Please ensure Ollama is installed and running.")
            return False
    except FileNotFoundError:
        print("⚠️ Ollama CLI not found. Please install Ollama from https://ollama.ai/")
        return False


def check_models():
    """
    Check if required models are installed.
    """
    import subprocess
    from config.settings import LLM_MODEL, EMBEDDING_MODEL
    
    models_to_check = [LLM_MODEL, EMBEDDING_MODEL]
    
    try:
        result = subprocess.run(["ollama", "list"], capture_output=True, text=True)
        installed_models = result.stdout
        
        missing_models = []
        for model in models_to_check:
            if model not in installed_models:
                missing_models.append(model)
        
        if missing_models:
            print(f"⚠️ Missing models: {', '.join(missing_models)}")
            print("\nTo install, run:")
            for model in missing_models:
                print(f"  ollama pull {model}")
            return False
        else:
            print("✅ All required models are installed!")
            return True
    except Exception as e:
        print(f"⚠️ Error checking models: {e}")
        return False


if __name__ == "__main__":
    print("🚀 Setting up Cholesterol AI Expert...\n")
    setup_environment()
    print()
    check_ollama()
    print()
    check_models()
    print("\n✨ Setup complete! Run 'streamlit run main.py' to start the app.")
