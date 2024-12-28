from machine_learning_module.Utils import load_dataframe_from_csv, save_dataframe_to_csv
from machine_learning_module.data_treatment.helpers.EdaPerformer import EdaPerformer
from machine_learning_module.data_treatment.helpers.HistoricalDataPreProcessor import HistoricalDataPreProcessor
from machine_learning_module.data_treatment.helpers.FromHistoricalToTimeSeriesDatasetTransformer import \
    FromHistoricalToTimeSeriesDatasetTransformer
from machine_learning_module.data_treatment.helpers.TimeSeriesPreProcessor import TimeSeriesPreProcessor
from machine_learning_module.data_treatment.helpers.TrainTestSplitter import TrainTestSplitter

import pandas as pd

# Pandas config to improve performance
pd.options.mode.copy_on_write = True

DEFAULT_INPUT_DATASET_PATH = "./../input_dataset.csv"


def main():
    time_series_data = load_time_series_data() or execute_steps_until_time_series_data_is_available() or load_time_series_data()

    # TimeSeriesPreProcessor
    final_data = perform_time_series_data_preprocessing(time_series_data)
    save_dataframe_to_csv("final_data", final_data)


def load_time_series_data():
    try:
        time_series_data = load_dataframe_from_csv("./artifacts/time_series_data")
        return time_series_data
    except FileNotFoundError:
        return None


def execute_steps_until_time_series_data_is_available():
    # Load the dataset
    input_data = load_dataframe_from_csv(DEFAULT_INPUT_DATASET_PATH)
    print(input_data.head())

    # Perform EDA
    eda_performer = EdaPerformer(input_data)
    after_eda_data = eda_performer.perform_eda()

    # Perform Historical Data Pre-processing
    pre_processed_historical_data = perform_historical_data_preprocessing(after_eda_data)

    # Transform the data to time series
    time_series_data = perform_data_transformation_to_time_series(pre_processed_historical_data)
    save_dataframe_to_csv("time_series_data", time_series_data)


def perform_historical_data_preprocessing(after_eda_data):
    historical_data_pre_processor = HistoricalDataPreProcessor(after_eda_data)
    pre_processed_historical_data = historical_data_pre_processor.perform_preprocessing()

    # Save the excluded data as it will be useful for the API module
    save_dataframe_to_csv("api/july_to_december2024data", pre_processed_historical_data)
    return pre_processed_historical_data


def perform_data_transformation_to_time_series(pre_processed_historical_data):
    time_series_transformer = FromHistoricalToTimeSeriesDatasetTransformer(pre_processed_historical_data,
                                                                           past_metrics_days=[1, 2, 3, 4, 5, 6, 7],
                                                                           last_n_days_avg_metrics=[7, 10, 14, 21, 30])
    time_series_data = time_series_transformer.transform_data()
    return time_series_data


def perform_time_series_data_preprocessing(time_series_data):
    time_series_pre_processor = TimeSeriesPreProcessor(time_series_data, with_feature_removal=True,
                                                       n_features_to_select=5)
    final_data = time_series_pre_processor.perform_preprocessing()

    return final_data


if __name__ == "__main__":
    main()
