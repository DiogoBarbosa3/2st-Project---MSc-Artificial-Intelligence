from sklearn.svm import SVR

class SVMTraining:
    def __init__(self, input_df):
        self.input_df = input_df.copy()

    def build_model(self,kernel, c_var, epsilon):
        return SVR(kernel=kernel, C=c_var, epsilon=epsilon)

    def train_model(self, model, x_train, y_train):
        return  model.fit(x_train, y_train)

    def predict(self, model, value_to_predict):
        return model.predict(value_to_predict)
    