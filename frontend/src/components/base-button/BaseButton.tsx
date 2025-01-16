import React from "react";
import './BaseButton.css'

interface BaseButtonProps {
  text: string;
  onClick: () => void;
  style?: React.CSSProperties;
  disabled?: boolean
}

const BaseButton: React.FC<BaseButtonProps> = ({ text, onClick, style, disabled = false }) => {
  return (
    <button onClick={onClick} className={"base-button"} style={style} disabled={disabled}>
      {text}
    </button>
  );
};

export default BaseButton;
