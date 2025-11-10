"""
Data loader for recipe dataset
"""
import csv
import json
import ast
import re

def load_recipe_dataset():
    """Load and process the recipe dataset"""
    try:
        # Load the CSV file
        recipes = []
        
        with open('archive (1)/Food Ingredients and Recipe Dataset with Image Name Mapping.csv', 'r', encoding='utf-8') as file:
            csv_reader = csv.DictReader(file)
            
            for idx, row in enumerate(csv_reader):
                try:
                    # Parse ingredients from string representation of list
                    ingredients_str = row.get('Cleaned_Ingredients', '')
                    if not ingredients_str or ingredients_str.strip() == '':
                        continue
                        
                    # Clean and parse ingredients
                    ingredients = ast.literal_eval(ingredients_str)
                    
                    # Clean ingredient names (remove quantities and measurements)
                    clean_ingredients = []
                    for ingredient in ingredients:
                        # Remove common measurements and quantities
                        clean_ingredient = re.sub(r'\d+[\s\w]*\s*', '', ingredient)
                        clean_ingredient = re.sub(r'\([^)]*\)', '', clean_ingredient)
                        clean_ingredient = clean_ingredient.strip().lower()
                        if clean_ingredient and len(clean_ingredient) > 2:
                            clean_ingredients.append(clean_ingredient)
                    
                    if not clean_ingredients:
                        continue
                    
                    # Parse instructions
                    instructions_str = row.get('Instructions', '')
                    if not instructions_str or instructions_str.strip() == '':
                        continue
                        
                    # Split instructions into steps
                    instructions = [step.strip() for step in instructions_str.split('.') if step.strip()]
                    
                    # Create recipe object
                    recipe = {
                        "id": idx + 1,
                        "name": row.get('Title', f'Recipe {idx + 1}'),
                        "ingredients": clean_ingredients[:10],  # Limit to first 10 ingredients
                        "instructions": instructions[:8],  # Limit to first 8 steps
                        "prep_time": 15,  # Default values since not in dataset
                        "cook_time": 30,
                        "nutrition": {
                            "calories": 350,
                            "protein": 15,
                            "carbs": 30,
                            "fat": 12
                        },
                        "cuisine": "International",
                        "difficulty": "Medium"
                    }
                    
                    recipes.append(recipe)
                    
                    # Limit to first 200 recipes for better variety
                    if len(recipes) >= 200:
                        break
                        
                except Exception as e:
                    continue
        
        return recipes
        
    except Exception as e:
        print(f"Error loading dataset: {e}")
        # Return fallback recipes if dataset loading fails
        return get_fallback_recipes()

def get_fallback_recipes():
    """Fallback recipes if dataset loading fails"""
    return [
        {"id": 1, "name": "Spaghetti Carbonara", "ingredients": ["spaghetti", "eggs", "bacon", "parmesan", "black pepper"], "instructions": ["Boil spaghetti", "Cook bacon", "Mix eggs with cheese", "Combine all ingredients"], "prep_time": 15, "cook_time": 20, "nutrition": {"calories": 520, "protein": 22, "carbs": 45, "fat": 28}},
        {"id": 2, "name": "Chicken Stir Fry", "ingredients": ["chicken", "soy sauce", "garlic", "ginger", "vegetables", "rice"], "instructions": ["Cut chicken", "Heat oil", "Cook chicken", "Add vegetables", "Serve with rice"], "prep_time": 10, "cook_time": 15, "nutrition": {"calories": 380, "protein": 35, "carbs": 25, "fat": 15}},
        {"id": 3, "name": "Beef Tacos", "ingredients": ["ground beef", "taco shells", "lettuce", "tomatoes", "cheese", "onion"], "instructions": ["Brown beef", "Warm shells", "Chop vegetables", "Assemble tacos"], "prep_time": 10, "cook_time": 15, "nutrition": {"calories": 350, "protein": 20, "carbs": 25, "fat": 18}},
        {"id": 4, "name": "Caesar Salad", "ingredients": ["romaine lettuce", "parmesan", "croutons", "caesar dressing", "lemon"], "instructions": ["Chop lettuce", "Make dressing", "Toss salad", "Add toppings"], "prep_time": 15, "cook_time": 0, "nutrition": {"calories": 220, "protein": 6, "carbs": 12, "fat": 18}},
        {"id": 5, "name": "Pancakes", "ingredients": ["flour", "eggs", "milk", "sugar", "baking powder", "butter"], "instructions": ["Mix dry ingredients", "Add wet ingredients", "Cook on griddle", "Serve hot"], "prep_time": 10, "cook_time": 15, "nutrition": {"calories": 280, "protein": 8, "carbs": 35, "fat": 12}},
        {"id": 6, "name": "Grilled Salmon", "ingredients": ["salmon", "lemon", "garlic", "olive oil", "herbs", "salt"], "instructions": ["Season salmon", "Heat grill", "Cook fish", "Serve with lemon"], "prep_time": 10, "cook_time": 12, "nutrition": {"calories": 400, "protein": 40, "carbs": 2, "fat": 25}},
        {"id": 7, "name": "Vegetable Soup", "ingredients": ["onion", "carrots", "celery", "tomatoes", "broth", "herbs"], "instructions": ["Chop vegetables", "Sauté aromatics", "Add broth", "Simmer until tender"], "prep_time": 15, "cook_time": 25, "nutrition": {"calories": 120, "protein": 4, "carbs": 25, "fat": 2}},
        {"id": 8, "name": "Fried Rice", "ingredients": ["rice", "eggs", "soy sauce", "vegetables", "garlic", "oil"], "instructions": ["Cook rice", "Scramble eggs", "Stir fry vegetables", "Combine all"], "prep_time": 10, "cook_time": 15, "nutrition": {"calories": 320, "protein": 12, "carbs": 45, "fat": 10}},
        {"id": 9, "name": "Chicken Curry", "ingredients": ["chicken", "curry powder", "coconut milk", "onion", "garlic", "rice"], "instructions": ["Brown chicken", "Sauté onions", "Add spices", "Simmer in coconut milk"], "prep_time": 15, "cook_time": 30, "nutrition": {"calories": 450, "protein": 30, "carbs": 20, "fat": 28}},
        {"id": 10, "name": "Margherita Pizza", "ingredients": ["pizza dough", "tomato sauce", "mozzarella", "basil", "olive oil"], "instructions": ["Roll dough", "Add sauce", "Top with cheese", "Bake until crispy"], "prep_time": 20, "cook_time": 15, "nutrition": {"calories": 380, "protein": 15, "carbs": 50, "fat": 12}}
    ] + [
        {"id": i+11, "name": f"Recipe {i+11}", "ingredients": ["ingredient1", "ingredient2", "ingredient3"], "instructions": ["Step 1", "Step 2", "Step 3"], "prep_time": 15, "cook_time": 20, "nutrition": {"calories": 300, "protein": 15, "carbs": 30, "fat": 10}} for i in range(90)
    ]