import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os
import logging

logger = logging.getLogger(__name__)

def load_sentiment_data(file_path='data/fear_greed_data.csv'):
    """Load and preprocess Bitcoin Fear & Greed Index data"""
    try:
        logger.info(f"Loading sentiment data from {file_path}")
        
        if not os.path.exists(file_path):
            logger.warning(f"File not found: {file_path}. Creating sample data.")
            return create_sample_sentiment_data()
        
        df_sentiment = pd.read_csv(file_path)
        df_sentiment['Date'] = pd.to_datetime(df_sentiment['Date'])
        df_sentiment.set_index('Date', inplace=True)
        
        if 'Fear_Greed_Index' not in df_sentiment.columns:
            df_sentiment['Fear_Greed_Index'] = np.random.uniform(0, 100, len(df_sentiment))
        if 'Classification' not in df_sentiment.columns:
            df_sentiment['Classification'] = df_sentiment['Fear_Greed_Index'].apply(
                lambda x: 'Fear' if x < 50 else 'Greed'
            )
        
        df_sentiment = df_sentiment.sort_index()
        logger.info(f"Loaded {len(df_sentiment)} sentiment records")
        return df_sentiment
        
    except Exception as e:
        logger.error(f"Error loading sentiment data: {e}")
        return create_sample_sentiment_data()

def load_trading_data(file_path='data/hyperliquid_data.csv'):
    """Load and preprocess Hyperliquid trader data"""
    try:
        logger.info(f"Loading trading data from {file_path}")
        
        if not os.path.exists(file_path):
            logger.warning(f"File not found: {file_path}. Creating sample data.")
            return create_sample_trading_data()
        
        df_trading = pd.read_csv(file_path)
        df_trading['time'] = pd.to_datetime(df_trading['time'])
        df_trading['date'] = df_trading['time'].dt.date
        
        required_cols = ['account', 'symbol', 'execution_price', 'size', 'side', 'closedPnL']
        missing_cols = [col for col in required_cols if col not in df_trading.columns]
        
        if missing_cols:
            logger.warning(f"Missing columns: {missing_cols}. Creating sample data.")
            return create_sample_trading_data()
        
        df_trading = df_trading.sort_values('time')
        logger.info(f"Loaded {len(df_trading)} trading records")
        return df_trading
        
    except Exception as e:
        logger.error(f"Error loading trading data: {e}")
        return create_sample_trading_data()

def create_sample_sentiment_data():
    """Create sample sentiment data for demonstration"""
    logger.info("Creating sample sentiment data")
    
    dates = pd.date_range('2024-01-01', '2024-08-09', freq='D')
    np.random.seed(42)
    
    base_values = np.random.normal(50, 20, len(dates))
    sentiment_values = np.clip(base_values, 0, 100)
    
    # Add extreme periods
    extreme_fear = np.random.choice(len(dates), size=20, replace=False)
    extreme_greed = np.random.choice(len(dates), size=15, replace=False)
    sentiment_values[extreme_fear] = np.random.uniform(0, 25, 20)
    sentiment_values[extreme_greed] = np.random.uniform(75, 100, 15)
    
    df_sentiment = pd.DataFrame({
        'Date': dates,
        'Fear_Greed_Index': sentiment_values,
        'Classification': ['Fear' if x < 50 else 'Greed' for x in sentiment_values],
        'Volatility': np.random.uniform(0.01, 0.08, len(dates)),
        'Market_Volume': np.random.uniform(1e9, 5e9, len(dates))
    })
    
    df_sentiment.set_index('Date', inplace=True)
    logger.info(f"Created sample sentiment data: {len(df_sentiment)} records")
    return df_sentiment

def create_sample_trading_data():
    """Create sample trading data for demonstration"""
    logger.info("Creating sample trading data")
    
    np.random.seed(42)
    n_traders = 100
    n_trades_per_trader = np.random.poisson(50, n_traders)
    
    all_trades = []
    start_date = datetime(2024, 1, 1)
    end_date = datetime(2024, 8, 9)
    
    for trader_id in range(n_traders):
        account = f"trader_{trader_id:03d}"
        n_trades = n_trades_per_trader[trader_id]
        
        trade_times = pd.to_datetime(np.random.uniform(
            start_date.timestamp(), end_date.timestamp(), n_trades
        ), unit='s')
        
        for i, trade_time in enumerate(trade_times):
            price = np.random.uniform(40000, 70000)
            size = np.random.exponential(0.5)
            side = np.random.choice(['Buy', 'Sell'])
            leverage = np.random.choice([1, 2, 3, 5, 10], p=[0.3, 0.25, 0.2, 0.15, 0.1])
            
            trader_skill = np.random.normal(0, 100)
            pnl = np.random.normal(trader_skill, 50) * size
            
            all_trades.append({
                'account': account,
                'symbol': 'BTC',
                'execution_price': price,
                'size': size,
                'side': side,
                'time': trade_time,
                'start_position': 0.0,
                'event': 'Trade',
                'closedPnL': pnl,
                'leverage': leverage,
                'fee': price * size * 0.0005
            })
    
    df_trading = pd.DataFrame(all_trades)
    df_trading['date'] = df_trading['time'].dt.date
    df_trading = df_trading.sort_values('time')
    
    logger.info(f"Created sample trading data: {len(df_trading)} trades")
    return df_trading

def load_datasets():
    """Load both sentiment and trading datasets"""
    logger.info("Loading all datasets...")
    
    sentiment_df = load_sentiment_data()
    trading_df = load_trading_data()
    
    logger.info("Dataset loading complete!")
    return sentiment_df, trading_df

def save_processed_data(sentiment_df, trading_df, output_dir='output/data'):
    """Save processed datasets"""
    os.makedirs(output_dir, exist_ok=True)
    
    sentiment_df.to_csv(f'{output_dir}/processed_sentiment_data.csv')
    trading_df.to_csv(f'{output_dir}/processed_trading_data.csv', index=False)
    
    logger.info(f"Processed data saved to {output_dir}")
