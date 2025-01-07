import React, {useState} from "react";
import {FaBars} from "react-icons/fa";
import SidebarMenuItem from "./SidebarMenuItem";
import logo from "../../assets/logo.png"; // Replace with your logo path
import generateScheduleLogo from '../../assets/generate-schedule.png'
import predictItemsLogo from '../../assets/predict-items.png'
import statsLogo from '../../assets/stats.png'
import './SideBar.css'

const Sidebar: React.FC = () => {
  const [isCollapsed, setIsCollapsed] = useState(false);

  const menuItems = [
    {icon: generateScheduleLogo, label: "Generate Schedule", path: "/"},
    {icon: predictItemsLogo, label: "Predict Items", path: "/predict"},
    {icon: statsLogo, label: "Statistics", path: "/statistics"},
    {icon: statsLogo, label: "Scheduling", path: "/new"},
  ];

  const toggleSidebar = () => {
    setIsCollapsed(!isCollapsed);
  };

  return (
    <div className={`sidebar ${isCollapsed ? "collapsed" : ""}`}>
      {/* Logo Section */}
      <div className="logo">
        <img src={logo} alt="Logo" className="logo-img"/>
        {!isCollapsed && <span className="app-name">My App</span>}
      </div>

      {/* Toggle Button */}
      <button className="toggle-btn" onClick={toggleSidebar}>
        <FaBars/>
      </button>

      {/* Menu Items */}
      <ul className="menu">
        {menuItems.map((item, index) => (
              <SidebarMenuItem
                path={item.path}
                icon={item.icon}
                label={item.label}
                isCollapsed={isCollapsed}
              />
        ))}
      </ul>
    </div>
  );
};

export default Sidebar;
