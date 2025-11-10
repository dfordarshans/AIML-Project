# 🍳 Smart Cooking Assistant

An AI-powered web application that recommends recipes based on available ingredients using machine learning and natural language processing.

## 🚀 Features

- **Ingredient-Based Recommendations**: Input your available ingredients and get personalized recipe suggestions
- **AI-Powered Matching**: Uses TF-IDF vectorization and cosine similarity for intelligent recipe matching
- **Detailed Recipe Information**: Complete cooking instructions, prep time, nutrition facts
- **Responsive Design**: Works seamlessly on desktop and mobile devices
- **Real-time Search**: Instant recipe recommendations as you add ingredients

## 🛠️ Technologies Used

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **AI/ML**: scikit-learn, TF-IDF Vectorization, Cosine Similarity
- **Data Processing**: pandas, numpy

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd aiml_final
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open your browser**
   Navigate to `http://localhost:5000`

## 🎯 How to Use

1. **Add Ingredients**: Type ingredients you have available and click "Add"
2. **Search Recipes**: Click "Find Recipes" to get AI-powered recommendations
3. **View Details**: Click on any recipe card to see full instructions and nutrition info
4. **Cook & Enjoy**: Follow the step-by-step instructions

## 🧠 AI/ML Implementation

The system uses:
- **TF-IDF Vectorization** to convert ingredient lists into numerical vectors
- **Cosine Similarity** to find recipes with the highest ingredient match
- **Similarity Scoring** to rank recommendations by relevance

## 📁 Project Structure

```
aiml_final/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Main HTML template
├── static/
│   ├── css/
│   │   └── style.css     # Styling
│   └── js/
│       └── app.js        # Frontend JavaScript
└── README.md             # Documentation
```

## 🔮 Future Enhancements

- Integration with external recipe APIs (Spoonacular, Edamam)
- Voice assistant for hands-free cooking
- User accounts and favorite recipes
- Advanced dietary filters (vegetarian, gluten-free, etc.)
- Larger recipe database with more cuisines
- Shopping list generation

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.