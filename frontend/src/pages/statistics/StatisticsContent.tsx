import React, { useState, useEffect } from "react";
import Tabs from "../../components/tabs/Tabs";
import SalesStats from "../../components/salesStats/SalesStats";
import AffluenceStats from "../../components/affluenceStats/AffluenceStats";

import "./StatisticsContent.css";

// Define types for your data (adjust these based on actual API responses)
interface SalesData {
  totalSales: string;
  totalProducts: string;
  averageSalePrice: string;
  chartTitle: string;
  eixoX: string,
  eixoY: string,
  chartData: { storeId: number; column1: number; column2: number }[];
}

interface AffluenceData {
  averageAffluence: string;
  totalAffluence: string,
  chartTitle: string,
  eixoX: string,
  eixoY: string,
  chartData: { storeId: number; column1: number, column2: number }[];
}

const StatisticsContent: React.FC = () => {
  const [loading, setLoading] = useState<boolean>(true);
  
  // Sales data state
  // column1 = dailySales
  // column2 = productsSold
  const [salesData, setSalesData] = useState<SalesData>({
    totalSales: "579",
    totalProducts: "241",
    averageSalePrice: "59",
    chartTitle: "Average Daily Sales per Store",
    eixoX: "Average Daily Sales per Store",
    eixoY: "Average Products Sold per Store",
    chartData: [
      { storeId: 1, column1: 5000, column2: 300 },
      { storeId: 2, column1: 4000, column2: 250 },
      { storeId: 3, column1: 4500, column2: 280 },
      { storeId: 4, column1: 3800, column2: 200 },
      { storeId: 5, column1: 5200, column2: 320 },]
  });

  // Affluence data state with initial default values
  // column1 = dailyAffluence
  // column2 = totalSales
  const [affluenceData, setAffluenceData] = useState<AffluenceData>({
    totalAffluence: "400",
    averageAffluence: "0",
    chartTitle: "Average Affluency per Store",
    eixoX: "Average Daily Affluence per Store",
    eixoY: "Number Sales",
    chartData: [
      { storeId: 1, column1: 2400, column2: 7800 },
      { storeId: 2, column1: 1000, column2: 550 },
      { storeId: 3, column1: 9500, column2: 980 },
      { storeId: 4, column1: 34800, column2: 100 },
      { storeId: 5, column1: 52200, column2: 720 },],
  });


  // Fetch data when the page loads
  useEffect(() => {
    fetchStatistics();
  }, []);

  const fetchStatistics = async () => {
    setLoading(true);
    try {
      // Replace these API calls with actual backend endpoints
      const salesResponse = await fetch("/api/sales");
      const affluenceResponse = await fetch("/api/affluence");

      const salesResult: SalesData = await salesResponse.json();
      const affluenceResult: AffluenceData = await affluenceResponse.json();

      setSalesData(salesResult);
      setAffluenceData(affluenceResult);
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
          <img src="/path/to/loading.gif" alt="Loading..." />
        </div>
      ) : (
        <Tabs
          tabs={[
            { label: "Sales", Content: <SalesStats data={salesData} /> },
            { label: "Affluence", Content: <AffluenceStats data={affluenceData} /> },
          ]}
        />
      )}
    </div>
  );
};

export default StatisticsContent;
