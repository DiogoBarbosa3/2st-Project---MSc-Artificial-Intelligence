from machine_learning_module.Utils import load_dataframe_from_csv
from machine_learning_module.data_treatment.DataProcessorRunner import DataProcessorRunner
from machine_learning_module.data_treatment.helpers.TrainTestSplitter import TrainTestSplitter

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

    def model_xyz_runner(self, x_train, x_test, y_train, y_test):
        # Implement your model training and experimentation here, creating a model and training it with multiple hyperparameters
        # and evaluating the model with different metrics. Might be useful to use a grid search or random search for hyperparameter tuning
        pass


if __name__ == "__main__":
    model_trainer_runner = ModelTrainerRunner()
    model_trainer_runner.simple_run()
