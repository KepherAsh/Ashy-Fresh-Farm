from fastapi import FastAPI

app = FastAPI()

animals = [
    "cow",
    "hen",
    "goat",
    "duck"
]
@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/animals")
def get_items():
    return {"animals": animals}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}