let ingredients = [];
let currentRecipes = [];

function addIngredient() {
    const input = document.getElementById('ingredientInput');
    const ingredient = input.value.trim().toLowerCase();
    
    if (ingredient && !ingredients.includes(ingredient)) {
        ingredients.push(ingredient);
        updateIngredientsDisplay();
        input.value = '';
        updateSearchButton();
    }
}

function removeIngredient(ingredient) {
    ingredients = ingredients.filter(ing => ing !== ingredient);
    updateIngredientsDisplay();
    updateSearchButton();
}

function updateIngredientsDisplay() {
    const container = document.getElementById('ingredientsList');
    container.innerHTML = ingredients.map(ingredient => `
        <div class="ingredient-tag">
            ${ingredient}
            <button class="remove" onclick="removeIngredient('${ingredient}')">×</button>
        </div>
    `).join('');
}

function updateSearchButton() {
    const searchBtn = document.getElementById('searchBtn');
    searchBtn.disabled = ingredients.length === 0;
}

async function searchRecipes() {
    if (ingredients.length === 0) return;
    
    const resultsSection = document.getElementById('results');
    const recipesGrid = document.getElementById('recipesGrid');
    
    // Show loading
    recipesGrid.innerHTML = '<div class="loading">🔍 Finding delicious recipes...</div>';
    resultsSection.style.display = 'block';
    
    try {
        const response = await fetch('/api/recommend', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ ingredients: ingredients })
        });
        
        const data = await response.json();
        
        if (data.recipes && data.recipes.length > 0) {
            currentRecipes = data.recipes;
            displayRecipes(data.recipes);
        } else {
            recipesGrid.innerHTML = `
                <div class="loading">
                    😔 No recipes found with those ingredients.<br>
                    Try adding more common ingredients!
                </div>
            `;
        }
    } catch (error) {
        recipesGrid.innerHTML = '<div class="loading">❌ Error fetching recipes. Please try again.</div>';
        console.error('Error:', error);
    }
}

function displayRecipes(recipes) {
    const recipesGrid = document.getElementById('recipesGrid');
    
    recipesGrid.innerHTML = recipes.map(recipe => `
        <div class="recipe-card" onclick="showRecipeDetail(${recipe.id})">
            <h3>${recipe.name}</h3>
            <div class="recipe-meta">
                <span>⏱️ Prep: ${recipe.prep_time}min</span>
                <span>🍳 Cook: ${recipe.cook_time}min</span>
                <span>🔥 ${recipe.nutrition.calories} cal</span>
            </div>
            <div class="ingredients-preview">
                Ingredients: ${recipe.ingredients.slice(0, 4).join(', ')}${recipe.ingredients.length > 4 ? '...' : ''}
            </div>
            <div style="margin-top: 10px; font-size: 12px; color: #667eea;">
                Match Score: ${Math.round(recipe.similarity_score * 100)}%
            </div>
        </div>
    `).join('');
}

async function showRecipeDetail(recipeId) {
    const recipe = currentRecipes.find(r => r.id === recipeId);
    if (!recipe) return;
    
    const resultsSection = document.getElementById('results');
    const detailSection = document.getElementById('recipeDetail');
    const recipeContent = document.getElementById('recipeContent');
    
    recipeContent.innerHTML = `
        <div class="recipe-header">
            <h2>${recipe.name}</h2>
            <div class="recipe-info">
                <div class="info-card">
                    <h4>⏱️ Time</h4>
                    <p>Prep: ${recipe.prep_time} minutes</p>
                    <p>Cook: ${recipe.cook_time} minutes</p>
                    <p><strong>Total: ${recipe.prep_time + recipe.cook_time} minutes</strong></p>
                </div>
                <div class="info-card">
                    <h4>🍽️ Nutrition (per serving)</h4>
                    <p>Calories: ${recipe.nutrition.calories}</p>
                    <p>Protein: ${recipe.nutrition.protein}g</p>
                    <p>Carbs: ${recipe.nutrition.carbs}g</p>
                    <p>Fat: ${recipe.nutrition.fat}g</p>
                </div>
            </div>
        </div>
        
        <div class="info-card">
            <h4>🛒 Ingredients</h4>
            <ul>
                ${recipe.ingredients.map(ing => `<li>${ing}</li>`).join('')}
            </ul>
        </div>
        
        <div class="info-card instructions">
            <h4>👨‍🍳 Instructions</h4>
            <ol>
                ${recipe.instructions.map(step => `<li>${step}</li>`).join('')}
            </ol>
        </div>
    `;
    
    resultsSection.style.display = 'none';
    detailSection.style.display = 'block';
}

function showResults() {
    const resultsSection = document.getElementById('results');
    const detailSection = document.getElementById('recipeDetail');
    
    detailSection.style.display = 'none';
    resultsSection.style.display = 'block';
}

// Event listeners
document.getElementById('ingredientInput').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        addIngredient();
    }
});

// Initialize
updateSearchButton();