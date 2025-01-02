import {appConfig} from "./ConfigService";
import {PredictDaySlotResponse} from "../dtos/PredictDaySlotResponse";
import {PredictDaySlotRequest} from "../dtos/PredictDaySlotRequest";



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
