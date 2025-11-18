from fastapi import FastAPI, HTTPException
app=FastAPI()

items={}

@app.get("/items")
def get_items():
    return items

@app.post("/items")
def create_item(item_id: int,item:dict):
    item_id=max(items.keys(),default=0)+1
    items[item_id]=item
    return {"created": {"item_id":item_id,"item":item}}
@app.put("/items/{item_id}")
def update_item(item_id: int,item:dict):
    if item_id not in items:
        items[item_id]=items
        return {"added":{"item_id":item_id,"item":item}}
    items[item_id]=item
    return {"updated":{"item_id":item_id,"item":item}}
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id in items:
        del items[item_id]
        return {"deleted":item_id}
    raise HTTPException(status_code=404,detail="item not found...")