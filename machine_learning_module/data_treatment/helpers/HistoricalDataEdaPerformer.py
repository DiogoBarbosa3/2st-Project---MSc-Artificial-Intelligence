import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


class HistoricalDataEdaPerformer:
    """
    Exploratory Data Analysis (EDA) performer class.
    Includes methods for generating plots and presenting useful information.
    """
    SPANISH_LOCATIONS = ['9', '11', '12', '13', '15', '17', '19', '20', '24', '25', '26', '29', '33', '50', '51', '53',
                         '54', '55', '56', '59', '60', '65', '68', '72', '75', '78', '80', '81', '82', '83', '84', '85',
                         '86', '88']

    def __init__(self, input_data, locations_chart1_4_aux=None, locations_chart2_3_aux=None, chart_4_month_aux=None):
        # === Define the selected stores for each chart
        if locations_chart1_4_aux is None:
            locations_chart1_4_aux = ['2', '39', '49']  # Stores for Charts 1 and 4
        if locations_chart2_3_aux is None:
            locations_chart2_3_aux = ['39']  # Stores for Charts 2 and 3
        if chart_4_month_aux is None:
            chart_4_month_aux = '11'  # Stores for Charts 2 and 3

        self.locations_chart1_4 = locations_chart1_4_aux
        self.locations_chart2_3 = locations_chart2_3_aux
        self.chart_4_selected_month = chart_4_month_aux
        self.input_data = input_data.copy()

    def perform_eda(self):
        print("=== Starting Historical Data Exploratory Data Analysis... ===\n")

        print("== General Dataset Info ==")
        print(self.input_data.info())

        self.eda_pre_steps()

        print("\n== Correlation Matrix ==")
        self.present_correlation_matrix()

        print("\n== Outliers Check and Removal ==")
        self.perform_outliers_check_and_removal()

        print("\n== Total Items Transacted Metrics ==")
        self.total_items_transacted_metrics()

        self.present_revenue_trend_plot()

        self.present_transaction_trends_plot()

        self.present_sales_returns_probability_plot()

        self.present_items_comparison_plot()

        self.present_campaigns_presence()

        self.eda_post_steps()

        print("\n=== Historical Data Exploratory Data Analysis Finished! ===\n")

        return self.input_data

    def eda_pre_steps(self):
        # Add temporary columns for EDA
        self.input_data['eda_actual_date'] = pd.to_datetime(self.input_data['actual_date'])
        self.input_data['eda_year_month'] = self.input_data['eda_actual_date'].dt.to_period('M')  # yyyy-mm mask applied
        self.input_data['eda_month'] = self.input_data['eda_actual_date'].dt.month.astype(str).str.zfill(2)
        self.input_data['eda_year'] = self.input_data['eda_actual_date'].dt.year
        self.input_data['location_code'] = self.input_data['location_code'].str.replace('A', '', regex=False)

    def present_correlation_matrix(self):
        data_for_corr = self.input_data.drop(columns=['actual_date', 'eda_year_month'])
        correlation_matrix = data_for_corr.corr()
        plt.figure(figsize=(12, 8))
        sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
        plt.title("Correlation Matrix")
        plt.show()

    def eda_post_steps(self):
        # Remove temporary columns only used for EDA
        self.input_data.drop('eda_year_month', axis=1, inplace=True)
        self.input_data.drop('eda_actual_date', axis=1, inplace=True)
        self.input_data.drop('eda_month', axis=1, inplace=True)
        self.input_data.drop('eda_year', axis=1, inplace=True)

    # === Chart 1: Evolution of Revenue ===
    def present_revenue_trend_plot(self):
        grouped_revenue = self.input_data.groupby(['eda_year_month', 'location_code'])[
            'total_gross_sum'].sum().reset_index()
        filtered_data = grouped_revenue[grouped_revenue['location_code'].isin(self.locations_chart1_4)]
        filtered_data = filtered_data.sort_values(by='eda_year_month')
        plt.figure(figsize=(12, 6))
        for location in self.locations_chart1_4:
            location_data = filtered_data[filtered_data['location_code'] == location]
            plt.plot(location_data['eda_year_month'].dt.to_timestamp(),  # Convert to timestamp for plotting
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

    # === Chart 2: Evolution of Transactions per Month ===
    def present_transaction_trends_plot(self):
        grouped_transactions = self.input_data.groupby(['eda_year_month', 'location_code'])[
            ['number_sales_transactions', 'number_returns_transactions']
        ].sum().reset_index()
        filtered_data = grouped_transactions[grouped_transactions['location_code'].isin(self.locations_chart2_3)]
        plt.figure(figsize=(14, 8))
        for location in self.locations_chart2_3:
            location_data = filtered_data[filtered_data['location_code'] == location]
            months = location_data['eda_year_month'].astype(str)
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

    # === Chart 3: Probability of Sales and Returns per Person ===
    def present_sales_returns_probability_plot(self):
        grouped_metrics = self.input_data.groupby(['eda_year_month', 'location_code']).agg({
            'number_sales_transactions': 'sum',
            'number_returns_transactions': 'sum',
            'people_count': 'sum'
        }).reset_index()
        grouped_metrics['prob_sales_per_person'] = grouped_metrics['number_sales_transactions'] / grouped_metrics[
            'people_count']
        grouped_metrics['prob_returns_per_person'] = grouped_metrics['number_returns_transactions'] / grouped_metrics[
            'people_count']
        filtered_data = grouped_metrics[grouped_metrics['location_code'].isin(self.locations_chart2_3)]
        plt.figure(figsize=(14, 8))
        bar_width = 0.4
        for location in self.locations_chart2_3:
            location_data = filtered_data[filtered_data['location_code'] == location]
            months = location_data['eda_year_month'].astype(str).tolist()
            sales_prob = location_data['prob_sales_per_person'].tolist()
            returns_prob = location_data['prob_returns_per_person'].tolist()
            x = range(len(months))
            plt.bar([p - bar_width / 2 for p in x], sales_prob, bar_width, label=f'Prob. de Venda - Loja {location}')
            plt.bar([p + bar_width / 2 for p in x], returns_prob, bar_width,
                    label=f'Prob. de Devolução - Loja {location}')
        plt.xticks(range(len(months)), months, rotation=45, ha='right')
        plt.xlabel("Mês")
        plt.ylabel("Probabilidade por Pessoa")
        plt.title("Probabilidade de Venda e Devolução por Pessoa ao Longo dos Anos")
        plt.legend(title='Tipo de Transação e Loja', bbox_to_anchor=(1.05, 1), loc='upper left')
        plt.tight_layout()
        plt.show()

    # === Chart 4: Comparatives - Sales and Returns (Items) per Month by Year and Store ===
    def present_items_comparison_plot(self):
        filtered_data = self.input_data[
            (self.input_data['eda_month'] == self.chart_4_selected_month) & (
                self.input_data['location_code'].isin(self.locations_chart1_4))]
        grouped_data = filtered_data.groupby(['eda_year', 'location_code']).agg({
            'number_sales_items': 'sum',
            'number_returns_items': 'sum'
        }).reset_index()
        years = grouped_data['eda_year'].unique()
        self.locations_chart1_4 = grouped_data['location_code'].unique()
        plt.figure(figsize=(12, 6))
        bar_width = 0.35
        x = range(len(years))
        for i, location in enumerate(self.locations_chart1_4):
            location_data = grouped_data[grouped_data['location_code'] == location]
            sales = location_data.set_index('eda_year')['number_sales_items'].reindex(years, fill_value=0).values
            returns = location_data.set_index('eda_year')['number_returns_items'].reindex(years, fill_value=0).values
            plt.bar([p + i * bar_width for p in x], sales, bar_width, label=f'Itens Vendidos - Loja {location}')
            plt.bar([p + i * bar_width for p in x], returns, bar_width, bottom=sales,
                    label=f'Itens Devolvidos - Loja {location}')
        plt.xticks([p + bar_width * (len(self.locations_chart1_4) - 1) / 2 for p in x], years)
        plt.xlabel("Ano")
        plt.ylabel("Número de Itens")
        plt.title(f"Items Vendidos e Devolvidos no {self.chart_4_selected_month} Mês por Ano")
        plt.legend(title='Tipo de Item e Loja', bbox_to_anchor=(1.05, 1), loc='upper left')
        plt.tight_layout()
        plt.show()

    def present_campaigns_presence(self):
        """
        Method to present the presence of campaigns in the dataset datewise - store agnostic.
        """
        campaigns_presence = self.input_data[self.input_data['is_campaign_active'] == True].groupby('actual_date')[
            'is_campaign_active'].sum()
        first_campaign_date = campaigns_presence.index.min()
        last_campaign_date = campaigns_presence.index.max()
        print("\n=== Campaigns Presence Datewise ===")
        print(f"First Campaign Date: {first_campaign_date}")
        print(f"Last Campaign Date: {last_campaign_date}")

    def perform_outliers_check_and_removal(self):
        print("Size of the dataset before outlier check: ", len(self.input_data))

        # Define conditions for valid rows
        def is_valid_sales_row(row):
            return (
                    row['total_gross_sum'] != 0 and
                    row['number_transactions'] == row['number_sales_transactions'] + row[
                        'number_returns_transactions'] and
                    row['number_sales_transactions'] != 0 and
                    row['number_sales_items'] != 0 and
                    row['total_items_transacted'] == row['number_sales_items'] + row['number_returns_items']
            )

        def is_valid_zero_gross_row(row):
            return (
                    row['total_gross_sum'] == 0 and
                    row['number_transactions'] == row['number_sales_transactions'] + row[
                        'number_returns_transactions'] and
                    row['number_sales_transactions'] == 0 and
                    row['number_sales_items'] == 0 and
                    row['total_items_transacted'] == row['number_sales_items'] + row['number_returns_items']
            )

        self.input_data = self.input_data[
            self.input_data.apply(lambda row: is_valid_sales_row(row) or is_valid_zero_gross_row(row), axis=1)
        ]
        print("Size of the dataset after outlier check: ", len(self.input_data))

        def remove_spanish_locations(self):
            """
            DEPRECATED: The removal of Spanish locations is no longer necessary as the dataset to train the model will
            be location agnostic. This method is kept here for historical purposes, and in case it's needed in the future.
            """
            self.input_data = self.input_data[
                ~self.input_data['location_code'].isin(self.SPANISH_LOCATIONS)]

    def total_items_transacted_metrics(self):
        mean_total_items_transacted = self.input_data['total_items_transacted'].mean()
        ean_total_items_transacted = self.input_data['total_items_transacted'].median()
        quartis_total_items_transacted = self.input_data['total_items_transacted'].quantile([0.25, 0.5, 0.75, 1])

        print(f"Mean of Total Items Transacted: {mean_total_items_transacted:.2f}")
        print(f"Median of Total Items Transacted: {ean_total_items_transacted:.2f}")
        print(f"\nQuantile of Total Items Transacted: \n{quartis_total_items_transacted}\n")

        # Calcular o terceiro quartil (Q3)
        q3 = self.input_data['total_items_transacted'].quantile(0.75)

        # Filtrar os dados para incluir apenas os valores acima do Q3
        dados_quarto_quartil = self.input_data[self.input_data['total_items_transacted'] > q3]

        # Calcular a média desses valores
        media_quarto_quartil = dados_quarto_quartil['total_items_transacted'].mean()

        print(f'Média do quarto quartil: {media_quarto_quartil:.2f}')

