import React from "react";
import './SideBarMenuItem.css'

interface SidebarMenuItemProps {
  icon: React.ReactNode;
  label: string;
  isCollapsed: boolean;
}

const SidebarMenuItem: React.FC<SidebarMenuItemProps> = ({
                                                           icon,
                                                           label,
                                                           isCollapsed,
                                                         }) => {
  return (
    <li className="menu-item">
      <span className="icon">{icon}</span>
      {!isCollapsed && <span className="label">{label}</span>}
    </li>
  );
};

export default SidebarMenuItem;
