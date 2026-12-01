from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .ml import train_model, forecast_demo

app = FastAPI(title="LIBRΛ Smart Library API", version="1.0.0-demo")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict to your deployed frontend domain in production.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

_model, _metrics = train_model()

class BookQuery(BaseModel):
    title: str
    shelf_count: int = 2
    recent_borrows: int = 5
    exam_week: bool = False

@app.get("/")
def root():
    return {"project": "LIBRΛ", "message": "Smart Library API is running"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/api/metrics")
def metrics():
    return _metrics

@app.get("/api/forecast")
def forecast():
    horizons = [0.5, 1, 3, 6, 24]
    return {
        "unit": "seats",
        "forecasts": [
            {"horizon": f"{h:g} hour" if h != .5 else "30 minutes",
             "occupied_seats": forecast_demo(h)}
            for h in horizons
        ],
        "capacity_reference": 350,
        "note": "Synthetic demonstration forecast; connect real sensor history for operational use."
    }

@app.get("/api/zones")
def zones():
    return [
        {"name": "Silent Study", "floor": 1, "free_seats": 18, "crowding": "Low", "score": 91},
        {"name": "Atrium", "floor": 1, "free_seats": 4, "crowding": "High", "score": 42},
        {"name": "Compute Lab", "floor": 2, "free_seats": 12, "crowding": "Medium", "score": 78},
        {"name": "Archives", "floor": 3, "free_seats": 9, "crowding": "Low", "score": 84},
    ]

@app.get("/api/books")
def books():
    return [
        {"title": "Principles of Neural Science", "demand": .88, "shelf": "1/5", "risk": "HIGH", "order": 2},
        {"title": "Quantum Machine Learning", "demand": .85, "shelf": "1/4", "risk": "HIGH", "order": 2},
        {"title": "Deep Learning: Foundations & Frontiers", "demand": .94, "shelf": "2/8", "risk": "MEDIUM", "order": 1},
        {"title": "Reinforcement Learning: An Introduction", "demand": .91, "shelf": "2/7", "risk": "MEDIUM", "order": 1},
    ]

@app.post("/api/book-risk")
def book_risk(q: BookQuery):
    demand = min(.99, .25 + q.recent_borrows*.06 + (0.2 if q.exam_week else 0))
    risk = "HIGH" if q.shelf_count <= 1 and demand >= .80 else (
        "MEDIUM" if q.shelf_count <= 2 and demand >= .65 else "LOW")
    return {"title": q.title, "predicted_demand": round(demand, 2), "risk": risk,
            "suggested_order": 2 if risk == "HIGH" else (1 if risk == "MEDIUM" else 0)}
