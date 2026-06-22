#!/bin/bash

echo "🚀 Setting up AI Test Case Generator..."

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "⚡ Activating environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️ Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📚 Installing requirements..."
pip install -r requirements.txt

# Create .env if not exists
if [ ! -f .env ]; then
    echo "🧾 Creating .env file..."
    cat <<EOL > .env
LLM_PROVIDER=ollama
OLLAMA_BASE_URL=http://127.0.0.1:11434
OLLAMA_MODEL=qwen3:4b
EOL
fi

echo "✅ Setup complete!"
echo ""
echo "👉 Next steps:"
echo "1. Run Ollama: ollama run qwen3:4b"
echo "2. Start app: streamlit run app.py"