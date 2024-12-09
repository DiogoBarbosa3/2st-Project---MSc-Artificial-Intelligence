import React from "react";
import MainContent from "./components/MainContent";
import Layout from "./components/layout/Layout";

const App: React.FC = () => {
  return (
    <Layout>
      <MainContent />
    </Layout>
  );
};

export default App;
