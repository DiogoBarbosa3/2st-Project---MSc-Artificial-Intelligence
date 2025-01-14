export interface SlotDTO {
  slot: string;
  employees_id: string[];
}

export interface DayDTO {
  day: string;
  slots: SlotDTO[];
}

export interface StoreDTO {
  store_id: string;
  days: DayDTO[];
}

export interface SchedulesDTO {
  solution_fitness: number;
  schedules: StoreDTO[];
}
