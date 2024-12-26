from sklearn.model_selection import train_test_split

class DataManager:

    def __init__(self, input_data):
        self.input_data = input_data
        self.excluded_data = None

    def split_data(self, target_variable, test_size=0.2, random_state=42):
        print("=== Starting Train-Test Split... ===")

        self.exclude_jul_dec_2024_data()

        x = self.input_data.drop(columns=[target_variable])
        y = self.input_data[target_variable]

        x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=test_size, random_state=random_state)

        print("=== Successfully split the data ===\n")
        return x_train, x_test, y_train, y_test

    def exclude_jul_dec_2024_data(self):
        """
        This method is responsible for cutting the dataset based, ensuring that the date interval from 1 July 2024 to
        31 December 2024 is removed from the dataset.
        This is only necessary so that we can use real values to make predictions later. Since we won't have the updated
        data of the future, we remove this subset to avoid any bias in the model and allow us to evaluate the model in
        a more realistic way.
        """
        print("=== Excluding data from 1 July 2024 to 31 December 2024... ===")
        self.input_data = self.input_data[
            (self.input_data["actual_date"] < "2024-07-01") | (self.input_data["actual_date"] > "2024-12-31")
        ]
        self.excluded_data = self.input_data[
            (self.input_data["actual_date"] >= "2024-07-01") & (self.input_data["actual_date"] <= "2024-12-31")
        ]

    def get_excluded_data(self):
        return self.excluded_data