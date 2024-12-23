from machine_learning_module.Utils import load_dataframe_from_csv, save_dataframe_to_csv
from machine_learning_module.data_treatment.EdaPerformer import EdaPerformer
from machine_learning_module.data_treatment.HistoricalDataPreProcessor import HistoricalDataPreProcessor
from machine_learning_module.data_treatment.FromHistoricalToTimeSeriesDatasetTransformer import \
    FromHistoricalToTimeSeriesDatasetTransformer

import pandas as pd
# Pandas config to improve performance
pd.options.mode.copy_on_write = True

DEFAULT_INPUT_DATASET_PATH = "./input_dataset.csv"


def main():
    # Load the dataset
    input_data = load_dataframe_from_csv(DEFAULT_INPUT_DATASET_PATH)
    print(input_data.head())

    # Perform EDA
    eda_performer = EdaPerformer(input_data)
    after_eda_data = eda_performer.perform_eda()

    # Perform Pre-processing
    historical_data_pre_processor = HistoricalDataPreProcessor(after_eda_data)
    pre_processed_historical_data = historical_data_pre_processor.perform_preprocessing()

    # Transform the data to time series
    time_series_transformer = FromHistoricalToTimeSeriesDatasetTransformer(pre_processed_historical_data)
    time_series_data = time_series_transformer.transform_data()
    save_dataframe_to_csv("time_series_data", time_series_data)

    # TimeSeriesPreProcessor
    # time_series_pre_processor = TimeSeriesPreProcessor(time_series_data)
    # final_data = time_series_pre_processor.perform_preprocessing()

    # Train-test split
    # X_train, X_test, y_train, y_test = historical_data_pre_processor.split_data('is_campaign_active')
    print("Dados prontos para o modelo!")


if __name__ == "__main__":
    main()
