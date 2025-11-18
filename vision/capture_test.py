import requests

# Send dummy POST request to server
resp = requests.post("http://localhost:5000/infer")

print(resp.json())

