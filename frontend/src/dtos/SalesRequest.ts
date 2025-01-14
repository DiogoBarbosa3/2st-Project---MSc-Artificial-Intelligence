export interface SalesRequest {
    totalSales: number;
    totalProducts: number;
    averageSalePrice: number;
    chartTitle: string;
    eixoX: string,
    eixoY: string,
    averageByStore: { locationCode: string; averageSales: number; averageProducts: number }[];
  }
  