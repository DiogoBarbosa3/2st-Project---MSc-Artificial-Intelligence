from sklearn.linear_model import LinearRegression

class LinearRegressionTraining:

    def __init__(self, input_df):
        self.input_df = input_df.copy()

    def build_model(self):
        return LinearRegression()

    def train_model(self, model, x_train, y_train):
        return model.fit(x_train, y_train)

    def predict(self, model, predict_val):
        return model.predict(predict_val)