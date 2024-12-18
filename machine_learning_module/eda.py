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
        self.df['year_month'] = self.df['actual_date'].dt.to_period('M')

        self.plot_revenue_trend()
        self.plot_transaction_trends()
        self.plot_sales_returns_probability()
        self.plot_items_comparison(selected_month='11')

    def _plot_correlation_matrix(self):
        numeric_df = self.df.select_dtypes(include=[np.number])  # Selecionar apenas colunas numéricas
        correlation_matrix = numeric_df.corr()
        plt.figure(figsize=(12, 8))
        sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
        plt.title("Matriz de Correlação")
        plt.show()

    def plot_revenue_trend(self):
        grouped_revenue = self.df.groupby(['year_month', 'location_code'])['total_gross_sum'].sum().reset_index()
        plt.figure(figsize=(12, 6))
        for location, data in grouped_revenue.groupby('location_code'):
            plt.plot(data['year_month'].dt.to_timestamp(), data['total_gross_sum'], label=f'Loja {location}')
        plt.xlabel("Mês")
        plt.ylabel("Rendimento Faturado")
        plt.title("Evolução do Rendimento Faturado por Loja ao Longo dos Anos")
        plt.legend()
        plt.show()

    def plot_transaction_trends(self):
        grouped_transactions = self.df.groupby(['year_month', 'location_code'])[
            ['number_sales_transactions', 'number_returns_transactions']].sum().reset_index()
        plt.figure(figsize=(14, 8))
        for location, data in grouped_transactions.groupby('location_code'):
            months = data['year_month'].astype(str)
            sales = data['number_sales_transactions']
            returns = data['number_returns_transactions']
            plt.bar(months, sales, label=f'Vendas - Loja {location}')
            plt.bar(months, returns, bottom=sales, label=f'Devoluções - Loja {location}')
        plt.xlabel("Mês")
        plt.ylabel("Número de Transações")
        plt.title("Evolução das Transações ao Longo dos Anos")
        plt.legend()
        plt.show()

    def plot_sales_returns_probability(self):
        grouped_metrics = self.df.groupby(['year_month', 'location_code']).agg({
            'number_sales_transactions': 'sum',
            'number_returns_transactions': 'sum',
            'people_count': 'sum'
        }).reset_index()
        grouped_metrics['prob_sales_per_person'] = grouped_metrics['number_sales_transactions'] / grouped_metrics['people_count']
        grouped_metrics['prob_returns_per_person'] = grouped_metrics['number_returns_transactions'] / grouped_metrics['people_count']
        plt.figure(figsize=(14, 8))
        for location, data in grouped_metrics.groupby('location_code'):
            months = data['year_month'].astype(str)
            plt.bar(months, data['prob_sales_per_person'], label=f'Prob. de Venda - Loja {location}')
            plt.bar(months, data['prob_returns_per_person'], label=f'Prob. de Devolução - Loja {location}')
        plt.xlabel("Mês")
        plt.ylabel("Probabilidade por Pessoa")
        plt.title("Probabilidade de Venda e Devolução por Pessoa ao Longo dos Anos")
        plt.legend()
        plt.show()

    def plot_items_comparison(self, selected_month):
        filtered_data = self.df[self.df['month'] == selected_month]
        grouped_data = filtered_data.groupby(['year', 'location_code']).agg({
            'number_sales_items': 'sum',
            'number_returns_items': 'sum'
        }).reset_index()
        plt.figure(figsize=(12, 6))
        bar_width = 0.35
        for location, data in grouped_data.groupby('location_code'):
            years = data['year']
            sales = data['number_sales_items']
            returns = data['number_returns_items']
            plt.bar(years, sales, bar_width, label=f'Vendas - Loja {location}')
            plt.bar(years, returns, bar_width, bottom=sales, label=f'Devoluções - Loja {location}')
        plt.xlabel("Ano")
        plt.ylabel("Número de Itens")
        plt.title(f"Itens Vendidos e Devolvidos no Mês {selected_month}")
        plt.legend()
        plt.show()
