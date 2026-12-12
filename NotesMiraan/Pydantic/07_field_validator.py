# pip install pydantic
# pip install "pydantic[email]"

from pydantic import BaseModel, EmailStr, field_validator
from typing import List, Dict

class Client(BaseModel):

    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]



    @field_validator('email')
    @classmethod
    def email_validator(cls, value):

        valid_domains = ['sbi.com', 'axis.com']
        # abc@gmail.com
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')

        return value
    


    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()
    


    @field_validator('age', mode='after')
    @classmethod
    def validate_age(cls, value):
        if 0 < value < 70:
            return value
        else:
            raise ValueError('Age should be in between 18 and 70')



client_info = {'name': 'pawan', 'age': '45', 
             'email': 'xyz@sbi.com', 
             'weight': '73.4', 'married': False,
             'allergies': ['skin', 'food'],
             'contact_details':{'phone':'123456'}}

client1 = Client(**client_info) # validation -> type coercion



def update_client_data(client: Client):

    print(client.name)
    print(client.age)
    print(client.email)
    print('updated successfully')

update_client_data(client1)
