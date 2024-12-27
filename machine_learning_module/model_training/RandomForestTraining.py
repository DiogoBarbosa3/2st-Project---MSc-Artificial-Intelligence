from sklearn.ensemble import RandomForestRegressor

class RandomForestTraining:

    def __init__(self, input_df):
        self.input_df = input_df.copy()

    def build_model(self, estimator, depth, jobs):
        return RandomForestRegressor(n_estimators=estimator, max_depth=depth, n_jobs=jobs)

    def fit_model(self, model, x_train, y_train):
        return  model.fit(x_train, y_train)

    def predict(self, model, value_to_predict):
        return model.predict(value_to_predict)
