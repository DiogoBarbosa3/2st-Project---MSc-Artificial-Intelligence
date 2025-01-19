import React from "react";
import PageTemplate from "../../components/page-template/PageTemplate";
import ReportsContent from "./ReportsContent";
import HelpReportsContent from "./HelpReportsContent";

const ReportsPage: React.FC = () => {
  return(
    <PageTemplate
      title={"Reports Page"}
      pageContent={<ReportsContent/>}
      helpContent={<HelpReportsContent/>}
    />
  )
}

export default ReportsPage;