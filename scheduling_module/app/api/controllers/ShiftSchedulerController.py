from fastapi import File, UploadFile, HTTPException, APIRouter
import pandas as pd
from io import StringIO
from pydantic import conint

from scheduling_module.domain.Configuration import Configuration
from scheduling_module.domain.services.EmployeeSchedulingService import EmployeeSchedulingService

schedule_week_router = APIRouter()

@schedule_week_router.post("/schedule-week/{year}/{week}")
async def schedule_week(
        year: conint(ge=1900, le=2100),
        week: conint(ge=1, le=53),
        file: UploadFile = File(...)):
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="File must be .csv")

    try:
        content = await file.read()
        file_data = pd.read_csv(StringIO(content.decode('utf-8')), delimiter=Configuration.DEFAULT_CSV_SEPARATOR)

        return EmployeeSchedulingService.plan_weekly_shifts(file_data, year, week)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
