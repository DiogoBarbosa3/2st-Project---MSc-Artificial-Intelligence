import machine_learning_module.Utils as Utils

import numpy as np
from sklearn.impute import SimpleImputer


class HistoricalDataPreProcessor:
    def __init__(self, input_data):
        self.input_data = input_data

    def perform_preprocessing(self):
        print("=== Starting Historical Data Pre Processing... ===\n")

        print("== Missing Values Check and Handling ==")
        self.check_and_handle_missing_values()

        print("\n== Feature Engineering ==")
        self.perform_feature_engineering()

        print("=== Historical Data Pre Processing Completed Successfully! ===\n")
        return self.input_data

    def check_and_handle_missing_values(self):
        if self.are_there_columns_with_missing_values():
            self.impute_missing_values()
            print("Missing values have been imputed.")
        else:
            print("There are no missing values in the dataset:")
            print('Column Name - Missing Values Count')
            print(self.input_data.isnull().sum())

    def are_there_columns_with_missing_values(self):
        return self.input_data.isnull().sum().any()

    def impute_missing_values(self, strategy='mean'):
        numeric_columns = self.input_data.select_dtypes(include=[np.number]).columns
        imputer = SimpleImputer(strategy=strategy)
        self.input_data[numeric_columns] = imputer.fit_transform(self.input_data[numeric_columns])

    def perform_feature_engineering(self):
        self.add_feature('conversion_tax', self.calculate_conversion_tax)

    def add_feature(self, feature_name, feature_function):
        print(f"Adding feature: {feature_name}")
        self.input_data[feature_name] = self.input_data.apply(feature_function, axis=1)

    @staticmethod
    def calculate_conversion_tax(row):
        if row["people_count"] > 0:
            return round(row["total_items_transacted"] / row["people_count"], Utils.DEFAULT_ROUND_DIGITS)
        return np.nan
