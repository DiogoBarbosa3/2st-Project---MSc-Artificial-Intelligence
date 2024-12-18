import pandas as pd
import numpy as np


class FromStoresHistoryToTemporalInsightsDatasetTransformer:
    DEFAULT_SEPARATOR = ";"
    DEFAULT_OUTPUT_PATH = "transformed_dataset.csv"
    DEFAULT_ROUND_DIGITS = 3

    def __init__(self):
        self.numeric_fields = [
            "people_count",
            "total_gross_sum",
            "number_returns_items",
            "total_items_transacted",
        ]
        self.required_output_columns = [
            "slot",
            "day_before_people_count",  # The people count for the same slot in the previous day
            "day_before_total_gross_sum",  # The total gross sum for the same slot in the previous day
            "day_before_total_items_transacted",  # The total items transacted for the same slot in the previous day
            "day_before_conversion_tax",  # The conversion tax for the same slot in the previous day
            "two_days_before_people_count",  # The people count for the same slot two days before
            "two_days_before_total_gross_sum",  # The total gross sum for the same slot two days before
            "two_days_before_total_items_transacted",  # The total items transacted for the same slot two days before
            "two_days_before_conversion_tax",  # The conversion tax for the same slot two days before
            "last_week_people_count",  # The people count for the same slot in the previous week
            "last_week_total_gross_sum",  # The total gross sum for the same slot in the previous week
            "last_week_total_items_transacted",  # The total items transacted for the same slot in the previous week
            "last_week_conversion_tax",  # The conversion tax for the same slot in the previous week
            "last_90d_avg_people_count",  # The 90-day average of people count for the same slot
            "last_90d_avg_total_gross_sum",  # The 90-day average of total gross sum for the same slot
            "last_90d_avg_total_items_transacted",  # The 90-day average of total items transacted for the same slot
            "last_90d_avg_conversion_tax",  # The 90-day average of conversion tax for the same slot
            # The difference between the people count for the same slot in the previous day and week
            "delta_people_count_prev_day_vs_prev_week",
            # The difference between the total gross sum for the same slot in the previous day and week
            "delta_total_gross_sum_prev_day_vs_prev_week",
            # The difference between the total items transacted for the same slot in the previous day and week
            "delta_total_items_transacted_prev_day_vs_prev_week",
            "is_black_friday_active",
            "total_items_transacted",  # Target variable
        ]
        self.loaded_data = None
        self.transformed_data = None

    def load_data(self, input_file_path: str, separator: str = DEFAULT_SEPARATOR):
        """Load and preprocess the input dataset."""
        self.loaded_data = pd.read_csv(input_file_path, sep=separator, parse_dates=["actual_date"])
        self.loaded_data = self.loaded_data.sort_values(by=["location_code", "slot", "actual_date"]).reset_index(
            drop=True
        )

    def calculate_conversion_tax(self, row):
        if row["people_count"] > 0:
            return round(row["total_items_transacted"] / row["people_count"], self.DEFAULT_ROUND_DIGITS)
        return np.nan

    def transform_data(self):
        """Transform the dataset to generate required metrics."""
        data = self.loaded_data.copy()

        # Calculate conversion tax for the dataset
        data["conversion_tax"] = data.apply(self.calculate_conversion_tax, axis=1)

        # Create an empty DataFrame for the transformed data
        transformed_data = []

        # Process each location_code and slot independently
        grouped = data.groupby(["location_code", "slot"])
        for (location_code, slot), group in grouped:
            group = group.sort_values(by="actual_date")
            group = group.reset_index(drop=True)

            # Calculate metrics
            group["day_before_people_count"] = group["people_count"].shift(1)
            group["day_before_total_gross_sum"] = group["total_gross_sum"].shift(1)
            group["day_before_total_items_transacted"] = group["total_items_transacted"].shift(1)
            group["day_before_conversion_tax"] = group["conversion_tax"].shift(1)

            group["two_days_before_people_count"] = group["people_count"].shift(2)
            group["two_days_before_total_gross_sum"] = group["total_gross_sum"].shift(2)
            group["two_days_before_total_items_transacted"] = group["total_items_transacted"].shift(2)
            group["two_days_before_conversion_tax"] = group["conversion_tax"].shift(2)

            group["last_week_people_count"] = group["people_count"].shift(7)
            group["last_week_total_gross_sum"] = group["total_gross_sum"].shift(7)
            group["last_week_total_items_transacted"] = group["total_items_transacted"].shift(7)
            group["last_week_conversion_tax"] = group["conversion_tax"].shift(7)

            group["last_90d_avg_people_count"] = \
                group["people_count"].rolling(window=90, min_periods=1).mean().round(self.DEFAULT_ROUND_DIGITS)
            group["last_90d_avg_total_gross_sum"] = \
                group["total_gross_sum"].rolling(window=90, min_periods=1).mean().round(self.DEFAULT_ROUND_DIGITS)
            group["last_90d_avg_total_items_transacted"] = \
                group["total_items_transacted"].rolling(window=90, min_periods=1).mean().round(
                    self.DEFAULT_ROUND_DIGITS)
            group["last_90d_avg_conversion_tax"] = (
                group["conversion_tax"].rolling(window=90, min_periods=1).mean().round(self.DEFAULT_ROUND_DIGITS))

            group["delta_people_count_prev_day_vs_prev_week"] = (
                    group["day_before_people_count"] - group["last_week_people_count"].shift(1)
            ).round(self.DEFAULT_ROUND_DIGITS)
            group["delta_total_gross_sum_prev_day_vs_prev_week"] = (
                    group["day_before_total_gross_sum"] - group["last_week_total_gross_sum"].shift(1)
            ).round(self.DEFAULT_ROUND_DIGITS)
            group["delta_total_items_transacted_prev_day_vs_prev_week"] = (
                    group["day_before_total_items_transacted"] - group["last_week_total_items_transacted"].shift(1)
            ).round(self.DEFAULT_ROUND_DIGITS)

            transformed_data.append(group)

        # Concatenate all transformed groups
        self.transformed_data = pd.concat(transformed_data)

        # Filter columns to include only required output columns
        self.transformed_data = self.transformed_data[self.required_output_columns]

        # Drop rows with missing values
        self.transformed_data = self.transformed_data.dropna().reset_index(drop=True)

    def save_transformed_data(self, output_file_path: str = DEFAULT_OUTPUT_PATH, separator: str = DEFAULT_SEPARATOR):
        self.transformed_data.to_csv(output_file_path, sep=separator, index=False)
        print(f"Transformed data saved to {output_file_path}")

    def get_transformed_dataset(self):
        if self.transformed_data is None:
            raise ValueError("No transformed data. Please do execute the transform process")
        return self.transformed_data

# Usage example
transformer = FromStoresHistoryToTemporalInsightsDatasetTransformer()
transformer.load_data("retailigence_dataset_2024.csv")
transformer.transform_data()
transformer.save_transformed_data()
