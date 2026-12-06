from pydantic import BaseModel, AnyUrl, EmailStr, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name:Annotated[str, Field(max_length=50, title='Name of the Patient', description='Give the name of the patient in less than 50 characters.', examples=['Shubham', 'Anshul', 'Yash'])]
    age:int = Field(gt=18, lt=120)
    email:EmailStr
    linkedin_url:AnyUrl
    weight:Annotated[float, Field(gt=0, strict=True)]
    married:Annotated[bool, Field(default=None, description='Is the patient married or not')]
    allergies:Annotated[Optional[List[str]], Field(default=None, max_length=5)]
    contact_details: Dict[str,str]

patient_info = {'name':'Shubham', 'age':'22', 'email':'abc@gmail.com', 'linkedin_url':'https://linkedin.com//abc', 'weight':60.2, 'married':False, 'contact_details':{'phone':'8743025203'}}

patient1 = Patient(**patient_info)


def insert_patient_info(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.linkedin_url)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)


insert_patient_info(patient1)


