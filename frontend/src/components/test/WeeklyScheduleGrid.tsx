import React from 'react';
import {Schedule} from "./types/Schedule";
import './WeeklyScheduleGrid.css'
interface WeeklyScheduleGridProps {
  schedule: Schedule;
  onSlotClick: (day: string, slot: string) => void;
}

const WeeklyScheduleGrid: React.FC<WeeklyScheduleGridProps> = ({ schedule, onSlotClick }) => {
  const days = Object.keys(schedule);
  const slots = ["Morning", "Afternoon", "Evening", "Night"];

  return (
    <div className="weekly-schedule-grid">
      {days.map((day) => (
        <div key={day} className="day-column">
          <h3 className="day-header">{day}</h3>
          {slots.map((slot) => (
            <div
              key={slot}
              className="slot-cell"
              onClick={() => onSlotClick(day, slot)}
            >
              <p className="slot-label">{slot}</p>
              <p className="employee-count">
                {schedule[day][slot]?.length || 0} Employees
              </p>
            </div>
          ))}
        </div>
      ))}
    </div>
  );
};

export default WeeklyScheduleGrid;