import {appConfig} from "./ConfigService";

export const sendFile = async (year: number, week: number, file: File): Promise<void> => {
  const baseURL = <string>appConfig.SchedulingApi;
  const formData = new FormData();

  // Append file and other data to formData
  formData.append("file", file);
  formData.append("year", year.toString());
  formData.append("week", week.toString());

  const response = await fetch(`${baseURL}/schedule-week/${year}/${week}`, {
    method: "POST",
    body: formData,
  });

  if (!response.ok) {
    const errorMessage = await response.text(); // Get error details from the response
    throw new Error(errorMessage || "Network response was not ok");
  }

  // Since the backend does not return JSON on success, you can return void
};