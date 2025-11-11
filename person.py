person={
    "name":"ameer",
    "age":30,
    "city":"malappuram"
}
x=person.get("age")
print(person)
person.pop("city")
print(person)
person["profession"]="engineer"
print(person)
for x,y in person.items():
    print(x,':',y)