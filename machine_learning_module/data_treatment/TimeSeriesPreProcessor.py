import numpy as np
import pandas as pd

from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.model_selection import train_test_split
from sklearn.utils import resample
from sklearn.feature_selection import RFE
from sklearn.ensemble import RandomForestRegressor


class TimeSeriesPreProcessor:

    TARGET_COLUMN = 'total_items_transacted'
    MANDATORY_COLUMNS = ['slot']

    def __init__(self, input_data):
        self.input_data = input_data

    def perform_preprocessing(self):
        print("=== Starting Time Series Data Pre Processing... ===\n")

        print("== Feature Selection RFE ==")
        self.feature_selection_rfe(self.TARGET_COLUMN)

        print("== Balance Data ==")
        self.balance_data(self.TARGET_COLUMN)

        print("== Split Data ==")
        self.split_data(self.TARGET_COLUMN)

        print("\n=== Pre Processing Finished! ===\n")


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

    def feature_selection_rfe(self, target_column, n_features_to_select=None):
        """
        Realiza seleção de características utilizando Recursive Feature Elimination (RFE).
        Args:
            target_column (str): Nome da coluna alvo.
            n_features_to_select (int): Número de características a selecionar.
        Returns:
            list: Lista das colunas selecionadas.
        """
        X = self.input_data.drop(columns=[target_column])
        y = self.input_data[target_column]
        # Inicializar o modelo
        model = RandomForestRegressor(random_state=42)
        numeric_columns = X.select_dtypes(include=[np.number]).columns
        # Aplicar RFE
        rfe = RFE(estimator=model, n_features_to_select=n_features_to_select)
        rfe.fit(X, y)

        # Obter as colunas selecionadas
        selected_features = X.columns[rfe.support_].tolist()
        print("Colunas selecionadas pelo RFE:", selected_features)

        # Chamar a função para filtrar colunas
        self.filter_columns(selected_features)

    def filter_columns(self, selected_columns):
        """
        Filtra as colunas no dataset com base nas colunas selecionadas pelo RFE, preservando as colunas importantes.

        Args:
            selected_columns (list): Lista de colunas selecionadas pelo RFE.

        Returns:
            None: Atualiza o dataset interno da classe.
        """
        final_columns = list(set(selected_columns + self.MANDATORY_COLUMNS))
        self.input_data = self.input_data[final_columns + [self.TARGET_COLUMN]]
        print("Colunas preservadas:", final_columns)
        print(self.input_data.info())

        return final_columns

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

    def split_data(self, target_column, test_size=0.2):
        """
        Divide os dados em treino e teste.
        Args:
            target_column (str): Nome da coluna alvo.
            test_size (float): Proporção de teste.
        Returns:
            tuple: Dados de treino e teste (X_train, X_test, y_train, y_test).
        """
        X = self.input_data.drop(columns=[target_column])
        y = self.input_data[target_column]
        return train_test_split(X, y, test_size=test_size, random_state=42)
