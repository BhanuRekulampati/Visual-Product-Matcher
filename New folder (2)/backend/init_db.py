"""
Initialize the product database with sample products.
This script creates 50+ products with images and metadata.
"""
import os
import sys
from database import Database
from models import ImageSimilarityModel
from PIL import Image
import requests
import json

# Sample product data - using placeholder images from Unsplash/Pexels
PRODUCTS = [
    # Electronics
    {"name": "Wireless Headphones", "category": "Electronics", "price": "$99.99", "image_url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400"},
    {"name": "Smart Watch", "category": "Electronics", "price": "$249.99", "image_url": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400"},
    {"name": "Laptop", "category": "Electronics", "price": "$899.99", "image_url": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=400"},
    {"name": "Smartphone", "category": "Electronics", "price": "$699.99", "image_url": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=400"},
    {"name": "Tablet", "category": "Electronics", "price": "$399.99", "image_url": "https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?w=400"},
    {"name": "Gaming Mouse", "category": "Electronics", "price": "$49.99", "image_url": "https://images.unsplash.com/photo-1527814050087-3793815479db?w=400"},
    {"name": "Mechanical Keyboard", "category": "Electronics", "price": "$129.99", "image_url": "https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=400"},
    {"name": "Webcam", "category": "Electronics", "price": "$79.99", "image_url": "https://images.unsplash.com/photo-1587825140708-dfaf72ae4b04?w=400"},
    {"name": "Bluetooth Speaker", "category": "Electronics", "price": "$59.99", "image_url": "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=400"},
    {"name": "USB-C Hub", "category": "Electronics", "price": "$39.99", "image_url": "https://images.unsplash.com/photo-1625842268584-8f3296236761?w=400"},
    
    # Clothing
    {"name": "Denim Jacket", "category": "Clothing", "price": "$79.99", "image_url": "https://images.unsplash.com/photo-1551028719-00167b16eac5?w=400"},
    {"name": "Sneakers", "category": "Clothing", "price": "$89.99", "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400"},
    {"name": "Backpack", "category": "Clothing", "price": "$49.99", "image_url": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400"},
    {"name": "Sunglasses", "category": "Clothing", "price": "$29.99", "image_url": "https://images.unsplash.com/photo-1511499767150-a48a237f0083?w=400"},
    {"name": "Baseball Cap", "category": "Clothing", "price": "$24.99", "image_url": "https://images.unsplash.com/photo-1588850561407-ed78c282e89b?w=400"},
    {"name": "Leather Boots", "category": "Clothing", "price": "$149.99", "image_url": "https://images.unsplash.com/photo-1544966503-7cc75be0e832?w=400"},
    {"name": "Winter Coat", "category": "Clothing", "price": "$199.99", "image_url": "https://images.unsplash.com/photo-1539533018447-63fcce2678e3?w=400"},
    {"name": "Running Shoes", "category": "Clothing", "price": "$119.99", "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400"},
    {"name": "T-Shirt", "category": "Clothing", "price": "$19.99", "image_url": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400"},
    {"name": "Jeans", "category": "Clothing", "price": "$59.99", "image_url": "https://images.unsplash.com/photo-1542272604-787c3835535d?w=400"},
    
    # Home & Kitchen
    {"name": "Coffee Maker", "category": "Home & Kitchen", "price": "$89.99", "image_url": "https://images.unsplash.com/photo-1517487881594-2787fef5ebf7?w=400"},
    {"name": "Desk Lamp", "category": "Home & Kitchen", "price": "$34.99", "image_url": "https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=400"},
    {"name": "Plant Pot", "category": "Home & Kitchen", "price": "$24.99", "image_url": "https://images.unsplash.com/photo-1485955900006-10f4d324d411?w=400"},
    {"name": "Throw Pillow", "category": "Home & Kitchen", "price": "$19.99", "image_url": "https://images.unsplash.com/photo-1584100936595-8f3e5d824d3b?w=400"},
    {"name": "Wall Clock", "category": "Home & Kitchen", "price": "$39.99", "image_url": "https://images.unsplash.com/photo-1517142089942-ba376ce32a2e?w=400"},
    {"name": "Vase", "category": "Home & Kitchen", "price": "$29.99", "image_url": "https://images.unsplash.com/photo-1578662996442-48f60103fc96?w=400"},
    {"name": "Candle Holder", "category": "Home & Kitchen", "price": "$14.99", "image_url": "https://images.unsplash.com/photo-1603561596110-67e23e05f4e0?w=400"},
    {"name": "Picture Frame", "category": "Home & Kitchen", "price": "$12.99", "image_url": "https://images.unsplash.com/photo-1513475382585-d06e58bcb0e0?w=400"},
    {"name": "Mirror", "category": "Home & Kitchen", "price": "$49.99", "image_url": "https://images.unsplash.com/photo-1551836022-d5d88e9218df?w=400"},
    {"name": "Rug", "category": "Home & Kitchen", "price": "$79.99", "image_url": "https://images.unsplash.com/photo-1556228578-0d85b1a4d571?w=400"},
    
    # Sports & Outdoors
    {"name": "Yoga Mat", "category": "Sports & Outdoors", "price": "$29.99", "image_url": "https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f?w=400"},
    {"name": "Dumbbells", "category": "Sports & Outdoors", "price": "$49.99", "image_url": "https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400"},
    {"name": "Bicycle", "category": "Sports & Outdoors", "price": "$299.99", "image_url": "https://images.unsplash.com/photo-1558618047-3c8c76ca7d13?w=400"},
    {"name": "Tennis Racket", "category": "Sports & Outdoors", "price": "$89.99", "image_url": "https://images.unsplash.com/photo-1622163642999-8bd9b8b8b8b8?w=400"},
    {"name": "Basketball", "category": "Sports & Outdoors", "price": "$24.99", "image_url": "https://images.unsplash.com/photo-1546519638-68e109498ffc?w=400"},
    {"name": "Water Bottle", "category": "Sports & Outdoors", "price": "$19.99", "image_url": "https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=400"},
    {"name": "Fitness Tracker", "category": "Sports & Outdoors", "price": "$79.99", "image_url": "https://images.unsplash.com/photo-1579586337278-3befd40fd17a?w=400"},
    {"name": "Tent", "category": "Sports & Outdoors", "price": "$149.99", "image_url": "https://images.unsplash.com/photo-1478131143081-80f7f84ca84d?w=400"},
    {"name": "Hiking Boots", "category": "Sports & Outdoors", "price": "$129.99", "image_url": "https://images.unsplash.com/photo-1544966503-7cc75be0e832?w=400"},
    {"name": "Camping Chair", "category": "Sports & Outdoors", "price": "$39.99", "image_url": "https://images.unsplash.com/photo-1504280390367-361c6d9f38f4?w=400"},
    
    # Books & Media
    {"name": "Novel", "category": "Books & Media", "price": "$14.99", "image_url": "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=400"},
    {"name": "Notebook", "category": "Books & Media", "price": "$9.99", "image_url": "https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=400"},
    {"name": "Pen Set", "category": "Books & Media", "price": "$12.99", "image_url": "https://images.unsplash.com/photo-1583484963886-cce2f3a3e3a9?w=400"},
    {"name": "Bookmark", "category": "Books & Media", "price": "$4.99", "image_url": "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=400"},
    {"name": "Reading Glasses", "category": "Books & Media", "price": "$19.99", "image_url": "https://images.unsplash.com/photo-1574258495973-f010dfbb5371?w=400"},
    
    # Beauty & Personal Care
    {"name": "Perfume", "category": "Beauty & Personal Care", "price": "$59.99", "image_url": "https://images.unsplash.com/photo-1541643600914-78b084683601?w=400"},
    {"name": "Skincare Set", "category": "Beauty & Personal Care", "price": "$49.99", "image_url": "https://images.unsplash.com/photo-1556229010-6c3f2c9ca5f8?w=400"},
    {"name": "Hairbrush", "category": "Beauty & Personal Care", "price": "$14.99", "image_url": "https://images.unsplash.com/photo-1522338242992-e1a54906a8da?w=400"},
    {"name": "Makeup Mirror", "category": "Beauty & Personal Care", "price": "$29.99", "image_url": "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=400"},
    {"name": "Shampoo", "category": "Beauty & Personal Care", "price": "$12.99", "image_url": "https://images.unsplash.com/photo-1556228578-0d85b1a4d571?w=400"},
    
    # Toys & Games
    {"name": "Board Game", "category": "Toys & Games", "price": "$34.99", "image_url": "https://images.unsplash.com/photo-1606092195730-5d7b9af1efc5?w=400"},
    {"name": "Puzzle", "category": "Toys & Games", "price": "$19.99", "image_url": "https://images.unsplash.com/photo-1611523658823-9f3c0b0a5c0a?w=400"},
    {"name": "Action Figure", "category": "Toys & Games", "price": "$24.99", "image_url": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=400"},
    {"name": "RC Car", "category": "Toys & Games", "price": "$49.99", "image_url": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=400"},
    {"name": "Building Blocks", "category": "Toys & Games", "price": "$29.99", "image_url": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=400"},
]

def download_image(url, save_path):
    """Download an image from URL"""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        with open(save_path, 'wb') as f:
            f.write(response.content)
        return True
    except Exception as e:
        print(f"Warning: Could not download image from {url}: {e}")
        return False

def main():
    """Initialize the database with products"""
    print("Initializing product database...")
    
    db = Database()
    model = ImageSimilarityModel()
    
    # Clear existing products
    db.clear_products()
    print("Cleared existing products.")
    
    # Add products
    os.makedirs('data/images', exist_ok=True)
    
    for idx, product in enumerate(PRODUCTS, 1):
        print(f"Processing product {idx}/{len(PRODUCTS)}: {product['name']}")
        
        image_path = f"data/images/product_{idx}.jpg"
        image_url = product['image_url']
        
        # Try to download image
        image_downloaded = download_image(image_url, image_path)
        
        features = None
        if image_downloaded:
            try:
                # Load and process image
                img = Image.open(image_path)
                if img.mode != 'RGB':
                    img = img.convert('RGB')
                
                # Extract features
                features = model.extract_features(img)
                print(f"  ✓ Extracted features for {product['name']}")
            except Exception as e:
                print(f"  ✗ Failed to extract features: {e}")
        
        # Add to database
        product_id = db.add_product(
            name=product['name'],
            category=product['category'],
            price=product['price'],
            image_url=image_url,
            image_path=image_path if image_downloaded else None,
            features=features,
            metadata={'description': f"Sample {product['category']} product"}
        )
        
        print(f"  ✓ Added product ID: {product_id}")
    
    print(f"\n✓ Database initialized with {len(PRODUCTS)} products!")
    print("You can now start the Flask server with: python app.py")

if __name__ == '__main__':
    main()

