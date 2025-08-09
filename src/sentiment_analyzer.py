import pandas as pd
import numpy as np
import logging

logger = logging.getLogger(__name__)

def analyze_sentiment_distribution(df_sentiment):
    """Analyze Fear & Greed Index distribution and patterns"""
    logger.info("Analyzing sentiment distribution...")
    
    # Basic statistics
    sentiment_stats = df_sentiment['Fear_Greed_Index'].describe()
    
    # Sentiment classification counts
    sentiment_counts = df_sentiment['Classification'].value_counts()
    
    # Extreme periods identification
    extreme_fear = df_sentiment[df_sentiment['Fear_Greed_Index'] <= 25]
    extreme_greed = df_sentiment[df_sentiment['Fear_Greed_Index'] >= 75]
    
    # Sentiment regime analysis
    sentiment_regimes = pd.cut(df_sentiment['Fear_Greed_Index'], 
                              bins=[0, 25, 50, 75, 100], 
                              labels=['Extreme Fear', 'Fear', 'Greed', 'Extreme Greed'],
                              include_lowest=True)
    regime_counts = sentiment_regimes.value_counts()
    
    results = {
        'basic_stats': sentiment_stats,
        'classification_counts': sentiment_counts,
        'extreme_fear_periods': len(extreme_fear),
        'extreme_greed_periods': len(extreme_greed),
        'regime_distribution': regime_counts,
        'extreme_fear_dates': extreme_fear.index.tolist(),
        'extreme_greed_dates': extreme_greed.index.tolist()
    }
    
    logger.info(f"Sentiment analysis complete. Extreme fear: {len(extreme_fear)}, Extreme greed: {len(extreme_greed)}")
    return results

def create_sentiment_indicators(df_sentiment):
    """Create additional sentiment-based indicators"""
    logger.info("Creating sentiment indicators...")
    
    df_enhanced = df_sentiment.copy()
    
    # Moving averages
    df_enhanced['sentiment_ma_7'] = df_sentiment['Fear_Greed_Index'].rolling(7, min_periods=1).mean()
    df_enhanced['sentiment_ma_30'] = df_sentiment['Fear_Greed_Index'].rolling(30, min_periods=1).mean()
    
    # Volatility measures
    df_enhanced['sentiment_volatility_7d'] = df_sentiment['Fear_Greed_Index'].rolling(7, min_periods=1).std()
    df_enhanced['sentiment_volatility_30d'] = df_sentiment['Fear_Greed_Index'].rolling(30, min_periods=1).std()
    
    # Extreme sentiment flags
    df_enhanced['extreme_fear'] = df_sentiment['Fear_Greed_Index'] <= 25
    df_enhanced['extreme_greed'] = df_sentiment['Fear_Greed_Index'] >= 75
    df_enhanced['moderate_sentiment'] = (df_sentiment['Fear_Greed_Index'] > 25) & (df_sentiment['Fear_Greed_Index'] < 75)
    
    # Sentiment momentum
    df_enhanced['sentiment_change_1d'] = df_sentiment['Fear_Greed_Index'].diff(1)
    df_enhanced['sentiment_change_7d'] = df_sentiment['Fear_Greed_Index'].diff(7)
    
    # Sentiment regime classification
    df_enhanced['sentiment_regime'] = pd.cut(df_sentiment['Fear_Greed_Index'], 
                                           bins=[0, 25, 50, 75, 100], 
                                           labels=['Extreme Fear', 'Fear', 'Greed', 'Extreme Greed'],
                                           include_lowest=True)
    
    # Contrarian signals
    df_enhanced['contrarian_buy_signal'] = df_enhanced['extreme_fear'] & (df_enhanced['sentiment_change_1d'] < 0)
    df_enhanced['contrarian_sell_signal'] = df_enhanced['extreme_greed'] & (df_enhanced['sentiment_change_1d'] > 0)
    
    logger.info(f"Created {len(df_enhanced.columns) - len(df_sentiment.columns)} additional sentiment indicators")
    return df_enhanced
