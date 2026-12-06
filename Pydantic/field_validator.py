from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import List, Dict, Annotated


class Patient(BaseModel):

    name:str
    email:EmailStr
    age:int
    weight:float
    allergies:List[str]
    contact:Dict[str,str]


    @field_validator('email')
    @classmethod
    def email_validator(cls, value):

        valid_domains = ['hdfc.com', 'icici.com']

        #abc@gmail.com
        domain_name = value.split('@')[-1]


        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')

        return value

    @field_validator('name')
    @classmethod
    def transform(cls,value):
        return value.upper()


    @field_validator('age', mode='before')
    @classmethod
    def validate_age(cls,value):

        if 0<value<100:
            return value

        else:
            raise ValueError('Age should be between 0 and 100')


patient_info = {'name':'Shubham',
                'email':'shubham@hdfc.com',
                'age':22,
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
    print(patient.contact)
    print(patient.allergies)

insert_patient_data(patient1)