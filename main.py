from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def greet():
    return {"hello and welcome to my server"}
