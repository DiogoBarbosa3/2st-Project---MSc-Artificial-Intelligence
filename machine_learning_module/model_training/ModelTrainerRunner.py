from machine_learning_module.Utils import load_dataframe_from_csv, print_with_identifier
from machine_learning_module.data_treatment.DataProcessorRunner import DataProcessorRunner
from machine_learning_module.model_training.helpers.ModelTrainerUtils import train_and_evaluate_model, save_model
from machine_learning_module.model_training.helpers.TrainTestSplitter import TrainTestSplitter
from machine_learning_module.model_training.helpers.GradientBoostingTraining import GradientBoostingModel
from machine_learning_module.model_training.helpers.LinearRegressionTraining import LinearRegressionTraining
from machine_learning_module.model_training.helpers.RandomForestTraining import RandomForestTraining
from machine_learning_module.model_training.helpers.SVMTraining import SVMTraining

FIVE_FEATURES_DATASET = "../artifacts/datasets/five_features_data.csv"
TEN_FEATURES_DATASET = "../artifacts/datasets/ten_features_data.csv"
FIFTEEN_FEATURES_DATASET = "../artifacts/datasets/fifteen_features_data.csv"
TWENTY_FEATURES_DATASET = "../artifacts/datasets/twenty_features_data.csv"
TARGET_VARIABLE = "total_items_transacted"


