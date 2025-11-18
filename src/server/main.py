from fastapi import FastAPI
import json

app = FastAPI()

@app.get("/config")
def get_config():
    with open("config.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    return {
        "version": 1,
        "config": data
    }
