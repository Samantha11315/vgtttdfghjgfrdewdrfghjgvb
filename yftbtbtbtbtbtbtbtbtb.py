class Mosquito:
    species = "Insect"
    def __init__(self, name,age):
        self.name = name
        self.age = age
# instantiate the Mosquito class
mos = Mosquito("mos", 67)
print("mos is a ", mos.species)
# access the instance attributes
print(mos.name, " is ", mos.age ," years old")



