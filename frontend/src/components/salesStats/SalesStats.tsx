import React from "react";
import NumberStat from "../numberStat/NumberStat"; // Component for number + title
import BarChart from "../barChart/BarChart"; // Reusable bar chart component
import "./SalesStats.css";

interface SalesStatsProps {
  data: {
    totalSales: string;
    totalProducts: string;
    averageSalePrice: string;
    chartTitle: string,
    eixoX: string,
    eixoY: string,
    chartData: { storeId: number; column1: number; column2: number }[];
  };
}

const SalesStats: React.FC<SalesStatsProps> = ({ data }) => {
  return (
    <div className="sales-stats">
      {/* Stats Numbers */}
      <div className="stats-numbers">
        <NumberStat title="Total Sales" number={data.totalSales} />
        <NumberStat title="Total Products Sold" number={data.totalProducts} />
        <NumberStat title="Average Sale Price" number={data.averageSalePrice} />
      </div>

      {/* Stats Chart */}
      <div className="stats-chart">
        <h3>{data.chartTitle}</h3>
        <BarChart data={data.chartData} eixoX={data.eixoX} eixoY={data.eixoY} />
      </div>
    </div>
  );
};

export default SalesStats;
