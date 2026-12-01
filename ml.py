"""Demo supervised-learning pipeline for occupancy and book demand."""
from datetime import datetime
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

def make_demo_data(n=6205, seed=42):
    rng = np.random.default_rng(seed)
    t = np.arange(n)
    hour = 7 + (t % 17)
    weekday = (t // 17) % 7
    exam = ((t // (17 * 30)) % 4 == 1).astype(int)
    holiday = (weekday == 6).astype(int)
    yesterday = 150 + 75*np.sin((hour-7)/16*np.pi) + 14*(weekday < 5) + 35*exam - 90*holiday
    previous = np.roll(yesterday, 1)
    noise = rng.normal(0, 13, n)
    occupancy = np.clip(yesterday + 0.30*(previous-yesterday) + noise, 8, 350)
    X = np.column_stack([
        hour, weekday, (t//(17*30))%12, (weekday>=5).astype(int),
        holiday, exam, np.sin(2*np.pi*hour/24), np.cos(2*np.pi*hour/24),
        np.sin(2*np.pi*weekday/7), np.cos(2*np.pi*weekday/7),
        np.roll(occupancy,1), np.roll(occupancy,2), np.roll(occupancy,3),
        np.roll(occupancy,17), pd_rolling(occupancy,3), pd_rolling(occupancy,6),
        np.abs(occupancy-pd_rolling(occupancy,3))
    ])
    X[:17, 10:14] = X[17, 10:14]
    return X.astype(float), occupancy.astype(float)

def pd_rolling(a, window):
    out = np.empty_like(a, dtype=float)
    for i in range(len(a)):
        out[i] = np.mean(a[max(0, i-window+1):i+1])
    return out

def train_model():
    X, y = make_demo_data()
    split1, split2 = int(.70*len(y)), int(.85*len(y))
    model = None
    try:
        from xgboost import XGBRegressor
        model = XGBRegressor(n_estimators=50, max_depth=6, learning_rate=.08,
                             objective="reg:squarederror", random_state=42)
        model_name = "XGBoost"
    except Exception:
        model = RandomForestRegressor(n_estimators=120, max_depth=9, random_state=42)
        model_name = "Random Forest fallback"
    model.fit(X[:split1], y[:split1])
    pred = model.predict(X[split2:])
    return model, {
        "model": model_name,
        "mae": round(float(mean_absolute_error(y[split2:], pred)), 2),
        "rmse": round(float(np.sqrt(mean_squared_error(y[split2:], pred))), 2),
        "r2": round(float(r2_score(y[split2:], pred)), 4),
        "records": len(y),
        "features": 17
    }

def forecast_demo(horizon=1):
    # Transparent demo forecast based on a synthetic daily profile.
    now = datetime.now()
    hour = now.hour
    base = 85 + 150*np.sin(np.pi*max(0, min(16, hour-7))/16)
    return max(0, min(350, round(base + 10*np.sin(horizon/3), 1)))
