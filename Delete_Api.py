
from fastapi import FastAPI,Path,HTTPException,Query
from fastapi.responses import JSONResponse
import json

app = FastAPI()


def load_data():
 with open ('Patients.json', 'r') as f:
  data = json.load(f)
 return data

def save_data(data):
  with open('Patients.json', 'w') as f:
    json.dump(data,f)



@app.get("/")
def hello():
    return{'message':'You are in DELETE_API '}

@app.delete('/delete{patient_id}')
def del_patient(patient_id:str):
  
  data = load_data()

  if patient_id not in data:
    raise HTTPException(status_code=404, detail= 'Patient not found')
  del data[patient_id]

  save_data
  return JSONResponse(status_code=200,content={'message':'Patient deleted successfully'})

  
