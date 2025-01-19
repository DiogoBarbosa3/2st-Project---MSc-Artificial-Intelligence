import React from "react";
import {SelectChangeEvent, Typography} from "@mui/material";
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
                                                         schedule
                                                     }) => {
    // Ensure a default store is selected if none is provided
    const defaultStoreValue = schedule.schedules[0]?.store_id || ""; // Fallback to an empty string if no schedules exist
    const currentSelectedStore = selectedStoreValue || defaultStoreValue;

    const stores: ComboBoxOption[] = schedule.schedules.map((store) => ({
        value: store.store_id,
        label: `Store ${store.store_id}`,
    }));

    schedule.solution_fitness = Math.round(schedule.solution_fitness * 100) / 100;

    return (
        <div>
            <div
                style={{
                    display: "flex",
                    flexDirection: "column",
                    alignItems: "flex-start",
                    width: "100%",
                    marginBottom: "16px"
                }}>
                <Typography variant="h6" gutterBottom sx={{color: "#2D3142"}}>
                    Score: {schedule.solution_fitness}/100
                </Typography>
            </div>
            <div style={{marginBottom: "16px"}}>
                <BaseComboBox
                    label={"Store"}
                    value={currentSelectedStore}
                    options={stores}
                    onChange={storeOnChange}
                />
            </div>
            <WeeklyScheduleMatrix
                schedule={schedule}
                selectedStoreValue={currentSelectedStore}
            />
        </div>
    );
};

export default ScheduleTable;