import React from 'react';

const HelpPredictItemsContentContent: React.FC = () => {
  return (
    <div>
      <h2>Help Information</h2>
      <strong>This tool helps with store resource management by forecasting the number of items needed for a specific day and slot.</strong> 
      <p>To get the forecast for the required quantity of items, just choose the store, date (between July 1st and December 31st, 2024), and the desired slot. Once you click "Generate," the system will automatically calculate the forecast and show the result as soon as it's ready.</p>
      <p>This tool makes it easier to manage store resources by providing quick and accurate forecasts for each period.</p>
    </div>
  );
};

export default HelpPredictItemsContentContent;
