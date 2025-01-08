import json
import pandas as pd


def stat_sales(data, start_date=None, end_date=None):

    if start_date and end_date:
        data['actual_date'] = pd.to_datetime(data['actual_date'], format='%Y-%m-%d')
        data = data[(data['actual_date'] >= start_date) & (data['actual_date'] <= end_date)]

    # Total de vendas e produtos vendidos
    total_vendas = data['total_gross_sum'].sum()
    total_produtos_vendidos = data['number_sales_items'].sum()

    # Média de preço de venda
    media_preco_venda = data['total_gross_sum'].mean()

    # # Média de vendas e produtos vendidos por loja
    vendas_por_loja = data.groupby('location_code').agg(
        media_vendas=('total_gross_sum', 'mean'),
        media_produtos=('number_sales_items', 'mean')
    ).reset_index()
    #
    vendas_por_loja_array = vendas_por_loja.to_dict(orient='records')
    #
    # # Resultado final em formato JSON
    resultado = {
        "total_vendas": total_vendas,
        "total_produtos_vendidos": int(total_produtos_vendidos),
        "media_preco_venda": media_preco_venda,
        "medias_por_loja": vendas_por_loja_array
    }
    return resultado

def stat_affluence(data, start_date=None, end_date=None):
    if start_date and end_date:
        data['actual_date'] = pd.to_datetime(data['actual_date'], format='%Y-%m-%d')
        data = data[(data['actual_date'] >= start_date) & (data['actual_date'] <= end_date)]

    # Total de pessoas
    total_pessoas = data['people_count'].sum()

    # Métricas por loja
    affluence_por_loja = data.groupby('location_code').agg(
        media_afluencia=('people_count', 'mean'),
        total_vendas=('number_sales_items', 'sum')
    ).reset_index()

    affluence_por_loja_array = affluence_por_loja.to_dict(orient='records')

    # Resultado final em formato JSON
    resultado = {
        "total_pessoas": int(total_pessoas),
        "medias_por_loja": affluence_por_loja_array
    }

    return resultado