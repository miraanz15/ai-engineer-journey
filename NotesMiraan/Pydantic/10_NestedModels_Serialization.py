from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pin: str

address_info = {'city': 'almora', 'state': 'uttarakhand', 'pin': '263601'}

address1 = Address(**address_info)



class Client(BaseModel):
    name: str
    gender: str
    age: int
    address: Address          # 'almora, uttarakhand, 263601'

client_info = {'name': 'pawan', 'gender': 'male', 'age': 40, 'address': address1}

client1 = Client(**client_info)



# print(client1)
# print(client1.name)
# print(client1.address.city)
# print(client1.address.pin)





##   Serialization (Meaning saving or exporting the pydantic model)

# save = client1.model_dump()
# save = client1.model_dump(include= ['name', 'address'])
# save = client1.model_dump(exclude= ['name', 'address'])
# save = client1.model_dump(exclude_unset= True)

# save = client1.model_dump_json()

# print(save)
# print(type(save))

