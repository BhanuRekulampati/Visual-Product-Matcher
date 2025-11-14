from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from models import ImageSimilarityModel
from database import Database
import base64
from io import BytesIO
from PIL import Image
import requests

app = Flask(__name__)
# Allow CORS from all origins (update in production with specific domain)
CORS(app, resources={r"/api/*": {"origins": "*"}})

# Initialize model and database
model = ImageSimilarityModel()
db = Database()

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

@app.route('/api/products', methods=['GET'])
def get_products():
    """Get all products"""
    try:
        products = db.get_all_products()
        return jsonify({'products': products, 'count': len(products)})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/search', methods=['POST'])
def search_similar():
    """Find similar products based on uploaded image"""
    try:
        data = request.json
        
        if not data or ('image' not in data and 'imageUrl' not in data):
            return jsonify({'error': 'No image provided'}), 400
        
        # Handle image URL
        if 'imageUrl' in data and data['imageUrl']:
            try:
                response = requests.get(data['imageUrl'], timeout=10)
                response.raise_for_status()
                image = Image.open(BytesIO(response.content))
            except Exception as e:
                return jsonify({'error': f'Failed to load image from URL: {str(e)}'}), 400
        
        # Handle base64 image
        elif 'image' in data:
            try:
                # Remove data URL prefix if present
                image_data = data['image']
                if ',' in image_data:
                    image_data = image_data.split(',')[1]
                
                image_bytes = base64.b64decode(image_data)
                image = Image.open(BytesIO(image_bytes))
            except Exception as e:
                return jsonify({'error': f'Failed to decode image: {str(e)}'}), 400
        
        # Convert to RGB if needed
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Get similar products
        results = model.find_similar_products(image, db, top_k=20)
        
        return jsonify({
            'results': results,
            'count': len(results)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """Get a specific product by ID"""
    try:
        product = db.get_product(product_id)
        if product:
            return jsonify(product)
        return jsonify({'error': 'Product not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Ensure data directory exists
    os.makedirs('data/images', exist_ok=True)
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)

