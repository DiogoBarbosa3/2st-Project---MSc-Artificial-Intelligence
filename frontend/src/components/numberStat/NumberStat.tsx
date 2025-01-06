import React from "react";
import "./NumberStat.css";

interface NumberStatProps {
  title: string;
  number: string;
}

const NumberStat: React.FC<NumberStatProps> = ({ title, number }) => {
  return (
    <div className="number-stat">
      <h2>{number}</h2>
      <p>{title}</p>
    </div>
  );
};

export default NumberStat;
