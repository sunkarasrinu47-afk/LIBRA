# LIBRΛ — Smart Library Occupancy & Resource Intelligence System

A runnable starter implementation based on the LIBRΛ project report.

## Features
- FastAPI backend with occupancy forecast and book-demand endpoints
- Supervised ML examples: XGBoost (when installed) with Random Forest fallback
- Synthetic demo dataset (the report explicitly describes its training data as modelled)
- Study-zone recommendation endpoint
- React + Vite dashboard
- SQLite for simple local development

> Important: This is a working demo/scaffold, not the original full implementation described in the report. It uses generated demo data and does not connect to physical ESP32/IR/PIR/RFID sensors. Replace the demo data with real campus data before claiming live-campus accuracy.

## Run locally

### 1. Backend
```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
API docs: http://127.0.0.1:8000/docs

### 2. Frontend
Open a second terminal:
```bash
cd frontend
npm install
npm run dev
```
Open the URL printed by Vite (usually http://localhost:5173).

## Environment
Frontend uses `VITE_API_URL` (defaults to http://127.0.0.1:8000).

## Deploy
- Backend: deploy `backend` as a Python web service; start command:
  `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- Frontend: deploy `frontend` as a static/Vite site; build command `npm run build`, publish directory `dist`; set `VITE_API_URL` to the deployed backend URL.
- For production, configure CORS to your frontend domain and use PostgreSQL rather than the demo SQLite database.
