import React, { useState, useRef } from "react";
import './GenerateScheduleContent.css'
import BaseButton from "../../components/base-button/BaseButton";
import BaseTextField from "../../components/base-text-field/BaseTextField";
import BaseDatePicker from "../../components/base-date-picker/BaseDatePicker";
import BaseComboBox from "../../components/BaseComboBox";
import { SelectChangeEvent, Typography, Button, Box, IconButton, CircularProgress } from "@mui/material"; // Added missing imports
import CloseIcon from "@mui/icons-material/Close"; // Import CloseIcon
import BaseModal from "../../components/base-modal/BaseModal";
import checkRound from "../../assets/check-round.png"; // Replace with your logo path
import check from "../../assets/check.png"; // Replace with your logo path


const GenerateScheduleContent: React.FC = () => {
  const [writtenText, setWrittenText] = useState<string>('');
  const [selectedWeek, setSelectedWeek] = useState<Date | null>(null);
  const [selectedYear, setSelectedYear] = useState<Date | null>(null);
  const [loading, setLoading] = useState<boolean>(false); // State to handle loading
  const [transferFile, setTransferFile] = useState<boolean>(false);
  //Modal
  const [isModalOpen, setModalOpen] = useState(false);
  const handleOpen = () => setModalOpen(true);
  const handleClose = () => setModalOpen(false);

  const [selectedOption, setSelectedOption] = useState<string>('');


  const handleTextChange = (event: SelectChangeEvent<string>) => {
    setWrittenText(event.target.value);
  };

  const handleYearChange = (date: Date | null) => {
    setSelectedYear(date);
  };

  const handleWeekChange = (date: Date | null) => {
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
  // Drag and Drop functionality
  const fileInputRef = useRef<HTMLInputElement>(null);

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
    handleFiles(files);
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
      setModalOpen(true);
    }
  };

  const handleTransferFiles = () => {
    setTransferFile(false);
  };

  const handleGenerateSchedule = async () => {
    setLoading(true); // Set loading to true when the request starts
    // setSubmitted(true);  // Mark form as submitted

    try {

      await new Promise((resolve) => setTimeout(resolve, 1000));
      // Simulating an HTTP request
      const response = await fetch("https://.........", {
        method: "GET", // Replace with your desired request method
      });

      if (!response.ok) {
        throw new Error('Network error');
      }

      const data = await response.json();

    } catch (error) {
      console.error("Error fetching data:", error);
    } finally {
      setLoading(false); // Set loading to false once the request completes
      setModalOpen(false);
      setTransferFile(true);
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
            <button id="fileSelectButton" onClick={handleFileSelect}>Select File</button>
            <input
              type="file"
              id="fileInput"
              ref={fileInputRef}
              hidden
              onChange={handleFileChange}
            />
          </div>
        ) : (
          <>
            <div className="schedule-concluded">
              <img src={check} alt="Logo" className="logo-img" />
              <h2>Schedule concluded</h2>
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

      {/* Modal for file import */}
      <BaseModal open={isModalOpen} onClose={handleClose} width="700px">

        {/* Success Message */}
        <Box display="flex" flexDirection="column" alignItems="center" mt={4}>
          <img src={checkRound} alt="Logo" className="logo-img" />
          <Typography variant="h6" gutterBottom>
            File Successfuly Imported
          </Typography>
        </Box>

        {/* Date Pickers */}
        <Box display="flex" justifyContent="space-between" mt={4} mb={4}>
          <BaseDatePicker
            label="Week"
            value={selectedWeek}
            onChange={handleWeekChange}
          />
          <BaseDatePicker
            label="Year"
            value={selectedYear}
            onChange={handleYearChange}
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
