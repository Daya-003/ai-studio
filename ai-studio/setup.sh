#!/bin/bash
echo "Google Colab uses Python 3.12, but the Coqui TTS models require Python 3.10."
echo "Setting up a Python 3.10 environment automatically..."
sudo apt-get update
sudo apt-get install -y python3.10 python3.10-venv python3.10-dev
# Create a virtual environment with Python 3.10 if it doesn't exist
if [ ! -d "ai_env" ]; then
    python3.10 -m venv ai_env
fi
# Activate the environment
source ai_env/bin/activate
echo "Installing Core Dependencies for Python Backend..."
pip install --upgrade pip
pip install setuptools wheel
pip install -r requirements.txt
echo "Checking for SadTalker module..."
if [ ! -d "SadTalker" ]; then
    echo "Cloning open-source SadTalker repository for Lip Syncing..."
    git clone https://github.com/OpenTalker/SadTalker.git
    
    cd SadTalker
    
    echo "Downloading SadTalker Checkpoint Models (this may take a minute)..."
    bash scripts/download_models.sh
    
    echo "Installing specific dependencies required for SadTalker..."
    pip install -r requirements.txt
    
    cd ..
else
    echo "SadTalker exists!"
fi
echo "Environment Setup Completed Successfully!"
echo "To run the app, you MUST USE the virtual environment activation:"
echo "!source ai_env/bin/activate && python app.py"
