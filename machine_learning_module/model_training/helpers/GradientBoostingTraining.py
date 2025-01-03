from sklearn.ensemble import GradientBoostingRegressor

from machine_learning_module.model_training.helpers.ModelTrainerUtils import build_grid_model


class GradientBoostingModel:
    def __init__(self, input_df):
        self.input_df = input_df.copy()

    @staticmethod
    def build_model(grid):
        model = GradientBoostingRegressor()
        return build_grid_model(grid,model,'neg_mean_absolute_error',10,1,-1)

    @staticmethod
    def training_model(model, x_train, y_train):
        return model.fit(x_train, y_train)

    @staticmethod
    def predict(model, predict_val):
        return model.predict(predict_val)