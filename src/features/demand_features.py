"""Feature engineering for demand forecasting."""
from typing import Dict
import pandas as pd
import numpy as np

class DemandFeatureEngineer:
    """Extract features for demand forecasting."""
    
    def extract_features(self, sales_data: pd.Series) -> Dict:
        """Extract time series features.
        
        Args:
            sales_data: Historical sales series
        
        Returns:
            Dictionary of features
        """
        features = {}
        features['mean'] = sales_data.mean()
        features['std'] = sales_data.std()
        features['trend'] = np.polyfit(range(len(sales_data)), sales_data.values, 1)[0]
        
        # Lag features
        for lag in [1, 3, 6, 12]:
            features[f'lag_{lag}'] = sales_data.iloc[-lag] if lag < len(sales_data) else 0
        
        return features
