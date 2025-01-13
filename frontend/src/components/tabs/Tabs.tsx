import React, { useState } from "react";
import "./Tabs.css";

interface TabsProps {
  tabs: { label: string; Content: React.ReactNode }[];
}

const Tabs: React.FC<TabsProps> = ({ tabs }) => {
  const [activeTab, setActiveTab] = useState(tabs[0]?.label || "");

  const handleTabChange = (label: string) => {
    setActiveTab(label);
  };

  return (
    <div className="tabs-container" role="tablist">
      {/* Tabs Header */}
      <div className="tabs-header">
        {tabs.map((tab) => (
          <button
            key={tab.label}
            className={`tab-button ${activeTab === tab.label ? "active" : ""}`}
            onClick={() => handleTabChange(tab.label)}
            role="tab"
            aria-selected={activeTab === tab.label}
            aria-controls={`tab-content-${tab.label}`}
          >
            {tab.label}
          </button>
        ))}
      </div>

      {/* Tabs Content */}
      <div className="tabs-content">
        {tabs.find((tab) => tab.label === activeTab)?.Content ? (
          <div
            id={`tab-content-${activeTab}`}
            role="tabpanel"
            aria-labelledby={`tab-${activeTab}`}
          >
            {tabs.find((tab) => tab.label === activeTab)?.Content}
          </div>
        ) : (
          <div className="no-content" role="tabpanel">
            No content available
          </div>
        )}
      </div>
    </div>
  );
};

export default Tabs;
