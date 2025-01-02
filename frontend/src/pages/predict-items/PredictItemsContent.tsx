import React, { useState } from "react";
import './PredictItemsContent.css'
import BaseComboBox from "../../components/BaseComboBox";
import { CircularProgress, SelectChangeEvent } from "@mui/material";
import BaseDatePicker from "../../components/base-date-picker/BaseDatePicker";
import BaseButton from "../../components/base-button/BaseButton";
import {predictDaySlot} from "../../services/MLService";
import {PredictDaySlotRequest} from "../../dtos/PredictDaySlotRequest";

const PredictItemsContent: React.FC = () => {

  const [selectedStore, setSelectedStore] = useState<string>('');
  const [selectedSlot, setSelectedSlot] = useState<string>('');
  const [selectedDate, setSelectedDate] = useState<Date | null>(null);
  const [loading, setLoading] = useState<boolean>(false); // State to handle loading
  const [submitted, setSubmitted] = useState<boolean>(false);  // Track if the form has been submitted
  const [result, setResult] = useState<string>("");

  // Update the onChange handler to match SelectChangeEvent<string>
  const handleComboBoxStoreChange = (event: SelectChangeEvent<string>) => {
    setSelectedStore(event.target.value);
  };

  const handleComboBoxSlotChange = (event: SelectChangeEvent<string>) => {
    setSelectedSlot(event.target.value);
  };

  const handleDateChange = (date: Date | null) => {
    setSelectedDate(date);
  };

  const handleGenerate = async () => {
    setLoading(true);
    setSubmitted(true);

    try {

      const body: PredictDaySlotRequest = {
        day: selectedDate ? selectedDate.toISOString().slice(0, 10) : "",
        slot: Number(selectedSlot),
      };
      const response = await predictDaySlot(selectedStore, body);
      console.log(response)
      setResult(response.predicted_items.toString())

    } catch (error) {
      console.error("Error fetching data:", error);
    } finally {
      setLoading(false); // Set loading to false once the request completes
    }
  };


  const comboBoxOptions = [
    { value: '1', label: 'Store 1' },
    { value: '2', label: 'Store 2' },
    { value: '3', label: 'Store 3' },
    { value: '4', label: 'Store 4' },
    { value: '5', label: 'Store 5' },
    { value: '6', label: 'Store 6' },
    { value: '7', label: 'Store 7' },
    { value: '8', label: 'Store 8' },
    { value: '9', label: 'Store 9' },
    { value: '10', label: 'Store 10' },
    { value: '11', label: 'Store 11' },
    { value: '12', label: 'Store 12' },
  ];

  const comboBoxSlotOptions = [
    { value: '1', label: 'Slot 1' },
    { value: '2', label: 'Slot 2' },
    { value: '3', label: 'Slot 3' },
    { value: '4', label: 'Slot 4' }
  ];

  return (
    <div className="parentDiv">
      <BaseComboBox
        label="Store"
        value={selectedStore}
        options={comboBoxOptions}
        onChange={handleComboBoxStoreChange}
        error={!selectedStore}
        helperText={selectedStore ? '' : 'Please select a store'} // Displays message only when selectedStore is empty
      />

      <div className="form-row">
        <div className="form-column">
          <BaseDatePicker
            label="Date"
            value={selectedDate}
            onChange={handleDateChange}
          />
        </div>

        <div className="form-column">
          <BaseComboBox
            label="Slot"
            value={selectedSlot}
            options={comboBoxSlotOptions}
            onChange={handleComboBoxSlotChange}
            error={!selectedSlot}
            helperText={selectedSlot ? '' : 'Please select a slot'}
          />
        </div>
      </div>

      <div className="form-button">
        <BaseButton
          text={"Generate"}
          onClick={handleGenerate} />
      </div>

      <div style={{ display: 'flex', flexDirection: 'column', justifyContent: 'center', alignItems: 'center', height: '100%' }}> {/* Center-aligned and full height div for "300 Sales" display */}
        {!loading && submitted && <h1 style={{ fontSize: '72px', fontWeight: 'bold', margin: '0' }}>{result}</h1>}
        {!loading && submitted && <p style={{ fontSize: '24px', color: '#333', margin: '0' }}>Sales</p>}
        {loading && <CircularProgress size={24} />} {/* Show loading spinner */}
      </div>
    </div>
  );
};

export default PredictItemsContent;
