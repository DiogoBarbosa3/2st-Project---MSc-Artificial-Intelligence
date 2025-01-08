import './WeeklyScheduleMatrix.css'
import {SchedulesDTO} from "../../dtos/Schedule";
import React from "react";

interface WeeklyScheduleMatrixProps {
  schedule: SchedulesDTO;
}

interface WeeklyScheduleMatrixProps {
  schedule: SchedulesDTO;
}

const WeeklyScheduleMatrix: React.FC<WeeklyScheduleMatrixProps> = ({ schedule }) => {
  // Extracting days and slots
  const days = schedule.schedules[0].days.map((day) => day.day); // Assuming single store for simplicity
  const slots = ["1", "2", "3", "4", "5"]; // Include slot "5" as well

  // Collect unique employees from the schedule (just employee IDs now)
  const employees: string[] = [];
  schedule.schedules[0].days.forEach((day) => {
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
            {new Date(day).toLocaleDateString("en-US", { weekday: "long" })} {/* Display Day of the Week */}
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
              const isAssigned = schedule.schedules[0].days
                .find((d) => d.day === day)
                ?.slots.find((s) => s.slot === slot)
                ?.employees_id.includes(employeeId);

              return (
                <td className="slot-column" key={`${day}-${slot}-${employeeId}`}>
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