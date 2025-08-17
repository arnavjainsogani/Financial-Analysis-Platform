#!/usr/bin/env python3
"""
Setup script for Financial Insights Platform
Automatically installs dependencies and starts the application
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages"""
    print("📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
    except subprocess.CalledProcessError:
        print("❌ Error installing dependencies. Please run: pip install -r requirements.txt")
        return False
    return True

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required")
        return False
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    return True

def main():
    print("🚀 Financial Insights Platform Setup")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        return
    
    # Install requirements
    if not install_requirements():
        return
    
    print("\n🎯 Setup complete! Starting the application...")
    print("\n📱 To use the platform:")
    print("1. The Python backend will start automatically")
    print("2. Open index.html in your web browser")
    print("3. Enter a stock ticker (e.g., AAPL, MSFT, GOOGL)")
    print("4. View charts, ratios, and manage your portfolio")
    
    print("\n🔄 Starting backend server...")
    try:
        subprocess.run([sys.executable, "app.py"])
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"\n❌ Error starting application: {e}")

if __name__ == "__main__":
    main()

