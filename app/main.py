from fastapi import FastAPI, Request, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, FileResponse
from pydantic import BaseModel
import os

app = FastAPI()

# Allow all origins (for development)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request body model
class ForecastRequest(BaseModel):
    ticker: str
    forecast_type: str  # "next_day" or "next_week"

@app.get("/")
async def root():
    return {"message": "Stock Forecast API is running."}

@app.post("/forecast")
async def forecast(request: ForecastRequest):
    ticker = request.ticker.upper()
    forecast_type = request.forecast_type

    # TODO: Replace with actual model logic
    predicted_price = 1512.35
    plot_filename = f"{ticker}_{forecast_type}.png"

    # Simulate saving a dummy plot (replace this in production)
    plot_path = os.path.join("plots", plot_filename)
    if not os.path.exists("plots"):
        os.makedirs("plots")
    with open(plot_path, "wb") as f:
        f.write(b"")  # Dummy file

    return {
        "ticker": ticker,
        "forecast_type": forecast_type,
        "predicted_close": predicted_price,
        "plot_filename": plot_filename
    }

@app.get("/plots/{filename}")
async def get_plot(filename: str):
    filepath = os.path.join("plots", filename)
    if os.path.exists(filepath):
        return FileResponse(filepath)
    return JSONResponse(status_code=404, content={"error": "Plot not found"})












