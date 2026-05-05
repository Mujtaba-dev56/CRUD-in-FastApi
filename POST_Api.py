from fastapi import FastAPI,Path,HTTPException,Query
from pydantic import BaseModel,Field
from fastapi.responses import JSONResponse
from typing import Annotated,Optional
import json

app = FastAPI()


class Patient(BaseModel):
 id: Annotated[str, Field(...,description='id of  Patient',examples=[ 'P001'])]
 name: Annotated[str,Field(...,description='name of Patient')]
 city:  Annotated[str,Field(...,description='city of Patient')]
 age:  Annotated[str,Field(...,description=' age of Patient')]
 height: Annotated[float, Field(...,description='height of patient')]
 weight:  Annotated[float, Field(...,description='weight of Patient')]
 bmi:   Annotated[str,Field(...,description=' bmi of Patient')]

  
def load_data():
 with open ('Patients.json', 'r') as f:
  data = json.load(f)
 return data

def save_data(data):
  with open('Patients.json', 'w') as f:
    json.dump(data,f)


@app.get("/")
def hello():
    return{'message':'You ar in POST_Api '}

@app.post('/create')
def create_patient(patient:Patient):
  
     data = load_data()

     if patient.id in data:
       raise HTTPException(status_code=400, detail='Patient already exist')

     data[patient.id]  =patient.model_dump(exclude=['id']) 
     save_data(data)

     return JSONResponse(status_code=201,content={'message':'Patient added successfully'})



 