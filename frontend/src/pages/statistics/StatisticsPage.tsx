import React from "react";
import PageTemplate from "../../components/page-template/PageTemplate";
import StatisticsContent from "./StatisticsContent";
import HelpStaticsContent from "../statistics/HelpStaticsContent";

const StatisticsPage: React.FC = () => {
  return(
    <PageTemplate
      title={"Statistics Page"}
      pageContent={<StatisticsContent/>}
      helpContent={<HelpStaticsContent/>}
    />
  )
}

export default StatisticsPage;