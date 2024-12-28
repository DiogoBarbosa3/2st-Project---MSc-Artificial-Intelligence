import React from "react";
import './BaseButton.css'

interface BaseButtonProps {
  text: string;
  onClick: () => void;
}

const BaseButton: React.FC<BaseButtonProps> = ({text, onClick}) => {
  return(
    <button onClick={onClick} className={"base-button"}>
      {text}
    </button>
  )
}

export default BaseButton;