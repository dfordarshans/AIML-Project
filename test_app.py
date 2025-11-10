"""
Simple test script for the Smart Cooking Assistant
"""
import requests
import json

def test_recipe_recommendation():
    """Test the recipe recommendation API"""
    url = "http://localhost:5000/api/recommend"
    
    # Test data
    test_ingredients = ["chicken", "garlic", "soy sauce"]
    
    try:
        response = requests.post(url, json={"ingredients": test_ingredients})
        
        if response.status_code == 200:
            data = response.json()
            print("✅ API Test Successful!")
            print(f"Found {len(data['recipes'])} recipes:")
            
            for recipe in data['recipes']:
                print(f"- {recipe['name']} (Score: {recipe['similarity_score']:.2f})")
        else:
            print(f"❌ API Test Failed: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Connection Error: Make sure the Flask app is running on localhost:5000")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    print("Testing Smart Cooking Assistant API...")
    test_recipe_recommendation()