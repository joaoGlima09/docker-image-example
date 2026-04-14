"""Main"""

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello_world():
    """Hello World"""
    return "Hello World!"
