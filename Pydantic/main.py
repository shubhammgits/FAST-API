from pydantic import BaseModel

#step1: creating pydantic model

class Patient(BaseModel):

    #define ideal schema
    name: str
    age: int


#raw input data
patient_info = {'name': 'Shubham', 'age': 22}



#step2: making pydantic object

patient1 = Patient(**patient_info)




#step3: passing this object to the function

def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print('Inserted')


def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print('Updated')



insert_patient_data(patient1)