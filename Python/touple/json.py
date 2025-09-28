import json
StudentData = {"Name": "Shantanu", "Roll": 37, "Class": "X"}

# data = json.dumps(StudentData)
# print(data)

data = json.loads(StudentData)
print(data["Roll"])