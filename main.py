from fastapi import FastAPI
from enum import StrEnum
from pydantic import BaseModel


app = FastAPI()

def suma_fun(a,b):

    return a + b


@app.get("/")
async def roo():
    return {"saludo": "Hoola FastAPI"}

@app.get("/suma/{elemento_uno}/{elemento_dos}")
async def suma(elemento_uno: int, elemento_dos: int):
    return suma_fun(elemento_uno,elemento_dos)