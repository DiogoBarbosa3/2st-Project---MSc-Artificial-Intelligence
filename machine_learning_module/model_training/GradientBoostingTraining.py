from sklearn.ensemble import GradientBoostingRegressor

class GradientBoostingModel:
    def __init__(self, input_df):
        self.input_df = input_df.copy()

    def build_model(self, estimator, learn_rate, dept):
        return GradientBoostingRegressor(n_estimators=estimator, learning_rate=learn_rate, max_depth=dept)

    def training_model(self, model, x_train, y_train):
        return model.fit(x_train, y_train)

    def predict(self, model, predict_val):
        return model.predict(predict_val)