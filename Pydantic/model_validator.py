from pydantic import BaseModel, EmailStr, model_validator
from typing import List, Dict, Annotated

class Patient(BaseModel):

    name:str
    email:EmailStr
    age:int
    weight:float
    allergies:List[str]
    contact:Dict[str,str]


    @model_validator(mode='after')
    def validate_emergency_contact(cls,model):

        if model.age > 60 and 'emergency' not in model.contact:
            raise ValueError('Patients older than 60 must have an emergency contact')

        return model

patient_info = {'name':'Shubham',
                'email':'abc@gmail.com',
                'age':62,
                'weight':'60.4',
                'allergies':['Dust'],
                'contact':{'phone':'8743025203'}
            }

patient1 = Patient(**patient_info)

def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print(patient.contact)
    print(patient.allergies)

insert_patient_data(patient1)