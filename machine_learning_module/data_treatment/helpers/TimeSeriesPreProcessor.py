import numpy as np
import pandas as pd

from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.utils import resample
from sklearn.feature_selection import RFE
from sklearn.ensemble import RandomForestRegressor


class TimeSeriesPreProcessor:
    TARGET_COLUMN = 'total_items_transacted'
    DEFAULT_MANDATORY_COLUMNS = ['slot']
    DEFAULT_PERCENTAGE_FEATURE_TO_SELECT = 0.75

    def __init__(self, input_data, with_feature_removal=False, mandatory_columns=None, n_features_to_select=None):
        self.input_data = input_data
        self.with_feature_removal = with_feature_removal
        if mandatory_columns is None:
            self.mandatory_columns = []
        else:
            self.mandatory_columns = mandatory_columns

        self.n_features_to_select = n_features_to_select

    def perform_preprocessing(self):
        print("=== Starting Time Series Data Pre Processing... ===\n")

        print("== RFE Feature Selection ==")
        self.feature_selection_rfe(self.TARGET_COLUMN)

        print("== Balance Data ==")
        self.balance_data(self.TARGET_COLUMN)

        print("\n=== Pre Processing Finished! ===\n")
        return self.input_data

    def feature_selection(self, target_column, k=10):
        """
        Seleciona as melhores características para o modelo.
        Args:
            target_column (str): Nome da coluna alvo.
            k (int): Número de características a selecionar.
        """
        X = self.input_data.drop(columns=[target_column])
        y = self.input_data[target_column]

        numeric_columns = X.select_dtypes(include=[np.number]).columns
        k = min(k, len(numeric_columns))  # Garantir que não ultrapasse o número de colunas numéricas
        select_k_best = SelectKBest(score_func=f_classif, k=k)
        X_selected = select_k_best.fit_transform(X[numeric_columns], y)
        selected_columns = numeric_columns[select_k_best.get_support()]

        # self.df = self.df[selected_columns]
        # self.df[target_column] = y
        print("Colunas selecionadas:", selected_columns.tolist())

    def feature_selection_rfe(self, target_column):
        """
        Performs feature selection using Recursive Feature Elimination (RFE).
        """
        print("This process may take a while... come back later.")
        x = self.input_data.drop(columns=[target_column])
        y = self.input_data[target_column]

        model = RandomForestRegressor(random_state=42)

        if self.n_features_to_select is None:
            self.n_features_to_select = int(self.DEFAULT_PERCENTAGE_FEATURE_TO_SELECT * x.shape[1])

        rfe = RFE(estimator=model, n_features_to_select=self.n_features_to_select)
        rfe.fit(x, y)

        selected_features = x.columns[rfe.support_].tolist()
        print("\nRFE selected features:\n" + "\n".join(selected_features))

        if self.with_feature_removal:
            self.filter_features(selected_features)

        print("\n== RFE Feature Selection Completed! ==\n")

    def filter_features(self, selected_columns):
        """
        Filters the dataset columns based on the columns selected by RFE, preserving mandatory columns.
        """
        final_features = list(set(selected_columns + self.DEFAULT_MANDATORY_COLUMNS + self.mandatory_columns))
        self.input_data = self.input_data[final_features + [self.TARGET_COLUMN]]
        print("\nFinal features:\n" + "\n".join(final_features))

        return final_features

    def balance_data(self, target_column):
        """
        Balanceia o dataset para lidar com desbalanceamento de classes.
        Args:
            target_column (str): Nome da coluna alvo.
        Returns:
            pd.DataFrame: Dataset balanceado.
        """
        y = self.input_data[target_column]
        if y.nunique() <= 2:  # Verifica se é um problema binário
            imbalance_ratio = y.value_counts().min() / y.value_counts().max()
            print("Razão de desbalanceamento:", imbalance_ratio)

            if imbalance_ratio < 0.5:
                majority_class = self.input_data[self.input_data[target_column] == y.mode()[0]]
                minority_class = self.input_data[self.input_data[target_column] != y.mode()[0]]

                minority_upsampled = resample(
                    minority_class,
                    replace=True,
                    n_samples=len(majority_class),
                    random_state=42
                )

                self.input_data = pd.concat([majority_class, minority_upsampled])
                print("Dataset balanceado com oversampling.")

        return self.input_data
