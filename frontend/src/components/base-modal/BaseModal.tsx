import React from 'react';
import { Box, Modal, IconButton } from '@mui/material';
import CloseIcon from '@mui/icons-material/Close';

// Define the props for BaseModal
interface BaseModalProps {
  open: boolean;
  onClose: () => void;
  children: React.ReactNode;
  width?: string | number;
  height?: string | number;
}

const BaseModal: React.FC<BaseModalProps> = ({
                                               open,
                                               onClose,
                                               children,
                                               width = '500px',
                                               height = 'auto',
                                             }) => {
  return (
    <Modal
      open={open}
      onClose={onClose}
      sx={{
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        backdropFilter: 'blur(5px)',
        bgcolor: 'rgba(0, 0, 0, 0.5)', // Gray out the background
      }}
    >
      <Box
        sx={{
          position: 'relative',
          width: width,
          height: height,
          bgcolor: 'white',
          boxShadow: 24,
          borderRadius: '8px',
          p: 3,
          outline: 'none',
        }}
      >
        {/* Close button */}
        <IconButton
          aria-label="close"
          onClick={onClose}
          sx={{
            position: 'absolute',
            top: '8px',
            right: '8px',
          }}
        >
          <CloseIcon />
        </IconButton>
        {/* Content */}
        {children}
      </Box>
    </Modal>
  );
};

export default BaseModal;
