import React from "react";
import PageTemplate from "../../components/page-template/PageTemplate";
import StatisticsContent from "./StatisticsContent";
import HelpGenerateScheduleContent from "../generate-schedule/HelpGenerateScheduleContent";

const StatisticsPage: React.FC = () => {
  return(
    <PageTemplate
      title={"Statistics Page"}
      pageContent={<StatisticsContent/>}
      helpContent={<HelpGenerateScheduleContent/>}
    />
  )
}

export default StatisticsPage;