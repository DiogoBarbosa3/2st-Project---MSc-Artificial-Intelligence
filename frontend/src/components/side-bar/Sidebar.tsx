import React, { useState } from "react";
import { FaHome, FaCalendarAlt, FaCog, FaBars } from "react-icons/fa";
import SidebarMenuItem from "./SidebarMenuItem";
import './SideBar.css'

const Sidebar: React.FC = () => {
  const [isCollapsed, setIsCollapsed] = useState(false);

  const menuItems = [
    { icon: <FaHome />, label: "Dashboard" },
    { icon: <FaCalendarAlt />, label: "Schedule" },
    { icon: <FaCog />, label: "Settings" },
  ];

  const toggleSidebar = () => {
    setIsCollapsed(!isCollapsed);
  };

  return (
    <div className={`sidebar ${isCollapsed ? "collapsed" : ""}`}>
      {/* Logo Section */}
      <div className="logo">
        <img
          src="https://via.placeholder.com/40"
          alt="Logo"
          className="logo-img"
        />
        {!isCollapsed && <span className="app-name">My App</span>}
      </div>

      {/* Toggle Button */}
      <button className="toggle-btn" onClick={toggleSidebar}>
        <FaBars />
      </button>

      {/* Menu Items */}
      <ul className="menu">
        {menuItems.map((item, index) => (
          <SidebarMenuItem
            key={index}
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
