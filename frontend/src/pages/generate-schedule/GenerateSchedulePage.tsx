import React from "react";
import PageTemplate from "../../components/page-template/PageTemplate";
import GenerateScheduleContent from "./GenerateScheduleContent";
import HelpGenerateScheduleContent from "./HelpGenerateScheduleContent";


const GenerateSchedulePage: React.FC = () => {
  return (
    <PageTemplate
      title={"Generate Schedule"}
      pageContent={<GenerateScheduleContent/>}
      helpContent={<HelpGenerateScheduleContent/>}
    />
  );
}

export default GenerateSchedulePage;