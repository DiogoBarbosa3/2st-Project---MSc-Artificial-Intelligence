import {appConfig} from "./ConfigService";
import {SchedulesDTO} from "../dtos/Schedule";

/**
 * Fetches a schedule report from the server and returns a Blob.
 *
 * @param year - The year of the schedule (e.g., 2025).
 * @param week - The week of the schedule (1-53).
 * @param reportType - The type of report ("simple" or "employees").
 * @returns A Blob containing the report file.
 * @throws An error if the request fails.
 */
export async function fetchScheduleReport(
  year: number,
  week: number,
  reportType: string
): Promise<Blob> {
  const baseURL = <string>appConfig.SchedulingApi;
  const endpoint = `${baseURL}/schedule-week/${year}/${week}/reports/${reportType}`;

  try {
    const response = await fetch(endpoint, {
      method: "GET",
      headers: {
        "Accept": "text/plain", // Ensure the server knows the client expects text
      },
    });

    if (!response.ok) {
      throw new Error(`Failed to fetch report: ${response.status} ${response.statusText}`);
    }

    const textData = await response.text();

    // Convert text to Blob
    return new Blob([textData], { type: "text/plain" });
  } catch (error) {
    console.error("Error fetching schedule report:", error);
    throw error; // Propagate error for caller to handle
  }
}



export const sendFile = async (year: string, week: string, file: File): Promise<SchedulesDTO> => {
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

  // Parse and validate the JSON response
  const jsonResponse = await response.json();
  return jsonResponse as SchedulesDTO;
};


export const downloadScheduleCSV = async (
  year: string,
  week: string,
  schedule: SchedulesDTO
): Promise<void> => {
  try {
    const baseURL = <string>appConfig.SchedulingApi;

    // Fetch the CSV file from the server using POST
    const response = await fetch(`${baseURL}/schedule-week/export-to-csv`, {
      method: "POST", // Changed to POST
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(schedule), // Send schedule in the body
    });

    if (!response.ok) {
      const errorMessage = await response.text();
      throw new Error(errorMessage || "Failed to fetch CSV from server");
    }

    // Get the CSV as a blob
    const csvBlob = await response.blob();

    // Create a URL for the Blob
    const url = window.URL.createObjectURL(csvBlob);

    // Create a link element
    const a = document.createElement("a");

    // Set the file name dynamically
    a.href = url;
    a.download = `week-${week}-year-${year}-schedule.csv`;

    // Programmatically click the link to trigger the download
    document.body.appendChild(a); // Attach to DOM for better compatibility
    a.click();
    document.body.removeChild(a); // Remove from DOM after triggering

    // Release the object URL after the download is triggered
    window.URL.revokeObjectURL(url);

    console.log("CSV file download initiated!");
  } catch (error) {
    console.error("Error downloading CSV file:", error);
    throw error;
  }
};



