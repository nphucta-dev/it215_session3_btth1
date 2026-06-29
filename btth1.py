from lib import *
from fastapi import FastAPI
import utils

app = FastAPI()

@app.get("/health")
def get_health():
    return { "message": "Library API is running" }

@app.get("/books")
def get_books():
    return {
        "status": "success", # success, error, fail
        "message": "Get books successfully",
        "data": books
    }