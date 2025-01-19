import React from "react";
import GenerateSchedulePage from "./pages/generate-schedule/GenerateSchedulePage";
import {BrowserRouter as Router, Routes, Route} from "react-router-dom";
import Sidebar from "./components/side-bar/Sidebar";
import PredictItemsPage from "./pages/predict-items/PredictItemsPage";
import StatisticsPage from "./pages/statistics/StatisticsPage";
import {initializeConfig} from "./services/ConfigService";
import ReportsPage from "./pages/reports-page/ReportsPage";
import './App.css'

initializeConfig(
  {
    MLApi: process.env.REACT_APP_ML_API as string,
    SchedulingApi: process.env.REACT_APP_SCHEDULING_API as string,
  }
);

const App: React.FC = () => {
  return (
    <Router>
      <div className="layout">
        <Sidebar/>
        <Routes>
          <Route
            path="/"
            element={<GenerateSchedulePage/>}
          />
          <Route
            path="/reports"
            element={<ReportsPage/>}
          />
          <Route
            path="/predict"
            element={<PredictItemsPage/>}
          />
          <Route
            path="/statistics"
            element={<StatisticsPage/>}
          />
        </Routes>
      </div>
    </Router>
  );
};

export default App;
