import json
import urllib.request

url = "https://jsonplaceholder.typicode.com/todos/1"

with urllib.request.urlopen(url) as response:
    data = json.loads(response.read().decode())

print("API Response:")
print(json.dumps(data, indent=4))
