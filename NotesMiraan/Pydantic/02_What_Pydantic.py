# pip install pydantic

from pydantic import BaseModel



class User(BaseModel):
    name: str
    age: int

user_info = {'name': 'pawan', 'age': 50}    # 'fourty' '40'

user1 = User(**user_info)



# def insert_data(user: User):
#     print(user.name)
#     print(user.age)
#     print('inserted successfully')

# insert_data(user1)


def update_data(user: User):
    print(user.name)
    print(user.age)
    print('updated successfully')

update_data(user1)