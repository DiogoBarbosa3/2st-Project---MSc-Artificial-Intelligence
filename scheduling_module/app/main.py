import uvicorn
from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from scheduling_module.app.api.controllers.ShiftSchedulerController import schedule_week_router
from scheduling_module.domain.Configuration import Configuration

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(schedule_week_router)

def setup():
    configuration = Configuration()
    configuration.load_config()
    return configuration.HOST, int(configuration.PORT)

if __name__ == '__main__':
    host, port = setup()

    uvicorn.run(app=app, host=host, port=port)
