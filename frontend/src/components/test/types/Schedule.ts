import {Employee} from "./Employee";

export interface Schedule {
  [day: string]: {
    [slot: string]: Employee[];
  };
}