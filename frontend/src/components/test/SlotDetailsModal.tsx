import React from 'react';
import {Employee} from "./types/Employee";
import BaseModal from "../base-modal/BaseModal";
import './SlotDetailsModal.css'

interface SlotDetailsModalProps {
  isOpen: boolean;
  onClose: () => void;
  employees: Employee[];
}

const SlotDetailsModal: React.FC<SlotDetailsModalProps> = ({ isOpen, onClose, employees }) => {
  return (
    <BaseModal open={isOpen} onClose={onClose} width={500} height="auto">
      <h2>Assigned Employees</h2>
      <ul>
        {employees.map((employee, index) => (
          <li key={index}>{employee.name}</li>
        ))}
      </ul>
    </BaseModal>
  );
};

export default SlotDetailsModal;