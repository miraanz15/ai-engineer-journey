# pip install pydantic

from pydantic import BaseModel
from typing import List, Dict, Optional



class User(BaseModel):
    name: str
    age: int
    weight: float
    married: bool  = True
    allergies: Optional[List[str]] = None               #list
    contact_details: Dict[str, str]                     #dict



user_info = {'name': 'pawan', 'age': 45, 
             'weight': 73.4, #'married': False, 
             #'allergies': ['skin', 'food'], 
             'contact_details':{'email':'xyz@gmail.com', 'phone':123456}}

user1 = User(**user_info)



def update_data(user: User):
    print(user.name)
    print(user.age)
    print(user.married)
    print(user.allergies)
    print('updated successfully')

update_data(user1)