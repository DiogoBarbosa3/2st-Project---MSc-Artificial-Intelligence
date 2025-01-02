import {appConfig} from "./ConfigService";
import { parse } from 'papaparse';

interface PredictDaySlotRequest {
  day: string;
  slot: number;
  footfall?: number;
}

interface PredictDaySlotResponse {
  store_id: string;
  day: string;
  slot: number;
  transacted_items: number;
}

interface PredictWeekRequest {
  week: number;
  year: number;
}

interface PredictWeekResponse {
  store_id: string;
  day: string;
  slot: number;
  transacted_items: number;
}

export const predictDaySlot = async (
  storeId: string,
  requestData: PredictDaySlotRequest
): Promise<PredictDaySlotResponse> => {
  const baseURL = <string>appConfig.MLApi;

  const response = await fetch(`${baseURL}/stores/${storeId}/predict-day-slot`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(requestData),
  });

  if (!response.ok) {
    const errorMessage = await response.text();
    throw new Error(errorMessage || "Network response was not ok");
  }

  // Parse and return the JSON response
  return await response.json();
};

export const predictWeek = async (
  api: string,
  requestData: PredictWeekRequest
): Promise<PredictWeekResponse[]> => {
  const baseURL = <string>appConfig.MLApi;

  const response = await fetch(`${baseURL}/stores/predict-week`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(requestData),
  });

  if (!response.ok) {
    const errorMessage = await response.text();
    throw new Error(errorMessage || "Network response was not ok");
  }

  const csvText = await response.text();

  // Parse CSV into an array of objects
  const parsedData = parse<PredictWeekResponse>(csvText, {
    header: true, // CSV contains headers
    skipEmptyLines: true, // Ignore empty lines
  });

  if (parsedData.errors.length > 0) {
    throw new Error("Error parsing CSV response: " + parsedData.errors.join(", "));
  }

  return parsedData.data; // Array of PredictWeekResponse
};
