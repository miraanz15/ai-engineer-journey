# pip install pydantic
# pip install "pydantic[email]"

from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional



class User(BaseModel):
    name: str = Field(max_length=40)
    email: EmailStr
    web_url: AnyUrl
    age: int = Field(gt=18, lt=80)
    weight: float = Field(gt=0)
    married: bool = False
    allergies: Optional[List[str]] = Field(max_length=5)
    contact_details: Optional[Dict[str, str]]



user_info = {'name': 'pawan', 'age': 45, 
             'email': 'xyz@gmail.com', 
             'web_url': 'https://www.google.com', 
             'weight': -73.4, 
             'allergies': ['skin', 'food'],
             'contact_details':{'phone':'123456'}}

user1 = User(**user_info)



def update_data(user: User):
    print(user.name)
    print(user.age)
    print(user.weight)
    print('updated successfully')

update_data(user1)