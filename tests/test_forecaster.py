"""Test forecasting."""
import pytest
from src.models.ensemble_forecaster import EnsembleForecaster

def test_forecaster():
    forecaster = EnsembleForecaster()
    features = {'mean': 1000, 'trend': 50}
    forecast = forecaster.predict(features)
    assert forecast.mean > 0
    assert forecast.ci_lower < forecast.mean < forecast.ci_upper
