"""Load and validate demand data."""
from typing import Dict
import pandas as pd
from datetime import datetime, timedelta

class DemandDataLoader:
    """Load historical demand data."""
    
    def load_monthly_sales(self, product_id: str) -> pd.DataFrame:
        """Load monthly sales data.
        
        Args:
            product_id: Product identifier
        
        Returns:
            DataFrame with sales history
        """
        # Simulate data loading
        dates = pd.date_range(start=datetime.now() - timedelta(days=1000), periods=36, freq='MS')
        sales = pd.Series(
            [1000 + 200 * (i % 12) for i in range(36)],
            index=dates
        )
        return sales.to_frame(name='sales')
