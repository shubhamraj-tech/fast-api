from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def greet():
    return {"hello and welcome to my server"}

@app.get("/about")
def about():
    return{"project":"loan risk model", "version":"1.0"}
