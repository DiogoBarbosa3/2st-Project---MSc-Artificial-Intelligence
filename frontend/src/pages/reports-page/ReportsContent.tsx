import React, {useState} from 'react';
import BaseNumericTextField from "../../components/base-numeric-text-field/BaseNumericTextField";
import './ReportsContent.css'
import BaseButton from "../../components/base-button/BaseButton";
import {fetchScheduleReport} from "../../services/SchedulingService";
import {Alert, CircularProgress, SelectChangeEvent, Snackbar} from "@mui/material";
import BaseComboBox from "../../components/base-combo-box/BaseComboBox";

const ReportsContent: React.FC = () => {
  const [selectedYear, setSelectedYear] = useState<string>("");
  const [selectedWeek, setSelectedWeek] = useState<string>("");
  const [selectedType, setSelectedType] = useState<string>("");
  const [reportBlob, setReportBlob] = useState<Blob | null>(null);
  const [isLoading, setIsLoading] = useState<boolean>(false);
  const [notification, setNotification] = useState<{
    open: boolean;
    message: string;
    severity: "error" | "success";
  }>({
    open: false,
    message: "",
    severity: "error",
  });

  const handleYearChange = (date: string) => {
    setSelectedYear(date);
  };

  const handleWeekChange = (date: string) => {
    setSelectedWeek(date);
  };

  const handleComboBoxReportTypeChange = (event: SelectChangeEvent<string>) => {
    setSelectedType(event.target.value);
  };

  const comboBoxTypesOptions = [
    { value: "simple", label: "Simple" },
    { value: "employees", label: "Complex" },
  ];

  const handleReportsButton = async () => {
    if (!selectedYear || !selectedWeek || !selectedType) {
      setNotification({
        open: true,
        message: "Please provide all values",
        severity: "error",
      });
      return;
    }

    setIsLoading(true); // Show loading indicator

    try {
      const blob = await fetchScheduleReport(
        parseInt(selectedYear, 10),
        parseInt(selectedWeek, 10),
        selectedType
      );
      setReportBlob(blob);
      setNotification({
        open: true,
        message: "Report fetched successfully",
        severity: "success",
      });
    } catch (error) {
      console.error("Failed to fetch report:", error);
      setNotification({
        open: true,
        message: "An error occurred while fetching the report.",
        severity: "error",
      });
    } finally {
      setIsLoading(false); // Hide loading indicator
    }
  };

  const handleTransferFile = () => {
    if (reportBlob) {
      const link = document.createElement("a");
      const url = URL.createObjectURL(reportBlob);
      link.href = url;
      link.download = `schedule_week_${selectedYear}_${selectedWeek}_${selectedType}.txt`;
      link.click();
      URL.revokeObjectURL(url);
    }
  };

  return (
    <>
      <div className="form-row">
        <div className="form-column">
          <BaseNumericTextField
            label="Week"
            value={selectedWeek}
            onChange={handleWeekChange}
            sx={{ width: "100%" }}
          />
        </div>

        <div className="form-column">
          <BaseNumericTextField
            label="Year"
            value={selectedYear}
            onChange={handleYearChange}
            sx={{ width: "100%" }}
          />
        </div>

        <div className="form-column">
          <BaseComboBox
            label={"Report Type"}
            value={selectedType}
            options={comboBoxTypesOptions}
            onChange={handleComboBoxReportTypeChange}
          />
        </div>
      </div>

      <div className="button-row">
        <BaseButton
          text={"Obtain Report"}
          onClick={handleReportsButton}
          style={{ width: '100%' }}
        />

        {isLoading && <CircularProgress size={24} style={{ marginLeft: 16 }} />}

        {reportBlob && (
          <BaseButton
            text={"Transfer File"}
            onClick={handleTransferFile}
            style={{ width: '100%' }}
          />
        )}
      </div>

      <Snackbar
        open={notification.open}
        autoHideDuration={3000}
        onClose={() => setNotification({ ...notification, open: false })}
      >
        <Alert
          onClose={() => setNotification({ ...notification, open: false })}
          severity={notification.severity}
          sx={{ width: "100%" }}
        >
          {notification.message}
        </Alert>
      </Snackbar>
    </>
  );
};

export default ReportsContent;
