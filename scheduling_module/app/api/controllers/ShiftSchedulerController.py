from fastapi import File, UploadFile, HTTPException, APIRouter
import pandas as pd
from io import StringIO

from scheduling_module.app.api.adapters.EmployeeSchedulingDataLoader import EmployeeSchedulingDataLoader

upload_file_router = APIRouter()

@upload_file_router.post("/upload-file/{year}/{week}")
async def upload_file(year: int, week: int, file: UploadFile = File(...)):
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="File must be .csv")

    try:
        content = await file.read()
        df = pd.read_csv(StringIO(content.decode('utf-8')), delimiter=';')

        employees_scheduling_data = EmployeeSchedulingDataLoader.load_file_data_into_employees_schedule(df)

        print(employees_scheduling_data)

        return {"year": year, "week": week}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
