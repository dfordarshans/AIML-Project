"""
Startup script for Smart Cooking Assistant
"""
from app import app
from config import Config

if __name__ == '__main__':
    print("Starting Smart Cooking Assistant...")
    print(f"Open your browser and go to: http://{Config.HOST}:{Config.PORT}")
    print("Press Ctrl+C to stop the server")
    
    app.run(
        host=Config.HOST,
        port=Config.PORT,
        debug=Config.DEBUG
    )