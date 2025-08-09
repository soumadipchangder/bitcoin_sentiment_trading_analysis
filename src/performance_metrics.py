import pandas as pd
import numpy as np
import logging

logger = logging.getLogger(__name__)

def calculate_trader_performance(df_trading):
    """Calculate comprehensive performance metrics for each trader"""
    logger.info("Calculating trader performance metrics...")
    
    # Basic aggregations
    performance_metrics = df_trading.groupby('account').agg({
        'closedPnL': ['sum', 'mean', 'std', 'count'],
        'size': ['mean', 'sum'],
        'leverage': 'mean',
        'fee': 'sum'
    }).round(4)
    
    # Flatten column names
    performance_metrics.columns = ['_'.join(col).strip() for col in performance_metrics.columns]
    
    # Additional calculated metrics
    performance_metrics['total_trades'] = performance_metrics['closedPnL_count']
    performance_metrics['total_pnl'] = performance_metrics['closedPnL_sum']
    performance_metrics['avg_pnl_per_trade'] = performance_metrics['closedPnL_sum'] / performance_metrics['total_trades']
    performance_metrics['net_pnl'] = performance_metrics['closedPnL_sum'] - performance_metrics['fee_sum']
    
    # Win rate calculation
    wins_by_trader = df_trading[df_trading['closedPnL'] > 0].groupby('account')['closedPnL'].count()
    total_trades_by_trader = df_trading.groupby('account')['closedPnL'].count()
    performance_metrics['win_rate'] = (wins_by_trader / total_trades_by_trader).fillna(0)
    
    # Sharpe ratio approximation
    performance_metrics['sharpe_ratio'] = np.where(
        performance_metrics['closedPnL_std'] > 0,
        performance_metrics['closedPnL_mean'] / performance_metrics['closedPnL_std'],
        0
    )
    
    # Classification based on performance
    performance_metrics['trader_classification'] = performance_metrics.apply(classify_trader, axis=1)
    
    logger.info(f"Calculated performance metrics for {len(performance_metrics)} traders")
    return performance_metrics

def calculate_daily_metrics(df_trading):
    """Calculate daily aggregated metrics across all traders"""
    logger.info("Calculating daily market metrics...")
    
    daily_metrics = df_trading.groupby('date').agg({
        'closedPnL': ['sum', 'mean', 'count'],
        'size': 'sum',
        'account': 'nunique'
    }).round(4)
    
    # Flatten column names
    daily_metrics.columns = ['_'.join(col).strip() for col in daily_metrics.columns]
    daily_metrics.rename(columns={'account_nunique': 'unique_traders'}, inplace=True)
    
    # Daily win rate
    daily_wins = df_trading[df_trading['closedPnL'] > 0].groupby('date')['closedPnL'].count()
    daily_total = df_trading.groupby('date')['closedPnL'].count()
    daily_metrics['daily_win_rate'] = (daily_wins / daily_total).fillna(0)
    
    # Convert date index to datetime
    daily_metrics.index = pd.to_datetime(daily_metrics.index)
    
    logger.info(f"Calculated daily metrics for {len(daily_metrics)} days")
    return daily_metrics

def classify_trader(row):
    """Classify traders based on performance metrics"""
    if row['total_trades'] < 10:
        return 'Inactive'
    elif row['total_pnl'] > 1000 and row['win_rate'] > 0.6:
        return 'Elite'
    elif row['total_pnl'] > 0 and row['win_rate'] > 0.5:
        return 'Profitable'
    elif row['total_pnl'] > -500 and row['win_rate'] > 0.4:
        return 'Moderate'
    else:
        return 'Poor'

def performance_summary_stats(performance_metrics):
    """Generate summary statistics for all traders"""
    logger.info("Generating performance summary statistics...")
    
    summary = {
        'total_traders': len(performance_metrics),
        'profitable_traders': len(performance_metrics[performance_metrics['total_pnl'] > 0]),
        'profitability_rate': len(performance_metrics[performance_metrics['total_pnl'] > 0]) / len(performance_metrics),
        'total_market_pnl': performance_metrics['total_pnl'].sum(),
        'avg_trader_pnl': performance_metrics['total_pnl'].mean(),
        'avg_win_rate': performance_metrics['win_rate'].mean(),
        'avg_trades_per_trader': performance_metrics['total_trades'].mean(),
        'classification_distribution': performance_metrics['trader_classification'].value_counts().to_dict()
    }
    
    return summary
