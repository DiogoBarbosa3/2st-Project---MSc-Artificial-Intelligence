import React from 'react';
import {
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  FormHelperText,
  SelectChangeEvent,
} from '@mui/material';

// Define the theme variable
const theme = {
  colors: {
    borderColor: '#EF8354', // Primary color
    hoverBorderColor: '#EF8354', // Darker shade for hover
    selectedBorderColor: '#EF8354', // Border color when selected/focused
    labelFocusedColor: '#EF8354', // Label color when focused
    labelColor: '#EF8354', // Label text color
    backgroundColor: 'transparent', // Background color
    errorColor: '#EF8354', // Error color
  },
};

// Props interface
export interface ComboBoxOption {
  value: string;
  label: string;
}

interface BaseComboBoxProps {
  label: string;
  value: string;
  options: ComboBoxOption[];
  onChange: (event: SelectChangeEvent<string>) => void;
  error?: boolean;
  helperText?: string;
  required?: boolean;
  disabled?: boolean;
}

// BaseComboBox component
const BaseComboBox: React.FC<BaseComboBoxProps> = ({
                                                     label,
                                                     value,
                                                     options,
                                                     onChange,
                                                     error = false,
                                                     helperText = '',
                                                     required = false,
                                                     disabled = false,
                                                   }) => {
  return (
    <FormControl
      fullWidth
      error={error}
      required={required}
      disabled={disabled}
      sx={{
        '& .MuiInputLabel-root': {
          color: theme.colors.labelColor, // Default label color
        },
        '& .MuiInputLabel-root.Mui-focused': {
          color: error ? theme.colors.errorColor : theme.colors.labelFocusedColor, // Label color when focused
        },
        '& .MuiOutlinedInput-root': {
          backgroundColor: theme.colors.backgroundColor, // Background color
          '& fieldset': {
            borderColor: error ? theme.colors.errorColor : theme.colors.borderColor, // Default border color
          },
          '&:hover fieldset': {
            borderColor: error ? theme.colors.errorColor : theme.colors.hoverBorderColor, // Hover border color
          },
          '&.Mui-focused fieldset': {
            borderColor: error ? theme.colors.errorColor : theme.colors.selectedBorderColor, // Focused/Selected border color
          },
        },
      }}
    >
      <InputLabel>{label}</InputLabel>
      <Select value={value} onChange={onChange} label={label}>
        {options.map((option) => (
          <MenuItem key={option.value} value={option.value}>
            {option.label}
          </MenuItem>
        ))}
      </Select>
      {helperText && <FormHelperText>{helperText}</FormHelperText>}
    </FormControl>
  );
};

export default BaseComboBox;
