import React from "react";
import "./TitleBar.css";

interface TitleBarProps {
  text: string;
}

const TitleBar: React.FC<TitleBarProps> = ({ text }) => {
  return (
    <div className="title-bar">
      <h1 className="title">{text}</h1>
    </div>
  );
};

export default TitleBar;
