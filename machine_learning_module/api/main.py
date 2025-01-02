import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from machine_learning_module.api.SITPController import sitp_controller

app = FastAPI()

# Enable CORS for all origins (allow all origins during local development)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins during development
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],  # Allow all headers
)

# Include your router
app.include_router(sitp_controller)

if __name__ == '__main__':
    uvicorn.run(app=app, host="127.0.0.1", port=8080)
