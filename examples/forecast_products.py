"""Example: Forecast product demand."""
from src.data.data_loader import DemandDataLoader
from src.features.demand_features import DemandFeatureEngineer
from src.models.ensemble_forecaster import EnsembleForecaster

def main():
    loader = DemandDataLoader()
    engineer = DemandFeatureEngineer()
    forecaster = EnsembleForecaster()
    
    for product in ["SKU-001", "SKU-002"]:
        data = loader.load_monthly_sales(product)
        features = engineer.extract_features(data)
        forecast = forecaster.predict(features)
        print(f"{product}: {forecast.mean:.0f} ±{forecast.ci_upper - forecast.mean:.0f}")

if __name__ == "__main__":
    main()
