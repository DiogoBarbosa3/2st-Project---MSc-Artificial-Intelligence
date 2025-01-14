import React from "react";
import './BaseButton.css'

interface BaseButtonProps {
  text: string;
  onClick: () => void;
  style?: React.CSSProperties; // Optional style prop
}

const BaseButton: React.FC<BaseButtonProps> = ({ text, onClick, style }) => {
  return (
    <button onClick={onClick} className={"base-button"} style={style}>
      {text}
    </button>
  );
};

export default BaseButton;
