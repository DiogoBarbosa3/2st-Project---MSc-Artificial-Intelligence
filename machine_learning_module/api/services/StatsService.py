import json
import pandas as pd

SPANISH_LOCATIONS = ['9', '11', '12', '13', '15', '17', '19', '20', '24', '25', '26', '29', '33', '50', '51', '53',
                         '54', '55', '56', '59', '60', '65', '68', '72', '75', '78', '80', '81', '82', '83', '84', '85',
                         '86', '88']

def remove_spanish_locations(data):
    """Remove as localizações espanholas do DataFrame."""
    data = data[~data['location_code'].isin(SPANISH_LOCATIONS)]
    return data

def stat_sales(data, start_date=None, end_date=None):
    data['location_code'] = data['location_code'].str.lstrip('A')
    data = remove_spanish_locations(data)

    if start_date and end_date:
        data['actual_date'] = pd.to_datetime(data['actual_date'], format='%Y-%m-%d')
        data = data[(data['actual_date'] >= start_date) & (data['actual_date'] <= end_date)]

    # Total de vendas e produtos vendidos
    total_vendas = round(data['total_gross_sum'].sum(), 2)
    total_produtos_vendidos = data['number_sales_items'].sum()
    media_preco_venda = round(total_vendas / total_produtos_vendidos, 2)


    # # Média de vendas e produtos vendidos por loja
    vendas_por_loja = data.groupby('location_code').agg(
        averageSales=('total_gross_sum', 'mean'),
        averageProducts=('number_sales_items', 'mean')
    ).reset_index()

    # Adicionar "Store" antes de cada location_code
    vendas_por_loja['location_code'] = "Store" + vendas_por_loja['location_code']

    vendas_por_loja = vendas_por_loja.round({'averageSales': 2, 'averageProducts': 2})
    #
    vendas_por_loja_array = vendas_por_loja.to_dict(orient='records')
    #
    # # Resultado final em formato JSON
    resultado = {
        "totalSales": total_vendas,
        "totalProducts": int(total_produtos_vendidos),
        "averageSalePrice": media_preco_venda,
        "averageByStore": vendas_por_loja_array
    }
    return resultado

def stat_affluence(data, start_date=None, end_date=None):
    data['location_code'] = data['location_code'].str.lstrip('A')
    data = remove_spanish_locations(data)

    if start_date and end_date:
        data['actual_date'] = pd.to_datetime(data['actual_date'], format='%Y-%m-%d')
        data = data[(data['actual_date'] >= start_date) & (data['actual_date'] <= end_date)]

    # Total de pessoas
    total_pessoas = data['people_count'].sum()

    # Afiliência média geral
    average_affluence_total = data['people_count'].mean()


    # Métricas por loja
    affluence_por_loja = data.groupby('location_code').agg(
        media_afluencia=('people_count', 'mean'),
        total_vendas=('number_sales_items', 'mean')
    ).reset_index()

    # Adicionar "Store" antes de cada location_code
    affluence_por_loja['location_code'] = "Store" + affluence_por_loja['location_code']

    affluence_por_loja = affluence_por_loja.round({'media_afluencia': 2, 'total_vendas': 2})

    affluence_por_loja_array = affluence_por_loja.to_dict(orient='records')

    # Resultado final em formato JSON
    resultado = {
        "total_pessoas": int(total_pessoas),
        "average_affluence_total": round(average_affluence_total, 2),
        "medias_por_loja": affluence_por_loja_array
    }

    return resultado