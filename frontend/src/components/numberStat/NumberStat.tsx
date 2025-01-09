import React from "react";
import "./NumberStat.css";

interface NumberStatProps {
  title: string;
  number: number | string; // Allow `number` to be either a number or a formatted string
}

const NumberStat: React.FC<NumberStatProps> = ({ title, number }) => {
  return (
    <div className="number-stat">
      <h2 className="number-stat-value">{number}</h2>
      <p className="number-stat-title">{title}</p>
    </div>
  );
};

export default NumberStat;
