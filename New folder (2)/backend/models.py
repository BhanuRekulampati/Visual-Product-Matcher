import numpy as np
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
from tensorflow.keras.preprocessing import image
import tensorflow as tf
from PIL import Image
import io

class ImageSimilarityModel:
    def __init__(self):
        """Initialize the MobileNetV2 model for feature extraction"""
        print("Loading MobileNetV2 model...")
        self.model = MobileNetV2(weights='imagenet', include_top=False, pooling='avg')
        print("Model loaded successfully!")
    
    def extract_features(self, img):
        """
        Extract feature vector from an image
        
        Args:
            img: PIL Image object
            
        Returns:
            numpy array of shape (1280,) containing image features
        """
        # Resize image to 224x224 (MobileNetV2 input size)
        img = img.resize((224, 224))
        
        # Convert PIL image to numpy array
        img_array = image.img_to_array(img)
        
        # Expand dimensions to create batch of 1
        img_array = np.expand_dims(img_array, axis=0)
        
        # Preprocess for MobileNetV2
        img_array = preprocess_input(img_array)
        
        # Extract features
        features = self.model.predict(img_array, verbose=0)
        
        # Flatten to 1D array
        return features.flatten()
    
    def cosine_similarity(self, vec1, vec2):
        """
        Calculate cosine similarity between two vectors
        
        Args:
            vec1, vec2: numpy arrays
            
        Returns:
            float: similarity score between 0 and 1
        """
        dot_product = np.dot(vec1, vec2)
        norm1 = np.linalg.norm(vec1)
        norm2 = np.linalg.norm(vec2)
        
        if norm1 == 0 or norm2 == 0:
            return 0.0
        
        similarity = dot_product / (norm1 * norm2)
        # Normalize to 0-1 range (cosine similarity is -1 to 1)
        return (similarity + 1) / 2
    
    def find_similar_products(self, query_image, database, top_k=20):
        """
        Find similar products to the query image
        
        Args:
            query_image: PIL Image object
            database: Database instance
            top_k: number of top results to return
            
        Returns:
            list of dicts with product info and similarity scores
        """
        # Extract features from query image
        query_features = self.extract_features(query_image)
        
        # Get all products with their features
        products = database.get_all_products()
        
        # Calculate similarities
        results = []
        for product in products:
            if 'features' in product and product['features'] is not None:
                product_features = np.array(product['features'])
                similarity = self.cosine_similarity(query_features, product_features)
                
                results.append({
                    'id': product['id'],
                    'name': product['name'],
                    'category': product['category'],
                    'price': product.get('price', 'N/A'),
                    'image_url': product.get('image_url', ''),
                    'similarity': float(similarity)
                })
        
        # Sort by similarity (descending)
        results.sort(key=lambda x: x['similarity'], reverse=True)
        
        # Return top k results
        return results[:top_k]

