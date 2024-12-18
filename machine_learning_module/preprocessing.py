import pandas as pd
import numpy as np
from sklearn.impute import SimpleImputer
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.model_selection import train_test_split
from sklearn.utils import resample
from sklearn.feature_selection import RFE
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder


class Preprocessor:
    def __init__(self, df):
        """
        Inicializa a classe Preprocessor com o dataframe.
        Args:
            df (pd.DataFrame): Dataframe original.
        """
        self.df = df

    def handle_missing_values(self):
        """
        Trata valores ausentes no dataframe.
        """
        print("\n=== Colunas com valores ausentes ===")
        print(self.df.isnull().sum())

        numeric_columns = self.df.select_dtypes(include=[np.number]).columns
        imputer = SimpleImputer(strategy='mean')
        self.df[numeric_columns] = imputer.fit_transform(self.df[numeric_columns])
        print("\n=== Valores ausentes tratados ===")

    def feature_engineering(self):
        """
        Adiciona novas colunas baseadas nas existentes para melhorar o modelo.
        """
        if 'total_gross_sum' in self.df.columns and 'number_transactions' in self.df.columns:
            self.df['avg_transaction_value'] = self.df['total_gross_sum'] / (self.df['number_transactions'] + 1)

    def feature_selection(self, target_column, k=10):
        """
        Seleciona as melhores características para o modelo.
        Args:
            target_column (str): Nome da coluna alvo.
            k (int): Número de características a selecionar.
        """
        X = self.df.drop(columns=[target_column])
        y = self.df[target_column]

        numeric_columns = X.select_dtypes(include=[np.number]).columns
        k = min(k, len(numeric_columns))  # Garantir que não ultrapasse o número de colunas numéricas
        select_k_best = SelectKBest(score_func=f_classif, k=k)
        X_selected = select_k_best.fit_transform(X[numeric_columns], y)
        selected_columns = numeric_columns[select_k_best.get_support()]

        # self.df = self.df[selected_columns]
        # self.df[target_column] = y
        print("Colunas selecionadas:", selected_columns.tolist())

    def feature_selection_rfe(self, target_column, n_features_to_select=5):
        """
        Realiza seleção de características utilizando Recursive Feature Elimination (RFE).
        Args:
            target_column (str): Nome da coluna alvo.
            n_features_to_select (int): Número de características a selecionar.
        Returns:
            list: Lista das colunas selecionadas.
        """
        self.df.drop(['year_month','actual_date'], axis=1, inplace=True)
        X = self.df.drop(columns=[target_column])
        y = self.df[target_column]
        # Inicializar o modelo
        model = RandomForestRegressor(random_state=42)
        numeric_columns = X.select_dtypes(include=[np.number]).columns
        # Aplicar RFE
        rfe = RFE(estimator=model, n_features_to_select=n_features_to_select)
        rfe.fit(X, y)

        # Obter as colunas selecionadas
        selected_features = X.columns[rfe.support_].tolist()
        print("Colunas selecionadas pelo RFE:", selected_features)
        return selected_features

    def balance_data(self, target_column):
        """
        Balanceia o dataset para lidar com desbalanceamento de classes.
        Args:
            target_column (str): Nome da coluna alvo.
        Returns:
            pd.DataFrame: Dataset balanceado.
        """
        y = self.df[target_column]
        if y.nunique() <= 2:  # Verifica se é um problema binário
            imbalance_ratio = y.value_counts().min() / y.value_counts().max()
            print("Razão de desbalanceamento:", imbalance_ratio)

            if imbalance_ratio < 0.5:
                majority_class = self.df[self.df[target_column] == y.mode()[0]]
                minority_class = self.df[self.df[target_column] != y.mode()[0]]

                minority_upsampled = resample(
                    minority_class,
                    replace=True,
                    n_samples=len(majority_class),
                    random_state=42
                )

                self.df = pd.concat([majority_class, minority_upsampled])
                print("Dataset balanceado com oversampling.")

        return self.df

    def split_data(self, target_column, test_size=0.2):
        """
        Divide os dados em treino e teste.
        Args:
            target_column (str): Nome da coluna alvo.
            test_size (float): Proporção de teste.
        Returns:
            tuple: Dados de treino e teste (X_train, X_test, y_train, y_test).
        """
        X = self.df.drop(columns=[target_column])
        y = self.df[target_column]
        return train_test_split(X, y, test_size=test_size, random_state=42)
