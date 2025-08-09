import pandas as pd
import numpy as np
from scipy.stats import pearsonr
import logging

logger = logging.getLogger(__name__)

def sentiment_performance_correlation(df_sentiment, df_performance_daily):
    """Analyze correlation between sentiment and performance metrics"""
    logger.info("Analyzing sentiment-performance correlations...")
    
    try:
        # Ensure both datasets have datetime index
        if not isinstance(df_sentiment.index, pd.DatetimeIndex):
            df_sentiment.index = pd.to_datetime(df_sentiment.index)
        if not isinstance(df_performance_daily.index, pd.DatetimeIndex):
            df_performance_daily.index = pd.to_datetime(df_performance_daily.index)
        
        # Merge datasets on date
        merged_df = df_sentiment.merge(df_performance_daily, left_index=True, right_index=True, how='inner')
        
        if len(merged_df) == 0:
            logger.warning("No overlapping dates found")
            return pd.DataFrame(), {}
        
        # Select relevant columns for correlation
        sentiment_cols = ['Fear_Greed_Index']
        if 'sentiment_ma_7' in merged_df.columns:
            sentiment_cols.extend(['sentiment_ma_7', 'sentiment_ma_30'])
        
        performance_cols = ['closedPnL_sum', 'closedPnL_mean', 'unique_traders']
        available_performance_cols = [col for col in performance_cols if col in merged_df.columns]
        
        # Calculate correlations
        correlation_cols = sentiment_cols + available_performance_cols
        correlations = merged_df[correlation_cols].corr()
        
        # Lag analysis
        lag_correlations = {}
        for lag in range(1, 8):
            if len(merged_df) > lag:
                lagged_sentiment = merged_df['Fear_Greed_Index'].shift(lag)
                for perf_col in available_performance_cols:
                    try:
                        corr_key = f"{perf_col}_lag_{lag}"
                        correlation, p_value = pearsonr(lagged_sentiment.dropna(), 
                                                      merged_df[perf_col].loc[lagged_sentiment.dropna().index])
                        lag_correlations[corr_key] = {
                            'correlation': correlation,
                            'p_value': p_value,
                            'significant': p_value < 0.05
                        }
                    except Exception as e:
                        logger.warning(f"Lag correlation failed for {corr_key}: {e}")
        
        logger.info(f"Calculated correlations for {len(merged_df)} overlapping days")
        return correlations, lag_correlations
        
    except Exception as e:
        logger.error(f"Correlation analysis failed: {e}")
        return pd.DataFrame(), {}

def sentiment_regime_analysis(df_sentiment, df_trading):
    """Analyze performance in different sentiment regimes"""
    logger.info("Analyzing performance by sentiment regime...")
    
    try:
        if 'sentiment_regime' not in df_sentiment.columns:
            df_sentiment['sentiment_regime'] = pd.cut(df_sentiment['Fear_Greed_Index'], 
                                                     bins=[0, 25, 50, 75, 100], 
                                                     labels=['Extreme Fear', 'Fear', 'Greed', 'Extreme Greed'],
                                                     include_lowest=True)
        
        # Create date mapping for sentiment regimes
        sentiment_regime_map = dict(zip(df_sentiment.index.date, df_sentiment['sentiment_regime']))
        
        # Map sentiment regimes to trading data
        df_trading_with_sentiment = df_trading.copy()
        df_trading_with_sentiment['sentiment_regime'] = df_trading_with_sentiment['date'].map(sentiment_regime_map)
        df_trading_with_sentiment = df_trading_with_sentiment.dropna(subset=['sentiment_regime'])
        
        if len(df_trading_with_sentiment) == 0:
            logger.warning("No trading data matched with sentiment regimes")
            return pd.DataFrame()
        
        # Performance by regime
        regime_performance = df_trading_with_sentiment.groupby('sentiment_regime').agg({
            'closedPnL': ['mean', 'sum', 'count'],
            'size': 'mean',
            'account': 'nunique'
        }).round(4)
        
        # Flatten column names
        regime_performance.columns = ['_'.join(col).strip() for col in regime_performance.columns]
        regime_performance.rename(columns={'account_nunique': 'unique_traders'}, inplace=True)
        
        # Win rates by regime
        wins_by_regime = df_trading_with_sentiment[df_trading_with_sentiment['closedPnL'] > 0].groupby('sentiment_regime')['closedPnL'].count()
        total_by_regime = df_trading_with_sentiment.groupby('sentiment_regime')['closedPnL'].count()
        regime_performance['win_rate'] = (wins_by_regime / total_by_regime).fillna(0)
        
        logger.info(f"Analyzed performance across {len(regime_performance)} sentiment regimes")
        return regime_performance
        
    except Exception as e:
        logger.error(f"Regime analysis failed: {e}")
        return pd.DataFrame()
