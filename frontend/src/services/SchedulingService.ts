import {appConfig} from "./ConfigService";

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

