import React from 'react';
import {DatePicker, LocalizationProvider} from '@mui/x-date-pickers';
import {ThemeProvider, createTheme} from '@mui/material';
import {AdapterDateFns} from '@mui/x-date-pickers/AdapterDateFns';

const theme = createTheme({
  palette: {
    primary: {
      main: '#EF8354', // Custom primary color
    },
    secondary: {
      main: '#EF8354', // Custom secondary color
    },
  },
  components: {
    MuiTextField: {
      styleOverrides: {
        root: {
          '& .MuiInputLabel-root': {
            color: '#EF8354', // Label color
          },
          '& .MuiOutlinedInput-root': {
            '& fieldset': {
              borderColor: '#EF8354', // Border color when not focused
            },
            '&:hover fieldset': {
              borderColor: '#EF8354', // Border color when hovered
            },
            '&.Mui-focused fieldset': {
              borderColor: '#EF8354', // Border color when focused
            },
          },
        },
      },
    },
  },
});

interface BaseDatePickerProps {
  label: string;
  value: Date | null;
  onChange: (date: Date | null) => void;
  minDate: Date;
  maxDate: Date;
}

const BaseDatePicker: React.FC<BaseDatePickerProps> = ({
                                                         label, value,
                                                         onChange, minDate, maxDate
                                                       }) => {

  return (
    <ThemeProvider theme={theme}>
      <LocalizationProvider dateAdapter={AdapterDateFns}>
        <DatePicker
          label={label}
          value={value}
          onChange={onChange}
          minDate={minDate} // Set minimum date
          maxDate={maxDate} // Set maximum date
          sx={{width: '100%', margin: 'auto'}}
        />
      </LocalizationProvider>
    </ThemeProvider>
  );
};

export default BaseDatePicker;
