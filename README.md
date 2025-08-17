# Financial Insights & Analysis Platform

A comprehensive Python-based tool for stock analysis, portfolio tracking, and financial data visualization. Built with Python, Flask, Plotly, and modern web technologies.

## 🚀 Features

- **Stock Data Analysis**: Retrieve real-time stock prices, income statements, dividends, and financial ratios
- **Interactive Charts**: Beautiful candlestick charts with moving averages (20, 50, 200-day SMAs) using Plotly
- **Portfolio Management**: Track positions, calculate P&L, and manage your investment portfolio
- **Financial Ratios**: View key metrics like P/E, P/B, Dividend Yield, Profit Margin, and ROE
- **CSV Export**: Export any data to CSV for further analysis
- **Modern Web Interface**: Clean, responsive design that works on all devices

## 🛠️ Technology Stack

- **Backend**: Python, Flask, yfinance, pandas, numpy
- **Frontend**: HTML5, CSS3, JavaScript, Plotly.js
- **Data Sources**: Yahoo Finance API (via yfinance)
- **Charts**: Plotly interactive candlestick charts with moving averages

## 📦 Quick Start

### Option 1: Automatic Setup (Recommended)
```bash
# Run the setup script
python setup.py
```

### Option 2: Manual Setup
```bash
# 1. Install Python dependencies
pip install -r requirements.txt

# 2. Start the backend server
python app.py

# 3. Open index.html in your web browser
```

## 🎯 How to Use

1. **Start the Application**: Run `python app.py` or `python setup.py`
2. **Open the Frontend**: Open `index.html` in your web browser
3. **Search for Stocks**: Enter a ticker symbol (e.g., AAPL, MSFT, GOOGL)
4. **View Data**: 
   - Interactive candlestick charts with moving averages
   - Financial ratios and metrics
   - Dividend history
   - Income statement data
5. **Manage Portfolio**: Add positions, track P&L, and monitor performance
6. **Export Data**: Download any data as CSV for external analysis

## 📊 API Endpoints

The backend provides these REST API endpoints:

- `GET /api/stock/<ticker>` - Get comprehensive stock data
- `GET /api/portfolio` - Get current portfolio
- `POST /api/portfolio` - Add/update portfolio position
- `DELETE /api/portfolio/<ticker>` - Delete portfolio position
- `GET /api/portfolio/summary` - Get portfolio summary with current values
- `POST /api/export/csv` - Export data to CSV

## 🎨 Features in Detail

### Interactive Candlestick Charts
- Real-time stock price data
- 20, 50, and 200-day Simple Moving Averages
- Customizable time periods (1mo to 5y)
- Multiple intervals (daily, weekly, monthly)
- Hover tooltips with detailed information

### Financial Analysis
- **P/E Ratio**: Price-to-Earnings ratio for valuation
- **P/B Ratio**: Price-to-Book ratio for asset valuation
- **Dividend Yield**: Annual dividend as percentage of stock price
- **Profit Margin**: Net income as percentage of revenue
- **ROE**: Return on Equity for profitability analysis

### Portfolio Tracking
- Add multiple positions with different tickers
- Automatic weighted average cost calculation
- Real-time P&L calculation
- Performance metrics for each position
- Easy position management (add, update, delete)

### Data Export
- Export stock price data to CSV
- Export dividend history to CSV
- Export portfolio data to CSV
- All exports include timestamps and ticker information

## 🔧 Configuration

### Time Periods
- 1 Month, 3 Months, 6 Months
- 1 Year, 2 Years, 5 Years
- Maximum available data

### Intervals
- Daily (1d)
- Weekly (1wk)
- Monthly (1mo)

### Moving Averages
- 20-day SMA (short-term trend)
- 50-day SMA (medium-term trend)
- 200-day SMA (long-term trend)

## 📁 Project Structure

```
financial-insights-platform/
├── app.py                 # Main Python application (Flask backend)
├── requirements.txt       # Python dependencies
├── setup.py              # Automatic setup script
├── index.html            # Frontend interface
├── README.md             # This file
└── portfolio.json        # Portfolio data (created automatically)
```

## 🌟 Resume Features

This project demonstrates:

- **Python Development**: Backend API with Flask and financial data processing
- **Data Analysis**: Stock data retrieval, processing, and analysis using pandas/numpy
- **Interactive Visualization**: Plotly candlestick charts with technical indicators
- **Web Application**: Modern web interface with responsive design
- **Portfolio Management**: Complete investment tracking system
- **Data Export**: CSV export functionality for external analysis
- **API Design**: RESTful API architecture for data access

## 🚨 Troubleshooting

### Common Issues

1. **Port already in use**: Change the port in `app.py` or kill the process using port 5000
2. **Dependencies not found**: Run `pip install -r requirements.txt`
3. **No data displayed**: Check if the ticker symbol is valid and internet connection is working
4. **Chart not loading**: Ensure Plotly.js is loading correctly (check browser console)

### Error Messages

- **"No data available"**: Try a different ticker or check internet connection
- **"Error loading stock data"**: Server may be down or ticker invalid
- **"Portfolio not loading"**: Check if `portfolio.json` exists and is readable

## 🔮 Future Enhancements

- Additional technical indicators (RSI, MACD, Bollinger Bands)
- Multiple chart types (line, bar, area)
- Real-time data updates
- User authentication and multiple portfolios
- Advanced screening and filtering
- Mobile app version

## 📄 License

This project is for educational and personal use. Please respect Yahoo Finance's terms of service.

## 🤝 Contributing

Feel free to submit issues, feature requests, or pull requests to improve the platform.

---

**Built with ❤️ using Python, Flask, and Plotly**
