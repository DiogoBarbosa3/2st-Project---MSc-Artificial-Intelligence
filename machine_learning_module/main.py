import pandas as pd
from eda import EDA
from preprocessing import Preprocessor

# === Ler o arquivo CSV e preparar os dados ===
pd.options.mode.copy_on_write = True

def main():
    # Caminho para o arquivo
    dataset_path = "retailigence_dataset_2024.csv"

    # Carregar dados
    df = load_data(dataset_path)

    # Pré-processamento
    df['actual_date'] = pd.to_datetime(df['actual_date'])
    df['month'] = df['actual_date'].dt.month.astype(str).str.zfill(2)
    df['year'] = df['actual_date'].dt.year
    df['location_code'] = df['location_code'].str.replace('A', '', regex=False)

    # Realizar EDA
    eda_instance = EDA(df)
    eda_instance.perform_eda()
    df = eda_instance.df

    # === Etapa 2: Pré-processamento ===
    print("\n=== Iniciando Pré-processamento ===")
    preprocessor = Preprocessor(df)
    preprocessor.handle_missing_values()
    preprocessor.feature_engineering()

    # Seleção de características
    target_column = 'total_gross_sum'
    preprocessor.feature_selection(target_column)
    preprocessor.feature_selection_rfe(target_column)

    # Balanceamento de dados
    balanced_df = preprocessor.balance_data('is_campaign_active')

    # Divisão em treino e teste
    X_train, X_test, y_train, y_test = preprocessor.split_data('is_campaign_active')
    print("Dados prontos para o modelo!\n")

def load_data(file_path):
    """
    Função para carregar o dataset de um arquivo CSV.
    """
    df = pd.read_csv(file_path, sep=';')
    print("\n=== Dataset Original Carregado ===")
    print(df.head())
    return df

if __name__ == "__main__":
    main()
