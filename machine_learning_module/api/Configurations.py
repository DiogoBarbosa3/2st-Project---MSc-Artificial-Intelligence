from machine_learning_module.api.providers.metrics.helpers.EPredictionMetricsStrategy import EPredictionMetricsStrategy

HISTORICAL_DATA_PATH = "machine_learning_module/artifacts/datasets/july_to_december2024data.csv"

# Make sure to keep both the model and the prediction metrics strategy in sync
MODEL_PATH = "machine_learning_module/artifacts/models/GB_15_ne200_lr008_md7_mss2_msl4_ss1.joblib"
PREDICTION_METRICS_STRATEGY = EPredictionMetricsStrategy.FIFTEEN_FEATURES

