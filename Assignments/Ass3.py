#JSON file reader
import json

file = open("data.json", "r")
data = json.load(file)
file.close()

print("Name:", data["name"])
print("Age:", data["age"])
print("Skills:")
for skill in data["skills"]:
    print("-", skill)