import React, { useState, useRef } from "react";
import './GenerateScheduleContent.css'
import BaseButton from "../../components/base-button/BaseButton";
import { SelectChangeEvent, Typography, Box, CircularProgress } from "@mui/material"; // Added missing imports
import BaseModal from "../../components/base-modal/BaseModal";
import checkRound from "../../assets/check-round.png"; // Replace with your logo path
import check from "../../assets/check.png";
import {sendFile} from "../../services/SchedulingService"; // Replace with your logo path
import { Snackbar, Alert } from "@mui/material";
import BaseNumericTextField from "../../components/base-numeric-text-field/BaseNumericTextField";


const GenerateScheduleContent: React.FC = () => {
  const [writtenText, setWrittenText] = useState<string>('');
  const [selectedWeek, setSelectedWeek] = useState<string>("");
  const [selectedYear, setSelectedYear] = useState<string>("");
  const [loading, setLoading] = useState<boolean>(false); // State to handle loading
  const [transferFile, setTransferFile] = useState<boolean>(false);
  //Modal
  const [isModalOpen, setModalOpen] = useState(false);
  const handleClose = () => setModalOpen(false);
  const [selectedOption, setSelectedOption] = useState<string>('');
  const [selectedFile, setSelectedFile] = useState<File | null>(null); // Track the selected file
  const fileInputRef = useRef<HTMLInputElement>(null);
  const [downloadFile, setDownloadFile] = useState<{ blob: Blob; filename: string } | null>(null);
  const [notification, setNotification] = useState<{ open: boolean; message: string; severity: "error" | "success" }>({
    open: false,
    message: "",
    severity: "error",
  });

  const handleTextChange = (event: SelectChangeEvent<string>) => {
    setWrittenText(event.target.value);
  };

  const handleYearChange = (date: string) => {
    setSelectedYear(date);
  };

  const handleWeekChange = (date: string) => {
    setSelectedWeek(date);
  };

  const handleComboBoxChange = (event: SelectChangeEvent<string>) => {
    setSelectedOption(event.target.value);
    console.log(event.target.value);
  };
  const comboBoxOptions = [
    { value: 'option1', label: 'Option 1' },
    { value: 'option2', label: 'Option 2' },
    { value: 'option3', label: 'Option 3' },
  ];

  const handleDragOver = (event: React.DragEvent<HTMLDivElement>) => {
    event.preventDefault();
    event.currentTarget.style.borderColor = "#ff7f50";
  };

  const handleDragLeave = (event: React.DragEvent<HTMLDivElement>) => {
    event.currentTarget.style.borderColor = "#ccc";
  };

  const handleDrop = (event: React.DragEvent<HTMLDivElement>) => {
    event.preventDefault();
    event.currentTarget.style.borderColor = "#ccc";
    const files = event.dataTransfer.files;
    handleFiles(files)
  };

  const handleFileSelect = () => {
    if (fileInputRef.current) {
      fileInputRef.current.click();
    }
  };

  const handleFileChange = (event: React.ChangeEvent<HTMLInputElement>) => {
    const files = event.target.files;
    if (files) {
      handleFiles(files);
    }
  };

  const handleFiles = (files: FileList) => {
    if (files.length) {
      const file = files[0];
      if (file.name.toLowerCase().endsWith(".csv")) {
        setSelectedFile(file);
        setNotification({
          open: true,
          message: "File successfully uploaded.",
          severity: "success",
        });
        setModalOpen(true);
      } else {
        setNotification({
          open: true,
          message: "Only .csv files are allowed.",
          severity: "error",
        });
        setSelectedFile(null);
      }
    }
  };


  const handleTransferFiles = () => {
    if (downloadFile && downloadFile.blob) {
      // Construct a better filename using selectedYear and selectedWeek
      const year = selectedYear ? selectedYear.toString() : "unknown";
      const week = selectedWeek ? selectedWeek.toString() : "unknown";
      const filename = `${year}-week-${week}-schedule.csv`;

      const url = window.URL.createObjectURL(downloadFile.blob);
      const link = document.createElement("a");
      link.href = url;
      link.download = filename; // Use the dynamic filename here
      console.log("Downloading file:", { blob: downloadFile.blob, filename });
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
      window.URL.revokeObjectURL(url); // Clean up the URL

      // Reset states
      setTransferFile(false);
      setSelectedYear("");
      setSelectedWeek("");
    } else {
      setNotification({
        open: true,
        message: "No file available to download.",
        severity: "error",
      });
    }
  };


  const handleGenerateSchedule = async () => {
    if (!selectedFile) {
      setNotification({
        open: true,
        message: "No valid file selected",
        severity: "error",
      });
      return;
    }

    if (selectedYear == null || selectedWeek == null) {
      setNotification({
        open: true,
        message: "Please provide all values",
        severity: "error",
      });
      return;
    }

    setLoading(true);

    try {
      const { blob, filename } = await sendFile(selectedYear, selectedWeek, selectedFile);
      setDownloadFile({ blob, filename });
      setTransferFile(true)

      setNotification({
        open: true,
        message: "Schedule generated successfully.",
        severity: "success",
      });
    } catch (error) {
      console.error("Error:", error);
      setNotification({
        open: true,
        message: "Error generating schedule.",
        severity: "error",
      });
    } finally {
      setLoading(false);
      setModalOpen(false);
    }
  };


  return (
    <div className="parentDiv">
      <div className="container">
        {!transferFile ? (
          <div
            className="drop-zone"
            id="dropZone"
            onDragOver={handleDragOver}
            onDragLeave={handleDragLeave}
            onDrop={handleDrop}
          >
            <div className="upload-icon">
              <svg xmlns="http://www.w3.org/2000/svg" height="48" width="48">
                <path d="M24 34.5q.65 0 1.075-.425Q25.5 33.65 25.5 33v-7.8l3.8 3.8q.4.4.975.4.575 0 .975-.4.4-.4.4-.975t-.4-.975l-6.9-6.9q-.2-.2-.425-.287-.225-.088-.525-.088t-.525.088q-.225.087-.425.287l-6.9 6.9q-.4.4-.387.975.012.575.412.975.4.4.975.4.575 0 .975-.4l3.8-3.8V33q0 .65.425 1.075.425.425 1.075.425ZM9 41q-1.25 0-2.125-.875T6 38V14q0-1.25.875-2.125T9 11h6.75l2.1-2.75q.4-.55 1-.875.6-.325 1.3-.325h8.7q.7 0 1.3.325.6.325 1 .875L32.25 11H39q1.25 0 2.125.875T42 14v24q0 1.25-.875 2.125T39 41Z" />
              </svg>
            </div>
            <p>Drag and Drop your employee scheduling data</p>
            <span>Or</span>
            <BaseButton text={"Select File"} onClick={handleFileSelect}/>
            <input
              type="file"
              id="fileInput"
              ref={fileInputRef}
              accept=".csv"
              hidden
              onChange={handleFileChange}
            />
          </div>
        ) : (
          <>
            <div className="schedule-concluded">
              <img src={check} alt="Logo" className="generate-schedule-img" />
              <Typography variant="h3" gutterBottom sx={{ color: '#2D3142' }}>
                Schedule concluded
              </Typography>
              <BaseButton
                text={"Transfer File"}
                onClick={handleTransferFiles}
              />
            </div>
            {/* <CircularProgress size={24} />
              <Typography variant="body2" mt={2}>
                This operation may take up a few minutes
              </Typography> */}
          </>
        )}
      </div>

      {/* Snackbar for notifications */}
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

      {/* Modal for file import */}
      <BaseModal open={isModalOpen} onClose={handleClose} width="700px">

        {/* Success Message */}
        <Box display="flex" flexDirection="column" alignItems="center" mt={4}>
          <img src={checkRound} alt="Logo" className="logo-img" />
          <Typography variant="h6" gutterBottom sx={{ color: '#2D3142' }}>
            File Successfully Imported
          </Typography>
        </Box>

        {/* Date Pickers */}
        <Box display="flex" justifyContent="space-between" gap={1} mt={2} mb={2}>
          <BaseNumericTextField
            label="Week"
            value={selectedWeek}
            onChange={handleWeekChange}
            sx={{ width: "40%", marginLeft: '30px' }}
          />
          <BaseNumericTextField
            label="Year"
            value={selectedYear}
            onChange={handleYearChange}
            sx={{ width: "40%", marginRight: '30px'}}
          />
        </Box>

        {/* Generate Schedule Button */}
        <Box display="flex" justifyContent="center" flexDirection="column"
          alignItems="center" mb={4}>
          {!loading ? (
            <BaseButton
              text={"Generate Schedule"}
              onClick={handleGenerateSchedule}
            />
          ) : (
            <>
              <CircularProgress size={24} />
              <Typography variant="body2" mt={2}>
                This operation may take up a few minutes
              </Typography>
            </>
          )}
        </Box>
      </BaseModal>
    </div>
  );
};

export default GenerateScheduleContent;
