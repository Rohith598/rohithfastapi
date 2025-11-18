from fastapi import FastAPI

app=FastAPI()

@app.get("/users/{user_id}")
def read_user(user_id: int):
    return {"user_id":user_id,"user_name":"abc"}

@app.get("/products/{product_id}")
def read_product(product_id:str):
    return {"product_id":product_id}

@app.get("/users")
def read_all_users():
    users=[
        {"user_id":1,"name":"rohith"},
        {"user_id":2,"name":"rohith"}
    ]
    return {"users":users}