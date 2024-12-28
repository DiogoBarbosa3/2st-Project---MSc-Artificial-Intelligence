import React, {useState} from "react";
import './GenerateScheduleContent.css'
import BaseButton from "../../components/base-button/BaseButton";
import BaseTextField from "../../components/base-text-field/BaseTextField";
import BaseDatePicker from "../../components/base-date-picker/BaseDatePicker";
import BaseComboBox from "../../components/BaseComboBox";
import {SelectChangeEvent, Typography} from "@mui/material";
import BaseModal from "../../components/base-modal/BaseModal";

const GenerateScheduleContent: React.FC = () => {
  const [writtenText, setWrittenText] = useState<string>('');
  const handleTextChange = (event: SelectChangeEvent<string>) => {
    setWrittenText(event.target.value);
  };

  const [selectedDate, setSelectedDate] = useState<Date | null>(null);
  const handleDateChange = (date: Date | null) => {
    setSelectedDate(date);
  };

  const [selectedOption, setSelectedOption] = useState<string>('');
  // Update the onChange handler to match SelectChangeEvent<string>
  const handleComboBoxChange = (event: SelectChangeEvent<string>) => {
    setSelectedOption(event.target.value); // event.target.value will now be a string
    console.log(event.target.value);
  };
  const comboBoxOptions = [
    { value: 'option1', label: 'Option 1' },
    { value: 'option2', label: 'Option 2' },
    { value: 'option3', label: 'Option 3' },
  ];

  // Modal
  const [isModalOpen, setModalOpen] = useState(false);

  const handleOpen = () => setModalOpen(true);
  const handleClose = () => setModalOpen(false);

  return (
    <div>
      <h1>Welcome to the Main Page</h1>
      <p>This is where your content goes!</p>
      <div>
        <h1>Example TextField</h1>
        <BaseTextField
          label={"Write Text"}
          value={writtenText}
          onChange={handleTextChange}
          />
        <p>Writen text: {writtenText ? writtenText : 'No text writen'}</p>
      </div>

      <div>
        <h1>Example DatePicker</h1>
        <BaseDatePicker
          label="Select Date"
          value={selectedDate}
          onChange={handleDateChange}
        />
        <p>Selected Date: {selectedDate ? selectedDate.toLocaleDateString() : 'No date selected'}</p>
      </div>

      <div>
        <h1>Example ComboBox</h1>
        <BaseComboBox
          label="Select an Option"
          value={selectedOption}
          options={comboBoxOptions}
          onChange={handleComboBoxChange}
          error={!selectedOption}
          helperText={!selectedOption ? 'Please select an option' : ''}
        />
        <p>Selected Option: {selectedOption ? selectedOption : 'No option selected'}</p>
      </div>

      <div>
        <h1>Example Modal</h1>
        <BaseButton text={"Open Modal"} onClick={handleOpen}/>

        <BaseModal open={isModalOpen} onClose={handleClose} width="400px">
          <Typography variant="h6" gutterBottom>
            Modal Title
          </Typography>
          <Typography variant="body1">
            This is the content inside the modal. You can pass any component here.
            To close it, you can either click the 'X' button or tap anywhere out of the modal box.
          </Typography>
        </BaseModal>
      </div>
    </div>
  );
};

export default GenerateScheduleContent;
