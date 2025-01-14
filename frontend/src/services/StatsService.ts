import { appConfig } from "./ConfigService";
import { PredictDaySlotResponse } from "../dtos/PredictDaySlotResponse";
import { SalesRequest } from "../dtos/SalesRequest";
import { AffluenceRequest } from "../dtos/AffluenceRequest";

const fetchWithHandling = async (url: string): Promise<any> => {
  const response = await fetch(url);

  if (!response.ok) {
    const errorMessage = await response.text();
    throw new Error(errorMessage || "Network response was not ok");
  }

  return await response.json();
};

export const statsSales = async (startDate: Date, endDate: Date): Promise<SalesRequest> => {
  const baseURL = <string>appConfig.MLApi;
  const url = `${baseURL}/stats/sales?start_date=${startDate.toISOString().slice(0, 10)}&end_date=${endDate.toISOString().slice(0, 10)}`;
  return await fetchWithHandling(url);
};

export const statsAfluence = async (startDate: Date, endDate: Date): Promise<AffluenceRequest> => {
  const baseURL = <string>appConfig.MLApi;
  const url = `${baseURL}/stats/affluence?start_date=${startDate.toISOString().slice(0, 10)}&end_date=${endDate.toISOString().slice(0, 10)}`;
  return await fetchWithHandling(url);
};
