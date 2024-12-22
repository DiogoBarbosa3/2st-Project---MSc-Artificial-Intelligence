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
    historical_data_pre_processor.perform_preprocessing()

    # historical_data_pre_processor.feature_engineering()

    # Feature selection
    # target_column = 'total_gross_sum'
    # historical_data_pre_processor.feature_selection(target_column)
    # historical_data_pre_processor.feature_selection_rfe(target_column)

    # Data balancing
    # balanced_df = historical_data_pre_processor.balance_data('is_campaign_active')

    # Train-test split
    # X_train, X_test, y_train, y_test = historical_data_pre_processor.split_data('is_campaign_active')
    print("Dados prontos para o modelo!")


def temporary_transformer_runner():
    """
    Temporary function to run the transformer class and validate the output.
    This shall be removed in the future once it's possible to fully integrate it with the main function.
    """
    # Load the dataset
    input_data = load_dataframe_from_csv(DEFAULT_INPUT_DATASET_PATH)

    # Create the transformer instance
    default_transformer = FromHistoricalToTimeSeriesDatasetTransformer(input_data)

    # Transform the data
    transformed_data = default_transformer.transform_data()

    # Save the transformed data
    current_datetime = pd.Timestamp.now().strftime("%Y%m%d_%H%M%S")
    save_dataframe_to_csv(f"transformed_data_{current_datetime}.csv", transformed_data)

    # Example of personalized transformer
    custom_transformer = FromHistoricalToTimeSeriesDatasetTransformer(input_data, past_metrics_days=[1, 2, 3],
                                                                      last_n_days_avg_metrics=[7, 14])
    transformed_data_custom = custom_transformer.transform_data()

    # Save the transformed data
    save_dataframe_to_csv(f"transformed_data_custom_{current_datetime}.csv", transformed_data_custom)


if __name__ == "__main__":
    main()
    # temporary_transformer_runner()
