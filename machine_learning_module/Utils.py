import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np
from sklearn.model_selection import GridSearchCV

DEFAULT_SEPARATOR = ";"
DEFAULT_ROUND_DIGITS = 3


def save_dataframe_to_csv(base_file_name: str, data, separator: str = DEFAULT_SEPARATOR, with_timestamp: bool = False):
    if with_timestamp:
        current_datetime = pd.Timestamp.now().strftime("%Y%m%d_%H%M%S")
        final_file_name = f"{base_file_name}_{current_datetime}.csv"
    else:
        final_file_name = f"{base_file_name}.csv"
    data.to_csv(final_file_name, sep=separator, index=False)
    print(f"=== Saved file to {final_file_name} ===\n")


def load_dataframe_from_csv(file_path):
    df = pd.read_csv(file_path, sep=DEFAULT_SEPARATOR)
    print(f"=== Loaded data from {file_path} successfully ===\n")
    return df


def calculate_mea_metric(y_test, y_predict):
    return mean_absolute_error(y_test, y_predict)


def calculate_rmse_metric(y_test, y_predict):
    return np.sqrt(mean_squared_error(y_test, y_predict))


def build_grid_model(grid, model, scoring, cv, verbose, jobs):
    return GridSearchCV(estimator=model,
                        param_grid=grid,
                        scoring=scoring,
                        n_jobs=jobs,
                        cv=cv,
                        verbose=verbose,
                        refit=True)


def get_best_param(grid_model):
    return grid_model.best_params_
