import React from "react";
import { TextField, ThemeProvider, createTheme } from '@mui/material';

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

interface BaseTextFieldProps {
  label: string; // To display the label/title
  value: string; // To control the input value
  onChange: (event: React.ChangeEvent<HTMLInputElement>) => void; // Callback to handle value changes
}

const BaseTextField: React.FC<BaseTextFieldProps> = ({ label, value, onChange }) => {
  return (
    <ThemeProvider theme={theme}>
      <TextField
        id="outlined-basic"
        label={label}
        variant="outlined"
        value={value}
        onChange={onChange}
      />
    </ThemeProvider>
  );
};

export default BaseTextField;
