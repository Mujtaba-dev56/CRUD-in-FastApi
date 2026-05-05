
from fastapi import FastAPI,Path,HTTPException,Query
import json

app = FastAPI()

def load_data():
 with open ('Patients.json', 'r') as f:
  data = json.load(f)
 return data

def save_data(data):
  with open('Patients.json', 'w') as f:
    json.dump(data,f)



#  GET 
#This get enpoint is for the retrieval of exixting data from database or json file



@app.get("/")
def hello():
    return{'message':'PATIENT MANAGEMENT SYSTEM API'}

@app.get("/about")
def about():
    return{'message':'A fully functional api to manage patient records'}

@app.get ("/view")
def view():
   data = load_data()
   return data

@app.get('/patient/{patient_id}')
def view_patient(patient_id: str= Path(..., description ='ID of the Patient',examples=['P001'])):
   data =load_data()

   if patient_id in data:
      return data[patient_id]
   raise HTTPException(status_code=404,detail='Patient')
   #  return{'erreo': 'patient not found'} 

@app.get('/sort')
def sort_patients(sort_by:str = Query(...,description='sort on the basis of height,weight and bmi') 
                     , order: str = Query('asc',description='sort in asc or dsc order')):
   
 valid_fields = ['height_kg','weight_cm','bmi']

 if sort_by not in valid_fields:
       raise HTTPException(status_code=400,detail =f'invalid field select from {valid_fields}')
      
 if order not in ['asc','dsc']:
       raise HTTPException(status_code=400,detail =f'invalid order select between asc and dsc')
   
 data = load_data()

 sorted_data = sorted(data.values(),key=lambda x:x.get(sort_by, 0 ), reverse=order=='dsc')
   
 return sorted_data 

