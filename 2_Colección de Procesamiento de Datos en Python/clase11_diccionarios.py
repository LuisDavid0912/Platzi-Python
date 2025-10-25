numbers = {1:"uno", 2:"dos", 3:"tres"}
print(numbers[2])

information = {"nombre": "Luis",
               "apellido": "David",
               "Altura": 1.73,
               "Edad": 21}
print(information)
del information["Edad"]
print(information)

claves = information.keys()
print(claves)
#print(type(claves))
values = information.values()
print(values)
pairs = information.items()
print(pairs)

contacts = {"Luis": {"Apellido": "David",
               "Altura": 1.73,
               "Edad": 21},
               "Cesar": {"Apellido": "Martinez",
               "Altura": 1.75,
               "Edad": 15}}
print(contacts)
print(contacts["Luis"])
print(contacts["Cesar"]["Edad"])