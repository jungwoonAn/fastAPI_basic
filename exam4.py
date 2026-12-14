from enum import Enum

from fastapi import FastAPI

app = FastAPI()

# 열거형 데이터
class ModelName(str, Enum):
    alexnet = 'alexnet'
    resnet = 'resnet'
    lenet = 'lenet'

@app.get('/models/{model_name}')
def get_model(model_name: ModelName) -> dict:
    if model_name is ModelName.alexnet:
        return {"model_name": model_name, "message": "FastAPI"}

    if model_name is ModelName.resnet:
        return {"model_name": model_name, "message": "FastAPI2"}

    return {"model_name": model_name, "message": "FastAPI3"}

@app.get('/files/{file_path:path}')
def read_file(file_path:str)->dict:
    return {"file_path": file_path}