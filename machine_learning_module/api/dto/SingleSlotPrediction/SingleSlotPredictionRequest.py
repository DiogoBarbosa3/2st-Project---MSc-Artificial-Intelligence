from pydantic import BaseModel, conint, constr


class PredictionRequest(BaseModel):
    day: constr(pattern=r'^\d{4}-\d{2}-\d{2}$')
    slot: conint(ge=1, le=4)
