from fastapi import File, UploadFile, HTTPException, APIRouter
import pandas as pd
from io import StringIO
from pydantic import conint
from starlette.responses import StreamingResponse

from scheduling_module.app.api.adapters.exporters.WeekScheduleCsvExporter import WeekScheduleCsvExporter
from scheduling_module.app.api.models.WeekScheduleResponse import WeekScheduleResponse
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

@schedule_week_router.post("/schedule-week/export-to-csv")
async def schedule_week(schedule: WeekScheduleResponse):
    try:
        file_data = WeekScheduleCsvExporter.produce_employees_schedule_response(schedule)

        csv_file = StringIO()
        file_data.to_csv(csv_file, index=False, sep=';')
        csv_file.seek(0)

        return StreamingResponse(
            csv_file,
            media_type="text/csv"
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
