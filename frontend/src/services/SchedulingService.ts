import {appConfig} from "./ConfigService";
import {Store} from "../components/test/types/Store";

export const sendFile = async (year: string, week: string, file: File): Promise<{ blob: Blob; filename: string }> => {
  const baseURL = <string>appConfig.SchedulingApi;
  const formData = new FormData();

  // Append file and other data to formData
  formData.append("file", file);

  const response = await fetch(`${baseURL}/schedule-week/${year}/${week}`, {
    method: "POST",
    body: formData,
  });

  if (!response.ok) {
    const errorMessage = await response.text(); // Get error details from the response
    throw new Error(errorMessage || "Network response was not ok");
  }

  const contentDisposition = response.headers.get("content-disposition");
  let filename = "downloaded-file.csv"; // Default filename

  if (contentDisposition && contentDisposition.includes("filename=")) {
    const matches = contentDisposition.match(/filename="?([^"]+)"?/);
    if (matches && matches[1]) {
      filename = matches[1];
    }
  }

  const blob = await response.blob();
  return { blob, filename };
};

export const fetchScheduleData = async (): Promise<{ stores: Store[] }> => {
  // Mock data for development
  return {
    stores: [
      {
        storeId: 1,
        storeName: 'Store A',
        schedule: {
          Monday: {
            '1': [{ name: 'John Doe' }],
            '2': [{ name: 'Jane Smith' }],
            '3': [{ name: 'Jane Smith' }],
            '4': [{ name: 'Alice Johnson' }],
          },
          Tuesday: {
            '1': [{ name: 'John Doe' }, { name: 'Alice Johnson' }],
            '2': [{ name: 'Jane Smith' }],
            '3': [{ name: 'Mark Brown' }, { name: 'Jane Smith' }],
            '4': [{ name: 'Alice Johnson' }],
          },
          Wednesday: {
            '1': [{ name: 'John Doe' }],
            '2': [{ name: 'Jane Smith' }],
            '3': [{ name: 'Alice Johnson' }],
            '4': [{ name: 'Alice Johnson' }],
          },
          Thursday: {
            '1': [{ name: 'John Doe' }, { name: 'Alice Johnson' }],
            '2': [{ name: 'Jane Smith' }],
            '3': [{ name: 'Mark Brown' }],
            '4': [{ name: 'Alice Johnson' }],
          },
          Friday: {
            '1': [{ name: 'John Doe' }, { name: 'Alice Johnson' }],
            '2': [{ name: 'Jane Smith' }],
            '3': [{ name: 'Mark Brown' }, { name: 'Jane Smith' }],
            '4': [{ name: 'Alice Johnson' }],
          },
          Saturday: {
            '1': [{ name: 'John Doe' }, { name: 'Alice Johnson' }],
            '2': [{ name: 'Jane Smith' }, { name: 'Jane Smith' }],
            '3': [{ name: 'Mark Brown' }],
            '4': [{ name: 'Alice Johnson' }],
          },
          Sunday: {
            '1': [{ name: 'John Doe' }, { name: 'Alice Johnson' }],
            '2': [{ name: 'Jane Smith' }],
            '3': [{ name: 'Mark Brown' }],
            '4': [{ name: 'Alice Johnson' }],
          },
        },
      },
    ],
  };
};
