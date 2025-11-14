# Approach Write-up

## Visual Product Matcher - Technical Approach

The application uses a deep learning-based approach for visual product matching:

**Feature Extraction**: MobileNetV2, a lightweight pre-trained convolutional neural network, extracts 1280-dimensional feature vectors from product images. This captures visual characteristics like color, texture, shape, and patterns without requiring custom training data.

**Similarity Matching**: Cosine similarity compares feature vectors between the query image and all products in the database. The similarity score (0-1) indicates visual resemblance, with higher scores representing more similar products.

**Architecture**: The system follows a client-server architecture with a React frontend and Flask backend. The backend pre-processes all product images to extract features, storing them in SQLite for fast retrieval. When a user uploads an image, the backend extracts its features and compares against pre-computed product features in real-time.

**Optimization**: Feature vectors are pre-computed during database initialization, enabling sub-second search responses. The lightweight MobileNetV2 model balances accuracy and speed, making it suitable for free hosting platforms with limited resources.

This approach provides accurate visual matching without requiring labeled training data or expensive GPU infrastructure, making it ideal for deployment on free hosting services.

