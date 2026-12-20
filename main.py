from fastapi import FastAPI

app = FastAPI(title="Demo API", version="1.0.0")

@app.get("/")
def read_root():
    return {"message": "Hello from docs-as-code-demo"}

@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id, "name": "Demo item"}