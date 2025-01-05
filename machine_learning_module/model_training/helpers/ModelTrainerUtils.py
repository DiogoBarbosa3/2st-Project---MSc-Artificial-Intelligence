import time

import joblib
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.model_selection import GridSearchCV

from machine_learning_module.Utils import print_with_identifier


def train_and_evaluate_model(build_model_func, train_model_func, predict_func, param_grid, x_train, x_test,
                             y_train, y_test, model_name, suffix=None):
    grid_model = build_model_func(param_grid)
    start_time = time.time()
    grid_model = train_model_func(grid_model, x_train, y_train)
    end_time = time.time()
    y_pred = predict_func(grid_model.best_estimator_, x_test)

    # Evaluate the model
    print_with_identifier(f"{model_name} - MAE: {calculate_mae_metric(y_test, y_pred)}", suffix)
    print_with_identifier(f"{model_name} - RMSE: {calculate_rmse_metric(y_test, y_pred)}", suffix)
    best_params_str = str(get_best_param(grid_model))
    print_with_identifier(f"{model_name} - " + best_params_str, suffix)
    print_with_identifier(f"{model_name} - Time to train: {end_time - start_time}", suffix)

    return grid_model.best_estimator_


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


def calculate_mae_metric(y_test, y_predict):
    return mean_absolute_error(y_test, y_predict)


def calculate_rmse_metric(y_test, y_predict):
    return np.sqrt(mean_squared_error(y_test, y_predict))


def save_model(model, model_name):
    model_path = f"./../artifacts/models/{model_name}.joblib"
    joblib.dump(model, model_path)
    print(f"Model saved at {model_path}")
