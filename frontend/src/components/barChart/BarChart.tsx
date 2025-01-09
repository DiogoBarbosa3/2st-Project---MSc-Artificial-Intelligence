import React from "react";
import {
  BarChart as RechartsBarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from "recharts";

interface ChartData {
  locationCode: string;
}

interface BarChartProps {
  eixoX: string,
  eixoY: string,
  data: ChartData[];
}

const BarChart: React.FC<BarChartProps> = ({ data, eixoX, eixoY }) => {
  return (
    <div style={{ width: "100%", height: 400 }}>
      <ResponsiveContainer>
        <RechartsBarChart
          data={data}
          layout="vertical" // Makes the bars horizontal
          margin={{ top: 20, right: 30, left: 50, bottom: 20 }}
        >
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis type="number" /> {/* Numeric axis for horizontal layout */}
          <YAxis
            type="category" // Category axis for horizontal layout
            dataKey="locationCode"
            tickFormatter={(tick) => `Store${tick}`}
          />
          <Tooltip />
          <Legend />
          <Bar dataKey="column1" fill="var(--orange)" name={eixoX} />
          <Bar dataKey="column2" fill="var(--dark-blue)" name={eixoY} />
        </RechartsBarChart>
      </ResponsiveContainer>
    </div>
  );
};

export default BarChart;
