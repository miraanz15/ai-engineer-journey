# pip install pydantic
# pip install "pydantic[email]"

from pydantic import BaseModel, EmailStr, model_validator
from typing import List, Dict



class client(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    

    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('clients older than 60 must have an emergency contact')
        return model


client_info = {'name': 'pawan', 'age': '65', 
             'email': 'xyz@sbi.com', 
             'weight': '73.4', 'married': False,
             'allergies': ['skin', 'food'],
             'contact_details':{'phone':'123456' , 'emergency':'235236'}}   # , 'emergency':'235236'

client1 = client(**client_info) 



def update_client_data(client: client):

    print(client.name)
    print(client.age)
    print(client.married)
    print('updated successfully')

update_client_data(client1)
