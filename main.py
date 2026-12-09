from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
import json

app = FastAPI()

def load_data():
    with open('patients.json', 'r') as f:
        data = json.load(f)

    return data

@app.get("/")
def hello():
    return {'message': 'Patient Management System API'}


@app.get('/about')
def about():
    return {'message': 'A fully functional API to manage your patient records.'}

@app.get('/view')
def view():
    data = load_data()

    return data


@app.get('/patient/{patient_id}')
def view_patient(patient_id: str = Path(..., description='ID of the patient in the DB', example='P001')):

    # load all data
    data = load_data()

    if patient_id in data:
        return data[patient_id]

    raise HTTPException(status_code=404, detail='Patient not found')


@app.get('/sort')
def sort_patients(sort_by: str = Query(..., description='Sort on the basis of height, weight or bmi'), order: str = Query('asc', description='Sort in ascending or descending order')):

    validFields = ['height', 'weight', 'bmi']

    if sort_by not in validFields:
        raise HTTPException(status_code=400, detail=f'Invalid Field, Select from {validFields}')


    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail='Invalid Order, Select between asc and desc')

    data=load_data()

    sortOrder = True if order=='desc' else False

    sortedData = sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse=sortOrder)

    return sortedData 




#Create Pydantic Model:

from pydantic import BaseModel, Field, field_validator, model_validator, computed_field
from typing import Annotated, Literal, Optional

class Patient(BaseModel):

    id: Annotated[str, Field(..., description='ID of the patient', examples=['P001','P008'])]
    name: Annotated[str, Field(..., description='Name of the patient', examples=['Shubham','Anshul'])]
    city: Annotated[str, Field(..., description='City where the patient is living.')]
    age: Annotated[int, Field(..., gt=0, lt=120, description='Age of the patient.')]
    gender: Annotated[Literal['male', 'female', 'others'], Field(..., description='Gender of the patient.')]
    height: Annotated[float, Field(..., gt=0, description='Height of the patient in meters.')]
    weight: Annotated[float, Field(..., gt=0, description='Weight of the patient in kgs.')]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi

    @computed_field
    @property
    def verdict(self) -> str:

        if self.bmi < 18.5:
            return 'Underweight'
        elif self.bmi < 25 and self.bmi > 18.5:
            return 'Normal'
        elif self.bmi > 25 and self.bmi < 30:
            return 'Overweight'
        else:
            return 'Obese'


def save_data(data):
    with open('patients.json', 'w') as f:
        json.dump(data, f)


#CREATE POST Endpoint

@app.post('/create')
def create_patient(patient: Patient):

    #load data
    data = load_data()


    #check if patient already exists
    if patient.id in data:
        raise HTTPException(status_code=400, detail='Patient already exists.')

    #new patient added to the DB
    data[patient.id] = patient.model_dump(exclude=['id'])


    #save into the JSON file
    save_data(data)

    return JSONResponse(status_code=201, content={'message':'Patient created successfully.'})





#UPDATE(Patient Update)

class PatientUpdate(BaseModel):

    name: Annotated[Optional[str], Field(default=None)]
    city: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None, gt=0)]
    gender: Annotated[Optional[Literal['male','female']], Field(default=None)]
    height: Annotated[Optional[float], Field(default=None, gt=0)]
    weight: Annotated[Optional[float], Field(default=None, gt=0)]


@app.put('/edit/{patient_id}')
def update_paient(patient_id: str, patient_update: PatientUpdate):

    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient not found.')

    existing_patient_info = data[patient_id]


    #object to dictionary:
    updated_patient_info = patient_update.model_dump(exclude_unset=True)

    for key, value in updated_patient_info.items():
        existing_patient_info[key] = value

    #we cant directly update these new values into the data because the computed fields like bmi and vrdict wont be changed, and they must be computed on the basis of the new updated field

    #so we will convert this existing pateint info into a pydantic object in which these computed fileds will be computed on the basis of the new updated fields and then we will again conver this new pydantic object into dictionary and save that dictionary into patients.json file...

    #hence first we will convert the existing_patient_info with new updated fields into the pydantic object also note that this existing_patient_info dictionary doesnt have the 'id' field so we will add that too in it...

    existing_patient_info['id'] = patient_id
    patient_pydantic_obj = Patient(**existing_patient_info)

    #now again conver this pydantic object into the dictionary but without having id field because we are not updating the id we are just updating its keys values...
    existing_patient_info = patient_pydantic_obj.model_dump(exclude='id')


    #now add this dictionary into the json file:
    data[patient_id] = existing_patient_info

    save_data(data)

    return JSONResponse(status_code=200, content={'message' : 'Patient Updated.'})




@app.delete('/delete/{patient_id}')
def delete_patient(patient_id: str):

      data = load_data()

      if patient_id not in data:
          raise HTTPException(status_code=404, detail='Patient not found.')

      del data[patient_id]

      save_data(data)

      return JSONResponse(status_code=200, content={'message' : 'Patient deleted.'})