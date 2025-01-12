export interface AffluenceRequest {
    medias_por_loja: {
      locationCode: string; // Store location code
      media_afluencia: number; // Average affluence per store
      total_vendas: number; // Total sales for the store
    }[]; // This should be an array, not a single number
    total_pessoas: number; // Total people count, remains a number
    average_affluence_total: number
    chartTitle: string; // Chart title
    eixoX: string; // X-axis label
    eixoY: string; // Y-axis label
    chartData: {
      locationCode: number; // Store ID
      column1: number; // Numeric data for the chart
      column2: number; // Numeric data for the chart
    }[]; // Data for chart rendering
  }
  