from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
from pymongo import MongoClient
from bson.objectid import ObjectId
import os
import numpy as np
import base64
from datetime import datetime
import secrets

# Import ML modules
from ml.skin_analyzer import analyze_skin_image
from ml.recommender import get_product_recommendations, search_products_by_criteria
from db.database import get_database

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
CORS(app)

# Initialize database
db = get_database()

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/analyze', methods=['GET'])
def analyze_page():
    """Skin analysis page"""
    return render_template('analyze.html')

@app.route('/recommendations', methods=['GET'])
def recommendations_page():
    """Product recommendations page"""
    return render_template('recommendations.html')

@app.route('/chatbot', methods=['GET'])
def chatbot_page():
    """AI Chatbot page"""
    return render_template('chatbot.html')

@app.route('/routine', methods=['GET'])
def routine_page():
    """Skincare routine page"""
    return render_template('routine.html')

# ==================== API ENDPOINTS ====================

@app.route('/api/analyze-skin', methods=['POST'])
def analyze_skin():
    """Analyze uploaded skin image"""
    try:
        if 'image' not in request.files and 'image_data' not in request.json:
            return jsonify({'error': 'No image provided'}), 400
        
        if 'image_data' in request.json:
            # Handle base64 image data
            image_data = request.json['image_data']
            result = analyze_skin_image(image_data)
            return jsonify(result)
        else:
            # Handle file upload
            image_file = request.files['image']
            image_data = base64.b64encode(image_file.read()).decode('utf-8')
            result = analyze_skin_image(image_data)
            return jsonify(result)
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/recommend-products', methods=['POST'])
def recommend_products():
    """Get product recommendations based on skin analysis and preferences"""
    try:
        data = request.json
        skin_type = data.get('skin_type', 'Normal')
        skin_issues = data.get('skin_issues', [])
        budget_range = data.get('budget_range', 'all')
        category = data.get('category', 'all')
        current_product = data.get('current_product', None)
        
        recommendations = get_product_recommendations(
            skin_type=skin_type,
            skin_issues=skin_issues,
            budget_range=budget_range,
            category=category,
            current_product=current_product
        )
        
        return jsonify(recommendations)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/search-products', methods=['GET'])
def search_products():
    """Search products by name or ingredients"""
    try:
        query = request.args.get('q', '')
        category = request.args.get('category', 'all')
        budget_range = request.args.get('budget', 'all')
        
        products = search_products_by_criteria(query, category, budget_range)
        return jsonify({'products': products})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/get-routine', methods=['POST'])
def get_routine():
    """Generate personalized skincare routine"""
    try:
        data = request.json
        skin_type = data.get('skin_type', 'Normal')
        skin_issues = data.get('skin_issues', [])
        time = data.get('time', 'morning')  # morning or night
        
        routine = generate_skincare_routine(skin_type, skin_issues, time)
        return jsonify(routine)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/chatbot', methods=['POST'])
def chatbot_response():
    """AI Chatbot for skincare advice"""
    try:
        data = request.json
        message = data.get('message', '')
        
        response = get_chatbot_response(message)
        return jsonify({'response': response})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/save-analysis', methods=['POST'])
def save_analysis():
    """Save skin analysis to database"""
    try:
        data = request.json
        analysis_data = {
            'user_id': session.get('user_id', 'anonymous'),
            'skin_type': data.get('skin_type'),
            'skin_issues': data.get('skin_issues', []),
            'confidence': data.get('confidence', 0),
            'timestamp': datetime.utcnow()
        }
        
        result = db.analyses.insert_one(analysis_data)
        return jsonify({'success': True, 'analysis_id': str(result.inserted_id)})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== HELPER FUNCTIONS ====================