export const mockSendFile = async (year: string, week: string, file: File): Promise<SchedulesDTO> => {
  return {
    solution_fitness: 5,
    schedules: [
      {
        store_id: "1",
        days: [
          {
            day: "2024-12-09",
            slots: [
              {
                slot: "1",
                employees_id: ["2"],
              },
              {
                slot: "2",
                employees_id: ["3"],
              },
              {
                slot: "4",
                employees_id: ["4"],
              },
              {
                slot: "4",
                employees_id: ["3", "5"],
              },
            ],
          },
          {
            day: "2024-12-10",
            slots: [
              {
                slot: "1",
                employees_id: ["1"],
              },
              {
                slot: "2",
                employees_id: ["1", "5"],
              },
              {
                slot: "4",
                employees_id: ["2", "5"],
              },
              {
                slot: "4",
                employees_id: ["2"],
              },
            ],
          },
          {
            day: "2024-12-11",
            slots: [
              {
                slot: "1",
                employees_id: ["4"],
              },
              {
                slot: "2",
                employees_id: ["3", "5"],
              },
              {
                slot: "4",
                employees_id: ["1", "4"],
              },
              {
                slot: "4",
                employees_id: ["1", "2"],
              },
            ],
          },
          {
            day: "2024-12-12",
            slots: [
              {
                slot: "1",
                employees_id: ["4"],
              },
              {
                slot: "2",
                employees_id: ["3", "5"],
              },
              {
                slot: "4",
                employees_id: ["1", "4"],
              },
              {
                slot: "4",
                employees_id: ["1", "2"],
              },
            ],
          },
          {
            day: "2024-12-13",
            slots: [
              {
                slot: "1",
                employees_id: ["4"],
              },
              {
                slot: "2",
                employees_id: ["3", "5"],
              },
              {
                slot: "3",
                employees_id: ["1", "4"],
              },
              {
                slot: "4",
                employees_id: ["1", "2"],
              },
            ],
          },
          {
            day: "2024-12-14",
            slots: [
              {
                slot: "1",
                employees_id: ["4"],
              },
              {
                slot: "2",
                employees_id: ["3", "5"],
              },
              {
                slot: "4",
                employees_id: ["1", "4"],
              },
              {
                slot: "4",
                employees_id: ["1", "2"],
              },
            ],
          },
          {
            day: "2024-12-15",
            slots: [
              {
                slot: "1",
                employees_id: ["4"],
              },
              {
                slot: "2",
                employees_id: ["3", "5"],
              },
              {
                slot: "4",
                employees_id: ["1", "4"],
              },
              {
                slot: "4",
                employees_id: ["1", "2"],
              },
            ],
          },
        ],
      },
      {
        store_id: "2",
        days: [
          {
            day: "2024-12-09",
            slots: [
              {
                slot: "1",
                employees_id: ["2"],
              },
              {
                slot: "2",
                employees_id: ["3", "6", "7"],
              },
              {
                slot: "4",
                employees_id: ["4", "5"],
              },
              {
                slot: "4",
                employees_id: ["8", "5"],
              },
            ],
          },
          {
            day: "2024-12-10",
            slots: [
              {
                slot: "1",
                employees_id: ["1", "8", "10"],
              },
              {
                slot: "2",
                employees_id: ["1", "9"],
              },
              {
                slot: "4",
                employees_id: ["7", "8"],
              },
              {
                slot: "4",
                employees_id: ["8"],
              },
            ],
          },
          {
            day: "2024-12-11",
            slots: [
              {
                slot: "1",
                employees_id: ["8"],
              },
              {
                slot: "2",
                employees_id: ["9", "6"],
              },
              {
                slot: "4",
                employees_id: ["6", "8"],
              },
              {
                slot: "4",
                employees_id: ["8", "10"],
              },
            ],
          },
          {
            day: "2024-12-12",
            slots: [
              {
                slot: "1",
                employees_id: ["6"],
              },
              {
                slot: "2",
                employees_id: ["7", "8"],
              },
              {
                slot: "4",
                employees_id: ["7", "8"],
              },
              {
                slot: "4",
                employees_id: ["9", "6"],
              },
            ],
          },
          {
            day: "2024-12-13",
            slots: [
              {
                slot: "1",
                employees_id: ["6"],
              },
              {
                slot: "2",
                employees_id: ["6", "8"],
              },
              {
                slot: "3",
                employees_id: ["8", "9"],
              },
              {
                slot: "4",
                employees_id: ["9", "7"],
              },
            ],
          },
          {
            day: "2024-12-14",
            slots: [
              {
                slot: "1",
                employees_id: ["7"],
              },
              {
                slot: "2",
                employees_id: ["8", "8"],
              },
              {
                slot: "4",
                employees_id: ["10", "7"],
              },
              {
                slot: "4",
                employees_id: ["10", "7"],
              },
            ],
          },
          {
            day: "2024-12-15",
            slots: [
              {
                slot: "1",
                employees_id: ["7"],
              },
              {
                slot: "2",
                employees_id: ["10", "7"],
              },
              {
                slot: "4",
                employees_id: ["10", "9"],
              },
              {
                slot: "4",
                employees_id: ["9", "6"],
              },
            ],
          },
        ],
      }
    ],
  };
};