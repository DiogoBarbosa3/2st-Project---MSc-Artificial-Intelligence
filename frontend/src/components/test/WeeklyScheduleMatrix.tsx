import {Employee} from "./types/Employee";
import {Schedule} from "./types/Schedule";
import './WeeklyScheduleMatrix.css'

interface WeeklyScheduleMatrixProps {
  schedule: Schedule;
  employees: Employee[];
}

const WeeklyScheduleMatrix: React.FC<WeeklyScheduleMatrixProps> = ({ schedule, employees }) => {
  const days = Object.keys(schedule);
  const slots = ["1", "2", "3", "4"]; // Hardcoded slots

  return (
    <table className="table">
      <thead>
      <tr>
        <th className="header employee-header" rowSpan={2}>
          Employee
        </th>
        {days.map((day) => (
          <th className="header header-cell" colSpan={slots.length} key={day}>
            {day}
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
      {employees.map((employee) => (
        <tr key={employee.name}>
          <td className="employee-column">{employee.name}</td>
          {days.map((day) =>
            slots.map((slot) => (
              <td className="slot-column" key={`${day}-${slot}-${employee.name}`}>
                {schedule[day]?.[slot]?.some((e) => e.name === employee.name) ? (
                  <span className="x-mark">X</span>
                ) : (
                  ''
                )}
              </td>
            ))
          )}
        </tr>
      ))}
      </tbody>
    </table>
  );
};

export default WeeklyScheduleMatrix;