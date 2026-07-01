from fastapi import FastAPI
import os
import requests
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

API_KEY = os.getenv("NASA_API_KEY")

@app.get("/")
def home():
    return {"message":"LunaVision AI"}

@app.get("/nasa")
def nasa():
    url = f"https://api.nasa.gov/planetary/apod?api_key={API_KEY}"
    response = requests.get(url)
    return response.json()
