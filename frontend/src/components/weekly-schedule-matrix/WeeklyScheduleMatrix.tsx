import './WeeklyScheduleMatrix.css'
import {SchedulesDTO} from "../../dtos/Schedule";
import React from "react";

interface WeeklyScheduleMatrixProps {
  schedule: SchedulesDTO;
  selectedStoreValue: string;
}

const WeeklyScheduleMatrix: React.FC<WeeklyScheduleMatrixProps> = ({
                                                                     schedule,
                                                                     selectedStoreValue,
                                                                   }) => {
  // Find the selected store's schedule
  const selectedStore = schedule.schedules.find(
    (store) => store.store_id === selectedStoreValue
  );

  if (!selectedStore) {
    return <div>No schedule available for the selected store.</div>;
  }

  // Extracting days and slots
  const days = selectedStore.days.map((day) => day.day);
  const slots = ["1", "2", "3", "4"];

  // Collect unique employees from the selected store's schedule
  const employees: string[] = [];
  selectedStore.days.forEach((day) => {
    day.slots.forEach((slot) => {
      slot.employees_id.forEach((employeeId) => {
        if (!employees.includes(employeeId)) {
          employees.push(employeeId);
        }
      });
    });
  });

  return (
    <table className="table">
      <thead>
      <tr>
        <th className="header employee-header" rowSpan={2}>
          Employee
        </th>
        {days.map((day) => (
          <th className="header header-cell" colSpan={slots.length} key={day}>
            {new Date(day).toLocaleDateString("en-US", { weekday: "long" })}{" "}
            {/* Display Day of the Week */}
          </th>
        ))}
      </tr>
      <tr>
        {days.map(() =>
          slots.map((slot) => (
            <th className="header slot-header" key={slot}>
              {slot}
            </th>
          ))
        )}
      </tr>
      </thead>
      <tbody>
      {employees.map((employeeId) => (
        <tr key={employeeId}>
          <td className="employee-column">{employeeId}</td>
          {days.map((day) =>
            slots.map((slot) => {
              const isAssigned = selectedStore.days
                .find((d) => d.day === day)
                ?.slots.find((s) => s.slot === slot)
                ?.employees_id.includes(employeeId);

              return (
                <td
                  className="slot-column"
                  key={`${day}-${slot}-${employeeId}`}
                >
                  {isAssigned ? <span className="x-mark">X</span> : ""}
                </td>
              );
            })
          )}
        </tr>
      ))}
      </tbody>
    </table>
  );
};



export default WeeklyScheduleMatrix;