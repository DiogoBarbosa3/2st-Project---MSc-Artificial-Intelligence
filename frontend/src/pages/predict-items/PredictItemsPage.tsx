import React from "react";
import PageTemplate from "../../components/page-template/PageTemplate";
import PredictItemsContent from "./PredictItemsContent";
import HelpPredictItemsContentContent from "./HelpPredictItemsContentContent";

const PredictItemsPage: React.FC = () => {
  return (
    <PageTemplate
      title={"Predict Number of Transacted Items"}
      pageContent={<PredictItemsContent/>}
      helpContent={<HelpPredictItemsContentContent/>}
    />
  )
}

export default PredictItemsPage;