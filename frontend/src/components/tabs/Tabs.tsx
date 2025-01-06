import React, { useState } from "react";
import "./Tabs.css"; // Uncomment if you have corresponding CSS styles

interface TabsProps {
  tabs: { label: string; Content: React.ReactNode }[]; // Array of tab labels and corresponding content
}

const Tabs: React.FC<TabsProps> = ({ tabs }) => {
  // Handle case where `tabs` might be empty by defaulting to an empty string
  const [activeTab, setActiveTab] = useState(tabs[0]?.label || "");

  const handleTabChange = (label: string) => {
    setActiveTab(label);
  };

  return (
    <div className="tabs-container">
      {/* Tabs Header */}
      <div className="tabs-header">
        {tabs.map((tab) => (
          <button
            key={tab.label}
            className={`tab-button ${activeTab === tab.label ? "active" : ""}`}
            onClick={() => handleTabChange(tab.label)}
          >
            {tab.label}
          </button>
        ))}
      </div>

      {/* Tabs Content */}
      <div className="tabs-content">
        {tabs.find((tab) => tab.label === activeTab)?.Content || (
          <div className="no-content">No content available</div>
        )}
      </div>
    </div>
  );
};

export default Tabs;
