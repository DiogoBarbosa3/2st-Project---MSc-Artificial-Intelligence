from sklearn.model_selection import train_test_split

class TrainTestSplitter:

    def __init__(self, input_data):
        self.input_data = input_data

    def split_data(self, target_variable, test_size=0.2, random_state=42):
        print("=== Starting Train-Test Split... ===")

        x = self.input_data.drop(columns=[target_variable])
        y = self.input_data[target_variable]

        x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=test_size, random_state=random_state)

        print("=== Successfully split the data ===\n")
        return x_train, x_test, y_train, y_test