#!/usr/bin/env python3
"""
Financial Insights Platform - Simplified Single File Version
A comprehensive tool for stock analysis, portfolio tracking, and financial data visualization.
"""

import json
import pandas as pd
import numpy as np
import yfinance as yf
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from io import StringIO
import os

app = Flask(__name__)
CORS(app)

# Simple file-based portfolio storage
PORTFOLIO_FILE = "portfolio.json"

def load_portfolio():
    """Load portfolio from JSON file"""
    if os.path.exists(PORTFOLIO_FILE):
        with open(PORTFOLIO_FILE, 'r') as f:
            return json.load(f)
    return {"positions": []}

def save_portfolio(portfolio):
    """Save portfolio to JSON file"""
    with open(PORTFOLIO_FILE, 'w') as f:
        json.dump(portfolio, f, indent=2)

def get_stock_data(ticker, period="1y", interval="1d"):
    """Get stock price data with moving averages"""
    try:
        t = yf.Ticker(ticker)
        df = t.history(period=period, interval=interval, auto_adjust=False)
        if df.empty:
            return None
        
        # Rename columns for consistency
        df = df.rename(columns={
            "Open": "open", "High": "high", "Low": "low", 
            "Close": "close", "Volume": "volume"
        })
        
        # Calculate moving averages
        for window in [20, 50, 200]:
            df[f"sma_{window}"] = df["close"].rolling(window).mean()
        
        # Reset index and format dates
        df = df.reset_index()
        df["date"] = df["Date"].dt.strftime("%Y-%m-%d")
        df = df.drop("Date", axis=1)
        
        # Handle NaN values before converting to JSON
        df = df.replace([np.inf, -np.inf], np.nan)
        
        # Convert all NaN values to None for JSON compatibility
        for col in df.columns:
            df[col] = df[col].replace([np.nan, np.inf, -np.inf], None)
        
        result = df.to_dict(orient="records")
        print(f"Debug: Returning {len(result)} price records for {ticker}")
        if result:
            print(f"Debug: First record keys: {list(result[0].keys())}")
            # Check for any remaining NaN values
            sample_record = result[0]
            for key, value in sample_record.items():
                if pd.isna(value) if hasattr(pd, 'isna') else (value != value):  # Check for NaN
                    print(f"Warning: Found NaN in {key}: {value}")
        return result
    except Exception as e:
        print(f"Error fetching data for {ticker}: {e}")
        return None

def get_dividends(ticker):
    """Get dividend data for a ticker"""
    try:
        t = yf.Ticker(ticker)
        div = t.dividends
        if div is None or len(div) == 0:
            return []
        
        df = div.reset_index()
        df.columns = ["date", "dividend"]
        df["date"] = df["date"].dt.strftime("%Y-%m-%d")
        return df.to_dict(orient="records")
    except Exception as e:
        print(f"Error fetching dividends for {ticker}: {e}")
        return []

def get_financial_ratios(ticker):
    """Calculate key financial ratios"""
    try:
        t = yf.Ticker(ticker)
        info = t.info
        
        # Get current price
        current_price = info.get("currentPrice", info.get("regularMarketPrice", 0))
        
        # Calculate ratios
        pe_ratio = info.get("trailingPE", None)
        pb_ratio = info.get("priceToBook", None)
        dividend_yield = info.get("dividendYield", 0) * 100 if info.get("dividendYield") else None
        profit_margin = info.get("profitMargins", None) * 100 if info.get("profitMargins") else None
        roe = info.get("returnOnEquity", None) * 100 if info.get("returnOnEquity") else None
        
        return {
            "ticker": ticker.upper(),
            "price": current_price if current_price and not pd.isna(current_price) else None,
            "pe": pe_ratio if pe_ratio and not pd.isna(pe_ratio) else None,
            "pb": pb_ratio if pb_ratio and not pd.isna(pb_ratio) else None,
            "dividend_yield": dividend_yield if dividend_yield and not pd.isna(dividend_yield) else None,
            "profit_margin": profit_margin if profit_margin and not pd.isna(profit_margin) else None,
            "roe": roe if roe and not pd.isna(roe) else None
        }
    except Exception as e:
        print(f"Error calculating ratios for {ticker}: {e}")
        return {"ticker": ticker.upper(), "error": str(e)}

def get_income_statement(ticker):
    """Get income statement data"""
    try:
        t = yf.Ticker(ticker)
        income = t.income_stmt
        if income is None or income.empty:
            return []
        
        # Transpose and format
        income = income.T.reset_index()
        income.columns = ["period"] + list(income.columns[1:])
        income["period"] = income["period"].astype(str)
        
        return income.fillna(0).to_dict(orient="records")
    except Exception as e:
        print(f"Error fetching income statement for {ticker}: {e}")
        return []

@app.route('/')
def home():
    """Simple home endpoint"""
    return jsonify({"message": "Financial Insights Platform API", "status": "running"})

