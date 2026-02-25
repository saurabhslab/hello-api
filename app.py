from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello API is running smoothly!"}

@app.get("/greet/{name}")
def greet(name: str):
    return {"message": f"Hello {name}, welcome to my API!"}

@app.get("/add")
def calculate_sum(a: int, b: int):
    result = a + b
    return {"number_1": a, "number_2": b, "sum": result}