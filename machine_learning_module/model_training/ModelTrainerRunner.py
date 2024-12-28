from machine_learning_module import Utils
from machine_learning_module.Utils import load_dataframe_from_csv
from machine_learning_module.data_treatment.DataProcessorRunner import DataProcessorRunner
from machine_learning_module.model_training.helpers.TrainTestSplitter import TrainTestSplitter
from machine_learning_module.model_training.GradientBoostingTraining import GradientBoostingModel
from machine_learning_module.model_training.LinearRegressionTraining import LinearRegressionTraining
from machine_learning_module.model_training.RandomForestTraining import RandomForestTraining
from machine_learning_module.model_training.SVMTraining import SVMTraining



DEFAULT_FINAL_DATA_PATH = "./../artifacts/final_data.csv"


class ModelTrainerRunner:

    def simple_run(self):
        final_data_path = "./../artifacts/final_data_10.csv"
        final_data = self.get_final_data(final_data_path)

        # Train-test split
        train_test_splitter = TrainTestSplitter(final_data)
        x_train, x_test, y_train, y_test = train_test_splitter.split_data("total_items_transacted")

        self.model_training_and_experimentation(x_train, x_test, y_train, y_test)

    def multiple_datasets_run(self):
        # TODO: Implement the logic to run the model training and experimentation for multiple datasets
        pass

    def get_final_data(self, final_data_path=DEFAULT_FINAL_DATA_PATH):
        try:
            return load_dataframe_from_csv(final_data_path)
        except FileNotFoundError:
            self.execute_steps_until_final_data_is_available()
            return load_dataframe_from_csv(final_data_path)

    @staticmethod
    def execute_steps_until_final_data_is_available(output_file_name=DEFAULT_FINAL_DATA_PATH):
        data_processor_runner = DataProcessorRunner()
        data_processor_runner.simple_run(output_file_name)

    def model_training_and_experimentation(self, x_train, x_test, y_train, y_test):
        # Call your methods for model training and experimentation here like in the examples below
        self.model_xyz_runner(x_train, x_test, y_train, y_test)

        print("=== Starting Train SVR model ===")
        self.svr_model_runner(x_train, x_test, y_train, y_test)
        print("=== Finish Train SVR model ===")

        print("=== Starting Train Random Forest model ===")
        self.random_forest_model_runner(x_train, x_test, y_train, y_test)
        print("=== Finish Train Random Forest model ===")

        print("=== Starting Train Linear Regression model ===")
        self.linear_regression_model_runner(x_train, x_test, y_train, y_test)
        print("=== Finish Train Linear Regression model ===")

        print("=== Starting Train Gradient Boosting model ===")
        self.gradient_boosting_model_runner(x_train, x_test, y_train, y_test)
        print("=== Finish Train Gradient Boosting model ===")

    def model_xyz_runner(self, x_train, x_test, y_train, y_test):
        # Implement your model training and experimentation here, creating a model and training it with multiple hyperparameters
        # and evaluating the model with different metrics. Might be useful to use a grid search or random search for hyperparameter tuning
        pass

    @staticmethod
    def svr_model_runner(x_train, x_test, y_train, y_test):
        # Hyper params
        param_grid = {
            'kernel': ['rbf'],
            'C': [10.0],
            'epsilon': [0.1]
        }

        grid_model = SVMTraining.build_model(param_grid)
        # Get best model
        grid_model = SVMTraining.train_model(grid_model, x_train, y_train)
        y_pred = SVMTraining.predict(grid_model.best_estimator_, x_test)

        print("MAE of SVR: " + str(Utils.calculate_mea_metric(y_test, y_pred)))
        print("RMSE of SVR: " + str(Utils.calculate_rmse_metric(y_test, y_pred)))
        print(Utils.get_best_param(grid_model))

    @staticmethod
    def random_forest_model_runner(x_train, x_test, y_train, y_test):
        # Implement your model training and experimentation here, creating a model and training it with multiple hyperparameters
        # and evaluating the model with different metrics. Might be useful to use a grid search or random search for hyperparameter tuning
        param_grid = {
            'n_estimators': [100],
            'max_depth': [5]
        }
        grid_model = RandomForestTraining.build_model(param_grid)
        grid_model = RandomForestTraining.fit_model(grid_model, x_train, y_train)
        y_pred = RandomForestTraining.predict(grid_model.best_estimator_, x_test)

        print("MAE of Random Forest: " + str(Utils.calculate_mea_metric(y_test, y_pred)))
        print("RMSE of Random Forest: " + str(Utils.calculate_rmse_metric(y_test, y_pred)))
        print(Utils.get_best_param(grid_model))

    @staticmethod
    def linear_regression_model_runner(x_train, x_test, y_train, y_test):
        param_grid = {
            'fit_intercept': [True, False]
        }
        grid_model = LinearRegressionTraining.build_model(param_grid)
        grid_model = LinearRegressionTraining.train_model(grid_model, x_train, y_train)
        y_pred = LinearRegressionTraining.predict(grid_model.best_estimator_, x_test)

        print("MAE of Linear Regression: " + str(Utils.calculate_mea_metric(y_test, y_pred)))
        print("RMSE of Linear Regression: " + str(Utils.calculate_rmse_metric(y_test, y_pred)))
        print(Utils.get_best_param(grid_model))

    @staticmethod
    def gradient_boosting_model_runner(x_train, x_test, y_train, y_test):
        # Implement your model training and experimentation here, creating a model and training it with multiple hyperparameters
        # and evaluating the model with different metrics. Might be useful to use a grid search or random search for hyperparameter tuning
        param_grid = {
            'n_estimators': [100],
            'max_depth': [5],
            'learning_rate': [0.5]
        }

        grid_model = GradientBoostingModel.build_model(param_grid)
        grid_model = GradientBoostingModel.training_model(grid_model, x_train, y_train)
        y_pred = GradientBoostingModel.predict(grid_model.best_estimator_, x_test)

        print("MAE of Gradient Boosting: " + str(Utils.calculate_mea_metric(y_test, y_pred)))
        print("RMSE of Gradient Boosting: " + str(Utils.calculate_rmse_metric(y_test, y_pred)))
        print(Utils.get_best_param(grid_model))


if __name__ == "__main__":
    model_trainer_runner = ModelTrainerRunner()
    model_trainer_runner.simple_run()
