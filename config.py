"""
Configuration settings for Smart Cooking Assistant
"""
import os

class Config:
    # Flask settings
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'smart-cooking-assistant-secret-key'
    DEBUG = True
    HOST = '127.0.0.1'
    PORT = 5000
    
    # Recipe settings
    MAX_RECOMMENDATIONS = 5
    MIN_SIMILARITY_SCORE = 0.1
    
    # Voice assistant settings
    TTS_RATE = 150
    TTS_VOLUME = 0.9
    
    # API settings (for future external API integration)
    SPOONACULAR_API_KEY = os.environ.get('SPOONACULAR_API_KEY')
    EDAMAM_APP_ID = os.environ.get('EDAMAM_APP_ID')
    EDAMAM_APP_KEY = os.environ.get('EDAMAM_APP_KEY')