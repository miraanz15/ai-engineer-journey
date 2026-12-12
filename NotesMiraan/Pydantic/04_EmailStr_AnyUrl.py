# pip install pydantic
# pip install "pydantic[email]"

from pydantic import BaseModel, EmailStr, AnyUrl
from typing import List, Dict, Optional



class User(BaseModel):
    name: str
    email: EmailStr
    web_url: AnyUrl
    age: int
    weight: float
    married: bool = False
    allergies: Optional[List[str]] = None
    contact_details: Optional[Dict[str, str]]



user_info = {'name': 'pawan', 'age': 45, 
             'email': 'xyz@gmail.com', 
             'web_url': 'https://www.google.com', 
             'weight': 73.4, 
             'contact_details':{'email':'xyz@gmail.com', 'phone':'123456'}}

user1 = User(**user_info)



def update_data(user: User):
    print(user.name)
    print(user.age)
    print(user.web_url)
    print('updated successfully')

update_data(user1)