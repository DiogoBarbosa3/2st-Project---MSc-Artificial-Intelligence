export interface PredictDaySlotResponse {
  store_id: string;
  day: string;
  slot: number;
  predicted_items: number;
}