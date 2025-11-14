# Visual Product Matcher

A web application that helps users find visually similar products based on uploaded images.

## Features

- **Image Upload**: Support both file upload and image URL input
- **Visual Search**: Find visually similar products from a database of 50+ products
- **Filtering**: Filter results by similarity score
- **Responsive Design**: Mobile-friendly interface
- **Real-time Processing**: Fast image similarity matching using pre-trained models

## Tech Stack

- **Frontend**: React + Vite, Tailwind CSS
- **Backend**: Python Flask
- **Image Similarity**: TensorFlow/Keras with MobileNetV2 for feature extraction
- **Database**: SQLite with product metadata

## Setup Instructions

### Prerequisites
- Node.js (v16 or higher)
- Python 3.8 or higher
- pip

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
- Windows: `venv\Scripts\activate`
- Mac/Linux: `source venv/bin/activate`

4. Install dependencies:
```bash
pip install -r requirements.txt
```

   **Note**: TensorFlow installation may take a few minutes. On some systems, you may need to install additional dependencies.

5. Initialize the database (this downloads product images and extracts features):
```bash
python init_db.py
```

   **Note**: This step may take 5-10 minutes as it downloads images and processes them. Ensure you have an active internet connection.

6. Start the server:
```bash
python app.py
```

The backend will run on `http://localhost:5000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will run on `http://localhost:5173`

## Project Structure

```
.
├── backend/
│   ├── app.py              # Flask application
│   ├── models.py           # Image similarity model
│   ├── database.py         # Database operations
│   ├── init_db.py          # Initialize database with products
│   ├── requirements.txt    # Python dependencies
│   └── data/               # Product images and data
├── frontend/
│   ├── src/
│   │   ├── App.jsx         # Main app component
│   │   ├── components/     # React components
│   │   └── utils/          # Utility functions
│   ├── package.json
│   └── vite.config.js
└── README.md
```

## Approach

See [APPROACH.md](APPROACH.md) for a detailed technical write-up (200 words max as per requirements).

**Summary**: The application uses MobileNetV2 (pre-trained CNN) to extract 1280-dimensional feature vectors from images. Cosine similarity compares query images against a pre-processed database of 50+ products, enabling fast visual matching without custom training data.

## Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed deployment instructions.

**Quick Start**:
- **Backend**: Deploy to Render/Railway with `cd backend && pip install -r requirements.txt && python init_db.py && python app.py`
- **Frontend**: Deploy to Vercel/Netlify with build command `npm run build` and output directory `dist`

## License

MIT

