import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from sklearn.impute import SimpleImputer
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.utils import resample
from sklearn.model_selection import train_test_split

# === Ler o arquivo CSV e preparar os dados
pd.options.mode.copy_on_write = True
df = pd.read_csv("retailigence_dataset_2024.csv", sep=';')
df_original = df.copy()
print("\n=== Data Types do Dataset Original ===")
df.info()

# === Pre-Processamento
df['actual_date'] = pd.to_datetime(df['actual_date'])
df['location_code'] = df['location_code'].str.replace('A', '', regex=False)
df['month'] = df['actual_date'].dt.month.astype(str).str.zfill(2)  # Extrair o mês como string
df['year'] = df['actual_date'].dt.year  # Extrair o ano

# === Gerar a matriz de correlação
correlation_matrix = df.corr()
plt.figure(figsize=(12, 8))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
plt.title("Matriz de Correlação")
plt.show()

# === EDA
df['year_month'] = df['actual_date'].dt.to_period('M') # Máscara: yyyy-mm --- Timestamp para a geração dos gráficos

# === Outliers Check
print("\n=== Antes do Outliter Check:", len(df))
df = df[
    (
            (df['total_gross_sum'] != 0) &
            (df['number_transactions'] == df['number_sales_transactions'] + df['number_returns_transactions']) &
            (df['number_sales_transactions'] != 0) &
            (df['number_sales_items'] != 0) &
            (df['total_items_transacted'] == df['number_sales_items'] + df['number_returns_items'])
    ) |
    (
            (df['total_gross_sum'] == 0) &
            (df['number_transactions'] == df['number_sales_transactions'] + df['number_returns_transactions']) &
            (df['number_sales_transactions'] == 0) &
            (df['number_sales_items'] == 0) &
            (df['total_items_transacted'] == df['number_sales_items'] + df['number_returns_items'])
    )
    ]

df = df[~df['location_code'].isin(map(str, [9, 11, 12, 13, 15, 17, 19, 20, 24, 25, 26, 29,
                                            33, 50, 51, 53, 54, 55, 56, 59, 60, 65, 68,
                                            72, 75, 78, 80, 81, 82, 83, 84, 85, 86, 88]))] # Excluir as lojas Espanholas
print("\n=== Depois do Outliter Check: ", len(df))

# === Definir as lojas selecionadas para cada gráfico
locations_chart1_4 = ['2', '39', '88']  # Lojas para o Gráfico 1 e 4
locations_chart2_3 = ['39']  # Lojas para os Gráficos 2 e 3

# === Gráfico 1: Evolução do rendimento faturado ===
grouped_revenue = df.groupby(['year_month', 'location_code'])['total_gross_sum'].sum().reset_index()
filtered_data = grouped_revenue[grouped_revenue['location_code'].isin(locations_chart1_4)]

filtered_data = filtered_data.sort_values(by='year_month')

plt.figure(figsize=(12, 6))
for location in locations_chart1_4:
    location_data = filtered_data[filtered_data['location_code'] == location]
    plt.plot(location_data['year_month'].dt.to_timestamp(),  # Converter para timestamp para plotagem
             location_data['total_gross_sum'],
             label=f'Loja {location}')

plt.xlabel("Mês")
plt.ylabel("Rendimento Faturado")
plt.title("Evolução do Rendimento Faturado por Loja ao Longo dos Anos")
plt.legend(title='Loja')
plt.gca().xaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter('%Y-%m'))
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()

# === Gráfico 2: Evolução das transações por mês ===
grouped_transactions = df.groupby(['year_month', 'location_code'])[
    ['number_sales_transactions', 'number_returns_transactions']
].sum().reset_index()

filtered_data = grouped_transactions[grouped_transactions['location_code'].isin(locations_chart2_3)]

