import React from "react";
import TitleBar from "../title-bar/TitleBar";
import './PageTemplate.css'
import HelpButton from "../help-button/HelpButton";

interface PageTemplateProps {
  title: string;
  pageContent: React.ReactNode; // Allows adding any React components as content
  helpContent: React.ReactNode;
}

const PageTemplate: React.FC<PageTemplateProps> = ({ title, pageContent, helpContent }) => {

  return (
    <div className="page-template">
      <TitleBar text={title} />
      <div className="page-content">{pageContent}</div>
      <HelpButton ModalContent={helpContent}/>
    </div>
  );
};

export default PageTemplate;
