import React, {useState} from "react";
import {FaBars} from "react-icons/fa";
import SidebarMenuItem from "./SidebarMenuItem";
import generateScheduleLogo from '../../assets/calendar.png'
import predictItemsLogo from '../../assets/generate-schedule.png'
import statsLogo from '../../assets/stats.png'
import reportsLogo from '../../assets/reports.png'
import './SideBar.css'

const Sidebar: React.FC = () => {
  const [isCollapsed, setIsCollapsed] = useState(false);

  const menuItems = [
    {icon: generateScheduleLogo, label: "Generate Schedule", path: "/"},
    {icon: reportsLogo, label: "Scheduling Reports", path: "/reports"},
    {icon: predictItemsLogo, label: "Predict Items", path: "/predict"},
    {icon: statsLogo, label: "Statistics", path: "/statistics"}
  ];

  const toggleSidebar = () => {
    setIsCollapsed(!isCollapsed);
  };

  return (
    <div className={`sidebar ${isCollapsed ? "collapsed" : ""}`}>
      {/* Logo Section */}
      <div className="logo">
        <button className="toggle-btn" onClick={toggleSidebar}>
          <FaBars/>
        </button>
        {!isCollapsed && <span className="app-name">OptiShift</span>}
      </div>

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
