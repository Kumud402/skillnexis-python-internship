#Create a JSON file and read data from it.
import json
students={
    "name":'Kumud',
    "age":20,
    "marks":50,
    "skills":["python","c++"]
}
file=open("students.json","w")
json.dump(students,file)#write the data in file as txt
file.close()
print("JSON file created")

file = open("students.json","r")
data = json.load(file)#it will read that txt
file.close()
print("Name:", data["name"])
print("Age:", data["age"])
print("Marks:", data["marks"])
print("Skills:", data["skills"])