def generate_skincare_routine(skin_type, skin_issues, time):
    """Generate personalized skincare routine"""
    routines = {
        'morning': {
            'Dry': [
                {'step': 1, 'action': 'Gentle Cleanser', 'description': 'Use a hydrating, cream-based cleanser'},
                {'step': 2, 'action': 'Toner', 'description': 'Alcohol-free hydrating toner'},
                {'step': 3, 'action': 'Serum', 'description': 'Hyaluronic Acid serum for hydration'},
                {'step': 4, 'action': 'Moisturizer', 'description': 'Rich, nourishing moisturizer'},
                {'step': 5, 'action': 'Sunscreen', 'description': 'SPF 50, moisturizing formula'}
            ],
            'Oily': [
                {'step': 1, 'action': 'Foaming Cleanser', 'description': 'Oil-control foaming face wash'},
                {'step': 2, 'action': 'Toner', 'description': 'Niacinamide or BHA toner'},
                {'step': 3, 'action': 'Serum', 'description': 'Niacinamide serum for oil control'},
                {'step': 4, 'action': 'Moisturizer', 'description': 'Lightweight, oil-free gel moisturizer'},
                {'step': 5, 'action': 'Sunscreen', 'description': 'SPF 50, matte finish, non-comedogenic'}
            ],
            'Normal': [
                {'step': 1, 'action': 'Gentle Cleanser', 'description': 'pH-balanced face wash'},
                {'step': 2, 'action': 'Toner', 'description': 'Balancing toner'},
                {'step': 3, 'action': 'Serum', 'description': 'Vitamin C serum for glow'},
                {'step': 4, 'action': 'Moisturizer', 'description': 'Lightweight moisturizer'},
                {'step': 5, 'action': 'Sunscreen', 'description': 'SPF 50 broad spectrum'}
            ],
            'Combination': [
                {'step': 1, 'action': 'Gel Cleanser', 'description': 'Balancing gel cleanser'},
                {'step': 2, 'action': 'Toner', 'description': 'Pore-minimizing toner'},
                {'step': 3, 'action': 'Serum', 'description': 'Balancing serum'},
                {'step': 4, 'action': 'Moisturizer', 'description': 'Lightweight lotion'},
                {'step': 5, 'action': 'Sunscreen', 'description': 'SPF 50, suitable for combination skin'}
            ]
        },
        'night': {
            'Dry': [
                {'step': 1, 'action': 'Oil Cleanser', 'description': 'Cleansing oil to remove makeup'},
                {'step': 2, 'action': 'Gentle Cleanser', 'description': 'Hydrating cream cleanser'},
                {'step': 3, 'action': 'Exfoliant', 'description': 'Gentle AHA 2-3 times per week'},
                {'step': 4, 'action': 'Essence', 'description': 'Hydrating essence'},
                {'step': 5, 'action': 'Serum', 'description': 'Retinol or peptide serum'},
                {'step': 6, 'action': 'Night Cream', 'description': 'Rich, nourishing night cream'},
                {'step': 7, 'action': 'Face Oil', 'description': 'Rosehip or argan oil'}
            ],
            'Oily': [
                {'step': 1, 'action': 'Double Cleanse', 'description': 'Oil cleanser + foaming cleanser'},
                {'step': 2, 'action': 'Exfoliant', 'description': 'BHA 2-3 times per week'},
                {'step': 3, 'action': 'Essence', 'description': 'Lightweight hydrating essence'},
                {'step': 4, 'action': 'Serum', 'description': 'Retinol or niacinamide serum'},
                {'step': 5, 'action': 'Gel Moisturizer', 'description': 'Oil-free night gel'},
                {'step': 6, 'action': 'Spot Treatment', 'description': 'Acne treatment if needed'}
            ],
            'Normal': [
                {'step': 1, 'action': 'Cleanser', 'description': 'Gentle cleanser'},
                {'step': 2, 'action': 'Exfoliant', 'description': 'Gentle exfoliant 2-3 times per week'},
                {'step': 3, 'action': 'Essence', 'description': 'Hydrating essence'},
                {'step': 4, 'action': 'Serum', 'description': 'Anti-aging or brightening serum'},
                {'step': 5, 'action': 'Moisturizer', 'description': 'Nourishing night cream'}
            ],
            'Combination': [
                {'step': 1, 'action': 'Double Cleanse', 'description': 'Oil cleanser + gel cleanser'},
                {'step': 2, 'action': 'Exfoliant', 'description': 'AHA/BHA combination'},
                {'step': 3, 'action': 'Essence', 'description': 'Balancing essence'},
                {'step': 4, 'action': 'Serum', 'description': 'Targeted treatment serum'},
                {'step': 5, 'action': 'Moisturizer', 'description': 'Lightweight night moisturizer'}
            ]
        }
    }
    
    base_routine = routines.get(time, {}).get(skin_type, routines[time]['Normal'])
    
    # Add specific treatments based on skin issues
    additional_steps = []
    if 'Acne' in skin_issues or 'Pimples' in skin_issues:
        additional_steps.append({
            'step': len(base_routine) + 1,
            'action': 'Acne Treatment',
            'description': 'Benzoyl peroxide or salicylic acid spot treatment'
        })
    
    if 'Dark Spots' in skin_issues:
        additional_steps.append({
            'step': len(base_routine) + 1,
            'action': 'Brightening Treatment',
            'description': 'Vitamin C or kojic acid serum for dark spots'
        })
    
    if 'Wrinkles' in skin_issues:
        additional_steps.append({
            'step': len(base_routine) + 1,
            'action': 'Anti-Aging Treatment',
            'description': 'Retinol or peptide-based anti-aging serum'
        })
    
    return {
        'skin_type': skin_type,
        'time': time,
        'routine': base_routine + additional_steps
    }

