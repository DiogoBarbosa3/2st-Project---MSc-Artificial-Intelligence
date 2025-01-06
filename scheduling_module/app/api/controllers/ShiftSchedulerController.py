from fastapi import File, UploadFile, HTTPException, APIRouter
import pandas as pd
from io import StringIO
from pydantic import conint
from starlette.responses import StreamingResponse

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

        file_name, file_data = EmployeeSchedulingService.plan_weekly_shifts(file_data, year, week)

        csv_file = StringIO()
        file_data.to_csv(csv_file, index=False, sep=';')
        csv_file.seek(0)

        return StreamingResponse(
            csv_file,
            media_type="text/csv",
            headers={"Content-Disposition": f"attachment; filename={file_name}"}
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
