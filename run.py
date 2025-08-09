#!/usr/bin/env python3
"""
Quick run script for Bitcoin Sentiment Analysis
Usage: python run.py
"""

import subprocess
import sys
import os
import webbrowser
import time

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = ['pandas', 'numpy', 'matplotlib', 'seaborn']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ Missing packages: {', '.join(missing_packages)}")
        print("📦 Installing missing packages...")
        subprocess.run([sys.executable, '-m', 'pip', 'install'] + missing_packages)
        return True
    return False

def run_analysis():
    """Run the complete analysis pipeline"""
    print("🚀 Bitcoin Sentiment & Trading Analysis - Quick Start")
    print("=" * 60)
    
    if not os.path.exists('main.py'):
        print("❌ main.py not found! Make sure you're in the project directory.")
        input("Press Enter to exit...")
        return
    
    try:
        deps_installed = check_dependencies()
        if deps_installed:
            print("✅ Dependencies installed successfully!")
            time.sleep(1)
        
        print("\n🔍 Running Bitcoin sentiment analysis...")
        print("⏳ This may take a few moments...")
        
        result = subprocess.run([sys.executable, 'main.py'], 
                              capture_output=False, text=True)
        
        if result.returncode == 0:
            print("\n✅ Analysis completed successfully!")
            print("\n📊 Results saved in output/ directory")
            print("📈 Charts: output/charts/")
            print("📝 Reports: output/reports/")
            print("💾 Data: output/data/")
            
            start_web = input("\n🌐 Start web dashboard? (y/n): ").lower().strip()
            
            if start_web in ['y', 'yes', '']:
                start_web_dashboard()
            else:
                print("\n👋 Analysis complete! Check the output/ directory for results.")
                
        else:
            print("❌ Analysis encountered some issues, but may have partial results.")
            print("📁 Check output/ directory and analysis.log for details.")
            
    except KeyboardInterrupt:
        print("\n⏹️ Analysis interrupted by user")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Try running: pip install -r requirements.txt")

def start_web_dashboard():
    """Start the web dashboard server"""
    try:
        print("\n🌐 Starting web dashboard...")
        print("🔄 Server will start on http://localhost:8000")
        print("⏹️ Press Ctrl+C to stop the server")
        
        os.chdir('web')
        
        try:
            webbrowser.open('http://localhost:8000')
            print("🌍 Browser should open automatically")
        except:
            print("🌍 Open your browser and go to: http://localhost:8000")
        
        subprocess.run([sys.executable, '-m', 'http.server', '8000'])
        
    except KeyboardInterrupt:
        print("\n⏹️ Web server stopped")
    except Exception as e:
        print(f"❌ Failed to start web server: {e}")

if __name__ == "__main__":
    run_analysis()
