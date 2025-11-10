# 🚀 Quick Start Guide

## Option 1: Automatic Installation (Windows)
1. Double-click `install.bat`
2. Run `python run.py`
3. Open http://localhost:5000

## Option 2: Manual Installation
```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
# OR
python run.py
```

## Option 3: Test the API
```bash
# Start the app first, then in another terminal:
python test_app.py
```

## 🎯 How to Use
1. **Add Ingredients**: Type ingredients like "chicken", "garlic", "rice"
2. **Find Recipes**: Click "Find Recipes" button
3. **View Details**: Click any recipe card for full instructions
4. **Cook**: Follow the step-by-step instructions

## 🔧 Troubleshooting
- **Port already in use**: Change PORT in `config.py`
- **Missing dependencies**: Run `pip install -r requirements.txt`
- **Voice assistant issues**: Install additional audio drivers if needed

## 📁 Project Files
- `app.py` - Main Flask application
- `run.py` - Startup script
- `config.py` - Configuration settings
- `templates/index.html` - Web interface
- `static/` - CSS and JavaScript files
- `data/recipes.json` - Recipe database
- `voice_assistant.py` - Optional voice features