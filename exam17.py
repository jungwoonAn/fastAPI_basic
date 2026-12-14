from typing import Annotated

from fastapi import FastAPI, File, UploadFile
from starlette.responses import HTMLResponse

app = FastAPI()

@app.post('/multifile')
def create_file(files: Annotated[list[bytes], File()]):
    return {'file_size': [len(file) for file in files]}

@app.post('/multiuploadfile')
def create_upload(files: list[UploadFile]):
    return {'file_name':[file.filename for file in files]}

@app.get("/")
def main():
    content="""
    <body>
        <h2>다중 파일 업로드</h2>
        <hr>
        <form action="/multifile" enctype="multipart/form-data" method="post">
            <input name="files" type="file" multiple>
            <input type="submit">
        </form>
        <hr>
        <form action="/multiuploadfile" enctype="multipart/form-data" method="post">
            <input name="files" type="file" multiple>
            <input type="submit">
        </form>
    </body>
    """
    return HTMLResponse(content=content)