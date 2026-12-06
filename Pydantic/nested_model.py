from pydantic import BaseModel, EmailStr


class Address(BaseModel):

    city:str
    state:str
    pin:int

class Patient(BaseModel):

    name:str
    age:int
    gender:str

    address : Address


address_info = {'city':'gurgaon',
                'state':'haryana',
                'pin':'122001'}

address1 = Address(**address_info)

patient_info = {'name':'Shubham',
                'age':20,
                'gender':'Male',
                'address':address1}

patient1 = Patient(**patient_info)

print(patient1)
print(patient1.name)
print(patient1.address.city)
print(patient1.address.pin)
