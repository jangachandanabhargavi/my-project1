# Cure Skin - AI-Powered Skincare Recommendation System

A comprehensive full-stack web application that uses Machine Learning and AI to provide personalized skincare recommendations based on skin analysis, product ingredients, and user preferences.

## 🌟 Features

### 1. **AI-Powered Face Analysis**
- Upload images or capture via camera
- Detect skin type (Dry, Oily, Normal, Combination)
- Identify skin issues (Acne, Pimples, Dark Spots, Wrinkles)
- Real-time analysis using computer vision

### 2. **Smart Product Recommendations**
- Content-based filtering using cosine similarity
- Ingredient analysis and comparison
- Budget-friendly alternatives
- Premium product suggestions
- Personalized based on skin type and issues

### 3. **Intelligent Skincare Suggestions**
- Facewash, moisturizer, and sunscreen recommendations
- Global product suggestions with ratings
- Detailed ingredient breakdown
- Skin-type specific advice

### 4. **Budget-Based Filtering**
- Under ₹300 (Budget-friendly)
- ₹500–₹1000 (Mid-range)
- Premium range (₹1000+)
- Customizable price ranges

### 5. **Additional Features**
- AI chatbot for skincare advice
- Personalized morning & night skincare routines
- Product rating and ingredient analysis
- Responsive, modern UI design

## 🛠️ Technology Stack

- **Backend:** Python Flask
- **Machine Learning:** TensorFlow, OpenCV, Scikit-learn
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
- **Database:** MongoDB Atlas
- **Image Processing:** Pillow, NumPy
- **ML Algorithms:** TF-IDF, Cosine Similarity

## 📋 Prerequisites

- Python 3.8 or higher
- MongoDB Atlas account (free tier available)
- Modern web browser
- Camera (optional, for skin analysis)

## 🚀 Installation & Setup

### Option 1: Using Setup Script (Recommended)

```bash
# Make setup script executable
chmod +x setup.sh

# Run setup
./setup.sh

# Activate virtual environment
source venv/bin/activate

# Start the application
python app.py
```

### Option 2: Manual Setup

1. **Clone or download the project**
```bash
cd /Users/Srimacbookair/Desktop/IDP
```

2. **Create virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment**
```bash
# Copy example env file
cp .env.example .env

# Edit .env and add your MongoDB Atlas connection string
nano .env
```

5. **Run the application**
```bash
python app.py
```

6. **Access the application**
Open your browser and navigate to: `http://localhost:5000`

## 🔧 Configuration

### MongoDB Atlas Setup

1. Create a free MongoDB Atlas account at https://www.mongodb.com/cloud/atlas
2. Create a new cluster (free tier M0 is sufficient)
3. Create a database user
4. Whitelist your IP address (or use 0.0.0.0/0 for development)
5. Get your connection string
6. Update `.env` file:

```env
MONGO_URI=mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/cure_skin?retryWrites=true&w=majority
```

## 📁 Project Structure

```
IDP/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env.example          # Environment configuration example
├── setup.sh              # Setup script
│
├── db/
│   ├── __init__.py
│   └── database.py       # Database connection and models
│
├── ml/
│   ├── __init__.py
│   ├── skin_analyzer.py  # Skin analysis ML model
│   └── recommender.py    # Product recommendation engine
│
├── templates/
│   ├── index.html        # Homepage
│   ├── analyze.html      # Skin analysis page
│   ├── recommendations.html  # Product recommendations
│   ├── routine.html      # Skincare routine generator
│   └── chatbot.html      # AI chatbot interface
│
└── static/
    ├── css/
    │   ├── style.css     # Main stylesheet
    │   └── analyze.css   # Analysis page styles
    └── js/
        ├── main.js       # Main JavaScript
        ├── analyze.js    # Analysis functionality
        ├── recommendations.js  # Product recommendations
        ├── routine.js    # Routine generator
        └── chatbot.js    # Chatbot interface
```

## 🎯 Usage Guide

### 1. Skin Analysis
1. Navigate to "Skin Analysis"
2. Upload a photo or use camera
3. Click "Analyze Skin"
4. View results: skin type, issues, confidence level, and tips

### 2. Product Recommendations
1. Go to "Products" page
2. Use filters (budget, category, skin type)
3. Search for specific products or ingredients
4. Find alternatives to your current products
5. View budget-friendly and premium options

### 3. Skincare Routine
1. Visit "Routine" page
2. Select your skin type
3. Check your skin concerns
4. Click "Generate Routine"
5. View personalized morning and night routines

### 4. AI Chatbot
1. Open "Chatbot" page
2. Type your skincare question
3. Use quick question buttons for common queries
4. Get instant AI-powered advice

## 🔬 Machine Learning Features

### Skin Analysis Model
- Uses computer vision and image processing
- Analyzes skin texture, color, and patterns
- Detects blemishes, dark spots, and wrinkles
- Calculates confidence scores

### Recommendation Engine
- TF-IDF vectorization for ingredient analysis
- Cosine similarity for product matching
- Content-based filtering algorithm
- Multi-criteria ranking system

## 🎨 UI/UX Features

- Responsive design (mobile, tablet, desktop)
- Modern gradient backgrounds
- Smooth animations and transitions
- Intuitive navigation
- Interactive product cards
- Real-time loading indicators
- Camera integration for photo capture

## 🔐 Security

- File upload validation
- Size limits (16MB max)
- Environment variable protection
- MongoDB Atlas authentication
- CORS protection

## 📊 Sample Data

The application comes pre-loaded with sample skincare products including:
- Budget-friendly options (Himalaya, Simple, Cetaphil)
- Mid-range products (Minimalist, Plum, Neutrogena)
- Premium brands (Kiehl's, La Roche-Posay, Clinique, Estée Lauder)

## 🚀 Deployment

### Production Deployment (Heroku example)

```bash
# Install Heroku CLI tools
pip install gunicorn

# Create Procfile
echo "web: gunicorn app:app" > Procfile

# Deploy to Heroku
heroku create your-app-name
git push heroku main
```

### Environment Variables for Production
- Set `FLASK_ENV=production`
- Use strong `SECRET_KEY`
- Configure production MongoDB URI

## 🐛 Troubleshooting

### MongoDB Connection Issues
- Verify connection string in `.env`
- Check IP whitelist in MongoDB Atlas
- Ensure cluster is running

### Camera Not Working
- Grant camera permissions in browser
- Use HTTPS in production (required for camera access)
- Fallback to image upload

### Import Errors
- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

## 📝 Future Enhancements

- Deep learning model for more accurate skin analysis
- User authentication and profiles
- Save analysis history
- Product purchase links
- Reviews and ratings system
- Multi-language support
- Mobile app version
- Integration with e-commerce platforms

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues and pull requests.

## 📄 License

This project is open-source and available for educational purposes.

## 👨‍💻 Author

Built with ❤️ for skincare enthusiasts

---

**Need Help?** 
- Check the troubleshooting section
- Review the configuration files
- Ensure all dependencies are installed

**Enjoy using Cure Skin! 🌟**
