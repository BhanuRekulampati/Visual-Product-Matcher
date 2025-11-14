import sqlite3
import json
import os
import numpy as np

class Database:
    def __init__(self, db_path='data/products.db'):
        """Initialize database connection"""
        self.db_path = db_path
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.init_database()
    
    def init_database(self):
        """Create database tables if they don't exist"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                price TEXT,
                image_url TEXT,
                image_path TEXT,
                features TEXT,
                metadata TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_product(self, name, category, price, image_url, image_path, features=None, metadata=None):
        """Add a product to the database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        features_json = None
        if features is not None:
            features_json = json.dumps(features.tolist() if isinstance(features, np.ndarray) else features)
        
        metadata_json = json.dumps(metadata) if metadata else None
        
        cursor.execute('''
            INSERT INTO products (name, category, price, image_url, image_path, features, metadata)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (name, category, price, image_url, image_path, features_json, metadata_json))
        
        conn.commit()
        product_id = cursor.lastrowid
        conn.close()
        return product_id
    
    def get_all_products(self):
        """Get all products with their features"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM products')
        rows = cursor.fetchall()
        
        products = []
        for row in rows:
            features = None
            if row[6]:  # features column
                try:
                    features = np.array(json.loads(row[6]))
                except:
                    pass
            
            metadata = None
            if row[7]:  # metadata column
                try:
                    metadata = json.loads(row[7])
                except:
                    pass
            
            products.append({
                'id': row[0],
                'name': row[1],
                'category': row[2],
                'price': row[3],
                'image_url': row[4],
                'image_path': row[5],
                'features': features,
                'metadata': metadata
            })
        
        conn.close()
        return products
    
    def get_product(self, product_id):
        """Get a specific product by ID"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM products WHERE id = ?', (product_id,))
        row = cursor.fetchone()
        
        if not row:
            conn.close()
            return None
        
        features = None
        if row[6]:
            try:
                features = np.array(json.loads(row[6]))
            except:
                pass
        
        metadata = None
        if row[7]:
            try:
                metadata = json.loads(row[7])
            except:
                pass
        
        product = {
            'id': row[0],
            'name': row[1],
            'category': row[2],
            'price': row[3],
            'image_url': row[4],
            'image_path': row[5],
            'features': features,
            'metadata': metadata
        }
        
        conn.close()
        return product
    
    def update_product_features(self, product_id, features):
        """Update features for a product"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        features_json = json.dumps(features.tolist() if isinstance(features, np.ndarray) else features)
        
        cursor.execute('''
            UPDATE products SET features = ? WHERE id = ?
        ''', (features_json, product_id))
        
        conn.commit()
        conn.close()
    
    def clear_products(self):
        """Clear all products (for reinitialization)"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM products')
        conn.commit()
        conn.close()

