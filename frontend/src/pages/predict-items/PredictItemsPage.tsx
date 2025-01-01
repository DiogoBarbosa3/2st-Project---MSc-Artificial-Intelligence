import React from "react";
import PageTemplate from "../../components/page-template/PageTemplate";
import PredictItemsContent from "./PredictItemsContent";
import HelpGenerateScheduleContent from "../generate-schedule/HelpGenerateScheduleContent";

const PredictItemsPage: React.FC = () => {
  return (
    <PageTemplate
      title={"Predict Number of Transacted Items"}
      pageContent={<PredictItemsContent/>}
      helpContent={<HelpGenerateScheduleContent/>}
    />
  )
}

export default PredictItemsPage;