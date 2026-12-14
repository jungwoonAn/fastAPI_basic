from typing import Annotated

from fastapi import FastAPI
from fastapi.params import Form
from starlette.responses import HTMLResponse

app = FastAPI()

@app.post('/insert')
def login(
        username: Annotated[str, Form()],
        email: Annotated[str, Form()]
):
    print(username, email)
    return {'username': username, 'email': email}

@app.get('/')
def main():
    content = '''
<!DOCTYPE html> 
<html>
<head>
    <meta charset="UTF-8">
    <title>HTML학습</title>
</head>
<body>
    <h1>개인 정보 작성</h1><hr>
    <form action="/insert" method="post">
        <input name="username" type="text" placeholder="계정을 입력하세요"><br>
        <input name="email" type="email" placeholder="메일주소를 입력하세요"><br>
        <input type="submit" value="요청">
    </form>
</body>
    '''
    return HTMLResponse(content=content)