def get_chatbot_response(message):
    """Simple rule-based chatbot for skincare advice"""
    message = message.lower()
    
    # Keyword-based responses
    if any(word in message for word in ['acne', 'pimple', 'breakout']):
        return "For acne, I recommend: 1) Use a gentle cleanser twice daily, 2) Apply benzoyl peroxide or salicylic acid treatment, 3) Don't touch or pop pimples, 4) Keep your skin hydrated with oil-free moisturizer. Would you like specific product recommendations?"
    
    elif any(word in message for word in ['dry', 'dryness', 'flaky']):
        return "For dry skin: 1) Use a cream-based gentle cleanser, 2) Apply hyaluronic acid serum on damp skin, 3) Use a rich moisturizer with ceramides, 4) Don't skip sunscreen, 5) Consider using a humidifier. Would you like product suggestions?"
    
    elif any(word in message for word in ['oily', 'greasy', 'shine']):
        return "For oily skin: 1) Use a foaming cleanser, 2) Apply niacinamide serum to control oil, 3) Use lightweight gel moisturizer, 4) Choose matte-finish sunscreen, 5) Blot throughout the day instead of washing. Need product recommendations?"
    
    elif any(word in message for word in ['sunscreen', 'sun', 'spf']):
        return "Sunscreen is crucial! For oily skin, choose gel-based SPF 50 with matte finish. For dry skin, go for moisturizing formulas. Reapply every 2-3 hours when outdoors. Would you like specific sunscreen recommendations?"
    
    elif any(word in message for word in ['moisturizer', 'moisturise', 'hydrate']):
        return "Moisturizer is essential for all skin types! Oily skin needs lightweight gel moisturizers, while dry skin benefits from rich creams with ceramides and hyaluronic acid. What's your skin type? I can suggest specific products."
    
    elif any(word in message for word in ['routine', 'order', 'steps']):
        return "A basic skincare routine: Morning - Cleanser → Toner → Serum → Moisturizer → Sunscreen. Night - Double cleanse → Toner → Treatment/Retinol → Moisturizer/Night Cream. Exfoliate 2-3 times per week. Would you like a personalized routine?"
    
    elif any(word in message for word in ['dark spots', 'pigmentation', 'marks']):
        return "For dark spots and pigmentation: 1) Use Vitamin C serum in the morning, 2) Apply sunscreen daily (crucial!), 3) Use niacinamide or kojic acid, 4) Consider retinol at night, 5) Be patient - results take 4-8 weeks. Want product suggestions?"
    
    elif any(word in message for word in ['wrinkle', 'aging', 'fine lines']):
        return "For anti-aging: 1) Start with retinol (build tolerance gradually), 2) Use peptide serums, 3) Apply eye cream, 4) Never skip sunscreen, 5) Stay hydrated. Prevention is better than cure! Need specific product recommendations?"
    
    elif any(word in message for word in ['budget', 'affordable', 'cheap', 'price']):
        return "Great skincare doesn't have to be expensive! There are excellent budget-friendly options under ₹300-₹500. Cetaphil, Simple, and Minimalist offer quality products at affordable prices. What product are you looking for?"
    
    elif any(word in message for word in ['hello', 'hi', 'hey']):
        return "Hello! 👋 I'm your Care Match assistant. I can help you with skincare advice, product recommendations, or create a personalized routine. What would you like help with?"
    
    else:
        return "That's a great question! For personalized skincare advice, try uploading your photo for skin analysis, or tell me about your specific skin concerns. I can also recommend products based on your needs and budget!"

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
