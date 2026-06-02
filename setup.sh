#!/bin/bash
# Setup script for macOS/Linux - Creates venv and installs dependencies

echo ""
echo "==============================================="
echo "Cholesterol AI Expert - Setup Script"
echo "==============================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3.8+ from python.org or using your package manager"
    exit 1
fi

echo "Creating virtual environment..."
python3 -m venv venv

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "==============================================="
echo "Setup Complete!"
echo "==============================================="
echo ""
echo "Next steps:"
echo "1. Ensure Ollama is installed and running:"
echo "   - Download: https://ollama.ai/"
echo "   - Start: ollama serve"
echo ""
echo "2. Pull required models:"
echo "   - ollama pull phi"
echo "   - ollama pull nomic-embed-text"
echo ""
echo "3. Place your PDF files in: data/pdfs/"
echo ""
echo "4. Run the application:"
echo "   streamlit run main.py"
echo ""
