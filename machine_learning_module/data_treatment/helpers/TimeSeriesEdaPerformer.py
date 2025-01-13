import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.decomposition import PCA


class TimeSeriesEdaPerformer:
    """
    Exploratory Data Analysis (EDA) performer class.
    Includes methods for generating plots and presenting useful information.
    """
    def __init__(self, time_series_data):
        self.input_data = time_series_data.copy()

    def perform_time_series_eda(self):
        print("=== Starting Time Series Exploratory Data Analysis... ===\n")

        print("== General Dataset Info ==")
        print(self.input_data.info())

        print("\n== Correlation Matrix ==")
        self.present_correlation_matrix()

        print("\n== Principal Component Analysis (PCA) ==")
        self.present_pca()

        print("\n=== Time Series Exploratory Data Analysis Finished! ===\n")

        return self.input_data

    def present_correlation_matrix(self):
        correlation_matrix = self.input_data.corr()
        plt.figure(figsize=(12, 8))
        sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
        plt.title("Correlation Matrix")
        plt.show()

    def present_pca(self):
        pca = PCA(n_components=2)
        componentes = pca.fit_transform(self.input_data)
        plt.scatter(componentes [:, 0], componentes [:, 1], color="k")
        plt.legend()
        plt.show()



