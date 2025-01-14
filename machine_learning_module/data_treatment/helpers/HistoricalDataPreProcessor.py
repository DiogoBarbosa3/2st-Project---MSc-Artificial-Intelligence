import machine_learning_module.Utils as Utils

import numpy as np
from sklearn.impute import SimpleImputer


class HistoricalDataPreProcessor:
    def __init__(self, input_data):
        self.input_data = input_data
        self.excluded_data = None

    def perform_preprocessing(self):
        print("=== Starting Historical Data Pre Processing... ===\n")

        print("== Excluding data from 1 July 2024 to 31 December 2024 ==")
        self.exclude_jul_dec_2024_data()

        print("\n== Missing Values Check and Handling ==")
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
        print("Added conversion_tax feature.")

        self.input_data.drop(columns=['is_campaign_active'], inplace=True)
        print("Dropped is_campaign_active column, since its data is not enough to be used in the model (per EDA).")

    def add_feature(self, feature_name, feature_function):
        print(f"Adding feature: {feature_name}")
        self.input_data[feature_name] = self.input_data.apply(feature_function, axis=1)

    @staticmethod
    def calculate_conversion_tax(row):
        if row["people_count"] > 0:
            return round(row["total_items_transacted"] / row["people_count"], Utils.DEFAULT_ROUND_DIGITS)
        return np.nan

    def exclude_jul_dec_2024_data(self):
        """
        This method is responsible for cutting the dataset based, ensuring that the date interval from 1 July 2024 to
        31 December 2024 is removed from the dataset.
        This is only necessary so that we can use real values to make predictions later. Since we won't have the updated
        data of the future, we remove this subset to avoid any bias in the model and allow us to evaluate the model in
        a more realistic way.
        """
        print("Dataset rows before excluding data from 1 July 2024 to 31 December 2024: ", len(self.input_data))

        self.excluded_data = self.input_data[
            (self.input_data["actual_date"] >= "2024-07-01") & (self.input_data["actual_date"] <= "2024-12-31")
            ]

        self.input_data = self.input_data[
            (self.input_data["actual_date"] < "2024-07-01") | (self.input_data["actual_date"] > "2024-12-31")
            ]

        print("Dataset rows after excluding data from 1 July 2024 to 31 December 2024: ", len(self.input_data))

    def get_excluded_data(self):
        return self.excluded_data
