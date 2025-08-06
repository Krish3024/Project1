from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional
import uvicorn
from datetime import datetime

app = FastAPI()

# Dummy data store
commands = {
    "led_status": True,
    "message": "Hello from FastAPI!"
}

device_config = {
    "ESP32_001": {
        "sampling_rate": 10000,
        "sleep_time": 5000
    }
}


class SensorData(BaseModel):
    device_id: str
    temperature: float
    humidity: float
    timestamp: Optional[int] = None


class DetailedSensorData(BaseModel):
    device_id: str
    data: dict
    timestamp: Optional[int] = None


@app.post("/api/data")
async def receive_data(data: SensorData):
    print(f"Received from ESP32 (simple): {data}")
    return {"status": "success", "message": "Data received", "time": datetime.now().isoformat()}


@app.get("/api/commands")
async def get_commands():
    return commands


@app.post("/api/sensors")
async def receive_sensor_data(data: DetailedSensorData):
    print(f"Received from ESP32 (detailed): {data}")
    return {"status": "success", "message": "Detailed sensor data received"}


@app.get("/api/config/{device_id}")
async def get_config(device_id: str):
    config = device_config.get(device_id, {})
    if not config:
        return JSONResponse(content={"error": "Device not found"}, status_code=404)
    return config


# # Run the app
# if __name__ == "__main__":
#     uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
