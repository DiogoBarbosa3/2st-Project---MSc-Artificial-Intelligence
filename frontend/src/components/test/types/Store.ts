import {Schedule} from "./Schedule";

export interface Store {
  storeId: number;
  storeName: string;
  schedule: Schedule;
}