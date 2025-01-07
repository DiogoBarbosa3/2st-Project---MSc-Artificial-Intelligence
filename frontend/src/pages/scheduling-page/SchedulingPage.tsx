import React from "react";
import PageTemplate from "../../components/page-template/PageTemplate";
import PredictItemsContent from "../predict-items/PredictItemsContent";
import HelpGenerateScheduleContent from "../generate-schedule/HelpGenerateScheduleContent";
import ScheduleContent from "./ScheduleContent";

const SchedulingPage: React.FC = () => {
  return (
    <PageTemplate
      title={"Predict Number of Transacted Items"}
      pageContent={<ScheduleContent/>}
      helpContent={<ScheduleContent/>}
    />
  )
}

export default SchedulingPage;