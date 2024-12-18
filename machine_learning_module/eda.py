import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

class EDA:
    """
    Classe para realizar Análise Exploratória de Dados (EDA).
    Inclui métodos para geração de gráficos e apresentação de informações úteis.
    """

    def __init__(self, df):
        self.df = df

    def perform_eda(self):
        """
        Executa a Análise Exploratória de Dados no dataframe fornecido.
        """
        print("\n=== Informações Gerais do Dataset ===")
        print(self.df.info())

        # === Matriz de Correlação ===
        print("\n=== Gerando a Matriz de Correlação ===")
        self._plot_correlation_matrix()

        # === Gráficos Adicionais ===
        print("\n=== Criando Gráficos para Análise ===")
        self.df['year_month'] = self.df['actual_date'].dt.to_period('M') # Máscara: yyyy-mm --- Timestamp para a geração dos gráficos

        # === Outliers Check
        print("\n=== Antes do Outliter Check:", len(self.df))
        self.df = self.df[
            (
                    (self.df['total_gross_sum'] != 0) &
                    (self.df['number_transactions'] == self.df['number_sales_transactions'] + self.df['number_returns_transactions']) &
                    (self.df['number_sales_transactions'] != 0) &
                    (self.df['number_sales_items'] != 0) &
                    (self.df['total_items_transacted'] == self.df['number_sales_items'] + self.df['number_returns_items'])
            ) |
            (
                    (self.df['total_gross_sum'] == 0) &
                    (self.df['number_transactions'] == self.df['number_sales_transactions'] + self.df['number_returns_transactions']) &
                    (self.df['number_sales_transactions'] == 0) &
                    (self.df['number_sales_items'] == 0) &
                    (self.df['total_items_transacted'] == self.df['number_sales_items'] + self.df['number_returns_items'])
            )
            ]
        self.df = self.df[~self.df['location_code'].isin(map(str, [9, 11, 12, 13, 15, 17, 19, 20, 24, 25, 26, 29,
                                                    33, 50, 51, 53, 54, 55, 56, 59, 60, 65, 68,
                                                    72, 75, 78, 80, 81, 82, 83, 84, 85, 86, 88]))] # Excluir as lojas Espanholas
        print("\n=== Depois do Outliter Check: ", len(self.df))

        # === Definir as lojas selecionadas para cada gráfico
        locations_chart1_4 = ['2', '39', '49']  # Lojas para o Gráfico 1 e 4
        locations_chart2_3 = ['39']  # Lojas para os Gráficos 2 e 3
        self.plot_revenue_trend(locations_chart1_4)
        self.plot_transaction_trends(locations_chart2_3)
        self.plot_sales_returns_probability(locations_chart2_3)
        self.plot_items_comparison(locations_chart1_4, selected_month='11')

        self.df.drop('year_month', axis=1, inplace=True) # Coluna utilizada apenas para gráficos, é descartada.

    def _plot_correlation_matrix(self):
        correlation_matrix = self.df.corr()
        plt.figure(figsize=(12, 8))
        sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
        plt.title("Matriz de Correlação")
        plt.show()

    # === Gráfico 1: Evolução do rendimento faturado ===
    def plot_revenue_trend(self, locations_list):
        grouped_revenue = self.df.groupby(['year_month', 'location_code'])['total_gross_sum'].sum().reset_index()
        filtered_data = grouped_revenue[grouped_revenue['location_code'].isin(locations_list)]
        filtered_data = filtered_data.sort_values(by='year_month')
        plt.figure(figsize=(12, 6))
        for location in locations_list:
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
    def plot_transaction_trends(self, locations_list):
        grouped_transactions = self.df.groupby(['year_month', 'location_code'])[
            ['number_sales_transactions', 'number_returns_transactions']
        ].sum().reset_index()
        filtered_data = grouped_transactions[grouped_transactions['location_code'].isin(locations_list)]
        plt.figure(figsize=(14, 8))
        for location in locations_list:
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
    def plot_sales_returns_probability(self, locations_list):
        grouped_metrics = self.df.groupby(['year_month', 'location_code']).agg({
            'number_sales_transactions': 'sum',
            'number_returns_transactions': 'sum',
            'people_count': 'sum'
        }).reset_index()
        grouped_metrics['prob_sales_per_person'] = grouped_metrics['number_sales_transactions'] / grouped_metrics['people_count']
        grouped_metrics['prob_returns_per_person'] = grouped_metrics['number_returns_transactions'] / grouped_metrics['people_count']
        filtered_data = grouped_metrics[grouped_metrics['location_code'].isin(locations_list)]
        plt.figure(figsize=(14, 8))
        bar_width = 0.4
        for location in locations_list:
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
    def plot_items_comparison(self, locations_list, selected_month):
        filtered_data = self.df[(self.df['month'] == selected_month) & (self.df['location_code'].isin(locations_list))]
        grouped_data = filtered_data.groupby(['year', 'location_code']).agg({
            'number_sales_items': 'sum',
            'number_returns_items': 'sum'
        }).reset_index()
        years = grouped_data['year'].unique()
        locations_list = grouped_data['location_code'].unique()
        plt.figure(figsize=(12, 6))
        bar_width = 0.35
        x = range(len(years))
        for i, location in enumerate(locations_list):
            location_data = grouped_data[grouped_data['location_code'] == location]
            sales = location_data.set_index('year')['number_sales_items'].reindex(years, fill_value=0).values
            returns = location_data.set_index('year')['number_returns_items'].reindex(years, fill_value=0).values
            plt.bar([p + i * bar_width for p in x], sales, bar_width, label=f'Itens Vendidos - Loja {location}')
            plt.bar([p + i * bar_width for p in x], returns, bar_width, bottom=sales, label=f'Itens Devolvidos - Loja {location}')
        plt.xticks([p + bar_width * (len(locations_list) - 1) / 2 for p in x], years)
        plt.xlabel("Ano")
        plt.ylabel("Número de Itens")
        plt.title(f"Items Vendidos e Devolvidos no {selected_month} Mês por Ano")
        plt.legend(title='Tipo de Item e Loja', bbox_to_anchor=(1.05, 1), loc='upper left')
        plt.tight_layout()
        plt.show()
