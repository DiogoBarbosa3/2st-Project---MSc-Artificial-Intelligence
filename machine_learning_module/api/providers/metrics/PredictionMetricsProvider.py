import numpy as np
import pandas as pd
from threading import Lock

from machine_learning_module import Utils
from machine_learning_module.Utils import load_dataframe_from_csv
from machine_learning_module.api.Configurations import HISTORICAL_DATA_PATH, PREDICTION_METRICS_STRATEGY
from machine_learning_module.api.dto.PredictionMetrics.PredictionMetrics import \
    PredictionMetrics
from machine_learning_module.api.providers.metrics.helpers.EPredictionMetricsStrategy import EPredictionMetricsStrategy
from machine_learning_module.api.providers.metrics.helpers.FiveFeaturesMetricsHelper import FiveFeaturesMetricsHelper
from machine_learning_module.api.providers.metrics.helpers.TenFeaturesMetricsHelper import TenFeaturesMetricsHelper


class PredictionMetricsProvider:
    # Singleton implementation. Assures that only one instance of the class is created to avoid multiple data loads.
    _instance = None
    _lock = Lock()

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance.historical_data = cls.load_historical_data(HISTORICAL_DATA_PATH)
                print("Historical data loaded successfully.")
                print(cls._instance.historical_data.info)
        return cls._instance

    @staticmethod
    def load_historical_data(file_path):
        try:
            return load_dataframe_from_csv(file_path)
        except FileNotFoundError:
            raise FileNotFoundError(
                f"The historical data was not found. Please make sure the file exists, with path: {file_path}")

    def get_actual_items_for_day_slot_store(self, store_id: int, day: str, slot: int) -> int:
        return self.historical_data[
            (self.historical_data["location_code"] == store_id) &
            (self.historical_data["slot"] == slot) & (self.historical_data["actual_date"] == day)
            ]["total_items_transacted"].values[0]

    def get_prediction_metrics_for_day_slot_store(self, store_id: int, day: str, slot: int) -> PredictionMetrics:

        filtered_data = self.get_filtered_data(store_id, slot, day)
        if filtered_data is None:
            return PredictionMetrics(values=None)

        metrics = None
        if PREDICTION_METRICS_STRATEGY == EPredictionMetricsStrategy.FIVE_FEATURES:
            metrics = FiveFeaturesMetricsHelper.calculate_metrics(filtered_data, slot)
        elif PREDICTION_METRICS_STRATEGY == EPredictionMetricsStrategy.TEN_FEATURES:
            metrics = TenFeaturesMetricsHelper.calculate_metrics(filtered_data, slot)

        return PredictionMetrics(values=[metrics])

    def get_filtered_data(self, store_id, slot, day):
        print(self.historical_data.columns)
        historical_data = self.historical_data[
            (self.historical_data["location_code"] == store_id) &
            (self.historical_data["slot"] == slot)
            ]

        # Convert 'actual_date' to datetime for easier date filtering
        historical_data["actual_date"] = pd.to_datetime(historical_data["actual_date"])

        target_date = pd.to_datetime(day)
        # Ensure there is sufficient historical data
        if target_date not in historical_data["actual_date"].values:
            print(f"\033[91mNo data available for store: {store_id}, slot: {slot}, day: {target_date}")
            return None

        # Filter rows up to the target date (exclude future data and the target date itself)
        historical_data = historical_data[historical_data["actual_date"] < target_date]

        # Add conversion_tax column
        historical_data["conversion_tax"] = historical_data.apply(self.calculate_conversion_tax, axis=1)

        return historical_data

    @staticmethod
    def calculate_conversion_tax(row):
        if row["people_count"] > 0:
            round(row["total_items_transacted"] / row["people_count"], Utils.DEFAULT_ROUND_DIGITS)
        return np.nan
