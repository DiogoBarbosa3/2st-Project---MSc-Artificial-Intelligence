import pandas as pd
import numpy as np


class FromHistoricalToTimeSeriesDatasetTransformer:
    DEFAULT_SEPARATOR = ";"
    DEFAULT_ROUND_DIGITS = 3

    def __init__(self, input_data, past_metrics_days=None, last_n_days_avg_metrics=None):
        if past_metrics_days is None:
            past_metrics_days = [1, 2, 7]
        if last_n_days_avg_metrics is None:
            last_n_days_avg_metrics = [7, 30]
        self.past_metrics_days = past_metrics_days
        self.last_n_days_avg_metrics = last_n_days_avg_metrics
        self.input_data = input_data

        self.numeric_fields = [
            "people_count",
            "total_gross_sum",
            "total_items_transacted",
            "conversion_tax",
        ]
        self.required_output_columns = [
            "slot",
            "is_black_friday_active",
            "total_items_transacted",  # Target variable
        ]
        # Dynamically create the required output columns for past metrics
        for days in past_metrics_days:
            for field in self.numeric_fields:
                self.required_output_columns.append(f"{days}d_before_{field}")
        for days in last_n_days_avg_metrics:
            for field in self.numeric_fields:
                self.required_output_columns.append(f"last_{days}d_avg_{field}")

        print("=== Successfully initialized the transformer ===")

    def calculate_conversion_tax(self, row):
        if row["people_count"] > 0:
            return round(row["total_items_transacted"] / row["people_count"], self.DEFAULT_ROUND_DIGITS)
        return np.nan

    def transform_data(self):
        print("=== Starting data transformation... ===")

        # Copy input data to avoid modifying the original dataset
        input_data = self.input_data.copy()

        # Calculate conversion tax for the dataset
        input_data["conversion_tax"] = input_data.apply(self.calculate_conversion_tax, axis=1)

        # Create an empty DataFrame for the transformed data
        transformed_data = []

        # Process each location_code and slot independently
        grouped = input_data.groupby(["location_code", "slot"])
        for (location_code, slot), group in grouped:
            group = group.sort_values(by="actual_date")
            group = group.reset_index(drop=True)

            self.create_past_metrics(group)

            self.create_last_n_days_avg_metrics(group)

            transformed_data.append(group)

        # Concatenate all transformed groups
        transformed_data = pd.concat(transformed_data)

        # Filter columns to include only required output columns
        transformed_data = transformed_data[self.required_output_columns]

        # Drop rows with missing values
        transformed_data = transformed_data.dropna().reset_index(drop=True)

        print("=== Data transformation completed successfully! ===")
        return transformed_data

    def create_last_n_days_avg_metrics(self, group):
        round_digits = self.DEFAULT_ROUND_DIGITS
        for n_days in self.last_n_days_avg_metrics:
            for field in self.numeric_fields:
                group[f"last_{n_days}d_avg_{field}"] = \
                    group[field].rolling(window=n_days, min_periods=1).mean().round(round_digits)

    def create_past_metrics(self, group):
        for n_days in self.past_metrics_days:
            for field in self.numeric_fields:
                group[f"{n_days}d_before_{field}"] = group[field].shift(n_days)
