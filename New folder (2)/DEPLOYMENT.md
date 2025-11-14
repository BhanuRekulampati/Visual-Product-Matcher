# Deployment Guide

## Backend Deployment (Render/Railway/Railway)

### Option 1: Render

1. Create a new Web Service on Render
2. Connect your GitHub repository
3. Configure:
   - **Build Command**: `cd backend && pip install -r requirements.txt`
   - **Start Command**: `cd backend && python app.py`
   - **Environment**: Python 3
4. Add environment variable: `PORT` (Render sets this automatically)
5. Deploy

### Option 2: Railway

1. Create a new project on Railway
2. Connect your GitHub repository
3. Add a new service and select your repo
4. Railway will auto-detect Python
5. Set start command: `cd backend && python app.py`
6. Deploy

### Option 3: Heroku (if available)

1. Create a `Procfile` in the backend directory:
   ```
   web: python app.py
   ```
2. Deploy using Heroku CLI or GitHub integration

## Frontend Deployment (Vercel/Netlify)

### Option 1: Vercel

1. Import your GitHub repository to Vercel
2. Configure:
   - **Framework Preset**: Vite
   - **Root Directory**: `frontend`
   - **Build Command**: `npm run build`
   - **Output Directory**: `dist`
3. Add environment variable:
   - `VITE_API_URL`: Your backend URL (e.g., `https://your-backend.onrender.com`)
4. Deploy

### Option 2: Netlify

1. Import your GitHub repository to Netlify
2. Configure:
   - **Base directory**: `frontend`
   - **Build command**: `npm run build`
   - **Publish directory**: `frontend/dist`
3. Add environment variable:
   - `VITE_API_URL`: Your backend URL
4. Deploy

## Important Notes

- Ensure CORS is properly configured in `backend/app.py` for your frontend domain
- The backend needs to download product images during initialization - ensure internet access
- For production, consider using a proper database (PostgreSQL) instead of SQLite
- Update the `API_BASE_URL` in frontend to point to your deployed backend

## Testing Deployment

1. Backend health check: `https://your-backend-url.com/api/health`
2. Test image upload and search functionality
3. Verify CORS is working correctly

