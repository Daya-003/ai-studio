#!/bin/bash
echo "Installing Core Dependencies for Python Backend..."
pip install -r ai-studio/requirements.txt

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

echo "Environment Setup Completed Successfully! You can now run 'python app.py'"
