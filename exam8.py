from fastapi import FastAPI
from starlette.requests import Request
from starlette.responses import HTMLResponse
from starlette.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates

app = FastAPI()

templates = Jinja2Templates(directory="templates")

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get('/items/{id}', response_class=HTMLResponse)
def read_item(request: Request, id: int):
    return templates.TemplateResponse(
        request=request,
        name='exam8_v.html',
        context={
            'id': id,
            "nextid": 1 if id == 10 else id+1,
            'img_name': f'images/{id}.jpg'
        }
    )