import React from "react";
import NumberStat from "../numberStat/NumberStat";
import BarChart from "../barChart/BarChart"; // Reusable bar chart component
import "./AffluenceStats.css";

interface AffluenceStatsProps {
  data: {
    totalAffluence: number; // Total number of people
    totalAverageAffluence: number;
    chartTitle: string; // Title for the bar chart
    eixoX: string; // X-axis label for the chart
    eixoY: string; // Y-axis label for the chart
    averageByStore: { locationCode: string; column1: number; column2: number }[];
  };
}

const AffluenceStats: React.FC<AffluenceStatsProps> = ({ data }) => {
  return (
    <div className="sales-stats">
      {/* Stats Numbers */}
      <div className="stats-numbers">
        <NumberStat title="Total Affluence" number={data.totalAffluence} />
        <NumberStat title="Average Affluence" number={data.totalAverageAffluence} />
      </div>

      {/* Stats Chart */}
      <div className="stats-chart">
        <h3>{data.chartTitle}</h3>
        <BarChart data={data.averageByStore} eixoX={data.eixoX} eixoY={data.eixoY} />
      </div>
    </div>
  );
};

export default AffluenceStats;
