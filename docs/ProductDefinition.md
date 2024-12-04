# Product Definition - MVP

## Description

The product aims to act as a backoffice web application for the automated and AI assisted
scheduling of employees shifts in retail stores, according to the store's needs and the employees
preferences and restrictions. The application will also leverage the prediction capabilities to allow
the managers to make predictions about the store's demand separately of the scheduling process.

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
As for the MVP, the application will generate the schedules for all stores at the same time, in the future
it could be considered to generate per area of stores. 

That, and other performance improvements, will be considered in the future versions of the product, as well
as other features that may be identified as valuable.

## Components

To achieve the proposed goals, the product will be divided into the following components:

### Machine Learning Module

This component will be responsible for predicting the store's demand based on historical data.
For that, the module will use a machine learning model to predict the demand for a given slot, on 
a given day, on a given store.

The model will be trained using the following dataset: Adicionar link para o dataset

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

**EmployeeID ; WeeklyHours ; StoreIDs ; SlotRestrictions ; SlotPreferences ; StorePreferences ; Priority**

Where:
- **EmployeeID**: The employee's ID
- **WeeklyHours**: The number of hours the employee must work in a week 
(must be a multiple of 4, ranging from 20 to 40)
- **StoreIDs**: The IDs of the stores the employee can work
- **SlotRestrictions**: The slots the employee can't work (WEEKDAY-SLOT or WEEKDAY, e.g. 0-1)
- **SlotPreferences**: The slots the employee prefers to work (WEEKDAY-SLOT or WEEKDAY, e.g. 0-1)
- **StorePreferences**: The stores the employee prefers to work (by ID)
- **Priority**: The employee's priority in the scheduling process (1 to 5)