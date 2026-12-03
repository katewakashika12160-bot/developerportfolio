import json

with open("API/api_data.json", "r") as file:
    data = json.load(file)

print("Developer Portfolio API Data")
print("-----------------------------")
print("Project:", data["project"])
print("Student:", data["student"])
print("Skills:", ", ".join(data["skills"]))
print("Status:", data["status"])
