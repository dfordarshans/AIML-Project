"""
Test script to verify the app can start
"""
try:
    from app import app, recommender
    print("[OK] App imports successfully")
    
    # Test recipe loading
    recipes = recommender.recipes
    print(f"[OK] Loaded {len(recipes)} recipes")
    
    # Test recommendation function
    test_ingredients = ["chicken", "garlic"]
    recommendations = recommender.recommend_recipes(test_ingredients)
    print(f"[OK] Recipe recommendation works: {len(recommendations)} recipes found")
    
    print("\nAll tests passed! The app is ready to run.")
    print("To start the server, run: python app.py")
    
except Exception as e:
    print(f"[ERROR] {e}")
    import traceback
    traceback.print_exc()