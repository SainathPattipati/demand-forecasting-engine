# Demand Forecasting Engine

Time-series forecasting for production demand planning using ensemble ML.

## Performance

- **MAPE**: < 8% across product families
- **Forecast Horizon**: 1 week to 3 months
- **Models**: SARIMA, XGBoost, LSTM, Prophet ensemble
- **Update Frequency**: Daily automated reforecasting

## Key Features

- Multi-model ensemble with dynamic weighting
- Calendar-aware features (holidays, seasonality)
- External signal integration (weather, economic indicators)
- Automatic model selection per product family
- Confidence intervals with uncertainty quantification

## Architecture

```mermaid
graph LR
    A["Historical Sales<br/>+ External Signals"] --> B["Feature Engineering"]
    B --> C["SARIMA"]
    B --> D["XGBoost"]
    B --> E["LSTM"]
    B --> F["Prophet"]
    C --> G["Ensemble<br/>Averaging"]
    D --> G
    E --> G
    F --> G
    G --> H["Forecast +<br/>Confidence"]
    H --> I["Planning System"]
```

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

```python
from src.data.data_loader import DemandDataLoader
from src.features.demand_features import DemandFeatureEngineer
from src.models.ensemble_forecaster import EnsembleForecaster

# Load historical data
loader = DemandDataLoader()
demand_data = loader.load_monthly_sales("PRODUCT-001")

# Engineer features
engineer = DemandFeatureEngineer()
features = engineer.extract_features(demand_data)

# Forecast with ensemble
forecaster = EnsembleForecaster()
forecast = forecaster.predict(features, horizon_weeks=4)

print(f"Predicted Demand: {forecast.mean:.0f} units")
print(f"95% Confidence Interval: {forecast.ci_lower:.0f} - {forecast.ci_upper:.0f}")
```

## Model Details

### SARIMA
- Seasonal ARIMA for time series decomposition
- Automatic parameter selection
- Excellent for seasonal patterns

### XGBoost
- Feature-rich gradient boosting
- Non-linear relationships
- External signal integration

### LSTM
- Deep learning sequence model
- Captures complex temporal dependencies
- Multi-step forecasting

### Prophet
- Facebook's time series library
- Handles holidays and trends
- Robust to missing data

## Evaluation Metrics

- Mean Absolute Percentage Error (MAPE)
- Root Mean Squared Error (RMSE)
- Symmetric Mean Absolute Percentage Error (SMAPE)
- Bias analysis by forecast horizon

## Dependencies

- scikit-learn >= 1.0.0
- xgboost >= 1.5.0
- prophet >= 1.1.0
- statsmodels >= 0.13.0
- tensorflow >= 2.8.0
- pandas >= 1.3.0
- numpy >= 1.21.0

## License

MIT License - see LICENSE file for details
