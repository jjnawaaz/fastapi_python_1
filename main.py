from fastapi import FastAPI

# used to define the req.body data - mainly like the structure
from pydantic import BaseModel

from typing import List

# create app
app = FastAPI()


# create data shape
class Tea(BaseModel):
    id: int
    name: str
    origin: str


teas: List[Tea] = []


# health
@app.get("/health")
def health_check():
    return {"message": "All works well"}


# get all teas
@app.get("/")
def getAllTeas():
    return teas


# get tea with id
@app.get("/teas/{id}")
def getTeaWithId(id: int):
    return next((item for item in teas if item.id == id), None)


# update tea with id
@app.put("/teas/{id}")
def updateTeaWithId(id: int, updated_tea: teas):
    for item, tea in enumerate(teas):
        if tea.id == id:
            teas[item] = updated_tea
            return {"message": "Tea updated successfully", "updated_tea": item}
    return {"message": "Error tea not found"}


# delete tea with id
@app.delete("/teas/{id}")
def deleteTeaWithId(id: int):
    for item, tea in enumerate(teas):
        if tea.id == id:
            deleted = teas.pop(item)
            return {"message": "Tea deleted successfully", "tea": deleted}
    return {"message": "Tea not found"}
