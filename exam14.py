from typing import Any

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    description: str|None=None
    price: float=100
    tax: float|None=None
    tags: list[str]=[]

@app.post('/items1', response_model=Item)
def create_item(item:Item) -> Any:
    return item

@app.get('/items2', response_model=list[Item])
def read_items() -> Any:
    return [
        {'name': '둘리', 'price': 42.0},
        {'name': '또치', 'price': 32.0},
        {'name': '도우너', 'price': 22.0}
    ]

my_items = [
    {'name': "Foo", 'description': 'There comes my hero'},
    {'name': "Red", 'description': "It's my aeroplane"}
]

@app.get('/items3', response_model=list[Item])
def read_items():
    return my_items

@app.get('/keywords-weights', response_model=dict[str, float])
def read_keywords_weights():
    return {'foo': 2.3, 'bar': 3.4}
