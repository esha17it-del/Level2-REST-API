
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Level 2 REST API")

class Item(BaseModel):
    name: str
    price: float

items = {}
next_id = 1

# GET - Display all items
@app.get("/items")
def get_items():
    return items

# GET - Display one item
@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    return items[item_id]

# POST - Create an item
@app.post("/items", status_code=201)
def create_item(item: Item):
    global next_id

    new_item = {
        "id": next_id,
        "name": item.name,
        "price": item.price
    }

    items[next_id] = new_item
    next_id += 1

    return new_item

# PUT - Update an item
@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")

    updated_item = {
        "id": item_id,
        "name": item.name,
        "price": item.price
    }

    items[item_id] = updated_item
    return updated_item

# DELETE - Delete an item
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")

    deleted_item = items.pop(item_id)

    return {
        "message": "Item deleted successfully",
        "deleted_item": deleted_item
    }

# Home page
@app.get("/")
def home():
    return {"message": "Level 2 REST API is running successfully"}

