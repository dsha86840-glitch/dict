car={
    "brand":"toyota",
    "model":"innova",
    "year":2020
}
x=car["model"]
print(x)
car["year"]=2023
print(car)
car["color"]="black"
for x in car.keys():
    print(x)
