# Financial Insights & Analysis Platform

An app for stock analysis, portfolio tracking, and financial visualization.

## 🚀 Features
- Real-time stock data (prices, dividends, ratios) via yfinance
- Interactive candlestick charts with 20/50/200-day SMAs
- Portfolio tracking (add/update/delete positions, auto P&L)
- CSV export for all data
- Responsive web interface

## 🛠️ Tech Stack
- Backend: Python, Flask, pandas, numpy, yfinance
- Frontend: HTML, JavaScript, Plotly.js
- Data Source: Yahoo Finance API

## 📦 Quick Start
1. Install dependencies: `pip install -r requirements.txt`
2. Run the backend: `python app.py`
3. Open `index.html` in your browser

## 📊 API Endpoints
- GET /api/stock/<ticker> → stock data
- GET /api/portfolio → portfolio list
- POST /api/portfolio → add/update position
- DELETE /api/portfolio/<ticker> → remove position
- GET /api/portfolio/summary → portfolio summary
- POST /api/export/csv → export CSV

## ⚡ Config
- Time Periods: 1mo, 3mo, 6mo, 1y, 2y, 5y, max
- Intervals: 1d, 1wk, 1mo
- Moving Averages: 20, 50, 200

## 🔧 Troubleshooting
- Port busy → change port in app.py
- Missing deps → pip install -r requirements.txt
- No data → check ticker & internet