class ModelTrainerRunner:

    def simple_run(self, final_data_path=FIVE_FEATURES_DATASET, suffix=None):
        final_data = self.get_final_data(final_data_path)

        # Train-test split
        train_test_splitter = TrainTestSplitter(final_data)
        x_train, x_test, y_train, y_test = train_test_splitter.split_data(TARGET_VARIABLE)

        self.models_runner(x_train, x_test, y_train, y_test, suffix)

    def multiple_datasets_run(self):
        """
        This method should be used to train and experiment with different datasets.
        It is useful to the investigation component of the project, allowing the sequential
        training and evaluation of all the models defined in @link: models_runner with different datasets.
        """
        # 5 Features dataset
        final_data = self.get_final_data(FIVE_FEATURES_DATASET)
        train_test_splitter = TrainTestSplitter(final_data)
        x_train, x_test, y_train, y_test = train_test_splitter.split_data(TARGET_VARIABLE)
        self.models_runner(x_train, x_test, y_train, y_test, "5")

        # 10 Features dataset
        final_data = self.get_final_data(TEN_FEATURES_DATASET)
        train_test_splitter = TrainTestSplitter(final_data)
        x_train, x_test, y_train, y_test = train_test_splitter.split_data(TARGET_VARIABLE)
        self.models_runner(x_train, x_test, y_train, y_test, "10")

        # 15 Features dataset
        final_data = self.get_final_data(FIFTEEN_FEATURES_DATASET)
        train_test_splitter = TrainTestSplitter(final_data)
        x_train, x_test, y_train, y_test = train_test_splitter.split_data(TARGET_VARIABLE)
        self.models_runner(x_train, x_test, y_train, y_test, "15")

        # 20 Features dataset
        # Note that from the conducted tests, the 20 features dataset was the worst performing one, so far
        final_data = self.get_final_data(TWENTY_FEATURES_DATASET)
        train_test_splitter = TrainTestSplitter(final_data)
        x_train, x_test, y_train, y_test = train_test_splitter.split_data(TARGET_VARIABLE)
        self.models_runner(x_train, x_test, y_train, y_test, "20")

    def train_and_save_model(self):
        """
        This method should be used to train a model and save it to be used in the future.
        To avoid unnecessary complexity, all its settings are customized and hardcoded, it
        can be changed manually according to needs.
        """
        # Change the path to the dataset to be used
        dataset_to_be_used_path = FIVE_FEATURES_DATASET
        final_data = self.get_final_data(dataset_to_be_used_path)

        train_test_splitter = TrainTestSplitter(final_data)
        x_train, x_test, y_train, y_test = train_test_splitter.split_data(TARGET_VARIABLE)

        # Change the model to be used
        model_runner_to_use = self.linear_regression_model_runner

        # Change to the grid to be used
        param_grid = {
            'copy_X': [True],
            'fit_intercept': [False],
            'positive': [True],
        }
        trained_model = model_runner_to_use(x_train, x_test, y_train, y_test, param_grid=param_grid)

        # Change the model_name to be saved
        model_name = "LR_5_cxTrue_fiFalse_pTrue"
        save_model(trained_model, model_name)

    def get_final_data(self, final_data_path=FIVE_FEATURES_DATASET):
        try:
            return load_dataframe_from_csv(final_data_path)
        except FileNotFoundError:
            self.execute_steps_until_final_data_is_available(final_data_path)
            return load_dataframe_from_csv(final_data_path)

    @staticmethod
    def execute_steps_until_final_data_is_available(output_file_name=FIVE_FEATURES_DATASET):
        data_processor_runner = DataProcessorRunner()
        data_processor_runner.simple_run(output_file_name)

    def models_runner(self, x_train, x_test, y_train, y_test, suffix=None):
        """
        This method should be used to train and experiment with different models.
        """
        # print_with_identifier("=== Starting Train SVR model ===", suffix)
        # print("\033[91mDue to resource and time constraints the SVR model was removed from the training process\033[0m")
        # The code remains here for future reference
        # self.svr_model_runner(x_train, x_test, y_train, y_test, suffix)
        # print_with_identifier("=== Finish Train SVR model ===", suffix)

        # print_with_identifier("=== Starting Train Linear Regression model ===", suffix)
        # self.linear_regression_model_runner(x_train, x_test, y_train, y_test, suffix)
        # print_with_identifier("=== Finish Train Linear Regression model ===", suffix)

        print_with_identifier("=== Starting Train Random Forest model ===", suffix)
        self.random_forest_model_runner(x_train, x_test, y_train, y_test, suffix)
        print_with_identifier("=== Finish Train Random Forest model ===", suffix)

        print_with_identifier("=== Starting Train Gradient Boosting model ===", suffix)
        self.gradient_boosting_model_runner(x_train, x_test, y_train, y_test, suffix)
        print_with_identifier("=== Finish Train Gradient Boosting model ===", suffix)

    @staticmethod
    def svr_model_runner(x_train, x_test, y_train, y_test, suffix=None, param_grid=None):
        if param_grid is None:
            param_grid = {
                'kernel': ['linear', 'rbf', 'poly'],  # Added polynomial kernel
                'C': [1.0, 10.0, 100.0],  # Regularization parameter
                'epsilon': [0.1, 0.2, 0.5],  # Epsilon in the loss function
                'degree': [2, 3, 4]  # Degree of the polynomial kernel function
            }
        return train_and_evaluate_model(SVMTraining.build_model, SVMTraining.train_model, SVMTraining.predict,
                                        param_grid, x_train, x_test, y_train, y_test, "SVR", suffix)

    @staticmethod
    def random_forest_model_runner(x_train, x_test, y_train, y_test, suffix=None, param_grid=None):
        if param_grid is None:
            param_grid = {
                'n_estimators': [250, 300, 350, 400],  # Number of trees
                'max_depth': [8, 9, 10, 11, 12, 15],  # Maximum depth of the tree
                'min_samples_split': [2, 4, 5, 6, 7, 10],  # Minimum samples to split a node
            }
        return train_and_evaluate_model(RandomForestTraining.build_model, RandomForestTraining.fit_model,
                                        RandomForestTraining.predict, param_grid, x_train, x_test, y_train, y_test,
                                        "Random Forest", suffix)

    @staticmethod
    def linear_regression_model_runner(x_train, x_test, y_train, y_test, suffix=None, param_grid=None):
        if param_grid is None:
            param_grid = {
                'fit_intercept': [True, False],  # Whether to fit the intercept term
                'copy_X': [True, False],  # Whether to copy the X data before fitting
                'positive': [False, True]  # Whether to restrict coefficients to be positive
            }
        return train_and_evaluate_model(LinearRegressionTraining.build_model, LinearRegressionTraining.train_model,
                                        LinearRegressionTraining.predict, param_grid, x_train, x_test, y_train, y_test,
                                        "Linear Regression", suffix)

    @staticmethod
    def gradient_boosting_model_runner(x_train, x_test, y_train, y_test, suffix=None, param_grid=None):
        if param_grid is None:
            param_grid = {
                'n_estimators': [200, 250, 300, 350],  # Number of boosting stages
                'learning_rate': [0.09, 0.1, 0.11],  # Shrinks the contribution of each tree
                'max_depth': [6, 7, 8],  # Maximum depth of individual trees
            }
        return train_and_evaluate_model(GradientBoostingModel.build_model, GradientBoostingModel.training_model,
                                        GradientBoostingModel.predict, param_grid, x_train, x_test, y_train, y_test,
                                        "Gradient Boosting", suffix)


if __name__ == "__main__":
    model_trainer_runner = ModelTrainerRunner()
    model_trainer_runner.multiple_datasets_run()
