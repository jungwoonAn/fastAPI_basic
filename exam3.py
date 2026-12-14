from fastapi import FastAPI

app = FastAPI()

@app.get('/items/{item_id}')
def read_item(item_id: int):
    return {'item_id': item_id}

@app.get('/friend/{name}/{age}')
async def read_friend(name, age):
    return {'name': name, 'age': age}

@app.get('/friend/{name}/{age}')
async def read_friend(name: str, age: int)->dict:
    return {'name': name, 'age': age}