plt.figure(figsize=(14, 8))
for location in locations_chart2_3:
    location_data = filtered_data[filtered_data['location_code'] == location]
    months = location_data['year_month'].astype(str)
    sales = location_data['number_sales_transactions']
    returns = location_data['number_returns_transactions']
    plt.bar(months, sales, label=f'Vendas - Loja {location}')
    plt.bar(months, returns, bottom=sales, label=f'Devoluções - Loja {location}')
plt.xlabel("Mês")
plt.ylabel("Número de Transações")
plt.title("Evolução das Transações ao Longo dos Anos")
plt.legend(title='Tipo de Transação', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()

# === Gráfico 3: Probabilidade de vendas e devoluções por pessoa ===
grouped_metrics = df.groupby(['year_month', 'location_code']).agg({
    'number_sales_transactions': 'sum',
    'number_returns_transactions': 'sum',
    'people_count': 'sum'
}).reset_index()
grouped_metrics['prob_sales_per_person'] = grouped_metrics['number_sales_transactions'] / grouped_metrics['people_count']
grouped_metrics['prob_returns_per_person'] = grouped_metrics['number_returns_transactions'] / grouped_metrics['people_count']

filtered_data = grouped_metrics[grouped_metrics['location_code'].isin(locations_chart2_3)]

plt.figure(figsize=(14, 8))
bar_width = 0.4
for location in locations_chart2_3:
    location_data = filtered_data[filtered_data['location_code'] == location]
    months = location_data['year_month'].astype(str).tolist()
    sales_prob = location_data['prob_sales_per_person'].tolist()
    returns_prob = location_data['prob_returns_per_person'].tolist()
    x = range(len(months))
    plt.bar([p - bar_width / 2 for p in x], sales_prob, bar_width, label=f'Prob. de Venda - Loja {location}')
    plt.bar([p + bar_width / 2 for p in x], returns_prob, bar_width, label=f'Prob. de Devolução - Loja {location}')
plt.xticks(range(len(months)), months, rotation=45, ha='right')
plt.xlabel("Mês")
plt.ylabel("Probabilidade por Pessoa")
plt.title("Probabilidade de Venda e Devolução por Pessoa ao Longo dos Anos")
plt.legend(title='Tipo de Transação e Loja', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()

# === Gráfico 4: Comparativos - Vendas e Devoluções (Itens) no Mês por Ano e Loja ===
# Parâmetros do gráfico
selected_month = '11'  # Exemplo: novembro

filtered_data = df[(df['month'] == selected_month) & (df['location_code'].isin(locations_chart1_4))]

grouped_data = filtered_data.groupby(['year', 'location_code']).agg({
    'number_sales_items': 'sum',
    'number_returns_items': 'sum'
}).reset_index()
years = grouped_data['year'].unique()
locations = grouped_data['location_code'].unique()

plt.figure(figsize=(12, 6))
bar_width = 0.35
x = range(len(years))
for i, location in enumerate(locations):
    location_data = grouped_data[grouped_data['location_code'] == location]
    sales = location_data.set_index('year')['number_sales_items'].reindex(years, fill_value=0).values
    returns = location_data.set_index('year')['number_returns_items'].reindex(years, fill_value=0).values
    plt.bar([p + i * bar_width for p in x], sales, bar_width, label=f'Itens Vendidos - Loja {location}')
    plt.bar([p + i * bar_width for p in x], returns, bar_width, bottom=sales, label=f'Itens Devolvidos - Loja {location}')
plt.xticks([p + bar_width * (len(locations) - 1) / 2 for p in x], years)
plt.xlabel("Ano")
plt.ylabel("Número de Itens")
plt.title(f"Items Vendidos e Devolvidos no {selected_month} Mês por Ano")
plt.legend(title='Tipo de Item e Loja', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()

df.drop('year_month', axis=1, inplace=True) # Coluna utilizada apenas para gráficos, é descartada.

print("\n=== Data Types do Dataset Processado ===")
df.info()

# Pre processamento

# 1. Feature Imputation (Tratamento de valores ausentes)
#Verificar NaN´s
print("\n=== Colunas com NaNs ===")
print(df.isnull().any(axis=0))
# imputer = SimpleImputer(strategy='mean')  # Substituir valores ausentes pela média
# numeric_columns = df.select_dtypes(include=[np.number]).columns
# df[numeric_columns] = imputer.fit_transform(df[numeric_columns])


##############
# Tendo em conta o nosso Dataset acho que Feature Encoding e Feature Normalization nao faz sentido
##############

# 2. Feature Encoding (Codificação de variáveis categóricas)
# categorical_columns = dataset.select_dtypes(include=['object']).columns
# print("categorical columns:", categorical_columns)
# encoder = OneHotEncoder(sparse_output=False, drop='first')
# encoded_features = pd.DataFrame(encoder.fit_transform(dataset[categorical_columns]),
#                                 columns=encoder.get_feature_names_out(categorical_columns))
#
# # Remover as colunas categóricas originais e adicionar as codificadas
# dataset = dataset.drop(columns=categorical_columns)
# dataset = pd.concat([dataset, encoded_features], axis=1)
# dataset.to_csv('dataset_teste2.csv', sep=';')
# print(dataset['location_code'])

# 3. Feature Normalization (Normalização das variáveis)
# scaler = StandardScaler()  # Normalização com média 0 e desvio padrão 1
# print(dataset[numeric_columns])
# dataset[numeric_columns] = scaler.fit_transform(dataset[numeric_columns])
# print(dataset[numeric_columns])

# 4. Feature Engineering (Criação de novas características)
# Exemplo: Adicionar uma nova coluna baseada em outras
if 'total_gross_sum' in df.columns and 'number_transactions' in df.columns:
    df['avg_transaction_value'] = df['total_gross_sum'] / (df['number_transactions'] + 1)

    # print(df['avg_transaction_value'])


# 5. Feature Selection (Seleção de características)
X = df.drop(columns=['total_gross_sum'])
y = df['total_gross_sum']  # Alvo
# Ajustar k para o número máximo de características disponíveis
k = min(10, X.select_dtypes(include=[np.number]).shape[1])
select_k_best = SelectKBest(score_func=f_classif, k=k)
X_selected = select_k_best.fit_transform(X.select_dtypes(include=[np.number]), y)  # Seleção apenas em colunas numéricas
selected_columns = X.select_dtypes(include=[np.number]).columns[select_k_best.get_support()]
df = df[selected_columns]
df['total_gross_sum'] = y
print("Colunas selecionadas:", selected_columns.tolist())


# # 6. Dealing with Data Imbalances (Balanceamento do dataset)
# # Exemplo: Oversampling da classe minoritária
target_column = 'is_campaign_active'
y = df_original[target_column]
X = df_original.drop(columns=[target_column])

if y.nunique() <= 2:  # Verifica se é um problema binário
    imbalance_ratio = y.value_counts().min() / y.value_counts().max()
    print("Razão de desbalanceamento:", imbalance_ratio)

    # Aplicar oversampling se a razão for menor que 0.5 (muito desbalanceado)
    if imbalance_ratio < 0.5:
        majority_class = df_original[df_original[target_column] == y.mode()[0]]
        minority_class = df_original[df_original[target_column] != y.mode()[0]]

        # Aumentar a classe minoritária
        minority_upsampled = resample(
            minority_class,
            replace=True,
            n_samples=len(majority_class),
            random_state=42
        )

        # Concatenar os datasets
        dataset_balanced = pd.concat([majority_class, minority_upsampled])
    else:
        dataset_balanced = df_original
else:
    print("Problema não é binário. Oversampling não aplicado.")
    dataset_balanced = df_original

# Dividir em treino e teste
X = dataset_balanced.drop(columns=[target_column])
y = dataset_balanced[target_column]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Dados balanceados:")
print(y_train.value_counts(), "\n")