import React, { useState } from 'react';
import BaseModal from "../base-modal/BaseModal";
import img from '../../assets/help-button.png';
import './HelpButton.css'


interface HelpButtonProps {
  altText?: string;
  ModalContent: React.ReactNode; // Accepts a React component to render inside the modal
}

const HelpButton: React.FC<HelpButtonProps> = ({ ModalContent, altText = "Help icon" }) => {
  const [isModalOpen, setIsModalOpen] = useState(false);

  const handleOpenModal = () => {
    setIsModalOpen(true);
  };

  const handleCloseModal = () => {
    setIsModalOpen(false);
  };

  return (
    <>
      <div className="help-button">
        <span className="help-label">Help</span>
        <button className="help-icon-button" onClick={handleOpenModal}>
          <img src={img} alt={altText} className="help-icon" />
        </button>
      </div>

      {isModalOpen && (
        <BaseModal open={isModalOpen} onClose={handleCloseModal}>
          {ModalContent}
        </BaseModal>
      )}
    </>
  );
};

export default HelpButton;
