from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict

class Patient(BaseModel):

    name:str
    email:EmailStr
    age:int

    weight:float  #kgs
    height:float  #mtr

    married:bool = None
    allergies:List[str]
    contact:Dict[str,str]


    @computed_field
    @property
    def calculate_bmi(self) -> float:

        bmi = round(self.weight/(self.height**2),2)
        return bmi


patient_info = {'name':'Shubham',
                'email':'shubham@hdfc.com',
                'age':22,
                'height':1.72,
                'weight':60,
                'allergies':['Dust'],
                'contact':{'phone':'8743025203'}
                }

patient1 = Patient(**patient_info)

def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print('BMI :',patient.calculate_bmi)
    print(patient.contact)
    print(patient.allergies)

insert_patient_data(patient1)