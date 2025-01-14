import React from "react";
import {TextField, ThemeProvider, createTheme, Theme, SxProps} from "@mui/material";

const theme = createTheme({
  palette: {
    primary: {
      main: "#EF8354", // Custom primary color
    },
    secondary: {
      main: "#EF8354", // Custom secondary color
    },
  },
  components: {
    MuiTextField: {
      styleOverrides: {
        root: {
          "& .MuiInputLabel-root": {
            color: "#EF8354", // Label color
          },
          "& .MuiOutlinedInput-root": {
            "& fieldset": {
              borderColor: "#EF8354", // Border color when not focused
            },
            "&:hover fieldset": {
              borderColor: "#EF8354", // Border color when hovered
            },
            "&.Mui-focused fieldset": {
              borderColor: "#EF8354", // Border color when focused
            },
          },
        },
      },
    },
  },
});

interface BaseNumericTextFieldProps {
  label: string;
  value: string;
  onChange: (value: string) => void;
  sx?: SxProps<Theme>; // Support for MUI sx prop
}

const BaseNumericTextField: React.FC<BaseNumericTextFieldProps> = ({ label, value, onChange, sx }) => {
  const handleChange = (event: React.ChangeEvent<HTMLInputElement>) => {
    const inputValue = event.target.value;
    const numericValue = inputValue.replace(/[^0-9]/g, ""); // Remove non-numeric characters
    onChange(numericValue);
  };

  return (
    <ThemeProvider theme={theme}>
      <TextField
        id="numeric-input"
        label={label}
        variant="outlined"
        value={value}
        onChange={handleChange}
        inputProps={{ inputMode: "numeric", pattern: "[0-9]*" }} // Mobile-friendly numeric input
        sx={sx} // Pass the sx prop to the TextField
      />
    </ThemeProvider>
  );
};

export default BaseNumericTextField;
