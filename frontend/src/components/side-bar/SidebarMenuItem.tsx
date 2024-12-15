import React from "react";
import {NavLink} from "react-router-dom";
import './SideBarMenuItem.css'

interface SidebarMenuItemProps {
  path: string;
  icon: string;
  label: string;
  isCollapsed: boolean;
}

const SidebarMenuItem: React.FC<SidebarMenuItemProps> = ({
                                                           path,
                                                           icon,
                                                           label,
                                                           isCollapsed,
                                                         }) => {
  return (
    <NavLink
      to={path}
      className={({ isActive }) => (isActive ? "menu-item-text active-link" : "menu-item-text")}
    >
      <li className={'menu-item-text'}>
        <img src={icon} alt="icon" className="icon" />
        {!isCollapsed && <span className="label">{label}</span>}
      </li>
    </NavLink>
  );
};


export default SidebarMenuItem;
