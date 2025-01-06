import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


class TimeSeriesEdaPerformer:
    """
    Exploratory Data Analysis (EDA) performer class.
    Includes methods for generating plots and presenting useful information.
    """
    def __init__(self, input_data):
        self.input_data = input_data.copy()

    def perform_time_series_eda(self):
        print("=== Starting Time Series Exploratory Data Analysis... ===\n")

        print("== General Dataset Info ==")
        print(self.input_data.info())

        print("\n== Correlation Matrix ==")
        self.present_correlation_matrix()

        print("\n=== Time Series Exploratory Data Analysis Finished! ===\n")

        return self.input_data

    def present_correlation_matrix(self):
        correlation_matrix = self.input_data.corr()
        plt.figure(figsize=(12, 8))
        sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
        plt.title("Correlation Matrix")
        plt.show()


