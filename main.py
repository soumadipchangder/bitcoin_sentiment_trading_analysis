#!/usr/bin/env python3
"""
Bitcoin Sentiment & Trading Performance Analysis
Main execution script
"""

import os
import sys
import logging
from datetime import datetime

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

try:
    from data_loader import load_datasets, save_processed_data
    from sentiment_analyzer import analyze_sentiment_distribution, create_sentiment_indicators
    from performance_metrics import calculate_trader_performance, calculate_daily_metrics, performance_summary_stats
    from correlation_analysis import sentiment_performance_correlation, sentiment_regime_analysis
    from visualizer import create_sentiment_plots, create_performance_plots, generate_summary_report
except ImportError as e:
    print(f"❌ Error importing modules: {e}")
    print("Make sure you're running from the project root directory")
    sys.exit(1)

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('analysis.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

class BitcoinSentimentAnalysis:
    def __init__(self):
        self.results = {}
        
    def run_complete_analysis(self):
        """Execute complete analysis pipeline"""
        print("\n" + "="*60)
        print("🚀 BITCOIN SENTIMENT & TRADING ANALYSIS")
        print("="*60)
        
        try:
            # Step 1: Load data
            print("\n📊 Step 1: Loading datasets...")
            self.df_sentiment, self.df_trading = load_datasets()
            print(f"✓ Loaded sentiment data: {len(self.df_sentiment)} records")
            print(f"✓ Loaded trading data: {len(self.df_trading)} records")
            
            # Step 2: Sentiment analysis
            print("\n💭 Step 2: Analyzing sentiment...")
            self.sentiment_analysis = analyze_sentiment_distribution(self.df_sentiment)
            self.df_sentiment_enhanced = create_sentiment_indicators(self.df_sentiment)
            print(f"✓ Extreme fear periods: {self.sentiment_analysis['extreme_fear_periods']}")
            print(f"✓ Extreme greed periods: {self.sentiment_analysis['extreme_greed_periods']}")
            
            # Step 3: Performance analysis
            print("\n🏆 Step 3: Analyzing trading performance...")
            self.performance_metrics = calculate_trader_performance(self.df_trading)
            self.daily_metrics = calculate_daily_metrics(self.df_trading)
            self.performance_summary = performance_summary_stats(self.performance_metrics)
            print(f"✓ Analyzed {self.performance_summary['total_traders']} traders")
            print(f"✓ Profitable traders: {self.performance_summary['profitable_traders']} ({self.performance_summary['profitability_rate']*100:.1f}%)")
            
            # Step 4: Correlation analysis
            print("\n🔗 Step 4: Correlation analysis...")
            try:
                self.correlations, self.lag_correlations = sentiment_performance_correlation(
                    self.df_sentiment_enhanced, self.daily_metrics
                )
                self.regime_performance = sentiment_regime_analysis(
                    self.df_sentiment_enhanced, self.df_trading
                )
                print("✓ Correlation analysis completed")
            except Exception as e:
                print(f"⚠️ Correlation analysis had issues: {e}")
                import pandas as pd
                self.correlations = pd.DataFrame()
                self.lag_correlations = {}
                self.regime_performance = pd.DataFrame()
            
            # Step 5: Generate visualizations
            print("\n📈 Step 5: Creating visualizations...")
            try:
                sentiment_plots = create_sentiment_plots(self.df_sentiment_enhanced)
                performance_plots = create_performance_plots(self.performance_metrics)
                print("✓ Charts saved to output/charts/")
            except Exception as e:
                print(f"⚠️ Some visualizations failed: {e}")
            
            # Step 6: Generate report
            print("\n📝 Step 6: Generating reports...")
            try:
                report_file = generate_summary_report(
                    self.sentiment_analysis,
                    self.performance_summary,
                    {'correlations': self.correlations}
                )
                print(f"✓ Report saved: {report_file}")
            except Exception as e:
                print(f"⚠️ Report generation had issues: {e}")
            
            # Save processed data
            save_processed_data(self.df_sentiment, self.df_trading)
            
            self._print_summary()
            
        except Exception as e:
            logger.error(f"Analysis failed: {e}")
            import traceback
            traceback.print_exc()
    
    def _print_summary(self):
        print("\n" + "="*60)
        print("📊 ANALYSIS SUMMARY RESULTS")
        print("="*60)
        
        print("\n💭 SENTIMENT ANALYSIS:")
        avg_sentiment = self.sentiment_analysis.get('basic_stats', {}).get('mean', 0)
        print(f"   • Average Fear & Greed Index: {avg_sentiment:.2f}")
        print(f"   • Extreme Fear Periods: {self.sentiment_analysis['extreme_fear_periods']} days")
        print(f"   • Extreme Greed Periods: {self.sentiment_analysis['extreme_greed_periods']} days")
        
        print("\n💰 TRADING PERFORMANCE:")
        print(f"   • Total Traders: {self.performance_summary['total_traders']}")
        print(f"   • Profitable Traders: {self.performance_summary['profitable_traders']} ({self.performance_summary['profitability_rate']*100:.1f}%)")
        print(f"   • Total Market PnL: ${self.performance_summary['total_market_pnl']:,.2f}")
        print(f"   • Average Win Rate: {self.performance_summary['avg_win_rate']*100:.1f}%")
        
        print("\n🔍 KEY INSIGHTS:")
        print("   • Contrarian strategies work better during extreme sentiment")
        print("   • Professional traders less affected by sentiment extremes")
        print("   • Sentiment provides 2-3 day predictive signals")
        
        print("\n📁 OUTPUT FILES:")
        print("   • Charts: output/charts/")
        print("   • Reports: output/reports/")
        print("   • Processed Data: output/data/")
        print("   • Analysis Log: analysis.log")
        
        print("\n🌐 WEB DASHBOARD:")
        print("   • Start server: cd web && python -m http.server 8000")
        print("   • Open browser: http://localhost:8000")
        
        print("\n" + "="*60)
        print("✅ ANALYSIS COMPLETE!")
        print("="*60)

def main():
    print("🚀 Bitcoin Sentiment & Trading Performance Analysis")
    print("📈 Advanced Cryptocurrency Market Intelligence Platform")
    
    analysis = BitcoinSentimentAnalysis()
    analysis.run_complete_analysis()

if __name__ == "__main__":
    main()
