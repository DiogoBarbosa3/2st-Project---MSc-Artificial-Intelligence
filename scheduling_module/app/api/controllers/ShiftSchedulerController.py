from fastapi import File, UploadFile, HTTPException, APIRouter, Path
import pandas as pd
from io import StringIO
from pydantic import conint
from typing import Annotated
from starlette.responses import StreamingResponse

from scheduling_module.app.api.adapters.exporters.ReportTextExporter import ReportTextExporter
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

@schedule_week_router.get("/schedule-week/{year}/{week}/reports/{report_type}")
async def schedule_week(
        year: Annotated[int, Path(ge=1900, le=2100)],
        week: Annotated[int, Path(ge=1, le=53)],
        report_type: Annotated[str, Path(regex=r"^simple|employees$")]):
    try:
        file_data = ReportTextExporter.export_report_text(
            year=year,
            week=week,
            report_type=report_type
        )

        return StreamingResponse(
            file_data,
            media_type="text/plain"
        )

    except FileNotFoundError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
