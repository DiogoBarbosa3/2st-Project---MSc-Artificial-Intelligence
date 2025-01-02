from sklearn.svm import SVR

from machine_learning_module.model_training.helpers.ModelTrainerUtils import build_grid_model


class SVMTraining:
    def __init__(self, input_df):
        self.input_df = input_df.copy()

    @staticmethod
    def build_model(grid):
        model = SVR()
        grid_model_ml = build_grid_model(grid, model, 'neg_mean_absolute_error', 5, 1, -1)
        return grid_model_ml

    @staticmethod
    def train_model(model, x_train, y_train):
        return model.fit(x_train, y_train)

    @staticmethod
    def predict(model, value_to_predict):
        return model.predict(value_to_predict)
