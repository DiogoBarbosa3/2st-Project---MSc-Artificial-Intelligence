import React from "react";
import {SelectChangeEvent} from "@mui/material";
import BaseComboBox, {ComboBoxOption} from "../base-combo-box/BaseComboBox";
import WeeklyScheduleMatrix from "../weekly-schedule-matrix/WeeklyScheduleMatrix";
import {SchedulesDTO} from "../../dtos/Schedule";

interface ScheduleTableProps {
  selectedStoreValue: string;
  storeOnChange: (event: SelectChangeEvent<string>) => void;
  schedule: SchedulesDTO;
}

const ScheduleTable: React.FC<ScheduleTableProps> = ({
                                                       selectedStoreValue,
                                                       storeOnChange,
                                                       schedule,
                                                     }) => {
  const stores: ComboBoxOption[] = schedule.schedules.map((store) => ({
    value: store.store_id,
    label: `Store ${store.store_id}`,
  }));

  console.log(schedule);

  return (
    <div>
      <div style={{ marginBottom: "16px" }}>
        <BaseComboBox
          label={"Store"}
          value={selectedStoreValue}
          options={stores}
          onChange={storeOnChange}
        />
      </div>
      <WeeklyScheduleMatrix schedule={schedule} />
    </div>
  );
};

export default ScheduleTable;