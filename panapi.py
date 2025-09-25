import requests

url = "https://pan-veification.p.rapidapi.com/Panbasic"

payload = { "pan": "AZOPR1069D" }
headers = {
	"x-rapidapi-key": "9f3ab986bdmsh95d4537f555212dp13da8bjsnb661f7467c73",
	"x-rapidapi-host": "pan-veification.p.rapidapi.com",
	"Content-Type": "application/json"
}

response = requests.post(url, json=payload, headers=headers)

print(response.json())