@app.route('/api/stock/<ticker>')
def stock_data(ticker):
    """Get comprehensive stock data"""
    period = request.args.get('period', '1y')
    interval = request.args.get('interval', '1d')
    
    prices = get_stock_data(ticker, period, interval)
    dividends = get_dividends(ticker)
    ratios = get_financial_ratios(ticker)
    income_statement = get_income_statement(ticker)
    
    print(f"Debug: API response for {ticker}:")
    print(f"  - Prices: {len(prices) if prices else 'None'}")
    print(f"  - Dividends: {len(dividends) if dividends else 'None'}")
    print(f"  - Ratios: {ratios}")
    
    data = {
        "ticker": ticker.upper(),
        "prices": prices,
        "dividends": dividends,
        "ratios": ratios,
        "income_statement": income_statement
    }
    
    # Final check: ensure no NaN values exist in the response
    def clean_nan_values(obj):
        if isinstance(obj, dict):
            return {k: clean_nan_values(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [clean_nan_values(item) for item in obj]
        elif pd.isna(obj) if hasattr(pd, 'isna') else (obj != obj):  # Check for NaN
            return None
        else:
            return obj
    
    cleaned_data = clean_nan_values(data)
    
    return jsonify(cleaned_data)

@app.route('/api/portfolio', methods=['GET'])
def get_portfolio():
    """Get current portfolio"""
    return jsonify(load_portfolio())

@app.route('/api/portfolio', methods=['POST'])
def add_position():
    """Add or update portfolio position"""
    data = request.json
    ticker = data.get('ticker', '').upper()
    shares = float(data.get('shares', 0))
    avg_cost = float(data.get('avg_cost', 0))
    
    if not ticker or shares <= 0 or avg_cost <= 0:
        return jsonify({"error": "Invalid data"}), 400
    
    portfolio = load_portfolio()
    
    # Check if position exists
    for pos in portfolio["positions"]:
        if pos["ticker"] == ticker:
            # Update existing position
            total_cost = pos["avg_cost"] * pos["shares"] + avg_cost * shares
            total_shares = pos["shares"] + shares
            pos["shares"] = total_shares
            pos["avg_cost"] = total_cost / total_shares
            break
    else:
        # Add new position
        portfolio["positions"].append({
            "ticker": ticker,
            "shares": shares,
            "avg_cost": avg_cost
        })
    
    save_portfolio(portfolio)
    return jsonify(portfolio)

@app.route('/api/portfolio/<ticker>', methods=['DELETE'])
def delete_position(ticker):
    """Delete portfolio position"""
    portfolio = load_portfolio()
    portfolio["positions"] = [p for p in portfolio["positions"] if p["ticker"] != ticker.upper()]
    save_portfolio(portfolio)
    return jsonify(portfolio)

@app.route('/api/portfolio/summary')
def portfolio_summary():
    """Get portfolio summary with current values"""
    portfolio = load_portfolio()
    summary = []
    
    for pos in portfolio["positions"]:
        ticker = pos["ticker"]
        try:
            ratios = get_financial_ratios(ticker)
            current_price = ratios.get("price", 0)
            
            if current_price:
                pnl = (current_price - pos["avg_cost"]) * pos["shares"]
                pnl_percent = ((current_price - pos["avg_cost"]) / pos["avg_cost"]) * 100
            else:
                pnl = None
                pnl_percent = None
            
            summary.append({
                "ticker": ticker,
                "shares": pos["shares"],
                "avg_cost": pos["avg_cost"],
                "current_price": current_price,
                "pnl": pnl,
                "pnl_percent": pnl_percent,
                "pe": ratios.get("pe"),
                "pb": ratios.get("pb"),
                "dividend_yield": ratios.get("dividend_yield"),
                "profit_margin": ratios.get("profit_margin"),
                "roe": ratios.get("roe")
            })
        except Exception as e:
            print(f"Error processing {ticker}: {e}")
            summary.append({
                "ticker": ticker,
                "shares": pos["shares"],
                "avg_cost": pos["avg_cost"],
                "error": str(e)
            })
    
    return jsonify({"positions": summary})

@app.route('/api/export/csv', methods=['POST'])
def export_csv():
    """Export data to CSV"""
    data = request.json
    rows = data.get('rows', [])
    
    if not rows:
        return jsonify({"error": "No data to export"}), 400
    
    df = pd.DataFrame(rows)
    csv_buffer = StringIO()
    df.to_csv(csv_buffer, index=False)
    csv_buffer.seek(0)
    
    return send_file(
        StringIO(csv_buffer.getvalue()),
        mimetype='text/csv',
        as_attachment=True,
        download_name='export.csv'
    )

if __name__ == '__main__':
    print("🚀 Starting Financial Insights Platform...")
    print("📊 API available at: http://localhost:5000")
    print("🌐 Frontend: Open index.html in your browser")
    print("📈 Features: Stock data, portfolio tracking, financial ratios, CSV export")
    print("\nPress Ctrl+C to stop the server")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
