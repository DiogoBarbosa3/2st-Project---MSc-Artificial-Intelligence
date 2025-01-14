import React, { useState, useEffect } from "react";
import Tabs from "../../components/tabs/Tabs";
import SalesStats from "../../components/salesStats/SalesStats";
import AffluenceStats from "../../components/affluenceStats/AffluenceStats";
import { statsSales, statsAfluence } from "../../services/StatsService";

import "./StatisticsContent.css";

interface SalesData {
  totalSales: number;
  totalProducts: number;
  averageSalePrice: number;
  chartTitle: string;
  eixoX: string;
  eixoY: string;
  averageByStore: { locationCode: string; column1: number; column2: number }[]; // Updated for string locationCode
}

interface AffluenceData {
  totalAffluence: number;
  totalAverageAffluence: number;
  chartTitle: string;
  eixoX: string;
  eixoY: string;
  averageByStore: {
    locationCode: string; column1: number; column2: number;}[];
}

const StatisticsContent: React.FC = () => {
  const [loading, setLoading] = useState<boolean>(true);
  const [salesData, setSalesData] = useState<SalesData | null>(null);
  const [affluenceData, setAffluenceData] = useState<AffluenceData | null>(null);

  useEffect(() => {
    fetchStatistics();
  }, []);

  const fetchStatistics = async () => {
    setLoading(true);
    try {
      const startDate = new Date("2024-01-01");
      const endDate = new Date("2024-12-30");

      // Fetch sales data
      const salesResult = await statsSales(startDate, endDate);

      // Fetch affluence data
      const affluenceResult = await statsAfluence(startDate, endDate);

      // Set sales data
      setSalesData({
        totalSales: salesResult.totalSales,
        totalProducts: salesResult.totalProducts,
        averageSalePrice: salesResult.averageSalePrice,
        chartTitle: salesResult.chartTitle,
        eixoX: "Average Daily Sales per Store",
        eixoY: "Average Products Sold per Store",
        averageByStore: salesResult.averageByStore.map((store: any) => ({
          locationCode: store.location_code, // Using location_code from the API response
          column1: store.averageSales, // Renaming averageSales to column1
          column2: store.averageProducts, // Renaming averageProducts to column2
        })),
      });

      // Transform and set affluence data
      setAffluenceData({
        totalAffluence: affluenceResult.total_pessoas,
        totalAverageAffluence: affluenceResult.average_affluence_total,
        chartTitle: salesResult.chartTitle,
        eixoX: "Average Daily affluence per Store",
        eixoY: "Average Number of Sales",
        averageByStore: affluenceResult.medias_por_loja.map((store: any) => ({
          locationCode: store.location_code,
          column1: store.media_afluencia,
          column2: store.total_vendas,
        })),
      });
    } catch (error) {
      console.error("Error fetching statistics:", error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="statistics-page">
      {loading ? (
        <div className="loading">
          <img src="/assets/loading.gif" alt="Loading..." />
        </div>
      ) : (
        <Tabs
          tabs={[
            {
              label: "Sales",
              Content: salesData ? (
                <SalesStats data={salesData} />
              ) : (
                <div>No sales data available.</div>
              ),
            },
            {
              label: "Affluence",
              Content: affluenceData ? (
                <AffluenceStats data={affluenceData} />
              ) : (
                <div>No affluence data available.</div>
              ),
            },
          ]}
        />
      )}
    </div>
  );
};

export default StatisticsContent;
