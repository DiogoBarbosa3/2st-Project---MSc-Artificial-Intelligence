import uvicorn
from fastapi import FastAPI

from scheduling_module.app.api.controllers.ShiftSchedulerController import upload_file_router

app = FastAPI()

app.include_router(upload_file_router)

if __name__ == '__main__':
    uvicorn.run(app=app, host="127.0.0.1", port=8000)
