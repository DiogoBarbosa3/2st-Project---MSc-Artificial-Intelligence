import React from "react";
import NumberStat from "../numberStat/NumberStat";
import BarChart from "../barChart/BarChart"; // Reusable bar chart component
import "./AffluenceStats.css";


interface AffluenceStatsProps {
    data: {
        totalAffluence: string;
        averageAffluence: string;
        chartTitle: string,
        eixoX: string,
        eixoY: string,
        chartData: { storeId: number; column1: number; column2: number }[];

    };
}

const AffluenceStats: React.FC<AffluenceStatsProps> = ({ data }) => {
    return (
        <div className="sales-stats">
            {/* Stats Numbers */}
            <div className="stats-numbers">
                <NumberStat title="Total Affluency" number={data.totalAffluence} />
            </div>
            <div className="stats-chart">
                <h3>{data.chartTitle}</h3>
                <BarChart data={data.chartData} eixoX={data.eixoX} eixoY={data.eixoY} />
            </div>
        </div>
    );
}

export default AffluenceStats;
