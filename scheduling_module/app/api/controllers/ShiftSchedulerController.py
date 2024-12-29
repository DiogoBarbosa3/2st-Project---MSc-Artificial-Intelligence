from fastapi import File, UploadFile, HTTPException, APIRouter
import pandas as pd
from io import StringIO

from scheduling_module.app.api.adapters.EmployeeSchedulingDataLoader import EmployeeSchedulingDataLoader
from scheduling_module.domain.services.EmployeeSchedulingService import EmployeeSchedulingService

schedule_week_router = APIRouter()

@schedule_week_router.post("/schedule-week/{year}/{week}")
async def schedule_week(year: int, week: int, file: UploadFile = File(...)) -> None:
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="File must be .csv")

    try:
        content = await file.read()
        file_data = pd.read_csv(StringIO(content.decode('utf-8')), delimiter=';')

        EmployeeSchedulingService.plan_weekly_shifts(file_data, year, week)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
