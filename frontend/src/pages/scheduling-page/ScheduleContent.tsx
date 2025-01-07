import React, { useState, useEffect } from 'react';
import {Store} from "../../components/test/types/Store";
import {fetchScheduleData} from "../../services/SchedulingService";
import WeeklyScheduleMatrix from "../../components/test/WeeklyScheduleMatrix";
import {Employee} from "../../components/test/types/Employee";

const SchedulePage: React.FC = () => {
  const [stores, setStores] = useState<Store[]>([]);
  const [selectedStore, setSelectedStore] = useState<Store | null>(null);
  const [employees, setEmployees] = useState<Employee[]>([]);

  useEffect(() => {
    fetchScheduleData().then((data) => setStores(data.stores));
  }, []);

  const handleStoreSelect = (storeId: number) => {
    const store = stores.find((s) => s.storeId === storeId) || null;
    setSelectedStore(store);

    if (store) {
      const uniqueEmployees: Employee[] = [];
      Object.values(store.schedule).forEach((day) => {
        Object.values(day).forEach((slot) => {
          slot.forEach((employee) => {
            if (!uniqueEmployees.some((e) => e.name === employee.name)) {
              uniqueEmployees.push(employee);
            }
          });
        });
      });
      setEmployees(uniqueEmployees);
    }
  };

  return (
    <div>
      <select onChange={(e) => handleStoreSelect(Number(e.target.value))}>
        <option value="">Select a store</option>
        {stores.map((store) => (
          <option key={store.storeId} value={store.storeId}>{store.storeName}</option>
        ))}
      </select>
      {selectedStore && (
        <WeeklyScheduleMatrix schedule={selectedStore.schedule} employees={employees} />
      )}
    </div>
  );
};

export default SchedulePage;
