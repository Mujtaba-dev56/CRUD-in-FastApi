

from fastapi import FastAPI,Path,HTTPException,Query
from pydantic import BaseModel,Field
from fastapi.responses import JSONResponse
from typing import Annotated,Optional
import json

app = FastAPI()


class PatientUpdate(BaseModel):
   
  name: Annotated[Optional [str],Field(default='None')]
  city:  Annotated[ Optional [str],Field(default='None')]
  age:  Annotated[ Optional [str],Field(default='None')]
  height: Annotated[ Optional [float], Field(default='None')]
  weight:  Annotated[ Optional [float], Field(default='None')]
  bmi:   Annotated[Optional [str],Field(default='None')]


def load_data():
 with open ('Patients.json', 'r') as f:
  data = json.load(f)
 return data

def save_data(data):
  with open('Patients.json', 'w') as f:
    json.dump(data,f)


@app.get("/")
def hello():
    return{'message':'You are in PUT_API '}


@app.put('/edit/{patient_id}')
def update_patient(patient_id:str , patient_update: PatientUpdate):

  data=load_data()

  if patient_id not in data:
    raise HTTPException(status_code=404, details='Patient not found')
  
  existing_patient_info= data[patient_id]

  updated_info= patient_update.model_dump(exclude_unset=True)

  for key , value in updated_info.items():
    existing_patient_info[key]= value

  data[patient_id] = existing_patient_info 
  save_data(data)

  return JSONResponse(status_code=201,content={'message':'Patient updated successfully'})


