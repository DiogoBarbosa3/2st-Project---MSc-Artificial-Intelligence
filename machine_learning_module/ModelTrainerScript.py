from typing import final

from machine_learning_module.Utils import load_dataframe_from_csv, save_dataframe_to_csv, calculate_rmse_metric, \
    calculate_mea_metric
from machine_learning_module.data_treatment.EdaPerformer import EdaPerformer
from machine_learning_module.data_treatment.HistoricalDataPreProcessor import HistoricalDataPreProcessor
from machine_learning_module.data_treatment.FromHistoricalToTimeSeriesDatasetTransformer import \
    FromHistoricalToTimeSeriesDatasetTransformer
from machine_learning_module.data_treatment.TimeSeriesPreProcessor import TimeSeriesPreProcessor
from machine_learning_module.data_treatment.TrainTestSplitter import TrainTestSplitter

import pandas as pd

from machine_learning_module.model_training.SVMTraining import SVMTraining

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
    # Save the excluded data as it will be useful for the API module
    save_dataframe_to_csv("api/july_to_december2024data", pre_processed_historical_data, with_timestamp=False)

    # Transform the data to time series
    time_series_transformer = FromHistoricalToTimeSeriesDatasetTransformer(pre_processed_historical_data)
    time_series_data = time_series_transformer.transform_data()

    # TimeSeriesPreProcessor
    time_series_pre_processor = TimeSeriesPreProcessor(time_series_data)
    final_data = time_series_pre_processor.perform_preprocessing()

    print(final_data.describe())

    # Train-test split
    train_test_splitter = TrainTestSplitter(final_data)
    x_train, x_test, y_train, y_test = train_test_splitter.split_data("total_items_transacted")

    print("Star training")
    model_training_and_experimentation(x_train, x_test, y_train, y_test)

def model_training_and_experimentation(x_train, x_test, y_train, y_test):
    # Call your methods for model training and experimentation here like in the examples below
    svr_model_runner(x_train, x_test, y_train, y_test)
    other_model_runner(x_train, x_test, y_train, y_test)

def svr_model_runner(x_train, x_test, y_train, y_test):
    #Hyper params
    kernel = 'rbf'
    c_value = 1.0
    epsilon = 0.2

    # Implement your model training and experimentation here, creating a model and training it with multiple hyperparameters
    # and evaluating the model with different metrics. Might be useful to use a grid search or random search for hyperparameter tuning
    model_build = SVMTraining.build_model(kernel, c_value, epsilon)
    model_fit = SVMTraining.train_model(model_build, x_train, y_train)
    predictions = model_fit.predict(x_test)

    rmse = calculate_rmse_metric(y_test,predictions)
    mae = calculate_mea_metric(y_test,predictions)

    print("Root Mean Squared Error (RMSE): "+ rmse)
    print("Mean Absolute Error (MAE): "+  mae)


    pass

def other_model_runner(x_train, x_test, y_train, y_test):
    # Implement your model training and experimentation here, creating a model and training it with multiple hyperparameters
    # and evaluating the model with different metrics. Might be useful to use a grid search or random search for hyperparameter tuning
    pass

if __name__ == "__main__":
    main()
