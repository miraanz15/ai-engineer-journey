# pip install pydantic
# pip install "pydantic[email]"

from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict



class client(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float # kg
    height: float # mtr
    allergies: List[str]
    contact_details: Dict[str, str]



    @computed_field
    @property
    def BodyMassIndex(self) -> float:
        BodyMassIndex = round(self.weight/(self.height**2),2)
        return BodyMassIndex



client_info = {'name': 'pawan', 'age': '45', 
             'email': 'xyz@sbi.com', 
             'weight': '73.4', 'height': 1.72,
             'allergies': ['skin', 'food'],
             'contact_details':{'phone':'123456'}}

client1 = client(**client_info) 



def update_client_data(client: client):

    print(client.name)
    print(client.age)
    print(client.weight)
    print(client.height)
    print('BodyMassIndex', client.BodyMassIndex)
    print('updated successfully')

update_client_data(client1)
