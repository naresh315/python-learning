from fastapi import FastAPI

from calculator import add, substract

app = FastAPI(title="Calculator API", version="1.0.0")


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/add")
def add_numbers(a: float, b: float):
    return {"result": add(a, b)}


@app.get("/subtract")
def subtract_numbers(a: float, b: float):
    return {"result": substract(a, b)}

