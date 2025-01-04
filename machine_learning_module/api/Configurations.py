from machine_learning_module.api.providers.metrics.helpers.EPredictionMetricsStrategy import EPredictionMetricsStrategy

HISTORICAL_DATA_PATH = "../artifacts/datasets/july_to_december2024data.csv"

# Make sure to keep both the model and the prediction metrics strategy in sync
MODEL_PATH = "../artifacts/models/GB_10_lr01_md7_ne200.joblib"
PREDICTION_METRICS_STRATEGY = EPredictionMetricsStrategy.TEN_FEATURES

