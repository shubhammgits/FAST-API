from pydantic import BaseModel, EmailStr


class Address(BaseModel):

    city:str
    state:str
    pin:int

class Patient(BaseModel):

    name:str
    age:int
    gender:str = 'Male'

    address : Address


address_info = {'city':'gurgaon',
                'state':'haryana',
                'pin':'122001'}

address1 = Address(**address_info)

patient_info = {'name':'Shubham',
                'age':20,
                'address':address1}

patient1 = Patient(**patient_info)

# temp = patient1.model_dump_json()
# temp = patient1.model_dump()       #dict format


# temp = patient1.model_dump(include=['name', 'gender'])

# temp = patient1.model_dump(exclude={'address':['state']})

temp = patient1.model_dump(exclude_unset=True)
print(temp)