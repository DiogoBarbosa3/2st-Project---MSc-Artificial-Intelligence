import uvicorn
from fastapi import FastAPI
from machine_learning_module.api.SITPController import sitp_controller


app = FastAPI()

app.include_router(sitp_controller)

if __name__ == '__main__':
    uvicorn.run(app=app, host="127.0.0.1", port=8080)
