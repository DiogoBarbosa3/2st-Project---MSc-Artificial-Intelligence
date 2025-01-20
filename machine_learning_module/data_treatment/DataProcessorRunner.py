from machine_learning_module.Utils import load_dataframe_from_csv, save_dataframe_to_csv
from machine_learning_module.data_treatment.helpers.HistoricalDataEdaPerformer import HistoricalDataEdaPerformer
from machine_learning_module.data_treatment.helpers.HistoricalDataPreProcessor import HistoricalDataPreProcessor
from machine_learning_module.data_treatment.helpers.FromHistoricalToTimeSeriesDatasetTransformer import \
    FromHistoricalToTimeSeriesDatasetTransformer
from machine_learning_module.data_treatment.helpers.TimeSeriesEdaPerformer import TimeSeriesEdaPerformer
from machine_learning_module.data_treatment.helpers.TimeSeriesPreProcessor import TimeSeriesPreProcessor

import pandas as pd
import concurrent.futures

# Pandas config to improve performance
pd.options.mode.copy_on_write = True

DEFAULT_INPUT_DATASET_PATH = "machine_learning_module/artifacts/datasets/input_dataset.csv"
DEFAULT_TIME_SERIES_DATA_PATH = "machine_learning_module/artifacts/datasets/time_series_data.csv"
DEFAULT_OUTPUT_FILE_NAME = "final_data"


class DataProcessorRunner:

    def multiple_n_features_selection_run(self):
        time_series_data = self.get_time_series_data("machine_learning_module/artifacts/datasets/time_series_data_with_lot_of_features.csv")

        print("=== Running the processing for different values of n_features_to_select ===")
        print("Values of n_features_to_select: [5, 7, 10, 15]")
        print("Total features in the dataset: ", len(time_series_data.columns))
        print("Total rows in the dataset: ", len(time_series_data))

        mandatory_columns = ["last_7d_avg_conversion_tax", "last_30d_avg_conversion_tax"]
        print("Mandatory columns: ", mandatory_columns)

        n_feature_values = [5, 7, 10, 15]

        # Run the processing in parallel for each value of n_features_to_select
        with concurrent.futures.ThreadPoolExecutor() as executor:
            futures = []
            for n_features in n_feature_values:
                futures.append(
                    executor.submit(self.perform_time_series_data_preprocessing, time_series_data,
                                    mandatory_columns,
                                    n_features))

            # Wait for all futures to complete and save the results
            for future in concurrent.futures.as_completed(futures):
                n_features = future.result()[0]
                final_data = future.result()[1]
                save_dataframe_to_csv(f"machine_learning_module/artifacts/datasets/{n_features}_features_data", final_data)

    def get_time_series_data(self, file_path=DEFAULT_TIME_SERIES_DATA_PATH):
        try:
            return load_dataframe_from_csv(file_path)
        except FileNotFoundError:
            print(f"Time series data file not found at {file_path}. Running the initial process.")
            self.run_initial_process(file_path)
            return load_dataframe_from_csv(file_path)

    def run_initial_process(self, output_file_name=DEFAULT_TIME_SERIES_DATA_PATH):
        # Load the dataset
        input_data = load_dataframe_from_csv(DEFAULT_INPUT_DATASET_PATH)
        print(input_data.head())

        # Historical Data Perform EDA
        historical_data_eda_performer = HistoricalDataEdaPerformer(input_data)
        after_historical_data__eda_data = historical_data_eda_performer.perform_eda()

        # Perform Historical Data Pre-processing
        pre_processed_historical_data = self.perform_historical_data_preprocessing(after_historical_data__eda_data)

        # Transform the data to time series
        time_series_data = self.perform_data_transformation_to_time_series(pre_processed_historical_data)
        if output_file_name.endswith(".csv"):
            output_file_name = output_file_name[:-4]
        save_dataframe_to_csv(output_file_name, time_series_data)

        # Time Series Perform EDA
        time_series_eda_performer = TimeSeriesEdaPerformer(time_series_data)
        after_time_series_eda_performer = time_series_eda_performer.perform_time_series_eda()

        save_dataframe_to_csv("machine_learning_module/artifacts/time_series_data", after_time_series_eda_performer)

    @staticmethod
    def perform_historical_data_preprocessing(after_eda_data):
        historical_data_pre_processor = HistoricalDataPreProcessor(after_eda_data)
        pre_processed_historical_data = historical_data_pre_processor.perform_preprocessing()

        # Save the excluded data as it will be useful for the API module
        save_dataframe_to_csv("machine_learning_module/artifacts/datasets/july_to_december2024data",
                              historical_data_pre_processor.get_excluded_data())
        return pre_processed_historical_data

    @staticmethod
    def perform_data_transformation_to_time_series(pre_processed_historical_data):
        time_series_transformer = FromHistoricalToTimeSeriesDatasetTransformer(pre_processed_historical_data,
                                                                               past_metrics_days=[1, 2, 4, 5, 6, 7],
                                                                               last_n_days_avg_metrics=[7, 30])
        time_series_data = time_series_transformer.transform_data()
        return time_series_data

    @staticmethod
    def perform_time_series_data_preprocessing(time_series_data, mandatory_columns=None, n_features_to_select=5):
        time_series_pre_processor = TimeSeriesPreProcessor(time_series_data, with_feature_removal=True,
                                                           mandatory_columns=mandatory_columns,
                                                           n_features_to_select=n_features_to_select)
        final_data = time_series_pre_processor.perform_preprocessing()

        return n_features_to_select, final_data


if __name__ == "__main__":
    processor = DataProcessorRunner()
    processor.multiple_n_features_selection_run()
    # processor.run_initial_process()
