person = {
    "name": "Jakub",
    "surname": "Stańczyk",
    "age": 18,
    "hobby": ["gaming","hiking"],
    "married": False,
    "phone":{"landline":"611885517","mobile":"333444455"}
}

print(person["name"])
print(person["hobby"])
print(person)
person["surname"] = 'Nowak'
person["married"] = True
person["gender"] = 'male'
person["hobby"].append('bicycle')
person['phone']['work'] = '313131444'
for key, value in person.items():
    print(f"{key}: {value}")