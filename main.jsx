import React, { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import "./style.css";

const API = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

function App() {
  const [forecast, setForecast] = useState([]);
  const [books, setBooks] = useState([]);
  const [zones, setZones] = useState([]);
  const [metrics, setMetrics] = useState(null);
  const [status, setStatus] = useState("Connecting…");

  useEffect(() => {
    Promise.all([
      fetch(`${API}/api/forecast`).then(r => r.json()),
      fetch(`${API}/api/books`).then(r => r.json()),
      fetch(`${API}/api/zones`).then(r => r.json()),
      fetch(`${API}/api/metrics`).then(r => r.json())
    ]).then(([f,b,z,m]) => {
      setForecast(f.forecasts || []); setBooks(b); setZones(z); setMetrics(m);
      setStatus("API connected");
    }).catch(() => setStatus("API unavailable — start the backend"));
  }, []);

  return <div className="app">
    <header><div><div className="eyebrow">SMART CAMPUS INTELLIGENCE</div><h1>LIBR<span>Λ</span></h1>
      <p>Smart Library Occupancy & Resource Intelligence System</p></div>
      <div className="status">● {status}</div></header>
    <section className="hero"><div><div className="eyebrow">LIBRARY OVERVIEW</div>
      <h2>Make every study space count.</h2><p>Forecast crowding, anticipate book shortages and find a better place to study.</p></div>
      <div className="heroStat"><strong>350</strong><small>seat capacity reference</small></div></section>
    <section className="grid">
      <article className="panel"><h3>Occupancy forecasts</h3><p className="muted">Predicted occupied seats by horizon</p>
        {forecast.map(x=><div className="forecast" key={x.horizon}><span>{x.horizon}</span><div className="bar"><i style={{width:`${Math.min(100,x.occupied_seats/350*100)}%`}}/></div><b>{x.occupied_seats}</b></div>)}
      </article>
      <article className="panel"><h3>Model performance</h3><p className="muted">Demo chronological test metrics</p>
        {metrics && <div className="metricGrid"><div><b>{metrics.mae}</b><small>MAE</small></div><div><b>{metrics.rmse}</b><small>RMSE</small></div><div><b>{metrics.r2}</b><small>R²</small></div></div>}
        <p className="note">Model: {metrics?.model || "Loading"} · {metrics?.records || "—"} generated records</p>
      </article>
    </section>
    <section className="grid">
      <article className="panel"><h3>Book shortage alerts</h3>{books.map(b=><div className="book" key={b.title}>
        <div><b>{b.title}</b><small>Demand score {b.demand} · Shelf {b.shelf}</small></div>
        <span className={b.risk.toLowerCase()}>{b.risk} · +{b.order}</span></div>)}</article>
      <article className="panel"><h3>Recommended study zones</h3>{zones.map(z=><div className="zone" key={z.name}>
        <div><b>{z.name}</b><small>Floor {z.floor} · {z.crowding} crowding</small></div>
        <strong>{z.free_seats} <small>free seats</small></strong></div>)}</article>
    </section>
    <footer>LIBRΛ · Group 6 · Demo implementation · Privacy-first, count-based concept</footer>
  </div>;
}
createRoot(document.getElementById("root")).render(<App />);
