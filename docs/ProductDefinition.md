# Product Definition - MVP

## Description

The product aims to act as a backoffice web application for the automated and AI assisted
scheduling of employees shifts in retail stores, according to the store's needs and the employees
preferences and restrictions. The application will also leverage the prediction capabilities to allow
the managers to anticipate the store's demand separately of the scheduling process.

For the store's needs, the application will take into account the stores' predicted demand based on
historical data.

For the employees preferences and restrictions, the application will take into account the input given
by the manager that clearly states the employees' availability, restrictions and preferences (and others
that may be applicable).

## Goals:
- Predict the store's demand based on historical data
- Schedule the employees shifts according to the store's demand 
and the employees preferences and restrictions
- Allow the manager to make predictions about the store's demand separately of the scheduling process

## Notes:
As for the MVP, the application will generate the schedules, of a given week, for all stores at the same time, in the future
it could be considered to generate per area of stores. 

That, and other performance improvements, will be considered in the future versions of the product, as well
as other features that may be identified as valuable.

## Components

To achieve the proposed goals, the product will be divided into the following components:

### Machine Learning Module

This component will be responsible for predicting the store's demand based on historical data.
For that, the module will use a machine learning model to predict the demand for a given slot, on 
a given day, on a given store.

The model will be trained using this [Dataset](../machine-learning-module/retailigence_dataset_2024.csv)

#### Features / Use Cases

- ML1 - Predict a given store's demand for a given slot, on a given day
- ML2 - Predict all stores' demand per slot, per day for a given week
- ML3 - Provide valuable insights about the stores historical data

### Scheduling Module

This component will be responsible for scheduling the employees shifts accounting to the store's demand
and the employees preferences and restrictions.

#### Features / Use Cases

- PL1 - Schedule the employees shifts for a given week for all stores (...)

#### Input File Format

The input file format for the scheduling module will be a CSV file with the following columns:

| EmployeeID | WeeklyHours | StoreIDs  | SlotRestrictions | SlotPreferences | StorePreferences | Priority |
|------------|-------------|-----------|-------------------|-----------------|------------------|----------|
| 1235       | 32          | 1,2,3     | 0-3,4,5-1        | 1,2,3-1         | 2                | 1        |


Where:
- **EmployeeID**: The employee's ID
- **WeeklyHours**: The number of hours the employee must work in a week 
(must be a multiple of 4, ranging from 20 to 40)
- **StoreIDs**: The IDs of the stores the employee can work, seperated by comma
- **SlotRestrictions**: The slots the employee can't work (WEEKDAY-SLOT or WEEKDAY, e.g. 0-1), seperated by comma
- **SlotPreferences**: The slots the employee prefers to work (WEEKDAY-SLOT or WEEKDAY, e.g. 0-1), seperated by comma
- **StorePreferences**: The stores the employee prefers to work (by ID), seperated by comma
- **Priority**: The employee's priority in the scheduling process (1 to 5)

## Architecture

### High Level Architecture

![Architecture Diagram](../docs/HighLevelArch.png)

### Machine Learning Module - API Endpoints

**- POST /stores/{store_id}/predict-day-slot**

#### Description

Predict the store's demand for a given slot, on a given day.

This shall be done using a function provided by a service that will be responsible for
calling the machine learning model to predict the store's demand.

Disclaimer: As the model requires other fields other than the store_id, day and slot to make the prediction,
the service will be responsible for providing the model with the filler data. For that it should use
the store's historical data, e.g. if the footfall is not provided by the client, the service should
provide the model with a filler value based on the store's historical data (it is necessary to determine
how this will be done). The same is true for the other fields that may be required by the model.

#### Example

POST /stores/A1/predict-day-slot

Request Body
```json
{
    "day": "2021-01-01",
    "slot": 1,
    "footfall": 1000 // Optional field
}
```

Response Body
```json
{
    "store_id": "A1",
    "day": "2021-01-01",
    "slot": 1,
    "transacted_items": 100
}
```

**- POST /stores/predict-week**

#### Description

Predict all stores' demand per slot, per day for a given week.

This shall be done using a function provided by a service that will be responsible for iterating
over all stores, days of the week and slots to call the function created in the previous endpoint.

Disclaimer: As the model requires other fields other than the store_id, day and slot to make the prediction,
the service will be responsible for providing the model with the filler data. For that it should use
the store's historical data. It is necessary to determine how this will be done.

#### Example

POST /stores/predict-week

Request Body
```json
{
    "week": 1,
    "year": 2024
}
```

Response Body
```csv
store_id,day,slot,transacted_items
A1;2021-01-01;1;100
A1;2021-01-01;2;200
A1;2021-01-01;3;150
A1;2021-01-01;4;300
A1;2021-01-02;1;120
A1;2021-01-02;2;220
A1;2021-01-02;3;170
A1;2021-01-02;4;320
```

Notes:
- In the example above, the response body is a CSV file, and it's only a sample, not
the complete response. The complete response should contain all stores, days of the week and slots.
- In the future this endpoint could evolve to allow the client to decide if he wants a csv file 
or a json


**- GET /stores/{store_id}/stats ???**

- TBD: Define which stats are going to be provided to the clients and which
  endpoints are going to be available

### Scheduling Module - API Endpoints

**- POST /schedule-week**

#### Description

Schedule the employees shifts for a given week for all stores.

This shall be done using a function provided by a service that will be responsible for first calling
the machine learning module to predict the store's demand for the given week, then with that information
and the additional information provided by the manager via file input, the service will generate the
schedules for all stores.

#### Example

POST /schedule-week

Request Body
```json
{
    "week": 1,
    "year": 2024,
    "input_file": "path/to/input/file.csv"
}
```

Response Body
```csv
store_id;employees_id;day;slot
A1;1,2,5;2021-01-01;1
A1;1,2,5;2021-01-01;2
A1;7,9,12;2021-01-01;3
A1;7,9,15;2021-01-01;4
A2;3,4,6;2021-01-01;1
A2;3,4,6;2021-01-01;2
A2;8,10,11;2021-01-01;3
A2;8,10,11;2021-01-01;4
```

Notes:
- In the example above, the response body is a CSV file, and it's only a sample, not
  the complete response. The complete response should contain all stores, days of the week and slots.

